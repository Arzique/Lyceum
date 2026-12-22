# builds result3d.html: long chapter notes for Varignon, Ch 2B (Art. 2/9: resultants in three dimensions and the wrench). Run from this folder.
import math
from figsx import *

D = math.radians


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def norm(a):
    return math.sqrt(dot(a, a))


def add(*vs):
    return tuple(sum(c) for c in zip(*vs))


def mul(k, v):
    return tuple(k * c for c in v)


def vf(v, f='%.0f'):
    out = ''
    for c, u in zip(v, 'ijk'):
        if abs(c) < 1e-9:
            continue
        sgn = '−' if c < 0 else '+'
        out += (' %s ' % sgn if out else ('−' if c < 0 else '')) + (f % abs(c)) + u
    return out or '0'


def proj(ox, oy, S, k=0.55, a=35):
    def P(x, y, z):
        return (ox + S * (y - k * x * math.cos(D(a))), oy - S * (z - k * x * math.sin(D(a))))
    return P


def axes3(P, L, names=('x', 'y', 'z')):
    s = ''
    for v, name in (((L, 0, 0), names[0]), ((0, L, 0), names[1]), ((0, 0, L), names[2])):
        a, b2 = P(0, 0, 0), P(*v)
        s += carrow(a[0], a[1], b2[0], b2[1], '#94a3b8', 1.4, 6)
        s += t(b2[0] + (-10 if v[0] else 6), b2[1] + (12 if v[0] else (4 if v[1] else -4)), name, 'sm', 'end' if v[0] else 'start')
    return s


def arr3(P, a, b2, color, w=2.4):
    p, q = P(*a), P(*b2)
    return carrow(p[0], p[1], q[0], q[1], color, w)


def dbl3(P, a, b2, color):
    # a couple vector: double-headed arrow
    p, q = P(*a), P(*b2)
    ang = math.atan2(q[1] - p[1], q[0] - p[0])
    back = (q[0] - 9 * math.cos(ang), q[1] - 9 * math.sin(ang))
    return carrow(p[0], p[1], q[0], q[1], color, 2.6) + carrow(p[0], p[1], back[0], back[1], color, 2.6)


# ---------- numbers ----------
# Example 1: parallel loads on a plate (y up, loads downward)
loads = [(200, (0.0, 0.0, 0.0)), (300, (0.6, 0.0, 0.0)), (100, (0.6, 0.0, 0.4)), (400, (0.0, 0.0, 0.4))]
R1 = (0.0, -sum(F for F, _ in loads), 0.0)
M1 = add(*[cross(r, (0.0, -F, 0.0)) for F, r in loads])
z1 = M1[0] / -R1[1]; x1 = -M1[2] / -R1[1]
# Example 2: two forces and a couple, reduced to O
A2, F2a = (0.5, 0.0, 0.0), (0.0, 0.0, 300.0)
B2, F2b = (0.0, 0.4, 0.3), (-200.0, 0.0, 0.0)
C2 = (0.0, 60.0, 0.0)
R2 = add(F2a, F2b)
M2 = add(cross(A2, F2a), cross(B2, F2b), C2)
# Example 3: move to P
P3 = (0.5, 0.4, 0.0)
rPO = mul(-1, P3)
M3 = add(M2, cross(rPO, R2))
# Example 4: wrench of Example 2
Rn = norm(R2); nR = mul(1 / Rn, R2)
M1w = dot(M2, nR); M1v = mul(M1w, nR); M2v = add(M2, mul(-1, M1v))
rw = mul(1 / Rn ** 2, cross(R2, M2)); pitch = M1w / Rn
# Example 5: R perpendicular to M -> single force
R5, M5 = (0.0, -500.0, 0.0), (150.0, 0.0, -100.0)
r5 = mul(1 / norm(R5) ** 2, cross(R5, M5))

# ---------- Figure 1: reduction to a force and a couple at O ----------
b = t(20, 26, 'Any force system = one force R at O plus one couple M_O', 'ti')
P = proj(170, 190, 50)
b += axes3(P, 2.4)
# body: a box outline
bx = [(0, 0, 0), (1.6, 0, 0), (1.6, 2.0, 0), (0, 2.0, 0)]
for i in range(4):
    p, q = P(*bx[i]), P(*bx[(i + 1) % 4])
    b += col(p[0], p[1], q[0], q[1], '#475569', 1.2, '4 3')
for (pt, F, colr, lab) in (((1.6, 0.6, 0), (0, 0, 1.4), PINK, 'F₁'), ((0.6, 2.0, 0), (0, 0.9, 0.6), PINK, 'F₂'), ((1.2, 1.4, 0), (0.0, -0.8, 0.9), PINK, 'F₃')):
    tip = add(pt, F)
    b += arr3(P, pt, tip, colr, 2.2) + ct(P(*tip)[0] + 6, P(*tip)[1], lab, colr, 'start', 12, True)
b += dbl3(P, (0.4, 0.8, 0.4), (0.4, 0.8, 1.4), VIO) + ct(P(0.4, 0.8, 1.4)[0] - 6, P(0.4, 0.8, 1.4)[1], 'C', VIO, 'end', 12, True)
b += circle(*P(0, 0, 0), 3.5, 'dt2') + t(P(0, 0, 0)[0] - 8, P(0, 0, 0)[1] + 16, 'O', 'ti', 'end')
b += carrow(318, 130, 368, 130, '#94a3b8', 2) + t(343, 118, 'same effect', 'sm', 'middle')
P2 = proj(520, 190, 50)
b += axes3(P2, 2.0)
O2 = P2(0, 0, 0)
b += arr3(P2, (0, 0, 0), (0, 1.2, 1.6), AMB, 3) + ct(P2(0, 1.2, 1.6)[0] + 6, P2(0, 1.2, 1.6)[1], 'R = ΣF', AMB, 'start', 13, True)
b += dbl3(P2, (0, 0, 0), (1.6, -0.6, 1.0), VIO) + ct(P2(1.6, -0.6, 1.0)[0] - 6, P2(1.6, -0.6, 1.0)[1] - 4, 'M_O', VIO, 'end', 13, True)
b += circle(O2[0], O2[1], 3.5, 'dt2') + t(O2[0] + 8, O2[1] + 16, 'O', 'ti')
b += t(560, 250, 'R = ΣF,  M_O = Σ(r × F) + ΣC', 'sm', 'middle')
fig1 = fig(1, svg(700, 264, 'Left, a body with three forces and a couple; right, the equivalent system of one force R and one couple M O at the point O', b),
           'Move every force to O, adding the couple r × F that each move creates. The forces add to R, the couples (created and applied) add to M_O. The double-headed arrow marks a couple vector. R and M_O are generally not perpendicular in 3D.')

# ---------- Figure 2: parallel loads on a plate ----------
b = t(20, 26, 'Parallel loads: one force, placed by the principle of moments', 'ti')
corner = [(0, 0, 0), (0.6, 0, 0), (0.6, 0, 0.4), (0, 0, 0.4)]
def Q(x, y, z):
    return (250 + 430 * z - 130 * x, 140 + 110 * x - 200 * y)
pts = [Q(*c) for c in corner]
b += polygon(pts, 'fl')
for F, r in loads:
    top = Q(r[0], 0, r[2]); h = F * 0.18
    b += carrow(top[0], top[1] - h, top[0], top[1], PINK, 2.2) + ct(top[0] + 6, top[1] - h + 4, '%d N' % F, PINK, 'start', 12, True)
Rp = Q(x1, 0, z1)
b += carrow(Rp[0], Rp[1] - 104, Rp[0], Rp[1], AMB, 3) + ct(Rp[0] - 6, Rp[1] - 94, 'R = 1000 N', AMB, 'end', 13, True)
b += circle(Rp[0], Rp[1], 3.5, 'dt2')
o = Q(0, 0, 0)
b += carrow(o[0], o[1], Q(0.8, 0, 0)[0], Q(0.8, 0, 0)[1], '#94a3b8', 1.4, 6) + t(Q(0.8, 0, 0)[0] + 4, Q(0.8, 0, 0)[1] + 12, 'x', 'sm')
b += carrow(o[0], o[1], Q(0, 0, 0.5)[0], Q(0, 0, 0.5)[1], '#94a3b8', 1.4, 6) + t(Q(0, 0, 0.5)[0] + 2, Q(0, 0, 0.5)[1] + 16, 'z', 'sm')
b += t(o[0] - 8, o[1] + 14, 'O', 'ti', 'end')
b += t(520, 70, 'Plate 0.6 m (x) by 0.4 m (z),', 'sm') + t(520, 86, 'y up, loads downward.', 'sm')
b += t(520, 116, 'R = −1000j N', 'ti') + t(520, 138, 'M_O = 200i − 240k N·m', 'ti')
b += t(520, 168, 'r × R = M_O gives', 'sm') + t(520, 188, 'x = 0.240 m,  z = 0.200 m', 'ti')
fig2 = fig(2, svg(700, 232, 'A rectangular plate with four downward loads of 200, 300, 100 and 400 newtons at its corners and a single 1000 newton resultant placed at x 0.24 metres, z 0.20 metres', b),
           'For parallel forces the moment sum is always perpendicular to the forces, so the system reduces to one force with no leftover couple. Its location comes from making the moment of R about O equal the moment of the loads: heavier corners pull R toward themselves.')

# ---------- Figure 3: building the wrench ----------
b = t(20, 26, 'From R and M_O to the wrench: split M_O, then shift R', 'ti')
P = proj(160, 190, 60)
b += axes3(P, 1.8)
Rv = (0, 0, 1.8); Mv = (0, 1.4, 1.0)
b += arr3(P, (0, 0, 0), Rv, AMB, 3) + ct(P(*Rv)[0] + 6, P(*Rv)[1], 'R', AMB, 'start', 13, True)
b += dbl3(P, (0, 0, 0), Mv, VIO) + ct(P(*Mv)[0] + 6, P(*Mv)[1], 'M_O', VIO, 'start', 13, True)
b += dbl3(P, (0, 0, 0), (0, 0, 1.0), TEAL) + ct(P(0, 0, 1.0)[0] - 8, P(0, 0, 1.0)[1] + 4, 'M₁', TEAL, 'end', 12, True)
b += dbl3(P, (0, 0, 0), (0, 1.4, 0), SKY) + ct(P(0, 1.4, 0)[0] + 4, P(0, 1.4, 0)[1] + 16, 'M₂', SKY, 'start', 12, True)
b += col(P(*Mv)[0], P(*Mv)[1], P(0, 1.4, 0)[0], P(0, 1.4, 0)[1], '#64748b', 1, '3 3') + col(P(*Mv)[0], P(*Mv)[1], P(0, 0, 1.0)[0], P(0, 0, 1.0)[1], '#64748b', 1, '3 3')
b += circle(*P(0, 0, 0), 3.5, 'dt2') + t(P(0, 0, 0)[0] - 8, P(0, 0, 0)[1] + 16, 'O', 'ti', 'end')
b += carrow(318, 130, 368, 130, '#94a3b8', 2)
P2 = proj(520, 190, 60)
b += axes3(P2, 1.8)
sh = (-1.2, 0, 0)
b += arr3(P2, sh, add(sh, Rv), AMB, 3) + dbl3(P2, sh, add(sh, (0, 0, 1.0)), TEAL)
q = P2(*add(sh, Rv))
b += ct(q[0] + 6, q[1], 'R', AMB, 'start', 13, True) + ct(P2(*add(sh, (0, 0, 1.0)))[0] - 8, P2(*add(sh, (0, 0, 1.0)))[1] + 4, 'M₁', TEAL, 'end', 12, True)
a0, a1 = P2(*add(sh, (0, 0, -0.4))), P2(*add(sh, (0, 0, 2.3)))
b += col(a0[0], a0[1], a1[0], a1[1], '#64748b', 1, '6 4') + t(a1[0] + 6, a1[1] + 2, 'wrench axis', 'sm')
o2 = P2(0, 0, 0); s2 = P2(*sh)
b += circle(o2[0], o2[1], 3.5, 'dt2') + t(o2[0] + 8, o2[1] + 16, 'O', 'ti') + col(o2[0], o2[1], s2[0], s2[1], '#94a3b8', 1.2, '2 3') + t((o2[0] + s2[0]) / 2 + 12, (o2[1] + s2[1]) / 2 + 2, 'd = M₂/R', 'sm')
fig3 = fig(3, svg(700, 252, 'Left, R and M O at O with M O split into M1 along R and M2 perpendicular to R; right, R moved sideways by d equals M2 over R so that only M1 remains, along the wrench axis', b),
           'Split the couple into M₁ along R and M₂ across it. M₂ can be cancelled by sliding R sideways a distance d = M₂/R (the shift creates a couple −M₂). What remains is R with a parallel couple M₁ on one line: the wrench. Sliding R the other way would double M₂, so the side matters.')

# ---------- Figure 4: positive and negative wrench ----------
b = t(20, 26, 'Positive and negative wrenches', 'ti')
for k, (sgn, lab) in enumerate(((1, 'positive: M₁ along R'), (-1, 'negative: M₁ opposite R'))):
    cx = 190 + k * 320
    b += col(cx, 200, cx, 60, '#64748b', 1, '6 4')
    b += carrow(cx, 170, cx, 70, AMB, 3) + ct(cx + 8, 78, 'R', AMB, 'start', 13, True)
    y0, y1 = (190, 110) if sgn > 0 else (110, 190)
    b += carrow(cx - 34, y0, cx - 34, y1, TEAL, 2.4) + carrow(cx - 34, y0, cx - 34, y1 + (8 if sgn > 0 else -8), TEAL, 2.4) + ct(cx - 42, 150, 'M₁', TEAL, 'end', 12, True)
    b += t(cx, 222, lab, 'sm', 'middle')
b += t(350, 250, 'A right-hand screw turned by a screwdriver that also pushes it in is a positive wrench.', 'sm', 'middle')
fig4 = fig(4, svg(700, 262, 'Two wrench diagrams: on the left the couple M1 points the same way as R (positive wrench), on the right it points opposite (negative wrench)', b),
           'Compare the directions of M₁ and R. If they agree (M_O · R > 0) the wrench is positive, like driving a right-hand screw; if they are opposite it is negative. If M_O · R = 0 there is no M₁ and the system reduces to a single force.')

html = f'''<h4>What this article is for</h4>
<p>In two dimensions every force system reduces to a single force (or, in a special case, a single couple). In three dimensions that is no longer true, and this article shows what the simplest equivalent is. First, any set of forces and couples can be replaced at any chosen point O by one force <b>R</b> and one couple <b>M_O</b>. Parallel force systems, such as loads on a floor or a plate, then reduce further to one force, placed by the principle of moments. A general system reduces at best to a <b>wrench</b>: a force with a couple parallel to it along one unique line. These ideas are the 3D half of Outcome s04 (Resultants) and lead directly into 3D equilibrium, which is the special case R = 0, M = 0.</p>
<p>By the end you should be able to reduce a 3D force system to R and M_O, move that reduction to another point, find the single resultant of a parallel system, and find the wrench (its couple, its pitch and a point on its axis) for a general system.</p>

<h4>1. Reducing a force system to a point</h4>
<p>From Article 2/8, a force F acting at A can be moved to any point O if a couple equal to its moment, r × F, is added (r runs from O to A). Do this for every force. At O you then have a set of concurrent forces, which add to one force, and a set of couple vectors (the created ones plus any couples applied to the body), which add to one couple (Figure 1):</p>
<div class="lb-eq">R = ΣF &nbsp;&nbsp;&nbsp; M_O = Σ(r × F) + ΣC</div>
<p>R is the same for every choice of O; it depends only on the forces. M_O changes with O. In components, R_x = ΣF_x, R_y = ΣF_y, R_z = ΣF_z, and M_x, M_y, M_z are the moment sums about the three axes through O, each a scalar 2D-style moment you can often read off without a determinant.</p>
''' + fig1 + f'''
<p>Two systems are <b>equivalent</b> (same external effect on a rigid body) exactly when they have the same R and the same M about one point, and therefore about every point. If R = 0 and M_O = 0 the body is in equilibrium, which is the subject of Chapter 3.</p>

<h4>2. Changing the reference point</h4>
<p>If you know R and M_O and want the couple at another point P, do not start over. Moving R from O to P adds the moment of R (placed at O) about P:</p>
<div class="lb-eq">M_P = M_O + r_PO × R</div>
<p>where r_PO runs from P to O. Two useful consequences: the component of M along R, M·R/R, is the same at every point; and the couple can always be made perpendicular to R only if it already is.</p>

<h4>3. Special cases that reduce to one force</h4>
<p><b>Concurrent forces.</b> If all lines of action pass through one point, reduce there: no couple, just R.</p>
<p><b>Coplanar forces.</b> All moments are perpendicular to the plane and R lies in it, so R ⊥ M_O and the system reduces to one force (Article 2/6).</p>
<p><b>Parallel forces.</b> If every force is parallel to, say, the y-axis, then each r × F is perpendicular to y and so is M_O. R is along y. With R ⊥ M_O the couple can be removed by placing R at the right point, found from</p>
<div class="lb-eq">r × R = M_O</div>
<p>This gives two equations (the coordinates across R); the coordinate along R is arbitrary because sliding R along its own line changes nothing (Figure 2). It is the 3D version of the principle of moments: the resultant’s moment about each axis equals the sum of the moments of the forces.</p>
''' + fig2 + f'''

<h4>4. The general case: the wrench</h4>
<p>In general R and M_O are not perpendicular, and no choice of point removes the couple. The best you can do is make the couple <b>parallel</b> to R. Split M_O into a part along R and a part across it (Figure 3):</p>
<div class="lb-eq">n = R / R &nbsp;&nbsp; M₁ = (M_O · n) n &nbsp;&nbsp; M₂ = M_O − M₁</div>
<p>The across part M₂ is cancelled by sliding R sideways, perpendicular to the plane of R and M₂, a distance d = M₂/R, on the side where the moment of the shifted R is −M₂. The along part M₁ is unchanged by any shift. The result, R with the parallel couple M₁ acting along one line, is the <b>wrench</b>. The line is called the <b>wrench axis</b>; it is unique, and M₁ is the smallest couple any reduction of the system can have.</p>
<p>A clean way to find a point on the axis without a sketch: the point of the axis nearest O is</p>
<div class="lb-eq">r = (R × M_O) / R²</div>
<p>The ratio p = M₁/R (a length) is the <b>pitch</b> of the wrench. The wrench is <b>positive</b> when M₁ points the same way as R (M_O · R &gt; 0) and <b>negative</b> when it points the opposite way (Figure 4). If M_O · R = 0, M₁ is zero and the system reduces to a single force along the axis.</p>
''' + fig3 + fig4 + f'''

<h4>5. Procedure</h4>
<ol>
<li>Choose O (often a corner or support) and write every force as a vector and every position vector from O.</li>
<li>R = ΣF. M_O = Σ(r × F) + Σ(applied couples). Check each component by inspection where you can.</li>
<li>If R = 0: the system is a pure couple M_O (or nothing at all). If M_O · R = 0: one force, placed with r × R = M_O. Otherwise: a wrench.</li>
<li>For a wrench: n = R/R, M₁ = M_O · n, M₂ = M_O − M₁ n, d = |M₂|/R, a point on the axis r = R × M_O / R², sign from M_O · R.</li>
</ol>

<h4>6. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · Parallel loads on a plate</b>A horizontal plate, 0.6 m along x by 0.4 m along z with y up, carries downward loads of 200, 300, 100 and 400 N at (0, 0, 0), (0.6, 0, 0), (0.6, 0, 0.4) and (0, 0, 0.4) m (Figure 2). Find the single resultant and where it acts.
<p>R = <b>{vf(R1)} N</b>. For a load −F j at (x, 0, z), r × F = zF i − xF k. Summing: M_x = 100(0.4) + 400(0.4) = 200, M_z = −[300(0.6) + 100(0.6)] = −240, so M_O = {vf(M1)} N·m. With R at (x, 0, z): r × R = 1000z i − 1000x k. Matching: z = <b>{z1:.3f} m</b>, x = <b>{x1:.3f} m</b>. Check: 500 N sits on each z-edge, so z is mid-depth (0.2 m); 600 N sits on the x = 0 edge and 400 N on the x = 0.6 edge, so x = 0.6 × 400/1000 = 0.24 m, nearer the heavier edge.</p></div>
<div class="lb-ex"><b>Example 2 · Reduce two forces and a couple to O</b>F₁ = {vf(F2a)} N acts at A({A2[0]}, 0, 0) m, F₂ = {vf(F2b)} N acts at B(0, {B2[1]}, {B2[2]}) m, and a couple C = {vf(C2)} N·m is applied. Find R and M_O.
<p>R = <b>{vf(R2)} N</b>. r_A × F₁ = ({A2[0]}i) × (300k) = {vf(cross(A2, F2a))} N·m. r_B × F₂ = ({B2[1]}j + {B2[2]}k) × (−200i) = {vf(cross(B2, F2b))} N·m. Adding C: M_O = <b>{vf(M2)} N·m</b>.</p></div>
<div class="lb-ex"><b>Example 3 · Moving the reduction to another point</b>For the system of Example 2, find the couple at P({P3[0]}, {P3[1]}, 0) m.
<p>r_PO = {vf(rPO, '%.1f')} m. r_PO × R = {vf(cross(rPO, R2))} N·m. M_P = M_O + r_PO × R = <b>{vf(M3)} N·m</b>. R stays {vf(R2)} N. Check: M · R is {dot(M2, R2):,.0f} at O and {dot(M3, R2):,.0f} at P, the same, as it must be.</p></div>
<div class="lb-ex"><b>Example 4 · The wrench</b>Reduce the system of Example 2 to a wrench.
<p>R = {Rn:.1f} N, n = {vf(nR, '%.3f')}. M₁ = M_O · n = {M1w:.1f} N·m (positive, so a <b>positive wrench</b>). M₂ = M_O − M₁n = {vf(M2v, '%.1f')} N·m, |M₂| = {norm(M2v):.1f} N·m, so the axis is d = {norm(M2v):.1f}/{Rn:.1f} = {norm(M2v) / Rn:.3f} m from O. Point on the axis nearest O: r = R × M_O / R² = {vf(rw, '%.3f')} m. Pitch p = M₁/R = <b>{pitch * 1000:.0f} mm</b>.</p></div>
<div class="lb-ex"><b>Example 5 · When a general system is a single force</b>A system reduces at O to R = {vf(R5)} N and M_O = {vf(M5)} N·m. Can it be replaced by one force? Where?
<p>M_O · R = 0, so yes. A point on its line: r = R × M_O / R² = {vf(r5, '%.2f')} m. Check: r × R = {vf(cross(r5, R5))} N·m = M_O ✓. The y-coordinate is free: the force acts along the vertical line through x = {r5[0]:.2f} m, z = {r5[2]:.2f} m.</p></div>
<div class="lb-ex"><b>Example 6 · Are two systems equivalent?</b>System A is a single force 500 N along +z acting at (0.2, 0, 0) m. System B is the same 500 N force acting at the origin plus a couple of 100 N·m along −y. Are they equivalent?
<p>Both have R = 500k N. About O, system A gives r × F = (0.2i) × (500k) = −100j N·m; system B gives −100j N·m. Same R and same M_O, so <b>yes</b>: moving a force sideways is the same as adding a couple.</p></div>

<h4>7. Common mistakes</h4>
<ul>
<li>Changing R when the reference point changes. R never depends on O; only M does.</li>
<li>Solving r × R = M_O for all three coordinates. The coordinate along R is free, and the third equation is automatically satisfied (or the system is not a single force).</li>
<li>Forgetting applied couples in M_O, or adding them with the wrong sign.</li>
<li>Calling every 3D system a single force. Check M_O · R first: only zero means one force.</li>
<li>Sliding R the wrong way when cancelling M₂, which doubles it instead. Use r = R × M_O / R² and the sign takes care of itself.</li>
<li>Reporting a wrench as positive or negative without comparing the directions of M₁ and R.</li>
</ul>

<h4>8. Check yourself</h4>
<ul>
<li>Why is R the same at every point but M_O not?</li>
<li>A table carries four vertical loads. Can there be a leftover couple after you place the resultant correctly? (No: parallel forces have R ⊥ M.)</li>
<li>At what point is the couple of a force system smallest, and what is it? (On the wrench axis; it equals M₁.)</li>
<li>A system has R = 0 and M_O ≠ 0. What is it equivalent to, and does M depend on the point? (A pure couple; no.)</li>
</ul>

<h4>Summary</h4>
<p>Any 3D system of forces and couples is equivalent at a point O to R = ΣF and M_O = Σ(r × F) + ΣC. R is independent of O; M changes as M_P = M_O + r_PO × R. Concurrent, coplanar and parallel systems have R ⊥ M and reduce to one force, placed with r × R = M_O. In general the simplest equivalent is the wrench: R with the couple M₁ = M_O · n along it, on the axis through r = R × M_O / R², positive when M₁ and R point the same way. With R = 0 and M = 0 the body is in equilibrium.</p>
'''

finish('result3d', html)
