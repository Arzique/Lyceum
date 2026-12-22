# builds dyrel.html: full chapter notes for Varignon Dynamics, Art. 2/8 (relative motion, translating axes). Run from this folder.
import math, re
from figs import *

# ---------- Figure 1: position vectors with a translating frame ----------
b = t(20, 26, 'A seen from a moving observer B', 'ti')
O = (70, 230); B = (300, 170); A = (420, 70)
b += carrow(O[0], O[1], O[0] + 70, O[1], '#94a3b8', 1.6) + carrow(O[0], O[1], O[0], O[1] - 70, '#94a3b8', 1.6)
b += ct(O[0] + 74, O[1] + 4, 'X', '#94a3b8') + ct(O[0] - 4, O[1] - 76, 'Y', '#94a3b8', 'end') + ct(O[0] - 8, O[1] + 16, 'O (fixed)', '#94a3b8', 'end', 11)
b += carrow(B[0], B[1], B[0] + 60, B[1], '#94a3b8', 1.4) + carrow(B[0], B[1], B[0], B[1] - 60, '#94a3b8', 1.4)
b += ct(B[0] + 64, B[1] + 4, 'x', '#94a3b8') + ct(B[0] - 4, B[1] - 64, 'y', '#94a3b8', 'end')
b += carrow(O[0], O[1], B[0] - 4, B[1] + 1, SKY) + ct(180, 218, 'r_B', SKY, 'middle', 13, True)
b += carrow(O[0], O[1], A[0] - 3, A[1] + 3, AMB) + ct(220, 130, 'r_A', AMB, 'end', 13, True)
b += carrow(B[0], B[1], A[0] - 2, A[1] + 3, PINK) + ct(372, 132, 'r_A/B', PINK, 'start', 13, True)
b += circle(B[0], B[1], 5) + circle(A[0], A[1], 5) + t(B[0] + 8, B[1] + 18, 'B', 'ti') + t(A[0] + 8, A[1] - 6, 'A', 'ti')
b += carrow(B[0] - 30, B[1] + 40, B[0] + 20, B[1] + 40, '#94a3b8', 1.4) + t(B[0] - 30, B[1] + 56, 'x-y axes slide with B,', 'sm') + t(B[0] - 30, B[1] + 70, 'never turn', 'sm')
b += t(480, 170, 'r_A = r_B + r_A/B', 'ti') + t(480, 194, 'v_A = v_B + v_A/B', 'ti') + t(480, 218, 'a_A = a_B + a_A/B', 'ti')
b += t(480, 244, 'differentiate once, then again', 'sm')
fig1 = fig(1, svg(680, 262, 'Fixed axes at O, translating axes at B, and position vectors r_B, r_A and r_A/B forming a triangle', b),
           'Relative position. The observer at B carries axes that move with B but stay parallel to the fixed axes. The position of A is the position of B plus the position of A as seen from B. Differentiating the triangle gives the same rule for velocities and accelerations.')

# ---------- Figure 2: river crossing, two headings ----------
def tri(ox, oy, title, vw, vbw, sc):
    s = t(ox - 20, 40, title, 'ti')
    s += carrow(ox, oy, ox + vw[0] * sc, oy - vw[1] * sc, SKY) + ct(ox + vw[0] * sc / 2, oy + 18, 'v_water', SKY, 'middle', 12, True)
    s += carrow(ox + vw[0] * sc, oy - vw[1] * sc, ox + (vw[0] + vbw[0]) * sc, oy - (vw[1] + vbw[1]) * sc, PINK)
    s += carrow(ox, oy, ox + (vw[0] + vbw[0]) * sc, oy - (vw[1] + vbw[1]) * sc, AMB)
    return s
b = rect(20, 62, 640, 0.1, 'body') + line(20, 60, 660, 60, 'ax') + line(20, 246, 660, 246, 'ax')
b += t(24, 258, 'south bank', 'sm') + t(24, 54, 'north bank', 'sm')
b += tri(110, 220, '(a) Head straight across', (1.5, 0), (0, 4.0), 38)
b += ct(180, 140, 'v_B/W = 4.0 (heading)', PINK, 'start', 11) + ct(120, 130, 'v_B = 4.27 m/s', AMB, 'end', 11) + t(120, 146, 'drifts 45 m', 'sm', 'end')
b += tri(470, 220, '(b) Aim upstream to land opposite', (1.5, 0), (-1.5, 3.708), 38)
b += ct(462, 150, 'v_B = 3.71 m/s', AMB, 'end', 11) + ct(462, 166, 'straight across', AMB, 'end', 11) + ct(512, 130, 'v_B/W = 4.0', PINK, 'start', 11) + ct(512, 146, '22.0° upstream', PINK, 'start', 11)
b += t(560, 90, 'current 1.5 m/s →', 'sm')
fig2 = fig(2, svg(680, 266, 'Vector triangles for a boat crossing a river: heading straight across, and heading upstream to land directly opposite', b),
           'Crossing a river 120 m wide with a 1.5 m/s current in a boat that does 4.0 m/s through the water. The boat\'s ground velocity (amber) is the water velocity (blue) plus the boat\'s velocity relative to the water (pink). Heading straight across is fastest but drifts downstream; aiming upstream cancels the drift but is slower.')

# ---------- Figure 3: two cars at an intersection ----------
b = t(20, 26, 'Two cars: what does A look like from B?', 'ti')
b += line(150, 50, 150, 250, 'ax') + line(30, 170, 300, 170, 'ax')
b += rect(141, 190, 18, 30, 'body', 3) + t(166, 210, 'A', 'ti') + carrow(150, 186, 150, 126, AMB) + ct(158, 140, 'v_A = 20 m/s', AMB, 'start', 11)
b += rect(60, 161, 30, 18, 'body', 3) + t(66, 156, 'B', 'ti') + carrow(94, 170, 134, 170, SKY) + ct(70, 194, 'v_B = 15 m/s', SKY, 'start', 11)
# vector subtraction
O3 = (470, 210); s3 = 6
b += carrow(O3[0], O3[1], O3[0], O3[1] - 20 * s3, AMB) + ct(O3[0] + 8, O3[1] - 60, 'v_A', AMB, 'start', 12, True)
b += carrow(O3[0], O3[1] - 20 * s3, O3[0] - 15 * s3, O3[1] - 20 * s3, SKY) + ct(O3[0] - 45, O3[1] - 20 * s3 - 8, '−v_B', SKY, 'middle', 12, True)
b += carrow(O3[0], O3[1], O3[0] - 15 * s3, O3[1] - 20 * s3, PINK) + ct(O3[0] - 62, O3[1] - 40, 'v_A/B = 25 m/s', PINK, 'end', 12, True)
b += arcp(O3[0], O3[1], 34, 90, 126.87) + t(O3[0] - 6, O3[1] - 48, '37°', 'sm', 'end')
b += t(330, 240, 'v_A/B = v_A − v_B: add the reverse of v_B', 'sm')
fig3 = fig(3, svg(680, 262, 'Car A heading north and car B heading east, and the vector subtraction that gives the velocity of A relative to B', b),
           'Relative velocity is a vector difference. To B\'s driver, car A seems to move at 25 m/s toward the north-west (37° west of north), not at 20 m/s north. The triangle is just v<sub>A</sub> plus the reverse of v<sub>B</sub>.')

# ---------- Figure 4: closest approach ----------
b = t(20, 26, 'Closest approach: ride along with A', 'ti')
A0 = (120, 70); sc = 0.055
Bx = A0[0] + 4000 * sc
b += circle(A0[0], A0[1], 6) + t(A0[0] - 10, A0[1] - 14, 'A (at rest in its own frame)', 'sm')
b += circle(Bx, A0[1], 6, 'dt2') + t(Bx + 8, A0[1] - 12, 'B starts 4000 m east', 'sm')
L = 230
ux, uy = -0.6, -0.8   # direction of v_B/A: west and south (screen down)
b += col(Bx, A0[1], Bx + ux * L, A0[1] - uy * L, PINK, 2.0, '6 4')
b += carrow(Bx, A0[1], Bx + ux * 70, A0[1] - uy * 70, PINK) + ct(Bx - 20, A0[1] + 70, 'v_B/A = 10 m/s', PINK, 'start', 11)
# foot of perpendicular from A to the line
tt = (A0[0] - Bx) * ux + (A0[1] - A0[1]) * (-uy)
F = (Bx + ux * tt, A0[1] - uy * tt)
b += col(A0[0], A0[1], F[0], F[1], AMB, 2.2) + ct(200, 105, 'd_min = 3200 m', AMB, 'start', 12, True)
b += circle(F[0], F[1], 4, 'dt2')
b += t(430, 120, 'In A\'s frame B moves in a straight line', 'sm') + t(430, 136, 'with v_B/A = v_B − v_A.', 'sm')
b += t(430, 160, 'Closest point: foot of the perpendicular', 'sm') + t(430, 176, 'from A to that line.', 'sm')
b += t(430, 200, 'time = 2400 m / 10 m/s = 240 s', 'sm')
fig4 = fig(4, svg(680, 262, 'In the frame of ship A, ship B moves along a straight line; the closest approach is the perpendicular distance from A to that line', b),
           'Closest approach of two ships. Seen from A, ship B travels in a straight line at the relative velocity. The minimum distance is the perpendicular from A to that line, and the time to get there is the distance travelled along the line divided by the relative speed.')

html = '''<h4>What this module is for</h4>
<p>Every motion is measured by someone. So far the observer has stood still on the ground. But a pilot judges wind and traffic from a moving aircraft, a ship's officer tracks other ships from a moving deck, and an engineer analysing a machine often finds it easiest to describe one part relative to another part that is itself moving. This module gives the rule for switching between a fixed observer and a moving one, in the simplest case: an observer whose axes <b>translate</b> (slide along) without rotating. The rule is short: positions, velocities and accelerations add as vectors. Most of the work is drawing the vector triangle correctly.</p>
<p>The same idea comes back twice later in the course: in Chapter 5, where the "moving observer" is a point on a rigid body (relative velocity and acceleration in plane motion), and in Art. 5/7, where the moving axes also rotate and extra terms appear. Getting the translating case clean now makes both of those easier.</p>

<h4>1. Relative position</h4>
<p>Take a fixed reference frame X-Y with origin O, and two particles A and B. Attach a second set of axes x-y to B. These axes move with B but always stay <b>parallel</b> to X and Y: they translate but do not turn. Call r<sub>A/B</sub> the position of A measured in B's axes, "the position of A relative to B". The three position vectors form a triangle (Figure 1):</p>
<div class="lb-eq">r<sub>A</sub> = r<sub>B</sub> + r<sub>A/B</sub></div>
''' + fig1 + '''
<p>Read it as a journey: to get from O to A, go from O to B and then from B to A. Nothing about this needs the particles to be moving. It is just vector addition, and it works for any two points.</p>

<h4>2. Relative velocity and acceleration</h4>
<p>Differentiate the triangle with respect to time. Because the x-y axes do not rotate, their unit vectors i and j never change direction, so the derivative of r<sub>A/B</sub> is simply the velocity of A <i>as measured by an observer riding on B</i>. Differentiating again gives the accelerations:</p>
<div class="lb-eq">v<sub>A</sub> = v<sub>B</sub> + v<sub>A/B</sub> &nbsp;&nbsp;&nbsp;&nbsp; a<sub>A</sub> = a<sub>B</sub> + a<sub>A/B</sub></div>
<p>In words: the velocity of A seen from the ground equals the velocity of the observer plus the velocity of A that the observer sees. Two useful rearrangements follow at once:</p>
<ul>
<li>v<sub>A/B</sub> = v<sub>A</sub> − v<sub>B</sub>. The velocity of A relative to B is "A minus B", in that order.</li>
<li>v<sub>B/A</sub> = −v<sub>A/B</sub>. If A sees B approaching at 25 m/s from the south-east, B sees A approaching at 25 m/s from the north-west.</li>
</ul>
<p>Notice two things. First, these are <b>vector</b> equations; adding the speeds as numbers is only right when all the vectors are parallel. Second, an observer moving with <b>constant</b> velocity measures exactly the same acceleration as a fixed observer, since then a<sub>B</sub> = 0 and a<sub>A/B</sub> = a<sub>A</sub>. That is why Newton's second law works equally well in any non-accelerating, non-rotating frame (an <i>inertial</i> frame), which is the subject of Chapter 3.</p>

<h4>3. Solving relative-motion problems</h4>
<p>Each two-dimensional vector equation is worth two scalar equations, so it can be solved for <b>two unknowns</b>. Each vector has two numbers attached to it (a size and a direction, or an x and a y component), and an equation with three vectors has six numbers in total. If four of them are known, the other two can be found. A reliable routine:</p>
<ol>
<li>Write the equation with the subscripts in the right order, for example v<sub>boat</sub> = v<sub>water</sub> + v<sub>boat/water</sub>.</li>
<li>Under each term, write what you know: its size, its direction, both, or neither.</li>
<li>Count unknowns. If there are exactly two, the triangle is fixed.</li>
<li>Draw the vector triangle to rough scale, head to tail, and solve it with right-angle trigonometry, the law of sines or the law of cosines. Or write i and j components and solve two scalar equations. The sketch is still worth drawing: it catches wrong signs.</li>
<li>Check the answer against the sketch: is the resultant pointing the way it should, and is its size sensible?</li>
</ol>
<p>The classic setting is a vehicle moving through a medium that is itself moving: a boat in a current, an aircraft in a wind. The engine controls the velocity relative to the medium (the <i>heading</i> and the airspeed or water speed); the ground velocity is what results when the medium's own velocity is added on (Figure 2).</p>
''' + fig2 + '''

<h4>4. Relative velocity between two vehicles</h4>
<p>When both observers are vehicles, the question is usually "how does A appear to move, as seen from B?" Subtract: v<sub>A/B</sub> = v<sub>A</sub> − v<sub>B</sub>. Graphically, add to v<sub>A</sub> an arrow equal and opposite to v<sub>B</sub> (Figure 3). The same subtraction works for accelerations, which matters when one vehicle is braking or turning.</p>
''' + fig3 + '''
<p>A familiar example is rain on a car window. Rain falling straight down appears, to a moving driver, to come slanting toward the windscreen from ahead, because the driver subtracts the car's velocity from the rain's. The faster the car, the flatter the streaks.</p>

<h4>5. Closest approach and collision course</h4>
<p>Relative motion makes some problems almost trivial. Suppose two ships move with constant velocities. In the frame of ship A, A is at rest and B moves in a <b>straight line</b> with constant velocity v<sub>B/A</sub>. So:</p>
<ul>
<li>The ships <b>collide</b> only if that straight line passes through A, that is, if v<sub>B/A</sub> points straight at A. A navigator watching another ship's bearing stay constant while the range shrinks knows they are on a collision course.</li>
<li>Otherwise the <b>closest approach</b> is the perpendicular distance from A to B's relative path, and the time to reach it is the distance B travels along that path to the foot of the perpendicular, divided by the relative speed (Figure 4).</li>
</ul>
''' + fig4 + '''

<h4>6. Common mistakes</h4>
<ul>
<li>Writing v<sub>A/B</sub> = v<sub>B</sub> − v<sub>A</sub>. The order is "A relative to B equals A minus B".</li>
<li>Adding speeds as numbers when the velocities are not parallel. Draw the triangle.</li>
<li>Confusing the heading (the direction the boat or plane points, its velocity relative to the medium) with the track (the direction it actually moves over the ground).</li>
<li>Assuming the vehicle that crosses fastest is the one aimed straight across. Aiming across gives the shortest time; aiming upstream gives the shortest path. They are different questions.</li>
<li>Using these formulas when the observer's axes rotate, for example when the observer is a rotating arm or a car going round a bend and you measure along its own turning axes. Extra terms appear then (Art. 5/7).</li>
<li>Forgetting that a<sub>A/B</sub> = a<sub>A</sub> only when B moves with constant velocity.</li>
</ul>

<h4>7. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · Crossing a river</b>A river 120 m wide flows east at 1.5 m/s. A boat moves at 4.0 m/s relative to the water. (a) If the boat heads straight north across the river, how long does the crossing take and how far downstream does it land? (b) In what direction must it head to land directly opposite, and how long does that take?
<p>The equation is v<sub>boat</sub> = v<sub>water</sub> + v<sub>boat/water</sub>. (a) The northward part of v<sub>boat</sub> comes only from the heading, 4.0 m/s, so the time is t = 120/4.0 = <b>30 s</b>. Meanwhile the current carries the boat east 1.5 × 30 = <b>45 m</b>. Its ground speed is √(4.0² + 1.5²) = 4.27 m/s, at tan<sup>−1</sup>(4.0/1.5) = 69.4° from the bank. (b) For the ground velocity to point straight across, the east-west parts must cancel: 4.0 sin α = 1.5, so the boat must head <b>α = 22.0° upstream of north</b>. The crossing speed is then 4.0 cos 22.0° = √(4.0² − 1.5²) = 3.71 m/s, so t = 120/3.71 = <b>32.4 s</b>, a little longer than in (a).</p></div>
<div class="lb-ex"><b>Example 2 · Flying in a crosswind</b>A pilot wants to travel due north. The aircraft's airspeed is 250 km/h and a 60 km/h wind blows from the west (toward the east). Find the heading and the ground speed.
<p>v<sub>plane</sub> = v<sub>wind</sub> + v<sub>plane/air</sub>. Known: v<sub>wind</sub> fully (60 km/h east); the size of v<sub>plane/air</sub> (250 km/h); the direction of v<sub>plane</sub> (north). Two unknowns: the heading and the ground speed. The triangle has a right angle because the ground velocity is perpendicular to the wind: sin α = 60/250, so the pilot heads <b>13.9° west of north</b>, and the ground speed is √(250² − 60²) = <b>243 km/h</b>.</p></div>
<div class="lb-ex"><b>Example 3 · Two cars</b>Car A travels north at 72 km/h (20 m/s) and is speeding up at 2.0 m/s². Car B travels east at 54 km/h (15 m/s) and is braking at 3.0 m/s². Find the velocity and acceleration of A relative to B.
<p>With i east and j north: v<sub>A</sub> = 20j and v<sub>B</sub> = 15i, so v<sub>A/B</sub> = v<sub>A</sub> − v<sub>B</sub> = −15i + 20j m/s. Its size is √(15² + 20²) = <b>25 m/s</b>, directed tan<sup>−1</sup>(15/20) = <b>36.9° west of north</b>. Accelerations: a<sub>A</sub> = 2.0j and a<sub>B</sub> = −3.0i (braking, so opposite to its motion). a<sub>A/B</sub> = 2.0j − (−3.0i) = 3.0i + 2.0j, of size <b>3.61 m/s²</b>. Even though neither car accelerates toward the east-north-east, that is how A's motion appears to change to B's driver.</p></div>
<div class="lb-ex"><b>Example 4 · Closest approach</b>Ship A sails north at 8.0 m/s. Ship B is 4000 m due east of A and sails west at 6.0 m/s. How close do they come, and when?
<p>Relative velocity: v<sub>B/A</sub> = v<sub>B</sub> − v<sub>A</sub> = −6.0i − 8.0j m/s, of size 10 m/s. Relative position at the start: r<sub>B/A</sub> = 4000i m. In A's frame B moves in a straight line from (4000, 0) in the direction (−0.6, −0.8). The distance along that line to the foot of the perpendicular from A is the projection 4000 × 0.6 = 2400 m, reached after 2400/10 = <b>240 s</b>. The perpendicular distance is 4000 × 0.8 = <b>3200 m</b>. (Check by Pythagoras: 2400² + 3200² = 4000².)</p></div>
<div class="lb-ex"><b>Example 5 · A dropped ball in an accelerating train</b>A train accelerates forward at 2.0 m/s² on a level track. A passenger drops a ball. Describe its motion as seen by the passenger.
<p>Relative to the ground, once released the ball has a<sub>ball</sub> = −9.81j (gravity only). The train has a<sub>train</sub> = 2.0i. So a<sub>ball/train</sub> = a<sub>ball</sub> − a<sub>train</sub> = −2.0i − 9.81j m/s². The ball starts at rest relative to the passenger, so in the train it falls in a <b>straight line</b> tilted <b>backward</b> at tan<sup>−1</sup>(2.0/9.81) = <b>11.5°</b> from the vertical, with constant acceleration 10.0 m/s². The ground observer sees an ordinary projectile; the passenger sees a slanted straight drop. Both are right.</p></div>

<h4>8. Check yourself</h4>
<ul>
<li>Rain falls vertically at 6 m/s. At what speed must you run for it to hit you at 45°?</li>
<li>Show that if v<sub>A/B</sub> = 0 for all time, A and B move as if rigidly joined by a bar that slides without turning.</li>
<li>A boat that can do 3.0 m/s in still water tries to cross a river flowing at 4.0 m/s. Can it land directly opposite its start? What heading gives the least drift?</li>
<li>Two trains approach each other on parallel tracks at 30 m/s and 20 m/s. How long does it take for them to pass completely if each is 150 m long?</li>
<li>Why do the translating-axes formulas fail for an observer on a merry-go-round?</li>
</ul>

<h4>Summary</h4>
<p>For a moving observer B whose axes translate without rotating, positions, velocities and accelerations add as vectors: r<sub>A</sub> = r<sub>B</sub> + r<sub>A/B</sub>, v<sub>A</sub> = v<sub>B</sub> + v<sub>A/B</sub>, a<sub>A</sub> = a<sub>B</sub> + a<sub>A/B</sub>, and v<sub>A/B</sub> = −v<sub>B/A</sub>. Each 2-D vector equation solves for two unknowns; draw the triangle, then use trigonometry or components. Boats and aircraft: ground velocity = medium velocity + velocity relative to the medium; heading is not track. Two vehicles: subtract, v<sub>A/B</sub> = v<sub>A</sub> − v<sub>B</sub>. Constant-velocity motion of both makes the relative path a straight line, which gives collision course and closest approach directly. With rotating axes extra terms appear; that case comes later.</p>
'''

# subscripts: <sub> in html text, <tspan> in SVG text, plain letters in SVG attributes
parts = re.split(r'(<svg.*?</svg>)', html, flags=re.S)
NAMES = ['A/B', 'B/A', 'B/W', 'water', 'min', 'A', 'B']
def fix_svg(s):
    rx = re.compile(r'\b([rvad])_(%s)' % '|'.join(NAMES))
    return ''.join(rx.sub(r'\1\2', p) if p.startswith('<') else
                   rx.sub(r'\1<tspan baseline-shift="sub" font-size="75%">\2</tspan>', p) for p in re.split(r'(<[^>]+>)', s))
def fix_txt(s):
    for v in ('r', 'v', 'a', 'd'):
        for n in NAMES:
            s = s.replace('%s_%s' % (v, n), '%s<sub>%s</sub>' % (v, n))
    return s
html = ''.join(fix_svg(p) if p.startswith('<svg') else fix_txt(p) for p in parts)
open('dyrel.html', 'w', encoding='utf-8').write(html)
print('dyrel.html', len(re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', html, flags=re.S).split()), 'words (rough)')
