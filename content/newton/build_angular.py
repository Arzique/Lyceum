# builds angular.html: the long chapter notes for Newton, rotational kinematics and angular momentum. Run from this folder.
import math
from figsx import *

D = math.radians
w1 = 1200 * 2 * math.pi / 60; al1 = w1 / 8; th1 = w1 * 8 / 2
th2 = 20 * math.pi; al2 = 25 ** 2 / (2 * th2); t2 = 25 / al2
a3 = math.hypot(0.48, 4.32)
Ka, Kb = 0.5 * 4.0 * (4 * math.pi) ** 2, 0.5 * 1.6 * (10 * math.pi) ** 2

# ---------- Figure 1: point on a rotating disk ----------
b = t(20, 26, 'Every point shares θ, ω and α; v and a grow with r', 'ti')
cx, cy, R = 180, 170, 112
b += circle(cx, cy, R, 'body') + circle(cx, cy, 4, 'dt')
a = 35
P = (cx + R * math.cos(D(a)), cy - R * math.sin(D(a)))
b += line(cx, cy, cx + R, cy, 'ax') + line(cx, cy, P[0], P[1], 'ax') + arcp(cx, cy, 34, 0, a) + t(cx + 40, cy - 9, 'θ', 'ti')
b += '<path d="M%.1f,%.1f A%d,%d 0 0 0 %.1f,%.1f" style="fill:none;stroke:%s;stroke-width:4"/>' % (cx + R, cy, R, R, P[0], P[1], TEAL)
b += ct(cx + R + 10, cy - 26, 's = rθ', TEAL, 'start', 12, True) + t(cx + 48, cy - 48, 'r', 'ti')
tx_, ty_ = -math.sin(D(a)), -math.cos(D(a))
b += carrow(P[0], P[1], P[0] + 74 * tx_, P[1] + 74 * ty_, SKY, 2.6) + ct(P[0] + 74 * tx_ + 8, P[1] + 74 * ty_ + 2, 'v = ωr (and a_t = αr)', SKY)
b += carrow(P[0], P[1], P[0] - 52 * math.cos(D(a)), P[1] + 52 * math.sin(D(a)), PINK, 2.6) + ct(P[0] - 58, P[1] + 8, 'a_c', PINK, 'end', 12, True)
b += '<path d="M%.1f,%.1f A%d,%d 0 0 0 %.1f,%.1f" style="fill:none;stroke:%s;stroke-width:2"/>' % (cx - 60, cy + 40, 72, 72, cx + 10, cy + 71, AMB)
b += carrow(cx + 6, cy + 71.5, cx + 16, cy + 70, AMB, 2) + ct(cx - 30, cy + 90, 'ω', AMB, 'middle', 13, True)
b += t(430, 110, 's = rθ', 'ti') + t(430, 134, 'v = ωr', 'ti') + t(430, 158, 'a_t = αr', 'ti') + t(500, 158, 'changes the speed', 'sm') + t(430, 182, 'a_c = v²/r = ω²r', 'ti') + t(552, 182, 'turns the velocity', 'sm') + t(430, 210, 'θ must be in radians', 'sm')
fig1 = fig(1, svg(700, 296, 'A disk turned through an angle theta; a point on the rim has moved an arc length r theta, has a tangential velocity omega r and a centripetal acceleration toward the center', b),
           'When the disk turns through θ, a point at radius r moves along an arc s = rθ. Its velocity is tangent to the circle. Its acceleration has a tangential part, αr, and a part toward the center, ω²r.')

# ---------- Figure 2: omega-t graph ----------
b = t(20, 26, 'Speeding up steadily: slope is α, area is θ', 'ti')
ox, oy, w, h = 70, 56, 300, 150
b += axes(ox, oy, w, h, 't', 'ω')
X = lambda s: ox + 230 * s
Y = lambda v: oy + h - v
b += polygon([(X(0), Y(0)), (X(0), Y(36)), (X(1), Y(126)), (X(1), Y(0))], 'fl') + col(X(0), Y(36), X(1), Y(126), TEAL, 2.6)
b += col(X(0), Y(36), X(1), Y(36), '#94a3b8', 1.4, '5 4')
b += t(ox - 8, Y(36) + 4, 'ω₀', 'sm', 'end') + t(X(1) + 8, Y(126) + 4, 'ω = ω₀ + αt', 'ti') + t(X(.5), Y(14), 'ω₀t', 'sm', 'middle') + t(X(.72), Y(58), '½αt²', 'sm', 'middle')
b += t(500, 112, 'rectangle + triangle:', 'sm') + t(500, 134, 'θ = ω₀t + ½αt²', 'ti') + t(500, 162, 'exactly as x = v₀t + ½at²', 'sm')
fig2 = fig(2, svg(700, 236, 'A straight line of angular velocity against time starting at omega zero, with the area beneath it split into a rectangle and a triangle', b),
           'The graph of ω against t for constant α. This is the velocity–time graph of straight-line motion with the letters changed, so every result from Chapter 1 carries over.')

# ---------- Figure 3: skater ----------
b = t(20, 26, 'Pulling the arms in: I falls, ω rises, L stays the same', 'ti')


def skater(cx, arm, lab1, lab2, rr):
    s = circle(cx, 76, 11, 'body') + rect(cx - 12, 88, 24, 58, 'body', 8) + line(cx - 5, 146, cx - 6, 200, 'ax') + line(cx + 5, 146, cx + 6, 200, 'ax')
    s += col(cx - 12, 100, cx - arm, 100, '#cbd5e1', 4) + col(cx + 12, 100, cx + arm, 100, '#cbd5e1', 4)
    s += circle(cx - arm, 100, 6, 'dt2') + circle(cx + arm, 100, 6, 'dt2')
    s += col(cx, 48, cx, 220, '#64748b', 1.2, '4 4')
    s += '<path d="M%.1f,%.1f A%d,%d 0 0 0 %.1f,%.1f" style="fill:none;stroke:%s;stroke-width:2.2"/>' % (cx - rr, 212, rr, 12, cx + rr, 212, AMB)
    s += carrow(cx + rr - 1.5, 214, cx + rr, 207, AMB, 2.2)
    return s + t(cx, 250, lab1, 'ti', 'middle') + t(cx, 268, lab2, 'sm', 'middle')


b += skater(150, 78, 'I = 4.0 kg·m², 2.0 rev/s', 'K = %.0f J' % Ka, 34) + skater(400, 24, 'I = 1.6 kg·m², 5.0 rev/s', 'K = %.0f J' % Kb, 34)
b += carrow(248, 120, 312, 120, '#94a3b8', 2) + t(280, 108, 'pull in', 'sm', 'middle')
b += t(520, 96, 'I₁ω₁ = I₂ω₂', 'ti') + t(520, 122, 'K = L²/2I grows', 'sm') + t(520, 139, 'because the arms do', 'sm') + t(520, 156, 'work pulling the', 'sm') + t(520, 173, 'weights inward.', 'sm')
fig3 = fig(3, svg(700, 282, 'A skater with arms stretched out spins slowly; with arms pulled in the same skater spins two and a half times faster', b),
           'The ice exerts almost no torque about the vertical axis, so L = Iω is constant. Cutting I by a factor of 2.5 multiplies ω by 2.5.')

# ---------- Figure 4: L of a particle ----------
b = t(20, 26, 'A particle moving in a straight line has angular momentum about O', 'ti')
ox, oy, dd = 130, 210, 110
y = oy - dd
b += col(60, y, 440, y, '#64748b', 1.4, '6 4') + circle(ox, oy, 4, 'dt') + t(ox - 12, oy + 5, 'O', 'ti', 'end')
px = 310
b += carrow(ox, oy, px, y, TEAL, 2.2) + ct((ox + px) / 2 + 8, (oy + y) / 2 + 18, 'r', TEAL, 'start', 13, True)
b += circle(px, y, 7, 'dt2') + carrow(px + 8, y, px + 78, y, SKY, 2.6) + ct(px + 30, y - 12, 'p = mv', SKY)
b += col(ox, oy, ox, y, AMB, 2, '5 4') + ct(ox - 8, (oy + y) / 2, 'd', AMB, 'end', 13, True)
ph = math.degrees(math.atan2(dd, px - ox))
b += t(px - 6, y - 14, 'm', 'ti', 'middle')
b += t(500, 110, 'L = r p sin φ = m v d', 'ti') + t(500, 134, 'd: distance from O to', 'sm') + t(500, 151, 'the line of motion', 'sm') + t(500, 178, 'constant along the line,', 'sm') + t(500, 195, 'as it must be with no force', 'sm')
fig4 = fig(4, svg(700, 240, 'A particle moves right along a horizontal line that passes a distance d from the point O; the position vector r and the momentum are shown', b),
           'Only the perpendicular distance d from O to the line of motion matters. As the particle moves, r grows and the angle changes, but r sin φ = d stays the same, so L = mvd is constant.')

html = f'''<h4>What this chapter is for</h4>
<p>Wheels, planets, turntables and skaters move by <b>turning</b>. A single angle describes the position of a whole rigid body that turns about a fixed axis, and nearly everything you know about motion in a line carries over with new letters. This chapter covers the description of rotation (angle, angular velocity, angular acceleration), links it to the motion of individual points, and introduces <b>angular momentum</b>, the third great conserved quantity after energy and momentum. The next chapters treat its cause, torque, and the moment of inertia.</p>
<p>By the end you should be able to use the constant-α equations, convert between angular and linear quantities, find the acceleration of a point on a wheel, compute L for a rigid body or a particle, and use conservation of L.</p>

<h4>1. Angle, angular velocity, angular acceleration</h4>
<p>Measure the angle θ in <b>radians</b>, defined by θ = s/r: arc length divided by radius. One revolution is 2π rad = 360°. Then</p>
<div class="lb-eq">ω = dθ/dt (rad/s) &nbsp;&nbsp;&nbsp;&nbsp; α = dω/dt (rad/s²)</div>
<p>Counterclockwise is usually positive. In a <b>rigid</b> body every point turns through the same angle in the same time, so ω and α belong to the whole body. Useful conversions: 1 rev/min = 2π/60 rad/s, and the period of steady rotation is T = 2π/ω.</p>

<h4>2. Constant angular acceleration</h4>
<p>θ, ω, α are related exactly as x, v, a are, so the constant-acceleration equations are the same (Figure 2):</p>
<table><tr><th>Straight line</th><th>Rotation</th><th>Missing quantity</th></tr>
<tr><td>v = v₀ + at</td><td>ω = ω₀ + αt</td><td>θ</td></tr>
<tr><td>x = v₀t + ½at²</td><td>θ = ω₀t + ½αt²</td><td>final ω</td></tr>
<tr><td>v² = v₀² + 2ax</td><td>ω² = ω₀² + 2αθ</td><td>t</td></tr>
<tr><td>x = ½(v₀ + v)t</td><td>θ = ½(ω₀ + ω)t</td><td>α</td></tr></table>
''' + fig2 + f'''
<p>If α is not constant, go back to the derivatives: differentiate θ(t) to get ω and α, or integrate α(t).</p>

<h4>3. Motion of a point on the body</h4>
<p>A point at distance r from the axis moves on a circle of radius r. Differentiating s = rθ gives its speed and tangential acceleration, and circular motion adds the centripetal part (Figure 1):</p>
<div class="lb-eq">v = ωr &nbsp;&nbsp;&nbsp; a_t = αr &nbsp;&nbsp;&nbsp; a_c = v²/r = ω²r &nbsp;&nbsp;&nbsp; a = √(a_t² + a_c²)</div>
''' + fig1 + f'''
<p>These formulas come from s = rθ, so they hold <b>only in radians</b>. Points farther out move faster and accelerate more, although ω is the same. Two wheels joined by a belt, or two meshed gears, share the same <b>rim speed</b>, not the same ω: ω₁r₁ = ω₂r₂.</p>

<h4>4. Angular momentum</h4>
<p>For a rigid body turning about a fixed symmetry axis,</p>
<div class="lb-eq">L = Iω</div>
<p>where I = Σmᵢrᵢ² is the <b>moment of inertia</b>, the rotational version of mass (it has its own chapter soon). For a single particle, about a chosen point O,</p>
<div class="lb-eq">L = r × p, &nbsp;&nbsp; |L| = r p sin φ = m v d</div>
<p>where φ is the angle between <b>r</b> and <b>p</b> and d is the distance from O to the line of motion (Figure 4). So even something moving in a straight line has angular momentum about a point off its path. The direction follows the right-hand rule: curl the fingers in the sense of rotation and the thumb gives <b>L</b>. The units are kg·m²/s.</p>
''' + fig4 + f'''

<h4>5. Conservation of angular momentum</h4>
<p>Newton’s second law for rotation is τ_net = dL/dt, where τ is torque. If the net external torque about an axis is zero, L about that axis is constant:</p>
<div class="lb-eq">I₁ω₁ = I₂ω₂</div>
<p>Unlike mass, I can be changed from the inside by moving parts closer to the axis. That is how skaters, divers and collapsing stars spin up (Figure 3).</p>
''' + fig3 + f'''
<p><b>Kinetic energy is another matter.</b> Rotational kinetic energy is K = ½Iω² = L²/(2I). With L fixed, pulling in (smaller I) <b>raises</b> K; the extra energy is work done by the muscles. When two spinning disks rub until they turn together, L is conserved but K <b>falls</b>: it is the rotational version of a perfectly inelastic collision.</p>
<p>The same law explains planets. The Sun’s pull points straight at the Sun, so it has no torque about it. A planet’s L is constant and it moves fastest when it is closest (Kepler’s second law).</p>

<h4>6. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · Spinning up a motor</b>A motor goes from rest to 1200 rev/min in 8.0 s at constant α. Find α and the number of turns.
<p>ω = 1200(2π/60) = {w1:.1f} rad/s. α = {w1:.1f}/8.0 = <b>{al1:.1f} rad/s²</b>. θ = ½(0 + {w1:.1f})(8.0) = {th1:.0f} rad = <b>80 rev</b>.</p></div>
<div class="lb-ex"><b>Example 2 · Braking</b>A wheel at 25 rad/s stops after 10 revolutions. Find α and the time.
<p>θ = 10(2π) = {th2:.1f} rad. No time is given, so use ω² = ω₀² + 2αθ: 0 = 625 + 2α({th2:.1f}), α = <b>−{al2:.2f} rad/s²</b>. t = (0 − 25)/(−{al2:.2f}) = <b>{t2:.2f} s</b>.</p></div>
<div class="lb-ex"><b>Example 3 · A point on a disk</b>A disk has ω = 6.0 rad/s and α = 4.0 rad/s² at some instant. Find v and a for a point 0.12 m from the axis.
<p>v = 6.0(0.12) = <b>0.72 m/s</b>. a_t = 4.0(0.12) = 0.48 m/s²; a_c = (6.0)²(0.12) = 4.32 m/s². a = √(0.48² + 4.32²) = <b>{a3:.2f} m/s²</b>, almost entirely toward the center.</p></div>
<div class="lb-ex"><b>Example 4 · Changing α</b>A shaft turns through θ = 2t³ − 3t (rad, s). Find ω and α at t = 2.0 s.
<p>ω = 6t² − 3 = <b>21 rad/s</b>; α = 12t = <b>24 rad/s²</b>. α depends on t, so the constant-α equations would be wrong here.</p></div>
<div class="lb-ex"><b>Example 5 · Belt drive</b>A 5.0 cm radius motor pulley at 30 rad/s drives a 15 cm radius wheel by a belt that does not slip. Find the wheel’s ω.
<p>Rim speeds match: 30(5.0) = ω₂(15), so ω₂ = <b>10 rad/s</b>. A larger wheel turns more slowly.</p></div>
<div class="lb-ex"><b>Example 6 · The skater</b>I drops from 4.0 to 1.6 kg·m² while spinning at 2.0 rev/s. Find the new rate and the work done.
<p>ω₂ = (4.0/1.6)(2.0) = <b>5.0 rev/s</b> (any unit of ω works in a ratio). For energy use rad/s: K₁ = ½(4.0)(4π)² = {Ka:.0f} J, K₂ = ½(1.6)(10π)² = {Kb:.0f} J. Work = <b>{Kb - Ka:.0f} J</b>.</p></div>
<div class="lb-ex"><b>Example 7 · A disk dropped on a disk</b>A disk with I = 0.050 kg·m² spins freely at 30 rad/s. A second disk (0.030 kg·m²), not turning, is dropped onto it and they end up turning together.
<p>0.050(30) = 0.080ω, so ω = <b>{1.5 / .08:.1f} rad/s</b>. K falls from ½(0.050)(30)² = 22.5 J to ½(0.080)(18.75)² = {0.5 * .08 * 18.75 ** 2:.1f} J; friction between the disks takes the rest.</p></div>
<div class="lb-ex"><b>Example 8 · Jumping on a merry-go-round</b>A 30 kg child runs at 3.0 m/s along a line tangent to the rim of a merry-go-round at rest (R = 2.0 m, I = 150 kg·m²) and jumps on at the edge. Find ω.
<p>Before: L = mvR = 30(3.0)(2.0) = 180 kg·m²/s. After: I_total = 150 + 30(2.0)² = 270 kg·m². ω = 180/270 = <b>{180 / 270:.2f} rad/s</b>. Linear momentum of the child is not conserved, because the axle pushes on the platform; but the axle force has no torque about the axle.</p></div>

<h4>7. Common mistakes</h4>
<ul>
<li>Leaving θ in degrees or revolutions in v = ωr, a_c = ω²r or K = ½Iω².</li>
<li>Mixing up a_t = αr (changes the speed) with a_c = ω²r (always there while turning, even if α = 0).</li>
<li>Expecting K to be conserved because L is.</li>
<li>Giving belt-connected wheels the same ω, or points on one wheel the same v.</li>
<li>Forgetting that a body that lands on a turntable adds mr² to I.</li>
</ul>

<h4>8. Check yourself</h4>
<ul>
<li>A turntable spins steadily. Does a bug riding on its rim have a tangential acceleration? A centripetal one? (No; yes.)</li>
<li>Which has the larger speed, a point halfway out or one on the rim? By what factor? (The rim, by 2.)</li>
<li>If α doubles, how does the angle turned from rest in a given time change? (It doubles.)</li>
<li>A particle moves straight toward O. What is its angular momentum about O? (Zero, since d = 0.)</li>
<li>If polar ice melts and spreads toward the equator, does the day get longer or shorter? (Longer: I increases, so ω decreases.)</li>
</ul>

<h4>Summary</h4>
<p>θ, ω and α obey the same equations as x, v and a. A point at radius r has v = ωr, a_t = αr and a_c = ω²r, all in radians. Angular momentum is L = Iω for a rigid body and mvd for a particle. With no net external torque L is constant, I₁ω₁ = I₂ω₂, while the kinetic energy L²/2I changes whenever I does.</p>
'''
# show Figure 1 before Figure 2 in reading order: swap numbers
html = html.replace('Figure 1', '§A').replace('Figure 2', 'Figure 1').replace('§A', 'Figure 2')
html = html.replace('Figure 4', '§B').replace('Figure 3', 'Figure 4').replace('§B', 'Figure 3')

finish('angular', html)
