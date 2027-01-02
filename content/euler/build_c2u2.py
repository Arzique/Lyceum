# builds c2u2.json: long-form "in depth" sections for Euler, Calculus II unit 2 (Arc Length, Surface Area, Work and Mass). Run from this folder.
from c1_fig import *

T = {}


def I(a, b):
    return '∫<sub>%s</sub><sup>%s</sup>' % (a, b)


def lk(i, t, c='c2'):
    return '<a class="cm-l" data-p="%s:%s">%s</a>' % (c, i, t)


def nt(a, b, k=1):
    return [(v, str(v).replace('-', '−')) for v in range(a, b + 1, k)]


# ============ 1. arc length ============
s = ''
f = lambda x: x * x
for i, n in enumerate((1, 2, 4)):
    q = plot(36 + 214 * i, 42, 180, 180, (0, 2.3), (0, 4.6), nt(0, 2), nt(0, 4, 2))
    P = [(2 * k / n, f(2 * k / n)) for k in range(n + 1)]
    L = sum(math.dist(P[k], P[k + 1]) for k in range(n))
    s += q.s + gr(q, f, 0, 2.1, TEAL) + para(q, P, PINK, 2.4) + ''.join(pt(q, *z) for z in P)
    s += tx(126 + 214 * i, 28, '%d piece%s' % (n, '' if n == 1 else 's'), 'ti') + tx(126 + 214 * i, 250, 'length %.3f' % L, 'tx')
a1 = fig(s, 660, 266, 'The parabola y equals x squared from 0 to 2 measured with one, two and four straight pieces',
         '<b>Figure 1.</b> Straight pieces always cut corners, so each total is a little short. The true length is 4.647.')
s = poly([(60, 210), (230, 210), (230, 90)], FT) + seg(60, 210, 230, 210, TEAL, 2.4) + seg(230, 210, 230, 90, AMB, 2.4) + seg(60, 210, 230, 90, PINK, 3)
s += rect(218, 198, 12, 12, 'none', GRY) + col(145, 230, 'dx', TEAL, 'middle', 15) + col(240, 155, 'dy', AMB, 'start', 15) + col(134, 138, 'ds', PINK, 'middle', 15) + tx(145, 40, 'one tiny piece of curve', 'ti') + tx(145, 62, '(ds)² = (dx)² + (dy)²', 'tx')
q = plot(340, 54, 290, 156, (-18, 18), (0, 30), [(-15, '−15'), (0, '0'), (15, '15')], nt(0, 30, 10))
g = lambda x: 20 * math.cosh(x / 20)
s += q.s + sg(q, -15, 0, -15, g(15), GRY, 3) + sg(q, 15, 0, 15, g(15), GRY, 3) + sg(q, -15, g(15), 15, g(15), GRY, 1.4, '4 4') + gr(q, g, -15, 15, TEAL, 3) + tx(485, 40, 'a hanging cable', 'ti') + tx(485, 248, '30 m apart, 32.9 m of cable', 'tx')
a2 = fig(s, 660, 264, 'Left, a right triangle with legs dx and dy and hypotenuse ds. Right, a cable hanging between two poles',
         '<b>Figure 2.</b> Left: where the formula comes from. Right: the cable of example B.')
T['c2:arc-length-of-a-curve'] = f'''
<h2 id="deep-al-chain">Measuring with straight pieces</h2>
{a1}
<p>Imagine laying short rulers along the curve. A shorter ruler follows the bends better. The integral is what the total settles on as the rulers shrink.</p>
<h2 id="deep-al-ds">What the square root does</h2>
{a2}
<p>Divide (ds)² = (dx)² + (dy)² by (dx)² and take the root: ds/dx = √(1 + slope²). So the root answers one question: <b>how much curve do you get for each unit of x?</b></p>
{table([['Slope', 'ds/dx', 'Meaning'], ['0', '1', 'flat: curve and x-axis run side by side'], ['3/4', '1.25', 'a 3-4-5 triangle'], ['1', '√2 ≈ 1.41', 'a 45° climb'], ['10', '≈ 10.05', 'almost all of the length is climbing']])}
<h2 id="deep-al-ex">Worked examples</h2>
<p><b>A. Watching the square appear.</b> y = x⁴/8 + 1/(4x²) on [1, 2].</p>
<p>1. y′ = x³/2 − 1/(2x³).<br>2. (y′)² = x⁶/4 − <b>1/2</b> + 1/(4x⁶).<br>3. Add 1: x⁶/4 + <b>1/2</b> + 1/(4x⁶) = (x³/2 + 1/(2x³))². Only the sign in the middle changed.<br>4. L = [x⁴/8 − 1/(4x²)]<sub>1</sub><sup>2</sup> = (2 − 1/16) − (1/8 − 1/4) = <b>33/16 ≈ 2.06</b></p>
<p><b>B. How much cable?</b> A cable hangs along y = 20 cosh(x/20) between poles at x = −15 and x = 15, in meters. Here y′ = sinh(x/20), and 1 + sinh² = cosh².</p>
<p>L = 2{I('0', '15')}cosh(x/20) dx = 40 sinh(0.75) ≈ <b>32.9 m</b>. The cable is only 2.9 m longer than the gap, yet it sags 20(cosh 0.75 − 1) ≈ 5.9 m.</p>
<p><b>C. Switch to y to avoid trouble.</b> Find the length of y = x<sup>2/3</sup> from (0, 0) to (8, 4). The derivative (2/3)x<sup>−1/3</sup> blows up at 0. Write the same curve as x = y<sup>3/2</sup> instead:</p>
<p>L = {I('0', '4')}√(1 + 9y/4) dy = (8/27)(10<sup>3/2</sup> − 1) ≈ <b>9.07</b></p>
<p><b>D. No antiderivative, no problem.</b> One arch of y = sin x has length {I('0', 'π')}√(1 + cos² x) dx. No formula exists for this antiderivative. Simpson's rule with 4 pieces gives (π/12)(√2 + 4√1.5 + 2 + 4√1.5 + √2) ≈ 3.83. The true value is <b>3.820</b>.</p>
<p><b>E. Where is the halfway point?</b> A road follows y = (2/3)x<sup>3/2</sup> from x = 0 to 3. The distance along it is s(x) = (2/3)[(1 + x)<sup>3/2</sup> − 1]. The whole road is 14/3 long. Set s(x) = 7/3: (1 + x)<sup>3/2</sup> = 4.5, so <b>x ≈ 1.73</b>. That is past the middle, x = 1.5, because the road gets steeper.</p>
<h2 id="deep-al-check">Check any answer in ten seconds</h2>
<ul><li>It must be <b>at least</b> the straight distance between the ends.</li><li>If the curve only rises or only falls, it must be <b>at most</b> (width) + (height).</li></ul>
<p>In example A, the ends are (1, 0.375) and (2, 2.0625). The straight distance is 1.96 and width plus height is 2.69. Our 2.06 fits between them.</p>
'''

# ============ 2. surface area ============
s = tx(165, 28, 'one band: a slanted ring', 'ti') + tx(490, 28, 'cut open and laid flat', 'ti')
s += poly([(70, 90), (240, 60), (240, 200), (70, 170)], FT) + ell(70, 130, 14, 40, 'none', TEAL, 2.2) + ell(240, 130, 20, 70, FA, AMB, 2.2) + seg(70, 90, 240, 60, PINK, 3) + seg(70, 170, 240, 200, TEAL, 2.2)
s += seg(40, 130, 290, 130, GRY, 1.6, '6 4') + seg(155, 130, 155, 77, SKY, 2.2) + col(163, 112, 'r', SKY, 'start', 15) + col(150, 62, 'ds', PINK, 'middle', 15) + tx(290, 148, 'axis', 'tx')
s += seg(70, 218, 240, 218, GRY, 1.6) + tx(155, 236, 'dx is shorter than ds', 'tx')
s += rect(360, 104, 260, 34, FP, PINK, 2) + col(490, 94, 'length 2πr', SKY, 'middle', 14) + col(630, 126, 'ds', PINK, 'start', 15) + tx(490, 176, 'area of the band = 2πr ds', 'ti') + tx(490, 200, 'r is measured to the middle of the band', 'tx')
b1 = fig(s, 660, 252, 'A slanted ring around an axis with radius r and slanted width ds, and the same ring cut open into a strip',
         '<b>Figure 1.</b> The strip is as wide as the slanted edge, not as wide as its shadow on the axis.')
s = ''
cx, cy, R = 170, 140, 100
xs = [-100, -60, -20, 20, 60, 100]
cs = [FS, FT, FA, FT, FS]
for k in range(5):
    a, b = xs[k], xs[k + 1]
    up = [(cx + a + (b - a) * j / 12, math.sqrt(max(0, R * R - (a + (b - a) * j / 12) ** 2))) for j in range(13)]
    s += poly([(x, cy - y) for x, y in up] + [(x, cy + y) for x, y in reversed(up)], cs[k])
s += ell(cx, cy, R, R, 'none', TEAL, 2.4) + seg(cx - 120, cy, cx + 120, cy, GRY, 1.6, '6 4')
for a in xs[1:-1]: s += seg(cx + a, cy - math.sqrt(R * R - a * a), cx + a, cy + math.sqrt(R * R - a * a), TEAL, 1.6)
for k in range(5): s += tx(cx + xs[k] + 20, 262, '20%', 'tx')
s += tx(cx, 24, 'five slices of equal thickness', 'ti')
s += note(340, 64, ['!Same thickness, same skin', '', '#sNear the end the ring is small,', '#sbut its edge is very slanted.', '', '#aNear the middle the ring is big,', '#abut its edge is almost flat.', '', 'The two effects cancel exactly:', '!r ds = R dx on a sphere.'])
b2 = fig(s, 660, 276, 'A sphere cut into five slices of equal thickness, each carrying twenty percent of the surface',
         '<b>Figure 2.</b> Archimedes was so proud of this fact that he wanted it on his tomb.')
T['c2:surface-area-of-a-solid-of-revolution'] = f'''
<h2 id="deep-sa-band">One band at a time</h2>
{b1}
<p>Think of peeling a label off a lampshade. The label's width runs along the slanted side. Volume does not have this problem, because the sliver you miss by using dx there is too small to matter. For area, making the bands thinner does not help: each one is still too narrow by the slant factor.</p>
<h2 id="deep-sa-table">Two separate choices</h2>
<p>Choose the radius from the <b>axis</b>. Choose dx or dy from whichever is <b>easier</b>. Any pairing works, as long as everything ends up in one letter.</p>
{table([['Axis', 'Radius', 'With dx', 'With dy'], ['x-axis', 'y', 'replace y with f(x)', 'leave y alone'], ['y-axis', 'x', 'leave x alone', 'replace x with g(y)'], ['y = k', '|y − k|', '|f(x) − k|', '|y − k|']])}
<h2 id="deep-sa-sphere">A surprise about spheres</h2>
{b2}
<p>The part of Earth between the two tropics (23.4° north and south) has thickness 2R sin 23.4°. Divide by the full thickness 2R: about <b>40%</b> of Earth's surface is in the tropics.</p>
<h2 id="deep-sa-ex">Worked examples</h2>
<p><b>A. Any cone.</b> Turn y = (r/h)x, 0 ≤ x ≤ h, about the x-axis. The root is a constant, √(1 + r²/h²) = ℓ/h, where ℓ is the slant length.</p>
<p>S = 2π(r/h)(ℓ/h){I('0', 'h')}x dx = <b>πrℓ</b>. This is the side only, without the base.</p>
<p><b>B. A perfect square again.</b> Turn y = x³/6 + 1/(2x), 1 ≤ x ≤ 2, about the x-axis. From the arc length topic, ds = (x²/2 + 1/(2x²)) dx.</p>
<p>1. Multiply: y · ds/dx = x⁵/12 + x/3 + 1/(4x³).<br>2. S = 2π[x⁶/72 + x²/6 − 1/(8x²)]<sub>1</sub><sup>2</sup><br>3. = 2π(7/8 + 1/2 + 3/32) = <b>47π/16 ≈ 9.23</b></p>
<p><b>C. A dish antenna.</b> A dish is 4 m across and 0.5 m deep. Its shape is y = x²/8 turned about the y-axis, for 0 ≤ x ≤ 2.</p>
<p>S = 2π{I('0', '2')}x√(1 + x²/16) dx. With u = 1 + x²/16 this is 16π{I('1', '1.25')}√u du = (32π/3)(1.25<sup>3/2</sup> − 1) ≈ <b>13.3 m²</b></p>
<p>Check: a flat disk 4 m across has area 12.6 m². A shallow dish should need slightly more, and it does.</p>
<p><b>D. The same curve, two axes.</b> The line y = 2x + 1 on [0, 1] has ds = √5 dx. About the x-axis: 2π√5{I('0', '1')}(2x + 1) dx = <b>4π√5</b>. About the y-axis: 2π√5{I('0', '1')}x dx = <b>π√5</b>. The curve is the same, but it is closer to the y-axis, so it sweeps less.</p>
<h2 id="deep-sa-check">A quick check</h2>
<p>S = 2π × (average distance of the curve from the axis) × (length of the curve). In D the curve is √5 long and its average distance from the x-axis is 2, which gives 4π√5 at once.</p>
'''

# ============ 3. work ============
s = ''
q = plot(50, 42, 250, 180, (0, .23), (0, 276), [(0, '0'), (.1, '0.1'), (.2, '0.2')], [(0, '0'), (120, '120'), (240, '240')])
k = lambda x: 1200 * x
s += q.s + area(q, k, 0, .1, FT) + area(q, k, .1, .2, FP) + gr(q, k, 0, .22, TEAL) + sg(q, .1, 0, .1, 120, GRY, 1.6, '4 3') + sg(q, .2, 0, .2, 240, GRY, 1.6, '4 3')
s += col(q.X(.073), q.Y(28), '6 J', TEAL, 'middle', 14) + col(q.X(.155), q.Y(70), '18 J', PINK, 'middle', 14) + tx(175, 28, 'force (N) against stretch (m)', 'ti')
q = plot(390, 42, 240, 180, (0, 4.4), (0, 1.15), nt(0, 4), [(0, '0'), (1, 'mg')])
h = lambda x: 1 / (1 + x) ** 2
s += q.s + area(q, h, 0, 4, FA) + gr(q, h, 0, 4.4, AMB) + sg(q, 0, 1, 4.4, 1, GRY, 1.6, '5 4') + tx(510, 28, 'weight against height', 'ti') + tx(510, 252, 'height in Earth radii', 'tx') + tx(175, 252, 'the next 0.1 m costs three times as much', 'tx')
c1 = fig(s, 660, 268, 'Left, a spring force line with the first and second tenth of a meter shaded. Right, the weight of an object falling off with height',
         '<b>Figure 1.</b> Work is the area under the force graph. On the left force grows, on the right it fades.')
s = tx(180, 26, 'a bowl of water, radius 2 m', 'ti')
cx, cy, R = 180, 66, 130
arc = [(cx + R * math.cos(pi * j / 60), cy + R * math.sin(pi * j / 60)) for j in range(61)]
s += poly(arc, FS) + '<polyline points="%s" style="fill:none;stroke:%s;stroke-width:3"/>' % (' '.join('%.1f,%.1f' % z for z in arc), GRY)
y = 62
w = math.sqrt(R * R - y * y)
s += rect(cx - w, cy + y - 5, 2 * w, 10, FP, PINK, 2) + seg(cx - R, cy, cx + R, cy, SKY, 2) + arr(cx - 46, cy + y - 7, cx - 46, cy + 3, AMB, 2.4) + col(cx - 54, cy + 34, 'lift y', AMB, 'end', 13.5)
s += seg(cx, cy, cx + w, cy + y, TEAL, 2, '5 4') + col(cx + 62, cy + 24, '2', TEAL, 'middle', 14) + seg(cx, cy, cx, cy + y - 5, GRY, 1.4, '3 3') + col(cx + 50, cy + y + 22, '√(4 − y²)', PINK, 'middle', 13.5)
s += note(360, 70, ['!One layer at depth y', '', '#pradius √(4 − y²)', 'area π(4 − y²)', 'weight 9800 π(4 − y²) dy', '#alift y', '', '!Multiply, then add', 'W = 9800π ∫ y(4 − y²) dy', 'y from 0 to 2'])
c2 = fig(s, 660, 268, 'A half-sphere bowl of water with one thin layer at depth y, its radius from the Pythagorean theorem and its lift distance',
         '<b>Figure 2.</b> Measuring y down from the rim makes the lift distance simply y.')
T['c2:work-done-by-a-variable-force'] = f'''
<h2 id="deep-wk-area">Work is an area</h2>
{c1}
<p>Two kinds of problem look alike but are sliced differently.</p>
<ul><li><b>Slice the path.</b> One object moves and the force on it changes. Springs, leaking buckets and rockets are like this: W = ∫F(x) dx.</li><li><b>Slice the stuff.</b> Each piece has a fixed weight but travels its own distance. Tanks and ropes are like this: W = ∫(distance) d(weight).</li></ul>
<h2 id="deep-wk-bowl">Setting up a tank</h2>
{c2}
<p>The integral is {I('0', '2')}(4y − y³) dy = 8 − 4 = 4. So W = 39,200π ≈ <b>1.23 × 10⁵ J</b>.</p>
<h2 id="deep-wk-ex">Worked examples</h2>
<p><b>A. The next piece of stretch.</b> Stretching a spring 0.1 m past its natural length takes 6 J. How much work for the next 0.1 m?</p>
<p>½k(0.1)² = 6 gives k = 1200 N/m. Then ½(1200)(0.2² − 0.1²) = <b>18 J</b>. Equal stretches cost 1, 3, 5, 7, … times as much.</p>
<p><b>B. Everything changes at once.</b> A 10 lb bucket holds 30 lb of sand. It is pulled up 40 ft with rope that weighs 0.5 lb/ft. Sand leaks steadily, and half is gone at the top. At height x:</p>
{table([['Part', 'Force', 'Work from 0 to 40'], ['bucket', '10', '400'], ['sand', '30 − (15/40)x', '1200 − 300 = 900'], ['rope still hanging', '0.5(40 − x)', '800 − 400 = 400']])}
<p>Total: <b>1700 ft·lb</b>. Doing each part by itself is easier than one long formula.</p>
<p><b>C. Gas pushing a piston.</b> Gas at 200 kPa fills 1 L and expands to 3 L at constant temperature, so PV stays 200 kPa·L = 200 J. The work it does is ∫P dV = {I('1', '3')}200/V dV = 200 ln 3 ≈ <b>220 J</b>.</p>
<p><b>D. Lifting a satellite.</b> Weight drops with distance r from Earth's center: F = mgR²/r². Lift 1000 kg from the ground (R = 6.37 × 10⁶ m) to 400 km.</p>
<p>W = mgR²{I('R', 'R + h')}r<sup>−2</sup> dr = mgR²(1/R − 1/(R + h)) = mgh · R/(R + h) ≈ <b>3.69 × 10⁹ J</b>. The simple mgh gives 3.92 × 10⁹ J, about 6% too much. This is only the lifting. Reaching orbital speed takes far more.</p>
<h2 id="deep-wk-check">Check a tank with one multiplication</h2>
<p><b>Work = total weight × how far the center of mass rises.</b> For the bowl, the weight is 9800 · (2/3)π(2)³, and the center of a half-ball is 3/8 of the radius below the rim, which is 0.75 m. The product is 39,200π J, the same answer. A rope works the same way: 100 ft at 2 lb/ft is 200 lb whose middle rises 50 ft, so 10,000 ft·lb.</p>
'''

# ============ 4. fluid force ============
s = tx(165, 28, 'push on a dam, seen from the side', 'ti')
s += rect(60, 56, 150, 170, FS) + seg(60, 56, 210, 56, SKY, 2) + rect(210, 46, 26, 180, 'rgba(148,163,184,.25)', GRY, 1.6) + seg(40, 226, 290, 226, GRY, 2)
for j in range(1, 7):
    yy = 56 + 170 * j / 6 - 8
    s += arr(210 - 95 * (yy - 56) / 170 - 6, yy, 208, yy, PINK, 2.2)
s += seg(210, 56, 210 - 101, 226, PINK, 1.6, '4 3')
s += arr(320, 56 + 170 * 2 / 3, 240, 56 + 170 * 2 / 3, AMB, 3) + col(282, 56 + 170 * 2 / 3 - 10, 'push back', AMB) + tx(165, 250, 'the total acts ⅔ of the way down', 'tx')
s += note(390, 74, ['!Why ⅔ of the way down', '', 'The pressure graph is a triangle.', 'A triangle balances one third', 'of the way up from its wide end.', '', '#pTotal push = area of the triangle', '#p× width of the dam', '', '!F = ½wH² × width'])
d1 = fig(s, 660, 266, 'A dam with pressure arrows that grow with depth, and the single balancing force two thirds of the way down',
         '<b>Figure 1.</b> Pressure is zero at the surface and grows steadily.')
s = seg(20, 50, 640, 50, SKY, 2.4) + tx(330, 34, 'water surface', 'tx')
base = 50 + 3 * 38
u = 38
s += seg(20, base, 640, base, AMB, 1.6, '6 4') + tx(636, base - 8, 'centers 3 m down', 'tx', 'end')
s += rect(110 - u, base - u, 2 * u, 2 * u, FT, TEAL, 2.2)
rr = math.sqrt(4 / pi) * u
s += ell(290, base, rr, rr, FP, PINK, 2.2)
ht = math.sqrt(8) * u
s += poly([(470 - ht / 2, base + ht / 3), (470 + ht / 2, base + ht / 3), (470, base - 2 * ht / 3)], FS, SKY, 2.2)
for x in (110, 290, 470): s += dot(x, base, 'dt2', 4)
for x, t in ((110, 'square'), (290, 'circle'), (470, 'triangle')): s += tx(x, 232, t, 'ti') + tx(x, 252, '4 m², 117,600 N', 'tx')
d2 = fig(s, 660, 268, 'A square, a circle and a triangle of equal area with their centroids at the same depth',
         '<b>Figure 2.</b> Same area and same centroid depth, so the same force. The shape does not matter.')
T['c2:fluid-force-and-hydrostatic-pressure'] = f'''
<h2 id="deep-ff-tri">The pressure triangle</h2>
{d1}
<p>Notice what is missing: how far the water stretches behind the dam. A lake and a narrow channel of the same depth push equally hard.</p>
<h2 id="deep-ff-cent">A shortcut that is exact</h2>
{d2}
<p><b>F = (weight density) × (depth of the centroid) × (area).</b> Here 9800 · 3 · 4 = 117,600 N. It works because ∫(depth)(width) d(depth) is exactly (centroid depth) × (area). That is the definition of the centroid, which is the next topic. Use the integral when you are asked to show the setup, and this to check it.</p>
<p>The force <b>acts</b> a little below the centroid, though, because the deeper half is pushed harder.</p>
<h2 id="deep-ff-ex">Worked examples</h2>
<p><b>A. A gate that wants to tip.</b> A gate is 2 m wide and 3 m deep, with its top at the surface and a hinge along the bottom.</p>
<p>1. Force: 9800{I('0', '3')}2h dh = 9800 · 9 = <b>88,200 N</b>.<br>2. Turning effect about the hinge: each strip is 3 − h above it, so 9800{I('0', '3')}2h(3 − h) dh = 9800 · 9 = <b>88,200 N·m</b>.<br>3. Divide: the force acts 1 m above the hinge, one third of the way up, as Figure 1 promised.</p>
<p><b>B. Water on both sides.</b> A 6 m wide lock gate has water 4 m deep on one side and 2.5 m deep on the other. The net force is ½(9800)(6)(4² − 2.5²) = 29,400(9.75) ≈ <b>287,000 N</b>, toward the shallow side.</p>
<p><b>C. Half a tank of oil.</b> A round tank lies on its side. Its flat ends have radius 1.5 m. It is half full of oil with density 900 kg/m³. The wet part of one end is a half-disk with its straight edge at the surface.</p>
<p>F = 900(9.8){I('0', '1.5')}h · 2√(2.25 − h²) dh. With u = 2.25 − h² the integral is (2/3)(1.5)³ = 2.25. So F = 8820(2.25) ≈ <b>19,800 N</b>.</p>
<p><b>D. A sloping floor.</b> A pool is 5 m wide and 10 m long. Its floor slopes from 1 m deep to 3 m deep. The floor's slanted length is √(10² + 2²) ≈ 10.2 m, so its area is 51.0 m². The centroid is 2 m down.</p>
<p>F = 9800 · 2 · 51.0 ≈ <b>1.00 × 10⁶ N</b>, at a right angle to the floor. In the integral, the strip's width is ds, just as in surface area.</p>
<h2 id="deep-ff-origin">Where should zero be?</h2>
{table([['Put zero at', 'Depth of a strip', 'Good for'], ['the surface, counting down', 'h', 'rectangles, trapezoids, triangles'], ['the center of a circle, counting up', 'd − y', 'round plates: the odd part cancels'], ['the bottom, counting up', 'H − y', 'parabolas and other y = f(x) edges']])}
<p>Write the depth of a strip in words first. If your depth is negative anywhere on the plate, the origin and the formula do not match.</p>
'''

# ============ 5. centroids ============
s = ''
q = plot(44, 42, 250, 190, (0, 2.5), (0, 4.5), nt(0, 2), nt(0, 4))
f = lambda x: 4 - x * x
s += q.s + area(q, f, 0, 2, FT) + gr(q, f, 0, 2.06, TEAL) + rect(q.X(1.3) - 5, q.Y(f(1.3)), 10, q.Y(0) - q.Y(f(1.3)), FP, PINK) + pt(q, 1.3, f(1.3) / 2, 'dt', 4)
s += sg(q, 0, 1.6, .75, 1.6, AMB, 1.6, '4 3') + sg(q, .75, 0, .75, 1.6, AMB, 1.6, '4 3') + pt(q, .75, 1.6) + col(q.X(.75), q.Y(1.85), '(0.75, 1.6)', AMB, 'middle', 13) + tx(169, 28, 'the region under 4 − x²', 'ti')
s += note(340, 66, ['!One strip at x', '', '#pheight 4 − x²', 'its own center is halfway up,', 'at height (4 − x²)/2', '', '!Two weighted averages', '#ax̄: average of x', '#aȳ: average of (4 − x²)/2', 'weighted by strip area'])
e1 = fig(s, 660, 258, 'The region under 4 minus x squared in the first quadrant with one strip, the center of the strip and the centroid',
         '<b>Figure 1.</b> Each strip votes for its own center. Bigger strips get bigger votes.')
s = ''
q = plot(44, 42, 180, 180, (0, 4.5), (0, 4.5), nt(0, 4), nt(0, 4))
s += q.s + rect(q.X(0), q.Y(1), q.X(4) - q.X(0), q.Y(0) - q.Y(1), FT, TEAL, 2) + rect(q.X(0), q.Y(4), q.X(1) - q.X(0), q.Y(1) - q.Y(4), FA, AMB, 2)
s += pt(q, 2, .5, 'dt') + pt(q, .5, 2.5, 'dt') + sg(q, 2, .5, .5, 2.5, GRY, 1.4, '4 3') + pt(q, 9.5 / 7, 9.5 / 7) + col(q.X(1.5), q.Y(1.62), '(1.36, 1.36)', PINK, 'start', 13) + tx(134, 28, 'two rectangles', 'ti')
s += ell(420, 132, 84, 84, FS, SKY, 2.2) + ell(462, 132, 28, 28, 'rgba(148,163,184,.3)', GRY, 1.8, '5 4') + dot(420, 132, 'dt', 3.5) + dot(420 - .1875 * 28, 132, 'dt2', 4) + tx(420, 28, 'a disk with a hole', 'ti') + col(408, 156, 'centroid', PINK, 'end', 13) + tx(462, 136, 'hole', 'tx') + tx(420, 240, 'shifts away from the hole', 'tx') + tx(134, 250, 'centroid outside the metal', 'tx')
s += tx(594, 96, 'add pieces,', 'tx') + tx(594, 116, 'subtract holes', 'tx')
e2 = fig(s, 660, 266, 'An L shape made of two rectangles with its centroid in the empty corner, and a disk with an off-center hole',
         '<b>Figure 2.</b> Shapes made of simple parts need no integral at all.')
T['c2:centroids-and-the-center-of-mass'] = f'''
<h2 id="deep-ce-vote">A weighted average</h2>
{e1}
<p>1. Area: {I('0', '2')}(4 − x²) dx = 16/3.<br>2. x̄ = (3/16){I('0', '2')}x(4 − x²) dx = (3/16)(4) = <b>3/4</b>.<br>3. ȳ = (3/16){I('0', '2')}½(4 − x²)² dx = (3/16)(128/15) = <b>8/5</b>.</p>
<p>Does it look right? The region is heavier on the left and at the bottom, so x̄ should be under 1 and ȳ under 2. Both are.</p>
<h2 id="deep-ce-parts">Pieces and holes</h2>
{e2}
<p><b>The L shape.</b> The flat piece has area 4 and center (2, 0.5). The upright piece has area 3 and center (0.5, 2.5). So x̄ = (4·2 + 3·0.5)/7 = 9.5/7 ≈ 1.36, and ȳ comes out the same. A cardboard L cannot be balanced on a finger, because its balance point is in the air.</p>
<p><b>The hole.</b> A disk of radius 3 has a hole of radius 1 centered 1.5 to the right. Count the hole as negative area: x̄ = (9π·0 − π·1.5)/(9π − π) = <b>−0.1875</b>.</p>
<h2 id="deep-ce-ex">Worked examples</h2>
<p><b>A. When the density changes.</b> A 3 m rod has density 2 + x kg/m at distance x from its light end.</p>
<p>Mass = {I('0', '3')}(2 + x) dx = 10.5 kg. Moment = {I('0', '3')}x(2 + x) dx = 18 kg·m. So x̄ = 18/10.5 ≈ <b>1.71 m</b>, slightly toward the heavy end.</p>
<p><b>B. A region that is not under a curve.</b> Between y = x + 2 and y = x², from x = −1 to 2. The area is 9/2.</p>
<p>x̄ = (2/9){I('−1', '2')}x(x + 2 − x²) dx = (2/9)(9/4) = <b>1/2</b>. ȳ = (2/9){I('−1', '2')}½[(x + 2)² − x⁴] dx = (2/9)(36/5) = <b>8/5</b>.</p>
<p><b>C. Where is the center of a bent wire?</b> A quarter circle of wire with radius a turns about the y-axis into a half-sphere of area 2πa². The wire is πa/2 long. Pappus for surfaces says (length)(2πx̄) = area, so x̄ = <b>2a/π ≈ 0.64a</b>. The filled quarter disk has x̄ = 4a/(3π) ≈ 0.42a, closer to the corner, because it includes the inside.</p>
<h2 id="deep-ce-pappus">Why Pappus works</h2>
<p>Turn a region about the y-axis with shells: V = 2π∫x(f − g) dx. But ∫x(f − g) dx is x̄A, by the definition of x̄. So V = 2πx̄ · A. The proof is one line, and it only needs the region to stay on one side of the axis.</p>
<h2 id="deep-ce-know">Worth knowing by heart</h2>
{table([['Shape', 'Centroid'], ['triangle', 'one third of the way up from any side'], ['half-disk, radius a', '4a/(3π) ≈ 0.42a from the straight edge'], ['quarter disk', '4a/(3π) from both straight edges'], ['under y = x<sup>n</sup> on [0, 1]', 'x̄ = (n + 1)/(n + 2)'], ['any shape with two lines of symmetry', 'where the lines cross']])}
'''

# ============ unit page ============
T['c2:02-arc-length-surface-area-work-and-mass'] = f'''
<h2 id="deep-unit">How to study this unit</h2>
<ol><li>Do not memorize five formulas. For each topic, practice saying what one thin slice is and what it contributes.</li><li>Start with {lk('arc-length-of-a-curve', 'arc length')}. Surface area is arc length with a radius attached.</li><li>{lk('work-done-by-a-variable-force', 'Work')} and {lk('fluid-force-and-hydrostatic-pressure', 'fluid force')} are mostly about setup. Draw the slice and label its depth, its width and its distance.</li><li>Save {lk('centroids-and-the-center-of-mass', 'centroids')} for last. They give you a one-line check for everything before them.</li></ol>
<h2 id="deep-unit-slice">What one slice contributes</h2>
{table([['Topic', 'One slice', 'Quick check'], ['arc length', 'ds', 'longer than the straight distance'], ['surface area', '2πr ds', 'average radius × 2π × length'], ['work, moving object', 'F(x) dx', 'average force × distance'], ['work, tanks and ropes', '(distance) × (weight of the slice)', 'weight × rise of the center of mass'], ['fluid force', 'w × (depth) × (strip area)', 'w × centroid depth × area'], ['centroid', '(position) × (strip area)', 'inside the smallest box around the region']])}
<h2 id="deep-unit-check">Check yourself</h2>
<p><b>1.</b> Length of y = (1/3)(x² + 2)<sup>3/2</sup> on [0, 3]. &nbsp; <b>2.</b> Area when y = 3x, 0 ≤ x ≤ 2, turns about the x-axis. &nbsp; <b>3.</b> A force of 20 N holds a spring 0.25 m past its natural length. Work to stretch it from natural length to 0.5 m? &nbsp; <b>4.</b> Work to pull up 60 ft of hanging rope that weighs 1.5 lb/ft. &nbsp; <b>5.</b> Force of water on a vertical gate 3 m wide and 2 m deep, top at the surface. &nbsp; <b>6.</b> Centroid of the region under y = 1/x from 1 to e.</p>
<p><b>Answers:</b> 12; 12π√10 ≈ 119; 10 J; 2700 ft·lb; 58,800 N; (e − 1, ½(1 − 1/e)) ≈ (1.72, 0.32).</p>
'''
write('c2u2.json', T)
