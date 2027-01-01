# builds c2u1.json: long-form "in depth" sections for Euler, Calculus II unit 1 (Area and Volume by Integration). Run from this folder.
from c1_fig import *

T = {}


def I(a, b):
    return '∫<sub>%s</sub><sup>%s</sup>' % (a, b)


def lk(i, t, c='c2'):
    return '<a class="cm-l" data-p="%s:%s">%s</a>' % (c, i, t)


# ============ 1. area in x ============
s = ''
for i, (ttl, f, g, a, b, lo, hi, yr, nt) in enumerate((
        ('two curves only', lambda x: 3 - x * x, lambda x: x + 1, -2, 1, -2.4, 1.8, (-2, 4), 'the meeting points'),
        ('one wall', lambda x: 4 - x * x / 2, lambda x: x, 0, 2, -.6, 3, (-1, 5), 'a wall and a meeting point'),
        ('two walls', lambda x: 1 + x * x / 4, lambda x: -.5 * x, -1, 2, -1.8, 2.8, (-2, 4), 'the two walls'))):
    q = plot(36 + 214 * i, 42, 180, 170, (lo, hi), yr, [(k, str(k).replace('-', '−')) for k in range(-3, 4) if lo <= k <= hi], [(k, str(k).replace('-', '−')) for k in range(yr[0], yr[1] + 1, 2)])
    s += q.s + area(q, f, a, b, FT, g) + gr(q, f, max(lo, -2.3) if i == 0 else lo, hi, TEAL) + gr(q, g, lo, hi, AMB)
    if i == 1: s += sg(q, 0, -1, 0, 5, PINK, 2.2)
    if i == 2: s += sg(q, -1, -2, -1, 4, PINK, 2.2) + sg(q, 2, -2, 2, 4, PINK, 2.2)
    if i == 0: s += pt(q, -2, -1) + pt(q, 1, 2)
    if i == 1: s += pt(q, 2, 2)
    s += tx(126 + 214 * i, 28, ttl, 'ti') + tx(126 + 214 * i, 240, nt, 'tx')
a1 = fig(s, 660, 256, 'Three regions: one closed by two curves, one closed by a vertical line on the left, one between two vertical lines',
         '<b>Figure 1.</b> Where the limits come from. A “wall” is a vertical line given in the problem.')
p = plot(50, 24, 330, 220, (-2.6, 2.6), (-3, 3), ints(-2, 2), ints(-2, 2))
f = lambda x: x ** 3 - 3 * x
s = p.s + area(p, f, -2, 0, FT, lambda x: x) + area(p, lambda x: x, 0, 2, FP, f) + gr(p, f, -2.1, 2.1, TEAL) + sg(p, -2.6, -2.6, 2.6, 2.6, AMB, 2.6) + pt(p, -2, -2) + pt(p, 0, 0) + pt(p, 2, 2)
s += col(p.X(-1), p.Y(.5), '4', TEAL, 'middle', 16) + col(p.X(1), p.Y(-.75), '4', PINK, 'middle', 16)
s += note(414, 62, ['!x³ − 3x and x', '', 'They meet at −2, 0 and 2.', '', '#tleft: cubic − line', '#pright: line − cubic', '', 'Both pieces are 4.', '!Total 8, not 0.'])
a2 = fig(s, 660, 272, 'The cubic x cubed minus 3x and the line y equals x enclosing two equal regions',
         '<b>Figure 2.</b> A middle crossing makes two regions. Half-turn symmetry makes them equal.')
T['c2:setting-up-area-integrals-between-curves'] = f'''
<h2 id="deep-aa-walls">What closes the region?</h2>
{a1}
<p>Before you integrate, trace the edge of the region with a finger. Name each piece of the edge as you go. If you cannot get back to where you started, something is missing from your sketch.</p>
<h2 id="deep-aa-two">Two regions</h2>
{a2}
<p>When the picture has symmetry, compute one piece and double it. Here both curves are odd, so 2{I('0', '2')}(4x − x³) dx = 2(8 − 4) = 8.</p>
<h2 id="deep-aa-ex">Worked examples</h2>
<p><b>A. An arctangent appears.</b> Find the area between y = 2/(1 + x²) and y = x².</p>
<p>1. Meet: x²(1 + x²) = 2, so x² = 1 and x = ±1.<br>2. At x = 0 the first curve is on top (2 against 0).<br>3. By symmetry, A = 2{I('0', '1')}[2/(1 + x²) − x²] dx = 2[2 arctan x − x³/3]<sub>0</sub><sup>1</sup><br>4. = 2(π/2 − 1/3) = <b>π − 2/3 ≈ 2.47</b></p>
<p><b>B. Cutting a region in half.</b> Which line y = b cuts the region between y = x² and y = 4 into equal areas?</p>
<p>1. The whole area is {I('−2', '2')}(4 − x²) dx = 32/3.<br>2. The part under y = b runs from −√b to √b. Its area is (4/3)b<sup>3/2</sup>.<br>3. Set (4/3)b<sup>3/2</sup> = 16/3. Then b<sup>3/2</sup> = 4 and <b>b = 4<sup>2/3</sup> ≈ 2.52</b>.</p>
<p>The line is above the middle height, 2, because the region is wider at the top.</p>
<p><b>C. Solving for a letter.</b> For which c &gt; 0 do y = x² and y = cx enclose an area of 36? They meet at 0 and c. The area is {I('0', 'c')}(cx − x²) dx = c³/6. So c³ = 216 and <b>c = 6</b>.</p>
<p><b>D. When the crossing is not a nice number.</b> y = cos x and y = x² meet where cos x = x². Newton's method gives x ≈ 0.8241. Then A = 2{I('0', '0.8241')}(cos x − x²) dx = 2(0.7339 − 0.1866) ≈ <b>1.09</b>. Keep four digits until the end.</p>
<h2 id="deep-aa-use">An area with a meaning: who has the income?</h2>
<p>Line people up from poorest to richest. Let L(x) be the share of all income earned by the poorest fraction x. If everyone earns the same, L(x) = x. The <b>Gini index</b> is twice the area between y = x and y = L(x). It is 0 for perfect equality and close to 1 when one person has everything.</p>
<p>For L(x) = 0.6x² + 0.4x: G = 2{I('0', '1')}(0.6x − 0.6x²) dx = 2(0.1) = <b>0.20</b>.</p>
<h2 id="deep-aa-check">Two quick checks</h2>
<ul><li>The answer must be positive. If it is not, top and bottom are swapped somewhere.</li><li>Draw a box around the region. In example A the box is 2 wide and 2 tall, so the area must be under 4.</li></ul>
'''

# ============ 2. area in y ============
s = ''
for i, ttl in enumerate(('vertical: the bottom changes', 'horizontal: nothing changes')):
    q = plot(40 + 320 * i, 42, 270, 170, (0, 4.6), (-.5, 2.5), ints(0, 4), ints(0, 2))
    s += q.s + poly([(q.X(.1 * k), q.Y(math.sqrt(.1 * k))) for k in range(41)] + [(q.X(2), q.Y(0))], FT) + gr(q, math.sqrt, 0, 4.6, TEAL) + sg(q, 1.5, -.5, 4.5, 2.5, AMB, 2.6)
    if i == 0: s += rect(q.X(1), q.Y(1), 9, q.Y(0) - q.Y(1), FP, PINK) + rect(q.X(2.9), q.Y(math.sqrt(2.95)), 9, q.Y(.97) - q.Y(math.sqrt(2.95)), FP, PINK) + sg(q, 2, 0, 2, math.sqrt(2), GRY, 1.4, '4 3')
    else: s += rect(q.X(.25), q.Y(.5) - 5, q.X(2.5) - q.X(.25), 9, FP, PINK) + rect(q.X(2.25), q.Y(1.5) - 5, q.X(3.5) - q.X(2.25), 9, FP, PINK)
    s += pt(q, 4, 2) + pt(q, 2, 0) + tx(175 + 320 * i, 28, ttl, 'ti')
s += tx(175, 240, 'two integrals, split at x = 2', 'tx') + tx(495, 240, 'one integral, y from 0 to 2', 'tx')
b1 = fig(s, 660, 256, 'The region under root x and above the line y equals x minus 2, sliced vertically and horizontally',
         '<b>Figure 1.</b> The region bounded by y = √x, y = x − 2 and the x-axis.')
p = plot(50, 24, 330, 220, (-3.6, 3.6), (-2.5, 2.5), ints(-3, 3), ints(-2, 2))
h = lambda y: y ** 3 - 4 * y
ys = [k / 40 for k in range(0, 81)]
s = p.s + poly([(p.X(h(y)), p.Y(y)) for y in ys], FP) + poly([(p.X(h(-y)), p.Y(-y)) for y in ys], FT) + para(p, [(h(y), y) for y in [-2.33 + 4.66 * k / 160 for k in range(161)] if abs(h(y)) <= 3.6], SKY)
s += rect(p.X(h(1)), p.Y(1) - 5, p.X(0) - p.X(h(1)), 9, FP, PINK) + rect(p.X(0), p.Y(-1) - 5, p.X(h(-1)) - p.X(0), 9, FT, TEAL) + pt(p, 0, 2) + pt(p, 0, 0) + pt(p, 0, -2)
s += note(414, 62, ['!x = y³ − 4y and the y-axis', '', '#pabove: right edge is x = 0', 'width 0 − (y³ − 4y)', '', '#tbelow: left edge is x = 0', 'width (y³ − 4y) − 0', '', 'Each loop is 4. Total 8.'])
b2 = fig(s, 660, 272, 'The sideways cubic x equals y cubed minus 4y forming one loop on each side of the y-axis',
         '<b>Figure 2.</b> This curve fails the vertical line test, but x is a perfectly good function of y.')
T['c2:area-integrals-with-respect-to-y'] = f'''
<h2 id="deep-ay-same">One region, two ways</h2>
{b1}
<p><b>Horizontally:</b> the left end is x = y² and the right end is x = y + 2.</p>
<p>A = {I('0', '2')}(y + 2 − y²) dy = 2 + 4 − 8/3 = <b>10/3</b></p>
<p><b>Vertically:</b> {I('0', '2')}√x dx + {I('2', '4')}(√x − x + 2) dx. It gives the same 10/3, with twice the work.</p>
<h2 id="deep-ay-loop">Curves that only make sense in y</h2>
{b2}
<h2 id="deep-ay-tilt">A safe way to switch</h2>
<ol><li>Turn your paper so the y-axis points to the right, or tilt your head.</li><li>Solve each edge for x. An even function such as y = x² gives two pieces, x = √y and x = −√y. Pick the one your region uses.</li><li>Find the lowest and highest y in the region. Those are your limits.</li><li>Write (right − left) dy. Every letter in the integral should now be y.</li></ol>
<h2 id="deep-ay-ex">Worked examples</h2>
<p><b>A. A triangle from its corners.</b> The corners are (0, 0), (3, 1) and (1, 2). The left edge is x = y/2. The right edge is x = 3y up to y = 1, then x = 5 − 2y.</p>
<p>A = {I('0', '1')}(3y − y/2) dy + {I('1', '2')}(5 − 2y − y/2) dy = 1.25 + 1.25 = <b>2.5</b>. Check with geometry: ½|3·2 − 1·1| = 2.5.</p>
<p><b>B. An integral you cannot do yet.</b> {I('0', '1')}arcsin x dx looks hard. Draw it inside the rectangle that is 1 wide and π/2 tall. The rest of the rectangle, to the left of the curve, is {I('0', 'π/2')}sin y dy = 1. So the integral is <b>π/2 − 1 ≈ 0.571</b>.</p>
<p><b>C. The same trick for the logarithm.</b> {I('1', '4')}ln x dx: the rectangle 4 wide and ln 4 tall has area 4 ln 4. The part to the left of the curve is {I('0', 'ln 4')}e<sup>y</sup> dy = 3. So the answer is <b>4 ln 4 − 3 ≈ 2.55</b>.</p>
<p><b>D. Two parabolas on their sides.</b> Take x = 2y² and x = 4 + y². They meet when y² = 4. At y = 0 the second is farther right. A = {I('−2', '2')}(4 − y²) dy = <b>32/3</b>.</p>
<h2 id="deep-ay-pick">Which direction?</h2>
{table([['The edges are', 'Slice'], ['all given as y = f(x), no corner on top or bottom', 'vertically, dx'], ['given as x = g(y)', 'horizontally, dy'], ['a top or bottom with a corner in it', 'try horizontally'], ['a left or right side with a corner in it', 'try vertically'], ['corners on every side, like example A', 'either way needs a split']])}
'''

# ============ 3. washers ============
s = ''
for i, (ttl, vol) in enumerate((('about y = 0', '8π'), ('about y = 2', '40π/3'), ('about x = 0', '128π/5'), ('about x = 4', '256π/15'))):
    q = plot(24 + 158 * i, 42, 138, 120, (-.5, 4.8), (-.5, 2.8), [(0, '0'), (4, '4')], [(0, '0'), (2, '2')])
    s += q.s + area(q, math.sqrt, 0, 4, FT) + gr(q, math.sqrt, 0, 4, TEAL, 2.2)
    if i == 0: s += sg(q, -.5, 0, 4.8, 0, PINK, 2.4, '6 4') + sg(q, 2.2, 0, 2.2, 1.48, AMB, 2.2) + col(q.X(2.05), q.Y(.55), 'R', AMB, 'end')
    if i == 1: s += sg(q, -.5, 2, 4.8, 2, PINK, 2.4, '6 4') + sg(q, 2.5, 2, 2.5, 0, AMB, 2.2) + sg(q, 1.1, 2, 1.1, 1.05, SKY, 2.2) + col(q.X(2.68), q.Y(.6), 'R', AMB, 'start') + col(q.X(.92), q.Y(1.42), 'r', SKY, 'end')
    if i == 2: s += sg(q, 0, -.5, 0, 2.8, PINK, 2.4, '6 4') + sg(q, 0, .45, 4, .45, AMB, 2.2) + sg(q, 0, 1.35, 1.82, 1.35, SKY, 2.2) + col(q.X(3.2), q.Y(.62), 'R', AMB) + col(q.X(.8), q.Y(1.52), 'r', SKY)
    if i == 3: s += sg(q, 4, -.5, 4, 2.8, PINK, 2.4, '6 4') + sg(q, .81, .9, 4, .9, AMB, 2.2) + col(q.X(2.6), q.Y(.45), 'R', AMB)
    s += tx(93 + 158 * i, 28, ttl, 'ti') + tx(93 + 158 * i, 192, 'V = ' + vol, 'tx')
c1 = fig(s, 660, 208, 'The same region under root x turned about four different axes, with the outer and inner radii drawn each time',
         '<b>Figure 1.</b> One region, four axes (dashed), four solids. Radii always start at the axis.')
p = plot(50, 24, 330, 190, (-4.6, 4.6), (-2.65, 2.65), ints(-4, 4, 2), ints(-2, 2))
ux = p.X(1) - p.X(0)
s = p.s + ell(p.X(3), p.Y(0), ux, p.Y(0) - p.Y(1), FT, TEAL, 2.2) + ell(p.X(-3), p.Y(0), ux, p.Y(0) - p.Y(1), 'none', TEAL, 1.6, '5 4') + sg(p, 0, -2.65, 0, 2.65, PINK, 2.4, '6 4')
c = .5
w = math.sqrt(1 - c * c)
s += sg(p, 0, c, 3 + w, c, AMB, 2.2) + sg(p, 0, .15, 3 - math.sqrt(1 - .15 ** 2), .15, SKY, 2.2) + pt(p, 3, 0, 'dt') + col(p.X(1.3), p.Y(.72), 'R', AMB, 'middle', 14) + col(p.X(1.3), p.Y(-.42), 'r', SKY, 'middle', 14)
s += note(414, 56, ['!A doughnut (torus)', '', 'circle of radius 1, centered', '3 from the axis', '', '#aR = 3 + √(1 − y²)', '#sr = 3 − √(1 − y²)', '', 'R² − r² = 12√(1 − y²)', '!V = 12π · π/2 = 6π²'])
c2 = fig(s, 660, 246, 'A circle of radius 1 centered 3 units from the vertical axis of revolution, with outer and inner radii',
         '<b>Figure 2.</b> The squares look bad, but almost everything cancels.')
T['c2:volumes-of-revolution-by-disks-and-washers'] = f'''
<h2 id="deep-wa-axes">The axis decides everything</h2>
{c1}
<p>Work the second one. The axis y = 2 is above the region. The far edge is the x-axis, so R = 2. The near edge is the curve, so r = 2 − √x.</p>
<p>V = π{I('0', '4')}[4 − (2 − √x)²] dx = π{I('0', '4')}(4√x − x) dx = π(64/3 − 8) = <b>40π/3</b></p>
<h2 id="deep-wa-torus">A harder washer that turns out easy</h2>
{c2}
<p>The integral {I('−1', '1')}√(1 − y²) dy is the area of a half-disk, π/2. Always look for a shape you know before you look for an antiderivative.</p>
<h2 id="deep-wa-ex">Worked examples</h2>
<p><b>A. A barrel.</b> A barrel 4 m long has radius 2 − x²/8 at distance x from its middle.</p>
<p>V = π{I('−2', '2')}(2 − x²/8)² dx = 2π{I('0', '2')}(4 − x²/2 + x⁴/64) dx = 2π(8 − 4/3 + 1/10) = 203π/15 ≈ <b>42.5 m³</b></p>
<p>Check: cylinders of radius 1.5 and 2 would hold 28.3 and 50.3. The answer is between them.</p>
<p><b>B. Any cone.</b> A cone of height h and base radius r comes from turning y = (r/h)x about the x-axis. V = π(r²/h²){I('0', 'h')}x² dx = <b>πr²h/3</b>. This is where the “one third” comes from.</p>
<p><b>C. A wedge from a log.</b> A log of radius 4 is cut by a flat cut and by a second cut at 45° that meets it along a diameter. Slices perpendicular to that diameter are right triangles with both legs √(16 − x²).</p>
<p>V = {I('−4', '4')}½(16 − x²) dx = ½ · 256/3 = <b>128/3 ≈ 42.7</b>. Nothing was turned, so there is no π.</p>
<p><b>D. A horn that never ends.</b> Turn y = 1/x about the x-axis from 1 to b. V = π{I('1', 'b')}x<sup>−2</sup> dx = π(1 − 1/b). However large b is, the volume stays <b>under π</b>. You will meet this horn again with improper integrals, and its surface has a surprise.</p>
<h2 id="deep-wa-rule">Setting it up without guessing</h2>
<ol><li>Draw the axis as a dashed line.</li><li>Draw one slice perpendicular to it.</li><li>Measure from the axis to the far end of the slice. That is R.</li><li>Measure from the axis to the near end. That is r. If the slice touches the axis, r = 0.</li><li>Square each one, then subtract.</li></ol>
'''

# ============ 4. shells ============
s = ''
cx, cy = 130, 130
for k, r in enumerate((20, 38, 56, 74, 92)):
    s += ell(cx, cy, r, r, 'none', PINK if k in (2, 3) else GRY, 2.2 if k in (2, 3) else 1.2)
ring = lambda r: 'M%d,%d a%d,%d 0 1 0 %d,0 a%d,%d 0 1 0 %d,0 Z' % (cx - r, cy, r, r, 2 * r, r, r, -2 * r)
s += '<path d="%s %s" style="fill:%s;fill-rule:evenodd;stroke:none"/>' % (ring(74), ring(56), FP) + dot(cx, cy, 'dt', 3) + seg(cx, cy, cx + 65, cy, AMB, 2.2) + col(cx + 30, cy - 6, 'r', AMB, 'middle', 14) + tx(cx, 28, 'seen from above', 'ti') + tx(cx, 246, 'rings, like a tree trunk', 'tx')
s += arr(238, 130, 282, 130, GRY, 2.4)
s += rect(306, 116, 306, 24, FP, PINK, 2) + col(459, 106, 'length 2πr', PINK, 'middle', 14) + col(622, 133, 'dr', AMB, 'start', 14)
s += tx(459, 166, 'area of one ring = 2πr dr', 'tx') + tx(459, 200, 'times the height there, h(r):', 'tx') + tx(459, 222, 'volume of one shell = 2πr h(r) dr', 'ti')
d1 = fig(s, 660, 262, 'Concentric rings seen from above, with one ring straightened into a thin strip of length 2 pi r',
         '<b>Figure 1.</b> Shells are tree rings with height. The outer rings are longer, so they count more.')
s = ''
for i, ttl in enumerate(('washers: two branches', 'shells: one formula')):
    q = plot(40 + 320 * i, 42, 270, 150, (0, 3.5), (0, 1.25), [(0, '0'), (pi / 2, 'π/2'), (pi, 'π')], [(0, '0'), (1, '1')])
    s += q.s + area(q, math.sin, 0, pi, FT) + gr(q, math.sin, 0, pi, TEAL)
    if i == 0:
        u = math.asin(.55)
        s += rect(q.X(u), q.Y(.55) - 5, q.X(pi - u) - q.X(u), 10, FP, PINK) + col(q.X(u) - 4, q.Y(.68), 'arcsin y', SKY, 'end', 12) + col(q.X(2.47), q.Y(.72), 'π − arcsin y', AMB, 'start', 12)
    else:
        s += rect(q.X(2.1) - 5, q.Y(math.sin(2.1)), 10, q.Y(0) - q.Y(math.sin(2.1)), FP, PINK) + sg(q, 0, .2, 2.05, .2, AMB, 2.2) + col(q.X(1.1), q.Y(.27), 'radius x', AMB) + col(q.X(2.24), q.Y(.45), 'sin x', PINK, 'start', 12)
    s += tx(175 + 320 * i, 28, ttl, 'ti')
s += tx(175, 222, 'V = π∫ [(π − arcsin y)² − (arcsin y)²] dy', 'tx') + tx(495, 222, 'V = 2π∫ x sin x dx', 'tx')
d2 = fig(s, 660, 240, 'The region under one arch of sine sliced horizontally for washers and vertically for shells',
         '<b>Figure 2.</b> One arch of sin x about the y-axis. Both give 2π². Only one is pleasant.')
T['c2:volumes-of-revolution-by-shells'] = f'''
<h2 id="deep-sl-rings">Rings with height</h2>
{d1}
<p>This picture works for more than volume. Anything spread around a center can be added up ring by ring. See example E.</p>
<h2 id="deep-sl-branch">Why shells win here</h2>
{d2}
<h2 id="deep-sl-ex">Worked examples</h2>
<p><b>A. A logarithm appears.</b> The region under y = 1/(1 + x²) on [0, 1], about the y-axis:</p>
<p>V = 2π{I('0', '1')}x/(1 + x²) dx = π[ln(1 + x²)]<sub>0</sub><sup>1</sup> = <b>π ln 2 ≈ 2.18</b></p>
<p><b>B. A ring cake.</b> The region under y = sin(x²) from 0 to √π, about the y-axis. With u = x², V = π{I('0', 'π')}sin u du = <b>2π ≈ 6.28</b>. The area of this region has no simple formula, but the cake does.</p>
<p><b>C. An axis to the left.</b> The region under y = 3x − x² on [0, 3], about x = −2. The radius is x + 2.</p>
<p>V = 2π{I('0', '3')}(x + 2)(3x − x²) dx = 2π{I('0', '3')}(6x + x² − x³) dx = 2π(27 + 9 − 20.25) = <b>31.5π ≈ 99.0</b></p>
<p><b>D. A horizontal axis.</b> The region between x = 4y − y² and the y-axis, about the x-axis. Strips are horizontal, with radius y and length 4y − y².</p>
<p>V = 2π{I('0', '4')}y(4y − y²) dy = 2π(256/3 − 64) = <b>128π/3 ≈ 134</b></p>
<p><b>E. People in a city.</b> The density r km from the center is 12/(1 + r²) thousand people per km². A ring of radius r has area 2πr dr. Within 5 km there are {I('0', '5')}2πr · 12/(1 + r²) dr = 12π ln 26 ≈ <b>123 thousand people</b>.</p>
<h2 id="deep-sl-check">A good check: turn the strip</h2>
<p>Hold a pencil where your strip is and spin it around the axis. If it traces a <b>tube</b>, use 2π(radius)(height). If it traces a <b>flat ring</b>, you have a washer, so use π(R² − r²). Mixing the two is the most common error in this unit.</p>
'''

# ============ 5. choosing ============
def box(x, y, w, h, lines, c, f):
    o = '<rect x="%d" y="%d" width="%d" height="%d" rx="8" style="fill:%s;stroke:%s;stroke-width:1.8"/>' % (x, y, w, h, f, c)
    for k, l in enumerate(lines): o += tx(x + w / 2, y + h / 2 + 4.5 + (k - (len(lines) - 1) / 2) * 17, l, 'ti' if k == 0 else 'tx')
    return o


s = box(200, 16, 260, 50, ['Which variable is easy?', 'One formula for each edge'], SKY, FS)
s += seg(260, 66, 160, 100, GRY, 1.8) + seg(400, 66, 500, 100, GRY, 1.8)
s += box(60, 100, 200, 44, ['x is easy', 'vertical strips, dx'], TEAL, FT) + box(400, 100, 200, 44, ['y is easy', 'horizontal strips, dy'], AMB, FA)
for (x0, c, a, b) in ((60, TEAL, ('washers', 'axis is horizontal'), ('shells', 'axis is vertical')), (400, AMB, ('washers', 'axis is vertical'), ('shells', 'axis is horizontal'))):
    s += seg(x0 + 70, 144, x0 + 26, 176, GRY, 1.8) + seg(x0 + 130, 144, x0 + 174, 176, GRY, 1.8)
    s += box(x0 - 46, 176, 140, 48, a, c, 'none') + box(x0 + 106, 176, 140, 48, b, c, 'none')
e1 = fig(s, 660, 240, 'A decision chart: first choose the easy variable, then the axis direction gives washers or shells',
         '<b>Figure 1.</b> Choose the strip first. The axis then names the method for you.')
s = ''
g = lambda x: 1 / x
for i, ttl in enumerate(('washers: split at y = 1/3', 'shells: no split')):
    q = plot(40 + 320 * i, 42, 270, 170, (0, 3.6), (0, 1.25), ints(0, 3), [(0, '0'), (1 / 3, '1/3'), (1, '1')])
    s += q.s + area(q, g, 1, 3, FT) + gr(q, g, .82, 3.6, TEAL) + sg(q, 1, 0, 1, 1, TEAL, 2.2) + sg(q, 3, 0, 3, 1 / 3, TEAL, 2.2) + sg(q, 0, 0, 0, 1.25, PINK, 2.4, '6 4')
    if i == 0: s += sg(q, 0, 1 / 3, 3, 1 / 3, GRY, 1.4, '4 3') + rect(q.X(1), q.Y(.17) - 5, q.X(3) - q.X(1), 10, FP, PINK) + rect(q.X(1), q.Y(.62) - 5, q.X(1 / .62) - q.X(1), 10, FA, AMB)
    else: s += rect(q.X(1.8) - 5, q.Y(1 / 1.8), 10, q.Y(0) - q.Y(1 / 1.8), FP, PINK) + sg(q, 0, .2, 1.76, .2, AMB, 2.2) + col(q.X(.5), q.Y(.27), 'radius x', AMB)
    s += tx(175 + 320 * i, 28, ttl, 'ti')
s += tx(175, 240, '8π/3 + 4π/3 = 4π', 'tx') + tx(495, 240, '2π∫ x(1/x) dx = 2π(2) = 4π', 'tx')
e2 = fig(s, 660, 256, 'The region under 1 over x from 1 to 3 turned about the y-axis, sliced for washers and for shells',
         '<b>Figure 2.</b> The right end of a horizontal strip jumps from x = 3 to the curve. A vertical strip has no such problem.')
T['c2:choosing-between-washers-and-shells'] = f'''
<h2 id="deep-cw-chart">A chart instead of a rule</h2>
{e1}
<h2 id="deep-cw-jump">Spot the jump</h2>
{e2}
<p>The washer version in full: for y from 0 to 1/3, R = 3 and r = 1, which gives π(8)(1/3) = 8π/3. For y from 1/3 to 1, R = 1/y and r = 1, which gives π{I('1/3', '1')}(1/y² − 1) dy = π(2 − 2/3) = 4π/3.</p>
<h2 id="deep-cw-ex">Worked examples</h2>
<p><b>A. The function decides.</b> The region under y = x³ + x on [0, 1], about the y-axis. Washers need x in terms of y, which means solving a cubic. Shells give 2π{I('0', '1')}(x⁴ + x²) dx = <b>16π/15 ≈ 3.35</b>.</p>
<p><b>B. Sideways curve, horizontal axis.</b> The region between x = y − y³ and the y-axis for 0 ≤ y ≤ 1, about the x-axis. The easy variable is y, and the strip is parallel to the axis, so use shells: 2π{I('0', '1')}y(y − y³) dy = <b>4π/15 ≈ 0.838</b>.</p>
<p><b>C. Both are fine.</b> The region under y = 4 − x² in the first quadrant, about the y-axis. Shells: 2π{I('0', '2')}(4x − x³) dx = 2π(4) = 8π. Disks: x² = 4 − y, so π{I('0', '4')}(4 − y) dy = <b>8π</b>. Two methods, one answer.</p>
<h2 id="deep-cw-drill">Choose only, do not solve</h2>
{table([['Region and axis', 'Choice', 'Why'], ['under y = e<sup>x</sup> on [0, 1], x-axis', 'disks, dx', 'the strip touches the axis'], ['under y = e<sup>x</sup> on [0, 1], y-axis', 'shells, dx', 'washers would need two pieces'], ['between x = y² and x = 4, about x = 4', 'disks, dy', 'x is already given by y'], ['between x = y² and x = 4 (top half), about the x-axis', 'either', 'shells in y, or disks with y = √x'], ['under y = cos(x²) near 0, y-axis', 'shells, dx', 'the radius x makes the substitution work']])}
<h2 id="deep-cw-pappus">A shortcut to check your answer</h2>
<p><b>Pappus's theorem</b> says: volume = (area of the region) × (distance traveled by its center). For the doughnut in the washer topic, the area is π and the center travels 2π · 3. The product is 6π², which matches. It works for any shape whose center you know, such as a circle, rectangle or triangle. The center of mass topic in the next unit shows why.</p>
'''

# ============ unit page ============
T['c2:01-area-and-volume-by-integration'] = f'''
<h2 id="deep-unit">How to study this unit</h2>
<ol><li>If Calculus I was a while ago, read {lk('volumes-by-slicing-and-disks', 'slicing and disks', 'c1')} and {lk('volumes-by-cylindrical-shells', 'shells', 'c1')} there first. This unit starts where they stop.</li><li>Sketch every region, even when the problem seems easy. Draw one strip on it.</li><li>Set up ten problems without solving them. Then compare your setups with the worked examples.</li><li>Turn one region about several axes, as in the washer topic. That is the fastest way to get comfortable with radii.</li></ol>
<h2 id="deep-unit-where">Where people lose points</h2>
{table([['Mistake', 'How to catch it'], ['missed a crossing in the middle', 'test a point in each interval'], ['x-limits in a dy integral', 'read the integral aloud: “y goes from … to …”'], ['(R − r)² in place of R² − r²', 'write the two circles’ areas separately'], ['radius measured from the wrong line', 'draw the radius starting on the axis'], ['lost the 2π or the π', 'write it first, before the integral sign']])}
<h2 id="deep-unit-check">Check yourself</h2>
<p><b>1.</b> Area between y = x² and y = x³. &nbsp; <b>2.</b> Area between x = 1 − y² and the y-axis. &nbsp; <b>3.</b> The region under y = x³ on [0, 1], about the x-axis. &nbsp; <b>4.</b> The same region about the y-axis. &nbsp; <b>5.</b> The same region about x = 1. &nbsp; <b>6.</b> A circle of radius 2 is turned about a line 5 from its center. Use Pappus to find the volume.</p>
<p><b>Answers:</b> 1/12; 4/3; π/7; 2π/5; π/10; 40π².</p>
'''
write('c2u1.json', T)
