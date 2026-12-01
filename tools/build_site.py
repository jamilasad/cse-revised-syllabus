"""Website builder for the revised current syllabus. Called by build_outputs.py.

Every page is self-contained (styles and script inline), so the site works
from a folder, from a USB stick or from any static host.
"""
import os, re, html, shutil

E = html.escape

CSS = r"""
:root{--bg:#f7f6f2;--panel:#ffffff;--ink:#1b2330;--muted:#5b6676;--line:#dde2ea;--accent:#1d4e89;--accent-ink:#ffffff;
--soft:#e9f0f9;--th:#f0f3f8;--warn-bg:#fff6dd;--warn-ink:#6b4e00;--ok-bg:#e6f4ea;--ok-ink:#1e5631;--tag:#eef1f5;--shadow:0 1px 2px rgba(20,30,50,.06),0 4px 14px rgba(20,30,50,.05)}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#11151b;--panel:#181d26;--ink:#e7eaef;--muted:#9aa6b6;--line:#2a3340;--accent:#8db7f2;--accent-ink:#0d1520;
--soft:#1d2836;--th:#1d2430;--warn-bg:#3a3111;--warn-ink:#f2dc98;--ok-bg:#16301f;--ok-ink:#a9dbb8;--tag:#232b37;--shadow:none}}
:root[data-theme="dark"]{--bg:#11151b;--panel:#181d26;--ink:#e7eaef;--muted:#9aa6b6;--line:#2a3340;--accent:#8db7f2;--accent-ink:#0d1520;
--soft:#1d2836;--th:#1d2430;--warn-bg:#3a3111;--warn-ink:#f2dc98;--ok-bg:#16301f;--ok-ink:#a9dbb8;--tag:#232b37;--shadow:none}
*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:84px}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.62 system-ui,-apple-system,"Segoe UI",Roboto,"Helvetica Neue",sans-serif;-webkit-text-size-adjust:100%}
a{color:var(--accent);text-decoration:none}a:hover{text-decoration:underline}
.top{position:sticky;top:0;z-index:20;background:var(--panel);border-bottom:1px solid var(--line)}
.bar{display:flex;align-items:center;gap:14px;padding:10px 18px;max-width:1500px;margin:0 auto}
.brand{font-weight:700;color:var(--ink);white-space:nowrap}.brand small{display:block;font-weight:400;color:var(--muted);font-size:.74rem;line-height:1.2}
.links{display:flex;gap:4px;flex-wrap:wrap;margin-left:auto}.links a{padding:6px 10px;border-radius:8px;color:var(--ink);font-size:.9rem}
.links a:hover,.links a.on{background:var(--soft);color:var(--accent);text-decoration:none}
.btn{border:1px solid var(--line);background:var(--panel);color:var(--ink);border-radius:8px;padding:6px 10px;font:inherit;font-size:.88rem;cursor:pointer}
.btn:hover{background:var(--soft)}.menu{display:none}
.draft{background:var(--warn-bg);color:var(--warn-ink);font-size:.82rem;text-align:center;padding:5px 12px}
.layout{display:grid;grid-template-columns:290px minmax(0,1fr);max-width:1500px;margin:0 auto}
.side{border-right:1px solid var(--line);padding:16px 14px 40px;position:sticky;top:84px;height:calc(100vh - 84px);overflow:auto}
.side input,.bigsearch input{width:100%;padding:9px 12px;border:1px solid var(--line);border-radius:10px;background:var(--panel);color:var(--ink);font:inherit;font-size:.92rem}
.side details{margin-top:8px}.side summary{cursor:pointer;font-size:.76rem;letter-spacing:.05em;text-transform:uppercase;color:var(--muted);padding:6px 4px;border-radius:6px}
.side summary:hover{background:var(--soft)}
.side a.c{display:flex;gap:8px;padding:5px 8px;border-radius:7px;font-size:.87rem;color:var(--ink);line-height:1.35}
.side a.c:hover{background:var(--soft);text-decoration:none}.side a.c.on{background:var(--soft);color:var(--accent);font-weight:600}
.side a.c code{flex:none;font-size:.74rem;color:var(--muted);background:none;padding:2px 0;min-width:62px}
.side .none{display:none;color:var(--muted);font-size:.86rem;padding:10px 6px}
main{padding:26px clamp(16px,3.5vw,48px) 90px;min-width:0}
.cols{display:grid;grid-template-columns:minmax(0,1fr) 210px;gap:36px}.cols.one{grid-template-columns:minmax(0,1fr)}
.toc{position:sticky;top:104px;align-self:start;font-size:.84rem;border-left:2px solid var(--line);padding-left:14px;max-height:calc(100vh - 130px);overflow:auto}
.toc b{display:block;font-size:.72rem;letter-spacing:.06em;text-transform:uppercase;color:var(--muted);margin-bottom:6px}
.toc a{display:block;padding:3px 0;color:var(--muted)}.toc a:hover{color:var(--accent)}
.crumb{color:var(--muted);font-size:.85rem;margin-bottom:6px}
h1{font-size:clamp(1.5rem,2.6vw,2.05rem);line-height:1.2;margin:.1em 0 .5em;letter-spacing:-.01em}
h2{font-size:1.28rem;margin:2em 0 .55em;padding-bottom:.3em;border-bottom:1px solid var(--line)}h3{font-size:1.06rem;margin:1.5em 0 .4em}h4{margin:1.2em 0 .3em}
p,li{max-width:78ch}li{margin:.2em 0}
.table-wrap{overflow-x:auto;margin:12px 0;border:1px solid var(--line);border-radius:10px;background:var(--panel)}
table{border-collapse:collapse;width:100%;font-size:.88rem}th,td{padding:8px 10px;text-align:left;vertical-align:top;border-bottom:1px solid var(--line)}
th{background:var(--th);font-weight:600;white-space:nowrap}tr:last-child td{border-bottom:none}td p,td li{max-width:none}
code{background:var(--tag);padding:1px 5px;border-radius:4px;font-size:.87em}pre{background:var(--panel);border:1px solid var(--line);padding:12px;border-radius:10px;overflow:auto;font-size:.8rem}pre code{background:none;padding:0}
.hero{background:var(--panel);border:1px solid var(--line);border-radius:16px;padding:26px clamp(18px,3vw,34px);box-shadow:var(--shadow)}
.hero p{color:var(--muted);margin:.3em 0 0}.hero h1{margin-bottom:.2em}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:10px;margin:18px 0 4px}
.stat{background:var(--soft);border-radius:12px;padding:12px 14px}.stat b{display:block;font-size:1.5rem;line-height:1.1}.stat span{font-size:.8rem;color:var(--muted)}
.bigsearch{margin:18px 0 0}.bigsearch input{padding:12px 14px;font-size:1rem}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:14px;margin:14px 0}
.card{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:14px 16px;box-shadow:var(--shadow)}
.card h3{margin:0 0 2px;font-size:1.02rem}.card .meta{color:var(--muted);font-size:.8rem;margin-bottom:8px}
a.card{display:block;color:var(--ink)}a.card:hover{border-color:var(--accent);text-decoration:none}a.card b{color:var(--accent)}a.card span{display:block;color:var(--muted);font-size:.86rem;margin-top:2px}
.semgrid{grid-template-columns:repeat(auto-fill,minmax(310px,1fr))}
.ci{display:flex;gap:8px;align-items:baseline;padding:4px 0;font-size:.89rem;border-top:1px dashed var(--line)}.ci:first-of-type{border-top:none}
.ci code{flex:none;min-width:74px;font-size:.76rem;background:none;color:var(--muted);padding:0}.ci .t{flex:1}.ci .n{flex:none;color:var(--muted);font-size:.78rem;white-space:nowrap}
.ci.other .t{color:var(--muted)}
.tag{display:inline-block;font-size:.7rem;padding:1px 7px;border-radius:999px;background:var(--tag);color:var(--muted);margin-left:6px;white-space:nowrap;vertical-align:middle}
.tag.moved{background:var(--warn-bg);color:var(--warn-ink)}.tag.new{background:var(--ok-bg);color:var(--ok-ink)}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0 18px}.chip{background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:6px 12px;font-size:.86rem}
.chip small{display:block;color:var(--muted);font-size:.68rem;letter-spacing:.05em;text-transform:uppercase}
.callout{background:var(--soft);border-left:4px solid var(--accent);border-radius:0 12px 12px 0;padding:12px 18px;margin:8px 0 20px}
.callout h2{border:none;margin:.2em 0 .3em;padding:0;font-size:1.05rem}.callout ul{margin:.3em 0;padding-left:1.2em}
.pn{display:flex;justify-content:space-between;gap:12px;margin-top:44px;padding-top:16px;border-top:1px solid var(--line);font-size:.92rem}
.tools{display:flex;gap:8px;flex-wrap:wrap;margin:0 0 6px}
.kv{display:grid;grid-template-columns:140px 1fr;gap:6px 14px;font-size:.92rem}.kv dt{font-weight:600}.kv dd{margin:0}
footer{color:var(--muted);font-size:.8rem;margin-top:50px;padding-top:14px;border-top:1px solid var(--line)}
.hide{display:none!important}
@media (max-width:1150px){.cols{grid-template-columns:minmax(0,1fr)}.toc{display:none}}
@media (max-width:880px){.layout{grid-template-columns:minmax(0,1fr)}.side{display:none;position:static;height:auto;border-right:none;border-bottom:1px solid var(--line)}
.side.open{display:block}.menu{display:inline-block}.links{display:none}.links.open{display:flex;position:absolute;top:100%;left:0;right:0;background:var(--panel);border-bottom:1px solid var(--line);padding:8px 12px}
.kv{grid-template-columns:1fr}}
@media print{.top,.side,.toc,.pn,.tools,.draft{display:none!important}.layout,.cols{display:block}body{background:#fff;color:#000}.table-wrap{border:none}th,td{border:1px solid #999}}
"""

JS = r"""
(function(){
var root=document.documentElement;
try{var s=localStorage.getItem('theme');if(s)root.setAttribute('data-theme',s);}catch(e){}
var SI=window.SI||{};
function hit(el,v){if(!v)return true;var hay=' '+(el.getAttribute('data-t')||'')+' '+(SI[el.getAttribute('data-c')]||'');
 return v.split(/\s+/).every(function(w){return hay.indexOf(' '+w)>=0||hay.indexOf('-'+w)>=0});}
function $(q,c){return (c||document).querySelector(q)}function $$(q,c){return Array.prototype.slice.call((c||document).querySelectorAll(q))}
var tb=$('#theme');if(tb)tb.addEventListener('click',function(){
 var cur=root.getAttribute('data-theme')||(matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light');
 var nxt=cur==='dark'?'light':'dark';root.setAttribute('data-theme',nxt);try{localStorage.setItem('theme',nxt);}catch(e){}});
var mb=$('.menu');if(mb)mb.addEventListener('click',function(){$('.side').classList.toggle('open');$('.links').classList.toggle('open');});
var pb=$('#print');if(pb)pb.addEventListener('click',function(){window.print();});
var q=$('#q');if(q){var opened=$$('.side details').map(function(d){return d.open});
 q.addEventListener('input',function(){var v=q.value.trim().toLowerCase(),n=0;
  $$('.side details').forEach(function(d,i){var any=false;$$('a.c',d).forEach(function(a){var ok=hit(a,v);a.classList.toggle('hide',!ok);if(ok){any=true;n++;}});
   d.classList.toggle('hide',!any);d.open=v?any:opened[i];});
  var none=$('.side .none');if(none)none.style.display=n?'none':'block';});}
var hq=$('#hq');if(hq)hq.addEventListener('input',function(){var v=hq.value.trim().toLowerCase();
 $$('.semcard').forEach(function(c){var any=false;$$('.ci',c).forEach(function(r){var ok=hit(r,v);r.classList.toggle('hide',!ok);if(ok)any=true;});c.classList.toggle('hide',!any);});
 var hn=$('#hnone');if(hn)hn.classList.toggle('hide',$$('.semcard:not(.hide)').length>0);});
var tq=$('#tq');if(tq)tq.addEventListener('input',function(){var v=tq.value.trim().toLowerCase();
 $$('tr[data-t]').forEach(function(r){r.classList.toggle('hide',!!v&&r.getAttribute('data-t').indexOf(v)<0);});});
})();
"""

GUIDE = """
<h1>How to read a synopsis</h1>
<p>Every course page follows the university's official synopsis layout. This page explains each part and the abbreviations used in the tables.</p>
<h2 id="parts">The parts of a synopsis</h2>
<div class="table-wrap"><table><thead><tr><th>Part</th><th>What it tells you</th></tr></thead><tbody>
<tr><td><b>Header</b></td><td>Semester in the revised plan, credit hours, contact hours per week, prerequisite and co-requisite. Titles, codes, credits and hours are the same as in the current syllabus.</td></tr>
<tr><td><b>What changes</b></td><td>What is kept from the current synopsis, what is removed or reduced, what is added, and whether the course moved semester. Read this first.</td></tr>
<tr><td><b>a. Rationale, b. Objectives</b></td><td>Why the course exists and what it sets out to do.</td></tr>
<tr><td><b>c. Course Learning Outcomes</b></td><td>What a student can do at the end, each with a weight. Weights total 100%.</td></tr>
<tr><td><b>d. Mapping</b></td><td>For each outcome: the programme outcome it serves, its level, the teaching-learning activities used and how it is assessed.</td></tr>
<tr><td><b>e. Course Content</b></td><td>Fifteen teaching weeks. Theory courses are split into Section A (mid-term) and Section B (semester-end examination). Labs list the weekly work, the supervised practical tests, project milestones and the viva.</td></tr>
<tr><td><b>f. Marks Distribution</b></td><td>The components that make up 100 marks.</td></tr>
<tr><td><b>g. Tools and AI-use level</b></td><td>Software and equipment needed, and how far AI tools may be used in each assessed component.</td></tr>
<tr><td><b>h. Learning Materials</b></td><td>Text books, reference books and official documentation.</td></tr>
</tbody></table></div>
<h2 id="abbr">Abbreviations</h2>
<div class="table-wrap"><table><thead><tr><th>Short form</th><th>Meaning</th></tr></thead><tbody>
<tr><td><b>CLO</b></td><td>Course Learning Outcome</td></tr>
<tr><td><b>PLO</b> (PLO1–PLO12)</td><td>Programme Learning Outcome, as defined in the syllabus (engineering knowledge, problem analysis, design, investigation, modern tools, society, sustainability, ethics, teamwork, communication, project management, lifelong learning)</td></tr>
<tr><td><b>TLA / TLS</b></td><td>Teaching-learning activities / teaching-learning strategy</td></tr>
<tr><td><b>DL</b></td><td>Domain and level of learning: C1–C6 cognitive (remember, understand, apply, analyse, evaluate, create), A1–A5 affective, P1–P7 psychomotor</td></tr>
<tr><td><b>KP</b> (K1–K8)</td><td>Knowledge profile</td></tr>
<tr><td><b>EP</b> (P1–P7)</td><td>Attribute of complex engineering problems</td></tr>
<tr><td><b>EA</b> (A1–A5)</td><td>Attribute of complex engineering activities</td></tr>
<tr><td><b>CIE</b></td><td>Continuous Internal Evaluation: attendance, class tests or continuous lab evaluation, and the mid-term</td></tr>
<tr><td><b>SEE</b></td><td>Semester End Examination, or the final examination or project of a lab</td></tr>
</tbody></table></div>
<h2 id="marks">Marks in every course</h2>
<div class="table-wrap"><table><thead><tr><th>Course type</th><th>Attendance</th><th>Continuous</th><th>Mid-term</th><th>Final</th></tr></thead><tbody>
<tr><td>Theory</td><td>10</td><td>10 (class tests, assignments, quizzes)</td><td>30</td><td>50 (written examination)</td></tr>
<tr><td>Lab or sessional</td><td>10</td><td>40 (weekly work and at least one supervised practical test)</td><td>–</td><td>50 (final examination or project, with an individual viva)</td></tr>
</tbody></table></div>
<h2 id="ai">AI-use levels</h2>
<div class="table-wrap"><table><thead><tr><th>Level</th><th>Meaning</th></tr></thead><tbody>
<tr><td><b>0</b></td><td>No AI assistance. All written examinations, quizzes, supervised practical tests and vivas.</td></tr>
<tr><td><b>1</b></td><td>AI as tutor: it may explain concepts and errors but may not write the solution.</td></tr>
<tr><td><b>2</b></td><td>AI as pair programmer, with disclosure: use is logged, output is tested, and the student defends every line.</td></tr>
<tr><td><b>3</b></td><td>AI is the subject: building, evaluating and operating AI systems.</td></tr>
</tbody></table></div>
<p>The full rules are on the <a href="rules.html">teaching, learning and assessment rules</a> page.</p>
"""


def build_site(ROOT, SEM, COURSES, SERVICE, read, md_to_html, section, rows_of, tla_rows, docx_path=None):
    site = os.path.join(ROOT, 'docs')  # GitHub Pages serves this folder
    if os.path.isdir(site):
        shutil.rmtree(site)
    os.makedirs(os.path.join(site, 'courses'))
    open(os.path.join(site, '.nojekyll'), 'w').close()
    docx_rel = None
    if docx_path and os.path.exists(docx_path):
        os.makedirs(os.path.join(site, 'downloads'))
        shutil.copy(docx_path, os.path.join(site, 'downloads', os.path.basename(docx_path)))
        docx_rel = 'downloads/' + os.path.basename(docx_path)

    import json
    stop = set('the and for with from that this are was not all each one two has have may can its into per over than then also only more most such used use uses using will must they their them which what when where who how any both own out off via'.split())
    idx = {}
    for c, (title, text) in COURSES.items():
        words = re.findall(r'[a-z0-9][a-z0-9+#./-]*[a-z0-9+#]|[a-z0-9]', text.lower())
        seen = []
        for w in words:
            if len(w) > 1 and w not in stop and w not in seen:
                seen.append(w)
        idx[c] = ' '.join(seen)
    open(os.path.join(site, 'search-index.js'), 'w', encoding='utf-8').write('window.SI=' + json.dumps(idx, ensure_ascii=False) + ';')

    plan = read('00-revised-plan.md')
    conv = md_to_html
    order = [c for _, codes in SEM for c in codes]
    semof = {c: s for s, codes in SEM for c in codes}
    tla = {r[1]: r for r in tla_rows()}

    # ---- data from the plan: every course of every semester
    semesters = []
    for m in re.finditer(r'### Semester (\d) — ([\d.]+) cr, (\d+) h\n\n(.*?)(?=\n### |\n## )', plan, re.S):
        rows = rows_of([l for l in m.group(4).split('\n') if l.startswith('|')])[1:]
        semesters.append((int(m.group(1)), m.group(2), m.group(3), rows))
    moves = rows_of([l for l in plan.split('### Why each course moved')[1].split('\n## ')[0].split('\n') if l.startswith('|')])[1:]
    moved_from = {}
    for n, _, _, rows in semesters:
        for r in rows:
            mm = re.search(r'Moved\*\* from semester (\d)', r[4]) if len(r) > 4 else None
            if mm:
                moved_from[r[0] if r[0] != 'CSE-48xy' else r[1]] = int(mm.group(1))

    def service_page(code):
        p = code.split('-')[0]
        if p in ('MATH', 'STAT'): return 'service-mathematics-and-statistics.html'
        if p in ('PHY', 'CHEM', 'ME'): return 'service-physics-chemistry-drawing.html'
        if p in ('ACC', 'ECON', 'MGT'): return 'service-business-courses.html'
        return None

    def meta(code):
        t = COURSES[code][1]
        lines = t.split('\n')
        h = next(i for i, l in enumerate(lines) if l.startswith('| Semester'))
        cols = [x.strip() for x in lines[h].strip().strip('|').split('|')]
        vals = [x.strip() for x in lines[h + 2].strip().strip('|').split('|')]
        return dict(zip(cols, vals))

    def keywords(code):
        t = COURSES[code][1]
        return ''  # full-text search uses search-index.js

    def section_text(t, name):
        m = re.search(r'^## %s\s*$(.*?)(?=^## |\Z)' % re.escape(name), t, re.S | re.M)
        return m.group(1).strip() if m else ''

    # ---- shared chrome
    TOP = [('index.html', 'Home'), ('plan.html', 'Revised plan'), ('bundles.html', 'Optional bundles'),
           ('tla.html', 'TLA and assessment'), ('rules.html', 'Rules'), ('guide.html', 'How to read')]

    def sidebar(active, up):
        o = ['<aside class="side"><input id="q" type="search" placeholder="Search courses, topics, tools…" aria-label="Search courses">',
             '<div class="none">No course matches.</div>']
        for label, codes in SEM:
            is_open = active in ['courses/%s.html' % c for c in codes]
            num = re.match(r'Semester (\d)', label)
            head = E(label)
            o.append('<details%s><summary>%s</summary>' % (' open' if is_open or (active == 'index.html' and label == 'Semester 1') else '', head))
            if num:
                o.append('<a class="c%s" data-t="%s" href="%ssemester-%s.html"><code>All</code>Semester %s overview</a>' % (
                    ' on' if active == 'semester-%s.html' % num.group(1) else '', E(label.lower()), up, num.group(1), num.group(1)))
            for c in codes:
                f = 'courses/%s.html' % c
                o.append('<a class="c%s" data-c="%s" data-t="%s" href="%s%s"><code>%s</code>%s</a>' % (
                    ' on' if active == f else '', c, E((c + ' ' + COURSES[c][0]).lower()), up, f, c, E(COURSES[c][0])))
            o.append('</details>')
        o.append('<details%s><summary>Other departments</summary>' % (' open' if active.startswith('service-') else ''))
        for slug, name in SERVICE:
            f = 'service-%s.html' % slug
            o.append('<a class="c%s" data-t="%s" href="%s%s">%s</a>' % (' on' if active == f else '', E(name.lower()), up, f, E(name)))
        o.append('</details></aside>')
        return '\n'.join(o)

    def page(fname, title, body, depth=0, crumb='', toc=None, tools=True):
        up = '../' * depth
        links = ''.join('<a href="%s%s"%s>%s</a>' % (up, f, ' class="on"' if f == fname else '', n) for f, n in TOP)
        if docx_rel:
            links += '<a href="%s%s" download>Word file</a>' % (up, docx_rel)
        toc_html = ''
        if toc:
            toc_html = '<nav class="toc" aria-label="On this page"><b>On this page</b>%s</nav>' % ''.join(
                '<a href="#%s">%s</a>' % (i, t) for i, t in toc)
        tools_html = '<div class="tools"><button class="btn" id="print" type="button">Print this page</button></div>' if tools else ''
        doc = (
            '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>%s · Revised Current Syllabus</title><meta name="description" content="Revised current syllabus (163 credits) of the B.Sc. in CSE programme: draft for department review.">'
            '<style>%s</style></head><body>'
            '<header class="top"><div class="bar"><button class="btn menu" type="button" aria-label="Menu">Menu</button>'
            '<a class="brand" href="%sindex.html">Revised Current Syllabus<small>B.Sc. in CSE · 163 credits</small></a>'
            '<nav class="links">%s</nav><button class="btn" id="theme" type="button" aria-label="Switch light or dark theme">Light / dark</button></div>'
            '<div class="draft">Draft for department review, 1 December 2026. Not an official university document.</div></header>'
            '<div class="layout">%s<main>%s<div class="cols%s"><div>%s%s'
            '<footer>Built from the Markdown sources in <code>curriculum/transition</code>. Course titles, codes, credit hours and contact hours are those of the current syllabus.</footer>'
            '</div>%s</div></main></div><script src="%ssearch-index.js"></script><script>%s</script></body></html>'
        ) % (E(title), CSS, up, links, sidebar(fname, up), ('<div class="crumb">%s</div>' % crumb) if crumb else '',
             '' if toc else ' one', tools_html, body, toc_html, up, JS)
        open(os.path.join(site, fname), 'w', encoding='utf-8').write(doc)

    def toc_of(h):
        return [(i, re.sub(r'<[^>]+>', '', t)) for i, t in re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', h)]

    def course_item(r, up=''):
        code, title, cr, hrs = r[0], r[1], r[2], r[3]
        note = r[4] if len(r) > 4 else ''
        tag = ''
        mm = re.search(r'Moved\*\* from semester (\d)', note)
        if mm:
            tag = '<span class="tag moved">moved from semester %s</span>' % mm.group(1)
        if code in COURSES:
            link, cls = '%scourses/%s.html' % (up, code), ''
        elif code == 'CSE-48xy':
            link, cls = up + 'bundles.html', ''
        else:
            sp = service_page(code)
            link, cls = (up + sp if sp else None), ' other'
            if not sp:
                tag += '<span class="tag">university course, unchanged</span>'
        t = '<a href="%s">%s</a>' % (link, E(title)) if link else E(title)
        return '<div class="ci%s" data-c="%s" data-t="%s"><code>%s</code><span class="t">%s%s</span><span class="n">%s cr · %s</span></div>' % (
            cls, code, E((code + ' ' + title).lower()), code, t, tag, cr, (hrs + ' h') if re.match(r'^[\d.]+$', hrs) else 'no classes')

    # ---- home
    crs = [float(s[1]) for s in semesters]
    intro = ('<div class="hero"><h1>B.Sc. in CSE: Revised Current Syllabus</h1>'
             '<p>The current 163-credit syllabus, revised so that students already enrolled graduate with the skills the new curriculum aims at. '
             'Course titles, codes, credit hours and contact hours are unchanged; content and semester placement are revised.</p>'
             '<div class="stats">'
             '<div class="stat"><b>163</b><span>credits, unchanged</span></div>'
             '<div class="stat"><b>%d</b><span>courses with a rewritten synopsis</span></div>'
             '<div class="stat"><b>%d</b><span>course moves between semesters</span></div>'
             '<div class="stat"><b>%s–%s</b><span>credits per semester</span></div>'
             '<div class="stat"><b>4</b><span>optional bundles tied to jobs</span></div></div>'
             '<div class="bigsearch"><input id="hq" type="search" placeholder="Find a course: try “database”, “Python”, “CSE-3532”, “Docker”…" aria-label="Find a course"></div></div>'
             ) % (len(COURSES), len(moves), ('%g' % min(crs)), ('%g' % max(crs)))
    start = [('plan.html', 'The revised plan', 'Rules, which course carries which skill, bridging for running batches, open points'),
             ('guide.html', 'How to read a synopsis', 'The parts of a course page and every abbreviation explained'),
             ('tla.html', 'TLA and assessment by course', 'Teaching-learning activities, assessment strategies and marks for every course'),
             ('bundles.html', 'Optional course bundles', 'Software and Cloud, AI and Data, Networks and Reliable Systems, Embedded and IoT')]
    if docx_rel:
        start.append((docx_rel, 'Download the Word file', 'The full curriculum in one document'))
    b = [intro, '<h2 id="start">Start here</h2><div class="grid">',
         ''.join('<a class="card" href="%s"><b>%s</b><span>%s</span></a>' % (f, n, d) for f, n, d in start), '</div>',
         '<h2 id="semesters">Semester by semester</h2><p>Select a course for its full synopsis, or a semester for its overview.</p>',
         '<p id="hnone" class="hide">No course matches that search.</p><div class="grid semgrid">']
    for n, cr, hrs, rows in semesters:
        b.append('<div class="card semcard"><h3><a href="semester-%d.html">Semester %d</a></h3><div class="meta">%s credits · %s class hours a week</div>%s</div>' % (
            n, n, cr, hrs, ''.join(course_item(r) for r in rows)))
    b.append('</div><h2 id="moves">What moved, and why</h2><div class="table-wrap"><table><thead><tr><th>Course</th><th>Semester</th><th>Reason</th></tr></thead><tbody>')
    for r in moves:
        b.append('<tr><td>%s</td><td style="white-space:nowrap">%s</td><td>%s</td></tr>' % (E(r[0]), E(r[1]), E(r[2])))
    b.append('</tbody></table></div>')
    b.append(conv('## Load before and after\n\n' + plan.split('### Load before and after')[1].split('### Why each course moved')[0]))
    page('index.html', 'Home', '\n'.join(b), toc=[('start', 'Start here'), ('semesters', 'Semester by semester'), ('moves', 'What moved, and why'), ('load-before-and-after', 'Load before and after')], tools=False)

    # ---- semester pages
    for n, cr, hrs, rows in semesters:
        b = ['<h1>Semester %d</h1><div class="chips"><div class="chip"><small>Credits</small>%s</div><div class="chip"><small>Class hours a week</small>%s</div><div class="chip"><small>Courses</small>%d</div></div>' % (n, cr, hrs, len(rows)),
             '<div class="card">%s</div>' % ''.join(course_item(r) for r in rows), '<h2 id="courses">What changes in each course</h2>']
        toc = [('courses', 'What changes in each course')]
        for r in rows:
            c = r[0]
            if c in COURSES:
                title, t = COURSES[c]
                tr = tla[c]
                b.append('<h3 id="%s"><a href="courses/%s.html">%s — %s</a></h3>' % (c.lower(), c, c, E(title)))
                b.append(conv(section_text(t, 'What changes')))
                b.append('<dl class="kv"><dt>Teaching-learning</dt><dd>%s</dd><dt>Assessment</dt><dd>%s</dd><dt>Marks</dt><dd>%s</dd></dl>' % (E(tr[3]), E(tr[4]), E(tr[5])))
        others = [r for r in rows if r[0] not in COURSES and r[0] != 'CSE-48xy']
        if others:
            b.append('<h2 id="others">Courses of other departments</h2><p>Their content is not rewritten. Mathematics, science and business courses have recommendation notes; university requirement courses are unchanged.</p><ul>')
            toc.append(('others', 'Courses of other departments'))
            for r in others:
                sp = service_page(r[0])
                b.append('<li><b>%s</b> %s%s</li>' % (r[0], E(r[1]), (' — <a href="%s">recommendations</a>' % sp) if sp else ''))
            b.append('</ul>')
        pn = '<div class="pn"><span>%s</span><span>%s</span></div>' % (
            ('<a href="semester-%d.html">← Semester %d</a>' % (n - 1, n - 1)) if n > 1 else '',
            ('<a href="semester-%d.html">Semester %d →</a>' % (n + 1, n + 1)) if n < 8 else '<a href="bundles.html">Optional bundles →</a>')
        page('semester-%d.html' % n, 'Semester %d' % n, '\n'.join(b) + pn, crumb='<a href="index.html">Home</a> › Semesters', toc=toc)

    # ---- optional bundles
    b = ['<h1>Optional course bundles</h1>', conv(plan.split('## 4. Optional courses: job-aligned bundles')[1].split('\n## 5.')[0])]
    toc = []
    for label, codes in SEM:
        if not label.startswith('Optional'):
            continue
        name = label.split(': ', 1)[1]
        slug = re.sub(r'[^a-z]+', '-', name.lower()).strip('-')
        toc.append((slug, name))
        b.append('<h2 id="%s">%s</h2><div class="grid">' % (slug, E(name)))
        for c in codes:
            m = meta(c)
            b.append('<a class="card" href="courses/%s.html"><b>%s</b><span>%s</span><span>%s credit · %s h a week</span></a>' % (
                c, c, E(COURSES[c][0]), E(m.get('Credit Hours', '')), E(re.sub(r'\s*\(.*', '', m.get('Contact Hours/Week', '')))))
        b.append('</div>')
    page('bundles.html', 'Optional bundles', '\n'.join(b), crumb='<a href="index.html">Home</a>', toc=toc)

    # ---- plan, rules, guide
    def link_codes(md):
        return re.sub(r'^\| ((?:CSE|EEE)-\d{4}) \|', lambda m: ('| [%s](courses/%s.html) |' % (m.group(1), m.group(1)))
                      if m.group(1) in COURSES else m.group(0), md, flags=re.M)
    pmd = re.sub(r'^Files in this folder:.*?(?=^## )', '', plan, flags=re.S | re.M)
    h = conv(link_codes(pmd))
    page('plan.html', 'Revised plan', h, crumb='<a href="index.html">Home</a>', toc=toc_of(h))
    h = conv(read('01-synopsis-format-and-rules.md'))
    page('rules.html', 'Teaching, learning and assessment rules', h, crumb='<a href="index.html">Home</a>', toc=toc_of(h))
    page('guide.html', 'How to read a synopsis', GUIDE, crumb='<a href="index.html">Home</a>',
         toc=[('parts', 'The parts of a synopsis'), ('abbr', 'Abbreviations'), ('marks', 'Marks in every course'), ('ai', 'AI-use levels')])

    # ---- TLA and assessment matrix
    b = ['<h1>Teaching-learning activities and assessment by course</h1>',
         '<p>Collected from the CLO mapping and the marks distribution of each synopsis. Select a course for its outcome-by-outcome mapping.</p>',
         '<div class="bigsearch" style="margin:0 0 8px"><input id="tq" type="search" placeholder="Filter: try “viva”, “project”, “practical test”, a course code…" aria-label="Filter the table"></div>']
    toc, cur = [], None
    for sem, c, title, tls, asg, comp in tla_rows():
        if sem != cur:
            if cur: b.append('</tbody></table></div>')
            sid = re.sub(r'[^a-z0-9]+', '-', sem.lower()).strip('-')
            toc.append((sid, sem))
            b.append('<h2 id="%s">%s</h2><div class="table-wrap"><table><thead><tr><th>Course</th><th>Teaching-learning activities</th><th>Assessment strategies</th><th>Marks (out of 100)</th></tr></thead><tbody>' % (sid, E(sem)))
            cur = sem
        b.append('<tr data-t="%s"><td><a href="courses/%s.html"><b>%s</b></a><br>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (
            E(' '.join((c, title, tls, asg, comp)).lower()), c, c, E(title), E(tls), E(asg), E(comp).replace('; ', '<br>')))
    b.append('</tbody></table></div>')
    page('tla.html', 'TLA and assessment', '\n'.join(b), crumb='<a href="index.html">Home</a>', toc=toc)

    # ---- course pages
    for i, c in enumerate(order):
        title, t = COURSES[c]
        m = meta(c)
        chips = []
        for label, key in (('Semester', 'Semester'), ('Credit hours', 'Credit Hours'), ('Contact hours a week', 'Contact Hours/Week'),
                           ('Type', 'Type'), ('Prerequisite', 'Prerequisite'), ('Co-requisite', 'Co-requisite'), ('ISCED', 'ISCED')):
            v = m.get(key, '')
            if v and v not in ('–', '-', 'None'):
                chips.append('<div class="chip"><small>%s</small>%s</div>' % (label, E(v)))
        parts = re.split(r'^## ', t, flags=re.M)[1:]
        body, toc = [], []
        for p in parts:
            name, _, rest = p.partition('\n')
            name = name.strip()
            if name == 'What changes':
                body.append('<div class="callout" id="what-changes"><h2>What changes</h2>%s</div>' % conv(rest.strip()))
                toc.append(('what-changes', 'What changes'))
            else:
                hh = conv('## ' + name + '\n' + rest)
                body.append(hh)
                toc += toc_of(hh)
        sem = semof[c]
        num = re.match(r'Semester (\d)', sem)
        semlink = '<a href="../semester-%s.html">%s</a>' % (num.group(1), sem) if num else '<a href="../bundles.html">%s</a>' % E(sem)
        pn = '<div class="pn"><span>%s</span><span>%s</span></div>' % (
            ('<a href="%s.html">← %s %s</a>' % (order[i - 1], order[i - 1], E(COURSES[order[i - 1]][0]))) if i else '',
            ('<a href="%s.html">%s %s →</a>' % (order[i + 1], order[i + 1], E(COURSES[order[i + 1]][0]))) if i + 1 < len(order) else '')
        page('courses/%s.html' % c, '%s %s' % (c, title),
             '<h1>%s <span style="font-weight:400">— %s</span></h1><div class="chips">%s</div>' % (c, E(title), ''.join(chips))
             + '<p style="font-size:.86rem;color:var(--muted);margin-top:-8px">New to this layout? See <a href="../guide.html">how to read a synopsis</a>.</p>'
             + '\n'.join(body) + pn,
             depth=1, crumb='<a href="../index.html">Home</a> › %s' % semlink, toc=toc)

    # ---- recommendations for other departments
    for slug, name in SERVICE:
        h = conv(read('service-courses', slug + '.md'))
        page('service-%s.html' % slug, name, h, crumb='<a href="index.html">Home</a> › Recommendations to other departments', toc=toc_of(h))
    return site
