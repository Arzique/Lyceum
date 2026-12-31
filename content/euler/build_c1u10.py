# builds c1u10.json: long-form "in depth" sections for Euler, Calculus I unit 10 (The Definite Integral and the Fundamental Theorem). Run from this folder.
from c1_fig import *

T = {}


def I(a, b):
    return '∫<sub>%s</sub><sup>%s</sup>' % (a, b)


# ============ 1. Riemann sums ============
f = lambda x: 1 + x * x / 4
s = ''
for i, (ttl, off, c, fc) in enumerate((('left: 7.5', 0, SKY, FS), ('right: 11.5', 1, PINK, FP), ('midpoint: 9.25', .5, TEAL, FT))):
    q = plot(36 + 214 * i, 42, 180, 180, (0, 4), (0, 5.4), ints(0, 4), ints(0, 5))
    s += q.s
    for k in range(4): s += rect(q.X(k), q.Y(f(k + off)), q.X(1) - q.X(0), q.Y(0) - q.Y(f(k + off)), fc, c) + pt(q, k + off, f(k + off), 'dt', 3)
    s += gr(q, f, 0, 4, AMB) + tx(126 + 214 * i, 28, ttl, 'ti')
a1 = fig(s, 660, 246, 'The same curve approximated by four left, right and midpoint rectangles',
         '<b>Figure 1.</b> y = 1 + x²/4 on [0, 4] with four strips. The true area is 28/3 ≈ 9.333.')
p = plot(50, 24, 300, 220, (0, 5.2), (0, 5.4), [(i, str(i)) for i in range(5)], ints(0, 5))
s = p.s
for k in range(4):
    s += rect(p.X(k), p.Y(f(k + 1)), p.X(1) - p.X(0), p.Y(f(k)) - p.Y(f(k + 1)), FP, PINK) + rect(p.X(4.1), p.Y(f(k + 1)), p.X(1) - p.X(0), p.Y(f(k)) - p.Y(f(k + 1)), FP, PINK)
s += gr(p, f, 0, 4, AMB)
s += note(386, 66, ['!right − left', '', 'Slide the pink gaps sideways.', 'They stack into one column:', '', '!height f(b) − f(a)', '!width Δx', '', 'Here 4 · 1 = 4.', 'More strips, thinner column.'])
a2 = fig(s, 660, 272, 'The gaps between left and right rectangles slide over to form a single column',
         '<b>Figure 2.</b> Why the left and right sums must meet. The true area is trapped between them.')
rows = [['Strips n', 'Left', 'Right', 'Midpoint']]
for n in (4, 10, 100):
    h = 4 / n
    rows.append([str(n)] + ['%.4f' % (h * sum(f(h * (k + o)) for k in range(n))) for o in (0, 1, .5)])
print(rows)
T['c1:area-and-riemann-sums'] = f'''
<h2 id="deep-rs-pic">Three ways to choose the height</h2>
{a1}
<p>Watch what happens as the strips get thinner:</p>
{table(rows)}
<p>Left and right creep in from opposite sides. The midpoint sum is already excellent at n = 10, because in each strip the piece it misses nearly balances the piece it adds.</p>
<h2 id="deep-rs-gap">How far off can you be?</h2>
{a2}
<p>For a function that only rises or only falls, the gap between the two sums is exactly <b>|f(b) − f(a)|·Δx</b>. So you can choose n in advance. For 1/x on [1, 2], the gap is (½)(1/n). To be sure of an error under 0.01, take n = 50.</p>
<h2 id="deep-rs-data">Area without a formula</h2>
<p>A cyclist's speed is read every 5 seconds:</p>
{table([['t (s)', '0', '5', '10', '15', '20'], ['v (m/s)', '0', '4', '7', '9', '10']])}
<p>Left sum: 5(0 + 4 + 7 + 9) = <b>100 m</b>. Right sum: 5(4 + 7 + 9 + 10) = <b>150 m</b>. If the speed only rose, the true distance is between them. Their average, 125 m, is a good estimate.</p>
<h2 id="deep-rs-ex">Worked examples</h2>
<p><b>A. A full limit.</b> Area under x³ on [0, 2], right endpoints.</p>
<p>1. Δx = 2/n and x<sub>i</sub> = 2i/n<br>2. Sum = Σ(2i/n)³(2/n) = (16/n⁴)Σi³<br>3. Σi³ = n²(n + 1)²/4, so the sum is 4(n + 1)²/n² = 4(1 + 1/n)²<br>4. As n → ∞ the area is <b>4</b></p>
<p><b>B. Reading a limit backward.</b> What is lim Σ (3/n)(1 + 3i/n)²? The width is Δx = 3/n, and x<sub>i</sub> = 1 + 3i/n starts at 1 and ends at 4. The function is x². So it is the area under <b>x² on [1, 4]</b>, which you will soon find is 21.</p>
<p><b>C. Which one is too big?</b> For 1/x on [1, 2] with n = 2: left = ½(1 + 2/3) ≈ 0.833 and right = ½(2/3 + 1/2) ≈ 0.583. The function falls, so here the <b>left</b> sum is too big. The true area is ln 2 ≈ 0.693.</p>
'''

# ============ 2. definite integral ============
def pw(x):
    return 2 if x <= 2 else (4 - x if x <= 5 else -1)


p = plot(50, 24, 340, 200, (0, 7), (-1.8, 2.8), ints(0, 7), ints(-1, 2))
s = p.s + poly([(p.X(0), p.Y(0)), (p.X(0), p.Y(2)), (p.X(2), p.Y(2)), (p.X(4), p.Y(0))], FT) + poly([(p.X(4), p.Y(0)), (p.X(5), p.Y(-1)), (p.X(7), p.Y(-1)), (p.X(7), p.Y(0))], FP) + sg(p, 2, 0, 2, 2, GRY, 1.3, '4 3') + sg(p, 5, 0, 5, -1, GRY, 1.3, '4 3')
s += para(p, [(0, 2), (2, 2), (5, -1), (7, -1)], AMB) + col(p.X(1), p.Y(.9), '4', TEAL, 'middle', 16) + col(p.X(2.65), p.Y(.5), '2', TEAL, 'middle', 16) + col(p.X(4.68), p.Y(-.36), '½', PINK, 'middle', 14) + col(p.X(6), p.Y(-.62), '2', PINK, 'middle', 16)
s += note(424, 62, ['#tabove the axis: 4 + 2 = 6', '#pbelow: ½ + 2 = 2½', '', '!integral = 6 − 2½ = 3½', '', '!total area = 6 + 2½ = 8½', '', 'Same picture, two different', 'questions.'])
b1 = fig(s, 660, 252, 'A graph made of straight pieces, with area 6 above the axis and 2.5 below it',
         '<b>Figure 1.</b> The integral is a balance: gains minus losses.')
s = ''
for i, (ttl, h, yr, txt) in enumerate((('odd: x³ − 3x', lambda x: x ** 3 - 3 * x, (-3, 3), 'the halves cancel: 0'), ('even: 4 − x²', lambda x: 4 - x * x, (-.6, 5), 'the halves match: double one'))):
    q = plot(50 + 320 * i, 42, 250, 180, (-2.2, 2.2), yr, ints(-2, 2), ints(-2, 2, 2) if i == 0 else ints(0, 4, 2))
    z = [-2, -math.sqrt(3), 0, math.sqrt(3), 2] if i == 0 else [-2, 0, 2]
    s += q.s + ''.join(area(q, h, u, v, FT if h((u + v) / 2) > 0 else FP) for u, v in zip(z, z[1:])) + gr(q, h, -2 if i == 0 else -2.1, 2 if i == 0 else 2.1, AMB) + tx(175 + 320 * i, 28, ttl, 'ti') + tx(175 + 320 * i, 252, txt, 'tx')
b2 = fig(s, 660, 266, 'An odd function whose areas cancel on a symmetric interval, and an even function whose halves are equal',
         '<b>Figure 2.</b> Symmetry on [−2, 2]. Look for it before you calculate.')
T['c1:the-definite-integral'] = f'''
<h2 id="deep-di-pic">Gains minus losses</h2>
{b1}
<p>If the graph shows money flowing in and out of an account, the integral is the change in the balance. The total area is the amount of activity.</p>
<h2 id="deep-di-sym">Symmetry saves work</h2>
{b2}
<p>Split a mixed function into odd and even parts. In {I('−2', '2')}(x⁵ − 3x + 4) dx, the first two terms are odd and give 0. Only the 4 is left: 4 · 4 = <b>16</b>.</p>
<h2 id="deep-di-read">Reading the symbol</h2>
{table([['Part', 'Meaning'], ['∫', 'a stretched S, for "sum"'], ['f(x)', 'the height of a strip'], ['dx', 'the width of a strip'], ['a and b', 'where the strips start and stop'], ['units', 'units of f times units of x: (m/s)·s = m']])}
<h2 id="deep-di-ex">Worked examples</h2>
<p><b>A. Absolute value.</b> {I('−1', '3')}|x − 1| dx is two triangles, each with base 2 and height 2. The value is 2 + 2 = <b>4</b>.</p>
<p><b>B. Split into shapes.</b> {I('−4', '4')}(2 + √(16 − x²)) dx is a rectangle 8 by 2 plus a half-disk of radius 4: <b>16 + 8π ≈ 41.1</b>.</p>
<p><b>C. Combining intervals.</b> {I('0', '10')}f = 12 and {I('0', '4')}f = 5. Then {I('4', '10')}f = 12 − 5 = <b>7</b>, and {I('10', '4')}f = <b>−7</b>.</p>
<p><b>D. A trap with constants.</b> If {I('1', '5')}f = 6, then {I('1', '5')}(f + 3) = 6 + 3·4 = <b>18</b>, not 9. The constant 3 is integrated over a length of 4.</p>
<p><b>E. An estimate.</b> On [0, 1], e<sup>−x²</sup> falls from 1 to 1/e. So {I('0', '1')}e<sup>−x²</sup> dx is <b>between 0.368 and 1</b>. Two midpoint strips improve this at once: ½(e<sup>−1/16</sup> + e<sup>−9/16</sup>) ≈ 0.755. The true value is 0.747.</p>
<p><b>F. Which is bigger?</b> On [0, 1], x³ ≤ x², so {I('0', '1')}x³ dx ≤ {I('0', '1')}x² dx. On [1, 2] the order turns around. Always check the interval before comparing.</p>
'''

# ============ 3. FTC 1 ============
g = lambda x: 1.2 + .9 * math.sin(.9 * x) + .12 * x
p = plot(50, 24, 330, 210, (0, 6), (0, 3.2), [(1, 'a'), (4, 'x'), (4.45, '')], [])
s = p.s + area(p, g, 1, 4, FT) + area(p, g, 4, 4.45, FA, stroke=AMB) + gr(p, g, 0, 6, TEAL) + tx(p.X(4.6), p.oy + 223, 'x + h', 'sm', 'start')
s += col(p.X(2.4), p.Y(.8), 'F(x)', TEAL, 'middle', 16) + seg(p.X(4) - 9, p.Y(0), p.X(4) - 9, p.Y(g(4)), PINK, 1.8) + col(p.X(4) - 16, p.Y(.35), 'f(x)', PINK, 'end') + pt(p, 4, g(4))
s += note(414, 62, ['!Move x a little to the right.', '', '#athe new strip:', 'height about f(x), width h', '', 'F(x + h) − F(x) ≈ f(x)·h', '', 'Divide by h and let h → 0:', '!F′(x) = f(x)'])
c1 = fig(s, 660, 262, 'The area under a curve from a to x, with a thin extra strip of width h added on the right',
         '<b>Figure 1.</b> The whole theorem in one strip. Area grows at a rate equal to the height at its moving edge.')


def pF(x):
    return 2 * x if x <= 2 else (4 + (x - 2) * 2 - (x - 2) ** 2 / 2 if x <= 5 else 5.5 - (x - 5))


p = plot(76, 24, 320, 120, (0, 7), (-1.6, 2.6), [(i, '') for i in range(8)], ints(-1, 2))
q = plot(76, 168, 320, 150, (0, 7), (0, 6.8), ints(0, 7), ints(0, 6, 2))
s = p.s + q.s + poly([(p.X(0), p.Y(0)), (p.X(0), p.Y(2)), (p.X(2), p.Y(2)), (p.X(4), p.Y(0))], FT) + poly([(p.X(4), p.Y(0)), (p.X(5), p.Y(-1)), (p.X(7), p.Y(-1)), (p.X(7), p.Y(0))], FP)
s += para(p, [(0, 2), (2, 2), (5, -1), (7, -1)], AMB) + gr(q, pF, 0, 7, TEAL) + seg(p.X(4), p.Y(0), q.X(4), q.Y(6), GRY, 1.4, '4 3') + pt(p, 4, 0) + pt(q, 4, 6) + pt(q, 2, 4, 'dt') + pt(q, 5, 5.5, 'dt') + pt(q, 7, 3.5, 'dt')
s += col(36, 92, 'f', AMB, 'middle', 17) + col(36, 246, 'F', TEAL, 'middle', 17)
s += note(424, 56, ['!f, made of lines', 'f = 0 at x = 4']) + note(424, 196, ['!F(x) = area from 0 to x', 'F(2) = 4, F(4) = 6', 'F(5) = 5½, F(7) = 3½', 'Peak where f crosses down.'])
c2 = fig(s, 660, 346, 'A piecewise linear function above its accumulation function, which peaks at x equals 4',
         '<b>Figure 2.</b> The function from the last topic and its running total.')
T['c1:the-fundamental-theorem-of-calculus-part-1'] = f'''
<h2 id="deep-f1-pic">Why it is true</h2>
{c1}
<p>Think of painting a wall whose top edge is the curve, moving right at one meter per second. The paint used per second is just the height of the wall where you are.</p>
<h2 id="deep-f1-run">A running total</h2>
{c2}
<p>To make a table of F, add areas from left to right. Below the axis the total goes down.</p>
<h2 id="deep-f1-ex">Worked examples</h2>
<p><b>A. A root on top.</b> d/dx {I('1', '√x')}cos(t²) dt. Put √x in for t: cos(x). Multiply by the derivative of √x: <b>cos(x)/(2√x)</b>.</p>
<p><b>B. Variable on the bottom.</b> d/dx {I('3x', '2')}e<sup>t²</sup> dt. Flip: −{I('2', '3x')}e<sup>t²</sup> dt. The derivative is <b>−3e<sup>9x²</sup></b>.</p>
<p><b>C. Shape of F.</b> F(x) = {I('0', 'x')}t/(1 + t²) dt. F′ = x/(1 + x²) is − then +, so F has a minimum at 0. F″ = (1 − x²)/(1 + x²)² is positive on (−1, 1), so F is concave up there, with inflection points at <b>x = ±1</b>. No antiderivative was needed.</p>
<p><b>D. With L'Hôpital.</b> lim<sub>x→0</sub> (1/x³){I('0', 'x')}sin(t²) dt is 0/0. Differentiate top and bottom: sin(x²)/(3x²) → <b>1/3</b>.</p>
<p><b>E. Find f and a.</b> {I('a', 'x')}f(t) dt = x² + x − 6 for all x. Differentiate: <b>f(x) = 2x + 1</b>. Then put x = a: the left side is 0, so a² + a − 6 = 0 and <b>a = 2 or −3</b>.</p>
<p><b>F. A product.</b> d/dx [x{I('0', 'x')}f(t) dt] needs the product rule: <b>{I('0', 'x')}f(t) dt + x f(x)</b>.</p>
<h2 id="deep-f1-new">New functions from old</h2>
<p>Some useful functions are <i>defined</i> this way. ln x = {I('1', 'x')}(1/t) dt is one. The bell-curve area used in statistics is another. You can graph them, differentiate them and tabulate them, even when no simpler formula exists.</p>
'''

# ============ 4. FTC 2 ============
p = plot(50, 40, 240, 210, (0, 3.6), (0, 7.2), ints(0, 3), ints(0, 6, 2))
q = plot(380, 40, 240, 210, (0, 3.6), (0, 11), ints(0, 3), [(1, '1'), (5, '5'), (9, '9')])
s = p.s + q.s + area(p, lambda x: 2 * x, 1, 3, FT) + gr(p, lambda x: 2 * x, 0, 3.5, AMB) + col(p.X(2.1), p.Y(1.8), 'area 8', TEAL, 'middle', 15)
s += gr(q, lambda x: x * x, 0, 3.2, TEAL) + sg(q, 1, 1, 3, 1, GRY, 1.4, '4 3') + arr(q.X(3), q.Y(1), q.X(3), q.Y(9) + 5, PINK) + pt(q, 1, 1) + pt(q, 3, 9) + col(q.X(3) - 9, q.Y(4.4), 'rise 8', PINK, 'end', 15)
s += tx(170, 26, 'f(x) = 2x', 'ti') + tx(500, 26, 'F(x) = x²', 'ti') + tx(170, 278, 'add up the heights of f', 'tx') + tx(500, 278, 'measure the climb of F', 'tx')
d1 = fig(s, 660, 292, 'The area under 2x from 1 to 3 is 8, and x squared rises by 8 over the same interval',
         '<b>Figure 1.</b> One number, seen twice. The area under a rate is the total change of the original.')
p = plot(50, 24, 330, 200, (-1, 2), (-1.4, 3.4), ints(-1, 2), ints(-1, 3))
h = lambda x: x * x - 1
s = p.s + area(p, h, -1, 1, FP) + area(p, h, 1, 2, FT) + gr(p, h, -1, 2, AMB) + pt(p, 1, 0) + col(p.X(0), p.Y(-.55), '−4/3', PINK, 'middle', 15) + col(p.X(1.72), p.Y(.5), '4/3', TEAL, 'middle', 15)
s += note(414, 66, ['!y = x² − 1 on [−1, 2]', '', 'integral: −4/3 + 4/3 = 0', '', 'area, or ∫|x² − 1| dx:', '4/3 + 4/3 = 8/3', '', 'Split at the zero, x = 1.'])
d2 = fig(s, 660, 252, 'The parabola x squared minus 1 with area four thirds below the axis and four thirds above it',
         '<b>Figure 2.</b> An answer of 0 does not mean there is no area.')
T['c1:the-fundamental-theorem-of-calculus-part-2'] = f'''
<h2 id="deep-f2-pic">Two pictures of one number</h2>
{d1}
<p>Cut [1, 3] into small steps. Over each step F climbs by about f(x)·Δx. Add all the steps and you get the whole climb, F(3) − F(1). That is the theorem.</p>
<h2 id="deep-f2-abs">Integral or area?</h2>
{d2}
<h2 id="deep-f2-ex">Worked examples</h2>
<p><b>A. Rewrite first.</b> {I('1', '4')}(x² + 2)/√x dx = {I('1', '4')}(x<sup>3/2</sup> + 2x<sup>−1/2</sup>) dx = [(2/5)x<sup>5/2</sup> + 4x<sup>1/2</sup>]<sub>1</sub><sup>4</sup></p>
<p>At 4: 64/5 + 8. At 1: 2/5 + 4. The difference is 62/5 + 4 = <b>82/5 = 16.4</b>.</p>
<p><b>B. Watch the minus signs.</b> {I('0', 'π/3')}(sin x − cos x) dx = [−cos x − sin x]<sub>0</sub><sup>π/3</sup> = (−½ − √3/2) − (−1 − 0) = <b>(1 − √3)/2 ≈ −0.366</b>. A negative answer is reasonable, since cos x is larger on most of the interval.</p>
<p><b>C. Inverse trig.</b> {I('1', '√3')}2/(1 + x²) dx = 2(arctan √3 − arctan 1) = 2(π/3 − π/4) = <b>π/6</b></p>
<p><b>D. Expand.</b> {I('0', '1')}(√x − x)² dx = {I('0', '1')}(x − 2x<sup>3/2</sup> + x²) dx = ½ − 4/5 + 1/3 = <b>1/30</b></p>
<p><b>E. A function in pieces.</b> f(x) = x² for x ≤ 1 and 2 − x for x &gt; 1. Then {I('0', '2')}f = {I('0', '1')}x² dx + {I('1', '2')}(2 − x) dx = 1/3 + 1/2 = <b>5/6</b>.</p>
<p><b>F. A leaking tank.</b> Water leaves at 12 − 0.6t liters per minute. In the first 10 minutes it loses {I('0', '10')}(12 − 0.6t) dt = [12t − 0.3t²]<sub>0</sub><sup>10</sup> = 120 − 30 = <b>90 L</b>.</p>
<h2 id="deep-f2-three">Three objects, one symbol</h2>
{table([['Written', 'What it is', 'Example'], ['∫f(x) dx', 'a family of functions', '∫2x dx = x² + C'], [I('a', 'b') + 'f(x) dx', 'a number', I('1', '3') + '2x dx = 8'], [I('a', 'x') + 'f(t) dt', 'one function of x', I('1', 'x') + '2t dt = x² − 1']])}
<h2 id="deep-f2-check">A ten-second check</h2>
<p>Estimate before you believe. The average height times the width should be close. In example A the integrand runs from 3 to 9 over a width of 3, so the answer must be between about 9 and 27. 16.4 fits.</p>
'''

# ============ 5. substitution ============
p = plot(50, 40, 240, 180, (0, 2.1), (0, 1.25), ints(0, 2), [(0, '0'), (.5, '0.5'), (1, '1')])
q = plot(370, 40, 260, 180, (0, 5.4), (0, 1.25), ints(0, 5), [(0, '0'), (.5, '0.5'), (1, '1')])
s = p.s + q.s + area(p, lambda x: 2 * x / (x * x + 1), 0, 2, FT) + gr(p, lambda x: 2 * x / (x * x + 1), 0, 2, TEAL) + area(q, lambda u: 1 / u, 1, 5, FA) + gr(q, lambda u: 1 / u, .82, 5.4, AMB)
s += tx(170, 26, '2x/(x² + 1), x from 0 to 2', 'ti') + tx(500, 26, '1/u, u from 1 to 5', 'ti') + tx(170, 250, 'area ln 5', 'tx') + tx(500, 250, 'area ln 5', 'tx') + tx(330, 276, 'u = x² + 1 stretches some strips and squeezes others. Heights adjust to keep every strip’s area.', 'tx')
e1 = fig(s, 660, 290, 'The region under 2x over x squared plus 1 from 0 to 2 and the region under 1 over u from 1 to 5 have equal area',
         '<b>Figure 1.</b> Changing the variable changes the picture but not the area. The limits have to change with it.')
T['c1:integration-by-substitution'] = f'''
<h2 id="deep-su-pic">What a substitution does</h2>
{e1}
<h2 id="deep-su-see">Seeing the u</h2>
<p>Look for a piece whose derivative is also sitting in the integrand.</p>
{table([['Integrand', 'u', 'du is in there as', 'Answer'], ['x²√(x³ + 1)', 'x³ + 1', 'x² dx = du/3', '(2/9)(x³ + 1)<sup>3/2</sup> + C'], ['e<sup>√x</sup>/√x', '√x', 'dx/√x = 2 du', '2e<sup>√x</sup> + C'], ['1/(x ln x)', 'ln x', 'dx/x = du', 'ln|ln x| + C'], ['e<sup>x</sup>/(1 + e<sup>2x</sup>)', 'e<sup>x</sup>', 'e<sup>x</sup> dx = du', 'arctan(e<sup>x</sup>) + C'], ['sec²x tan³x', 'tan x', 'sec²x dx = du', '¼ tan⁴x + C']])}
<h2 id="deep-su-ex">Worked examples</h2>
<p><b>A. Changing the limits.</b> {I('0', '2')}x²√(x³ + 1) dx. With u = x³ + 1, the limits 0 and 2 become 1 and 9.</p>
<p>= (1/3){I('1', '9')}√u du = (2/9)[u<sup>3/2</sup>]<sub>1</sub><sup>9</sup> = (2/9)(27 − 1) = <b>52/9</b></p>
<p><b>B. A logarithm inside.</b> {I('1', 'e')}(1 + ln x)²/x dx. With u = 1 + ln x, u runs from 1 to 2: [u³/3]<sub>1</sub><sup>2</sup> = <b>7/3</b>.</p>
<p><b>C. Trig.</b> {I('0', 'π/2')}cos x/(1 + sin²x) dx. With u = sin x: {I('0', '1')}du/(1 + u²) = arctan 1 = <b>π/4</b>.</p>
<p><b>D. Leftover x.</b> ∫x³√(x² + 1) dx. Let u = x² + 1, so x dx = du/2 and x² = u − 1.</p>
<p>= ½∫(u − 1)√u du = (1/5)u<sup>5/2</sup> − (1/3)u<sup>3/2</sup> + C = <b>(1/5)(x² + 1)<sup>5/2</sup> − (1/3)(x² + 1)<sup>3/2</sup> + C</b></p>
<p><b>E. Making a 1.</b> ∫dx/(4 + x²). Factor out the 4: ¼∫dx/(1 + (x/2)²). With u = x/2, dx = 2 du: <b>½ arctan(x/2) + C</b>.</p>
<h2 id="deep-su-line">Linear insides: do them in your head</h2>
<p>If F is an antiderivative of f, then ∫f(ax + b) dx = <b>(1/a)F(ax + b) + C</b>. For example, ∫e<sup>3x − 1</sup> dx = ⅓e<sup>3x − 1</sup> + C and ∫dx/(2x + 5) = ½ ln|2x + 5| + C. This works <i>only</i> when the inside is linear.</p>
<h2 id="deep-su-wrong">Three signs that u is wrong</h2>
<ul><li>An x is left over and you cannot replace it using u.</li><li>The new integral looks worse than the old one.</li><li>You needed to "borrow" a factor of x. You may borrow constants only.</li></ul>
'''

# ============ unit page ============
T['c1:10-the-definite-integral-and-the-fundamental-theorem'] = f'''
<h2 id="deep-unit">How to study this unit</h2>
<ol><li>Do one Riemann sum by hand with four strips, and one full limit. After that, let the theorem do the work, but remember what it is computing.</li><li>Say aloud which object you have: a number, a function, or a family.</li><li>Practice substitution every day. Write u, du and the new limits on separate lines.</li><li>Estimate each definite integral from its graph before you calculate it.</li></ol>
<h2 id="deep-unit-which">Which tool?</h2>
{table([['You see', 'Use'], ['a table of values, or no formula', link('area-and-riemann-sums', 'Riemann sum')], ['lines, circles, or symmetry', link('the-definite-integral', 'Geometry and properties')], ['d/dx of an integral', link('the-fundamental-theorem-of-calculus-part-1', 'Part 1')], ['an integrand from the table', link('the-fundamental-theorem-of-calculus-part-2', 'Part 2')], ['an inside function and its derivative', link('integration-by-substitution', 'Substitution')]])}
<h2 id="deep-unit-check">Check yourself</h2>
<p><b>1.</b> Left sum for x² on [0, 2] with n = 2. &nbsp; <b>2.</b> {I('0', '2')}(3x² − 1) dx. &nbsp; <b>3.</b> d/dx {I('0', 'x²')}e<sup>t</sup> dt. &nbsp; <b>4.</b> {I('−3', '3')}(x³ + 2) dx. &nbsp; <b>5.</b> {I('0', '1')}xe<sup>x²</sup> dx. &nbsp; <b>6.</b> {I('1', '5')}f = 7 and {I('3', '5')}f = 4. Find {I('1', '3')}f.</p>
<p><b>Answers:</b> 1; 6; 2xe<sup>x²</sup>; 12; (e − 1)/2 ≈ 0.859; 3.</p>
'''
write('c1u10.json', T)
