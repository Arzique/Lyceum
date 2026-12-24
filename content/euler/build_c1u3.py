# builds c1u3.json: long-form "in depth" sections for Euler, Calculus I unit 3 (Differentiation Rules). Run from this folder.
from c1_draw import *

T = {}


def box(x, y, w, h, fill, stroke):
    return '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" style="fill:%s;stroke:%s;stroke-width:1.6"/>' % (x, y, w, h, fill, stroke)


FT, FA, FP, FS = 'rgba(45,212,191,.16)', 'rgba(251,191,36,.20)', 'rgba(244,114,182,.28)', 'rgba(56,189,248,.18)'

# ============ 1. power, sum, constant multiple ============
s = box(60, 40, 180, 180, FT, TEAL) + box(240, 40, 34, 180, FA, AMB) + box(60, 220, 180, 34, FA, AMB) + box(240, 220, 34, 34, FP, PINK)
s += tx(150, 136, 'x²', 'ti') + tx(150, 30, 'x', 'tx') + tx(257, 30, 'h', 'tx') + tx(46, 136, 'x', 'tx') + tx(46, 242, 'h', 'tx') + tx(150, 242, 'x · h', 'sm') + tx(257, 136, 'x·h', 'sm') + tx(257, 242, 'h²', 'sm')
s += tx(330, 66, 'new area − old area', 'ti', 'start') + tx(330, 90, '= two strips + corner', 'tx', 'start') + tx(330, 114, '= 2xh + h²', 'tx', 'start') + tx(330, 154, 'divide by h:  2x + h', 'tx', 'start') + col(330, 188, 'let h → 0:  2x', TEAL, 'start', 14) + tx(330, 224, 'The corner is h² in size, so after', 'sm', 'start') + tx(330, 241, 'dividing by h it still goes to 0.', 'sm', 'start')
a1 = fig(s, 660, 272, 'A square of side x grows to side x plus h by adding two thin strips and a small corner square',
         '<b>Figure 1.</b> Why (x²)′ = 2x. A square of side x grows along two edges. Each edge has length x, and 2x is the total.')
f = lambda x: x ** 3 - 3 * x * x - 9 * x + 5
p = plot(60, 24, 330, 250, (-3, 5), (-28, 16), ints(-3, 5), ints(-20, 10, 10))
p.curve(f, -3, 5, 160)
s = p.s + ''.join(seg(p.X(v) - 34, p.Y(f(v)), p.X(v) + 34, p.Y(f(v)), PINK, 2.2) + dot(p.X(v), p.Y(f(v)), 'dt2') for v in (-1, 3))
s += tx(p.X(-1) + 6, p.Y(10) - 9, '(−1, 10)', 'sm') + tx(p.X(3), p.Y(-22) + 16, '(3, −22)', 'sm')
s += tx(420, 66, 'y = x³ − 3x² − 9x + 5', 'ti', 'start') + tx(420, 96, 'y′ = 3x² − 6x − 9', 'tx', 'start') + tx(420, 120, '= 3(x − 3)(x + 1)', 'tx', 'start') + col(420, 156, 'y′ = 0 at x = −1 and x = 3', PINK, 'start') + tx(420, 190, 'The level points are found', 'sm', 'start') + tx(420, 207, 'without drawing the curve.', 'sm', 'start')
a2 = fig(s, 660, 304, 'A cubic curve with short horizontal tangent segments at the points minus 1, 10 and 3, minus 22',
         '<b>Figure 2.</b> Setting the derivative to 0 finds every level point of a polynomial.')
p = plot(60, 24, 300, 230, (-3, 2.2), (0, 8), ints(-3, 2), ints(2, 8, 2))
p.curve(math.exp, -3, math.log(8), 140)
s = p.s
for v, c in ((0, SKY), (1.5, AMB)):
    y = math.exp(v)
    s += seg(p.X(v - 1), p.Y(0), p.X(v), p.Y(y), c, 2) + seg(p.X(v), p.Y(0), p.X(v), p.Y(y), c, 1.6, '4 3') + dot(p.X(v), p.Y(y), 'dt2')
s += tx(390, 62, 'y = eˣ', 'ti', 'start') + tx(390, 90, 'At every point:', 'tx', 'start') + col(390, 116, 'slope = height', TEAL, 'start', 14) + tx(390, 152, 'So the tangent line drops to the', 'sm', 'start') + tx(390, 169, 'x-axis exactly 1 unit to the left', 'sm', 'start') + tx(390, 186, 'of the point, wherever it is.', 'sm', 'start')
a3 = fig(s, 660, 284, 'The exponential curve with tangent lines at x equals 0 and x equals 1.5, each meeting the x-axis one unit to the left of its point',
         '<b>Figure 3.</b> The function eˣ is its own derivative. Its slope at a point equals its height there.')
T['c1:the-power-sum-and-constant-multiple-rules'] = f'''
<h2 id="deep-pr-why">Why the exponent comes down</h2>
{a1}
<p>A cube of side x grows on three faces, each of area x². That gives (x³)′ = 3x². In general xⁿ has n factors, and changing one of them while the other n − 1 stay fixed gives x<sup>n−1</sup>. There are n ways to choose that factor, so the total is <b>nx<sup>n−1</sup></b>.</p>
<h2 id="deep-pr-linear">Why sums and constants are easy</h2>
<p>If one height is made of two parts, its rate of change is the sum of the two rates. If every height is multiplied by 5, every rise is multiplied by 5 and every run stays the same, so each slope is multiplied by 5. A constant added on the end moves the graph up and changes no slope.</p>
<h2 id="deep-pr-steps">A routine that works every time</h2>
<ol><li><b>Rewrite.</b> Turn roots and fractions into powers. Multiply out products. Split fractions with one term below.</li><li><b>Differentiate</b> term by term.</li><li><b>Rewrite back</b> if the question used roots and fractions.</li></ol>
<p><b>Example.</b> y = (2x³ − 5√x + 1)/x.</p>
<p>1. y = 2x² − 5x<sup>−1/2</sup> + x<sup>−1</sup><br>2. y′ = 4x + (5/2)x<sup>−3/2</sup> − x<sup>−2</sup><br>3. y′ = <b>4x + 5/(2x√x) − 1/x²</b></p>
<p>Watch the coefficient's place. In 1/(3x²) the 3 stays below: (1/3)x<sup>−2</sup> → −(2/3)x<sup>−3</sup> = −2/(3x³).</p>
<h2 id="deep-pr-lines">Tangent and normal line problems</h2>
{a2}
<p><b>A. Parallel to a given line.</b> Where is the tangent to y = x√x parallel to y = 1 + 3x? Set the slopes equal: (3/2)√x = 3 gives x = 4. The point is (4, 8) and the line is <b>y = 3x − 4</b>.</p>
<p><b>B. Normal line.</b> At x = 4 on y = √x the tangent slope is 1/(2·2) = 1/4. The normal slope is −4, so the normal line is <b>y = −4x + 18</b>.</p>
<p><b>C. Find the coefficients.</b> y = ax² + bx has tangent y = 3x − 2 at (1, 1). The point gives a + b = 1. The slope gives 2a + b = 3. Subtract to get <b>a = 2, b = −1</b>.</p>
<h2 id="deep-pr-exp">The one new function: eˣ</h2>
{a3}
<p><b>D.</b> y = eˣ − 3x is level where eˣ = 3, so at <b>x = ln 3</b>.</p>
<h2 id="deep-pr-geo">A check from geometry</h2>
<p>The volume of a sphere is V = (4/3)πr³, and V′ = 4πr² is its surface area. That is no accident. Growing the radius by a little adds a thin shell, and the shell's volume is about surface area times thickness. For a circle, A = πr² gives A′ = 2πr, the circumference, for the same reason.</p>
'''

# ============ 2. product rule ============
s = box(60, 46, 210, 130, FT, TEAL) + box(270, 46, 44, 130, FA, AMB) + box(60, 176, 210, 32, FS, SKY) + box(270, 176, 44, 32, FP, PINK)
s += tx(165, 116, 'f · g', 'ti') + tx(165, 36, 'f', 'tx') + tx(292, 36, 'Δf', 'tx') + tx(46, 116, 'g', 'tx') + tx(42, 197, 'Δg', 'tx') + tx(292, 116, 'g·Δf', 'sm') + tx(165, 197, 'f·Δg', 'sm') + tx(292, 197, 'ΔfΔg', 'sm')
s += tx(360, 62, 'growth of the area', 'ti', 'start') + col(360, 92, 'g · Δf   right strip', AMB, 'start') + col(360, 116, 'f · Δg   bottom strip', SKY, 'start') + col(360, 140, 'Δf · Δg   corner', PINK, 'start') + tx(360, 174, 'Divide by h and let h → 0.', 'tx', 'start') + tx(360, 194, 'The strips give f′g + fg′.', 'tx', 'start') + tx(360, 214, 'The corner gives f′ · 0 = 0.', 'tx', 'start')
b1 = fig(s, 660, 232, 'A rectangle with sides f and g growing by delta f and delta g, adding a right strip, a bottom strip and a small corner',
         '<b>Figure 1.</b> The product rule is the growth of a rectangle. The guess f′g′ counts only the corner, the one piece that disappears.')
p = plot(60, 34, 280, 200, (0, 6), (0, 6), ints(0, 6), ints(0, 6))
p.line(0, 1, 4, 5, 'c1').line(4, 5, 6, 2, 'c1').line(0, 5, 6, 2, 'c2')
s = p.s + col(p.X(2.6), p.Y(4.55), 'f', TEAL, 'middle', 15) + col(p.X(.9), p.Y(5.05), 'g', AMB, 'middle', 15)
s += L(p.X(2), 34, p.X(2), 234, 'gh') + dot(p.X(2), p.Y(3)) + dot(p.X(2), p.Y(4), 'dt2')
s += tx(370, 60, 'Read four numbers at x = 2', 'ti', 'start') + col(370, 90, 'f(2) = 3     f′(2) = 1', TEAL, 'start') + col(370, 114, 'g(2) = 4     g′(2) = −1/2', AMB, 'start') + tx(370, 152, '(fg)′(2) = 1 · 4 + 3 · (−1/2)', 'tx', 'start') + tx(370, 174, '= 5/2', 'ti', 'start')
b2 = fig(s, 660, 262, 'Graphs of two functions made of straight pieces, with the heights at x equals 2 marked',
         '<b>Figure 2.</b> A graph version of the product rule. Heights and slopes are all you need. No formula for f or g is given.')
T['c1:the-product-rule'] = f'''
<h2 id="deep-pd-pic">The rule in one picture</h2>
{b1}
<p>Units give the same warning about f′g′. Suppose f is a price in dollars per item and g is a number of items, both changing over months. Then fg is in dollars and its rate must be in dollars per month. Both f′g and fg′ have that unit. The product f′g′ is in dollars per month <i>squared</i>, so it cannot be the answer.</p>
<h2 id="deep-pd-layout">A layout that prevents slips</h2>
<p>Write four lines before you combine anything. For y = (x² − 3x)eˣ:</p>
<p>f = x² − 3x &nbsp; f′ = 2x − 3<br>g = eˣ &nbsp; g′ = eˣ</p>
<p>y′ = (2x − 3)eˣ + (x² − 3x)eˣ = <b>eˣ(x² − x − 3)</b></p>
<p>Factor out eˣ at the end. Since eˣ is never 0, the level points come from the polynomial alone.</p>
<h2 id="deep-pd-graph">From a graph or a table</h2>
{b2}
<p><b>A.</b> h(x) = x²g(x), with g(3) = 4 and g′(3) = −2. Then h′(x) = 2x·g(x) + x²·g′(x), so h′(3) = 6·4 + 9·(−2) = <b>6</b>. The factor x² has its own derivative and is easy to forget.</p>
<h2 id="deep-pd-real">Two effects at once</h2>
<p><b>B. Revenue.</b> A shop sells 400 items a month at $50. The price is rising $2 a month and sales are falling 10 items a month. With R = pq:</p>
<p>R′ = p′q + pq′ = 2·400 + 50·(−10) = 800 − 500 = <b>+$300 per month</b></p>
<p>The price rise brings in $800 a month and the lost sales cost $500. The rule adds the two effects.</p>
<p><b>C. Area.</b> A rectangle is 12 cm wide and 5 cm tall. The width grows 2 cm/s and the height shrinks 1 cm/s. A′ = 2·5 + 12·(−1) = <b>−2 cm²/s</b>. The area is falling even though the width grows faster than the height shrinks, because the long side multiplies the shrinking.</p>
<h2 id="deep-pd-ex">Longer examples</h2>
<p><b>D. Tangent line.</b> y = xeˣ has y′ = eˣ(1 + x). At x = 1 the point is (1, e) and the slope is 2e, so <b>y = 2ex − e</b>. The curve is level at x = −1.</p>
<p><b>E. A pattern.</b> The derivatives of xeˣ are (x + 1)eˣ, (x + 2)eˣ, (x + 3)eˣ. Each step adds one more eˣ, so the nth derivative is <b>(x + n)eˣ</b>.</p>
<p><b>F. Squares.</b> With g = f the rule gives (f²)′ = f′f + ff′ = <b>2f·f′</b>. For f = x² + 1 this is 2(x² + 1)(2x), and you will meet it again as the chain rule.</p>
<p><b>G. A constant factor needs no product rule.</b> (7 sin x)′ = 7 cos x. The rule still works, with an extra term 0·sin x, but it wastes time.</p>
'''

# ============ 3. quotient rule ============
q = lambda x: x / (x * x + 1)
p = plot(60, 30, 340, 200, (-5, 5), (-.7, .7), ints(-5, 5), [(-.5, '−0.5'), (.5, '0.5')])
p.curve(q, -5, 5, 200)
s = p.s
for v in (-1, 1): s += L(p.X(v), 30, p.X(v), 230, 'gh') + seg(p.X(v) - 24, p.Y(q(v)), p.X(v) + 24, p.Y(q(v)), PINK, 2.2) + dot(p.X(v), p.Y(q(v)), 'dt2')
s += tx(p.X(-3), 24, 'falling', 'sm') + tx(p.X(0), 24, 'rising', 'sm') + tx(p.X(3), 24, 'falling', 'sm')
s += tx(425, 64, 'y = x/(x² + 1)', 'ti', 'start') + tx(425, 94, 'y′ = (1 − x²)/(x² + 1)²', 'tx', 'start') + tx(425, 130, 'The bottom is always positive,', 'sm', 'start') + tx(425, 147, 'so the top alone decides the sign.', 'sm', 'start') + tx(425, 180, 'y′ &gt; 0 when −1 &lt; x &lt; 1', 'tx', 'start') + col(425, 204, 'y′ = 0 at x = ±1', PINK, 'start')
c1 = fig(s, 660, 256, 'The curve x over x squared plus 1, rising between minus 1 and 1 and falling outside, with level tangents at both points',
         '<b>Figure 2.</b> After the quotient rule, g² is positive. Read the sign of the slope from the numerator.')


def node(x, y, w, a, b, c):
    return box(x, y, w, 50, 'none', c) + tx(x + w / 2, y + 21, a, 'ti') + tx(x + w / 2, y + 39, b, 'sm')


s = tx(330, 24, 'Before using the quotient rule, look at the bottom', 'ti')
for i, (a, b, cc, d, e) in enumerate((('one term', '(x³ + 2x)/x²', TEAL, 'split it', 'x + 2x⁻¹'), ('it cancels', '(x² − 9)/(x − 3)', TEAL, 'simplify', 'x + 3, x ≠ 3'), ('a constant', '(x² + 5x)/7', TEAL, 'pull it out', '(1/7)(x² + 5x)'), ('a real sum', 'x²/(x + 4)', PINK, 'quotient rule', '(x² + 8x)/(x + 4)²'))):
    x = 20 + 158 * i
    s += node(x, 44, 146, a, b, SKY) + arr(x + 73, 96, x + 73, 130, '#94a3b8', 2, 8) + node(x, 134, 146, d, e, cc)
c2 = fig(s, 660, 200, 'Four cases for the denominator: one term, something that cancels, a constant, or a genuine sum; only the last needs the quotient rule',
         '<b>Figure 1.</b> Three of the four cases never need the rule.')
T['c1:the-quotient-rule'] = f'''
<h2 id="deep-qr-first">Do you need it at all?</h2>
{c2}
<h2 id="deep-qr-why">Where the rule comes from, without the chain rule</h2>
<p>Call the quotient q = f/g. Then f = qg, which is a product:</p>
<p>f′ = q′g + qg′, so q′ = (f′ − qg′)/g</p>
<p>Put q = f/g back in and multiply top and bottom by g: <b>q′ = (f′g − fg′)/g²</b>.</p>
<p>The minus sign makes sense. A bigger bottom makes a fraction smaller, so growth in g has to count against q.</p>
<h2 id="deep-qr-recip">The reciprocal rule</h2>
<p>When the top is 1, f′ = 0 and only one term is left: <b>(1/g)′ = −g′/g²</b>.</p>
<p>(1/(x² + 5))′ = −2x/(x² + 5)². The same shortcut proves the power rule for negative exponents: (1/xⁿ)′ = −nx<sup>n−1</sup>/x<sup>2n</sup> = −nx<sup>−n−1</sup>.</p>
<h2 id="deep-qr-steps">Careful steps</h2>
<p><b>Example.</b> y = (3x − 2)/(x² + 1).</p>
<p>1. Bottom times derivative of top: (x² + 1)(3)<br>2. Minus top times derivative of bottom, <i>in parentheses</i>: −(3x − 2)(2x)<br>3. All over the bottom squared.</p>
<p>y′ = (3x² + 3 − 6x² + 4x)/(x² + 1)² = <b>(−3x² + 4x + 3)/(x² + 1)²</b></p>
<p>The slip to watch for is +(−4x) in place of +4x. The minus sign applies to the whole second product.</p>
<p><b>Quick check.</b> At x = 0 the formula gives 3. Near 0 the bottom is almost 1, so y is almost 3x − 2, whose slope is 3. They agree.</p>
<h2 id="deep-qr-sign">Reading the answer</h2>
{c1}
<h2 id="deep-qr-ex">Worked problems</h2>
<p><b>A. Drug concentration.</b> c(t) = 5t/(t² + 4) mg/L after t hours. c′ = (5(t² + 4) − 5t·2t)/(t² + 4)² = 5(4 − t²)/(t² + 4)². The level rises until <b>t = 2 h</b>, where c = 10/8 = 1.25 mg/L, and falls after that.</p>
<p><b>B. Average cost.</b> Making x items costs C(x) = 400 + 10x + 0.01x² dollars. The average cost A = C/x has A′ = (xC′ − C)/x². It is 0 when <b>C′ = C/x</b>, so average cost is lowest where the cost of one more item equals the average. Here A = 400/x + 10 + 0.01x, so A′ = 0 at x = 200. Both numbers are $14 there.</p>
<p><b>C. Level tangent.</b> y = eˣ/(1 + x²) gives y′ = eˣ(1 + x² − 2x)/(1 + x²)² = eˣ(x − 1)²/(1 + x²)². The slope is 0 at x = 1 and positive everywhere else. The curve pauses and keeps rising, so a level tangent is not always a peak.</p>
<p><b>D. Percent thinking.</b> f/g grows when f′/f is bigger than g′/g. If a country's debt grows 3% a year and its population 1% a year, debt per person grows about <b>2% a year</b>.</p>
'''

# ============ 4. trig derivatives ============
p1 = plot(60, 34, 380, 120, (0, 2 * pi), (-1.25, 1.25), [], [(-1, '−1'), (1, '1')])
p1.curve(math.sin, 0, 2 * pi, 160)
tk = [(pi / 2, 'π/2'), (pi, 'π'), (3 * pi / 2, '3π/2'), (2 * pi, '2π')]
p2 = plot(60, 190, 380, 120, (0, 2 * pi), (-1.25, 1.25), tk, [(-1, '−1'), (1, '1')])
p2.curve(math.cos, 0, 2 * pi, 160, 'c2')
s = p1.s + p2.s + tx(66, 26, 'y = sin x', 'ti', 'start') + tx(66, 182, 'y = cos x, the slopes of sin x', 'ti', 'start')
for v in (0, pi / 2, pi, 3 * pi / 2, 2 * pi):
    m = math.cos(v); dx = 20 if abs(m) < .5 else 14; k = m * (p1.Y(0) - p1.Y(1)) / (p1.X(1) - p1.X(0))
    s += L(p1.X(v), 34, p1.X(v), 310, 'gh') + seg(p1.X(v) - dx, p1.Y(math.sin(v)) + k * dx, p1.X(v) + dx, p1.Y(math.sin(v)) - k * dx, PINK, 2.4) + dot(p2.X(v), p2.Y(m), 'dt2')
for y, a, b in ((60, 'x = 0', 'slope 1, cos = 1'), (110, 'x = π/2', 'top: slope 0'), (160, 'x = π', 'steepest fall: slope −1'), (210, 'x = 3π/2', 'bottom: slope 0'), (260, 'x = 2π', 'slope 1 again')):
    s += tx(476, y, a, 'ti', 'start') + tx(476, y + 18, b, 'tx', 'start')
d1 = fig(s, 660, 336, 'The sine curve above the cosine curve; at each quarter turn the slope of sine equals the height of cosine',
         '<b>Figure 1.</b> Read the slopes of sin x at the quarter points: 1, 0, −1, 0, 1. Those are the heights of cos x.')
s = ''
P = {'sin x': (140, 46), 'cos x': (290, 46), '−sin x': (290, 156), '−cos x': (140, 156)}
for (n, (x, y)), cc in zip(P.items(), (TEAL, AMB, TEAL, AMB)): s += box(x - 44, y - 20, 88, 40, 'none', cc) + tx(x, y + 5, n, 'ti')
s += arr(186, 46, 244, 46, PINK) + arr(290, 68, 290, 134, PINK) + arr(244, 156, 186, 156, PINK) + arr(140, 134, 140, 68, PINK)
s += tx(215, 105, 'd/dx', 'sm') + tx(390, 50, 'Four steps bring you back.', 'ti', 'start') + tx(390, 80, 'For the nth derivative, divide n', 'tx', 'start') + tx(390, 100, 'by 4 and keep the remainder.', 'tx', 'start') + tx(390, 134, '99 = 4 · 24 + 3', 'tx', 'start') + col(390, 156, 'three steps from sin x: −cos x', TEAL, 'start')
d2 = fig(s, 660, 196, 'A cycle: sine to cosine to minus sine to minus cosine and back to sine, each arrow a derivative',
         '<b>Figure 2.</b> The cycle of four. Follow an arrow to differentiate.')
T['c1:derivatives-of-trigonometric-functions'] = f'''
<h2 id="deep-tr-see">See it before you prove it</h2>
{d1}
<p>The same reading explains the minus sign for cosine. Just after x = 0, cos x starts to fall, so its derivative must be negative there, and −sin x is.</p>
<h2 id="deep-tr-cycle">Higher derivatives go in a circle</h2>
{d2}
<h2 id="deep-tr-derive">Getting the other four yourself</h2>
<p>If you forget one on a test, write it with sin and cos.</p>
<p><b>sec x = 1/cos x.</b> The reciprocal rule gives −(−sin x)/cos²x = (1/cos x)(sin x/cos x) = <b>sec x tan x</b>.</p>
<p><b>csc x = 1/sin x.</b> −cos x/sin²x = <b>−csc x cot x</b>.</p>
<p>tan and cot come from the quotient rule and sin²x + cos²x = 1.</p>
<h2 id="deep-tr-ex">Worked examples</h2>
<p><b>A. A spring.</b> A mass moves with x = 5 cos t (cm, s). Then v = −5 sin t and a = −5 cos t = −x. The acceleration always points back toward the center, and it is largest at the ends, where v = 0. The top speed is <b>5 cm/s</b>, at the center.</p>
<p><b>B. Level points.</b> y = x + 2 cos x has y′ = 1 − 2 sin x. It is 0 when sin x = 1/2, so at <b>x = π/6 and 5π/6</b>, plus full turns.</p>
<p><b>C. Tangent line.</b> At x = π/3, sec x = 2 and tan x = √3. The slope of y = sec x is 2√3, so the tangent is <b>y − 2 = 2√3(x − π/3)</b>.</p>
<p><b>D. Quotient with an identity.</b> y = sec x/(1 + tan x):</p>
<p>y′ = (sec x tan x(1 + tan x) − sec x·sec²x)/(1 + tan x)²</p>
<p>Factor out sec x. The rest is tan x + tan²x − sec²x, and tan²x − sec²x = −1. So <b>y′ = sec x(tan x − 1)/(1 + tan x)²</b>, which is 0 where tan x = 1.</p>
<p><b>E. Product.</b> y = x² cos x gives y′ = 2x cos x − x² sin x = <b>x(2 cos x − x sin x)</b>.</p>
<h2 id="deep-tr-forms">When your answer does not match the key</h2>
<p>Trigonometric answers have many equal forms. Someone else's sec²x may be your 1 + tan²x. Before deciding you are wrong, put x = 1 (in radians) into both. If the numbers agree to several digits, the forms are almost certainly equal.</p>
<h2 id="deep-tr-rad">What goes wrong in degrees</h2>
<p>One degree is π/180 of a radian, so a sine graph drawn against degrees is stretched sideways about 57 times. All its slopes shrink by that factor. The slope at 0 is then 0.01745, not 1. Set the calculator to radians for the whole of calculus.</p>
'''

# ============ 5. special limits ============
R = 210; O = (60, 250); t = D(40)
Px, Py = O[0] + R * math.cos(t), O[1] - R * math.sin(t); Tx, Ty = O[0] + R, O[1] - R * math.tan(t)
s = '<polygon points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" style="fill:%s;stroke:%s;stroke-width:1.8"/>' % (O[0], O[1], O[0] + R, O[1], Tx, Ty, FA, AMB)
s += '<path d="M%.1f %.1f L%.1f %.1f A%d %d 0 0 0 %.1f %.1f Z" style="fill:%s;stroke:%s;stroke-width:2"/>' % (O[0], O[1], O[0] + R, O[1], R, R, Px, Py, FS, SKY)
s += '<polygon points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" style="fill:%s;stroke:%s;stroke-width:1.8"/>' % (O[0], O[1], O[0] + R, O[1], Px, Py, FT, TEAL)
s += '<path d="M%.1f %.1f A34 34 0 0 0 %.1f %.1f" style="fill:none;stroke:#94a3b8;stroke-width:1.5"/>' % (O[0] + 34, O[1], O[0] + 34 * math.cos(t), O[1] - 34 * math.sin(t))
s += seg(Px, Py, Px, O[1], PINK, 1.8, '4 3') + tx(O[0] + 48, O[1] - 14, 'x', 'ti') + tx(O[0] + R / 2, O[1] + 18, '1', 'tx') + col(Px - 7, O[1] - 50, 'sin x', PINK, 'end') + col(Tx + 8, O[1] - 80, 'tan x', AMB, 'start')
s += tx(370, 74, 'three areas, smallest to largest', 'ti', 'start') + col(370, 106, 'triangle inside:  ½ sin x', TEAL, 'start') + col(370, 132, 'sector:  ½ x', SKY, 'start') + col(370, 158, 'triangle outside:  ½ tan x', AMB, 'start') + tx(370, 194, 'As x shrinks, all three look alike,', 'sm', 'start') + tx(370, 211, 'so sin x, x and tan x agree.', 'sm', 'start')
e1 = fig(s, 660, 284, 'A unit circle sector of angle x with a smaller triangle inside it and a larger right triangle around it',
         '<b>Figure 1.</b> The three areas behind the squeeze. The inside triangle has base 1 and height sin x.')
p = plot(60, 24, 360, 190, (-3.2, 3.2), (-.3, 1.25), [(-pi, '−π'), (-pi / 2, '−π/2'), (pi / 2, 'π/2'), (pi, 'π')], [(0, '0'), (1, '1')])
sc = lambda x: math.sin(x) / x if x else 1
p.curve(math.cos, -1.85, 1.85, 120, 'c3').line(-3.2, 1, 3.2, 1, 'gh').curve(sc, -3.2, 3.2, 200)
s = p.s + hole(p.X(0), p.Y(1)) + col(450, 62, 'y = (sin x)/x', TEAL, 'start') + col(450, 88, 'y = cos x', PINK, 'start') + tx(450, 114, 'y = 1 (dashed)', 'tx', 'start') + tx(450, 150, 'The curve sits between them', 'sm', 'start') + tx(450, 167, 'and has a hole at height 1.', 'sm', 'start')
e2 = fig(s, 660, 242, 'The graph of sine x over x lies between cosine x and the line y equals 1 near 0, with an open circle at 0, 1',
         '<b>Figure 2.</b> The squeeze as a graph. Neither ceiling nor floor leaves any other choice at x = 0.')
T['c1:two-special-trigonometric-limits'] = f'''
<h2 id="deep-sl-pic">The squeeze, drawn</h2>
{e1}
{e2}
<h2 id="deep-sl-num">The numbers agree</h2>
{table([['x (radians)', '(sin x)/x', '(1 − cos x)/x', '(1 − cos x)/x²'], ['0.5', '0.95885', '0.24483', '0.48967'], ['0.1', '0.99833', '0.04996', '0.49958'], ['0.01', '0.99998', '0.00500', '0.50000']])}
<p>The last column is a third limit worth knowing: <b>(1 − cos x)/x² → 1/2</b>. The top shrinks like x², which is why dividing by only one x gives 0.</p>
<h2 id="deep-sl-how">A method for the whole family</h2>
<ol><li>Substitute first. If you do not get 0/0, you are done.</li><li>Change tan, cot, sec and csc into sin and cos.</li><li>Under each sine, build a copy of what is <i>inside</i> it. Multiply and divide to keep the value the same.</li><li>Collect the leftover factors and take their limit.</li></ol>
<p><b>Example.</b> lim<sub>x→0</sub> x cot 3x = lim x·cos 3x/sin 3x = lim (3x/sin 3x)·(1/3)·cos 3x = 1·(1/3)·1 = <b>1/3</b>.</p>
<h2 id="deep-sl-ex">Harder examples</h2>
<p><b>A. The inside is not just kx.</b> lim<sub>x→2</sub> sin(x² − 4)/(x − 2). The inside goes to 0, so put x² − 4 underneath: [sin(x² − 4)/(x² − 4)]·(x + 2) → 1·4 = <b>4</b>.</p>
<p><b>B. Factor the bottom.</b> lim<sub>x→1</sub> sin(x − 1)/(x² + x − 2) = [sin(x − 1)/(x − 1)]·1/(x + 2) → <b>1/3</b>.</p>
<p><b>C. Two limits together.</b> (tan x − sin x)/x³ = [(sin x)/x]·[(1 − cos x)/x²]·(1/cos x) → 1·(1/2)·1 = <b>1/2</b>.</p>
<p><b>D. In disguise.</b> lim<sub>x→∞</sub> x sin(1/x). Let t = 1/x, so t → 0 and the expression is (sin t)/t → <b>1</b>.</p>
<p><b>E. Shift first.</b> lim<sub>x→π</sub> (sin x)/(x − π). With t = x − π, sin(t + π) = −sin t, so the limit is <b>−1</b>. This is also the slope of sin x at π.</p>
<p><b>F. Not this limit at all.</b> lim<sub>x→∞</sub> (sin x)/x = <b>0</b>. The top stays between −1 and 1 while the bottom grows.</p>
<h2 id="deep-sl-small">Small angles in physics and engineering</h2>
<p>For small x in radians, sin x ≈ x and cos x ≈ 1 − x²/2. At 10° = 0.1745 rad, sin x = 0.1736, an error of only 0.5%. This is why a pendulum with small swings has a simple formula for its period, and why it stops being accurate for large ones.</p>
'''

# ============ unit page ============
T['c1:03-differentiation-rules'] = '''
<h2 id="deep-unit">How to study this unit</h2>
<ol><li>Learn the rules by writing them, not by rereading. Put all six trig derivatives, the product rule and the quotient rule on a blank page from memory each day.</li><li>For ten mixed functions, write only the <i>first step</i>: rewrite, expand, split, product or quotient. Choosing well saves more time than fast algebra.</li><li>Then differentiate all ten and check three of them with numbers: compare your f′(1) with (f(1.001) − f(0.999))/0.002.</li><li>Do the product and quotient rules from a table of values too. Tests like that form because it cannot be done by copying a pattern.</li></ol>
<h2 id="deep-unit-pick">Which rule first?</h2>
<div class="cm-tw"><table><thead><tr><th>You see</th><th>First step</th></tr></thead><tbody><tr><td>roots, or x in a denominator by itself</td><td>rewrite as powers</td></tr><tr><td>one term on the bottom</td><td>split the fraction</td></tr><tr><td>a product of short polynomials</td><td>multiply out</td></tr><tr><td>a polynomial times eˣ, sin x or cos x</td><td>product rule</td></tr><tr><td>a sum on the bottom that does not cancel</td><td>quotient rule</td></tr><tr><td>1 over something</td><td>reciprocal rule, −g′/g²</td></tr><tr><td>a number times or divided into a function</td><td>pull the number out</td></tr><tr><td>a limit with sin of something small</td><td>match the bottom to the inside</td></tr><tr><td>a function inside another, like sin 3x</td><td>wait for the chain rule in unit 4</td></tr></tbody></table></div>
<h2 id="deep-unit-check">Check yourself</h2>
<p><b>1.</b> y = (x² − 1)/√x, find y′. &nbsp; <b>2.</b> Where is y = x²eˣ level? &nbsp; <b>3.</b> Slope of y = 2x/(x² + 1) at x = 0. &nbsp; <b>4.</b> Slope of y = x sin x at x = π. &nbsp; <b>5.</b> lim<sub>x→0</sub> (sin 6x)/(sin 2x) &nbsp; <b>6.</b> The 50th derivative of cos x. &nbsp; <b>7.</b> f(1) = 4, f′(1) = 2, g(1) = 2, g′(1) = 3. Find (f/g)′(1).</p>
<p><b>Answers:</b> (3/2)√x + 1/(2x√x); x = 0 and x = −2; 2; −π; 3; −cos x; (2·2 − 4·3)/4 = −2.</p>
'''
write('c1u3.json', T)
