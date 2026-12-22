# Unit 12 (optional): Partial Differential Equations (Lebl 4.6 to 4.9)
import math
from de_helpers import *

# Fig 1: heat equation profiles
p = Plot(50, 20, 560, 220, (0, 1), (0, 1.15), True, [0, 0.25, 0.5, 0.75, 1], [0, 0.5, 1])
def u(x, t):
    # initial triangle 2x / 2(1-x): b_n = 8 sin(n pi/2)/(n pi)^2
    return sum(8 * math.sin(n * math.pi / 2) / (n * math.pi) ** 2 * math.sin(n * math.pi * x) * math.exp(-(n * math.pi) ** 2 * t) for n in range(1, 60))
for t, cls in [(0, 'gh'), (0.005, 'c3'), (0.03, 'c2'), (0.1, 'c1')]:
    p.curve(lambda x: u(x, t), 0, 1, 200, cls)
p.txt(p.X(0.52), p.Y(1.05), 't = 0', 'sm', 'start').txt(p.X(0.55), p.Y(0.78), 't = 0.005', 'sm', 'start').txt(p.X(0.6), p.Y(0.52), 't = 0.03', 'sm', 'start').txt(p.X(0.62), p.Y(0.24), 't = 0.1', 'sm', 'start')
F1 = fig(p.s, 640, 270, 'Temperature profiles in a rod smoothing out and decaying over time',
         '<b>Figure 1.</b> Heat flow in a rod with ends held at 0 (k = 1, L = 1), starting from a tent-shaped temperature. The corner smooths out instantly because high modes decay like e<sup>−n²π²t</sup>; soon only the first mode sin πx is left, shrinking.')
# Fig 2: d'Alembert traveling pulses
s = ''
for i, t in enumerate([0, 0.5, 1.0]):
    oy = 15 + i * 70
    p = Plot(50, oy, 560, 55, (-3, 3), (0, 1.1), False)
    p.s += ln(p.X(-3), p.Y(0), p.X(3), p.Y(0), 'ax')
    f = lambda x: max(0, 1 - abs(x) / 0.6)
    p.curve(lambda x: 0.5 * (f(x - 2 * t) + f(x + 2 * t)), -3, 3, 400, 'c1')
    s += p.s + tx(615, oy + 35, 't = %g' % t, 'sm', 'end')
F2 = fig(s, 640, 225, 'A pulse splitting into two half-height pulses moving left and right',
         '<b>Figure 2.</b> D\u2019Alembert\u2019s solution for a plucked infinite string released from rest (wave speed 2): the initial pulse splits into two half-size copies traveling in opposite directions without changing shape.')

T = {}
T['the-heat-equation'] = dict(body=f'''
## equation | The heat equation
Let u(x, t) be the temperature at position x along a thin insulated rod of length L at time t. Heat flows from hot to cold at a rate proportional to the temperature gradient, and conservation of energy then gives the **heat equation**

**u_{{t}} = k u_{{xx}},**

with k > 0 the thermal diffusivity. The same equation describes diffusion of a chemical. Where the temperature graph is concave up (u_{{xx}} > 0), the point is colder than its neighbors and warms; where concave down it cools. A full problem adds **boundary conditions** (what happens at x = 0 and x = L for all t) and an **initial condition** u(x, 0) = f(x).

## separation | Separation of variables
Look for solutions that are a product u = X(x)T(t). Substituting, XT′ = kX″T, and dividing by kXT,

**T′/(kT) = X″/X = −λ.**

The left side depends only on t and the middle only on x, so both equal a constant, called −λ. The PDE splits into two ODEs:

X″ + λX = 0, T′ = −λkT.

## fixed | Ends held at zero
With u(0, t) = u(L, t) = 0, the X problem is the eigenvalue problem of Unit 11: λ_{{n}} = (nπ/L)², X_{{n}} = sin(nπx/L). Then T_{{n}} = e^{{−n²π²kt/L²}}. Each product is a solution and so is any sum (the equation and conditions are linear and homogeneous):

**u(x, t) = Σ b_{{n}} sin(nπx/L) e^{{−n²π²kt/L²}}.**

The initial condition u(x, 0) = f(x) = Σb_{{n}}sin(nπx/L) says the b_{{n}} are the **sine series coefficients** of f:

**b_{{n}} = (2/L)∫_{{0}}^{{L}} f(x) sin(nπx/L) dx.**

## behavior | What the solution says
Each mode decays exponentially, the nth at a rate proportional to n². High modes (sharp features) die almost instantly, so the solution becomes smooth for every t > 0 even if f has corners or jumps (Figure 1). For large t only the first term survives: u ≈ b_{{1}} sin(πx/L)e^{{−π²kt/L²}}, a single arch shrinking to 0. The time scale for heat to cross the rod is about L²/(π²k): doubling the length makes cooling four times slower.

{F1}

## insulated | Insulated ends
If the ends are insulated, no heat crosses them: u_{{x}}(0, t) = u_{{x}}(L, t) = 0. Now the eigenfunctions are cos(nπx/L), n ≥ 0, and

u = a_{{0}}/2 + Σ a_{{n}} cos(nπx/L) e^{{−n²π²kt/L²}}, with a_{{n}} from the **cosine series** of f.

As t → ∞, u → a_{{0}}/2, the average initial temperature: the heat has nowhere to go, so it just spreads evenly.

## nonzero | Ends at nonzero temperatures
If u(0, t) = A and u(L, t) = B, first find the **steady state** v(x), the time-independent solution: v″ = 0, so v = A + (B − A)x/L. Then w = u − v satisfies the heat equation with zero boundary values and initial condition f − v, which the method above solves. The temperature relaxes to the straight line between the end temperatures.
''', ex=[
 ('Solve u_t = u_xx, u(0, t) = u(π, t) = 0, u(x, 0) = 3sin 2x.', ['one mode, n = 2', '**u = 3sin 2x e^{−4t}**']),
 ('Solve u_t = 2u_xx on [0, 1], fixed zero ends, u(x, 0) = sin πx + 5sin 3πx.', ['rates 2n²π²', '**u = sin πx e^{−2π²t} + 5sin 3πx e^{−18π²t}**']),
 ('u_t = u_xx on [0, π], zero ends, u(x, 0) = 1. Coefficients?', ['sine series of 1: bₙ = 4/(nπ) odd', '**u = Σ_{odd n} (4/(nπ))sin nx e^{−n²t}**']),
 ('Insulated rod on [0, π] with u(x, 0) = x. Limit as t → ∞?', ['average of x on [0, π]', '**π/2**']),
 ('Steady state for u(0, t) = 10, u(5, t) = 30.', ['**v = 10 + 4x**']),
 ('Which mode decays slowest and at what rate (k = 1, L = 2, fixed ends)?', ['n = 1, rate π²k/L²', '**π²/4 ≈ 2.47**']),
], mistakes=[
 'Using a cosine series for fixed-temperature (zero) ends or a sine series for insulated ends.',
 'Putting n² in the wrong place: the decay rate is n²π²k/L².',
 'Applying the sine-series method directly when the end temperatures are not zero; subtract the steady state first.',
 'Choosing the separation constant with the wrong sign, which gives growing solutions.',
], related=['boundary-value-problems', 'sine-and-cosine-series', 'the-wave-equation'], fc=(
 'Solve u_t = ku_xx on [0, L] with zero ends and u(x, 0) = f(x).',
 '**u = Σ bₙ sin(nπx/L) e^{−n²π²kt/L²}** with **bₙ = (2/L)∫₀ᴸ f sin(nπx/L) dx**, the sine series coefficients of f. Each mode decays, high modes fastest.'))

T['the-wave-equation'] = dict(body=f'''
## equation | The vibrating string
A taut string of length L fixed at both ends, with small transverse displacement y(x, t), satisfies the **wave equation**

**y_{{tt}} = a² y_{{xx}},** a = √(T/ρ),

where T is the tension and ρ the mass per unit length. The acceleration of a piece of string is proportional to the curvature of the string there. The same equation governs sound in a pipe, vibrations of a rod and, in three dimensions, light. Two initial conditions are needed (it is second order in t): the shape y(x, 0) = f(x) and the velocity y_{{t}}(x, 0) = g(x).

## separation | Separation of variables
With y = X(x)T(t): XT″ = a²X″T, so T″/(a²T) = X″/X = −λ. The fixed ends give the familiar eigenvalue problem, X_{{n}} = sin(nπx/L), λ_{{n}} = (nπ/L)², and now the time equation is **T″ + (nπa/L)²T = 0**, an oscillator:

T_{{n}} = A_{{n}}cos(nπat/L) + B_{{n}}sin(nπat/L).

So

**y(x, t) = Σ sin(nπx/L) [A_{{n}}cos(nπat/L) + B_{{n}}sin(nπat/L)].**

## coefficients | Fitting the initial conditions
At t = 0: y(x, 0) = ΣA_{{n}}sin(nπx/L) = f(x), so the A_{{n}} are the sine coefficients of f. Differentiating in t: y_{{t}}(x, 0) = Σ(nπa/L)B_{{n}}sin(nπx/L) = g(x), so (nπa/L)B_{{n}} are the sine coefficients of g. A plucked string (released from rest) has all B_{{n}} = 0; a struck string (starting flat with a velocity) has all A_{{n}} = 0.

## modes | Normal modes and music
Each term is a **normal mode** of the string, a standing wave with n − 1 fixed points (nodes) between the ends, vibrating at frequency

**ω_{{n}} = nπa/L, or f_{{n}} = n a/(2L) cycles per second.**

The frequencies are whole-number multiples of the fundamental f_{{1}} = a/(2L) = √(T/ρ)/(2L): the harmonic series that makes a string sound musical. Shorten the string (a fret), tighten it or use a lighter string, and the pitch rises. How the string is plucked decides the mix of harmonics, which is the difference in tone between plucking near the bridge and near the middle: plucking at the middle gives A_{{n}} = 0 for every even n, so the even harmonics are absent.

## energy | No decay
Unlike the heat equation, nothing in the wave equation dissipates energy: each mode oscillates forever with constant amplitude. Real strings lose energy to air and the instrument body, which adds a damping term y_{{t}} and makes each mode decay like a damped oscillator.

## example | Example
A string with a = 2 and L = π is released from rest in the shape f(x) = sin x + 0.5 sin 3x. Then A_{{1}} = 1, A_{{3}} = 0.5, all others 0, and B_{{n}} = 0:

y = sin x cos 2t + 0.5 sin 3x cos 6t.

The fundamental vibrates at angular frequency 2 and the third harmonic at 6.
''', ex=[
 ('Fundamental frequency (Hz) of a 0.65 m string with wave speed 286 m/s.', ['f₁ = a/(2L)', '**220 Hz**']),
 ('Solve y_tt = 4y_xx on [0, π], fixed ends, y(x, 0) = 3sin 2x, y_t(x, 0) = 0.', ['n = 2, ω = 2·2 = 4', '**y = 3sin 2x cos 4t**']),
 ('Same equation, y(x, 0) = 0, y_t(x, 0) = sin x.', ['(1·2)B₁ = 1', '**y = (1/2)sin x sin 2t**']),
 ('How many interior nodes does the 4th mode have?', ['**3**']),
 ('If the tension quadruples, what happens to the pitch?', ['a ∝ √T doubles', '**pitch doubles (up an octave)**']),
 ('Mode frequencies ωₙ for y_tt = 9y_xx on [0, 2].', ['ωₙ = nπa/L = 3nπ/2', '**3π/2, 3π, 9π/2, …**']),
], mistakes=[
 'Forgetting the factor nπa/L when matching the initial velocity.',
 'Writing decaying exponentials in time, as for the heat equation; wave modes oscillate.',
 'Using f₁ = a/L instead of a/(2L).',
 'Using only cosines in time when the initial velocity is not zero.',
], related=['the-heat-equation', 'dalembert-solution-of-the-wave-equation', 'second-order-systems-and-normal-modes'], fc=(
 'What are the normal-mode frequencies of a string of length L with wave speed a, fixed at both ends?',
 '**ωₙ = nπa/L** (fₙ = na/(2L) Hz), whole-number multiples of the fundamental. Mode n is the standing wave **sin(nπx/L)** with n − 1 interior nodes.'))

T['dalembert-solution-of-the-wave-equation'] = dict(body=f'''
## traveling | Traveling waves
Any twice-differentiable function F gives solutions F(x − at) and F(x + at) of y_{{tt}} = a²y_{{xx}}: by the chain rule both sides equal a²F″. F(x − at) is the graph of F sliding **right** at speed a without changing shape; F(x + at) slides **left**. The general solution on the whole line is

**y = F(x − at) + G(x + at).**

## formula | D'Alembert's formula
For the infinite string with y(x, 0) = f(x) and y_{{t}}(x, 0) = g(x), fitting F and G gives

**y(x, t) = [f(x − at) + f(x + at)]/2 + (1/(2a))∫ from x − at to x + at of g(s) ds.**

A string released from rest (g = 0) splits its initial shape into **two half-size copies moving apart** (Figure 2). A struck string spreads the velocity over an interval that widens at speed a.

{F2}

## domain | Domain of dependence
The value y(x, t) depends only on the initial data in the interval [x − at, x + at]. Disturbances travel at finite speed a: a point does not feel a pluck until the wave has had time to reach it. This is completely different from the heat equation, where a change anywhere is felt everywhere instantly (though very weakly).

## finite | Finite strings: the odd periodic extension
For a string on [0, L] with fixed ends, extend f and g to the whole line as **odd** functions of period 2L, then apply d'Alembert's formula. The odd extension makes y(0, t) = 0 automatically, and periodicity handles the other end. Physically, a pulse reaching a fixed end reflects **upside down** and travels back. The result is the same as the Fourier series solution of the previous topic, written as traveling waves instead of standing waves; the identity sin A cos B = ½[sin(A − B) + sin(A + B)] converts one into the other: sin(nπx/L)cos(nπat/L) = ½[sin(nπ(x − at)/L) + sin(nπ(x + at)/L)].

## example | Example
For a = 2 on the whole line with f(x) = e^{{−x²}} and g = 0, y = ½[e^{{−(x − 2t)²}} + e^{{−(x + 2t)²}}]. At x = 0 the displacement falls from 1 at t = 0 to nearly 0 by t = 2 as the two humps move away.

For f = 0 and g = 1 on [−1, 1] (0 elsewhere): at x = 0, y(0, t) = (1/4)·(length of [−2t, 2t] ∩ [−1, 1]) = t for t ≤ 1/2 and 1/2 after.
''', ex=[
 ('Check that sin(x − 3t) solves y_tt = 9y_xx.', ['y_tt = −9sin(x − 3t), y_xx = −sin(x − 3t)', '**yes**']),
 ('d\u2019Alembert: a = 1, f = cos x, g = 0.', ['½[cos(x − t) + cos(x + t)]', '**y = cos x cos t**']),
 ('a = 1, f = 0, g = cos x.', ['(1/2)∫_{x−t}^{x+t} cos s ds', '**y = cos x sin t**']),
 ('a = 3, f = 0, g = 2x: find y.', ['(1/6)[s²]_{x−3t}^{x+3t} = (1/6)(12xt)', '**y = 2xt**']),
 ('Domain of dependence of y(5, 2) for a = 4.', ['[5 − 8, 5 + 8]', '**[−3, 13]**']),
 ('A pulse reaches a fixed end. What returns?', ['odd reflection', '**the same pulse, upside down, moving back**']),
], mistakes=[
 'Writing f(x − at) + f(x + at) without the factor 1/2.',
 'Forgetting the 1/(2a) in front of the velocity integral.',
 'Extending f evenly for a fixed-end string; the extension must be odd.',
 'Thinking the wave speed a depends on the pulse shape; every shape travels at a.',
], related=['the-wave-equation', 'sine-and-cosine-series'], fc=(
 'State d\u2019Alembert\u2019s formula for the infinite string.',
 '**y = [f(x − at) + f(x + at)]/2 + (1/2a)∫_{x−at}^{x+at} g(s) ds**: the initial shape splits into two half copies moving left and right at speed a, plus the spread-out effect of the initial velocity.'))

T['steady-state-temperature-and-the-laplace-equation'] = dict(body=f'''
## laplace | Laplace's equation
When temperatures in a plate stop changing, u_{{t}} = 0 and the two-dimensional heat equation u_{{t}} = k(u_{{xx}} + u_{{yy}}) becomes **Laplace's equation**

**Δu = u_{{xx}} + u_{{yy}} = 0.**

Its solutions are **harmonic functions**. The same equation describes electrostatic potential in a charge-free region, the velocity potential of an ideal fluid and the shape of a soap film with small slope. Harmonic functions satisfy the **mean value property**: u at the center of any disk equals its average around the circle. Consequently a harmonic function has no maximum or minimum inside its region (the **maximum principle**): the hottest and coldest points of a steady plate are on its edge.

## dirichlet | The Dirichlet problem on a rectangle
Find u with Δu = 0 on 0 < x < a, 0 < y < b, given the values of u on the boundary. Do it one edge at a time: if three edges are held at 0 and the top edge has u(x, b) = f(x), separate u = X(x)Y(y):

X″/X = −Y″/Y = −λ.

The zero conditions at x = 0 and x = a give X_{{n}} = sin(nπx/a), λ_{{n}} = (nπ/a)². Then Y″ = λY, and the condition Y(0) = 0 picks **Y_{{n}} = sinh(nπy/a)**. So

**u = Σ c_{{n}} sin(nπx/a) sinh(nπy/a),**

and at y = b: Σ c_{{n}}sinh(nπb/a) sin(nπx/a) = f(x). Therefore c_{{n}}sinh(nπb/a) = b_{{n}}, the sine coefficients of f:

**c_{{n}} = b_{{n}}/sinh(nπb/a), b_{{n}} = (2/a)∫_{{0}}^{{a}} f(x) sin(nπx/a) dx.**

If several edges have nonzero data, solve one problem per edge (others at zero) and add the solutions: superposition again.

## example | Example
A square plate 0 ≤ x, y ≤ π has three edges at 0° and the top at u(x, π) = sin x. Only n = 1 appears: u = sin x sinh y / sinh π. At the center, u(π/2, π/2) = sinh(π/2)/sinh π ≈ 2.301/11.549 ≈ 0.199. The heat from the hot edge fades quickly with distance, like sinh(y)/sinh(π).

## disk | The disk
In polar coordinates on a disk of radius R, separation gives solutions rⁿcos nθ and rⁿsin nθ, and the solution with boundary values u(R, θ) = f(θ) is

u(r, θ) = a_{{0}}/2 + Σ (r/R)ⁿ (a_{{n}}cos nθ + b_{{n}}sin nθ),

where a_{{n}}, b_{{n}} are the Fourier coefficients of f. At the center (r = 0) only a_{{0}}/2 remains: the average of the boundary values, the mean value property in action. Summing the series in closed form gives the **Poisson integral formula**.

## numerics | A numerical view
The mean value property suggests a simple numerical method: on a grid, repeatedly replace each interior value by the average of its four neighbors. The values converge to the solution of the Dirichlet problem (this is the Jacobi relaxation method), the same idea finite-difference software uses.
''', ex=[
 ('Is u = x² − y² harmonic?', ['u_xx + u_yy = 2 − 2', '**yes**']),
 ('Is u = x² + y² harmonic?', ['2 + 2 ≠ 0', '**no**']),
 ('Square [0, π]², u = 0 on three sides, u(x, π) = 2sin 3x. Solve.', ['n = 3: c₃ = 2/sinh 3π', '**u = 2sin 3x sinh 3y/sinh 3π**']),
 ('Center value of a disk whose boundary is held at f(θ) = 5 + cos θ.', ['average of f', '**5**']),
 ('Solve Δu = 0 on the unit disk with u(1, θ) = sin 2θ.', ['**u = r²sin 2θ**']),
 ('Where is the maximum of a steady temperature in a plate?', ['maximum principle', '**on the boundary**']),
], mistakes=[
 'Using sin or cos in y as well as x; one direction gets sinh (or cosh) so the solution can match a nonzero edge.',
 'Forgetting to divide by sinh(nπb/a) when matching the top edge.',
 'Trying to match two nonzero edges with one series instead of superposing two problems.',
 'Expecting interior hot spots in a steady problem with no sources.',
], related=['the-heat-equation', 'sine-and-cosine-series', 'boundary-value-problems'], fc=(
 'Solve Δu = 0 on [0, a] × [0, b] with u = 0 on three sides and u(x, b) = f(x).',
 '**u = Σ cₙ sin(nπx/a) sinh(nπy/a)**, with **cₙ = bₙ/sinh(nπb/a)** and bₙ the sine coefficients of f on [0, a].'))

U = dict(
 overview='Lebl Chapter 4.6 to 4.9 (optional unit). The three classic linear PDEs: the heat equation (diffusion), the wave equation (vibration) and Laplace\u2019s equation (steady states). Separation of variables splits each into ODEs, the boundary conditions produce the eigenfunctions of Unit 11, and Fourier series fit the initial or boundary data.',
 through='''**Separate, solve the eigenvalue problem, superpose, fit.** Every problem in the unit follows these four steps; only the time (or y) equation changes.

**The time equation decides the physics.** Heat modes decay like e^{−n²t}; wave modes oscillate forever at nπa/L; Laplace solutions grow or decay like sinh across the region.

**Boundary conditions choose the series.** Fixed values call for sine series, insulated ends for cosine series; nonzero boundary data is handled by a steady state or by superposing one edge at a time.''',
 formulas=[
  ('u_t = ku_xx', 'heat equation', 'the-heat-equation'),
  ('u = Σbₙ sin(nπx/L)e^{−n²π²kt/L²}', 'heat with zero ends', 'the-heat-equation'),
  ('y_tt = a²y_xx, a = √(T/ρ)', 'wave equation', 'the-wave-equation'),
  ('y = Σsin(nπx/L)[Aₙcos(nπat/L) + Bₙsin(nπat/L)]', 'string with fixed ends', 'the-wave-equation'),
  ('fₙ = na/(2L)', 'string harmonics (Hz)', 'the-wave-equation'),
  ('y = [f(x−at) + f(x+at)]/2 + (1/2a)∫_{x−at}^{x+at}g', "d'Alembert's formula", 'dalembert-solution-of-the-wave-equation'),
  ('u_xx + u_yy = 0', "Laplace's equation", 'steady-state-temperature-and-the-laplace-equation'),
  ('u = Σcₙ sin(nπx/a)sinh(nπy/a)', 'rectangle, nonzero top edge', 'steady-state-temperature-and-the-laplace-equation'),
 ],
 glossary=[
  ('Heat equation', 'u_t = ku_xx, the equation of diffusion.', 'the-heat-equation'),
  ('Separation of variables', 'Looking for PDE solutions of product form X(x)T(t), which splits the PDE into ODEs.', 'the-heat-equation'),
  ('Steady state', 'A time-independent solution that the system approaches.', 'the-heat-equation'),
  ('Wave equation', 'y_tt = a²y_xx, the equation of vibrating strings and sound.', 'the-wave-equation'),
  ('Standing wave', 'A normal mode sin(nπx/L)cos(ωₙt) whose shape does not travel.', 'the-wave-equation'),
  ('Node', 'A point of a standing wave that never moves.', 'the-wave-equation'),
  ("D'Alembert's formula", 'The traveling-wave solution of the wave equation on the whole line.', 'dalembert-solution-of-the-wave-equation'),
  ('Domain of dependence', 'The interval [x − at, x + at] of initial data that determines y(x, t).', 'dalembert-solution-of-the-wave-equation'),
  ("Laplace's equation", 'u_xx + u_yy = 0; its solutions are harmonic functions.', 'steady-state-temperature-and-the-laplace-equation'),
  ('Harmonic function', 'A solution of Laplace\u2019s equation; it equals its average over every circle.', 'steady-state-temperature-and-the-laplace-equation'),
  ('Maximum principle', 'A harmonic function attains its maximum and minimum on the boundary of its region.', 'steady-state-temperature-and-the-laplace-equation'),
  ('Dirichlet problem', 'Solving Laplace\u2019s equation with the values of u given on the boundary.', 'steady-state-temperature-and-the-laplace-equation'),
 ],
 deck=[
  ('Why does the heat equation smooth out corners instantly while the wave equation keeps them?', 'Heat modes decay like **e^{−n²π²kt/L²}**, so the high modes that make sharp features vanish at once. Wave modes **oscillate without decay**, so every mode, and the corner it builds, persists.', 'the-heat-equation'),
 ],
 bank=[
  ('the-heat-equation', 'Heat', [
    ('u_t = 4u_xx on [0, 1], zero ends, u(x, 0) = 2sin πx − sin 4πx.', ['**u = 2sin πx e^{−4π²t} − sin 4πx e^{−64π²t}**']),
  ]),
  ('the-wave-equation', 'Waves', [
    ('y_tt = y_xx on [0, π], y(x, 0) = sin x, y_t(x, 0) = sin 2x.', ['A₁ = 1; 2B₂ = 1', '**y = sin x cos t + (1/2)sin 2x sin 2t**']),
  ]),
  ('dalembert-solution-of-the-wave-equation', "d'Alembert", [
    ('a = 2, f = x², g = 0. Find y.', ['½[(x − 2t)² + (x + 2t)²]', '**y = x² + 4t²**']),
  ]),
  ('steady-state-temperature-and-the-laplace-equation', 'Laplace', [
    ('Unit disk, u(1, θ) = 3 + 2cos θ. Solve.', ['**u = 3 + 2r cos θ = 3 + 2x**']),
  ]),
 ],
 guide='''Unit 12 is optional and builds directly on Unit 11. Each topic uses the same four steps: separate, eigenvalue problem, superpose, fit the data.

1) **The Heat Equation.** Fixed and insulated ends, steady states, decay of modes.
2) **The Wave Equation.** Normal modes of a string, harmonics, plucked and struck strings.
3) **D\u2019Alembert Solution of the Wave Equation.** Traveling waves, domain of dependence, reflections.
4) **Steady State Temperature and the Laplace Equation.** Harmonic functions, the rectangle and the disk.

**What to be able to do when you finish.** Solve the heat and wave equations on an interval with standard boundary conditions; use d\u2019Alembert\u2019s formula; solve Laplace\u2019s equation on a rectangle and a disk.''',
 fc=('What are the four steps of separation of variables for a linear PDE?', '**Separate** u = X(x)T(t) into two ODEs; **solve the eigenvalue problem** the boundary conditions give for X; **superpose** all the product solutions; **fit** the initial (or boundary) data with a Fourier series.'),
)
