"""Build the Word document and the local website for the revised current syllabus.

Run from anywhere:  python3 curriculum/transition/tools/build_outputs.py
Reads the Markdown files in curriculum/transition/ and writes
  output/Revised_Current_Syllabus.docx
  docs/ (the website: open docs/index.html in a browser; works offline; GitHub Pages serves this folder)
"""
import os, re, sys, html

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from md import md_to_html  # Markdown converter (tools/md.py)
from build_site import build_site as _build_site

SEM = [
 ('Semester 1', ['CSE-1121','CSE-1122','EEE-1121','EEE-1122']),
 ('Semester 2', ['CSE-1221','CSE-1222','CSE-1223','CSE-1230','EEE-1221','EEE-1222']),
 ('Semester 3', ['CSE-2321','CSE-2322','CSE-2323','CSE-2324','CSE-2340','CSE-4750']),
 ('Semester 4', ['CSE-2421','CSE-2422','CSE-2423','CSE-2424','CSE-2430','CSE-3532','CSE-4745','CSE-4746']),
 ('Semester 5', ['CSE-3521','CSE-3523','CSE-3524','CSE-3525','CSE-3529','CSE-3635','CSE-3636','EEE-2421','EEE-2422']),
 ('Semester 6', ['CSE-3631','CSE-3632','CSE-3633','CSE-3634','CSE-3641','CSE-3642','CSE-3644','CSE-2427']),
 ('Semester 7', ['CSE-4743','CSE-4744','CSE-3527','CSE-3528','CSE-4741','CSE-4742','CSE-4747','CSE-4708','CSE-4800']),
 ('Semester 8', ['CSE-4805','CSE-4822']),
 ('Optional: Software and Cloud', ['CSE-4849','CSE-4850','CSE-4819','CSE-4820','CSE-4845','CSE-4846']),
 ('Optional: AI and Data', ['CSE-4877','CSE-4878','CSE-4871','CSE-4872','CSE-4875','CSE-4876','CSE-4867','CSE-4868']),
 ('Optional: Networks and Reliable Systems', ['CSE-4851','CSE-4852','CSE-4823','CSE-4824']),
 ('Optional: Embedded and IoT', ['CSE-4879','CSE-4880','CSE-4859','CSE-4860']),
]
SERVICE = [
 ('mathematics-and-statistics', 'Mathematics and Statistics'),
 ('physics-chemistry-drawing', 'Physics, Chemistry and Engineering Drawing'),
 ('business-courses', 'Accounting, Economics and Industrial Management'),
]

def read(*p):
    return open(os.path.join(ROOT, *p), encoding='utf-8').read()

COURSES = {}
for _, codes in SEM:
    for c in codes:
        t = read('courses', c + '.md')
        COURSES[c] = (t.split('\n', 1)[0].split('—', 1)[1].strip(), t)

def rows_of(block):
    out = []
    for l in block:
        cells = [x.strip() for x in l.strip().strip('|').split('|')]
        if all(re.fullmatch(r':?-{2,}:?', x) for x in cells if x) and any(cells):
            continue
        out.append(cells)
    return out

def section(text, letter):
    m = re.search(r'^## %s\..*?$(.*?)(?=^## |\Z)' % letter, text, re.S | re.M)
    return m.group(1) if m else ''

def first_table(sec):
    blk, started = [], False
    for l in sec.split('\n'):
        if l.strip().startswith('|'):
            blk.append(l); started = True
        elif started:
            break
    return rows_of(blk)

def tla_rows():
    """Per course: teaching-learning strategies, assessment strategies, marks components."""
    out = []
    for sem, codes in SEM:
        for c in codes:
            title, t = COURSES[c]
            tab = first_table(section(t, 'd'))
            tls = asg = ''
            if tab:
                hdr = [h.lower() for h in tab[0]]
                ti = next((i for i, h in enumerate(hdr) if 'teaching' in h), None)
                ai = next((i for i, h in enumerate(hdr) if 'assessment' in h), None)
                def merge(i):
                    seen = []
                    for r in tab[1:]:
                        if i is not None and i < len(r):
                            for part in re.split(r'[,;]', r[i]):
                                p = part.strip()
                                if p and p.lower() not in [s.lower() for s in seen]:
                                    seen.append(p)
                    return ', '.join(seen)
                tls, asg = merge(ti), merge(ai)
            marks = first_table(section(t, 'f'))
            comp = '; '.join('%s: %s' % (r[0].replace('**', ''), r[1].replace('**', ''))
                             for r in marks[1:] if len(r) > 1 and 'total' not in r[0].lower())
            out.append((sem, c, title, tls, asg, comp))
    return out

# ---------------------------------------------------------------- Word
def build_docx():
    from docx import Document
    from docx.shared import Pt, Cm, RGBColor
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.enum.section import WD_ORIENT
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement

    doc = Document()
    s = doc.sections[0]
    s.page_width, s.page_height = Cm(21), Cm(29.7)
    for side in ('left_margin', 'right_margin'):
        setattr(s, side, Cm(1.8))
    s.top_margin = s.bottom_margin = Cm(2)
    st = doc.styles['Normal']; st.font.name = 'Calibri'; st.font.size = Pt(10.5)
    for lvl, size in ((1, 20), (2, 15), (3, 12.5), (4, 11)):
        h = doc.styles['Heading %d' % lvl]
        h.font.name = 'Calibri'; h.font.size = Pt(size); h.font.color.rgb = RGBColor(0x1F, 0x3A, 0x5F)

    def inline(par, text, size=None, bold=False):
        text = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', text)
        for tok in re.split(r'(\*\*.+?\*\*|`[^`]+`|(?<!\*)\*[^*\s][^*]*?\*(?!\*))', text):
            if not tok:
                continue
            if tok.startswith('**') and tok.endswith('**'):
                r = par.add_run(tok[2:-2]); r.bold = True
            elif tok.startswith('`') and tok.endswith('`'):
                r = par.add_run(tok[1:-1]); r.font.name = 'Consolas'
            elif tok.startswith('*') and tok.endswith('*') and len(tok) > 2:
                r = par.add_run(tok[1:-1]); r.italic = True
            else:
                r = par.add_run(tok)
            if bold: r.bold = True
            if size: r.font.size = Pt(size)

    def shade(cell, colour):
        tcPr = cell._tc.get_or_add_tcPr()
        shd = OxmlElement('w:shd')
        shd.set(qn('w:val'), 'clear'); shd.set(qn('w:color'), 'auto'); shd.set(qn('w:fill'), colour)
        tcPr.append(shd)

    def table(rows):
        n = max(len(r) for r in rows)
        tb = doc.add_table(rows=len(rows), cols=n)
        tb.style = 'Table Grid'
        size = 9.5 if n <= 3 else 8.5 if n <= 5 else 7.5
        for i, r in enumerate(rows):
            for j in range(n):
                cell = tb.cell(i, j)
                par = cell.paragraphs[0]
                par.paragraph_format.space_after = Pt(0)
                inline(par, r[j] if j < len(r) else '', size=size, bold=(i == 0))
                if i == 0:
                    shade(cell, 'DCE6F1')
        tr = tb.rows[0]._tr; trPr = tr.get_or_add_trPr()
        el = OxmlElement('w:tblHeader'); el.set(qn('w:val'), 'true'); trPr.append(el)
        doc.add_paragraph().paragraph_format.space_after = Pt(2)

    def add_md(text, shift=0, skip_title=False):
        lines = text.split('\n'); i = 0; in_code = False
        while i < len(lines):
            raw = lines[i]; l = raw.strip()
            if l.startswith('```'):
                in_code = not in_code; i += 1; continue
            if in_code:
                p = doc.add_paragraph(); r = p.add_run(raw); r.font.name = 'Consolas'; r.font.size = Pt(8.5)
                p.paragraph_format.space_after = Pt(0); i += 1; continue
            if not l or l == '---':
                i += 1; continue
            m = re.match(r'(#{1,6})\s+(.*)', l)
            if m:
                lvl = len(m.group(1))
                if not (skip_title and lvl == 1):
                    doc.add_heading(re.sub(r'[*`]', '', m.group(2)), level=min(4, lvl + shift))
                i += 1; continue
            if l.startswith('|'):
                blk = []
                while i < len(lines) and lines[i].strip().startswith('|'):
                    blk.append(lines[i]); i += 1
                rows = rows_of(blk)
                if rows: table(rows)
                continue
            m = re.match(r'[-*]\s+(.*)', l)
            if m:
                p = doc.add_paragraph(style='List Bullet'); inline(p, m.group(1))
                p.paragraph_format.space_after = Pt(1); i += 1; continue
            m = re.match(r'(\d+)\.\s+(.*)', l)
            if m:
                p = doc.add_paragraph(); p.paragraph_format.left_indent = Cm(0.7)
                p.paragraph_format.first_line_indent = Cm(-0.6)
                inline(p, '%s. %s' % (m.group(1), m.group(2)))
                p.paragraph_format.space_after = Pt(2); i += 1; continue
            p = doc.add_paragraph(); inline(p, l); i += 1

    # title page
    for txt, size, bold in (('International Islamic University Chittagong', 16, True),
                            ('Department of Computer Science and Engineering', 14, False),
                            ('', 12, False),
                            ('B.Sc. Engineering in Computer Science and Engineering', 16, True),
                            ('Revised Current Syllabus (163 credits)', 22, True),
                            ('Transition plan, full course synopses, teaching-learning activities and assessment strategies', 12, False),
                            ('', 12, False),
                            ('Draft for department review — prepared 1 December 2026', 11, False)):
        p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(txt); r.font.size = Pt(size); r.bold = bold
    doc.add_page_break()
    doc.add_heading('Contents', level=1)
    p = doc.add_paragraph(); r = p.add_run()
    for tag, txt in (('begin', None), (None, 'TOC \\o "1-2" \\h \\z \\u'), ('separate', None)):
        if tag:
            f = OxmlElement('w:fldChar'); f.set(qn('w:fldCharType'), tag); r._r.append(f)
        else:
            it = OxmlElement('w:instrText'); it.set(qn('xml:space'), 'preserve'); it.text = txt; r._r.append(it)
    p.add_run('Right-click here and choose "Update Field" to build the table of contents.')
    r2 = p.add_run(); f = OxmlElement('w:fldChar'); f.set(qn('w:fldCharType'), 'end'); r2._r.append(f)
    doc.add_page_break()

    doc.add_heading('Part A. The Revised Plan', level=1)
    add_md(read('00-revised-plan.md'), shift=0, skip_title=True)
    doc.add_page_break()
    doc.add_heading('Part B. Teaching, Learning and Assessment Rules', level=1)
    add_md(read('01-synopsis-format-and-rules.md'), shift=0, skip_title=True)
    doc.add_page_break()
    doc.add_heading('Part C. Teaching-Learning Activities and Assessment Strategy by Course', level=1)
    doc.add_paragraph('Collected from section d (CLO mapping) and section f (marks distribution) of each synopsis.')
    cur = None; rows = []
    for sem, c, title, tls, asg, comp in tla_rows() + [(None,) * 6]:
        if sem != cur:
            if rows:
                doc.add_heading(cur, level=2)
                table([['Course', 'Teaching-learning activities', 'Assessment strategies', 'Marks (out of 100)']] + rows)
            cur, rows = sem, []
        if sem:
            rows.append(['**%s** %s' % (c, title), tls, asg, comp])
    doc.add_page_break()
    doc.add_heading('Part D. Course Synopses', level=1)
    for sem, codes in SEM:
        doc.add_heading(sem, level=1)
        for c in codes:
            title, t = COURSES[c]
            doc.add_heading('%s — %s' % (c, title), level=2)
            add_md(t, shift=1, skip_title=True)
            doc.add_page_break()
    doc.add_heading('Part E. Recommendations for Courses of Other Departments', level=1)
    for slug, name in SERVICE:
        doc.add_heading(name, level=2)
        add_md(read('service-courses', slug + '.md'), shift=1, skip_title=True)
    os.makedirs(os.path.join(ROOT, 'output'), exist_ok=True)
    out = os.path.join(ROOT, 'output', 'Revised_Current_Syllabus.docx')
    doc.save(out)
    return out

def build_site(docx_path=None):
    return _build_site(ROOT, SEM, COURSES, SERVICE, read, md_to_html, section, rows_of, tla_rows, docx_path)

if __name__ == '__main__':
    out = build_docx()
    print('docx:', out)
    print('site:', build_site(out))
