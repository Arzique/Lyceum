# builds dysys.html: full chapter notes for Varignon Dynamics, Arts. 4/1 to 4/5 (kinetics of systems of particles). Run from this folder.
import math
from figs import *

g = 9.81
# ---------- Figure 1: system with internal and external forces ----------
b = t(20, 26, 'A system of particles: only external forces move the mass center', 'ti')
P = [(120, 170, 2.0), (230, 90, 1.0), (300, 190, 3.0)]
M = sum(p[2] for p in P); Gx = sum(p[0] * p[2] for p in P) / M; Gy = sum(p[1] * p[2] for p in P) / M
b += '<ellipse cx="215" cy="150" rx="150" ry="100" fill="none" stroke="#a78bfa" stroke-dasharray="6 4" stroke-width="1.4"/>' + ct(80, 62, 'system boundary', VIO, 'start', 11)
for i, (x, y, m) in enumerate(P):
    b += circle(x, y, 6 + 3 * m, 'body') + t(x, y + 4, 'm' + '₁₂₃'[i], 'sm', 'middle')
# internal pairs
def pair(a, c, col_):
    ax_, ay_ = a[0], a[1]; cx_, cy_ = c[0], c[1]
    dx, dy = cx_ - ax_, cy_ - ay_; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L
    ra = 6 + 3 * a[2]; rc = 6 + 3 * c[2]
    return carrow(ax_ + ux * ra, ay_ + uy * ra, ax_ + ux * (ra + 28), ay_ + uy * (ra + 28), col_, 1.6, 6) + carrow(cx_ - ux * rc, cy_ - uy * rc, cx_ - ux * (rc + 28), cy_ - uy * (rc + 28), col_, 1.6, 6)
b += pair(P[0], P[1], '#94a3b8') + pair(P[1], P[2], '#94a3b8') + pair(P[0], P[2], '#94a3b8')
b += ct(215, 236, 'internal forces: equal and opposite pairs', '#94a3b8', 'middle', 10)
b += carrow(P[1][0] + 8, P[1][1] - 8, P[1][0] + 40, P[1][1] - 44, AMB) + ct(P[1][0] + 44, P[1][1] - 40, 'F₂', AMB, 'start', 12, True)
b += carrow(P[2][0] + 16, P[2][1], P[2][0] + 76, P[2][1] + 10, AMB) + ct(P[2][0] + 80, P[2][1] + 14, 'F₃', AMB, 'start', 12, True)
b += carrow(P[0][0] - 14, P[0][1], P[0][0] - 64, P[0][1] + 30, AMB) + ct(P[0][0] - 68, P[0][1] + 44, 'F₁', AMB, 'end', 12, True)
b += '<circle cx="%.1f" cy="%.1f" r="7" fill="none" stroke="#f472b6" stroke-width="2"/>' % (Gx, Gy) + line(Gx - 7, Gy, Gx + 7, Gy, 'c3') + line(Gx, Gy - 7, Gx, Gy + 7, 'c3') + ct(Gx + 10, Gy - 8, 'G', PINK, 'start', 13, True)
b += t(440, 90, 'm r̄ = Σ mᵢ rᵢ', 'ti') + t(440, 116, 'ΣF_external = m ā', 'ti')
b += t(440, 146, 'The internal forces cancel', 'sm') + t(440, 162, 'in pairs, so the mass center', 'sm') + t(440, 178, 'moves as if it were a single', 'sm') + t(440, 194, 'particle of mass m carrying', 'sm') + t(440, 210, 'all the external forces.', 'sm')
fig1 = fig(1, svg(700, 255, 'Three particles inside a system boundary, with internal forces drawn as equal and opposite pairs, external forces in amber, and the mass center G', b),
           'Draw a boundary around the particles you want to study. Forces between particles inside it come in equal and opposite pairs (Newton’s third law) and cancel when summed. What is left, the external forces, decides the acceleration of the mass center G.')

# ---------- Figure 2: firework bursts at top of flight ----------
b = t(20, 26, 'A firework bursts: the mass center keeps its parabola', 'ti')
v0x, h0 = 20.0, 80.0
X = lambda x: 60 + x * 4.2
Y = lambda y: 240 - y * 2.1
pre = [(X(-30 + i), Y(h0 - 0.5 * g * ((30 - i) / v0x) ** 2)) for i in range(0, 31)]
b += poly(pre, 'c1') + ground(40, 660, 240)
tf = math.sqrt(2 * h0 / g)
G_path = [(X(v0x * tt), Y(h0 - 0.5 * g * tt * tt)) for tt in [tf * i / 40 for i in range(41)]]
b += poly(G_path, 'c3').replace('<polyline', '<polyline stroke-dasharray="6 4"')
# piece 1: 1 kg straight down at 10 m/s
t1 = (-10 + math.sqrt(100 + 2 * g * h0)) / g
b += poly([(X(0), Y(h0 - 10 * tt - 0.5 * g * tt * tt)) for tt in [t1 * i / 30 for i in range(31)]], 'c2')
# piece 2: 2 kg (30, +5)
t2 = (5 + math.sqrt(25 + 2 * g * h0)) / g
b += poly([(X(30 * tt), Y(h0 + 5 * tt - 0.5 * g * tt * tt)) for tt in [t2 * i / 40 for i in range(41)]], 'c2')
b += circle(X(0), Y(h0), 6, 'dt2') + t(X(0) + 8, Y(h0) - 10, 'bursts at the top: 3 kg at 20 m/s', 'sm')
b += t(X(0) - 6, Y(30), '1 kg', 'sm', 'end') + t(X(30 * t2 * 0.8), Y(h0 + 5 * t2 * 0.8 - 0.5 * g * (t2 * 0.8) ** 2) - 10, '2 kg', 'sm')
b += ct(X(v0x * tf * 0.55) - 4, Y(h0 - 0.5 * g * (tf * 0.55) ** 2) + 18, 'G (until a piece lands)', PINK, 'end', 11)
fig2 = fig(2, svg(700, 260, 'A firework moving horizontally at the top of its flight bursts into two pieces; the dashed path of their mass center continues the original parabola', b),
           'The explosion forces are internal. Until a piece hits the ground, the only external force is gravity, so the mass center of the pieces follows exactly the parabola the unburst firework would have followed. Once a piece lands, the ground adds an external force and that is no longer true.')

# ---------- Figure 3: kinetic energy split ----------
b = t(20, 26, 'Kinetic energy = motion of G + motion relative to G', 'ti')
C = (200, 140); ang = math.radians(25); L = 80
A_ = (C[0] - L * math.cos(ang), C[1] + L * math.sin(ang)); B_ = (C[0] + L * math.cos(ang), C[1] - L * math.sin(ang))
b += line(A_[0], A_[1], B_[0], B_[1], 'ax') + circle(A_[0], A_[1], 12, 'body') + circle(B_[0], B_[1], 12, 'body')
b += '<circle cx="%d" cy="%d" r="6" fill="none" stroke="#f472b6" stroke-width="2"/>' % C + ct(C[0] + 4, C[1] + 22, 'G', PINK, 'start', 12, True)
b += carrow(C[0], C[1], C[0] + 80, C[1], PINK) + ct(C[0] + 84, C[1] + 4, 'v̄', PINK, 'start', 13, True)
px, py = math.sin(ang), math.cos(ang)
b += carrow(B_[0], B_[1], B_[0] - 50 * px, B_[1] - 50 * py, SKY) + ct(B_[0] - 54 * px - 4, B_[1] - 54 * py, 'ρ′', SKY, 'end', 13, True)
b += carrow(A_[0], A_[1], A_[0] + 50 * px, A_[1] + 50 * py, SKY) + ct(A_[0] + 54 * px + 4, A_[1] + 54 * py + 10, 'ρ′', SKY, 'start', 13, True)
b += t(400, 70, 'ρ′ᵢ = dρᵢ/dt (velocity relative to G)', 'sm') + t(400, 94, 'vᵢ = v̄ + ρ′ᵢ', 'ti')
b += t(400, 118, 'T = ½m v̄² + Σ ½mᵢ|ρ′ᵢ|²', 'ti')
b += t(400, 144, 'first term: the whole mass moving', 'sm') + t(400, 160, 'with G; second: the motion of the', 'sm') + t(400, 176, 'parts relative to G (here, spin).', 'sm')
b += t(400, 204, 'The cross term vanishes because', 'sm') + t(400, 220, 'Σ mᵢρᵢ = 0 about the mass center.', 'sm')
fig3 = fig(3, svg(680, 250, 'A dumbbell of two equal masses moving to the right while spinning about its mass center, with the velocity of G and the velocities of the masses relative to G', b),
           'Each particle’s velocity is the velocity of the mass center plus its velocity relative to G. Squaring and adding, the mixed terms cancel by the definition of G, leaving two clean parts: the kinetic energy of the whole mass moving with G, and the kinetic energy of the motion about G. Rigid bodies (Chapter 6) use exactly this split.')

# ---------- Figure 4: person walking on a boat ----------
b = t(20, 26, 'Walking on a boat: the mass center stays put', 'ti')
def boat(x0, y0, lab):
    s = polygon([(x0, y0), (x0 + 260, y0), (x0 + 240, y0 + 36), (x0 + 20, y0 + 36)], 'body')
    return s + t(x0 + 130, y0 + 24, lab, 'sm', 'middle')
def person(x, y):
    return circle(x, y - 40, 7, 'dt') + line(x, y - 33, x, y - 12, 'c1') + line(x, y - 12, x - 6, y, 'c1') + line(x, y - 12, x + 6, y, 'c1') + line(x - 8, y - 26, x + 8, y - 26, 'c1')
b += '<rect x="20" y="122" width="660" height="2" fill="#38bdf8" opacity=".5"/>' + '<rect x="20" y="232" width="660" height="2" fill="#38bdf8" opacity=".5"/>'
S = 40
x0 = 200; b += boat(x0, 100, 'before') + person(x0 + 30, 100) + line(130, 80, 130, 240, 'ax', '3 3') + t(126, 76, 'dock mark', 'sm', 'end')
dx_b = 80 * 4 / 280
x1 = x0 - dx_b * S; b += boat(x1, 210, 'after') + person(x1 + 30 + 4 * S, 210)
b += dim(x0 + 30, 50, x1 + 30 + 4 * S, 50, '%.2f m (person, relative to the dock)' % (4 - dx_b), PINK, ly=-6, anchor='middle')
b += dim(x1, 258, x0, 258, '%.2f m (boat)' % dx_b, SKY, ly=16, anchor='middle')
b += t(520, 160, '80 kg person walks 4.0 m', 'sm') + t(520, 176, 'along a 200 kg boat', 'sm') + t(520, 200, 'No horizontal external force:', 'sm') + t(520, 216, 'G does not move.', 'sm')
fig4 = fig(4, svg(700, 280, 'A person walks from the back to the front of a boat; the boat slides backward so that the mass center of person and boat stays in place', b),
           'With no horizontal external force (still water, no drag while moving slowly), the horizontal momentum of person plus boat stays zero and their mass center cannot move. The person moves forward relative to the dock less than the 4 m walked along the boat; the boat makes up the rest by sliding back.')

# ---------- numbers ----------
v_sh = (12 * 200 - 4 * 300) / 8; dT_sh = 0.5 * 4 * 300 ** 2 + 0.5 * 8 * v_sh ** 2 - 0.5 * 12 * 200 ** 2
abar = (10 / 6, -4 / 6)

html = f'''<h4>What this module is for</h4>
<p>Chapter 3 applied Newton’s laws to one particle at a time. Real machines and vehicles are made of many parts that push and pull on each other: the pieces of a shell after it bursts, the people and the hull of a boat, the links of a mechanism, the molecules of a gas. This chapter shows that the same laws, summed over every particle, give simple results for the group as a whole: the mass center moves as if all the external force acted on a single particle there, and the work-energy and impulse-momentum principles carry over with a little extra bookkeeping. These results are the foundation for rigid-body kinetics (Chapter 6), which is just the special case of particles held at fixed distances.</p>
<p>By the end you should be able to locate and track the mass center, apply ΣF = mā to a system, write work-energy for a system including internal work, use linear and angular momentum for systems, and decide when each is conserved.</p>

<h4>1. The generalized second law</h4>
<p>Consider n particles with masses mᵢ at positions rᵢ, total mass m. The <b>mass center</b> G is at</p>
<div class="lb-eq">m r̄ = Σ mᵢ rᵢ</div>
<p>Write ΣF = ma for each particle. The forces on particle i are the external forces Fᵢ and the internal forces from every other particle. Adding all the equations, each internal force fᵢⱼ cancels against its reaction fⱼᵢ, and Σmᵢaᵢ = m ā by differentiating the mass-center definition twice. The result:</p>
<div class="lb-eq">ΣF = m ā &nbsp;&nbsp;&nbsp;&nbsp; (external forces only)</div>
''' + fig1 + f'''
<p>This is remarkable: however complicated the internal motion, the mass center moves exactly as a single particle of mass m acted on by the resultant external force. A diver tumbling through the air, a cat twisting as it falls, a shell bursting into fragments: in each case G follows the path set by gravity alone (Figure 2). The equation says nothing about how the parts move relative to G; that needs more information.</p>
''' + fig2 + f'''

<h4>2. Work-energy for a system</h4>
<p>Write T₁ + U₁₋₂ = T₂ for each particle and add. The kinetic energy of the system is the sum of the particles’ kinetic energies. The work now includes internal forces as well as external ones. Internal forces cancel in the momentum sum, but not necessarily in the work sum, because the two particles of a pair can move different distances. For rigid connections (a rod, an inextensible taut cable, smooth pins) the internal work is zero. For deformable connections it is not: a spring between two particles stores energy (include it as V_e), and friction between sliding parts dissipates it (include it in U′). The system form is</p>
<div class="lb-eq">T₁ + V₁ + U′₁₋₂ = T₂ + V₂</div>
<p>with T, V and U′ all summed over the system. A useful split of the kinetic energy (Figure 3) separates the motion of the mass center from the motion relative to it:</p>
<div class="lb-eq">T = ½m v̄² + Σ ½mᵢ|ρ̇ᵢ|²</div>
<p>where ρᵢ is the position of particle i relative to G. The cross term Σmᵢ v̄·ρ̇ᵢ is zero because Σmᵢρᵢ = 0.</p>
''' + fig3 + f'''

<h4>3. Impulse and momentum for a system</h4>
<p>The linear momentum of the system is the sum of the particles’ momenta, which equals the total mass times the velocity of the mass center:</p>
<div class="lb-eq">G = Σ mᵢvᵢ = m v̄ &nbsp;&nbsp;&nbsp;&nbsp; ΣF = Ġ &nbsp;&nbsp;&nbsp;&nbsp; G₁ + ∫ΣF dt = G₂</div>
<p>The angular momentum about a fixed point O is H_O = Σ rᵢ × mᵢvᵢ. Summing the single-particle result, the internal moments also cancel (the pair forces are collinear), so</p>
<div class="lb-eq">ΣM_O = Ḣ_O &nbsp;&nbsp;&nbsp;&nbsp; ΣM_G = Ḣ_G</div>
<p>The first holds about any fixed point O; the second holds about the mass center G even when G is accelerating, which is why rigid-body kinetics takes moments about G. About any other moving point, extra terms appear, so avoid it.</p>

<h4>4. Conservation of energy and momentum</h4>
<p>The conservation laws for systems follow directly:</p>
<ul>
<li>If the resultant external force is zero (or its impulse negligible), the <b>linear momentum is conserved</b>: m v̄ is constant and the mass center moves at constant velocity. This can hold in one direction only, as with the boat in Figure 4, where there is no horizontal external force but gravity and buoyancy act vertically.</li>
<li>If the resultant external moment about a fixed point (or about G) is zero, the <b>angular momentum</b> about that point is conserved. A spinning skater pulling in their arms, or a diver tucking, speeds up because ΣM_G = 0 and the mass is brought closer to G.</li>
<li>If only conservative forces (including internal springs) do work, <b>mechanical energy is conserved</b>. Explosions, collisions and friction between parts break this: they convert chemical, kinetic or other energy, so T + V changes even when momentum does not.</li>
</ul>
''' + fig4 + f'''

<h4>5. A method for system problems</h4>
<ol>
<li>Draw the boundary of the system. Choose it so that the forces you do not know or need are internal.</li>
<li>List the external forces. Decide which conservation laws apply: momentum in which directions, angular momentum about which point, energy or not.</li>
<li>Locate G if needed and write ΣF = mā for its motion.</li>
<li>For energy, include internal springs (V_e) and internal friction or explosions (U′ or the energy released).</li>
<li>Combine with kinematic relations between the parts and solve.</li>
</ol>

<h4>6. Common mistakes</h4>
<ul>
<li>Including internal forces in ΣF for the system.</li>
<li>Assuming internal forces do no work. They cancel in momentum, not always in energy.</li>
<li>Assuming kinetic energy is conserved because momentum is (explosions and collisions).</li>
<li>Taking moments about a point that is neither fixed nor the mass center.</li>
<li>Applying the parabola to the mass center after a fragment has hit the ground.</li>
<li>Measuring the person’s displacement relative to the boat and calling it the displacement relative to the shore.</li>
</ul>

<h4>7. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · A bursting shell</b>A 12 kg shell moving horizontally at 200 m/s bursts into a 4 kg piece moving straight ahead at 300 m/s and an 8 kg piece. Find the velocity of the 8 kg piece and the energy released.
<p>The burst forces are internal: 12(200) = 4(300) + 8v, so v = <b>{v_sh:.0f} m/s</b> ahead. The mass center keeps moving at 200 m/s. Energy released = T₂ − T₁ = ½(4)(300²) + ½(8)(150²) − ½(12)(200²) = <b>{dT_sh / 1000:.0f} kJ</b>, supplied by the explosive charge.</p></div>
<div class="lb-ex"><b>Example 2 · Firework at the top of its flight</b>A 3.0 kg firework moving horizontally at 20 m/s at the top of its path, 80 m up, bursts into a 1.0 kg piece moving straight down at 10 m/s and a 2.0 kg piece (Figure 2). Find the velocity of the 2.0 kg piece.
<p>x: 3.0(20) = 2.0v_x, so v_x = 30 m/s. y: 0 = 1.0(−10) + 2.0v_y, so v_y = 5.0 m/s up. The 2.0 kg piece moves at <b>√(30² + 5²) = {math.hypot(30, 5):.1f} m/s</b>, {math.degrees(math.atan2(5, 30)):.1f}° above horizontal. Until the 1.0 kg piece lands, after {t1:.2f} s, their mass center follows the original parabola.</p></div>
<div class="lb-ex"><b>Example 3 · Walking on a boat</b>An 80 kg person walks 4.0 m from the back to the front of a 200 kg boat at rest in still water. How far do the boat and the person move relative to the dock?
<p>No horizontal external force, and everything starts at rest, so the mass center does not move: 80Δx_person + 200Δx_boat = 0. Also Δx_person − Δx_boat = 4.0 m (relative walk). So Δx_boat = −80(4.0)/280 = <b>−{dx_b:.2f} m</b> (back) and Δx_person = <b>{4 - dx_b:.2f} m</b> (forward).</p></div>
<div class="lb-ex"><b>Example 4 · Two blocks and a spring</b>Blocks of 2.0 kg and 3.0 kg on a smooth floor are held together with a light spring compressed between them, storing 15 J. They are released from rest. Find their speeds after the spring falls away.
<p>Momentum: 0 = 2.0v₁ − 3.0v₂ (opposite directions), so v₁ = 1.5v₂. Energy (the spring’s energy becomes kinetic): ½(2.0)(1.5v₂)² + ½(3.0)v₂² = 15, so 3.75v₂² = 15, v₂ = <b>2.0 m/s</b> and v₁ = <b>3.0 m/s</b>. The lighter block gets the larger share of the energy (9 J versus 6 J).</p></div>
<div class="lb-ex"><b>Example 5 · Acceleration of the mass center</b>Three particles of total mass 6.0 kg are acted on by external forces whose resultant is 10i − 4j N, while they also exert large forces on each other. Find the acceleration of their mass center.
<p>ā = ΣF/m = (10i − 4j)/6.0 = <b>{abar[0]:.2f}i − {abs(abar[1]):.2f}j m/s²</b>. The internal forces, however large, do not appear.</p></div>

<h4>8. Check yourself</h4>
<ul>
<li>A cat dropped upside down lands on its feet. Does its mass center follow a different path from that of a falling brick?</li>
<li>Why can friction between two blocks change the system’s kinetic energy but not its momentum?</li>
<li>A gun and bullet start at rest. After firing, is the mass center of the gun-bullet system moving?</li>
<li>In Example 4, how much energy does each block get if the masses are equal?</li>
<li>About which two kinds of point may you use ΣM = Ḣ for a system?</li>
</ul>

<h4>Summary</h4>
<p>For any system of particles, the internal forces cancel in pairs: ΣF<sub>external</sub> = m ā, with m r̄ = Σmᵢrᵢ, and G = m v̄ with ΣF = Ġ. Angular momentum: ΣM_O = Ḣ_O about a fixed point and ΣM_G = Ḣ_G about the mass center. Work-energy holds for the system if internal work (springs, friction, explosions) is included: T₁ + V₁ + U′₁₋₂ = T₂ + V₂, with T = ½m v̄² + Σ½mᵢ|ρ̇ᵢ|². Momentum is conserved in any direction with no external impulse; energy only when no non-conservative work is done.</p>
'''
finish('dysys', html)
