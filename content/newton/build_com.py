# builds com.html: the long chapter notes for Newton, center of mass. Run from this folder.
import math
from figsx import *

g = 9.8
D = math.radians


def dpoly(pts, color=AMB):
    return '<polyline points="%s" style="fill:none;stroke:%s;stroke-width:1.8;stroke-dasharray:6 4"/>' % (' '.join('%.1f,%.1f' % p for p in pts), color)

v0, th = 30.0, 45
R = v0 ** 2 * math.sin(D(2 * th)) / g
R2 = 1.5 * R

# ---------- Figure 1: balance point ----------
b = t(20, 26, 'The center of mass is the mass-weighted average position', 'ti')
x0, sc, y = 90, 110, 120
X = lambda x: x0 + sc * x
b += rect(X(0) - 10, y, sc * 4 + 20, 8, 'body', 2)
b += circle(X(0), y - 14, 13, 'body') + circle(X(4), y - 21, 20, 'body')
b += t(X(0), y - 34, '1 kg', 'sm', 'middle') + t(X(4), y - 48, '3 kg', 'sm', 'middle')
b += polygon([(X(3), y + 9), (X(3) - 13, y + 34), (X(3) + 13, y + 34)], 'body')
b += ct(X(3), y - 10, 'x_cm = 3 m', AMB, 'middle', 12, True)
b += line(X(0), y + 56, X(4) + 40, y + 56)
for i in range(5):
    b += line(X(i), y + 52, X(i), y + 60) + t(X(i), y + 74, str(i), 'sm', 'middle')
b += t(X(4) + 46, y + 60, 'x (m)', 'sm')
fig1 = fig(1, svg(700, 210, 'A light beam with a 1 kilogram mass at x equals 0 and a 3 kilogram mass at x equals 4 metres, balanced on a support at x equals 3 metres', b),
           'Three quarters of the mass is at x = 4 m, so the center of mass is three quarters of the way there. It is also the point where the (light) beam would balance.')

# ---------- Figure 2: L-shaped plate and disk with hole ----------
b = t(20, 26, 'Break a shape into pieces with known centers', 'ti')
ox, oy, a = 70, 220, 72
for (i, j) in ((0, 0), (1, 0), (0, 1)):
    b += rect(ox + i * a, oy - (j + 1) * a, a, a, 'body', 0) + circle(ox + (i + .5) * a, oy - (j + .5) * a, 3, 'dt')
b += circle(ox + a * 5 / 6, oy - a * 5 / 6, 6, 'dt2') + ct(ox + a * 5 / 6 + 14, oy - a * 5 / 6 - 24, 'center of mass', AMB, 'start', 12, True)
b += line(ox, oy, ox + 2.6 * a, oy) + line(ox, oy, ox, oy - 2.4 * a) + t(ox + 2.6 * a + 5, oy + 4, 'x', 'sm') + t(ox - 12, oy - 2.4 * a + 4, 'y', 'sm')
b += t(ox + a / 2, oy + 16, '0.20 m', 'sm', 'middle')
cx, cy, r = 480, 140, 84
b += circle(cx, cy, r, 'body') + '<circle cx="%d" cy="%d" r="%d" style="fill:none;stroke:#94a3b8;stroke-dasharray:4 3"/>' % (cx + r / 2, cy, r / 2)
b += circle(cx, cy, 3, 'dt') + t(cx - 2, cy + 17, 'O', 'sm', 'middle') + t(cx + r / 2, cy + 4, 'hole', 'sm', 'middle')
b += circle(cx - r / 6, cy, 6, 'dt2') + ct(cx - r / 6 - 10, cy - 12, 'R/6', AMB, 'end', 12, True)
b += t(cx, cy + r + 20, 'the hole counts as negative mass', 'sm', 'middle')
fig2 = fig(2, svg(700, 250, 'Left, an L-shaped plate made of three equal squares with its center of mass near the inner corner. Right, a disk with a round hole on the right; the center of mass is shifted left of the center', b),
           'Left: three equal squares, each replaced by a point at its own center. Right: a disk with a hole. Treat it as a full disk plus a disk of negative mass, and the center of mass moves away from the hole.')

# ---------- Figure 3: person on boat ----------
b = t(20, 26, 'Walk forward and the boat slides back; the center of mass stays put', 'ti')


def boat(xc, y, xp, lab):
    s = polygon([(xc - 100, y), (xc + 100, y), (xc + 80, y + 24), (xc - 80, y + 24)], 'body')
    s += circle(xp, y - 40, 7, 'dt') + line(xp, y - 33, xp, y - 14, 'ax') + line(xp, y - 14, xp - 7, y, 'ax') + line(xp, y - 14, xp + 7, y, 'ax')
    s += line(60, y + 16, xc - 90, y + 16, 'gr') + line(xc + 90, y + 16, 640, y + 16, 'gr')
    return s + t(28, y - 40, lab, 'sm')


u = 50   # px per metre
xb0 = 370; xp0 = xb0 - 75; cm = (60 * xp0 + 120 * xb0) / 180
xb1 = xb0 - u; xp1 = xp0 + 2 * u
assert abs((60 * xp1 + 120 * xb1) / 180 - cm) < 1e-6
b += boat(xb0, 104, xp0, 'before') + boat(xb1, 204, xp1, 'after')
b += col(cm, 48, cm, 246, AMB, 1.6, '5 4') + ct(cm + 6, 250, 'center of mass of person + boat', AMB, 'start', 12, True)
b += carrow(xp0 + 16, 60, xp0 + 16 + 60, 60, SKY, 2) + ct(xp0 + 84, 64, 'walks 3 m along the boat', SKY)
b += carrow(xb1 + 150, 190, xb1 + 105, 190, PINK, 2) + ct(xb1 + 156, 194, 'boat moves 1 m back', PINK)
fig3 = fig(3, svg(700, 262, 'A person at the left end of a boat walks right; afterwards the boat has shifted left while the dashed vertical line marking the center of mass has not moved', b),
           'No horizontal external force acts (still water, no drag), and nothing was moving at the start, so x_cm cannot change. A 60 kg person who walks 3 m along a 120 kg boat pushes the boat back 1 m and advances only 2 m relative to the shore.')

# ---------- Figure 4: exploding projectile ----------
b = t(20, 26, 'An explosion does not disturb the path of the center of mass', 'ti')
ox, gy, k = 50, 220, 560 / (1.55 * R)
X = lambda x: ox + k * x
hmax = (v0 * math.sin(D(th))) ** 2 / (2 * g)
ky = 130 / hmax
Y = lambda y: gy - ky * y
f = lambda x: x * math.tan(D(th)) - g * x * x / (2 * (v0 * math.cos(D(th))) ** 2)
b += ground(ox - 10, 650, gy)
b += curve(f, 0, R / 2, X, Y, 60, 'c1')
b += dpoly([(X(R / 2 + (R / 2) * i / 40), Y(f(R / 2 + (R / 2) * i / 40))) for i in range(41)])
b += curve(lambda x: hmax * (1 - ((x - R / 2) / R) ** 2), R / 2, 1.5 * R, X, Y, 60, 'c1')
b += col(X(R / 2), Y(hmax), X(R / 2), gy, SKY, 2)
b += circle(X(R / 2), Y(hmax), 6, 'dt2') + t(X(R / 2), Y(hmax) - 12, 'explodes at the top', 'sm', 'middle')
b += circle(X(R / 2), gy - 5, 5, 'dt') + circle(X(1.5 * R), gy - 5, 5, 'dt') + circle(X(R), gy - 5, 5, 'dt2')
b += t(X(R / 2), gy + 24, 'half A', 'sm', 'middle') + ct(X(R), gy + 24, 'center of mass', AMB, 'middle', 12, True) + t(X(1.5 * R), gy + 24, 'half B', 'sm', 'middle')
fig4 = fig(4, svg(700, 256, 'A projectile rises along a parabola and explodes at the top; one half drops straight down, the other flies farther, and the dashed path of the center of mass completes the original parabola', b),
           'The forces of the explosion are internal. Gravity is the only external force, so the center of mass completes the original parabola (dashed) while both pieces are in the air.')

html = f'''<h4>What this chapter is for</h4>
<p>So far every body has been treated as a point. Real things are extended and have moving parts: a gymnast twists, a truck has spinning wheels, a firework bursts. Yet one special point of any system moves as simply as a single particle. That point is the <b>center of mass</b>, and it is the reason the point-particle model worked all along. This chapter shows how to find it and how it moves, and it prepares the ground for momentum and collisions.</p>
<p>By the end you should be able to locate the center of mass of a set of particles, of a shape built from simple pieces and of a continuous rod; use ΣF_ext = M a_cm; and solve problems in which the center of mass stays still.</p>

<h4>1. Definition</h4>
<p>For particles of mass m₁, m₂, … at positions x₁, x₂, … the center of mass is the average position, each position weighted by its mass:</p>
<div class="lb-eq">x_cm = (m₁x₁ + m₂x₂ + …) / M &nbsp;&nbsp;&nbsp; y_cm = (m₁y₁ + m₂y₂ + …) / M &nbsp;&nbsp;&nbsp; M = total mass</div>
<p>In vector form, <b>r</b>_cm = Σ mᵢ<b>r</b>ᵢ / M. For two bodies it lies on the line joining them, nearer the heavier one, and the distances satisfy m₁d₁ = m₂d₂ (Figure 1). Moving the origin shifts every coordinate by the same amount, x_cm included, so the point itself does not depend on your choice of axes. Choose axes that put as many masses as possible at zero.</p>
''' + fig1 + f'''

<h4>2. Extended bodies</h4>
<p><b>Symmetry first.</b> If a uniform body has a center of symmetry (a rod, disk, sphere, rectangle), the center of mass is there. If it has an axis of symmetry, the center of mass is on that axis. It does not have to be inside the material: the center of mass of a ring is at its empty center.</p>
<p><b>Pieces.</b> Any part of a system may be replaced by a point with that part’s total mass at that part’s own center of mass. So cut a complicated shape into simple pieces, and treat a hole as a piece of <b>negative</b> mass (Figure 2). For a uniform plate the masses are proportional to the areas, so areas can be used as weights.</p>
''' + fig2 + f'''
<p><b>Integration.</b> For a continuous body the sum becomes an integral over small pieces dm:</p>
<div class="lb-eq">x_cm = (1/M) ∫ x dm &nbsp;&nbsp;&nbsp; rod: dm = λ dx, where λ is the mass per unit length</div>
<p>For a uniform rod of length L, λ = M/L and x_cm = (1/L)∫₀ᴸ x dx = L/2, as symmetry promised. A uniform triangle has its center of mass one third of the way up from each side.</p>

<h4>3. How the center of mass moves</h4>
<p>Differentiate M x_cm = Σ mᵢxᵢ once with respect to time, and then again:</p>
<div class="lb-eq">M v_cm = Σ mᵢvᵢ = P (total momentum) &nbsp;&nbsp;&nbsp;&nbsp; M a_cm = Σ mᵢaᵢ = Σ (all forces)</div>
<p>In the sum of all forces, the forces the parts exert <b>on each other</b> come in equal and opposite pairs (Newton’s third law) and cancel. Only external forces survive:</p>
<div class="lb-eq">ΣF_ext = M a_cm</div>
<p>The center of mass moves exactly like a particle of mass M with all the external forces acting on it, whatever the parts are doing. A thrown wrench tumbles, but its center of mass follows a smooth parabola.</p>

<h4>4. When there is no net external force</h4>
<p>If ΣF_ext = 0, then a_cm = 0 and v_cm is <b>constant</b>. If the system was also at rest to begin with, the center of mass <b>does not move at all</b>, however much the parts shift around. This works one direction at a time: a person on a boat has vertical external forces, but no horizontal one, so x_cm is fixed.</p>
''' + fig3 + f'''
<p>For the boat, write Σ mᵢΔxᵢ = 0. If the person (m) walks a distance d <b>relative to the boat</b> (M), the person’s displacement relative to the shore is d + Δx_boat, so</p>
<div class="lb-eq">m(d + Δx_boat) + MΔx_boat = 0 &nbsp;&nbsp; ⟹ &nbsp;&nbsp; Δx_boat = −m d / (m + M)</div>
''' + fig4 + f'''

<h4>5. Energy and the center of mass</h4>
<p>The kinetic energy of a system splits into two parts: the energy of the motion <i>of</i> the center of mass and the energy of motion <i>relative to</i> it.</p>
<div class="lb-eq">K = ½M v_cm² + K_rel</div>
<p>In a collision of an isolated system the first part cannot change, because v_cm is constant. Only K_rel can be lost. That is the key to the next chapter. Gravity is just as simple: near the Earth, the potential energy of any body is U = Mg y_cm.</p>

<h4>6. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · Three particles on a line</b>Masses of 1.0, 2.0 and 5.0 kg are at x = 0, 1.5 m and 4.0 m. Find x_cm.
<p>x_cm = [1.0(0) + 2.0(1.5) + 5.0(4.0)] / 8.0 = 23.0/8.0 = <b>{23 / 8:.2f} m</b>. It is close to the 5 kg mass, as expected.</p></div>
<div class="lb-ex"><b>Example 2 · Particles in a plane</b>2.0 kg at (0, 0), 3.0 kg at (4.0 m, 0) and 5.0 kg at (0, 3.0 m).
<p>M = 10 kg. x_cm = 3.0(4.0)/10 = <b>1.2 m</b>; y_cm = 5.0(3.0)/10 = <b>1.5 m</b>. Do each coordinate separately, always dividing by the total mass.</p></div>
<div class="lb-ex"><b>Example 3 · An L-shaped plate</b>A uniform plate is made of three 0.20 m squares (Figure 2). Find its center of mass from the outer corner.
<p>Centers: (0.10, 0.10), (0.30, 0.10) and (0.10, 0.30) m, with equal masses. x_cm = (0.10 + 0.30 + 0.10)/3 = <b>0.167 m</b>, and by symmetry y_cm = <b>0.167 m</b>.</p></div>
<div class="lb-ex"><b>Example 4 · A disk with a hole</b>A uniform disk of radius R has a hole of radius R/2 centered R/2 to the right of its center O. Where is the center of mass?
<p>Use areas. Full disk: πR² at x = 0. Hole: −πR²/4 at x = R/2. x_cm = [0 − (πR²/4)(R/2)] / (πR² − πR²/4) = (−R/8)/(3/4) = <b>−R/6</b>, that is, R/6 to the left of O.</p></div>
<div class="lb-ex"><b>Example 5 · A rod that gets denser</b>A rod of length L has λ = cx, starting from zero at x = 0. Find x_cm.
<p>M = ∫₀ᴸ cx dx = cL²/2. ∫x dm = ∫₀ᴸ cx² dx = cL³/3. x_cm = (cL³/3)/(cL²/2) = <b>2L/3</b>, toward the dense end.</p></div>
<div class="lb-ex"><b>Example 6 · Walking on a boat</b>A 60 kg person walks 3.0 m from one end of a 120 kg boat toward the other on still water. How far does the boat move, and how far does the person move relative to the shore?
<p>Δx_boat = −m d/(m + M) = −60(3.0)/180 = <b>−1.0 m</b> (backward). Relative to the shore the person moves 3.0 − 1.0 = <b>2.0 m</b>. Check: 60(2.0) + 120(−1.0) = 0.</p></div>
<div class="lb-ex"><b>Example 7 · Pulling a system</b>Two carts, 4.0 kg and 6.0 kg, are joined by a spring on a smooth floor. A steady 20 N pull acts on the front cart. Find the acceleration of the center of mass.
<p>The spring forces are internal. a_cm = 20/10 = <b>2.0 m/s²</b> at every instant, even while the spring makes the two carts jerk back and forth.</p></div>
<div class="lb-ex"><b>Example 8 · A shell that bursts</b>A shell is fired at {v0:.0f} m/s at {th}° over level ground. At the top it bursts into two equal halves, one of which stops dead and falls straight down. Where does the other land?
<p>Without the burst the range is v₀² sin 2θ/g = {R:.1f} m, and that is still where the center of mass comes down (both halves leave the top with zero vertical velocity, so they land together). Half A lands at R/2 = {R / 2:.1f} m. From x_cm = (x_A + x_B)/2: x_B = 2({R:.1f}) − {R / 2:.1f} = <b>{R2:.0f} m</b> (Figure 4).</p></div>

<h4>7. Common mistakes</h4>
<ul>
<li>Dividing by the number of particles instead of the total mass.</li>
<li>Forgetting that a hole’s area is subtracted in the denominator as well as the numerator.</li>
<li>Expecting internal forces (muscles, springs, explosions) to move the center of mass.</li>
<li>Using the distance walked relative to the boat as if it were relative to the shore.</li>
<li>Saying the center of mass is at rest whenever ΣF_ext = 0. Its velocity is constant; it is at rest only if it started at rest.</li>
</ul>

<h4>8. Check yourself</h4>
<ul>
<li>Where is the center of mass of a uniform ring? (At its center, where there is no material.)</li>
<li>You stand on perfectly smooth ice, holding a heavy ball. How can you reach the shore? (Throw the ball the other way.)</li>
<li>If the person in Example 6 walks back to the start, where does the boat end up? (Exactly where it began.)</li>
<li>In Example 8, why could the center-of-mass argument not be used after half A hit the ground, if it had landed first? (The ground would then exert an external force on the system.)</li>
<li>What external force accelerates the center of mass of a car when it speeds up? (Friction of the road on the tires.)</li>
</ul>

<h4>Summary</h4>
<p>The center of mass is the mass-weighted average position, x_cm = Σmᵢxᵢ/M, or (1/M)∫x dm for a continuous body. Use symmetry, then pieces (holes are negative), then integration. Its velocity gives the total momentum, P = M v_cm, and its acceleration depends only on external forces, ΣF_ext = M a_cm. With no net external force v_cm is constant, and if the system starts at rest the center of mass stays put while the parts move around it.</p>
'''

finish('com', html)
