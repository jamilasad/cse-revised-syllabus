# Synopsis Format and Rules

Every revised synopsis in `courses/` follows this format. It mirrors the official synopsis template of the current syllabus (sections a–g), written in Markdown.

## 1. Fixed facts

- Title, code, credit hours and contact hours are exactly those in `00-revised-plan.md`. The semester is the revised semester.
- A semester has **15 teaching weeks**. A theory course has 3 × 15 = 45 class hours for 3 credits (30 for 2 credits). A lab meets once a week for its contact hours.
- Prerequisites stay as listed in the current syllabus unless the synopsis states a correction.

## 2. Assessment structure (university rule, unchanged)

**Theory course (100 marks):** attendance 10, class tests/assignments/quizzes 10, mid-term 30, semester-end examination (SEE) 50.

- Content is split as in the official template: **Section A** (mid-term, 30 marks): segments 1–3, weeks 1–6. **Section B** (SEE, 50 marks): Group A (20 marks) segments 4–5; Group B (30 marks) segments 6–8; weeks 7–15.
- At least 60% of written marks test application, analysis, evaluation or design (reading and tracing code, finding defects, choosing between designs, working a case). At most 20% test recall.

**Lab or sessional course (100 marks):** attendance 10, continuous evaluation 40, final examination/project 50 (CIE 50 + SEE 50). Inside these totals every lab must contain:

- weekly lab work, recorded in the student's own Git repository (inside continuous evaluation);
- at least one **supervised practical test** on lab machines or at the bench, without AI assistance (inside continuous evaluation, at least 15 of the 40 marks);
- a final examination or project that includes an **individual viva** on the student's own work (at least 15 of the 50 marks). A student who cannot explain their submitted work does not get the project marks.

All tables must add up: marks to 100, weeks to 15, CLO weights to 100%.

## 3. AI-use levels

Each synopsis states the permitted level for each assessed component.

| Level | Meaning | Default use |
|---|---|---|
| 0 | No AI assistance | All written examinations, quizzes, supervised practical tests and vivas in every course; all work in semester-1 labs; Competitive Programming contests |
| 1 | AI as tutor: may explain concepts and errors, may not write the solution | Weekly lab work and assignments in semesters 2–4 |
| 2 | AI as pair programmer with disclosure: usage is logged, output is tested, the student defends every line | Projects from Software Development 1 onward; weekly lab work from semester 5 |
| 3 | AI is the material: building, evaluating and operating AI systems | Artificial Intelligence Lab, AI optional courses, the AI feature in Software Development 2 Lab |

## 4. Section order of a synopsis

```
# <CODE> — <Title exactly as in the syllabus>

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| ... (one row) |

## What changes
Three to six bullets: what is kept, what is removed or reduced, what is added, and the semester move if any. Each removal and addition gets a short reason.

## a. Course Rationale
One paragraph.

## b. Objectives
Three to five numbered objectives.

## c. Course Learning Outcomes (CLOs)
| # | CLO Description | Weightage (%) |   (3 to 5 CLOs; weights total 100)

## d. Mapping of CLO–PLO–DL–KP–EP–EA
| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
PLO1–PLO12 as defined in the syllabus; DL = Bloom level (C1–C6, A1–A5, P1–P7);
KP = K1–K8; EP = P1–P7; EA = A1–A5; use "–" where not applicable.

## e. Course Content
Theory: Section A / Section B headings with the eight segments, then a table
| Week | Topics | CLO |  covering weeks 1–15.
Lab: a table | Week | Lab work | Deliverable or check | CLO | covering weeks 1–15,
with the supervised practical test(s), project milestones and viva placed in named weeks.

## f. Marks Distribution
A table of components summing to 100 (section 2 above), then one line giving the
share of higher-order (apply and above) marks.

## g. Tools, environment and AI-use level
Software, hardware or cloud services needed; free or open-source options first.
The AI-use level for each assessed component.

## h. Learning Materials
Text books and reference books: author, title, edition, publisher, year.
Official documentation and free online texts where they are the best source.
```

## 5. Writing rules

- Write for the teacher who will run the course: concrete topics, named tools, checkable deliverables.
- Keep the fundamentals. Remove only what is legacy (obsolete tools, tools no employer uses), duplicated in another course, or outside the title.
- Carry every skill assigned to the course in section 3 of `00-revised-plan.md`.
- Each CLO starts with a measurable verb and is assessable by a named component.
- Cite only books and documentation you are sure exist, in their current edition. Leave ISBN out.
- Design for the actual intake: roughly 15% strong students, 60% mid-level, 25% below average. State what every passing student must be able to do; offer stretch work separately.
- Assume intake of 200–300 students per intake, separate lab sections of about 30, and ordinary lab PCs; say so where a course needs more (boards, cloud credit, GPU).
- Plain English. No marketing language.
