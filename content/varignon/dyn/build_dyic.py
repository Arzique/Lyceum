# builds dyic.html: full chapter notes for Varignon Dynamics, Art. 5/5 (instantaneous center of zero velocity). Run from this folder.
import math
from figs import *

def perp_line(P, v, L1, L2, color='#64748b'):
    n = (-v[1], v[0]); m = math.hypot(*n); n = (n[0] / m, n[1] / m)
    return col(P[0] - n[0] * L1, P[1] - n[1] * L1, P[0] + n[0] * L2, P[1] + n[1] * L2, color, 1, '5 4')

# ---------- Figure 1: locating C ----------
b = t(20, 26, 'Finding the instantaneous center C from two velocity directions', 'ti')
C = (120, 220)
A = (300, 205); Bp = (235, 100)
w = 0.36
def vel(P):
    rx, ry = P[0] - C[0], P[1] - C[1]
    return (ry * w, -rx * w)   # CCW rotation about C on screen (y down)
b += polygon([(A[0] + 20, A[1] + 16), (Bp[0] + 24, Bp[1] - 16), (Bp[0] - 26, Bp[1] - 6), (A[0] - 30, A[1] + 6)], 'fl')
for P, lab in ((A, 'A'), (Bp, 'B')):
    v = vel(P)
    b += line(C[0], C[1], P[0], P[1], 'ax', '5 4')
    b += carrow(P[0], P[1], P[0] + v[0], P[1] + v[1], AMB) + ct(P[0] + v[0] + 4, P[1] + v[1] - 4, 'v_' + lab, AMB, 'start', 12, True)
    b += circle(P[0], P[1], 5, 'dt2') + t(P[0] + 8, P[1] + 16, lab, 'ti')
P = (290, 130); v = vel(P)
b += carrow(P[0], P[1], P[0] + v[0], P[1] + v[1], PINK, 1.8) + circle(P[0], P[1], 4, 'dt') + ct(P[0] + v[0] + 4, P[1] + v[1], 'any point P', PINK, 'start', 11)
b += line(C[0], C[1], P[0], P[1], 'ax', '2 3')
b += circle(C[0], C[1], 7, 'body') + line(C[0] - 7, C[1], C[0] + 7, C[1], 'c3') + line(C[0], C[1] - 7, C[0], C[1] + 7, 'c3') + ct(C[0] - 10, C[1] + 4, 'C', PINK, 'end', 14, True)
b += t(440, 80, 'Lines perpendicular to v_A and', 'sm') + t(440, 96, 'v_B meet at C, where v = 0.', 'sm')
b += t(440, 126, 'For the moment the body turns', 'sm') + t(440, 142, 'about C:', 'sm')
b += t(440, 166, 'v_P = ω · (distance CP)', 'ti') + t(440, 188, 'v_P ⊥ CP', 'ti')
b += t(440, 216, 'ω = v_A / CA = v_B / CB', 'ti')
fig1 = fig(1, svg(700, 250, 'A rigid plate with points A and B; lines through A and B perpendicular to their velocities meet at the instantaneous center C, and every point moves perpendicular to its line from C', b),
           'Draw a line through A perpendicular to v<sub>A</sub>, and one through B perpendicular to v<sub>B</sub>. They meet at C, the instantaneous center of zero velocity. For velocities at that instant, the body behaves as if pinned at C: every point moves perpendicular to its line from C, at a speed proportional to its distance.')

# ---------- Figure 2: special cases ----------
b = t(20, 26, 'Special cases', 'ti')
# (a) rolling wheel
b += t(30, 56, '(a) rolling wheel: C at contact', 'sm')
O = (110, 150); R = 50
b += ground(30, 210, O[1] + R) + '<circle cx="%d" cy="%d" r="%d" fill="#1e293b" stroke="#94a3b8" stroke-width="1.5"/>' % (O[0], O[1], R)
Cw = (O[0], O[1] + R)
b += circle(Cw[0], Cw[1], 5, 'dt2') + ct(Cw[0] + 8, Cw[1] + 16, 'C', PINK, 'start', 12, True)
for ang in (90, 0, 180, 45):
    a = math.radians(ang); P = (O[0] + R * math.cos(a), O[1] - R * math.sin(a))
    rx, ry = P[0] - Cw[0], P[1] - Cw[1]; k = 0.55
    b += carrow(P[0], P[1], P[0] - ry * k, P[1] + rx * k, AMB, 1.6, 6)
b += carrow(O[0], O[1], O[0] + R * 0.55, O[1], AMB, 1.6, 6)
# (b) parallel velocities, opposite
b += t(250, 56, '(b) parallel, opposite: C between', 'sm')
x0 = 300; yA, yB = 90, 210
b += line(x0, yA, x0, yB, 'c2') + circle(x0, yA, 4, 'body') + circle(x0, yB, 4, 'body')
b += carrow(x0, yA, x0 + 60, yA, AMB, 1.6, 6) + carrow(x0, yB, x0 - 20, yB, AMB, 1.6, 6)
yC = yA + (yB - yA) * 60 / 80
b += col(x0 + 60, yA, x0 - 20, yB, '#64748b', 1, '4 3') + circle(x0, yC, 5, 'dt2') + ct(x0 + 8, yC + 4, 'C', PINK, 'start', 12, True)
# (c) translation
b += t(470, 56, '(c) parallel, equal: C at infinity', 'sm')
x1 = 520
b += line(x1, yA, x1 + 40, yB, 'c2') + circle(x1, yA, 4, 'body') + circle(x1 + 40, yB, 4, 'body')
b += carrow(x1, yA, x1 + 60, yA, AMB, 1.6, 6) + carrow(x1 + 40, yB, x1 + 100, yB, AMB, 1.6, 6)
b += t(470, 236, 'ω = 0: instant of translation', 'sm')
fig2 = fig(2, svg(700, 250, 'Three cases: a rolling wheel with its instantaneous center at the contact point, a bar whose ends move in opposite parallel directions with the center between them, and a bar whose ends have equal parallel velocities so the center is at infinity', b),
           'When the two velocities are parallel, the perpendiculars do not meet, so join the tips of the velocity vectors instead: C lies where that line crosses AB. Opposite velocities put C between the points; equal velocities put it at infinity, which means the body is translating for that instant.')

# ---------- Figure 3: ladder ----------
b = t(20, 26, 'A rod sliding on a floor and wall', 'ti')
Oo = (90, 230); L = 170; th = math.radians(50)
A3 = (Oo[0] + L * math.cos(th), Oo[1]); B3 = (Oo[0], Oo[1] - L * math.sin(th))
b += line(Oo[0], Oo[1], Oo[0] + 300, Oo[1], 'ax') + line(Oo[0], Oo[1], Oo[0], 40, 'ax')
for yy in range(50, 230, 12):
    b += line(Oo[0], yy, Oo[0] - 8, yy + 7, 'ax')
for xx in range(Oo[0] + 6, Oo[0] + 300, 12):
    b += line(xx, Oo[1], xx - 7, Oo[1] + 8, 'ax')
b += line(A3[0], A3[1], B3[0], B3[1], 'c2') + circle(A3[0], A3[1], 5, 'body') + circle(B3[0], B3[1], 5, 'body')
C3 = (A3[0], B3[1])
b += col(A3[0], A3[1], C3[0], C3[1] - 14, '#64748b', 1, '5 4') + col(B3[0], B3[1], C3[0] + 14, C3[1], '#64748b', 1, '5 4')
b += circle(C3[0], C3[1], 6, 'dt2') + ct(C3[0] + 10, C3[1] - 6, 'C', PINK, 'start', 14, True)
b += carrow(A3[0], A3[1] - 10, A3[0] + 56, A3[1] - 10, AMB) + ct(A3[0] + 60, A3[1] - 6, 'v_A = 1.5 m/s', AMB, 'start', 11)
b += carrow(B3[0] + 12, B3[1], B3[0] + 12, B3[1] + 47, AMB) + ct(B3[0] + 18, B3[1] + 46, 'v_B', AMB, 'start', 12, True)
b += t(A3[0] + 4, A3[1] - 100, 'CA = L sin θ', 'sm') + t((B3[0] + C3[0]) / 2, C3[1] - 10, 'CB = L cos θ', 'sm', 'middle')
b += t(A3[0] - 34, A3[1] - 8, 'θ', 'sm')
b += t(460, 90, 'ω = v_A / CA', 'ti') + t(460, 114, 'v_B = CB · ω', 'ti')
b += t(460, 146, 'L = 1.2 m, θ = 50°:', 'sm') + t(460, 162, 'ω = 1.5/0.919 = 1.63 rad/s', 'sm') + t(460, 178, 'v_B = 0.771 × 1.63 = 1.26 m/s', 'sm')
b += t(460, 206, 'Midpoint G: CG = L/2 always,', 'sm') + t(460, 222, 'so v_G = ωL/2.', 'sm')
fig3 = fig(3, svg(700, 260, 'A rod with its lower end on the floor and upper end on a wall; the vertical through the lower end and the horizontal through the upper end meet at the instantaneous center', b),
           'End A moves horizontally, so the perpendicular to v<sub>A</sub> is the vertical through A; end B moves vertically, so its perpendicular is the horizontal through B. They meet at C, a corner of the rectangle with diagonal AB. Distances from C give the speeds directly.')

# ---------- Figure 4: slider crank via IC ----------
rc, lc, ww = 0.10, 0.30, 20.0
thc = math.radians(60)
Bx, By = rc * math.cos(thc), rc * math.sin(thc)
xA = Bx + math.sqrt(lc ** 2 - By ** 2)
Cx, Cy = xA, xA * math.tan(thc)
BC = math.hypot(Cx - Bx, Cy - By); wAB = rc * ww / BC; vA = Cy * wAB
b = t(20, 26, 'Slider-crank at θ = 60°: the connecting rod’s instantaneous center', 'ti')
S = 280; O4 = (90, 240)
P = lambda x, y: (O4[0] + x * S, O4[1] - y * S)
Bq = P(Bx, By); Aq = P(xA, 0); Cq = P(Cx, Cy)
b += line(O4[0] - 20, O4[1], O4[0] + 260, O4[1], 'ax')
b += line(O4[0], O4[1], Bq[0], Bq[1], 'c1') + line(Bq[0], Bq[1], Aq[0], Aq[1], 'c2')
b += col(Bq[0], Bq[1], Cq[0], Cq[1], '#64748b', 1, '5 4') + col(Aq[0], Aq[1], Cq[0], Cq[1], '#64748b', 1, '5 4')
b += circle(O4[0], O4[1], 5, 'body') + circle(Bq[0], Bq[1], 4, 'body') + rect(Aq[0] - 14, Aq[1] - 10, 28, 20, 'body', 3)
b += circle(Cq[0], Cq[1], 6, 'dt2') + ct(Cq[0] + 10, Cq[1] + 4, 'C (rod AB)', PINK, 'start', 12, True)
b += t(O4[0] - 8, O4[1] + 16, 'O', 'ti', 'end') + t(Bq[0] - 6, Bq[1] - 6, 'B', 'ti', 'end') + t(Aq[0] + 18, Aq[1] + 16, 'A', 'ti')
b += t(Cq[0] - 70, (Cq[1] + Aq[1]) / 2, 'line OB extended', 'sm', 'end')
b += t(Aq[0] + 8, (Cq[1] + Aq[1]) / 2 + 30, 'vertical through A', 'sm')
b += t(400, 120, 'v_B = rω = 2.0 m/s', 'ti') + t(400, 142, 'CB = %.4f m' % BC, 'sm') + t(400, 164, 'ω_AB = v_B / CB = %.2f rad/s' % wAB, 'ti')
b += t(400, 186, 'CA = %.4f m' % Cy, 'sm') + t(400, 208, 'v_A = CA · ω_AB = %.3f m/s' % vA, 'ti')
fig4 = fig(4, svg(700, 260, 'A slider crank at 60 degrees; the line of the crank extended and the vertical through the piston meet far above at the instantaneous center of the connecting rod', b),
           'v<sub>B</sub> is perpendicular to the crank, so the perpendicular to it is the crank line itself, extended. v<sub>A</sub> is horizontal, so its perpendicular is the vertical through A. C is often far outside the mechanism, and it belongs to one link: here, the rod AB.')

# ---------- numbers ----------
CA1 = 1.2 * math.sin(math.radians(50)); w1 = 1.5 / CA1; vB1 = 1.2 * math.cos(math.radians(50)) * w1
a4 = 0.75

html = f'''<h4>What this module is for</h4>
<p>The relative-velocity method of Art. 5/4 works for any mechanism, but there is often a faster way to see what a link is doing at an instant. At any moment, a body in plane motion is turning about some point whose velocity is zero. Find that point, and every velocity on the body follows from a single multiplication, just as for a body pinned at a fixed axis. This point, the <b>instantaneous center of zero velocity</b>, gives quick answers, clear pictures of how a mechanism moves, and a useful check on vector calculations.</p>
<p>By the end you should be able to locate the instantaneous center from two velocity directions, handle the special cases (rolling, parallel velocities, translation), use it to find angular velocities and point velocities, and know why it cannot be used for accelerations.</p>

<h4>1. The idea</h4>
<p>Take a body in plane motion with angular velocity ω ≠ 0. From v_P = v_A + ω × r_P/A, there is always exactly one point (on the body or on its imaginary extension) whose velocity is zero. Call it C. Using C as the reference point,</p>
<div class="lb-eq">v_P = ω × r_P/C &nbsp;&nbsp;&nbsp;&nbsp; v_P = ω · CP, perpendicular to CP</div>
<p>So at that instant every point moves as if the body were rotating about a fixed pin at C. The velocities of all points are perpendicular to their lines from C and proportional to their distances from C.</p>

<h4>2. Locating C</h4>
<p>Because each velocity is perpendicular to the line from C, C lies on the line through any point drawn perpendicular to that point’s velocity. Two such lines fix it (Figure 1):</p>
<ol>
<li>Through point A, draw a line perpendicular to v_A.</li>
<li>Through point B, draw a line perpendicular to v_B.</li>
<li>C is where they cross. Then ω = v_A/CA = v_B/CB, and the sense of rotation follows from the direction of either velocity.</li>
</ol>
<p>You only need the directions of the two velocities and the size of one of them.</p>
''' + fig1 + f'''
<p>Special cases (Figure 2):</p>
<ul>
<li><b>Rolling without slipping</b>: the contact point has zero velocity, so C is the contact point. This is why the top of a wheel moves at 2v_O: it is twice as far from C as the center is.</li>
<li><b>Parallel velocities perpendicular to AB</b>: the perpendicular lines coincide. Instead, C lies on AB where it meets the line joining the tips of v_A and v_B (drawn to scale). Opposite senses put C between A and B; the same sense puts it outside.</li>
<li><b>Equal parallel velocities</b>: the line through the tips is parallel to AB and never meets it. C is “at infinity” and ω = 0: the body is translating for an instant.</li>
</ul>
''' + fig2 + f'''

<h4>3. Using C for velocities</h4>
<p>Once C is located, the speed of any point P is ω times CP, and its direction is perpendicular to CP, in the sense of the rotation. For the rod sliding on a wall and floor (Figure 3), C is at the corner of the rectangle whose diagonal is the rod; its midpoint is always a distance L/2 from C, so it moves at ωL/2 on a circle about the corner of the wall and floor.</p>
''' + fig3 + f'''
<p>In a mechanism, each link has its own instantaneous center. For the connecting rod of a slider-crank (Figure 4), the velocity of the crank pin B is perpendicular to the crank, so the perpendicular through B is the crank line itself; the piston moves horizontally, so the perpendicular through A is vertical. The two meet well above the mechanism. Finding the centers link by link is often the quickest way to see how fast each part moves.</p>
''' + fig4 + f'''

<h4>4. C is not a fixed pin</h4>
<p>The instantaneous center is a point of zero <b>velocity</b> at one instant only. In general it moves from instant to instant, and its <b>acceleration is not zero</b>. The contact point of a wheel rolling at constant speed, for example, has an acceleration rω² directed up toward the center. So never use C as the reference point for accelerations: a_P = α × r_P/C − ω²r_P/C is wrong in general. Use the relative-acceleration equation (Art. 5/6) instead.</p>
<p>As the body moves, C traces a path in space (the space centrode) and a path on the body (the body centrode); the body centrode rolls without slipping on the space centrode. For a rolling wheel these are the ground and the rim. This picture is the basis of some mechanism design methods, though you will rarely need it in problems.</p>

<h4>5. Common mistakes</h4>
<ul>
<li>Using the instantaneous center to compute accelerations.</li>
<li>Using one link’s instantaneous center for a different link. Each link has its own.</li>
<li>Drawing lines along the velocities instead of perpendicular to them.</li>
<li>Measuring distances from C to the wrong point, or forgetting that C can lie well outside the body.</li>
<li>Concluding C does not exist when the velocities are parallel. Use the tip-line construction, or recognise translation.</li>
<li>Getting the rotation sense wrong. Look at one velocity: it must point in the direction a pin at C would turn that point.</li>
</ul>

<h4>6. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · Sliding rod</b>A 1.2 m rod AB has end A sliding on the floor at 1.5 m/s to the right and end B sliding down a wall; the rod makes 50° with the floor (Figure 3). Find ω and v_B.
<p>C is at the intersection of the vertical through A and the horizontal through B. CA = 1.2 sin 50° = {CA1:.3f} m, so ω = 1.5/{CA1:.3f} = <b>{w1:.2f} rad/s</b> (counter-clockwise for this picture, with A to the right of the wall). CB = 1.2 cos 50° = {1.2 * math.cos(math.radians(50)):.3f} m, so v_B = <b>{vB1:.2f} m/s</b> down.</p></div>
<div class="lb-ex"><b>Example 2 · Rolling wheel</b>A wheel of radius 0.30 m rolls with its center at 6.0 m/s. Find the speed of the rim point 45° above the front.
<p>C is the contact point and ω = 6.0/0.30 = 20 rad/s. The distance from C to the point is 2r cos 22.5° = {2 * 0.3 * math.cos(math.radians(22.5)):.3f} m, so v = <b>{2 * 0.3 * math.cos(math.radians(22.5)) * 20:.2f} m/s</b>, perpendicular to that line: the same answer as the vector calculation in Art. 5/4, in one line.</p></div>
<div class="lb-ex"><b>Example 3 · Slider-crank</b>For the slider-crank of Figure 4 (r = 0.10 m, l = 0.30 m, ω = 20 rad/s, θ = 60°), find ω_AB and v_A.
<p>A is at x = {xA:.4f} m. C lies on the crank line extended, y = x tan 60°, directly above A: C = ({Cx:.4f}, {Cy:.4f}) m. CB = <b>{BC:.4f} m</b>, so ω_AB = 2.0/{BC:.4f} = <b>{wAB:.2f} rad/s</b>. CA = {Cy:.4f} m, so v_A = {Cy:.4f} × {wAB:.2f} = <b>{vA:.3f} m/s</b>, agreeing with Arts. 5/3 and 5/4.</p></div>
<div class="lb-ex"><b>Example 4 · Parallel velocities</b>A vertical bar AB of length 1.0 m has end A moving right at 3.0 m/s and end B moving left at 1.0 m/s. Find ω and the point with zero velocity.
<p>The line joining the tips of the velocity vectors crosses AB where the speeds are in proportion to the distances: CA/3.0 = CB/1.0 with CA + CB = 1.0 m, so CA = <b>{a4:.2f} m</b> (C is 0.75 m from A, 0.25 m from B). ω = 3.0/0.75 = <b>4.0 rad/s</b>.</p></div>
<div class="lb-ex"><b>Example 5 · Spool and rope</b>A spool (hub radius 0.10 m, rim 0.30 m) rolls without slipping. A rope leaves the top of the hub horizontally at 0.40 m/s. Find the speed of the spool’s center.
<p>C is the contact point. The rope leaves at 0.40 m above C, so ω = 0.40/0.40 = 1.0 rad/s, and the center, 0.30 m above C, moves at <b>0.30 m/s</b>. If the rope left the bottom of the hub instead (0.20 m above C), the center would move at 0.40(0.30/0.20) = <b>0.60 m/s</b>, in the same direction as the rope, faster than the rope itself.</p></div>

<h4>7. Check yourself</h4>
<ul>
<li>Where is the instantaneous center of a car door swinging open? Of a car body driving straight?</li>
<li>For a bicycle wheel, which point on the rim is moving fastest? Slowest?</li>
<li>In a four-bar linkage, where is the instantaneous center of the coupler? (Hint: extend the crank and the rocker.)</li>
<li>Why does the instantaneous center of a slider-crank’s rod go to infinity when the crank is vertical?</li>
<li>Show that the contact point of a wheel rolling at constant speed has an acceleration of rω² upward.</li>
</ul>

<h4>Summary</h4>
<p>At each instant a body in plane motion has a point C of zero velocity; all velocities are then v_P = ω · CP, perpendicular to CP, as if the body were pinned at C. Locate C where the perpendiculars to two velocities meet; for parallel velocities use the line through their tips; for equal parallel velocities the body translates (ω = 0). Rolling: C is the contact point. Each link has its own C. C generally accelerates, so it is for velocities only.</p>
'''
finish('dyic', html)
