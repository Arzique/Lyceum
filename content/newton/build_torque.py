# builds torque.html: long chapter notes for Newton, torque and rotational dynamics. Run from this folder.
from nb import *
D = math.radians

# Figure 1: lever arm
b = t(20, 26, 'Two ways to see the same torque', 'ti')
for i in (0, 1):
    ox, oy = 60 + 340 * i, 170
    px, py = ox + 180, oy
    b += rect(ox - 6, oy - 6, 192, 12, 'body', 3) + circle(ox, oy, 5, 'dt2') + t(ox - 4, oy + 24, 'O', 'ti', 'middle')
    F = (px + 74 * math.cos(D(55)), py - 74 * math.sin(D(55)))
    b += carrow(px, py, F[0], F[1], PINK, 2.6) + ct(F[0] + 6, F[1], 'F', PINK, 'start', 13, True)
    if i == 0:
        b += col(px, py, px, F[1], AMB, 2, '5 4') + ct(px - 8, (py + F[1]) / 2, 'F sin φ', AMB, 'end', 12, True) + ct(ox + 90, oy - 12, 'r', TEAL, 'middle', 13, True)
        b += col(px, py, px + 60, py, GREY, 1, '4 4') + arcp(px, py, 24, 0, 55) + t(px + 30, py - 10, 'φ', 'sm') + t(ox + 100, 214, 'τ = r (F sin φ)', 'ti', 'middle')
    else:
        k = 180 * math.sin(D(55))
        foot = (ox + k * math.sin(D(55)), oy + k * math.cos(D(55)))
        b += col(px, py, foot[0] - 18 * math.cos(D(55)), foot[1] + 18 * math.sin(D(55)), GREY, 1, '4 4') + col(ox, oy, foot[0], foot[1], AMB, 2.2) + ct((ox + foot[0]) / 2 - 8, (oy + foot[1]) / 2 + 18, 'lever arm d', AMB, 'end', 12, True)
        b += t(ox + 210, 250, 'τ = F d', 'ti')
fig1 = fig(1, svg(700, 296, 'A bar pivoted at O with a slanted force at its end. Left: the force component perpendicular to the bar. Right: the perpendicular distance from O to the line of the force', b),
           'Left: only the part of F perpendicular to r turns the bar. Right: extend the line of F and drop a perpendicular from O; its length d = r sin φ is the lever arm. Both give rF sin φ.')

# Figure 2: massive pulley
b = t(20, 26, 'A pulley with mass needs two different tensions', 'ti')
cx, cy, R = 150, 92, 38
b += ceiling(100, 200, 44) + col(cx, 44, cx, cy, ROPE, 2) + circle(cx, cy, R, 'body') + circle(cx, cy, 4, 'dt') + t(cx, cy + 20, 'I, R', 'sm', 'middle')
b += rope((cx - R, cy), (cx - R, 190)) + rope((cx + R, cy), (cx + R, 160)) + block(cx - R - 22, 190, 44, 34, 'm₁') + block(cx + R - 26, 160, 52, 48, 'm₂')
b += spin(cx, cy, R - 12, 150, 30) + carrow(cx + R + 40, 170, cx + R + 40, 204, AMB) + ct(cx + R + 48, 192, 'a', AMB) + carrow(cx - R - 36, 222, cx - R - 36, 190, AMB) + ct(cx - R - 44, 210, 'a', AMB, 'end')
c2x, c2y = 370, 92
b += circle(c2x, c2y, R, 'body') + circle(c2x, c2y, 4, 'dt') + carrow(c2x - R, c2y, c2x - R, c2y + 56, SKY, 2.4) + ct(c2x - R - 6, c2y + 60, 'T₁', SKY, 'end', 13, True) + carrow(c2x + R, c2y, c2x + R, c2y + 84, PINK, 2.4) + ct(c2x + R + 8, c2y + 84, 'T₂', PINK, 'start', 13, True)
b += t(c2x, 206, 'forces on the pulley', 'sm', 'middle') + t(c2x, 222, 'that have a torque', 'sm', 'middle')
b += notes(480, 74, ['*m₂g − T₂ = m₂a', '*T₁ − m₁g = m₁a', '*(T₂ − T₁)R = Iα', '*a = αR', 'rope does not slip', '*a = (m₂ − m₁)g / (m₁ + m₂ + I/R²)'][:5]) + t(480, 200, 'a = (m₂ − m₁)g', 'ti') + t(498, 220, '÷ (m₁ + m₂ + I/R²)', 'ti')
fig2 = fig(2, svg(700, 240, 'An Atwood machine with a heavy pulley, and the pulley alone with a small tension on the left and a larger one on the right', b),
           'If the tensions were equal, the net torque would be zero and the pulley could not speed up. The pulley adds I/R² to the total inertia, as if it were extra mass on the rope.')

# Figure 3: rolling down an incline
b = t(20, 26, 'Rolling down a slope: friction supplies the torque', 'ti')
A = 25
x0, y0, x1 = 40, 80, 340
y1 = y0 + (x1 - x0) * math.tan(D(A))
b += col(x0, y0, x1, y1, GREY, 1.6) + col(x0, y1, x1, y1, GREY, 1.2) + col(x0, y0, x0, y1, GREY, 1.2) + arcp(x1, y1, 46, 180 - A, 180) + t(x1 - 66, y1 - 9, 'θ', 'ti')
s = 150; u = (math.cos(D(A)), math.sin(D(A))); n = (math.sin(D(A)), -math.cos(D(A)))
c = (x0 + s * u[0] + 36 * n[0], y0 + s * u[1] + 36 * n[1]); p = (x0 + s * u[0], y0 + s * u[1])
b += circle(c[0], c[1], 36, 'body') + circle(c[0], c[1], 3.5, 'dt') + carrow(c[0], c[1], c[0], c[1] + 84, PINK) + ct(c[0] + 8, c[1] + 82, 'mg', PINK, 'start', 13, True)
b += carrow(p[0], p[1], p[0] - 50 * u[0], p[1] - 50 * u[1], AMB, 2.6) + ct(p[0] - 56 * u[0] - 2, p[1] - 56 * u[1] + 18, 'f', AMB, 'end', 13, True) + carrow(p[0], p[1], p[0] + 100 * n[0], p[1] + 100 * n[1], SKY) + ct(p[0] + 104 * n[0] + 4, p[1] + 104 * n[1], 'N', SKY, 'start', 13, True)
b += spin(c[0], c[1], 46, 40, -30, TEAL)
b += notes(420, 74, ['*mg sin θ − f = ma', '*f R = Iα,  a = αR', '*a = g sin θ / (1 + I/mR²)', 'solid sphere 0.714 g sin θ', 'disk 0.667 g sin θ', 'hoop 0.500 g sin θ', 'mass and radius cancel'])
fig3 = fig(3, svg(700, 236, 'A disk rolling down an incline with its weight at the center, the normal force and a friction force up the slope at the contact point', b),
           'Weight and normal force act through the center (or point at it), so they have no torque about it. Static friction, up the slope, makes the body turn. It does no work, since the contact point does not slide.')

aP = 6 * 9.8 / (6 + 2.0); TP = 6 * (9.8 - aP)
at = 2 * 9.8 / (3 + 5 + 1.0); T1 = 3 * (9.8 + at); T2 = 5 * (9.8 - at)
al = 9.8 * 1.5 / 2.0
html = f'''<h4>What this chapter is for</h4>
<p>A force changes how an object moves. Whether it also makes the object <b>turn</b> depends on where and in what direction it is applied. The measure of turning effect is <b>torque</b>. This chapter defines it, gives the rotational form of Newton’s second law, τ_net = Iα, and uses it on pulleys, wheels and rolling bodies, where force and torque equations are solved together.</p>
<p>By the end you should be able to find torques by lever arm or by components, choose signs, solve for angular acceleration, handle ropes over massive pulleys, and use rotational work and power.</p>

<h4>1. Torque</h4>
<p>Push a door at the handle and it swings easily. Push near the hinge, or straight toward the hinge, and it hardly moves. Three things matter: the size of the force, the distance from the axis, and the angle.</p>
{eq('τ = r F sin φ = F d', 'τ = r × F')}
<p>Here r runs from the axis to the point where the force acts, φ is the angle between r and F, and d = r sin φ is the <b>lever arm</b>: the perpendicular distance from the axis to the line of the force.</p>
{fig1}
{ul('Unit: N·m. (Energy is also N·m = J, but torque is never written in joules.)', 'Sign in two dimensions: counterclockwise positive, clockwise negative.', 'A force whose line passes through the axis has zero torque, however large it is.', 'Weight acts as if applied at the center of mass.', 'As a vector, <b>τ</b> is perpendicular to both <b>r</b> and <b>F</b>. In components in the plane, τ_z = xF_y − yF_x.')}

<h4>2. Newton’s second law for rotation</h4>
<p>Take one particle of a rigid body, mass m at distance r from the axis. The tangential force on it is F_t = ma_t = mrα, so its torque is rF_t = mr²α. Add over all particles. The internal forces cancel in pairs, and α is the same for every particle, so</p>
{eq('τ_net = Iα', 'I = Σmr²')}
<p>It is the twin of F = ma: torque for force, moment of inertia for mass, α for a. Two bodies of equal mass can respond very differently, because I also depends on how far the mass is from the axis.</p>
{table(['Linear', 'Rotational', 'Link'], ['F', 'τ', 'τ = Fd'], ['m', 'I', 'I = Σmr²'], ['F = ma', 'τ = Iα', 'a_t = αr'], ['W = Fx', 'W = τθ', ''], ['K = ½mv²', 'K = ½Iω²', 'v = ωr'], ['P = Fv', 'P = τω', ''])}

<h4>3. A method for coupled problems</h4>
<ol><li>Draw each body separately. For a body that turns, show <b>where</b> each force acts.</li>
<li>Write ΣF = ma for every body that translates and Στ = Iα for every body that turns.</li>
<li>Choose positive directions that agree: if the block going down is positive, the pulley’s matching rotation is positive.</li>
<li>Add the link: a = αR for a rope that does not slip, or for rolling without slipping.</li>
<li>Solve. Check the limit I → 0; you should recover the massless-pulley answer.</li></ol>

<h4>4. Pulleys with mass</h4>
{fig2}
<p>With one hanging block of mass m on a rope around a cylinder, the same steps give a = mg/(m + I/R²) and T = m(g − a), always less than mg while the block accelerates downward.</p>

<h4>5. Rolling</h4>
<p>If a wheel rolls without slipping, its center moves one circumference per turn, so <b>v = ωR</b> and <b>a = αR</b>. The rotation law also holds about the center of mass even when that point accelerates.</p>
{fig3}
<p>The friction is <b>static</b>, so it is only as large as needed, f = Ia/R², up to μ_s N. If the slope is too steep the body slips, v = ωR fails, and f = μ_k N instead.</p>

<h4>6. Work and power</h4>
{eq('W = τθ (constant τ)', 'P = τω', 'W_net = ½Iω² − ½Iω₀²')}
<p>θ must be in radians. An engine that gives a torque τ at angular speed ω delivers the power τω; that is why a gearbox can trade speed for torque.</p>

<h4>7. Worked examples</h4>
''' + ex(1, 'Torque from a slanted force', 'A 60 N force acts at the end of a 0.25 m wrench, at 70° to the wrench. Find the torque about the bolt.', f'τ = rF sin φ = 0.25(60) sin 70° = <b>{15 * math.sin(D(70)):.1f} N·m</b>. At 90° it would be the maximum, 15 N·m.') \
 + ex(2, 'Torque from components', 'A force F = (3.0, −5.0) N acts at the point (2.0, 1.0) m. Find the torque about the origin.', 'τ_z = xF_y − yF_x = 2.0(−5.0) − 1.0(3.0) = <b>−13 N·m</b>, clockwise.') \
 + ex(3, 'Net torque on a wheel', 'A wheel (I = 0.50 kg·m², R = 0.25 m) has a 40 N tangential pull one way and a constant 2.0 N·m friction torque against it. Find α and the speed after 3.0 s from rest.', 'Στ = 40(0.25) − 2.0 = 8.0 N·m. α = 8.0/0.50 = <b>16 rad/s²</b>; ω = αt = <b>48 rad/s</b>.') \
 + ex(4, 'Bucket on a cylinder', 'A 6.0 kg bucket hangs from a rope wound on a solid cylinder of mass 4.0 kg. Find the bucket’s acceleration and the tension.', f'I/R² = ½M = 2.0 kg. a = mg/(m + ½M) = 6.0(9.8)/8.0 = <b>{aP:.2f} m/s²</b>. T = m(g − a) = <b>{TP:.1f} N</b>, well below the weight of 58.8 N. The radius was not needed.') \
 + ex(5, 'Atwood machine with a heavy pulley', 'm₁ = 3.0 kg, m₂ = 5.0 kg, and the pulley is a 2.0 kg solid disk.', f'I/R² = 1.0 kg. a = (5.0 − 3.0)(9.8)/(3.0 + 5.0 + 1.0) = <b>{at:.2f} m/s²</b>. T₁ = m₁(g + a) = <b>{T1:.1f} N</b>, T₂ = m₂(g − a) = <b>{T2:.1f} N</b>. Check: T₂ − T₁ = {T2 - T1:.2f} N = (I/R²)a ✓. A massless pulley would give 2.45 m/s².') \
 + ex(6, 'A falling rod', 'A uniform rod of length 2.0 m is hinged at one end and released from horizontal. Find the initial α and the acceleration of the free end.', f'Weight at the middle: τ = Mg(L/2). About the end I = ML²/3. α = (3/2)g/L = <b>{al:.2f} rad/s²</b>. The end has a = αL = 1.5g = <b>14.7 m/s²</b>, more than free fall, because the hinge and the rest of the rod drive it.', 'α is not constant: the lever arm shrinks as the rod swings down. Use energy, not constant-α equations, for the later speed.') \
 + ex(7, 'Rolling and the friction needed', 'A solid sphere rolls without slipping down a 30° slope. Find a and the smallest μ_s.', f'I = (2/5)MR², so a = g sin 30°/(1.4) = <b>{4.9 / 1.4:.2f} m/s²</b>. f = (2/5)Ma, and N = Mg cos 30°. μ_s ≥ (2/7) tan 30° = <b>{2 / 7 * math.tan(D(30)):.3f}</b>.') \
 + ex(8, 'Engine power', 'An engine delivers 250 N·m at 3000 rev/min.', f'ω = 3000(2π/60) = 314 rad/s. P = 250(314) = <b>{250 * 100 * math.pi / 1000:.1f} kW</b>, about 105 hp.') + f'''
<h4>8. Common mistakes</h4>
{ul('Using the distance to the point where the force acts instead of the lever arm.', 'Setting the hanging block’s weight, rather than the tension, as the force on the pulley. T &lt; mg when the block accelerates down.', 'Giving the rope the same tension on both sides of a massive pulley.', 'Mixing signs: the torque and the block’s positive direction must match.', 'Measuring I about one axis and τ about another.', 'Assuming f = μ_s N for rolling. Friction is an unknown to solve for.')}
<h4>9. Check yourself</h4>
{ul('Why is a door handle far from the hinge? (Larger lever arm, less force.)', 'A 10 N force acts straight along a spoke toward the axle. What is its torque? (Zero.)', 'Net torque on a wheel is zero. Must it be at rest? (No; ω is constant.)', 'A hoop and a solid disk of equal M and R feel the same torque. Which speeds up faster, and by what factor? (The disk, by 2.)', 'Which reaches the bottom of a ramp first when all roll: hoop, disk or solid sphere? (The sphere.)')}
<h4>Summary</h4>
<p>τ = rF sin φ = F × lever arm, counterclockwise positive. About a fixed axis or the center of mass, τ_net = Iα. Coupled problems use ΣF = ma for each block, Στ = Iα for each pulley, and a = αR. A massive pulley has unequal tensions and adds I/R² to the inertia. Rotational work is τθ and power is τω.</p>
'''
finish('torque', html)
