# builds dype.html: full chapter notes for Varignon Dynamics, Art. 3/7 (potential energy, conservation of energy). Run from this folder.
import math
from figs import *

g = 9.81
# ---------- Figure 1: track with energy bars ----------
b = t(20, 26, 'Energy is traded between T and V along a smooth track', 'ti')
H = lambda x: 30 - 18 * (1 - math.cos(math.pi * x / 60)) / 2 + 10 * math.sin(math.pi * max(0, x - 60) / 40) * (x > 60)
def h(x):
    if x <= 60: return 30 - 22 * (1 - math.cos(math.pi * x / 60)) / 2
    return 8 + 12 * math.sin(math.pi * (x - 60) / 50) if x <= 110 else 8 + 12 * math.sin(math.pi * 50 / 50) - 0
Xp = lambda x: 50 + x * 3.6
Yp = lambda hh: 240 - hh * 5.2
b += poly([(Xp(x), Yp(h(x))) for x in range(0, 111)], 'c1') + line(40, Yp(0), 470, Yp(0), 'ax') + t(470, Yp(0) - 4, 'datum h = 0', 'sm', 'end')
m = 1.0; v1 = 2.0
E = 0.5 * v1 ** 2 + g * h(0)
pos = [(0, 'A'), (60, 'B'), (85, 'C')]
for x, lab in pos:
    hh = h(x); b += circle(Xp(x), Yp(hh), 5, 'dt2') + t(Xp(x), Yp(hh) - 10, lab, 'ti', 'middle')
# bar chart
bx = 500
b += t(bx, 60, 'per kg of cart', 'sm')
for i, (x, lab) in enumerate(pos):
    V = g * h(x); T = E - V
    x0 = bx + i * 60; s = 0.42
    b += rect(x0, 230 - V * s, 20, V * s, 'body', 0) + '<rect x="%.1f" y="%.1f" width="20" height="%.1f" fill="#38bdf8"/>' % (x0, 230 - V * s, V * s)
    b += '<rect x="%.1f" y="%.1f" width="20" height="%.1f" fill="#f59e0b"/>' % (x0 + 22, 230 - T * s, T * s)
    b += t(x0 + 21, 246, lab, 'ti', 'middle')
b += line(bx - 6, 230, bx + 170, 230, 'ax') + line(bx - 6, 230 - E * 0.42, bx + 170, 230 - E * 0.42, 'ax', '4 3') + t(bx + 170, 230 - E * 0.42 - 6, 'T + V constant', 'sm', 'end')
b += '<rect x="%d" y="72" width="10" height="10" fill="#38bdf8"/>' % bx + t(bx + 14, 81, 'V_g = mgh', 'sm') + '<rect x="%d" y="88" width="10" height="10" fill="#f59e0b"/>' % bx + t(bx + 14, 97, 'T = ½mv²', 'sm')
fig1 = fig(2, svg(700, 262, 'A cart on a smooth track at three points, with bars showing potential and kinetic energy at each point adding to the same total', b),
           'On a smooth track only gravity does work, and its work is stored as potential energy. The bars show the split at A, B and C: lower means more kinetic energy, but the total stays fixed. The shape of the track between the points does not matter, only the heights.')

# ---------- Figure 2: gravitational potential, near and far ----------
b = t(20, 26, 'Gravitational potential energy: near Earth and far away', 'ti')
ox, oy, w, hh = 70, 50, 560, 190
b += line(ox, oy, ox, oy + hh) + line(ox, oy + 30, ox + w, oy + 30) + t(ox + w, oy + 46, 'r / R (distance from Earth’s center)', 'sm', 'end') + t(ox, oy - 8, 'V / (mgR)', 'ti')
Xr = lambda r: ox + (r - 0.6) / 3.6 * w
Yv = lambda v: oy + 30 - v * 150
b += curve(lambda r: -1 / r, 1, 4.2, Xr, Yv, 120, 'c1')
b += line(Xr(1), Yv(-1) - 70, Xr(1), Yv(-1) + 30, 'ax', '3 3') + t(Xr(1) + 4, Yv(-1) + 26, 'surface r = R', 'sm')
b += line(Xr(1), Yv(-1), Xr(1.8), Yv(-1 + 0.8), 'c2') + t(Xr(1.8) + 6, Yv(-0.2) + 4, 'mgh (straight line, valid only near r = R)', 'sm')
for r in (1, 2, 3):
    b += t(Xr(r), oy + 46, str(r), 'sm', 'middle') if r > 1 else ''
b += t(Xr(2.6), Yv(-0.38) + 22, 'V_g = −mgR²/r', 'ti')
b += t(Xr(2.6), Yv(-0.38) + 40, 'rises toward 0 as r → ∞', 'sm')
fig2 = fig(1, svg(700, 260, 'A graph of gravitational potential energy against distance from the Earth center, rising toward zero, with the straight-line mgh approximation near the surface', b),
           'Near the surface V<sub>g</sub> = mgh is a straight-line approximation of the true curve −mgR²/r. Over a few kilometres the two are indistinguishable; for rockets and satellites the curve must be used. Zero is taken at infinite distance, so every bound orbit has negative potential energy.')

# ---------- Figure 3: block dropped on a spring: energy vs position ----------
m3, k3, h3 = 5.0, 2000.0, 0.5
x3 = (m3 * g + math.sqrt((m3 * g) ** 2 + 2 * k3 * m3 * g * h3)) / k3
b = t(20, 26, 'A block dropped onto a spring: where the energy goes', 'ti')
ox, oy, w, hh = 70, 50, 460, 190
b += axes(ox, oy, w, hh, 'distance fallen y (m)', 'energy (J)')
ymax = h3 + x3
Xy = lambda y: ox + y / 0.75 * w
Ye = lambda e: oy + hh - (e + 2) / 38 * hh
b += line(ox, Ye(0), ox + w, Ye(0), 'gr')
Etot = m3 * g * ymax
loss = lambda y: m3 * g * y                     # V_g decrease (energy released by gravity)
Ve = lambda y: 0.5 * k3 * max(0, y - h3) ** 2
Tk = lambda y: m3 * g * y - Ve(y)
b += curve(loss, 0, ymax, Xy, Ye, 80, 'c2')
b += curve(Ve, 0, ymax, Xy, Ye, 120, 'c3')
b += curve(Tk, 0, ymax, Xy, Ye, 120, 'c1')
b += line(Xy(h3), oy, Xy(h3), oy + hh, 'ax', '3 3') + t(Xy(h3) - 4, oy + 10, 'touches spring', 'sm', 'end')
b += line(Xy(ymax), oy, Xy(ymax), oy + hh, 'ax', '3 3') + t(Xy(ymax) + 4, oy + 26, 'stops', 'sm')
for y in (0.25, 0.5):
    b += t(Xy(y), oy + hh + 16, '%.2f' % y, 'sm', 'middle')
for e in (10, 20, 30):
    b += t(ox - 8, Ye(e) + 4, str(e), 'sm', 'end')
b += t(560, 80, 'mgy: released by gravity', 'sm') + line(540, 76, 556, 76, 'c2')
b += t(560, 100, '½kx²: stored in spring', 'sm') + line(540, 96, 556, 96, 'c3')
b += t(560, 120, 'T: kinetic energy', 'sm') + line(540, 116, 556, 116, 'c1')
b += t(540, 156, 'm = 5 kg, h = 0.5 m,', 'sm') + t(540, 172, 'k = 2000 N/m', 'sm') + t(540, 196, 'max compression', 'sm') + t(540, 214, 'x = %.3f m' % x3, 'ti')
Ty_max = max(Tk(i * ymax / 400) for i in range(401))
fig3 = fig(3, svg(700, 270, 'Graph of energy against distance fallen for a block dropped onto a spring: gravitational energy released grows linearly, spring energy grows as a parabola after contact, and kinetic energy rises then falls to zero', b),
           'Kinetic energy (teal) rises during the free fall, keeps rising briefly after contact while the spring force is still smaller than the weight, then falls to zero at maximum compression, where all the energy released by gravity (amber) is stored in the spring (pink).')

# ---------- Figure 4: potential-energy curve, force = -dV/dx ----------
b = t(20, 26, 'Force from a potential-energy curve: F = −dV/dx', 'ti')
ox, oy, w, hh = 70, 50, 560, 180
b += axes(ox, oy, w, hh, 'x', 'V(x)')
Vf = lambda x: 0.9 * math.cos(x) + 0.25 * x * 0.0 + 0.3 * math.cos(2 * x + 0.6)
Xx = lambda x: ox + x / 9 * w
Yx = lambda v: oy + hh / 2 - v * 70
b += curve(Vf, 0, 9, Xx, Yx, 200, 'c1')
# find extrema
xs = [i * 9 / 2000 for i in range(2001)]
ext = []
for i in range(1, 2000):
    a_, b_, c_ = Vf(xs[i - 1]), Vf(xs[i]), Vf(xs[i + 1])
    if (b_ < a_ and b_ < c_) or (b_ > a_ and b_ > c_):
        ext.append((xs[i], b_, b_ < a_))
for x, v, isMin in ext:
    b += circle(Xx(x), Yx(v), 5, 'dt2' if isMin else 'dt')
    b += t(Xx(x), Yx(v) + (20 if isMin else -12), 'stable' if isMin else 'unstable', 'sm', 'middle')
xa = 1.6
sl = (Vf(xa + 0.01) - Vf(xa - 0.01)) / 0.02
b += carrow(Xx(xa), Yx(Vf(xa)) - 2, Xx(xa) + 50 * (-sl / abs(sl)), Yx(Vf(xa)) - 2, PINK) + ct(Xx(xa) + 12, Yx(Vf(xa)) - 10, 'F', PINK, 'start', 12, True)
fig4 = fig(4, svg(700, 256, 'A wavy potential energy curve with its minima marked stable and maxima marked unstable, and an arrow showing the force pointing downhill', b),
           'A conservative force is minus the slope of its potential energy. Reading the V curve like a landscape: a particle is pushed downhill, rests in the valleys, and is in a delicate balance on the peaks. The same picture describes atoms in a molecule and a marble in a bowl.')

# ---------- numbers ----------
v_e1 = math.sqrt(2 ** 2 + 2 * g * (30 - 12))
l0 = 0.3; lA = 0.3; lB = math.hypot(0.3, 0.4); Ve3 = 0.5 * 200 * (lB - l0) ** 2; Vg3 = 3 * g * 0.4; v3c = math.sqrt(2 * (Vg3 - Ve3) / 3)
R = 6.371e6; v4 = 5000.0; r4 = g * R ** 2 / (g * R - v4 ** 2 / 2); h4 = r4 - R; hflat = v4 ** 2 / (2 * g)
loss5 = 70 * g * 40 - 0.5 * 70 * 22 ** 2

html = f'''<h4>What this module is for</h4>
<p>Work-energy (Art. 3/6) treats every force the same way: compute its work, add it up. But two kinds of forces show up so often, gravity and springs, and their work depends only on where the body starts and ends, never on the route. For those forces it pays to keep track of the work as stored energy, <b>potential energy</b>, instead. The result is the familiar law of conservation of mechanical energy, which turns a large class of problems (roller coasters, pendulums, springs, satellites) into a single line of algebra.</p>
<p>By the end you should be able to write gravitational and elastic potential energies with a clear datum, apply T₁ + V₁ + U′₁₋₂ = T₂ + V₂ including non-conservative work, recognise conservative forces, use the exact gravitational potential for large heights, and read forces and stability from a potential-energy curve.</p>

<h4>1. Gravitational potential energy</h4>
<p>Lifting a body of weight mg through a height h against gravity stores energy that gravity gives back when the body comes down. Near the Earth’s surface, with h measured upward from any convenient <b>datum</b>,</p>
<div class="lb-eq">V_g = mgh</div>
<p>The datum is arbitrary because only <b>changes</b> in V matter: choosing a different datum adds the same constant to V₁ and V₂. What is not arbitrary is the sign: h is positive above the datum and negative below it. The work done by gravity is then U = −ΔV_g.</p>
<p>For large changes in altitude g is not constant. The exact expression from the law of gravitation, with r measured from the Earth’s center and the zero at infinity, is</p>
<div class="lb-eq">V_g = −Gm_e m/r = −mgR²/r</div>
<p>Close to the surface (r = R + h with h ≪ R) it differs from mgh only by a constant, so the two give the same answers for everyday heights (Figure 1).</p>
''' + fig2 + f'''

<h4>2. Elastic potential energy</h4>
<p>A spring stretched or compressed by x from its unstretched length stores</p>
<div class="lb-eq">V_e = ½kx²</div>
<p>which is the area under its force-deformation line (Art. 3/6). V_e is always positive, whether the spring is stretched or compressed, and is zero only at the unstretched length. Always measure x from there, not from the position where some block happens to be released.</p>

<h4>3. Conservation of energy</h4>
<p>Split the total work in the work-energy equation into the work of gravity and springs, written as −ΔV, and the work U′ of every other force (applied forces, friction, drag). Moving the −ΔV to the other side gives the work-energy equation in its most useful form:</p>
<div class="lb-eq">T₁ + V₁ + U′₁₋₂ = T₂ + V₂</div>
<p>When the only forces that do work are gravity and springs (U′ = 0), the total mechanical energy E = T + V is <b>conserved</b>:</p>
<div class="lb-eq">T₁ + V₁ = T₂ + V₂</div>
''' + fig1 + f'''
<p>In Figure 2 the cart rolls along a smooth track. The normal force is always perpendicular to the motion and does no work, so the speed at any point depends only on the height there. In Figure 3 a block falls onto a spring: gravity releases energy all the way down, the spring stores it after contact, and the kinetic energy rises and falls in between. At the lowest point T = 0 and everything released by gravity sits in the spring.</p>
''' + fig3 + f'''

<h4>4. Conservative forces</h4>
<p>A force is <b>conservative</b> when its work between two points does not depend on the path, which is the same as saying it does no net work around any closed path. Gravity, spring forces and the electric force are conservative; they have potential energies. Kinetic friction, drag and the push of a motor are <b>non-conservative</b>: their work depends on the path, and sliding friction against a fixed surface always removes mechanical energy (turning it into heat). Those forces belong in U′.</p>
<p>For a conservative force the force is minus the slope (gradient) of the potential energy:</p>
<div class="lb-eq">F = −∇V &nbsp;&nbsp; (one dimension: F_x = −dV/dx)</div>
<p>So a graph of V tells you the force everywhere. Where V has a minimum, F = 0 and any small displacement produces a restoring force: a point of <b>stable equilibrium</b>. A maximum is <b>unstable</b>. This is the energy view of the stability ideas met in statics.</p>
''' + fig4 + f'''

<h4>5. A method for energy problems</h4>
<ol>
<li>Choose two positions, 1 and 2, and the system (one particle, or connected particles together).</li>
<li>Choose a datum for gravity and mark the heights of the mass centers at 1 and 2. Find spring deformations from the unstretched length at both positions.</li>
<li>Compute T, V_g and V_e at both positions.</li>
<li>Find U′, the work of any other forces (friction, applied loads). If there are none, U′ = 0.</li>
<li>Write T₁ + V₁ + U′₁₋₂ = T₂ + V₂ and solve. Check the sign of each term.</li>
</ol>

<h4>6. Common mistakes</h4>
<ul>
<li>Counting gravity twice: once as work in U′ and again as V_g. Each conservative force goes in only one place.</li>
<li>Measuring spring deformation from the release point instead of the unstretched length.</li>
<li>Getting the sign of V_g wrong for a body below the datum.</li>
<li>Using mgh for rockets or satellites that travel hundreds of kilometres up.</li>
<li>Assuming energy is conserved when friction or drag acts. Their work must go into U′.</li>
<li>Expecting the energy equation to give a contact force. It gives speed; use ΣF = ma for forces (for example the normal force at the bottom of a loop).</li>
</ul>

<h4>7. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · Roller coaster</b>A cart moves at 2.0 m/s at the top of a 30 m hill on a smooth track. Find its speed at a point 12 m above the ground.
<p>Datum at the ground. T₁ + V₁ = T₂ + V₂: ½m(2.0)² + m(9.81)(30) = ½mv² + m(9.81)(12). The mass cancels: v = √(2.0² + 2(9.81)(18)) = <b>{v_e1:.1f} m/s</b>, whatever the shape of the track between the two points.</p></div>
<div class="lb-ex"><b>Example 2 · Dropped onto a spring</b>A 5.0 kg block is dropped from 0.50 m above a spring with k = 2000 N/m (Figure 3). Find the maximum compression.
<p>Datum at the lowest point, a distance 0.50 + x below the start. T₁ = T₂ = 0: m g(0.50 + x) = ½kx², so 1000x² − {m3 * g:.2f}x − {m3 * g * h3:.3f} = 0 and x = <b>{x3:.3f} m</b>. (The static deflection mg/k = {m3 * g / k3 * 1000:.1f} mm is much smaller; dropping a load is far harder on a spring than placing it.)</p></div>
<div class="lb-ex"><b>Example 3 · Collar with a spring</b>A 3.0 kg collar slides on a smooth vertical rod. A spring (k = 200 N/m, unstretched length 0.30 m) joins it to a fixed point 0.30 m from the rod at the level of the start. The collar is released from rest and slides down 0.40 m. Find its speed.
<p>At 1 the spring length is 0.30 m: V_e = 0. At 2 it is √(0.30² + 0.40²) = {lB:.2f} m, stretched {lB - l0:.2f} m: V_e = ½(200)({lB - l0:.2f})² = {Ve3:.1f} J. Datum at 2: V_g1 = 3.0(9.81)(0.40) = {Vg3:.2f} J. Then 0 + {Vg3:.2f} = ½(3.0)v² + {Ve3:.1f}, so v = <b>{v3c:.2f} m/s</b>.</p></div>
<div class="lb-ex"><b>Example 4 · How high does it go?</b>A projectile is fired straight up from the Earth’s surface at 5.0 km/s. Ignoring air resistance, find its maximum altitude, and compare with the constant-g answer.
<p>½mv² − mgR²/R = 0 − mgR²/r, so r = gR²/(gR − v²/2) and h = r − R = <b>{h4 / 1000:,.0f} km</b>. With V = mgh: h = v²/2g = {hflat / 1000:,.0f} km, an underestimate of {100 * (h4 - hflat) / h4:.0f}%, because gravity weakens with height.</p></div>
<div class="lb-ex"><b>Example 5 · Where did the energy go?</b>A 70 kg skier starts from rest and descends 40 m vertically, arriving at 22 m/s. How much energy was removed by friction and air drag?
<p>T₁ + V₁ + U′ = T₂ + V₂ with the datum at the bottom: 0 + 70(9.81)(40) + U′ = ½(70)(22)² + 0, so U′ = −{loss5:,.0f} J: <b>{loss5 / 1000:.1f} kJ</b> went into heat in the snow and air, about {100 * loss5 / (70 * g * 40):.0f}% of the energy released.</p></div>

<h4>8. Check yourself</h4>
<ul>
<li>Does the speed of a pendulum bob at the bottom depend on its mass? On the length of the string?</li>
<li>A block is pushed against a spring and released on a rough floor. Write the energy equation from release to the point where it stops.</li>
<li>Why does V_e = ½kx² never come out negative, while V_g can?</li>
<li>Find the escape speed from Earth (the launch speed that makes r → ∞).</li>
<li>Sketch V(x) for a ball in a bowl and for a ball on top of a dome. Where is the equilibrium stable?</li>
</ul>

<h4>Summary</h4>
<p>Potential energy stores the work of conservative forces. Gravity near the surface: V_g = mgh above a chosen datum; far away: V_g = −mgR²/r. Spring: V_e = ½kx² with x from the unstretched length. Energy equation: T₁ + V₁ + U′₁₋₂ = T₂ + V₂, where U′ is the work of all other forces; when U′ = 0, mechanical energy is conserved. A conservative force is F = −dV/dx: minima of V are stable equilibria, maxima unstable. Energy gives speeds from positions; forces still need ΣF = ma.</p>
'''
finish('dype', html)
