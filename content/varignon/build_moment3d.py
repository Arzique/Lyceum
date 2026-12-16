# builds moment3d.html: long chapter notes for Varignon, Ch 2B (Art. 2/8: moments and couples in three dimensions). Run from this folder.
import math
from figsx import *

D = math.radians


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def norm(a):
    return math.sqrt(dot(a, a))


# ---------- numbers ----------
A1, B1, T1 = (1.6, 0.0, 2.0), (0.8, 1.5, 0.0), 2.4
d1 = tuple(b - a for a, b in zip(A1, B1)); L1 = norm(d1); T1v = tuple(T1 * c / L1 for c in d1)
M1 = cross(A1, T1v); M1n = norm(M1)
nC = (0.0, 0.6, 0.8); M1c = dot(M1, nC)
r2, F2 = (2.0, 0.0, 1.0), (3.0, 4.0, -2.0); M2 = cross(r2, F2)
r5, F5 = (0.0, 0.3, 0.0), (50.0, 0.0, 0.0); M5 = cross(r5, F5)
r6, F6 = (0.8, 0.0, 1.0), (10.0, 30.0, 20.0); M6 = cross(r6, F6)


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


def axes3(P, L):
    s = ''
    for v, name in (((L, 0, 0), 'x'), ((0, L, 0), 'y'), ((0, 0, L), 'z')):
        a, b2 = P(0, 0, 0), P(*v)
        s += carrow(a[0], a[1], b2[0], b2[1], '#94a3b8', 1.4, 6)
        s += t(b2[0] + (-10 if name == 'x' else 6), b2[1] + (12 if name == 'x' else (4 if name == 'y' else -4)), name, 'sm', 'end' if name == 'x' else 'start')
    return s


def arr3(P, a, b2, color, w=2.4):
    p, q = P(*a), P(*b2)
    return carrow(p[0], p[1], q[0], q[1], color, w)


# ---------- Figure 1: M_O = r x F ----------
b = t(20, 26, 'The moment of a force about a point is a vector: M_O = r × F', 'ti')
P = proj(230, 190, 52)
b += axes3(P, 2.6)
O = P(0, 0, 0); A = P(*A1)
b += arr3(P, (0, 0, 0), A1, SKY, 2) + ct((O[0] + A[0]) / 2 - 8, (O[1] + A[1]) / 2, 'r', SKY, 'end', 13, True)
tip = tuple(a + 0.45 * c for a, c in zip(A1, T1v))
b += arr3(P, A1, tip, PINK, 2.8) + ct(P(*tip)[0] + 6, P(*tip)[1] + 4, 'F', PINK, 'start', 13, True)
mt = tuple(0.42 * c for c in M1)
b += arr3(P, (0, 0, 0), mt, VIO, 3) + ct(P(*mt)[0] - 6, P(*mt)[1] - 4, 'M_O', VIO, 'end', 13, True)
b += circle(O[0], O[1], 3.5, 'dt2') + t(O[0] + 8, O[1] + 14, 'O', 'ti') + circle(A[0], A[1], 3, 'dt') + t(A[0] + 8, A[1] - 6, 'A', 'ti')
b += t(450, 70, 'M_O is perpendicular to the plane', 'sm') + t(450, 86, 'containing r and F.', 'sm')
b += t(450, 116, 'Right-hand rule: fingers from r', 'sm') + t(450, 132, 'toward F, thumb gives M_O.', 'sm')
b += t(450, 162, '|M_O| = r F sin α = F d,', 'ti') + t(450, 182, 'd = perpendicular distance', 'sm') + t(450, 198, 'from O to the line of F.', 'sm')
fig1 = fig(1, svg(700, 254, 'Three dimensional axes with a position vector r from O to a point A, a force F acting at A, and the moment vector M O pointing perpendicular to both', b),
           'In space a moment is a vector. Its size is F times the perpendicular distance from O to the line of action, its direction is normal to the plane of r and F, and its sense follows the right-hand rule. The cross product produces all three at once.')

# ---------- Figure 2: the determinant ----------
b = t(20, 26, 'Evaluating r × F with a determinant', 'ti')
X0, Y0 = 90, 80
cells = [['i', 'j', 'k'], ['r_x', 'r_y', 'r_z'], ['F_x', 'F_y', 'F_z']]
for i, row in enumerate(cells):
    for j, c in enumerate(row):
        b += t(X0 + j * 60, Y0 + i * 36, c, 'ti', 'middle')
b += line(X0 - 30, Y0 - 22, X0 - 30, Y0 + 84, 'c1') + line(X0 + 150, Y0 - 22, X0 + 150, Y0 + 84, 'c1')
b += t(X0 - 46, Y0 + 40, 'M_O =', 'ti', 'end')
b += t(320, 80, 'M_x = r_y F_z − r_z F_y', 'ti') + t(320, 110, 'M_y = r_z F_x − r_x F_z', 'ti') + t(320, 140, 'M_z = r_x F_y − r_y F_x', 'ti')
b += t(320, 176, 'Cyclic order x → y → z → x: each component', 'sm') + t(320, 192, 'uses the other two letters, "next times next-next".', 'sm')
b += t(X0 + 60, 196, 'top row: unit vectors', 'sm', 'middle') + t(X0 + 60, 212, 'then r, then F (order matters)', 'sm', 'middle')
fig2 = fig(2, svg(700, 230, 'A three by three determinant with unit vectors i j k in the top row, components of r in the middle row and components of F in the bottom row, and the three expanded component formulas', b),
           'Write the unit vectors, then r, then F. Each component of the moment is the scalar moment about that axis, so each can be checked by inspection: M_z = x F_y − y F_x is just the 2D formula in the x-y plane. Swapping r and F reverses every sign.')

# ---------- Figure 3: moment about an axis (door) ----------
b = t(20, 26, 'Moment about an axis: only the turning part counts', 'ti')
P = proj(230, 200, 100)
b += axes3(P, 1.5)
# door in the x-z plane, hinged on z
for a_, b_ in (((0, 0, 0), (0.9, 0, 0)), ((0.9, 0, 0), (0.9, 0, 1.3)), ((0.9, 0, 1.3), (0, 0, 1.3))):
    p, q = P(*a_), P(*b_)
    b += col(p[0], p[1], q[0], q[1], '#cbd5e1', 1.6)
b += col(P(0, 0, 0)[0], P(0, 0, 0)[1], P(0, 0, 1.3)[0], P(0, 0, 1.3)[1], AMB, 4) + t(P(0, 0, 1.3)[0] - 8, P(0, 0, 1.3)[1] + 10, 'hinge axis', 'sm', 'end')
H = r6
Hp = P(*H)
b += circle(Hp[0], Hp[1], 3.5, 'dt') + t(Hp[0] - 12, Hp[1] + 18, 'handle (0.8, 0, 1.0)', 'sm', 'end')
for comp, colr, lab in (((F6[0] / 80, 0, 0), '#64748b', 'F_x'), ((0, F6[1] / 80, 0), PINK, 'F_y'), ((0, 0, F6[2] / 80), '#64748b', 'F_z')):
    tip = tuple(h + c for h, c in zip(H, comp))
    b += arr3(P, H, tip, colr, 2.4 if colr == PINK else 1.6)
    tp = P(*tip)
    b += ct(tp[0] + 6, tp[1] + (14 if lab == 'F_x' else 4), lab, colr, 'start', 12, lab == 'F_y')
b += t(450, 70, 'Hinge along z. Handle at r = 0.8i + 1.0k m,', 'sm') + t(450, 86, 'F = 10i + 30j + 20k N.', 'sm')
b += t(450, 116, 'M_z = r_x F_y − r_y F_x = 0.8(30) = 24 N·m', 'ti')
b += t(450, 146, 'F_x points at the hinge line and', 'sm') + t(450, 162, 'F_z is parallel to it: neither turns', 'sm') + t(450, 178, 'the door. Only F_y does.', 'sm')
b += t(450, 208, 'Any axis: M_axis = (r × F) · n', 'ti')
fig3 = fig(3, svg(700, 272, 'A door in the x-z plane hinged along the z axis, with a force at the handle split into components; only the component perpendicular to the door turns it about the hinge', b),
           'The moment about an axis is the component of M_O along that axis. A force component parallel to the axis, or one whose line crosses the axis, has no moment about it. For a coordinate axis just read off the matching component of r × F; for any other axis, dot with its unit vector.')

# ---------- Figure 4: a couple in space ----------
b = t(20, 26, 'A couple in space is a free vector normal to its plane', 'ti')
P = proj(220, 180, 90)
b += axes3(P, 1.5)
pA, pB = (0, 0, 0), (0, 0.9, 0)
F = (0.0, 0.0, 0.8)
b += arr3(P, (0.6, 0.15, 0), (0.6, 0.15, 0.8), PINK, 2.6) + arr3(P, (0.6, 1.05, 0.8), (0.6, 1.05, 0), PINK, 2.6)
pa, pb = P(0.6, 0.15, 0), P(0.6, 1.05, 0)
b += col(pa[0], pa[1], pb[0], pb[1], '#64748b', 1, '4 3') + t((pa[0] + pb[0]) / 2, (pa[1] + pb[1]) / 2 + 16, 'd', 'sm', 'middle')
q1, q2 = P(0.6, 0.15, 0.8), P(0.6, 1.05, 0)
b += ct(q1[0] - 6, q1[1], 'F', PINK, 'end', 13, True) + ct(q2[0] + 6, q2[1] + 4, '−F', PINK, 'start', 13, True)
mo = P(0.9, 0.6, 0.45); mv = P(-0.2, 0.6, 0.45)
b += carrow(mo[0], mo[1], mv[0], mv[1], VIO, 3) + ct(mv[0] + 8, mv[1] - 4, 'M', VIO, 'start', 13, True)
b += t(450, 70, 'Two equal, opposite, parallel forces:', 'sm') + t(450, 92, 'M = r × F, |M| = F d', 'ti')
b += t(450, 122, 'r runs from any point on −F to any', 'sm') + t(450, 138, 'point on F. M does not depend on', 'sm') + t(450, 154, 'where the pair sits: it is a free vector.', 'sm')
b += t(450, 184, 'Couples add as vectors:', 'sm') + t(450, 204, 'M = M₁ + M₂ + …', 'ti')
fig4 = fig(4, svg(700, 246, 'Two equal and opposite vertical forces a distance d apart, forming a couple whose moment vector is perpendicular to the plane containing them', b),
           'A couple produces pure turning. Its moment vector is normal to the plane of the two forces, with the sense given by the right-hand rule. Couples in different planes are combined by adding their vectors, just like forces.')

html = f'''<h4>What this module is for</h4>
<p>In two dimensions every moment turns about an axis perpendicular to the page, so a moment is just a number with a sign. In three dimensions a force can try to turn a body about any axis at all: a wrench on a bolt, a cable pulling on the top of a mast, a hand pushing a door handle slightly up and sideways. The moment has to be a <b>vector</b>, with a direction that tells you the axis of turning. This article gives the tool that computes it, the <b>cross product</b>, shows how to find the moment about any axis with the <b>triple scalar product</b>, and extends couples to space. Three-dimensional resultants (Art. 2/9) and 3D equilibrium (Chapter 3) use these results in nearly every problem.</p>
<p>By the end you should be able to compute M_O = r × F with a determinant and check it by inspection, find the moment of a force about any line, and add couples in different planes.</p>

<h4>1. The moment as a cross product</h4>
<p>The moment of a force F about a point O is</p>
<div class="lb-eq">M_O = r × F</div>
<p>where r is the position vector from O to <b>any</b> point on the line of action of F (Figure 1). The size of a cross product is |r||F| sin α, with α the angle between r and F, and r sin α is exactly the perpendicular distance d from O to the line of action, so |M_O| = Fd, the familiar 2D result. The direction is perpendicular to both r and F, with the sense of the <b>right-hand rule</b>: curl your fingers from r toward F and your thumb points along M_O. The vector M_O is the axis about which F tends to turn the body, through O.</p>
<p>Any point on the line works for r because moving the point along the line adds a vector parallel to F, and the cross product of parallel vectors is zero. Choose the point with the simplest coordinates, often where a cable is attached.</p>
''' + fig1 + f'''

<h4>2. Computing the cross product</h4>
<p>With r = r_x i + r_y j + r_z k and F = F_x i + F_y j + F_z k, the cross product is the determinant in Figure 2:</p>
<div class="lb-eq">M_x = r_y F_z − r_z F_y, &nbsp; M_y = r_z F_x − r_x F_z, &nbsp; M_z = r_x F_y − r_y F_x</div>
<p>The unit vectors obey i × j = k, j × k = i, k × i = j (and reversing the order flips the sign), which is where the pattern comes from. The most common slip is the middle term: expanding the determinant along its top row gives −(r_x F_z − r_z F_x) for j, which is the same as the formula above.</p>
<p>Each component is the <b>scalar moment about that coordinate axis</b>, so you can check it by inspection: M_z = r_x F_y − r_y F_x is the 2D formula for turning in the x-y plane. If F is parallel to an axis, or its line crosses that axis, its moment about that axis must come out zero.</p>
''' + fig2 + f'''

<h4>3. Moment about an axis</h4>
<p>Hinges, shafts and axles turn about a <b>line</b>, not a point. The moment of F about an axis λ through O is the component of M_O along the axis:</p>
<div class="lb-eq">M<sub>λ</sub> = (r × F) · n<sub>λ</sub> &nbsp;&nbsp;&nbsp; (as a vector: M<sub>λ</sub> n<sub>λ</sub>)</div>
<p>where n<sub>λ</sub> is a unit vector along the axis and r runs from any point on the axis to any point on the line of F. This combination of a cross and a dot product is the <b>triple scalar product</b>, which can be written as a single determinant with rows n<sub>λ</sub>, r and F. Physically, only the part of F that is perpendicular to the axis and does not pass through it can turn the body (Figure 3). Pulling a door straight away from its hinges, or pushing it straight up, does nothing; pushing it at right angles to its face does everything.</p>
''' + fig3 + f'''

<h4>4. Couples in three dimensions</h4>
<p>Two equal, opposite, non-collinear forces form a <b>couple</b>. Its moment M = r × F, with r from any point on −F to any point on F, is the same about every point in space: a couple is a <b>free vector</b> (Figure 4). It points normal to the plane of the two forces, its size is Fd, and its sense follows the right-hand rule. Couples in different planes add as vectors, M = M₁ + M₂, and a couple vector can be resolved into components just like a force.</p>
<p>As in 2D, a force F at A can be moved to another point B if you add the couple M = r × F, with r from B to A. This is the 3D <b>force–couple system</b>, and it is the starting point of every 3D resultant in Art. 2/9.</p>
''' + fig4 + f'''

<h4>5. Common mistakes</h4>
<ul>
<li>A sign slip in the j term of the determinant. Use the component formulas, or check each component by inspection.</li>
<li>Taking r to a point that is not on the line of action of F.</li>
<li>Reversing the order: F × r = −(r × F).</li>
<li>Reporting M_O as "the moment about an axis" without dotting with the axis unit vector.</li>
<li>Using a direction vector for the axis that is not a unit vector.</li>
<li>Drawing left-handed axes, which reverses every cross product.</li>
</ul>

<h4>6. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · Moment of a cable tension</b>A cable from A(1.6, 0, 2) m to B(0.8, 1.5, 0) m carries T = 2.4 kN. Find the moment of the tension (acting at A, toward B) about the origin O.
<p>r_AB = −0.8i + 1.5j − 2k m, length {L1:.3f} m, so T = {T1v[0]:.3f}i + {T1v[1]:.3f}j − {-T1v[2]:.3f}k kN. With r = r_OA = 1.6i + 2k m:</p>
<p>M_x = (0)({T1v[2]:.3f}) − (2)({T1v[1]:.3f}) = {M1[0]:.2f}; M_y = (2)({T1v[0]:.3f}) − (1.6)({T1v[2]:.3f}) = {M1[1]:.2f}; M_z = (1.6)({T1v[1]:.3f}) − (0)({T1v[0]:.3f}) = {M1[2]:.2f}. So M_O = <b>{vf(M1, '%.2f')} kN·m</b>, size {M1n:.2f} kN·m.</p></div>
<div class="lb-ex"><b>Example 2 · A quick determinant</b>F = 3i + 4j − 2k N acts through the point (2, 0, 1) m. Find M_O.
<p>M_x = 0(−2) − 1(4) = {M2[0]:.0f}; M_y = 1(3) − 2(−2) = {M2[1]:.0f}; M_z = 2(4) − 0(3) = {M2[2]:.0f}. M_O = <b>{vf(M2)} N·m</b>. Check M_z by inspection: only F_y = 4 N at x = 2 m turns about z, giving 8 N·m ✓.</p></div>
<div class="lb-ex"><b>Example 3 · Moment about a coordinate axis</b>For the cable in Example 1, what is the moment about the x axis?
<p>Simply M_x = <b>{M1[0]:.2f} kN·m</b>. Check: only T_y and T_z can turn about x; T_y = {T1v[1]:.3f} at height z = 2 gives −2({T1v[1]:.3f}), and T_z acts at y = 0, through the x axis, giving nothing ✓.</p></div>
<div class="lb-ex"><b>Example 4 · Moment about a general line</b>Find the moment of the tension in Example 1 about the line from O through C(0, 3, 4) m.
<p>n_OC = (3j + 4k)/5 = 0.6j + 0.8k. M_OC = M_O · n_OC = {M1[1]:.2f}(0.6) + {M1[2]:.2f}(0.8) = <b>{M1c:.2f} kN·m</b>.</p></div>
<div class="lb-ex"><b>Example 5 · A couple</b>A force of 50 N in the +x direction acts at (0, 0.3, 0) m and an equal force in the −x direction acts at the origin. Find the couple.
<p>r from a point on −F (the origin) to a point on F: r = 0.3j m. M = r × F = 0.3j × 50i = <b>{vf(M5)} N·m</b> (since j × i = −k): 15 N·m clockwise seen from +z.</p></div>
<div class="lb-ex"><b>Example 6 · Opening a door</b>A door is hinged along the z axis. A hand applies F = 10i + 30j + 20k N at the handle, r = 0.8i + 1.0k m (Figure 3). Find the moment about the hinge.
<p>M_O = r × F = {vf(M6)} N·m. Only the z component turns the door: <b>M_z = {M6[2]:.0f} N·m</b>. The x and y components are resisted by the hinges.</p></div>

<h4>Summary</h4>
<p>In 3D the moment of F about O is the vector M_O = r × F, with r from O to any point on the line of F. Its size is Fd, its direction is normal to r and F by the right-hand rule, and its components are M_x = r_yF_z − r_zF_y, M_y = r_zF_x − r_xF_z, M_z = r_xF_y − r_yF_x, each the moment about that axis. The moment about any axis λ is M<sub>λ</sub> = (r × F) · n<sub>λ</sub>. A couple M = r × F is a free vector normal to its plane, couples add as vectors, and moving a force from A to B requires adding the couple r_BA × F.</p>
'''

finish('moment3d', html)
