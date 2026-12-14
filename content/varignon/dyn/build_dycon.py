# builds dycon.html: full chapter notes for Varignon Dynamics, Art. 2/9 (constrained motion of connected particles). Run from this folder.
import math
from figs import *

# ---------- Figure 1: one cable, one movable pulley ----------
b = t(20, 26, 'One cable, one movable pulley', 'ti')
b += ceiling(60, 330, 50)
b += pulley(180, 78, 20)                                      # fixed pulley at ceiling
b += line(180, 50, 180, 78, 'ax')
b += rope((120, 50), (120, 170)) + '<path d="M120,170 A20,20 0 0 0 160,170" fill="none" stroke="%s" stroke-width="1.8"/>' % ROPE
b += rope((160, 170), (160, 78)) + '<path d="M160,78 A20,20 0 0 1 200,78" fill="none" stroke="%s" stroke-width="1.8"/>' % ROPE
b += rope((200, 78), (200, 214))
b += pulley(140, 170, 20) + line(140, 170, 140, 200, 'ax') + block(122, 200, 36, 30, 'A')
b += block(184, 214, 32, 30, 'B')
b += dim(92, 50, 92, 170, 'y_A', SKY, lx=-6, anchor='end')
b += dim(250, 50, 250, 214, 'y_B', AMB, lx=8)
b += line(200, 214, 256, 214, 'ax', '3 3') + line(140, 170, 98, 170, 'ax', '3 3')
b += t(262, 68, 'datum (fixed)', 'sm', 'start')
b += t(360, 92, 'Length of cable that changes:', 'sm')
b += t(360, 112, 'L = 2y_A + y_B + constants', 'ti')
b += t(360, 140, 'Differentiate once and twice:', 'sm')
b += t(360, 160, '2v_A + v_B = 0', 'ti') + t(360, 182, '2a_A + a_B = 0', 'ti')
b += t(360, 210, 'B moves twice as far as A,', 'sm') + t(360, 225, 'in the opposite direction.', 'sm')
fig1 = fig(1, svg(680, 260, 'A cable tied to the ceiling runs down around a movable pulley carrying block A, up over a fixed pulley and down to block B, with both positions measured from the ceiling', b),
           'Two strands hold the movable pulley, so the length of cable that changes is 2y<sub>A</sub> + y<sub>B</sub>; the arcs around the pulleys and the short fixed pieces are constants. If A drops 1 m, both of its strands lengthen by 1 m, and B must rise 2 m to keep the total fixed.')

# ---------- Figure 2: block on a table, hanging movable pulley ----------
b = t(20, 26, 'A block on a table and a hanging pulley', 'ti')
b += ground(40, 330, 150)
b += block(140, 118, 50, 32, 'B')
b += line(330, 150, 340, 134, 'ax') + pulley(340, 134, 16)
b += rope((190, 118), (340, 118)) + '<path d="M340,118 A16,16 0 0 1 356,134" fill="none" stroke="%s" stroke-width="1.8"/>' % ROPE
b += rope((356, 134), (356, 220)) + '<path d="M356,220 A20,20 0 0 0 396,220" fill="none" stroke="%s" stroke-width="1.8"/>' % ROPE
b += rope((396, 220), (396, 60))
b += ceiling(370, 440, 60)
b += pulley(376, 220, 20) + line(376, 220, 376, 246, 'ax') + block(360, 246, 32, 26, 'A')
b += dim(190, 176, 340, 176, 'x_B', AMB, ly=16, anchor='middle')
b += line(340, 150, 340, 182, 'ax', '3 3')
b += dim(450, 60, 450, 220, 'y_A', SKY, lx=8)
b += line(396, 220, 456, 220, 'ax', '3 3')
b += t(490, 100, 'Changing length:', 'sm') + t(490, 120, 'L = x_B + 2y_A + const', 'ti')
b += t(490, 148, 'v_B = −2v_A', 'ti') + t(490, 170, 'a_B = −2a_A', 'ti')
b += t(490, 198, 'A drops: x_B shrinks,', 'sm') + t(490, 213, 'B slides toward the pulley', 'sm') + t(490, 228, 'twice as fast.', 'sm')
fig2 = fig(2, svg(720, 282, 'Block B on a table is tied to a cable that passes over a pulley at the table edge, down around a movable pulley carrying block A, and up to a fixed support', b),
           'The coordinate of B is measured from the fixed pulley at the table edge, and the coordinate of A from the fixed support above. Both are measured from points that do not move. The constraint is linear, so the velocity and acceleration relations have the same constant coefficients.')

# ---------- Figure 3: two cables, two degrees of freedom ----------
b = t(20, 26, 'Two cables: two equations, two degrees of freedom', 'ti')
b += ceiling(70, 300, 50)
b += pulley(150, 82, 30) + line(150, 50, 150, 82, 'ax')
b += '<path d="M120,82 A30,30 0 0 1 180,82" fill="none" stroke="%s" stroke-width="1.8"/>' % SKY
b += rope((120, 82), (120, 230), color=SKY) + block(106, 230, 28, 26, 'A')
b += rope((180, 82), (180, 128), color=SKY) + line(180, 128, 180, 160, 'ax')
b += pulley(180, 160, 18)
b += '<path d="M162,160 A18,18 0 0 1 198,160" fill="none" stroke="%s" stroke-width="1.8"/>' % AMB
b += rope((162, 160), (162, 250), color=AMB) + block(150, 250, 24, 24, 'B')
b += rope((198, 160), (198, 220), color=AMB) + block(186, 220, 24, 24, 'D')
b += t(196, 140, 'C', 'ti')
b += dim(86, 50, 86, 230, 'y_A', '#94a3b8', lx=-5, anchor='end')
b += dim(232, 50, 232, 160, 'y_C', '#94a3b8', lx=5)
b += line(198, 160, 238, 160, 'ax', '3 3')
b += dim(256, 50, 256, 220, 'y_D', '#94a3b8', lx=5)
b += line(210, 220, 262, 220, 'ax', '3 3')
b += dim(282, 50, 282, 250, 'y_B', '#94a3b8', lx=5)
b += line(174, 250, 288, 250, 'ax', '3 3')
b += ct(340, 84, 'Cable 1 (blue): A and the hanger of C', SKY, 'start', 11)
b += t(340, 104, 'y_A + y_C = const  →  v_A + v_C = 0', 'ti')
b += ct(340, 138, 'Cable 2 (amber): over C to B and D', AMB, 'start', 11)
b += t(340, 158, '(y_B − y_C) + (y_D − y_C) = const', 'ti')
b += t(340, 180, '→  v_B + v_D − 2v_C = 0', 'ti')
b += t(340, 214, 'Four coordinates, two constraints:', 'sm') + t(340, 229, 'two degrees of freedom. Know two', 'sm') + t(340, 244, 'velocities and the rest follow.', 'sm')
fig3 = fig(3, svg(680, 284, 'A two-cable pulley system: cable one carries block A and pulley C over a fixed pulley; cable two passes over pulley C and carries blocks B and D', b),
           'Each separate cable gives one length equation. Strands that hang from a moving pulley are measured relative to it, so the coordinate of the pulley appears with a minus sign for each strand. Here four positions are tied by two equations, leaving two free: the system has two degrees of freedom.')

# ---------- Figure 4: cable over a raised pulley (nonlinear constraint) ----------
b = t(20, 26, 'Pulling a crate with a cable over a raised pulley', 'ti')
S = 40   # px per m
Px, Py = 420, 92; x0 = 4.0; h = 3.0
Ax, Ay = Px - x0 * S, Py + h * S
b += ground(40, 500, Ay + 8)
b += line(Px, Py, Px, Ay + 8, 'ax') + line(Px - 6, Ay + 8, Px + 6, Ay + 8, 'ax')
b += block(Ax - 56, Ay - 24, 56, 32, 'crate')
b += rope((Ax, Ay), (Px - 8, Py + 6)) + pulley(Px, Py, 10)
b += rope((Px + 8, Py - 6), (532, Py - 6)) + circle(546, Py, 14, 'body') + circle(546, Py, 3, 'dt') + t(546, Py + 30, 'winch', 'sm', 'middle')
b += ct(300, 140, 'ℓ', AMB, 'middle', 14, True)
b += dim(Ax, Ay + 30, Px, Ay + 30, 'x = 4.0 m', SKY, ly=14, anchor='middle')
b += line(Ax, Ay, Ax, Ay + 36, 'ax', '3 3')
b += dim(Px + 30, Py, Px + 30, Ay, 'h = 3.0 m', '#94a3b8', lx=6)
b += carrow(Ax - 60, Ay - 34, Ax - 110, Ay - 34, PINK) + ct(Ax - 112, Ay - 42, 'dx/dt = −0.625 m/s', PINK, 'start', 11)
b += carrow(340, 118, 380, 88, AMB) + ct(334, 112, 'dℓ/dt = −0.5 m/s', AMB, 'end', 11)
b += t(40, 64, 'ℓ² = x² + h²', 'ti') + t(40, 86, 'ℓ (dℓ/dt) = x (dx/dt)', 'ti') + t(40, 108, 'dx/dt = (ℓ/x) dℓ/dt', 'ti')
fig4 = fig(4, svg(680, 290, 'A crate on the floor is pulled by a cable that rises to a pulley three metres up and then runs to a winch', b),
           'When the cable is not parallel to the motion, the constraint is not linear. The slanted length ℓ is fixed by Pythagoras, and differentiating gives ẋ = (ℓ/x)(dℓ/dt). The crate moves faster than the cable is reeled in, and the ratio changes as the crate approaches the post.')

# ---------- numbers ----------
vA1 = 0.6 / 2
aB2 = 2 * 1.2
vC3 = -0.8; vD3 = 2 * vC3 - (-0.4)
l4 = math.hypot(4, 3); ld = -0.5; xd = l4 / 4 * ld; xdd = (ld ** 2 - xd ** 2) / 4
xd_at1 = math.hypot(1, 3) / 1 * ld

html = f'''<h4>What this module is for</h4>
<p>Machines are full of parts that cannot move independently. Blocks hang from pulleys, cars are pulled by winches, elevators are balanced by counterweights, and a crane hook rises at a fraction of the speed the cable is wound in. In every case a cable of fixed length ties the motions together. This module shows how to turn that fact into equations: write the length of the cable in terms of position coordinates, then differentiate. It is pure kinematics, and it supplies the extra equations you will need in Chapter 3 when forces enter: one F = ma per body is never enough on its own for a pulley system; the constraint equations close the set.</p>
<p>By the end you should be able to choose coordinates from fixed datums, write cable-length equations for single and multiple cables, get velocity and acceleration relations by differentiation, count degrees of freedom, and handle the nonlinear case where a cable runs at an angle.</p>

<h4>1. Coordinates from fixed datums</h4>
<p>Each body gets one position coordinate measured from a <b>fixed</b> point or line, the <b>datum</b>, in a direction you choose as positive. In a hanging system the ceiling is the natural datum and “down” the natural positive direction. Measuring from a point that moves, such as another block or a moving pulley, is the most common source of error: the derivative of that coordinate is then a relative velocity, not the body’s own.</p>
<p>The cables are assumed <b>inextensible</b> (they do not stretch) and always taut. The pulleys are assumed small enough, or the cable portions wrapped around them fixed enough, that the arcs of cable in contact with the pulleys never change length. Those arcs, and any straight portions between fixed points, are constants and vanish when differentiated.</p>

<h4>2. One cable: length is constant</h4>
<p>Add up every straight segment of the cable. Only the segments whose length depends on the coordinates matter; call the rest “constants”. In Figure 1 the cable is tied to the ceiling, runs down to the movable pulley carrying A, around it, up over a fixed pulley and down to B. Each of the two strands supporting A has length y<sub>A</sub> plus a constant, and the strand to B has length y<sub>B</sub> plus a constant:</p>
<div class="lb-eq">L = 2y<sub>A</sub> + y<sub>B</sub> + constants</div>
''' + fig1 + f'''
<p>L does not change, so its time derivatives are zero. Differentiating once and twice gives</p>
<div class="lb-eq">0 = 2v<sub>A</sub> + v<sub>B</sub> &nbsp;&nbsp;&nbsp;&nbsp; 0 = 2a<sub>A</sub> + a<sub>B</sub></div>
<p>The signs carry the physics: with both coordinates positive downward, A going down (v<sub>A</sub> &gt; 0) forces B up (v<sub>B</sub> &lt; 0), at twice the speed. This is the familiar mechanical advantage of a movable pulley seen from the kinematic side: the load moves half as far as the free end of the cable, which is why the force needed is half as large (Chapter 3).</p>
<p>The coordinates do not all have to be vertical. Figure 2 has B sliding on a table, measured horizontally from the fixed pulley at the edge. The rule is the same: L = x<sub>B</sub> + 2y<sub>A</sub> + constants, so v<sub>B</sub> = −2v<sub>A</sub>.</p>
''' + fig2 + f'''

<h4>3. Several cables and degrees of freedom</h4>
<p>When a system uses more than one cable, write <b>one length equation per cable</b>. A strand that hangs from a moving pulley has a length equal to the difference between the coordinate of its end and that of the pulley. In Figure 3, cable 1 connects block A to the hanger of pulley C over a fixed pulley, and cable 2 passes over C and carries blocks B and D:</p>
<div class="lb-eq">y<sub>A</sub> + y<sub>C</sub> = const &nbsp;&nbsp;&nbsp;&nbsp; (y<sub>B</sub> − y<sub>C</sub>) + (y<sub>D</sub> − y<sub>C</sub>) = const</div>
<div class="lb-eq">v<sub>A</sub> + v<sub>C</sub> = 0 &nbsp;&nbsp;&nbsp;&nbsp; v<sub>B</sub> + v<sub>D</sub> − 2v<sub>C</sub> = 0</div>
''' + fig3 + f'''
<p>The number of <b>degrees of freedom</b> is the number of coordinates minus the number of independent constraint equations. Figure 1 has two coordinates and one equation: one degree of freedom, so knowing the motion of either block fixes the other. Figure 3 has four coordinates and two equations: two degrees of freedom, so you must be told two of the motions (or, in kinetics, the forces decide them). Counting degrees of freedom before solving tells you how many pieces of information a problem must give.</p>

<h4>4. When the cable runs at an angle</h4>
<p>If a segment of cable is not parallel to the coordinate, its length depends on the coordinate through geometry, usually Pythagoras, and the constraint becomes <b>nonlinear</b>. For the crate in Figure 4, the slanted length ℓ from the crate to the pulley satisfies</p>
<div class="lb-eq">ℓ² = x² + h² &nbsp;&nbsp;⇒&nbsp;&nbsp; ℓ(dℓ/dt) = xẋ &nbsp;&nbsp;⇒&nbsp;&nbsp; ẋ = (ℓ/x)(dℓ/dt)</div>
''' + fig4 + f'''
<p>Two things change compared with the linear case. First, the ratio between the speeds depends on the position: the crate moves faster than the cable, and the closer it gets to the post the larger the ratio. Second, the acceleration relation is not just the velocity relation with a’s in place of v’s. Differentiate ℓ(dℓ/dt) = xẋ again with the product rule:</p>
<div class="lb-eq">(dℓ/dt)² + ℓd²ℓ/dt² = ẋ² + xẍ</div>
<p>So even when the cable is reeled in at a steady rate (d²ℓ/dt² = 0), the crate accelerates: ẍ = ((dℓ/dt)² − ẋ²)/x. That is the same effect you see in the polar-coordinate module, where a constant ṙ and dθ/dt still give acceleration.</p>

<h4>5. A method for constrained-motion problems</h4>
<ol>
<li>Pick a fixed datum and a positive direction for each body or pulley that moves. Mark the coordinates on the sketch.</li>
<li>For each cable, write its total length as a sum of segments in terms of the coordinates. Drop the constant pieces (arcs, fixed spans).</li>
<li>Differentiate with respect to time once for velocities and again for accelerations. For nonlinear constraints use the chain and product rules.</li>
<li>Count unknowns against equations. Substitute the given motions, solve, and interpret every sign against your chosen positive directions.</li>
<li>Check with a thought experiment: move one body a small amount and see whether the others move the way the equation says.</li>
</ol>

<h4>6. Common mistakes</h4>
<ul>
<li>Measuring a coordinate from a moving pulley or another block instead of a fixed datum.</li>
<li>Counting a strand once when two strands support a pulley. Every strand whose length changes appears in L.</li>
<li>Writing one equation for a two-cable system. Each separate cable gives its own constraint.</li>
<li>Dropping the sign. A result like v<sub>B</sub> = −1.2 m/s with downward positive means B is moving <i>up</i>.</li>
<li>Using the linear relation for a cable at an angle. When the geometry changes, the speed ratio changes with it.</li>
<li>Differentiating ℓ(dℓ/dt) = xẋ as if ℓ and x were constants, which loses the (dℓ/dt)² and ẋ² terms.</li>
</ul>

<h4>7. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · A motor on a two-strand pulley</b>A load hangs from a pulley supported by two strands of one cable. One end is tied to the ceiling; the other runs to a motor on the ceiling that reels in cable at 0.6 m/s. How fast does the load rise?
<p>Measure y down from the ceiling to the pulley. Both strands run from the ceiling to the pulley, so the cable not yet wound on the drum has length 2y + constants. The motor removes cable from that free length at 0.6 m/s, so 2ẏ = −0.6 m/s and ẏ = <b>−{vA1:.2f} m/s</b>. The load rises at {vA1:.2f} m/s, half the reeling speed.</p></div>
<div class="lb-ex"><b>Example 2 · Table and hanging pulley</b>In the arrangement of Figure 2, block A is released and accelerates downward at 1.2 m/s². Find the acceleration of block B.
<p>L = x<sub>B</sub> + 2y<sub>A</sub> + const, so a<sub>B</sub> = −2a<sub>A</sub> = −2(1.2) = <b>−{aB2:.1f} m/s²</b>. Since x<sub>B</sub> is measured from the pulley toward B, a negative value means B accelerates <b>toward the pulley</b> at {aB2:.1f} m/s². In Chapter 3 this kinematic link supplies the extra equation that joins the two F = ma equations.</p></div>
<div class="lb-ex"><b>Example 3 · Two cables</b>In Figure 3, block A moves down at 0.8 m/s and block B moves up at 0.4 m/s. Find the velocity of block D.
<p>Down is positive. Cable 1: v<sub>C</sub> = −v<sub>A</sub> = {vC3:.1f} m/s (pulley C rises). Cable 2: v<sub>D</sub> = 2v<sub>C</sub> − v<sub>B</sub> = 2({vC3:.1f}) − (−0.4) = <b>{vD3:.1f} m/s</b>. D moves <b>up at {abs(vD3):.1f} m/s</b>. Two velocities had to be given because the system has two degrees of freedom.</p></div>
<div class="lb-ex"><b>Example 4 · Crate and raised pulley</b>In Figure 4 the pulley is h = 3.0 m above the cable attachment on the crate. The winch reels in at a steady 0.5 m/s. Find the crate’s velocity and acceleration when x = 4.0 m.
<p>ℓ = √(4.0² + 3.0²) = {l4:.1f} m and dℓ/dt = −0.5 m/s. Velocity: ẋ = (ℓ/x)(dℓ/dt) = (5.0/4.0)(−0.5) = <b>{xd:.3f} m/s</b>, toward the post and faster than the cable. Acceleration: ẍ = ((dℓ/dt)² − ẋ²)/x = ({ld ** 2:.2f} − {xd ** 2:.4f})/4.0 = <b>{xdd:.4f} m/s²</b>. Both are negative, so the crate is speeding up toward the post. By the time x = 1.0 m the ratio ℓ/x is √10 and the crate moves at {abs(xd_at1):.2f} m/s.</p></div>
<div class="lb-ex"><b>Example 5 · Block and tackle</b>A block and tackle has four strands supporting the lower (moving) block, and a worker pulls the free end down at 1.2 m/s. How fast does the load rise, and how many degrees of freedom does the system have?
<p>With y the depth of the lower block below the fixed upper block and s the length of the free end, L = 4y + s + const, so 4ẏ = −ṡ. Pulling the free end down lengthens it at ṡ = 1.2 m/s, so ẏ = −0.3 m/s: the load rises at <b>0.30 m/s</b>, a quarter of the hand speed. Two coordinates, one cable: <b>one degree of freedom</b>.</p></div>

<h4>8. Check yourself</h4>
<ul>
<li>In Figure 1, if B is pulled down 0.5 m, how far and which way does A move?</li>
<li>Why does it not matter how big the pulleys are, as long as they turn freely and the cable does not slip?</li>
<li>A system has three blocks and two cables. How many velocities must be given to find the rest?</li>
<li>In Figure 4, what is ẋ when x = 0? What does that tell you about pulling a crate right up to the post?</li>
<li>Write the constraint for a rope from a fixed point at height h above the floor to a block at horizontal distance x, with the free end pulled horizontally.</li>
</ul>

<h4>Summary</h4>
<p>Connected bodies share one constraint per inextensible cable. Measure each position from a fixed datum, write the cable length as the sum of its changing segments, and set the derivatives to zero: dL/dt = 0 gives the velocity relation, d²L/dt² = 0 the acceleration relation. Each strand supporting a moving pulley contributes once, so n strands make the free end move n times as fast as the pulley. Degrees of freedom = coordinates − independent constraints. When a cable runs at an angle, the constraint is nonlinear (ℓ² = x² + h²); the speed ratio depends on position, and the acceleration needs the product rule. These relations are the extra equations that make kinetics problems with pulleys solvable.</p>
'''
finish('dycon', html)
