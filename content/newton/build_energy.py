# builds energy.html: the long chapter notes for Newton, potential energy and conservation of energy. Run from this folder.
import math
from figsx import *

g = 9.8
D = math.radians

# ---------- numbers ----------
h1 = 5.0; v1 = math.sqrt(2 * g * h1)
L2, a2 = 2.0, 40; h2 = L2 * (1 - math.cos(D(a2))); v2 = math.sqrt(2 * g * h2)
k3, x3, m3 = 800.0, 0.10, 0.050; E3 = 0.5 * k3 * x3 ** 2; hh3 = E3 / (m3 * g)
m4, th4, L4, mu4 = 2.0, 30, 4.0, 0.20
hh4 = L4 * math.sin(D(th4)); f4 = mu4 * m4 * g * math.cos(D(th4)); Wf4 = f4 * L4; K4 = m4 * g * hh4 - Wf4; v4 = math.sqrt(2 * K4 / m4)
m5, vv5, k5 = 1.5, 3.0, 600.0; x5 = vv5 * math.sqrt(m5 / k5)
R7 = 0.80; h7 = 2.5 * R7


def bar(x, y0, h, w, color):
    return '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="2" style="fill:%s"/>' % (x, y0 - h, w, h, color)


# ---------- Figure 1: energy bars along a drop ----------
b = t(20, 26, 'A falling ball trades U for K; the total stays the same', 'ti')
gy = 210
b += ground(40, 260, gy)
for i, (hy, lab) in enumerate(((1.0, 'top'), (0.5, 'halfway'), (0.0, 'bottom'))):
    y = gy - 12 - hy * 150
    b += circle(150, y, 10, 'dt') + t(170, y + 4, lab, 'sm')
    if i == 0:
        b += dim(110, gy, 110, gy - 162, 'h', off=0, anchor='end', lx=-6)
base = 200; S = 150
for i, (hy, lab) in enumerate(((1.0, 'top'), (0.5, 'halfway'), (0.0, 'bottom'))):
    x = 320 + i * 120
    U, K = hy, 1 - hy
    b += bar(x, base, U * S, 34, SKY) + bar(x + 38, base, K * S, 34, AMB) + bar(x + 76, base, S, 10, '#64748b')
    b += t(x + 40, base + 16, lab, 'sm', 'middle')
b += line(300, base, 660, base, 'ax')
b += ct(320, 44, '■ U = mgh', SKY, 'start', 12, True) + ct(430, 44, '■ K = ½mv²', AMB, 'start', 12, True) + ct(560, 44, '■ E = K + U', '#94a3b8', 'start', 12, True)
fig1 = fig(1, svg(700, 236, 'A ball dropped from height h shown at the top, halfway and at the bottom, with bar charts of potential, kinetic and total energy at each point', b),
           'With only gravity doing work, every joule of potential energy lost becomes a joule of kinetic energy. The bars change, but their total (grey) stays the same. Halfway down, the ball has half its energy in each form.')

# ---------- Figure 2: path independence ----------
b = t(20, 26, 'Same drop, different paths, same speed at the bottom (no friction)', 'ti')
gy = 200; top = 60
b += ground(40, 660, gy)
b += circle(100, top, 8, 'dt') + col(100, top + 10, 100, gy - 8, SKY, 2, '5 4') + t(84, 130, 'free fall', 'sm', 'end')
b += path('M 180 %d L 380 %d' % (top, gy - 2), 'c1') + circle(180, top, 8, 'dt') + t(300, 110, 'ramp', 'sm')
b += path('M 420 %d C 470 %d, 480 %d, 540 %d S 600 %d, 640 %d' % (top, gy + 10, top - 20, gy - 70, gy - 2, gy - 2), 'c2') + circle(420, top, 8, 'dt') + t(560, 112, 'curvy track', 'sm')
b += dim(30, gy, 30, top, 'h', anchor='end', lx=-6)
b += t(350, 226, 'v = √(2gh) at the bottom in all three cases; only the direction and the time differ', 'sm', 'middle')
fig2 = fig(2, svg(700, 240, 'A ball dropped straight down, a ball sliding down a straight ramp and a ball on a curvy track, all starting at the same height h', b),
           'Gravity is a conservative force: the work it does depends only on the change in height, not on the path. So without friction the speed at the bottom is the same for any path. The normal force does no work, because it is always perpendicular to the motion.')

# ---------- Figure 3: potential energy curve ----------
b = t(20, 26, 'Reading a potential energy curve', 'ti')
ox, oy, w, h = 60, 50, 560, 180
b += axes(ox, oy, w, h, 'x', 'U(x)')


def U(x):
    return (x - 1) ** 2 * (x - 4) ** 2 / 4


xs = [0.3 + i * 0.01 for i in range(0, 441)]


def X(x):
    return ox + 20 + (x - 0.3) / 4.4 * (w - 40)


def Y(u):
    return oy + h - u / 2.2 * h


b += poly([(X(x), Y(U(x))) for x in xs], 'c1')
E = 0.8
xl = (5 - math.sqrt(25 - 4 * (4 - math.sqrt(4 * E)))) / 2
xr = (5 - math.sqrt(25 - 4 * (4 + math.sqrt(4 * E)))) / 2
b += col(X(0.3), Y(E), X(4.7), Y(E), AMB, 1.6, '6 4') + ct(X(4.7), Y(E) - 6, 'total E', AMB, 'end', 12, True)
b += circle(X(xl), Y(E), 4, 'dt2') + circle(X(xr), Y(E), 4, 'dt2')
b += t(X(xl) - 6, Y(E) - 8, 'turning point', 'sm', 'end') + t(X(xr) + 6, Y(E) + 16, 'turning point', 'sm', 'start')
b += circle(X(1), Y(0), 4, 'dt') + t(X(1), Y(0) + 16, 'stable', 'sm', 'middle')
b += circle(X(4), Y(0), 4, 'dt') + t(X(4), Y(0) + 16, 'stable', 'sm', 'middle')
b += circle(X(2.5), Y(U(2.5)), 4, 'dt') + t(X(2.5), Y(U(2.5)) - 10, 'unstable', 'sm', 'middle')
b += col(X(1), Y(0), X(1), Y(E), PINK, 2.2) + ct(X(1) + 6, Y(0.42), 'K = E − U', PINK, 'start', 11, True)
b += carrow(X(1.85), Y(U(1.85)) + 16, X(1.5), Y(U(1.5)) + 16, SKY, 1.8) + ct(X(1.6), Y(0) - 6, 'F = −dU/dx points downhill', SKY, 'start', 11, True)
b += t(X(4.1), Y(1.6), 'trapped in the left valley:', 'sm', 'middle') + t(X(4.1), Y(1.6) + 16, 'E is below the hump', 'sm', 'middle')
fig3 = fig(3, svg(700, 270, 'A curve of potential energy against position with a horizontal total energy line; the particle is trapped between two turning points, the gap between the line and the curve is the kinetic energy, and the valley and peak are stable and unstable equilibrium points', b),
           'For motion along a line, U(x) tells the whole story. The kinetic energy is the gap E − U, so the particle can only be where the curve lies below the energy line; where they meet, K = 0 and it turns around. The force is F = −dU/dx: it pushes downhill on the curve. A valley is a stable equilibrium, a peak an unstable one.')

# ---------- Figure 4: block hitting a spring ----------
b = t(20, 26, 'A block compresses a spring until all its K is stored', 'ti')
gy = 150
b += ground(40, 660, gy)
b += line(60, gy - 70, 60, gy, 'ax') + line(56, gy - 70, 56, gy, 'ax')
xs_ = 60
coils = 'M %d %d ' % (xs_, gy - 22)
for i in range(10):
    coils += 'L %d %d ' % (xs_ + 10 + i * 12, gy - 22 + (10 if i % 2 == 0 else -10))
coils += 'L %d %d' % (xs_ + 136, gy - 22)
b += path(coils, 'ax')
b += block(196, gy - 44, 60, 44, 'm')
b += carrow(260, gy - 22, 320, gy - 22, AMB, 2.4) + ct(326, gy - 18, 'v = 3.0 m/s', AMB, 'start', 12, True)
b += t(430, 70, 'K = ½mv² = %.2f J' % (0.5 * m5 * vv5 ** 2), 'ti') + t(430, 94, 'at max compression all of it', 'sm') + t(430, 110, 'is spring energy ½kx²:', 'sm')
b += t(430, 136, 'x = v √(m/k) = %.2f m' % x5, 'ti')
b += t(350, 186, 'frictionless floor: the block comes back out at 3.0 m/s', 'sm', 'middle')
fig4 = fig(4, svg(700, 200, 'A block sliding toward a horizontal spring attached to a wall, with the energy calculation for the maximum compression', b),
           'Spring potential energy U = ½kx² is measured from the spring’s relaxed length. On a frictionless floor the energy goes from K to U and back again, so the block leaves with the speed it arrived with (in the opposite direction).')

html = f'''<h4>What this chapter is for</h4>
<p>The work–energy theorem (previous chapter) says the net work on a body equals its change in kinetic energy. For some forces, notably gravity and springs, the work they do can be <b>stored</b> and given back later: lift a book and gravity will return the energy when it falls; compress a spring and it will push back. Keeping track of that stored energy as <b>potential energy</b> turns the work–energy theorem into a <b>conservation law</b>, one of the most powerful tools in physics. It answers questions like "how fast at the bottom?", "how high will it go?" and "how far will the spring compress?" in one line, whatever the shape of the path.</p>
<p>By the end you should be able to write gravitational and spring potential energy, decide whether mechanical energy is conserved, apply conservation with and without friction, and read a potential energy graph: turning points, equilibrium points and the force F = −dU/dx.</p>

<h4>1. Potential energy</h4>
<p>A force is <b>conservative</b> when the work it does between two points does not depend on the path taken, or equivalently when it does zero total work around any closed loop. Gravity and ideal springs are conservative. For such a force we define a <b>potential energy</b> U so that the work done by the force is the decrease in U:</p>
<div class="lb-eq">W_cons = −ΔU = U₁ − U₂</div>
<p>The two important potential energies in mechanics are</p>
<div class="lb-eq">gravity near Earth: U_g = mgh &nbsp;&nbsp;&nbsp; spring: U_s = ½kx²</div>
<p>Here h is the height above a level you choose, and x is the stretch or compression measured from the spring’s relaxed length. Only <b>changes</b> in U matter, so you may put h = 0 wherever is convenient (the floor, the lowest point, the start), as long as you use the same choice throughout a problem. Potential energy belongs to a system (the body and the Earth, or the body and the spring), not to the body alone.</p>
<p>Friction and air drag are <b>nonconservative</b>. The work friction does depends on the path length (a longer path means more work against friction), and it cannot be given back: it turns mechanical energy into thermal energy.</p>

<h4>2. Conservation of mechanical energy</h4>
<p>The <b>mechanical energy</b> is E = K + U. Split the net work into conservative and nonconservative parts: W_net = W_cons + W_nc = ΔK. Since W_cons = −ΔU, this becomes ΔK + ΔU = W_nc. If only conservative forces do work (forces that do no work, like a normal force on a smooth surface, are allowed), W_nc = 0 and</p>
<div class="lb-eq">K₁ + U₁ = K₂ + U₂ &nbsp;&nbsp;&nbsp; i.e. &nbsp;&nbsp; ½mv₁² + mgh₁ + ½kx₁² = ½mv₂² + mgh₂ + ½kx₂²</div>
<p>Energy moves between forms but the total stays constant (Figure 1).</p>
''' + fig1 + f'''
<p>Because gravity is conservative, the speed after descending a height h from rest is v = √(2gh) <b>whatever the path</b> (Figure 2). Free fall, a straight ramp and a roller-coaster track all give the same speed at the same height. What the path does change is the direction of the velocity and the time taken, which energy does not tell you.</p>
''' + fig2 + f'''

<h4>3. When friction acts</h4>
<p>With kinetic friction (or any other nonconservative force) the energy equation keeps its form, with the work of that force added:</p>
<div class="lb-eq">K₁ + U₁ + W_nc = K₂ + U₂ &nbsp;&nbsp;&nbsp; with friction: W_nc = −f_k d</div>
<p>where d is the <b>path length</b> slid. The mechanical energy that disappears, f_k d, shows up as thermal energy in the surfaces. Total energy, counting thermal energy, is still conserved; it is the <b>mechanical</b> energy that is not.</p>

<h4>4. Force from potential energy, and energy diagrams</h4>
<p>For motion along x, a conservative force and its potential energy are related by</p>
<div class="lb-eq">F_x = −dU/dx</div>
<p>The force is minus the slope of the U(x) curve: it points "downhill". Check it with the spring: U = ½kx² gives F = −kx, Hooke’s law. This makes a graph of U(x) a complete picture of one-dimensional motion (Figure 3):</p>
<ul>
<li>Draw a horizontal line at the total energy E. Since K = E − U ≥ 0, the body can only be where the curve is <b>below</b> the line.</li>
<li>Where the line meets the curve, K = 0: these are <b>turning points</b>. A body between two turning points oscillates back and forth.</li>
<li>Where the slope is zero the force is zero: an <b>equilibrium point</b>. At a minimum (valley) a small push brings it back: <b>stable</b>. At a maximum (peak) a small push sends it away: <b>unstable</b>. Mathematically, stable when d²U/dx² &gt; 0, unstable when d²U/dx² &lt; 0.</li>
</ul>
''' + fig3 + f'''
<p>Spring problems follow the same picture. U = ½kx² is a parabola, and a block with energy E oscillates between turning points x = ±√(2E/k) (Figure 4).</p>
''' + fig4 + f'''

<h4>5. A procedure for energy problems</h4>
<ol>
<li>Choose the system and the two instants (state 1 and state 2) you want to connect.</li>
<li>List the forces that do work. Are they all conservative? If not, find W_nc (usually −f_k d).</li>
<li>Pick the zero of height (often the lowest point) and note each spring’s stretch from its relaxed length.</li>
<li>Write K₁ + U₁ + W_nc = K₂ + U₂ with every term at both states, then cross out the zeros (starts from rest, at h = 0, spring relaxed).</li>
<li>Solve. If you need forces or times too, combine with Newton’s second law (for example, at the top of a loop, mg + N = mv²/R).</li>
</ol>

<h4>6. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · A frictionless slide</b>A child starts from rest at the top of a smooth slide {h1:.1f} m high. How fast at the bottom?
<p>mgh = ½mv², so v = √(2gh) = √(2 × 9.8 × {h1:.1f}) = <b>{v1:.2f} m/s</b>. The mass cancels, and the slide’s shape does not matter.</p></div>
<div class="lb-ex"><b>Example 2 · A pendulum</b>A pendulum {L2:.1f} m long is released from rest at {a2}° from the vertical. Find the speed at the lowest point.
<p>The bob drops h = L(1 − cos θ) = {L2:.1f}(1 − cos {a2}°) = {h2:.3f} m. v = √(2gh) = <b>{v2:.2f} m/s</b>. The string tension does no work (it is perpendicular to the motion), so energy is conserved.</p></div>
<div class="lb-ex"><b>Example 3 · A spring launcher pointing up</b>A spring (k = {k3:.0f} N/m) is compressed {x3} m and launches a {m3 * 1000:.0f} g ball straight up. Ignoring air drag, how high does the ball rise above its release point?
<p>½kx² = ½({k3:.0f})({x3})² = {E3:.1f} J becomes mgh at the top: h = {E3:.1f}/({m3} × 9.8) = <b>{hh3:.2f} m</b> (measured from the compressed position).</p></div>
<div class="lb-ex"><b>Example 4 · Sliding down a rough ramp</b>A {m4:.0f} kg block slides from rest down a {L4:.0f} m ramp at {th4}°, with μ_k = {mu4}. Find its speed at the bottom.
<p>Height drop h = {L4:.0f} sin {th4}° = {hh4:.1f} m, so mgh = {m4 * g * hh4:.1f} J. Friction: f_k = μ_k mg cos {th4}° = {f4:.2f} N, W_nc = −{f4:.2f} × {L4:.0f} = −{Wf4:.1f} J. Then ½mv² = {m4 * g * hh4:.1f} − {Wf4:.1f} = {K4:.1f} J and v = <b>{v4:.2f} m/s</b> (without friction it would be {math.sqrt(2 * g * hh4):.2f} m/s).</p></div>
<div class="lb-ex"><b>Example 5 · Stopping a block with a spring</b>A {m5} kg block slides at {vv5:.1f} m/s across a smooth floor into a spring with k = {k5:.0f} N/m (Figure 4). Find the maximum compression.
<p>½mv² = ½kx², so x = v√(m/k) = {vv5:.1f}√({m5}/{k5:.0f}) = <b>{x5:.2f} m</b>.</p></div>
<div class="lb-ex"><b>Example 6 · Force and equilibrium from U(x)</b>A particle moves along x with U(x) = 3x² − x³ (U in joules, x in metres). Find the force and the equilibrium points, and classify them.
<p>F = −dU/dx = −6x + 3x². F = 0 at <b>x = 0</b> and <b>x = 2 m</b>. d²U/dx² = 6 − 6x: at x = 0 it is +6 (a valley, <b>stable</b>); at x = 2 it is −6 (a peak, <b>unstable</b>).</p></div>
<div class="lb-ex"><b>Example 7 · Making it around a loop</b>A cart starts from rest on a frictionless track and must go around a vertical loop of radius R = {R7:.2f} m. What is the lowest starting height?
<p>At the top of the loop the track force can drop to zero, so mg = mv²/R at minimum, v² = gR. Energy from the start (height h) to the top (height 2R): mgh = mg(2R) + ½m(gR), so h = 2.5R = <b>{h7:.2f} m</b>. Energy alone gives the speed; Newton’s second law at the top gives the condition.</p></div>

<h4>7. Common mistakes</h4>
<ul>
<li>Using energy conservation when friction acts. Include W_nc = −f_k d, with d the distance slid.</li>
<li>Measuring h along the slope instead of vertically.</li>
<li>Measuring a spring’s x from the wrong place. It is the stretch or compression from the relaxed length.</li>
<li>Changing the zero of height partway through a problem.</li>
<li>Expecting energy to give time or direction. It gives speeds and positions; use kinematics or Newton’s laws for the rest.</li>
<li>Getting a negative K (v² &lt; 0). That means the body never reaches that point: it turns around first.</li>
</ul>

<h4>8. Check yourself</h4>
<ul>
<li>Two balls are thrown from the same height with the same speed, one straight up and one horizontally. Compare their speeds when they hit the ground. (Equal, ignoring drag.)</li>
<li>Why does the normal force not appear in the energy equation for a smooth curved track?</li>
<li>If a spring is compressed twice as far, how much more energy does it store? (Four times.)</li>
<li>On a U(x) graph, how can you tell where the particle moves fastest? (Where U is lowest, the gap E − U is largest.)</li>
<li>What does F = −dU/dx tell you about the force at the top of a hill in U(x)?</li>
</ul>

<h4>Summary</h4>
<p>A conservative force (gravity, a spring) stores the work it does as potential energy: U_g = mgh, U_s = ½kx², and W_cons = −ΔU. With only conservative forces doing work, mechanical energy is conserved: K₁ + U₁ = K₂ + U₂, and the result is independent of path. With friction, K₁ + U₁ − f_k d = K₂ + U₂, the lost mechanical energy becoming thermal energy. The force is minus the slope of the potential, F = −dU/dx; on a U(x) graph the total-energy line marks turning points, valleys are stable equilibria and peaks unstable ones.</p>
'''

finish('energy', html)
