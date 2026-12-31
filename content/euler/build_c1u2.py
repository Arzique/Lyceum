# builds c1u2.json: long-form "in depth" sections for Euler, Calculus I unit 2 (The Derivative). Run from this folder.
from c1_draw import *

T = {}

# ============ 1. the derivative as a limit ============
p = plot(50, 20, 320, 260, (0, 4), (0, 7), [(1, 'a'), (3, 'a + h')], [])
F = lambda x: .5 * x * x + .6
p.curve(F, 0, 3.55)
A, Q = (1, F(1)), (3, F(3))
p.line(.45, A[1] - .55 * 2, 3.6, A[1] + 2.6 * 2, 'gh').line(0, .1, 4, 4.1, 'c3')
s = p.s + seg(p.X(1), p.Y(A[1]), p.X(3), p.Y(A[1]), SKY, 2) + seg(p.X(3), p.Y(A[1]), p.X(3), p.Y(Q[1]), AMB, 2) + dot(p.X(1), p.Y(A[1])) + dot(p.X(3), p.Y(Q[1]), 'dt2')
s += tx(p.X(1) - 8, p.Y(A[1]) - 9, 'P', 'ti', 'end') + tx(p.X(3) - 10, p.Y(Q[1]) - 6, 'Q', 'ti', 'end') + col(p.X(2.1), p.Y(A[1]) + 17, 'run = h', SKY)
s += tx(400, 58, 'rise = f(a + h) − f(a)', 'tx', 'start') + tx(400, 82, 'run = h', 'tx', 'start') + tx(400, 118, 'dashed secant: slope rise/run', 'tx', 'start')
s += col(400, 150, 'pink tangent: slope f′(a)', PINK, 'start') + tx(400, 186, 'h → 0 slides Q down the curve', 'sm', 'start') + tx(400, 203, 'to P, and the secant turns into', 'sm', 'start') + tx(400, 220, 'the tangent', 'sm', 'start')
f1 = fig(s, 660, 306, 'A curve with points P at a and Q at a plus h, the horizontal run h, the vertical rise, a dashed secant line and a pink tangent line',
         '<b>Figure 1.</b> Every piece of the definition is a length in this picture. The derivative is the slope that the secants approach.')
s = ''
for i, r in enumerate((1, .25, .05)):
    ox = 25 + 215 * i
    p = plot(ox, 36, 180, 150, (1 - r, 1 + r), (1 - 2 * r, 1 + 2 * r), [], [])
    p.curve(lambda x: x * x, 1 - r, math.sqrt(1 + 2 * r), 160).line(1 - r, 1 - 2 * r, 1 + r, 1 + 2 * r, 'gh').pt(1, 1, 'dt2')
    s += p.s + tx(ox + 90, 24, ('window ±1', 'window ±0.25', 'window ±0.05')[i], 'ti') + tx(ox + 90, 206, ('clearly a curve', 'nearly straight', 'same as the line of slope 2')[i], 'sm')
f2 = fig(s, 660, 218, 'Three zooms on the parabola y equals x squared at the point 1, 1; at the closest zoom the curve matches its dashed tangent line',
         '<b>Figure 2.</b> Zoom in on y = x² at (1, 1). A curve with a derivative looks like its tangent line up close. That is what "the slope at a point" means.')
T['c1:the-derivative-as-a-limit'] = f'''
<h2 id="deep-dl-pic">The definition in one picture</h2>
{f1}
<h2 id="deep-dl-zoom">What the number tells you</h2>
{f2}
<h2 id="deep-dl-steps">The four steps</h2>
<ol><li><b>Write f(a + h).</b> Replace every x by (a + h), in parentheses.</li><li><b>Subtract f(a).</b> Put all of f(a) in parentheses too. The terms without h must cancel.</li><li><b>Divide by h</b> and simplify until the h in the denominator is gone.</li><li><b>Let h → 0.</b></li></ol>
<p>Step 2 is a built-in check. If a term without h is still there after subtracting, something went wrong in step 1.</p>
<p><b>Example.</b> f(x) = 2x² − 3x + 1.</p>
<p>1. f(a + h) = 2(a² + 2ah + h²) − 3a − 3h + 1<br>2. f(a + h) − f(a) = 4ah + 2h² − 3h<br>3. Divide by h: 4a + 2h − 3<br>4. h → 0: <b>f′(a) = 4a − 3</b></p>
<p>At a = 2 the slope is 5 and f(2) = 3, so the tangent line is y − 3 = 5(x − 2), or <b>y = 5x − 7</b>.</p>
<h2 id="deep-dl-alg">The algebra for each kind of function</h2>
<p><b>Fractions: use one denominator.</b> For f(x) = x/(x + 1):</p>
<p>f(a + h) − f(a) = ((a + h)(a + 1) − a(a + h + 1))/((a + h + 1)(a + 1)) = h/((a + h + 1)(a + 1))</p>
<p>Divide by h and let h → 0: <b>f′(a) = 1/(a + 1)²</b>.</p>
<p><b>Roots: use the conjugate.</b> For f(x) = √(2x + 1) at a = 4:</p>
<p>(√(9 + 2h) − 3)/h = ((9 + 2h) − 9)/(h(√(9 + 2h) + 3)) = 2/(√(9 + 2h) + 3) → <b>1/3</b></p>
<p><b>The x → a form can be shorter.</b> For f(x) = x³: (x³ − a³)/(x − a) = x² + ax + a² → <b>3a²</b>. The factoring replaces the expansion of (a + h)³.</p>
<h2 id="deep-dl-ex">More worked examples</h2>
<p><b>A. Velocity.</b> A ball has height s = 40t − 16t² feet. At t = 1 the quotient is (40(1 + h) − 16(1 + h)² − 24)/h = 8 − 16h, so the velocity is <b>8 ft/s</b>, still upward.</p>
<p><b>B. Name f and a.</b> {limh()}(cos(π + h) + 1)/h is f′(π) for f = cos, since cos π = −1. {lim('5')}(2ˣ − 32)/(x − 5) is f′(5) for f(x) = 2ˣ.</p>
<p><b>C. Tangents through an outside point.</b> Which tangent lines to y = x² pass through (0, −4)? The tangent at (a, a²) is y = 2ax − a². Putting in (0, −4) gives a² = 4, so a = ±2 and the lines are <b>y = 4x − 4 and y = −4x − 4</b>. Note that (0, −4) is not on the curve, so you may not use it as the point of tangency.</p>
<p><b>D. Working backwards.</b> The tangent to y = f(x) at x = 3 is y = 2x + 1. Then f(3) is the height of the line there, <b>7</b>, and f′(3) is its slope, <b>2</b>.</p>
'''

# ============ 2. the derivative as a function ============
f = lambda x: (x ** 3 - 3 * x) / 2
g = lambda x: (3 * x * x - 3) / 2
p1 = plot(60, 34, 300, 170, (-2.2, 2.2), (-2.5, 2.5), [], ints(-2, 2))
p1.curve(f, -2.2, 2.2)
p2 = plot(60, 232, 300, 170, (-2.2, 2.2), (-2.5, 5), ints(-2, 2), ints(-2, 4, 2))
p2.curve(g, -2.08, 2.08, 120, 'c2')
s = p1.s + p2.s
for v in (-1, 1):
    s += L(p1.X(v), 34, p1.X(v), 402, 'gh') + dot(p1.X(v), p1.Y(f(v))) + dot(p2.X(v), p2.Y(0), 'dt2')
    s += seg(p1.X(v) - 26, p1.Y(f(v)), p1.X(v) + 26, p1.Y(f(v)), PINK, 2)
s += tx(66, 26, 'y = f(x)', 'ti', 'start') + tx(66, 226, 'y = f′(x)', 'ti', 'start')
for y, a, b in ((60, 'left of −1', 'f rises: f′ &gt; 0'), (120, 'at x = −1', 'f is level: f′ = 0'), (180, 'between −1 and 1', 'f falls: f′ &lt; 0'), (240, 'at x = 0', 'f falls fastest: f′ is lowest'), (300, 'at x = 1', 'f is level: f′ = 0'), (360, 'right of 1', 'f rises: f′ &gt; 0')):
    s += tx(390, y, a, 'ti', 'start') + tx(390, y + 19, b, 'tx', 'start')
g1 = fig(s, 660, 426, 'The graph of f above the graph of its derivative, with dashed vertical lines joining the level points of f to the zeros of f prime',
         '<b>Figure 1.</b> The <i>slope</i> of the top graph is the <i>height</i> of the bottom graph. Read straight down.')
s = ''
p1 = plot(40, 36, 260, 170, (0, 6), (0, 4), ints(0, 6), ints(0, 4))
p1.line(0, 1, 2, 3, 'c1').line(2, 3, 4, 3, 'c1').line(4, 3, 6, 0, 'c1')
p2 = plot(370, 36, 260, 170, (0, 6), (-2, 2), ints(0, 6), ints(-2, 2))
p2.line(0, 1, 2, 1, 'c2').line(2, 0, 4, 0, 'c2').line(4, -1.5, 6, -1.5, 'c2')
s = p1.s + p2.s + tx(170, 24, 'f: straight pieces', 'ti') + tx(500, 24, 'f′: one height per piece', 'ti')
for x, y in ((2, 1), (2, 0), (4, 0), (4, -1.5)): s += hole(p2.X(x), p2.Y(y), AMB)
s += tx(p1.X(1.05), p1.Y(2.4), 'slope 1', 'sm', 'end') + tx(p1.X(3), p1.Y(3) - 9, 'slope 0', 'sm') + tx(p1.X(4.1), p1.Y(1.6), 'slope −1.5', 'sm')
g2 = fig(s, 660, 232, 'On the left a graph made of three straight pieces with corners at 2 and 4; on the right its derivative, three horizontal pieces with open circles at 2 and 4',
         '<b>Figure 2.</b> Corners of f become gaps in f′. The open circles at 2 and 4 say f′ has no value there.')
p = plot(50, 20, 330, 250, (-2.2, 2.2), (-3, 5), ints(-2, 2), ints(-3, 5, 2))
p.curve(lambda x: x ** 3 - 2 * x, -2.2, 2.2, 160).curve(lambda x: 3 * x * x - 2, -1.53, 1.53, 160, 'c2').curve(lambda x: x ** 4 / 4 - x * x, -2.2, 2.2, 160, 'c3')
s = p.s + col(410, 56, 'Which is f, f′ and f″?', '#a78bfa', 'start', 13) + col(410, 90, 'pink is level at −1.41, 0, 1.41;', PINK, 'start') + tx(410, 109, 'teal is zero there: teal = pink′', 'tx', 'start') + col(410, 144, 'teal is level at ±0.82;', TEAL, 'start') + tx(410, 163, 'yellow is zero there: yellow = teal′', 'tx', 'start') + tx(410, 200, 'So f is pink, f′ is teal', 'ti', 'start') + tx(410, 220, 'and f″ is yellow.', 'ti', 'start')
g3 = fig(s, 660, 296, 'Three curves on one set of axes: a W-shaped quartic in pink, a cubic in teal and a parabola in yellow',
         '<b>Figure 3.</b> Sorting three curves. Find where one curve is level, then ask which other curve is zero at the same x-values.')
T['c1:the-derivative-as-a-function'] = f'''
<h2 id="deep-df-idea">One slope for each x</h2>
<p>At each x the curve has a slope. Record that slope as a height above x and you have drawn a second graph, the graph of f′.</p>
{g1}
<p>The heights of f do not matter. Moving f up by 10 changes no slope, so f′ stays exactly the same.</p>
<h2 id="deep-df-sketch">How to sketch f′ from f</h2>
<ol><li>Mark the x-values where f is level. Put a zero of f′ below each one.</li><li>Between the zeros, write + where f rises and − where f falls.</li><li>Find where f is steepest. There f′ is farthest from 0.</li><li>Leave an open circle wherever f has a corner or a break.</li><li>For actual numbers, draw a tangent line and count rise over run on the grid.</li></ol>
{g2}
<h2 id="deep-df-three">Telling f, f′ and f″ apart</h2>
{g3}
<h2 id="deep-df-def">Finding a formula for f′</h2>
<p>Use the four steps of the last topic with x in place of a. During the limit x stays fixed and only h moves.</p>
<p><b>f(x) = 1/x².</b> f(x + h) − f(x) = (x² − (x + h)²)/(x²(x + h)²) = −h(2x + h)/(x²(x + h)²). Divide by h and let h → 0:</p>
{eq('<b>f′(x) = −2x/x⁴ = −2/x³</b>')}
<p>Check it against the graph: 1/x² rises for x &lt; 0, where −2/x³ is positive, and falls for x &gt; 0, where it is negative.</p>
<h2 id="deep-df-table">When you only have numbers</h2>
{table([['x', '0', '1', '2', '3', '4'], ['f(x)', '5', '9', '11', '11', '8']])}
<p>Use the two neighbors: f′(1) ≈ (11 − 5)/2 = <b>3</b>, f′(2) ≈ (11 − 9)/2 = <b>1</b>, f′(3) ≈ (8 − 11)/2 = <b>−1.5</b>. At the ends only one side is available: f′(0) ≈ 9 − 5 = <b>4</b> and f′(4) ≈ 8 − 11 = <b>−3</b>.</p>
<h2 id="deep-df-ex">More worked examples</h2>
<p><b>A.</b> In Figure 2 find f′(1), f′(3), f′(5) and f′(4). <b>1, 0, −1.5, and no value</b> (a corner).</p>
<p><b>B.</b> f is a parabola with vertex (3, −1) that opens downward. f′ is a <b>line with negative slope crossing the axis at x = 3</b>. The −1 plays no part.</p>
<p><b>C.</b> f is even, such as x² or cos x. Its left half mirrors its right half, so the slopes are opposite: <b>f′ is odd</b>. In the same way the derivative of an odd function is even.</p>
<p><b>D.</b> f(x) = √(x − 2) has domain [2, ∞). Its derivative 1/(2√(x − 2)) has domain <b>(2, ∞)</b>, because the tangent at x = 2 is vertical.</p>
'''

# ============ 3. differentiability and continuity ============
s = ''
sgn = lambda x: (x > 0) - (x < 0)

for i, (nm, fn, c1, c2) in enumerate((('corner', lambda x: .4 + abs(x) * (1.5 if x > 0 else .7), 'two different slopes', '|x|'), ('cusp', lambda x: .4 + 2.2 * abs(x) ** (2 / 3) / 1.6, 'slopes −∞ and +∞', 'x^(2/3)'), ('vertical tangent', lambda x: 2 + 1.4 * sgn(x) * abs(x) ** (1 / 3), 'slope +∞ on both sides', '∛x'), ('break', None, 'not even continuous', '⟦x⟧'))):
    ox = 14 + 162 * i
    p = plot(ox, 36, 146, 130, (-1.6, 1.6), (0, 4), [], [])
    if fn:
        p.curve(fn, -1.6, 1.6, 320); p.pt(0, fn(0), 'dt2')
    else:
        p.curve(lambda x: 1 + x / 4, -1.6, 0).curve(lambda x: 2.6 + x / 4, 0, 1.6); p.s += hole(p.X(0), p.Y(1)) + dot(p.X(0), p.Y(2.6), 'dt2')
    s += p.s + tx(ox + 73, 24, nm, 'ti') + tx(ox + 73, 184, c1, 'sm') + tx(ox + 73, 200, 'like ' + c2, 'sm')
h1 = fig(s, 662, 212, 'Four small graphs: a corner, a cusp, a vertical tangent and a jump', '<b>Figure 1.</b> The four ways to have no derivative at a point. In the first three the curve is still unbroken.')
s = ''
for i, (nm, fn) in enumerate((('y = |x|, any zoom', abs), ('y = x², zoomed in', lambda x: x * x * .12))):
    ox = 60 + 310 * i
    p = plot(ox, 36, 230, 130, (-1, 1), (-.3, 1), [], [])
    p.curve(fn, -1, 1, 200); p.pt(0, 0, 'dt2')
    s += p.s + tx(ox + 115, 24, nm, 'ti') + tx(ox + 115, 186, ('the corner never goes away', 'flattens into its tangent line')[i], 'sm')
h2 = fig(s, 660, 198, 'The graph of absolute value keeps its corner under zoom, while the parabola becomes flat', '<b>Figure 2.</b> The zoom test. Differentiable at a means that the graph straightens out as you zoom in on a.')
T['c1:differentiability-and-continuity'] = f'''
<h2 id="deep-dc-see">What it looks like when f′ does not exist</h2>
{h1}
{h2}
<h2 id="deep-dc-proof">The proof, line by line</h2>
<p>Suppose f′(a) exists. For x ≠ a, multiply and divide by x − a:</p>
{eq('f(x) − f(a) = ((f(x) − f(a))/(x − a)) · (x − a)')}
<p>As x → a the first factor goes to f′(a), a number, and the second goes to 0. By the product law f(x) − f(a) → f′(a) · 0 = 0, so f(x) → f(a). That is continuity at a.</p>
<p>The step needs f′(a) to be a <b>finite number</b>. That is why a vertical tangent does not count as having a derivative.</p>
<h2 id="deep-dc-one">Checking a point with one-sided slopes</h2>
<p>When a formula changes at a, or has an absolute value there, compute the quotient (f(a + h) − f(a))/h twice, once for h &lt; 0 and once for h &gt; 0.</p>
<p><b>f(x) = |x² − 4| at x = 2.</b> f(2) = 0, and (2 + h)² − 4 = h(4 + h). For h &gt; 0 this is positive and the quotient is 4 + h → 4. For h &lt; 0 it is negative, so the absolute value flips it and the quotient is −(4 + h) → −4. The slopes differ: <b>a corner</b>, and no derivative at 2.</p>
<p><b>f(x) = x|x| at x = 0.</b> The quotient is h|h|/h = |h| → 0 from both sides, so <b>f′(0) = 0</b>. An absolute value does not always make a corner.</p>
<h2 id="deep-dc-join">Joining two pieces smoothly</h2>
<p>Find a and b so that f(x) = ax² + b for x &lt; 2 and f(x) = 8x − 5 for x ≥ 2 is differentiable at 2.</p>
<ol><li><b>Heights match:</b> 4a + b = 8(2) − 5 = 11.</li><li><b>Slopes match:</b> the slope of ax² is 2ax, so 4a = 8.</li></ol>
<p>So <b>a = 2 and b = 3</b>. Road and roller-coaster designers solve this same problem. If only the heights match, riders feel a jolt.</p>
<h2 id="deep-dc-wild">Two famous examples</h2>
<p>Both are 0 at x = 0 and both oscillate infinitely often near 0.</p>
<ul><li><b>x sin(1/x)</b> is continuous at 0 by the squeeze theorem. But its quotient is sin(1/h), which never settles, so there is <b>no derivative</b>. It is not a corner either.</li><li><b>x² sin(1/x)</b> has quotient h sin(1/h) → 0, so <b>f′(0) = 0</b>. The extra factor of x tames the wiggle.</li></ul>
<h2 id="deep-dc-ex">More worked examples</h2>
<p><b>A.</b> Where is |x − 1| + |x + 2| not differentiable? At <b>x = 1 and x = −2</b>, where each absolute value has its corner.</p>
<p><b>B.</b> Where is ∛(x − 1) not differentiable? At <b>x = 1</b>, a vertical tangent. The function is continuous there.</p>
<p><b>C.</b> You know that f′(3) = 5. Find {lim('3')}f(x) if f(3) = 2. Differentiable means continuous, so the limit is <b>2</b>.</p>
<p><b>D.</b> True or false: if f is not differentiable at a, then f is not continuous at a. <b>False</b>; |x| at 0.</p>
'''

# ============ 4. interpreting the derivative ============
p = plot(60, 20, 320, 250, (0, 30), (20, 100), ints(0, 30, 5), ints(20, 100, 20))
C = lambda t: 20 + 70 * math.exp(-.05 * t)
m = -3.5 * math.exp(-.5)
p.curve(C, 0, 30).line(0, C(10) - 10 * m, 24, C(10) + 14 * m, 'c3').pt(10, C(10), 'dt2')
s = p.s + tx(220, 304, 'minutes', 'sm') + tx(66, 14, 'temperature T (°C)', 'sm', 'start')
s += tx(410, 58, 'T(10) ≈ 62.5 °C', 'ti', 'start') + tx(410, 78, 'the height: how hot it is', 'sm', 'start') + col(410, 118, 'T′(10) ≈ −2.1 °C per minute', PINK, 'start') + tx(410, 138, 'the slope: how fast it cools', 'sm', 'start') + tx(410, 178, 'The curve flattens out: the', 'sm', 'start') + tx(410, 195, 'coffee cools more slowly as it', 'sm', 'start') + tx(410, 212, 'nears room temperature.', 'sm', 'start')
k1 = fig(s, 660, 314, 'A cooling curve falling from 90 degrees toward 20 degrees with its tangent line at 10 minutes', '<b>Figure 1.</b> A cup of coffee. The value and the derivative answer different questions, and they have different units.')
p = plot(50, 20, 320, 240, (0, 4), (0, 6), [(1, 'a − h'), (2, 'a'), (3, 'a + h')], [])
W = lambda x: 5.2 - 4.4 * math.exp(-.62 * x)
dW = 4.4 * .62 * math.exp(-1.24)
p.curve(W, 0, 4)
def through(x1, x2, c, ext, dash=''):
    mm = (W(x2) - W(x1)) / (x2 - x1)
    a, b = x1 - ext, x2 + ext
    return seg(p.X(a), p.Y(W(x1) - ext * mm), p.X(b), p.Y(W(x2) + ext * mm), c, 2, dash)
s = p.s + through(1, 3, AMB, .5) + through(2, 3, SKY, .7, '6 4') + through(1, 2, SKY, .7, '6 4') + seg(p.X(.9), p.Y(W(2) - 1.1 * dW), p.X(3.1), p.Y(W(2) + 1.1 * dW), PINK, 2.4)
for x in (1, 2, 3): s += dot(p.X(x), p.Y(W(x)))
s += col(400, 62, 'true tangent at a', PINK, 'start') + col(400, 96, 'centered: from a − h to a + h', AMB, 'start') + tx(400, 115, 'almost parallel to the tangent', 'sm', 'start') + col(400, 150, 'one-sided: from a to a neighbor', SKY, 'start') + tx(400, 169, 'one is too steep, one too flat', 'sm', 'start')
k2 = fig(s, 660, 286, 'A curve with its tangent at a, a centered secant nearly parallel to it, and two one-sided secants', '<b>Figure 2.</b> Why the centered estimate wins. It is the average of the two one-sided slopes, and their errors mostly cancel.')
T['c1:interpreting-the-derivative'] = f'''
<h2 id="deep-id-two">Value and rate are different facts</h2>
{k1}
<p>A sentence that explains a derivative answers four questions: <b>when</b> (or where), <b>what</b> is changing, <b>which way</b>, and <b>how fast with units</b>. For the coffee: "Ten minutes after pouring, the temperature is falling at about 2.1 °C per minute."</p>
<p>Two wordings to avoid. "The temperature fell 2.1 °C in 10 minutes" describes a total change. "The temperature is −2.1" confuses the rate with the value.</p>
<h2 id="deep-id-pred">Using a rate to predict</h2>
<p>For a small change Δx the curve stays close to its tangent line, so</p>
{eq('<b>f(a + Δx) ≈ f(a) + f′(a) · Δx</b>')}
<p>A town has P(4) = 120 thousand people and P′(4) = −3 thousand per year. Half a year later it has about 120 + (−3)(0.5) = <b>118.5 thousand</b>. The farther you go, the worse this gets, because the rate itself changes.</p>
<h2 id="deep-id-est">Estimating a rate from data</h2>
{table([['t (min)', '0', '5', '10', '15', '20'], ['V (liters)', '600', '510', '440', '390', '360']])}
<p>How fast is the tank draining at t = 10? From the left: (440 − 510)/5 = −14. From the right: (390 − 440)/5 = −10. Centered: (390 − 510)/10 = <b>−12 L/min</b>, exactly their average.</p>
{k2}
<h2 id="deep-id-marg">Marginal cost, checked</h2>
<p>C(x) = 500 + 10x + 0.02x² dollars, so C′(x) = 10 + 0.04x and C′(100) = <b>$14 per item</b>. The true cost of item 101 is C(101) − C(100) = 10 + 0.02(101² − 100²) = $14.02. The derivative gets within 2 cents with much less work.</p>
<p>The average cost per item, C(100)/100 = $17, is a different number. It spreads the fixed $500 over all items. The marginal cost ignores what is already spent.</p>
<h2 id="deep-id-sign">Reading signs in context</h2>
{table([['Quantity', 'Derivative', 'Meaning'], ['height of a ball', 'negative', 'it is coming down; its speed is the absolute value'], ['tire tread depth, by miles', 'negative', 'the tread is wearing away'], ['fuel used, by miles', 'positive', 'always: you cannot un-burn fuel'], ['time to finish a job, by number of workers', 'negative', 'more workers, less time']])}
<h2 id="deep-id-ex">More worked examples</h2>
<p><b>A.</b> H(d) is the water pressure in kPa at depth d meters, and H′(20) = 9.8. <b>At 20 m, pressure rises by about 9.8 kPa for each additional meter of depth.</b></p>
<p><b>B.</b> f(v) is fuel economy in miles per gallon at v mph, and f′(60) = −0.3. <b>At 60 mph, each additional mph costs about 0.3 mpg.</b> The units of f′ are mpg per mph.</p>
<p><b>C.</b> A dose of D mg lowers a fever by T(D) degrees. T′(200) = 0.004 and T′(600) = 0.0005, in °C per mg. Extra medicine helps much less at 600 mg: <b>the rate is one eighth as large.</b></p>
<p><b>D.</b> g(8) = 50 and g′(8) = 6. Estimate g(8.2) and g(7.5). 50 + 6(0.2) = <b>51.2</b>, and 50 + 6(−0.5) = <b>47</b>.</p>
'''

# ============ 5. higher-order derivatives ============
S = lambda t: t ** 3 - 6 * t * t + 9 * t
V = lambda t: 3 * t * t - 12 * t + 9
A_ = lambda t: 6 * t - 12
s = ''
bands = ((0, 1, 'slowing', PINK), (1, 2, 'speeding up', TEAL), (2, 3, 'slowing', PINK), (3, 4, 'speeding up', TEAL))
for i, (nm, fn, yr, tk, cls) in enumerate((('position s = t³ − 6t² + 9t', S, (-1, 5), ints(0, 4, 2), 'c1'), ('velocity v = 3(t − 1)(t − 3)', V, (-4, 10), ints(-3, 9, 3), 'c2'), ('acceleration a = 6t − 12', A_, (-13, 13), ints(-12, 12, 6), 'c3'))):
    oy = 34 + 142 * i
    p = plot(60, oy, 400, 104, (0, 4), yr, ints(0, 4), tk)
    for a, b, _, c in bands: s += '<rect x="%.1f" y="%d" width="%.1f" height="104" style="fill:%s;opacity:.09"/>' % (p.X(a), oy, p.X(b) - p.X(a), c)
    p.curve(fn, 0, 4, 200, cls); s += p.s + tx(64, oy - 8, nm, 'ti', 'start')
for a, b, n, c in bands: s += col(60 + 100 * (a + .5), 462, n, c, 'middle', 12)
s += tx(480, 62, 'turns around at', 'tx', 'start') + tx(480, 80, 't = 1 and t = 3', 'tx', 'start') + tx(480, 204, 'zero where s is level;', 'tx', 'start') + tx(480, 222, 'negative = moving back', 'tx', 'start') + tx(480, 346, 'zero where v is lowest', 'tx', 'start')
s += tx(480, 440, 'v and a with the same sign:', 'sm', 'start') + tx(480, 456, 'speeding up', 'sm', 'start')
q1 = fig(s, 660, 474, 'Position, velocity and acceleration graphs stacked over the same time axis from 0 to 4, with shaded bands where the particle speeds up or slows down',
         '<b>Figure 1.</b> Each graph is the slope of the one above it.')
s = ''
for i, (nm, fn, c) in enumerate((('f′ &gt; 0, f″ &gt; 0', lambda x: .3 + 3.2 * x * x, 'rising, faster and faster'), ('f′ &gt; 0, f″ &lt; 0', lambda x: .3 + 3.2 * (1 - (1 - x) ** 2), 'rising, but leveling off'), ('f′ &lt; 0, f″ &gt; 0', lambda x: .3 + 3.2 * (1 - x) ** 2, 'falling, but leveling off'), ('f′ &lt; 0, f″ &lt; 0', lambda x: .3 + 3.2 * (1 - x * x), 'falling, faster and faster'))):
    ox = 14 + 162 * i
    p = plot(ox, 36, 146, 120, (0, 1), (0, 4), [], []); p.curve(fn, 0, 1, 80, 'c1' if i < 2 else 'c3')
    s += p.s + tx(ox + 73, 24, nm, 'ti') + tx(ox + 73, 174, c, 'sm')
q2 = fig(s, 662, 186, 'Four small curves, one for each combination of signs of the first and second derivative', '<b>Figure 2.</b> f′ gives the direction. f″ gives the bend: up like a cup when positive, down like a cap when negative.')
T['c1:higher-order-derivatives'] = f'''
<h2 id="deep-ho-mot">Position, velocity, acceleration</h2>
{q1}
<p><b>Speeding up is not the same as a &gt; 0.</b> Speed is |v|. It grows when v and a have the <b>same sign</b> and shrinks when the signs differ. Between t = 1 and t = 2 both are negative, so the particle is moving backward and speeding up.</p>
<p>At t = 2: v = −3, a = 0. The particle is moving at 3 units per second even though its acceleration is 0 at that instant.</p>
<h2 id="deep-ho-bend">Four shapes to recognize</h2>
{q2}
<p>News reports use these all the time. "Prices are still rising, but more slowly" says f′ &gt; 0 and f″ &lt; 0. "The decline is slowing" says f′ &lt; 0 and f″ &gt; 0.</p>
<h2 id="deep-ho-def">Computing f″ from the definition</h2>
<p>Apply the limit to f′ instead of f. For f(x) = x³ − 2x we have f′(x) = 3x² − 2, so</p>
<p>f″(x) = {limh()}(3(x + h)² − 2 − 3x² + 2)/h = lim (6x + 3h) = <b>6x</b>.</p>
<p><b>From a table</b> with equal steps h, use the change in the slopes: f″(a) ≈ (f(a + h) − 2f(a) + f(a − h))/h². With volumes 510, 440 and 390 L at 5-minute steps, V″ ≈ (390 − 880 + 510)/25 = <b>0.8 L/min²</b>. The tank is draining, but the drain is slowing.</p>
<h2 id="deep-ho-pat">Finding the nth derivative</h2>
<p>Take three or four derivatives, <b>do not multiply the numbers out</b>, and look for the pattern.</p>
<p><b>f(x) = 1/x:</b> −1/x², then 2/x³, then −(3·2)/x⁴, then (4·3·2)/x⁵. The sign alternates, the number is n!, and the power is n + 1:</p>
{eq('<b>f<sup>(n)</sup>(x) = (−1)ⁿ n!/x<sup>n+1</sup></b>')}
<p><b>f(x) = xeˣ:</b> (x + 1)eˣ, then (x + 2)eˣ, then (x + 3)eˣ. So <b>f<sup>(n)</sup>(x) = (x + n)eˣ</b>. (This uses the product rule from the next unit.)</p>
<h2 id="deep-ho-ex">More worked examples</h2>
<p><b>A.</b> The 27th derivative of cos x. The pattern repeats every 4, and 27 = 4·6 + 3, so it equals the third derivative: cos → −sin → −cos → <b>sin x</b>.</p>
<p><b>B.</b> Find a quadratic P with P(2) = 5, P′(2) = 3 and P″(2) = 2. Let P = ax² + bx + c. P″ = 2a = 2 gives a = 1. P′(2) = 4 + b = 3 gives b = −1. P(2) = 4 − 2 + c = 5 gives c = 3. <b>P = x² − x + 3.</b></p>
<p><b>C.</b> f(x) = x|x| has f′(x) = 2|x|. Then f″ = 2 for x &gt; 0 and −2 for x &lt; 0, and <b>f″(0) does not exist</b>. A function can have one derivative at a point and not a second.</p>
<p><b>D.</b> A car's position is s = 2t³ − 15t² + 24t. v = 6t² − 30t + 24 = 6(t − 1)(t − 4) and a = 12t − 30. It stops at t = 1 and t = 4. At those times a = <b>−18 and 18</b>.</p>
'''

# ============ unit page ============
T['c1:02-the-derivative'] = '''
<h2 id="deep-unit">How to study this unit</h2>
<ol><li>Draw the secant picture from memory and label h, f(a + h) − f(a) and the slope.</li><li>Do the four-step limit for one polynomial, one fraction and one root until each takes under three minutes.</li><li>Cover the bottom half of a graph pair and sketch f′ from f. Then try it the other way around.</li><li>For every derivative in a word problem, write one full sentence with units.</li></ol>
<h2 id="deep-unit-pick">What is the question asking?</h2>
<div class="cm-tw"><table><thead><tr><th>You see</th><th>Do this</th></tr></thead><tbody><tr><td>"use the definition"</td><td>the four steps, with the limit written on every line</td></tr><tr><td>a limit shaped like (f(a + h) − f(a))/h</td><td>name f and a, then find f′(a)</td></tr><tr><td>"tangent line at x = a"</td><td>point (a, f(a)), slope f′(a)</td></tr><tr><td>"tangent through" a point off the curve</td><td>let the point of tangency be (a, f(a)) and solve for a</td></tr><tr><td>"differentiable at the boundary"</td><td>match heights, then slopes</td></tr><tr><td>"what does f′(a) = k mean"</td><td>a sentence with units</td></tr><tr><td>a table of values</td><td>centered difference</td></tr><tr><td>"speeding up or slowing down"</td><td>compare the signs of v and a</td></tr></tbody></table></div>
<h2 id="deep-unit-check">Check yourself</h2>
<p><b>1.</b> f(x) = 5x − x², find f′(x) from the definition. &nbsp; <b>2.</b> Tangent line to that curve at x = 1. &nbsp; <b>3.</b> lim<sub>h→0</sub> (√(16 + h) − 4)/h &nbsp; <b>4.</b> Is |x − 5| differentiable at 5? &nbsp; <b>5.</b> W(t) is weight in kg after t weeks and W′(6) = −0.4. Explain. &nbsp; <b>6.</b> s = t² − 6t. When is v = 0, and is the particle speeding up at t = 4?</p>
<p><b>Answers:</b> 5 − 2x; y = 3x + 1; 1/8; no, a corner; six weeks in, weight is dropping about 0.4 kg per week; t = 3, and yes (v = 2, a = 2).</p>
'''
write('c1u2.json', T)
