# Mathematics and Statistics Service Courses — Recommendations

**Status: recommendations to the Department of Mathematics and the Department of Statistics (or the offering departments).** These courses belong to other departments. Under rule 4 of `../00-revised-plan.md` the CSE department may move them and recommend topics and delivery, but does not rewrite their synopses. Titles, codes, credits and contact hours stay as they are. Nothing below changes a synopsis until the offering department agrees.

| Course | Semester (revised plan) | Credits | Moved? |
|---|---|---|---|
| MATH-1107 Mathematics I (Differential and Integral Calculus) | 1 | 3 | No |
| MATH-1207 Mathematics II (Geometry and Differential Equations) | 2 | 3 | No |
| MATH-2307 Mathematics III (Matrices, Linear System of Equations and Vector Analysis) | 3 | 3 | No |
| STAT-2311 Probability and Statistics | 3 | 2 | No |
| MATH-2407 Mathematics IV (Complex Variable, Fourier Analysis and Z-transform) | 4 | 3 | No |

## Why the CSE department is asking

In the revised plan, Numerical Methods moves to semester 4 and Artificial Intelligence to semester 5, and every student now takes machine learning, deep-learning basics and large language models. These courses lean on calculus, linear algebra, probability and Fourier analysis earlier and harder than before. CSE teachers currently re-teach parts of this mathematics because students meet it without any link to computing. The recommendations below keep each course's mathematical core and ask mainly for emphasis, examples and delivery that make the link visible.

## General recommendations (all five courses)

1. **One computing-flavoured example per week**, chosen jointly with CSE (examples are suggested per course below).
2. **Short teacher-run demonstrations** (5–10 minutes) in Python on Google Colab, or in GeoGebra/Desmos or a spreadsheet, to show a result numerically or graphically. Students are not assessed on programming in these courses, except where noted for STAT-2311.
3. **Problem sheets drawn from CSE contexts** (graphics, networks, data, algorithms, circuits), built as a shared bank by a Mathematics teacher and a CSE teacher.
4. **A joint CSE–Mathematics (or CSE–Statistics) coordinator per course**, who meets the teacher before the semester to agree examples and once after it to review student results.
5. **Free tools instead of MATLAB.** The current MATH-2307 and MATH-2407 synopses mention MATLAB; Python (NumPy, SciPy, Matplotlib) or GNU Octave does the same work without a licence and matches what students use from semester 3.
6. **At least one examination question per paper set in a computing context**, so students see that the mathematics is examined as it will be used.

## MATH-1107 Mathematics I (Differential and Integral Calculus) — semester 1

**(a) Later CSE courses that use it:** CSE-4745/4746 Numerical Methods (Taylor series and truncation error, Newton's method, numerical integration — semester 4); STAT-2311 (continuous distributions); CSE-3635 Artificial Intelligence (derivatives, chain rule and gradients behind model training — semester 5); CSE-4747 Mathematical Analysis for CS (multivariate calculus, optimisation — semester 7); CSE-2421 Computer Algorithms (growth rates, limits); CSE-4741 Computer Graphics (curves); EEE-1121 Basic Electrical Engineering.

**(b) Topics to include or emphasise**
1. Limits and rates of growth of functions (compare *n*, *n* log *n*, *n*², 2ⁿ) — the basis of algorithm analysis.
2. The derivative as a rate and as a local linear approximation; the chain rule (later: backpropagation).
3. Taylor and Maclaurin series with the remainder as an error bound (later: truncation error in numerical methods).
4. Partial derivatives and the gradient; maxima and minima of functions of two variables (later: gradient descent).
5. A first look at constrained optimisation with Lagrange multipliers.
6. The definite integral as accumulated area, with the limit-of-a-sum view (later: probability densities and numerical integration).
7. Double integrals over simple regions (later: joint probability).

**(c) Topics that can be shortened:** Leibniz theorem and long successive-differentiation drills; reduction formulas and successive reduction; the more specialised trigonometric integration techniques; surfaces and volumes of revolution (one lecture); Gamma and Beta functions (state and use, little derivation).

**(d) Suggested delivery:** semester-1 students know only C, so demonstrations are run by the teacher (Desmos or GeoGebra, or a short Python notebook shown on screen). Weekly computing examples: Newton's method for a square root; growth of loop counts; gradient of a simple "error" surface; area under a curve estimated by rectangles. One assignment may ask students to verify a hand result with a free graphing tool.

## MATH-1207 Mathematics II (Geometry and Differential Equations) — semester 2

**(a) Later CSE courses that use it:** CSE-4741/4742 Computer Graphics (coordinate transformations, lines and planes in 3-D — semester 7); CSE-4875 Pattern Recognition and Image Processing (camera geometry); CSE-4745/4746 Numerical Methods (ODE initial-value problems — semester 4); EEE-1221 Electronics and EEE-2421 Electrical Drives (circuit and motor equations — semesters 2 and 5); CSE-3523 embedded control; CSE-4747 (Markov and birth–death models use differential equations).

**(b) Topics to include or emphasise**
1. Translation and rotation of axes, written as matrix operations where possible (a preview of graphics transformations).
2. Lines and planes in three dimensions: direction vectors, normals, angle and distance between line and plane, intersection of a line with a plane (ray–plane intersection in graphics).
3. First-order ODEs as models: exponential growth and decay, logistic growth, Newton's cooling, RC circuits.
4. Second-order linear ODEs with constant coefficients: RLC circuits and spring–mass systems; the meaning of under-, over- and critically damped responses.
5. Systems of first-order ODEs (predator–prey, SIR epidemic model) — introduced qualitatively, leading to the numerical solution in CSE-4745.
6. Direction fields and the idea that most real ODEs are solved numerically.

**(c) Topics that can be shortened:** pair of straight lines and the general second-degree equation; systems of circles; Bessel functions and Legendre polynomials (mention only); Charpit's method and nonlinear PDEs; the "short method" drills for PDEs with constant coefficients.

**(d) Suggested delivery:** teacher demonstrations with GeoGebra 3-D for the geometry, and a short Python notebook plotting ODE solutions and direction fields. Weekly computing examples: rotating a polygon on screen; finding where a ray hits a plane; battery discharge; the spread of a rumour on a social network as logistic growth. Problem sheets drawn from circuits and graphics.

## MATH-2307 Mathematics III (Matrices, Linear System of Equations and Vector Analysis) — semester 3

**(a) Later CSE courses that use it:** CSE-4745/4746 Numerical Methods (elimination, LU, iterative solvers, eigenvalues — semester 4, the very next semester); CSE-3635/3636 Artificial Intelligence (vectors, matrices, embeddings — semester 5); CSE-4741 Computer Graphics (transformation matrices, homogeneous coordinates); CSE-4747 (projections, eigen-decomposition, SVD, PCA, Markov chains — semester 7); all AI optional courses (CSE-4877, 4871, 4875, 4867); CSE-2421 (adjacency matrices of graphs).

**(b) Topics to include or emphasise**
1. Matrices as linear transformations: 2-D and 3-D rotation, scaling, shear, and homogeneous coordinates for translation.
2. Gaussian elimination, echelon form, rank and the structure of solution sets (unique, none, infinitely many).
3. Vector spaces, subspaces, span, basis, dimension and linear independence, with data examples (feature vectors).
4. Inner products, norms, orthogonality, projections, Gram–Schmidt and least squares (line fitting as projection).
5. Eigenvalues and eigenvectors, diagonalisation, with Markov-chain steady states and PageRank as examples.
6. LU and QR factorisations as the way computers actually solve systems; the SVD idea, with image compression and PCA demonstrated (not proved).
7. Gradient and directional derivative from vector calculus (the direction of steepest ascent).

**(c) Topics that can be shortened:** adjoint method for the inverse and Cramer-style hand computation of large determinants; comparison/reciprocal and decision matrices (outside the course's core); proofs of the Cayley–Hamilton theorem; cylindrical and spherical coordinates (brief); line, surface and volume integrals and the Green, Stokes and divergence theorems (state and apply to one example each — they are used little in CSE outside physics).

**(d) Suggested delivery:** replace the MATLAB sessions in the current synopsis with short NumPy demonstrations on Colab — students are learning Python in Data Structures Lab in the same semester, so the demonstrations reinforce it. Weekly computing examples: rotating a 3-D model; solving a small resistor network; fitting a straight line to measured data; PageRank on a six-page web; compressing a photo with the SVD. Coordinate with the CSE-4745 teacher so that semester 4 can start from elimination and eigenvalues without re-teaching them.

## MATH-2407 Mathematics IV (Complex Variable, Fourier Analysis and Z-transform) — semester 4

**(a) Later CSE courses that use it:** CSE-3525 Data Communication (spectra, bandwidth, modulation, sampling — semester 5); CSE-4875/4876 Pattern Recognition and Image Processing (2-D Fourier transform and frequency-domain filtering); CSE-4867/4868 Speech and Language Processing (spectrograms and log-mel features); CSE-3635 and CSE-4871 (convolution as the operation behind convolutional networks); EEE-2421 Electrical Drives and CSE-3523 embedded control (Laplace transform, transfer functions); CSE-3633 Computer Networks (signals on links).

**(b) Topics to include or emphasise**
1. Complex numbers, Euler's formula and phasors; roots of unity (the basis of the FFT).
2. Fourier series and frequency spectra of periodic signals; symmetry; harmonic analysis.
3. Fourier transform and its main properties (linearity, shift, scaling, duality).
4. Convolution, impulse and step functions, and the convolution theorem.
5. Sampling, the sampling theorem and aliasing; the discrete Fourier transform and the FFT (add as a bridge to computing).
6. **Z-transform** — named in the course title but absent from the current content: definition, region of convergence, properties, inverse by partial fractions, and solving difference equations (digital filters, recurrence relations).
7. Laplace transform for circuits and control (transfer functions, solving initial-value problems).

**(c) Topics that can be shortened:** set theory, De Morgan's theorem, functions and relations (already in CSE-1223 Discrete Mathematics in semester 3); bilinear and inversion mappings; complex integration, Cauchy's integral formula and the residue theorem (keep statement and one application, e.g. evaluating a real integral or the inverse Z-transform); the separate MATLAB week.

**(d) Suggested delivery:** NumPy/SciPy demonstrations on Colab — the FFT of a recorded voice clip, filtering hum out of an audio signal, the 2-D FFT of an image, aliasing when a signal is under-sampled. Weekly computing examples come from audio, images and communication links. The joint coordinator should include the Data Communication teacher (semester 5), who uses this material first.

## STAT-2311 Probability and Statistics — semester 3 (2 credits)

**(a) Later CSE courses that use it:** CSE-3635/3636 Artificial Intelligence (Bayes' rule, naive Bayes, Bayesian networks, model evaluation — semester 5); CSE-4745 (least squares and regression — semester 4); CSE-4747 (random variables, estimation, Markov chains, queueing — semester 7; STAT-2311 is its listed prerequisite); CSE-4877/4878 Machine Learning and Data Mining (exploratory analysis, correlation, hypothesis tests for comparing models); CSE-3633/3634 Computer Networks (measurement); CSE-3641/3642 Software Engineering (A/B testing, metrics); CSE-4800 Project/Thesis (experimental design and analysis of results).

**(b) Topics to include or emphasise**
1. Descriptive statistics and visualisation of a real dataset (histogram, box plot, scatter plot) — the student's first exploratory data analysis.
2. Conditional probability, independence and Bayes' theorem with computing examples (spam filtering, diagnostic tests, fault detection).
3. Discrete and continuous random variables, expectation and variance; binomial, Poisson, geometric, exponential and normal distributions (Poisson and exponential for arrivals at a server).
4. Sampling distributions and the central limit theorem, shown by simulation.
5. Estimation and confidence intervals.
6. Hypothesis testing (one- and two-sample *t*-tests, test of proportions, chi-square test of independence), p-values and their misuse, with an A/B test as the running example.
7. Correlation and simple linear regression with residual analysis; a first look at multiple regression.

**(c) Topics that can be shortened:** history, origin and limitations of statistics; preparation of questionnaires and schedules; detailed properties of geometric and harmonic means; quantile graphics drills; skewness and kurtosis formulas (interpret only); analysis of variance (one-way, briefly). Also: the current synopsis lists **STAT-1201 (Statistics)** as both prerequisite and co-requisite, but no such course exists in the CSE programme; we recommend "Prerequisite: MATH-1107" and no co-requisite.

**(d) Suggested delivery:** deliver the course on real data with Python (Pandas, Matplotlib, `scipy.stats` on Colab) or, where the teacher prefers, a spreadsheet (LibreOffice Calc or Google Sheets). For most students this is their **first contact with data analysis**, and the revised plan lists it as a recommended place where Python is used in semester 3, beside the Python weeks of Data Structures Lab. Suggested pattern within the existing 2 contact hours: about 75 minutes of concept and worked problems, and 25 minutes of teacher-run analysis of a dataset (student results, Chattogram weather, mobile data prices, server response times). Two short take-home notebooks or spreadsheets (assignments) let students repeat the analysis; examinations stay on paper. Problem sheets drawn from software, networks and data contexts; a joint CSE–Statistics coordinator per offering.
