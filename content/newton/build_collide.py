# builds collide.html: the long chapter notes for Newton, momentum, impulse and collisions. Run from this folder.
import math
from figsx import *

g = 9.8
D = math.radians


def dpoly(pts, color=AMB):
    return '<polyline points="%s" style="fill:none;stroke:%s;stroke-width:1.8;stroke-dasharray:6 4"/>' % (' '.join('%.1f,%.1f' % p for p in pts), color)

p2 = (1000 * 15.0, 1500 * 12.0); V = (p2[0] / 2500, p2[1] / 2500); Vm = math.hypot(*V); Va = math.degrees(math.atan2(V[1], V[0]))
K2i = 0.5 * 1000 * 15 ** 2 + 0.5 * 1500 * 12 ** 2; K2f = 0.5 * 2500 * Vm ** 2
Vb = math.sqrt(2 * g * 0.080); vb = 2.0 / 0.010 * Vb
dv = 3000 * math.log(4)

# ---------- Figure 1: impulse ----------
b = t(20, 26, 'Impulse is the area under the force–time curve', 'ti')
ox, oy, w, h = 70, 60, 330, 150
b += axes(ox, oy, w, h, 't', 'F')
F = lambda s: 125 * math.sin(math.pi * s) ** 2
X = lambda s: ox + 50 + 220 * s
Y = lambda v: oy + h - v
b += polygon([(X(0), Y(0))] + [(X(i / 60), Y(F(i / 60))) for i in range(61)] + [(X(1), Y(0))], 'fl')
b += curve(F, 0, 1, X, Y, 60, 'c1')
b += dpoly([(X(0), Y(0)), (X(0), Y(62.5)), (X(1), Y(62.5)), (X(1), Y(0))]) + ct(X(1) + 6, Y(62.5) + 4, 'F_avg', AMB, 'start', 12, True)
b += t(X(.5), Y(25), 'area = J', 'ti', 'middle') + t(X(0), Y(0) + 16, 't₁', 'sm', 'middle') + t(X(1), Y(0) + 16, 't₂', 'sm', 'middle')
b += t(455, 92, 'J = ∫F dt = F_avg Δt = Δp', 'ti') + t(455, 120, 'Same Δp, longer Δt:', 'sm') + t(455, 137, 'smaller force. That is how air', 'sm') + t(455, 154, 'bags, helmets and bent knees', 'sm') + t(455, 171, 'protect you.', 'sm')
fig1 = fig(1, svg(700, 240, 'A bell-shaped force against time curve with the area under it shaded, and a dashed rectangle of the same area whose height is the average force', b),
           'The force in a collision is large, brief and hard to measure, but its effect depends only on the area under the curve. The dashed rectangle has the same area; its height is the average force.')

# ---------- Figure 2: inelastic vs elastic ----------
b = t(20, 26, 'The same collision, ending two ways', 'ti')


def cart(x, y, w, lab, cls='body'):
    return rect(x, y - 30, w, 26, cls, 4) + circle(x + 10, y - 3, 3.5, 'body') + circle(x + w - 10, y - 3, 3.5, 'body') + t(x + w / 2, y - 13, lab, 'sm', 'middle')


def row(y, items, lab):
    s = ground(110, 460, y) + t(20, y - 12, lab, 'sm')
    for x, wd, m, vel in items:
        s += cart(x, y, wd, m)
        if vel:
            a, txt_, c = vel
            sx = x + wd / 2
            s += carrow(sx - a / 2, y - 40, sx + a / 2, y - 40, c, 2.2) + ct(sx, y - 46, txt_, c, 'middle', 11.5, True)
    return s


b += row(100, [(140, 50, '2 kg', (50, '6 m/s', SKY)), (290, 72, '4 kg', None)], 'before')
b += t(326, 60, 'at rest', 'sm', 'middle')
b += row(178, [(270, 50, '2 kg', None), (320, 72, '4 kg', None)], 'stick')
b += carrow(318, 138, 344, 138, AMB, 2.2) + ct(331, 132, '2 m/s', AMB, 'middle', 11.5, True)
b += row(256, [(210, 50, '2 kg', (-24, '−2 m/s', PINK)), (340, 72, '4 kg', (40, '4 m/s', AMB))], 'bounce')
b += t(500, 84, 'P = 12 kg·m/s', 'ti') + t(500, 102, 'K = 36 J', 'sm')
b += t(500, 162, 'P = 12 kg·m/s', 'ti') + t(500, 180, 'K = 12 J (24 J lost)', 'sm')
b += t(500, 240, 'P = −4 + 16 = 12 kg·m/s', 'ti') + t(500, 258, 'K = 4 + 32 = 36 J', 'sm')
fig2 = fig(2, svg(700, 276, 'Three rows: a 2 kilogram cart at 6 metres per second approaches a 4 kilogram cart at rest; if they stick both move at 2; if they bounce elastically the first goes back at 2 and the second forward at 4', b),
           'Momentum is 12 kg·m/s in every row. Kinetic energy survives only in the elastic case; when the carts stick, two thirds of it becomes heat, sound and deformation.')

# ---------- Figure 3: 2D collision ----------
b = t(20, 26, 'In two dimensions, momentum adds as vectors', 'ti')
cx, cy = 200, 150
b += line(60, cy, 360, cy, 'gr') + line(cx, 50, cx, 260, 'gr')
b += rect(cx - 130, cy - 11, 44, 22, 'body', 4) + t(cx - 108, cy + 28, '1000 kg', 'sm', 'middle') + carrow(cx - 82, cy, cx - 32, cy, SKY, 2.4) + ct(cx - 60, cy - 9, '15 m/s', SKY, 'middle')
b += rect(cx - 11, cy + 76, 22, 44, 'body', 4) + t(cx + 18, cy + 102, '1500 kg', 'sm') + carrow(cx, cy + 72, cx, cy + 30, PINK, 2.4) + ct(cx + 8, cy + 54, '12 m/s', PINK)
L = 90
b += carrow(cx, cy, cx + L * math.cos(D(Va)), cy - L * math.sin(D(Va)), AMB, 2.8) + ct(cx + L * math.cos(D(Va)) + 8, cy - L * math.sin(D(Va)) + 6, 'V', AMB, 'start', 13, True)
ox, oy, k = 440, 230, 0.0085
b += carrow(ox, oy, ox + k * p2[0], oy, SKY, 2.4) + ct(ox + k * p2[0] / 2, oy + 18, '15 000', SKY, 'middle')
b += carrow(ox + k * p2[0], oy, ox + k * p2[0], oy - k * p2[1], PINK, 2.4) + ct(ox + k * p2[0] + 8, oy - k * p2[1] / 2, '18 000', PINK)
b += carrow(ox, oy, ox + k * p2[0], oy - k * p2[1], AMB, 2.8) + ct(ox + 40, oy - 84, 'P', AMB, 'end', 13, True)
b += arcp(ox, oy, 26, 0, Va) + t(ox + 32, oy - 12, '%.1f°' % Va, 'sm') + t(ox + 60, 58, 'momenta (kg·m/s)', 'sm', 'middle')
fig3 = fig(3, svg(700, 278, 'Left, a car moving right and a car moving up the page meet at a crossing and move off together up and to the right. Right, the triangle of momentum vectors that gives the direction', b),
           'Two cars collide at a crossing and lock together. Each component of momentum is conserved separately, and the wreck leaves along the total momentum vector.')

# ---------- Figure 4: ballistic pendulum ----------
b = t(20, 26, 'The ballistic pendulum: two stages, two different laws', 'ti')
for x0_, a, lab in ((170, 0, 'just after impact'), (430, 34, 'highest point')):
    px, py, Lp = x0_, 50, 130
    bx, by = px + Lp * math.sin(D(a)), py + Lp * math.cos(D(a))
    b += ceiling(px - 40, px + 40, py) + line(px, py, bx, by, 'ax') + rect(bx - 24, by, 48, 34, 'body', 3)
    b += t(px + (0 if a == 0 else 20), 246, lab, 'sm', 'middle')
    if a == 0:
        b += circle(bx - 80, by + 17, 4, 'dt2') + carrow(bx - 74, by + 17, bx - 30, by + 17, AMB, 2.2) + ct(bx - 80, by + 5, 'bullet, v', AMB, 'middle')
        b += carrow(bx + 28, by + 17, bx + 64, by + 17, SKY, 2.4) + ct(bx + 70, by + 21, 'V', SKY, 'start', 13, True)
    else:
        y0_ = py + Lp + 34
        b += dpoly([(px - 30, y0_), (bx + 60, y0_)], '#94a3b8') + dpoly([(bx + 26, by + 34), (bx + 60, by + 34)], '#94a3b8') + dim(bx + 48, y0_, bx + 48, by + 34, 'h', off=0, lx=8, anchor='start')
b += t(170, 264, '1: momentum, mv = (m + M)V', 'ti', 'middle') + t(470, 264, '2: energy, ½V² = gh', 'ti', 'middle')
fig4 = fig(4, svg(700, 276, 'Left, a bullet embeds itself in a hanging block which moves off with speed V. Right, the block has swung up through a height h', b),
           'The bullet stops in the block so quickly that the strings have no time to act: momentum is conserved, energy is not. Then the block swings: energy is conserved, momentum is not. Never write ½mv² = (m + M)gh across both stages.')

html = f'''<h4>What this chapter is for</h4>
<p>Collisions and explosions involve forces that are huge, brief and unknown. Newton’s second law still holds, but you cannot use it directly without knowing F(t). <b>Momentum</b> gets around the problem: whatever the internal forces are, the total momentum before equals the total momentum after. This chapter develops impulse, conservation of momentum, and the standard collision types in one and two dimensions.</p>
<p>By the end you should be able to find average forces from impulse, decide when momentum is conserved, solve sticking, elastic and two-dimensional collisions, and know when to use momentum and when to use energy.</p>

<h4>1. Momentum and impulse</h4>
<p>The <b>momentum</b> of a body is <b>p</b> = m<b>v</b>, a vector with units kg·m/s. Newton’s second law is really a statement about momentum:</p>
<div class="lb-eq">F_net = dp/dt &nbsp;&nbsp;&nbsp; (this becomes F = ma when m is constant)</div>
<p>Integrate over a time interval and you get the <b>impulse–momentum theorem</b>:</p>
<div class="lb-eq">J = ∫F dt = F_avg Δt = Δp = mv₂ − mv₁</div>
''' + fig1 + f'''
<p>Signs matter. A ball that arrives at −40 m/s and leaves at +50 m/s changes velocity by <b>90</b> m/s, not 10. A bounce always involves a larger impulse than a stop.</p>

<h4>2. Conservation of momentum</h4>
<p>For two bodies that push on each other, Newton’s third law says the forces are equal and opposite at every instant, and they act for the same time, so the two impulses cancel. The total momentum <b>P</b> = Σm<b>v</b> of a system can only be changed from outside:</p>
<div class="lb-eq">ΣF_ext = dP/dt &nbsp;&nbsp;&nbsp;&nbsp; ΣF_ext = 0 ⟹ m₁v₁ + m₂v₂ = m₁v₁′ + m₂v₂′</div>
<p>Three practical points:</p>
<ul>
<li><b>Components are separate.</b> If the external force has no x component, P_x is conserved, even if P_y is not.</li>
<li><b>Short collisions.</b> When external forces such as friction or gravity do act, their impulse during a millisecond impact is tiny compared with the collision impulse. Use momentum from <b>just before</b> to <b>just after</b>.</li>
<li><b>Explosions and recoil</b> are collisions run backward. A system at rest has P = 0, so the pieces must fly apart with momenta that add to zero.</li>
</ul>

<h4>3. Types of collision</h4>
<p>Momentum is conserved in all of them. The types differ in what happens to kinetic energy (Figure 2).</p>
<table><tr><th>Type</th><th>Kinetic energy</th><th>Extra equation</th></tr>
<tr><td>Perfectly inelastic</td><td>greatest possible loss</td><td>bodies stick: v₁′ = v₂′</td></tr>
<tr><td>Inelastic</td><td>some lost</td><td>e = (v₂′ − v₁′)/(v₁ − v₂), 0 &lt; e &lt; 1</td></tr>
<tr><td>Elastic</td><td>conserved</td><td>v₂′ − v₁′ = v₁ − v₂ (e = 1)</td></tr></table>
<p>The number e is the <b>coefficient of restitution</b>, the ratio of separation speed to approach speed.</p>
''' + fig2 + f'''
<p><b>Sticking together.</b> One equation is enough:</p>
<div class="lb-eq">v_f = (m₁v₁ + m₂v₂) / (m₁ + m₂)</div>
<p>This is just v_cm. The kinetic energy that remains is ½M v_cm², which can never be removed by internal forces.</p>
<p><b>Elastic in one dimension.</b> Write momentum and energy conservation as m₁(v₁ − v₁′) = m₂(v₂′ − v₂) and m₁(v₁² − v₁′²) = m₂(v₂′² − v₂²). Dividing the second by the first gives v₁ + v₁′ = v₂ + v₂′, which says the <b>relative velocity reverses</b>. Use this linear equation with momentum instead of the quadratic energy equation. Solving:</p>
<div class="lb-eq">v₁′ = [(m₁ − m₂)v₁ + 2m₂v₂]/(m₁ + m₂) &nbsp;&nbsp;&nbsp; v₂′ = [2m₁v₁ + (m₂ − m₁)v₂]/(m₁ + m₂)</div>
<p>Check the special cases with body 2 at rest. Equal masses: they <b>exchange</b> velocities. Very heavy target: the light body bounces back with nearly the same speed. Very light target: it shoots off at nearly 2v₁.</p>

<h4>4. Two dimensions</h4>
<p>Write momentum conservation once for x and once for y. If the bodies stick, those two equations give both components of the final velocity (Figure 3). If they do not, there are four unknown components, so you need more information, such as an angle or the fact that the collision is elastic. One result is worth remembering: when a ball strikes an <b>equal</b> ball at rest elastically and not head-on, the two leave at 90° to each other.</p>
''' + fig3 + f'''

<h4>5. Momentum or energy?</h4>
<p>Many problems have a collision and then a swing, a slide or a spring. Split them into stages. Use <b>momentum</b> through the collision. Use <b>energy</b> (with friction if needed) before and after it. The ballistic pendulum is the classic case (Figure 4).</p>
''' + fig4 + f'''

<h4>6. Rockets</h4>
<p>A rocket throws gas backward and gains the opposite momentum. If gas leaves at speed u relative to the rocket, then in a short time M dv = −u dM (dM is negative, since the mass falls). Integrating from mass M₀ to M, with no external force:</p>
<div class="lb-eq">v = v₀ + u ln(M₀/M) &nbsp;&nbsp;&nbsp;&nbsp; thrust = u |dM/dt|</div>
<p>The logarithm is why most of a rocket has to be fuel: doubling the gain in speed squares the mass ratio.</p>

<h4>7. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · Hitting a ball</b>A 0.15 kg ball arrives at 40 m/s and is hit straight back at 50 m/s. Contact lasts 1.5 ms. Find the average force.
<p>Take the outgoing direction as positive: Δp = 0.15[50 − (−40)] = 13.5 kg·m/s. F_avg = 13.5/0.0015 = <b>9000 N</b>, about 6000 times the ball’s weight.</p></div>
<div class="lb-ex"><b>Example 2 · Recoil</b>A 70 kg skater at rest on smooth ice throws a 2.0 kg ball forward at 12 m/s. Find the skater’s velocity.
<p>0 = 2.0(12) + 70v, so v = <b>−{24 / 70:.2f} m/s</b>: backward.</p></div>
<div class="lb-ex"><b>Example 3 · Cars that lock together</b>A 1200 kg car at 20 m/s hits a stationary 1800 kg car and they stick. Find the final speed and the fraction of K lost.
<p>v_f = 1200(20)/3000 = <b>8.0 m/s</b>. K₁ = ½(1200)(20)² = 240 kJ; K₂ = ½(3000)(8.0)² = 96 kJ. Lost: 144/240 = <b>60%</b>, which equals m₂/(m₁ + m₂) for a target at rest.</p></div>
<div class="lb-ex"><b>Example 4 · An elastic collision</b>A 2.0 kg cart at 6.0 m/s hits a 4.0 kg cart at rest elastically (Figure 2).
<p>v₁′ = (2 − 4)(6)/6 = <b>−2.0 m/s</b>; v₂′ = 2(2)(6)/6 = <b>4.0 m/s</b>. Checks: momentum 2(−2) + 4(4) = 12 = 2(6); separation speed 4 − (−2) = 6 = approach speed.</p></div>
<div class="lb-ex"><b>Example 5 · A crossing</b>A 1000 kg car going east at 15 m/s and a 1500 kg car going north at 12 m/s collide and stick.
<p>East: V_x = 15 000/2500 = 6.0 m/s. North: V_y = 18 000/2500 = 7.2 m/s. V = √(6.0² + 7.2²) = <b>{Vm:.1f} m/s</b> at tan⁻¹(7.2/6.0) = <b>{Va:.1f}° north of east</b>. K falls from {K2i / 1000:.0f} kJ to {K2f / 1000:.0f} kJ.</p></div>
<div class="lb-ex"><b>Example 6 · Ballistic pendulum</b>A 10 g bullet stops inside a 1.99 kg hanging block, which rises 8.0 cm. Find the bullet’s speed.
<p>Swing (energy): V = √(2gh) = √(2 × 9.8 × 0.080) = {Vb:.3f} m/s. Impact (momentum): v = (m + M)V/m = (2.00/0.010)({Vb:.3f}) = <b>{vb:.0f} m/s</b>.</p></div>
<div class="lb-ex"><b>Example 7 · Restitution</b>A ball dropped from 2.00 m bounces to 1.28 m. Find e.
<p>Speeds just before and after are √(2gh), and the floor does not move, so e = √(h₂/h₁) = √(1.28/2.00) = <b>0.80</b>. The next bounce reaches 0.64 × 1.28 = 0.82 m.</p></div>
<div class="lb-ex"><b>Example 8 · A rocket</b>Exhaust leaves at 3000 m/s and three quarters of the starting mass is fuel. Find the gain in speed far from any planet.
<p>M₀/M = 1/0.25 = 4, so Δv = 3000 ln 4 = <b>{dv:.0f} m/s</b>, faster than the exhaust itself.</p></div>

<h4>8. Common mistakes</h4>
<ul>
<li>Dropping the sign of a velocity. Choose a positive direction first and keep to it.</li>
<li>Conserving kinetic energy because momentum is conserved. Only elastic collisions do both.</li>
<li>Using one conservation law across a collision <b>and</b> the motion that follows.</li>
<li>Adding momenta in two dimensions as if they were numbers.</li>
<li>Conserving momentum for one body of the pair. The law is for the whole system.</li>
</ul>

<h4>9. Check yourself</h4>
<ul>
<li>Can two moving bodies have zero total momentum? Zero total kinetic energy? (Yes; no.)</li>
<li>Why do you bend your knees when landing? (Same Δp, longer time, smaller force.)</li>
<li>A clay ball and a rubber ball of equal mass and speed hit a door. Which is more likely to shut it? (The rubber ball: it bounces, so its impulse is larger.)</li>
<li>A 3 kg cart at 4 m/s hits a 3 kg cart at rest elastically. What happens? (They exchange velocities: 0 and 4 m/s.)</li>
<li>A ball falls to the floor. Is the ball’s momentum conserved? Whose is? (No; that of the ball and the Earth together.)</li>
</ul>

<h4>Summary</h4>
<p>Impulse equals change in momentum, J = F_avg Δt = Δp. Without a net external force the total momentum of a system is constant, component by component. Sticking bodies share v_f = Σmv/Σm and lose the most kinetic energy; elastic collisions keep kinetic energy and reverse the relative velocity. Split mixed problems into stages: momentum through the collision, energy before and after.</p>
'''

finish('collide', html)
