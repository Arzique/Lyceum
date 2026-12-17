# builds friction.html: the long chapter notes for Newton, friction. Run from this folder.
import math
from figsx import *

g = 9.8
D = math.radians

# ---------- numbers ----------
m1, mus1, muk1 = 20.0, 0.50, 0.40
N1 = m1 * g; fsmax1 = mus1 * N1; fk1 = muk1 * N1
P1a, P1b = 60.0, 120.0
a1 = (P1b - fk1) / m1
m2, th2, muk2 = 5.0, 30, 0.20
a2dn = g * (math.sin(D(th2)) - muk2 * math.cos(D(th2)))
a2up = g * (math.sin(D(th2)) + muk2 * math.cos(D(th2)))
mus3 = 0.60
th3 = math.degrees(math.atan(mus3))
m4, muk4, F4, ph4 = 25.0, 0.30, 100.0, 30
N4p = m4 * g - F4 * math.sin(D(ph4)); f4p = muk4 * N4p; a4p = (F4 * math.cos(D(ph4)) - f4p) / m4
N4q = m4 * g + F4 * math.sin(D(ph4)); f4q = muk4 * N4q; net4q = F4 * math.cos(D(ph4)) - f4q
mt, mb, mus5 = 2.0, 6.0, 0.40
a5 = mus5 * g; F5 = (mt + mb) * a5
v6, mus6, muk6 = 25.0, 0.80, 0.60
d6s = v6 ** 2 / (2 * mus6 * g); d6k = v6 ** 2 / (2 * muk6 * g)

# ---------- Figure 1: friction force versus applied force ----------
b = t(20, 26, 'Friction force as the push grows', 'ti')
ox, oy, W, H = 80, 210, 520, 160
b += line(ox, oy, ox + W, oy, 'ax') + line(ox, oy, ox, oy - H, 'ax') + t(ox + W, oy + 18, 'applied push P', 'sm', 'end') + t(ox - 8, oy - H + 6, 'friction f', 'sm', 'end')
X = lambda p: ox + p * 3.4
Y = lambda f: oy - f * 1.35
b += col(X(0), Y(0), X(fsmax1), Y(fsmax1), TEAL, 2.6)
b += col(X(fsmax1), Y(fsmax1), X(fsmax1), Y(fk1), PINK, 1.4, '4 3')
b += col(X(fsmax1), Y(fk1), X(150), Y(fk1), PINK, 2.6)
b += col(ox, Y(fsmax1), X(fsmax1), Y(fsmax1), '#64748b', 1, '3 3') + col(ox, Y(fk1), X(fsmax1), Y(fk1), '#64748b', 1, '3 3')
b += t(ox - 6, Y(fsmax1) + 4, 'μₛN', 'sm', 'end') + t(ox - 6, Y(fk1) + 4, 'μₖN', 'sm', 'end')
b += circle(X(fsmax1), Y(fsmax1), 4, 'dt2') + t(X(fsmax1) + 8, Y(fsmax1) - 8, 'verge of slipping', 'sm')
b += t(X(26), Y(72), 'at rest: f = P', 'sm', 'middle') + t(X(26), Y(72) + 14, '(static, self-adjusting)', 'sm', 'middle')
b += t(X(125), Y(fk1) - 10, 'sliding: f = μₖN', 'sm', 'middle')
b += col(X(fsmax1), oy, X(fsmax1), oy + 4, '#64748b', 1) + t(X(fsmax1), oy + 16, 'P = μₛN', 'sm', 'middle')
fig1 = fig(1, svg(700, 240, 'Graph of friction force against applied push: friction equals the push up to the maximum static value, then drops to a constant kinetic value once the block slides', b),
           'While the block is at rest, static friction is exactly as large as it needs to be to cancel the push, so f grows along the line f = P. It cannot exceed μ<sub>s</sub>N. Once the push passes that limit the block slides, and friction drops to the smaller, roughly constant kinetic value μ<sub>k</sub>N.')

# ---------- Figure 2: incline ----------
b = t(20, 26, 'A block on a rough incline', 'ti')
A = (60, 210); L = 300; th = D(th2)
B = (A[0] + L * math.cos(th), A[1])
C = (A[0] + L * math.cos(th), A[1] - L * math.sin(th))
b += polygon([A, B, C], 'fl') + line(A[0], A[1], B[0], B[1], 'ax')
b += arcp(A[0], A[1], 40, 0, th2, 'ax') + t(A[0] + 46, A[1] - 6, '30°', 'sm')
u = (math.cos(th), -math.sin(th)); n = (-math.sin(th), -math.cos(th))
P = (A[0] + 170 * u[0], A[1] + 170 * u[1])
bw, bh = 56, 36
corners = [(P[0], P[1]), (P[0] + bw * u[0], P[1] + bw * u[1]), (P[0] + bw * u[0] + bh * n[0], P[1] + bw * u[1] + bh * n[1]), (P[0] + bh * n[0], P[1] + bh * n[1])]
b += polygon(corners, 'body')
G = (P[0] + bw / 2 * u[0] + bh / 2 * n[0], P[1] + bw / 2 * u[1] + bh / 2 * n[1])
b += circle(G[0], G[1], 3.5, 'dt2')
b += carrow(G[0], G[1], G[0], G[1] + 70, '#94a3b8') + ct(G[0] + 6, G[1] + 74, 'mg', '#94a3b8', 'start', 12, True)
b += carrow(G[0], G[1], G[0] + 60 * n[0], G[1] + 60 * n[1], AMB) + ct(G[0] + 64 * n[0] - 4, G[1] + 64 * n[1], 'N', AMB, 'end', 12, True)
b += carrow(G[0], G[1], G[0] + 60 * u[0], G[1] + 60 * u[1], PINK) + ct(G[0] + 64 * u[0] + 4, G[1] + 64 * u[1], 'f (up the slope)', PINK, 'start', 12, True)
b += t(470, 80, 'Axes along and across the slope:', 'sm') + t(470, 102, 'across:  N = mg cos θ', 'ti') + t(470, 124, 'along:   mg sin θ − f = ma', 'ti')
b += t(470, 156, 'sliding down:  a = g(sin θ − μₖ cos θ)', 'sm') + t(470, 174, 'about to slip:  tan θ = μₛ', 'sm')
b += t(470, 200, 'Friction points up the slope here', 'sm') + t(470, 216, 'because the block moves (or tends to) down.', 'sm')
fig2 = fig(2, svg(700, 240, 'A block on a thirty degree rough incline with its weight, the normal force perpendicular to the slope, and friction pointing up the slope', b),
           'Tilt the axes to match the slope. Only the weight has components in both directions: mg sin θ down the slope and mg cos θ into it. The normal force balances the second, so N = mg cos θ, not mg. Friction acts along the surface, opposite the sliding or the tendency to slide.')

# ---------- Figure 3: pull versus push at an angle ----------
b = t(20, 26, 'Pulling up at an angle lightens the contact; pushing down at an angle presses harder', 'ti')
for k, (sgn, lab) in enumerate(((1, 'pull at 30° above horizontal'), (-1, 'push at 30° below horizontal'))):
    cx = 170 + k * 350; y0 = 180
    b += ground(cx - 130, cx + 130, y0)
    b += rect(cx - 40, y0 - 50, 80, 50, 'body', 4) + t(cx, y0 - 20, '25 kg', 'sm', 'middle')
    G = (cx, y0 - 25)
    if sgn > 0:
        b += carrow(cx + 40, y0 - 30, cx + 40 + 70 * math.cos(D(30)), y0 - 30 - 70 * math.sin(D(30)), PINK) + ct(cx + 104, y0 - 70, 'F', PINK, 'start', 13, True)
        b += carrow(cx - 40, y0 - 8, cx - 90, y0 - 8, AMB) + ct(cx - 94, y0 - 14, 'f', AMB, 'end', 12, True)
        b += t(cx, 218, 'N = mg − F sin 30° = %.0f N' % N4p, 'sm', 'middle')
    else:
        b += carrow(cx - 40 - 70 * math.cos(D(30)), y0 - 50 - 70 * math.sin(D(30)), cx - 40, y0 - 50, PINK) + ct(cx - 104, y0 - 92, 'F', PINK, 'end', 13, True)
        b += carrow(cx + 40, y0 - 8, cx + 90, y0 - 8, AMB) + ct(cx + 94, y0 - 14, 'f', AMB, 'start', 12, True)
        b += t(cx, 218, 'N = mg + F sin 30° = %.0f N' % N4q, 'sm', 'middle')
    b += t(cx, 236, lab, 'sm', 'middle')
fig3 = fig(3, svg(700, 250, 'Two crates: one pulled by a rope angled thirty degrees upward, which reduces the normal force, and one pushed by a handle angled thirty degrees downward, which increases it', b),
           'The vertical part of an angled force changes the normal force, and friction follows N. With F = 100 N on a 25 kg crate (mg = 245 N), pulling upward gives N = 195 N, while pushing downward gives N = 295 N: 50% more friction for the same horizontal effort.')

# ---------- Figure 4: stacked blocks ----------
b = t(20, 26, 'Friction can be what makes something move', 'ti')
y0 = 190
b += line(60, y0, 420, y0, 'ax') + t(240, y0 + 18, 'frictionless floor', 'sm', 'middle')
b += block(150, y0 - 60, 160, 60, '6 kg') + block(190, y0 - 104, 70, 44, '2 kg')
b += carrow(310, y0 - 30, 380, y0 - 30, PINK) + ct(384, y0 - 26, 'F', PINK, 'start', 13, True)
b += carrow(225, y0 - 66, 265, y0 - 66, AMB, 2) + ct(270, y0 - 72, 'f on top block', AMB, 'start', 11, True)
b += carrow(225, y0 - 56, 185, y0 - 56, TEAL, 2) + ct(150, y0 - 66, 'f on bottom block', TEAL, 'end', 11, False)
b += t(460, 70, 'The top block is dragged along by', 'sm') + t(460, 86, 'static friction from the bottom block.', 'sm')
b += t(460, 116, 'Largest common acceleration:', 'sm') + t(460, 136, 'a = μₛ g = %.2f m/s²' % a5, 'ti')
b += t(460, 166, 'Largest F before the top slips:', 'sm') + t(460, 186, 'F = (2 + 6)(%.2f) = %.1f N' % (a5, F5), 'ti')
fig4 = fig(4, svg(700, 230, 'A 2 kilogram block resting on a 6 kilogram block, which is pulled by a force F along a frictionless floor; friction between the blocks drives the top block forward and holds the bottom block back', b),
           'Friction between the blocks is a third-law pair: forward on the top block, backward on the bottom one. It is the only horizontal force on the top block, so it is what accelerates it. If F is too large, the needed friction exceeds μ<sub>s</sub>N and the top block slides backward relative to the bottom one.')

html = f'''<h4>What this chapter is for</h4>
<p>Push a heavy box and at first nothing happens. Push harder and it suddenly breaks free and slides, and then it takes less effort to keep it going than it took to start it. That everyday experience is the whole subject of friction in miniature. Friction is the force a surface exerts along itself to resist sliding. Without it you could not walk, drive, hold a pencil or tie a knot; with too much of it machines waste energy and wear out. This chapter turns the experience into two simple models, one for surfaces that are not sliding (<b>static friction</b>) and one for surfaces that are (<b>kinetic friction</b>), and then uses Newton’s second law exactly as in the previous chapter, with one more force on the free-body diagram.</p>
<p>By the end you should be able to decide whether a body slips, find the friction force in either case, handle inclines and angled pulls correctly, and solve problems where friction is the force that drives the motion.</p>

<h4>1. Where friction comes from</h4>
<p>Even polished surfaces are rough at the microscopic scale. When two of them touch, they actually meet only at the tips of tiny bumps, and at those points the atoms bond weakly. Sliding means breaking and remaking these contacts, which takes force. Pressing the surfaces together harder squashes the bumps and increases the true contact area roughly in proportion to the normal force. That is why the simple models below make friction proportional to N, and why they do not depend on the apparent contact area: a brick slides with the same friction on its face or on its edge.</p>
<p>These are empirical rules, good to perhaps 10 to 20 percent. The coefficients μ<sub>s</sub> and μ<sub>k</sub> depend on both materials and on their condition (dry, wet, oily, clean), and they are measured, not derived. Typical values: rubber on dry concrete μ<sub>s</sub> ≈ 1.0, μ<sub>k</sub> ≈ 0.8; steel on steel (dry) about 0.7 and 0.6; ice on ice about 0.1 and 0.03; a lubricated joint 0.01 or less.</p>

<h4>2. Static friction: as much as needed, up to a limit</h4>
<p>When the surfaces are <b>not sliding</b> relative to each other, friction takes whatever value keeps them from sliding, up to a maximum:</p>
<p style="text-align:center"><b>f<sub>s</sub> ≤ μ<sub>s</sub> N</b></p>
<p>The inequality is the key point. Static friction is not μ<sub>s</sub>N in general: it is found from Newton’s laws, like a tension or a normal force. If you push a box with 60 N and it does not move, static friction is 60 N, whatever μ<sub>s</sub> is. Only at the <b>verge of slipping</b> does f<sub>s</sub> reach its maximum μ<sub>s</sub>N (Figure 1).</p>
<p>Its direction is along the surface, opposite the direction the body <i>would</i> slide if there were no friction. Sometimes that is opposite the applied force, but not always: for a car accelerating from rest, static friction on the driven tyres points <b>forward</b>, because without it the tyres would spin backward against the road.</p>
{fig1}

<h4>3. Kinetic friction: once sliding starts</h4>
<p>When the surfaces <b>are sliding</b>, friction has a definite size,</p>
<p style="text-align:center"><b>f<sub>k</sub> = μ<sub>k</sub> N</b></p>
<p>directed opposite the <b>relative velocity</b> of the surfaces. In most cases μ<sub>k</sub> &lt; μ<sub>s</sub>, which is the "harder to start than to keep going" effect. To a good approximation μ<sub>k</sub> does not depend on the sliding speed. The two cases need different reasoning, so always ask first: is this surface sliding or not?</p>

<h4>4. The normal force is not always mg</h4>
<p>Since friction is proportional to N, a wrong normal force gives a wrong friction force. N is a contact force found from the equation perpendicular to the surface, ΣF<sub>⊥</sub> = 0 (when there is no acceleration across the surface). It equals mg only when the surface is horizontal and nothing else pushes or pulls vertically.</p>
<ul>
<li><b>On an incline</b> at angle θ: N = mg cos θ (Figure 2).</li>
<li><b>Pulled upward at angle φ</b>: N = mg − F sin φ. The pull lifts some of the weight, so friction drops.</li>
<li><b>Pushed downward at angle φ</b>: N = mg + F sin φ. The push presses the body into the floor (Figure 3).</li>
</ul>
{fig2}
<p>The incline gives two classic results. With friction up the slope and the block sliding down, the along-slope equation mg sin θ − μ<sub>k</sub>mg cos θ = ma gives <b>a = g(sin θ − μ<sub>k</sub> cos θ)</b>, independent of the mass. And a block placed at rest starts to slide once mg sin θ exceeds μ<sub>s</sub>mg cos θ, which happens at the <b>angle of repose</b> tan θ<sub>c</sub> = μ<sub>s</sub>. Tilting a board until an object just starts to slip is a standard way to measure μ<sub>s</sub>.</p>
{fig3}

<h4>5. A method for friction problems</h4>
<ol>
<li>Draw the free-body diagram with N and a friction force along the surface. If you are not sure which way friction points, pick a direction: a negative answer means it points the other way.</li>
<li>Find N from the perpendicular equation. Do not assume N = mg.</li>
<li>Decide whether the surfaces slide. If you do not know, <b>assume no slipping</b>, solve for the friction needed, and compare with μ<sub>s</sub>N. If the needed friction is less than or equal to μ<sub>s</sub>N, the assumption holds. If not, the body slides: redo the problem with f = μ<sub>k</sub>N.</li>
<li>Apply ΣF = ma along the surface and solve.</li>
</ol>
<p>Problems that ask for "the largest force before slipping", "the steepest slope" or "the maximum acceleration" are verge-of-slipping problems: set f<sub>s</sub> = μ<sub>s</sub>N and solve.</p>
{fig4}

<h4>6. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · Does the crate move</b>
<p>A 20 kg crate sits on a floor with μ<sub>s</sub> = 0.50 and μ<sub>k</sub> = 0.40. N = mg = {N1:.0f} N, so static friction can reach at most 0.50 × {N1:.0f} = {fsmax1:.0f} N. With a {P1a:.0f} N push the crate stays put and static friction is exactly <b>{P1a:.0f} N</b>. With a {P1b:.0f} N push it slides: f<sub>k</sub> = 0.40 × {N1:.0f} = {fk1:.1f} N, and a = ({P1b:.0f} − {fk1:.1f})/20 = <b>{a1:.2f} m/s²</b>.</p></div>
<div class="lb-ex"><b>Example 2 · Down and up a rough slope</b>
<p>A 5 kg block on a 30° slope with μ<sub>k</sub> = 0.20. Sliding down, friction acts up the slope: a = 9.8(sin 30° − 0.20 cos 30°) = <b>{a2dn:.2f} m/s²</b> down the slope. If instead the block is launched up the slope, friction and gravity both point down the slope while it rises: it slows at a = 9.8(sin 30° + 0.20 cos 30°) = <b>{a2up:.2f} m/s²</b>. Going up and coming down are different problems because friction reverses.</p></div>
<div class="lb-ex"><b>Example 3 · Angle of repose</b>
<p>A crate on a tilting ramp has μ<sub>s</sub> = 0.60. It begins to slide when tan θ = 0.60, at θ = <b>{th3:.1f}°</b>, whatever its mass.</p></div>
<div class="lb-ex"><b>Example 4 · Pull or push</b>
<p>A 25 kg crate (μ<sub>k</sub> = 0.30) is moved with 100 N at 30° to the horizontal. Pulling upward: N = 245 − 50 = {N4p:.0f} N, f = {f4p:.1f} N, horizontal force 100 cos 30° = 86.6 N, so a = (86.6 − {f4p:.1f})/25 = <b>{a4p:.2f} m/s²</b>. Pushing downward at the same angle: N = {N4q:.0f} N and f = {f4q:.1f} N, which is more than the 86.6 N horizontal push. A sliding crate would slow down, and a crate at rest would not start moving. Pull, don’t push.</p></div>
<div class="lb-ex"><b>Example 5 · Stacked blocks</b>
<p>A 2 kg block sits on a 6 kg block on a frictionless floor; μ<sub>s</sub> = 0.40 between the blocks. A force F pulls the bottom block (Figure 4). The top block can be accelerated only by friction, at most (μ<sub>s</sub> × 2g)/(2 kg) = μ<sub>s</sub>g = {a5:.2f} m/s². Moving together, the pair needs F = 8a, so the largest F without slipping is <b>{F5:.1f} N</b>.</p></div>
<div class="lb-ex"><b>Example 6 · Why anti-lock brakes help</b>
<p>A car at 25 m/s brakes on a road with μ<sub>s</sub> = 0.80 and μ<sub>k</sub> = 0.60. With the wheels still rolling (static friction at its limit) the deceleration is μ<sub>s</sub>g and the stopping distance is v²/(2μ<sub>s</sub>g) = <b>{d6s:.1f} m</b>. With the wheels locked and skidding it is v²/(2μ<sub>k</sub>g) = <b>{d6k:.1f} m</b>. Keeping the tyres just short of skidding saves over 13 m, and the driver can still steer.</p></div>

<h4>7. Common mistakes</h4>
<ul>
<li>Writing f = μ<sub>s</sub>N for a body that is not on the verge of slipping. Static friction is whatever is needed, up to μ<sub>s</sub>N.</li>
<li>Using N = mg on an incline or with an angled force.</li>
<li>Pointing friction opposite the applied force instead of opposite the relative motion (or the tendency to move).</li>
<li>Using μ<sub>s</sub> for a sliding body, or μ<sub>k</sub> to decide whether a body starts to move.</li>
<li>Forgetting that friction on a launched block reverses when the block stops and starts sliding back (and that it may not slide back at all if tan θ ≤ μ<sub>s</sub>).</li>
</ul>

<h4>Summary</h4>
<p>Friction acts along a surface and opposes sliding. Static friction (no sliding) takes whatever value is needed, up to f<sub>s</sub> = μ<sub>s</sub>N at the verge of slipping. Kinetic friction (sliding) is f<sub>k</sub> = μ<sub>k</sub>N, opposite the relative velocity, usually with μ<sub>k</sub> &lt; μ<sub>s</sub>. N comes from the equation perpendicular to the surface: mg cos θ on an incline, mg ∓ F sin φ with an angled pull or push. On a slope, a = g(sin θ − μ<sub>k</sub> cos θ) sliding down, and slipping starts at tan θ = μ<sub>s</sub>. When unsure whether a body slips, assume it does not, find the friction needed, and check it against μ<sub>s</sub>N.</p>
'''

finish('friction', html)
