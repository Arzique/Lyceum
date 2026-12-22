# Unit 11 (optional): Fourier Series and Boundary Value Problems (Lebl 4.1 to 4.5, 5.1)
import math
from de_helpers import *

def sq(x):
    x = (x + math.pi) % (2 * math.pi) - math.pi
    return 1 if x > 0 else -1
p = Plot(50, 20, 560, 220, (-math.pi * 1.5, math.pi * 1.5), (-1.5, 1.5), True, [], [-1, 0, 1])
for k, lab in [(-math.pi, '−π'), (0, '0'), (math.pi, 'π')]:
    p.s += '<text class="sm" x="%.1f" y="%d" text-anchor="middle">%s</text>' % (p.X(k), 20 + 220 + 13, lab)
p.curve(sq, -math.pi * 1.5, math.pi * 1.5, 1200, 'gh')
for N, cls in [(1, 'c3'), (3, 'c2'), (15, 'c1')]:
    p.curve(lambda x: 4 / math.pi * sum(math.sin((2 * k + 1) * x) / (2 * k + 1) for k in range(N)), -math.pi * 1.5, math.pi * 1.5, 900, cls)
p.txt(p.X(0.25), p.Y(1.38), 'overshoot ≈ 9% (Gibbs)', 'sm', 'start')
F1 = fig(p.s, 640, 260, 'Partial Fourier sums approaching a square wave, with overshoot at the jumps',
         '<b>Figure 1.</b> The square wave (dashed) and partial sums of its Fourier series (4/π)Σ sin((2k+1)x)/(2k+1) with 1, 3 and 15 terms. The sums converge to the wave everywhere except at the jumps, where they converge to the midpoint 0 and overshoot by about 9% nearby (the Gibbs phenomenon).')
s = ''
for i, n in enumerate([1, 2, 3]):
    ox = 30 + i * 215
    p = Plot(ox, 25, 190, 120, (0, math.pi), (-1.2, 1.2), True, [], [-1, 0, 1])
    p.curve(lambda x: math.sin(n * x), 0, math.pi, 200, 'c1')
    s += p.s + tx(ox + 95, 170, 'sin %dx, λ = %d' % (n, n * n) if n > 1 else 'sin x, λ = 1', 'ti') + tx(ox + 10, 160, '0', 'sm', 'start') + tx(ox + 180, 160, 'π', 'sm', 'end')
F2 = fig(s, 670, 185, 'The first three eigenfunctions sine x, sine 2x, sine 3x on zero to pi',
         '<b>Figure 2.</b> Eigenfunctions of y″ + λy = 0, y(0) = y(π) = 0. Only λ = n² works, with eigenfunction sin nx: exactly the shapes that fit between two fixed ends, like the modes of a guitar string.')

T = {}
T['boundary-value-problems'] = dict(body=f'''
## bvp | Boundary value problems
An initial value problem fixes y and y′ at one point. A **boundary value problem (BVP)** fixes conditions at two different points, such as y(0) = 0 and y(L) = 0: a string pinned at both ends, a beam supported at both ends, a rod with its ends held at fixed temperatures. BVPs behave very differently from IVPs: they can have exactly one solution, no solution, or infinitely many.

Example: y″ + y = 0 has general solution A cos x + B sin x. With y(0) = 0, A = 0. Then
- y(π/2) = 1 gives B = 1: one solution.
- y(π) = 1 gives 0 = 1: **no** solution.
- y(π) = 0 gives 0 = 0: **every** B works, infinitely many.

## eigen | Eigenvalue problems
The most important BVPs contain a parameter λ:

**y″ + λy = 0, y(0) = 0, y(L) = 0.**

y = 0 is always a solution. The values of λ for which a **nonzero** solution exists are **eigenvalues**, and those solutions are **eigenfunctions**, by analogy with Av = λv. Work through the three cases:

- λ < 0, say λ = −k²: y = A cosh kx + B sinh kx; y(0) = 0 gives A = 0; y(L) = B sinh kL = 0 forces B = 0. No eigenvalues.
- λ = 0: y = A + Bx; both conditions give A = B = 0. Not an eigenvalue.
- λ > 0, λ = k²: y = A cos kx + B sin kx; A = 0, and B sin kL = 0 with B ≠ 0 needs kL = nπ.

So the eigenvalues are **λ_{{n}} = (nπ/L)²**, n = 1, 2, 3, …, with eigenfunctions **sin(nπx/L)** (Figure 2).

{F2}

## other-bc | Other boundary conditions
The boundary conditions change the answer. With y′(0) = 0 and y′(L) = 0 (insulated ends), the eigenvalues are λ_{{n}} = (nπ/L)² for n = **0**, 1, 2, … with eigenfunctions **cos(nπx/L)**, including the constant for n = 0. Mixed conditions y(0) = 0, y′(L) = 0 give λ_{{n}} = ((2n − 1)π/(2L))² with sin((2n − 1)πx/(2L)). Periodic conditions y(−L) = y(L), y′(−L) = y′(L) give both cos(nπx/L) and sin(nπx/L) for the same λ: the building blocks of Fourier series.

## orthogonal | Orthogonality
Eigenfunctions for different eigenvalues are **orthogonal**: for the sine family,

**∫_{{0}}^{{L}} sin(mπx/L) sin(nπx/L) dx = 0 for m ≠ n, and L/2 for m = n.**

This is the function version of perpendicular eigenvectors of a symmetric matrix, and it is what makes Fourier coefficients easy to compute: to find the coefficient of one eigenfunction in a sum, integrate against it and all the others vanish.

## sl | Sturm-Liouville problems
The general framework is the **Sturm-Liouville** problem (p(x)y′)′ − q(x)y + λr(x)y = 0 with separated boundary conditions. Its eigenvalues are real and increase to infinity, its eigenfunctions are orthogonal with weight r(x), and "nice" functions can be expanded in them. Fourier sine and cosine series, Legendre polynomials and Bessel functions all come from Sturm-Liouville problems.

## buckling | An application: buckling
A column of length L under axial load P bends with deflection y satisfying EI y″ + P y = 0, y(0) = y(L) = 0. Nonzero deflection (buckling) is possible only when P/(EI) is an eigenvalue: P = n²π²EI/L². The smallest, **P = π²EI/L²**, is Euler's critical buckling load. Below it the column stays straight.
''', ex=[
 ('Solve y″ + 4y = 0, y(0) = 0, y(π/4) = 3.', ['y = B sin 2x, B sin(π/2) = 3', '**y = 3sin 2x**']),
 ('Does y″ + 4y = 0, y(0) = 0, y(π) = 1 have a solution?', ['y = B sin 2x, y(π) = 0 ≠ 1', '**no solution**']),
 ('Eigenvalues and eigenfunctions of y″ + λy = 0, y(0) = y(2) = 0.', ['**λₙ = (nπ/2)², yₙ = sin(nπx/2)**']),
 ('Eigenvalues of y″ + λy = 0, y′(0) = y′(π) = 0.', ['**λₙ = n², n = 0, 1, 2, …; yₙ = cos nx**']),
 ('∫₀^{π} sin 2x sin 5x dx.', ['orthogonality', '**0**']),
 ('∫₀^{π} sin²3x dx.', ['L/2 with L = π', '**π/2**']),
 ('Critical load of a column with EI = 2000 N·m², L = 2 m.', ['π²EI/L²', '**≈ 4935 N**']),
], mistakes=[
 'Expecting a BVP to have a unique solution like an IVP.',
 'Skipping the λ ≤ 0 cases, which matters when the boundary conditions involve derivatives (λ = 0 is an eigenvalue for insulated ends).',
 'Writing the eigenfunction as sin(nx) on an interval of length L ≠ π.',
 'Counting n = 0 for Dirichlet conditions, where sin 0 = 0 is not an eigenfunction.',
], related=['fourier-series', 'the-heat-equation', 'the-wave-equation'], fc=(
 'What are the eigenvalues and eigenfunctions of y″ + λy = 0, y(0) = y(L) = 0?',
 '**λₙ = (nπ/L)²** for n = 1, 2, 3, …, with eigenfunctions **sin(nπx/L)**: the shapes that fit between two fixed ends. There are none for λ ≤ 0.'))

T['fourier-series'] = dict(body=f'''
## idea | Building functions from sines and cosines
A **Fourier series** writes a periodic function as a sum of sines and cosines of the matching frequencies. For a function of period 2L,

**f(x) ∼ a_{{0}}/2 + Σ_{{n=1}}^{{∞}} [a_{{n}} cos(nπx/L) + b_{{n}} sin(nπx/L)].**

It is the natural tool for periodic phenomena: the pitch content of a sound, a periodic voltage, a heat distribution on a ring. And because sines and cosines are the eigenfunctions of y″ + λy = 0, Fourier series are what solve the PDEs of the next unit.

## coefficients | The coefficients
Multiply both sides by cos(mπx/L) or sin(mπx/L) and integrate over a period: orthogonality kills every term but one. The result:

**a_{{n}} = (1/L)∫_{{−L}}^{{L}} f(x) cos(nπx/L) dx, b_{{n}} = (1/L)∫_{{−L}}^{{L}} f(x) sin(nπx/L) dx,**

for n ≥ 0 (the a_{{0}}/2 convention makes a_{{0}} fit the same formula; a_{{0}}/2 is the average of f over a period).

## square | Example: the square wave
Let f = −1 on (−π, 0) and 1 on (0, π), extended with period 2π (L = π). f is odd, so every a_{{n}} = 0 (an odd function times an even cosine integrates to 0). And

b_{{n}} = (1/π)∫_{{−π}}^{{π}} f sin nx dx = (2/π)∫_{{0}}^{{π}} sin nx dx = (2/(nπ))(1 − cos nπ) = (2/(nπ))(1 − (−1)^{{n}}).

So b_{{n}} = 4/(nπ) for odd n and 0 for even n:

**f(x) = (4/π)(sin x + sin 3x/3 + sin 5x/5 + …).**

Figure 1 shows partial sums closing in on the square wave.

{F1}

## convergence | Convergence
If f is piecewise smooth (piecewise continuous with piecewise continuous derivative), its Fourier series **converges at every x**: to f(x) where f is continuous, and to the **average of the left and right limits** at a jump. Near a jump the partial sums overshoot by about 9% of the jump no matter how many terms are used (the **Gibbs phenomenon**), though the overshoot gets narrower. Smoother functions have faster-decaying coefficients: a jump gives b_{{n}} ∼ 1/n, a corner gives ∼ 1/n², a smooth periodic function decays faster than any power.

## symmetry | Using symmetry
- f **even**: all b_{{n}} = 0 and a_{{n}} = (2/L)∫_{{0}}^{{L}} f cos(nπx/L) dx (cosine series).
- f **odd**: all a_{{n}} = 0 and b_{{n}} = (2/L)∫_{{0}}^{{L}} f sin(nπx/L) dx (sine series).

Checking symmetry first halves the work and avoids sign errors.

## example2 | Example: the sawtooth
f(x) = x on (−π, π), period 2π. Odd, so b_{{n}} = (2/π)∫_{{0}}^{{π}} x sin nx dx = (2/π)[−x cos nx/n + sin nx/n²]_{{0}}^{{π}} = −2cos(nπ)/n = 2(−1)^{{n+1}}/n. So x = 2(sin x − sin 2x/2 + sin 3x/3 − …) on (−π, π). Setting x = π/2 gives the famous series π/4 = 1 − 1/3 + 1/5 − …

## parseval | Energy: Parseval's identity
The average of f² over a period equals the sum of the squares of the coefficients: (1/L)∫_{{−L}}^{{L}} f² dx = a_{{0}}²/2 + Σ(a_{{n}}² + b_{{n}}²). In signal terms, the energy of a signal is the sum of the energies of its harmonics. For the sawtooth this gives Σ1/n² = π²/6.
''', ex=[
 ('Fourier coefficients of f = 1 + 2cos 3x − sin 5x (period 2π).', ['already a Fourier series', '**a₀ = 2, a₃ = 2, b₅ = −1, all others 0**']),
 ('Is f(x) = x² on (−π, π) even or odd? Which coefficients vanish?', ['**even: all bₙ = 0**']),
 ('a₀/2 for f(x) = |x| on (−π, π).', ['average of |x|', '**π/2**']),
 ('aₙ for f = |x| on (−π, π), n ≥ 1.', ['(2/π)∫₀^{π} x cos nx dx = (2/π)(cos nπ − 1)/n²', '**−4/(πn²) for odd n, 0 for even n**']),
 ('What does the square-wave series converge to at x = 0?', ['average of −1 and 1', '**0**']),
 ('bₙ for f = 1 on (0, L), −1 on (−L, 0), period 2L.', ['**4/(nπ) for odd n, 0 for even**']),
 ('Use Parseval on the square wave to find Σ 1/(2k + 1)².', ['(1/π)∫f² = 2 = Σ16/(π²n²) over odd n', '**π²/8**']),
], mistakes=[
 'Forgetting the 1/2 in a₀/2 (or doubling the average).',
 'Integrating over half the period with the full-period formula; the 2/L shortcut is only for even or odd functions.',
 'Claiming the series equals f at a jump; it converges to the average.',
 'Writing cos(nx) when the period is 2L ≠ 2π; the argument is nπx/L.',
], related=['boundary-value-problems', 'sine-and-cosine-series', 'applications-of-fourier-series'], fc=(
 'Give the Fourier coefficient formulas for a function of period 2L.',
 '**aₙ = (1/L)∫_{−L}^{L} f cos(nπx/L) dx** and **bₙ = (1/L)∫_{−L}^{L} f sin(nπx/L) dx**, with the constant term a₀/2 (the average of f). Orthogonality is what isolates each coefficient.'))

T['sine-and-cosine-series'] = dict(body=f'''
## half | Functions on half an interval
Physical problems usually involve a function given only on [0, L]: the initial shape of a string, the initial temperature in a rod. To use Fourier series we **extend** f to a periodic function, and we get to choose how. The boundary conditions of the problem decide which extension is right.

## odd | The odd extension and the sine series
Extend f to (−L, 0) by f(−x) = −f(x), then periodically with period 2L. The result is odd, so its series has only sines:

**f(x) = Σ b_{{n}} sin(nπx/L), b_{{n}} = (2/L)∫_{{0}}^{{L}} f(x) sin(nπx/L) dx.**

Every term vanishes at x = 0 and x = L, so this is the right expansion for problems with y = 0 at both ends (fixed string, rod ends at temperature 0).

## even | The even extension and the cosine series
Extend by f(−x) = f(x): an even function, with series

**f(x) = a_{{0}}/2 + Σ a_{{n}} cos(nπx/L), a_{{n}} = (2/L)∫_{{0}}^{{L}} f(x) cos(nπx/L) dx.**

Every term has zero derivative at both ends, so this fits insulated ends (y′ = 0).

## example | Example: f(x) = x on [0, 1]
Sine series (L = 1): b_{{n}} = 2∫_{{0}}^{{1}} x sin(nπx) dx = 2(−1)^{{n+1}}/(nπ). So x = (2/π)(sin πx − sin 2πx/2 + sin 3πx/3 − …) on [0, 1). The odd extension is a sawtooth with jumps at x = ±1, so convergence is slow (1/n).

Cosine series: a_{{0}} = 2∫_{{0}}^{{1}} x dx = 1, and a_{{n}} = 2∫_{{0}}^{{1}} x cos(nπx) dx = 2((−1)^{{n}} − 1)/(n²π²), which is −4/(n²π²) for odd n. So x = 1/2 − (4/π²)(cos πx + cos 3πx/9 + …). The even extension is a continuous triangle wave, so convergence is faster (1/n²).

The same function has two different expansions; both are correct on [0, L], and they differ outside it.

## which | Which to use
{table(['Boundary conditions', 'Eigenfunctions', 'Series'], [('y(0) = y(L) = 0', 'sin(nπx/L)', 'sine series'), ("y′(0) = y′(L) = 0", 'cos(nπx/L), n ≥ 0', 'cosine series'), ('y(0) = 0, y′(L) = 0', 'sin((2n−1)πx/2L)', 'quarter-wave sine series'), ('periodic on [−L, L]', 'both', 'full Fourier series')])}

## differentiate | Differentiating and integrating series
A Fourier series can always be integrated term by term. It can be differentiated term by term only if the periodic extension is continuous (and piecewise smooth); otherwise the differentiated series may diverge. This matters when substituting series into a differential equation, which is exactly what the next topic does.
''', ex=[
 ('Sine series coefficients of f = 1 on [0, π].', ['bₙ = (2/π)∫₀^{π} sin nx dx', '**bₙ = 4/(nπ) for odd n, 0 for even**']),
 ('Cosine series of f = 1 on [0, π].', ['**a₀ = 2, all other aₙ = 0: the series is just 1**']),
 ('Sine series of f = sin 3x on [0, π].', ['**b₃ = 1, others 0**']),
 ('Cosine series coefficient a₀ for f = x² on [0, 2].', ['a₀ = (2/2)∫₀² x² dx', '**8/3**']),
 ('Which series fits a rod with insulated ends?', ['y′ = 0 at the ends', '**cosine series**']),
 ('bₙ for f(x) = x(π − x) on [0, π].', ['(2/π)∫₀^{π} x(π − x)sin nx dx = 4(1 − (−1)ⁿ)/(πn³)', '**8/(πn³) for odd n, 0 for even**']),
], mistakes=[
 'Using 1/L instead of 2/L in the half-range formulas.',
 'Using a cosine series for fixed-end conditions; it does not vanish at the ends.',
 'Thinking the sine and cosine series of the same function must agree outside [0, L].',
 'Differentiating a series term by term when the extension has jumps.',
], related=['fourier-series', 'the-heat-equation', 'the-wave-equation'], fc=(
 'When do you use a sine series and when a cosine series for a function on [0, L]?',
 '**Sine series** (odd extension) for problems with **y = 0 at both ends**; **cosine series** (even extension) for **y′ = 0 at both ends**. The coefficients are (2/L)∫₀ᴸ f·sin or cos(nπx/L) dx.'))

T['applications-of-fourier-series'] = dict(body=f'''
## periodic | Periodic forcing
Unit 5 solved mx″ + cx′ + kx = F_{{0}}cos ωt for a single cosine. Real periodic forcing (a square-wave voltage, a piston, a sawtooth signal) is a sum of many harmonics. Because the equation is linear, expand the forcing in a Fourier series, find the steady response to each term, and add:

**F(t) = Σ F_{{n}}cos(nωt) + G_{{n}}sin(nωt) ⟹ x_{{sp}} = Σ (response to each term).**

## undamped | Undamped example
Solve x″ + 2x = F(t), where F is the odd square wave of period 2π with amplitude 1: F = (4/π)Σ_{{odd n}} sin(nt)/n. For each term try x_{{n}} = c_{{n}} sin nt: (2 − n²)c_{{n}} = 4/(nπ), so c_{{n}} = 4/(nπ(2 − n²)). The steady periodic solution is

x_{{sp}} = Σ_{{odd n}} 4 sin(nt)/(nπ(2 − n²)) = (4/π)(sin t − sin 3t/21 − sin 5t/115 − …).

The first harmonic dominates because 2 − n² is small only near n = √2.

## resonance | Resonance with a harmonic
If the natural frequency matches **any** harmonic of the forcing, that term resonates. For x″ + 9x = F(t) with the square wave above, the n = 3 term sin 3t/3 matches ω_{{0}} = 3, so the response contains a growing t cos 3t term even though the forcing's fundamental frequency is 1. This is why a periodic force can excite a structure at a multiple of its own frequency, and why engineers check all harmonics, not just the fundamental. With damping, the amplitude of the nth harmonic response is |F_{{n}}|/√((k − mn²ω²)² + (cnω)²), largest near the harmonic closest to the natural frequency.

## steady | Steady periodic solutions with damping
Example: x″ + 0.2x′ + 25x = F(t), where F has harmonics at 1, 3, 5, … with amplitudes 4/(nπ). The n = 5 harmonic is at the natural frequency 5, and its amplitude response is (4/(5π))/(0.2·5) ≈ 0.255, compared with ≈ 0.053 for n = 1. So the system responds mostly at frequency 5: a system acts as a **filter** that amplifies the harmonics near its natural frequency. Tuned circuits, musical resonators and vibration isolators all work this way.

## method | The method in steps
1) Expand the forcing in a Fourier series (using symmetry).
2) For each harmonic, find the steady response by undetermined coefficients (or the amplitude formula).
3) Check whether any harmonic matches the natural frequency (pure resonance if undamped).
4) Sum the responses; often a few terms are enough because the coefficients decay.

## pde-preview | Looking ahead
The same idea, expanding in eigenfunctions and solving one mode at a time, is the whole method of the next unit. There the "modes" are spatial shapes sin(nπx/L), and each one evolves in time by its own simple ODE.
''', ex=[
 ('Steady solution of x″ + 4x = sin t + sin 3t.', ['c₁(4 − 1) = 1, c₃(4 − 9) = 1', '**x_sp = (1/3)sin t − (1/5)sin 3t**']),
 ('For x″ + 16x = F(t) with F a square wave of period 2π (odd harmonics), is there resonance?', ['ω₀ = 4 is even', '**no: only odd harmonics are present**']),
 ('Same with x″ + 25x.', ['ω₀ = 5 is odd', '**yes, the n = 5 harmonic resonates**']),
 ('Steady response to the n = 3 term (4/(3π))sin 3t for x″ + x = F.', ['c(1 − 9) = 4/(3π)', '**c = −1/(6π)**']),
 ('Damped amplitude for harmonic n of x″ + cx′ + kx with forcing amplitude Fₙ at frequency n.', ['**Fₙ/√((k − n²)² + (cn)²)**']),
], mistakes=[
 'Checking resonance only against the fundamental frequency of the forcing.',
 'Forgetting that a square wave has only odd harmonics.',
 'Adding transient solutions when only the steady periodic solution is asked for.',
], related=['forced-oscillations-and-resonance', 'fourier-series', 'the-heat-equation'], fc=(
 'Why can a forcing of period 2π resonate with a spring of natural frequency 3?',
 'The forcing\u2019s Fourier series contains **harmonics sin(nt), cos(nt)**; if the n = 3 harmonic is present, **it matches ω₀ = 3** and resonates, even though the fundamental frequency is 1.'))

U = dict(
 overview='Lebl Chapter 4.1 to 4.5 and 5.1 (optional unit). Boundary value problems, conditions at two points, lead to eigenvalues and eigenfunctions. The sines and cosines they produce build Fourier series, which represent periodic functions and solve problems with periodic forcing. This is the preparation for the partial differential equations of Unit 12.',
 through='''**Two-point conditions select special shapes.** y″ + λy = 0 with fixed ends has nonzero solutions only for λ = (nπ/L)², with eigenfunctions sin(nπx/L).

**Orthogonality makes expansions easy.** Integrating against one eigenfunction isolates its coefficient, giving the Fourier formulas.

**Linear problems are solved one harmonic at a time.** A periodic forcing is a sum of harmonics; each has its own steady response, and any harmonic near the natural frequency resonates.''',
 formulas=[
  ('λₙ = (nπ/L)², yₙ = sin(nπx/L)', 'eigenvalues for y(0) = y(L) = 0', 'boundary-value-problems'),
  ('λₙ = (nπ/L)², yₙ = cos(nπx/L), n ≥ 0', "eigenvalues for y′(0) = y′(L) = 0", 'boundary-value-problems'),
  ('∫₀ᴸ sin(mπx/L)sin(nπx/L)dx = 0 (m ≠ n), L/2 (m = n)', 'orthogonality', 'boundary-value-problems'),
  ('aₙ = (1/L)∫_{−L}^{L} f cos(nπx/L)dx', 'Fourier cosine coefficients', 'fourier-series'),
  ('bₙ = (1/L)∫_{−L}^{L} f sin(nπx/L)dx', 'Fourier sine coefficients', 'fourier-series'),
  ('bₙ = (2/L)∫₀ᴸ f sin(nπx/L)dx', 'half-range sine series', 'sine-and-cosine-series'),
  ('aₙ = (2/L)∫₀ᴸ f cos(nπx/L)dx', 'half-range cosine series', 'sine-and-cosine-series'),
  ('P_{cr} = π²EI/L²', 'Euler buckling load', 'boundary-value-problems'),
 ],
 glossary=[
  ('Boundary value problem', 'A differential equation with conditions at two different points.', 'boundary-value-problems'),
  ('Eigenfunction', 'A nonzero solution of a boundary value problem that exists only for special parameter values (eigenvalues).', 'boundary-value-problems'),
  ('Orthogonal functions', 'Functions whose product integrates to zero over the interval.', 'boundary-value-problems'),
  ('Sturm-Liouville problem', 'An eigenvalue problem (py′)′ − qy + λry = 0 with separated boundary conditions; its eigenfunctions are orthogonal.', 'boundary-value-problems'),
  ('Fourier series', 'A representation of a periodic function as a sum of sines and cosines.', 'fourier-series'),
  ('Gibbs phenomenon', 'The persistent overshoot of about 9% of the jump in Fourier partial sums near a discontinuity.', 'fourier-series'),
  ("Parseval's identity", 'The mean square of a function equals the sum of the squares of its Fourier coefficients (suitably normalized).', 'fourier-series'),
  ('Half-range expansion', 'A sine or cosine series for a function given on [0, L], from its odd or even extension.', 'sine-and-cosine-series'),
  ('Harmonic', 'A term of frequency nω in the Fourier series of a function with fundamental frequency ω.', 'applications-of-fourier-series'),
 ],
 deck=[
  ('Why does a function with a jump have Fourier coefficients that decay like 1/n, while a continuous one with a corner decays like 1/n²?', 'Each integration by parts in the coefficient formula gains a factor 1/n until it hits a discontinuity: a **jump in f** stops it after one step, a **jump in f′** after two. Smoother functions have faster-decaying coefficients.', 'fourier-series'),
 ],
 bank=[
  ('boundary-value-problems', 'BVPs', [
    ('Eigenvalues of y″ + λy = 0, y(0) = 0, y′(π) = 0.', ['sin kx with cos kπ = 0: k = n − 1/2', '**λₙ = (n − 1/2)², yₙ = sin((n − 1/2)x)**']),
  ]),
  ('fourier-series', 'Fourier series', [
    ('Fourier series of f = x on (−π, π).', ['**2Σ(−1)^{n+1}sin(nx)/n**']),
  ]),
  ('sine-and-cosine-series', 'Half-range', [
    ('Sine series of f = x on [0, 1].', ['**Σ 2(−1)^{n+1}sin(nπx)/(nπ)**']),
  ]),
  ('applications-of-fourier-series', 'Applications', [
    ('Steady solution of x″ + 9x = cos t + cos 2t.', ['**x_sp = (1/8)cos t + (1/5)cos 2t**']),
  ]),
 ],
 guide='''Unit 11 is optional in many courses, but it is required for Unit 12. Read in order.

1) **Boundary Value Problems.** Two-point problems, eigenvalues and eigenfunctions, orthogonality, Sturm-Liouville, buckling.
2) **Fourier Series.** Coefficients, convergence, Gibbs, symmetry, Parseval.
3) **Sine and Cosine Series.** Odd and even extensions, which boundary conditions need which.
4) **Applications of Fourier Series.** Periodic forcing, harmonics, resonance with a harmonic.

**What to be able to do when you finish.** Solve eigenvalue problems for the standard boundary conditions; compute full, sine and cosine series; find steady responses to periodic forcing.''',
 fc=('What connects boundary value problems to Fourier series?', 'The eigenfunctions of y″ + λy = 0 with standard boundary conditions are **sines and cosines**, and they are **orthogonal**, so any reasonable function can be expanded in them: that expansion is the **Fourier series**.'),
)
