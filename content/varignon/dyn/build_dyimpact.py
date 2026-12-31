# builds dyimpact.html: full chapter notes for Varignon Dynamics, Arts. 3/11-3/12 (impact: direct and oblique central impact). Run from this folder.
import math
from figs import *

g = 9.81
# ---------- Figure 1: phases of a direct central impact ----------
b = t(20, 26, 'Direct central impact: deformation, then restitution', 'ti')
rows = [(70, 'before', 6.0, 0.0, ''), (135, 'max deformation', 2.4, 2.4, 'common velocity'), (200, 'after', 0.24, 3.84, '')]
for y, lab, va, vb, note in rows:
    b += t(30, y + 4, lab, 'sm')
    xa = 190 if lab != 'max deformation' else 205
    b += '<circle cx="%d" cy="%d" r="18" fill="#1e293b" stroke="#38bdf8" stroke-width="1.6"/>' % (xa, y) + t(xa, y + 4, 'A', 'ti', 'middle')
    xb = 260 if lab == 'before' else (234 if lab == 'max deformation' else 270)
    b += '<circle cx="%d" cy="%d" r="22" fill="#1e293b" stroke="#f59e0b" stroke-width="1.6"/>' % (xb, y) + t(xb, y + 4, 'B', 'ti', 'middle')
    if va > 0.01:
        b += carrow(xa - 18 - 10 * va, y, xa - 20, y, SKY, 2, 6) if False else ''
        b += carrow(xa + 20 + (0 if lab == 'before' else 0), y - 26, xa + 20 + 9 * va, y - 26, SKY, 1.8, 6) + ct(xa + 20 + 9 * va + 4, y - 22, '%.2f' % va, SKY, 'start', 10)
    if vb > 0.01:
        b += carrow(xb + 22, y + 26, xb + 22 + 9 * vb, y + 26, AMB, 1.8, 6) + ct(xb + 22 + 9 * vb + 4, y + 30, '%.2f' % vb, AMB, 'start', 10)
    if note:
        b += t(xb + 30, y + 4, note, 'sm')
b += t(70, 246, 'm_A = 2 kg, m_B = 3 kg, e = 0.6 (speeds in m/s)', 'sm')
# force-time graph
ox, oy, w, hh = 420, 60, 240, 150
b += axes(ox, oy, w, hh, 't', 'contact force')
X = lambda tt: ox + tt * w
Y = lambda F: oy + hh - F * hh * 0.9
Fc = lambda tt: math.sin(math.pi * tt / 0.4 / 2) if tt <= 0.4 else math.cos(math.pi * (tt - 0.4) / 0.48 / 2) * 1 if tt <= 0.88 else 0
b += polygon([(X(0), Y(0))] + [(X(i * 0.4 / 40), Y(Fc(i * 0.4 / 40))) for i in range(41)] + [(X(0.4), Y(0))], 'fl')
b += polygon([(X(0.4), Y(0))] + [(X(0.4 + i * 0.48 / 40), Y(Fc(0.4 + i * 0.48 / 40))) for i in range(41)] + [(X(0.88), Y(0))], 'fl2')
b += curve(Fc, 0, 0.88, X, Y, 80, 'c1') + line(X(0.4), oy, X(0.4), oy + hh, 'ax', '3 3')
b += t(X(0.2), Y(0.3), '∫D dt', 'sm', 'middle') + t(X(0.62), Y(0.3), '∫R dt', 'sm', 'middle')
b += t(ox + w, oy + 24, 'e = ∫R dt / ∫D dt', 'ti', 'end')
fig1 = fig(1, svg(700, 262, 'Two spheres before, at maximum deformation and after a head-on impact, and a contact-force graph split into a deformation part and a smaller restitution part', b),
           'During the deformation period the spheres squeeze together until they share a common velocity; during the restitution period they push apart. The coefficient of restitution e is the ratio of the restitution impulse to the deformation impulse. It turns out to equal the ratio of the speeds of separation and approach.')

# ---------- Figure 2: oblique impact ----------
b = t(20, 26, 'Oblique impact: split along the line of impact (n) and the tangent (t)', 'ti')
A = (210, 150); B = (300, 150 - 52)
ang = math.atan2(-(B[1] - A[1]), B[0] - A[0])
mid = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2)
nx, ny = math.cos(ang), -math.sin(ang)
b += col(A[0] - 120 * nx, A[1] - 120 * ny, B[0] + 120 * nx, B[1] + 120 * ny, '#64748b', 1, '6 4')
b += ct(B[0] + 120 * nx + 4, B[1] + 120 * ny, 'n (line of impact)', '#94a3b8', 'start', 11)
b += col(mid[0] - 90 * ny, mid[1] + 90 * nx, mid[0] + 90 * ny, mid[1] - 90 * nx, '#64748b', 1, '3 3')
b += ct(mid[0] + 90 * ny + 4, mid[1] - 90 * nx + 4, 't (tangent plane)', '#94a3b8', 'start', 11)
b += '<circle cx="%.1f" cy="%.1f" r="52" fill="#1e293b" stroke="#38bdf8" stroke-width="1.6"/>' % (A[0] - 0, A[1]) if False else ''
r = 30
b += '<circle cx="%.1f" cy="%.1f" r="%d" fill="#1e293b" stroke="#38bdf8" stroke-width="1.6"/>' % (A[0], A[1], r) + t(A[0], A[1] + 4, 'A', 'ti', 'middle')
b += '<circle cx="%.1f" cy="%.1f" r="%d" fill="#1e293b" stroke="#f59e0b" stroke-width="1.6"/>' % (B[0], B[1], r) + t(B[0], B[1] + 4, 'B', 'ti', 'middle')
# velocity of A, horizontal
b += carrow(A[0] - 120, A[1], A[0] - 34, A[1], SKY) + ct(A[0] - 120, A[1] - 8, 'v_A', SKY, 'start', 12, True)
# components of v_A at A's center drawn offset
V = 86; c = math.cos(ang); s = math.sin(ang)
o = (A[0] - 130, A[1] + 50)
b += carrow(o[0], o[1], o[0] + V, o[1], SKY, 1.6) + ct(o[0] + V + 4, o[1] + 4, 'v_A', SKY, 'start', 11)
b += carrow(o[0], o[1], o[0] + V * c * nx, o[1] + V * c * ny, PINK, 1.6) + ct(o[0] + V * c * nx - 4, o[1] + V * c * ny - 6, 'v_An', PINK, 'end', 11)
b += carrow(o[0], o[1], o[0] - V * s * ny * -1, o[1] + V * s * nx * -1 * -1 * 0 + V * s * c * 0 + (V * s * (nx)), VIO, 1.6) if False else ''
tvec = (ny * -1, nx) if False else (math.sin(ang), math.cos(ang))
b += carrow(o[0], o[1], o[0] + V * s * tvec[0], o[1] + V * s * tvec[1], VIO, 1.6) + ct(o[0] + V * s * tvec[0] + 4, o[1] + V * s * tvec[1] + 12, 'v_At', VIO, 'start', 11)
pn = (o[0] + V * c * nx, o[1] + V * c * ny); pt = (o[0] + V * s * tvec[0], o[1] + V * s * tvec[1])
b += col(pn[0], pn[1], o[0] + V, o[1], '#64748b', 1, '3 3') + col(pt[0], pt[1], o[0] + V, o[1], '#64748b', 1, '3 3')
b += t(470, 80, 'Along n (smooth spheres):', 'sm')
b += t(470, 100, 'm_A v_An + m_B v_Bn = m_A v′_An + m_B v′_Bn', 'sm')
b += t(470, 118, 'e = (v′_Bn − v′_An)/(v_An − v_Bn)', 'sm')
b += t(470, 150, 'Along t (no friction):', 'sm')
b += t(470, 170, 'v′_At = v_At,  v′_Bt = v_Bt', 'sm')
b += t(470, 202, 'Four equations for the four', 'sm') + t(470, 218, 'unknown final components.', 'sm')
fig2 = fig(4, svg(700, 290, 'Sphere A moving horizontally strikes sphere B obliquely; the line through the centers is the line of impact n, perpendicular to the tangent plane t; A velocity is split into n and t components', b),
           'In an oblique impact the contact force acts along the line through the two centers, the line of impact n. Split each velocity into a component along n and one along the tangent t. The n components obey the direct-impact rules; for smooth spheres, the t components do not change.')

# ---------- Figure 3: bouncing ball heights ----------
e3 = math.sqrt(1.3 / 2.0)
b = t(20, 26, 'A bouncing ball: each rebound height is e² times the last', 'ti')
ox, oy, w, hh = 70, 50, 580, 190
b += axes(ox, oy, w, hh, 'time (s)', 'height (m)')
X = lambda tt: ox + tt / 4.2 * w
Y = lambda yy: oy + hh - yy / 2.2 * hh
tt = 0.0; h = 2.0; v = 0.0
pts = []
tf = math.sqrt(2 * h / g)
pts += [(X(tt + tf * i / 30), Y(h - 0.5 * g * (tf * i / 30) ** 2)) for i in range(31)]
tt += tf; vb = g * tf
peaks = []
for k in range(5):
    vb *= e3; tfl = 2 * vb / g
    pts += [(X(tt + tfl * i / 40), Y(vb * (tfl * i / 40) - 0.5 * g * (tfl * i / 40) ** 2)) for i in range(41)]
    peaks.append((tt + tfl / 2, vb ** 2 / (2 * g))); tt += tfl
b += poly(pts, 'c1')
for i, (tp, hp) in enumerate(peaks[:3]):
    b += circle(X(tp), Y(hp), 4, 'dt2') + t(X(tp), Y(hp) - 8, '%.2f m' % hp, 'sm', 'middle')
for v_ in (1, 2):
    b += t(ox - 8, Y(v_) + 4, str(v_), 'sm', 'end')
for t_ in (1, 2, 3):
    b += t(X(t_), oy + hh + 16, str(t_), 'sm', 'middle')
b += t(X(2.6), Y(1.8), 'dropped from 2.0 m, e = %.3f' % e3, 'sm') + t(X(2.6), Y(1.6), 'h_n = e²ⁿ h₀', 'ti')
fig3 = fig(3, svg(700, 270, 'Height of a bouncing ball against time, with each bounce lower and shorter by a constant ratio', b),
           'Each impact with the floor reverses the vertical velocity and multiplies its size by e, so each rebound height is e² times the one before and each flight time is e times as long. Measuring two heights is the simplest way to measure e.')

# ---------- Figure 4: energy loss vs e ----------
b = t(20, 26, 'How much kinetic energy an impact loses', 'ti')
ox, oy, w, hh = 80, 50, 420, 190
b += axes(ox, oy, w, hh, 'coefficient of restitution e', 'fraction of T lost')
X = lambda e: ox + e * w
Y = lambda f: oy + hh - f * hh
for mr, cls, lab in ((1.0, 'c1', 'm_B = m_A'), (3.0, 'c2', 'm_B = 3m_A'), (0.25, 'c3', 'm_B = m_A/4')):
    # A moving, B at rest: loss fraction = (1 - e^2) * mB/(mA+mB)
    f = lambda e, mr=mr: (1 - e * e) * mr / (1 + mr)
    b += curve(f, 0, 1, X, Y, 60, cls)
    b += t(X(0.02) + 4, Y(f(0)) - 10, lab, 'sm')
for e_ in (0, 0.5):
    b += t(X(e_), oy + hh + 16, str(e_), 'sm', 'middle')
for f_ in (0.5, 1):
    b += t(ox - 8, Y(f_) + 4, str(f_), 'sm', 'end')
b += t(540, 90, 'B initially at rest:', 'sm') + t(540, 114, 'loss = (1 − e²)·', 'ti') + t(540, 134, 'm_B/(m_A + m_B)', 'ti')
b += t(540, 166, 'e = 1: none lost', 'sm') + t(540, 182, 'e = 0: bodies stick,', 'sm') + t(540, 198, 'the most is lost', 'sm')
fig4 = fig(2, svg(700, 262, 'Graphs of the fraction of kinetic energy lost against the coefficient of restitution for three mass ratios', b),
           'With B initially at rest, the fraction of kinetic energy lost is (1 − e²)m<sub>B</sub>/(m<sub>A</sub> + m<sub>B</sub>). It falls to zero for a perfectly elastic impact and is largest for a perfectly plastic one. For a given e, hitting a heavier body at rest loses a larger share of the energy.')

# ---------- numbers ----------
def direct(mA, vA, mB, vB, e):
    # mA vA + mB vB = mA vA' + mB vB'; vB' - vA' = e (vA - vB)
    P = mA * vA + mB * vB; d = e * (vA - vB)
    vAp = (P - mB * d) / (mA + mB); vBp = vAp + d
    return vAp, vBp
a1, b1 = direct(2, 6, 3, 0, 0.6); T1 = 0.5 * 2 * 36; T1p = 0.5 * 2 * a1 ** 2 + 0.5 * 3 * b1 ** 2
a2, b2 = direct(1, 4, 2, -2, 0.8); T2 = 0.5 * 1 * 16 + 0.5 * 2 * 4; T2p = 0.5 * a2 ** 2 + 0.5 * 2 * b2 ** 2
vt = 2.0 * 2 / 5
th = math.radians(40); vn = 10 * math.cos(th); vtt = 10 * math.sin(th); vn2 = 0.7 * vn; v4 = math.hypot(vn2, vtt); ang4 = math.degrees(math.atan2(vtt, vn2))
van = 3 * math.cos(math.radians(30)); vat = 3 * math.sin(math.radians(30)); vAn2 = (1 - 0.9) / 2 * van; vBn2 = (1 + 0.9) / 2 * van
vA5 = math.hypot(vAn2, vat); vB5 = vBn2

html = f'''<h4>What this module is for</h4>
<p>Collisions are everywhere in engineering: a hammer on a nail, a pile driver, a car hitting a barrier, balls in sport, gears meshing, parts tumbling in a hopper. The contact forces are huge and last only milliseconds, far too briefly and violently to follow with ΣF = ma. Instead, impulse-momentum (Art. 3/9) gives one relation for the two bodies, and one experimentally measured number, the <b>coefficient of restitution</b>, supplies the other. Together they predict the velocities after impact without knowing anything about the forces.</p>
<p>By the end you should be able to solve direct central impacts for the final velocities and the energy lost, explain and measure the coefficient of restitution, and solve oblique impacts by working separately along the line of impact and the tangent plane.</p>

<h4>1. Kinds of impact</h4>
<p>The <b>line of impact</b> is the common normal to the contact surfaces at the point of contact. If the mass centers of both bodies lie on it, the impact is <b>central</b>; otherwise it is eccentric (a topic for rigid bodies). If both bodies move along the line of impact, it is <b>direct</b>; if either has a velocity component across it, it is <b>oblique</b>. This module treats central impacts of bodies small enough or smooth enough to be modelled as particles.</p>

<h4>2. Direct central impact</h4>
<p>Take two bodies A and B moving along the same line with velocities v_A and v_B (signs included). During the brief contact the forces between them are internal to the system A + B, and any external forces (weight, friction) are small compared with the impact force, so the total momentum along the line is conserved:</p>
<div class="lb-eq">m_A v_A + m_B v_B = m_A v′_A + m_B v′_B</div>
<p>That is one equation for two unknowns, v′_A and v′_B. The second comes from what happens inside the contact (Figure 1). In the <b>deformation</b> period the bodies squeeze together until, at maximum deformation, they move with a common velocity. In the <b>restitution</b> period they push apart, but usually with a smaller impulse than the one that squeezed them, because some of the deformation is permanent and some energy turns into heat and sound.</p>
''' + fig1 + f'''
<p>The <b>coefficient of restitution</b> is the ratio of the restitution impulse to the deformation impulse. Applying impulse-momentum to each body over each period shows that it equals the ratio of the relative speed of separation to the relative speed of approach:</p>
<div class="lb-eq">e = (v′_B − v′_A) / (v_A − v_B)</div>
<p>e lies between 0 and 1 and depends on the materials, their shapes and the impact speed, so it is measured, not calculated. Two limiting cases are worth remembering:</p>
<ul>
<li><b>e = 1, perfectly elastic</b>: the bodies separate as fast as they approached and no kinetic energy is lost. Hard steel balls come close.</li>
<li><b>e = 0, perfectly plastic</b>: the bodies stick together and move with the common velocity v′ = (m_A v_A + m_B v_B)/(m_A + m_B). The loss of kinetic energy is the largest possible.</li>
</ul>
<p>Kinetic energy is conserved only if e = 1. For any other value, compute T before and after separately; the difference is the energy absorbed (Figure 2).</p>
''' + fig4 + f'''

<h4>3. Impact with a fixed surface</h4>
<p>If B is massive and fixed (a wall, the ground), its velocity stays zero and only A’s velocity along the normal changes: v′_n = −e v_n. A ball dropped from height h₀ hits the floor at √(2gh₀) and leaves at e times that, so it rises to e²h₀ (Figure 3). Measuring two successive heights is the standard way to find e for a ball and a surface.</p>
''' + fig3 + f'''

<h4>4. Oblique central impact</h4>
<p>When the velocities are not along the line of impact, set up axes n along it and t in the tangent plane (Figure 4). The contact force acts along n (for smooth bodies), so:</p>
<ul>
<li>Along n, the momentum of the system is conserved and the coefficient of restitution applies to the n components: m_A v_An + m_B v_Bn = m_A v′_An + m_B v′_Bn and e = (v′_Bn − v′_An)/(v_An − v_Bn).</li>
<li>Along t, no force acts on either body, so each body keeps its own tangential component: v′_At = v_At and v′_Bt = v_Bt.</li>
</ul>
<p>Four equations, four unknown components. For a ball bouncing off a fixed smooth wall this reduces to v′_n = e v_n (reversed) and v′_t = v_t: the ball leaves at a flatter angle than it arrived unless e = 1.</p>
''' + fig2 + f'''

<h4>5. A method for impact problems</h4>
<ol>
<li>Identify the line of impact (the common normal at contact) and choose n along it, t across it.</li>
<li>Write all initial velocity components with signs, using one positive direction for both bodies.</li>
<li>Along n: momentum conservation and the coefficient of restitution. Along t: each body’s component unchanged (smooth contact).</li>
<li>Solve, then check that e = (separation)/(approach) comes out positive and that the bodies are no longer moving into each other.</li>
<li>If asked, find the energy lost from T before and after, and continue the motion after impact with energy or kinematics.</li>
</ol>

<h4>6. Common mistakes</h4>
<ul>
<li>Writing e with the order reversed, or with speeds instead of signed velocities. Check: the answer must make B move away from A.</li>
<li>Applying e to the tangential components in an oblique impact.</li>
<li>Assuming kinetic energy is conserved when e &lt; 1.</li>
<li>Using the momentum of one body alone; only the system’s momentum is conserved.</li>
<li>Conserving momentum across the whole motion when friction or gravity act for a long time before or after the impact. It holds only during the impact.</li>
<li>For a fixed wall, conserving “momentum” of the ball: the wall’s impulse is external. Use v′_n = −e v_n.</li>
</ul>

<h4>7. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · One ball at rest</b>A 2.0 kg ball moving at 6.0 m/s strikes a 3.0 kg ball at rest head-on, with e = 0.6. Find the final velocities and the energy lost.
<p>Momentum: 2(6.0) = 2v′_A + 3v′_B. Restitution: v′_B − v′_A = 0.6(6.0 − 0) = 3.6. Solving: v′_A = <b>{a1:.2f} m/s</b>, v′_B = <b>{b1:.2f} m/s</b>, both forward. T before = {T1:.0f} J; after = {T1p:.2f} J; lost <b>{T1 - T1p:.1f} J</b> ({100 * (T1 - T1p) / T1:.0f}%).</p></div>
<div class="lb-ex"><b>Example 2 · Head-on, moving toward each other</b>A 1.0 kg cart moving right at 4.0 m/s meets a 2.0 kg cart moving left at 2.0 m/s, e = 0.8. Find the velocities after impact.
<p>Right positive: v_A = 4.0, v_B = −2.0. Momentum: 1(4.0) + 2(−2.0) = 0 = v′_A + 2v′_B. Restitution: v′_B − v′_A = 0.8(4.0 − (−2.0)) = 4.8. So v′_A = <b>{a2:.2f} m/s</b> (left) and v′_B = <b>{b2:.2f} m/s</b> (right). The total momentum is zero before and after; kinetic energy falls from {T2:.0f} J to {T2p:.2f} J.</p></div>
<div class="lb-ex"><b>Example 3 · Measuring e</b>A ball dropped from 2.0 m rebounds to 1.3 m. Find e and the height of the third rebound.
<p>v′/v = √(2g(1.3))/√(2g(2.0)), so e = √(1.3/2.0) = <b>{e3:.3f}</b>. Each rebound is e² = 0.65 of the previous one, so the third is 2.0(0.65)³ = <b>{2.0 * 0.65 ** 3:.2f} m</b>.</p></div>
<div class="lb-ex"><b>Example 4 · Ball on a wall</b>A ball hits a smooth fixed wall at 10 m/s, at 40° to the wall’s normal, with e = 0.70. Find its rebound speed and direction.
<p>Normal component 10 cos 40° = {vn:.2f} m/s, reversed and reduced: 0.70 × {vn:.2f} = {vn2:.2f} m/s. Tangential component 10 sin 40° = {vtt:.2f} m/s, unchanged. Rebound speed √({vn2:.2f}² + {vtt:.2f}²) = <b>{v4:.2f} m/s</b> at <b>{ang4:.1f}°</b> to the normal, flatter than it came in.</p></div>
<div class="lb-ex"><b>Example 5 · Billiard balls</b>Ball A (0.20 kg) at 3.0 m/s strikes identical ball B at rest. At contact, the line of centers is 30° from A’s direction of travel; e = 0.90 and the balls are smooth. Find both velocities after impact.
<p>Components of A: n: 3.0 cos 30° = {van:.3f} m/s; t: 3.0 sin 30° = {vat:.2f} m/s. Along n with equal masses: v′_An + v′_Bn = {van:.3f} and v′_Bn − v′_An = 0.90({van:.3f}), so v′_An = {vAn2:.3f} m/s and v′_Bn = <b>{vBn2:.3f} m/s</b> (B moves off along the line of centers). Along t: v′_At = {vat:.2f} m/s, v′_Bt = 0. So A leaves at <b>{vA5:.2f} m/s</b>, nearly perpendicular to B’s path, as players know. With e = 1 the two paths would be exactly at right angles.</p></div>

<h4>8. Check yourself</h4>
<ul>
<li>Two identical balls collide head-on with e = 1, one moving and one at rest. What happens?</li>
<li>Why does a dropped ball with e = 0.8 never truly stop bouncing in theory, yet stop after a finite time?</li>
<li>Show that for e = 0 the formula for e gives a common velocity.</li>
<li>In an oblique impact with friction at the contact, which of the four equations would no longer hold?</li>
<li>A car of mass m hits an identical parked car and they lock together. What fraction of the kinetic energy is lost?</li>
</ul>

<h4>Summary</h4>
<p>During an impact the system’s momentum along the line of impact is conserved, and e = (v′_B − v′_A)/(v_A − v_B) closes the problem; 0 ≤ e ≤ 1, with e = 1 elastic (no energy lost) and e = 0 plastic (bodies stick, most energy lost). On a fixed surface, v′_n = −e v_n and rebound heights scale by e². In oblique impacts, apply momentum and e along n, and keep each body’s t component unchanged. Kinetic energy is conserved only for e = 1.</p>
'''
finish('dyimpact', html)
