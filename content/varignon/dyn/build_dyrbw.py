# builds dyrbw.html: full chapter notes for Varignon Dynamics, Art. 6/6 (rigid-body work and energy). Run from this folder.
import math
from figs import *

g = 9.81


def couple(cx, cy, r, a0, a1, color):
    s = f'<path d="M {cx + r * math.cos(math.radians(a0)):.1f} {cy - r * math.sin(math.radians(a0)):.1f} A {r} {r} 0 0 {0 if a1 > a0 else 1} {cx + r * math.cos(math.radians(a1)):.1f} {cy - r * math.sin(math.radians(a1)):.1f}" fill="none" stroke="{color}" stroke-width="2"/>'
    e = math.radians(a1); pdir = 1 if a1 > a0 else -1
    tx, ty = -math.sin(e) * pdir, -math.cos(e) * pdir
    ex, ey = cx + r * math.cos(e), cy - r * math.sin(e)
    s += carrow(ex - tx * 8, ey - ty * 8, ex, ey, color, 2, 7)
    return s


# ---------- numbers ----------
m1, L1 = 8.0, 2.0
V1 = m1 * g * L1 / 2
IO1 = m1 * L1 ** 2 / 3
w1 = math.sqrt(2 * V1 / IO1)
v1tip = w1 * L1
# Example 2: cylinder down an incline
th2, d2 = math.radians(25), 3.0
v2 = math.sqrt(4 / 3 * g * d2 * math.sin(th2))
# Example 3: pulley + block
mp, rp, mb, h3 = 8.0, 0.15, 5.0, 2.0
Ip = 0.5 * mp * rp ** 2
v3 = math.sqrt(mb * g * h3 / (0.5 * (mb + Ip / rp ** 2)))
# Example 4: flywheel spun up by a couple
I4, M4, n4 = 10.88, 40.0, 20
U4 = M4 * 2 * math.pi * n4
w4 = math.sqrt(2 * U4 / I4)
P4 = M4 * w4
# Example 5: sliding ladder
m5, L5, t0, t1 = 10.0, 1.2, math.radians(70), math.radians(50)
w5 = math.sqrt(3 * g * (math.sin(t0) - math.sin(t1)) / L5)
vA5 = w5 * L5 * math.sin(t1)
vB5 = w5 * L5 * math.cos(t1)
th_leave = math.degrees(math.asin(2 / 3 * math.sin(t0)))

# ---------- Figure 1: kinetic energy in three motions ----------
b = t(20, 26, 'Kinetic energy of a rigid body in the three kinds of plane motion', 'ti')
# translation
c = (110, 120)
b += rect(c[0] - 50, c[1] - 30, 100, 60, 'body', 4) + circle(c[0], c[1], 4, 'dt2')
b += carrow(c[0], c[1], c[0] + 60, c[1], PINK) + ct(c[0] + 64, c[1] + 4, 'v̄', PINK, 'start', 13, True)
b += t(c[0], 190, 'translation', 'sm', 'middle') + t(c[0], 214, 'T = ½m v̄²', 'ti', 'middle')
# fixed axis
c = (340, 120)
b += f'<line x1="{c[0] - 60}" y1="{c[1] + 20}" x2="{c[0] + 60}" y2="{c[1] - 30}" stroke="{AMB}" stroke-width="7" stroke-linecap="round"/>'
b += circle(c[0] - 60, c[1] + 20, 6, 'body') + t(c[0] - 70, c[1] + 26, 'O', 'ti', 'end')
b += couple(c[0] - 60, c[1] + 20, 30, 0, 80, VIO) + ct(c[0] - 40, c[1] - 26, 'ω', VIO, 'start', 13, True)
b += t(c[0], 190, 'rotation about fixed O', 'sm', 'middle') + t(c[0], 214, 'T = ½I_O ω²', 'ti', 'middle')
# general plane
c = (570, 120)
b += circle(c[0], c[1], 40, 'body') + circle(c[0], c[1], 4, 'dt2') + line(c[0] - 80, c[1] + 40, c[0] + 80, c[1] + 40, 'ax')
b += carrow(c[0], c[1], c[0] + 56, c[1], PINK) + ct(c[0] + 60, c[1] + 4, 'v̄', PINK, 'start', 13, True)
b += couple(c[0], c[1], 24, 150, 40, VIO) + ct(c[0] - 26, c[1] - 30, 'ω', VIO, 'end', 13, True)
b += circle(c[0], c[1] + 40, 3, 'dt') + t(c[0] + 6, c[1] + 56, 'C', 'sm')
b += t(c[0], 190, 'general plane motion', 'sm', 'middle') + t(c[0], 214, 'T = ½m v̄² + ½Īω² = ½I_C ω²', 'ti', 'middle')
fig1 = fig(1, svg(700, 240, 'Three bodies: a translating block with T equal to one half m v-bar squared, a rod rotating about a fixed pivot with one half I O omega squared, and a rolling wheel with both translational and rotational kinetic energy', b),
           'Kinetic energy always splits into the energy of the mass center moving and the energy of rotation about it. For a fixed axis, or about the instantaneous center C, the two combine into a single ½Iω² by the parallel-axis theorem.')

# ---------- Figure 2: forces that do no work ----------
b = t(20, 26, 'Which forces do work? Many common ones do none', 'ti')
# rolling wheel on slope (no slip)
W = (150, 130); R = 50
b += line(40, 200, 280, 140, 'ax')
ang = math.atan2(60, 240)
Cn = (W[0], W[1])
cpt = (150 + R * math.sin(ang) * 0, 0)
# place wheel tangent to the line
nx, ny = -math.sin(ang), -math.cos(ang)
xc = 150; yc_line = 200 - (xc - 40) * 60 / 240
C = (xc, yc_line); G = (xc + R * nx, yc_line + R * ny)
b += circle(G[0], G[1], R, 'body') + circle(G[0], G[1], 4, 'dt2') + circle(C[0], C[1], 3, 'dt')
b += carrow(C[0] - nx * 40, C[1] - ny * 40, C[0], C[1], AMB) + ct(C[0] - nx * 40 + 6, C[1] - ny * 40 + 6, 'N: U = 0', AMB, 'start', 11, True)
ux, uy = math.cos(ang), -math.sin(ang)
b += carrow(C[0], C[1], C[0] + ux * 46, C[1] + uy * 46, TEAL) + ct(C[0] + ux * 46 + 4, C[1] + uy * 46 + 14, 'F (no slip): U = 0', TEAL, 'start', 11, True)
b += carrow(G[0], G[1], G[0], G[1] + 56, '#94a3b8') + t(G[0] - 56, G[1] + 20, 'mg: −ΔV_g', 'sm', 'end')
# pinned rod with couple and spring
O = (450, 80)
b += f'<line x1="{O[0]}" y1="{O[1]}" x2="{O[0] + 160}" y2="{O[1] + 90}" stroke="{AMB}" stroke-width="7" stroke-linecap="round"/>'
b += circle(O[0], O[1], 7, 'body') + t(O[0] - 10, O[1] - 8, 'pin: U = 0', 'sm', 'end')
b += couple(O[0], O[1], 30, 200, 300, VIO) + ct(O[0] - 34, O[1] + 40, 'M: U = Mθ', VIO, 'end', 11, True)
E = (O[0] + 160, O[1] + 90)
b += path(f'M {E[0]} {E[1]} l 8 10 l -16 8 l 16 8 l -16 8 l 16 8 l -8 10', 'c1') + ground(E[0] - 30, E[0] + 30, E[1] + 52) + line(E[0] - 30, E[1] + 52, E[0] + 30, E[1] + 52, 'ax')
b += t(E[0] + 14, E[1] + 30, 'spring: −ΔV_e', 'sm')
b += t(470, 236, 'Kinetic friction where surfaces slip does negative work (energy lost as heat).', 'sm', 'middle')
fig2 = fig(2, svg(700, 250, 'A wheel rolling on a slope with normal and static friction forces that do no work, and a pinned rod with a pin reaction that does no work, a couple that does work M theta, and a spring', b),
           'A force does work only if its point of application moves along it. Pin reactions act at a fixed point; the normal force and static friction on a rolling wheel act at the contact point, which has zero velocity. Weight and springs are handled as potential energy, couples by Mθ.')

# ---------- Figure 3: falling rod ----------
b = t(20, 26, f'A {L1:.0f} m, {m1:.0f} kg rod swings down from horizontal to vertical', 'ti')
O3 = (110, 70); S3 = 75
b += circle(O3[0], O3[1], 7, 'body') + t(O3[0] - 10, O3[1] - 8, 'O', 'ti', 'end')
b += f'<line x1="{O3[0]}" y1="{O3[1]}" x2="{O3[0] + L1 * S3}" y2="{O3[1]}" stroke="{AMB}" stroke-width="6" stroke-linecap="round" stroke-opacity="0.45"/>'
b += f'<line x1="{O3[0]}" y1="{O3[1]}" x2="{O3[0]}" y2="{O3[1] + L1 * S3}" stroke="{AMB}" stroke-width="6" stroke-linecap="round"/>'
b += t(O3[0] + L1 * S3 / 2, O3[1] - 10, '1 (rest)', 'sm', 'middle') + t(O3[0] + 10, O3[1] + L1 * S3, '2', 'sm')
b += f'<path d="M {O3[0] + L1 * S3 * 0.95} {O3[1] + 8} A {L1 * S3 * 0.95} {L1 * S3 * 0.95} 0 0 1 {O3[0] + 8} {O3[1] + L1 * S3 * 0.95}" fill="none" stroke="#64748b" stroke-dasharray="4 4"/>'
b += carrow(O3[0], O3[1] + L1 * S3, O3[0] + 60, O3[1] + L1 * S3, PINK) + ct(O3[0] + 64, O3[1] + L1 * S3 + 4, f'{v1tip:.2f} m/s', PINK, 'start', 11, True)
b += dim(O3[0] - 30, O3[1], O3[0] - 30, O3[1] + L1 * S3 / 2, 'G drops 1.0 m', anchor='end', lx=-6)
# energy bars
bx, by, bh = 360, 200, 120
sc = bh / V1
for i, (lab, val, colr) in enumerate((('V₁ − V₂', V1, SKY), ('T₂ = ½I_O ω²', V1, PINK))):
    x = bx + i * 120
    b += f'<rect x="{x}" y="{by - val * sc:.1f}" width="60" height="{val * sc:.1f}" rx="3" fill="{colr}" fill-opacity="0.85"/>'
    b += t(x + 30, by + 18, lab, 'sm', 'middle') + t(x + 30, by - val * sc - 6, f'{val:.1f} J', 'sm', 'middle')
b += line(bx - 10, by, bx + 190, by, 'ax')
b += t(600, 100, f'I_O = mL²/3 = {IO1:.2f}', 'sm') + t(600, 122, f'ω₂ = {w1:.2f} rad/s', 'ti')
fig3 = fig(3, svg(700, 250, 'A rod pinned at one end shown horizontal and vertical, with bars showing the potential energy lost equal to the rotational kinetic energy gained', b),
           'From rest to the vertical, the mass center falls L/2 and the rod turns about the fixed pin, so all the lost potential energy appears as ½I_O ω². The pin reaction does no work and never enters the calculation.')

# ---------- Figure 4: sliding ladder ----------
b = t(20, 26, 'A ladder sliding on a smooth floor and wall: T = ½I_C ω²', 'ti')
S4 = 150; O4 = (90, 220)
Q4 = lambda x, y: (O4[0] + x * S4, O4[1] - y * S4)
b += line(O4[0], O4[1], O4[0] + 230, O4[1], 'ax') + ground(O4[0], O4[0] + 230, O4[1])
b += line(O4[0], O4[1], O4[0], O4[1] - 190, 'ax')
for yy in range(int(O4[1] - 186), int(O4[1]), 12):
    b += line(O4[0] - 8, yy + 8, O4[0], yy, 'ax')
for th_, op in ((t0, 0.4), (t1, 1.0)):
    A = Q4(L5 * math.cos(th_), 0); B = Q4(0, L5 * math.sin(th_))
    b += f'<line x1="{A[0]:.1f}" y1="{A[1]:.1f}" x2="{B[0]:.1f}" y2="{B[1]:.1f}" stroke="{AMB}" stroke-width="5" stroke-linecap="round" stroke-opacity="{op}"/>'
A = Q4(L5 * math.cos(t1), 0); B = Q4(0, L5 * math.sin(t1)); Cc = Q4(L5 * math.cos(t1), L5 * math.sin(t1)); Gp = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2)
b += col(Gp[0], Gp[1], Cc[0], Cc[1], VIO, 1.6, '4 3') + circle(Cc[0], Cc[1], 5, 'dt2') + ct(Cc[0] + 8, Cc[1] - 4, 'C', VIO, 'start', 12, True)
b += circle(Gp[0], Gp[1], 4, 'dt2') + t(Gp[0] - 8, Gp[1] - 6, 'G', 'ti', 'end')
b += t(Gp[0] + 30, Gp[1] + 4, 'CG = L/2', 'sm')
b += t(A[0] + 4, A[1] + 18, 'A', 'ti') + t(B[0] + 8, B[1] - 6, 'B', 'ti')
b += t(Q4(L5 * math.cos(t0), 0)[0] - 4, O4[1] - 6, '70°', 'sm', 'end')
b += t(380, 70, f'm = {m5:.0f} kg, L = {L5} m, rest at θ = 70°', 'sm')
b += t(380, 92, 'I_C = mL²/12 + m(L/2)² = mL²/3', 'sm')
b += t(380, 120, 'mg(L/2)(sin 70° − sin 50°) = ½(mL²/3)ω²', 'ti')
b += t(380, 148, f'ω = {w5:.3f} rad/s at θ = 50°', 'ti')
b += t(380, 172, f'v_A = {vA5:.2f} m/s,  v_B = {vB5:.2f} m/s', 'ti')
b += t(380, 206, f'(stays on the wall until θ = {th_leave:.1f}°)', 'sm')
fig4 = fig(4, svg(700, 250, 'A ladder sliding down a smooth wall, shown at seventy and fifty degrees; its instantaneous center C is the corner of the rectangle, always L over 2 from G', b),
           'Smooth wall and floor do no work, so energy is conserved. G is always L/2 from the instantaneous center C (the diagonals of the rectangle bisect each other), so I_C = mL²/3 at every position and the energy equation gives ω directly.')

html = f'''<h4>What this module is for</h4>
<p>The equations of motion of Arts. 6/2–6/5 give accelerations at one instant. Often what is wanted is a speed after the body has moved through some distance or angle: how fast a door is swinging when it hits its stop, how fast a cylinder is rolling at the bottom of a ramp, what angular speed a flywheel reaches after a motor has turned it twenty times. Integrating the equations of motion is then unnecessary. The work-energy principle of Chapter 3 carries over to rigid bodies with one change: kinetic energy now includes rotation.</p>
<p>By the end you should be able to write the kinetic energy of a rigid body in any plane motion, find the work of forces and couples, recognise the forces that do no work, and apply T₁ + V₁ + U′₁₋₂ = T₂ + V₂ to single bodies and connected systems.</p>

<h4>1. Kinetic energy of a rigid body</h4>
<p>Summing ½v² dm over the body, with the velocity of each element written as v̄ plus its velocity relative to G, gives</p>
<div class="lb-eq">T = ½m v̄² + ½Īω²</div>
<p>the energy of the mass center’s motion plus the energy of rotation about G (Figure 1). Two special forms are useful:</p>
<ul>
<li><b>Translation</b> (ω = 0): T = ½m v̄².</li>
<li><b>Fixed-axis rotation</b> about O: v̄ = r̄ω, so T = ½(Ī + m r̄²)ω² = ½I_O ω².</li>
</ul>
<p>In general plane motion the same parallel-axis argument about the instantaneous center C gives T = ½I_C ω², since v̄ = (CG)ω at that instant. This is the fastest route for rolling wheels and sliding links.</p>
''' + fig1 + f'''

<h4>2. Work of forces and couples</h4>
<p>The work of a force is ∫F·dr, where dr is the displacement of its point of application. The work of a couple M as the body turns through dθ is M dθ, so a constant couple does U = Mθ (θ in radians). The power delivered is F·v for a force and Mω for a couple.</p>
<p>Several forces do <b>no work</b> (Figure 2), which is what makes the energy method so efficient:</p>
<ul>
<li>reactions at a fixed, smooth pin (the point does not move);</li>
<li>normal forces on smooth surfaces (perpendicular to the motion);</li>
<li>the normal and static friction forces on a body that rolls without slipping (the contact point has zero velocity);</li>
<li>internal forces in pins and inextensible cables connecting the bodies of a system (they act in equal and opposite pairs at points with the same velocity).</li>
</ul>
<p>Kinetic friction where surfaces slip does negative work; it is one of the few forces that must go into U′.</p>
''' + fig2 + f'''

<h4>3. The work-energy equation</h4>
<p>With gravity and springs as potential energies (V_g = mgh̄ using the height of G, V_e = ½kx²), the principle is the same as in Art. 3/7:</p>
<div class="lb-eq">T₁ + V₁ + U′₁₋₂ = T₂ + V₂</div>
<p>where U′ is the work of all other forces and couples. Apply it between two positions, each with a known geometry. For a connected system (a pulley and a block, links of a mechanism), write T and V for the whole system: the internal forces drop out, and the kinematics (v = rω, the instantaneous center) relates the speeds to one unknown.</p>
''' + fig3 + f'''
<p>The energy method gives speeds, not forces. To find a pin reaction at a position, get ω from energy, α from ΣM, and then use ΣF = m ā.</p>

<h4>4. Mechanisms and the instantaneous center</h4>
<p>For a link in general plane motion, T = ½I_C ω² avoids separate v̄ and ω terms, but I_C changes as C moves. A ladder sliding on a smooth wall and floor is a neat exception: G is always L/2 from C, so I_C = mL²/3 throughout (Figure 4).</p>
''' + fig4 + f'''

<h4>5. Common mistakes</h4>
<ul>
<li>Leaving out the rotational energy ½Īω² of a rolling or swinging body.</li>
<li>Using ½I_O ω² for a body that is not rotating about a fixed axis O, or ½m v̄² alone for one that rotates.</li>
<li>Counting the work of static friction on a rolling body. It does none.</li>
<li>Measuring V_g from the end of a body instead of from its mass center.</li>
<li>Using degrees in U = Mθ.</li>
<li>Trying to get forces from the energy equation alone.</li>
</ul>

<h4>6. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · Falling rod</b>A uniform {L1:.0f} m, {m1:.0f} kg slender rod, pinned at one end, is released from rest horizontally. Find its angular speed and the speed of its tip as it passes the vertical (Figure 3).
<p>G drops {L1 / 2:.1f} m: V₁ − V₂ = {m1:.0f}({g})({L1 / 2:.1f}) = {V1:.1f} J. I_O = mL²/3 = {IO1:.2f} kg·m². Energy: {V1:.1f} = ½({IO1:.2f})ω², so ω = <b>{w1:.2f} rad/s</b>, and the tip moves at Lω = <b>{v1tip:.2f} m/s</b>. (A particle falling {L1:.0f} m would reach {math.sqrt(2 * g * L1):.2f} m/s; the rod’s tip goes faster than free fall.)</p></div>
<div class="lb-ex"><b>Example 2 · Cylinder down a ramp</b>A uniform solid cylinder rolls without slipping {d2:.0f} m from rest down a {math.degrees(th2):.0f}° incline. Find its speed.
<p>T₂ = ½m v² + ½(½mr²)(v/r)² = ¾m v². Friction and N do no work. V₁ − V₂ = mg d sin θ. So v = √(4g d sin θ/3) = <b>{v2:.2f} m/s</b>, the same as from ā = {g * math.sin(th2) / 1.5:.2f} m/s² in Art. 6/5, with no need to find the friction force.</p></div>
<div class="lb-ex"><b>Example 3 · Pulley and block</b>The {mb:.0f} kg block and {mp:.0f} kg disk pulley (radius {rp} m) of Art. 6/4 start from rest. Find the block’s speed after it has fallen {h3:.0f} m.
<p>System: block + pulley; the cord tension is internal. T₂ = ½({mb:.0f})v² + ½({Ip:.3f})(v/{rp})² = ½({mb + Ip / rp ** 2:.0f})v². V₁ − V₂ = {mb:.0f}({g})({h3:.0f}) = {mb * g * h3:.1f} J. v = <b>{v3:.2f} m/s</b>, consistent with a = {mb * g / (mb + Ip / rp ** 2):.2f} m/s² found there.</p></div>
<div class="lb-ex"><b>Example 4 · Motor spinning up a flywheel</b>A motor applies a constant couple of {M4:.0f} N·m to the flywheel of App. B (I = {I4} kg·m²), starting from rest. Ignoring bearing friction, find ω after {n4} revolutions and the power the motor is then delivering.
<p>U = Mθ = {M4:.0f}(2π × {n4}) = {U4:.0f} J = ½Iω², so ω = <b>{w4:.1f} rad/s</b> ({w4 * 60 / (2 * math.pi):.0f} rev/min). Power P = Mω = <b>{P4:.0f} W</b>: a constant couple needs ever more power as the speed rises.</p></div>
<div class="lb-ex"><b>Example 5 · Sliding ladder</b>A {m5:.0f} kg, {L5} m ladder (slender rod) stands against a smooth wall on a smooth floor at θ = 70° to the floor and is released from rest. Find its angular speed and the speeds of its ends at θ = 50° (Figure 4).
<p>G is at height (L/2) sin θ and always L/2 from the instantaneous center C, so I_C = mL²/3. Energy: mg(L/2)(sin 70° − sin 50°) = ½(mL²/3)ω², ω² = 3g(sin 70° − sin 50°)/L, ω = <b>{w5:.3f} rad/s</b>. From the instantaneous center (Art. 5/5): v_A = ω(L sin θ) = <b>{vA5:.2f} m/s</b>, v_B = ω(L cos θ) = <b>{vB5:.2f} m/s</b>. The mass doesn’t matter. (The wall reaction falls to zero and the top leaves the wall at θ = {th_leave:.1f}°, so the result at 50° is valid.)</p></div>

<h4>7. Check yourself</h4>
<ul>
<li>A rolling wheel has friction acting on it. Why doesn’t that friction appear in the energy equation?</li>
<li>Rank a ring, a disk and a sphere by their speed at the bottom of the same ramp. Compare with Art. 6/5.</li>
<li>When is ½I_C ω² more convenient than ½m v̄² + ½Īω²? When is it less?</li>
<li>In Example 4, how long did the 20 revolutions take?</li>
<li>Why can’t energy alone give the pin reaction of the falling rod in Example 1?</li>
</ul>

<h4>Summary</h4>
<p>The kinetic energy of a rigid body is T = ½m v̄² + ½Īω², which reduces to ½I_O ω² for fixed-axis rotation and equals ½I_C ω² about the instantaneous center. Forces do work only when their point of application moves along them: smooth pins, normal forces, static friction in rolling and internal connections do none; a couple does Mθ. Use T₁ + V₁ + U′₁₋₂ = T₂ + V₂ for single bodies and connected systems to get speeds directly; power is F·v or Mω.</p>
'''
finish('dyrbw', html)
