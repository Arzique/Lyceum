# builds force2d.html: long chapter notes for Varignon, Ch 2A (Arts. 2/2, 2/3: force and rectangular components). Run from this folder.
import math, re
from figs import *

D = math.radians
SKY, AMB, PINK, VIO, TEAL = '#38bdf8', '#f59e0b', '#f472b6', '#a78bfa', '#2dd4bf'

def col(x1, y1, x2, y2, color, w=2.2, dash=None):
    d = ' stroke-dasharray="%s"' % dash if dash else ''
    return '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%.1f"%s/>' % (x1, y1, x2, y2, color, w, d)

def carrow(x1, y1, x2, y2, color, w=2.6, size=8):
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

# ---------- Figure 1: transmissibility ----------
b = line(40, 240, 600, 240, 'gr')
b += rect(250, 150, 140, 90, 'body', 4)
b += line(70, 270, 600, 20, 'ax', '7 5')
# pushed at lower left, pulled at upper right: same line of action, same direction
b += carrow(110, 252, 200, 210, SKY, 3) + circle(110, 252, 4.5, 'dt2') + ct(100, 270, 'F pushes here', SKY, 'start', 12)
b += carrow(430, 52, 520, 10, '#475569', 1.2)
b += carrow(335, 205, 425, 163, TEAL, 3) + circle(335, 205, 4.5, 'dt2') + ct(440, 205, 'or F pulls here', TEAL, 'start', 12)
b += t(40, 20, 'Same magnitude, same direction, same line of action:', 'ti') + t(40, 38, 'the same external effect on the rigid block', 'sm')
b += t(440, 80, 'line of action', 'sm') + t(440, 96, '(dashed)', 'sm')
fig1 = fig(1, svg(640, 290, 'A force acting on a rigid block can be applied anywhere along its line of action', b),
           'Transmissibility. For the external effect on a rigid body (reactions, motion), it does not matter where along its line of action a force is applied: pushing at the lower end or pulling at the upper end gives the same result. Moving the force off its line, however, would change the effect.')

# ---------- Figure 2: the angle reference decides sin or cos ----------
def panel(ox, oy, ang_from_x, F, label, ref_label):
    th = ang_from_x
    P = (ox + F * math.cos(D(th)), oy - F * math.sin(D(th)))
    s = line(ox, oy, ox + 190, oy, 'ax') + line(ox, oy, ox, oy - 170, 'ax') + t(ox + 194, oy + 4, 'x', 'sm') + t(ox, oy - 176, 'y', 'sm', 'middle')
    s += carrow(ox, oy, P[0], P[1], TEAL, 3) + ct(P[0] + 8, P[1] - 4, 'F', TEAL, 'start', 15)
    s += col(ox, oy + 8, P[0], oy + 8, SKY, 2.2) + col(ox - 8, oy, ox - 8, P[1], AMB, 2.2)
    s += col(P[0], P[1], P[0], oy, '#64748b', 1.1, '4 3') + col(ox, P[1], P[0], P[1], '#64748b', 1.1, '4 3')
    return s, P
b, P = panel(110, 190, 40, 160, '', '')
b += arcp(110, 190, 50, 0, 40, 'ax') + t(168, 178, 'θ', 'ti')
b += ct(160, 218, 'Fₓ = F cos θ', SKY, 'middle', 12) + ct(8, 100, 'F_y', AMB, 'start', 12) + ct(8, 116, '= F sin θ', AMB, 'start', 12)
b += t(110, 250, 'angle θ measured from the x axis', 'sm')
b2, P2 = panel(470, 190, 50, 160, '', '')
b += b2 + arcp(470, 190 - 0, 70, 50, 90, 'ax') + t(482, 112, 'α', 'ti')
b += ct(520, 218, 'Fₓ = F sin α', SKY, 'middle', 12) + ct(368, 100, 'F_y', AMB, 'start', 12) + ct(368, 116, '= F cos α', AMB, 'start', 12)
b += t(470, 250, 'angle α measured from the y axis', 'sm')
fig2 = fig(2, svg(660, 270, 'Resolving a force into x and y components when the angle is measured from the x axis or from the y axis', b),
           'Which of sine and cosine goes with which component depends on which axis the angle is measured from. Next to the axis the angle touches, use cosine; across from it, use sine. A quick sketch settles it every time.')

# ---------- Figure 3: slope triangle ----------
O = (90, 240)
Bpt = (90 + 240, 240 - 100)
b = line(O[0], O[1], 560, O[1], 'ax') + line(O[0], 250, O[0], 40, 'ax') + t(566, O[1] + 4, 'x', 'sm') + t(O[0], 32, 'y', 'sm', 'middle')
b += carrow(O[0], O[1], Bpt[0], Bpt[1], TEAL, 3.2) + ct((O[0] + Bpt[0]) / 2 - 8, (O[1] + Bpt[1]) / 2 - 14, 'F = 5.2 kN', TEAL, 'end', 15)
b += col(O[0], O[1] + 14, Bpt[0], O[1] + 14, '#94a3b8', 1.3) + t((O[0] + Bpt[0]) / 2, O[1] + 32, 'run = 12', 'sm', 'middle')
b += col(Bpt[0] + 14, O[1], Bpt[0] + 14, Bpt[1], '#94a3b8', 1.3) + t(Bpt[0] + 22, (O[1] + Bpt[1]) / 2 + 4, 'rise = 5', 'sm')
b += col(O[0], O[1], Bpt[0], Bpt[1] + 0, '#475569', 0.01) + t((O[0] + Bpt[0]) / 2 + 24, (O[1] + Bpt[1]) / 2 + 24, 'hyp = 13', 'sm')
b += col(Bpt[0], Bpt[1], Bpt[0], O[1], '#64748b', 1.1, '4 3')
b += t(420, 60, 'Slope triangle', 'ti') + t(420, 86, 'Fₓ = F (run/hyp) = 5.2(12/13) = 4.8 kN', 'sm') + t(420, 104, 'F_y = F (rise/hyp) = 5.2(5/13) = 2.0 kN', 'sm')
b += t(420, 134, 'No trigonometry needed: the sides', 'sm') + t(420, 150, 'of the triangle give the ratios.', 'sm')
b += t(420, 180, 'Signs come from the picture:', 'sm') + t(420, 196, 'right and up are positive.', 'sm')
fig3 = fig(3, svg(740, 280, 'A force on a 5-12-13 slope resolved by the slope triangle method', b),
           'When the direction of a force is given by a slope (a cable that rises 5 for every 12 across) there is no need for an angle. The force and its components are proportional to the hypotenuse, run and rise of the slope triangle.')

# ---------- Figure 4: three concurrent forces and the resultant ----------
O = (200, 200)
forces = [(300, 0, SKY, 'F₁ = 300 N'), (450, 120, AMB, 'F₂ = 450 N'), (200, 250, VIO, 'F₃ = 200 N')]
sc = 0.42
b = line(O[0] - 140, O[1], O[0] + 170, O[1], 'ax') + line(O[0], O[1] + 100, O[0], O[1] - 190, 'ax')
for F, ang, c, lab in forces:
    P = (O[0] + sc * F * math.cos(D(ang)), O[1] - sc * F * math.sin(D(ang)))
    b += carrow(O[0], O[1], P[0], P[1], c, 2.8)
    dx = 10 if math.cos(D(ang)) >= -0.1 else -10
    b += ct(P[0] + dx, P[1] + (6 if math.sin(D(ang)) < 0 else -4), lab, c, 'start' if dx > 0 else 'end', 13)
Rx, Ry = 6.596, 201.773
b += carrow(O[0], O[1], O[0] + sc * Rx, O[1] - sc * Ry, TEAL, 4.2) + ct(O[0] + 12, O[1] - sc * Ry + 12, 'R = 202 N', TEAL, 'start', 15)
b += circle(O[0], O[1], 5, 'dt')
b += t(440, 60, 'Resultant by components', 'ti')
b += t(440, 88, 'ΣFₓ = 300 − 225.0 − 68.4 = 6.6 N', 'sm') + t(440, 106, 'ΣF_y = 0 + 389.7 − 187.9 = 201.8 N', 'sm')
b += t(440, 134, 'R = √(6.6² + 201.8²) = 201.9 N', 'sm') + t(440, 152, 'θ = tan⁻¹(201.8/6.6) = 88.1° from +x', 'sm')
b += t(440, 182, 'Add the same way for any number', 'sm') + t(440, 198, 'of concurrent forces.', 'sm')
fig4 = fig(4, svg(740, 300, 'Three concurrent forces and their resultant', b),
           'Resultant of concurrent forces. Resolve each force into x and y components, add the components in each direction and recombine. Here three forces nearly cancel horizontally and leave a resultant of about 202 N pointing almost straight up.')

# ---------- numbers ----------
F1, th1 = 800, 35
e1 = (F1 * math.sin(D(th1)), F1 * math.cos(D(th1)))
e4n = (-1.2, 0.9); e4m = math.hypot(*e4n); e4u = (e4n[0] / e4m, e4n[1] / e4m); F4 = 6.5
e5R = math.sqrt(60 ** 2 + 80 ** 2 + 2 * 60 * 80 * math.cos(D(70)))
e5a = math.degrees(math.asin(80 * math.sin(D(110)) / e5R))

html = f'''
<h4>What this module is for</h4>
<p>Statics is the study of bodies at rest, and the first thing you need is a precise way to describe a force. This module covers what a force is, which of its properties matter for a rigid body, and the working skill you will use in nearly every problem for the rest of the course: <b>resolving a force into rectangular components</b> and combining forces by adding components.</p>
<p>By the end you should be able to: describe a force by its magnitude, direction and line of action; use transmissibility; resolve a force into x and y components from an angle, a slope or two points; and find the resultant of concurrent forces.</p>

<h4>1. What a force is</h4>
<p>A <b>force</b> is the action of one body on another that tends to push, pull or change the motion of the body it acts on. It is a vector: its effect depends on its <b>magnitude</b> (in newtons, N, or kilonewtons, kN), its <b>direction</b> (including the sense, which way along the line) and its <b>point of application</b>. To remember that a force is a vector, the notes write it with a bold letter or an arrow, and the magnitude without.</p>
<p>Forces are of two kinds. <b>Contact forces</b> act where bodies touch: a push from a hand, the pull of a cable, the support force from a table. <b>Body forces</b> act through the volume of a body without touching, the most important being weight, the pull of gravity. A force is <b>concentrated</b> if we treat it as acting at a point (a good idealization when the contact area is small compared with the body) and <b>distributed</b> if it is spread over a line or surface. Distributed loads come later in the course.</p>
<p>A force has two kinds of effect. <b>External effects</b> are the reactions it produces at the supports and the motion it would give the body. <b>Internal effects</b> are the stresses and deformations inside the body. Statics deals with bodies treated as <b>rigid</b>, and for a rigid body only external effects are of interest.</p>

<h4>2. Transmissibility: forces slide along their line of action</h4>
<p>Imagine pushing a crate across a floor. You get the same result whether you push on the crate at its lower corner or pull it with a rope attached further along, as long as the force is the same size, points the same way and lies along the same line. The infinite line through the force in its direction is the <b>line of action</b>. For external effects on a rigid body, a force can be moved anywhere along its line of action without changing anything. This is the <b>principle of transmissibility</b>, and a force treated this way is called a sliding vector.</p>
''' + fig1 + '''
<p>Two cautions. First, this works only for the <i>external</i> effect on a <i>rigid</i> body: pushing on a spring from one end or the other creates different stresses inside, even though the support reaction is identical. Second, moving a force sideways, off its line, changes its turning effect. That is the subject of the next module on moments.</p>

<h4>3. Combining and splitting forces</h4>
<p>Two forces that act at the same point (<b>concurrent</b> forces) combine into one resultant by the <b>parallelogram law</b>: draw the two forces tail to tail, complete the parallelogram, and the diagonal from the common point is the resultant. Equivalently, draw them tip to tail (the triangle rule) and the resultant closes the triangle. With the angle γ between the forces in the triangle, the law of cosines and the law of sines give the resultant and its direction:</p>
<div class="lb-eq">R² = F₁² + F₂² − 2F₁F₂ cos γ &nbsp;&nbsp;&nbsp;&nbsp; sin A / a = sin B / b</div>
<p>Run backwards, the same parallelogram splits one force into <b>components</b> along any two chosen lines. Be careful about words here: if the two chosen lines are perpendicular, the components equal the <b>projections</b> of the force on those lines. If the lines are oblique, they do not: the projection of a force on an axis is a perpendicular drop, while the component along an oblique axis comes from a parallelogram, and the two have different lengths. The simple formulas below hold for perpendicular axes only, which is the reason almost every problem uses an x-y frame.</p>

<h4>4. Rectangular components</h4>
<p>Choose perpendicular x and y axes and write F = Fₓ i + F_y j, where i and j are unit vectors along the axes. If θ is the angle from the +x axis to the force, measured counterclockwise,</p>
<div class="lb-eq">Fₓ = F cos θ &nbsp;&nbsp;&nbsp;&nbsp; F_y = F sin θ &nbsp;&nbsp;&nbsp;&nbsp; F = √(Fₓ² + F_y²) &nbsp;&nbsp;&nbsp;&nbsp; tan θ = F_y / Fₓ</div>
<p>The signs matter: a component pointing in the +x direction is positive, one pointing in −x is negative, and likewise for y. A sketch settles the signs; the formulas settle the sizes. Remember that when you recover θ from tan⁻¹, a negative x component means you must check the quadrant, since a calculator returns an angle in the wrong half-plane.</p>
''' + fig2 + '''
<p>In practice the angle is rarely given from the +x axis. It is often measured from the y axis, from the horizontal in a different quadrant, or not given at all. Do not memorize which of sine and cosine goes where; look at the picture. The component <i>next to</i> the angle (along the side the angle touches) uses cosine, and the component <i>across from</i> the angle uses sine.</p>
<p>When the direction is given as a slope, there is a simpler way that avoids trigonometry. Draw the slope triangle with run and rise, find the hypotenuse, and scale:</p>
<div class="lb-eq">Fₓ = F (run / hyp) &nbsp;&nbsp;&nbsp;&nbsp; F_y = F (rise / hyp)</div>
''' + fig3 + '''
<h4>5. A force given by two points</h4>
<p>Often a force acts along a line between two known points: a cable from A to B, a strut between two joints. Then the direction comes from the coordinates. Form the vector from A to B, divide it by its length to make a unit vector n, and multiply by the force:</p>
<div class="lb-eq">r<sub>AB</sub> = (x<sub>B</sub> − x<sub>A</sub>) i + (y<sub>B</sub> − y<sub>A</sub>) j &nbsp;&nbsp;&nbsp;&nbsp; n = r<sub>AB</sub> / |r<sub>AB</sub>| &nbsp;&nbsp;&nbsp;&nbsp; F = F n</div>
<p>This is the slope triangle method in general form, and it carries over unchanged to three dimensions, where a z term appears. The order of the points sets the sense: from A to B points toward B.</p>

<h4>6. Resultant of concurrent forces</h4>
<p>To combine any number of forces acting at one point, resolve each into components and add the components in each direction:</p>
<div class="lb-eq">Rₓ = ΣFₓ &nbsp;&nbsp;&nbsp;&nbsp; R_y = ΣF_y &nbsp;&nbsp;&nbsp;&nbsp; R = √(Rₓ² + R_y²) &nbsp;&nbsp;&nbsp;&nbsp; θ = tan⁻¹(R_y / Rₓ)</div>
''' + fig4 + '''
<p>This method is the backbone of equilibrium problems. A particle is in equilibrium when the resultant is zero, which means ΣFₓ = 0 and ΣF_y = 0, and those two equations are exactly what you will solve in Chapter 3 and beyond.</p>

<h4>7. A routine that works</h4>
<ol>
<li>Draw the force or forces on a sketch, with the axes you chose and the positive directions.</li>
<li>For each force, mark the angle given and decide from the picture which component is cosine and which is sine, or draw the slope triangle.</li>
<li>Write Fₓ and F_y with their signs (right and up are positive).</li>
<li>Add the x components and the y components separately.</li>
<li>Recombine into magnitude and direction, checking the quadrant against the sketch.</li>
<li>Check by reasonableness: is the resultant shorter than the sum of the magnitudes? Does it point where the forces mostly pull?</li>
</ol>

<h4>8. Common mistakes</h4>
<ul>
<li>Using sine where cosine belongs because the angle was measured from the y axis. Draw the angle every time.</li>
<li>Dropping the sign of a component that points in the negative direction.</li>
<li>Adding the <i>magnitudes</i> of two forces instead of their components.</li>
<li>Calling a perpendicular projection a component on oblique axes.</li>
<li>Applying transmissibility to find <i>internal</i> forces or to move a force off its line of action.</li>
<li>Mixing units (N with kN, mm with m) inside one calculation.</li>
</ul>

<h4>9. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · Angle from the y axis</b>A force of 800 N acts at 35° from the +y axis toward +x. Find its components.
<p>The angle touches the y axis, so the y component is next to it (cosine) and the x component is across from it (sine). Fₓ = 800 sin 35° = <b>''' + '%.0f' % e1[0] + ''' N</b>, F_y = 800 cos 35° = <b>''' + '%.0f' % e1[1] + ''' N</b>. Check: √(459² + 655²) = 800 N. ✓</p></div>
<div class="lb-ex"><b>Example 2 · Slope triangle</b>A cable pulls on a bracket with 2.6 kN. The cable runs up and to the left, rising 5 for every 12 across. Find the components.
<p>The slope triangle is 5-12-13. Fₓ = −2.6(12/13) = <b>−2.4 kN</b> (left is negative) and F_y = +2.6(5/13) = <b>+1.0 kN</b>. No angle was needed.</p></div>
<div class="lb-ex"><b>Example 3 · Resultant of three forces</b>Three forces act at a point: 300 N at 0°, 450 N at 120° and 200 N at 250° (angles from +x, counterclockwise). Find the resultant.
<p>Components: F₁ = (300, 0); F₂ = (450 cos 120°, 450 sin 120°) = (−225.0, 389.7); F₃ = (200 cos 250°, 200 sin 250°) = (−68.4, −187.9). Sum: Rₓ = 6.6 N, R_y = 201.8 N. So R = √(6.6² + 201.8²) = <b>201.9 N</b> at θ = tan⁻¹(201.8/6.6) = <b>88.1°</b> from +x. The horizontal pulls nearly cancel and the force is nearly vertical.</p></div>
<div class="lb-ex"><b>Example 4 · Force through two points</b>A cable from A(1.2, 0) m to B(0, 0.9) m carries a tension of 6.5 kN. Write the force the cable exerts at B... acting along A to B, as a vector.
<p>r<sub>AB</sub> = (0 − 1.2) i + (0.9 − 0) j = −1.2 i + 0.9 j m, |r<sub>AB</sub>| = √(1.44 + 0.81) = 1.5 m. The unit vector is n = −0.8 i + 0.6 j. So F = 6.5 n = <b>−5.2 i + 3.9 j kN</b>. Notice 1.2-0.9-1.5 is a 3-4-5 triangle scaled by 0.3.</p></div>
<div class="lb-ex"><b>Example 5 · Parallelogram with the law of cosines</b>Two forces of 60 N and 80 N act at a point with 70° between them. Find the resultant.
<p>With the forces tail to tail, the triangle that closes the parallelogram has an interior angle γ = 180° − 70° = 110°. Then R² = 60² + 80² − 2(60)(80) cos 110° = 3600 + 6400 + 3283 = 13 283, so R = <b>''' + '%.1f' % e5R + ''' N</b>. By the law of sines, the angle between R and the 60 N force satisfies sin φ = 80 sin 110°/R, giving φ = <b>''' + '%.1f' % e5a + '''°</b>, so R lies closer to the larger force.</p></div>

<h4>10. Check yourself</h4>
<ul>
<li>List the three things that fully describe a force acting on a rigid body.</li>
<li>When does transmissibility not apply?</li>
<li>When are the projections of a force on two axes equal to its components?</li>
<li>A force makes 25° with the y axis. Which component uses sin 25°?</li>
<li>Can the resultant of two forces of 30 N and 40 N have magnitude 80 N? 10 N? 50 N?</li>
<li>Why is it better to add components than to add the forces graphically in a calculation?</li>
</ul>

<h4>Summary</h4>
<p>A force is a vector described by magnitude, direction and line of action. For external effects on a rigid body it can slide along its line of action (transmissibility). Two concurrent forces combine by the parallelogram law; in practice every force is resolved into perpendicular components, Fₓ and F_y, found from an angle (cosine next to it, sine across), from a slope triangle, or from two points with F = F n. The resultant of concurrent forces is Rₓ = ΣFₓ, R_y = ΣF_y, with R = √(Rₓ² + R_y²) and a direction checked against the sketch.</p>
'''
html = html.replace(" Write the force the cable exerts at B... acting along A to B, as a vector.", " Write the force along the cable, directed from A to B, as a vector.")
open('force2d.html', 'w', encoding='utf-8').write(html)
print('force2d.html', len(re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', html, flags=re.S).split()), 'words (rough)')
