# builds pc5.json: long-form "in depth" sections for Euler, Pre-Calculus unit 5 (Trigonometric Functions). Run from this folder.
import json, math
from pc_helpers import *

T = {}
D = math.radians


def L(x1, y1, x2, y2, cls='c1'):
    return '<line class="%s" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (cls, x1, y1, x2, y2)


def tx(x, y, s, cls='tx', a='middle'):
    return '<text class="%s" x="%.1f" y="%.1f" text-anchor="%s">%s</text>' % (cls, x, y, a, s)


def dot(x, y, cls='dt', r=4):
    return '<circle class="%s" cx="%.1f" cy="%.1f" r="%d"/>' % (cls, x, y, r)


def poly(pts, cls='c1'):
    return '<polygon class="%s" points="%s"/>' % (cls, ' '.join('%.1f,%.1f' % p for p in pts))


def arc(cx, cy, r, a0, a1, cls='c2'):
    """plain arc from a0 to a1 (degrees, counterclockwise positive, y up)"""
    p0 = (cx + r * math.cos(D(a0)), cy - r * math.sin(D(a0)))
    p1 = (cx + r * math.cos(D(a1)), cy - r * math.sin(D(a1)))
    large = 1 if abs(a1 - a0) > 180 else 0
    sweep = 0 if a1 > a0 else 1
    return '<path class="%s" fill="none" d="M%.1f,%.1f A%.1f,%.1f 0 %d %d %.1f,%.1f"/>' % (cls, p0[0], p0[1], r, r, large, sweep, p1[0], p1[1])


def rsq(x, y, s=12, dx=-1, dy=-1):
    """right-angle mark at corner (x, y); dx, dy point into the triangle"""
    return '<path class="ax" fill="none" d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f"/>' % (x + dx * s, y, x + dx * s, y + dy * s, x, y + dy * s)


def axes(cx, cy, r):
    return L(cx - r, cy, cx + r, cy, 'ax') + L(cx, cy - r, cx, cy + r, 'ax')


# ============ Topic 1: right triangle trigonometry ============
s = ''
A, B, C = (60, 220), (300, 220), (300, 70)          # theta at A, right angle at B
s += poly((A, B, C), 'ci') + rsq(B[0], B[1], 14, -1, -1)
s += arc(A[0], A[1], 44, 0, math.degrees(math.atan2(150, 240)), 'c2') + tx(A[0] + 58, A[1] - 8, 'θ', 'ti')
s += tx((A[0] + B[0]) / 2, B[1] + 20, 'adjacent (to θ)', 'tx') + tx(B[0] + 10, (B[1] + C[1]) / 2 + 4, 'opposite', 'tx', 'start')
s += tx((A[0] + C[0]) / 2 - 14, (A[1] + C[1]) / 2 - 10, 'hypotenuse', 'tx', 'end')
s += tx(180, 28, 'Sides are named from where θ is', 'ti')
# panel 2: angle of elevation
G = 400; gy = 220
s += L(G, gy, 640, gy, 'ax') + L(600, gy, 600, 80, 'c1') + '<circle class="c1" cx="600" cy="70" r="14"/>'
s += L(G + 20, gy, 600, 80, 'gh') + arc(G + 20, gy, 46, 0, math.degrees(math.atan2(140, 180)), 'c2')
s += tx(G + 78, gy - 12, '32°', 'ti') + tx(510, gy + 20, '40 m', 'tx') + tx(612, 150, 'h', 'ti', 'start')
s += dot(G + 20, gy, 'dt2') + tx(G + 20, gy + 20, 'observer', 'sm') + tx(520, 28, 'Angle of elevation', 'ti')
f1 = fig(s, 660, 250, 'A right triangle with the sides named opposite, adjacent and hypotenuse relative to the angle theta, and a tree whose top is seen at a 32 degree angle of elevation from 40 meters away',
         '<b>Figure 1.</b> Left: the hypotenuse is always across from the right angle; "opposite" and "adjacent" depend on which acute angle you stand at. Right: an angle of elevation is measured up from the horizontal, so tan 32° = h/40 and h = 40 tan 32° ≈ 25.0 m.')
T['pc:right-triangle-trigonometry'] = f'''
<h2 id="deep-rt">Ratios that belong to an angle</h2>
<p>Trigonometry starts from one geometric fact. Take any two right triangles that share an acute angle θ. They are <b>similar</b>, so their sides are in proportion, and the ratio of any two sides is the same in both, however big or small the triangles are. Those ratios therefore depend on θ alone, and we give them names. With the sides named relative to θ (Figure 1):</p>
<p style="text-align:center">sin θ = opp/hyp &nbsp;&nbsp; cos θ = adj/hyp &nbsp;&nbsp; tan θ = opp/adj</p>
<p>The other three are their reciprocals: csc θ = hyp/opp, sec θ = hyp/adj, cot θ = adj/opp. Two relations follow straight from the definitions and save a lot of work: <b>tan θ = sin θ / cos θ</b>, and, by Pythagoras applied to opp² + adj² = hyp², <b>sin²θ + cos²θ = 1</b>.</p>
{f1}
<p>Because the hypotenuse is the longest side, sin θ and cos θ of an acute angle are always between 0 and 1. tan θ can be any positive number: it is small for a shallow angle and grows without bound as θ approaches 90°. A useful check on any answer is to ask whether it fits that picture.</p>
<h2 id="deep-solve">Solving a right triangle</h2>
<p>To <b>solve</b> a triangle is to find every side and angle. In a right triangle you need just two facts besides the right angle, and at least one of them must be a side. The plan is always the same: draw it, mark θ, label the three sides relative to θ, and pick the ratio that links what you know with what you want.</p>
<ul>
<li><b>An angle and a side:</b> use sin, cos or tan to get the other sides, and 90° minus the angle to get the third angle.</li>
<li><b>Two sides:</b> use Pythagoras for the third side and an inverse function (sin⁻¹, cos⁻¹ or tan⁻¹) for an angle.</li>
</ul>
<p><b>Angles of elevation and depression</b> are both measured from the <b>horizontal</b>: up to an object for elevation, down for depression. Looking up from A to B and down from B to A give the same angle, because the two horizontals are parallel.</p>
<h2 id="deep-rt-ex">More worked examples</h2>
<p><b>A.</b> A right triangle has hypotenuse 10 and an angle of 35°. The side opposite 35° is 10 sin 35° ≈ <b>5.74</b>, the side adjacent is 10 cos 35° ≈ <b>8.19</b>, and the other angle is <b>55°</b>. Check: 5.74² + 8.19² ≈ 100.</p>
<p><b>B.</b> A 6 m ladder leans against a wall at 70° to the ground. Its top is 6 sin 70° ≈ <b>5.64 m</b> up the wall and its foot is 6 cos 70° ≈ <b>2.05 m</b> from the wall.</p>
<p><b>C.</b> From the top of a 120 m cliff, a boat is seen at an angle of depression of 18°. The angle of elevation from the boat to the cliff top is also 18°, so tan 18° = 120/d and d = 120/tan 18° ≈ <b>369 m</b>.</p>
<p><b>D.</b> If θ is acute and sin θ = 3/5, draw a triangle with opp = 3 and hyp = 5. Then adj = √(25 − 9) = 4, so cos θ = 4/5, tan θ = 3/4, csc θ = 5/3, sec θ = 5/4, cot θ = 4/3. Knowing one ratio of an acute angle fixes all six.</p>
'''

# ============ Topic 2: any angle ============
s = ''
cx, cy, R = 170, 140, 105
s += axes(cx, cy, R + 15)
px, py = cx - 3 * 22, cy - 4 * 22
s += L(cx, cy, px, py, 'c1') + L(px, py, px, cy, 'gh') + dot(px, py, 'dt2')
s += arc(cx, cy, 30, 0, 126.87, 'c2') + tx(cx + 22, cy - 34, 'θ', 'ti', 'start')
s += tx(px - 6, py - 8, 'P(−3, 4)', 'ti', 'end') + tx((cx + px) / 2 + 12, (cy + py) / 2 - 4, 'r = 5', 'tx', 'start')
s += tx(px + 4, cy + 16, 'x = −3', 'sm', 'middle') + tx(px - 6, (py + cy) / 2 + 4, 'y = 4', 'sm', 'end')
s += tx(cx + R + 18, cy + 4, 'x', 'sm', 'start') + tx(cx, cy - R - 18, 'y', 'sm')
# ASTC chart
qx, qy = 500, 140
s += axes(qx, qy, 100) + tx(qx, 28, 'Which functions are positive', 'ti')
for (dx, dy, a, b) in ((1, -1, 'All', 'six positive'), (-1, -1, 'Sin', 'sin, csc'), (-1, 1, 'Tan', 'tan, cot'), (1, 1, 'Cos', 'cos, sec')):
    s += tx(qx + dx * 50, qy + dy * 50 - 4, a, 'ti') + tx(qx + dx * 50, qy + dy * 50 + 14, b, 'sm')
s += tx(qx + 50, qy - 82, 'I', 'sm') + tx(qx - 50, qy - 82, 'II', 'sm') + tx(qx - 50, qy + 92, 'III', 'sm') + tx(qx + 50, qy + 92, 'IV', 'sm')
f2 = fig(s, 660, 260, 'A point P at minus 3, 4 on the terminal side of an angle theta in quadrant two, with r equal to 5; and a chart of the four quadrants showing which trigonometric functions are positive in each',
         '<b>Figure 2.</b> Left: any point on the terminal side gives the six values from x, y and r; here sin θ = 4/5, cos θ = −3/5, tan θ = −4/3. Right: the signs follow from the signs of x and y. A common memory aid reads the quadrants I to IV as "All Students Take Calculus".')
T['pc:trigonometric-functions-of-any-angle'] = f'''
<h2 id="deep-any">From triangles to any angle</h2>
<p>A right triangle can only hold acute angles, but rotations come in every size: 120°, 270°, −45°, 1000°. To define sine and cosine for all of them, put θ in standard position, pick <b>any point P(x, y) other than the origin</b> on its terminal side, and let r = √(x² + y²) be its distance from the origin. Then</p>
<p style="text-align:center">sin θ = y/r &nbsp;&nbsp; cos θ = x/r &nbsp;&nbsp; tan θ = y/x &nbsp;&nbsp; csc θ = r/y &nbsp;&nbsp; sec θ = r/x &nbsp;&nbsp; cot θ = x/y</p>
<p>For an acute angle, x is the adjacent side, y the opposite side and r the hypotenuse of a right triangle, so nothing changes. What is new is that x and y can now be <b>negative</b>, which gives the functions signs. r is a distance and is never negative.</p>
{f2}
<p>The choice of point does not matter. A point twice as far out has x, y and r all doubled, so every ratio is unchanged. Choosing r = 1 puts P on the unit circle, where (x, y) = (cos θ, sin θ): the unit-circle definition from Unit 4 is this same definition with the most convenient point.</p>
<h2 id="deep-signs">Signs by quadrant</h2>
<p>Since r &gt; 0, the sign of sin θ is the sign of y and the sign of cos θ is the sign of x. tan θ = y/x is positive when x and y agree in sign (Quadrants I and III). The reciprocals share signs with the functions they flip. The chart in Figure 2 summarizes it, but it is worth being able to rebuild it from "x is positive to the right, y is positive upward".</p>
<h2 id="deep-quadrantal">Quadrantal angles</h2>
<p>When the terminal side lies on an axis, one of x and y is zero, and any function with that coordinate in its denominator is <b>undefined</b>. Using the unit-circle points (1, 0), (0, 1), (−1, 0), (0, −1) for 0°, 90°, 180°, 270°: sin 90° = 1, cos 90° = 0, tan 90° undefined; sin 180° = 0, cos 180° = −1, tan 180° = 0, csc 180° undefined.</p>
<h2 id="deep-any-ex">More worked examples</h2>
<p><b>A.</b> P(−3, 4) is on the terminal side of θ (Figure 2). r = 5, so sin θ = 4/5, cos θ = −3/5, tan θ = −4/3, csc θ = 5/4, sec θ = −5/3, cot θ = −3/4.</p>
<p><b>B.</b> tan θ = 5/12 and θ is in Quadrant III. In Quadrant III both x and y are negative, so take x = −12, y = −5. Then r = 13, sin θ = <b>−5/13</b> and cos θ = <b>−12/13</b>.</p>
<p><b>C.</b> θ = 270°. Use P(0, −1): sin θ = −1, cos θ = 0, tan θ undefined, csc θ = −1, sec θ undefined, cot θ = 0.</p>
<p><b>D.</b> Is sin 200° positive or negative? 200° is in Quadrant III, where y &lt; 0, so sin 200° is <b>negative</b>. Signs can be settled before any arithmetic.</p>
'''

# ============ Topic 3: reference angles ============
s = tx(330, 24, 'The reference angle is always measured to the x axis', 'ti')
for i, (ang, ref, q, rule) in enumerate(((150, 30, 'Quadrant II', "θ′ = 180° − θ"), (225, 45, 'Quadrant III', "θ′ = θ − 180°"), (300, 60, 'Quadrant IV', "θ′ = 360° − θ"))):
    cx, cy = 110 + i * 220, 140
    s += axes(cx, cy, 80)
    ex, ey = cx + 72 * math.cos(D(ang)), cy - 72 * math.sin(D(ang))
    s += L(cx, cy, ex, ey, 'c1') + arc(cx, cy, 22, 0, ang, 'c2')
    near = 180 if ang < 270 else 360
    a0, a1 = (ang, 180) if ang < 180 else ((180, ang) if ang < 270 else (ang, 360))
    s += arc(cx, cy, 44, a0, a1, 'c3')
    mid = (a0 + a1) / 2
    s += tx(cx + 60 * math.cos(D(mid)), cy - 60 * math.sin(D(mid)) + 4, '%d°' % ref, 'ti')
    s += tx(cx + 26, cy - 26, 'θ = %d°' % ang, 'sm', 'start')
    s += tx(cx, 244, q + ':  ' + rule, 'sm')
f3 = fig(s, 660, 256, 'Three angles, 150, 225 and 300 degrees, each with its reference angle of 30, 45 and 60 degrees marked between the terminal side and the x axis',
         '<b>Figure 3.</b> The reference angle θ′ (pink) is the acute angle between the terminal side and the nearer part of the x axis. Each function of θ equals the same function of θ′, with the sign fixed by the quadrant.')
T['pc:reference-angles'] = f'''
<h2 id="deep-ref">One quadrant does all the work</h2>
<p>The terminal sides of 150°, 210° and 330° are mirror images of the terminal side of 30° across the axes. Mirror images have the same distance from the axes, so the points where they cross the unit circle have the same coordinates <b>up to sign</b>. That means every trigonometric value of any angle is a first-quadrant value with a sign attached. The <b>reference angle</b> θ′ is the acute angle that tells you which first-quadrant value to use (Figure 3).</p>
{f3}
<p>To find it, first replace θ by a coterminal angle between 0° and 360° (0 and 2π). Then:</p>
<div class="cm-tw"><table><thead><tr><th>θ in</th><th>degrees</th><th>radians</th></tr></thead><tbody>
<tr><td>Quadrant I</td><td>θ′ = θ</td><td>θ′ = θ</td></tr>
<tr><td>Quadrant II</td><td>θ′ = 180° − θ</td><td>θ′ = π − θ</td></tr>
<tr><td>Quadrant III</td><td>θ′ = θ − 180°</td><td>θ′ = θ − π</td></tr>
<tr><td>Quadrant IV</td><td>θ′ = 360° − θ</td><td>θ′ = 2π − θ</td></tr>
</tbody></table></div>
<p>The whole method is three steps: <b>(1)</b> find the reference angle, <b>(2)</b> evaluate the function at the reference angle, <b>(3)</b> attach the sign from θ's quadrant. Keep steps 2 and 3 separate. The reference angle is always positive and acute, so step 2 always gives a positive number; all the sign information comes from step 3.</p>
<p>The most common mistake is measuring to the y axis. For 150° that gives 60° instead of 30°, and sin 150° would come out as √3/2 instead of the correct 1/2.</p>
<h2 id="deep-ref-ex">More worked examples</h2>
<p><b>A.</b> cos 210°. Reference angle 210° − 180° = 30°; cos 30° = √3/2; Quadrant III, where cosine is negative. So cos 210° = <b>−√3/2</b>.</p>
<p><b>B.</b> sin(5π/4). Reference angle 5π/4 − π = π/4; sin(π/4) = √2/2; Quadrant III, sine negative: <b>−√2/2</b>.</p>
<p><b>C.</b> tan(−60°). Coterminal angle −60° + 360° = 300°, Quadrant IV, reference angle 60°, tan 60° = √3, tangent negative in IV: <b>−√3</b>.</p>
<p><b>D.</b> sec 495°. 495° − 360° = 135°, Quadrant II, reference angle 45°. cos 45° = √2/2, so sec 45° = √2, and secant is negative in II: <b>−√2</b>.</p>
<p><b>E.</b> Reference angles work for non-special angles too. For θ = 4 radians: π ≈ 3.14 &lt; 4 &lt; 3π/2 ≈ 4.71, so θ is in Quadrant III with θ′ = 4 − π ≈ 0.858. sin 4 = −sin 0.858 ≈ <b>−0.757</b>, which agrees with a calculator in radian mode.</p>
'''

# ============ Topic 4: special angles ============
s = ''
# 45-45-90
a, b = (60, 220), (230, 220)
c = (230, 50)
s += poly((a, b, c), 'ci') + rsq(b[0], b[1], 14, -1, -1)
s += tx(145, 240, '1', 'ti') + tx(242, 140, '1', 'ti', 'start') + tx(132, 126, '√2', 'ti', 'end')
s += tx(98, 212, '45°', 'sm') + tx(222, 96, '45°', 'sm', 'end') + tx(145, 24, 'Half a square', 'ti')
# 30-60-90 inside an equilateral triangle of side 2
base = 360; sc = 85
P0, P1, P2 = (base, 220), (base + 2 * sc, 220), (base + sc, 220 - math.sqrt(3) * sc)
s += poly((P0, P1, P2), 'gh') + poly((P0, (base + sc, 220), P2), 'ci') + rsq(base + sc, 220, 12, -1, -1)
s += tx(base + sc / 2, 240, '1', 'ti') + tx(base + sc + 8, 160, '√3', 'ti', 'start') + tx(base + sc / 2 - 12, 120, '2', 'ti', 'end')
s += tx(base + 30, 212, '60°', 'sm') + tx(base + sc - 5, 220 - math.sqrt(3) * sc + 62, '30°', 'sm', 'end')
s += tx(base + sc, 24, 'Half an equilateral triangle', 'ti') + tx(base + 1.5 * sc + 30, 200, 'side 2', 'sm', 'start')
f4 = fig(s, 660, 256, 'A 45-45-90 triangle with legs 1 and hypotenuse root 2, and a 30-60-90 triangle with sides 1, root 3 and 2 cut from an equilateral triangle of side 2',
         '<b>Figure 4.</b> The two triangles behind every exact value. Cutting a unit square along its diagonal gives legs 1, 1 and hypotenuse √2. Cutting an equilateral triangle of side 2 in half gives sides 1, √3, 2, with the short side opposite 30°.')
T['pc:special-angles-and-exact-values'] = f'''
<h2 id="deep-special">Where the exact values come from</h2>
<p>Most angles have trigonometric values that can only be written as decimals. A few special angles, 30°, 45° and 60° (π/6, π/4, π/3), have values that can be written exactly with square roots, and they appear constantly in calculus, physics and engineering. They all come from the two triangles in Figure 4, so you never need to memorize a table blindly: rebuild a triangle and read off the ratio.</p>
{f4}
<ul>
<li><b>45-45-90.</b> A square of side 1 cut along its diagonal. By Pythagoras the diagonal is √(1 + 1) = √2. So sin 45° = cos 45° = 1/√2 = √2/2 and tan 45° = 1.</li>
<li><b>30-60-90.</b> An equilateral triangle of side 2 has all angles 60°. Its altitude cuts the base into halves of 1 and the top angle into two 30° angles. The altitude is √(4 − 1) = √3. The <b>short side (1) is opposite 30°</b>, the long leg (√3) is opposite 60°, and the hypotenuse is 2.</li>
</ul>
<div class="cm-tw"><table><thead><tr><th>θ</th><th>0°</th><th>30° = π/6</th><th>45° = π/4</th><th>60° = π/3</th><th>90° = π/2</th></tr></thead><tbody>
<tr><td>sin θ</td><td>0</td><td>1/2</td><td>√2/2</td><td>√3/2</td><td>1</td></tr>
<tr><td>cos θ</td><td>1</td><td>√3/2</td><td>√2/2</td><td>1/2</td><td>0</td></tr>
<tr><td>tan θ</td><td>0</td><td>√3/3</td><td>1</td><td>√3</td><td>undefined</td></tr>
</tbody></table></div>
<p>Two patterns make the table easy to check. Reading the sine row as √0/2, √1/2, √2/2, √3/2, √4/2 shows it climbing steadily. The cosine row is the sine row backwards, because the two acute angles of a right triangle are complementary and the side opposite one is adjacent to the other: <b>cos θ = sin(90° − θ)</b>. That is where the "co" in cosine comes from.</p>
<p>Combined with reference angles, these five columns give exact values at every multiple of 30° and 45°: the 16 points of the unit circle from Unit 4.</p>
<h2 id="deep-special-ex">More worked examples</h2>
<p><b>A.</b> 2 sin 30° cos 30° = 2 · (1/2) · (√3/2) = <b>√3/2</b>, which is sin 60°. This is a first glimpse of the double-angle identity in Unit 8.</p>
<p><b>B.</b> sin²45° + cos²60° = (√2/2)² + (1/2)² = 1/2 + 1/4 = <b>3/4</b>.</p>
<p><b>C.</b> tan(π/3) − csc(π/6) = √3 − 1/(1/2) = <b>√3 − 2</b> ≈ −0.27.</p>
<p><b>D.</b> cos(2π/3): reference angle π/3, Quadrant II, cosine negative, so <b>−1/2</b>.</p>
<p><b>E.</b> A 30-60-90 triangle has hypotenuse 10. Scale the 1 : √3 : 2 triangle by 5: the short leg is <b>5</b> and the long leg is <b>5√3 ≈ 8.66</b>.</p>
'''

# ============ Topic 5: domain, range, period ============
s = ''
cx, cy, R = 140, 150, 82
s += axes(cx, cy, R + 20) + '<circle class="ci" cx="%d" cy="%d" r="%d"/>' % (cx, cy, R)
s += L(cx - R, cy - R - 6, cx - R, cy + R + 6, 'gh') + L(cx + R, cy - R - 6, cx + R, cy + R + 6, 'gh')
s += tx(cx - R - 6, cy + 16, '−1', 'sm', 'end') + tx(cx + R + 6, cy + 16, '1', 'sm', 'start')
s += dot(cx, cy - R, 'dt2') + tx(cx, 42, 'at θ = π/2, x = 0: tan and sec undefined', 'sm')
s += tx(cx, 22, 'cos θ = x and sin θ = y stay in [−1, 1]', 'ti')
p = Plot(330, 50, 300, 170, (-math.pi / 2, 3 * math.pi / 2), (-4, 4), True, None, [-2, 0, 2], 'θ', 'y')
for k in (-0.5, 0.5, 1.5):
    p.line(k * math.pi, -4, k * math.pi, 4, 'gh')
p.curve(math.tan, -math.pi / 2 + 0.01, math.pi / 2 - 0.01, 200, 'c1')
p.curve(math.tan, math.pi / 2 + 0.01, 3 * math.pi / 2 - 0.01, 200, 'c1')
p.txt(p.X(0), 236, '0', 'sm').txt(p.X(math.pi), 236, 'π', 'sm').txt(p.X(math.pi / 2), 236, 'π/2', 'sm').txt(p.X(-math.pi / 2) + 8, 236, '−π/2', 'sm')
s += p.s + tx(480, 22, 'y = tan θ repeats every π', 'ti')
f5 = fig(s, 660, 250, 'The unit circle showing that x and y stay between minus 1 and 1, and the graph of y equals tan theta with vertical asymptotes at minus pi over 2, pi over 2 and 3 pi over 2',
         '<b>Figure 5.</b> Left: on the unit circle cos θ = x and sin θ = y, so both are trapped between −1 and 1, and at θ = π/2 the x coordinate is 0, which leaves tan θ and sec θ undefined. Right: tan θ takes every real value on each branch and repeats with period π; the dashed lines are its asymptotes.')
T['pc:domain-range-and-period-of-the-six-functions'] = f'''
<h2 id="deep-drp">Reading the properties off the unit circle</h2>
<p>Each property in the summary table below is a fact about the unit circle, and it is easier to see why each one holds than to memorize them. Put θ in standard position and let P(θ) = (x, y) = (cos θ, sin θ) be the point where its terminal side meets the circle.</p>
{f5}
<ul>
<li><b>Domain.</b> Every angle has a point P(θ), so sine and cosine are defined for all real θ. The others are fractions: tan θ = y/x and sec θ = 1/x fail where x = 0, at θ = π/2 + πk; cot θ = x/y and csc θ = 1/y fail where y = 0, at θ = πk.</li>
<li><b>Range.</b> A point on the unit circle has −1 ≤ x ≤ 1 and −1 ≤ y ≤ 1, so sine and cosine never leave [−1, 1]. Their reciprocals can therefore never be between −1 and 1: the range of sec and csc is (−∞, −1] ∪ [1, ∞). tan θ = y/x is the slope of the terminal side, and a line through the origin can have any slope, so the range of tangent is all real numbers.</li>
<li><b>Period.</b> Adding 2π brings P(θ) back to the same point, so all six functions repeat every 2π. Tangent and cotangent repeat sooner: adding π moves P to the opposite point (−x, −y), which has the same ratio y/x. So tan and cot have period <b>π</b>.</li>
<li><b>Even and odd.</b> The angle −θ is the mirror image of θ across the x axis, so P(−θ) = (x, −y). Cosine keeps its value, cos(−θ) = cos θ (<b>even</b>); sine changes sign, sin(−θ) = −sin θ (<b>odd</b>). Tangent, cosecant and cotangent are odd; secant is even.</li>
</ul>
<p>These facts let you shrink any angle before evaluating: drop multiples of the period, then use parity to remove a minus sign. They also predict the graphs of Unit 6: the waves of sine and cosine oscillate between −1 and 1, and the tangent graph has repeated branches separated by vertical asymptotes, exactly as in Figure 5.</p>
<h2 id="deep-drp-ex">More worked examples</h2>
<p><b>A.</b> Can sin θ = 1.2? No: sine never leaves [−1, 1]. An equation like that has no solution, and a calculator will report an error for sin⁻¹(1.2).</p>
<p><b>B.</b> sin 390° = sin(390° − 360°) = sin 30° = <b>1/2</b>, using period 360° (2π).</p>
<p><b>C.</b> tan 225° = tan(225° − 180°) = tan 45° = <b>1</b>, using tangent's shorter period of 180° (π).</p>
<p><b>D.</b> cos(−π/3) = cos(π/3) = <b>1/2</b> (cosine is even); sin(−π/6) = −sin(π/6) = <b>−1/2</b> (sine is odd).</p>
<p><b>E.</b> Where is sec θ undefined on [0, 2π)? Where cos θ = 0: θ = <b>π/2 and 3π/2</b>.</p>
'''

# ============ Topic 6: calculator and exact forms ============
s = ''
cx, cy, R = 200, 135, 95
s += axes(cx, cy, R + 20) + '<circle class="ci" cx="%d" cy="%d" r="%d"/>' % (cx, cy, R)
yy = cy - 0.6 * R; xx = 0.8 * R
s += L(cx - R - 20, yy, cx + R + 20, yy, 'gh') + tx(cx + R + 24, yy + 4, 'y = 0.6', 'sm', 'start')
s += L(cx, cy, cx + xx, yy, 'c1') + L(cx, cy, cx - xx, yy, 'c3') + dot(cx + xx, yy, 'dt') + dot(cx - xx, yy, 'dt2')
s += arc(cx, cy, 30, 0, 36.87, 'c2') + tx(cx + 40, cy - 8, '36.87°', 'sm', 'start')
s += arc(cx, cy, 20, 0, 143.13, 'c2') + tx(cx - 40, cy - 8, '143.13°', 'sm', 'end')
s += tx(cx, 22, 'sin θ = 0.6 has two answers in one turn', 'ti')
s += tx(440, 70, 'sin⁻¹(0.6) = 36.87°', 'ti', 'start') + tx(440, 90, 'is the only one a calculator gives', 'sm', 'start')
s += tx(440, 130, 'the mirror angle:', 'sm', 'start') + tx(440, 150, '180° − 36.87° = 143.13°', 'ti', 'start')
s += tx(440, 190, 'Both have the same y,', 'sm', 'start') + tx(440, 206, 'so both have sine 0.6.', 'sm', 'start')
f6 = fig(s, 660, 250, 'The unit circle with the horizontal line y equals 0.6 meeting it at two points, at angles 36.87 degrees and 143.13 degrees',
         '<b>Figure 6.</b> The inverse-sine key returns one angle, between −90° and 90°. A horizontal line meets the unit circle twice, so in one full turn sin θ = 0.6 has a second solution, 180° − 36.87° = 143.13°.')
T['pc:evaluating-with-a-calculator-and-exact-forms'] = f'''
<h2 id="deep-calc">When to use a calculator, and how not to be fooled by it</h2>
<p>A calculator gives decimals for any angle, and that is what you want for measurements: heights, distances, forces. An exact value like √3/2 is what you want when the angle is special and the answer will be used again, because a rounded decimal carries its error into everything after it. Good practice is to keep exact forms until the last line and round once.</p>
<p><b>Mode.</b> The calculator does not know whether "30" means degrees or radians. In degree mode sin 30 = 0.5; in radian mode sin 30 ≈ −0.988, because it is the sine of 30 radians, almost five turns. Both look like reasonable numbers. Before each problem, check: a degree problem needs degree mode, an angle written with π or no unit needs radian mode, and sin 30 = 0.5 is a two-second test.</p>
<p><b>Reciprocal functions.</b> Most calculators have no csc, sec or cot keys. Compute the reciprocal of sin, cos or tan: csc 40° = 1/sin 40° ≈ 1/0.6428 ≈ 1.556. <b>Do not</b> use the sin⁻¹ key for this: sin⁻¹ is the inverse function (it returns an angle), not the reciprocal.</p>
{f6}
<p><b>Inverse keys return one angle.</b> sin⁻¹, cos⁻¹ and tan⁻¹ each give a single answer from a fixed range (Unit 7 explains why). For an acute angle in a right triangle that is exactly what you want. For an angle anywhere in a full turn there is usually a second answer, which you get from the reference-angle picture (Figure 6): the second sine solution is 180° − θ, the second cosine solution is 360° − θ, and the second tangent solution is θ + 180°.</p>
<h2 id="deep-exact">Writing exact forms cleanly</h2>
<p>Exact answers are usually written with no square root in the denominator. To <b>rationalize</b>, multiply top and bottom by the root: 1/√3 = √3/3, 2/√2 = 2√2/2 = √2. Simplify roots fully (√12 = 2√3) and combine like terms. To check an exact answer against a calculator, evaluate both: √3/2 ≈ 0.8660 and sin 60° ≈ 0.8660.</p>
<h2 id="deep-calc-ex">More worked examples</h2>
<p><b>A.</b> cot 1.2 (radians). In radian mode tan 1.2 ≈ 2.572, so cot 1.2 ≈ 1/2.572 ≈ <b>0.389</b>.</p>
<p><b>B.</b> sec 3 (radians). cos 3 ≈ −0.990, so sec 3 ≈ <b>−1.010</b>. The negative sign fits: 3 radians is just short of π, in Quadrant II, where cosine is negative.</p>
<p><b>C.</b> Find all θ in [0°, 360°) with sin θ = 0.6. sin⁻¹(0.6) ≈ 36.87°, and sine is also positive in Quadrant II, so θ ≈ <b>36.87° or 143.13°</b>.</p>
<p><b>D.</b> Write sec 30° exactly. cos 30° = √3/2, so sec 30° = 2/√3 = <b>2√3/3</b>.</p>
'''

U = '''
<h2 id="deep-unit">How to use this unit</h2>
<p>Unit 5 defines the six trigonometric functions and shows how to evaluate them exactly or with a calculator. The same functions are defined three compatible ways, by right triangles, by a point on the terminal side, and by the unit circle, and most problems are easy once you pick the right one. Each topic below opens with a full explanation with figures, followed by the reference summary, worked examples, common mistakes and a flashcard deck. Work through them in order.</p>
<ol>
<li><b>Right Triangle Trigonometry.</b> The six ratios, why they depend only on the angle, solving right triangles, angles of elevation and depression.</li>
<li><b>Trigonometric Functions of Any Angle.</b> The (x, y, r) definitions, signs by quadrant, quadrantal angles.</li>
<li><b>Reference Angles.</b> Reducing any angle to an acute one and attaching the sign.</li>
<li><b>Special Angles and Exact Values.</b> The 45-45-90 and 30-60-90 triangles and the exact-value table.</li>
<li><b>Domain, Range and Period.</b> Where each function is defined, what values it takes, how often it repeats, and even/odd symmetry.</li>
<li><b>Evaluating with a Calculator and Exact Forms.</b> Mode, reciprocal functions, inverse keys, rationalizing.</li>
</ol>
<p><b>What to be able to do when you finish.</b> Solve any right triangle; find all six values from one value and a quadrant; give exact values at every multiple of 30° and 45° in degrees or radians; and use a calculator correctly, including the second solution an inverse key leaves out.</p>
<p>A word on how it connects: Unit 6 graphs these functions, Unit 7 inverts them, Units 8 and 9 build identities and equations on them, and Unit 10 extends right-triangle methods to any triangle with the laws of sines and cosines.</p>
<div class="cm-meta"><button onclick="openPractice((secById('PC 5') || {}).g, 'PC 5')">Practice unit 5</button></div>
'''

pages = {k: v for k, v in T.items()}
pages['pc:05-trigonometric-functions'] = U
json.dump(pages, open('pc5.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print({k: len(v.split()) for k, v in pages.items()})
