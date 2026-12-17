# builds dynt.html: full chapter notes for Varignon Dynamics, Art. 2/5 (normal and tangential coordinates). Run from this folder.
import math
from figs import *

g = 9.81

# ---------- Figure 1: path with e_t, e_n and centers of curvature ----------
b = ''
# S-shaped path made of two arcs
C1, r1 = (230, 300), 170
C2, r2 = (530, 40), 130
b += arcp(C1[0], C1[1], r1, 150, 40, 'ax') + arcp(C2[0], C2[1], r2, 220, 320, 'ax')
def pt(C, r, a): return (C[0] + r * math.cos(math.radians(a)), C[1] - r * math.sin(math.radians(a)))
A = pt(C1, r1, 100)
b += circle(A[0], A[1], 5, 'dt') + t(A[0] - 8, A[1] - 12, 'A', 'ti', 'end')
et = (math.sin(math.radians(100)), math.cos(math.radians(100)))  # clockwise travel on arc 1: tangent direction
b += carrow(A[0], A[1], A[0] + 70 * et[0], A[1] + 70 * et[1], TEAL) + ct(A[0] + 74 * et[0], A[1] + 74 * et[1] - 6, 'eₜ', TEAL, 'start', 13, True)
en = ((C1[0] - A[0]) / r1, (C1[1] - A[1]) / r1)
b += carrow(A[0], A[1], A[0] + 60 * en[0], A[1] + 60 * en[1], PINK) + ct(A[0] + 60 * en[0] + 8, A[1] + 60 * en[1], 'eₙ', PINK, 'start', 13, True)
b += col(A[0] + 60 * en[0], A[1] + 60 * en[1], C1[0], C1[1], '#94a3b8', 1, '4 3') + circle(C1[0], C1[1], 3, 'dt2') + t(C1[0] + 8, C1[1] - 4, 'C (center of curvature)', 'sm')
b += t((A[0] + C1[0]) / 2 + 6, (A[1] + C1[1]) / 2 + 30, 'ρ', 'ti')
B = pt(C2, r2, 270)
b += circle(B[0], B[1], 5, 'dt') + t(B[0] + 8, B[1] + 18, 'B', 'ti')
b += carrow(B[0], B[1], B[0] + 70, B[1], TEAL) + ct(B[0] + 74, B[1] + 4, 'eₜ', TEAL, 'start', 13, True)
b += carrow(B[0], B[1], B[0], B[1] - 60, PINK) + ct(B[0] + 8, B[1] - 56, 'eₙ', PINK, 'start', 13, True)
b += t(B[0] - 4, B[1] - 74, '(C is above B)', 'sm', 'middle')
b += t(470, 250, 'eₙ always points to the', 'sm') + t(470, 266, 'concave side of the path', 'sm')
fig1 = fig(1, svg(720, 318, 'A curving path with tangent and normal unit vectors at two points; the normal points toward the center of curvature, which switches sides where the path bends the other way', b),
           'Path coordinates move with the particle. eₜ points along the velocity; eₙ points toward the center of curvature C, on the concave side of the path. Where the path bends the other way (at B), eₙ flips to the other side. ρ is the radius of curvature, which changes from point to point.')

# ---------- Figure 2: acceleration triangle, speeding up vs slowing ----------
b = ''
for k, (cx, lab, sgn) in enumerate([(170, 'speeding up (aₜ > 0)', 1), (520, 'slowing down (aₜ < 0)', -1)]):
    P = (cx, 100)
    b += arcp(cx, 100 + 260, 260, 115, 65, 'ax')
    b += circle(P[0], P[1], 5, 'dt')
    b += carrow(P[0], P[1], P[0] + 100, P[1], TEAL, 2.4) + ct(P[0] + 104, P[1] + 4, 'v', TEAL, 'start', 13, True)
    b += carrow(P[0], P[1], P[0], P[1] + 90, PINK, 2.2) + ct(P[0] - 8 * sgn, P[1] + 70, 'aₙ = v²/ρ', PINK, 'end' if sgn > 0 else 'start', 12, True)
    b += carrow(P[0], P[1], P[0] + 60 * sgn, P[1], AMB, 2.2) + ct(P[0] + 30 * sgn, P[1] - 10, 'aₜ', AMB, 'middle', 12, True)
    b += carrow(P[0], P[1], P[0] + 60 * sgn, P[1] + 90, SKY, 2.6) + ct(P[0] + 60 * sgn + 8 * sgn, P[1] + 98, 'a', SKY, 'start' if sgn > 0 else 'end', 13, True)
    b += col(P[0] + 60 * sgn, P[1], P[0] + 60 * sgn, P[1] + 90, '#94a3b8', 1, '4 3') + col(P[0], P[1] + 90, P[0] + 60 * sgn, P[1] + 90, '#94a3b8', 1, '4 3')
    b += t(cx, 30, lab, 'ti', 'middle') + t(cx, 48, 'center of curvature is below', 'sm', 'middle')
fig2 = fig(2, svg(700, 225, 'Two cases of a particle on a curve: when speeding up the total acceleration leans forward, when slowing it leans backward; the normal part always points to the center', b),
           'The total acceleration is the vector sum of aₙ (toward the center, from turning) and aₜ (along the path, from changing speed). It leans forward when the particle speeds up and backward when it slows down. With constant speed it points straight at the center.')

# ---------- Figure 3: circular motion ----------
b = ''
C, r = (220, 160), 110
b += '<circle class="ax" cx="%d" cy="%d" r="%d"/>' % (C[0], C[1], r) + circle(C[0], C[1], 3, 'dt2') + t(C[0] - 6, C[1] + 16, 'O', 'ti', 'end')
th = 40
P = (C[0] + r * math.cos(math.radians(th)), C[1] - r * math.sin(math.radians(th)))
b += line(C[0], C[1], P[0], P[1], 'ax') + line(C[0], C[1], C[0] + r + 20, C[1], 'gr', '4 3') + arcp(C[0], C[1], 32, 0, th, 'ax') + t(C[0] + 40, C[1] - 10, 'θ', 'ti')
b += t((C[0] + P[0]) / 2 - 4, (C[1] + P[1]) / 2 - 8, 'r', 'ti', 'end')
tdir = (-math.sin(math.radians(th)), -math.cos(math.radians(th)))
b += carrow(P[0], P[1], P[0] + 80 * tdir[0], P[1] + 80 * tdir[1], TEAL) + ct(P[0] + 84 * tdir[0] - 4, P[1] + 84 * tdir[1] - 4, 'v = rω', TEAL, 'end', 12, True)
b += carrow(P[0], P[1], P[0] - 0.45 * (P[0] - C[0]), P[1] - 0.45 * (P[1] - C[1]), PINK) + ct(P[0] + 8, P[1] + 22, 'aₙ = rω²', PINK, 'start', 12, True)
b += t(400, 90, 'Circle: ρ = r (constant)', 'ti') + t(400, 114, 'v = rω', 'sm') + t(400, 132, 'aₜ = rα', 'sm') + t(400, 150, 'aₙ = rω² = v²/r = vω', 'sm') + t(400, 176, 'ω = dθ/dt (rad/s), α = dω/dt', 'sm')
fig3 = fig(3, svg(680, 290, 'A particle on a circle of radius r at angle theta; velocity r theta-dot along the tangent and normal acceleration r theta-dot squared toward the center', b),
           'Circular motion is the most common use of n-t coordinates. The radius of curvature is the circle’s radius, and every quantity can be written with the angular velocity ω = θ̇ and angular acceleration α = θ̈ of the line from the center.')

# ---------- worked numbers ----------
# Ex 1: train on a 400 m curve at 108 km/h braking at 0.5
v1 = 108 / 3.6; rho1 = 400.0; at1 = -0.5
an1 = v1 ** 2 / rho1; a1 = math.hypot(an1, at1); ang1 = math.degrees(math.atan(abs(at1) / an1))
# Ex 2: car from rest on 60 m circle, at = 2
rho2, at2, t2 = 60.0, 2.0, 5.0
v2 = at2 * t2; an2 = v2 ** 2 / rho2; a2 = math.hypot(an2, at2); s2 = 0.5 * at2 * t2 ** 2
an2b = math.sqrt(4 ** 2 - at2 ** 2); v2b = math.sqrt(an2b * rho2); t2b = v2b / at2; s2b = v2b ** 2 / (2 * at2)
# Ex 3: projectile rho at launch and top, 25 m/s 40°
v0, th = 25.0, 40.0
rho_l = v0 ** 2 / (g * math.cos(math.radians(th))); vxt = v0 * math.cos(math.radians(th)); rho_t = vxt ** 2 / g
# Ex 4: road y = x^2/200 at x = 50, v = 20 m/s, speeding up at 1.5
x4, v4, at4 = 50.0, 20.0, 1.5
yp, ypp = x4 / 100.0, 1 / 100.0
rho4 = (1 + yp ** 2) ** 1.5 / ypp; an4 = v4 ** 2 / rho4; a4 = math.hypot(an4, at4)
# Ex 5: pulley/drum? Use flywheel point: r = 0.3 m, omega = 10 rad/s, alpha = 4
r5, w5, al5 = 0.3, 10.0, 4.0
v5 = r5 * w5; an5 = r5 * w5 ** 2; at5 = r5 * al5; a5 = math.hypot(an5, at5)

html = f'''<h4>What this module is for</h4>
<p>Rectangular x-y coordinates work for any plane motion, but they do not say much about what a particle on a curve is actually doing. Is it speeding up? How hard is it turning? A driver on a curve feels exactly two things: the push back into the seat when accelerating along the road, and the sideways push when turning. Normal and tangential (n-t) coordinates split the acceleration into those same two parts. They are the natural choice whenever the path is known: a road, a track, a rail, a circle.</p>
<p>By the end you should be able to: set up eₜ and eₙ at any point of a path; write v = veₜ and a = aₜeₜ + aₙeₙ with aₜ = v̇ and aₙ = v²/ρ; explain why constant speed on a curve still means acceleration; handle circular motion with ω and α; and find the radius of curvature of a path from its equation or from a known acceleration.</p>

<h4>1. Path coordinates</h4>
<p>Instead of fixing axes in space, attach them to the particle. At each instant let <b>eₜ</b> be the unit vector tangent to the path, pointing in the direction of motion, and <b>eₙ</b> the unit vector perpendicular to it, pointing toward the <b>center of curvature</b> C. Near any point a smooth curve looks like a piece of a circle; C is that circle’s center and its radius is the <b>radius of curvature</b> ρ. On a tight bend ρ is small; on a gentle one it is large; on a straight segment it is infinite.</p>
{fig1}
<p>Because these unit vectors move with the particle and turn as the path turns, they are not constant. That is the whole point: the rate at which eₜ turns is what produces the normal acceleration.</p>

<h4>2. Velocity</h4>
<p>The velocity is tangent to the path, so in these coordinates it has only one component:</p>
<div class="lb-eq">v = v eₜ &nbsp;&nbsp;&nbsp; v = ds/dt = ρβ̇</div>
<p>Here s is distance along the path and β is the angle the tangent makes with a fixed direction. As the particle moves a distance ds, the tangent turns through dβ = ds/ρ, which gives v = ρβ̇.</p>

<h4>3. Acceleration</h4>
<p>Differentiate v = veₜ with the product rule. Two terms appear: one from the change in the speed v, and one from the change in direction of eₜ. The tangent vector turns at the rate β̇, and its derivative points along eₙ: ėₜ = β̇eₙ. The result is</p>
<div class="lb-eq">a = v̇ eₜ + vβ̇ eₙ<br>aₜ = v̇ = dv/dt = v dv/ds<br>aₙ = v²/ρ = ρβ̇² = vβ̇</div>
<p>The two components have clear meanings:</p>
<ul>
<li>The <b>tangential acceleration</b> aₜ measures how fast the speed changes. It is positive when the particle speeds up and negative when it slows down. It is exactly the straight-line acceleration from the previous modules, measured along the path, so v dv = aₜ ds still applies.</li>
<li>The <b>normal acceleration</b> aₙ measures how fast the direction changes. It is never negative and always points toward the center of curvature. It is zero only on a straight path (ρ = ∞) or at an instant when v = 0.</li>
</ul>
<p>The total acceleration is a = √(aₙ² + aₜ²), because the two components are perpendicular.</p>
{fig2}
<div class="lb-note"><b>Constant speed is not zero acceleration.</b> A car taking a curve at a steady 90 km/h has aₜ = 0 but aₙ = v²/ρ, which on a 100 m curve is 6.25 m/s², nearly two thirds of g. That acceleration needs a force (tire friction), and that is why cars slide off icy curves.</div>
<div class="lb-ex"><b>Example 1 · A train braking on a curve</b>A train enters a curve of radius {rho1:.0f} m at 108 km/h and brakes so that its speed decreases at {abs(at1)} m/s². Find the total acceleration as it enters the curve.
<p>v = 108/3.6 = {v1:.0f} m/s.</p>
<p>aₙ = v²/ρ = {v1:.0f}²/{rho1:.0f} = {an1:.2f} m/s² toward the center. aₜ = −{abs(at1)} m/s² (opposite the motion).</p>
<p>a = √({an1:.2f}² + {abs(at1)}²) = <b>{a1:.2f} m/s²</b>, leaning {ang1:.1f}° back from the inward normal. Even this gentle braking is small next to the turning part.</p></div>

<h4>4. Circular motion</h4>
<p>On a circle of radius r, the radius of curvature is r everywhere, and the position is given by the angle θ of the radius line. The distance along the path is s = rθ, so the speed is v = rθ̇ = rω, where ω = θ̇ is the angular velocity in rad/s. The components become:</p>
<div class="lb-eq">v = rω &nbsp;&nbsp;&nbsp; aₜ = rα &nbsp;&nbsp;&nbsp; aₙ = rω² = v²/r = vω</div>
<p>with α = θ̈ = ω̇ the angular acceleration. These are used constantly in Chapter 5 for points on rotating bodies: a point on a flywheel, the end of a crank, the rim of a gear.</p>
{fig3}
<div class="lb-ex"><b>Example 2 · A car speeding up on a circular track</b>A car starts from rest on a circular track of radius {rho2:.0f} m and increases its speed at a constant {at2:.0f} m/s². Find its total acceleration after {t2:.0f} s, and the time at which the total acceleration reaches 4 m/s².
<p>After {t2:.0f} s: v = aₜt = {v2:.0f} m/s, and the car has gone s = ½aₜt² = {s2:.0f} m along the track.</p>
<p>aₙ = {v2:.0f}²/{rho2:.0f} = {an2:.2f} m/s², so a = √({an2:.2f}² + {at2:.0f}²) = <b>{a2:.2f} m/s²</b>.</p>
<p><i>When does a reach 4 m/s²?</i> aₙ = √(4² − {at2:.0f}²) = {an2b:.3f} m/s², so v² = {an2b:.3f}({rho2:.0f}) and v = {v2b:.2f} m/s. That happens at t = {v2b:.2f}/{at2:.0f} = <b>{t2b:.2f} s</b>, after {s2b:.1f} m. At first the tangential part dominates; as the speed grows the normal part takes over, because it grows with v².</p></div>
<div class="lb-ex"><b>Example 3 · A point on a flywheel</b>A flywheel turns at ω = {w5:.0f} rad/s and is speeding up at α = {al5:.0f} rad/s². Find the speed and acceleration of a point {r5} m from the axis.
<p>v = rω = {r5}({w5:.0f}) = <b>{v5:.1f} m/s</b>.</p>
<p>aₙ = rω² = {r5}({w5:.0f})² = {an5:.0f} m/s² toward the axis, aₜ = rα = {r5}({al5:.0f}) = {at5:.1f} m/s² along the motion.</p>
<p>a = √({an5:.0f}² + {at5:.1f}²) = <b>{a5:.1f} m/s²</b>. For rotating machinery the normal part is usually by far the larger one.</p></div>

<h4>5. Finding the radius of curvature</h4>
<p>Sometimes ρ is the unknown. There are two common ways to get it.</p>
<h5>From the acceleration</h5>
<p>If you know the velocity and acceleration vectors at a point, the component of a perpendicular to v is aₙ, and ρ = v²/aₙ. A projectile is the classic case: its acceleration is g straight down, so at any point aₙ = g cos φ, where φ is the angle of the velocity above the horizontal.</p>
<div class="lb-ex"><b>Example 4 · Curvature of a projectile’s path</b>A ball is launched at {v0:.0f} m/s, {th:.0f}° above the horizontal. Find the radius of curvature of its path at launch and at the top.
<p><i>At launch:</i> aₙ = g cos {th:.0f}° = {g*math.cos(math.radians(th)):.2f} m/s², so ρ = {v0:.0f}²/{g*math.cos(math.radians(th)):.2f} = <b>{rho_l:.1f} m</b>.</p>
<p><i>At the top:</i> the velocity is horizontal, vₓ = {vxt:.2f} m/s, and g is entirely normal to it. ρ = {vxt:.2f}²/9.81 = <b>{rho_t:.1f} m</b>.</p>
<p>The path is most sharply curved at the top, where the speed is lowest and all of gravity acts sideways to the motion.</p></div>
<h5>From the equation of the path</h5>
<p>If the path is given as y = f(x), calculus gives the radius of curvature at any point:</p>
<div class="lb-eq">ρ = [1 + (dy/dx)²]^(3/2) / |d²y/dx²|</div>
<div class="lb-ex"><b>Example 5 · A car in a dip</b>A road follows y = x²/200 (meters) through the bottom of a dip. A car passes the point x = {x4:.0f} m at {v4:.0f} m/s while speeding up at {at4} m/s². Find its total acceleration there.
<p>dy/dx = x/100 = {yp}, d²y/dx² = 1/100 = {ypp}.</p>
<p>ρ = (1 + {yp}²)^(3/2)/{ypp} = <b>{rho4:.1f} m</b>.</p>
<p>aₙ = {v4:.0f}²/{rho4:.1f} = {an4:.2f} m/s² (pointing up into the dip, toward the concave side), aₜ = {at4} m/s². a = √({an4:.2f}² + {at4}²) = <b>{a4:.2f} m/s²</b>.</p>
<p>At the very bottom (x = 0) the slope is zero and ρ = 100 m, the smallest value anywhere on this parabola.</p></div>

<h4>6. When to use n-t coordinates</h4>
<ul>
<li>The path is known (a road, a track, a circle, a slot of known shape) and you know or want the speed along it.</li>
<li>The question is about turning: the force needed to keep a car on a curve, the tension in a swinging cable, the normal force at the top of a loop. These are kinetics problems in Chapter 3, and ΣFₙ = mv²/ρ will be their key equation.</li>
<li>Use x-y instead when the motion is given as x(t) and y(t), or when the forces are simplest in fixed directions (projectiles). Use polar coordinates, next module, when the motion is measured as a distance and angle from a fixed point.</li>
</ul>

<h4>7. Check yourself</h4>
<ul>
<li>A satellite circles the earth at constant speed. What are its aₜ and aₙ?</li>
<li>Which way does eₙ point at the crest of a hill? At the bottom of a dip?</li>
<li>A particle on a curve has a total acceleration that points exactly along its velocity. What can you say about the path at that point?</li>
<li>Doubling a car’s speed on the same curve multiplies its normal acceleration by what factor?</li>
<li>Why must ω be in rad/s, not rev/min, in aₙ = rω²?</li>
<li>Where on a projectile’s path is the radius of curvature smallest, and why?</li>
</ul>

<h4>Summary</h4>
<p>Normal and tangential coordinates ride with the particle: eₜ along the velocity, eₙ toward the center of curvature. The velocity is v = veₜ. The acceleration has a tangential part aₜ = v̇ = v dv/ds, which changes the speed, and a normal part aₙ = v²/ρ = vβ̇, which changes the direction and always points toward the center of curvature. A particle moving at constant speed on a curve still accelerates. For a circle, v = rω, aₜ = rα and aₙ = rω². The radius of curvature can be found as ρ = v²/aₙ from a known acceleration, or as ρ = [1 + y′²]^(3/2)/|y″| from the equation of the path.</p>
'''

open('dynt.html', 'w', encoding='utf-8').write(html)
print('dynt.html', len(html.split()), 'words (rough)')
