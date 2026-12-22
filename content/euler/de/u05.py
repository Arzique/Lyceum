# Unit 5: Vibrations and Nonhomogeneous Equations (Lebl 2.4, 2.5, 2.6)
import math
from de_helpers import *

# Fig 1: spring-mass-damper sketch
s = '<rect x="30" y="40" width="14" height="140" fill="#334155"/>'
pts = []
for k in range(13):
    x = 44 + k * 12; y = 80 + (0 if k in (0, 12) else (-12 if k % 2 else 12)); pts.append('%d,%d' % (x, y))
s += '<polyline class="c1" points="%s"/>' % ' '.join(pts) + tx(110, 60, 'spring k', 'sm')
s += ln(44, 150, 110, 150, 'c2') + '<rect x="110" y="138" width="40" height="24" fill="none" stroke="#fbbf24" stroke-width="2"/>' + ln(130, 150, 200, 150, 'c2') + tx(130, 185, 'damper c', 'sm')
s += '<rect class="bx" x="200" y="60" width="90" height="110" rx="6"/>' + tx(245, 120, 'm', 'ti')
s += ln(188, 80, 200, 80, 'c1')
s += arrow(290, 115, 380, 115) + tx(400, 119, 'F(t)', 'tx', 'start')
s += ln(245, 190, 245, 205, 'ax') + arrow(245, 198, 320, 198, 'arr') + tx(330, 202, 'x (from equilibrium)', 'sm', 'start')
s += tx(470, 70, 'mx″ + cx′ + kx = F(t)', 'ti') + tx(470, 95, 'inertia + friction + restoring = forcing', 'sm')
F1 = fig(s, 640, 225, 'A mass attached to a wall by a spring and a damper, pushed by an external force',
         '<b>Figure 1.</b> The mass-spring-damper. The spring pulls back with force −kx (Hooke\u2019s law), the damper resists motion with −cx′, and F(t) is any external force. The same equation describes an RLC circuit with L, R, 1/C in place of m, c, k.')
# Fig 2: damping cases
p = Plot(50, 20, 560, 230, (0, 8), (-1, 1.2), True, [0, 2, 4, 6, 8], [-1, 0, 1])
p.curve(lambda t: math.cos(2 * t), 0, 8, 300, 'gh')
p.curve(lambda t: math.exp(-0.25 * t) * (math.cos(1.984 * t) + 0.126 * math.sin(1.984 * t)), 0, 8, 300, 'c1')
p.curve(lambda t: (1 + 2 * t) * math.exp(-2 * t), 0, 8, 300, 'c2')
r1, r2 = -4 + math.sqrt(12), -4 - math.sqrt(12)
A = r2 / (r2 - r1); B = 1 - A
p.curve(lambda t: A * math.exp(r1 * t) + B * math.exp(r2 * t), 0, 8, 300, 'c3')
p.txt(p.X(7.9), p.Y(1.05), 'undamped (c = 0)', 'sm', 'end').txt(p.X(5.6), p.Y(-0.55), 'underdamped', 'sm', 'start').txt(p.X(1.3), p.Y(0.95), 'critically damped', 'sm', 'start').txt(p.X(3.3), p.Y(0.42), 'overdamped', 'sm', 'start')
F2 = fig(p.s, 640, 280, 'Four displacement curves for a spring released from x = 1 with different damping',
         '<b>Figure 2.</b> x″ + cx′ + 4x = 0 released from x = 1 at rest, with c = 0, 0.5, 4 and 8. Underdamped motion oscillates inside a decaying envelope; critical damping (c² = 4mk) returns fastest without crossing; overdamped returns slowly.')
# Fig 3: beats
p = Plot(50, 20, 560, 200, (0, 40), (-2.3, 2.3), True, [0, 10, 20, 30, 40], [-2, 0, 2])
f = lambda t: (math.cos(2.2 * t) - math.cos(2 * t)) * (-1)
p.curve(lambda t: 2 * abs(math.sin(0.1 * t)), 0, 40, 200, 'gh').curve(lambda t: -2 * abs(math.sin(0.1 * t)), 0, 40, 200, 'gh')
p.curve(lambda t: 2 * math.sin(0.1 * t) * math.sin(2.1 * t), 0, 40, 800, 'c1')
F3 = fig(p.s, 640, 245, 'A fast oscillation whose amplitude swells and fades in a slow envelope',
         '<b>Figure 3.</b> Beats: x = cos 2t − cos 2.2t = 2 sin(0.1t) sin(2.1t). Forcing close to the natural frequency produces a fast oscillation inside a slow envelope (dashed) that swells and fades with period 2π/0.1 ≈ 63.')
# Fig 4: amplitude response
p = Plot(60, 20, 550, 220, (0, 4), (0, 2.6), True, [0, 1, 2, 3, 4], [0, 1, 2])
for c, cls in [(0.4, 'c1'), (0.8, 'c2'), (1.6, 'c3')]:
    p.curve(lambda w: 1 / math.sqrt((4 - w * w) ** 2 + (c * w) ** 2), 0, 4, 300, cls)
p.line(2, 0, 2, 2.6, 'gh')
p.txt(p.X(2.05), p.Y(2.45), 'ω₀ = 2', 'sm', 'start').txt(p.X(1.75), p.Y(1.25), 'c = 0.4', 'sm', 'end').txt(p.X(2.75), p.Y(0.75), 'c = 0.8', 'sm', 'start').txt(p.X(3.1), p.Y(0.3), 'c = 1.6', 'sm', 'start')
p.txt(p.X(3.9), p.Y(0) - 18, 'forcing frequency ω', 'sm', 'end')
F4 = fig(p.s, 640, 270, 'Amplitude of the steady periodic response peaking near the natural frequency',
         '<b>Figure 4.</b> Steady-state amplitude C(ω) = F₀/√((k − mω²)² + (cω)²) for m = 1, k = 4, F₀ = 1. Light damping gives a tall peak just below ω₀ = 2: practical resonance. Heavy damping flattens it.')

T = {}
T['mechanical-vibrations'] = dict(body=f'''
## model | The mass-spring-damper
A mass m on a spring with constant k, with a damper of coefficient c and an external force F(t) (Figure 1), obeys Newton's second law with three forces: the spring's restoring force −kx (Hooke's law), the damping −cx′, and F(t). So

**m x″ + c x′ + k x = F(t),**

with x the displacement from equilibrium. This topic treats free motion, F = 0; forced motion comes later in the unit. The same equation, with L, R and 1/C for m, c and k, describes the charge in an RLC circuit: L q″ + R q′ + q/C = E(t).

{F1}

## undamped | Free undamped motion
With c = 0, x″ + ω_{{0}}²x = 0 where **ω_{{0}} = √(k/m)** is the **natural angular frequency**. The solution x = A cos ω_{{0}}t + B sin ω_{{0}}t is **simple harmonic motion** with period 2π/ω_{{0}}. It is often clearer in **amplitude-phase form**

**x = C cos(ω_{{0}}t − γ), C = √(A² + B²), tan γ = B/A,**

with γ in the quadrant of the point (A, B). C is how far the mass swings and γ shifts the start of the cycle. Example: m = 2 kg, k = 8 N/m, x(0) = 0.3 m, x′(0) = 0.4 m/s. Then ω_{{0}} = 2, A = 0.3, B = 0.2, C = √0.13 ≈ 0.361 m and γ = arctan(2/3) ≈ 0.588 rad.

## damped | Free damped motion
With c > 0 the characteristic equation mr² + cr + k = 0 has roots r = (−c ± √(c² − 4mk))/(2m), and the sign of c² − 4mk gives three regimes (Figure 2):

- **Overdamped**, c² > 4mk: two negative real roots, x = c_{{1}}e^{{r_{{1}}t}} + c_{{2}}e^{{r_{{2}}t}}. No oscillation; the mass creeps back. It can cross equilibrium at most once.
- **Critically damped**, c² = 4mk: a double root −c/(2m), x = (c_{{1}} + c_{{2}}t)e^{{−ct/(2m)}}. The fastest return without oscillating, which is what car suspensions and door closers aim for.
- **Underdamped**, c² < 4mk: complex roots −p ± iω_{{1}} with p = c/(2m) and **ω_{{1}} = √(ω_{{0}}² − p²)**, so x = Ce^{{−pt}}cos(ω_{{1}}t − γ). It oscillates with the slightly slower **quasi-frequency** ω_{{1}} inside the envelope ±Ce^{{−pt}}.

{F2}

In every damped case the motion decays to 0: friction drains the energy. The **critical damping** value c = 2√(mk) separates oscillation from no oscillation.

## energy | Energy
For the undamped system, multiply mx″ + kx = 0 by x′: d/dt(½m(x′)² + ½kx²) = 0. Kinetic plus potential energy is conserved, which is another way to see that the oscillation neither grows nor decays. With damping, the same calculation gives dE/dt = −c(x′)² ≤ 0: energy only decreases.

## pendulum | Pendulums and other oscillators
A pendulum of length L swinging through a small angle θ satisfies θ″ + (g/L)θ = 0 (after the approximation sin θ ≈ θ), so ω_{{0}} = √(g/L) and the period is 2π√(L/g), independent of the mass and the amplitude. Many systems are approximately harmonic near a stable equilibrium for the same reason: a smooth restoring force is approximately linear for small displacements. Unit 10 studies the full nonlinear pendulum.
''', ex=[
 ('m = 1, k = 9, x(0) = 1, x′(0) = 0, no damping. Find x(t) and the period.', ['ω₀ = 3', '**x = cos 3t, period 2π/3**']),
 ('Write 3cos 2t + 4sin 2t in amplitude-phase form.', ['C = 5, tan γ = 4/3 (Quadrant I)', '**5cos(2t − 0.927)**']),
 ('Classify x″ + 6x′ + 9x = 0.', ['c² = 36 = 4mk', '**critically damped**']),
 ('Classify 2x″ + 3x′ + 4x = 0 and give the quasi-frequency.', ['c² = 9 < 32, underdamped', 'p = 3/4, ω₁ = √(2 − 9/16)', '**ω₁ = √23/4 ≈ 1.199**']),
 ('For m = 2, k = 50, what damping is critical?', ['c = 2√(mk)', '**c = 20**']),
 ('Solve x″ + 2x′ + 5x = 0, x(0) = 1, x′(0) = −1.', ['r = −1 ± 2i', 'c₁ = 1, −1 + 2c₂ = −1', '**x = e^{−t}cos 2t**']),
 ('A 0.5 m pendulum: period for small swings (g = 9.8)?', ['2π√(0.5/9.8)', '**≈ 1.42 s**']),
], mistakes=[
 'Taking the phase γ = arctan(B/A) without checking the quadrant of (A, B).',
 'Using ω₀ for the frequency of underdamped motion; it oscillates at ω₁ = √(ω₀² − p²).',
 'Forgetting to divide by m: ω₀ = √(k/m), and critical damping is c² = 4mk.',
 'Saying an overdamped system never crosses equilibrium; it can cross once with a strong initial push.',
], related=['constant-coefficient-equations', 'forced-oscillations-and-resonance', 'nonlinear-models'], fc=(
 'Name the three damping regimes of mx″ + cx′ + kx = 0 and the condition for each.',
 '**Overdamped** c² > 4mk (two real roots, no oscillation), **critically damped** c² = 4mk (double root, fastest return), **underdamped** c² < 4mk (complex roots, decaying oscillation at ω₁ = √(k/m − c²/4m²)).'))

T['undetermined-coefficients'] = dict(body=f'''
## idea | The idea
To solve a nonhomogeneous equation ay″ + by′ + cy = f(x) we need one particular solution y_{{p}}; then y = y_{{p}} + y_{{c}}, where y_{{c}} (the **complementary solution**) solves the homogeneous equation. When f is a polynomial, an exponential, a sine or cosine, or a product of these, derivatives of f stay in the same family. So guess y_{{p}} of the same form with unknown coefficients, substitute, and match coefficients.

## table | The guesses
{table(['f(x) contains', 'Guess y_p'], [
 ('a polynomial of degree n', 'A_{n}x^{n} + … + A_{1}x + A_{0} (all powers!)'),
 ('e^{ax}', 'Ae^{ax}'),
 ('cos βx or sin βx (either or both)', 'A cos βx + B sin βx (both!)'),
 ('(polynomial of degree n)e^{ax}', '(A_{n}x^{n} + … + A_{0})e^{ax}'),
 ('e^{ax}cos βx or e^{ax}sin βx', 'e^{ax}(A cos βx + B sin βx)'),
 ('polynomial × e^{ax} × cos/sin', 'e^{ax}(P(x)cos βx + Q(x)sin βx), P, Q of the same degree'),
])}

Two rules prevent most errors. **Include every term the family generates**: a guess for x² must include x and 1; a guess for sin must include cos. And **superposition** handles sums: if f = f_{{1}} + f_{{2}}, find a y_{{p}} for each and add them.

## example | A basic example
Solve y″ − 3y′ − 4y = 3e^{{2x}}. Guess y_{{p}} = Ae^{{2x}}: y_{{p}}′ = 2Ae^{{2x}}, y_{{p}}″ = 4Ae^{{2x}}. Substituting: (4A − 6A − 4A)e^{{2x}} = −6Ae^{{2x}} = 3e^{{2x}}, so A = −1/2. The complementary solution comes from r² − 3r − 4 = (r − 4)(r + 1): y = −½e^{{2x}} + c_{{1}}e^{{4x}} + c_{{2}}e^{{−x}}.

Trig example: y″ + 2y′ + y = 10 sin x. Guess y_{{p}} = A cos x + B sin x. Then y_{{p}}″ = −y_{{p}}, so y_{{p}}″ + y_{{p}} = 0 and only 2y_{{p}}′ = −2A sin x + 2B cos x survives. Matching: −2A = 10 and 2B = 0, so y_{{p}} = −5 cos x.

## modification | The modification rule
If any term of the guess already solves the homogeneous equation, substitution makes it vanish and the method fails. Fix: **multiply the guess by x** (or by x² if needed) until no term of it solves the homogeneous equation. The power of x equals the multiplicity of the matching root of the characteristic equation.

Example: y″ − y = e^{{x}}. Since e^{{x}} solves y″ − y = 0 (r = 1 is a simple root), guess y_{{p}} = Axe^{{x}}. Then y_{{p}}′ = A(x + 1)e^{{x}} and y_{{p}}″ = A(x + 2)e^{{x}}, so y_{{p}}″ − y_{{p}} = 2Ae^{{x}}, giving A = ½ and y_{{p}} = ½xe^{{x}}.

Example: y″ − 4y′ + 4y = e^{{2x}}, where r = 2 is a double root, needs y_{{p}} = Ax²e^{{2x}}, and A = ½.

Example: y″ + 4y = cos 2x, where ±2i are roots, needs y_{{p}} = x(A cos 2x + B sin 2x). This is the mathematical signature of **resonance**: the response grows like x.

## order | The order of work
1) Solve the homogeneous equation first, so you know which terms are "taken".
2) Write the guess from the table, including all generated terms, and modify by x^{{s}} where needed.
3) Substitute, collect like terms, solve the linear equations for the coefficients.
4) Add y_{{c}}, and only then apply initial conditions to the whole solution.

## limits | When it does not work
Undetermined coefficients works only for constant-coefficient equations and forcing from the families above. For f = tan x, 1/x, ln x, or for variable coefficients, use variation of parameters (next topic) or the Laplace transform.
''', ex=[
 ('Find y_p for y″ + y = x².', ['guess Ax² + Bx + C', '2A + Ax² + Bx + C = x²', '**y_p = x² − 2**']),
 ('Find y_p for y″ − y′ − 2y = 4e^{−x}.', ['r = 2, −1: e^{−x} is taken, guess Axe^{−x}', '−3A = 4', '**y_p = −(4/3)xe^{−x}**']),
 ('Find y_p for y″ + 4y = 3sin 2x.', ['resonance: guess x(A cos 2x + B sin 2x)', '−4A sin 2x + 4B cos 2x = 3 sin 2x', '**y_p = −(3/4)x cos 2x**']),
 ('Solve y″ + 3y′ + 2y = 6, y(0) = 0, y′(0) = 0.', ['y_p = 3, y_c = c₁e^{−x} + c₂e^{−2x}', 'c₁ + c₂ = −3, −c₁ − 2c₂ = 0', '**y = 3 − 6e^{−x} + 3e^{−2x}**']),
 ('Form of y_p for y″ − 2y′ + y = xe^{x} (do not solve).', ['r = 1 double, guess (Ax + B)e^{x} × x²', '**y_p = x²(Ax + B)e^{x}**']),
 ('Form of y_p for y″ + y = e^{x}cos x + 2x.', ['**e^{x}(A cos x + B sin x) + Cx + D**']),
 ('Find y_p for y″ − 4y = 8x + 2e^{x}.', ['−4(Ax + B) = 8x ⟹ A = −2, B = 0', 'Ce^{x}: C − 4C = 2', '**y_p = −2x − (2/3)e^{x}**']),
 ('Find y_p for y″ + 2y′ + 5y = 10cos x.', ['A cos x + B sin x: (4A + 2B)cos x + (4B − 2A)sin x', '4A + 2B = 10, 4B − 2A = 0 ⟹ A = 2, B = 1', '**y_p = 2cos x + sin x**']),
], mistakes=[
 'Guessing A sin x for sin x forcing; the derivative produces cos x, so B cos x must be in the guess.',
 'Guessing Ax² for x² forcing; lower powers are generated and must be included.',
 'Not checking the guess against y_c, so the coefficient equations come out 0 = 3.',
 'Applying initial conditions to y_c alone instead of to y_p + y_c.',
], related=['variation-of-parameters', 'forced-oscillations-and-resonance', 'constant-coefficient-equations'], fc=(
 'When must you multiply the undetermined-coefficients guess by x, and by which power?',
 'When a term of the guess **already solves the homogeneous equation**. Multiply by **x^s**, where s is the **multiplicity** of the matching characteristic root (x for a simple root, x² for a double root).'))

T['variation-of-parameters'] = dict(body=f'''
## idea | The idea
Undetermined coefficients needs constant coefficients and nice forcing. **Variation of parameters** works for any linear equation y″ + p(x)y′ + q(x)y = f(x) once the homogeneous solutions y_{{1}}, y_{{2}} are known. The idea: the homogeneous solution c_{{1}}y_{{1}} + c_{{2}}y_{{2}} has constant parameters; let them **vary**, and look for

**y_{{p}} = u_{{1}}(x)y_{{1}} + u_{{2}}(x)y_{{2}}.**

## derivation | Deriving the formulas
Two unknown functions need two conditions. Differentiate: y_{{p}}′ = u_{{1}}y_{{1}}′ + u_{{2}}y_{{2}}′ + (u_{{1}}′y_{{1}} + u_{{2}}′y_{{2}}). Choose the first condition to make the bracket zero, **u_{{1}}′y_{{1}} + u_{{2}}′y_{{2}} = 0**, which keeps y_{{p}}″ free of second derivatives of u. Differentiate again and substitute into the equation; everything involving u_{{1}} and u_{{2}} themselves cancels because y_{{1}} and y_{{2}} are homogeneous solutions, leaving **u_{{1}}′y_{{1}}′ + u_{{2}}′y_{{2}}′ = f**. Solve this 2×2 system by Cramer's rule, with determinant the Wronskian W = y_{{1}}y_{{2}}′ − y_{{1}}′y_{{2}}:

**u_{{1}}′ = −y_{{2}}f/W, u_{{2}}′ = y_{{1}}f/W.**

Integrate each (constants can be dropped; they only add homogeneous solutions) and form y_{{p}}.

## standard | Standard form first
The f in the formula is the right side **after dividing by the coefficient of y″**. For x²y″ + … = g(x), f = g/x². This is the most common error.

## example1 | A forcing undetermined coefficients cannot do
Solve y″ + y = tan x on (−π/2, π/2). Here y_{{1}} = cos x, y_{{2}} = sin x, W = 1. Then u_{{1}}′ = −sin x tan x = −sin²x/cos x = cos x − sec x, so u_{{1}} = sin x − ln|sec x + tan x|. And u_{{2}}′ = cos x tan x = sin x, so u_{{2}} = −cos x. Therefore

y_{{p}} = cos x(sin x − ln|sec x + tan x|) − sin x cos x = −cos x ln|sec x + tan x|.

## example2 | Variable coefficients
Solve x²y″ − 2xy′ + 2y = x³ for x > 0. The homogeneous solutions (Euler-Cauchy) are y_{{1}} = x, y_{{2}} = x², with W = x·2x − 1·x² = x². In standard form f = x³/x² = x. Then u_{{1}}′ = −x²·x/x² = −x, u_{{1}} = −x²/2; u_{{2}}′ = x·x/x² = 1, u_{{2}} = x. So y_{{p}} = −x³/2 + x³ = x³/2, and y = x³/2 + c_{{1}}x + c_{{2}}x².

## integral | The integral form
Combining the two integrals gives a single formula worth recognizing:

**y_{{p}}(x) = ∫ from x_{{0}} to x of [y_{{1}}(s)y_{{2}}(x) − y_{{1}}(x)y_{{2}}(s)] / W(s) · f(s) ds.**

The bracket over W is the **Green's function** of the problem. For y″ + ω²y = f it reduces to y_{{p}} = (1/ω)∫_{{0}}^{{x}} sin(ω(x − s)) f(s) ds, the same answer the Laplace transform gives with convolution in Unit 8.

## which | Which method to use
For constant coefficients and forcing that is a polynomial, exponential, sine or cosine, undetermined coefficients is faster. For anything else (tan x, sec x, 1/x, e^{{x}}/x, ln x) or any variable-coefficient equation with known homogeneous solutions, use variation of parameters.
''', ex=[
 ('y″ + y = sec x: find y_p.', ['W = 1, u₁′ = −tan x, u₂′ = 1', 'u₁ = ln|cos x|, u₂ = x', '**y_p = cos x ln|cos x| + x sin x**']),
 ('y″ − 2y′ + y = e^{x}/x: find y_p.', ['y₁ = e^{x}, y₂ = xe^{x}, W = e^{2x}', 'u₁′ = −1, u₂′ = 1/x', '**y_p = −xe^{x} + xe^{x}ln|x|**']),
 ('y″ − y = e^{x} by variation of parameters.', ['y₁ = e^{x}, y₂ = e^{−x}, W = −2', 'u₁′ = 1/2, u₂′ = −e^{2x}/2', 'u₁ = x/2, u₂ = −e^{2x}/4', '**y_p = (x/2)e^{x} − e^{x}/4** (the −e^{x}/4 is homogeneous)']),
 ('x²y″ − 2xy′ + 2y = x² ln x, x > 0: f in standard form?', ['divide by x²', '**f = ln x**']),
 ('y″ + 4y = csc 2x: find u₂′.', ['y₁ = cos 2x, y₂ = sin 2x, W = 2', '**u₂′ = cos 2x csc 2x/2 = (cot 2x)/2**']),
 ('y″ + 9y = f(t): write y_p as an integral.', ['**y_p = (1/3)∫_{0}^{t} sin(3(t − s))f(s) ds**']),
], mistakes=[
 'Using f before dividing the equation by the coefficient of y″.',
 'Swapping the signs: u₁′ = −y₂f/W carries the minus sign, u₂′ = y₁f/W does not.',
 'Keeping integration constants in u₁, u₂ and then counting the general solution constants twice.',
 'Using variation of parameters without first having two independent homogeneous solutions.',
], related=['undetermined-coefficients', 'theory-of-second-order-linear-equations', 'convolution'], fc=(
 'State the variation of parameters formulas for y″ + py′ + qy = f.',
 'With homogeneous solutions y₁, y₂ and W = y₁y₂′ − y₁′y₂: **u₁′ = −y₂f/W, u₂′ = y₁f/W**, and **y_p = u₁y₁ + u₂y₂**. f is the right side after dividing by the coefficient of y″.'))

T['forced-oscillations-and-resonance'] = dict(body=f'''
## setup | Periodic forcing
Push a mass-spring system with a periodic force:

**m x″ + c x′ + k x = F_{{0}} cos ωt.**

Two frequencies now compete: the natural frequency ω_{{0}} = √(k/m) that the system wants, and the forcing frequency ω that the push imposes. What happens depends on damping and on how close ω is to ω_{{0}}.

## undamped | Undamped, ω ≠ ω₀: beats
With c = 0, undetermined coefficients gives x_{{p}} = F_{{0}}/(m(ω_{{0}}² − ω²)) cos ωt, and the general solution adds A cos ω_{{0}}t + B sin ω_{{0}}t. Starting from rest at equilibrium,

x = F_{{0}}/(m(ω_{{0}}² − ω²)) (cos ωt − cos ω_{{0}}t).

Using cos a − cos b = 2 sin((a + b)/2) sin((b − a)/2) shows a fast oscillation at the average frequency inside a slow envelope at half the difference: **beats** (Figure 3). You hear beats when two guitar strings are nearly in tune, and the amplitude grows as ω approaches ω_{{0}} because of the small denominator.

{F3}

## pure | Undamped, ω = ω₀: pure resonance
When the forcing matches the natural frequency, the guess must be modified, and

**x_{{p}} = F_{{0}}/(2mω_{{0}}) t sin ω_{{0}}t.**

The amplitude grows linearly without bound: **pure resonance**. Each push arrives exactly in step with the motion and adds energy. Real systems always have some damping, and real springs eventually break or stop being linear, but resonance is why soldiers break step on bridges and why engineers check natural frequencies against every periodic load.

## damped | Damped forcing: transient and steady state
With c > 0, the complementary solution decays (Unit 5 vibrations), so it is called the **transient**. What remains is the **steady periodic solution**

**x_{{sp}} = C(ω) cos(ωt − γ), C(ω) = F_{{0}}/√((k − mω²)² + (cω)²), tan γ = cω/(k − mω²),**

with γ in [0, π]. Regardless of initial conditions, the system ends up oscillating at the forcing frequency, with an amplitude and phase lag set by the parameters. Initial conditions only affect the transient.

## practical | Practical resonance
The amplitude C(ω) is largest where the denominator is smallest. Setting its derivative to zero gives

**ω = √(k/m − c²/(2m²)),** provided c² < 2mk.

This is **practical resonance**: a peak slightly below ω_{{0}}, taller and narrower for lighter damping (Figure 4). If c² ≥ 2mk the amplitude simply decreases with ω and there is no peak. Tuning a radio is practical resonance in an RLC circuit: the circuit responds strongly to the one frequency matching its peak and weakly to the rest.

{F4}

## computing | Computing the steady state
For a specific problem it is often easiest to use undetermined coefficients directly. Example: x″ + 2x′ + 5x = 10 cos t. Guess A cos t + B sin t: (5 − 1)A + 2B = 10 and (5 − 1)B − 2A = 0, so B = A/2 and 4A + A = 10, A = 2, B = 1. Steady state x_{{sp}} = 2 cos t + sin t = √5 cos(t − γ) with tan γ = 1/2. The formula agrees: C = 10/√(16 + 4) = √5.
''', ex=[
 ('x″ + 4x = 3cos t, x(0) = x′(0) = 0. Solve.', ['x_p = cos t (A(4 − 1) = 3)', '**x = cos t − cos 2t**']),
 ('x″ + 9x = 6sin 3t. Find x_p.', ['resonance: x_p = t(A cos 3t + B sin 3t)', '6B cos 3t − 6A sin 3t = 6 sin 3t', '**x_p = −t cos 3t**']),
 ('m = 1, k = 16, F₀ = 2, c = 0. Which ω causes resonance?', ['**ω = ω₀ = 4**']),
 ('Steady-state amplitude for x″ + x′ + 4x = cos 2t.', ['C = 1/√((4 − 4)² + (2)²)', '**1/2**']),
 ('Practical resonance frequency for m = 1, c = 1, k = 4.', ['√(4 − 1/2)', '**≈ 1.871**']),
 ('Does x″ + 3x′ + 2x = cos ωt have a practical resonance peak?', ['c² = 9 ≥ 2mk = 4', '**no peak; C decreases with ω**']),
 ('Steady state of x″ + 2x′ + 2x = 4cos 2t.', ['(2 − 4)A + 4B = 4, (2 − 4)B − 4A = 0', 'A = −0.4, B = 0.8', '**x_sp = −0.4cos 2t + 0.8sin 2t**']),
], mistakes=[
 'Calling the full solution the steady state; the transient must be dropped first.',
 'Expecting unbounded growth whenever ω = ω₀ even with damping; damping caps the amplitude.',
 'Locating the practical resonance at ω₀; it sits at √(k/m − c²/2m²), below ω₀.',
 'Forgetting that the steady state does not depend on initial conditions.',
], related=['mechanical-vibrations', 'undetermined-coefficients', 'applications-of-fourier-series'], fc=(
 'What is the difference between pure resonance and practical resonance?',
 '**Pure resonance**: no damping and ω = ω₀, so x_p = (F₀/2mω₀)t sin ω₀t grows without bound. **Practical resonance**: with light damping (c² < 2mk) the steady amplitude C(ω) has a finite **peak at ω = √(k/m − c²/2m²)**, just below ω₀.'))

U = dict(
 overview='Lebl Chapter 2.4 to 2.6. Second-order linear equations in action: free vibrations of a mass-spring-damper, the two standard methods for a particular solution (undetermined coefficients and variation of parameters), and what periodic forcing does to a vibrating system, from beats to resonance.',
 through='''**The mass-spring-damper is the model equation.** The sign of c² − 4mk decides overdamped, critical or underdamped motion, and the same equation describes RLC circuits.

**A forced linear equation is y_p plus the homogeneous solution.** Undetermined coefficients finds y_p quickly for polynomial, exponential and trigonometric forcing; variation of parameters works for any forcing once y₁, y₂ are known.

**Forcing near the natural frequency is dangerous.** Without damping it gives beats or unbounded resonance; with damping it gives a steady periodic response whose amplitude peaks near ω₀.''',
 formulas=[
  ('mx″ + cx′ + kx = F(t)', 'mass-spring-damper; LQ″ + RQ′ + Q/C = E for circuits', 'mechanical-vibrations'),
  ('ω₀ = √(k/m)', 'natural angular frequency', 'mechanical-vibrations'),
  ('C = √(A² + B²), tan γ = B/A', 'amplitude-phase form A cos ωt + B sin ωt = C cos(ωt − γ)', 'mechanical-vibrations'),
  ('c² − 4mk > 0, = 0, < 0', 'overdamped, critically damped, underdamped', 'mechanical-vibrations'),
  ('ω₁ = √(ω₀² − (c/2m)²)', 'quasi-frequency of underdamped motion', 'mechanical-vibrations'),
  ('multiply guess by x^{s}', 'modification rule; s = multiplicity of the root', 'undetermined-coefficients'),
  ('u₁′ = −y₂f/W, u₂′ = y₁f/W', 'variation of parameters, y_p = u₁y₁ + u₂y₂', 'variation-of-parameters'),
  ('x_p = (F₀/2mω₀)t sin ω₀t', 'pure resonance', 'forced-oscillations-and-resonance'),
  ('C(ω) = F₀/√((k − mω²)² + (cω)²)', 'steady periodic amplitude', 'forced-oscillations-and-resonance'),
  ('ω = √(k/m − c²/2m²)', 'practical resonance, needs c² < 2mk', 'forced-oscillations-and-resonance'),
 ],
 glossary=[
  ('Natural frequency', 'ω₀ = √(k/m), the angular frequency of free undamped oscillation.', 'mechanical-vibrations'),
  ('Amplitude-phase form', 'C cos(ωt − γ), the same oscillation as A cos ωt + B sin ωt written with amplitude C and phase shift γ.', 'mechanical-vibrations'),
  ('Underdamped', 'c² < 4mk: the system oscillates inside a decaying envelope.', 'mechanical-vibrations'),
  ('Critically damped', 'c² = 4mk: the fastest return to equilibrium without oscillating.', 'mechanical-vibrations'),
  ('Overdamped', 'c² > 4mk: the system returns to equilibrium without oscillating.', 'mechanical-vibrations'),
  ('Complementary solution', 'The general solution y_c of the homogeneous equation associated with a nonhomogeneous one.', 'undetermined-coefficients'),
  ('Method of undetermined coefficients', 'Finding y_p by guessing a form like the forcing with unknown coefficients.', 'undetermined-coefficients'),
  ('Variation of parameters', 'Finding y_p = u₁y₁ + u₂y₂ by letting the constants of the homogeneous solution vary.', 'variation-of-parameters'),
  ("Green's function", 'The kernel G(x, s) with y_p = ∫G(x, s)f(s) ds; for y″ + ω²y it is sin(ω(x − s))/ω.', 'variation-of-parameters'),
  ('Beats', 'A fast oscillation inside a slowly varying envelope, from forcing near (but not at) the natural frequency.', 'forced-oscillations-and-resonance'),
  ('Pure resonance', 'Unbounded growth from undamped forcing at exactly the natural frequency.', 'forced-oscillations-and-resonance'),
  ('Transient', 'The part of the solution that decays to zero, from the homogeneous solution of a damped system.', 'forced-oscillations-and-resonance'),
  ('Steady periodic solution', 'The part of a forced damped response that remains after the transient dies, oscillating at the forcing frequency.', 'forced-oscillations-and-resonance'),
  ('Practical resonance', 'The peak of the steady amplitude C(ω) at ω = √(k/m − c²/2m²) in a lightly damped system.', 'forced-oscillations-and-resonance'),
 ],
 deck=[
  ('Why does the steady periodic solution of a damped forced oscillator not depend on the initial conditions?', 'The initial conditions only fix the constants in the **complementary solution**, which **decays** when c > 0. What remains, the particular solution, is set entirely by m, c, k, F₀ and ω.', 'forced-oscillations-and-resonance'),
  ('When do you choose variation of parameters over undetermined coefficients?', 'When the forcing is **not** a polynomial, exponential, sine or cosine (tan x, sec x, 1/x, ln x), or when the equation has **variable coefficients** with known homogeneous solutions.', 'variation-of-parameters'),
 ],
 bank=[
  ('mechanical-vibrations', 'Vibrations', [
    ('m = 4, c = 4, k = 5. Classify and give x(t).', ['4r² + 4r + 5 = 0, r = −1/2 ± i', '**underdamped, x = e^{−t/2}(c₁cos t + c₂sin t)**']),
    ('m = 1, c = 5, k = 4, x(0) = 1, x′(0) = 0.', ['r = −1, −4', 'c₁ + c₂ = 1, −c₁ − 4c₂ = 0', '**x = (4/3)e^{−t} − (1/3)e^{−4t}**']),
  ]),
  ('undetermined-coefficients', 'Undetermined coefficients', [
    ('Solve y″ − y = x, y(0) = 0, y′(0) = 0.', ['y_p = −x', 'c₁ + c₂ = 0, c₁ − c₂ = 1', '**y = −x + (e^{x} − e^{−x})/2 = sinh x − x**']),
    ('Find y_p for y″ + y′ = 2x.', ['r = 0 is a root, guess x(Ax + B)', '2A + 2Ax + B = 2x', '**y_p = x² − 2x**']),
    ('Find y_p for y″ − 3y′ + 2y = e^{3x}.', ['A(9 − 9 + 2) = 1', '**y_p = e^{3x}/2**']),
  ]),
  ('variation-of-parameters', 'Variation of parameters', [
    ('y″ + y = csc x: find y_p.', ['u₁′ = −1, u₂′ = cot x', '**y_p = −x cos x + sin x ln|sin x|**']),
    ('Set up u₁′ and u₂′ for y″ − y = 1/(1 + e^{x}).', ['y₁ = e^{x}, y₂ = e^{−x}, W = −2', '**u₁′ = e^{−x}/(2(1 + e^{x})), u₂′ = −e^{x}/(2(1 + e^{x}))**']),
  ]),
  ('forced-oscillations-and-resonance', 'Forcing and resonance', [
    ('Steady state of x″ + 4x′ + 5x = 10cos t.', ['4A + 4B = 10, 4B − 4A = 0', '**x_sp = (5/4)(cos t + sin t)**']),
    ('x″ + 25x = 10cos 5t, at rest at 0. Solve.', ['x_p = t sin 5t', '**x = t sin 5t**']),
  ]),
 ],
 guide='''Unit 5 is where the theory of Unit 4 meets engineering. Read in order; the last topic uses all the others.

1) **Mechanical Vibrations.** The model, natural frequency, amplitude-phase form, the three damping regimes, energy.
2) **Undetermined Coefficients.** The table of guesses, superposition of forcings, the modification rule.
3) **Variation of Parameters.** The general formula, standard form, the Green\u2019s function.
4) **Forced Oscillations and Resonance.** Beats, pure resonance, transient and steady state, practical resonance.

**What to be able to do when you finish.** Classify and solve free vibration problems; find particular solutions by either method; compute steady periodic solutions and resonance frequencies. Units 4 and 5 together are the second test.''',
 fc=('What decides whether a forced spring shows beats, pure resonance or a bounded steady state?', '**Damping and the forcing frequency.** No damping and ω near ω₀: **beats**. No damping and ω = ω₀: **pure resonance** (unbounded). Any damping: the transient dies and a **bounded steady periodic solution** remains, largest near ω₀.'),
)
