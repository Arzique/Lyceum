# Unit 3: Autonomous Equations, Numerics and Models (Lebl 1.6, 1.7 + applications)
import math
from de_helpers import *

# Fig 1: phase line + logistic-type solutions y' = y(2 - y)
s = ''
p = Plot(130, 20, 500, 240, (0, 4), (-1, 3.2), True, [0, 1, 2, 3, 4], [-1, 0, 1, 2, 3])
for y0, cls in [(0.1, 'c1'), (0.5, 'c1'), (1.2, 'c1'), (3, 'c2'), (2.6, 'c2'), (-0.05, 'c3')]:
    poly(p, rk4(lambda t, y: y * (2 - y), 0, y0, 4, 300), cls)
p.line(0, 2, 4, 2, 'gh').line(0, 0, 4, 0, 'gh')
s += p.s
X = 60
s += ln(X, p.Y(-1), X, p.Y(3.2), 'ax')
s += '<circle class="dt" cx="%.1f" cy="%.1f" r="5"/>' % (X, p.Y(2)) + '<circle cx="%.1f" cy="%.1f" r="5" fill="#0b0a17" stroke="#f472b6" stroke-width="2"/>' % (X, p.Y(0))
s += arrow(X, p.Y(2.95), X, p.Y(2.25)) + arrow(X, p.Y(0.2), X, p.Y(1.75)) + arrow(X, p.Y(-0.2), X, p.Y(-0.9))
s += tx(X + 10, p.Y(2) + 4, '2 stable', 'sm', 'start') + tx(X + 10, p.Y(0) + 4, '0 unstable', 'sm', 'start') + tx(X, 14, 'phase line', 'sm')
F1 = fig(s, 660, 290, 'A vertical phase line with arrows next to solution curves of y prime equals y times 2 minus y',
         '<b>Figure 1.</b> y′ = y(2 − y). Left: the phase line, with arrows showing where y increases or decreases; y = 2 is stable (arrows point in) and y = 0 unstable (arrows point out). Right: solutions, which approach 2 from above or below and run away from 0.')
# Fig 2: Euler vs exact for y' = y, y(0)=1 h=0.5
p = Plot(50, 20, 560, 240, (0, 2.05), (0, 8), True, [0, 0.5, 1, 1.5, 2], [0, 2, 4, 6, 8])
p.curve(math.exp, 0, 2.05, 150, 'c1')
pts = [(0, 1)]
x, y = 0, 1
for k in range(4):
    y += 0.5 * y; x += 0.5; pts.append((x, y))
poly(p, pts, 'c2')
for a, b in pts: p.pt(a, b, 'dt2', 4)
p.txt(p.X(1.95), p.Y(7.39) - 4, 'exact e^{x}', 'sm', 'end').txt(p.X(2.0), p.Y(5.06) + 16, 'Euler, h = 0.5', 'sm', 'end')
F2 = fig(p.s, 640, 290, 'Euler polygon below the exact exponential curve',
         '<b>Figure 2.</b> Euler\u2019s method for y′ = y, y(0) = 1 with h = 0.5 (amber) against the exact solution eˣ (teal). Each step follows the tangent line, which lies below this convex curve, so the error grows step by step: Euler gives 5.06 at x = 2, the truth is 7.39.')
# Fig 3: falling with drag
p = Plot(50, 20, 560, 230, (0, 20), (0, 60), True, [0, 5, 10, 15, 20], [0, 20, 40, 60])
vt = 49
p.curve(lambda t: vt * (1 - math.exp(-9.8 * t / vt)), 0, 20, 150, 'c1')
p.curve(lambda t: 9.8 * t, 0, 6.1, 60, 'gh')
p.line(0, vt, 20, vt, 'c2')
p.txt(p.X(19.5), p.Y(vt) - 6, 'terminal velocity v_{T} = mg/b', 'sm', 'end').txt(p.X(5.3), p.Y(57), 'no drag: v = gt', 'sm', 'end')
F3 = fig(p.s, 640, 280, 'Velocity of a falling object with linear drag leveling off at terminal velocity',
         '<b>Figure 3.</b> A falling object with linear air resistance, mv′ = mg − bv, here with v_T = 49 m/s. The velocity rises like gt at first (dashed) and then levels off at the terminal velocity, the equilibrium of the autonomous equation.')

T = {}
T['autonomous-equations-and-phase-lines'] = dict(body=f'''
## autonomous | Autonomous equations
An equation of the form

**y′ = f(y)**

is **autonomous**: the rate of change depends only on the current state, not on the time. Many physical laws are like this, because the laws themselves do not change from one day to the next. Autonomous equations are separable, so they can be solved by integration, but often the integral is ugly and the formula tells you less than a picture. This topic is about the picture.

## critical | Critical points
The constant solutions of y′ = f(y) are the roots of f. A value y = c with f(c) = 0 is called a **critical point** or **equilibrium**: if the system starts there, it stays there forever. Between two consecutive critical points f has one sign, so every solution starting in that interval is strictly increasing (f > 0) or strictly decreasing (f < 0). By uniqueness, it can never cross a critical point, so it moves monotonically toward one end of the interval.

## phase-line | The phase line
Draw the y-axis vertically. Mark each critical point. In each interval between them, draw an arrow up where f > 0 and down where f < 0. This is the **phase line**, and it summarizes the long-term behavior of every solution at once (Figure 1).

{F1}

A critical point is

- **stable** (an attractor or sink) if the arrows on both sides point toward it: solutions starting near it approach it;
- **unstable** (a repeller or source) if both arrows point away;
- **semi-stable** if one arrow points toward it and the other away.

A quick test: if f′(c) < 0, then c is stable; if f′(c) > 0, unstable. If f′(c) = 0, look at the signs of f on each side.

## logistic | The logistic equation
Pure exponential growth P′ = kP is unrealistic for large populations. The **logistic equation**

**P′ = kP(1 − P/M)**

slows growth as P approaches the **carrying capacity** M. Its critical points are P = 0 (unstable) and P = M (stable). So every positive population tends to M, whether it starts below (growing along an S-shaped curve) or above (shrinking). Solving by separation gives

**P(t) = M / (1 + Ae^{{−kt}}), A = (M − P_{{0}})/P_{{0}}.**

The growth rate P′ is largest where P(1 − P/M) is largest, at P = M/2: the inflection point of the S curve.

## harvesting | Harvesting and bifurcation
Add constant harvesting h: P′ = kP(1 − P/M) − h. The right side is a downward parabola lowered by h. For small h it still has two roots, a lower unstable one (below which the population crashes) and an upper stable one. As h increases the roots move together, merge when h = kM/4, and vanish for larger h: then P′ < 0 for every P and the population collapses no matter where it starts. A sudden change in the number or type of critical points as a parameter varies is called a **bifurcation**. The maximum sustainable harvest is kM/4, achieved by keeping the population at M/2.

## reading | What a phase line answers
Without solving, a phase line answers: what happens as t → ∞ for each starting value? Which equilibrium is approached? Is there a threshold below which the population dies out? Can a solution oscillate? (No: solutions of autonomous first-order equations are always monotone.) To get the actual timing you still need the formula or a numerical method.
''', ex=[
 ('Find and classify the critical points of y′ = y² − 4.', ['y = ±2', "f′(y) = 2y: f′(2) = 4 > 0, f′(−2) = −4 < 0", '**y = −2 stable, y = 2 unstable**']),
 ('For y′ = y(y − 1)², classify y = 1.', ['f ≥ 0 on both sides of 1 (for y > 0)', '**semi-stable**: approached from below, left from above']),
 ('y′ = 3y(1 − y/10), y(0) = 2. Find lim y as t → ∞ and y(t).', ['logistic, M = 10, A = 4', '**y → 10, y = 10/(1 + 4e^{−3t})**']),
 ('At what population does P′ = 0.4P(1 − P/500) grow fastest, and how fast?', ['P = M/2 = 250', '**P′ = 0.4·250·0.5 = 50 per unit time**']),
 ('P′ = P(1 − P/100) − h. For which h are there equilibria?', ['P² − 100P + 100h = 0 needs 10000 − 400h ≥ 0', '**h ≤ 25** (= kM/4)']),
 ('Describe solutions of y′ = sin y with y(0) = 1.', ['critical points kπ; sin y > 0 on (0, π)', '**y increases to π**']),
 ('Why can no solution of y′ = f(y) oscillate?', ['y′ has a fixed sign between equilibria and solutions cannot cross them', '**solutions are monotone**']),
], mistakes=[
 'Classifying with f′(c) but reading the sign backwards: f′(c) < 0 is stable.',
 'Drawing solutions of an autonomous equation that cross an equilibrium line.',
 'Forgetting that a semi-stable point is unstable in practice: a small push on the wrong side moves away.',
 'Taking the logistic A as P₀/(M − P₀); it is (M − P₀)/P₀.',
], related=['separable-equations', 'first-order-models', 'stability-of-critical-points'], fc=(
 'How do you decide from f whether a critical point c of y′ = f(y) is stable?',
 'Look at the sign of f on each side, which gives the phase-line arrows: **both toward c is stable**, both away unstable, mixed semi-stable. Shortcut: **f′(c) < 0 stable, f′(c) > 0 unstable**, no conclusion if f′(c) = 0.'))

T['eulers-method-and-numerical-error'] = dict(body=f'''
## why | Why numerical methods
Most differential equations cannot be solved with a formula. Engineers solve them numerically every day, and the basic idea is a first-order Taylor approximation: if you know y and its slope at one point, step a short distance along the tangent line.

## euler | Euler's method
For y′ = f(x, y), y(x_{{0}}) = y_{{0}}, choose a step size h and set x_{{k+1}} = x_{{k}} + h and

**y_{{k+1}} = y_{{k}} + h f(x_{{k}}, y_{{k}}).**

Each step is the tangent-line approximation: the slope at the current point, times the run h, gives the rise. Organize the work in a table.

Example: y′ = x + y, y(0) = 1, h = 0.1, estimate y(0.3).

{table(['k', 'x_{k}', 'y_{k}', 'f = x_{k} + y_{k}', 'y_{k+1} = y_{k} + 0.1f'], [(0, 0, 1, 1, 1.1), (1, 0.1, 1.1, 1.2, 1.22), (2, 0.2, 1.22, 1.42, 1.362)])}

So y(0.3) ≈ 1.362. The exact solution is y = 2e^{{x}} − x − 1, with y(0.3) = 1.3997, so the error is about 0.038.

{F2}

## error | How the error behaves
Two kinds of error are at work. Each step makes a **local error** of size about h² (the Taylor remainder), because the solution curves away from its tangent. To reach a fixed x you take about 1/h steps, and the errors pile up, so the **global error** at the end is proportional to h: Euler's method is **first order**. Halving h roughly halves the error and doubles the work. Figure 2 shows how the polygon falls further and further behind a convex solution.

A practical check: compute with h and with h/2. If the answers agree to the digits you need, trust them; if not, halve again. Because the error is about Ch, the difference between the two runs is about half the error of the coarser one, so the h/2 answer can be improved further by **Richardson extrapolation**: y ≈ 2y_{{h/2}} − y_{{h}}.

## concavity | Over or under?
On a stretch where the solution is concave up (y″ > 0), every tangent line lies below the curve, so Euler **underestimates**; where it is concave down it overestimates. For y′ = f(x, y), y″ = f_{{x}} + f_{{y}}f, which can be checked at the start.

## better | Better methods
The **improved Euler method** (Heun's method) averages the slope at the start of the step with the slope at a trial endpoint:

k_{{1}} = f(x_{{k}}, y_{{k}}), k_{{2}} = f(x_{{k}} + h, y_{{k}} + hk_{{1}}), y_{{k+1}} = y_{{k}} + (h/2)(k_{{1}} + k_{{2}}).

It is second order: halving h divides the error by about 4. The classical **fourth-order Runge-Kutta method** (RK4) samples four slopes per step and weights them 1, 2, 2, 1; halving h divides its error by about 16. RK4 and its adaptive variants (which change h automatically) are what software such as MATLAB's ode45 or SciPy's solve_ivp use.

## stiff | Stability and stiffness
For y′ = −50y, Euler gives y_{{k+1}} = (1 − 50h)y_{{k}}. If h > 0.04, then |1 − 50h| > 1 and the numbers oscillate and explode, even though the true solution decays to 0. Equations with very fast decaying parts are called **stiff**, and they force tiny steps on simple methods. The lesson: a numerical answer must be sanity-checked against what you know about the equation, such as a phase line.
''', ex=[
 ('Euler, h = 0.5: y′ = y, y(0) = 1. Estimate y(1).', ['y₁ = 1.5, y₂ = 2.25', '**≈ 2.25** (exact e ≈ 2.718)']),
 ('Euler, h = 0.1: y′ = 2x, y(0) = 0. Estimate y(0.3).', ['y₁ = 0, y₂ = 0.02, y₃ = 0.06', '**≈ 0.06** (exact 0.09)']),
 ('Euler, h = 0.2: y′ = x − y, y(0) = 1. Estimate y(0.4).', ['y₁ = 1 + 0.2(−1) = 0.8', 'y₂ = 0.8 + 0.2(0.2 − 0.8) = 0.68', '**≈ 0.68**']),
 ('Improved Euler, one step h = 0.1: y′ = y, y(0) = 1.', ['k₁ = 1, k₂ = 1.1', 'y₁ = 1 + 0.05(2.1)', '**1.105** (exact 1.10517)']),
 ('With h = 0.1 Euler gives an error of 0.04 at x = 1. Estimate the error with h = 0.025.', ['first order: error ∝ h', '**about 0.01**']),
 ('Runs with h = 0.2 and h = 0.1 give 2.488 and 2.594. Richardson estimate?', ['2(2.594) − 2.488', '**≈ 2.700**']),
 ('Largest stable Euler step for y′ = −20y?', ['|1 − 20h| ≤ 1', '**h ≤ 0.1**']),
], mistakes=[
 'Updating x but using the new x with the old y (or vice versa) when computing the slope.',
 'Thinking the error is of order h² overall; that is only the error of one step.',
 'Rounding heavily at each step, which adds its own error.',
 'Trusting a numerical answer that contradicts the phase line, as with a too-large step on a stiff equation.',
], related=['slope-fields-and-existence-and-uniqueness', 'autonomous-equations-and-phase-lines'], fc=(
 'State Euler\u2019s method and its order of accuracy.',
 '**y_{k+1} = y_k + h f(x_k, y_k)**, a tangent-line step. Each step has local error about h², so the global error at a fixed x is about **Ch: first order**. Halving h halves the error.'))

T['first-order-models'] = dict(body=f'''
## recipe | The modeling recipe
A model is a differential equation built from a sentence about rates. The recipe is always:

1) Name the unknown and its units (temperature in °C, salt in kg, velocity in m/s).
2) Write the rate of change as **rate in minus rate out**, or as a physical law.
3) Identify the type (separable, linear, autonomous) and solve.
4) Fit constants from the data, then answer the question and check that the answer makes sense.

## cooling | Newton's law of cooling
An object at temperature T in surroundings at A cools (or warms) at a rate proportional to the difference:

**T′ = −k(T − A), k > 0.**

It is linear and autonomous with stable equilibrium T = A, and the solution is **T = A + (T_{{0}} − A)e^{{−kt}}**.

Example: coffee at 90 °C sits in a 20 °C room and is 70 °C after 5 minutes. Then 70 = 20 + 70e^{{−5k}}, so k = (1/5)ln(7/5) ≈ 0.0673 per minute. It reaches 40 °C when 20 = 70e^{{−kt}}, t = ln(3.5)/k ≈ 18.6 minutes.

## growth | Growth, decay and half-life
**y′ = ky** models radioactive decay (k < 0), continuously compounded interest and unchecked growth (k > 0). For decay, the **half-life** is t_{{1/2}} = ln 2/|k|. Carbon-14 has a half-life of about 5730 years, so k = −ln 2/5730. A sample with 30% of its original carbon-14 is t = ln(0.3)/k ≈ 9950 years old.

## drag | Falling with air resistance
For a mass m falling with drag proportional to velocity (downward positive),

**m v′ = mg − bv.**

The equation is linear and autonomous. Its equilibrium v_{{T}} = mg/b is the **terminal velocity**, stable, and v = v_{{T}}(1 − e^{{−bt/m}}) for a drop from rest (Figure 3). For fast objects drag is closer to quadratic, m v′ = mg − cv², still autonomous and separable, with terminal velocity √(mg/c).

{F3}

## circuits | Electric circuits
A resistor R and inductor L in series with a voltage E(t) obey Kirchhoff's law **L I′ + R I = E(t)**, linear in the current I. With constant E, I = E/R + Ce^{{−Rt/L}}: the current rises to E/R with time constant L/R. A resistor and capacitor obey **R q′ + q/C = E(t)** for the charge q; the time constant is RC. Any time you see "time constant", you are looking at the decaying exponential of a first-order linear equation.

## population | Populations with more structure
The logistic equation (see [[autonomous-equations-and-phase-lines|Phase Lines]]) adds a carrying capacity to exponential growth. Harvesting subtracts a constant or a proportion; immigration adds a constant. Each change is one more term in "rate in minus rate out", and a phase line shows the new long-term behavior before any formula.

## finance | Money
A loan balance B with interest rate r compounded continuously and payments at a rate p per year satisfies **B′ = rB − p**. The equilibrium p/r is the payment rate that keeps the balance constant; paying more makes B decrease to zero. Solving gives B = p/r + (B_{{0}} − p/r)e^{{rt}}, and setting B = 0 gives the payoff time.

## checking | Checking a model
Always ask: do the units match on both sides? Does the equilibrium make physical sense (the room temperature, the carrying capacity, the terminal velocity)? Does the solution behave sensibly for large t? A model that predicts the coffee getting colder than the room has a sign error.
''', ex=[
 ('A 100 °C object cools to 60 °C in 10 min in a 20 °C room. Temperature after 20 min?', ['e^{−10k} = 40/80 = 1/2', 'T(20) = 20 + 80(1/4)', '**40 °C**']),
 ('Half-life of a substance with y′ = −0.02y (t in years)?', ['**ln 2/0.02 ≈ 34.7 years**']),
 ('m = 2 kg, b = 0.5 kg/s, g = 9.8. Terminal velocity?', ['v_T = mg/b', '**39.2 m/s**']),
 ('RL circuit L = 2 H, R = 10 Ω, E = 20 V, I(0) = 0. Find I(t).', ['2I′ + 10I = 20', '**I = 2(1 − e^{−5t})**']),
 ('A $10,000 loan at 6% continuous interest is paid at $2,000 per year. When is it paid off?', ['B = p/r + (B₀ − p/r)e^{rt} = 33333 − 23333e^{0.06t}', 'B = 0 ⟹ e^{0.06t} = 1.4286', '**t ≈ 5.94 years**']),
 ('A sample keeps 80% of its carbon-14. Age? (half-life 5730 y)', ['t = 5730·ln(0.8)/ln(0.5)', '**≈ 1845 years**']),
 ('Quadratic drag: m v′ = mg − cv² with m = 1, c = 0.1, g = 9.8. Terminal velocity?', ['mg = cv²', '**v_T = √98 ≈ 9.9 m/s**']),
], mistakes=[
 'Writing T′ = k(T − A) with k > 0 for cooling, which makes the object run away from room temperature.',
 'Mixing units, such as a rate per minute with a time in hours.',
 'Using a pure exponential when the problem mentions a carrying capacity or a limit.',
 'Forgetting that a model is only as good as its assumptions; check the equilibrium against common sense.',
], related=['linear-equations-and-the-integrating-factor', 'autonomous-equations-and-phase-lines', 'separable-equations'], fc=(
 'Write Newton\u2019s law of cooling and its solution, and name its equilibrium.',
 '**T′ = −k(T − A)**, k > 0, with solution **T = A + (T₀ − A)e^{−kt}**. The equilibrium T = A (the surrounding temperature) is stable: every temperature relaxes toward it.'))

U = dict(
 overview='Lebl Chapter 1.6 and 1.7, with the first-order applications. Autonomous equations are understood from a phase line without solving; Euler\u2019s method and its successors approximate any equation; and a set of standard models (cooling, decay, drag, circuits, loans, populations) shows the recipe for building equations from sentences.',
 through='''**When the rule does not depend on time, a picture is enough.** The phase line of y′ = f(y) shows every equilibrium, its stability, and where every solution ends up.

**When no formula exists, step along the slope.** Euler\u2019s method is a tangent line applied repeatedly; its error shrinks in proportion to h, and Runge-Kutta methods do far better for the same work.

**Every model is rate in minus rate out.** Cooling, decay, drag, circuits and loans are all first-order linear and autonomous, so their solutions relax exponentially toward an equilibrium that has a physical meaning.''',
 formulas=[
  ('f(c) = 0: f′(c) < 0 stable, f′(c) > 0 unstable', 'critical points of y′ = f(y)', 'autonomous-equations-and-phase-lines'),
  ('P = M/(1 + Ae^{−kt}), A = (M − P₀)/P₀', 'logistic equation P′ = kP(1 − P/M)', 'autonomous-equations-and-phase-lines'),
  ('h_{max} = kM/4', 'largest sustainable constant harvest', 'autonomous-equations-and-phase-lines'),
  ('y_{k+1} = y_k + h f(x_k, y_k)', "Euler's method, global error ∝ h", 'eulers-method-and-numerical-error'),
  ('y_{k+1} = y_k + (h/2)(k₁ + k₂)', 'improved Euler, error ∝ h²', 'eulers-method-and-numerical-error'),
  ('T = A + (T₀ − A)e^{−kt}', "Newton's law of cooling", 'first-order-models'),
  ('t_{1/2} = ln 2/|k|', 'half-life', 'first-order-models'),
  ('v_T = mg/b', 'terminal velocity with linear drag', 'first-order-models'),
  ('LI′ + RI = E, time constant L/R', 'RL circuit', 'first-order-models'),
 ],
 glossary=[
  ('Critical point', 'A value c with f(c) = 0 for y′ = f(y); the constant function y = c is a solution. Also called an equilibrium.', 'autonomous-equations-and-phase-lines'),
  ('Phase line', 'A vertical line with the critical points marked and arrows showing whether y increases or decreases between them.', 'autonomous-equations-and-phase-lines'),
  ('Stable equilibrium', 'An equilibrium that nearby solutions approach as t → ∞.', 'autonomous-equations-and-phase-lines'),
  ('Carrying capacity', 'The stable equilibrium M of the logistic equation.', 'autonomous-equations-and-phase-lines'),
  ('Bifurcation', 'A change in the number or stability of equilibria as a parameter crosses a critical value.', 'autonomous-equations-and-phase-lines'),
  ("Euler's method", 'The numerical method y_{k+1} = y_k + h f(x_k, y_k), following the tangent line for one step at a time.', 'eulers-method-and-numerical-error'),
  ('Runge-Kutta method', 'A family of numerical methods that average several slopes per step; the classical fourth-order version has error ∝ h⁴.', 'eulers-method-and-numerical-error'),
  ('Stiff equation', 'An equation with rapidly decaying components that force very small steps on simple numerical methods.', 'eulers-method-and-numerical-error'),
  ('Terminal velocity', 'The constant speed a falling object approaches when drag balances gravity.', 'first-order-models'),
  ('Half-life', 'The time for a decaying quantity to fall to half its value, ln 2/|k|.', 'first-order-models'),
  ('Time constant', 'The time 1/k for e^{−kt} to fall by a factor of e; L/R for an RL circuit and RC for an RC circuit.', 'first-order-models'),
 ],
 deck=[
  ('Why is the maximum sustainable harvest of a logistic population kM/4?', 'The growth rate kP(1 − P/M) is a parabola in P with its maximum **kM/4 at P = M/2**. Any larger constant harvest makes P′ < 0 for every P, a bifurcation in which the equilibria vanish.', 'autonomous-equations-and-phase-lines'),
  ("Does Euler's method over- or underestimate a solution that is concave up?", '**Underestimates**: every tangent line lies below a concave-up curve, so each step lands low.', 'eulers-method-and-numerical-error'),
 ],
 bank=[
  ('autonomous-equations-and-phase-lines', 'Phase lines', [
    ('Classify the equilibria of y′ = y³ − y.', ['y = 0, ±1; f′ = 3y² − 1', '**0 stable; ±1 unstable**']),
    ('y′ = 2y(1 − y/50), y(0) = 10. Find y(t).', ['A = 4', '**y = 50/(1 + 4e^{−2t})**']),
    ('y′ = (y − 2)(y − 5), y(0) = 3. Limit?', ['f < 0 on (2, 5)', '**y → 2**']),
  ]),
  ('eulers-method-and-numerical-error', "Euler's method", [
    ('Euler h = 0.25: y′ = −2y, y(0) = 1. Estimate y(0.5).', ['y₁ = 0.5, y₂ = 0.25', '**0.25** (exact e^{−1} ≈ 0.368)']),
    ('Euler h = 0.5: y′ = x², y(0) = 0. Estimate y(1).', ['y₁ = 0, y₂ = 0.125', '**0.125** (exact 1/3)']),
  ]),
  ('first-order-models', 'Models', [
    ('Bacteria triple in 4 h. Doubling time?', ['k = ln 3/4', '**4 ln 2/ln 3 ≈ 2.52 h**']),
    ('RC circuit R = 100 Ω, C = 0.01 F, E = 12 V, q(0) = 0. Charge?', ['q′ + q = 0.12', '**q = 0.12(1 − e^{−t})**']),
    ('A body at 30 °C is found in a 10 °C room; an hour later it is 28 °C. Normal is 37 °C. Time since death?', ['k = ln(20/18) ≈ 0.1054', '27e^{−kt} = 20 ⟹ t ≈ 2.85 h', '**about 2.85 h before discovery**']),
  ]),
 ],
 guide='''Unit 3 completes the first-order story: understanding equations you do not solve, approximating ones you cannot solve, and building equations from physical statements.

1) **Autonomous Equations and Phase Lines.** Critical points, stability, logistic growth, harvesting and bifurcation.
2) **Euler\u2019s Method and Numerical Error.** The method, first-order error, improved Euler, Runge-Kutta, stiffness.
3) **First-Order Models.** Cooling, decay, drag, circuits, loans, populations.

**What to be able to do when you finish.** Draw a phase line and classify equilibria; run a few Euler steps by hand and estimate the error; set up and solve the standard models from a word problem. This is the end of the first test\u2019s material.''',
 fc=('What do the three topics of this unit do when a first-order equation has no convenient formula?', 'The **phase line** gives the qualitative answer (equilibria, stability, limits) with no solving; **Euler and Runge-Kutta** give numbers to any accuracy; and **modeling** is how the equation was built in the first place, as rate in minus rate out.'),
)
