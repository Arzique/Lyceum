# builds circ.html: the long chapter notes for Newton, uniform circular motion. Run from this folder.
import math, re
from figs import *

D = math.radians
SKY, AMB, PINK, TEAL = '#38bdf8', '#f59e0b', '#f472b6', '#2dd4bf'
g = 9.8

def col(x1, y1, x2, y2, color, w=2.2, dash=None):
    d = ' stroke-dasharray="%s"' % dash if dash else ''
    return '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%.1f"%s/>' % (x1, y1, x2, y2, color, w, d)

def carrow(x1, y1, x2, y2, color, w=2.2, size=7):
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - size * math.cos(a - 0.45), y2 - size * math.sin(a - 0.45))
    p2 = (x2 - size * math.cos(a + 0.45), y2 - size * math.sin(a + 0.45))
    return col(x1, y1, x2, y2, color, w) + '<polygon fill="%s" points="%.1f,%.1f %.1f,%.1f %.1f,%.1f"/>' % (color, x2, y2, p1[0], p1[1], p2[0], p2[1])

def ct(x, y, s, color, anchor='start', size=13, bold=True):
    a = ' text-anchor="%s"' % anchor if anchor != 'start' else ''
    w = ' font-weight="700"' if bold else ''
    return '<text x="%.1f" y="%.1f" style="fill:%s;font-size:%spx"%s%s>%s</text>' % (x, y, color, size, a, w, s)

# ---------- Figure 1: velocity turns, acceleration points in ----------
cx, cy, R = 160, 160, 90
b = '<circle cx="%d" cy="%d" r="%d" fill="none" stroke="#64748b" stroke-width="1.2" stroke-dasharray="4 4"/>' % (cx, cy, R)
b += circle(cx, cy, 3, 'dt') + t(cx + 6, cy + 14, 'centre', 'sm')
for ang in (60, 120):
    a = D(ang)
    P = (cx + R * math.cos(a), cy - R * math.sin(a))
    tx_, ty_ = -math.sin(a), -math.cos(a)        # counter-clockwise tangent on screen
    b += circle(P[0], P[1], 5, 'dt') + carrow(P[0], P[1], P[0] + 55 * tx_, P[1] + 55 * ty_, TEAL)
    b += carrow(P[0], P[1], P[0] + 0.45 * (cx - P[0]), P[1] + 0.45 * (cy - P[1]), AMB)
b += ct(cx + R * math.cos(D(60)) - 10, cy - R * math.sin(D(60)) - 36, 'v₁', TEAL, 'start') + ct(cx + R * math.cos(D(120)) - 54, cy - R * math.sin(D(120)) + 36, 'v₂', TEAL, 'start')
b += ct(cx + 40, cy - 50, 'a', AMB)
# delta v triangle
O = (430, 190)
a1, a2 = D(60), D(120)
v1 = (-math.sin(a1) * 90, -math.cos(a1) * 90)
v2 = (-math.sin(a2) * 90, -math.cos(a2) * 90)
b += carrow(O[0], O[1], O[0] + v1[0], O[1] + v1[1], TEAL) + ct(O[0] + v1[0] / 2 + 10, O[1] + v1[1] / 2 + 14, 'v₁', TEAL)
b += carrow(O[0], O[1], O[0] + v2[0], O[1] + v2[1], TEAL) + ct(O[0] + v2[0] / 2 + 12, O[1] + v2[1] / 2 + 2, 'v₂', TEAL)
b += carrow(O[0] + v1[0], O[1] + v1[1], O[0] + v2[0], O[1] + v2[1], PINK) + ct(O[0] + v1[0] - 10, O[1] + (v1[1] + v2[1]) / 2 + 5, 'Δv', PINK, 'end')
b += t(380, 236, 'Δv = v₂ − v₁ points toward the centre', 'sm')
b += t(380, 40, 'same speed, new direction', 'ti')
fig1 = fig(1, svg(640, 270, 'Velocity vectors at two points of a circle and the change in velocity, which points toward the centre', b),
           'At constant speed the velocity (teal) keeps its length but turns. Placing v₁ and v₂ tail to tail shows that the change Δv points toward the centre of the circle. In the limit of a short time interval this gives an acceleration a = v²/r aimed at the centre (amber).')

# ---------- Figure 2: flat curve and banked curve FBDs ----------
b = t(20, 26, 'Flat curve (seen from behind the car)', 'ti')
b += line(30, 190, 290, 190, 'ax') + rect(120, 140, 80, 50, 'body', 6)
b += carrow(160, 165, 160, 245, SKY) + ct(168, 238, 'W = mg', SKY, 'start', 12)
b += carrow(160, 165, 160, 95, TEAL) + ct(168, 102, 'N', TEAL, 'start', 12)
b += carrow(150, 194, 70, 194, AMB) + ct(70, 214, 'friction f', AMB, 'start', 12)
b += t(30, 60, '← centre of the curve', 'sm')
b += t(30, 260, 'f = mv²/r, needs μs ≥ v²/(rg)', 'sm')
# banked
th = D(28)
b += t(350, 26, 'Banked curve, no friction', 'ti')
bx, by = 420, 230
b += polygon([(bx - 60, by), (bx + 220, by), (bx + 220, by - 280 * math.tan(th))], 'fl')
b += col(bx - 60, by, bx + 220, by - 280 * math.tan(th), '#94a3b8', 1.5)
C = (bx + 100, by - 160 * math.tan(th) - 14)
b += circle(C[0], C[1], 7, 'dt')
nx, ny = -math.sin(th), -math.cos(th)
b += carrow(C[0], C[1], C[0] + 85 * nx, C[1] + 85 * ny, TEAL) + ct(C[0] + 85 * nx - 6, C[1] + 85 * ny + 4, 'N', TEAL, 'end', 12)
b += carrow(C[0], C[1], C[0], C[1] + 70, SKY) + ct(C[0] + 8, C[1] + 66, 'mg', SKY, 'start', 12)
b += col(C[0] + 85 * nx, C[1] + 85 * ny, C[0] + 85 * nx, C[1], '#94a3b8', 1.2, '4 3') + col(C[0], C[1], C[0] + 85 * nx, C[1], '#94a3b8', 1.2, '4 3')
b += ct(C[0] + 42 * nx, C[1] + 16, 'N sin θ', '#94a3b8', 'middle', 11, False) + ct(C[0] + 85 * nx - 6, C[1] - 30, 'N cos θ', '#94a3b8', 'end', 11, False)
b += t(bx + 150, by - 12, 'θ', 'ti')
b += t(350, 256, 'N cos θ = mg, N sin θ = mv²/r ⇒ tan θ = v²/(rg)', 'sm')
fig2 = fig(2, svg(660, 270, 'Free-body diagrams for a car on a flat curve, where friction points to the centre, and on a frictionless banked curve, where the normal force tilts toward the centre', b),
           'Two ways to supply the inward force. On a flat road it must come from friction between tyres and road. On a banked road the normal force leans toward the centre; at the design speed its horizontal part alone is enough and no friction is needed. In both diagrams the centre of the curve is to the left.')

# ---------- Figure 3: conical pendulum ----------
b = t(20, 26, 'Conical pendulum', 'ti')
P0 = (200, 50); L = 170; th = D(30)
B = (P0[0] + L * math.sin(th), P0[1] + L * math.cos(th))
b += line(P0[0] - 40, P0[1], P0[0] + 40, P0[1], 'ax') + col(P0[0], P0[1], B[0], B[1], '#cbd5e1', 1.6)
b += col(P0[0], P0[1], P0[0], B[1], '#64748b', 1.2, '4 4')
b += '<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="16" fill="none" stroke="#64748b" stroke-dasharray="4 4"/>' % (P0[0], B[1], B[0] - P0[0])
b += circle(B[0], B[1], 9, 'dt')
b += carrow(B[0], B[1], B[0] - 0.55 * (B[0] - P0[0]), B[1] - 0.55 * (B[1] - P0[1]), TEAL) + ct(B[0] - 34, B[1] - 74, 'T', TEAL, 'end', 12)
b += carrow(B[0], B[1], B[0], B[1] + 60, SKY) + ct(B[0] + 8, B[1] + 56, 'mg', SKY, 'start', 12)
b += carrow(B[0] + 14, B[1] - 26, B[0] - 40, B[1] - 26, AMB) + ct(B[0] + 18, B[1] - 22, 'a = v²/r', AMB, 'start', 12)
b += t(P0[0] + 8, P0[1] + 40, 'θ', 'ti') + t((P0[0] + B[0]) / 2 - 4, B[1] + 30, 'r = L sin θ', 'sm', 'middle')
b += t(380, 80, 'vertical:  T cos θ = mg', '') + t(380, 104, 'radial:  T sin θ = mv²/r', '') + t(380, 132, 'divide:  tan θ = v²/(rg)', 'ti')
b += t(380, 162, 'Same equation as the banked curve:', 'sm') + t(380, 178, 'a force at angle θ from vertical whose', 'sm') + t(380, 194, 'vertical part holds up the weight.', 'sm')
fig3 = fig(3, svg(640, 290, 'A conical pendulum: a ball on a string moving in a horizontal circle, with tension and weight', b),
           'A conical pendulum. The ball moves in a horizontal circle of radius r = L sin θ. Only two forces act: tension along the string and weight. The vertical part of the tension balances the weight; the horizontal part points to the centre and provides mv²/r.')

# ---------- Figure 4: vertical loop top and bottom ----------
cx, cy, R = 170, 145, 95
b = t(20, 26, 'Vertical circle: forces at the top and bottom', 'ti')
b += '<circle cx="%d" cy="%d" r="%d" fill="none" stroke="#64748b" stroke-width="1.5"/>' % (cx, cy, R)
b += circle(cx, cy, 3, 'dt')
T_ = (cx, cy - R); Bm = (cx, cy + R)
b += circle(T_[0], T_[1] + 10, 8, 'dt') + circle(Bm[0], Bm[1] - 10, 8, 'dt')
b += carrow(T_[0] - 14, T_[1] + 10, T_[0] - 14, T_[1] + 70, SKY) + ct(T_[0] - 22, T_[1] + 62, 'mg', SKY, 'end', 12)
b += carrow(T_[0] + 14, T_[1] + 10, T_[0] + 14, T_[1] + 60, TEAL) + ct(T_[0] + 22, T_[1] + 56, 'N', TEAL, 'start', 12)
b += carrow(Bm[0] + 14, Bm[1] - 10, Bm[0] + 14, Bm[1] - 90, TEAL) + ct(Bm[0] + 22, Bm[1] - 76, 'N', TEAL, 'start', 12)
b += carrow(Bm[0] - 14, Bm[1] - 10, Bm[0] - 14, Bm[1] + 30, SKY) + ct(Bm[0] - 22, Bm[1] + 26, 'mg', SKY, 'end', 12)
b += t(cx + 22, cy - R - 4, 'top: both forces point down (toward centre)', 'sm')
b += t(cx + 22, cy + R + 22, 'bottom: N up, mg down', 'sm')
b += t(330, 80, 'Top:  N + mg = mv²/r', 'ti') + t(330, 100, 'N = m(v²/r − g); N ≥ 0 needs v ≥ √(gr)', 'sm')
b += t(330, 140, 'Bottom:  N − mg = mv²/r', 'ti') + t(330, 160, 'N = m(g + v²/r): you feel heavier', 'sm')
b += t(330, 200, 'Take "toward the centre" as positive', 'sm') + t(330, 216, 'at each point and add the real forces.', 'sm')
fig4 = fig(4, svg(660, 270, 'A rider at the top and bottom of a vertical loop, with weight and normal force at each point', b),
           'A rider in a vertical loop (seat or track on the outside of the circle at the top, underneath at the bottom). At the top both weight and the normal force point down toward the centre; at the bottom the normal force points up toward the centre and the weight points away.')

html = '''<h4>What this chapter is for</h4>
<p>Cars round bends, satellites orbit, washing machines spin, and a ball on a string whirls round your hand. In each case something moves on a circle, and to keep it there a force has to pull it toward the centre. This chapter is about that pull. It joins the kinematics of the earlier chapters (velocity and acceleration as vectors) to Newton's second law, and it is the first place where an object moving at <i>constant speed</i> is nonetheless accelerating. Once that idea is clear, everything from banked roads to roller-coaster loops becomes an ordinary ΣF = ma problem.</p>
<p>By the end you should be able to: describe uniform circular motion with speed, period, frequency and angular speed; explain why the acceleration points to the centre and find its size; apply Newton's second law along the radius to flat curves, banked curves, conical pendulums and vertical circles; and avoid the most common mistake in the topic, the imaginary "centripetal force".</p>

<h4>1. Describing motion on a circle</h4>
<p>An object in <b>uniform circular motion</b> moves round a circle of radius r at constant speed v. Several quantities describe how fast it goes round:</p>
<ul>
<li>The <b>period</b> T is the time for one revolution. In that time the object travels one circumference, so v = 2πr/T.</li>
<li>The <b>frequency</b> f = 1/T is the number of revolutions per second (unit hertz, Hz). Machines are often rated in revolutions per minute: divide rpm by 60 to get Hz.</li>
<li>The <b>angular speed</b> ω is the rate at which the angle swept out from the centre grows, in radians per second: ω = 2π/T = 2πf. The speed is then v = ωr. To convert rpm to rad/s, multiply by 2π/60.</li>
</ul>
<p>Every point on a spinning wheel has the same ω, but points farther out move faster, because v = ωr. The tip of a long fan blade can be moving at highway speed while the hub barely moves.</p>

<h4>2. Why there is an acceleration, and which way it points</h4>
<p>Acceleration is the rate of change of <i>velocity</i>, and velocity is a vector: it has a direction as well as a size. On a circle the speed is constant but the direction keeps changing, always along the tangent. So the velocity changes, and the object accelerates.</p>
<p>To see which way, take two nearby points on the circle (Figure 1). The velocities v₁ and v₂ have the same length but point in slightly different directions. Put them tail to tail; the arrow from the tip of v₁ to the tip of v₂ is the change Δv. It points roughly toward the centre of the circle, and as the two points are taken closer together it points exactly at the centre.</p>
''' + fig1 + '''
<p>The size follows from similar triangles. The triangle formed by the two radii and the chord is similar to the triangle formed by v₁, v₂ and Δv, because each velocity is perpendicular to its radius. So |Δv|/v = (chord)/r ≈ vΔt/r, giving |Δv|/Δt = v²/r. The result is the <b>centripetal</b> (centre-seeking) acceleration:</p>
<div class="lb-eq">a<sub>c</sub> = v²/r = ω²r &nbsp;&nbsp;&nbsp;&nbsp; directed toward the centre</div>
<p>Two things to notice. Doubling the speed on the same circle quadruples the acceleration, which is why a curve that is comfortable at 50 km/h can be dangerous at 100 km/h. And a tighter circle at the same speed needs more acceleration, which is why sharp bends have lower speed limits. If the speed is also changing, there is an extra tangential part of the acceleration along the velocity, but the inward part is still v²/r.</p>

<h4>3. Dynamics: the inward force</h4>
<p>Newton's second law says the net force has the same direction as the acceleration. For uniform circular motion the acceleration points to the centre, so the net force must too, with size</p>
<div class="lb-eq">ΣF<sub>radial</sub> = m v²/r</div>
<p>This is the key point of the chapter: <b>"centripetal force" is not a new kind of force</b>. It is the name for whatever real forces add up to point at the centre. On a car rounding a flat bend it is friction from the road. For a ball on a string it is tension. For the Moon it is gravity. For a rider in a loop it is the normal force plus gravity. When you draw a free-body diagram you draw only the real forces (weight, normal, tension, friction); you never add an extra arrow labelled "centripetal". Then you set the sum of their components toward the centre equal to mv²/r.</p>
<p>A useful routine:</p>
<ol>
<li>Find the circle: where is its centre and what is its radius? (For a car on a curve it is horizontal, even if the road is banked.)</li>
<li>Draw the free-body diagram with real forces only.</li>
<li>Choose one axis pointing toward the centre and one perpendicular to it (usually vertical).</li>
<li>Write ΣF<sub>toward centre</sub> = mv²/r and ΣF<sub>perpendicular</sub> = 0 (or ma if the object also moves that way).</li>
<li>Solve, and check units and limits: does the answer behave sensibly if v → 0 or r → ∞?</li>
</ol>

<h4>4. Flat and banked curves</h4>
<p>On a <b>flat</b> curve the only horizontal force on the car is static friction from the road, pointing toward the centre (Figure 2, left). The vertical forces balance, so N = mg. The friction needed is f = mv²/r, and since static friction can be at most μ<sub>s</sub>N = μ<sub>s</sub>mg, the car holds the road only if</p>
<div class="lb-eq">v²/r ≤ μ<sub>s</sub> g &nbsp;&nbsp;⇒&nbsp;&nbsp; v<sub>max</sub> = √(μ<sub>s</sub> g r)</div>
<p>The mass cancels: a heavy truck and a light car on the same tyres and road have the same maximum speed. On ice, μ<sub>s</sub> falls sharply and so does v<sub>max</sub>.</p>
<p>Engineers <b>bank</b> curves so that cars do not depend on friction (Figure 2, right). On a road tilted at angle θ, the normal force is perpendicular to the road surface, so it tilts toward the centre. Its vertical part supports the car and its horizontal part pushes it round:</p>
<div class="lb-eq">N cos θ = mg, &nbsp;&nbsp; N sin θ = mv²/r &nbsp;&nbsp;⇒&nbsp;&nbsp; tan θ = v²/(r g)</div>
''' + fig2 + '''
<p>This gives the <b>design speed</b> of a banked curve, at which no friction is needed at all. Slower than that, the car would slide down the bank without friction, so friction acts up the slope; faster, it would slide up, so friction acts down the slope. Racing tracks bank very steeply so that cars can take bends at high speed. An aircraft turns the same way: it banks so that part of the lift points toward the centre of the turn, and the same equation tan θ = v²/(rg) gives the bank angle.</p>

<h4>5. The conical pendulum</h4>
<p>A ball on a string that sweeps out a horizontal circle, with the string tracing a cone, is a <b>conical pendulum</b> (Figure 3). The tension acts along the string, at angle θ from vertical. Its vertical part balances the weight and its horizontal part points to the centre of the circle, which has radius r = L sin θ. Dividing the two equations removes the tension and gives tan θ = v²/(rg), the same relation as for a banked curve. That is not a coincidence: in both cases one force, tilted at θ from vertical, has to hold the object up and also pull it round.</p>
''' + fig3 + '''

<h4>6. Vertical circles</h4>
<p>In a vertical circle, gravity sometimes points toward the centre and sometimes away, so the other forces must change round the loop. (The speed also changes, because gravity does work, so this is not strictly uniform circular motion; at each instant, though, the inward part of the acceleration is still v²/r.) Look at the top and the bottom, where gravity is purely radial (Figure 4).</p>
<ul>
<li><b>At the bottom</b> the centre is above. The normal force N points up (toward the centre) and the weight points down: N − mg = mv²/r, so N = m(g + v²/r). The seat pushes harder than your weight; you feel heavy.</li>
<li><b>At the top</b> (riding on the inside of the loop) the centre is below. Both N and mg point down: N + mg = mv²/r, so N = m(v²/r − g). You feel light, and if v²/r = g you feel weightless.</li>
</ul>
''' + fig4 + '''
<p>The normal force cannot be negative: a track can push but not pull. So at the top N ≥ 0 requires v ≥ √(gr). Below that speed the rider leaves the track and falls inward. The same condition tells you the slowest a bucket of water can swing in a vertical circle without spilling: at the top, gravity alone must not exceed what is needed for the circle.</p>

<h4>7. A word on "centrifugal force"</h4>
<p>In a car turning left you feel thrown to the right, toward the door. There is no outward force acting on you. Your body tends to keep moving in a straight line (Newton's first law), and the car turns underneath you until the door pushes you inward. Seen from the road, the only horizontal force on you is that inward push. The "centrifugal force" is a way of describing the motion from inside the rotating car, a non-inertial frame; in this course we always work from the ground, where it does not appear.</p>

<h4>8. Common mistakes</h4>
<ul>
<li>Drawing a "centripetal force" as an extra arrow on the free-body diagram, in addition to the real forces. The real forces <i>are</i> the centripetal force.</li>
<li>Pointing the acceleration along the velocity, or outward. In uniform circular motion it points to the centre.</li>
<li>Leaving rpm in the formulas. Convert to rad/s (× 2π/60) or to m/s first.</li>
<li>On a banked curve, resolving weight along the slope as on an inclined plane. The acceleration is horizontal, not along the slope, so use horizontal and vertical axes.</li>
<li>Taking the radius of a conical pendulum as the string length L instead of L sin θ.</li>
<li>At the top of a loop, writing N − mg = mv²/r out of habit. Decide which way each force points relative to the centre at that position.</li>
</ul>

<h4>9. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · A fan blade</b>A fan spins at 1200 rpm. Find the speed and acceleration of a point 25 cm from the axis.
<p>ω = 1200 × 2π/60 = <b>126 rad/s</b>. v = ωr = 126 × 0.25 = <b>31.4 m/s</b> (about 113 km/h). a = ω²r = 126² × 0.25 = <b>3.95 × 10³ m/s²</b>, about 400 times g, directed toward the axis. This is why a loose blade fragment flies off so violently: the force that held it in a circle was enormous.</p></div>
<div class="lb-ex"><b>Example 2 · Fastest speed on a flat curve</b>A 1500 kg car rounds a flat curve of radius 80 m. The coefficient of static friction is 0.60. What is the highest speed it can take without skidding?
<p>Friction supplies the inward force: μ<sub>s</sub>mg ≥ mv²/r, so v<sub>max</sub> = √(μ<sub>s</sub>gr) = √(0.60 × 9.8 × 80) = <b>21.7 m/s</b> (78 km/h). The mass was not needed. At that speed the friction force is μ<sub>s</sub>mg = 0.60 × 1500 × 9.8 = 8.8 kN.</p></div>
<div class="lb-ex"><b>Example 3 · Design of a banked curve</b>A highway curve of radius 120 m is to be banked so that cars at 25 m/s (90 km/h) need no friction. Find the bank angle.
<p>tan θ = v²/(rg) = 25²/(120 × 9.8) = 0.531, so θ = <b>28.0°</b>. A car going slower than 25 m/s on this curve relies on friction up the slope to keep from sliding down; one going faster relies on friction down the slope.</p></div>
<div class="lb-ex"><b>Example 4 · Conical pendulum</b>A 0.20 kg ball on a 1.0 m string moves in a horizontal circle with the string at 30° to the vertical. Find the speed, the period and the tension.
<p>r = L sin θ = 1.0 × sin 30° = 0.50 m. From tan θ = v²/(rg): v = √(rg tan θ) = √(0.50 × 9.8 × 0.577) = <b>1.68 m/s</b>. Period T = 2πr/v = 2π(0.50)/1.68 = <b>1.87 s</b>. Tension from the vertical equation: T<sub>s</sub> = mg/cos θ = (0.20)(9.8)/cos 30° = <b>2.26 N</b>, a little more than the ball's weight.</p></div>
<div class="lb-ex"><b>Example 5 · A roller-coaster loop</b>A 60 kg rider goes through a vertical loop of radius 10 m. At the top her speed is 14 m/s; at the bottom it is 20 m/s. Find the normal force from the seat at each point, and the slowest safe speed at the top.
<p>Top (centre below, both forces down): N + mg = mv²/r, so N = 60(14²/10 − 9.8) = 60(19.6 − 9.8) = <b>588 N</b>, exactly her weight: she feels normal, though upside down. Bottom (centre above): N − mg = mv²/r, so N = 60(9.8 + 20²/10) = 60(49.8) = <b>2990 N</b>, about 5.1 times her weight. Slowest safe speed at the top: N = 0 gives v = √(gr) = √(9.8 × 10) = <b>9.9 m/s</b>.</p></div>

<h4>10. Check yourself</h4>
<ul>
<li>A car goes round a roundabout at a steady 30 km/h. Is it accelerating? Which way?</li>
<li>If you double the speed on a flat curve, by what factor must the friction force grow?</li>
<li>Why does a banked curve have a single design speed, while a flat curve has a maximum speed?</li>
<li>A satellite orbits in a circle at constant speed. What real force provides its centripetal acceleration, and does that force do any work?</li>
<li>At the top of a vertical loop, can the normal force be smaller than the rider's weight? Larger? Explain each with the equation.</li>
</ul>

<h4>Summary</h4>
<p>Uniform circular motion: constant speed v on a circle of radius r, with v = 2πr/T = ωr and ω = 2πf. The velocity turns, so there is an acceleration a = v²/r = ω²r pointing to the centre. Newton's second law along the radius requires a net inward force mv²/r, supplied by real forces: friction on a flat curve (v<sub>max</sub> = √(μ<sub>s</sub>gr)), the tilted normal force on a banked curve (tan θ = v²/rg at the design speed), tension in a conical pendulum (also tan θ = v²/rg), and normal force plus gravity in a vertical loop (N = m(v²/r − g) at the top, so v ≥ √(gr)). Never add a separate "centripetal force" to a free-body diagram.</p>
'''

open('circ.html', 'w', encoding='utf-8').write(html)
print('circ.html', len(re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', html, flags=re.S).split()), 'words (rough)')
