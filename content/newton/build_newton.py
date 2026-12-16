# builds newton.html: the long chapter notes for Newton, Newton's laws of motion. Run from this folder.
import math
from figsx import *

g = 9.8
D = math.radians

# ---------- numbers ----------
m1, F1, th1 = 10.0, 50.0, 30
ax1 = F1 * math.cos(D(th1)) / m1
N1 = m1 * g - F1 * math.sin(D(th1))
ma, mb = 3.0, 5.0
a2 = (mb - ma) * g / (ma + mb)
T2 = ma * (g + a2)
mp, ae = 60.0, 1.5
Nup, Ndn = mp * (g + ae), mp * (g - ae)
F4, m4a, m4b = 30.0, 4.0, 2.0
a4 = F4 / (m4a + m4b)
P4 = m4b * a4
m5, th5 = 2.0, 30
a5 = g * math.sin(D(th5))
N5 = m5 * g * math.cos(D(th5))


def block_fbd(cx, cy, w=70, h=46):
    return rect(cx - w / 2, cy - h / 2, w, h, 'body', 4)


# ---------- Figure 1: from situation to free-body diagram ----------
b = t(20, 26, 'From the situation to the free-body diagram', 'ti')
# situation
y0 = 170
b += line(30, y0, 300, y0, 'ax') + ground(30, 300, y0)
b += rect(110, y0 - 50, 80, 50, 'body', 4) + t(150, y0 - 20, 'crate', 'sm', 'middle')
b += rope((190, y0 - 30), (270, y0 - 30 - 80 * math.tan(D(th1))), color=ROPE)
b += t(250, y0 - 82, 'rope at 30°', 'sm')
b += t(165, 214, 'the situation', 'sm', 'middle')
# FBD
C = (520, 120)
b += circle(C[0], C[1], 5, 'dt2')
b += carrow(C[0], C[1], C[0], C[1] + 70, '#94a3b8') + ct(C[0] + 6, C[1] + 72, 'W = mg', '#94a3b8', 'start', 12, True)
b += carrow(C[0], C[1], C[0], C[1] - 62, AMB) + ct(C[0] + 6, C[1] - 56, 'N', AMB, 'start', 12, True)
fx, fy = 80 * math.cos(D(th1)), 80 * math.sin(D(th1))
b += carrow(C[0], C[1], C[0] + fx, C[1] - fy, PINK) + ct(C[0] + fx + 4, C[1] - fy, 'F (rope)', PINK, 'start', 12, True)
b += arcp(C[0], C[1], 26, 0, th1, 'ax') + t(C[0] + 30, C[1] - 4, '30°', 'sm')
b += col(C[0] + 70, C[1] + 70, C[0] + 110, C[1] + 70, '#64748b', 1.4) + col(C[0] + 70, C[1] + 70, C[0] + 70, C[1] + 30, '#64748b', 1.4) + t(C[0] + 114, C[1] + 74, 'x', 'sm') + t(C[0] + 66, C[1] + 28, 'y', 'sm', 'end')
b += t(C[0], 214, 'free-body diagram: crate only, every force on it', 'sm', 'middle')
fig1 = fig(1, svg(700, 230, 'A crate pulled along a smooth floor by a rope at thirty degrees, and its free-body diagram showing weight, normal force and rope tension', b),
           'Isolate one body, shrink it to a dot if rotation does not matter, and draw every force that something else exerts on it: here the Earth (weight), the floor (normal force) and the rope (tension). Then choose axes, ideally with one along the acceleration.')

# ---------- Figure 2: third-law pairs ----------
b = t(20, 26, 'Third-law pairs act on different bodies', 'ti')
yT = 150
b += rect(80, yT, 200, 14, 'body', 2) + line(100, yT + 14, 100, yT + 70, 'c2') + line(260, yT + 14, 260, yT + 70, 'c2')
b += rect(140, yT - 40, 80, 40, 'body', 3) + t(180, yT - 16, 'book', 'sm', 'middle')
b += t(120, yT + 34, 'table', 'sm', 'middle')
b += carrow(195, yT - 40, 195, yT - 90, AMB) + ct(201, yT - 80, 'N (table on book)', AMB, 'start', 11, True)
b += carrow(205, yT + 14, 205, yT + 54, TEAL) + ct(205, yT + 72, 'N′ (book on table)', TEAL, 'middle', 11, True)
b += carrow(160, yT - 20, 160, yT + 20, '#94a3b8') + t(154, yT - 4, 'W', 'sm', 'end')
b += t(420, 70, 'Pair 1: table pushes book up (N),', 'sm') + t(420, 86, '            book pushes table down (N′).', 'sm')
b += t(420, 116, 'Pair 2: Earth pulls book down (W),', 'sm') + t(420, 132, '            book pulls Earth up (W′).', 'sm')
b += t(420, 166, 'N and W both act on the book,', 'ti') + t(420, 186, 'so they are NOT a third-law pair;', 'ti') + t(420, 206, 'they are equal only because a = 0.', 'ti')
fig2 = fig(2, svg(700, 240, 'A book resting on a table, showing the table pushing up on the book and the book pushing down on the table as a third-law pair, and the weight of the book', b),
           'Every force is one half of a pair. The two halves are equal and opposite, the same kind of force, and act on the two different bodies. The weight and the normal force on the book are not a pair: both act on the book, and they are equal only because the book is not accelerating.')

# ---------- Figure 3: Atwood machine ----------
b = t(20, 26, f'An Atwood machine, m₁ = {ma:.0f} kg and m₂ = {mb:.0f} kg', 'ti')
P = (150, 64)
b += ceiling(110, 190, 40) + line(P[0], 40, P[0], P[1], 'c2') + pulley(P[0], P[1], 22)
b += rope((P[0] - 22, P[1]), (P[0] - 22, 150)) + rope((P[0] + 22, P[1]), (P[0] + 22, 120))
b += block(P[0] - 42, 150, 40, 40, 'm₁') + block(P[0] + 2, 120, 40, 50, 'm₂')
b += carrow(P[0] - 52, 190, P[0] - 52, 150, PINK) + ct(P[0] - 58, 172, 'a', PINK, 'end', 12, True)
b += carrow(P[0] + 52, 120, P[0] + 52, 160, PINK) + ct(P[0] + 58, 146, 'a', PINK, 'start', 12, True)
# FBDs
for i, (lab, m, up) in enumerate((('m₁', ma, True), ('m₂', mb, False))):
    cx = 330 + i * 130; cy = 130
    b += block(cx - 20, cy - 20, 40, 40, lab)
    b += carrow(cx, cy - 20, cx, cy - 76, AMB) + ct(cx + 6, cy - 64, 'T', AMB, 'start', 12, True)
    b += carrow(cx, cy + 20, cx, cy + 20 + 4 * m * g / 6, '#94a3b8') + t(cx + 6, cy + 20 + 4 * m * g / 6, f'{m:.0f}g', 'sm')
    b += t(cx, 224, ('up: T − m₁g = m₁a' if up else 'down: m₂g − T = m₂a'), 'sm', 'middle')
b += t(540, 90, f'a = (m₂ − m₁)g/(m₁ + m₂)', 'ti') + t(540, 110, f'   = {a2:.2f} m/s²', 'ti')
b += t(540, 146, f'T = m₁(g + a)', 'ti') + t(540, 166, f'   = {T2:.2f} N', 'ti')
fig3 = fig(3, svg(700, 240, 'An Atwood machine with two blocks over a pulley and the free-body diagram of each block', b),
           'Draw a separate diagram for each block. A light cord over a light, frictionless pulley has the same tension T at both ends, and the blocks share one acceleration size. Choosing each block’s positive direction along its own motion keeps the signs simple.')

# ---------- Figure 4: elevator ----------
b = t(20, 26, f'A {mp:.0f} kg person on a scale in an elevator', 'ti')
cases = [('at rest or steady', 0.0), (f'speeding up going up (a = {ae} up)', ae), (f'slowing going up (a = {ae} down)', -ae), ('cable cut (free fall)', -g)]
for i, (lab, a) in enumerate(cases):
    cx = 95 + i * 170; cy = 120
    b += rect(cx - 50, 50, 100, 140, 'body', 4)
    b += circle(cx, cy - 30, 10, 'dt') + line(cx, cy - 20, cx, cy + 30, 'c2') + line(cx, cy + 30, cx - 10, cy + 56, 'c2') + line(cx, cy + 30, cx + 10, cy + 56, 'c2')
    b += rect(cx - 20, cy + 56, 40, 8, 'fl', 2)
    N = mp * (g + a)
    b += t(cx, 212, lab, 'sm', 'middle') + ct(cx, 234, f'N = {N:.0f} N', AMB, 'middle', 12, True)
    if a:
        b += carrow(cx + 38, cy, cx + 38, cy - 34 * (1 if a > 0 else -1) * min(abs(a) / 3, 1.6), PINK)
b += t(690, 26, 'up positive:  N − mg = ma  →  N = m(g + a)', 'ti', 'end')
fig4 = fig(4, svg(700, 250, 'Four elevator panels showing a person on a scale at rest, accelerating up, accelerating down and in free fall, with the scale reading in each', b),
           'The scale reads the normal force, not the weight. It reads more than mg when the acceleration is upward (speeding up going up or slowing going down), less when it is downward, and zero in free fall. The direction of the velocity does not matter, only the acceleration.')

html = f'''<h4>What this chapter is for</h4>
<p>The first chapters described motion: positions, velocities and accelerations. This chapter explains it. Newton’s three laws connect the forces acting on a body to the way it accelerates, and with them you can predict how anything from a sliding crate to a falling elevator will move. Almost every later chapter of mechanics (friction, circular motion, energy, momentum, rotation) is built on the method you learn here: isolate a body, draw every force on it, and apply ΣF = ma one direction at a time.</p>
<p>By the end you should be able to state and use all three laws, draw a correct free-body diagram, write ΣF = ma in components, identify third-law pairs, and solve the standard systems: pulled and pushed blocks, inclines, Atwood machines and elevators.</p>

<h4>1. Force, mass and the first law</h4>
<p>A <b>force</b> is a push or a pull exerted by one body on another. It has a size and a direction, so it is a vector, measured in newtons (1 N = 1 kg·m/s²). Common forces in mechanics are <b>weight</b> (the Earth’s pull, W = mg), the <b>normal force</b> (a surface pushing perpendicular to itself), <b>tension</b> (a rope or string pulling along itself), <b>friction</b> (a surface resisting sliding, next chapter) and applied pushes and pulls.</p>
<p>The <b>first law</b>: if the net force on a body is zero, its velocity does not change. It stays at rest, or keeps moving in a straight line at constant speed. This is not obvious from everyday life, where things slow down when you stop pushing; they slow because friction and air resistance are forces too. The first law also defines the frames we work in: <b>inertial frames</b>, which are not accelerating. The ground is a good enough inertial frame for nearly all engineering problems.</p>
<p><b>Mass</b> measures a body’s inertia, its resistance to changes in velocity. It is a scalar in kilograms and the same everywhere. Weight is a force that depends on where you are; on Earth W = mg with g = 9.8 m/s².</p>

<h4>2. The second law and free-body diagrams</h4>
<p>The <b>second law</b> says that the net force on a body equals its mass times its acceleration:</p>
<div class="lb-eq">ΣF = ma &nbsp;&nbsp;&nbsp; ΣF_x = ma_x, &nbsp; ΣF_y = ma_y</div>
<p>It is a vector equation, so it holds separately in each direction. The tool that makes it usable is the <b>free-body diagram</b> (Figure 1): a sketch of one body alone with every force that acts on it.</p>
''' + fig1 + f'''
<ol>
<li><b>Isolate</b> the body you care about.</li>
<li><b>Draw every force</b> exerted on it by something else: weight, and a contact force at every place something touches it.</li>
<li><b>Choose axes</b>, with one along the acceleration if you know its direction (along an incline, for example).</li>
<li><b>Write ΣF = ma</b> for each axis and solve.</li>
</ol>
<p>What does <i>not</i> go on the diagram: forces the body exerts on other things, and "ma" itself. ma is the result of the forces, not another force.</p>

<h4>3. The third law</h4>
<p>The <b>third law</b>: when body A exerts a force on body B, B exerts a force on A that is equal in size and opposite in direction, F_AB = −F_BA. The two forces of a pair are always of the same kind and act on <b>different bodies</b> (Figure 2). That is why they never cancel on one free-body diagram.</p>
''' + fig2 + f'''
<p>A useful check: name each force as "the ___ pushes/pulls the ___". Its partner is the same sentence with the bodies swapped. "The table pushes the book up" pairs with "the book pushes the table down", not with the book’s weight.</p>

<h4>4. Connected bodies</h4>
<p>When bodies are joined by ropes or press against each other, draw a separate free-body diagram for each, with the connecting forces appearing equal and opposite on the two diagrams. A light rope over a light, frictionless pulley has the same tension throughout, and bodies joined by a taut rope share the same acceleration size. The <b>Atwood machine</b> (Figure 3) is the classic case: two masses on a cord over a pulley.</p>
''' + fig3 + f'''
<p>A quick shortcut, used as a check: treat the connected bodies as one system. The internal forces (tension, contact forces) cancel inside the system, so the acceleration is (net external driving force)/(total mass). For the Atwood machine that is (m₂ − m₁)g/(m₁ + m₂).</p>

<h4>5. Apparent weight</h4>
<p>A bathroom scale measures the normal force it exerts, not your weight. In an accelerating elevator, with up positive, N − mg = ma, so N = m(g + a) (Figure 4). The scale reads high when the acceleration is upward and low when it is downward; in free fall it reads zero, which is the "weightlessness" of orbiting astronauts.</p>
''' + fig4 + f'''

<h4>6. Common mistakes</h4>
<ul>
<li>Cancelling a third-law pair on a single free-body diagram. The two forces act on different bodies.</li>
<li>Assuming the normal force always equals mg. It does only on a flat surface with no other vertical forces and no vertical acceleration.</li>
<li>Putting ma on the free-body diagram as a force.</li>
<li>Drawing forces the body exerts on other things.</li>
<li>Assuming a moving body needs a net force to keep moving. Constant velocity needs zero net force.</li>
<li>Using the direction of the velocity, rather than the acceleration, to decide the sign of a in an elevator problem.</li>
</ul>

<h4>7. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · Pulling a crate</b>A {m1:.0f} kg crate on a smooth (frictionless) floor is pulled with a {F1:.0f} N rope at {th1}° above horizontal (Figure 1). Find its acceleration and the normal force.
<p>x: F cos 30° = ma_x, so a = {F1:.0f}({math.cos(D(th1)):.3f})/{m1:.0f} = <b>{ax1:.2f} m/s²</b>. y: there is no vertical acceleration, so N + F sin 30° − mg = 0 and N = {m1 * g:.0f} − {F1 * math.sin(D(th1)):.0f} = <b>{N1:.0f} N</b>, less than the weight because the rope lifts slightly.</p></div>
<div class="lb-ex"><b>Example 2 · Atwood machine</b>Masses of {ma:.0f} kg and {mb:.0f} kg hang from a light cord over a light, frictionless pulley (Figure 3). Find the acceleration and the tension.
<p>m₁ (up positive): T − {ma:.0f}g = {ma:.0f}a. m₂ (down positive): {mb:.0f}g − T = {mb:.0f}a. Add the two: ({mb:.0f} − {ma:.0f})g = ({ma + mb:.0f})a, so a = <b>{a2:.2f} m/s²</b>. Then T = {ma:.0f}({g} + {a2:.2f}) = <b>{T2:.2f} N</b>. Check with m₂: {mb:.0f}({g} − {a2:.2f}) = {mb * (g - a2):.2f} N ✓.</p></div>
<div class="lb-ex"><b>Example 3 · Elevator</b>A {mp:.0f} kg person stands on a scale in an elevator. What does the scale read when the elevator accelerates upward at {ae} m/s², when it accelerates downward at {ae} m/s², and if the cable breaks?
<p>Up positive, N − mg = ma. Upward: N = {mp:.0f}({g} + {ae}) = <b>{Nup:.0f} N</b>. Downward: N = {mp:.0f}({g} − {ae}) = <b>{Ndn:.0f} N</b>. Free fall, a = −g: N = <b>0</b>. The weight is {mp * g:.0f} N throughout.</p></div>
<div class="lb-ex"><b>Example 4 · Pushing two blocks</b>A {F4:.0f} N horizontal push acts on a {m4a:.0f} kg block, which pushes a {m4b:.0f} kg block ahead of it on a smooth floor. Find the acceleration and the contact force between the blocks.
<p>System: a = F/(m₁ + m₂) = {F4:.0f}/{m4a + m4b:.0f} = <b>{a4:.1f} m/s²</b>. Front block alone: the only horizontal force on it is the contact force P, so P = m₂a = {m4b:.0f}({a4:.1f}) = <b>{P4:.0f} N</b>. (Back block: {F4:.0f} − {P4:.0f} = {m4a:.0f}({a4:.1f}) ✓.) Pushing from the other side would give a contact force of {m4a * a4:.0f} N.</p></div>
<div class="lb-ex"><b>Example 5 · Smooth incline</b>A {m5:.0f} kg block slides down a frictionless {th5}° incline. Find its acceleration and the normal force.
<p>Take x down the slope and y perpendicular to it. Weight components: mg sin θ along the slope, mg cos θ into it. x: mg sin θ = ma, a = g sin {th5}° = <b>{a5:.1f} m/s²</b> (independent of mass). y: N − mg cos θ = 0, N = {m5:.0f}({g})({math.cos(D(th5)):.3f}) = <b>{N5:.1f} N</b>, less than the weight.</p></div>

<h4>8. Check yourself</h4>
<ul>
<li>A hockey puck glides across smooth ice at constant velocity. What is the net force on it?</li>
<li>A horse pulls a cart. If the cart pulls back on the horse equally hard, how does anything move?</li>
<li>In Example 2, what is the tension if the two masses are equal? What if one mass is much larger than the other?</li>
<li>Why does the scale reading in an elevator depend on the acceleration and not on the velocity?</li>
<li>In Example 4, why is the contact force different depending on which block you push?</li>
</ul>

<h4>Summary</h4>
<p>First law: zero net force means constant velocity, in an inertial frame. Second law: ΣF = ma, applied component by component to a free-body diagram showing every force on one body. Third law: forces come in equal and opposite pairs acting on different bodies, so they never cancel on one diagram. Weight is W = mg; the normal force is whatever the perpendicular equation requires. For connected bodies, draw one diagram per body, use the shared tension and acceleration, and check with the whole-system shortcut. A scale reads N = m(g + a) with up positive.</p>
'''
finish('newton', html)
