# builds dynsl.html: full chapter notes for Varignon Dynamics, Arts. 3/2 to 3/4 (Newton's second law, rectilinear motion). Run from this folder.
import math
from figs import *

g = 9.81
# ---------- Figure 1: FBD = kinetic diagram ----------
b = t(20, 26, 'Free-body diagram  =  kinetic diagram', 'ti')
cx, cy = 170, 150
b += block(cx - 45, cy - 35, 90, 70, '40 kg')
b += carrow(cx, cy + 35, cx, cy + 105, SKY) + ct(cx + 8, cy + 100, 'W = mg = 392 N', SKY, 'start', 11)
b += carrow(cx - 28, cy + 100, cx - 28, cy + 37, TEAL) + ct(cx - 34, cy + 80, 'N', TEAL, 'end', 12, True)
b += carrow(cx - 45, cy + 30, cx - 120, cy + 30, PINK) + ct(cx - 122, cy + 22, 'F = μₖN', PINK, 'start', 11)
ang = math.radians(30)
b += carrow(cx + 45, cy - 10, cx + 45 + 90 * math.cos(ang), cy - 10 - 90 * math.sin(ang), AMB) + ct(cx + 140, cy - 62, 'P = 200 N', AMB, 'start', 11)
b += arcp(cx + 45, cy - 10, 30, 0, 30) + line(cx + 45, cy - 10, cx + 85, cy - 10, 'ax', '3 3') + t(cx + 80, cy - 16, '30°', 'sm')
b += t(cx - 45, cy - 50, 'FBD: every external force', 'sm')
b += t(340, cy + 6, '=', 'ti')
kx, ky = 470, 150
b += block(kx - 45, ky - 35, 90, 70, '40 kg')
b += carrow(kx + 45, ky, kx + 125, ky, VIO) + ct(kx + 92, ky - 8, 'ma', VIO, 'start', 13, True)
b += t(kx - 45, ky - 50, 'kinetic diagram: the result, ma', 'sm')
b += carrow(560, 250, 620, 250, '#94a3b8', 1.4) + t(624, 254, 'x', 'sm') + carrow(560, 250, 560, 210, '#94a3b8', 1.4) + t(556, 206, 'y', 'sm', 'end')
fig1 = fig(1, svg(680, 280, 'Free-body diagram of a crate with weight, normal force, friction and a pulling force at 30 degrees, set equal to a kinetic diagram showing m a to the right', b),
           'Draw the forces on the left and the result on the right. The free-body diagram (FBD) holds only real forces from contact and gravity; the kinetic diagram holds the vector ma. Matching components gives the equations: ΣF<sub>x</sub> = ma<sub>x</sub> and ΣF<sub>y</sub> = ma<sub>y</sub> = 0.')

# ---------- Figure 2: incline ----------
b = t(20, 26, 'A block sliding down an incline: tilt the axes', 'ti')
th = math.radians(30)
A0 = (60, 250); L = 420
A1 = (A0[0] + L * math.cos(th), A0[1] - L * math.sin(th))
b += polygon([A0, (A1[0], A0[1]), A1], 'fl') + line(A0[0], A0[1], A1[0], A1[1], 'ax') + line(A0[0], A0[1], A1[0], A0[1], 'ax')
b += arcp(A0[0], A0[1], 46, 0, 30) + t(A0[0] + 52, A0[1] - 8, '30°', 'sm')
s0 = 250; ux, uy = math.cos(th), -math.sin(th); nx, ny = -math.sin(th) * -1 * -1, -math.cos(th)
# block centre
bx, by = A0[0] + s0 * ux, A0[1] + s0 * uy
hw, hh = 34, 22
corners = [(-hw, 0), (hw, 0), (hw, 2 * hh), (-hw, 2 * hh)]
def Q(u, v):
    # screen coords: along incline direction (ux,uy), normal direction (-sin, -cos) in screen = (sin th * -1?) compute properly
    n = (-math.sin(th), -math.cos(th))  # outward normal on screen (up-left)
    return (bx + u * ux + v * n[0], by + u * uy + v * n[1])
b += polygon([Q(-hw, 0), Q(hw, 0), Q(hw, 2 * hh), Q(-hw, 2 * hh)], 'body')
c = Q(0, hh)
b += carrow(c[0], c[1], c[0], c[1] + 80, SKY) + ct(c[0] + 6, c[1] + 92, 'mg', SKY, 'start', 12, True)
p1 = Q(6, 2 * hh); p2 = Q(6, 2 * hh + 60)
b += carrow(Q(6, 0)[0], Q(6, 0)[1], Q(6, 70)[0], Q(6, 70)[1], TEAL) + ct(Q(6, 76)[0] - 4, Q(6, 76)[1], 'N', TEAL, 'end', 12, True)
f1, f2 = Q(hw, 4), Q(hw + 70, 4)
b += carrow(f1[0], f1[1], f2[0], f2[1], PINK) + ct(Q(hw + 44, 24)[0], Q(hw + 44, 24)[1], 'F = μₖN', PINK, 'middle', 11)
a1, a2 = Q(-hw - 10, hh), Q(-hw - 80, hh)
b += carrow(a1[0], a1[1], a2[0], a2[1], VIO) + ct(a1[0] - 32, a1[1] - 6, 'a (down the slope)', VIO, 'end', 11)
o = (520, 90)
b += carrow(o[0], o[1], o[0] - 60 * ux, o[1] - 60 * uy, '#94a3b8', 1.4) + t(o[0] - 64 * ux - 10, o[1] - 64 * uy + 14, 'x (down the slope)', 'sm', 'start')
b += carrow(o[0], o[1], o[0] - 50 * math.sin(th), o[1] - 50 * math.cos(th), '#94a3b8', 1.4) + t(o[0] - 54 * math.sin(th) - 4, o[1] - 54 * math.cos(th), 'y', 'sm', 'end')
b += t(470, 170, 'ΣF_y = 0:  N = mg cos θ', 'ti') + t(470, 192, 'ΣF_x = ma_x:', 'ti') + t(470, 212, 'a = g(sin θ − μₖ cos θ)', 'ti') + t(470, 232, 'down the slope', 'sm')
fig2 = fig(2, svg(700, 272, 'A block on a 30 degree incline with weight, normal force and friction drawn, and axes tilted along and perpendicular to the slope', b),
           'With x along the slope and y perpendicular to it, the acceleration has only one component, and only the weight needs to be split. The normal force balances the perpendicular part of the weight, mg cos θ, not mg.')

# ---------- Figure 3: connected blocks ----------
b = t(20, 26, 'Connected bodies: one FBD each, then the constraint', 'ti')
b += ground(40, 250, 140)
b += block(110, 100, 60, 40, 'A') + rope((170, 112), (250, 112)) + pulley(260, 128, 16) + line(250, 140, 260, 128, 'ax')
b += rope((276, 128), (276, 190)) + block(258, 190, 36, 36, 'B')
b += t(60, 180, 'm_A = 10 kg, μₖ = 0.20', 'sm') + t(60, 196, 'm_B = 5 kg', 'sm')
# FBD A
ax0, ay0 = 410, 110
b += block(ax0 - 30, ay0 - 20, 60, 40, 'A')
b += carrow(ax0 + 30, ay0, ax0 + 90, ay0, AMB) + ct(ax0 + 92, ay0 + 4, 'T', AMB, 'start', 12, True)
b += carrow(ax0 - 30, ay0 + 14, ax0 - 90, ay0 + 14, PINK) + ct(ax0 - 92, ay0 + 10, '0.20N', PINK, 'end', 11)
b += carrow(ax0, ay0 + 20, ax0, ay0 + 70, SKY) + ct(ax0 + 6, ay0 + 66, '98.1 N', SKY, 'start', 11)
b += carrow(ax0 - 12, ay0 + 70, ax0 - 12, ay0 + 22, TEAL) + ct(ax0 - 18, ay0 + 60, 'N', TEAL, 'end', 12, True)
# FBD B
bx0, by0 = 600, 120
b += block(bx0 - 18, by0 - 18, 36, 36, 'B')
b += carrow(bx0, by0 - 18, bx0, by0 - 72, AMB) + ct(bx0 + 6, by0 - 60, 'T', AMB, 'start', 12, True)
b += carrow(bx0, by0 + 18, bx0, by0 + 72, SKY) + ct(bx0 + 6, by0 + 66, '49.05 N', SKY, 'start', 11)
b += t(350, 220, 'A: T − 0.20(98.1) = 10a', 'ti') + t(350, 242, 'B: 49.05 − T = 5a', 'ti') + t(350, 264, 'add: a = 1.96 m/s², T = 39.2 N', 'ti')
fig3 = fig(3, svg(700, 280, 'Block A on a rough table is tied over a pulley to hanging block B; separate free-body diagrams of A and of B are drawn', b),
           'Draw a separate FBD for each body. The same tension T acts on both (light cable, frictionless pulley), and the constraint from Art. 2/9 says both move with the same size of acceleration. Two equations, two unknowns (a and T).')

# ---------- Figure 4: drag and terminal speed ----------
m, cd = 80.0, 0.25
vt = math.sqrt(m * g / cd)
b = t(20, 26, 'A force that depends on speed: falling with air drag', 'ti')
ox, oy, w, hh = 70, 50, 560, 190
b += axes(ox, oy, w, hh, 'time (s)', 'v (m/s)')
X = lambda tt: ox + tt / 30 * w
Y = lambda v: oy + hh - v / 70 * hh
for v in (20, 40, 60):
    b += line(ox, Y(v), ox + w, Y(v), 'gr') + t(ox - 8, Y(v) + 4, str(v), 'sm', 'end')
for tt in (5, 10, 15, 20, 25):
    b += t(X(tt), oy + hh + 16, str(tt), 'sm', 'middle')
b += curve(lambda tt: vt * math.tanh(g * tt / vt), 0, 30, X, Y, 150, 'c1')
b += curve(lambda tt: g * tt, 0, 7, X, Y, 20, 'c2')
b += line(ox, Y(vt), ox + w, Y(vt), 'c3', '6 4') + t(X(17), Y(vt) - 8, 'terminal speed v_t = √(mg/c) = %.1f m/s' % vt, 'sm')
b += t(X(6.4), Y(66), 'no drag: v = gt', 'sm', 'end')
t90 = math.atanh(0.9) * vt / g
b += circle(X(t90), Y(0.9 * vt), 4, 'dt2') + t(X(t90) + 8, Y(0.9 * vt) + 16, '90%% of v_t at %.1f s' % t90, 'sm')
fig4 = fig(4, svg(700, 270, 'Graph of speed against time for a falling body with drag proportional to speed squared, rising toward a terminal speed, compared with free fall', b),
           'With drag D = cv², the equation of motion is m dv/dt = mg − cv². The acceleration falls as the speed grows, and the speed approaches the terminal value where drag balances weight. The curve comes from separating variables and integrating, not from constant-acceleration formulas.')

# ---------- numbers ----------
N1 = 40 * g - 200 * math.sin(math.radians(30)); a1 = (200 * math.cos(math.radians(30)) - 0.30 * N1) / 40
a2 = g * (math.sin(th) - 0.25 * math.cos(th)); v2 = math.sqrt(2 * a2 * 3); mus = math.tan(th)
a3 = (5 * g - 0.2 * 10 * g) / 15; T3 = 5 * (g - a3)
N4 = 70 * (g + 1.5); T4 = 970 * (g + 1.5); N4d = 70 * (g - 2.0)
x5 = vt ** 2 / g * math.log(math.cosh(g * t90 / vt))

html = f'''<h4>What this module is for</h4>
<p>Chapter 2 described motion without asking what causes it. Kinetics adds the cause. Newton’s second law links the forces on a body to the acceleration they produce, and with it you can predict how a crate slides, how hard a cable must pull, how fast a skydiver falls, or how much a floor must push on a person in an accelerating elevator. This module covers the law itself, the free-body diagram that every kinetics problem starts from, and its use for motion along a straight line. Curved paths come next (Art. 3/5); energy and momentum methods follow.</p>
<p>By the end you should be able to draw a correct free-body diagram and kinetic diagram, choose axes that make the equations simple, apply ΣF = ma to single and connected bodies with friction, decide whether a body slides at all, and integrate the equation of motion when the force depends on speed or position.</p>

<h4>1. Newton’s second law</h4>
<p>For a particle of mass m acted on by forces whose vector sum is ΣF,</p>
<div class="lb-eq">ΣF = ma</div>
<p>The acceleration has the direction of the resultant force, and its size is proportional to the force and inversely proportional to the mass. The law holds in an <b>inertial</b> (Newtonian) frame: one that does not accelerate or rotate. For engineering problems on Earth the ground is inertial to excellent accuracy; the corrections for Earth’s rotation matter for long-range ballistics and weather, not for machines.</p>
<p>In SI units the law defines the newton: 1 N is the force that gives 1 kg an acceleration of 1 m/s², so 1 N = 1 kg·m/s². <b>Mass</b> is the amount of matter and does not change; <b>weight</b> is the gravitational force W = mg, with g = 9.81 m/s² near the surface. In U.S. customary units force (lb) is the base quantity and mass is derived: m = W/g in slugs, with g = 32.2 ft/sec².</p>

<h4>2. Free-body and kinetic diagrams</h4>
<p>Every kinetics solution starts by <b>isolating</b> the body: draw it alone and show every force that the surroundings exert on it. Go round the boundary and ask what touches it. Typical forces are the weight (at the mass center, downward), normal forces at contacts (perpendicular to the surface, pushing), friction (along the surface, opposing sliding), cable tensions (pulling along the cable), spring forces (kx, with x the stretch from the unstretched length) and applied loads.</p>
<p>Next to it draw the <b>kinetic diagram</b>: the same body with the vector ma. The two are equivalent, which is just ΣF = ma in picture form (Figure 1). ma is not a force and never goes on the FBD; putting it there double-counts it.</p>
''' + fig1 + f'''
<p>Choose axes before writing equations. For straight-line motion, put one axis along the motion; then the acceleration has one component, a<sub>x</sub> = a, and the other equation is an equilibrium equation, ΣF<sub>y</sub> = 0. On an incline, tilt the axes to the slope (Figure 2): only the weight then needs resolving.</p>
<div class="lb-eq">ΣF<sub>x</sub> = ma<sub>x</sub> &nbsp;&nbsp;&nbsp;&nbsp; ΣF<sub>y</sub> = ma<sub>y</sub> &nbsp;&nbsp;&nbsp;&nbsp; ΣF<sub>z</sub> = ma<sub>z</sub></div>
''' + fig2 + f'''

<h4>3. Two kinds of problems</h4>
<p>In the first kind, the motion is known and the forces are wanted: what cable tension gives an elevator a known acceleration, what floor force acts on a passenger. Kinematics gives a, and ΣF = ma gives the force directly. In the second kind, the forces are known and the motion is wanted: then ΣF = ma gives a, and kinematics (Chapter 2) turns a into velocity and position. If the force is constant, a is constant and the constant-acceleration formulas apply. If the force depends on time, velocity or position, integrate (section 6).</p>
<p>It also helps to know whether the motion is <b>constrained</b>. A block on a surface or a bead on a wire can only move along a known path, so the acceleration in some directions is known (often zero) and the corresponding equations give contact forces. A particle in free flight is <b>unconstrained</b>: all components of a are unknown and all come from the forces.</p>

<h4>4. Friction: check before you assume</h4>
<p>Dry friction acts along the contact surface and opposes relative sliding. While the body <b>slides</b>, its size is the kinetic value F = μ<sub>k</sub>N. While it does <b>not</b> slide, friction takes whatever value (up to μ<sub>s</sub>N) is needed to prevent motion; you find it from the equations, not from μ. So in a problem where you do not know whether a body moves:</p>
<ol>
<li>Assume it does not slide (a = 0), and find the friction force F needed.</li>
<li>If F ≤ μ<sub>s</sub>N, the assumption holds and a = 0.</li>
<li>If F &gt; μ<sub>s</sub>N, the body slides: set F = μ<sub>k</sub>N, directed against the sliding, and find a.</li>
</ol>
<p>For a block on an incline with nothing else acting, it slides if tan θ &gt; μ<sub>s</sub>; once moving, it accelerates down the slope at a = g(sin θ − μ<sub>k</sub> cos θ).</p>

<h4>5. Connected bodies</h4>
<p>For bodies joined by cables or links, draw a separate FBD for each one and write its equations. The internal forces (cable tension, contact force between blocks) appear on both diagrams in equal and opposite pairs. The equations alone usually leave one unknown too many; the missing relation is the <b>kinematic constraint</b> of Art. 2/9. For a single cable over a fixed pulley both bodies have the same size of acceleration; with a movable pulley one acceleration is a multiple of the other, and the tensions on the two strands of a light pulley add up to the force on its axle.</p>
''' + fig3 + f'''
<p>A useful check: you may also treat connected bodies as one system, in which case internal forces cancel. That gives a quick value for the acceleration when all bodies move the same way at the same rate, but it cannot give the internal forces.</p>

<h4>6. Forces that vary: integrating the equation of motion</h4>
<p>When the force depends on something other than a constant, the acceleration does too, and you integrate using the same tools as in rectilinear kinematics:</p>
<ul>
<li><b>Force depends on time</b>, F(t): a = F(t)/m; integrate a dt for v and again for x.</li>
<li><b>Force depends on speed</b>, F(v), as with drag: write m dv/dt = F(v) and separate variables, ∫ m dv/F(v) = ∫ dt. For distance use m v dv/dx = F(v).</li>
<li><b>Force depends on position</b>, F(x), as with a spring or gravity far from Earth: write m v dv/dx = F(x), so ½m(v<sub>2</sub>² − v<sub>1</sub>²) = ∫F dx. That integral is the work done, which is where the work-energy principle (Art. 3/6) comes from.</li>
</ul>
''' + fig4 + f'''

<h4>7. A method for kinetics problems</h4>
<ol>
<li>Sketch the system. Decide which body (or bodies) to isolate.</li>
<li>Draw a complete FBD for each, and a kinetic diagram with ma in an assumed direction.</li>
<li>Choose axes along and across the motion. Write ΣF = ma in each direction.</li>
<li>Add kinematic relations: constraints between bodies, and constant-a formulas or integrals for v, x and t.</li>
<li>Count unknowns and equations, solve, and check signs and assumptions (did the block really slide? is every cable still in tension?).</li>
</ol>

<h4>8. Common mistakes</h4>
<ul>
<li>Writing N = mg when another force has a vertical component or the surface is inclined.</li>
<li>Putting ma on the FBD as if it were a force, or adding an “inertia force” and then also writing ΣF = ma.</li>
<li>Using μ<sub>s</sub>N as the friction force when the body is not sliding. Static friction is only as large as it needs to be.</li>
<li>Using μ<sub>s</sub> once the body is already sliding.</li>
<li>Giving two connected bodies the same acceleration when a pulley makes them different.</li>
<li>Applying constant-acceleration formulas to a body acted on by drag or a spring.</li>
<li>Mixing mass and weight: in U.S. units, m = W/g.</li>
</ul>

<h4>9. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · Pulling a crate</b>A 40 kg crate is pulled along a level floor by a 200 N force at 30° above the horizontal (Figure 1). μ<sub>k</sub> = 0.30. Find the acceleration.
<p>ΣF<sub>y</sub> = 0: N + 200 sin 30° − 40(9.81) = 0, so N = <b>{N1:.1f} N</b>, less than the weight because the pull lifts a little. ΣF<sub>x</sub> = ma: 200 cos 30° − 0.30({N1:.1f}) = 40a, so a = <b>{a1:.2f} m/s²</b>.</p></div>
<div class="lb-ex"><b>Example 2 · Sliding down an incline</b>A block is released from rest on a 30° incline with μ<sub>s</sub> = 0.40 and μ<sub>k</sub> = 0.25. Does it slide? If so, find its acceleration and its speed after 3.0 m.
<p>Assume no sliding: ΣF<sub>x</sub> = 0 needs friction F = mg sin 30° = 0.500mg, while N = mg cos 30° = 0.866mg. The most static friction can supply is 0.40(0.866mg) = 0.346mg &lt; 0.500mg, so the block <b>slides</b>. (Equivalently tan 30° = {mus:.3f} &gt; 0.40.) Then a = 9.81(sin 30° − 0.25 cos 30°) = <b>{a2:.2f} m/s²</b> down the slope, and v = √(2as) = √(2 × {a2:.2f} × 3.0) = <b>{v2:.2f} m/s</b>. The mass cancels.</p></div>
<div class="lb-ex"><b>Example 3 · Block on a table and a hanging weight</b>In Figure 3, block A (10 kg) sits on a table with μ<sub>k</sub> = 0.20 and is tied over a light pulley to hanging block B (5 kg). Find the acceleration and the cable tension.
<p>A (x toward the pulley): T − 0.20(10)(9.81) = 10a. B (down positive): 5(9.81) − T = 5a. The cable makes both accelerations equal in size. Adding: 49.05 − 19.62 = 15a, so a = <b>{a3:.3f} m/s²</b>, and T = 5(9.81 − {a3:.3f}) = <b>{T3:.1f} N</b>. T is less than B’s weight, as it must be for B to accelerate downward.</p></div>
<div class="lb-ex"><b>Example 4 · Elevator</b>A 70 kg person stands on a scale in a 900 kg elevator that accelerates upward at 1.5 m/s². Find the scale reading and the cable tension. What does the scale read when the elevator slows at 2.0 m/s² on the way up?
<p>Person (up positive): N − 70(9.81) = 70(1.5), so N = <b>{N4:.0f} N</b>, about {N4 / 9.81:.0f} kg “apparent mass”. Whole elevator plus person (970 kg): T − 970(9.81) = 970(1.5), so T = <b>{T4 / 1000:.2f} kN</b>. Slowing on the way up means a = −2.0 m/s²: N = 70(9.81 − 2.0) = <b>{N4d:.0f} N</b>, so the person feels lighter.</p></div>
<div class="lb-ex"><b>Example 5 · Skydiver and drag</b>An 80 kg skydiver falls with drag D = cv², c = 0.25 kg/m. Find the terminal speed, the time to reach 90% of it from rest, and the distance fallen in that time.
<p>m dv/dt = mg − cv². Terminal speed when dv/dt = 0: v<sub>t</sub> = √(mg/c) = √(80 × 9.81/0.25) = <b>{vt:.1f} m/s</b>. Separating variables and integrating gives v = v<sub>t</sub> tanh(gt/v<sub>t</sub>). Setting v = 0.9v<sub>t</sub>: t = (v<sub>t</sub>/g) tanh<sup>−1</sup>(0.9) = <b>{t90:.1f} s</b>. Integrating v once more, x = (v<sub>t</sub>²/g) ln cosh(gt/v<sub>t</sub>) = <b>{x5:.0f} m</b>. Without drag the skydiver would pass {0.9 * vt:.0f} m/s after only {0.9 * vt / g:.1f} s.</p></div>

<h4>10. Check yourself</h4>
<ul>
<li>A box sits on the floor of a truck that accelerates at 3 m/s². What minimum μ<sub>s</sub> keeps it from sliding?</li>
<li>In Example 3, how large must μ<sub>k</sub> be for the blocks to move at constant speed once started?</li>
<li>Why does the mass cancel for a block sliding on an incline but not for the connected blocks?</li>
<li>A 2 kg block on a frictionless floor is pushed by F = 6t N. Find its speed after 2 s from rest.</li>
<li>Why is the scale reading in an elevator the same moving up at constant speed as standing still?</li>
</ul>

<h4>Summary</h4>
<p>ΣF = ma in an inertial frame, with W = mg and 1 N = 1 kg·m/s². Isolate the body, draw a complete free-body diagram and a kinetic diagram with ma, choose axes along and across the motion, and write one equation per direction. Friction is μ<sub>k</sub>N only while sliding; otherwise solve for it and check against μ<sub>s</sub>N. Connected bodies need one FBD each plus the cable constraint. Constant forces give constant acceleration; forces that depend on t, v or x need integration, using a = dv/dt or a = v dv/dx. The last case leads straight to work and energy.</p>
'''
finish('dynsl', html)
