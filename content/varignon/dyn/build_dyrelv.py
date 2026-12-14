# builds dyrelv.html: full chapter notes for Varignon Dynamics, Art. 5/4 (relative velocity in rigid bodies). Run from this folder.
import math
from figs import *

# ---------- Figure 1: two points of a rigid body ----------
b = t(20, 26, 'Two points of a rigid body: A moves on a circle about B', 'ti')
B = (150, 190); A = (330, 100)
b += polygon([(B[0] - 30, B[1] + 20), (B[0] + 10, B[1] + 34), (A[0] + 34, A[1] + 10), (A[0] + 10, A[1] - 28), (B[0] - 40, B[1] - 20)], 'fl')
b += circle(B[0], B[1], 5, 'dt2') + t(B[0] - 10, B[1] + 18, 'B', 'ti', 'end') + circle(A[0], A[1], 5, 'dt2') + t(A[0] + 8, A[1] - 10, 'A', 'ti')
b += carrow(B[0], B[1], A[0] - 4, A[1] + 2, '#94a3b8', 1.4) + ct((A[0] + B[0]) / 2 + 8, (A[1] + B[1]) / 2 + 18, 'r_A/B', '#94a3b8', 'start', 12, True)
rr = math.hypot(A[0] - B[0], A[1] - B[1])
a0 = math.degrees(math.atan2(-(A[1] - B[1]), A[0] - B[0]))
b += arcp(B[0], B[1], rr, a0 - 12, a0 + 14, 'ax').replace('/>', ' stroke-dasharray="4 4"/>')
vB = (70, 10)
b += carrow(B[0], B[1], B[0] + vB[0], B[1] + vB[1], SKY) + ct(B[0] + vB[0] + 4, B[1] + vB[1] + 12, 'v_B', SKY, 'start', 12, True)
ux, uy = (A[0] - B[0]) / rr, (A[1] - B[1]) / rr
px, py = uy, -ux  # perpendicular (screen) for CCW rotation
L = 60
b += carrow(A[0], A[1], A[0] + vB[0], A[1] + vB[1], SKY, 1.6) + ct(A[0] + vB[0] + 4, A[1] + vB[1] + 4, 'v_B', SKY, 'start', 11)
E = (A[0] + vB[0], A[1] + vB[1])
b += carrow(E[0], E[1], E[0] + px * L, E[1] + py * L, PINK) + ct(E[0] + px * L + 6, E[1] + py * L, 'v_A/B = ω × r_A/B', PINK, 'start', 11, True)
b += carrow(A[0], A[1], E[0] + px * L, E[1] + py * L, AMB) + ct(A[0] - 6, A[1] - 40, 'v_A', AMB, 'end', 13, True)
b += '<path d="M%.1f,%.1f A24,24 0 1 0 %.1f,%.1f" fill="none" stroke="#a78bfa" stroke-width="1.6"/>' % (B[0] + 24, B[1], B[0], B[1] - 24) + ct(B[0] + 22, B[1] - 26, 'ω', VIO, 'start', 12, True)
b += t(470, 200, 'v_A = v_B + v_A/B', 'ti') + t(470, 222, '|v_A/B| = rω, perpendicular to AB', 'sm')
fig1 = fig(1, svg(700, 250, 'A rigid plate with points A and B; the velocity of A is the velocity of B plus a velocity perpendicular to the line AB of size r omega', b),
           'Seen by an observer moving with B but not turning, point A can only move on a circle about B, because the distance AB is fixed. So the velocity of A relative to B is perpendicular to AB with size rω. Adding the velocity of B gives the absolute velocity of A.')

# ---------- Figure 2: rolling wheel, velocities of rim points ----------
b = t(20, 26, 'Rolling wheel: v_P = v_O + ω × r_P/O', 'ti')
O = (230, 150); R = 80; vO = 60
b += ground(60, 420, O[1] + R)
b += '<circle cx="%d" cy="%d" r="%d" fill="#1e293b" stroke="#94a3b8" stroke-width="1.6"/>' % (O[0], O[1], R)
b += circle(O[0], O[1], 4, 'dt2') + carrow(O[0], O[1], O[0] + vO, O[1], AMB) + ct(O[0] + vO / 2, O[1] - 8, 'v_O', AMB, 'middle', 11, True)
for ang, lab in ((90, 'top: 2v_O'), (-90, 'contact: 0'), (0, 'front'), (180, 'back'), (45, '')):
    a = math.radians(ang)
    P = (O[0] + R * math.cos(a), O[1] - R * math.sin(a))
    rel = (vO * math.sin(a), vO * math.cos(a))   # ω × r for clockwise rolling to the right: magnitude R ω = vO
    v = (vO + rel[0], rel[1])
    b += circle(P[0], P[1], 4, 'dt')
    if math.hypot(*v) > 1:
        b += carrow(P[0], P[1], P[0] + v[0], P[1] + v[1], PINK)
    if lab:
        dx = 10 if ang in (0, 45) else (-10 if ang == 180 else 8)
        b += t(P[0] + dx, P[1] + (-10 if ang == 90 else (18 if ang == -90 else -8)), lab, 'sm', 'end' if ang == 180 else 'start')
b += t(470, 80, 'Rolling to the right, ω clockwise,', 'sm') + t(470, 96, 'v_O = rω.', 'sm')
b += t(470, 126, 'Each point: v_O plus a velocity rω', 'sm') + t(470, 142, 'perpendicular to its radius.', 'sm')
b += t(470, 172, 'All the arrows point at right angles', 'sm') + t(470, 188, 'to lines from the contact point,', 'sm') + t(470, 204, 'with length ∝ distance from it.', 'sm')
fig2 = fig(2, svg(700, 250, 'A wheel rolling on the ground with velocity arrows at the top, front, back, contact and a 45 degree point, each the sum of the center velocity and a rotation velocity', b),
           'Taking B as the center O, every rim point moves at v<sub>O</sub> plus rω perpendicular to its radius. At the top the two add (2v<sub>O</sub>); at the contact point they cancel (zero velocity, as rolling requires). The pattern hints at the next module: the wheel turns, for the moment, about its contact point.')

# ---------- Figure 3: slider-crank at 60 degrees ----------
rc, lc, w = 0.10, 0.30, 20.0
thc = math.radians(60)
Bx, By = rc * math.cos(thc), rc * math.sin(thc)
xA = Bx + math.sqrt(lc ** 2 - By ** 2)
rAB = (xA - Bx, -By)
vB = (-w * By, w * Bx)
wAB = -vB[1] / rAB[0]
vA = vB[0] - wAB * rAB[1]
b = t(20, 26, 'Slider-crank at θ = 60°: one vector equation, two unknowns', 'ti')
S = 700; O3 = (100, 170)
Bp = (O3[0] + Bx * S, O3[1] - By * S); Ap = (O3[0] + xA * S, O3[1])
b += line(O3[0], O3[1], Bp[0], Bp[1], 'c1') + line(Bp[0], Bp[1], Ap[0], Ap[1], 'c2')
b += rect(Ap[0] - 20, O3[1] - 14, 40, 28, 'body', 3) + circle(O3[0], O3[1], 6, 'body') + circle(Bp[0], Bp[1], 5, 'body') + circle(Ap[0], Ap[1], 4, 'body')
b += t(O3[0] - 10, O3[1] + 18, 'O', 'ti', 'end') + t(Bp[0] - 8, Bp[1] - 8, 'B', 'ti', 'end') + t(Ap[0] + 24, O3[1] + 4, 'A', 'ti')
b += '<path d="M%.1f,%.1f A22,22 0 0 0 %.1f,%.1f" fill="none" stroke="#2dd4bf" stroke-width="1.6"/>' % (O3[0] + 22, O3[1], O3[0], O3[1] - 22) + ct(O3[0] + 22, O3[1] - 18, '20 rad/s', TEAL, 'start', 10)
k = 30
b += carrow(Bp[0], Bp[1], Bp[0] + vB[0] * k, Bp[1] - vB[1] * k, SKY) + ct(Bp[0] + vB[0] * k - 4, Bp[1] - vB[1] * k - 6, 'v_B', SKY, 'end', 12, True)
b += carrow(Ap[0], O3[1] + 24, Ap[0] + vA * k, O3[1] + 24, AMB) + ct(Ap[0] + vA * k / 2, O3[1] + 42, 'v_A (horizontal)', AMB, 'middle', 11, True)
# vector polygon on the right
P0 = (560, 200); kk = 45
b += carrow(P0[0], P0[1], P0[0] + vB[0] * kk, P0[1] - vB[1] * kk, SKY) + ct(P0[0] + vB[0] * kk / 2 + 10, P0[1] - vB[1] * kk / 2 + 4, 'v_B', SKY, 'start', 11)
E = (P0[0] + vB[0] * kk, P0[1] - vB[1] * kk)
rel = (-wAB * rAB[1], wAB * rAB[0])
b += carrow(E[0], E[1], E[0] + rel[0] * kk, E[1] - rel[1] * kk, PINK) + ct(E[0] + rel[0] * kk - 6, E[1] - rel[1] * kk / 2, 'v_A/B ⊥ AB', PINK, 'end', 11)
b += carrow(P0[0], P0[1], P0[0] + vA * kk, P0[1], AMB) + ct(P0[0] + vA * kk / 2, P0[1] + 16, 'v_A', AMB, 'middle', 11)
b += t(440, 60, 'v_A = v_B + ω_AB × r_A/B', 'ti')
fig3 = fig(3, svg(700, 250, 'A slider crank at a crank angle of 60 degrees with the velocity of B perpendicular to the crank, the horizontal velocity of the piston A, and the vector triangle that relates them', b),
           'The crank gives v<sub>B</sub> perpendicular to OB. The piston can only move horizontally, and A moves relative to B perpendicular to the rod. Closing the triangle fixes both unknowns: the size of v<sub>A</sub> and the rod’s angular velocity.')

# ---------- Figure 4: gear between two racks ----------
b = t(20, 26, 'A gear between two moving racks', 'ti')
O4 = (300, 140); r4 = 60
b += rect(120, O4[1] - r4 - 18, 380, 16, 'body', 2) + rect(120, O4[1] + r4 + 2, 380, 16, 'body', 2)
for x in range(130, 500, 14):
    b += line(x, O4[1] - r4 - 2, x + 7, O4[1] - r4 - 2, 'ax') + line(x, O4[1] + r4 + 2, x + 7, O4[1] + r4 + 2, 'ax')
b += '<circle cx="%d" cy="%d" r="%d" fill="#1e293b" stroke="#94a3b8" stroke-width="1.6"/>' % (O4[0], O4[1], r4) + circle(O4[0], O4[1], 4, 'dt2')
b += carrow(520, O4[1] - r4 - 10, 600, O4[1] - r4 - 10, SKY) + ct(604, O4[1] - r4 - 6, '2.0 m/s', SKY, 'start', 11)
b += carrow(560, O4[1] + r4 + 10, 520, O4[1] + r4 + 10, PINK) + ct(564, O4[1] + r4 + 14, '1.0 m/s', PINK, 'start', 11)
b += carrow(O4[0], O4[1], O4[0] + 13, O4[1], AMB, 2, 6) + ct(O4[0] + 16, O4[1] - 6, 'v_O', AMB, 'start', 11, True)
b += carrow(O4[0], O4[1] - r4, O4[0] + 40, O4[1] - r4, SKY, 1.6, 6) + carrow(O4[0], O4[1] + r4, O4[0] - 20, O4[1] + r4, PINK, 1.6, 6)
b += col(O4[0] + 40, O4[1] - r4, O4[0] - 20, O4[1] + r4, '#64748b', 1, '4 3')
b += t(40, 236, 'Contact points share the rack speeds. Their velocity difference, 3.0 m/s across 0.20 m, gives ω = 15 rad/s.', 'sm')
fig4 = fig(4, svg(700, 250, 'A gear of radius 0.1 metres meshing with an upper rack moving right at 2 metres per second and a lower rack moving left at 1 metre per second', b),
           'Where teeth mesh, the gear and the rack move together. With the top of the gear at +2.0 m/s and the bottom at −1.0 m/s, the relative velocity of top to bottom is 3.0 m/s across the diameter, which fixes ω; the center moves at the average of the two, 0.5 m/s.')

# ---------- numbers ----------
vO1 = 6.0; w1 = 20.0; a45 = math.radians(45)
v1 = (vO1 + w1 * 0.3 * math.sin(a45), -w1 * 0.3 * math.cos(a45)); s1 = math.hypot(*v1)
# four-bar
w2 = -1 / 0.425; w3 = -2.5 * w2; vBx, vBy = -0.15 * w3, -0.1 * w3

html = f'''<h4>What this module is for</h4>
<p>Linkages, cranks, rolling wheels and gears are full of parts in general plane motion: they translate and rotate at the same time. Absolute motion analysis (Art. 5/3) handles them when the geometry is simple, but for a four-bar linkage or a mechanism with several moving links the position equations quickly get unwieldy. The relative-velocity method works at a single instant with one short vector equation per link, and it works for any planar mechanism. It is the workhorse of mechanism design.</p>
<p>By the end you should be able to write the relative-velocity equation for two points of a rigid body, solve it graphically or with vector algebra for two unknowns, and apply it to rolling wheels, slider-cranks, four-bar linkages and gears.</p>

<h4>1. Relative velocity of two points on a rigid body</h4>
<p>Take two points A and B of the same rigid body. From Art. 2/8, with translating (non-rotating) axes attached to B:</p>
<div class="lb-eq">v_A = v_B + v_A/B</div>
<p>Because the body is rigid, A stays the same distance r from B. So to an observer moving with B, A can only move on a <b>circle about B</b>, and its relative velocity is perpendicular to the line BA with size rω, where ω is the angular velocity of the body (Figure 1). In vector form:</p>
<div class="lb-eq">v_A = v_B + ω × r_A/B &nbsp;&nbsp;&nbsp;&nbsp; |v_A/B| = rω, perpendicular to AB</div>
''' + fig1 + f'''
<p>This is exactly the statement that general plane motion is a translation (with B) plus a rotation (about B). Any point can serve as B, and the body’s ω is the same whichever point you choose. In plane motion the equation is two scalar equations, so it can find <b>two unknowns</b>: usually one speed and ω, or two speeds whose directions are known.</p>

<h4>2. Rolling wheels</h4>
<p>For a wheel rolling without slipping, take B as the center O, whose velocity v_O = rω is known. Every point on the rim moves at v_O plus rω perpendicular to its radius (Figure 2). At the contact point the two cancel; at the top they add to 2v_O. A point on a rolling wheel never moves faster than twice the vehicle speed.</p>
''' + fig2 + f'''

<h4>3. Solving the equation</h4>
<p>Each vector in v_A = v_B + ω × r_A/B has a size and a direction. Usually you know v_B completely (from a crank or a known motion), the direction of v_A (a slider’s guide, or perpendicular to another link that pivots about a fixed point), and the direction of v_A/B (perpendicular to AB). The two unknown sizes come from closing the vector triangle (Figure 3), either:</p>
<ul>
<li><b>graphically or with trigonometry</b>: draw v_B, then lines in the known directions of v_A/B and v_A, and solve the triangle with the law of sines; or</li>
<li><b>with vector algebra</b>: write ω = ωk and r_A/B = xi + yj, so ω × r_A/B = ω(−yi + xj), and equate i and j components.</li>
</ul>
<p>The vector method is mechanical and keeps the signs straight: a positive ω is counter-clockwise, a negative one clockwise.</p>
''' + fig3 + f'''

<h4>4. Linkages and gears</h4>
<p>For a mechanism with several links, apply the equation to one link at a time, starting from the link whose motion is given and working outward through the pins. A pin joining two links has one velocity, common to both, which carries the information from one link to the next. In a four-bar linkage, the crank gives the velocity of the first moving pin; the coupler relates it to the second pin; and the rocker, pivoting about a fixed point, fixes that pin’s direction.</p>
<p>Gears and racks (Figure 4) use the same idea at the contact: where teeth mesh, the two bodies have the same velocity along the pitch line. A gear between two racks moving at different speeds both translates and rotates.</p>
''' + fig4 + f'''

<h4>5. Common mistakes</h4>
<ul>
<li>Drawing v_A/B along AB instead of perpendicular to it. Rigid-body relative motion is always perpendicular to the line joining the points.</li>
<li>Using different values of ω for different pairs of points on the same link.</li>
<li>Getting the sign of the cross product wrong. With ω = ωk, k × i = j and k × j = −i.</li>
<li>Assuming the coupler of a linkage has the crank’s angular velocity.</li>
<li>Using v = rω with r measured from the center of a rolling wheel to find the speed of a rim point. That gives only the relative part; add v_O.</li>
<li>Expecting the equation to give three unknowns. In plane motion each relative-velocity equation gives two.</li>
</ul>

<h4>6. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · Point on a rolling wheel</b>A wheel of radius 0.30 m rolls to the right with v_O = 6.0 m/s. Find the velocity of the rim point at 45° above the front of the wheel.
<p>ω = v_O/r = 20 rad/s clockwise, ω = −20k. r_P/O = 0.30(cos 45° i + sin 45° j) = 0.212i + 0.212j. ω × r = −20k × (0.212i + 0.212j) = 4.24i − 4.24j. v_P = 6.0i + 4.24i − 4.24j = <b>{v1[0]:.2f}i {v1[1]:.2f}j m/s</b>, speed {s1:.2f} m/s. (Check: the distance from the contact point is 2r cos 22.5° = {2 * 0.3 * math.cos(math.radians(22.5)):.3f} m, and {2 * 0.3 * math.cos(math.radians(22.5)):.3f} × 20 = {2 * 0.3 * math.cos(math.radians(22.5)) * 20:.2f} m/s.)</p></div>
<div class="lb-ex"><b>Example 2 · Slider-crank at 60°</b>A crank OB = 0.10 m turns at 20 rad/s counter-clockwise; the rod BA = 0.30 m drives a piston A on the horizontal line through O. Find v_A and ω_AB at θ = 60° (Figure 3).
<p>r_B = 0.050i + 0.0866j m, so v_B = 20k × r_B = {vB[0]:.3f}i + {vB[1]:.3f}j m/s. A is at x = {xA:.4f} m, so r_A/B = {rAB[0]:.4f}i − {abs(rAB[1]):.4f}j. Then v_A i = v_B + ω_AB k × r_A/B = ({vB[0]:.3f} + {abs(rAB[1]):.4f}ω_AB)i + ({vB[1]:.3f} + {rAB[0]:.4f}ω_AB)j. j: ω_AB = <b>{wAB:.2f} rad/s</b> (clockwise). i: v_A = <b>{vA:.3f} m/s</b> (toward O), the same value the absolute method gave in Art. 5/3.</p></div>
<div class="lb-ex"><b>Example 3 · Crank vertical</b>In the same slider-crank, the crank is vertical with B directly above O. Find ω_AB and v_A.
<p>v_B = 0.10(20) = 2.0 m/s to the left. r_A/B = 0.283i − 0.100j. v_A i = −2.0i + ω_AB(0.100i + 0.283j). The j equation gives ω_AB = 0, so v_A = <b>2.0 m/s to the left</b>: at this instant the rod translates, and every point on it has the same velocity.</p></div>
<div class="lb-ex"><b>Example 4 · Four-bar linkage</b>Crank O₁A (0.10 m) is vertical and turns at 10 rad/s counter-clockwise, so A is at (0, 0.10) m. The coupler joins A to B at (0.25, 0.15) m, and the rocker joins B to the fixed pivot O₂ at (0.35, 0). Find the angular velocities of the coupler and rocker.
<p>v_A = 10k × 0.10j = −1.0i m/s. Coupler: r_B/A = 0.25i + 0.05j, so v_B = −1.0i + ω₂(−0.05i + 0.25j). Rocker: r_B/O₂ = −0.10i + 0.15j, so v_B = ω₃(−0.15i − 0.10j). Equating: i: −1.0 − 0.05ω₂ = −0.15ω₃; j: 0.25ω₂ = −0.10ω₃. So ω₂ = <b>{w2:.2f} rad/s</b> (coupler, clockwise) and ω₃ = <b>{w3:.2f} rad/s</b> (rocker, counter-clockwise); v_B = ({vBx:.3f}, {vBy:.3f}) m/s.</p></div>
<div class="lb-ex"><b>Example 5 · Gear between two racks</b>A gear of radius 0.10 m meshes with an upper rack moving right at 2.0 m/s and a lower rack moving left at 1.0 m/s (Figure 4). Find the gear’s angular velocity and the velocity of its center.
<p>Top: v_T = 2.0i; bottom: v_Bot = −1.0i. v_T = v_Bot + ω × r_T/Bot with r_T/Bot = 0.20j: 2.0i = −1.0i + ω(−0.20)i, so ω = −15 rad/s: <b>15 rad/s clockwise</b>. Center: v_O = v_Bot + ω × 0.10j = −1.0i + 1.5i = <b>0.50 m/s to the right</b>.</p></div>

<h4>7. Check yourself</h4>
<ul>
<li>Why must the velocities of two points on a rigid body have equal components along the line joining them?</li>
<li>A bicycle moves at 8 m/s. What is the speed of a point on the tire level with the hub, at the front?</li>
<li>In a slider-crank, at which crank angles is the rod’s angular velocity zero? Largest?</li>
<li>Can a link have zero angular velocity while both of its ends are moving? Give an example.</li>
<li>In Example 5, what rack speeds would make the gear spin without its center moving?</li>
</ul>

<h4>Summary</h4>
<p>For two points of a rigid body, v_A = v_B + ω × r_A/B: point A moves relative to B on a circle, so v_A/B = rω perpendicular to AB. Each such equation in plane motion gives two scalar equations, solvable for two unknowns by the vector triangle or by components (ω × (xi + yj) = ω(−yi + xj)). Rolling wheels: v_P = v_O + ω × r_P/O, with zero at the contact and 2v_O at the top. Work through linkages link by link via the shared pin velocities; meshing teeth share their pitch-line velocity.</p>
'''
finish('dyrelv', html)
