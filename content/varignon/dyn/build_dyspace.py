# builds dyspace.html: full chapter notes for Varignon Dynamics, Art. 2/7 (space curvilinear motion). Run from this folder.
import math, re
from figs import *

D = math.radians

def P3(o, x, y, z):
    # oblique view: x toward the viewer (down-left), y to the right, z up
    return (o[0] + y - 0.55 * x, o[1] - z + 0.42 * x)

# ---------- Figure 1: cylindrical coordinates ----------
o = (220, 230)
b = ''
for (x, y, z, lab) in ((110, 0, 0, 'x'), (0, 260, 0, 'y'), (0, 0, 200, 'z')):
    e = P3(o, x, y, z)
    b += line(o[0], o[1], e[0], e[1], 'ax') + t(e[0] + (6 if lab != 'x' else -10), e[1] + (4 if lab == 'y' else 0), lab, 'sm')
th = D(55)
r = 150
Px, Py = r * math.cos(th), r * math.sin(th)
z = 120
base = P3(o, Px, Py, 0)
top = P3(o, Px, Py, z)
b += line(o[0], o[1], base[0], base[1], 'c2') + line(base[0], base[1], top[0], top[1], 'ax', '4 3')
pts = [P3(o, 46 * math.cos(a), 46 * math.sin(a), 0) for a in [i * th / 20 for i in range(21)]]
b += poly(pts, 'ax') + t(pts[10][0] + 4, pts[10][1] + 16, 'θ', 'ti')
b += t((o[0] + base[0]) / 2 + 4, (o[1] + base[1]) / 2 + 18, 'r', 'ti') + t(base[0] + 8, (base[1] + top[1]) / 2, 'z', 'ti')
b += line(o[0], o[1], top[0], top[1], 'gr', '3 3') + t((o[0] + top[0]) / 2 - 18, (o[1] + top[1]) / 2 - 4, 'R', 'sm')
b += circle(top[0], top[1], 5, 'dt') + t(top[0] - 10, top[1] - 8, 'P', 'ti', 'end')
er = (math.cos(th), math.sin(th))
a1 = P3(o, Px + 70 * er[0], Py + 70 * er[1], z)
b += carrow(top[0], top[1], a1[0], a1[1], SKY) + ct(a1[0] + 4, a1[1] + 14, 'eᵣ', SKY, 'start', 14, True)
a2 = P3(o, Px - 70 * er[1], Py + 70 * er[0], z)
b += carrow(top[0], top[1], a2[0], a2[1], AMB) + ct(a2[0] + 6, a2[1] + 4, 'e_θ', AMB, 'start', 14, True)
b += carrow(top[0], top[1], top[0], top[1] - 60, PINK) + ct(top[0] + 6, top[1] - 56, 'k', PINK, 'start', 14, True)
b += t(520, 60, 'R = r eᵣ + z k', 'ti') + t(520, 84, 'r: horizontal distance from', 'sm') + t(520, 100, 'the z axis (not from O)', 'sm')
b += t(520, 124, 'θ: angle in the x-y plane', 'sm') + t(520, 148, 'z: height', 'sm') + t(520, 176, 'eᵣ and e_θ are horizontal', 'sm') + t(520, 192, 'and turn with θ; k does not.', 'sm')
fig1 = fig(1, svg(720, 300, 'Cylindrical coordinates r, theta and z of a point P with the unit vectors e_r, e_theta and k', b),
           'Cylindrical coordinates are polar coordinates in the horizontal plane plus a height z. The radial direction eᵣ is horizontal, pointing away from the z axis; e_θ is horizontal and at right angles to it; k is vertical.')

# ---------- Figure 2: a helix ----------
o = (200, 225)
b = line(o[0], o[1] + 10, o[0], 30, 'ax', '4 3') + t(o[0] + 6, 32, 'z (axis)', 'sm')
R0, pitch = 95, 60
pts = []
for i in range(0, 361 * 3 // 4 * 4 // 3 + 1):
    a = D(i * 2.6)
    if i * 2.6 > 900: break
    pts.append(P3(o, R0 * math.cos(a), R0 * math.sin(a), pitch * (i * 2.6) / 360))
b += poly(pts, 'c1')
a0 = D(360)
Pp = P3(o, R0 * math.cos(a0), R0 * math.sin(a0), pitch * 360 / 360)
tan = (-R0 * math.sin(a0) * D(1), R0 * math.cos(a0) * D(1), pitch / 360)
L = 70 / math.hypot(*tan)
Pv = P3(o, R0 * math.cos(a0) + tan[0] * L, R0 * math.sin(a0) + tan[1] * L, pitch * 360 / 360 + tan[2] * L)
b += circle(Pp[0], Pp[1], 5, 'dt') + carrow(Pp[0], Pp[1], Pv[0], Pv[1], AMB) + ct(Pv[0] + 6, Pv[1] + 4, 'v', AMB, 'start', 14, True)
Pa = P3(o, R0 * math.cos(a0) * 0.45, R0 * math.sin(a0) * 0.45, pitch * 360 / 360)
b += carrow(Pp[0], Pp[1], Pa[0], Pa[1], PINK) + ct(Pa[0] - 4, Pa[1] - 8, 'a', PINK, 'end', 14, True)
q1 = P3(o, 0, R0, pitch * 0.25); q2 = P3(o, 0, R0, pitch * 1.25)
b += line(q1[0] + 40, q1[1], q1[0] + 40, q2[1], 'ax') + line(q1[0] + 34, q1[1], q1[0] + 46, q1[1], 'ax') + line(q1[0] + 34, q2[1], q1[0] + 46, q2[1], 'ax') + t(q1[0] + 50, (q1[1] + q2[1]) / 2 + 4, 'pitch p', 'sm')
b += t(430, 60, 'Helix: r, θ̇ and ż constant', 'ti') + t(430, 86, 'vᵣ = 0, v_θ = rθ̇, v_z = ż', 'sm') + t(430, 104, 'speed v = √((rθ̇)² + ż²)', 'sm')
b += t(430, 132, 'aᵣ = −rθ̇² (toward the axis)', 'sm') + t(430, 150, 'a_θ = 0, a_z = 0', 'sm') + t(430, 178, 'The acceleration is horizontal', 'sm') + t(430, 194, 'even though the path climbs.', 'sm')
fig2 = fig(2, svg(700, 300, 'A helix around a vertical axis with the velocity tangent to it and the acceleration pointing to the axis', b),
           'A particle on a helix of radius r with steady θ̇ and ż. The velocity is tangent to the helix, climbing at the pitch angle. The acceleration points horizontally toward the axis, exactly as in circular motion.')

# ---------- Figure 3: unrolled cylinder ----------
ox, oy, w, h = 80, 50, 420, 150
b = rect(ox, oy, w, h, 'gr', 0) + line(ox, oy + h, ox + w, oy, 'c1')
b += t(ox + w / 2, oy + h + 22, 'one turn around: 2πr', 'sm', 'middle') + t(ox + w + 10, oy + h / 2 + 4, 'rise per turn: p', 'sm')
b += arcp(ox, oy + h, 60, 0, math.degrees(math.atan(h / w)), 'ax') + t(ox + 66, oy + h - 8, 'γ', 'ti')
b += t(ox + w / 2 - 30, oy + h / 2 - 16, 'path (one turn)', 'sm', 'middle')
b += t(ox, 30, 'Slit the cylinder along a vertical line and flatten it: the helix becomes a straight line.', 'sm')
b += t(ox, oy + h + 52, 'tan γ = p / (2πr)', 'ti') + t(ox + 170, oy + h + 52, 'v_θ = v cos γ', 'ti') + t(ox + 320, oy + h + 52, 'v_z = v sin γ', 'ti')
fig3 = fig(3, svg(660, 260, 'A cylinder unrolled into a rectangle, with the helix as its diagonal and the pitch angle gamma', b),
           'Unrolling the cylinder turns one turn of the helix into the diagonal of a rectangle 2πr wide and p tall. The pitch angle γ splits the speed into a horizontal part v cos γ (around the axis) and a vertical part v sin γ.')

# ---------- Figure 4: spherical coordinates ----------
o = (200, 240)
b = ''
for (x, y, z, lab) in ((100, 0, 0, 'x'), (0, 240, 0, 'y'), (0, 0, 190, 'z')):
    e = P3(o, x, y, z)
    b += line(o[0], o[1], e[0], e[1], 'ax') + t(e[0] + (6 if lab != 'x' else -10), e[1] + (4 if lab == 'y' else 0), lab, 'sm')
th, ph, Rr = D(50), D(35), 210
hx, hy = Rr * math.cos(ph) * math.cos(th), Rr * math.cos(ph) * math.sin(th)
zz = Rr * math.sin(ph)
foot = P3(o, hx, hy, 0); Pt = P3(o, hx, hy, zz)
b += line(o[0], o[1], foot[0], foot[1], 'ax', '4 3') + line(foot[0], foot[1], Pt[0], Pt[1], 'ax', '4 3')
b += col(o[0], o[1], Pt[0], Pt[1], SKY, 2.4) + t((o[0] + Pt[0]) / 2 - 14, (o[1] + Pt[1]) / 2 - 6, 'R', 'ti')
pts = [P3(o, 44 * math.cos(a), 44 * math.sin(a), 0) for a in [i * th / 20 for i in range(21)]]
b += poly(pts, 'ax') + t(pts[12][0] + 2, pts[12][1] + 16, 'θ', 'ti')
u = (math.cos(th), math.sin(th))
pts = [P3(o, 70 * math.cos(a) * u[0], 70 * math.cos(a) * u[1], 70 * math.sin(a)) for a in [i * ph / 20 for i in range(21)]]
b += poly(pts, 'c2') + t(pts[10][0] + 8, pts[10][1] + 2, 'φ', 'ti')
b += circle(Pt[0], Pt[1], 5, 'dt') + t(Pt[0] + 8, Pt[1] - 6, 'P (aircraft)', 'sm')
b += rect(o[0] - 12, o[1] - 6, 24, 12, 'body', 3) + t(o[0] - 18, o[1] + 4, 'radar at O', 'sm', 'end')
b += t(470, 60, 'R: straight-line range', 'sm') + t(470, 78, 'θ: azimuth (compass direction)', 'sm') + t(470, 96, 'φ: elevation above horizontal', 'sm')
b += t(470, 126, 'v_R = Ṙ', 'ti') + t(470, 146, 'v_θ = R θ̇ cos φ', 'ti') + t(470, 166, 'v_φ = R φ̇', 'ti')
b += t(470, 196, 'cos φ: the horizontal circle the', 'sm') + t(470, 212, 'azimuth sweeps has radius R cos φ.', 'sm')
fig4 = fig(4, svg(700, 290, 'Spherical coordinates: range R, azimuth theta and elevation phi of an aircraft tracked by radar', b),
           'Spherical coordinates as a tracking radar uses them: range R, azimuth θ measured in the horizontal plane, and elevation φ measured up from it. The azimuth rate acts on a circle of radius R cos φ, which is where the cosine in v_θ comes from.')

html = '''<h4>What this module is for</h4>
<p>Articles 2/3 to 2/6 described motion in a plane with three coordinate systems: rectangular, normal-tangential and polar. Real machines and vehicles often move in three dimensions: a car on a spiral parking ramp, the bucket of a ladder truck, a robot arm that swings, reaches and lifts, an aircraft watched by a radar. This module extends the plane descriptions to space. The good news is that almost nothing new is needed. Rectangular coordinates gain a z term; polar coordinates gain a height and become <b>cylindrical</b> coordinates; and for tracking problems there are <b>spherical</b> coordinates, which the course uses only lightly.</p>
<p>By the end you should be able to: find velocity and acceleration from a 3D position vector in rectangular form; use cylindrical components for spirals, helices and robot arms; handle the helix, including pitch and pitch angle; and find the velocity of a tracked object in spherical components.</p>

<h4>1. Rectangular coordinates in space</h4>
<p>With fixed axes x, y, z and fixed unit vectors i, j, k, the position, velocity and acceleration are</p>
<div class="lb-eq">R = x i + y j + z k &nbsp;&nbsp;&nbsp; v = ẋ i + ẏ j + ż k &nbsp;&nbsp;&nbsp; a = ẍ i + ÿ j + z̈ k</div>
<p>Because i, j and k never change direction, each component is simply differentiated on its own, and the three motions are independent, just as horizontal and vertical motion were independent for a projectile. The speed and the size of the acceleration come from the Pythagorean rule in three dimensions, v = √(ẋ² + ẏ² + ż²). Rectangular coordinates are the right choice when the forces or constraints are naturally described along fixed directions, or when the path is given as x(t), y(t), z(t).</p>

<h4>2. Cylindrical coordinates</h4>
<p>Cylindrical coordinates (r, θ, z) locate a point by a horizontal distance r from a fixed vertical axis, the angle θ of that horizontal line, and a height z (Figure 1). In the horizontal plane they are exactly the polar coordinates of Art. 2/6. The position vector is</p>
<div class="lb-eq">R = r eᵣ + z k</div>
''' + fig1 + '''
<p>Watch the letters. Here r is the distance from the <b>z axis</b>, measured horizontally; the distance from the origin is R = √(r² + z²). The unit vector eᵣ is horizontal, not along R. Since the polar results already account for the turning of eᵣ and e_θ, and k does not turn, the velocity and acceleration simply add a z term to the polar formulas:</p>
<div class="lb-eq">v = ṙ eᵣ + rθ̇ e_θ + ż k</div>
<div class="lb-eq">a = (r̈ − rθ̇²) eᵣ + (rθ̈ + 2ṙθ̇) e_θ + z̈ k</div>
<p>Everything you learned about the polar terms still applies: −rθ̇² is the centripetal part that points toward the axis, rθ̈ is the angular-acceleration part, and 2ṙθ̇ is the Coriolis part that appears whenever r changes while the line turns. The vertical part is just z̈. Cylindrical coordinates are natural for anything that turns about a fixed vertical axis while reaching in or out and moving up or down: a turntable crane, a spiral staircase, a radial-arm robot, or a bead sliding on a rotating rod that is also raised.</p>

<h4>3. The helix</h4>
<p>The most important special case is the <b>helix</b>: r constant, θ̇ constant and ż constant (Figure 2). Every term with ṙ, r̈, θ̈ or z̈ is zero, so</p>
<div class="lb-eq">vᵣ = 0, &nbsp; v_θ = rθ̇, &nbsp; v_z = ż &nbsp;&nbsp;&nbsp;&nbsp; aᵣ = −rθ̇², &nbsp; a_θ = 0, &nbsp; a_z = 0</div>
''' + fig2 + '''
<p>The speed is √((rθ̇)² + ż²), and the only acceleration is horizontal and toward the axis. It is as if the vertical motion were not there, which makes sense: steady climbing needs no acceleration.</p>
<p>A helix is usually described by its <b>pitch</b> p, the rise per complete turn. If you slit the cylinder and flatten it, one turn becomes the diagonal of a rectangle 2πr wide and p tall (Figure 3). The angle γ of that diagonal, the <b>pitch angle</b>, splits the speed into its around-the-axis part and its vertical part:</p>
<div class="lb-eq">tan γ = p / (2πr) &nbsp;&nbsp;&nbsp;&nbsp; rθ̇ = v cos γ &nbsp;&nbsp;&nbsp;&nbsp; ż = v sin γ</div>
''' + fig3 + '''
<p>Because the horizontal speed is v cos γ, the centripetal acceleration is aᵣ = −(v cos γ)²/r, a little less than v²/r. For a shallow ramp the difference is tiny; for a steep spiral it matters.</p>

<h4>4. Spherical coordinates (light)</h4>
<p>When an object is watched from a fixed point, the instrument measures a straight-line distance and two angles. Using the convention of this course, the <b>range</b> R is the distance from O, the <b>azimuth</b> θ is measured in the horizontal plane, and the <b>elevation</b> φ is measured up from the horizontal plane (Figure 4). The velocity components along the three spherical unit vectors are</p>
<div class="lb-eq">v_R = Ṙ &nbsp;&nbsp;&nbsp; v_θ = R θ̇ cos φ &nbsp;&nbsp;&nbsp; v_φ = R φ̇</div>
''' + fig4 + '''
<p>The cosine in v_θ is the only surprise: as the azimuth turns, the point moves on a horizontal circle of radius R cos φ, not R. The acceleration components are longer, and you will rarely need them by hand, but for reference they are</p>
<div class="lb-eq">a_R = R̈ − Rφ̇² − Rθ̇² cos² φ</div>
<div class="lb-eq">a_θ = (cos φ / R) d(R²θ̇)/dt − 2Rθ̇φ̇ sin φ &nbsp;&nbsp;&nbsp; a_φ = (1/R) d(R²φ̇)/dt + Rθ̇² sin φ cos φ</div>
<p>Spherical coordinates pay off when the data arrive in that form (radar, laser trackers, telescopes) or when a body rotates about a fixed point, like a ladder that swings and tilts about its base.</p>

<h4>5. Choosing a coordinate system</h4>
<ul>
<li><b>Rectangular</b> when the path is given as x, y, z functions or the forces act along fixed directions.</li>
<li><b>Cylindrical</b> when there is a fixed axis of rotation plus radial and vertical motion: spirals, helices, turntables, radial-arm robots.</li>
<li><b>Spherical</b> when the motion is measured from, or turns about, a single fixed point: tracking, swinging-and-tilting booms.</li>
</ul>
<p>The physical velocity and acceleration are the same in every system; only their components differ. When in doubt, solve in the system that matches the measurements, then convert. A good check is that the speed comes out the same either way.</p>

<h4>6. Common mistakes</h4>
<ul>
<li>Taking cylindrical r as the distance from the origin. It is the horizontal distance from the z axis.</li>
<li>Using rθ̇ as the speed along a helix. Add the vertical part: v = √((rθ̇)² + ż²).</li>
<li>Writing the helix acceleration as v²/r. Only the horizontal speed counts: aᵣ = (rθ̇)²/r = rθ̇².</li>
<li>Dropping the Coriolis term 2ṙθ̇ when an arm extends while it turns.</li>
<li>Forgetting cos φ in the spherical v_θ, or measuring φ from the vertical when this course measures it from the horizontal.</li>
<li>Working with θ̇ in degrees or revolutions per minute. Convert to rad/s first.</li>
</ul>

<h4>7. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · Rectangular components</b>A particle moves with R = 2t² i + 3t j + t³ k (meters, t in seconds). Find its speed and the size of its acceleration at t = 2 s.
<p>v = 4t i + 3 j + 3t² k = 8 i + 3 j + 12 k m/s at t = 2, so v = √(64 + 9 + 144) = <b>14.7 m/s</b>. a = 4 i + 6t k = 4 i + 12 k m/s², so a = √(16 + 144) = <b>12.6 m/s²</b>. Each component was differentiated separately; nothing couples them.</p></div>
<div class="lb-ex"><b>Example 2 · A helical slide</b>A playground slide is a helix of radius 2.0 m that drops 1.5 m per turn. A child slides at a steady 4.0 m/s. Find θ̇, the vertical speed and the acceleration.
<p>Pitch angle: tan γ = 1.5/(2π × 2.0) = 0.119, so γ = 6.81°. Around the axis: v_θ = 4.0 cos 6.81° = 3.97 m/s, so θ̇ = 3.97/2.0 = <b>1.99 rad/s</b>. Vertically: ż = −4.0 sin 6.81° = <b>−0.474 m/s</b> (downward). With r, θ̇ and ż constant, the only acceleration is aᵣ = −rθ̇² = −(2.0)(1.99)² = <b>−7.89 m/s²</b>: 7.89 m/s² horizontally toward the central pole, a little less than v²/r = 8.0 m/s².</p></div>
<div class="lb-ex"><b>Example 3 · A radial-arm robot</b>At one instant a robot's gripper is at r = 1.2 m from the vertical axis. The arm extends at ṙ = 0.50 m/s (constant), turns at θ̇ = 0.80 rad/s with θ̈ = 0.30 rad/s², and the carriage rises at ż = 0.25 m/s with z̈ = −0.10 m/s². Find the speed and acceleration of the gripper.
<p>Velocity: vᵣ = 0.50, v_θ = (1.2)(0.80) = 0.96, v_z = 0.25 m/s, so v = √(0.25 + 0.9216 + 0.0625) = <b>1.11 m/s</b>. Acceleration: aᵣ = 0 − (1.2)(0.80)² = −0.768 m/s²; a_θ = (1.2)(0.30) + 2(0.50)(0.80) = 0.36 + 0.80 = 1.16 m/s²; a_z = −0.10 m/s². a = √(0.590 + 1.346 + 0.010) = <b>1.39 m/s²</b>. The Coriolis term 0.80 m/s² is the biggest single piece, which is why robot designers care about it.</p></div>
<div class="lb-ex"><b>Example 4 · Radar tracking</b>A radar measures an aircraft at R = 6000 m with Ṙ = 120 m/s, azimuth rate θ̇ = 0.010 rad/s, elevation φ = 20° and φ̇ = 0.0050 rad/s. Find the aircraft's speed.
<p>v_R = <b>120 m/s</b>. v_θ = Rθ̇ cos φ = (6000)(0.010)(cos 20°) = <b>56.4 m/s</b>. v_φ = Rφ̇ = (6000)(0.0050) = <b>30 m/s</b>. The three are at right angles, so v = √(120² + 56.4² + 30²) = <b>136 m/s</b>.</p></div>
<div class="lb-ex"><b>Example 5 · The same helix in two systems</b>R = 3 cos 2t i + 3 sin 2t j + 0.5t k (meters, seconds). Find the speed and acceleration, and check them with cylindrical coordinates.
<p>Rectangular: v = −6 sin 2t i + 6 cos 2t j + 0.5 k, so v = √(36 + 0.25) = <b>6.02 m/s</b>, the same at every instant. a = −12 cos 2t i − 12 sin 2t j, size <b>12 m/s²</b>, and it is −4 times the horizontal part of R, so it points at the z axis. Cylindrical: r = 3 m, θ̇ = 2 rad/s and ż = 0.5 m/s are all constant, a helix. v = √((3 × 2)² + 0.5²) = 6.02 m/s and aᵣ = −rθ̇² = −12 m/s², toward the axis. Both systems agree.</p></div>

<h4>8. Check yourself</h4>
<ul>
<li>In cylindrical coordinates, which unit vectors turn as the particle moves, and which one does not?</li>
<li>A car drives up a spiral ramp at constant speed. Is its acceleration zero? Which way does it point?</li>
<li>If the robot in Example 3 stopped extending (ṙ = 0), which acceleration term would disappear?</li>
<li>Why is the spherical v_θ multiplied by cos φ? What happens to it when the aircraft is directly overhead?</li>
<li>Write the speed of a helix in terms of its radius, pitch and θ̇. (v = θ̇ √(r² + (p/2π)²).)</li>
</ul>

<h4>Summary</h4>
<p>Rectangular coordinates in space differentiate each of x, y and z on its own. Cylindrical coordinates are polar coordinates plus a height: v = ṙ eᵣ + rθ̇ e_θ + ż k and a = (r̈ − rθ̇²) eᵣ + (rθ̈ + 2ṙθ̇) e_θ + z̈ k, with r measured horizontally from the axis. A helix has constant r, θ̇ and ż, so its only acceleration is −rθ̇² toward the axis, and its pitch angle satisfies tan γ = p/(2πr). Spherical coordinates (range, azimuth, elevation) give v_R = Ṙ, v_θ = Rθ̇ cos φ and v_φ = Rφ̇. Pick the system that matches the measurements or the constraint, and check that the speed agrees.</p>
'''

# subscripts: in html text use <sub>, inside SVG use plain letters
parts = re.split(r'(<svg.*?</svg>)', html, flags=re.S)
def fix_svg(s):
    return s.replace('e_θ', 'eθ').replace('v_θ', 'vθ').replace('a_θ', 'aθ').replace('v_z', 'vz').replace('a_z', 'az').replace('v_R', 'vR').replace('v_φ', 'vφ')
def fix_txt(s):
    for a in ('e', 'v', 'a'):
        s = s.replace(a + '_θ', a + '<sub>θ</sub>')
    for a, b in (('v_z', 'v<sub>z</sub>'), ('a_z', 'a<sub>z</sub>'), ('v_R', 'v<sub>R</sub>'), ('a_R', 'a<sub>R</sub>'), ('v_φ', 'v<sub>φ</sub>'), ('a_φ', 'a<sub>φ</sub>')):
        s = s.replace(a, b)
    return s
html = ''.join(fix_svg(p) if p.startswith('<svg') else fix_txt(p) for p in parts)
open('dyspace.html', 'w', encoding='utf-8').write(html)
print('dyspace.html', len(re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', html, flags=re.S).split()), 'words (rough)')
