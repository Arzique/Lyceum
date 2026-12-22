# Unit 8: The Laplace Transform (Lebl 6.1 to 6.4)
import math
from de_helpers import *

# Fig 1: the transform machine
s = '<rect class="bx" x="20" y="40" width="160" height="60" rx="8"/>' + tx(100, 66, 'ODE in t', 'ti') + tx(100, 86, "y″ + 3y′ + 2y = f(t)", 'sm')
s += '<rect class="bx" x="440" y="40" width="160" height="60" rx="8"/>' + tx(520, 66, 'algebra in s', 'ti') + tx(520, 86, '(s² + 3s + 2)Y = F + …', 'sm')
s += '<rect class="bx" x="440" y="150" width="160" height="60" rx="8"/>' + tx(520, 176, 'solve for Y(s)', 'ti') + tx(520, 196, 'partial fractions', 'sm')
s += '<rect class="bx" x="20" y="150" width="160" height="60" rx="8"/>' + tx(100, 176, 'solution y(t)', 'ti') + tx(100, 196, 'read from the table', 'sm')
s += arrow(185, 70, 435, 70) + tx(310, 60, 'ℒ (transform)', 'sm') + arrow(520, 105, 520, 145) + arrow(435, 180, 185, 180) + tx(310, 170, 'ℒ⁻¹ (invert)', 'sm')
F1 = fig(s, 620, 225, 'Flow chart: transform the equation, solve algebraically, invert',
         '<b>Figure 1.</b> The Laplace method. The transform turns derivatives into multiplication by s, so a linear IVP with its initial conditions becomes one algebraic equation. Solve it for Y(s), split into table entries, and invert.')
# Fig 2: step function and switched forcing
p = Plot(50, 20, 560, 200, (0, 8), (-0.3, 1.4), True, [0, 2, 4, 6, 8], [0, 1])
p.s += '<polyline class="c2" points="%.1f,%.1f %.1f,%.1f %.1f,%.1f %.1f,%.1f %.1f,%.1f %.1f,%.1f"/>' % (p.X(0), p.Y(0), p.X(2), p.Y(0), p.X(2), p.Y(1), p.X(5), p.Y(1), p.X(5), p.Y(0), p.X(8), p.Y(0))
p.txt(p.X(3.5), p.Y(1.12), 'u(t − 2) − u(t − 5)', 'sm')
def resp(t):
    a = 0 if t < 2 else 1 - math.exp(-(t - 2))
    b = 0 if t < 5 else 1 - math.exp(-(t - 5))
    return a - b
p.curve(resp, 0, 8, 400, 'c1')
p.txt(p.X(6.2), p.Y(0.55), 'response y(t)', 'sm', 'start')
F2 = fig(p.s, 640, 250, 'A rectangular pulse and the response of y prime plus y to it',
         '<b>Figure 2.</b> A switch turned on at t = 2 and off at t = 5 is u(t − 2) − u(t − 5) (amber). The solution of y′ + y equal to that pulse, from rest (teal), charges toward 1 while the switch is on and decays after.')
# Fig 3: delta approximations
p = Plot(50, 20, 560, 200, (-0.5, 2.5), (0, 5.5), True, [0, 1, 2], [0, 1, 2, 3, 4, 5])
for w, cls in [(1, 'gh'), (0.5, 'c2'), (0.2, 'c1')]:
    h = 1 / w
    p.s += '<polyline class="%s" points="%.1f,%.1f %.1f,%.1f %.1f,%.1f %.1f,%.1f %.1f,%.1f %.1f,%.1f"/>' % (cls, p.X(-0.5), p.Y(0), p.X(1), p.Y(0), p.X(1), p.Y(h), p.X(1 + w), p.Y(h), p.X(1 + w), p.Y(0), p.X(2.5), p.Y(0))
p.txt(p.X(1.3), p.Y(5.15), 'width 0.2, height 5', 'sm', 'start').txt(p.X(1.6), p.Y(2.15), 'width 0.5, height 2', 'sm', 'start').txt(p.X(2.05), p.Y(1.15), 'width 1', 'sm', 'start')
F3 = fig(p.s, 640, 250, 'Rectangular pulses of area one becoming narrower and taller',
         '<b>Figure 3.</b> Pulses of area 1 starting at t = 1, narrower and taller. Their limit is the delta function δ(t − 1): zero except at t = 1, with total area 1. It models a hammer blow, a voltage spike or a dose given at one instant.')

T = {}
T['the-laplace-transform'] = dict(body=f'''
## idea | The idea
The **Laplace transform** turns a function of time f(t) into a function of a new variable s:

**F(s) = ℒ{{f}}(s) = ∫ from 0 to ∞ of e^{{−st}} f(t) dt,**

for every s where the improper integral converges. Its value for differential equations is one property, proved in the next topic: it turns **differentiation into multiplication by s**. A linear differential equation with constant coefficients becomes an algebraic equation, which is solved for F and then transformed back (Figure 1). It is the method engineers use for circuits and control systems, and it handles switched and impulsive forcing that the earlier methods struggle with.

{F1}

## computing | Computing transforms from the definition
ℒ{{1}} = ∫_{{0}}^{{∞}} e^{{−st}} dt = [−e^{{−st}}/s]_{{0}}^{{∞}} = 1/s for s > 0.

ℒ{{e^{{at}}}} = ∫_{{0}}^{{∞}} e^{{−(s−a)t}} dt = 1/(s − a) for s > a.

ℒ{{t}}: integrate by parts with u = t, dv = e^{{−st}}dt: = [−te^{{−st}}/s]_{{0}}^{{∞}} + (1/s)∫e^{{−st}}dt = 1/s². Repeating gives **ℒ{{t^{{n}}}} = n!/s^{{n+1}}**.

ℒ{{sin ωt}} and ℒ{{cos ωt}} come from ℒ{{e^{{iωt}}}} = 1/(s − iω) = (s + iω)/(s² + ω²), whose real and imaginary parts are **s/(s² + ω²)** and **ω/(s² + ω²)**.

## table | The basic table
{table(['f(t)', 'F(s)'], [('1', '1/s'), ('t^{n}', 'n!/s^{n+1}'), ('e^{at}', '1/(s − a)'), ('sin ωt', 'ω/(s² + ω²)'), ('cos ωt', 's/(s² + ω²)'), ('sinh ωt', 'ω/(s² − ω²)'), ('cosh ωt', 's/(s² − ω²)')])}

The full table, with the rules, is on the [[differential-equations-laplace-transform-table|Laplace Transform Table]] page.

## linearity | Linearity
Because integrals are linear, **ℒ{{af + bg}} = aF + bG**. So ℒ{{3t² − 5e^{{2t}} + 4 cos 3t}} = 6/s³ − 5/(s − 2) + 4s/(s² + 9).

## shift | The first shifting theorem
Multiplying by an exponential shifts the transform:

**ℒ{{e^{{at}}f(t)}} = F(s − a).**

Proof: e^{{−st}}e^{{at}} = e^{{−(s−a)t}}. So ℒ{{e^{{2t}}cos 3t}} = (s − 2)/((s − 2)² + 9) and ℒ{{t³e^{{−t}}}} = 6/(s + 1)⁴. Read backwards, it is the key to inverting quadratic denominators.

## exist | When the transform exists
If f is piecewise continuous and grows no faster than Me^{{ct}} (exponential order), the transform exists for s > c. Polynomials, exponentials, sines and cosines all qualify; e^{{t²}} does not. Also F(s) → 0 as s → ∞, so something like s/(s + 1) is not the transform of an ordinary function.

## inverse | The inverse transform
Each continuous f has only one transform, so the table can be read backwards: ℒ^{{−1}}{{F}} is the function whose transform is F. Inversion is pattern matching, often after algebra:

- ℒ^{{−1}}{{5/s⁴}} = (5/6)t³, by adjusting the constant to match n!/s^{{n+1}}.
- ℒ^{{−1}}{{(2s + 3)/(s² + 4)}} = 2cos 2t + (3/2)sin 2t, splitting the numerator.
- ℒ^{{−1}}{{1/(s² + 4s + 13)}}: complete the square, (s + 2)² + 9, so the answer is (1/3)e^{{−2t}}sin 3t.
- ℒ^{{−1}}{{1/(s(s + 1))}}: partial fractions 1/s − 1/(s + 1), so 1 − e^{{−t}}.
''', ex=[
 ('ℒ{4t³ − 2}.', ['4·6/s⁴ − 2/s', '**24/s⁴ − 2/s**']),
 ('ℒ{e^{−3t}sin 2t}.', ['shift ω/(s² + ω²) by a = −3', '**2/((s + 3)² + 4)**']),
 ('ℒ{cos²t} (use cos²t = (1 + cos 2t)/2).', ['**1/(2s) + s/(2(s² + 4))**']),
 ('ℒ⁻¹{3/(s − 5)}.', ['**3e^{5t}**']),
 ('ℒ⁻¹{(s + 1)/(s² + 9)}.', ['**cos 3t + (1/3)sin 3t**']),
 ('ℒ⁻¹{1/((s − 1)³)}.', ['t²/2! shifted by a = 1', '**(t²/2)e^{t}**']),
 ('ℒ⁻¹{(s + 3)/(s² + 6s + 13)}.', ['(s + 3)/((s + 3)² + 4)', '**e^{−3t}cos 2t**']),
 ('ℒ⁻¹{2/(s² − 1)}.', ['**2 sinh t = e^{t} − e^{−t}**']),
], mistakes=[
 'Forgetting n! in ℒ{tⁿ} = n!/s^{n+1}; ℒ{t³} is 6/s⁴, not 1/s⁴.',
 'Shifting the wrong way: e^{at}f(t) gives F(s − a), so e^{−2t} gives F(s + 2).',
 'Assuming ℒ{fg} = FG; products in t do not become products in s (that is convolution).',
 'Leaving a quadratic denominator unsquared and missing the shift.',
], related=['solving-ivps-with-the-laplace-transform', 'step-functions-and-the-second-shifting-theorem', 'differential-equations-laplace-transform-table'], fc=(
 'State the first shifting theorem and use it on e^{at}cos ωt.',
 '**ℒ{e^{at}f(t)} = F(s − a)**. Since ℒ{cos ωt} = s/(s² + ω²), ℒ{e^{at}cos ωt} = **(s − a)/((s − a)² + ω²)**.'))

T['solving-ivps-with-the-laplace-transform'] = dict(body=f'''
## derivative | Transforms of derivatives
Integration by parts gives the property that makes everything work:

**ℒ{{y′}} = sY(s) − y(0),**

and applying it twice,

**ℒ{{y″}} = s²Y(s) − sy(0) − y′(0).**

In general ℒ{{y^{{(n)}}}} = s^{{n}}Y − s^{{n−1}}y(0) − … − y^{{(n−1)}}(0). The initial conditions are built in, so there is no separate step to fit constants.

## method | The method
1) Transform both sides of the equation, using the derivative rules and the table.
2) Solve the resulting algebraic equation for Y(s).
3) Rewrite Y(s) as a sum of table entries (partial fractions, completing the square).
4) Invert term by term.

## example1 | A first example
Solve y″ + 3y′ + 2y = 0, y(0) = 1, y′(0) = 0. Transform:

(s²Y − s) + 3(sY − 1) + 2Y = 0, so (s² + 3s + 2)Y = s + 3 and Y = (s + 3)/((s + 1)(s + 2)).

Partial fractions: (s + 3)/((s + 1)(s + 2)) = 2/(s + 1) − 1/(s + 2). Invert: **y = 2e^{{−t}} − e^{{−2t}}**. Notice that the denominator s² + 3s + 2 is the characteristic polynomial: the Laplace method contains the characteristic equation inside it.

## example2 | With forcing
Solve y″ + y = 2e^{{t}}, y(0) = 0, y′(0) = 1. Transform: s²Y − 1 + Y = 2/(s − 1), so

Y = 1/(s² + 1) + 2/((s − 1)(s² + 1)).

Partial fractions: 2/((s − 1)(s² + 1)) = A/(s − 1) + (Bs + C)/(s² + 1). Multiplying out, 2 = A(s² + 1) + (Bs + C)(s − 1). s = 1 gives A = 1; the s² coefficient gives A + B = 0, B = −1; the constant term gives A − C = 2, C = −1. So Y = 1/(s² + 1) + 1/(s − 1) − s/(s² + 1) − 1/(s² + 1) = 1/(s − 1) − s/(s² + 1), and **y = e^{{t}} − cos t**. Check: y″ + y = e^{{t}} + cos t + e^{{t}} − cos t = 2e^{{t}}, y(0) = 0, y′(0) = 1 + 0 = 1.

## partial | Partial fractions reminders
- Distinct linear factors: A/(s − a) + B/(s − b); cover-up gives each constant: A = (numerator)/(other factors) evaluated at s = a.
- Repeated factor (s − a)²: A/(s − a) + B/(s − a)², inverting to Ae^{{at}} + Bte^{{at}}.
- Irreducible quadratic: (Bs + C)/(s² + bs + c); complete the square to invert into e^{{αt}}cos and sin.

## transfer | The transfer function
For ay″ + by′ + cy = f(t) with zero initial conditions, Y(s) = F(s)/(as² + bs + c). The factor **H(s) = 1/(as² + bs + c)** depends only on the system, not on the input, and is called the **transfer function**. Output = transfer function × input, in the s-world. Its denominator's roots (the **poles**) are the characteristic roots: poles with negative real parts mean a stable system.

## systems | Systems of equations
The method works for systems too: transform each equation, solve the algebraic linear system for X(s) and Y(s) (Cramer's rule is handy), and invert. For x′ = y, y′ = −x with x(0) = 1, y(0) = 0: sX − 1 = Y, sY = −X, so X = s/(s² + 1), Y = −1/(s² + 1), and x = cos t, y = −sin t.
''', ex=[
 ('Solve y′ + 2y = 0, y(0) = 3.', ['sY − 3 + 2Y = 0', '**y = 3e^{−2t}**']),
 ('Solve y′ − y = 1, y(0) = 0.', ['Y = 1/(s(s − 1)) = 1/(s − 1) − 1/s', '**y = e^{t} − 1**']),
 ('Solve y″ + 4y = 0, y(0) = 2, y′(0) = 4.', ['Y = (2s + 4)/(s² + 4)', '**y = 2cos 2t + 2sin 2t**']),
 ('Solve y″ − y′ − 2y = 0, y(0) = 0, y′(0) = 3.', ['Y = 3/((s − 2)(s + 1)) = 1/(s − 2) − 1/(s + 1)', '**y = e^{2t} − e^{−t}**']),
 ('Solve y″ + 2y′ + y = 0, y(0) = 1, y′(0) = 0.', ['Y = (s + 2)/(s + 1)² = 1/(s + 1) + 1/(s + 1)²', '**y = (1 + t)e^{−t}**']),
 ('Solve y″ + y = t, y(0) = 0, y′(0) = 0.', ['Y = 1/(s²(s² + 1)) = 1/s² − 1/(s² + 1)', '**y = t − sin t**']),
 ('Solve y″ + 2y′ + 5y = 0, y(0) = 1, y′(0) = −1.', ['Y = (s + 1)/((s + 1)² + 4)', '**y = e^{−t}cos 2t**']),
 ('Transfer function of y″ + 5y′ + 6y = f.', ['**H(s) = 1/(s² + 5s + 6)**, poles −2, −3 (stable)']),
], mistakes=[
 'Writing ℒ{y″} = s²Y − y′(0) − sy(0) with the wrong pairing: s multiplies y(0), not y′(0).',
 'Forgetting the initial-condition terms entirely, which solves the zero-initial-condition problem instead.',
 'Setting up partial fractions with a constant over an irreducible quadratic instead of Bs + C.',
 'Inverting 1/(s² + 4) as sin 2t instead of (1/2)sin 2t.',
], related=['the-laplace-transform', 'step-functions-and-the-second-shifting-theorem', 'constant-coefficient-equations'], fc=(
 'What are the transforms of y′ and y″, and why do they make the Laplace method work?',
 '**ℒ{y′} = sY − y(0)** and **ℒ{y″} = s²Y − sy(0) − y′(0)**. Derivatives become multiplication by s, with the initial conditions built in, so a linear IVP becomes **one algebraic equation** for Y.'))

T['step-functions-and-the-second-shifting-theorem'] = dict(body=f'''
## step | The Heaviside step function
Switches are everywhere: a voltage turned on at t = 2, a force removed after 5 seconds. They are modeled with the **unit step** (Heaviside) function

**u(t − a) = 0 for t < a, 1 for t ≥ a.**

Multiplying a function by u(t − a) turns it on at t = a. A pulse on from a to b is u(t − a) − u(t − b) (Figure 2), and a piecewise function can be written with steps: f(t) = 2 for t < 3 and t² for t ≥ 3 is f = 2 + (t² − 2)u(t − 3). The rule: at each switch point, add (new formula − old formula) × u(t − a).

{F2}

## transform | Transforming steps
Directly from the definition, ℒ{{u(t − a)}} = ∫_{{a}}^{{∞}} e^{{−st}} dt = **e^{{−as}}/s**.

## second-shift | The second shifting theorem
If a function is delayed by a and switched on at a, its transform picks up a factor e^{{−as}}:

**ℒ{{f(t − a)u(t − a)}} = e^{{−as}}F(s).**

The substitution τ = t − a in the integral proves it. Read backwards, it inverts exponentials in s:

**ℒ^{{−1}}{{e^{{−as}}F(s)}} = f(t − a)u(t − a).**

Note the shift in **t** inside f. So ℒ^{{−1}}{{e^{{−2s}}/s²}} = (t − 2)u(t − 2), a ramp starting at t = 2, not t·u(t − 2).

## not-shifted | Transforming g(t)u(t − a) when g is not shifted
Often the function is given unshifted, like t²u(t − 3). Rewrite it in terms of t − 3: t² = ((t − 3) + 3)² = (t − 3)² + 6(t − 3) + 9. Then ℒ{{t²u(t − 3)}} = e^{{−3s}}(2/s³ + 6/s² + 9/s). An equivalent formula is **ℒ{{g(t)u(t − a)}} = e^{{−as}}ℒ{{g(t + a)}}**.

## example | A switched input
Solve y′ + y = u(t − 2) − u(t − 5), y(0) = 0 (an RC circuit charged by a 3-second pulse). Transform: (s + 1)Y = (e^{{−2s}} − e^{{−5s}})/s, so Y = (e^{{−2s}} − e^{{−5s}})·1/(s(s + 1)). Since 1/(s(s + 1)) = 1/s − 1/(s + 1) inverts to g(t) = 1 − e^{{−t}},

**y = g(t − 2)u(t − 2) − g(t − 5)u(t − 5).**

So y = 0 before 2, 1 − e^{{−(t−2)}} from 2 to 5, and e^{{−(t−5)}} − e^{{−(t−2)}} after 5: charging, then discharging, exactly as Figure 2 shows. Earlier methods would need three separate IVPs matched at the switch times; the transform does it in one pass.

## second-order | A switched force on a spring
Solve y″ + 4y = 8u(t − π), y(0) = 0, y′(0) = 0. Then (s² + 4)Y = 8e^{{−πs}}/s, Y = e^{{−πs}}·8/(s(s² + 4)) and 8/(s(s² + 4)) = 2/s − 2s/(s² + 4) inverts to 2 − 2cos 2t. So y = (2 − 2cos 2(t − π))u(t − π) = (2 − 2cos 2t)u(t − π): at rest until t = π, then oscillating about the new equilibrium 2.

## periodic | Periodic functions
For a function with period T, ℒ{{f}} = (1/(1 − e^{{−Ts}}))∫_{{0}}^{{T}} e^{{−st}}f(t) dt. A square wave or sawtooth fed into a circuit can be handled this way, though Fourier series (Unit 11) are often more illuminating for steady states.
''', ex=[
 ('Write f = 0 for t < 1, 4 for 1 ≤ t < 3, 0 for t ≥ 3 with steps.', ['**f = 4u(t − 1) − 4u(t − 3)**']),
 ('ℒ{(t − 2)³u(t − 2)}.', ['**6e^{−2s}/s⁴**']),
 ('ℒ{t u(t − 1)}.', ['t = (t − 1) + 1', '**e^{−s}(1/s² + 1/s)**']),
 ('ℒ⁻¹{e^{−3s}/(s − 2)}.', ['**e^{2(t − 3)}u(t − 3)**']),
 ('ℒ⁻¹{e^{−πs}s/(s² + 1)}.', ['cos(t − π) = −cos t', '**−cos t · u(t − π)**']),
 ('Solve y′ + 2y = 4u(t − 1), y(0) = 0.', ['Y = e^{−s}·4/(s(s + 2)) = e^{−s}(2/s − 2/(s + 2))', '**y = 2(1 − e^{−2(t − 1)})u(t − 1)**']),
 ('Solve y″ + y = u(t − 2), y(0) = y′(0) = 0.', ['1/(s(s² + 1)) ⟹ 1 − cos t', '**y = (1 − cos(t − 2))u(t − 2)**']),
], mistakes=[
 'Inverting e^{−as}F(s) as f(t)u(t − a) without shifting the argument to t − a.',
 'Transforming t²u(t − 3) as e^{−3s}·2/s³; the function must first be written in powers of t − 3.',
 'Writing a pulse as u(t − a) + u(t − b) instead of u(t − a) − u(t − b).',
 'Confusing the two shifting theorems: e^{at} shifts s; e^{−as} shifts t.',
], related=['the-laplace-transform', 'solving-ivps-with-the-laplace-transform', 'dirac-delta-and-impulse-response'], fc=(
 'State the second shifting theorem, forward and backward.',
 '**ℒ{f(t − a)u(t − a)} = e^{−as}F(s)**, and **ℒ⁻¹{e^{−as}F(s)} = f(t − a)u(t − a)**: a factor e^{−as} means "delay by a and switch on at a".'))

T['convolution'] = dict(body=f'''
## problem | Products of transforms
Inverting a product F(s)G(s) is not the product f(t)g(t). The correct answer is the **convolution**

**(f ∗ g)(t) = ∫ from 0 to t of f(τ) g(t − τ) dτ,**

and the **convolution theorem** says

**ℒ{{f ∗ g}} = F(s)G(s).**

Convolution is commutative (f ∗ g = g ∗ f), associative and distributive, like multiplication, but 1 ∗ f ≠ f: 1 ∗ f = ∫_{{0}}^{{t}} f(τ) dτ.

## compute | Computing a convolution
Example: e^{{t}} ∗ e^{{2t}} = ∫_{{0}}^{{t}} e^{{τ}}e^{{2(t−τ)}} dτ = e^{{2t}}∫_{{0}}^{{t}} e^{{−τ}} dτ = e^{{2t}}(1 − e^{{−t}}) = e^{{2t}} − e^{{t}}. Check with the theorem: 1/((s − 1)(s − 2)) = 1/(s − 2) − 1/(s − 1), which inverts to e^{{2t}} − e^{{t}}.

Example: t ∗ sin t = ∫_{{0}}^{{t}} τ sin(t − τ) dτ = t − sin t, matching 1/(s²(s² + 1)) = 1/s² − 1/(s² + 1).

## inversion | Inverting with convolution
Convolution is useful when partial fractions are tedious. ℒ^{{−1}}{{1/(s² + 1)²}} = sin t ∗ sin t = ∫_{{0}}^{{t}} sin τ sin(t − τ) dτ = (sin t − t cos t)/2, using sin A sin B = ½[cos(A − B) − cos(A + B)].

## duhamel | Solutions as convolutions
For ay″ + by′ + cy = f(t) with zero initial conditions, Y = H(s)F(s), where H = 1/(as² + bs + c) is the transfer function. If h(t) = ℒ^{{−1}}{{H}}, then

**y(t) = (h ∗ f)(t) = ∫ from 0 to t of h(τ) f(t − τ) dτ.**

This is **Duhamel's principle**: the response to any input is the input smeared by the system's own response function h. Once h is known, every forcing is a single integral away, even forcing with no nice transform. For y″ + ω²y = f, h = sin(ωt)/ω and

y = (1/ω)∫_{{0}}^{{t}} sin(ωτ) f(t − τ) dτ,

the same formula variation of parameters produced in Unit 5. Nonzero initial conditions add the homogeneous solution that fits them.

## integral-eq | Integral equations
Equations with an unknown inside a convolution integral, such as y(t) = t + ∫_{{0}}^{{t}} y(τ) sin(t − τ) dτ (a Volterra equation), are solved by transforming: Y = 1/s² + Y/(s² + 1), so Y(1 − 1/(s² + 1)) = 1/s², Y·s²/(s² + 1) = 1/s², Y = (s² + 1)/s⁴ = 1/s² + 1/s⁴, and y = t + t³/6.

## meaning | What convolution means
f ∗ g at time t adds up f at every earlier time τ, weighted by g evaluated at the time elapsed since, t − τ. If g is how a system responds to a sudden kick, then f ∗ g adds up the responses to a stream of small kicks of size f(τ)dτ. That reading leads straight to the delta function in the next topic, where h(t) is literally the response to one kick.
''', ex=[
 ('Compute 1 ∗ t.', ['∫₀ᵗ (t − τ) dτ', '**t²/2**']),
 ('Compute t ∗ t.', ['∫₀ᵗ τ(t − τ) dτ = t³/2 − t³/3', '**t³/6**']),
 ('ℒ{∫₀ᵗ e^{τ}cos(t − τ) dτ}.', ['= e^{t} ∗ cos t', '**s/((s − 1)(s² + 1))**']),
 ('ℒ⁻¹{1/(s(s + 3))} by convolution.', ['1 ∗ e^{−3t} = ∫₀ᵗ e^{−3τ} dτ', '**(1 − e^{−3t})/3**']),
 ('Write the solution of y″ + 4y = f(t), y(0) = y′(0) = 0 as an integral.', ['h = (1/2)sin 2t', '**y = (1/2)∫₀ᵗ sin(2τ)f(t − τ) dτ**']),
 ('Solve y(t) = 1 + ∫₀ᵗ y(τ) dτ.', ['Y = 1/s + Y/s ⟹ Y = 1/(s − 1)', '**y = e^{t}**']),
], mistakes=[
 'Inverting F(s)G(s) as f(t)g(t).',
 'Writing f(τ)g(τ) inside the convolution integral; one factor must be evaluated at t − τ.',
 'Using limits 0 to ∞ instead of 0 to t.',
 'Assuming 1 ∗ f = f; it is the integral of f.',
], related=['solving-ivps-with-the-laplace-transform', 'dirac-delta-and-impulse-response', 'variation-of-parameters'], fc=(
 'State the convolution theorem and what it says about solving ay″ + by′ + cy = f with zero initial conditions.',
 '**ℒ{f ∗ g} = F(s)G(s)**, with (f ∗ g)(t) = ∫₀ᵗ f(τ)g(t − τ)dτ. So **y = h ∗ f**, where h = ℒ⁻¹{1/(as² + bs + c)} is the system\u2019s response function.'))

T['dirac-delta-and-impulse-response'] = dict(body=f'''
## kicks | Sudden kicks
A hammer strike, a lightning surge or an injected dose acts over a very short time but transfers a definite total amount: momentum, charge or medicine. Modeling it with a short tall pulse of fixed area, and letting the width shrink to zero (Figure 3), gives the **Dirac delta function** δ(t − a), characterized by

**δ(t − a) = 0 for t ≠ a, ∫ δ(t − a) dt = 1** over any interval containing a.

{F3}

No ordinary function does this; δ is a "generalized function" defined by what it does inside integrals. The key property is **sifting**:

**∫ f(t) δ(t − a) dt = f(a),** for continuous f and an interval containing a.

The delta function also relates to the step: u′(t − a) = δ(t − a) in the generalized sense, since the step jumps by 1 at a.

## transform | The transform
By sifting, ℒ{{δ(t − a)}} = ∫_{{0}}^{{∞}} e^{{−st}}δ(t − a) dt = **e^{{−as}}** (for a > 0), and ℒ{{δ(t)}} = 1.

## impulse | Solving with impulses
Example: a mass on a spring, at rest, struck at t = 1 with a unit impulse: y″ + 4y = δ(t − 1), y(0) = y′(0) = 0. Transform: (s² + 4)Y = e^{{−s}}, so Y = e^{{−s}}/(s² + 4) and

**y = ½ sin(2(t − 1)) u(t − 1).**

The mass sits still until t = 1, then oscillates. Notice that y is continuous at t = 1 but y′ jumps from 0 to 1: an impulse changes the velocity instantly by impulse/mass, which is exactly the physics of a blow.

Example with damping: y″ + 2y′ + 2y = 3δ(t − 2), at rest. Y = 3e^{{−2s}}/((s + 1)² + 1), y = 3e^{{−(t−2)}}sin(t − 2)u(t − 2).

## impulse-response | Impulse response
For the system ay″ + by′ + cy = f with zero initial conditions, feed in f = δ(t). Then Y = H(s)·1 = H(s), so the output is

**h(t) = ℒ^{{−1}}{{H(s)}}, the impulse response.**

This is the h of [[convolution|Convolution]]: the response to any input f is h ∗ f. Physically, any input is a continuous stream of tiny impulses f(τ)dτ, each producing a scaled, delayed copy of h, and the convolution integral adds them up. Engineers measure h by striking a system (a bell, a bridge, a room's acoustics with a clap) and then predict its response to anything.

## equivalence | Impulses and initial conditions
Striking a resting system with an impulse of size p at t = 0 has the same effect as starting it with initial velocity y′(0) = p/a. For y″ + 4y = δ(t), the solution ½ sin 2t is exactly the solution of y″ + 4y = 0 with y(0) = 0, y′(0) = 1. Impulses are a way of turning initial conditions into forcing, and vice versa.

## several | Several impulses
Linearity handles sequences: y″ + y = δ(t − π) + δ(t − 2π) from rest gives y = sin(t − π)u(t − π) + sin(t − 2π)u(t − 2π) = −sin t·u(t − π) + sin t·u(t − 2π). After t = 2π the two contributions cancel and the motion stops: the second blow arrives exactly out of phase. Timing pushes to cancel or reinforce motion is the basis of vibration control.
''', ex=[
 ('∫₀^{10} t² δ(t − 3) dt.', ['sifting', '**9**']),
 ('ℒ{δ(t − 4) + 2δ(t)}.', ['**e^{−4s} + 2**']),
 ('Solve y′ + 3y = δ(t − 1), y(0) = 0.', ['Y = e^{−s}/(s + 3)', '**y = e^{−3(t − 1)}u(t − 1)**']),
 ('Solve y″ + y = δ(t − π), y(0) = 0, y′(0) = 0.', ['Y = e^{−πs}/(s² + 1)', '**y = sin(t − π)u(t − π) = −sin t·u(t − π)**']),
 ('Impulse response of y″ + 3y′ + 2y.', ['H = 1/((s + 1)(s + 2))', '**h = e^{−t} − e^{−2t}**']),
 ('Solve y″ + 9y = δ(t), y(0) = 1, y′(0) = 0.', ['Y = (s + 1)/(s² + 9)', '**y = cos 3t + (1/3)sin 3t**']),
 ('By how much does y′ jump at t = 2 for 2y″ + y = 6δ(t − 2)?', ['impulse/mass = 6/2', '**3**']),
], mistakes=[
 'Expecting y itself to jump at an impulse in a second-order equation; y′ jumps, y is continuous.',
 'Forgetting the e^{−as} factor and the step function when the impulse is not at t = 0.',
 'Treating δ(t − a) as a large ordinary number at t = a; it only makes sense inside integrals and transforms.',
 'Dropping the coefficient of y″ when computing the velocity jump.',
], related=['convolution', 'step-functions-and-the-second-shifting-theorem', 'solving-ivps-with-the-laplace-transform'], fc=(
 'What is the impulse response of a linear system, and how does it give the response to any input?',
 'It is **h(t) = ℒ⁻¹{H(s)}**, the output when the input is δ(t) with zero initial conditions. Any input is a stream of impulses, so the response to f is the convolution **y = h ∗ f**.'))

U = dict(
 overview='Lebl Chapter 6.1 to 6.4. The Laplace transform turns a linear IVP with constant coefficients into algebra: derivatives become powers of s with the initial conditions attached. With step functions and the delta function it handles switches and blows, and convolution expresses every response in terms of the system\u2019s impulse response.',
 through='''**Transform, solve, invert.** The derivative rule makes the transformed equation algebraic, and the table read backwards (after partial fractions or completing the square) gives the solution.

**Two shifts handle two kinds of exponentials.** e^{at} in time shifts s; e^{−as} in s delays time and brings a step function.

**Every linear system is its impulse response.** H(s) depends only on the system; h(t) is the response to a single blow, and the response to any input is the convolution h ∗ f.''',
 formulas=[
  ('F(s) = ∫₀^{∞} e^{−st}f(t) dt', 'definition', 'the-laplace-transform'),
  ('ℒ{tⁿ} = n!/s^{n+1}, ℒ{e^{at}} = 1/(s − a)', 'basic transforms', 'the-laplace-transform'),
  ('ℒ{sin ωt} = ω/(s² + ω²), ℒ{cos ωt} = s/(s² + ω²)', 'trigonometric transforms', 'the-laplace-transform'),
  ('ℒ{e^{at}f(t)} = F(s − a)', 'first shifting theorem', 'the-laplace-transform'),
  ('ℒ{y′} = sY − y(0)', 'derivative rule', 'solving-ivps-with-the-laplace-transform'),
  ('ℒ{y″} = s²Y − sy(0) − y′(0)', 'second derivative rule', 'solving-ivps-with-the-laplace-transform'),
  ('ℒ{u(t − a)} = e^{−as}/s', 'unit step', 'step-functions-and-the-second-shifting-theorem'),
  ('ℒ{f(t − a)u(t − a)} = e^{−as}F(s)', 'second shifting theorem', 'step-functions-and-the-second-shifting-theorem'),
  ('(f ∗ g)(t) = ∫₀ᵗ f(τ)g(t − τ)dτ, ℒ{f ∗ g} = FG', 'convolution theorem', 'convolution'),
  ('ℒ{δ(t − a)} = e^{−as}', 'Dirac delta', 'dirac-delta-and-impulse-response'),
  ('y = h ∗ f, h = ℒ⁻¹{H}', 'impulse response', 'dirac-delta-and-impulse-response'),
 ],
 glossary=[
  ('Laplace transform', 'F(s) = ∫₀^{∞} e^{−st}f(t) dt; it turns derivatives into multiplication by s.', 'the-laplace-transform'),
  ('Inverse Laplace transform', 'The function whose transform is a given F(s), found by reading the table backwards.', 'the-laplace-transform'),
  ('Exponential order', 'Growth no faster than Me^{ct}; such functions have Laplace transforms for s > c.', 'the-laplace-transform'),
  ('Transfer function', 'H(s) = 1/(as² + bs + c), the ratio of output to input transforms with zero initial conditions.', 'solving-ivps-with-the-laplace-transform'),
  ('Poles', 'The roots of the denominator of a transfer function, equal to the characteristic roots.', 'solving-ivps-with-the-laplace-transform'),
  ('Heaviside function', 'The unit step u(t − a): 0 before a, 1 from a on.', 'step-functions-and-the-second-shifting-theorem'),
  ('Convolution', '(f ∗ g)(t) = ∫₀ᵗ f(τ)g(t − τ)dτ; its transform is the product F(s)G(s).', 'convolution'),
  ("Duhamel's principle", 'The response to any input is the convolution of the input with the impulse response.', 'convolution'),
  ('Dirac delta', 'δ(t − a): zero except at a, with unit area; ∫f(t)δ(t − a)dt = f(a).', 'dirac-delta-and-impulse-response'),
  ('Impulse response', 'The output h(t) of a system at rest struck by δ(t); h = ℒ⁻¹{H}.', 'dirac-delta-and-impulse-response'),
 ],
 deck=[
  ('Why is the characteristic polynomial hiding in every Laplace solution?', 'Transforming ay″ + by′ + cy gives **(as² + bs + c)Y** plus initial-condition terms, so Y always has the characteristic polynomial as its denominator and its roots are the poles.', 'solving-ivps-with-the-laplace-transform'),
  ('What does an impulse do to y and y′ in a second-order equation?', '**y stays continuous; y′ jumps** by the impulse divided by the coefficient of y″, exactly like a hammer blow changing velocity instantly.', 'dirac-delta-and-impulse-response'),
 ],
 bank=[
  ('the-laplace-transform', 'Transforms', [
    ('ℒ{3e^{2t} − sin 4t}.', ['**3/(s − 2) − 4/(s² + 16)**']),
    ('ℒ⁻¹{(3s − 2)/(s² + 4)}.', ['**3cos 2t − sin 2t**']),
    ('ℒ⁻¹{1/(s² + 2s + 5)}.', ['(s + 1)² + 4', '**(1/2)e^{−t}sin 2t**']),
  ]),
  ('solving-ivps-with-the-laplace-transform', 'IVPs', [
    ('Solve y″ − 4y = 0, y(0) = 1, y′(0) = 2.', ['Y = (s + 2)/(s² − 4) = 1/(s − 2)', '**y = e^{2t}**']),
    ('Solve y′ + y = e^{−t}, y(0) = 2.', ['Y = 2/(s + 1) + 1/(s + 1)²', '**y = (2 + t)e^{−t}**']),
  ]),
  ('step-functions-and-the-second-shifting-theorem', 'Steps', [
    ('ℒ{u(t − 2)e^{t}}.', ['e^{t} = e²e^{t − 2}', '**e²e^{−2s}/(s − 1)**']),
    ('Solve y′ = u(t − 1), y(0) = 0.', ['Y = e^{−s}/s²', '**y = (t − 1)u(t − 1)**']),
  ]),
  ('convolution', 'Convolution', [
    ('e^{t} ∗ 1.', ['**e^{t} − 1**']),
    ('ℒ⁻¹{1/(s²(s + 1))} via t ∗ e^{−t}.', ['∫₀ᵗ τe^{−(t − τ)} dτ', '**t − 1 + e^{−t}**']),
  ]),
  ('dirac-delta-and-impulse-response', 'Delta', [
    ('Solve y″ + 2y′ + y = δ(t − 1), at rest.', ['Y = e^{−s}/(s + 1)²', '**y = (t − 1)e^{−(t − 1)}u(t − 1)**']),
    ('∫₀^{π} cos t δ(t − π/3) dt.', ['**1/2**']),
  ]),
 ],
 guide='''Unit 8 is a single method with four refinements. Keep the [[differential-equations-laplace-transform-table|Laplace Transform Table]] open while you work.

1) **The Laplace Transform.** Definition, the table, linearity, the first shift, inverting.
2) **Solving IVPs with the Laplace Transform.** Derivative rules, partial fractions, transfer functions, systems.
3) **Step Functions and the Second Shifting Theorem.** Switches, pulses, delayed forcing.
4) **Convolution.** The convolution theorem, Duhamel\u2019s principle, integral equations.
5) **Dirac Delta and Impulse Response.** Impulses, sifting, impulse response.

**What to be able to do when you finish.** Transform and invert with the table and partial fractions; solve linear IVPs including switched and impulsive forcing; compute convolutions and impulse responses.''',
 fc=('Why is the Laplace transform especially good for switched and impulsive forcing?', 'Steps and impulses have simple transforms (**e^{−as}/s** and **e^{−as}**), and the second shifting theorem turns e^{−as} back into a delay, so a problem that would need several IVPs matched at switch times is solved **in one pass**.'),
)
