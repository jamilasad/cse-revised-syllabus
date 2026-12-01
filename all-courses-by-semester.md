# Revised Current Syllabus — All Course Synopses by Semester

Generated from the files in `courses/`. Edit those files, not this one.


---

# Semester 1

## CSE-1121 — Computer Programming 1

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 1 | 0613 | 3 | 3 | Core, Engineering | None | CSE-1122 (Computer Programming 1 Lab) |

### What changes
- Kept: the C core: types and operators, control flow, functions and recursion, arrays, strings, pointers, structures, dynamic memory and files.
- Reduced: goto, gets, rarely used format and storage-class detail, bit fields, long macro and preprocessor tricks, and flow-chart drawing as a stand-alone topic. Reason: little current use, and time is needed for the items below.
- Added: reading and tracing code as a taught skill (trace tables, stack and memory diagrams) and a debugging strategy (reproduce, isolate, hypothesise, check). Test-case design, compiler warnings and undefined behaviour are introduced. Reason: students must be able to find faults in code, including code they did not write.
- Added: a memory-model thread (stack, heap, static data, lifetime of variables) from week 8, which also prepares students for C++ and Data Structures.
- The old text listed the co-requisite as the lab with a wrong code; it is CSE-1122.

### a. Course Rationale
C is the language in which students first meet variables, memory and the cost of mistakes. The course teaches problem solving in small steps, then the C features needed to implement the solutions, with a clear picture of how the program lives in memory. Students read and trace code as much as they write it, so that they can debug and can judge code that tools or other people produce.

### b. Objectives
1. Break a problem into steps and express it as a C program.
2. Use control flow, functions, arrays and strings correctly.
3. Explain and use pointers, structures, dynamic memory and files with a correct memory model.
4. Trace code by hand and predict its output.
5. Apply a systematic strategy to find and fix defects.

### c. Course Learning Outcomes (CLOs)
| # | CLO Description | Weightage (%) |
|---|---|---|
| CLO1 | Explain C types, operators, expressions and input/output, and trace short programs by hand | 20 |
| CLO2 | Write C programs using control flow, functions, recursion, arrays and strings | 35 |
| CLO3 | Use pointers, structures, dynamic memory and files, and explain how data is laid out in memory | 30 |
| CLO4 | Diagnose and correct defects in given programs using tracing, test cases and a debugging strategy | 15 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA
| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| CLO1 | PLO1 | C2, C3 | K3 | – | – | Lecture, tracing drills in class | Quiz, mid-term |
| CLO2 | PLO1, PLO3 | C3, C4 | K3 | P1 | – | Worked problems, live coding, assignments | Assignment, mid-term, SEE |
| CLO3 | PLO1 | C3, C4 | K3 | – | – | Memory diagrams, worked problems | Quiz, SEE |
| CLO4 | PLO2, PLO12 | C4, C5 | K3 | – | – | "Find the bug" sessions, peer reading | Class test, SEE |

### e. Course Content

#### Section A (Mid-term, 30 marks): segments 1–3, weeks 1–6
1. Problem solving and C basics: algorithms, pseudocode, compile-run cycle, types, constants, variables, input/output.
2. Operators and expressions: precedence, type conversion, overflow and undefined behaviour; tracing expressions.
3. Control flow: if, switch, loops, break, continue; loop invariants informally; test-case design.

#### Section B (SEE, 50 marks)
**Group A (20 marks)**
4. Nested loops and problem patterns (counting, searching, accumulating, number problems).
5. Functions: parameters, return values, scope, recursion and the call stack, storage duration.

**Group B (30 marks)**
6. Arrays and strings: one and two dimensions, string library, arrays as function arguments.
7. Pointers, structures and dynamic memory: pointer arithmetic, pointers and arrays, struct, array of structs, malloc/free, memory diagrams, common memory errors.
8. Files and program organisation: text and binary files, command-line arguments, header files, simple macros, a short debugging strategy review.

| Week | Topics | CLO |
|---|---|---|
| 1 | Problem solving steps, pseudocode, C program structure, compile and run, types, variables | CLO1 |
| 2 | Input/output, operators, precedence, type conversion; trace tables | CLO1 |
| 3 | if, if-else, switch; designing test cases; reading compiler warnings | CLO1, CLO2 |
| 4 | Loops (while, do-while, for), break, continue; loop tracing | CLO2, CLO4 |
| 5 | Nested loops; common patterns: counting, sums, digit problems, primes | CLO2 |
| 6 | Revision, debugging strategy (reproduce, isolate, hypothesise, check); mid-term in week 7 | CLO4 |
| 7 | Functions: definition, call, parameters, prototypes, scope | CLO2 |
| 8 | Recursion, call stack diagrams, storage duration (stack, static) | CLO2, CLO3 |
| 9 | One-dimensional arrays, searching, simple sorting, arrays and functions | CLO2 |
| 10 | Two-dimensional arrays; strings, string library, arrays of strings | CLO2 |
| 11 | Pointers: address, dereference, pointer arithmetic, pointers and arrays, pointer parameters | CLO3 |
| 12 | Structures, arrays of structures, pointers to structures | CLO3 |
| 13 | Dynamic memory: malloc, calloc, realloc, free; leaks, dangling pointers, invalid access | CLO3, CLO4 |
| 14 | File handling (text, simple binary), command-line arguments, header files | CLO3 |
| 15 | Review: read and trace unseen programs, find defects, memory-model case | CLO1, CLO3, CLO4 |

### f. Marks Distribution
| Component | Marks |
|---|---|
| Attendance | 10 |
| Class tests, quizzes, assignments (at least two tracing quizzes) | 10 |
| Mid-term (Section A) | 30 |
| Semester-end examination | 50 |
| **Total** | **100** |

In the written papers at least 60% of marks test applying, tracing, finding defects and choosing between solutions; recall is at most 15%.

### g. Tools, environment and AI-use level
Free: gcc, a text editor or VS Code, Linux or WSL (as in the lab), an online C visualiser for memory diagrams (for example Python Tutor's C mode) for demonstration only.

AI level 0 for all components: written assessments, quizzes and assignments. Programming assignments are set to be done by hand and explained; students may not use AI to write or explain solutions in this course.

### h. Learning Materials
- Kernighan, B. W. and Ritchie, D. M., The C Programming Language, 2nd ed., Prentice Hall, 1988.
- King, K. N., C Programming: A Modern Approach, 2nd ed., W. W. Norton, 2008.
- Hanly, J. R. and Koffman, E. B., Problem Solving and Program Design in C, 8th ed., Pearson, 2016.
- Gottfried, B. S., Schaum's Outline of Programming with C, 3rd ed., McGraw-Hill, 2011 (kept from the current syllabus).
- Official documentation: GCC manual; the cppreference.com C reference.

## CSE-1122 — Computer Programming 1 Lab

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 1 | 0613 | 1.5 | 3 | Core, Engineering | None | CSE-1121 (Computer Programming 1) |

### What changes
- Kept: the C lab sequence (I/O, decisions, loops, functions, arrays, strings, pointers, structures, files) and the closing console project.
- Added: weeks 1–2 on the Linux command line, VS Code, gcc, the debugger (gdb) and Git/GitHub (init, add, commit, push, clone). Every later lab is kept in the student's own repository. Reason: the repository becomes the evidence of work for all later labs.
- Added: tracing on paper, a small input/expected-output test habit, and AddressSanitizer/valgrind for memory errors. Reason: students must be able to find their own errors.
- Reduced: bitwise operations shrink to one session inside the files week (they return in the microcontroller course). The old "IDE" outcome is replaced by command-line plus VS Code.
- Marks now include two supervised practical tests and an individual viva; the old 10-mark project/presentation split is replaced (rules in file 01).
- The old text listed the co-requisite as CSE-1221; the correct co-requisite is CSE-1121.

### a. Course Rationale
This is the first place a student writes and runs code, so it fixes habits for the whole degree. Students learn to work in a terminal, build with gcc, step through a program with a debugger, and save every piece of work in Git. They then implement the C concepts of CSE-1121 and finish with a small file-based program. No AI tool is used; the aim is that every student can write, trace and debug short C programs unaided.

### b. Objectives
1. Use the Linux shell, VS Code, gcc and gdb to build and debug C programs.
2. Keep all work in a Git repository and publish it to GitHub.
3. Solve problems in C using control flow, functions, arrays, strings, pointers, structures and files.
4. Trace code by hand and test programs against prepared inputs.
5. Build and explain a small multi-file console program.

### c. Course Learning Outcomes (CLOs)
| # | CLO Description | Weightage (%) |
|---|---|---|
| CLO1 | Use the shell, gcc, gdb and Git/GitHub to build, debug and version a C program | 15 |
| CLO2 | Write C programs using selection, loops, functions, arrays and strings | 35 |
| CLO3 | Write C programs using pointers, dynamic memory, structures and files | 25 |
| CLO4 | Trace, test and debug programs and explain their behaviour | 25 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA
| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| CLO1 | PLO5 | C3, P3 | K6 | – | – | Guided demo, paired work | Repository check, practical test |
| CLO2 | PLO1 | C3 | K3 | – | – | Worksheet, live coding, tracing sheets | Weekly lab work, practical test |
| CLO3 | PLO1, PLO3 | C3, C6 | K3 | P1 | – | Worksheet, mini-project | Practical test, project |
| CLO4 | PLO2, PLO12 | C4 | K3 | – | – | Debugging drills, peer code reading | Practical test, viva |

### e. Course Content
| Week | Lab work | Deliverable or check | CLO |
|---|---|---|---|
| 1 | Linux command line (ls, cd, mkdir, cp, mv, rm, cat, grep, pipes, man); VS Code; compile and run with gcc, flags -Wall -Wextra | Hello and sum programs compiled from the terminal | CLO1 |
| 2 | Git and GitHub: init, add, commit, push, clone, .gitignore, commit messages; create the lab repository | Repository with at least 3 commits visible to the teacher | CLO1 |
| 3 | Data types, operators, scanf/printf; reading compiler warnings; first trace tables | Tracing sheet plus program | CLO2, CLO4 |
| 4 | Selection: if, else, switch; boundary-value test cases | Programs with a test-case table | CLO2, CLO4 |
| 5 | Loops: for, while, do-while; number and pattern problems | Lab programs pushed | CLO2 |
| 6 | Nested loops; gdb basics: breakpoints, step, print, watch | Screenshot or log of a debugging session on a given buggy program | CLO1, CLO4 |
| 7 | Functions and recursion; reading the call stack in gdb. **Supervised practical test 1** (weeks 3–6 content; no AI, no notes) | Test marked in the lab | CLO2, CLO4 |
| 8 | Arrays: one and two dimensions, passing to functions, searching, simple sorting | Lab programs pushed | CLO2 |
| 9 | Strings and the string library; common off-by-one and terminator errors | Lab programs pushed | CLO2, CLO4 |
| 10 | Pointers: addresses, pointers and arrays, pointer arguments | Memory diagram sheet | CLO3 |
| 11 | Dynamic memory (malloc, free); AddressSanitizer or valgrind; project proposal | Leak-free program; one-page proposal in the repository | CLO3, CLO4 |
| 12 | Structures, array of structures; project design, split into functions and files | Project skeleton committed | CLO3 |
| 13 | File I/O (text files, simple bit operations); **Supervised practical test 2** (pointers, structures, files) | Test marked in the lab | CLO3, CLO4 |
| 14 | Project work: record-keeping program with menu, save/load, input checks, test script (input and expected output compared with diff) | Milestone: working core, at least 8 commits | CLO3, CLO4 |
| 15 | Project submission and **individual viva** | Demo plus questions on the student's own code | CLO3, CLO4 |

### f. Marks Distribution
| Component | Marks |
|---|---|
| Attendance | 10 |
| Weekly lab work, tracing sheets and repository (continuous evaluation) | 12 |
| Supervised practical tests (2 × 10, weeks 7 and 13) | 20 |
| Quizzes on reading and tracing code | 8 |
| Final project (design, working program, repository history) | 30 |
| Individual viva on the project and on short code snippets | 20 |
| **Total** | **100** |

About 70% of marks (apply and above) test application, analysis or creation; recall is under 10%. A student who cannot explain the project gets no project marks.

### g. Tools, environment and AI-use level
Ubuntu (lab image or WSL), gcc, gdb, valgrind or AddressSanitizer, VS Code, Git, a free GitHub account. Ordinary lab PCs; sections of about 30. Offline fallback: students may use a local Git repository and push when the network works.

AI level 0 for every component: weekly work, tests, project and viva. Teachers should state this on the first day and keep it in the lab rules.

### h. Learning Materials
- Kernighan, B. W. and Ritchie, D. M., The C Programming Language, 2nd ed., Prentice Hall, 1988.
- King, K. N., C Programming: A Modern Approach, 2nd ed., W. W. Norton, 2008.
- Hanly, J. R. and Koffman, E. B., Problem Solving and Program Design in C, 8th ed., Pearson, 2016.
- Chacon, S. and Straub, B., Pro Git, 2nd ed., Apress, 2014 (free online at git-scm.com/book).
- Official documentation: GCC manual, GDB manual, GitHub Docs.

## EEE-1121 — Basic Electrical Engineering

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 1 | 0713 | 3 | 3 | Core | None | EEE-1122 (Basic Electrical Engineering Lab) |

### What changes
- **Kept:** DC laws and analysis (KVL/KCL, nodal, mesh, source transformation, superposition, Thevenin, Norton, maximum power transfer), AC fundamentals, phasors, impedance, power and power factor, resonance, simple filters. These are the core of circuit analysis.
- **Shortened:** three-phase systems (two weeks reduced to a half-week overview), Y–Δ detail, non-sinusoidal waveform averaging and "properties of symmetrical networks". They are rarely needed by computing graduates and are covered again in EEE-2421 at overview level.
- **Added:** capacitors and inductors with first-order RC/RL transients (the missing link to digital timing, decoupling and supply behaviour); a short complex-number primer before phasors (students start S1 with only Mathematics I); magnetic circuits and transformers at overview level; electrical safety; how a computer power supply and battery packs relate to circuit laws.
- **Reframed:** examples come from computing hardware (LED current limiting, pull-up resistors, voltage dividers for sensors, supply rails, RC debounce) instead of generic power examples.
- No semester or credit change.

### a. Course Rationale
Every digital system is built on voltages, currents and energy. This course gives students the analysis methods they will use in Electronics, Digital Logic Design, microcontrollers and instrumentation, and explains why circuits behave as they do on a breadboard, on a power supply and in a battery-powered device.

### b. Objectives
1. Apply circuit laws and theorems to analyse DC resistive networks.
2. Explain energy and power in circuits and the behaviour of capacitors and inductors in transients.
3. Analyse single-phase AC circuits using phasors, impedance and power.
4. Describe resonance, simple filters, transformers and power-supply structure at a working level.
5. Follow basic electrical safety practice.

### c. Course Learning Outcomes (CLOs)
| # | CLO Description | Weightage (%) |
|---|---|---|
| 1 | Apply KVL, KCL, Ohm's law and power relations to DC circuits | 20 |
| 2 | Solve DC networks using nodal, mesh and network theorems | 30 |
| 3 | Analyse RC and RL first-order transient responses | 15 |
| 4 | Analyse AC circuits with phasors, impedance, power and resonance | 35 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA
| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| 1 | PLO1 | C3 | K3 | – | – | Lecture, worked examples | Quiz, mid-term |
| 2 | PLO1, PLO2 | C3, C4 | K3 | – | – | Problem-solving sessions, LTspice checks | Mid-term, class test |
| 3 | PLO1, PLO2 | C4 | K3 | – | – | Lecture, simulation | SEE Group A |
| 4 | PLO1, PLO2 | C3, C4 | K3 | – | – | Lecture, phasor tutorials | SEE Group B |

### e. Course Content
**Section A (Mid-term, 30 marks)**
1. Circuit elements and laws: charge, voltage, current, power and energy; sources (dependent and independent); Ohm's law, KVL, KCL; series/parallel; voltage and current dividers; Y–Δ conversion (CLO1)
2. Network analysis: nodal and mesh, supernode and supermesh, source transformation (CLO2)
3. Network theorems: superposition, Thevenin, Norton, maximum power transfer; examples with sensors and supply rails (CLO2)

**Section B (SEE, 50 marks)** — Group A (20 marks)
4. Capacitors, inductors and first-order transients: RC and RL step response, time constant, energy storage; decoupling and debounce examples (CLO3)
5. Signals and AC basics: waveforms, RMS, average, frequency and phase; complex-number primer, phasors, impedance (CLO4)

Group B (30 marks)
6. AC circuit analysis and power: nodal/mesh with phasors, real, reactive and apparent power, power factor, resonance, Q and bandwidth (CLO4)
7. Filters and magnetics: RC/RL low- and high-pass filters, frequency response, magnetic circuits, ideal transformer, overview of three-phase systems (CLO4)
8. Power systems for computing: safety and earthing, computer power supply (AC–DC, rails), batteries and charging, UPS overview (CLO1, CLO4)

| Week | Topics | CLO |
|---|---|---|
| 1 | Quantities, sources, Ohm's law, power and energy | 1 |
| 2 | KVL, KCL, dividers, Y–Δ | 1 |
| 3 | Nodal analysis, supernode | 2 |
| 4 | Mesh analysis, supermesh, source transformation | 2 |
| 5 | Superposition, Thevenin, Norton | 2 |
| 6 | Maximum power transfer; revision; mid-term | 2 |
| 7 | Capacitors and inductors | 3 |
| 8 | RC and RL transients | 3 |
| 9 | Waveforms, RMS, complex-number primer, phasors | 4 |
| 10 | Impedance, AC analysis with phasors | 4 |
| 11 | AC power, power factor | 4 |
| 12 | Resonance, filters, frequency response | 4 |
| 13 | Magnetic circuits, transformer, three-phase overview | 4 |
| 14 | Computer power supply, batteries, safety | 1, 4 |
| 15 | Integrated problems and review | 1–4 |

### f. Marks Distribution
| Component | Marks |
|---|---|
| Attendance | 10 |
| Class tests / assignments / quizzes | 10 |
| Mid-term (Section A) | 30 |
| Semester-end examination (Section B) | 50 |
| **Total** | **100** |

At least 60% of written marks test application, analysis or design; at most 20% recall. Every passing student must solve a two-source DC network and a series RLC AC circuit unaided; stretch problems cover more complex networks and AC power.

### g. Tools, environment and AI-use level
LTspice or Tinkercad Circuits for checking answers; free online phasor and circuit calculators for self-study. No hardware beyond the lab.

| Component | AI-use level |
|---|---|
| Quizzes, class tests, mid-term, SEE | 0 |
| Assignments | 0 (no AI on graded work in semester 1) |

### h. Learning Materials
- Alexander, C. K. and Sadiku, M. N. O. *Fundamentals of Electric Circuits*, 7th ed., McGraw-Hill, 2020.
- Boylestad, R. L. *Introductory Circuit Analysis*, 13th ed., Pearson, 2016.
- Nilsson, J. W. and Riedel, S. A. *Electric Circuits*, 11th ed., Pearson, 2019.
- Theraja, B. L. *A Textbook of Electrical Technology, Vol. I*, S. Chand (existing reference).
- Free: LTspice documentation (Analog Devices); MIT OpenCourseWare 6.002 circuits notes.

## EEE-1122 — Basic Electrical Engineering Lab

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 1 | 0713 | 1.5 | 3 | Core | None | EEE-1121 (Basic Electrical Engineering) |

### What changes
- **Kept:** instruments, verification of Ohm's, KCL/KVL, superposition, Thevenin; RLC and filter experiments.
- **Reduced:** three weeks of Proteus introduction becomes a simulation step in every experiment (Tinkercad or LTspice before the bench). Proteus needs a licence; the free tools do not.
- **Added:** RC/RL transients on the oscilloscope, AC measurements (RMS, phase, impedance), a supervised practical test and an individual viva.
- **Marks table fixed:** the current table lists a quiz of 10 and a mid-term of 30 marks, but the entries in the rows (Understand, Apply and so on) do not sum to those totals. The new table below sums to 100 and matches the rule of the format file.
- Ties each experiment to a computing example (LED resistor, divider for a sensor, debounce RC).

### a. Course Rationale
Students must be able to build a circuit, measure it and explain why the result differs from calculation. The lab makes the theory of EEE-1121 visible and gives the instrument skills used in every later hardware lab.

### b. Objectives
1. Use the multimeter, oscilloscope, function generator and power supply correctly and safely.
2. Verify circuit laws and theorems and compare theory, simulation and measurement.
3. Observe transient and AC behaviour of R, L, C circuits.
4. Report results with units, tolerance and a statement of error.

### c. Course Learning Outcomes (CLOs)
| # | CLO Description | Weightage (%) |
|---|---|---|
| 1 | Operate bench instruments correctly and safely | 20 |
| 2 | Verify circuit laws and theorems on hardware and in simulation and explain differences | 30 |
| 3 | Measure transient and AC quantities on an oscilloscope | 30 |
| 4 | Report experiments clearly and defend them in a viva | 20 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA
| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| 1 | PLO5 | P2, P3 | K6 | – | – | Demonstration then guided practice | Practical test |
| 2 | PLO1, PLO4 | C3, C4 | K3, K6 | – | – | Simulate first, then bench | Lab reports |
| 3 | PLO4, PLO5 | C3, P3 | K6 | – | – | Oscilloscope experiments | Lab reports, practical test |
| 4 | PLO10 | C5, A2 | K6 | – | – | Report writing, viva | Reports, viva |

### e. Course Content
| Week | Lab work | Deliverable or check | CLO |
|---|---|---|---|
| 1 | Instruments: multimeter, power supply, breadboard, safety | Measurement log | 1 |
| 2 | Oscilloscope and function generator basics | Waveform measurements | 1 |
| 3 | Ohm's law, resistor colour code, tolerance | Table and error | 2 |
| 4 | KCL and KVL; voltage divider for a sensor | Simulation and bench comparison | 2 |
| 5 | Series/parallel and Y–Δ networks | Report | 2 |
| 6 | Superposition | Report | 2 |
| 7 | Thevenin and Norton; maximum power transfer | Report | 2 |
| 8 | **Supervised practical test 1** (build and measure a given circuit; no AI) | 15 marks | 1, 2 |
| 9 | Capacitor charging and discharging on the oscilloscope; time constant | Measured τ against calculated | 3 |
| 10 | RL transient; inductor behaviour | Report | 3 |
| 11 | AC measurements: RMS, phase, frequency | Table | 3 |
| 12 | Series RLC; impedance and resonance | Resonance curve | 3 |
| 13 | RC low-pass and high-pass filters; frequency response | Bode sketch | 3 |
| 14 | Transformer overview and rectifier-supply demonstration; revision | Short report | 3 |
| 15 | Final practical and **individual viva** | Bench task and viva | 1–4 |

Each experiment from week 3 is preceded by a simulation (Tinkercad or LTspice) submitted before the lab.

### f. Marks Distribution
| Component | Marks |
|---|---|
| Attendance | 10 |
| Weekly lab work and reports | 20 |
| Supervised practical test (week 8) | 15 |
| Quiz | 5 |
| Final practical exam | 30 |
| Individual viva | 20 |
| **Total** | **100** |

Continuous evaluation 40 (20 + 15 + 5); final examination 50 (30 + 20). About 60% of marks are apply and above.

### g. Tools, environment and AI-use level
Bench supplies, multimeters, oscilloscopes, function generators, breadboards; Tinkercad Circuits and LTspice (free). Sections of about 30, working in pairs or threes.

| Component | AI-use level |
|---|---|
| Lab reports and simulations | 0 (no AI in semester 1) |
| Practical test, final exam, viva | 0 |

### h. Learning Materials
- Alexander, C. K. and Sadiku, M. N. O. *Fundamentals of Electric Circuits*, 7th ed., McGraw-Hill, 2020.
- Boylestad, R. L. *Introductory Circuit Analysis*, 13th ed., Pearson, 2016.
- Instrument manuals (Keysight, Rigol or the department's models); LTspice documentation.


---

# Semester 2

## CSE-1221 — Computer Programming 2

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 2 | 0613 | 3 | 3 | Core, Engineering | CSE-1121 (Computer Programming 1) | CSE-1222 (Computer Programming 2 Lab) |

### What changes
- Kept: classes, constructors/destructors, overloading, inheritance, virtual functions, templates, exceptions, STL, file I/O.
- Added: RAII and the rule of three/five, smart pointers, move semantics in outline, const correctness, and C++17 idioms (auto, range-for, structured bindings, std::optional, std::string_view only where simple). Reason: this is how C++ is written in industry and it makes memory errors rarer.
- Added: introduction to design: cohesion, coupling, interfaces and abstract classes, composition versus inheritance, and a short comparison with other languages' classes. Reason: students need to choose designs, not only write syntax.
- Reduced: unions, multiple and virtual-base inheritance detail, overload ambiguity rules, friend-function overloading, old-style exception specifications, low-level stream formatting. Reason: rare in practice.
- STL gets more time (containers and algorithms with lambdas) because Data Structures and Competitive Programming use it from semester 2–3.

### a. Course Rationale
Object-oriented programming is the main way large programs are organised. This course teaches C++ as a language with explicit resource ownership, so that students understand what objects cost and when they are created and destroyed. It adds the standard library and the first ideas of good class design, giving a base for Data Structures, Software Development and later systems courses.

### b. Objectives
1. Design classes that manage their own resources safely.
2. Use inheritance and polymorphism where they fit, and prefer composition where they do not.
3. Write generic code with templates and use STL containers and algorithms.
4. Handle errors with exceptions and handle files with streams.
5. Judge a small class design for cohesion and clarity.

### c. Course Learning Outcomes (CLOs)
| # | CLO Description | Weightage (%) |
|---|---|---|
| CLO1 | Explain object lifetime and write classes with constructors, destructors, copy/move and operator overloads | 30 |
| CLO2 | Apply inheritance, virtual functions and abstract interfaces to model a problem | 25 |
| CLO3 | Use templates, STL containers and algorithms, and exceptions in programs | 30 |
| CLO4 | Evaluate small class designs for cohesion and coupling and suggest improvements | 15 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA
| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| CLO1 | PLO1 | C2, C3 | K3, K4 | – | – | Lecture, trace-the-lifetime exercises | Quiz, mid-term |
| CLO2 | PLO1, PLO3 | C3, C4 | K4 | P1 | – | Worked designs, code reading | Assignment, mid-term, SEE |
| CLO3 | PLO1, PLO5 | C3, C4 | K4 | – | – | Live coding, problem sheets | Class test, SEE |
| CLO4 | PLO3, PLO12 | C5 | K4 | P1 | – | Design critique in class | Class test, SEE |

### e. Course Content

#### Section A (Mid-term, 30 marks): segments 1–3, weeks 1–6
1. From C to C++: references, namespaces, std::string and vector, classes and objects, access control.
2. Object lifetime: constructors, destructors, initialiser lists, copy, assignment, RAII, rule of three/five.
3. Overloading and ownership: function and operator overloading, const correctness, smart pointers (unique_ptr, shared_ptr), move semantics in outline.

#### Section B (SEE, 50 marks)
**Group A (20 marks)**
4. Inheritance: base and derived classes, constructor order, access, slicing.
5. Polymorphism: virtual functions, abstract classes, interfaces, dynamic dispatch, virtual destructors.

**Group B (30 marks)**
6. Templates and the STL: function and class templates, containers, iterators, algorithms, lambdas.
7. Exceptions, streams and file I/O: throw/catch, exception safety with RAII, text and binary files.
8. Introduction to design: cohesion, coupling, composition versus inheritance, interfaces, a small case study.

| Week | Topics | CLO |
|---|---|---|
| 1 | C++ versus C, references, std::string, vector, namespaces | CLO1 |
| 2 | Classes and objects, access control, member functions, const members | CLO1 |
| 3 | Constructors, destructors, initialiser lists; tracing object lifetime | CLO1 |
| 4 | Copy, assignment, RAII, rule of three/five; dynamic array class | CLO1 |
| 5 | Function and operator overloading; const correctness | CLO1 |
| 6 | Smart pointers, ownership, move semantics in outline; revision | CLO1 |
| 7 | Inheritance: derived classes, constructor order, protected, slicing | CLO2 |
| 8 | Multilevel and hierarchical inheritance; "is-a" versus "has-a" | CLO2, CLO4 |
| 9 | Virtual functions, abstract classes, interfaces, virtual destructors | CLO2 |
| 10 | Function and class templates; template specialisation in outline | CLO3 |
| 11 | STL containers (vector, deque, list, map, set, unordered_map) and iterators; choosing a container | CLO3 |
| 12 | STL algorithms, lambdas, comparators, ranges of standard use | CLO3 |
| 13 | Exceptions: throw, catch, standard exceptions, exception safety | CLO3 |
| 14 | Streams and file I/O; formatted output; reading and writing records | CLO3 |
| 15 | Design: cohesion, coupling, interfaces; a design critique case; review | CLO4 |

### f. Marks Distribution
| Component | Marks |
|---|---|
| Attendance | 10 |
| Class tests, quizzes, assignments | 10 |
| Mid-term (Section A) | 30 |
| Semester-end examination | 50 |
| **Total** | **100** |

At least 60% of written marks are apply, analyse or evaluate (for example, predict the output and the order of constructor calls, find the leak or slicing bug, choose between inheritance and composition); recall at most 15%.

### g. Tools, environment and AI-use level
g++ or clang with C++17, Compiler Explorer for demonstration (free), the lab IDE. Nothing else is needed.

AI level 1 (tutor only) for assignments, with a one-line note of how it was used; level 0 for class tests, mid-term and SEE.

### h. Learning Materials
- Stroustrup, B., A Tour of C++, 3rd ed., Addison-Wesley, 2022.
- Stroustrup, B., Programming: Principles and Practice Using C++, 2nd ed., Addison-Wesley, 2014.
- Lippman, S., Lajoie, J. and Moo, B., C++ Primer, 5th ed., Addison-Wesley, 2012.
- Lafore, R., Object-Oriented Programming in C++, 4th ed., Sams, 2002.
- Online: cppreference.com; the C++ Core Guidelines (isocpp.github.io/CppCoreGuidelines).

## CSE-1222 — Computer Programming 2 Lab

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 2 | 0613 | 1.5 | 3 | Core, Engineering | CSE-1122 (Computer Programming 1 Lab) | CSE-1221 (Computer Programming 2) |

### What changes
- Kept: the C++ lab sequence (classes, constructors, overloading, inheritance, virtual functions, templates, STL, exceptions, files).
- Added: every weekly submission goes through GitHub (commits, pull request to the teacher's repository from week 8), and unit tests with doctest or Catch2 are introduced in week 4. Reason: testing and version control become routine habits before Data Structures.
- Added: a small OOP project (about 4 weeks) with an individual viva. The old "external participation" marks are removed.
- Reduced: unions, friend-function drills, overload-ambiguity exercises, and exception specifications.
- Modern C++17 style: std::string, std::vector, smart pointers, range-for, auto; raw new/delete only in the RAII weeks.

### a. Course Rationale
Students move from C to C++ and learn to model a problem as classes. The lab builds the habit of small tested units, reviewed through GitHub, and ends with a project that every student has to explain alone. Tests are written without AI; other lab work may use AI only as a tutor.

### b. Objectives
1. Implement classes with correct construction, copying and destruction (RAII).
2. Use inheritance, virtual functions and templates in working programs.
3. Use STL containers and algorithms instead of hand-written loops where suitable.
4. Write unit tests for each class and keep all work in GitHub.
5. Deliver and defend a small object-oriented project.

### c. Course Learning Outcomes (CLOs)
| # | CLO Description | Weightage (%) |
|---|---|---|
| CLO1 | Implement classes with constructors, destructors, operators and RAII resource handling | 25 |
| CLO2 | Apply inheritance, polymorphism, templates and exceptions in programs | 25 |
| CLO3 | Use STL containers, algorithms and file streams to solve problems | 20 |
| CLO4 | Write and run unit tests and manage work through Git and GitHub | 15 |
| CLO5 | Design, build and defend a small object-oriented application | 15 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA
| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| CLO1 | PLO1, PLO5 | C3 | K3, K4 | – | – | Guided exercises, live coding | Weekly work, practical test |
| CLO2 | PLO1, PLO3 | C3, C4 | K4 | P1 | – | Exercises, code reading | Weekly work, practical test |
| CLO3 | PLO5 | C3 | K4 | – | – | Problem sheets | Weekly work, practical test |
| CLO4 | PLO5, PLO9 | C3, P3 | K6 | – | A1 | Pull-request review | Repository check, tests |
| CLO5 | PLO3, PLO10 | C6 | K4 | P1 | A2 | Mini-project, demo | Project, viva |

### e. Course Content
| Week | Lab work | Deliverable or check | CLO |
|---|---|---|---|
| 1 | C++ I/O, references, std::string, vector, Makefile or CMake build | Programs pushed to GitHub | CLO3, CLO4 |
| 2 | Classes and objects, access control, constructors, destructors | Class with invariants | CLO1 |
| 3 | Copy constructor, assignment, RAII for a dynamic array, rule of three/five | Leak-free class (checked with a sanitizer) | CLO1 |
| 4 | Unit tests with doctest or Catch2: test cases, assertions, edge cases | Tests for week 2–3 classes | CLO4 |
| 5 | Operator overloading, const correctness | Fraction or Vector class with tests | CLO1, CLO4 |
| 6 | Inheritance and constructors in derived classes | Shape or account hierarchy | CLO2 |
| 7 | Virtual functions, abstract classes, unique_ptr and polymorphic containers. **Supervised practical test 1** (classes and tests; no AI) | Test marked in the lab | CLO1, CLO2 |
| 8 | Templates: function and class templates; pull request workflow | One pull request reviewed by a peer | CLO2, CLO4 |
| 9 | STL containers: vector, map, set, deque; iterators | Word-frequency or record-search program | CLO3 |
| 10 | STL algorithms, lambdas, comparators | Sorting and searching tasks with tests | CLO3 |
| 11 | Exceptions and error handling; file I/O streams | Program that loads and saves records safely | CLO2, CLO3 |
| 12 | Project: proposal, class design on paper (responsibilities, interfaces) | Design note and class sketch in repository | CLO5 |
| 13 | Project: core implementation with tests; **Supervised practical test 2** (STL, exceptions, files) | Test marked in the lab | CLO3, CLO5 |
| 14 | Project: files, error handling, polish, README | Milestone: tagged release with README | CLO5 |
| 15 | Project submission and **individual viva** | Demo plus questions on own code | CLO5 |

### f. Marks Distribution
| Component | Marks |
|---|---|
| Attendance | 10 |
| Weekly lab work and GitHub history | 15 |
| Supervised practical tests (2 × 10, weeks 7 and 13) | 20 |
| Quizzes / code-reading | 5 |
| Project (design, tests, working program, repository) | 30 |
| Individual viva | 20 |
| **Total** | **100** |

About 65% of marks are apply and above; recall under 10%.

### g. Tools, environment and AI-use level
g++ or clang (C++17), CMake or Make, doctest or Catch2 (both free), Git, GitHub, AddressSanitizer. Ordinary lab PCs; sections of about 30.

AI level 0 for the supervised tests, viva and the unit-test writing exercises; level 1 (tutor only: may explain concepts and compiler errors, may not write the solution) for other weekly work and the project. Students note in the README if a tutor was used.

### h. Learning Materials
- Stroustrup, B., A Tour of C++, 3rd ed., Addison-Wesley, 2022.
- Stroustrup, B., Programming: Principles and Practice Using C++, 2nd ed., Addison-Wesley, 2014.
- Lippman, S., Lajoie, J. and Moo, B., C++ Primer, 5th ed., Addison-Wesley, 2012.
- Lafore, R., Object-Oriented Programming in C++, 4th ed., Sams, 2002 (kept from the current list).
- Online: cppreference.com, the C++ Core Guidelines, doctest and Catch2 documentation.

## CSE-1230 — Competitive Programming 1

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 2 | 0613 | 1 | 2 (lab) | Core, Engineering | CSE-1122 (Computer Programming 1 Lab) | None |

### What changes
- Kept: the full practice volume. Students keep solving Codeforces-rated problems (about 800–1200) weekly as the practice ladder. Topics: complexity, STL, sorting, binary search, prefix sums, two pointers, basic number theory, greedy, simple recursion.
- Changed: marks no longer come from Codeforces rating, contest rank or solve counts, because AI tools now solve such problems. Marks come only from supervised contests on the department's own judge (no AI) and from an individual viva where the student explains and upsolves solutions. Ladder progress is logged and used as the reading list for the viva, with no marks of its own.
- Removed: the old linked-list, bubble-sort and sorting-theory weeks (now in Data Structures) and graph/tree/DP weeks (now in Competitive Programming 2 and Algorithms). Reason: duplication, and the course now fits semester 2.
- Added: a small routine of problem reading, writing the approach in words before code, stress testing with a brute force, and writing a short post-mortem. Reason: this builds understanding that AI cannot supply in a contest room.

### a. Course Rationale
Employers test problem solving under time pressure, and algorithmic fluency comes from regular practice. This course keeps that practice but measures what a student can do alone: solve unseen problems in a supervised room and explain their own solutions. The language is C++ with the STL, which students meet in CSE-1221.

### b. Objectives
1. Build a weekly habit of reading, solving and reviewing problems.
2. Estimate time complexity before coding and choose a suitable approach.
3. Use STL containers and algorithms fluently in contest code.
4. Apply sorting, binary search, prefix sums, two pointers, greedy and simple number theory.
5. Explain a solution, including why it is correct and how fast it runs.

### c. Course Learning Outcomes (CLOs)
| # | CLO Description | Weightage (%) |
|---|---|---|
| CLO1 | Estimate complexity from limits and choose a feasible approach for a problem | 20 |
| CLO2 | Solve rated 800–1200 problems on sorting, searching, prefix sums, two pointers, greedy and basic number theory under supervised contest conditions | 40 |
| CLO3 | Use C++ STL containers and algorithms correctly in contest code | 15 |
| CLO4 | Explain, justify and upsolve own solutions orally and in writing | 25 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA
| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| CLO1 | PLO2 | C3, C4 | K3 | P1 | – | Mini-lecture, worked estimation | Contest, viva |
| CLO2 | PLO1, PLO2 | C3, C4 | K3 | P1 | – | Weekly ladder practice, in-lab contests | Supervised contests |
| CLO3 | PLO5 | C3 | K4 | – | – | Demo, practice | Supervised contests |
| CLO4 | PLO10, PLO12 | C5, A3 | K3 | – | – | Upsolving, peer explanation | Viva, post-mortem |

### e. Course Content
Each week: 20 minutes of teaching, an 80-minute lab session, and a practice ladder of about 6–8 problems (rated 800–1200) done outside class. The ladder is logged in the student's repository with a one-paragraph note for each problem the student could not solve in the contest.

| Week | Lab work | Deliverable or check | CLO |
|---|---|---|---|
| 1 | Contest setup, judge, fast input/output, reading constraints; complexity and limits | Practice contest 0 (unmarked) | CLO1 |
| 2 | STL containers: vector, set, map, pair, stack, queue, priority_queue | Ladder log | CLO3 |
| 3 | Sorting and comparators; sort-then-scan problems | Ladder log | CLO2, CLO3 |
| 4 | Binary search: search on index, lower_bound, upper_bound | Ladder log | CLO2 |
| 5 | Prefix sums and difference arrays | Ladder log | CLO2 |
| 6 | Two pointers and sliding window | Ladder log | CLO2 |
| 7 | **Supervised contest 1** (weeks 1–6, department judge, no AI, 4 problems, 2 hours) | Contest result | CLO2 |
| 8 | Upsolving and viva practice: explain the contest solutions aloud | Written post-mortem for each unsolved problem | CLO4 |
| 9 | Greedy algorithms and exchange arguments | Ladder log | CLO2, CLO4 |
| 10 | Basic number theory: divisibility, gcd, sieve, modular arithmetic | Ladder log | CLO2 |
| 11 | Simple recursion and brute force; generating subsets and permutations | Ladder log | CLO2 |
| 12 | Binary search on the answer; mixed sets | Ladder log | CLO2 |
| 13 | **Supervised contest 2** (weeks 7–12) | Contest result | CLO2 |
| 14 | Stress testing with brute force; debugging wrong answers; time-limit analysis | Test generator in the repository | CLO1, CLO4 |
| 15 | Final supervised contest and individual viva (each student explains two of their own solutions and answers questions on a third) | Contest result and viva record | CLO2, CLO4 |

(The marks table below lists contest 1, contest 2 and the final contest together with the viva.)

### f. Marks Distribution
| Component | Marks |
|---|---|
| Attendance | 10 |
| Weekly viva-style explanations and written post-mortems (continuous evaluation) | 15 |
| Supervised contest 1 (week 7, level 0) | 15 |
| Supervised contest 2 (week 13, level 0) | 10 |
| Final supervised contest (week 15) | 20 |
| Individual viva on own solutions (week 15) | 30 |
| **Total** | **100** |

Codeforces rating, solved-problem counts and rank carry no marks. About 80% of the marks are apply and above. The two contests inside continuous evaluation total 25 supervised marks (at least 15 required); the final viva carries 30 marks (at least 15 required). A student who cannot explain a submitted solution loses the marks for it.

### g. Tools, environment and AI-use level
C++17 with g++, the department's judge (for example DOMjudge, free), a Codeforces account for practice. Lab PCs with internet blocked or filtered during contests. Sections of about 30.

AI level 0 for all contests, post-mortems done in class, and the viva. Practice outside class may use AI as a tutor after an honest attempt, but this earns no marks and is not assessed.

### h. Learning Materials
- Halim, S., Halim, F. and Effendy, S., Competitive Programming 4, Book 1 and Book 2, Lulu, 2020–2022.
- Laaksonen, A., Competitive Programmer's Handbook, free draft, 2018 (cses.fi/book).
- Laaksonen, A., Guide to Competitive Programming, 2nd ed., Springer, 2020.
- Practice: Codeforces problem set (800–1200), CSES Problem Set, AtCoder Beginner Contests; cppreference.com.

## EEE-1221 — Electronics

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 2 | 0714 | 3 | 3 | Core | EEE-1121 (Basic Electrical Engineering) | EEE-1222 (Electronics Lab; the existing synopsis calls it "Electronic Device and Circuit Lab") |

### What changes
- **Kept:** semiconductor basics, diodes and rectifiers, BJT and FET characteristics, op-amp fundamentals and circuits, switching circuits and oscillators.
- **Shortened:** BJT biasing and small-signal analysis (two weeks to under one), JFET theory, Hartley and phase-locked-loop oscillators, precision rectifiers, multivibrator analysis. Hand analysis of bias networks adds little for a computing graduate.
- **Emphasised:** the MOSFET as switch and amplifier, because digital logic is CMOS.
- **Added:** CMOS logic gates and logic-family characteristics (noise margin, fan-out, propagation delay, power) as the bridge to Digital Logic Design in S3; ADC/DAC principles; the 555 timer; power supplies and regulators for embedded boards (linear and switching); reading a datasheet; LED, Zener and regulator use.
- **Removed:** clippers/clampers in detail (short mention only).
- No semester or credit change.

### a. Course Rationale
Digital hardware is made of transistors. Students need to know how a diode, a MOSFET and an op-amp behave, how CMOS gates are built and why they have limits, how a supply feeds a board, and how to read a datasheet. This course connects circuit analysis (EEE-1121) to digital logic (CSE-2323), microcontrollers and instrumentation.

### b. Objectives
1. Explain how diodes, BJTs and MOSFETs work and use them as switches.
2. Analyse rectifier, regulator and simple amplifier circuits.
3. Design basic op-amp circuits.
4. Explain CMOS gates and logic-family characteristics.
5. Select and read datasheets for supplies, regulators and timing circuits.

### c. Course Learning Outcomes (CLOs)
| # | CLO Description | Weightage (%) |
|---|---|---|
| 1 | Explain semiconductor and diode behaviour and analyse rectifier and regulator circuits | 25 |
| 2 | Analyse BJT and MOSFET switching and basic amplifier circuits | 25 |
| 3 | Design and analyse op-amp circuits | 20 |
| 4 | Evaluate CMOS gate and logic-family characteristics and ADC/DAC, 555 and power-supply circuits | 30 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA
| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| 1 | PLO1, PLO2 | C2, C3 | K3 | – | – | Lecture, worked circuits, LTspice demos | Quiz, mid-term |
| 2 | PLO1, PLO2 | C3, C4 | K3, K4 | – | – | Lecture, simulation | Mid-term |
| 3 | PLO2, PLO3 | C3, C5 | K3, K4 | P1 | – | Lecture, design exercises | SEE Group A |
| 4 | PLO3, PLO5 | C4, C5 | K4, K6 | P1 | – | Datasheet exercises, case studies | SEE Group B |

### e. Course Content
**Section A (Mid-term, 30 marks)**
1. Semiconductor basics and the p–n junction diode; diode models; LED and Zener (CLO1)
2. Diode circuits: half- and full-wave rectifiers, filtering, ripple, Zener regulator, short note on clippers (CLO1)
3. BJT: operation, switch use, load lines, short biasing and amplifier ideas (CLO2)

**Section B (SEE, 50 marks)** — Group A (20 marks)
4. MOSFET: operation, characteristics, switch and amplifier, driving loads and LEDs from logic pins (CLO2)
5. Operational amplifiers: ideal model, inverting, non-inverting, summing, difference, integrator, comparator; limits (gain-bandwidth, slew rate, offset) (CLO3)

Group B (30 marks)
6. CMOS logic: inverter, NAND/NOR, transfer characteristic, noise margin, propagation delay, fan-out, power, TTL/CMOS families, level shifting (CLO4)
7. Mixed-signal blocks: ADC and DAC principles, sample-and-hold, resolution; 555 timer and oscillators (CLO4)
8. Power for embedded boards: linear regulators, switching converters (buck, boost), decoupling, battery supply; reading a datasheet (CLO4)

| Week | Topics | CLO |
|---|---|---|
| 1 | Semiconductors, p–n junction, diode characteristics and models | 1 |
| 2 | Rectifiers, filter capacitor and ripple | 1 |
| 3 | Zener, LED circuits, regulators | 1 |
| 4 | BJT operation, switch use | 2 |
| 5 | BJT load line, biasing (short), amplifier idea | 2 |
| 6 | Revision; mid-term | 1, 2 |
| 7 | MOSFET operation and characteristics | 2 |
| 8 | MOSFET as switch and amplifier; driving loads | 2 |
| 9 | Op-amp basics and circuits | 3 |
| 10 | Op-amp applications and limits | 3 |
| 11 | CMOS inverter and gates; noise margin | 4 |
| 12 | Logic families, propagation delay, fan-out, level shifting | 4 |
| 13 | ADC/DAC and 555 timer | 4 |
| 14 | Linear and switching regulators; decoupling | 4 |
| 15 | Datasheet reading; review | 4 |

### f. Marks Distribution
| Component | Marks |
|---|---|
| Attendance | 10 |
| Class tests / assignments / quizzes | 10 |
| Mid-term (Section A) | 30 |
| Semester-end examination (Section B) | 50 |
| **Total** | **100** |

At least 60% of written marks test application, analysis, evaluation or design (rectifier ripple calculation, MOSFET switch sizing, op-amp design, interpreting a datasheet table); at most 20% recall.

### g. Tools, environment and AI-use level
LTspice, Tinkercad Circuits, free online datasheets. No hardware for lectures.

| Component | AI-use level |
|---|---|
| Tests, mid-term, SEE | 0 |
| Assignments | 1 |

### h. Learning Materials
- Sedra, A. S., Smith, K. C. and Carusone, T. C. *Microelectronic Circuits*, 8th ed., Oxford University Press, 2020.
- Boylestad, R. L. and Nashelsky, L. *Electronic Devices and Circuit Theory*, 11th ed., Pearson, 2013.
- Horowitz, P. and Hill, W. *The Art of Electronics*, 3rd ed., Cambridge University Press, 2015 (reference).
- Weste, N. and Harris, D. *CMOS VLSI Design: A Circuits and Systems Perspective*, 4th ed., Pearson, 2011 (logic-family chapter only).
- Documentation: LTspice help; datasheets of 1N4007, 2N3904, 2N7000/IRLZ44N, LM358, LM7805, AMS1117, NE555, 74HC series.

## EEE-1222 — Electronics Lab

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 2 | 0714 | 1.5 | 3 | Core | EEE-1122 (Basic Electrical Engineering Lab) | EEE-1221 (Electronics) |

*Title note: the course list gives the title "Electronics Lab"; the existing synopsis header reads "Electronic Devices and Circuit Lab" and EEE-1221's co-requisite line says "Electronic Device and Circuit Lab". This synopsis uses the course-list title. The department should make the three consistent.*

### What changes
- **Kept:** instruments, diode characteristics and rectification, transistor amplifier, op-amp integrator/differentiator, and the small project.
- **Reduced:** four weeks on diode characteristics and two weeks of mid-term review become one diode week and one rectifier week; CE/CB amplifier work is cut to one week.
- **Added:** a transistor/MOSFET switch driving a load (relay or LED), CMOS inverter and gate measurements, a 555 timer circuit, a regulated supply, simulation before every bench session, soldering, and a supervised practical test and individual viva.
- **Project:** the project becomes a soldered or breadboarded circuit (for example a light-activated switch, a tone generator or a regulated 5 V supply), designed in LTspice first.

### a. Course Rationale
Students learn to build and measure the circuits that digital boards rely on: switches, amplifiers, logic gates, timers and supplies. The work follows EEE-1221 and prepares for Digital Logic Design Lab (S3).

### b. Objectives
1. Measure device characteristics and compare them with datasheets and simulation.
2. Build and test diode, transistor, op-amp, CMOS and 555 circuits.
3. Design, simulate and construct a small working circuit.
4. Document and defend the work.

### c. Course Learning Outcomes (CLOs)
| # | CLO Description | Weightage (%) |
|---|---|---|
| 1 | Measure and interpret characteristics of diodes, transistors and CMOS gates | 25 |
| 2 | Build and test switch, amplifier, op-amp and 555 circuits and compare with simulation | 35 |
| 3 | Design, simulate, build and test a small circuit or regulated supply | 30 |
| 4 | Report and explain the work in an individual viva | 10 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA
| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| 1 | PLO1, PLO4 | C3, P3 | K3, K6 | – | – | Guided experiments | Lab reports |
| 2 | PLO2, PLO5 | C4, P4 | K4, K6 | P1 | – | Simulate then build | Reports, practical test |
| 3 | PLO3, PLO9 | C6, P5 | K5 | P1 | A1 | Pair project | Project |
| 4 | PLO10 | C5, A2 | K6 | – | – | Reports, viva | Viva |

### e. Course Content
| Week | Lab work | Deliverable or check | CLO |
|---|---|---|---|
| 1 | Review of instruments; component identification; datasheets | Measurement log | 1 |
| 2 | Diode I–V; Zener; LED current-limit design | Characteristic plot | 1 |
| 3 | Half-wave and bridge rectifier with filter capacitor; ripple | Waveforms | 1, 2 |
| 4 | Transistor/MOSFET switch driving an LED and a relay | Working circuit | 2 |
| 5 | Common-emitter amplifier; gain measurement | Gain table | 2 |
| 6 | Op-amp inverting and non-inverting amplifiers | Gain against calculation | 2 |
| 7 | Op-amp integrator, differentiator, comparator | Waveforms | 2 |
| 8 | **Supervised practical test 1** (build and measure a switch and an op-amp circuit; no AI) | 15 marks | 2 |
| 9 | CMOS inverter and gate (74HC): transfer curve, delay, noise margin | Measurements | 1 |
| 10 | 555 astable and monostable | Frequency and duty cycle | 2 |
| 11 | Regulated supply: transformer or adapter, rectifier, LM7805/LDO, load test | Load regulation table | 2, 3 |
| 12 | Project design in LTspice; parts list | Simulation file | 3 |
| 13 | Project build (breadboard or soldered) | Photos, readings | 3 |
| 14 | Project test, fault finding, report | Report | 3, 4 |
| 15 | Project demonstration and **individual viva** | Demo, viva | 3, 4 |

Every experiment from week 2 is simulated first (LTspice or Tinkercad). Pass requirement: weeks 2–11 completed.

### f. Marks Distribution
| Component | Marks |
|---|---|
| Attendance | 10 |
| Weekly lab work and reports | 15 |
| Supervised practical test (week 8) | 15 |
| Quiz | 10 |
| Project demonstration and report | 30 |
| Individual viva | 20 |
| **Total** | **100** |

Continuous evaluation 40; final project 50. About 70% of marks are apply and above.

### g. Tools, environment and AI-use level
Bench supplies, oscilloscopes, multimeters, breadboards, 74HC chips, 555, LM358, BJTs, MOSFETs, soldering stations; LTspice and Tinkercad Circuits.

| Component | AI-use level |
|---|---|
| Weekly reports and simulations | 1 (AI as tutor) |
| Practical test, viva | 0 |
| Project | 1 |

### h. Learning Materials
- Sedra, A. S. and Smith, K. C. *Microelectronic Circuits*, 8th ed., Oxford University Press, 2020.
- Boylestad, R. L. and Nashelsky, L. *Electronic Devices and Circuit Theory*, 11th ed., Pearson, 2013.
- Horowitz, P. and Hill, W. *The Art of Electronics*, 3rd ed., Cambridge University Press, 2015.
- Datasheets: 1N4007, 2N3904, LM358, NE555, 74HC00/04, LM7805.


---

# Semester 3

## CSE-2321 — Data Structures

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 3 | 0613 | 3 | 3 | Core, Engineering | CSE-1221 (Computer Programming 2); the current syllabus lists CSE-1121, corrected because the course is in C++ | CSE-2322 (Data Structures Lab) |

### What changes
- Kept: arrays, linked lists, stacks, queues, trees, BST, heaps, graphs with BFS/DFS, complexity analysis, sorting.
- Changed: language becomes C++. Each structure is implemented once by hand, then used from the STL. Students decide which structure to use for a problem and justify the choice with complexity.
- Added: hash tables, disjoint sets (union-find), balanced trees (concept and one implementation, AVL), amortised analysis in outline, and a "choose a structure" case segment. Reason: these are the structures used in most interview and workplace problems.
- Reduced: sparse-matrix memory representation, header linked lists, path matrices, Ackermann function, long recursion exercises, and B-trees to a concept. Sorting is now only a short review because sorting and analysis are done in Algorithms. Reason: legacy or duplicated.
- The algorithm-heavy parts of graphs (shortest paths, MST) stay in Computer Algorithms.

### a. Course Rationale
Programs are mostly data held in a structure and the operations on it. This course teaches the standard structures, what each costs, and how to pick one. Writing each structure once builds understanding of pointers, memory and invariants; using the STL afterward reflects real practice.

### b. Objectives
1. Implement the main linear and tree structures by hand and state their invariants.
2. Analyse the time and space cost of operations.
3. Use STL equivalents correctly and know their guarantees.
4. Choose and justify a structure for a given problem.
5. Apply graph representations and traversals.

### c. Course Learning Outcomes (CLOs)
| # | CLO Description | Weightage (%) |
|---|---|---|
| CLO1 | Implement arrays, linked lists, stacks, queues, BST and heaps in C++ and trace their operations | 30 |
| CLO2 | Analyse the time and space complexity of data structure operations, including amortised cases | 20 |
| CLO3 | Explain hashing, balanced trees and disjoint sets and trace their operations | 20 |
| CLO4 | Choose and justify a data structure (hand-made or STL) for a given problem | 20 |
| CLO5 | Represent a graph and apply BFS and DFS to solve problems | 10 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA
| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| CLO1 | PLO1 | C3 | K3 | – | – | Lecture, code walk-through, diagrams | Class test, mid-term |
| CLO2 | PLO1, PLO2 | C4 | K3 | – | – | Worked analysis | Mid-term, SEE |
| CLO3 | PLO1 | C2, C3 | K3 | – | – | Lecture, tracing | SEE |
| CLO4 | PLO2, PLO3 | C5 | K3, K4 | P1 | – | Case discussions | Assignment, SEE |
| CLO5 | PLO1, PLO5 | C3 | K3 | – | – | Lecture, problems | SEE |

### e. Course Content

#### Section A (Mid-term, 30 marks): segments 1–3, weeks 1–6
1. Complexity: abstract data types, Big-O, Omega, Theta, best/worst/amortised cost; dynamic array growth.
2. Linked structures: singly, doubly and circular linked lists; STL vector, list, forward_list compared.
3. Stacks and queues: array and linked implementations, deque, priority queue idea; applications (expression evaluation, bracket matching, BFS order).

#### Section B (SEE, 50 marks)
**Group A (20 marks)**
4. Trees and BST: binary tree, traversals, BST insert, search, delete; recursion on trees.
5. Balanced trees and heaps: rotations, AVL tree (one full implementation), heap and priority queue, heapsort; B-tree and red-black tree as concepts.

**Group B (30 marks)**
6. Hashing: hash functions, collision handling, load factor, unordered_map, set/map comparison.
7. Graphs: adjacency list and matrix, BFS, DFS, connected components, topological sort.
8. Disjoint sets and choosing structures: union-find, path compression; decision cases using real problems.

| Week | Topics | CLO |
|---|---|---|
| 1 | ADTs, arrays, dynamic arrays, vector internals, amortised growth | CLO2 |
| 2 | Asymptotic notation, analysing loops and recursion | CLO2 |
| 3 | Singly linked list: operations, pointer pitfalls | CLO1 |
| 4 | Doubly and circular lists; STL list; array versus list | CLO1, CLO4 |
| 5 | Stack and queue implementations and applications | CLO1 |
| 6 | Deque, priority queue idea; revision | CLO1, CLO4 |
| 7 | Binary trees, traversals (recursive and iterative) | CLO1 |
| 8 | BST: insert, search, delete; degenerate case | CLO1 |
| 9 | Balanced trees: AVL rotations; concept of red-black and B-trees | CLO3 |
| 10 | Heaps, heapsort, priority queue use | CLO1, CLO2 |
| 11 | Hashing: functions, chaining, open addressing, load factor | CLO3 |
| 12 | Graph representation, BFS, DFS | CLO5 |
| 13 | Topological sort, components, grids as graphs | CLO5 |
| 14 | Disjoint sets with path compression and union by rank | CLO3 |
| 15 | Choosing a structure: case studies and revision | CLO4 |

### f. Marks Distribution
| Component | Marks |
|---|---|
| Attendance | 10 |
| Class tests, quizzes, assignments | 10 |
| Mid-term (Section A) | 30 |
| Semester-end examination | 50 |
| **Total** | **100** |

At least 60% of written marks test applying, analysing or choosing (trace an operation, find the invariant that breaks, compare two structures for a workload); recall at most 15%.

### g. Tools, environment and AI-use level
g++ (C++17), VisuAlgo and the USFCA data structure visualisations for demonstration (free). Nothing else.

AI level 1 for assignments (tutor only); level 0 for class tests, mid-term and SEE.

### h. Learning Materials
- Cormen, T. H., Leiserson, C. E., Rivest, R. L. and Stein, C., Introduction to Algorithms, 4th ed., MIT Press, 2022 (data structure chapters).
- Weiss, M. A., Data Structures and Algorithm Analysis in C++, 4th ed., Pearson, 2013.
- Goodrich, M. T., Tamassia, R. and Mount, D. M., Data Structures and Algorithms in C++, 2nd ed., Wiley, 2011.
- Sedgewick, R. and Wayne, K., Algorithms, 4th ed., Addison-Wesley, 2011.
- Lipschutz, S., Schaum's Outline of Data Structures, McGraw-Hill (kept from the current list, for exercises).
- Online: cppreference.com container reference; VisuAlgo.

## CSE-2322 — Data Structures Lab

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 3 | 0613 | 1 | 2 | Core, Engineering | CSE-1222 (Computer Programming 2 Lab); the current syllabus lists CSE-1122, corrected because the lab is in C++ | CSE-2321 (Data Structures) |

### What changes
- Kept: lab work on arrays, linked lists, stacks, queues, trees, heaps, graphs.
- Changed: weeks 1–12 in C++ as a problem ladder (each week: implement a structure, then solve 4–6 problems with it and with the STL). Credit hours now match the table in the plan (1 credit, 2 hours; the current text says 1.5).
- Added: **Python on-ramp, weeks 13–15**: the same structures in Python (list, dict, set, deque, heapq, classes). Reason: every student must write Python by semester 3 for Numerical Methods and Artificial Intelligence.
- Added: unit tests for every implementation and a supervised practical test, plus a viva. Weekly work is in the student's Git repository.
- Reduced: repeating sorting algorithms from first year; these are tested in Algorithms.

### a. Course Rationale
Writing data structures from scratch and then solving problems with them turns the theory of CSE-2321 into working skill. A graded ladder gives all students steady practice, from simple to harder. The last three weeks put the same ideas in Python, which is the working language for data work and AI.

### b. Objectives
1. Implement core data structures in C++ with tests.
2. Solve graded problems by choosing a suitable structure.
3. Measure and compare run time of two structures on the same task.
4. Write equivalent programs in Python using built-in collections and classes.

### c. Course Learning Outcomes (CLOs)
| # | CLO Description | Weightage (%) |
|---|---|---|
| CLO1 | Implement arrays, lists, stacks, queues, BST, heaps, hash tables and graphs in C++ with unit tests | 35 |
| CLO2 | Solve problems on the ladder by choosing and using a suitable structure (hand-made or STL) | 30 |
| CLO3 | Compare two structures by measured running time and explain the result | 10 |
| CLO4 | Write the same structures and algorithms in Python (list, dict, set, deque, heapq, classes) | 25 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA
| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| CLO1 | PLO1, PLO5 | C3, C6 | K3 | – | – | Lab sheet, live coding | Weekly work, practical test, viva |
| CLO2 | PLO2, PLO3 | C4, C5 | K3 | P1 | – | Problem ladder | Weekly work, practical test |
| CLO3 | PLO4 | C4 | K3 | – | – | Timing exercise | Lab report |
| CLO4 | PLO5, PLO12 | C3 | K4 | – | – | Guided Python labs | Python practical test, viva |

### e. Course Content
| Week | Lab work | Deliverable or check | CLO |
|---|---|---|---|
| 1 | Dynamic array class; STL vector; ladder level 1 (arrays, strings) | Tests + 4 problems | CLO1, CLO2 |
| 2 | Singly linked list; reversal, cycle detection; ladder | Tests + problems | CLO1, CLO2 |
| 3 | Doubly/circular list; list versus vector timing | Timing note (table and one chart) | CLO1, CLO3 |
| 4 | Stack: array and linked; bracket matching, postfix evaluation | Tests + problems | CLO1, CLO2 |
| 5 | Queue and deque; circular buffer; BFS-style problems | Tests + problems | CLO1, CLO2 |
| 6 | **Supervised practical test 1** (linear structures; no AI, no notes) | Marked in lab | CLO1, CLO2 |
| 7 | Binary tree and traversals; BST insert, search, delete | Tests | CLO1 |
| 8 | BST problems; AVL rotation (one worked implementation) | Tests + problems | CLO1, CLO2 |
| 9 | Heap and priority queue; heapsort; top-k problems | Tests + problems | CLO1, CLO2 |
| 10 | Hash table with chaining; compare with unordered_map and map | Timing note | CLO1, CLO3 |
| 11 | Graphs: adjacency list, BFS, DFS, components, grid problems | Tests + problems | CLO2 |
| 12 | Disjoint sets; mixed-structure problems; **Supervised practical test 2** (trees, heaps, hashing, graphs; C++) | Marked in lab | CLO1, CLO2 |
| 13 | Python on-ramp 1: syntax, list, dict, set, tuple, comprehensions, functions, running scripts; stack and queue with list and collections.deque | Python programs pushed | CLO4 |
| 14 | Python on-ramp 2: classes for linked list and BST, heapq, dict as hash table, simple unit tests with pytest or unittest | Python programs and tests | CLO4 |
| 15 | Python on-ramp 3: graph BFS/DFS and one ladder problem solved in both C++ and Python; **supervised Python practical test and individual viva** | Test marked in lab; viva on own C++ and Python work | CLO2, CLO4 |

### f. Marks Distribution
| Component | Marks |
|---|---|
| Attendance | 10 |
| Weekly lab work and repository (ladder, tests, timing notes) | 15 |
| Supervised practical test 1 (week 6, C++) | 10 |
| Supervised practical test 2 (week 12, C++) | 10 |
| Quizzes and timing reports | 5 |
| Final: supervised Python practical test (week 15) | 20 |
| Individual viva (weeks 14–15) | 30 |
| **Total** | **100** |

Supervised tests in continuous evaluation total 20 (at least 15 required). The viva carries 30 of the final 50 (at least 15 required). About 70% of marks are apply and above.

### g. Tools, environment and AI-use level
g++ (C++17), Python 3, VS Code, Git/GitHub, doctest or Catch2, pytest. Ordinary lab PCs; sections of about 30.

AI level 1 (tutor only) for weekly lab work; level 0 for supervised tests, quizzes and the viva. Tests of the student's own code are written by the student (level 0).

### h. Learning Materials
- Weiss, M. A., Data Structures and Algorithm Analysis in C++, 4th ed., Pearson, 2013.
- Goodrich, M. T., Tamassia, R. and Goldwasser, M. H., Data Structures and Algorithms in Python, Wiley, 2013.
- Stroustrup, B., A Tour of C++, 3rd ed., Addison-Wesley, 2022.
- Matthes, E., Python Crash Course, 3rd ed., No Starch Press, 2023.
- Online: The Python Tutorial (docs.python.org), cppreference.com, VisuAlgo.

## CSE-2323 — Digital Logic Design

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 3 | 0714 | 3 | 3 | Major | EEE-1221 (Electronics) | CSE-2324 (Digital Logic Design Lab) |

### What changes
- **Kept:** the full classical sequence of the current synopsis: number systems and codes, Boolean algebra, map minimisation, NAND/NOR implementation, combinational design, MSI blocks (adders, look-ahead carry, comparators, decoders, encoders, multiplexers), flip-flops, analysis and design of clocked sequential circuits, registers, counters, ROM, PLA and RAM.
- **Reduced:** five- and six-variable maps removed (tools minimise large functions; four-variable maps teach the method); "Register transfer and processor logic design" (design of a simple computer and accumulator) reduced to one week on RTL notation and ASM charts, because datapath and control design is taught properly in CSE-3521.
- **Added:** finite-state machines named and designed as such (Mealy and Moore); programmable logic and FPGA overview; timing basics (propagation delay, setup and hold, critical path, maximum clock frequency, metastability); Verilog as a second way of describing every circuit, at the level needed to read and write small modules and testbenches. The plan makes CSE-2324 the place Verilog is introduced and CSE-3521 the place it is used; this course gives the theory side.
- **Corrected:** the current rationale asks for "familiarity with Electrical Drives and Instrumentation Lab", which students have not taken (it is a semester-5 course). The real prerequisite is Electronics (EEE-1221), as the header says. The main text moves from Mano's 1990s *Digital Logic and Computer Design* to the current Mano & Ciletti edition, which includes Verilog.

### a. Course Rationale
Every processor, controller and FPGA is built from the gates, flip-flops and state machines this course teaches. Students learn to turn a specification into a minimised circuit, design sequential controllers as finite-state machines, and describe the same circuits in Verilog, the language used in industry for chip and FPGA design. The course is the base for Computer Architecture, Microprocessors and Embedded Systems, and the embedded optional courses.

### b. Objectives
1. Represent data in binary codes and manipulate Boolean functions.
2. Design and minimise combinational and arithmetic circuits.
3. Design synchronous sequential circuits and finite-state machines.
4. Describe circuits in Verilog and explain programmable logic and timing limits.

### c. Course Learning Outcomes (CLOs)
| # | CLO Description | Weightage (%) |
|---|---|---|
| 1 | Convert between number systems and codes, and simplify Boolean expressions algebraically | 15 |
| 2 | Minimise and implement combinational functions using K-maps, NAND/NOR logic, decoders and multiplexers | 25 |
| 3 | Design combinational and arithmetic circuits from a specification and describe them in Verilog | 20 |
| 4 | Analyse and design synchronous sequential circuits, finite-state machines, registers and counters | 30 |
| 5 | Explain memory and programmable logic (PLA, PAL, FPGA) and compute timing limits such as maximum clock frequency | 10 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA
| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| 1 | PLO1 | C3 | K2, K3 | – | – | Lecture, drill problems | Quiz, mid-term |
| 2 | PLO1, PLO2 | C3 | K3 | P1 | – | Worked examples, design exercises | Class test, mid-term |
| 3 | PLO3 | C5 | K4, K5 | P1 | – | Specification-to-circuit exercises, Verilog reading | Mid-term, SEE |
| 4 | PLO3 | C5 | K4, K5 | P1, P3 | – | FSM design cases (sequence detector, controller) | SEE |
| 5 | PLO1 | C3 | K3, K4 | – | – | Lecture, timing problems | SEE |

### e. Course Content

**Section A (mid-term, 30 marks; weeks 1–6)**
1. *Number systems, codes and Boolean algebra:* positional number systems and conversion, complements, signed numbers; BCD, Gray, ASCII/Unicode, parity; Boolean algebra, theorems, logic gates, canonical and standard forms.
2. *Gate-level minimisation:* two- to four-variable K-maps, don't-cares, product-of-sums; Quine–McCluskey in outline and tool-based minimisation; NAND and NOR implementation, multilevel circuits, XOR functions; Verilog modules and gate-level description.
3. *Combinational design and arithmetic circuits:* design and analysis procedure; half and full adders and subtractors, code converters; binary parallel adder, carry look-ahead, BCD adder, magnitude comparator, array multiplier; Verilog dataflow description.

**Section B (SEE, 50 marks; weeks 7–15)**
Group A (20 marks)
4. *MSI combinational blocks:* decoders, encoders and priority encoders, multiplexers and demultiplexers, function implementation with multiplexers and decoders; Verilog behavioural description (`always`, `case`).
5. *Latches, flip-flops and sequential analysis:* SR and D latches; D, JK and T flip-flops, edge triggering, characteristic and excitation tables; analysis of clocked sequential circuits (state equations, tables, diagrams); Mealy and Moore machines.

Group B (30 marks)
6. *Synchronous design and FSMs:* state reduction and assignment, design with D and JK flip-flops, FSM design cases (sequence detector, traffic light, vending machine); FSMs in Verilog; RTL notation and ASM charts.
7. *Registers, counters, memory and programmable logic:* registers and shift registers; ripple, synchronous, ring and Johnson counters; RAM and ROM, memory decoding; PLA and PAL; FPGA structure (LUTs, logic blocks, routing) and design flow (synthesis, place and route).
8. *Timing:* propagation and contamination delay, setup and hold time, critical path and maximum clock frequency, clock skew, metastability and two-flip-flop synchronisers.

| Week | Topics | CLO |
|---|---|---|
| 1 | Number systems, conversion, complements, signed numbers, codes | 1 |
| 2 | Boolean algebra, gates, canonical forms | 1 |
| 3 | K-maps (2–4 variables), don't-cares, POS; Quine–McCluskey outline | 2 |
| 4 | NAND/NOR and multilevel implementation, XOR; Verilog modules and gate-level description | 2, 3 |
| 5 | Combinational design procedure, adders, subtractors, code converters; Verilog dataflow | 3 |
| 6 | Parallel adder, carry look-ahead, BCD adder, comparator, array multiplier | 3 |
| 7 | Decoders, encoders, multiplexers, demultiplexers; Verilog behavioural | 2, 3 |
| 8 | Latches and flip-flops, triggering, excitation tables | 4 |
| 9 | Analysis of clocked sequential circuits; Mealy and Moore | 4 |
| 10 | State reduction and assignment; synchronous design; sequence detector | 4 |
| 11 | FSM design cases; FSMs in Verilog; RTL notation and ASM charts | 4 |
| 12 | Registers, shift registers, ripple and synchronous counters, ring and Johnson | 4 |
| 13 | RAM, ROM, memory decoding; PLA, PAL | 5 |
| 14 | FPGA structure and design flow | 5 |
| 15 | Timing: delays, setup and hold, critical path, maximum frequency, metastability; review | 5 |

Every passing student must be able to minimise a four-variable function, design an adder-based circuit, design a Moore FSM from a word description, and read a short Verilog module. Stretch work: Verilog parameterised modules, a small FSM on an FPGA in the lab.

### f. Marks Distribution
| Bloom level | Attendance (10) | Class test / assignment (10) | Mid-term (30) | SEE (50) | Total |
|---|---|---|---|---|---|
| Remember / Understand | – | 2 | 6 | 8 | 16 |
| Apply | – | 5 | 15 | 18 | 38 |
| Analyse | – | 2 | 5 | 12 | 19 |
| Evaluate / Create (design) | – | 1 | 4 | 12 | 17 |
| Affective (responding) | 10 | – | – | – | 10 |
| **Total** | **10** | **10** | **30** | **50** | **100** |

Higher-order (apply and above) marks: 74 of 90 written marks (82%); recall 16 of 90 (18%).

### g. Tools, environment and AI-use level
Logisim-evolution or Digital for in-class demonstration; Icarus Verilog with GTKWave or EDA Playground for Verilog examples. All free. Practical work is in CSE-2324.

| Component | AI-use level |
|---|---|
| Quizzes, class tests, mid-term, SEE | 0 |
| Design assignments | 1 (AI may explain; the design must be the student's) |

### h. Learning Materials
**Text books**
1. M. Morris Mano, Michael D. Ciletti, *Digital Design: With an Introduction to the Verilog HDL, VHDL, and SystemVerilog*, 6th ed., Pearson, 2018.

**Reference books**
1. Thomas L. Floyd, *Digital Fundamentals*, 11th ed., Pearson, 2015.
2. Ronald J. Tocci, Neal S. Widmer, Gregory L. Moss, *Digital Systems: Principles and Applications*, 12th ed., Pearson, 2017.
3. Sarah L. Harris, David Harris, *Digital Design and Computer Architecture: RISC-V Edition*, Morgan Kaufmann, 2021 (chapters 1–5 for Verilog and timing).
4. Md. Mozammel Huq Azad Khan, *Digital Logic Design*, University Grants Commission of Bangladesh, 2006.

## CSE-2324 — Digital Logic Design Lab

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 3 | 0714 | 1.5 | 3 | Core, Engineering | EEE-1222 (Electronics Lab) | CSE-2323 (Digital Logic Design) |

### What changes
- **Kept:** breadboard and trainer-kit construction of the core circuits (gates, minimised functions, adders, code converters, decoders, multiplexers, flip-flops, counters, shift registers), the team design project (alarm, stopwatch and similar) and formal lab reports named in the current rationale.
- **Changed:** the current content table is a copy of the theory course's topic list, not a list of experiments. It is replaced by weekly experiments. Each design is now simulated first in Logisim-evolution (or Digital) and only then built, so students find logic errors before wiring errors.
- **Added:** three to four weeks of Verilog simulation with testbenches (Icarus Verilog or EDA Playground), an FPGA demonstration where boards exist, and a finite-state-machine project. The plan assigns the introduction of a hardware description language to this lab (section 3); CSE-3521 uses it.
- **Removed:** register-transfer "design a simple computer" work, which belongs to CSE-3521.
- **Assessment fixed:** the current header gives the theory pattern (class test 10, mid-term 30, SEE 50). It now follows the lab rule with a supervised bench test in continuous evaluation and a final bench test, project and individual viva.

### a. Course Rationale
Digital design is learnt by building circuits that work and finding out why some do not. Students simulate each design, wire it on a breadboard with real ICs, measure it, and from week 7 describe the same circuits in Verilog and test them with testbenches, as hardware engineers do. The course ends with a small finite-state-machine project, the core pattern of every controller. It prepares students for the microcontroller lab in semester 5 and for Verilog use in Computer Architecture.

### b. Objectives
1. Work safely and accurately with trainer kits, ICs, breadboards and simulators.
2. Build and verify combinational and sequential circuits after simulating them.
3. Describe and test circuits in Verilog.
4. Design, build and explain a small FSM-based system in a team.

### c. Course Learning Outcomes (CLOs)
| # | CLO Description | Weightage (%) |
|---|---|---|
| 1 | Use trainer kits, 74-series ICs, breadboards, logic probes and a logic simulator correctly and safely | 15 |
| 2 | Simulate, build and verify combinational circuits (minimised functions, adders, converters, decoders, multiplexers) against their truth tables | 25 |
| 3 | Simulate, build and verify sequential circuits (flip-flops, counters, shift registers, FSMs) | 25 |
| 4 | Describe circuits in Verilog and verify them with self-checking testbenches and waveforms | 20 |
| 5 | Design, build and demonstrate an FSM-based project in a team, and explain own design decisions in a viva | 15 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA
| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| 1 | PLO5 | P3 | K6 | – | A1 | Demonstration, guided practice | Weekly lab, bench tests |
| 2 | PLO3, PLO5 | C3, P4 | K3, K4 | P1 | – | Simulate-then-build experiments | Weekly lab, practical test |
| 3 | PLO3, PLO5 | C3, P4 | K4 | P1 | – | Simulate-then-build experiments | Weekly lab, final bench test |
| 4 | PLO5 | C3, P3 | K4, K6 | – | A1 | Verilog sessions with testbench templates | Weekly lab, project |
| 5 | PLO3, PLO9, PLO10 | C5, A3 | K5 | P1, P2 | A2 | Team project with milestones | Project demo, viva |

### e. Course Content
| Week | Lab work | Deliverable or check | CLO |
|---|---|---|---|
| 1 | Safety, trainer kit, breadboard, 74-series pin-outs, logic probe; verify basic gates (7400, 7402, 7404, 7408, 7432, 7486); Logisim-evolution introduction; Git repository | Verified truth tables | 1 |
| 2 | Boolean functions: simulate, then build; NAND-only and NOR-only realisations | Simulation file, bench result | 1, 2 |
| 3 | K-map design from a word specification (majority voter, BCD-invalid detector); compare gate counts | Design sheet, bench result | 2 |
| 4 | Half and full adders; 4-bit adder-subtractor (74283) with overflow indicator | Bench result | 2 |
| 5 | Code converters: binary to Gray; BCD to 7-segment with 7447/7448 | Working display | 2 |
| 6 | Decoders and multiplexers (74138, 74151) to implement functions; magnitude comparator (7485) | Bench result | 2 |
| 7 | Verilog I: gate-level and dataflow modules for the week-4 adder; testbench; GTKWave | Passing testbench | 4 |
| 8 | **Supervised practical test 1** (design, simulate and build a combinational circuit at the bench; no AI) | Bench test, 20 marks | 1, 2 |
| 9 | Latches from gates; D and JK flip-flops (7474, 7476); switch debouncing; 555 clock | Timing observations | 3 |
| 10 | Counters (ripple and synchronous, 74193/7490, mod-N) and shift registers (74194) | Working counter and register | 3 |
| 11 | FSM: sequence detector designed, simulated and built; project teams and proposals | Bench FSM; proposal | 3, 5 |
| 12 | Verilog II: behavioural modules, counter and FSM in Verilog with self-checking testbench | Passing testbench | 4 |
| 13 | Verilog III: project FSM in Verilog; FPGA demonstration (synthesise and run on a board where boards exist, otherwise instructor demo) | Project Verilog model | 4, 5 |
| 14 | Project build and test (traffic-light controller, digital lock, stopwatch, vending machine, alarm) | Simulation, bench build, report draft | 5 |
| 15 | **Final bench test**, project demonstration and **individual viva** | Test, demo, viva | 2–5 |

Every passing student must build and explain weeks 2–6 and 9–11 circuits and pass a Verilog testbench. Stretch work: run the project on an FPGA board.

### f. Marks Distribution
| Component | Marks |
|---|---|
| Attendance | 10 |
| Weekly lab work and reports (Git repository) | 20 |
| Supervised practical test 1 (week 8) | 20 |
| Final bench test (week 15) | 15 |
| FSM project: design, simulation, build, report | 20 |
| Individual viva | 15 |
| **Total** | **100** |

Continuous evaluation = 20 + 20 = 40; final examination/project = 15 + 20 + 15 = 50. About 75% of marks are apply and above.

### g. Tools, environment and AI-use level
Digital trainer kits, breadboards, 74LS/74HC ICs, logic probes, 555 timers and 7-segment displays (existing lab stock); Logisim-evolution or Digital; Icarus Verilog with GTKWave, or EDA Playground in a browser. All software is free. FPGA boards (for example low-cost Lattice iCE40 or Xilinx/AMD Artix-7 boards) are optional; one board per section is enough for the demonstration.

| Component | AI-use level |
|---|---|
| Weekly lab work and reports | 1 (AI may explain errors; may not produce the design) |
| Supervised practical test, final bench test | 0 |
| Project | 2 (logged; each student explains every part) |
| Viva | 0 |

### h. Learning Materials
**Text books**
1. M. Morris Mano, Michael D. Ciletti, *Digital Design: With an Introduction to the Verilog HDL, VHDL, and SystemVerilog*, 6th ed., Pearson, 2018.

**Reference books**
1. Thomas L. Floyd, *Digital Fundamentals*, 11th ed., Pearson, 2015.
2. Sarah L. Harris, David Harris, *Digital Design and Computer Architecture: RISC-V Edition*, Morgan Kaufmann, 2021.

**Documentation**
- Logisim-evolution documentation; Icarus Verilog documentation; EDA Playground; 74-series datasheets from the manufacturers (Texas Instruments).

## CSE-2340 — Software Development 1

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 3 | 0613 | 2 | 4 (lab only: four 50-minute classes C1–C4) | Core, Engineering | CSE-1222 (Computer Programming 2 Lab) | CSE-1221 (Computer Programming 2) |

### What changes

- **Basis:** this synopsis restates the department's own *Revised Syllabus V3.5* for CSE-2340 in the common format. Its weekly flow, six mini projects, 100-minute mid-term practical, group project and evaluation procedure are kept as they are.
- **Replaced (already decided in V3.5):** the old Java content (inheritance, multithreading, networking, database programming) by modern front-end development: HTML, CSS, Tailwind, JavaScript, DOM, asynchronous APIs, React, routing, ShadCN/ui, Firebase Authentication and Firestore, Git/GitHub and deployment. Front-end work is the most common entry route into the software job market.
- **Regrouped marks:** V3.5's components are placed in the lab pattern (attendance 10, continuous 40, final 50). The mid-term practical (20), the six mini projects (40 in total) and the group project (30) keep their totals; the per-project split is adjusted by one or two marks so that mini projects 1–3 sit in continuous evaluation and 4–6 in the final component.
- **Added:** the AI-use level for each component, an AI-use note in each project README. Each project has a README and a short demonstration; documentation is taught inside this course, since Technical Writing and Presentation (CSE-4750) is now in semester 6.

### a. Course Rationale

This course gives a practical foundation in modern front-end development, from web architecture and semantic HTML through CSS, responsive design, JavaScript, the DOM, asynchronous APIs and React, to authentication, persistence, Git/GitHub and deployment. It is organised around one question: what does a third-semester student need to become a functional entry-level front-end developer? Core foundations stay; specialist and theory-heavy material is left out, and the time saved is used for frequent individual evaluation, which a large class needs. Server-side programming, REST implementation and database depth are left to CSE-3532 and CSE-2424.

### b. Objectives

1. Apply modern front-end principles to build practical web interfaces and applications.
2. Analyse interface structure, responsive design, client-side behaviour and accessibility.
3. Use HTML, CSS, JavaScript, DOM and asynchronous APIs, React, routing, a component library, authentication, persistence, Git/GitHub and deployment tools.
4. Develop and integrate a responsive, interactive front-end application.
5. Work as an individual and in a team, communicate technical work, review code and show ownership.

### c. Course Learning Outcomes (CLOs)

| # | CLO Description | Weightage (%) |
|---|---|---|
| CLO1 | Build semantic, accessible and responsive pages with HTML, CSS, Flexbox, Grid and Tailwind | 20 |
| CLO2 | Analyse and debug layout, DOM behaviour, network requests and accessibility using browser DevTools | 15 |
| CLO3 | Implement interactive behaviour with JavaScript, the DOM and asynchronous APIs (fetch, async/await, loading/error/empty states, localStorage) | 25 |
| CLO4 | Develop and deploy a React single-page application with routing, reusable components, ShadCN/ui, Firebase Authentication and Firestore | 25 |
| CLO5 | Collaborate through GitHub branches and pull requests, and demonstrate, explain and modify one's own work | 15 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA

| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| CLO1 | PLO1 | C3 | K3 | P1 | – | Demonstration, live build, code-along | MP1, MP2, mid-term practical |
| CLO2 | PLO3 | C4 | K3 | P1 | – | DevTools practice, studio critique | Mid-term practical, MP3 |
| CLO3 | PLO5 | C3 | K5, K6 | P1 | – | Live build, supervised build/debug | MP3, MP4, mid-term practical |
| CLO4 | PLO3, PLO5 | C6 | K5, K6 | P1 | – | Integration studio, guided project work | MP5, MP6, group project |
| CLO5 | PLO9, PLO10 | C5, A3 | K5 | P2 | – | Pull-request review, demonstration, presentation | Group project, individual viva |

### e. Course Content

Each class follows V3.5's 50-minute pattern: recall, concept, live build, student build, debug, exit check. C4 in weeks 3, 5, 8, 10, 13 and 14 is a dedicated mini-project evaluation class (repository and deployed URL checked beforehand; short live demonstration; one or two ownership questions; one small live change if time allows).

| Week | Lab work (C1–C4) | Deliverable or check | CLO |
|---|---|---|---|
| 1 | Web architecture (client/server, DNS, HTTP, status codes, rendering, hosting); VS Code, Node/npm, Live Server; semantic HTML; Git basics (init, commit, push, .gitignore) | First page in a GitHub repository | CLO1, CLO5 |
| 2 | Navigation, forms, tables; accessibility essentials (landmarks, alt text, labels, heading order, keyboard, focus, contrast); CSS selectors, units, box model, display | Accessible form page | CLO1 |
| 3 | Flexbox; Grid and mobile-first design; cascade, specificity, pseudo-classes, DevTools | **MP1 evaluation** (5): responsive HTML/CSS page, deployed | CLO1, CLO2 |
| 4 | Design handoff from Figma or Pixso; CSS positioning and z-index; Tailwind CSS v4 setup and responsive utilities; live build | Tailwind page | CLO1 |
| 5 | Deployment and image optimisation; JavaScript fundamentals: variables, primitives, template literals, arrays, objects, functions | **MP2 evaluation** (7): own responsive Tailwind design, deployed | CLO1, CLO3 |
| 6 | DOM selection and update, classList, createElement; events, addEventListener, preventDefault; live build of a small interactive app | DOM exercise | CLO3 |
| 7 | Array methods (map, filter, forEach, find); supervised DOM build/debug. C3–C4: **mid-term practical examination** (100 min, 20 marks, level 0) | Mid-term practical | CLO1, CLO2, CLO3 |
| 8 | Modern JavaScript (arrow functions, spread/rest, destructuring, optional chaining, equality); GitHub branches and pull requests; team formation and project brief | **MP3 evaluation** (8): DOM app or debug-an-existing-codebase task | CLO2, CLO3, CLO5 |
| 9 | HTTP/HTTPS and APIs; promises, async/await, try/catch; JSON, fetch, loading/error/empty states, Network tab; project proposal review; SDLC and Agile basics (user stories, backlog, sprint) | Approved project scope | CLO3, CLO5 |
| 10 | API-driven page with dynamic rendering; search and filter; localStorage patterns | **MP4 evaluation** (6): API app with local persistence, deployed | CLO3 |
| 11 | Vite, components and JSX; props, conditional rendering, lists; events and useState; useEffect and API calls | React exercise | CLO4 |
| 12 | Immutable updates, lifting state up; React Router (routes, Outlet, NavLink, dynamic routes, useParams, useNavigate, 404); ShadCN/ui practical subset | Routed React app | CLO4 |
| 13 | Controlled forms and validation; reusable components and children; React debugging | **MP5 evaluation** (7): React SPA with routing and ShadCN/ui, deployed | CLO4 |
| 14 | Firebase project; Google and email/password sign-in; auth state and private routes; Firestore single collection with starter security rules | **MP6 evaluation** (7): authentication + Firestore, deployed | CLO4 |
| 15 | Polish: responsiveness, accessibility checks, Lighthouse audit; pull-request review and submission; integration studio. **Group project showcase and individual viva** | Final project, viva | CLO4, CLO5 |

**Final group project** (teams of three, formed in week 8): at least three routes; authentication with protected routes; one Firestore collection with read/write; one meaningful ShadCN/ui feature; responsive and deployed; README with setup, features and an AI-use note; each member owns one feature end to end on their own branch with a pull request and at least eight meaningful commits.

**Documentation:** each mini project and the group project has a README (purpose, setup, screenshots, AI-use note), and one mini project is presented as a short talk with a demo video. CSE-4750 Technical Writing and Presentation builds on these in semester 6.

### f. Marks Distribution

| Component | Marks |
|---|---|
| Attendance | 10 |
| Continuous evaluation: mid-term in-lab practical (week 7, supervised) | 20 |
| Continuous evaluation: mini projects 1–3 (5 + 7 + 8), repositories in Git | 20 |
| Final: mini projects 4–6 (6 + 7 + 7) | 20 |
| Final: group project product and showcase | 15 |
| Final: individual viva on the group project | 15 |
| **Total** | **100** |

Higher-order share: about 80 of the 90 non-attendance marks (building, debugging and integrating). Mini-project rubric (from V3.5): core functionality 40%, technical implementation 25%, responsiveness/usability 15%, code organisation 10%, individual demonstration 10%.

### g. Tools, environment and AI-use level

VS Code, Node.js and npm, Vite, Tailwind CSS, React, React Router, ShadCN/ui, Firebase (free Spark plan), Git and GitHub, a free static host (GitHub Pages, Netlify, Vercel or Firebase Hosting), Figma or Pixso (free tier). Ordinary lab PCs are enough.

| Component | AI-use level |
|---|---|
| Weekly practice in class | 1 (tutor only) |
| Mini projects and group project | 2 (open use with a short AI-use note in the README; ownership verified by live demonstration and modification) |
| Mid-term practical, viva | 0 |

### h. Learning Materials

**Text and reference books**
1. Marijn Haverbeke, *Eloquent JavaScript*, 4th ed., No Starch Press, 2024 (also free online).
2. Scott Chacon and Ben Straub, *Pro Git*, 2nd ed., Apress, 2014 (free online).

**Official documentation and free online texts**
MDN Web Docs (primary reference); web.dev Learn CSS and Learn Forms; javascript.info; React documentation (react.dev); Vite, React Router, Tailwind CSS, ShadCN/ui and Firebase documentation; GitHub Docs; Figma or Pixso help.

## CSE-1223 — Discrete Mathematics

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 3 (moved from 2) | 0613 | 3 | 3 | Core, Engineering | None | None |

### What changes
- Kept: sets, logic, functions and relations, number theory, proofs and induction, counting, graphs and trees, recurrences.
- Moved to semester 3 (decided 1 December 2026) to lighten semester 2. It now runs beside Data Structures and Digital Logic Design and before Computer Algorithms (semester 4) and Theory of Computation (semester 6); Competitive Programming 1 (semester 2) teaches the counting and modular arithmetic it needs on its own. The course is rewritten for second-year students: more worked examples, small steps, and every topic tied to a computing use (logic to conditions and circuits, sets to databases, induction to recursion, counting to complexity and passwords, modular arithmetic to hashing and RSA, graphs to networks).
- Added: discrete probability basics (events, conditional probability, Bayes, expectation), RSA idea, Boolean algebra link to digital logic, recurrences solved by iteration and characteristic roots, and proof-writing practice with a short checklist.
- Reduced: planar graphs, graph colouring theory, Euler/Hamilton theory and graph isomorphism to a short coverage; Chinese Remainder Theorem to a statement and one use; large formal set-algebra drills. Reason: lower use in the programme.
- Big-O moves to Data Structures and Algorithms (a short preview stays here).

### a. Course Rationale
Discrete mathematics is the language of computing: logic for program conditions and circuits, sets and relations for data, induction for recursion, counting for complexity, and graphs for networks and algorithms. Second-year students meet these ideas, alongside Data Structures, with computing examples so they see why each topic is needed.

### b. Objectives
1. Use propositional and predicate logic to state and analyse conditions.
2. Write simple proofs, including induction.
3. Use sets, functions and relations to model data.
4. Count and compute basic probabilities.
5. Use modular arithmetic and graph models in computing contexts.

### c. Course Learning Outcomes (CLOs)
| # | CLO Description | Weightage (%) |
|---|---|---|
| CLO1 | Translate statements to logic and test validity of simple arguments | 20 |
| CLO2 | Write direct, contrapositive, contradiction and inductive proofs for simple statements | 25 |
| CLO3 | Model data with sets, functions and relations and check their properties | 15 |
| CLO4 | Solve counting, discrete probability and recurrence problems | 20 |
| CLO5 | Apply modular arithmetic and graph or tree models to computing problems | 20 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA
| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| CLO1 | PLO1 | C3 | K2 | – | – | Lecture, small-group problems | Quiz, mid-term |
| CLO2 | PLO1, PLO2 | C3, C4 | K2 | – | – | Worked proofs, proof clinic | Class test, mid-term, SEE |
| CLO3 | PLO1 | C3 | K2 | – | – | Lecture, examples | Mid-term, SEE |
| CLO4 | PLO1, PLO2 | C3, C4 | K2 | – | – | Worked problems | SEE |
| CLO5 | PLO1, PLO2, PLO5 | C3, C4 | K2, K4 | – | – | Lecture, short Python/C demos | Assignment, SEE |

### e. Course Content

#### Section A (Mid-term, 30 marks): segments 1–3, weeks 1–6
1. Logic: propositions, connectives, truth tables, equivalence, predicates and quantifiers, Boolean algebra link to digital logic.
2. Proof methods: direct, contrapositive, contradiction, cases; proof checklist.
3. Sets, functions and relations: set operations, power set, functions (one-to-one, onto), relations, equivalence relations, orderings; use in databases.

#### Section B (SEE, 50 marks)
**Group A (20 marks)**
4. Induction and recursion: mathematical and strong induction, recursive definitions, correctness of simple recursive programs.
5. Counting: sum and product rules, permutations, combinations, binomial theorem, inclusion-exclusion, pigeonhole.

**Group B (30 marks)**
6. Discrete probability and recurrences: events, conditional probability, Bayes, expectation; linear recurrences, iteration, characteristic roots, link to recursive algorithms.
7. Number theory: divisibility, gcd and Euclid, primes, modular arithmetic, modular inverse, the idea of RSA.
8. Graphs and trees: terminology, representation, paths, connectivity, trees, spanning trees, shortest-path idea.

| Week | Topics | CLO |
|---|---|---|
| 1 | Propositional logic, truth tables, equivalences; conditions in programs | CLO1 |
| 2 | Predicates, quantifiers, translating sentences; Boolean algebra and circuits | CLO1 |
| 3 | Proof methods: direct, contrapositive, contradiction | CLO2 |
| 4 | Sets and set operations; Venn diagrams; bit-string sets | CLO3 |
| 5 | Functions: injective, surjective, composition; hashing as a function | CLO3 |
| 6 | Relations and their properties; equivalence relations; relations in databases | CLO3 |
| 7 | Mathematical induction | CLO2 |
| 8 | Strong induction and recursive definitions; correctness of recursion | CLO2 |
| 9 | Counting rules, permutations, combinations, pigeonhole, inclusion-exclusion | CLO4 |
| 10 | Binomial theorem; discrete probability basics, conditional probability | CLO4 |
| 11 | Expectation; recurrence relations and solving them | CLO4 |
| 12 | Divisibility, gcd, Euclid's algorithm, primes | CLO5 |
| 13 | Modular arithmetic, inverses, the idea of RSA | CLO5 |
| 14 | Graphs: terminology, representation, paths, connectivity | CLO5 |
| 15 | Trees and spanning trees; review | CLO5 |

### f. Marks Distribution
| Component | Marks |
|---|---|
| Attendance | 10 |
| Class tests, quizzes, assignments | 10 |
| Mid-term (Section A) | 30 |
| Semester-end examination | 50 |
| **Total** | **100** |

At least 60% of written marks test applying, analysing or proving (write a proof, count a case, model a situation); recall at most 20%. Weekly practice sets are provided; stretch problems are separate and carry no extra marks.

### g. Tools, environment and AI-use level
No special tools. Optional: a Python notebook for checking truth tables, counting and modular arithmetic, and a proof-assistant demonstration for interested students.

AI level 0 for class tests, mid-term and SEE. AI level 1 (tutor only) for take-home practice sets; proofs submitted for marks are written in class.

### h. Learning Materials
- Rosen, K. H., Discrete Mathematics and Its Applications, 8th ed., McGraw-Hill, 2019.
- Epp, S. S., Discrete Mathematics with Applications, 5th ed., Cengage, 2019.
- Lehman, E., Leighton, F. T. and Meyer, A. R., Mathematics for Computer Science, 2018 (free online, MIT OpenCourseWare).
- Grimaldi, R. P., Discrete and Combinatorial Mathematics, 5th ed., Pearson, 2003.


---

# Semester 4

## CSE-2421 — Computer Algorithms

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 4 | 0613 | 3 | 3 | Core, Engineering | CSE-2321 (Data Structures) | CSE-2422 (Computer Algorithms Lab) |

### What changes
- Kept: analysis and recurrences, divide and conquer, dynamic programming, greedy methods, graph algorithms (BFS/DFS, MST, shortest paths), string matching, NP-completeness, backtracking and approximation.
- Added: maximum flow (introduction: Ford-Fulkerson, Edmonds-Karp, matching as an application), and an explicit "modelling" thread: turning a word problem into a graph, DP state or greedy choice, and defending the choice. Reason: students need to pick techniques, not only recite them.
- Added: a short unit on what to do with hard problems (heuristics, approximation, pruning, when brute force is fine) and a note on randomised algorithms. Reason: NP-completeness without a response is not useful.
- Reduced: heap and sorting detail (already in Data Structures), computational geometry to convex hull only, number theory to the part used in algorithm problems (the rest is in Discrete Mathematics), proof of correctness to the main patterns (loop invariant, exchange argument, induction).
- Theory of Computation moves to semester 6, so this course now teaches NP-completeness at the level needed for algorithm design; formal complexity classes and reductions are developed later.

### a. Course Rationale
Algorithm design is the core of problem solving in computing. The course teaches the main techniques, how to prove them correct and bound their cost, and how to match a problem to a technique. It also shows where efficient algorithms are not known and what to do then.

### b. Objectives
1. Analyse the running time of iterative and recursive algorithms.
2. Design algorithms using divide and conquer, greedy and dynamic programming.
3. Apply graph algorithms for traversal, spanning trees, shortest paths and flows.
4. Model a new problem and choose and justify a technique.
5. Recognise NP-hard problems and choose a practical response.

### c. Course Learning Outcomes (CLOs)
| # | CLO Description | Weightage (%) |
|---|---|---|
| CLO1 | Analyse algorithms using asymptotic notation and solve common recurrences | 20 |
| CLO2 | Design and prove divide-and-conquer, greedy and dynamic-programming algorithms | 30 |
| CLO3 | Apply graph algorithms (shortest paths, MST, flows) and string matching to problems | 25 |
| CLO4 | Model a problem and choose and justify an algorithmic technique, including for NP-hard cases | 25 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA
| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| CLO1 | PLO1, PLO2 | C3, C4 | K3 | – | – | Lecture, worked analysis | Class test, mid-term |
| CLO2 | PLO2, PLO3 | C4, C6 | K3, K4 | P1 | – | Worked designs, problem sets | Mid-term, SEE |
| CLO3 | PLO1, PLO5 | C3, C4 | K3 | – | – | Lecture, tracing | SEE |
| CLO4 | PLO2, PLO3, PLO12 | C5 | K4 | P1, P2 | – | Case discussions, "which technique" drills | Assignment, SEE |

### e. Course Content

#### Section A (Mid-term, 30 marks): segments 1–3, weeks 1–6
1. Analysis: correctness (loop invariants), asymptotic notation, analysing loops, worst/average case.
2. Divide and conquer: merge sort, quick sort (randomised), binary search, maximum subarray, recurrences (substitution, recursion tree, master theorem), selection.
3. Dynamic programming: elements of DP, memoisation versus tabulation, matrix-chain, LCS, knapsack, edit distance, state design.

#### Section B (SEE, 50 marks)
**Group A (20 marks)**
4. Greedy algorithms: activity selection, exchange argument, Huffman coding, when greedy fails.
5. Graph algorithms 1: BFS, DFS, topological order, MST (Kruskal, Prim), union-find use.

**Group B (30 marks)**
6. Graph algorithms 2: single-source shortest paths (Dijkstra, Bellman-Ford), all-pairs (Floyd-Warshall), maximum flow and bipartite matching (introduction).
7. String matching and selected topics: naive, Rabin-Karp, KMP, convex hull as a geometry example.
8. NP-completeness and hard problems: P, NP, NP-complete, reductions (idea), backtracking, branch and bound, approximation, heuristics, modelling practice.

| Week | Topics | CLO |
|---|---|---|
| 1 | Algorithm correctness, loop invariants, asymptotic notation | CLO1 |
| 2 | Analysing iterative and recursive algorithms; recurrences | CLO1 |
| 3 | Divide and conquer: merge sort, quick sort, master theorem | CLO1, CLO2 |
| 4 | Maximum subarray, selection, other divide-and-conquer cases | CLO2 |
| 5 | Dynamic programming: elements, memoisation, 1D problems | CLO2 |
| 6 | DP on two sequences and knapsack; designing the state | CLO2, CLO4 |
| 7 | Greedy algorithms, exchange argument, activity selection | CLO2 |
| 8 | Huffman coding; greedy versus DP comparison | CLO2, CLO4 |
| 9 | Graph traversal, topological order, MST (Kruskal, Prim) | CLO3 |
| 10 | Shortest paths: Dijkstra, Bellman-Ford | CLO3 |
| 11 | All-pairs shortest paths; modelling problems as graphs | CLO3, CLO4 |
| 12 | Maximum flow (Ford-Fulkerson, Edmonds-Karp) and matching | CLO3 |
| 13 | String matching: Rabin-Karp, KMP; convex hull | CLO3 |
| 14 | P, NP, NP-complete, reductions (idea); backtracking, branch and bound | CLO4 |
| 15 | Approximation and heuristics; "choose a technique" case review | CLO4 |

### f. Marks Distribution
| Component | Marks |
|---|---|
| Attendance | 10 |
| Class tests, quizzes, assignments | 10 |
| Mid-term (Section A) | 30 |
| Semester-end examination | 50 |
| **Total** | **100** |

At least 65% of written marks test applying, analysing, evaluating or designing (design an algorithm, prove or find a flaw, choose between two techniques, model a case); recall at most 15%.

### g. Tools, environment and AI-use level
Whiteboard and slides; visualisations (VisuAlgo, free); C++ and Python available for demonstrations.

AI level 1 for assignments (tutor only: explain, give hints; the student writes the argument); level 0 for class tests, mid-term and SEE. Assignments include a short oral check.

### h. Learning Materials
- Cormen, T. H., Leiserson, C. E., Rivest, R. L. and Stein, C., Introduction to Algorithms, 4th ed., MIT Press, 2022.
- Kleinberg, J. and Tardos, E., Algorithm Design, Pearson, 2006.
- Dasgupta, S., Papadimitriou, C. and Vazirani, U., Algorithms, McGraw-Hill, 2008.
- Sedgewick, R. and Wayne, K., Algorithms, 4th ed., Addison-Wesley, 2011.
- Skiena, S., The Algorithm Design Manual, 3rd ed., Springer, 2020.

## CSE-2422 — Computer Algorithms Lab

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 4 | 0613 | 1 | 2 | Core, Engineering | CSE-2322 (Data Structures Lab) | CSE-2421 (Computer Algorithms) |

### What changes
- Kept: implementations of sorting, DP, greedy, graph and string algorithms, in C++.
- Added: measured running time for every major algorithm (timing harness, input generators, table and plot), so students check theory against data. Python is allowed for experiments and plots (Matplotlib).
- Added: a problem ladder with modelling problems (identify the technique), a supervised practical test, and an individual viva on the project. All work in Git.
- Added: maximum flow, KMP and a small "algorithm engineering" project (compare two algorithms for one task on growing input).
- Reduced: Euclid, prime generation and N-Queens drills (kept as short sets), and the old "miscellaneous" week.

### a. Course Rationale
Writing an algorithm and timing it shows what asymptotic notation means in practice, including constant factors, cache effects and the point at which a better algorithm wins. The lab strengthens the design skills of CSE-2421 through graded problems and one measured study.

### b. Objectives
1. Implement standard algorithms correctly and test them against a brute force.
2. Measure running time systematically and present results as table and plot.
3. Choose a technique for a modelling problem and defend the choice.
4. Report and explain results.

### c. Course Learning Outcomes (CLOs)
| # | CLO Description | Weightage (%) |
|---|---|---|
| CLO1 | Implement divide-and-conquer, greedy and dynamic-programming algorithms in C++ with tests | 35 |
| CLO2 | Implement graph and string algorithms and apply them to modelled problems | 30 |
| CLO3 | Measure and plot running time and compare it with the theoretical bound | 20 |
| CLO4 | Explain and defend own implementation and design choices | 15 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA
| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| CLO1 | PLO1, PLO3 | C3, C6 | K3 | P1 | – | Lab sheets, problem ladder | Weekly work, practical test |
| CLO2 | PLO2, PLO5 | C4 | K3 | P1 | – | Lab sheets, modelling tasks | Weekly work, practical test |
| CLO3 | PLO4, PLO5 | C4 | K3 | P2 | – | Timing study | Lab report, project |
| CLO4 | PLO10, PLO12 | C5 | K3 | – | A1 | Viva practice | Viva |

### e. Course Content
| Week | Lab work | Deliverable or check | CLO |
|---|---|---|---|
| 1 | Timing harness in C++ (chrono), input generators, correctness against brute force | Harness in repository | CLO3 |
| 2 | Sorting: insertion, merge, quick (randomised); measured growth and plots | Table and plot (Python or spreadsheet allowed) | CLO1, CLO3 |
| 3 | Divide-and-conquer problems: maximum subarray, selection | Ladder problems | CLO1 |
| 4 | Dynamic programming 1: LCS, knapsack, with memoisation and tabulation | Ladder problems | CLO1 |
| 5 | Dynamic programming 2: matrix chain, edit distance, state design | Ladder problems | CLO1 |
| 6 | Greedy: activity selection, Huffman; greedy versus DP failure case | Ladder problems | CLO1, CLO4 |
| 7 | **Supervised practical test 1** (sorting, D&C, DP, greedy; no AI) | Marked in lab | CLO1 |
| 8 | Graph traversal; MST with Kruskal and Prim; timing of both | Ladder problems | CLO2, CLO3 |
| 9 | Dijkstra and Bellman-Ford; negative edges; timing | Ladder problems | CLO2, CLO3 |
| 10 | Floyd-Warshall; modelling: turn word problems into graphs | Modelling worksheet | CLO2 |
| 11 | Max flow and bipartite matching | Ladder problems | CLO2 |
| 12 | String matching: naive, Rabin-Karp, KMP; measured comparison | Table and plot | CLO2, CLO3 |
| 13 | Backtracking and pruning (N-Queens, subset sum); effect of pruning on time | Report | CLO2, CLO3 |
| 14 | Mini-project: compare two algorithms for one task; **Supervised practical test 2** (graphs and strings) | Test marked; project draft | CLO2, CLO3 |
| 15 | Project submission with report; **individual viva** | Viva on own project | CLO3, CLO4 |

### f. Marks Distribution
| Component | Marks |
|---|---|
| Attendance | 10 |
| Weekly lab work and repository | 14 |
| Supervised practical tests (2 × 10, weeks 7 and 14) | 20 |
| Quizzes / timing reports | 6 |
| Mini-project (implementation, measurements, report) | 30 |
| Individual viva (week 15) | 20 |
| **Total** | **100** |

About 70% of marks are apply and above.

### g. Tools, environment and AI-use level
g++ (C++17), Python 3 with Matplotlib (free) for plots, Git/GitHub, a judge or local test scripts. Ordinary lab PCs; sections of about 30. Timing runs are done on the same lab machine, with the compiler flags written in the report.

AI level 1 (tutor only) for weekly work and the project; level 0 for supervised tests, quizzes and the viva. Plots may be drawn with Python code written by the student.

### h. Learning Materials
- Cormen, T. H., Leiserson, C. E., Rivest, R. L. and Stein, C., Introduction to Algorithms, 4th ed., MIT Press, 2022.
- Sedgewick, R. and Wayne, K., Algorithms, 4th ed., Addison-Wesley, 2011.
- Skiena, S., The Algorithm Design Manual, 3rd ed., Springer, 2020.
- Laaksonen, A., Competitive Programmer's Handbook (free, cses.fi/book).
- Online: cppreference.com (chrono), Matplotlib documentation.

## CSE-2423 — Database Management Systems

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 4 | 0612 | 3 | 3 | Core, Engineering | CSE-1221 (Computer Programming 2) | CSE-2424 (Database Management Systems Lab) |

### What changes

- **Kept:** relational model, ER modelling, relational algebra and SQL, integrity and security, functional dependencies and normalisation, B+ tree and hash indexing, transactions, concurrency control and recovery. These are the fundamentals every later course and every employer relies on.
- **Reduced:** ER modelling from six weeks to two and the legacy file-organisation and hashing detail (overflow chaining, closed/open hashing variants, shadow copy, graph and tree protocols) to what is needed to read an index or a recovery log. Time was out of proportion to use.
- **Added:** query processing with reading of real query plans; MVCC and the isolation levels that PostgreSQL actually offers; window functions and CTEs; document and key-value models and when to use them; caching with Redis as a concept; replication and partitioning. These are what developers meet in practice and in system-design interviews.
- **Linked:** the lab (CSE-2424) uses PostgreSQL and builds the database of the CSE-3532 application, so every theory topic has a lab counterpart in the same week range.

### a. Course Rationale

Almost every application students will build stores its data in a database, and many production faults are database faults: a missing index, a wrong isolation level, a badly normalised table, an injection hole. This course gives the theory needed to design a correct schema, write and reason about SQL, predict how a query will be executed, and understand what a transaction guarantees. It adds the non-relational and distributed ideas that modern systems combine with a relational core, so students can choose a store for a reason.

### b. Objectives

1. Build a firm grasp of the relational model, relational algebra and SQL.
2. Develop the ability to design a schema from requirements and refine it by normalisation.
3. Explain how indexes, query processing, transactions and recovery work inside a DBMS.
4. Introduce NoSQL models, caching and distributed data, with criteria for choosing among them.

### c. Course Learning Outcomes (CLOs)

| # | CLO Description | Weightage (%) |
|---|---|---|
| CLO1 | Design a relational schema from a written requirement using ER modelling and refine it to 3NF/BCNF, justifying any denormalisation | 25 |
| CLO2 | Write and trace relational-algebra expressions and SQL queries, including joins, subqueries, aggregation, views and window functions | 25 |
| CLO3 | Analyse a query and its execution plan, and choose indexes (B+ tree, hash, composite) that improve it | 20 |
| CLO4 | Analyse schedules for serializability and anomalies, and select a concurrency-control and isolation setting for a given workload; explain recovery with a log | 20 |
| CLO5 | Evaluate when a document, key-value or cache layer, or a replicated/partitioned design, fits a stated requirement | 10 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA

| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| CLO1 | PLO3 | C6 | K5 | P1, P2 | – | Lecture, case-based design workshops | Class test, mid-term, SEE |
| CLO2 | PLO2 | C3 | K3, K4 | P1 | – | Lecture, worked examples, query tracing | Quiz, mid-term |
| CLO3 | PLO2 | C4 | K4 | P1, P3 | – | Lecture with live EXPLAIN output | Assignment, SEE |
| CLO4 | PLO2 | C4 | K3, K4 | P3 | – | Lecture, schedule-analysis exercises | SEE |
| CLO5 | PLO5 | C5 | K6 | P2 | – | Lecture, comparison cases | SEE |

### e. Course Content

#### Section A (mid-term, 30 marks)

1. **Introduction and relational model:** database vs file system, data models, schema and instance, DBMS architecture, keys, relational schema, users and administrators.
2. **Entity–relationship modelling:** entity and relationship sets, attributes, cardinality and participation, weak entities, specialisation and generalisation, mapping ER to tables.
3. **Relational algebra and SQL:** selection, projection, set operations, joins, division, aggregation; SQL DDL and DML, joins, nested subqueries, set membership and comparison, views, CTEs, window functions.

#### Section B Group A (SEE, 20 marks)

4. **Integrity, security and database programming:** domain and referential constraints, assertions, triggers, stored functions; authorisation, roles, privileges, row-level security, audit trails; SQL injection and parameterised queries; encryption in transit and at rest.
5. **Functional dependencies and normalisation:** FDs, closure, candidate keys, 1NF–3NF, BCNF, lossless and dependency-preserving decomposition, deliberate denormalisation.

#### Section B Group B (SEE, 30 marks)

6. **Indexing and query processing:** pages and records (brief), ordered and hash indices, dense and sparse, B+ trees, composite and covering indexes; selection, sort and join algorithms; cost estimation; query optimisation; reading EXPLAIN plans.
7. **Transactions, concurrency and recovery:** ACID, schedules, conflict serializability, recoverable and cascadeless schedules; two-phase locking, deadlocks, timestamp ordering, MVCC and snapshot isolation; SQL isolation levels and anomalies; failure types, write-ahead log, checkpoints, recovery overview.
8. **NoSQL, caching and distributed data:** document and key-value models (MongoDB, Redis), schema design for documents; caching patterns (cache-aside, TTL, invalidation); replication, partitioning and sharding; CAP and consistency trade-offs.

| Week | Topics | CLO |
|---|---|---|
| 1 | Segment 1: databases, data models, DBMS architecture, relational model, keys | CLO2 |
| 2 | Segment 2: ER concepts, cardinality, weak entities, specialisation | CLO1 |
| 3 | Segment 2: ER-to-relational mapping; design case (university or e-commerce) | CLO1 |
| 4 | Segment 3: relational algebra | CLO2 |
| 5 | Segment 3: SQL queries, joins, subqueries, aggregation | CLO2 |
| 6 | Segment 3: views, CTEs, window functions; mid-term revision | CLO2 |
| 7 | Segment 4: constraints, triggers, functions, authorisation, injection, encryption | CLO1, CLO2 |
| 8 | Segment 5: FDs, closure, keys, 1NF–3NF | CLO1 |
| 9 | Segment 5: BCNF, decomposition properties, denormalisation cases | CLO1 |
| 10 | Segment 6: storage basics, B+ trees, hash and composite indexes | CLO3 |
| 11 | Segment 6: query processing, join algorithms, cost, reading EXPLAIN plans | CLO3 |
| 12 | Segment 7: ACID, schedules, serializability, 2PL, deadlock | CLO4 |
| 13 | Segment 7: timestamp ordering, MVCC, isolation levels; log-based recovery | CLO4 |
| 14 | Segment 8: document and key-value models, caching with Redis | CLO5 |
| 15 | Segment 8: replication, partitioning, CAP; course review | CLO5 |

### f. Marks Distribution

| Component | Marks |
|---|---|
| Attendance | 10 |
| Class tests, assignment and quiz (one schema-design assignment, one query-plan assignment, one quiz) | 10 |
| Mid-term examination (Section A) | 30 |
| Semester-end examination (Section B: Group A 20, Group B 30) | 50 |
| **Total** | **100** |

Higher-order share: at least 60 of the 90 written marks test application or above (design a schema, write or trace a query, read a plan, analyse a schedule, choose a store); at most 18 test recall.

### g. Tools, environment and AI-use level

PostgreSQL (with pgAdmin or DBeaver) for classroom demonstrations, shared with CSE-2424; dbdiagram.io or draw.io for ER diagrams; MongoDB and Redis demonstrations in Docker. All free.

| Component | AI-use level |
|---|---|
| Assignments | 1 (tutor only; a short note says how AI was used) |
| Class tests, quiz, mid-term, SEE | 0 |

### h. Learning Materials

**Text books**
1. Abraham Silberschatz, Henry F. Korth and S. Sudarshan, *Database System Concepts*, 7th ed., McGraw-Hill, 2019.
2. Ramez Elmasri and Shamkant B. Navathe, *Fundamentals of Database Systems*, 7th ed., Pearson, 2016.

**Reference books**
1. Raghu Ramakrishnan and Johannes Gehrke, *Database Management Systems*, 3rd ed., McGraw-Hill, 2003.
2. Hector Garcia-Molina, Jeffrey D. Ullman and Jennifer Widom, *Database Systems: The Complete Book*, 2nd ed., Pearson, 2008.
3. Martin Kleppmann, *Designing Data-Intensive Applications*, O'Reilly, 2017 (chapters 2, 3, 5–7).

**Online**
PostgreSQL Documentation (chapters on SQL, indexes, EXPLAIN, concurrency control); MongoDB Manual (data modelling); Redis documentation; CMU 15-445/645 Database Systems lecture notes and videos (free).

## CSE-2424 — Database Management Systems Lab

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 4 | 0612 | 1.5 | 3 | Core, Engineering (lab) | CSE-1222 (Computer Programming 2 Lab) | CSE-2423 (Database Management Systems) |

### What changes

- **Replaced:** Oracle 12c and PL/SQL by PostgreSQL and PL/pgSQL. PostgreSQL is free, runs on any lab PC or in Docker, and is the relational database most used by the start-ups and outsourcing firms that hire our graduates. The SQL taught is standard and carries over to Oracle, MySQL and SQL Server.
- **Kept:** the SQL sequence (basic queries, functions, joins, aggregation, subqueries, DDL and constraints, other database objects, user access), procedural code in the database, and the MongoDB introduction.
- **Added:** window functions and CTEs; schema migrations; EXPLAIN ANALYZE and indexing experiments; transaction and isolation experiments with two sessions; SQL injection and its fix; a Redis demonstration; and a project that is the database of the CSE-3532 web application, so students design a schema that real code then uses.
- **Assessment:** a supervised SQL practical test without AI and an individual viva on the project database are now required.

### a. Course Rationale

Writing correct, efficient SQL and designing a schema that survives change are daily tasks for back-end, full-stack and data roles. This lab gives that skill on PostgreSQL, ties every experiment to a concept from CSE-2423, and ends with a database that the same students' CSE-3532 application runs on, so design choices meet real queries and real load.

### b. Objectives

1. Build fluency in SQL from basic queries to window functions and CTEs.
2. Teach students to implement and evolve a constrained schema with views, functions, triggers and migrations.
3. Give hands-on evidence of how indexes, query plans and isolation levels behave.
4. Introduce MongoDB and Redis for the cases where they fit.

### c. Course Learning Outcomes (CLOs)

| # | CLO Description | Weightage (%) |
|---|---|---|
| CLO1 | Write correct SQL queries on PostgreSQL, from selection and joins to subqueries, CTEs and window functions | 30 |
| CLO2 | Implement a normalised schema with constraints, views, PL/pgSQL functions and triggers, and evolve it through versioned migrations | 25 |
| CLO3 | Measure queries with EXPLAIN ANALYZE, justify indexes with before-and-after evidence, and demonstrate isolation anomalies and their prevention | 25 |
| CLO4 | Store and query suitable data in MongoDB and use Redis as a cache | 10 |
| CLO5 | Document the project database and explain one's own part of it in a viva | 10 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA

| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| CLO1 | PLO1 | C3, P3 | K3 | P1 | – | Demonstration, graded query sets | Weekly lab, practical test 1 |
| CLO2 | PLO3 | C6, P4 | K5 | P1, P2 | – | Guided lab, design review | Practical test 2, project |
| CLO3 | PLO4 | C4, P4 | K4 | P3 | – | Experiments with large generated data | Weekly lab, practical test 2, project |
| CLO4 | PLO5 | C3, P3 | K6 | – | A1 | Guided lab | Weekly lab, project |
| CLO5 | PLO10 | A3, C5 | – | – | A2 | Project review | Project report, viva |

### e. Course Content

| Week | Lab work | Deliverable or check | CLO |
|---|---|---|---|
| 1 | PostgreSQL setup (native or Docker), psql, DBeaver or pgAdmin; course Git repository; SELECT, WHERE, ORDER BY on a sample database | Query set 1 in Git | CLO1 |
| 2 | Single-row functions, NULL handling, CASE; data types; CREATE TABLE with PK, FK, UNIQUE, CHECK, NOT NULL | Query set 2; small schema | CLO1, CLO2 |
| 3 | Joins (inner, outer, self), set operations | Query set 3 | CLO1 |
| 4 | GROUP BY, HAVING; scalar, correlated and EXISTS subqueries | Query set 4 | CLO1 |
| 5 | INSERT, UPDATE, DELETE, UPSERT; views and materialised views; roles and GRANT. **Project starts:** teams of 3–4 receive the CSE-3532 application brief | ERD draft | CLO1, CLO2 |
| 6 | CTEs including recursive; window functions (ROW_NUMBER, RANK, LAG, running totals) | Query set 5 | CLO1 |
| 7 | **Supervised SQL practical test 1** (level 0): queries up to window functions on an unseen schema. Then project schema review | Test script; reviewed ERD | CLO1 |
| 8 | PL/pgSQL functions and procedures; triggers for audit and derived values | Audit trigger on project schema | CLO2 |
| 9 | Versioned schema migrations (with the CSE-3532 ORM, or Flyway or dbmate); seed data; schema v1 tagged | Migration history in Git | CLO2 |
| 10 | Indexing: generate a million rows with `generate_series`; EXPLAIN ANALYZE; sequential vs index scan; B-tree, composite, partial and GIN indexes | Before/after plan report | CLO3 |
| 11 | Transactions in two sessions: dirty read, non-repeatable read, phantom, lost update; READ COMMITTED, REPEATABLE READ, SERIALIZABLE; SELECT … FOR UPDATE; a deadlock | Experiment log | CLO3 |
| 12 | Security: SQL injection through a short Python or Node script, fixed with parameters; row-level security; backup and restore with pg_dump | Fixed script; restored database | CLO2, CLO3 |
| 13 | MongoDB: documents, CRUD, indexes, aggregation pipeline; model one part of the project as documents and compare | MongoDB exercise | CLO4 |
| 14 | **Supervised practical test 2** (level 0): write a function or trigger and fix a slow query with an index. Then Redis: keys, TTL, cache-aside in front of a slow query | Test script; cache demo | CLO2, CLO3, CLO4 |
| 15 | **Project submission and individual viva:** schema, migrations, seed data, 15 required queries, triggers, index report | Final project and viva | CLO2, CLO3, CLO5 |

Every passing student must be able to write multi-table queries with aggregation unaided, create a constrained schema, and read an EXPLAIN plan. Stretch work: partitioned tables, full-text search, logical replication.

### f. Marks Distribution

| Component | Marks |
|---|---|
| Attendance | 10 |
| Continuous evaluation: weekly query sets and experiments in Git | 15 |
| Continuous evaluation: supervised practical tests 1 and 2 (10 + 10) | 20 |
| Continuous evaluation: project ERD and schema review (week 7) | 5 |
| Final project: database (schema and normalisation, migrations, queries, triggers, index report) | 30 |
| Final project: individual viva | 20 |
| **Total** | **100** |

Higher-order share: about 80 of the 90 non-attendance marks test application or above.

### g. Tools, environment and AI-use level

PostgreSQL 16 or later, psql, DBeaver or pgAdmin, Docker (for PostgreSQL, MongoDB and Redis), MongoDB Compass, Git and GitHub. All free; ordinary lab PCs are enough.

| Component | AI-use level |
|---|---|
| Weekly lab work | 1 (tutor only) |
| Project | 2 (with an AI-use log; every query must be explained in the viva) |
| Practical tests, viva | 0 |

### h. Learning Materials

**Text books**
1. Alan Beaulieu, *Learning SQL*, 3rd ed., O'Reilly, 2020.
2. Abraham Silberschatz, Henry F. Korth and S. Sudarshan, *Database System Concepts*, 7th ed., McGraw-Hill, 2019.

**Reference books**
1. Regina O. Obe and Leo S. Hsu, *PostgreSQL: Up and Running*, 3rd ed., O'Reilly, 2017.
2. Markus Winand, *SQL Performance Explained*, self-published, 2012 (also free as use-the-index-luke.com).
3. Shannon Bradshaw, Eoin Brazil and Kristina Chodorow, *MongoDB: The Definitive Guide*, 3rd ed., O'Reilly, 2019.

**Official documentation**
PostgreSQL Documentation (SQL language, PL/pgSQL, indexes, EXPLAIN, transaction isolation); MongoDB Manual; Redis documentation.

## CSE-2430 — Competitive Programming 2

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 4 | 0613 | 1 | 2 (lab) | Core, Engineering | CSE-1230 (Competitive Programming 1) | None |

### What changes
- Kept: the practice volume. Codeforces-rated problems (about 1200–1500) are the practice ladder. Topics: graphs, dynamic programming, number theory, binary search on the answer, and data structures including an introduction to segment tree and Fenwick tree (BIT).
- Changed: same evidence rule as CP1. Marks come only from supervised contests on the department judge (no AI) and from an individual viva on own solutions. Ratings, solve counts and ranks carry no marks.
- Added: the final 4 weeks are technical-interview drills: explaining an approach aloud, stating complexity, whiteboard and shared-editor mock interviews, and common interview patterns. Reason: students need to solve and explain problems live; this is the skill employers test.
- Reduced: the old number of general sorting and linked-list weeks (now in Data Structures); the old structure of mid-term plus final is replaced by contests and viva.

### a. Course Rationale
This course takes the practice habit of CP1 to harder problems and adds the one skill the contest does not test: thinking aloud while someone watches. Contests and interviews both reward clear, correct, efficient solutions written without help.

### b. Objectives
1. Solve rated 1200–1500 problems on graphs, DP, number theory and data structures.
2. Use binary search on the answer and basic range-query structures.
3. Explain an approach, its correctness and its complexity aloud.
4. Perform in a timed mock interview.

### c. Course Learning Outcomes (CLOs)
| # | CLO Description | Weightage (%) |
|---|---|---|
| CLO1 | Solve problems on graph traversal, shortest paths, DP, number theory and binary search on the answer under supervised contest conditions | 40 |
| CLO2 | Apply Fenwick and segment trees to range query and update problems | 15 |
| CLO3 | Explain and justify own solutions, including complexity, orally and in writing | 25 |
| CLO4 | Solve and explain interview-type problems live in a mock interview | 20 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA
| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| CLO1 | PLO1, PLO2 | C3, C4 | K3 | P1 | – | Weekly ladder, in-lab contests | Supervised contests |
| CLO2 | PLO2, PLO5 | C3, C4 | K4 | – | – | Mini-lecture, practice | Supervised contest |
| CLO3 | PLO10, PLO12 | C5 | K3 | – | A2 | Upsolving, peer explanation | Viva, post-mortems |
| CLO4 | PLO10 | C5, P4 | K3 | – | A2 | Mock interviews | Mock interview, viva |

### e. Course Content
Weekly practice ladder: about 6–8 problems at 1200–1500 outside class, logged in the repository.

| Week | Lab work | Deliverable or check | CLO |
|---|---|---|---|
| 1 | Review; graph traversal on contest problems (BFS, DFS, grids, components) | Ladder log | CLO1 |
| 2 | Shortest paths: Dijkstra, 0-1 BFS; graph modelling | Ladder log | CLO1 |
| 3 | Trees: rooted trees, subtree queries, diameter, LCA with binary lifting | Ladder log | CLO1 |
| 4 | Dynamic programming: knapsack-type, DP on sequences, bitmask DP intro | Ladder log | CLO1 |
| 5 | DP on grids and trees; counting DP; reconstructing the answer | Ladder log | CLO1 |
| 6 | Number theory: modular inverse, binomial coefficients, sieve variants | Ladder log | CLO1 |
| 7 | **Supervised contest 1** (weeks 1–6, department judge, no AI, 2 hours) | Contest result | CLO1 |
| 8 | Binary search on the answer; ternary search; upsolving of contest 1 | Written post-mortem | CLO1, CLO3 |
| 9 | Fenwick tree (BIT) and prefix structures | Ladder log | CLO2 |
| 10 | Segment tree (point update, range query); lazy propagation overview | Ladder log | CLO2 |
| 11 | **Supervised contest 2** (weeks 8–10 plus review) | Contest result | CLO1, CLO2 |
| 12 | Interview drill 1: explaining approach aloud, complexity, clarifying questions; array/string patterns | Mock interview round (peer) | CLO3, CLO4 |
| 13 | Interview drill 2: hash maps, two pointers, stack/queue, trees and graph patterns on a whiteboard | Mock interview round (teacher) | CLO4 |
| 14 | Interview drill 3: DP and recursion patterns, testing your own code, handling hints; shared-editor session | Mock interview round (teacher) | CLO4 |
| 15 | Final supervised contest; **individual viva** (explain two own solutions, solve one new problem aloud) | Contest and viva record | CLO3, CLO4 |

### f. Marks Distribution
| Component | Marks |
|---|---|
| Attendance | 10 |
| Weekly explanations and written post-mortems | 10 |
| Supervised contest 1 (week 7, level 0) | 15 |
| Supervised contest 2 (week 11, level 0) | 15 |
| Final supervised contest (week 15) | 20 |
| Mock interviews (weeks 12–14, level 0, marked on a rubric: approach, correctness, complexity, communication) | 10 |
| Individual viva (week 15) | 20 |
| **Total** | **100** |

Continuous evaluation (40) = post-mortems 10 + contest 1 (15) + contest 2 (15); final (50) = final contest 20 + mock interviews 10 + viva 20. Rating and solve counts carry no marks. About 80% of marks are apply and above.

### g. Tools, environment and AI-use level
C++17, department judge (for example DOMjudge), Codeforces and CSES for practice, a shared online editor for mock interviews (any free one). Ordinary lab PCs; sections of about 30.

AI level 0 for contests, mock interviews and viva. Practice outside class may use AI as a tutor after an honest attempt; it is not assessed.

### h. Learning Materials
- Halim, S., Halim, F. and Effendy, S., Competitive Programming 4, Lulu, 2020–2022.
- Laaksonen, A., Guide to Competitive Programming, 2nd ed., Springer, 2020, and Competitive Programmer's Handbook (free).
- Cormen, T. H., Leiserson, C. E., Rivest, R. L. and Stein, C., Introduction to Algorithms, 4th ed., MIT Press, 2022.
- McDowell, G. L., Cracking the Coding Interview, 6th ed., CareerCup, 2015.
- Practice: Codeforces (1200–1500), CSES Problem Set, USACO Guide.

## CSE-3532 — Tools and Technologies for Internet Programming

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 4 | 0612 | 2 | 4 (lab only) | Core, Engineering | CSE-2340 (Software Development 1) | None formally; runs beside CSE-2423/2424 (shared project) |

### What changes

- **Moved** from semester 5 to semester 4, so students have full-stack skill by the end of year 2 and share one application with the Database Management Systems Lab (schema and queries marked there, API and deployment marked here).
- **Removed:** HTML, CSS, Tailwind, JavaScript basics, DOM and React fundamentals. They are now taught in CSE-2340; repeating them wastes four weeks. Firebase authentication is replaced by server-side authentication the students build themselves.
- **Kept:** Node.js and Express, a database-backed full-stack project, teamwork.
- **Added:** TypeScript; REST API design with OpenAPI; validation and central error handling; PostgreSQL through an ORM with migrations; one MongoDB unit; sessions, JWT and OAuth2 login; basic web security (OWASP Top 10); API tests with Vitest/Jest and Supertest; Docker and Docker Compose; deployment to a free cloud tier. These are the back-end skills asked for in almost every junior web vacancy.
- **Assessment** is now the lab pattern (attendance 10, continuous 40, final 50) with two supervised practical tests and an individual viva, replacing the theory-style mid-term and the cost-estimation outcome (now in CSE-3641).

### a. Course Rationale

Most software work done from Bangladesh for local and overseas clients is web back-end and full-stack work: building APIs, connecting them to databases, securing them and shipping them to the cloud. Students arrive from CSE-2340 able to build a React front end. This course makes them able to build and deploy the server side that the front end talks to, in a typed language, with tests and containers, as a team, on the same application whose database they design in CSE-2424.

### b. Objectives

1. Teach TypeScript and Node.js as a platform for server-side applications.
2. Develop the ability to design, document and implement REST APIs backed by relational and document databases.
3. Build working knowledge of authentication, authorisation and the most common web vulnerabilities.
4. Make testing, containerisation and cloud deployment part of normal development practice.
5. Give experience of team delivery of a full-stack application with individual accountability.

### c. Course Learning Outcomes (CLOs)

| # | CLO Description | Weightage (%) |
|---|---|---|
| CLO1 | Build a typed REST API in TypeScript with Node.js and Express that matches an OpenAPI specification, validates input and handles errors consistently | 30 |
| CLO2 | Integrate the API with PostgreSQL through an ORM or query builder (migrations, relations, transactions) and with MongoDB, and justify the choice of store | 20 |
| CLO3 | Implement authentication (sessions, JWT, OAuth2 login) and role-based authorisation, and defend the application against injection, XSS, CSRF and leaked secrets | 20 |
| CLO4 | Test the API automatically, package the application and database with Docker Compose, deploy it to a cloud service and connect the React client | 15 |
| CLO5 | Deliver a full-stack application as a team through Git and explain one's own contribution and AI use in a viva | 15 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA

| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| CLO1 | PLO3 | C3, P4 | K6 | P1 | – | Live coding, guided lab, API-first exercises | Weekly lab, practical test 1, project |
| CLO2 | PLO3 | C4, P4 | K6 | P1, P3 | – | Guided lab, schema walk-through with DBMS lab | Weekly lab, practical test 1, project |
| CLO3 | PLO5 | C3, P4 | K6 | P2 | A4 | Demonstration of attacks on a vulnerable app, then fixes | Weekly lab, practical test 2, project, viva |
| CLO4 | PLO5 | C3, P5 | K6 | – | A1 | Guided lab, pipeline demonstration | Practical test 2, project milestones |
| CLO5 | PLO9 | A3, C5 | – | P6 | A2 | Team project with milestone reviews | Project, peer review, individual viva |

### e. Course Content

Each week has 4 contact hours (normally two 2-hour sessions). All work is in a Git repository from week 1.

| Week | Lab work | Deliverable or check | CLO |
|---|---|---|---|
| 1 | TypeScript for JavaScript developers: types, interfaces, unions, generics, narrowing, `tsconfig`; npm scripts, ESLint, Prettier; HTTP recap (methods, status codes, headers) | Typed utility module with passing type check | CLO1 |
| 2 | Node.js runtime: modules, event loop, async/await, environment variables. Express: routing, middleware, layered structure (routes, controllers, services, repositories) | Skeleton API with health and CRUD routes on in-memory data | CLO1 |
| 3 | REST design: resources, verbs, status codes, pagination, filtering, versioning. Write the OpenAPI 3 document first; Swagger UI; testing endpoints with Bruno or Postman | OpenAPI file and matching endpoints | CLO1 |
| 4 | Input validation with Zod; central error-handling middleware; consistent error format (RFC 9457 problem details); structured logging with pino | Validated endpoints, error tests by hand | CLO1 |
| 5 | PostgreSQL from Node: Prisma or Drizzle (department picks one); migrations; parameterised queries; CRUD on the schema from CSE-2424 | Migrated database, repository layer | CLO2 |
| 6 | Relations, joins, transactions, the N+1 problem, connection pooling, seed data. **Team project starts** (teams of 3–4, one application shared with CSE-2424) | **Milestone 1:** project brief, OpenAPI contract, ERD agreed with DBMS lab | CLO2, CLO5 |
| 7 | MongoDB unit: document modelling, embedding vs referencing, Mongoose or native driver, simple aggregation; when a document store fits and when it does not | Small MongoDB-backed resource and a one-page comparison | CLO2 |
| 8 | **Supervised practical test 1** (2 h, level 0): build specified endpoints with validation on a given PostgreSQL schema. Then: password hashing (argon2/bcrypt), sessions and cookies | Test script; session login | CLO1, CLO2 |
| 9 | JWT access and refresh tokens; cookie flags; OAuth2/OpenID Connect login with Google or GitHub through a library; role-based and ownership checks. Connecting the React client: CORS, environment config, data fetching, protected routes | Login working end to end from the React client | CLO3, CLO4 |
| 10 | Web security: SQL/NoSQL injection, XSS, CSRF, broken access control, security headers (helmet), rate limiting, secrets outside Git, `npm audit`. Attack and fix a deliberately vulnerable app | **Milestone 2:** core endpoints and auth working | CLO3 |
| 11 | API testing: Vitest or Jest unit tests, Supertest integration tests against a test database, fixtures, coverage; running tests in GitHub Actions | Test suite with at least one test per endpoint | CLO4 |
| 12 | Docker: Dockerfile (multi-stage), `.dockerignore`, images and containers; Docker Compose for API + PostgreSQL (+ optional Redis); health checks | `docker compose up` runs the whole stack | CLO4 |
| 13 | Deployment to a free tier (for example Render or Koyeb for the API, Neon or Supabase for PostgreSQL, Vercel or Netlify for the client); environment secrets; logs; smoke tests | **Milestone 3:** public URL of the deployed application | CLO4 |
| 14 | **Supervised practical test 2** (2 h, level 0): add an authenticated endpoint with tests and fix a planted vulnerability. Then: project hardening, README and API docs, AI-use log | Test script; release candidate tagged | CLO3, CLO4 |
| 15 | Project demonstration and **individual viva** on the student's own commits | Final project and viva | CLO5 |

**Stretch work** (optional, for strong students): NestJS module structure, WebSockets, background jobs with a queue, file uploads to object storage.

### f. Marks Distribution

| Component | Marks |
|---|---|
| Attendance | 10 |
| Continuous evaluation: weekly lab work recorded in Git | 15 |
| Continuous evaluation: supervised practical tests 1 and 2 (10 + 10) | 20 |
| Continuous evaluation: milestone reviews 1–3 | 5 |
| Final project: working, deployed application (API, tests, OpenAPI, Docker, README) | 25 |
| Final project: individual viva | 20 |
| Final project: team demonstration and peer review | 5 |
| **Total** | **100** |

Higher-order (apply and above) share: about 85 of the 90 non-attendance marks. A student who cannot explain their own submitted code in the viva receives no project marks.

### g. Tools, environment and AI-use level

Node.js LTS, TypeScript, Express, Zod, Prisma or Drizzle, PostgreSQL, MongoDB Community or Atlas free tier, Vitest or Jest, Supertest, Docker Desktop or Docker Engine, Git and GitHub (free student plan), VS Code. Free cloud tiers as listed in week 13; no paid credit is needed. Lab PCs need 8 GB RAM for Docker; students without a capable laptop use GitHub Codespaces free hours.

| Component | AI-use level |
|---|---|
| Weekly lab work | 1 (tutor only) |
| Team project | 2 (pair programmer, with an AI-use log in the repository) |
| Supervised practical tests, viva | 0 |

### h. Learning Materials

**Text books**
1. Ethan Brown, *Web Development with Node and Express*, 2nd ed., O'Reilly, 2019.
2. Dan Vanderkam, *Effective TypeScript*, 2nd ed., O'Reilly, 2024.

**Reference books**
1. Mario Casciaro and Luciano Mammino, *Node.js Design Patterns*, 3rd ed., Packt, 2020.
2. Andrew Hoffman, *Web Application Security*, 2nd ed., O'Reilly, 2024.

**Official documentation**
TypeScript Handbook (typescriptlang.org); Node.js and Express documentation; OpenAPI Specification 3.1; Prisma or Drizzle ORM documentation; PostgreSQL and MongoDB manuals; OWASP Top 10 and OWASP Cheat Sheet Series; Docker documentation; Vitest and Supertest documentation; MDN Web Docs (HTTP).

## CSE-4745 — Numerical Methods

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 4 | 0613 | 2 | 2 | Core, Engineering | CSE-1121 (Computer Programming 1) | CSE-4746 (Numerical Methods Lab) — correction: the current syllabus lists CSE-1122 as co-requisite |

### What changes

- **Moved from semester 7 to semester 4.** Taught alongside a Python lab, it gives every student the numerical basis of machine learning (least squares, eigenvalues, gradient descent) one semester before Artificial Intelligence.
- **Kept:** error analysis, bisection/false position/Newton–Raphson/secant, Horner's rule, Gaussian elimination, LU, Jacobi and Gauss–Seidel, Lagrange and Newton divided-difference interpolation, least squares, numerical differentiation, trapezoidal and Simpson's rules, Euler, Heun and Runge–Kutta.
- **Removed or reduced:** Gauss forward/backward, Stirling and Bessel central-difference formulas, inverse interpolation, Weddle's and Boole's rules, Cramer's rule and matrix inversion as solution methods (kept as a one-line warning on cost), synthetic-division drills. These are hand-calculation techniques that a library call or a better method replaces.
- **Added:** IEEE 754 floating point, cancellation and conditioning; pivoting; cubic splines idea; the power method for eigenvalues; and optimisation (gradient descent, Newton's method) as the bridge to machine learning. Every method is tied to a computing use.

### a. Course Rationale

Every program that handles real numbers — a payroll system, a physics engine, a recommender, a neural network — depends on approximations that can fail quietly. This course teaches the standard numerical methods and, above all, how to judge their results: how errors arise in floating-point arithmetic, when an iteration converges, how sensitive a problem is to its data, and how to choose a step size. Students learn each method well enough to implement it (in the co-requisite lab) and then use the library version with understanding. The final weeks on eigenvalues and gradient-based optimisation prepare students directly for Artificial Intelligence in semester 5.

### b. Objectives

1. Explain the sources of numerical error and their effect on computed results.
2. Teach the standard methods for nonlinear equations, linear systems, interpolation and fitting, differentiation and integration, and ordinary differential equations.
3. Develop the ability to choose a method and its parameters for a stated accuracy and cost.
4. Connect numerical linear algebra and optimisation to ranking, data fitting and machine learning.

### c. Course Learning Outcomes (CLOs)

| # | CLO Description | Weightage (%) |
|---|---|---|
| CLO1 | Analyse round-off, truncation and propagated errors in a computation and explain their effect on a computing result. | 20 |
| CLO2 | Apply root-finding and linear-system methods, and assess convergence, cost and conditioning. | 30 |
| CLO3 | Apply interpolation, least-squares fitting, numerical differentiation and integration, and ODE solvers, choosing method and step size for a required accuracy. | 30 |
| CLO4 | Apply the power method and gradient-based optimisation and relate them to ranking and model training. | 20 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA

| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| CLO1 | PLO2 | C4 | K2, K3 | P1 | – | Lecture with short Python demonstrations of failures | Class test, mid-term |
| CLO2 | PLO1 | C3 | K2, K3 | P1 | – | Lecture, worked examples, problem sheets | Class test, mid-term |
| CLO3 | PLO1 | C4 | K2, K3 | P1 | – | Lecture, error-versus-step-size plots | SEE Group A and B |
| CLO4 | PLO2 | C3 | K2, K4 | P1 | – | Lecture, demonstration of gradient descent on a regression problem | SEE Group B, assignment |

### e. Course Content

**Section A (Mid-term, 30 marks)**

1. Floating point and error: IEEE 754 single and double precision, machine epsilon, rounding (including banker's rounding), absolute and relative error, truncation error from Taylor series, cancellation, error propagation, conditioning versus stability. Computing uses: why `0.1 + 0.2 != 0.3`, storing money, summing long series (Kahan summation).
2. Nonlinear equations: bisection, false position, fixed-point iteration, Newton–Raphson, secant; order of convergence; stopping criteria; multiple roots; Horner's rule. Computing uses: square-root routines, interest rate of a loan, inverse functions.
3. Linear systems: Gaussian elimination with partial pivoting, operation count, LU decomposition and reuse for many right-hand sides, Jacobi and Gauss–Seidel with convergence conditions, residual, norms and condition number. Computing uses: circuit and network equations, least squares, iterative ranking.

**Section B (SEE, 50 marks)** — Group A (20 marks)

4. Interpolation and curve fitting: Lagrange and Newton divided-difference polynomials, finite-difference tables, Runge's phenomenon, piecewise linear and cubic spline interpolation (idea); least-squares line, polynomial and linearised exponential fits via normal equations, and why library solvers use QR. Computing uses: sensor calibration, animation curves, fitting performance measurements.
5. Numerical differentiation and integration: forward, backward and central differences, step-size trade-off between truncation and round-off; trapezoidal and Simpson's 1/3 and 3/8 rules, composite rules and their errors. Computing uses: gradient checking in ML, area under an ROC curve, energy of a sampled signal.

Group B (30 marks)

6. Ordinary differential equations (initial-value problems): Euler, Heun (improved Euler), fourth-order Runge–Kutta, local and global error, step size and stability, systems of first-order ODEs. Computing uses: game physics, epidemic (SIR) models, RC circuit transients.
7. Eigenvalues: power method, Rayleigh quotient, shifted/inverse power method (idea), what library eigen-solvers do. Computing uses: PageRank, principal component analysis.
8. Optimisation: one-dimensional search (golden section, briefly), gradient descent and learning rate, Newton's method for minimisation, stochastic gradient descent idea; linear regression trained by gradient descent compared with least squares. Computing use: training machine-learning models.

| Week | Topics | CLO |
|---|---|---|
| 1 | Floating point, IEEE 754, machine epsilon, rounding, error measures | CLO1 |
| 2 | Truncation error, cancellation, propagation, conditioning and stability | CLO1 |
| 3 | Bisection, false position, fixed-point iteration | CLO2 |
| 4 | Newton–Raphson, secant, convergence order, Horner's rule | CLO2 |
| 5 | Gaussian elimination with pivoting, LU decomposition | CLO2 |
| 6 | Jacobi, Gauss–Seidel, norms, condition number | CLO2 |
| 7 | Polynomial interpolation: Lagrange, divided differences, splines idea | CLO3 |
| 8 | Least-squares fitting: line, polynomial, exponential | CLO3 |
| 9 | Numerical differentiation and the step-size trade-off | CLO3 |
| 10 | Trapezoidal and Simpson's rules, composite rules, error | CLO3 |
| 11 | Euler and Heun methods, error and stability | CLO3 |
| 12 | Runge–Kutta (RK4), systems of ODEs | CLO3 |
| 13 | Power method, PageRank and PCA as applications | CLO4 |
| 14 | Gradient descent, learning rate, Newton's method for minimisation | CLO4 |
| 15 | Regression by gradient descent versus least squares; review | CLO4 |

### f. Marks Distribution

| Component | Marks | AI level |
|---|---|---|
| Attendance | 10 | – |
| Class tests (2) and one problem-sheet assignment | 10 | Tests 0; assignment 1 |
| Mid-term (Section A) | 30 | 0 |
| Semester-end examination (Group A 20, Group B 30) | 50 | 0 |
| **Total** | **100** | |

Bloom distribution of the 90 written marks: remember 5, understand 15, apply 45, analyse/evaluate 25. Higher-order (apply and above): 70 of 90 (78%); recall 6%. Typical higher-order items: predict whether an iteration converges, find the error in a given Python routine, choose between Simpson's rule and a smaller trapezoidal step for a stated tolerance.

### g. Tools, environment and AI-use level

- Teacher demonstrations in Python (Colab or local Jupyter) with NumPy, SciPy and Matplotlib; a scientific calculator for examinations.
- AI-use level: class tests, mid-term and SEE — level 0; problem-sheet assignment — level 1.

### h. Learning Materials

**Text books**
1. Steven C. Chapra and Raymond P. Canale, *Numerical Methods for Engineers*, 8th ed., McGraw-Hill, 2021.
2. Jaan Kiusalaas, *Numerical Methods in Engineering with Python 3*, Cambridge University Press, 2013.

**Reference books**
1. Steven C. Chapra and David E. Clough, *Applied Numerical Methods with Python for Engineers and Scientists*, McGraw-Hill, 2022.
2. Richard L. Burden, J. Douglas Faires and Annette M. Burden, *Numerical Analysis*, 10th ed., Cengage, 2016.
3. S. S. Sastry, *Introductory Methods of Numerical Analysis*, 5th ed., PHI Learning, 2012.
4. NumPy and SciPy documentation (numpy.org/doc, docs.scipy.org).

## CSE-4746 — Numerical Methods Lab

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 4 | 0613 | 1 | 2 | Core, Engineering | CSE-1122 (Computer Programming 1 Lab) | CSE-4745 (Numerical Methods) |

### What changes

- **Moved from semester 7 to semester 4.** This is now the course in which every student becomes fluent in Python, building on the three-week Python on-ramp at the end of Data Structures Lab (CSE-2322). CSE-3636 Artificial Intelligence Lab in semester 5 assumes this fluency.
- **Kept:** implementing each numerical method as a program, from root finding to Runge–Kutta, and a final project.
- **Changed:** the language is Python (the current synopsis leaves it open: MATLAB, Python or C++). Each method is written by hand first and then compared with the NumPy/SciPy routine, with error and convergence plots, so students learn both how the method works and how professionals call it.
- **Removed:** exercises on central-difference interpolation formulas, inverse interpolation, Cramer's rule and matrix-inversion solvers (removed from the theory course).
- **Added:** three weeks of Python consolidation (functions, lists and dictionaries, files, NumPy arrays and vectorisation, Matplotlib); floating-point experiments; power method and gradient descent; a supervised practical test and an individual viva. The "external participation" mark in the current pattern is replaced by graded weekly work in Git.

### a. Course Rationale

Python with NumPy is the working language of data science, machine learning and scientific computing, and much of the AI material from semester 5 onward assumes it. This lab gives every student that fluency through a subject that rewards careful programming: numerical methods. Writing bisection, Gaussian elimination or Runge–Kutta from the algorithm teaches loops, arrays, functions and testing; comparing the result with SciPy and plotting the error teaches students to doubt and check numbers. A small modelling or data-fitting project closes the course.

### b. Objectives

1. Make every student fluent in Python for numerical work: functions, core data structures, files, NumPy arrays, vectorisation and plotting.
2. Implement the methods of CSE-4745 and verify them against library routines.
3. Develop the habit of measuring accuracy, convergence and running time.
4. Apply numerical methods to model or fit real data and explain the results.

### c. Course Learning Outcomes (CLOs)

| # | CLO Description | Weightage (%) |
|---|---|---|
| CLO1 | Write correct, readable Python programs using functions, lists, dictionaries, files, NumPy arrays and Matplotlib. | 25 |
| CLO2 | Implement numerical methods from their algorithms and verify them against NumPy/SciPy routines. | 35 |
| CLO3 | Analyse accuracy, convergence and cost of methods using error plots and timing, and choose a suitable method. | 20 |
| CLO4 | Model or fit a real dataset numerically, and report and defend the results. | 20 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA

| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| CLO1 | PLO5 | P3, C3 | K4, K6 | – | – | Short demonstration, graded exercises, pair debugging | Weekly lab work, practical test |
| CLO2 | PLO1 | C3, P4 | K2, K4 | P1 | – | Algorithm walk-through, implement-then-compare sheets | Weekly lab work, practical test |
| CLO3 | PLO4 | C4 | K2, K4 | P1 | – | Plotting error against step size or iteration | Weekly lab work, project |
| CLO4 | PLO10 | C5, A3 | K4, K6 | P2 | A1 | Project brief, milestone check | Project notebook and report, viva |

### e. Course Content

| Week | Lab work | Deliverable or check | CLO |
|---|---|---|---|
| 1 | Python consolidation 1: Jupyter/VS Code and Colab, Git repository; functions, lists, dictionaries, comprehensions, modules. Exercises: significant digits, banker's rounding, Horner's rule | Exercises pushed to Git, simple `assert` tests | CLO1 |
| 2 | Python consolidation 2: reading and writing CSV files, exceptions, NumPy arrays, vectorisation versus loops (timed), floating-point experiments (machine epsilon, cancellation, Kahan summation) | Notebook with timing table and float experiments | CLO1 |
| 3 | Python consolidation 3: Matplotlib (line, log-scale, subplots). Bisection by hand; plot error against iteration | Bisection function with tests and convergence plot | CLO1, CLO2 |
| 4 | False position, Newton–Raphson, secant; compare with `scipy.optimize`; log-error plots showing convergence order | Comparison table and plot | CLO2, CLO3 |
| 5 | Gaussian elimination with partial pivoting and LU by hand; compare with `numpy.linalg.solve` and `scipy.linalg.lu`; time against matrix size | Solver, tests, timing plot | CLO2, CLO3 |
| 6 | Jacobi and Gauss–Seidel; convergence on diagonally dominant matrices; ill-conditioning with the Hilbert matrix, residual versus error | Notebook with condition-number experiment | CLO2, CLO3 |
| 7 | Lagrange and Newton divided-difference interpolation; Runge's phenomenon; `scipy.interpolate.CubicSpline` | Interpolation plots | CLO2 |
| 8 | Least squares: normal equations by hand, `numpy.linalg.lstsq`, `numpy.polyfit`; fit sorting-algorithm run times to *n log n*; residual plots. Project brief issued | Fitting notebook | CLO2, CLO3 |
| 9 | Numerical differentiation (error against *h* on a log–log plot); trapezoidal and Simpson's rules, error against *n*; `scipy.integrate.quad` | Error plots with explanation | CLO2, CLO3 |
| 10 | **Supervised practical test** (level 0): write and test Python functions for two methods from weeks 3–9 on lab PCs, with a plot | Graded on lab PCs | CLO1, CLO2 |
| 11 | Euler, Heun and RK4 by hand; compare with `scipy.integrate.solve_ivp`; SIR epidemic model | ODE notebook, step-size study | CLO2, CLO3 |
| 12 | Power method; PageRank on a small link graph; compare with `numpy.linalg.eig`. Project milestone: data and method chosen | Notebook; milestone check | CLO2, CLO4 |
| 13 | Gradient descent and Newton's method for minimisation; linear regression by gradient descent versus `lstsq`; effect of learning rate | Notebook with learning-rate plots | CLO2, CLO3 |
| 14 | Project completion: notebook and 4–6 page report; demonstration in section | Project submission and demo | CLO4 |
| 15 | **Individual viva** on project and weekly work | Viva | CLO4 |

Project examples (individual): fit and forecast monthly electricity demand; model laptop CPU cooling with an ODE and fit its constant; SIR fit to published dengue case counts; compare root finders for a loan interest-rate calculator; PageRank on the department website's links. Stretch: adaptive step-size RK, or sparse iterative solvers.

### f. Marks Distribution

| Component | Marks | AI level |
|---|---|---|
| Attendance | 10 | – |
| Weekly lab work recorded in Git (weeks 1–9, 11–13) | 20 | 1 |
| Supervised practical test (week 10) | 20 | 0 |
| Project: notebook 15, report and demonstration 15 | 30 | 1, with disclosure |
| Individual viva (week 15) | 20 | 0 |
| **Total** | **100** | |

Continuous evaluation = 40 (lab work 20, practical test 20); final project = 50 (project 30, viva 20). A student who cannot explain their submitted project receives no project marks. Higher-order share: about 70% of marks (implementation, error analysis, project, viva) assess apply level and above.

### g. Tools, environment and AI-use level

- Python 3 with NumPy, SciPy, Matplotlib and pytest; Jupyter or VS Code on lab PCs, Google Colab at home. GitHub for submissions. All free.
- AI-use levels: weekly lab work and project — level 1 (AI may explain errors and concepts, may not write the solution; students note any use in the README); practical test and viva — level 0.

### h. Learning Materials

1. Jaan Kiusalaas, *Numerical Methods in Engineering with Python 3*, Cambridge University Press, 2013.
2. Steven C. Chapra and David E. Clough, *Applied Numerical Methods with Python for Engineers and Scientists*, McGraw-Hill, 2022.
3. Jake VanderPlas, *Python Data Science Handbook*, 2nd ed., O'Reilly, 2023 (chapters on NumPy and Matplotlib).
4. NumPy, SciPy and Matplotlib official documentation; the official Python tutorial (docs.python.org).


---

# Semester 5

## CSE-3521 — Computer Architecture

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 5 | 0613 | 3 | 3 | Core, Engineering | CSE-2323 (Digital Logic Design) | None |

**Prerequisite correction:** the current synopsis gives "CSE-2305 (Digital Logic Design)". No CSE-2305 exists; the course list gives CSE-2323, which is correct.

### What changes
- **Kept:** the Patterson–Hennessy structure of the current synopsis: performance, instruction set, computer arithmetic, single-cycle datapath and control, pipelining and hazards, memory hierarchy and caches, I/O, and the virtual-memory interface.
- **Changed:** the running example moves from MIPS to RISC-V, an open ISA now used in teaching, embedded products and research, with free simulators (RARS, Ripes) and a current edition of the main text. Multi-cycle and microprogrammed control are reduced to one class of history, since no modern design is taught that way first.
- **Removed:** "Matrix-chain multiplication and longest common subsequence ... complexity analysis" in segment 3. These are algorithm topics (CSE-2421) and do not belong under this title.
- **Added:** Amdahl's law and current benchmarks; instruction-level parallelism and branch prediction; cache-aware code; storage (SSD/NVMe, RAID) and dependability; multicore and cache coherence; SIMD, GPUs and AI accelerators at overview level; energy and the power wall. Datapath components are described in Verilog, practising the HDL skill introduced in CSE-2324 (plan section 3).
- **Assessment fixed:** the current table uses a 70/30 CIE/SEE split, which the university rule does not permit, and its components (10 + 30 + 50) total 90 because the class-test column is missing. It now follows the rule: attendance 10, class tests/assignments 10, mid-term 30, SEE 50.

### a. Course Rationale
Software performance is decided by hardware: pipelines, caches, cores and accelerators. A programmer who knows why a cache miss costs a hundred cycles, why branchy code is slow, or why a GPU suits matrix work writes faster code and chooses hardware sensibly, whether for an embedded device, a server or a machine-learning job. The course explains how a processor executes instructions, from the ISA through the datapath to the memory system and parallel hardware, using RISC-V throughout, and connects to the operating-system view of memory and I/O taught in CSE-3631.

### b. Objectives
1. Measure and reason about computer performance quantitatively.
2. Program and trace a RISC-V processor at the assembly level.
3. Design a simple datapath and control unit and describe parts of it in Verilog.
4. Analyse how pipelines and memory hierarchies affect performance.
5. Compare parallel architectures and their energy cost for given workloads.

### c. Course Learning Outcomes (CLOs)
| # | CLO Description | Weightage (%) |
|---|---|---|
| 1 | Calculate and compare performance using execution time, CPI, clock rate, Amdahl's law and benchmark results | 15 |
| 2 | Write, encode and trace RISC-V assembly programs, including procedures and the calling convention | 20 |
| 3 | Apply computer arithmetic and design the datapath and control for a RISC-V subset, describing components in Verilog | 25 |
| 4 | Analyse pipeline hazards and memory-hierarchy behaviour (forwarding, stalls, branch prediction, cache organisation, AMAT, TLB) | 25 |
| 5 | Evaluate multicore, SIMD, GPU and accelerator designs, I/O and energy trade-offs for a stated workload | 15 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA
| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| 1 | PLO2 | C4 | K2, K3 | P1 | – | Worked problems on real benchmark data | Class test, mid-term |
| 2 | PLO1, PLO5 | C3 | K3, K4 | – | – | RARS/Ripes exercises in class | Assignment, mid-term |
| 3 | PLO3 | C5 | K4, K5 | P1 | – | Datapath design in class; Verilog assignment (Icarus Verilog) | Assignment, SEE |
| 4 | PLO2 | C4 | K3, K4 | P1, P3 | – | Pipeline diagrams in Ripes; cache simulation problems | SEE |
| 5 | PLO2, PLO12 | C5 | K4, K8 | P1, P2 | – | Case comparisons (CPU vs GPU vs accelerator) | SEE |

### e. Course Content

**Section A (mid-term, 30 marks; weeks 1–6)**
1. *Abstractions and performance:* layers from application to transistor; technology trends, end of Dennard scaling, the power wall; execution time, CPI, clock rate, the performance equation; Amdahl's law; benchmarks (SPEC CPU, MLPerf in outline); why MIPS and peak FLOPS mislead.
2. *Instruction set architecture with RISC-V:* operations and operands, registers, memory and alignment, instruction formats (R, I, S, B, U, J), logical and shift operations, branches and loops, procedures, stack and calling convention, addressing; translating and running a program (compile, assemble, link, load); RISC versus CISC (x86) and ARM in comparison.
3. *Arithmetic:* signed and unsigned numbers, overflow, ALU design, multiplication and division hardware, IEEE 754 floating point, rounding, subword parallelism.

**Section B (SEE, 50 marks; weeks 7–15)**
Group A (20 marks)
4. *Datapath and control:* clocking methodology, state elements, single-cycle datapath for R-, I-, S- and B-type instructions, main and ALU control, Verilog descriptions of the ALU, register file and control; multi-cycle and microprogrammed control as history (one class).
5. *Pipelining and ILP:* five-stage pipeline, structural, data and control hazards, forwarding and stalls, branch prediction, exceptions; multiple issue, superscalar and out-of-order execution and speculation at concept level.

Group B (30 marks)
6. *Memory hierarchy:* locality; SRAM and DRAM; direct-mapped, set-associative and fully associative caches; replacement and write policies; AMAT and multilevel caches; cache-aware code (loop order, blocking).
7. *Virtual memory, I/O and storage:* address translation in hardware, page tables and TLB, cache–TLB interaction (handed to CSE-3631 for the OS side); buses and PCIe, interrupts and DMA; SSD and NVMe; RAID and dependability (MTTF, availability).
8. *Parallelism and energy:* multicore, shared memory, cache coherence (snooping, MSI), memory consistency idea; SIMD and vector extensions (RISC-V V, AVX); GPUs and the SIMT model; AI accelerators (systolic arrays, as in TPUs) in overview; warehouse-scale computers; energy per operation and performance per watt.

| Week | Topics | CLO |
|---|---|---|
| 1 | Abstraction layers, technology trends, power wall | 1 |
| 2 | Performance equation, Amdahl's law, benchmarks | 1 |
| 3 | RISC-V operations, registers, memory, formats; RARS/Ripes | 2 |
| 4 | Branches, procedures, stack, calling convention; compile–link–load; RISC vs CISC | 2 |
| 5 | Signed numbers, overflow, ALU design, multiplication and division | 3 |
| 6 | IEEE 754 floating point, rounding; subword parallelism | 3 |
| 7 | Single-cycle datapath; Verilog ALU and register file | 3 |
| 8 | Control unit; full single-cycle design; multi-cycle and microcode as history | 3 |
| 9 | Pipelined datapath; data hazards, forwarding, stalls | 4 |
| 10 | Control hazards, branch prediction, exceptions; multiple issue and out-of-order in concept | 4 |
| 11 | Caches: organisation, mapping, replacement, write policy | 4 |
| 12 | AMAT, multilevel caches, cache-aware code | 4 |
| 13 | Virtual memory and TLB; I/O, interrupts, DMA, PCIe, SSD/NVMe, RAID | 4, 5 |
| 14 | Multicore, cache coherence, SIMD and vector | 5 |
| 15 | GPUs, AI accelerators, warehouse-scale computers, energy; review | 5 |

**Assignment (in class-test/assignment marks):** describe and simulate an ALU and register file in Verilog with a testbench (Icarus Verilog or EDA Playground). Every passing student must be able to compute speed-up with Amdahl's law, trace a RISC-V procedure call, draw a pipeline diagram with forwarding, and compute the hit or miss sequence for a small cache. Stretch work: complete a single-cycle RISC-V core in Verilog that runs a test program.

### f. Marks Distribution
| Bloom level | Attendance (10) | Class test / assignment (10) | Mid-term (30) | SEE (50) | Total |
|---|---|---|---|---|---|
| Remember / Understand | – | 1 | 6 | 9 | 16 |
| Apply | – | 5 | 14 | 17 | 36 |
| Analyse | – | 2 | 7 | 14 | 23 |
| Evaluate / Create | – | 2 | 3 | 10 | 15 |
| Affective (responding) | 10 | – | – | – | 10 |
| **Total** | **10** | **10** | **30** | **50** | **100** |

Higher-order (apply and above) marks: 74 of 90 written marks (82%); recall 16 of 90 (18%).

### g. Tools, environment and AI-use level
RARS and Ripes (RISC-V simulators with pipeline and cache visualisation), Icarus Verilog with GTKWave or EDA Playground. All free; ordinary lab PCs. The course has no lab; tools are used in class and for the assignment.

| Component | AI-use level |
|---|---|
| Quizzes, class tests, mid-term, SEE | 0 |
| Verilog assignment | 2 (logged; student explains the design in a short oral check) |

### h. Learning Materials
**Text books**
1. David A. Patterson, John L. Hennessy, *Computer Organization and Design RISC-V Edition: The Hardware/Software Interface*, 2nd ed., Morgan Kaufmann, 2020.

**Reference books**
1. John L. Hennessy, David A. Patterson, *Computer Architecture: A Quantitative Approach*, 6th ed., Morgan Kaufmann, 2017.
2. Sarah L. Harris, David Harris, *Digital Design and Computer Architecture: RISC-V Edition*, Morgan Kaufmann, 2021.

**Official documentation**
- The RISC-V Instruction Set Manual, Volume I: Unprivileged ISA (riscv.org); Ripes and RARS documentation.

## CSE-3523 — Microprocessors, Microcontrollers and Embedded Systems

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 5 | 0613 | 3 | 3 | Core, Engineering | CSE-2323 (Digital Logic Design) | CSE-3524 (Microprocessors, Microcontrollers and Embedded Systems Lab) |

### What changes
- **Kept:** how a processor works (registers, buses, fetch-decode-execute, addressing modes, interrupts, pipelining, DMA, memory-mapped I/O). These are the fundamentals and stay.
- **Reduced to about three weeks:** 8086 detail (segment arithmetic, 8259A, 8255A, 80186–Itanium survey, bit-slice processors, daisy chain). No employer uses them; the 8086 is kept only as a small teaching machine.
- **Removed:** the 8051 and its instruction set. It is replaced by ARM Cortex-M and ESP32, which are the parts students will meet in industry and in the lab.
- **Added:** memory map, GPIO, timers and PWM, NVIC interrupts, ADC/DAC, UART/I2C/SPI, embedded C practice, power modes, RTOS concepts, Wi-Fi/BLE and MQTT, IoT system structure, embedded security basics. This delivers the "modern microcontrollers, sensors, IoT" skill assigned to this course.
- **Reworked:** the IoT unit (a list of terms such as value chains and governance) becomes a system-structure unit with a worked sensor-to-dashboard example.
- Course moves no semester (S5). It shares boards with EEE-2421/2422 in the same semester.

### a. Course Rationale
Most computers a graduate will work with are microcontrollers in phones, vehicles, meters, factory machines and sensors. This course explains how a processor executes instructions, then shows how a modern microcontroller connects that processor to the physical world through peripherals, interrupts and buses. It prepares students for firmware, IoT and automation roles and for the Real Time Embedded Systems and Computer Interfacing options.

### b. Objectives
1. Explain how a processor fetches, decodes and executes instructions, and trace short assembly programs.
2. Describe the architecture and memory map of an ARM Cortex-M microcontroller and its main peripherals.
3. Write and read embedded C for GPIO, timers, interrupts, ADC and serial buses.
4. Describe how embedded devices connect to networks and cloud services, and the main security risks.
5. Choose a microcontroller and peripherals for a stated requirement and justify the choice.

### c. Course Learning Outcomes (CLOs)
| # | CLO Description | Weightage (%) |
|---|---|---|
| 1 | Trace the execution of short assembly programs and explain the processor structures involved (registers, addressing, stack, interrupts) | 20 |
| 2 | Interpret the architecture, memory map and peripheral registers of a Cortex-M/ESP32 microcontroller | 25 |
| 3 | Write and debug embedded C that uses GPIO, timers/PWM, interrupts, ADC and UART/I2C/SPI | 30 |
| 4 | Design the structure of a connected embedded device (sensor, MCU, radio, broker, dashboard), including power and security choices | 25 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA
| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| 1 | PLO1, PLO2 | C3, C4 | K3 | – | – | Lecture, worked traces on paper and simulator | Mid-term, quiz |
| 2 | PLO1 | C2, C4 | K3, K6 | – | – | Lecture, reading datasheet and reference manual extracts | Mid-term, assignment |
| 3 | PLO2, PLO5 | C3, C4 | K4, K6 | P1 | – | Live coding, code-reading exercises, code with defects to find | Class tests, SEE Group A |
| 4 | PLO3, PLO12 | C5, C6 | K5, K6 | P1, P3 | – | Case study, design exercise, reading of vendor documentation | SEE Group B, assignment |

### e. Course Content
**Section A (Mid-term, 30 marks)**
1. Processor fundamentals: von Neumann and Harvard, registers, buses, fetch-decode-execute, instruction formats, pipelining idea (CLO1)
2. Addressing modes, stack, procedure calls, a little assembly on the 8086 (as a teaching machine) and ARM Thumb, interrupt vector idea (CLO1)
3. Cortex-M architecture: register set, memory map, startup code and vector table, bit-banding/registers, GPIO, reading a reference manual (CLO2)

**Section B (SEE, 50 marks)** — Group A (20 marks)
4. Timers, PWM, input capture; NVIC and interrupt handling; ADC/DAC; sampling basics (CLO2, CLO3)
5. Serial buses: UART, I2C, SPI; DMA; polling versus interrupts (CLO3)

Group B (30 marks)
6. Embedded C practice (volatile, bit manipulation, state machines, debouncing), power and sleep modes, RTOS concepts: tasks, scheduling, queues, semaphores (CLO3, CLO4)
7. Connectivity and IoT structure: Wi-Fi, BLE, MQTT, HTTP, gateways, cloud dashboards (CLO4)
8. Embedded security basics (secure boot, firmware update, keys, default passwords) and integrated case review (CLO4)

| Week | Topics | CLO |
|---|---|---|
| 1 | Processor model, buses, memory, fetch-decode-execute | 1 |
| 2 | Instruction formats, registers, pipelining, DMA idea | 1 |
| 3 | Addressing modes, stack, calls, simple assembly, interrupts and vector table | 1 |
| 4 | Cortex-M architecture and memory map, startup sequence | 2 |
| 5 | GPIO registers, clock tree, reading datasheets | 2 |
| 6 | Lab-aligned revision; mid-term | 1, 2 |
| 7 | Timers, PWM, input capture | 2, 3 |
| 8 | NVIC, ISR rules, ADC/DAC and sampling | 3 |
| 9 | UART and SPI | 3 |
| 10 | I2C, DMA, bus comparison | 3 |
| 11 | Embedded C practice: volatile, state machines, debouncing, memory use | 3 |
| 12 | Power modes; RTOS concepts (tasks, queues, semaphores) | 3, 4 |
| 13 | Wi-Fi, BLE, MQTT, HTTP | 4 |
| 14 | IoT system structure, cloud dashboards, gateways | 4 |
| 15 | Embedded security basics; case review | 4 |

### f. Marks Distribution
| Component | Marks |
|---|---|
| Attendance | 10 |
| Class tests / assignments / quizzes | 10 |
| Mid-term (Section A) | 30 |
| Semester-end examination (Section B) | 50 |
| **Total** | **100** |

At least 60% of written marks test application, analysis, evaluation or design (tracing code, finding defects in ISRs, choosing a peripheral or bus, designing a device); at most 20% test recall.

### g. Tools, environment and AI-use level
Tools: emu8086 or an ARM simulator, Wokwi, Tinkercad, STM32CubeIDE or Arduino/PlatformIO, ESP-IDF or Arduino-ESP32, Mosquitto MQTT broker. Boards (ESP32, STM32 Nucleo or Blue Pill) are used in the lab; the lecture needs only a projector.

| Component | AI-use level |
|---|---|
| Class tests, quizzes, mid-term, SEE | 0 |
| Assignments | 1 (AI as tutor, not as solution writer) |

### h. Learning Materials
- Yiu, J. *The Definitive Guide to ARM Cortex-M3 and Cortex-M4 Processors*, 3rd ed., Newnes/Elsevier, 2013.
- Valvano, J. W. *Embedded Systems: Introduction to ARM Cortex-M Microcontrollers*, 5th ed., self-published, 2014; and *Real-Time Interfacing to ARM Cortex-M Microcontrollers*.
- Mazidi, M. A., Naimi, S., Naimi, S. *STM32 Arm Programming for Embedded Systems*, MicroDigitalEd, 2018.
- Brey, B. B. *The Intel Microprocessors*, 8th ed., Prentice Hall, 2009 (first three weeks only).
- Documentation: ARM Cortex-M Technical Reference Manuals; STM32 reference manuals and datasheets; ESP-IDF Programming Guide (Espressif); FreeRTOS documentation; MQTT 3.1.1/5 specification (OASIS).

## CSE-3524 — Microprocessors, Microcontrollers and Embedded Systems Lab

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 5 | 0613 | 1 | 2 | Core, Engineering | CSE-2324 (Digital Logic Design Lab) | CSE-3523 (Microprocessors, Microcontrollers and Embedded Systems) |

### What changes
- **Kept:** a short block of assembly programming (so students see instructions run), and the team IoT mini-project with ESP32 that the current lab already has.
- **Reduced:** the 8086 trainer-kit work (multi-byte arithmetic, 8255A LED, dot-matrix and 7-segment control) goes from about eight weeks to two, on the emu8086 simulator. The Win8086 kits and 8255A are legacy parts.
- **Added:** hands-on work on boards: GPIO, interrupts, timers/PWM, ADC with sensors, UART/I2C/SPI devices, a FreeRTOS or scheduler exercise, and ESP32-to-MQTT-to-dashboard. These support the modern microcontroller and IoT skill.
- **Replaced:** Blynk (a proprietary service) by an open MQTT broker and a Node-RED or Grafana dashboard, so students learn the protocol rather than one product.
- **Assessment fixed:** the current table lists mid-term and lab exam without a practical test or viva. This version adds a supervised bench test and an individual viva.
- Uses the same boards as EEE-2422 in S5, so boards are bought once and shared.

### a. Course Rationale
Firmware is learnt by making hardware behave. Students write C for real boards, read signals on a logic analyser, and finish with a connected device that sends sensor data to a dashboard. The course is the practical half of CSE-3523 and prepares students for embedded and IoT work and the optional embedded courses.

### b. Objectives
1. Run and trace assembly programs on a simulator.
2. Program GPIO, interrupts, timers/PWM and ADC on a microcontroller board.
3. Communicate with devices over UART, I2C and SPI.
4. Build and demonstrate a networked device in a team, and explain every part of it individually.

### c. Course Learning Outcomes (CLOs)
| # | CLO Description | Weightage (%) |
|---|---|---|
| 1 | Write and trace short assembly programs on a simulator | 10 |
| 2 | Program GPIO, interrupts, timers/PWM and ADC on a board and verify behaviour with instruments | 30 |
| 3 | Interface UART, I2C and SPI devices and a simple RTOS task set | 25 |
| 4 | Build, test and document a team IoT device that publishes sensor data over MQTT | 25 |
| 5 | Explain and defend one's own code and work in a team using Git and a logged AI-use record | 10 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA
| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| 1 | PLO1, PLO5 | C3 | K3 | – | – | Guided simulator exercises | Weekly lab, practical test |
| 2 | PLO2, PLO5 | C3, P3 | K4, K6 | P1 | – | Guided board exercises, logic analyser | Weekly lab, practical test |
| 3 | PLO3, PLO5 | C4, P4 | K5, K6 | P1, P3 | A1 | Device exercises, scheduler/FreeRTOS task | Weekly lab, practical test |
| 4 | PLO3, PLO9, PLO11 | C6, P5 | K5, K6 | P1, P3 | A1 | Team mini-project with milestones | Project, demo |
| 5 | PLO9, PLO10, PLO12 | A3, C5 | K8 | – | A2 | Git review, viva | Viva, repository check |

### e. Course Content
| Week | Lab work | Deliverable or check | CLO |
|---|---|---|---|
| 1 | emu8086: registers, memory, arithmetic, loops, array search (min, max, mean) | Programs committed to Git | 1 |
| 2 | Assembly: stack, procedures, interrupts in the simulator; trace a program by hand | Hand trace plus screenshot | 1 |
| 3 | Board setup; GPIO output/input; button debouncing | Blinking and button-toggle programs | 2 |
| 4 | External interrupts and ISR rules; compare polling with interrupts | Measured response on logic analyser | 2 |
| 5 | Timers and PWM: LED fading, servo pulse | Waveform capture | 2 |
| 6 | ADC with sensors (LM35/thermistor, LDR); calibration | Data table and plot | 2 |
| 7 | UART: serial command parser | Working parser | 3 |
| 8 | **Supervised practical test 1** (GPIO, interrupt, timer, ADC; no AI) | Bench task, 15 marks | 2 |
| 9 | I2C sensor/OLED and SPI device | Logic-analyser trace of one transaction | 3 |
| 10 | FreeRTOS (or cooperative scheduler): two tasks, a queue | Task diagram and code | 3 |
| 11 | ESP32 Wi-Fi; publish data over MQTT; subscribe from a PC | Messages seen on broker | 4 |
| 12 | Project proposal, design, parts list; start building | Proposal and block diagram | 4 |
| 13 | Dashboard (Node-RED or Grafana); power and sleep measurement | Live dashboard | 4 |
| 14 | Project integration, test, documentation | Test log, README | 4 |
| 15 | Project demonstration and **individual viva** | Demo, viva | 4, 5 |

Pass requirement: every passing student completes weeks 3–11 exercises. Stretch work: BLE, deep sleep, OTA.

### f. Marks Distribution
| Component | Marks |
|---|---|
| Attendance | 10 |
| Weekly lab work (Git repository) | 15 |
| Supervised practical test (week 8) | 15 |
| Lab report / quiz | 10 |
| Project demonstration and report | 30 |
| Individual viva | 20 |
| **Total** | **100** |

Continuous evaluation = 15 + 15 + 10 = 40; final project = 30 + 20 = 50. About 75% of marks are apply and above.

### g. Tools, environment and AI-use level
Boards: ESP32 and STM32 Nucleo or Blue Pill (the EEE-2422 boards are shared); sensors, breadboards, USB logic analysers (one per bench). Software: emu8086, Arduino/PlatformIO or STM32CubeIDE, Wokwi, Mosquitto, Node-RED or Grafana. Sections of about 30 students use boards in pairs; about 15 boards per section.

| Component | AI-use level |
|---|---|
| Weekly lab work | 2 (disclosed, logged, defended) |
| Practical test, viva | 0 |
| Project | 2 |

### h. Learning Materials
- Valvano, J. W. *Embedded Systems: Introduction to ARM Cortex-M Microcontrollers*, 5th ed., 2014.
- Yu, Y. and Marut, C. *Assembly Language Programming and Organization of the IBM PC*, McGraw-Hill, 1992/2009 (weeks 1–2).
- Documentation: ESP-IDF Programming Guide; STM32 reference manuals; FreeRTOS Reference Manual and Kernel documentation; Mosquitto and Node-RED docs.

## CSE-3525 — Data Communication

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 5 | 0612 | 3 | 3 | Core, Engineering | None | None |

### What changes
- **Kept:** the physical- and link-layer core of the current synopsis: signals, bandwidth, impairments, Nyquist and Shannon limits, guided and unguided media, line and block coding, PCM, digital modulation (ASK, FSK, PSK, QAM), multiplexing (FDM, WDM, TDM), spread spectrum, switching, error detection and correction, flow and error control (Stop-and-Wait, Go-Back-N, Selective Repeat), HDLC and PPP. Forouzan remains the main text.
- **Reduced or removed:** standards-organisation lists and the device catalogue (hub, bridge, gateway) cut to one class; SONET/SDH, dial-up modems and legacy cellular telephony reduced to a paragraph, because employers no longer meet them. "Wired LAN, connecting LANs, backbone networks and VLAN" is removed: Ethernet, switching and VLANs are taught in CSE-3633 and configured in CSE-3634, so teaching them here duplicated a full segment.
- **Added:** frequency-domain analysis that uses the Fourier series and transform from MATH-2407 (semester 4); BER versus SNR and constellation diagrams; OFDM and MIMO as the basis of Wi-Fi, 4G and 5G; MAC protocol families including OFDMA; an overview of 4G LTE and 5G NR, LEO satellite systems and fibre access (FTTH/GPON); short simulation demonstrations in Python/NumPy (GNU Radio Companion optional) in most weeks.
- **Hand-over:** this course ends at framing, link control and medium-access principles. CSE-3633 starts from Ethernet and LANs and does the ALOHA/CSMA throughput analysis.
- **Semester:** the current synopsis header says 6th semester; the plan places the course in semester 5 so it precedes Computer Networks.

### a. Course Rationale
Everything a network carries is first a signal on a wire, a fibre or a radio channel. Engineers who understand bandwidth, noise, coding, modulation and error control can explain why Wi-Fi slows down at range, why fibre carries more than copper, how 5G reaches high rates, and how a link recovers from errors. These ideas underpin networking, IoT, embedded and wireless work. The course gives that foundation with quantitative problems and short simulations, and hands over to CSE-3633 at the link layer.

### b. Objectives
1. Analyse signals and channels in the time and frequency domains and compute their limits.
2. Compare media and transmission techniques for stated link requirements.
3. Apply coding, modulation, multiplexing and error-control techniques quantitatively.
4. Explain how modern wired, wireless, cellular and satellite access systems use these techniques.

### c. Course Learning Outcomes (CLOs)
| # | CLO Description | Weightage (%) |
|---|---|---|
| 1 | Analyse signals in the time and frequency domains and compute bandwidth, attenuation, SNR, Nyquist and Shannon capacity and delay metrics | 25 |
| 2 | Compare guided media and wireless propagation for a stated link requirement | 10 |
| 3 | Apply line coding, block coding, sampling and PCM, and digital modulation, relating bandwidth, bit rate and error rate | 25 |
| 4 | Apply multiplexing, switching, error detection and correction, and ARQ protocols, and compute their efficiency | 25 |
| 5 | Compare medium-access families and wireless, cellular, satellite and fibre access technologies for a scenario | 15 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA
| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| 1 | PLO1, PLO2 | C4 | K1, K2, K3 | P1 | – | Lecture, NumPy FFT demonstrations, numerical problems | Class test, mid-term |
| 2 | PLO2 | C4 | K3, K4 | P1 | – | Comparison cases | Mid-term |
| 3 | PLO1 | C3 | K3, K4 | P1 | – | Worked problems, constellation and line-code simulations | Mid-term, SEE |
| 4 | PLO2 | C3 | K2, K4 | P1, P3 | – | Worked problems (CRC, Hamming, ARQ efficiency) | SEE, class test |
| 5 | PLO2, PLO12 | C5 | K4, K8 | P1, P2 | – | Case discussion, short reading on 5G or LEO systems | SEE, assignment |

### e. Course Content

**Section A (mid-term, 30 marks; weeks 1–6)**
1. *Fundamentals:* components of a data communication system, transmission modes, topologies, layered models and where this course sits; standards bodies (IEEE, IETF, ITU, 3GPP) in one class.
2. *Signals, channels and limits:* analog and digital signals, periodic signals, time and frequency domain, Fourier series and transform recalled from MATH-2407, spectrum and bandwidth, composite signals; attenuation and decibels, distortion, noise, SNR; Nyquist bit rate, Shannon capacity; bandwidth, throughput, latency, bandwidth-delay product, jitter.
3. *Media and digital transmission:* twisted pair (Cat 5e/6/6A), coaxial cable, optical fibre (modes, attenuation windows); radio, microwave and infrared, path loss, multipath and antennas in outline; line coding (NRZ, Manchester, AMI, MLT-3), block coding (4B/5B, 8B/10B, 64B/66B), scrambling; sampling theorem, PCM, quantisation noise, delta modulation; parallel, serial, synchronous and asynchronous transmission.

**Section B (SEE, 50 marks; weeks 7–15)**
Group A (20 marks)
4. *Modulation:* ASK, FSK, PSK, QPSK, QAM and constellation diagrams; bit rate, baud rate and bandwidth; BER versus SNR; adaptive modulation; OFDM concept; AM, FM, PM in brief.
5. *Bandwidth utilisation and switching:* FDM, WDM and DWDM, synchronous and statistical TDM; spread spectrum (FHSS, DSSS) and CDMA idea; circuit switching, datagram and virtual-circuit packet switching.

Group B (30 marks)
6. *Error control and data-link control:* parity and two-dimensional parity, Hamming code, CRC by polynomial division, Internet checksum; forward error correction idea (Reed–Solomon, LDPC named); framing, flow and error control; Stop-and-Wait, Go-Back-N and Selective Repeat ARQ with efficiency; HDLC and PPP.
7. *Medium access families:* random access (ALOHA, CSMA, CSMA/CD, CSMA/CA) at concept level; controlled access (polling, token passing); channelisation (FDMA, TDMA, CDMA, OFDMA). Throughput analysis continues in CSE-3633.
8. *Wireless, cellular, satellite and fibre systems:* Wi-Fi physical layers (OFDM, MIMO, channel widths, 802.11n/ac/ax); cellular concepts (cells, frequency reuse, handover); 4G LTE and 5G NR overview (OFDMA, massive MIMO, mmWave, slicing idea); GEO, MEO and LEO satellites and LEO constellations; fibre access (FTTH, GPON) and backbone; SONET/SDH in one paragraph.

| Week | Topics | CLO |
|---|---|---|
| 1 | Data communication system, modes, topologies, models; standards bodies | 1 |
| 2 | Signals, time and frequency domain, Fourier view, spectrum, bandwidth (NumPy FFT demo) | 1 |
| 3 | Impairments, dB, SNR; Nyquist and Shannon; throughput, latency, BDP | 1 |
| 4 | Guided media: twisted pair, coax, fibre | 2 |
| 5 | Wireless propagation, antennas; line coding (simulation demo) | 2, 3 |
| 6 | Block coding, scrambling; sampling, PCM, quantisation, delta modulation | 3 |
| 7 | ASK, FSK, PSK, QPSK; bit rate and baud rate | 3 |
| 8 | QAM, constellations, BER vs SNR (noisy-constellation demo); OFDM concept; AM/FM/PM in brief | 3 |
| 9 | FDM, WDM, TDM (synchronous and statistical) | 4 |
| 10 | Spread spectrum, CDMA idea; circuit, datagram and virtual-circuit switching | 4 |
| 11 | Parity, Hamming, CRC, checksum; FEC idea | 4 |
| 12 | Framing, flow and error control, ARQ protocols and efficiency; HDLC, PPP | 4 |
| 13 | Random, controlled and channelised access; OFDMA | 5 |
| 14 | Wi-Fi physical layers; cellular concepts; 4G LTE and 5G NR | 5 |
| 15 | Satellite (GEO to LEO), fibre access and backbone; review | 5 |

Every passing student must be able to compute Shannon capacity for a channel, encode a bit string with two line codes, compute a CRC, and give the efficiency of Stop-and-Wait and Go-Back-N for a link. Stretch work: build a BPSK/QPSK link with noise in GNU Radio Companion and measure BER.

### f. Marks Distribution
| Bloom level | Attendance (10) | Class test / assignment (10) | Mid-term (30) | SEE (50) | Total |
|---|---|---|---|---|---|
| Remember / Understand | – | 2 | 6 | 9 | 17 |
| Apply | – | 4 | 14 | 20 | 38 |
| Analyse | – | 2 | 7 | 12 | 21 |
| Evaluate | – | 2 | 3 | 9 | 14 |
| Affective (responding) | 10 | – | – | – | 10 |
| **Total** | **10** | **10** | **30** | **50** | **100** |

Higher-order (apply and above) marks: 73 of 90 written marks (81%); recall 17 of 90 (19%).

### g. Tools, environment and AI-use level
Python 3 with NumPy, SciPy and Matplotlib in Jupyter for demonstrations (students have this from CSE-4746 in semester 4); GNU Radio Companion optional. All free; no lab is attached to this course.

| Component | AI-use level |
|---|---|
| Quizzes, class tests, mid-term, SEE | 0 |
| Assignments (numerical problems, short technology review) | 1 |

### h. Learning Materials
**Text books**
1. Behrouz A. Forouzan, *Data Communications and Networking*, 5th ed., McGraw-Hill, 2012.
2. William Stallings, *Data and Computer Communications*, 10th ed., Pearson, 2014.

**Reference books**
1. Cory Beard, William Stallings, *Wireless Communication Networks and Systems*, Pearson, 2016.
2. Andrew S. Tanenbaum, Nick Feamster, David J. Wetherall, *Computer Networks*, 6th ed., Pearson, 2021 (physical and data-link chapters).

**Documentation**
- NumPy and SciPy signal-processing documentation; GNU Radio tutorials (wiki.gnuradio.org).

## CSE-3529 — Systems Analysis and Design

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 5 | 0613 | 3 | 3 | Core, Engineering | None (CSE-3532 recommended) | None |

### What changes

- **Kept:** systems concepts, information gathering, feasibility and cost–benefit analysis, DFD and data dictionary, decision tables, input/output design, hardware/software selection, implementation and maintenance. These remain part of an analyst's toolkit and of most client engagements.
- **Reduced:** DFD to context and level-0 diagrams; structured English, decision trees and form-driven methodology to one lecture; testing (now in CSE-3641/3642). Most teams now model with UML, user stories and prototypes.
- **Added:** user stories with acceptance criteria and use cases; UML class, sequence, activity and state diagrams; UX research and prototyping in Figma with usability and accessibility checks; architecture basics with C4 diagrams; API-first design with an OpenAPI contract; build-vs-buy including SaaS and open source; design reviews. These are what an outsourcing client or a product team expects before code is written.
- **Added:** a case-based team design dossier, which teams may carry into the two-semester team product (CSE-3642 in semester 6, CSE-3644 in semester 7).

### a. Course Rationale

Software projects fail more often from building the wrong thing, or building it in a shape that cannot grow, than from bad code. Students arriving in semester 5 can build a full-stack application. This course teaches them to find out what should be built, to write it down so a client and a team agree, to judge whether it is worth building or buying, and to design the user experience, data and architecture before implementation. It is taught through cases, and its team dossier feeds directly into the semester-6 product.

### b. Objectives

1. Teach requirement elicitation and specification in forms used in industry.
2. Develop process, data and object modelling skill with DFD, ERD and UML.
3. Build the ability to judge feasibility, cost–benefit and build-vs-buy.
4. Introduce user-centred design, prototyping and basic software architecture, including API-first design.
5. Give practice in producing and reviewing a design as a team.

### c. Course Learning Outcomes (CLOs)

| # | CLO Description | Weightage (%) |
|---|---|---|
| CLO1 | Elicit and specify requirements for a case as user stories with acceptance criteria, use cases and measurable non-functional requirements | 25 |
| CLO2 | Construct process, data and object models (DFD, activity diagram, ERD, UML class, sequence and state diagrams) consistent with the requirements | 25 |
| CLO3 | Evaluate the feasibility, costs and benefits, and build/buy/SaaS options of a proposed system | 15 |
| CLO4 | Design a tested UI prototype and an architecture (C4 diagrams, API contract) that meet stated quality requirements | 25 |
| CLO5 | Produce and review a team design dossier with traceability from requirements to design | 10 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA

| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| CLO1 | PLO2 | C4 | K5 | P1, P6 | A2 | Case study, interview role-play | Dossier milestone, mid-term |
| CLO2 | PLO3 | C6 | K5 | P1, P3 | – | Worked modelling, peer diagram review | Mid-term, SEE |
| CLO3 | PLO11 | C5 | K7 | P2 | A4 | Case discussion, spreadsheet exercise | Mid-term, SEE |
| CLO4 | PLO3 | C6 | K5, K6 | P2, P7 | A3 | Design studio, usability test with users | Dossier, SEE |
| CLO5 | PLO10 | A3, C5 | – | P6 | A2 | Team work, structured design review | Dossier review |

### e. Course Content

#### Section A (mid-term, 30 marks)

1. **Systems and development approaches:** information systems and their environment, stakeholders, the analyst's role, SDLC, plan-driven and adaptive approaches, product vs project thinking.
2. **Requirements elicitation and specification:** interviews, observation, questionnaires, workshops, document analysis; functional and non-functional requirements (quality attributes with measures); user stories, INVEST, acceptance criteria (Given–When–Then), story mapping; use cases; a light SRS.
3. **Feasibility, cost–benefit and build vs buy:** technical, operational, economic, schedule and legal feasibility; cost and benefit categories, payback, NPV, ROI, total cost of ownership; build, buy, SaaS or open source; vendor and software selection criteria.

#### Section B Group A (SEE, 20 marks)

4. **Process and data modelling:** context and level-0 DFDs, data dictionary, decision tables; activity diagrams; ERD and its link to the relational schema.
5. **Object modelling with UML:** use-case diagrams, domain and class diagrams, sequence diagrams, state machine diagrams; keeping models consistent.

#### Section B Group B (SEE, 30 marks)

6. **User experience and prototyping:** user-centred design, personas, user journeys; wireframes, low- and high-fidelity prototypes in Figma; input and output (form and report) design; Nielsen's heuristics; WCAG accessibility basics; usability testing with five users.
7. **Architecture basics and API-first design:** layered and client–server architecture, three-tier web systems; C4 context, container and component diagrams; deployment view; API-first design with an OpenAPI contract and mock server; architecture decision records; security controls, backup and recovery.
8. **Design review and transition:** design review checklist, requirements traceability; conversion strategies (direct, parallel, phased, pilot), documentation and user training, types of maintenance.

| Week | Topics | CLO |
|---|---|---|
| 1 | Segment 1: systems, stakeholders, the analyst; team cases assigned (local business, NGO, campus service or client brief) | CLO1 |
| 2 | Segment 1: SDLC, plan-driven vs adaptive, product thinking | CLO1 |
| 3 | Segment 2: elicitation techniques; interview role-play | CLO1 |
| 4 | Segment 2: user stories, acceptance criteria, story maps, use cases, NFRs. **Dossier 1:** requirements | CLO1, CLO5 |
| 5 | Segment 3: feasibility types, cost and benefit, payback, NPV, ROI | CLO3 |
| 6 | Segment 3: TCO, build vs buy vs SaaS, selection criteria; mid-term revision | CLO3 |
| 7 | Segment 4: DFDs, data dictionary, decision tables | CLO2 |
| 8 | Segment 4: activity diagrams, ERD | CLO2 |
| 9 | Segment 5: use-case and class diagrams | CLO2 |
| 10 | Segment 5: sequence and state diagrams. **Dossier 2:** models | CLO2, CLO5 |
| 11 | Segment 6: user research, personas, journeys, wireframes, form and report design | CLO4 |
| 12 | Segment 6: Figma prototype, heuristics, accessibility, usability test | CLO4 |
| 13 | Segment 7: layered and client–server architecture, C4 diagrams, deployment view | CLO4 |
| 14 | Segment 7: API-first design, OpenAPI contract, ADRs, security controls. **Dossier 3:** prototype and architecture | CLO4, CLO5 |
| 15 | Segment 8: design review between teams, traceability, transition and maintenance | CLO5 |

The **team design dossier** (teams of 3–4) contains: problem statement, stakeholder map, backlog of user stories with acceptance criteria, feasibility and cost–benefit summary, models, tested Figma prototype, C4 diagrams, OpenAPI contract draft and review notes. Each member signs the sections they wrote.

### f. Marks Distribution

| Component | Marks |
|---|---|
| Attendance | 10 |
| Class tests/assignments: design dossier milestones 1–3 (7) and one class test (3) | 10 |
| Mid-term examination (Section A) | 30 |
| Semester-end examination (Section B: Group A 20, Group B 30) | 50 |
| **Total** | **100** |

Higher-order share: at least 65 of the 90 marks are application and above (write stories for a case, draw and correct models, compute and compare options, critique a design); recall at most 15.

### g. Tools, environment and AI-use level

Figma (free education plan) or Penpot; draw.io or PlantUML for UML; Structurizr Lite or draw.io for C4; Swagger Editor for OpenAPI; a spreadsheet for cost–benefit. All free.

| Component | AI-use level |
|---|---|
| Design dossier | 2 (AI may draft or critique; every artefact is checked against the case and disclosed) |
| Class test, mid-term, SEE | 0 |

### h. Learning Materials

**Text books**
1. Kenneth E. Kendall and Julie E. Kendall, *Systems Analysis and Design*, 10th ed., Pearson, 2019.
2. Karl Wiegers and Joy Beatty, *Software Requirements*, 3rd ed., Microsoft Press, 2013.

**Reference books**
1. Martin Fowler, *UML Distilled*, 3rd ed., Addison-Wesley, 2003.
2. Jeff Patton, *User Story Mapping*, O'Reilly, 2014.
3. Steve Krug, *Don't Make Me Think, Revisited*, 3rd ed., New Riders, 2014.

**Online**
The C4 model (c4model.com); OpenAPI Specification 3.1; W3C WCAG 2.2 quick reference; Nielsen Norman Group articles on usability heuristics; Figma Learn.

## CSE-3635 — Artificial Intelligence

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 5 | 0613 | 3 | 3 | Core, Engineering | CSE-2421 (Computer Algorithms) | CSE-3636 (Artificial Intelligence Lab) |

### What changes

- **Moved from semester 6 to semester 5**, so the two-semester team product (CSE-3642 in semester 6, CSE-3644 in semester 7) can include an AI feature and the AI optional courses build on it. Students now arrive with Python and NumPy from CSE-4746 (semester 4) and probability from STAT-2311 (semester 3).
- **Kept, compressed:** intelligent agents, uninformed/informed/local search, adversarial search and constraint satisfaction (from 5 weeks to 4); propositional and first-order logic with forward/backward chaining and resolution (from 2 weeks to 1); probability, Bayes' theorem and Bayesian networks.
- **Removed:** expert-system shells, certainty factors, Dempster–Shafer theory, means-end analysis and problem reduction (legacy; little used in industry). Fuzzy logic moves to the optional CSE-4871. Classical syntactic/semantic NLP is replaced by the modern treatment below.
- **Added:** machine learning foundations (regression, classification, trees and ensembles, evaluation, overfitting), neural networks and deep learning basics, sequence models and transformers at concept level, and large language models (how they work, prompting, retrieval-augmented generation, tool use and agents, evaluation, limits). This is the only AI course every student takes, so it must give every graduate a working understanding of the systems employers now build.
- **Added:** responsible AI (bias, privacy, hallucination, cost, disclosure), assessed rather than only discussed.

### a. Course Rationale

Software teams in Bangladesh and abroad now expect a junior engineer to train and evaluate a basic model, to call a language-model API sensibly, and to know when an AI technique is the wrong tool. This course gives every CSE student that foundation in one semester. It keeps the classical core of AI — agents, search, constraint satisfaction, logic and probabilistic reasoning — because these ideas still underlie planning, scheduling, verification and the agent loops built around language models, and then spends the larger part of the semester on machine learning, neural networks and large language models at the depth a working engineer needs. Mathematics is used where it explains behaviour (gradients, probability, loss) but proofs are not the aim.

### b. Objectives

1. Give students the agent view of AI and the classical search and reasoning methods, with enough practice to formulate and trace them.
2. Build a sound understanding of how machine learning models are trained, evaluated and made to generalise.
3. Explain how neural networks, transformers and large language models work, and how LLM-based applications (prompting, retrieval, tools, agents) are designed and evaluated.
4. Develop the habit of judging AI systems for correctness, fairness, privacy and cost before deploying them.

### c. Course Learning Outcomes (CLOs)

| # | CLO Description | Weightage (%) |
|---|---|---|
| CLO1 | Formulate a problem as a search, adversarial-search or constraint-satisfaction task and apply, trace and compare suitable algorithms (BFS, UCS, A*, local search, minimax with alpha–beta, backtracking with filtering). | 25 |
| CLO2 | Represent knowledge in propositional and first-order logic and compute inferences under uncertainty using Bayes' rule and simple Bayesian networks. | 15 |
| CLO3 | Select, apply and evaluate supervised and unsupervised learning methods, and diagnose overfitting, data leakage and unsuitable metrics from given results. | 25 |
| CLO4 | Explain the working of neural networks, transformers and large language models, and design an LLM-based solution (prompt, retrieval, tools, evaluation plan) for a stated need. | 25 |
| CLO5 | Analyse an AI system for bias, privacy, hallucination, cost and misuse risks, and propose mitigations. | 10 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA

| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| CLO1 | PLO2 | C3 | K3, K4 | P1 | – | Lecture, worked tracing on board, problem sheets | Class test, mid-term |
| CLO2 | PLO1 | C3 | K2, K3 | – | – | Lecture, worked examples | Mid-term, SEE Group A |
| CLO3 | PLO4 | C4 | K4, K5 | P1, P2 | – | Lecture, live Colab demonstrations, case discussion of flawed experiments | Assignment, SEE Group A |
| CLO4 | PLO3 | C5 | K5, K6 | P1, P3 | – | Lecture, live demonstrations of prompting and RAG, design exercises | Assignment, SEE Group B |
| CLO5 | PLO8 | C4 | K7 | P6 | – | Case studies (Bangla-language bias, data privacy, hallucinated citations) | SEE Group B |

### e. Course Content

**Section A (Mid-term, 30 marks)**

1. Intelligent agents: agents and environments, rationality, PEAS, environment types, agent architectures; where search, logic, learning and LLMs fit.
2. Search: problem formulation; BFS, DFS, UCS, iterative deepening; greedy and A* search, admissible and consistent heuristics; local search (hill climbing, simulated annealing, genetic algorithm in brief); adversarial search (minimax, alpha–beta pruning, evaluation functions, Monte Carlo tree search idea).
3. Constraint satisfaction (variables, domains, backtracking, forward checking, arc consistency; timetabling as example) and knowledge representation and logic (propositional logic, inference, first-order logic, forward and backward chaining, resolution in outline).

**Section B (SEE, 50 marks)** — Group A (20 marks)

4. Reasoning under uncertainty: probability review, Bayes' rule, independence, naive Bayes classifier, Bayesian networks (structure, exact inference on small networks, the idea of approximate inference).
5. Machine learning foundations: supervised and unsupervised learning; linear and logistic regression with gradient descent; decision trees, random forests and gradient boosting; k-nearest neighbours; k-means clustering and PCA in outline; train/validation/test split, cross-validation, bias–variance, overfitting and regularisation; metrics (accuracy, precision, recall, F1, ROC-AUC, RMSE), class imbalance, data leakage.

Group B (30 marks)

6. Neural networks and deep learning basics: perceptron, multilayer perceptron, activation functions, loss functions, backpropagation idea and computational graphs, optimisers (SGD, Adam), regularisation (dropout, early stopping); convolutional networks idea; embeddings.
7. Sequence models, transformers and large language models: recurrent networks in brief; attention and the transformer; tokenisation; pre-training, instruction tuning and preference tuning in outline; prompting (zero-/few-shot, structured output); retrieval-augmented generation (chunking, embeddings, vector search); tool use and agents (the plan–act–observe loop); evaluating LLM applications (test sets, LLM-as-judge and its limits); limits — hallucination, context length, cost and latency.
8. Responsible AI: bias and fairness, privacy and data protection, copyright and disclosure, security risks (prompt injection), environmental and financial cost, human oversight.

| Week | Topics | CLO |
|---|---|---|
| 1 | Segment 1: AI today, agents, environments, rationality, PEAS | CLO1 |
| 2 | Problem formulation; uninformed search (BFS, DFS, UCS, IDS) | CLO1 |
| 3 | Heuristic search: greedy, A*, heuristic design; local search | CLO1 |
| 4 | Adversarial search: minimax, alpha–beta, MCTS idea | CLO1 |
| 5 | Constraint satisfaction: backtracking, forward checking, arc consistency | CLO1 |
| 6 | Propositional and first-order logic, chaining, resolution outline | CLO2 |
| 7 | Probability, Bayes' rule, naive Bayes, Bayesian networks | CLO2 |
| 8 | ML workflow; linear and logistic regression; gradient descent | CLO3 |
| 9 | Trees, random forests, gradient boosting, kNN; k-means and PCA outline | CLO3 |
| 10 | Evaluation: splits, cross-validation, metrics, overfitting, leakage | CLO3 |
| 11 | Perceptron, MLP, loss, backpropagation, optimisers, regularisation | CLO4 |
| 12 | CNN idea; embeddings; RNN in brief; attention and the transformer | CLO4 |
| 13 | LLMs: tokens, pre-training and tuning, prompting, structured output | CLO4 |
| 14 | RAG, tool use and agents; evaluating LLM applications; limits | CLO4 |
| 15 | Responsible AI case studies; review | CLO5 |

### f. Marks Distribution

| Component | Marks | AI level |
|---|---|---|
| Attendance | 10 | – |
| Class tests (2) and one written assignment | 10 | Tests 0; assignment 1 |
| Mid-term (Section A) | 30 | 0 |
| Semester-end examination (Section B: Group A 20, Group B 30) | 50 | 0 |
| **Total** | **100** | |

Bloom distribution of the 90 written marks: remember 8, understand 18, apply 40, analyse/evaluate 24. Higher-order (apply and above): 64 of 90 marks (71%); recall 9%. Typical higher-order items: trace A* on a given graph, pick a metric for a stated business cost, find the leakage in a described experiment, design a RAG pipeline and its test set for a university helpdesk.

### g. Tools, environment and AI-use level

- Teacher demonstrations in Google Colab (free tier) with Python, NumPy, scikit-learn and PyTorch; no GPU needed in class.
- LLM demonstrations use a hosted API with a free tier or a small open model run locally through Ollama on a lab PC. No student needs a payment card.
- AI-use level: class tests, mid-term and SEE — level 0. Written assignment — level 1 (AI may explain, may not write the answer; students state how they used it).

### h. Learning Materials

**Text book**
1. Stuart Russell and Peter Norvig, *Artificial Intelligence: A Modern Approach*, 4th ed., Pearson, 2020.

**Reference books and free texts**
1. Gareth James, Daniela Witten, Trevor Hastie, Robert Tibshirani and Jonathan Taylor, *An Introduction to Statistical Learning with Applications in Python*, Springer, 2023 (free at statlearning.com).
2. Aurélien Géron, *Hands-On Machine Learning with Scikit-Learn, Keras and TensorFlow*, 3rd ed., O'Reilly, 2022.
3. Simon J. D. Prince, *Understanding Deep Learning*, MIT Press, 2023 (free at udlbook.github.io).
4. Daniel Jurafsky and James H. Martin, *Speech and Language Processing*, 3rd ed. draft (free online) — chapters on transformers and large language models.
5. Chip Huyen, *AI Engineering: Building Applications with Foundation Models*, O'Reilly, 2025.
6. scikit-learn User Guide (scikit-learn.org); PyTorch tutorials (pytorch.org/tutorials).

## CSE-3636 — Artificial Intelligence Lab

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 5 | 0613 | 1 | 2 | Core, Engineering | CSE-2422 (Computer Algorithms Lab) — correction: the current syllabus writes the code CSE-2421 with the lab's title | CSE-3635 (Artificial Intelligence) |

### What changes

- **Moved from semester 6 to semester 5** with the theory course.
- **Kept:** Colab/Jupyter environment, uninformed and A* search, one local-search or game exercise, a machine-learning project with metrics, report and presentation.
- **Reduced:** the two-week Python introduction becomes a one-week refresh — students already learned Python and NumPy in CSE-4746. The hill-climbing and genetic-algorithm sequence on 8-queens (2 weeks) becomes one game/CSP exercise. The research-paper review and literature-review CLO become a short reading task; the lab is not a research methods course.
- **Added:** scikit-learn pipelines with honest evaluation, a small neural network in PyTorch, and LLM application building: API calls, prompting, structured output, a minimal retrieval-augmented question-answering app, a simple tool-using agent, and evaluation on a test set. These are the skills behind the AI feature students add to the semester-6 team product (CSE-3644).
- **Added:** a supervised practical test without AI and an individual viva, as the department now requires in every lab.

### a. Course Rationale

This lab turns the ideas of CSE-3635 into working code. Every student implements a classic search algorithm, trains and evaluates a model properly, builds a small neural network, and then builds and measures a small application on top of a large language model — the kind of task most junior AI work now involves. The emphasis is on evaluation: a model or an LLM app is not finished until it has been measured on data it has not seen, and its failures have been examined. AI tools are the subject of the lab (level 3), but the practical test and viva check that each student understands and can reproduce the core steps without them.

### b. Objectives

1. Make students fluent with the Python data and ML tool chain on free cloud notebooks.
2. Give practice in implementing search, building scikit-learn pipelines and training a small PyTorch model.
3. Teach students to build, test and evaluate an LLM-based application with retrieval and tools.
4. Develop the ability to deliver, document and defend a small AI project.

### c. Course Learning Outcomes (CLOs)

| # | CLO Description | Weightage (%) |
|---|---|---|
| CLO1 | Implement search and game/constraint algorithms in Python and compare their behaviour on given problems. | 15 |
| CLO2 | Build, tune and evaluate machine-learning pipelines in scikit-learn and a small neural network in PyTorch, reporting suitable metrics and avoiding data leakage. | 30 |
| CLO3 | Construct an LLM-based application using prompting, structured output, retrieval and tool calls, and evaluate it on a written test set. | 30 |
| CLO4 | Design, document and defend an AI mini-project, including a responsible-use statement and a short reading summary. | 25 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA

| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| CLO1 | PLO2 | C3, P3 | K3, K4 | P1 | – | Demonstration, guided lab sheet | Weekly lab work, practical test |
| CLO2 | PLO5 | C4, P4 | K5, K6 | P1, P2 | A3 | Guided notebooks, pair debugging | Weekly lab work, practical test |
| CLO3 | PLO5 | C5, P4 | K6 | P1, P3 | A3 | Live build-along, then independent extension | Weekly lab work, project |
| CLO4 | PLO10 | C6, A3 | K6, K7 | P2, P6 | A1, A5 | Proposal review, milestone check-ins | Project report, demo, individual viva |

### e. Course Content

| Week | Lab work | Deliverable or check | CLO |
|---|---|---|---|
| 1 | Colab and Jupyter set-up, course Git repository; one-session refresh of NumPy, Pandas and Matplotlib on a small dataset | Notebook pushed to Git: cleaned table and two plots | CLO2 |
| 2 | Uninformed search and UCS on a road graph (e.g. Chattogram locations) | BFS/UCS code with path cost and nodes expanded | CLO1 |
| 3 | A* with two heuristics; compare nodes expanded. Then one of: tic-tac-toe/Connect-4 with minimax and alpha–beta, or a lab-timetable CSP with backtracking and forward checking | Comparison table; game or CSP solver. Reading task set: one recent article or paper on an AI application, one-page summary | CLO1 |
| 4 | Exploratory analysis and preprocessing; scikit-learn `Pipeline` and `ColumnTransformer` on a tabular dataset | Pipeline notebook with train/test split | CLO2 |
| 5 | Model comparison: logistic regression, decision tree, random forest, gradient boosting; cross-validation, confusion matrix, precision/recall, a deliberate leakage example | Results table with chosen model and reason | CLO2 |
| 6 | Small neural network in PyTorch (MLP on Fashion-MNIST or Bangla handwritten digits) on Colab CPU/free GPU: training loop, loss curves, overfitting check | Trained model, curves, test accuracy. Reading summary due | CLO2 |
| 7 | Calling an LLM API or a local model through Ollama: messages, temperature, few-shot prompting, structured JSON output validated with Pydantic | Script that extracts fields from 20 sample texts into validated JSON | CLO3 |
| 8 | **Supervised practical test** (level 0): implement or complete a search task and build/evaluate a scikit-learn pipeline on a new dataset | Graded on lab PCs | CLO1, CLO2 |
| 9 | Minimal retrieval-augmented QA: chunking, embeddings with a small open model, vector search (FAISS or Chroma), answers with cited sources, over a department document set (Bangla and English) | Working RAG notebook | CLO3 |
| 10 | Tool-using agent: two or three tools (calculator, document search, a timetable lookup), plan–act–observe loop with a step limit and logged traces | Agent script and three logged runs | CLO3 |
| 11 | Evaluating the LLM app: 25-question test set, correctness and groundedness checks, failure analysis, a prompt-injection test. Project proposal due | Evaluation report; one-page proposal | CLO3, CLO4 |
| 12 | Project milestone 1: data or documents ready, baseline working | Milestone check by teacher | CLO4 |
| 13 | Project milestone 2: improvement and evaluation against the baseline | Evaluation table in repository | CLO4 |
| 14 | Project report (with AI-use log and responsible-use statement) and demonstration | Report and demo | CLO4 |
| 15 | **Individual viva** on the student's own project and lab work | Viva | CLO4 |

Mini-project scope (individual or pairs, each member viva-ed separately): a classifier or regressor on a local dataset, an LLM app with RAG or tools, or a small agent. Stretch work for strong students: compare two retrieval strategies, or add a fine-tuned small model.

### f. Marks Distribution

| Component | Marks | AI level |
|---|---|---|
| Attendance | 10 | – |
| Weekly lab work recorded in Git (weeks 1–7, 9–11) | 15 | 3 |
| Reading task (one-page summary) | 5 | 1 |
| Supervised practical test (week 8) | 20 | 0 |
| Project: proposal 5, implementation and evaluation 15, report and demo 10 | 30 | 3, with AI-use log |
| Individual viva (week 15) | 20 | 0 |
| **Total** | **100** | |

Continuous evaluation = 40 (lab work 15, reading 5, practical test 20); final project = 50 (project 30, viva 20). A student who cannot explain their submitted project receives no project marks. Higher-order share: about 75% of marks (pipeline design, evaluation, project and viva) assess apply level and above.

### g. Tools, environment and AI-use level

- Google Colab or Kaggle notebooks (free tier); Python 3, NumPy, Pandas, Matplotlib, scikit-learn, PyTorch, sentence-transformers, FAISS or Chroma, Pydantic. Ordinary lab PCs; no local GPU required.
- LLM access: a hosted API with a free tier, or a small open model (e.g. a 1–4 billion-parameter instruction model) run locally through Ollama. No student needs a payment card; the department keeps one shared fallback key for sections whose free quota runs out.
- GitHub for all submissions.
- AI-use levels: weekly work and project — level 3 (AI is the material; AI coding assistants allowed with a usage log); reading task — level 1; practical test and viva — level 0.

### h. Learning Materials

1. Aurélien Géron, *Hands-On Machine Learning with Scikit-Learn, Keras and TensorFlow*, 3rd ed., O'Reilly, 2022.
2. Stuart Russell and Peter Norvig, *Artificial Intelligence: A Modern Approach*, 4th ed., Pearson, 2020; code at github.com/aimacode.
3. Chip Huyen, *AI Engineering: Building Applications with Foundation Models*, O'Reilly, 2025.
4. scikit-learn User Guide; PyTorch "Learn the Basics" tutorials; Hugging Face sentence-transformers documentation; Ollama documentation.

## EEE-2421 — Electrical Drives and Instrumentation

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 5 (moved from 4) | 0714 | 2 | 2 (30 class hours) | Core | EEE-1221 (Electronics) | EEE-2422 (Electrical Drives and Instrumentation Lab) |

### What changes
- **Moved** from S4 to S5 so it runs beside CSE-3523/3524; sensors, ADC and motor control use the same boards.
- **Kept:** both halves of the title. Instrumentation (measurement, errors, transducers, instrumentation amplifiers) and drives (DC, stepper, brushless motors, closed-loop control).
- **Shortened to an overview (about one week):** transformers, induction-motor equivalent circuits and tests, volts-per-hertz, flux-vector and direct-torque control, soft starters, switched-reluctance and thyristor drives. A CSE graduate needs to recognise these, not design them.
- **Added:** signal conditioning (op-amp amplifiers, filters), ADC/DAC and data acquisition, calibration, 4–20 mA loops, PLC/SCADA overview, H-bridge/PWM/MOSFET driver circuits, servo and BLDC basics, encoders and PID position/speed control, applications in robotics, automation and IoT. These are the skills employers in automation and embedded work ask for.
- **Removed:** recorders and spectrum analysers as detailed topics; they are mentioned only as instruments.

### a. Course Rationale
Computers read the physical world through sensors and change it through actuators. This course teaches how a physical quantity becomes a clean, calibrated number, and how a digital controller drives a motor and holds a speed or position. It links Electronics (S2) to the microcontroller course (S5) and to robotics, automation and IoT work.

### b. Objectives
1. Explain how sensors and transducers work and choose one for a given measurement.
2. Design simple signal-conditioning and data-acquisition chains and quantify measurement error.
3. Explain how DC, stepper, servo and BLDC motors are driven and controlled.
4. Apply feedback and PID control to speed and position with an encoder.
5. Recognise industrial signals, PLC/SCADA structure and the role of AC machines at overview level.

### c. Course Learning Outcomes (CLOs)
| # | CLO Description | Weightage (%) |
|---|---|---|
| 1 | Select sensors and compute accuracy, resolution and error for a measurement chain | 25 |
| 2 | Design signal conditioning, filtering and ADC data acquisition for a given sensor | 25 |
| 3 | Analyse motor driver circuits (H-bridge, PWM, MOSFET) and select a motor type for a task | 30 |
| 4 | Evaluate a closed-loop speed or position controller with PID and encoder feedback | 20 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA
| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| 1 | PLO1, PLO2 | C3, C4 | K3 | – | – | Lecture, worked numerical problems | Class test, mid-term |
| 2 | PLO2, PLO5 | C4, C5 | K3, K6 | P1 | – | Lecture, simulation (LTspice) | Mid-term, assignment |
| 3 | PLO1, PLO3 | C4 | K3, K4 | P1 | – | Lecture, circuit analysis, datasheet use | SEE Group A |
| 4 | PLO3, PLO5 | C5 | K5, K6 | P1, P3 | – | Simulation of PID response, case study | SEE Group B |

### e. Course Content
**Section A (Mid-term, 30 marks)**
1. Measurement concepts: accuracy, precision, resolution, error types, calibration, loading and impedance matching (CLO1)
2. Sensors and transducers: temperature (thermistor, RTD, thermocouple), light, strain, pressure, distance, current; Hall effect, accelerometer/IMU (CLO1)
3. Signal conditioning: instrumentation amplifier, active filters, bridges, noise and grounding (CLO2)

**Section B (SEE, 50 marks)** — Group A (20 marks)
4. ADC/DAC and data acquisition: sampling, aliasing, resolution, reference, 4–20 mA and industrial signals, PLC and SCADA overview (CLO2)
5. Motor fundamentals and DC motor drive: torque–speed, back-EMF, H-bridge, PWM, MOSFET switching, flyback diodes, basic power electronics (rectifier, chopper) (CLO3)

Group B (30 marks)
6. Stepper, servo and BLDC motors and their drivers; choosing a motor (CLO3)
7. Closed-loop control: encoders, speed and position feedback, PID and tuning, applications in robotics and IoT (CLO4)
8. Overview of transformers, induction and synchronous machines and drives; safety and applications (CLO3, CLO4)

| Week | Topics | CLO |
|---|---|---|
| 1 | Measurement terms, error types, calibration | 1 |
| 2 | Sensors: temperature, light, distance | 1 |
| 3 | Sensors: strain, pressure, motion, Hall, current | 1 |
| 4 | Op-amp signal conditioning, instrumentation amplifier | 2 |
| 5 | Active filters, noise, grounding | 2 |
| 6 | Revision; mid-term | 1, 2 |
| 7 | ADC/DAC, sampling, aliasing | 2 |
| 8 | 4–20 mA, PLC and SCADA overview | 2 |
| 9 | DC motor model, back-EMF, H-bridge | 3 |
| 10 | PWM, MOSFET switching, flyback protection, power electronics basics | 3 |
| 11 | Stepper, servo motors | 3 |
| 12 | BLDC and ESC drivers; motor selection | 3 |
| 13 | Feedback, encoders, PID | 4 |
| 14 | PID tuning, robotics/IoT examples | 4 |
| 15 | Overview of transformers and AC machines; safety; review | 3, 4 |

### f. Marks Distribution
| Component | Marks |
|---|---|
| Attendance | 10 |
| Class tests / assignments / quizzes | 10 |
| Mid-term (Section A) | 30 |
| Semester-end examination (Section B) | 50 |
| **Total** | **100** |

At least 60% of written marks test application, analysis, evaluation or design (numerical design of a conditioning chain, selecting a motor, tuning a controller from a response plot); at most 20% recall.

### g. Tools, environment and AI-use level
LTspice, Tinkercad Circuits, Python or Octave for PID simulation. No special hardware for lectures; lab boards are in EEE-2422.

| Component | AI-use level |
|---|---|
| Tests, mid-term, SEE | 0 |
| Assignments | 1 |

### h. Learning Materials
- Bolton, W. *Mechatronics: Electronic Control Systems in Mechanical and Electrical Engineering*, 7th ed., Pearson, 2019.
- Kalsi, H. S. *Electronic Instrumentation*, 3rd/4th ed., McGraw-Hill Education India.
- Chapman, S. J. *Electric Machinery Fundamentals*, 5th ed., McGraw-Hill, 2011 (overview chapters).
- Sawhney, A. K. *A Course in Electrical and Electronic Measurement and Instrumentation*, Dhanpat Rai (kept from existing list).
- Documentation: Arduino and STM32 timer/PWM guides; motor-driver datasheets (L298N, TB6612, DRV8833); Texas Instruments application notes on H-bridges and sensor conditioning.

## EEE-2422 — Electrical Drives and Instrumentation Lab

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 5 (moved from 4) | 0714 | 1 | 2 | Core | EEE-1222 (Electronics Lab) | EEE-2421 (Electrical Drives and Instrumentation) |

### What changes
- **Moved** from S4 to S5 so it uses the same boards, and runs in the same semester as CSE-3524.
- **Kept:** Arduino-based sensing and control; sensors; project work; viva.
- **Reduced:** "explanation of Arduino projects" by the teacher (two weeks) and Arduino-only introduction; students now do the work themselves.
- **Added:** sensor characterisation and calibration, a signal-conditioning circuit, ADC data logging, DC motor control with PWM and an H-bridge, stepper and servo positioning, PID with an encoder, a relay/contactor or PLC demonstration, and a measurement-and-control project. These follow EEE-2421.
- **Assessment fixed:** a supervised bench practical test and an individual viva are now explicit.

### a. Course Rationale
Measurement and control are learnt at the bench. Students characterise a sensor, condition its signal, log it with a microcontroller, drive a motor and close a feedback loop. These are the same skills used in robotics, automation and IoT products.

### b. Objectives
1. Characterise and calibrate sensors and report uncertainty.
2. Build a signal-conditioning stage and log data with a microcontroller.
3. Drive DC, stepper and servo motors safely.
4. Implement and tune closed-loop control, and complete a small measurement-and-control project.

### c. Course Learning Outcomes (CLOs)
| # | CLO Description | Weightage (%) |
|---|---|---|
| 1 | Characterise and calibrate a sensor and report error | 25 |
| 2 | Build and test a signal-conditioning and ADC logging chain | 25 |
| 3 | Operate DC, stepper and servo drives with PWM and driver circuits | 25 |
| 4 | Develop, tune and demonstrate a closed-loop or measurement project and explain it in a viva | 25 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA
| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| 1 | PLO4, PLO5 | C3, P3 | K6 | – | – | Guided bench experiment | Weekly lab, report |
| 2 | PLO3, PLO5 | C4, P4 | K5, K6 | P1 | – | Simulation then bench | Weekly lab, practical test |
| 3 | PLO3, PLO5 | C3, P4 | K5, K6 | P1 | – | Bench with driver modules | Weekly lab, practical test |
| 4 | PLO3, PLO9, PLO10 | C6, P5 | K5 | P1, P3 | A1 | Pair project | Project, viva |

### e. Course Content
| Week | Lab work | Deliverable or check | CLO |
|---|---|---|---|
| 1 | Bench safety, instruments, board setup, power and ground rules | Safety sign-off | 1 |
| 2 | Sensor characterisation: thermistor/LM35, LDR; read with multimeter and ADC | Characteristic table and plot | 1 |
| 3 | Calibration: two-point and multi-point fit; error and uncertainty | Calibration report (Python or sheet) | 1 |
| 4 | Signal-conditioning circuit: amplifier and RC filter; LTspice first | Simulation and measured gain | 2 |
| 5 | ADC data logging with a microcontroller; sample rate and noise | Log file and plot | 2 |
| 6 | Relay and transistor/MOSFET switching of loads; flyback protection | Working switch circuit | 3 |
| 7 | DC motor speed with PWM and H-bridge | Speed against duty cycle | 3 |
| 8 | **Supervised practical test 1** (sensor reading and PWM drive; no AI) | Bench task, 15 marks | 1, 2, 3 |
| 9 | Stepper motor positioning; servo control | Positioning accuracy table | 3 |
| 10 | Encoder reading and speed measurement | Counts and speed readout | 4 |
| 11 | Closed-loop PID speed or position control; tuning | Step response plot | 4 |
| 12 | Relay/contactor or PLC (simulator or trainer) demonstration | Ladder or relay logic demo | 3 |
| 13 | Project: design, parts and plan | Block diagram, plan | 4 |
| 14 | Project: build, test and document | Test log, README | 4 |
| 15 | Project demonstration and **individual viva** | Demo and viva | 4 |

Pass requirement: weeks 2–11 completed. Stretch work: BLDC with ESC, current sensing.

### f. Marks Distribution
| Component | Marks |
|---|---|
| Attendance | 10 |
| Weekly lab work (Git repository) | 15 |
| Supervised practical test (week 8) | 15 |
| Quiz / report | 10 |
| Project demonstration and report | 30 |
| Individual viva | 20 |
| **Total** | **100** |

Continuous evaluation 40, final project 50. About 70% of marks are apply and above.

### g. Tools, environment and AI-use level
Arduino Uno/Nano, ESP32 or STM32 boards (shared with CSE-3524), sensors, L298N/TB6612 drivers, small DC, stepper and servo motors, rotary encoders, relay modules, bench supplies, oscilloscopes, LTspice, Tinkercad, PLC simulator (free). One kit per pair; about 15 kits per section.

| Component | AI-use level |
|---|---|
| Weekly lab work | 2 (disclosed, logged) |
| Practical test, viva | 0 |
| Project | 2 |

### h. Learning Materials
- Bolton, W. *Mechatronics*, 7th ed., Pearson, 2019.
- Kalsi, H. S. *Electronic Instrumentation*, McGraw-Hill Education India.
- Doebelin, E. O. *Measurement Systems: Application and Design*, 5th ed., McGraw-Hill, 2003/2004.
- Documentation: Arduino reference; STM32 timer documentation; motor-driver and sensor datasheets.


---

# Semester 6

## CSE-3631 — Operating Systems

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 6 | 0613 | 3 | 3 | Core, Engineering | CSE-3521 (Computer Architecture) | None (taken with CSE-3632) |

### What changes
- **Kept:** the classical core of the current synopsis (processes, CPU scheduling, synchronisation, deadlock, memory management, virtual memory, file systems, protection) and Silberschatz as the main text. These are fundamentals every systems, back-end and cloud role relies on.
- **Reduced:** deadlock from 2 weeks to 1 (Banker's algorithm kept, repeated drill removed); disk-arm scheduling from a full topic to one class, because SSD and NVMe storage now dominate; the catalogue of OS kinds (handheld, clustered, etc.) to one paragraph.
- **Added:** Linux as the running example in every segment (real system calls, `/proc`, the Linux scheduler, ext4); an I/O segment, missing today; storage reliability (journaling, `fsync`, RAID); virtualisation (hypervisors) and containers (namespaces, cgroups, images) with a short look at how cloud platforms use them. Containers and cloud are skills this plan assigns to semester 6 (section 3 of the plan).
- **Assessment:** three broad CLOs become five checkable ones; written questions trace code, compute schedules and page-fault counts, and choose between designs instead of asking for definitions.
- Semester unchanged (6).

### a. Course Rationale
Every program a graduate writes runs on an operating system, and most production software now runs in containers on virtual machines in someone's cloud. Students who understand processes, concurrency, memory and storage can debug a deadlock, explain why a service is slow under memory pressure, size a container correctly and reason about what the cloud provider does underneath. The course teaches these mechanisms with Linux as the concrete system, so that what is learnt in class is what students see in CSE-3632 and later at work.

### b. Objectives
1. Explain how an operating system manages processes, threads, memory, storage and devices, using Linux as the concrete example.
2. Analyse scheduling, synchronisation and memory-management behaviour quantitatively.
3. Find and correct concurrency defects in short programs.
4. Compare virtual machines and containers and explain how cloud platforms build on them.

### c. Course Learning Outcomes (CLOs)
| # | CLO Description | Weightage (%) |
|---|---|---|
| 1 | Explain OS structure and the process abstraction, and trace the effect of `fork`, `exec`, `wait`, pipes and signals on a set of processes | 15 |
| 2 | Calculate and compare scheduling metrics (waiting, turnaround, response time) for given workloads and policies, including multiprocessor and Linux scheduling | 20 |
| 3 | Analyse concurrent code for race conditions and deadlock, and correct it with mutexes, semaphores, condition variables or lock ordering | 25 |
| 4 | Apply address translation, paging, TLB and page-replacement models to compute access times and page-fault counts, and diagnose thrashing | 25 |
| 5 | Evaluate file-system, I/O, protection and virtualisation choices (VM vs container, journaling, RAID) for a stated deployment scenario | 15 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA
| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| 1 | PLO1 | C3 | K3 | – | – | Lecture with live Linux demos (`strace`, `ps`, `/proc`) | Quiz, mid-term |
| 2 | PLO2 | C4 | K2, K3 | P1 | – | Worked problems, Gantt charts, scheduler trace reading | Class test, mid-term |
| 3 | PLO2 | C4 | K3, K4 | P1, P3 | – | Code-reading sessions on buggy concurrent programs | Mid-term, SEE |
| 4 | PLO2 | C4 | K3, K4 | P1, P3 | – | Worked problems, trace exercises | SEE, assignment |
| 5 | PLO3 | C5 | K4, K5 | P1, P2 | – | Case discussion (cloud deployment scenarios) | SEE, assignment |

### e. Course Content

**Section A (mid-term, 30 marks; weeks 1–6)**
1. *OS structure and processes:* role of the OS; kernel and user mode; interrupts and traps; system calls; monolithic, layered, microkernel and modular structures (Linux as a modular monolithic kernel); booting; process concept, PCB, states, context switch; `fork`/`exec`/`wait`/`exit`, zombies and orphans; IPC: pipes, shared memory, message passing, signals.
2. *Threads and CPU scheduling:* threads, user and kernel threads, POSIX threads, thread pools; scheduling criteria; FCFS, SJF/SRTF, priority, round robin, multilevel feedback queue; multiprocessor scheduling and affinity; real-time scheduling (rate-monotonic, EDF) at introduction level; the Linux scheduler (CFS and its successor EEVDF) and `nice`.
3. *Synchronisation:* race conditions, critical-section requirements, Peterson's solution as a model, atomic instructions (test-and-set, compare-and-swap), spinlocks, mutexes, semaphores, condition variables, monitors; bounded buffer, readers–writers, dining philosophers; common concurrency bugs (atomicity and order violations).

**Section B (SEE, 50 marks; weeks 7–15)**
Group A (20 marks)
4. *Deadlock:* necessary conditions, resource-allocation graphs, prevention, avoidance (Banker's algorithm), detection and recovery; lock ordering as used in real code.
5. *Memory management:* address binding, logical and physical addresses, MMU, contiguous allocation and fragmentation, paging, hierarchical and inverted page tables, TLB and effective access time, segmentation in brief; how a process's address space is laid out in Linux.

Group B (30 marks)
6. *Virtual memory:* demand paging, page faults, copy-on-write, page replacement (FIFO, OPT, LRU, clock), frame allocation, thrashing and working set, memory-mapped files; Linux overcommit and the OOM killer.
7. *Storage, file systems and I/O:* I/O hardware, polling, interrupts and DMA, device drivers, blocking, non-blocking and asynchronous I/O (`epoll`, the idea of `io_uring`); HDD versus SSD/NVMe, disk scheduling in one class, RAID levels; file-system interface, directories, mounting; allocation methods, inodes, free-space management, journaling and crash consistency, ext4, page cache and `fsync`.
8. *Protection, security and virtualisation:* protection domains, access matrix, ACLs, Unix permissions, setuid, capabilities, sandboxing; buffer overflow and privilege escalation with ASLR and NX as mitigations (depth in CSE-4743); hypervisors (type 1 and 2, trap-and-emulate, hardware-assisted virtualisation, paravirtualisation); containers (namespaces, cgroups, layered images); how cloud platforms use them: VMs on KVM-based hypervisors, containers on VMs, microVMs for serverless (for example Firecracker), and the scheduling idea behind Kubernetes.

| Week | Topics | CLO |
|---|---|---|
| 1 | OS role, kernel/user mode, interrupts, system calls; `strace` demo; OS structures | 1 |
| 2 | Processes, PCB, context switch, `fork`/`exec`/`wait`; pipes, shared memory, signals | 1 |
| 3 | Threads, pthreads, thread pools; scheduling criteria; FCFS, SJF/SRTF, priority | 2 |
| 4 | Round robin, MLFQ, multiprocessor and real-time scheduling; Linux CFS/EEVDF | 2 |
| 5 | Race conditions, critical section, atomic instructions, locks, semaphores | 3 |
| 6 | Condition variables, monitors, classic problems, concurrency bug patterns | 3 |
| 7 | Deadlock: conditions, graphs, prevention, Banker's algorithm, detection, lock ordering | 3 |
| 8 | Address spaces, contiguous allocation, paging, page tables | 4 |
| 9 | TLB and effective access time, hierarchical page tables, segmentation, Linux address-space layout | 4 |
| 10 | Demand paging, copy-on-write, page replacement algorithms | 4 |
| 11 | Frame allocation, thrashing, working set, memory-mapped files, OOM killer | 4 |
| 12 | I/O hardware, DMA, drivers, async I/O; HDD vs SSD/NVMe, disk scheduling, RAID | 5 |
| 13 | File-system interface and implementation, inodes, journaling, ext4, page cache, `fsync` | 5 |
| 14 | Protection: access matrix, ACLs, permissions, capabilities, sandboxing; memory-safety attacks and mitigations | 5 |
| 15 | Hypervisors and containers; how cloud platforms use VMs, containers and microVMs; review | 5 |

Every passing student must be able to trace a `fork` program, compute a schedule, fix a simple race, compute page faults for a reference string and say when a container is a better choice than a VM. Stretch work: reading selected xv6 or Linux kernel source.

### f. Marks Distribution
| Bloom level | Attendance (10) | Class test / assignment (10) | Mid-term (30) | SEE (50) | Total |
|---|---|---|---|---|---|
| Remember / Understand | – | 2 | 6 | 9 | 17 |
| Apply | – | 4 | 12 | 19 | 35 |
| Analyse | – | 2 | 8 | 12 | 22 |
| Evaluate | – | 2 | 4 | 10 | 16 |
| Affective (responding) | 10 | – | – | – | 10 |
| **Total** | **10** | **10** | **30** | **50** | **100** |

Higher-order (apply and above) marks: 73 of 90 written marks (81%); recall 17 of 90 (19%).

### g. Tools, environment and AI-use level
Ubuntu Linux (lab PCs, a VM, or WSL2), `strace`, `htop`, `/proc`, `perf` for demos; Docker Engine for the container demonstration. All free. Optional: xv6-riscv source for stretch reading.

| Component | AI-use level |
|---|---|
| Quizzes, class tests, mid-term, SEE | 0 |
| Written assignments (scheduling/paging problems, case analysis) | 1 |

### h. Learning Materials
**Text books**
1. Abraham Silberschatz, Peter B. Galvin, Greg Gagne, *Operating System Concepts*, 10th ed., Wiley, 2018.
2. Remzi H. Arpaci-Dusseau, Andrea C. Arpaci-Dusseau, *Operating Systems: Three Easy Pieces*, Arpaci-Dusseau Books (free online at ostep.org).

**Reference books**
1. Andrew S. Tanenbaum, Herbert Bos, *Modern Operating Systems*, 5th ed., Pearson, 2023.
2. Michael Kerrisk, *The Linux Programming Interface*, No Starch Press, 2010.

**Official documentation**
- Linux man-pages project (man7.org); Linux kernel documentation (docs.kernel.org); Docker documentation (docs.docker.com).

## CSE-3632 — Operating Systems Lab

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 6 | 0613 | 1 | 2 | Core, Engineering | CSE-3521 (Computer Architecture) | CSE-3631 (Operating Systems) |

### What changes
- **Kept:** Linux shell and scripting, process monitoring, synchronisation problems (producer–consumer, readers–writers), scheduling and page-replacement simulation, and a mini-project that builds an OS-related component.
- **Reduced:** scheduling, deadlock, memory and disk-scheduling simulations go from about eight weeks to two. They repeat what the theory course already computes by hand; one week each is enough to compare simulated and measured behaviour.
- **Added:** real system-call programming in C (`fork`/`exec`/`wait`, pipes, `dup2`, signals) through a small shell; POSIX threads with race detection tools; file-system exploration on a real ext4 image; three weeks on containers from the inside (namespaces, cgroups v2, building and constraining Docker images). The plan assigns "how containers work" to this lab (section 3), and CSE-3642 builds on it for containerised deployment.
- **Removed:** the empty, duplicated synopsis template that follows this course in the current document (blank rationale, objectives, CLO and content headings). It is an editing error with no content.
- **Assessment fixed:** the current lab uses the theory pattern (class test 10, mid-term 30, SEE 50). It now follows the lab rule: weekly Git work, a supervised practical test and a project with individual viva.

### a. Course Rationale
Students learn an operating system properly when they make it do things: start and kill processes, connect them with pipes, break a program with a race and fix it, watch a process get killed for using too much memory, and build a container by hand before using Docker. This lab is the practical half of CSE-3631. Its outcomes are the skills a back-end, DevOps or embedded-Linux job expects on the first day: comfort at the shell, reading `strace` and `/proc`, writing correct concurrent code, and knowing what a container really is.

### b. Objectives
1. Automate tasks and inspect resource use with the shell, scripts and Linux monitoring tools.
2. Program processes, pipes, signals and threads in C against the POSIX API.
3. Relate simulated and measured behaviour of scheduling, memory and file systems to theory.
4. Build and limit containers with namespaces and cgroups, then with Docker.

### c. Course Learning Outcomes (CLOs)
| # | CLO Description | Weightage (%) |
|---|---|---|
| 1 | Use the Linux shell, Bash scripts and monitoring tools (`ps`, `top`, `/proc`, `strace`, `journalctl`) to automate tasks and diagnose resource use | 20 |
| 2 | Write C programs that use `fork`, `exec`, `wait`, pipes, `dup2` and signals correctly, including error handling | 25 |
| 3 | Implement and debug multithreaded programs with mutexes, condition variables and semaphores, using race-detection tools | 20 |
| 4 | Simulate and measure scheduling, page-replacement and file-system behaviour and explain differences from theory | 15 |
| 5 | Build, constrain and inspect containers with namespaces, cgroups and Docker, and explain own mini-project in a viva | 20 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA
| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| 1 | PLO5 | C3, P3 | K6 | – | A1 | Guided terminal exercises, man pages | Weekly lab, practical test |
| 2 | PLO3, PLO5 | C3, P4 | K4, K6 | P1 | A1 | Incremental mini-shell build | Weekly lab, practical test |
| 3 | PLO2, PLO3 | C4, P4 | K4 | P1, P3 | – | Break-and-fix exercises with ThreadSanitizer | Weekly lab, viva |
| 4 | PLO4 | C4 | K3, K4 | P3 | – | Simulation plus measurement, short lab notes | Lab notes in Git |
| 5 | PLO5, PLO10, PLO12 | C5, P4 | K6 | P1, P2 | A1, A5 | Containers built by hand, then Docker; mini-project | Project, viva |

### e. Course Content
| Week | Lab work | Deliverable or check | CLO |
|---|---|---|---|
| 1 | Shell refresher: file system, permissions, pipes, redirection, `grep`, `find`, `sed`, `awk`; course Git repository set up | Command log and repo link | 1 |
| 2 | Bash scripting: variables, tests, loops, functions, exit codes; a log-summary or backup script | Script with README | 1 |
| 3 | Process and resource monitoring: `ps`, `top`/`htop`, `/proc`, `vmstat`, `lsof`, `strace`; `systemd` services and `journalctl` | Diagnosis note for a supplied misbehaving program | 1 |
| 4 | System calls in C: `fork`, `exec`, `wait`, exit status; mini-shell part 1 (run commands) | Mini-shell v1 | 2 |
| 5 | Pipes, `dup2` redirection, signals (`SIGINT`, `SIGCHLD`); mini-shell part 2 (pipes and `>`/`<`) | Mini-shell v2 with tests | 2 |
| 6 | POSIX threads: create, join, shared counter race; mutex fix; ThreadSanitizer | Race shown and fixed | 3 |
| 7 | Producer–consumer with condition variables or semaphores; readers–writers; a lock-ordering deadlock found with `gdb` | Working programs, deadlock explanation | 3 |
| 8 | **Supervised practical test** (shell script plus a C program with `fork`/pipe or threads; no AI) | Lab-machine test, 20 marks | 1, 2, 3 |
| 9 | Scheduling: simulate FCFS, SJF and RR (C or Python) and compare with measured effect of `nice`/`chrt` on CPU-bound jobs | Table and short note | 4 |
| 10 | Memory: page-replacement simulator (FIFO, LRU, clock); measure page faults with `/usr/bin/time -v`; `mmap` a file | Plot and note | 4 |
| 11 | File systems: create an ext4 image on a loop device, mount it, inspect inodes and links (`stat`, `debugfs`), write with and without `fsync`; mini-project proposal | Exploration note; proposal | 4, 5 |
| 12 | Containers I: namespaces with `unshare` and `nsenter` (PID, mount, UTS, network); `chroot`; build a minimal container by hand | Script that starts an isolated shell | 5 |
| 13 | Containers II: cgroups v2 CPU and memory limits on a process; trigger and observe an OOM kill; then Docker: Dockerfile, multi-stage build, `--cpus`, `--memory`, inspect the container's namespaces and cgroup from the host | Image in repo; measurement note | 5 |
| 14 | Mini-project work and testing | Working code, README, AI-use log | 5 |
| 15 | Mini-project demonstration and **individual viva** | Demo, viva | 2–5 |

**Mini-project (individual or pair; weeks 11–15).** One of: a shell with job control; a resource monitor reading `/proc`; a small container launcher in C or Go using namespaces and cgroups; a thread-pool HTTP server with a load test; a page-cache or scheduler experiment with a written analysis. Each student must explain every part of the code they submit.

Every passing student must complete weeks 1–8 and 12–13. Stretch work: seccomp filters, `io_uring`, reading xv6 source.

### f. Marks Distribution
| Component | Marks |
|---|---|
| Attendance | 10 |
| Weekly lab work (Git repository) | 20 |
| Supervised practical test (week 8) | 20 |
| Mini-project: code, tests, README and demonstration | 35 |
| Individual viva | 15 |
| **Total** | **100** |

Continuous evaluation = 20 + 20 = 40; final project = 35 + 15 = 50. About 80% of marks are apply and above.

### g. Tools, environment and AI-use level
Ubuntu Linux on lab PCs (a VM is acceptable; WSL2 works for most weeks but not all cgroup exercises), GCC, GDB, ThreadSanitizer, `strace`, Docker Engine, Git and GitHub or the department GitLab. All free. Lab PCs need 8 GB RAM and administrator rights inside the VM.

| Component | AI-use level |
|---|---|
| Weekly lab work | 2 (pair programmer with logged use; student must explain every line) |
| Supervised practical test | 0 |
| Mini-project | 2 |
| Viva | 0 |

### h. Learning Materials
**Text books**
1. Remzi H. Arpaci-Dusseau, Andrea C. Arpaci-Dusseau, *Operating Systems: Three Easy Pieces*, Arpaci-Dusseau Books (free online at ostep.org), including its projects.
2. Michael Kerrisk, *The Linux Programming Interface*, No Starch Press, 2010.

**Reference books**
1. Abraham Silberschatz, Peter B. Galvin, Greg Gagne, *Operating System Concepts*, 10th ed., Wiley, 2018.
2. William Shotts, *The Linux Command Line*, 2nd ed., No Starch Press, 2019 (free online edition at linuxcommand.org).

**Official documentation**
- Linux man-pages (man7.org), especially `namespaces(7)` and `cgroups(7)`; Linux kernel cgroup-v2 documentation (docs.kernel.org); Docker documentation (docs.docker.com).

## CSE-3633 — Computer Networks

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 6 | 0612 | 3 | 3 | Core, Engineering | CSE-3525 (Data Communication) | CSE-3634 (Computer Networks Lab) |

### What changes
- **New synopsis:** the current syllabus lists this core course but has no synopsis. This one is built on the department's coordinated 2026 proposal for CSE-3633, keeping its sequence (architecture, link layer and LANs, wireless, IPv4/IPv6, routing, congestion and QoS, transport, application, programmable and cloud networking, AI-assisted management), its five CLOs and their weights, its marks table and its scope boundary with CSE-3525.
- **Reconciled with the rules of this plan:** outcomes are mapped to PLO1–PLO12 with KP/EP/EA instead of BAETE PO1–PO11 with WK/WP; the lifelong-learning outcome is PLO12, not PO11 (which is project management here). The proposal's 14 weeks are spread to 15.
- **Added to the proposal:** TLS basics and e-mail protocols in the application layer, and one week on network management (SNMP, NETCONF/YANG, flow telemetry) and network-security basics. The proposal sent all security to "a Network Security course", which does not exist; the course meant is CSE-4743 Computer Security, which takes the depth (review finding N15). Students still need to know what TLS, a firewall and a VPN do before semester 7.
- **Boundary kept:** physical-layer signals, line coding and error-detection codes stay in CSE-3525 Data Communication; this course starts at framing and medium access.
- **References:** the proposal cites Kurose & Ross 9th edition with two different ISBNs (review N16). This synopsis cites the 8th edition; the department may switch to the 9th once the library holds a verified copy.

### a. Course Rationale
Almost every system a graduate builds talks over a network: web and mobile apps, cloud services, IoT devices and the company LAN. Engineers who understand addressing, routing, TCP behaviour and HTTP can design a subnet plan, explain why a service is slow from a packet trace, and choose between protocols for a requirement. The course teaches the Internet architecture layer by layer with quantitative performance analysis, then shows how the same principles appear in software-defined, data-centre and cloud networks. It runs alongside CSE-3634, where the same topics are configured, captured and measured.

### b. Objectives
1. Explain the architecture, design principles and protocols of the Internet and modern LANs.
2. Apply addressing, forwarding, routing, transport and application-layer principles to engineering problems.
3. Analyse network and protocol performance using throughput, delay, loss and utilisation.
4. Evaluate alternative networking technologies for stated requirements and constraints.
5. Review emerging programmable, cloud and AI-assisted networking critically.

### c. Course Learning Outcomes (CLOs)
| # | CLO Description | Weightage (%) |
|---|---|---|
| 1 | Analyse layered network architectures and explain the operation and interaction of major networking protocols and components | 25 |
| 2 | Analyse network and protocol performance quantitatively using throughput, delay, loss, utilisation, congestion and QoS measures | 25 |
| 3 | Apply addressing, forwarding, routing, transport, application and wireless principles to solve structured networking problems (subnet plans, forwarding tables, route computation) | 25 |
| 4 | Compare and evaluate alternative networking architectures, protocols and technologies for specified technical requirements and constraints | 15 |
| 5 | Critically review emerging programmable, virtualised, cloud and AI-assisted networking technologies and identify what must be learnt next | 10 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA
| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| 1 | PLO1 | C4 | K3, K4 | – | – | Lecture, protocol walk-throughs with packet traces | Quiz, mid-term, SEE |
| 2 | PLO2 | C4 | K2, K3, K4 | P1 | – | Quantitative problem solving | Numerical problems, mid-term, SEE |
| 3 | PLO2 | C3 | K3, K4 | P1 | – | Structured design problems (VLSM, routing tables) | Class test, mid-term, SEE |
| 4 | PLO2, PLO3 | C5 | K4, K5 | P1, P2 | – | Technology-selection cases | Case assignment, SEE |
| 5 | PLO12 | C5 | K8 | – | – | Guided reading, short seminar | Review assignment |

### e. Course Content

**Section A (mid-term, 30 marks; weeks 1–6)**
1. *Internet architecture and performance:* design principles of the Internet; TCP/IP and OSI models; encapsulation; packet versus circuit switching; network edge, core and access networks; delay components, loss, throughput, utilisation, bandwidth-delay product; overview of cloud, edge and data-centre networks.
2. *Link layer, LANs and wireless:* framing; multiple access; pure and slotted ALOHA throughput; CSMA, CSMA/CD; Ethernet; switches and MAC learning; loops and spanning tree; VLANs and 802.1Q trunking; wireless link characteristics; CSMA/CA, IEEE 802.11 architecture, hidden and exposed terminals, Wi-Fi evolution; Bluetooth and low-power IoT networks in outline.
3. *IPv4 and IPv6 addressing:* IPv4 addressing, CIDR, subnetting and VLSM; public and private addresses; DHCP; NAT; ICMP; forwarding and longest-prefix match; IPv6 address types and notation, link-local and global unicast, SLAAC, DHCPv6, Neighbor Discovery, IPv6 subnet design, dual stack and transition.

**Section B (SEE, 50 marks; weeks 7–15)**
Group A (20 marks)
4. *Routing:* routing versus forwarding; link-state (Dijkstra) and distance-vector (Bellman-Ford), convergence and count-to-infinity; hierarchical routing and autonomous systems; RIP overview, OSPF and BGP fundamentals; anycast and multicast concepts.
5. *Programmable, virtualised and cloud networks:* SDN, control and data plane separation, controllers, OpenFlow match–action; NFV and virtual switches; overlays (VXLAN); data-centre topologies (leaf–spine); cloud networking: VPC, subnets, route tables, security groups, load balancers.

Group B (30 marks)
6. *Transport and congestion:* transport services, multiplexing and demultiplexing, reliable data transfer, sliding windows, UDP; TCP segment, connection management, RTT estimation, retransmission, flow control; congestion-control principles, AIMD, slow start, CUBIC and the idea of BBR; throughput on high bandwidth-delay paths; queueing, scheduling (FIFO, priority, WFQ), QoS, MPLS and traffic engineering concepts; QUIC compared with TCP and UDP.
7. *Application layer:* client–server and peer-to-peer; sockets; DNS (hierarchy, caching, record types, resolution); HTTP/1.1, HTTP/2 and HTTP/3; proxies and CDNs; e-mail (SMTP, IMAP); MQTT and CoAP for IoT; TLS basics (handshake, certificates, what TLS does and does not protect; depth in CSE-4743).
8. *Management, security basics and emerging networking:* SNMP, NETCONF/YANG and streaming telemetry, flow monitoring; threats at each layer, firewalls, NAT as a side effect, VPN idea; AI-assisted network management (traffic prediction, anomaly detection, digital twins) with its limits; energy use of networks and data centres.

| Week | Topics | CLO |
|---|---|---|
| 1 | Internet architecture, layering, encapsulation, packet vs circuit switching | 1 |
| 2 | Delay, loss, throughput, bandwidth-delay product; access, cloud and data-centre networks in outline; framing and multiple access, ALOHA throughput | 1, 2 |
| 3 | CSMA/CD, Ethernet, switches, MAC learning, spanning tree, VLANs | 1, 3 |
| 4 | Wireless: CSMA/CA, 802.11, hidden/exposed terminals, Wi-Fi evolution, IoT links | 1, 4 |
| 5 | IPv4 addressing, CIDR, subnetting, VLSM, longest-prefix forwarding | 3 |
| 6 | DHCP, NAT, ICMP; IPv6 addressing, SLAAC, ND, transition | 3 |
| 7 | Link-state and distance-vector routing, convergence | 3 |
| 8 | Autonomous systems, OSPF, RIP, BGP; anycast and multicast | 3, 4 |
| 9 | SDN, OpenFlow, NFV, overlays; data-centre and cloud networking (VPC, security groups, load balancers) | 4, 5 |
| 10 | Transport services, reliable data transfer, sliding windows, UDP | 1 |
| 11 | TCP: connection management, RTT estimation, flow control, congestion control, throughput | 2 |
| 12 | Queueing, scheduling, QoS, MPLS; QUIC versus TCP | 2, 4 |
| 13 | DNS, HTTP/1.1–3, proxies, CDNs, e-mail, MQTT/CoAP | 1, 4 |
| 14 | TLS basics; network management (SNMP, NETCONF/YANG, telemetry); firewalls, VPN | 1, 4 |
| 15 | AI-assisted and energy-aware networking; review against a campus-network case | 5 |

The campus or enterprise network case introduced in week 1 is analysed in class throughout and is built and measured in CSE-3634. Every passing student must be able to subnet with VLSM, fill a forwarding table, run Dijkstra and Bellman-Ford by hand, compute TCP throughput and explain a DNS lookup and an HTTPS request end to end.

### f. Marks Distribution
| Bloom level | Attendance (10) | Class test / assignment (10) | Mid-term (30) | SEE (50) | Total |
|---|---|---|---|---|---|
| Remember / Understand | – | 2 | 5 | 5 | 12 |
| Apply | – | 3 | 10 | 15 | 28 |
| Analyse | – | 3 | 10 | 15 | 28 |
| Evaluate | – | 2 | 5 | 15 | 22 |
| Affective (responding) | 10 | – | – | – | 10 |
| **Total** | **10** | **10** | **30** | **50** | **100** |

Higher-order (apply and above) marks: 78 of 90 written marks (87%); recall 12 of 90 (13%). This table is the one in the department proposal.

### g. Tools, environment and AI-use level
Lecture demonstrations use Wireshark, `dig`, `curl`, `traceroute` and Packet Tracer; all free. No extra hardware.

| Component | AI-use level |
|---|---|
| Quizzes, class tests, mid-term, SEE | 0 |
| Technology-review assignment (CLO5) | 1 (sources cited; AI use stated) |

### h. Learning Materials
**Text books**
1. James F. Kurose, Keith W. Ross, *Computer Networking: A Top-Down Approach*, 8th ed., Pearson, 2021.
2. Andrew S. Tanenbaum, Nick Feamster, David J. Wetherall, *Computer Networks*, 6th ed., Pearson, 2021.

**Reference books**
1. Behrouz A. Forouzan, *Data Communications and Networking*, 5th ed., McGraw-Hill, 2012.
2. William Stallings, *Foundations of Modern Networking: SDN, NFV, QoE, IoT, and Cloud*, Pearson, 2016.

**Standards**
- RFC 9293 (TCP), RFC 8200 (IPv6), RFC 9000 (QUIC), RFC 9114 (HTTP/3), RFC 8446 (TLS 1.3).

## CSE-3634 — Computer Networks Lab

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 6 | 0613 | 1.5 | 3 | Core, Engineering | CSE-3525 (Data Communication) | CSE-3633 (Computer Networks) |

### What changes
- **Basis:** the current synopsis and the department's 2026 research-oriented proposal. Kept from both: simulation (Packet Tracer and GNS3), VLSM planning, static and distance-vector/link-state routing, VLANs, cabling, and the proposal's open-ended experiment with a reproducible, paper-style report. Kept from the proposal: OMNeT++/INET as the simulation track of the mini-project, and its aim of conference-quality work from the strongest teams.
- **Reduced:** the proposal gives 8 of 14 weeks to learning OMNeT++ (TicToc I–VI, INET I–II). Here it is one guided week plus the mini-project; the TicToc tutorial becomes self-study for students who choose the simulation track. ALOHA and 802.11 simulation move to that track as project options. Reason: a 1.5-credit core lab must also give every student the configuration, capture and programming skills employers test.
- **Added:** Wireshark analysis of TCP, DNS, HTTP and TLS; socket programming in Python or C; DNS debugging; Nginx as web server and reverse proxy; cloud networking (VPC, subnets, route tables, security groups), which the plan assigns to this lab (section 3). Switching and routing labs follow CCNA topics where natural; no certificate is required.
- **Fixed:** the proposal states 3 credits (approved: 1.5), 14 weeks (now 15) and a 70/30 CIE/SEE split outside the university rule (review N3, N4, N10). Assessment now follows the lab rule with two supervised practical tests and an individual viva. The Lammle CCNA guide (2007) is replaced by current material.

### a. Course Rationale
Network jobs, and most back-end and DevOps jobs, ask the same practical questions: can you plan addresses, configure switches and routers, read a packet capture, find why a name does not resolve, put a service behind a reverse proxy, and lay out a cloud network safely? This lab answers them on simulators, real Linux tools and a cloud console, in step with CSE-3633. It ends with a measured or simulated experiment, so students also learn to design a fair comparison and report it honestly.

### b. Objectives
1. Configure and troubleshoot switched and routed IPv4/IPv6 networks.
2. Capture and interpret real traffic for the main Internet protocols.
3. Write networked programs and serve them through Nginx.
4. Lay out a cloud network for a multi-tier application.
5. Run and report a reproducible network experiment.

### c. Course Learning Outcomes (CLOs)
| # | CLO Description | Weightage (%) |
|---|---|---|
| 1 | Configure and troubleshoot switched and routed networks (VLSM, VLANs, static and OSPF routing, DHCP, NAT, IPv6) in Packet Tracer or GNS3 | 25 |
| 2 | Analyse Wireshark captures to explain TCP, DNS, HTTP and TLS behaviour and locate faults | 20 |
| 3 | Develop TCP/UDP client–server programs and deploy them behind Nginx as web server and reverse proxy | 20 |
| 4 | Design a cloud network layout (VPC, public and private subnets, route tables, security groups) for a three-tier application and justify it | 10 |
| 5 | Plan, run and report a reproducible measurement or simulation experiment in a team, and defend own part in a viva | 25 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA
| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| 1 | PLO1, PLO5 | C3, P4 | K4, K6 | P1 | A1 | Guided simulator labs, troubleshooting tickets | Weekly lab, practical test 1 |
| 2 | PLO2, PLO5 | C4 | K4 | P1, P3 | – | Trace-reading exercises | Weekly lab, practical test 2 |
| 3 | PLO3, PLO5 | C3, P4 | K4, K6 | P1 | A1 | Incremental programming labs | Weekly lab, practical test 2 |
| 4 | PLO3 | C5 | K5, K6 | P1, P2 | A1 | Cloud console or simulated lab, design review | Lab deliverable |
| 5 | PLO4, PLO9, PLO10 | C5, A3 | K4, K8 | P1, P2, P3 | A2, A3 | Mini-project with weekly milestones | Report, demo, viva |

### e. Course Content
| Week | Lab work | Deliverable or check | CLO |
|---|---|---|---|
| 1 | Cabling (straight and crossover) demonstration; Linux tools `ip`, `ping`, `traceroute`, `ss`, `dig`; first Wireshark capture; Git repository | Tool log, first capture annotated | 1, 2 |
| 2 | Packet Tracer: switches, hosts, IPv4 addressing; VLSM plan for the campus case from CSE-3633 | Addressing table and topology file | 1 |
| 3 | VLANs, 802.1Q trunks, inter-VLAN routing (router-on-a-stick), spanning tree observed | Working topology, `show` outputs | 1 |
| 4 | Static and default routes; IPv6 dual stack with SLAAC; DHCP and NAT/PAT | Configurations and reachability tests | 1 |
| 5 | Dynamic routing: RIP then OSPF single area in Packet Tracer or GNS3; compare convergence after a link failure | Routing tables before and after failure | 1 |
| 6 | Wireshark on TCP: handshake, sequence numbers, window, retransmissions; `iperf3` throughput with `tc netem` delay and loss | Annotated trace, throughput plot | 2 |
| 7 | **Supervised practical test 1** (VLSM, VLAN and OSPF configuration plus a broken network to fix; no AI) | Lab test, 12 marks | 1 |
| 8 | DNS: `dig +trace`, caching, record types; run a local resolver (dnsmasq or BIND) and fix seeded faults; HTTP with `curl -v`; HTTPS and TLS 1.3 handshake in Wireshark using a key-log file | Fault report, annotated TLS trace | 2 |
| 9 | Sockets I (Python or C): TCP and UDP client–server, framing messages over a byte stream | Programs with tests | 3 |
| 10 | Sockets II: a minimal HTTP server over sockets; concurrent clients with threads or `asyncio`; load test | Server and load-test result | 3 |
| 11 | Nginx: static site, reverse proxy to the week-10 server, TLS with a local certificate, load balancing across two back ends; mini-project teams and topic | Nginx config in repo; project proposal | 3, 5 |
| 12 | Cloud networking: VPC, public and private subnets, route tables, internet and NAT gateways, security groups for a web–app–database layout (department sandbox account, or simulated with Docker networks and a design diagram); **supervised practical test 2** (trace analysis and a short socket task; no AI) | Network diagram with justification; test, 8 marks | 4, 2, 3 |
| 13 | OMNeT++/INET guided session (simulation track) or measurement set-up with `tc netem`, `iperf3` and Wireshark (measurement track); experiment design and baseline | Experiment plan: question, variables, runs, metrics | 5 |
| 14 | Mini-project experiments; repeated runs; plots; draft report | Scripts, raw data, draft | 5 |
| 15 | Mini-project demonstration and **individual viva** | Report, demo, viva | 5 |

**Mini-project (teams of 3; weeks 11–15).** A reproducible experiment with a clear question, baseline, metrics and repeated runs. Examples: TCP CUBIC versus BBR under delay and loss; HTTP/1.1 versus HTTP/2 versus HTTP/3 page load; DNS caching effect on response time; Wi-Fi contention or ALOHA throughput in INET; OSPF convergence time against topology size. Report in short conference-paper form (problem, method, results, limitations). The strongest teams may extend the work toward a conference submission; this is not required to pass.

Every passing student must complete weeks 2–12. Stretch work: TicToc tutorial (self-study), BGP between two GNS3 autonomous systems, WireGuard VPN.

### f. Marks Distribution
| Component | Marks |
|---|---|
| Attendance | 10 |
| Weekly lab work (Git repository) | 20 |
| Supervised practical test 1 (week 7) | 12 |
| Supervised practical test 2 (week 12) | 8 |
| Mini-project: design, scripts and data, report, demonstration | 35 |
| Individual viva | 15 |
| **Total** | **100** |

Continuous evaluation = 20 + 12 + 8 = 40; final project = 35 + 15 = 50. About 80% of marks are apply and above.

### g. Tools, environment and AI-use level
Cisco Packet Tracer (free with a Cisco Networking Academy account), GNS3, Wireshark, `iperf3`, `tc netem`, Python 3 or GCC, Nginx, Docker, OMNeT++ 6 with INET 4 (free for academic use). Cloud week: a department sandbox account (for example through AWS Academy) so that no student needs a payment card; the simulated option is equivalent for marking. Lab PCs need 8 GB RAM (16 GB for the simulation track).

| Component | AI-use level |
|---|---|
| Weekly lab work | 2 (logged; student explains every configuration and line) |
| Supervised practical tests | 0 |
| Mini-project | 2 |
| Viva | 0 |

### h. Learning Materials
**Text books**
1. James F. Kurose, Keith W. Ross, *Computer Networking: A Top-Down Approach*, 8th ed., Pearson, 2021 (and its Wireshark labs).
2. Wendell Odom, *CCNA 200-301 Official Cert Guide*, Volumes 1 and 2, Cisco Press (current edition).

**Reference books**
1. Chris Sanders, *Practical Packet Analysis*, 3rd ed., No Starch Press, 2017.
2. Brian Hall, *Beej's Guide to Network Programming* (free online at beej.us).

**Official documentation**
- OMNeT++ Simulation Manual and TicToc tutorial (docs.omnetpp.org); INET Framework documentation and showcases (inet.omnetpp.org); Wireshark User's Guide; Nginx documentation (nginx.org); Amazon VPC User Guide; Python `socket` module documentation.

## CSE-3641 — Software Engineering

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 6 | 0613 | 3 | 3 | Core, Engineering | CSE-3529 (Systems Analysis and Design) | CSE-3642 (Software Engineering Lab) |

### What changes

- **Kept:** nature of software, process models, requirements, design principles (coupling, cohesion, modularity, object-oriented design), verification and validation, evolution and maintenance, configuration management, professional responsibility.
- **Reduced:** plan-driven process models to one week (waterfall, V-model, incremental, spiral); requirements engineering to its practice in a backlog, since CSE-3529 now teaches elicitation and modelling; classical cost models (function points, COCOMO II) to one lecture.
- **Removed:** the legacy metrics block (Zipf's law, Halstead, Henry–Kafura, Card–Glass, fan-in/fan-out formulae, detailed COCOMO, PNR curve), JSP and formal specification. They are rarely used in practice and take time needed for the topics below.
- **Added:** Agile delivery (Scrum, Kanban); design patterns and refactoring; software architecture and system design (monolith vs microservices, caching, queues, load balancing, scaling, consistency); test strategy and TDD; code review; Git workflows; CI/CD and DevOps; security by design; AI-assisted software engineering and its risks. These are the topics of daily work and of technical interviews.
- **Linked:** every topic is practised in CSE-3642 on the team product, which is completed with an AI feature in CSE-3644 in semester 7.

### a. Course Rationale

Graduates join teams that ship software continuously: they plan in sprints, review each other's code, rely on automated tests and pipelines, design services that must scale, and increasingly work with AI coding tools. This course gives the principles behind those practices so that students can make and defend engineering decisions, not just follow a checklist. It keeps the lasting foundations of the discipline and replaces formula-heavy legacy material with architecture, system design, quality and delivery practice.

### b. Objectives

1. Explain and apply modern software processes, with plan-driven models as context.
2. Develop the ability to design maintainable code and scalable systems, and to justify trade-offs.
3. Teach testing strategy, code review, version control and continuous delivery as one quality system.
4. Introduce estimation, risk, security by design and the responsible use of AI in software engineering.

### c. Course Learning Outcomes (CLOs)

| # | CLO Description | Weightage (%) |
|---|---|---|
| CLO1 | Apply Scrum or Kanban to plan and track work, and choose a process model suited to a given project context | 15 |
| CLO2 | Apply design principles (SOLID, coupling and cohesion) and design patterns to identify smells in given code and refactor it | 20 |
| CLO3 | Design a system architecture for stated functional, scale and quality requirements, justifying choices such as monolith vs microservices, caching, queues, load balancing and data consistency | 25 |
| CLO4 | Devise a test strategy, review process and CI/CD pipeline for a software product | 20 |
| CLO5 | Evaluate estimates, risks, security threats and the risks of AI-assisted development for a project, and propose controls | 20 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA

| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| CLO1 | PLO11 | C3 | K6 | P6 | A2 | Lecture, sprint simulation | Class test, mid-term |
| CLO2 | PLO3 | C4 | K5 | P1 | – | Code reading, refactoring exercises | Mid-term |
| CLO3 | PLO3 | C6 | K5, K6 | P1, P2, P3 | A3 | Design case studies, whiteboard design | Assignment, SEE |
| CLO4 | PLO5 | C5 | K6 | P2 | A1 | Lecture, pipeline walkthrough | SEE |
| CLO5 | PLO8, PLO11 | C5 | K7 | P2, P4 | A4 | Case discussion, threat-model exercise | SEE |

### e. Course Content

#### Section A (mid-term, 30 marks)

1. **Software and process:** nature of software and its failures; professional responsibility; plan-driven models (waterfall, V-model, incremental, spiral) in brief; Agile values; Scrum roles, events and artefacts; Kanban (WIP limits, flow, cycle time); XP practices.
2. **Requirements in practice:** product backlog, refinement, acceptance criteria, definition of done, non-functional requirements as testable targets, change control.
3. **Design principles and patterns:** modularity, coupling, cohesion, information hiding; SOLID; dependency injection; patterns (Strategy, Observer, Factory, Adapter, Decorator, Repository); code smells, refactoring, clean code.

#### Section B Group A (SEE, 20 marks)

4. **Software architecture:** quality attributes and trade-offs; layered, hexagonal, MVC and event-driven styles; monolith, modular monolith and microservices; API design and versioning; architecture decision records.
5. **System design:** vertical and horizontal scaling, stateless services, load balancing; caching (CDN, application cache, invalidation); message queues and asynchronous processing; replication and partitioning; strong and eventual consistency, idempotency; rate limiting; worked designs (URL shortener, chat service, e-commerce checkout).

#### Section B Group B (SEE, 30 marks)

6. **Testing and quality:** test pyramid; unit, integration and end-to-end tests; test doubles; TDD; coverage and its limits; code review practice; static analysis; maintainability and technical debt; ISO/IEC 25010 quality model.
7. **Version control, CI/CD and DevOps:** trunk-based development and GitHub flow, pull requests, semantic versioning, release notes; continuous integration and delivery; containers and infrastructure as code (overview); observability (logs, metrics, traces); DORA metrics; incident response and blameless post-mortems.
8. **Estimation, risk, security and AI:** story points, velocity, planning poker; one lecture on function points and COCOMO II; risk management; security by design (STRIDE threat modelling, secure SDLC, dependency and supply-chain risk); AI-assisted software engineering: code assistants and agents, their failure modes (wrong or insecure code, licence and data-leak risks), verification, and team policy.

| Week | Topics | CLO |
|---|---|---|
| 1 | Segment 1: software failures, responsibility; plan-driven models | CLO1 |
| 2 | Segment 1: Agile, Scrum, Kanban, XP; sprint simulation | CLO1 |
| 3 | Segment 2: backlog, acceptance criteria, definition of done, NFR targets | CLO1 |
| 4 | Segment 3: modularity, coupling, cohesion, SOLID | CLO2 |
| 5 | Segment 3: design patterns with code | CLO2 |
| 6 | Segment 3: smells and refactoring; mid-term revision | CLO2 |
| 7 | Segment 4: quality attributes, architectural styles | CLO3 |
| 8 | Segment 4: monolith vs microservices, API versioning, ADRs | CLO3 |
| 9 | Segment 5: scaling, load balancing, caching | CLO3 |
| 10 | Segment 5: queues, replication, partitioning, consistency; worked design. **System design assignment** set | CLO3 |
| 11 | Segment 6: test pyramid, test doubles, TDD | CLO4 |
| 12 | Segment 6: code review, static analysis, technical debt, ISO 25010 | CLO4 |
| 13 | Segment 7: Git workflows, CI/CD, containers, observability, DORA, incidents | CLO4 |
| 14 | Segment 8: estimation (story points; one lecture on function points and COCOMO II); risk | CLO5 |
| 15 | Segment 8: threat modelling, secure SDLC; AI-assisted software engineering and its risks | CLO5 |

### f. Marks Distribution

| Component | Marks |
|---|---|
| Attendance | 10 |
| Class test (process and design, 5) and system design assignment (5) | 10 |
| Mid-term examination (Section A) | 30 |
| Semester-end examination (Section B: Group A 20, Group B 30) | 50 |
| **Total** | **100** |

Higher-order share: at least 65 of the 90 marks test application and above (refactor given code, design a system for stated load, write a test strategy, critique a pipeline or an AI-generated change); recall at most 15.

### g. Tools, environment and AI-use level

Classroom demonstrations use GitHub (Projects, Actions), Docker, draw.io or Excalidraw for design diagrams, and an AI coding assistant to show both useful output and typical errors. All free for students.

| Component | AI-use level |
|---|---|
| System design assignment | 2 (AI may be consulted; sources and prompts disclosed; the student defends the design orally if asked) |
| Class test, mid-term, SEE | 0 |

### h. Learning Materials

**Text books**
1. Ian Sommerville, *Software Engineering*, 10th ed., Pearson, 2015.
2. Titus Winters, Tom Manshreck and Hyrum Wright, *Software Engineering at Google*, O'Reilly, 2020 (free online).

**Reference books**
1. Mark Richards and Neal Ford, *Fundamentals of Software Architecture*, O'Reilly, 2020.
2. Martin Kleppmann, *Designing Data-Intensive Applications*, O'Reilly, 2017.
3. Eric Freeman and Elisabeth Robson, *Head First Design Patterns*, 2nd ed., O'Reilly, 2020.
4. Martin Fowler, *Refactoring*, 2nd ed., Addison-Wesley, 2018.
5. Gene Kim, Jez Humble, Patrick Debois, John Willis and Nicole Forsgren, *The DevOps Handbook*, 2nd ed., IT Revolution, 2021.
6. Alex Xu, *System Design Interview – An Insider's Guide*, Vol. 1, independently published, 2020.

**Online**
The Scrum Guide (2020); OWASP Threat Modeling and Secure Coding resources; GitHub Docs (Actions, pull requests).

## CSE-3642 — Software Engineering Lab

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 6 | 0613 | 1 | 2 | Core, Engineering (lab) | CSE-3532 (Tools and Technologies for Internet Programming) | CSE-3641 (Software Engineering) |

### What changes

- **Written in full:** the current synopsis has outcomes but no course content and no materials. This version supplies a complete weekly plan.
- **Kept:** Agile practice, teamwork, GitHub-based collaboration and professional responsibility from the current outcomes.
- **Now part 1 of a two-semester team product:** teams of 3–4 build one product across semesters 6 and 7. This lab takes it from team formation to a deployed Release 1 (an MVP without the AI feature, or with a stub interface for it) and ends with an AI feature proposal. CSE-3644 Software Development 2 Lab, moved to semester 7, continues the same product with the same team and adds the AI feature. Reason: one semester was too short to build a product, set up the engineering practice and add a measured AI feature; splitting the work gives each part enough time.
- **Moved out:** ethics reflection (now in CSE-4805) and cost and economic analysis (now in CSE-3529 and the business courses), so that the lab can concentrate on engineering practice.
- **Added:** architecture and design decision records, repository rules, backlog and sprints on GitHub Projects, branch protection and pull-request reviews, a written test strategy with unit/integration/end-to-end tests, GitHub Actions CI, Docker images and containerised deployment, basic logging and monitoring, release notes. These are the daily practices of any software team and the skills listed under "Agile delivery, code review, automated testing, CI/CD" and "Containers" for this course in the plan.

### a. Course Rationale

A team that cannot plan its work, review its code, test automatically and deploy safely will not deliver, however good its programmers. This lab turns the principles of CSE-3641 into habits by having each team build the first release of a real product. Every practice has a purpose: the backlog decides what is built, the tests and pipeline keep it working, and the release is used by people. By the end, each student has worked in sprints, reviewed and been reviewed, written tests at three levels, kept a pipeline green from commit to a running container, and helped write a proposal for the AI feature the team will build in semester 7.

### b. Objectives

1. Give practice in running an Agile process with visible evidence, from team formation to a release.
2. Build habits of recording design decisions, branching, pull requests and constructive code review.
3. Develop the ability to write and maintain automated tests at several levels.
4. Teach students to build and operate a CI/CD pipeline with containers, quality gates and basic monitoring.
5. Prepare a well-reasoned proposal for an AI feature that the team will build in CSE-3644.

### c. Course Learning Outcomes (CLOs)

| # | CLO Description | Weightage (%) |
|---|---|---|
| CLO1 | Run a Scrum or Kanban process on GitHub Projects (or Jira) with a refined backlog, sprint plans, reviews, retrospectives and release notes | 15 |
| CLO2 | Design and document the product's architecture with decision records, and work through protected branches and reviewed pull requests | 20 |
| CLO3 | Write automated unit, integration and end-to-end tests for the team product according to a written test strategy, and keep them reliable | 25 |
| CLO4 | Build a CI/CD pipeline with GitHub Actions that tests, scans, builds a Docker image and deploys Release 1 as a container, with logging and monitoring in place | 30 |
| CLO5 | Propose an AI feature for the product, stating the user problem, available data, approach, evaluation plan, and cost and safety risks | 10 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA

| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| CLO1 | PLO11 | A4, C3 | K6 | P6 | A2 | Coached sprint ceremonies | Sprint checks, process portfolio, viva |
| CLO2 | PLO3, PLO9 | C5, A3, P4 | K5 | P1 | A2 | Design review, review checklist, paired review | M0 gate, PR history, viva |
| CLO3 | PLO5 | C3, P5 | K6 | P1 | A1 | Demonstration, guided practice | Practical test, final evaluation |
| CLO4 | PLO5 | C5, P5 | K6 | P2 | A1, A4 | Guided pipeline build | Practical test, final evaluation, viva |
| CLO5 | PLO3, PLO6 | C5 | K5, K7 | P1, P4 | A3 | Proposal workshop, teacher feedback on draft | AI feature proposal |

### e. Course Content

**Teams and time.** Teams of 3–4, kept for semester 7 (CSE-3644). Teams choose a full-stack web product (React + Node/TypeScript + PostgreSQL, as in CSE-3532) or a cross-platform mobile app (Flutter or React Native with Expo, backed by a containerised API or by Supabase). The product may come from the team's CSE-3529 design dossier. Scheduled time is 2 hours a week: a 30-minute demonstration and 90 minutes of coached team work. Each student is expected to spend about **4 further hours a week** on the product outside class (about 60 hours in the semester, logged against issues), and each team holds two short stand-ups a week (in person or in a channel). The product is built in three sprints (weeks 3–6, 7–10, 11–14).

| Week | Lab work | Deliverable or check | CLO |
|---|---|---|---|
| 1 | Team formation and working agreement; product choice (web or mobile; from the CSE-3529 dossier or new), users and MVP scope; GitHub Projects board, roles, definition of done; initial backlog with acceptance criteria | Product brief; board with initial backlog | CLO1 |
| 2 | Architecture: C4 context and container diagrams, data model, API contract (OpenAPI); first architecture decision records (stack, hosting, authentication). Repository rules: README, CONTRIBUTING, CODEOWNERS, GitHub flow, branch protection, PR template, review checklist, conventional commits, linter, formatter and pre-commit hooks | **M0: design and repository gate** (ADRs approved, protected main branch, first reviewed PR) | CLO2 |
| 3 | Sprint 1 planning with story points; walking skeleton (one core flow end to end); written test strategy (what is tested at unit, integration and E2E level, coverage target); first GitHub Actions workflow (install, lint, build, test) | Sprint 1 plan; test strategy; green CI | CLO1, CLO3, CLO4 |
| 4 | Unit tests (Vitest/Jest, pytest or Flutter test), test doubles, coverage report in CI | Unit tests on core logic | CLO3 |
| 5 | Dockerfile and Docker Compose for local development with PostgreSQL; integration tests for the API against a test database (service container in CI or Testcontainers) | Integration tests in CI | CLO3, CLO4 |
| 6 | Sprint 1 review and retrospective | **Sprint check 1**: skeleton running in a container | CLO1 |
| 7 | Sprint 2 planning; image build in CI, push to GitHub Container Registry, image tags; containerised deployment to a staging environment on merge (for example Render, Koyeb, Fly.io or Google Cloud Run free tier); secrets and environments. Mobile teams also build an APK artefact in CI | Staging URL updated by the pipeline | CLO4 |
| 8 | **Supervised practical test** (individual, level 0, 90 min): write unit tests for a given module and repair a broken workflow file or Dockerfile | Test script | CLO3, CLO4 |
| 9 | End-to-end tests with Playwright (web) or Flutter integration tests or Maestro (mobile) against staging; handling flaky tests. Where the AI feature is already sketched: a stub interface for it (endpoint or service interface returning fixed responses, behind a feature flag, with a contract test) | E2E tests in CI; stub interface if used | CLO3, CLO2 |
| 10 | Sprint 2 review and retrospective | **Sprint check 2**: MVP core flows on staging, three test levels in CI | CLO1, CLO3 |
| 11 | Sprint 3 planning. Quality gates: static analysis (ESLint or Ruff, SonarCloud free tier), CodeQL, Dependabot, secret scanning; required checks before merge. AI feature proposal set (template in g) | Gate blocks a failing PR | CLO4, CLO5 |
| 12 | Basic observability: structured logs with request IDs, health endpoint, uptime monitor, error tracking (Sentry free tier). AI feature proposal draft reviewed by the teacher | Monitoring screenshot and alert test; proposal draft | CLO4, CLO5 |
| 13 | Release 1: semantic versioning, changelog, release notes, tagged containerised release to production, rollback drill | **Release 1** deployed with notes | CLO1, CLO4 |
| 14 | Sprint 3 review and retrospective; process portfolio (board history, burndown or cumulative-flow chart, PR and review statistics, ADR log, retrospective actions) | **Sprint check 3**; portfolio; **AI feature proposal** submitted | CLO1, CLO2, CLO5 |
| 15 | Final evaluation: Release 1 demonstration from commit to production; **individual viva**; hand-over of the repository, Release 1 and the proposal to semester 7 | Final evaluation and viva | CLO2, CLO3, CLO4 |

**AI feature proposal (3–4 pages, handed to CSE-3644).** User problem and who has it; data the product has or can collect, and its privacy limits; proposed approach (prompting with structured output, retrieval over the product's data, tool use, or a classical ML model) and a non-AI baseline; evaluation plan with 15–20 example cases and their expected outputs; estimated cost per request and per month; safety risks (wrong output, prompt injection, personal data) and first controls. The feature is built in semester 7, not here.

**Minimum for a pass:** each student has merged reviewed PRs, reviewed others' PRs, written tests that run in CI, and contributed to a Release 1 that deploys through the pipeline. Stretch work: contract tests, a load test in the pipeline, preview deployments per PR, infrastructure as code with Terraform.

### f. Marks Distribution

| Component | Marks |
|---|---|
| Attendance | 10 |
| Continuous evaluation: weekly process evidence (board, PRs, reviews, ceremony notes, logged hours) | 10 |
| Continuous evaluation: M0 design and repository gate (week 2) | 5 |
| Continuous evaluation: sprint checks 1–3 | 10 |
| Continuous evaluation: supervised practical test (week 8) | 15 |
| Final: Release 1, test suite and pipeline (three test levels, CI, containerised deployment, quality gates, monitoring) | 20 |
| Final: process portfolio, ADRs and release notes | 5 |
| Final: AI feature proposal | 5 |
| Final: individual viva | 20 |
| **Total** | **100** |

Higher-order share: about 80 of the 90 non-attendance marks. Individual contribution is read from commits, PRs and reviews; a student with no reviewed contribution in a sprint loses that sprint's marks, and a student who cannot explain their own work in the viva receives no marks for the final product components.

### g. Tools, environment and AI-use level

GitHub (free student plan: Projects, Actions, Container Registry, CodeQL), Docker and Docker Compose, Vitest/Jest, pytest or Flutter test, Playwright or Maestro, SonarCloud free tier, Sentry free tier, a free container host. Jira free plan may replace GitHub Projects. Ordinary lab PCs; cloud use stays within free tiers, and no student needs a payment card.

| Component | AI-use level |
|---|---|
| Weekly team work, tests, pipeline, release | 2 (AI-assisted commits marked in the PR description; reviewers check them like any other code) |
| AI feature proposal | 2 (AI use disclosed in the proposal) |
| Supervised practical test, viva | 0 |

### h. Learning Materials

**Text books**
1. Titus Winters, Tom Manshreck and Hyrum Wright, *Software Engineering at Google*, O'Reilly, 2020 (free online).
2. Vladimir Khorikov, *Unit Testing Principles, Practices, and Patterns*, Manning, 2020.

**Reference books**
1. Jez Humble and David Farley, *Continuous Delivery*, Addison-Wesley, 2010.
2. Gene Kim, Jez Humble, Patrick Debois, John Willis and Nicole Forsgren, *The DevOps Handbook*, 2nd ed., IT Revolution, 2021.

**Official documentation**
GitHub Docs (Projects, Actions, branch protection, Packages); Docker documentation; Playwright, Vitest, Jest, pytest and Flutter testing documentation; SonarCloud and Sentry documentation; The Scrum Guide (2020); C4 model documentation (c4model.com).

## CSE-2427 — Theory of Computation

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 6 (moved from 4) | 0613 | 3 | 3 | Core, Engineering | CSE-1223 (Discrete Mathematics) | CSE-2421 (Computer Algorithms); co-requisite in the current syllabus, already completed in semester 4 after the move |

### What changes
- Kept: finite automata and regular expressions, context-free grammars and pushdown automata, Turing machines, decidability and the halting problem, complexity classes.
- Moved to semester 6, directly before Compiler in semester 7. Students arrive with Discrete Mathematics (S3), Algorithms (S4) and a first view of NP-completeness.
- Added: practical regular expressions (grep, Python re), a simulator (JFLAP) for every automaton and grammar exercise, and the link of each model to software: lexers, parsers, protocols, regex engines.
- Added: reductions as a method (proving undecidability and NP-hardness), SAT as the first NP-complete problem, and coping with hard problems pointing back to Algorithms.
- Reduced: pumping-lemma proof detail, formal Turing machine construction by hand, Hilbert's problems history, and long Chomsky-normal-form conversions. Reason: little use compared with time.

### a. Course Rationale
Theory of computation shows what can be computed and at what cost. It supplies the models behind regular expressions, tokenisers, parsers and the limits of program analysis. This course prepares students directly for the Compiler course and gives them the ability to decide whether a problem is solvable at all.

### b. Objectives
1. Design finite automata and regular expressions and use them for practical text matching.
2. Design context-free grammars and pushdown automata.
3. Describe Turing machines and prove that some problems are undecidable.
4. Explain P, NP and NP-completeness and use reductions.

### c. Course Learning Outcomes (CLOs)
| # | CLO Description | Weightage (%) |
|---|---|---|
| CLO1 | Design DFAs, NFAs and regular expressions, convert between them, and use regular expressions in tools | 30 |
| CLO2 | Design context-free grammars and pushdown automata and identify ambiguity | 25 |
| CLO3 | Describe Turing machines and show a problem is undecidable by reduction | 25 |
| CLO4 | Classify problems in P, NP and NP-complete and construct simple reductions | 20 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA
| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| CLO1 | PLO1, PLO5 | C3, C6 | K3 | – | – | Lecture, JFLAP exercises, regex lab | Class test, mid-term |
| CLO2 | PLO1, PLO3 | C3, C6 | K3 | – | – | Lecture, JFLAP exercises | Mid-term, SEE |
| CLO3 | PLO1, PLO2 | C4, C5 | K3 | – | – | Proof clinic, simulator | SEE |
| CLO4 | PLO2, PLO12 | C4, C5 | K3 | – | – | Worked reductions | Assignment, SEE |

### e. Course Content

#### Section A (Mid-term, 30 marks): segments 1–3, weeks 1–6
1. Introduction: alphabets, strings, languages; DFAs and their design; where finite automata appear in software.
2. NFAs, epsilon moves, subset construction; regular expressions and equivalence with automata; practical regex (grep, Python re).
3. Properties of regular languages: closure, minimisation (idea), pumping lemma use; limits of finite automata.

#### Section B (SEE, 50 marks)
**Group A (20 marks)**
4. Context-free grammars: derivations, parse trees, ambiguity, normal forms (outline), uses in programming languages.
5. Pushdown automata: design, equivalence with CFGs (idea), non-context-free languages.

**Group B (30 marks)**
6. Turing machines: definition, variants, Church-Turing thesis, simple TM design in JFLAP.
7. Decidability: decidable and recognisable languages, diagonalisation, the halting problem, reductions for undecidability.
8. Complexity: time classes, P, NP, NP-completeness, SAT, polynomial reductions, what to do with NP-hard problems.

| Week | Topics | CLO |
|---|---|---|
| 1 | Alphabets, languages, DFAs; design by states | CLO1 |
| 2 | More DFA design; product construction; use in lexers and protocols | CLO1 |
| 3 | NFAs, epsilon moves, subset construction | CLO1 |
| 4 | Regular expressions, equivalence with automata, practical regex | CLO1 |
| 5 | Closure properties; pumping lemma for regular languages | CLO1 |
| 6 | Review; JFLAP problem session | CLO1 |
| 7 | Context-free grammars, derivations, parse trees | CLO2 |
| 8 | Ambiguity; grammars for expressions; normal forms in outline | CLO2 |
| 9 | Pushdown automata, equivalence with CFGs, non-CFL idea | CLO2 |
| 10 | Turing machines and variants; Church-Turing thesis | CLO3 |
| 11 | Decidable languages; the halting problem by diagonalisation | CLO3 |
| 12 | Reductions for undecidability; Rice's theorem (statement) | CLO3 |
| 13 | Time complexity, P and NP | CLO4 |
| 14 | NP-completeness, SAT, polynomial reductions (3-SAT, clique, vertex cover) | CLO4 |
| 15 | Coping with hardness; review | CLO4 |

### f. Marks Distribution
| Component | Marks |
|---|---|
| Attendance | 10 |
| Class tests, quizzes, assignments (including two JFLAP exercises and one regex exercise) | 10 |
| Mid-term (Section A) | 30 |
| Semester-end examination | 50 |
| **Total** | **100** |

At least 60% of written marks test design, analysis or proof (build an automaton or grammar, prove a language is not regular, give a reduction); recall at most 20%.

### g. Tools, environment and AI-use level
JFLAP (free, Java), grep and Python re, regex101 (free). Ordinary lab PCs.

AI level 1 (tutor only) for assignments, because the student must submit their own constructions and explain them; level 0 for class tests, mid-term and SEE.

### h. Learning Materials
- Sipser, M., Introduction to the Theory of Computation, 3rd ed., Cengage, 2013.
- Hopcroft, J. E., Motwani, R. and Ullman, J. D., Introduction to Automata Theory, Languages, and Computation, 3rd ed., Pearson, 2006.
- Rodger, S. H. and Finley, T. W., JFLAP: An Interactive Formal Languages and Automata Package, Jones and Bartlett, 2006.
- Kozen, D. C., Automata and Computability, Springer, 1997.
- Online: JFLAP website, Python re documentation.

## CSE-4750 — Technical Writing and Presentation

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 6 (moved from 7 in the current syllabus) | 0288 | 1 | 2 (lab) | Core, Engineering | None | None formally; the final paper or proposal feeds CSE-4800 Project/Thesis (semester 7) |

### What changes

- **Moved** from semester 7 to semester 6. An earlier draft of this revision placed the course in semester 3 beside Software Development 1; the department (1 December 2026) moved it to semester 6 so that it prepares students for research paper writing immediately before CSE-4800 Project/Thesis, while they still have semester 3–6 project work to document. The link to CSE-2340 is removed.
- **Kept:** clarity and style of technical writing, reading and searching the literature, paraphrasing and plagiarism, structure of reports and papers, LaTeX, oral presentation skills.
- **Reduced:** professional documentation (README, design note, API docs, issue and pull-request writing, email) now takes three weeks and is practised on the students' own semester 3–6 projects rather than taught as new material. Writing of theorems and proofs and book reviews are left out; proofs are taught in the mathematics and theory courses.
- **Added:** research writing as the main thread: finding and reading papers in three passes, synthesis matrix and literature review, research questions and gaps, IMRaD paper structure, honest reporting of results, IEEE referencing with Zotero, the IEEE conference template on Overleaf, similarity checking, disclosed use of AI writing tools, peer review and response to reviewers, conference-style talk and poster. Reason: CSE-4800 requires a literature review, a proposal and a paper-style report, and students currently meet these for the first time in the thesis itself.
- **Final deliverable:** a short review paper or a draft thesis/project proposal in IEEE LaTeX format, presented as a conference-style talk; it becomes the starting point of the student's CSE-4800 proposal.
- Microsoft Visio and Origin Pro are replaced by free tools; the C++ textbooks listed in the current syllabus were an error and are replaced.

### a. Course Rationale

In semester 7 every student begins a project or thesis that must start from the literature and end in a paper-style report, and many will later write papers, theses or technical documents at work. These are learned skills: finding the right papers, reading them efficiently, synthesising rather than summarising, structuring a paper, reporting results honestly, citing correctly and presenting to an audience that asks questions. This course teaches them in the semester before the thesis, on topics the students intend to pursue, and keeps a short block on professional documentation applied to the projects they have already built. By the end each student has a draft paper or proposal, a reference library and a rehearsed talk that carry straight into CSE-4800.

### b. Objectives

1. Consolidate clear technical documentation for a stated reader, using the students' own projects.
2. Teach students to find, read, evaluate and synthesise research literature in computing.
3. Teach the structure, style and tools of a research paper (IMRaD, IEEE style, LaTeX, Zotero), with honest reporting of results.
4. Establish honest practice in citation, similarity checking, AI-tool disclosure and peer review.
5. Develop conference-style talks, posters and demo videos, and a brief professional profile.

### c. Course Learning Outcomes (CLOs)

| # | CLO Description | Weightage (%) |
|---|---|---|
| CLO1 | Write technical documentation (README, design note, API documentation, issue and pull-request text, professional email) for one's own project, suited to a stated reader | 15 |
| CLO2 | Locate, read and synthesise research papers on a topic into a synthesis matrix and literature review that identifies gaps and states research questions | 25 |
| CLO3 | Write a review paper or project/thesis proposal in IMRaD structure using the IEEE conference template in LaTeX, with tables and figures, honest reporting and correct IEEE references | 30 |
| CLO4 | Apply citation, paraphrasing, similarity-checking and AI-disclosure rules to one's own writing, and give and respond to peer review | 10 |
| CLO5 | Present technical work as a timed conference-style talk with slides, a poster or a demo video, and answer questions on it | 20 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA

| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| CLO1 | PLO10 | C3, A3 | K6 | – | A2 | Model texts, writing workshop on own projects | Weekly tasks |
| CLO2 | PLO2, PLO12 | C4, C5 | K8 | – | – | Guided search, three-pass reading, synthesis matrix workshop | Weekly tasks, supervised writing task, final paper |
| CLO3 | PLO10, PLO4 | C5, C6 | K8 | – | A2 | Paper anatomy with model papers, LaTeX lab, draft–review–revise cycle | Final paper, supervised writing task |
| CLO4 | PLO8 | A3 | K7 | – | – | Case discussion, similarity reports, peer-review sessions | Supervised writing task, peer reviews, Q&A |
| CLO5 | PLO10 | A3, P4 | – | – | A2 | Rehearsal with feedback, mini-conference | Talk, individual Q&A, poster or video |

### e. Course Content

Each student keeps a **portfolio repository** on GitHub (Markdown and the Overleaf project linked or synced) from week 1. In week 4 each student chooses a topic, ideally the area of their intended CSE-4800 project or thesis; students who already know their CSE-4800 supervisor agree the topic with them. The final deliverable is either a **short review paper** (4 pages, IEEE conference format, at least 12 peer-reviewed sources) or a **draft thesis/project proposal** in the same format (problem, related work, research questions or requirements, method, evaluation plan, timeline). A proposal may be written by a prospective CSE-4800 team of up to three, with each student's sections named; every student gives an individual talk segment and answers questions individually.

| Week | Lab work | Deliverable or check | CLO |
|---|---|---|---|
| 1 | Why engineers and researchers write; reader and purpose; plain English: short sentences, active voice, removing redundancy and ambiguity; review of a README from the student's own semester 3–5 project | Portfolio repository; rewritten README | CLO1 |
| 2 | Documentation of the student's team product from Software Engineering Lab (semester 6; finished with its AI feature in Software Development 2 Lab in semester 7): README, design note (context, options, decision, consequences), API documentation (OpenAPI description, examples, error codes) | Design note and API page for own product | CLO1 |
| 3 | Issues, pull requests and commits; professional email (status update, request, declining scope); brief CV, LinkedIn and GitHub profile README with accurate project evidence | Bug report, PR text, email; one-page CV and profile | CLO1 |
| 4 | Finding papers: Google Scholar, IEEE Xplore, ACM Digital Library, arXiv; search strings and filters; forward and backward citation search; peer-reviewed versus preprint; judging venues; saving to Zotero | Topic statement; search log; Zotero library of 15+ candidate papers | CLO2 |
| 5 | Reading a paper in three passes (Keshav); notes on problem, method, data, results, limitations; IEEE reference style and BibTeX export from Zotero | Three-pass notes on two papers; IEEE reference list | CLO2, CLO4 |
| 6 | Literature review: from summary to synthesis; synthesis matrix (papers × method, data, metrics, results, limitations); finding gaps; writing research questions or project objectives | Synthesis matrix of 8–12 papers; two research questions | CLO2 |
| 7 | Academic integrity: quoting, paraphrasing, self-plagiarism, similarity checking and reading a similarity report; responsible use of AI writing tools: permitted uses, disclosure statements, checking facts and invented references, publisher policies, privacy of unpublished data | Paraphrase exercise; AI-use disclosure statement for the course paper | CLO4 |
| 8 | Structure of a research paper (IMRaD): title, abstract, introduction (problem, gap, contributions), related work, method; how a review paper and a proposal differ from a results paper; analysing two model papers | Paper outline; draft introduction and related work | CLO2, CLO3 |
| 9 | LaTeX on Overleaf with the IEEE conference template (IEEEtran): sections, figures, tables, equations, algorithms, BibTeX citations; common errors | Paper skeleton compiling in IEEEtran with references | CLO3 |
| 10 | Writing results: tables and figures (matplotlib or pgfplots), captions, units; honest reporting: baselines, variance, negative results, no selective reporting; discussion, limitations, threats to validity, conclusion. For review papers: comparison tables of surveyed methods | Results or comparison section with one table and one figure | CLO3 |
| 11 | **Supervised writing task** (level 0, 90 min, no internet): from three given paper extracts and a small result table, write a synthesised related-work paragraph with IEEE citations, a results paragraph describing the table accurately, and a 150-word abstract | Task script | CLO2, CLO3, CLO4 |
| 12 | Peer review: how reviewers read a paper; review form (summary, strengths, weaknesses, questions, recommendation); each student reviews two classmates' full drafts | Full draft with similarity report and AI disclosure; two written reviews | CLO3, CLO4 |
| 13 | Responding to reviewers (response letter, point by point); revising. Presenting: conference talk structure, slides (one idea per slide, readable figures), academic poster, 2–3 minute demo or summary video (OBS Studio), handling questions | Response letter and revised draft; slides; poster or video | CLO4, CLO5 |
| 14 | **Mini-conference, session 1:** conference-style talks (5 minutes) with individual questions (3 minutes), chaired by students; feedback form from teacher and audience | Talks and Q&A | CLO5 |
| 15 | **Mini-conference, session 2**; submission of the final paper or proposal in IEEE LaTeX format | Talks and Q&A; final paper | CLO3, CLO5 |

With lab sections of about 30, each two-hour mini-conference session holds about 15 talks. Every passing student must be able to find and correctly cite peer-reviewed sources on a topic, write a synthesised related-work section and a paper that compiles in the IEEE template, and give a five-minute talk within time. Stretch work for strong students: a full review paper suitable for submission to a student or national conference, with the supervisor's agreement.

**Link to CSE-4800:** the final paper or proposal, the Zotero library and the synthesis matrix are handed to the CSE-4800 supervisor at the start of semester 7 and form the basis of the CSE-4800 literature review and proposal (week 7 of semester 7).

### f. Marks Distribution

| Component | Marks |
|---|---|
| Attendance | 10 |
| Continuous evaluation: weekly tasks in the portfolio repository (documentation set, search log, three-pass notes, synthesis matrix, outline, LaTeX skeleton, results section) | 15 |
| Continuous evaluation: supervised writing task (week 11, level 0) | 15 |
| Continuous evaluation: peer reviews given and response letter | 5 |
| Continuous evaluation: slides and poster or demo video | 5 |
| Final: review paper or proposal in IEEE LaTeX format | 25 |
| Final: conference-style talk | 10 |
| Final: individual questions on the talk and paper | 15 |
| **Total** | **100** |

The individual question session counts as the individual viva: a student who cannot explain the sources, method or claims in their own paper does not get the paper marks. For a team proposal, the paper mark is given per student on the named sections. Higher-order share: about 80 of the 90 non-attendance marks are for synthesising sources, writing, revising and defending work; recall is not examined.

### g. Tools, environment and AI-use level

Google Scholar, IEEE Xplore and ACM Digital Library (through the university library subscription where available), arXiv, Zotero with the browser connector, Overleaf (free plan) with the IEEE conference template, GitHub and Markdown, draw.io or Excalidraw, matplotlib, OBS Studio, Google Slides or LibreOffice Impress, the similarity checker licensed by the university (for example Turnitin or iThenticate). All other tools are free. Lab PCs with a browser are sufficient.

| Component | AI-use level |
|---|---|
| Weekly tasks, paper or proposal, slides and poster | 1 for text: AI may explain concepts and give feedback on the student's own draft; it may not write paragraphs or supply references; every source must be one the student has read; any use is described in the disclosure statement. 2 for LaTeX, plotting and formatting code. |
| Supervised writing task, talk Q&A | 0 |

### h. Learning Materials

**Text books**
1. Justin Zobel, *Writing for Computer Science*, 3rd ed., Springer, 2014.
2. Barbara Gastel and Robert A. Day, *How to Write and Publish a Scientific Paper*, 9th ed., Greenwood, 2022.

**Reference books**
1. Wayne C. Booth, Gregory G. Colomb, Joseph M. Williams, Joseph Bizup and William T. FitzGerald, *The Craft of Research*, 4th ed., University of Chicago Press, 2016.
2. Jared Bhatti, Zachary Sarah Corleissen, Jen Lambourne, David Nunez and Heidi Waterhouse, *Docs for Developers*, Apress, 2021.
3. Garr Reynolds, *Presentation Zen*, 3rd ed., New Riders, 2019.

**Articles and online**
- S. Keshav, "How to read a paper," *ACM SIGCOMM Computer Communication Review*, vol. 37, no. 3, 2007.
- IEEE Editorial Style Manual and IEEE Reference Guide (IEEE Author Center); IEEE conference LaTeX template (IEEEtran) and IEEE Author Center guidance on AI-generated text.
- Overleaf Learn LaTeX documentation; Zotero documentation.
- Google Technical Writing One and Two (developers.google.com/tech-writing, free).
- The university's academic integrity and AI-use policy.


---

# Semester 7

## CSE-4743 — Computer Security

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 7 | 0619 | 2 | 2 | Core, Engineering | CSE-3633 (Computer Networks) | CSE-4744 (Computer Security Lab) |

### What changes
- **Basis:** the department's July 2026 proposal and the current synopsis. Kept from both: security concepts and model, symmetric ciphers and AES, the number theory needed for RSA and Diffie–Hellman, hash functions, MACs, digital signatures, X.509 and Kerberos, IPsec, TLS 1.2 and 1.3, wireless security, firewalls, intrusion detection and cloud security. Stallings remains the main crypto text.
- **Reduced:** classical substitution and transposition ciphers to one class (frequency analysis shows why modern ciphers are built as they are); groups, rings and fields to what AES and RSA need; PGP and S/MIME to a short mention; Tor, blockchain and cryptocurrency to one class as an application of hashes and signatures. Reason: two credits cannot hold both a full cryptography course and the application-security skills the plan assigns here.
- **Added:** threat modelling (STRIDE); authentication and access control as used in web systems (password storage, MFA, passkeys, OAuth 2.0/OpenID Connect, JWT pitfalls); software and web security against the OWASP Top 10 (injection, XSS, CSRF, broken access control, SSRF); secure development (secrets, dependency and static scanning); malware and social engineering; container and cloud security basics; incident response; law and ethics of security testing. The plan assigns OWASP Top 10 and secure coding to CSE-4743/4744 (section 3).
- **Completed:** the proposal has no CLO mapping, weekly plan or marks table, and labels Section A and B as 30% and 50% without the other 20% (review N6). This synopsis supplies them under the university assessment rule.

### a. Course Rationale
Every developer now ships code that faces attackers. Most breaches come from a small set of causes: broken access control, injection, stolen or weak credentials, misused cryptography, exposed secrets and misconfigured cloud resources. This course gives students the principles and the cryptography needed to reason about security, then applies them to the systems they actually build: web applications, APIs, networks, containers and cloud deployments. It is paired with CSE-4744, where every attack studied is reproduced and fixed in an isolated lab.

### b. Objectives
1. Identify threats to a system systematically and choose controls on stated principles.
2. Use modern cryptographic primitives and protocols correctly and recognise misuse.
3. Find and correct common authentication, access-control and web-application weaknesses.
4. Evaluate network, cloud and container defences and respond to incidents lawfully and ethically.

### c. Course Learning Outcomes (CLOs)
| # | CLO Description | Weightage (%) |
|---|---|---|
| 1 | Apply security principles and STRIDE threat modelling to identify threats and controls for a described system | 15 |
| 2 | Select and apply cryptographic primitives and protocols (authenticated encryption, hashing, MAC, signatures, key exchange, PKI, TLS) and identify misuse | 25 |
| 3 | Analyse authentication and access-control designs (password storage, MFA, sessions, OAuth 2.0/OIDC, JWT) for weaknesses and propose fixes | 20 |
| 4 | Analyse code and web-application behaviour for OWASP Top 10 vulnerabilities and specify secure-coding corrections | 25 |
| 5 | Evaluate network, cloud and container security controls and incident-response actions for a scenario, within legal and ethical limits | 15 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA
| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| 1 | PLO2 | C3 | K4, K5 | P1, P2 | – | Lecture, threat-modelling workshop on a sample app | Assignment, mid-term |
| 2 | PLO1 | C3 | K2, K4 | P1 | – | Worked problems (RSA, DH), protocol walk-throughs | Quiz, mid-term, SEE |
| 3 | PLO2 | C4 | K4 | P1, P3 | – | Design critique of login and token flows | SEE |
| 4 | PLO2, PLO3 | C4 | K4, K6 | P1, P3 | – | Code-reading of vulnerable snippets | Class test, SEE |
| 5 | PLO3, PLO6, PLO8 | C5 | K6, K7 | P2, P5 | – | Case studies of real incidents and legal cases | SEE, assignment |

### e. Course Content

**Section A (mid-term, 30 marks; weeks 1–6)**
1. *Principles and threat modelling:* confidentiality, integrity, availability, authenticity, accountability; threats, vulnerabilities, risk; security design principles (least privilege, defence in depth, fail-safe defaults, complete mediation, economy of mechanism); attack surfaces; STRIDE with data-flow diagrams; attack trees; CVE and CVSS.
2. *Cryptography essentials:* classical ciphers and frequency analysis (one class); symmetric model, block ciphers, AES structure, modes (ECB, CBC, CTR, GCM), ChaCha20-Poly1305 and authenticated encryption; modular arithmetic, Euclid's and extended Euclid's algorithm, Fermat and Euler; RSA, Diffie–Hellman, elliptic-curve cryptography in outline; hash functions (SHA-2, SHA-3), HMAC, digital signatures.
3. *Keys, PKI and secure protocols:* key distribution and exchange; X.509 certificates, chain validation, ACME/Let's Encrypt, revocation; TLS 1.2 and 1.3 handshakes; IPsec (ESP, transport and tunnel modes) and VPNs; Kerberos; PGP and S/MIME in brief; blockchain as hash chain plus signatures (one class).

**Section B (SEE, 50 marks; weeks 7–15)**
Group A (20 marks)
4. *Authentication and access control:* password storage (salted slow hashes: bcrypt, Argon2), credential stuffing and brute force, MFA and TOTP, passkeys/WebAuthn; sessions and cookie flags; OAuth 2.0 and OpenID Connect (authorisation code with PKCE); JWT structure and pitfalls (`alg` confusion, weak secrets, missing expiry and audience checks, token storage); DAC, MAC, RBAC, ABAC.
5. *Software and web security:* OWASP Top 10 (current edition): broken access control and IDOR, cryptographic failures, injection (SQL, command), XSS, CSRF, SSRF, insecure design, security misconfiguration, vulnerable components, logging and monitoring failures; memory-safety bugs (buffer overflow, use-after-free) and mitigations.

Group B (30 marks)
6. *Secure development:* input validation and output encoding, parameterised queries, secrets management, software supply chain (dependencies, SBOM), static and dependency scanning in CI, OWASP ASVS as a checklist, security code review.
7. *Network, system, cloud and container security:* packet-filter and stateful firewalls, WAF, segmentation and zero trust; IDS/IPS (signature and anomaly; Snort/Suricata); Wi-Fi security (WPA2/WPA3, de-authentication attacks); malware classes and ransomware; social engineering and phishing; cloud shared-responsibility model, IAM misconfiguration, exposed storage; container image scanning, non-root and least-privilege containers, secrets in Kubernetes.
8. *Incident response, law and ethics:* logging, monitoring and SIEM; incident-response life cycle (NIST SP 800-61); evidence handling; authorisation for security testing, responsible disclosure and bug bounties; Bangladesh's current cyber-security and ICT legislation; data protection; professional codes of ethics.

| Week | Topics | CLO |
|---|---|---|
| 1 | Security goals and principles; threats, risk; STRIDE and attack trees; CVE/CVSS | 1 |
| 2 | Classical ciphers in one class; symmetric model, AES, modes of operation, AEAD | 2 |
| 3 | Number theory for public-key; RSA; Diffie–Hellman; ECC in outline | 2 |
| 4 | Hash functions, HMAC, digital signatures; common crypto misuse | 2 |
| 5 | PKI, X.509, certificate validation, ACME; TLS 1.2 and 1.3 | 2 |
| 6 | IPsec and VPNs; Kerberos; PGP/S/MIME; blockchain in one class | 2 |
| 7 | Password storage, MFA, passkeys, sessions and cookies | 3 |
| 8 | OAuth 2.0, OIDC, JWT pitfalls; access-control models | 3 |
| 9 | OWASP Top 10 I: broken access control, injection, XSS | 4 |
| 10 | OWASP Top 10 II: CSRF, SSRF, misconfiguration, vulnerable components; memory-safety bugs | 4 |
| 11 | Secure development: secrets, supply chain, SAST and dependency scanning in CI, ASVS | 4 |
| 12 | Firewalls, WAF, segmentation, zero trust, IDS/IPS, Wi-Fi security | 5 |
| 13 | Malware, social engineering; cloud and container security | 5 |
| 14 | Logging, SIEM, incident response, evidence | 5 |
| 15 | Law, ethics, responsible disclosure; integrated review case | 1, 5 |

Every passing student must be able to threat-model a small web app, explain why a password must be hashed with a slow salted function, spot SQL injection, XSS and IDOR in code, and describe a TLS handshake. Stretch work: post-quantum cryptography overview, reading a published incident report in depth.

### f. Marks Distribution
| Bloom level | Attendance (10) | Class test / assignment (10) | Mid-term (30) | SEE (50) | Total |
|---|---|---|---|---|---|
| Remember / Understand | – | 2 | 6 | 8 | 16 |
| Apply | – | 4 | 14 | 14 | 32 |
| Analyse | – | 2 | 6 | 16 | 24 |
| Evaluate | – | 2 | 4 | 12 | 18 |
| Affective (responding) | 10 | – | – | – | 10 |
| **Total** | **10** | **10** | **30** | **50** | **100** |

Higher-order (apply and above) marks: 74 of 90 written marks (82%); recall 16 of 90 (18%).

### g. Tools, environment and AI-use level
Class demonstrations use OpenSSL, Wireshark, Burp Suite Community Edition and OWASP Juice Shop in a container; all free. Demonstrations run only against systems the department owns.

| Component | AI-use level |
|---|---|
| Quizzes, class tests, mid-term, SEE | 0 |
| Threat-model and case assignments | 1 |

### h. Learning Materials
**Text books**
1. William Stallings, *Cryptography and Network Security: Principles and Practice*, 8th ed., Pearson, 2020.
2. Ross Anderson, *Security Engineering: A Guide to Building Dependable Distributed Systems*, 3rd ed., Wiley, 2020.

**Reference books**
1. Christof Paar, Jan Pelzl, *Understanding Cryptography*, Springer, 2010.
2. Adam Shostack, *Threat Modeling: Designing for Security*, Wiley, 2014.

**Official documentation and standards**
- OWASP Top 10, OWASP Application Security Verification Standard (ASVS) and OWASP Cheat Sheet Series (owasp.org).
- NIST SP 800-63B (digital identity: authentication) and NIST SP 800-61 (incident handling), current revisions.
- RFC 8446 (TLS 1.3), RFC 6749 (OAuth 2.0), RFC 7519 (JWT), RFC 8725 (JWT best current practices).

## CSE-4744 — Computer Security Lab

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 7 | 0619 | 1 | 2 | Core, Engineering | CSE-3634 (Computer Networks Lab) | CSE-4743 (Computer Security) |

### What changes
- **Kept:** Kali Linux and Nmap scanning, one week of classical cryptanalysis, encryption and hashing to store confidential data, RSA signing and verification, least-privilege database privileges for a web application, and the current rationale's two views (web-application and network security).
- **Removed or reduced:** the current content lists the same week ("Database design and granting appropriate privileges ... least privilege") twice as weeks 7 and 8; it is now one week. Classical cryptanalysis goes from three weeks (substitution, transposition, then more) to one. Implementing standard algorithms from scratch is replaced by using vetted libraries correctly, because hand-written crypto is a defect in practice (a toy RSA remains as stretch work). The Wi-Fi de-authentication attack becomes an instructor demonstration on the department's own access point; students analyse the capture.
- **Added:** exploiting **and fixing** OWASP Top 10 issues in deliberately vulnerable apps, JWT and OAuth weaknesses, TLS certificates, secrets management, static and dependency scanning in a CI pipeline, log analysis, and a short assessment report. The plan assigns OWASP Top 10 and secure coding here (section 3).
- **Assessment fixed:** the current 10/75/15 split with seven CLOs becomes the lab rule (10/40/50) with a supervised practical test and an individual viva; seven CLOs become five.
- **Ethics rule stated** (section g): every offensive exercise is done only inside the isolated lab, only against department-provided targets.

### a. Course Rationale
Students remember a vulnerability once they have exploited it and then closed it in code. This lab reproduces the attacks studied in CSE-4743 against deliberately vulnerable applications in containers, then has students fix them, harden the database and pipeline, and read the logs an attack leaves behind. The skills match junior application-security, DevSecOps and secure-development roles, and every developer's daily duty to not ship the OWASP Top 10.

### b. Objectives
1. Use standard security tools on authorised targets and interpret their output.
2. Use cryptographic libraries and certificates correctly.
3. Exploit and fix common web and authentication vulnerabilities.
4. Harden an application, its database and its build pipeline, and investigate an attack from logs.
5. Report a security assessment clearly and ethically.

### c. Course Learning Outcomes (CLOs)
| # | CLO Description | Weightage (%) |
|---|---|---|
| 1 | Use reconnaissance, scanning and proxy tools (Nmap, Burp Suite) on authorised lab targets and interpret the results | 15 |
| 2 | Apply cryptographic libraries correctly for password storage, encryption, RSA signatures, certificates and TLS configuration | 20 |
| 3 | Exploit and then fix OWASP Top 10 and authentication weaknesses (SQL injection, XSS, IDOR, CSRF, SSRF, JWT and OAuth flaws) | 30 |
| 4 | Harden an application and its pipeline with least-privilege database roles, secrets management, SAST and dependency scanning in CI, and analyse logs to reconstruct an attack | 20 |
| 5 | Conduct an authorised security assessment within legal and ethical limits, report findings with severity and fixes, and defend own work in a viva | 15 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA
| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| 1 | PLO5 | C3, P3 | K6 | – | A1 | Guided tool labs | Weekly lab |
| 2 | PLO1, PLO5 | C3, P4 | K2, K4 | P1 | A1 | Library-based exercises | Weekly lab, practical test |
| 3 | PLO2, PLO3 | C4, P4 | K4, K6 | P1, P3 | A1 | Exploit-then-fix labs | Weekly lab, practical test |
| 4 | PLO3, PLO5 | C5, P4 | K5, K6 | P1, P2 | A1, A5 | Pipeline and hardening labs, log investigation | Weekly lab, project |
| 5 | PLO4, PLO8, PLO10 | C5, A3 | K7, K8 | P2, P5 | A2, A4 | Team assessment with signed scope | Report, viva |

### e. Course Content
| Week | Lab work | Deliverable or check | CLO |
|---|---|---|---|
| 1 | Lab set-up: Kali VM, isolated host-only network, OWASP Juice Shop and DVWA in Docker; lab rules; **signing of the authorisation and conduct agreement**; Git repository | Signed agreement; running targets | 1, 5 |
| 2 | Reconnaissance and scanning with Nmap: host discovery, ports, service and version detection, NSE scripts; reading results | Scan report of the lab subnet | 1 |
| 3 | Classical cryptanalysis (only week): break a substitution cipher by frequency analysis and a transposition cipher in Python | Working scripts | 2 |
| 4 | Hashing and password storage: crack an unsalted MD5 dump with hashcat or John; reimplement storage with Argon2 or bcrypt | Cracking note, fixed code | 2 |
| 5 | RSA key generation, signing and verification; AES-GCM encryption (Python `cryptography` and OpenSSL); build a small CA, issue a server certificate, configure TLS on Nginx, test with `openssl s_client` and testssl.sh | Signed file, TLS test output | 2 |
| 6 | Burp Suite as intercepting proxy; SQL injection in DVWA and Juice Shop; fix with parameterised queries in a small Flask or Express app | Exploit evidence and fix | 3 |
| 7 | XSS (reflected, stored, DOM): exploit; fix with output encoding and a Content Security Policy | Exploit evidence and fix | 3 |
| 8 | **Supervised practical test** (find and fix two vulnerabilities in a small app; one crypto task; no AI) | Lab test, 20 marks | 2, 3 |
| 9 | Broken access control and IDOR, CSRF, SSRF: exploit and fix | Exploit evidence and fixes | 3 |
| 10 | JWT weaknesses (`alg` confusion, weak HMAC secret, missing expiry or audience check) and OAuth misconfiguration (redirect URI, missing `state`/PKCE); fix | Fixed token handling | 3 |
| 11 | Least-privilege database access: PostgreSQL roles with minimal grants and row-level security; repeat the week-6 injection against the hardened account and compare impact | Role script and comparison | 4 |
| 12 | Secrets and pipeline: find leaked secrets with gitleaks; move them to environment or a secret store; GitHub Actions with Semgrep, dependency scanning and Trivy image scan; fix findings | Green pipeline with scan reports | 4 |
| 13 | Network defence and logs: host firewall with `nftables`; Suricata on a supplied capture; reconstruct an attack timeline from web-server and auth logs; instructor demo of Wi-Fi de-authentication on the department access point | Timeline and alert analysis | 4 |
| 14 | Team assessment (pairs): signed scope, threat model, test, fix and retest a provided application | Draft findings | 5 |
| 15 | Assessment report submission and **individual viva** | Report, viva | 5 |

Every passing student must complete weeks 2, 4–7 and 9–12. Stretch work: toy RSA from scratch with its weaknesses, a capture-the-flag set from Juice Shop's higher difficulty levels.

### f. Marks Distribution
| Component | Marks |
|---|---|
| Attendance | 10 |
| Weekly lab work (Git repository, exploit evidence and fixes) | 20 |
| Supervised practical test (week 8) | 20 |
| Security assessment: fixes, retest evidence and written report | 35 |
| Individual viva | 15 |
| **Total** | **100** |

Continuous evaluation = 20 + 20 = 40; final project = 35 + 15 = 50. About 85% of marks are apply and above.

### g. Tools, environment and AI-use level
Kali Linux (VM), Docker, OWASP Juice Shop, DVWA, Nmap, Burp Suite Community Edition, OpenSSL, hashcat or John the Ripper, Python `cryptography`, PostgreSQL, gitleaks, Semgrep, Trivy, Suricata, GitHub Actions. All free. Lab PCs need 16 GB RAM for Kali plus targets, or targets run on one lab server.

**Authorisation and ethics rule.** Offensive tools are used only inside the isolated lab network, only against targets the department provides, and only during the exercise that names them. Scanning or attacking any other system, including the university network, classmates' machines or public sites, without written permission from its owner is forbidden and may be an offence under Bangladeshi law. Each student signs the lab conduct agreement in week 1; a breach means a fail in the course and referral under university discipline rules. Findings in real systems are reported privately to the teacher.

| Component | AI-use level |
|---|---|
| Weekly lab work | 2 (logged; student explains every exploit and fix) |
| Supervised practical test | 0 |
| Security assessment report | 2 (AI use disclosed in the report) |
| Viva | 0 |

### h. Learning Materials
**Text books**
1. Ross Anderson, *Security Engineering*, 3rd ed., Wiley, 2020.
2. Dafydd Stuttard, Marcus Pinto, *The Web Application Hacker's Handbook*, 2nd ed., Wiley, 2011 (methodology; tools have moved on).

**Reference books**
1. William Stallings, *Cryptography and Network Security: Principles and Practice*, 8th ed., Pearson, 2020.

**Official documentation**
- OWASP Top 10, OWASP Web Security Testing Guide, OWASP Cheat Sheet Series, OWASP Juice Shop companion guide (owasp.org).
- PortSwigger Web Security Academy (free); Nmap Reference Guide (nmap.org); PostgreSQL documentation on roles and row security; GitHub Actions documentation.

## CSE-3527 — Compiler

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 7 (moved from 5) | 0613 | 3 | 3 | Core, Engineering | CSE-2427 (Theory of Computation) | CSE-3528 (Compiler Lab) |

### What changes
- Kept: the compiler phases: lexical analysis, parsing (LL and LR), syntax-directed translation, semantic analysis and types, intermediate code, code generation, basic optimisation, runtime environments.
- Moved to semester 7, after Theory of Computation (semester 6) with no gap, and after Computer Architecture and Operating Systems.
- Added: a modern-context unit: the LLVM pipeline and IR, interpreters and virtual machines (bytecode, JIT idea, garbage collection overview), static analysis and linters, and domain-specific languages and parser generators (ANTLR, tree-sitter). Reason: most graduates will use or write such tools, not a full compiler back end.
- Reduced: automaton minimisation and regular-expression-to-NFA proofs (done in Theory of Computation), CLR(1) and LALR table construction by hand (kept as concept with one worked SLR example), operator-precedence parsing, and heavy code-optimisation theory (DAGs, data-flow algorithms kept to one: reaching definitions or liveness).
- The lab (CSE-3528) builds one small language across the semester, so the theory is taught in the order the lab needs it.

### a. Course Rationale
A compiler is a program that reads a program. Studying one connects formal languages, data structures, algorithms and machine architecture, and it explains how errors, types, performance and security checks arise. The same ideas appear in interpreters, query engines, linters and configuration languages.

### b. Objectives
1. Describe the phases of a compiler and the data passed between them.
2. Specify tokens and grammars and build scanners and parsers.
3. Check types and scopes using syntax-directed translation.
4. Generate and optimise intermediate and target code in outline.
5. Relate compiler ideas to interpreters, LLVM and static analysis tools.

### c. Course Learning Outcomes (CLOs)
| # | CLO Description | Weightage (%) |
|---|---|---|
| CLO1 | Specify tokens and design a lexical analyser from regular expressions | 15 |
| CLO2 | Construct LL(1) and recursive-descent parsers and trace LR (SLR) parsing; resolve grammar conflicts | 30 |
| CLO3 | Write syntax-directed definitions for type checking and scope handling | 20 |
| CLO4 | Generate and optimise intermediate code (three-address code) and explain runtime organisation | 20 |
| CLO5 | Explain how LLVM, interpreters, virtual machines and static analysers apply compiler ideas | 15 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA
| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| CLO1 | PLO1, PLO3 | C3, C6 | K3, K4 | – | – | Lecture, worked examples | Class test, mid-term |
| CLO2 | PLO1, PLO3 | C3, C4 | K3, K4 | P1 | – | Worked parsing tables, tracing | Mid-term, SEE |
| CLO3 | PLO1, PLO3 | C3, C6 | K4 | – | – | Worked examples, assignment | Assignment, SEE |
| CLO4 | PLO1, PLO5 | C3, C4 | K4 | – | – | Lecture, tracing code | SEE |
| CLO5 | PLO5, PLO12 | C2, C4 | K4, K6 | – | – | Demos, short readings | Assignment, SEE |

### e. Course Content

#### Section A (Mid-term, 30 marks): segments 1–3, weeks 1–6
1. Overview: compiler phases, front end and back end, interpreters versus compilers, symbol tables.
2. Lexical analysis: tokens, regular expressions, finite-automaton implementation, scanner generators (flex idea), error handling.
3. Syntax analysis 1: context-free grammars revisited, ambiguity, left recursion and left factoring, FIRST and FOLLOW, LL(1) and recursive descent.

#### Section B (SEE, 50 marks)
**Group A (20 marks)**
4. Syntax analysis 2: LR parsing, SLR table construction by hand, conflicts, LALR and parser generators (bison, ANTLR).
5. Syntax-directed translation: attributes, syntax trees, semantic actions.

**Group B (30 marks)**
6. Semantic analysis: scopes, symbol tables, type checking, type inference (basic).
7. Intermediate code, runtime and code generation: three-address code, activation records, calling conventions, basic blocks, simple register allocation idea, peephole and local optimisation, one data-flow analysis.
8. Modern context: LLVM IR and pipeline, interpreters and virtual machines, JIT and garbage collection (overview), static analysis and linters, domain-specific languages.

| Week | Topics | CLO |
|---|---|---|
| 1 | Compiler structure and phases; interpreters; a tiny language shown end to end | CLO1 |
| 2 | Tokens, lexemes, regular expressions; designing a scanner | CLO1 |
| 3 | Scanner implementation, flex idea, error recovery | CLO1 |
| 4 | Grammars, derivations, ambiguity; left recursion and factoring | CLO2 |
| 5 | FIRST and FOLLOW; LL(1) tables | CLO2 |
| 6 | Recursive-descent parsing; error recovery; operator precedence in grammars | CLO2 |
| 7 | Bottom-up parsing, shift-reduce, LR items | CLO2 |
| 8 | SLR table construction; conflicts; LALR idea | CLO2 |
| 9 | Parser generators (bison, ANTLR); syntax-directed definitions | CLO2, CLO3 |
| 10 | Abstract syntax trees; attribute evaluation | CLO3 |
| 11 | Symbol tables, scopes, type checking, simple type inference | CLO3 |
| 12 | Intermediate code: three-address code, control flow translation | CLO4 |
| 13 | Runtime: activation records, calling convention, simple code generation, basic blocks | CLO4 |
| 14 | Optimisation: local, peephole, one data-flow analysis; LLVM IR and pipeline | CLO4, CLO5 |
| 15 | Interpreters and VMs, static analysers and linters, DSLs; review | CLO5 |

### f. Marks Distribution
| Component | Marks |
|---|---|
| Attendance | 10 |
| Class tests, quizzes, assignments | 10 |
| Mid-term (Section A) | 30 |
| Semester-end examination | 50 |
| **Total** | **100** |

At least 60% of written marks test applying and analysing (build FIRST/FOLLOW sets and tables, trace a parse, translate code to three-address form, find the conflict in a grammar); recall at most 20%.

### g. Tools, environment and AI-use level
flex and bison or ANTLR, clang/LLVM (clang -emit-llvm, opt), Compiler Explorer, a Linux lab. Free tools only.

AI level 2 for take-home assignments (pair programmer with disclosure; the student explains every line); level 0 for class tests, mid-term and SEE. Parsing tables and traces must be done by hand in the exam.

### h. Learning Materials
- Aho, A. V., Lam, M. S., Sethi, R. and Ullman, J. D., Compilers: Principles, Techniques, and Tools, 2nd ed., Pearson, 2006.
- Cooper, K. D. and Torczon, L., Engineering a Compiler, 3rd ed., Morgan Kaufmann, 2022.
- Appel, A. W., Modern Compiler Implementation in C, Cambridge University Press, 2004.
- Nystrom, R., Crafting Interpreters, 2021 (free online at craftinginterpreters.com).
- Online: LLVM Language Reference and Kaleidoscope tutorial; ANTLR documentation.

## CSE-3528 — Compiler Lab

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 7 (moved from 5) | 0613 | 1 | 2 | Core, Engineering | CSE-2322 (Data Structures Lab) | CSE-3527 (Compiler) |

### What changes
- Kept: lexical analysis, parsing (recursive descent, predictive tables, shift-reduce), flex/bison, a final integrated project.
- Changed: the lab is now one project built step by step: a small language (variables, integers, booleans, if/while, functions, print) with a hand-written lexer and recursive-descent parser first, then the same grammar in flex/bison or ANTLR, then semantic checks and execution. Students can choose a tree-walking interpreter or code generation to a stack VM or three-address code.
- Added: tests for each stage (token lists, parse trees, error messages, program output), Git commits per stage, and an individual viva on the project.
- Reduced: stand-alone drills that only repeat theory exercises (FIRST/FOLLOW by program, grammar transformation drills); students do them by hand in the theory course.
- The credit hours here are 1 credit and 2 hours per week as in the plan (the current text shows 3).

### a. Course Rationale
Building a small compiler or interpreter is the best way to understand how programming languages work. The language is tiny, so every student can finish it, and the stages are tested so that faults are located early. The lab is also a serious exercise in structuring a medium-sized program.

### b. Objectives
1. Implement a lexer and a parser by hand, then with a generator.
2. Build syntax trees and check types and scopes.
3. Execute or translate the language.
4. Test each stage and explain the design.

### c. Course Learning Outcomes (CLOs)
| # | CLO Description | Weightage (%) |
|---|---|---|
| CLO1 | Implement a lexer and a recursive-descent parser for a given grammar | 25 |
| CLO2 | Reimplement the front end with flex/bison or ANTLR and compare with the hand-written version | 20 |
| CLO3 | Implement semantic checks and an interpreter or code generator over a syntax tree | 30 |
| CLO4 | Write and run tests for each stage and explain design choices in a viva | 25 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA
| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| CLO1 | PLO3, PLO5 | C3, C6 | K4 | P1 | – | Step-by-step lab sheets | Weekly work, practical test |
| CLO2 | PLO5 | C3, C4 | K4 | – | – | Lab sheets | Weekly work |
| CLO3 | PLO3, PLO5 | C6 | K4 | P1, P2 | A1 | Lab sheets, mentoring | Project |
| CLO4 | PLO10, PLO12 | C5 | K4 | – | – | Test-first work, viva practice | Practical test, viva |

### e. Course Content
Language: C or C++ (Python allowed for the ANTLR step if the teacher agrees). Each stage has tests in the repository.

| Week | Lab work | Deliverable or check | CLO |
|---|---|---|---|
| 1 | Language specification; token set; repository and test layout | Spec and tokens document | CLO1 |
| 2 | Hand-written lexer: identifiers, numbers, operators, comments, line numbers | Lexer with token-list tests | CLO1 |
| 3 | Lexer error handling; regular expressions to scanner by flex | Flex scanner matches the hand version on tests | CLO2 |
| 4 | Grammar for expressions; removing left recursion; AST node design | Grammar file and AST classes | CLO1 |
| 5 | Recursive-descent parser for expressions and statements | Parser with tests on valid programs | CLO1 |
| 6 | Parser error messages and recovery | Error-message tests | CLO1, CLO4 |
| 7 | **Supervised practical test** (extend lexer or parser for a new construct; no AI) | Marked in lab | CLO1, CLO4 |
| 8 | Bison or ANTLR grammar for the same language | Generated parser passes the same tests | CLO2 |
| 9 | Comparison: hand-written versus generated (effort, errors, speed) | Short written comparison | CLO2, CLO4 |
| 10 | Symbol table and scopes; type checking | Semantic error tests | CLO3 |
| 11 | Tree-walking interpreter: expressions, variables, control flow | Programs run correctly | CLO3 |
| 12 | Functions and calls; call stack | Recursive programs run | CLO3 |
| 13 | Option A: stack-VM bytecode; option B: three-address code or LLVM IR output | Code generation for a subset | CLO3 |
| 14 | Final tests, documentation, demonstration programs; peer review through pull request | README, test report | CLO4 |
| 15 | Project submission and **individual viva** | Demo plus questions on own code | CLO3, CLO4 |

### f. Marks Distribution
| Component | Marks |
|---|---|
| Attendance | 10 |
| Weekly stages and repository (tests, commits) | 15 |
| Supervised practical test (week 7) | 15 |
| Quizzes / short written comparison | 10 |
| Final project (language, tests, documentation) | 30 |
| Individual viva (week 15) | 20 |
| **Total** | **100** |

About 70% of marks are apply and above.

### g. Tools, environment and AI-use level
gcc or g++, flex, bison, ANTLR (free), Git/GitHub, optional LLVM tools. Ordinary lab PCs with Linux; students work in pairs only for design discussion; code is individual.

AI level 2 (pair programmer with disclosure) for weekly work and the project: usage is logged in the repository, output is tested, and the student defends every line; level 0 for the supervised test and the viva.

### h. Learning Materials
- Nystrom, R., Crafting Interpreters, 2021 (free online).
- Aho, A. V., Lam, M. S., Sethi, R. and Ullman, J. D., Compilers: Principles, Techniques, and Tools, 2nd ed., Pearson, 2006.
- Appel, A. W., Modern Compiler Implementation in C, Cambridge University Press, 2004.
- Levine, J., flex & bison, O'Reilly, 2009.
- Parr, T., The Definitive ANTLR 4 Reference, Pragmatic Bookshelf, 2013.

## CSE-4741 — Computer Graphics

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 7 | 0613 | 3 | 3 | Core, Engineering | MATH-2307 (Mathematics III) | CSE-4742 (Computer Graphics Lab) |

### What changes
- Kept: the graphics pipeline, 2D and 3D transformations, viewing and projection, clipping, hidden-surface removal, shading, and basic modelling.
- Reduced: line and circle scan-conversion drills (DDA, Bresenham, midpoint circle and ellipse), flood-fill variants, fractal curves (C curve, Koch), and the 2D-only line/polygon clipping detail. One lecture on rasterisation explains how triangles and lines become pixels and why it is fast. Reason: legacy; modern systems rasterise triangles on the GPU.
- Added: matrices in homogeneous coordinates as a working tool (uses Mathematics III), the programmable GPU pipeline and shaders (GLSL), lighting and shading models (Phong, Blinn-Phong, Gouraud versus Phong shading), textures and mapping, curves and surfaces (Bezier, splines), and an introduction to real-time rendering (depth buffer, framebuffers, shadows idea, PBR overview) and ray tracing as a comparison.
- Added: applications in games, data visualisation and user interfaces, with short case discussions.
- The lab (CSE-4742) uses modern OpenGL or WebGL; this course gives the mathematics and pipeline behind it.

### a. Course Rationale
Computer graphics turns numbers into images, in games, visualisation, design tools and every user interface. The course explains the pipeline from model to pixel, the matrices that move and project geometry, and the light models that give shape and depth. It uses linear algebra from Mathematics III and gives students a working view of the GPU.

### b. Objectives
1. Explain each stage of the graphics pipeline.
2. Build 2D and 3D transformation and projection matrices.
3. Explain rasterisation, clipping and visibility.
4. Apply lighting, shading and texturing models.
5. Describe how shaders and the GPU implement the pipeline and where it is used.

### c. Course Learning Outcomes (CLOs)
| # | CLO Description | Weightage (%) |
|---|---|---|
| CLO1 | Explain the stages of the graphics pipeline and the data they pass | 15 |
| CLO2 | Construct and compose transformation, viewing and projection matrices in homogeneous coordinates | 30 |
| CLO3 | Explain and apply rasterisation, clipping and hidden-surface removal | 20 |
| CLO4 | Compute illumination with Phong or Blinn-Phong shading and explain texturing | 20 |
| CLO5 | Describe shader programs, curves and real-time rendering practice for games and visualisation | 15 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA
| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| CLO1 | PLO1 | C2 | K3 | – | – | Lecture, pipeline diagrams | Class test, mid-term |
| CLO2 | PLO1, PLO2 | C3, C4 | K3 | – | – | Worked matrix problems | Class test, mid-term, SEE |
| CLO3 | PLO1 | C3, C4 | K3 | – | – | Lecture, worked examples | SEE |
| CLO4 | PLO1, PLO5 | C3, C4 | K4 | – | – | Worked computation, demos | SEE |
| CLO5 | PLO5, PLO12 | C2, C4 | K4 | – | – | Demos, short readings | Assignment, SEE |

### e. Course Content

#### Section A (Mid-term, 30 marks): segments 1–3, weeks 1–6
1. Introduction: applications (games, visualisation, UI), display and colour (RGB, sRGB basics), the graphics pipeline overview, image and framebuffer.
2. Rasterisation: lines and triangles to pixels (one worked line algorithm), edge functions, anti-aliasing.
3. 2D transformations: points and vectors, translation, rotation, scaling, shear, homogeneous coordinates, composition and order.

#### Section B (SEE, 50 marks)
**Group A (20 marks)**
4. 3D transformations and viewing: 3D matrices, model/view/projection, camera (look-at), orthographic and perspective projection, viewport.
5. Clipping and visibility: clipping in clip space (Cohen-Sutherland and Sutherland-Hodgman as examples), back-face culling, depth buffer, painter's algorithm.

**Group B (30 marks)**
6. Lighting and shading: normals, diffuse and specular, Phong and Blinn-Phong, flat, Gouraud and Phong shading.
7. Textures and curves: texture coordinates, mapping, mipmaps and filtering, Bezier curves and splines, surfaces.
8. GPU and real-time rendering: programmable pipeline, vertex and fragment shaders, buffers, shadows idea, PBR overview, ray tracing comparison, game and visualisation case.

| Week | Topics | CLO |
|---|---|---|
| 1 | Applications; display, colour, image; pipeline overview | CLO1 |
| 2 | Rasterising lines and triangles; edge functions | CLO3 |
| 3 | Anti-aliasing; 2D points, vectors, translation, scaling | CLO2 |
| 4 | Rotation, shear, homogeneous coordinates, composition | CLO2 |
| 5 | 2D viewing and window-to-viewport; revision | CLO2 |
| 6 | Revision and mid-term preparation | CLO1, CLO2, CLO3 |
| 7 | 3D transformations; model matrix | CLO2 |
| 8 | Camera and view matrix; orthographic projection | CLO2 |
| 9 | Perspective projection; viewport; clip space | CLO2 |
| 10 | Clipping; back-face culling; depth buffer | CLO3 |
| 11 | Normals, diffuse and specular light; Phong, Blinn-Phong; shading types | CLO4 |
| 12 | Textures: mapping, filtering, mipmaps | CLO4 |
| 13 | Curves and surfaces: Bezier, splines | CLO5 |
| 14 | Programmable pipeline and shaders; real-time rendering practice | CLO5 |
| 15 | Shadows, PBR, ray tracing overview; case studies; review | CLO1, CLO5 |

### f. Marks Distribution
| Component | Marks |
|---|---|
| Attendance | 10 |
| Class tests, quizzes, assignments | 10 |
| Mid-term (Section A) | 30 |
| Semester-end examination | 50 |
| **Total** | **100** |

At least 60% of written marks test applying and analysing (compute a combined matrix, project a point, compute a shading value, trace a pipeline); recall at most 15%.

### g. Tools, environment and AI-use level
Slides and whiteboard; browser-based demos (WebGL, Shadertoy, free); Python with NumPy for checking matrices (free). Lab tools are in CSE-4742.

AI level 2 for take-home assignments with disclosure (for example, checking matrices with code); level 0 for class tests, mid-term and SEE. Computations in exams are by calculator and by hand.

### h. Learning Materials
- Hughes, J. F., van Dam, A., McGuire, M., Sklar, D. F., Foley, J. D., Feiner, S. K. and Akeley, K., Computer Graphics: Principles and Practice, 3rd ed., Addison-Wesley, 2013.
- Marschner, S. and Shirley, P., Fundamentals of Computer Graphics, 5th ed., CRC Press, 2021.
- Akenine-Moller, T., Haines, E. and Hoffman, N., Real-Time Rendering, 4th ed., CRC Press, 2018.
- Hearn, D. and Baker, M. P., Computer Graphics with OpenGL, 4th ed., Pearson, 2011 (kept from the current list).
- Online: Learn OpenGL (learnopengl.com), The Book of Shaders.

## CSE-4742 — Computer Graphics Lab

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 7 | 0613 | 1 | 2 | Core, Engineering | CSE-2422 (Computer Algorithms Lab) | CSE-4741 (Computer Graphics) |

### What changes
- Kept: transformations, 3D cube rotation and projection, clipping, and a final OpenGL project.
- Replaced: DDA, Bresenham, circle and ellipse drills, arcs and sectors, bitmap characters, and legacy fixed-function OpenGL (glBegin/glEnd). Students write one software rasteriser exercise (triangle with edge functions) in place of the many drawing drills.
- Added: modern OpenGL with GLSL shaders (or WebGL with three.js as an allowed alternative), vertex buffers, matrices (GLM or hand-written), camera control, Blinn-Phong lighting, textures, and a small interactive 3D scene or game as the final project.
- Added: Git use for every lab, a supervised practical test and an individual viva on the project.

### a. Course Rationale
Seeing a transformation or a lighting model run fixes the mathematics of the theory course. The lab follows the modern pipeline from the first triangle to a lit, textured, interactive scene, so graduates can read current graphics code and start work in games, visualisation or UI rendering.

### b. Objectives
1. Set up and use a modern graphics API with shaders.
2. Implement transformations, camera and projection in code.
3. Implement lighting and texturing in shaders.
4. Build and explain a small interactive 3D application.

### c. Course Learning Outcomes (CLOs)
| # | CLO Description | Weightage (%) |
|---|---|---|
| CLO1 | Render geometry with buffers and vertex/fragment shaders in OpenGL (GLSL) or WebGL | 25 |
| CLO2 | Implement model, view and projection transformations and a controllable camera | 25 |
| CLO3 | Implement Blinn-Phong lighting and texture mapping in shaders | 25 |
| CLO4 | Design, build and explain an interactive 3D scene or game | 25 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA
| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| CLO1 | PLO5 | C3, P3 | K4 | – | – | Guided lab sheets | Weekly work, practical test |
| CLO2 | PLO1, PLO5 | C3, C4 | K3, K4 | – | – | Lab sheets | Weekly work, practical test |
| CLO3 | PLO5 | C3, C6 | K4 | P1 | – | Lab sheets | Weekly work, project |
| CLO4 | PLO3, PLO10 | C6 | K4 | P1, P2 | A1 | Project, demo | Project, viva |

### e. Course Content
| Week | Lab work | Deliverable or check | CLO |
|---|---|---|---|
| 1 | Setup (GLFW and GLAD, or browser and three.js); window, clear colour; first triangle | Triangle on screen, repository created | CLO1 |
| 2 | Vertex buffers, shaders, uniforms, colours; compile errors and shader debugging | Coloured shapes | CLO1 |
| 3 | Software rasteriser exercise: draw a triangle with edge functions into an image | Image file produced by own code | CLO1 |
| 4 | 2D transformations with matrices; animation by time | Rotating, scaling shape | CLO2 |
| 5 | 3D cube: model matrix, index buffer, depth test | Rotating cube | CLO2 |
| 6 | Camera: view matrix, perspective, keyboard and mouse control | Fly-through camera | CLO2 |
| 7 | **Supervised practical test** (transformation and camera task; no AI) | Marked in lab | CLO2 |
| 8 | Normals and diffuse lighting in the fragment shader | Lit cube | CLO3 |
| 9 | Specular (Blinn-Phong), multiple lights | Lit scene | CLO3 |
| 10 | Textures: loading, coordinates, filtering | Textured model | CLO3 |
| 11 | Loading a mesh; scene organisation; project proposal | Proposal in repository | CLO4 |
| 12 | Project: scene structure, interaction, collision or simple physics | Milestone 1 | CLO4 |
| 13 | Project: lighting and texture polish; performance check (frame time) | Milestone 2 | CLO3, CLO4 |
| 14 | Project: testing, documentation, demo video or live demo preparation | README, demo | CLO4 |
| 15 | Project submission and **individual viva** | Demo plus questions on own code | CLO4 |

### f. Marks Distribution
| Component | Marks |
|---|---|
| Attendance | 10 |
| Weekly lab work and repository | 15 |
| Supervised practical test (week 7) | 15 |
| Quizzes and short reports | 10 |
| Final project (scene or game, design, technical quality) | 30 |
| Individual viva (week 15) | 20 |
| **Total** | **100** |

About 70% of marks are apply and above.

### g. Tools, environment and AI-use level
Option A: C++ with GLFW, GLAD and GLM (free), OpenGL 3.3 or later. Option B: browser with WebGL2 and three.js (free), recommended if lab GPUs or drivers are old. A GPU or an integrated graphics chip supporting OpenGL 3.3 is needed on every lab PC; check before the term. Sections of about 30.

AI level 2 (pair programmer with disclosure) for weekly work and the project, with a log kept in the repository; students must defend every line. Level 0 for the supervised test and the viva. AI may not generate a whole shader pipeline without the student's own understanding.

### h. Learning Materials
- de Vries, J., Learn OpenGL, 2020 (free online at learnopengl.com).
- Marschner, S. and Shirley, P., Fundamentals of Computer Graphics, 5th ed., CRC Press, 2021.
- Hughes, J. F. et al., Computer Graphics: Principles and Practice, 3rd ed., Addison-Wesley, 2013.
- Shreiner, D. et al., OpenGL Programming Guide, 9th ed., Addison-Wesley, 2016.
- Online: three.js documentation, MDN WebGL tutorial, The Book of Shaders.

## CSE-4747 — Mathematical Analysis for Computer Science

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 7 | 0541 | 3 | 3 | Core, Engineering | CSE-1223 (Discrete Mathematics), CSE-2421 (Computer Algorithms), STAT-2311 (Probability and Statistics) | None |

### What changes

- **Semester unchanged (7).** It now sits beside Option 1 (for the AI bundle, Machine Learning and Data Mining) and after Artificial Intelligence, so its mathematics is used immediately.
- **Kept:** recurrence relations and asymptotic analysis, sums, generating functions (shortened), probability and random variables, common distributions, randomised algorithms, Markov chains and random walks, queueing theory with Little's law and performance case studies.
- **Reduced:** counting rules (bijection, product, sum, division rules) — already taught in CSE-1223 Discrete Mathematics; generating functions cut from 6 to about 2 hours.
- **Added:** estimation (maximum likelihood and MAP) and its link to loss functions; information theory basics (entropy, cross-entropy, KL divergence); linear algebra for data (projections, eigen-decomposition, SVD, PCA); multivariate calculus and gradients; convex optimisation basics. Together with CSE-4745 this carries the plan's "mathematics for machine learning and performance" skill.
- **Added:** short Python demonstrations in every topic so results are seen on data, not only derived.

### a. Course Rationale

Two kinds of engineering question need more mathematics than a CSE student meets in the first two years: "how fast will this system respond under load?" and "why does this model learn, and what is it really optimising?". This course answers both. It keeps the established performance-analysis core — recurrences, probability, Markov chains and queues — and adds the mathematics that machine learning rests on: estimation, information theory, linear algebra for data, gradients and convex optimisation. Each topic is presented through a computing question and checked with a short Python demonstration, so that students who take the AI optional courses, or who work on back-end systems, can read and reason about the methods they use.

### b. Objectives

1. Strengthen asymptotic and recurrence analysis of algorithms.
2. Build probabilistic modelling and estimation skills used in randomised algorithms, data analysis and machine learning.
3. Teach Markov-chain and queueing models for analysing system performance.
4. Give the linear algebra, information theory, calculus and optimisation behind common machine-learning methods.

### c. Course Learning Outcomes (CLOs)

| # | CLO Description | Weightage (%) |
|---|---|---|
| CLO1 | Solve recurrences and bound sums to obtain asymptotic running times of algorithms. | 15 |
| CLO2 | Model computing problems with random variables, compute expectations and tail bounds, and estimate parameters by maximum likelihood and MAP. | 25 |
| CLO3 | Model system behaviour with Markov chains and queueing models and evaluate design choices for performance. | 20 |
| CLO4 | Apply entropy, cross-entropy and KL divergence, and linear-algebra tools (projection, eigen-decomposition, SVD, PCA) to data problems. | 25 |
| CLO5 | Compute gradients of multivariate functions and analyse convex optimisation problems that arise in model training. | 15 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA

| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| CLO1 | PLO1 | C3 | K2, K3 | – | – | Lecture, worked examples | Class test, mid-term |
| CLO2 | PLO2 | C4 | K2, K3 | P1 | – | Lecture, Python simulation of distributions and estimators | Class test, mid-term |
| CLO3 | PLO2 | C5 | K2, K3, K5 | P1, P2 | – | Case study (web server, network link), SimPy simulation | SEE Group A, assignment |
| CLO4 | PLO1 | C4 | K2, K3 | P1 | – | Lecture, PCA and SVD demonstrations on images and ratings | SEE Group A and B |
| CLO5 | PLO2 | C4 | K2, K3 | P1 | – | Lecture, gradient derivation checked numerically in Python | SEE Group B |

### e. Course Content

**Section A (Mid-term, 30 marks)**

1. Asymptotic and recurrence analysis: asymptotic notation review; sums and their closed forms, bounding sums by integrals; linear homogeneous and non-homogeneous recurrences; divide-and-conquer recurrences, master theorem, Akra–Bazzi formula; generating functions for solving recurrences (brief).
2. Probability and random variables: sample spaces, conditional probability, total probability and Bayes' rule (birthday and Monty Hall problems); random variables, indicator variables, expectation and its linearity, variance; Bernoulli, binomial, geometric, Poisson, uniform, exponential and normal distributions; Markov and Chebyshev inequalities, Chernoff bound (statement); analysis of randomised quicksort and hashing.
3. Estimation: joint distributions, covariance and correlation, multivariate normal; law of large numbers and central limit theorem; maximum likelihood estimation (Bernoulli, Poisson, Gaussian); MAP estimation with a prior; squared error and cross-entropy as negative log-likelihoods; bootstrap confidence intervals and A/B tests in outline.

**Section B (SEE, 50 marks)** — Group A (20 marks)

4. Markov chains and queueing: transition matrices and diagrams, classification of states, stationary distribution, absorbing chains, random walks, PageRank; Kendall notation, Little's law, birth–death processes, M/M/1 and M/M/c queues, utilisation, waiting and response time; capacity planning for a web service; simulation with SimPy.
5. Information theory basics: entropy, joint and conditional entropy, cross-entropy, KL divergence, mutual information; uses in compression bounds, decision-tree splitting and classification loss.

Group B (30 marks)

6. Linear algebra for data: vectors, norms, inner products and similarity; orthogonal projection and least squares; eigen-decomposition of symmetric matrices; singular value decomposition and low-rank approximation; principal component analysis; uses in recommender systems, image compression and embeddings.
7. Multivariate calculus: partial derivatives, gradient, Jacobian and Hessian; chain rule and computational graphs (backpropagation as repeated chain rule); Taylor expansion; numerical gradient checking.
8. Convex optimisation basics: convex sets and functions, gradient descent and its convergence on convex functions, stochastic gradient descent, constrained optimisation with Lagrange multipliers, regularisation (L1, L2); logistic regression and support vector machines as convex problems.

| Week | Topics | CLO |
|---|---|---|
| 1 | Asymptotics, sums, linear recurrences | CLO1 |
| 2 | Divide-and-conquer recurrences, master theorem, Akra–Bazzi, generating functions | CLO1 |
| 3 | Probability, conditional probability, Bayes' rule | CLO2 |
| 4 | Random variables, expectation, distributions, tail bounds, randomised algorithms | CLO2 |
| 5 | Joint distributions, covariance, LLN, CLT | CLO2 |
| 6 | Maximum likelihood and MAP; losses as log-likelihoods | CLO2 |
| 7 | Markov chains: transition matrix, state classification | CLO3 |
| 8 | Stationary distributions, absorbing chains, random walks, PageRank | CLO3 |
| 9 | Queueing: Little's law, M/M/1, M/M/c, web-server case study, SimPy | CLO3 |
| 10 | Entropy, cross-entropy, KL divergence, mutual information | CLO4 |
| 11 | Vectors, projections, least squares, eigen-decomposition | CLO4 |
| 12 | SVD, low-rank approximation, PCA | CLO4 |
| 13 | Gradients, Jacobian, Hessian, chain rule, computational graphs | CLO5 |
| 14 | Convexity, gradient descent and SGD, Lagrange multipliers | CLO5 |
| 15 | Regularisation; logistic regression and SVM as convex problems; review | CLO5 |

### f. Marks Distribution

| Component | Marks | AI level |
|---|---|---|
| Attendance | 10 | – |
| Class tests (2) and one assignment (queueing or PCA case study with a short Python notebook) | 10 | Tests 0; assignment 1 |
| Mid-term (Section A) | 30 | 0 |
| Semester-end examination (Group A 20, Group B 30) | 50 | 0 |
| **Total** | **100** | |

Bloom distribution of the 90 written marks: remember 5, understand 15, apply 40, analyse/evaluate 30. Higher-order (apply and above): 70 of 90 (78%); recall 6%. Typical higher-order items: decide how many servers keep mean response time under a target; derive the MLE behind a given loss; interpret the explained variance of a PCA result.

### g. Tools, environment and AI-use level

- Teacher demonstrations in Python (Colab or Jupyter) with NumPy, SciPy (`scipy.stats`), Matplotlib and SimPy. No special hardware.
- AI-use level: class tests, mid-term and SEE — level 0; assignment — level 1.

### h. Learning Materials

**Text books**
1. Marc Peter Deisenroth, A. Aldo Faisal and Cheng Soon Ong, *Mathematics for Machine Learning*, Cambridge University Press, 2020 (free at mml-book.github.io).
2. Eric Lehman, F. Thomson Leighton and Albert R. Meyer, *Mathematics for Computer Science*, MIT, 2017 revision (free online).

**Reference books**
1. Mor Harchol-Balter, *Performance Modeling and Design of Computer Systems: Queueing Theory in Action*, Cambridge University Press, 2013.
2. Michael Mitzenmacher and Eli Upfal, *Probability and Computing*, 2nd ed., Cambridge University Press, 2017.
3. Raj Jain, *The Art of Computer Systems Performance Analysis*, Wiley, 1991.
4. Stephen Boyd and Lieven Vandenberghe, *Convex Optimization*, Cambridge University Press, 2004 (free online).
5. David J. C. MacKay, *Information Theory, Inference, and Learning Algorithms*, Cambridge University Press, 2003 (free online).

## CSE-3644 — Software Development 2 Lab

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 7 (moved from 6) | 0613 | 1 | 2 | Core, Engineering (lab) | CSE-3642 (Software Engineering Lab); CSE-3636 (Artificial Intelligence Lab) — the current syllabus lists CSE-3532; see What changes | None |

### What changes

- **Moved from semester 6 to semester 7.** Title, code, credit and contact hours are unchanged.
- **Part 2 of a two-semester team product:** the same teams of 3–4 continue the product they built and released in CSE-3642 (semester 6). This course no longer builds a product from scratch; it starts from Release 1 and the team's AI feature proposal.
- **Focus is now AI feature development:** framing the problem and success metrics, preparing data with privacy in mind, choosing an approach (prompting with structured output, retrieval-augmented generation, tool use, or classical ML), building an evaluation set and automated evals, guardrails, cost and latency control, UX for AI, observability, Release 2 and a test with real users. Reason: students now arrive with LLM API calls, prompting, retrieval, a simple agent and evaluation from CSE-3635/3636 (semester 5) and a working, deployed product from CSE-3642 (semester 6), so the whole semester can go into building one AI feature properly rather than squeezing it into the last weeks of a first build.
- **Removed:** design, walking skeleton, first deployment and general usability work; these are now done in CSE-3642. Kept: team product, real users, documentation, individual contribution by commits, reviews, a supervised practical test and a viva.
- **Prerequisite corrected:** the current syllabus lists CSE-3532. CSE-3642 replaces it because the course continues the CSE-3642 product (CSE-3532 remains a prerequisite of CSE-3642, so it is still required in the chain). CSE-3636 is added because the AI feature uses the LLM, retrieval and evaluation skills taught there. The co-requisite with CSE-3642 is removed since the two courses are now in different semesters.

### a. Course Rationale

Most new software now has some AI feature, and most of the work in building one is not calling a model but deciding whether the feature helps, measuring it, keeping it safe and keeping it affordable. In this course each team adds one or more AI features to the product it released in semester 6 and treats them as engineering work: a clear user problem and success metric, an evaluation set checked in CI, guardrails against misuse and data leaks, cost and latency limits, an interface that is honest about uncertainty, and logging that lets the team see what the feature does in production. The course ends with Release 2 tested by real users. AI is the material of the course, but the supervised practical test and viva check that every student can diagnose and improve an AI component without AI help.

### b. Objectives

1. Give practice in framing an AI feature around a user problem with measurable success criteria and a justified choice of approach.
2. Develop the ability to build and integrate an AI feature into an existing product, with structured output, retrieval or tools as needed.
3. Teach systematic evaluation of AI features with test sets, automated evals and regression checks.
4. Build habits of safe, observable and affordable operation of AI features in production, validated with real users.
5. Make each student's individual contribution visible and defensible.

### c. Course Learning Outcomes (CLOs)

| # | CLO Description | Weightage (%) |
|---|---|---|
| CLO1 | Formulate an AI feature for an existing product: user problem, success metrics, data and privacy limits, and a justified choice among prompting, retrieval-augmented generation, tool use and classical ML | 15 |
| CLO2 | Implement and integrate the AI feature into the team product end to end, including structured output, retrieval or tool calls, caching, rate limits, fallbacks and AI-specific UX | 25 |
| CLO3 | Construct an evaluation set and automated evals that measure quality, groundedness, latency and cost, and use them as regression tests for prompt and model changes | 25 |
| CLO4 | Apply guardrails and observability to the AI feature (prompt injection, personal data, content filtering, human review, redacted logging, cost tracking), deploy Release 2 and validate it with real users | 20 |
| CLO5 | Diagnose and improve an AI component without AI assistance, and explain one's own contribution to the code and decisions | 15 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA

| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| CLO1 | PLO2, PLO3 | C5 | K5, K7 | P1, P6 | A3 | Framing workshop, design gate review | M1 design gate, viva |
| CLO2 | PLO3, PLO5 | C6, P5 | K6 | P1, P7 | A1, A2 | Sprints with coaching, live build-along | M2–M3 milestones, final product evaluation |
| CLO3 | PLO4, PLO5 | C5 | K6, K8 | P2, P4 | A4 | Evaluation clinic, CI demonstration | Evaluation report, practical test |
| CLO4 | PLO6, PLO8 | C5, A3 | K7 | P2, P4 | A2, A4 | Red-team session, release review, user-test session | Safety cases, Release 2 review, user-test report |
| CLO5 | PLO9, PLO10 | C4, A3 | K6 | – | – | Practical test, viva | Supervised practical test, individual viva |

### e. Course Content

**Teams and time.** The teams of 3–4 from CSE-3642 continue. Students who did not take CSE-3642 with a team (repeaters, transfers) join an existing team in week 1 or, if that is not possible, work on a teacher-supplied base product. Scheduled time is 2 hours a week, used for a short demonstration, coaching, reviews and demos. Each student is expected to spend about **4 further hours a week** on the product outside class (about 60 hours in the semester, logged against issues), and each team holds two short stand-ups a week (in person or in a channel). Work runs in three sprints (weeks 4–6, 7–10, 11–14) after a three-week framing phase.

**Milestones.** M1 design gate (week 3), M2 baseline with automated evals in CI (week 6), M3 feature-complete beta in staging (week 10), Release 2 in production (week 12), M4 final evaluation report and documentation (week 14).

| Week | Lab work | Deliverable or check | CLO |
|---|---|---|---|
| 1 | Restart from Release 1 and the AI feature proposal from CSE-3642; board and backlog updated. Problem framing: whose task the feature helps, what a good outcome is, the non-AI baseline; success metrics (task success, quality score, p95 latency target, cost-per-request ceiling) | Feature brief with success metrics | CLO1 |
| 2 | Data: what the product holds or can collect, labelling, consent and data minimisation, personal-data inventory, synthetic data where real data is not available. First evaluation set (30–50 cases with expected outputs or a scoring rubric) committed to the repository | Data and privacy note; evaluation set v1 | CLO1, CLO3 |
| 3 | Choosing an approach: try two options on 10 evaluation cases in a spike (LLM API with prompting and structured output; retrieval-augmented generation over the product's own data; tool use/function calling or a small agent; or a classical ML model where the task is a fixed prediction); choose provider and model (free tier or local), estimate monthly cost; ADR recording the choice | **M1: design gate** (ADR, evaluation set, cost estimate approved) | CLO1 |
| 4 | Sprint 1: baseline behind the stub interface from Release 1. Model calls from the back end only, keys as secrets, prompt templates versioned in the repository, structured output validated with Pydantic or Zod, timeouts and retries | Baseline running in staging behind a feature flag | CLO2 |
| 5 | Building the chosen approach. Retrieval: chunking, embeddings, pgvector with a similarity index, optional keyword (hybrid) search, answers with cited sources. Tool use: function definitions, argument validation, step limit, logged traces. Classical ML: training pipeline, model served by an endpoint | Approach working on the evaluation set | CLO2 |
| 6 | Automated evals: an eval harness (pytest or promptfoo) with field accuracy or exact match, groundedness and citation checks, and an LLM-as-judge rubric checked against human labels on a sample; evals run in CI on every prompt, retrieval or model change. Sprint 1 review | **M2: baseline scores reported by CI** | CLO3 |
| 7 | Sprint 2. Guardrails and safety: direct and indirect prompt injection (through retrieved documents or user content), personal-data detection and redaction, content filtering, output validation, least-privilege tools, human confirmation before any action with side effects; OWASP Top 10 for LLM Applications checklist; red-team cases added to the evaluation set | Safety cases in the evaluation set, results recorded | CLO4 |
| 8 | **Supervised practical test** (individual, level 0, 90 min): given a small AI app and an evaluation set it fails, improve a prompt or retrieval step (for example chunk size, top-k, instructions, output schema), re-run the evals and explain in writing why the change worked | Test result | CLO5, CLO3 |
| 9 | Latency, cost and rate limits: token budgets, response and embedding caching, smaller or local model for easy cases, batching, backoff on rate limits, fallbacks to a cheaper model or to the non-AI path when the provider fails or the free tier runs out | Latency (p50/p95) and cost-per-100-requests table | CLO2, CLO4 |
| 10 | UX for AI: streaming responses, showing sources and uncertainty, labelling AI output, letting users edit or reject it, capturing thumbs up/down and corrections for the evaluation set. Sprint 2 review | **M3: feature-complete beta in staging** | CLO2 |
| 11 | Sprint 3. Observability for AI calls: structured logs with prompt version, model, tokens, latency and cost, with personal data redacted; tracing (Langfuse self-hosted or OpenTelemetry); a dashboard and an alert on error-rate or cost spikes | Dashboard screenshot; redaction test | CLO4 |
| 12 | Release 2: evals as a release gate, versioned prompts and model settings, staged rollout behind the feature flag, rollback plan, release notes, AI feature card (purpose, data, evaluation results, known limits, cost) | **Release 2 in production** | CLO2, CLO4 |
| 13 | Test with real users: a task-based test with at least five users, or an A/B comparison with the feature flag on and off where the product has enough users; measure against the week-1 success metrics; collect feedback | User-test or A/B report | CLO4, CLO1 |
| 14 | Fixes from the user test; re-run evals and compare with M2; final evaluation report (before/after scores, latency, cost, safety results, failure analysis); README and architecture note updated; 3-minute demo video. Sprint 3 review | **M4: final evaluation report and documentation** | CLO3, CLO4 |
| 15 | Final demo and **individual viva** | Final evaluation | CLO2, CLO5 |

**Minimum for a pass:** Release 2 is deployed or installable with at least one AI feature that runs on the team's evaluation set in CI, has at least the prompt-injection and personal-data checks in place, and each student owns at least one part of the AI feature (for example retrieval, evals, guardrails or UX) through merged, reviewed PRs. Stretch work: compare two retrieval strategies or two models on the same evaluation set; fine-tune a small open model; add a second AI feature; build an agent with more than two tools and an evaluation of its traces.

**Links with other courses.** Field Work (CSE-4708) lists this course as a prerequisite in the official list; the department accepts taking the two in the same semester. The product is what students discuss in the interview-style General Viva (CSE-4822), and it may continue into CSE-4800 Project/Thesis.

### f. Marks Distribution

| Component | Marks |
|---|---|
| Attendance | 10 |
| Continuous evaluation: M1 design gate (week 3) | 5 |
| Continuous evaluation: M2 and M3 milestones (5 + 5) | 10 |
| Continuous evaluation: weekly progress (issues, logged hours, commits, reviews, AI disclosure log) | 10 |
| Continuous evaluation: supervised practical test (week 8) | 15 |
| Final: AI feature in Release 2 (working integration, guardrails, fallbacks, UX, observability) | 15 |
| Final: evaluation report (evaluation set, automated evals in CI, before/after scores, latency, cost, safety results) | 10 |
| Final: user-test or A/B report, AI feature card and demo video | 5 |
| Final: individual viva | 20 |
| **Total** | **100** |

Higher-order share: about 85 of the 90 non-attendance marks. Individual marks may be moderated by commit and review evidence and peer assessment; a student who cannot explain their own code and evaluation results in the viva receives no product marks.

### g. Tools, environment and AI-use level

The team's existing stack from CSE-3642 (web or mobile, Docker, GitHub Actions, PostgreSQL). AI additions: PostgreSQL with pgvector; an LLM provider's free tier, or small open-weight models run locally with Ollama (a small instruction model and an embedding model run on ordinary lab PCs, slowly but adequately for development); Python or TypeScript SDKs of the chosen provider; optionally LangChain or LlamaIndex; scikit-learn for classical ML; pytest or promptfoo for evals; Langfuse (self-hosted) or OpenTelemetry for tracing.

**Cost.** No student needs a payment card. Teams use free tiers or local models first. The department provides a shared API key, used through a department proxy with a spending cap per team, as a fallback for teams whose free tier runs out; keys are never committed or shipped in a client. A lab server with one GPU would help for local models but is not required.

| Component | AI-use level |
|---|---|
| Product and AI feature work, evals, reports | 3 (AI is the material; AI coding help disclosed in PRs and in the team's AI disclosure log) |
| Supervised practical test, viva | 0 |

### h. Learning Materials

**Text books**
1. Chip Huyen, *AI Engineering: Building Applications with Foundation Models*, O'Reilly, 2025.
2. Chip Huyen, *Designing Machine Learning Systems*, O'Reilly, 2022.

**Reference books**
1. Titus Winters, Tom Manshreck and Hyrum Wright, *Software Engineering at Google*, O'Reilly, 2020 (free online).

**Official documentation**
OpenAI API documentation; Anthropic API documentation; Google Gemini API documentation; Ollama documentation; Hugging Face documentation (Transformers, sentence-transformers); LangChain or LlamaIndex documentation; pgvector documentation; promptfoo and Langfuse documentation; OWASP Top 10 for LLM Applications.

## CSE-4708 — Field Work

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 7 | 0031 | 1 | 3 weeks full-time block (90–100 logged hours) | Core, Engineering | CSE-3644 Software Development 2 Lab (as listed; taken in the same semester, accepted by the department); CSE-3642 completed | None |

### What changes

- **Replaced:** short site visits and observation by three weeks (90–100 logged hours) of industry-mentored work. Observation alone does not build the habits employers look for; doing real work under a mentor does.
- **Kept:** orientation and professional conduct briefing, interaction with industry professionals, connecting theory to practice, field log, reflective report and presentation.
- **Added:** four modes so that every student can be placed whatever the number of local employers: (A) on-site or hybrid attachment, (B) remote internship or verified remote part-time work, (C) on-campus virtual studio on a real backlog under an industry mentor, (D) open-source contribution sprint. Also added: a learning agreement, mentor evaluation, a supervised work-sample check and an individual viva.
- **Timing:** the block runs in the break between semesters 6 and 7 (default) or in a second window after the semester-7 examinations; reporting and assessment happen in semester 7. Because this is a three-week block, its timeline replaces the 15-week table. Field Work may be done on the client or domain of the student's CSE-4800 project.

### a. Course Rationale

Students in their final year have built a team product with tests and pipelines, but most have never worked to someone else's priorities, codebase and standards. Three weeks of mentored work, whether in a company, remotely, in a mentored studio or in an open-source project, gives that experience, a reference and evidence for a CV. The four modes make it possible for an intake of 200–300 students on a campus far from Dhaka to complete it without relying on a few local firms.

### b. Objectives

1. Give every student real, mentored software or computing work.
2. Develop professional conduct, communication and reporting in a working environment.
3. Help students relate their degree to practice and identify their own skill gaps.

### c. Course Learning Outcomes (CLOs)

| # | CLO Description | Weightage (%) |
|---|---|---|
| CLO1 | Carry out assigned tasks with the host's tools, codebase and process to an acceptable professional standard under mentorship | 35 |
| CLO2 | Analyse how the practices and systems met relate to CSE theory and to what was learned in the programme | 15 |
| CLO3 | Demonstrate professional conduct: reliability, confidentiality, communication with mentors and team, ethical behaviour | 15 |
| CLO4 | Record and report the work through a logbook, a reflective report and a presentation | 25 |
| CLO5 | Identify one's own skill gaps and set a learning plan | 10 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA

| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| CLO1 | PLO5 | C3, P5 | K6 | P1, P4 | A1, A5 | Mentored work | Mentor evaluation, work-sample check |
| CLO2 | PLO2 | C4 | K6, K7 | P4 | – | Weekly reflection prompts | Report, viva |
| CLO3 | PLO8, PLO9 | A4 | K7 | – | A2 | Briefing, mentor feedback | Mentor evaluation |
| CLO4 | PLO10 | A3 | – | – | – | Logbook template, presentation workshop | Logbook, report, presentation |
| CLO5 | PLO12 | A4 | – | – | – | Guided reflection | Report, viva |

### e. Course Content

#### The four modes

| Mode | What the student does | Evidence of work | Typical share of an intake |
|---|---|---|---|
| A. On-site or hybrid attachment | Works in a software firm, IT department, ISP, bank IT, NGO or start-up (Chattogram, Dhaka or elsewhere) | Mentor evaluation, logbook signed by host | 20–30% |
| B. Remote internship or verified remote work | Remote internship or part-time contract (including freelance work verified by contract, client contact and repository or deliverables) | Client or employer confirmation, logbook, work samples | 10–20% |
| C. On-campus virtual studio | Teams of 4–5 work on a real backlog (department or university systems, NGO or SME clients, alumni firms) with a mentor from industry meeting them online daily or every other day | Issues, PRs, mentor evaluation | 30–40% |
| D. Open-source sprint | Contributes to an established open-source project from a department-approved list | Merged or accepted PRs, issue discussions, maintainer or mentor feedback | 20–30% |

#### Timeline

| Stage | When | Activity | Deliverable or check | CLO |
|---|---|---|---|---|
| Preparation | Semester 6, last four weeks | Briefing on modes; matching through partner firms, BASIS and Chattogram IT firms, alumni network; mode-D project list and first-issue practice; professional conduct, confidentiality, IP and NDA basics, safety | Signed learning agreement (tasks, mentor, hours, mode) | CLO3 |
| Block week 1 | Inter-semester break | Onboarding: environment set-up, codebase reading, first small task; daily log | Logbook week 1; academic supervisor check-in | CLO1, CLO4 |
| Block week 2 | Inter-semester break | Main tasks; mentor feedback; mid-point review | Logbook week 2; **mentor mid-point evaluation** | CLO1, CLO3 |
| Block week 3 | Inter-semester break | Complete and hand over tasks; **supervised work-sample check** (level 0): the student shows, rebuilds and explains or modifies a piece of their own contribution, observed by the academic supervisor (online for remote modes) | Logbook week 3; work-sample check; mentor final evaluation | CLO1, CLO2 |
| Reporting | Semester 7, weeks 1–3 | Reflective report (4–6 pages: context, work done, theory to practice, conduct, skill gaps and learning plan) | Report | CLO2, CLO4, CLO5 |
| Presentation and viva | Semester 7, weeks 4–5 | 7-minute presentation to a panel; **individual viva** | Presentation and viva | CLO2, CLO4 |

#### Running it at scale (200–300 students)

- Each academic supervisor oversees 15–20 students through weekly online check-ins; a course coordinator keeps the placement register.
- Mode C studios are run by the department with industry mentors paid an honorarium or provided by partner firms as a recruitment channel; one mentor per 2–3 teams. Studios need only lab rooms and the internet.
- Mode D uses a curated list of active projects with good-first-issue labels and responsive maintainers; acceptance is judged by merged or accepted contributions, not by count of lines.
- Two windows (after semester-6 and after semester-7 examinations) halve peak demand on mentors and rooms.
- Modes B, C and D need no travel, so distance from Dhaka does not limit placement. Students placed in mode A away from home are told the expected costs in advance.
- Students who fail to secure A or B by the end of semester 6 are placed in C or D automatically.

### f. Marks Distribution

| Component | Marks |
|---|---|
| Attendance: logged hours verified by mentor (pro rata to 90 hours) | 10 |
| Continuous evaluation: logbook and weekly check-ins | 15 |
| Continuous evaluation: mentor mid-point evaluation | 10 |
| Continuous evaluation: supervised work-sample check | 15 |
| Final: mentor or supervisor final evaluation (rubric) | 15 |
| Final: reflective report | 10 |
| Final: presentation | 10 |
| Final: individual viva | 15 |
| **Total** | **100** |

Higher-order share: about 75 of the 90 non-attendance marks assess applied work, analysis and reflection. A student who cannot explain their own work in the viva receives no marks for the mentor evaluations.

### g. Tools, environment and AI-use level

The host's tools; for modes C and D: GitHub, a video-call tool, the department lab. Logbook kept as a Markdown file in a private repository or on a standard department form. No paid services required.

| Component | AI-use level |
|---|---|
| Field work tasks | As the host's policy allows, never weaker than level 2 (disclosed, tested, defended); confidential host data must never be pasted into public AI tools |
| Reflective report | 1 (feedback only) |
| Work-sample check, presentation Q&A, viva | 0 |

### h. Learning Materials

1. David Thomas and Andrew Hunt, *The Pragmatic Programmer*, 20th anniversary ed., Addison-Wesley, 2019.
2. ACM Code of Ethics and Professional Conduct (2018).
3. Open Source Guides (opensource.guide), especially "How to Contribute to Open Source".
4. The host organisation's or project's own documentation and contribution guidelines.
5. Department Field Work handbook: learning agreement, logbook template, mentor rubric, report template (to be prepared by the course coordinator).

## CSE-4800 — Project / Thesis

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 7 (part 1) and 8 (part 2) | 0619 | 4 (1 + 3) | None scheduled (the course list shows 2 + 6 hours of supervision) | Core, Engineering | Completion of core courses in CSE | None |

### What changes

- **Kept:** the capstone purpose, the four phases (proposal, design, pre-defence, final defence) and the phase weights: proposal 20, pre-defence 30, final defence 40, report 10. The outcomes on literature, design, analysis, tools, impact, ethics, teamwork, management and communication are kept, grouped into five CLOs.
- **Added: two routes with clear minimum evidence.** An *engineering project* must have a repository with real history, automated tests, CI, a deployed or reproducible system and architecture documentation, built for a real client, user group or dataset. A *research thesis* must have a literature review, a method, experiments against baselines, reproducible code and a paper-style report. Without such minimums, projects vary too much in quality.
- **Added: individual assessment** inside every phase (45 of 100 marks), including a supervised individual technical check at pre-defence and an individual viva at final defence, so that each student's grade reflects their own work.
- **Added:** AI-use levels and disclosure; a link to CSE-4708 Field Work, which may be done with the project's client or in its domain.
- **Linked:** the proposal phase builds on the draft proposal written in CSE-4750 Technical Writing and Presentation (semester 6), and the research route uses the paper-writing, LaTeX and referencing practice taught there.

### a. Course Rationale

The final-year project is the strongest single piece of evidence a graduate shows an employer or a graduate school. It should therefore look like professional work: a real problem, a sound method, working and tested software or reproducible experiments, and honest reporting. This synopsis keeps the department's phase structure and raises the minimum standard of evidence, while making sure every team member is assessed on what they personally did.

### b. Objectives

1. Integrate knowledge from the whole programme to solve a complex problem.
2. Develop the ability to plan, execute and evaluate a substantial project or study.
3. Build professional, ethical and reproducible working habits.
4. Develop written and oral communication of complex technical work.

### c. Course Learning Outcomes (CLOs)

| # | CLO Description | Weightage (%) |
|---|---|---|
| CLO1 | Formulate a problem from stakeholders or literature, set measurable objectives and plan the work, including the new knowledge to be learned | 15 |
| CLO2 | Design and implement a solution or experimental system applying CSE fundamentals and modern tools | 35 |
| CLO3 | Evaluate the solution with valid methods (automated tests and user evaluation, or experiments against baselines) and draw supported conclusions | 20 |
| CLO4 | Assess the societal, legal, ethical, safety and sustainability impact of the work, and work effectively and accountably in a team | 15 |
| CLO5 | Communicate the work through a report, documentation and presentations, and defend one's own contribution | 15 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA

| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| CLO1 | PLO2, PLO11, PLO12 | C5, A5 | K8 | P1–P7 | A1 | Supervision meetings, proposal clinic | Proposal |
| CLO2 | PLO1, PLO3, PLO5 | C6, P6 | K5, K6 | P1–P7 | A1, A3 | Supervised development or experimentation | Pre-defence, final defence |
| CLO3 | PLO4 | C5 | K8 | P3 | A4 | Evaluation design review | Pre-defence, final defence, report |
| CLO4 | PLO6, PLO7, PLO8, PLO9 | A4 | K7 | P4, P6 | A2, A4 | Impact and ethics checklist, team logbook | Report, final defence, peer assessment |
| CLO5 | PLO10 | A3 | – | – | A2 | Writing and presentation feedback | Report, presentations, viva |

### e. Course Content

#### Routes and minimum evidence

| | Engineering project | Research thesis |
|---|---|---|
| Team | 3–4 students | 1–3 students |
| Problem source | Real client, user group, or real dataset | Open question from literature, agreed with supervisor |
| Must have | Git repository with history from week 1 of semester 7; automated tests at two levels or more; CI pipeline; deployed system or one-command reproducible set-up (e.g. Docker Compose); architecture documentation (C4 diagrams, decision records); user or client evaluation | Literature review; research question and method; experiments against baselines with appropriate statistics; reproducible code (repository, environment file, fixed seeds, data description); paper-style report (may be submitted to a conference or journal) |
| Both | Ethics and impact section; risk register; supervisor logbook of fortnightly meetings; AI-use statement | Same |

#### Timeline

| Semester | Weeks | Work | Deliverable or check | CLO |
|---|---|---|---|---|
| 7 | 1–3 | Team and route chosen; problem identification; client or data access; literature or market survey | Problem statement | CLO1 |
| 7 | 4–6 | Objectives, requirements or research questions, plan and risks; ethics screening | **Proposal and presentation** (week 7) | CLO1, CLO4 |
| 7 | 7–11 | Design: architecture and data model, or method and experimental design; prototype or pilot experiment; repository and CI set up | Design review with supervisor | CLO2 |
| 7 | 12–15 | First increment or first experiments; evaluation plan | Part-1 progress report | CLO2, CLO3 |
| 8 | 1–5 | Main implementation or experiments in iterations | Fortnightly supervisor reviews | CLO2 |
| 8 | 6–9 | Evaluation: tests, user or client evaluation, or full experiments and analysis | **Pre-defence** (week 9) with individual technical check | CLO2, CLO3 |
| 8 | 10–13 | Corrections from pre-defence; impact analysis; report and documentation | Report draft | CLO3, CLO4, CLO5 |
| 8 | 14–15 | Final report and repository release | **Final defence** with individual viva; report submitted | CLO5 |

### f. Marks Distribution

| Phase | Team component | Individual component | Total |
|---|---|---|---|
| Proposal (semester 7) | Written proposal and presentation: 10 | Individual questions on the student's part of the proposal: 10 | 20 |
| Pre-defence (semester 8) | Progress, demonstration or results: 15 | Supervised individual technical check (level 0): the student explains and modifies, or re-runs, their own component or experiment: 15 | 30 |
| Final defence (semester 8) | Quality of the system or research, evaluation, demonstration: 20 | Individual viva: 20 | 40 |
| Report | Report, documentation and repository: 10 | – | 10 |
| **Total** | 55 | 45 | **100** |

Team components may be moderated per student by up to ±20% using the supervisor logbook, commit and review history and a structured peer assessment. Proposal and pre-defence form the continuous internal evaluation (50); final defence and report form the semester-end evaluation (50). If the university records a separate grade for part 1, it is taken from the proposal phase and the semester-7 design review. Higher-order share: all 100 marks assess application and above.

### g. Tools, environment and AI-use level

GitHub (student plan), CI (GitHub Actions), Docker, free cloud tiers, Overleaf, Zotero; GPU access through the department server, Google Colab or Kaggle for research projects that need it (to be stated in the proposal).

| Component | AI-use level |
|---|---|
| Development and experiments | 2 (logged and disclosed; 3 where AI is the subject of the project) |
| Report writing | 1–2 (AI may help edit; all text, data and references must be checked; an AI-use statement is required; invented references are treated as misconduct) |
| Proposal questions, individual technical check, viva | 0 |

### h. Learning Materials

1. Christian W. Dawson, *Projects in Computing and Information Systems: A Student's Guide*, 3rd ed., Pearson, 2015.
2. Justin Zobel, *Writing for Computer Science*, 3rd ed., Springer, 2014.
3. Titus Winters, Tom Manshreck and Hyrum Wright, *Software Engineering at Google*, O'Reilly, 2020 (engineering route).
4. The Turing Way: handbook for reproducible, ethical and collaborative data science (free online; research route).
5. ACM Code of Ethics and Professional Conduct (2018); IEEE Reference Guide.
6. Department Project/Thesis handbook: rubrics for each phase, report template, peer-assessment form (to be updated by the project committee).

## CSE-4822 — General Viva

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 7 (moved from 8) | 0031 | 1 | None scheduled | Core, Engineering | Core courses of semesters 1–6 (corrected from "completion of the core courses", since the viva now falls in semester 7) | None |

### What changes

- **Moved** from semester 8 to semester 7, so that students receive structured interview feedback a year before graduation, while they apply for internships and jobs, and can act on it in semester 8. The scope is fixed at the semester 1–6 courses.
- **Restructured as an industry-style interview programme:** the final assessment is a sequence of rounds modelled on real hiring: CV, GitHub and portfolio screening; a live coding round explained aloud; core-subject technical questions; a deep-dive on the student's own team product and Field Work; and a behavioural round.
- **Added: industry interviewers.** Each panel includes an alumnus or partner-company engineer alongside a faculty member. The faculty member is always present and is the accountable examiner who records the mark.
- **Removed:** the one hour of weekly review classes. The course has no scheduled contact hours; the core content is taught in the courses themselves. Preparation is through a published competency list and sample questions, peer and faculty mock interviews, and optional workshops.
- **Kept:** a comprehensive individual oral assessment across the core of CSE, a shared rubric so that panels give comparable marks, and the sessional pattern (attendance 10, continuous 40, final 50).

### a. Course Rationale

Most graduates of the programme enter the software industry through interviews that test the same things in the same order: a screened CV and portfolio, a live problem solved aloud, questions on fundamentals, a discussion of something the candidate built, and a conversation about how they work with others. Students who meet this format for the first time in a real interview often perform below their ability. The General Viva uses the format to check, in a structured and comparable way, that each student can explain and apply the core of the discipline and defend their own work, and gives every student two rounds of feedback and a panel experience with practising engineers before they apply for jobs.

### b. Objectives

1. Assess integrated understanding of the semester 1–6 core of CSE through questions of the kind asked in technical interviews.
2. Assess the ability to solve a problem aloud and to explain and defend one's own engineering work.
3. Prepare students for industry hiring through mock interviews with feedback and contact with industry interviewers.
4. Develop professional self-presentation: an accurate CV, GitHub profile and portfolio, and professional conduct in interviews.

### c. Course Learning Outcomes (CLOs)

| # | CLO Description | Weightage (%) |
|---|---|---|
| CLO1 | Present a CV, GitHub profile and portfolio that give accurate, checkable evidence of one's skills and contributions | 10 |
| CLO2 | Solve a data-structures-and-algorithms problem aloud and in code, stating the approach, complexity and edge cases | 25 |
| CLO3 | Explain core concepts of programming, data structures and algorithms, databases, operating systems, networks, software engineering and web, basic security and AI, and apply them to scenario questions | 30 |
| CLO4 | Explain and defend the design decisions, own contribution, testing and limitations of one's team product and Field Work | 20 |
| CLO5 | Answer behavioural questions with specific examples and conduct oneself professionally under questioning | 15 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA

| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| CLO1 | PLO10, PLO12 | A3 | – | – | – | CV and GitHub workshop, written review | CV/portfolio review, screening round |
| CLO2 | PLO2 | C3, C4, P4 | K3 | P1 | – | Interview drills from Competitive Programming 2, peer mock interviews | Mock interviews, technical round |
| CLO3 | PLO1, PLO2 | C2, C4 | K2–K4, K6 | P3 | – | Competency list, sample questions, self-study, mock interviews | Mock interviews, core-subject round |
| CLO4 | PLO3, PLO11 | C5 | K5, K6 | P3 | A3 | Project-explanation practice | Mock interview 2, project deep-dive round |
| CLO5 | PLO9, PLO10 | A3, A4 | – | – | A2 | Behavioural workshop (STAR method), feedback after mocks | All interviews, behavioural round |

### e. Course Content

#### Competencies and scope

The department publishes the competency list and about ten sample questions per competency in week 1. The question and problem banks themselves (about 30 questions per competency and about 60 coding problems, at three levels) are kept by the viva committee, reviewed each year by the teachers of the related courses and the industry advisory group, and not released.

| Round | Competency | Source courses (semesters 1–6) | Examples of what is asked |
|---|---|---|---|
| (a) Screening | CV, GitHub, portfolio | CSE-4750, project courses | Is every claim backed by a repository, commit history or deployed link? Can the student explain any line of the CV? |
| (b) Technical | Live coding and problem solving | CSE-1121, CSE-1221, CSE-2321, CSE-2421, CSE-1230, CSE-2430 | Arrays and strings, hashing, two pointers, stacks and queues, trees, graphs (BFS/DFS), sorting, binary search, simple dynamic programming; at the level of the Competitive Programming 2 interview drills |
| (c) Core subjects | Programming | CSE-1121, CSE-1221 | Memory and pointers, recursion, OOP principles, debugging a given snippet |
| | Data structures and algorithms | CSE-2321, CSE-2421 | Choosing a structure, complexity, trade-offs between algorithms |
| | Databases | CSE-2423 | Schema design, normalisation, joins, indexes, transactions and isolation |
| | Operating systems | CSE-3631 | Processes and threads, scheduling, synchronisation, deadlock, virtual memory, containers |
| | Computer networks | CSE-3525, CSE-3633 | TCP/IP layers, what happens when a URL is opened, DNS, HTTP/HTTPS, TLS |
| | Software engineering and web | CSE-3532, CSE-3529, CSE-3641 | REST design, testing, CI/CD, version control, architecture trade-offs |
| | Basic security | CSE-3532, CSE-3633, CSE-3641 | Password storage, SQL injection, XSS, authentication and sessions, HTTPS (Computer Security itself is in semester 7 and is not examined) |
| | Basic AI | CSE-3635 | Search, train/test split, overfitting, evaluation metrics, limits of an AI feature in a product |
| (d) Project deep-dive | Own team product and Field Work | CSE-3642, CSE-3644, CSE-4708 | Architecture, why this database or framework, how it was tested and deployed, the AI feature and its evaluation, the student's own commits, what they would change; what they did and learned in Field Work |
| (e) Behavioural/HR | Teamwork, communication, professional conduct | All | A conflict in the team and how it was resolved; a missed deadline; receiving critical feedback; an ethical concern at work |

Field Work (CSE-4708) normally runs in the break between semesters 6 and 7, so it is available for the deep-dive. A student whose Field Work is scheduled after the semester-7 examinations is asked about the team product only.

#### Structure of the panel interview (weeks 13–15)

Round (a) is done before the interview: the faculty member and the industry interviewer of the student's panel read the final CV, GitHub profile and portfolio (submitted in week 12) and score them on the rubric. The interview itself takes **40 minutes per student**, followed by 5 minutes of scoring:

1. Round (b) technical, 15 minutes: one coding problem from the bank, solved on a lab PC in a plain editor (no AI completion, no internet) in C++, Java or Python, explaining aloud; follow-up on complexity, edge cases and a variation.
2. Round (c) core subjects, 10 minutes: three questions from three different core competencies, at least one a scenario question joining two areas.
3. Round (d) project deep-dive, 10 minutes: the student shows the repository and explains the product; the panel picks one module and asks about design, tests and the student's own commits; brief questions on Field Work.
4. Round (e) behavioural, 5 minutes: two questions from the behavioural bank.

#### Rubric

Each criterion is scored on the levels below by both panel members; the faculty member records the agreed level. A round's mark is the average level of its criteria divided by 4, multiplied by the round's marks (section f).

| Criterion (round) | 0 — Not shown | 1 — Weak | 2 — Developing | 3 — Competent (hire-ready) | 4 — Strong |
|---|---|---|---|---|---|
| CV and portfolio evidence (a) | Missing or claims not supported | Generic CV; repositories empty or not the student's | Claims mostly supported; weak presentation | Accurate, specific, every claim linked to evidence | As 3, plus clear impact and a well-documented portfolio piece |
| Problem understanding and approach (b) | No workable approach | Brute force only, with help | Workable approach after hints | Efficient approach found with little help; alternatives mentioned | Optimal approach, compared with alternatives unprompted |
| Code correctness (b) | No running code | Code with major errors | Runs on the main case, misses edge cases | Correct, readable, edge cases handled | As 3, tested aloud with own cases; clean structure |
| Complexity and explaining aloud (b) | Cannot state complexity or reasoning | Complexity wrong; silent coding | Complexity right with prompting; partial narration | Correct complexity; reasoning narrated throughout | As 3, and handles the variation quickly |
| Core knowledge (c) | No relevant answer | Fragments of recall, with errors | Correct with prompting | Correct and clearly explained without prompting | Correct, explained and applied to a scenario or connected to another area |
| Design and trade-offs in own product (d) | Cannot explain the product | Describes features only | Explains design when led | Explains design choices, tests and limitations | As 3, with alternatives weighed and improvements proposed |
| Own contribution (d) | Cannot show own work | Contribution unclear or contradicted by history | Shows own work, explains it partly | Explains own commits and decisions in detail | As 3, and explains how own part fits the whole system |
| Behavioural answers (e) | No relevant answer | Vague or hypothetical | A real example, poorly structured | Specific example: situation, action, result, lesson | As 3, with honest reflection and evidence of change |
| Communication and conduct (all) | Unprofessional or unintelligible | Hard to follow; guesses presented as facts | Understandable, some imprecision | Clear, precise, honest about what one does not know | As 3, and adapts the explanation to the listener |

Communication and conduct is scored once for the whole interview and counted in round (e). The industry interviewer also writes a short note for the student ("strengths", "what to improve before applying"), which is given as feedback and does not change the mark.

#### Schedule by week of the semester

| Week | Activity | Check or deliverable | CLO |
|---|---|---|---|
| 1 | Orientation (two hours, hall or online): purpose, rounds, rubric, competency list and sample questions published; self-assessment; peer mock-interview groups of three formed | Self-assessment sheet; practice log opened in the student's Git repository | CLO1–CLO5 |
| 2–4 | CV, GitHub profile and portfolio preparation; optional workshop on CVs and GitHub profiles; weekly peer mock interviews (one student interviews, one answers, one observes with the rubric) | CV, GitHub profile and portfolio link submitted (week 4); peer mocks in practice log | CLO1, CLO2, CLO3 |
| 5–7 | **Mock interview 1** with a faculty member (25 minutes: coding problem and core questions), written feedback on the rubric; CV/portfolio review returned | Mock interview 1; CV review | CLO2, CLO3, CLO5 |
| 8–9 | Targeted practice on weak areas; optional workshops: coding aloud, explaining your project, behavioural answers (STAR) | Practice log; revised CV | CLO2, CLO4, CLO5 |
| 10–12 | **Mock interview 2** in full format (40 minutes), faculty with alumni volunteers where available; industry-interviewer briefing and calibration; final CV, GitHub and portfolio submitted for screening (week 12) | Mock interview 2; final CV and portfolio | CLO1–CLO5 |
| 13–15 | **Panel interviews** (screening scored in advance, then rounds b–e); written feedback to each student after results | Panel interview | CLO1–CLO5 |

Every passing student must be able to solve an easy interview problem in working code while explaining it, answer core questions correctly with some prompting, and explain their own contribution to their team product. Stretch for strong students: medium-level problems in the technical round and system-level scenario questions.

#### Logistics for 200–300 students

- **Panels and slots:** a 45-minute slot (40 minutes of interview, 5 of scoring) gives 8 students per panel per working day (09:00–16:00 with breaks). Six panels interview 48 students a day, so an intake of 250 needs about 5–6 days and an intake of 300 about 6–7 days, spread over weeks 13–15 (with up to 15 working days available, panels can run on alternate days around other teaching). Each panel has its own lab PC for the coding round.
- **Mock interviews:** mock 1 (25 minutes) and mock 2 (40 minutes) for 250 students need about 105 and 170 interviewer-hours. With 20–25 faculty members this is 5–8 hours each per round, spread over three weeks, with alumni volunteers taking part in mock 2 alongside a faculty member.
- **Panel composition:** one faculty member (chair and examiner) and one industry interviewer; a second faculty member may join where industry interviewers are short. A faculty member is on every panel at all times; no student is interviewed by an industry interviewer alone, and only the faculty member enters marks. Where the two panel members' levels differ by more than one, the faculty member decides and notes the reason.
- **Recruiting industry interviewers:** the viva committee asks alumni (through the alumni association) and partner companies (including Field Work hosts) in semester 6 for engineers with at least two years of experience; about 6 industry interviewers a day, so 20–30 people per intake, each giving one or two days. Remote participation by video is allowed for the industry member while the faculty member and student are in the room. The department gives a certificate of appreciation and an honorarium if the budget allows.
- **Briefing:** a one-hour online briefing in weeks 10–12 covers the scope (semester 1–6 courses only), the rounds and timing, the rubric with calibration on two recorded mock interviews, and rules: no questions on personal matters, religion, family or politics; no job offers or recruiting during the interview; declaring any conflict of interest (for example a relative or a current intern); confidentiality of the question bank and of student marks.
- **Fairness:** problems and questions are drawn from the banks by the faculty member, rotated across panels and days so that questions do not leak; panel averages are compared after the first day and moderated by the viva committee if a panel differs markedly.

### f. Marks Distribution

| Component | Marks |
|---|---|
| Attendance (orientation, scheduled mock interviews, and workshops booked) | 10 |
| Continuous evaluation: CV, GitHub and portfolio review (week 4) | 5 |
| Continuous evaluation: mock interview 1 with feedback (supervised, level 0) | 15 |
| Continuous evaluation: mock interview 2 with feedback (supervised, level 0) | 15 |
| Continuous evaluation: practice log (peer mock interviews and follow-up on feedback) | 5 |
| Final: round (a) CV, GitHub and portfolio screening | 5 |
| Final: round (b) technical, live coding explained aloud | 15 |
| Final: round (c) core-subject questions | 15 |
| Final: round (d) project and Field Work deep-dive | 10 |
| Final: round (e) behavioural round, including communication and conduct | 5 |
| **Total** | **100** |

All final rounds are individual. If the university does not require attendance marks for a course without scheduled classes, the 10 attendance marks are added to the panel interview in proportion. If the university requires a single final examination for this course, the mock interviews and CV review become unmarked preparation and the panel interview carries all examination marks, with the round weights above scaled in proportion. Higher-order share: about 65 of the 90 non-attendance marks are for problem solving, application of concepts to scenarios and defence of design decisions.

### g. Tools, environment and AI-use level

Lab PCs with a plain editor and compilers for C++, Java and Python (internet and AI completion disabled) for the coding round; a whiteboard; GitHub for the practice log and portfolio; a video-call tool for remote industry interviewers; a shared spreadsheet or form for rubric scores. All free.

| Component | AI-use level |
|---|---|
| CV/portfolio review and screening, mock interviews, all panel rounds | 0 (the CV and portfolio must describe the student's own work accurately; AI may be used for proofreading the CV only, and the student must be able to defend every line) |
| Preparation and practice log | AI tools may be used to generate practice questions and explain answers; this is not assessed |

### h. Learning Materials

1. Gayle Laakmann McDowell, *Cracking the Coding Interview*, 6th ed., CareerCup, 2015.
2. Antti Laaksonen, *Guide to Competitive Programming*, 2nd ed., Springer, 2020.
3. Alex Xu, *System Design Interview – An Insider's Guide*, Volume 1, independently published, 2020 (selected chapters, for explaining one's own product's architecture; system design is not a separate round).
4. The text books of the semester 1–6 core courses (CSE-1221, CSE-2321, CSE-2421, CSE-2423, CSE-3631, CSE-3633, CSE-3641, CSE-3635).
5. Department General Viva competency list, sample questions, rubric and industry-interviewer briefing notes (maintained by the viva committee).


---

# Semester 8

## CSE-4805 — Social, Professional and Ethical Issues in Computing

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 8 | 0613 | 2 | 2 | Core, Engineering | None | None |

### What changes

- **Kept:** ethical theories and professional codes (ACM, IEEE, Software Engineering Code), privacy, cyber law (UNCITRAL model law, Bangladesh ICT law, freedom of expression, anonymity, spam), reliability and liability (Therac-25), intellectual property, computer crime, computing and work.
- **Reduced:** the history of computing and sector-impact survey to part of the first lecture; computer crime is merged with cyber law.
- **Added:** data-protection law (Bangladesh's cyber and data-protection legislation in general terms, with the EU GDPR as the reference model clients abroad expect); open-source licences and compliance; AI ethics (bias, transparency, accountability, generative-AI issues); accessibility; sustainability; responsible security disclosure; freelancing and remote-work contracts and conduct. These are the issues graduates meet in their first jobs and client contracts.
- **Method:** every segment is taught through cases, most of them from Bangladesh or from work done for overseas clients, and the examinations are case-based.

### a. Course Rationale

Graduates of this programme handle personal data, ship code under licences, build AI features, and sign contracts with clients in other jurisdictions, often as freelancers with no legal department behind them. Mistakes in these areas harm users and end careers. This course gives students the ethical reasoning, legal awareness and professional habits to recognise such issues early and act well, building on the ethics foundation of UREM-1101 and the professional codes of the computing societies.

### b. Objectives

1. Develop ethical reasoning about computing using established theories and professional codes.
2. Build awareness of the legal duties attached to data, software and online conduct.
3. Prepare students to judge the social impact of AI, accessibility and sustainability choices.
4. Establish professional conduct for employment, freelancing and remote work.

### c. Course Learning Outcomes (CLOs)

| # | CLO Description | Weightage (%) |
|---|---|---|
| CLO1 | Analyse a computing case using ethical theories and the ACM and IEEE codes, and justify a course of action | 30 |
| CLO2 | Identify privacy, data-protection, cyber-law and intellectual-property obligations, including open-source licence duties, for a given software product | 25 |
| CLO3 | Evaluate an AI system or feature for bias, transparency, accountability and generative-AI risks, and propose mitigations | 20 |
| CLO4 | Assess the safety, accessibility, sustainability and security-disclosure responsibilities in a case | 15 |
| CLO5 | Apply professional conduct to employment, freelancing and remote-work situations, including contract terms | 10 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA

| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| CLO1 | PLO8 | C4, A4 | K7 | P4 | – | Case discussion, structured debate | Mid-term, class test |
| CLO2 | PLO6 | C4 | K7 | P5 | – | Lecture, case analysis, licence audit | Mid-term, assignment, SEE |
| CLO3 | PLO6, PLO8 | C5 | K7 | P4 | – | Case study, audit of a deployed AI system | SEE |
| CLO4 | PLO7 | C5 | K7 | P4 | – | Case study | SEE |
| CLO5 | PLO8, PLO11 | C3, A3 | K7 | – | – | Contract reading exercise | SEE |

### e. Course Content

#### Section A (mid-term, 30 marks)

1. **Ethics and professional codes:** technological change and its effects on society (brief); consequentialist, duty-based, virtue and contract ethics, related to the principles of trust, justice and avoiding harm studied in UREM-1101; ACM Code of Ethics (2018), IEEE Code of Ethics, Software Engineering Code; a method for ethical decisions.
2. **Privacy and data protection:** concepts of privacy; privacy risks of databases, tracking and surveillance; data-protection principles; the EU GDPR as reference (lawful basis, consent, data-subject rights, impact assessment, breach notification, cross-border transfer); Bangladesh's cyber-security and data-protection legislation in general terms (the teacher uses the texts in force); privacy by design.
3. **Cyber law, crime and expression:** UNCITRAL model law on electronic commerce; Bangladesh ICT law and its successors; cyber crime (intrusion, malware, scams, identity theft); freedom of expression, offensive speech, censorship, anonymity, spam; responsible and coordinated vulnerability disclosure, bug bounties.

#### Section B Group A (SEE, 20 marks)

4. **Reliability, safety and accountability:** responsibility, liability and accountability; failures such as Therac-25, the Boeing 737 MAX flight-control software and the 2024 CrowdStrike outage; professional duty in safety-critical and high-impact systems.
5. **Intellectual property and open source:** copyright, patents, trade secrets, trademarks; software piracy; fair use; open-source licences (MIT, Apache 2.0, BSD, GPL, LGPL, AGPL), compatibility and compliance, dependency licence audits; ownership questions around AI-generated code.

#### Section B Group B (SEE, 30 marks)

6. **AI ethics:** bias and fairness, transparency and explainability, accountability, privacy in training data; generative-AI issues (copyright of training data and output, deepfakes, misinformation, hallucination, academic integrity, effects on jobs); reference frameworks: UNESCO Recommendation on the Ethics of AI, NIST AI Risk Management Framework, EU AI Act.
7. **Accessibility and sustainability:** disability and WCAG; the digital divide in Bangladesh; energy use of data centres and AI, e-waste, sustainable software practice.
8. **Professional practice and freelancing:** computing and work (automation, monitoring, health); freelancing and remote-work contracts (scope, milestones, payment, IP assignment, NDAs, platform terms), tax and registration duties in general terms; honesty with clients, conflicts of interest, whistle-blowing.

| Week | Topics | CLO |
|---|---|---|
| 1 | Segment 1: technology and society; ethical theories | CLO1 |
| 2 | Segment 1: ACM and IEEE codes; decision method; cases | CLO1 |
| 3 | Segment 2: privacy concepts and risks; privacy by design | CLO2 |
| 4 | Segment 2: GDPR principles; Bangladesh data-protection and cyber-security law; case of a local app | CLO2 |
| 5 | Segment 3: cyber law, cyber crime, expression and anonymity | CLO1, CLO2 |
| 6 | Segment 3: vulnerability disclosure and bug bounties; mid-term revision | CLO4 |
| 7 | Segment 4: responsibility, liability, accountability; Therac-25 | CLO4 |
| 8 | Segment 4: Boeing 737 MAX, CrowdStrike; duty in high-impact systems | CLO4 |
| 9 | Segment 5: copyright, patents, trade secrets, piracy | CLO2 |
| 10 | Segment 5: open-source licences and compliance; licence audit assignment | CLO2 |
| 11 | Segment 6: bias, fairness, transparency, accountability | CLO3 |
| 12 | Segment 6: generative-AI issues; AI frameworks | CLO3 |
| 13 | Segment 7: accessibility and sustainability | CLO4 |
| 14 | Segment 8: computing and work; freelancing and remote contracts | CLO5 |
| 15 | Segment 8: conduct with clients, conflicts of interest, whistle-blowing; course review | CLO1, CLO5 |

### f. Marks Distribution

| Component | Marks |
|---|---|
| Attendance | 10 |
| Class test (5) and licence-audit or privacy-review assignment on the student's own CSE-4800 or CSE-3644 project (5) | 10 |
| Mid-term examination (Section A, case-based) | 30 |
| Semester-end examination (Section B: Group A 20, Group B 30, case-based) | 50 |
| **Total** | **100** |

Higher-order share: at least 65 of the 90 marks require analysis or evaluation of cases; recall at most 15.

### g. Tools, environment and AI-use level

No special software. Licence scanning with a free tool (for example the GitHub dependency graph or a licence checker); WAVE or axe for an accessibility check.

| Component | AI-use level |
|---|---|
| Assignment | 1 (AI may explain concepts; the analysis is the student's own and any use is disclosed) |
| Class test, mid-term, SEE | 0 |

### h. Learning Materials

**Text books**
1. Sara Baase and Timothy M. Henry, *A Gift of Fire: Social, Legal, and Ethical Issues for Computing Technology*, 5th ed., Pearson, 2018.
2. Michael J. Quinn, *Ethics for the Information Age*, 8th ed., Pearson, 2020.

**Reference books**
1. George W. Reynolds, *Ethics in Information Technology*, 6th ed., Cengage, 2019.
2. Joseph Migga Kizza, *Ethics in Computing: A Concise Module*, Springer, 2016.

**Official documents**
ACM Code of Ethics and Professional Conduct (2018); IEEE Code of Ethics; Regulation (EU) 2016/679 (GDPR); the Bangladesh cyber-security and data-protection laws in force (official gazette texts); UNESCO Recommendation on the Ethics of Artificial Intelligence (2021); NIST AI Risk Management Framework 1.0 (2023); W3C WCAG 2.2; Open Source Initiative licence texts and choosealicense.com.


---

# Optional courses

## CSE-4849 — Software Quality Assurance

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 7 (Option 1, Software and Cloud bundle; may also be offered in 8) | 0613 | 3 | 3 | Optional, Engineering | CSE-3641 (Software Engineering) (proposed; the current syllabus gives none) | CSE-4850 (Software Quality Assurance Lab) |

### What changes

- **New synopsis:** the course is on the optional list but the current syllabus has no synopsis. This one is written in full.
- **Content:** quality concepts, the test process, static testing, test design techniques, test levels and types, test automation (unit, API, UI/end-to-end with Playwright or Cypress), performance testing (k6 or JMeter), security and accessibility testing basics, CI quality gates, test planning, metrics and defect management, testing AI-enabled features, and QA careers.
- **Alignment:** terminology and the core topics follow the ISTQB Certified Tester Foundation Level syllabus (v4.0) where natural, so students can sit the certificate if they wish; no certificate is required.
- **Why:** QA and test-automation roles are a large and steady entry route in the Bangladeshi outsourcing industry, and every developer is expected to test well. CSE-3641/3642 give the basics; this course gives depth.

### a. Course Rationale

Software firms in Bangladesh deliver to clients who judge them by defects found after release. Testing is therefore a profession in its own right, and test automation engineers are in demand. This course teaches how to decide what to test, how to design tests that find defects efficiently, how to automate them at the right level, how to measure non-functional quality and how to manage testing in a team, including testing of AI-enabled features whose output is not deterministic.

### b. Objectives

1. Build a sound understanding of quality and the test process, using standard terminology.
2. Develop skill in systematic test design.
3. Teach test automation strategy across levels and the use of current tools.
4. Introduce non-functional testing, quality gates, test management and the testing of AI features.

### c. Course Learning Outcomes (CLOs)

| # | CLO Description | Weightage (%) |
|---|---|---|
| CLO1 | Explain quality models, the test process, test levels and test types using standard (ISTQB) terminology | 15 |
| CLO2 | Design test cases for a specification or code using black-box, white-box and experience-based techniques, and measure coverage | 30 |
| CLO3 | Plan an automation strategy across unit, API and UI levels and choose suitable tools and patterns | 20 |
| CLO4 | Analyse performance, security and accessibility test results and quality-gate data to judge release readiness | 20 |
| CLO5 | Prepare a risk-based test plan, defect reports and test metrics, including for an AI-enabled feature | 15 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA

| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| CLO1 | PLO1 | C2 | K4 | – | – | Lecture, quiz | Class test, mid-term |
| CLO2 | PLO3 | C6 | K5 | P1, P3 | – | Worked examples, test-design exercises | Mid-term, SEE |
| CLO3 | PLO5 | C5 | K6 | P2 | A1 | Lecture with tool demonstrations | SEE |
| CLO4 | PLO4 | C4 | K6 | P3 | A4 | Case analysis of real reports | SEE |
| CLO5 | PLO11 | C5 | K6, K7 | P2, P6 | A2 | Planning workshop | Assignment, SEE |

### e. Course Content

#### Section A (mid-term, 30 marks)

1. **Quality and testing fundamentals:** quality and ISO/IEC 25010; cost of quality; QA, QC and testing; errors, defects and failures; testing principles; the test process (planning, monitoring, analysis, design, implementation, execution, completion); testing in Agile teams, testing quadrants, shift-left.
2. **Static testing:** review types (informal, walkthrough, technical review, inspection); static analysis with linters and SonarQube; complexity and smells; static application security testing.
3. **Test design techniques:** equivalence partitioning, boundary value analysis, decision tables, state transition, pairwise; statement and branch coverage, MC/DC overview, mutation testing; error guessing, exploratory testing, checklists.

#### Section B Group A (SEE, 20 marks)

4. **Test levels and types:** unit, integration, system and acceptance testing; functional and non-functional; regression and smoke; test doubles; contract testing; test pyramid; test data management and environments.
5. **Test automation:** when to automate and its return; unit (Jest, pytest); API (Postman/Newman, pytest with requests, Supertest); UI and end-to-end (Playwright or Cypress); page object model; flaky tests; BDD with Gherkin; visual regression in brief.

#### Section B Group B (SEE, 30 marks)

6. **Non-functional testing:** load, stress, soak and spike tests with k6 or JMeter; latency percentiles, throughput, error rate, finding bottlenecks; security testing basics with OWASP ZAP; accessibility testing with axe; compatibility and usability.
7. **Quality gates and test management:** CI pipelines and quality gates (coverage, static analysis, security scans); test plans (ISO/IEC/IEEE 29119-3), risk-based testing, estimation, entry and exit criteria; metrics (defect density, escape rate, defect removal efficiency); defect life cycle, severity and priority, writing defect reports; test-management tools.
8. **Testing AI-enabled features and QA careers:** non-deterministic output, evaluation sets and rubrics, regression for prompts and models, robustness, bias and prompt-injection tests, production monitoring; using AI to generate tests and its risks; QA roles (manual tester, SDET, automation, performance engineer) and certification paths.

| Week | Topics | CLO |
|---|---|---|
| 1 | Segment 1: quality, ISO 25010, cost of quality, errors/defects/failures | CLO1 |
| 2 | Segment 1: test process, Agile testing, QA roles | CLO1 |
| 3 | Segment 2: reviews and static analysis | CLO1, CLO4 |
| 4 | Segment 3: equivalence partitioning, boundary values, decision tables | CLO2 |
| 5 | Segment 3: state transition, pairwise; exploratory testing | CLO2 |
| 6 | Segment 3: statement and branch coverage, mutation testing; mid-term revision | CLO2 |
| 7 | Segment 4: test levels, test doubles, contract tests | CLO2, CLO3 |
| 8 | Segment 4: regression, test pyramid, test data | CLO3 |
| 9 | Segment 5: automation strategy; unit and API automation | CLO3 |
| 10 | Segment 5: Playwright or Cypress, page objects, flaky tests, BDD | CLO3 |
| 11 | Segment 6: performance testing and analysis | CLO4 |
| 12 | Segment 6: security and accessibility testing | CLO4 |
| 13 | Segment 7: quality gates in CI; test plans and risk-based testing | CLO4, CLO5 |
| 14 | Segment 7: metrics and defect management | CLO5 |
| 15 | Segment 8: testing AI-enabled features; AI in testing; QA careers | CLO5 |

### f. Marks Distribution

| Component | Marks |
|---|---|
| Attendance | 10 |
| Class test (test design, 5) and risk-based test plan assignment (5) | 10 |
| Mid-term examination (Section A) | 30 |
| Semester-end examination (Section B: Group A 20, Group B 30) | 50 |
| **Total** | **100** |

Higher-order share: at least 65 of the 90 marks require designing tests, analysing results or planning; recall (terminology) at most 15.

### g. Tools, environment and AI-use level

Demonstrations use Jest or pytest, Postman/Newman, Playwright or Cypress, k6 or JMeter, OWASP ZAP, axe, SonarQube Community or SonarCloud, GitHub Actions, Jira or GitHub Issues. All free.

| Component | AI-use level |
|---|---|
| Test plan assignment | 2 (disclosed; the student defends every test case and risk rating) |
| Class test, mid-term, SEE | 0 |

### h. Learning Materials

**Text books**
1. Paul Ammann and Jeff Offutt, *Introduction to Software Testing*, 2nd ed., Cambridge University Press, 2016.
2. ISTQB, *Certified Tester Foundation Level Syllabus*, version 4.0, 2023 (free).

**Reference books**
1. Glenford J. Myers, Corey Sandler and Tom Badgett, *The Art of Software Testing*, 3rd ed., Wiley, 2011.
2. Lee Copeland, *A Practitioner's Guide to Software Test Design*, Artech House, 2004.
3. Lisa Crispin and Janet Gregory, *Agile Testing*, Addison-Wesley, 2009.

**Official documentation**
Playwright, Cypress, k6, Apache JMeter, OWASP ZAP, axe-core, SonarQube and GitHub Actions documentation; ISO/IEC 25010 overview; OWASP Top 10 for LLM Applications.

## CSE-4850 — Software Quality Assurance Lab

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 7 (Option 1 Lab, Software and Cloud bundle; may also be offered in 8) | 0613 | 1 | 2 | Optional, Engineering (lab) | CSE-3642 (Software Engineering Lab) (proposed; the current syllabus gives none) | CSE-4849 (Software Quality Assurance) |

### What changes

- **New synopsis:** the course is on the optional list without a synopsis. This one is written in full.
- **Approach:** students test one existing application end to end, as a QA engineer joining a project would: test plan, exploratory testing, automated suites at unit, API and UI levels, a performance test, security and accessibility checks, a CI pipeline with quality gates, defect reports and a test summary. Ends with an individual viva.
- **Why:** employers hiring QA automation engineers ask for evidence of exactly these artefacts on a real system; a portfolio repository from this lab provides it.

### a. Course Rationale

Testing skill is built by testing real software, with its incomplete documentation, awkward set-up and real defects. In this lab, small teams take an existing open-source or department application and bring it under test: they plan, explore, design and automate tests at each level, measure performance, and wire everything into a pipeline that blocks bad changes. Each student owns one automated suite and defends it individually.

### b. Objectives

1. Give practice in planning and designing tests for a real application.
2. Build skill with current automation tools at unit, API and UI levels.
3. Give experience of performance, security and accessibility testing.
4. Teach students to integrate tests into CI with quality gates and to report results.

### c. Course Learning Outcomes (CLOs)

| # | CLO Description | Weightage (%) |
|---|---|---|
| CLO1 | Prepare a risk-based test plan for an existing application | 15 |
| CLO2 | Design and automate tests at unit, API and UI/end-to-end levels with maintainable structure | 35 |
| CLO3 | Execute and interpret performance, security and accessibility tests | 20 |
| CLO4 | Build a CI pipeline that runs the suites and enforces quality gates | 20 |
| CLO5 | Write clear defect reports and a test summary report, and explain one's own work in a viva | 10 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA

| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| CLO1 | PLO11 | C5 | K6 | P2 | A2 | Planning workshop | Test plan |
| CLO2 | PLO5 | C6, P5 | K6 | P1 | A1 | Demonstration, guided lab | Weekly lab, practical tests, final suite |
| CLO3 | PLO4 | C4, P4 | K6 | P3 | A4 | Guided lab | Weekly lab, final report |
| CLO4 | PLO5 | C5, P5 | K6 | P2 | A1 | Guided pipeline build | Final pipeline |
| CLO5 | PLO10 | A3 | – | – | A2 | Defect-report review | Defect reports, viva |

### e. Course Content

**System under test (SUT):** one per team of 2–3, chosen from a department-approved list: a department application, an open-source web application with an API and active maintainers, or a reference application such as the RealWorld ("Conduit") app; OWASP Juice Shop is used only for the security week. Each student owns one automated suite (API or UI) and contributes to the others.

| Week | Lab work | Deliverable or check | CLO |
|---|---|---|---|
| 1 | Choose SUT; run it locally with Docker; read its docs and code layout; test repository created | SUT running; repository | CLO1 |
| 2 | Exploratory testing with charters; first defect reports with steps, expected and actual results, evidence | Session notes; defect reports | CLO5 |
| 3 | Risk-based test plan: scope, risks, levels, environments, entry and exit criteria | Test plan v1 | CLO1 |
| 4 | Test design on one feature: equivalence partitions, boundaries, decision tables, state transitions | Test-design sheet | CLO2 |
| 5 | Unit tests on SUT modules (Jest or pytest); coverage; a short mutation-testing run (Stryker or mutmut) | Unit suite; coverage report | CLO2 |
| 6 | API tests: Postman/Newman or pytest with requests; schema checks; negative and authorisation tests | API suite | CLO2 |
| 7 | **Supervised practical test 1** (level 0, 90 min): design and automate API tests for a given endpoint specification | Test result | CLO2 |
| 8 | UI/end-to-end tests with Playwright (or Cypress): locators, assertions, fixtures, page object model | UI suite started | CLO2 |
| 9 | UI tests continued: test data, stored authentication, cross-browser runs, traces; analysing a flaky test | UI suite | CLO2 |
| 10 | Performance testing with k6 (or JMeter): scenarios, thresholds, load and stress runs; reading latency percentiles | k6 scripts and results | CLO3 |
| 11 | Security baseline scan with OWASP ZAP (Juice Shop and the SUT); accessibility checks with axe in Playwright | Findings report | CLO3 |
| 12 | GitHub Actions pipeline running all suites; quality gates: coverage threshold, SonarCloud gate, k6 thresholds; published test reports | Green pipeline with gates | CLO4 |
| 13 | **Supervised practical test 2** (level 0, 90 min): write an end-to-end test for a given flow and add it to the pipeline | Test result | CLO2, CLO4 |
| 14 | Test completion: metrics, defect analysis, test summary report; optional upstream issue or fix to the open-source project | Test summary report | CLO5 |
| 15 | Final demonstration of suites and pipeline; **individual viva** | Final evaluation | All |

**Minimum for a pass:** a working automated suite at the student's owned level running in CI, three well-written defect reports and a test plan. Stretch: contract tests, visual regression, testing an LLM-backed feature with an evaluation set.

### f. Marks Distribution

| Component | Marks |
|---|---|
| Attendance | 10 |
| Continuous evaluation: weekly lab work in Git | 15 |
| Continuous evaluation: supervised practical tests 1 and 2 (10 + 10) | 20 |
| Continuous evaluation: defect reports and test plan | 5 |
| Final: automated suites and CI pipeline with quality gates | 20 |
| Final: performance, security and accessibility findings and test summary report | 10 |
| Final: individual viva | 20 |
| **Total** | **100** |

Higher-order share: about 85 of the 90 non-attendance marks.

### g. Tools, environment and AI-use level

Docker, Git and GitHub, Jest or pytest, Stryker or mutmut, Postman/Newman, Playwright or Cypress, k6 or Apache JMeter, OWASP ZAP, axe-core, SonarCloud free tier, GitHub Actions. All free; lab PCs need 8 GB RAM to run the SUT in Docker.

| Component | AI-use level |
|---|---|
| Weekly lab work and final suites | 2 (AI-generated tests are marked as such and must be reviewed, run and justified; tests that assert nothing useful lose marks) |
| Supervised practical tests, viva | 0 |

### h. Learning Materials

**Text books**
1. Paul Ammann and Jeff Offutt, *Introduction to Software Testing*, 2nd ed., Cambridge University Press, 2016.
2. ISTQB, *Certified Tester Foundation Level Syllabus*, version 4.0, 2023 (free).

**Reference books**
1. Lisa Crispin and Janet Gregory, *Agile Testing*, Addison-Wesley, 2009.
2. Vladimir Khorikov, *Unit Testing Principles, Practices, and Patterns*, Manning, 2020.

**Official documentation**
Playwright, Cypress, Postman/Newman, k6, Apache JMeter, OWASP ZAP, OWASP Juice Shop, axe-core, SonarCloud and GitHub Actions documentation; RealWorld example-app specification.

## CSE-4819 — Special Topic on Computer Science and Engineering

**Topic for this plan: Cloud Computing and DevOps**

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 8 (optional; may also run in 7) | 0619 | 3 | 3 | Optional | None listed (recommended: CSE-3631 Operating Systems, CSE-3633 Computer Networks) | CSE-4820 (Special Topic on Computer Science and Engineering Lab) |

### What changes
- **New synopsis:** the current syllabus lists this optional title with no content. The title is deliberately open; this plan fixes the topic as **Cloud Computing and DevOps** for the Software and Cloud and the Networks and Reliable Systems bundles (plan section 4). The department may approve a different topic under the same code in future; a new topic needs its own synopsis.
- **Builds on, does not repeat:** containers (CSE-3532, CSE-3632), CI/CD (CSE-3641/3642), cloud deployment of the team product (CSE-3644) and cloud networking (CSE-3634). This course takes those to production level: infrastructure as code, Kubernetes, observability, reliability and cost. The plan lists this course as where cloud deployment is extended (section 3).
- **Provider-neutral:** concepts are taught without tying them to one vendor; one provider (AWS, through the department's AWS Academy membership or sandbox accounts) is used for practice. Content overlaps the AWS Certified Cloud Practitioner and Solutions Architect – Associate syllabi where natural; no certificate is required.
- **Recommended prerequisites added** as advice only (not enforced), because the course assumes Linux, networking and container basics.

### a. Course Rationale
Most new software runs in the cloud and is delivered by automated pipelines. Employers hiring for DevOps, cloud, platform and back-end roles expect graduates to design a cloud architecture, write infrastructure as code, run containers on Kubernetes, ship through CI/CD and watch the system in production. This course teaches those practices on top of the fundamentals students already have, with attention to the things that go wrong in real deployments: misconfigured access, missing monitoring, unplanned failures and surprise bills.

### b. Objectives
1. Explain cloud service and deployment models and the virtualisation underneath them.
2. Design cloud architectures from core services for stated requirements.
3. Automate infrastructure and deployments with infrastructure as code, Kubernetes and CI/CD.
4. Operate a system through observability, reliability targets and cost control, under the shared-responsibility model.

### c. Course Learning Outcomes (CLOs)
| # | CLO Description | Weightage (%) |
|---|---|---|
| 1 | Compare cloud service and deployment models and their virtualisation and container foundations, and apply the shared-responsibility model | 15 |
| 2 | Design a cloud architecture for a multi-tier application from compute, storage, VPC networking, IAM and managed data services, and justify the choices | 25 |
| 3 | Write and analyse Terraform configurations and Kubernetes manifests for deployment, scaling and updates | 25 |
| 4 | Design CI/CD pipelines with suitable release strategies, and specify metrics, logs, traces and alerts for a service | 20 |
| 5 | Evaluate the reliability, cost and security of a cloud deployment using SLOs, error budgets, FinOps practices and security posture checks | 15 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA
| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| 1 | PLO1 | C4 | K3, K4 | – | – | Lecture, provider console walk-through | Quiz, mid-term |
| 2 | PLO3 | C6 | K5, K6 | P1, P2 | A1 | Architecture design studio, review of reference architectures | Design assignment, mid-term, SEE |
| 3 | PLO5 | C4 | K6 | P1 | A1 | Code reading of IaC and manifests, live demos | Mid-term, SEE |
| 4 | PLO3, PLO5 | C5 | K5, K6 | P2 | – | Pipeline and dashboard case studies | SEE |
| 5 | PLO6, PLO7, PLO11 | C5 | K6, K7 | P2, P6 | A4 | Incident and bill case studies | SEE, assignment |

### e. Course Content

**Section A (mid-term, 30 marks; weeks 1–6)**
1. *Cloud concepts and foundations:* NIST definition; IaaS, PaaS, SaaS and FaaS; public, private, hybrid and multi-cloud; regions and availability zones; cloud economics; shared-responsibility model; hypervisors, containers, OCI images and registries recalled from CSE-3631/3632.
2. *Compute and storage:* virtual machines, instance families, images, auto-scaling groups; container services; serverless functions and their limits; block, file and object storage, consistency and storage classes, snapshots and backups; CDNs.
3. *Networking and identity:* VPC, subnets, route tables, internet and NAT gateways, security groups and network ACLs; L4 and L7 load balancers; managed DNS; IAM users, roles, policies, least privilege, federation; key management and secrets services.

**Section B (SEE, 50 marks; weeks 7–15)**
Group A (20 marks)
4. *Managed data and event-driven services:* managed relational databases, read replicas and failover; managed NoSQL and caches; queues and pub/sub; event-driven and serverless architecture patterns.
5. *Infrastructure as code and CI/CD:* declarative IaC, Terraform providers, resources, state, modules, plan and apply, drift, GitOps idea; pipeline stages, artefacts and registries, environments, blue-green and canary releases, feature flags, rollback; GitHub Actions as the example.

Group B (30 marks)
6. *Kubernetes:* architecture (control plane, nodes, kubelet), pods, deployments, services, ingress, ConfigMaps and Secrets, namespaces; probes, requests and limits, horizontal pod autoscaling, rolling updates; Helm; managed Kubernetes.
7. *Observability:* metrics, logs and traces; Prometheus data model and PromQL, Grafana dashboards, alerting rules; OpenTelemetry; structured logging.
8. *Reliability, cost and security:* SLIs, SLOs, SLAs and error budgets; multi-AZ high availability, backup and disaster recovery (RPO, RTO); pricing models (on-demand, reserved/savings plans, spot), tagging and cost allocation, right-sizing, data-egress cost, FinOps basics, energy and carbon; cloud security: misconfiguration, IAM review, posture management, image scanning; well-architected framework reviews.

| Week | Topics | CLO |
|---|---|---|
| 1 | Cloud definition, service and deployment models, regions and AZs, economics, shared responsibility | 1 |
| 2 | Virtualisation and containers in the cloud; images and registries | 1 |
| 3 | Compute: VMs, auto-scaling, container services, serverless | 2 |
| 4 | Storage: block, file, object, storage classes, backup; CDN | 2 |
| 5 | VPC networking, security groups, load balancers, DNS | 2 |
| 6 | IAM, least privilege, federation, key and secret management | 2, 5 |
| 7 | Managed databases, replicas, caches | 2 |
| 8 | Queues, pub/sub, event-driven and serverless patterns | 2 |
| 9 | Infrastructure as code with Terraform | 3 |
| 10 | CI/CD pipelines and release strategies | 4 |
| 11 | Kubernetes architecture and core objects | 3 |
| 12 | Kubernetes operations: probes, limits, autoscaling, rolling updates, Helm | 3 |
| 13 | Observability: Prometheus, Grafana, OpenTelemetry, alerting | 4 |
| 14 | SLOs and error budgets, multi-AZ HA, backup and DR; FinOps and cost | 5 |
| 15 | Cloud security posture; well-architected review of a case system; review | 5 |

Every passing student must be able to draw and justify a VPC layout for a three-tier app, read a Terraform plan and a Kubernetes deployment, describe a canary release, and state an SLO with its error budget. Stretch work: multi-cloud comparison, service mesh concepts, policy as code.

### f. Marks Distribution
| Bloom level | Attendance (10) | Class test / assignment (10) | Mid-term (30) | SEE (50) | Total |
|---|---|---|---|---|---|
| Remember / Understand | – | 1 | 6 | 8 | 15 |
| Apply | – | 3 | 12 | 16 | 31 |
| Analyse | – | 2 | 7 | 14 | 23 |
| Evaluate / Create (design) | – | 4 | 5 | 12 | 21 |
| Affective (responding) | 10 | – | – | – | 10 |
| **Total** | **10** | **10** | **30** | **50** | **100** |

Higher-order (apply and above) marks: 75 of 90 written marks (83%); recall 15 of 90 (17%).

### g. Tools, environment and AI-use level
One provider for practice: AWS through AWS Academy (free to member institutions) or department sandbox accounts, so no student needs a payment card. Local alternatives: LocalStack, minikube or kind, Terraform, Docker, Prometheus and Grafana. All local tools are free.

| Component | AI-use level |
|---|---|
| Quizzes, class tests, mid-term, SEE | 0 |
| Architecture design assignment | 2 (disclosed; the student defends the design orally) |

### h. Learning Materials
**Text books**
1. Thomas Erl, Eric Barceló Monroy, *Cloud Computing: Concepts, Technology, Security, and Architecture*, 2nd ed., Pearson, 2023.
2. Brendan Burns, Joe Beda, Kelsey Hightower, Lachlan Evenson, *Kubernetes: Up and Running*, 3rd ed., O'Reilly, 2022.

**Reference books**
1. Yevgeniy Brikman, *Terraform: Up and Running*, 3rd ed., O'Reilly, 2022.
2. Gene Kim, Jez Humble, Patrick Debois, John Willis, Nicole Forsgren, *The DevOps Handbook*, 2nd ed., IT Revolution, 2021.
3. Betsy Beyer, Chris Jones, Jennifer Petoff, Niall Richard Murphy (eds.), *Site Reliability Engineering*, O'Reilly, 2016 (free at sre.google).
4. J. R. Storment, Mike Fuller, *Cloud FinOps*, 2nd ed., O'Reilly, 2023.

**Official documentation**
- NIST SP 800-145 (definition of cloud computing); AWS Well-Architected Framework and AWS documentation; Kubernetes documentation; Terraform documentation; Prometheus and OpenTelemetry documentation.

## CSE-4820 — Special Topic on Computer Science and Engineering Lab

**Topic for this plan: Cloud Computing and DevOps**

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 8 (optional; may also run in 7) | 0619 | 1 | 2 | Optional | None listed (recommended: CSE-3632 Operating Systems Lab, CSE-3634 Computer Networks Lab) | CSE-4819 (Special Topic on Computer Science and Engineering) |

### What changes
- **New synopsis:** the current syllabus has no content for this lab. It is the practical half of CSE-4819 under the topic fixed in this plan (Cloud Computing and DevOps). A future topic approved by the department needs its own lab synopsis.
- **Content:** Linux administration refresher, Docker Compose, deploying a three-tier application to the cloud, Terraform, Kubernetes, a GitHub Actions pipeline, a monitoring dashboard, and a cost and reliability review of the team's own deployment.
- **Access without payment cards:** most students in Bangladesh cannot open a cloud account that needs an international card. All cloud work runs on AWS Academy Learner Lab or department sandbox accounts; every exercise also has a local path (LocalStack, kind or minikube) that is marked the same.
- **Builds on:** the team product from CSE-3644 may be the project application, so students operate something they built.

### a. Course Rationale
Cloud and DevOps skills are learnt by provisioning, deploying, breaking and repairing real systems. In this lab students turn a working application into a production-style deployment: infrastructure written as code, containers on Kubernetes, an automated pipeline, dashboards and alerts, and a written account of what it costs and how it fails. These are the tasks of a junior DevOps, cloud or platform engineer.

### b. Objectives
1. Administer Linux hosts and run multi-container applications.
2. Provision and destroy cloud infrastructure from code with least privilege.
3. Deploy, scale and update applications on Kubernetes through a CI/CD pipeline.
4. Monitor a deployment and review its cost and reliability.

### c. Course Learning Outcomes (CLOs)
| # | CLO Description | Weightage (%) |
|---|---|---|
| 1 | Administer a Linux host (users, services, SSH keys, firewall, logs) and run a three-tier application with Docker Compose | 15 |
| 2 | Provision cloud networking, compute and a managed database with Terraform under least-privilege IAM, and destroy them cleanly | 25 |
| 3 | Deploy, scale and update an application on Kubernetes with probes, resource limits, autoscaling and rollback | 20 |
| 4 | Build a CI/CD pipeline and a monitoring dashboard with at least one meaningful alert | 20 |
| 5 | Review the cost and reliability of the team deployment against stated SLOs, document it, and defend own work in a viva | 20 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA
| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| 1 | PLO5 | C3, P4 | K6 | – | A1 | Guided exercises | Weekly lab |
| 2 | PLO3, PLO5 | C4, P4 | K5, K6 | P1, P2 | A1 | Incremental Terraform labs | Weekly lab, practical test |
| 3 | PLO5 | C4, P4 | K6 | P1 | A1, A5 | Guided cluster labs with load tests | Weekly lab, project |
| 4 | PLO3, PLO5 | C5, P4 | K5, K6 | P1, P3 | A1 | Pipeline and dashboard labs | Project |
| 5 | PLO4, PLO10, PLO11 | C5, A3 | K6, K7 | P2, P6 | A2, A4 | Team review with failure test and cost estimate | Report, viva |

### e. Course Content
| Week | Lab work | Deliverable or check | CLO |
|---|---|---|---|
| 1 | Linux administration refresher: users and groups, `systemd` units, package management, SSH keys, `ufw`, `journalctl`; Git repository | Hardened VM checklist | 1 |
| 2 | Docker Compose: front end behind Nginx, API, PostgreSQL; networks, volumes, health checks, environment files | `compose.yaml` running locally | 1 |
| 3 | Cloud orientation on Learner Lab or sandbox (or LocalStack): IAM role with least privilege, MFA, CLI set-up, budget alarm | IAM policy and budget screenshot | 2 |
| 4 | Manual three-tier deployment: VM in a public subnet with Nginx and the API, managed PostgreSQL in a private subnet, security groups | Running app URL, architecture diagram | 2 |
| 5 | Terraform I: VPC, subnets, security groups, VM; `plan`, `apply`, `destroy`; remote state | Terraform code | 2 |
| 6 | Terraform II: variables, outputs, modules; rebuild the week-4 deployment from code, destroy and recreate | Reproducible deployment | 2 |
| 7 | **Supervised practical test** (fix a broken Terraform and Compose set-up; answer questions on the plan output; no AI) | Lab test, 20 marks | 1, 2 |
| 8 | Kubernetes I on kind or minikube: Deployments, Services, ConfigMaps, Secrets for the application | Manifests in repo | 3 |
| 9 | Kubernetes II: Ingress, readiness and liveness probes, requests and limits, HPA under load (k6 or `hey`), rolling update and rollback | Load-test result, rollback log | 3 |
| 10 | CI/CD with GitHub Actions: test, build image, push to GHCR, deploy to the cluster; a canary or blue-green release | Green pipeline, release record | 4 |
| 11 | Monitoring: Prometheus and Grafana via Helm; application metrics; an alert rule; logs with Loki (optional) | Dashboard and alert firing | 4 |
| 12 | Project (teams of 2–3): choose the CSE-3644 product or a provided app; target architecture; SLIs and SLOs | Design document | 5 |
| 13 | Project: Terraform, manifests, pipeline and dashboard for the project app | Working deployment | 2–4 |
| 14 | Cost and reliability review: monthly cost estimate with the provider's pricing calculator, right-sizing, a failure test (kill a pod or instance) measured against the SLO | Review document | 5 |
| 15 | Project demonstration, **individual viva**, and teardown check (no resources left running) | Demo, viva, teardown evidence | 1–5 |

Every passing student must complete weeks 2, 5–6 and 8–10 on at least the local path. Stretch work: GitOps with Argo CD, policy checks with OPA or Checkov, multi-AZ database failover.

### f. Marks Distribution
| Component | Marks |
|---|---|
| Attendance | 10 |
| Weekly lab work (Git repository) | 20 |
| Supervised practical test (week 7) | 20 |
| Project: deployment, IaC, pipeline, dashboard, cost and reliability review | 35 |
| Individual viva | 15 |
| **Total** | **100** |

Continuous evaluation = 20 + 20 = 40; final project = 35 + 15 = 50. About 85% of marks are apply and above.

### g. Tools, environment and AI-use level
Ubuntu, Docker and Docker Compose, Terraform, kubectl, kind or minikube, Helm, Prometheus, Grafana, k6, GitHub Actions and GHCR (free for public repositories and with the GitHub Student Developer Pack), LocalStack. Cloud: AWS Academy Learner Lab (no payment card needed) or department sandbox accounts with a spending cap. Lab PCs need 16 GB RAM for a local Kubernetes cluster; with 8 GB, students share one cluster per pair.

| Component | AI-use level |
|---|---|
| Weekly lab work | 2 (logged; student explains every resource and manifest) |
| Supervised practical test | 0 |
| Project | 2 |
| Viva | 0 |

### h. Learning Materials
**Text books**
1. Yevgeniy Brikman, *Terraform: Up and Running*, 3rd ed., O'Reilly, 2022.
2. Brendan Burns, Joe Beda, Kelsey Hightower, Lachlan Evenson, *Kubernetes: Up and Running*, 3rd ed., O'Reilly, 2022.

**Reference books**
1. Betsy Beyer, Niall Richard Murphy, David K. Rensin, Kent Kawahara, Stephen Thorne (eds.), *The Site Reliability Workbook*, O'Reilly, 2018 (free at sre.google).

**Official documentation**
- Docker Compose, Terraform, Kubernetes, Helm, Prometheus, Grafana and GitHub Actions documentation; AWS Academy Learner Lab guide; LocalStack documentation.

## CSE-4845 — Distributed Database

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 8 (optional; may also run in 7) | 0612 | 3 | 3 | Optional | CSE-2423 (Database Management Systems) | CSE-4846 (Distributed Database Lab) |

**Co-requisite correction:** the current synopsis gives CSE-2424 (Database Lab) as co-requisite. CSE-2424 is a semester-4 course and cannot be taken alongside an optional course in the final year. The co-requisite is CSE-4846; CSE-2424 is already the lab's prerequisite.

### What changes
- **Kept:** the classical distributed-database core of the current synopsis and Özsu & Valduriez as a text: distributed DBMS architecture, fragmentation and allocation, distributed query processing, distributed transactions and two-phase commit, concurrency control, reliability, and data warehousing.
- **Reduced:** fragmentation and allocation from three weeks to one and a half; data-integration methods to one class; parallel, object and multidatabase systems to a mention. These remain sound but no longer describe how most distributed data is stored.
- **Added:** partitioning and sharding with rebalancing; replication models and replication lag; consistency models with CAP and PACELC; clocks and ordering; sagas alongside 2PC; consensus (Raft at concept level); NoSQL and NewSQL systems; caching patterns; event streaming with Kafka and change data capture; scaling PostgreSQL in practice. The current CLOs and content headings ("Introduction", "Query Management") give no detail; this version names concrete topics.
- **Main text:** Kleppmann's *Designing Data-Intensive Applications*, the standard reference for this material in industry, alongside Özsu & Valduriez (now 4th edition).
- **Plan links:** carries the SQL/NoSQL/caching skill from CSE-2423/2424 and the system-design skill from CSE-3641 (plan section 3) into the Software and Cloud bundle.

### a. Course Rationale
Any service with more than a handful of users spreads its data across machines: replicas for availability, shards for scale, caches for speed, and event streams to connect services. Each choice trades consistency, latency and availability, and each fails in its own ways. Back-end, data and platform engineers are hired to make these trade-offs well. The course teaches the principles of distributed data from the classical distributed-database theory through to the systems in use today, and asks students to reason about failure as well as normal operation.

### b. Objectives
1. Design how data is distributed across nodes for a given workload.
2. Choose replication and consistency guarantees that fit stated requirements.
3. Explain and analyse distributed transaction and consensus protocols under failure.
4. Select and combine SQL, NoSQL, NewSQL, streaming and warehousing technologies in a system design.

### c. Course Learning Outcomes (CLOs)
| # | CLO Description | Weightage (%) |
|---|---|---|
| 1 | Analyse distributed database architectures and design fragmentation, allocation and partitioning schemes for a workload | 20 |
| 2 | Evaluate replication strategies and consistency models (including quorums, CAP and PACELC) against given requirements | 25 |
| 3 | Apply distributed transaction and consensus protocols (2PC, sagas, Raft) and analyse their behaviour under node and network failure | 25 |
| 4 | Analyse distributed query strategies (localisation, semijoins, data shipping) to minimise data transfer | 10 |
| 5 | Select and justify NoSQL, NewSQL, streaming, warehousing and PostgreSQL-scaling techniques for a system design | 20 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA
| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| 1 | PLO3 | C5 | K4, K5 | P1, P2 | – | Design exercises on sample schemas and workloads | Class test, mid-term |
| 2 | PLO2 | C5 | K4 | P1, P3 | – | Scenario analysis (anomaly timelines) | Mid-term, SEE |
| 3 | PLO2 | C4 | K3, K4 | P1, P3 | – | Protocol walk-throughs with failure injection on paper | SEE |
| 4 | PLO2 | C4 | K2, K4 | P1 | – | Worked cost problems | SEE |
| 5 | PLO3, PLO12 | C6 | K5, K8 | P1, P2, P7 | – | System-design case studies, reading of engineering blogs and papers | SEE, design assignment |

### e. Course Content

**Section A (mid-term, 30 marks; weeks 1–6)**
1. *Foundations and architecture:* reliability, scalability and maintainability; shared-memory, shared-disk and shared-nothing architectures; client–server, peer-to-peer, federated and multidatabase systems; data integration in one class; what goes wrong in distributed systems (partial failure, unreliable networks, unreliable clocks).
2. *Distribution design:* horizontal, vertical and hybrid fragmentation and their correctness rules; allocation and its cost model; partitioning by key range and by hash, secondary indexes, rebalancing, request routing, hot spots.
3. *Replication:* single-leader, multi-leader and leaderless replication; synchronous and asynchronous; replication lag and read-your-writes and monotonic-read guarantees; quorums (N, R, W); conflict resolution (last-writer-wins, CRDTs in outline); PostgreSQL streaming and logical replication as the worked example.

**Section B (SEE, 50 marks; weeks 7–15)**
Group A (20 marks)
4. *Consistency, time and ordering:* linearisability, sequential, causal and eventual consistency; CAP and PACELC; physical clocks and their limits; Lamport and vector clocks; total-order broadcast.
5. *Distributed transactions and consensus:* isolation levels and snapshot isolation; distributed concurrency control (two-phase locking, timestamp ordering), distributed deadlock; two-phase commit and its blocking problem; sagas and the transactional outbox; consensus and Raft (leader election, log replication, safety) at concept level, with etcd and CockroachDB as users.

Group B (30 marks)
6. *Distributed query processing:* decomposition and localisation, join strategies and semijoins, cost by data transfer, parallel and MPP execution.
7. *NoSQL, NewSQL and caching:* key-value (Redis, DynamoDB), document (MongoDB), wide-column (Cassandra) and graph stores; NewSQL (Spanner and TrueTime, CockroachDB, YugabyteDB); choosing a store; cache-aside, write-through, invalidation and stampedes; distributed recovery.
8. *Streams, analytics and scaling in practice:* the log as a data structure; Kafka topics, partitions, consumer groups and delivery semantics; change data capture; data warehousing, ETL and ELT, OLAP, columnar storage, lakehouse overview; scaling PostgreSQL (indexing, PgBouncer, read replicas, declarative partitioning, Citus).

| Week | Topics | CLO |
|---|---|---|
| 1 | Data-intensive systems; architectures; federated and multidatabase; data integration | 1 |
| 2 | Faults in distributed systems: partial failure, networks, clocks | 1, 2 |
| 3 | Fragmentation and allocation | 1 |
| 4 | Partitioning and sharding, rebalancing, routing, hot spots | 1 |
| 5 | Leader-based replication, replication lag and its guarantees | 2 |
| 6 | Multi-leader and leaderless replication, quorums, conflicts; PostgreSQL replication | 2 |
| 7 | Consistency models; CAP and PACELC | 2 |
| 8 | Clocks and ordering: Lamport, vector clocks, total-order broadcast | 2, 3 |
| 9 | Isolation, distributed concurrency control, 2PC | 3 |
| 10 | Sagas and outbox; consensus and Raft | 3 |
| 11 | Distributed query processing and semijoins; parallel execution | 4 |
| 12 | NoSQL families; choosing a store | 5 |
| 13 | NewSQL and Spanner; caching patterns; distributed recovery | 5 |
| 14 | Kafka, CDC, stream processing basics | 5 |
| 15 | Data warehousing, ETL/ELT, OLAP, lakehouse; scaling PostgreSQL; review | 5 |

Every passing student must be able to propose a sharding key and say what breaks, show a replication-lag anomaly on a timeline, walk 2PC through a coordinator failure, and justify a store for a stated workload. Stretch work: read the Raft paper in full; compare Kafka with a database-backed queue.

### f. Marks Distribution
| Bloom level | Attendance (10) | Class test / assignment (10) | Mid-term (30) | SEE (50) | Total |
|---|---|---|---|---|---|
| Remember / Understand | – | 1 | 6 | 8 | 15 |
| Apply | – | 3 | 10 | 14 | 27 |
| Analyse | – | 3 | 9 | 14 | 26 |
| Evaluate / Create | – | 3 | 5 | 14 | 22 |
| Affective (responding) | 10 | – | – | – | 10 |
| **Total** | **10** | **10** | **30** | **50** | **100** |

Higher-order (apply and above) marks: 75 of 90 written marks (83%); recall 15 of 90 (17%).

### g. Tools, environment and AI-use level
Class demonstrations use PostgreSQL, Redis, MongoDB and Kafka in Docker containers, and the Raft visualisation (raft.github.io). All free; practical work is in CSE-4846.

| Component | AI-use level |
|---|---|
| Quizzes, class tests, mid-term, SEE | 0 |
| System-design assignment | 2 (disclosed; defended orally) |

### h. Learning Materials
**Text books**
1. Martin Kleppmann, *Designing Data-Intensive Applications*, O'Reilly, 2017.
2. M. Tamer Özsu, Patrick Valduriez, *Principles of Distributed Database Systems*, 4th ed., Springer, 2020.

**Reference books**
1. Maarten van Steen, Andrew S. Tanenbaum, *Distributed Systems*, 4th ed., distributed-systems.net, 2023 (free digital edition).
2. Alex Petrov, *Database Internals*, O'Reilly, 2019.
3. Gwen Shapira, Todd Palino, Rajini Sivaram, Krit Petty, *Kafka: The Definitive Guide*, 2nd ed., O'Reilly, 2021.

**Papers and documentation**
- Diego Ongaro, John Ousterhout, "In Search of an Understandable Consensus Algorithm", USENIX ATC 2014.
- PostgreSQL documentation (replication, partitioning); MongoDB, Cassandra, Redis and Apache Kafka documentation.

## CSE-4846 — Distributed Database Lab

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 8 (optional; may also run in 7) | 0612 | 1 | 2 | Optional | CSE-2424 (Database Management Systems Lab) | CSE-4845 (Distributed Database) |

### What changes
- **Kept:** fragmentation and distributed design applied to a real database, replication, distributed query processing, transaction management, reliability, and data warehousing with OLAP, all from the current lab.
- **Changed:** the current lab names topics but few concrete exercises, and suggests ETL tools (Apache NiFi, Talend) without a working environment. Each week is now a hands-on exercise on containers that every lab PC can run: PostgreSQL partitioning and replication, a replicated and sharded NoSQL cluster, Redis, Kafka.
- **Added:** a deliberate consistency and failure experiment (stop nodes, split the network, measure what clients see), Redis caching, a Kafka producer–consumer pipeline with change data capture, and a small end-to-end data pipeline project.
- **Removed:** ETL with Talend and Apache NiFi as separate weeks; ETL is now part of the pipeline project using open tools.
- **Assessment fixed:** the current header gives the theory pattern (class test 10, mid-term 30, SEE 50). It now follows the lab rule with a supervised practical test and an individual viva.

### a. Course Rationale
Distributed data is understood by running it and watching it fail. In this lab students build replicated and partitioned databases in containers, put a cache and an event stream in front of them, and then break nodes and networks on purpose to see which guarantees hold. These are the daily concerns of back-end, data and platform engineers, and the lab puts into practice what CSE-4845 explains.

### b. Objectives
1. Configure partitioning, replication and failover in PostgreSQL.
2. Operate replicated and sharded NoSQL clusters.
3. Use caching and event streaming correctly.
4. Measure consistency and availability under failure.
5. Build and explain a small data pipeline.

### c. Course Learning Outcomes (CLOs)
| # | CLO Description | Weightage (%) |
|---|---|---|
| 1 | Configure and measure PostgreSQL partitioning, streaming replication, failover and a distributed query across nodes | 25 |
| 2 | Deploy and operate a replicated and sharded MongoDB or Cassandra cluster in containers, choosing shard keys and consistency levels | 20 |
| 3 | Implement Redis caching and a Kafka producer–consumer pipeline with correct delivery and failure handling | 20 |
| 4 | Design and run a consistency and failure experiment and interpret the results against theory | 15 |
| 5 | Build, document and demonstrate a small data pipeline in a team, and defend own part in a viva | 20 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA
| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| 1 | PLO5 | C4, P4 | K4, K6 | P1 | A1 | Guided container labs with `EXPLAIN` and lag measurement | Weekly lab, practical test |
| 2 | PLO3, PLO5 | C4, P4 | K4, K6 | P1, P2 | A1 | Guided cluster labs | Weekly lab |
| 3 | PLO3, PLO5 | C3, P4 | K5, K6 | P1 | A1 | Incremental coding labs | Weekly lab, practical test |
| 4 | PLO4 | C5 | K4, K8 | P1, P3 | A3 | Planned experiment with written note | Experiment report |
| 5 | PLO3, PLO9, PLO10 | C6, A3 | K5, K6 | P1, P2, P7 | A2 | Team project with milestones | Project, viva |

### e. Course Content
| Week | Lab work | Deliverable or check | CLO |
|---|---|---|---|
| 1 | Docker Compose environment; PostgreSQL refresher; workload generation with `pgbench`; Git repository | Running environment, baseline numbers | 1 |
| 2 | Fragmentation applied: PostgreSQL declarative partitioning (range, list, hash); partition pruning seen in `EXPLAIN` | Partitioned schema and plans | 1 |
| 3 | Streaming replication: one primary, two replicas; measure replication lag under load; show a read-your-writes anomaly | Lag plot, anomaly log | 1, 4 |
| 4 | Failover: promote a replica, re-point clients through PgBouncer or HAProxy; logical replication of one table | Failover timeline | 1 |
| 5 | Distributed query: `postgres_fdw` (or Citus) across two nodes; compare data shipping and join placement with `EXPLAIN ANALYZE` | Plan comparison note | 1 |
| 6 | MongoDB replica set: write and read concerns, read preference; stop the primary and observe election | Election log, client behaviour | 2 |
| 7 | **Supervised practical test** (configure partitioning or replication on a fresh set-up and answer questions on its behaviour; no AI) | Lab test, 20 marks | 1 |
| 8 | Sharded MongoDB (or a three-node Cassandra ring): choose a shard or partition key, load data, find a hot spot and fix it | Distribution evidence | 2 |
| 9 | Consistency and failure experiment: Cassandra or MongoDB with tunable consistency; partition the network (`docker network disconnect` or Toxiproxy); record what reads and writes return | Experiment note against CAP/PACELC | 2, 4 |
| 10 | Redis cache-aside in front of a PostgreSQL-backed API; TTL, invalidation, stampede; latency under load | Before/after latency | 3 |
| 11 | Kafka: topics, partitions, consumer groups, offsets; idempotent consumer; kill a consumer and watch the rebalance | Producer and consumer code | 3 |
| 12 | Distributed transaction: two-phase commit with PostgreSQL `PREPARE TRANSACTION`, then a saga with an outbox across two services; inject a failure in each | Failure log and comparison | 3, 4 |
| 13 | Project (teams of 2–3): change data capture from PostgreSQL (Debezium) to Kafka, consumer to a star-schema warehouse table (PostgreSQL or DuckDB), OLAP queries | Pipeline design and first data | 5 |
| 14 | Project: complete pipeline; one failure test on it; README | Working pipeline, test result | 4, 5 |
| 15 | Project demonstration and **individual viva** | Demo, viva | 5 |

Every passing student must complete weeks 2–4, 6, 9 and 10–11. Stretch work: Raft cluster with etcd and a leader kill; Patroni for automated PostgreSQL failover.

### f. Marks Distribution
| Component | Marks |
|---|---|
| Attendance | 10 |
| Weekly lab work (Git repository) | 20 |
| Supervised practical test (week 7) | 20 |
| Data-pipeline project, failure test and README | 35 |
| Individual viva | 15 |
| **Total** | **100** |

Continuous evaluation = 20 + 20 = 40; final project = 35 + 15 = 50. About 85% of marks are apply and above.

### g. Tools, environment and AI-use level
Docker and Docker Compose, PostgreSQL with `postgres_fdw` (Citus optional), PgBouncer, MongoDB or Apache Cassandra, Redis, Apache Kafka, Debezium, DuckDB, Toxiproxy, Python. All free and run locally. Lab PCs need 16 GB RAM for multi-node clusters; with 8 GB, clusters are reduced to three small containers.

| Component | AI-use level |
|---|---|
| Weekly lab work | 2 (logged; student explains every configuration) |
| Supervised practical test | 0 |
| Project | 2 |
| Viva | 0 |

### h. Learning Materials
**Text books**
1. Martin Kleppmann, *Designing Data-Intensive Applications*, O'Reilly, 2017.

**Reference books**
1. M. Tamer Özsu, Patrick Valduriez, *Principles of Distributed Database Systems*, 4th ed., Springer, 2020.
2. Gwen Shapira, Todd Palino, Rajini Sivaram, Krit Petty, *Kafka: The Definitive Guide*, 2nd ed., O'Reilly, 2021.

**Official documentation**
- PostgreSQL documentation (partitioning, high availability and replication, `postgres_fdw`); MongoDB replication and sharding manuals; Apache Cassandra documentation; Redis documentation; Apache Kafka and Debezium documentation.

## CSE-4877 — Machine Learning and Data Mining

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 7 (Option 1, AI and Data bundle) | 0619 | 3 | 3 | Optional | CSE-3635 (Artificial Intelligence) | CSE-4878 (Machine Learning and Data Mining Lab) |

### What changes

- **Based on the department's Lecture Plan V3 (Autumn 2026)**, restated in the common format. Kept from it: the KDD/EDA opening, statistical description and similarity measures, preprocessing and PCA, Apriori and FP-growth, regression, decision trees, Bayes, SVM, kNN, clustering (k-means, k-medoids, hierarchical, DBSCAN), outlier detection, ensembles, imbalance and SMOTE, model evaluation and statistical comparison. Han, Kamber and Pei remains the main text (now its 4th edition).
- **Review corrections applied:** type is Optional and ISCED 0619 for both theory and lab; Option 1 is now placed in semester 7 by the revised plan, so "7th" is correct; one schedule only (the content table and weekly plan in V3 disagreed); Apriori/FP-growth listed once; the SEE covers weeks 7–15 (Group A/B), not pre-mid-term content; KP/EP/EA vocabulary used throughout; ISLP cited in its current (Python) edition.
- **Added:** feature engineering as its own topic, gradient boosting, anomaly detection with isolation forest, ML on text and tabular data, experiment tracking, model deployment basics (serving a model behind an API, monitoring), and ethics with data leakage. These are routine tasks for an ML engineer or data analyst.
- **Reduced:** the history of data mining, journals/conferences list and icon-based visualisation; neural networks are introduced briefly since CSE-3635 covered the basics and CSE-4871 goes further.

### a. Course Rationale

Most machine learning in industry is done on tables and text: customer records, transactions, logs, forms. This course teaches the full path from raw data to a model someone can use — exploring and cleaning data, engineering features, choosing and tuning a method, measuring it honestly, and handing it over as a service — together with the classical data-mining methods (association rules, clustering, outlier detection) still used in retail, banking and telecom. It is the first course of the AI and Data bundle and builds directly on the machine-learning foundation laid in CSE-3635.

### b. Objectives

1. Develop the ability to explore, clean and transform real data and to engineer useful features.
2. Teach the main supervised, unsupervised and pattern-mining methods and when each fits.
3. Build the habit of rigorous evaluation and comparison, free of data leakage.
4. Introduce the practice of tracking, deploying and monitoring models, and the ethical and legal issues of algorithmic decisions.

### c. Course Learning Outcomes (CLOs)

| # | CLO Description | Weightage (%) |
|---|---|---|
| CLO1 | Describe and explore a dataset using attribute types, statistical summaries, visualisation and similarity measures. | 10 |
| CLO2 | Apply data preprocessing and feature engineering — cleaning, integration, transformation, reduction (PCA), encoding and handling of class imbalance — without introducing data leakage. | 20 |
| CLO3 | Apply association-rule, regression, classification, clustering and anomaly-detection methods to stated problems. | 35 |
| CLO4 | Analyse and compare models using suitable metrics, resampling and statistical tests, and evaluate deployment, fairness and leakage risks of a proposed ML solution. | 35 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA

| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| CLO1 | PLO1 | C3 | K2, K3 | – | – | Lecture, discussion, worked EDA examples | Class test, mid-term |
| CLO2 | PLO2 | C3 | K2, K3 | P1 | – | Lecture, case discussion of leaky pipelines | Group assignment, mid-term |
| CLO3 | PLO3 | C3 | K5 | P1, P2 | – | Lecture, hand-worked examples, notebooks shown in class | Mid-term, SEE Group A |
| CLO4 | PLO4 | C5 | K5, K7, K8 | P1, P3 | A3 | Lecture, case studies (credit scoring, admissions) | SEE Group A and B |

### e. Course Content

**Section A (Mid-term, 30 marks)**

1. Data mining and exploratory analysis: KDD and CRISP-DM processes, kinds of data and patterns, major issues; data objects and attribute types; central tendency and dispersion; histograms, box plots, Q–Q and scatter plots; proximity measures for nominal, binary, ordinal, numeric and mixed attributes; Minkowski, Euclidean and cosine measures.
2. Data preprocessing and feature engineering: data quality; cleaning (missing values, noise, binning, outliers); integration (redundancy, correlation, chi-square test); transformation (normalisation, standardisation, discretisation); encoding categorical data; date/time and text features (bag of words, TF-IDF); data reduction (sampling, PCA); class imbalance; data leakage and the train/validation/test discipline.
3. Frequent patterns and linear models: market-basket analysis, support, confidence and lift; Apriori and FP-growth; linear regression (simple and multiple), regularisation (ridge, lasso), logistic regression.

**Section B (SEE, 50 marks)** — Group A (20 marks)

4. Classification: decision-tree induction and attribute-selection measures (information gain, gain ratio, Gini); naive Bayes; k-nearest neighbours; support vector machines (separable and non-separable cases, kernels).
5. Ensembles and model evaluation: bagging, random forests, boosting and gradient boosting (XGBoost/LightGBM); metrics (confusion matrix, precision, recall, F1, ROC and PR curves, RMSE, MAE); cross-validation and bootstrap; hyperparameter search; statistical comparison of classifiers (paired tests, McNemar); overfitting and underfitting; imbalance remedies (resampling, SMOTE, class weights, threshold choice).

Group B (30 marks)

6. Unsupervised learning: k-means, k-medoids, agglomerative and divisive hierarchical clustering, DBSCAN; choosing the number of clusters (elbow, silhouette); dimensionality reduction for visualisation (PCA, t-SNE/UMAP); outlier and anomaly detection (statistical, distance- and density-based, LOF, isolation forest, one-class SVM; contextual and collective outliers).
7. Neural networks and ML on text and tabular data: perceptron, MLP, backpropagation (review); when gradient boosting beats neural networks on tables; text classification with TF-IDF and with pretrained sentence embeddings as features; transfer learning idea.
8. ML in practice and ethics: experiment tracking and reproducibility (MLflow), model persistence, serving a model behind a REST API, monitoring and data drift; fairness metrics and bias, privacy, consent and legal issues; leakage case studies.

| Week | Topics | CLO |
|---|---|---|
| 1 | KDD and CRISP-DM; attribute types; statistical description | CLO1 |
| 2 | Visualisation; similarity and dissimilarity measures | CLO1 |
| 3 | Data quality, cleaning, outliers, integration and correlation analysis | CLO2 |
| 4 | Transformation, encoding, feature engineering, PCA, sampling, imbalance, leakage | CLO2 |
| 5 | Frequent itemsets, Apriori, FP-growth, rule measures | CLO3 |
| 6 | Linear regression, ridge and lasso, logistic regression | CLO3 |
| 7 | Decision trees; naive Bayes | CLO3 |
| 8 | kNN; support vector machines and kernels | CLO3 |
| 9 | Bagging, random forests, boosting, gradient boosting | CLO3 |
| 10 | Evaluation metrics, cross-validation, bootstrap, statistical tests, tuning, imbalance remedies | CLO4 |
| 11 | Partitioning, hierarchical and density-based clustering; cluster evaluation | CLO3 |
| 12 | Dimensionality reduction for visualisation; anomaly detection | CLO3 |
| 13 | Neural networks review; ML on text and tabular data; embeddings as features | CLO3 |
| 14 | Experiment tracking, serving behind an API, monitoring and drift | CLO4 |
| 15 | Fairness, privacy, legal issues, leakage case studies; review | CLO4 |

### f. Marks Distribution

| Component | Marks | AI level |
|---|---|---|
| Attendance | 10 | – |
| Class test (5) and group assignment, max. three members (5) | 10 | Test 0; assignment 2 |
| Mid-term (Section A) | 30 | 0 |
| Semester-end examination (Group A 20, Group B 30) | 50 | 0 |
| **Total** | **100** | |

Bloom distribution of the 90 written marks: remember 4, understand 16, apply 40, analyse/evaluate 30. Higher-order (apply and above): 70 of 90 (78%); recall 4%. Typical higher-order items: build an FP-tree for given transactions; choose a metric for a fraud-detection cost table; spot the leakage in a described pipeline; compare two classifiers' results with a paired test.

### g. Tools, environment and AI-use level

- Class demonstrations in Python on Colab/Kaggle: Pandas, Seaborn, scikit-learn, imbalanced-learn, mlxtend, XGBoost or LightGBM, MLflow. No GPU needed.
- AI-use level: class test, mid-term and SEE — level 0; group assignment — level 2 (AI as pair programmer with disclosure; each member must explain the work).

### h. Learning Materials

**Text book**
1. Jiawei Han, Jian Pei and Hanghang Tong, *Data Mining: Concepts and Techniques*, 4th ed., Morgan Kaufmann, 2022.

**Reference books**
1. Gareth James, Daniela Witten, Trevor Hastie, Robert Tibshirani and Jonathan Taylor, *An Introduction to Statistical Learning with Applications in Python*, Springer, 2023 (free at statlearning.com).
2. John D. Kelleher, Brian Mac Namee and Aoife D'Arcy, *Fundamentals of Machine Learning for Predictive Data Analytics*, 2nd ed., MIT Press, 2020.
3. Aurélien Géron, *Hands-On Machine Learning with Scikit-Learn, Keras and TensorFlow*, 3rd ed., O'Reilly, 2022.
4. Chip Huyen, *Designing Machine Learning Systems*, O'Reilly, 2022.
5. scikit-learn User Guide; MLflow documentation.

## CSE-4878 — Machine Learning and Data Mining Lab

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 7 (Option 1 Lab, AI and Data bundle) | 0619 | 1 | 2 | Optional | CSE-3636 (Artificial Intelligence Lab) | CSE-4877 (Machine Learning and Data Mining) |

### What changes

- **Credit and contact hours corrected to 1 credit, 2 hours** per week; the current document and the teacher's draft wrongly show 3/3. Type corrected to Optional.
- **Based on the teacher's lab syllabus and rubric.** Kept: univariate and bivariate EDA, preprocessing, Apriori and FP-growth, linear regression, decision tree, SVM, neural network, kNN and naive Bayes, k-means, k-medoids, DBSCAN, random forest, the project, and the rubric criteria (EDA, preprocessing, modelling and comparison, fairness and legal analysis, report and societal impact).
- **Review corrections applied:** the schedule now fills 15 weeks (the draft had 13 and a blank project row); the rationale is written for a lab, not copied from the theory course; CLO wording is the same in every table; the rubric now adds up to the 30 project marks it grades, and its score bands no longer overlap.
- **Compressed:** one-algorithm-per-week exercises are grouped (several classifiers compared in one session) to make room for the skills below.
- **Added:** a Kaggle-style competition on the department's own data split, experiment tracking with MLflow, serving a model with FastAPI inside Docker, a supervised practical test and an individual viva.

### a. Course Rationale

An ML engineer's day is spent less on choosing algorithms than on preparing data, running careful experiments, keeping records of them and getting the chosen model into service. This lab gives students that workflow end to end on real datasets. A department-run competition with a hidden test set teaches honest validation better than any lecture; tracking every run makes results reproducible; and packaging the final model as a containerised API is the step that turns a notebook into something a product team can use.

### b. Objectives

1. Give hands-on practice with the Pandas and scikit-learn workflow, from EDA to tuned model.
2. Teach honest model comparison through a competition with a hidden test set and tracked experiments.
3. Give experience of serving a model as a containerised API.
4. Develop the ability to assess fairness and societal impact and to report and defend a project.

### c. Course Learning Outcomes (CLOs)

| # | CLO Description | Weightage (%) |
|---|---|---|
| CLO1 | Perform exploratory data analysis with Pandas and plotting libraries and summarise findings. | 10 |
| CLO2 | Apply preprocessing and feature engineering in leakage-safe scikit-learn pipelines. | 15 |
| CLO3 | Design, evaluate and compare machine-learning models with appropriate metrics, tracking every experiment. | 35 |
| CLO4 | Deploy a trained model as a tested, containerised REST API. | 15 |
| CLO5 | Analyse fairness, bias, legal and societal aspects of the system and document design, implementation and outcomes in a report and presentation. | 25 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA

| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| CLO1 | PLO5 | C3, P3 | K6 | P1 | – | Demonstration, guided notebook | Weekly lab work |
| CLO2 | PLO2 | C3, P4 | K2, K3 | P1, P3 | – | Guided notebook, leakage exercise | Weekly lab work, practical test |
| CLO3 | PLO4 | C5, P4 | K8 | P1, P2, P3 | A3 | Competition, experiment tracking | Competition, practical test, project |
| CLO4 | PLO5 | C3, P4 | K6 | P1 | A3 | Build-along, then independent packaging | Weekly lab work, project |
| CLO5 | PLO6 | C4, A3 | K7 | P1, P3, P7 | A5 | Case discussion, fairness toolkit demonstration | Project report, presentation, viva |

### e. Course Content

| Week | Lab work | Deliverable or check | CLO |
|---|---|---|---|
| 1 | Git repository and environment (Colab or local venv); univariate analysis of a public dataset with Pandas and Seaborn | EDA notebook part 1 | CLO1 |
| 2 | Bivariate and multivariate analysis, correlation, similarity measures; one-page EDA summary | EDA notebook and summary | CLO1 |
| 3 | Missing values, outliers, scaling, encoding, transformation; `Pipeline` and `ColumnTransformer`; a deliberate leakage example and its fix | Preprocessing pipeline | CLO2 |
| 4 | Apriori and FP-growth (mlxtend) on a grocery transaction dataset; support, confidence, lift | Rules table with interpretation | CLO3 |
| 5 | Linear, ridge and lasso regression; residual analysis. **Competition launched** on the department's split (public training data, hidden test labels, leaderboard via Kaggle Community or a department scoring script) | Baseline submission | CLO3 |
| 6 | Classifier comparison: decision tree, kNN, naive Bayes, SVM, with cross-validated grid search | Comparison table | CLO3 |
| 7 | Random forest and gradient boosting; class imbalance with class weights and SMOTE; second competition submission | Tuned model, leaderboard entry | CLO2, CLO3 |
| 8 | **Supervised practical test** (level 0): build, tune and evaluate a pipeline on an unseen dataset | Graded on lab PCs | CLO2, CLO3 |
| 9 | Experiment tracking with MLflow: parameters, metrics, artefacts; seeds and `requirements.txt` for reproducibility. Project proposal due | MLflow runs; one-page proposal | CLO3 |
| 10 | Clustering (k-means, k-medoids, hierarchical, DBSCAN) with silhouette analysis; anomaly detection with isolation forest and LOF | Segmentation notebook | CLO3 |
| 11 | Small neural network (scikit-learn MLP or PyTorch) versus gradient boosting on tabular data; TF-IDF text classifier. **Competition closes**: private leaderboard and one-page write-up | Final submission and write-up | CLO3 |
| 12 | Serving: save the model, FastAPI endpoint with Pydantic input schema, pytest tests, Dockerfile, run the container locally | Containerised API that runs from the README | CLO4 |
| 13 | Project milestone: fairness metrics with Fairlearn, model card, impact statement | Milestone check | CLO5 |
| 14 | Project report and presentation with live demonstration of the containerised model | Report, model card, demo | CLO3, CLO4, CLO5 |
| 15 | **Individual viva** on project, competition and weekly work | Viva | CLO3, CLO5 |

Project (teams of up to three, each member viva-ed alone): an end-to-end ML solution on a local or public dataset — e.g. loan default, crop yield, student dropout risk, Bangla news topic classification, telecom churn — served as an API.

### f. Marks Distribution

| Component | Marks | AI level |
|---|---|---|
| Attendance | 10 | – |
| Weekly lab work recorded in Git (weeks 1–7, 9–12) | 10 | 2 |
| Competition: leaderboard position band 5, write-up 5 | 10 | 2, with disclosure |
| Supervised practical test (week 8) | 20 | 0 |
| Project (rubric below) | 30 | 2, with AI-use log |
| Individual viva (week 15) | 20 | 0 |
| **Total** | **100** | |

Continuous evaluation = 40 (lab work 10, competition 10, practical test 20); final project = 50 (project 30, viva 20). A student who cannot explain their part of the submitted work receives no project marks.

**Project rubric (30 marks)**

| Criterion | CLO | Weight | Excellent (80–100% of weight) | Satisfactory (50–79%) | Needs improvement (0–49%) |
|---|---|---|---|---|---|
| EDA and preprocessing | CLO1, CLO2 | 5 | Thorough cleaning, choices justified, insightful plots | Standard steps, partial justification | Incomplete or incorrect, leakage present |
| Modelling and evaluation | CLO3 | 10 | Several models, tuned, compared with suitable metrics and a test, runs tracked | One or two models, basic metrics | Poor or incomplete modelling |
| Deployment | CLO4 | 5 | Container builds and serves from README, input validated, tests pass | Runs with manual fixes | Does not run |
| Fairness, bias and legal analysis | CLO5 | 5 | Group metrics computed, trade-offs and legal points discussed | Issues mentioned briefly | No analysis |
| Report, model card and presentation, incl. societal impact | CLO5 | 5 | Complete, well organised, valid conclusions, clear impact assessment | Most sections, limited depth | Incomplete, no impact discussion |

Higher-order share: about 80% of marks assess apply level and above.

### g. Tools, environment and AI-use level

- Python on Colab/Kaggle or lab PCs: Pandas, Seaborn, scikit-learn, imbalanced-learn, mlxtend, XGBoost or LightGBM, MLflow, FastAPI, pytest, Fairlearn; Docker Desktop or Docker Engine on lab PCs (Linux lab or WSL 2). All free; no GPU needed.
- Competition hosting: Kaggle Community competitions (free) or a department scoring script with a hidden label file.
- AI-use levels: weekly work, competition and project — level 2 (AI as pair programmer with an AI-use log; the student defends every line); practical test and viva — level 0.

### h. Learning Materials

1. Aurélien Géron, *Hands-On Machine Learning with Scikit-Learn, Keras and TensorFlow*, 3rd ed., O'Reilly, 2022.
2. Jiawei Han, Jian Pei and Hanghang Tong, *Data Mining: Concepts and Techniques*, 4th ed., Morgan Kaufmann, 2022.
3. Gareth James et al., *An Introduction to Statistical Learning with Applications in Python*, Springer, 2023 (free).
4. scikit-learn User Guide; MLflow, FastAPI, Docker and Fairlearn official documentation.

## CSE-4871 — Neural Network and Fuzzy System

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 8 (Option 2 or 3, AI and Data bundle) | 0619 | 3 | 3 | Optional, Engineering | CSE-3635 (Artificial Intelligence) | CSE-4872 (Neural Network and Fuzzy System Lab) |

### What changes

- **Semester unchanged (8)**; recommended after CSE-4877 Machine Learning and Data Mining in the AI and Data bundle.
- **Kept:** perceptron, delta rule, MLP and backpropagation, deep-learning architectures, PCA/Hebbian link (as a note), fuzzy sets, fuzzy relations, linguistic variables, fuzzy control and defuzzification (centroid, centre of sums, mean of maxima).
- **Reduced to a one-lecture historical note:** RBF networks, linear associative memories, winner-take-all, ART-1, Kohonen SOM, counter-propagation, BAM, Brain-State-in-a-Box, Hopfield networks and Boltzmann machines (about 5 weeks today). They matter for the history of the field but are not how neural networks are built or used now. Genetic algorithms are left to CSE-3635.
- **Added:** modern deep learning under this title — training practice (optimisers, normalisation, regularisation), convolutional networks, sequence models in brief, attention and transformers, pretrained models with transfer learning and fine-tuning (including parameter-efficient methods), an overview of generative models (autoencoders, diffusion, LLMs), and evaluation and error analysis. This is the knowledge an ML engineer is hired for.
- **Fuzzy systems** are kept as a compact two-week unit with a control example and neuro-fuzzy systems (ANFIS), so the title is fully honoured.

### a. Course Rationale

Neural networks now power vision, speech, translation and the large language models behind most new AI products. CSE-3635 gave every student a first look; this course gives students on the AI path the depth to train, adapt and evaluate deep models themselves: why training succeeds or fails, which architecture suits which data, and how to adapt a large pretrained model to a small local dataset on free hardware. A short unit on fuzzy logic keeps a technique that is still used in appliance and industrial control and shows another way of handling imprecise knowledge, including its combination with neural learning.

### b. Objectives

1. Give a working understanding of how deep neural networks are trained and why training succeeds or fails.
2. Teach the main architectures — MLP, CNN, RNN and transformer — and when to use each.
3. Develop the ability to adapt pretrained models by transfer learning and fine-tuning under limited data and compute.
4. Introduce generative models and sound evaluation practice.
5. Teach fuzzy sets, fuzzy inference and neuro-fuzzy systems through a control application.

### c. Course Learning Outcomes (CLOs)

| # | CLO Description | Weightage (%) |
|---|---|---|
| CLO1 | Apply backpropagation, optimisation and regularisation methods to compute and explain the training behaviour of neural networks. | 25 |
| CLO2 | Analyse convolutional, recurrent and transformer architectures and select one for a given data type and task. | 25 |
| CLO3 | Evaluate transfer-learning, fine-tuning (including parameter-efficient) and generative approaches for a stated data, compute and cost limit. | 20 |
| CLO4 | Diagnose training and evaluation problems from learning curves, confusion matrices and error samples, and propose corrections. | 15 |
| CLO5 | Design a fuzzy inference system and compute its output for given inputs. | 15 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA

| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| CLO1 | PLO1 | C3 | K2, K3, K4 | P1 | – | Lecture, worked gradient computations | Class test, mid-term |
| CLO2 | PLO2 | C4 | K4, K5 | P1 | – | Lecture, architecture comparison exercises | Mid-term, SEE Group A |
| CLO3 | PLO3 | C5 | K5, K6 | P1, P2 | A3 | Lecture, case studies with local data and free GPUs | SEE Group A and B, assignment |
| CLO4 | PLO4 | C4 | K5, K8 | P1, P3 | – | Analysis of real training logs and errors | SEE Group B |
| CLO5 | PLO3 | C3 | K3, K4 | P1 | – | Lecture, worked fuzzy controller | SEE Group B |

### e. Course Content

**Section A (Mid-term, 30 marks)**

1. Foundations: biological motivation (brief), perceptron and delta rule, linear separability, MLP and universal approximation; historical note on Hopfield networks, BAM, ART, SOM, RBF networks and Boltzmann machines.
2. Training deep networks: loss functions (squared error, cross-entropy), computational graphs, backpropagation and automatic differentiation; SGD, momentum, Adam, learning-rate schedules; initialisation, vanishing and exploding gradients; batch and layer normalisation; weight decay, dropout, data augmentation, early stopping; practical training workflow and reading loss curves.
3. Convolutional networks: convolution, padding, stride, pooling, receptive field; LeNet, VGG, ResNet and MobileNet families; transfer learning for images.

**Section B (SEE, 50 marks)** — Group A (20 marks)

4. Sequence models: recurrent networks, backpropagation through time, LSTM and GRU in brief, encoder–decoder models.
5. Attention, transformers and pretrained models: attention and self-attention, multi-head attention, positional encoding; encoder (BERT-style) and decoder (GPT-style) models; vision transformers in outline; pre-training, transfer learning and fine-tuning; parameter-efficient fine-tuning (adapters, LoRA, QLoRA) and quantisation at concept level.

Group B (30 marks)

6. Generative models overview: autoencoders and variational autoencoders, the idea of GANs, diffusion models (forward noising and learned denoising), large language models as generative models; evaluating generated output; misuse risks (deepfakes).
7. Evaluation and responsible practice: metrics and error analysis, calibration, robustness to distribution shift, interpretability (saliency maps, SHAP idea), compute and energy cost, model cards.
8. Fuzzy systems: fuzzy sets and membership functions, operations, fuzzy relations, linguistic variables, Mamdani and Sugeno inference, defuzzification (centroid, centre of sums, mean of maxima); a fuzzy controller worked example (fan speed or water-level control); neuro-fuzzy systems (ANFIS).

| Week | Topics | CLO |
|---|---|---|
| 1 | Perceptron, delta rule, MLP; historical note on older networks | CLO1 |
| 2 | Loss functions, computational graphs, backpropagation, autodiff | CLO1 |
| 3 | Optimisers, learning-rate schedules, initialisation, normalisation | CLO1 |
| 4 | Regularisation; training workflow; reading loss curves | CLO1, CLO4 |
| 5 | Convolution, pooling, receptive field; LeNet and VGG | CLO2 |
| 6 | ResNet and MobileNet; transfer learning for images | CLO2, CLO3 |
| 7 | RNN, BPTT, LSTM/GRU, encoder–decoder | CLO2 |
| 8 | Attention, self-attention, the transformer | CLO2 |
| 9 | BERT- and GPT-style models; vision transformers; pre-training and fine-tuning | CLO2, CLO3 |
| 10 | Parameter-efficient fine-tuning (adapters, LoRA, QLoRA), quantisation | CLO3 |
| 11 | Autoencoders, VAEs, GAN idea | CLO3 |
| 12 | Diffusion models idea; LLMs as generative models; evaluation and misuse | CLO3 |
| 13 | Evaluation, error analysis, calibration, robustness, interpretability, cost, model cards | CLO4 |
| 14 | Fuzzy sets, relations, linguistic variables, Mamdani and Sugeno inference | CLO5 |
| 15 | Defuzzification, fuzzy controller example, ANFIS; review | CLO5 |

### f. Marks Distribution

| Component | Marks | AI level |
|---|---|---|
| Attendance | 10 | – |
| Class test (5) and one written analysis assignment on a given training log (5) | 10 | Test 0; assignment 1 |
| Mid-term (Section A) | 30 | 0 |
| Semester-end examination (Group A 20, Group B 30) | 50 | 0 |
| **Total** | **100** | |

Bloom distribution of the 90 written marks: remember 5, understand 15, apply 35, analyse/evaluate 35. Higher-order (apply and above): 70 of 90 (78%); recall 6%. Typical higher-order items: compute one backpropagation step for a small network; count parameters and output shapes of a CNN; choose between full fine-tuning and LoRA for a stated GPU budget; compute a fuzzy controller's crisp output.

### g. Tools, environment and AI-use level

- Demonstrations in PyTorch on Google Colab or Kaggle free GPUs; Hugging Face Transformers and PEFT; scikit-fuzzy. Lab PCs need no GPU.
- AI-use level: class test, mid-term and SEE — level 0; assignment — level 1.

### h. Learning Materials

**Text books**
1. Simon J. D. Prince, *Understanding Deep Learning*, MIT Press, 2023 (free at udlbook.github.io).
2. Timothy J. Ross, *Fuzzy Logic with Engineering Applications*, 4th ed., Wiley, 2017.

**Reference books**
1. Ian Goodfellow, Yoshua Bengio and Aaron Courville, *Deep Learning*, MIT Press, 2016 (free at deeplearningbook.org).
2. Aston Zhang, Zachary C. Lipton, Mu Li and Alexander J. Smola, *Dive into Deep Learning*, Cambridge University Press, 2023 (free at d2l.ai).
3. Christopher M. Bishop and Hugh Bishop, *Deep Learning: Foundations and Concepts*, Springer, 2024.
4. Simon Haykin, *Neural Networks and Learning Machines*, 3rd ed., Pearson, 2009 (for the historical networks).
5. J.-S. R. Jang, C.-T. Sun and E. Mizutani, *Neuro-Fuzzy and Soft Computing*, Prentice Hall, 1997.
6. PyTorch and Hugging Face documentation.

## CSE-4872 — Neural Network and Fuzzy System Lab

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 8 (Option 2 or 3 Lab, AI and Data bundle) | 0619 | 1 | 2 | Optional, Engineering | CSE-3635 (Artificial Intelligence); CSE-3636 (Artificial Intelligence Lab) recommended | CSE-4871 (Neural Network and Fuzzy System) |

### What changes

- **Contact hours corrected to 2 per week** (the current synopsis shows 1 credit, 1 contact hour; a 1-credit lab meets for 2 hours). The assessment pattern is corrected from the theory pattern (class test/mid-term/SEE) to the lab pattern.
- **Kept:** perceptron and backpropagation exercises, classification, CNN and RNN/LSTM applications, fuzzy systems.
- **Reduced:** two weeks of Python introduction (students have used Python since semester 4); counter-propagation, ART and associative-memory exercises removed with the theory content; unsupervised/Hebbian/PCA exercises moved to CSE-4877/4878.
- **Added:** one MLP written from scratch in NumPy, then everything in PyTorch on Colab; CNN with transfer learning; fine-tuning a small transformer for text classification with Hugging Face, including a parameter-efficient (LoRA) run; a scikit-fuzzy controller; a project with error analysis; a supervised practical test and an individual viva.

### a. Course Rationale

Deep-learning skill is built by training models and finding out why they fail. In this lab every student writes a network once by hand so that backpropagation is no longer a mystery, then moves to the tools used in industry — PyTorch, torchvision and Hugging Face — to fine-tune pretrained image and text models on small local datasets using free cloud GPUs. A fuzzy-controller exercise covers the second half of the course title. The project asks for honest error analysis, not only a headline accuracy.

### b. Objectives

1. Make students able to implement and train neural networks in PyTorch.
2. Give practice in transfer learning and fine-tuning of pretrained vision and language models on limited hardware.
3. Teach systematic error analysis and experiment comparison.
4. Give hands-on experience of designing a fuzzy controller.

### c. Course Learning Outcomes (CLOs)

| # | CLO Description | Weightage (%) |
|---|---|---|
| CLO1 | Implement a multilayer network with backpropagation in NumPy and in PyTorch, and verify gradients. | 20 |
| CLO2 | Train and tune CNN and transformer models using transfer learning and fine-tuning, including a parameter-efficient method. | 35 |
| CLO3 | Design and test a fuzzy inference controller with scikit-fuzzy. | 10 |
| CLO4 | Conduct a deep-learning project with error analysis, and report and defend the results. | 35 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA

| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| CLO1 | PLO1 | C3, P4 | K3, K4 | P1 | – | Guided derivation, then code | Weekly lab work, practical test |
| CLO2 | PLO5 | C4, P4 | K5, K6 | P1, P2 | A3 | Build-along notebooks, independent tuning | Weekly lab work, practical test |
| CLO3 | PLO3 | C3, P3 | K3, K4 | P1 | – | Demonstration and design exercise | Weekly lab work |
| CLO4 | PLO4 | C5, A3 | K5, K8 | P1, P3 | A3, A5 | Proposal review, milestone check-ins | Project report, demo, individual viva |

### e. Course Content

| Week | Lab work | Deliverable or check | CLO |
|---|---|---|---|
| 1 | Colab GPU set-up and Git repository; MLP forward pass and loss in NumPy on a toy dataset (XOR, two moons) | Notebook | CLO1 |
| 2 | Backpropagation by hand in NumPy; numerical gradient check; decision-boundary plots | Working from-scratch MLP | CLO1 |
| 3 | PyTorch: tensors, autograd, `nn.Module`, `DataLoader`; the same MLP on Fashion-MNIST | PyTorch training script | CLO1 |
| 4 | Training practice: optimisers, learning-rate schedule, dropout, batch normalisation, early stopping; TensorBoard curves | Comparison of runs | CLO2 |
| 5 | CNN from scratch on a CIFAR-10 subset; data augmentation | Trained CNN, curves | CLO2 |
| 6 | Transfer learning with a pretrained ResNet or MobileNet (torchvision) on a small local dataset (e.g. Bangla handwritten characters, leaf disease); confusion matrix and misclassified samples | Fine-tuned model and error table | CLO2 |
| 7 | **Supervised practical test** (level 0): complete and train a PyTorch model from a skeleton, explain its learning curves | Graded on lab PCs/Colab | CLO1, CLO2 |
| 8 | LSTM for a short sequence task (text or time series) | Notebook | CLO2 |
| 9 | Hugging Face: tokenisers, pretrained encoder (e.g. a multilingual or Bangla BERT-style model); fine-tune for text classification (Bangla sentiment or news topic) with `Trainer` | Fine-tuned model, evaluation report | CLO2 |
| 10 | Parameter-efficient fine-tuning with LoRA (PEFT library) on the same task; compare accuracy, trainable parameters, memory and time. Project proposal due | Comparison table; one-page proposal | CLO2, CLO4 |
| 11 | Fuzzy controller with scikit-fuzzy: membership functions, rule base, Mamdani inference, defuzzification, control surface (e.g. fan speed from temperature and humidity) | Controller notebook with test cases | CLO3 |
| 12 | Project milestone 1: data ready, baseline trained | Milestone check | CLO4 |
| 13 | Project milestone 2: improvement, ablation and error analysis | Error-analysis section in repository | CLO4 |
| 14 | Project report with model card and AI-use log; demonstration | Report and demo | CLO4 |
| 15 | **Individual viva** on project and lab work | Viva | CLO4 |

Project examples (individual or pairs, each viva-ed alone): Bangla OCR character classifier, crop-disease image classifier, Bangla fake-news or sentiment classifier, a neuro-fuzzy controller compared with a plain fuzzy one. Stretch: quantise the model and measure CPU inference time.

### f. Marks Distribution

| Component | Marks | AI level |
|---|---|---|
| Attendance | 10 | – |
| Weekly lab work recorded in Git (weeks 1–6, 8–11) | 20 | 3 |
| Supervised practical test (week 7) | 20 | 0 |
| Project: proposal 5, implementation and error analysis 15, report and demo 10 | 30 | 3, with AI-use log |
| Individual viva (week 15) | 20 | 0 |
| **Total** | **100** | |

Continuous evaluation = 40 (lab work 20, practical test 20); final project = 50 (project 30, viva 20). A student who cannot explain their submitted work receives no project marks. Higher-order share: about 80% of marks assess apply level and above.

### g. Tools, environment and AI-use level

- Google Colab or Kaggle notebooks with free GPU quota; PyTorch, torchvision, Hugging Face Transformers, Datasets and PEFT, TensorBoard, scikit-fuzzy. Lab PCs need only a browser; small models and subsets are chosen so each run fits a free session.
- AI-use levels: weekly work and project — level 3 (AI coding assistants allowed, with a usage log; the student defends every line); practical test and viva — level 0.

### h. Learning Materials

1. Aston Zhang, Zachary C. Lipton, Mu Li and Alexander J. Smola, *Dive into Deep Learning*, Cambridge University Press, 2023 (free at d2l.ai, PyTorch edition).
2. Lewis Tunstall, Leandro von Werra and Thomas Wolf, *Natural Language Processing with Transformers*, revised ed., O'Reilly, 2022.
3. Simon J. D. Prince, *Understanding Deep Learning*, MIT Press, 2023 (free).
4. PyTorch tutorials; Hugging Face course and PEFT documentation; scikit-fuzzy documentation.

## CSE-4875 — Pattern Recognition and Image Processing

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 8 (Option 2 or 3, AI and Data bundle) | 0619 | 3 | 3 | Optional, Engineering — correction: the current synopsis says Core | CSE-4741 (Computer Graphics); CSE-3635 (Artificial Intelligence) recommended | CSE-4876 (Pattern Recognition and Image Processing Lab) |

### What changes

- **Semester unchanged (8).** Type corrected to Optional, as it sits on the optional list.
- **Kept:** digital image fundamentals (acquisition, sampling, quantisation, resolution, colour), spatial and frequency-domain enhancement and filtering, morphology, segmentation (edges, thresholding, regions), representation and description (chain code, boundary features), and pattern-recognition fundamentals (decision-theoretic and statistical methods, case studies such as character and fingerprint recognition).
- **Reduced:** image compression from two weeks to a part-lecture on JPEG/DCT as a use of transforms; the colour-TV scheme and run-length/signature detail removed (legacy).
- **Added:** Fourier analysis applied to images (building on MATH-2407 Mathematics IV); local features (HOG, ORB/SIFT); Bayes decision theory with kNN and SVM; deep-learning-based vision — CNN architectures, object detection and segmentation models, vision transformers and vision–language models at overview level; OCR and document understanding with Bangla examples; evaluation metrics; deployment on edge devices. Most vision work in industry now uses these models, but classical processing remains the first step of almost every pipeline.

### a. Course Rationale

Cameras are now cheap sensors in phones, factories, farms, hospitals and roads, and Bangladesh has growing demand for systems that read documents, inspect products, count vehicles or screen medical images. Building them needs two kinds of knowledge: classical image processing, which cleans, normalises and measures images cheaply and predictably, and modern deep-learning vision, which recognises and locates objects. This course teaches both, ends with how to measure a vision system and run it on a low-cost device, and gives special attention to Bangla OCR, a local problem with real users.

### b. Objectives

1. Teach the fundamentals of digital images and their processing in the spatial and frequency domains.
2. Develop skill in segmentation, morphology and feature extraction.
3. Teach classical statistical pattern recognition.
4. Introduce modern deep-learning vision models, OCR and document understanding.
5. Develop the ability to evaluate vision systems and plan their deployment on edge devices.

### c. Course Learning Outcomes (CLOs)

| # | CLO Description | Weightage (%) |
|---|---|---|
| CLO1 | Apply image fundamentals and spatial- and frequency-domain enhancement and filtering to given images and problems. | 25 |
| CLO2 | Apply segmentation, morphological processing and feature extraction to isolate and describe objects. | 20 |
| CLO3 | Apply and compare classical pattern classifiers based on Bayes decision theory, kNN and SVM. | 15 |
| CLO4 | Analyse deep-learning vision approaches (classification, detection, segmentation, vision transformers, vision–language models, OCR) and select one for a stated task. | 25 |
| CLO5 | Evaluate a vision system with suitable metrics and plan its deployment on an edge device, including privacy considerations. | 15 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA

| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| CLO1 | PLO1 | C3 | K2, K3 | P1 | – | Lecture, worked numerical examples, OpenCV demonstrations | Class test, mid-term |
| CLO2 | PLO2 | C3 | K3, K4 | P1 | – | Lecture, worked examples | SEE Group A |
| CLO3 | PLO2 | C4 | K3, K4 | P1 | – | Lecture, hand-computed decision boundaries | SEE Group A |
| CLO4 | PLO3 | C5 | K5, K6 | P1, P2 | A3 | Lecture, model comparison case studies | SEE Group B, assignment |
| CLO5 | PLO6 | C5 | K6, K7 | P3, P6 | A5 | Case studies (face recognition, medical screening) | SEE Group B |

### e. Course Content

**Section A (Mid-term, 30 marks)**

1. Image formation and fundamentals: application areas, human vision (brief), pinhole camera model, image acquisition, sampling and quantisation, spatial and intensity resolution, neighbourhoods and connectivity, colour models (RGB, HSV, YCbCr), image and video formats.
2. Spatial-domain enhancement: intensity transformations (negative, log, gamma, contrast stretching), histogram equalisation and CLAHE, convolution and correlation, smoothing, median and sharpening filters, gradient and edge detection (Sobel, Laplacian of Gaussian, Canny).
3. Frequency domain and restoration: 2-D DFT and FFT, convolution theorem, low-, high- and band-pass and notch filtering; noise models and restoration (inverse and Wiener filtering idea); DCT and JPEG compression in outline; geometric transformations and interpolation.

**Section B (SEE, 50 marks)** — Group A (20 marks)

4. Segmentation and morphology: global and Otsu thresholding, adaptive thresholding, region growing, watershed, Hough transform for lines and circles; dilation, erosion, opening, closing, hit-or-miss, skeletons; connected-component labelling.
5. Features and classical pattern recognition: chain codes, boundary and region descriptors, moments; local features (Harris corners, ORB/SIFT, HOG); patterns and classes; Bayes decision theory, discriminant functions, minimum-distance and kNN classifiers, SVM; structural methods in brief; classifier evaluation.

Group B (30 marks)

6. Deep learning for vision: CNN architectures (ResNet, EfficientNet/MobileNet), transfer learning and augmentation; object detection (two-stage and one-stage detectors, YOLO family, anchors and non-maximum suppression); semantic and instance segmentation (U-Net, Mask R-CNN); promptable segmentation models in outline.
7. Vision transformers, vision–language models, OCR and document understanding: ViT; contrastive image–text models (CLIP) and vision–language models for captioning and visual question answering (overview); OCR pipeline — text detection, recognition (CRNN with CTC, transformer OCR); Bangla script issues (conjuncts, *matra*, vowel signs), Tesseract Bangla and newer models; document layout analysis.
8. Evaluation and deployment: metrics (accuracy, IoU, mAP, Dice, character and word error rate, PSNR/SSIM); model export (ONNX), quantisation, inference on CPU, phone or single-board computer; privacy and bias in face and surveillance applications.

| Week | Topics | CLO |
|---|---|---|
| 1 | Applications, image formation, sampling and quantisation | CLO1 |
| 2 | Pixel relationships, colour models, formats | CLO1 |
| 3 | Intensity transforms, histogram processing | CLO1 |
| 4 | Spatial filtering, edge detection | CLO1 |
| 5 | 2-D DFT/FFT, frequency-domain filtering | CLO1 |
| 6 | Restoration idea, DCT and JPEG outline, geometric transforms | CLO1 |
| 7 | Thresholding, region growing, watershed, Hough transform | CLO2 |
| 8 | Morphology, connected components | CLO2 |
| 9 | Representation and description; local features (Harris, ORB/SIFT, HOG) | CLO2 |
| 10 | Bayes decision theory, kNN, SVM, classifier evaluation | CLO3 |
| 11 | CNN architectures, transfer learning, augmentation | CLO4 |
| 12 | Object detection (YOLO family) and segmentation models | CLO4 |
| 13 | Vision transformers; vision–language models overview | CLO4 |
| 14 | OCR and document understanding with Bangla examples | CLO4 |
| 15 | Metrics, edge deployment, privacy; review | CLO5 |

### f. Marks Distribution

| Component | Marks | AI level |
|---|---|---|
| Attendance | 10 | – |
| Class test (5) and one model-selection assignment (5) | 10 | Test 0; assignment 1 |
| Mid-term (Section A) | 30 | 0 |
| Semester-end examination (Group A 20, Group B 30) | 50 | 0 |
| **Total** | **100** | |

Bloom distribution of the 90 written marks: remember 5, understand 15, apply 40, analyse/evaluate 30. Higher-order (apply and above): 70 of 90 (78%); recall 6%. Typical higher-order items: apply a 3 × 3 filter or histogram equalisation to a small image by hand; design a segmentation pipeline for a described scene; compute IoU and precision for given detections; choose a detector for a Raspberry Pi budget.

### g. Tools, environment and AI-use level

- Demonstrations with Python, OpenCV, scikit-image, PyTorch/torchvision and Ultralytics YOLO on Colab/Kaggle free GPUs. Note: the Ultralytics YOLO code is AGPL-3.0 licensed; students should know the licence terms before commercial use.
- AI-use level: class test, mid-term and SEE — level 0; assignment — level 1.

### h. Learning Materials

**Text books**
1. Rafael C. Gonzalez and Richard E. Woods, *Digital Image Processing*, 4th ed., Pearson, 2018.
2. Richard Szeliski, *Computer Vision: Algorithms and Applications*, 2nd ed., Springer, 2022 (free at szeliski.org/Book).

**Reference books**
1. Richard O. Duda, Peter E. Hart and David G. Stork, *Pattern Classification*, 2nd ed., Wiley, 2001.
2. Christopher M. Bishop, *Pattern Recognition and Machine Learning*, Springer, 2006.
3. Simon J. D. Prince, *Understanding Deep Learning*, MIT Press, 2023 (free) — chapters on CNNs and transformers.
4. OpenCV documentation; Ultralytics documentation; Tesseract documentation.

## CSE-4876 — Pattern Recognition and Image Processing Lab

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 8 (Option 2 or 3 Lab, AI and Data bundle) | 0613 | 1 | 2 | Optional | CSE-4742 (Computer Graphics Lab) | CSE-4875 (Pattern Recognition and Image Processing) |

### What changes

- **Semester unchanged (8).** The assessment pattern is corrected from the theory pattern shown in the current synopsis to the lab pattern.
- **Kept:** reading images and file formats, negative/brightness/thresholding, smoothing and sharpening, histogram equalisation, geometric processing, morphology, segmentation, feature extraction and object recognition.
- **Changed:** Python with OpenCV and scikit-image throughout (MATLAB dropped; it needs a licence and is rarely used for production vision). Compression exercises and three weeks of "temporal and geometric processing" are reduced to one session.
- **Added:** frequency-domain filtering; classical features with a kNN/SVM classifier; PyTorch/torchvision; a pretrained detector from the YOLO family fine-tuned on a small custom dataset that students annotate; OCR on Bangla text; export to ONNX and CPU timing; an applied project with evaluation; a supervised practical test and an individual viva.

### a. Course Rationale

A working vision engineer builds pipelines that combine classical processing (cleaning, rectifying, thresholding, measuring) with a trained deep model, and then proves the result with numbers. In this lab students first become fluent with OpenCV and scikit-image, then collect and label a small dataset of their own, fine-tune a modern detector on it with free cloud GPUs, and measure it with the metrics industry uses. The applied project — Bangla OCR, agricultural or medical images, or traffic — ties the course to problems found in Bangladesh.

### b. Objectives

1. Make students fluent with OpenCV and scikit-image for image processing.
2. Give practice in building classical segmentation and recognition pipelines.
3. Teach fine-tuning and evaluating a pretrained detector on a custom dataset.
4. Develop the ability to carry out, evaluate, report and defend an applied vision project.

### c. Course Learning Outcomes (CLOs)

| # | CLO Description | Weightage (%) |
|---|---|---|
| CLO1 | Implement image enhancement, filtering and geometric operations with OpenCV and scikit-image. | 20 |
| CLO2 | Build classical segmentation, morphology and feature-based recognition pipelines and measure their accuracy. | 20 |
| CLO3 | Annotate a custom dataset and fine-tune and evaluate a pretrained detection, segmentation or OCR model. | 30 |
| CLO4 | Conduct an applied vision project with evaluation and deployment check, and report and defend it. | 30 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA

| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| CLO1 | PLO5 | C3, P3 | K3, K6 | P1 | – | Demonstration, guided exercises | Weekly lab work, practical test |
| CLO2 | PLO2 | C4, P4 | K3, K4 | P1 | – | Guided pipeline building | Weekly lab work, practical test |
| CLO3 | PLO5 | C5, P4 | K5, K6 | P1, P2 | A3 | Build-along, then independent dataset work | Weekly lab work, project |
| CLO4 | PLO4 | C6, A3 | K6, K8 | P1, P3, P6 | A3, A5 | Proposal review, milestone check-ins | Project report, demo, individual viva |

### e. Course Content

| Week | Lab work | Deliverable or check | CLO |
|---|---|---|---|
| 1 | Set-up and Git repository; reading/writing images, colour spaces, pixel operations, negative, brightness, single and double thresholding | Notebook | CLO1 |
| 2 | Histograms, equalisation, CLAHE, contrast stretching, gamma correction | Before/after comparison | CLO1 |
| 3 | Convolution by hand versus `cv2.filter2D`; smoothing, median filter on salt-and-pepper noise, sharpening; Sobel and Canny edges | Filter notebook | CLO1 |
| 4 | FFT, low/high-pass and notch filtering of periodic noise; geometric transforms; perspective rectification of a phone photo of a document | Rectified document image | CLO1 |
| 5 | Otsu and adaptive thresholding, watershed, connected components, morphology; count and measure objects (e.g. rice grains or cells) | Counting pipeline with error against manual count | CLO2 |
| 6 | Features and classical recognition: HOG + SVM or ORB matching; kNN on handcrafted features; confusion matrix | Classifier with accuracy report | CLO2 |
| 7 | **Supervised practical test** (level 0): enhance, segment and measure objects in a new image set with OpenCV | Graded on lab PCs | CLO1, CLO2 |
| 8 | PyTorch/torchvision: fine-tune a pretrained classifier on a small image set (review); annotation tools (Label Studio or CVAT, free) | Labelled sample set | CLO3 |
| 9 | Run a pretrained YOLO-family detector; confidence thresholds and non-maximum suppression; label 150–300 images of a custom class set (e.g. rickshaw, CNG, bus on Chattogram roads). Project proposal due | Annotated dataset; one-page proposal | CLO3, CLO4 |
| 10 | Fine-tune the detector on Colab; mAP, precision–recall curves, failure cases | Trained detector and evaluation | CLO3 |
| 11 | OCR on Bangla text: Tesseract (Bangla) versus a deep OCR model on scanned and photographed pages; character error rate; or a segmentation model (U-Net or YOLO-seg) for teams with image projects | OCR or segmentation evaluation | CLO3 |
| 12 | Export to ONNX, quantise, measure CPU inference time on a lab PC. Project milestone 1 | Timing table; milestone check | CLO3, CLO4 |
| 13 | Project milestone 2: evaluation on a held-out set and error analysis | Evaluation section in repository | CLO4 |
| 14 | Project report (with data and licence notes, AI-use log) and demonstration | Report and demo | CLO4 |
| 15 | **Individual viva** on project and lab work | Viva | CLO4 |

Project examples (individual or pairs, each viva-ed alone): Bangla printed or handwritten OCR, leaf or fish disease detection, chest X-ray triage on a public dataset (with a clear "not for clinical use" statement), vehicle counting at a junction, receipt or form reading.

### f. Marks Distribution

| Component | Marks | AI level |
|---|---|---|
| Attendance | 10 | – |
| Weekly lab work recorded in Git (weeks 1–6, 8–12) | 20 | 3 |
| Supervised practical test (week 7) | 20 | 0 |
| Project: proposal 5, implementation and evaluation 15, report and demo 10 | 30 | 3, with AI-use log |
| Individual viva (week 15) | 20 | 0 |
| **Total** | **100** | |

Continuous evaluation = 40 (lab work 20, practical test 20); final project = 50 (project 30, viva 20). A student who cannot explain their submitted work receives no project marks. Higher-order share: about 80% of marks assess apply level and above.

### g. Tools, environment and AI-use level

- Python with OpenCV, scikit-image, PyTorch/torchvision, Ultralytics YOLO (AGPL-3.0 licence; noted for students), Tesseract with Bangla data, ONNX Runtime; Label Studio or CVAT for annotation. Colab/Kaggle free GPUs for fine-tuning; lab PCs for classical work and CPU inference.
- A phone camera is enough for data collection; students must get consent before photographing people and must not publish identifiable faces.
- AI-use levels: weekly work and project — level 3 (AI tools allowed, with a usage log; the student defends every line); practical test and viva — level 0.

### h. Learning Materials

1. Rafael C. Gonzalez and Richard E. Woods, *Digital Image Processing*, 4th ed., Pearson, 2018.
2. Richard Szeliski, *Computer Vision: Algorithms and Applications*, 2nd ed., Springer, 2022 (free).
3. OpenCV-Python tutorials (docs.opencv.org); scikit-image user guide; torchvision documentation; Ultralytics documentation; Tesseract documentation.

## CSE-4867 — Speech and Language Processing

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 8 (Option 2 or 3, AI and Data bundle) | 0619 | 3 | 3 | Optional, Engineering | CSE-3635 (Artificial Intelligence) — proposed; the current syllabus has no synopsis for this course | CSE-4868 (Speech and Language Processing Lab) |

### What changes

- **New synopsis.** The title is on the current optional list but has no synopsis; this one is written in full.
- **Content:** modern natural language processing and LLM engineering under the existing title — text processing and tokenisation, language models from n-grams to neural, embeddings, classification and sequence labelling, transformers and pretrained language models, large language models (prompting, fine-tuning, retrieval-augmented generation, agents and tool use, evaluation, safety), machine translation and summarisation, speech recognition and synthesis basics with pretrained models, low-resource and Bangla language processing, and deployment cost.
- **Why:** language models are now the most widely deployed form of AI in software products, and Bangla is a large but under-served language. This course prepares students for AI application engineering roles and for local language-technology work.
- **Placed in semester 8** as Option 2 or 3 of the AI and Data bundle, after CSE-4877; it builds on the LLM foundation given to every student in CSE-3635.

### a. Course Rationale

Chat assistants, search, document processing, call-centre analytics and voice interfaces are all built on language and speech models. Using them well requires more than calling an API: an engineer must understand how text becomes tokens and vectors, what a language model actually learns, when to prompt, retrieve or fine-tune, how to evaluate a system whose outputs are free text, and what it costs to run. This course follows the structure of Jurafsky and Martin's textbook from classical foundations to large language models and speech, and gives Bangla its due place — its script, its scarce labelled data and the models built for it.

### b. Objectives

1. Teach the foundations of text processing, language modelling, embeddings and sequence labelling.
2. Explain transformer-based pretrained and large language models and how they are adapted.
3. Develop the ability to design, evaluate and secure LLM applications that use retrieval and tools.
4. Introduce speech recognition and synthesis with pretrained models.
5. Build awareness of low-resource and Bangla language processing and of deployment cost.

### c. Course Learning Outcomes (CLOs)

| # | CLO Description | Weightage (%) |
|---|---|---|
| CLO1 | Apply text normalisation, tokenisation, n-gram language models and classical classifiers to text tasks, and compute their evaluation measures. | 20 |
| CLO2 | Apply embedding and sequence-labelling methods to language tasks and evaluate them. | 15 |
| CLO3 | Explain how transformer-based pretrained and large language models work, and select prompting, fine-tuning or retrieval for a stated need. | 25 |
| CLO4 | Design an LLM-based system using retrieval and tools, with an evaluation plan, safety measures and a cost estimate. | 25 |
| CLO5 | Analyse speech recognition and synthesis pipelines and the challenges of low-resource and Bangla language processing. | 15 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA

| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| CLO1 | PLO1 | C3 | K2, K3, K4 | P1 | – | Lecture, worked examples (perplexity, edit distance) | Class test, mid-term |
| CLO2 | PLO2 | C3 | K4, K5 | P1 | – | Lecture, notebook demonstrations | Mid-term |
| CLO3 | PLO2 | C4 | K5, K6 | P1, P2 | – | Lecture, live model comparisons | SEE Group A |
| CLO4 | PLO3 | C6 | K5, K6, K7 | P1, P3, P6 | A3 | Design exercises, case studies (helpdesk, legal search) | SEE Group B, assignment |
| CLO5 | PLO6 | C4 | K6, K7 | P6, P7 | A5 | Lecture, Bangla case studies | SEE Group B |

### e. Course Content

**Section A (Mid-term, 30 marks)**

1. Text processing and n-gram language models: regular expressions, text normalisation, Unicode and Bangla script (conjuncts, vowel signs, normalisation forms), word and subword tokenisation (BPE, WordPiece, SentencePiece), minimum edit distance; n-gram models, smoothing, perplexity.
2. Classification and embeddings: naive Bayes and logistic regression for text, evaluation (precision, recall, F1, macro averaging); vector semantics, TF-IDF, word2vec, GloVe and fastText, sentence embeddings.
3. Sequence labelling and neural sequence models: part-of-speech tagging and named-entity recognition, HMM and CRF ideas, feed-forward and recurrent neural language models, BiLSTM taggers, entity-level F1.

**Section B (SEE, 50 marks)** — Group A (20 marks)

4. Transformers and pretrained language models: attention and self-attention, the transformer; encoder (BERT-style), decoder (GPT-style) and encoder–decoder (T5-style) models; pre-training objectives; fine-tuning; multilingual and Bangla models (e.g. XLM-R, BanglaBERT).
5. Large language models and retrieval: scaling, instruction tuning and preference tuning (RLHF, DPO) in outline; prompting (few-shot, step-by-step reasoning, structured output); parameter-efficient fine-tuning (LoRA); choosing between prompting, retrieval and fine-tuning; retrieval-augmented generation (chunking, embedding models, vector and hybrid search, re-ranking, citing sources).

Group B (30 marks)

6. Machine translation and summarisation: encoder–decoder translation, Bangla–English translation, back-translation; extractive and abstractive summarisation; BLEU, chrF, ROUGE and learned metrics, and their limits.
7. Agents, evaluation and safety: tool and function calling, agent loops and planning, standard tool interfaces; evaluating LLM systems (test sets, reference-based metrics, LLM-as-judge and its biases, human evaluation); hallucination, prompt injection, jailbreaks, toxicity and bias; guardrails and human oversight.
8. Speech, low-resource processing and deployment: sound, sampling, spectrograms and log-mel features; ASR with CTC and encoder–decoder models (e.g. Whisper), word error rate; TTS pipeline (text normalisation, acoustic model, vocoder); low-resource techniques (multilingual transfer, data augmentation, community datasets such as Common Voice); deployment and cost (tokens, latency, caching, quantisation, small open versus hosted models, data privacy).

| Week | Topics | CLO |
|---|---|---|
| 1 | Regular expressions, normalisation, Unicode and Bangla script, tokenisation, edit distance | CLO1 |
| 2 | n-gram language models, smoothing, perplexity | CLO1 |
| 3 | Text classification: naive Bayes, logistic regression, evaluation | CLO1 |
| 4 | Vector semantics, TF-IDF, word2vec, fastText, sentence embeddings | CLO2 |
| 5 | POS tagging and NER; HMM and CRF ideas | CLO2 |
| 6 | Neural language models, RNN/BiLSTM taggers | CLO2 |
| 7 | Attention and the transformer | CLO3 |
| 8 | BERT-, GPT- and T5-style models; fine-tuning; multilingual and Bangla models | CLO3 |
| 9 | LLMs: instruction and preference tuning, prompting, structured output, LoRA | CLO3 |
| 10 | Retrieval-augmented generation | CLO3, CLO4 |
| 11 | Machine translation and summarisation; metrics | CLO3 |
| 12 | Tool calling and agents | CLO4 |
| 13 | Evaluating LLM systems; safety, prompt injection, guardrails | CLO4 |
| 14 | Speech features, ASR (CTC, Whisper), WER, TTS | CLO5 |
| 15 | Low-resource and Bangla NLP; deployment and cost; review | CLO5 |

### f. Marks Distribution

| Component | Marks | AI level |
|---|---|---|
| Attendance | 10 | – |
| Class test (5) and one design assignment — an LLM system design with evaluation plan and cost estimate (5) | 10 | Test 0; assignment 2 |
| Mid-term (Section A) | 30 | 0 |
| Semester-end examination (Group A 20, Group B 30) | 50 | 0 |
| **Total** | **100** | |

Bloom distribution of the 90 written marks: remember 5, understand 15, apply 35, analyse/evaluate/create 35. Higher-order (apply and above): 70 of 90 (78%); recall 6%. Typical higher-order items: compute perplexity or edit distance; choose between fine-tuning and RAG for a stated case; find the prompt-injection risk in a described agent; estimate monthly token cost for a stated load.

### g. Tools, environment and AI-use level

- Demonstrations with Python, Hugging Face Transformers and Datasets, sentence-transformers, a vector store (Chroma or FAISS), Whisper, and LLMs through a free-tier hosted API or a small open model run locally with Ollama. Colab/Kaggle free GPUs for fine-tuning demonstrations. No student needs a payment card.
- AI-use level: class test, mid-term and SEE — level 0; design assignment — level 2 (AI allowed with disclosure; the student must defend the design).

### h. Learning Materials

**Text book**
1. Daniel Jurafsky and James H. Martin, *Speech and Language Processing*, 3rd ed. draft (free at web.stanford.edu/~jurafsky/slp3).

**Reference books**
1. Lewis Tunstall, Leandro von Werra and Thomas Wolf, *Natural Language Processing with Transformers*, revised ed., O'Reilly, 2022.
2. Jay Alammar and Maarten Grootendorst, *Hands-On Large Language Models*, O'Reilly, 2024.
3. Chip Huyen, *AI Engineering: Building Applications with Foundation Models*, O'Reilly, 2025.
4. Jacob Eisenstein, *Introduction to Natural Language Processing*, MIT Press, 2019.
5. Hugging Face course and documentation; OpenAI Whisper model card and repository.

## CSE-4868 — Speech and Language Processing Lab

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 8 (Option 2 or 3 Lab, AI and Data bundle) | 0619 | 1 | 2 | Optional, Engineering | CSE-3636 (Artificial Intelligence Lab) — proposed; the current syllabus has no synopsis for this course | CSE-4867 (Speech and Language Processing) |

### What changes

- **New synopsis.** The title is on the current optional list but has no synopsis; this one is written in full.
- **Content:** a classical text-classification baseline, then transformer fine-tuning with Hugging Face; a retrieval-augmented generation system over Bangla and English documents with its own evaluation set; an agent with tools; speech-to-text with a pretrained model (Whisper); and a small end-to-end application as the project.
- **Why:** these are the tasks of an AI application engineer today. Each is built on free tools and free-tier or locally run models, so no student needs a payment card or a GPU on the lab PC.
- **Includes** a supervised practical test without AI and an individual viva, as required in every lab.

### a. Course Rationale

This lab turns the ideas of CSE-4867 into working systems. Students start from a simple, strong baseline so that they can tell whether a large model is actually better; then they fine-tune a transformer, build a question-answering system over real documents, give a model tools, and transcribe speech. Each system is measured on a test set the student writes, because the most common failure of LLM projects is the absence of evaluation. Bangla data appear throughout, so students meet tokenisation, script and data-scarcity problems first-hand.

### b. Objectives

1. Give hands-on practice with classical and transformer-based text classification.
2. Teach students to build and evaluate retrieval-augmented and tool-using LLM systems.
3. Give experience with pretrained speech recognition.
4. Develop the ability to deliver, evaluate, report and defend an end-to-end language application.

### c. Course Learning Outcomes (CLOs)

| # | CLO Description | Weightage (%) |
|---|---|---|
| CLO1 | Build a text-classification baseline and fine-tune a pretrained transformer, comparing them on held-out data. | 20 |
| CLO2 | Construct a retrieval-augmented generation system over Bangla and English documents and evaluate retrieval and answers on a written test set. | 25 |
| CLO3 | Implement a tool-using agent and a speech-to-text pipeline with pretrained models, including safety checks. | 20 |
| CLO4 | Develop an end-to-end language application with evaluation and cost estimate, and report and defend it. | 35 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA

| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| CLO1 | PLO5 | C4, P4 | K5, K6 | P1 | – | Guided notebooks | Weekly lab work, practical test |
| CLO2 | PLO4 | C5, P4 | K6, K8 | P1, P2 | A3 | Build-along, then independent evaluation | Weekly lab work, project |
| CLO3 | PLO5 | C4, P4 | K6, K7 | P1, P6 | A3 | Build-along, red-team exercise | Weekly lab work |
| CLO4 | PLO3 | C6, A3 | K6, K7 | P1, P3, P6 | A3, A5 | Proposal review, milestone check-ins | Project report, demo, individual viva |

### e. Course Content

| Week | Lab work | Deliverable or check | CLO |
|---|---|---|---|
| 1 | Set-up and Git repository; regular expressions, Unicode normalisation of Bangla text; compare subword tokenisers (token counts for Bangla versus English) | Notebook with tokeniser comparison | CLO1 |
| 2 | Baseline: TF-IDF + logistic regression on a Bangla news or sentiment dataset; macro-F1, confusion matrix, error analysis | Baseline results | CLO1 |
| 3 | Embeddings: fastText Bangla vectors and multilingual sentence embeddings; semantic similarity and nearest-neighbour search | Similarity notebook | CLO1, CLO2 |
| 4 | Token classification (NER) with a pretrained model; entity-level evaluation with seqeval | NER evaluation | CLO1 |
| 5 | Fine-tune a multilingual or Bangla BERT-style model on the week-2 task with Hugging Face `Trainer` (Colab GPU); compare with the baseline | Comparison table | CLO1 |
| 6 | LLM via a free-tier API or a local model through Ollama: zero- and few-shot classification of the same data, structured JSON output, latency and token-cost measurement | Three-way comparison: baseline, fine-tuned, prompted | CLO1, CLO3 |
| 7 | **Supervised practical test** (level 0): build and evaluate a text-classification pipeline on a new dataset | Graded on lab PCs | CLO1 |
| 8 | RAG part 1: load and clean PDFs and web text in Bangla and English, chunking, multilingual embeddings, vector store (Chroma or FAISS); write a 30-question evaluation set; measure retrieval recall@k | Index and retrieval evaluation | CLO2 |
| 9 | RAG part 2: answer generation with citations, hybrid search (BM25 + dense), re-ranking; answer correctness and faithfulness, LLM-as-judge checked against a human sample | RAG evaluation report | CLO2 |
| 10 | Agent with tools: function calling with three tools (RAG search, calculator, a date or timetable lookup), step limit, logged traces; prompt-injection test through a planted document. Project proposal due | Agent script, traces, one-page proposal | CLO3, CLO4 |
| 11 | Speech: Whisper (small model) on Bangla and English recordings, word error rate; speech → text → RAG pipeline; optional open TTS model | WER table and pipeline demo | CLO3 |
| 12 | Project milestone 1: data and baseline working | Milestone check | CLO4 |
| 13 | Project milestone 2: evaluation on the test set, failure analysis, cost estimate | Evaluation section in repository | CLO4 |
| 14 | Project report (with AI-use log, data licences, safety notes) and demonstration with a simple Gradio or Streamlit interface | Report and demo | CLO4 |
| 15 | **Individual viva** on project and lab work | Viva | CLO4 |

Project examples (individual or pairs, each viva-ed alone): a Bangla question-answering assistant for university regulations; a voice-driven FAQ bot; a Bangla–English document summariser with evaluation; a complaint classifier and router for a local organisation; a meeting-transcript summariser.

### f. Marks Distribution

| Component | Marks | AI level |
|---|---|---|
| Attendance | 10 | – |
| Weekly lab work recorded in Git (weeks 1–6, 8–11) | 20 | 3 |
| Supervised practical test (week 7) | 20 | 0 |
| Project: proposal 5, implementation and evaluation 15, report and demo 10 | 30 | 3, with AI-use log |
| Individual viva (week 15) | 20 | 0 |
| **Total** | **100** | |

Continuous evaluation = 40 (lab work 20, practical test 20); final project = 50 (project 30, viva 20). A student who cannot explain their submitted work receives no project marks. Higher-order share: about 80% of marks assess apply level and above.

### g. Tools, environment and AI-use level

- Python on Colab/Kaggle (free GPU for fine-tuning and Whisper) and lab PCs: Hugging Face Transformers, Datasets, Evaluate and PEFT; scikit-learn; sentence-transformers; Chroma or FAISS; rank-bm25; Whisper; Gradio or Streamlit.
- LLM access: a hosted API with a free tier, or a small open instruction model through Ollama on a lab PC. No student needs a payment card; the department keeps one shared fallback key for sections that exhaust free quotas.
- Students must not send personal data to hosted APIs; projects with personal data use a local model.
- AI-use levels: weekly work and project — level 3 (AI is the material; coding assistants allowed with a usage log); practical test and viva — level 0.

### h. Learning Materials

1. Daniel Jurafsky and James H. Martin, *Speech and Language Processing*, 3rd ed. draft (free online).
2. Lewis Tunstall, Leandro von Werra and Thomas Wolf, *Natural Language Processing with Transformers*, revised ed., O'Reilly, 2022.
3. Jay Alammar and Maarten Grootendorst, *Hands-On Large Language Models*, O'Reilly, 2024.
4. Hugging Face course and documentation; sentence-transformers, Chroma, Ollama and Whisper documentation.

## CSE-4851 — Wireless and Mobile Communication

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 7 (Option 1, Networks bundle; Option 2 or 3, Embedded and IoT bundle) | 0612 | 3 | 3 | Optional | CSE-3525 (Data Communication) | CSE-4852 (Wireless and Mobile Communication Lab) |

### What changes
- **No existing synopsis;** this is new content under the listed title. Prerequisite as set by the department plan (Data Communication).
- **Written to include** radio propagation and channel basics, modulation and multiple access as overview, the cellular concept from 2G to 5G, Wi-Fi, Bluetooth/BLE, LPWAN (LoRaWAN, NB-IoT), mobility management, planning and measurement, wireless security, satellite and emerging systems, and the Bangladesh telecom context.
- **Depth:** modulation and coding are taken from Data Communication and only reviewed; the emphasis is on systems and how they are deployed, measured and secured.
- **Added for jobs:** link-budget and coverage calculations, Wi-Fi design, and a view of careers with operators, vendors and ISPs in Bangladesh.

### a. Course Rationale
Almost every device a graduate builds or maintains connects over a radio link. This course explains how wireless channels behave, how cellular, Wi-Fi, Bluetooth and low-power networks are organised, how to plan and measure coverage, and how wireless systems are attacked and protected. It also describes the telecom industry students may enter in Bangladesh.

### b. Objectives
1. Explain radio propagation and compute a link budget.
2. Describe the architecture of cellular systems from 2G to 5G.
3. Design and assess a Wi-Fi network and compare it with BLE and LPWAN options.
4. Explain mobility management and mobile IP.
5. Evaluate wireless security and planning decisions for a stated scenario.

### c. Course Learning Outcomes (CLOs)
| # | CLO Description | Weightage (%) |
|---|---|---|
| 1 | Calculate path loss, link budget and coverage for a radio link | 25 |
| 2 | Describe and compare cellular generations, architectures and multiple-access methods | 25 |
| 3 | Design a WLAN and select Wi-Fi, BLE, LoRaWAN or NB-IoT for an application | 25 |
| 4 | Analyse mobility management, security threats and planning trade-offs | 25 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA
| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| 1 | PLO1, PLO2 | C3, C4 | K3 | – | – | Lecture, worked calculations | Mid-term |
| 2 | PLO1 | C2, C4 | K3, K4 | – | – | Lecture, comparative tables | Mid-term, quiz |
| 3 | PLO3, PLO5 | C5, C6 | K5, K6 | P1, P3 | – | Design cases | SEE Group A |
| 4 | PLO2, PLO6, PLO8 | C4, C5 | K4, K5, K7 | P3 | – | Case studies, assignment | SEE Group B |

### e. Course Content
**Section A (Mid-term, 30 marks)**
1. Wireless fundamentals: spectrum, antennas, free-space and log-distance path loss, fading, shadowing, link budget, SNR (CLO1)
2. Modulation, coding and multiple access (review and overview): FDMA, TDMA, CDMA, OFDM/OFDMA, MIMO (CLO2)
3. Cellular concept: frequency reuse, handoff, capacity, interference; 2G (GSM) architecture (CLO1, CLO2)

**Section B (SEE, 50 marks)** — Group A (20 marks)
4. 3G, 4G LTE and 5G NR: architecture, core network, slicing, use cases (CLO2)
5. Wi-Fi (802.11 family) and WLAN design: MAC, rates, channels, roaming, site survey; Bluetooth and BLE (CLO3)

Group B (30 marks)
6. LPWAN: LoRa and LoRaWAN, NB-IoT and LTE-M; choosing a technology (CLO3)
7. Mobility management, mobile IP; wireless network planning and performance measurement; wireless security (WPA3, SIM/authentication, attacks) (CLO4)
8. Satellite and emerging systems (LEO broadband, non-terrestrial networks, 6G ideas); Bangladesh telecom context and careers (CLO4)

| Week | Topics | CLO |
|---|---|---|
| 1 | Spectrum, antennas, path loss | 1 |
| 2 | Fading, shadowing, link budget | 1 |
| 3 | Modulation and multiple access overview | 2 |
| 4 | OFDM, MIMO overview | 2 |
| 5 | Cellular concept, reuse, handoff | 1, 2 |
| 6 | GSM architecture; revision; mid-term | 2 |
| 7 | 3G and LTE architecture | 2 |
| 8 | 5G NR: core, slicing, use cases | 2 |
| 9 | Wi-Fi: 802.11 MAC, standards, rates | 3 |
| 10 | WLAN design, channels, roaming; BLE | 3 |
| 11 | LoRaWAN, NB-IoT, LTE-M | 3 |
| 12 | Mobility management and mobile IP | 4 |
| 13 | Planning and performance measurement | 4 |
| 14 | Wireless security | 4 |
| 15 | Satellite and emerging systems; Bangladesh telecom industry and careers | 4 |

### f. Marks Distribution
| Component | Marks |
|---|---|
| Attendance | 10 |
| Class tests / assignments / quizzes | 10 |
| Mid-term (Section A) | 30 |
| Semester-end examination (Section B) | 50 |
| **Total** | **100** |

At least 60% of written marks test application, analysis, evaluation or design (link-budget problems, choosing a technology, reading a coverage report); at most 20% recall.

### g. Tools, environment and AI-use level
Python or MATLAB/Octave for calculations; Wireshark; free Wi-Fi analysers. No special hardware for lectures.

| Component | AI-use level |
|---|---|
| Tests, mid-term, SEE | 0 |
| Assignments | 2 (disclosed) |

### h. Learning Materials
- Rappaport, T. S. *Wireless Communications: Principles and Practice*, 2nd ed., Prentice Hall, 2002.
- Stallings, W. *Wireless Communications and Networks*, 2nd ed., Pearson, 2005; and Beard, C. and Stallings, W. *Wireless Communication Networks and Systems*, Pearson, 2016.
- Dahlman, E., Parkvall, S. and Sköld, J. *5G NR: The Next Generation Wireless Access Technology*, 2nd ed., Academic Press, 2020.
- Gast, M. *802.11 Wireless Networks: The Definitive Guide*, 2nd ed., O'Reilly, 2005.
- Documentation: IEEE 802.11 standard summaries; 3GPP specification overviews; Bluetooth Core Specification; LoRa Alliance LoRaWAN specification; BTRC (Bangladesh Telecommunication Regulatory Commission) publications.

## CSE-4852 — Wireless and Mobile Communication Lab

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 7 (Option 1 Lab, Networks bundle; Option 2 or 3 Lab, Embedded and IoT bundle) | 0612 | 1 | 2 | Optional | CSE-3525 (Data Communication) | CSE-4851 (Wireless and Mobile Communication) |

### What changes
- **No existing synopsis;** this is new content under the listed title.
- Practical work uses measurement, packet capture and simulation that need little equipment: Wi-Fi survey with laptops and phones, Wireshark, Python link budgets, ns-3 or GNU Radio/Octave, and ESP32 BLE and LoRa nodes.
- Includes a measurement or planning project.

### a. Course Rationale
Wireless behaviour is variable and must be measured. Students survey real Wi-Fi coverage, capture 802.11 frames, calculate and simulate links and run a BLE and a LoRa experiment, then plan or measure a small wireless deployment.

### b. Objectives
1. Survey and analyse a Wi-Fi network.
2. Capture and read 802.11 traffic.
3. Compute and simulate link and coverage models.
4. Build short-range and LPWAN nodes.
5. Complete a measurement or planning project and defend it.

### c. Course Learning Outcomes (CLOs)
| # | CLO Description | Weightage (%) |
|---|---|---|
| 1 | Survey Wi-Fi channels and coverage and interpret the results | 20 |
| 2 | Capture and analyse 802.11 frames with Wireshark | 15 |
| 3 | Compute link budgets and simulate modulation and a network scenario | 25 |
| 4 | Build and test BLE and LoRa nodes | 20 |
| 5 | Complete a measurement or planning project and defend it in a viva | 20 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA
| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| 1 | PLO4, PLO5 | C4, P3 | K6 | P1 | – | Guided field survey | Weekly lab |
| 2 | PLO4, PLO5 | C4 | K6 | – | – | Capture exercises | Weekly lab, practical test |
| 3 | PLO2, PLO5 | C4, C5 | K3, K6 | P1 | – | Python and simulation labs | Weekly lab, practical test |
| 4 | PLO3, PLO5 | C5, P4 | K5, K6 | P1 | A1 | Bench build | Weekly lab |
| 5 | PLO3, PLO4, PLO9, PLO10 | C6, P5 | K5, K7 | P1, P3 | A1 | Team project | Project, viva |

### e. Course Content
| Week | Lab work | Deliverable or check | CLO |
|---|---|---|---|
| 1 | Tools: Wi-Fi analyser, Wireshark monitor mode, Python setup | Tool checklist | 1 |
| 2 | Wi-Fi site survey: signal strength map of a room or floor | Heat map | 1 |
| 3 | Channel analysis: 2.4/5 GHz overlap, interference | Channel report | 1 |
| 4 | Wireshark on 802.11: beacons, probe, association, data | Annotated capture | 2 |
| 5 | Wireshark: WPA handshake, management frames (own network only) | Short report | 2 |
| 6 | Link budget and coverage calculations in Python | Notebook | 3 |
| 7 | **Supervised practical test** (survey reading and link-budget problem; no AI) | 15 marks | 1, 3 |
| 8 | Simulation of modulation (BPSK/QPSK, BER against SNR) in Octave or GNU Radio | BER plot | 3 |
| 9 | ns-3 (or similar): simple Wi-Fi scenario, throughput against distance | Plots | 3 |
| 10 | ns-3 or Python: simple cellular reuse and handoff model | Plots | 3 |
| 11 | BLE: advertise and read sensor data on ESP32 | Working node | 4 |
| 12 | LoRa point-to-point link: range and RSSI test (or recorded dataset if hardware is short) | Range table | 4 |
| 13 | Project: design, measurement plan | Plan | 5 |
| 14 | Project: collect data, analyse, write report | Draft report | 5 |
| 15 | Presentation and **individual viva** | Demo, viva | 5 |

Pass requirement: weeks 2–6 and 8–9 completed. Stretch work: GNU Radio with an SDR, LoRaWAN gateway.

### f. Marks Distribution
| Component | Marks |
|---|---|
| Attendance | 10 |
| Weekly lab work (Git repository) | 15 |
| Supervised practical test (week 7) | 15 |
| Quiz / report | 10 |
| Project and report | 30 |
| Individual viva | 20 |
| **Total** | **100** |

Continuous evaluation 40; final project 50. About 75% of marks are apply and above.

### g. Tools, environment and AI-use level
Laptops with Wi-Fi and monitor mode (a USB Wi-Fi adapter per pair if built-in is not supported), Wireshark, Python/Jupyter, Octave or GNU Radio, ns-3, ESP32 boards, LoRa modules (RFM95 or SX126x, a few pairs shared). Capture only networks the lab owns or has permission to test.

| Component | AI-use level |
|---|---|
| Weekly lab work | 2 |
| Practical test, viva | 0 |
| Project | 2 |

### h. Learning Materials
- Rappaport, T. S. *Wireless Communications: Principles and Practice*, 2nd ed., Prentice Hall, 2002.
- Gast, M. *802.11 Wireless Networks: The Definitive Guide*, 2nd ed., O'Reilly, 2005.
- Documentation: Wireshark User's Guide; ns-3 tutorial and manual; GNU Radio documentation; ESP-IDF BLE guide; LoRa Alliance specifications.

## CSE-4823 — Fault Tolerant System

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 8 (optional; may also run in 7) | 0619 | 3 | 3 | Optional | CSE-3521 (Computer Architecture) | CSE-4824 (Fault Tolerant System Lab) |

### What changes
- **New synopsis:** the current syllabus lists this optional title with its prerequisite (CSE-3521) but no content. It is written here as fault tolerance and reliability engineering for the Networks and Reliable Systems bundle (plan section 4).
- **Classical core included:** dependability concepts and taxonomy, fault models, hardware, information, time and software redundancy, error detection and recovery, checkpointing, and reliability and availability modelling (MTBF, reliability block diagrams, Markov models). These are the established content of a fault-tolerant systems course and use the probability from STAT-2311 and the hardware from CSE-3521.
- **Modern practice added:** fault-tolerant distributed systems (replication, consensus, Byzantine faults in outline), fault-tolerant storage (RAID, erasure coding), high-availability architectures in the cloud, resilience patterns, chaos engineering, and site-reliability practice (SLIs, SLOs, error budgets, incident response, blameless postmortems). These are what reliability, infrastructure and SRE roles ask for.
- **Plan links:** extends the system-design skill from CSE-3641 (plan section 3); shares cloud vocabulary with CSE-4819 but goes deeper into failure analysis and modelling rather than deployment tooling.

### a. Course Rationale
Hardware fails, software has bugs, networks partition and people make mistakes; systems that people depend on must keep working anyway. Fault-tolerance engineering gives the methods to quantify how reliable a system is, to add the right kind of redundancy, to detect and recover from errors, and to run services so that failures are rare, short and learnt from. The course joins the classical theory (redundancy, codes, Markov models) with the practice of modern cloud services (replication, failover, chaos experiments, SRE), so graduates can both calculate and operate reliability.

### b. Objectives
1. Describe faults, errors and failures precisely and classify real incidents.
2. Model and compute the reliability and availability of systems.
3. Apply redundancy, error-detection and recovery techniques at hardware, software and system level.
4. Analyse fault-tolerant distributed systems and storage.
5. Design highly available services and the operational practices that keep them reliable.

### c. Course Learning Outcomes (CLOs)
| # | CLO Description | Weightage (%) |
|---|---|---|
| 1 | Classify faults, errors and failures using the dependability taxonomy and fault models, applied to published incident reports | 10 |
| 2 | Calculate reliability and availability with failure-rate models, MTTF/MTTR/MTBF, reliability block diagrams and Markov models | 25 |
| 3 | Apply and compare hardware, information, time and software redundancy and error-detection and recovery techniques, including checkpointing | 25 |
| 4 | Analyse fault-tolerant distributed systems and storage (replication, consensus, Byzantine tolerance, RAID, erasure coding) under stated failures | 20 |
| 5 | Design and evaluate a high-availability cloud architecture with resilience patterns, SLOs, error budgets, chaos experiments and an incident-response process | 20 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA
| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| 1 | PLO2 | C4 | K3, K8 | P1 | – | Incident-report reading in class | Quiz, mid-term |
| 2 | PLO1, PLO2 | C4 | K2, K3 | P1, P3 | – | Worked problems, Python calculation demos | Class test, mid-term, SEE |
| 3 | PLO3 | C5 | K4, K5 | P1, P2 | – | Design comparison exercises | SEE |
| 4 | PLO2 | C4 | K4 | P1, P3 | – | Failure-scenario walk-throughs | SEE |
| 5 | PLO3, PLO6, PLO11 | C6 | K5, K6, K7 | P2, P6, P7 | A4 | Architecture studio, postmortem case studies | SEE, design assignment |

### e. Course Content

**Section A (mid-term, 30 marks; weeks 1–6)**
1. *Dependability concepts and fault models:* fault–error–failure chain; attributes (reliability, availability, safety, integrity, maintainability); means (prevention, tolerance, removal, forecasting); permanent, transient and intermittent faults; crash, omission, timing and Byzantine failures; evidence from field data (disk and memory errors, software and operator faults, cloud outage reports).
2. *Reliability and availability:* reliability function, failure rate and the bathtub curve; exponential and Weibull models; MTTF, MTTR, MTBF; series, parallel and k-out-of-n systems; reliability block diagrams; steady-state availability and "nines"; computing these in Python.
3. *Markov and fault-tree models:* continuous-time Markov chains for repairable systems (simplex, duplex, TMR with repair); coverage; fault-tree analysis; when each model is appropriate.

**Section B (SEE, 50 marks; weeks 7–15)**
Group A (20 marks)
4. *Redundancy:* hardware redundancy (duplication with comparison, TMR and NMR, voters, standby and hot spares); information redundancy (parity, Hamming and SEC-DED codes, CRC, ECC memory, checksums); time redundancy (retry, re-execution); software redundancy (N-version programming, recovery blocks, design diversity, defensive programming, watchdogs).
5. *Error detection and recovery:* heartbeats, timeouts, watchdogs and assertions; forward and backward recovery; checkpointing (coordinated and uncoordinated, the domino effect), message logging and rollback.

Group B (30 marks)
6. *Fault-tolerant distributed systems and storage:* failure detectors; primary–backup and state-machine replication; consensus (Paxos and Raft at concept level, the FLP result stated); Byzantine fault tolerance and the 3f+1 bound in outline; RAID levels, rebuild time and the risk of a second failure; erasure coding (Reed–Solomon) in distributed storage.
7. *High availability in the cloud and chaos engineering:* redundancy across availability zones and regions; load balancing and health checks; stateless services and auto-scaling; database failover; backup and disaster recovery (RPO, RTO; backup-and-restore, pilot light, warm standby, active–active); resilience patterns (timeouts, retries with exponential backoff and jitter, circuit breakers, bulkheads, rate limiting, graceful degradation); principles of chaos engineering.
8. *Site reliability engineering:* SLIs, SLOs and SLAs; error budgets and release decisions; alerting on symptoms; on-call; incident response and incident command; blameless postmortems; toil and automation; safety-critical systems in outline (avionics, automotive functional safety).

| Week | Topics | CLO |
|---|---|---|
| 1 | Fault–error–failure; dependability attributes and means | 1 |
| 2 | Fault and failure models; field data and real incident reports | 1 |
| 3 | Reliability function, failure rate, exponential and Weibull; MTTF, MTTR, MTBF | 2 |
| 4 | Series, parallel, k-out-of-n; reliability block diagrams; availability and nines | 2 |
| 5 | Markov models for repairable systems; coverage | 2 |
| 6 | Fault-tree analysis; choosing a model; Python calculations | 2 |
| 7 | Hardware redundancy: duplication, TMR/NMR, spares | 3 |
| 8 | Information, time and software redundancy | 3 |
| 9 | Error detection, recovery, checkpointing, message logging | 3 |
| 10 | Failure detectors, primary–backup, state-machine replication, consensus, Byzantine tolerance | 4 |
| 11 | RAID and rebuild risk; erasure coding in distributed storage | 4 |
| 12 | Multi-AZ and multi-region HA; load balancing, health checks; backup and DR strategies | 5 |
| 13 | Resilience patterns; chaos engineering | 5 |
| 14 | SLIs, SLOs, error budgets; alerting; on-call | 5 |
| 15 | Incident response, blameless postmortems; safety-critical systems; review | 1, 5 |

Every passing student must be able to compute the availability of a system from its block diagram, solve a two-state Markov model, explain why TMR fails when two modules fail, and write an SLO with its error budget. Stretch work: reliability of a k-out-of-n system with repair; reading a Byzantine fault-tolerance paper.

### f. Marks Distribution
| Bloom level | Attendance (10) | Class test / assignment (10) | Mid-term (30) | SEE (50) | Total |
|---|---|---|---|---|---|
| Remember / Understand | – | 1 | 6 | 9 | 16 |
| Apply | – | 4 | 14 | 15 | 33 |
| Analyse | – | 3 | 7 | 14 | 24 |
| Evaluate / Create | – | 2 | 3 | 12 | 17 |
| Affective (responding) | 10 | – | – | – | 10 |
| **Total** | **10** | **10** | **30** | **50** | **100** |

Higher-order (apply and above) marks: 74 of 90 written marks (82%); recall 16 of 90 (18%).

### g. Tools, environment and AI-use level
Python with NumPy and SciPy for reliability calculations; public postmortem reports from cloud providers as case material. All free; practical work is in CSE-4824.

| Component | AI-use level |
|---|---|
| Quizzes, class tests, mid-term, SEE | 0 |
| HA design assignment | 2 (disclosed; defended orally) |

### h. Learning Materials
**Text books**
1. Israel Koren, C. Mani Krishna, *Fault-Tolerant Systems*, 2nd ed., Morgan Kaufmann, 2020.
2. Betsy Beyer, Chris Jones, Jennifer Petoff, Niall Richard Murphy (eds.), *Site Reliability Engineering: How Google Runs Production Systems*, O'Reilly, 2016 (free at sre.google).

**Reference books**
1. Elena Dubrova, *Fault-Tolerant Design*, Springer, 2013.
2. Kishor S. Trivedi, *Probability and Statistics with Reliability, Queuing, and Computer Science Applications*, 2nd ed., Wiley, 2002.
3. Michael T. Nygard, *Release It! Design and Deploy Production-Ready Software*, 2nd ed., Pragmatic Bookshelf, 2018.
4. Casey Rosenthal, Nora Jones, *Chaos Engineering: System Resiliency in Practice*, O'Reilly, 2020.

**Papers and documentation**
- Algirdas Avižienis, Jean-Claude Laprie, Brian Randell, Carl Landwehr, "Basic Concepts and Taxonomy of Dependable and Secure Computing", *IEEE Transactions on Dependable and Secure Computing*, 2004.
- AWS Well-Architected Framework, Reliability Pillar.

## CSE-4824 — Fault Tolerant System Lab

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 8 (optional; may also run in 7) | 0619 | 1 | 2 | Optional | None listed (recommended: CSE-3632 Operating Systems Lab) | CSE-4823 (Fault Tolerant System) |

### What changes
- **New synopsis:** the current syllabus lists this lab with no content. It is the practical half of CSE-4823 as revised in this plan.
- **Content:** reliability calculations in Python (analytical and simulated), error-correcting codes with injected bit flips, health checks and load-balanced failover, database failover, resilience patterns, failure-injection and chaos experiments on containerised services, checkpoint and restart, a backup-and-restore drill, SLO-based alerting, and an incident simulation with a written blameless postmortem.
- **Hardware:** everything runs in containers on ordinary lab PCs; no special fault-injection hardware is needed.
- **Assessment:** follows the lab rule, with a supervised practical test and an individual viva.

### a. Course Rationale
Reliability is learnt by breaking things on purpose and measuring what happens. Students build a small replicated service, calculate how available it should be, then kill containers, slow networks and corrupt data to see whether it really is. They practise the routines of reliability teams: restore from backup against a clock, respond to an incident in assigned roles, and write a postmortem that finds causes without blaming people. These are the tasks of junior SRE, infrastructure and operations engineers.

### b. Objectives
1. Calculate reliability and availability and check them by simulation.
2. Build and measure failover and resilience mechanisms on containerised services.
3. Design and run controlled failure-injection experiments.
4. Recover data and work from backups and checkpoints within stated targets.
5. Handle an incident as a team and report it in a blameless postmortem.

### c. Course Learning Outcomes (CLOs)
| # | CLO Description | Weightage (%) |
|---|---|---|
| 1 | Compute reliability and availability in Python from block diagrams and Markov models, and verify them by Monte Carlo simulation | 20 |
| 2 | Configure health checks, load-balanced failover, database failover and resilience patterns, and measure recovery time and error rate | 25 |
| 3 | Design and run failure-injection and chaos experiments with a hypothesis, steady-state metric and limited blast radius, and interpret the results | 20 |
| 4 | Carry out checkpoint/restart and backup/restore with measured RPO and RTO | 15 |
| 5 | Respond to a simulated incident in an assigned team role, write a blameless postmortem, and defend own work in a viva | 20 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA
| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| 1 | PLO2, PLO5 | C4 | K2, K3 | P1 | – | Guided notebooks | Weekly lab, practical test |
| 2 | PLO3, PLO5 | C4, P4 | K5, K6 | P1, P2 | A1 | Build-and-break labs | Weekly lab |
| 3 | PLO4 | C5 | K4, K8 | P1, P3 | A3 | Experiment planning and execution | Experiment notes |
| 4 | PLO5 | C3, P4 | K6 | P1 | A1 | Timed drills | Weekly lab |
| 5 | PLO8, PLO9, PLO10 | C5, A3 | K7 | P2, P6 | A2, A4 | Game-day simulation, postmortem writing | Postmortem, viva |

### e. Course Content
| Week | Lab work | Deliverable or check | CLO |
|---|---|---|---|
| 1 | Environment with Docker Compose: HAProxy or Nginx load balancer, three replicas of a stateless API, PostgreSQL primary and replica, Redis, Prometheus and Grafana; Git repository | Running stack and dashboard | 2 |
| 2 | Reliability in Python I: series, parallel and k-out-of-n systems, availability; Monte Carlo check of each result | Notebook with analytic vs simulated values | 1 |
| 3 | Reliability in Python II: Markov model of a duplex system with repair solved with NumPy/SciPy; sensitivity to MTTR | Notebook and plot | 1 |
| 4 | Information redundancy: Hamming SEC-DED encoder and decoder; inject bit flips; checksums detect file corruption | Code and error-coverage table | 1 |
| 5 | Health checks and failover: readiness and liveness endpoints; kill replicas under load; measure error rate and recovery time | Measurement note | 2 |
| 6 | Database failover: asynchronous vs synchronous replication; promote the replica; measure RTO and lost writes | RTO/RPO table | 2, 4 |
| 7 | **Supervised practical test** (a reliability calculation in Python and a diagnosis of a failing service from logs and metrics; no AI) | Lab test, 20 marks | 1, 2 |
| 8 | Resilience patterns: timeouts, retries with exponential backoff and jitter, circuit breaker; reproduce a retry storm and stop it | Before/after comparison | 2 |
| 9 | Failure injection: Toxiproxy latency and loss between API and database; `docker pause` and `kill`; watch SLIs on the dashboard | Annotated dashboard captures | 3 |
| 10 | Chaos experiment designed by each pair: hypothesis, steady state, blast radius, abort condition; run with Chaos Toolkit or scripts | Experiment report | 3 |
| 11 | Checkpoint and restart of a long-running job; overhead against recovery time; checkpoint interval by Young's approximation | Measurement and calculation | 4 |
| 12 | Backup and restore drill: base backup with WAL archiving, point-in-time recovery against a clock; verify restored data | Drill log with measured RPO and RTO | 4 |
| 13 | SLIs and SLOs for the service; error budget; burn-rate alert in Prometheus | Alert rules and SLO document | 2, 5 |
| 14 | **Incident simulation** (game day): an unannounced fault is injected; teams respond with incident commander, operations and communications roles; timeline kept | Incident timeline | 5 |
| 15 | Blameless postmortem submission and **individual viva** | Postmortem, viva | 1–5 |

Every passing student must complete weeks 2–3, 5–6, 9 and 12. Stretch work: etcd/Raft cluster with leader kill, erasure-coded storage with MinIO.

### f. Marks Distribution
| Component | Marks |
|---|---|
| Attendance | 10 |
| Weekly lab work (Git repository, notes and measurements) | 20 |
| Supervised practical test (week 7) | 20 |
| Chaos experiment report, incident response and blameless postmortem | 35 |
| Individual viva | 15 |
| **Total** | **100** |

Continuous evaluation = 20 + 20 = 40; final examination/project = 35 + 15 = 50. About 85% of marks are apply and above.

### g. Tools, environment and AI-use level
Docker and Docker Compose, HAProxy or Nginx, PostgreSQL, Redis, Prometheus, Grafana, Toxiproxy, Chaos Toolkit, Python with NumPy and SciPy. All free and run locally. Lab PCs need 8 GB RAM (16 GB preferred).

| Component | AI-use level |
|---|---|
| Weekly lab work | 2 (logged; student explains every configuration and calculation) |
| Supervised practical test | 0 |
| Experiment report and postmortem | 2 (AI use disclosed) |
| Viva | 0 |

### h. Learning Materials
**Text books**
1. Betsy Beyer, Chris Jones, Jennifer Petoff, Niall Richard Murphy (eds.), *Site Reliability Engineering*, O'Reilly, 2016 (free at sre.google).
2. Betsy Beyer, Niall Richard Murphy, David K. Rensin, Kent Kawahara, Stephen Thorne (eds.), *The Site Reliability Workbook*, O'Reilly, 2018 (free at sre.google).

**Reference books**
1. Israel Koren, C. Mani Krishna, *Fault-Tolerant Systems*, 2nd ed., Morgan Kaufmann, 2020.
2. Casey Rosenthal, Nora Jones, *Chaos Engineering: System Resiliency in Practice*, O'Reilly, 2020.

**Official documentation**
- PostgreSQL documentation (continuous archiving and point-in-time recovery; high availability); HAProxy documentation; Prometheus alerting documentation; Toxiproxy and Chaos Toolkit documentation.

## CSE-4879 — Computer Interfacing

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 7 (Option 1, Embedded and IoT bundle; also offered in 8) | 0619 | 3 | 3 | Optional | CSE-3523 (Microprocessors, Microcontrollers and Embedded Systems) | CSE-4880 (Computer Interfacing Lab) |

### What changes
- **No existing synopsis.** The current syllabus lists the title only (optional list), so this is a new synopsis written under the title.
- **Prerequisite proposed:** CSE-3523 and its lab, since interfacing builds on registers, GPIO and serial buses. The department should confirm.
- **Content added in full:** bus and protocol principles, sensor/actuator interfacing, signal integrity, display and memory interfacing, device drivers (bare-metal and Linux), wireless interfaces, gateway and cloud connection, hardware design overview, and debugging with instruments.
- **Overlap managed:** CSE-3523 introduces UART/I2C/SPI at register level; this course goes deeper into protocol timing, electrical limits, CAN, USB and Ethernet, and system-level integration. CSE-4859 covers real-time software; this course stays at the device-connection layer.

### a. Course Rationale
A product is a set of parts that must talk to each other correctly. This course teaches how a processor connects to sensors, actuators, displays, memories, other boards and the cloud, and how to find and fix faults at the signal level. It serves firmware, IoT, robotics and hardware-test roles.

### b. Objectives
1. Explain the principles of interfacing: electrical levels, timing, handshaking and arbitration.
2. Select and use common buses and protocols and read their timing diagrams.
3. Interface sensors, actuators and displays and write drivers for them.
4. Connect devices to gateways and cloud services with MQTT and HTTP.
5. Test and debug interfaces with a logic analyser and oscilloscope.

### c. Course Learning Outcomes (CLOs)
| # | CLO Description | Weightage (%) |
|---|---|---|
| 1 | Analyse bus timing and electrical compatibility (levels, pull-ups, loading, signal integrity) | 20 |
| 2 | Compare and select protocols (UART, I2C, SPI, CAN, USB, Ethernet) for a stated requirement | 25 |
| 3 | Design driver software for sensors, actuators and displays on a microcontroller and Linux | 25 |
| 4 | Design a wireless and cloud-connected node with MQTT/HTTP | 20 |
| 5 | Diagnose interface faults from captured waveforms | 10 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA
| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| 1 | PLO1, PLO2 | C4 | K3, K4 | – | – | Lecture, timing-diagram exercises | Mid-term |
| 2 | PLO2, PLO3 | C4, C5 | K4, K6 | P1 | – | Comparative case studies | Mid-term, assignment |
| 3 | PLO3, PLO5 | C5, C6 | K5, K6 | P1, P3 | – | Code reading, driver design | SEE Group A |
| 4 | PLO3, PLO5 | C5, C6 | K5, K6 | P1, P3 | – | Design cases | SEE Group B |
| 5 | PLO4 | C4 | K6 | P1 | – | Captured-trace analysis | SEE Group B, class test |

### e. Course Content
**Section A (Mid-term, 30 marks)**
1. Interfacing principles: logic levels, pull-ups, open-drain, loading, level shifting, timing, handshaking, polling, interrupts, DMA (CLO1)
2. Buses and protocols I: parallel buses, UART/RS-232/RS-485, SPI, I2C: frames, timing, error handling (CLO1, CLO2)
3. Sensors and actuators: analogue and digital sensors, ADC/DAC and signal integrity, grounding, shielding, motor, relay and LED drivers (CLO1, CLO3)

**Section B (SEE, 50 marks)** — Group A (20 marks)
4. Buses and protocols II: CAN, USB, Ethernet basics; selecting a bus (CLO2)
5. Memory and displays: SRAM/flash/EEPROM/SD, LCD/OLED/e-paper; drivers (CLO3)

Group B (30 marks)
6. Device drivers: bare-metal driver structure, HAL layering, Linux on Raspberry Pi: GPIO, sysfs/libgpiod, spidev/i2c-dev, systemd service (CLO3)
7. Wireless and cloud: BLE, Wi-Fi, LoRa; MQTT and HTTP; IoT gateway design (CLO4)
8. Hardware design and test: schematic and PCB overview (KiCad), EMC basics, debugging with logic analyser and oscilloscope (CLO5)

| Week | Topics | CLO |
|---|---|---|
| 1 | Interfacing principles, logic levels, open-drain, loading | 1 |
| 2 | Timing, handshaking, polling, interrupts, DMA | 1 |
| 3 | UART, RS-232, RS-485 | 1, 2 |
| 4 | SPI and I2C | 2 |
| 5 | Sensors, ADC/DAC, signal integrity | 1, 3 |
| 6 | Actuators and drivers; mid-term | 3 |
| 7 | CAN bus | 2 |
| 8 | USB and Ethernet basics | 2 |
| 9 | Memory interfaces | 3 |
| 10 | Display interfaces | 3 |
| 11 | Bare-metal drivers and HAL | 3 |
| 12 | Raspberry Pi Linux: GPIO, spidev, i2c-dev, services | 3 |
| 13 | BLE, Wi-Fi, LoRa | 4 |
| 14 | Gateway, MQTT, HTTP, cloud dashboards | 4 |
| 15 | PCB overview, EMC basics, debugging with instruments | 5 |

### f. Marks Distribution
| Component | Marks |
|---|---|
| Attendance | 10 |
| Class tests / assignments / quizzes | 10 |
| Mid-term (Section A) | 30 |
| Semester-end examination (Section B) | 50 |
| **Total** | **100** |

At least 60% of written marks test application, analysis, evaluation or design (reading a logic-analyser trace, choosing a bus, finding a driver defect); at most 20% recall.

### g. Tools, environment and AI-use level
Logic-analyser software (Sigrok/PulseView), Wokwi, KiCad, Mosquitto, Raspberry Pi OS. Examples run on ESP32, STM32, Raspberry Pi.

| Component | AI-use level |
|---|---|
| Tests, mid-term, SEE | 0 |
| Assignments | 2 (disclosed) |

### h. Learning Materials
- Valvano, J. W. *Real-Time Interfacing to ARM Cortex-M Microcontrollers*, 2nd ed., self-published, 2014.
- Axelson, J. *USB Complete*, 5th ed., Lakeview Research, 2015 (reference chapters).
- Molloy, D. *Exploring Raspberry Pi: Interfacing to the Real World with Embedded Linux*, Wiley, 2016.
- Documentation: I2C-bus specification (NXP UM10204); Bosch CAN specification overview; Linux kernel GPIO/SPI/I2C documentation; Raspberry Pi hardware documentation; ESP-IDF Programming Guide; MQTT specification (OASIS); KiCad documentation.

## CSE-4880 — Computer Interfacing Lab

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 7 (Option 1 Lab; also offered in 8) | 0619 | 1 | 2 | Optional | CSE-3524 (Microprocessors, Microcontrollers and Embedded Systems Lab) | CSE-4879 (Computer Interfacing) |

### What changes
- **No existing synopsis;** this is a new synopsis under the listed title. The prerequisite is proposed and should be confirmed.
- Practical work centres on seeing signals: every interface is captured on a logic analyser before it is trusted.
- Builds on the boards of CSE-3524 and adds a Raspberry Pi, a CAN or RS-485 transceiver pair and a cloud dashboard.

### a. Course Rationale
Interfacing is learnt by capturing and reading real signals. Students write a small driver, build a sensor/actuator node, link two nodes over CAN or RS-485, run a Linux service on a Raspberry Pi and send node data to a dashboard.

### b. Objectives
1. Capture and decode protocol traffic with a logic analyser.
2. Write a driver for an I2C/SPI device.
3. Build a node and a multi-node link.
4. Deploy a Raspberry Pi service and a node-to-cloud pipeline, and explain it in a viva.

### c. Course Learning Outcomes (CLOs)
| # | CLO Description | Weightage (%) |
|---|---|---|
| 1 | Capture, decode and interpret UART, I2C and SPI traffic | 20 |
| 2 | Write and test a device driver from a datasheet | 25 |
| 3 | Build a sensor/actuator node and a CAN or RS-485 link | 20 |
| 4 | Develop a Raspberry Pi GPIO/Linux service and a node-to-cloud dashboard in a team project | 25 |
| 5 | Defend the work in a viva and document it | 10 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA
| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| 1 | PLO4, PLO5 | C4, P3 | K6 | P1 | – | Guided capture | Weekly lab, practical test |
| 2 | PLO3, PLO5 | C5, P4 | K5, K6 | P1 | – | Datasheet-led driver writing | Weekly lab, practical test |
| 3 | PLO3 | C5, P4 | K5 | P1 | A1 | Bench build | Weekly lab |
| 4 | PLO3, PLO9, PLO11 | C6, P5 | K5, K6 | P1, P3 | A1 | Team project | Project |
| 5 | PLO10 | C5, A3 | K8 | – | – | Viva | Viva |

### e. Course Content
| Week | Lab work | Deliverable or check | CLO |
|---|---|---|---|
| 1 | Logic analyser setup; capture GPIO and PWM | Annotated capture | 1 |
| 2 | UART: capture, baud and framing errors | Trace and note | 1 |
| 3 | I2C: scan, read a sensor register, decode a transaction | Decoded trace | 1 |
| 4 | SPI: read an ADC or flash ID; clock modes | Trace | 1 |
| 5 | Write an I2C sensor driver from the datasheet | Driver and test | 2 |
| 6 | Write an SPI display/ADC driver | Driver and test | 2 |
| 7 | **Supervised practical test** (capture and decode an unknown bus, small driver fix; no AI) | 15 marks | 1, 2 |
| 8 | Sensor/actuator node: ADC, relay, PWM, level shifting | Working node | 3 |
| 9 | RS-485 or CAN link between two nodes | Message exchange | 3 |
| 10 | Raspberry Pi GPIO with libgpiod; read I2C/SPI from Linux | Script | 4 |
| 11 | Raspberry Pi service (systemd) and logging | Service running | 4 |
| 12 | Node-to-cloud: MQTT broker and dashboard | Live dashboard | 4 |
| 13 | Project design and build | Block diagram, build log | 4 |
| 14 | Project test, debug by trace, README | Test log | 4, 5 |
| 15 | Demonstration and **individual viva** | Demo, viva | 4, 5 |

Pass requirement: weeks 1–6 and 10–12 completed. Stretch work: custom PCB in KiCad.

### f. Marks Distribution
| Component | Marks |
|---|---|
| Attendance | 10 |
| Weekly lab work (Git repository) | 15 |
| Supervised practical test (week 7) | 15 |
| Quiz / report | 10 |
| Project demonstration and report | 30 |
| Individual viva | 20 |
| **Total** | **100** |

Continuous evaluation 40; final project 50. About 75% of marks are apply and above.

### g. Tools, environment and AI-use level
Boards from CSE-3524, Raspberry Pi 4 or 5 (or Pi Zero 2 W; one per pair), USB logic analysers (8-channel, one per pair), CAN or RS-485 modules, SPI/I2C sensors, Sigrok/PulseView, KiCad. Section of about 30 students in pairs.

| Component | AI-use level |
|---|---|
| Weekly lab work | 2 |
| Practical test, viva | 0 |
| Project | 2 |

### h. Learning Materials
- Molloy, D. *Exploring Raspberry Pi*, Wiley, 2016.
- Valvano, J. W. *Real-Time Interfacing to ARM Cortex-M Microcontrollers*, 2nd ed., 2014.
- Documentation: Sigrok/PulseView; I2C-bus specification (NXP UM10204); Linux libgpiod and spidev docs; ESP-IDF; Mosquitto.

## CSE-4859 — Real Time Embedded Systems

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 8 (Option 2 or 3, Embedded and IoT bundle; also offered in 7) | 0619 | 3 | 3 | Optional | CSE-3523 (Microprocessors, Microcontrollers and Embedded Systems); CSE-3631 (Operating Systems) recommended | CSE-4860 (Real Time Embedded Systems Lab) |

### What changes
- **No existing synopsis;** this is new content under the listed title. Prerequisites are proposed and should be confirmed.
- **Builds on** CSE-3523, which already introduces RTOS ideas in one week. This course takes scheduling theory, synchronisation and timing analysis to a design-level depth.
- **Includes:** real-time concepts, software architecture, RTOS, scheduling (RMS, EDF) and schedulability analysis, priority inversion, timing, memory and power, embedded Linux overview, communication stacks, reliability and safety, testing, OTA update, TinyML overview, and case studies.
- **Kept at overview level:** MISRA C, safety standards, embedded Linux and TinyML. They are named, shown on small examples and given reading, not taught in full.

### a. Course Rationale
Embedded devices in vehicles, medical equipment and factories must respond within a stated time, run for years and be updated safely. This course teaches how to structure such software, check that deadlines can be met, avoid classical concurrency faults and make devices reliable and maintainable.

### b. Objectives
1. Define real-time constraints and classify tasks.
2. Design embedded software architectures and RTOS task sets.
3. Test schedulability with rate-monotonic and earliest-deadline-first analysis.
4. Apply synchronisation correctly and avoid priority inversion and deadlock.
5. Assess reliability, safety, update and security practice for an embedded product.

### c. Course Learning Outcomes (CLOs)
| # | CLO Description | Weightage (%) |
|---|---|---|
| 1 | Classify real-time requirements and choose a software architecture | 15 |
| 2 | Analyse task sets for schedulability (RMS, EDF) and response time | 30 |
| 3 | Design RTOS-based solutions with queues, semaphores and mutexes and diagnose priority inversion | 25 |
| 4 | Evaluate memory, power, latency and communication-stack choices for an embedded product | 15 |
| 5 | Assess reliability, safety, OTA and edge-AI aspects through case studies | 15 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA
| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| 1 | PLO1, PLO2 | C2, C4 | K3 | – | – | Lecture, examples | Mid-term |
| 2 | PLO2 | C4, C5 | K3, K4 | P1 | – | Worked analysis problems | Mid-term, SEE Group A |
| 3 | PLO3, PLO5 | C5, C6 | K4, K6 | P1, P3 | – | Code reading, design cases | SEE Group A, class test |
| 4 | PLO3, PLO7 | C5 | K5, K6 | P1 | – | Design exercises | SEE Group B |
| 5 | PLO3, PLO6, PLO8 | C5, C6 | K5, K7, K8 | P3 | – | Case-study discussion | SEE Group B, assignment |

### e. Course Content
**Section A (Mid-term, 30 marks)**
1. Real-time concepts: hard, firm and soft; deadlines, jitter, latency; worst-case execution time; periodic, aperiodic and sporadic tasks (CLO1)
2. Embedded software architecture: super-loop, interrupt-driven, event-driven, state machines, layered/HAL design, RTOS-based (CLO1)
3. RTOS: tasks, scheduling policies, queues, semaphores, mutexes, timers, event groups (CLO3)

**Section B (SEE, 50 marks)** — Group A (20 marks)
4. Scheduling theory: RMS and EDF, utilisation bounds, response-time analysis, priority inversion, priority inheritance/ceiling, deadlock (CLO2, CLO3)
5. Interrupt latency and timing analysis; memory management; power and low-power design (CLO4)

Group B (30 marks)
6. Embedded Linux overview; communication stacks (CAN, Ethernet, BLE/Wi-Fi, MQTT) in real-time designs (CLO4)
7. Reliability and safety: watchdogs, fault handling, defensive coding, MISRA C overview, functional-safety overview; testing and debugging; OTA update and secure boot (CLO5)
8. Edge AI (TinyML) overview and case studies in automotive, medical and industrial systems (CLO5)

| Week | Topics | CLO |
|---|---|---|
| 1 | Real-time concepts, deadlines, jitter, WCET | 1 |
| 2 | Task models; classification of requirements | 1 |
| 3 | Software architectures: super-loop, event-driven, state machines | 1 |
| 4 | RTOS tasks and scheduler | 3 |
| 5 | Queues, semaphores, mutexes, timers | 3 |
| 6 | Revision; mid-term | 1, 3 |
| 7 | RMS and EDF; utilisation bounds | 2 |
| 8 | Response-time analysis; priority inversion and inheritance | 2, 3 |
| 9 | Interrupt latency; timing measurement | 4 |
| 10 | Memory and power management | 4 |
| 11 | Embedded Linux overview; communication stacks | 4 |
| 12 | Reliability: watchdogs, fault handling, coding standards | 5 |
| 13 | Testing, debugging, OTA update, secure boot | 5 |
| 14 | TinyML and edge AI overview | 5 |
| 15 | Case studies: automotive, medical, industrial; review | 5 |

### f. Marks Distribution
| Component | Marks |
|---|---|
| Attendance | 10 |
| Class tests / assignments / quizzes | 10 |
| Mid-term (Section A) | 30 |
| Semester-end examination (Section B) | 50 |
| **Total** | **100** |

At least 60% of written marks test application, analysis, evaluation or design (schedulability calculations, finding a priority-inversion defect, choosing an architecture); at most 20% recall.

### g. Tools, environment and AI-use level
FreeRTOS and Zephyr documentation and examples, Wokwi, Tracealyzer or SEGGER SystemView (free tiers), Python for schedulability scripts. No hardware for lectures.

| Component | AI-use level |
|---|---|
| Tests, mid-term, SEE | 0 |
| Assignments | 2 (disclosed) |

### h. Learning Materials
- Buttazzo, G. C. *Hard Real-Time Computing Systems: Predictable Scheduling Algorithms and Applications*, 3rd ed., Springer, 2011.
- Valvano, J. W. *Real-Time Operating Systems for ARM Cortex-M Microcontrollers*, 2nd ed., self-published, 2015.
- Barr, M. and Massa, A. *Programming Embedded Systems*, 2nd ed., O'Reilly, 2006.
- Warden, P. and Situnayake, D. *TinyML*, O'Reilly, 2019.
- Documentation: FreeRTOS Reference Manual and Mastering the FreeRTOS Real Time Kernel; Zephyr Project documentation; ESP-IDF OTA guide; MISRA C overview material.

## CSE-4860 — Real Time Embedded Systems Lab

| Semester | ISCED | Credit Hours | Contact Hours/Week | Type | Prerequisite | Co-requisite |
|---|---|---|---|---|---|---|
| 8 (Option 2 or 3 Lab; also offered in 7) | 0619 | 1 | 2 | Optional | CSE-3524 (Microprocessors, Microcontrollers and Embedded Systems Lab) | CSE-4859 (Real Time Embedded Systems) |

### What changes
- **No existing synopsis;** this is new content. The prerequisite is proposed and should be confirmed.
- Runs FreeRTOS (Zephyr optional) on STM32 or ESP32 boards from CSE-3524; every concept in CSE-4859 is measured, not just described.
- Includes latency and jitter measurement, a priority-inversion experiment, low-power modes, an OTA update or TinyML demo, and a real-time control project.

### a. Course Rationale
Timing properties must be measured on hardware. Students build task sets, measure response, break and then repair a design, and finish with a control application whose deadlines they can show.

### b. Objectives
1. Build multi-task applications with an RTOS.
2. Measure latency and jitter with a logic analyser or trace tool.
3. Reproduce and fix priority inversion and race conditions.
4. Reduce power and deliver an update or an inference demo.
5. Complete and defend a real-time control project.

### c. Course Learning Outcomes (CLOs)
| # | CLO Description | Weightage (%) |
|---|---|---|
| 1 | Implement tasks, queues and semaphores on a board | 25 |
| 2 | Measure and analyse latency and jitter | 20 |
| 3 | Reproduce and resolve priority inversion and synchronisation defects | 20 |
| 4 | Implement low-power operation and an OTA or TinyML feature | 15 |
| 5 | Deliver and defend a real-time control project | 20 |

### d. Mapping of CLO–PLO–DL–KP–EP–EA
| CLO | PLO | DL | KP | EP | EA | Teaching–Learning Strategy | Assessment Strategy |
|---|---|---|---|---|---|---|---|
| 1 | PLO3, PLO5 | C3, P4 | K6 | P1 | – | Guided coding | Weekly lab, practical test |
| 2 | PLO4, PLO5 | C4, P4 | K6 | P1 | – | Instrumented measurement | Weekly lab |
| 3 | PLO2, PLO3 | C4, C5 | K4, K6 | P1 | – | Seeded-defect exercises | Practical test |
| 4 | PLO3, PLO5 | C5, P4 | K5, K6 | P1 | A1 | Guided build | Weekly lab |
| 5 | PLO3, PLO9, PLO11 | C6, P5 | K5 | P1, P3 | A1 | Pair project | Project, viva |

### e. Course Content
| Week | Lab work | Deliverable or check | CLO |
|---|---|---|---|
| 1 | FreeRTOS setup; two blinking tasks; priorities and delays | Task trace | 1 |
| 2 | Queues between tasks; producer–consumer | Working code | 1 |
| 3 | Semaphores and mutexes; ISR-to-task signalling | Working code | 1 |
| 4 | Software timers; event groups | Working code | 1 |
| 5 | Measure interrupt latency and task jitter (GPIO toggle, logic analyser) | Latency table | 2 |
| 6 | Effect of load and priorities on jitter; trace tool | Report | 2 |
| 7 | **Supervised practical test** (build a three-task design and measure its response; no AI) | 15 marks | 1, 2 |
| 8 | Priority-inversion experiment: reproduce, then fix with inheritance | Before and after traces | 3 |
| 9 | Race condition and deadlock: find and fix a seeded defect | Fix and explanation | 3 |
| 10 | Low-power modes; measure current | Current against mode table | 4 |
| 11 | OTA update (ESP32) or TinyML inference demo (keyword or gesture) | Working demo | 4 |
| 12 | Project design: task model, timing budget | Design note | 5 |
| 13 | Project build: sensor–control loop with deadline | Running system | 5 |
| 14 | Project test: jitter, watchdog, fault injection; README | Test log | 5 |
| 15 | Demonstration and **individual viva** | Demo, viva | 5 |

Pass requirement: weeks 1–6 and 8 completed. Stretch work: Zephyr port, EDF scheduler prototype.

### f. Marks Distribution
| Component | Marks |
|---|---|
| Attendance | 10 |
| Weekly lab work (Git repository) | 15 |
| Supervised practical test (week 7) | 15 |
| Quiz / report | 10 |
| Project demonstration and report | 30 |
| Individual viva | 20 |
| **Total** | **100** |

Continuous evaluation 40; final project 50. About 75% of marks are apply and above.

### g. Tools, environment and AI-use level
STM32 Nucleo or Blue Pill, ESP32; USB logic analyser; USB power meter or multimeter; FreeRTOS, ESP-IDF, STM32CubeIDE, SEGGER SystemView or Tracealyzer (free tiers); Edge Impulse (free tier) or TensorFlow Lite Micro. One board per pair, about 15 per section.

| Component | AI-use level |
|---|---|
| Weekly lab work | 2 |
| Practical test, viva | 0 |
| Project | 2 (level 3 allowed if the TinyML option is chosen) |

### h. Learning Materials
- Barry, R. *Mastering the FreeRTOS Real Time Kernel* (free, freertos.org).
- Valvano, J. W. *Real-Time Operating Systems for ARM Cortex-M Microcontrollers*, 2nd ed., 2015.
- Warden, P. and Situnayake, D. *TinyML*, O'Reilly, 2019.
- Documentation: FreeRTOS Reference Manual; ESP-IDF OTA and low-power guides; STM32 reference manuals; Zephyr documentation.

