# builds dycurv.html: full chapter notes for Varignon Dynamics, Art. 3/5 (Newton's second law for curvilinear motion). Run from this folder.
import math
from figs import *

g = 9.81
# ---------- Figure 1: car on a flat curve, top view ----------
b = t(20, 26, 'A car on a flat curve (top view)', 'ti')
C = (110, 250); R = 200
b += arcp(C[0], C[1], R - 20, 0, 90, 'ax') + arcp(C[0], C[1], R + 20, 0, 90, 'ax')
b += arcp(C[0], C[1], R, 5, 85, 'gr')
b += circle(C[0], C[1], 4, 'dt2') + t(C[0] + 6, C[1] + 16, 'center of curvature', 'sm')
a = math.radians(45); P = (C[0] + R * math.cos(a), C[1] - R * math.sin(a))
# car body rotated
car = [(-13, -26), (13, -26), (13, 26), (-13, 26)]
rot = lambda x, y: (P[0] + x * math.cos(a + math.pi / 2) + y * math.cos(a), P[1] - x * math.sin(a + math.pi / 2) - y * math.sin(a))
b += polygon([rot(*q) for q in car], 'body')
tx, ty = -math.sin(a), -math.cos(a)  # tangent (direction of travel, counter-clockwise) on screen
b += carrow(P[0] + 30 * tx, P[1] + 30 * ty, P[0] + 90 * tx, P[1] + 90 * ty, '#94a3b8', 1.4) + ct(P[0] + 92 * tx - 4, P[1] + 92 * ty, 'v (t)', '#94a3b8', 'end', 11)
nx, ny = (C[0] - P[0]) / R, (C[1] - P[1]) / R
b += carrow(P[0], P[1], P[0] + 80 * nx, P[1] + 80 * ny, PINK) + ct(P[0] + 60 * nx + 10, P[1] + 60 * ny + 14, 'F_n (friction)', PINK, 'start', 11)
b += col(C[0], C[1], P[0], P[1], '#64748b', 1, '4 4') + ct((C[0] + P[0]) / 2 - 14, (C[1] + P[1]) / 2 - 4, 'ρ', '#94a3b8', 'end', 13)
b += t(380, 90, 'Seen from above, the only horizontal', 'sm') + t(380, 105, 'force is friction from the road.', 'sm')
b += t(380, 135, 'ΣF_n = mv²/ρ:  F = mv²/ρ', 'ti') + t(380, 157, 'ΣF_y = 0:  N = mg', 'ti')
b += t(380, 185, 'Grip runs out when F = μₛN:', 'sm') + t(380, 207, 'v_max = √(μₛgρ)', 'ti')
fig1 = fig(1, svg(680, 270, 'Top view of a car rounding a flat curve, with the friction force from the road pointing toward the center of curvature', b),
           'On a flat curve the road must push the car sideways toward the center of curvature; only friction can do that. The required force grows with v², so there is a top speed beyond which static friction cannot supply it and the car slides outward along a straighter path.')

# ---------- Figure 2: banked curve ----------
b = t(20, 26, 'A banked curve (cross-section)', 'ti')
th = math.radians(18)
O = (90, 220); L = 300
Top = (O[0] + L * math.cos(th), O[1] - L * math.sin(th))
b += polygon([O, (Top[0], O[1]), Top], 'fl') + line(O[0], O[1], Top[0], Top[1], 'ax') + line(O[0], O[1], Top[0], O[1], 'ax')
b += arcp(O[0], O[1], 44, 0, 18) + t(O[0] + 50, O[1] - 4, 'θ', 'sm')
s0 = 170; ux, uy = math.cos(th), -math.sin(th); nn = (-math.sin(th), -math.cos(th))
Q = lambda u, v: (O[0] + (s0 + u) * ux + v * nn[0], O[1] + (s0 + u) * uy + v * nn[1])
b += polygon([Q(-24, 0), Q(24, 0), Q(24, 30), Q(-24, 30)], 'body')
c = Q(0, 15)
b += carrow(c[0], c[1], c[0], c[1] + 70, SKY) + ct(c[0] + 6, c[1] + 76, 'mg', SKY, 'start', 12, True)
n0, n1 = Q(0, 30), Q(0, 110)
b += carrow(Q(0, 0)[0], Q(0, 0)[1], n1[0], n1[1], TEAL) + ct(n1[0] - 6, n1[1] + 4, 'N', TEAL, 'end', 12, True)
b += carrow(c[0] - 60, c[1] - 55, c[0] - 150, c[1] - 55, VIO) + ct(c[0] - 150, c[1] - 63, 'a_n = v²/ρ', VIO, 'start', 11)
b += t(430, 80, 'No friction needed when', 'sm')
b += t(430, 102, 'N sin θ = mv²/ρ', 'ti') + t(430, 124, 'N cos θ = mg', 'ti') + t(430, 150, 'tan θ = v²/(gρ)', 'ti')
b += t(430, 180, 'Faster: friction acts down the slope.', 'sm') + t(430, 196, 'Slower: friction acts up the slope.', 'sm')
fig2 = fig(2, svg(680, 260, 'Cross-section of a car on a road banked at angle theta, with weight, normal force and the horizontal centripetal acceleration', b),
           'The acceleration toward the center of the curve is horizontal, not along the slope. Tilting the road tilts the normal force so that its horizontal part can supply mv²/ρ. At one speed, the design speed, no friction is needed at all.')

# ---------- Figure 3: loop ----------
b = t(20, 26, 'A cart in a vertical loop: top and bottom', 'ti')
C3 = (200, 150); r3 = 90
b += circle(C3[0], C3[1], r3, 'gr') + '<circle cx="%d" cy="%d" r="%d" fill="none" stroke="#64748b" stroke-width="2"/>' % (C3[0], C3[1], r3)
b += circle(C3[0], C3[1], 3, 'dt2')
top = (C3[0], C3[1] - r3 + 12); bot = (C3[0], C3[1] + r3 - 12)
b += rect(top[0] - 14, top[1] - 8, 28, 16, 'body', 3) + rect(bot[0] - 14, bot[1] - 8, 28, 16, 'body', 3)
b += carrow(top[0] - 6, top[1], top[0] - 6, top[1] + 44, SKY) + ct(top[0] - 12, top[1] + 40, 'mg', SKY, 'end', 11)
b += carrow(top[0] + 6, top[1] - 8, top[0] + 6, top[1] + 40, TEAL) + ct(top[0] + 12, top[1] + 30, 'N (track pushes down)', TEAL, 'start', 11)
b += carrow(bot[0] - 6, bot[1], bot[0] - 6, bot[1] + 46, SKY) + ct(bot[0] - 12, bot[1] + 42, 'mg', SKY, 'end', 11)
b += carrow(bot[0] + 6, bot[1] + 10, bot[0] + 6, bot[1] - 40, TEAL) + ct(bot[0] + 12, bot[1] - 30, 'N (track pushes up)', TEAL, 'start', 11)
b += t(380, 70, 'Top (n points down):', 'sm') + t(380, 92, 'N + mg = mv²/r', 'ti')
b += t(380, 116, 'Stays on the track only if N ≥ 0:', 'sm') + t(380, 138, 'v_top ≥ √(gr)', 'ti')
b += t(380, 176, 'Bottom (n points up):', 'sm') + t(380, 198, 'N − mg = mv²/r', 'ti') + t(380, 220, 'riders feel heavier', 'sm')
fig3 = fig(3, svg(680, 262, 'A cart on the inside of a vertical circular loop, with the forces at the top and the bottom', b),
           'At the top both the weight and the track force point toward the center; at the bottom the track must push up hard enough to overcome the weight and still supply mv²/r. The slowest speed at the top is the one at which the track force just drops to zero and gravity alone does the turning.')

# ---------- Figure 4: collar on a rotating rod (polar) ----------
b = t(20, 26, 'A collar on a rotating rod: polar components', 'ti')
O4 = (140, 200); ang = math.radians(30); rr = 200
E = (O4[0] + 260 * math.cos(ang), O4[1] - 260 * math.sin(ang))
b += circle(O4[0], O4[1], 6, 'body') + line(O4[0], O4[1], E[0], E[1], 'c2')
b += arcp(O4[0], O4[1], 60, 0, 30) + line(O4[0], O4[1], O4[0] + 90, O4[1], 'ax', '3 3') + t(O4[0] + 66, O4[1] - 10, 'θ', 'sm')
b += '<path d="M%.1f,%.1f A40,40 0 0 0 %.1f,%.1f" fill="none" stroke="#a78bfa" stroke-width="1.8"/>' % (O4[0] + 40 * math.cos(math.radians(50)), O4[1] - 40 * math.sin(math.radians(50)), O4[0] + 40 * math.cos(math.radians(110)), O4[1] - 40 * math.sin(math.radians(110)))
b += ct(O4[0] - 6, O4[1] - 46, 'ω', VIO, 'end', 11)
P4 = (O4[0] + rr * math.cos(ang), O4[1] - rr * math.sin(ang))
er = (math.cos(ang), -math.sin(ang)); et = (-math.sin(ang), -math.cos(ang))
cpts = [(P4[0] + dx * er[0] + dy * et[0], P4[1] + dx * er[1] + dy * et[1]) for dx, dy in ((-14, -9), (14, -9), (14, 9), (-14, 9))]
b += polygon(cpts, 'body')
b += carrow(P4[0] + 10 * et[0], P4[1] + 10 * et[1], P4[0] + 70 * et[0], P4[1] + 70 * et[1], PINK) + ct(P4[0] + 70 * et[0] + 10, P4[1] + 70 * et[1] + 6, 'F_θ (rod pushes the collar)', PINK, 'start', 11)
b += carrow(P4[0] + 18 * er[0], P4[1] + 18 * er[1] + 24, P4[0] + 70 * er[0], P4[1] + 70 * er[1] + 24, '#94a3b8', 1.4) + ct(P4[0] + 74 * er[0], P4[1] + 74 * er[1] + 30, 'e_r', '#94a3b8', 'start', 11)
b += t(430, 96, 'with ω = dθ/dt, α = dω/dt:', 'sm') + t(430, 120, 'ΣF_r = m(r̈ − rω²)', 'ti') + t(430, 144, 'ΣF_θ = m(rα + 2ṙω)', 'ti')
b += t(430, 172, 'Smooth rod, horizontal plane:', 'sm') + t(430, 188, 'F_r = 0, so r̈ = rω² (slides out);', 'sm') + t(430, 204, 'the rod must push sideways,', 'sm') + t(430, 220, 'F_θ = 2mṙω at constant ω.', 'sm')
fig4 = fig(4, svg(680, 250, 'A rod pivoted at O rotates in a horizontal plane while a collar slides along it; the rod pushes the collar sideways', b),
           'When the path is described by a rotating line, polar components fit best. A smooth rod cannot pull the collar along its length, so the collar slides outward with r̈ = rθ̇². The rod does push it sideways, and at constant ω that push is exactly what the Coriolis term 2ṙθ̇ requires.')

# ---------- numbers ----------
v1 = math.sqrt(0.7 * g * 80); an1 = 20 ** 2 / 80; at1 = math.sqrt((0.7 * g) ** 2 - an1 ** 2)
th2 = math.radians(15); v2 = math.sqrt(g * 120 * math.tan(th2)); mu2 = 0.30
v2max = math.sqrt(g * 120 * (math.sin(th2) + mu2 * math.cos(th2)) / (math.cos(th2) - mu2 * math.sin(th2)))
N3 = 500 * (12 ** 2 / 10 - g); v3 = math.sqrt(g * 10); N3b = 500 * (g + 18 ** 2 / 10)
th4 = math.radians(30); T4 = 0.5 * g / math.cos(th4); r4 = 1.2 * math.sin(th4); v4 = math.sqrt(g * r4 * math.tan(th4)); P4t = 2 * math.pi * r4 / v4
rdd5 = 0.5 * 9; F5 = 0.4 * 2 * 1.2 * 3

html = f'''<h4>What this module is for</h4>
<p>Most motion is not along a straight line. Cars take curves, aircraft bank, roller-coaster carts loop, satellites orbit, and parts of machines swing on arms and slide in rotating slots. Every one of these needs a force with a component toward the inside of the curve, and the size of that force decides whether the car holds the road or the cart stays on the track. This module applies ΣF = ma to curved paths using the three coordinate systems of Chapter 2: rectangular, normal-tangential and polar.</p>
<p>By the end you should be able to pick the coordinates that suit a problem, write the equations of motion in n-t and r-θ form, and solve the classic cases: flat and banked curves, vertical loops, conical pendulums, and sliders on rotating arms.</p>

<h4>1. The same law in different components</h4>
<p>ΣF = ma is one vector equation. For curvilinear motion you split it along whichever directions make the acceleration easiest to write, using the kinematics of Chapter 2:</p>
<div class="lb-eq">Rectangular: ΣF<sub>x</sub> = mẍ, &nbsp; ΣF<sub>y</sub> = mÿ</div>
<div class="lb-eq">Normal-tangential: ΣF<sub>n</sub> = mv²/ρ, &nbsp; ΣF<sub>t</sub> = m dv/dt</div>
<div class="lb-eq">Polar: ΣF<sub>r</sub> = m(r̈ − rθ̇²), &nbsp; ΣF<sub>θ</sub> = m(rθ̈ + 2ṙθ̇)</div>
<p>Use <b>rectangular</b> components when the forces have fixed directions and x and y are natural, as for projectiles. Use <b>n-t</b> components when the path is known (a road, a track, a circle) and you think in terms of speed. Use <b>polar</b> components when the motion is measured from a fixed point, usually because something rotates about it: an arm, a slot, a radar beam.</p>

<h4>2. Normal and tangential components</h4>
<p>The normal direction n points toward the <b>center of curvature</b> of the path, a distance ρ away. Whatever the speed, a particle on a curved path needs a resultant force component of mv²/ρ toward that center. The tangential equation is separate: the component of force along the path changes the speed. A car can be turning (n) and braking (t) at the same time, and both draw on the same limited friction.</p>
<p>Two physical points matter. First, mv²/ρ is not an extra force; it is the ma side of the equation, so it never goes on the free-body diagram. The “outward pull” a passenger feels is their body’s tendency to keep going straight while the car turns underneath them. Second, ρ is the radius of curvature of the path of the particle itself, measured to the center of curvature, which may change from point to point.</p>
''' + fig1 + f'''
<p>On a <b>flat curve</b> (Figure 1) the only horizontal force is friction, so μ<sub>s</sub>mg ≥ mv²/ρ and the speed limit is v<sub>max</sub> = √(μ<sub>s</sub>gρ). The mass cancels: a truck and a bicycle on the same pavement have the same limit (although tyres differ).</p>

<h4>3. Banked curves</h4>
<p>Tilting the road (Figure 2) lets the normal force help. Resolve along horizontal (toward the center) and vertical, not along the slope, because the acceleration is horizontal. With no friction, N sin θ = mv²/ρ and N cos θ = mg, which give the <b>design speed</b>:</p>
<div class="lb-eq">tan θ = v²/(gρ)</div>
''' + fig2 + f'''
<p>Above the design speed friction must act down the slope to add to the inward force; below it, friction acts up the slope to keep the car from sliding down. Including friction μ<sub>s</sub>, the highest speed before sliding outward is found from ΣF<sub>n</sub> = mv²/ρ and ΣF<sub>y</sub> = 0 with F = μ<sub>s</sub>N down the slope. Aircraft bank for the same reason: the lift is perpendicular to the wings, so tilting the wings tilts the lift and turns the aircraft, with tan θ = v²/(gρ) for a level turn.</p>

<h4>4. Vertical circles</h4>
<p>On a vertical loop the weight has a normal component that changes around the loop, and the speed changes too (energy methods, Art. 3/7, give it). At the top, the track force and the weight both point toward the center: N + mg = mv²/r. The cart stays in contact only while N ≥ 0, so the minimum speed at the top is v = √(gr). At the bottom, N − mg = mv²/r, so the track (and the seat) must push with more than the weight, which is why riders feel pressed down. The same equations describe a car going over a hump (where it can leave the road if v² &gt; gρ) or a dip.</p>
''' + fig3 + f'''

<h4>5. Polar components</h4>
<p>When a particle is guided by something that rotates, such as a collar on a turning arm, a pin in a rotating slot or a satellite tracked from Earth’s center, polar components are the natural choice. The acceleration terms are the ones from Art. 2/6: the radial part r̈ − rθ̇² and the transverse part rθ̈ + 2ṙθ̇. The term 2ṙθ̇ (the Coriolis acceleration) often surprises people: a collar moving outward along a steadily rotating rod still needs a sideways push from the rod, because at larger r the same ω means a larger transverse speed. Figure 4 shows the case of a smooth rod in a horizontal plane: no radial force, so the collar accelerates outward, and the rod pushes it sideways.</p>
''' + fig4 + f'''

<h4>6. A method for curvilinear kinetics</h4>
<ol>
<li>Decide the coordinate system from what is known: path and speed (n-t), a rotating guide (r-θ), fixed directions (x-y).</li>
<li>Draw the FBD with real forces only. Draw the kinetic diagram with the acceleration components in your chosen system; mv²/ρ always points to the center of curvature.</li>
<li>Write the two (or three) scalar equations. Add any condition: “about to slide” (F = μ<sub>s</sub>N), “about to lose contact” (N = 0), “cable slack” (T = 0).</li>
<li>Bring in kinematics for missing terms (ρ from geometry, θ̇ and ṙ from the given motion, v from energy).</li>
<li>Check: does the inward force really point inward? Does the answer scale sensibly with v² and ρ?</li>
</ol>

<h4>7. Common mistakes</h4>
<ul>
<li>Drawing a “centrifugal force” on the FBD. Only real forces go there; mv²/ρ is ma.</li>
<li>Resolving along the slope on a banked curve. The acceleration is horizontal; resolve horizontally and vertically.</li>
<li>Taking N = mg on a banked curve or at the top or bottom of a loop.</li>
<li>Forgetting that turning and braking share the same friction: the total friction force is √(F<sub>n</sub>² + F<sub>t</sub>²) ≤ μ<sub>s</sub>N.</li>
<li>Dropping the 2ṙθ̇ term in polar problems, or using it with the wrong sign when the particle moves inward.</li>
<li>Using the radius of some other circle (the wheel, the rod length) for ρ instead of the radius of curvature of the particle’s path.</li>
</ul>

<h4>8. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · Flat curve, turning and braking</b>A car rounds a flat curve of radius 80 m with μ<sub>s</sub> = 0.70. (a) Find its top speed. (b) At 20 m/s on the same curve, what is the largest braking deceleration possible without sliding?
<p>(a) ΣF<sub>y</sub> = 0 gives N = mg; ΣF<sub>n</sub>: μ<sub>s</sub>mg = mv²/ρ, so v = √(0.70 × 9.81 × 80) = <b>{v1:.1f} m/s</b> ({v1 * 3.6:.0f} km/h). (b) At 20 m/s the turn uses a<sub>n</sub> = 20²/80 = {an1:.2f} m/s². Friction can give at most μ<sub>s</sub>g = {0.7 * g:.2f} m/s² in total, so a<sub>t</sub> ≤ √({0.7 * g:.2f}² − {an1:.2f}²) = <b>{at1:.2f} m/s²</b>. Braking hard in a turn is what makes cars slide.</p></div>
<div class="lb-ex"><b>Example 2 · Banked curve</b>A curve of radius 120 m is banked at 15°. (a) Find the speed at which no friction is needed. (b) With μ<sub>s</sub> = 0.30, find the highest speed before sliding outward.
<p>(a) v = √(gρ tan θ) = √(9.81 × 120 × tan 15°) = <b>{v2:.1f} m/s</b>. (b) Friction F = μ<sub>s</sub>N acts down the slope. Horizontal: N sin θ + μ<sub>s</sub>N cos θ = mv²/ρ. Vertical: N cos θ − μ<sub>s</sub>N sin θ = mg. Dividing: v² = gρ(sin θ + μ<sub>s</sub> cos θ)/(cos θ − μ<sub>s</sub> sin θ), so v = <b>{v2max:.1f} m/s</b> ({v2max * 3.6:.0f} km/h).</p></div>
<div class="lb-ex"><b>Example 3 · Loop</b>A 500 kg cart passes the top of a loop of radius 10 m at 12 m/s. Find the track force, and the minimum speed at the top. At the bottom it moves at 18 m/s; find the track force there.
<p>Top: N + mg = mv²/r gives N = 500(12²/10 − 9.81) = <b>{N3:.0f} N</b>, downward on the cart. Minimum speed (N = 0): v = √(gr) = <b>{v3:.2f} m/s</b>. Bottom: N = m(g + v²/r) = 500(9.81 + 18²/10) = <b>{N3b / 1000:.1f} kN</b>, about {N3b / (500 * g):.1f} times the weight.</p></div>
<div class="lb-ex"><b>Example 4 · Conical pendulum</b>A 0.50 kg ball on a 1.2 m string moves in a horizontal circle with the string at 30° to the vertical. Find the tension, speed and period.
<p>The circle has radius r = 1.2 sin 30° = {r4:.2f} m and the acceleration is horizontal, toward its center. Vertical: T cos 30° = mg, so T = <b>{T4:.2f} N</b>. Horizontal: T sin 30° = mv²/r, so v² = gr tan 30° and v = <b>{v4:.2f} m/s</b>. Period = 2πr/v = <b>{P4t:.2f} s</b>.</p></div>
<div class="lb-ex"><b>Example 5 · Collar on a rotating rod</b>A smooth rod rotates in a horizontal plane at a constant 3.0 rad/s. A 0.40 kg collar slides along it; at r = 0.50 m it moves outward at 1.2 m/s. Find r̈ and the force the rod exerts on the collar.
<p>Radial: no force along a smooth rod, so r̈ − rθ̇² = 0 and r̈ = 0.50(3.0)² = <b>{rdd5:.1f} m/s²</b> outward. Transverse: θ̈ = 0, so F<sub>θ</sub> = m(2ṙθ̇) = 0.40(2)(1.2)(3.0) = <b>{F5:.2f} N</b>, perpendicular to the rod in the direction of rotation. (Vertically the rod also supports the weight.)</p></div>

<h4>9. Check yourself</h4>
<ul>
<li>Why does the maximum speed on a flat curve not depend on the mass of the car?</li>
<li>A bucket of water is swung in a vertical circle of radius 0.9 m. What is the slowest speed at the top for the water to stay in?</li>
<li>On a banked curve, what happens to the friction force as the car slows from above the design speed to below it?</li>
<li>A car goes over a hump of radius 30 m. At what speed does it lose contact at the top?</li>
<li>In Example 5, what force would the rod exert if the collar were held at fixed r by a string? Along which direction?</li>
</ul>

<h4>Summary</h4>
<p>ΣF = ma applies in any components. n-t: ΣF<sub>n</sub> = mv²/ρ toward the center of curvature and ΣF<sub>t</sub> = m dv/dt along the path. Polar: ΣF<sub>r</sub> = m(r̈ − rθ̇²), ΣF<sub>θ</sub> = m(rθ̈ + 2ṙθ̇). Flat curve: v<sub>max</sub> = √(μ<sub>s</sub>gρ); banked with no friction: tan θ = v²/(gρ); top of a loop: v ≥ √(gr); conical pendulum: tan θ = v²/(gr). The inward term mv²/ρ is an acceleration, never a force on the FBD, and turning and braking share the same friction.</p>
'''
finish('dycurv', html)
