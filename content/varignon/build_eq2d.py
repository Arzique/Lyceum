# builds eq2d.html: long chapter notes for Varignon, Ch 3A (Art. 3/3: equilibrium in two dimensions). Run from this folder.
import math
from st_helpers import *

D = math.radians
W3 = 50 * 9.81; T3 = (2000 * 4 + W3 * 2) / 2.4; Ax3 = .8 * T3; Ay3 = 2000 + W3 - .6 * T3
a6 = math.sqrt(.3 ** 2 - .2 ** 2); P6 = 400 * a6 / .2; P6b = 400 * a6 / .5

# ---------- Figure 1: categories ----------
b = t(20, 26, 'How many equations you really have', 'ti')
for i, (nm, eq) in enumerate((('collinear', '1: ΣFₓ'), ('concurrent', '2: ΣFₓ, ΣF_y'), ('parallel', '2: ΣFₓ, ΣM'), ('general', '3: ΣFₓ, ΣF_y, ΣM'))):
    cx, cy = 92 + i * 172, 116
    b += rect(cx - 46, cy - 26, 92, 52, 'body', 14)
    if i == 0:
        b += carrow(cx + 46, cy, cx + 80, cy, PINK) + carrow(cx - 46, cy, cx - 62, cy, PINK) + carrow(cx - 64, cy, cx - 80, cy, PINK)
    elif i == 1:
        for a in (25, 140, 265):
            p = (cx + 56 * math.cos(D(a)), cy - 40 * math.sin(D(a))); q = (cx + 86 * math.cos(D(a)), cy - 62 * math.sin(D(a)))
            b += dpoly([(cx, cy), p]) + carrow(p[0], p[1], q[0], q[1], PINK)
        b += circle(cx, cy, 4, 'dt2') + t(cx + 8, cy + 16, 'O', 'sm')
    elif i == 2:
        b += carrow(cx - 30, cy - 26, cx - 64, cy - 26, PINK) + carrow(cx + 46, cy, cx + 80, cy, PINK) + carrow(cx - 40, cy + 20, cx - 74, cy + 20, PINK)
    else:
        b += carrow(cx + 40, cy - 22, cx + 66, cy - 50, PINK) + carrow(cx - 40, cy - 60, cx - 34, cy - 27, PINK) + carrow(cx - 46, cy + 14, cx - 78, cy + 24, PINK) + carrow(cx + 24, cy + 58, cx + 24, cy + 27, PINK)
    b += t(cx, 196, nm, 'ti', 'middle') + t(cx, 214, eq, 'sm', 'middle')
fig1 = fig(1, svg(700, 226, 'Four bodies: with collinear forces, forces meeting at a point, parallel horizontal forces, and a general set of forces, each labelled with its independent equilibrium equations', b),
           'Special arrangements satisfy some of the equations automatically. Forces through one point have no moment about it, so the moment equation adds nothing; parallel forces (here along x) leave ΣF_y = 0 empty.')

# ---------- Figure 2: beam with overhang ----------
b = t(20, 26, 'Take moments where the unknowns are', 'ti')
x0, k, y = 80, 56, 110
X = lambda m: x0 + k * m
b += beam(X(0), X(8), y) + circle(X(0), y, 4, 'dt2') + circle(X(6), y, 4, 'dt2')
b += carrow(X(2), y - 58, X(2), y - 8, AMB, 2.4) + ct(X(2) + 7, y - 44, '12 kN', AMB) + carrow(X(8), y - 50, X(8), y - 8, AMB, 2.4) + ct(X(8) + 7, y - 38, '6 kN', AMB)
b += carrow(X(0), y + 54, X(0), y + 9, PINK, 2.4) + ct(X(0) + 7, y + 48, 'A_y', PINK, 'start', 12, True) + carrow(X(6), y + 58, X(6), y + 9, PINK, 2.4) + ct(X(6) + 7, y + 48, 'B', PINK, 'start', 12, True)
b += carrow(X(0) - 46, y, X(0) - 5, y, PINK, 2.4) + ct(X(0) - 46, y - 8, 'A_x', PINK, 'start', 12, True)
b += dim(X(0), y + 76, X(2), y + 76, '2 m', ly=-4, anchor='middle') + dim(X(2), y + 76, X(6), y + 76, '4 m', ly=-4, anchor='middle') + dim(X(6), y + 76, X(8), y + 76, '2 m', ly=-4, anchor='middle')
b += t(X(0) - 20, y - 26, 'A', 'ti') + t(560, 214, 'ΣM_A: A_x and A_y drop out', 'sm', 'middle')
fig2 = fig(2, svg(700, 226, 'Free-body diagram of an 8 metre beam with a 12 kilonewton load at 2 metres, a 6 kilonewton load at the overhanging end, reactions at A and an upward force at B 6 metres along', b),
           'The beam of Example 1. Two unknowns pass through A, so ΣM_A = 0 contains only B.')

# ---------- Figure 3: two- and three-force members ----------
b = t(20, 26, 'Two-force and three-force members', 'ti')
A, B = (80, 190), (250, 90)
b += '<path d="M%d,%d Q 90,60 %d,%d" style="fill:none;stroke:#475569;stroke-width:12;stroke-linecap:round"/>' % (A + B)
b += dpoly([(A[0] - 34, A[1] + 20), (B[0] + 34, B[1] - 20)]) + circle(A[0], A[1], 4, 'dt2') + circle(B[0], B[1], 4, 'dt2')
u = (170 / math.hypot(170, 100), -100 / math.hypot(170, 100))
b += carrow(A[0], A[1], A[0] - 46 * u[0], A[1] - 46 * u[1], PINK, 2.4) + carrow(B[0], B[1], B[0] + 46 * u[0], B[1] + 46 * u[1], PINK, 2.4)
b += ct(A[0] - 40, A[1] + 42, 'F', PINK, 'middle', 13, True) + ct(B[0] + 44, B[1] - 34, 'F', PINK, 'middle', 13, True)
b += t(180, 236, 'loaded only at two pins: force along AB,', 'sm', 'middle') + t(180, 252, 'even if the member is curved', 'sm', 'middle')
sx, sy, s = 420, 206, 34
F_, T_ = (sx + 3 * s, sy), (sx, sy - 4 * s)
C = (sx + 1.5 * s, sy - 4 * s)
b += wall(sx, sy - 4.4 * s, sy) + ground(sx - 6, sx + 170, sy) + bar(F_[0], F_[1], T_[0], T_[1], 7, '#cbd5e1')
b += dpoly([T_, (C[0] + 70, C[1])], SKY) + dpoly([(C[0], sy), (C[0], C[1] - 8)], AMB) + dpoly([F_, C], PINK)
G = ((F_[0] + T_[0]) / 2, (F_[1] + T_[1]) / 2)
b += carrow(G[0], G[1], G[0], G[1] + 44, AMB, 2.4) + ct(G[0] - 8, G[1] + 40, 'W', AMB, 'end', 13, True)
b += carrow(T_[0] - 0, T_[1], T_[0] + 34, T_[1], SKY, 2.4) + ct(T_[0] + 12, T_[1] - 10, 'N', SKY, 'middle', 13, True)
L = math.hypot(1.5, 4)
b += carrow(F_[0], F_[1], F_[0] - 60 * 1.5 / L, F_[1] - 60 * 4 / L, PINK, 2.6) + ct(F_[0] + 4, F_[1] - 44, 'R', PINK, 'start', 13, True)
b += circle(C[0], C[1], 5, 'dt') + t(C[0] + 10, C[1] - 8, 'all three lines meet here', 'sm')
b += t(520, 236, 'three forces in balance must meet at a point', 'sm', 'middle') + t(520, 252, '(or all be parallel)', 'sm', 'middle')
fig3 = fig(3, svg(700, 264, 'Left, a curved member loaded at its two ends with equal and opposite forces along the line joining them. Right, a ladder against a smooth wall whose weight, wall force and floor force have lines of action that meet at one point', b),
           'Left: the two end forces must be equal, opposite and along the line joining the pins. Right: the wall force and the weight fix a point, and the floor reaction has to pass through it. That gives its direction before any calculation.')

# ---------- Figure 4: constraints ----------
b = t(20, 26, 'Three reactions are not always enough', 'ti')
names = [('adequate', 'determinate', TEAL), ('one support too many', 'indeterminate', AMB), ('all reactions parallel', 'slides sideways', PINK), ('reactions meet at a point', 'can rotate', PINK)]
for i, (n1, n2, c) in enumerate(names):
    x, y = 30 + i * 170, 96
    if i < 3:
        b += beam(x, x + 130, y)
    if i == 0:
        b += pin(x + 12, y + 6) + roller(x + 116, y + 6)
    if i == 1:
        b += pin(x + 12, y + 6) + roller(x + 64, y + 6) + roller(x + 116, y + 6)
    if i == 2:
        b += roller(x + 12, y + 6) + roller(x + 64, y + 6) + roller(x + 116, y + 6) + carrow(x + 40, y - 22, x + 92, y - 22, PINK, 2.2)
    if i == 3:
        b += rect(x + 30, y - 24, 70, 40, 'body', 4)
        o = (x + 65, y - 4)
        for p, q in (((x + 65, y + 16), (x + 65, y + 50)), ((x + 30, y - 4), (x, y - 4)), ((x + 95, y + 13.5), (x + 126, y + 31))):
            b += col(p[0], p[1], q[0], q[1], '#cbd5e1', 3) + circle(q[0], q[1], 3.5, 'dt2') + dpoly([o, p])
        b += circle(o[0], o[1], 4, 'dt')
    b += t(x + 65, 168, n1, 'sm', 'middle') + ct(x + 65, 186, n2, c, 'middle', 12.5, True)
fig4 = fig(4, svg(700, 200, 'Four supported bodies: a beam on a pin and roller, a beam with an extra roller, a beam on three rollers that can slide, and a block held by three links whose lines meet at one point so it can rotate', b),
           'Count unknowns, but also look at their directions. Three parallel reactions cannot resist a sideways push; three concurrent ones cannot resist a moment about the point where they meet.')

html = f'''<h4>What this article is for</h4>
<p>The previous article taught you to draw the free-body diagram. This one turns it into numbers. A body in equilibrium has no net force and no net moment, and in a plane that amounts to three scalar equations. Nearly every problem in statics, from beams to trusses to friction, is these three equations applied to a well-chosen body. The art is in choosing the axes, the moment center and the body so that each equation contains only one unknown.</p>
<p>By the end you should be able to find the reactions of any determinate plane body, recognize two- and three-force members, and tell whether a body is properly supported.</p>

<h4>1. The three equations</h4>
<div class="lb-eq">ΣFₓ = 0 &nbsp;&nbsp;&nbsp; ΣF_y = 0 &nbsp;&nbsp;&nbsp; ΣM_O = 0 &nbsp; (about any point O)</div>
<p>They are <b>necessary</b> (if one fails, the body accelerates) and <b>sufficient</b> (if all three hold, it does not). "At rest" and "moving in a straight line at constant velocity without rotating" both count as equilibrium. The point O can be anywhere, on the body or off it.</p>
<p>Three independent equations can find <b>at most three unknowns</b>. A fourth equation, such as moments about another point, is always a combination of the first three. It cannot find a fourth unknown, but it is an excellent <b>check</b>.</p>
{fig1}

<h4>2. Other sets of three</h4>
<p>You may trade force equations for moment equations:</p>
<ul>
<li>ΣFₓ = 0, ΣM_A = 0, ΣM_B = 0, provided line AB is <b>not perpendicular to x</b>.</li>
<li>ΣM_A = 0, ΣM_B = 0, ΣM_C = 0, provided A, B and C are <b>not on one line</b>.</li>
</ul>
<p>If the condition is broken the three equations are not independent and you will end up with 0 = 0. The reward for using moments is that an unknown force whose line passes through the moment center disappears from the equation.</p>
{fig2}

<h4>3. Two- and three-force members</h4>
<p>A <b>two-force member</b> has forces at only two points, no couples, and negligible weight. For balance the two resultants must be <b>equal, opposite and along the line joining the two points</b>, whatever the shape of the member. Recognizing one replaces two unknown components by a single unknown along a known line.</p>
<p>A <b>three-force member</b> has forces at three points. Take moments about the point where two of the lines of action meet: the third force must pass through it too, or there would be a moment. So the three forces are <b>concurrent</b> (or parallel). See Figure 3.</p>
{fig3}

<h4>4. Is the support adequate?</h4>
<ul>
<li><b>Statically determinate:</b> exactly as many independent unknowns as equations, and every motion is prevented.</li>
<li><b>Statically indeterminate:</b> more supports than needed. The extra ones are <b>redundant</b>, and their number, unknowns − 3, is the degree of indeterminacy. Equilibrium still holds, but you need the stiffness of the body to finish (Mechanics of Materials).</li>
<li><b>Improperly constrained:</b> three or more reactions that are all parallel or all meet at a point (Figure 4). Some small motion is not resisted, and the equations break down for a general load.</li>
</ul>
{fig4}

<h4>5. Procedure</h4>
<ol>
<li>Isolate the body and draw a complete FBD with dimensions and axes.</li>
<li>Count unknowns. Look for two-force members first, since they reduce the count.</li>
<li>Take moments about the point where the most unknowns meet. Use components when the perpendicular distance is awkward (Varignon’s theorem).</li>
<li>Sum forces in directions that contain one unknown each. Tilted axes are allowed.</li>
<li>A negative answer means the force acts opposite to your arrow. Keep the sign in later equations.</li>
<li>Check with a moment equation about a point you have not used.</li>
</ol>

<h4>6. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · An overhanging beam</b>Find the reactions of the beam in Figure 2 (pin at A, roller at B, weight negligible).
<p>ΣM_A = 0: 6B − 12(2) − 6(8) = 0, so B = <b>12 kN</b> up. ΣF_y = 0: A_y + 12 − 12 − 6 = 0, so A_y = <b>6 kN</b> up. ΣFₓ = 0: Aₓ = 0. Check, ΣM_B: −6(6) + 12(4) − 6(2) = 0 ✓.</p></div>
<div class="lb-ex"><b>Example 2 · A cantilever</b>A 3 m cantilever is fixed at A. A 5 kN force acts at the free end, down and to the right at 60° below the horizontal.
<p>Components: 2.5 kN right, 4.33 kN down. Aₓ = <b>2.5 kN</b> left, A_y = <b>4.33 kN</b> up, and ΣM_A = 0 gives M_A = 4.33(3) = <b>13.0 kN·m</b> counterclockwise. The horizontal component passes through A and has no moment.</p></div>
<div class="lb-ex"><b>Example 3 · A boom and cable</b>A uniform horizontal boom AB, 4 m long and 50 kg, is pinned to a wall at A. A cable runs from B to the wall 3 m above A. A 2 kN load hangs at B. Find the tension and the reaction at A.
<p>The boom’s weight is {W3:.1f} N at 2 m. The cable forms a 3-4-5 triangle: components 0.6T up and 0.8T toward the wall. ΣM_A = 0: 0.6T(4) = 2000(4) + {W3:.1f}(2), so T = <b>{T3 / 1000:.2f} kN</b>. Aₓ = 0.8T = <b>{Ax3 / 1000:.2f} kN</b> away from the wall; A_y = 2000 + {W3:.1f} − 0.6T = <b>{Ay3:.0f} N</b> up. The boom is not a two-force member, because its weight acts between its ends.</p></div>
<div class="lb-ex"><b>Example 4 · A ladder as a three-force member</b>A uniform 200 N ladder has its foot 3 m from a smooth wall and its top 4 m up. Find the wall and floor forces.
<p>ΣM about the foot: N(4) = 200(1.5), N = <b>75 N</b>. The floor supplies 75 N toward the wall (friction) and 200 N up: R = √(75² + 200²) = <b>{math.hypot(75, 200):.0f} N</b> at tan⁻¹(200/75) = {math.degrees(math.atan(200 / 75)):.1f}° above the floor. Geometry agrees: the line from the foot to the meeting point rises 4 m in 1.5 m, and tan⁻¹(4/1.5) is the same angle.</p></div>
<div class="lb-ex"><b>Example 5 · A bracket with a strut</b>A light horizontal arm is pinned to a wall at A and carries 3 kN at its end C, 2 m out. A strut runs from D, on the wall 1 m below A, to B on the arm, 1 m out. Find the strut force and the pin force at A.
<p>The strut is a two-force member at 45°, pushing the arm up and out with force F. ΣM_A = 0: (F sin 45°)(1) = 3(2), F = <b>{6 / math.sin(D(45)):.2f} kN</b> (compression). Its components are 6 kN each. Aₓ = <b>6 kN</b> toward the wall; A_y = 6 − 3 = <b>3 kN down</b>. The pin holds the arm down, which is easy to get wrong if you guess.</p></div>
<div class="lb-ex"><b>Example 6 · A wheel at a curb</b>A 400 N wheel of radius 0.30 m rests against a 0.10 m curb. What horizontal force at the axle just lifts it off the ground?
<p>At that instant the ground force is zero, so three forces remain: P, W and the curb force at corner C. Moments about C: P(0.30 − 0.10) = 400√(0.30² − 0.20²) = 400({a6:.4f}), P = <b>{P6:.0f} N</b>. Pulling at the top of the wheel instead gives an arm of 0.50 m and needs only {P6b:.0f} N.</p></div>
<div class="lb-ex"><b>Example 7 · Lifting yourself</b>An 80 kg person stands on a 20 kg platform hung from a rope that passes over a fixed pulley and down to the person’s hands. What pull holds the system still?
<p>Isolate person and platform together: two ropes pull up. 2T = 100(9.81), T = <b>490.5 N</b>. The force between the feet and the platform is internal here. To find it, isolate the person: N = 80(9.81) − 490.5 = <b>294.3 N</b>.</p></div>
<div class="lb-ex"><b>Example 8 · Classify</b>A bar has (a) a pin at each end; (b) a fixed end and a roller; (c) two rollers on the same floor.
<p>(a) 4 unknowns, <b>indeterminate</b> to degree 1. (b) 3 + 1 = 4, <b>indeterminate</b> to degree 1. (c) 2 unknowns, <b>partially constrained</b>: it can roll away.</p></div>

<h4>7. Common mistakes</h4>
<ul>
<li>Leaving out a reaction, or drawing a pin as if it were a roller.</li>
<li>Treating a member as two-force when it has weight or a load between its ends.</li>
<li>Writing extra moment equations and expecting them to find a fourth unknown.</li>
<li>Forgetting that a couple has the same moment about every point, and no effect in ΣF.</li>
<li>Using the slanted length instead of the perpendicular distance in a moment.</li>
</ul>

<h4>8. Check yourself</h4>
<ul>
<li>Why does it help to take moments about a pin?</li>
<li>In Example 1, how large must the end load be to lift the beam off A? (12 kN: then 12(4) = P(2) gives P = 24 kN about B. The roller carries everything.)</li>
<li>Can a body be in equilibrium under three forces that neither meet nor are parallel? (No.)</li>
<li>A beam sits on three rollers and is loaded vertically. Can you find the reactions? (No: parallel system, two equations, three unknowns.)</li>
<li>Where must a single force act to balance two known non-parallel forces? (Through the point where their lines meet.)</li>
</ul>

<h4>Summary</h4>
<p>In a plane, ΣFₓ = ΣF_y = ΣM_O = 0 gives three equations and at most three unknowns. Take moments where unknowns intersect. Two-force members carry force along the line joining their pins; three-force members have concurrent or parallel forces. Count the reactions and check their directions before trusting that a body is determinate and properly held.</p>
'''
html = html.replace('(12 kN: then 12(4) = P(2) gives P = 24 kN about B. The roller carries everything.)', '(Moments about B with A_y = 0: 12(4) = P(2), so P = 24 kN.)')
finish('eq2d', html)
