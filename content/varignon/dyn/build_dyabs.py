# builds dyabs.html: full chapter notes for Varignon Dynamics, Art. 5/3 (absolute motion analysis). Run from this folder.
import math
from figs import *

# ---------- Figure 1: rolling wheel and the cycloid ----------
b = t(20, 26, 'A wheel rolling without slipping: s = rθ', 'ti')
r = 45; y0 = 200
b += ground(30, 670, y0 + r)
cyc = [(60 + r * (th - math.sin(th)), y0 + r - r * (1 - math.cos(th))) for th in [i * 4 * math.pi / 200 for i in range(201)]]
b += poly(cyc, 'c3').replace('<polyline', '<polyline stroke-dasharray="5 4"')
for th, lab in ((0, ''), (math.pi * 1.35, 'later')):
    cx = 60 + r * th
    b += '<circle cx="%.1f" cy="%.1f" r="%d" fill="#1e293b" fill-opacity=".6" stroke="#94a3b8" stroke-width="1.5"/>' % (cx, y0, r)
    px, py = cx - r * math.sin(th), y0 + r * math.cos(th)
    b += line(cx, y0, px, py, 'ax') + circle(px, py, 4, 'dt') + circle(cx, y0, 3, 'dt2')
cx = 60 + r * math.pi * 1.35
b += carrow(cx, y0, cx + 60, y0, AMB) + ct(cx + 36, y0 + 18, 'v_O = rω', AMB, 'middle', 11, True)
b += '<path d="M%.1f,%.1f A22,22 0 0 1 %.1f,%.1f" fill="none" stroke="#a78bfa" stroke-width="1.8"/>' % (cx - 22, y0, cx, y0 - 22) + ct(cx - 26, y0 - 16, 'ω', VIO, 'end', 12, True)
b += dim(60, y0 + r + 22, cx, y0 + r + 22, 's = rθ (arc unrolled onto the ground)', '#94a3b8', ly=16, anchor='middle')
b += ct(60 + r * 3 * math.pi, y0 + 10, 'rim point path:', PINK, 'middle', 11) + ct(60 + r * 3 * math.pi, y0 + 24, 'a cycloid', PINK, 'middle', 11)
b += t(380, 50, 'Differentiate s = rθ:', 'sm') + t(380, 70, 'v_O = rω,  a_O = rα', 'ti') + t(560, 50, 'contact point: at rest', 'sm') + t(560, 66, 'top of wheel: speed 2v_O', 'sm')
fig1 = fig(1, svg(700, 290, 'A wheel rolling to the right along the ground at two positions, the cycloid path traced by a point on its rim, and the distance travelled equal to the arc unrolled', b),
           'Rolling without slipping means the distance the center moves equals the arc length that has touched the ground. Differentiating gives v<sub>O</sub> = rω and a<sub>O</sub> = rα. A point on the rim traces a cycloid: it stops for an instant each time it touches the ground and moves at twice the center speed at the top.')

# ---------- Figure 2: rod sliding on wall and floor ----------
b = t(20, 26, 'A rod sliding on a wall and a floor', 'ti')
O = (90, 230); L = 180; th = math.radians(40)
A = (O[0] + L * math.cos(th), O[1]); B = (O[0], O[1] - L * math.sin(th))
b += line(O[0], O[1], O[0] + 330, O[1], 'ax') + line(O[0], O[1], O[0], 40, 'ax')
for yy in range(50, 230, 12):
    b += line(O[0], yy, O[0] - 8, yy + 7, 'ax')
for xx in range(O[0] + 6, O[0] + 330, 12):
    b += line(xx, O[1], xx - 7, O[1] + 8, 'ax')
b += line(A[0], A[1], B[0], B[1], 'c2') + circle(A[0], A[1], 6, 'body') + circle(B[0], B[1], 6, 'body')
b += t(A[0] + 4, A[1] - 10, 'A', 'ti') + t(B[0] + 10, B[1] - 4, 'B', 'ti')
b += arcp(A[0], A[1], 34, 180 - 40, 180) + t(A[0] - 44, A[1] - 8, 'θ', 'sm', 'end')
b += dim(O[0], O[1] + 24, A[0], O[1] + 24, 'x = L cos θ', SKY, ly=16, anchor='middle')
b += dim(O[0] - 26, O[1], O[0] - 26, B[1], 'y = L sin θ', PINK, lx=-6, anchor='end')
b += carrow(A[0] + 8, A[1] - 22, A[0] + 58, A[1] - 22, SKY) + ct(A[0] + 62, A[1] - 18, 'ẋ', SKY, 'start', 13, True)
b += carrow(B[0] + 12, B[1] + 10, B[0] + 12, B[1] + 58, PINK) + ct(B[0] + 18, B[1] + 50, 'ẏ', PINK, 'start', 13, True)
b += t(B[0] + 120, B[1] - 4, 'L = 0.50 m', 'sm')
b += t(460, 80, 'Geometry first, then differentiate:', 'sm')
b += t(460, 100, '(ω = dθ/dt, α = dω/dt)', 'sm') + t(460, 122, 'ẋ = −Lω sin θ', 'ti') + t(460, 144, 'ẏ = Lω cos θ', 'ti')
b += t(460, 172, 'Again for accelerations:', 'sm') + t(460, 194, 'ẍ = −L(ω² cos θ + α sin θ)', 'ti') + t(460, 216, 'ÿ = L(−ω² sin θ + α cos θ)', 'ti')
fig2 = fig(2, svg(700, 280, 'A rod with end A on the floor and end B on a wall, at angle theta to the floor, with the coordinates of A and B written in terms of theta', b),
           'When the geometry links a position to an angle, write that relation and differentiate it with respect to time. The chain rule brings in θ̇, and a second differentiation brings in both θ̇² and θ̈. This is called absolute motion analysis because every coordinate is measured from fixed axes.')

# ---------- Figure 3: slider-crank geometry ----------
rc, lc = 0.10, 0.30
b = t(20, 26, 'Slider-crank: the piston position from the crank angle', 'ti')
S = 700
O3 = (110, 160); thc = math.radians(60)
Bp = (O3[0] + rc * S * math.cos(thc), O3[1] - rc * S * math.sin(thc))
xA = rc * math.cos(thc) + math.sqrt(lc ** 2 - (rc * math.sin(thc)) ** 2)
Ap = (O3[0] + xA * S, O3[1])
b += '<circle cx="%d" cy="%d" r="%.1f" fill="none" stroke="#64748b" stroke-dasharray="4 4"/>' % (O3[0], O3[1], rc * S)
b += line(O3[0], O3[1], Bp[0], Bp[1], 'c1') + line(Bp[0], Bp[1], Ap[0], Ap[1], 'c2')
b += rect(Ap[0] - 22, O3[1] - 16, 44, 32, 'body', 3) + line(Ap[0] - 60, O3[1] - 18, Ap[0] + 120, O3[1] - 18, 'ax') + line(Ap[0] - 60, O3[1] + 18, Ap[0] + 120, O3[1] + 18, 'ax')
b += circle(O3[0], O3[1], 6, 'body') + circle(Bp[0], Bp[1], 5, 'body') + circle(Ap[0], Ap[1], 5, 'body')
b += t(O3[0] - 10, O3[1] + 18, 'O', 'ti', 'end') + t(Bp[0] - 6, Bp[1] - 10, 'B', 'ti', 'end') + t(Ap[0], O3[1] - 24, 'A (piston)', 'sm', 'middle')
b += ct((O3[0] + Bp[0]) / 2 - 18, (O3[1] + Bp[1]) / 2, 'r', TEAL, 'end', 13, True) + ct((Bp[0] + Ap[0]) / 2, (Bp[1] + Ap[1]) / 2 - 10, 'l', AMB, 'middle', 13, True)
b += arcp(O3[0], O3[1], 26, 0, 60) + t(O3[0] + 30, O3[1] - 12, 'θ', 'sm')
b += dim(O3[0], O3[1] + 44, Ap[0], O3[1] + 44, 'x', '#94a3b8', ly=16, anchor='middle')
b += t(420, 210, 'x = r cos θ + √(l² − r² sin² θ)', 'ti') + t(420, 232, 'r = 0.10 m, l = 0.30 m', 'sm')
fig3 = fig(3, svg(700, 250, 'A crank OB of radius r and a connecting rod BA of length l driving piston A along a horizontal line through O', b),
           'The crank OB turns about O; the rod BA links it to the piston A, which moves on a fixed line through O. The triangle OBA gives the piston position x directly in terms of the crank angle θ, ready to be differentiated.')

# ---------- Figure 4: piston velocity vs crank angle ----------
w = 20.0
def xs(t_): return rc * math.cos(t_) + math.sqrt(lc ** 2 - (rc * math.sin(t_)) ** 2)
def vs(t_): return -rc * w * math.sin(t_) - rc ** 2 * w * math.sin(t_) * math.cos(t_) / math.sqrt(lc ** 2 - (rc * math.sin(t_)) ** 2)
b = t(20, 26, 'Piston velocity over one crank revolution (ω = 20 rad/s)', 'ti')
ox, oy, w_, hh = 70, 50, 560, 190
b += line(ox, oy, ox, oy + hh) + line(ox, oy + hh / 2, ox + w_, oy + hh / 2) + t(ox + w_, oy + hh / 2 + 16, 'crank angle θ (deg)', 'sm', 'end') + t(ox, oy - 8, 'ẋ (m/s)', 'ti')
X = lambda d: ox + d / 360 * w_; Y = lambda v: oy + hh / 2 - v / 2.6 * hh / 2
b += curve(lambda d: vs(math.radians(d)), 0, 360, X, Y, 180, 'c1')
b += curve(lambda d: -rc * w * math.sin(math.radians(d)), 0, 360, X, Y, 90, 'c2').replace('<polyline', '<polyline stroke-dasharray="5 4"')
for d in (90, 180, 270):
    b += t(X(d), oy + hh / 2 + 16, str(d), 'sm', 'middle')
for v in (-2, 2):
    b += t(ox - 8, Y(v) + 4, str(v), 'sm', 'end') + line(ox, Y(v), ox + w_, Y(v), 'gr')
b += circle(X(60), Y(vs(math.radians(60))), 4, 'dt2') + t(X(60) + 8, Y(vs(math.radians(60))) + 14, '%.2f m/s at 60°' % vs(math.radians(60)), 'sm')
b += t(X(200), Y(2.2), 'dashed: −rω sin θ (very long rod)', 'sm')
fig4 = fig(4, svg(700, 260, 'Graph of piston velocity against crank angle for a slider crank, slightly lopsided compared with a pure sine curve', b),
           'Differentiating x(θ) gives the piston velocity. It is zero at the two dead-center positions (0° and 180°) and is not a pure sine wave: the finite rod length makes the piston move faster in the half-turn nearer the crank. With a very long rod the motion approaches simple harmonic motion (dashed).')

# ---------- numbers ----------
w1 = 6 / 0.3; a1 = 2 / 0.3
xd2 = -0.5 * math.sin(math.radians(40)) * -2; yd2 = 0.5 * math.cos(math.radians(40)) * -2
x60 = xs(math.radians(60)); v60 = vs(math.radians(60))
vO5 = 0.3 * 0.4 / 0.4

html = f'''<h4>What this module is for</h4>
<p>Many mechanisms have a geometry that ties a position directly to an angle: a piston and a crank, a ladder sliding down a wall, a wheel rolling along a track, a cam and follower, a cable winding on a drum. When you can write that geometric relation, the velocities and accelerations follow by simply differentiating it with respect to time. This approach, <b>absolute motion analysis</b>, needs nothing beyond calculus and trigonometry, and it gives the motion as a formula for every position, not just one instant. It is the natural first step into general plane motion before the vector methods of the next modules.</p>
<p>By the end you should be able to set up a position relation from the geometry of a mechanism, differentiate it once and twice with the chain rule, handle rolling without slipping, and interpret the results over a full cycle.</p>

<h4>1. The method</h4>
<ol>
<li>Choose fixed reference axes and a variable that describes the configuration, usually an angle θ.</li>
<li>Use the geometry (triangles, arc lengths, the Pythagorean theorem, the law of cosines) to write the position of the point of interest as a function of θ.</li>
<li>Differentiate with respect to time. Every derivative of θ inside comes out through the chain rule: d/dt f(θ) = f′(θ) θ̇.</li>
<li>Differentiate again for accelerations, using the product rule on terms like sin θ · θ̇.</li>
<li>Substitute the values at the instant of interest.</li>
</ol>
<p>The power of the method is that one relation describes the whole motion. Its limit is that the geometry can get messy; for complicated linkages the relative-motion method (Art. 5/4 onward) is usually faster at a single instant.</p>

<h4>2. Rolling without slipping</h4>
<p>The most important constraint in rigid-body kinematics is a wheel that rolls without slipping on a fixed surface. As it turns through θ, every point of the arc rθ comes into contact with the ground in turn, so the center moves forward exactly that far (Figure 1):</p>
<div class="lb-eq">s_O = rθ &nbsp;&nbsp;⇒&nbsp;&nbsp; v_O = rω &nbsp;&nbsp;&nbsp;&nbsp; a_O = rα</div>
<p>These hold for the center O of a round wheel on a flat surface. The contact point has zero velocity at that instant (it neither slides nor lifts), the top of the wheel moves at 2v_O, and a point on the rim traces a cycloid. Rolling ties the wheel’s two motions together, so a rolling wheel has only one degree of freedom.</p>
''' + fig1 + f'''

<h4>3. Sliding rods and linkages</h4>
<p>For a rod of length L with one end on a floor and the other on a wall (Figure 2), the coordinates of the ends are x = L cos θ and y = L sin θ. Differentiating:</p>
<div class="lb-eq">ẋ = −L sin θ · θ̇ &nbsp;&nbsp;&nbsp;&nbsp; ẏ = L cos θ · θ̇</div>
<p>Notice the factor θ̇ in every term: the speeds of the two ends are tied to the rod’s angular velocity by the geometry. A second differentiation gives two kinds of terms, one in θ̇² (present even when the rod turns steadily) and one in θ̈.</p>
''' + fig2 + f'''

<h4>4. The slider-crank</h4>
<p>The slider-crank (Figure 3) is the heart of every piston engine, pump and compressor. The crank OB of radius r turns about O; the connecting rod BA of length l joins it to the piston A, which slides on a line through O. From the triangle OBA:</p>
<div class="lb-eq">x = r cos θ + √(l² − r² sin² θ)</div>
''' + fig3 + f'''
<p>Differentiating gives the piston velocity,</p>
<div class="lb-eq">ẋ = −rω sin θ − r²ω sin θ cos θ / √(l² − r² sin² θ)</div>
<p>The first term is what a very long rod would give: pure simple harmonic motion. The second is the correction for a finite rod, which makes the piston motion lopsided (Figure 4). The piston stops at θ = 0° and 180° (the dead-center positions) and moves fastest a little before θ = 90°. A Scotch yoke, in which a pin on the crank drives a slotted yoke, gives exactly x = r cos θ and so exact simple harmonic motion.</p>
''' + fig4 + f'''

<h4>5. Common mistakes</h4>
<ul>
<li>Forgetting the chain rule: d(cos θ)/dt = −sin θ · θ̇, not −sin θ.</li>
<li>Dropping the θ̇² term when differentiating a second time, or the θ̈ term when the rotation is not steady.</li>
<li>Using degrees in θ̇ or in arc length rθ. Use radians.</li>
<li>Applying v_O = rω to a wheel that slips, or to a point other than the center of a round wheel on a flat surface.</li>
<li>Getting the sign of θ̇ wrong. If θ is decreasing, θ̇ is negative, and the formulas take care of the directions.</li>
<li>Substituting the instant’s values before differentiating. Write the general relation first, then differentiate, then substitute.</li>
</ul>

<h4>6. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · Rolling wheel</b>A wheel of radius 0.30 m rolls without slipping with its center moving at 6.0 m/s and speeding up at 2.0 m/s². Find ω, α and the speed of the top of the wheel.
<p>ω = v_O/r = 6.0/0.30 = <b>{w1:.0f} rad/s</b>; α = a_O/r = 2.0/0.30 = <b>{a1:.2f} rad/s²</b>. The top point moves at 2v_O = <b>12 m/s</b>; the contact point is momentarily at rest.</p></div>
<div class="lb-ex"><b>Example 2 · Sliding rod</b>A 0.50 m rod slides with end A on the floor and end B on a wall (Figure 2). At θ = 40° the rod is falling with θ̇ = −2.0 rad/s. Find the velocities of A and B.
<p>ẋ = −0.50 sin 40°(−2.0) = <b>{xd2:.3f} m/s</b> (A moves away from the wall). ẏ = 0.50 cos 40°(−2.0) = <b>{yd2:.3f} m/s</b> (B moves down).</p></div>
<div class="lb-ex"><b>Example 3 · Scotch yoke</b>A Scotch yoke has a crank of 0.10 m turning at a constant 10 rad/s, so the yoke’s position is x = 0.10 cos θ. Find its maximum velocity and acceleration.
<p>ẋ = −0.10(10) sin θ, so the largest speed is <b>1.0 m/s</b> at θ = 90°. ẍ = −0.10(10)² cos θ (θ̈ = 0), so the largest acceleration is <b>10 m/s²</b> at the ends of the stroke, where the yoke is momentarily at rest.</p></div>
<div class="lb-ex"><b>Example 4 · Piston velocity</b>In Figure 3, r = 0.10 m, l = 0.30 m and the crank turns at a constant 20 rad/s counter-clockwise. Find the piston position and velocity at θ = 60°.
<p>x = 0.10 cos 60° + √(0.30² − 0.10² sin² 60°) = <b>{x60:.4f} m</b>. ẋ = −0.10(20) sin 60° − (0.10²)(20) sin 60° cos 60°/√(0.30² − 0.10² sin² 60°) = <b>{v60:.3f} m/s</b>, toward O. The long-rod estimate −rω sin θ = {-rc * w * math.sin(thc):.3f} m/s is {100 * abs(v60 - (-rc * w * math.sin(thc))) / abs(v60):.0f}% low.</p></div>
<div class="lb-ex"><b>Example 5 · Pulling a spool</b>A spool with hub radius 0.10 m and rim radius 0.30 m rolls without slipping on the floor. A rope wound on the hub leaves the top of the hub horizontally and is pulled at 0.40 m/s. How fast does the spool’s center move?
<p>The contact point is at rest, so a point at height h above the ground moves at hω. The rope leaves the hub at height 0.30 + 0.10 = 0.40 m, so 0.40 = 0.40ω and ω = 1.0 rad/s. The center, at height 0.30 m, moves at v_O = 0.30(1.0) = <b>{vO5:.2f} m/s</b>, slower than the rope, which winds off the hub as the spool rolls. (Instantaneous centers, Art. 5/5, make this kind of reasoning systematic.)</p></div>

<h4>7. Check yourself</h4>
<ul>
<li>A car with 0.32 m wheels travels at 25 m/s. How fast do the wheels turn, in rev/min?</li>
<li>In Figure 2, at what angle do the two ends of the rod move at the same speed?</li>
<li>Why does the slider-crank piston move faster in one half of the stroke than the other?</li>
<li>Write the position of a cam follower riding on a circular cam of radius R whose center is offset e from the shaft.</li>
<li>In Example 5, which way does the spool move if the rope leaves the bottom of the hub instead?</li>
</ul>

<h4>Summary</h4>
<p>Absolute motion analysis: write a position coordinate as a function of a configuration angle from the geometry, then differentiate with respect to time using the chain rule (velocities, with θ̇) and the product rule (accelerations, with θ̇² and θ̈). Rolling without slipping: s_O = rθ, v_O = rω, a_O = rα, contact point at rest. Slider-crank: x = r cos θ + √(l² − r² sin² θ); Scotch yoke: x = r cos θ (exact simple harmonic motion). Use radians, write the general relation before substituting values.</p>
'''
finish('dyabs', html)
