# builds force3d.html: long chapter notes for Varignon, Ch 2B (Art. 2/7: rectangular components in 3D, dot product). Run from this folder.
import math
from figsx import *

D = math.radians
acosd = lambda c: math.degrees(math.acos(c))

# ---------- numbers ----------
# Example 1: 100 N from O toward A(3, 4, 5)
F1 = 100.0; A1 = (3.0, 4.0, 5.0)
L1 = math.sqrt(sum(c * c for c in A1)); n1 = tuple(c / L1 for c in A1); F1v = tuple(F1 * c for c in n1)
ang1 = tuple(acosd(c) for c in n1)
# Example 2: cable from A(0, 0, 6) to B(2, 3, 0), T = 5 kN
T2 = 5.0; d2 = (2.0, 3.0, -6.0); L2 = math.sqrt(sum(c * c for c in d2)); T2v = tuple(T2 * c / L2 for c in d2)
# Example 3: two angles
F3, ph3, th3 = 800.0, 30.0, 40.0
Fz3 = F3 * math.sin(D(ph3)); Fxy3 = F3 * math.cos(D(ph3)); Fx3 = Fxy3 * math.cos(D(th3)); Fy3 = Fxy3 * math.sin(D(th3))
# Example 5: projection of F1 on OB, B(6, 6, 2)
B5 = (6.0, 6.0, 2.0); L5 = math.sqrt(sum(c * c for c in B5)); n5 = tuple(c / L5 for c in B5)
Fp5 = sum(a * b for a, b in zip(F1v, n5)); ang5 = acosd(Fp5 / F1)
# Example 6: angle between two cables from A(0, 0, 6) to B(2, 3, 0) and C(-3, 2, 0)
d6 = (-3.0, 2.0, -6.0)
cos6 = sum(a * b for a, b in zip(d2, d6)) / (L2 * math.sqrt(sum(c * c for c in d6))); ang6 = acosd(cos6)

# ---------- oblique projection: x toward the viewer (down-left), y right, z up ----------
def proj(ox, oy, S, k=0.55, a=35):
    def P(x, y, z):
        return (ox + S * (y - k * x * math.cos(D(a))), oy - S * (z - k * x * math.sin(D(a))))
    return P

def axes3(P, L, lab=True):
    s = ''
    for v, name in (((L, 0, 0), 'x'), ((0, L, 0), 'y'), ((0, 0, L), 'z')):
        a, b2 = P(0, 0, 0), P(*v)
        s += carrow(a[0], a[1], b2[0], b2[1], '#94a3b8', 1.4, 6)
        if lab:
            s += t(b2[0] + (-10 if name == 'x' else 6), b2[1] + (12 if name == 'x' else (4 if name == 'y' else -4)), name, 'sm', 'end' if name == 'x' else 'start')
    return s

def dl(P, a, b2, color='#64748b'):
    p, q = P(*a), P(*b2)
    return col(p[0], p[1], q[0], q[1], color, 1, '4 3')

# ---------- Figure 1: components and direction angles ----------
b = t(20, 26, 'A force along OA: its components and direction angles', 'ti')
P = proj(250, 196, 25)
b += axes3(P, 6)
x, y, z = A1
# dashed box
for a_, b_ in (((x, 0, 0), (x, y, 0)), ((0, y, 0), (x, y, 0)), ((x, y, 0), (x, y, z)), ((0, 0, z), (x, 0, z)), ((0, 0, z), (0, y, z)), ((x, 0, z), (x, y, z)), ((0, y, z), (x, y, z)), ((x, 0, 0), (x, 0, z)), ((0, y, 0), (0, y, z))):
    b += dl(P, a_, b_)
O = P(0, 0, 0); Ap = P(x, y, z)
b += carrow(O[0], O[1], Ap[0], Ap[1], PINK, 2.8) + ct((O[0] + Ap[0]) / 2 + 4, (O[1] + Ap[1]) / 2 + 22, 'F', PINK, 'start', 13, True) + circle(Ap[0], Ap[1], 3, 'dt') + t(Ap[0] + 6, Ap[1] - 8, 'A(3, 4, 5) m', 'sm')
for v, c in (((x, 0, 0), SKY), ((0, y, 0), SKY), ((0, 0, z), SKY)):
    q = P(*v)
    b += carrow(O[0], O[1], q[0], q[1], c, 2.2)
q = P(x, 0, 0); b += ct(q[0] - 6, q[1] + 16, 'F_x', SKY, 'end', 12, True)
q = P(0, y, 0); b += ct(q[0] - 2, q[1] + 16, 'F_y', SKY, 'middle', 12, True)
q = P(0, 0, z); b += ct(q[0] - 8, q[1] + 4, 'F_z', SKY, 'end', 12, True)
b += circle(O[0], O[1], 3.5, 'dt2') + t(O[0] - 8, O[1] - 6, 'O', 'ti', 'end')
b += t(470, 80, 'Unit vector along OA:', 'sm') + t(470, 100, 'n = (3i + 4j + 5k)/√50', 'ti')
b += t(470, 130, 'Direction cosines:', 'sm') + t(470, 150, 'l = cos θ_x,  m = cos θ_y,  n = cos θ_z', 'sm')
b += t(470, 170, 'l² + m² + n² = 1', 'ti')
b += t(470, 200, 'θ_x = %.1f°, θ_y = %.1f°, θ_z = %.1f°' % ang1, 'sm')
fig1 = fig(1, svg(700, 268, 'Three dimensional axes with a force from the origin O to point A at 3, 4, 5 meters, its x, y and z components, and the dashed box they span', b),
           'A force in space is its size times a unit vector along its line. The components F_x, F_y, F_z are the edges of the box with the force as its diagonal. The angles θ_x, θ_y, θ_z between F and the positive axes are the direction angles; their cosines are the components of the unit vector.')

# ---------- Figure 2: two angles ----------
b = t(20, 26, 'Direction from two angles: elevation φ and azimuth θ', 'ti')
P = proj(230, 196, 0.22)
b += axes3(P, 700)
fv = (Fx3, Fy3, Fz3); fxy = (Fx3, Fy3, 0)
O = P(0, 0, 0); Fp = P(*fv); Fq = P(*fxy)
b += dl(P, fxy, fv) + dl(P, (Fx3, 0, 0), fxy) + dl(P, (0, Fy3, 0), fxy)
b += carrow(O[0], O[1], Fq[0], Fq[1], AMB, 2) + ct(Fq[0] + 6, Fq[1] + 14, 'F_xy = F cos φ', AMB, 'start', 11, True)
b += carrow(O[0], O[1], Fp[0], Fp[1], PINK, 2.8) + ct(Fp[0] + 6, Fp[1] - 6, 'F = 800 N', PINK, 'start', 13, True)
# angle marks
def mid(p, q, f):
    return (p[0] + (q[0] - p[0]) * f, p[1] + (q[1] - p[1]) * f)
m1 = mid(O, Fq, 0.35); m2 = mid(O, Fp, 0.35)
b += path('M %.1f %.1f Q %.1f %.1f %.1f %.1f' % (m1[0], m1[1], m1[0] + 6, (m1[1] + m2[1]) / 2, m2[0], m2[1]), 'ax') + t(m1[0] + 10, (m1[1] + m2[1]) / 2 + 2, 'φ', 'ti')
xa = P(150, 0, 0); m3 = mid(O, Fq, 0.28)
b += path('M %.1f %.1f Q %.1f %.1f %.1f %.1f' % (xa[0], xa[1], (xa[0] + m3[0]) / 2 + 4, (xa[1] + m3[1]) / 2 + 12, m3[0], m3[1]), 'ax') + t((xa[0] + m3[0]) / 2 - 10, (xa[1] + m3[1]) / 2 + 20, 'θ', 'ti', 'end')
b += t(450, 76, 'F_z  = F sin φ', 'ti') + t(450, 100, 'F_xy = F cos φ', 'ti') + t(450, 124, 'F_x  = F cos φ cos θ', 'ti') + t(450, 148, 'F_y  = F cos φ sin θ', 'ti')
b += t(450, 180, 'Resolve twice: first into the vertical', 'sm') + t(450, 196, 'and the horizontal plane, then split', 'sm') + t(450, 212, 'the horizontal part into x and y.', 'sm')
fig2 = fig(3, svg(700, 268, 'A force of 800 newtons at elevation angle phi above the x-y plane and azimuth theta from the x axis, with its projection on the x-y plane', b),
           'When a force is given by an elevation angle φ (above the x-y plane) and an azimuth θ (in the plane, measured from x toward y), resolve in two steps. The vertical component is F sin φ; the horizontal part F cos φ is then split into x and y like a 2D force.')

# ---------- Figure 3: two points (a cable) ----------
b = t(20, 26, 'Direction from two points: a guy cable', 'ti')
P = proj(220, 210, 26)
b += axes3(P, 4.5)
A = (0, 0, 6); B = (2, 3, 0)
Ap, Bp = P(*A), P(*B)
b += col(P(0, 0, 0)[0], P(0, 0, 0)[1], Ap[0], Ap[1], '#cbd5e1', 5)
b += col(Ap[0], Ap[1], Bp[0], Bp[1], ROPE, 1.8)
b += carrow(Ap[0], Ap[1], Ap[0] + (Bp[0] - Ap[0]) * 0.45, Ap[1] + (Bp[1] - Ap[1]) * 0.45, PINK, 2.8) + ct(Ap[0] + (Bp[0] - Ap[0]) * 0.45 + 8, Ap[1] + (Bp[1] - Ap[1]) * 0.45, 'T = 5 kN', PINK, 'start', 13, True)
b += circle(Ap[0], Ap[1], 3.5, 'dt2') + t(Ap[0] - 8, Ap[1], 'A(0, 0, 6)', 'sm', 'end')
b += circle(Bp[0], Bp[1], 3.5, 'dt2') + t(Bp[0] + 8, Bp[1] + 14, 'B(2, 3, 0) m', 'sm')
b += dl(P, (2, 0, 0), (2, 3, 0)) + dl(P, (0, 3, 0), (2, 3, 0))
b += t(430, 80, 'r_AB = r_B − r_A = 2i + 3j − 6k m', 'ti') + t(430, 104, '|r_AB| = √(4 + 9 + 36) = 7 m', 'sm')
b += t(430, 128, 'n_AB = (2i + 3j − 6k)/7', 'ti')
b += t(430, 156, 'T = 5 n_AB', 'sm') + t(430, 176, '= %.3fi + %.3fj − %.3fk kN' % (T2v[0], T2v[1], -T2v[2]), 'ti')
b += t(430, 206, 'start minus end reverses the force:', 'sm') + t(430, 222, 'always end point minus start point', 'sm')
fig3 = fig(2, svg(700, 246, 'A vertical mast from the origin to A at height 6 meters, with a guy cable from A down to an anchor B at 2, 3, 0 meters, carrying a tension of 5 kilonewtons', b),
           'A cable pulls the body it is attached to toward the other end. The tension on the mast at A points from A to B, so its unit vector is (r_B − r_A)/|r_B − r_A|. Choosing points with whole-number distances, as here (2, 3, 6, with length 7), keeps the arithmetic exact.')

# ---------- Figure 4: projection by the dot product ----------
b = t(20, 26, 'The dot product projects a force onto a line', 'ti')
O = (120, 190)
ang = 18
Lp = 380
E = (O[0] + Lp * math.cos(D(ang)), O[1] - Lp * math.sin(D(ang)))
b += col(O[0], O[1], E[0], E[1], '#94a3b8', 1.4) + t(E[0] + 4, E[1], 'line OB', 'sm')
fa = ang + ang5
Fe = (O[0] + 180 * math.cos(D(fa)), O[1] - 180 * math.sin(D(fa)))
proj_len = 180 * math.cos(D(ang5))
Pp = (O[0] + proj_len * math.cos(D(ang)), O[1] - proj_len * math.sin(D(ang)))
b += carrow(O[0], O[1], Fe[0], Fe[1], PINK, 2.8) + ct(Fe[0] - 6, Fe[1] - 6, 'F', PINK, 'end', 13, True)
b += col(Fe[0], Fe[1], Pp[0], Pp[1], '#64748b', 1, '4 3')
b += carrow(O[0], O[1] + 0.5, Pp[0], Pp[1] + 0.5, TEAL, 3.2) + ct((O[0] + Pp[0]) / 2 + 6, (O[1] + Pp[1]) / 2 + 22, 'F_OB = F · n_OB', TEAL, 'middle', 12, True)
b += carrow(O[0], O[1], O[0] + 50 * math.cos(D(ang)), O[1] - 50 * math.sin(D(ang)), AMB, 2.4) + ct(O[0] + 12, O[1] + 30, 'n_OB', AMB, 'start', 11, True)
b += arcp(O[0], O[1], 60, ang, fa, 'ax') + t(O[0] + 66 * math.cos(D((ang + fa) / 2)) + 4, O[1] - 66 * math.sin(D((ang + fa) / 2)), 'α', 'ti')
b += circle(O[0], O[1], 3.5, 'dt2') + t(O[0] - 8, O[1] + 4, 'O', 'ti', 'end')
b += t(470, 150, 'F_OB = F cos α = F · n_OB', 'ti') + t(470, 172, 'here %.1f N, α = %.1f°' % (Fp5, ang5), 'sm')
b += t(470, 200, 'as a vector: (F · n_OB) n_OB', 'sm')
fig4 = fig(4, svg(700, 230, 'A force F from O making an angle alpha with a line OB, and its projection along OB drawn as the shadow of F on the line', b),
           'The scalar component of F along a line is F cos α, where α is the angle between them. With a unit vector n along the line this is simply F · n: multiply matching components and add. The same product with two forces gives the angle between them.')

html = f'''<h4>What this module is for</h4>
<p>Most real structures are three-dimensional: a radio mast held by guy cables, a crane boom, a shelf bracket bolted to a wall, the legs of a tripod. Their forces do not lie in one plane, and drawing a triangle of forces stops working. The way forward is to describe every force by its components along three perpendicular axes, x, y and z, and then let algebra do what geometry did in two dimensions. This article sets up that machinery: unit vectors, two practical ways of writing a force in space, direction cosines, and the dot product, which finds angles and projections. Arts. 2/8 and 2/9 and all of three-dimensional equilibrium in Chapter 3 build on it.</p>
<p>By the end you should be able to write any force in i, j, k form from two points or from two angles, find its direction angles, and use the dot product to find the component of a force along any line and the angle between two lines.</p>

<h4>1. Components and unit vectors</h4>
<p>Use a <b>right-handed</b> set of axes: curl the fingers of your right hand from x toward y and your thumb points along z. With unit vectors i, j, k along x, y, z, any force is</p>
<div class="lb-eq">F = F_x i + F_y j + F_z k, &nbsp;&nbsp; F = √(F_x² + F_y² + F_z²)</div>
<p>Geometrically, F is the diagonal of a rectangular box whose edges are the components (Figure 1). The angles θ_x, θ_y, θ_z between F and the positive x, y and z axes are its <b>direction angles</b>, and F_x = F cos θ_x, F_y = F cos θ_y, F_z = F cos θ_z. Their cosines l, m, n are the <b>direction cosines</b>, and they are just the components of the unit vector along F:</p>
<div class="lb-eq">n_F = l i + m j + n k, &nbsp;&nbsp; F = F n_F, &nbsp;&nbsp; l² + m² + n² = 1</div>
<p>The last relation is Pythagoras for a unit vector. It means only two direction angles are independent: given two, the third follows (up to the sign of its cosine).</p>
''' + fig1 + f'''

<h4>2. Writing a force from two points</h4>
<p>This is the most common case in practice, because drawings give coordinates, not angles. If a force acts along the line from A toward B, its unit vector is the position vector from A to B divided by its length:</p>
<div class="lb-eq">n_AB = (r_B − r_A)/|r_B − r_A| = (Δx i + Δy j + Δz k)/√(Δx² + Δy² + Δz²)</div>
<p>and F = F n_AB. The order matters: <b>end point minus start point</b>. A cable pulls the body it is attached to <i>toward</i> the far end, so the tension on the mast at A in Figure 2 runs from A to B. Writing r_A − r_B gives a force of the right size pointing the wrong way, and every sign downstream is wrong.</p>
''' + fig3 + f'''

<h4>3. Writing a force from two angles</h4>
<p>Sometimes the direction is given by an <b>elevation</b> φ above the horizontal x-y plane and an <b>azimuth</b> θ in that plane, measured from the x axis (Figure 3). Resolve twice. First split F into a vertical part and a horizontal part, then split the horizontal part as in 2D:</p>
<div class="lb-eq">F_z = F sin φ, &nbsp; F_xy = F cos φ, &nbsp; F_x = F cos φ cos θ, &nbsp; F_y = F cos φ sin θ</div>
<p>Always sketch the angles; textbooks and drawings define them in different ways (from the vertical instead of the horizontal, from y instead of x), and the formulas change accordingly. The resolving logic never changes: the side adjacent to an angle gets the cosine.</p>
''' + fig2 + f'''

<h4>4. The dot product</h4>
<p>The <b>dot product</b> (scalar product) of two vectors is</p>
<div class="lb-eq">P · Q = PQ cos α = P_x Q_x + P_y Q_y + P_z Q_z</div>
<p>where α is the angle between them. The component form follows from i · i = j · j = k · k = 1 and i · j = j · k = k · i = 0. It gives two tools that are hard to get any other way in 3D:</p>
<ul>
<li><b>Projection.</b> The component of F along a line with unit vector n is F_n = F · n = F cos α (Figure 4). As a vector it is (F · n) n. This is how you find the part of a cable tension that pulls along a beam, or that acts along a hinge axis.</li>
<li><b>Angle between two lines.</b> cos α = P · Q/(PQ), or n₁ · n₂ for two unit vectors. A zero dot product means the vectors are perpendicular.</li>
</ul>
''' + fig4 + f'''

<h4>5. Common mistakes</h4>
<ul>
<li>Writing r_A − r_B for a force that points from A to B.</li>
<li>Assuming θ_x + θ_y + θ_z = 180°. The rule is l² + m² + n² = 1.</li>
<li>Forgetting to divide by the length: (Δx, Δy, Δz) is a direction, not a unit vector.</li>
<li>Calling F · n a vector. It is a scalar; multiply by n to get the vector component.</li>
<li>Mixing up elevation and azimuth, or measuring the azimuth from the wrong axis. Sketch before you substitute.</li>
<li>Drawing a left-handed set of axes. It does not matter for the dot product, but it reverses every cross product in the next article.</li>
</ul>

<h4>6. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · Components and direction angles</b>A 100 N force acts from O toward A(3, 4, 5) m. Write it in vector form and find its direction angles.
<p>|OA| = √(9 + 16 + 25) = √50 = {L1:.3f} m, so n = {n1[0]:.3f}i + {n1[1]:.3f}j + {n1[2]:.3f}k and F = <b>{F1v[0]:.1f}i + {F1v[1]:.1f}j + {F1v[2]:.1f}k N</b>. θ_x = cos⁻¹ {n1[0]:.3f} = <b>{ang1[0]:.1f}°</b>, θ_y = <b>{ang1[1]:.1f}°</b>, θ_z = <b>{ang1[2]:.1f}°</b>. Check: {n1[0]:.3f}² + {n1[1]:.3f}² + {n1[2]:.3f}² = 1.000.</p></div>
<div class="lb-ex"><b>Example 2 · Cable tension from two points</b>A guy cable runs from the top of a mast A(0, 0, 6) m to an anchor B(2, 3, 0) m and carries 5 kN (Figure 2). Write the force the cable exerts on the mast.
<p>r_AB = 2i + 3j − 6k m, length 7 m. T = 5(2i + 3j − 6k)/7 = <b>{T2v[0]:.3f}i + {T2v[1]:.3f}j − {-T2v[2]:.3f}k kN</b>. The z component is negative because the cable pulls the mast top downward, toward the ground anchor.</p></div>
<div class="lb-ex"><b>Example 3 · Force from elevation and azimuth</b>An 800 N force is directed 30° above the horizontal x-y plane, and its horizontal projection makes 40° with the x axis (Figure 3).
<p>F_z = 800 sin 30° = <b>{Fz3:.0f} N</b>; F_xy = 800 cos 30° = {Fxy3:.1f} N; F_x = {Fxy3:.1f} cos 40° = <b>{Fx3:.1f} N</b>; F_y = {Fxy3:.1f} sin 40° = <b>{Fy3:.1f} N</b>. Check: √({Fx3:.1f}² + {Fy3:.1f}² + {Fz3:.0f}²) = {math.sqrt(Fx3**2 + Fy3**2 + Fz3**2):.0f} N.</p></div>
<div class="lb-ex"><b>Example 4 · The third direction angle</b>A force makes 60° with the x axis and 45° with the y axis. Find its angle with z.
<p>cos²θ_z = 1 − cos²60° − cos²45° = 1 − 0.25 − 0.50 = 0.25, so cos θ_z = ±0.5 and θ_z = <b>60° or 120°</b>. Two directions fit; a sketch or the problem statement (pointing up or down) decides.</p></div>
<div class="lb-ex"><b>Example 5 · Projection on a line</b>Find the component of the force in Example 1 along the line from O to B(6, 6, 2) m, and the angle between them.
<p>|OB| = √76 = {L5:.3f} m, n_OB = {n5[0]:.3f}i + {n5[1]:.3f}j + {n5[2]:.3f}k. F_OB = F · n_OB = {F1v[0]:.1f}({n5[0]:.3f}) + {F1v[1]:.1f}({n5[1]:.3f}) + {F1v[2]:.1f}({n5[2]:.3f}) = <b>{Fp5:.1f} N</b>. The angle is cos⁻¹({Fp5:.1f}/100) = <b>{ang5:.1f}°</b>.</p></div>
<div class="lb-ex"><b>Example 6 · Angle between two cables</b>Two cables leave A(0, 0, 6) m toward B(2, 3, 0) and C(−3, 2, 0) m. Find the angle between them.
<p>r_AB = 2i + 3j − 6k and r_AC = −3i + 2j − 6k, each of length 7 m. r_AB · r_AC = −6 + 6 + 36 = 36, so cos α = 36/49 and α = <b>{ang6:.1f}°</b>.</p></div>

<h4>Summary</h4>
<p>In space, F = F_x i + F_y j + F_z k = F n_F, where the unit vector n_F = l i + m j + n k holds the direction cosines and l² + m² + n² = 1. From two points, n_AB = (r_B − r_A)/|r_B − r_A|, end minus start. From an elevation φ and azimuth θ: F_z = F sin φ, F_x = F cos φ cos θ, F_y = F cos φ sin θ. The dot product P · Q = PQ cos α = P_xQ_x + P_yQ_y + P_zQ_z gives the component of a force along a line (F · n) and the angle between two lines.</p>
'''

finish('force3d', html)
