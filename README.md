# B.Sc. in CSE — Revised Current Syllabus (draft)

A draft revision of the current 163-credit B.Sc. in CSE syllabus, prepared for department review on 1 December 2026. It is not an official university document.

Course titles, codes, credit hours and contact hours are unchanged. Content is revised for CSE and EEE courses, some courses change semester, and the three optional courses are grouped into job-aligned bundles.

**Website:** https://jamilasad.github.io/cse-revised-syllabus/

## Contents

| Path | What it is |
|---|---|
| `00-revised-plan.md` | Rules, revised semester plan, which course carries which skill, optional bundles, bridging for running batches, open points |
| `01-synopsis-format-and-rules.md` | Synopsis format, assessment structure, AI-use levels |
| `courses/` | One full synopsis per course (74 files) |
| `service-courses/` | Recommendations for courses taught by other departments |
| `all-courses-by-semester.md` | Every synopsis joined in semester order (generated) |
| `output/Revised_Current_Syllabus.docx` | The whole curriculum as a Word document (generated) |
| `docs/` | The website (generated; served by GitHub Pages) |
| `tools/` | Build scripts |

## Rebuilding

Edit the Markdown files, then run:

```
python3 tools/build_outputs.py
```

This needs Python 3 with `python-docx`. It rewrites the Word document and the `docs/` folder. Commit and push to update the website.
