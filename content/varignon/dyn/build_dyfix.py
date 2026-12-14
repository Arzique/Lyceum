# builds dyfix.html: full chapter notes for Varignon Dynamics, Art. 6/4 (fixed-axis rotation). Run from this folder.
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
mr, L = 6.0, 1.5
rb = L / 2
IO = mr * L ** 2 / 3
al1 = mr * g * rb / IO
at1 = rb * al1
Oy1 = mr * g - mr * at1
# Example 2: rod reaches vertical
w2sq = mr * g * rb * 2 / IO
Oy2 = mr * g + mr * rb * w2sq
# Example 3: pulley
mp, rp, mb = 8.0, 0.15, 5.0
Ip = 0.5 * mp * rp ** 2
a3 = mb * g / (mb + Ip / rp ** 2)
T3 = mb * (g - a3)
al3 = a3 / rp
Oy3 = mp * g + T3
# Example 4: flywheel brake
I4, rpm4, N4, mu4, R4 = 10.88, 300.0, 200.0, 0.4, 0.50
w04 = rpm4 * 2 * math.pi / 60
M4 = mu4 * N4 * R4
al4 = M4 / I4
t4 = w04 / al4
th4 = w04 ** 2 / (2 * al4)
# Example 5: center of percussion
P5 = 100.0
q5 = (L ** 2 / 3) / rb
al5 = P5 * q5 / IO
at5 = rb * al5
Ot5 = mr * at5 - P5

# ---------- Figure 1: FBD = KD for fixed-axis rotation ----------
b = t(20, 26, 'Rotation about a fixed axis O: the kinetic diagram', 'ti')
O = (130, 120); ang = math.radians(-25); rpx = 120
G = (O[0] + rpx * math.cos(ang), O[1] - rpx * math.sin(ang))
ux, uy = (G[0] - O[0]) / rpx, (G[1] - O[1]) / rpx
b += path(f'M {O[0] - 26} {O[1] - 10} L {O[0] + 10} {O[1] - 28} L {G[0] + 46} {G[1] - 4} L {G[0] + 30} {G[1] + 36} L {O[0] - 14} {O[1] + 26} Z', 'fl')
b += circle(O[0], O[1], 7, 'body') + circle(O[0], O[1], 2, 'dt') + t(O[0] - 12, O[1] - 10, 'O', 'ti', 'end')
b += circle(G[0], G[1], 5, 'dt2') + t(G[0] + 8, G[1] - 8, 'G', 'ti')
b += col(O[0], O[1], G[0], G[1], '#64748b', 1, '4 3') + t((O[0] + G[0]) / 2 + 2, (O[1] + G[1]) / 2 - 6, 'r̄', 'ti')
# kinetic vectors at G
nE = (G[0] - 70 * ux, G[1] - 70 * uy)
tE = (G[0] - 60 * uy, G[1] + 60 * ux)
b += carrow(G[0], G[1], nE[0], nE[1], PINK) + ct(nE[0] + 6, nE[1] + 26, 'm r̄ω²', PINK, 'start', 12, True)
b += carrow(G[0], G[1], tE[0], tE[1], TEAL) + ct(tE[0] + 8, tE[1] + 4, 'm r̄α', TEAL, 'start', 12, True)
b += couple(G[0], G[1], 26, 300, 60, VIO) + ct(G[0] + 34, G[1] - 22, 'Īα', VIO, 'start', 12, True)
b += couple(O[0], O[1], 34, 140, 220, '#94a3b8') + t(O[0] - 34, O[1] + 46, 'ω, α', 'sm', 'end')
b += t(400, 70, 'Mass center on a circle about O:', 'sm')
b += t(400, 92, 'ā_n = r̄ω² (toward O), ā_t = r̄α', 'sm')
b += t(400, 128, 'ΣF_n = m r̄ω²   ΣF_t = m r̄α', 'ti')
b += t(400, 156, 'ΣM_O = Īα + m r̄α · r̄ = I_O α', 'ti')
b += t(400, 190, 'm r̄ω² passes through O, so it has', 'sm') + t(400, 206, 'no moment about O.', 'sm')
fig1 = fig(1, svg(700, 240, 'A body pinned at a fixed point O with mass center G at distance r-bar; the kinetic diagram shows m r-bar omega squared toward O, m r-bar alpha perpendicular to OG, and the couple I-bar alpha', b),
           'G moves on a circle of radius r̄ about O, so m ā splits into m r̄ω² along GO and m r̄α across it. About O, the normal part has no moment and the tangential part adds m r̄² α to Īα. That is why moments about the pin give I_O α.')

# ---------- Figure 2: released rod ----------
b = t(20, 26, f'A {L} m, {mr:.0f} kg rod released from rest in the horizontal position', 'ti')
S2 = 170; O2 = (90, 110)
E2 = (O2[0] + L * S2 / 1.5 * 1.5 * 0 + 255, O2[1])
b += f'<line x1="{O2[0]}" y1="{O2[1]}" x2="{E2[0]}" y2="{E2[1]}" stroke="{AMB}" stroke-width="7" stroke-linecap="round"/>'
b += circle(O2[0], O2[1], 7, 'body') + circle(O2[0], O2[1], 2, 'dt') + t(O2[0] - 10, O2[1] - 10, 'O', 'ti', 'end')
b += path(f'M {O2[0] - 14} {O2[1] + 24} L {O2[0]} {O2[1] + 6} L {O2[0] + 14} {O2[1] + 24} Z', 'fl') + ground(O2[0] - 22, O2[0] + 22, O2[1] + 24)
Gx = (O2[0] + E2[0]) / 2
b += circle(Gx, O2[1], 5, 'dt2') + t(Gx - 4, O2[1] - 12, 'G', 'ti', 'end')
b += carrow(Gx, O2[1], Gx, O2[1] + 60, '#94a3b8') + t(Gx + 6, O2[1] + 62, 'mg', 'sm')
b += carrow(O2[0] + 22, O2[1] + 70, O2[0] + 22, O2[1] + 12, AMB) + ct(O2[0] + 28, O2[1] + 66, 'O_y', AMB, 'start', 12, True)
b += carrow(Gx + 50, O2[1] + 4, Gx + 50, O2[1] + 4 + at1 * 7, TEAL) + ct(Gx + 56, O2[1] + 4 + at1 * 7, f'ā_t = {at1:.2f} m/s²', TEAL, 'start', 11, True)
b += t(O2[0], 210, 'At release ω = 0, so the only reaction is O_y (no normal acceleration).', 'sm')
b += t(430, 70, f'I_O = mL²/3 = {IO:.2f} kg·m²', 'sm')
b += t(430, 98, f'ΣM_O: mg(L/2) = I_O α', 'ti')
b += t(430, 122, f'α = 3g/(2L) = {al1:.2f} rad/s²', 'ti')
b += t(430, 152, f'ΣF_t: mg − O_y = m ā_t', 'ti')
b += t(430, 176, f'O_y = {Oy1:.1f} N  (= mg/4)', 'ti')
fig2 = fig(2, svg(700, 230, 'A rod pinned at its left end and released from rest horizontally, with its weight at the middle and an upward pin reaction', b),
           'Moments about the pin give α without involving the reaction. The force equation then gives the reaction, which drops to a quarter of the weight at the moment of release because the rod’s mass center is accelerating downward.')
b = None

# ---------- Figure 3: pulley with a hanging block ----------
b = t(20, 26, 'A pulley with mass and a hanging block: two free-body diagrams', 'ti')
P = (140, 100); R = 50
b += ceiling(100, 180, 40) + line(P[0], 40, P[0], P[1], 'c2')
b += circle(P[0], P[1], R, 'body') + circle(P[0], P[1], 4, 'dt')
b += rope((P[0] + R, P[1]), (P[0] + R, 170))
b += block(P[0] + R - 22, 170, 44, 40, 'm')
b += couple(P[0], P[1], R - 16, 120, 30, VIO) + ct(P[0] - 24, P[1] - 12, 'α', VIO, 'middle', 12, True)
b += carrow(P[0] + R + 32, 178, P[0] + R + 32, 214, PINK) + ct(P[0] + R + 38, 206, 'a', PINK, 'start', 12, True)
b += t(P[0], 236, 'a = rα', 'sm', 'middle')
# FBD of pulley
Q = (380, 110)
b += circle(Q[0], Q[1], R, 'body') + circle(Q[0], Q[1], 4, 'dt')
b += carrow(Q[0] + R, Q[1], Q[0] + R, Q[1] + 60, AMB) + ct(Q[0] + R + 6, Q[1] + 56, 'T', AMB, 'start', 12, True)
b += carrow(Q[0] + 4, Q[1] - 4, Q[0] + 4, Q[1] - 74, '#94a3b8') + t(Q[0] + 10, Q[1] - 62, 'O_y', 'sm')
b += carrow(Q[0] - 4, Q[1], Q[0] - 4, Q[1] + 50, '#94a3b8') + t(Q[0] - 12, Q[1] + 52, 'm_p g', 'sm', 'end')
b += t(Q[0], 232, 'pulley: T r = I_O α', 'ti', 'middle')
# FBD of block
Bk = (590, 120)
b += block(Bk[0] - 22, Bk[1] - 20, 44, 40, 'm')
b += carrow(Bk[0], Bk[1] - 20, Bk[0], Bk[1] - 70, AMB) + ct(Bk[0] + 6, Bk[1] - 60, 'T', AMB, 'start', 12, True)
b += carrow(Bk[0], Bk[1] + 20, Bk[0], Bk[1] + 70, '#94a3b8') + t(Bk[0] + 6, Bk[1] + 66, 'mg', 'sm')
b += t(Bk[0], 232, 'block: mg − T = ma', 'ti', 'middle')
fig3 = fig(3, svg(700, 250, 'A pulley of radius r with a block hanging from a cord, and separate free-body diagrams of the pulley and the block', b),
           'Separate the pulley and the block. The pulley rotates about its fixed axle, the block translates, and the cord ties them together through a = rα. Three equations, three unknowns: a, α and T.')

# ---------- Figure 4: center of percussion ----------
b = t(20, 26, 'Center of percussion: where a blow causes no reaction at the pin', 'ti')
O4 = (170, 50); S4 = 120
b += ceiling(130, 210, O4[1] - 4)
b += f'<line x1="{O4[0]}" y1="{O4[1]}" x2="{O4[0]}" y2="{O4[1] + L * S4}" stroke="{AMB}" stroke-width="7" stroke-linecap="round"/>'
b += circle(O4[0], O4[1], 7, 'body') + circle(O4[0], O4[1], 2, 'dt') + t(O4[0] - 12, O4[1] + 6, 'O', 'ti', 'end')
Gy = O4[1] + rb * S4; Qy = O4[1] + q5 * S4
b += circle(O4[0], Gy, 5, 'dt2') + t(O4[0] + 10, Gy + 4, 'G', 'ti')
b += carrow(O4[0] - 80, Qy, O4[0] - 6, Qy, PINK) + ct(O4[0] - 84, Qy + 4, 'P', PINK, 'end', 13, True)
b += dim(O4[0] + 40, O4[1], O4[0] + 40, Gy, f'r̄ = {rb} m', lx=6)
b += dim(O4[0] + 110, O4[1], O4[0] + 110, Qy, f'q = {q5:.2f} m', lx=6)
b += t(380, 80, 'For a blow at distance q from O:', 'sm')
b += t(380, 104, 'ΣM_O: P q = I_O α', 'ti')
b += t(380, 128, 'ΣF_t: P + O_t = m r̄α', 'ti')
b += t(380, 158, 'O_t = 0 when q = I_O/(m r̄) = k_O²/r̄', 'ti')
b += t(380, 190, f'Uniform rod about an end: q = 2L/3 = {q5:.2f} m', 'sm')
b += t(380, 210, 'This is the "sweet spot" of a bat or hammer.', 'sm')
fig4 = fig(4, svg(700, 240, 'A rod hanging from a pin and struck horizontally at the center of percussion, two thirds of its length below the pin', b),
           'A blow below G spins the rod as well as pushing it. At one particular distance q the rotation exactly matches the push, so the point O would move on its own as it should and the pin feels nothing. Hit above or below that point and the pin (or your hands) takes a jolt.')

html = f'''<h4>What this module is for</h4>
<p>Wheels, rotors, flywheels, pulleys, doors, pendulums and crank arms all turn about an axis fixed in space. Fixed-axis rotation is the most common rigid-body motion in machines, and it is where ΣM = Iα becomes a practical tool: how long a flywheel takes to stop, how fast a hoist drum lowers a load, what force a pivot must carry while a part swings. This module applies the general equations of Art. 6/2 to this case.</p>
<p>By the end you should be able to write the equations of motion for a body rotating about a fixed axis, use ΣM_O = I_O α to find α without the pin reactions, then find the reactions, and handle pulleys with hanging masses and the center of percussion.</p>

<h4>1. Kinematics and the kinetic diagram</h4>
<p>Every point of the body moves on a circle about the fixed axis O. In particular the mass center G, at distance r̄ from O, has (Art. 5/2)</p>
<div class="lb-eq">ā_n = r̄ω² (from G toward O) &nbsp;&nbsp;&nbsp; ā_t = r̄α (perpendicular to OG)</div>
<p>So the kinetic diagram has three items: m r̄ω² along GO, m r̄α across it, and the couple Īα (Figure 1). The force equations, written in normal and tangential directions, are</p>
<div class="lb-eq">ΣF_n = m r̄ω² &nbsp;&nbsp;&nbsp; ΣF_t = m r̄α</div>
''' + fig1 + f'''

<h4>2. Moments about the fixed axis</h4>
<p>Take moments about O. The normal item m r̄ω² passes through O and has no moment; the tangential item m r̄α has moment arm r̄. So</p>
<div class="lb-eq">ΣM_O = Īα + m r̄²α = (Ī + m r̄²)α = I_O α</div>
<p>using the parallel-axis theorem. This is the main equation of fixed-axis rotation. Because the pin reactions pass through O, they do not appear: one equation gives α directly from the applied forces. The two force equations then give the pin reactions, which are needed for bearing design.</p>
<p>Two special cases:</p>
<ul>
<li><b>Rotation about G</b> (a balanced rotor, r̄ = 0): ā = 0, so ΣF = 0 and ΣM_G = Īα. The bearings carry only the weight and any applied forces.</li>
<li><b>Released from rest</b>: ω = 0 at that instant, so there is no normal term (Figure 2), and the reaction can be much less than the weight.</li>
</ul>
''' + fig2 + f'''

<h4>3. Pulleys, drums and hanging loads</h4>
<p>A pulley or hoist drum with mass connects a rotating body to a translating one (Figure 3). Draw separate free-body diagrams:</p>
<ul>
<li><b>Pulley</b> (fixed axis): ΣM_O = I_O α, with the cord tensions as the moment-producing forces.</li>
<li><b>Block</b> (translation): ΣF = ma along the cord.</li>
<li><b>Kinematics</b>: if the cord does not slip, a = rα.</li>
</ul>
<p>For a single block on a pulley, these give a = mg/(m + I_O/r²). The pulley’s inertia acts like an extra mass I_O/r² that the weight must also accelerate. If the pulley were massless, a would be g, and the tension zero; with mass, the tension is less than the weight.</p>
''' + fig3 + f'''

<h4>4. Center of percussion</h4>
<p>Strike a body that is free to turn about O with a force P at a distance q from O (Figure 4). Moments about O give Pq = I_O α. The tangential force equation gives P + O_t = m r̄α, so the pin reaction is</p>
<div class="lb-eq">O_t = m r̄α − P = P (m r̄ q / I_O − 1)</div>
<p>which is zero when q = I_O/(m r̄) = k_O²/r̄. That point is the <b>center of percussion</b>. A bat struck there does not sting the hands; a door stop placed there does not load the hinges. For a uniform rod pivoted at its end, q = (L²/3)/(L/2) = 2L/3.</p>
''' + fig4 + f'''

<h4>5. Common mistakes</h4>
<ul>
<li>Using Ī instead of I_O when taking moments about the pin. About O, either use I_O α, or Īα plus the moment of m r̄α.</li>
<li>Assuming the pin reaction equals the weight while the body is accelerating.</li>
<li>Using the same tension on both sides of a pulley that has mass. The difference is what accelerates it.</li>
<li>Forgetting the normal term m r̄ω² once the body is moving; it can make the reaction much larger than the weight.</li>
<li>Mixing rev/min with rad/s. Convert: rad/s = rev/min × 2π/60.</li>
<li>Writing a = rα with r the wrong radius (use the radius where the cord leaves the drum).</li>
</ul>

<h4>6. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · Rod released from horizontal</b>A uniform slender rod of mass {mr:.0f} kg and length {L} m is pinned at one end and released from rest in the horizontal position. Find its initial angular acceleration and the pin reaction (Figure 2).
<p>I_O = mL²/3 = {IO:.2f} kg·m². ΣM_O = I_O α: {mr:.0f}({g})({rb}) = {IO:.2f}α, so α = <b>{al1:.2f} rad/s²</b>. Then ā_t = r̄α = {at1:.2f} m/s², downward. ΣF_t (down positive): mg − O_y = m ā_t, so O_y = {mr * g:.2f} − {mr * at1:.2f} = <b>{Oy1:.1f} N</b>, a quarter of the weight. With ω = 0 there is no horizontal reaction.</p></div>
<div class="lb-ex"><b>Example 2 · The same rod passing the vertical</b>Find the pin reaction when the rod in Example 1 swings through the vertical position.
<p>Energy (Art. 6/6) gives the speed: mg(L/2) = ½I_O ω², so ω² = {w2sq:.2f} rad²/s² (ω = {math.sqrt(w2sq):.2f} rad/s). In the vertical position the weight passes through O, so α = 0 and ā_t = 0. ΣF_n (up, toward O): O_y − mg = m r̄ω², so O_y = {mr * g:.2f} + {mr:.0f}({rb})({w2sq:.2f}) = <b>{Oy2:.1f} N</b>: two and a half times the weight.</p></div>
<div class="lb-ex"><b>Example 3 · Pulley and block</b>A {mb:.0f} kg block hangs from a light cord wrapped round a pulley, a uniform {mp:.0f} kg disk of radius {rp} m on a frictionless axle (Figure 3). Find the block’s acceleration, the tension and the axle reaction.
<p>I_O = ½({mp:.0f})({rp}²) = {Ip:.3f} kg·m². Pulley: T({rp}) = {Ip:.3f}α. Block: {mb:.0f}({g}) − T = {mb:.0f}a. With a = {rp}α: a = mg/(m + I_O/r²) = {mb * g:.2f}/({mb:.0f} + {Ip / rp ** 2:.1f}) = <b>{a3:.2f} m/s²</b>. T = {mb:.0f}({g} − {a3:.2f}) = <b>{T3:.1f} N</b>; α = {al3:.1f} rad/s². The pulley does not translate, so the axle pushes up with O_y = m_p g + T = <b>{Oy3:.1f} N</b>.</p></div>
<div class="lb-ex"><b>Example 4 · Braking a flywheel</b>A flywheel with I = {I4} kg·m² spins at {rpm4:.0f} rev/min. A brake shoe is pressed against its rim (radius {R4} m) with a normal force of {N4:.0f} N, μ_k = {mu4}. How long does it take to stop, and how many turns does it make?
<p>Friction force μN = {mu4 * N4:.0f} N, torque M = {mu4 * N4:.0f}({R4}) = {M4:.0f} N·m. α = M/I = {al4:.3f} rad/s² (slowing). ω₀ = {rpm4:.0f}(2π/60) = {w04:.2f} rad/s. Time t = ω₀/α = <b>{t4:.2f} s</b>. Angle θ = ω₀²/(2α) = {th4:.1f} rad = <b>{th4 / (2 * math.pi):.1f} revolutions</b>.</p></div>
<div class="lb-ex"><b>Example 5 · Striking a hanging rod</b>The rod of Example 1 hangs at rest from its pin. A horizontal force of {P5:.0f} N is applied briefly at the point {q5:.2f} m below the pin (Figure 4). Find α and the horizontal pin reaction during the blow.
<p>ΣM_O: {P5:.0f}({q5:.2f}) = {IO:.2f}α, α = <b>{al5:.2f} rad/s²</b>. ā_t = r̄α = {at5:.2f} m/s². ΣF_t: {P5:.0f} + O_t = {mr:.0f}({at5:.2f}) = {mr * at5:.1f}, so O_t = <b>{abs(Ot5):.1f} N</b>. The blow is at the center of percussion q = 2L/3 = {q5:.2f} m, so the pin feels no horizontal force.</p></div>

<h4>7. Check yourself</h4>
<ul>
<li>Why don’t the pin reactions appear in ΣM_O = I_O α?</li>
<li>A pendulum is released from rest. Is the pin reaction at that instant more or less than the weight? What about at the bottom of the swing?</li>
<li>In Example 3, what would the acceleration be if the pulley were a thin ring of the same mass and radius?</li>
<li>Where is the center of percussion of a door hinged along one edge, if the door is struck at mid-height?</li>
<li>Why do balanced rotors put no extra load on their bearings, however fast they spin up?</li>
</ul>

<h4>Summary</h4>
<p>For a body rotating about a fixed axis O with its mass center at r̄: ā_n = r̄ω² toward O and ā_t = r̄α, so ΣF_n = m r̄ω² and ΣF_t = m r̄α give the pin reactions, and ΣM_O = I_O α (I_O = Ī + m r̄²) gives α without them. For rotation about G, ΣF = 0 and ΣM_G = Īα. A pulley with a hanging mass needs separate diagrams and a = rα, giving a = mg/(m + I_O/r²). A blow at the center of percussion, q = k_O²/r̄ from O, produces no tangential reaction at the pin.</p>
'''
finish('dyfix', html)
