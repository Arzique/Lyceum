# builds dyxy.html: full chapter notes for Varignon Dynamics, Arts. 2/3 and 2/4 (rectangular coordinates, projectiles). Run from this folder.
import math
from figs import *

g = 9.81

# ---------- Figure 1: path, position, velocity, acceleration ----------
O = (70, 250)
pathf = lambda u: (O[0] + 40 + 520 * u, O[1] - 40 - 180 * math.sin(math.pi * u * 0.9) + 40 * u)
pts = [pathf(i / 80) for i in range(81)]
b = line(O[0], O[1], 680, O[1], 'ax') + line(O[0], O[1], O[0], 20, 'ax') + t(684, O[1] + 4, 'x', 'sm') + t(O[0] - 4, 16, 'y', 'sm', 'middle') + t(O[0] - 10, O[1] + 14, 'O', 'ti')
b += poly(pts, 'gr') + path('M' + ' L'.join('%.1f,%.1f' % p for p in pts), 'ax', '5 4')
u = 0.32
P = pathf(u); P2 = pathf(u + 0.01)
tx_, ty_ = P2[0] - P[0], P2[1] - P[1]; L = math.hypot(tx_, ty_); tx_, ty_ = tx_ / L, ty_ / L
b += carrow(O[0], O[1], P[0], P[1], SKY) + ct((O[0] + P[0]) / 2 - 18, (O[1] + P[1]) / 2, 'r', SKY, 'end', 13, True)
b += circle(P[0], P[1], 5, 'dt') + t(P[0] - 6, P[1] - 12, 'P', 'ti', 'end')
b += carrow(P[0], P[1], P[0] + 110 * tx_, P[1] + 110 * ty_, TEAL) + ct(P[0] + 116 * tx_, P[1] + 116 * ty_, 'v (tangent)', TEAL, 'start', 12, True)
b += carrow(P[0], P[1], P[0] + 40, P[1] + 85, PINK) + ct(P[0] + 46, P[1] + 92, 'a (not tangent)', PINK, 'start', 12, True)
b += col(P[0], P[1], P[0] + 110 * tx_, P[1], '#94a3b8', 1.2, '4 3') + col(P[0] + 110 * tx_, P[1], P[0] + 110 * tx_, P[1] + 110 * ty_, '#94a3b8', 1.2, '4 3')
b += t(P[0] + 55 * tx_, P[1] + 14, 'vₓ', 'sm', 'middle') + t(P[0] + 110 * tx_ + 6, P[1] + 55 * ty_, 'v_y', 'sm')
b += t(560, 60, 'path', 'sm')
fig1 = fig(1, svg(720, 280, 'A curved path in the x-y plane with the position vector r, the velocity vector tangent to the path and the acceleration vector pointing off the path', b),
           'Plane curvilinear motion. The position vector r runs from the fixed origin to the particle. The velocity is always tangent to the path; its components are vₓ = ẋ and v_y = ẏ. The acceleration generally points off the path, toward the inside of the curve.')

# ---------- Figure 2: projectile with velocity components ----------
v0, th = 25.0, 40.0
vx, vy0 = v0 * math.cos(math.radians(th)), v0 * math.sin(math.radians(th))
T = 2 * vy0 / g; Rg = vx * T; H = vy0 ** 2 / (2 * g)
sx, sy = 9.0, 9.0
gx, gy = 60, 250
b = ground(30, 690, gy)
b += path('M' + ' L'.join('%.1f,%.1f' % (gx + sx * vx * (T * i / 60), gy - sy * (vy0 * (T * i / 60) - 0.5 * g * (T * i / 60) ** 2)) for i in range(61)), 'c1')
for frac in (0.0, 0.25, 0.5, 0.75, 1.0):
    tt = T * frac; X = gx + sx * vx * tt; Y = gy - sy * (vy0 * tt - 0.5 * g * tt * tt); vyy = vy0 - g * tt
    k = 3.0
    b += circle(X, Y, 4, 'dt2')
    b += carrow(X, Y, X + k * vx, Y, SKY, 1.8)
    if abs(vyy) > 0.5:
        b += carrow(X, Y, X, Y - k * vyy, PINK, 1.8)
b += ct(gx + 3 * vx + 4, gy - 8, 'vₓ', SKY, 'start', 12, True) + ct(gx - 6, gy - 3 * vy0, 'v_y', PINK, 'end', 12, True)
b += t(gx + sx * Rg / 2, gy - sy * H - 30, 'top: v_y = 0, v = vₓ', 'sm', 'middle')
b += line(gx + sx * Rg / 2, gy, gx + sx * Rg / 2, gy - sy * H, 'gr', '4 3') + t(gx + sx * Rg / 2 + 6, gy - sy * H / 2, 'h = %.1f m' % H, 'sm')
b += line(gx, gy + 22, gx + sx * Rg, gy + 22, 'ax') + t(gx + sx * Rg / 2, gy + 38, 'R = %.1f m' % Rg, 'sm', 'middle')
b += t(560, 80, 'vₓ never changes (aₓ = 0)', 'sm') + t(560, 96, 'v_y drops by g each second', 'sm')
fig2 = fig(2, svg(720, 290, 'Projectile path with horizontal velocity components that stay the same and vertical components that shrink, vanish at the top and reverse', b),
           'A projectile launched at 25 m/s and 40° (Example 2). The blue horizontal component is the same at every point. The pink vertical component shrinks by 9.81 m/s every second, is zero at the top, and comes back down with the same size it started with on level ground.')

# ---------- Figure 3: range against angle ----------
ox, oy, w, h = 80, 30, 520, 180
X = lambda a: ox + w * a / 90.0
Y = lambda r: oy + h - h * r / 70.0
b = line(ox, oy + h, ox + w, oy + h) + line(ox, oy, ox, oy + h) + t(ox + w, oy + h + 32, 'launch angle θ (degrees)', 'sm', 'end') + t(ox, oy - 10, 'range R (m), v₀ = 25 m/s', 'ti')
for a in (0, 15, 30, 45, 60, 75, 90):
    b += t(X(a), oy + h + 16, '%d' % a, 'sm', 'middle')
for r in (20, 40, 60):
    b += line(ox, Y(r), ox + w, Y(r), 'gr') + t(ox - 6, Y(r) + 4, '%d' % r, 'sm', 'end')
b += curve(lambda a: v0 ** 2 * math.sin(math.radians(2 * a)) / g, 0, 90, X, Y, 90, 'c1')
r30 = v0 ** 2 * math.sin(math.radians(60)) / g
b += circle(X(30), Y(r30), 4, 'dt2') + circle(X(60), Y(r30), 4, 'dt2') + line(X(30), Y(r30), X(60), Y(r30), 'ax', '4 3') + t(X(45), Y(r30) + 16, '30° and 60° land together', 'sm', 'middle')
b += circle(X(45), Y(v0 ** 2 / g), 4, 'dt') + t(X(45), Y(v0 ** 2 / g) - 8, 'max at 45°: v₀²/g = %.1f m' % (v0 ** 2 / g), 'sm', 'middle')
fig3 = fig(3, svg(660, 250, 'Range over level ground against launch angle: a symmetric hump peaking at 45 degrees', b),
           'Range over level ground for a 25 m/s launch, R = v₀² sin 2θ/g. Complementary angles (θ and 90° − θ) give the same range; the high one takes longer and climbs higher. The formula applies only when the landing point is at the launch height.')

# ---------- worked numbers ----------
# Ex 1: x = 2t^2, y = t^3 - 3t at t = 2
t1 = 2.0
x1, y1 = 2 * t1 ** 2, t1 ** 3 - 3 * t1
vx1, vy1 = 4 * t1, 3 * t1 ** 2 - 3
ax1, ay1 = 4.0, 6 * t1
v1 = math.hypot(vx1, vy1); a1 = math.hypot(ax1, ay1); ang1 = math.degrees(math.atan2(vy1, vx1))
at1 = (ax1 * vx1 + ay1 * vy1) / v1; an1 = math.sqrt(a1 ** 2 - at1 ** 2)
# Ex 2: level ground
# (v0, th, vx, vy0, T, Rg, H above)
# Ex 3: thrown horizontally from 20 m
h3, u3 = 20.0, 15.0
t3 = math.sqrt(2 * h3 / g); x3 = u3 * t3; vy3 = g * t3; v3 = math.hypot(u3, vy3); a3 = math.degrees(math.atan(vy3 / u3))
# Ex 4: hit a target 40 m away, 8 m up, v0 = 25
xT, yT = 40.0, 8.0
A = g * xT ** 2 / (2 * v0 ** 2)
disc = xT ** 2 - 4 * A * (A + yT)
T1 = (xT + math.sqrt(disc)) / (2 * A); T2 = (xT - math.sqrt(disc)) / (2 * A)
thA, thB = math.degrees(math.atan(T1)), math.degrees(math.atan(T2))
tA = xT / (v0 * math.cos(math.radians(thA))); tB = xT / (v0 * math.cos(math.radians(thB)))

html = f'''<h4>What this module is for</h4>
<p>Most motion is not along a straight line. A ball arcs through the air, a car follows a winding road, a robot arm’s tip sweeps a curve. When the path stays in one plane, two coordinates locate the particle. This module uses the simplest pair, rectangular x and y, and applies them to the most important plane motion of all: a projectile moving under gravity alone.</p>
<p>By the end you should be able to: write the velocity and acceleration of a particle from x(t) and y(t); explain why the velocity is tangent to the path and the acceleration usually is not; split any projectile into a constant-velocity horizontal motion and a constant-acceleration vertical motion; and solve for flight time, range, height and launch angle, including launches from and landings at different heights.</p>

<h4>1. Plane curvilinear motion</h4>
<p>Let a particle move along a curved path in the x-y plane. Its <b>position vector</b> r runs from a fixed origin O to the particle. As the particle moves, r changes in both length and direction. The velocity is the time rate of change of r, and the acceleration is the time rate of change of v:</p>
<div class="lb-eq">v = dr/dt = ṙ &nbsp;&nbsp;&nbsp; a = dv/dt = v̇</div>
<p>Over a short time Δt the particle moves a small step Δr along the path. As Δt shrinks, that step lines up with the path, so <b>the velocity is always tangent to the path</b>. Its magnitude is the speed, v = ds/dt, where s is distance measured along the path.</p>
<p>The acceleration is a different story. It measures how the velocity vector changes, and the velocity can change in two ways: in size (speeding up or slowing down) and in direction (turning). Unless the path is straight, the turning part points toward the inside of the curve, so <b>the acceleration is generally not tangent to the path</b>. Forgetting this is the root of many errors: a car going around a curve at steady speed still accelerates.</p>
{fig1}
<p>A handy picture is the <b>hodograph</b>: draw every velocity vector from one common point. The tips trace a curve, and the acceleration is tangent to that curve, just as velocity is tangent to the path. You will not need to draw hodographs, but the idea explains why a is “to v as v is to r”.</p>

<h4>2. Rectangular components</h4>
<p>With fixed unit vectors i and j along x and y, the position is r = xi + yj. Because i and j never change direction, differentiating is easy: just differentiate each component.</p>
<div class="lb-eq">r = xi + yj<br>v = ẋi + ẏj, &nbsp; vₓ = ẋ, v_y = ẏ<br>a = ẍi + ÿj, &nbsp; aₓ = ẍ = v̇ₓ, a_y = ÿ = v̇_y</div>
<p>The magnitudes follow from Pythagoras, v = √(vₓ² + v_y²) and a = √(aₓ² + a_y²), and the direction of travel is tan θ = v_y/vₓ. The great advantage is that the x motion and the y motion are <b>two separate rectilinear problems</b>, each using everything from the previous module. They are tied together only by sharing the same time t. If you need the shape of the path y(x), eliminate t between x(t) and y(t).</p>
<div class="lb-ex"><b>Example 1 · Motion given by x(t) and y(t)</b>A particle moves with x = 2t² and y = t³ − 3t (meters, t in seconds). Find its velocity and acceleration at t = 2 s, and split the acceleration into components along and across the path.
<p>Position: x = {x1:.0f} m, y = {y1:.0f} m.</p>
<p>Velocity: vₓ = 4t = {vx1:.0f} m/s, v_y = 3t² − 3 = {vy1:.0f} m/s, so v = √({vx1:.0f}² + {vy1:.0f}²) = <b>{v1:.2f} m/s</b> at {ang1:.1f}° above the x axis.</p>
<p>Acceleration: aₓ = 4 m/s², a_y = 6t = {ay1:.0f} m/s², so a = <b>{a1:.2f} m/s²</b> at {math.degrees(math.atan2(ay1, ax1)):.1f}°. It is not along v.</p>
<p>The component along the path is a·v/v = ({ax1:.0f}·{vx1:.0f} + {ay1:.0f}·{vy1:.0f})/{v1:.2f} = {at1:.2f} m/s² (the particle is speeding up). The component across the path is √({a1:.2f}² − {at1:.2f}²) = {an1:.2f} m/s² (it is turning). The next module names these the tangential and normal components.</p></div>

<h4>3. Projectile motion</h4>
<p>A body thrown through the air, with air resistance neglected, is acted on by its weight alone. Take x horizontal and y vertically up. Then the acceleration is the same at every instant:</p>
<div class="lb-eq">aₓ = 0 &nbsp;&nbsp;&nbsp; a_y = −g</div>
<p>Each direction is now a constant-acceleration problem. With launch speed v₀ at angle θ above the horizontal, from (x₀, y₀):</p>
<div class="lb-eq">horizontal: vₓ = v₀ cos θ (constant), &nbsp; x = x₀ + (v₀ cos θ)t<br>vertical: v_y = v₀ sin θ − gt, &nbsp; y = y₀ + (v₀ sin θ)t − ½gt², &nbsp; v_y² = (v₀ sin θ)² − 2g(y − y₀)</div>
<p>Notice that the horizontal velocity never changes, and the mass does not appear anywhere. A heavy ball and a light ball launched the same way follow the same path (as long as drag really is negligible). Eliminating t gives the path, a parabola:</p>
<div class="lb-eq">y − y₀ = (x − x₀) tan θ − g(x − x₀)² / (2v₀² cos²θ)</div>
{fig2}
<h5>Level ground</h5>
<p>When the projectile lands at the height it started from, the motion is symmetric. Setting y = y₀ gives the flight time, the top is reached at half that time, and:</p>
<div class="lb-eq">t<sub>flight</sub> = 2v₀ sin θ / g &nbsp;&nbsp; h = (v₀ sin θ)² / (2g) &nbsp;&nbsp; R = v₀² sin 2θ / g</div>
<div class="lb-ex"><b>Example 2 · Range and height over level ground</b>A ball is kicked at {v0:.0f} m/s, {th:.0f}° above level ground. Find the time of flight, the greatest height and the range.
<p>Components: vₓ = {v0:.0f} cos {th:.0f}° = {vx:.2f} m/s, v_y0 = {v0:.0f} sin {th:.0f}° = {vy0:.2f} m/s.</p>
<p>Flight time: t = 2({vy0:.2f})/9.81 = <b>{T:.2f} s</b>. Height: h = {vy0:.2f}²/(2 × 9.81) = <b>{H:.2f} m</b>.</p>
<p>Range: R = {vx:.2f}({T:.3f}) = <b>{Rg:.1f} m</b>. (Check with the formula: {v0:.0f}² sin {2*th:.0f}°/9.81 = {v0**2*math.sin(math.radians(2*th))/g:.1f} m ✓.)</p></div>
{fig3}
<p>Figure 3 shows the range as a function of angle. It is greatest at 45°, and any two angles that add to 90° give the same range. In practice, air drag lowers the best angle below 45° and makes the path steeper on the way down, which is why the level-ground formulas are a first estimate for sports and a poor one for long-range artillery.</p>
<div class="lb-note"><b>Warning.</b> R = v₀² sin 2θ/g and h = (v₀ sin θ)²/(2g) assume level ground. If the landing point is higher or lower than the launch point, go back to the x(t) and y(t) equations and solve for t from the vertical equation.</div>
<h5>Different launch and landing heights</h5>
<p>The general method never changes: use the vertical equation to find the time (often a quadratic), then use the horizontal equation to find the distance. Keep the root that makes physical sense, which is usually the positive one, or the later one if the projectile passes the same height twice.</p>
<div class="lb-ex"><b>Example 3 · Thrown horizontally from a tower</b>A stone is thrown horizontally at {u3:.0f} m/s from the top of a {h3:.0f} m tower. Where does it land, and with what velocity?
<p>Vertical: starts with v_y = 0 and falls {h3:.0f} m: {h3:.0f} = ½(9.81)t², so t = <b>{t3:.2f} s</b>.</p>
<p>Horizontal: x = {u3:.0f}({t3:.3f}) = <b>{x3:.1f} m</b> from the base.</p>
<p>Impact: vₓ = {u3:.0f} m/s, v_y = −9.81({t3:.3f}) = −{vy3:.2f} m/s, so v = <b>{v3:.1f} m/s</b> at {a3:.1f}° below horizontal.</p></div>
<div class="lb-ex"><b>Example 4 · Choosing the launch angle</b>A ball launched at {v0:.0f} m/s must pass through a point {xT:.0f} m away horizontally and {yT:.0f} m above the launch point. Find the launch angle.
<p>Put x = {xT:.0f}, y = {yT:.0f} in the path equation and use 1/cos²θ = 1 + tan²θ, writing T = tan θ:</p>
<p>{yT:.0f} = {xT:.0f}T − (9.81)({xT:.0f})²(1 + T²)/(2 × {v0:.0f}²), which is {A:.3f}T² − {xT:.0f}T + {A + yT:.3f} = 0.</p>
<p>T = {T1:.3f} or {T2:.3f}, so θ = <b>{thA:.1f}°</b> or <b>{thB:.1f}°</b>.</p>
<p>Both work. The low shot arrives after {tB:.2f} s, the high lob after {tA:.2f} s. If the point is beyond the reach of a {v0:.0f} m/s launch, the quadratic has no real roots, and that is the signal that the target cannot be hit at this speed.</p></div>

<h4>4. A method for projectile problems</h4>
<ol>
<li>Put the origin at the launch point, x horizontal, y up. Write down v₀ₓ = v₀ cos θ and v₀ᵧ = v₀ sin θ with signs.</li>
<li>List what is known about the end point: its height, its horizontal distance, or a condition such as v_y = 0 (top of the path).</li>
<li>Use whichever equation has only one unknown. Usually the vertical equation gives t; then the horizontal equation gives x.</li>
<li>Check: the time must be positive, the top of the path has v_y = 0 but vₓ unchanged, and on level ground the landing speed equals the launch speed.</li>
</ol>

<h4>5. Check yourself</h4>
<ul>
<li>At the top of its path, what is a projectile’s speed? Its acceleration?</li>
<li>Two balls leave a table edge at the same moment, one dropped and one pushed horizontally. Which lands first?</li>
<li>Why can x and y be treated as separate straight-line motions, but polar r and θ cannot?</li>
<li>A projectile is launched from a cliff. Why is R = v₀² sin 2θ/g wrong for finding where it lands?</li>
<li>For a given speed, what angle gives the greatest range on level ground? Which two angles give half of that maximum?</li>
<li>When solving the vertical quadratic for t, how do you decide which root to keep?</li>
</ul>

<h4>Summary</h4>
<p>In plane curvilinear motion the velocity v = ṙ is tangent to the path, while the acceleration a = v̇ generally points toward the inside of the curve. With fixed rectangular axes, v = ẋi + ẏj and a = ẍi + ÿj, so the x and y motions are separate straight-line problems linked by time. A projectile without drag has aₓ = 0 and a_y = −g: constant horizontal velocity and constant vertical acceleration. Solve the vertical motion for time and the horizontal motion for distance. The level-ground results, t = 2v₀ sin θ/g, h = (v₀ sin θ)²/(2g) and R = v₀² sin 2θ/g, apply only when the landing height equals the launch height.</p>
'''

import re as _re
_parts = _re.split(r'(<svg.*?</svg>)', html, flags=_re.S)
def _fs(x): return _re.sub(r'([va]\u0307?)_(y0|y)', r'\1\2', x)
def _ft(x): return _re.sub(r'([va]\u0307?)_(y0|y)', r'\1<sub>\2</sub>', x)
html = ''.join(_fs(q) if q.startswith('<svg') else _ft(q) for q in _parts)
open('dyxy.html', 'w', encoding='utf-8').write(html)
print('dyxy.html', len(html.split()), 'words (rough)')
