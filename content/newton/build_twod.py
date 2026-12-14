# builds twod.html: the long chapter notes for Newton, Ch 2 (vectors and motion in two dimensions). Run from this folder.
import math, re
from figs import *

D = math.radians
SKY, AMB, PINK, VIO, TEAL = '#38bdf8', '#f59e0b', '#f472b6', '#a78bfa', '#2dd4bf'

def col(x1, y1, x2, y2, color, w=2.2, dash=None):
    d = ' stroke-dasharray="%s"' % dash if dash else ''
    return '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%.1f"%s/>' % (x1, y1, x2, y2, color, w, d)

def carrow(x1, y1, x2, y2, color, w=2.4, size=8):
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - size * math.cos(a - 0.45), y2 - size * math.sin(a - 0.45))
    p2 = (x2 - size * math.cos(a + 0.45), y2 - size * math.sin(a + 0.45))
    return col(x1, y1, x2, y2, color, w) + '<polygon fill="%s" points="%.1f,%.1f %.1f,%.1f %.1f,%.1f"/>' % (color, x2, y2, p1[0], p1[1], p2[0], p2[1])

def ct(x, y, s, color, anchor='start', size=13, bold=True):
    a = ' text-anchor="%s"' % anchor if anchor != 'start' else ''
    w = ' font-weight="700"' if bold else ''
    return '<text x="%.1f" y="%.1f" style="fill:%s;font-size:%spx"%s%s>%s</text>' % (x, y, color, size, a, w, s)

def arcp(cx, cy, r, a0, a1, cls='ax'):
    p0 = (cx + r * math.cos(D(a0)), cy - r * math.sin(D(a0)))
    p1 = (cx + r * math.cos(D(a1)), cy - r * math.sin(D(a1)))
    large = 1 if abs(a1 - a0) > 180 else 0
    sweep = 0 if a1 > a0 else 1
    return '<path class="%s" d="M%.1f,%.1f A%.1f,%.1f 0 %d %d %.1f,%.1f"/>' % (cls, p0[0], p0[1], r, r, large, sweep, p1[0], p1[1])

# ---------- Figure 1: components of a vector ----------
O = (110, 230)
A = 210; th = 37
P = (O[0] + A * math.cos(D(th)), O[1] - A * math.sin(D(th)))
b = line(O[0], O[1], 460, O[1], 'ax') + line(O[0], O[1], O[0], 20, 'ax') + t(466, O[1] + 4, 'x', 'sm') + t(O[0], 14, 'y', 'sm', 'middle')
b += carrow(O[0], O[1], P[0], P[1], TEAL, 3) + ct((O[0] + P[0]) / 2 - 8, (O[1] + P[1]) / 2 - 12, 'A', TEAL, 'end', 16)
b += col(O[0], O[1] + 8, P[0], O[1] + 8, SKY, 2.4) + ct((O[0] + P[0]) / 2, O[1] + 28, 'Aₓ = A cos θ', SKY, 'middle', 13)
b += col(P[0] + 10, O[1], P[0] + 10, P[1], AMB, 2.4) + ct(P[0] + 18, (O[1] + P[1]) / 2 + 4, 'A_y = A sin θ', AMB, 'start', 13)
b += col(O[0], P[1], P[0], P[1], '#64748b', 1.2, '4 3') + col(P[0], P[1], P[0], O[1], '#64748b', 1.2, '4 3')
b += arcp(O[0], O[1], 60, 0, th, 'ax') + t(O[0] + 70, O[1] - 18, 'θ', 'ti')
b += t(540, 60, 'Splitting a vector', 'ti') + t(540, 88, 'Aₓ = A cos θ', 'sm') + t(540, 106, 'A_y = A sin θ', 'sm')
b += t(540, 134, 'Putting it back together', 'ti') + t(540, 162, 'A = √(Aₓ² + A_y²)', 'sm') + t(540, 180, 'θ = tan⁻¹(A_y / Aₓ)', 'sm')
b += t(540, 208, 'θ is measured from +x,', 'sm') + t(540, 224, 'counterclockwise.', 'sm')
fig1 = fig(1, svg(740, 270, 'A vector with its x and y components and the angle from the positive x axis', b),
           'A vector A is equivalent to its two perpendicular components Aₓ and A_y. The components come from A and θ with cosine and sine, and A and θ come back from the components with the Pythagorean theorem and the inverse tangent.')

# ---------- Figure 2: adding vectors ----------
O = (80, 240)
Av = (150, -80); Bv = (60, -130)
Pa = (O[0] + Av[0], O[1] + Av[1]); Pr = (Pa[0] + Bv[0], Pa[1] + Bv[1])
b = line(O[0] - 20, O[1], 360, O[1], 'ax')
b += carrow(O[0], O[1], Pa[0], Pa[1], SKY, 2.8) + ct((O[0] + Pa[0]) / 2 + 4, (O[1] + Pa[1]) / 2 + 22, 'A', SKY, 'start', 16)
b += carrow(Pa[0], Pa[1], Pr[0], Pr[1], AMB, 2.8) + ct((Pa[0] + Pr[0]) / 2 + 12, (Pa[1] + Pr[1]) / 2, 'B', AMB, 'start', 16)
b += carrow(O[0], O[1], Pr[0], Pr[1], TEAL, 3.4) + ct((O[0] + Pr[0]) / 2 - 10, (O[1] + Pr[1]) / 2 - 8, 'R = A + B', TEAL, 'end', 15)
b += t(O[0], 275, 'Tip-to-tail: start B where A ends.', 'sm') + t(O[0], 291, 'R runs from the first tail to the last tip.', 'sm')
# component panel
O2 = (470, 240)
b += line(O2[0] - 20, O2[1], 720, O2[1], 'ax') + line(O2[0], O2[1] + 6, O2[0], 30, 'ax')
Ax, Ay, Bx, By = 150, 80, 60, 130
b += col(O2[0], O2[1] - 6, O2[0] + Ax, O2[1] - 6, SKY, 2.4) + ct(O2[0] + Ax / 2, O2[1] + 18, 'Aₓ', SKY, 'middle', 13)
b += col(O2[0] + Ax, O2[1] - 6, O2[0] + Ax + Bx, O2[1] - 6, AMB, 2.4) + ct(O2[0] + Ax + Bx / 2, O2[1] + 18, 'Bₓ', AMB, 'middle', 13)
b += col(O2[0] + Ax + Bx + 10, O2[1], O2[0] + Ax + Bx + 10, O2[1] - Ay, SKY, 2.4) + ct(O2[0] + Ax + Bx + 18, O2[1] - Ay / 2 + 4, 'A_y', SKY, 'start', 13)
b += col(O2[0] + Ax + Bx + 10, O2[1] - Ay, O2[0] + Ax + Bx + 10, O2[1] - Ay - By, AMB, 2.4) + ct(O2[0] + Ax + Bx + 18, O2[1] - Ay - By / 2 + 4, 'B_y', AMB, 'start', 13)
b += carrow(O2[0], O2[1], O2[0] + Ax + Bx, O2[1] - Ay - By, TEAL, 3) + ct(O2[0] + (Ax + Bx) / 2 - 10, O2[1] - (Ay + By) / 2 - 10, 'R', TEAL, 'end', 15)
b += t(O2[0], 275, 'Rₓ = Aₓ + Bₓ    R_y = A_y + B_y', 'sm')
fig2 = fig(2, svg(740, 300, 'Adding two vectors tip to tail, and by adding components', b),
           'Two ways to add vectors. Left: draw them tip to tail and the sum goes from the first tail to the last tip. Right: the same sum found by adding x components and y components separately, which is the method that works with a calculator.')

# ---------- Figure 3: independent components ----------
x0, y0 = 70, 40
b = ''
g = 1.0
cols = (0, 1, 2, 3, 4, 5, 6)
base = 250
for i in cols:
    # dropped ball (x = 0 column) and thrown ball (moves right at constant speed)
    tt = i * 0.45
    ydrop = 0.5 * 9.8 * tt * tt * 12.0 / 1.0
    yy = y0 + 0.5 * 9.8 * tt * tt * 6.0
    if yy > base - 6: continue
    xthrow = 150 + i * 70
    b += '<circle class="dt" cx="%d" cy="%.1f" r="6"/>' % (xthrow, yy)
    b += '<circle class="dt2" cx="%d" cy="%.1f" r="6"/>' % (60, yy)
    b += line(60, yy, xthrow, yy, 'gr', '3 4')
b += t(60, 22, 'dropped', 'sm', 'middle') + t(260, 22, 'thrown sideways', 'sm', 'middle')
b += line(50, base, 640, base, 'ax')
b += t(660, 100, 'Same heights at', 'sm') + t(660, 116, 'the same times:', 'sm') + t(660, 144, 'the sideways motion', 'sm') + t(660, 160, 'does not affect', 'sm') + t(660, 176, 'the falling.', 'sm')
fig3 = fig(3, svg(760, 270, 'A dropped ball and a ball thrown sideways shown at equal time intervals', b),
           'A strobe picture of two balls released together, one dropped (left, orange) and one thrown sideways (teal). At every flash they are at the same height: the vertical motion is the same free fall, and the horizontal motion adds nothing to it. This is the independence of components.')

# ---------- Figure 4: river crossing ----------
O = (120, 240)
b = rect(60, 40, 560, 12, 'body', 2) + rect(60, 258, 560, 12, 'body', 2)
b += t(70, 34, 'far bank', 'sm') + t(70, 292, 'near bank', 'sm')
b += carrow(O[0], 258, O[0], 70, SKY, 2.6) + ct(O[0] - 8, 150, 'v(boat rel. water)', SKY, 'end', 13)
b += carrow(O[0], 258, O[0] + 120, 258, AMB, 2.6) + ct(O[0] + 60, 250, 'v(water rel. bank)', AMB, 'middle', 12)
b += carrow(O[0] + 120, 258, O[0] + 120, 70, '#64748b', 1.5)
b += col(O[0], 70, O[0] + 120, 70, AMB, 2.2, '4 3')
b += carrow(O[0], 258, O[0] + 120, 70, TEAL, 3.2) + ct(O[0] + 52, 190, 'v(boat rel. bank)', TEAL, 'start', 14)
b += t(O[0] + 126, 296, 'drift', 'sm') + col(O[0], 280, O[0] + 120, 280, '#94a3b8', 1.2)
b += t(430, 110, 'Velocities add as vectors:', 'ti') + t(430, 138, 'v(boat rel. bank) =', 'sm') + t(430, 156, 'v(boat rel. water) + v(water rel. bank)', 'sm')
b += t(430, 190, 'The across-river component is', 'sm') + t(430, 206, 'set by the boat alone, so the', 'sm') + t(430, 222, 'current changes the drift, not', 'sm') + t(430, 238, 'the crossing time.', 'sm')
fig4 = fig(4, svg(720, 300, 'Vector addition of boat and current velocities for a river crossing', b),
           'Relative velocity: a boat headed straight across a river with a current. Its velocity relative to the bank is the vector sum of its velocity relative to the water and the water&rsquo;s velocity relative to the bank, so it ends up downstream.')

# ---------- numbers ----------
def comp(A, th): return (A * math.cos(D(th)), A * math.sin(D(th)))
Ex, Ey = -5.0, 3.0
ex_mag = math.hypot(Ex, Ey); ex_th = 180 - math.degrees(math.atan(3 / 5))
a1 = comp(40, 30); b1 = comp(25, 120); Rx, Ry = a1[0] + b1[0], a1[1] + b1[1]; Rm = math.hypot(Rx, Ry); Rth = math.degrees(math.atan2(Ry, Rx))
t3 = 2.0; v3 = (3.0, 4 * t3); v3m = math.hypot(*v3); v3a = math.degrees(math.atan2(v3[1], v3[0]))
tcross = 80 / 4.0; drift = 1.5 * tcross; gs = math.hypot(4.0, 1.5); ang = math.degrees(math.atan(1.5 / 4.0))
phi = math.degrees(math.asin(1.5 / 4.0)); vacross = 4.0 * math.cos(D(phi)); t_up = 80 / vacross
pg = (200, -50); pgm = math.hypot(*pg); pga = math.degrees(math.atan(50 / 200))
ph = math.degrees(math.asin(50 / 200)); pgs = 200 * math.cos(D(ph))

html = f'''
<h4>What this chapter is for</h4>
<p>Chapter 1 kept everything on one line, so a plus or minus sign was enough to give direction. Most real motion is not on a line: a thrown ball, a boat crossing a river, a plane in a crosswind. To describe it you need <b>vectors</b>, quantities with both a size and a direction, and you need one big idea that makes two-dimensional motion manageable: the horizontal and vertical parts of the motion can be treated separately.</p>
<p>By the end you should be able to: split a vector into components and rebuild it; add vectors by components; describe position, velocity and acceleration as vectors; use the independence of the x and y motions; and solve relative velocity problems such as the river crossing.</p>

<h4>1. Scalars and vectors</h4>
<p>A <b>scalar</b> is fully described by a number and a unit: a mass of 3 kg, a time of 5 s, a temperature of 20°C. A <b>vector</b> also has a direction: a displacement of 5 m <i>northeast</i>, a velocity of 12 m/s <i>upward</i>. In print a vector is usually written in bold or with an arrow; its size, the <b>magnitude</b>, is written with absolute-value bars or without the arrow. Vectors are drawn as arrows whose length is proportional to the magnitude.</p>
<p>Two vectors are equal when they have the same magnitude and the same direction, wherever they are drawn. You may slide an arrow around freely as long as you do not turn or stretch it. That freedom is what makes tip-to-tail addition possible.</p>

<h4>2. Components</h4>
<p>Pick perpendicular x and y axes. Any vector in the plane can be replaced by two vectors along the axes whose sum is the original: its <b>components</b>. If the vector has magnitude A and makes an angle θ with the +x axis (measured counterclockwise), then</p>
<div class="lb-eq">Aₓ = A cos θ &nbsp;&nbsp;&nbsp;&nbsp; A_y = A sin θ</div>
''' + fig1 + '''
<p>Going the other way, from components to magnitude and angle:</p>
<div class="lb-eq">A = √(Aₓ² + A_y²) &nbsp;&nbsp;&nbsp;&nbsp; tan θ = A_y / Aₓ</div>
<p>The signs of the components tell you the quadrant: both positive in quadrant I; Aₓ negative and A_y positive in quadrant II; both negative in quadrant III; Aₓ positive and A_y negative in quadrant IV. This matters because a calculator&rsquo;s tan⁻¹ only returns angles between −90° and +90°, so for a vector in quadrant II or III its answer is 180° off. Sketch the vector first and add 180° when the x component is negative.</p>
<p>It is convenient to write a vector with <b>unit vectors</b> i and j, which have length 1 and point along +x and +y: A = Aₓ i + A_y j. A unit vector carries no units; it only marks a direction.</p>

<h4>3. Adding vectors</h4>
<p>The sum (resultant) of vectors A and B is found graphically by placing B&rsquo;s tail at A&rsquo;s tip. The sum R goes from the tail of A to the tip of B. Order does not matter: A + B = B + A.</p>
<p>For calculations always use components. The x component of the sum is the sum of the x components, and the same for y:</p>
<div class="lb-eq">Rₓ = Aₓ + Bₓ &nbsp;&nbsp;&nbsp;&nbsp; R_y = A_y + B_y</div>
''' + fig2 + '''
<p>Subtracting a vector means adding its opposite: A − B = A + (−B), and −B has the same length as B pointing the other way, so both of its components change sign. Multiplying a vector by a number scales its length (and reverses it if the number is negative). A common slip is adding magnitudes, A + B, as if the vectors pointed the same way. The magnitude of a sum is never larger than the sum of the magnitudes, and equals it only when the vectors are parallel.</p>

<h4>4. Position, velocity and acceleration as vectors</h4>
<p>In two dimensions the <b>position vector</b> r = x i + y j points from the origin to the object. The <b>displacement</b> over a time interval is Δr = r₂ − r₁, a vector from the first position to the second. The definitions from Chapter 1 carry over unchanged, now for vectors:</p>
<div class="lb-eq">v = dr/dt &nbsp;&nbsp;&nbsp;&nbsp; a = dv/dt</div>
<p>Because differentiation works component by component, vₓ = dx/dt, v_y = dy/dt, aₓ = dvₓ/dt and a_y = dv_y/dt. The velocity vector is always <b>tangent to the path</b>. The acceleration vector points toward the side the path is bending: it can have a part along the velocity (speeding up or slowing down) and a part across it (turning). Constant speed does not mean zero acceleration if the direction changes.</p>

<h4>5. The two motions are independent</h4>
<p>The key simplification is that the x motion and the y motion do not affect each other. Each obeys its own one-dimensional equations from Chapter 1, and the only thing they share is the clock. For constant acceleration:</p>
<div class="lb-eq">x = x₀ + v₀ₓt + ½aₓt² &nbsp;&nbsp;&nbsp;&nbsp; y = y₀ + v₀_yt + ½a_yt²</div>
<p>A ball thrown sideways from a table falls exactly as fast as one dropped from rest, because gravity only has a y component and so changes only v_y. Figure 3 shows this: at each flash the two balls are at the same height. The sideways motion is just along for the ride.</p>
''' + fig3 + '''
<p>So a two-dimensional problem is two one-dimensional problems linked by time. Split everything into components, solve each direction with the Chapter 1 tools, and use the time you find in one direction to get answers in the other. Projectile motion, covered next, is the most important application.</p>

<h4>6. Relative velocity</h4>
<p>Velocity is always measured relative to something. A passenger walking forward at 1 m/s in a train moving at 30 m/s has 31 m/s relative to the ground and 1 m/s relative to the train. In general, if you know the velocity of A relative to B and of B relative to C, the velocity of A relative to C is the vector sum</p>
<div class="lb-eq">v<sub>AC</sub> = v<sub>AB</sub> + v<sub>BC</sub></div>
<p>The trick is in the subscripts: the inner letters match and cancel, leaving the outer ones. Typical problems are boats on rivers (boat relative to water plus water relative to bank) and aircraft in wind (plane relative to air plus air relative to ground). Add the velocities as vectors, component by component.</p>
''' + fig4 + '''
<h4>7. A routine that works</h4>
<ol>
<li>Draw the situation, choose axes, and mark the positive directions.</li>
<li>Write each vector in components using a sketch to get the signs.</li>
<li>Add or subtract by components. Keep the x and y bookkeeping separate.</li>
<li>For motion problems, list x quantities and y quantities in two columns. Time is the only shared item.</li>
<li>Convert the result back to magnitude and angle, checking the quadrant, and state the reference for the angle (for example &ldquo;37° south of east&rdquo;).</li>
<li>Check: does the direction match the sketch? Is the sum shorter than the sum of the lengths?</li>
</ol>

<h4>8. Common mistakes</h4>
<ul>
<li>Trusting tan⁻¹ on a calculator in quadrants II and III.</li>
<li>Adding magnitudes instead of components.</li>
<li>Using sine for the x component when the angle is measured from the y axis. Always check which axis the angle is from.</li>
<li>Letting the horizontal motion change the vertical one: the components do not interact.</li>
<li>Using the ground speed instead of the across-river component to find the crossing time.</li>
<li>Mixing up subscripts in relative velocity so they do not cancel properly.</li>
</ul>

<h4>9. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · From components to magnitude and angle</b>A displacement has components Δx = −5.0 m and Δy = +3.0 m. Find its magnitude and direction.
<p>Magnitude: √((−5.0)² + 3.0²) = ''' + '%.2f' % ex_mag + ''' m. The calculator gives tan⁻¹(3.0/−5.0) = −31.0°, but the vector has a negative x component and a positive y component, so it lies in quadrant II. Add 180°: θ = ''' + '%.1f' % ex_th + '''° from +x, which is 31.0° above the −x axis.</p></div>
<div class="lb-ex"><b>Example 2 · Adding two vectors</b>Vector A has magnitude 40 m at 30°, vector B has magnitude 25 m at 120°. Find A + B.
<p>Components of A: (40 cos 30°, 40 sin 30°) = (''' + '%.2f' % a1[0] + ''', ''' + '%.2f' % a1[1] + '''). Components of B: (25 cos 120°, 25 sin 120°) = (''' + '%.2f' % b1[0] + ''', ''' + '%.2f' % b1[1] + '''). Sum: Rₓ = ''' + '%.2f' % Rx + ''' m, R_y = ''' + '%.2f' % Ry + ''' m. Magnitude √(Rₓ² + R_y²) = ''' + '%.1f' % Rm + ''' m, angle tan⁻¹(R_y/Rₓ) = ''' + '%.1f' % Rth + '''° (quadrant I, no correction). Notice 47.2 m is less than 40 + 25 = 65 m, as it must be.</p></div>
<div class="lb-ex"><b>Example 3 · Velocity from position</b>A particle moves so that x = 3.0t and y = 2.0t² (meters, seconds). Find its velocity and acceleration at t = 2.0 s.
<p>Differentiate each component: vₓ = 3.0 m/s (constant), v_y = 4.0t. At t = 2.0 s: v = (3.0 i + 8.0 j) m/s, with magnitude ''' + '%.2f' % v3m + ''' m/s at ''' + '%.1f' % v3a + '''° above the x axis. Acceleration: aₓ = 0, a_y = 4.0 m/s², so a = 4.0 j m/s², pointing straight up while the velocity points up and right. The path bends toward the acceleration.</p></div>
<div class="lb-ex"><b>Example 4 · Crossing a river</b>A boat that moves at 4.0 m/s relative to the water is headed straight across a river 80 m wide. The current is 1.5 m/s. (a) How long does it take, and how far downstream does it land? (b) At what upstream angle should it head to land directly opposite?
<p>(a) The across-river velocity is 4.0 m/s, so t = 80/4.0 = <b>''' + '%.1f' % tcross + ''' s</b>. In that time the current carries it 1.5(''' + '%.1f' % tcross + ''') = <b>''' + '%.1f' % drift + ''' m</b> downstream. Its speed relative to the bank is √(4.0² + 1.5²) = ''' + '%.2f' % gs + ''' m/s, at ''' + '%.1f' % ang + '''° downstream of straight across.</p>
<p>(b) Head upstream by φ so that the upstream part of the boat&rsquo;s velocity cancels the current: 4.0 sin φ = 1.5, so φ = ''' + '%.1f' % phi + '''°. The across-river component is now 4.0 cos φ = ''' + '%.2f' % vacross + ''' m/s and the crossing takes 80/''' + '%.2f' % vacross + ''' = ''' + '%.1f' % t_up + ''' s, a little longer. Landing straight across costs time.</p></div>
<div class="lb-ex"><b>Example 5 · Plane in a crosswind</b>A plane flies at an airspeed of 200 km/h. A wind blows from the north at 50 km/h. (a) If the pilot heads due east, what is the plane&rsquo;s velocity relative to the ground? (b) What heading keeps it on a due-east track?
<p>(a) Take east as +x and north as +y. The wind blows toward the south, so v(air rel. ground) = (0, −50). Then v(plane rel. ground) = (200, 0) + (0, −50) = (200, −50) km/h: speed √(200² + 50²) = ''' + '%.0f' % pgm + ''' km/h, directed ''' + '%.1f' % pga + '''° south of east.</p>
<p>(b) Aim into the wind so the northward part of the airspeed cancels it: 200 sin φ = 50, φ = ''' + '%.1f' % ph + '''° north of east. The ground speed along the track is then 200 cos φ = ''' + '%.0f' % pgs + ''' km/h, lower than 200.</p></div>

<h4>10. Check yourself</h4>
<ul>
<li>Can two vectors of magnitudes 3 and 4 add to a vector of magnitude 5? Of 7? Of 1? Of 8?</li>
<li>Why does a calculator give the wrong angle for a vector pointing up and to the left?</li>
<li>A car goes around a circle at constant speed. Is its velocity constant? Its acceleration?</li>
<li>A ball is thrown horizontally and another is dropped from the same height at the same time. Which hits first, and why?</li>
<li>In the river problem, why does the current not change the time to cross?</li>
<li>How can you tell from the subscripts that v<sub>AC</sub> = v<sub>AB</sub> + v<sub>BC</sub> is set up correctly?</li>
</ul>

<h4>Summary</h4>
<p>A vector has magnitude and direction. Split it into components with Aₓ = A cos θ and A_y = A sin θ, and rebuild it with the Pythagorean theorem and tan θ = A_y/Aₓ, checking the quadrant. Add vectors by adding components. In two dimensions, r, v and a are vectors; the velocity is tangent to the path; and the x and y motions are independent, sharing only time. Relative velocities add as vectors with v<sub>AC</sub> = v<sub>AB</sub> + v<sub>BC</sub>.</p>
'''

open('twod.html', 'w', encoding='utf-8').write(html)
print('twod.html', len(re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', html, flags=re.S).split()), 'words (rough)')
