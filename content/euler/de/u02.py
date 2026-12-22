# Unit 2: First-Order Solution Methods (Lebl 1.3, 1.4, 1.5, 1.8)
import math
from de_helpers import *

# Fig 1: y' = xy, solutions y = C e^{x^2/2}
p = Plot(50, 20, 560, 240, (-2.5, 2.5), (-4, 4), True, [-2, -1, 0, 1, 2], [-4, -2, 0, 2, 4])
slope_field(p, lambda x, y: x * y, rng(-2.25, 2.25, 0.5), rng(-3.5, 3.5, 0.7), 13)
for C, cls in [(1, 'c1'), (0.4, 'c2'), (-0.6, 'c3'), (0, 'gh')]:
    p.curve(lambda x: C * math.exp(x * x / 2), -2.5, 2.5, 200, cls)
p.txt(p.X(-2.4), p.Y(0) - 6, 'y = 0 (lost if you divide by y)', 'sm', 'start')
F1 = fig(p.s, 640, 290, 'Slope field of y prime equals x y with several solutions C e to the x squared over 2',
         '<b>Figure 1.</b> Solutions of y′ = xy are y = Ce<sup>x²/2</sup>. Dividing by y to separate the variables silently assumes y ≠ 0, but y = 0 (dashed) is also a solution; it corresponds to C = 0 in the final formula.')
# Fig 2: tank
s = '<rect class="bx" x="200" y="60" width="200" height="150" rx="6"/>'
s += '<rect x="201" y="110" width="198" height="99" fill="#1e3a5f" opacity="0.55"/>'
s += arrow(80, 75, 195, 75) + tx(90, 62, 'in: r_{in} L/min at c_{in} g/L', 'sm', 'start')
s += arrow(405, 195, 540, 195) + tx(415, 182, 'out: r_{out} L/min', 'sm', 'start') + tx(415, 222, 'at x(t)/V(t) g/L', 'sm', 'start')
s += tx(300, 150, 'volume V(t)', 'tx') + tx(300, 170, 'salt x(t) grams', 'tx') + tx(300, 40, 'well-stirred tank', 'ti')
s += tx(300, 245, "x′ = (rate in) − (rate out) = r_{in}c_{in} − r_{out}x/V", 'tx')
F2 = fig(s, 620, 260, 'A tank with an inflow pipe on the left and an outflow pipe on the right',
         '<b>Figure 2.</b> The mixing tank. Salt enters at the inflow concentration times the inflow rate and leaves at the tank concentration x/V times the outflow rate. If the two rates differ, V(t) changes linearly and the equation has a variable coefficient, but it is still linear.')
# Fig 3: level curves of potential F = x^2 y + y^3/3 ... use F = x^2 + xy + y^2
p = Plot(50, 20, 560, 250, (-3, 3), (-3, 3), True, [-3, -2, -1, 0, 1, 2, 3], [-3, -2, -1, 0, 1, 2, 3])
for c, cls in [(1, 'c1'), (3, 'c2'), (6, 'c3')]:
    pts = []
    for k in range(361):
        th = math.radians(k)
        # x^2 + x y + y^2 = c in polar: r^2 (1 + sin th cos th) = c
        r = math.sqrt(c / (1 + math.sin(th) * math.cos(th)))
        pts.append((r * math.cos(th), r * math.sin(th)))
    poly2(p, pts, cls)
p.txt(p.X(0.55), p.Y(0.55), 'C = 1', 'sm').txt(p.X(1.2), p.Y(1.2), 'C = 3', 'sm').txt(p.X(1.65), p.Y(1.65), 'C = 6', 'sm')
F3 = fig(p.s, 640, 300, 'Three nested ellipses, level curves of x squared plus x y plus y squared',
         '<b>Figure 3.</b> The exact equation (2x + y) dx + (x + 2y) dy = 0 has potential F = x² + xy + y². Its solutions are the level curves F = C: tilted ellipses. Along any of them dF = 0, which is exactly what the equation says.')

T = {}
T['separable-equations'] = dict(body=f'''
## idea | The idea
An equation is **separable** if the right-hand side factors into a function of x times a function of y:

**dy/dx = f(x) g(y).**

Then the variables can be moved to opposite sides, dy/g(y) = f(x) dx, and each side integrated on its own:

**∫ dy/g(y) = ∫ f(x) dx + C.**

Treating dy/dx as a fraction looks suspicious, but it is just the chain rule run backwards. If G is an antiderivative of 1/g and y = y(x) is a solution, then d/dx G(y(x)) = G′(y)y′ = y′/g(y) = f(x), so G(y(x)) = ∫f(x) dx + C. The fraction notation is a convenient way to remember this.

## steps | The method in four steps
1) Check that the equation is separable: write y′ as (function of x) × (function of y). Rewriting may be needed: y′ = e^{{x + y}} = e^{{x}}e^{{y}} is separable; y′ = x + y is not.
2) Find the **constant solutions** first: every root y = r of g(y) = 0 gives a solution y ≡ r, because then y′ = 0 = f(x)g(r).
3) Divide by g(y), integrate both sides, and add **one** constant (two constants on the two sides combine into one).
4) Solve for y if you can (explicit solution); otherwise leave the answer as an equation in x and y (implicit solution). Then apply the initial condition.

## lost | The solutions that division loses
Step 2 matters. For y′ = xy (Figure 1), dividing by y gives ln|y| = x²/2 + C, so |y| = e^{{C}}e^{{x²/2}} and y = ±e^{{C}}e^{{x²/2}}. Since ±e^{{C}} is any nonzero number, call it D: y = De^{{x²/2}}, D ≠ 0. The solution y = 0, which division threw away, fits the formula with D = 0. Sometimes the lost solution fits the formula like this and sometimes it does not: for y′ = y², the separated solution y = −1/(x + C) never equals 0 for any C, so y = 0 is a genuinely separate solution and must be listed.

{F1}

## absolute | Absolute values and the constant
When ln|y| appears, exponentiating gives |y| = e^{{C}}e^{{…}}. Rather than carrying ± signs, absorb them: y = Ae^{{…}} with A any real number (A = 0 recovering the constant solution). The same trick works whenever a constant gets transformed: 2C is just another constant, e^{{C}} a positive constant, and so on. Rename it and move on, but keep track of whether it can be zero or negative.

## implicit | Implicit solutions
Sometimes you cannot solve for y. For y′ = x/(y + e^{{y}}), separating gives ∫(y + e^{{y}}) dy = ∫ x dx, so y²/2 + e^{{y}} = x²/2 + C. That equation **is** the solution: it defines y as a function of x near any point where you can solve, even without a formula. Apply initial conditions directly to it: with y(0) = 0, C = 1.

## interval | Where the solution lives
The answer to an IVP is a function on an **interval** containing the initial point. y′ = 2xy², y(0) = 1 separates to −1/y = x² + C, C = −1, so y = 1/(1 − x²). The formula makes sense for |x| ≠ 1, but the solution through (0, 1) lives only on (−1, 1); the pieces beyond x = ±1 belong to different IVPs. Always state the interval when the formula has singularities.

## examples-in | A fuller example
Solve y′ = (1 + y²) cos x with y(0) = 1. Here g(y) = 1 + y² is never zero, so there are no constant solutions. Separate: dy/(1 + y²) = cos x dx, so arctan y = sin x + C. At x = 0, arctan 1 = π/4 = C. Hence y = tan(sin x + π/4). Since sin x + π/4 stays in [π/4 − 1, π/4 + 1] ⊂ (−π/2, π/2), the tangent never blows up and the solution exists for all x. Checking: y′ = sec²(sin x + π/4) cos x = (1 + y²) cos x.
''', ex=[
 ('Solve y′ = 3x²y, y(0) = 2.', ['dy/y = 3x² dx, ln|y| = x³ + C', '**y = 2e^{x³}**']),
 ('Solve y′ = e^{x − y}, y(0) = 1.', ['e^{y}dy = e^{x}dx, e^{y} = e^{x} + C, C = e − 1', '**y = ln(e^{x} + e − 1)**']),
 ('Solve y′ = y², y(0) = 2, and give the interval.', ['−1/y = x + C, C = −1/2', 'y = 2/(1 − 2x)', '**valid on (−∞, 1/2)**']),
 ('Solve y′ = x/y, y(1) = −2.', ['y² = x² + C, C = 3', '**y = −√(x² + 3)** (negative root to match y(1) = −2)']),
 ('Find all constant solutions of y′ = (y² − 1)sin x.', ['y² − 1 = 0', '**y = 1 and y = −1**']),
 ('Solve y′ = (y − 1)/x, y(1) = 3.', ['dy/(y − 1) = dx/x, ln|y − 1| = ln|x| + C', 'y − 1 = Ax, A = 2', '**y = 1 + 2x**']),
 ('Solve y′ = 2x(1 + y²), y(0) = 0.', ['arctan y = x² + C, C = 0', '**y = tan(x²)** on |x| < √(π/2)']),
 ('Solve y′ = y cos x, y(π/2) = e.', ['ln|y| = sin x + C, y = Ae^{sin x}', 'e = Ae', '**y = e^{sin x}**']),
], mistakes=[
 'Dividing by g(y) without first recording the constant solutions g(y) = 0.',
 'Adding a constant to both sides after integrating, then treating them as two independent constants.',
 'Writing e^{x² + C} as e^{x²} + C instead of Ae^{x²}.',
 'Choosing the wrong sign of a square root; the initial condition decides it.',
 'Calling y′ = x + y separable. The right side must be a product.',
], related=['integrals-as-solutions', 'linear-equations-and-the-integrating-factor', 'autonomous-equations-and-phase-lines'], fc=(
 'Why must you look for constant solutions before separating y′ = f(x)g(y)?',
 'Separating divides by **g(y)**, which is illegal where g(y) = 0. Each root r of g gives a **constant solution y ≡ r** that the separated formula may miss (y = 0 for y′ = y² is not of the form −1/(x + C)).'))

T['linear-equations-and-the-integrating-factor'] = dict(body=f'''
## standard | Standard form
A first-order linear equation can always be written in **standard form**

**y′ + p(x) y = f(x).**

If the equation arrives as a(x)y′ + b(x)y = c(x), divide by a(x) first; the coefficient of y′ must be 1. For example xy′ + 2y = x² becomes y′ + (2/x)y = x, so p = 2/x and f = x.

## factor | The integrating factor
The left side y′ + py looks almost like the derivative of a product. The trick is to multiply the whole equation by a function r(x) chosen so that r y′ + r p y is **exactly** (r y)′ = r y′ + r′ y. That requires r′ = rp, a separable equation for r, with solution

**r(x) = e^{{∫p(x) dx}}** (the integrating factor; no constant needed).

After multiplying, the equation reads (r y)′ = r f, which is integrated directly:

**y = (1/r) [∫ r(x) f(x) dx + C].**

For the IVP version with y(x_{{0}}) = y_{{0}}, a definite integral avoids solving for C separately: r(x)y(x) = r(x_{{0}})y_{{0}} + ∫ from x_{{0}} to x of r(s)f(s) ds.

## worked | A worked example
Solve y′ + 2xy = x, y(0) = 3. Here p = 2x, so r = e^{{x²}}. Multiply: (e^{{x²}} y)′ = xe^{{x²}}. Integrate: e^{{x²}} y = ½e^{{x²}} + C, so y = ½ + Ce^{{−x²}}. From y(0) = 3, C = 5/2. Answer: y = ½ + (5/2)e^{{−x²}}. As x → ∞ the solution approaches ½. You could predict that from the equation: y = ½ is itself a solution (y′ = 0 and 2x·½ = x), and the other term dies out.

## structure | The shape of every answer
The formula always has the form **y = y_{{p}} + C y_{{h}}**, where y_{{h}} = 1/r = e^{{−∫p}} solves the homogeneous equation y′ + py = 0, and y_{{p}} is one particular solution of the full equation. This "particular plus homogeneous" structure is the main theme of linear equations and returns in every later unit. It also explains long-term behavior: if p > 0, y_{{h}} decays and every solution forgets its initial condition and follows y_{{p}}.

## existence | Where linear solutions live
If p and f are continuous on an interval I containing x_{{0}}, the IVP has a unique solution on **all of I**. No blow-up can happen inside I, in sharp contrast with nonlinear equations. For y′ + y/(x − 2) = 1 with y(0) = 1, p is continuous on (−∞, 2), so the solution exists there and the trouble is confined to x = 2.

{F2}

## mixing | Mixing problems
Mixing tanks are the standard application (Figure 2). Let x(t) be the amount of salt in a well-stirred tank of volume V(t). Then

**x′ = (inflow rate)(inflow concentration) − (outflow rate)·x/V.**

Example: a 100 L tank starts with 5 kg of salt in water. Brine at 0.2 kg/L enters at 3 L/min, and the mixture leaves at 3 L/min, so V = 100 always. Then x′ = 0.6 − 0.03x, which is linear with p = 0.03. r = e^{{0.03t}}, so x = 20 + Ce^{{−0.03t}} and C = −15: x = 20 − 15e^{{−0.03t}}. The salt approaches 20 kg, which is the inflow concentration times the volume, as common sense demands.

If the outflow is slower, say 2 L/min, the volume grows: V = 100 + t, and x′ = 0.6 − 2x/(100 + t). Now p = 2/(100 + t), r = (100 + t)², and ((100 + t)²x)′ = 0.6(100 + t)², so (100 + t)²x = 0.2(100 + t)³ + C. From x(0) = 5, C = 50000 − 200000 = −150000, giving x = 0.2(100 + t) − 150000/(100 + t)². The coefficient is variable, but the method is identical.
''', ex=[
 ('Solve y′ + 3y = 6, y(0) = 0.', ['r = e^{3x}, (e^{3x}y)′ = 6e^{3x}', 'y = 2 + Ce^{−3x}, C = −2', '**y = 2 − 2e^{−3x}**']),
 ('Solve y′ − y = e^{2x}, y(0) = 1.', ['r = e^{−x}, (e^{−x}y)′ = e^{x}', 'y = e^{2x} + Ce^{x}, C = 0', '**y = e^{2x}**']),
 ('Solve xy′ + 2y = x², x > 0.', ['y′ + (2/x)y = x, r = x²', '(x²y)′ = x³', '**y = x²/4 + C/x²**']),
 ('Solve y′ + y tan x = cos x, y(0) = 2.', ['r = e^{∫tan x} = sec x', '(y sec x)′ = 1', '**y = (x + 2)cos x**']),
 ('Solve y′ + 2y = cos x.', ['r = e^{2x}, ∫e^{2x}cos x dx = e^{2x}(2cos x + sin x)/5', '**y = (2cos x + sin x)/5 + Ce^{−2x}**']),
 ('Solve y′ + y/x = 1/x², y(1) = 0.', ['r = x, (xy)′ = 1/x', 'xy = ln x + C, C = 0', '**y = (ln x)/x**']),
 ('A 50 L tank of pure water receives brine at 0.1 kg/L and 2 L/min; it drains at 2 L/min. Salt at time t?', ['x′ = 0.2 − x/25, x(0) = 0', '**x = 5(1 − e^{−t/25})** kg']),
 ('Solve y′ = 2y + x (careful with the sign of p).', ['y′ − 2y = x, r = e^{−2x}', '(e^{−2x}y)′ = xe^{−2x}', '**y = −x/2 − 1/4 + Ce^{2x}**']),
], mistakes=[
 'Using the integrating factor before putting the equation in standard form (coefficient of y′ equal to 1).',
 'Getting the sign of p wrong: y′ = 2y + x has p = −2, not 2.',
 'Multiplying only the left side by r(x).',
 'Forgetting to divide the constant by r(x) too: y = (∫rf + C)/r, not ∫rf/r + C.',
 'In mixing problems, using the initial volume in the outflow term when the volume is changing.',
], related=['separable-equations', 'substitution-methods', 'first-order-models'], fc=(
 'What is the integrating factor for y′ + p(x)y = f(x), and why does it work?',
 '**r = e^{∫p dx}**. It is chosen so that r′ = rp, which makes r y′ + r p y equal to **(r y)′**. The equation becomes (ry)′ = rf, which is solved by one integration: y = (∫rf dx + C)/r.'))

T['substitution-methods'] = dict(body=f'''
## idea | The idea
Many equations that are neither separable nor linear become one of the two after a change of variable. The pattern is always the same: pick a new unknown v related to y, express y′ in terms of v and v′, substitute, solve the easier equation for v, and convert back. The skill is recognizing which substitution fits.

## fab | When y′ = f(ax + by + c)
If x and y appear only through one combination, use it as the new variable. For y′ = (x − y + 1)², let v = x − y + 1. Then v′ = 1 − y′, so y′ = 1 − v′ and the equation becomes 1 − v′ = v², i.e. v′ = 1 − v², which is separable (and autonomous). Solving: ∫ dv/(1 − v²) = x + C, ½ ln|(1 + v)/(1 − v)| = x + C, so (1 + v)/(1 − v) = Ae^{{2x}}, and finally y = x + 1 − v with v = (Ae^{{2x}} − 1)/(Ae^{{2x}} + 1). The constant solutions v = ±1 (y = x and y = x + 2) should be checked separately.

## bernoulli | Bernoulli equations
A **Bernoulli equation** has the form

**y′ + p(x) y = q(x) y^{{n}}**, n ≠ 0, 1.

The power on the right makes it nonlinear. Divide by y^{{n}}: y^{{−n}}y′ + p y^{{1−n}} = q. Now set **v = y^{{1−n}}**, so v′ = (1 − n)y^{{−n}}y′, and the equation becomes

**v′ + (1 − n)p v = (1 − n)q,**

which is linear in v. Solve with an integrating factor, then y = v^{{1/(1−n)}}. (If n > 0, also note y = 0 is a solution.)

Example: y′ + y/x = x y², x > 0. Here n = 2, so v = y^{{−1}} and v′ − v/x = −x. The integrating factor is 1/x: (v/x)′ = −1, so v = −x² + Cx, and y = 1/(Cx − x²).

Bernoulli equations show up in models: the logistic equation y′ = ky − (k/M)y² is Bernoulli with n = 2, and the substitution v = 1/y turns it into a linear equation, giving another route to the logistic solution.

## homogeneous | Homogeneous equations y′ = F(y/x)
An equation is **homogeneous** (in this second sense of the word) if the right side depends only on the ratio y/x. Test: replacing x, y by tx, ty leaves the right side unchanged. Then set **v = y/x**, so y = vx and y′ = v + xv′. The equation becomes v + xv′ = F(v), i.e.

**x v′ = F(v) − v,**

which is separable: ∫ dv/(F(v) − v) = ln|x| + C.

Example: y′ = (x² + y²)/(xy). Dividing top and bottom by x² gives F(v) = (1 + v²)/v. Then xv′ = (1 + v²)/v − v = 1/v, so v dv = dx/x, v²/2 = ln|x| + C, and y² = x²(2 ln|x| + C').

## choose | Choosing a substitution
Look for these signals:

- x and y appear only as ax + by: set v = ax + by.
- A y^{{n}} on the right of an otherwise linear equation: Bernoulli, v = y^{{1−n}}.
- Every term has the same total degree (x², xy, y²): homogeneous, v = y/x.
- Otherwise, try to spot an expression whose derivative also appears, and name it v.

Always convert the final answer back to y and check it in the original equation; substitutions are easy to slip on.
''', ex=[
 ('Solve y′ = (x + y)², via v = x + y.', ['v′ = 1 + v², arctan v = x + C', '**y = tan(x + C) − x**']),
 ('Solve the Bernoulli equation y′ + y = y², y(0) = 1/2.', ['v = 1/y, v′ − v = −1', 'v = 1 + Ce^{x}, v(0) = 2 ⟹ C = 1', '**y = 1/(1 + e^{x})**']),
 ('Solve y′ − y = −y³ (Bernoulli).', ['v = y^{−2}, v′ + 2v = 2', 'v = 1 + Ce^{−2x}', '**y = ±1/√(1 + Ce^{−2x})** (and y = 0)']),
 ('Solve y′ = (y + x)/x, x > 0.', ['v = y/x, v + xv′ = v + 1', 'v = ln x + C', '**y = x ln x + Cx**']),
 ('Solve xy′ = y + x e^{y/x}.', ['v + xv′ = v + e^{v}, e^{−v}dv = dx/x', '−e^{−v} = ln|x| + C', '**y = −x ln(−ln|x| − C)**']),
 ('Solve the logistic equation P′ = P(1 − P) as a Bernoulli equation, P(0) = 1/4.', ['v = 1/P, v′ + v = 1', 'v = 1 + Ce^{−t}, v(0) = 4 ⟹ C = 3', '**P = 1/(1 + 3e^{−t})**']),
 ('Which substitution suits y′ = √(2x + y + 1)?', ['x, y only through 2x + y', '**v = 2x + y + 1**, then v′ = 2 + √v']),
], mistakes=[
 'Forgetting the chain-rule factor: if v = y^{1−n}, then v′ = (1 − n)y^{−n}y′, not y^{−n}y′.',
 'Substituting y′ = v′ when y = vx; the product rule gives y′ = v + xv′.',
 'Not converting back to y at the end.',
 'Losing the solution y = 0 of a Bernoulli equation when dividing by y^{n}.',
], related=['separable-equations', 'linear-equations-and-the-integrating-factor', 'exact-equations'], fc=(
 'What substitution turns the Bernoulli equation y′ + p(x)y = q(x)yⁿ into a linear equation, and what is that equation?',
 '**v = y^{1−n}**. Then v′ + (1 − n)p(x)v = (1 − n)q(x), which is linear in v and is solved with an integrating factor.'))

T['exact-equations'] = dict(body=f'''
## form | Equations in differential form
A first-order equation can be written as

**M(x, y) dx + N(x, y) dy = 0,**

which is the same as dy/dx = −M/N. Written this way, the roles of x and y are symmetric, and a new idea becomes visible. Recall that for a function F(x, y), the total differential is dF = F_{{x}} dx + F_{{y}} dy. If there is an F with **F_{{x}} = M and F_{{y}} = N**, the equation says dF = 0, so F is constant along every solution:

**F(x, y) = C**

is the general solution, given implicitly. Such an F is called a **potential function**, and the equation is called **exact**.

{F3}

## test | The test for exactness
How do you know whether a potential exists without trying to find it? If F_{{x}} = M and F_{{y}} = N, then M_{{y}} = F_{{xy}} = F_{{yx}} = N_{{x}} (mixed partials agree for smooth F). The converse also holds on simple regions (no holes):

**M dx + N dy = 0 is exact if and only if ∂M/∂y = ∂N/∂x.**

## find | Finding the potential
Once the test passes, recover F by integrating one piece and then fixing the leftover with the other:

1) Integrate M with respect to x, treating y as a constant: F = ∫M dx + h(y). The "constant" h(y) can depend on y.
2) Differentiate that F with respect to y and set it equal to N. This determines h′(y), which must depend on y only (if x survives, you made an error or the equation is not exact).
3) Integrate h′, and write F(x, y) = C.

Example: (2xy + 3) dx + (x² + 4y) dy = 0. M_{{y}} = 2x = N_{{x}}, exact. F = ∫(2xy + 3) dx = x²y + 3x + h(y). Then F_{{y}} = x² + h′(y) must equal x² + 4y, so h′ = 4y, h = 2y². Solution: **x²y + 3x + 2y² = C**. With y(1) = 0, C = 3.

## physics | Why it is called a potential
In physics, a force field (M, N) with a potential F is **conservative**: work done along a path depends only on the endpoints, and the level curves of F are curves of constant potential energy. The exactness test M_{{y}} = N_{{x}} is the two-dimensional version of "curl F = 0" from Calculus III. Exact equations are therefore exactly the equations whose solution curves are level curves of some function, as in Figure 3.

## factor | Integrating factors that make an equation exact
If M_{{y}} ≠ N_{{x}}, multiplying by a well-chosen μ(x, y) can make the equation exact. Two cases are easy to test:

- If (M_{{y}} − N_{{x}})/N depends on x alone, then **μ(x) = e^{{∫(M_{{y}} − N_{{x}})/N dx}}** works.
- If (N_{{x}} − M_{{y}})/M depends on y alone, then **μ(y) = e^{{∫(N_{{x}} − M_{{y}})/M dy}}** works.

Example: (3xy + y²) dx + (x² + xy) dy = 0. M_{{y}} = 3x + 2y, N_{{x}} = 2x + y, and (M_{{y}} − N_{{x}})/N = (x + y)/(x(x + y)) = 1/x. So μ = x. Multiplying gives (3x²y + xy²) dx + (x³ + x²y) dy = 0, which passes the test, and the potential is F = x³y + x²y²/2. The integrating factor for linear equations in the earlier topic is a special case of this idea.

## separable-link | Separable equations are exact
A separable equation f(x) dx − dy/g(y) = 0 is automatically exact (M depends only on x and N only on y, so both mixed partials are zero). The exact-equation method thus generalizes separation of variables.
''', ex=[
 ('Is (2x + y) dx + (x − 2y) dy = 0 exact? Solve it.', ['M_{y} = 1 = N_{x}, exact', 'F = x² + xy + h(y), h′ = −2y', '**x² + xy − y² = C**']),
 ('Solve (y e^{x} + 2x) dx + (e^{x} + 3y²) dy = 0.', ['M_{y} = e^{x} = N_{x}', 'F = ye^{x} + x² + h, h′ = 3y²', '**ye^{x} + x² + y³ = C**']),
 ('Solve (cos y + 2x) dx − x sin y dy = 0, y(1) = 0.', ['M_{y} = −sin y = N_{x}', 'F = x cos y + x²', '**x cos y + x² = 2**']),
 ('Is (x²y) dx + (xy²) dy = 0 exact?', ['M_{y} = x², N_{x} = y²', '**not exact**']),
 ('Find an integrating factor for y dx + (2x − ye^{y}) dy = 0.', ['M_{y} = 1, N_{x} = 2', '(N_{x} − M_{y})/M = 1/y', '**μ = y**']),
 ('Solve the previous equation.', ['y² dx + (2xy − y²e^{y}) dy = 0', 'F = xy² − (y² − 2y + 2)e^{y}', '**xy² − (y² − 2y + 2)e^{y} = C**']),
 ('Solve (3x² + y) dx + (x + 4y³) dy = 0, y(0) = 1.', ['F = x³ + xy + y⁴', '**x³ + xy + y⁴ = 1**']),
], mistakes=[
 'Swapping the test: compare ∂M/∂y with ∂N/∂x, not ∂M/∂x with ∂N/∂y.',
 'Treating h(y) as an ordinary constant and losing the y-terms of N.',
 'Writing the answer as F(x, y) instead of F(x, y) = C.',
 'Adding N integrated in y to M integrated in x and double counting shared terms like x²y.',
], related=['separable-equations', 'linear-equations-and-the-integrating-factor', 'substitution-methods'], fc=(
 'How do you test whether M dx + N dy = 0 is exact, and what is its solution when it is?',
 'It is exact when **∂M/∂y = ∂N/∂x**. Then there is a potential F with F_x = M, F_y = N, and the solutions are the level curves **F(x, y) = C**.'))

U = dict(
 overview='Lebl Chapter 1.3 to 1.5 and 1.8. Four methods that solve most first-order equations in closed form: separation of variables, the integrating factor for linear equations, substitutions that reduce an equation to one of those two, and exact equations solved with a potential function.',
 through='''**Every method in this unit reduces the equation to an integral.** Separation integrates each variable on its own side; the integrating factor turns the left side into a single derivative; exact equations integrate a potential; substitutions exist only to reach one of the first three.

**Recognition is the real skill.** A product f(x)g(y) means separable; y′ + py = f means linear; a power yⁿ on the right means Bernoulli; equal total degrees mean y/x; matching mixed partials mean exact.

**Linear equations have structure.** Their answers are always y_p + C·y_h, and they exist on every interval where p and f are continuous. That structure becomes the main theme of Units 4 and 5.''',
 formulas=[
  ('∫ dy/g(y) = ∫ f(x) dx + C', 'separable y′ = f(x)g(y); also check g(y) = 0', 'separable-equations'),
  ('r = e^{∫p dx}, (ry)′ = rf', 'integrating factor for y′ + py = f', 'linear-equations-and-the-integrating-factor'),
  ('y = (∫ rf dx + C)/r', 'general solution of a linear equation', 'linear-equations-and-the-integrating-factor'),
  ("x′ = r_{in}c_{in} − r_{out}x/V", 'mixing tank, V = V₀ + (r_{in} − r_{out})t', 'linear-equations-and-the-integrating-factor'),
  ('v = y^{1−n}: v′ + (1 − n)pv = (1 − n)q', 'Bernoulli y′ + py = qyⁿ', 'substitution-methods'),
  ('v = y/x: xv′ = F(v) − v', 'homogeneous y′ = F(y/x)', 'substitution-methods'),
  ('M_{y} = N_{x} ⟺ exact; solution F(x, y) = C', 'F_x = M, F_y = N', 'exact-equations'),
  ('μ(x) = e^{∫(M_{y} − N_{x})/N dx}', 'integrating factor for exactness', 'exact-equations'),
 ],
 glossary=[
  ('Separable equation', 'A first-order equation y′ = f(x)g(y) whose variables can be moved to opposite sides and integrated separately.', 'separable-equations'),
  ('Implicit solution', 'A solution given as an equation in x and y rather than as y = formula.', 'separable-equations'),
  ('Integrating factor', 'A function that multiplies an equation to turn one side into an exact derivative; for y′ + py = f it is e^{∫p}.', 'linear-equations-and-the-integrating-factor'),
  ('Standard form', 'y′ + p(x)y = f(x): a first-order linear equation with the coefficient of y′ equal to 1.', 'linear-equations-and-the-integrating-factor'),
  ('Bernoulli equation', 'y′ + p(x)y = q(x)yⁿ, made linear by v = y^{1−n}.', 'substitution-methods'),
  ('Homogeneous equation (first order)', 'An equation y′ = F(y/x) whose right side depends only on y/x; solved with v = y/x.', 'substitution-methods'),
  ('Exact equation', 'M dx + N dy = 0 with M_y = N_x; its solutions are level curves of a potential.', 'exact-equations'),
  ('Potential function', 'A function F with F_x = M and F_y = N; the solutions of an exact equation are F = C.', 'exact-equations'),
 ],
 deck=[
  ('How do you recognize which first-order method to use?', 'Product f(x)g(y): **separable**. y′ + py = f: **linear**. Extra yⁿ on the right: **Bernoulli**. Same total degree in x and y: **v = y/x**. M_y = N_x: **exact**. x and y only as ax + by: **v = ax + by**.', 'separable-equations'),
  ('Why does every first-order linear solution have the form y = y_p + Cy_h?', 'Dividing (∫rf + C) by r gives **y_p = (∫rf)/r** plus **C/r**, and 1/r = e^{−∫p} solves the homogeneous equation y′ + py = 0.', 'linear-equations-and-the-integrating-factor'),
 ],
 bank=[
  ('separable-equations', 'Separable', [
    ('Solve y′ = 6xy², y(0) = 1.', ['−1/y = 3x² + C, C = −1', '**y = 1/(1 − 3x²)**, |x| < 1/√3']),
    ('Solve y′ = (2 + y)/(x + 1), y(0) = 1.', ['ln|2 + y| = ln|x + 1| + C', '2 + y = 3(x + 1)', '**y = 3x + 1**']),
    ('Solve y′ = x e^{−y}, y(0) = 0.', ['e^{y} = x²/2 + 1', '**y = ln(x²/2 + 1)**']),
  ]),
  ('linear-equations-and-the-integrating-factor', 'Linear', [
    ('Solve y′ + 4y = 8, y(0) = 5.', ['**y = 2 + 3e^{−4x}**']),
    ('Solve y′ − (2/x)y = x³, x > 0.', ['r = x^{−2}, (y/x²)′ = x', '**y = x⁴/2 + Cx²**']),
    ('Solve y′ + y = x, y(0) = 0.', ['y = x − 1 + Ce^{−x}, C = 1', '**y = x − 1 + e^{−x}**']),
    ('200 L of brine with 10 kg salt; pure water in at 4 L/min, out at 4 L/min. When is there 5 kg?', ['x = 10e^{−t/50}', '**t = 50 ln 2 ≈ 34.7 min**']),
  ]),
  ('substitution-methods', 'Substitution', [
    ('Solve y′ − y/x = y²/x (Bernoulli), x > 0.', ['v = 1/y, v′ + v/x = −1/x', 'xv = −x + C', '**y = x/(C − x)**']),
    ('Solve y′ = y/x + x/y, x > 0.', ['v = y/x, xv′ = 1/v', '**y² = x²(2 ln x + C)**']),
  ]),
  ('exact-equations', 'Exact', [
    ('Solve (2xy² + 1) dx + 2x²y dy = 0.', ['F = x²y² + x', '**x²y² + x = C**']),
    ('Solve (sin y + y cos x) dx + (x cos y + sin x) dy = 0.', ['F = x sin y + y sin x', '**x sin y + y sin x = C**']),
  ]),
 ],
 guide='''Unit 2 is the toolkit for first-order equations. Read the topics in order, then use the worked-problem page and the practice button to drill recognition, which is what exams test.

1) **Separable Equations.** Separating, constant solutions, implicit answers, intervals.
2) **Linear Equations and the Integrating Factor.** Standard form, e^{∫p}, mixing tanks.
3) **Substitution Methods.** Bernoulli, y/x, and v = ax + by.
4) **Exact Equations.** The test M_y = N_x, potential functions, integrating factors for exactness.

**What to be able to do when you finish.** Decide quickly which method applies to a first-order equation and carry it through, including initial conditions and the interval of validity. The [[differential-equations-choosing-a-method|method chooser]] summarizes the signals.''',
 fc=('Name the four first-order methods of this unit and the one idea they share.', '**Separation of variables, the integrating factor, substitution (Bernoulli, y/x, ax + by) and exact equations.** Each reduces the equation to **integrating** something: each variable separately, (ry)′ = rf, or a potential F with dF = 0.'),
)
