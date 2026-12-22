# builds pc10.json: long-form "in depth" sections for Euler, Pre-Calculus unit 10 (Applications of Trigonometry). Run from this folder.
from pc_draw import *

T = {}
sd = lambda a: math.sin(D(a))
cd = lambda a: math.cos(D(a))
asd = lambda v: math.degrees(math.asin(v))
acd = lambda v: math.degrees(math.acos(v))

# ============ law of sines ============
A, B, C = (90, 200), (330, 200), (250, 60)
s = tri(A, B, C) + L(C[0], C[1], C[0], 200, 'gh') + tx(C[0] - 9, 140, 'h', 'tx', 'end')
s += tx(400, 70, 'One height, two ways:', 'tx', 'start') + tx(400, 96, 'h = b sin A', 'ti', 'start') + tx(400, 118, 'h = a sin B', 'ti', 'start')
s += tx(400, 148, 'so b sin A = a sin B, or', 'tx', 'start') + tx(400, 174, 'a/sin A = b/sin B', 'ti', 'start')
f1 = fig(s, 660, 240, 'A triangle with vertices A, B and C and the height dropped from C to side c, used to show that b sine A equals a sine B',
         '<b>Figure 1.</b> The height from C belongs to two right triangles at once. Writing it both ways gives the law of sines. Side a is always opposite angle A, and so on.')
s = tx(330, 22, 'A = 30°, b = 10: what does side a do?', 'ti')
for i, (a, lab, res) in enumerate(((4, 'a = 4', 'no triangle'), (5, 'a = 5', 'one (right angle)'), (7, 'a = 7', 'two triangles'), (12, 'a = 12', 'one triangle'))):
    ox, oy, k = 30 + (i % 2) * 330, 130 + (i // 2) * 150, 13.5
    Cx, Cy = ox + k * 10 * cd(30), oy - k * 5
    s += L(ox - 6, oy, ox + 285, oy, 'ax') + L(ox, oy, Cx, Cy, 'c1') + tx((ox + Cx) / 2 - 8, (oy + Cy) / 2 - 7, '10', 'sm') + tx(ox + 42, oy - 7, '30°', 'sm')
    if a < 5:
        s += L(Cx, Cy, Cx + k * a * sd(12), Cy + k * a * cd(12), 'c3') + '<path class="gh" fill="none" d="M%.1f,%.1f A%.1f,%.1f 0 0 0 %.1f,%.1f"/>' % (Cx - k * a * sd(55), Cy + k * a * cd(55), k * a, k * a, Cx + k * a * sd(55), Cy + k * a * cd(55))
    else:
        x = math.sqrt(max(a * a - 25, 0))
        pts = [x] if a in (5, 12) else [-x, x]
        for q in pts:
            s += L(Cx, Cy, Cx + k * q, oy, 'c3') + dot(Cx + k * q, oy, 'dt2')
    s += tx(ox + 90, oy + 24, lab, 'ti', 'end') + tx(ox + 104, oy + 24, res, 'sm', 'start')
f2 = fig(s, 660, 318, 'Four attempts to build a triangle with angle 30 degrees and adjacent side 10: side a of length 4 does not reach the base, 5 just touches it, 7 reaches it at two points, and 12 reaches it at one',
         '<b>Figure 2.</b> The ambiguous case. The side a swings from C like a pendulum. The height h = b sin A = 5 is the shortest length that reaches the base; between h and b it reaches in two places.')
b1, c1_ = 12 * sd(65) / sd(40), 12 * sd(75) / sd(40)
a2, b2 = 100 * sd(52) / sd(57), 100 * sd(71) / sd(57)
Bq = asd(10 * .5 / 7); c31, c32 = 7 * sd(150 - Bq) / .5, 7 * sd(Bq - 30) / .5
Bo = asd(5 / 12); co = 12 * sd(150 - Bo) / .5
dm = 500 * sd(28) / sd(12); hm = dm * sd(40)
T['pc:the-law-of-sines'] = f'''
<h2 id="deep-sines">Beyond right triangles</h2>
<p>SOH-CAH-TOA needs a right angle. Most triangles do not have one, so we need laws that work for all of them. Label a triangle so that side a is opposite angle A, side b opposite B and side c opposite C. A triangle has six parts, and three of them (at least one a side) are normally enough to find the rest. Finding all six is called <b>solving the triangle</b>.</p>
{f1}
{eq('<b>a/sin A = b/sin B = c/sin C</b>')}
<p>The proof is in Figure 1. If an angle is obtuse the height falls outside the triangle, but sin(180° − A) = sin A, so the result is the same. A useful consequence: the <b>largest side is opposite the largest angle</b>.</p>
<h2 id="deep-sines-when">When to use it</h2>
<p>You need one <b>complete pair</b> (a side and its opposite angle) and one more part. That covers AAS and ASA (after finding the third angle from A + B + C = 180°) and SSA. For SAS and SSS there is no complete pair, and you start with the law of cosines.</p>
<h2 id="deep-sines-ssa">The ambiguous case, SSA</h2>
<p>Two sides and an angle <b>not between them</b> do not always fix a triangle. With A acute, compute h = b sin A and compare (Figure 2):</p>
<ul><li>a &lt; h: no triangle.</li><li>a = h: one right triangle.</li><li>h &lt; a &lt; b: <b>two</b> triangles.</li><li>a ≥ b: one triangle.</li></ul>
{f2}
<p>In practice, solve sin B = b sin A / a. If it exceeds 1, there is no solution. Otherwise the calculator gives an acute B₁, and B₂ = 180° − B₁ is a second candidate. Keep it only if <b>A + B₂ &lt; 180°</b>.</p>
<h2 id="deep-sines-ex">Worked examples</h2>
<p><b>A. AAS.</b> A = 40°, B = 65°, a = 12. C = 75°. b = 12 sin 65°/sin 40° = <b>{b1:.2f}</b>; c = 12 sin 75°/sin 40° = <b>{c1_:.2f}</b>.</p>
<p><b>B. ASA.</b> A = 52°, B = 71°, c = 100 m. C = 57°. a = 100 sin 52°/sin 57° = <b>{a2:.1f} m</b>; b = 100 sin 71°/sin 57° = <b>{b2:.1f} m</b>.</p>
<p><b>C. Two triangles.</b> A = 30°, b = 10, a = 7. sin B = 10(0.5)/7 = 0.7143, so B = {Bq:.1f}° or {180 - Bq:.1f}°. Both fit with 30°. First: C = {150 - Bq:.1f}°, c = <b>{c31:.2f}</b>. Second: C = {Bq - 30:.1f}°, c = <b>{c32:.2f}</b>.</p>
<p><b>D. One triangle.</b> A = 30°, b = 10, a = 12. sin B = 5/12, B = {Bo:.1f}° or {180 - Bo:.1f}°. The second plus 30° passes 180°, so it is rejected. C = {150 - Bo:.1f}°, c = <b>{co:.2f}</b>.</p>
<p><b>E. A mountain.</b> From one point the summit is at an elevation of 28°. From 500 m closer it is 40°. In the slanted triangle the angles are 28°, 180° − 40° = 140° and 12°. The distance from the nearer point to the summit is 500 sin 28°/sin 12° = {dm:.0f} m, and the height is {dm:.0f} sin 40° = <b>{hm:.0f} m</b>.</p>
<h2 id="deep-sines-mist">Mistakes to avoid</h2>
<ul><li>Pairing a side with the wrong angle. Opposite, never adjacent.</li><li>Reporting only the calculator’s angle in an SSA problem.</li><li>Rounding an angle early and using it again. Keep the full value in the calculator.</li></ul>
'''

# ============ law of cosines ============
A, B, C = (80, 200), (320, 200), (190, 70)
s = tri(A, B, C) + L(C[0], C[1], C[0], 200, 'gh') + tx(C[0] + 8, 145, 'h = b sin A', 'sm', 'start') + tx(135, 192, 'b cos A', 'sm') + tx(258, 192, 'c − b cos A', 'sm')
s += tx(390, 72, 'Pythagoras on the right-hand triangle:', 'tx', 'start') + tx(390, 98, 'a² = (b sin A)² + (c − b cos A)²', 'tx', 'start') + tx(390, 124, '= b²(sin²A + cos²A) + c² − 2bc cos A', 'tx', 'start') + tx(390, 154, 'a² = b² + c² − 2bc cos A', 'ti', 'start')
f3 = fig(s, 680, 240, 'A triangle with the height from C dividing side c into b cosine A and c minus b cosine A, with the derivation of the law of cosines beside it',
         '<b>Figure 3.</b> Split the triangle by its height and use the Pythagorean theorem on the part that contains side a. The term −2bc cos A is the correction for the angle not being 90°.')
s = tx(330, 22, 'Same two sides, three angles', 'ti')
for i, (an, r) in enumerate(((55, 'a² &lt; b² + c²'), (90, 'a² = b² + c²'), (125, 'a² &gt; b² + c²'))):
    P = (90 + 215 * i, 160); k = 95
    Q = (P[0] + k * 1.0, 160); R = (P[0] + 88 * cd(an), 160 - 88 * sd(an))
    s += L(P[0], P[1], Q[0], Q[1], 'c1') + L(P[0], P[1], R[0], R[1], 'c1') + L(Q[0], Q[1], R[0], R[1], 'c3') + tx(P[0] + 48, 176, 'c', 'sm') + tx((P[0] + R[0]) / 2 - 10, (160 + R[1]) / 2, 'b', 'sm', 'end') + tx((Q[0] + R[0]) / 2 + 10, (160 + R[1]) / 2 - 4, 'a', 'tx', 'start')
    s += tx(P[0] + 46, 200, 'A = %d°' % an, 'ti') + tx(P[0] + 46, 218, r, 'sm')
f4 = fig(s, 660, 230, 'Three triangles with equal sides b and c and angle A of 55, 90 and 125 degrees; the opposite side a grows with the angle',
         '<b>Figure 4.</b> Opening the hinge at A lengthens the opposite side. The sign of b² + c² − a² tells you whether A is acute, right or obtuse.')
a5 = math.sqrt(64 + 121 - 176 * cd(37)); B5 = asd(8 * sd(37) / a5)
C6 = acd((25 + 49 - 100) / 70); A6 = acd((49 + 100 - 25) / 140); B6 = 180 - C6 - A6
d7 = math.sqrt(40 ** 2 + 30 ** 2 - 2 * 40 * 30 * cd(110)); d8 = [math.sqrt(100 + 36 - 120 * cd(x)) for x in (70, 110)]
T['pc:the-law-of-cosines'] = f'''
<h2 id="deep-cos">The Pythagorean theorem with a correction</h2>
{eq('<b>a² = b² + c² − 2bc cos A</b>')}
<p>The same pattern holds for the other two sides. The side on the left is opposite the angle on the right, and the other two sides enclose that angle. When A = 90° the last term vanishes and the Pythagorean theorem is left (Figure 3).</p>
{f3}
<p>Solved for the angle, it reads</p>
{eq('cos A = (b² + c² − a²) / (2bc)')}
<p>Because cos⁻¹ covers 0° to 180°, it finds obtuse angles correctly. The law of sines cannot tell an angle from its supplement, and that is why cosine is the safer tool for angles.</p>
{f4}
<h2 id="deep-cos-how">Procedure</h2>
<ul>
<li><b>SAS:</b> find the third side with the law of cosines. Then find the <b>smaller</b> of the two unknown angles with the law of sines (it must be acute), and the last from 180°.</li>
<li><b>SSS:</b> find the <b>largest</b> angle first (opposite the longest side) with the law of cosines. The other two are then acute, so the law of sines is safe.</li>
<li>Three lengths form a triangle only if the two shorter ones add to more than the longest. If not, the formula gives a cosine outside [−1, 1].</li>
</ul>
<h2 id="deep-cos-ex">Worked examples</h2>
<p><b>A. SAS.</b> b = 8, c = 11, A = 37°. a² = 64 + 121 − 176 cos 37° = {a5 ** 2:.2f}, a = <b>{a5:.2f}</b>. Smaller angle: sin B = 8 sin 37°/{a5:.2f}, B = <b>{B5:.1f}°</b>. C = <b>{143 - B5:.1f}°</b>.</p>
<p><b>B. SSS.</b> Sides 5, 7, 10. Largest angle: cos C = (25 + 49 − 100)/70 = −0.3714, C = <b>{C6:.1f}°</b>. Then cos A = (49 + 100 − 25)/140 gives A = <b>{A6:.1f}°</b>, and B = <b>{B6:.1f}°</b>.</p>
<p><b>C. Two ships.</b> Ships leave a port at the same time on courses 110° apart, at 20 and 15 km/h. After 2 h they have gone 40 and 30 km. d² = 1600 + 900 − 2400 cos 110° = {d7 ** 2:.0f}; d = <b>{d7:.1f} km</b>.</p>
<p><b>D. Diagonals of a parallelogram.</b> Sides 10 and 6 with a 70° angle. One diagonal is opposite 70°: √(136 − 120 cos 70°) = <b>{d8[0]:.2f}</b>. The other is opposite 110°: √(136 − 120 cos 110°) = <b>{d8[1]:.2f}</b>.</p>
<p><b>E. Classify.</b> Sides 6, 8, 11. 6² + 8² − 11² = −21 &lt; 0, so the largest angle is <b>obtuse</b>.</p>
<h2 id="deep-cos-mist">Mistakes to avoid</h2>
<ul><li>Working out (b² + c² − 2bc) first and then multiplying by cos A. The cosine multiplies only 2bc.</li><li>Forgetting the square root at the end.</li><li>Using the law of sines for the largest angle and missing that it is obtuse.</li></ul>
'''

# ============ area ============
A, B, C = (80, 190), (320, 190), (170, 66)
s = tri(A, B, C, sides=('', 'b', 'c')) + L(C[0], C[1], C[0], 190, 'gh') + tx(C[0] + 8, 140, 'h = b sin A', 'sm', 'start') + tx(116, 184, 'A', 'sm')
s += tx(390, 84, 'Area = ½ · base · height', 'tx', 'start') + tx(390, 108, '= ½ · c · (b sin A)', 'tx', 'start') + tx(390, 138, 'Area = ½ bc sin A', 'ti', 'start') + tx(390, 164, 'largest when A = 90°', 'sm', 'start')
f5 = fig(s, 660, 226, 'A triangle with base c, side b and the height b sine A, giving the area one half b c sine A',
         '<b>Figure 5.</b> With two sides and the angle between them, the height is b sin A and the area follows at once.')
ar1 = .5 * 9 * 12 * sd(50); ar3 = math.sqrt(11 * 6 * 4)
q1 = .5 * 30 * 40; dg = 50; s2 = (50 + 45 + 35) / 2; q2 = math.sqrt(s2 * (s2 - 50) * (s2 - 45) * (s2 - 35))
T['pc:area-of-a-triangle-and-herons-formula'] = f'''
<h2 id="deep-area">Area without a height</h2>
<p>A = ½ base × height is easy to state and awkward to use, because the height is rarely given. Two other formulas use only the sides and an angle.</p>
{eq('<b>two sides and the included angle: Area = ½ ab sin C = ½ bc sin A = ½ ac sin B</b>')}
{f5}
{eq('<b>three sides (Heron): Area = √( s(s − a)(s − b)(s − c) ), &nbsp; s = ½(a + b + c)</b>')}
<p><b>Where Heron’s formula comes from.</b> Square the first formula: 16·Area² = 4a²b² sin²C = 4a²b²(1 − cos²C). The law of cosines gives 2ab cos C = a² + b² − c², so</p>
{eq('16·Area² = (2ab)² − (a² + b² − c²)² = [(a + b)² − c²][c² − (a − b)²]')}
<p>Factor each bracket as a difference of squares: (a + b + c)(a + b − c)(c + a − b)(c − a + b) = (2s)(2s − 2c)(2s − 2b)(2s − 2a). Divide by 16 and take the root.</p>
<p>If the three lengths cannot form a triangle, one factor is negative and the root does not exist: a built-in check.</p>
<h2 id="deep-area-which">Which one?</h2>
<ul><li><b>SAS:</b> ½ab sin C directly.</li><li><b>SSS:</b> Heron.</li><li><b>AAS or ASA:</b> find a second side with the law of sines, then use ½ab sin C.</li><li><b>Coordinates:</b> for vertices (x₁, y₁), (x₂, y₂), (x₃, y₃), Area = ½ |x₁(y₂ − y₃) + x₂(y₃ − y₁) + x₃(y₁ − y₂)|.</li><li><b>Any polygon:</b> cut it into triangles along diagonals.</li></ul>
<h2 id="deep-area-ex">Worked examples</h2>
<p><b>A.</b> Sides 9 and 12 with a 50° angle between them: ½(9)(12) sin 50° = <b>{ar1:.2f}</b>.</p>
<p><b>B.</b> Sides 13, 14, 15: s = 21, Area = √(21·8·7·6) = √7056 = <b>84</b>. The height onto the side of 14 is 2(84)/14 = <b>12</b>.</p>
<p><b>C.</b> Sides 5, 7, 10: s = 11, Area = √(11·6·4·1) = √264 = <b>{ar3:.2f}</b>. Check with the angle C = {C6:.1f}° found earlier: ½(5)(7) sin {C6:.1f}° = {.5 * 35 * sd(C6):.2f} ✓.</p>
<p><b>D. A field.</b> A four-sided field has sides 30 and 40 m meeting at a right angle, and other sides 45 and 35 m. The diagonal joining the ends of the first two is √(30² + 40²) = 50 m. Areas: ½(30)(40) = {q1:.0f} m² and, by Heron with sides 50, 45, 35 and s = {s2:.0f}, {q2:.0f} m². Total <b>{q1 + q2:.0f} m²</b>.</p>
<p><b>E. Find the angle.</b> Two sides are 8 and 10 and the area is 20. sin C = 20/40 = ½, so C = <b>30° or 150°</b>. Both triangles exist and have the same area.</p>
<p><b>F. Coordinates.</b> (1, 1), (5, 2), (2, 6): ½ |1(2 − 6) + 5(6 − 1) + 2(1 − 2)| = ½ |−4 + 25 − 2| = <b>9.5</b>.</p>
'''

# ============ vectors ============
s = ''
p = plot(40, 34, 260, 200, (0, 6.5), (0, 5), ints(0, 6), ints(0, 5))
X, Y = p.X, p.Y
s += p.s + arr(X(0), Y(0), X(4), Y(1), TEAL) + arr(X(4), Y(1), X(6), Y(4), PINK) + arr(X(0), Y(0), X(6), Y(4), AMB, 3)
s += L(X(0), Y(0), X(2), Y(3), 'gh') + L(X(2), Y(3), X(6), Y(4), 'gh') + tx(X(2.4), Y(.25), 'u = ⟨4, 1⟩', 'sm') + tx(X(5.1), Y(2.1), 'v', 'ti', 'start') + tx(X(2.6), Y(2.15), 'u + v', 'ti')
cx, cy = 400, 200
Vx, Vy = cx + 150, cy - 112
s += arr(cx, cy, Vx, Vy, AMB, 3) + arr(cx, cy, Vx, cy, TEAL) + arr(Vx, cy, Vx, Vy, PINK) + tx(cx + 75, cy + 18, '|v| cos θ', 'sm') + tx(Vx + 8, cy - 50, '|v| sin θ', 'sm', 'start') + tx(cx + 60, cy - 64, 'v', 'ti') + tx(cx + 40, cy - 8, 'θ', 'sm')
s += tx(170, 22, 'tip to tail', 'ti') + tx(480, 60, 'components', 'ti')
f6 = fig(s, 660, 262, 'Left, vector u equals 4, 1 followed by vector v equals 2, 3 giving the sum 6, 4. Right, a vector split into a horizontal component, length times cosine theta, and a vertical component, length times sine theta',
         '<b>Figure 6.</b> Left: place v at the tip of u; the sum goes from start to finish. In components, ⟨4, 1⟩ + ⟨2, 3⟩ = ⟨6, 4⟩. Right: any vector is the sum of its horizontal and vertical components.')
gx, gy = 40 * cd(45), 300 + 40 * sd(45)
g, gd = math.hypot(gx, gy), math.degrees(math.atan2(gx, gy))
va = acd((3 * 5 + 4 * 12) / (5 * 13))
T2 = 200 / (sd(45) / cd(45) * cd(30) + sd(30)); T1 = T2 * cd(30) / cd(45)
T['pc:vectors-in-the-plane'] = f'''
<h2 id="deep-vec">Size and direction together</h2>
<p>Temperature and mass are <b>scalars</b>: one number each. Force, velocity and displacement also have a direction. They are <b>vectors</b>, drawn as arrows. Two arrows of the same length and direction are the same vector, wherever they are placed.</p>
<p>In components, v = ⟨v₁, v₂⟩ says how far to go right and how far up. From P(x₁, y₁) to Q(x₂, y₂) the vector is ⟨x₂ − x₁, y₂ − y₁⟩, end minus start.</p>
{f6}
<h2 id="deep-vec-ops">Operations</h2>
<ul>
<li><b>Length:</b> |v| = √(v₁² + v₂²).</li>
<li><b>Sum:</b> ⟨u₁ + v₁, u₂ + v₂⟩. <b>Difference:</b> u − v goes from the tip of v to the tip of u.</li>
<li><b>Scalar multiple:</b> cv = ⟨cv₁, cv₂⟩, |c| times as long, reversed if c &lt; 0.</li>
<li><b>Unit vector:</b> v/|v| has length 1 and the direction of v. The standard ones are i = ⟨1, 0⟩ and j = ⟨0, 1⟩, so ⟨3, −4⟩ = 3i − 4j.</li>
<li><b>From length and angle:</b> v = ⟨|v| cos θ, |v| sin θ⟩. <b>Back again:</b> tan θ = v₂/v₁, with the quadrant taken from the signs. If v₁ &lt; 0, add 180° to the calculator’s tan⁻¹.</li>
</ul>
<h2 id="deep-vec-dot">The dot product</h2>
{eq('u · v = u₁v₁ + u₂v₂ = |u| |v| cos θ')}
<p>The result is a number, not a vector. The two forms agree because of the law of cosines on the triangle with sides u, v and u − v. Uses: the <b>angle</b> between vectors, cos θ = u·v/(|u||v|); a test for <b>perpendicular</b> vectors, u·v = 0; and the <b>component of u along v</b>, u·v/|v|.</p>
<h2 id="deep-vec-ex">Worked examples</h2>
<p><b>A.</b> From P(2, −1) to Q(5, 3): v = <b>⟨3, 4⟩</b>, |v| = <b>5</b>, unit vector <b>⟨0.6, 0.8⟩</b>.</p>
<p><b>B.</b> u = ⟨4, 1⟩, v = ⟨2, 3⟩: 2u − 3v = ⟨8 − 6, 2 − 9⟩ = <b>⟨2, −7⟩</b>.</p>
<p><b>C.</b> Direction of ⟨−3, 3⟩: the calculator gives tan⁻¹(−1) = −45°, but the vector is in QII, so θ = <b>135°</b>.</p>
<p><b>D.</b> Angle between ⟨3, 4⟩ and ⟨5, 12⟩: cos θ = (15 + 48)/(5·13) = 63/65, θ = <b>{va:.1f}°</b>.</p>
<p><b>E. Perpendicular?</b> ⟨6, −4⟩ · ⟨2, 3⟩ = 12 − 12 = 0. <b>Yes</b>.</p>
<p><b>F. A plane in the wind.</b> A plane flies due north at 300 km/h through air moving toward the northeast at 40 km/h. Velocity over the ground: ⟨40 cos 45°, 300 + 40 sin 45°⟩ = ⟨{gx:.1f}, {gy:.1f}⟩. Ground speed <b>{g:.1f} km/h</b>, directed <b>{gd:.1f}° east of north</b>.</p>
<p><b>G. Two ropes.</b> A 200 N weight hangs from ropes at 45° (left) and 30° (right) above the horizontal. The vectors must add to zero: T₁ cos 45° = T₂ cos 30° and T₁ sin 45° + T₂ sin 30° = 200. So T₂ = <b>{T2:.1f} N</b> and T₁ = <b>{T1:.1f} N</b>. The steeper rope carries more.</p>
<h2 id="deep-vec-mist">Mistakes to avoid</h2>
<ul><li>Adding lengths: |u + v| is less than |u| + |v| unless they point the same way.</li><li>Subtracting in the wrong order. It is end minus start.</li><li>Trusting tan⁻¹ for the quadrant.</li></ul>
'''

U = '''
<h2 id="deep-unit">How to use this unit</h2>
<p>Unit 10 uses trigonometry on triangles of any shape, and then introduces vectors, the language of physics and engineering. The first skill is always the same: write down what you know, name the case (AAS, ASA, SSA, SAS, SSS), and let the case choose the formula. Each topic opens with a full explanation, figures and worked examples; the short notes and the worked-example bank follow.</p>
<ol>
<li><b>The Law of Sines.</b> AAS and ASA, and the ambiguous SSA case with none, one or two triangles.</li>
<li><b>The Law of Cosines.</b> SAS and SSS, and a test for acute, right or obtuse.</li>
<li><b>Area of a Triangle and Heron’s Formula.</b> Area from two sides and an angle, from three sides, and from coordinates.</li>
<li><b>Vectors in the Plane.</b> Components, length and direction, unit vectors, the dot product, wind and force problems.</li>
</ol>
<p><b>What to be able to do when you finish.</b> Solve any triangle from three given parts, say how many solutions there are, find any triangle’s area, and add, scale, resolve and compare vectors.</p>
<div class="cm-meta"><button onclick="openPractice((secById('PC 10') || {}).g, 'PC 10')">Practice unit 10</button></div>
'''
T['pc:10-applications-of-trigonometry'] = U
save(10, T)
