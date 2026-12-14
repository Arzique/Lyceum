# builds dyrect.html: full chapter notes for Varignon Dynamics, Art. 2/2 (rectilinear motion). Run from this folder.
import math
from figs import *

# ---------- Figure 1: particle on a line ----------
b = line(40, 110, 680, 110, 'ax') + carrow(640, 110, 690, 110, '#94a3b8', 1.5)
b += line(120, 102, 120, 118, 'ax') + t(120, 136, 'O', 'ti', 'middle') + t(120, 152, 's = 0', 'sm', 'middle')
b += t(684, 132, '+s', 'sm', 'end')
P, Pp = 300, 480
b += circle(P, 110, 8, 'dt') + t(P, 92, 'P at time t', 'sm', 'middle') + circle(Pp, 110, 8, 'dt2') + t(Pp, 92, 'P′ at t + Δt', 'sm', 'middle')
b += carrow(120, 172, P, 172, SKY) + ct((120 + P) / 2, 166, 's', SKY, 'middle', 12, True)
b += carrow(P, 196, Pp, 196, AMB) + ct((P + Pp) / 2, 190, 'Δs', AMB, 'middle', 12, True)
b += carrow(P, 60, P + 70, 60, TEAL) + ct(P + 76, 64, 'v', TEAL, 'start', 12, True)
b += carrow(Pp, 60, Pp + 110, 60, TEAL) + ct(Pp + 116, 64, 'v + Δv', TEAL, 'start', 12, True)
fig1 = fig(1, svg(720, 220, 'A particle moves along a straight line from P to P prime; position s is measured from a fixed origin O', b),
           'Rectilinear motion. Position s is measured from a fixed origin O, positive in a direction you choose. In the time Δt the particle moves Δs and its velocity changes by Δv. Shrinking Δt to zero gives v = ds/dt and a = dv/dt.')

# ---------- Figure 2: s-t, v-t, a-t for a = 6 - 2t ----------
def panel(oy, f, ymin, ymax, lab, cls, ticks):
    ox, w, h = 90, 520, 90
    X = lambda tt: ox + w * tt / 8.0
    Y = lambda v: oy + h - h * (v - ymin) / (ymax - ymin)
    s = line(ox, oy, ox, oy + h) + line(ox, Y(0), ox + w, Y(0)) + t(ox + 8, oy + 10, lab, 'ti')
    for v in ticks:
        s += line(ox, Y(v), ox + w, Y(v), 'gr') + t(ox - 6, Y(v) + 4, '%g' % v, 'sm', 'end')
    s += curve(f, 0, 8, X, Y, 100, cls)
    return s, X, Y
b = ''
p1, X, Ys = panel(20, lambda t_: 3 * t_ ** 2 - t_ ** 3 / 3, -10, 40, 's (m)', 'c1', (0, 20, 36))
p2, _, Yv = panel(140, lambda t_: 6 * t_ - t_ ** 2, -18, 10, 'v (m/s)', 'c2', (-16, 0, 9))
p3, _, Ya = panel(260, lambda t_: 6 - 2 * t_, -10, 6, 'a (m/s²)', 'c3', (-10, 0, 6))
b += p1 + p2 + p3
for tt in (3, 6):
    b += line(X(tt), 20, X(tt), 350, 'gr', '4 3') + t(X(tt), 368, 't = %d s' % tt, 'sm', 'middle')
b += t(X(8), 368, 't = 8 s', 'sm', 'middle')
b += circle(X(6), Ys(36), 4, 'dt2') + t(X(6) + 8, Ys(36) - 6, 'max s: v = 0', 'sm')
b += circle(X(3), Yv(9), 4, 'dt2') + t(X(3) + 8, Yv(9) - 4, 'max v: a = 0', 'sm')
b += polygon([(X(0), Yv(0))] + [(X(6 * i / 40), Yv(6 * (6 * i / 40) - (6 * i / 40) ** 2)) for i in range(41)] + [(X(6), Yv(0))], 'fl')
b += t(X(3), Yv(3), 'area = +36 m', 'sm', 'middle')
fig2 = fig(3, svg(660, 380, 'Position, velocity and acceleration graphs for a particle whose acceleration is six minus two t', b),
           'The three graphs for a = 6 − 2t (Example 2). Each curve is the slope of the one above it: v is greatest where a crosses zero, and s is greatest where v crosses zero. The shaded area under v from 0 to 6 s is the 36 m the particle moves forward before it turns back.')

# ---------- Figure 3: which relation to integrate ----------
b = ''
rows = [('a constant', 'v = v₀ + at,  v² = v₀² + 2a(s − s₀)', 'use the formulas'), ('a = f(t)', 'dv = f(t) dt', 'integrate in time'),
        ('a = f(v)', 'dt = dv / f(v)  or  ds = v dv / f(v)', 'separate variables'), ('a = f(s)', 'v dv = f(s) ds', 'integrate in position')]
for i, (k, eq, how) in enumerate(rows):
    y = 26 + i * 52
    b += rect(20, y, 130, 38, 'body', 6) + t(85, y + 24, k, 'ti', 'middle')
    b += arrow(152, y + 19, 186, y + 19) + t(196, y + 24, eq, '', 'start') + t(690, y + 24, how, 'sm', 'end')
fig3 = fig(2, svg(710, 230, 'A table of which relation to integrate depending on how the acceleration is given', b),
           'How the acceleration is given decides which relation you integrate. Only the first row allows the constant-acceleration formulas.')

# ---------- Figure 4: v-t trapezoid ----------
ox, oy, w, h = 80, 30, 520, 170
X = lambda tt: ox + w * tt / 22.0
Y = lambda v: oy + h - h * v / 14.0
b = line(ox, oy + h, ox + w, oy + h) + line(ox, oy, ox, oy + h) + t(ox + w, oy + h + 32, 't (s)', 'sm', 'end') + t(ox, oy - 10, 'v (m/s)', 'ti')
pts = [(0, 0), (4, 12), (14, 12), (20, 0)]
b += polygon([(X(a), Y(c)) for a, c in pts], 'fl') + poly([(X(a), Y(c)) for a, c in pts], 'c1')
for tt in (0, 4, 14, 20):
    b += t(X(tt), oy + h + 16, '%d' % tt, 'sm', 'middle')
b += t(ox - 6, Y(12) + 4, '12', 'sm', 'end') + line(ox, Y(12), X(4), Y(12), 'gr', '4 3')
b += t(X(2.3), Y(4), '24 m', 'ti', 'middle') + t(X(9), Y(6), '120 m', 'ti', 'middle') + t(X(16.4), Y(4), '36 m', 'ti', 'middle')
b += t(X(1.2), Y(9.5), 'a = 3', 'sm', 'end') + t(X(17.6), Y(9.5), 'a = −2', 'sm')
fig4 = fig(4, svg(660, 240, 'A trapezoidal velocity-time graph: speeding up for 4 seconds, cruising for 10, slowing for 6', b),
           'A train’s v–t graph (Example 5). The slope of each segment is the acceleration; the area under each segment is the distance covered in that stage.')

# ---------- worked numbers ----------
# Ex 1: braking with reaction time
v0 = 72 / 3.6; tr = 0.8; dec = 6.0
s_r = v0 * tr; s_b = v0 ** 2 / (2 * dec); t_b = v0 / dec
# Ex 2: a = 6 - 2t
s6 = 3 * 36 - 216 / 3; s8 = 3 * 64 - 512 / 3; dist8 = s6 + (s6 - s8); v8 = 48 - 64
# Ex 3: a = -k v
k3 = 0.2; v03 = 10.0; v3 = 2.0
t3 = math.log(v03 / v3) / k3; s3_ = (v03 - v3) / k3; sinf = v03 / k3
# Ex 4: a = -16 s
w2 = 16.0; v04 = 2.0; smax = v04 / math.sqrt(w2); v_at = math.sqrt(v04 ** 2 - w2 * 0.3 ** 2)
# Ex 5: trapezoid
d5 = 0.5 * 4 * 12 + 10 * 12 + 0.5 * 6 * 12

html = f'''<h4>What this module is for</h4>
<p>The simplest motion is along a straight line: a car on a straight road, an elevator, a piston, a block sliding on a track. Only one coordinate is needed, and every vector (position, velocity, acceleration) points along that one line, so it can be handled with a sign. This module builds the three basic relations between position, velocity and acceleration, then shows how to use them whatever form the acceleration takes. Almost everything later in the course, including curved motion, reduces to straight-line pieces like these.</p>
<p>By the end you should be able to: write v = ds/dt, a = dv/dt and v dv = a ds and say which to use; apply the constant-acceleration formulas only when they are valid; integrate when the acceleration depends on time, velocity or position; read distance and velocity change from graphs; and tell distance traveled from displacement.</p>

<h4>1. Position, velocity and acceleration</h4>
<p>Pick a fixed origin O on the line and a positive direction. The <b>position</b> s of the particle is its signed distance from O. When the particle moves from P to P′ in a short time Δt, its position changes by Δs. The average velocity over that interval is Δs/Δt, and letting Δt shrink to zero gives the instantaneous <b>velocity</b>:</p>
<div class="lb-eq">v = ds/dt = ṡ</div>
{fig1}
<p>In the same way, if the velocity changes by Δv in time Δt, the instantaneous <b>acceleration</b> is</p>
<div class="lb-eq">a = dv/dt = v̇ = d²s/dt² = s̈</div>
<p>Signs carry the direction. A positive v means the particle moves in the +s direction. A positive a means the velocity is becoming more positive, which is not the same as speeding up: a car moving in the −s direction with a positive acceleration is slowing down. A useful rule is that the particle speeds up when v and a have the same sign and slows down when they have opposite signs. The word <b>deceleration</b> is used for an acceleration that opposes the velocity.</p>
<p>The two definitions both contain dt. Eliminating it (divide one by the other) gives a third relation that does not mention time at all:</p>
<div class="lb-eq">v dv = a ds</div>
<p>This one is the tool whenever a question links speed and position, such as “how far does the car travel while slowing from 30 to 10 m/s?” It is also the kinematic root of the work-energy principle in Chapter 3.</p>

<h4>2. Constant acceleration</h4>
<p>When a is constant, the three relations integrate directly. Starting from s₀ and v₀ at t = 0:</p>
<div class="lb-eq">v = v₀ + at<br>s = s₀ + v₀t + ½at²<br>v² = v₀² + 2a(s − s₀)</div>
<p>The first comes from integrating dv = a dt, the second from integrating ds = v dt with the first substituted, and the third from integrating v dv = a ds. They are worth knowing by heart, but they come with a strict condition: the acceleration must be constant over the entire interval. A falling body near the earth with no air resistance qualifies (a = −g). A car braking hard on dry pavement is close enough. A rocket burning fuel, a block on a spring, or anything with air drag does not, and using the formulas there gives wrong answers with no warning.</p>
<div class="lb-ex"><b>Example 1 · Stopping distance</b>A driver traveling at 72 km/h sees an obstacle. After a reaction time of {tr} s the brakes give a constant deceleration of {dec:.0f} m/s². Find the total stopping distance.
<p>Convert first: 72 km/h ÷ 3.6 = {v0:.0f} m/s.</p>
<p><i>Reaction stage</i> (a = 0): s₁ = v₀t = {v0:.0f}({tr}) = {s_r:.1f} m.</p>
<p><i>Braking stage</i> (a = −{dec:.0f} m/s², constant): 0 = v₀² + 2as₂, so s₂ = {v0:.0f}²/(2 × {dec:.0f}) = {s_b:.1f} m. It takes t = v₀/{dec:.0f} = {t_b:.2f} s.</p>
<p>Total: <b>{s_r + s_b:.1f} m</b>. Note how much the reaction time adds: a third of the distance is covered before the brakes even act.</p></div>

<h4>3. When the acceleration is not constant</h4>
<p>In most real problems the acceleration depends on something: the time (a motor’s thrust program), the velocity (air or water drag), or the position (a spring, gravity far from the earth). The rule is simple: <b>pick the relation in which the variables can be separated, then integrate.</b></p>
{fig3}
<h5>a given as a function of time</h5>
<p>Integrate dv = f(t) dt to get v(t), then ds = v(t) dt to get s(t). The limits are the known starting values.</p>
<div class="lb-ex"><b>Example 2 · Acceleration that decreases with time</b>A particle starts from rest at s = 0 with acceleration a = 6 − 2t (m/s², t in seconds). Find its position at t = 8 s and the total distance it has traveled.
<p>v = ∫(6 − 2t) dt = 6t − t² (v = 0 at t = 0). Then s = ∫v dt = 3t² − t³/3.</p>
<p>At t = 8 s: s = 3(64) − 512/3 = <b>{s8:.2f} m</b>, with v = {v8:.0f} m/s (moving back toward O).</p>
<p><i>Distance traveled.</i> The particle reverses where v = 0, at t = 6 s, where s = {s6:.0f} m. It went out 36 m and came back {s6 - s8:.2f} m, so the distance traveled is 36 + {s6 - s8:.2f} = <b>{dist8:.2f} m</b>, much more than the displacement. Always check for a reversal before quoting a distance.</p></div>
{fig2}
<h5>a given as a function of velocity</h5>
<p>Drag forces make a depend on v. You cannot integrate a dt directly because you do not know v as a function of t yet. Separate instead: dt = dv/f(v) gives time, and ds = v dv/f(v) gives distance.</p>
<div class="lb-ex"><b>Example 3 · A boat coasting to a stop</b>A boat moving at {v03:.0f} m/s shuts off its engine. Water drag gives it a deceleration a = −{k3}v (m/s², v in m/s). How long does it take to slow to {v3:.0f} m/s, and how far does it go?
<p><i>Time:</i> dt = dv/(−{k3}v), so t = (1/{k3}) ln({v03:.0f}/{v3:.0f}) = <b>{t3:.2f} s</b>.</p>
<p><i>Distance:</i> ds = v dv/(−{k3}v) = −dv/{k3}, so s = ({v03:.0f} − {v3:.0f})/{k3} = <b>{s3_:.0f} m</b>.</p>
<p>With this drag law the boat never quite stops (v = {v03:.0f}e^(−{k3}t) never reaches zero) but its total coasting distance is finite: {v03:.0f}/{k3} = {sinf:.0f} m. The constant-acceleration formulas cannot describe this at all.</p></div>
<h5>a given as a function of position</h5>
<p>Springs make a depend on s. Use v dv = f(s) ds, which integrates to ½(v² − v₀²) = ∫f(s) ds.</p>
<div class="lb-ex"><b>Example 4 · A block on a spring</b>A block passes s = 0 moving at {v04:.0f} m/s. A spring gives it acceleration a = −{w2:.0f}s (m/s², s in m). Find its speed at s = 0.3 m and how far it travels before stopping.
<p>v dv = −{w2:.0f}s ds → ½(v² − {v04:.0f}²) = −8s², so v² = {v04**2:.0f} − {w2:.0f}s².</p>
<p>At s = 0.3 m: v = √({v04**2:.0f} − {w2:.0f}(0.09)) = <b>{v_at:.2f} m/s</b>.</p>
<p>It stops where v = 0: s = √({v04**2:.0f}/{w2:.0f}) = <b>{smax:.2f} m</b>. (This is simple harmonic motion, the subject of Chapter 8.)</p></div>

<h4>4. Reading the graphs</h4>
<p>The definitions turn into geometric statements about graphs, which are often the fastest way to see what a motion is doing.</p>
<ul>
<li>The <b>slope</b> of the s–t curve at any instant is v. The slope of the v–t curve is a.</li>
<li>The <b>area</b> under the v–t curve between t₁ and t₂ is the change in position s₂ − s₁ (area below the axis counts as negative).</li>
<li>The area under the a–t curve is the change in velocity v₂ − v₁.</li>
<li>From v dv = a ds: the area under an a–s curve is ½(v₂² − v₁²).</li>
</ul>
<p>Figure 3 shows all three graphs for Example 2. The maximum of s lines up with the zero of v; the maximum of v lines up with the zero of a. Sketching these by eye is a good check on any calculation.</p>
{fig4}
<div class="lb-ex"><b>Example 5 · Distance from a velocity graph</b>A train accelerates uniformly from rest to 12 m/s in 4 s, runs at 12 m/s for 10 s, then brakes uniformly to rest in 6 s. Find the accelerations in each stage and the total distance.
<p>Slopes: 12/4 = 3 m/s², then 0, then −12/6 = −2 m/s².</p>
<p>Areas: ½(4)(12) = 24 m, plus 10(12) = 120 m, plus ½(6)(12) = 36 m, total <b>{d5:.0f} m</b>.</p>
<p>The graph turns a three-stage problem into the area of a trapezoid. With non-constant stages the same idea holds; the areas just need integration.</p></div>

<h4>5. Distance traveled versus displacement</h4>
<p>Displacement is the net change of position, s₂ − s₁, and can be negative. Distance traveled is the total length of path covered and is never negative. They agree only if the particle never reverses. The safe procedure is to find every time where v = 0 in the interval, split the interval at those times, and add the absolute values of the displacements in each piece. Example 2 shows the difference clearly: displacement {s8:.2f} m, distance {dist8:.2f} m.</p>
<div class="lb-note"><b>Units.</b> Most rectilinear errors are unit errors. Convert km/h to m/s by dividing by 3.6, and mi/hr to ft/sec by multiplying by 22/15 (60 mi/hr = 88 ft/sec). Check that the constants in a given law have the units that make a come out in m/s².</div>

<h4>6. Check yourself</h4>
<ul>
<li>A particle has v = −4 m/s and a = +2 m/s². Is it speeding up or slowing down?</li>
<li>Why can’t you use v² = v₀² + 2a(s − s₀) for a block attached to a spring?</li>
<li>The acceleration is given as a = −cv². Which relation do you integrate to find the distance needed to slow from v₁ to v₂?</li>
<li>On a v–t graph, what does the area below the time axis represent?</li>
<li>A particle’s s–t graph has a peak at t = 3 s. What is its velocity there?</li>
<li>Over some interval a particle’s displacement is zero. Must its distance traveled be zero too?</li>
</ul>

<h4>Summary</h4>
<p>Straight-line motion uses one coordinate s, measured from a fixed origin with a chosen positive sense. The basic relations are v = ds/dt, a = dv/dt and, with time eliminated, v dv = a ds. For constant acceleration they integrate to v = v₀ + at, s = s₀ + v₀t + ½at² and v² = v₀² + 2a(s − s₀), which must not be used otherwise. When a depends on t, integrate in time; on v, separate variables with dt = dv/a or ds = v dv/a; on s, integrate v dv = a ds. On graphs, slopes give the next derivative and areas give changes. Find the reversal points before computing a distance traveled.</p>
'''

open('dyrect.html', 'w', encoding='utf-8').write(html)
print('dyrect.html', len(html.split()), 'words (rough)')
