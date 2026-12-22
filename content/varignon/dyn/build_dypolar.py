# builds dypolar.html: full chapter notes for Varignon Dynamics, Art. 2/6 (polar coordinates r-theta). Run from this folder.
import math
from figs import *

D = math.radians

def pol(O, r, th):
    return (O[0] + r * math.cos(D(th)), O[1] - r * math.sin(D(th)))

# ---------- Figure 1: polar coordinates and the two unit vectors ----------
O = (110, 250)
r0, th0 = 190, 38
P = pol(O, r0, th0)
b = line(O[0], O[1], 520, O[1], 'ax') + line(O[0], O[1], O[0], 30, 'ax') + t(526, O[1] + 4, 'x', 'sm') + t(O[0], 24, 'y', 'sm', 'middle') + t(O[0] - 12, O[1] + 16, 'O', 'ti')
b += col(O[0], O[1], P[0], P[1], '#94a3b8', 1.6)
b += col(P[0], P[1], P[0], O[1], '#64748b', 1.2, '4 3') + col(P[0], O[1], O[0], O[1], '#64748b', 1.2, '4 3')
b += arcp(O[0], O[1], 60, 0, th0, 'ax') + t(O[0] + 70, O[1] - 20, 'θ', 'ti')
er = pol((0, 0), 1, th0); et = (-math.sin(D(th0)), -math.cos(D(th0)))  # screen coords of e_theta: (-sin, -cos)
b += carrow(P[0], P[1], P[0] + 58 * er[0], P[1] + 58 * er[1], SKY) + ct(P[0] + 64 * er[0], P[1] + 62 * er[1] - 4, 'eᵣ', SKY, 'start', 15, True)
b += carrow(P[0], P[1], P[0] + 58 * et[0], P[1] + 58 * et[1], AMB) + ct(P[0] + 62 * et[0] - 8, P[1] + 62 * et[1] - 4, 'e_θ', AMB, 'end', 15, True)
b += circle(P[0], P[1], 5, 'dt') + t(P[0] + 10, P[1] + 20, 'P', 'ti')
b += ct((O[0] + P[0]) / 2 - 20, (O[1] + P[1]) / 2 - 10, 'r', '#cbd5e1', 'end', 15, True)
b += t(P[0] + 4, (P[1] + O[1]) / 2, 'y = r sin θ', 'sm') + t((P[0] + O[0]) / 2, O[1] + 18, 'x = r cos θ', 'sm', 'middle')
b += t(560, 90, 'Position: r and θ', 'ti') + t(560, 116, 'eᵣ: along the line from O to P,', 'sm') + t(560, 132, 'pointing outward', 'sm')
b += t(560, 160, 'e_θ: perpendicular to eᵣ,', 'sm') + t(560, 176, 'pointing the way θ increases', 'sm')
b += t(560, 206, 'Both unit vectors turn as P', 'sm') + t(560, 222, 'moves, unlike i and j.', 'sm')
fig1 = fig(1, svg(740, 290, 'Polar coordinates r and theta of a point P with the radial and transverse unit vectors', b),
           'Polar coordinates locate P by its distance r from the fixed point O and the angle θ measured from a fixed line. At P the unit vector eᵣ points away from O and e_θ points at right angles to it, in the direction of increasing θ. The Cartesian coordinates are x = r cos θ and y = r sin θ.')

# ---------- Figure 2: velocity components along a spiral path ----------
O = (170, 260)
rr = lambda th: 50 + 85 * D(th) / math.pi * 1.0 + 0
rr = lambda th: 40 + 0.9 * th
pts = [pol(O, rr(a), a) for a in range(0, 165, 3)]
b = line(O[0], O[1], 470, O[1], 'ax') + t(O[0] - 12, O[1] + 16, 'O', 'ti') + poly(pts, 'gr')
thp = 70
Pp = pol(O, rr(thp), thp)
b += col(O[0], O[1], Pp[0], Pp[1], '#94a3b8', 1.4, '4 3')
erv = (math.cos(D(thp)), -math.sin(D(thp))); etv = (-math.sin(D(thp)), -math.cos(D(thp)))
drdt = 0.9 * 180 / math.pi * 0.0 + 0.9 * (1.0)  # dr/dtheta in px per degree, with thetadot constant
rdot = 0.9 * (180 / math.pi)  # px per rad of theta
vr, vt = rdot, rr(thp)
sc = 0.62
vtot = (vr * erv[0] + vt * etv[0], vr * erv[1] + vt * etv[1])
b += carrow(Pp[0], Pp[1], Pp[0] + sc * vr * erv[0], Pp[1] + sc * vr * erv[1], SKY) + ct(Pp[0] + sc * vr * erv[0] + 6, Pp[1] + sc * vr * erv[1] - 6, 'vᵣ = ṙ', SKY, 'start', 13, True)
b += carrow(Pp[0], Pp[1], Pp[0] + sc * vt * etv[0], Pp[1] + sc * vt * etv[1], AMB) + ct(Pp[0] + sc * vt * etv[0] - 6, Pp[1] + sc * vt * etv[1] - 8, 'v_θ = rθ̇', AMB, 'end', 13, True)
b += carrow(Pp[0], Pp[1], Pp[0] + sc * vtot[0], Pp[1] + sc * vtot[1], TEAL, 3) + ct(Pp[0] + sc * vtot[0] - 6, Pp[1] + sc * vtot[1] - 10, 'v', TEAL, 'end', 15, True)
b += col(Pp[0] + sc * vr * erv[0], Pp[1] + sc * vr * erv[1], Pp[0] + sc * vtot[0], Pp[1] + sc * vtot[1], '#64748b', 1.2, '4 3')
b += col(Pp[0] + sc * vt * etv[0], Pp[1] + sc * vt * etv[1], Pp[0] + sc * vtot[0], Pp[1] + sc * vtot[1], '#64748b', 1.2, '4 3')
b += circle(Pp[0], Pp[1], 5, 'dt') + t(Pp[0] + 8, Pp[1] + 18, 'P', 'ti')
b += t(500, 100, 'The velocity has two parts:', 'ti') + t(500, 126, 'vᵣ = ṙ: how fast r grows', 'sm') + t(500, 142, '(along the line from O)', 'sm')
b += t(500, 170, 'v_θ = rθ̇: how fast the line', 'sm') + t(500, 186, 'swings, times its length r', 'sm')
b += t(500, 216, 'v = √(vᵣ² + v_θ²), tangent', 'sm') + t(500, 232, 'to the path', 'sm')
fig2 = fig(3, svg(740, 290, 'A spiral path with the velocity resolved into radial and transverse components', b),
           'Velocity in polar coordinates. A particle spiraling outward as the line OP turns has a radial velocity vᵣ = ṙ (growth of the distance) and a transverse velocity v_θ = rθ̇ (the swinging of the line). The resultant v is tangent to the path.')

# ---------- Figure 3: how the unit vectors rotate ----------
cx, cy = 180, 200
R = 120
a0, da = 30, 40
def seg(ang, length, color, label, lx, ly, anchor='start'):
    p = pol((cx, cy), length, ang)
    return carrow(cx, cy, p[0], p[1], color, 2.6) + ct(p[0] + lx, p[1] + ly, label, color, anchor, 14, True)
b = line(cx, cy, cx + 150, cy, 'ax') + t(cx - 12, cy + 16, 'O', 'ti') + arcp(cx, cy, 70, a0, a0 + da, 'ax') + t(cx + 76, cy - 46, 'Δθ', 'sm')
b += seg(a0, R, SKY, 'eᵣ(θ)', 10, 18) + seg(a0 + da, R, VIO, 'eᵣ(θ+Δθ)', 4, -8)
Pa, Pb = pol((cx, cy), R, a0), pol((cx, cy), R, a0 + da)
b += carrow(Pa[0], Pa[1], Pb[0], Pb[1], PINK, 3) + ct((Pa[0] + Pb[0]) / 2 + 12, (Pa[1] + Pb[1]) / 2 - 8, 'Δeᵣ', PINK, 'start', 14, True)
# right panel: e_theta
cx2, cy2 = 520, 200
def seg2(ang, length, color, label, lx, ly, anchor='start'):
    p = pol((cx2, cy2), length, ang)
    return carrow(cx2, cy2, p[0], p[1], color, 2.6) + ct(p[0] + lx, p[1] + ly, label, color, anchor, 14, True)
b += line(cx2, cy2, cx2 + 150, cy2, 'ax') + t(cx2 - 12, cy2 + 16, 'O', 'ti')
b += seg2(a0 + 90, R, AMB, 'e_θ(θ)', 6, 0) + seg2(a0 + da + 90, R, VIO, 'e_θ(θ+Δθ)', -8, 20, 'end')
Pa, Pb = pol((cx2, cy2), R, a0 + 90), pol((cx2, cy2), R, a0 + da + 90)
b += carrow(Pa[0], Pa[1], Pb[0], Pb[1], PINK, 3) + ct((Pa[0] + Pb[0]) / 2 - 12, (Pa[1] + Pb[1]) / 2 - 10, 'Δe_θ', PINK, 'end', 14, True)
b += t(cx, 262, 'Δeᵣ ≈ Δθ e_θ  (it points along e_θ)', 'sm', 'middle') + t(cx2, 262, 'Δe_θ ≈ −Δθ eᵣ  (it points back toward O)', 'sm', 'middle')
fig3 = fig(2, svg(720, 280, 'The radial and transverse unit vectors before and after a small turn through the angle delta theta', b),
           'Why polar acceleration has extra terms. When the line OP turns through a small angle Δθ, the unit vector eᵣ changes by about Δθ in the direction of e_θ, and e_θ changes by about Δθ in the direction of −eᵣ. Dividing by Δt gives deᵣ/dt = θ̇ e_θ and de_θ/dt = −θ̇ eᵣ.')

# ---------- Figure 4: collar on a turning rod ----------
O = (90, 220)
th = 34
rc = 190
Pc = pol(O, rc, th)
b = line(O[0], O[1], 520, O[1], 'ax') + t(O[0] - 12, O[1] + 16, 'O', 'ti')
Q = pol(O, 270, th)
b += '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#64748b" stroke-width="7" stroke-linecap="round"/>' % (O[0], O[1], Q[0], Q[1])
b += arcp(O[0], O[1], 80, 0, th, 'ax') + t(O[0] + 88, O[1] - 20, 'θ', 'ti')
# rotation arrow around the end of the rod
b += arcp(O[0], O[1], 285, th + 2, th + 16, 'c2') + ct(O[0] + 285 * math.cos(D(th + 17)) + 4, O[1] - 285 * math.sin(D(th + 17)) - 2, 'θ̇', '#cbd5e1', 'start', 14, True)
er = (math.cos(D(th)), -math.sin(D(th))); et = (-math.sin(D(th)), -math.cos(D(th)))
b += circle(Pc[0], Pc[1], 9, 'dt')
sc = 1.0
b += carrow(Pc[0], Pc[1], Pc[0] + 60 * er[0], Pc[1] + 60 * er[1], SKY) + ct(Pc[0] + 64 * er[0] + 2, Pc[1] + 64 * er[1] + 6, 'vᵣ = ṙ', SKY, 'start', 12, True)
b += carrow(Pc[0], Pc[1], Pc[0] + 62 * et[0], Pc[1] + 62 * et[1], AMB) + ct(Pc[0] + 66 * et[0] - 4, Pc[1] + 66 * et[1] - 4, 'v_θ = rθ̇', AMB, 'end', 12, True)
# accelerations drawn on the other side of the rod
Pd = Pc
b += carrow(Pd[0], Pd[1], Pd[0] - 70 * er[0], Pd[1] - 70 * er[1], PINK, 3) + ct(Pd[0] - 74 * er[0] + 14, Pd[1] - 74 * er[1] + 26, 'aᵣ = −rθ̇²', PINK, 'start', 12, True)
b += carrow(Pd[0], Pd[1], Pd[0] - 50 * et[0], Pd[1] - 50 * et[1], VIO, 3) + ct(Pd[0] - 54 * et[0] + 4, Pd[1] - 54 * et[1] + 14, 'a_θ = 2ṙθ̇', VIO, 'start', 12, True)
b += t(540, 70, 'Collar on a turning rod', 'ti') + t(540, 96, 'ṙ &gt; 0 and θ̇ &gt; 0, both constant', 'sm')
b += t(540, 130, 'aᵣ = −rθ̇²: centripetal, toward O', 'sm') + t(540, 160, 'a_θ = 2ṙθ̇: Coriolis term. The rod', 'sm')
b += t(540, 176, 'drags the collar sideways faster as it', 'sm') + t(540, 192, 'moves out, so the collar must be', 'sm') + t(540, 208, 'pushed along e_θ even though', 'sm') + t(540, 224, 'neither ṙ nor θ̇ is changing.', 'sm')
fig4 = fig(4, svg(740, 270, 'A collar sliding outward along a rotating rod with velocity and acceleration components', b),
           'A collar sliding outward at constant ṙ on a rod that turns at constant θ̇. Even though nothing is speeding up in the r or θ variables, the acceleration is not zero: it has an inward part rθ̇² and a transverse part 2ṙθ̇.')

# ---------- numbers ----------
# example 1
r1, rd1, td1 = 0.60, 0.80, 2.0
v1 = (rd1, r1 * td1, math.hypot(rd1, r1 * td1)); a1 = (-r1 * td1 ** 2, 2 * rd1 * td1); a1m = math.hypot(*a1)
# example 2: cardioid r = 0.2(1+cos th), thetadot = 4
th2 = D(60); w2 = 4.0
r2 = 0.2 * (1 + math.cos(th2)); rd2 = -0.2 * math.sin(th2) * w2; rdd2 = -0.2 * math.cos(th2) * w2 ** 2
v2t = r2 * w2; v2 = math.hypot(rd2, v2t)
ar2 = rdd2 - r2 * w2 ** 2; at2 = 2 * rd2 * w2; a2 = math.hypot(ar2, at2)
# example 3: slotted disk 120 rev/min, r = 0.25, rdot = 0.5
w3 = 120 * 2 * math.pi / 60; r3, rd3 = 0.25, 0.5
ar3 = -r3 * w3 ** 2; at3 = 2 * rd3 * w3; a3 = math.hypot(ar3, at3)
# example 4: convert components
vr4, vt4, th4 = 3.0, 2.0, 40
vx4 = vr4 * math.cos(D(th4)) - vt4 * math.sin(D(th4)); vy4 = vr4 * math.sin(D(th4)) + vt4 * math.cos(D(th4))
# example 5: radar
r5, rd5, td5 = 4000, -150, 0.020
vt5 = r5 * td5; v5 = math.hypot(rd5, vt5)

html = f'''<h4>What this module is for</h4>
<p>In the last module you described motion with fixed x and y axes. That is natural when something is thrown, but many motions are described much more simply from a fixed point by a <b>distance and an angle</b>: a radar tracking an aircraft, a pin sliding in a rotating slot, a robot arm swinging out, a collar riding on a spinning rod. The fixed x-y directions do not match what is happening there, so the description gets awkward. Polar coordinates fit the geometry of the problem.</p>
<p>By the end you should be able to: set up r and θ for a problem; write the velocity and acceleration of a particle in radial and transverse components; explain where the terms rθ̇² and 2ṙθ̇ come from; and convert between polar and rectangular components.</p>

<h4>1. Polar coordinates and unit vectors</h4>
<p>Pick a fixed point O (the pole) and a fixed reference line through it. A point P is located by its distance <b>r</b> from O and the angle <b>θ</b> between the reference line and the line OP, measured counterclockwise and always in radians when it appears in a formula. The relation to x and y is the familiar one: x = r cos θ, y = r sin θ.</p>
<p>At P we attach two perpendicular unit vectors, the <b>radial</b> unit vector eᵣ (along OP, pointing outward) and the <b>transverse</b> unit vector e_θ (at right angles, pointing in the direction of increasing θ). Any vector, including velocity and acceleration, can be written as a sum of an eᵣ part and an e_θ part. The position vector itself is simple: r = r eᵣ.</p>
''' + fig1 + '''
<p>There is one subtle difference from i and j. The Cartesian unit vectors always point the same way, so they drop out when you differentiate. The polar unit vectors <i>change direction</i> whenever θ changes, so they must be differentiated too. That one fact produces every term in this module that looks unfamiliar.</p>

<h4>2. How the unit vectors change</h4>
<p>Suppose the line OP turns through a small angle Δθ in a short time Δt. Both unit vectors turn with it. Draw eᵣ before and after, starting from the same point: the change Δeᵣ is a tiny vector that is perpendicular to eᵣ, so it points along e_θ, and its length is about Δθ (a tiny arc of a unit circle). The same picture rotated 90° shows that Δe_θ points along −eᵣ with length Δθ. Dividing by Δt and taking the limit:</p>
<div class="lb-eq">deᵣ/dt = θ̇ e_θ &nbsp;&nbsp;&nbsp;&nbsp; de_θ/dt = −θ̇ eᵣ</div>
''' + fig3 + '''
<h4>3. Velocity</h4>
<p>Start with r = r eᵣ and differentiate with the product rule:</p>
<div class="lb-eq">v = ṙ = ṙ eᵣ + r (deᵣ/dt) = ṙ eᵣ + rθ̇ e_θ</div>
<p>So the velocity has two components:</p>
<ul>
<li><b>Radial</b>: vᵣ = ṙ. It is the rate at which the distance from O is changing.</li>
<li><b>Transverse</b>: v_θ = rθ̇. It is the speed at which P would move if r were frozen and only the angle changed: the angular speed times the radius.</li>
</ul>
<p>The speed is v = √(vᵣ² + v_θ²), and the velocity is tangent to the path. The direction is found from tan β = v_θ/vᵣ, where β is the angle between the velocity and the radial line. Be careful with units: θ̇ must be in rad/s. A speed of 120 rev/min is 120 × 2π/60 = 12.57 rad/s.</p>
''' + fig2 + '''
<h4>4. Acceleration</h4>
<p>Differentiate once more. The velocity is ṙ eᵣ + rθ̇ e_θ, so every product gets two terms and each unit vector produces a turning term:</p>
<div class="lb-eq">a = (r̈ − rθ̇²) eᵣ + (rθ̈ + 2ṙθ̇) e_θ</div>
<p>Take the pieces one by one.</p>
<ul>
<li><b>r̈</b>: the radial acceleration of the distance itself. If r changes at a steady rate this is zero.</li>
<li><b>−rθ̇²</b>: this comes from the turning of the velocity vector v_θ e_θ. It is the familiar centripetal acceleration, pointing inward toward O. It exists whenever the line is turning, even if r is constant. It never disappears just because r̈ = 0.</li>
<li><b>rθ̈</b>: the transverse acceleration due to the angular speed changing (angular acceleration times radius).</li>
<li><b>2ṙθ̇</b>: the <b>Coriolis term</b>. Two things contribute equally: ṙ eᵣ turns as θ changes, and v_θ = rθ̇ grows when r grows. Together that is 2ṙθ̇. It only appears when the particle moves radially while the line is turning.</li>
</ul>
<p>An equivalent form of the transverse component is a_θ = (1/r) d(r²θ̇)/dt, which makes it obvious that a_θ = 0 when r²θ̇ stays constant (the situation for planetary motion). The magnitude is a = √(aᵣ² + a_θ²).</p>
<p>Two cases worth memorizing: a particle on a circle (ṙ = r̈ = 0) has aᵣ = −rθ̇² and a_θ = rθ̈, which are the normal and tangential accelerations you already know; and a collar sliding outward at constant ṙ on an arm turning at constant θ̇ has aᵣ = −rθ̇² and a_θ = 2ṙθ̇, and these are not zero even though nothing seems to speed up.</p>
''' + fig4 + '''
<h4>5. A method for polar-coordinate problems</h4>
<ol>
<li>Choose the pole O and the reference line, and draw eᵣ and e_θ at the particle.</li>
<li>Write down r, ṙ, r̈, θ̇ and θ̈ at the instant asked about. If r is given as a function of θ (a path r = f(θ)), differentiate with respect to time using the chain rule: ṙ = f′(θ) θ̇ and r̈ = f″(θ) θ̇² + f′(θ) θ̈.</li>
<li>Put everything in rad and rad/s.</li>
<li>Compute the four components vᵣ, v_θ, aᵣ and a_θ with the formulas. Keep the signs: aᵣ is often negative.</li>
<li>Combine into magnitudes and angles. If you need x-y components, rotate: vₓ = vᵣ cos θ − v_θ sin θ and v<sub>y</sub> = vᵣ sin θ + v_θ cos θ (and the same for a).</li>
</ol>

<h4>6. Common mistakes</h4>
<ul>
<li>Dropping the −rθ̇² term because r̈ = 0. A particle moving on a circle accelerates toward the center.</li>
<li>Forgetting the Coriolis term, or writing it without the factor 2.</li>
<li>Using θ̇ in rev/min or degrees per second.</li>
<li>Treating eᵣ and e_θ as fixed, like i and j.</li>
<li>Mixing up which component is which: the radial component of velocity is ṙ and the transverse is rθ̇, not the other way around.</li>
<li>Choosing polar coordinates when the motion is a straight line along an axis. Use the simplest coordinates the problem allows.</li>
</ul>

<h4>7. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · Collar on a turning rod</b>A collar slides outward on a rod at a constant ṙ = 0.80 m/s while the rod turns at a constant θ̇ = 2.0 rad/s. Find the velocity and acceleration when r = 0.60 m.
<p>Constant rates mean r̈ = 0 and θ̈ = 0. Velocity: vᵣ = ṙ = 0.80 m/s, v_θ = rθ̇ = (0.60)(2.0) = 1.20 m/s, so v = √(0.80² + 1.20²) = ''' + '%.2f' % v1[2] + ''' m/s. Acceleration: aᵣ = r̈ − rθ̇² = 0 − (0.60)(4.0) = −2.40 m/s²; a_θ = rθ̈ + 2ṙθ̇ = 0 + 2(0.80)(2.0) = 3.20 m/s². So a = √(2.40² + 3.20²) = ''' + '%.2f' % a1m + ''' m/s². Both components are present although the rates are constant.</p></div>
<div class="lb-ex"><b>Example 2 · A path given as r(θ)</b>A particle moves on the path r = 0.2(1 + cos θ) m with θ̇ = 4.0 rad/s constant. Find its speed and acceleration at θ = 60°.
<p>With θ̇ constant, θ̈ = 0. At 60°: r = 0.2(1 + 0.5) = ''' + '%.3f' % r2 + ''' m. By the chain rule, ṙ = −0.2 sin θ · θ̇ = −0.2(0.866)(4.0) = ''' + '%.3f' % rd2 + ''' m/s and r̈ = −0.2 cos θ · θ̇² = −0.2(0.5)(16) = ''' + '%.2f' % rdd2 + ''' m/s². Velocity: v_θ = rθ̇ = (0.300)(4.0) = 1.20 m/s, so v = √(0.693² + 1.20²) = ''' + '%.2f' % v2 + ''' m/s. Acceleration: aᵣ = r̈ − rθ̇² = −1.60 − (0.300)(16) = ''' + '%.2f' % ar2 + ''' m/s²; a_θ = 2ṙθ̇ = 2(−0.693)(4.0) = ''' + '%.2f' % at2 + ''' m/s². So a = ''' + '%.2f' % a2 + ''' m/s².</p></div>
<div class="lb-ex"><b>Example 3 · Pin in a spinning slot</b>A slot in a disk turns at 120 rev/min. A pin in the slot is 0.25 m from the center and is moving outward along the slot at 0.50 m/s, with no change in either rate. Find the pin&rsquo;s acceleration.
<p>Convert first: θ̇ = 120 × 2π/60 = ''' + '%.2f' % w3 + ''' rad/s. Then aᵣ = −rθ̇² = −(0.25)(''' + '%.2f' % w3 + ''')² = ''' + '%.1f' % ar3 + ''' m/s² and a_θ = 2ṙθ̇ = 2(0.50)(''' + '%.2f' % w3 + ''') = ''' + '%.2f' % at3 + ''' m/s². The magnitude is ''' + '%.1f' % a3 + ''' m/s², about 4.2 g. The slot wall must supply that transverse push, which is what a force analysis would use next.</p></div>
<div class="lb-ex"><b>Example 4 · Converting to x-y components</b>At the instant θ = 40° a particle has vᵣ = 3.0 m/s and v_θ = 2.0 m/s. Find vₓ and v<sub>y</sub>.
<p>Rotate through θ: vₓ = vᵣ cos θ − v_θ sin θ = 3.0(0.766) − 2.0(0.643) = ''' + '%.2f' % vx4 + ''' m/s; v<sub>y</sub> = vᵣ sin θ + v_θ cos θ = 3.0(0.643) + 2.0(0.766) = ''' + '%.2f' % vy4 + ''' m/s. Check: √(1.01² + 3.46²) = 3.60 m/s = √(3² + 2²). The speed does not depend on the axes you pick.</p></div>
<div class="lb-ex"><b>Example 5 · Radar tracking</b>A radar station measures an approaching aircraft at r = 4000 m, with ṙ = −150 m/s and θ̇ = 0.020 rad/s. How fast is the aircraft moving?
<p>vᵣ = ṙ = −150 m/s (toward the station) and v_θ = rθ̇ = (4000)(0.020) = ''' + '%.0f' % vt5 + ''' m/s. The speed is √(150² + 80²) = ''' + '%.0f' % v5 + ''' m/s. A radar only reports r and θ and their rates, so this is exactly the calculation it does.</p></div>

<h4>8. Check yourself</h4>
<ul>
<li>Why do eᵣ and e_θ have to be differentiated, while i and j do not?</li>
<li>A particle moves around a circle of radius 2 m at a steady 3 rad/s. What are vᵣ, v_θ, aᵣ and a_θ?</li>
<li>Where does the factor 2 in the Coriolis term come from?</li>
<li>Can aᵣ be nonzero when r̈ = 0? Give an example.</li>
<li>If r²θ̇ is constant, what can you say about a_θ?</li>
<li>When would you choose polar coordinates instead of x-y coordinates?</li>
</ul>

<h4>Summary</h4>
<p>In polar coordinates P is located by r and θ, and the unit vectors eᵣ and e_θ turn with the particle: deᵣ/dt = θ̇ e_θ and de_θ/dt = −θ̇ eᵣ. The velocity is v = ṙ eᵣ + rθ̇ e_θ. The acceleration is a = (r̈ − rθ̇²) eᵣ + (rθ̈ + 2ṙθ̇) e_θ, where −rθ̇² is the centripetal term and 2ṙθ̇ the Coriolis term. Use rad/s, differentiate r(θ) with the chain rule when needed, and convert to x-y components with a rotation by θ only if the problem asks for them.</p>
'''

import re as _re
def _fix(m):
    sub = '<tspan baseline-shift="sub" font-size="75%">θ</tspan>'
    return m.group(0).replace('e_θ', 'e' + sub).replace('v_θ', 'v' + sub).replace('a_θ', 'a' + sub)
html = _re.sub(r'<svg.*?</svg>', _fix, html, flags=_re.S)
parts = _re.split(r'(<svg.*?</svg>)', html, flags=_re.S)
html = ''.join(p if p.startswith('<svg') else p.replace('e_θ', 'e<sub>θ</sub>').replace('v_θ', 'v<sub>θ</sub>').replace('a_θ', 'a<sub>θ</sub>') for p in parts)
import re as _re


def _svgfix(m):
    g = m.group(0)
    sub = '<tspan baseline-shift="sub" font-size="75%">θ</tspan>'
    for v in ('e', 'v', 'a'):
        g = g.replace(v + '_θ', v + sub)
    g = g.replace('ṙθ̇', 'ṙω').replace('rθ̇²', 'rω²').replace('rθ̇', 'rω').replace('ṙ &gt; 0 and θ̇ &gt; 0', 'ṙ &gt; 0 and ω = dθ/dt &gt; 0').replace('nor θ̇ is', 'nor ω is').replace('>θ̇<', '>ω<')
    return g


html = _re.sub(r'<svg.*?</svg>', _svgfix, html, flags=_re.S)
open('dypolar.html', 'w', encoding='utf-8').write(html)
import re
print('dypolar.html', len(re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', html, flags=re.S).split()), 'words (rough)')
print(v1, a1m, r2, rd2, rdd2, v2, ar2, at2, a2, w3, ar3, at3, a3, vx4, vy4, vt5, v5)
