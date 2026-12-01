"""A small Markdown renderer for the subset used in the curriculum files.

Supported: ATX headings (with optional {#id}), paragraphs, unordered and ordered
lists (one level of nesting, continuation lines), pipe tables, fenced code,
horizontal rules, block quotes, **bold**, *italic*, `code`, [text](url).

Every run of plain text passes through a Linker, which turns course codes,
PO ids and framework-section phrases into links.
"""
import html
import re

INLINE_CODE = re.compile(r'`([^`]+)`')
MD_LINK = re.compile(r'\[([^\]]+)\]\(([^)\s]+)\)|<(https?://[^>\s]+)>')
BOLD = re.compile(r'(?<![\w*])\*\*(?=\S)(.+?)(?<=\S)\*\*(?![\w*])')
ITALIC = re.compile(r'(?<![\w*])\*(?=[^\s*])(.+?)(?<=[^\s*])\*(?![\w*])')
HEADING = re.compile(r'^(#{1,6})\s+(.*?)\s*(?:\{#([\w-]+)\})?\s*$')
UL_ITEM = re.compile(r'^(\s*)[-*]\s+(.*)$')
OL_ITEM = re.compile(r'^(\s*)(\d+)[.)]\s+(.*)$')
TABLE_SEP = re.compile(r'^\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)*\|?\s*$')


def slugify(text):
    text = re.sub(r'<[^>]+>', '', text)
    text = text.lower().replace('&', ' and ')
    text = re.sub(r'[^a-z0-9]+', '-', text).strip('-')
    return text or 'section'


class PlainLinker:
    """Linker that links nothing. Subclassed by the site linker."""
    def link_text(self, escaped_text):
        return escaped_text


def split_table_row(line):
    line = line.strip()
    if line.startswith('|'):
        line = line[1:]
    if line.endswith('|') and not line.endswith('\\|'):
        line = line[:-1]
    cells, cur, in_code = [], [], False
    i = 0
    while i < len(line):
        ch = line[i]
        if ch == '\\' and i + 1 < len(line) and line[i + 1] == '|':
            cur.append('|'); i += 2; continue
        if ch == '`':
            in_code = not in_code
        if ch == '|' and not in_code:
            cells.append(''.join(cur).strip()); cur = []
        else:
            cur.append(ch)
        i += 1
    cells.append(''.join(cur).strip())
    return cells


def is_table_start(lines, i):
    return (i + 1 < len(lines) and lines[i].lstrip().startswith('|')
            and TABLE_SEP.match(lines[i + 1].strip() or 'x') is not None)


class Renderer:
    def __init__(self, linker=None, heading_shift=0, id_prefix='', external_note=True):
        self.linker = linker or PlainLinker()
        self.heading_shift = heading_shift
        self.id_prefix = id_prefix
        self.used_ids = set()
        self.headings = []  # (level, id, text)

    # ---------- inline ----------
    def inline(self, text, link=True):
        out = []
        pos = 0
        for m in INLINE_CODE.finditer(text):
            out.append(self._inline_nocode(text[pos:m.start()], link))
            out.append('<code>%s</code>' % html.escape(m.group(1), quote=False))
            pos = m.end()
        out.append(self._inline_nocode(text[pos:], link))
        return ''.join(out)

    def _inline_nocode(self, text, link):
        if not text:
            return ''
        parts = []
        pos = 0
        for m in MD_LINK.finditer(text):
            parts.append(self._format(text[pos:m.start()], link))
            if m.group(3):   # <https://...> autolink
                url = m.group(3)
                parts.append('<a class="ext url" href="%s" rel="noopener">%s</a>' % (html.escape(url), html.escape(url, quote=False)))
                pos = m.end()
                continue
            label = self._format(m.group(1), False)
            url = m.group(2)
            if re.match(r'^[a-z]+:', url):
                parts.append('<a class="ext" href="%s" rel="noopener">%s</a>' % (html.escape(url), label))
            else:
                href = self.linker.resolve_md_link(url) if hasattr(self.linker, 'resolve_md_link') else url
                if href:
                    parts.append('<a href="%s">%s</a>' % (html.escape(href), label))
                else:
                    parts.append(label)
            pos = m.end()
        parts.append(self._format(text[pos:], link))
        return ''.join(parts)

    def _format(self, text, link):
        s = html.escape(text, quote=False)
        if link:
            s = self.linker.link_text(s)
        s = BOLD.sub(r'<strong>\1</strong>', s)
        s = ITALIC.sub(r'<em>\1</em>', s)
        s = s.replace('  \n', '<br>')
        s = re.sub(r'&lt;br\s*/?&gt;', '<br>', s)   # <br> written inside table cells
        return s

    # ---------- blocks ----------
    def make_id(self, text, explicit=None):
        base = explicit or (self.id_prefix + slugify(text))
        hid, n = base, 2
        while hid in self.used_ids:
            hid = '%s-%d' % (base, n); n += 1
        self.used_ids.add(hid)
        return hid

    def render(self, md_text):
        md_text = re.sub(r'<!--.*?-->', '', md_text, flags=re.S)
        lines = md_text.replace('\r\n', '\n').split('\n')
        return self.render_lines(lines)

    def render_lines(self, lines):
        out = []
        i = 0
        n = len(lines)
        while i < n:
            line = lines[i]
            stripped = line.strip()
            if not stripped:
                i += 1; continue
            if stripped.startswith('```'):
                j = i + 1
                buf = []
                while j < n and not lines[j].strip().startswith('```'):
                    buf.append(lines[j]); j += 1
                out.append('<pre><code>%s</code></pre>' % html.escape('\n'.join(buf), quote=False))
                i = j + 1; continue
            m = HEADING.match(stripped)
            if m:
                level = min(6, len(m.group(1)) + self.heading_shift)
                text = m.group(2)
                hid = self.make_id(text, m.group(3))
                self.headings.append((level, hid, text))
                out.append('<h%d id="%s">%s</h%d>' % (level, hid, self.inline(text), level))
                i += 1; continue
            if re.match(r'^(-{3,}|\*{3,}|_{3,})$', stripped):
                out.append('<hr>')
                i += 1; continue
            if is_table_start(lines, i):
                j = i + 2
                rows = []
                while j < n and lines[j].strip().startswith('|'):
                    rows.append(split_table_row(lines[j])); j += 1
                out.append(self.table(split_table_row(lines[i]), rows))
                i = j; continue
            if stripped.startswith('>'):
                buf = []
                while i < n and lines[i].strip().startswith('>'):
                    buf.append(lines[i].strip()[1:].lstrip()); i += 1
                # each quoted line keeps its own line (questions, options, steps)
                spaced = []
                for b_ in buf:
                    spaced.extend([b_, ''])
                out.append('<blockquote>%s</blockquote>' % self.render_lines(spaced))
                continue
            if UL_ITEM.match(line) or OL_ITEM.match(line):
                j, html_list = self.list_block(lines, i)
                out.append(html_list)
                i = j; continue
            # paragraph
            buf = [stripped]
            j = i + 1
            while j < n:
                nxt = lines[j]
                ns = nxt.strip()
                if (not ns or HEADING.match(ns) or ns.startswith('```') or is_table_start(lines, j)
                        or UL_ITEM.match(nxt) or OL_ITEM.match(nxt) or ns.startswith('>')
                        or re.match(r'^(-{3,}|\*{3,})$', ns)):
                    break
                buf.append(ns); j += 1
            out.append('<p>%s</p>' % self.inline(' '.join(buf)))
            i = j
        return '\n'.join(out)

    def list_block(self, lines, i):
        first = lines[i]
        ordered = OL_ITEM.match(first) is not None and UL_ITEM.match(first) is None
        base_indent = len(first) - len(first.lstrip())
        items = []
        n = len(lines)
        j = i
        start_num = None
        while j < n:
            line = lines[j]
            if not line.strip():
                # a blank line ends the list unless the next line continues it
                k = j + 1
                if k < n and (UL_ITEM.match(lines[k]) or OL_ITEM.match(lines[k])) and \
                        (len(lines[k]) - len(lines[k].lstrip())) >= base_indent:
                    j = k; continue
                break
            indent = len(line) - len(line.lstrip())
            um, om = UL_ITEM.match(line), OL_ITEM.match(line)
            if indent == base_indent and (um or om):
                if ordered and om:
                    if start_num is None:
                        start_num = int(om.group(2))
                    items.append([om.group(3)])
                elif not ordered and um:
                    items.append([um.group(2)])
                else:
                    break
                j += 1; continue
            if indent > base_indent and items:
                items[-1].append(line[base_indent:])
                j += 1; continue
            if indent < base_indent or (um or om):
                break
            # lazy continuation
            if items:
                items[-1].append('  ' + line.strip()); j += 1; continue
            break
        parts = []
        for it in items:
            head = self.inline(it[0])
            rest = it[1:]
            if rest:
                sub_is_list = any(UL_ITEM.match(r) or OL_ITEM.match(r) for r in rest)
                if sub_is_list:
                    # dedent and render as blocks
                    ded = [r[2:] if r.startswith('  ') else r.lstrip() for r in rest]
                    head += self.render_lines(ded)
                else:
                    head += ''.join('<br>' + self.inline(r.strip()) for r in rest)
            parts.append('<li>%s</li>' % head)
        tag = 'ol' if ordered else 'ul'
        start = ' start="%d"' % start_num if ordered and start_num and start_num != 1 else ''
        return j, '<%s%s>%s</%s>' % (tag, start, ''.join(parts), tag)

    def table(self, header, rows, cls=''):
        ncol = len(header)
        h = ''.join('<th scope="col">%s</th>' % self.inline(c) for c in header)
        body = []
        for r in rows:
            r = (r + [''] * ncol)[:max(ncol, len(r))]
            body.append('<tr>%s</tr>' % ''.join('<td>%s</td>' % self.inline(c) for c in r))
        attr = ' class="%s"' % cls if cls else ''
        return ('<div class="table-wrap"><table%s><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>'
                % (attr, h, ''.join(body)))


def md_to_html(text, linker=None, heading_shift=0, id_prefix=''):
    r = Renderer(linker, heading_shift, id_prefix)
    return r.render(text)


def inline_html(text, linker=None):
    return Renderer(linker).inline(text)
