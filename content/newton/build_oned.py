# builds oned.html: the long chapter notes for Newton, Ch 1 (motion in one dimension)
import math

def poly(f, t0, t1, n, X, Y):
    pts = []
    for i in range(n + 1):
        t = t0 + (t1 - t0) * i / n
        x, y = f(t)
        pts.append('%.1f,%.1f' % (X(x), Y(y)))
    return ' '.join(pts)

def panel(ox, oy, w, h, tmax, ymin, ymax, f, title, ylab, ticks, cls='c1', marks=()):
    X = lambda t: ox + w * t / tmax
    Y = lambda v: oy + h - h * (v - ymin) / (ymax - ymin)
    out = ['<text class="ti" x="%d" y="%d">%s</text>' % (ox, oy - 8, title)]
    for v in ticks:
        out.append('<line class="gr" x1="%d" y1="%.1f" x2="%d" y2="%.1f"/><text class="sm" x="%d" y="%.1f" text-anchor="end">%s</text>' % (ox, Y(v), ox + w, Y(v), ox - 4, Y(v) + 3.5, ('%g' % v)))
    zero = Y(0)
    out.append('<line class="ax" x1="%d" y1="%.1f" x2="%d" y2="%.1f"/><line class="ax" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (ox, zero, ox + w, zero, ox, oy, ox, oy + h))
    out.append('<polyline class="%s" points="%s"/>' % (cls, poly(lambda t: (t, f(t)), 0, tmax, 60, X, Y)))
    out.append('<text class="sm" x="%d" y="%.1f" text-anchor="end">t (s)</text>' % (ox + w, zero + 14))
    for t, v in marks:
        out.append('<circle class="dt2" cx="%.1f" cy="%.1f" r="4"/><line class="gr" x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke-dasharray="3 3"/>' % (X(t), Y(v), X(t), oy, X(t), oy + h))
    return ''.join(out)

T = 3.06
fig1 = '<svg viewBox="0 0 660 215" role="img" aria-label="Position, velocity and acceleration graphs of a ball tossed straight up">' + \
    panel(40, 30, 170, 130, T, -4, 12, lambda t: 15 * t - 4.9 * t * t, 'x(t), m', '', [0, 4, 8, 12], 'c1', [(1.53, 11.48)]) + \
    panel(270, 30, 170, 130, T, -16, 16, lambda t: 15 - 9.8 * t, 'v(t), m/s', '', [-15, 0, 15], 'c2', [(1.53, 0)]) + \
    panel(500, 30, 150, 130, T, -12, 4, lambda t: -9.8, 'a(t), m/s²', '', [-9.8, 0], 'c3', [(1.53, -9.8)]) + \
    '<text class="sm" x="125" y="190" text-anchor="middle">top of the path: x is largest,</text><text class="sm" x="125" y="204" text-anchor="middle">slope of x is zero</text>' + \
    '<text class="sm" x="355" y="190" text-anchor="middle">v crosses zero at the top</text><text class="sm" x="355" y="204" text-anchor="middle">(slope of v is still −9.8)</text>' + \
    '<text class="sm" x="575" y="190" text-anchor="middle">a is −9.8 the whole time,</text><text class="sm" x="575" y="204" text-anchor="middle">including at the top</text></svg>'

# figure 2: v-t area
ox, oy, w, h = 60, 30, 380, 190
X = lambda t: ox + w * t / 5.5
Y = lambda v: oy + h - h * v / 16.0
fig2 = '<svg viewBox="0 0 640 260" role="img" aria-label="Velocity against time for constant acceleration, with the area under the line shaded">'
for v in (0, 4, 8, 12, 16):
    fig2 += '<line class="gr" x1="%d" y1="%.1f" x2="%d" y2="%.1f"/><text class="sm" x="%d" y="%.1f" text-anchor="end">%d</text>' % (ox, Y(v), ox + w, Y(v), ox - 6, Y(v) + 3.5, v)
for t in range(0, 6):
    fig2 += '<text class="sm" x="%.1f" y="%d" text-anchor="middle">%d</text>' % (X(t), oy + h + 16, t)
fig2 += '<polygon class="fl" points="%.1f,%.1f %.1f,%.1f %.1f,%.1f %.1f,%.1f"/>' % (X(0), Y(0), X(0), Y(4), X(5), Y(14), X(5), Y(0))
fig2 += '<polyline class="ax" points="%.1f,%.1f %.1f,%.1f"/><line class="ax" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (X(0), Y(0), X(5.5), Y(0), ox, oy, ox, oy + h)
fig2 += '<line class="gr" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke-dasharray="4 3"/>' % (X(0), Y(4), X(5), Y(4))
fig2 += '<polyline class="c2" points="%.1f,%.1f %.1f,%.1f"/><circle class="dt2" cx="%.1f" cy="%.1f" r="4"/><circle class="dt2" cx="%.1f" cy="%.1f" r="4"/>' % (X(0), Y(4), X(5.5), Y(15.0), X(0), Y(4), X(5), Y(14))
fig2 += '<text x="%.1f" y="%.1f" class="sm">v₀ = 4 m/s</text><text x="%.1f" y="%.1f" class="sm">v = 14 m/s at t = 5 s</text>' % (X(0) + 8, Y(4) + 16, X(5) - 118, Y(14) - 10)
fig2 += '<text x="%.1f" y="%.1f" text-anchor="middle">rectangle: v₀t = 20 m</text><text x="%.1f" y="%.1f" text-anchor="middle">triangle: ½(v − v₀)t = 25 m</text>' % (X(2.5), Y(1.4), X(3.55), Y(7.6) - 0)
fig2 += '<text class="sm" x="%d" y="%d" text-anchor="middle">t (s)</text><text class="ti" x="%d" y="%d">v (m/s)</text>' % (ox + w // 2, oy + h + 34, ox, oy - 8)
fig2 += '<text x="470" y="90">slope = a = 2 m/s²</text><text x="470" y="112">area = Δx = 45 m</text><text class="sm" x="470" y="134">(20 + 25 = 45 = x − x₀)</text></svg>'

# figure 3: strobe of the toss with velocity arrows
x0 = 60; dx = 85
base = 170; sc = 8.0  # px per m
fig3 = '<svg viewBox="0 0 660 250" role="img" aria-label="Positions and velocities of a ball tossed upward at half-second steps">'
fig3 += '<line class="ax" x1="30" y1="%d" x2="640" y2="%d"/><text class="sm" x="640" y="%d" text-anchor="end">ground</text>' % (base, base, base - 6)
for i in range(0, 7):
    t = 0.5 * i
    x = 15 * t - 4.9 * t * t
    v = 15 - 9.8 * t
    cx = x0 + i * dx
    cy = base - x * sc
    fig3 += '<line class="gr" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (cx, base, cx, cy)
    fig3 += '<circle class="dt" cx="%d" cy="%.1f" r="6"/>' % (cx, cy)
    if abs(v) > 0.3:
        ex = cy - v * 2.2
        hd = 7 if v > 0 else -7
        fig3 += '<line class="arr" x1="%d" y1="%.1f" x2="%d" y2="%.1f"/><polygon class="arrh" points="%d,%.1f %d,%.1f %d,%.1f"/>' % (cx + 14, cy, cx + 14, ex, cx + 14, ex, cx + 9, ex + hd, cx + 19, ex + hd)
    fig3 += '<text class="sm" x="%d" y="%d" text-anchor="middle">t = %.1f s</text><text class="sm" x="%d" y="%d" text-anchor="middle">v = %+.1f</text>' % (cx, base + 44, t, cx, base + 58, v)
fig3 += '<text class="ti" x="30" y="22">Same toss, one frame every 0.5 s: dot = position, arrow = velocity (m/s)</text><text class="sm" x="30" y="40">The arrows shrink going up, vanish at the top (t ≈ 1.5 s), then grow downward. Acceleration is −9.8 m/s² in every frame.</text></svg>'

# figure 4: catch-up
ox, oy, w, h = 60, 30, 420, 190
X = lambda t: ox + w * t / 25
Y = lambda x: oy + h - h * x / 700.0
fig4 = '<svg viewBox="0 0 640 262" role="img" aria-label="Position against time for a truck that starts from rest and a car at constant speed">'
for v in (0, 200, 400, 600):
    fig4 += '<line class="gr" x1="%d" y1="%.1f" x2="%d" y2="%.1f"/><text class="sm" x="%d" y="%.1f" text-anchor="end">%d</text>' % (ox, Y(v), ox + w, Y(v), ox - 6, Y(v) + 3.5, v)
for t in (0, 5, 10, 15, 20, 25):
    fig4 += '<text class="sm" x="%.1f" y="%d" text-anchor="middle">%d</text>' % (X(t), oy + h + 16, t)
fig4 += '<line class="ax" x1="%d" y1="%d" x2="%d" y2="%d"/><line class="ax" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (ox, oy + h, ox + w, oy + h, ox, oy, ox, oy + h)
fig4 += '<polyline class="c2" points="%.1f,%.1f %.1f,%.1f"/>' % (X(0), Y(0), X(25), Y(500))
fig4 += '<polyline class="c1" points="%s"/>' % poly(lambda t: (t, t * t), 0, 25, 50, X, Y)
fig4 += '<circle class="dt" cx="%.1f" cy="%.1f" r="5"/><line class="gr" x1="%.1f" y1="%.1f" x2="%.1f" y2="%d" stroke-dasharray="3 3"/><line class="gr" x1="%d" y1="%.1f" x2="%.1f" y2="%.1f" stroke-dasharray="3 3"/>' % (X(20), Y(400), X(20), Y(400), X(20), oy + h, ox, Y(400), X(20), Y(400))
fig4 += '<text x="%.1f" y="%.1f">meet: t = 20 s, x = 400 m</text>' % (X(20) - 150, Y(400) - 14)
fig4 += '<text class="ti" x="%d" y="%d">x (m)</text><text class="sm" x="%d" y="%d" text-anchor="middle">t (s)</text>' % (ox, oy - 8, ox + w // 2, oy + h + 34)
fig4 += '<text x="500" y="70" class="ti" style="fill:#f59e0b">car, 20 m/s</text><text class="sm" x="500" y="86">straight line: slope 20</text><text x="500" y="124" class="ti" style="fill:var(--ly-acc,#2dd4bf)">truck, from rest</text><text class="sm" x="500" y="140">parabola: x = ½(2)t²</text><text class="sm" x="500" y="156">slope grows with time</text></svg>'

html = f'''
<h4>What this chapter is for</h4>
<p>Mechanics tries to answer one question: <b>if I know the state of a system now, where will it be later?</b> For a single particle moving along a straight line, the state is just two numbers, its position and its velocity. Everything in this chapter is about describing that state precisely (kinematics) and about the one case of motion simple enough to solve completely with algebra: motion with constant acceleration. In the next chapters forces explain <i>why</i> the acceleration is what it is (dynamics), but the language you build here carries through the whole course.</p>
<p>By the end you should be able to: read position, velocity and acceleration graphs and move between them using slopes and areas; choose the right constant-acceleration equation from what is given and what is asked; handle free fall; and set up two-object problems by writing a position function for each object and asking when they are equal.</p>

<h4>1. Position, displacement and distance</h4>
<p>To say where something is, you need an <b>origin</b> and a <b>positive direction</b>. Both are your choice, and the physics does not care which you pick, but you must pick them once and then stay consistent. The <b>position</b> x is the signed distance from the origin: positive on the positive side, negative on the other.</p>
<p><b>Displacement</b> is the change in position, Δx = x<sub>f</sub> − x<sub>i</sub>. It depends only on the end points. <b>Distance traveled</b> is the total length of the path and is never negative. If you walk 3 m east and then 3 m back, your displacement is 0 but you traveled 6 m.</p>
<div class="lb-note"><b>Units come with the answer.</b> A position is meters, a velocity is meters per second, an acceleration is meters per second squared. A number without units is not an answer, and checking that the units of your result match what you asked for is the cheapest error check in physics.</div>

<h4>2. Velocity: how fast and which way</h4>
<p>The <b>average velocity</b> over an interval is the displacement divided by the time it took:</p>
<div class="lb-eq">v<sub>avg</sub> = Δx / Δt = (x<sub>f</sub> − x<sub>i</sub>) / (t<sub>f</sub> − t<sub>i</sub>)</div>
<p>On a graph of x against t this is the slope of the straight line joining two points (a secant). To get the velocity <i>at an instant</i> you shrink the interval toward zero. That limit is the derivative:</p>
<div class="lb-eq">v = dx/dt = lim<sub>Δt→0</sub> Δx/Δt</div>
<p>So the <b>instantaneous velocity is the slope of the tangent line</b> to x(t). For the toss in Figure 1, x(t) = 15t − 4.9t², and differentiating gives v(t) = 15 − 9.8t. At t = 0 the slope is +15 m/s (rising fast); at t ≈ 1.53 s the slope is 0 (the top); after that it is negative.</p>
<p><b>Velocity is signed, speed is not.</b> Velocity of −5 m/s means moving at 5 m/s in the negative direction. <b>Speed</b> is the size of the velocity, |v|. Average speed (distance divided by time) is not the size of average velocity, because distance and displacement differ whenever the motion reverses.</p>

<h4>3. Acceleration: how velocity changes</h4>
<p>Acceleration does for velocity what velocity does for position:</p>
<div class="lb-eq">a<sub>avg</sub> = Δv / Δt &nbsp;&nbsp; a = dv/dt = d²x/dt²</div>
<p>It is the slope of the v(t) graph and the curvature of the x(t) graph. Its sign alone does <b>not</b> tell you whether you are speeding up. The rule is about <i>comparing</i> signs:</p>
<ul>
<li>v and a have the <b>same sign</b>: the object is speeding up.</li>
<li>v and a have <b>opposite signs</b>: the object is slowing down.</li>
<li>v = 0 with a ≠ 0: momentarily at rest, about to move in the direction of a.</li>
</ul>
<p>A ball thrown upward has v &gt; 0 and a = −9.8, so it slows down; on the way back v &lt; 0 and a &lt; 0, so it speeds up, all with the same acceleration.</p>

<h4>4. Reading and translating graphs</h4>
<p>You can move between the three graphs using only two operations, <b>slope</b> (go from x to v to a) and <b>area</b> (go from a to v to x). The area under a v–t curve between two times is the displacement; the area under an a–t curve is the change in velocity. Areas below the axis count as negative.</p>
<figure>{fig1}<figcaption><b>Figure 1.</b> A ball tossed up at 15 m/s from the ground, plotted three ways. The orange dot marks the top. The slope of x(t) gives v(t); the slope of v(t) gives a(t). Notice that a never changes, even where v passes through zero.</figcaption></figure>
<table><tr><th>If you have…</th><th>…and you want</th><th>Do this</th></tr>
<tr><td>x(t)</td><td>v(t)</td><td>slope (derivative)</td></tr>
<tr><td>v(t)</td><td>a(t)</td><td>slope (derivative)</td></tr>
<tr><td>a(t)</td><td>Δv</td><td>area under the curve</td></tr>
<tr><td>v(t)</td><td>Δx</td><td>area under the curve</td></tr></table>

<h4>5. Constant acceleration: where the four equations come from</h4>
<p>Many real motions (free fall, braking on a straight road, a cart on a ramp) have acceleration that is very nearly constant. Start from that one assumption and integrate. Since a is constant, the area under the a–t graph from 0 to t is just a·t, so</p>
<div class="lb-eq">v = v₀ + at</div>
<p>The velocity graph is a straight line with slope a. The displacement is the area under that line. Split it into a rectangle (height v₀, width t) and a triangle (base t, height at):</p>
<div class="lb-eq">x − x₀ = v₀t + ½at²</div>
<figure>{fig2}<figcaption><b>Figure 2.</b> A cart with v₀ = 4 m/s and a = 2 m/s² for 5 s. The rectangle is the distance it would cover at constant v₀ (20 m); the triangle is the extra distance gained from accelerating (25 m). Total displacement 45 m, and v = 4 + 2(5) = 14 m/s.</figcaption></figure>
<p>Two more equations come from algebra on the first two. The average of a straight-line velocity is the average of its end values, so the displacement is the average velocity times t. Eliminating t between the first two equations gives a relation with no time in it:</p>
<div class="lb-eq">x − x₀ = ½(v₀ + v)t<br>v² = v₀² + 2a(x − x₀)</div>
<p>That is the whole toolkit. They are <b>valid only while a is constant</b>, and each equation is missing exactly one of the five quantities, which is how you choose between them:</p>
<table><tr><th>Equation</th><th>Missing quantity</th><th>Use it when you do not know or need…</th></tr>
<tr><td>v = v₀ + at</td><td>x − x₀</td><td>the distance</td></tr>
<tr><td>x − x₀ = v₀t + ½at²</td><td>v</td><td>the final velocity</td></tr>
<tr><td>v² = v₀² + 2a(x − x₀)</td><td>t</td><td>the time</td></tr>
<tr><td>x − x₀ = ½(v₀ + v)t</td><td>a</td><td>the acceleration</td></tr></table>
<p><b>How to choose.</b> List the five quantities (x − x₀, v₀, v, a, t). Mark the three you know and the one you want. The one left over is the one you do not care about; pick the equation that is missing it.</p>

<h4>6. Free fall</h4>
<p>Near the Earth's surface, ignoring air resistance, every falling or tossed object has the same constant acceleration of magnitude g = 9.80 m/s² directed downward. With <b>up as positive</b>, that is a = −9.80 m/s² at every moment: on the way up, at the very top, and on the way down. Mass does not matter, which is why a hammer and a feather fall together in a vacuum.</p>
<figure>{fig3}<figcaption><b>Figure 3.</b> A strobe view of the toss in Figure 1. The velocity arrows shrink by 4.9 m/s every half second. The path up and the path down are mirror images in time: at height h the speed is the same going up as going down.</figcaption></figure>
<p>Three results follow from the equations and are worth knowing so you do not have to rederive them:</p>
<ul>
<li><b>Time to the top:</b> set v = 0 in v = v₀ − gt, so t<sub>top</sub> = v₀/g (1.53 s for v₀ = 15 m/s).</li>
<li><b>Maximum height above the launch point:</b> set v = 0 in v² = v₀² − 2gΔx, so Δx<sub>max</sub> = v₀²/(2g) (11.5 m here).</li>
<li><b>Symmetry:</b> returning to the launch height takes twice the time to the top, and the landing speed equals the launch speed.</li>
</ul>
<div class="lb-note"><b>The top of the path.</b> At the top v = 0 but a is still −9.80 m/s². If the acceleration were really zero there, the ball would stay at the top forever. It is the constant downward acceleration that turns the motion around.</div>

<h4>7. Two objects, or two stages</h4>
<p>Hard-looking problems usually come apart into pieces you already know:</p>
<ul>
<li><b>Two objects.</b> Write x(t) for each, with the same origin and the same clock. "They meet" means x₁(t) = x₂(t). "One catches the other" is the same equation, and the answer you want is usually the root with t &gt; 0.</li>
<li><b>Two stages.</b> Treat each stage separately with its own constant a. The final position and velocity of stage 1 are the initial values for stage 2. Never apply one equation across a change in acceleration.</li>
</ul>
<figure>{fig4}<figcaption><b>Figure 4.</b> A truck starts from rest at x = 0 with a = 2 m/s² just as a car passes it at a steady 20 m/s. Where the curves cross, they are in the same place at the same time. The truck's slope (its velocity) is still smaller than the car's at first, but it keeps growing.</figcaption></figure>

<h4>8. A routine that works</h4>
<ol>
<li>Draw a sketch and put the origin and the positive direction on it.</li>
<li>List what you know with signs (v₀, a, x₀, t…) and what you want. Remember hidden information: "starts from rest" means v₀ = 0, "comes to a stop" means v = 0, "dropped" means v₀ = 0.</li>
<li>Pick the equation that contains your unknown and no other unknown.</li>
<li>Solve it symbolically first, then substitute numbers with units.</li>
<li>Check: the sign, the size, and the units. Does the answer make sense (a car should not stop in 0.01 m)?</li>
</ol>

<h4>9. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · Braking</b>A car moving at 30 m/s brakes with constant deceleration of 6.0 m/s². How far does it go before it stops, and how long does that take?
<p>Take the direction of motion as positive, so v₀ = +30, v = 0, a = −6.0. The distance is wanted and time is not, so use v² = v₀² + 2aΔx:</p>
<p>0 = 30² + 2(−6.0)Δx, so Δx = 900/12 = <b>75 m</b>. For the time use v = v₀ + at: 0 = 30 − 6.0t, so t = <b>5.0 s</b>. Check with Δx = ½(v₀ + v)t = ½(30)(5.0) = 75 m. ✓</p></div>
<div class="lb-ex"><b>Example 2 · Dropping a stone</b>A stone is dropped from the top of an 80 m cliff. How long does it fall and how fast is it going when it lands?
<p>Take up as positive, origin at the top, so x₀ = 0, x = −80, v₀ = 0, a = −9.8. Use x − x₀ = v₀t + ½at²: −80 = ½(−9.8)t², so t² = 16.3 and t = <b>4.04 s</b>. Then v = −9.8(4.04) = <b>−39.6 m/s</b> (downward). The negative sign is the direction, not an error. Check with v² = 2(9.8)(80) = 1568, so |v| = 39.6. ✓</p></div>
<div class="lb-ex"><b>Example 3 · Toss from a ledge</b>A ball is thrown straight up at 15 m/s from a point 2.0 m above the ground. When does it hit the ground, and what is its velocity then?
<p>Up positive, origin at the ground: x₀ = 2.0, v₀ = +15, a = −9.8, final x = 0. Then 0 = 2.0 + 15t − 4.9t², or 4.9t² − 15t − 2.0 = 0. The quadratic formula gives t = [15 ± √(225 + 39.2)]/9.8 = (15 ± 16.26)/9.8, so t = 3.19 s or t = −0.13 s. The negative root is before the throw, so it is rejected. <b>t = 3.19 s.</b></p>
<p>Velocity: v = 15 − 9.8(3.19) = <b>−16.2 m/s</b>. Check: v² = 15² + 2(9.8)(2.0) = 264.2, so |v| = 16.3. ✓ Notice it is faster than the launch speed because it ended lower than it started.</p></div>
<div class="lb-ex"><b>Example 4 · A truck catches a car</b>A car passes a stationary truck at a steady 20 m/s. At that instant the truck starts to accelerate at 2.0 m/s². When and where does the truck catch up, and how fast is it moving then?
<p>Origin at the truck's start, clock starts as the car passes. Car: x<sub>c</sub> = 20t. Truck: x<sub>t</sub> = ½(2.0)t² = t². Set them equal: t² = 20t, so t = 0 (the start) or <b>t = 20 s</b>. Then x = 20(20) = <b>400 m</b>. The truck's speed is v = 2.0(20) = <b>40 m/s</b>, twice the car's. (See Figure 4: the truck is still behind until the crossing and then pulls ahead.)</p></div>
<div class="lb-ex"><b>Example 5 · A trip in three stages</b>A train accelerates at 3.0 m/s² for 8.0 s, cruises for 10 s, then brakes at 4.0 m/s² until it stops. Find the total distance and total time.
<p><b>Stage 1:</b> v = 3.0(8.0) = 24 m/s and Δx = ½(3.0)(8.0)² = 96 m. <b>Stage 2:</b> constant 24 m/s for 10 s, Δx = 240 m. <b>Stage 3:</b> v₀ = 24, v = 0, a = −4.0. Time: t = 24/4.0 = 6.0 s. Distance: Δx = 24²/(2·4.0) = 72 m. <b>Total: 96 + 240 + 72 = 408 m in 8 + 10 + 6 = 24 s.</b> A v–t sketch (ramp up, flat, ramp down) is a trapezoid whose area is the same 408 m.</p></div>

<h4>10. Check yourself</h4>
<ul>
<li>Can you sketch v(t) and a(t) from an x(t) graph, and the reverse, using only slope and area?</li>
<li>For a ball at the top of its flight, what are v and a? (v = 0, a = −9.8 m/s².)</li>
<li>Which constant-acceleration equation has no time in it? Which has no acceleration?</li>
<li>Two cars start from the same place; one is at constant speed and one accelerates. What does it mean on an x–t graph when the curves cross?</li>
<li>Why is the negative root of a quadratic in t usually thrown away, and when is it not?</li>
</ul>
<h4>Summary</h4>
<p>Position, velocity and acceleration are linked by derivatives (slopes) and integrals (areas). With constant acceleration these links become four algebraic equations, each missing one of five quantities, and you pick the one that matches what the problem gives and asks for. Free fall is just constant acceleration with a = −9.80 m/s² (up positive), including at the top of the path. Multi-object and multi-stage problems become one equation per object or per stage, joined by a shared time or a shared end state.</p>
'''
open('oned.html', 'w', encoding='utf-8').write(html)
print(len(html.split()), 'words')
