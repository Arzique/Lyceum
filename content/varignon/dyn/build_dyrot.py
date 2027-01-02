# builds dyrot.html: full chapter notes for Varignon Dynamics, Arts. 5/1-5/2 (rigid-body kinematics: types of plane motion, rotation about a fixed axis). Run from this folder.
import math
from figs import *

# ---------- Figure 1: three kinds of plane motion ----------
b = t(20, 26, 'Three kinds of rigid-body plane motion', 'ti')
def plate(cx, cy, ang, cls='body', w=60, h=26):
    c, s = math.cos(ang), math.sin(ang)
    pts = [(cx + x * c - y * s, cy - (x * s + y * c)) for x, y in ((-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2))]
    return polygon(pts, cls)
def mark(cx, cy, ang, L=24):
    return line(cx - L * math.cos(ang), cy + L * math.sin(ang), cx + L * math.cos(ang), cy - L * math.sin(ang), 'c3')
# translation
b += t(40, 56, '(a) translation', 'sm')
for i, (x, y) in enumerate(((70, 200), (130, 140), (200, 110))):
    b += plate(x, y, 0.0, 'body' if i == 2 else 'fl') + mark(x, y, 0)
b += path('M70,200 Q110,120 200,110', 'c2', '4 3')
b += t(40, 244, 'every line stays parallel', 'sm')
# fixed-axis rotation
b += t(270, 56, '(b) fixed-axis rotation', 'sm')
O = (330, 190)
for i, a in enumerate((0.1, 0.6, 1.1)):
    cx, cy = O[0] + 60 * math.cos(a), O[1] - 60 * math.sin(a)
    b += line(O[0], O[1], cx, cy, 'ax') + plate(cx, cy, a, 'body' if i == 2 else 'fl', 70, 18) + mark(cx, cy, a, 28)
b += circle(O[0], O[1], 6, 'body') + t(O[0] - 10, O[1] + 18, 'fixed axis O', 'sm', 'end')
b += t(270, 244, 'every point on a circle about O', 'sm')
# general plane motion
b += t(470, 56, '(c) general plane motion', 'sm')
for i, (x, a) in enumerate(((500, 0.0), (561, -0.8), (622, -1.6))):
    b += circle(x, 190, 22, 'body' if i == 2 else 'fl') + mark(x, 190, a, 22)
b += line(470, 212, 670, 212, 'ax') + t(470, 244, 'translation + rotation together', 'sm')
fig1 = fig(1, svg(700, 256, 'Three sketches: a plate translating along a curve without turning, a plate rotating about a fixed axis, and a wheel rolling along the ground', b),
           'A rigid body moving in a plane does one of three things. In translation every line keeps its direction (the pink line stays parallel). In fixed-axis rotation every point moves on a circle about the axis. In general plane motion, like a rolling wheel, the body translates and rotates at once.')

# ---------- Figure 2: point on a rotating body ----------
b = t(20, 26, 'A point on a body rotating about a fixed axis', 'ti')
O = (200, 160); r = 100
b += '<path d="M%.1f,%.1f A100,100 0 0 0 %.1f,%.1f" fill="none" stroke="#64748b" stroke-dasharray="4 4"/>' % (O[0] + 100, O[1], O[0] - 100, O[1])
th = math.radians(40)
P = (O[0] + r * math.cos(th), O[1] - r * math.sin(th))
b += polygon([(O[0] - 30, O[1] + 20), (O[0] + 20, O[1] + 26), (P[0] + 24, P[1] + 4), (P[0] - 10, P[1] - 22), (O[0] - 40, O[1] - 30)], 'fl')
b += circle(O[0], O[1], 6, 'body') + t(O[0] - 10, O[1] - 6, 'O', 'ti', 'end')
b += carrow(O[0], O[1], P[0] - 3, P[1] + 3, '#94a3b8', 1.4) + ct(O[0] + 62 * math.cos(th) + 7, O[1] - 62 * math.sin(th) + 12, 'r', '#94a3b8', 'start', 13, True)
b += line(O[0], O[1], O[0] + 130, O[1], 'ax', '3 3') + arcp(O[0], O[1], 34, 0, 40) + t(O[0] + 39, O[1] - 8, 'θ', 'sm')
b += circle(P[0], P[1], 5, 'dt2') + t(P[0] + 2, P[1] + 20, 'P', 'ti')
tx, ty = -math.sin(th), -math.cos(th)
b += carrow(P[0], P[1], P[0] + 60 * tx, P[1] + 60 * ty, AMB) + ct(P[0] + 60 * tx - 7, P[1] + 60 * ty + 8, 'v = rω', AMB, 'end', 12, True)
nx, ny = (O[0] - P[0]) / r, (O[1] - P[1]) / r
b += carrow(P[0], P[1], P[0] + 60 * nx, P[1] + 60 * ny, PINK) + ct(P[0] + 60 * nx - 30, P[1] + 60 * ny - 6, 'a_n = rω²', PINK, 'end', 12, True)
ox_, oy_ = -nx * 14, -ny * 14
b += carrow(P[0] + ox_, P[1] + oy_, P[0] + ox_ + 40 * tx, P[1] + oy_ + 40 * ty, VIO, 1.8) + ct(P[0] + ox_ + 2, P[1] + oy_ - 16, 'a_t = rα', VIO, 'start', 12, True)
b += '<path d="M%.1f,%.1f A26,26 0 0 0 %.1f,%.1f" fill="none" stroke="#a78bfa" stroke-width="1.8"/>' % (O[0] - 22, O[1] + 14, O[0] + 22, O[1] + 14) + carrow(O[0] + 20, O[1] + 17, O[0] + 25, O[1] + 7, VIO, 1.8)
b += ct(O[0], O[1] + 44, 'ω, α', VIO, 'middle', 12)
b += t(410, 80, 'v = rω  (tangent to the circle)', 'ti') + t(410, 106, 'a_t = rα  (along the tangent)', 'ti') + t(410, 132, 'a_n = rω² = v²/r  (toward O)', 'ti')
b += t(410, 166, 'Vector form, ω and α along the axis:', 'sm') + t(410, 186, 'v = ω × r', 'ti') + t(410, 208, 'a = α × r + ω × (ω × r)', 'ti')
fig2 = fig(3, svg(700, 250, 'A body rotating about a fixed pin O, with a point P at radius r showing its velocity tangent to the circle and its normal and tangential acceleration components', b),
           'Every point of a rotating body moves on a circle about the axis, so the n-t results of Chapter 2 apply directly with ρ = r: speed rω along the tangent, tangential acceleration rα and normal acceleration rω² toward the axis. All points share the same ω and α; only r changes.')

# ---------- Figure 3: omega vs time, flywheel ----------
b = t(20, 26, 'Angular velocity of a flywheel spinning up at constant α', 'ti')
ox, oy, w, hh = 80, 50, 500, 190
b += axes(ox, oy, w, hh, 't (s)', '')
b += t(ox + 8, oy + 4, 'ω (rad/s)', 'sm')
w0, w1, T = 300 * 2 * math.pi / 60, 900 * 2 * math.pi / 60, 6.0
X = lambda tt: ox + tt / 7 * w; Y = lambda om: oy + hh - om / 110 * hh
b += polygon([(X(0), Y(0)), (X(0), Y(w0)), (X(T), Y(w1)), (X(T), Y(0))], 'fl') + line(X(0), Y(w0), X(T), Y(w1), 'c1')
b += line(X(T), Y(w1), X(T), Y(0), 'ax', '3 3')
b += t(X(3), Y(14), 'area = Δθ = %.0f rad (%.0f rev)' % (0.5 * (w0 + w1) * T, 0.5 * (w0 + w1) * T / (2 * math.pi)), 'sm', 'middle')
b += t(X(1.6), Y(66), 'slope = α = %.2f rad/s²' % ((w1 - w0) / T), 'sm')
for tt in (2, 4, 6):
    b += t(X(tt), oy + hh + 16, str(tt), 'sm', 'middle')
for om, lab in ((w0, '%.1f' % w0), (w1, '%.1f' % w1)):
    b += t(ox - 8, Y(om) + 4, lab, 'sm', 'end') + line(ox, Y(om), X(T), Y(om), 'gr')
fig3 = fig(2, svg(700, 260, 'A straight line of angular velocity against time rising from 31.4 to 94.2 radians per second over 6 seconds, with the area under it shaded', b),
           'The angular relations mirror straight-line kinematics: the slope of the ω-t graph is α, and the area under it is the angle turned. For constant α the familiar formulas hold with θ, ω, α in place of s, v, a.')

# ---------- Figure 4: belt drive ----------
b = t(20, 26, 'A belt drive: the belt speed is shared, the angular speeds are not', 'ti')
A = (170, 150); ra = 36; B = (470, 150); rb = 86
d = B[0] - A[0]; phi = math.asin((rb - ra) / d)
def tang(c, r, sgn):
    return (c[0] - r * math.sin(phi) * sgn * 0 - r * math.sin(phi), c[1] - sgn * r * math.cos(phi))
pa1 = (A[0] - ra * math.sin(phi), A[1] - ra * math.cos(phi)); pb1 = (B[0] - rb * math.sin(phi), B[1] - rb * math.cos(phi))
pa2 = (A[0] - ra * math.sin(phi), A[1] + ra * math.cos(phi)); pb2 = (B[0] - rb * math.sin(phi), B[1] + rb * math.cos(phi))
b += line(pa1[0], pa1[1], pb1[0], pb1[1], 'c2') + line(pa2[0], pa2[1], pb2[0], pb2[1], 'c2')
b += '<path d="M%.1f,%.1f A%d,%d 0 0 0 %.1f,%.1f" fill="none" stroke="#f59e0b" stroke-width="2.4"/>' % (pa1[0], pa1[1], ra, ra, pa2[0], pa2[1])
b += '<path d="M%.1f,%.1f A%d,%d 0 1 1 %.1f,%.1f" fill="none" stroke="#f59e0b" stroke-width="2.4"/>' % (pb1[0], pb1[1], rb, rb, pb2[0], pb2[1])
b += circle(A[0], A[1], ra - 4, 'body') + circle(B[0], B[1], rb - 4, 'body') + circle(A[0], A[1], 4, 'dt') + circle(B[0], B[1], 4, 'dt')
b += t(A[0], A[1] + 4 + 22, 'motor', 'sm', 'middle') + t(B[0], B[1] + 30, 'driven', 'sm', 'middle')
b += line(A[0], A[1], A[0], A[1] - ra + 4, 'ax') + t(A[0] + 4, A[1] - 16, 'r₁', 'sm')
b += line(B[0], B[1], B[0] + rb - 4, B[1], 'ax') + t(B[0] + 40, B[1] - 6, 'r₂', 'sm')
mx, my = (pa1[0] + pb1[0]) / 2, (pa1[1] + pb1[1]) / 2
b += carrow(mx - 30, my - 14 - 30 * math.tan(phi) * -1 * 0, mx + 30, my - 14 + 60 * math.tan(phi) * -1, AMB, 1.8) + ct(mx, my - 26, 'belt speed v', AMB, 'middle', 11)
b += t(40, 262, 'No slip: v = r₁ω₁ = r₂ω₂, so ω₂/ω₁ = r₁/r₂. The small pulley turns faster.', 'ti')
fig4 = fig(4, svg(680, 270, 'A small motor pulley and a large driven pulley joined by a belt', b),
           'If the belt does not slip, every point of it moves at the same speed, and that speed equals rω at the rim of each pulley. So the angular speeds are inversely proportional to the radii. Gears in mesh obey the same rule, with pitch radii in place of pulley radii.')

# ---------- numbers ----------
al1 = (w1 - w0) / T; th1 = 0.5 * (w0 + w1) * T; an1 = 0.25 * w1 ** 2; at1 = 0.25 * al1
w2 = 2 * 3 + 0.25 * 9; th2 = 9 + 0.5 / 6 * 27
w_m = 1800 * 2 * math.pi / 60; vbelt = 0.05 * w_m
an4 = 0.2 * 16; at4 = 0.2 * -3; a4 = math.hypot(an4, at4)
v5 = (-1.2, 0.9); a5 = (0.8 - 2.7, -0.6 - 3.6)

html = f'''<h4>What this module is for</h4>
<p>Up to now every body has been a particle: its size did not matter, only where it was. Wheels, gears, cranks, linkages, doors, rotors and vehicles turning corners all have size, and different points on them move differently. Rigid-body kinematics describes that motion. This module sets up the three kinds of plane motion and treats the simplest fully, rotation about a fixed axis, where every point travels on a circle and the whole body is described by one angle. The tools for the general case (relative motion, instantaneous centers) follow in the next modules.</p>
<p>By the end you should be able to classify plane motion, use the angular kinematic relations among θ, ω and α, find the velocity and acceleration of any point of a rotating body in scalar and vector form, and relate rotating parts connected by belts and gears.</p>

<h4>1. Rigid bodies and plane motion</h4>
<p>A <b>rigid body</b> is one in which the distance between any two points never changes. Real parts deform slightly, but for kinematics the deformation is negligible. A rigid body is in <b>plane motion</b> when every point moves in a plane parallel to a fixed reference plane, as almost all machine elements do. Plane motion comes in three kinds (Figure 1):</p>
<ul>
<li><b>Translation</b>: every line in the body keeps its direction. All points have the same velocity and acceleration, so the body moves like a particle. Rectilinear translation follows straight paths (a sliding drawer); curvilinear translation follows curves (a Ferris-wheel gondola, the coupler of a parallel linkage).</li>
<li><b>Rotation about a fixed axis</b>: every point moves on a circle about the axis (a door, a flywheel, a crank).</li>
<li><b>General plane motion</b>: a combination of translation and rotation (a rolling wheel, a connecting rod).</li>
</ul>
''' + fig1 + f'''

<h4>2. Angular motion</h4>
<p>Draw any line on the body and measure its angle θ from a fixed direction. Because the body is rigid, every line on it turns through the same angle in the same time, so one angle describes the rotation of the whole body. Its rates are the <b>angular velocity</b> and <b>angular acceleration</b>:</p>
<div class="lb-eq">ω = dθ/dt &nbsp;&nbsp;&nbsp;&nbsp; α = dω/dt = d²θ/dt² &nbsp;&nbsp;&nbsp;&nbsp; ω dω = α dθ</div>
<p>These mirror v = ds/dt, a = dv/dt and v dv = a ds exactly, so every technique from rectilinear kinematics carries over (Figure 2). For constant α:</p>
<div class="lb-eq">ω = ω₀ + αt &nbsp;&nbsp; ω² = ω₀² + 2α(θ − θ₀) &nbsp;&nbsp; θ = θ₀ + ω₀t + ½αt²</div>
<p>Use radians: 1 rev = 2π rad, and n rev/min corresponds to ω = 2πn/60 rad/s. Choose a positive sense (usually counter-clockwise) and keep to it; a negative α with a positive ω means the body is slowing down.</p>
''' + fig3 + f'''

<h4>3. Points on a rotating body</h4>
<p>For rotation about a fixed axis through O, a point P at distance r from the axis moves on a circle of radius r. Its path coordinate is s = rθ, so the n-t relations of Chapter 2 give (Figure 3):</p>
<div class="lb-eq">v = rω &nbsp;&nbsp;&nbsp;&nbsp; a_t = rα &nbsp;&nbsp;&nbsp;&nbsp; a_n = rω² = v²/r = vω</div>
<p>v and a_t are tangent to the circle; a_n points toward the axis. Points farther out move faster and have larger accelerations, but all share the same ω and α.</p>
''' + fig2 + f'''
<p>In vector form, let ω and α be vectors along the axis (right-hand rule: curl the fingers in the sense of rotation and the thumb gives the direction). With r the position of P from any point on the axis,</p>
<div class="lb-eq">v = ω × r &nbsp;&nbsp;&nbsp;&nbsp; a = α × r + ω × (ω × r)</div>
<p>In the plane, with ω = ωk and α = αk, the last term is simply −ω²r. The vector form is the one that generalises to the relative-motion equations of the next modules.</p>

<h4>4. Connected rotating parts</h4>
<p>When two rotating parts touch without slipping, the points in contact have the same speed (and the same tangential acceleration). For a belt over two pulleys, the belt speed equals rω at each rim (Figure 4); for two gears in mesh, the pitch-circle speeds are equal. Either way:</p>
<div class="lb-eq">r₁ω₁ = r₂ω₂ &nbsp;&nbsp;&nbsp;&nbsp; r₁α₁ = r₂α₂</div>
<p>Two external gears turn in opposite senses; a belt (not crossed) keeps the same sense. A small gear driving a large one reduces speed and, with negligible losses, multiplies torque in the same ratio, which is why motors drive loads through reductions.</p>
''' + fig4 + f'''

<h4>5. Common mistakes</h4>
<ul>
<li>Using rev/min or degrees in v = rω. ω must be in rad/s.</li>
<li>Forgetting the normal component rω² when finding the total acceleration of a point. It is usually the larger one at high speed.</li>
<li>Giving different points of the same body different angular velocities. ω belongs to the body, not to a point.</li>
<li>Treating a body in curvilinear translation (a gondola) as rotating. Its lines keep their direction, so ω = 0.</li>
<li>Equating angular speeds of meshing gears instead of rim speeds.</li>
<li>Applying constant-α formulas when α varies; then integrate, using α dθ = ω dω where α depends on θ.</li>
</ul>

<h4>6. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · Flywheel spin-up</b>A flywheel speeds up uniformly from 300 to 900 rev/min in 6.0 s. Find α, the number of revolutions, and the acceleration of a point 0.25 m from the axis at the end.
<p>ω₀ = {w0:.1f} rad/s, ω = {w1:.1f} rad/s, so α = ({w1:.1f} − {w0:.1f})/6.0 = <b>{al1:.2f} rad/s²</b>. Δθ = ½(ω₀ + ω)t = <b>{th1:.0f} rad = {th1 / (2 * math.pi):.0f} rev</b>. At r = 0.25 m: a_n = 0.25({w1:.1f})² = <b>{an1:,.0f} m/s²</b>, a_t = 0.25({al1:.2f}) = {at1:.2f} m/s². The normal part dominates by a factor of about a thousand.</p></div>
<div class="lb-ex"><b>Example 2 · Variable angular acceleration</b>A rotor starts from rest with α = 2 + 0.5t rad/s². Find ω and θ at t = 3.0 s.
<p>ω = ∫α dt = 2t + 0.25t² = <b>{w2:.2f} rad/s</b>. θ = ∫ω dt = t² + t³/12 = <b>{th2:.2f} rad</b> ({th2 / (2 * math.pi):.2f} rev).</p></div>
<div class="lb-ex"><b>Example 3 · Belt drive</b>A motor pulley of radius 50 mm turns at 1800 rev/min and drives a 150 mm pulley by a belt. Find the belt speed and the speed of the driven pulley.
<p>ω₁ = {w_m:.1f} rad/s, so the belt speed is v = 0.050({w_m:.1f}) = <b>{vbelt:.2f} m/s</b>. ω₂ = ω₁ r₁/r₂ = 1800(50/150) = <b>600 rev/min</b>.</p></div>
<div class="lb-ex"><b>Example 4 · Acceleration of a rim point</b>A disk of radius 0.20 m turns at 4.0 rad/s and is slowing at 3.0 rad/s². Find the acceleration of a rim point.
<p>a_n = rω² = 0.20(16) = {an4:.2f} m/s² toward the center; a_t = rα = 0.20(−3.0) = {at4:.2f} m/s², opposite to the motion. |a| = √({an4:.2f}² + {abs(at4):.2f}²) = <b>{a4:.2f} m/s²</b>, at tan<sup>−1</sup>({abs(at4):.2f}/{an4:.2f}) = {math.degrees(math.atan2(abs(at4), an4)):.1f}° from the radius, tilted backward.</p></div>
<div class="lb-ex"><b>Example 5 · Vector form</b>A plate rotates about the z axis through O with ω = 3k rad/s and α = −2k rad/s². Find the velocity and acceleration of the point at r = 0.3i + 0.4j m.
<p>v = ω × r = 3k × (0.3i + 0.4j) = <b>{v5[0]}i + {v5[1]}j m/s</b> (speed 1.5 = rω with r = 0.5 m). a = α × r − ω²r = (0.8i − 0.6j) − 9(0.3i + 0.4j) = <b>{a5[0]:.1f}i − {abs(a5[1]):.1f}j m/s²</b>.</p></div>

<h4>7. Check yourself</h4>
<ul>
<li>Is the coupler of a parallelogram linkage rotating? What is its angular velocity?</li>
<li>Two points on a wheel are at radii 0.1 m and 0.3 m. Compare their speeds and their normal accelerations.</li>
<li>A gear with 20 teeth drives one with 60 teeth. If the small gear turns at 900 rev/min clockwise, what does the large one do?</li>
<li>A turntable reaches 33⅓ rev/min in 2 s from rest at constant α. How many turns does it make while speeding up?</li>
<li>Why is the term ω × (ω × r) always directed toward the axis?</li>
</ul>

<h4>Summary</h4>
<p>Plane motion is translation (lines keep their direction), rotation about a fixed axis (points move on circles) or general plane motion (both). For rotation: ω = dθ/dt, α = dω/dt, ω dω = α dθ, with constant-α formulas mirroring rectilinear motion and angles in radians. A point at radius r has v = rω, a_t = rα, a_n = rω²; in vectors, v = ω × r and a = α × r + ω × (ω × r). Parts in rolling or meshing contact share rim speed: r₁ω₁ = r₂ω₂.</p>
'''
finish('dyrot', html)
