# builds pc12.json: long-form "in depth" sections for Euler, Pre-Calculus unit 12 (Algebra and Geometry Review for Calculus). Run from this folder.
from pc_draw import *

T = {}

# ============ inequalities ============
s = tx(330, 22, 'Sign chart for (x + 2)(x − 1)/(x − 4)', 'ti')
X = lambda v: 330 + 52 * (v - 1)
s += L(X(-4.4), 78, X(6.4), 78, 'ax')
for v in (-2, 1, 4):
    s += L(X(v), 44, X(v), 90, 'gh') + tx(X(v), 108, str(v).replace('-', '−'), 'tx')
for a, sg, c in ((-3.2, '−', PINK), (-.5, '+', TEAL), (2.5, '−', PINK), (5.2, '+', TEAL)):
    s += '<text x="%.1f" y="64" text-anchor="middle" style="fill:%s;font-size:20px;font-weight:700">%s</text>' % (X(a), c, sg)
s += '<line x1="%.1f" y1="78" x2="%.1f" y2="78" style="stroke:%s;stroke-width:5"/>' % (X(-2), X(1), TEAL) + '<line x1="%.1f" y1="78" x2="%.1f" y2="78" style="stroke:%s;stroke-width:5"/>' % (X(4), X(6.4), TEAL)
s += dot(X(-2), 78, 'dt', 5) + dot(X(1), 78, 'dt', 5) + hole(X(4), 78) + tx(330, 134, '≥ 0 on [−2, 1] ∪ (4, ∞): zeros included, the forbidden x = 4 left out', 'sm')
f1 = fig(s, 660, 146, 'A number line marked at minus 2, 1 and 4 with signs minus, plus, minus, plus; the solution intervals from minus 2 to 1 and beyond 4 are highlighted',
         '<b>Figure 1.</b> The expression can change sign only at a zero of the top or bottom. Test one number in each interval, then read off the answer.')
s = ''
for i, (nm, lab, inside) in enumerate((('|x − 3| &lt; 2', 'closer than 2: 1 &lt; x &lt; 5', True), ('|x − 3| &gt; 2', 'farther than 2: x &lt; 1 or x &gt; 5', False))):
    ox = 30 + 325 * i
    X = lambda v: ox + 20 + 36 * v
    s += tx(ox + 135, 24, nm, 'ti') + L(ox, 66, ox + 275, 66, 'ax')
    for v in range(0, 7): s += L(X(v), 62, X(v), 70, 'ax') + tx(X(v), 86, str(v), 'sm')
    seg = [(1, 5)] if inside else [(-.4, 1), (5, 6.9)]
    for a, b in seg: s += '<line x1="%.1f" y1="66" x2="%.1f" y2="66" style="stroke:%s;stroke-width:5"/>' % (X(a), X(b), TEAL)
    s += hole(X(1), 66) + hole(X(5), 66) + dot(X(3), 66, 'dt2', 4) + arr(X(3), 48, X(1.1), 48, AMB, 1.6, 7) + arr(X(3), 48, X(4.9), 48, AMB, 1.6, 7) + tx(X(2), 42, '2', 'sm') + tx(X(4), 42, '2', 'sm') + tx(ox + 135, 110, lab, 'sm')
f2 = fig(s, 660, 122, 'Two number lines centered at 3: the first highlights the points within 2 of 3, the second the points more than 2 away',
         '<b>Figure 2.</b> |x − 3| is the distance from x to 3. "Less than" is one interval around 3; "greater than" is two pieces outside it.')
T['pc:inequalities-and-absolute-value'] = f'''
<h2 id="deep-ineq">Solving inequalities</h2>
<p>An inequality usually has a whole interval of solutions. You may add or subtract anything on both sides, and multiply or divide by a <b>positive</b> number. Multiplying or dividing by a <b>negative</b> number reverses the inequality: 2 &lt; 3 but −2 &gt; −3.</p>
<p>In interval notation a bracket includes the endpoint and a parenthesis leaves it out. ∞ always gets a parenthesis. ∪ joins separate pieces.</p>
<h2 id="deep-ineq-sign">The sign chart</h2>
<ol><li>Move everything to one side, so you compare with 0.</li><li>Combine into one fraction and factor.</li><li>Mark the zeros of the top <b>and</b> the bottom on a number line.</li><li>Find the sign in each interval with a test point.</li><li>Choose the intervals you need. Include zeros of the top for ≤ or ≥; <b>never</b> include zeros of the bottom.</li></ol>
{f1}
<p>Never multiply both sides by an expression such as x − 4 whose sign you do not know. That is why everything is moved to one side instead. You will use sign charts throughout calculus to find where a function increases.</p>
<h2 id="deep-abs">Absolute value is distance</h2>
<p>|x| = x if x ≥ 0 and −x if x &lt; 0. The useful reading is <b>|x − a| = distance from x to a</b>. For r &gt; 0:</p>
{eq('|x − a| &lt; r ⟺ a − r &lt; x &lt; a + r &nbsp;&nbsp;&nbsp; |x − a| &gt; r ⟺ x &lt; a − r or x &gt; a + r')}
{f2}
<p>Facts worth keeping: √(x²) = |x|; |ab| = |a||b|; and the <b>triangle inequality</b> |a + b| ≤ |a| + |b|.</p>
<h2 id="deep-ineq-ex">Worked examples</h2>
<p><b>A.</b> 5 − 3x ≤ 11: −3x ≤ 6, divide by −3 and reverse: x ≥ −2, <b>[−2, ∞)</b>.</p>
<p><b>B.</b> −1 &lt; 2x + 3 ≤ 9: subtract 3 and halve all three parts: <b>(−2, 3]</b>.</p>
<p><b>C.</b> x² − 5x + 6 &lt; 0: (x − 2)(x − 3) &lt; 0, negative between the zeros: <b>(2, 3)</b>.</p>
<p><b>D.</b> (x + 2)(x − 1)/(x − 4) ≥ 0: Figure 1 gives <b>[−2, 1] ∪ (4, ∞)</b>.</p>
<p><b>E.</b> 3/(x − 1) &gt; 1: move 1 over, (3 − (x − 1))/(x − 1) = (4 − x)/(x − 1) &gt; 0. Positive between 1 and 4: <b>(1, 4)</b>.</p>
<p><b>F.</b> |2x − 5| ≤ 3: −3 ≤ 2x − 5 ≤ 3, so <b>[1, 4]</b>.</p>
<p><b>G.</b> |3x + 2| = 7: 3x + 2 = 7 or −7, so <b>x = 5/3 or −3</b>.</p>
<h2 id="deep-ineq-mist">Mistakes to avoid</h2>
<ul><li>Solving x² &lt; 9 as x &lt; ±3. It is |x| &lt; 3, so −3 &lt; x &lt; 3.</li><li>Writing "or" solutions as one chain: 5 &lt; x &lt; 1 is impossible.</li><li>|x| = −4 has no solution: a distance is never negative.</li></ul>
'''

# ============ lines ============
s = ''
p = plot(50, 20, 260, 260, (-2, 6), (-2, 6), ints(-2, 6, 2), ints(-2, 6, 2))
p.line(-2, -1, 6, 3 + 0, 'c1').line(0, 6, 4, -2, 'c2')
p.pt(2.4, 1.2)
u = 12
X, Y = p.X, p.Y
a = math.atan2(-1, 2)
qx, qy = X(2.4), Y(1.2)
s += p.s + '<path class="ax" fill="none" d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f"/>' % (qx + u * math.cos(a), qy + u * math.sin(a), qx + u * math.cos(a) + u * math.sin(a), qy + u * math.sin(a) - u * math.cos(a), qx + u * math.sin(a), qy - u * math.cos(a))
s += tx(X(4.9), Y(1.75), 'm = ½', 'ti') + tx(X(1.3), Y(4.6), 'm = −2', 'ti', 'start')
s += tx(370, 90, 'perpendicular: m₁m₂ = −1', 'ti', 'start') + tx(370, 112, '½ · (−2) = −1', 'tx', 'start') + tx(370, 146, 'parallel: m₁ = m₂', 'ti', 'start') + tx(370, 180, 'turning a line by 90° swaps rise', 'sm', 'start') + tx(370, 197, 'and run and flips one sign', 'sm', 'start')
f3 = fig(s, 660, 306, 'Two perpendicular lines on a grid, one with slope one half and the other with slope minus 2, with a right-angle mark where they cross',
         '<b>Figure 3.</b> Perpendicular slopes are negative reciprocals. (Horizontal and vertical lines are the exception: one of them has no slope.)')
T['pc:coordinate-geometry-and-lines'] = f'''
<h2 id="deep-line">Points, distance, midpoint</h2>
{eq('distance = √((x₂ − x₁)² + (y₂ − y₁)²) &nbsp;&nbsp;&nbsp; midpoint = ((x₁ + x₂)/2, (y₁ + y₂)/2)')}
<p>The first is the Pythagorean theorem with legs x₂ − x₁ and y₂ − y₁. The second is an average of each coordinate.</p>
<h2 id="deep-line-slope">Slope</h2>
{eq('<b>m = rise/run = (y₂ − y₁)/(x₂ − x₁)</b>')}
<p>Slope is the change in y for each unit step in x. It is the same between any two points of a line, and that is what makes it a line. Horizontal lines have slope 0. Vertical lines have <b>no</b> slope, since the run is 0. If θ is the angle a line makes with the positive x-axis, m = tan θ.</p>
<h2 id="deep-line-eq">Equations of a line</h2>
<ul><li><b>Point-slope:</b> y − y₁ = m(x − x₁). The one to use first, and the one calculus uses for tangents.</li><li><b>Slope-intercept:</b> y = mx + b. Best for graphing.</li><li><b>General:</b> Ax + By = C. It includes vertical lines; if B ≠ 0 the slope is −A/B.</li></ul>
{f3}
<p>The <b>distance from a point</b> (x₀, y₀) to the line Ax + By + C = 0 is |Ax₀ + By₀ + C|/√(A² + B²). It is measured along the perpendicular.</p>
<h2 id="deep-line-ex">Worked examples</h2>
<p><b>A.</b> Through (−1, 4) and (3, −2): m = −6/4 = −3/2. y − 4 = −(3/2)(x + 1), so <b>y = −(3/2)x + 5/2</b>. Check with (3, −2): −9/2 + 5/2 = −2 ✓.</p>
<p><b>B. Parallel.</b> Through (2, 5), parallel to 4x − 2y = 7. That line has slope 2, so y − 5 = 2(x − 2), <b>y = 2x + 1</b>.</p>
<p><b>C. Perpendicular bisector</b> of (1, 2) and (5, 10). Midpoint (3, 6). Slope of the segment 8/4 = 2, so the bisector has slope −½: y − 6 = −½(x − 3), <b>y = −x/2 + 15/2</b>.</p>
<p><b>D. Where lines meet.</b> y = 2x − 1 and x + y = 8: x + 2x − 1 = 8, x = 3, y = 5. <b>(3, 5)</b>.</p>
<p><b>E. Distance to a line.</b> From (4, 3) to 3x + 4y − 9 = 0: |12 + 12 − 9|/5 = <b>3</b>.</p>
<p><b>F. A linear model.</b> Water freezes at 0 °C = 32 °F and boils at 100 °C = 212 °F. m = 180/100 = 1.8, so <b>F = 1.8C + 32</b>. The slope means 1.8 °F for each °C.</p>
<p><b>G. A right triangle?</b> (0, 0), (4, 2), (3, 4). Slopes from (4, 2): to (0, 0) ½; to (3, 4) −2. Product −1: <b>yes</b>, the right angle is at (4, 2).</p>
<h2 id="deep-line-mist">Mistakes to avoid</h2>
<ul><li>Subtracting x in one order and y in the other.</li><li>Taking the reciprocal but forgetting the minus sign (or the reverse).</li><li>Saying a vertical line has slope 0.</li></ul>
'''

# ============ conics ============
s = ''
def el(p, a, b, h=0, k=0, cls='c1'):
    pts = ' '.join('%.1f,%.1f' % (p.X(h + a * math.cos(i * pi / 60)), p.Y(k + b * math.sin(i * pi / 60))) for i in range(121))
    return '<polyline class="%s" fill="none" points="%s"/>' % (cls, pts)
for i, nm in enumerate(('circle', 'ellipse', 'parabola', 'hyperbola')):
    p = plot(24 + i * 160, 38, 132, 132, (-4, 4), (-4, 4), [], [])
    p.s += L(p.X(0), 38, p.X(0), 170, 'ax') + L(24 + i * 160, p.Y(0), 156 + i * 160, p.Y(0), 'ax')
    if i == 0: p.s += el(p, 3, 3) + L(p.X(0), p.Y(0), p.X(2.12), p.Y(2.12), 'c2') + tx(p.X(.7), p.Y(1.5), 'r', 'sm'); e = 'x² + y² = r²'
    if i == 1:
        p.s += el(p, 3.5, 2); c = math.sqrt(3.5 ** 2 - 4); p.pt(c, 0, 'dt2', 3).pt(-c, 0, 'dt2', 3); p.s += tx(p.X(3.5) + 5, p.Y(0) - 6, 'a', 'sm') + tx(p.X(0) + 9, p.Y(2) - 5, 'b', 'sm'); e = 'x²/a² + y²/b² = 1'
    if i == 2:
        p.curve(lambda x: x * x / 4 - 1, -4, 4, 60, 'c1').pt(0, 0, 'dt2', 3).line(-4, -2, 4, -2, 'gh'); p.s += tx(p.X(.3), p.Y(.35), 'focus', 'sm', 'start') + tx(p.X(4) - 2, p.Y(-2) + 13, 'directrix', 'sm', 'end'); e = 'x² = 4py'
    if i == 3:
        for sg in (1, -1):
            pts = [(sg * 1.5 * math.cosh(t_), 1.2 * math.sinh(t_)) for t_ in [j / 20 for j in range(-33, 34)]]
            p.s += '<polyline class="c1" fill="none" points="%s"/>' % ' '.join('%.1f,%.1f' % (p.X(max(-4, min(4, q[0]))), p.Y(q[1])) for q in pts if abs(q[0]) <= 4)
            p.line(-4, -sg * 3.2, 4, sg * 3.2, 'gh')
        c = math.sqrt(1.5 ** 2 + 1.44); p.pt(c, 0, 'dt2', 3).pt(-c, 0, 'dt2', 3); e = 'x²/a² − y²/b² = 1'
    s += p.s + tx(90 + i * 160, 26, nm, 'ti') + tx(90 + i * 160, 192, e, 'sm')
f4 = fig(s, 660, 206, 'A circle with its radius, an ellipse with its two foci, a parabola with its focus and directrix, and a hyperbola with its asymptotes and foci',
         '<b>Figure 4.</b> The four conics in standard position. Yellow dots are foci. (The parabola is drawn with its focus at the origin so that the directrix fits.)')
s = ''
p = plot(60, 20, 300, 220, (-3, 9), (-3.4, 5.4), ints(-2, 8, 2), ints(-2, 4, 2))
p.s += el(p, 4, 2, 3, 1); p.pt(3, 1, 'dt2'); p.line(3, 1, 7, 1, 'gh').line(3, 1, 3, 3, 'gh'); rt = math.sqrt(12); p.pt(3 + rt, 1, 'dt2', 3).pt(3 - rt, 1, 'dt2', 3)
s += p.s + tx(p.X(3), p.Y(1) + 18, '(3, 1)', 'sm') + tx(p.X(5), p.Y(1) - 6, 'a = 4', 'sm') + tx(p.X(3) - 6, p.Y(2.1), 'b = 2', 'sm', 'end')
s += tx(395, 74, 'x² + 4y² − 6x − 8y − 3 = 0', 'tx', 'start') + tx(395, 102, '(x − 3)² + 4(y − 1)² = 16', 'tx', 'start') + tx(395, 132, '(x − 3)²/16 + (y − 1)²/4 = 1', 'ti', 'start') + tx(395, 164, 'complete the square in x and in y', 'sm', 'start')
f5 = fig(s, 660, 266, 'An ellipse with center 3, 1, half-width 4 and half-height 2, beside the algebra that completes the square',
         '<b>Figure 5.</b> Replacing x by x − h and y by y − k moves the center to (h, k). Completing the square finds h and k.')
T['pc:circles-parabolas-ellipses-and-hyperbolas'] = f'''
<h2 id="deep-conic">Four curves from one kind of equation</h2>
<p>A second-degree equation Ax² + By² + Cx + Dy + E = 0 describes a circle, parabola, ellipse or hyperbola (or, in special cases, a point, lines, or nothing). They are called <b>conic sections</b> because all four appear when a plane slices a cone. Orbits, satellite dishes, bridges and telescope mirrors use them.</p>
{f4}
<p>Look at the squared terms: <b>only one</b> squared → parabola. Both with <b>equal</b> coefficients → circle. <b>Same sign</b>, different coefficients → ellipse. <b>Opposite signs</b> → hyperbola.</p>
<h2 id="deep-conic-def">What each curve means</h2>
<ul>
<li><b>Circle:</b> all points at distance r from the center.</li>
<li><b>Ellipse:</b> all points whose distances to two foci add to 2a. With a &gt; b, the foci are at (±c, 0), <b>c² = a² − b²</b>.</li>
<li><b>Parabola:</b> all points equally far from a focus and a line (the directrix). x² = 4py has focus (0, p) and directrix y = −p.</li>
<li><b>Hyperbola:</b> all points whose distances to two foci differ by 2a. <b>c² = a² + b²</b>, and the asymptotes are y = ±(b/a)x.</li>
</ul>
<h2 id="deep-conic-shift">Shifted conics</h2>
<p>Replace x by x − h and y by y − k to move the center or vertex to (h, k). To go from the expanded form to this one, <b>complete the square</b>: group the x terms and the y terms, factor out the coefficient of each square, add (half the linear coefficient)² inside, and add the same amount to the other side.</p>
{f5}
<h2 id="deep-conic-ex">Worked examples</h2>
<p><b>A. Circle.</b> x² + y² − 6x + 4y − 12 = 0. (x² − 6x + 9) + (y² + 4y + 4) = 12 + 13. (x − 3)² + (y + 2)² = 25: center <b>(3, −2)</b>, radius <b>5</b>.</p>
<p><b>B. Ellipse.</b> x² + 4y² − 6x − 8y − 3 = 0. (x² − 6x + 9) + 4(y² − 2y + 1) = 3 + 9 + 4 = 16. Divide by 16: center (3, 1), <b>a = 4, b = 2</b>, foci at (3 ± √12, 1) (Figure 5). Note the 4 added on the right: the 1 inside is multiplied by 4.</p>
<p><b>C. Parabola.</b> y = x² − 4x + 7 = (x − 2)² + 3. Vertex <b>(2, 3)</b>, opens up. 4p = 1, so the focus is ¼ above the vertex, at (2, 3.25).</p>
<p><b>D. Hyperbola.</b> 9x² − 16y² = 144: x²/16 − y²/9 = 1. Vertices <b>(±4, 0)</b>, asymptotes <b>y = ±(3/4)x</b>, c = √(16 + 9) = 5, foci (±5, 0).</p>
<p><b>E. Name them.</b> 3x² + 3y² = 12 circle; x + 2y² = 5 parabola; 4x² + y² = 4 ellipse; y² − x² = 1 hyperbola opening up and down.</p>
<p><b>F. Write an equation.</b> The circle with center (−1, 4) through (2, 0): r² = 3² + 4² = 25, so <b>(x + 1)² + (y − 4)² = 25</b>.</p>
<h2 id="deep-conic-mist">Mistakes to avoid</h2>
<ul><li>Reading the center of (x + 1)² as +1. It is −1.</li><li>Forgetting to multiply the added constant by the factor outside the parentheses.</li><li>Mixing the two focus rules: minus for the ellipse, plus for the hyperbola.</li></ul>
'''

# ============ sigma ============
s = tx(170, 22, '1 + 2 + 3 + 4 + 5, twice', 'ti')
k, ox, oy = 30, 70, 210
for i in range(5):
    for j in range(6):
        c = TEAL if j <= i else AMB
        s += '<rect x="%d" y="%d" width="27" height="27" rx="3" style="fill:%s;fill-opacity:.75"/>' % (ox + i * k, oy - (j + 1) * k, c)
s += tx(ox + 75, oy + 18, 'n = 5', 'sm') + tx(ox + 160, oy - 86, 'n + 1 = 6', 'sm', 'start')
s += tx(370, 84, 'two staircases make a rectangle', 'tx', 'start') + tx(370, 110, '2S = n(n + 1) = 30', 'ti', 'start') + tx(370, 138, 'S = n(n + 1)/2 = 15', 'ti', 'start')
f6 = fig(s, 660, 240, 'A 5 by 6 rectangle of squares split into two equal staircases, one teal and one yellow, each containing 1 plus 2 plus 3 plus 4 plus 5 squares',
         '<b>Figure 6.</b> Why 1 + 2 + … + n = n(n + 1)/2: two copies of the sum fill an n by (n + 1) rectangle.')
s = tx(200, 22, 'area under y = x² from 0 to 1', 'ti')
p = plot(60, 36, 280, 190, (0, 1), (0, 1), [(0, '0'), (.5, '½'), (1, '1')], [(0, '0'), (1, '1')])
for i in range(1, 9):
    p.s += '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" style="fill:rgba(251,191,36,.25);stroke:%s"/>' % (p.X((i - 1) / 8), p.Y((i / 8) ** 2), 35, p.Y(0) - p.Y((i / 8) ** 2), AMB)
p.curve(lambda x: x * x, 0, 1, 60, 'c1')
s += p.s + tx(390, 86, 'n rectangles, width 1/n:', 'tx', 'start') + tx(390, 112, 'Σ (i/n)² (1/n) = (n + 1)(2n + 1)/(6n²)', 'tx', 'start') + tx(390, 144, 'n = 8: 0.3984', 'tx', 'start') + tx(390, 166, 'n = 100: 0.3384', 'tx', 'start') + tx(390, 192, 'n → ∞: 1/3', 'ti', 'start')
f7 = fig(s, 660, 256, 'Eight rectangles standing over the curve y equals x squared between 0 and 1, with the sums for 8 and 100 rectangles and the limit one third',
         '<b>Figure 7.</b> Where sigma notation is heading. The area under a curve is the limit of a sum of rectangles, and the power-sum formulas evaluate it exactly.')
assert abs(9 * 17 / (6 * 64) - .3984) < 1e-4 and abs(101 * 201 / 60000 - .3384) < 1e-4
sg = lambda b, e: '<span style="white-space:nowrap">Σ<sub>%s</sub><sup>%s</sup></span> ' % (b, e)
T['pc:sigma-notation-and-summation-formulas'] = f'''
<h2 id="deep-sig">A short way to write a long sum</h2>
{eq(sg('i=m', 'n') + 'a<sub>i</sub> = a<sub>m</sub> + a<sub>m+1</sub> + … + a<sub>n</sub>')}
<p>Read it as an instruction: start the <b>index</b> i at the lower number, put it in the formula, move up by 1 until the upper number, and add everything. There are n − m + 1 terms. The index is only a placeholder: Σ i² and Σ k² over the same range are the same number.</p>
<h2 id="deep-sig-rules">Rules</h2>
<ul><li>Constants come out: Σ c·a<sub>i</sub> = c Σ a<sub>i</sub>.</li><li>Sums split: Σ (a<sub>i</sub> + b<sub>i</sub>) = Σ a<sub>i</sub> + Σ b<sub>i</sub>.</li><li>A constant added n times: {sg('i=1', 'n')}c = nc.</li><li>Products do <b>not</b> split: Σ a<sub>i</sub>b<sub>i</sub> is not (Σ a<sub>i</sub>)(Σ b<sub>i</sub>).</li></ul>
<h2 id="deep-sig-pow">The power sums</h2>
{eq(sg('i=1', 'n') + 'i = n(n + 1)/2 &nbsp;&nbsp; ' + sg('i=1', 'n') + 'i² = n(n + 1)(2n + 1)/6 &nbsp;&nbsp; ' + sg('i=1', 'n') + 'i³ = [n(n + 1)/2]²')}
{f6}
<p>The others can be proved by <b>induction</b>: check n = 1, then show that if the formula is right for n = k, adding the next term gives the formula for k + 1. For squares: k(k + 1)(2k + 1)/6 + (k + 1)² = (k + 1)(2k² + 7k + 6)/6 = (k + 1)(k + 2)(2k + 3)/6, which is the formula with n = k + 1.</p>
<p>Two more useful sums. <b>Geometric:</b> {sg('i=0', 'n−1')}arⁱ = a(1 − rⁿ)/(1 − r) for r ≠ 1. <b>Telescoping:</b> Σ (a<sub>i+1</sub> − a<sub>i</sub>) collapses to last minus first.</p>
<h2 id="deep-sig-why">Why calculus needs this</h2>
{f7}
<h2 id="deep-sig-ex">Worked examples</h2>
<p><b>A. Expand.</b> {sg('i=2', '5')}(3i − 1) = 5 + 8 + 11 + 14 = <b>38</b>.</p>
<p><b>B. Write in sigma form.</b> 1/4 + 1/9 + 1/16 + 1/25 = {sg('k=2', '5')}<b>1/k²</b>.</p>
<p><b>C. Use the formulas.</b> {sg('i=1', '20')}(i² − 4i + 3) = 20·21·41/6 − 4(20·21/2) + 60 = 2870 − 840 + 60 = <b>2090</b>.</p>
<p><b>D. A different start.</b> {sg('i=11', '30')}i = {sg('i=1', '30')}i − {sg('i=1', '10')}i = 465 − 55 = <b>410</b>.</p>
<p><b>E. Telescoping.</b> 1/(i(i + 1)) = 1/i − 1/(i + 1), so {sg('i=1', '99')}1/(i(i + 1)) = 1 − 1/100 = <b>0.99</b>.</p>
<p><b>F. In terms of n.</b> {sg('i=1', 'n')}i(4i² − 3) = 4[n(n + 1)/2]² − 3n(n + 1)/2 = <b>n(n + 1)(2n² + 2n − 3)/2</b>. Check n = 1: 1·2·1/2 = 1 ✓.</p>
<h2 id="deep-sig-mist">Mistakes to avoid</h2>
<ul><li>Miscounting terms: from i = 5 to 12 there are 8, not 7.</li><li>Using a formula that starts at 1 for a sum that does not.</li><li>Treating n as if it changed inside the sum. Only the index changes.</li></ul>
'''
assert sum(i * i - 4 * i + 3 for i in range(1, 21)) == 2090 and sum(range(11, 31)) == 410
assert all(sum(i * (4 * i * i - 3) for i in range(1, n + 1)) == n * (n + 1) * (2 * n * n + 2 * n - 3) // 2 for n in range(1, 9))

U = '''
<h2 id="deep-unit">How to use this unit</h2>
<p>Unit 12 is a review of the algebra and coordinate geometry that calculus takes for granted. You can work through it before Calculus I or come back to it when something feels rusty. Each topic opens with a full explanation, figures and worked examples; the short notes and the worked-example bank follow.</p>
<ol>
<li><b>Inequalities and Absolute Value.</b> Sign charts, intervals, and absolute value as distance.</li>
<li><b>Coordinate Geometry and Lines.</b> Distance, slope, equations of lines, parallel and perpendicular.</li>
<li><b>Circles, Parabolas, Ellipses and Hyperbolas.</b> Recognizing the curve, completing the square, foci and asymptotes.</li>
<li><b>Sigma Notation and Summation Formulas.</b> Reading and evaluating sums, and the first look at area.</li>
</ol>
<p><b>What to be able to do when you finish.</b> Solve polynomial, rational and absolute-value inequalities; write the equation of any line you need; name and sketch a conic from its equation; and evaluate sums with the power formulas.</p>
<p>This is the last unit of Pre-Calculus. The next step is Calculus I, where limits, tangents and sums become the derivative and the integral.</p>
<div class="cm-meta"><button onclick="openPractice((secById('PC 12') || {}).g, 'PC 12')">Practice unit 12</button></div>
'''
T['pc:12-algebra-and-geometry-review-for-calculus'] = U
save(12, T)
