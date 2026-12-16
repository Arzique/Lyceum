# builds result2d.html: long chapter notes for Varignon, Ch 2A (Art. 2/6: resultants of coplanar force systems). Run from this folder.
import math
from figsx import *

D = math.radians

# ---------- numbers ----------
# Example 1 / Figure 1: three forces and a couple on a plate
F = [('F₁', 400.0, 0.0, 0.0, 2.0), ('F₂', 0.0, 600.0, 3.0, 0.0), ('F₃', -300 * math.cos(D(30)), -300 * math.sin(D(30)), 3.0, 2.0)]
C1 = 200.0   # N·m counter-clockwise
Rx1 = sum(f[1] for f in F); Ry1 = sum(f[2] for f in F)
Mf = [f[3] * f[2] - f[4] * f[1] for f in F]
M1 = sum(Mf) + C1
R1 = math.hypot(Rx1, Ry1); th1 = math.degrees(math.atan2(Ry1, Rx1))
d1 = abs(M1) / R1; b1 = M1 / Ry1
# Example 2: parallel loads on a beam
L2 = [(2.0, 1.0), (4.0, 3.0), (3.0, 5.0)]
R2 = sum(p for p, x in L2); x2 = sum(p * x for p, x in L2) / R2
# Example 3: resultant is a couple
F3, s3 = 300.0, 0.5
# Example 4: topic example
Rx4, Ry4, M4 = 66.9, 132.4, -237.0
R4 = math.hypot(Rx4, Ry4); th4 = math.degrees(math.atan2(Ry4, Rx4)); d4 = abs(M4) / R4; b4 = M4 / Ry4
# Example 5: two loads on a frame, both intercepts
Rx5, Ry5 = 2.0, -6.0
M5 = (0 * 0 - 4 * 2.0) + (3 * -6.0 - 0)
bx5 = M5 / Ry5; by5 = -M5 / Rx5

# ---------- Figure 1: reduce, then place ----------
b = t(20, 26, 'A force system on a plate, its force–couple system at O, and the single resultant', 'ti')
S = 45
def P(x, y, ox, oy):
    return (ox + x * S, oy - y * S)
panels = [(70, 190), (300, 190), (510, 190)]
for k, (ox, oy) in enumerate(panels):
    b += rect(ox, oy - 2 * S, 3 * S, 2 * S, 'fl', 2) + circle(ox, oy, 4, 'dt2') + t(ox - 6, oy + 16, 'O', 'ti', 'end')
ox, oy = panels[0]
# F1 pulls right on the left edge: tail outside, head at the point
p = P(0, 2, ox, oy)
b += carrow(p[0] - 40, p[1], p[0], p[1], AMB) + ct(p[0] - 22, p[1] - 8, 'F₁', AMB, 'middle', 12, True)
# F2 pushes up at the bottom-right corner
p = P(3, 0, ox, oy)
b += carrow(p[0], p[1] + 40, p[0], p[1], AMB) + ct(p[0] + 6, p[1] + 36, 'F₂', AMB, 'start', 12, True)
# F3 at 30 deg below the leftward direction, acting at the top-right corner
p = P(3, 2, ox, oy)
c30, s30 = math.cos(D(30)), math.sin(D(30))
b += carrow(p[0] + 40 * c30, p[1] - 40 * s30, p[0], p[1], AMB) + ct(p[0] + 40 * c30 + 4, p[1] - 40 * s30 - 2, 'F₃', AMB, 'start', 12, True)
cc = P(1.5, 1.0, ox, oy)
b += arcp(cc[0], cc[1], 16, 200, 340, 'ax') + carrow(cc[0] + 16 * math.cos(D(340)) - 2, cc[1] + 6, cc[0] + 16 * math.cos(D(340)) + 1, cc[1] - 2, VIO, 1.6, 6) + ct(cc[0], cc[1] - 22, f'{C1:.0f} N·m', VIO, 'middle', 11, True)
b += t(ox + 1.5 * S, 248, 'original system', 'sm', 'middle')
# panel 2: R and M_O at O
ox, oy = panels[1]
sc2 = 0.16
b += carrow(ox, oy, ox + Rx1 * sc2, oy - Ry1 * sc2, PINK, 2.6) + ct(ox + Rx1 * sc2 + 6, oy - Ry1 * sc2 + 4, 'R', PINK, 'start', 13, True)
b += arcp(ox, oy, 22, 100, 250, 'ax') + ct(ox - 26, oy - 20, 'M_O', VIO, 'end', 12, True)
b += t(ox + 1.5 * S, 248, f'R and M_O = {M1:.0f} N·m at O', 'sm', 'middle')
# panel 3: R alone at the x-intercept
ox, oy = panels[2]
pb = (ox + b1 * S, oy)
b += carrow(pb[0], pb[1], pb[0] + Rx1 * sc2, pb[1] - Ry1 * sc2, PINK, 2.6) + ct(pb[0] + Rx1 * sc2 + 6, pb[1] - Ry1 * sc2 + 4, 'R', PINK, 'start', 13, True)
b += col(pb[0] - Rx1 * sc2 * 0.4, pb[1] + Ry1 * sc2 * 0.4, pb[0] + Rx1 * sc2 * 1.3, pb[1] - Ry1 * sc2 * 1.3, '#64748b', 1, '4 3')
b += circle(pb[0], pb[1], 3, 'dt') + t(pb[0] - 10, pb[1] + 18, f'b = {b1:.2f} m', 'sm', 'end')
b += t(ox + 1.5 * S, 248, 'single resultant', 'sm', 'middle')
b += t(250, 150, '→', 'ti', 'middle') + t(470, 150, '→', 'ti', 'middle')
fig1 = fig(1, svg(700, 262, 'Three panels: a plate with three forces and a couple; the equivalent force R and couple M at the corner O; and R alone, moved so that it crosses the x axis at distance b from O', b),
           'Step 1: move every force to O, picking up its moment, and add the forces into R and the moments (with any applied couples) into M_O. Step 2: slide R sideways until its own moment about O equals M_O. The single force R on that line has exactly the same external effect as the original system.')

# ---------- Figure 2: locating the line ----------
b = t(20, 26, 'Where does R act? Two ways to place its line of action', 'ti')
O = (120, 190)
b += line(O[0] - 20, O[1], O[0] + 280, O[1], 'ax') + line(O[0], O[1] + 20, O[0], O[1] - 140, 'ax') + t(O[0] + 284, O[1] + 4, 'x', 'sm') + t(O[0] - 6, O[1] - 136, 'y', 'sm', 'end')
b += circle(O[0], O[1], 4, 'dt2') + t(O[0] - 8, O[1] + 16, 'O', 'ti', 'end')
ang = math.atan2(Ry1, Rx1); ux, uy = math.cos(ang), math.sin(ang)
B = (O[0] + 150, O[1])
b += col(B[0] - ux * 60, B[1] + uy * 60, B[0] + ux * 150, B[1] - uy * 150, '#64748b', 1, '4 3')
b += carrow(B[0], B[1], B[0] + ux * 80, B[1] - uy * 80, PINK, 2.6) + ct(B[0] + ux * 80 + 6, B[1] - uy * 80, 'R', PINK, 'start', 13, True)
b += carrow(B[0], B[1], B[0], B[1] - uy * 80, PINK, 1.4) + ct(B[0] + 6, B[1] - uy * 60, 'R_y', PINK, 'start', 11, False)
b += carrow(B[0], B[1], B[0] + ux * 80, B[1], PINK, 1.4) + ct(B[0] + ux * 80 + 4, B[1] + 16, 'R_x', PINK, 'start', 11, False)
b += circle(B[0], B[1], 3, 'dt') + t(B[0] - 10, B[1] + 16, 'b', 'sm', 'end')
# perpendicular distance d
fx = B[0] - (B[0] - O[0]) * ux * ux; fy = B[1] + (B[0] - O[0]) * ux * uy
b += col(O[0], O[1], fx, fy, SKY, 1.6) + ct((O[0] + fx) / 2 - 4, (O[1] + fy) / 2 + 18, 'd', SKY, 'middle', 13, True)
b += t(440, 76, 'Perpendicular distance:', 'sm') + t(440, 96, 'R d = |M_O|', 'ti')
b += t(440, 128, 'x-intercept: only R_y has a', 'sm') + t(440, 144, 'moment about O from there:', 'sm') + t(440, 164, 'b = M_O / R_y', 'ti')
b += t(440, 196, 'Whole line:  x R_y − y R_x = M_O', 'ti')
fig2 = fig(2, svg(700, 250, 'Axes with origin O and the resultant R drawn on its line of action, crossing the x axis at b, with the perpendicular distance d from O', b),
           'Either use the perpendicular distance d = |M_O|/R and choose the side that gives R the right sense of moment, or slide R along its line to where it crosses an axis. At the x-intercept, R_x passes through O and only R_y has a moment, so b = M_O/R_y.')

# ---------- Figure 3: parallel forces ----------
b = t(20, 26, 'Parallel forces on a beam: R = ΣF acts at x̄ = Σ(F x)/ΣF', 'ti')
y0 = 170; x0 = 80; Sx = 80
b += rect(x0, y0, 6 * Sx, 14, 'body', 2)
b += path(f'M {x0} {y0 + 14} l -12 22 l 24 0 Z', 'fl') + circle(x0 + 6 * Sx, y0 + 24, 9, 'body')
for p, x in L2:
    xx = x0 + x * Sx
    b += carrow(xx, y0 - 20 - p * 14, xx, y0, AMB) + ct(xx - 6, y0 - 24 - p * 14 + 10, f'{p:.0f} kN', AMB, 'end', 12, True)
    b += t(xx, y0 + 34, f'{x:.0f} m', 'sm', 'middle')
xr = x0 + x2 * Sx
b += f'<line x1="{xr:.1f}" y1="{y0 - 130}" x2="{xr:.1f}" y2="{y0 - 1}" stroke="{PINK}" stroke-width="3" stroke-dasharray="6 4"/>'
b += carrow(xr, y0 - 40, xr, y0 - 2, PINK, 3) + ct(xr + 8, y0 - 118, f'R = {R2:.0f} kN', PINK, 'start', 13, True)
b += t(xr + 8, y0 - 102, f'at x̄ = {x2:.3f} m', 'sm', 'start')
b += t(x0, 240, 'Moments about the left end:  R x̄ = 2(1) + 4(3) + 3(5) = 29 kN·m', 'sm')
fig3 = fig(3, svg(700, 256, 'A beam with three downward loads of 2, 4 and 3 kilonewtons at 1, 3 and 5 meters, and their resultant of 9 kilonewtons at 3.22 meters', b),
           'For parallel forces R is simply the sum of the loads, and its position comes from one moment equation. This is the same calculation as finding a center of gravity, and it is how distributed loads are replaced by a single force in Chapter 5.')

# ---------- Figure 4: special cases ----------
b = t(20, 26, 'Three possible outcomes of the reduction', 'ti')
cases = [('concurrent forces', 'R through the common point', 0), ('ΣF = 0, ΣM ≠ 0', 'the resultant is a couple', 1), ('ΣF ≠ 0', 'a single force on a definite line', 2)]
for i, (h, sub, kind) in enumerate(cases):
    cx = 120 + i * 230; cy = 134
    b += t(cx, 60, h, 'ti', 'middle') + t(cx, 226, sub, 'sm', 'middle')
    if kind == 0:
        for a in (20, 140, 260):
            b += carrow(cx, cy, cx + 50 * math.cos(D(a)), cy - 50 * math.sin(D(a)), AMB, 2)
        b += carrow(cx, cy, cx + 34, cy - 52, PINK, 2.6) + circle(cx, cy, 4, 'dt2')
    elif kind == 1:
        b += carrow(cx - 60, cy + 30, cx + 20, cy + 30, AMB) + carrow(cx + 60, cy - 30, cx - 20, cy - 30, AMB)
        b += arcp(cx, cy, 24, 120, 420, 'ax') + ct(cx, cy + 5, 'M', VIO, 'middle', 13, True)
    else:
        b += rect(cx - 60, cy - 30, 120, 60, 'fl', 3)
        b += carrow(cx - 20, cy + 50, cx + 20, cy - 50, PINK, 2.6) + ct(cx + 24, cy - 46, 'R', PINK, 'start', 13, True)
fig4 = fig(4, svg(700, 240, 'Three small sketches: concurrent forces with a resultant through their common point; two equal opposite forces giving a pure couple; and a general system reducing to one force on a line', b),
           'If the forces all meet at one point, R passes through it and no moment work is needed. If the forces add to zero but their moments do not, no single force can replace them: the resultant is a couple, the same about every point. Otherwise the system reduces to one force R on one definite line.')

html = f'''<h4>What this module is for</h4>
<p>Real structures carry many loads at once: wind on a sign, people and furniture on a floor, cables and weights on a bracket. Before working out support reactions or internal forces, it is often useful to ask what a whole set of loads adds up to. The <b>resultant</b> is the simplest system that has the same external effect on a rigid body as the original forces. Finding it uses everything from Arts. 2/3 to 2/5: force components, moments, and force–couple systems. It is also the key step in replacing distributed loads by single forces later in the course.</p>
<p>By the end you should be able to reduce any set of coplanar forces and couples to a force–couple system at a point, find the single resultant force and its line of action, handle parallel and concurrent forces quickly, and recognise when the resultant is a couple.</p>

<h4>1. Reducing the system to a point</h4>
<p>From Art. 2/5, any force can be moved to a new point O if we add a couple equal to its moment about O. Do this for every force in the system. At O you then have a set of concurrent forces, which add as vectors, and a set of couples, which add as scalars in a plane:</p>
<div class="lb-eq">R = ΣF &nbsp; (R_x = ΣF_x, &nbsp; R_y = ΣF_y) &nbsp;&nbsp;&nbsp;&nbsp; M_O = Σ(Fd) + ΣM</div>
<p>R and M_O together, the <b>force–couple system at O</b>, are equivalent to the original forces (Figure 1, middle). R is the same whichever point you choose; M_O depends on the point. In components, each force’s moment about O is M = xF_y − yF_x, with counter-clockwise positive.</p>
''' + fig1 + f'''

<h4>2. The single resultant force</h4>
<p>If R is not zero, the force–couple system at O can be replaced by R alone, moved to a line where its own moment about O equals M_O (Figure 1, right). The perpendicular distance from O to that line is</p>
<div class="lb-eq">R d = |M_O|</div>
<p>with the line placed on the side of O that gives R the same sense of rotation as M_O. A cleaner way is to find where the line crosses an axis (Figure 2). At a point (b, 0) on the x axis, R_x passes through O and has no moment, so</p>
<div class="lb-eq">b = M_O / R_y &nbsp;&nbsp;&nbsp; (and the y-intercept is −M_O / R_x)</div>
<p>The full equation of the line comes from r × R = M_O: <b>x R_y − y R_x = M_O</b>. Signs take care of the side automatically.</p>
''' + fig2 + f'''

<h4>3. Parallel and concurrent forces</h4>
<p>For <b>parallel forces</b>, such as loads on a beam (Figure 3), take one axis along the forces. R is the algebraic sum of the loads, and its position x̄ comes from one moment equation: R x̄ = Σ(F x). This is the same calculation as finding a centroid or a center of gravity.</p>
''' + fig3 + f'''
<p>For <b>concurrent forces</b> (all lines of action through one point), the moments about that point are zero, so R simply acts through it. This was the case in Art. 2/3.</p>

<h4>4. When the resultant is a couple</h4>
<p>If ΣF = 0 but the moments do not cancel, no single force can replace the system: the resultant is a <b>couple</b> of moment M, the same about every point (Figure 4, middle). And if both R and M_O are zero, the system is in equilibrium, which is the subject of Chapter 3.</p>
''' + fig4 + f'''

<h4>5. Common mistakes</h4>
<ul>
<li>Placing R on the wrong side of O. Check that R’s moment about O has the sense of M_O, or use the signed intercept formulas.</li>
<li>Leaving applied couples out of M_O.</li>
<li>Concluding there is "no resultant" when ΣF = 0 but ΣM ≠ 0. The resultant is a couple.</li>
<li>Using b = M_O/R_x for the x-intercept. At a point on the x axis only R_y has a moment.</li>
<li>Mixing sign conventions: decide counter-clockwise positive once and keep it.</li>
<li>Adding the moments of forces about different points.</li>
</ul>

<h4>6. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · Three forces and a couple on a plate</b>A 3 m × 2 m plate has its lower-left corner at O. F₁ = 400 N acts to the right at (0, 2) m; F₂ = 600 N acts upward at (3, 0) m; F₃ = 300 N acts at (3, 2) m, pointing left and down at 30° below the horizontal; and a {C1:.0f} N·m counter-clockwise couple acts on the plate (Figure 1). Find the resultant and where its line crosses the x axis.
<p>Components: F₃ = (−{abs(F[2][1]):.1f}, −{abs(F[2][2]):.1f}) N. R_x = 400 − {abs(F[2][1]):.1f} = {Rx1:.1f} N; R_y = 600 − {abs(F[2][2]):.1f} = {Ry1:.1f} N. R = <b>{R1:.1f} N at {th1:.1f}°</b> above the x axis.</p>
<p>Moments about O (M = xF_y − yF_x): F₁: −2(400) = {Mf[0]:.0f}; F₂: 3(600) = {Mf[1]:.0f}; F₃: 3(−{abs(F[2][2]):.0f}) − 2(−{abs(F[2][1]):.1f}) = {Mf[2]:.1f}; couple +{C1:.0f}. M_O = <b>{M1:.1f} N·m</b> (counter-clockwise). Line: d = {M1:.1f}/{R1:.1f} = {d1:.3f} m, and b = M_O/R_y = <b>{b1:.3f} m</b> to the right of O.</p></div>
<div class="lb-ex"><b>Example 2 · Loads on a beam</b>A beam carries downward loads of 2 kN at 1 m, 4 kN at 3 m and 3 kN at 5 m from its left end (Figure 3). Find the single equivalent force.
<p>R = 2 + 4 + 3 = <b>{R2:.0f} kN</b> downward. Moments about the left end: R x̄ = 2(1) + 4(3) + 3(5) = 29 kN·m, so x̄ = 29/9 = <b>{x2:.3f} m</b>. A single 9 kN load at 3.22 m produces the same support reactions as the three loads.</p></div>
<div class="lb-ex"><b>Example 3 · A resultant that is a couple</b>A {F3:.0f} N force acts to the right along the x axis and a {F3:.0f} N force acts to the left along the line y = {s3} m. Find the resultant.
<p>R = {F3:.0f} − {F3:.0f} = 0. Moment about O: the force on the x axis has none; the leftward force at y = {s3} m gives −yF_x = −{s3}(−{F3:.0f}) = +{F3 * s3:.0f} N·m. The resultant is a <b>{F3 * s3:.0f} N·m counter-clockwise couple</b>. About any other point you get the same {F3 * s3:.0f} N·m.</p></div>
<div class="lb-ex"><b>Example 4 · From a force–couple system to one force</b>A system reduces at O to R = {Rx4}i + {Ry4}j N and M_O = {M4:.0f} N·m. Find R’s size and direction, the distance d, and the x-intercept.
<p>R = √({Rx4}² + {Ry4}²) = <b>{R4:.1f} N</b> at {th4:.1f}°. d = |M_O|/R = {abs(M4):.0f}/{R4:.1f} = <b>{d4:.3f} m</b>. b = M_O/R_y = {M4:.0f}/{Ry4} = <b>{b4:.3f} m</b>: the line crosses the x axis {abs(b4):.2f} m to the left of O, where an up-and-right R has the clockwise moment it needs.</p></div>
<div class="lb-ex"><b>Example 5 · Both intercepts</b>A frame carries a 2 kN force to the right at (0, 4) m and a 6 kN force downward at (3, 0) m. Find where the resultant’s line crosses each axis.
<p>R = 2i − 6j kN. M_O: first force −4(2) = −8; second 3(−6) = −18; M_O = {M5:.0f} kN·m (clockwise). x-intercept b = M_O/R_y = {M5:.0f}/(−6) = <b>{bx5:.3f} m</b>. y-intercept = −M_O/R_x = <b>{by5:.0f} m</b>. Check with the line equation x R_y − y R_x = M_O: at ({bx5:.3f}, 0), {bx5:.3f}(−6) = {bx5 * -6:.0f} ✓.</p></div>

<h4>7. Check yourself</h4>
<ul>
<li>Why is R the same for every reduction point, but M_O is not?</li>
<li>A system has R ≠ 0. Can its resultant ever be a couple? Can it be a force through any point you like?</li>
<li>In Example 1, what couple would you need to add so that the resultant passes through O?</li>
<li>Two parallel forces of 5 kN and 3 kN act in the same direction 2 m apart. Where is their resultant?</li>
<li>Why is the x-intercept formula b = M_O/R_y and not M_O/R_x?</li>
</ul>

<h4>Summary</h4>
<p>Any coplanar system of forces and couples reduces to a force–couple system at a point O: R = ΣF and M_O = Σ(Fd) + ΣM. If R ≠ 0, it can be replaced by R alone on the line where R d = |M_O|; the line crosses the x axis at b = M_O/R_y and satisfies x R_y − y R_x = M_O. Parallel forces have R = ΣF at x̄ = Σ(Fx)/ΣF; concurrent forces have R through the common point. If ΣF = 0 and M_O ≠ 0, the resultant is a couple.</p>
'''
finish('result2d', html)
