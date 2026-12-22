# Unit 9: Power Series Solutions (Lebl 7.1 to 7.3)
import math
from de_helpers import *

# Fig 1: partial sums of the series for y'' + y = 0 (cos x)
p = Plot(50, 20, 560, 220, (0, 7), (-2, 2), True, [0, 1, 2, 3, 4, 5, 6, 7], [-2, -1, 0, 1, 2])
p.curve(math.cos, 0, 7, 200, 'c1')
def ps(n):
    return lambda x: sum((-1) ** k * x ** (2 * k) / math.factorial(2 * k) for k in range(n + 1))
for n, cls in [(1, 'gh'), (3, 'c2'), (6, 'c3')]:
    p.curve(ps(n), 0, 7, 200, cls)
p.txt(p.X(1.6), p.Y(-1.7), '1 − x²/2', 'sm').txt(p.X(4.3), p.Y(1.7), 'through x⁶', 'sm').txt(p.X(6.6), p.Y(-1.7), 'through x¹²', 'sm', 'end')
F1 = fig(p.s, 640, 270, 'Partial sums of the cosine series approaching cosine over a growing interval',
         '<b>Figure 1.</b> The series solution of y″ + y = 0, y(0) = 1, y′(0) = 0 is cos x = Σ(−1)ᵏx²ᵏ/(2k)!. Partial sums (dashed, amber, pink) match the true solution (teal) on a wider interval as more terms are kept.')
# Fig 2: Airy function via RK4
p = Plot(50, 20, 560, 220, (-10, 3), (-1.2, 2.2), True, [-10, -8, -6, -4, -2, 0, 2], [-1, 0, 1, 2])
pts = rk4(lambda x, z: (z[1], x * z[0]), 0, (1.0, 0.0), -10, 2000)
poly(p, [(x, z[0]) for x, z in pts], 'c1')
pts = rk4(lambda x, z: (z[1], x * z[0]), 0, (1.0, 0.0), 2.2, 400)
poly(p, [(x, z[0]) for x, z in pts], 'c1')
p.txt(p.X(-9.8), p.Y(1.9), 'y″ = xy, y(0) = 1, y′(0) = 0', 'sm', 'start')
p.txt(p.X(-5), p.Y(-1.05), 'x < 0: oscillates (like y″ = −|x|y)', 'sm').txt(p.X(1.2), p.Y(1.7), 'x > 0: grows', 'sm')
F2 = fig(p.s, 640, 270, 'A solution of Airy equation, oscillating for negative x and growing for positive x',
         '<b>Figure 2.</b> A solution of Airy\u2019s equation y″ = xy. For x < 0 the equation looks like y″ = −(positive)y, so it oscillates, faster as x becomes more negative; for x > 0 it grows. The series solution produces this function exactly.')

T = {}
T['power-series-review'] = dict(body=f'''
## why | Why series
Constant-coefficient equations have exponential solutions, and Euler-Cauchy equations have powers. Most variable-coefficient equations, such as y″ − xy = 0 or (1 − x²)y″ − 2xy′ + 2y = 0, have solutions that are not built from elementary functions at all. Power series let us compute those solutions anyway, term by term, and many important "special functions" of physics (Airy, Bessel, Legendre) are defined this way.

## series | Power series
A **power series** about x_{{0}} is

**Σ_{{n=0}}^{{∞}} a_{{n}}(x − x_{{0}})^{{n}} = a_{{0}} + a_{{1}}(x − x_{{0}}) + a_{{2}}(x − x_{{0}})² + …**

It converges in an interval |x − x_{{0}}| < ρ (and possibly at the endpoints), where the **radius of convergence** ρ can be found by the ratio test: ρ = lim |a_{{n}}/a_{{n+1}}| when the limit exists. Inside the radius the series can be differentiated and integrated term by term, and the result has the same radius:

f′(x) = Σ n a_{{n}}(x − x_{{0}})^{{n−1}}, f″(x) = Σ n(n − 1)a_{{n}}(x − x_{{0}})^{{n−2}}.

## analytic | Analytic functions and Taylor series
A function is **analytic** at x_{{0}} if it equals a convergent power series near x_{{0}}. Then the coefficients are forced: a_{{n}} = f^{{(n)}}(x_{{0}})/n!, the Taylor coefficients. Polynomials, e^{{x}}, sin x, cos x and rational functions away from their poles are analytic. The series to know by heart:

{table(['Function', 'Series about 0', 'Radius'], [('e^{x}', 'Σxⁿ/n!', '∞'), ('sin x', 'Σ(−1)ⁿx^{2n+1}/(2n+1)!', '∞'), ('cos x', 'Σ(−1)ⁿx^{2n}/(2n)!', '∞'), ('1/(1 − x)', 'Σxⁿ', '1'), ('ln(1 + x)', 'Σ(−1)^{n+1}xⁿ/n', '1')])}

For a rational function the radius about x_{{0}} is the distance to the nearest zero of the denominator, **including complex zeros**: 1/(1 + x²) has radius 1 about 0 because of the zeros ±i, even though nothing goes wrong on the real line.

## shifting | Shifting indices
Series methods require adding series whose powers are offset. The skill is **shifting the index** so that every sum shows the same power. In Σ_{{n=2}}^{{∞}} n(n − 1)a_{{n}}x^{{n−2}}, set k = n − 2 (so n = k + 2):

**Σ_{{n=2}}^{{∞}} n(n − 1)a_{{n}}x^{{n−2}} = Σ_{{k=0}}^{{∞}} (k + 2)(k + 1)a_{{k+2}}x^{{k}}.**

The rule: whatever you add to the index inside, subtract from the starting value. And in Σ_{{n=0}}^{{∞}} a_{{n}}x^{{n+1}}, set k = n + 1: Σ_{{k=1}}^{{∞}} a_{{k−1}}x^{{k}}. After shifting, rename k back to n if you like.

## matching | Matching coefficients
Two power series are equal on an interval only if all their coefficients are equal. In particular Σ c_{{n}}x^{{n}} = 0 forces every c_{{n}} = 0. This **identity principle** is what turns a differential equation into a recurrence for the coefficients in the next topic. When the sums start at different indices, write out the first few terms separately until all sums start at the same power.

## example | A first example
Solve y′ = 2xy as a series about 0 (its solution is Ce^{{x²}}, a check). With y = Σa_{{n}}x^{{n}}: Σ_{{n≥1}} na_{{n}}x^{{n−1}} = Σ_{{n≥0}} 2a_{{n}}x^{{n+1}}. Shift both to x^{{k}}: Σ_{{k≥0}} (k + 1)a_{{k+1}}x^{{k}} = Σ_{{k≥1}} 2a_{{k−1}}x^{{k}}. The x⁰ term gives a_{{1}} = 0, and for k ≥ 1, a_{{k+1}} = 2a_{{k−1}}/(k + 1). So odd coefficients vanish and a_{{2}} = a_{{0}}, a_{{4}} = a_{{0}}/2, a_{{6}} = a_{{0}}/6: y = a_{{0}}(1 + x² + x⁴/2! + x⁶/3! + …) = a_{{0}}e^{{x²}}.
''', ex=[
 ('Radius of convergence of Σ xⁿ/3ⁿ.', ['|a_{n}/a_{n+1}| = 3', '**3**']),
 ('Radius of Σ n!xⁿ.', ['|a_{n}/a_{n+1}| = 1/(n + 1) → 0', '**0**']),
 ('Shift Σ_{n=1}^{∞} na_{n}x^{n−1} to start at x⁰.', ['k = n − 1', '**Σ_{k=0}^{∞} (k + 1)a_{k+1}x^{k}**']),
 ('Shift Σ_{n=0}^{∞} a_{n}x^{n+2} to show x^{k}.', ['k = n + 2', '**Σ_{k=2}^{∞} a_{k−2}x^{k}**']),
 ('Radius about 0 of the series for 1/(4 + x²).', ['zeros ±2i', '**2**']),
 ('Radius about 1 of the series for 1/(x(x − 4)).', ['distances to 0 and 4: 1 and 3', '**1**']),
 ('First three nonzero terms of the series for e^{x}sin x.', ['(1 + x + x²/2)(x − x³/6)', '**x + x² + x³/3**']),
], mistakes=[
 'Shifting the index in the power but not in the coefficient (or the starting value).',
 'Matching coefficients before every sum shows the same power of x.',
 'Ignoring complex zeros of a denominator when finding the radius.',
 'Differentiating Σaₙxⁿ and keeping the n = 0 term, which differentiates to 0.',
], related=['series-solutions-at-ordinary-points', 'singular-points-and-the-frobenius-method'], fc=(
 'How do you shift Σ_{n=2}^{∞} n(n − 1)aₙx^{n−2} so it shows x^{k}?',
 'Set **k = n − 2**: Σ_{k=0}^{∞} **(k + 2)(k + 1)a_{k+2}x^{k}**. Add to the index inside, subtract from the starting value.'))

T['series-solutions-at-ordinary-points'] = dict(body=f'''
## ordinary | Ordinary points
For P(x)y″ + Q(x)y′ + R(x)y = 0 with polynomial (or analytic) coefficients, a point x_{{0}} is an **ordinary point** if P(x_{{0}}) ≠ 0. There the equation can be divided by P, and:

> **Theorem.** At an ordinary point, every solution is analytic, y = Σa_{{n}}(x − x_{{0}})^{{n}}, with a_{{0}} = y(x_{{0}}) and a_{{1}} = y′(x_{{0}}) arbitrary. The series converges at least out to the nearest (possibly complex) zero of P.

## method | The method
1) Write y = Σ_{{n≥0}}a_{{n}}x^{{n}} (take x_{{0}} = 0 or substitute t = x − x_{{0}}), and the series for y′ and y″.
2) Substitute, multiply in the coefficient polynomials, and shift each sum to show x^{{k}}.
3) Peel off low-order terms until all sums start at the same k; set each coefficient to zero.
4) Solve for the highest-index coefficient: this is the **recurrence relation**.
5) Generate terms from a_{{0}} and a_{{1}}; group into two solutions y_{{1}} (a_{{0}} = 1, a_{{1}} = 0) and y_{{2}} (a_{{0}} = 0, a_{{1}} = 1).

## warmup | Warm-up: y″ + y = 0
Substitute: Σ_{{k≥0}}(k + 2)(k + 1)a_{{k+2}}x^{{k}} + Σ_{{k≥0}}a_{{k}}x^{{k}} = 0, so

**a_{{k+2}} = −a_{{k}}/((k + 2)(k + 1)).**

Even terms come from a_{{0}}: a_{{2}} = −a_{{0}}/2, a_{{4}} = a_{{0}}/24, …, giving a_{{0}}cos x. Odd terms come from a_{{1}}, giving a_{{1}}sin x. The method recovers the known answer, a good check (Figure 1).

{F1}

## airy | Airy's equation
y″ − xy = 0 has no elementary solutions. Substitute: Σ_{{k≥0}}(k + 2)(k + 1)a_{{k+2}}x^{{k}} − Σ_{{n≥0}}a_{{n}}x^{{n+1}} = 0. Shift the second sum: Σ_{{k≥1}}a_{{k−1}}x^{{k}}. The k = 0 term stands alone: 2a_{{2}} = 0. For k ≥ 1:

**a_{{k+2}} = a_{{k−1}}/((k + 2)(k + 1)).**

This is a three-step recurrence: a_{{2}} = 0 forces a_{{5}} = a_{{8}} = … = 0; from a_{{0}}: a_{{3}} = a_{{0}}/6, a_{{6}} = a_{{0}}/180; from a_{{1}}: a_{{4}} = a_{{1}}/12, a_{{7}} = a_{{1}}/504. So

y_{{1}} = 1 + x³/6 + x⁶/180 + …, y_{{2}} = x + x⁴/12 + x⁷/504 + …

Since the leading coefficient is 1 (never zero), both series converge for all x. Figure 2 shows y_{{1}}: oscillating for x < 0, growing for x > 0. Airy functions describe light near a rainbow's edge and a quantum particle in a uniform field.

{F2}

## legendre | Variable leading coefficient: Legendre's equation
(1 − x²)y″ − 2xy′ + p(p + 1)y = 0 has singular points at ±1, so the series about 0 converge for |x| < 1. The recurrence works out to

a_{{k+2}} = (k − p)(k + p + 1)/((k + 2)(k + 1)) · a_{{k}}.

When p is a whole number, the factor (k − p) becomes zero at k = p and one of the two series **terminates**: a polynomial solution. These are the **Legendre polynomials** (1, x, (3x² − 1)/2, …), used for gravitational and electric potentials in spherical coordinates.

## ivp | Initial value problems and nonzero centers
For an IVP at x_{{0}}, expand about x_{{0}} so that a_{{0}} = y(x_{{0}}) and a_{{1}} = y′(x_{{0}}) directly. Often only a few terms are wanted, and then a shortcut works: compute y″(x_{{0}}) from the equation itself, differentiate the equation to get y‴(x_{{0}}), and use a_{{n}} = y^{{(n)}}(x_{{0}})/n!.
''', ex=[
 ('Recurrence for y″ − y = 0.', ['**a_{k+2} = a_{k}/((k + 2)(k + 1))**, giving cosh x and sinh x']),
 ('Recurrence for y″ + xy′ + y = 0.', ['(k + 2)(k + 1)a_{k+2} + ka_{k} + a_{k} = 0', '**a_{k+2} = −a_{k}/(k + 2)**']),
 ('First nonzero terms of y₁ for y″ + xy′ + y = 0 (a₀ = 1, a₁ = 0).', ['a₂ = −1/2, a₄ = 1/8', '**y₁ = 1 − x²/2 + x⁴/8 − …** (= e^{−x²/2})']),
 ('Is x = 0 ordinary for (x² − 1)y″ + y = 0? Minimum radius?', ['P(0) = −1 ≠ 0; zeros of P at ±1', '**ordinary, radius ≥ 1**']),
 ('Airy: give a₃ and a₄ in terms of a₀, a₁.', ['**a₃ = a₀/6, a₄ = a₁/12**']),
 ('Solve y″ = x²y, y(0) = 1, y′(0) = 0, through the x⁴ term.', ['y″(0) = 0, y‴(0) = 0, y⁽⁴⁾(0) = 2y(0) = 2', '**y ≈ 1 + x⁴/12**']),
 ('For Legendre with p = 2, find the polynomial solution.', ['a₂ = −3a₀, a₄ = 0', '**y = 1 − 3x²** (∝ (3x² − 1)/2)']),
], mistakes=[
 'Forgetting to multiply the series by the coefficient x before shifting.',
 'Starting a shifted sum at the wrong index and losing or inventing a term.',
 'Not treating the low-order terms (like 2a₂ = 0 in Airy) separately.',
 'Claiming a radius larger than the distance to the nearest complex zero of P.',
], related=['power-series-review', 'singular-points-and-the-frobenius-method', 'theory-of-second-order-linear-equations'], fc=(
 'What does the theorem on ordinary points promise about series solutions?',
 'At an ordinary point (P(x₀) ≠ 0) **every solution is a power series** with a₀ = y(x₀) and a₁ = y′(x₀) free, converging **at least out to the nearest zero of P** (complex zeros count).'))

T['singular-points-and-the-frobenius-method'] = dict(body=f'''
## singular | Singular points
If P(x_{{0}}) = 0, x_{{0}} is a **singular point** of P y″ + Q y′ + R y = 0, and solutions may not be analytic there: they can involve x^{{1/2}}, ln x, or blow up. Euler-Cauchy equations such as x²y″ + xy′ − y/4 = 0 (solutions x^{{1/2}} and x^{{−1/2}}) are the model.

A singular point x_{{0}} = 0 is **regular** if, after writing the equation as

**x²y″ + x p(x) y′ + q(x) y = 0,**

the functions p(x) = xQ/P and q(x) = x²R/P are analytic at 0. Regular singular points are "Euler-Cauchy-like": near 0 the equation looks like x²y″ + p(0)xy′ + q(0)y = 0. Otherwise the point is **irregular**, and series methods generally fail.

## frobenius | The Frobenius method
At a regular singular point, try

**y = x^{{r}} Σ_{{n=0}}^{{∞}} a_{{n}}x^{{n}} = Σ a_{{n}}x^{{n+r}}, a_{{0}} ≠ 0,**

a power series multiplied by a power x^{{r}} that may be fractional or negative. Substituting, the lowest power of x gives the **indicial equation**

**r(r − 1) + p(0) r + q(0) = 0,**

the same as the Euler-Cauchy indicial equation for the leading behavior. Its roots r_{{1}} ≥ r_{{2}} (real case) are the possible exponents. The higher powers give a recurrence for a_{{n}}, which now depends on r.

## cases | What the roots tell you
- **r_{{1}} − r_{{2}} not an integer:** two independent Frobenius series, one for each root.
- **r_{{1}} = r_{{2}}:** one Frobenius series y_{{1}}; the second solution is y_{{1}} ln x + x^{{r_{{1}}}}Σb_{{n}}x^{{n}}.
- **r_{{1}} − r_{{2}} a positive integer:** the larger root always gives a series; the smaller may or may not, and if not, the second solution contains C y_{{1}} ln x.

The logarithm is the series analogue of the ln x in the repeated-root Euler-Cauchy case.

## example | An example with two series
Take 2xy″ + y′ + y = 0. Multiply by x/2: x²y″ + (1/2)xy′ + (x/2)y = 0, so p(0) = 1/2, q(0) = 0, and the indicial equation r(r − 1) + r/2 = 0 gives r = 0 and r = 1/2, which differ by a non-integer. Substituting y = Σa_{{n}}x^{{n+r}} into 2xy″ + y′ + y = 0:

Σ 2(n + r)(n + r − 1)a_{{n}}x^{{n+r−1}} + Σ (n + r)a_{{n}}x^{{n+r−1}} + Σ a_{{n}}x^{{n+r}} = 0.

Combine the first two: Σ (n + r)(2n + 2r − 1)a_{{n}}x^{{n+r−1}}; shift the third to x^{{n+r−1}}: Σ_{{n≥1}}a_{{n−1}}x^{{n+r−1}}. So

**a_{{n}} = −a_{{n−1}}/((n + r)(2n + 2r − 1)).**

For r = 0: a_{{n}} = −a_{{n−1}}/(n(2n − 1)), giving y_{{1}} = 1 − x + x²/6 − x³/90 + … For r = 1/2: a_{{n}} = −a_{{n−1}}/(n(2n + 1)), giving y_{{2}} = x^{{1/2}}(1 − x/3 + x²/30 − …). (These are cos √(2x) and sin √(2x)/√2 in disguise.)

## bessel | Bessel's equation
The most important equation with a regular singular point is **Bessel's equation of order ν**,

**x²y″ + xy′ + (x² − ν²)y = 0.**

Here p(0) = 1 and q(0) = −ν², so the indicial equation is r² − ν² = 0, r = ±ν. The root r = ν gives the **Bessel function of the first kind**

J_{{ν}}(x) = Σ (−1)^{{k}}/(k! Γ(k + ν + 1)) (x/2)^{{2k+ν}},

and for integer n, J_{{0}}(x) = 1 − x²/4 + x⁴/64 − … Bessel functions oscillate like decaying cosines and are what replace sines and cosines in problems with circular symmetry: vibrations of a drumhead, heat flow in a cylinder, waves in a pipe. When ν is an integer the second solution Y_{{ν}} involves a logarithm and blows up at 0, which is why physical solutions on a disk use J_{{ν}} alone.
''', ex=[
 ('Classify x = 0 for x²y″ + 3xy′ + (1 + x)y = 0.', ['p = 3, q = 1 + x analytic', '**regular singular point**']),
 ('Classify x = 0 for x³y″ + y = 0.', ['q = x²/x³ = 1/x not analytic', '**irregular singular point**']),
 ('Indicial equation and roots for 4x²y″ + 4xy′ + (4x² − 1)y = 0.', ['p(0) = 1, q(0) = −1/4', 'r² − 1/4 = 0', '**r = ±1/2**']),
 ('Indicial roots for 2x²y″ + 3xy′ − (1 + x)y = 0.', ['p(0) = 3/2, q(0) = −1/2', 'r(r − 1) + 1.5r − 0.5 = 0 ⟹ 2r² + r − 1 = 0', '**r = 1/2, −1**']),
 ('Which case applies for roots 1/2 and −1?', ['difference 3/2 not an integer', '**two Frobenius series**']),
 ('Indicial roots of Bessel\u2019s equation of order 0, and the form of the second solution.', ['r = 0 double', '**y₂ = J₀(x)ln x + Σbₙxⁿ**']),
 ('First three terms of J₀(x).', ['**1 − x²/4 + x⁴/64**']),
], mistakes=[
 'Using p(0) and q(0) from an equation not in the form x²y″ + xp(x)y′ + q(x)y = 0.',
 'Assuming a Frobenius series always exists for the smaller root when the roots differ by an integer.',
 'Forgetting the factor x^{r}; the series alone misses fractional or negative powers.',
 'Calling every singular point regular without checking that p and q are analytic.',
], related=['series-solutions-at-ordinary-points', 'higher-order-linear-equations', 'the-heat-equation'], fc=(
 'What is the indicial equation at a regular singular point, and where does it come from?',
 'Writing the equation as x²y″ + xp(x)y′ + q(x)y = 0 and trying y = x^{r}Σaₙxⁿ, the lowest power of x gives **r(r − 1) + p(0)r + q(0) = 0**: the Euler-Cauchy indicial equation of the leading terms.'))

U = dict(
 overview='Lebl Chapter 7.1 to 7.3. When coefficients vary, solutions are usually not elementary, but they can be computed as power series. At ordinary points the series method turns the equation into a recurrence for the coefficients; at regular singular points the Frobenius method adds a factor xʳ, leading to Bessel functions and their relatives.',
 through='''**A differential equation becomes a recurrence.** Substitute a series, shift indices so every sum shows the same power, and match coefficients: each coefficient is determined by earlier ones.

**The radius is set by the singular points.** At an ordinary point the series converges at least out to the nearest zero of the leading coefficient, complex zeros included.

**Near a regular singular point solutions look like Euler-Cauchy solutions.** The indicial equation gives the leading power xʳ; the difference of the roots decides whether a logarithm appears.''',
 formulas=[
  ('ρ = lim |aₙ/a_{n+1}|', 'radius of convergence', 'power-series-review'),
  ('Σ_{n=2} n(n−1)aₙx^{n−2} = Σ_{k=0} (k+2)(k+1)a_{k+2}x^{k}', 'index shift', 'power-series-review'),
  ('a_{k+2} = −aₖ/((k + 2)(k + 1))', 'recurrence for y″ + y = 0', 'series-solutions-at-ordinary-points'),
  ('a_{k+2} = a_{k−1}/((k + 2)(k + 1))', "Airy's equation y″ = xy", 'series-solutions-at-ordinary-points'),
  ('x²y″ + xp(x)y′ + q(x)y = 0', 'regular singular point form', 'singular-points-and-the-frobenius-method'),
  ('r(r − 1) + p(0)r + q(0) = 0', 'indicial equation', 'singular-points-and-the-frobenius-method'),
  ('J₀(x) = Σ(−1)ᵏ(x/2)^{2k}/(k!)²', 'Bessel function of order 0', 'singular-points-and-the-frobenius-method'),
 ],
 glossary=[
  ('Power series', 'A series Σaₙ(x − x₀)ⁿ; inside its radius it can be differentiated term by term.', 'power-series-review'),
  ('Radius of convergence', 'The ρ such that a power series converges for |x − x₀| < ρ and diverges beyond.', 'power-series-review'),
  ('Analytic function', 'A function equal to a convergent power series near a point.', 'power-series-review'),
  ('Ordinary point', 'A point where the leading coefficient P(x) of Py″ + Qy′ + Ry = 0 is nonzero.', 'series-solutions-at-ordinary-points'),
  ('Recurrence relation', 'A formula giving each series coefficient from earlier ones.', 'series-solutions-at-ordinary-points'),
  ("Airy's equation", 'y″ = xy, whose solutions oscillate for x < 0 and grow for x > 0.', 'series-solutions-at-ordinary-points'),
  ('Legendre polynomials', 'Polynomial solutions of (1 − x²)y″ − 2xy′ + p(p + 1)y = 0 for whole numbers p.', 'series-solutions-at-ordinary-points'),
  ('Singular point', 'A point where the leading coefficient P vanishes.', 'singular-points-and-the-frobenius-method'),
  ('Regular singular point', 'A singular point where xQ/P and x²R/P are analytic, so Frobenius series apply.', 'singular-points-and-the-frobenius-method'),
  ('Frobenius method', 'Solving near a regular singular point with y = xʳΣaₙxⁿ.', 'singular-points-and-the-frobenius-method'),
  ('Indicial equation', 'r(r − 1) + p(0)r + q(0) = 0, giving the leading exponents of Frobenius solutions.', 'singular-points-and-the-frobenius-method'),
  ('Bessel function', 'A solution of x²y″ + xy′ + (x² − ν²)y = 0; Jᵥ is finite at 0.', 'singular-points-and-the-frobenius-method'),
 ],
 deck=[
  ('Why does the series for a solution of (1 + x²)y″ + y = 0 about 0 have radius at least 1, even though 1 + x² is never zero for real x?', 'The guaranteed radius is the distance to the nearest **complex** zero of the leading coefficient, here **±i**, at distance 1.', 'series-solutions-at-ordinary-points'),
 ],
 bank=[
  ('power-series-review', 'Series', [
    ('Radius of Σ (x − 2)ⁿ/n.', ['**1**']),
  ]),
  ('series-solutions-at-ordinary-points', 'Ordinary points', [
    ('Recurrence for y″ − xy′ − y = 0.', ['(k + 2)(k + 1)a_{k+2} = (k + 1)aₖ', '**a_{k+2} = aₖ/(k + 2)**']),
    ('Solve y″ − xy′ − y = 0, y(0) = 1, y′(0) = 0.', ['a₂ = 1/2, a₄ = 1/8', '**y = 1 + x²/2 + x⁴/8 + … = e^{x²/2}**']),
  ]),
  ('singular-points-and-the-frobenius-method', 'Frobenius', [
    ('Indicial roots of x²y″ − xy′ + (1 − x)y = 0.', ['r(r − 1) − r + 1 = (r − 1)²', '**r = 1 double** (log in the second solution)']),
    ('Indicial roots of 3xy″ + y′ − y = 0.', ['× x/3: p(0) = 1/3, q(0) = 0', '**r = 0, 2/3**']),
  ]),
 ],
 guide='''Unit 9 is computational: most of the work is careful index bookkeeping. Do every step on paper the first time.

1) **Power Series Review.** Radius, analytic functions, shifting indices, matching coefficients.
2) **Series Solutions at Ordinary Points.** Recurrences, Airy and Legendre equations, the radius theorem.
3) **Singular Points and the Frobenius Method.** Regular singular points, the indicial equation, Bessel functions.

**What to be able to do when you finish.** Find the recurrence and first several terms of series solutions at an ordinary point; classify singular points; find indicial roots and say which form the solutions take.''',
 fc=('What is the main difference between the series method at an ordinary point and at a regular singular point?', 'At an ordinary point solutions are plain power series **Σaₙxⁿ**. At a regular singular point they carry a factor **xʳ** (possibly fractional or negative) found from the **indicial equation**, and sometimes a **ln x** term.'),
)
