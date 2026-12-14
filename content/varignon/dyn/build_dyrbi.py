# builds dyrbi.html: full chapter notes for Varignon Dynamics, Art. 6/8 (rigid-body impulse and momentum). Run from this folder.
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
# Example 1: bullet into a hanging rod
mb1, vb1, mr1, L1 = 0.02, 400.0, 4.0, 1.2
H1 = mb1 * vb1 * L1
I1 = mr1 * L1 ** 2 / 3 + mb1 * L1 ** 2
w1 = H1 / I1
T1a = 0.5 * mb1 * vb1 ** 2
T1b = 0.5 * I1 * w1 ** 2
cos1 = 1 - T1b / (mr1 * g * L1 / 2 + mb1 * g * L1)
th1 = math.degrees(math.acos(cos1))
# Example 2: clutch
IA, IB, rpmA = 0.50, 0.30, 300.0
wA = rpmA * 2 * math.pi / 60
w2 = IA * wA / (IA + IB)
T2a = 0.5 * IA * wA ** 2
T2b = 0.5 * (IA + IB) * w2 ** 2
# Example 3: cord with a growing pull
m3, r3, tf3 = 20.0, 0.30, 3.0
I3 = 0.5 * m3 * r3 ** 2
imp3 = 10 * tf3 ** 2 / 2
w3 = r3 * imp3 / I3
# Example 4: rolling cylinder, time to reach a speed
th4, v4 = math.radians(25), 4.0
t4 = 1.5 * v4 / (g * math.sin(th4))
# Example 5: skater
Ia5, Ib5, f5 = 3.5, 1.2, 1.5
fb5 = Ia5 * f5 / Ib5
Ta5 = 0.5 * Ia5 * (2 * math.pi * f5) ** 2
Tb5 = 0.5 * Ib5 * (2 * math.pi * fb5) ** 2

# ---------- Figure 1: momentum diagram ----------
b = t(20, 26, 'Momentum of a rigid body: m v̄ at G and the angular momentum Īω', 'ti')
G = (230, 130)
b += path(f'M {G[0] - 100} {G[1] + 20} C {G[0] - 100} {G[1] - 50}, {G[0]} {G[1] - 75}, {G[0] + 80} {G[1] - 35} S {G[0] + 90} {G[1] + 60}, {G[0]} {G[1] + 62} S {G[0] - 100} {G[1] + 60}, {G[0] - 100} {G[1] + 20} Z', 'fl')
b += circle(G[0], G[1], 5, 'dt2') + t(G[0] - 8, G[1] - 8, 'G', 'ti', 'end')
b += carrow(G[0], G[1], G[0] + 120, G[1] - 40, PINK) + ct(G[0] + 124, G[1] - 42, 'G = m v̄', PINK, 'start', 13, True)
b += couple(G[0], G[1], 32, 210, 330, VIO) + ct(G[0], G[1] + 54, 'H_G = Īω', VIO, 'middle', 13, True)
P = (80, 60)
b += circle(P[0], P[1], 5, 'body') + t(P[0] - 8, P[1] + 4, 'P', 'ti', 'end')
# perpendicular distance from P to the line of m v-bar
dx, dy = 120, -40; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L
s_ = (P[0] - G[0]) * ux + (P[1] - G[1]) * uy
F = (G[0] + s_ * ux, G[1] + s_ * uy)
b += col(G[0], G[1], F[0], F[1], '#64748b', 1, '4 3') + col(P[0], P[1], F[0], F[1], SKY, 1.6) + ct((P[0] + F[0]) / 2 + 6, (P[1] + F[1]) / 2 - 4, 'd', SKY, 'start', 13, True)
b += t(470, 80, 'linear momentum: G = m v̄', 'ti')
b += t(470, 108, 'angular momentum about G:', 'sm') + t(470, 128, 'H_G = Īω', 'ti')
b += t(470, 160, 'about any point P:', 'sm') + t(470, 180, 'H_P = Īω + m v̄ d', 'ti')
b += t(470, 212, 'fixed axis O: H_O = I_O ω', 'ti')
fig1 = fig(1, svg(700, 240, 'A rigid body with its linear momentum m v-bar drawn through G and its angular momentum about G drawn as a curved arrow I-bar omega; a point P at perpendicular distance d from the line of m v-bar', b),
           'The momentum diagram has the same shape as the kinetic diagram: a vector m v̄ through G and a "couple" Īω. The moment of momentum about any other point P adds the moment of m v̄, just as moments of the kinetic diagram added m ā d.')

# ---------- Figure 2: impulse-momentum diagrams ----------
b = t(20, 26, 'Impulse-momentum: momentum at 1 + impulses = momentum at 2', 'ti')
for i, (cx, lab) in enumerate(((110, 'state 1'), (340, 'impulses from 1 to 2'), (580, 'state 2'))):
    b += f'<ellipse cx="{cx}" cy="125" rx="70" ry="48" fill="{TEAL}" fill-opacity="0.15" stroke="{TEAL}" stroke-width="1.4"/>'
    b += circle(cx, 125, 4, 'dt2') + t(cx, 210, lab, 'sm', 'middle')
b += carrow(110, 125, 160, 105, PINK) + ct(150, 96, 'm v̄₁', PINK, 'end', 12, True) + couple(110, 125, 22, 210, 330, VIO) + ct(110, 168, 'Īω₁', VIO, 'middle', 12, True)
b += carrow(240, 160, 285, 140, AMB) + ct(240, 176, '∫F₁dt', AMB, 'start', 12, True)
b += carrow(420, 60, 396, 90, AMB) + ct(424, 58, '∫F₂dt', AMB, 'start', 12, True)
b += carrow(340, 125, 340, 165, '#94a3b8') + t(346, 168, '∫mg dt', 'sm')
b += couple(340, 125, 22, 300, 60, TEAL) + ct(368, 112, '∫M dt', TEAL, 'start', 12, True)
b += carrow(580, 125, 650, 95, PINK) + ct(654, 92, 'm v̄₂', PINK, 'start', 12, True) + couple(580, 125, 26, 210, 345, VIO) + ct(580, 170, 'Īω₂', VIO, 'middle', 12, True)
b += t(225, 130, '+', 'ti', 'middle') + t(460, 130, '=', 'ti', 'middle')
b += t(320, 236, 'm v̄₁ + ∫ΣF dt = m v̄₂', 'ti', 'end') + t(420, 236, 'Īω₁ + ∫ΣM_G dt = Īω₂', 'ti')
fig2 = fig(2, svg(700, 250, 'Three diagrams side by side: momenta at state one, plus the impulses of all external forces and couples, equal momenta at state two', b),
           'Draw the momenta at the start, the impulses of every external force and couple in between, and the momenta at the end. Adding the vectors gives the linear equations; adding moments about any one point (the same point in all three diagrams) gives the angular equation.')

# ---------- Figure 3: bullet into a hanging rod ----------
b = t(20, 26, 'A bullet embeds in the end of a hanging rod', 'ti')
O = (170, 50); S = 120
b += ceiling(130, 210, O[1] - 4) + circle(O[0], O[1], 7, 'body') + t(O[0] - 12, O[1] + 6, 'O', 'ti', 'end')
b += f'<line x1="{O[0]}" y1="{O[1]}" x2="{O[0]}" y2="{O[1] + L1 * S}" stroke="{AMB}" stroke-width="7" stroke-linecap="round"/>'
tip = (O[0], O[1] + L1 * S)
b += circle(tip[0] - 70, tip[1], 4, 'dt2') + carrow(tip[0] - 66, tip[1], tip[0] - 14, tip[1], PINK) + ct(tip[0] - 76, tip[1] + 4, f'{vb1:.0f} m/s', PINK, 'end', 12, True)
b += dim(O[0] + 30, O[1], O[0] + 30, tip[1], f'{L1} m', lx=6)
ang = math.radians(th1)
tip2 = (O[0] + L1 * S * math.sin(ang), O[1] + L1 * S * math.cos(ang))
b += f'<line x1="{O[0]}" y1="{O[1]}" x2="{tip2[0]:.1f}" y2="{tip2[1]:.1f}" stroke="{AMB}" stroke-width="5" stroke-linecap="round" stroke-opacity="0.4"/>'
b += t(tip2[0] - 4, tip2[1] + 20, f'swings to {th1:.0f}°', 'sm', 'end')
b += t(400, 70, 'During the impact, the pin reaction acts', 'sm') + t(400, 86, 'at O: no angular impulse about O.', 'sm')
b += t(400, 116, 'H_O before = H_O after', 'ti')
b += t(400, 140, f'{mb1}({vb1:.0f})({L1}) = (I_rod + m_b L²)ω', 'sm')
b += t(400, 168, f'ω = {w1:.2f} rad/s', 'ti')
b += t(400, 198, f'KE: {T1a:.0f} J before, {T1b:.1f} J after', 'sm')
b += t(400, 216, f'({(1 - T1b / T1a) * 100:.1f}% lost in the impact)', 'sm')
fig3 = fig(3, svg(700, 240, 'A rod hanging from a pin at its top is struck at its bottom end by a horizontal bullet that embeds; the rod then swings up nearly to horizontal', b),
           'The pin can push hard during the short impact, so linear momentum is not conserved. But the pin force passes through O, so angular momentum about O is. Energy is not conserved in the impact; it is conserved again in the swing afterwards.')

# ---------- Figure 4: clutch ----------
b = t(20, 26, 'Two disks on one shaft are clutched together', 'ti')
for i, (cx, lab, w_) in enumerate(((120, 'before', None), (430, 'after', w2))):
    b += line(cx - 80, 120, cx + 130, 120, 'c2')
    b += rect(cx - 30, 60, 20, 120, 'body', 3) + rect(cx + 40, 75, 16, 90, 'body', 3)
    b += t(cx - 20, 200, 'A', 'ti', 'middle') + t(cx + 48, 190, 'B', 'ti', 'middle')
    b += t(cx + 25, 48, lab, 'sm', 'middle')
b += couple(100, 120, 30, 120, 60, PINK) + ct(60, 90, f'ω_A = {wA:.1f}', PINK, 'middle', 11, True) + t(200, 70, 'ω_B = 0', 'sm', 'start')
b += couple(410, 120, 30, 120, 60, PINK) + couple(478, 120, 26, 120, 60, PINK) + ct(444, 62, f'ω = {w2:.2f}', PINK, 'middle', 11, True)
b += carrow(270, 120, 320, 120, '#94a3b8') + t(295, 108, 'engage', 'sm', 'middle')
b += t(590, 80, f'I_A = {IA}, I_B = {IB}', 'sm')
b += t(590, 104, 'I_A ω_A = (I_A + I_B)ω', 'ti')
b += t(590, 136, f'T: {T2a:.0f} J → {T2b:.0f} J', 'sm')
b += t(590, 154, f'{(1 - T2b / T2a) * 100:.1f}% lost to heat', 'sm')
fig4 = fig(4, svg(700, 230, 'Two disks on a common shaft, one spinning and one at rest, shown before and after a clutch engages them to turn together at a lower speed', b),
           'The clutch forces are internal to the two-disk system and there is no external torque on the shaft, so the total angular momentum is conserved. Kinetic energy is not: the clutch plates slip against each other until the speeds match, and that friction turns energy into heat.')

html = f'''<h4>What this module is for</h4>
<p>Some rigid-body problems involve forces that act for a known time, or for a very short time that is hard to measure: a motor torque applied for so many seconds, a hammer blow, a bullet striking a target, a clutch engaging. Accelerations at an instant are not much help there, and the energy method fails because impacts lose energy in ways that are hard to compute. The impulse-momentum principles of Chapter 3 carry over to rigid bodies with one new quantity, the angular momentum of a spinning body, and they handle these problems directly.</p>
<p>By the end you should be able to write the linear and angular momentum of a rigid body in plane motion, apply the linear and angular impulse-momentum equations, choose a point about which an unknown impulse has no moment, and use conservation of angular momentum for impacts and clutches.</p>

<h4>1. Momentum of a rigid body</h4>
<p>The linear momentum of a rigid body is the total mass times the velocity of the mass center:</p>
<div class="lb-eq">G = m v̄</div>
<p>Its angular momentum about G, for plane motion, is the moment of inertia times the angular velocity:</p>
<div class="lb-eq">H_G = Īω</div>
<p>These can be drawn as a <b>momentum diagram</b> (Figure 1): the vector m v̄ through G and a moment Īω. About any other point P the angular momentum is the moment of that diagram: H_P = Īω + m v̄ d, with d the perpendicular distance from P to the line of m v̄. For rotation about a fixed axis O, v̄ = r̄ω and this becomes H_O = (Ī + m r̄²)ω = I_O ω.</p>
''' + fig1 + f'''

<h4>2. Impulse-momentum equations</h4>
<p>Integrating ΣF = m ā and ΣM_G = Īα over time:</p>
<div class="lb-eq">m v̄₁ + ∫ΣF dt = m v̄₂ &nbsp;&nbsp;&nbsp;&nbsp; Īω₁ + ∫ΣM_G dt = Īω₂</div>
<p>The angular equation can also be written about a fixed point O, or about the instantaneous contact point of a round body rolling on a fixed surface: H_O1 + ∫ΣM_O dt = H_O2. The most useful habit is the <b>impulse-momentum diagram</b> (Figure 2): three sketches showing the momenta at state 1, the impulses of all external forces and couples, and the momenta at state 2. Summing components and moments across the three sketches gives the equations, and choosing the moment point where an unknown force acts removes it.</p>
''' + fig2 + f'''
<p>When forces vary with time, ∫F dt is the area under the force-time curve. When a force is large and brief (an impact), its impulse is finite even though the force is unknown, and forces that stay finite (like weight) contribute negligible impulse during the impact.</p>

<h4>3. Conservation of angular momentum</h4>
<p>If the external forces have no moment about some point over an interval, the angular momentum about that point is conserved:</p>
<div class="lb-eq">H_O1 = H_O2 &nbsp;&nbsp;&nbsp; (when ∫ΣM_O dt = 0)</div>
<p>Two situations come up again and again:</p>
<ul>
<li><b>Impact on a pinned body</b> (Figure 3). The pin can supply a large impulse, so linear momentum is not conserved, but the pin force has no moment about the pin, so H about the pin is conserved. Conserve about the pin, not about G.</li>
<li><b>Bodies coupled through internal forces</b> (Figure 4). Clutches, gears on a free shaft, a person moving on a turntable: the forces between the parts are internal, so the system’s total angular momentum is conserved even though each part’s changes.</li>
</ul>
''' + fig3 + f'''
<p>In both cases kinetic energy is generally <b>not</b> conserved: impacts and slipping clutch plates turn mechanical energy into heat and deformation. Use momentum through the impact, then energy for any smooth motion afterwards.</p>
''' + fig4 + f'''

<h4>4. Common mistakes</h4>
<ul>
<li>Conserving linear momentum during an impact on a pinned body. The pin supplies an impulse; conserve angular momentum about the pin instead.</li>
<li>Taking angular momentum about G for a pinned body when the pin impulse has a moment about G.</li>
<li>Using H_P = I_P ω about a point P that is not a fixed axis (or the contact point of a rolling round body). In general H_P = Īω + m v̄ d.</li>
<li>Assuming kinetic energy is conserved in an impact or a clutch engagement.</li>
<li>Including the impulse of the weight during a very short impact (it is negligible) or leaving it out over a long time interval (it is not).</li>
<li>Mixing rev/min and rad/s in Īω.</li>
</ul>

<h4>5. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · Bullet into a hanging rod</b>A {mb1} kg bullet moving horizontally at {vb1:.0f} m/s embeds in the bottom end of a {mr1:.0f} kg, {L1} m slender rod hanging at rest from a pin at its top (Figure 3). Find the rod’s angular velocity just after impact, and how far it swings.
<p>About O, the pin impulse has no moment and the weight’s impulse is negligible during the impact. H_O before: m_b v_b L = {mb1}({vb1:.0f})({L1}) = {H1:.2f} kg·m²/s. After: (mL²/3 + m_b L²)ω = ({mr1 * L1 ** 2 / 3:.3f} + {mb1 * L1 ** 2:.4f})ω. So ω = <b>{w1:.2f} rad/s</b>. The swing afterwards conserves energy: ½({I1:.4f})({w1:.2f})² = {T1b:.2f} J = [m g(L/2) + m_b gL](1 − cos θ), so θ = <b>{th1:.0f}°</b>. Of the bullet’s {T1a:.0f} J, only {T1b:.1f} J survived the impact.</p></div>
<div class="lb-ex"><b>Example 2 · Clutch</b>Disk A (I = {IA} kg·m²) spins at {rpmA:.0f} rev/min; disk B (I = {IB} kg·m²) on the same shaft is at rest. A clutch engages them (Figure 4). Find the common speed and the energy lost.
<p>No external torque on the shaft: I_A ω_A = (I_A + I_B)ω. ω_A = {wA:.2f} rad/s, so ω = {IA}({wA:.2f})/{IA + IB:.2f} = <b>{w2:.2f} rad/s</b> ({w2 * 60 / (2 * math.pi):.0f} rev/min). Energy: {T2a:.1f} J before, {T2b:.1f} J after, so <b>{T2a - T2b:.1f} J</b> ({(1 - T2b / T2a) * 100:.1f}%) becomes heat in the clutch. The fraction lost is I_B/(I_A + I_B), whatever the speed.</p></div>
<div class="lb-ex"><b>Example 3 · A growing pull on a cord</b>A {m3:.0f} kg uniform cylinder of radius {r3} m turns on a fixed frictionless axle. A cord wrapped round it is pulled with a force F = 10t N (t in seconds), starting from rest. Find ω after {tf3:.0f} s.
<p>I = ½mr² = {I3:.2f} kg·m². Angular impulse about the axle: ∫rF dt = {r3}∫₀³ 10t dt = {r3}({imp3:.0f}) = {r3 * imp3:.1f} N·m·s. So {I3:.2f}ω = {r3 * imp3:.1f}, ω = <b>{w3:.1f} rad/s</b>. The axle reaction has no moment about the axle and needs no attention.</p></div>
<div class="lb-ex"><b>Example 4 · Time for a rolling cylinder to reach a speed</b>A uniform cylinder starts from rest and rolls without slipping down a {math.degrees(th4):.0f}° incline. How long until its center moves at {v4:.0f} m/s?
<p>Take angular impulse about the contact point C (a round body on a fixed surface): N and friction act at C and drop out. The weight’s moment about C is mg r sin θ. H_C = I_C ω = (3/2)mr²(v/r) = 1.5 m r v. So mg r sin θ · t = 1.5 m r v, t = 1.5v/(g sin θ) = <b>{t4:.2f} s</b>, with no need to find the friction. (Check: ā = {g * math.sin(th4) / 1.5:.2f} m/s², and {v4:.0f}/{g * math.sin(th4) / 1.5:.2f} = {v4 / (g * math.sin(th4) / 1.5):.2f} s.)</p></div>
<div class="lb-ex"><b>Example 5 · Spinning skater</b>A skater spins at {f5} rev/s with arms out (I = {Ia5} kg·m²) and pulls them in (I = {Ib5} kg·m²). Find the new spin rate and the change in kinetic energy.
<p>Ice friction gives a negligible moment about the vertical axis, so H is conserved: {Ia5}({f5}) = {Ib5}f, f = <b>{fb5:.2f} rev/s</b>. T rises from {Ta5:.0f} J to {Tb5:.0f} J: the extra <b>{Tb5 - Ta5:.0f} J</b> is work done by the skater’s muscles pulling the arms inward.</p></div>

<h4>6. Check yourself</h4>
<ul>
<li>Why is angular momentum about the pin conserved when a bullet hits a pinned rod, but linear momentum is not?</li>
<li>In Example 1, where should the bullet hit for the pin to feel no horizontal impulse? (Compare the center of percussion, Art. 6/4.)</li>
<li>Two identical disks are clutched together, one initially at rest. What fraction of the energy is lost?</li>
<li>When may you write H_P = I_P ω, and when must you use Īω + m v̄ d?</li>
<li>The skater’s energy increased with no external work. Where did it come from?</li>
</ul>

<h4>Summary</h4>
<p>A rigid body in plane motion has linear momentum m v̄ and angular momentum H_G = Īω (H_P = Īω + m v̄ d about any point; H_O = I_O ω about a fixed axis). Impulse-momentum: m v̄₁ + ∫ΣF dt = m v̄₂ and H₁ + ∫ΣM dt = H₂ about G, a fixed point, or the contact point of a rolling round body. Draw impulse-momentum diagrams and take moments where unknown impulses act. When the external angular impulse about a point is zero, H about it is conserved: impacts on pinned bodies (conserve about the pin), clutches, turntables. Kinetic energy is lost in impacts and slipping, so switch to energy only after the impact.</p>
'''
finish('dyrbi', html)
