# builds dywork.html: full chapter notes for Varignon Dynamics, Art. 3/6 (work and kinetic energy, power, efficiency). Run from this folder.
import math
from figs import *

g = 9.81
# ---------- Figure 1: work along a path ----------
b = t(20, 26, 'Only the component of F along the path does work', 'ti')
X = lambda u: 60 + u
Y = lambda u: 250 - 95 * math.sin(u / 160) - 0.0005 * u * u
pts = [(X(u), Y(u)) for u in range(0, 421, 5)]
b += poly(pts, 'c1') + t(X(0) - 4, Y(0) + 18, '1', 'ti') + t(X(420) + 6, Y(420) + 4, '2', 'ti')
b += circle(X(0), Y(0), 4, 'dt') + circle(X(420), Y(420), 4, 'dt')
u0 = 200; P = (X(u0), Y(u0)); dx = X(u0 + 1) - X(u0); dy = Y(u0 + 1) - Y(u0); n = math.hypot(dx, dy); tx, ty = dx / n, dy / n
b += carrow(P[0], P[1], P[0] + 60 * tx, P[1] + 60 * ty, '#94a3b8', 1.6) + ct(P[0] + 64 * tx + 2, P[1] + 64 * ty + 14, 'dr', '#94a3b8', 'start', 12, True)
Fv = (70, -100)
b += carrow(P[0], P[1], P[0] + Fv[0], P[1] + Fv[1], AMB) + ct(P[0] + Fv[0] + 4, P[1] + Fv[1] - 4, 'F', AMB, 'start', 13, True)
Ft = Fv[0] * tx + Fv[1] * ty
b += carrow(P[0], P[1], P[0] + Ft * tx, P[1] + Ft * ty, PINK) + ct(P[0] + Ft * tx + 9, P[1] + Ft * ty - 2, 'F_t', PINK, 'start', 12, True)
b += col(P[0] + Fv[0], P[1] + Fv[1], P[0] + Ft * tx, P[1] + Ft * ty, '#64748b', 1, '3 3')
a1 = math.degrees(math.atan2(-ty, tx)); a2 = math.degrees(math.atan2(-Fv[1], Fv[0]))
b += arcp(P[0], P[1], 26, a1, a2) + ct(P[0] + 30, P[1] - 30, 'α', '#94a3b8', 'start', 12)
b += circle(P[0], P[1], 5, 'dt2')
b += t(480, 160, 'dU = F·dr = F cos α ds', 'ti') + t(480, 184, 'U₁₋₂ = ∫ F_t ds', 'ti')
b += t(480, 210, 'α < 90°: positive work', 'sm') + t(480, 226, 'α = 90°: no work (e.g. normal', 'sm') + t(480, 241, 'force on a fixed surface)', 'sm') + t(480, 256, 'α > 90°: negative work', 'sm')
fig1 = fig(1, svg(680, 280, 'A curved path from point 1 to point 2 with a force F at an angle alpha to the displacement dr and its tangential component F_t', b),
           'Work is a scalar: the dot product of the force with the displacement of its point of application. A force perpendicular to the motion (a normal force on a fixed surface, the tension in a pendulum string) does no work, however large it is.')

# ---------- Figure 2: spring work as an area ----------
k = 800
b = t(20, 26, 'Spring work is the area under the force-deformation line', 'ti')
ox, oy, w, hh = 80, 50, 420, 190
b += axes(ox, oy, w, hh, 'deformation x (m)', 'spring force kx (N)')
Xs = lambda x: ox + x / 0.25 * w
Ys = lambda F: oy + hh - F / 200 * hh
x1, x2 = 0.08, 0.18
b += polygon([(Xs(x1), Ys(0)), (Xs(x1), Ys(k * x1)), (Xs(x2), Ys(k * x2)), (Xs(x2), Ys(0))], 'fl2')
b += line(Xs(0), Ys(0), Xs(0.25), Ys(k * 0.25), 'c1')
for x in (x1, x2):
    b += line(Xs(x), Ys(0), Xs(x), Ys(k * x), 'ax', '3 3') + t(Xs(x), oy + hh + 16, 'x₁' if x == x1 else 'x₂', 'sm', 'middle')
b += t(Xs(0.14), Ys(40), 'area = ½k(x₂² − x₁²)', 'sm', 'middle')
b += t(Xs(0.21) + 10, Ys(k * 0.21) + 4, 'slope k', 'sm')
b += t(540, 90, 'Work done ON the body', 'sm') + t(540, 106, 'by the spring as it is', 'sm') + t(540, 122, 'stretched from x₁ to x₂:', 'sm')
b += t(540, 148, 'U = −½k(x₂² − x₁²)', 'ti')
b += t(540, 176, 'Negative when the spring', 'sm') + t(540, 192, 'is being deformed further,', 'sm') + t(540, 208, 'positive as it relaxes.', 'sm')
fig2 = fig(2, svg(700, 262, 'A straight line of spring force against deformation, with the trapezoid between x1 and x2 shaded', b),
           'A linear spring pushes back with force kx, where x is measured from its unstretched length. The work it does on an attached body between two deformations is minus the shaded trapezoid. Note that it is not ½k(x₂ − x₁)²: both x values must be measured from the unstretched position.')

# ---------- Figure 3: block into a spring with friction ----------
b = t(20, 26, 'A block slides into a spring: two positions, one equation', 'ti')
b += ground(40, 640, 180)
# position 1
b += block(90, 140, 50, 40, '1') + carrow(146, 160, 196, 160, AMB) + ct(150, 152, 'v₁ = 3.0 m/s', AMB, 'start', 11)
# spring and wall
def spring(x1, x2, y, n=10, amp=10):
    pts = [(x1, y)]
    for i in range(1, 2 * n):
        pts.append((x1 + (x2 - x1) * i / (2 * n), y + (amp if i % 2 else -amp)))
    pts.append((x2, y))
    return rope(*pts, color=TEAL, w=1.8)
b += line(620, 110, 620, 180, 'ax') + polygon([(620, 110), (640, 110), (640, 180), (620, 180)], 'fl')
b += spring(402, 620, 160)
b += line(450, 120, 450, 180, 'ax', '3 3') + t(450, 114, 'unstretched end', 'sm', 'middle')
b += t(540, 136, 'k = 800 N/m', 'sm', 'middle')
# position 2
b += dim(140, 100, 450, 100, 'd = 0.50 m to the spring', '#94a3b8', ly=-6, anchor='middle') + line(140, 96, 140, 140, 'ax', '3 3')
b += '<rect x="352" y="140" width="50" height="40" rx="3" fill="none" stroke="#94a3b8" stroke-dasharray="4 3"/>'
b += t(377, 165, '2', 'ti', 'middle') + t(352, 132, 'v₂ = 0', 'sm', 'end')
b += dim(402, 200, 450, 200, 'x', '#94a3b8', ly=16, anchor='middle')
b += line(402, 180, 402, 206, 'ax', '3 3') + line(450, 175, 450, 206, 'ax', '3 3')
b += t(60, 236, 'T₁ + U₁₋₂ = T₂:   ½mv₁²  − μₖmg (d + x)  − ½kx²  = 0', 'ti')
b += t(60, 256, 'friction acts over the whole slide; the spring only over the compression x', 'sm')
fig3 = fig(3, svg(680, 270, 'A block slides toward a spring fixed to a wall, compresses it by x and stops', b),
           'Work-energy compares two positions without looking at what happens in between. The kinetic energy at 1 is used up by friction over the whole distance and by the spring over the compression. No time and no acceleration appear.')

# ---------- Figure 4: power flow ----------
b = t(20, 26, 'Power flow through a hoist: efficiency multiplies', 'ti')
boxes = [(40, 'electric supply', '%.1f kW'), (220, 'motor (e = 0.90)', '%.1f kW'), (400, 'gearbox (e = 0.92)', '%.1f kW'), (580, 'lifted load', '%.1f kW')]
Pout = 500 * g * 1.5 / 1000; Pg = Pout; Pm = Pg / 0.92; Pin = Pm / 0.90
vals = [Pin, Pm, Pg, Pout]
for (x, lab, f), v in zip(boxes, vals):
    b += rect(x, 90, 110, 56, 'body', 6) + t(x + 55, 112, lab, 'sm', 'middle') + t(x + 55, 134, f % v, 'ti', 'middle')
for i in range(3):
    x = boxes[i][0] + 110; wdt = 6 + vals[i + 1] * 1.2
    b += carrow(x + 4, 118, boxes[i + 1][0] - 4, 118, AMB, 3)
for i, loss in enumerate([Pin - Pm, Pm - Pg]):
    x = boxes[i + 1][0] + 55
    b += carrow(x, 146, x, 196, PINK, 2) + ct(x + 6, 192, '%.2f kW heat' % loss, PINK, 'start', 11)
b += t(40, 236, 'Overall e = 0.90 × 0.92 = %.3f:  P_in = P_out/e = %.2f kW / %.3f = %.1f kW' % (0.9 * 0.92, Pout, 0.9 * 0.92, Pin), 'ti')
fig4 = fig(4, svg(700, 256, 'Power flowing from the electric supply through a motor and a gearbox to a lifted load, with heat losses at each stage', b),
           'A 500 kg load raised at 1.5 m/s needs P = Fv = (500)(9.81)(1.5) W at the hook. Each machine in the chain passes on only a fraction e of the power it receives; the rest becomes heat. Overall efficiency is the product of the stage efficiencies.')

# ---------- numbers ----------
th = math.radians(30); U1 = 2 * g * math.sin(th) * 3 - 0.25 * 2 * g * math.cos(th) * 3; v1 = math.sqrt(2 * U1 / 2)
xs = 3 * math.sqrt(2 / 800)
d3 = 0.5; m3 = 2; mu3 = 0.20; T1 = 0.5 * m3 * 9
# 400x^2 + mu m g x + mu m g d - T1 = 0
aq, bq, cq = 400, mu3 * m3 * g, mu3 * m3 * g * d3 - T1
x3 = (-bq + math.sqrt(bq * bq - 4 * aq * cq)) / (2 * aq)
l1 = math.hypot(0.4, 0.3); l2 = 0.4; UT = 60 * (l1 - l2); UW = -2 * g * 0.3; v4 = math.sqrt(2 * (UT + UW) / 2)
s5 = 0.06 / math.sqrt(1 + 0.06 ** 2); F5 = 1200 * g * s5 + 300; P5 = F5 * 25; Pe5 = P5 / 0.85

html = f'''<h4>What this module is for</h4>
<p>Newton’s second law gives acceleration, and getting from acceleration to speed takes an integration. When a problem asks how fast something is going after it has moved a certain distance, that integration can be done once and for all. The result is the <b>work-energy principle</b>: the total work done on a particle equals its change in kinetic energy. It lets you jump straight from one position to another without finding the acceleration in between, and it handles forces that vary with position (springs, gravity far from Earth) with no extra effort. This module also introduces power, the rate of doing work, and efficiency, which decide the size of motors and engines.</p>
<p>By the end you should be able to compute the work of constant forces, weights, springs and friction; apply T₁ + U₁₋₂ = T₂ to single particles and connected bodies; and calculate power and efficiency.</p>

<h4>1. Work</h4>
<p>When a force F acts on a particle that moves through a displacement dr, the force does <b>work</b></p>
<div class="lb-eq">dU = F·dr = F cos α ds &nbsp;&nbsp;&nbsp;&nbsp; U₁₋₂ = ∫ F·dr = ∫ F_t ds</div>
<p>where α is the angle between the force and the displacement and F_t is the component of the force along the path. Work is a scalar, measured in joules (1 J = 1 N·m) or ft·lb. It is positive when the force has a component in the direction of motion, negative when it opposes the motion, and zero when the force is perpendicular to the motion or its point of application does not move.</p>
''' + fig1 + f'''
<p>Several cases come up constantly:</p>
<ul>
<li><b>Constant force</b> in a fixed direction: U = F d cos α, where d is the straight-line displacement. The path does not matter.</li>
<li><b>Weight</b> near Earth: U = −mg(h₂ − h₁) = −mgΔh. Only the change in height counts; a block lifted by any route has the same work done on it by gravity.</li>
<li><b>Linear spring</b> (Figure 2): U = −½k(x₂² − x₁²), with x measured from the unstretched length.</li>
<li><b>Kinetic friction</b>: U = −μ_k N × (distance slid), always negative, and it does depend on the path length.</li>
<li><b>Forces that do no work</b>: the normal force from a fixed surface, the force of a fixed pin, the tension in a pendulum string, and the friction at the contact of a wheel that rolls without slipping (the contact point is momentarily at rest).</li>
</ul>
''' + fig2 + f'''

<h4>2. Kinetic energy and the work-energy principle</h4>
<p>Start from ΣF_t = m dv/dt along the path and use dv/dt = v dv/ds. Multiplying by ds and integrating from position 1 to position 2:</p>
<div class="lb-eq">U₁₋₂ = ∫ ΣF_t ds = ∫ mv dv = ½mv₂² − ½mv₁²</div>
<p>The quantity T = ½mv² is the <b>kinetic energy</b>, and the result is the work-energy principle:</p>
<div class="lb-eq">T₁ + U₁₋₂ = T₂ &nbsp;&nbsp;&nbsp;&nbsp; T = ½mv²</div>
<p>U₁₋₂ is the work of <b>all</b> forces acting on the particle. Kinetic energy is always positive and depends only on the speed, not the direction of motion. In SI units it is in joules, the same as work.</p>
<p>The principle is most useful when the question links speed and position. It does not give time (use impulse-momentum, Art. 3/9, or kinematics), and it gives only one scalar equation, so it cannot find more than one unknown on its own. Forces that do no work drop out entirely, which is often its biggest advantage: you never need the normal force on a smooth curved track to find the speed at the bottom.</p>
<p>For a system of connected particles, write T₁ + U₁₋₂ = T₂ for the whole system: T is the sum of the kinetic energies, and U includes the work of all external forces. For ideal connections (inextensible cables, smooth pins) the internal forces do equal and opposite work and cancel.</p>
''' + fig3 + f'''

<h4>3. Power</h4>
<p>Two machines may do the same work, but the one that does it faster is more powerful. <b>Power</b> is the time rate of doing work:</p>
<div class="lb-eq">P = dU/dt = F·v</div>
<p>In SI units power is in watts (1 W = 1 J/s); in U.S. units it is often given in horsepower (1 hp = 550 ft·lb/sec = 746 W). For a vehicle, P = Fv says that at a given power output the driving force falls as speed rises: an engine that can push hard at low speed cannot push as hard on the highway, which is why vehicles have gears.</p>

<h4>4. Efficiency</h4>
<p>No real machine delivers all the power it receives; friction and electrical losses turn some into heat. The <b>mechanical efficiency</b> is</p>
<div class="lb-eq">e = P_out / P_in &nbsp;&nbsp; (always &lt; 1)</div>
<p>When power passes through several machines in series, such as a motor driving a gearbox driving a winch, the overall efficiency is the product of the separate efficiencies (Figure 4).</p>
''' + fig4 + f'''

<h4>5. A method for work-energy problems</h4>
<ol>
<li>Choose the system and the two positions, 1 and 2. Write down v₁ and v₂ (one may be the unknown).</li>
<li>Draw an active-force diagram: show only the forces that do work. Normal forces on fixed surfaces and smooth pins can be left off.</li>
<li>Compute the work of each force between 1 and 2, with its sign. For springs use x from the unstretched length; for weights use the change of height.</li>
<li>Write T₁ + U₁₋₂ = T₂ and solve. If you need a force or a time, combine with ΣF = ma or impulse-momentum.</li>
</ol>

<h4>6. Common mistakes</h4>
<ul>
<li>Writing the spring work as ½k(x₂ − x₁)². It is ½k(x₂² − x₁²), and x is the deformation from the unstretched length.</li>
<li>Counting the normal force as doing work when the surface is fixed.</li>
<li>Using the straight-line distance for friction when the body slides along a longer path. Friction work depends on the path.</li>
<li>Forgetting the friction in the part of the motion where the block also compresses the spring.</li>
<li>Trying to find time from work-energy. It relates speed and position only.</li>
<li>Squaring velocity components separately and adding only one: T uses the full speed, v² = v_x² + v_y².</li>
<li>Dividing by efficiency in the wrong direction. P_in is always larger than P_out.</li>
</ul>

<h4>7. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · Down an incline</b>A 2.0 kg block slides 3.0 m down a 30° incline from rest, with μ_k = 0.25. Find its speed.
<p>Working forces: weight and friction (N does no work). U = mg sin 30°(3.0) − 0.25(mg cos 30°)(3.0) = 29.43 − 12.74 = <b>{U1:.2f} J</b>. T₁ + U = T₂: 0 + {U1:.2f} = ½(2.0)v², so v = <b>{v1:.2f} m/s</b>, the same as Example 2 of Art. 3/2–3/4 but in one line.</p></div>
<div class="lb-ex"><b>Example 2 · Stopped by a spring</b>A 2.0 kg block moving at 3.0 m/s on a smooth floor hits a spring with k = 800 N/m. Find the maximum compression. Then repeat with μ_k = 0.20 if the block slides 0.50 m before reaching the spring (Figure 3).
<p>Smooth: ½mv₁² − ½kx² = 0, so x = v₁√(m/k) = 3.0√(2.0/800) = <b>{xs:.3f} m</b>. With friction: {T1:.1f} − 0.20(2.0)(9.81)(0.50 + x) − 400x² = 0, i.e. 400x² + {bq:.3f}x − {-cq:.3f} = 0, so x = <b>{x3:.3f} m</b>.</p></div>
<div class="lb-ex"><b>Example 3 · Constant-tension cable over a pulley</b>A 2.0 kg collar slides on a smooth vertical rod. A cable tied to it runs over a small pulley 0.40 m to the side of the rod and is pulled with a constant 60 N. The collar starts from rest 0.30 m below the level of the pulley. Find its speed when it reaches that level.
<p>The cable force changes direction, but its work is simply the tension times the length of cable pulled past the pulley: the length from collar to pulley shrinks from √(0.40² + 0.30²) = {l1:.2f} m to 0.40 m, so U_T = 60(0.10) = <b>{UT:.1f} J</b>. Weight: U_W = −2.0(9.81)(0.30) = {UW:.2f} J. Then ½(2.0)v² = {UT + UW:.3f} J and v = <b>{v4:.2f} m/s</b>. The rod’s normal force does no work.</p></div>
<div class="lb-ex"><b>Example 4 · Power on a grade</b>A 1200 kg car climbs a 6% grade at a steady 25 m/s against 300 N of rolling and air resistance. Find the power delivered to the wheels and the engine power if the drivetrain is 85% efficient.
<p>A 6% grade rises 6 m per 100 m, so sin θ = {s5:.4f}. At steady speed the driving force balances the resistances: F = 1200(9.81)({s5:.4f}) + 300 = {F5:.0f} N. P = Fv = {F5:.0f}(25) = <b>{P5 / 1000:.1f} kW</b> at the wheels, so the engine supplies {P5 / 1000:.1f}/0.85 = <b>{Pe5 / 1000:.1f} kW</b>.</p></div>
<div class="lb-ex"><b>Example 5 · Hoist</b>A hoist raises a 500 kg load at a constant 1.5 m/s. The motor is 90% efficient and the gearbox 92%. Find the electrical power drawn.
<p>Output power P = mgv = 500(9.81)(1.5) = {Pout:.2f} kW. Overall e = 0.90 × 0.92 = {0.9 * 0.92:.3f}, so P_in = {Pout:.2f}/{0.9 * 0.92:.3f} = <b>{Pin:.1f} kW</b> (Figure 4). The difference, {Pin - Pout:.1f} kW, heats the motor and gearbox.</p></div>

<h4>8. Check yourself</h4>
<ul>
<li>A pendulum swings from 30° to the bottom. Which forces do work, and which do not?</li>
<li>Why does the work done by gravity on a ball thrown up and caught at the same height equal zero?</li>
<li>A spring is stretched from 0.1 m to 0.2 m, and then from 0.2 m to 0.3 m. Which step takes more work, and by how much?</li>
<li>A car doubles its speed at constant power. What happens to the driving force?</li>
<li>Can the work done by static friction on a body ever be nonzero? (Think of a box on the bed of an accelerating truck.)</li>
</ul>

<h4>Summary</h4>
<p>Work U₁₋₂ = ∫F·dr counts only the force component along the motion: constant force F d cos α; weight −mgΔh; spring −½k(x₂² − x₁²); kinetic friction −μ_k N × distance; normal forces on fixed surfaces do none. Kinetic energy T = ½mv², and T₁ + U₁₋₂ = T₂ relates speeds and positions directly, for single particles and for ideally connected systems. Power P = dU/dt = F·v; efficiency e = P_out/P_in &lt; 1, multiplied through a chain of machines.</p>
'''
finish('dywork', html)
