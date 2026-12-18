# Differential Equations course structure (Euler). Follows Jiri Lebl, Notes on Diffy Qs (v6.0, CC BY-SA 4.0).
UNITS = [
 (1, 'Introduction to Differential Equations', '0.2, 0.3, 1.1, 1.2', 'What an ODE is, classification, integrals as solutions, slope fields, existence and uniqueness', [
   ('what-a-differential-equation-is', 'What a Differential Equation Is', '0.2', 'Solutions, verifying a solution, initial value problems, why we model with rates', ['ODE', 'Differential Equation']),
   ('classifying-differential-equations', 'Classifying Differential Equations', '0.3', 'Order, ODE vs PDE, linear vs nonlinear, homogeneous, autonomous, systems', ['Order of an ODE', 'Linear ODE']),
   ('integrals-as-solutions', 'Integrals as Solutions', '1.1', 'y′ = f(x) by integration, initial conditions, motion problems', ['Antiderivative Solutions']),
   ('slope-fields-and-existence-and-uniqueness', 'Slope Fields and Existence and Uniqueness', '1.2', 'Direction fields, sketching solutions, Picard\u2019s theorem', ['Direction Fields', 'Picard Theorem', 'Existence and Uniqueness'])]),
 (2, 'First-Order Solution Methods', '1.3, 1.4, 1.5, 1.8', 'Separable, linear with integrating factor, substitution, exact equations', [
   ('separable-equations', 'Separable Equations', '1.3', 'Separating variables, implicit solutions, lost equilibria', ['Separation of Variables']),
   ('linear-equations-and-the-integrating-factor', 'Linear Equations and the Integrating Factor', '1.4', 'Standard form, integrating factor, mixing tanks', ['Integrating Factor', 'First-Order Linear']),
   ('substitution-methods', 'Substitution Methods', '1.5', 'Bernoulli equations, homogeneous equations, y′ = f(ax + by)', ['Bernoulli Equation', 'Homogeneous Substitution']),
   ('exact-equations', 'Exact Equations', '1.8', 'Potential functions, the exactness test, integrating factors for exactness', ['Exact Differential Equation', 'Potential Function'])]),
 (3, 'Autonomous Equations, Numerics and Models', '1.6, 1.7', 'Phase lines and stability, Euler\u2019s method and error, first-order models', [
   ('autonomous-equations-and-phase-lines', 'Autonomous Equations and Phase Lines', '1.6', 'Critical points, stable and unstable equilibria, logistic growth, harvesting', ['Phase Line', 'Equilibrium Solution', 'Logistic Equation']),
   ('eulers-method-and-numerical-error', 'Euler\u2019s Method and Numerical Error', '1.7', 'Euler\u2019s method, step size and error, improved Euler and Runge-Kutta', ['Euler Method', 'Runge-Kutta']),
   ('first-order-models', 'First-Order Models', '1.3, 1.4, 1.6', 'Cooling, growth and decay, mixing, falling with drag, RC and RL circuits', ['Newton Law of Cooling', 'Mixing Problems'])]),
 (4, 'Second-Order Linear Equations', '2.1, 2.2, 2.3', 'Theory of linear equations, constant coefficients, higher order', [
   ('theory-of-second-order-linear-equations', 'Theory of Second-Order Linear Equations', '2.1', 'Superposition, linear independence, the Wronskian, reduction of order', ['Wronskian', 'Superposition', 'Reduction of Order']),
   ('constant-coefficient-equations', 'Constant Coefficient Equations', '2.2', 'Characteristic equation: distinct real, repeated and complex roots', ['Characteristic Equation']),
   ('higher-order-linear-equations', 'Higher Order Linear Equations', '2.3', 'nth order theory, roots with multiplicity, Euler-Cauchy equations', ['Euler-Cauchy Equation'])]),
 (5, 'Vibrations and Nonhomogeneous Equations', '2.4, 2.5, 2.6', 'Mass-spring systems, undetermined coefficients, variation of parameters, resonance', [
   ('mechanical-vibrations', 'Mechanical Vibrations', '2.4', 'Undamped, underdamped, critically damped and overdamped motion, amplitude-phase form', ['Damping', 'Mass-Spring System']),
   ('undetermined-coefficients', 'Undetermined Coefficients', '2.5', 'Guessing particular solutions, the modification rule, superposition of forcings', ['Method of Undetermined Coefficients']),
   ('variation-of-parameters', 'Variation of Parameters', '2.5', 'The general formula for particular solutions with any forcing', ['Variation of Parameters']),
   ('forced-oscillations-and-resonance', 'Forced Oscillations and Resonance', '2.6', 'Beats, pure resonance, steady periodic solutions, practical resonance', ['Resonance', 'Beats', 'Steady Periodic Solution'])]),
 (6, 'Linear Systems of ODEs', '3.1 to 3.5', 'Systems, matrices, the eigenvalue method, phase portraits', [
   ('introduction-to-systems', 'Introduction to Systems', '3.1', 'Systems from higher-order equations, coupled tanks, vector form', ['Systems of ODEs']),
   ('matrices-and-eigenvalues', 'Matrices and Eigenvalues', '3.2, A', 'Matrix algebra, determinants, eigenvalues and eigenvectors', ['Eigenvalue', 'Eigenvector']),
   ('the-eigenvalue-method', 'The Eigenvalue Method', '3.3, 3.4', 'x′ = Ax, distinct real and complex eigenvalues, fundamental matrix', ['Eigenvalue Method', 'Fundamental Matrix']),
   ('phase-portraits-of-linear-systems', 'Phase Portraits of Linear Systems', '3.5', 'Nodes, saddles, spirals, centers, trace-determinant plane', ['Phase Portrait', 'Trace-Determinant Plane'])]),
 (7, 'More on Linear Systems', '3.6 to 3.9', 'Normal modes, repeated eigenvalues, matrix exponentials, nonhomogeneous systems', [
   ('second-order-systems-and-normal-modes', 'Second-Order Systems and Normal Modes', '3.6', 'Coupled masses, x″ = Ax, normal mode frequencies', ['Normal Modes']),
   ('repeated-eigenvalues', 'Repeated Eigenvalues', '3.7', 'Complete and defective eigenvalues, generalized eigenvectors', ['Generalized Eigenvector', 'Defective Matrix']),
   ('matrix-exponentials', 'Matrix Exponentials', '3.8', 'e^{tA}, diagonalization, nilpotent shortcuts', ['Matrix Exponential']),
   ('nonhomogeneous-systems', 'Nonhomogeneous Systems', '3.9', 'Undetermined coefficients, eigenvector decomposition, integrating factor for systems', ['Nonhomogeneous Systems'])]),
 (8, 'The Laplace Transform', '6.1 to 6.4', 'Transforms, solving IVPs, step functions, convolution, impulses', [
   ('the-laplace-transform', 'The Laplace Transform', '6.1', 'Definition, the basic table, linearity, the first shifting theorem', ['Laplace Transform', 'Inverse Laplace Transform']),
   ('solving-ivps-with-the-laplace-transform', 'Solving IVPs with the Laplace Transform', '6.2', 'Transforms of derivatives, partial fractions, the full method', ['Laplace Method']),
   ('step-functions-and-the-second-shifting-theorem', 'Step Functions and the Second Shifting Theorem', '6.1, 6.2', 'Heaviside functions, switched forcing, time shifts', ['Heaviside Function', 'Unit Step Function']),
   ('convolution', 'Convolution', '6.3', 'The convolution integral, the convolution theorem, transfer functions', ['Convolution Theorem', 'Transfer Function']),
   ('dirac-delta-and-impulse-response', 'Dirac Delta and Impulse Response', '6.4', 'Impulses, the delta function, impulse response', ['Dirac Delta', 'Impulse Response'])]),
 (9, 'Power Series Solutions', '7.1 to 7.3', 'Power series, series solutions near ordinary points, Frobenius', [
   ('power-series-review', 'Power Series Review', '7.1', 'Convergence, radius, shifting indices, analytic functions', ['Index Shift']),
   ('series-solutions-at-ordinary-points', 'Series Solutions at Ordinary Points', '7.2', 'Recurrence relations, Airy\u2019s equation, radius of the solution', ['Recurrence Relation', 'Airy Equation']),
   ('singular-points-and-the-frobenius-method', 'Singular Points and the Frobenius Method', '7.3', 'Regular singular points, the indicial equation, Bessel\u2019s equation', ['Frobenius Method', 'Indicial Equation', 'Bessel Equation'])]),
 (10, 'Nonlinear Systems', '8.1 to 8.5', 'Linearization, stability, applications, limit cycles, chaos', [
   ('critical-points-and-linearization', 'Critical Points and Linearization', '8.1', 'Equilibria of autonomous systems, the Jacobian, nullclines', ['Jacobian', 'Nullcline']),
   ('stability-of-critical-points', 'Stability of Critical Points', '8.2', 'Classifying isolated critical points, almost linear systems', ['Asymptotic Stability']),
   ('nonlinear-models', 'Nonlinear Models', '8.3', 'Pendulum, predator-prey, competing species, conserved quantities', ['Lotka-Volterra', 'Competing Species']),
   ('limit-cycles-and-chaos', 'Limit Cycles and Chaos', '8.4, 8.5', 'Limit cycles, Poincar\u00e9-Bendixson, van der Pol, sensitive dependence', ['Limit Cycle', 'Chaos'])]),
 (11, 'Fourier Series and Boundary Value Problems', '4.1 to 4.5, 5.1', 'Eigenvalue problems, Fourier series, sine and cosine series, applications', [
   ('boundary-value-problems', 'Boundary Value Problems', '4.1, 5.1', 'Two-point problems, eigenvalues and eigenfunctions, orthogonality', ['Eigenfunction', 'Sturm-Liouville']),
   ('fourier-series', 'Fourier Series', '4.2, 4.3', 'Periodic functions, Fourier coefficients, convergence', ['Fourier Series', 'Fourier Coefficients']),
   ('sine-and-cosine-series', 'Sine and Cosine Series', '4.4', 'Even and odd extensions, half-range expansions', ['Half-Range Expansion']),
   ('applications-of-fourier-series', 'Applications of Fourier Series', '4.5, 5.3', 'Periodically forced oscillators, steady periodic solutions', ['Periodic Forcing'])], True),
 (12, 'Partial Differential Equations', '4.6 to 4.9', 'Heat equation, wave equation, d\u2019Alembert, Laplace equation', [
   ('the-heat-equation', 'The Heat Equation', '4.6', 'Separation of variables, insulated and fixed-temperature ends', ['Heat Equation', 'Separation of Variables PDE']),
   ('the-wave-equation', 'The Wave Equation', '4.7', 'Vibrating strings, normal modes of a string', ['Wave Equation']),
   ('dalembert-solution-of-the-wave-equation', 'D\u2019Alembert Solution of the Wave Equation', '4.8', 'Traveling waves, odd periodic extension', ['D\u2019Alembert Formula']),
   ('steady-state-temperature-and-the-laplace-equation', 'Steady State Temperature and the Laplace Equation', '4.9', 'Laplace\u2019s equation on a rectangle, Dirichlet problems', ['Laplace Equation', 'Dirichlet Problem'])], True),
]
PLAN = [[1, 2, 3], [4, 5], [6, 7], [8, 9, 10], [11, 12]]
