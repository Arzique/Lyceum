# builds c1u6.json: long-form "in depth" sections for Euler, Calculus I unit 6 (Related Rates and Approximation). Run from this folder.
from c1_draw import *

T = {}
FT, FA, FP, FS = 'rgba(45,212,191,.12)', 'rgba(251,191,36,.14)', 'rgba(244,114,182,.16)', 'rgba(56,189,248,.14)'
GRY = '#94a3b8'


def poly(pts, fill, stroke='none', w=1.6):
    return '<polygon points="%s" style="fill:%s;stroke:%s;stroke-width:%s;stroke-linejoin:round"/>' % (' '.join('%.1f,%.1f' % q for q in pts), fill, stroke, w)


def para(p, pts, color, w=2.6, dash=''):
    return '<polyline points="%s" style="fill:none;stroke:%s;stroke-width:%s;stroke-linejoin:round%s"/>' % (' '.join('%.1f,%.1f' % (p.X(x), p.Y(y)) for x, y in pts), color, w, ';stroke-dasharray:' + dash if dash else '')


def gr(p, f, a, b, color, w=2.6, dash='', n=160):
    return para(p, [(a + (b - a) * i / n, f(a + (b - a) * i / n)) for i in range(n + 1)], color, w, dash)


def sg(p, x1, y1, x2, y2, c, w=2, dash=''):
    return seg(p.X(x1), p.Y(y1), p.X(x2), p.Y(y2), c, w, dash)


# ============ 1. related rates ============
ox, oy, k = 60, 262, 22
s = seg(ox, 24, ox, oy, GRY, 2.4) + seg(ox, oy, 330, oy, GRY, 2.4)
for x, c in ((2, TEAL), (6, AMB), (9, PINK), (9.8, SKY)):
    y = math.sqrt(100 - x * x)
    s += seg(ox, oy - k * y, ox + k * x, oy, c, 2.6) + dot(ox, oy - k * y, 'dt', 3)
    v = x / y
    i = (2, 6, 9, 9.8).index(x)
    s += col(420, 108 + 28 * i, '%g ft' % x, c, 'middle', 14) + col(545, 108 + 28 * i, '%.2f ft/s down' % v, c, 'middle', 14)
s += tx(420, 78, 'base at', 'ti') + tx(545, 78, 'top moves', 'ti') + arr(290, 284, 330, 284, GRY) + tx(280, 288, 'base: 1 ft/s, always', 'sm', 'end')
s += tx(482, 238, 'dy/dt = −x/y, so the', 'tx') + tx(482, 256, 'top speeds up as y shrinks.', 'tx')
a1 = fig(s, 660, 304, 'A 10 foot ladder against a wall drawn at four moments, with the speed of the top at each one',
         '<b>Figure 1.</b> The 10 ft ladder at four moments. The base moves steadily, but the top does not.')
cx, top, bot = 160, 40, 270
sc = (bot - top) / 10
s = ''
hs = [10 * (i / 5) ** (1 / 3) for i in range(6)]
for i in range(1, 6):
    a, b = hs[i - 1], hs[i]
    s += poly([(cx - a / 2 * sc, bot - a * sc), (cx + a / 2 * sc, bot - a * sc), (cx + b / 2 * sc, bot - b * sc), (cx - b / 2 * sc, bot - b * sc)], FS if i % 2 else FT, SKY, 1.2)
s += seg(cx - 5 * sc, top, cx, bot, GRY, 2.6) + seg(cx + 5 * sc, top, cx, bot, GRY, 2.6) + tx(cx, 26, 'five equal volumes', 'ti')
p = plot(370, 40, 260, 230, (0, 140), (0, 10.5), ints(0, 120, 40), ints(0, 10, 5))
s += p.s + gr(p, lambda t: (24 * t / pi) ** (1 / 3), 0, 1, TEAL) + gr(p, lambda t: (24 * t / pi) ** (1 / 3), 1, 1000 * pi / 24, TEAL)
for i in range(1, 6): s += dot(p.X(1000 * pi / 24 * i / 5), p.Y(hs[i]), 'dt', 4)
s += tx(500, 26, 'depth h against time', 'ti') + tx(500, 300, 't (minutes)', 'sm') + tx(p.X(75), p.Y(4.6), 'dh/dt = 8/(πh²)', 'tx')
a2 = fig(s, 660, 312, 'A cone split into five layers of equal volume, thick at the bottom and thin at the top, beside the graph of depth against time',
         '<b>Figure 2.</b> The conical tank filling at 2 m³/min. Each layer takes the same time to fill, so the depth rises quickly at first and slowly near the wide top.')
T['c1:related-rates'] = f'''
<h2 id="deep-rr-pic">Two rates, one equation</h2>
{a1}
<p>A steady rate for one quantity rarely means a steady rate for the other. The derivative of the relating equation tells you the exchange rate between them, and that exchange rate depends on where you are.</p>
{a2}
<h2 id="deep-rr-eq">Finding the equation</h2>
<p>Most problems use one of these. Look for the shape first, then the numbers.</p>
{table([['What you see', 'Equation to start from', 'How to get down to one variable'], ['Right triangle, lengths change', 'x² + y² = z²', 'Leave it; find the third side at the instant'], ['Right triangle, an angle changes', 'tan θ = opposite/adjacent', 'Use the ratio that contains the fixed side'], ['Triangle with a changing angle', 'c² = a² + b² − 2ab cos θ', 'a and b are fixed'], ['Tank or trough', 'Volume formula', 'Similar triangles for the width'], ['Shadow', 'Similar triangles', 'Solve for the shadow length'], ['A formula from science', 'The formula itself', 'Use what is constant']])}
<h2 id="deep-rr-ex">Worked examples</h2>
<p><b>A. A trough.</b> A 5 m trough has triangular ends, 2 m wide at the top and 1 m deep. Water enters at 0.5 m³/min. How fast is it rising when it is 0.5 m deep?</p>
<p>1. At depth h the water is 2h wide, by similar triangles.<br>2. V = 5·½(2h)(h) = 5h²<br>3. dV/dt = 10h·dh/dt<br>4. 0.5 = 10(0.5)·dh/dt, so dh/dt = <b>0.1 m/min</b></p>
<p><b>B. A changing angle.</b> A kite stays 100 ft up while the wind carries it away at 8 ft/s. How fast does the string's angle with the ground change when 200 ft of string is out?</p>
<p>1. x is the horizontal distance: cot θ = x/100<br>2. −csc²θ·dθ/dt = (1/100)·dx/dt<br>3. sin θ = 100/200 = ½, so csc²θ = 4<br>4. dθ/dt = −8/400 = <b>−0.02 rad/s</b>, about −1.1° per second. The angle shrinks, as it should.</p>
<p><b>C. Law of cosines.</b> Two sides of a triangle are 12 m and 15 m. The angle between them grows at 2° per minute. How fast does the third side grow at 60°?</p>
<p>1. c² = 144 + 225 − 360 cos θ, so at 60° c² = 189 and c ≈ 13.75<br>2. 2c·dc/dt = 360 sin θ·dθ/dt<br>3. Use radians: 2° = π/90 ≈ 0.0349<br>4. dc/dt = 360(0.8660)(0.0349)/27.50 ≈ <b>0.40 m/min</b></p>
<p><b>D. A gas.</b> At constant temperature PV = C. When V = 600 cm³ and P = 150 kPa, the pressure rises at 20 kPa/min. The product rule gives P·dV/dt + V·dP/dt = 0. So dV/dt = −600(20)/150 = <b>−80 cm³/min</b>.</p>
<p><b>E. Two resistors.</b> 1/R = 1/R₁ + 1/R₂. With R₁ = 80 Ω rising at 0.3 Ω/s and R₂ = 100 Ω rising at 0.2 Ω/s, R = 44.4 Ω. Differentiate: R′/R² = R₁′/R₁² + R₂′/R₂². So R′ = 44.4²(0.3/6400 + 0.2/10000) ≈ <b>0.13 Ω/s</b>.</p>
<h2 id="deep-rr-check">Three checks before you finish</h2>
<ul><li><b>Sign.</b> Say the answer in words. "The angle is falling" should go with a negative number.</li><li><b>Units.</b> They come from the derivative: dV/dt in m³/min, dθ/dt in radians per unit time.</li><li><b>Size.</b> Move everything forward by a tiny time and see whether the change is believable. In A, 0.01 min adds 0.005 m³ over a surface of 5 m by 1 m, which is 0.001 m deep. That matches 0.1 m/min.</li></ul>
'''

# ============ 2. linear approximation ============
f = math.sqrt
l4 = lambda x: 2 + (x - 4) / 4
p = plot(50, 40, 260, 220, (0, 10), (0, 4), ints(0, 10, 2), ints(0, 4))
q = plot(385, 40, 240, 220, (3, 5), (1.7, 2.3), ints(3, 5), [(1.8, '1.8'), (2, '2.0'), (2.2, '2.2')])
s = p.s + gr(p, f, 0, 10, TEAL) + sg(p, 0, 1, 10, 3.5, PINK, 2.2) + dot(p.X(4), p.Y(2), 'dt2')
s += '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" style="fill:none;stroke:%s;stroke-width:1.6;stroke-dasharray:4 3"/>' % (p.X(3), p.Y(2.3), p.X(5) - p.X(3), p.Y(1.7) - p.Y(2.3), AMB)
s += q.s + gr(q, f, 3, 5, TEAL) + sg(q, 3, 1.75, 5, 2.25, PINK, 2.2) + dot(q.X(4), q.Y(2), 'dt2')
s += tx(180, 26, 'y = √x and its tangent at 4', 'ti') + tx(505, 26, 'the small box, enlarged', 'ti') + col(p.X(8.6), p.Y(3.55), 'L', PINK) + col(p.X(9), p.Y(2.6), '√x', TEAL)
b1 = fig(s, 660, 286, 'The square root curve with its tangent line at 4, and an enlargement in which the two are almost the same line',
         '<b>Figure 1.</b> Zoom in on a smooth curve and it straightens into its tangent line. That is why the estimate works, and why it only works nearby.')
p = plot(50, 22, 300, 240, (0, 3), (0, 6), [(1, 'x'), (2.2, 'x + dx')], [])
g = lambda x: .5 + .5 * x * x + .25 * x
m = lambda x: g(1) + 1.25 * (x - 1)
s = p.s + gr(p, g, 0, 2.85, TEAL) + sg(p, 0, m(0), 3, m(3), PINK, 2.2)
s += sg(p, 1, g(1), 2.2, g(1), GRY, 1.8) + sg(p, 2.2, g(1), 2.2, m(2.2), AMB, 4) + seg(p.X(2.2) + 7, p.Y(g(1)), p.X(2.2) + 7, p.Y(g(2.2)), SKY, 4)
s += dot(p.X(1), p.Y(g(1)), 'dt2') + dot(p.X(2.2), p.Y(g(2.2))) + tx(p.X(1.6), p.Y(g(1)) + 16, 'dx', 'tx')
s += col(p.X(2.2) - 8, p.Y(2.0), 'dy', AMB, 'end', 14) + col(p.X(2.2) + 16, p.Y(2.6), 'Δy', SKY, 'start', 14)
s += col(400, 70, 'dy = f′(x) dx', AMB, 'start', 15) + tx(400, 92, 'rise along the tangent line', 'tx', 'start') + col(400, 130, 'Δy = f(x + dx) − f(x)', SKY, 'start', 15) + tx(400, 152, 'rise along the curve', 'tx', 'start') + tx(400, 190, 'The gap is about ½f″(x)(dx)².', 'ti', 'start') + tx(400, 212, 'It shrinks much faster than dx.', 'tx', 'start')
b2 = fig(s, 660, 290, 'A curve and its tangent line at x, with the change dx, the tangent rise dy and the larger curve rise delta y',
         '<b>Figure 2.</b> dy and Δy start from the same point with the same dx. Only the path is different.')
T['c1:linear-approximation-and-differentials'] = f'''
<h2 id="deep-la-pic">Zooming in</h2>
{b1}
<h2 id="deep-la-err">How big is the error?</h2>
<p>Near a, the error is about <b>½f″(a)(x − a)²</b>. The square is what matters: halve the distance and the error drops to about a quarter. Here is √x from a = 4, where L(x) = 2 + (x − 4)/4:</p>
{table([['x', 'L(x)', '√x', 'Error'], ['4.1', '2.025', '2.02485', '0.00015'], ['4.5', '2.125', '2.12132', '0.0037'], ['5', '2.25', '2.23607', '0.014'], ['9', '3.25', '3', '0.25']])}
<p>At x = 4.1 the rule predicts ½·(1/32)·0.01 ≈ 0.00016, very close to the real error.</p>
<h2 id="deep-la-dy">dy and Δy in one picture</h2>
{b2}
<h2 id="deep-la-list">Worth memorizing</h2>
<p>For x near 0:</p>
{table([['Function', 'Near 0', 'Example'], ['(1 + x)<sup>k</sup>', '1 + kx', '1/√1.04 ≈ 1 − ½(0.04) = 0.98 (true 0.98058)'], ['e<sup>x</sup>', '1 + x', 'e<sup>0.03</sup> ≈ 1.03 (true 1.03045)'], ['ln(1 + x)', 'x', 'ln 0.98 ≈ −0.02 (true −0.0202)'], ['sin x and tan x', 'x', 'tan 0.05 ≈ 0.05 (true 0.05004)'], ['cos x', '1', 'cos 0.05 ≈ 1 (true 0.99875)']])}
<p>The first line covers roots, reciprocals and powers together. Angles must be in radians.</p>
<h2 id="deep-la-ex">Worked examples</h2>
<p><b>A. Degrees.</b> Estimate cos 59°. Take a = 60° = π/3, and dx = −1° = −0.01745 rad. Then dy = −sin(π/3)(−0.01745) = 0.0151, so cos 59° ≈ <b>0.5151</b>. The true value is 0.5150.</p>
<p><b>B. Only data, no formula.</b> You know f(3) = 5, f′(3) = −2 and f″ &gt; 0. Then f(3.2) ≈ 5 − 2(0.2) = <b>4.6</b>. The graph bends upward, so this is an underestimate.</p>
<p><b>C. A coat of paint.</b> A half-sphere dome has radius 20 m. How much paint makes a coat 0.5 mm thick? V = (2/3)πr³, so dV = 2πr² dr = 2π(400)(0.0005) ≈ <b>1.26 m³</b>. This is just surface area times thickness.</p>
<p><b>D. A slow clock.</b> A pendulum's period is T = 2π√(L/g). Take logs and differentiate: dT/T = ½·dL/L. If heat makes the rod 0.1% longer, the period grows by 0.05%. A day has 86,400 s, so the clock loses about <b>43 s per day</b>.</p>
<p><b>E. Working backward.</b> A cube's volume must be right to within 2%. Since dV/V = 3 ds/s, the edge must be right to within 2%/3 ≈ <b>0.67%</b>.</p>
<h2 id="deep-la-log">The quick route to percent errors</h2>
<p>When a formula is a product of powers, take the logarithm and then differentiate. For the kinetic energy K = ½mv², ln K = ln ½ + ln m + 2 ln v, so dK/K = dm/m + 2 dv/v. An error of 1% in m and 2% in v can give up to 1% + 2(2%) = <b>5%</b> in K. Add the sizes, because the two errors may push the same way.</p>
'''

# ============ 3. Newton's method ============
F = lambda x: x ** 3 - 2 * x - 5
dF = lambda x: 3 * x * x - 2
p = plot(50, 22, 340, 270, (1.8, 3.2), (-4, 18), [(2, '2'), (2.5, '2.5'), (3, '3')], ints(0, 15, 5))
s = p.s + gr(p, F, 1.8, 3.08, TEAL)
x = 3
for i, c in enumerate((PINK, AMB)):
    n = x - F(x) / dF(x)
    s += sg(p, x, 0, x, F(x), GRY, 1.4, '4 3') + sg(p, x, F(x), n, 0, c, 2.4) + dot(p.X(x), p.Y(F(x)), 'dt2')
    s += tx(p.X(x), p.Y(0) + 17, 'x' + '₀₁'[i], 'ti')
    x = n
s += dot(p.X(x), p.Y(0)) + tx(p.X(x) + 10, p.Y(0) + 17, 'x₂', 'ti')
s += tx(430, 60, 'f(x) = x³ − 2x − 5', 'ti', 'start') + tx(430, 92, '1. Go up to the curve.', 'tx', 'start') + tx(430, 114, '2. Slide down the tangent', 'tx', 'start') + tx(430, 132, 'line to the x-axis.', 'tx', 'start') + tx(430, 154, '3. Repeat from there.', 'tx', 'start') + col(430, 194, 'x₀ = 3', PINK, 'start', 14) + col(430, 216, 'x₁ = 2.36', AMB, 'start', 14) + col(430, 238, 'x₂ = 2.1272', TEAL, 'start', 14) + tx(430, 266, 'root: 2.0946', 'tx', 'start')
c1 = fig(s, 660, 318, 'Two steps of Newton method on x cubed minus 2x minus 5, starting at 3 and moving to 2.36 and then 2.127',
         '<b>Figure 1.</b> Two steps on x³ − 2x − 5 = 0. Each tangent line lands closer to the root.')
p = plot(40, 40, 270, 220, (-2.2, 2), (-2.5, 5), ints(-2, 2), ints(-2, 4, 2))
C = lambda x: x ** 3 - 2 * x + 2
s = p.s + gr(p, C, -2.04, 1.68, TEAL) + sg(p, 0, 2, 1, 0, PINK, 2.4) + sg(p, 1, 1, 0, 0, AMB, 2.4) + sg(p, 1, 0, 1, 1, GRY, 1.4, '4 3') + sg(p, 0, 0, 0, 2, GRY, 1.4, '4 3')
s += dot(p.X(0), p.Y(2), 'dt2') + dot(p.X(1), p.Y(1), 'dt2') + tx(175, 26, 'a cycle: 0, 1, 0, 1, …', 'ti') + tx(175, 294, 'y = x³ − 2x + 2, starting at 0', 'tx')
q = plot(370, 40, 260, 220, (-3, 3), (-1.7, 1.7), ints(-3, 3), ints(-1, 1))
s += q.s + gr(q, math.atan, -3, 3, TEAL)
x = 1.5
for c in (PINK, AMB):
    n = x - math.atan(x) * (1 + x * x)
    s += sg(q, x, 0, x, math.atan(x), GRY, 1.4, '4 3') + sg(q, x, math.atan(x), n, 0, c, 2.4) + dot(q.X(x), q.Y(math.atan(x)), 'dt2')
    x = n
s += dot(q.X(x), q.Y(0)) + tx(500, 26, 'running away: 1.5, −1.69, 2.32, …', 'ti') + tx(500, 294, 'y = arctan x, starting at 1.5', 'tx')
c2 = fig(s, 660, 310, 'Two failures of Newton method: a cycle between 0 and 1, and arctangent iterates that swing farther out each time',
         '<b>Figure 2.</b> Two ways to fail. On the right the root is 0, but the curve is so flat far out that each tangent overshoots by more.')


def newt(f, d, x, n=60):
    for _ in range(n): x -= f(x) / d(x)
    return x


rows = [['Start x₀', 'First step x₁', 'Ends at']]
for x0 in (0, .9, 1.1, 2):
    G, dG = (lambda x: x ** 3 - 3 * x + 1), (lambda x: 3 * x * x - 3)
    rows.append([('%g' % x0), ('%.3f' % (x0 - G(x0) / dG(x0))).replace('-', '−'), ('%.4f' % newt(G, dG, x0)).replace('-', '−')])
print(rows)
T['c1:newtons-method'] = f'''
<h2 id="deep-nm-pic">Watching it work</h2>
{c1}
<p>Carry on with full calculator precision:</p>
{table([['n', 'x<sub>n</sub>', 'f(x<sub>n</sub>)', 'Correct decimals'], ['0', '3', '16', '0'], ['1', '2.36', '3.42', '0'], ['2', '2.12719678', '0.371', '1'], ['3', '2.09513604', '0.00653', '3'], ['4', '2.09455167', '0.0000021', '6'], ['5', '2.09455148', 'about 10<sup>−13</sup>', '12 or more']])}
<p>The first steps look slow. Once you are close, the number of correct decimals about doubles each time.</p>
<h2 id="deep-nm-fail">Watching it fail</h2>
{c2}
<p>For arctan x, starting at 1 converges to 0 and starting at 1.5 does not. The starting point decides everything.</p>
<h2 id="deep-nm-which">Which root do you get?</h2>
<p>x³ − 3x + 1 has three roots: −1.8794, 0.3473 and 1.5321. Its critical points are at ±1. Look at what happens near x = 1:</p>
{table(rows)}
<p>At 0.9 the tangent is nearly flat. It throws you left, past the root at 0.3473, and after a few more jumps you land on 1.5321 instead. So sketch first, then start <b>close to the root you want</b> and away from flat spots.</p>
<h2 id="deep-nm-ex">Worked examples</h2>
<p><b>A. Where two graphs meet.</b> Solve e<sup>x</sup> = 3x. Move everything to one side: f = e<sup>x</sup> − 3x, f′ = e<sup>x</sup> − 3. Here f(0) = 1, f(1) ≈ −0.28 and f(2) ≈ 1.39, so there are two roots.</p>
<p>From 0: 0.5, 0.6101, 0.6190, <b>0.6191</b><br>From 2: 1.6835, 1.5435, 1.5135, <b>1.5121</b></p>
<p><b>B. A lowest point.</b> y = x² + e<sup>x</sup> is lowest where y′ = 2x + e<sup>x</sup> = 0. Apply Newton's method to <i>y′</i>, so you divide by y″ = 2 + e<sup>x</sup>. From 0: −0.3333, −0.35169, <b>−0.35173</b>.</p>
<p><b>C. Square roots by hand.</b> For √50 start at 7: (7 + 50/7)/2 = <b>7.07143</b>. The true value is 7.07107. One step gives three correct decimals.</p>
<p><b>D. Dividing without dividing.</b> To find 1/7, solve 1/x − 7 = 0. The formula simplifies to x<sub>n+1</sub> = x<sub>n</sub>(2 − 7x<sub>n</sub>), which only multiplies and subtracts. From 0.1: 0.13, 0.1417, 0.142848, <b>0.142857</b>. Some computer chips divide this way.</p>
<p><b>E. A loan rate.</b> You borrow $10,000 and repay $320 a month for 36 months. The monthly rate r satisfies 10000r = 320(1 − (1 + r)<sup>−36</sup>). No algebra will isolate r, but Newton's method from r = 0.01 gives r ≈ <b>0.00786</b>, about 9.4% a year. Note that r = 0 also satisfies the equation, so do not start too close to 0.</p>
<h2 id="deep-nm-sure">How to be sure of your digits</h2>
<p>Suppose you claim that the root of x³ − 2x − 5 is 2.0946 to four decimals. Test the edges of the rounding interval: f(2.09455) ≈ −0.00002 and f(2.09465) ≈ 0.0011. The sign changes, so the root is between them and the four decimals are right.</p>
'''

# ============ 4. rectilinear motion ============
S = lambda t: t ** 3 - 6 * t * t + 9 * t
V = lambda t: 3 * t * t - 12 * t + 9
A = lambda t: 6 * t - 12
s = ''
ps = [plot(80, 24 + 126 * i, 340, 104, (0, 4.4), yr, [(j, str(j)) for j in range(5)] if i == 2 else [(j, '') for j in range(5)], yt) for i, (yr, yt) in enumerate((((-1, 6), ints(0, 4, 2)), ((-5, 11), ints(-4, 8, 4)), ((-14, 16), ints(-10, 10, 10))))]
for i, (p, h, c, nm) in enumerate(zip(ps, (S, V, A), (TEAL, AMB, SKY), ('s', 'v', 'a'))):
    s += '<rect x="%.1f" y="%d" width="%.1f" height="104" style="fill:%s"/><rect x="%.1f" y="%d" width="%.1f" height="104" style="fill:%s"/>' % (p.X(1), p.oy, p.X(2) - p.X(1), FP, p.X(3), p.oy, p.X(4.4) - p.X(3), FP)
    s += p.s + gr(p, h, 0, 4.12, c) + col(44, p.oy + 56, nm, c, 'middle', 17)
s += tx(ps[2].X(2.2), 412, 't (seconds)', 'sm')
for x in (1, 3): s += dot(ps[0].X(x), ps[0].Y(S(x)), 'dt2') + dot(ps[1].X(x), ps[1].Y(0), 'dt2')
s += dot(ps[2].X(2), ps[2].Y(0), 'dt2')
s += tx(446, 62, 'level at 1 and 3:', 'tx', 'start') + tx(446, 80, 'at rest there', 'tx', 'start') + tx(446, 186, 'crosses 0 at 1 and 3:', 'tx', 'start') + tx(446, 204, 'direction changes', 'tx', 'start') + tx(446, 312, 'crosses 0 at 2: v is', 'tx', 'start') + tx(446, 330, 'most negative there', 'tx', 'start') + col(446, 372, 'pink bands: speeding up', PINK, 'start')
d1 = fig(s, 660, 424, 'Stacked graphs of position, velocity and acceleration for s equals t cubed minus 6 t squared plus 9 t, with the speeding-up intervals shaded',
         '<b>Figure 1.</b> s = t³ − 6t² + 9t. In the pink bands v and a are on the same side of zero, so the object speeds up.')
X = lambda u: 120 + 105 * u
s = seg(X(-.6), 170, X(4.6), 170, GRY, 1.8)
for i in range(5): s += seg(X(i), 165, X(i), 175, GRY, 1.8) + tx(X(i), 194, str(i), 'sm')
s += tx(X(4.6) + 6, 174, 's (ft)', 'sm', 'start')
s += arr(X(0), 134, X(4) - 4, 134, TEAL) + arr(X(4), 100, X(0) + 4, 100, PINK) + arr(X(0), 66, X(4) - 4, 66, AMB)
s += seg(X(4), 134, X(4), 100, GRY, 1.6, '4 3') + seg(X(0), 100, X(0), 66, GRY, 1.6, '4 3') + dot(X(0), 134) + dot(X(4), 66, 'dt')
s += col(X(2), 126, 't = 0 to 1: right 4', TEAL) + col(X(2), 92, 't = 1 to 3: left 4', PINK) + col(X(2), 58, 't = 3 to 4: right 4', AMB)
s += tx(330, 28, 'distance 12 ft, displacement 4 ft', 'ti')
d2 = fig(s, 660, 206, 'The path along a line: right from 0 to 4, back to 0, and right to 4 again',
         '<b>Figure 2.</b> The same motion on its track. The object really moves along the line; the passes are drawn apart so you can count them.')
T['c1:rectilinear-motion'] = f'''
<h2 id="deep-rm-pic">Three graphs of one motion</h2>
{d1}
<p>Read downward. A level spot on s is a zero of v. A level spot on v is a zero of a. And the graph of s is <b>not</b> the path: the object moves on a straight line, as below.</p>
{d2}
<p>On [0, 4] the <b>average velocity</b> is displacement/time = 4/4 = 1 ft/s. The <b>average speed</b> is distance/time = 12/4 = 3 ft/s.</p>
<h2 id="deep-rm-chart">A full analysis, step by step</h2>
<p><b>Problem.</b> s = 2t³ − 15t² + 24t meters, 0 ≤ t ≤ 5.</p>
<p>1. v = 6t² − 30t + 24 = 6(t − 1)(t − 4), zero at t = 1 and 4<br>2. a = 12t − 30, zero at t = 2.5<br>3. Cut the time line at 1, 2.5 and 4, and test a point in each piece:</p>
{table([['Interval', 'v', 'a', 'What it does'], ['(0, 1)', '+', '−', 'moves right, slows down'], ['(1, 2.5)', '−', '−', 'moves left, speeds up'], ['(2.5, 4)', '−', '+', 'moves left, slows down'], ['(4, 5)', '+', '+', 'moves right, speeds up']])}
<p>4. Positions at the ends and the turns: s(0) = 0, s(1) = 11, s(4) = −16, s(5) = −5<br>5. Displacement: <b>−5 m</b>. Distance: 11 + 27 + 11 = <b>49 m</b></p>
<p>For greatest speed, compare |v| at the ends and where a = 0. |v(0)| = 24, |v(2.5)| = 13.5 and |v(5)| = 24. The greatest speed is <b>24 m/s</b>, at both ends.</p>
<h2 id="deep-rm-ex">Worked examples</h2>
<p><b>A. Braking.</b> A car at 60 mph (88 ft/s) brakes at a steady 22 ft/s², so s = 88t − 11t² and v = 88 − 22t. It stops at t = 4 s, after <b>176 ft</b>. In general the stopping distance is v₀²/(2 × braking rate). Twice the speed needs four times the distance.</p>
<p><b>B. Thrown from a roof.</b> s = 35 + 30t − 4.9t² meters. v = 30 − 9.8t is 0 at t = 3.06 s, and the top is at s ≈ <b>80.9 m</b>. It lands when s = 0: t = (30 + √(900 + 686))/9.8 ≈ 7.12 s. Then v ≈ <b>−39.8 m/s</b>. The formula stops applying at that moment, so ignore any later t, and the negative root too.</p>
<p><b>C. A spring.</b> s = 4 cos 2t cm. v = −8 sin 2t and a = −16 cos 2t = −4s. The speed is greatest (8 cm/s) at the center, where a = 0. At the ends v = 0 and |a| is greatest. Zero velocity does not mean zero acceleration.</p>
<p><b>D. Settling down.</b> s = te<sup>−t</sup> for t ≥ 0. v = (1 − t)e<sup>−t</sup> and a = (t − 2)e<sup>−t</sup>. The object moves right until t = 1, reaching 1/e ≈ 0.37, then turns back. It speeds up only on (1, 2). After that it creeps toward 0 and never arrives.</p>
<h2 id="deep-rm-words">Turning words into equations</h2>
{table([['The question says', 'You solve'], ['at rest, stops for an instant', 'v = 0'], ['changes direction', 'v = 0 and v changes sign'], ['returns to the start', 's(t) = s(0)'], ['hits the ground', 's = 0, take the positive t'], ['highest point', 'v = 0, then find s'], ['moving at constant velocity', 'a = 0 over a whole interval']])}
'''

# ============ unit page ============
T['c1:06-related-rates-and-approximation'] = f'''
<h2 id="deep-unit">How to study this unit</h2>
<ol><li>For related rates, practice only steps 1 to 3 on ten problems: draw, name, find the equation. The calculus after that is short.</li><li>Do linear approximation and Newton's method together. Both replace a curve by its tangent line. One reads a height from the line, the other reads where it crosses zero.</li><li>For motion, make a sign table for v and a every time, even when the question looks easy.</li><li>Keep a calculator in radian mode for the whole unit.</li></ol>
<h2 id="deep-unit-which">Which method?</h2>
{table([['The question asks', 'Use'], ['how fast one thing changes, given how fast another does', '<a class="cm-l" data-p="c1:related-rates">Related rates</a>'], ['an estimate of one value, such as √26', '<a class="cm-l" data-p="c1:linear-approximation-and-differentials">Linear approximation</a>'], ['how a measuring error spreads', '<a class="cm-l" data-p="c1:linear-approximation-and-differentials">Differentials</a>'], ['a solution of an equation you cannot solve by algebra', '<a class="cm-l" data-p="c1:newtons-method">Newton’s method</a>'], ['direction, speed or distance along a line', '<a class="cm-l" data-p="c1:rectilinear-motion">Rectilinear motion</a>']])}
<h2 id="deep-unit-check">Check yourself</h2>
<p><b>1.</b> A circle's area grows at 12 cm²/s. How fast does the radius grow when r = 3 cm? &nbsp; <b>2.</b> xy = 12 and dx/dt = 2. Find dy/dt when x = 3. &nbsp; <b>3.</b> Estimate √26 from a = 25. Is it too high or too low? &nbsp; <b>4.</b> x is measured with a 2% error. What is the error in x⁴? &nbsp; <b>5.</b> One Newton step for x² = 10 from x₀ = 3. &nbsp; <b>6.</b> s = t² − 6t, t ≥ 0. When is the object speeding up?</p>
<p><b>Answers:</b> 2/π ≈ 0.64 cm/s; −8/3; 5.1, slightly too high; about 8%; 19/6 ≈ 3.1667; for t &gt; 3.</p>
'''
write('c1u6.json', T)
