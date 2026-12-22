# Unit 4: Second-Order Linear Equations (Lebl 2.1, 2.2, 2.3)
import math
from de_helpers import *

# Fig 1: three cases of roots
s = ''
cases = [('distinct real: y = e^{−x} − e^{−3x}', lambda x: 2.2 * (math.exp(-x) - math.exp(-3 * x)), 'c1'),
         ('repeated: y = (1 + 2x)e^{−x}', lambda x: (1 + 2 * x) * math.exp(-x), 'c2'),
         ('complex: y = e^{−0.3x}cos 3x', lambda x: math.exp(-0.3 * x) * math.cos(3 * x), 'c3')]
for i, (lab, f, cls) in enumerate(cases):
    ox = 30 + i * 215
    p = Plot(ox, 30, 190, 150, (0, 6), (-1, 1.6), True, [0, 2, 4, 6], [-1, 0, 1])
    p.curve(f, 0, 6, 200, cls)
    s += p.s + tx(ox + 95, 205, lab.split(':')[0], 'ti') + tx(ox + 95, 222, lab.split(':')[1].strip(), 'sm')
F1 = fig(s, 670, 235, 'Three solution shapes: a hump that decays, a hump with repeated root, and a decaying oscillation',
         '<b>Figure 1.</b> The three cases of the characteristic equation. Real roots give combinations of exponentials (no oscillation); a repeated root brings in a factor x; complex roots α ± iβ give oscillation e<sup>αx</sup>(cos βx, sin βx).')
# Fig 2: e^{ix} unit circle
s = '<circle class="ci" cx="160" cy="130" r="90"/>' + ln(50, 130, 270, 130, 'ax') + ln(160, 20, 160, 240, 'ax')
th = 0.9
X, Y = 160 + 90 * math.cos(th), 130 - 90 * math.sin(th)
s += ln(160, 130, X, Y, 'c2') + '<circle class="dt2" cx="%.1f" cy="%.1f" r="5"/>' % (X, Y) + ln(X, Y, X, 130, 'gh')
s += tx(X + 8, Y - 6, 'e^{iθ} = cos θ + i sin θ', 'tx', 'start')
s += tx(272, 126, 'Re', 'sm', 'start') + tx(164, 22, 'Im', 'sm', 'start') + tx(190, 122, 'θ', 'sm')
s += tx(310, 80, 'e^{(α+iβ)x} = e^{αx}(cos βx + i sin βx)', 'tx', 'start') + tx(310, 110, 'real part:  e^{αx} cos βx', 'tx', 'start') + tx(310, 135, 'imaginary part:  e^{αx} sin βx', 'tx', 'start') + tx(310, 170, 'both solve the real equation', 'sm', 'start')
F2 = fig(s, 620, 250, "Euler's formula pictured on the unit circle",
         "<b>Figure 2.</b> Euler's formula. A complex exponential is a point moving around a circle; its real and imaginary parts are a cosine and a sine. For a real equation, the real and imaginary parts of a complex solution are each real solutions.")

T = {}
T['theory-of-second-order-linear-equations'] = dict(body=f'''
## form | The general form
A second-order linear equation is

**y″ + p(x)y′ + q(x)y = f(x).**

If f = 0 it is **homogeneous**. Second-order equations are the language of mechanics, because Newton's law F = ma involves the second derivative of position, and of circuits, because an inductor and a capacitor together produce a second derivative of charge.

## existence | Existence and uniqueness
If p, q and f are continuous on an interval I and x_{{0}} is in I, then for any numbers a and b the IVP with **y(x_{{0}}) = a and y′(x_{{0}}) = b** has exactly one solution, and it exists on all of I. Two conditions are needed because two constants appear. Physically: to predict motion you need a starting position and a starting velocity.

## superposition | Superposition
For the homogeneous equation L[y] = y″ + py′ + qy = 0, the operator L is linear: L[c_{{1}}y_{{1}} + c_{{2}}y_{{2}}] = c_{{1}}L[y_{{1}}] + c_{{2}}L[y_{{2}}]. So:

> **Superposition.** If y_{{1}} and y_{{2}} solve the homogeneous equation, so does every combination c_{{1}}y_{{1}} + c_{{2}}y_{{2}}.

This fails for nonlinear equations and for nonhomogeneous ones (the sum of two solutions of L[y] = f solves L[y] = 2f).

## independence | Linear independence and the general solution
Two solutions are **linearly independent** if neither is a constant multiple of the other. The central theorem:

> If y_{{1}}, y_{{2}} are linearly independent solutions of the homogeneous equation, then **every** solution is y = c_{{1}}y_{{1}} + c_{{2}}y_{{2}}.

So solving a homogeneous second-order linear equation means finding just two independent solutions. A pair like that is called a **fundamental set**.

## wronskian | The Wronskian
To test independence, compute the **Wronskian**

**W(y_{{1}}, y_{{2}}) = y_{{1}}y_{{2}}′ − y_{{1}}′y_{{2}}.**

For two solutions of the equation, W is either zero everywhere or never zero on I (Abel's theorem: W = Ce^{{−∫p dx}}). The solutions are independent exactly when W ≠ 0. The Wronskian is also what makes initial conditions solvable: c_{{1}} and c_{{2}} come from a 2×2 linear system whose determinant is W(x_{{0}}).

Example: y_{{1}} = e^{{x}}, y_{{2}} = e^{{−x}} both solve y″ − y = 0, and W = e^{{x}}(−e^{{−x}}) − e^{{x}}e^{{−x}} = −2 ≠ 0. So y = c_{{1}}e^{{x}} + c_{{2}}e^{{−x}} is the general solution, and so is c_{{1}} cosh x + c_{{2}} sinh x: different fundamental sets describe the same family.

## nonhom | Nonhomogeneous equations
If y_{{p}} is any one solution of L[y] = f, then every solution is

**y = y_{{p}} + c_{{1}}y_{{1}} + c_{{2}}y_{{2}},**

because the difference of two solutions of L[y] = f solves L[y] = 0. This is the second-order version of the y_{{p}} + Cy_{{h}} structure from first-order linear equations. Finding y_{{p}} is the subject of Unit 5.

## reduction | Reduction of order
If one solution y_{{1}} is known, a second one can be found by trying **y_{{2}} = v(x)y_{{1}}(x)**. Substituting into the equation, the terms with v cancel (because y_{{1}} is a solution), leaving a first-order equation for v′. The shortcut formula is

**y_{{2}} = y_{{1}} ∫ e^{{−∫p dx}} / y_{{1}}² dx.**

Example: x²y″ − 3xy′ + 4y = 0 has y_{{1}} = x² (check: 2x² − 6x² + 4x² = 0). In standard form p = −3/x, so e^{{−∫p}} = x³, and y_{{2}} = x² ∫ x³/x⁴ dx = x² ln x. General solution on x > 0: y = c_{{1}}x² + c_{{2}}x² ln x.
''', ex=[
 ('Show y₁ = cos 2x, y₂ = sin 2x are independent solutions of y″ + 4y = 0.', ['each solves it', 'W = cos 2x·2cos 2x − (−2sin 2x)sin 2x = 2', '**W ≠ 0, independent**']),
 ('Solve y″ − y = 0, y(0) = 3, y′(0) = 1.', ['y = c₁e^{x} + c₂e^{−x}', 'c₁ + c₂ = 3, c₁ − c₂ = 1', '**y = 2e^{x} + e^{−x}**']),
 ('Wronskian of e^{2x} and xe^{2x}.', ['e^{2x}(e^{2x} + 2xe^{2x}) − 2e^{2x}·xe^{2x}', '**e^{4x}**']),
 ('Are x and 2x a fundamental set for any equation?', ['W = x·2 − 1·2x = 0', '**no, they are dependent**']),
 ('y₁ = e^{x} solves y″ − 2y′ + y = 0. Find y₂ by reduction of order.', ['p = −2, e^{−∫p} = e^{2x}', 'y₂ = e^{x}∫e^{2x}/e^{2x} dx', '**y₂ = xe^{x}**']),
 ('y_p = 3 solves y″ + y = 3. General solution?', ['**y = 3 + c₁cos x + c₂sin x**']),
 ('On what interval is the solution of (x − 4)y″ + y = 0, y(1) = 0, y′(1) = 1 guaranteed?', ['q = 1/(x − 4)', '**(−∞, 4)**']),
], mistakes=[
 'Using superposition for a nonhomogeneous equation: y_{p1} + y_{p2} solves L[y] = 2f, not f.',
 'Reading p(x) from an equation not in standard form when using Abel or reduction of order.',
 'Concluding dependence from W = 0 at one point for functions that are not solutions of the same equation.',
 'Giving only one constant in the general solution of a second-order equation.',
], related=['constant-coefficient-equations', 'higher-order-linear-equations', 'variation-of-parameters'], fc=(
 'What is the Wronskian of two solutions, and what does it tell you?',
 '**W = y₁y₂′ − y₁′y₂**. For two solutions of the same linear equation it is either never zero or identically zero; they form a **fundamental set** (every solution is c₁y₁ + c₂y₂) exactly when W ≠ 0.'))

T['constant-coefficient-equations'] = dict(body=f'''
## guess | The exponential guess
For the equation with constant coefficients

**a y″ + b y′ + c y = 0,**

try y = e^{{rx}}. Then y′ = re^{{rx}} and y″ = r²e^{{rx}}, and the equation becomes e^{{rx}}(ar² + br + c) = 0. Since e^{{rx}} is never zero, e^{{rx}} is a solution exactly when r solves the **characteristic equation**

**ar² + br + c = 0.**

The differential equation has turned into a quadratic. Its discriminant b² − 4ac decides which of three cases you are in (Figure 1).

{F1}

## distinct | Case 1: two distinct real roots
If b² − 4ac > 0, the roots r_{{1}} ≠ r_{{2}} are real and

**y = c_{{1}}e^{{r_{{1}}x}} + c_{{2}}e^{{r_{{2}}x}}.**

Example: y″ + y′ − 6y = 0 has r² + r − 6 = (r + 3)(r − 2), so y = c_{{1}}e^{{2x}} + c_{{2}}e^{{−3x}}. With y(0) = 0 and y′(0) = 5: c_{{1}} + c_{{2}} = 0 and 2c_{{1}} − 3c_{{2}} = 5, so c_{{1}} = 1, c_{{2}} = −1.

## repeated | Case 2: a repeated root
If b² − 4ac = 0 there is one root r = −b/(2a), which gives only one exponential. The second solution is x e^{{rx}} (reduction of order produces it), and

**y = (c_{{1}} + c_{{2}}x)e^{{rx}}.**

Example: y″ − 6y′ + 9y = 0 has (r − 3)² = 0, so y = (c_{{1}} + c_{{2}}x)e^{{3x}}.

## complex | Case 3: complex roots
If b² − 4ac < 0 the roots are r = α ± iβ with α = −b/(2a) and β = √(4ac − b²)/(2a). Complex exponentials are handled with **Euler's formula**

**e^{{iθ}} = cos θ + i sin θ,**

so e^{{(α + iβ)x}} = e^{{αx}}(cos βx + i sin βx). For a real equation, the real and imaginary parts of a complex solution are both real solutions (Figure 2), so

**y = e^{{αx}}(c_{{1}} cos βx + c_{{2}} sin βx).**

{F2}

Example: y″ + 2y′ + 5y = 0 has r = −1 ± 2i, so y = e^{{−x}}(c_{{1}} cos 2x + c_{{2}} sin 2x): an oscillation with frequency 2 inside a decaying envelope e^{{−x}}.

## behavior | Reading behavior from the roots
The roots tell the long-term story before any constants are found:

- all roots with negative real part: every solution decays to 0;
- any root with positive real part: most solutions grow without bound;
- nonzero imaginary part: oscillation, with angular frequency β;
- purely imaginary roots ±iβ: steady oscillation that neither grows nor decays.

This is the foundation of stability analysis in engineering, where "the poles are in the left half-plane" means exactly that all roots have negative real parts.

## ivp | Fitting initial conditions
Always find the general solution first, then differentiate it, then substitute the two conditions. For the complex case at x = 0 the algebra is easy: y(0) = c_{{1}} and y′(0) = αc_{{1}} + βc_{{2}}.
''', ex=[
 ('Solve y″ − 5y′ + 6y = 0.', ['r² − 5r + 6 = 0, r = 2, 3', '**y = c₁e^{2x} + c₂e^{3x}**']),
 ('Solve y″ + 4y′ + 4y = 0, y(0) = 1, y′(0) = 0.', ['r = −2 (double)', 'y = (c₁ + c₂x)e^{−2x}, c₁ = 1, c₂ − 2 = 0', '**y = (1 + 2x)e^{−2x}**']),
 ('Solve y″ + 9y = 0, y(0) = 1, y′(0) = 6.', ['r = ±3i', '**y = cos 3x + 2 sin 3x**']),
 ('Solve y″ − 2y′ + 10y = 0.', ['r = 1 ± 3i', '**y = e^{x}(c₁cos 3x + c₂sin 3x)**']),
 ('Solve 2y″ + 7y′ + 3y = 0.', ['(2r + 1)(r + 3) = 0', '**y = c₁e^{−x/2} + c₂e^{−3x}**']),
 ('Solve y″ + 2y′ + 5y = 0, y(0) = 2, y′(0) = 0.', ['y = e^{−x}(c₁cos 2x + c₂sin 2x)', 'c₁ = 2, −2 + 2c₂ = 0', '**y = e^{−x}(2cos 2x + sin 2x)**']),
 ('Find an equation whose general solution is c₁e^{−x} + c₂e^{4x}.', ['(r + 1)(r − 4) = r² − 3r − 4', '**y″ − 3y′ − 4y = 0**']),
 ('For which k do all solutions of y″ + ky′ + 4y = 0 decay?', ['roots have negative real part iff k > 0', '**k > 0**']),
], mistakes=[
 'Writing e^{αx}cos βx + e^{αx}sin βx with only one constant.',
 'Using x e^{rx} when the roots are distinct; the factor x belongs only to repeated roots.',
 'Taking β as the whole imaginary root including i, or forgetting to divide by 2a.',
 'Applying initial conditions before differentiating the full general solution.',
], related=['theory-of-second-order-linear-equations', 'mechanical-vibrations', 'higher-order-linear-equations'], fc=(
 'Give the general solution of ay″ + by′ + cy = 0 in each case of the characteristic equation.',
 'Distinct real roots: **c₁e^{r₁x} + c₂e^{r₂x}**. Repeated root r: **(c₁ + c₂x)e^{rx}**. Complex roots α ± iβ: **e^{αx}(c₁cos βx + c₂sin βx)**.'))

T['higher-order-linear-equations'] = dict(body=f'''
## nth | nth-order linear equations
Everything in the second-order theory carries over to

**y^{{(n)}} + p_{{n−1}}(x)y^{{(n−1)}} + … + p_{{1}}(x)y′ + p_{{0}}(x)y = f(x).**

An IVP needs n conditions y(x_{{0}}), y′(x_{{0}}), …, y^{{(n−1)}}(x_{{0}}). The homogeneous equation has n linearly independent solutions y_{{1}}, …, y_{{n}}, every solution is a combination of them, and independence is tested with the n×n **Wronskian**, the determinant whose rows are the functions and their first n − 1 derivatives. The nonhomogeneous solution is still y_{{p}} plus the homogeneous general solution. Fourth-order equations appear in beam bending (EI y⁽⁴⁾ = load), and higher-order equations in control systems.

## constant | Constant coefficients
For a_{{n}}y^{{(n)}} + … + a_{{0}}y = 0, the guess e^{{rx}} again gives a characteristic polynomial a_{{n}}r^{{n}} + … + a_{{0}} = 0, now of degree n. Each root contributes solutions:

- a real root r of multiplicity k gives **e^{{rx}}, xe^{{rx}}, …, x^{{k−1}}e^{{rx}}**;
- a complex pair α ± iβ of multiplicity k gives **x^{{j}}e^{{αx}}cos βx and x^{{j}}e^{{αx}}sin βx** for j = 0, …, k − 1.

In all, exactly n solutions, and they are independent.

Example: y‴ − 3y″ + 3y′ − y = 0 has (r − 1)³ = 0, so y = (c_{{1}} + c_{{2}}x + c_{{3}}x²)e^{{x}}.

Example: y⁽⁴⁾ − y = 0 has r⁴ − 1 = (r − 1)(r + 1)(r² + 1), so y = c_{{1}}e^{{x}} + c_{{2}}e^{{−x}} + c_{{3}}cos x + c_{{4}}sin x.

## factoring | Finding the roots
Factoring a cubic or quartic is the hard part. Useful tools: the rational root theorem (try divisors of a_{{0}} over divisors of a_{{n}}), factoring by grouping, recognizing r⁴ − a⁴ or r³ ± a³, and treating r⁴ + br² + c as a quadratic in r². When you find one root, divide it out with synthetic division and continue with the smaller polynomial.

## euler-cauchy | Euler-Cauchy equations
The variable-coefficient equation

**ax²y″ + bxy′ + cy = 0** (x > 0)

has each derivative multiplied by the matching power of x, so the guess is a power: y = x^{{r}}. Then xy′ = rx^{{r}} and x²y″ = r(r − 1)x^{{r}}, giving the **indicial equation**

**ar(r − 1) + br + c = 0.**

The three cases mirror constant coefficients, with ln x playing the role of x:

- distinct real roots: y = c_{{1}}x^{{r_{{1}}}} + c_{{2}}x^{{r_{{2}}}};
- repeated root: y = (c_{{1}} + c_{{2}} ln x)x^{{r}};
- complex α ± iβ: y = x^{{α}}(c_{{1}} cos(β ln x) + c_{{2}} sin(β ln x)).

The substitution x = e^{{t}} turns an Euler-Cauchy equation into one with constant coefficients, which explains the parallel. Example: x²y″ − 2xy′ + 2y = 0 has r(r − 1) − 2r + 2 = r² − 3r + 2 = 0, r = 1, 2, so y = c_{{1}}x + c_{{2}}x².

## beams | An application: a loaded beam
A uniform beam of length L, clamped at both ends and carrying a uniform load w, satisfies EI y⁽⁴⁾ = w with y = y′ = 0 at both ends. Integrating four times gives y = wx²(L − x)²/(24EI) after the four conditions fix the four constants. The maximum deflection, at the center, is wL⁴/(384EI). Four conditions for a fourth-order equation, split between the two ends: a first taste of boundary value problems (Unit 11).
''', ex=[
 ('Solve y‴ − y′ = 0.', ['r³ − r = r(r − 1)(r + 1)', '**y = c₁ + c₂e^{x} + c₃e^{−x}**']),
 ('Solve y‴ + 4y′ = 0.', ['r(r² + 4) = 0', '**y = c₁ + c₂cos 2x + c₃sin 2x**']),
 ('Solve y⁽⁴⁾ + 2y″ + y = 0.', ['(r² + 1)² = 0, ±i double', '**y = (c₁ + c₂x)cos x + (c₃ + c₄x)sin x**']),
 ('Solve y‴ − 6y″ + 11y′ − 6y = 0.', ['r = 1 is a root; r³ − 6r² + 11r − 6 = (r − 1)(r − 2)(r − 3)', '**y = c₁e^{x} + c₂e^{2x} + c₃e^{3x}**']),
 ('Solve x²y″ + xy′ − 4y = 0, x > 0.', ['r(r − 1) + r − 4 = r² − 4', '**y = c₁x² + c₂x^{−2}**']),
 ('Solve x²y″ − 3xy′ + 4y = 0.', ['r² − 4r + 4 = 0, r = 2', '**y = (c₁ + c₂ln x)x²**']),
 ('Solve x²y″ + xy′ + 9y = 0.', ['r² + 9 = 0', '**y = c₁cos(3 ln x) + c₂sin(3 ln x)**']),
], mistakes=[
 'Giving fewer than n constants for an nth-order equation.',
 'Forgetting the extra x factors for repeated roots of higher multiplicity (x² e^{rx} for a triple root).',
 'Using r² + br + c for an Euler-Cauchy equation instead of r(r − 1) + br + c.',
 'Writing x^{α}cos(βx) instead of x^{α}cos(β ln x) in the complex Euler-Cauchy case.',
], related=['constant-coefficient-equations', 'theory-of-second-order-linear-equations', 'singular-points-and-the-frobenius-method'], fc=(
 'What is the indicial equation of the Euler-Cauchy equation ax²y″ + bxy′ + cy = 0, and why is the guess y = xʳ?',
 'Each derivative is multiplied by the matching power of x, so **y = xʳ** keeps every term a multiple of xʳ. Substituting gives **ar(r − 1) + br + c = 0**.'))

U = dict(
 overview='Lebl Chapter 2.1 to 2.3. The theory of linear equations (superposition, independence, the Wronskian, the y_p + y_h structure) and the method that solves every homogeneous equation with constant coefficients: the characteristic equation, with its three cases of real, repeated and complex roots. Euler-Cauchy equations follow the same pattern with powers of x.',
 through='''**Linear theory says how many solutions to look for.** A homogeneous nth-order linear equation needs exactly n independent solutions; the Wronskian checks independence, and every solution is their combination.

**Constant coefficients turn calculus into algebra.** The guess e^{rx} reduces the equation to a polynomial; each root, with its multiplicity, contributes solutions, and complex roots bring sines and cosines through Euler\u2019s formula.

**The roots predict the behavior.** Negative real parts mean decay, positive mean growth, imaginary parts mean oscillation. Unit 5 turns that into the physics of vibration.''',
 formulas=[
  ('W = y₁y₂′ − y₁′y₂', 'Wronskian; W ≠ 0 means a fundamental set', 'theory-of-second-order-linear-equations'),
  ('y = y_p + c₁y₁ + c₂y₂', 'general solution of a nonhomogeneous linear equation', 'theory-of-second-order-linear-equations'),
  ('y₂ = y₁∫e^{−∫p}/y₁² dx', 'reduction of order', 'theory-of-second-order-linear-equations'),
  ('ar² + br + c = 0', 'characteristic equation of ay″ + by′ + cy = 0', 'constant-coefficient-equations'),
  ('(c₁ + c₂x)e^{rx}', 'repeated root', 'constant-coefficient-equations'),
  ('e^{αx}(c₁cos βx + c₂sin βx)', 'complex roots α ± iβ', 'constant-coefficient-equations'),
  ('e^{iθ} = cos θ + i sin θ', "Euler's formula", 'constant-coefficient-equations'),
  ('ar(r − 1) + br + c = 0', 'Euler-Cauchy ax²y″ + bxy′ + cy = 0, y = xʳ', 'higher-order-linear-equations'),
 ],
 glossary=[
  ('Superposition principle', 'Any linear combination of solutions of a homogeneous linear equation is again a solution.', 'theory-of-second-order-linear-equations'),
  ('Linearly independent', 'Functions none of which is a combination of the others; for two functions, neither is a constant multiple of the other.', 'theory-of-second-order-linear-equations'),
  ('Fundamental set', 'n linearly independent solutions of an nth-order homogeneous linear equation.', 'theory-of-second-order-linear-equations'),
  ('Wronskian', 'The determinant of the functions and their derivatives; nonzero exactly when solutions are independent.', 'theory-of-second-order-linear-equations'),
  ('Reduction of order', 'Finding a second solution as y₂ = v y₁ from a known solution y₁.', 'theory-of-second-order-linear-equations'),
  ('Characteristic equation', 'The polynomial equation for r obtained by substituting e^{rx} into a constant-coefficient linear equation.', 'constant-coefficient-equations'),
  ("Euler's formula", 'e^{iθ} = cos θ + i sin θ, which converts complex exponentials into sines and cosines.', 'constant-coefficient-equations'),
  ('Euler-Cauchy equation', 'ax²y″ + bxy′ + cy = 0, solved with y = xʳ.', 'higher-order-linear-equations'),
  ('Multiplicity', 'The number of times a root is repeated; a root of multiplicity k contributes k solutions with factors 1, x, …, x^{k−1}.', 'higher-order-linear-equations'),
 ],
 deck=[
  ('Why do the real and imaginary parts of a complex solution of a real linear equation solve it?', 'If L[u + iv] = 0 with L having real coefficients, then **L[u] + iL[v] = 0**, and a complex number is zero only when its real and imaginary parts are both zero.', 'constant-coefficient-equations'),
  ('What does the characteristic equation tell you about long-term behavior?', 'If **every root has negative real part**, all solutions decay; any root with positive real part gives growth; imaginary parts give oscillation at frequency β.', 'constant-coefficient-equations'),
 ],
 bank=[
  ('theory-of-second-order-linear-equations', 'Linear theory', [
    ('Wronskian of e^{x} and e^{3x}.', ['e^{x}·3e^{3x} − e^{x}e^{3x}', '**2e^{4x}**']),
    ('y₁ = x solves x²y″ − xy′ + y = 0. Find y₂.', ['p = −1/x, e^{−∫p} = x', 'y₂ = x∫x/x² dx', '**y₂ = x ln x**']),
  ]),
  ('constant-coefficient-equations', 'Constant coefficients', [
    ('Solve y″ + 6y′ + 13y = 0, y(0) = 1, y′(0) = 1.', ['r = −3 ± 2i', 'c₁ = 1, −3 + 2c₂ = 1', '**y = e^{−3x}(cos 2x + 2sin 2x)**']),
    ('Solve y″ − 4y = 0, y(0) = 0, y′(0) = 4.', ['c₁ + c₂ = 0, 2c₁ − 2c₂ = 4', '**y = e^{2x} − e^{−2x} = 2sinh 2x**']),
    ('Solve 4y″ + 4y′ + y = 0.', ['(2r + 1)² = 0', '**y = (c₁ + c₂x)e^{−x/2}**']),
  ]),
  ('higher-order-linear-equations', 'Higher order and Euler-Cauchy', [
    ('Solve y‴ + y″ = 0.', ['r²(r + 1) = 0', '**y = c₁ + c₂x + c₃e^{−x}**']),
    ('Solve x²y″ + 5xy′ + 4y = 0.', ['r² + 4r + 4 = 0, r = −2', '**y = (c₁ + c₂ln x)/x²**']),
    ('Solve y⁽⁴⁾ − 16y = 0.', ['(r² − 4)(r² + 4)', '**y = c₁e^{2x} + c₂e^{−2x} + c₃cos 2x + c₄sin 2x**']),
  ]),
 ],
 guide='''Unit 4 is the core of the second half of most courses. The theory topic explains why two solutions are enough; the other two find them.

1) **Theory of Second-Order Linear Equations.** Existence, superposition, independence, Wronskian, y_p + y_h, reduction of order.
2) **Constant Coefficient Equations.** The characteristic equation and its three cases, Euler\u2019s formula.
3) **Higher Order Linear Equations.** nth-order equations, multiplicity, Euler-Cauchy equations.

**What to be able to do when you finish.** Solve any homogeneous constant-coefficient equation and fit initial conditions; test independence with the Wronskian; solve Euler-Cauchy equations; predict decay, growth or oscillation from the roots.''',
 fc=('Why is solving a homogeneous second-order linear equation the same as finding two solutions?', 'Because of **superposition** and the **uniqueness theorem**: two independent solutions (W ≠ 0) can be combined to match any y(x₀), y′(x₀), so **c₁y₁ + c₂y₂ is every solution**.'),
)
