# builds dyrb.html: full chapter notes for Varignon Dynamics, Arts. 6/1-6/3 (rigid-body kinetics, general equations, translation). Run from this folder.
import math
from figs import *

g = 9.81


def couple(cx, cy, r, a0, a1, color):
    """curved arrow from angle a0 to a1 (degrees, y up) with a head at a1"""
    s = f'<path d="M {cx + r * math.cos(math.radians(a0)):.1f} {cy - r * math.sin(math.radians(a0)):.1f} A {r} {r} 0 0 {0 if a1 > a0 else 1} {cx + r * math.cos(math.radians(a1)):.1f} {cy - r * math.sin(math.radians(a1)):.1f}" fill="none" stroke="{color}" stroke-width="2"/>'
    e = math.radians(a1); pdir = 1 if a1 > a0 else -1
    tx, ty = -math.sin(e) * pdir, -math.cos(e) * pdir   # screen tangent
    ex, ey = cx + r * math.cos(e), cy - r * math.sin(e)
    s += carrow(ex - tx * 8, ey - ty * 8, ex, ey, color, 2, 7)
    return s


# ---------- numbers ----------
# Example 1: car braking (topic example)
m1, h1, df, dr, a1 = 1500.0, 0.55, 1.2, 1.4, 4.0
wb = df + dr
Nf1 = m1 * (g * dr + a1 * h1) / wb
Nr1 = m1 * g - Nf1
Nf0 = m1 * g * dr / wb
# Example 2: rear-drive max acceleration
mu2 = 0.8
a2 = mu2 * g * df / (wb - mu2 * h1)
Nr2 = m1 * (g * df + a2 * h1) / wb
# Example 3: crate on a truck bed
hc, bc, mu3 = 1.0, 0.6, 0.5
a_slide = mu3 * g
a_tip = g * (bc / 2) / (hc / 2)
# Example 4: cabinet on wheels
m4, w4, hg4, hp4 = 40.0, 0.5, 0.7, 1.2
P4 = m4 * g * (w4 / 2) / (hp4 - hg4)
a4 = P4 / m4
# Example 5: plate on parallel links
m5, th5, sp5, hgp = 20.0, math.radians(30), 0.6, 0.15
sumT = m5 * g * math.cos(th5)
at5 = g * math.sin(th5)
uA = (-math.sin(th5), math.cos(th5))
mA = (-sp5 / 2) * uA[1] - hgp * uA[0]
mB = (sp5 / 2) * uA[1] - hgp * uA[0]
TB5 = sumT / (1 - mB / mA)
TA5 = sumT - TB5

# ---------- Figure 1: FBD = kinetic diagram ----------
b = t(20, 26, 'Free-body diagram  =  kinetic diagram, for a rigid body in plane motion', 'ti')
C1 = (170, 140)
b += path(f'M {C1[0] - 90} {C1[1] + 20} C {C1[0] - 90} {C1[1] - 50}, {C1[0] + 10} {C1[1] - 70}, {C1[0] + 80} {C1[1] - 30} S {C1[0] + 80} {C1[1] + 60}, {C1[0]} {C1[1] + 60} S {C1[0] - 90} {C1[1] + 60}, {C1[0] - 90} {C1[1] + 20} Z', 'fl')
b += carrow(C1[0] - 150, C1[1] - 10, C1[0] - 88, C1[1], AMB) + ct(C1[0] - 150, C1[1] - 18, 'F₁', AMB, 'start', 13, True)
b += carrow(C1[0] + 60, C1[1] + 110, C1[0] + 40, C1[1] + 56, AMB) + ct(C1[0] + 64, C1[1] + 106, 'F₂', AMB, 'start', 13, True)
b += carrow(C1[0] + 140, C1[1] - 60, C1[0] + 76, C1[1] - 30, AMB) + ct(C1[0] + 112, C1[1] - 64, 'F₃', AMB, 'start', 13, True)
b += carrow(C1[0], C1[1], C1[0], C1[1] + 46, '#94a3b8') + t(C1[0] + 6, C1[1] + 46, 'mg', 'sm')
b += couple(C1[0] - 40, C1[1] + 10, 18, 200, 340, TEAL) + ct(C1[0] - 40, C1[1] + 46, 'M', TEAL, 'middle', 12, True)
b += circle(C1[0], C1[1], 4, 'dt2') + t(C1[0] + 6, C1[1] - 6, 'G', 'ti')
b += t(330, 146, '=', 'ti', 'middle')
K = (470, 140)
b += path(f'M {K[0] - 90} {K[1] + 20} C {K[0] - 90} {K[1] - 50}, {K[0] + 10} {K[1] - 70}, {K[0] + 80} {K[1] - 30} S {K[0] + 80} {K[1] + 60}, {K[0]} {K[1] + 60} S {K[0] - 90} {K[1] + 60}, {K[0] - 90} {K[1] + 20} Z', 'fl')
b += carrow(K[0], K[1], K[0] + 70, K[1] - 28, PINK) + ct(K[0] + 74, K[1] - 30, 'm ā', PINK, 'start', 13, True)
b += couple(K[0], K[1], 30, 210, 330, VIO) + ct(K[0], K[1] + 50, 'Īα', VIO, 'middle', 13, True)
b += circle(K[0], K[1], 4, 'dt2') + t(K[0] - 8, K[1] - 6, 'G', 'ti', 'end')
b += t(580, 80, 'ΣF = m ā', 'ti') + t(580, 104, 'ΣM_G = Īα', 'ti') + t(580, 140, 'about any P:', 'sm') + t(580, 162, 'ΣM_P = Īα + m ā d', 'ti')
fig1 = fig(1, svg(700, 250, 'A free-body diagram of a body with forces, weight and a couple, set equal to a kinetic diagram with the vector m a-bar at the mass center and the couple I-bar alpha', b),
           'The forces and couples on the free-body diagram are equivalent to the two items on the kinetic diagram: the vector m ā acting through G and the couple Īα. Equating sums of forces, and sums of moments about any one point, gives the equations of motion.')

# ---------- Figure 2: car braking ----------
b = t(20, 26, f'A car braking at {a1:.0f} m/s²: weight shifts to the front wheels', 'ti')
y0 = 200; xr = 110; S2 = 120
xf = xr + wb * S2; xg = xr + dr * S2; yg = y0 - h1 * S2
b += line(40, y0, 420, y0, 'ax') + ground(40, 420, y0)
b += path(f'M {xr - 40} {y0 - 22} L {xr - 40} {y0 - 70} L {xr + 50} {y0 - 76} L {xr + 110} {y0 - 120} L {xr + 230} {y0 - 120} L {xf + 30} {y0 - 76} L {xf + 50} {y0 - 70} L {xf + 50} {y0 - 22} Z', 'fl')
for xw in (xr, xf):
    b += circle(xw, y0 - 22, 22, 'body') + circle(xw, y0 - 22, 4, 'dt')
b += circle(xg, yg, 5, 'dt2') + t(xg + 8, yg - 6, 'G', 'ti')
b += carrow(xg, yg, xg, yg + 50, '#94a3b8') + t(xg + 6, yg + 52, 'mg', 'sm')
b += carrow(xr, y0 + 40, xr, y0 + 2, AMB) + ct(xr + 6, y0 + 38, 'N_r', AMB, 'start', 12, True)
b += carrow(xf, y0 + 40, xf, y0 + 2, AMB) + ct(xf + 6, y0 + 38, 'N_f', AMB, 'start', 12, True)
b += carrow(xr + 40, y0 + 4, xr - 10, y0 + 4, TEAL) + carrow(xf + 40, y0 + 4, xf - 10, y0 + 4, TEAL) + ct(xf - 14, y0 - 2, 'F', TEAL, 'end', 11, True)
b += carrow(xg, yg - 20, xg - 60, yg - 20, PINK) + ct(xg - 64, yg - 26, 'm ā (kinetic)', PINK, 'end', 11, True)
b += carrow(xf + 70, 60, xf + 110, 60, '#94a3b8', 1.6) + t(xf + 70, 52, 'moving', 'sm')
b += t(xr, y0 + 56, f'{dr} m', 'sm', 'start') + t(xg + 30, y0 + 56, f'{df} m', 'sm')
b += t(470, 84, f'h = {h1} m, m = {m1:.0f} kg', 'sm')
b += t(470, 112, f'at rest: N_f = {Nf0 / 1000:.2f} kN', 'sm')
b += t(470, 140, f'braking: N_f = {Nf1 / 1000:.2f} kN', 'ti')
b += t(470, 164, f'             N_r = {Nr1 / 1000:.2f} kN', 'ti')
b += t(470, 196, 'Translation: ΣM_G = 0, so the', 'sm') + t(470, 212, 'braking forces below G must be', 'sm') + t(470, 228, 'balanced by unequal N.', 'sm')
fig2 = fig(2, svg(700, 260, 'A car braking: weight at the mass center, normal and friction forces at both wheels, and the kinetic vector m a-bar pointing backward at the mass center', b),
           'A braking car translates. The friction forces act at road level, below G, so they try to pitch the car forward; ΣM_G = 0 then requires more normal force at the front than at rest. Taking moments about the rear contact point eliminates N_r and the friction forces.')

# ---------- Figure 3: crate on a truck bed ----------
b = t(20, 26, 'A crate on an accelerating truck bed: slide or tip?', 'ti')
yb = 210; S3 = 118
for i, (lab, mode) in enumerate((('about to slide', 's'), ('about to tip', 't'))):
    cx = 150 + i * 260
    b += line(cx - 110, yb, cx + 110, yb, 'c3') + rect(cx - 110, yb, 220, 10, 'body', 0)
    x0 = cx - bc / 2 * S3; x1 = cx + bc / 2 * S3; ytop = yb - hc * S3
    b += rect(x0, ytop, x1 - x0, yb - ytop, 'body', 2) + line(x0, ytop, x1, yb, 'ax', '3 4') + line(x1, ytop, x0, yb, 'ax', '3 4')
    G3 = (cx, yb - hc / 2 * S3)
    b += circle(G3[0], G3[1], 4, 'dt2') + t(G3[0] + 8, G3[1] - 6, 'G', 'ti')
    b += carrow(G3[0], G3[1], G3[0], G3[1] + 40, '#94a3b8') + t(G3[0] - 6, G3[1] + 44, 'mg', 'sm', 'end')
    if mode == 's':
        b += carrow(cx, yb + 40, cx, yb + 2, AMB) + ct(cx + 6, yb + 38, 'N (center)', AMB, 'start', 11, True)
        b += carrow(cx - 50, yb - 4, cx + 10, yb - 4, TEAL) + ct(cx - 54, yb - 8, 'F = μN', TEAL, 'end', 11, True)
        b += t(cx, 56, f'a = μg = {a_slide:.2f} m/s²', 'ti', 'middle')
    else:
        b += carrow(x0, yb + 40, x0, yb + 2, AMB) + ct(x0 + 6, yb + 38, 'N (rear edge)', AMB, 'start', 11, True)
        b += carrow(x0 - 50, yb - 4, x0 + 10, yb - 4, TEAL) + ct(x0 - 54, yb - 8, 'F', TEAL, 'end', 11, True)
        b += t(cx, 56, f'a = g(b/2)/(h/2) = {a_tip:.2f} m/s²', 'ti', 'middle')
    b += carrow(G3[0] + 2, G3[1] - 24, G3[0] + 52, G3[1] - 24, PINK) + ct(G3[0] + 56, G3[1] - 20, 'm ā', PINK, 'start', 11, True)
    b += t(cx, 76, lab, 'sm', 'middle')
b += t(560, 120, f'h = {hc} m, b = {bc} m', 'sm') + t(560, 140, f'μ = {mu3}', 'sm')
b += t(560, 172, 'smaller a wins:', 'sm') + t(560, 192, f'slides at {a_slide:.2f}', 'ti')
fig3 = fig(3, svg(700, 260, 'Two copies of a crate on a truck bed: one about to slide, with the normal force at the center and friction mu N, and one about to tip, with the normal force at the rear edge', b),
           'When the bed accelerates forward, friction drives the crate. Sliding begins when F reaches μN; tipping begins when N has moved all the way to the rear edge, so ΣM_G = 0 can no longer be met. Whichever needs the smaller acceleration happens first.')

# ---------- Figure 4: plate on parallel links ----------
b = t(20, 26, 'Curvilinear translation: a plate on two parallel links', 'ti')
S4 = 150; Lk = 0.8
pA = (150, 60); pB = (150 + sp5 * S4, 60)
b += ceiling(110, 300, 56)
jA = (pA[0] + Lk * S4 * math.sin(th5), pA[1] + Lk * S4 * math.cos(th5))
jB = (pB[0] + Lk * S4 * math.sin(th5), pB[1] + Lk * S4 * math.cos(th5))
b += line(pA[0], pA[1], jA[0], jA[1], 'c2') + line(pB[0], pB[1], jB[0], jB[1], 'c2')
b += circle(pA[0], pA[1], 4, 'body') + circle(pB[0], pB[1], 4, 'body')
b += rect(jA[0] - 14, jA[1] - 6, jB[0] - jA[0] + 28, hgp * S4 * 2 + 6, 'body', 3)
G4 = ((jA[0] + jB[0]) / 2, jA[1] + hgp * S4)
b += circle(jA[0], jA[1], 4, 'dt') + circle(jB[0], jB[1], 4, 'dt') + t(jA[0] - 8, jA[1] - 6, 'A', 'ti', 'end') + t(jB[0] + 8, jB[1] - 6, 'B', 'ti')
b += circle(G4[0], G4[1], 4, 'dt2') + t(G4[0] + 8, G4[1] + 4, 'G', 'ti')
b += arcp(pA[0], pA[1], 30, 270, 300, 'ax') + t(pA[0] + 4, pA[1] + 44, 'θ', 'sm')
tx, ty = math.cos(th5), -math.sin(th5)   # tangent direction on screen for increasing swing to the right is (cos, -sin) upward right; motion released downward-left
b += carrow(G4[0], G4[1], G4[0] - 60 * math.cos(th5), G4[1] + 60 * math.sin(th5), PINK) + ct(G4[0] - 64 * math.cos(th5) - 4, G4[1] + 64 * math.sin(th5) + 10, 'ā_t', PINK, 'end', 12, True)
b += t(420, 76, f'{m5:.0f} kg plate, links {Lk} m, θ = 30°', 'sm')
b += t(420, 96, 'released from rest: ω = 0, so ā_n = 0', 'sm')
b += t(420, 126, f'ā_t = g sin θ = {at5:.3f} m/s²', 'ti')
b += t(420, 152, f'T_A + T_B = mg cos θ = {sumT:.1f} N', 'ti')
b += t(420, 178, f'ΣM_G = 0: T_A = {TA5:.1f} N, T_B = {TB5:.1f} N', 'ti')
b += t(420, 210, 'Every point of the plate moves on a', 'sm') + t(420, 226, 'circle of radius 0.8 m: no rotation.', 'sm')
fig4 = fig(4, svg(700, 260, 'A plate hanging from two parallel links of equal length, swung thirty degrees to the side; the plate translates on circular paths without rotating', b),
           'Because the links are parallel and equal, the plate never rotates: α = 0 and every point follows a circle of the link length. Its mass center has ā_n = rω² along the links and ā_t = rα_link across them, and ΣM_G = 0 splits the load between the two links.')

html = f'''<h4>What this module is for</h4>
<p>Chapter 3 treated bodies as particles: ΣF = ma, with no thought for where the forces act. That is fine for finding how fast something speeds up, but it cannot say whether a car’s front wheels carry more load when braking, whether a crate on a truck tips or slides, or how hard a motor must work to spin up a rotor. For those, the size and shape of the body matter, and we need an equation for its rotation as well as its translation. This module sets up the general equations of plane rigid-body motion and applies them to the simplest case, translation.</p>
<p>By the end you should be able to draw a free-body diagram and the matching kinetic diagram, write ΣF = m ā and ΣM_G = Īα, take moments about a convenient point other than G correctly, and solve translation problems including weight transfer, tipping and sliding.</p>

<h4>1. The general equations of motion</h4>
<p>Treat the body as a system of particles (Art. 4/2). The sum of the external forces equals the total mass times the acceleration of the mass center, whatever the body is doing:</p>
<div class="lb-eq">ΣF = m ā</div>
<p>For rotation, summing moments of all the particles’ m a about G and using rigid-body kinematics gives, for a body in plane motion that is symmetric about the plane of motion (or a slab),</p>
<div class="lb-eq">ΣM_G = Īα</div>
<p>where Ī is the mass moment of inertia about the axis through G perpendicular to the plane (App. B). These three scalar equations (ΣF_x, ΣF_y, ΣM_G) are the equations of motion of a rigid body in plane motion.</p>

<h4>2. Free-body and kinetic diagrams</h4>
<p>Draw two diagrams side by side (Figure 1). The <b>free-body diagram</b> shows every external force and couple. The <b>kinetic diagram</b> shows what those forces produce: the vector m ā drawn through G and the couple Īα. The two diagrams are equivalent, so for any point P,</p>
<div class="lb-eq">ΣM_P = Īα + (moment of m ā about P) = Īα + m ā d</div>
<p>where d is the perpendicular distance from P to the line of action of m ā. This is the key to efficient solutions: take moments about a point where unknown forces meet, so they drop out, and include the moment of m ā on the right-hand side.</p>
''' + fig1 + f'''
<p>Note what the kinetic diagram is not: m ā is not a force, and it does not go on the free-body diagram. Putting it there as an "inertia force" (d’Alembert’s approach) gives the same equations if done carefully, but it is easy to double count, so keep the two diagrams separate.</p>

<h4>3. Translation</h4>
<p>In <b>translation</b> the body does not rotate: α = 0 and ω = 0, so every point has the same velocity and acceleration as G. The equations become</p>
<div class="lb-eq">ΣF = m ā &nbsp;&nbsp;&nbsp; ΣM_G = 0</div>
<p>The moment equation is zero <b>only about G</b>. About any other point P, ΣM_P = m ā d, which is not zero unless P lies on the line of m ā. A braking car (Figure 2) is the standard example: the friction forces at road level, below G, would pitch the car forward, so the normal force shifts to the front wheels.</p>
''' + fig2 + f'''
<p>Translation can be <b>rectilinear</b> (every point on a straight line, like the car) or <b>curvilinear</b> (every point on a curved path but with no rotation, like a plate on parallel links, Figure 4). In curvilinear translation ā has normal and tangential parts, found from the path of G.</p>

<h4>4. Tipping or sliding</h4>
<p>Many translation problems ask for the largest acceleration a body can take before something gives. Two limits compete (Figure 3):</p>
<ul>
<li><b>Sliding</b> starts when the friction force needed reaches μ_s N.</li>
<li><b>Tipping</b> starts when a normal force falls to zero: the resultant contact force has reached the edge of the base and cannot move further.</li>
</ul>
<p>Assume one, solve, and check the other. The one that needs the smaller acceleration (or force) happens first. Tall, narrow bodies tend to tip; short, wide ones tend to slide.</p>
''' + fig3 + f'''

<h4>5. Curvilinear translation</h4>
<p>A body carried by two parallel links of equal length, a gondola, or a platform of a parallel-motion mechanism moves without rotating, but G follows a circle (Figure 4). The equations are still ΣF = m ā and ΣM_G = 0, with ā split into ā_n = rω² toward the center of G’s path and ā_t = rα_link along it, where ω and α_link belong to the links, not to the body.</p>
''' + fig4 + f'''

<h4>6. Common mistakes</h4>
<ul>
<li>Setting ΣM = 0 about a point other than G for a translating body. Only ΣM_G is zero.</li>
<li>Forgetting the moment of m ā when summing moments about a point other than G.</li>
<li>Drawing m ā on the free-body diagram as if it were a force.</li>
<li>Assuming the body slides when it actually tips first (or the reverse). Check both.</li>
<li>Assuming the normal forces of a moving vehicle are the same as at rest.</li>
<li>Giving a body on parallel links an angular acceleration. It translates; only the links rotate.</li>
</ul>

<h4>7. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · Car braking</b>A {m1:.0f} kg car has its mass center {h1} m above the road, {df} m behind the front axle and {dr} m ahead of the rear axle. It brakes with all four wheels at {a1:.0f} m/s². Find the normal forces at the front and rear wheel pairs (Figure 2).
<p>Moments about the rear contact point remove N_r and both friction forces. Counter-clockwise-positive moments of the forces: N_f({wb}) − mg({dr}); moment of the kinetic diagram m ā (pointing backward, {h1} m up): m ā({h1}). So N_f({wb}) = {m1:.0f}[{g}({dr}) + {a1:.0f}({h1})], N_f = <b>{Nf1 / 1000:.2f} kN</b>. Then N_r = mg − N_f = {m1 * g / 1000:.2f} − {Nf1 / 1000:.2f} = <b>{Nr1 / 1000:.2f} kN</b>. At rest the front carried {Nf0 / 1000:.2f} kN: braking moved {(Nf1 - Nf0) / 1000:.2f} kN to the front.</p></div>
<div class="lb-ex"><b>Example 2 · Fastest launch, rear-wheel drive</b>The same car is driven by its rear wheels only, with μ_s = {mu2} between tire and road. Find the largest possible forward acceleration.
<p>The only horizontal force is the rear friction F = m a, limited to μN_r. Moments about the front contact point: N_r({wb}) = mg({df}) + m a({h1}). With m a = μN_r: a({wb} − {mu2}·{h1}) = {mu2}g({df}), so a = <b>{a2:.2f} m/s²</b>, with N_r = {Nr2 / 1000:.2f} kN. Accelerating shifts load onto the driven rear wheels, which helps a rear-drive car.</p></div>
<div class="lb-ex"><b>Example 3 · Crate on a truck</b>A uniform crate {hc} m tall and {bc} m deep (in the direction of travel) stands on a truck bed with μ_s = {mu3}. Find the largest forward acceleration of the truck for which the crate does not move relative to the bed (Figure 3).
<p>Sliding: F = m a ≤ μmg, so a ≤ μg = <b>{a_slide:.2f} m/s²</b>. Tipping (backward, about the rear edge): N moves to the rear edge, and ΣM_G = 0 gives F(h/2) = N(b/2), so a = g(b/2)/(h/2) = {a_tip:.2f} m/s². The crate slides first, at {a_slide:.2f} m/s². A taller crate, say h = 1.5 m, would tip at {g * (bc / 2) / 0.75:.2f} m/s² instead, before it could slide.</p></div>
<div class="lb-ex"><b>Example 4 · Pushing a cabinet on casters</b>A {m4:.0f} kg cabinet, {w4} m deep, rolls on low-friction casters at its front and rear bottom corners. Its mass center is centered, {hg4} m above the floor. A horizontal push P is applied at the back, {hp4} m above the floor. Find the largest P before the rear casters lift.
<p>When the rear casters are about to lift, N_r = 0 and N_f = mg. ΣM_G = 0: P({hp4} − {hg4}) = N_f({w4 / 2}) → P = {m4:.0f}({g})({w4 / 2})/{hp4 - hg4:.1f} = <b>{P4:.0f} N</b>, giving a = P/m = {a4:.2f} m/s². Push lower to avoid tipping it forward.</p></div>
<div class="lb-ex"><b>Example 5 · Plate on parallel links</b>A {m5:.0f} kg plate hangs from two parallel links of length {Lk} m whose lower pins A and B are {sp5} m apart, with G centered between them and {hgp} m below the line AB. It is released from rest with the links at 30° to the vertical. Find the tension in each link at that instant (Figure 4).
<p>At release ω = 0, so ā_n = 0. Along the links: T_A + T_B − mg cos 30° = 0, so T_A + T_B = {sumT:.1f} N. Across: mg sin 30° = m ā_t, ā_t = {at5:.3f} m/s². The plate translates, so ΣM_G = 0. With each tension along its link, the moment arms about G are {abs(mA):.4f} m (A) and {mB:.4f} m (B), on opposite sides: {abs(mA):.4f}T_A = {mB:.4f}T_B. Solving: T_A = <b>{TA5:.1f} N</b>, T_B = <b>{TB5:.1f} N</b>.</p></div>

<h4>8. Check yourself</h4>
<ul>
<li>Why is ΣM_G = 0 for a translating body, but ΣM_P generally not zero for another point P?</li>
<li>When a car accelerates forward, which axle gains load? Why does that favour rear-wheel drive for drag racing?</li>
<li>A crate on a truck bed is narrower than it is tall. Which is more likely to happen first as the truck accelerates harder?</li>
<li>In Example 4, what happens if P is applied below the mass center?</li>
<li>In Example 5, how would the tensions change a moment later, when the plate is moving and ω ≠ 0?</li>
</ul>

<h4>Summary</h4>
<p>A rigid body in plane motion obeys ΣF = m ā and ΣM_G = Īα. Drawing the free-body diagram beside the kinetic diagram (m ā at G plus the couple Īα) lets you take moments about any point: ΣM_P = Īα + m ā d. In translation α = 0, so ΣM_G = 0 (but not about other points); this gives weight transfer in vehicles and the limits for tipping (a normal force goes to zero) and sliding (friction reaches μN). Curvilinear translation uses the normal and tangential parts of ā from G’s path.</p>
'''
finish('dyrb', html)
