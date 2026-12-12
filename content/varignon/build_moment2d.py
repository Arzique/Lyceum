# builds moment2d.html: long chapter notes for Varignon, Ch 2A (Art. 2/4: moment of a force about a point). Run from this folder.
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

def carc(cx, cy, r, a0, a1, color, ccw=True):
    # arc with an arrowhead at a1 (degrees, math convention)
    s = '<path d="M%.1f,%.1f A%.1f,%.1f 0 %d %d %.1f,%.1f" stroke="%s" stroke-width="2.2" fill="none"/>' % (
        cx + r * math.cos(D(a0)), cy - r * math.sin(D(a0)), r, r, 1 if abs(a1 - a0) > 180 else 0, 0 if ccw else 1,
        cx + r * math.cos(D(a1)), cy - r * math.sin(D(a1)), color)
    ex, ey = cx + r * math.cos(D(a1)), cy - r * math.sin(D(a1))
    tang = D(a1 + (90 if ccw else -90))
    tx, ty = math.cos(tang), -math.sin(tang)
    p1 = (ex - 8 * tx + 4 * ty, ey - 8 * ty - 4 * tx)
    p2 = (ex - 8 * tx - 4 * ty, ey - 8 * ty + 4 * tx)
    return s + '<polygon fill="%s" points="%.1f,%.1f %.1f,%.1f %.1f,%.1f"/>' % (color, ex, ey, p1[0], p1[1], p2[0], p2[1])

def foot(P, A, u):
    # foot of the perpendicular from P to the line through A with unit direction u
    k = (P[0] - A[0]) * u[0] + (P[1] - A[1]) * u[1]
    return (A[0] + k * u[0], A[1] + k * u[1])

# ---------- Figure 1: wrench, moment arm ----------
O = (130, 190)
A = (370, 150)
ang = D(120)   # force direction measured from +x, pointing up-right (screen y down)
u = (math.cos(ang), -math.sin(ang))
b = '<circle cx="%d" cy="%d" r="16" class="body"/>' % O + polygon([(O[0] - 9, O[1] - 5), (O[0], O[1] - 10), (O[0] + 9, O[1] - 5), (O[0] + 9, O[1] + 5), (O[0], O[1] + 10), (O[0] - 9, O[1] + 5)], 'fl2')
b += polygon([(O[0] + 10, O[1] - 9), (A[0] + 12, A[1] - 9), (A[0] + 14, A[1] + 9), (O[0] + 12, O[1] + 11)], 'fl')
b += t(O[0] - 26, O[1] + 4, 'O', 'ti', 'end')
Fe = (A[0] + 125 * u[0], A[1] + 125 * u[1])
b += col(A[0] - 60 * u[0], A[1] - 60 * u[1], Fe[0] + 20 * u[0], Fe[1] + 20 * u[1], '#94a3b8', 1.2, '5 4') + carrow(A[0], A[1], Fe[0], Fe[1], AMB) + ct(Fe[0] + 8, Fe[1] + 4, 'F', AMB)
Fp = foot(O, A, u)
b += col(O[0], O[1], Fp[0], Fp[1], SKY, 2.2) + ct((O[0] + Fp[0]) / 2 - 6, (O[1] + Fp[1]) / 2 - 10, 'd', SKY, 'end')
b += line(Fp[0] - 8 * u[0], Fp[1] - 8 * u[1], Fp[0] - 8 * u[0] + 8 * (O[0] - Fp[0]) / math.hypot(O[0] - Fp[0], O[1] - Fp[1]), Fp[1] - 8 * u[1] + 8 * (O[1] - Fp[1]) / math.hypot(O[0] - Fp[0], O[1] - Fp[1]), 'ax')
b += carc(O[0], O[1], 40, 200, 320, PINK, True) + ct(O[0] - 40, O[1] + 50, 'M = Fd', PINK, 'end')
b += t(470, 60, 'line of action (dashed)', 'sm') + t(470, 86, 'd: perpendicular distance from O', 'sm') + t(470, 102, 'to the line of action, not to A', 'sm')
b += t(470, 132, 'Here F turns the wrench', 'sm') + t(470, 148, 'counterclockwise about O.', 'sm')
fig1 = fig(1, svg(700, 260, 'A wrench turning a bolt at O, with force F, its line of action and the perpendicular moment arm d', b),
           'A force on a wrench. Its moment about the bolt O is the force times the moment arm d, the perpendicular distance from O to the line of action. The longer the arm, the bigger the turning effect for the same force.')

# ---------- Figure 2: transmissibility, same d ----------
O = (120, 200)
u = (math.cos(D(25)), -math.sin(D(25)))
A0 = (270, 80)
b = circle(O[0], O[1], 5, 'dt') + t(O[0] - 8, O[1] + 18, 'O', 'ti', 'end')
b += col(A0[0] - 140 * u[0], A0[1] - 140 * u[1], A0[0] + 220 * u[0], A0[1] + 220 * u[1], '#94a3b8', 1.2, '5 4')
for k, lab in ((-90, 'B'), (0, 'A'), (120, 'C')):
    P = (A0[0] + k * u[0], A0[1] + k * u[1])
    b += carrow(P[0], P[1], P[0] + 60 * u[0], P[1] + 60 * u[1], AMB, 2.4) + circle(P[0], P[1], 3.5, 'dt2') + t(P[0] - 4, P[1] - 8, lab, 'sm', 'end')
    b += col(O[0], O[1], P[0], P[1], '#64748b', 1.0, '2 3')
Fp = foot(O, A0, u)
b += col(O[0], O[1], Fp[0], Fp[1], SKY, 2.2) + ct((O[0] + Fp[0]) / 2 + 8, (O[1] + Fp[1]) / 2 + 2, 'd', SKY)
b += t(470, 150, 'F applied at A, B or C:', 'ti') + t(470, 172, 'same line of action, same d,', 'sm') + t(470, 188, 'same moment about O.', 'sm')
b += t(470, 214, 'Dotted lines: the position vectors r.', 'sm') + t(470, 230, 'They differ; r × F does not.', 'sm')
fig2 = fig(2, svg(700, 260, 'The same force applied at three points along its line of action, all with the same moment arm about O', b),
           'Sliding a force along its line of action (transmissibility) changes neither its effect on a rigid body nor its moment. Any point on the line can be used for r in M = r × F.')

# ---------- Figure 3: Varignon with components ----------
O = (110, 230)
sc = 70
Ax, Ay = 3.0, 1.6
A = (O[0] + sc * Ax, O[1] - sc * Ay)
b = line(O[0] - 10, O[1], O[0] + 330, O[1], 'ax') + line(O[0], O[1] + 10, O[0], 40, 'ax') + t(O[0] + 334, O[1] + 4, 'x', 'sm') + t(O[0] - 4, 36, 'y', 'sm', 'end')
b += t(O[0] - 8, O[1] + 18, 'O', 'ti', 'end') + circle(A[0], A[1], 4, 'dt2') + t(A[0] + 8, A[1] + 16, 'A (x, y)', 'sm')
b += col(O[0], A[1], A[0], A[1], '#64748b', 1, '3 3') + col(A[0], O[1], A[0], A[1], '#64748b', 1, '3 3')
b += t((O[0] + A[0]) / 2, O[1] + 16, 'x', 'sm', 'middle') + t(O[0] - 8, (O[1] + A[1]) / 2, 'y', 'sm', 'end')
b += carrow(A[0], A[1], A[0] + 60, A[1] - 68, AMB) + ct(A[0] + 64, A[1] - 70, 'F', AMB)
b += carrow(A[0], A[1], A[0] + 60, A[1], SKY, 2.2) + ct(A[0] + 64, A[1] + 4, 'Fx', SKY)
b += carrow(A[0], A[1], A[0], A[1] - 68, PINK, 2.2) + ct(A[0] - 6, A[1] - 60, 'Fy', PINK, 'end')
b += t(500, 60, 'Moment of each component about O:', 'ti') + t(500, 84, 'Fy, arm x: counterclockwise, +x Fy', 'sm') + t(500, 100, 'Fx, arm y: clockwise, −y Fx', 'sm')
b += t(500, 130, 'M_O = x Fy − y Fx', 'ti') + t(500, 154, 'Signs come out right for any', 'sm') + t(500, 170, 'quadrant if x, y, Fx and Fy', 'sm') + t(500, 186, 'carry their own signs.', 'sm')
fig3 = fig(3, svg(720, 260, 'A force at point A split into x and y components, each with its own moment arm about O', b),
           'Varignon’s theorem: the moment of F about O equals the sum of the moments of its components. The y component has arm x and turns counterclockwise; the x component has arm y and turns clockwise, giving M_O = xFy − yFx.')

# ---------- Figure 4: right-hand rule and r x F ----------
O = (120, 180)
b = circle(O[0], O[1], 5, 'dt') + t(O[0] - 8, O[1] + 18, 'O', 'ti', 'end')
r_end = (O[0] + 190, O[1] - 60)
b += carrow(O[0], O[1], r_end[0], r_end[1], SKY, 2.4) + ct((O[0] + r_end[0]) / 2 - 6, (O[1] + r_end[1]) / 2 - 10, 'r', SKY, 'end')
fang = D(75)
Fe = (r_end[0] + 90 * math.cos(fang), r_end[1] - 90 * math.sin(fang))
b += carrow(r_end[0], r_end[1], Fe[0], Fe[1], AMB, 2.4) + ct(Fe[0] + 8, Fe[1] + 4, 'F', AMB)
b += col(r_end[0], r_end[1], r_end[0] + 60 * (r_end[0] - O[0]) / 199.7, r_end[1] + 60 * (r_end[1] - O[1]) / 199.7, '#64748b', 1, '3 3')
ra = math.degrees(math.atan2(60, 190))
b += arcp(r_end[0], r_end[1], 30, ra, 75, 'ax') + t(r_end[0] + 34, r_end[1] - 18, 'α', 'ti')
b += '<circle cx="%d" cy="%d" r="12" fill="none" stroke="%s" stroke-width="2"/>' % (O[0], O[1] - 70, PINK) + circle(O[0], O[1] - 70, 3, 'dt') + t(O[0] + 18, O[1] - 66, 'M points out of the page', 'sm')
b += t(440, 60, 'M_O = r × F, |M| = rF sin α', 'ti') + t(440, 86, 'Curl the fingers of the right hand', 'sm') + t(440, 102, 'from r toward F: the thumb gives', 'sm') + t(440, 118, 'the direction of M.', 'sm')
b += t(440, 146, 'Out of the page (+k): counterclockwise', 'sm') + t(440, 162, 'Into the page (−k): clockwise', 'sm') + t(440, 190, 'r sin α = d, so rF sin α = Fd.', 'sm')
fig4 = fig(4, svg(720, 240, 'Position vector r and force F with the angle alpha between them and the right-hand rule for the moment direction', b),
           'The vector moment M = r × F. Its size is rF sin α, which is Fd, and its direction is perpendicular to the plane of r and F by the right-hand rule. In a plane problem that is simply out of the page (counterclockwise) or into it (clockwise).')

html = '''<h4>What this module is for</h4>
<p>Forces do two things to a body: they push it along, and they <b>turn</b> it. Articles 2/2 and 2/3 dealt with the push. This module deals with the turning, measured by the <b>moment</b> of a force. Moments are the heart of statics: every equilibrium problem from Chapter 3 on includes a moment equation, and choosing the point you take moments about is the most powerful trick you have for making problems simple. This module is also where the app takes its name: Pierre Varignon gave the rule that lets you compute a moment from the components of a force.</p>
<p>By the end you should be able to: find the moment of a force about a point using M = Fd; find the perpendicular distance d from geometry; use Varignon's theorem and the shortcut M = xF<sub>y</sub> − yF<sub>x</sub>; slide a force along its line of action to make a moment easy; give the sense of a moment correctly with a stated sign convention; and connect all of this to the vector form M = r × F.</p>

<h4>1. The turning effect of a force</h4>
<p>Push on a door near the hinges and it barely moves; push at the handle and it swings easily. Pull a wrench at its end and the bolt turns; pull at the same spot but along the handle and nothing happens. The turning effect depends on the size of the force and on <i>where its line of action passes</i> relative to the turning point. The <b>moment</b> of a force F about a point O is</p>
<div class="lb-eq">M<sub>O</sub> = F d</div>
<p>where d, the <b>moment arm</b>, is the <b>perpendicular distance</b> from O to the line of action of F (Figure 1). The units are force times length: newton-meters (N·m) in SI, pound-feet (lb-ft) or pound-inches (lb-in.) in U.S. units. A moment has a <b>sense</b>, the way it tends to turn: clockwise or counterclockwise in a plane problem.</p>
''' + fig1 + '''
<p>Two consequences follow straight from the definition. A force whose line of action passes <b>through</b> O has d = 0 and therefore no moment about O, however large it is. And the force does not have to touch anything at O: a moment about a point is defined for any point you like, on the body or not. That freedom is what makes moments useful.</p>

<h4>2. Moment arm and line of action</h4>
<p>The moment arm is measured to the <b>line of action</b>, the infinite line through the force along its direction, not to the point where the force is applied. If you draw the force at a different point on the same line, the moment does not change (Figure 2). This is the principle of transmissibility from Art. 2/2 again: for the external effect on a rigid body, only the line of action matters.</p>
''' + fig2 + '''
<p>Finding d directly takes geometry. Draw the line of action, drop a perpendicular from O onto it, and use the triangle that results. If the force makes an angle α with the line from O to the point of application A, and that line has length r, then d = r sin α. When the geometry is awkward, the component method of the next section is usually faster.</p>

<h4>3. Sign convention</h4>
<p>In a plane problem every moment is either counterclockwise or clockwise, so it can be treated as a signed number. Pick a convention, <b>state it</b>, and keep it for the whole problem. The usual choice is <b>counterclockwise positive</b>, which matches the right-hand rule with the z axis out of the page (Section 6). When you add the moments of several forces, add them with their signs; the result's sign gives the sense of the total.</p>

<h4>4. Varignon's theorem</h4>
<p>The moment of a force about any point equals <b>the sum of the moments of its components</b> about the same point. This is Varignon's theorem, and it turns many geometry problems into arithmetic. Split F at its point of application A(x, y) into F<sub>x</sub> and F<sub>y</sub> (Figure 3). The component F<sub>y</sub> has moment arm x and the component F<sub>x</sub> has moment arm y. With counterclockwise positive,</p>
<div class="lb-eq">M<sub>O</sub> = x F<sub>y</sub> − y F<sub>x</sub></div>
''' + fig3 + '''
<p>Put in x, y, F<sub>x</sub> and F<sub>y</sub> with their own signs and the formula gives the correct sign in every quadrant. If you prefer, you can reason each term out with a sketch instead: "this component pushes up on a point to the right of O, so it turns counterclockwise." Both ways agree; the formula is just faster and harder to get wrong.</p>
<p><b>The transmissibility trick.</b> Because the force can slide along its line of action, you may resolve it at <i>any</i> point on that line. Choose a point where the line crosses an axis through O. There one component passes through O and contributes nothing, leaving a single term. For example, if the line crosses the x axis at x = a, then M<sub>O</sub> = a F<sub>y</sub>.</p>

<h4>5. Moments of several forces</h4>
<p>For several forces acting on a body, the total moment about O is the sum of the individual moments, each with its sign: M<sub>O</sub> = Σ(xF<sub>y</sub> − yF<sub>x</sub>). This total is what the moment equation of equilibrium (ΣM<sub>O</sub> = 0) in Chapter 3 sets to zero, and it is what you will use in Art. 2/6 to find the line of action of a resultant. Keep a neat table: force, x, y, F<sub>x</sub>, F<sub>y</sub>, moment. It prevents sign errors and makes your work easy to check.</p>

<h4>6. The vector form, M = r × F</h4>
<p>In three dimensions a moment must be treated as a vector. The moment of F about O is the cross product</p>
<div class="lb-eq">M<sub>O</sub> = r × F &nbsp;&nbsp;&nbsp;&nbsp; |M<sub>O</sub>| = r F sin α</div>
<p>where r is the position vector from O to <i>any</i> point on the line of action and α is the angle between r and F (Figure 4). Since r sin α = d, the size is Fd, the same as before. The direction is perpendicular to the plane containing r and F, given by the <b>right-hand rule</b>: curl the fingers of your right hand from r toward F, and your thumb points along M. The order matters: F × r points the opposite way.</p>
''' + fig4 + '''
<p>For a plane problem in the x-y plane, r = x i + y j and F = F<sub>x</sub> i + F<sub>y</sub> j, and the cross product has only a k component: M<sub>O</sub> = (xF<sub>y</sub> − yF<sub>x</sub>) k. That is exactly Varignon's formula, with +k (out of the page) meaning counterclockwise. The full three-dimensional cross product comes in Art. 2/8.</p>

<h4>7. A routine that works</h4>
<ol>
<li>Sketch the body, the point O and the force with its line of action. State your sign convention (counterclockwise positive is standard).</li>
<li>Decide between the two methods: if the perpendicular distance is obvious, use M = Fd and assign the sign by inspection. Otherwise resolve the force into components.</li>
<li>For components, pick a convenient point on the line of action (often the point of application, or where the line crosses an axis), find its coordinates relative to O, and use M<sub>O</sub> = xF<sub>y</sub> − yF<sub>x</sub>.</li>
<li>Report the answer with its sense: "1.44 kN·m clockwise" or "M<sub>O</sub> = −1.44 kN·m with counterclockwise positive."</li>
<li>Check with the other method if time allows.</li>
</ol>

<h4>8. Common mistakes</h4>
<ul>
<li>Using the distance from O to the point of application instead of the <b>perpendicular</b> distance to the line of action.</li>
<li>Mixing sign conventions inside one sum, or not stating one.</li>
<li>Pairing a component with the wrong arm: F<sub>y</sub> goes with x and F<sub>x</sub> goes with y.</li>
<li>Dropping the signs of coordinates when the point is left of or below O.</li>
<li>Writing F × r instead of r × F, which flips the direction.</li>
<li>Thinking a force must act at O, or on the body near O, to have a moment about O.</li>
</ul>

<h4>9. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · Wrench</b>A 120 N force is applied at the end of a 0.25 m wrench. Find the moment about the bolt when the force is perpendicular to the handle, and when it acts at 60° to the handle.
<p>Perpendicular: d = 0.25 m, so M = (120)(0.25) = <b>30.0 N·m</b>. At 60°: d = 0.25 sin 60° = 0.217 m, so M = (120)(0.217) = <b>26.0 N·m</b>. The perpendicular push is the most effective; a pull along the handle (α = 0) gives no moment at all.</p></div>
<div class="lb-ex"><b>Example 2 · Moment arm from geometry</b>A 400 N force acts at A(3.0, 0) m, directed 30° above the +x axis. Find its moment about the origin O.
<p>Moment arm: the line of action passes through A at 30°, so the perpendicular distance from O is d = 3.0 sin 30° = 1.5 m. M = (400)(1.5) = <b>600 N·m</b>, counterclockwise (the force pushes up on a point to the right of O). Components agree: F<sub>y</sub> = 400 sin 30° = 200 N, y = 0, so M = xF<sub>y</sub> = (3.0)(200) = 600 N·m.</p></div>
<div class="lb-ex"><b>Example 3 · Components in another quadrant</b>A 500 N force acts at B(1.5, 2.0) m, pointing up and to the left at 35° above the −x direction. Find M<sub>O</sub>.
<p>F<sub>x</sub> = −500 cos 35° = −409.6 N and F<sub>y</sub> = +500 sin 35° = +286.8 N. M<sub>O</sub> = xF<sub>y</sub> − yF<sub>x</sub> = (1.5)(286.8) − (2.0)(−409.6) = 430.2 + 819.2 = <b>1249 N·m, counterclockwise</b>. Both components turn the body the same way here, so the moments add.</p></div>
<div class="lb-ex"><b>Example 4 · Sliding the force</b>A 2.0 kN force acts at A(0.6, 0.4) m with direction given by a 3-4-5 slope, pointing right and down. Find M<sub>O</sub> two ways.
<p>Components: F<sub>x</sub> = (3/5)(2.0) = 1.2 kN, F<sub>y</sub> = −(4/5)(2.0) = −1.6 kN. Directly: M<sub>O</sub> = (0.6)(−1.6) − (0.4)(1.2) = −0.96 − 0.48 = <b>−1.44 kN·m (1.44 kN·m clockwise)</b>. By sliding: the line drops 4 for every 3 across, so from A it reaches y = 0 after 0.3 m across, at (0.9, 0). There F<sub>x</sub> passes through the x axis and has no moment, and M<sub>O</sub> = (0.9)(−1.6) = −1.44 kN·m. Same answer, one term.</p></div>
<div class="lb-ex"><b>Example 5 · Force needed for a given moment</b>A lever pivots at O. A force P acts 0.80 m from O at 25° to the lever. What P gives a moment of 40 N·m? What is the smallest force that could do it?
<p>M = P(0.80 sin 25°) = 0.338P, so P = 40/0.338 = <b>118 N</b>. The smallest force acts perpendicular to the lever, where the arm is the full 0.80 m: P<sub>min</sub> = 40/0.80 = <b>50 N</b>. Pushing at a shallow angle wastes most of the force.</p></div>

<h4>10. Check yourself</h4>
<ul>
<li>Why can a large force have zero moment about a point? Give an example.</li>
<li>Two people push on opposite sides of a revolving door with equal forces at equal distances. What is the total moment about the axis if they push the same way around? The opposite way?</li>
<li>In M<sub>O</sub> = xF<sub>y</sub> − yF<sub>x</sub>, why does F<sub>x</sub> get a minus sign?</li>
<li>A force's line of action is moved parallel to itself, farther from O. What happens to its moment about O?</li>
<li>Show that sliding a force along its line of action does not change r × F.</li>
</ul>

<h4>Summary</h4>
<ul>
<li>The moment of a force about a point measures its turning effect: M<sub>O</sub> = Fd, with d the perpendicular distance from O to the line of action.</li>
<li>A force through O has no moment about O. The force can be slid along its line of action without changing its moment.</li>
<li>Varignon's theorem: the moment of a force equals the sum of the moments of its components. In a plane, M<sub>O</sub> = xF<sub>y</sub> − yF<sub>x</sub> (counterclockwise positive).</li>
<li>In vector form M<sub>O</sub> = r × F, |M| = rF sin α, direction by the right-hand rule; +k is counterclockwise.</li>
<li>State a sign convention, keep it, and report the sense of every answer.</li>
</ul>
'''

parts = re.split(r'(<svg.*?</svg>)', html, flags=re.S)
def fix_svg(s):
    return s.replace('M_O', 'Mo')
def fix_txt(s):
    return s.replace('M_O', 'M<sub>O</sub>')
html = ''.join(fix_svg(p) if p.startswith('<svg') else fix_txt(p) for p in parts)
open('moment2d.html', 'w', encoding='utf-8').write(html)
print('moment2d.html', len(re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', html, flags=re.S).split()), 'words (rough)')
