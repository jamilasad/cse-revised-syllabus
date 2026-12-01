# Physics, Chemistry and Engineering Drawing: Recommendations to the Offering Departments

**Status.** These courses belong to other departments. This note does not rewrite their synopses. It states what the CSE department recommends the offering departments consider, with the semester moves already set in `../00-revised-plan.md`. All items below are **recommendations to the offering departments**, to be agreed with their course coordinators. Content and examples are the offering department's decision.

Semester placement (revised): PHY-1101 in S1, PHY-1201 and PHY-1204 in S2, ME-2412 in S1 (moved from S4), CHEM-2301 in S6 (moved from S3). Credits and contact hours are unchanged.

---

## PHY-1101 Physics I (Mechanics, Waves, Heat and Thermodynamics) [S1, 3 cr]

Existing synopsis: rigid-body dynamics, gravitation, introductory quantum mechanics, waves, oscillation, heat and thermodynamics (entropy, Maxwell relations), interference, diffraction and polarisation.

**(a) Later courses that use it.** EEE-1121 (oscillation and resonance link to RLC circuits); EEE-1221 and CSE-2323 (physical limits of devices); CSE-3523 and EEE-2421 (motion, torque and sensors); CSE-3525/CSE-4851 (waves, Doppler, interference); MATH-1107 and MATH-1207 (differential equations from oscillators).

**(b) Topics to include or emphasise.**
1. Simple, damped and forced oscillation and resonance, as the model for RLC circuits, filters and crystal clocks.
2. Waves: superposition, standing waves, phase and group velocity, Doppler effect, as preparation for signals and wireless communication.
3. Thermodynamics of computing: heat generation, power density, cooling of chips and data centres, entropy and the idea of the Landauer limit as a short enrichment topic.
4. Rotational motion, torque and moment of inertia with a motor and flywheel example (later used in motor drives).
5. Interference and diffraction in optical storage, fibre and antennas arrays at an introductory level.
6. Uncertainty and measurement: errors, significant figures, fitting a line, as a base for instrumentation.
7. Introductory quantum ideas (wave function, energy levels) kept brief and linked to semiconductors and to Physics II.

**(c) Topics that can be shortened.** Gravitation detail (Kepler laws, spherical-shell potentials), compound pendulum, optical aberrations (spherical, coma, astigmatism), Maxwell relations and Third Law, N-slit diffraction detail, polarisation by double refraction.

**(d) Delivery approach.** Use computing-flavoured examples (heat in a processor, resonance in a power-supply filter, signal waves). Use PhET simulations (waves, oscillators, heat, interference) before or after each topic. Where possible, let students record data with phone sensors (accelerometer, microphone, light) and plot it in Python, which also practises the Python skill planned for the programme. A joint coordinator from CSE should review examples each year.

---

## PHY-1201 Physics II (Electromagnetism, Optics and Modern Physics) [S2, 3 cr]

Existing synopsis: electric charge and potential, Gauss's law, magnetic field and induction, Hall effect, RC circuits, crystal structure and Miller indices, defects and bonds, energy bands, special relativity, modern physics, radioactivity.

**(a) Later courses that use it.** EEE-1221 Electronics (band theory, p–n junctions); EEE-1121/EEE-1122 (fields, induction, capacitors); CSE-2323 Digital Logic Design (transistors); EEE-2421 (induction, motors); CSE-3525 and CSE-4851 (electromagnetic waves); CSE-4743 (side channels, hardware security awareness).

**(b) Topics to include or emphasise.**
1. Electric field, potential and capacitance with parallel-plate and dielectric examples used in memory cells and touch screens.
2. Magnetic force, Faraday and Lenz laws, inductance, Hall effect (sensor), as base for motors, transformers and sensors.
3. Electromagnetic waves and Maxwell equations at the level needed to explain antennas, signals and wireless links.
4. Semiconductor physics: energy bands, intrinsic and doped silicon, carriers, p–n junction, preparing for diodes and MOSFETs.
5. Optics for communication: refraction, total internal reflection, optical fibre, lasers and photodiodes, LEDs and displays.
6. Photoelectric effect and de Broglie waves, linked to image sensors and solar cells.
7. A short quantum-computing awareness unit: superposition, measurement, qubits as two-level systems (about one week, no heavy mathematics).
8. Radioactivity and relativity kept as brief modern-physics topics.

**(c) Topics that can be shortened.** Nuclear fission and fusion detail, decay-chain calculations, Zeeman effect, relativistic mass and momentum calculations, Miller-index calculations beyond the cubic system, detailed cohesive-energy calculation.

**(d) Delivery approach.** Use PhET (circuits, Faraday's law, semiconductors, quantum waves, optics) and free circuit simulators for the electromagnetism topics. Connect each unit to a device the student will meet: capacitor in a memory cell, Hall sensor on an Arduino, fibre in a data centre. Joint teaching notes between Physics and EEE staff would avoid repeating induction and RC circuits in EEE-1121.

---

## PHY-1204 Physics II Lab [S2, 1.5 cr]

Existing synopsis: experiments on electricity, sound and properties of matter (Wheatstone network, meter bridge, post office box, stationary waves, interference of sound, gravity measurement).

**(a) Later courses that use it.** EEE-1122, EEE-1222 and EEE-2422 (measurement habits, error reporting, instruments); CSE-3524 (sensors, data logging).

**(b) Topics to include or emphasise.**
1. Measurement, uncertainty and error propagation as a routine part of every experiment.
2. Resistance and bridge measurements (keep Wheatstone and meter bridge), tied to sensors.
3. RC charge and discharge measured with a microcontroller or oscilloscope.
4. Magnetic induction experiment (coil and magnet) with data logging.
5. Sound and standing waves measured with a phone microphone and a frequency app.
6. Semiconductor and LED experiments: I–V curve of a diode and LED, Planck's constant estimate from LED threshold voltage.
7. Photoelectric or photodiode response to light intensity (inverse-square law).
8. Data analysis in Python or a spreadsheet: line fitting, residuals, a short report.

**(c) Topics that can be shortened.** Repeating several bridge methods (post office box in addition to meter bridge), long manual calculation of gravity by pendulum variants, handwritten tabulation beyond what the analysis needs.

**(d) Delivery approach.** Use phone sensors and Arduino or ESP32 boards for data capture in at least half of the experiments. Ask students to plot and fit in Python. Keep a supervised practical test and a viva, as in CSE labs. Coordinate with EEE-1122 so that bench instruments are introduced once.

---

## CHEM-2301 Chemistry [S6, moved from S3, 3 cr]

Existing synopsis: periodic table, chemical bonds, transition elements, electrochemistry, solutions and colligative properties, chemical equilibrium, kinetics, surface chemistry and colloids.

**(a) Later courses that use it.** EEE-2421 (batteries, sensors, corrosion in electrical systems); CSE-3523 and CSE-4879 (power sources and sensors in embedded systems); CSE-4805 (ethical and environmental issues: e-waste); optional embedded and IoT courses (battery life).

**(b) Topics to include or emphasise.**
1. Periodic trends and bonding applied to semiconductors (silicon, germanium, gallium arsenide) and dopants.
2. Materials of electronics: conductors, insulators, solder, copper and aluminium, rare-earth elements in magnets and displays.
3. Electrochemistry applied to batteries and energy storage: Li-ion, lead-acid, fuel cells, charge/discharge, ageing and safety.
4. Display and storage materials: LCD and OLED principles, magnetic and flash storage materials (overview).
5. Corrosion and surface protection of metals and printed circuit boards; solder and flux chemistry.
6. E-waste, hazardous substances (RoHS idea), recycling and environmental impact of electronics manufacture, including the context in Bangladesh.
7. Kinetics and thermodynamics applied to battery degradation and heat; Arrhenius relation as the basis for reliability testing at high temperature.

**(c) Topics that can be shortened.** Long treatment of transition and inner-transition element properties, detailed colligative-property calculations, distribution law and solvent extraction, adsorption isotherm derivations, preparation of colloids.

**(d) Delivery approach.** Students now take the course in their third year, after the electronics, microcontroller and instrumentation courses, so examples can build on hardware they have used. Use computing-related examples (smartphone battery, power bank, chip manufacturing steps). Use PhET (battery, molecule and reaction simulations) and virtual-lab simulations to replace unavailable wet labs. Take a short visit or video of an e-waste recycling process where possible. A shared case study with CSE-4805 or EEE-2421 on battery safety and e-waste could be set once per year.

---

## ME-2412 Engineering Drawing Lab [S1, moved from S4, 1 cr]

Existing synopsis: drawing instruments and conventions, orthographic and isometric projection, dimensioning, introduction to CAD (AutoCAD or another), layers, plotting, final drawing project.

**(a) Later courses that use it.** EEE-1222 (schematics); CSE-2323/2324 (circuit and block diagrams); CSE-3524, EEE-2422 (enclosures, wiring); CSE-3529 (modelling and diagrams); CSE-4800 Project/Thesis (hardware projects, figures and block diagrams); embedded and IoT options (PCB design).

**(b) Topics to include or emphasise.**
1. Reading orthographic and isometric drawings, kept brief (about three weeks in all).
2. Dimensioning, tolerance and fits at a basic level, relevant to enclosures and printed boards.
3. 2D CAD in a free tool (LibreCAD, FreeCAD Draft, or QCAD) instead of a licensed package.
4. Electrical and electronic schematic drawing and symbols (KiCad schematic editor), with a simple PCB layout in KiCad.
5. Block diagrams, flow diagrams and system diagrams with a free tool (draw.io / diagrams.net).
6. Basic 3D modelling (FreeCAD or Fusion personal-use alternative with a free licence) to make a small enclosure or bracket.
7. Preparing a part for 3D printing: export, slicing and print tolerances.
8. Documentation habit: drawing numbers, revision, title block, storing drawings in Git.

**(c) Topics that can be shortened.** Projection of points, lines and planes, long manual drafting practice, many isometric exercises on complex objects, hand lettering.

**(d) Delivery approach.** Place the course in S1 so that schematics are drawn before the Electronics and Digital Logic labs of S2–S3. Make each student produce a small project drawing set: a schematic, a PCB layout and a 3D enclosure for a circuit they will meet in EEE-1222 or CSE-3524. Use free software only, so that the lab does not depend on licences. Appoint a joint coordinator from CSE and ME, and keep the final project as a supervised drawing with a viva.

---

## General notes for all five courses

- **AI use.** The CSE department's AI-use levels apply to CSE and EEE courses only. The offering departments may adopt similar rules.
- **Joint coordinator.** A named CSE contact for each course would help keep examples current.
- **Dependencies.** The move of ME-2412 to S1 breaks no prerequisite in the current syllabus; the physics and chemistry courses stay in their current semesters.
- **No change to credits or contact hours** is proposed.
