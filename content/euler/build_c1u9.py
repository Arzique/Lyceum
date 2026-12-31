# builds c1u9.json: long-form "in depth" sections for Euler, Calculus I unit 9 (Optimization and Antiderivatives). Run from this folder.
from c1_fig import *

T = {}
r_ = 10 / (4 + pi)   # best radius of the arched window
# ============ 1. setting up ============
s = tx(110, 26, 'poster', 'ti') + rect(50, 44, 120, 168, FS, SKY) + rect(67, 70, 86, 116, FT, TEAL)
s += tx(110, 124, 'printed', 'tx') + tx(110, 142, '150 cm²', 'tx') + tx(110, 180, 'w', 'ti') + tx(145, 116, 'h', 'ti') + tx(110, 62, '3', 'sm') + tx(110, 204, '3', 'sm') + tx(58, 132, '2', 'sm') + tx(161, 132, '2', 'sm')
s += tx(330, 26, 'cylinder in a cone', 'ti') + poly([(330, 44), (246, 212), (414, 212)], FS, SKY) + rect(274, 156, 112, 56, FT, TEAL, 2) + ell(330, 212, 84, 9, 'none', SKY)
s += seg(330, 44, 330, 212, GRY, 1.3, '4 3') + seg(330, 212, 386, 212, PINK, 2.4) + tx(358, 206, 'r', 'ti') + tx(379, 184, 'h', 'ti', 'end') + tx(322, 110, '12', 'tx', 'end') + tx(330, 238, 'base radius 6', 'tx')
s += tx(550, 26, 'arched window', 'ti') + '<path d="M494 212 L494 128 A56 56 0 0 1 606 128 L606 212 Z" style="fill:%s;stroke:%s;stroke-width:2"/>' % (FT, TEAL) + seg(494, 128, 606, 128, GRY, 1.3, '4 3') + seg(550, 128, 606, 128, PINK, 2.4)
s += tx(578, 122, 'r', 'ti') + tx(616, 174, 'h', 'ti', 'start') + tx(550, 204, '2r', 'ti') + tx(550, 238, 'frame 10 m in all', 'tx')
a1 = fig(s, 660, 252, 'Three labelled drawings: a poster with margins, a cylinder standing inside a cone, and a window with a half-circle top',
         '<b>Figure 1.</b> Label the drawing before you write anything. Every length in your equations should be visible in it.')
s = rect(40, 60, 580, 90, FS) + seg(40, 60, 620, 60, GRY, 2) + seg(40, 150, 620, 150, GRY, 2) + tx(560, 110, 'water', 'tx')
s += seg(80, 60, 260, 150, SKY, 3.2) + seg(260, 150, 600, 150, AMB, 4) + seg(80, 60, 80, 150, GRY, 1.4, '4 3') + dot(80, 60, 'dt2', 5) + dot(600, 150, 'dt2', 5) + dot(260, 150)
s += tx(80, 48, 'island', 'tx') + tx(600, 172, 'town', 'tx') + tx(70, 110, '300 m', 'tx', 'end') + tx(170, 172, 'x', 'ti') + tx(430, 172, '1000 − x', 'ti') + col(196, 96, '√(300² + x²) at $5 per m', SKY, 'start') + col(430, 194, '$3 per m on land', AMB)
a2 = fig(s, 660, 208, 'A cable from an island crosses 300 meters of water to a point x meters along the shore, then runs along the shore to a town 1000 meters away',
         '<b>Figure 2.</b> Where should the cable come ashore? One unknown, x, fixes the whole route.')
T['c1:setting-up-an-optimization-problem'] = f'''
<h2 id="deep-so-pic">Draw, label, then write</h2>
{a1}
<p>These three problems are set up below and solved in {link('solving-optimization-problems', 'the next topic')}.</p>
<p><b>Poster.</b> The printed part is 150 cm². Margins are 3 cm at top and bottom and 2 cm at the sides. Use the least paper.</p>
<ul><li>Objective: A = (w + 4)(h + 6)</li><li>Constraint: wh = 150, so h = 150/w</li><li>One variable: A(w) = (w + 4)(150/w + 6) = 174 + 6w + 600/w, for w &gt; 0</li></ul>
<p><b>Cylinder in a cone.</b> The cone has base radius 6 and height 12. Find the largest cylinder.</p>
<ul><li>Objective: V = πr²h</li><li>Constraint, from similar triangles: (12 − h)/r = 12/6, so h = 12 − 2r</li><li>One variable: V(r) = π(12r² − 2r³), for 0 ≤ r ≤ 6</li></ul>
<p><b>Arched window.</b> The outer frame is 10 m long. Let in the most light.</p>
<ul><li>Objective: A = 2rh + ½πr²</li><li>Constraint: 2h + 2r + πr = 10, so 2h = 10 − 2r − πr</li><li>One variable: A(r) = 10r − 2r² − ½πr², for 0 ≤ r ≤ 10/(2 + π) ≈ 1.94</li></ul>
<h2 id="deep-so-cost">When the objective is a cost</h2>
{a2}
<p>Each part of the route has a length and a price per meter. Multiply, then add: <b>C(x) = 5√(90000 + x²) + 3(1000 − x)</b>, for 0 ≤ x ≤ 1000. There is no separate constraint, because the picture already used it.</p>
<h2 id="deep-so-price">When a price changes the number sold</h2>
<p>A hall sells 300 tickets at $20. Each $1 increase loses 10 buyers. Let x be the number of $1 increases. The price is 20 + x and the number sold is 300 − 10x. So <b>R(x) = (20 + x)(300 − 10x)</b>, for 0 ≤ x ≤ 30. Choosing "number of increases" as the variable makes both factors easy.</p>
<h2 id="deep-so-words">Turning phrases into equations</h2>
{table([['Phrase', 'Usually means'], ['"with 100 m of fence"', 'a perimeter constraint; check which sides need fence'], ['"holding 2 liters"', 'a volume constraint; 2 L = 2000 cm³'], ['"open top"', 'leave that face out of the surface area'], ['"inscribed in"', 'corners touch the outer shape; use its equation or similar triangles'], ['"costs twice as much"', 'weight each area or length by its price'], ['"closest", "shortest"', 'minimize a squared distance']])}
<h2 id="deep-so-test">Test your formula</h2>
<p>Before any calculus, try one easy value. In the poster problem w = 15 gives h = 10, so A should be 19 × 16 = 304. The formula gives 174 + 90 + 40 = 304. If the two disagree, the setup is wrong, and no derivative will save it.</p>
'''

# ============ 2. solving ============
C = lambda x: 5 * math.hypot(300, x) + 3 * (1000 - x)
p = plot(66, 24, 320, 220, (0, 1000), (4000, 5300), [(i, str(i)) for i in range(0, 1001, 250)], [(4000, '$4000'), (4500, '4500'), (5000, '5000')])
s = p.s + gr(p, C, 0, 1000, TEAL) + tang(p, 225, 4200, 0) + pt(p, 225, 4200) + pt(p, 0, 4500, 'dt') + pt(p, 1000, C(1000), 'dt')
s += tx(p.X(500), 274, 'x (meters along the shore)', 'sm')
s += note(420, 60, ['!C(x), the cost', '', 'x = 0: $4500', 'x = 225: $4200', 'x = 1000: $5220', '', 'The bottom is flat. Coming', 'ashore 45 m off, at x = 180,', 'costs only about $9 more.'])
b1 = fig(s, 660, 288, 'Graph of cable cost against landing point with its minimum of 4200 dollars at 225 meters',
         '<b>Figure 1.</b> The cable problem. Near an optimum, small changes cost very little. Real designers use that freedom.')
V = lambda r: pi * (12 * r * r - 2 * r ** 3)
p = plot(60, 40, 250, 200, (0, 6.2), (0, 230), ints(0, 6, 2), ints(0, 200, 100))
q = plot(380, 40, 250, 200, (0, 2), (0, 8), [(0, '0'), (.5, '0.5'), (1, '1'), (1.5, '1.5'), (2, '2')], ints(0, 8, 2))
Ar = lambda r: 10 * r - 2 * r * r - pi * r * r / 2
s = p.s + gr(p, V, 0, 6, TEAL) + tang(p, 4, V(4), 0) + pt(p, 4, V(4)) + pt(p, 0, 0, 'dt') + pt(p, 6, 0, 'dt')
s += q.s + gr(q, Ar, 0, 10 / (2 + pi), AMB) + tang(q, r_, Ar(r_), 0) + pt(q, r_, Ar(r_)) + pt(q, 0, 0, 'dt') + pt(q, 10 / (2 + pi), Ar(10 / (2 + pi)), 'dt')
s += tx(185, 26, 'cylinder volume V(r)', 'ti') + tx(505, 26, 'window area A(r)', 'ti') + tx(185, 270, 'max 64π ≈ 201 at r = 4', 'tx') + tx(505, 270, 'max 7.00 m² at r ≈ 1.40', 'tx')
b2 = fig(s, 660, 286, 'Graphs of cylinder volume against radius and window area against radius, each with its maximum marked',
         '<b>Figure 2.</b> Both domains are closed intervals, so checking the endpoints finishes the argument.')
T['c1:solving-optimization-problems'] = f'''
<h2 id="deep-sv-cable">The cable, solved</h2>
{b1}
<p>1. C′ = 5x/√(90000 + x²) − 3<br>2. C′ = 0 when 5x = 3√(90000 + x²). Square: 25x² = 9(90000 + x²), so 16x² = 810000 and x = 225 (x cannot be negative)<br>3. Closed interval, so compare: C(0) = 4500, C(225) = 5(375) + 3(775) = 4200, C(1000) ≈ 5220<br>4. <b>Come ashore 225 m along, for $4200.</b></p>
<h2 id="deep-sv-shapes">The three shapes, solved</h2>
{b2}
<p><b>Cylinder in a cone.</b> V′ = π(24r − 6r²) = 6πr(4 − r), zero at r = 0 and 4. V(0) = V(6) = 0, so the maximum is at <b>r = 4, h = 4, V = 64π</b>.</p>
<p><b>Arched window.</b> A′ = 10 − 4r − πr = 0 at r = 10/(4 + π) ≈ 1.40. Then 2h = 10 − (2 + π)r, which works out to h = r. A″ = −4 − π &lt; 0 everywhere, so this is the maximum: <b>r = h ≈ 1.40 m</b>.</p>
<p><b>Poster.</b> A′ = 6 − 600/w² = 0 at w = 10. A″ = 1200/w³ &gt; 0 for every w &gt; 0, so the graph is concave up on the whole domain and this is the absolute minimum. h = 15. The question asks about the <i>paper</i>, so add the margins: <b>14 cm by 21 cm</b>, 294 cm².</p>
<p><b>Tickets.</b> R′ = (300 − 10x) − 10(20 + x) = 100 − 20x = 0 at x = 5. R″ = −20 &lt; 0. Charge <b>$25</b>, sell 250 tickets and take in $6250.</p>
<h2 id="deep-sv-just">Which justification?</h2>
{table([['Your domain', 'What to write'], ['closed interval [a, b]', '"Comparing the critical value with both endpoints…"'], ['open or infinite, and f″ keeps one sign', '"f″ &gt; 0 on the whole domain, so the only critical point is the absolute minimum."'], ['open or infinite, f″ is messy', '"f′ &lt; 0 before c and f′ &gt; 0 after c, so f(c) is the absolute minimum."']])}
<p>A plain second derivative test at one point shows only a <i>local</i> extreme. To claim the absolute one, say something about the whole domain.</p>
<h2 id="deep-sv-end">When the endpoint wins</h2>
<p><b>Example.</b> The town is only 200 m along the shore instead of 1000 m. The critical point is still x = 225, but it is now outside [0, 200]. C′ is negative on the whole interval, so the cost keeps falling and the best choice is the endpoint <b>x = 200</b>: run the cable straight to the town, all under water, for 5√(90000 + 40000) ≈ $1803.</p>
<h2 id="deep-sv-light">A pattern in nature</h2>
<p>The cable condition can be written 5 sin θ = 3, where θ is the angle between the cable and the direct crossing. Light bends at a water surface by the same kind of rule, because it follows the path of least <i>time</i>. That is Snell's law.</p>
'''

# ============ 3. antiderivatives ============
F = lambda x: x ** 3 / 3 - x
p = plot(50, 24, 300, 250, (-2.6, 2.6), (-4, 5), ints(-2, 2), ints(-4, 4, 2))
s = p.s
for c, k in ((-2, SKY), (0, TEAL), (2, AMB)):
    pts = [(x, F(x) + c) for x in [-2.6 + 5.2 * i / 160 for i in range(161)] if -4 <= F(x) + c <= 5]
    s += para(p, pts, k) + tang(p, 1.7, F(1.7) + c, 1.7 ** 2 - 1, r=24) + pt(p, 1.7, F(1.7) + c)
s += seg(p.X(1.7), p.oy, p.X(1.7), p.oy + p.h, GRY, 1.3, '4 3')
s += note(386, 66, ['!F(x) = x³/3 − x + C', '', '#aC = 2', '#tC = 0', '#sC = −2', '', 'On any vertical line the', 'slopes agree. All of them', 'are f(x) = x² − 1.'])
c1 = fig(s, 660, 304, 'Three vertical shifts of the same cubic with parallel tangent segments along one vertical line',
         '<b>Figure 1.</b> One derivative, a whole family of curves. C slides the curve up or down.')
p = plot(76, 24, 320, 110, (0, 5), (-3.4, 2.6), [(i, '') for i in range(6)], ints(-2, 2, 2))
q = plot(76, 158, 320, 150, (0, 5), (-2, 3.6), ints(0, 5), ints(-1, 3, 2))
fF = lambda x: 1 + 2 * x - x * x / 2
s = p.s + q.s + area(p, lambda x: 2 - x, 0, 2, FT) + area(p, lambda x: 2 - x, 2, 5, FP) + gr(p, lambda x: 2 - x, 0, 5, AMB) + gr(q, fF, 0, 5, TEAL)
s += seg(p.X(2), p.Y(0), q.X(2), q.Y(3), GRY, 1.4, '4 3') + pt(p, 2, 0) + pt(q, 2, 3) + pt(q, 0, 1) + tang(q, 2, 3, 0) + col(36, 84, 'f', AMB, 'middle', 17) + col(36, 238, 'F', TEAL, 'middle', 17)
s += note(424, 52, ['!f = 2 − x is given', 'f &gt; 0: F rises', 'f &lt; 0: F falls', 'f falling: F bends down']) + note(424, 196, ['!F with F(0) = 1', 'F = 1 + 2x − x²/2', 'One known point picks', 'the curve.'])
c2 = fig(s, 660, 336, 'A falling line f above its antiderivative F, which peaks where f crosses zero',
         '<b>Figure 2.</b> Sketching F from the graph of f. Read the <i>height</i> of f as the <i>slope</i> of F.')
T['c1:antiderivatives'] = f'''
<h2 id="deep-an-pic">The family picture</h2>
{c1}
<h2 id="deep-an-graph">From a graph of f to a graph of F</h2>
{c2}
<h2 id="deep-an-rew">Rewrite until the table applies</h2>
{table([['Integrand', 'Rewrite as', 'Answer'], ['(x² + 1)²/x²', 'x² + 2 + x<sup>−2</sup>', 'x³/3 + 2x − 1/x + C'], ['(2x² + 3)/(x² + 1)', '2 + 1/(x² + 1)', '2x + arctan x + C'], ['(sin x)/(cos² x)', 'sec x tan x', 'sec x + C'], ['cos²(x/2)', '½ + ½ cos x', 'x/2 + ½ sin x + C'], ['5/√(4 − 4x²)', '(5/2)·1/√(1 − x²)', '(5/2) arcsin x + C'], ['e<sup>x + 2</sup>', 'e²·e<sup>x</sup>', 'e<sup>x + 2</sup> + C']])}
<p>The second row uses a good trick: 2x² + 3 = 2(x² + 1) + 1. Build a copy of the bottom inside the top.</p>
<h2 id="deep-an-guess">Guess, check, repair</h2>
<p><b>A. A missing factor.</b> For ∫cos 5x dx, guess sin 5x. Its derivative is 5 cos 5x, five times too big. So the answer is <b>(1/5) sin 5x + C</b>.</p>
<p><b>B. A missing term.</b> For ∫x cos x dx, guess x sin x. Its derivative is x cos x + sin x. The extra sin x must be cancelled, and cos x has derivative −sin x. So the answer is <b>x sin x + cos x + C</b>.</p>
<p><b>C. A guess that cannot be repaired.</b> For ∫cos(x²) dx, try sin(x²)/(2x). The quotient rule produces an extra term that is not a constant multiple of anything you want. You can repair constants, never a stray x. In fact this integral has no elementary formula.</p>
<h2 id="deep-an-ex">Worked examples</h2>
<p><b>D.</b> ∫(4/x − 6√x + 2<sup>x</sup>) dx = <b>4 ln|x| − 4x<sup>3/2</sup> + 2<sup>x</sup>/ln 2 + C</b></p>
<p><b>E.</b> ∫(1 − x)(2 + 3x) dx. There is no product rule, so multiply out: ∫(2 + x − 3x²) dx = <b>2x + x²/2 − x³ + C</b></p>
<p><b>F.</b> ∫(sec x + tan x) sec x dx = ∫(sec²x + sec x tan x) dx = <b>tan x + sec x + C</b></p>
<p><b>G. Two right answers.</b> For ∫2 sin x cos x dx, one student writes sin²x + C and another writes −cos²x + C. Both are right, because sin²x and −cos²x differ by the constant 1.</p>
'''

# ============ 4. IVPs ============
sl = lambda x, y: -x * y / 2
p = plot(50, 24, 330, 250, (-4, 4), (-.6, 3.6), ints(-4, 4, 2), ints(0, 3))
s = p.s
for i in range(-7, 8):
    for j in range(0, 11):
        x, y = i * .52, -.35 + j * .38
        s += tang(p, x, y, sl(x, y), GRY, 6, 1.3)
for A_, k in ((1, SKY), (2, TEAL), (3, AMB)): s += gr(p, lambda x: A_ * math.exp(-x * x / 4), -4, 4, k) + pt(p, 0, A_)
s += note(414, 62, ['!dy/dx = −xy/2', '', 'Short marks: the slope the', 'equation demands there.', '', '#ay(0) = 3', '#ty(0) = 2', '#sy(0) = 1', '', 'Each start picks one curve.'])
d1 = fig(s, 660, 304, 'A slope field with three bell-shaped solution curves through heights 1, 2 and 3',
         '<b>Figure 1.</b> A slope field. A solution is a curve that agrees with every mark it touches.')
p = plot(60, 40, 250, 180, (0, 5.4), (0, 33), ints(0, 5), ints(0, 30, 10))
q = plot(380, 40, 250, 180, (0, 5.4), (0, 82), ints(0, 5), ints(0, 75, 25))
s = p.s + q.s + area(p, lambda t: 30 - 6 * t, 0, 5, FA) + gr(p, lambda t: 30 - 6 * t, 0, 5, AMB) + gr(q, lambda t: 30 * t - 3 * t * t, 0, 5, TEAL) + pt(p, 5, 0) + pt(q, 5, 75) + tang(q, 5, 75, 0)
s += tx(185, 26, 'v = 30 − 6t (m/s)', 'ti') + tx(505, 26, 's = 30t − 3t² (m)', 'ti') + tx(185, 254, 'stops at t = 5 s', 'tx') + tx(505, 254, 'after 75 m', 'tx')
d2 = fig(s, 660, 268, 'Velocity falling in a straight line from 30 to 0 over 5 seconds, beside the position curve levelling off at 75 meters',
         '<b>Figure 2.</b> A car braking at 6 m/s². Integrate −6 once for v, twice for s.')
T['c1:differential-equations-and-initial-value-problems'] = f'''
<h2 id="deep-de-field">Slopes first, curve second</h2>
{d1}
<p>You can sketch a solution without solving anything: start at the given point and follow the marks.</p>
<h2 id="deep-de-check">Checking a solution</h2>
<p>To test a proposed solution, substitute it. Is y = xe<sup>−x</sup> a solution of y′ + y = e<sup>−x</sup>? Here y′ = e<sup>−x</sup> − xe<sup>−x</sup>. Adding y leaves e<sup>−x</sup>. <b>Yes.</b> Then check the initial condition separately: y(0) = 0.</p>
<h2 id="deep-de-motion">Motion with constant acceleration</h2>
{d2}
<p>In symbols, a constant acceleration a gives v = v₀ + at and s = s₀ + v₀t + ½at². Both constants are the starting values, which is why they are named v₀ and s₀.</p>
<h2 id="deep-de-ex">Worked examples</h2>
<p><b>A. One integration.</b> y′ = 6x² − 4x, y(2) = 5. Integrate: y = 2x³ − 2x² + C. Then 5 = 16 − 8 + C, so C = −3 and <b>y = 2x³ − 2x² − 3</b>.</p>
<p><b>B. Reading skid marks.</b> A car leaves 60 m of marks, and its tires can slow it at 7.5 m/s². v = v₀ − 7.5t is 0 at t = v₀/7.5. The distance is v₀²/(2 · 7.5) = 60, so v₀ = √900 = <b>30 m/s</b>, about 108 km/h.</p>
<p><b>C. Separable.</b> y′ = −xy/2, y(0) = 2, the middle curve of Figure 1.</p>
<p>1. Separate: dy/y = −(x/2) dx<br>2. Integrate: ln|y| = −x²/4 + C<br>3. Exponentiate: y = Ae<sup>−x²/4</sup><br>4. y(0) = 2 gives A = 2: <b>y = 2e<sup>−x²/4</sup></b></p>
<p><b>D. A solution that explodes.</b> y′ = y², y(0) = 1. dy/y² = dx gives −1/y = x + C with C = −1, so <b>y = 1/(1 − x)</b>. It runs to infinity at x = 1. A simple equation can have a solution that lasts only a short time.</p>
<p><b>E. Cooling.</b> T′ = −0.1(T − 20), T(0) = 90, with t in minutes. Separate: dT/(T − 20) = −0.1 dt. So T − 20 = Ae<sup>−0.1t</sup>, and A = 70: <b>T = 20 + 70e<sup>−0.1t</sup></b>. After 10 minutes T ≈ 45.8°.</p>
<h2 id="deep-de-lost">The solution you divided away</h2>
<p>Separating y′ = −xy/2 means dividing by y, which is not allowed if y = 0. Check that case by hand: y = 0 for all x does satisfy the equation. Here it matches A = 0. For y′ = y² the constant solution y = 0 fits no value of C, so you must list it separately.</p>
'''

# ============ unit page ============
T['c1:09-optimization-and-antiderivatives'] = f'''
<h2 id="deep-unit">How to study this unit</h2>
<ol><li>Do ten optimization <i>setups</i> without solving them. Stop at "one variable plus domain". That is the skill you are missing if these problems feel hard.</li><li>Then solve three of them completely, including the sentence that justifies the answer.</li><li>Learn the antiderivative table by covering the right side. Differentiate every answer you write.</li><li>For initial value problems, put C in as soon as you integrate, and find it before the next step.</li></ol>
<h2 id="deep-unit-two">The unit in two halves</h2>
{table([['Topic', 'You start with', 'You end with'], [link('setting-up-an-optimization-problem', 'Setting up'), 'a story', 'a function of one variable and a domain'], [link('solving-optimization-problems', 'Solving'), 'that function', 'a justified answer with units'], [link('antiderivatives', 'Antiderivatives'), 'a rate f', 'a family F + C'], [link('differential-equations-and-initial-value-problems', 'Initial value problems'), 'a rate and one known value', 'one function']])}
<h2 id="deep-unit-check">Check yourself</h2>
<p><b>1.</b> Two positive numbers have product 36. What is the smallest possible sum? &nbsp; <b>2.</b> 60 m of fence makes three sides of a pen beside a river. What size gives the most area? &nbsp; <b>3.</b> ∫(6x² + 4/x) dx. &nbsp; <b>4.</b> f′(x) = sin x and f(0) = 2. Find f. &nbsp; <b>5.</b> a = 6t, v(0) = 2, s(0) = 1. Find s. &nbsp; <b>6.</b> y′ = 3y, y(0) = 5. Find y.</p>
<p><b>Answers:</b> 12; 15 m by 30 m, 450 m²; 2x³ + 4 ln|x| + C; 3 − cos x; t³ + 2t + 1; 5e<sup>3x</sup>.</p>
'''
write('c1u9.json', T)
