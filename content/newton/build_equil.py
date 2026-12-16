# builds equil.html: the long chapter notes for Newton, equilibrium of a particle. Run from this folder.
import math
from figsx import *

g = 9.8
D = math.radians

# ---------- numbers ----------
m1, a1, b1 = 10.0, 30, 60
W1 = m1 * g
T1a = W1 * math.cos(D(b1)) / math.sin(D(a1 + b1)); T1b = W1 * math.cos(D(a1)) / math.sin(D(a1 + b1))
m2, th2 = 20.0, 25
W2 = m2 * g
T2p, N2p = W2 * math.sin(D(th2)), W2 * math.cos(D(th2))
T2h, N2h = W2 * math.tan(D(th2)), W2 / math.cos(D(th2))
m3, al3 = 50.0, 10
T3 = m3 * g / (2 * math.sin(D(al3)))
m4 = 40.0
W4 = m4 * g; TB4 = W4 / math.sin(D(45)); TA4 = TB4 * math.cos(D(45))
m6, F6 = 10.0, 40.0
th6 = math.degrees(math.atan(F6 / (m6 * g))); T6 = math.hypot(F6, m6 * g)

# ---------- Figure 1: a sign on two cords, and the knot's free-body diagram ----------
b = t(20, 26, 'A sign hung from two cords: isolate the knot', 'ti')
K = (190, 110)
Yc = 48
b += ceiling(40, 330, Yc)
LA = (K[0] - (K[1] - Yc) / math.tan(D(a1)), Yc); LB = (K[0] + (K[1] - Yc) / math.tan(D(b1)), Yc)
b += rope(LA, K) + rope(LB, K) + rope(K, (K[0], 150))
b += rect(K[0] - 50, 150, 100, 44, 'body', 4) + t(K[0], 177, 'SIGN', 'sm', 'middle')
b += arcp(LA[0], Yc, 26, -a1, 0, 'ax') + t(LA[0] + 30, Yc + 16, '30°', 'sm') + arcp(LB[0], Yc, 22, 180, 180 + b1, 'ax') + t(LB[0] - 26, Yc + 18, '60°', 'sm', 'end')
b += circle(K[0], K[1], 4, 'dt2') + t(K[0] + 8, K[1] + 4, 'knot', 'sm')
C = (500, 130)
b += circle(C[0], C[1], 4.5, 'dt2')
b += carrow(C[0], C[1], C[0] - 80 * math.cos(D(a1)), C[1] - 80 * math.sin(D(a1)), PINK) + ct(C[0] - 84 * math.cos(D(a1)) - 4, C[1] - 84 * math.sin(D(a1)), 'T₁', PINK, 'end', 13, True)
b += carrow(C[0], C[1], C[0] + 80 * math.cos(D(b1)), C[1] - 80 * math.sin(D(b1)), TEAL) + ct(C[0] + 84 * math.cos(D(b1)) + 4, C[1] - 84 * math.sin(D(b1)), 'T₂', TEAL, 'start', 13, True)
b += carrow(C[0], C[1], C[0], C[1] + 70, '#94a3b8') + ct(C[0] + 6, C[1] + 70, 'W = 98 N', '#94a3b8', 'start', 12, True)
b += col(C[0] - 90, C[1], C[0] + 90, C[1], '#64748b', 1, '4 3')
b += arcp(C[0], C[1], 30, 180 - a1, 180, 'ax') + t(C[0] - 42, C[1] - 4, '30°', 'sm', 'end') + arcp(C[0], C[1], 30, 0, b1, 'ax') + t(C[0] + 36, C[1] - 6, '60°', 'sm')
b += t(C[0], 222, 'free-body diagram of the knot', 'sm', 'middle')
fig1 = fig(1, svg(700, 236, 'A sign hanging from a knot held by two cords at 30 and 60 degrees to the ceiling, and the free-body diagram of the knot with the two tensions and the weight', b),
           'The sign’s weight reaches the knot through the vertical cord, so the knot is held by three forces: T₁, T₂ and W. All three meet at one point, which is what makes the knot (not the sign) the right body to isolate.')

# ---------- Figure 2: the force triangle ----------
b = t(20, 26, 'Three forces in equilibrium close a triangle', 'ti')
S = 1.2
P0 = (180, 50)
P1 = (P0[0], P0[1] + W1 * S)
P2 = (P1[0] + T1b * S * math.cos(D(b1)), P1[1] - T1b * S * math.sin(D(b1)))
b += carrow(P0[0], P0[1], P1[0], P1[1], '#94a3b8', 2.4) + ct(P0[0] - 8, (P0[1] + P1[1]) / 2, 'W = 98.0 N', '#94a3b8', 'end', 12, True)
b += carrow(P1[0], P1[1], P2[0], P2[1], TEAL, 2.4) + ct((P1[0] + P2[0]) / 2 + 10, (P1[1] + P2[1]) / 2 + 10, 'T₂ = %.1f N' % T1b, TEAL, 'start', 12, True)
b += carrow(P2[0], P2[1], P0[0], P0[1], PINK, 2.4) + ct((P2[0] + P0[0]) / 2 + 6, (P2[1] + P0[1]) / 2 - 8, 'T₁ = %.1f N' % T1a, PINK, 'start', 12, True)
b += t(420, 70, 'Tip to tail, the three forces end', 'sm') + t(420, 86, 'where they started: ΣF = 0.', 'sm')
b += t(420, 118, 'Here the angle between T₁ and T₂ is 90°,', 'sm') + t(420, 134, 'so the triangle is right-angled:', 'sm')
b += t(420, 158, 'T₁ = W sin 30° = 49.0 N', 'ti') + t(420, 180, 'T₂ = W cos 30° = 84.9 N', 'ti')
b += t(420, 210, 'The steeper cord carries more.', 'sm')
fig2 = fig(2, svg(700, 230, 'The weight, T2 and T1 drawn tip to tail to form a closed right triangle', b),
           'Drawn tip to tail, forces in equilibrium form a closed polygon. With three forces it is a triangle, and sometimes (as here) its angles make the answer immediate. In general use components; the triangle is a check and a way to see which force is largest.')

# ---------- Figure 3: same block, rope along the slope or horizontal ----------
b = t(20, 26, 'Same block, same smooth slope, two ways to hold it', 'ti')
for k, (mode, lab) in enumerate((('par', 'rope along the slope'), ('hor', 'rope horizontal'))):
    A = (40 + k * 350, 200); L = 270; th = D(th2)
    B = (A[0] + L * math.cos(th), A[1]); Cc = (B[0], A[1] - L * math.sin(th))
    b += polygon([A, B, Cc], 'fl')
    u = (math.cos(th), -math.sin(th)); n = (-math.sin(th), -math.cos(th))
    Pp = (A[0] + 140 * u[0], A[1] + 140 * u[1]); bw, bh = 44, 30
    corners = [Pp, (Pp[0] + bw * u[0], Pp[1] + bw * u[1]), (Pp[0] + bw * u[0] + bh * n[0], Pp[1] + bw * u[1] + bh * n[1]), (Pp[0] + bh * n[0], Pp[1] + bh * n[1])]
    b += polygon(corners, 'body')
    G = (Pp[0] + bw / 2 * u[0] + bh / 2 * n[0], Pp[1] + bw / 2 * u[1] + bh / 2 * n[1])
    b += carrow(G[0], G[1], G[0], G[1] + 56, '#94a3b8') + ct(G[0] + 4, G[1] + 66, 'mg', '#94a3b8', 'start', 11, True)
    if mode == 'par':
        b += carrow(G[0], G[1], G[0] + 60 * u[0], G[1] + 60 * u[1], PINK) + ct(G[0] + 64 * u[0], G[1] + 64 * u[1] - 4, 'T', PINK, 'start', 13, True)
        b += carrow(G[0], G[1], G[0] + 50 * n[0], G[1] + 50 * n[1], AMB) + ct(G[0] + 54 * n[0] - 4, G[1] + 54 * n[1], 'N', AMB, 'end', 12, True)
        b += t(A[0] + 150, 230, 'T = mg sin θ = %.1f N,  N = mg cos θ = %.1f N' % (T2p, N2p), 'sm', 'middle')
    else:
        b += carrow(G[0], G[1], G[0] + 64, G[1], PINK) + ct(G[0] + 68, G[1] + 4, 'T', PINK, 'start', 13, True)
        b += carrow(G[0], G[1], G[0] + 58 * n[0], G[1] + 58 * n[1], AMB) + ct(G[0] + 62 * n[0] - 4, G[1] + 62 * n[1], 'N', AMB, 'end', 12, True)
        b += t(A[0] + 150, 230, 'T = mg tan θ = %.1f N,  N = mg / cos θ = %.1f N' % (T2h, N2h), 'sm', 'middle')
    b += t(A[0] + 150, 248, lab, 'sm', 'middle')
    b += arcp(A[0], A[1], 34, 0, th2, 'ax') + t(A[0] + 40, A[1] - 4, '25°', 'sm')
fig3 = fig(3, svg(700, 260, 'A 20 kilogram block on a smooth 25 degree slope held first by a rope parallel to the slope and then by a horizontal rope, each with its free-body diagram', b),
           'With the rope along the slope, take axes along and across the slope: one equation gives T, the other N. With a horizontal rope, the rope also presses the block into the slope, so N is larger than mg and T is larger than before. Choose axes that leave one unknown per equation.')

# ---------- Figure 4: a nearly straight cable ----------
b = t(20, 26, 'Why a tight line needs a huge tension', 'ti')
y0 = 70; Lh = 170; xm = 200
for al, colr in ((30, '#64748b'), (10, PINK)):
    sag = Lh * math.tan(D(al))
    b += col(xm - Lh, y0, xm, y0 + sag, colr, 1.8) + col(xm, y0 + sag, xm + Lh, y0, colr, 1.8)
b += circle(xm - Lh, y0, 4, 'dt2') + circle(xm + Lh, y0, 4, 'dt2')
s10 = Lh * math.tan(D(10))
b += block(xm - 14, y0 + s10 + 2, 28, 24, '') + t(xm + 22, y0 + s10 + 20, 'W', 'sm')
b += arcp(xm + Lh, y0, 40, 180, 190, 'ax') + t(xm + Lh - 46, y0 + 18, 'α', 'ti', 'end')
b += t(xm, 210, '2T sin α = W, so T = W / (2 sin α)', 'ti', 'middle')
rows = [(30, 1 / (2 * math.sin(D(30)))), (10, 1 / (2 * math.sin(D(10)))), (5, 1 / (2 * math.sin(D(5)))), (1, 1 / (2 * math.sin(D(1))))]
b += t(470, 70, 'sag angle α', 'sm') + t(600, 70, 'T / W', 'sm')
for i, (a, r) in enumerate(rows):
    b += t(470, 96 + i * 24, '%d°' % a, 'ti') + t(600, 96 + i * 24, '%.2f' % r, 'ti')
b += t(470, 206, 'As α → 0, T → ∞: no cable can', 'sm') + t(470, 222, 'be pulled perfectly straight.', 'sm')
fig4 = fig(4, svg(700, 240, 'A weight hanging at the middle of a cable whose two halves sag at a small angle alpha below the horizontal, and a table of tension over weight for several angles', b),
           'Only the vertical parts of the two tensions hold the weight up. When the cable is nearly horizontal those parts are tiny, so the tensions must be enormous. This is why washing lines sag, why power lines are not strung tight, and why a light push on the middle of a taut rope can move a heavy load at the end.')

html = f'''<h4>What this chapter is for</h4>
<p>Newton’s second law, ΣF = ma, describes how forces change motion. When the acceleration is zero it becomes a statement of balance, ΣF = 0, and that special case runs most of the built world: hanging signs and lamps, cables on a bridge, a climber on a rope, a car parked on a hill. A body with zero acceleration is in <b>equilibrium</b>. It may be at rest (<b>static</b> equilibrium) or moving at constant velocity; the equations are the same. This chapter treats the simplest case, a <b>particle</b>: a body small enough, or with forces arranged so, that all the forces act through one point and rotation is not an issue. It is the same balance as Chapter 3 of a Statics course; rigid bodies, where forces act at different points and moments matter, come later with torque.</p>
<p>By the end you should be able to pick the right point to isolate, draw its free-body diagram, write and solve the two component equations, use the force triangle as a check, and handle ropes, inclines and pulleys.</p>

<h4>1. The condition for equilibrium</h4>
<p>For a particle, equilibrium means the vector sum of all forces on it is zero. In two dimensions that is two scalar equations:</p>
<div class="lb-eq">ΣF_x = 0 &nbsp;&nbsp;&nbsp; ΣF_y = 0</div>
<p>Two equations can be solved for <b>two unknowns</b>. That simple count is the first thing to check on any problem. If the free-body diagram has three unknown forces acting at one point, the problem cannot be solved with these equations alone, and something has been missed (often a known force, or a geometric relation between two of the unknowns).</p>
<p>Newton’s first law says the same thing from the other side: a body with no net force does not change its velocity. "At rest", "constant velocity", "hanging", "held" and "being lowered steadily" all signal equilibrium.</p>

<h4>2. Choose the point where the forces meet</h4>
<p>The particle you isolate should be a point where several forces, including the unknowns, meet. For a load hung from two or more cords this is the <b>knot</b> or ring where the cords join, not the load itself: the load feels only one cord and its weight, which tells you that cord’s tension (it equals the weight) and nothing more (Figure 1). Light cords and ropes pull along themselves, so each cord contributes one force of unknown size but known direction.</p>
''' + fig1 + f'''
<h4>3. Solving: components, then check with the triangle</h4>
<p>Resolve every force into x and y components, write ΣF_x = 0 and ΣF_y = 0, and solve. For the knot in Figure 1, with T₁ at 30° above the horizontal to the left and T₂ at 60° above the horizontal to the right:</p>
<div class="lb-eq">x: &nbsp; T₂ cos 60° − T₁ cos 30° = 0 &nbsp;&nbsp;&nbsp; y: &nbsp; T₁ sin 30° + T₂ sin 60° − W = 0</div>
<p>Solving gives the general result for two cords at angles α and β above the horizontal holding a weight W:</p>
<div class="lb-eq">T₁ = W cos β / sin(α + β) &nbsp;&nbsp;&nbsp; T₂ = W cos α / sin(α + β)</div>
<p>Drawn tip to tail, the forces must make a closed shape (Figure 2). With three forces that is a triangle, and the <b>law of sines</b> applied to it gives <b>Lami’s theorem</b>: each force is proportional to the sine of the angle between the other two. Use whichever method is quicker, and the other as a check.</p>
''' + fig2 + f'''
<h4>4. Choosing axes</h4>
<p>Any pair of perpendicular axes works, but a good choice puts one unknown in each equation. On an incline, axes along and across the slope usually do this, because the normal force has no along-slope component and a rope along the slope has no across-slope component (Figure 3, left). When a force is horizontal, horizontal and vertical axes may be better (Figure 3, right), or keep the slope axes and accept a slightly longer solution. Either gives the same answer.</p>
''' + fig3 + f'''
<p>Notice that N is not always mg cos θ: with a horizontal rope, the rope pushes the block into the slope and N = mg/cos θ. N always comes from the equations.</p>

<h4>5. Pulleys and cables</h4>
<p>An ideal pulley (light and frictionless) changes the direction of a rope without changing its tension: the tension is the same on both sides. A rope that passes over several such pulleys carries one tension throughout, which is how block-and-tackle systems multiply force: if a load hangs from n rope segments, each carries W/n.</p>
<p>A cable carrying a load at its middle shows how geometry controls tension (Figure 4). By symmetry both halves have the same tension, and only their vertical components hold the weight: 2T sin α = W. A cable sagging by 30° carries T = W; at 10° it carries almost three times the weight; at 1° nearly thirty times.</p>
''' + fig4 + f'''

<h4>6. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · A hanging sign</b>A {m1:.0f} kg sign hangs from a knot held by cords at 30° (left) and 60° (right) above the horizontal (Figures 1 and 2). Find the tensions.
<p>W = {W1:.1f} N. With α = 30°, β = 60°: T₁ = {W1:.1f} cos 60°/sin 90° = <b>{T1a:.1f} N</b> and T₂ = {W1:.1f} cos 30°/sin 90° = <b>{T1b:.1f} N</b>. Check x: {T1b:.1f} cos 60° = {T1b * math.cos(D(60)):.1f} and {T1a:.1f} cos 30° = {T1a * math.cos(D(30)):.1f} ✓. Neither cord carries "half the weight", and the steeper cord carries more.</p></div>
<div class="lb-ex"><b>Example 2 · Holding a block on a smooth slope</b>A {m2:.0f} kg block rests on a smooth 25° slope. Find the rope tension and the normal force when the rope is (a) along the slope, (b) horizontal (Figure 3).
<p>(a) Along the slope: T − mg sin 25° = 0 gives T = <b>{T2p:.1f} N</b>; across: N = mg cos 25° = <b>{N2p:.1f} N</b>. (b) Horizontal rope, using horizontal and vertical axes: N sin 25° = T and N cos 25° = mg, so N = mg/cos 25° = <b>{N2h:.1f} N</b> and T = mg tan 25° = <b>{T2h:.1f} N</b>. The horizontal rope needs more tension because only part of it acts along the slope.</p></div>
<div class="lb-ex"><b>Example 3 · A load on a cable</b>A {m3:.0f} kg load hangs at the middle of a cable; each half dips 10° below the horizontal (Figure 4).
<p>2T sin 10° = {m3 * g:.0f} N, so T = {m3 * g:.0f}/(2 × {math.sin(D(10)):.4f}) = <b>{T3:.0f} N</b>, almost three times the load’s weight.</p></div>
<div class="lb-ex"><b>Example 4 · One horizontal cord and one inclined cord</b>A {m4:.0f} kg mass hangs from a knot held by a horizontal cord A and a cord B at 45° above the horizontal.
<p>y: T_B sin 45° = {W4:.0f} N, so T_B = <b>{TB4:.1f} N</b>. x: T_A = T_B cos 45° = <b>{TA4:.0f} N</b>. With one horizontal cord, the vertical equation involves only the other cord: start there.</p></div>
<div class="lb-ex"><b>Example 5 · Lami’s theorem as a check</b>Check Example 1 with Lami’s theorem.
<p>The angle between T₂ and W is 150°, between T₁ and W is 120°, and between T₁ and T₂ is 90°. Then T₁/sin 150° = T₂/sin 120° = W/sin 90°, so T₁ = {W1:.1f}(0.5) = {T1a:.1f} N and T₂ = {W1:.1f}(0.866) = {T1b:.1f} N ✓.</p></div>
<div class="lb-ex"><b>Example 6 · Finding an angle</b>A {m6:.0f} kg ball hangs on a cord. A steady horizontal force of {F6:.0f} N pushes it sideways until it is again at rest. Find the cord angle and tension.
<p>x: T sin θ = {F6:.0f}; y: T cos θ = {m6 * g:.0f}. Dividing, tan θ = {F6:.0f}/{m6 * g:.0f} and θ = <b>{th6:.1f}°</b> from the vertical. Squaring and adding, T = √({F6:.0f}² + {m6 * g:.0f}²) = <b>{T6:.1f} N</b>.</p></div>

<h4>7. Common mistakes</h4>
<ul>
<li>Assuming each cord carries half the weight. That is true only for two symmetric vertical cords.</li>
<li>Mixing up sine and cosine when an angle is measured from the vertical instead of the horizontal. Sketch the angle and use "adjacent side gets cosine".</li>
<li>Isolating the hanging load instead of the knot where the cords meet.</li>
<li>Assuming N = mg cos θ on a slope when another force also pushes the block into or away from the surface.</li>
<li>Counting unknowns after writing equations. Count first: two equations, two unknowns.</li>
</ul>

<h4>Summary</h4>
<p>A particle is in equilibrium when ΣF = 0: ΣF_x = 0 and ΣF_y = 0, two equations for two unknowns. Isolate the point where the forces meet (a knot or ring), draw every force on it, choose axes that separate the unknowns, and solve. Three forces in equilibrium form a closed triangle, which gives Lami’s theorem as a check. Two cords at α and β holding W: T₁ = W cos β/sin(α + β), T₂ = W cos α/sin(α + β). An ideal pulley keeps the tension the same on both sides. A load at the middle of a cable sagging by α needs T = W/(2 sin α), which grows without bound as the cable straightens.</p>
'''

finish('equil', html)
