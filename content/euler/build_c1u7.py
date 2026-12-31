# builds c1u7.json: long-form "in depth" sections for Euler, Calculus I unit 7 (Extreme Values and the Mean Value Theorem). Run from this folder.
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


def tang(p, x, y, m, c=PINK, r=36, w=2.4):
    kx, ky = p.X(1) - p.X(0), p.Y(0) - p.Y(1)
    a = math.atan2(m * ky, kx)
    return seg(p.X(x) - r * math.cos(a), p.Y(y) + r * math.sin(a), p.X(x) + r * math.cos(a), p.Y(y) - r * math.sin(a), c, w)


# ============ 1. absolute extrema ============
f = lambda x: 2 * x ** 3 - 9 * x * x + 12 * x
p = plot(60, 26, 340, 260, (-.25, 3.35), (-1, 10), ints(0, 3), ints(0, 10, 2))
s = p.s + gr(p, f, 0, 3, TEAL)
s += tang(p, 1, 5, 0) + tang(p, 2, 4, 0) + dot(p.X(1), p.Y(5), 'dt2') + dot(p.X(2), p.Y(4), 'dt2') + dot(p.X(0), p.Y(0)) + dot(p.X(3), p.Y(9))
s += tx(p.X(1), p.Y(5) - 12, 'local max 5', 'tx') + tx(p.X(2), p.Y(4) + 20, 'local min 4', 'tx') + tx(p.X(3) - 10, p.Y(9) + 4, 'absolute max 9', 'tx', 'end') + tx(p.X(0) + 12, p.Y(0) - 8, 'absolute min 0', 'tx', 'start')
s += tx(430, 62, 'f(x) = 2x³ − 9x² + 12x', 'ti', 'start') + tx(430, 82, 'on [0, 3]', 'tx', 'start') + col(430, 122, 'critical points: 1 and 2', AMB, 'start') + col(430, 144, 'endpoints: 0 and 3', TEAL, 'start') + tx(430, 180, 'Four values to compare:', 'tx', 'start') + tx(430, 202, '0, 5, 4, 9', 'ti', 'start') + tx(430, 238, 'Here both absolute', 'tx', 'start') + tx(430, 256, 'extremes are at endpoints.', 'tx', 'start')
a1 = fig(s, 660, 312, 'A cubic on the interval from 0 to 3 with a local maximum at 1, a local minimum at 2, and its absolute extremes at the two endpoints',
         '<b>Figure 1.</b> Local and absolute are different questions. The two level spots here are neither the highest nor the lowest point.')
s = ''
for i, ttl in enumerate(('a jump', 'an open end', 'no upper bound')):
    q = plot(36 + 212 * i, 42, 176, 160, (0, 3), (0, 3.2), ints(0, 3), ints(1, 3))
    s += q.s + tx(124 + 212 * i, 28, ttl, 'ti')
    if i == 0:
        s += sg(q, 0, .5, 2, 2.5, TEAL, 2.6) + sg(q, 2, 1, 3, 1.5, TEAL, 2.6) + hole(q.X(2), q.Y(2.5)) + dot(q.X(2), q.Y(1)) + dot(q.X(0), q.Y(.5)) + dot(q.X(3), q.Y(1.5))
    if i == 1:
        s += gr(q, lambda x: .6 + .2 * x * x, 0, 3, TEAL) + dot(q.X(0), q.Y(.6)) + hole(q.X(3), q.Y(2.4))
    if i == 2:
        s += gr(q, lambda x: 1 / x, .3125, 3, TEAL) + dot(q.X(3), q.Y(1 / 3))
s += tx(124, 236, 'closing in on 2.5', 'tx') + tx(124, 254, 'but never there', 'tx') + tx(336, 236, 'closing in on 2.4', 'tx') + tx(336, 254, 'but 3 is left out', 'tx') + tx(548, 236, '1/x on (0, 3]', 'tx') + tx(548, 254, 'climbs forever', 'tx')
a2 = fig(s, 660, 270, 'Three graphs with no maximum: one with a jump, one on a half-open interval, and one that is unbounded',
         '<b>Figure 2.</b> Three functions with a minimum but no maximum. Each breaks one condition of the Extreme Value Theorem.')
T['c1:absolute-extrema-and-the-extreme-value-theorem'] = f'''
<h2 id="deep-ae-pic">Two kinds of "highest"</h2>
{a1}
<p>"Local" compares a point only with its neighbors. "Absolute" compares it with everything on the interval. Endpoints join the second contest even though the graph is not level there.</p>
<h2 id="deep-ae-fail">Why the theorem needs both conditions</h2>
{a2}
<p>The theorem gives a guarantee. When a condition fails, the guarantee is gone, but a maximum may still exist by luck. For example, sin x on the open interval (0, π) still reaches its maximum at π/2.</p>
<h2 id="deep-ae-interval">Same function, different interval</h2>
<p>The answer belongs to the function <i>and</i> the interval. For f(x) = x³ − 3x, with critical points ±1:</p>
{table([['Interval', 'Values to compare', 'Max', 'Min'], ['[0, 1.5]', 'f(0) = 0, f(1) = −2, f(1.5) = −1.125', '0', '−2'], ['[−½, ½]', 'f(−½) = 1.375, f(½) = −1.375', '1.375', '−1.375']])}
<p>In the first row, −1 is outside the interval, so leave it out. In the second row no critical point is inside, so only the endpoints count.</p>
<h2 id="deep-ae-ex">Worked examples</h2>
<p><b>A. A trig function.</b> f(x) = x − 2 sin x on [0, 2π].</p>
<p>1. f′ = 1 − 2 cos x = 0 when cos x = ½, so x = π/3 and 5π/3<br>2. f(0) = 0, f(π/3) = π/3 − √3 ≈ −0.685, f(5π/3) = 5π/3 + √3 ≈ 6.968, f(2π) ≈ 6.283<br>3. Maximum <b>5π/3 + √3</b>, minimum <b>π/3 − √3</b></p>
<p><b>B. A logarithm.</b> f(x) = (ln x)/x on [1, e²]. f′ = (1 − ln x)/x² = 0 at x = e. The values are 0, 1/e ≈ 0.368 and 2/e² ≈ 0.271. Maximum <b>1/e</b>, minimum <b>0</b>.</p>
<p><b>C. A corner.</b> f(x) = |x² − 4| on [−1, 3]. The derivative is 0 at x = 0 and does not exist at x = 2. (x = −2 is outside.) The values are f(−1) = 3, f(0) = 4, f(2) = 0 and f(3) = 5. Maximum <b>5</b>, minimum <b>0</b>, at the corner.</p>
<p><b>D. A drug level.</b> C = t/(t² + 4) for 0 ≤ t ≤ 6 hours. C′ = (4 − t²)/(t² + 4)² = 0 at t = 2. C(0) = 0, C(2) = 0.25 and C(6) = 0.15. The peak is <b>0.25, two hours after the dose</b>.</p>
<p><b>E. No closed interval.</b> f(x) = x² + 16/x on (0, ∞). f′ = 2x − 16/x² = 0 when x³ = 8, so x = 2. For x &lt; 2, f′ &lt; 0, and for x &gt; 2, f′ &gt; 0. The graph falls all the way to 2 and rises after it, so <b>f(2) = 12</b> is the absolute minimum. There is no maximum.</p>
'''

# ============ 2. critical points ============
s = ''
names = (('level, a max', '1 − x²'), ('corner, a min', '|x|'), ('cusp, a min', '∛(x²)'), ('level, neither', 'x³'), ('vertical, neither', '∛x'))
fs = (lambda x: 1 - x * x, abs, lambda x: abs(x) ** (2 / 3), lambda x: x ** 3, lambda x: math.copysign(abs(x) ** (1 / 3), x))
for i, ((ttl, lab), h) in enumerate(zip(names, fs)):
    lo, hi = ((-.4, 1.6) if i < 3 else (-1.2, 1.2))
    q = plot(16 + 130 * i, 44, 108, 130, (-1.2, 1.2), (lo, hi), [], [])
    pts = [(math.copysign(abs(u) ** 3, u) * 1.05, h(math.copysign(abs(u) ** 3, u) * 1.05)) for u in [j / 60 for j in range(-60, 61)]]
    s += q.s + para(q, pts, TEAL)
    if i in (0, 3): s += tang(q, 0, h(0), 0, PINK, 28)
    if i in (2, 4): s += seg(q.X(0), q.Y(h(0)) - 26, q.X(0), q.Y(h(0)) + (26 if i == 4 else 0), PINK, 2.4)
    s += dot(q.X(0), q.Y(h(0)), 'dt2') + tx(70 + 130 * i, 30, ttl, 'ti')
s += ''.join(tx(70 + 130 * i, 196, 'y = ' + n, 'tx') for i, (_, n) in enumerate(names))
b1 = fig(s, 660, 212, 'Five small graphs, each with a critical point at 0: a smooth maximum, a corner, a cusp, a flat inflection and a vertical tangent',
         '<b>Figure 1.</b> Five critical points at x = 0. In the first and fourth f′(0) = 0. In the other three f′(0) does not exist.')
g = lambda x: 3 - .5 * (x - 2) ** 2
p = plot(50, 22, 300, 220, (0, 4), (0, 4), [(2, 'c')], [])
s = p.s + gr(p, g, 0, 4, TEAL)
for x, c in ((.6, AMB), (3.4, SKY)):
    m = (3 - g(x)) / (2 - x)
    s += sg(p, x - (.25 if x < 2 else -.25), g(x) - (.25 if x < 2 else -.25) * m, 2.25 if x < 2 else 1.75, 3 + (.25 if x < 2 else -.25) * m, c, 2.2) + dot(p.X(x), p.Y(g(x)), 'dt')
s += dot(p.X(2), p.Y(3), 'dt2') + tx(p.X(2), p.Y(3) - 16, 'local max', 'tx')
s += col(390, 68, 'from the left: slopes ≥ 0', AMB, 'start', 14) + col(390, 94, 'from the right: slopes ≤ 0', SKY, 'start', 14) + tx(390, 134, 'If f′(c) exists, both must', 'tx', 'start') + tx(390, 152, 'approach the same number.', 'tx', 'start') + tx(390, 184, 'Only 0 is both ≥ 0 and ≤ 0.', 'ti', 'start')
b2 = fig(s, 660, 266, 'A hill with one secant line rising to the top from the left and one falling from the top to the right',
         '<b>Figure 2.</b> Why Fermat\'s theorem is true. Secant lines to a peak rise on one side and fall on the other.')
T['c1:critical-points-and-fermats-theorem'] = f'''
<h2 id="deep-cp-pic">What a critical point can look like</h2>
{b1}
<p>Keep these five pictures in mind. A critical point says "look here". It does not say what you will find.</p>
<h2 id="deep-cp-why">Why the derivative must be zero</h2>
{b2}
<p>The argument needs room on both sides of c. That is why the theorem says nothing about endpoints.</p>
<h2 id="deep-cp-factor">Factor out the lowest power</h2>
<p>With fractional powers, pull out the smallest exponent and everything becomes one fraction.</p>
<p><b>Example.</b> f(x) = x<sup>4/5</sup>(x − 4)².</p>
<p>1. f′ = (4/5)x<sup>−1/5</sup>(x − 4)² + 2x<sup>4/5</sup>(x − 4)<br>2. Factor out x<sup>−1/5</sup>(x − 4): f′ = x<sup>−1/5</sup>(x − 4)[(4/5)(x − 4) + 2x]<br>3. Simplify: f′ = (x − 4)(14x − 16)/(5x<sup>1/5</sup>)<br>4. Top is zero at x = 4 and x = 8/7. Bottom is zero at x = 0, which is in the domain. Critical points: <b>0, 8/7, 4</b></p>
<h2 id="deep-cp-ex">Worked examples</h2>
<p><b>A. Trig.</b> f(θ) = 2 cos θ + sin²θ. f′ = −2 sin θ + 2 sin θ cos θ = 2 sin θ(cos θ − 1). Either factor is zero only at multiples of π, so the critical points are <b>θ = nπ</b>. Do not divide by sin θ, or you would lose most of them.</p>
<p><b>B. Exponential.</b> f(x) = x²e<sup>−3x</sup>. f′ = x(2 − 3x)e<sup>−3x</sup>. The exponential is never zero, so the critical points are <b>0 and 2/3</b>.</p>
<p><b>C. Watch the domain.</b> f(x) = √(1 − x²) on [−1, 1]. f′ = −x/√(1 − x²). It is 0 at x = 0. It fails to exist at ±1, but these are endpoints, so the only critical point is <b>0</b>.</p>
<p><b>D. Absolute value.</b> f(x) = |x² − 2x|. Inside the bars the zeros are 0 and 2, and the graph has a corner at each. Between them the inside is level at x = 1. Critical points: <b>0, 1, 2</b>.</p>
<p><b>E. How many can a cubic have?</b> f(x) = x³ + ax² + bx. f′ = 3x² + 2ax + b has discriminant 4(a² − 3b). So there are two critical points if a² &gt; 3b, one if a² = 3b, and none if a² &lt; 3b.</p>
<p><b>F. Finding the constants.</b> f(x) = x³ + ax² + b has a local extremum at the point (2, 3). Fermat gives f′(2) = 12 + 4a = 0, so <b>a = −3</b>. The point gives 8 − 12 + b = 3, so <b>b = 7</b>. Check: f′ = 3x(x − 2) changes from − to + at 2, so it is a local minimum.</p>
'''

# ============ 3. Mean Value Theorem ============
F = lambda x: x ** 3 - 4 * x * x + 4 * x
c1_, c2_ = (8 - math.sqrt(28)) / 6, (8 + math.sqrt(28)) / 6
p = plot(44, 42, 270, 230, (-.2, 3.2), (-.8, 3.6), [(0, 'a'), (c1_, 'c₁'), (c2_, 'c₂'), (3, 'b')], [])
s = p.s + sg(p, 0, 0, 3, 3, AMB, 2.2, '6 4') + gr(p, F, 0, 3, TEAL)
for c in (c1_, c2_): s += tang(p, c, F(c), 1, r=40) + dot(p.X(c), p.Y(F(c)), 'dt2')
s += dot(p.X(0), p.Y(0)) + dot(p.X(3), p.Y(3)) + tx(179, 26, 'the curve and its secant line', 'ti')
q = plot(372, 42, 270, 230, (-.2, 3.2), (-2.6, 1.8), [(0, 'a'), (c1_, 'c₁'), (c2_, 'c₂'), (3, 'b')], [])
s += q.s + gr(q, lambda x: F(x) - x, 0, 3, SKY)
for c in (c1_, c2_): s += tang(q, c, F(c) - c, 0, r=40) + dot(q.X(c), q.Y(F(c) - c), 'dt2')
s += dot(q.X(0), q.Y(0)) + dot(q.X(3), q.Y(0)) + tx(507, 26, 'the gap between them', 'ti')
c1 = fig(s, 660, 300, 'Left, a curve with its secant line and two parallel tangent lines; right, the vertical gap between curve and secant, with level tangents at the same two points',
         '<b>Figure 1.</b> The gap is 0 at both ends, so Rolle\'s theorem applies to it. Where the gap is level, the curve is parallel to the secant line.')
p = plot(50, 22, 300, 250, (0, 5), (-8, 14), ints(0, 5), ints(-5, 10, 5))
s = p.s + poly([(p.X(0), p.Y(3)), (p.X(5), p.Y(13)), (p.X(5), p.Y(-7))], FT) + sg(p, 0, 3, 5, 13, TEAL, 2.4) + sg(p, 0, 3, 5, -7, TEAL, 2.4)
s += gr(p, lambda x: 3 + 1.5 * math.sin(x) + .4 * x, 0, 5, AMB) + dot(p.X(0), p.Y(3), 'dt2')
s += tx(p.X(2.2), p.Y(10.3), 'slope 2', 'tx') + tx(p.X(2.2), p.Y(-4.6), 'slope −2', 'tx') + tx(390, 66, 'f(0) = 3 and |f′| ≤ 2', 'ti', 'start') + tx(390, 96, 'The graph can never leave', 'tx', 'start') + tx(390, 114, 'the shaded wedge.', 'tx', 'start') + tx(390, 150, 'At x = 5 the wedge runs', 'tx', 'start') + tx(390, 168, 'from −7 to 13.', 'tx', 'start') + col(390, 204, 'one possible f', AMB, 'start')
c2 = fig(s, 660, 298, 'A wedge opening to the right from the point 0, 3 with edges of slope 2 and minus 2, and one curve inside it',
         '<b>Figure 2.</b> A limit on the slope is a limit on where the graph can go.')
T['c1:rolles-theorem-and-the-mean-value-theorem'] = f'''
<h2 id="deep-mv-pic">The proof in one picture</h2>
{c1}
<p>Here f(x) = x³ − 4x² + 4x on [0, 3]. The average rate is (3 − 0)/3 = 1. Setting f′(x) = 3x² − 8x + 4 = 1 gives x = (8 ± √28)/6, about 0.45 and 2.22. Both are inside, so both count. The theorem promises at least one c, not exactly one.</p>
<h2 id="deep-mv-road">On the road</h2>
<p>Two cameras stand 12 km apart. You pass the second one 6 minutes after the first. Your average speed was 12 km / 0.1 h = 120 km/h. Position is a smooth function of time, so at some instant your speed was <b>exactly 120 km/h</b>, even if both cameras saw you doing 100.</p>
<h2 id="deep-mv-wedge">Slope limits the graph</h2>
{c2}
<h2 id="deep-mv-ex">Worked examples</h2>
<p><b>A. Finding c.</b> f(x) = ln x on [1, e]. The average rate is (1 − 0)/(e − 1). Set 1/c equal to it: <b>c = e − 1 ≈ 1.718</b>, which is inside (1, e).</p>
<p><b>B. An inequality.</b> Show √(1 + x) &lt; 1 + x/2 for x &gt; 0. Take f(t) = √(1 + t) on [0, x]. The theorem gives √(1 + x) − 1 = x/(2√(1 + c)) for some c &gt; 0. Since √(1 + c) &gt; 1, the right side is less than x/2. Done.</p>
<p><b>C. Sine changes slowly.</b> For any a and b, sin b − sin a = cos c·(b − a). Since |cos c| ≤ 1, <b>|sin b − sin a| ≤ |b − a|</b>.</p>
<p><b>D. Exactly one root.</b> f(x) = 2x − 1 − sin x. f(0) = −1 and f(π) = 2π − 1 &gt; 0, so there is a root between. f′ = 2 − cos x ≥ 1, so f′ is never 0. Two roots would force f′ = 0 between them, by Rolle. So there is <b>exactly one</b>.</p>
<p><b>E. At most two roots.</b> f(x) = x⁴ + 4x + k. f′ = 4x³ + 4 is zero only at x = −1. Three roots would need two zeros of f′. So for every k there are <b>at most two</b> real roots.</p>
<p><b>F. An identity.</b> For x &gt; 0 let f(x) = arctan x + arctan(1/x). Then f′ = 1/(1 + x²) − 1/(x² + 1) = 0, so f is constant. At x = 1 it is π/4 + π/4. So <b>arctan x + arctan(1/x) = π/2</b> for all x &gt; 0.</p>
<p><b>G. A tied race.</b> Two runners start together and finish together. Let h be the first position minus the second. h is 0 at the start and at the end, so h′ = 0 at some moment. At that moment they had <b>the same speed</b>.</p>
<h2 id="deep-mv-which">Three theorems people mix up</h2>
{table([['Theorem', 'Needs', 'Promises a c where'], ['Intermediate Value', 'f continuous on [a, b]', 'f(c) equals a chosen height between f(a) and f(b)'], ['Extreme Value', 'f continuous on [a, b]', 'f(c) is the largest value, and another where it is the smallest'], ['Mean Value', 'also differentiable on (a, b)', 'f′(c) equals the average rate']])}
'''

# ============ 4. monotonicity ============
g = lambda x: x ** 3 - 3 * x * x - 9 * x + 5
dg = lambda x: 3 * x * x - 6 * x - 9
p = plot(76, 24, 330, 170, (-3, 5.2), (-26, 15), [(i, '') for i in range(-3, 6)], ints(-20, 10, 10))
q = plot(76, 216, 330, 130, (-3, 5.2), (-15, 27), ints(-3, 5), ints(-10, 20, 10))
s = ''
for P in (p, q):
    for a, b, c in ((-3, -1, FT), (-1, 3, FP), (3, 5.2, FT)):
        s += '<rect x="%.1f" y="%d" width="%.1f" height="%d" style="fill:%s"/>' % (P.X(a), P.oy, P.X(b) - P.X(a), P.h, c)
s += p.s + q.s + gr(p, g, -3, 5.1, TEAL) + gr(q, dg, -2.6, 4.6, AMB)
for x in (-1, 3): s += seg(p.X(x), p.Y(g(x)), q.X(x), q.Y(0), GRY, 1.4, '4 3') + dot(p.X(x), p.Y(g(x)), 'dt2') + dot(q.X(x), q.Y(0), 'dt2')
s += col(34, 112, 'f', TEAL, 'middle', 17) + col(34, 286, 'f′', AMB, 'middle', 17)
s += tx(436, 60, 'f = x³ − 3x² − 9x + 5', 'ti', 'start') + tx(436, 92, 'max 10 at x = −1', 'tx', 'start') + tx(436, 112, 'min −22 at x = 3', 'tx', 'start') + tx(436, 236, 'f′ = 3(x + 1)(x − 3)', 'ti', 'start') + col(436, 268, 'green: f′ &gt; 0, f rises', TEAL, 'start') + col(436, 290, 'pink: f′ &lt; 0, f falls', PINK, 'start')
d1 = fig(s, 660, 372, 'Stacked graphs of a cubic and its derivative with bands showing where the derivative is positive and negative',
         '<b>Figure 1.</b> The <b>sign</b> of the lower graph controls the <b>direction</b> of the upper one. Where f′ crosses zero, f turns.')
dh = lambda x: .12 * (x + 2) * (x - 1) ** 2 * (x - 3)
p = plot(60, 24, 340, 190, (-3, 4), (-3.2, 3.2), ints(-3, 4), ints(-2, 2, 2))
s = p.s + gr(p, dh, -2.42, 3.55, AMB) + ''.join(dot(p.X(x), p.Y(0), 'dt2') for x in (-2, 1, 3))
yb = 258
for a, b, c, w in ((-3, -2, TEAL, '+'), (-2, 1, PINK, '−'), (1, 3, PINK, '−'), (3, 4, TEAL, '+')):
    s += seg(p.X(a) + 3, yb, p.X(b) - 3, yb, c, 4) + col((p.X(a) + p.X(b)) / 2, yb - 8, w, c, 'middle', 16)
s += tx(30, yb + 4, 'f′', 'ti') + tx(p.X(-2), yb + 24, 'local max', 'tx') + tx(p.X(1), yb + 24, 'neither', 'tx') + tx(p.X(3), yb + 24, 'local min', 'tx')
s += tx(430, 62, 'You are given only f′.', 'ti', 'start') + tx(430, 92, 'At −2 it crosses down.', 'tx', 'start') + tx(430, 114, 'At 1 it touches zero', 'tx', 'start') + tx(430, 132, 'without crossing.', 'tx', 'start') + tx(430, 154, 'At 3 it crosses up.', 'tx', 'start') + tx(430, 190, 'Peaks of this graph are not', 'tx', 'start') + tx(430, 208, 'peaks of f.', 'tx', 'start')
d2 = fig(s, 660, 296, 'A graph of f prime that crosses zero at minus 2 and 3 and touches zero at 1, with a sign strip below',
         '<b>Figure 2.</b> Reading f from the graph of f′. Look for crossings, not for hills.')
T['c1:monotonicity-and-the-first-derivative-test'] = f'''
<h2 id="deep-mo-pic">f and f′ side by side</h2>
{d1}
<h2 id="deep-mo-read">When you are given the graph of f′</h2>
{d2}
<h2 id="deep-mo-fast">A faster sign chart</h2>
<p>If f′ is factored, you need only one test point. Start at the far right and move left past each zero:</p>
<ul><li>A factor with an <b>odd</b> power, such as (x − 3) or (x + 2)³, flips the sign.</li><li>A factor with an <b>even</b> power, such as (x − 1)², leaves it alone.</li><li>The same rule works for factors in the bottom of the fraction.</li></ul>
<h2 id="deep-mo-ex">Worked examples</h2>
<p><b>A. A fractional power.</b> f(x) = x<sup>1/3</sup>(x − 4) = x<sup>4/3</sup> − 4x<sup>1/3</sup>.</p>
<p>1. f′ = (4/3)x<sup>1/3</sup> − (4/3)x<sup>−2/3</sup> = 4(x − 1)/(3x<sup>2/3</sup>)<br>2. Critical points: 1 and 0. The bottom x<sup>2/3</sup> is a square, so it is never negative.<br>3. f′ is − on (−∞, 0), − on (0, 1) and + on (1, ∞)<br>4. At 0, neither (a vertical tangent). At 1, a <b>local minimum, f(1) = −3</b>.</p>
<p><b>B. A break in the domain.</b> f(x) = x²/(x − 1). f′ = x(x − 2)/(x − 1)². Put 0, 1 and 2 on the number line. The signs are +, −, −, +. So there is a <b>local maximum 0</b> at x = 0 and a <b>local minimum 4</b> at x = 2. The local minimum is higher than the local maximum. That is possible because the graph breaks at x = 1.</p>
<p><b>C. With an exponential.</b> f(x) = x²e<sup>−x</sup>. f′ = x(2 − x)e<sup>−x</sup>, with signs −, +, −. Local minimum <b>0</b> at x = 0, local maximum <b>4/e² ≈ 0.541</b> at x = 2.</p>
<p><b>D. Trig on an interval.</b> f(x) = x + 2 sin x on (0, 2π). f′ = 1 + 2 cos x is zero at 2π/3 and 4π/3, with signs +, −, +. Local maximum 2π/3 + √3 ≈ <b>3.83</b>, local minimum 4π/3 − √3 ≈ <b>2.46</b>.</p>
<p><b>E. Proving an inequality.</b> Show ln x ≤ x − 1 for x &gt; 0. Let g(x) = x − 1 − ln x. Then g′ = 1 − 1/x is negative before 1 and positive after it, so g is smallest at x = 1, where g = 0. So g ≥ 0 everywhere, which is the claim.</p>
<p><b>F. Which is bigger, e<sup>π</sup> or π<sup>e</sup>?</b> The function (ln x)/x has derivative (1 − ln x)/x², so it rises until x = e and falls after. So (ln π)/π &lt; (ln e)/e = 1/e. Multiply by πe: e ln π &lt; π, so <b>π<sup>e</sup> &lt; e<sup>π</sup></b>. (They are about 22.46 and 23.14.)</p>
<h2 id="deep-mo-write">Writing the answer</h2>
<p>Give a reason with each claim, because graders look for it: "f has a local maximum at x = −1 <b>because f′ changes from positive to negative there</b>." Saying "because f′(−1) = 0" is not enough.</p>
'''

# ============ unit page ============
L_ = lambda i, t: '<a class="cm-l" data-p="c1:%s">%s</a>' % (i, t)
T['c1:07-extreme-values-and-the-mean-value-theorem'] = f'''
<h2 id="deep-unit">How to study this unit</h2>
<ol><li>Get quick at finding critical points first. Every other topic here, and most of units 8 and 9, starts with that step.</li><li>Keep two methods apart. For the <i>absolute</i> extremes on a closed interval, compare values. For <i>local</i> extremes, make a sign chart.</li><li>For each theorem, learn one example that fails and say which condition broke.</li><li>Practice writing one-sentence reasons. This unit is graded on them.</li></ol>
<h2 id="deep-unit-which">Which tool?</h2>
{table([['The question asks', 'Use'], ['the absolute max and min on [a, b]', L_('absolute-extrema-and-the-extreme-value-theorem', 'Closed interval method')], ['where f could have an extremum', L_('critical-points-and-fermats-theorem', 'Critical points')], ['whether f must reach some rate, or how far f can move', L_('rolles-theorem-and-the-mean-value-theorem', 'Mean Value Theorem')], ['exactly how many roots', 'Intermediate Value Theorem for "at least one", then ' + L_('rolles-theorem-and-the-mean-value-theorem', 'Rolle’s theorem') + ' for "no more"'], ['where f rises or falls, or local extremes', L_('monotonicity-and-the-first-derivative-test', 'First derivative test')]])}
<h2 id="deep-unit-check">Check yourself</h2>
<p><b>1.</b> Absolute max and min of x² − 6x + 5 on [0, 4]. &nbsp; <b>2.</b> Critical points of x<sup>2/5</sup>(x − 7). &nbsp; <b>3.</b> Find c in the Mean Value Theorem for x² + x on [0, 4]. &nbsp; <b>4.</b> f(2) = 1 and 1 ≤ f′(x) ≤ 3 for all x. What can f(6) be? &nbsp; <b>5.</b> f′(x) = x²(x − 5). Find the local extremes. &nbsp; <b>6.</b> Does 1/x have an absolute max or min on (0, 1]?</p>
<p><b>Answers:</b> 5 and −4; 0 and 2; c = 2; between 5 and 13; only a local minimum at x = 5; no maximum, minimum 1 at x = 1.</p>
'''
write('c1u7.json', T)
