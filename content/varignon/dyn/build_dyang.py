# builds dyang.html: full chapter notes for Varignon Dynamics, Art. 3/10 (angular impulse and angular momentum of a particle). Run from this folder.
import math
from figs import *

g = 9.81
# ---------- Figure 1: H_O = mvd ----------
b = t(20, 26, 'Angular momentum: the moment of the momentum', 'ti')
O = (120, 220); P = (330, 110)
v = (110, 30)
b += circle(O[0], O[1], 5, 'dt2') + t(O[0] - 10, O[1] + 16, 'O (fixed)', 'sm', 'end')
b += carrow(O[0], O[1], P[0] - 4, P[1] + 2, SKY) + ct((O[0] + P[0]) / 2 - 12, (O[1] + P[1]) / 2 - 4, 'r', SKY, 'end', 13, True)
b += circle(P[0], P[1], 7, 'body') + t(P[0] - 4, P[1] - 14, 'm', 'ti', 'end')
b += carrow(P[0] + 8, P[1] + 2, P[0] + v[0], P[1] + v[1] * -1 * -1, AMB) + ct(P[0] + v[0] + 6, P[1] + v[1] + 4, 'mv', AMB, 'start', 13, True)
# line of action of v extended back
ux, uy = v[0] / math.hypot(*v), v[1] / math.hypot(*v)
b += col(P[0] - 220 * ux, P[1] - 220 * uy, P[0], P[1], '#64748b', 1, '5 4')
# perpendicular foot
tt = (O[0] - P[0]) * ux + (O[1] - P[1]) * uy
F = (P[0] + tt * ux, P[1] + tt * uy)
b += col(O[0], O[1], F[0], F[1], PINK, 2) + ct((O[0] + F[0]) / 2 - 8, (O[1] + F[1]) / 2, 'd', PINK, 'end', 13, True)
b += polygon([(F[0], F[1]), (F[0] + 8 * ux, F[1] + 8 * uy), (F[0] + 8 * ux + 8 * uy, F[1] + 8 * uy - 8 * ux), (F[0] + 8 * uy, F[1] - 8 * ux)], 'fl')
b += t(500, 90, 'H_O = r × mv', 'ti') + t(500, 114, 'size: H_O = mvd', 'ti')
b += t(500, 140, 'd = perpendicular distance', 'sm') + t(500, 155, 'from O to the line of v', 'sm')
b += t(500, 182, 'Plane motion: H_O = m(xv_y − yv_x)', 'sm') + t(500, 198, 'Polar: H_O = mr²ω = mrv_θ', 'sm')
fig1 = fig(1, svg(700, 250, 'A particle at position r from a fixed point O moving with momentum m v; the perpendicular distance d from O to the line of the velocity is marked', b),
           'Angular momentum about O is the moment of the linear momentum, exactly as a moment of force is r × F. Its size is mv times the perpendicular distance d from O to the line along which the particle moves. It is zero for a particle heading straight toward or away from O.')

# ---------- Figure 2: puck pulled through a hole ----------
b = t(20, 26, 'A string pulled through a hole: H_O is conserved', 'ti')
O2 = (200, 145)
b += circle(O2[0], O2[1], 100, 'gr') + '<circle cx="%d" cy="%d" r="100" fill="none" stroke="#38bdf8" stroke-width="1.5" stroke-dasharray="5 4"/>' % O2
b += '<circle cx="%d" cy="%d" r="62" fill="none" stroke="#f472b6" stroke-width="1.8"/>' % O2
b += circle(O2[0], O2[1], 6, 'body') + t(O2[0] - 10, O2[1] + 20, 'hole O', 'sm', 'end')
P1 = (O2[0] + 100, O2[1]); P2 = (O2[0], O2[1] - 62)
b += line(O2[0], O2[1], P1[0], P1[1], 'ax') + circle(P1[0], P1[1], 7, 'body') + carrow(P1[0], P1[1] - 8, P1[0], P1[1] - 58, SKY) + ct(P1[0] + 8, P1[1] - 44, 'v₁ = 2.0 m/s', SKY, 'start', 11)
b += t(O2[0] + 78, O2[1] - 6, 'r₁', 'sm', 'middle')
b += line(O2[0], O2[1], P2[0], P2[1], 'ax') + circle(P2[0], P2[1], 7, 'body') + carrow(P2[0] - 8, P2[1], P2[0] - 88, P2[1], PINK) + ct(P2[0] - 94, P2[1] + 4, 'v₂ = 3.2 m/s', PINK, 'end', 11)
b += t(O2[0] + 6, O2[1] - 28, 'r₂', 'sm') + t(400, 56, 'r₁ = 0.80 m,  r₂ = 0.50 m', 'sm')
b += t(400, 80, 'Tension always points at O:', 'sm') + t(400, 96, 'ΣM_O = 0, so H_O is constant.', 'sm')
b += t(400, 124, 'mr₁v₁ = mr₂v₂', 'ti') + t(400, 146, 'v₂ = (0.80/0.50)(2.0) = 3.2 m/s', 'ti')
b += t(400, 176, 'Kinetic energy is NOT conserved:', 'sm') + t(400, 192, 'the hand pulling the string', 'sm') + t(400, 208, 'does positive work.', 'sm')
fig2 = fig(3, svg(680, 260, 'Top view of a puck circling a hole on smooth ice; when the string is pulled in, the circle shrinks from 0.80 m to 0.50 m radius and the speed rises', b),
           'A puck on smooth ice circles a hole while a string through the hole is pulled from below. The string force always passes through the hole, so it has no moment about it: the product r v<sub>θ</sub> stays fixed, and the puck speeds up as the radius shrinks.')

# ---------- Figure 3: orbit ----------
GM = 3.986e14; R = 6.371e6; rp = R + 500e3; ra = R + 3000e3
vp = math.sqrt(2 * GM * ra / (rp * (ra + rp))); va = rp * vp / ra
b = t(20, 26, 'An orbit: gravity is a central force, so rv_θ is constant', 'ti')
a_ = (rp + ra) / 2; e_ = (ra - rp) / (ra + rp); bb = a_ * math.sqrt(1 - e_ * e_)
S = 105 / a_
Fx, Fy = 300, 150            # focus (Earth center) on screen
cx = Fx - (a_ - rp) * S       # ellipse center: perigee to the left? put perigee on the right
cx = Fx + (a_ - rp) * S * -1
# perigee on the right: center is left of focus by (a - rp)... focus right of center
cx = Fx - (a_ - rp) * S
b += '<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="none" stroke="#2dd4bf" stroke-width="2"/>' % (cx, Fy, a_ * S, bb * S)
b += circle(Fx, Fy, R * S, 'fl') + '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="none" stroke="#38bdf8" stroke-width="1.2"/>' % (Fx, Fy, R * S) + t(Fx, Fy + 4, 'Earth', 'sm', 'middle')
Pp = (cx + a_ * S, Fy); Pa = (cx - a_ * S, Fy)
b += circle(Pp[0], Pp[1], 5, 'dt2') + carrow(Pp[0], Pp[1], Pp[0], Pp[1] - 70, AMB) + ct(Pp[0] + 8, Pp[1] - 50, 'v_p = %.2f km/s' % (vp / 1000), AMB, 'start', 11)
b += circle(Pa[0], Pa[1], 5, 'dt2') + carrow(Pa[0], Pa[1], Pa[0], Pa[1] + 50, AMB) + ct(Pa[0] - 8, Pa[1] + 50, 'v_a = %.2f km/s' % (va / 1000), AMB, 'end', 11)
b += t(Pp[0] + 8, Pp[1] + 16, 'perigee', 'sm') + t(Pa[0] - 8, Pa[1] - 8, 'apogee', 'sm', 'end')
# swept sectors
def sector(th0, th1, cls):
    pts = [(Fx, Fy)]
    for i in range(21):
        th = th0 + (th1 - th0) * i / 20
        r = a_ * (1 - e_ * e_) / (1 + e_ * math.cos(th))
        pts.append((Fx + r * S * math.cos(th), Fy - r * S * math.sin(th)))
    return polygon(pts, cls)
b += sector(-0.45, 0.45, 'fl2')
def swept(c, h, n=400):
    # twice the area swept between angles c - h and c + h
    return sum((a_ * (1 - e_ * e_) / (1 + e_ * math.cos(c - h + 2 * h * (i + .5) / n))) ** 2 for i in range(n)) * 2 * h / n
lo, hi = 0.05, 0.45
for _ in range(50):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if swept(math.pi, mid) < swept(0, 0.45) else (lo, mid)
b += sector(math.pi - lo, math.pi + lo, 'fl2')
b += t(560, 90, 'equal areas in equal times', 'sm') + t(560, 116, 'r_p v_p = r_a v_a', 'ti') + t(560, 140, 'perigee %.0f km up' % ((rp - R) / 1000), 'sm') + t(560, 156, 'apogee %.0f km up' % ((ra - R) / 1000), 'sm')
fig3 = fig(4, svg(700, 290, 'An elliptical satellite orbit around Earth with speed arrows at perigee and apogee and two shaded sectors of equal area', b),
           'Gravity always points at Earth’s center, so the satellite’s angular momentum about it is constant. At perigee (closest) and apogee (farthest) the velocity is perpendicular to the radius, so r<sub>p</sub>v<sub>p</sub> = r<sub>a</sub>v<sub>a</sub>. The shaded sectors are swept in equal times: Kepler’s second law is conservation of angular momentum.')

# ---------- Figure 4: arm driven by a moment ----------
b = t(20, 26, 'Angular impulse: a moment applied over time', 'ti')
O4 = (170, 165); L4 = 105
b += '<circle cx="%d" cy="%d" r="%d" fill="none" stroke="#64748b" stroke-dasharray="4 4"/>' % (O4[0], O4[1], L4)
an = math.radians(35); E4 = (O4[0] + L4 * math.cos(an), O4[1] - L4 * math.sin(an))
b += line(O4[0], O4[1], E4[0], E4[1], 'c2') + circle(O4[0], O4[1], 6, 'body') + circle(E4[0], E4[1], 10, 'body') + t(E4[0] + 14, E4[1] - 8, '3.0 kg', 'sm')
b += '<path d="M%.1f,%.1f A30,30 0 1 0 %.1f,%.1f" fill="none" stroke="#f472b6" stroke-width="2"/>' % (O4[0] + 30, O4[1], O4[0], O4[1] + 30)
b += carrow(O4[0] - 3, O4[1] + 30, O4[0] + 6, O4[1] + 29, PINK, 2, 7) + ct(O4[0] - 34, O4[1] + 30, 'M = 4t', PINK, 'end', 11, True)
tx_, ty_ = -math.sin(an), -math.cos(an)
b += carrow(E4[0], E4[1], E4[0] + 60 * tx_, E4[1] + 60 * ty_, AMB) + ct(E4[0] + 64 * tx_ - 4, E4[1] + 64 * ty_, 'v', AMB, 'end', 13, True)
b += t(O4[0] + 40, O4[1] + 14, 'L = 0.60 m', 'sm')
ox, oy, w, hh = 400, 80, 240, 150
b += axes(ox, oy, w, hh, 't (s)', 'M (N·m)')
Xm = lambda tt: ox + tt / 3.5 * w; Ym = lambda M: oy + hh - M / 14 * hh
b += polygon([(Xm(0), Ym(0)), (Xm(3), Ym(12)), (Xm(3), Ym(0))], 'fl') + line(Xm(0), Ym(0), Xm(3), Ym(12), 'c3')
b += t(Xm(2.1), Ym(2.5), '∫M dt = 18 N·m·s', 'sm', 'middle') + t(Xm(3), oy + hh + 16, '3', 'sm', 'middle') + t(ox - 6, Ym(12) + 4, '12', 'sm', 'end')
fig4 = fig(2, svg(680, 285, 'A light arm pivoted at O carrying a 3 kilogram sphere, driven by a moment M = 4t, with a graph of the moment against time and the area shaded', b),
           'A moment about the fixed axis changes the angular momentum of the sphere. The angular impulse is the area under the M(t) graph; with the arm starting from rest, it equals the final mrv. The pin force at O passes through O and adds nothing.')

# ---------- numbers ----------
H1 = 2 * (3 * (-2) - 4 * 5)
T1 = 0.5 * 2 ** 2 / 0.8; T2 = 0.5 * 3.2 ** 2 / 0.5; dT = 0.5 * 0.5 * (3.2 ** 2 - 2 ** 2)
v4 = 18 / (3 * 0.6)

html = f'''<h4>What this module is for</h4>
<p>Linear momentum mv tells you how a particle’s velocity changes under a force. When the motion swings around a point, a pendulum, a satellite, a ball on a string, a sliding collar on a turning arm, it is often more useful to look at the <b>moment</b> of the momentum about that point. Its rate of change is set by the moment of the forces, and when the forces all pass through the point it does not change at all. That single fact explains why a figure skater spins faster when pulling in their arms, why planets move fastest when closest to the Sun, and why a puck speeds up when its string is pulled through a hole. This module sets up angular momentum for a single particle; Chapters 4 and 6 extend it to systems and rigid bodies.</p>
<p>By the end you should be able to compute the angular momentum of a particle about a point, apply the angular impulse-momentum equation, recognise central-force motion where angular momentum is conserved, and combine angular momentum with energy.</p>

<h4>1. Angular momentum</h4>
<p>The <b>angular momentum</b> of a particle about a fixed point O is the moment of its linear momentum about O:</p>
<div class="lb-eq">H_O = r × mv</div>
<p>where r is the position vector from O to the particle. Its magnitude is mv times the perpendicular distance d from O to the line of the velocity (Figure 1), just as the moment of a force is F times its moment arm. For motion in the x-y plane it points along z, with H_O = m(xv_y − yv_x), positive counter-clockwise. In polar coordinates only the transverse velocity component has a moment arm, so H_O = mrv_θ = mr²θ̇. The units are kg·m²/s (equivalently N·m·s).</p>
''' + fig1 + f'''

<h4>2. Rate of change: ΣM_O = Ḣ_O</h4>
<p>Differentiate H_O = r × mv. The first term is v × mv, which is zero because a vector crossed with itself vanishes. The second is r × m v̇ = r × ΣF, the moment of the resultant force about O:</p>
<div class="lb-eq">ΣM_O = Ḣ_O</div>
<p>This is the rotational form of ΣF = Ġ: the moment of the forces about a fixed point equals the rate of change of angular momentum about that point. It contains no new physics, only Newton’s second law, but it makes problems with rotation about a point much simpler.</p>

<h4>3. Angular impulse and momentum</h4>
<p>Integrating over a time interval gives the angular impulse-momentum principle:</p>
<div class="lb-eq">(H_O)₁ + ∫ ΣM_O dt = (H_O)₂</div>
<p>The integral is the <b>angular impulse</b>, the area under the graph of moment against time (Figure 2). For plane motion this is one scalar equation about the axis through O.</p>
''' + fig4 + f'''

<h4>4. Conservation of angular momentum and central forces</h4>
<p>If the resultant moment about O is zero over an interval, H_O does not change:</p>
<div class="lb-eq">(H_O)₁ = (H_O)₂ &nbsp;&nbsp;&nbsp;&nbsp; r₁(v_θ)₁ = r₂(v_θ)₂</div>
<p>The most important case is a <b>central force</b>, one that always points toward (or away from) a fixed point O. Its moment about O is zero, whatever its size. A string through a hole (Figure 3), a spring anchored at a fixed point, and gravity toward the center of a planet are all central forces. The particle then moves so that rv_θ stays constant: closer in, it goes round faster.</p>
''' + fig2 + f'''
<p>Angular momentum and energy are separate. In Figure 3 the string force does work as the radius shrinks, so the puck’s kinetic energy rises even though its angular momentum is constant. For an orbit (Figure 4), gravity is both central (H_O conserved) and conservative (T + V conserved), and the two together fix the orbit: at perigee and apogee the velocity is perpendicular to the radius, so r<sub>p</sub>v<sub>p</sub> = r<sub>a</sub>v<sub>a</sub>, and the energy equation provides the second relation.</p>
''' + fig3 + f'''
<p>Angular momentum about O is <b>not</b> conserved if the force is not directed through O, even if it does no work. A string wrapping around a fixed post is the classic trap: the string is always perpendicular to the motion, so the speed stays constant, but the string does not pass through the post’s center, so the angular momentum about that center steadily decreases.</p>

<h4>5. A method</h4>
<ol>
<li>Choose the fixed point O. Pick it where unknown forces act (a pin, a hole, a planet’s center) so their moments vanish.</li>
<li>Compute H_O at the two instants: mvd, or mrv_θ, or the cross product in components.</li>
<li>Find the angular impulse of the remaining forces about O, or check that it is zero.</li>
<li>Write (H_O)₁ + ∫ΣM_O dt = (H_O)₂. If another unknown remains (usually a speed component), add the energy equation.</li>
</ol>

<h4>6. Common mistakes</h4>
<ul>
<li>Taking moments about a point that moves. ΣM_O = Ḣ_O in this simple form needs O fixed (or the mass center, Chapter 4).</li>
<li>Using the full speed instead of the transverse component in rv_θ, or the distance to the particle instead of the perpendicular distance d in mvd.</li>
<li>Assuming kinetic energy is conserved because angular momentum is, or the other way round.</li>
<li>Calling a force central when it does not always pass through the same point (the wrapping string).</li>
<li>Getting the sense wrong in plane problems: choose counter-clockwise positive and keep to it for moments and angular momenta.</li>
</ul>

<h4>7. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · Computing H_O</b>A 2.0 kg particle is at (3, 4) m moving with v = 5i − 2j m/s. Find its angular momentum about the origin.
<p>H_O = m(xv_y − yv_x) = 2.0[(3)(−2) − (4)(5)] = <b>−{abs(H1)} kg·m²/s</b>, i.e. {abs(H1)} kg·m²/s clockwise (along −k).</p></div>
<div class="lb-ex"><b>Example 2 · Puck and hole</b>A 0.50 kg puck circles a hole at r = 0.80 m with v = 2.0 m/s. The string is pulled until r = 0.50 m. Find the new speed, the tension before and after, and the work done by the pull.
<p>The tension passes through the hole, so 0.80(2.0) = 0.50v₂ and v₂ = <b>3.20 m/s</b>. Circular motion needs T = mv²/r: before {T1:.1f} N, after <b>{T2:.2f} N</b>. Work done by the hand = ΔT = ½(0.50)(3.20² − 2.0²) = <b>{dT:.2f} J</b>.</p></div>
<div class="lb-ex"><b>Example 3 · Satellite</b>A satellite’s orbit has perigee 500 km and apogee 3000 km above the surface (R = 6371 km). At perigee it moves at {vp / 1000:.2f} km/s. Find its speed at apogee.
<p>r<sub>p</sub> = {rp / 1000:.0f} km, r<sub>a</sub> = {ra / 1000:.0f} km. At both points v is perpendicular to r, so v<sub>a</sub> = r<sub>p</sub>v<sub>p</sub>/r<sub>a</sub> = <b>{va / 1000:.2f} km/s</b>. Check with energy: ½v² − GM/r is {0.5 * vp ** 2 - GM / rp:.3e} J/kg at perigee and {0.5 * va ** 2 - GM / ra:.3e} J/kg at apogee, the same.</p></div>
<div class="lb-ex"><b>Example 4 · Arm driven by a moment</b>A 3.0 kg sphere on a light 0.60 m arm starts from rest in a horizontal plane. A moment M = 4t N·m (t in s) acts on the arm about the fixed pivot for 3.0 s. Find the sphere’s speed.
<p>Pivot forces pass through O. Angular impulse = ∫₀³ 4t dt = 2t² = 18 N·m·s. So 0 + 18 = mrv = 3.0(0.60)v and v = <b>{v4:.1f} m/s</b>.</p></div>
<div class="lb-ex"><b>Example 5 · A string wrapping on a post</b>A ball on a smooth table is tied to a string that wraps around a fixed vertical post as the ball circles it. The ball starts at 2.0 m/s with 1.0 m of free string. What is its speed when 0.4 m of string remains, and is its angular momentum about the post’s center conserved?
<p>The string is always perpendicular to the ball’s velocity, so it does no work: the speed stays <b>2.0 m/s</b>. But the string pulls along a tangent to the post, not through its center, so its moment about the center is not zero and H decreases, roughly in proportion to the free length (from about m(2.0)(1.0) to m(2.0)(0.4)). Energy is conserved here; angular momentum is not. Compare Example 2, where it is the other way round.</p></div>

<h4>8. Check yourself</h4>
<ul>
<li>What is the angular momentum about O of a particle moving straight toward O?</li>
<li>A comet’s distance from the Sun at aphelion is 30 times that at perihelion. Compare its speeds.</li>
<li>In Example 2, why does the tension rise much faster than the speed?</li>
<li>Why is the angular momentum of a pendulum bob about its pivot not conserved?</li>
<li>Show that conservation of H_O for a central force means the radius sweeps out equal areas in equal times.</li>
</ul>

<h4>Summary</h4>
<p>Angular momentum about a fixed point: H_O = r × mv, size mvd, plane form m(xv_y − yv_x), polar form mrv_θ = mr²θ̇. ΣM_O = Ḣ_O, and (H_O)₁ + ∫ΣM_O dt = (H_O)₂. If the moment about O vanishes, H_O is conserved; this happens for central forces (strings through a hole, gravity), giving r₁(v_θ)₁ = r₂(v_θ)₂ and Kepler’s equal-area law. Angular momentum and energy are independent: one can be conserved without the other.</p>
'''
finish('dyang', html)
