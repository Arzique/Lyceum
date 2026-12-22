# Unit 1: Introduction to Differential Equations (Lebl 0.2, 0.3, 1.1, 1.2)
import math
from de_helpers import *

# ---------- figures ----------
p = Plot(50, 20, 560, 220, (0, 4), (-1, 9), True, [0, 1, 2, 3, 4], [0, 2, 4, 6, 8])
for C, cls in [(0.25, 'gh'), (0.5, 'c1'), (1, 'c1'), (2, 'c2'), (-0.25, 'gh')]:
    p.curve(lambda t: C * math.exp(0.6 * t), 0, 4, 120, cls)
p.pt(0, 1, 'dt2')
p.txt(p.X(3.95), p.Y(1 * math.exp(2.37)) - 6, 'C = 1', 'sm', 'end').txt(p.X(2.7), p.Y(2 * math.exp(1.62)) - 6, 'C = 2', 'sm', 'end')
p.txt(p.X(0.08), p.Y(1) - 8, '(0, 1)', 'sm', 'start').txt(p.X(3.9), p.Y(-0.7), 'C < 0', 'sm', 'end')
F1 = fig(p.s, 640, 270, 'Several exponential curves y = C e to the 0.6 t, one passing through the point (0, 1)',
         '<b>Figure 1.</b> The general solution of dx/dt = 0.6x is the family x = Ce<sup>0.6t</sup>, one curve for each constant C. The initial condition x(0) = 1 picks out exactly one member (C = 1, through the dot).')

p = Plot(50, 20, 560, 260, (-3, 3), (-3, 3), True, [-3, -2, -1, 0, 1, 2, 3], [-3, -2, -1, 0, 1, 2, 3])
slope_field(p, lambda x, y: x - y, rng(-2.75, 2.75, 0.5), rng(-2.75, 2.75, 0.5), 14)
for y0, cls in [(2.5, 'c1'), (0.2, 'c2'), (-2.5, 'c3')]:
    poly(p, rk4(lambda x, y: x - y, -3, y0, 3, 300), cls)
p.line(-2, -3, 3, 2, 'gh')
p.txt(p.X(2.2), p.Y(0.9) + 16, 'y = x − 1', 'sm', 'start')
F2 = fig(p.s, 640, 310, 'Slope field of y prime equals x minus y with three solution curves that all approach the line y = x minus 1',
         '<b>Figure 2.</b> The slope field of y′ = x − y. Each short segment has the slope the equation demands at that point. Three solutions are traced along the segments; all of them are pulled toward the straight-line solution y = x − 1 (dashed).')

p = Plot(50, 20, 560, 220, (-2, 3), (-0.5, 5), True, [-2, -1, 0, 1, 2, 3], [0, 1, 2, 3, 4, 5])
p.line(-2, 0, 3, 0, 'c2')
for a, cls in [(0, 'c1'), (1, 'c3')]:
    p.curve(lambda x: 0 if x < a else (x - a) ** 2, -2, 3, 200, cls)
p.pt(0, 0, 'dt2')
p.txt(p.X(2.2), p.Y(4.6), 'y = x² (x ≥ 0)', 'sm', 'end').txt(p.X(2.95), p.Y(2.4), 'y = (x − 1)² (x ≥ 1)', 'sm', 'end').txt(p.X(-1.9), p.Y(0) - 8, 'y = 0', 'sm', 'start')
F3 = fig(p.s, 640, 270, 'Several different solutions of y prime equals 2 root y through the origin',
         '<b>Figure 3.</b> y′ = 2√|y| with y(0) = 0 has infinitely many solutions: y = 0, the half-parabola y = x² for x ≥ 0 (zero before), y = (x − 1)² for x ≥ 1, and so on. The function 2√|y| is continuous, so a solution exists, but its derivative in y blows up at y = 0, so uniqueness fails.')

T = {}
T['what-a-differential-equation-is'] = dict(body=f'''
## why | Why equations about rates
Most laws of nature are statements about **how fast something changes**, not about what it equals. Newton's second law says acceleration is force over mass. A population grows at a rate proportional to its size. A hot cup of coffee cools at a rate proportional to how much hotter it is than the room. Each of these is an equation that involves an unknown function and its derivatives, and that is exactly what a **differential equation** is.

Writing down the equation is usually the easy part: you translate the sentence "the rate of change of x is proportional to x" into dx/dt = kx. The work of the course is the reverse direction, going from the rate law back to the function itself, x(t) = Ce^{{kt}}, and then reading what that function says about the world.

## definition | Equations, unknowns and solutions
In an algebra equation such as x² − 4 = 0 the unknown is a number. In a differential equation the unknown is a **function**, and the equation relates the function to one or more of its derivatives. For example

**dx/dt + x = 2 cos t**

has unknown x(t). Here t is the **independent variable** and x is the **dependent variable**. A **solution** is a function that makes the equation true for every t in some interval. We often write y′ for dy/dx, x′ or ẋ for dx/dt, and y″ for the second derivative.

## verify | Checking a proposed solution
To check that a function solves an equation, you do not need to know how it was found. Differentiate it, substitute, and see whether both sides agree for every value of the variable. Take x = cos t + sin t − e^{{−t}} in the equation above:

x′ = −sin t + cos t + e^{{−t}}, so x′ + x = (−sin t + cos t + e^{{−t}}) + (cos t + sin t − e^{{−t}}) = 2 cos t.

The two sides match for every t, so x is a solution. Checking is cheap and it is the single best habit in this course: every time you solve an equation, substitute the answer back.

## families | Families of solutions and initial conditions
A differential equation usually has **infinitely many** solutions. The equation dx/dt = 0.6x is solved by x = Ce^{{0.6t}} for every constant C, as you can check: x′ = 0.6Ce^{{0.6t}} = 0.6x. The formula with the arbitrary constant is the **general solution**, and it describes a whole family of curves (Figure 1).

{F1}

To pick out one curve we add an **initial condition** such as x(0) = 1. Substituting t = 0 gives 1 = Ce^{{0}} = C, so x = e^{{0.6t}}. An equation together with an initial condition is an **initial value problem (IVP)**, and its answer, a single function, is a **particular solution**. A first-order equation typically has one arbitrary constant and needs one condition; a second-order equation such as x″ + x = 0 has two constants (x = A cos t + B sin t) and needs two conditions, usually x(0) and x′(0), a starting position and a starting velocity.

## models | A first model, start to finish
Suppose bacteria in a culture grow at a rate proportional to their number, and there are 100 at time 0 and 300 after 2 hours. The sentence becomes dP/dt = kP, so P = Ce^{{kt}}. The initial count gives C = 100. The second fact gives 300 = 100e^{{2k}}, so k = (ln 3)/2 ≈ 0.549 per hour. Now the model predicts: at t = 5, P = 100e^{{2.747}} ≈ 1559. Notice the pattern that repeats all semester: **translate, solve, fit constants, interpret**. The interpretation includes asking whether the model is still believable; pure exponential growth cannot continue forever, which is why Unit 3 refines it to the logistic model.

## four | The four solutions you should know on sight
A handful of equations appear so often that their solutions should be recognized without any work:

- **y′ = ky** has y = Ce^{{kx}} (growth if k > 0, decay if k < 0).
- **y′ = k(M − y)** has y = M + Ce^{{−kx}}: the solution relaxes toward M. This is Newton's law of cooling.
- **y″ + ω²y = 0** has y = C_{{1}} cos ωx + C_{{2}} sin ωx: steady oscillation with angular frequency ω.
- **y″ − ω²y = 0** has y = C_{{1}}e^{{ωx}} + C_{{2}}e^{{−ωx}}, or equivalently C_{{1}} cosh ωx + C_{{2}} sinh ωx.

Each can be verified in a line by differentiating. Many later problems reduce to one of these four, so seeing them instantly saves a lot of time.
''', ex=[
 ('Verify that y = e^{3x} solves y″ − 2y′ − 3y = 0.', ['y′ = 3e^{3x}, y″ = 9e^{3x}', '9e^{3x} − 6e^{3x} − 3e^{3x} = 0', '**it is a solution**']),
 ('For which r does y = e^{rx} solve y″ + y′ − 6y = 0?', ['e^{rx}(r² + r − 6) = 0', '(r + 3)(r − 2) = 0', '**r = 2 or r = −3**']),
 ('Solve dx/dt = −0.2x, x(0) = 50.', ['x = Ce^{−0.2t}, C = 50', '**x = 50e^{−0.2t}**']),
 ('Solve y′ = 3(10 − y), y(0) = 2.', ['y = 10 + Ce^{−3x}, 2 = 10 + C', '**y = 10 − 8e^{−3x}**']),
 ('Solve y″ + 9y = 0, y(0) = 2, y′(0) = −3.', ['y = A cos 3x + B sin 3x, A = 2', 'y′(0) = 3B = −3, B = −1', '**y = 2 cos 3x − sin 3x**']),
 ('A population doubles every 5 years. Find k in P = P_{0}e^{kt}.', ['e^{5k} = 2', '**k = (ln 2)/5 ≈ 0.1386 per year**']),
 ('Show that y = C/x solves xy′ + y = 0 for every C, and find the solution with y(2) = 3.', ['y′ = −C/x², xy′ + y = −C/x + C/x = 0', '3 = C/2', '**y = 6/x** (on x > 0)']),
], mistakes=[
 'Checking a solution at one value of x only. A solution must satisfy the equation for every x in an interval.',
 'Forgetting the constant of integration, which removes the whole family and leaves no room for the initial condition.',
 'Applying the initial condition before finding the general solution of a second-order equation; you need both constants first.',
 'Writing the solution of y′ = k(M − y) as y = Ce^{kx}; the solution relaxes toward M, it does not grow.',
], related=['classifying-differential-equations', 'integrals-as-solutions'], fc=(
 'What is the difference between the general solution of a differential equation and the solution of an initial value problem?',
 'The **general solution** contains arbitrary constants and describes a whole family of curves, one for each choice (for example x = Ce^{0.6t}). An **initial value problem** adds conditions such as x(0) = 1 that pin the constants down, leaving one particular solution. A first-order equation needs one condition, a second-order equation two.'))

T['classifying-differential-equations'] = dict(body=f'''
## why | Why classify
There is no single method that solves every differential equation. Instead there is a toolkit, and each tool works on one kind of equation. Classifying an equation is how you decide which tool to reach for, and it also tells you in advance what kind of answer to expect: how many constants, whether superposition will work, whether a solution can blow up. Five questions cover nearly everything.

## ode-pde | Ordinary or partial
If the unknown depends on **one** variable, the equation has only ordinary derivatives and is an **ordinary differential equation (ODE)**, such as y″ + y = 0. If it depends on **several** variables and partial derivatives appear, it is a **partial differential equation (PDE)**, such as the heat equation u_{{t}} = k u_{{xx}}, where u(x, t) is a temperature at position x and time t. Most of this course is about ODEs; Unit 12 solves the classic PDEs by reducing them to ODEs.

## order | Order
The **order** is the highest derivative that appears. y′ = xy² is first order; y″ + 4y′ = e^{{x}} is second order; y‴ + (y′)^{{5}} = 0 is third order, even though a fifth power appears, because the power of a derivative is not its order. The order usually equals the number of arbitrary constants in the general solution, and therefore the number of initial conditions you need.

## linear | Linear or nonlinear
An equation is **linear** if the unknown and its derivatives appear only to the first power, are never multiplied together, and are never inside another function. In general form an nth-order linear ODE is

**a_{{n}}(x)y^{{(n)}} + … + a_{{1}}(x)y′ + a_{{0}}(x)y = b(x)**

The coefficients a_{{k}}(x) may be any functions of x, even complicated ones; linearity is only about how y appears. So x²y″ + (sin x)y′ − e^{{x}}y = ln x is linear, while y′ = y², yy″ = 1, y′ = sin y and y″ + (y′)² = 0 are all nonlinear. This distinction matters more than any other: linear equations obey **superposition** (sums and multiples of solutions of the homogeneous equation are again solutions), have a complete theory, and their solutions exist on the whole interval where the coefficients are continuous. Nonlinear equations can have solutions that blow up in finite time, and usually have no formula at all.

## homogeneous | Homogeneous or nonhomogeneous
A linear equation is **homogeneous** if the right-hand side b(x) is zero, meaning every term involves y or a derivative of y. y″ + 4y = 0 is homogeneous; y″ + 4y = cos x is nonhomogeneous, and cos x is called the **forcing** or **source** term. Homogeneous linear equations always have the trivial solution y = 0. (Unit 2 uses the word "homogeneous" in a second, unrelated sense for equations y′ = F(y/x). Context tells them apart.)

## autonomous | Autonomous
An equation is **autonomous** if the independent variable does not appear explicitly: y′ = y(1 − y) is autonomous, y′ = y + x is not. Autonomous equations describe systems whose rules do not change over time, so a solution shifted in time is still a solution, and their long-term behavior can be read from a simple picture called a phase line (Unit 3).

## systems | Systems
Several unknown functions coupled together form a **system**, such as x′ = y, y′ = −x. Any higher-order ODE can be rewritten as a first-order system by naming the derivatives: y″ + y = 0 becomes x_{{1}}′ = x_{{2}}, x_{{2}}′ = −x_{{1}} with x_{{1}} = y and x_{{2}} = y′. Units 6, 7 and 10 are about systems.

## checklist | A classification checklist
For any equation, answer in this order: ODE or PDE; order; linear or not; if linear, homogeneous or not and constant or variable coefficients; autonomous or not. The table summarizes the examples above.

{table(['Equation', 'Order', 'Linear?', 'Notes'], [
 ('y′ = xy²', 1, 'no', 'y squared'),
 ('y″ + 4y = cos x', 2, 'yes', 'nonhomogeneous, constant coefficients'),
 ('x²y″ + xy′ + y = 0', 2, 'yes', 'homogeneous, variable coefficients'),
 ('y′ = y(1 − y)', 1, 'no', 'autonomous'),
 ('y‴ − y′ = 0', 3, 'yes', 'homogeneous, autonomous'),
 ('u_{t} = u_{xx}', 2, 'yes', 'PDE (heat equation)'),
])}
''', ex=[
 ('Classify y″ + xy′ + y = 0.', ['second order, linear, homogeneous, variable coefficients, not autonomous']),
 ('Classify y′ + y² = 1.', ['first order, **nonlinear** (y²), autonomous']),
 ('Classify (y′)³ + y = x.', ['first order, **nonlinear** ((y′)³)']),
 ('Is sin(x)y″ + e^{x}y = x³ linear?', ['y and y″ appear to the first power, coefficients are functions of x only', '**yes, linear, nonhomogeneous**']),
 ('Write y″ + 3y′ + 2y = 0 as a first-order system.', ['x_{1} = y, x_{2} = y′', '**x_{1}′ = x_{2}, x_{2}′ = −2x_{1} − 3x_{2}**']),
 ('How many initial conditions does y⁽⁴⁾ − y = 0 need?', ['fourth order', '**four: y(0), y′(0), y″(0), y‴(0)**']),
 ('Is u_{tt} = 4u_{xx} an ODE?', ['partial derivatives in x and t', '**no, a second-order linear PDE (wave equation)**']),
], mistakes=[
 'Reading the order from a power: (y′)⁵ is first order, not fifth.',
 'Calling an equation nonlinear because its coefficients are complicated functions of x. Only the way y appears matters.',
 'Calling y″ + y = 0 nonhomogeneous because of the y term. Homogeneous means no term free of y.',
 'Confusing autonomous (x absent) with homogeneous (no forcing term).',
], related=['what-a-differential-equation-is', 'theory-of-second-order-linear-equations', 'introduction-to-systems'], fc=(
 'What makes a differential equation linear, and why does it matter so much?',
 'y and its derivatives appear only to the **first power**, are not multiplied together and are not inside other functions; the coefficients can be any functions of x. Linear equations obey **superposition** and have solutions that exist wherever the coefficients are continuous, which gives them a complete theory. Nonlinear equations can blow up in finite time and rarely have formulas.'))

T['integrals-as-solutions'] = dict(body=f'''
## simplest | The simplest differential equation
If the right-hand side does not involve y at all,

**y′ = f(x)**

then solving the equation is just integration: y = ∫f(x) dx + C. This is the antiderivative problem from calculus, but it is worth treating as a differential equation because it introduces the habits the whole course uses: one constant per integration, and an initial condition to fix it. For y′ = 3x² + 2x with y(1) = 4, integrate to get y = x³ + x² + C, then 4 = 1 + 1 + C gives C = 2.

## definite | Writing the answer with a definite integral
Some functions have no elementary antiderivative, for example e^{{−x²}}. The IVP y′ = e^{{−x²}}, y(0) = 1 still has a perfectly good solution. By the Fundamental Theorem of Calculus,

**y(x) = y_{{0}} + ∫ from x_{{0}} to x of f(s) ds**

solves y′ = f(x), y(x_{{0}}) = y_{{0}}, because the derivative of the integral with respect to its upper limit is f(x), and at x = x_{{0}} the integral is zero. So y = 1 + ∫_{{0}}^{{x}} e^{{−s²}} ds. This is an exact answer, and it can be evaluated to any accuracy numerically. Using a different letter (s) for the dummy variable avoids confusing it with the upper limit x.

## autonomous-version | When only y appears
The other easy case is y′ = f(y), with x missing. Flip the roles: dx/dy = 1/f(y), so x = ∫ dy/f(y) + C, and then solve for y if possible. For y′ = y², x = −1/y + C, so y = 1/(C − x). With y(0) = 1, C = 1 and y = 1/(1 − x). This solution **blows up at x = 1** even though the equation looks harmless, a first warning that nonlinear equations can run out of existence in finite time. One caution: where f(y) = 0 the flip is illegal, and those values give constant solutions (here y = 0) that the formula misses.

## motion | Motion: integrating twice
The classic second-order case is motion with a known acceleration. If x″ = a(t), integrate once for velocity and again for position, using one initial condition after each integration:

v(t) = v_{{0}} + ∫_{{0}}^{{t}} a(s) ds, x(t) = x_{{0}} + ∫_{{0}}^{{t}} v(s) ds.

For a car braking with constant deceleration 6 m/s² from 30 m/s, x″ = −6, so v = 30 − 6t and x = 30t − 3t² (taking x(0) = 0). The car stops when v = 0, at t = 5 s, after x(5) = 150 − 75 = 75 m. Two integrations, two constants, two conditions.

## piecewise | Piecewise and discontinuous right-hand sides
If f has a jump, integrate each piece and match y at the boundary, because y itself must be continuous even when y′ jumps. For y′ = 1 on [0, 2), y′ = −1 on [2, ∞), y(0) = 0: on the first piece y = x, so y(2) = 2; on the second y = 2 − (x − 2) = 4 − x. The graph has a corner at x = 2 but no break. This idea returns in the Laplace unit, where switched forcing is the main application.
''', ex=[
 ('Solve y′ = 4x³ − 2, y(1) = 5.', ['y = x⁴ − 2x + C, 5 = 1 − 2 + C', '**y = x⁴ − 2x + 6**']),
 ('Solve y′ = xe^{x}, y(0) = 1.', ['by parts: y = xe^{x} − e^{x} + C', '1 = −1 + C, C = 2', '**y = (x − 1)e^{x} + 2**']),
 ('Solve y′ = sin(x²), y(0) = 2.', ['no elementary antiderivative', '**y = 2 + ∫_{0}^{x} sin(s²) ds**']),
 ('Solve y′ = 1/(x² + 1), y(0) = 1, and find lim y as x → ∞.', ['y = arctan x + 1', '**y → π/2 + 1**']),
 ('Solve y′ = e^{y}, y(0) = 0. Where does it blow up?', ['e^{−y}dy = dx, −e^{−y} = x + C, C = −1', 'y = −ln(1 − x)', '**blows up at x = 1**']),
 ('A stone is dropped with x″ = −9.8, x(0) = 80, x′(0) = 0. When does it land?', ['x = 80 − 4.9t²', '**t = √(80/4.9) ≈ 4.04 s**']),
 ('Solve y″ = 6x, y(0) = 1, y′(0) = −2.', ['y′ = 3x² − 2', '**y = x³ − 2x + 1**']),
], mistakes=[
 'Dropping the constant at the first of two integrations, which loses an initial condition.',
 'Using x both as the upper limit and as the integration variable in ∫ f(x) dx from x₀ to x.',
 'Forgetting the constant solutions where f(y) = 0 when solving y′ = f(y) by flipping.',
 'Assuming every solution exists for all x; y = 1/(1 − x) solves y′ = y² only on an interval that avoids x = 1.',
], related=['what-a-differential-equation-is', 'separable-equations', 'slope-fields-and-existence-and-uniqueness'], fc=(
 'How do you write the solution of y′ = f(x), y(x₀) = y₀ when f has no elementary antiderivative?',
 'With a definite integral: **y(x) = y₀ + ∫ from x₀ to x of f(s) ds**. The Fundamental Theorem of Calculus gives y′ = f(x), and the integral vanishes at x₀, so the initial condition holds. It is an exact answer that can be evaluated numerically.'))

T['slope-fields-and-existence-and-uniqueness'] = dict(body=f'''
## picture | A picture of every solution at once
A first-order equation y′ = f(x, y) tells you the **slope** of the solution curve at every point (x, y) of the plane, even if you cannot solve it. Draw a short segment with that slope at each point of a grid and you get a **slope field** (direction field). A solution is a curve that is tangent to the segments everywhere it goes, so you can sketch solutions by following the segments, the way a leaf follows the current.

{F2}

Figure 2 shows the field of y′ = x − y. A few features can be read off before any solving. Along the line y = x the slope is 0 (horizontal segments). Above it the slopes are negative and below it positive, so solutions are pushed toward a band near the line. Along y = x − 1 the slope is exactly 1, the same as the line's own slope, so the line itself is a solution. All three traced solutions approach it. In fact the general solution is y = x − 1 + Ce^{{−x}}, and the exponential term dies out, which is exactly what the picture showed.

## isoclines | Sketching by hand with isoclines
To draw a field by hand, use **isoclines**: curves on which the slope is constant. Setting f(x, y) = c gives the curve where every segment has slope c. For y′ = x − y, the isoclines are the lines y = x − c. Draw a few of them (c = −1, 0, 1, 2), put segments of the right slope along each, and the field is done. The isocline for slope 0 (the **nullcline**) is especially useful because solutions have their maxima and minima there.

## existence | Does a solution exist, and is it unique?
Before solving, it is worth knowing that there is something to find. The basic theorem (due to Picard and Lindelöf) says:

> **Existence and uniqueness.** If f(x, y) and ∂f/∂y are continuous in a rectangle around (x₀, y₀), then the IVP y′ = f(x, y), y(x₀) = y₀ has exactly one solution on some interval around x₀.

Uniqueness has a striking geometric meaning: **solution curves cannot cross or touch** where the hypotheses hold. If two solutions met at a point, that point would be an initial condition with two solutions. This is why in Figure 2 the curves squeeze toward y = x − 1 but never reach it.

## failure | When the theorem fails
Two things can go wrong. If f itself is discontinuous, a solution might not exist; for y′ = 1/x with y(0) = 0 there is nothing to start from. If f is continuous but ∂f/∂y is not, solutions can exist without being unique. The classic example is

**y′ = 2√|y|, y(0) = 0.**

Here f is continuous, but ∂f/∂y = 1/√y blows up at y = 0. And indeed there are infinitely many solutions: y = 0, and y = x² for x ≥ 0 (zero for x < 0), and y = (x − a)² for x ≥ a (zero before) for every a > 0 (Figure 3). A falling object model with this kind of square root can "sit at rest and then start moving at any moment", which shows the model is incomplete.

{F3}

## interval | The interval can be short
The theorem promises a solution only on **some** interval, and that interval can be smaller than the region where f is nice. y′ = y², y(0) = 1 satisfies every hypothesis everywhere, yet its solution y = 1/(1 − x) blows up at x = 1. For linear equations y′ + p(x)y = g(x) things are better: the solution exists on the whole interval where p and g are continuous. That is one of the main reasons linear equations are easier.

## reading | Reading long-term behavior from a field
Even without a formula, a field answers questions like: what happens as x → ∞? Do solutions starting above some value grow while those below decay? Is there a solution that stays bounded? Units 3 and 10 turn this kind of reading into systematic tools (phase lines, phase portraits), but the idea starts here: the equation is a map of slopes, and solutions follow the map.
''', ex=[
 ('Find the isocline of slope 1 for y′ = x + y.', ['x + y = 1', '**the line y = 1 − x**']),
 ('For y′ = y − x, find the straight-line solution y = mx + b.', ['m = (mx + b) − x for all x', 'm − 1 = 0, b − m = 0', '**y = x + 1**']),
 ('Does y′ = x/y, y(1) = 0 satisfy the existence theorem?', ['f = x/y is not continuous at y = 0', '**no; the theorem does not apply at (1, 0)**']),
 ('Does y′ = y^{1/3}, y(0) = 0 have a unique solution?', ['f continuous, ∂f/∂y = (1/3)y^{−2/3} undefined at 0', '**uniqueness is not guaranteed** (y = 0 and y = (2x/3)^{3/2} both work)']),
 ('On what interval does y′ + y/(x − 3) = 1, y(1) = 2 have a solution?', ['linear, p = 1/(x − 3) continuous on (−∞, 3) ∋ 1', '**(−∞, 3)**']),
 ('Can two different solutions of y′ = sin(xy) cross?', ['f and ∂f/∂y = x cos(xy) continuous everywhere', '**no, by uniqueness**']),
 ('Where are solutions of y′ = y² − 4 increasing?', ['y² − 4 > 0', '**y > 2 or y < −2**']),
], mistakes=[
 'Drawing solution curves that cross each other where the uniqueness theorem holds.',
 'Checking only the continuity of f and forgetting ∂f/∂y when asked about uniqueness.',
 'Assuming the solution exists on the whole region where f is smooth; nonlinear solutions can blow up.',
 'Reading isoclines as solution curves. Isoclines connect equal slopes; solutions cross them.',
], related=['integrals-as-solutions', 'autonomous-equations-and-phase-lines', 'eulers-method-and-numerical-error'], fc=(
 'State the existence and uniqueness theorem for y′ = f(x, y), y(x₀) = y₀, and give its geometric meaning.',
 'If **f and ∂f/∂y are continuous** near (x₀, y₀), there is exactly one solution on some interval around x₀. Geometrically, **solution curves cannot cross**. If only f is continuous, a solution exists but may not be unique, as with y′ = 2√|y|, y(0) = 0.'))

U = dict(
 overview='Lebl Introduction and Chapter 1.1 to 1.2. A differential equation relates an unknown function to its derivatives. This unit sets the vocabulary: what a solution is and how to check one, how to classify equations, the simplest equations that are solved by integration alone, and slope fields with the existence and uniqueness theorem that says when there is exactly one solution to find.',
 through='''**Every equation in the course is a rate law.** The unit starts by translating sentences about rates into equations and checking solutions by substitution, which needs no solving method at all.

**Classification is how you choose a method.** Order tells you how many constants and conditions; linearity tells you whether superposition and a complete theory are available.

**Some equations are only integrals in disguise.** When y is missing, y′ = f(x) is solved by integration; when x is missing, flipping to dx/dy does the same.

**When you cannot solve, you can still see.** A slope field shows every solution at once, and the existence and uniqueness theorem guarantees that the curves you sketch never cross.''',
 formulas=[
  ('y′ = ky ⟹ y = Ce^{kx}', 'growth (k > 0) or decay (k < 0)', 'what-a-differential-equation-is'),
  ('y′ = k(M − y) ⟹ y = M + Ce^{−kx}', 'relaxation toward M', 'what-a-differential-equation-is'),
  ('y″ + ω²y = 0 ⟹ y = C₁cos ωx + C₂sin ωx', 'oscillation', 'what-a-differential-equation-is'),
  ('y(x) = y₀ + ∫ from x₀ to x of f(s) ds', 'solves y′ = f(x), y(x₀) = y₀', 'integrals-as-solutions'),
  ('f, ∂f/∂y continuous ⟹ unique solution', 'Picard existence and uniqueness', 'slope-fields-and-existence-and-uniqueness'),
  ('a_{n}(x)y^{(n)} + … + a_{0}(x)y = b(x)', 'general linear ODE of order n', 'classifying-differential-equations'),
 ],
 glossary=[
  ('Differential equation', 'An equation relating an unknown function to one or more of its derivatives.', 'what-a-differential-equation-is'),
  ('Initial value problem', 'A differential equation together with conditions at one point, such as y(x₀) = y₀, that pick out one solution.', 'what-a-differential-equation-is'),
  ('General solution', 'A formula with arbitrary constants that gives every solution of the equation.', 'what-a-differential-equation-is'),
  ('Particular solution', 'One specific solution, with all constants fixed.', 'what-a-differential-equation-is'),
  ('Order', 'The highest derivative that appears in the equation.', 'classifying-differential-equations'),
  ('Linear equation', 'An equation in which y and its derivatives appear only to the first power, unmultiplied and not inside other functions.', 'classifying-differential-equations'),
  ('Homogeneous linear equation', 'A linear equation with no term free of y; its right-hand side is zero.', 'classifying-differential-equations'),
  ('Autonomous equation', 'An equation in which the independent variable does not appear explicitly, such as y′ = f(y).', 'classifying-differential-equations'),
  ('Ordinary differential equation', 'An equation whose unknown depends on a single variable.', 'classifying-differential-equations'),
  ('Partial differential equation', 'An equation for a function of several variables involving partial derivatives.', 'classifying-differential-equations'),
  ('Slope field', 'A grid of short segments whose slopes are given by y′ = f(x, y); solutions are tangent to them.', 'slope-fields-and-existence-and-uniqueness'),
  ('Isocline', 'A curve along which the slope f(x, y) is constant.', 'slope-fields-and-existence-and-uniqueness'),
 ],
 deck=[
  ('Why can solution curves of y′ = f(x, y) not cross when f and ∂f/∂y are continuous?', 'A crossing point would be an initial condition with **two** solutions, contradicting the uniqueness theorem.', 'slope-fields-and-existence-and-uniqueness'),
  ('What is the order of (y″)³ + y′ = x, and is it linear?', '**Second order** (highest derivative y″) and **nonlinear** because y″ is cubed.', 'classifying-differential-equations'),
  ('How do you check whether a function solves a differential equation?', 'Differentiate it, **substitute**, and confirm that both sides agree for **every** x in an interval. You do not need to know how it was found.', 'what-a-differential-equation-is'),
 ],
 bank=[
  ('what-a-differential-equation-is', 'Solutions and IVPs', [
    ('Verify y = x² + C/x solves xy′ + y = 3x².', ['y′ = 2x − C/x²', 'xy′ + y = 2x² − C/x + x² + C/x = 3x²', '**solution**']),
    ('Solve y′ = −4y, y(0) = 7.', ['**y = 7e^{−4x}**']),
    ('Find r so that y = x^{r} solves x²y″ − 2y = 0.', ['r(r − 1) − 2 = 0', '**r = 2 or r = −1**']),
  ]),
  ('classifying-differential-equations', 'Classification', [
    ('Order and linearity of y″ + y·y′ = 0.', ['**second order, nonlinear** (y·y′)']),
    ('Order and linearity of x³y‴ − y = e^{x}.', ['**third order, linear, nonhomogeneous**']),
  ]),
  ('integrals-as-solutions', 'Integrals', [
    ('Solve y′ = 1/(1 + x), y(0) = 3 for x > −1.', ['**y = ln(1 + x) + 3**']),
    ('Solve y′ = cos²x, y(0) = 0.', ['cos²x = (1 + cos 2x)/2', '**y = x/2 + (sin 2x)/4**']),
    ('Solve x″ = −2, x(0) = 0, x′(0) = 10. Max height?', ['x = 10t − t²', 'peak at t = 5', '**25**']),
  ]),
  ('slope-fields-and-existence-and-uniqueness', 'Slope fields and uniqueness', [
    ('Slope of the solution of y′ = x²y − 1 through (1, 2).', ['f(1, 2) = 2 − 1', '**1**']),
    ('Is uniqueness guaranteed for y′ = √(y − 1), y(0) = 1?', ['∂f/∂y = 1/(2√(y − 1)) undefined at y = 1', '**no**']),
    ('Straight-line solutions of y′ = 2x − y.', ['m = 2x − mx − b ⟹ m = 2, b = −2', '**y = 2x − 2**']),
  ]),
 ],
 guide='''Unit 1 sets up everything the course builds on. Read the four topics in order; each opens with a full explanation, then worked examples, common mistakes and a flashcard.

1) **What a Differential Equation Is.** Solutions, checking by substitution, general versus particular solutions, initial value problems.
2) **Classifying Differential Equations.** Order, linear versus nonlinear, homogeneous, autonomous, systems.
3) **Integrals as Solutions.** y′ = f(x) and y′ = f(y) by integration, motion problems, blow-up.
4) **Slope Fields and Existence and Uniqueness.** Direction fields, isoclines, Picard's theorem and when it fails.

**What to be able to do when you finish.** Verify a solution; classify any equation; solve y′ = f(x) and y′ = f(y) IVPs; sketch solutions from a slope field; decide whether an IVP has a unique solution.''',
 fc=('What four questions classify a differential equation, and what does each tell you?', '**ODE or PDE** (one or several variables), **order** (number of constants and conditions), **linear or not** (whether superposition and a complete theory apply), and for linear equations **homogeneous or not** (whether a particular solution is needed). Autonomy is a fifth: if x is absent, phase-line methods apply.'),
)
