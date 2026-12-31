# builds c1u8.json: long-form "in depth" sections for Euler, Calculus I unit 8 (Curve Analysis and Indeterminate Forms). Run from this folder.
from c1_fig import *

T = {}
# ============ 1. concavity ============
s = ''
shapes = (('rising, steepening', "f′ &gt; 0, f″ &gt; 0", lambda x: .3 + 2.4 * x * x), ('rising, levelling', "f′ &gt; 0, f″ &lt; 0", lambda x: .3 + 2.4 * (2 * x - x * x)),
          ('falling, levelling', "f′ &lt; 0, f″ &gt; 0", lambda x: .3 + 2.4 * (1 - x) ** 2), ('falling, steepening', "f′ &lt; 0, f″ &lt; 0", lambda x: .3 + 2.4 * (1 - x * x)))
for i, (a, b, h) in enumerate(shapes):
    q = plot(18 + 162 * i, 44, 138, 130, (-.08, 1.08), (0, 3), [], [])
    up = i in (0, 2)
    s += q.s + ''.join(tang(q, x, h(x), (h(x + 1e-4) - h(x - 1e-4)) / 2e-4, PINK, 22, 2) for x in (.15, .5, .85)) + gr(q, h, 0, 1, TEAL if up else AMB)
    s += tx(87 + 162 * i, 30, a, 'ti') + tx(87 + 162 * i, 196, b, 'tx')
a1 = fig(s, 660, 212, 'Four curve pieces: rising and steepening, rising and levelling, falling and levelling, falling and steepening, each with short tangent lines',
         '<b>Figure 1.</b> The four shapes. Green pieces are concave up and lie above their tangent lines. Amber pieces are concave down and lie below them.')
f = lambda x: x * x * math.exp(-x)
p = plot(50, 22, 340, 220, (-.75, 6), (-.1, 1), ints(0, 6), [(0, '0'), (.5, '0.5'), (1, '1')])
r1, r2 = 2 - math.sqrt(2), 2 + math.sqrt(2)
s = band(p, -.75, r1, FT) + band(p, r1, r2, FA) + band(p, r2, 6, FT) + p.s + gr(p, f, -.69, 6, SKY)
s += tang(p, 0, 0, 0) + tang(p, 2, f(2), 0) + pt(p, 0, 0) + pt(p, 2, f(2)) + pt(p, r1, f(r1), 'dt') + pt(p, r2, f(r2), 'dt')
s += note(424, 58, ['!f = x²e⁻ˣ', '', 'f″(0) = 2, a cup:', 'local minimum', '', 'f″(2) = −2/e², a dome:', 'local maximum', '', '#tgreen bands: concave up', '#aamber band: concave down'])
a2 = fig(s, 660, 274, 'Graph of x squared times e to the minus x with bands marking concavity and level tangents at 0 and 2',
         '<b>Figure 2.</b> The second derivative test asks which kind of band the level point is in.')
T['c1:concavity-and-the-second-derivative-test'] = f'''
<h2 id="deep-cc-pic">The four shapes</h2>
{a1}
<p>Every smooth graph is made of these four pieces joined together. Cover the picture and practice: "falling, levelling" should make you say f′ &lt; 0 and f″ &gt; 0 without thinking.</p>
<h2 id="deep-cc-words">Concavity in ordinary words</h2>
{table([['What people say', 'f′', 'f″'], ['"Prices are still rising, but more slowly"', '+', '−'], ['"The losses are getting smaller"', '−', '+'], ['"Growth is accelerating"', '+', '+'], ['"The decline is speeding up"', '−', '−']])}
<h2 id="deep-cc-test">The second derivative test at work</h2>
{a2}
<p>1. f′ = x(2 − x)e<sup>−x</sup>, so the critical points are 0 and 2<br>2. f″ = (x² − 4x + 2)e<sup>−x</sup><br>3. f″(0) = 2 &gt; 0, a <b>local minimum</b>. f″(2) = −2e<sup>−2</sup> &lt; 0, a <b>local maximum</b>.</p>
<p>You need only the <i>sign</i> of f″ at the point. There is no need to simplify the number.</p>
<h2 id="deep-cc-ex">Worked examples</h2>
<p><b>A. Two pieces.</b> f(x) = x + 4/x. f′ = 1 − 4/x² is zero at ±2, and f″ = 8/x³. f″(2) = 1 &gt; 0, so there is a <b>local minimum 4</b> at 2. f″(−2) = −1 &lt; 0, so there is a <b>local maximum −4</b> at −2.</p>
<p><b>B. Trig.</b> f(x) = x − 2 sin x on (0, 2π). f′ = 1 − 2 cos x is zero at π/3 and 5π/3, and f″ = 2 sin x. f″(π/3) = √3, a <b>minimum</b>. f″(5π/3) = −√3, a <b>maximum</b>.</p>
<p><b>C. When the test is silent.</b> f(x) = x⁴ − 4x³ has critical points 0 and 3. f″ = 12x² − 24x gives f″(3) = 36, a minimum, but f″(0) = 0. Go back to f′ = 4x²(x − 3). It is negative on both sides of 0, so there is <b>no extremum</b> there.</p>
<p><b>D. An implicit curve.</b> For x² + y² = 25, y′ = −x/y and y″ = −25/y³. On the upper half y &gt; 0, so the circle is <b>concave down</b>. On the lower half it is concave up.</p>
<p><b>E. A useful inequality.</b> e<sup>x</sup> is concave up everywhere, so it lies above its tangent line at 0, which is y = 1 + x. So <b>e<sup>x</sup> ≥ 1 + x</b> for every x.</p>
<h2 id="deep-cc-which">First or second derivative test?</h2>
{table([['Situation', 'Better choice'], ['f″ is easy and f′(c) = 0', 'Second'], ['f′ is a messy quotient', 'First'], ['f′(c) does not exist', 'First'], ['f″(c) = 0', 'First'], ['You need increasing and decreasing anyway', 'First'], ['An implicit equation gave you y′', 'Second, at the one point']])}
'''

# ============ 2. inflection points ============
f = lambda x: x ** 4 - 4 * x ** 3
d2 = lambda x: 12 * x * x - 24 * x
p = plot(76, 24, 330, 180, (-1.2, 4.3), (-32, 16), [(i, '') for i in range(-1, 5)], ints(-30, 10, 10))
q = plot(76, 226, 330, 120, (-1.2, 4.3), (-20, 45), ints(-1, 4), ints(-20, 40, 20))
s = ''
for P in (p, q): s += band(P, -1.2, 0, FT) + band(P, 0, 2, FA) + band(P, 2, 4.3, FT)
s += p.s + q.s + gr(p, f, -1.18, 4.2, TEAL) + gr(q, d2, -.98, 3.2, SKY)
for x in (0, 2): s += seg(p.X(x), p.Y(f(x)), q.X(x), q.Y(0), GRY, 1.4, '4 3') + pt(p, x, f(x)) + pt(q, x, 0)
s += col(34, 118, 'f', TEAL, 'middle', 17) + col(34, 290, 'f″', SKY, 'middle', 17)
s += note(436, 56, ['!f = x⁴ − 4x³', '', 'inflections:', '(0, 0) and (2, −16)', '', '#tgreen: f″ &gt; 0', '#aamber: f″ &lt; 0']) + note(436, 262, ['!f″ = 12x(x − 2)', 'crosses zero twice'])
b1 = fig(s, 660, 372, 'Stacked graphs of a quartic and its second derivative with bands of concavity changing at 0 and 2',
         '<b>Figure 1.</b> The bend of f switches exactly where f″ crosses zero. At (0, 0) the graph is also level, so an inflection point can have any slope.')
N = lambda t: 100 / (1 + 9 * math.exp(-t / 2))
R = lambda t: N(t) * (1 - N(t) / 100) / 2
p = plot(60, 24, 330, 160, (0, 12), (0, 108), [(i, '') for i in range(0, 13, 2)], ints(0, 100, 50))
q = plot(60, 206, 330, 100, (0, 12), (0, 14), ints(0, 12, 2), ints(0, 10, 5))
t0 = 2 * math.log(9)
s = p.s + q.s + gr(p, N, 0, 12, TEAL) + gr(q, R, 0, 12, AMB) + seg(p.X(t0), p.Y(50), q.X(t0), q.Y(0), GRY, 1.4, '4 3') + tang(p, t0, 50, 12.5, r=44) + pt(p, t0, 50) + pt(q, t0, 12.5)
s += note(424, 60, ['!people who know the news', 'N = 100/(1 + 9e^(−t/2)) %', '', 'inflection at N = 50,', 't = 2 ln 9 ≈ 4.4 days']) + note(424, 244, ['!new people per day', 'greatest at that moment'])
b2 = fig(s, 660, 334, 'An S-shaped logistic curve above its rate of change, which peaks at the inflection point',
         '<b>Figure 2.</b> On an S-curve the inflection point is the moment of fastest growth.')
T['c1:inflection-points'] = f'''
<h2 id="deep-ip-pic">f and f″ side by side</h2>
{b1}
<h2 id="deep-ip-s">Why people care about them</h2>
{b2}
<p>Before the inflection point each day brings more new people than the day before. After it, fewer. The total is still rising the whole time.</p>
<h2 id="deep-ip-three">Three ways to spot one</h2>
{table([['Given the graph of', 'An inflection point of f is where'], ['f', 'the bend switches between cup and dome'], ['f′', 'f′ has a local maximum or minimum'], ['f″', 'f″ crosses the axis']])}
<h2 id="deep-ip-ex">Worked examples</h2>
<p><b>A. A quotient.</b> f(x) = x²/(x² + 3).</p>
<p>1. f′ = 6x/(x² + 3)²<br>2. f″ = [6(x² + 3)² − 6x·4x(x² + 3)]/(x² + 3)⁴ = 18(1 − x²)/(x² + 3)³<br>3. The bottom is always positive, so the sign is the sign of 1 − x²: −, +, −<br>4. Inflection points <b>(−1, ¼) and (1, ¼)</b></p>
<p><b>B. A logarithm.</b> f(x) = ln(x² + 1). f′ = 2x/(x² + 1) and f″ = 2(1 − x²)/(x² + 1)². The sign changes at ±1, so the points are <b>(±1, ln 2)</b>.</p>
<p><b>C. Fractional powers.</b> f(x) = x<sup>5/3</sup> − 5x<sup>2/3</sup>. f″ = (10/9)x<sup>−1/3</sup> + (10/9)x<sup>−4/3</sup> = 10(x + 1)/(9x<sup>4/3</sup>). The candidates are −1 and 0. The bottom x<sup>4/3</sup> is never negative, so nothing changes at 0. The only inflection point is <b>(−1, −6)</b>.</p>
<p><b>D. Finding constants.</b> y = x³ + ax² + bx has an inflection point at (1, 4). y″ = 6x + 2a is zero at 1 when <b>a = −3</b>. Then 1 − 3 + b = 4 gives <b>b = 6</b>.</p>
<p><b>E. A fact about cubics.</b> For x³ + ax² + bx + c, y″ = 0 at x = −a/3. If the cubic has roots r, s and t, then a = −(r + s + t). So the inflection point sits at the <b>average of the three roots</b>. For (x − 1)(x − 4)(x − 7) it is at x = 4.</p>
<p><b>F. Diminishing returns.</b> A shop's sales are S = 30x² − x³ units when it spends x thousand dollars on ads, 0 ≤ x ≤ 20. S″ = 60 − 6x changes sign at x = 10. Up to <b>$10,000</b>, each extra dollar helps more than the one before. After that, it helps less.</p>
'''

# ============ 3. curve analysis ============
f = lambda x: x * x / (x - 1)
s = ''
lo, hi = (-3, 5), (-5, 9)
for i, ttl in enumerate(('1. frame', '2. f′ and key points', '3. bend and join')):
    q = plot(24 + 214 * i, 42, 190, 220, lo, hi, ints(-2, 4, 2), ints(-4, 8, 4))
    s += q.s + sg(q, 1, -5, 1, 9, PINK, 1.8, '5 4') + sg(q, -3, -2, 5, 6, AMB, 1.8, '5 4') + tx(119 + 214 * i, 28, ttl, 'ti')
    if i == 0: s += col(q.X(1) + 6, q.Y(-3.6), 'x = 1', PINK, 'start') + col(q.X(-2.8), q.Y(1.6), 'y = x + 1', AMB, 'start')
    if i == 1:
        for a, b in (((-2.4, -2.3), (-1, -.8)), ((.25, -.8), (.75, -3.2)), ((1.25, 7.6), (1.7, 5.4)), ((2.5, 4.6), (4, 6.2))): s += arr(q.X(a[0]), q.Y(a[1]), q.X(b[0]), q.Y(b[1]), SKY)
    if i == 2: s += gr(q, f, -3, .853, TEAL) + gr(q, f, 1.147, 5, TEAL)
    if i: s += pt(q, 0, 0) + pt(q, 2, 4)
s += tx(119, 298, 'domain, intercepts, asymptotes', 'tx') + tx(333, 298, 'max (0, 0), min (2, 4)', 'tx') + tx(547, 298, 'dome left of 1, cup right', 'tx')
c1 = fig(s, 660, 312, 'Three stages of sketching x squared over x minus 1: asymptotes, then turning points with arrows, then the finished two-branch curve',
         '<b>Figure 1.</b> Sketching y = x²/(x − 1) in three passes.')
cb = lambda x: math.copysign(abs(x) ** (1 / 3), x)
f = lambda x: cb(x) * (x - 4)
p = plot(50, 24, 330, 240, (-3, 6), (-4.5, 11), ints(-3, 6), ints(-4, 8, 4))
pts = [(u ** 3, f(u ** 3)) for u in [-1.37 + (1.37 + 1.81) * i / 160 for i in range(161)]]
s = band(p, -3, -2, FT) + band(p, -2, 0, FA) + band(p, 0, 6, FT) + p.s + para(p, pts, SKY) + tang(p, 1, -3, 0) + seg(p.X(0), p.Y(0) - 30, p.X(0), p.Y(0) + 30, PINK, 2.4)
s += pt(p, 1, -3) + pt(p, -2, f(-2), 'dt') + pt(p, 0, 0, 'dt') + pt(p, 4, 0)
s += note(412, 56, ['!f = x¹ᐟ³(x − 4)', '', 'zeros: 0 and 4', 'minimum: (1, −3)', 'inflections: (−2, 7.56)', 'and (0, 0)', '', 'The tangent at 0 is', 'vertical, and the graph', 'passes straight through.']).replace('x¹ᐟ³', '∛x·')
c2 = fig(s, 660, 296, 'Graph of the cube root of x times x minus 4 with bands of concavity, a minimum at 1, and inflection points at minus 2 and 0',
         '<b>Figure 2.</b> A graph with no asymptotes, but with a vertical tangent.')
T['c1:asymptotes-and-curve-analysis'] = f'''
<h2 id="deep-ca-pic">Three passes</h2>
{c1}
<p>Here is the work behind it, for f(x) = x²/(x − 1):</p>
<p>1. <b>Frame.</b> x = 1 makes only the bottom zero, so it is a vertical asymptote. Division gives x²/(x − 1) = x + 1 + 1/(x − 1), so y = x + 1 is a slant asymptote. The only intercept is (0, 0).<br>2. <b>Direction.</b> f′ = x(x − 2)/(x − 1)², with signs +, −, −, + around 0, 1 and 2.<br>3. <b>Bend.</b> f″ = 2/(x − 1)³, negative left of 1 and positive right of it. There is no inflection point, because x = 1 is not in the domain.</p>
<h2 id="deep-ca-table">Put both charts in one table</h2>
<p>Split the line at every special x, then read each row as a shape.</p>
{table([['Interval', 'f′', 'f″', 'Shape'], ['x &lt; 0', '+', '−', 'rising, levelling'], ['0 &lt; x &lt; 1', '−', '−', 'falling, steepening'], ['1 &lt; x &lt; 2', '−', '+', 'falling, levelling'], ['x &gt; 2', '+', '+', 'rising, steepening']])}
<h2 id="deep-ca-ex">Worked examples</h2>
<p><b>A. A vertical tangent.</b> f(x) = x<sup>1/3</sup>(x − 4).</p>
{c2}
<p>f′ = 4(x − 1)/(3x<sup>2/3</sup>) gives a minimum at (1, −3). f″ = 4(x + 2)/(9x<sup>5/3</sup>) has signs +, −, + around −2 and 0. Both are inflection points, at (−2, 6∛2) and (0, 0).</p>
<p><b>B. A logarithm.</b> f(x) = (ln x)/x, x &gt; 0.</p>
<ul><li>As x → 0<sup>+</sup>, f → −∞, so x = 0 is a vertical asymptote. As x → ∞, f → 0, so y = 0 is a horizontal one.</li><li>f′ = (1 − ln x)/x²: maximum at (e, 1/e).</li><li>f″ = (2 ln x − 3)/x³: inflection at x = e<sup>3/2</sup> ≈ 4.48, where y ≈ 0.335.</li><li>The graph crosses its horizontal asymptote once, at x = 1.</li></ul>
<p><b>C. A slant asymptote.</b> f(x) = (x² + 3x)/(x + 1). Divide: x² + 3x = (x + 1)(x + 2) − 2, so f = x + 2 − 2/(x + 1). The slant asymptote is <b>y = x + 2</b>. For large positive x the graph is just <i>below</i> it, because −2/(x + 1) is negative.</p>
<p><b>D. Two different horizontal asymptotes.</b> f(x) = x/√(x² + 1). For x &gt; 0 divide by x and get 1/√(1 + 1/x²) → <b>1</b>. For x &lt; 0, √(x²) = −x, so the limit is <b>−1</b>.</p>
<h2 id="deep-ca-check">Does your sketch make sense?</h2>
<ul><li>Between two neighboring local maximums of a continuous graph there must be a local minimum.</li><li>A smooth graph cannot go from a dome to a cup without an inflection point.</li><li>If f is even, only the right half needs work. If it is odd, turn the right half about the origin.</li><li>Test one easy extra point. In Figure 1, f(3) = 4.5.</li></ul>
'''

# ============ 4. L'Hopital ============
F, G = (lambda x: 3 * x - x * x), (lambda x: x + .5 * x * x)
p = plot(40, 42, 250, 210, (-.1, 1.5), (-.4, 3.2), [(1, '1')], ints(0, 3))
q = plot(370, 42, 250, 210, (-.01, .15), (-.04, .32), [(.1, '0.1')], [(0, '0'), (.1, '0.1'), (.2, '0.2'), (.3, '0.3')])
s = p.s + gr(p, F, -.1, 1.5, TEAL) + gr(p, G, -.1, 1.5, AMB) + rect(p.X(-.01), p.Y(.32), p.X(.15) - p.X(-.01), p.Y(-.04) - p.Y(.32), 'none', PINK)
s += q.s + gr(q, F, -.01, .108, TEAL) + gr(q, G, -.01, .15, AMB)
s += tx(165, 28, 'two curves that are 0 at 0', 'ti') + tx(495, 28, 'the pink box, enlarged', 'ti') + col(p.X(.78), p.Y(2.15), 'f', TEAL, 'end', 15) + col(p.X(1.2), p.Y(1.45), 'g', AMB, 'middle', 15)
s += col(q.X(.06), q.Y(.24), 'slope 3', TEAL) + col(q.X(.125), q.Y(.07), 'slope 1', AMB) + tx(330, 292, 'Close to 0 both are straight lines, so f/g is 3x/1x = 3.', 'tx')
d1 = fig(s, 660, 306, 'Two curves crossing at the origin, and an enlargement in which they look like lines of slope 3 and slope 1',
         '<b>Figure 1.</b> f = 3x − x² and g = x + x²/2. When both heights are near zero, the ratio of heights becomes the ratio of slopes.')
p = plot(50, 24, 340, 220, (0, 14), (0, 1.6), ints(0, 14, 2), [(0, '0'), (.5, '0.5'), (1, '1'), (1.5, '1.5')])
s = p.s + gr(p, lambda x: x ** 3 / math.exp(x), 0, 14, TEAL) + gr(p, lambda x: x * x / math.exp(x), 0, 14, AMB) + gr(p, lambda x: math.log(x) / x, 1, 14, SKY)
s += note(424, 60, ['#tx³/eˣ', '#ax²/eˣ', '#s(ln x)/x', '', 'All three go to 0.', '', 'The top may win for a while.', 'In the end eˣ beats every', 'power, and every power', 'beats ln x.'])
d2f = fig(s, 660, 274, 'Graphs of x cubed over e to the x, x squared over e to the x, and ln x over x, all falling toward zero',
         '<b>Figure 2.</b> The growth ranking, seen as ratios. The logarithm\'s loss is certain but slow.')
T['c1:lhopitals-rule'] = f'''
<h2 id="deep-lh-pic">Why slopes can replace heights</h2>
{d1}
<p>If f(a) = g(a) = 0, then near a the tangent lines give f ≈ f′(a)(x − a) and g ≈ g′(a)(x − a). The factors (x − a) cancel. That also shows why both functions must head to 0: otherwise the starting heights do not cancel.</p>
<h2 id="deep-lh-race">Who wins at infinity</h2>
{d2f}
<h2 id="deep-lh-ex">Worked examples</h2>
<p>Write the form each time. It is the check that lets you use the rule.</p>
<p><b>A.</b> lim<sub>x→0</sub> (e<sup>2x</sup> − 1 − 2x)/x² &nbsp; [0/0]<br>→ (2e<sup>2x</sup> − 2)/(2x) &nbsp; [0/0]<br>→ 4e<sup>2x</sup>/2 = <b>2</b></p>
<p><b>B.</b> lim<sub>x→0</sub> ln(cos x)/x² &nbsp; [0/0]<br>→ (−tan x)/(2x) = −½·(tan x)/x → <b>−½</b><br>Splitting off (tan x)/x → 1 saves a second round.</p>
<p><b>C.</b> lim<sub>x→0</sub> (√(1 + x) − 1 − x/2)/x² &nbsp; [0/0]<br>→ (½(1 + x)<sup>−1/2</sup> − ½)/(2x) &nbsp; [0/0]<br>→ (−¼(1 + x)<sup>−3/2</sup>)/2 = <b>−1/8</b></p>
<p><b>D.</b> lim<sub>x→∞</sub> (π/2 − arctan x)/(1/x) &nbsp; [0/0]<br>→ (−1/(1 + x²))/(−1/x²) = x²/(1 + x²) → <b>1</b></p>
<p><b>E.</b> lim<sub>x→∞</sub> (ln x)²/x &nbsp; [∞/∞]<br>→ 2(ln x)/x &nbsp; [∞/∞]<br>→ 2/x → <b>0</b></p>
<h2 id="deep-lh-trap">When the new limit does not exist</h2>
<p>(x + sin x)/x is ∞/∞ as x → ∞. The rule turns it into 1 + cos x, which swings between 0 and 2 forever. That does <b>not</b> mean the original has no limit. It means that the rule gives no information here. Algebra does: 1 + (sin x)/x → <b>1</b>.</p>
<h2 id="deep-lh-order">A sensible order of attack</h2>
<ol><li>Substitute. If you get a number, stop.</li><li>Look for easy algebra: factor, cancel, divide by the top power.</li><li>Look for a known limit, such as (sin x)/x or (e<sup>x</sup> − 1)/x.</li><li>Then use L'Hôpital, and simplify before repeating it.</li></ol>
<p>Pull out any factor that has a nonzero limit <i>before</i> you differentiate. In lim (e<sup>x</sup> sin x)/x, the e<sup>x</sup> goes to 1, so only (sin x)/x matters.</p>
'''

# ============ 5. other forms ============
p = plot(50, 24, 340, 220, (0, 30), (1.8, 4.1), ints(0, 30, 10), [(2, '2'), (2.5, '2.5'), (3, '3'), (3.5, '3.5'), (4, '4')])
s = p.s + sg(p, 0, math.e, 30, math.e, PINK, 1.8, '5 4')
for n in range(1, 30): s += pt(p, n, (1 + 1 / n) ** n, 'dt', 3) + pt(p, n, (1 + 1 / n) ** (n + 1), 'dt2', 3)
s += note(424, 62, ['#aupper: (1 + 1/n)ⁿ⁺¹', '#tlower: (1 + 1/n)ⁿ', '#pe = 2.71828…', '', 'The base sinks to 1 while', 'the power climbs to ∞.', 'Neither side wins outright.', 'They settle on e.'])
e1 = fig(s, 660, 274, 'Two sequences of dots, one rising and one falling, both closing in on e',
         '<b>Figure 1.</b> The form 1<sup>∞</sup>. A base of exactly 1 would give 1, but this base only <i>approaches</i> 1.')
p = plot(50, 24, 280, 220, (-.12, 1.6), (-.6, 2.1), [(0, '0'), (.5, '0.5'), (1, '1'), (1.5, '1.5')], ints(0, 2))
s = p.s + gr(p, lambda x: x ** x, 1e-5, 1.55, TEAL, n=400) + gr(p, lambda x: x * math.log(x), 1e-5, 1.55, AMB, n=400) + hole(p.X(0), p.Y(1)) + hole(p.X(0), p.Y(0), AMB) + pt(p, 1 / math.e, math.exp(-1 / math.e))
s += note(364, 62, ['#ty = xˣ', '#aln y = x ln x', '', 'As x → 0⁺, ln y → 0,', 'so y → e⁰ = 1.', '', 'Lowest point of xˣ:', 'x = 1/e, y ≈ 0.692'])
e2 = fig(s, 660, 274, 'Graph of x to the x starting near height 1, together with its logarithm x ln x starting near 0',
         '<b>Figure 2.</b> The form 0⁰. Find the limit of the logarithm, then undo the logarithm.')
T['c1:indeterminate-forms-beyond-zero-over-zero'] = f'''
<h2 id="deep-if-pic">A tug of war</h2>
{e1}
<p>Each indeterminate form is two forces pulling in opposite directions. In 1<sup>∞</sup>, the base pulls toward 1 and the exponent magnifies the little that is left over.</p>
{e2}
<h2 id="deep-if-plan">What to do with each form</h2>
{table([['Form', 'First move', 'Example'], ['0·∞', 'move the simpler factor to the bottom', 'x ln x = (ln x)/(1/x)'], ['∞ − ∞', 'common denominator, conjugate, or combine logs', '1/x − 1/sin x'], ['1<sup>∞</sup>, 0⁰, ∞⁰', 'take ln, then exponentiate at the end', '(1 + 1/x)<sup>x</sup>'], ['0<sup>∞</sup>', 'nothing: the limit is 0', 'x<sup>1/x</sup> as x → 0<sup>+</sup>'], ['∞·∞, ∞ + ∞', 'nothing: the limit is ∞', 'x² + e<sup>x</sup>']])}
<h2 id="deep-if-ex">Worked examples</h2>
<p><b>A.</b> lim<sub>x→0</sub> (cos x)<sup>1/x²</sup> &nbsp; [1<sup>∞</sup>]<br>1. ln y = ln(cos x)/x², which is 0/0<br>2. → (−tan x)/(2x) → −½<br>3. The limit is <b>e<sup>−1/2</sup> ≈ 0.607</b></p>
<p><b>B.</b> lim<sub>x→0</sub> (e<sup>x</sup> + x)<sup>1/x</sup> &nbsp; [1<sup>∞</sup>]<br>1. ln y = ln(e<sup>x</sup> + x)/x, which is 0/0<br>2. → (e<sup>x</sup> + 1)/(e<sup>x</sup> + x) → 2<br>3. The limit is <b>e²</b></p>
<p><b>C.</b> lim<sub>x→∞</sub> x(√(x² + 9) − x) &nbsp; [∞·(∞ − ∞)]<br>Multiply by the conjugate: 9x/(√(x² + 9) + x). Divide by x: 9/(√(1 + 9/x²) + 1) → <b>9/2</b></p>
<p><b>D.</b> lim<sub>x→∞</sub> [ln(3x + 1) − ln(x + 2)] &nbsp; [∞ − ∞]<br>Combine first: ln((3x + 1)/(x + 2)) → <b>ln 3</b></p>
<p><b>E.</b> lim<sub>x→∞</sub> (ln x)<sup>1/x</sup> &nbsp; [∞⁰]<br>ln y = ln(ln x)/x → (1/(x ln x))/1 → 0, so the limit is e⁰ = <b>1</b></p>
<h2 id="deep-if-money">Compound interest</h2>
<p>$1000 at 6% a year, compounded n times, becomes 1000(1 + 0.06/n)<sup>n</sup>. In general (1 + r/n)<sup>n</sup> → e<sup>r</sup>, by the same steps as for e.</p>
{table([['Compounded', 'n', 'After one year'], ['yearly', '1', '$1060.00'], ['monthly', '12', '$1061.68'], ['daily', '365', '$1061.83'], ['continuously', 'n → ∞', '1000e<sup>0.06</sup> = $1061.84']])}
<p>More frequent compounding helps, but it has a ceiling.</p>
<p><b>A shortcut worth keeping:</b> (1 + a/x)<sup>bx</sup> → e<sup>ab</sup> as x → ∞. For example, (1 − 2/x)<sup>3x</sup> → e<sup>−6</sup>.</p>
'''

# ============ unit page ============
T['c1:08-curve-analysis-and-indeterminate-forms'] = f'''
<h2 id="deep-unit">How to study this unit</h2>
<ol><li>Learn the four shapes until f′ and f″ signs turn into a picture at once.</li><li>Sketch one full curve a day for a week. Do it on paper, then check it with the grapher.</li><li>For limits, name the form before you touch the algebra. Half the errors here come from using L'Hôpital on something that is not 0/0 or ∞/∞.</li><li>Finish exponential forms by writing "limit = e<sup>L</sup>" as its own line.</li></ol>
<h2 id="deep-unit-who">Who tells you what</h2>
{table([['Look at', 'To learn'], ['f', 'domain, intercepts, symmetry, asymptotes, heights'], ['sign of f′', 'rising or falling, local extremes'], ['sign of f″', 'cup or dome, inflection points'], ['f″ at a level point', link('concavity-and-the-second-derivative-test', 'maximum or minimum, in one step')], ['limits at ±∞ and at holes in the domain', link('asymptotes-and-curve-analysis', 'the frame of the sketch')]])}
<h2 id="deep-unit-check">Check yourself</h2>
<p><b>1.</b> Find the inflection point of x³ − 6x². &nbsp; <b>2.</b> f′(2) = 0 and f″(2) = −5. What happens at 2? &nbsp; <b>3.</b> Slant asymptote of (x² + 1)/x. &nbsp; <b>4.</b> lim<sub>x→0</sub> (e<sup>3x</sup> − 1)/sin x. &nbsp; <b>5.</b> lim<sub>x→∞</sub> (1 + 2/x)<sup>3x</sup>. &nbsp; <b>6.</b> lim<sub>x→0<sup>+</sup></sub> √x ln x.</p>
<p><b>Answers:</b> (2, −16); a local maximum; y = x; 3; e⁶; 0.</p>
'''
write('c1u8.json', T)
