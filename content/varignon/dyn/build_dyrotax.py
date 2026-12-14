# builds dyrotax.html: full chapter notes for Varignon Dynamics, Art. 5/7 (motion relative to rotating axes). Run from this folder.
import math
from figs import *


def va(p, v, k):
    return (p[0] + v[0] * k, p[1] - v[1] * k)


def cross(w, r):
    return (-w * r[1], w * r[0])


def solve2(a11, a12, b1, a21, a22, b2):
    det = a11 * a22 - a12 * a21
    return ((b1 * a22 - a12 * b2) / det, (a11 * b2 - b1 * a21) / det)


# ---------- numbers ----------
# Example 1 (topic example): disk 5 rad/s ccw constant, pin 0.2 m out, v_rel 0.4 out constant
w1, r1, vr1 = 5.0, 0.20, 0.40
cen1, cor1 = r1 * w1 ** 2, 2 * w1 * vr1
a1 = math.hypot(cen1, cor1)
# Example 2: same disk with alpha 3 rad/s^2 ccw, pin a_rel 2 m/s^2 outward
al2, ar2 = 3.0, 2.0
ax2 = ar2 - cen1            # along slot (outward +)
ay2 = r1 * al2 + cor1       # perpendicular, sense of rotation
a2 = math.hypot(ax2, ay2)
# Example 3: walking on a turntable
w3, v3, r3, m3 = 1.0, 1.2, 2.0, 70.0
cor3 = 2 * w3 * v3
cen3 = r3 * w3 ** 2
F3 = m3 * math.hypot(cor3, cen3)
# Example 4: slotted link (quick return), crank O1P 0.10 m at 10 rad/s ccw constant, O1 is 0.20 m above O2, crank horizontal
rc, wc, h = 0.10, 10.0, 0.20
P = (rc, h)                       # relative to O2
rP = math.hypot(*P); u = (P[0] / rP, P[1] / rP); nrm = (-u[1], u[0])
vP = cross(wc, (rc, 0))           # (0, 1.0)
# vP = w r n + v_rel u
w4 = (vP[0] * nrm[0] + vP[1] * nrm[1]) / rP
vr4 = vP[0] * u[0] + vP[1] * u[1]
aP = (-wc ** 2 * rc, 0.0)        # crank pin centripetal toward O1
# aP = al r n - w^2 r u + 2 w vr n + ar u
an4 = aP[0] * nrm[0] + aP[1] * nrm[1]
au4 = aP[0] * u[0] + aP[1] * u[1]
al4 = (an4 - 2 * w4 * vr4) / rP
ar4 = au4 + w4 ** 2 * rP
th4 = math.degrees(math.atan2(P[1], P[0]))
# Example 5: collar pulled inward on a rod turning at 4 rad/s
w5, r5, vr5 = 4.0, 0.30, -0.50
ar5_r = -r5 * w5 ** 2
ath5 = 2 * w5 * vr5

# ---------- Figure 1: rotating axes on a slotted disk ----------
b = t(20, 26, 'A pin sliding in the slot of a turning disk: axes attached to the disk', 'ti')
O = (190, 145); R = 95
b += circle(O[0], O[1], R, 'body')
ang = math.radians(30)
ux, uy = math.cos(ang), -math.sin(ang)
b += line(O[0] - 10 * ux, O[1] - 10 * uy, O[0] + (R - 8) * ux, O[1] + (R - 8) * uy, 'c3')
b += col(O[0], O[1], O[0] + (R + 30) * ux, O[1] + (R + 30) * uy, '#64748b', 1, '5 4') + t(O[0] + (R + 34) * ux, O[1] + (R + 34) * uy + 4, 'x (turns)', 'sm')
b += col(O[0], O[1], O[0] - 70 * uy * -1 * 0 + uy * 70, O[1] - ux * 70, '#64748b', 1, '5 4') + t(O[0] + uy * 76 - 6, O[1] - ux * 76, 'y', 'sm', 'end')
Ap = (O[0] + 62 * ux, O[1] + 62 * uy)
b += carrow(Ap[0], Ap[1], Ap[0] + 40 * ux, Ap[1] + 40 * uy, AMB) + ct(Ap[0] + 40 * ux + 4, Ap[1] + 40 * uy + 16, 'v_rel', AMB, 'start', 12, True)
b += carrow(Ap[0], Ap[1], Ap[0] + 36 * uy, Ap[1] - 36 * ux, TEAL) + ct(Ap[0] + 36 * uy - 4, Ap[1] - 36 * ux - 6, 'ω × r', TEAL, 'middle', 12, True)
b += circle(Ap[0], Ap[1], 6, 'dt2') + t(Ap[0] + 2, Ap[1] + 22, 'A', 'ti')
b += circle(O[0], O[1], 4, 'dt2') + t(O[0] - 8, O[1] + 18, 'B (= O)', 'ti', 'end')
b += arcp(O[0], O[1], R + 14, 115, 160, 'ax') + t(O[0] + (R + 30) * math.cos(math.radians(140)), O[1] - (R + 30) * math.sin(math.radians(140)), 'ω ↺', 'ti', 'middle')
b += t(370, 74, 'Velocity of A seen from the ground:', 'sm')
b += t(370, 102, 'v_A = v_B + ω × r + v_rel', 'ti')
b += t(370, 132, 'v_B: origin of the rotating axes', 'sm')
b += t(370, 150, 'ω × r: A carried round by the disk', 'sm')
b += t(370, 168, 'v_rel: A moving along the slot,', 'sm') + t(370, 184, '    as seen by someone on the disk', 'sm')
fig1 = fig(1, svg(700, 250, 'A disk turning about its center with a radial slot; a pin in the slot has a velocity along the slot relative to the disk and a velocity perpendicular to the slot from the rotation', b),
           'Axes x-y are fixed to the disk and turn with it. An observer riding on the disk sees the pin slide along the slot with v_rel. The ground observer also sees the disk carry the pin round at ω × r. The two add to the absolute velocity.')

# ---------- Figure 2: the five acceleration terms ----------
b = t(20, 26, 'The five acceleration terms for a pin moving outward along a turning slot', 'ti')
O2 = (110, 200); L2 = 380
b += line(O2[0], O2[1], O2[0] + L2, O2[1], 'ax', '3 4') + line(O2[0], O2[1] - 6, O2[0] + L2, O2[1] - 6, 'ax') + line(O2[0], O2[1] + 6, O2[0] + L2, O2[1] + 6, 'ax')
b += circle(O2[0], O2[1], 5, 'body') + t(O2[0] - 8, O2[1] + 20, 'O (B)', 'ti', 'end')
b += arcp(O2[0], O2[1], 30, -40, 60, 'ax') + t(O2[0] + 12, O2[1] - 36, 'ω, α', 'sm')
A2 = (O2[0] + 240, O2[1])
b += circle(A2[0], A2[1], 7, 'dt2') + t(A2[0] - 4, A2[1] + 24, 'A', 'ti', 'end')
b += carrow(A2[0], A2[1], A2[0] - 90, A2[1], PINK) + ct(A2[0] - 92, A2[1] - 12, 'ω × (ω × r) = rω²', PINK, 'start', 11, True)
b += carrow(A2[0], A2[1], A2[0] + 70, A2[1], AMB) + ct(A2[0] + 74, A2[1] - 10, 'a_rel', AMB, 'start', 12, True)
b += carrow(A2[0] - 3, A2[1], A2[0] - 3, A2[1] - 60, TEAL) + ct(A2[0] - 8, A2[1] - 64, 'α × r = rα', TEAL, 'end', 11, True)
b += carrow(A2[0] + 3, A2[1], A2[0] + 3, A2[1] - 110, VIO) + ct(A2[0] - 8, A2[1] - 100, '2ω × v_rel  (Coriolis)', VIO, 'end', 12, True)
b += t(430, 70, 'a_A = a_B + α × r + ω × (ω × r)', 'ti') + t(500, 92, '+ 2ω × v_rel + a_rel', 'ti')
b += t(430, 124, 'With B fixed (a_B = 0) and ω, α', 'sm') + t(430, 140, 'counter-clockwise, v_rel outward:', 'sm')
b += t(430, 162, 'along the slot: a_rel − rω²', 'sm') + t(430, 180, 'across the slot: rα + 2ωv_rel', 'sm')
fig2 = fig(2, svg(700, 250, 'A pin moving outward in a slot that turns counter-clockwise: centripetal term inward, relative acceleration outward, tangential and Coriolis terms both perpendicular to the slot', b),
           'Two terms come from the axes alone (ω̇ × r and ω × (ω × r), what a point fixed in the slot would have), one from the motion along the slot alone (a_rel), and one from the two together: the Coriolis term 2ω × v_rel.')

# ---------- Figure 3: Coriolis direction ----------
b = t(20, 26, 'Coriolis direction: turn v_rel by 90° in the sense of ω', 'ti')
cases = [('ω CCW, moving out', 1, 1), ('ω CCW, moving in', 1, -1), ('ω CW, moving out', -1, 1), ('ω CW, moving in', -1, -1)]
for i, (lab, sw, sv) in enumerate(cases):
    cx = 90 + i * 170; cy = 150
    b += t(cx + 10, 62, lab, 'sm', 'middle')
    b += line(cx - 50, cy, cx + 70, cy, 'c3') + circle(cx - 50, cy, 4, 'body')
    if sw > 0:
        b += arcp(cx - 50, cy, 22, -40, 60, 'ax')
    else:
        b += arcp(cx - 50, cy, 22, -60, 40, 'ax')
    b += t(cx - 50, cy + 40, 'ω ' + ('↺' if sw > 0 else '↻'), 'sm', 'middle')
    P3 = (cx + 20, cy)
    d = -sw * sv   # screen y: CCW turns +x into up (negative screen y)
    b += carrow(P3[0], P3[1], P3[0] + 45 * sv, P3[1], AMB) + ct(P3[0] + 30 * sv, P3[1] + (-10 if d > 0 else 20), 'v_rel', AMB, 'middle', 11, True)
    b += carrow(P3[0], P3[1], P3[0], P3[1] + 50 * d, VIO) + ct(P3[0] + 8, P3[1] + 50 * d + (0 if d > 0 else 6), 'a_Cor', VIO, 'start', 11, True)
    b += circle(P3[0], P3[1], 5, 'dt2')
b += t(350, 240, 'Size 2ωv_rel when ω is perpendicular to v_rel (always in plane motion).', 'sm', 'middle')
fig3 = fig(3, svg(700, 250, 'Four small diagrams of a pin in a slot showing that the Coriolis acceleration points along v_rel rotated ninety degrees in the direction of the rotation', b),
           'The Coriolis acceleration is perpendicular to the slot. To find its direction, take the v_rel arrow and turn it 90° the way the axes rotate. Reversing either ω or v_rel reverses it.')

# ---------- Figure 4: slotted link ----------
b = t(20, 26, 'Slotted-link mechanism: a crank pin drives a slotted arm', 'ti')
S = 700; Og = (150, 228)
Q = lambda x, y: (Og[0] + x * S, Og[1] - y * S)
O1 = Q(0, h); Pq = Q(*P)
b += circle(Og[0], Og[1], 6, 'body') + t(Og[0] - 10, Og[1] + 4, 'O₂', 'ti', 'end')
b += circle(O1[0], O1[1], 6, 'body') + t(O1[0] - 10, O1[1] + 4, 'O₁', 'ti', 'end')
end = Q(P[0] * 1.3, P[1] * 1.3)
b += line(Og[0], Og[1], end[0], end[1], 'c3')
b += line(O1[0], O1[1], Pq[0], Pq[1], 'c1')
b += rect(Pq[0] - 7, Pq[1] - 7, 14, 14, 'body', 2)
b += t(Pq[0] + 12, Pq[1] + 18, 'P', 'ti')
b += carrow(Pq[0], Pq[1], *va(Pq, (vP[0], vP[1]), 36), AMB) + ct(Pq[0] - 6, Pq[1] - 30, f'v_P = {math.hypot(*vP):.1f} m/s', AMB, 'end', 11, True)
b += carrow(Pq[0], Pq[1], *va(Pq, (vr4 * u[0], vr4 * u[1]), 36), PINK) + ct(Pq[0] + vr4 * u[0] * 36 + 6, Pq[1] - vr4 * u[1] * 36, 'v_rel', PINK, 'start', 11, True)
b += carrow(Pq[0], Pq[1], *va(Pq, (w4 * rP * nrm[0], w4 * rP * nrm[1]), 36), TEAL) + ct(Pq[0] + w4 * rP * nrm[0] * 36 - 4, Pq[1] - w4 * rP * nrm[1] * 36 - 8, 'ω × r', TEAL, 'end', 11, True)
b += t(O1[0] + 30, O1[1] + 18, f'{rc} m', 'sm') + t(Og[0] - 30, (Og[1] + O1[1]) / 2 + 4, f'{h} m', 'sm', 'end')
b += t(390, 70, f'Crank {rc} m at {wc:.0f} rad/s, crank horizontal', 'sm')
b += t(390, 92, f'Arm O₂P: r = {rP:.4f} m at {th4:.1f}°', 'sm')
b += t(390, 120, f'ω_arm = {w4:.2f} rad/s,  v_rel = {vr4:.3f} m/s', 'ti')
b += t(390, 150, f'α_arm = {al4:.1f} rad/s²', 'ti')
b += t(390, 174, f'a_rel = {ar4:.2f} m/s² (along the arm)', 'ti')
b += t(390, 206, 'Rotating axes ride on the slotted arm;', 'sm') + t(390, 222, 'the pin moves along it.', 'sm')
fig4 = fig(4, svg(700, 250, 'A crank pinned at O1 drives a pin P that slides in a slotted arm pivoted at O2; the pin velocity splits into a part along the slot and a part from the arm rotation', b),
           'Attach the rotating axes to the slotted arm with origin at its fixed pivot O₂. The crank fixes v_P; splitting it along and across the arm gives v_rel and ω_arm. The acceleration equation, with its Coriolis term, then gives α_arm and a_rel.')

html = f'''<h4>What this module is for</h4>
<p>In Arts. 5/4 to 5/6 the two points A and B were on the same rigid body, so the distance between them never changed. Many mechanisms break that rule: a pin slides along a slot that is itself turning, a collar slides on a rotating rod, a block moves along a rotating arm, a person walks across a turntable. The natural description is from axes attached to the rotating part, where the sliding motion is simple. This module gives the velocity and acceleration of such a point from those rotating axes, and introduces the one new term that appears: the Coriolis acceleration.</p>
<p>By the end you should be able to write the velocity and acceleration of a point that moves relative to rotating axes, explain each of the five acceleration terms, find the size and direction of the Coriolis term, and solve a slotted-link mechanism.</p>

<h4>1. Rotating axes and the velocity equation</h4>
<p>Attach x-y axes to the rotating body, with origin at a point B of that body, so that the axes turn with angular velocity ω (Figure 1). A point A moves relative to these axes; its position from B is r = xi + yj, where i and j now turn with the body. Differentiating, the unit vectors change too: di/dt = ω × i and dj/dt = ω × j. That gives</p>
<div class="lb-eq">v_A = v_B + ω × r + v_rel &nbsp;&nbsp;&nbsp; v_rel = ẋi + ẏj</div>
<p>Read the three terms this way. v_B + ω × r is the velocity that a point of the rotating body, coinciding with A at that instant, would have. v_rel is A’s velocity as measured by an observer riding on the axes. When A is fixed to the body, v_rel = 0 and the equation returns to Art. 5/4.</p>
''' + fig1 + f'''

<h4>2. The acceleration equation and the Coriolis term</h4>
<p>Differentiating again, and remembering that the unit vectors in v_rel also turn, gives five terms:</p>
<div class="lb-eq">a_A = a_B + ω̇ × r + ω × (ω × r) + 2ω × v_rel + a_rel</div>
<ul>
<li><b>a_B + ω̇ × r + ω × (ω × r)</b> (ω̇ is the angular acceleration α of the axes, written α × r in Figure 2): the acceleration of the coincident point of the rotating body, exactly as in Art. 5/6. ω̇ × r is tangential (size rω̇) and ω × (ω × r) points from A toward B (size rω²).</li>
<li><b>a_rel = ẍi + ÿj</b>: the acceleration seen by the riding observer.</li>
<li><b>2ω × v_rel</b>: the <b>Coriolis acceleration</b>. It is present only when the axes rotate and A moves relative to them at the same time.</li>
</ul>
''' + fig2 + f'''
<p>Where does the factor 2 come from? Half of it is the rotation turning the direction of v_rel; the other half is A moving to a larger (or smaller) radius, where the body’s own velocity ω × r is larger (or smaller). Both effects push the same way, perpendicular to v_rel.</p>
<p>In plane motion ω is always perpendicular to v_rel, so the size is simply <b>2ωv_rel</b>, and the direction is v_rel turned 90° in the sense of ω (Figure 3).</p>
''' + fig3 + f'''
<p>These are the polar-coordinate results of Art. 2/6 in disguise. For a point on a rotating radial line, r̈ − rθ̇² is a_rel − rω² and rθ̈ + 2ṙθ̇ is rω̇ + 2ωv_rel. The rotating-axes form is more general: the slot need not pass through the center, and the origin B may itself accelerate.</p>

<h4>3. Choosing the axes and solving</h4>
<ol>
<li><b>Attach the axes to the part along which A slides</b> (the slotted arm, the rod), with origin B at a convenient point of that part, ideally a fixed pivot so that v_B = a_B = 0.</li>
<li><b>Know the direction of v_rel and a_rel</b>: along the slot or rod (for a curved slot, a_rel also has a normal part v_rel²/ρ).</li>
<li><b>Velocities first</b>: v_A = v_B + ω × r + v_rel gives two unknowns, usually ω and v_rel.</li>
<li><b>Accelerations</b>: with ω and v_rel known, the Coriolis term is known; solve for two unknowns, usually ω̇ and a_rel.</li>
</ol>
<p>In a slotted-link mechanism (Figure 4) the crank fixes the pin’s absolute motion. Splitting the pin velocity into components along and across the arm gives v_rel and ω_arm directly.</p>
''' + fig4 + f'''

<h4>4. Common mistakes</h4>
<ul>
<li>Leaving out the Coriolis term. It is easy to miss because no single physical push seems to cause it.</li>
<li>Using the wrong ω. It is the angular velocity of the reference axes (the slotted part), not of the crank driving the pin.</li>
<li>Getting the Coriolis direction wrong. Turn v_rel by 90° the way ω turns.</li>
<li>Treating the pin as a point of the slotted arm and applying Art. 5/6 directly. A is on a different body from the arm.</li>
<li>Forgetting that a_rel is measured by the rotating observer. It is not the pin’s absolute acceleration.</li>
<li>Dropping ω̇ × r when the rotating axes speed up or slow down.</li>
</ul>

<h4>5. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · Pin in a slot at constant rates</b>A disk turns counter-clockwise at a constant {w1:.0f} rad/s. A pin slides outward along a radial slot at a constant {vr1} m/s relative to the disk. Find its acceleration when it is {r1} m from the center.
<p>Axes on the disk, origin at the fixed center: a_B = 0, ω̇ = 0, a_rel = 0. Centripetal: rω² = {r1}({w1 ** 2:.0f}) = {cen1:.1f} m/s² toward the center. Coriolis: 2ωv_rel = 2({w1:.0f})({vr1}) = {cor1:.1f} m/s², perpendicular to the slot in the sense of rotation. |a| = √({cen1:.1f}² + {cor1:.1f}²) = <b>{a1:.2f} m/s²</b>.</p></div>
<div class="lb-ex"><b>Example 2 · The same pin with speeding up</b>Now the disk also has ω̇ = {al2:.0f} rad/s² counter-clockwise and the pin has a_rel = {ar2:.0f} m/s² outward along the slot, at the same instant. Find the acceleration.
<p>Along the slot (outward positive): a_rel − rω² = {ar2:.1f} − {cen1:.1f} = {ax2:.1f} m/s². Across the slot (sense of rotation positive): rω̇ + 2ωv_rel = {r1}({al2:.0f}) + {cor1:.1f} = {ay2:.1f} m/s². |a| = <b>{a2:.2f} m/s²</b>, mostly inward and across the slot.</p></div>
<div class="lb-ex"><b>Example 3 · Walking on a turntable</b>A {m3:.0f} kg person walks straight outward along a radial line of a turntable at {v3} m/s relative to it, while the turntable turns at a constant {w3:.1f} rad/s. Find the horizontal friction force on the shoes when the person is {r3:.1f} m from the center.
<p>Centripetal: rω² = {cen3:.1f} m/s² inward. Coriolis: 2ωv_rel = {cor3:.1f} m/s², sideways in the sense of rotation. |a| = {math.hypot(cen3, cor3):.2f} m/s², so the floor must supply F = ma = <b>{F3:.0f} N</b>. The sideways part is the familiar push you feel when you try to walk straight on a merry-go-round.</p></div>
<div class="lb-ex"><b>Example 4 · Slotted-link mechanism</b>A crank O₁P of length {rc} m turns at a constant {wc:.0f} rad/s counter-clockwise. Its pin P slides in a slotted arm pivoted at O₂, {h} m directly below O₁. Find the arm’s angular velocity and angular acceleration when the crank is horizontal (Figure 4).
<p>Axes on the arm, origin O₂: r = {rP:.4f} m at {th4:.1f}° above horizontal. v_P = {wc:.0f}({rc}) = {math.hypot(*vP):.1f} m/s, straight up. Its component along the arm is v_rel = {vr4:.3f} m/s (outward); across the arm, ωr = {w4 * rP:.3f} m/s, so ω_arm = <b>{w4:.2f} rad/s</b> counter-clockwise. Pin acceleration from the crank: a_P = rω_c² = {wc ** 2 * rc:.0f} m/s² toward O₁ (to the left). Its components: across the arm {an4:.3f}, along it {au4:.3f} m/s². Across: rα + 2ωv_rel = {an4:.3f}, so α_arm = ({an4:.3f} − {2 * w4 * vr4:.3f})/{rP:.4f} = <b>{al4:.1f} rad/s²</b>. Along: a_rel − rω² = {au4:.3f}, so a_rel = <b>{ar4:.2f} m/s²</b>: the pin’s sliding outward is slowing at {abs(ar4):.2f} m/s².</p></div>
<div class="lb-ex"><b>Example 5 · Collar pulled inward</b>A rod turns at a constant {w5:.0f} rad/s counter-clockwise in a horizontal plane. A collar on it is pulled toward the pivot at a constant {abs(vr5)} m/s. Find the collar’s acceleration at r = {r5} m, and compare with polar coordinates.
<p>Along the rod: a_rel − rω² = 0 − {r5}({w5 ** 2:.0f}) = {ar5_r:.1f} m/s² (toward the pivot). Across: 2ωv_rel = 2({w5:.0f})({vr5}) = {ath5:.1f} m/s², that is {abs(ath5):.1f} m/s² opposite to the rotation (v_rel inward, turned 90° counter-clockwise). In polar form, a_r = r̈ − rθ̇² = {ar5_r:.1f} and a_θ = rθ̈ + 2ṙθ̇ = {ath5:.1f}: <b>the same numbers</b>. Total {math.hypot(ar5_r, ath5):.2f} m/s².</p></div>

<h4>6. Check yourself</h4>
<ul>
<li>A pin is fixed partway along a slot in a turning disk. Which of the five acceleration terms vanish?</li>
<li>What is the Coriolis acceleration of a pin that slides along a slot in a disk that is translating without rotating?</li>
<li>In Figure 3, why does reversing both ω and v_rel leave the Coriolis direction unchanged?</li>
<li>In Example 4, at which crank positions is v_rel zero? What does the arm do there?</li>
<li>Why can’t the slotted-link problem be done with the single-body relative-acceleration equation of Art. 5/6?</li>
</ul>

<h4>Summary</h4>
<p>For a point A moving relative to axes that turn with ω and have origin B: v_A = v_B + ω × r + v_rel and a_A = a_B + ω̇ × r + ω × (ω × r) + 2ω × v_rel + a_rel. The first three acceleration terms are those of the coincident point of the rotating body; a_rel is what a riding observer measures; 2ω × v_rel is the Coriolis acceleration, of size 2ωv_rel in plane motion and pointing along v_rel turned 90° in the sense of ω. Attach the axes to the part along which the point slides, solve velocities first (ω and v_rel), then accelerations (ω̇ and a_rel).</p>
'''
finish('dyrotax', html)
