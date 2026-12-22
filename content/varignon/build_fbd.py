# builds fbd.html: long chapter notes for Varignon, Ch 3A (Art. 3/2: system isolation and the free-body diagram). Run from this folder.
import math
from figsx import *

D = math.radians
GREY = '#94a3b8'


def pin(x, y):
    # pin support: triangle with ground hatch
    s = polygon([(x, y), (x - 14, y + 22), (x + 14, y + 22)], 'body') + circle(x, y, 4, 'dt2')
    return s + ground(x - 22, x + 22, y + 22, 8)


def roller(x, y):
    s = polygon([(x, y), (x - 13, y + 16), (x + 13, y + 16)], 'body') + circle(x - 7, y + 21, 4.5, 'body') + circle(x + 7, y + 21, 4.5, 'body')
    return s + ground(x - 22, x + 22, y + 26, 8)


def wall(x, y1, y2, side=-1):
    s = line(x, y1, x, y2, 'ax')
    y = y1
    while y < y2:
        s += line(x, y, x + side * 8, y + 7, 'gr')
        y += 9
    return s


def beam(x1, x2, y, hgt=12):
    return rect(x1, y - hgt / 2, x2 - x1, hgt, 'body', 2)


# ---------- Figure 1: supports and the reactions they supply ----------
b = t(20, 26, 'What each support can push or pull with', 'ti')
cols = [70, 200, 330, 460, 590]
ys, yf = 80, 200
names = [('cable', 'T along the cable'), ('smooth surface', 'N normal to it'), ('roller', 'N normal to surface'), ('pin', 'Rₓ and R_y'), ('fixed support', 'Rₓ, R_y and M')]
for cx, (nm, lab) in zip(cols, names):
    b += t(cx, 52, nm, 'sm', 'middle') + t(cx, 238, lab, 'sm', 'middle')
# cable
cx = cols[0]
b += line(cx, 62, cx, 104, 'ax') + rect(cx - 18, 104, 36, 22, 'body', 3)
b += rect(cx - 18, 160, 36, 22, 'body', 3) + carrow(cx, 160, cx, 128, PINK, 2.2) + ct(cx + 6, 140, 'T', PINK, 'start', 12, True)
# smooth surface
cx = cols[1]
b += ground(cx - 40, cx + 40, 126, 8) + circle(cx, 112, 14, 'body')
b += line(cx - 40, 210, cx + 40, 210, 'gr') + circle(cx, 182, 14, 'body') + carrow(cx, 210, cx, 198, PINK, 2.2) + carrow(cx, 222, cx, 198, PINK, 2.2) + ct(cx + 8, 220, 'N', PINK, 'start', 12, True)
# roller
cx = cols[2]
b += beam(cx - 36, cx + 36, 92) + roller(cx, 98)
b += beam(cx - 36, cx + 36, 176) + carrow(cx, 214, cx, 184, PINK, 2.2) + ct(cx + 6, 206, 'N', PINK, 'start', 12, True)
# pin
cx = cols[3]
b += beam(cx - 36, cx + 36, 92) + pin(cx, 98)
b += beam(cx - 36, cx + 36, 176) + circle(cx, 176, 3, 'dt2') + carrow(cx - 34, 176, cx - 4, 176, PINK, 2.2) + carrow(cx, 214, cx, 180, PINK, 2.2) + ct(cx - 30, 165, 'Rₓ', PINK, 'start', 12, True) + ct(cx + 6, 210, 'R_y', PINK, 'start', 12, True)
# fixed
cx = cols[4]
b += wall(cx - 36, 74, 112, -1) + beam(cx - 36, cx + 30, 92)
b += beam(cx - 30, cx + 30, 176) + carrow(cx - 60, 176, cx - 32, 176, PINK, 2.2) + carrow(cx - 30, 212, cx - 30, 184, PINK, 2.2) + ct(cx - 58, 165, 'Rₓ', PINK, 'start', 12, True) + ct(cx - 24, 214, 'R_y', PINK, 'start', 12, True)
b += path('M %d %d A 14 14 0 1 1 %d %d' % (cx - 24, 162, cx - 36, 190), 'ax') + ct(cx - 6, 160, 'M', VIO, 'start', 12, True)
b += t(14, 108, 'support', 'sm', 'start') + t(14, 182, 'on FBD', 'sm', 'start')
fig1 = fig(1, svg(680, 250, 'Five supports, cable, smooth surface, roller, pin and fixed support, each drawn above the reaction forces it applies to the isolated body', b),
           'Top row: the support. Bottom row: what replaces it on the free-body diagram. A support supplies a force in every direction in which it stops the body from moving, and a couple if it stops the body from turning. A cable only pulls; a smooth surface or roller only pushes, normal to the surface.')

# ---------- Figure 2: beam and its FBD ----------
b = t(20, 26, 'From the real beam to its free-body diagram', 'ti')
y = 100
b += beam(40, 300, y) + pin(60, y + 6) + roller(270, y + 6)
b += carrow(150, y - 56, 150, y - 8, AMB, 2.4) + ct(156, y - 46, 'P = 6 kN', AMB, 'start', 12, True)
b += t(60, y + 52, 'A', 'ti', 'middle') + t(270, y + 52, 'B', 'ti', 'middle')
b += dim(60, y + 66, 150, y + 66, '2 m', lx=0, ly=-4, anchor='middle') + dim(150, y + 66, 270, y + 66, '3 m', lx=0, ly=-4, anchor='middle')
b += carrow(318, 150, 364, 150, GREY, 2) + t(341, 140, 'isolate', 'sm', 'middle')
xo = 390
b += beam(xo, xo + 260, y)
b += carrow(xo + 110, y - 56, xo + 110, y - 8, AMB, 2.4) + ct(xo + 116, y - 46, 'P = 6 kN', AMB, 'start', 12, True)
b += carrow(xo - 34, y, xo + 18, y, PINK, 2.2) + ct(xo - 32, y - 8, 'Aₓ', PINK, 'start', 12, True)
b += carrow(xo + 20, y + 44, xo + 20, y + 8, PINK, 2.2) + ct(xo + 26, y + 40, 'A_y', PINK, 'start', 12, True)
b += carrow(xo + 230, y + 44, xo + 230, y + 8, PINK, 2.2) + ct(xo + 236, y + 40, 'B_y', PINK, 'start', 12, True)
b += carrow(xo + 200, y - 50, xo + 236, y - 50, GREY, 1.4, 6) + t(xo + 240, y - 46, 'x', 'sm') + carrow(xo + 200, y - 50, xo + 200, y - 84, GREY, 1.4, 6) + t(xo + 204, y - 84, 'y', 'sm')
b += t(xo + 130, y + 70, '3 unknowns (Aₓ, A_y, B_y), 3 equations', 'sm', 'middle')
fig2 = fig(2, svg(680, 200, 'A simply supported beam with a pin at A, a roller at B and a 6 kilonewton load, and next to it the free-body diagram with reactions Ax, Ay and By', b),
           'Remove the supports and replace each with the forces it can apply. The pin gives two unknown components, the roller one, and the load stays as given. Axes and dimensions go on the diagram; the supports themselves do not.')

# ---------- Figure 3: ladder ----------
b = t(20, 26, 'A ladder: smooth wall, rough floor', 'ti')
X0, Y0 = 220, 236
Lp = 200; ang = 60
top = (X0 - Lp * math.cos(D(ang)), Y0 - Lp * math.sin(D(ang)))
bot = (X0 + 0, Y0)
topx = 80
b += wall(topx, 30, Y0, -1) + ground(topx - 10, 300, Y0, 10)
B = (topx, Y0 - Lp * math.sin(D(ang))); A = (topx + Lp * math.cos(D(ang)), Y0)
b += col(B[0], B[1], A[0], A[1], '#cbd5e1', 6)
b += t(B[0] + 10, B[1] - 4, 'B', 'ti') + t(A[0] + 8, A[1] - 8, 'A', 'ti') + path('M %.1f %.1f A 28 28 0 0 1 %.1f %.1f' % (A[0] - 28, A[1], A[0] - 14, A[1] - 24.25), 'ax') + t(A[0] - 44, A[1] - 8, '60°', 'sm', 'middle')
b += carrow(310, 140, 360, 140, GREY, 2) + t(335, 128, 'isolate', 'sm', 'middle')
ox = 400
B2 = (ox, B[1]); A2 = (ox + Lp * math.cos(D(ang)), Y0)
b += col(B2[0], B2[1], A2[0], A2[1], '#cbd5e1', 6)
G = ((A2[0] + B2[0]) / 2, (A2[1] + B2[1]) / 2)
b += carrow(G[0], G[1], G[0], G[1] + 50, GREY, 2.2) + ct(G[0] + 6, G[1] + 46, 'W', GREY, 'start', 12, True)
b += carrow(B2[0] - 40, B2[1], B2[0] - 2, B2[1], PINK, 2.2) + ct(B2[0] - 40, B2[1] - 8, 'N_B', PINK, 'start', 12, True)
b += carrow(A2[0], A2[1] + 40, A2[0], A2[1] + 4, PINK, 2.2) + ct(A2[0] + 6, A2[1] + 32, 'N_A', PINK, 'start', 12, True)
b += carrow(A2[0] + 44, A2[1], A2[0] + 4, A2[1], AMB, 2.2) + ct(A2[0] + 30, A2[1] - 8, 'F_A', AMB, 'start', 12, True)
b += ''.join(t(ox + 156, 70 + 16 * i, s_, 'sm') for i, s_ in enumerate(['Wall smooth:', 'N only.', 'Floor rough:', 'N and friction F.', 'F opposes the slip', '(the foot would', 'slide outward).']))
fig3 = fig(3, svg(680, 286, 'A ladder leaning at 60 degrees against a smooth wall on a rough floor, and its free-body diagram with the wall normal force, the floor normal force, floor friction and the weight', b),
           'Each contact contributes only what it can supply. The smooth wall pushes horizontally; the floor pushes up and, being rough, also resists sliding. The bottom would slide away from the wall, so friction on the ladder points toward the wall.')

# ---------- Figure 4: choosing the system ----------
b = t(20, 26, 'Internal forces cancel when you isolate the whole system', 'ti')
# two blocks on a smooth floor pushed by P
gy = 104
b += ground(40, 320, gy)
b += block(80, gy - 50, 70, 50, 'A') + block(150, gy - 40, 60, 40, 'B')
b += carrow(30, gy - 25, 78, gy - 25, AMB, 2.4) + ct(34, gy - 33, 'P', AMB, 'start', 12, True)
b += t(180, 150, 'two crates pushed together', 'sm', 'middle')
# system FBD
ox = 370
b += rect(ox, gy - 50, 70, 50, 'body', 3) + rect(ox + 70, gy - 40, 60, 40, 'body', 3)
b += col(ox - 10, gy - 60, ox + 140, gy - 60, GREY, 1, '4 3') + col(ox - 10, gy + 10, ox + 140, gy + 10, GREY, 1, '4 3') + col(ox - 10, gy - 60, ox - 10, gy + 10, GREY, 1, '4 3') + col(ox + 140, gy - 60, ox + 140, gy + 10, GREY, 1, '4 3')
b += carrow(ox - 50, gy - 25, ox - 12, gy - 25, AMB, 2.4) + ct(ox - 48, gy - 33, 'P', AMB, 'start', 12, True)
b += t(ox + 65, 140, 'system A + B:', 'sm', 'middle') + t(ox + 65, 156, 'contact force hidden', 'sm', 'middle')
ox2 = 560
b += rect(ox2, gy - 40, 60, 40, 'body', 3) + t(ox2 + 30, gy - 16, 'B', 'ti', 'middle')
b += carrow(ox2 - 40, gy - 20, ox2 - 2, gy - 20, PINK, 2.4) + ct(ox2 - 38, gy - 28, 'C', PINK, 'start', 12, True)
b += t(ox2 + 30, 140, 'B alone:', 'sm', 'middle') + t(ox2 + 30, 156, 'contact C appears', 'sm', 'middle')
b += t(350, 186, '(weights and floor normals omitted for clarity; they act vertically)', 'sm', 'middle')
fig4 = fig(4, svg(680, 198, 'Two crates pushed along a floor; the free-body diagram of both crates together shows only the push, while the diagram of crate B alone shows the contact force from A', b),
           'Forces between parts of the system you isolate are internal: they come in equal and opposite pairs and cancel, so they do not appear. To find such a force, draw a boundary that cuts through it, here around B alone.')

html = f'''<h4>What this article is for</h4>
<p>Every equilibrium problem in statics, and every problem in dynamics after it, starts the same way: decide which body (or group of bodies) you are going to study, cut it free from everything it touches, and draw every force that the rest of the world applies to it. That drawing is the <b>free-body diagram</b> (FBD). The equations of equilibrium that follow are only as good as the diagram. A missing force, an extra one, or a force with an impossible direction makes every number afterwards wrong, however carefully you do the algebra. This article is about getting that diagram right. It is Outcome s05.</p>
<p>By the end you should be able to name the reactions every common support supplies, draw a complete and correct FBD of a beam, a ladder, a crate or a group of connected bodies, and count the unknowns to see whether the equations will be enough.</p>

<h4>1. The mechanical system</h4>
<p>A <b>mechanical system</b> is whatever you choose to isolate: one body, part of a body, or several bodies treated together. The choice is yours, and a good choice is half the solution. Choose a system that contains the unknowns you want and as few others as possible. Everything outside the system is replaced by the forces it exerts on the system. Forces that parts of the system exert on each other are <b>internal</b>; they come in equal and opposite pairs (Newton’s third law) and cancel, so they never appear on that system’s FBD (Figure 4).</p>

<h4>2. How supports and connections act</h4>
<p>The rule behind every support is simple: <b>a support applies a force in each direction in which it prevents translation, and a couple if it prevents rotation</b>. Ask what motion the support stops, and you know the reaction (Figure 1).</p>
<ul>
<li><b>Cable, rope, chain, belt</b>: tension only, pulling away from the body along the cable. It can never push.</li>
<li><b>Smooth surface</b>: one force, normal to the surface, pushing on the body (compressive).</li>
<li><b>Rough surface</b>: a normal force N and a friction force F tangent to the surface.</li>
<li><b>Roller, rocker, ball support</b>: like a smooth surface. The force is normal to the surface the roller <i>rides on</i>, which may not be perpendicular to the member.</li>
<li><b>Collar or slider on a smooth guide</b>: a force normal to the guide only.</li>
<li><b>Pin</b> free to turn: a force of unknown direction, shown as two components Rₓ and R_y.</li>
<li><b>Fixed (built-in) support</b>: two force components and a couple M, since it prevents translation and rotation.</li>
<li><b>Spring</b>: F = kx along the spring, tension if stretched, compression if compressed.</li>
<li><b>Body forces</b>: the weight W = mg acting at the centre of mass G (and magnetic or electric forces, rarely in statics).</li>
</ul>
''' + fig1 + f'''
<p>For unknown reactions you may assume a sense (Aₓ to the right, say). If the answer comes out negative, the force acts the other way; do not redraw. The exceptions are forces whose sense is physically fixed, such as a cable tension or a smooth-surface normal force: a negative answer for one of those means the cable would go slack or the body would lift off, so the assumed support condition is wrong.</p>

<h4>3. The four steps</h4>
<ol>
<li><b>Decide which system to isolate.</b> It should contain the unknowns you want.</li>
<li><b>Draw its complete external boundary</b> as a closed outline, with every contacting body removed. Do not draw the supports.</li>
<li><b>Go around the boundary</b> and, at every place something was removed, add the force or forces it applies (from Section 2). Add the body forces (weight). Add every known applied load and couple, with its value.</li>
<li><b>Add the coordinate axes and the dimensions</b> needed for moments. Nothing that is not a force or a dimension belongs on the diagram.</li>
</ol>
<p>Figure 2 applies the steps to a beam on a pin and a roller. Figure 3 does the same for a ladder, where the direction of friction comes from asking which way the foot would slide if the floor were smooth.</p>
''' + fig2 + fig3 + f'''

<h4>4. Choosing the system</h4>
<p>The same physical arrangement gives different FBDs depending on where you draw the boundary (Figure 4). Isolating two connected bodies together hides the force between them, which is useful when you only need external reactions. Isolating one body exposes that force so you can solve for it. In frames, machines and trusses (Chapter 4) you will routinely draw an FBD of the whole structure first and then of individual members.</p>
''' + fig4 + f'''

<h4>5. Counting unknowns</h4>
<p>A body in plane equilibrium gives three independent equations (Article 3/3: ΣFₓ = 0, ΣF_y = 0, ΣM = 0). Count the unknowns on the FBD before writing equations:</p>
<ul>
<li><b>Three unknowns, arranged properly</b>: the body is <b>statically determinate</b> and the reactions can be found.</li>
<li><b>More than three</b>: <b>statically indeterminate</b>. The extra supports are redundant for equilibrium, and finding the reactions needs the deformation of the body (mechanics of materials).</li>
<li><b>Fewer than three, or three arranged badly</b> (three parallel forces, or three whose lines meet at one point): the body is <b>improperly constrained</b> and can move under some load.</li>
</ul>

<h4>6. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · A simply supported beam</b>A 5 m beam has a pin at A, a roller at B and a 6 kN load 2 m from A (Figure 2). Draw the FBD and count unknowns.
<p>Remove the pin: Aₓ and A_y. Remove the roller on level ground: B_y, vertical. Keep P = 6 kN. Three unknowns, three equations: determinate. (Article 3/3 gives B_y = 6 × 2/5 = <b>2.4 kN</b>, A_y = <b>3.6 kN</b>, Aₓ = 0.)</p></div>
<div class="lb-ex"><b>Example 2 · A roller on a slope</b>The same beam’s roller at B now sits on a surface inclined at 30° to the horizontal. What changes on the FBD?
<p>B’s reaction is normal to the 30° surface, so it acts at 30° from the vertical. It now has a horizontal component too, so Aₓ is no longer zero. Still three unknowns (Aₓ, A_y, B).</p></div>
<div class="lb-ex"><b>Example 3 · A ladder</b>A uniform ladder of weight W leans at 60° against a smooth wall and stands on a rough floor (Figure 3). List the forces.
<p>N_B horizontal from the wall (away from the wall); N_A up from the floor; F_A horizontal at the foot, toward the wall, because the foot tends to slide outward; W at the midpoint. Three unknowns (N_A, F_A, N_B).</p></div>
<div class="lb-ex"><b>Example 4 · A cantilever</b>A 2 m cantilever is built into a wall at A and carries a uniform load of 3 kN/m. Draw the FBD.
<p>The fixed support gives Aₓ, A_y and a couple M_A. Replace the distributed load by its resultant, 3 × 2 = <b>6 kN</b> acting at the middle, 1 m from the wall. Three unknowns: determinate (A_y = 6 kN, M_A = 6 kN·m, Aₓ = 0).</p></div>
<div class="lb-ex"><b>Example 5 · A crate held on a smooth incline</b>A crate of weight W rests on a smooth 25° incline, held by a cable parallel to the incline. Draw the FBD.
<p>Three forces: W vertically down, N normal to the incline pushing on the crate, and T along the cable, pulling up the slope. Axes along and normal to the incline give T = W sin 25° and N = W cos 25° directly.</p></div>
<div class="lb-ex"><b>Example 6 · Too many supports</b>A beam is pinned at both ends. How many unknowns, and can they be found?
<p>Two pins give Aₓ, A_y, Bₓ, B_y: four unknowns, three equations. The vertical reactions can be found, but Aₓ and Bₓ cannot be separated (only their sum is known): statically <b>indeterminate</b>.</p></div>
<div class="lb-ex"><b>Example 7 · Spring and bar</b>A bar pinned at O is held horizontal by a spring (k = 2 kN/m) attached at its free end, stretched 40 mm. What force does the spring put on the FBD?
<p>F = kx = 2000 × 0.040 = <b>80 N</b>, along the spring, pulling the bar toward the spring’s other end (the spring is stretched, so it is in tension).</p></div>

<h4>7. Common mistakes</h4>
<ul>
<li>Drawing forces that the body exerts on its supports instead of the forces the supports exert on the body.</li>
<li>Including internal forces between parts of the isolated system.</li>
<li>Leaving out the weight when a mass is given, or a known couple.</li>
<li>Putting a roller reaction perpendicular to the member instead of perpendicular to the surface it rolls on.</li>
<li>Letting a cable push, or a smooth surface pull.</li>
<li>Drawing the supports on the FBD as well as their reactions (double counting).</li>
<li>Forgetting the couple at a fixed support.</li>
</ul>

<h4>8. Check yourself</h4>
<ul>
<li>Which supports supply a couple? (Fixed supports, and pins that are not free to turn.)</li>
<li>A box sits on a rough floor and nobody pushes it. Is there a friction force on its FBD? (No: nothing tends to make it slide.)</li>
<li>Why does the contact force between two crates not appear on the FBD of both crates together?</li>
<li>A beam has a pin and two rollers. Determinate or not? (Four unknowns: indeterminate.)</li>
</ul>

<h4>Summary</h4>
<p>A free-body diagram shows a chosen system cut free from its surroundings, with every external force and couple acting on it: support reactions, applied loads and the weight. A support supplies a force for each direction it prevents motion and a couple if it prevents rotation: cables pull, smooth surfaces and rollers push normal to the surface, pins give two components, fixed supports give two components and a couple. Internal forces do not appear. Count unknowns before solving: three properly arranged unknowns in 2D make the body statically determinate.</p>
'''

finish('fbd', html)
