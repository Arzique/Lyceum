# builds dyrela.html: full chapter notes for Varignon Dynamics, Art. 5/6 (relative acceleration in rigid bodies). Run from this folder.
import math
from figs import *


def va(p, v, k):
    """screen end point of world vector v (y up) drawn from screen point p at scale k"""
    return (p[0] + v[0] * k, p[1] - v[1] * k)


def cross(w, r):   # (w k) x (x i + y j)
    return (-w * r[1], w * r[0])


# ---------- numbers ----------
# rolling wheel (Examples 1, 2): r 0.30 m, omega 4 rad/s cw, alpha 2 rad/s^2 cw
rw, ww, aw = 0.30, 4.0, 2.0
aO = rw * aw
aTop = (aO + rw * aw, -rw * ww ** 2)
aFront = (aO - rw * ww ** 2, -rw * aw)
aCont = (0.0, rw * ww ** 2)

# slider-crank at 60 deg (Example 3): crank 0.10 m at 20 rad/s ccw constant, rod 0.30 m
rc, lc, w0, th = 0.10, 0.30, 20.0, math.radians(60)
B = (rc * math.cos(th), rc * math.sin(th))
xA = B[0] + math.sqrt(lc ** 2 - B[1] ** 2)
rAB = (xA - B[0], -B[1])
vB = cross(w0, B)
wAB = -vB[1] / rAB[0]
vA = vB[0] + cross(wAB, rAB)[0]
aB = (-w0 ** 2 * B[0], -w0 ** 2 * B[1])
an = (-wAB ** 2 * rAB[0], -wAB ** 2 * rAB[1])            # from A toward B
# a_A i = aB + an + alpha k x rAB ; k x rAB = (-rAB[1], rAB[0])
alAB = -(aB[1] + an[1]) / rAB[0]
at = cross(alAB, rAB)
aA = aB[0] + an[0] + at[0]

# ladder (Example 4): L 1.2 m, theta 50 deg at the floor, v_A 1.5 m/s constant
L, thl, vAl = 1.2, math.radians(50), 1.5
xa, yb = L * math.cos(thl), L * math.sin(thl)
rBA = (-xa, yb)
wl = vAl / yb                      # ccw positive
all_ = wl ** 2 * xa / yb            # from i equation
aBl = -xa * all_ - wl ** 2 * yb     # j component (negative = down)

# crank vertical (Example 5)
rAB5 = (math.sqrt(lc ** 2 - rc ** 2), -rc)
aB5 = (0.0, -w0 ** 2 * rc)
al5 = -aB5[1] / rAB5[0]
aA5 = -al5 * rAB5[1]

# ---------- Figure 1: the two acceleration terms ----------
b = t(20, 26, 'Relative acceleration of A with respect to B on one rigid body', 'ti')
Bp = (120, 200); Ap = (320, 110)
b += polygon([(Bp[0] - 30, Bp[1] + 22), (Bp[0] + 8, Bp[1] + 34), (Ap[0] + 34, Ap[1] + 10), (Ap[0] + 12, Ap[1] - 28), (Bp[0] - 40, Bp[1] - 18)], 'fl')
b += line(Bp[0], Bp[1], Ap[0], Ap[1], 'ax', '5 4')
ux, uy = (Bp[0] - Ap[0]), (Bp[1] - Ap[1]); d = math.hypot(ux, uy); ux, uy = ux / d, uy / d
n_end = (Ap[0] + 70 * ux, Ap[1] + 70 * uy)
t_end = (Ap[0] + 56 * uy, Ap[1] - 56 * ux)   # perpendicular, sense of a ccw alpha
b += carrow(Ap[0], Ap[1], n_end[0], n_end[1], PINK) + ct(n_end[0] - 6, n_end[1] - 24, '(a_A/B)n = rω²', PINK, 'middle', 12, True)
b += carrow(Ap[0], Ap[1], t_end[0], t_end[1], TEAL) + ct(t_end[0] + 8, t_end[1] + 2, '(a_A/B)t = rα', TEAL, 'start', 12, True)
b += carrow(Bp[0], Bp[1], Bp[0] + 70, Bp[1] + 10, AMB) + ct(Bp[0] + 74, Bp[1] + 20, 'a_B', AMB, 'start', 12, True)
b += circle(Bp[0], Bp[1], 5, 'dt2') + t(Bp[0] - 10, Bp[1] - 8, 'B', 'ti', 'end')
b += circle(Ap[0], Ap[1], 5, 'dt2') + t(Ap[0] + 10, Ap[1] + 18, 'A', 'ti')
b += arcp(Ap[0], Ap[1], 22, 200, 250, 'ax')
b += t(205, 175, 'r', 'sm')
b += t(440, 80, 'normal part: rω², always from A toward B', 'sm')
b += t(440, 98, 'tangential part: rα, perpendicular to AB', 'sm')
b += t(440, 132, 'a_A = a_B + (a_A/B)n + (a_A/B)t', 'ti')
b += t(440, 160, 'a_A = a_B − ω²r_A/B + α × r_A/B', 'ti')
b += t(440, 196, 'ω and α are the body’s; the same', 'sm') + t(440, 212, 'for every pair of its points', 'sm')
fig1 = fig(1, svg(700, 250, 'Two points A and B of a rigid body; A has a normal relative acceleration r omega squared directed toward B and a tangential part r alpha perpendicular to AB, added to the acceleration of B', b),
           'Seen from axes that translate with B, A moves on a circle of radius r about B. So its relative acceleration has the two circular-motion parts: a normal part rω² pointing from A toward B (present whenever the body turns) and a tangential part rα perpendicular to AB.')

# ---------- Figure 2: rolling wheel accelerations ----------
b = t(20, 26, f'Rolling wheel: r = {rw:.2f} m, ω = {ww:.0f} rad/s, α = {aw:.0f} rad/s² (both clockwise)', 'ti')
O = (210, 140); R = 80; k = 16
b += line(60, O[1] + R, 380, O[1] + R, 'ax') + ground(60, 380, O[1] + R)
b += circle(O[0], O[1], R, 'body')
b += carrow(O[0], O[1], *va(O, (aO, 0), k * 4), AMB) + ct(O[0] + 6, O[1] + 20, 'a_O = rα', AMB, 'start', 11, True)
T = (O[0], O[1] - R); F = (O[0] + R, O[1]); Cc = (O[0], O[1] + R)
b += carrow(T[0], T[1], *va(T, aTop, k), PINK) + ct(T[0] + 10, T[1] - 4, 'top', PINK, 'start', 11, True)
b += carrow(F[0], F[1], *va(F, aFront, k), TEAL) + ct(F[0] + 10, F[1] + 26, 'front', TEAL, 'start', 11, True)
b += carrow(Cc[0], Cc[1], *va(Cc, aCont, k), VIO) + ct(Cc[0] + 8, Cc[1] - 30, 'contact', VIO, 'start', 11, True)
for P in (T, F, Cc):
    b += circle(P[0], P[1], 4, 'dt2')
b += circle(O[0], O[1], 4, 'dt2') + t(O[0] - 8, O[1] - 6, 'O', 'ti', 'end')
b += t(430, 70, f'a_O = rα = {aO:.2f} m/s² →', 'ti')
b += t(430, 100, f'top: {aTop[0]:.1f}i − {abs(aTop[1]):.1f}j  ({math.hypot(*aTop):.2f} m/s²)', 'sm')
b += t(430, 122, f'front: −{abs(aFront[0]):.1f}i − {abs(aFront[1]):.1f}j  ({math.hypot(*aFront):.2f} m/s²)', 'sm')
b += t(430, 144, f'contact: {aCont[1]:.1f}j  (rω², straight up)', 'sm')
b += t(430, 180, 'The contact point has zero velocity', 'sm') + t(430, 196, 'but NOT zero acceleration.', 'sm')
b += t(430, 222, 'Arrows: a_O at 4× the scale of the rest.', 'sm')
fig2 = fig(2, svg(700, 250, 'A wheel rolling with clockwise angular velocity and angular acceleration; acceleration arrows at the center, the top point, the front point and the contact point, which accelerates straight up toward the center', b),
           'Each rim point has a_P = a_O + (rω² toward O) + (rα tangent). At the contact the tangential part cancels a_O, leaving rω² straight up. That is why the instantaneous center of zero velocity cannot be used for accelerations.')

# ---------- Figure 3: slider-crank acceleration polygon ----------
b = t(20, 26, 'Slider-crank at θ = 60°: the acceleration polygon', 'ti')
S = 520; O3 = (60, 200)
P3 = lambda x, y: (O3[0] + x * S, O3[1] - y * S)
Bq = P3(*B); Aq = P3(xA, 0)
b += line(O3[0] - 20, O3[1], O3[0] + 220, O3[1], 'ax')
b += line(O3[0], O3[1], Bq[0], Bq[1], 'c1') + line(Bq[0], Bq[1], Aq[0], Aq[1], 'c2')
b += circle(O3[0], O3[1], 5, 'body') + circle(Bq[0], Bq[1], 4, 'body') + rect(Aq[0] - 14, Aq[1] - 10, 28, 20, 'body', 3)
b += t(O3[0] - 4, O3[1] + 18, 'O', 'ti', 'end') + t(Bq[0] - 6, Bq[1] - 6, 'B', 'ti', 'end') + t(Aq[0] + 4, Aq[1] + 26, 'A', 'ti')
b += t(O3[0], 236, f'ω₀ = {w0:.0f} rad/s (constant), OB = {rc} m, AB = {lc} m', 'sm')
# polygon from origin Q
k3 = 3.2; Q = (660, 60)
p1 = va(Q, aB, k3); p2 = va(p1, an, k3); p3 = va(p2, at, k3)
b += carrow(Q[0], Q[1], p1[0], p1[1], AMB) + ct((Q[0] + p1[0]) / 2 + 10, (Q[1] + p1[1]) / 2 + 4, 'a_B', AMB, 'start', 12, True)
b += carrow(p1[0], p1[1], p2[0], p2[1], PINK) + ct((p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2 + 18, 'rω_AB²', PINK, 'middle', 11, True)
b += carrow(p2[0], p2[1], p3[0], p3[1], TEAL) + ct((p2[0] + p3[0]) / 2 - 8, (p2[1] + p3[1]) / 2, 'rα_AB', TEAL, 'end', 11, True)
b += carrow(Q[0], Q[1], p3[0], p3[1], SKY, 2.6) + ct((Q[0] + p3[0]) / 2, Q[1] - 8, 'a_A (horizontal)', SKY, 'middle', 12, True)
b += circle(Q[0], Q[1], 3, 'dt2')
b += t(330, 70, f'a_B = rω₀² = {w0 ** 2 * rc:.0f} m/s², toward O', 'sm')
b += t(330, 90, f'ω_AB = {abs(wAB):.2f} rad/s (from velocities)', 'sm')
b += t(330, 110, f'rω_AB² = {lc * wAB ** 2:.2f} m/s², A → B', 'sm')
b += t(330, 140, f'α_AB = {abs(alAB):.1f} rad/s²', 'ti')
b += t(330, 164, f'a_A = {abs(aA):.1f} m/s² toward O', 'ti')
fig3 = fig(3, svg(700, 250, 'A slider-crank at sixty degrees and its acceleration polygon: the acceleration of B, plus the normal and tangential relative terms, closes on a horizontal acceleration of the piston', b),
           'Start from a_B (known completely), add the normal term rω_AB² (known from the velocity solution, along AB toward B), then a tangential term of unknown size perpendicular to AB. The polygon must close on a horizontal a_A, which fixes both unknowns.')

# ---------- Figure 4: ladder ----------
b = t(20, 26, 'A rod sliding on a floor and wall, bottom pulled at constant speed', 'ti')
S4 = 160; O4 = (90, 225)
P4 = lambda x, y: (O4[0] + x * S4, O4[1] - y * S4)
Aq = P4(xa, 0); Bq = P4(0, yb)
b += line(O4[0], O4[1], O4[0] + 230, O4[1], 'ax') + ground(O4[0], O4[0] + 230, O4[1])
b += line(O4[0], O4[1], O4[0], O4[1] - 175, 'ax')
for yy in range(int(O4[1] - 170), int(O4[1]), 12):
    b += line(O4[0] - 8, yy + 8, O4[0], yy, 'ax')
b += line(Aq[0], Aq[1], Bq[0], Bq[1], 'c2')
b += circle(Aq[0], Aq[1], 5, 'body') + circle(Bq[0], Bq[1], 5, 'body')
b += carrow(Aq[0], Aq[1] - 12, Aq[0] + 50, Aq[1] - 12, AMB) + ct(Aq[0] + 54, Aq[1] - 8, f'v_A = {vAl} m/s', AMB, 'start', 11, True)
b += carrow(Bq[0] + 12, Bq[1], Bq[0] + 12, Bq[1] - aBl * 14, PINK) + ct(Bq[0] + 18, Bq[1] - aBl * 14 - 2, 'a_B', PINK, 'start', 12, True)
b += t(Aq[0] + 6, Aq[1] + 20, 'A', 'ti') + t(Bq[0] + 14, Bq[1] - 8, 'B', 'ti')
b += arcp(Aq[0], Aq[1], 26, 180 - 50, 180, 'ax') + t(Aq[0] - 38, Aq[1] - 6, 'θ', 'sm')
b += t(360, 70, f'L = {L} m, θ = 50°, a_A = 0', 'sm')
b += t(360, 92, f'ω = v_A / (L sin θ) = {wl:.3f} rad/s', 'sm')
b += t(360, 122, 'a_B j = a_A − ω²r_B/A + α × r_B/A', 'ti')
b += t(360, 148, f'i: 0 = ω²(L cos θ) − α(L sin θ) → α = {all_:.2f} rad/s²', 'sm')
b += t(360, 170, f'j: a_B = −α L cos θ − ω² L sin θ = {aBl:.2f} m/s²', 'sm')
b += t(360, 204, 'B speeds up downward even though', 'sm') + t(360, 220, 'A moves at constant speed.', 'sm')
fig4 = fig(4, svg(700, 250, 'A rod with its foot pulled along the floor at constant speed and its top sliding down a wall; the top accelerates downward', b),
           'Even with A at constant speed, the rod’s rotation makes B accelerate. The i equation gives α because B cannot move sideways; the j equation then gives a_B. Both relative terms point down here, so the top of the rod speeds up as it falls.')

html = f'''<h4>What this module is for</h4>
<p>Forces cause accelerations, so the kinetics of rigid bodies in Chapter 6 needs the acceleration of the mass center and the angular acceleration of every moving part. This module takes the relative-velocity method of Art. 5/4 one derivative further. For any two points of one rigid body the accelerations are related by a short vector equation with two relative terms: a normal term that depends on ω and a tangential term that depends on α. In a linkage, it lets you find every angular acceleration and the acceleration of any point, one link at a time.</p>
<p>By the end you should be able to write the relative-acceleration equation, explain each of its terms, find accelerations on rolling wheels, and solve slider-cranks and sliding rods for an unknown α and an unknown acceleration.</p>

<h4>1. The relative-acceleration equation</h4>
<p>Differentiate v_A = v_B + v_A/B with respect to time:</p>
<div class="lb-eq">a_A = a_B + a_A/B</div>
<p>As before, A and B are on the same rigid body, so to an observer translating with B, A moves on a circle of radius r about B. Its relative acceleration is that of circular motion (Art. 2/5 and 5/2): a <b>normal</b> part of size rω², pointing from A toward B, and a <b>tangential</b> part of size rα, perpendicular to AB (Figure 1).</p>
<div class="lb-eq">a_A = a_B + (a_A/B)n + (a_A/B)t &nbsp;&nbsp;&nbsp; (a_A/B)n = rω² (A toward B), &nbsp; (a_A/B)t = rα (perpendicular to AB)</div>
<p>In vector form, with ω = ωk and α = αk for plane motion:</p>
<div class="lb-eq">a_A = a_B + ω × (ω × r_A/B) + α × r_A/B = a_B − ω² r_A/B + α × r_A/B</div>
''' + fig1 + f'''
<p>The normal term is fixed once the velocities are known, because it needs only ω. The tangential term contains α, which is usually one of the unknowns. So the order of work is always: <b>velocities first</b> (Art. 5/4 or 5/5), then accelerations. A 2D vector equation gives two scalar equations and so two unknowns; typically α and the size of one acceleration whose direction is known, such as a slider’s.</p>
<p>The cross product works the same way as for velocities: α × (xi + yj) = α(−yi + xj), and −ω²r_A/B simply points from A back toward B.</p>

<h4>2. Rolling wheels</h4>
<p>For a wheel of radius r rolling without slipping on a flat surface, the center moves on a straight line with v_O = rω. Differentiating gives a_O = rα along the surface. Every other point follows from the relative-acceleration equation with B = O (Figure 2):</p>
<div class="lb-eq">a_P = a_O + α × r_P/O − ω² r_P/O</div>
<p>The surprise is the contact point. Its velocity is zero, but its acceleration is rω², straight up toward the center. The tangential part rα exactly cancels a_O; the normal part remains. That is the reason the instantaneous center of zero velocity (Art. 5/5) <b>cannot</b> be used as a pivot for accelerations: it is generally an accelerating point, and it changes from instant to instant.</p>
''' + fig2 + f'''
<p>The top point accelerates forward by 2rα and down by rω². On a wheel turning at constant speed (α = 0), every rim point has only the centripetal part rω² toward O, just as on a fixed wheel.</p>

<h4>3. Solving linkages</h4>
<p>The procedure for a mechanism:</p>
<ol>
<li><b>Solve the velocities</b> for the instant, getting ω for every link.</li>
<li><b>Choose a link</b> whose one end has a known acceleration (a crank pin: a_B = −ω₀² r_B + α₀ × r_B).</li>
<li><b>Write a_A = a_B − ω² r_A/B + α × r_A/B</b> and mark what is known: a_B completely, the normal term completely, the direction of the tangential term (perpendicular to AB) and the direction of a_A (a slider along its guide, or a pin on another link).</li>
<li><b>Solve</b> by components or by drawing the acceleration polygon (Figure 3), which closes only for the right sizes of the two unknowns.</li>
<li><b>Move to the next link</b> through the shared pin.</li>
</ol>
<p>For a slider-crank whose crank turns at a constant rate, the crank pin has only a centripetal acceleration rω₀² toward O. The rod then contributes its own normal term, and the tangential term adjusts to make the piston’s acceleration horizontal.</p>
''' + fig3 + f'''

<h4>4. Rods and sliders</h4>
<p>When both ends of a link slide on guides, both accelerations have known directions. Their sizes and α are three unknowns, so one more fact is needed: usually that one end’s motion is given. The sliding rod of Figure 4 is the classic case: the foot A is pulled at constant speed, so a_A = 0. The top B must move along the wall, so its acceleration is vertical. Writing the equation with B relative to A gives an i equation, which fixes α, and a j equation, which gives a_B.</p>
''' + fig4 + f'''
<p>The result is worth remembering: a rod whose foot is pulled at constant speed still has an angular acceleration, and its top speeds up as it falls. The velocities change because the geometry changes, even with no change in the input speed.</p>

<h4>5. Common mistakes</h4>
<ul>
<li>Leaving out the normal term rω². It is present whenever the link rotates, even if α = 0.</li>
<li>Pointing the normal term from B to A. It points from A toward B, the center of A’s relative circle.</li>
<li>Trying accelerations before the velocities are solved. The ω in the normal term must be known first.</li>
<li>Treating the instantaneous center as a fixed pivot for accelerations. It works for velocities only.</li>
<li>Assuming the contact point of a rolling wheel has zero acceleration. It has rω² toward the center.</li>
<li>Using the crank’s ω or α for the connecting rod. Every link has its own.</li>
</ul>

<h4>6. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · Top of a rolling wheel</b>A wheel of radius {rw:.2f} m rolls to the right without slipping with ω = {ww:.0f} rad/s and α = {aw:.0f} rad/s², both clockwise. Find the acceleration of the top point.
<p>a_O = rα = {aO:.2f} m/s² to the right. With ω = −{ww:.0f}k, α = −{aw:.0f}k and r_T/O = {rw:.2f}j: α × r = −{aw:.0f}k × {rw:.2f}j = {rw * aw:.2f}i; −ω²r = −{ww ** 2:.0f}({rw:.2f}j) = −{rw * ww ** 2:.1f}j. So a_T = <b>{aTop[0]:.1f}i − {abs(aTop[1]):.1f}j m/s²</b>, of size {math.hypot(*aTop):.2f} m/s².</p></div>
<div class="lb-ex"><b>Example 2 · Front point and contact point</b>For the same wheel, find the acceleration of the point level with the hub at the front, and of the contact point.
<p>Front: r = {rw:.2f}i. α × r = −{aw:.0f}k × {rw:.2f}i = −{rw * aw:.2f}j; −ω²r = −{rw * ww ** 2:.1f}i. a_F = {aO:.2f}i − {rw * ww ** 2:.1f}i − {rw * aw:.2f}j = <b>{aFront[0]:.1f}i − {abs(aFront[1]):.1f}j m/s²</b> ({math.hypot(*aFront):.2f} m/s²). Contact: r = −{rw:.2f}j. α × r = −{rw * aw:.2f}i, which cancels a_O; −ω²r = +{rw * ww ** 2:.1f}j. a_C = <b>{aCont[1]:.1f} m/s² straight up</b>, although its velocity is zero.</p></div>
<div class="lb-ex"><b>Example 3 · Slider-crank at 60°</b>Crank OB = {rc} m turns at a constant {w0:.0f} rad/s counter-clockwise; rod AB = {lc} m; the piston A slides on the horizontal line through O. At θ = 60° the velocity analysis gave ω_AB = {abs(wAB):.2f} rad/s clockwise. Find α_AB and a_A (Figure 3).
<p>a_B = −ω₀² r_B = −{w0 ** 2:.0f}({B[0]:.3f}i + {B[1]:.4f}j) = {aB[0]:.1f}i {aB[1]:.2f}j m/s². r_A/B = {rAB[0]:.4f}i − {abs(rAB[1]):.4f}j m. Normal term: −ω_AB² r_A/B = {an[0]:.2f}i + {an[1]:.2f}j. Tangential: α k × r_A/B = α({abs(rAB[1]):.4f}i + {rAB[0]:.4f}j). Since a_A is horizontal, the j equation is 0 = {aB[1]:.2f} + {an[1]:.2f} + {rAB[0]:.4f}α, so α_AB = <b>{alAB:.1f} rad/s²</b> (counter-clockwise). The i equation gives a_A = {aB[0]:.1f} + ({an[0]:.2f}) + {abs(rAB[1]):.4f}({alAB:.1f}) = <b>{aA:.1f} m/s²</b>, that is {abs(aA):.1f} m/s² toward O.</p></div>
<div class="lb-ex"><b>Example 4 · Sliding rod</b>A {L} m rod has its foot A on the floor and its top B against a wall. At θ = 50° (measured at the floor) the foot is pulled away from the wall at a constant {vAl} m/s. Find α and a_B (Figure 4).
<p>Velocities first: ω = v_A/(L sin θ) = {vAl}/{yb:.3f} = {wl:.3f} rad/s. With r_B/A = −{xa:.3f}i + {yb:.3f}j and a_A = 0: a_B j = α k × r_B/A − ω²r_B/A = α(−{yb:.3f}i − {xa:.3f}j) − {wl ** 2:.3f}(−{xa:.3f}i + {yb:.3f}j). i: 0 = −{yb:.3f}α + {wl ** 2 * xa:.3f}, so α = <b>{all_:.2f} rad/s²</b>. j: a_B = −{xa:.3f}({all_:.2f}) − {wl ** 2 * yb:.3f} = <b>{aBl:.2f} m/s²</b>, that is {abs(aBl):.2f} m/s² downward.</p></div>
<div class="lb-ex"><b>Example 5 · Slider-crank with the crank vertical</b>In the slider-crank of Example 3, the crank is vertical with B above O. Find α_AB and a_A.
<p>From Art. 5/4, ω_AB = 0 at this instant, so there is no normal term. a_B = −{w0 ** 2:.0f}(0.10j) = {aB5[1]:.0f}j m/s². r_A/B = {rAB5[0]:.4f}i − {rc}j, so α k × r_A/B = α({rc}i + {rAB5[0]:.4f}j). j: 0 = {aB5[1]:.0f} + {rAB5[0]:.4f}α, α_AB = <b>{al5:.1f} rad/s²</b> (counter-clockwise). i: a_A = {rc}({al5:.1f}) = <b>{aA5:.2f} m/s²</b>, away from O. Even with ω_AB = 0 the rod has a large α: zero angular velocity does not mean zero angular acceleration.</p></div>

<h4>7. Check yourself</h4>
<ul>
<li>Which term of a_A = a_B − ω²r_A/B + α × r_A/B can you evaluate before you know α? Why must the velocity solution come first?</li>
<li>A wheel rolls at constant speed. What are the accelerations of its center, its top point and its contact point?</li>
<li>Why can’t you take moments about the instantaneous center of zero velocity to find accelerations?</li>
<li>In Example 4, what happens to a_B as θ gets small? What does that say about the rod’s top near the floor?</li>
<li>In Example 5 the rod has ω = 0 but α ≠ 0. Describe a simple motion where the same is true.</li>
</ul>

<h4>Summary</h4>
<p>For two points of a rigid body, a_A = a_B + (a_A/B)n + (a_A/B)t, with (a_A/B)n = rω² from A toward B and (a_A/B)t = rα perpendicular to AB; in vectors, a_A = a_B − ω²r_A/B + α × r_A/B. Solve velocities first so every ω is known, then solve each acceleration equation for two unknowns, usually α and the size of an acceleration with a known direction. A rolling wheel has a_O = rα, and its contact point accelerates at rω² toward the center, so the instantaneous center is not an acceleration pivot.</p>
'''
finish('dyrela', html)
