# builds c1u1.json: long-form "in depth" sections for Euler, Calculus I unit 1 (Limits and Continuity). Run from this folder.
from pc_draw import *

T = {}


def lim(a):
    return 'lim<sub>x→%s</sub> ' % a


def col(x, y, s, c, a='middle', size=12.5):
    return '<text x="%.1f" y="%.1f" text-anchor="%s" style="fill:%s;font-size:%spx;font-weight:600">%s</text>' % (x, y, a, c, size, s)


def box(x, y, w, h, lines, c):
    s = '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="8" style="fill:rgba(148,163,184,.07);stroke:%s;stroke-width:1.6"/>' % (x, y, w, h, c)
    y0 = y + h / 2 - 8 * (len(lines) - 1) + 4
    for i, l in enumerate(lines):
        s += tx(x + w / 2, y0 + 16 * i, l, 'ti' if i == 0 else 'sm')
    return s


# ============ 1. the limit of a function ============
p = plot(50, 20, 300, 260, (-.5, 2.5), (-1, 5), ints(0, 2), ints(-1, 5))
p.curve(lambda x: x * x, -.5, 2.24)
for q, c in ((2, '#64748b'), (1.5, '#94a3b8')):
    m = q + 1
    a, b = max(-.5, 1 - 2 / m), min(2.5, 1 + 4 / m)
    p.s += '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" style="stroke:%s;stroke-width:1.5;stroke-dasharray:5 4"/>' % (p.X(a), p.Y(1 + m * (a - 1)), p.X(b), p.Y(1 + m * (b - 1)), c)
    p.pt(q, q * q, 'dt2')
p.line(0, -1, 2.5, 4, 'c3').pt(1, 1)
s = p.s + tx(p.X(1) + 12, p.Y(1) + 14, 'P(1, 1)', 'tx', 'start') + tx(p.X(2) - 8, p.Y(4) - 4, 'Q', 'tx', 'end') + tx(p.X(1.5) - 9, p.Y(2.25) - 5, 'Q', 'tx', 'end')
s += tx(500, 40, 'slope of the secant PQ on y = x²', 'ti')
s += tx(440, 66, 'x of Q', 'sm') + tx(560, 66, 'slope', 'sm') + L(390, 73, 610, 73, 'ax')
for i, (x, m) in enumerate((('2', '3'), ('1.5', '2.5'), ('1.1', '2.1'), ('1.01', '2.01'), ('0.99', '1.99'), ('0.9', '1.9'))):
    s += tx(440, 92 + 21 * i, x) + tx(560, 92 + 21 * i, m)
s += col(500, 232, 'the slopes close in on 2', PINK) + tx(500, 252, 'tangent line: y = 2x − 1', 'sm')
f1 = fig(s, 660, 306, 'The parabola y equals x squared with two dashed secant lines from the point 1, 1 and the pink tangent line of slope 2, beside a table of secant slopes approaching 2',
         '<b>Figure 1.</b> Slide Q toward P and the dashed secant lines swing into the pink tangent line. At Q = P the slope formula reads 0/0, so the tangent slope can only be reached as a limit.')

p = plot(50, 20, 350, 250, (0, 7), (0, 5), ints(0, 7), ints(0, 5))
p.curve(lambda x: 1 + x, 0, 2).curve(lambda x: 3 - (x - 2) / 2, 2, 4).curve(lambda x: 4 - (x - 4) / 2, 4, 7)
s = p.s + hole(p.X(2), p.Y(3)) + dot(p.X(2), p.Y(1)) + hole(p.X(4), p.Y(2)) + dot(p.X(4), p.Y(4))
s += tx(425, 52, 'At x = 2 (a hole)', 'ti', 'start') + tx(425, 74, 'left 3, right 3: limit 3', 'tx', 'start') + tx(425, 94, 'g(2) = 1, which changes nothing', 'sm', 'start')
s += tx(425, 136, 'At x = 4 (a jump)', 'ti', 'start') + tx(425, 158, 'left 2, right 4: no limit', 'tx', 'start') + tx(425, 178, 'g(4) = 4', 'sm', 'start')
s += tx(425, 220, 'At x = 6 (nothing special)', 'ti', 'start') + tx(425, 242, 'limit 3 = g(6)', 'tx', 'start')
f2 = fig(s, 660, 296, 'A graph of g with an open circle at 2, 3 and a filled dot at 2, 1, and a jump at 4 from an open circle at height 2 to a filled dot at height 4',
         '<b>Figure 2.</b> Reading limits from a graph. Follow the curve in from each side and ignore the dot at the point itself. A filled dot is the value; an open circle is a height the curve only approaches.')

s = ''
for i, nm in enumerate(('jump', 'unbounded', 'oscillation')):
    ox = 25 + 215 * i
    if i == 0:
        p = plot(ox, 36, 180, 150, (-2, 2), (-2, 2), [], []); p.curve(lambda x: -1, -2, 0).curve(lambda x: 1, 0, 2)
        p.s += hole(p.X(0), p.Y(-1)) + hole(p.X(0), p.Y(1)); c1, c2 = '|x|/x', 'left −1, right 1'
    elif i == 1:
        p = plot(ox, 36, 180, 150, (-2, 2), (-1, 7), [], []); p.curve(lambda x: 1 / x ** 2, -2, -.375, 200).curve(lambda x: 1 / x ** 2, .375, 2, 200); c1, c2 = '1/x²', 'write ∞: how it fails'
    else:
        p = plot(ox, 36, 180, 150, (-.5, .5), (-1.5, 1.5), [], [])
        for sg in (1, -1):
            pts = []
            u = 2.0
            while u < 110:
                pts.append('%.1f,%.1f' % (p.X(sg / u), p.Y(sg * math.sin(u)))); u += .12 + u * .002
            p.s += '<polyline class="c1" style="stroke-width:1.2" points="%s"/>' % ' '.join(pts)
        c1, c2 = 'sin(1/x)', 'never settles on a height'
    s += p.s + tx(ox + 90, 24, c1 + ': ' + nm, 'ti') + tx(ox + 90, 206, c2, 'sm')
f3 = fig(s, 660, 218, 'Three small graphs near zero: a jump from minus 1 to 1, a spike growing without bound, and a curve oscillating faster and faster between minus 1 and 1',
         '<b>Figure 3.</b> The three ways a limit at 0 can fail. Say which one you see.')

p = plot(60, 20, 290, 260, (0, 4), (-1, 7), ints(0, 4), ints(-1, 7, 2))
e, d = 1, .5
s = '<rect x="%.1f" y="%.1f" width="290" height="%.1f" style="fill:rgba(251,191,36,.16)"/>' % (60, p.Y(3 + e), p.Y(3 - e) - p.Y(3 + e))
s += '<rect x="%.1f" y="20" width="%.1f" height="260" style="fill:rgba(56,189,248,.16)"/>' % (p.X(2 - d), p.X(2 + d) - p.X(2 - d))
p.curve(lambda x: 2 * x - 1, 0, 4); s += p.s + hole(p.X(2), p.Y(3))
s += col(p.X(3.05), p.Y(3.3), 'within ε of 3', AMB) + col(p.X(2), p.Y(-.55), 'within δ of 2', SKY)
s += tx(380, 60, 'You are given the yellow band (ε).', 'tx', 'start') + tx(380, 82, 'Answer with a blue strip (δ) so that', 'tx', 'start') + tx(380, 104, 'the graph over the strip, except', 'tx', 'start') + tx(380, 126, 'perhaps at x = 2, stays in the band.', 'tx', 'start')
s += tx(380, 166, 'Here the slope is 2, so the strip', 'sm', 'start') + tx(380, 184, 'must be half as wide: δ = ε/2.', 'sm', 'start')
f4 = fig(s, 660, 306, 'The line y equals 2x minus 1 near the point 2, 3 with a horizontal band of half-width epsilon and a vertical strip of half-width delta',
         '<b>Figure 4.</b> The precise definition as a challenge and a reply. If you can answer <i>every</i> ε, however small, the limit is 3.')
T['c1:the-limit-of-a-function'] = f'''
<h2 id="deep-lim-why">Why limits are needed</h2>
<p>Two old problems lead to the same dead end. To find the <b>slope of a curve at one point</b> P, you need two points to compute a slope, but you only have one. To find a <b>velocity at one instant</b>, you need an elapsed time, but an instant has none. Both times the formula gives 0/0.</p>
<p>The way out is to use a second point Q <i>near</i> P, compute the slope, and see what number the slopes close in on as Q slides toward P.</p>
{f1}
<p><b>The velocity version.</b> A ball falls s = 16t² feet in t seconds. How fast is it moving at t = 2? Average velocity over a short interval is (distance)/(time):</p>
<div class="cm-tw"><table><thead><tr><th>Interval</th><th>Average velocity (ft/s)</th></tr></thead><tbody><tr><td>2 to 2.1</td><td>65.6</td></tr><tr><td>2 to 2.01</td><td>64.16</td></tr><tr><td>2 to 2.001</td><td>64.016</td></tr></tbody></table></div>
<p>The averages approach <b>64 ft/s</b>. That limit is what "velocity at t = 2" means.</p>
<h2 id="deep-lim-read">Reading a limit from a graph</h2>
<p>{lim('a')}f(x) = L says: as x closes in on a, from both sides and without touching a, the heights f(x) close in on L.</p>
{f2}
<h2 id="deep-lim-table">Finding a limit from a table, and when not to trust it</h2>
<p>Take (sin x)/x, with x in radians. At x = 0 it is 0/0. Nearby:</p>
<div class="cm-tw"><table><thead><tr><th>x</th><th>±0.5</th><th>±0.1</th><th>±0.01</th></tr></thead><tbody><tr><td>(sin x)/x</td><td>0.958851</td><td>0.998334</td><td>0.999983</td></tr></tbody></table></div>
<p>The values suggest the limit is 1, and it is. But a table only samples. For sin(π/x), the inputs x = 0.1, 0.01, 0.001 all give exactly 0, since sin(10π), sin(100π) and sin(1000π) are 0. The table says "limit 0", yet the function swings between −1 and 1 forever and has no limit. Use a table to guess and algebra to be sure.</p>
<h2 id="deep-lim-fail">How limits fail</h2>
{f3}
<h2 id="deep-lim-eps">The precise definition, made usable</h2>
<p>"Close" is vague. The precise version replaces it with two distances. ε is how close f(x) must be to L, and δ is how close x must be to a:</p>
{eq('for every ε &gt; 0 there is a δ &gt; 0 such that 0 &lt; |x − a| &lt; δ guarantees |f(x) − L| &lt; ε')}
{f4}
<p><b>A straight line.</b> Show {lim('2')}(2x − 1) = 3. Start from what you want: |(2x − 1) − 3| = |2x − 4| = 2|x − 2|. This is below ε exactly when |x − 2| &lt; ε/2. So choose <b>δ = ε/2</b>.</p>
<p><b>A curve.</b> Show {lim('3')}x² = 9. Factor: |x² − 9| = |x + 3||x − 3|. The factor |x + 3| is a nuisance, so tame it. If x is within 1 of 3, then x + 3 is less than 7, and |x² − 9| &lt; 7|x − 3|. That is below ε when |x − 3| &lt; ε/7. Both conditions must hold, so choose <b>δ = the smaller of 1 and ε/7</b>.</p>
<h2 id="deep-lim-ex">More worked examples</h2>
<p><b>A.</b> From Figure 2, find lim<sub>x→4<sup>−</sup></sub> g(x), lim<sub>x→4<sup>+</sup></sub> g(x) and {lim('4')}g(x). <b>2, 4, does not exist.</b></p>
<p><b>B.</b> f(x) = x² for x &lt; 1, f(1) = 10, f(x) = 2 − x for x &gt; 1. Left limit 1² = 1, right limit 2 − 1 = 1, so <b>the limit is 1</b>. The value 10 plays no part.</p>
<p><b>C.</b> f(x) = x² for x &lt; 2 and kx for x &gt; 2. Which k gives a limit at 2? Left 4, right 2k, so <b>k = 2</b>.</p>
<p><b>D.</b> For 2x − 1 near x = 2, how close must x be to put f(x) within 0.01 of 3? δ = ε/2 = <b>0.005</b>.</p>
'''

# ============ 2. computing limits algebraically ============
s = box(215, 10, 230, 42, ['Substitute x = a', 'what do you get?'], '#a78bfa')
xs = (15, 235, 455)
data = ((['a number', 'f continuous at a'], ['Done', 'that number is the limit'], TEAL), (['0/0', 'no information yet'], ['Rewrite, then try again', 'factor · conjugate', 'combine fractions · split |x|'], AMB), (['nonzero/0', 'values blow up'], ['One-sided signs', '∞ or −∞ on each side', 'x = a is an asymptote'], PINK))
for x, (a, b, c) in zip(xs, data):
    s += arr(330, 54, x + 95, 88, '#64748b', 1.6, 8) + box(x, 90, 190, 44, a, c) + arr(x + 95, 136, x + 95, 162, '#64748b', 1.6, 8) + box(x, 164, 190, 62, b, c)
s += '<path d="M425,195 H440 V31 H450" style="fill:none;stroke:%s;stroke-width:1.6;stroke-dasharray:5 4"/>' % AMB
s = s.replace('M425,195 H440 V31 H450', 'M330,228 V242 H6 V31 H203') + '<polygon points="213,31 204,27 204,35" style="fill:%s"/>' % AMB
g1 = fig(s, 660, 252, 'A flow chart: substitute; a number means done; zero over zero means rewrite and substitute again; nonzero over zero means check the sign on each side',
         '<b>Figure 1.</b> Every limit in this section goes through this chart. Only the middle branch loops back.')
p = plot(50, 20, 280, 240, (-2, 4), (-1, 5), ints(-2, 4), ints(-1, 5))
p.curve(lambda x: x + 1, -2, 4)
s = p.s + hole(p.X(2), p.Y(3)) + L(p.X(2), p.Y(0), p.X(2), p.Y(3) + 5, 'gh') + L(p.X(0), p.Y(3), p.X(2) - 5, p.Y(3), 'gh')
s += tx(360, 66, 'f(x) = (x² − x − 2)/(x − 2)', 'ti', 'start') + tx(360, 92, '= (x − 2)(x + 1)/(x − 2)', 'tx', 'start') + tx(360, 114, '= x + 1 &#160; for x ≠ 2', 'tx', 'start') + tx(360, 154, 'f(2) is undefined, but the limit', 'sm', 'start') + tx(360, 171, 'at 2 is the height of the hole: 3', 'sm', 'start')
g2 = fig(s, 660, 284, 'The line y equals x plus 1 with an open circle at the point 2, 3', '<b>Figure 2.</b> Cancelling the factor x − 2 replaces f by a function that matches it everywhere except at 2. A limit at 2 never looks at 2, so both have the same limit.')
p = plot(50, 20, 280, 220, (-4, 5), (-.6, .6), ints(-4, 4, 2), [(-.5, '−½'), (-.25, '−¼'), (.25, '¼'), (.5, '½')])
p.curve(lambda x: -1 / (x + 2), -.334, 2, 200).curve(lambda x: 1 / (x + 2), 2, 5).curve(lambda x: -1 / (x + 2), -4, -3.667, 40)
s = p.s + hole(p.X(2), p.Y(-.25)) + hole(p.X(2), p.Y(.25)) + tx(360, 60, 'f(x) = |x − 2|/(x² − 4)', 'ti', 'start') + tx(360, 90, 'x &gt; 2: 1/(x + 2) → ¼', 'tx', 'start') + tx(360, 114, 'x &lt; 2: −1/(x + 2) → −¼', 'tx', 'start') + tx(360, 150, 'The sides disagree: no limit at 2.', 'sm', 'start')
g3 = fig(s, 660, 266, 'A graph that jumps at x equals 2 from minus one quarter to one quarter', '<b>Figure 3.</b> An absolute value hides two formulas. Write each one out, then take the limit from its own side.')
T['c1:computing-limits-algebraically'] = f'''
<h2 id="deep-alg-map">One plan for every problem</h2>
<p>Always substitute first. What you get tells you which kind of problem you have.</p>
{g1}
<h2 id="deep-alg-why">Why cancelling is allowed</h2>
<p>(x² − x − 2)/(x − 2) and x + 1 are <b>not</b> the same function: the first has no value at 2. But they agree at every other x, and that is all a limit looks at.</p>
{g2}
<p>So keep writing "lim" on each line until you substitute. The expressions are not equal at x = 2, but their limits are.</p>
<h2 id="deep-alg-tools">Choosing the right rewrite</h2>
<div class="cm-tw"><table><thead><tr><th>What you see in the 0/0</th><th>What to do</th></tr></thead><tbody><tr><td>polynomials top and bottom</td><td>factor; x − a must be a factor of both</td></tr><tr><td>a square root minus something</td><td>multiply top and bottom by the conjugate</td></tr><tr><td>fractions inside a fraction</td><td>combine them over one denominator</td></tr><tr><td>(a + h)ⁿ − aⁿ over h</td><td>expand; every leftover term has an h</td></tr><tr><td>|x − a|</td><td>split into x &gt; a and x &lt; a</td></tr><tr><td>a cube root</td><td>substitute u for the root and factor in u</td></tr></tbody></table></div>
<p><b>Why x − a is always there.</b> If a polynomial is 0 at x = a, the Factor Theorem says x − a divides it. So with 0/0 from polynomials the factoring always works. If you cannot see it, divide by x − a.</p>
<p>Useful patterns: A² − B² = (A − B)(A + B), and A³ − B³ = (A − B)(A² + AB + B²).</p>
<h2 id="deep-alg-ex">More worked examples</h2>
<p><b>A. Factor.</b> {lim('1')}(x² + 2x − 3)/(x² − 1) = lim (x − 1)(x + 3)/((x − 1)(x + 1)) = lim (x + 3)/(x + 1) = <b>2</b>.</p>
<p><b>B. Conjugate.</b> {lim('7')}(√(x + 2) − 3)/(x − 7). Multiply by √(x + 2) + 3 over itself. The top becomes (x + 2) − 9 = x − 7, which cancels: lim 1/(√(x + 2) + 3) = <b>1/6</b>. Leave the bottom factored; multiplying it out hides the cancellation.</p>
<p><b>C. Fractions.</b> {lim('3')}(1/x − 1/3)/(x − 3). The top is (3 − x)/(3x) = −(x − 3)/(3x). Cancel: lim −1/(3x) = <b>−1/9</b>.</p>
<p><b>D. Expand.</b> lim<sub>h→0</sub> ((1 + h)³ − 1)/h = lim (3h + 3h² + h³)/h = lim (3 + 3h + h²) = <b>3</b>. This is the slope of y = x³ at x = 1.</p>
<p><b>E. Absolute value.</b> {lim('2')}|x − 2|/(x² − 4) <b>does not exist</b>:</p>
{g3}
<p><b>F. A difference of two blow-ups.</b> lim<sub>t→0</sub> (1/t − 1/(t² + t)). Neither piece has a limit. Combine: ((t + 1) − 1)/(t(t + 1)) = 1/(t + 1), so the limit is <b>1</b>.</p>
<p><b>G. Cube root.</b> {lim('1')}(∛x − 1)/(x − 1). Let u = ∛x, so x = u³ and u → 1. Then (u − 1)/(u³ − 1) = 1/(u² + u + 1), which goes to <b>1/3</b>.</p>
<p><b>H. Find the constant.</b> For which b does {lim('1')}(x² + bx + 2)/(x − 1) exist? The bottom goes to 0, so the top must too: 1 + b + 2 = 0 and <b>b = −3</b>. Then (x − 1)(x − 2)/(x − 1) goes to <b>−1</b>.</p>
<p><b>I. Piecewise.</b> f(x) = x² + 1 for x &lt; 1 and 4 − 2x for x &gt; 1. The left limit is 2 and the right limit is 2, so the limit is <b>2</b>.</p>
<h2 id="deep-alg-check">Check your answer</h2>
<p>Put a number very near a into the original expression. In example B, x = 7.01 gives about 0.16662, close to 1/6 ≈ 0.16667. It takes ten seconds and catches most sign errors.</p>
'''

# ============ 3. limit laws and the squeeze theorem ============
p = plot(50, 20, 340, 250, (-.4, .4), (-.16, .16), [(-.4, '−0.4'), (-.2, '−0.2'), (.2, '0.2'), (.4, '0.4')], [(-.1, '−0.1'), (.1, '0.1')])
p.curve(lambda x: x * x, -.4, .4, 120, 'c2').curve(lambda x: -x * x, -.4, .4, 120, 'c3')
for sg in (1, -1):
    pts, u = [], 2.5
    while u < 60:
        x = sg / u; pts.append('%.1f,%.1f' % (p.X(x), p.Y(x * x * math.sin(1 / x)))); u += .1 + u * .002
    p.s += '<polyline class="c1" style="stroke-width:1.6" points="%s"/>' % ' '.join(pts)
s = p.s + col(415, 62, 'y = x²', AMB, 'start') + tx(415, 82, 'the ceiling, going to 0', 'sm', 'start') + col(415, 134, 'y = x² sin(1/x)', TEAL, 'start') + tx(415, 154, 'trapped in between', 'sm', 'start') + col(415, 206, 'y = −x²', PINK, 'start') + tx(415, 226, 'the floor, going to 0', 'sm', 'start')
h1 = fig(s, 660, 296, 'The oscillating curve x squared sine of one over x trapped between the parabolas x squared and minus x squared, all meeting at the origin',
         '<b>Figure 1.</b> The squeeze theorem in one picture. The curve wiggles infinitely often near 0, but the room to wiggle shrinks to nothing.')
R, ox, oy, th = 210, 60, 250, D(38)
A, Bp, Tp = (ox + R, oy), (ox + R * math.cos(th), oy - R * math.sin(th)), (ox + R, oy - R * math.tan(th))
s = '<polygon points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" style="fill:rgba(251,191,36,.13);stroke:%s;stroke-width:1.8"/>' % (ox, oy, *A, *Tp, AMB)
s += '<path d="M%.1f,%.1f L%.1f,%.1f A%d,%d 0 0 0 %.1f,%.1f Z" style="fill:rgba(45,212,191,.20);stroke:%s;stroke-width:2.2"/>' % (ox, oy, *A, R, R, *Bp, TEAL)
s += '<polygon points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" style="fill:rgba(244,114,182,.18);stroke:%s;stroke-width:1.8"/>' % (ox, oy, *A, *Bp, PINK)
s += L(Bp[0], Bp[1], Bp[0], oy, 'gh') + tx(ox + 46, oy - 13, 'θ', 'ti') + tx(ox - 12, oy + 5, 'O') + tx(A[0] + 6, oy + 17, 'A') + tx(Bp[0] - 8, Bp[1] - 9, 'B') + tx(Tp[0] + 12, Tp[1] + 4, 'T') + tx(Bp[0] - 8, oy - 52, 'sin θ', 'sm', 'end') + tx(A[0] + 8, oy - 76, 'tan θ', 'sm', 'start') + tx(ox + R / 2, oy + 18, '1', 'sm')
s += tx(360, 52, 'Three areas, each inside the next', 'ti', 'start') + col(360, 84, 'triangle OAB = ½ sin θ', PINK, 'start') + col(360, 110, 'sector OAB = ½ θ', TEAL, 'start') + col(360, 136, 'triangle OAT = ½ tan θ', AMB, 'start')
s += tx(360, 176, 'sin θ &lt; θ &lt; tan θ', 'tx', 'start') + tx(360, 200, 'so cos θ &lt; (sin θ)/θ &lt; 1', 'ti', 'start')
h2 = fig(s, 660, 280, 'A unit circle sector of angle theta with a smaller triangle inside it and a larger right triangle around it',
         '<b>Figure 2.</b> Why (sin θ)/θ → 1. The radius is 1 and θ is in radians, with 0 &lt; θ &lt; π/2.')
T['c1:limit-laws-and-the-squeeze-theorem'] = f'''
<h2 id="deep-law-what">What the laws let you do</h2>
<p>The laws say a limit passes through ordinary arithmetic. If f(x) is close to L and g(x) is close to M, then f(x) + g(x) is close to L + M, f(x)g(x) is close to LM, and so on. Here is one limit with every step named:</p>
<p>{lim('2')}(x² + 3x)/(x − 5)<br>= lim (x² + 3x) / lim (x − 5) &nbsp; (quotient law; the bottom goes to −3, not 0)<br>= (lim x² + 3 lim x)/(lim x − lim 5) &nbsp; (sum, difference, constant multiple)<br>= (2² + 3·2)/(2 − 5) &nbsp; (power law and the two basic limits)<br>= <b>−10/3</b></p>
<p>After doing this once you may substitute directly. The laws are the reason substitution works for polynomials and rational functions.</p>
<h2 id="deep-law-quot">When the bottom goes to 0</h2>
<p>The quotient law says nothing if M = 0. There are two cases:</p>
<ul><li><b>L ≠ 0, M = 0.</b> The limit of f/g cannot be a number. If f/g → K, then f = (f/g)·g → K·0 = 0, which contradicts L ≠ 0.</li><li><b>L = 0, M = 0.</b> Anything can happen, so rewrite the expression. For example x²/x → 0, 5x/x → 5, and x/x³ grows without bound.</li></ul>
<h2 id="deep-law-exist">When a piece has no limit</h2>
<p>"The law does not apply" is different from "the limit does not exist". At 0, 1/x has no limit but x · (1/x) → 1. One useful fact in the other direction: if f has a limit and g does not, then f + g has <b>no</b> limit. Otherwise g = (f + g) − f would have one by the difference law.</p>
<h2 id="deep-sq">The squeeze theorem step by step</h2>
{h1}
<ol><li>Find the part that stays bounded, usually a sine or cosine: −1 ≤ sin(anything) ≤ 1.</li><li>Multiply all three parts by the other factor. If it can be negative, use its absolute value.</li><li>Check that the outer two limits are equal.</li><li>Conclude the middle limit is the same number.</li></ol>
<p>A shortcut that covers most cases: if |f(x)| ≤ g(x) and g(x) → 0, then f(x) → 0.</p>
<h2 id="deep-sq-sin">The most important squeeze: (sin θ)/θ</h2>
{h2}
<p>Start from sin θ &lt; θ &lt; tan θ. The left half gives (sin θ)/θ &lt; 1. The right half, θ &lt; (sin θ)/(cos θ), gives cos θ &lt; (sin θ)/θ. As θ → 0 both cos θ and 1 go to 1, so (sin θ)/θ is squeezed to <b>1</b>. Replacing θ by −θ changes nothing, so the left side agrees.</p>
<p>The sector area ½θ is only true in radians. In degrees the limit would be π/180, and that is why calculus uses radians.</p>
<h2 id="deep-law-ex">More worked examples</h2>
<p><b>A.</b> f → 4 and g → −2. Then (3f − g²)/√f → (12 − 4)/2 = <b>4</b>.</p>
<p><b>B.</b> {lim('0')}x⁴ cos(2/x): −x⁴ ≤ x⁴ cos(2/x) ≤ x⁴, so the limit is <b>0</b>.</p>
<p><b>C.</b> 2x ≤ f(x) ≤ x² + 1 for all x. Find {lim('1')}f(x). Both sides go to 2, so the limit is <b>2</b>. At other points the bounds differ and nothing follows.</p>
<p><b>D.</b> lim<sub>x→0<sup>+</sup></sub> √x · e<sup>sin(π/x)</sup>. The exponent lies between −1 and 1, so √x/e ≤ √x e<sup>sin(π/x)</sup> ≤ e√x. Both ends go to 0: <b>0</b>.</p>
<p><b>E.</b> {lim('0')}(sin 5x)/x = lim 5 · (sin 5x)/(5x) = <b>5</b>. The angle and the denominator must match.</p>
<p><b>F.</b> {lim('0')}f(x)/x² = 5. Find {lim('0')}f(x). Write f(x) = (f(x)/x²) · x² → 5 · 0 = <b>0</b>.</p>
<h2 id="deep-law-mist">Mistakes to avoid</h2>
<ul><li>Splitting first and checking later. Make sure each piece has a limit before you split.</li><li>Writing −x ≤ x cos(1/x) ≤ x for all x. For negative x it is backwards. Use |x|.</li><li>Squeezing from one side only. x² sin(1/x) ≤ x² alone proves nothing.</li></ul>
'''

# ============ 4. infinite limits and limits at infinity ============
p = plot(50, 20, 320, 270, (-6, 10), (-6, 8), ints(-6, 10, 2), ints(-6, 8, 2))
F = lambda x: (x + 1) / (x - 2)
p.curve(F, -6, 1.58, 300).curve(F, 2.43, 10, 300)
p.line(2, -6, 2, 8, 'gh').line(-6, 1, 10, 1, 'gh')
s = p.s + tx(400, 50, 'f(x) = (x + 1)/(x − 2)', 'ti', 'start') + tx(400, 84, 'Vertical asymptote x = 2', 'tx', 'start') + tx(400, 104, 'x → 2⁺: f → ∞', 'sm', 'start') + tx(400, 122, 'x → 2⁻: f → −∞', 'sm', 'start')
s += tx(400, 160, 'Horizontal asymptote y = 1', 'tx', 'start') + tx(400, 180, 'x → ∞: f → 1 from above', 'sm', 'start') + tx(400, 198, 'x → −∞: f → 1 from below', 'sm', 'start')
k1 = fig(s, 660, 314, 'The graph of x plus 1 over x minus 2 with a dashed vertical asymptote at 2 and a dashed horizontal asymptote at 1',
         '<b>Figure 1.</b> Both kinds in one graph. The vertical line answers "what happens near x = 2?" and the horizontal line answers "what happens far out?"')
s = ''
for i, (nm, f, yr, ys, cap) in enumerate((('x/√(x² + 1)', lambda x: x / math.sqrt(x * x + 1), (-1.6, 1.6), (-1, 1), 'y = 1 and y = −1'), ('tan⁻¹ x', math.atan, (-2.2, 2.2), (-pi / 2, pi / 2), 'y = π/2 and y = −π/2'), ('eˣ', lambda x: math.exp(x) if x < 1.7 else None, (-1, 5), (0,), 'y = 0, on the left only'))):
    ox = 25 + 215 * i
    p = plot(ox, 36, 180, 150, (-6, 6) if i < 2 else (-4, 3), yr, [], [])
    p.curve(f, p.xr[0], p.xr[1], 200)
    for y in ys:
        if y: p.line(p.xr[0], y, p.xr[1], y, 'gh')
    s += p.s + tx(ox + 90, 24, nm, 'ti') + tx(ox + 90, 206, cap, 'sm')
k2 = fig(s, 660, 218, 'Three graphs: x over root x squared plus 1 levelling off at 1 and minus 1, arctangent levelling off at plus and minus pi over 2, and the exponential hugging zero on the left',
         '<b>Figure 2.</b> The two ends are separate questions. A graph can have two horizontal asymptotes, or only one.')
T['c1:infinite-limits-and-limits-at-infinity'] = f'''
<h2 id="deep-inf-two">The two pictures side by side</h2>
{k1}
<p>∞ is not a number you can reach or do arithmetic with. "f → ∞" is short for "f(x) passes every height you name and stays above it, once x is close enough to a" (or large enough).</p>
<h2 id="deep-inf-va">Finding vertical asymptotes</h2>
<ol><li>Factor the top and bottom and cancel what you can. A cancelled factor is a hole, not an asymptote.</li><li>The remaining zeros of the bottom are the vertical asymptotes.</li><li>For each one, find the sign of every factor just left and just right.</li></ol>
<p><b>Example.</b> f(x) = (x − 1)/(x²(x + 2)). Nothing cancels, so check x = 0 and x = −2.</p>
<div class="cm-tw"><table><thead><tr><th>Approach</th><th>x − 1</th><th>x²</th><th>x + 2</th><th>f</th></tr></thead><tbody><tr><td>x → 0 (either side)</td><td>−</td><td>+, tiny</td><td>+</td><td>−∞</td></tr><tr><td>x → −2<sup>−</sup></td><td>−</td><td>+</td><td>−, tiny</td><td>∞</td></tr><tr><td>x → −2<sup>+</sup></td><td>−</td><td>+</td><td>+, tiny</td><td>−∞</td></tr></tbody></table></div>
<p>The even power x² gives the same sign on both sides. The odd power flips.</p>
<h2 id="deep-inf-ha">Limits at infinity: keep the biggest terms</h2>
<p>Far out, lower powers stop mattering. At x = 1000, 3x² is 3,000,000 and x is only 1000. Dividing by the highest power <b>in the denominator</b> turns this idea into a proof, because every leftover term has the form c/xⁿ → 0.</p>
{k2}
<h2 id="deep-inf-root">Square roots and the sign at −∞</h2>
<p>To divide a square root by x, move x inside as x². Since √(x²) = |x|, there are two cases: x = √(x²) for x &gt; 0, and x = −√(x²) for x &lt; 0.</p>
<p>lim<sub>x→−∞</sub> √(9x² + 2)/(4x − 1): divide top and bottom by x. For x &lt; 0 the top becomes −√(9 + 2/x²), so the limit is −√9/4 = <b>−3/4</b>. At +∞ it is +3/4.</p>
<h2 id="deep-inf-diff">∞ − ∞ is not 0</h2>
<p>Two quantities can both grow while their difference does anything at all. Rewrite before deciding.</p>
<ul><li><b>Polynomials: factor.</b> lim<sub>x→∞</sub> (x − x²) = lim x(1 − x) = <b>−∞</b>, a large positive times a large negative.</li><li><b>Roots: use the conjugate.</b> lim<sub>x→∞</sub> (√(9x² + x) − 3x) = lim x/(√(9x² + x) + 3x) = lim 1/(√(9 + 1/x) + 3) = <b>1/6</b>.</li></ul>
<h2 id="deep-inf-comp">Limits inside another function</h2>
<p>Find where the inside goes, then follow the outside function there.</p>
<ul><li>e<sup>1/x</sup> as x → 0<sup>+</sup>: 1/x → ∞, so the answer is <b>∞</b>. As x → 0<sup>−</sup>: 1/x → −∞, so the answer is <b>0</b>.</li><li>tan<sup>−1</sup>(1/(x − 2)) as x → 2<sup>+</sup>: the inside → ∞, so the answer is <b>π/2</b>. From the left it is <b>−π/2</b>.</li></ul>
<h2 id="deep-inf-ex">More worked examples</h2>
<p><b>A.</b> All asymptotes of (x² − 9)/(x² − 5x + 6). Factor: (x − 3)(x + 3)/((x − 3)(x − 2)). At x = 3 there is a hole at height 6/1 = 6. <b>Vertical: x = 2. Horizontal: y = 1.</b></p>
<p><b>B.</b> (2eˣ + 1)/(eˣ − 3). At ∞, divide by eˣ: (2 + e<sup>−x</sup>)/(1 − 3e<sup>−x</sup>) → <b>2</b>. At −∞, eˣ → 0, giving <b>−1/3</b>. That makes two horizontal asymptotes.</p>
<p><b>C.</b> lim<sub>x→∞</sub> (4x³ − 1)/(2 − x³) = 4/(−1) = <b>−4</b>.</p>
<p><b>D.</b> lim<sub>x→∞</sub> (ln(3x) − ln(x + 1)) = lim ln(3x/(x + 1)) = <b>ln 3</b>. Combine the logs first.</p>
<p><b>E.</b> A falling object with air drag has speed v(t) = V(1 − e<sup>−gt/V</sup>). As t → ∞ the exponential dies and v → <b>V</b>. The horizontal asymptote is the <i>terminal velocity</i>.</p>
<h2 id="deep-inf-mist">Mistakes to avoid</h2>
<ul><li>Saying a graph can never cross its horizontal asymptote. It can: (sin x)/x crosses y = 0 again and again. The asymptote only describes the far ends.</li><li>Calling every zero of the bottom an asymptote before cancelling.</li><li>Checking only x → ∞. Always do both ends.</li></ul>
'''

# ============ 5. continuity and the IVT ============
s = ''
for i, (nm, t1) in enumerate((('continuous', 'all three conditions hold'), ('removable', 'limit exists, wrong value'), ('jump', 'the sides disagree'), ('infinite', 'the values blow up'))):
    ox = 14 + 162 * i
    p = plot(ox, 36, 146, 130, (0, 4), (0, 4), [], [])
    if i < 2:
        p.curve(lambda x: 1 + x * x / 6, 0, 4)
        if i == 0: p.pt(2, 1 + 4 / 6)
        else: p.s += hole(p.X(2), p.Y(1 + 4 / 6)) + dot(p.X(2), p.Y(3))
    elif i == 2:
        p.curve(lambda x: .8 + x * x / 8, 0, 2).curve(lambda x: 3 - (x - 2) / 3, 2, 4); p.s += hole(p.X(2), p.Y(1.3)) + dot(p.X(2), p.Y(3))
    else:
        g = lambda x: .5 + .35 / abs(x - 2)
        p.curve(g, 0, 1.9, 150).curve(g, 2.1, 4, 150); p.line(2, 0, 2, 4, 'gh')
    s += p.s + tx(ox + 73, 24, nm, 'ti') + tx(ox + 73, 184, t1, 'sm')
m1 = fig(s, 662, 196, 'Four small graphs at the point a: a continuous curve, a hole with a stray dot, a jump, and a vertical asymptote',
         '<b>Figure 1.</b> What can happen at a point a. Only the removable kind can be repaired by changing one value.')
p = plot(50, 20, 330, 250, (0, 6), (0, 6), [(1, 'a'), (5, 'b')], [(1.2, 'f(a)'), (3, 'N'), (5, 'f(b)')])
# cubic-type wiggle with f(1)=1.2, f(5)=5
W = lambda x: 1.2 + 3.8 * (x - 1) / 4 + 1.9 * math.sin(pi * (x - 1) / 2)
p.curve(W, 1, 5, 200).line(0, 3, 6, 3, 'c2')
s = p.s + dot(p.X(1), p.Y(W(1))) + dot(p.X(5), p.Y(W(5)))
roots = []
for k in range(4000):
    a, b = 1 + k / 1000, 1 + (k + 1) / 1000
    if (W(a) - 3) * (W(b) - 3) < 0: roots.append((a + b) / 2)
for r in roots: s += L(p.X(r), p.Y(3), p.X(r), p.Y(0), 'gh') + dot(p.X(r), p.Y(3), 'dt2')
assert len(roots) >= 1, roots
s += tx(410, 74, 'f(a) &lt; N &lt; f(b) and no breaks:', 'ti', 'start') + tx(410, 98, 'the curve must meet y = N at least once', 'sm', 'start') + tx(410, 138, 'Here it does so %s times.' % {1: 'one', 3: 'three'}[len(roots)], 'sm', 'start')
m2 = fig(s, 660, 296, 'A continuous curve from a low point at a to a high point at b crossing a horizontal line at height N',
         '<b>Figure 2.</b> The Intermediate Value Theorem. It promises one crossing or more, and does not say where or how many.')
T['c1:continuity-and-the-intermediate-value-theorem'] = f'''
<h2 id="deep-cont-idea">The idea</h2>
<p>f is continuous at a when the limit and the value agree: <b>{lim('a')}f(x) = f(a)</b>. In practice it means small changes in x cause only small changes in f(x). Temperature through a day is continuous. The cost of parking, which leaps at each full hour, is not.</p>
{m1}
<h2 id="deep-cont-check">How to check a point</h2>
<ol><li>Find f(a), using the formula that includes a.</li><li>Find the left and right limits, each with its own formula.</li><li>All three numbers equal: continuous. If not, name the type from Figure 1.</li></ol>
<p><b>Example.</b> f(x) = (x² + x − 6)/(x − 2) for x ≠ 2, and f(2) = 4. The limit is lim (x + 3) = 5, but f(2) = 4, so the discontinuity is removable. Setting f(2) = 5 repairs it.</p>
<h2 id="deep-cont-where">Where a formula is continuous</h2>
<p>Every function built from the standard ones by arithmetic and composition is continuous on its domain. So "where is it continuous?" usually means "what is its domain?"</p>
<ul><li>ln(4 − x²) needs 4 − x² &gt; 0, so it is continuous on <b>(−2, 2)</b>.</li><li>√x/(x − 9) needs x ≥ 0 and x ≠ 9, so <b>[0, 9) ∪ (9, ∞)</b>.</li></ul>
<p><b>Moving a limit inside.</b> If g(x) → b and f is continuous at b, then lim f(g(x)) = f(b). For example {lim('π')}cos(x + sin x) = cos(π + 0) = <b>−1</b>.</p>
<h2 id="deep-cont-const">Choosing constants to join the pieces</h2>
<p>Find a and b so that f is continuous everywhere: f(x) = 3 for x ≤ −1, ax + b for −1 &lt; x &lt; 2, and −3 for x ≥ 2.</p>
<p>At x = −1: −a + b = 3. At x = 2: 2a + b = −3. Subtract the first from the second: 3a = −6, so <b>a = −2 and b = 1</b>. You get one equation for each boundary.</p>
<h2 id="deep-ivt">The Intermediate Value Theorem</h2>
{m2}
<p><b>Writing a full-credit answer.</b> Show that eˣ = 3 − 2x has a solution.</p>
<ol><li><b>Make it "= 0".</b> Let g(x) = eˣ + 2x − 3.</li><li><b>State continuity.</b> g is a sum of an exponential and a polynomial, so it is continuous everywhere.</li><li><b>Show the sign change.</b> g(0) = −2 &lt; 0 and g(1) = e − 1 ≈ 1.72 &gt; 0.</li><li><b>Conclude.</b> By the IVT, g(c) = 0 for some c in (0, 1).</li></ol>
<p>Step 2 is the one people leave out. Without continuity a sign change proves nothing: 1/x is negative at −1 and positive at 1, but it is never 0.</p>
<h2 id="deep-ivt-bis">Closing in on the root: bisection</h2>
<p>Cut the interval in half and keep the half where the sign changes. For f(x) = x³ + x − 1:</p>
<div class="cm-tw"><table><thead><tr><th>Interval</th><th>Midpoint</th><th>f(midpoint)</th><th>Keep</th></tr></thead><tbody><tr><td>[0, 1]</td><td>0.5</td><td>−0.375</td><td>[0.5, 1]</td></tr><tr><td>[0.5, 1]</td><td>0.75</td><td>0.172</td><td>[0.5, 0.75]</td></tr><tr><td>[0.5, 0.75]</td><td>0.625</td><td>−0.131</td><td>[0.625, 0.75]</td></tr><tr><td>[0.625, 0.75]</td><td>0.6875</td><td>0.012</td><td>[0.625, 0.6875]</td></tr></tbody></table></div>
<p>The root is about 0.682. Each step halves the uncertainty, so ten steps shrink it by a factor of 1024.</p>
<h2 id="deep-cont-ex">More worked examples</h2>
<p><b>A.</b> Classify 1/(1 + e<sup>1/x</sup>) at 0. From the right, e<sup>1/x</sup> → ∞, so f → 0. From the left, e<sup>1/x</sup> → 0, so f → 1. <b>A jump.</b></p>
<p><b>B.</b> Is the greatest integer function continuous from either side at 3? ⟦3⟧ = 3, the right limit is 3 and the left limit is 2. <b>From the right only.</b></p>
<p><b>C.</b> You hike up a trail from 7 AM to 7 PM and come down the same trail the next day, also 7 AM to 7 PM. Show that you pass some spot at the same time on both days. Let d(t) be the height on day one minus the height on day two. d is continuous, negative at 7 AM and positive at 7 PM, so <b>d = 0 at some time</b>.</p>
<p><b>D.</b> f is continuous on [0, 1] with values in [0, 1]. Show f(c) = c for some c. Let g(x) = f(x) − x. Then g(0) ≥ 0 and g(1) ≤ 0. If either is 0 you are done; otherwise <b>the IVT gives g(c) = 0</b>.</p>
'''

# ============ unit page ============
T['c1:01-limits-and-continuity'] = '''
<h2 id="deep-unit">How to study this unit</h2>
<ol><li>Start with graphs. Until you can read one-sided limits from a picture, the algebra is only rules.</li><li>Learn the substitution test. The result (a number, 0/0, or nonzero/0) decides everything that follows.</li><li>Practice the four rewrites: factoring, conjugates, combining fractions, splitting absolute values.</li><li>Do limits at both ends for every rational or root function, and watch the sign at −∞.</li><li>Write out one IVT argument in full, with the word "continuous" in it.</li></ol>
<h2 id="deep-unit-pick">Which method?</h2>
<div class="cm-tw"><table><thead><tr><th>You see</th><th>Do this</th></tr></thead><tbody><tr><td>0/0 with polynomials</td><td>factor and cancel</td></tr><tr><td>0/0 with a root</td><td>conjugate</td></tr><tr><td>nonzero/0</td><td>signs from each side: ±∞</td></tr><tr><td>x → ±∞, a fraction</td><td>divide by the highest power in the bottom</td></tr><tr><td>∞ − ∞</td><td>factor, combine or use the conjugate</td></tr><tr><td>sin(1/x) or cos(1/x) times something small</td><td>squeeze</td></tr><tr><td>a piecewise function or |x|</td><td>one-sided limits</td></tr><tr><td>"show there is a solution"</td><td>IVT with a sign change</td></tr></tbody></table></div>
<h2 id="deep-unit-check">Check yourself</h2>
<p><b>1.</b> lim<sub>x→5</sub> (x² − 25)/(x − 5) &nbsp; <b>2.</b> lim<sub>x→0</sub> (√(x + 1) − 1)/x &nbsp; <b>3.</b> lim<sub>x→∞</sub> (7x² + 1)/(2x² − x) &nbsp; <b>4.</b> lim<sub>x→4<sup>−</sup></sub> x/(x − 4) &nbsp; <b>5.</b> lim<sub>x→0</sub> x² cos(3/x) &nbsp; <b>6.</b> k so that x² + k (x &lt; 1) and 5x (x ≥ 1) join</p>
<p><b>Answers:</b> 10; 1/2; 7/2; −∞; 0; k = 4.</p>
'''

import json
import re
for k, v in T.items():
    assert '`' not in v and '${' not in v
json.dump(T, open('c1u1.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print({k: len(re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', v, flags=re.S).split()) for k, v in T.items()}, roots)
