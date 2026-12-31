# builds dyimp.html: full chapter notes for Varignon Dynamics, Arts. 3/8 and 3/9 (linear impulse and linear momentum). Run from this folder.
import math
from figs import *

g = 9.81
# ---------- Figure 1: force-time curve of an impact ----------
b = t(20, 26, 'An impact force: impulse is the area under F(t)', 'ti')
ox, oy, w, hh = 70, 50, 540, 190
b += axes(ox, oy, w, hh, 'time (ms)', 'F (kN)')
dt = 1.2e-3
Fpk = 21.0
Ff = lambda tt: Fpk * math.sin(math.pi * tt / 1.2) ** 2 if 0 <= tt <= 1.2 else 0
X = lambda tt: ox + (tt + 0.2) / 1.6 * w
Y = lambda F: oy + hh - F / 25 * hh
Favg = Fpk / 2
b += polygon([(X(0), Y(0))] + [(X(i * 1.2 / 100), Y(Ff(i * 1.2 / 100))) for i in range(101)] + [(X(1.2), Y(0))], 'fl')
b += curve(Ff, 0, 1.2, X, Y, 100, 'c1')
b += rect(X(0), Y(Favg), X(1.2) - X(0), Y(0) - Y(Favg), 'fl2', 0) + line(X(0), Y(Favg), X(1.2), Y(Favg), 'c2', '6 4')
b += t(X(1.2) + 8, Y(Favg) + 4, 'F_avg = %.1f kN: same area' % Favg, 'sm')
b += t(X(0.6), Y(Fpk) - 8, 'peak %.0f kN' % Fpk, 'sm', 'middle')
for tt in (0, 0.4, 0.8, 1.2):
    b += t(X(tt), oy + hh + 16, '%.1f' % tt, 'sm', 'middle')
for F in (10, 20):
    b += t(ox - 8, Y(F) + 4, str(F), 'sm', 'end')
b += t(X(0.6), Y(4), '∫F dt = m(v₂ − v₁)', 'ti', 'middle')
fig1 = fig(1, svg(700, 270, 'A bell-shaped graph of contact force against time lasting about one millisecond, with the area under it shaded and an equal-area rectangle at the average force', b),
           'During a bat-ball impact the force rises and falls in about a millisecond, reaching many times the weight of either body. The detailed shape is hard to measure, but its area, the impulse, is fixed by the change in momentum. Dividing by the contact time gives the average force.')

# ---------- Figure 2: impulse-momentum vector diagram ----------
m = 0.145; v1 = 40.0; v2 = 50.0; a2 = math.radians(30)
p1 = (m * v1, 0.0)            # toward the batter is +x? ball arrives moving in +x
p2 = (-m * v2 * math.cos(a2), m * v2 * math.sin(a2))
Imp = (p2[0] - p1[0], p2[1] - p1[1]); Imag = math.hypot(*Imp); Iang = math.degrees(math.atan2(Imp[1], -Imp[0]))
b = t(20, 26, 'Impulse-momentum diagram for a struck ball', 'ti')
S = 22
O = (250, 200)
b += carrow(O[0], O[1], O[0] + p1[0] * S, O[1] - p1[1] * S, SKY) + ct(O[0] + p1[0] * S / 2, O[1] + 20, 'mv₁ = %.2f N·s' % (m * v1), SKY, 'middle', 11, True)
E = (O[0] + p1[0] * S, O[1])
F2 = (E[0] + Imp[0] * S, E[1] - Imp[1] * S)
b += carrow(E[0], E[1], F2[0], F2[1], AMB) + ct((E[0] + F2[0]) / 2, (E[1] + F2[1]) / 2 - 12, '∫F dt', AMB, 'middle', 12, True)
b += carrow(O[0], O[1], F2[0], F2[1], PINK) + ct(F2[0] + 30, F2[1] + 48, 'mv₂ = %.2f N·s' % (m * v2), PINK, 'end', 11, True)
b += t(400, 80, 'mv₁ + ∫ΣF dt = mv₂', 'ti')
b += t(400, 110, 'Ball arrives at 40 m/s; leaves at', 'sm') + t(400, 125, '50 m/s, 30° above the return line.', 'sm')
b += t(400, 152, 'Impulse = %.2f N·s at %.1f° above' % (Imag, Iang), 'sm') + t(400, 167, 'the return direction.', 'sm')
b += t(400, 194, 'Contact 1.2 ms → F_avg = %.1f kN' % (Imag / dt / 1000), 'ti')
fig2 = fig(2, svg(700, 240, 'Vector triangle: initial momentum plus impulse equals final momentum, for a ball struck back up at 30 degrees', b),
           'Momentum and impulse are vectors and add head to tail. The impulse the bat gives is the vector that closes the triangle from mv₁ to mv₂, so here it is larger than either momentum. It points between mv₂ and the direction opposite to mv₁.')

# ---------- Figure 3: bullet and block system ----------
b = t(20, 26, 'Choose the system so the large forces are internal', 'ti')
b += ground(40, 640, 170)
b += '<rect x="40" y="60" width="300" height="120" rx="10" fill="none" stroke="#a78bfa" stroke-dasharray="6 4" stroke-width="1.5"/>' + ct(48, 76, 'system: bullet + block', VIO, 'start', 11)
b += rect(76, 132, 14, 6, 'body', 2) + carrow(94, 135, 140, 135, AMB) + ct(70, 122, '10 g at 600 m/s', AMB, 'start', 11)
b += block(220, 110, 70, 60, '') + t(262, 160, '2.0 kg', 'ti', 'middle')
b += carrow(205, 140, 220, 140, PINK, 2, 6) + carrow(240, 140, 225, 140, PINK, 2, 6)
b += ct(232, 102, 'equal and opposite', PINK, 'middle', 10)
b += t(360, 90, 'During the brief impact:', 'sm')
b += t(360, 110, '• bullet-block forces are internal: cancel', 'sm')
b += t(360, 126, '• weight and floor reaction balance', 'sm')
b += t(360, 142, '• friction is small × very short time', 'sm')
b += t(360, 200, 'Σ(mv) before = Σ(mv) after', 'ti')
b += t(360, 222, '0.010(600) = (2.010)v′  →  v′ = %.2f m/s' % (0.010 * 600 / 2.010), 'ti')
fig3 = fig(4, svg(680, 240, 'A bullet enters a wooden block on a floor; the bullet and block are drawn inside a dashed system boundary, with the forces between them internal', b),
           'Drawing the boundary around both bodies turns the huge impact forces into internal forces, which cancel. The external forces are either balanced (weight and floor) or too small to give a noticeable impulse in so short a time, so linear momentum is conserved during the impact.')

# ---------- Figure 4: crate pushed by a growing force ----------
mc, mus, muk = 50.0, 0.40, 0.30
ts = mus * mc * g / 50.0
Fk = muk * mc * g
b = t(20, 26, 'A growing push and friction: impulse only counts after slipping', 'ti')
ox, oy, w, hh = 70, 50, 540, 190
b += axes(ox, oy, w, hh, 'time (s)', 'force (N)')
X = lambda tt: ox + tt / 8.5 * w
Y = lambda F: oy + hh - F / 420 * hh
b += polygon([(X(ts), Y(Fk))] + [(X(ts + i * (8 - ts) / 50), Y(50 * (ts + i * (8 - ts) / 50))) for i in range(51)] + [(X(8), Y(Fk))], 'fl')
b += line(X(0), Y(0), X(8), Y(400), 'c2') + t(X(6.2) - 6, Y(310) - 6, 'P = 50t', 'sm', 'end')
fr = [(X(0), Y(0)), (X(ts), Y(mus * mc * g)), (X(ts), Y(Fk)), (X(8), Y(Fk))]
b += poly(fr, 'c3') + t(X(8) + 4, Y(Fk) + 4, 'friction', 'sm')
b += line(X(ts), oy, X(ts), oy + hh, 'ax', '3 3') + t(X(ts) + 4, oy + 12, 'slips at t = %.2f s' % ts, 'sm')
b += t(X(2.0), Y(60), 'static: friction = P', 'sm')
b += t(X(6.4), Y(205), 'net impulse', 'sm', 'middle')
for tt in (2, 4, 6):
    b += t(X(tt), oy + hh + 16, str(tt), 'sm', 'middle')
for F in (100, 200, 300, 400):
    b += t(ox - 8, Y(F) + 4, str(F), 'sm', 'end')
fig4 = fig(3, svg(700, 270, 'Graph of a pushing force rising linearly with time and the friction force, which matches it until slipping and then drops to the kinetic value; the area between them after slipping is shaded', b),
           'Until the push exceeds μ<sub>s</sub>N the crate stays put and friction exactly cancels it. After that, friction drops to μ<sub>k</sub>N and the shaded area between the two curves is the net impulse, which equals the crate’s momentum.')

# ---------- numbers ----------
I1 = Imag; Fav1 = Imag / dt
v4 = (25 * (8 ** 2 - ts ** 2) - Fk * (8 - ts)) / mc
vb = 0.010 * 600 / 2.010; KE0 = 0.5 * 0.010 * 600 ** 2; KE1 = 0.5 * 2.010 * vb ** 2
vr = 20 * 500 / 1500
Fcar = 1500 * 15 / 0.12; Focc = 75 * 15 / 0.12

html = f'''<h4>What this module is for</h4>
<p>Work-energy relates speed to position. Many questions are about <b>time</b> instead: how hard must a bat hit a ball that is in contact for a millisecond, how long does a tug need to push a barge to get it moving, what is the recoil of a gun, how fast does a block move after a bullet lodges in it? Integrating ΣF = ma over time rather than distance gives the impulse-momentum principle, and from it the conservation of linear momentum, which is the main tool for collisions and explosions where the forces are huge, brief and impossible to measure.</p>
<p>By the end you should be able to compute linear momentum and impulse as vectors, apply the impulse-momentum equation in components, use force-time graphs, and recognise when linear momentum of a system is conserved.</p>

<h4>1. Linear momentum and impulse</h4>
<p>The <b>linear momentum</b> of a particle is G = mv, a vector in the direction of its velocity, in N·s (= kg·m/s) or lb·sec. Newton’s second law can be written as</p>
<div class="lb-eq">ΣF = dG/dt = d(mv)/dt</div>
<p>which is in fact the form Newton used: the resultant force equals the rate of change of momentum. Multiplying by dt and integrating from time t₁ to t₂:</p>
<div class="lb-eq">mv₁ + ∫ ΣF dt = mv₂ &nbsp;&nbsp;&nbsp;&nbsp; (t₁ to t₂)</div>
<p>The integral ∫ΣF dt is the <b>linear impulse</b>. The equation says the initial momentum plus the impulse equals the final momentum. It is a vector equation; in components,</p>
<div class="lb-eq">m(v_x)₁ + ∫ΣF_x dt = m(v_x)₂ &nbsp;&nbsp; and the same for y and z</div>
<p>Unlike work-energy, it involves time directly and keeps track of direction. It does not need the acceleration or the path.</p>

<h4>2. Impulse from a force-time graph</h4>
<p>For a constant force the impulse is just F Δt. For a varying force it is the area under the F(t) graph. In impacts the force is enormous and lasts a very short time, and its exact shape is rarely known (Figure 1). The impulse is still fixed by the momentum change, and dividing by the contact time gives the <b>average force</b>, which is what engineers use to size padding, bumpers and fixtures. A longer contact time for the same momentum change means a smaller average force: that is the whole idea behind airbags, crumple zones and bending your knees when you land.</p>
''' + fig1 + f'''
<p>The impulse-momentum diagram (Figure 2) is the counterpart of the free-body diagram for this method: draw the initial momentum, add the impulses of all forces head to tail, and the result is the final momentum. It shows at a glance which components change and which do not.</p>
''' + fig2 + f'''
<p>When a body starts at rest under friction, only the part of the push in excess of friction counts. A force that is too small to overcome static friction produces no motion and no momentum, however long it acts: the friction impulse cancels it exactly (Figure 3).</p>
''' + fig4 + f'''

<h4>3. Conservation of linear momentum</h4>
<p>Apply the principle to a <b>system</b> of particles. The forces between them (internal forces) come in equal and opposite pairs by Newton’s third law, so their impulses cancel. Only external forces change the total momentum. If the resultant external force is zero, or its impulse is negligible over the time considered,</p>
<div class="lb-eq">Σ(mv)₁ = Σ(mv)₂ &nbsp;&nbsp;&nbsp;&nbsp; (ΔG = 0)</div>
<p>Momentum can be conserved in one direction and not another: a ball hitting a smooth floor keeps its horizontal momentum, while the floor reverses its vertical momentum.</p>
<p>The key to using conservation is choosing the system well (Figure 4). Put the boundary around the bodies that push on each other hard, so those forces become internal. During a short impact, ordinary forces such as weight and friction are small compared with the impact force and act for only milliseconds, so their impulse is negligible: momentum is conserved <b>during</b> the impact even though it is not conserved over the longer motion before and after.</p>
''' + fig3 + f'''
<p>Kinetic energy, on the other hand, is usually <b>not</b> conserved in impacts: some is lost to permanent deformation, heat and sound. When two bodies stick together, the loss is the largest possible for the given momenta. The next module (impact, Art. 3/12) uses the coefficient of restitution to describe what happens in between.</p>

<h4>4. A method for impulse-momentum problems</h4>
<ol>
<li>Decide whether you need forces and time (impulse-momentum on one body) or only velocities before and after (conservation for a system).</li>
<li>Draw the impulse-momentum diagram: initial momenta, impulses of external forces, final momenta.</li>
<li>Choose axes and write one scalar equation per direction. For a varying force integrate F(t) or use the area of its graph.</li>
<li>Check which forces give negligible impulse during short events, and whether momentum is conserved in all directions or only some.</li>
<li>If energy matters too, compute it separately; momentum conservation says nothing about energy.</li>
</ol>

<h4>5. Common mistakes</h4>
<ul>
<li>Treating momentum as a scalar and adding speeds instead of vectors. Use components.</li>
<li>Forgetting the impulse of the weight (or friction) over longer time intervals, where it is not negligible.</li>
<li>Counting an internal force as external after drawing the system boundary around both bodies.</li>
<li>Assuming kinetic energy is conserved because momentum is.</li>
<li>Starting the impulse integral at t = 0 when the body does not move until the push overcomes static friction.</li>
<li>Mixing up the signs when a body reverses direction: v₂ is negative if it bounces back along your positive axis.</li>
</ul>

<h4>6. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · Hitting a baseball</b>A 0.145 kg baseball arrives horizontally at 40 m/s. The bat sends it back at 50 m/s at 30° above the horizontal (Figure 2). Contact lasts 1.2 ms. Find the impulse and the average force on the ball (ignore its weight during contact).
<p>Take x toward the pitcher (the return direction) and y up. Before: mv₁ = (−{m * v1:.2f}, 0) N·s. After: mv₂ = ({m * v2 * math.cos(a2):.3f}, {m * v2 * math.sin(a2):.3f}) N·s. Impulse = mv₂ − mv₁ = ({m * v2 * math.cos(a2) + m * v1:.3f}, {m * v2 * math.sin(a2):.3f}) N·s, of size <b>{I1:.2f} N·s</b> at {Iang:.1f}° above horizontal. Average force = {I1:.2f}/0.0012 = <b>{Fav1 / 1000:.1f} kN</b>, about {Fav1 / (m * g):,.0f} times the ball’s weight, which is why ignoring the weight is fine.</p></div>
<div class="lb-ex"><b>Example 2 · Push that grows with time</b>A 50 kg crate rests on a floor with μ<sub>s</sub> = 0.40 and μ<sub>k</sub> = 0.30. A horizontal push P = 50t N (t in seconds) is applied. Find the crate’s speed at t = 8.0 s.
<p>It starts to slide when 50t = 0.40(50)(9.81) = 196.2 N, at t = <b>{ts:.2f} s</b>. After that the friction is 0.30(50)(9.81) = {Fk:.2f} N. From t = {ts:.2f} to 8.0 s: 0 + ∫(50t − {Fk:.2f}) dt = 50v. The integral is 25(8.0² − {ts:.2f}²) − {Fk:.2f}(8.0 − {ts:.2f}) = {v4 * mc:.0f} N·s, so v = <b>{v4:.2f} m/s</b>. The first {ts:.2f} s contribute nothing.</p></div>
<div class="lb-ex"><b>Example 3 · Bullet into a block</b>A 10 g bullet at 600 m/s embeds itself in a 2.0 kg block resting on a smooth floor (Figure 4). Find the common speed and the fraction of kinetic energy lost.
<p>Momentum of bullet + block is conserved: 0.010(600) = 2.010v′, so v′ = <b>{vb:.2f} m/s</b>. Kinetic energy before: {KE0:.0f} J; after: ½(2.010)({vb:.2f})² = {KE1:.1f} J. So <b>{100 * (1 - KE1 / KE0):.1f}%</b> is lost, almost all of it, into heat and the damaged wood. This is why a ballistic pendulum measures bullet speed with momentum, not energy.</p></div>
<div class="lb-ex"><b>Example 4 · Recoil</b>A 1500 kg gun on a frictionless mount fires a 20 kg shell horizontally at 500 m/s relative to the ground. Find the recoil speed.
<p>The system starts at rest, and the firing forces are internal: 0 = 20(500) + 1500v<sub>gun</sub>, so v<sub>gun</sub> = <b>−{vr:.2f} m/s</b>, backward. The recoil spring and damper must then absorb ½(1500)({vr:.2f})² = {0.5 * 1500 * vr ** 2 / 1000:.1f} kJ, while the shell carries {0.5 * 20 * 500 ** 2 / 1e6:.1f} MJ: equal and opposite momenta, very unequal energies.</p></div>
<div class="lb-ex"><b>Example 5 · Stopping time</b>A 1500 kg car hits a rigid barrier at 15 m/s and stops in 0.12 s. Find the average force on the car and on a 75 kg belted occupant who stops in the same time. Why does an airbag help?
<p>Car: F<sub>avg</sub> = mΔv/Δt = 1500(15)/0.12 = <b>{Fcar / 1000:.0f} kN</b>. Occupant: 75(15)/0.12 = <b>{Focc / 1000:.2f} kN</b>, about {Focc / (75 * g):.0f} g. The momentum change is fixed; the belt and airbag lengthen the occupant’s stopping time and spread the force over a larger area, so both the force and the pressure on the body fall.</p></div>

<h4>7. Check yourself</h4>
<ul>
<li>A ball of mass m hits a wall at speed v and rebounds at the same speed. What is the impulse from the wall?</li>
<li>Why is momentum conserved during a car collision but not during the skid afterward?</li>
<li>Two skaters at rest push apart. If one has twice the mass of the other, compare their speeds and their kinetic energies.</li>
<li>Over a time of 3 s, what is the impulse of the weight of a 2 kg book resting on a table? What cancels it?</li>
<li>Can a system have zero total momentum and nonzero total kinetic energy?</li>
</ul>

<h4>Summary</h4>
<p>Linear momentum G = mv; ΣF = dG/dt. Impulse-momentum: mv₁ + ∫ΣF dt = mv₂, a vector equation used in components; impulse is the area under F(t), and the average force is mΔv/Δt. For a system, internal forces cancel; if the external impulse is zero or negligible, Σmv is conserved, in each direction separately. Short impacts conserve momentum even with weight and friction present. Kinetic energy is generally not conserved in impacts; perfectly plastic ones (bodies stick) lose the most.</p>
'''
finish('dyimp', html)
