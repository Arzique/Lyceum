# builds pc2.json: long-form "in depth" sections for Euler, Pre-Calculus unit 2 (Polynomial and Rational Functions). Run from this folder.
import json, math
from pc_helpers import *

T = {}

# ============ Topic 1: power functions and quadratic models ============
def pan(ox, oy, title, fs, xr, yr, labs):
    p = Plot(ox, oy, 128, 100, xr, yr, grid=False)
    for (f, x0, x1, cls) in fs:
        p.curve(f, x0, x1, 120, cls)
    for (x, y, tx_, anc) in labs:
        p.tx(x, y, tx_, 'sm', anc)
    p.txt(ox + 64, oy + 118, title, 'ti')
    return p.s
s = pan(14, 24, 'even powers', [(lambda x: x ** 2, -2, 2, 'c1'), (lambda x: x ** 4, -1.45, 1.45, 'c2')], (-2, 2), (-1, 4), [(1.3, 3.2, 'x²', 'start'), (0.78, 3.6, 'x⁴', 'end')])
s += pan(170, 24, 'odd powers', [(lambda x: x ** 3, -1.6, 1.6, 'c1'), (lambda x: x ** 5, -1.3, 1.3, 'c2')], (-2, 2), (-4, 4), [(1.45, 3.4, 'x³', 'end'), (1.3, -2.9, 'x⁵', 'start')])
s += pan(326, 24, 'roots', [(lambda x: math.sqrt(x), 0, 4, 'c1'), (lambda x: x ** (1 / 3), 0, 4, 'c2')], (-0.3, 4), (-0.3, 2), [(3.3, 1.55, '√x', 'end'), (3.6, 1.3, '∛x', 'start')])
s += pan(482, 24, 'reciprocals', [(lambda x: 1 / x, 0.25, 4, 'c1'), (lambda x: 1 / x, -4, -0.25, 'c1'), (lambda x: 1 / x ** 2, 0.45, 4, 'c2'), (lambda x: 1 / x ** 2, -4, -0.45, 'c2')], (-4, 4), (-4, 4), [(3.3, 1.7, '1/x', 'end'), (-3.3, 1.2, '1/x²', 'start')])
s += '<text class="tx" x="320" y="170" text-anchor="middle">Exponent sign decides whether the graph passes through the origin; parity decides the symmetry.</text>'
s += '<text class="tx" x="320" y="190" text-anchor="middle">Fractional exponents are roots: a larger denominator makes the curve flatter near 0 and slower to rise.</text>'
f1a = fig(s, 640, 206, 'Four families of power functions', '<b>Figure 1.</b> The power function family f(x) = x<sup>a</sup>. Even integer powers are U-shaped and symmetric about the y axis; odd powers are S-shaped and symmetric about the origin; roots start at the origin and flatten out; negative powers hug both axes.')
p = Plot(50, 20, 250, 190, (-1, 7), (-6, 12), xt=[0, 2, 4, 6], yt=[-4, 0, 4, 8, 12])
q = lambda x: -(x - 3) ** 2 + 9
p.curve(q, -0.3, 6.3, 120, 'c1').pt(3, 9, 'dt2').pt(0, 0, 'dt').pt(6, 0, 'dt').line(3, -6, 3, 12, 'gh')
p.tx(3.2, 10.3, 'vertex (3, 9)', 'sm', 'start').tx(3.1, -4.6, 'axis x = 3', 'sm', 'start').tx(0.1, -1.6, 'zeros 0 and 6', 'sm', 'start')
s = p.s + '<text class="ti" x="330" y="46">Reading a parabola</text><text class="tx" x="330" y="72">f(x) = a(x − h)² + k</text><text class="tx" x="330" y="94">• vertex (h, k), axis x = h</text><text class="tx" x="330" y="116">• a &gt; 0 opens up (minimum), a &lt; 0 down (maximum)</text><text class="tx" x="330" y="138">• |a| large: narrow; |a| small: wide</text><text class="tx" x="330" y="160">• zeros: solve a(x − h)² = −k</text><text class="tx" x="330" y="190">Here f(x) = −(x − 3)² + 9, a = −1, so the vertex is a maximum.</text>'
f1b = fig(s, 740, 232, 'A downward parabola in vertex form', '<b>Figure 2.</b> Vertex form puts the vertex and the axis of symmetry in plain view. This parabola opens downward, so its vertex is the highest point and the function has a maximum value of 9.')
T['pc:power-functions-and-quadratic-models'] = f'''
<h2 id="deep-power">Power functions as one family</h2>
<p>A <b>power function</b> has the form f(x) = k·x<sup>a</sup>: a constant multiple of x raised to a fixed exponent. It looks like several different topics, but it is really one idea. When a = 1 you get a line through the origin, a = 2 a parabola, a = 3 a cubic, a = 1/2 a square root and a = −1 the reciprocal. The shape is controlled by two features of the exponent: its <b>sign</b> and its <b>parity</b> (whether an integer exponent is even or odd).</p>
<p>If a is positive the curve passes through the origin. If a is negative it never touches either axis, because 0 raised to a negative power is undefined and large inputs give outputs close to 0; the axes become asymptotes. For integer exponents, an <b>even</b> exponent gives f(−x) = f(x), so the graph is symmetric about the y axis; an <b>odd</b> exponent gives f(−x) = −f(x), symmetric about the origin. A fractional exponent p/q means a root, and its domain depends on the root: even roots (such as x<sup>1/2</sup>) need x ≥ 0, odd roots (such as x<sup>1/3</sup>) work for every real x.</p>
{f1a}
<p>Larger exponents hug the x axis more tightly between −1 and 1 and rise more steeply outside it: x⁴ is flatter than x² near the origin and steeper beyond |x| = 1. This is why polynomial end behavior is controlled by the highest power, which we will use in the next topic.</p>
<h2 id="deep-variation">Variation: power functions in the real world</h2>
<p>Many physical relationships are power functions. Say y is <b>directly proportional</b> to x<sup>n</sup> when y = kx<sup>n</sup> (the area of a circle is πr², so area varies directly as the square of the radius) and <b>inversely proportional</b> when y = k/x<sup>n</sup> (the brightness of a lamp falls as 1/d², the inverse square law). The constant k is found from one data point; after that the model predicts everything else. A useful check: if x is multiplied by a factor c, then y is multiplied by c<sup>a</sup>. Doubling the radius of a sphere multiplies its volume by 2³ = 8; doubling the distance from a lamp divides the brightness by 2² = 4.</p>
<h2 id="deep-quad">Quadratic functions and their models</h2>
<p>A quadratic function f(x) = ax² + bx + c has a parabola for its graph. The most useful way to write it is <b>vertex form</b>, f(x) = a(x − h)² + k, because the vertex (h, k) and the axis of symmetry x = h are visible at a glance (Figure 2). To get there from standard form, complete the square, or use the vertex formula: h = −b/(2a), then k = f(h).</p>
{f1b}
<p><b>Completing the square</b> on 2x² − 12x + 7: factor the leading coefficient from the first two terms, 2(x² − 6x) + 7; add and subtract the square of half the coefficient, 2(x² − 6x + 9 − 9) + 7 = 2(x − 3)² − 18 + 7 = 2(x − 3)² − 11. So the vertex is (3, −11), opening up, and the minimum value is −11.</p>
<p>The vertex is why quadratics are the natural models for <b>optimization</b>: the highest or lowest value of a quadratic is at its vertex. A ball thrown upward has height h(t) = −4.9t² + v₀t + h₀ in meters; its maximum height is the vertex. A rectangle with fixed perimeter has area x(P/2 − x), a downward parabola in x, so its maximum is at the vertex. Always finish a modeling problem by answering the question that was asked: the maximum <i>value</i> is k, the input that produces it is h, and the two are not the same number.</p>
<h2 id="deep-examples2a">More worked examples</h2>
<p><b>A. Fencing.</b> A farmer has 120 m of fence and a straight river on one side, so only three sides need fence. What dimensions enclose the largest area?</p>
<p>Let x be the length of each of the two sides perpendicular to the river. The side along the river is 120 − 2x, so A(x) = x(120 − 2x) = −2x² + 120x. The vertex is at x = −120/(2·(−2)) = 30 m, giving a river side of 120 − 60 = 60 m and a maximum area of A(30) = 30·60 = <b>1800 m²</b>. Domain check: 0 &lt; x &lt; 60, and 30 is inside.</p>
<p><b>B. A thrown ball.</b> A ball is thrown upward from 2 m at 19.6 m/s: h(t) = −4.9t² + 19.6t + 2. Find the maximum height and when the ball lands.</p>
<p>Vertex at t = −19.6/(2(−4.9)) = 2 s, where h(2) = −19.6 + 39.2 + 2 = <b>21.6 m</b>. It lands when h = 0: 4.9t² − 19.6t − 2 = 0, t = (19.6 + √(384.16 + 39.2))/9.8 = (19.6 + 20.58)/9.8 ≈ <b>4.10 s</b> (the negative root is rejected).</p>
<p><b>C. Inverse square.</b> The intensity of a light source is 50 W/m² at 2 m. What is it at 5 m?</p>
<p>I = k/d², so k = I·d² = 50·4 = 200. At 5 m, I = 200/25 = <b>8 W/m²</b>. Check with the scaling rule: the distance is multiplied by 2.5, so the intensity is divided by 2.5² = 6.25, and 50/6.25 = 8.</p>
<p><b>D. Which power?</b> A data table gives y = 3 at x = 1, y = 24 at x = 2. Find the power function y = kx<sup>a</sup>.</p>
<p>x = 1 gives k = 3. Then 24 = 3·2<sup>a</sup>, so 2<sup>a</sup> = 8 and a = 3. The model is y = 3x³.</p>
'''

# ============ Topic 2: graphs of higher-degree polynomials ============
def endpan(ox, oy, f, title, note):
    p = Plot(ox, oy, 140, 100, (-2, 2), (-5, 5), grid=False)
    p.curve(f, -2, 2, 120, 'c1')
    p.txt(ox + 70, oy + 118, title, 'ti').txt(ox + 70, oy + 133, note, 'sm')
    return p.s
s = endpan(10, 20, lambda x: 0.8 * x ** 4 - 1.2 * x ** 2, 'even degree, a &gt; 0', 'both ends up')
s += endpan(170, 20, lambda x: -0.7 * x ** 4 + 1.0 * x ** 2 + 1, 'even degree, a &lt; 0', 'both ends down')
s += endpan(330, 20, lambda x: 0.7 * x ** 3 - 0.2 * x, 'odd degree, a &gt; 0', 'left down, right up')
s += endpan(490, 20, lambda x: -0.7 * x ** 3 + 0.3 * x, 'odd degree, a &lt; 0', 'left up, right down')
f2a = fig(s, 640, 170, 'End behavior of polynomials by degree and leading coefficient', '<b>Figure 3.</b> The leading term decides the ends. Even degree: both ends go the same way (up if the leading coefficient is positive). Odd degree: the ends go opposite ways (right end up if the leading coefficient is positive).')
P = lambda x: (x + 2) * (x - 1) ** 2 * (x - 3) / 4.0
p = Plot(40, 16, 380, 200, (-3.2, 4.2), (-6, 8), xt=[-3, -2, -1, 0, 1, 2, 3, 4], yt=[-6, -3, 0, 3, 6])
p.curve(P, -3.1, 4.05, 200, 'c1').pt(-2, 0, 'dt2').pt(1, 0, 'dt2').pt(3, 0, 'dt2').pt(0, P(0), 'dt')
p.tx(-1.3, 1.0, 'crosses', 'sm', 'middle').tx(1, 1.2, 'touches', 'sm', 'middle').tx(2.1, 1.0, 'crosses', 'sm', 'middle').tx(0.25, -2.6, 'y-int', 'sm', 'start')
s = p.s + '<text class="ti" x="445" y="40">f(x) = ¼(x + 2)(x − 1)²(x − 3)</text><text class="tx" x="445" y="68">Degree 4, leading coefficient ¼ &gt; 0</text><text class="tx" x="445" y="88">→ both ends up.</text><text class="tx" x="445" y="116">Zeros: −2 (mult. 1), 1 (mult. 2), 3 (mult. 1)</text><text class="tx" x="445" y="136">Odd multiplicity: crosses the axis.</text><text class="tx" x="445" y="156">Even multiplicity: touches and turns.</text><text class="tx" x="445" y="184">At most 3 turning points (degree − 1).</text>'
f2b = fig(s, 740, 245, 'Sketch of a quartic with a double zero', '<b>Figure 4.</b> A degree-4 polynomial sketched from its factored form. The double zero at x = 1 touches the axis and turns around instead of crossing.')
T['pc:graphs-of-higher-degree-polynomials'] = f'''
<h2 id="deep-poly">What a polynomial graph can look like</h2>
<p>A <b>polynomial</b> function has the form f(x) = aₙxⁿ + aₙ₋₁xⁿ⁻¹ + … + a₁x + a₀, with n a nonnegative integer and aₙ ≠ 0. The number n is the <b>degree</b>, aₙ is the <b>leading coefficient</b> and aₙxⁿ is the <b>leading term</b>. Polynomial graphs are always smooth (no corners) and continuous (no breaks, holes or jumps), and they have no asymptotes. That already rules out a great many shapes and is why sketching one is mostly a matter of putting a few key facts in the right order.</p>
<h2 id="deep-end">End behavior: the leading term wins</h2>
<p>For a very large input |x|, the highest power dominates everything else. For f(x) = x³ − 50x + 100, at x = 1000 the value is about 10⁹ − 50 000 + 100: the leading term is essentially all of it. So as x grows without bound, the polynomial behaves like its leading term, and its end behavior depends only on the degree and the sign of the leading coefficient:</p>
{f2a}
<p>The rule written out: an <b>even</b>-degree polynomial has both ends in the same direction (up if aₙ &gt; 0, down if aₙ &lt; 0), like the parabola. An <b>odd</b>-degree polynomial has the ends in opposite directions: for aₙ &gt; 0 it falls to the left and rises to the right, like x³, and the reverse for aₙ &lt; 0. In notation, as x → +∞ we write f(x) → +∞ or −∞, and similarly for x → −∞. Calculus will make this precise with limits.</p>
<h2 id="deep-zeros">Zeros, multiplicity and sketching</h2>
<p>The zeros of f are the x values where f(x) = 0, the x-intercepts of the graph. If (x − c)<sup>m</sup> is the highest power of (x − c) dividing f(x), then c is a zero of <b>multiplicity m</b>. The multiplicity tells you what the graph does there:</p>
<ul>
<li><b>Odd multiplicity</b> (1, 3, …): the graph <b>crosses</b> the axis. With multiplicity 1 it crosses at a normal slope; with multiplicity 3 it crosses while flattening, like x³ at the origin.</li>
<li><b>Even multiplicity</b> (2, 4, …): the graph <b>touches</b> the axis and turns back, like a parabola at its vertex.</li>
</ul>
{f2b}
<p>A <b>turning point</b> is a place where the graph changes from rising to falling or vice versa. A polynomial of degree n has <b>at most n − 1</b> turning points and <b>at most n</b> real zeros. A cubic can have 0 or 2 turning points; a quartic 1 or 3.</p>
<p><b>To sketch a polynomial from its factored form:</b> (1) find the degree and leading coefficient and draw the end arrows; (2) mark each zero and note its multiplicity; (3) find the y-intercept f(0); (4) connect: start from the left end, cross or touch at each zero as its multiplicity says, and finish at the right end; (5) check that the number of turning points is at most n − 1. You do not need exact heights between zeros, only the sign pattern and the general shape; a few test values refine it.</p>
<h2 id="deep-ivt">The Intermediate Value Theorem</h2>
<p>Because polynomials are continuous, if f(a) and f(b) have opposite signs then the graph must cross the x axis somewhere between a and b: there is at least one zero in (a, b). This is the <b>intermediate value theorem</b> (IVT). It does not tell you where the zero is, but it traps it in an interval, and halving the interval repeatedly (the bisection method) homes in on it.</p>
<h2 id="deep-examples2b">More worked examples</h2>
<p><b>A.</b> Describe the end behavior of f(x) = −2x³ + 5x² − x + 7.</p>
<p>Degree 3 is odd and the leading coefficient −2 is negative, so the graph rises on the left and falls on the right: f(x) → +∞ as x → −∞ and f(x) → −∞ as x → +∞.</p>
<p><b>B.</b> Find the zeros of x³ − 4x and sketch the graph.</p>
<p>Factor: x(x − 2)(x + 2), so the zeros are −2, 0 and 2, each of multiplicity 1: the graph crosses at each. Odd degree with a positive leading coefficient: from lower left, it crosses −2, turns, crosses 0, turns, crosses 2 and goes to upper right. Two turning points, the maximum for a cubic.</p>
<p><b>C.</b> Sketch f(x) = (x + 3)(x − 1)².</p>
<p>Degree 3, leading coefficient positive: falls left, rises right. Zero at −3 (crosses) and at 1 (multiplicity 2, touches). The y-intercept is f(0) = 3(1) = 3. So the graph comes up from below, crosses at −3, rises to a peak, comes down to touch the axis at 1, and rises again.</p>
<p><b>D.</b> Show that f(x) = x³ − x − 1 has a real zero between 1 and 2.</p>
<p>f(1) = 1 − 1 − 1 = −1 &lt; 0 and f(2) = 8 − 2 − 1 = 5 &gt; 0. The values have opposite signs and f is continuous, so by the IVT there is a zero in (1, 2). Testing the midpoint, f(1.5) = 3.375 − 1.5 − 1 = 0.875 &gt; 0, so the zero is in (1, 1.5); the zero is about 1.325.</p>
'''

# ============ Topic 3: real zeros and the division algorithm ============
s = '<rect class="bx" x="20" y="18" width="330" height="170" rx="8"/>'
s += '<text class="ti" x="34" y="42">Synthetic division of x³ − 6x² + 11x − 6 by x − 1</text>'
s += '<text class="tx" x="40" y="74">c = 1</text><text class="tx" x="110" y="74">│</text><text class="tx" x="140" y="74">1</text><text class="tx" x="190" y="74">−6</text><text class="tx" x="240" y="74">11</text><text class="tx" x="290" y="74">−6</text>'
s += '<text class="sm" x="40" y="102">bring down, multiply, add</text><text class="tx" x="190" y="102">1</text><text class="tx" x="240" y="102">−5</text><text class="tx" x="290" y="102">6</text>'
s += '<line class="ax" x1="130" y1="112" x2="320" y2="112"/>'
s += '<text class="tx" x="140" y="134">1</text><text class="tx" x="190" y="134">−5</text><text class="tx" x="240" y="134">6</text><text class="tx" x="290" y="134">0</text>'
s += '<text class="sm" x="140" y="156">x²</text><text class="sm" x="190" y="156">x</text><text class="sm" x="240" y="156">const.</text><text class="sm" x="290" y="156">remainder</text>'
s += '<text class="tx" x="34" y="178">Quotient x² − 5x + 6, remainder 0, so x − 1 is a factor.</text>'
s += '<text class="ti" x="380" y="42">Reading the bottom row</text><text class="tx" x="380" y="70">• Last number: the remainder = P(c)</text><text class="tx" x="380" y="92">• The others: coefficients of the quotient,</text><text class="tx" x="380" y="110">  one degree lower than P</text><text class="tx" x="380" y="138">• Remainder 0 ⟺ c is a zero ⟺ x − c</text><text class="tx" x="380" y="156">  is a factor</text><text class="sm" x="380" y="184">Always put 0 for a missing power of x.</text>'
f3a = fig(s, 640, 206, 'Synthetic division laid out as a table', '<b>Figure 5.</b> Synthetic division of x³ − 6x² + 11x − 6 by x − 1. Write the coefficients, bring down the first one, then repeatedly multiply by c and add. The bottom row is the quotient followed by the remainder.')
Pz = lambda x: 2 * x ** 3 + x ** 2 - 13 * x + 6
p = Plot(40, 16, 330, 200, (-4.2, 3.2), (-20, 40), xt=[-4, -3, -2, -1, 0, 1, 2, 3], yt=[-20, 0, 20, 40])
p.curve(Pz, -4.1, 3.1, 150, 'c1').pt(-3, 0, 'dt2').pt(0.5, 0, 'dt2').pt(2, 0, 'dt2').pt(0, 6, 'dt')
p.tx(-3, 7, '−3', 'sm', 'middle').tx(0.5, 7, '1/2', 'sm', 'middle').tx(2, 7, '2', 'sm', 'middle')
s = p.s + '<text class="ti" x="395" y="40">P(x) = 2x³ + x² − 13x + 6</text><text class="tx" x="395" y="68">Candidates p/q: p | 6, q | 2:</text><text class="tx" x="395" y="88">±1, ±2, ±3, ±6, ±½, ±3/2</text><text class="tx" x="395" y="116">P(2) = 0 ✓ → divide by x − 2</text><text class="tx" x="395" y="138">Quotient 2x² + 5x − 3 = (2x − 1)(x + 3)</text><text class="tx" x="395" y="166">Zeros: 2, ½, −3 (all rational)</text>'
f3b = fig(s, 700, 245, 'A cubic with three rational zeros', '<b>Figure 6.</b> The rational zeros theorem produces a list of candidates; testing the likely ones with synthetic division finds a zero, and the quotient is a quadratic that factors the rest.')
T['pc:real-zeros-and-the-division-algorithm'] = f'''
<h2 id="deep-division">Dividing polynomials</h2>
<p>Dividing polynomials works like long division of whole numbers. The result is a statement you can always check by multiplying out: <b>P(x) = D(x)·Q(x) + R(x)</b>, where P is the dividend, D the divisor, Q the quotient and R the remainder, and the degree of R is less than the degree of D. When the divisor is linear, the remainder is just a number. In <b>long division</b> you repeatedly divide the leading term of what remains by the leading term of the divisor, multiply back, subtract and bring down the next term. Insert a zero coefficient for any missing power so the columns line up.</p>
<p>When the divisor has the form x − c, a shortcut called <b>synthetic division</b> does the same work with only the coefficients (Figure 5). It uses c, so dividing by x + 3 means c = −3. Write the coefficients of P (with zeros for missing terms), bring down the first, then multiply by c and add, column by column. The final number is the remainder; the others are the coefficients of the quotient.</p>
{f3a}
<h2 id="deep-theorems">The remainder and factor theorems</h2>
<p>Dividing P(x) by x − c gives P(x) = (x − c)Q(x) + R, and substituting x = c shows R = P(c). That is the <b>remainder theorem</b>: the remainder on dividing by x − c equals P(c). It means synthetic division is also the fastest way to evaluate a polynomial. The <b>factor theorem</b> follows: x − c is a factor of P exactly when P(c) = 0. So four statements say the same thing: c is a zero of P; x − c is a factor; (c, 0) is an x-intercept of the graph; the remainder is 0.</p>
<h2 id="deep-rational">Finding rational zeros</h2>
<p>Finding zeros of a high-degree polynomial is hard in general, but when the coefficients are integers the <b>rational zeros theorem</b> narrows the search to a finite list: any rational zero p/q in lowest terms has p dividing the constant term a₀ and q dividing the leading coefficient aₙ. List all candidates ±p/q, then test the likely ones with synthetic division. Each time you find a zero, the quotient has lower degree, so the remaining problem shrinks. Once the quotient is quadratic, finish with factoring or the quadratic formula.</p>
{f3b}
<h2 id="deep-bounds">Upper and lower bounds</h2>
<p>A number is an <b>upper bound</b> for the real zeros if no zero is larger, and a <b>lower bound</b> if none is smaller. Synthetic division can certify both. If c &gt; 0 and every number in the bottom row is nonnegative, then c is an upper bound. If c &lt; 0 and the numbers in the bottom row alternate in sign (zeros count as either sign), then c is a lower bound. These tests let you discard candidates outside the bounds without checking them one by one.</p>
<h2 id="deep-examples3">More worked examples</h2>
<p><b>A. Remainder theorem.</b> Find the remainder when P(x) = x⁴ − 3x² + 2x − 5 is divided by x − 2.</p>
<p>Synthetic division with c = 2 on the coefficients 1, 0, −3, 2, −5: bring down 1; 2·1 = 2, add to 0 gives 2; 2·2 = 4, add to −3 gives 1; 2·1 = 2, add to 2 gives 4; 2·4 = 8, add to −5 gives 3. The remainder is <b>3</b>, which equals P(2) = 16 − 12 + 4 − 5 = 3. The quotient is x³ + 2x² + x + 4.</p>
<p><b>B. Solving a cubic.</b> Solve 2x³ + x² − 13x + 6 = 0.</p>
<p>Candidates: p divides 6 and q divides 2, so ±1, ±2, ±3, ±6, ±1/2, ±3/2. Test x = 2: 16 + 4 − 26 + 6 = 0 ✓. Synthetic division by x − 2 on 2, 1, −13, 6: 2, 5, −3, 0. The quotient is 2x² + 5x − 3 = (2x − 1)(x + 3). The zeros are <b>2, 1/2 and −3</b>.</p>
<p><b>C. Bounds.</b> Show that 4 is an upper bound and −3 a lower bound for the zeros of x³ − 3x² − 4x + 12.</p>
<p>With c = 4: bring down 1; 4 + (−3) = 1; 4 + (−4) = 0; 0 + 12 = 12. The bottom row 1, 1, 0, 12 has no negatives, so 4 is an upper bound. With c = −3: 1; −3 + (−3) = −6; 18 + (−4) = 14; −42 + 12 = −30. The signs +, −, +, − alternate, so −3 is a lower bound. All real zeros lie in [−3, 4]; in fact they are −2, 2 and 3.</p>
<p><b>D. Factor completely.</b> Given that x = 1 is a zero of x³ − 6x² + 11x − 6, factor it.</p>
<p>From Figure 5 the quotient is x² − 5x + 6 = (x − 2)(x − 3), so the polynomial is (x − 1)(x − 2)(x − 3).</p>
'''

# ============ Topic 4: complex numbers and linear factorization ============
O = (160, 120)
sc = 36
s = '<line class="ax" x1="30" y1="120" x2="320" y2="120"/><line class="ax" x1="160" y1="20" x2="160" y2="215"/><text class="sm" x="322" y="116">real</text><text class="sm" x="166" y="18">imaginary</text>'
for k in (-4, -2, 2, 4):
    s += '<line class="gr" x1="%d" y1="116" x2="%d" y2="124"/><text class="sm" x="%d" y="136" text-anchor="middle">%d</text>' % (O[0] + 30 * k, O[0] + 30 * k, O[0] + 30 * k, k)
z = (3, 2)
Zx, Zy = O[0] + z[0] * 30, O[1] - z[1] * 30
s += arrow(O[0], O[1], Zx, Zy, 'arr') + '<circle class="dt" cx="%d" cy="%d" r="4.5"/><text class="tx" x="%d" y="%d">3 + 2i</text>' % (Zx, Zy, Zx + 8, Zy - 6)
s += '<line class="gh" x1="%d" y1="%d" x2="%d" y2="%d"/><line class="gh" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (Zx, Zy, Zx, O[1], Zx, O[1], Zx, O[1] + 60)
s += arrow(O[0], O[1], Zx, O[1] + 60, 'arr') + '<circle class="dt2" cx="%d" cy="%d" r="4.5"/><text class="tx" x="%d" y="%d" text-anchor="end">3 − 2i (conjugate)</text>' % (Zx, O[1] + 60, Zx - 10, O[1] + 84)
s += '<text class="sm" x="%d" y="%d">|z| = √(3² + 2²) = √13</text>' % (40, 36)
s += '<text class="ti" x="360" y="40">The complex plane</text><text class="tx" x="360" y="68">a + bi sits at the point (a, b)</text><text class="tx" x="360" y="96">Conjugate: change the sign of b,</text><text class="tx" x="360" y="114">a reflection over the real axis</text><text class="tx" x="360" y="142">z · z̄ = a² + b² (always real, ≥ 0)</text><text class="tx" x="360" y="170">Use it to divide: multiply top and</text><text class="tx" x="360" y="188">bottom by the conjugate of the bottom</text>'
f4a = fig(s, 700, 232, 'A complex number and its conjugate in the complex plane', '<b>Figure 7.</b> A complex number a + bi plotted as the point (a, b). Its conjugate a − bi is the mirror image across the real axis, and the product z·z̄ equals a² + b², the square of the distance from the origin.')
T['pc:complex-numbers-and-linear-factorization'] = f'''
<h2 id="deep-complex">Why complex numbers</h2>
<p>The equation x² = −1 has no real solution, but mathematics is more complete if we invent one. Define the <b>imaginary unit</b> i by i² = −1. A <b>complex number</b> is a number a + bi with a and b real: a is the <b>real part</b>, b the <b>imaginary part</b>. The real numbers are the complex numbers with b = 0. The point of the invention is that every polynomial equation then has a solution, which makes the theory of polynomials clean.</p>
<p>The powers of i cycle with period four: i¹ = i, i² = −1, i³ = −i, i⁴ = 1, then repeat. To find i<sup>n</sup>, divide n by 4 and use the remainder. For example i⁵⁷: 57 = 4(14) + 1, so i⁵⁷ = i.</p>
<h2 id="deep-arith">Arithmetic with complex numbers</h2>
<p><b>Add and subtract</b> real parts and imaginary parts separately: (3 + 2i) + (1 − 4i) = 4 − 2i. <b>Multiply</b> as you would binomials and then replace i² with −1: (3 + 2i)(1 − 4i) = 3 − 12i + 2i − 8i² = 3 − 10i + 8 = 11 − 10i. To <b>divide</b>, use the <b>conjugate</b>: the conjugate of a + bi is a − bi, and (a + bi)(a − bi) = a² + b² is a real number. Multiply the numerator and denominator by the conjugate of the denominator to make the denominator real.</p>
{f4a}
<h2 id="deep-quad2">Quadratics with no real zeros</h2>
<p>The quadratic formula x = (−b ± √(b² − 4ac))/(2a) always works if complex numbers are allowed. When the discriminant b² − 4ac is negative, the square root is imaginary, and the two solutions are complex conjugates of each other. For x² − 4x + 13 = 0: discriminant 16 − 52 = −36, √(−36) = 6i, so x = (4 ± 6i)/2 = 2 ± 3i. The graph of y = x² − 4x + 13 has no x-intercepts; the complex zeros are not visible on the real graph, but they are zeros all the same.</p>
<h2 id="deep-ftalg">The fundamental theorem and linear factorization</h2>
<p>The <b>fundamental theorem of algebra</b> says every polynomial of degree n ≥ 1 has at least one complex zero. Combined with the factor theorem (apply it repeatedly), this gives the <b>linear factorization theorem</b>: a polynomial of degree n can be written as a product of n linear factors, P(x) = a(x − r₁)(x − r₂)…(x − rₙ), where the rᵢ are complex numbers, possibly repeated. In short: counting multiplicity, <b>a polynomial of degree n has exactly n complex zeros</b>.</p>
<p>A second theorem is the <b>conjugate pair theorem</b>: if P has real coefficients and a + bi is a zero, then so is a − bi. Complex zeros of real polynomials come in conjugate pairs. Consequently an odd-degree real polynomial has at least one real zero, and a real cubic with a nonreal zero 1 + 2i must also have 1 − 2i and one more real zero.</p>
<p>Putting it together, the factorization of a real polynomial into <i>irreducible real</i> factors consists of linear factors for the real zeros and quadratic factors for each conjugate pair: for the pair 1 ± 2i, (x − (1 + 2i))(x − (1 − 2i)) = (x − 1)² + 4 = x² − 2x + 5.</p>
<h2 id="deep-examples4">More worked examples</h2>
<p><b>A.</b> Compute (2 + 3i)/(1 − i).</p>
<p>Multiply top and bottom by the conjugate 1 + i: numerator (2 + 3i)(1 + i) = 2 + 2i + 3i + 3i² = −1 + 5i; denominator (1 − i)(1 + i) = 1 + 1 = 2. The result is <b>−1/2 + (5/2)i</b>.</p>
<p><b>B.</b> Find a cubic with real coefficients and zeros 3 and 1 + 2i, with leading coefficient 1.</p>
<p>By the conjugate pair theorem, 1 − 2i is also a zero. P(x) = (x − 3)(x² − 2x + 5) = x³ − 2x² + 5x − 3x² + 6x − 15 = <b>x³ − 5x² + 11x − 15</b>.</p>
<p><b>C.</b> Factor x⁴ − 1 completely over the complex numbers.</p>
<p>x⁴ − 1 = (x² − 1)(x² + 1) = (x − 1)(x + 1)(x − i)(x + i). Four zeros for degree 4: 1, −1, i, −i.</p>
<p><b>D.</b> Simplify i⁴³ and solve x² + 2x + 5 = 0.</p>
<p>43 = 4(10) + 3, so i⁴³ = i³ = <b>−i</b>. For the equation: discriminant 4 − 20 = −16, so x = (−2 ± 4i)/2 = <b>−1 ± 2i</b>.</p>
'''

# ============ Topic 5: rational functions ============
R = lambda x: (x * x - 1) / (x * x - 4)
p = Plot(30, 16, 330, 205, (-6, 6), (-5, 6), xt=[-6, -4, -2, 0, 2, 4, 6], yt=[-4, -2, 0, 2, 4, 6])
p.line(-2, -5, -2, 6, 'gh').line(2, -5, 2, 6, 'gh').line(-6, 1, 6, 1, 'gh')
p.curve(R, -6, -2.12, 90, 'c1').curve(R, -1.88, 1.88, 90, 'c1').curve(R, 2.12, 6, 90, 'c1')
p.pt(1, 0, 'dt2').pt(-1, 0, 'dt2').pt(0, 0.25, 'dt')
p.tx(-2.1, -4.4, 'x = −2', 'sm', 'end').tx(2.1, -4.4, 'x = 2', 'sm', 'start').tx(5.8, 1.5, 'y = 1', 'sm', 'end')
s = p.s + '<text class="ti" x="390" y="34">f(x) = (x² − 1) / (x² − 4)</text><text class="tx" x="390" y="62">= (x − 1)(x + 1) / ((x − 2)(x + 2))</text><text class="tx" x="390" y="90">Vertical asymptotes: x = ±2</text><text class="tx" x="390" y="110">(denominator zero, numerator not)</text><text class="tx" x="390" y="138">Horizontal asymptote: y = 1</text><text class="tx" x="390" y="158">(equal degrees: ratio of leading coeffs)</text><text class="tx" x="390" y="186">Intercepts: x = ±1, y = 1/4</text>'
f5a = fig(s, 640, 245, 'Graph of a rational function with two vertical asymptotes', '<b>Figure 8.</b> A rational function with vertical asymptotes at x = ±2 where the denominator is zero, a horizontal asymptote y = 1 set by the leading terms, and x-intercepts where the numerator is zero.')
g = lambda x: (x * x + 1) / (x - 1)
p2 = Plot(30, 16, 300, 200, (-4, 6), (-8, 10), xt=[-4, -2, 0, 2, 4, 6], yt=[-8, -4, 0, 4, 8])
p2.line(1, -8, 1, 10, 'gh').line(-4, -3, 6, 7, 'gh')
p2.curve(g, -4, 0.82, 90, 'c1').curve(g, 1.2, 6, 90, 'c1')
p2.tx(1.15, -7, 'x = 1', 'sm', 'start').tx(5.0, 3.0, 'y = x + 1', 'sm', 'end')
h2 = Plot(380, 16, 230, 200, (-1, 5), (-1, 7), xt=[0, 2, 4], yt=[0, 2, 4, 6])
h2.curve(lambda x: x + 2, -1, 1.92, 40, 'c1').curve(lambda x: x + 2, 2.08, 5, 40, 'c1')
h2.pt(2, 4, 'dt3', 5)
h2.tx(2.3, 3.0, 'hole (2, 4)', 'sm', 'start')
s = p2.s + h2.s + '<text class="ti" x="30" y="252">f(x) = (x² + 1)/(x − 1): oblique asymptote</text><text class="ti" x="380" y="252">g(x) = (x² − 4)/(x − 2): a hole</text>'
f5b = fig(s, 640, 266, 'An oblique asymptote and a removable hole', '<b>Figure 9.</b> Left: when the numerator has degree one more than the denominator, the graph follows a slanted line (found by division). Right: a factor that cancels leaves a hole rather than an asymptote; here g(x) is the line x + 2 with the point at x = 2 missing.')
T['pc:rational-functions-and-their-equations'] = f'''
<h2 id="deep-rat">What a rational function is</h2>
<p>A <b>rational function</b> is a ratio of two polynomials, f(x) = p(x)/q(x), with q not the zero polynomial. Its domain is all real numbers except the zeros of q. Because dividing by a very small number gives a very large one, the graph misbehaves near those excluded values, and that is the main subject of this topic. A good habit: always <b>factor the numerator and denominator first</b>. Almost every question about a rational function (domain, holes, intercepts, asymptotes, sign) is answered by the factored form.</p>
<h2 id="deep-vert">Vertical asymptotes and holes</h2>
<p>A zero of the denominator is either a vertical asymptote or a hole. After cancelling common factors:</p>
<ul>
<li>If a factor (x − c) is still in the denominator, the graph has a <b>vertical asymptote</b> at x = c: the outputs grow without bound as x approaches c.</li>
<li>If a factor (x − c) cancels completely, the graph has a <b>hole</b> at x = c: the function is undefined there, but the graph looks like the simplified function with a single point removed (Figure 9, right). The y-coordinate of the hole comes from plugging c into the simplified function.</li>
</ul>
<h2 id="deep-horiz">End behavior: horizontal and oblique asymptotes</h2>
<p>Compare the degrees of the numerator (n) and denominator (m). As x gets very large, the highest-degree terms dominate, so:</p>
<ul>
<li><b>n &lt; m</b>: the ratio shrinks to 0, so the x axis (y = 0) is a horizontal asymptote.</li>
<li><b>n = m</b>: the ratio approaches the ratio of the leading coefficients: a horizontal asymptote y = aₙ/bₘ.</li>
<li><b>n = m + 1</b>: there is an <b>oblique (slant) asymptote</b>, the line you get as the quotient when you divide numerator by denominator (long or synthetic division); the remainder part vanishes for large x.</li>
<li><b>n &gt; m + 1</b>: no line, but the graph follows a polynomial of degree n − m.</li>
</ul>
{f5a}
<p>A graph can cross a horizontal or oblique asymptote at a finite x (the asymptote describes the far ends only), but it can never cross a vertical asymptote because the function is undefined there.</p>
{f5b}
<h2 id="deep-graph">Graphing a rational function</h2>
<p>A reliable plan: (1) factor and simplify, noting any holes; (2) find the domain; (3) mark the vertical asymptotes; (4) find the horizontal or oblique asymptote; (5) find the x-intercepts (zeros of the simplified numerator) and the y-intercept f(0); (6) make a <b>sign chart</b>: mark the zeros and the vertical asymptotes on a number line and find the sign of f on each interval by testing one point in each; (7) sketch, with the curve on the correct side of each asymptote according to the signs.</p>
<h2 id="deep-solve">Solving rational equations and inequalities</h2>
<p>To solve a <b>rational equation</b>, multiply both sides by the common denominator to clear the fractions, solve the resulting polynomial equation, and then <b>check each answer</b> in the original equation: a solution that makes a denominator zero is extraneous and must be thrown out.</p>
<p>A <b>rational inequality</b> cannot be cleared by multiplying, because the sign of the multiplier may flip the inequality. Instead move everything to one side and combine into a single fraction, find where the numerator and denominator are zero (the critical numbers), and use a sign chart. Include a critical number from the numerator only if the inequality allows equality; never include a number that makes the denominator zero.</p>
<h2 id="deep-examples5">More worked examples</h2>
<p><b>A.</b> Find all asymptotes and holes of f(x) = (3x² − 3)/(x² + x − 2).</p>
<p>Factor: numerator 3(x − 1)(x + 1), denominator (x + 2)(x − 1). The factor x − 1 cancels: a <b>hole</b> at x = 1, where the simplified function 3(x + 1)/(x + 2) equals 3(2)/3 = 2, so the hole is at (1, 2). The factor x + 2 remains: <b>vertical asymptote x = −2</b>. Degrees are equal, with leading coefficients 3 and 1, so the <b>horizontal asymptote is y = 3</b>.</p>
<p><b>B.</b> Solve 2/(x − 3) + 1/x = 1.</p>
<p>Multiply by x(x − 3): 2x + (x − 3) = x(x − 3), so 3x − 3 = x² − 3x, giving x² − 6x + 3 = 0 and x = 3 ± √6 ≈ 5.45 or 0.55. Neither is 0 or 3, so both are valid.</p>
<p><b>C.</b> Solve (x − 1)/(x + 2) ≥ 0.</p>
<p>Critical numbers: x = 1 (numerator zero, included since ≥ allows equality) and x = −2 (denominator zero, never included). Test: for x &lt; −2 both factors are negative so the ratio is positive; for −2 &lt; x &lt; 1 the numerator is negative, denominator positive, so negative; for x &gt; 1 positive. The solution is <b>(−∞, −2) ∪ [1, ∞)</b>.</p>
<p><b>D.</b> Find the oblique asymptote of f(x) = (x² + 1)/(x − 1).</p>
<p>Divide: x² + 1 = (x − 1)(x + 1) + 2, so f(x) = x + 1 + 2/(x − 1). For large |x| the last term vanishes: the oblique asymptote is <b>y = x + 1</b>, and x = 1 is a vertical asymptote.</p>
'''

# ============ Unit page ============
U = '''
<h2 id="deep-unit">How to use this unit</h2>
<p>Unit 2 is where algebra becomes graph reading. Each topic below starts with a full explanation with figures, followed by the reference summary, worked examples, common mistakes and a flashcard deck. Work through the topics in order; each one uses the one before.</p>
<ol>
<li><b>Power Functions and Quadratic Models.</b> The family f(x) = kx<sup>a</sup>, variation, and parabolas in vertex form as models for optimization.</li>
<li><b>Graphs of Higher-Degree Polynomials.</b> End behavior from the leading term, zeros with multiplicity, turning points, the intermediate value theorem.</li>
<li><b>Real Zeros and the Division Algorithm.</b> Long and synthetic division, the remainder and factor theorems, rational zeros and bounds.</li>
<li><b>Complex Numbers and Linear Factorization.</b> Arithmetic with i, conjugates, and why every polynomial of degree n has n zeros.</li>
<li><b>Rational Functions and Their Equations.</b> Domain, vertical and horizontal or oblique asymptotes, holes, sign charts, solving equations and inequalities.</li>
</ol>
<p><b>What to be able to do when you finish.</b> Identify a power function from its graph or data; put a quadratic in vertex form and solve an optimization problem; read the end behavior, zeros and multiplicities of a polynomial and sketch it; find all zeros of a polynomial with integer coefficients using the rational zeros theorem and division; write a polynomial in complete linear factorization; and find the asymptotes, holes and intercepts of a rational function and solve a rational inequality with a sign chart.</p>
<p>A word on how it connects: in Calculus, a polynomial is the easiest function to differentiate and integrate, and rational functions are where limits first become interesting (vertical asymptotes, holes and end behavior are all limit statements). The sign-chart habit from this unit returns when you study where a function increases and decreases.</p>
<div class="cm-meta"><button onclick="openPractice((secById('PC 2') || {}).g, 'PC 2')">Practice unit 2</button></div>
'''

pages = {k: v for k, v in T.items()}
pages['pc:02-polynomial-and-rational-functions'] = U
json.dump(pages, open('pc2.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print({k: len(v.split()) for k, v in pages.items()})
