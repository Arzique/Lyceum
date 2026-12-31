# builds c1u11.json: long-form "in depth" sections for Euler, Calculus I unit 11 (Applications of Integration). Run from this folder.
from c1_fig import *

T = {}


def I(a, b):
    return '∫<sub>%s</sub><sup>%s</sup>' % (a, b)


# ============ 1. area between curves ============
s = ''
for i, ttl in enumerate(('vertical strips: two integrals', 'horizontal strips: one integral')):
    q = plot(40 + 320 * i, 42, 270, 190, (0, 4.6), (-1.6, 2.6), ints(0, 4), ints(-1, 2))
    ys = [-1 + 3 * k / 80 for k in range(81)]
    s += q.s + poly([(q.X(y * y), q.Y(y)) for y in ys] + [(q.X(y + 2), q.Y(y)) for y in reversed(ys)], FT)
    if i == 0:
        s += rect(q.X(.55), q.Y(math.sqrt(.6)), 9, q.Y(-math.sqrt(.6)) - q.Y(math.sqrt(.6)), FP, PINK) + rect(q.X(2.4), q.Y(math.sqrt(2.45)), 9, q.Y(.48) - q.Y(math.sqrt(2.45)), FA, AMB) + sg(q, 1, -1, 1, 1, GRY, 1.4, '4 3')
    else:
        s += rect(q.X(.25), q.Y(.5) - 5, q.X(2.5) - q.X(.25), 9, FP, PINK) + rect(q.X(1.69), q.Y(1.3) - 5, q.X(3.3) - q.X(1.69), 9, FP, PINK)
    s += para(q, [(y * y, y) for y in [-1.5 + 3.95 * k / 120 for k in range(121)] if y * y <= 4.6], TEAL) + sg(q, .45, -1.55, 4.55, 2.55, AMB, 2.6) + pt(q, 1, -1) + pt(q, 4, 2) + tx(175 + 320 * i, 28, ttl, 'ti')
s += tx(175, 258, 'the bottom edge changes at x = 1', 'tx') + tx(495, 258, 'always line minus parabola', 'tx')
a1 = fig(s, 660, 272, 'The region between x equals y squared and x equals y plus 2, cut into vertical and horizontal strips',
         '<b>Figure 1.</b> The region between x = y² (teal) and x = y + 2 (yellow). Cut it the way that keeps the ends of the strips on the same two curves.')
p = plot(50, 24, 330, 190, (0, D(90)), (0, 1.25), [(0, '0'), (pi / 4, 'π/4'), (pi / 2, 'π/2')], [(0, '0'), (1, '1')])
s = p.s + area(p, math.cos, 0, pi / 4, FT, math.sin) + area(p, math.sin, pi / 4, pi / 2, FP, math.cos) + gr(p, math.sin, 0, pi / 2, AMB) + gr(p, math.cos, 0, pi / 2, SKY) + pt(p, pi / 4, math.sqrt(.5))
s += col(p.X(.24), p.Y(.62), 'cos − sin', TEAL, 'middle') + col(p.X(1.33), p.Y(.62), 'sin − cos', PINK, 'middle')
s += note(414, 66, ['!Two equal pieces', '', '#seach: √2 − 1 ≈ 0.414', '', 'area: 2(√2 − 1) ≈ 0.828', '', '#pone integral, no split: 0', 'The signs cancel.'])
a2 = fig(s, 660, 246, 'Sine and cosine from 0 to pi over 2, crossing at pi over 4, with the two regions between them shaded',
         '<b>Figure 2.</b> sin x (yellow) and cos x (blue). When curves cross, the top curve changes.')
T['c1:area-between-curves'] = f'''
<h2 id="deep-ab-dir">Which way to slice</h2>
{a1}
<p>Imagine sliding one strip across the whole region. If its two ends stay on the same two curves, one integral is enough. If an end jumps to a new curve, you must split there, or turn the strip.</p>
<h2 id="deep-ab-cross">Crossings</h2>
{a2}
<h2 id="deep-ab-steps">A routine that works</h2>
<ol><li>Sketch both curves. A rough one is enough.</li><li>Solve for where they meet.</li><li>Draw one strip and label its two ends.</li><li>Test a point between crossings to see which curve is larger.</li><li>Write (larger − smaller) and integrate.</li></ol>
<h2 id="deep-ab-ex">Worked examples</h2>
<p><b>A. Two parabolas.</b> y = x² − 2x and y = 4 − x². They meet when 2x² − 2x − 4 = 0, so x = −1 and 2. At x = 0 the second is larger (4 against 0).</p>
<p>{I('−1', '2')}(4 + 2x − 2x²) dx = [4x + x² − (2/3)x³]<sub>−1</sub><sup>2</sup> = 20/3 − (−7/3) = <b>9</b></p>
<p><b>B. Three curves.</b> The region in the first quadrant between y = x, y = 4x and y = 4/x. The curve 4/x meets 4x at x = 1 and meets x at x = 2. So the top changes at x = 1:</p>
<p>{I('0', '1')}(4x − x) dx + {I('1', '2')}(4/x − x) dx = 3/2 + (4 ln 2 − 3/2) = <b>4 ln 2 ≈ 2.77</b></p>
<p><b>C. Turn it sideways.</b> The region between the y-axis, y = 0, y = 1 and y = ln x. In terms of y the right edge is x = e<sup>y</sup>. The area is {I('0', '1')}e<sup>y</sup> dy = <b>e − 1 ≈ 1.72</b>. No integral of ln x was needed.</p>
<p><b>D. A tangent line.</b> The region bounded by y = x², its tangent at (2, 4), and the x-axis. The tangent is y = 4x − 4, or x = (y + 4)/4. In y:</p>
<p>{I('0', '4')}[(y + 4)/4 − √y] dy = [y²/8 + y − (2/3)y<sup>3/2</sup>]<sub>0</sub><sup>4</sup> = 2 + 4 − 16/3 = <b>2/3</b></p>
<h2 id="deep-ab-mean">What the area can mean</h2>
<p>Two cars leave together. Car A has velocity 3t<sup>1/2</sup> and car B has velocity t, in m/s. The area between the velocity graphs is the <b>gap</b> between the cars. After 9 s, the gap is {I('0', '9')}(3√t − t) dt = 54 − 40.5 = <b>13.5 m</b>. At t = 9 the speeds are equal, so this is the largest gap. After that, car B starts to close it.</p>
'''

# ============ 2. slices ============
f = math.sqrt
p = plot(50, 24, 330, 210, (-.4, 4.6), (-2.6, 2.6), ints(0, 4), ints(-2, 2))
ky = (p.Y(0) - p.Y(1))
s = p.s + area(p, f, 0, 4, FT, lambda x: -f(x)) + gr(p, f, 0, 4, TEAL) + gr(p, lambda x: -f(x), 0, 4, TEAL, 1.8, '5 4') + ell(p.X(4), p.Y(0), 15, 2 * ky, FT, TEAL, 1.8) + ell(p.X(2.25), p.Y(0), 12, 1.5 * ky, FA, AMB, 2)
s += sg(p, 2.25, 0, 2.25, 1.5, PINK, 2.4) + col(p.X(2.25) + 18, p.Y(.62), 'r', PINK, 'middle', 15)
s += note(414, 66, ['!y = √x turned about the x-axis', '', '#aone slice at x:', 'a disk of radius r = √x', 'area A(x) = πx', '', 'volume = ∫ πx dx, from 0 to 4', '!= 8π'])
b1 = fig(s, 660, 262, 'A bowl-shaped solid made by turning the square root curve about the x-axis, with one circular slice',
         '<b>Figure 1.</b> A solid as a loaf of bread. You need only the area of one slice.')
p = plot(50, 24, 250, 210, (0, 1.2), (0, 1.2), [(0, '0'), (1, '1')], [(0, '0'), (1, '1')])
s = p.s + area(p, f, 0, 1, FT, lambda x: x * x) + gr(p, f, 0, 1.2, TEAL) + gr(p, lambda x: x * x, 0, 1.08, AMB)
s += rect(p.X(.48), p.Y(.7), 7, p.Y(.24) - p.Y(.7), FP, PINK) + sg(p, .41, 0, .41, f(.41), TEAL, 1.8) + sg(p, .62, 0, .62, .62 ** 2, AMB, 1.8) + col(p.X(.37), p.Y(.03), 'R', TEAL, 'end', 15) + col(p.X(.66), p.Y(.13), 'r', AMB, 'start', 15)
cx, cy = 400, 128
ring = lambda r: 'M%d,%d a%d,%d 0 1 0 %d,0 a%d,%d 0 1 0 %d,0 Z' % (cx - r, cy, r, r, 2 * r, r, r, -2 * r)
s += '<path d="%s %s" style="fill:%s;fill-rule:evenodd;stroke:none"/>' % (ring(72), ring(26), FT) + ell(cx, cy, 72, 72, 'none', TEAL, 2) + ell(cx, cy, 26, 26, 'none', AMB, 2)
s += seg(cx, cy, cx - 51, cy - 51, TEAL, 1.8) + seg(cx, cy, cx + 26, cy, AMB, 1.8) + col(cx - 50, cy - 28, 'R', TEAL, 'middle', 15) + col(cx + 13, cy - 6, 'r', AMB, 'middle', 14) + tx(cx, 232, 'the slice, face on', 'tx')
s += note(500, 84, ['!area of the ring', 'πR² − πr²', '', 'R = √x', 'r = x²', '', '!π(x − x⁴)'])
b2 = fig(s, 660, 262, 'The region between root x and x squared, and the ring-shaped slice it makes when turned about the x-axis',
         '<b>Figure 2.</b> A washer: big circle minus small circle.')
T['c1:volumes-by-slicing-and-disks'] = f'''
<h2 id="deep-vs-loaf">Think of a loaf of bread</h2>
{b1}
<p>This also works without a formula. A vase 20 cm tall has these diameters, measured at the middle of four 5 cm layers:</p>
{table([['Height (cm)', '2.5', '7.5', '12.5', '17.5'], ['Diameter (cm)', '8', '12', '10', '6'], ['Area πd²/4 (cm²)', '16π', '36π', '25π', '9π']])}
<p>Volume ≈ 5(16 + 36 + 25 + 9)π = 430π ≈ <b>1350 cm³</b>, or about 1.35 L. That is a midpoint Riemann sum with real objects.</p>
<h2 id="deep-vs-wash">Slices with a hole</h2>
{b2}
<p>For this region, V = π{I('0', '1')}(x − x⁴) dx = π(½ − 1/5) = <b>3π/10</b>.</p>
<h2 id="deep-vs-ex">Worked examples</h2>
<p><b>A. The sphere.</b> Turn y = √(R² − x²) about the x-axis: V = π{I('−R', 'R')}(R² − x²) dx = 2π(R³ − R³/3) = <b>(4/3)πR³</b>. The formula you memorized is one short integral.</p>
<p><b>B. Water in a bowl.</b> A half-sphere bowl of radius 10 cm holds water 4 cm deep. At height y above the bottom, the radius satisfies r² = 100 − (10 − y)² = 20y − y².</p>
<p>V = π{I('0', '4')}(20y − y²) dy = π(160 − 64/3) = 416π/3 ≈ <b>436 cm³</b></p>
<p><b>C. A shifted axis.</b> The region between y = x and y = x² is turned about y = 2. The axis is <i>above</i> the region, so the farther curve is the lower one: R = 2 − x² and r = 2 − x.</p>
<p>V = π{I('0', '1')}[(2 − x²)² − (2 − x)²] dx = π{I('0', '1')}(x⁴ − 5x² + 4x) dx = π(1/5 − 5/3 + 2) = <b>8π/15</b></p>
<p><b>D. Not round at all.</b> A wedge has a base bounded by y = 1 − x² and the x-axis. Slices perpendicular to the x-axis are squares. The side is 1 − x², so V = {I('−1', '1')}(1 − x²)² dx = 2(1 − 2/3 + 1/5) = <b>16/15</b>. There is no π because nothing was turned.</p>
<h2 id="deep-vs-check">Is the answer sensible?</h2>
<p>Put the solid in a box or cylinder. The solid in Figure 1 fits in a cylinder of radius 2 and length 4, with volume 16π. Our 8π is half of that. If an answer is larger than its box, look for a squaring mistake.</p>
'''

# ============ 3. shells ============
s = ell(130, 66, 74, 18, 'none', TEAL, 2) + ell(130, 66, 58, 13, 'none', TEAL, 1.6) + seg(56, 66, 56, 192, TEAL, 2) + seg(204, 66, 204, 192, TEAL, 2)
s += '<path d="M56,192 A74,18 0 0 0 204,192" style="fill:none;stroke:%s;stroke-width:2"/>' % TEAL + seg(130, 30, 130, 226, GRY, 1.4, '5 4')
s += arr(130, 66, 186, 66, PINK, 2, 7) + col(156, 42, 'r', PINK, 'middle', 15) + col(222, 134, 'h', AMB, 'middle', 16) + tx(130, 246, 'one shell', 'ti')
s += arr(250, 128, 306, 128, GRY, 2.4) + tx(278, 114, 'cut, unroll', 'sm')
s += poly([(330, 78), (346, 64), (606, 64), (590, 78)], FT, TEAL) + poly([(330, 78), (590, 78), (590, 192), (330, 192)], FT, TEAL) + poly([(590, 78), (606, 64), (606, 178), (590, 192)], FP, PINK)
s += col(460, 212, 'length 2πr', TEAL, 'middle', 14) + col(318, 140, 'h', AMB, 'middle', 16) + col(614, 60, 'dx', PINK, 'start', 14) + tx(460, 140, 'volume 2πr · h · dx', 'ti') + tx(460, 246, 'a flat slab', 'ti')
c1 = fig(s, 660, 262, 'A thin cylindrical shell is cut and unrolled into a flat rectangular slab',
         '<b>Figure 1.</b> A shell is like the label on a can. Cut it, and it lies flat.')
g = lambda x: 3 * x * x - x ** 3
p = plot(50, 24, 330, 210, (0, 3.4), (0, 4.8), ints(0, 3), ints(0, 4))
s = p.s + area(p, g, 0, 3, FT) + gr(p, g, 0, 3, TEAL) + rect(p.X(1.4) - 5, p.Y(g(1.4)), 10, p.Y(0) - p.Y(g(1.4)), FP, PINK) + sg(p, 0, .5, 1.36, .5, AMB, 2) + col(p.X(.88), p.Y(.14), 'radius x', AMB, 'middle')
s += sg(p, 0, 3.4, 3, 3.4, GRY, 1.4, '5 4') + pt(p, 2, 4, 'dt')
s += note(414, 58, ['!y = 3x² − x³, about the y-axis', '', '#sthe dashed strip: a washer', 'Its ends need a cubic solved.', '', '#pthe strip makes a shell', 'height 3x² − x³, radius x', '', '2π∫ x(3x² − x³) dx, 0 to 3', '!= 243π/10'])
c2 = fig(s, 660, 262, 'A hump-shaped region under 3x squared minus x cubed with a vertical strip at distance x from the y-axis',
         '<b>Figure 2.</b> A region made for shells.')
T['c1:volumes-by-cylindrical-shells'] = f'''
<h2 id="deep-sh-pic">Unrolling a shell</h2>
{c1}
<h2 id="deep-sh-why">A region that needs shells</h2>
{c2}
<p>The integral is 2π[(3/4)x⁴ − x⁵/5]<sub>0</sub><sup>3</sup> = 2π(60.75 − 48.6) = 24.3π ≈ <b>76.3</b>.</p>
<h2 id="deep-sh-ex">Worked examples</h2>
<p><b>A. An axis on the right.</b> The region between y = x and y = x² is turned about x = 3. A strip at x is 3 − x away from the axis, and its height is x − x².</p>
<p>V = 2π{I('0', '1')}(3 − x)(x − x²) dx = 2π{I('0', '1')}(3x − 4x² + x³) dx = 2π(3/2 − 4/3 + 1/4) = <b>5π/6</b></p>
<p><b>B. Shells about the x-axis.</b> The region under y = √x on [0, 4]. Use horizontal strips. A strip at height y runs from x = y² to x = 4, so its length is 4 − y² and its radius is y.</p>
<p>V = 2π{I('0', '2')}y(4 − y²) dy = 2π(8 − 4) = <b>8π</b>. This matches the disk answer in the last topic.</p>
<p><b>C. A bead.</b> A ball of radius 5 has a hole of radius 3 drilled through its center. Shells run from x = 3 to x = 5, each of height 2√(25 − x²).</p>
<p>V = 2π{I('3', '5')}2x√(25 − x²) dx. With u = 25 − x², this is 2π{I('0', '16')}√u du = 2π · (2/3) · 64 = <b>256π/3 ≈ 268</b></p>
<p><b>D. The helpful x.</b> The region under y = e<sup>−x²</sup> on [0, 1], about the y-axis: 2π{I('0', '1')}xe<sup>−x²</sup> dx = <b>π(1 − 1/e) ≈ 1.99</b>. The area of this region has no simple formula, but the volume does. The radius supplies the x that substitution needs.</p>
<h2 id="deep-sh-choose">Choosing in ten seconds</h2>
{table([['Ask', 'If yes'], ['Is the curve given as y = f(x) and the axis is horizontal?', 'disks or washers, dx'], ['Is the curve given as y = f(x) and the axis is vertical?', 'shells, dx'], ['Does a strip change curves partway across?', 'try the other method'], ['Do you have time left?', 'do it both ways']])}
<p>A quick memory hook: a strip <b>parallel</b> to the axis makes a <b>shell</b>. A strip <b>perpendicular</b> to it makes a disk.</p>
'''

# ============ 4. average value ============
p = plot(50, 24, 330, 190, (0, pi), (0, 1.25), [(0, '0'), (pi / 2, 'π/2'), (pi, 'π')], [(0, '0'), (1, '1')])
av = 2 / pi
c0 = math.asin(av)
s = p.s + area(p, math.sin, c0, pi - c0, FP, lambda x: av) + area(p, lambda x: av, 0, c0, FS, math.sin) + area(p, lambda x: av, pi - c0, pi, FS, math.sin) + gr(p, math.sin, 0, pi, TEAL) + sg(p, 0, av, pi, av, AMB, 2.2) + pt(p, c0, av) + pt(p, pi - c0, av)
s += col(p.X(pi / 2), p.Y(.76), 'hill', PINK, 'middle', 14)
s += note(414, 62, ['!sin x on [0, π]', '', '#aaverage 2/π ≈ 0.637', '', 'The hill above the line fills', 'the two gaps below it.', '', 'Meets its average at', 'x ≈ 0.690 and x ≈ 2.451'])
d1 = fig(s, 660, 246, 'The sine arch with a horizontal line at its average height; the hill above fills the gaps below',
         '<b>Figure 1.</b> Bulldoze the hill flat. The height you get is the average value.')
h = lambda t: 15 + 8 * math.sin(pi * (t - 9) / 12)
p = plot(50, 24, 330, 190, (9, 21), (10, 25), [(9, '9 am'), (12, 'noon'), (15, '3 pm'), (18, '6 pm'), (21, '9 pm')], ints(10, 25, 5))
hv = 15 + 16 / pi
s = p.s + gr(p, h, 9, 21, TEAL) + sg(p, 9, hv, 21, hv, AMB, 2.2) + sg(p, 9, 19, 21, 19, GRY, 1.6, '5 4') + pt(p, 15, 23, 'dt')
s += note(414, 62, ['!Temperature (°C)', '', '#aaverage 15 + 16/π ≈ 20.1', '', 'halfway from low to high: 19', '', 'It is warm for longer than', 'it is cool, so the average', 'is above the halfway mark.'])
d2 = fig(s, 660, 246, 'Temperature from 9 am to 9 pm rising from 15 to 23 and back, with its average of 20.1 marked',
         '<b>Figure 2.</b> T(t) = 15 + 8 sin(π(t − 9)/12). The average is not the middle of the range.')
T['c1:average-value-and-the-mean-value-theorem-for-integrals'] = f'''
<h2 id="deep-av-pic">Leveling the ground</h2>
{d1}
<h2 id="deep-av-temp">A day's temperature</h2>
{d2}
<p>The calculation: (1/12){I('9', '21')}8 sin(π(t − 9)/12) dt = (8/12)(12/π)(2) = 16/π. Add the constant 15.</p>
<h2 id="deep-av-link">You already know one average</h2>
<p>Average velocity was defined long ago as (change in position)/(time). The new formula agrees:</p>
<p>(1/(b − a)){I('a', 'b')}v(t) dt = (s(b) − s(a))/(b − a)</p>
<p>So the two mean value theorems are really one theorem. Apply the derivative version to F(x) = {I('a', 'x')}f(t) dt, and you get the integral version for f.</p>
<h2 id="deep-av-ex">Worked examples</h2>
<p><b>A. An average of zero.</b> f(x) = x² − 2x on [0, 3]. The integral is 9 − 9 = 0, so f<sub>avg</sub> = <b>0</b>. Then x² − 2x = 0 gives c = 0 or 2. Both are in [0, 3].</p>
<p><b>B. Medicine in the blood.</b> C(t) = 8e<sup>−0.2t</sup> mg/L. The average over the first 10 hours is</p>
<p>(1/10){I('0', '10')}8e<sup>−0.2t</sup> dt = 4(1 − e<sup>−2</sup>) ≈ <b>3.46 mg/L</b></p>
<p>The endpoint average, (8 + 1.08)/2 = 4.54, is too high because the graph sags below its chord.</p>
<p><b>C. Finding b.</b> For which b is the average of 2 + 6x − 3x² on [0, b] equal to 3? The average is 2 + 3b − b². Set it to 3: b² − 3b + 1 = 0, so <b>b = (3 ± √5)/2</b>, about 0.38 and 2.62.</p>
<p><b>D. Averages of parts.</b> f averages 4 on [0, 2] and 10 on [2, 8]. Over [0, 8] the average is (4·2 + 10·6)/8 = <b>8.5</b>, not 7. Weight each average by its length.</p>
<p><b>E. Wall-socket voltage.</b> V(t) = 170 sin(120πt) averages 0 over a cycle. Engineers average V² instead and then take the root. The average of sin² is ½, so the result is 170/√2 ≈ <b>120 V</b>. That is the number printed on the appliance.</p>
<h2 id="deep-av-quick">Quick checks</h2>
<ul><li>The average must be between the minimum and the maximum.</li><li>Its units are the units of f, not of area.</li><li>For a concave-down graph, the average is above the average of the endpoints. For concave up, below.</li></ul>
'''

# ============ 5. net change ============
v = lambda t: t * t - 4 * t + 3
S = lambda t: t ** 3 / 3 - 2 * t * t + 3 * t
p = plot(76, 24, 300, 130, (0, 4), (-1.5, 3.4), [(i, '') for i in range(5)], ints(-1, 3))
q = plot(76, 180, 300, 110, (0, 4), (-.4, 1.8), ints(0, 4), [(0, '0'), (4 / 3, '4/3')])
s = p.s + q.s + area(p, v, 0, 1, FT) + area(p, v, 1, 3, FP) + area(p, v, 3, 4, FT) + gr(p, v, 0, 4, AMB) + gr(q, S, 0, 4, TEAL)
for t in (1, 3): s += seg(p.X(t), p.Y(0), q.X(t), q.Y(S(t)), GRY, 1.4, '4 3') + pt(p, t, 0) + pt(q, t, S(t))
s += col(p.X(.3), p.Y(.62), '4/3', TEAL, 'middle', 12) + col(p.X(2), p.Y(-.62), '4/3', PINK, 'middle', 13) + col(p.X(3.72), p.Y(.5), '4/3', TEAL, 'middle', 12) + col(36, 96, 'v', AMB, 'middle', 17) + col(36, 240, 's', TEAL, 'middle', 17)
s += note(414, 66, ['!v = t² − 4t + 3', '', '#tforward 4/3', '#pback 4/3', '#tforward 4/3']) + note(414, 208, ['!position', 'It turns at t = 1 and t = 3.', 'It ends 4/3 from the start', 'after walking 4.'])
e1 = fig(s, 660, 318, 'A velocity graph with three equal regions above the position graph it produces',
         '<b>Figure 1.</b> Areas under v are steps in s. Below the axis, the steps go back.')
p = plot(50, 24, 270, 200, (0, 6), (0, 20), ints(0, 6), ints(0, 20, 5))
q = plot(376, 24, 250, 200, (0, 6), (0, 50), ints(0, 6), ints(0, 50, 10))
A = lambda t: 20 + 12 * t - 1.5 * t * t
s = p.s + q.s + area(p, lambda t: 12, 0, 4, FT, lambda t: 3 * t) + area(p, lambda t: 3 * t, 4, 6, FP, lambda t: 12) + sg(p, 0, 12, 6, 12, TEAL, 2.6) + sg(p, 0, 0, 6, 18, PINK, 2.6) + pt(p, 4, 12)
s += col(p.X(.5), p.Y(13), 'in: 12', TEAL, 'start') + col(p.X(2.75), p.Y(5.2), 'out: 3t', PINK, 'start') + col(p.X(1.2), p.Y(8), '+24', TEAL, 'middle', 15) + col(p.X(5.42), p.Y(13.4), '−6', PINK, 'middle', 13)
s += gr(q, A, 0, 6, AMB) + sg(q, 4, 0, 4, 44, GRY, 1.4, '4 3') + pt(q, 4, 44) + pt(q, 0, 20, 'dt') + pt(q, 6, 38, 'dt') + col(q.X(4), q.Y(46.5), '44', AMB, 'middle', 14) + col(q.X(.3), q.Y(16.5), '20', AMB, 'start') + col(q.X(5.7), q.Y(33.5), '38', AMB, 'middle')
s += tx(185, 254, 'rates (L/min)', 'tx') + tx(501, 254, 'liters in the tank', 'tx')
e2 = fig(s, 660, 268, 'Inflow and outflow rates crossing at t equals 4, beside the tank volume which peaks at 44 liters at that time',
         '<b>Figure 2.</b> The tank is fullest when the rates cross, not when the inflow is largest.')
T['c1:applications-to-motion-and-net-change'] = f'''
<h2 id="deep-nc-pic">From velocity to position</h2>
{e1}
<h2 id="deep-nc-tank">In and out</h2>
<p>A tank starts with 20 L. Water enters at 12 L/min and leaves at 3t L/min.</p>
{e2}
<p>The amount at time t is <b>start + ∫in − ∫out</b> = 20 + 12t − 1.5t². The maximum is where in = out, at t = 4. That is an optimization problem and a net change problem in one.</p>
<h2 id="deep-nc-ex">Worked examples</h2>
<p><b>A. Distance with one split.</b> v = 6t − t² m/s on [0, 8]. It is zero at t = 6. An antiderivative is 3t² − t³/3.</p>
<p>Forward: 108 − 72 = 36. From 6 to 8: (192 − 512/3) − 36 = −44/3 ≈ −14.7. So the displacement is <b>64/3 ≈ 21.3 m</b> and the distance is <b>152/3 ≈ 50.7 m</b>.</p>
<p><b>B. Braking.</b> A car at 30 m/s slows at 6 m/s². Then v = 30 − 6t, which is zero at t = 5. The stopping distance is {I('0', '5')}(30 − 6t) dt = 150 − 75 = <b>75 m</b>. At 15 m/s it would be 18.75 m. Half the speed needs only a quarter of the distance.</p>
<p><b>C. A leak that dies out.</b> Oil leaks at 100e<sup>−0.1t</sup> L/h. In 5 hours it loses 1000(1 − e<sup>−0.5</sup>) ≈ <b>393 L</b>. However long you wait, the total stays under 1000 L.</p>
<p><b>D. From a table.</b> A pump's rate is read every 10 minutes:</p>
{table([['t (min)', '0', '10', '20', '30'], ['rate (L/min)', '9', '12', '13', '10']])}
<p>The left sum is 340 L and the right sum is 350 L. The average, <b>345 L</b>, is a good estimate.</p>
<p><b>E. Electric charge.</b> A battery supplies a current of 2 + 0.5t amperes for 6 seconds. The charge is {I('0', '6')}(2 + 0.5t) dt = 12 + 9 = <b>21 coulombs</b>.</p>
<h2 id="deep-nc-words">Turning words into integrals</h2>
{table([['The question says', 'Write'], ['how far from where it started', '∫v dt'], ['how far it traveled', '∫|v| dt, split at v = 0'], ['how much it changed', '∫(rate) dt'], ['how much is there now', 'start + ∫(rate) dt'], ['the average rate', '(1/(b − a))∫(rate) dt'], ['how fast right now', 'no integral: evaluate the rate']])}
'''

# ============ unit page ============
T['c1:11-applications-of-integration'] = f'''
<h2 id="deep-unit">How to study this unit</h2>
<ol><li>Always draw the picture and <b>one</b> slice. Label its size before you write an integral.</li><li>Set up many problems without solving them. The setup is where the points are lost.</li><li>Do three volumes by both methods. When the answers match, you know both setups were right.</li><li>Check units: area in square units, volume in cubic units, an average in the units of f.</li></ol>
<h2 id="deep-unit-which">What does one slice look like?</h2>
{table([['You want', 'One slice', 'Integrate'], ['an ' + link('area-between-curves', 'area'), 'a thin strip', '(top − bottom) dx'], ['a ' + link('volumes-by-slicing-and-disks', 'volume, cut across the axis'), 'a disk or ring', 'π(R² − r²) dx'], ['a ' + link('volumes-by-cylindrical-shells', 'volume, cut along the axis'), 'a shell', '2πrh dx'], ['an ' + link('average-value-and-the-mean-value-theorem-for-integrals', 'average'), 'one sample', 'f(x) dx, then divide by b − a'], ['a ' + link('applications-to-motion-and-net-change', 'total change'), 'rate × a short time', 'rate dt']])}
<h2 id="deep-unit-check">Check yourself</h2>
<p><b>1.</b> Area between y = x² and y = 2x. &nbsp; <b>2.</b> The region under y = x² on [0, 1], turned about the x-axis. &nbsp; <b>3.</b> The same region, turned about the y-axis. &nbsp; <b>4.</b> Average of 3x² on [0, 2]. &nbsp; <b>5.</b> v = t − 2 on [0, 4]: displacement and distance. &nbsp; <b>6.</b> Water enters an empty tank at 5t L/min for 4 minutes. How much is in it?</p>
<p><b>Answers:</b> 4/3; π/5; π/2; 4; 0 and 4; 40 L.</p>
'''
write('c1u11.json', T)
