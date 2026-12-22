# builds pc11.json: long-form "in depth" sections for Euler, Pre-Calculus unit 11 (Preparing for Calculus). Run from this folder.
from pc_draw import *

T = {}

# ============ rates of change ============
s = tx(330, 22, 'Average rate of change is the slope of a secant line', 'ti')
p = plot(60, 36, 300, 200, (0, 4), (0, 10), ints(0, 4), ints(0, 10, 2))
f = lambda x: x * x / 2 + 1
p.curve(f, 0, 4, 120, 'c1').line(.2, f(1) - .8 * 2, 3.9, f(1) + 2.9 * 2, 'c2').line(1, f(1), 3, f(1), 'gh').line(3, f(1), 3, f(3), 'gh')
p.pt(1, f(1)).pt(3, f(3))
s += p.s + tx(p.X(2), p.Y(f(1)) + 15, 'h', 'ti') + tx(p.X(3) + 8, p.Y(3.4), 'f(x + h) − f(x)', 'sm', 'start') + tx(p.X(1), p.Y(f(1)) - 10, 'x', 'sm') + tx(p.X(3) - 10, p.Y(f(3)) - 8, 'x + h', 'sm', 'end')
s += tx(440, 100, 'slope of the secant =', 'tx', 'start') + tx(440, 128, 'f(x + h) − f(x)', 'ti', 'start') + L(438, 135, 552, 135, 'ax') + tx(495, 152, 'h', 'ti') + tx(440, 182, 'the difference quotient', 'sm', 'start')
f1 = fig(s, 660, 262, 'A curve with a secant line through the points at x and x plus h; the run is h and the rise is f of x plus h minus f of x',
         '<b>Figure 1.</b> Two points on the curve, a distance h apart. Rise over run between them is the difference quotient.')
T['pc:rates-of-change-and-the-difference-quotient'] = f'''
<h2 id="deep-rate">How fast is it changing?</h2>
<p>If a car covers 150 km in 2 h, its average speed is 75 km/h, even though it may have stopped on the way. The same idea works for any function: compare the change in output with the change in input.</p>
{eq('<b>average rate of change on [a, b] = (f(b) − f(a)) / (b − a)</b>')}
<p>On the graph it is the slope of the <b>secant line</b> through the two points. Its units are output units per input unit: metres per second, dollars per item, degrees per hour. Always state them.</p>
{f1}
<h2 id="deep-rate-dq">The difference quotient</h2>
<p>Call the first point x and the second x + h. The average rate becomes</p>
{eq('<b>(f(x + h) − f(x)) / h, &nbsp; h ≠ 0</b>')}
<p>This is a formula for the slope of <b>every</b> secant at once. Calculus asks what happens to it as h shrinks toward 0. To see that, you first have to simplify it until the h in the denominator cancels.</p>
<h2 id="deep-rate-steps">Simplifying it, step by step</h2>
<ol><li>Write f(x + h): replace <b>every</b> x by (x + h), in parentheses.</li><li>Subtract all of f(x), with its own parentheses.</li><li>Simplify. Every term without an h must cancel. If one is left, there is an error.</li><li>Factor out h and cancel it.</li></ol>
<p>Three algebra tools cover nearly everything: <b>expand</b> for polynomials, use a <b>common denominator</b> for fractions, and multiply by the <b>conjugate</b> for square roots.</p>
<h2 id="deep-rate-ex">Worked examples</h2>
<p><b>A. A table.</b> A tank holds 80 L at t = 2 min and 50 L at t = 8 min. Average rate: (50 − 80)/(8 − 2) = <b>−5 L/min</b>. Negative means the tank is emptying.</p>
<p><b>B. A falling stone.</b> It falls s = 4.9t² metres in t seconds. From t = 1 to t = 3: (44.1 − 4.9)/2 = <b>19.6 m/s</b>. From t = 1 to t = 1.1: (5.929 − 4.9)/0.1 = <b>10.29 m/s</b>. Shorter intervals home in on the speed at t = 1.</p>
<p><b>C. Quadratic.</b> f(x) = 3x² − 5x. f(x + h) = 3x² + 6xh + 3h² − 5x − 5h. Subtract f(x): 6xh + 3h² − 5h. Divide by h: <b>6x + 3h − 5</b>.</p>
<p><b>D. Fraction.</b> f(x) = 1/x. 1/(x + h) − 1/x = −h/(x(x + h)). Divide by h: <b>−1/(x(x + h))</b>.</p>
<p><b>E. Root.</b> f(x) = √x. Multiply top and bottom by √(x + h) + √x: the top becomes (x + h) − x = h, which cancels. Result: <b>1/(√(x + h) + √x)</b>.</p>
<p><b>F. Cube.</b> f(x) = x³. (x + h)³ − x³ = 3x²h + 3xh² + h³. Divide by h: <b>3x² + 3xh + h²</b>.</p>
<h2 id="deep-rate-mist">Mistakes to avoid</h2>
<ul><li>Writing f(x + h) as f(x) + h. For x² that would miss the 2xh.</li><li>Losing the sign when subtracting f(x): −(3x² − 5x) = −3x² + 5x.</li><li>Cancelling h from only part of the numerator.</li></ul>
'''

# ============ limits ============
s = tx(165, 22, 'a hole', 'ti') + tx(495, 22, 'a jump', 'ti')
p = plot(40, 36, 250, 190, (0, 4), (0, 6), ints(0, 4), ints(0, 6))
p.line(0, 2, 4, 6, 'c1').line(2, 0, 2, 4, 'gh').line(0, 4, 2, 4, 'gh')
s += p.s + hole(p.X(2), p.Y(4)) + tx(p.X(2.1), p.Y(3.55), 'limit 4, no value', 'sm', 'start')
s += arr(p.X(1.2), p.Y(3.2) - 14, p.X(1.65), p.Y(3.65) - 14, AMB, 2) + arr(p.X(2.8), p.Y(4.8) - 14, p.X(2.35), p.Y(4.35) - 14, AMB, 2)
p = plot(370, 36, 250, 190, (0, 4), (0, 6), ints(0, 4), ints(0, 6))
p.curve(lambda x: 1 + x / 2, 0, 2, 40, 'c1').curve(lambda x: 6 - x / 2, 2, 4, 40, 'c1').pt(2, 2)
s += p.s + hole(p.X(2), p.Y(5)) + tx(p.X(1.2), p.Y(2.5), 'from the left: 2', 'sm') + tx(p.X(3), p.Y(5.25), 'from the right: 5', 'sm') + tx(p.X(3), p.Y(1), 'no two-sided limit', 'sm')
f2 = fig(s, 660, 256, 'Left, the line y equals x plus 2 with a hole at x equals 2 where both sides approach 4. Right, a graph that approaches 2 from the left and 5 from the right of x equals 2',
         '<b>Figure 2.</b> Left: (x² − 4)/(x − 2) has no value at 2, but both sides head for 4, so the limit is 4. Right: the two sides disagree, so the limit does not exist.')
s = tx(330, 22, 'sin x / x near 0', 'ti')
p = plot(60, 36, 540, 150, (-3 * pi, 3 * pi), (-.4, 1.2), [(-2 * pi, '−2π'), (-pi, '−π'), (0, '0'), (pi, 'π'), (2 * pi, '2π')], [(0, '0'), (.5, '0.5'), (1, '1')])
p.curve(lambda x: math.sin(x) / x if abs(x) > 1e-9 else 1, -3 * pi, 3 * pi, 300, 'c1')
s += p.s + hole(p.X(0), p.Y(1)) + tx(p.X(0) + 14, p.Y(1) - 4, 'heads for 1', 'sm', 'start')
f3 = fig(s, 660, 214, 'The graph of sine x over x, a wave that dies away on both sides, with a hole at height 1 where x is 0',
         '<b>Figure 3.</b> At x = 0 the formula gives 0/0, yet the graph clearly heads for 1. (x is in radians.)')
T['pc:an-informal-look-at-limits'] = f'''
<h2 id="deep-lim">Where is the function heading?</h2>
<p>lim<sub>x→a</sub> f(x) = L means: as x gets close to a <b>from both sides</b>, without being equal to a, the values f(x) get as close as you like to L. It describes the approach. What happens exactly at a, or whether anything happens there at all, makes no difference.</p>
{f2}
<h2 id="deep-lim-one">One-sided limits</h2>
<p>x → a⁻ means approaching from the left (smaller values), and x → a⁺ from the right. The two-sided limit exists exactly when both one-sided limits exist and are equal.</p>
<h2 id="deep-lim-find">Finding a limit</h2>
<ol>
<li><b>Substitute.</b> If the formula gives a number, and the function is an ordinary one (polynomial, root, trig, exponential) defined around a, that is the limit.</li>
<li><b>If you get 0/0</b>, the answer is hidden. Factor and cancel, rationalize with a conjugate, or combine fractions, and substitute again.</li>
<li><b>If you get nonzero/0</b>, the values blow up. Check the signs on each side for ∞ or −∞.</li>
<li><b>Check with a table</b> of values at a ± 0.1, a ± 0.01, a ± 0.001, or a graph. This suggests the answer but does not prove it.</li>
</ol>
<h2 id="deep-lim-dne">Three ways a limit can fail</h2>
<ul><li>The two sides disagree (a <b>jump</b>).</li><li>The values grow without bound (1/x² at 0). We write lim = ∞ to describe it, but ∞ is not a number and the limit does not exist.</li><li>The values keep <b>oscillating</b> (sin(1/x) at 0).</li></ul>
{f3}
<h2 id="deep-lim-ex">Worked examples</h2>
<p><b>A.</b> lim<sub>x→3</sub> (x² − 2x + 1) = 9 − 6 + 1 = <b>4</b>.</p>
<p><b>B.</b> lim<sub>x→3</sub> (x² − 9)/(x − 3): 0/0. Factor: (x − 3)(x + 3)/(x − 3) = x + 3 → <b>6</b>.</p>
<p><b>C.</b> lim<sub>x→0</sub> (√(x + 9) − 3)/x: 0/0. Conjugate: x/(x(√(x + 9) + 3)) = 1/(√(x + 9) + 3) → <b>1/6</b>. A table agrees: x = 0.01 gives 0.16662.</p>
<p><b>D.</b> lim<sub>x→2</sub> |x − 2|/(x − 2): from the right +1, from the left −1. <b>Does not exist.</b></p>
<p><b>E.</b> lim<sub>x→1</sub> 1/(x − 1)²: the bottom is a small positive number on both sides. <b>∞</b> (no finite limit).</p>
<p><b>F. Piecewise.</b> f(x) = x² for x &lt; 1 and 4 − 3x for x ≥ 1. Left: 1. Right: 4 − 3 = 1. The limit at 1 is <b>1</b>.</p>
<h2 id="deep-lim-mist">Mistakes to avoid</h2>
<ul><li>Saying "0/0, so it does not exist". 0/0 means more work is needed.</li><li>Saying the limit is f(a) without checking.</li><li>Dropping "lim" before you substitute. Until then you still have a function of x.</li></ul>
'''

# ============ continuity and end behavior ============
s = ''
for i, (nm, sub) in enumerate((('removable', 'a hole'), ('jump', 'sides disagree'), ('infinite', 'an asymptote'))):
    p = plot(30 + i * 215, 40, 180, 150, (0, 4), (0, 4), [], [])
    if i == 0: p.curve(lambda x: .5 * x + 1, 0, 4, 20, 'c1')
    if i == 1: p.curve(lambda x: 1 + .2 * x, 0, 2, 20, 'c1').curve(lambda x: 3.4 - .2 * x, 2, 4, 20, 'c1').pt(2, 1.4)
    if i == 2: p.curve(lambda x: 1.2 + .35 / (x - 2), 0, 1.99, 200, 'c1').curve(lambda x: 1.2 + .35 / (x - 2), 2.01, 4, 200, 'c1').line(2, 0, 2, 4, 'gh')
    s += p.s + (hole(p.X(2), p.Y(2)) if i == 0 else hole(p.X(2), p.Y(3)) if i == 1 else '')
    s += tx(p.X(2), 28, nm, 'ti') + tx(p.X(2), 210, sub, 'sm') + tx(p.X(2), 203 - 0, '', 'sm')
f4 = fig(s, 670, 222, 'Three broken graphs: a line with one missing point, a graph that jumps, and a graph that runs off to infinity on both sides of a vertical asymptote',
         '<b>Figure 4.</b> The three common breaks. Only the first can be repaired, by defining the missing value.')
s = tx(330, 22, 'f(x) = (2x² + 3)/(x² + 1) settles toward 2', 'ti')
p = plot(60, 36, 540, 130, (-8, 8), (0, 3.4), ints(-8, 8, 2), ints(0, 3))
p.curve(lambda x: (2 * x * x + 3) / (x * x + 1), -8, 8, 300, 'c1').line(-8, 2, 8, 2, 'c3')
s += p.s + tx(p.X(6), p.Y(2) + 16, 'y = 2', 'sm')
f5 = fig(s, 660, 194, 'The graph of 2 x squared plus 3 over x squared plus 1, a bump of height 3 at x equals 0 that levels off toward the horizontal line y equals 2 on both sides',
         '<b>Figure 5.</b> Far from the origin the +3 and +1 hardly matter, and the quotient behaves like 2x²/x² = 2.')
T['pc:continuity-and-end-behavior'] = f'''
<h2 id="deep-cont">No surprises at a point</h2>
<p>f is <b>continuous at a</b> when the limit and the value agree: lim<sub>x→a</sub> f(x) = f(a). That one line contains three requirements:</p>
<ol><li>f(a) is defined;</li><li>the limit at a exists;</li><li>they are equal.</li></ol>
<p>Polynomials, exponentials, sine and cosine are continuous everywhere. Rational functions, roots, logarithms and tangent are continuous wherever they are defined. Sums, products, quotients (nonzero denominator) and compositions of continuous functions are continuous. So most breaks occur at zeros of denominators or at the seams of piecewise functions.</p>
{f4}
<h2 id="deep-cont-ivt">Why it matters</h2>
<p>The <b>Intermediate Value Theorem</b>: if f is continuous on [a, b], it takes every value between f(a) and f(b). In particular, if f(a) and f(b) have opposite signs, there is a zero between them. That is how you prove an equation has a solution without solving it, and how graphing calculators find roots.</p>
<h2 id="deep-end">End behavior: limits at infinity</h2>
<p>lim<sub>x→∞</sub> f(x) = L means the graph levels off toward the horizontal asymptote y = L. The basic fact is that 1/xⁿ → 0. For a rational function, divide top and bottom by the highest power of x in the <b>denominator</b>:</p>
<ul><li>top degree &lt; bottom degree: limit <b>0</b>;</li><li>equal degrees: limit = ratio of <b>leading coefficients</b>;</li><li>top degree larger: grows to ±∞.</li></ul>
{f5}
<p>In a race to infinity, logarithms lose to powers and powers lose to exponentials: ln x/x → 0 and x¹⁰/eˣ → 0.</p>
<h2 id="deep-cont-ex">Worked examples</h2>
<p><b>A.</b> f(x) = (x² − x − 6)/(x − 3). At 3 it is undefined, so not continuous. But it equals x + 2 elsewhere, with limit 5. A <b>removable</b> break: define f(3) = 5.</p>
<p><b>B. Find k.</b> f(x) = kx + 1 for x ≤ 2 and x² + 3 for x &gt; 2. The sides must match at 2: 2k + 1 = 7, <b>k = 3</b>.</p>
<p><b>C. A root exists.</b> f(x) = x³ + x − 5 is continuous, f(1) = −3 and f(2) = 5. So there is a zero <b>between 1 and 2</b>. Halving the interval: f(1.5) = −0.125, so it is between 1.5 and 2.</p>
<p><b>D.</b> lim<sub>x→∞</sub> (5x² − 2x)/(3x² + 7) = <b>5/3</b> (equal degrees).</p>
<p><b>E.</b> lim<sub>x→∞</sub> (4x + 1)/(x² − 3) = <b>0</b>; and (x³ + 1)/(x² + 1) → <b>∞</b>.</p>
<p><b>F. With a root.</b> lim<sub>x→−∞</sub> √(9x² + 1)/x: for negative x, √(9x²) = 3|x| = −3x, so the limit is <b>−3</b>. (As x → +∞ it is 3: a graph can have two different horizontal asymptotes.)</p>
<h2 id="deep-cont-mist">Mistakes to avoid</h2>
<ul><li>Using the Intermediate Value Theorem on a function with a break. 1/x changes sign on [−1, 1] but has no zero.</li><li>Believing a graph can never cross its horizontal asymptote. It can; only the far ends matter.</li><li>Writing √(x²) = x when x is negative.</li></ul>
'''

# ============ tangent lines ============
s = tx(200, 22, 'secants turn into the tangent', 'ti')
p = plot(50, 36, 320, 210, (0, 3.2), (-1, 7), ints(0, 3), ints(0, 6, 2))
p.curve(lambda x: x * x, 0, 2.64, 120, 'c1')
for h in (1.5, .9, .4):
    m = 2 + h
    p.line(.55 if h > 1 else .5, 1 + m * ((.55 if h > 1 else .5) - 1), min(3.1, 1 + 6 / m), 1 + m * (min(3.1, 1 + 6 / m) - 1), 'gh').pt(1 + h, (1 + h) ** 2, 'dt2', 4)
p.line(0, -1, 3.1, 5.2, 'c3').pt(1, 1, 'dt', 5)
s += p.s + tx(p.X(1) - 8, p.Y(1) - 10, '(1, 1)', 'sm', 'end') + tx(p.X(1.95), p.Y(1.7), 'tangent, slope 2', 'sm', 'start')
s += tx(430, 70, 'h', 'ti') + tx(540, 70, 'secant slope 2 + h', 'ti')
for i, (a, b_) in enumerate((('1.5', '3.5'), ('0.9', '2.9'), ('0.4', '2.4'), ('0.01', '2.01'), ('→ 0', '→ 2'))):
    s += tx(430, 96 + 24 * i, a, 'tx') + tx(540, 96 + 24 * i, b_, 'tx')
f6 = fig(s, 660, 274, 'The parabola y equals x squared with dashed secant lines through the point 1, 1 and three other points sliding toward it, approaching the tangent line of slope 2',
         '<b>Figure 6.</b> Hold (1, 1) still and slide the second point toward it. The dashed secants swing toward the pink tangent, and their slopes 2 + h head for 2.')
T['pc:tangent-lines-and-the-slope-of-a-curve'] = f'''
<h2 id="deep-tan">The slope of a curve at one point</h2>
<p>Zoom in far enough on a smooth curve and it looks straight. The line it looks like is the <b>tangent line</b>, and its slope is what we mean by the slope of the curve there. To compute it we need two points, but a tangent offers only one. The way out is a limit: take secants through nearby points and see where their slopes are heading.</p>
{f6}
{eq('<b>m<sub>tan</sub> = lim<sub>h→0</sub> (f(a + h) − f(a)) / h</b>')}
<p>This number is called the <b>derivative</b> of f at a, written f′(a). If f is position as a function of time, f′(a) is the velocity at that instant, the reading of a speedometer.</p>
<h2 id="deep-tan-how">Finding a tangent line</h2>
<ol><li>Form the difference quotient at a and simplify until h cancels.</li><li>Let h → 0 to get m.</li><li>Find the point (a, f(a)).</li><li>Point-slope form: <b>y − f(a) = m(x − a)</b>.</li></ol>
<p>Do the first step with a general x instead of a number and you get the slope at <b>every</b> point in one go, a new function f′(x).</p>
<h2 id="deep-tan-read">Reading slope from a graph</h2>
<p>Rising curve: positive slope. Falling: negative. At a smooth top or bottom the tangent is horizontal and the slope is <b>0</b>, which is how calculus finds maxima and minima. There is no tangent slope at a corner (|x| at 0), at a break, or where the tangent is vertical (∛x at 0).</p>
<p>A tangent may touch the curve again somewhere else, or even cross it at the point of tangency (y = x³ at 0). What matters is the direction at the point, not the number of meetings.</p>
<h2 id="deep-tan-ex">Worked examples</h2>
<p><b>A.</b> f(x) = x² at a = 1: ((1 + h)² − 1)/h = 2 + h → <b>2</b>. Tangent: y − 1 = 2(x − 1), <b>y = 2x − 1</b>.</p>
<p><b>B.</b> f(x) = 1/x at a = 2: the quotient is −1/(2(2 + h)) → <b>−¼</b>. Tangent: y − ½ = −¼(x − 2), <b>y = −x/4 + 1</b>.</p>
<p><b>C.</b> f(x) = √x at a = 4: 1/(√(4 + h) + 2) → <b>¼</b>. Tangent: <b>y = x/4 + 1</b>. At x = 4.1 the line gives 2.025, and √4.1 = 2.02485: a tangent is an excellent approximation nearby.</p>
<p><b>D. Every point at once.</b> f(x) = x² − 6x: the quotient is 2x + h − 6 → <b>f′(x) = 2x − 6</b>. The slope is zero at x = 3, the vertex of the parabola.</p>
<p><b>E. Instantaneous velocity.</b> s = 4.9t² at t = 1: 4.9(2 + h) → <b>9.8 m/s</b>. The average speeds found in the first topic (10.29 for h = 0.1) were closing in on it.</p>
<p><b>F. A corner.</b> f(x) = |x| at 0: |h|/h is 1 for h &gt; 0 and −1 for h &lt; 0. The limit does not exist, so there is <b>no tangent slope</b>, although f is continuous there.</p>
<h2 id="deep-tan-mist">Mistakes to avoid</h2>
<ul><li>Setting h = 0 before cancelling. That gives 0/0 every time.</li><li>Leaving the slope as a function of x in the equation of a line. Put in x = a first.</li><li>Confusing the value f(a) (height) with f′(a) (slope).</li></ul>
'''

U = '''
<h2 id="deep-unit">How to use this unit</h2>
<p>Unit 11 is a bridge. It takes slope, which you know from lines, and asks what it could mean for a curve. The answer needs one new idea, the limit. If you finish this unit comfortably, the first weeks of Calculus I will be a second look. Each topic opens with a full explanation, figures and worked examples; the short notes and the worked-example bank follow.</p>
<ol>
<li><b>Rates of Change and the Difference Quotient.</b> Secant slopes, units, and the algebra that cancels h.</li>
<li><b>An Informal Look at Limits.</b> What a limit says, one-sided limits, 0/0, and how limits fail.</li>
<li><b>Continuity and End Behavior.</b> Three kinds of break, the Intermediate Value Theorem, horizontal asymptotes.</li>
<li><b>Tangent Lines and the Slope of a Curve.</b> From secant to tangent: the first derivative you will ever compute.</li>
</ol>
<p><b>What to be able to do when you finish.</b> Simplify a difference quotient for polynomials, fractions and roots; find limits by algebra, table or graph; decide where a function is continuous; and write the equation of a tangent line.</p>
<div class="cm-meta"><button onclick="openPractice((secById('PC 11') || {}).g, 'PC 11')">Practice unit 11</button></div>
'''
T['pc:11-preparing-for-calculus'] = U
save(11, T)
