# builds work.html: the long chapter notes for Newton, work, the work-energy theorem and power. Run from this folder.
import math
from figsx import *

g = 9.8
D = math.radians

# ---------- numbers ----------
F1, th1, d1, m1, mu1 = 50.0, 30, 10.0, 10.0, 0.20
WF1 = F1 * d1 * math.cos(D(th1))
N1 = m1 * g - F1 * math.sin(D(th1)); f1 = mu1 * N1; Wf1 = -f1 * d1
Wn1 = WF1 + Wf1; v1 = math.sqrt(2 * Wn1 / m1)
m2, h2 = 15.0, 2.0
W2 = m2 * g * h2
k4, x4, m4 = 400.0, 0.15, 0.20
W4 = 0.5 * k4 * x4 ** 2; v4 = math.sqrt(2 * W4 / m4)
m5, v5, F5 = 1200.0, 25.0, 6000.0
K5 = 0.5 * m5 * v5 ** 2; d5 = K5 / F5
m6, v6 = 800.0, 2.0
P6 = m6 * g * v6
m7, th7, v7 = 1500.0, 5, 20.0
P7 = m7 * g * math.sin(D(th7)) * v7
m8, v8, t8 = 70.0, 10.0, 2.0
K8 = 0.5 * m8 * v8 ** 2; P8 = K8 / t8

# ---------- Figure 1: an angled pull, only the part along the motion does work ----------
b = t(20, 26, 'Only the component along the displacement does work', 'ti')
gy = 170
b += ground(40, 660, gy)
bx = 150
b += block(bx, gy - 50, 80, 50, 'm')
G = (bx + 80, gy - 25)
L = 130
Fx, Fy = L * math.cos(D(th1)), L * math.sin(D(th1))
b += carrow(G[0], G[1], G[0] + Fx, G[1] - Fy, PINK, 2.6) + ct(G[0] + Fx + 6, G[1] - Fy, 'F = 50 N', PINK, 'start', 13, True)
b += col(G[0], G[1], G[0] + Fx, G[1], PINK, 1.4, '5 4') + col(G[0] + Fx, G[1], G[0] + Fx, G[1] - Fy, PINK, 1.4, '5 4')
b += ct(G[0] + Fx / 2 + 50, G[1] + 18, 'F cos θ (does work)', TEAL, 'middle', 12, True)
b += ct(G[0] + Fx + 8, G[1] - Fy / 2 + 4, 'F sin θ (no work)', '#94a3b8', 'start', 12)
b += '<path class="ax" fill="none" d="M %.1f %.1f A 36 36 0 0 0 %.1f %.1f"/>' % (G[0] + 36, G[1], G[0] + 36 * math.cos(D(th1)), G[1] - 36 * math.sin(D(th1))) + t(G[0] + 42, G[1] - 9, 'θ = 30°', 'sm')
b += carrow(bx, gy + 26, bx + 300, gy + 26, AMB, 2) + ct(bx + 150, gy + 44, 'displacement d = 10 m', AMB, 'middle', 12, True)
b += t(470, 70, 'W = F d cos θ', 'ti') + t(470, 92, '= 50 × 10 × cos 30°', 'sm') + t(470, 110, '= 433 J', 'sm')
fig1 = fig(1, svg(700, 230, 'A block pulled by a 50 newton force at 30 degrees above the horizontal while it moves 10 metres to the right; the force is split into a horizontal part that does work and a vertical part that does none', b),
           'Work counts force only in the direction of motion. The horizontal part F cos θ moves with the block and does work; the vertical part F sin θ is at right angles to the motion and does none (though it does lighten the load on the floor, which matters for friction).')

# ---------- Figure 2: the sign of work ----------
b = t(20, 26, 'The sign of work depends on the angle between F and d', 'ti')
cases = [(40, 'positive', 'θ < 90°: speeds it up', TEAL), (90, 'zero', 'θ = 90°: no effect on speed', '#94a3b8'), (150, 'negative', 'θ > 90°: slows it down', PINK)]
for i, (ang, nm, lab, colr) in enumerate(cases):
    cx = 120 + i * 230; cy = 130
    b += carrow(cx - 60, cy, cx + 70, cy, AMB, 2) + ct(cx + 74, cy + 4, 'd', AMB, 'start', 12, True)
    ex, ey = cx + 70 * math.cos(D(ang)), cy - 70 * math.sin(D(ang))
    b += carrow(cx, cy, ex, ey, colr, 2.6) + ct(ex + (6 if ang < 90 else -6 if ang > 90 else 8), ey - 4, 'F', colr, 'start' if ang <= 90 else 'end', 13, True)
    b += arcp(cx, cy, 22, 0, ang, 'ax')
    b += circle(cx, cy, 4, 'dt2')
    b += ct(cx, cy + 46, 'W ' + nm, colr, 'middle', 13, True) + t(cx, cy + 66, lab, 'sm', 'middle')
fig2 = fig(2, svg(700, 216, 'Three cases of a force at an angle to a displacement: acute angle gives positive work, right angle gives zero work, obtuse angle gives negative work', b),
           'cos θ carries the sign. A push with the motion adds energy (positive work), a force across the motion (a normal force on a level floor, the string on a whirled ball) adds none, and a force against the motion (kinetic friction, brakes, air drag) takes energy away.')

# ---------- Figure 3: work as an area ----------
b = t(20, 26, 'For a changing force, work is the area under F(x)', 'ti')
ox, oy, w, h = 60, 214, 260, 150
b += axes(ox, oy - h, w, h, 'x (m)', 'F (N)')
# F = 3x^2 from 0 to 2
sx, sy = w / 2.4, h / 13.0
pts = [(ox + x * sx, oy - 3 * x * x * sy) for x in [i * 0.05 for i in range(41)]]
b += polygon([(ox, oy)] + pts + [(ox + 2 * sx, oy)], 'fr').replace('class="fr"', 'style="fill:rgba(45,212,191,.22);stroke:none"')
b += poly([(ox + x * sx, oy - 3 * x * x * sy) for x in [i * 0.05 for i in range(43)]], 'c1')
b += t(ox + 2 * sx, oy + 16, '2', 'sm', 'middle') + t(ox - 6, oy - 12 * sy + 4, '12', 'sm', 'end')
b += line(ox + 2 * sx, oy, ox + 2 * sx, oy - 12 * sy, 'gr') + line(ox, oy - 12 * sy, ox + 2 * sx, oy - 12 * sy, 'gr')
b += t(ox + 1.45 * sx, oy - 20, 'W = 8 J', 'ti', 'middle') + t(ox + 70, oy - 132, 'F = 3x²', 'sm')
# spring triangle
ox2 = 400
b += axes(ox2, oy - 150, 260, 150, 'x (m)', 'F = kx (N)')
sx2, sy2 = 240 / 0.2, 140 / 80.0
b += polygon([(ox2, oy), (ox2 + 0.15 * sx2, oy - 60 * sy2), (ox2 + 0.15 * sx2, oy)], 'fr').replace('class="fr"', 'style="fill:rgba(45,212,191,.22);stroke:none"')
b += poly([(ox2, oy), (ox2 + 0.19 * sx2, oy - 76 * sy2)], 'c1')
b += line(ox2 + 0.15 * sx2, oy, ox2 + 0.15 * sx2, oy - 60 * sy2, 'gr')
b += t(ox2 + 0.15 * sx2, oy + 16, '0.15', 'sm', 'middle') + t(ox2 + 0.15 * sx2 + 8, oy - 60 * sy2 + 16, 'kx = 60 N', 'sm')
b += t(ox2 + 112, oy - 22, '½kx² = 4.5 J', 'ti', 'middle')
fig3 = fig(3, svg(700, 240, 'Left, the curve F equals 3 x squared from 0 to 2 metres with the shaded area of 8 joules; right, a straight spring force line with the triangle under it from 0 to 0.15 metres shaded, area 4.5 joules', b),
           'When the force changes along the way, add up F dx for every small step: W = ∫F dx, the area under the F–x graph. For a spring F = kx the area is a triangle, ½·x·kx = ½kx², so the second 5 cm of stretch takes three times the work of the first.')

# ---------- Figure 4: work–energy bar chart for Example 1 ----------
b = t(20, 26, 'Work–energy bookkeeping for the pulled block (Example 1)', 'ti')
zero = 140; sc = 0.2
bars = [('W by F', WF1, TEAL), ('W by friction', Wf1, PINK), ('W by N', 0, '#94a3b8'), ('W by gravity', 0, '#94a3b8'), ('W net = ΔK', Wn1, AMB)]
b += line(50, zero, 650, zero, 'ax')
for i, (nm, val, colr) in enumerate(bars):
    x = 80 + i * 118
    hgt = val * sc
    if abs(hgt) > 0.5:
        y0 = zero - hgt if hgt > 0 else zero
        b += '<rect x="%d" y="%.1f" width="56" height="%.1f" rx="3" style="fill:%s;opacity:.85"/>' % (x, y0, abs(hgt), colr)
    lab_y = zero - hgt - 8 if hgt >= 0 else zero - hgt + 16
    b += ct(x + 28, lab_y, '%+.0f J' % val if val else '0', colr, 'middle', 12, True)
    b += t(x + 28, 218, nm, 'sm', 'middle')
fig4 = fig(4, svg(700, 232, 'Bar chart: work by the pull plus 433 joules, by friction minus 146 joules, by the normal force and gravity zero, net work plus 287 joules equal to the change in kinetic energy', b),
           'Each force does its own work. Add them (with signs) and the total is the change in kinetic energy. Forces at right angles to the motion contribute nothing, and friction always shows up as a negative bar.')

html = f'''<h4>What this chapter is for</h4>
<p>Newton’s laws tell you the acceleration at each instant. Often you do not care about the instant: you want the speed at the bottom of a ramp, the distance a car needs to stop, or how strong a motor must be. <b>Work</b> and <b>energy</b> answer those questions directly, without solving for the motion step by step. Work is how a force moves energy into or out of a body as the body moves; kinetic energy is the energy a body has because it is moving; and the <b>work–energy theorem</b> ties them together. <b>Power</b> is how fast the work is done. These ideas lead straight into potential energy and conservation of energy in the next chapter.</p>
<p>By the end you should be able to compute the work done by a constant force at any angle, by a varying force (as an area or an integral) and by a spring; apply W_net = ΔK to find speeds and distances; and compute average and instantaneous power.</p>

<h4>1. Work done by a constant force</h4>
<p>When a constant force F acts on a body that moves through a straight displacement d, the work done by that force is</p>
<div class="lb-eq">W = F d cos θ = F·d</div>
<p>where θ is the angle between the force and the displacement. Only the component of the force along the motion, F cos θ, counts (Figure 1). Work is a scalar, measured in <b>joules</b>: 1 J = 1 N·m, the work done by a 1 N force pushing along 1 m.</p>
''' + fig1 + f'''
<p>Three points are easy to get wrong. First, d is the displacement of the point where the force acts, not of something else. Second, a force can be large and still do no work if the body does not move (holding a heavy bag still) or if it is perpendicular to the motion. Third, the work belongs to a particular force: "the work done by friction" and "the work done by the rope" are separate numbers.</p>

<h4>2. Positive, negative and zero work</h4>
<p>Because of the cos θ, work has a sign (Figure 2). A force with a component along the motion does <b>positive</b> work and tends to speed the body up. A force with a component against the motion does <b>negative</b> work; kinetic friction on a sliding block and the brakes on a car always do negative work. A force perpendicular to the motion does <b>zero</b> work: the normal force on a block sliding across a level floor, gravity on a car driving on a flat road, and the string tension on a ball whirled in a circle.</p>
''' + fig2 + f'''
<p>In components, F·d = F_x Δx + F_y Δy. This form is often quicker: gravity, for example, has only a y-component −mg, so the work it does is −mg Δy no matter what path the body takes. Lift a 15 kg box 2.0 m and gravity does −{W2:.0f} J of work, whether you carry it straight up or up a ramp.</p>

<h4>3. Work done by a varying force</h4>
<p>If the force changes as the body moves, split the path into small steps dx, on each of which the force is nearly constant, and add F dx. In the limit the sum is an integral:</p>
<div class="lb-eq">W = ∫ F_x dx &nbsp;(from x₁ to x₂)</div>
<p>Geometrically this is the <b>area under the F–x graph</b> between the start and end positions (Figure 3). Area below the axis counts as negative work. For a graph made of straight pieces, add rectangles and triangles; for a formula, integrate.</p>
<p>The most important varying force is a spring’s. An ideal spring stretched or compressed by x from its rest length pulls back with F = kx (Hooke’s law, k in N/m). The work you must do to stretch it from rest length to x is the triangle under the line:</p>
<div class="lb-eq">W = ½ k x²</div>
<p>The work done <i>by the spring</i> on whatever stretches it is the negative of this. When a compressed spring pushes a block out to its rest length, the spring does +½kx² of work on the block.</p>
''' + fig3 + f'''

<h4>4. Kinetic energy and the work–energy theorem</h4>
<p>The kinetic energy of a body of mass m moving at speed v is</p>
<div class="lb-eq">K = ½ m v²</div>
<p>It is a scalar, never negative, also measured in joules. It does not depend on direction: a car at 20 m/s north has the same K as at 20 m/s south.</p>
<p>Take a constant net force F_net along the motion. From Chapter 1 kinematics, v² = v₀² + 2ad, and with a = F_net/m this rearranges to F_net d = ½mv² − ½mv₀². The left side is the net work. The result holds for any forces and any path, and it is the central statement of this chapter:</p>
<div class="lb-eq">W_net = ΔK = ½ m v² − ½ m v₀²</div>
<p>The <b>net work</b> is the sum of the work done by every force on the body (equivalently, the work done by the net force). If it is positive the body speeds up; if negative it slows down; if zero its speed is unchanged, even though individual forces may do work. Figure 4 shows the bookkeeping for a block pulled across a rough floor.</p>
''' + fig4 + f'''
<p>A recipe that works every time: (1) draw a free-body diagram; (2) find the work done by each force, with its sign; (3) add them to get W_net; (4) set W_net equal to ½mv² − ½mv₀² and solve for the unknown (a speed, a distance or a force).</p>
<p>The theorem shines when the force depends on position, as with a spring, because you never need the acceleration as a function of time. It also explains why stopping distance grows with the <b>square</b> of speed: a braking force F takes away F·d of kinetic energy, so d = ½mv²/F. Double the speed and the car needs four times the distance.</p>

<h4>5. Power</h4>
<p>Power is the rate at which work is done. The same work done faster needs more power. Average power over a time Δt and instantaneous power are</p>
<div class="lb-eq">P_avg = W / Δt &nbsp;&nbsp;&nbsp; P = dW/dt = F·v = F v cos θ</div>
<p>The unit is the <b>watt</b>, 1 W = 1 J/s. One horsepower is about 746 W. The form P = Fv is the useful one for machines moving at steady speed: a motor lifting a load at constant speed must supply P = mgv, and a car climbing a hill at constant speed must supply at least mg sin θ · v (plus whatever is lost to drag and rolling friction).</p>
<p>The kilowatt-hour on an electricity bill is a unit of <b>energy</b>, not power: 1 kWh = 1000 W × 3600 s = 3.6 × 10⁶ J.</p>

<h4>6. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · Pulling a crate across a rough floor</b>A {m1:.0f} kg crate starts from rest and is pulled {d1:.0f} m by a {F1:.0f} N force at {th1}° above the horizontal. The coefficient of kinetic friction is {mu1}. Find the work done by each force and the final speed (Figure 4).
<p>Pull: W_F = {F1:.0f} × {d1:.0f} × cos {th1}° = <b>{WF1:.0f} J</b>. Normal force: vertically, N + F sin {th1}° = mg, so N = {m1 * g:.0f} − {F1 * math.sin(D(th1)):.0f} = {N1:.0f} N, and f_k = {mu1} × {N1:.0f} = {f1:.1f} N. Friction: W_f = −{f1:.1f} × {d1:.0f} = <b>{Wf1:.0f} J</b>. N and gravity are perpendicular to the motion: 0 J each. W_net = {WF1:.0f} − {-Wf1:.0f} = {Wn1:.0f} J = ½({m1:.0f})v², so v = √(2 × {Wn1:.0f}/{m1:.0f}) = <b>{v1:.2f} m/s</b>.</p></div>
<div class="lb-ex"><b>Example 2 · Lifting slowly</b>You lift a {m2:.0f} kg box {h2:.1f} m straight up at constant speed. Find the work done by you, by gravity, and the net work.
<p>Constant speed means your force equals mg = {m2 * g:.0f} N. W_you = {m2 * g:.0f} × {h2:.1f} = <b>+{W2:.0f} J</b>; W_gravity = −{W2:.0f} J; W_net = <b>0</b>, which agrees with ΔK = 0. Your work has not vanished: it is stored as gravitational potential energy (next chapter).</p></div>
<div class="lb-ex"><b>Example 3 · A force that grows with distance</b>A force F = 3x² N (x in metres) pushes a body along the x-axis from x = 0 to x = 2.0 m. Find the work (Figure 3, left).
<p>W = ∫₀² 3x² dx = [x³]₀² = <b>8.0 J</b>. A constant-force formula would fail here: there is no single F to multiply by d.</p></div>
<div class="lb-ex"><b>Example 4 · Spring launcher</b>A spring with k = {k4:.0f} N/m is compressed {x4} m and then released, pushing a {m4} kg ball along a smooth track. Find the ball’s speed when it leaves the spring.
<p>Work done by the spring on the ball = ½kx² = ½({k4:.0f})({x4})² = <b>{W4:.1f} J</b>. W_net = ΔK: {W4:.1f} = ½({m4})v², so v = √(2 × {W4:.1f}/{m4}) = <b>{v4:.2f} m/s</b>.</p></div>
<div class="lb-ex"><b>Example 5 · Stopping distance</b>A {m5:.0f} kg car moving at {v5:.0f} m/s brakes with a steady {F5:.0f} N net braking force. How far does it travel before stopping? What if it were going twice as fast?
<p>K₀ = ½({m5:.0f})({v5:.0f})² = {K5:,.0f} J. The brakes do −F d, so F d = K₀ and d = {K5:,.0f}/{F5:.0f} = <b>{d5:.1f} m</b>. At {2 * v5:.0f} m/s, K₀ is four times larger, so d = <b>{4 * d5:.0f} m</b>.</p></div>
<div class="lb-ex"><b>Example 6 · Power of an elevator motor</b>An {m6:.0f} kg elevator rises at a steady {v6} m/s. What power must the motor deliver (ignoring friction)?
<p>Steady speed: cable tension = mg = {m6 * g:.0f} N. P = F v = {m6 * g:.0f} × {v6} = <b>{P6 / 1000:.1f} kW</b> (about {P6 / 746:.0f} hp).</p></div>
<div class="lb-ex"><b>Example 7 · A car on a hill</b>A {m7:.0f} kg car climbs a {th7}° slope at a steady {v7:.0f} m/s. Ignoring drag, what power does climbing take?
<p>Along the slope the engine must balance mg sin {th7}° = {m7 * g * math.sin(D(th7)):.0f} N. P = F v = {m7 * g * math.sin(D(th7)):.0f} × {v7:.0f} = <b>{P7 / 1000:.1f} kW</b>.</p></div>
<div class="lb-ex"><b>Example 8 · Average power of a sprinter</b>A {m8:.0f} kg sprinter goes from rest to {v8:.0f} m/s in {t8} s. Find the average power that goes into kinetic energy.
<p>ΔK = ½({m8:.0f})({v8:.0f})² = {K8:,.0f} J. P_avg = {K8:,.0f}/{t8} = <b>{P8:,.0f} W</b>, more than two horsepower, which is why nobody can keep accelerating like that for long.</p></div>

<h4>7. Common mistakes</h4>
<ul>
<li>Using the whole force F instead of F cos θ, the part along the displacement.</li>
<li>Forgetting that an angled pull changes the normal force, and therefore the friction (Example 1).</li>
<li>Giving the normal force or gravity work when they are perpendicular to the motion.</li>
<li>Dropping the sign: friction always does negative work on a sliding body.</li>
<li>Writing W_net = ½mv² when the body did not start from rest. It is the <b>change</b>, ½mv² − ½mv₀².</li>
<li>Using W = Fd for a spring. The force changes, so use ½kx² (or the area under F–x).</li>
<li>Confusing power (W, J/s) with energy (J, kWh).</li>
</ul>

<h4>8. Check yourself</h4>
<ul>
<li>A waiter carries a tray at constant height across a room. How much work does the waiter’s upward force do on the tray? (Zero: it is perpendicular to the motion.)</li>
<li>Which takes more work: stretching a spring from 0 to 5 cm, or from 5 cm to 10 cm? (The second, three times as much.)</li>
<li>A ball is thrown straight up. Is the work done by gravity positive or negative on the way up? On the way down? (Negative, then positive.)</li>
<li>Two cars have the same mass; one moves at twice the speed of the other. Compare their kinetic energies. (Four times.)</li>
<li>Motor A lifts a load in 4 s, motor B lifts the same load the same height in 8 s. Compare the work and the power. (Same work; A has twice the power.)</li>
</ul>

<h4>Summary</h4>
<p>Work done by a constant force: W = Fd cos θ; only the component along the motion counts, and the sign tells whether the force adds or removes energy. Varying force: W = ∫F dx, the area under F–x; for a spring, W = ½kx². Kinetic energy K = ½mv². Work–energy theorem: the net work on a body equals its change in kinetic energy, W_net = ½mv² − ½mv₀², which finds speeds and distances without tracking the motion in time. Power is the rate of doing work: P = W/Δt on average and P = Fv cos θ at an instant, in watts.</p>
'''

finish('work', html)
