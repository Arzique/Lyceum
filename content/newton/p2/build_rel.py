# builds rel.html: full chapter notes for Newton Physics 2, Ch 37 (special relativity). Run from this folder.
from figs import *
import math

def gam(b):
    return 1 / math.sqrt(1 - b * b)

# ---------- Figure 1: light clock ----------
b = t(20, 26, 'A light clock, at rest and moving', 'ti')
# rest
b += rect(70, 50, 60, 8, 'body', 1) + rect(70, 222, 60, 8, 'body', 1)
b += arrow(100, 218, 100, 62, 'c2', '#f59e0b', 8) + arrow(108, 62, 108, 218, 'c2', '#f59e0b', 8)
b += t(100, 252, 'in the clock’s frame:', 'sm', 'middle') + t(100, 268, 'Δt₀ = 2d/c', 'ti', 'middle')
b += line(140, 58, 140, 222, 'ax') + t(146, 144, 'd', 'ti')
# moving
xs = [250, 410, 570]
for k, x in enumerate(xs):
    b += rect(x - 30, 50, 60, 8, 'body', 1) + rect(x - 30, 222, 60, 8, 'body', 1)
b += arrow(250, 218, 406, 62, 'c2', '#f59e0b', 8) + arrow(414, 62, 568, 218, 'c2', '#f59e0b', 8)
b += arrow(600, 140, 660, 140, 'arr', 'arrh', 8) + t(630, 132, 'u', 'ti', 'middle')
b += line(250, 240, 410, 240, 'ax') + t(330, 256, 'uΔt/2', 'sm', 'middle')
b += t(300, 120, 'c Δt / 2', 'sm', 'end')
b += t(410, 272, 'seen by an observer the clock passes: the light goes farther at the same speed c,', 'sm', 'middle')
b += t(410, 288, 'so each tick takes longer:  Δt = γΔt₀', 'ti', 'middle')
fig1 = fig(2, svg(720, 298, 'A light clock bouncing a pulse between two mirrors, at rest and moving sideways at speed u', b),
           'Time dilation from a light clock. In its own frame a pulse goes straight up and down. For an observer watching it move at speed u, the pulse follows a longer diagonal path, but light has the same speed c in both frames. Pythagoras gives (cΔt/2)² = d² + (uΔt/2)², which leads to Δt = Δt₀/√(1 − u²/c²).')

# ---------- Figure 2: simultaneity ----------
b = t(20, 26, 'Relativity of simultaneity', 'ti')
for k, (oy, title) in enumerate(((60, 'Train frame (a passenger at the middle of the boxcar)'), (180, 'Ground frame (an observer beside the track)'))):
    b += t(30, oy - 14, title, 'sm')
    x0 = 120 if k == 0 else 120
    b += rect(x0, oy, 400, 60, 'body', 6)
    b += circle(x0 + 200, oy + 30, 7, 'dt')
    b += t(x0 - 10, oy + 34, 'A′', 'ti', 'end') + t(x0 + 410, oy + 34, 'B′', 'ti')
    if k == 0:
        b += arrow(x0 + 10, oy + 30, x0 + 186, oy + 30, 'c2', '#f59e0b', 7) + arrow(x0 + 390, oy + 30, x0 + 214, oy + 30, 'c2', '#f59e0b', 7)
        b += t(560, oy + 26, 'both flashes travel the same', 'sm') + t(560, oy + 42, 'distance at c: they arrive', 'sm') + t(560, oy + 58, 'together → simultaneous', 'sm')
    else:
        b += arrow(x0 + 10, oy + 30, x0 + 150, oy + 30, 'c2', '#f59e0b', 7) + arrow(x0 + 390, oy + 30, x0 + 250, oy + 30, 'c2', '#f59e0b', 7)
        b += arrow(x0 + 230, oy + 74, x0 + 290, oy + 74, 'arr', 'arrh', 7) + t(x0 + 300, oy + 78, 'train moves right', 'sm')
        b += t(560, oy + 10, 'The passenger moves toward', 'sm') + t(560, oy + 26, 'the front flash, so it would', 'sm') + t(560, oy + 42, 'arrive first. Since the flashes', 'sm') + t(560, oy + 58, 'did arrive together, B′ must', 'sm') + t(560, oy + 74, 'have flashed first.', 'sm')
fig2 = fig(1, svg(760, 266, 'A boxcar with light flashes from both ends meeting at an observer in the middle, seen in the train frame and in the ground frame', b),
           'Lightning strikes both ends of a moving boxcar, leaving marks A′ and B′. The light from both reaches the passenger at the middle of the car at the same moment, so in the train frame the strikes were simultaneous. An observer on the ground sees the passenger moving toward B′, and concludes that B′ was struck first. Two events at different places that are simultaneous in one frame are not simultaneous in another.')

# ---------- Figure 3: gamma graph ----------
b = t(20, 26, 'The Lorentz factor γ = 1/√(1 − u²/c²)', 'ti')
ox, oy, w, h = 70, 50, 560, 200
b += axes(ox, oy, w, h, 'u/c', 'γ')
X = lambda u: ox + u * w
Y = lambda g: oy + h - (g - 1) / 6 * h
b += curve(gam, 0, 0.986, X, Y, 200, 'c1')
for g in (1, 2, 3, 4, 5, 6, 7):
    b += t(ox - 6, Y(g) + 4, str(g), 'sm', 'end')
for u in (0.2, 0.4, 0.6, 0.8):
    b += t(X(u), oy + h + 16, '%.1f' % u, 'sm', 'middle')
for u, lab in ((0.6, 'γ = 1.25'), (0.8, 'γ = 1.67'), (0.95, 'γ = 3.2')):
    b += circle(X(u), Y(gam(u)), 3.5, 'dt2') + t(X(u) - 8, Y(gam(u)) - 6, lab, 'sm', 'end')
b += line(X(1), oy, X(1), oy + h, 'gr', '4 4') + t(X(1) + 6, oy + 14, 'u → c: γ → ∞', 'sm')
b += t(X(0.08), Y(1.3), 'everyday speeds: γ ≈ 1', 'sm')
fig3 = fig(3, svg(720, 276, 'A graph of the Lorentz factor gamma against u over c, near 1 at low speed and rising steeply toward infinity as u approaches c', b),
           'γ stays extremely close to 1 for any speed we meet in daily life: for a jet at 300 m/s it differs from 1 by 5 × 10⁻¹³. Relativistic effects only become large when u is a sizeable fraction of c, and γ grows without limit as u approaches c.')

# ---------- Figure 4: kinetic energy ----------
b = t(20, 26, 'Kinetic energy: relativistic versus Newtonian', 'ti')
ox, oy, w, h = 70, 50, 560, 200
b += axes(ox, oy, w, h, 'u/c', 'K / mc²')
X = lambda u: ox + u * w
Y = lambda k: oy + h - k / 3 * h
b += curve(lambda u: gam(u) - 1, 0, 0.97, X, Y, 200, 'c1') + curve(lambda u: 0.5 * u * u, 0, 1, X, Y, 100, 'c2')
b += line(X(1), oy, X(1), oy + h, 'gr', '4 4')
b += line(420, 70, 444, 70, 'c1') + t(450, 74, 'K = (γ − 1)mc²', 'sm') + line(420, 90, 444, 90, 'c2') + t(450, 94, 'Newton: K = ½mu²', 'sm')
for k in (0, 1, 2, 3):
    b += t(ox - 6, Y(k) + 4, str(k), 'sm', 'end')
for u in (0.2, 0.4, 0.6, 0.8):
    b += t(X(u), oy + h + 16, '%.1f' % u, 'sm', 'middle')
b += t(X(0.3), Y(0.5), 'agree at low speed', 'sm', 'middle')
fig4 = fig(4, svg(720, 276, 'Graphs of kinetic energy against speed: the relativistic curve rises without limit as speed approaches c, while the Newtonian parabola stays finite', b),
           'At low speed the two formulas agree. Near c the relativistic kinetic energy grows without bound: an infinite amount of work would be needed to bring a massive particle up to the speed of light, which is why nothing with mass can reach it.')

# ---------- numbers ----------
tau1, b1 = 2.2e-6, 0.998
g1 = gam(b1); dt1 = g1 * tau1; d1 = b1 * 2.998e8 * dt1; d1n = b1 * 2.998e8 * tau1
L2 = 100 * math.sqrt(1 - 0.6 ** 2)
v3 = (0.8 + 0.6) / (1 + 0.8 * 0.6)
fr4 = math.sqrt((1 + 0.6) / (1 - 0.6)); lam4 = 500 / fr4
b5 = 0.99; g5 = gam(b5); E5 = g5 * 0.511; K5 = E5 - 0.511; p5 = g5 * 0.511 * b5; K5n = 0.5 * 0.511 * b5 ** 2
E6 = 1e-3 * (2.998e8) ** 2

html = f'''<h4>What this chapter is for</h4>
<p>Newtonian mechanics works beautifully for cars, planets and baseballs, but it fails for things moving at a sizeable fraction of the speed of light: electrons in accelerators, particles from space, the electrons inside heavy atoms. In 1905 Einstein replaced Newton’s ideas of absolute space and time with <b>special relativity</b>, built on two simple postulates. Its consequences are startling: moving clocks run slow, moving objects are shortened, events that are simultaneous for one observer are not for another, and mass is a form of energy, E = mc². Every one of these has been confirmed to high precision. GPS satellites, for example, must correct their clocks for relativity or their positions would drift by kilometres a day.</p>
<p>By the end you should be able to: state the two postulates; explain why simultaneity is relative; calculate time dilation and length contraction and identify proper time and proper length; use the Lorentz transformations and the relativistic velocity addition rule; apply the relativistic Doppler effect; and use relativistic momentum, kinetic energy, rest energy and E² = (mc²)² + (pc)².</p>

<h4>1. The postulates</h4>
<p>An <b>inertial frame</b> is one in which Newton’s first law holds: a body with no net force moves in a straight line at constant speed. Einstein’s postulates are:</p>
<ol>
<li><b>The principle of relativity.</b> The laws of physics are the same in every inertial frame. No experiment done inside a closed, smoothly moving lab can tell whether it is “really” moving.</li>
<li><b>The constancy of the speed of light.</b> The speed of light in vacuum is the same, c, in every inertial frame, independent of the motion of the source.</li>
</ol>
<p>The second postulate is the shocking one. If you chase a light beam at 0.9c, you still measure it passing you at c, not 0.1c. Maxwell’s equations predicted c from ε₀ and μ₀ with no mention of a frame, and experiments such as Michelson and Morley’s found no change in c with the Earth’s motion. Taking the postulates seriously forces us to give up the idea that time and distance are the same for all observers.</p>

<h4>2. Relativity of simultaneity</h4>
<p>An <b>event</b> is something that happens at a particular place and time. Each observer assigns times using clocks at rest in their own frame, synchronised by light signals. Consider a boxcar moving along a track, with an observer at its middle. Lightning strikes both ends. If the flashes reach the middle observer at the same moment, then in the train’s frame the strikes were simultaneous: the light travelled equal distances at the same speed. But an observer on the ground sees the middle of the train moving toward the front flash during the light’s trip, so for the front flash to arrive at the same moment, it must have been emitted <i>earlier</i>. Both are right in their own frames: <b>simultaneity is relative</b>. Events at different places that are simultaneous in one frame need not be simultaneous in another.</p>
''' + fig2 + f'''

<h4>3. Relativity of time intervals</h4>
<p>Picture a clock that ticks by bouncing a light pulse between two mirrors a distance d apart. In the clock’s own frame a round trip takes Δt₀ = 2d/c. Now let the clock move sideways at speed u past an observer. To that observer the pulse travels a longer, slanting path, but at the same speed c, so each tick takes longer. The geometry gives</p>
<div class="lb-eq">Δt = Δt₀/√(1 − u²/c²) = γΔt₀ &nbsp;&nbsp;&nbsp;&nbsp; γ = 1/√(1 − u²/c²)</div>
<p>This is <b>time dilation</b>. Δt₀ is the <b>proper time</b>: the time between two events measured by a clock present at both, that is, in the frame where the events happen at the same place. Every other observer measures a longer interval. The effect is symmetric: each of two observers moving relative to each other sees the <i>other’s</i> clock running slow. There is no contradiction, because comparing the clocks requires a judgment about simultaneity, which they disagree on.</p>
''' + fig1 + f'''
<div class="lb-ex"><b>Example 1 · Muons from the sky</b>Muons are made high in the atmosphere by cosmic rays. At rest a muon lives on average {tau1 * 1e6:.1f} μs. If a muon moves at {b1}c, how long does it live as measured from the ground, and how far does it travel? How far would it go if there were no time dilation?
<p>γ = 1/√(1 − {b1}²) = <b>{g1:.1f}</b>. Ground lifetime Δt = γΔt₀ = <b>{dt1 * 1e6:.1f} μs</b>, during which it travels ({b1})(3.00 × 10<sup>8</sup>)({dt1:.3e}) = <b>{d1 / 1000:.1f} km</b>. Without time dilation it would go only {d1n:.0f} m, and almost none would reach sea level. Many do reach the ground: direct evidence for time dilation.</p></div>
<p><b>The twin paradox.</b> If one twin travels to a distant star at high speed and returns, she will be younger than her stay-at-home brother. The situation is not symmetric: she changes frames when she turns round, while he stays in one inertial frame, and only his calculation of her ageing with the simple formula is valid throughout. Atomic clocks flown round the world on aircraft confirm the effect.</p>

<h4>4. Relativity of length</h4>
<p>A rod at rest in some frame has its <b>proper length</b> l₀ in that frame. Observers for whom the rod moves along its length at speed u measure it shorter:</p>
<div class="lb-eq">l = l₀√(1 − u²/c²) = l₀/γ</div>
<p>This <b>length contraction</b> follows from time dilation. In the muon example, the muon’s own view is that its lifetime is a normal 2.2 μs, but the atmosphere rushing past it is contracted by a factor of {g1:.1f}, so it only has to cross {d1n:.0f} m of air. Both views agree on the outcome. Lengths perpendicular to the motion are not changed.</p>
<div class="lb-ex"><b>Example 2 · A fast spaceship</b>A spaceship is 100 m long at rest. How long is it measured to be from a space station it passes at 0.600c? How long does the ship take to pass a fixed point on the station, as measured by the station?
<p>γ = 1/√(1 − 0.36) = 1.25, so l = 100/1.25 = <b>{L2:.0f} m</b>. Time to pass: l/u = 80/(0.600 × 3.00 × 10<sup>8</sup>) = <b>{80 / (0.6 * 2.998e8) * 1e9:.0f} ns</b>.</p></div>

<h4>5. The Lorentz transformations</h4>
<p>The Galilean rules x′ = x − ut, t′ = t must be replaced. If frame S′ moves at speed u along +x relative to frame S, with origins together at t = t′ = 0, the coordinates of an event are related by the <b>Lorentz transformations</b>:</p>
<div class="lb-eq">x′ = γ(x − ut) &nbsp;&nbsp;&nbsp; y′ = y &nbsp;&nbsp;&nbsp; z′ = z &nbsp;&nbsp;&nbsp; t′ = γ(t − ux/c²)</div>
<p>All the effects so far are packed inside these. The term ux/c² in t′ is the relativity of simultaneity: events with the same t but different x have different t′. For u much less than c, γ ≈ 1 and ux/c² ≈ 0, and the Galilean rules return.</p>
<p>Differentiating gives the rule for combining velocities. If an object moves at v<sub>x</sub> in S, its velocity in S′ is</p>
<div class="lb-eq">v′<sub>x</sub> = (v<sub>x</sub> − u)/(1 − uv<sub>x</sub>/c²) &nbsp;&nbsp;&nbsp;&nbsp; or, inverted, &nbsp; v<sub>x</sub> = (v′<sub>x</sub> + u)/(1 + uv′<sub>x</sub>/c²)</div>
<p>However the speeds are combined, the result never exceeds c, and if either speed is c the result is c, as the second postulate demands.</p>
''' + fig3 + f'''
<div class="lb-ex"><b>Example 3 · Adding velocities</b>A spaceship moving at 0.800c relative to the Earth fires a probe forward at 0.600c relative to the ship. How fast is the probe moving relative to the Earth?
<p>v = (0.600c + 0.800c)/(1 + (0.800)(0.600)) = 1.400c/1.480 = <b>{v3:.3f}c</b>, not 1.4c.</p></div>

<h4>6. The Doppler effect for light</h4>
<p>Light from a moving source is shifted in frequency, but unlike sound there is no medium, so only the relative speed u matters. For a source and observer approaching each other,</p>
<div class="lb-eq">f = √[(c + u)/(c − u)] f₀ &nbsp;&nbsp;&nbsp;&nbsp; (receding: swap the signs)</div>
<p>Approaching sources are shifted to higher frequency (<b>blueshift</b>); receding ones to lower (<b>redshift</b>). Astronomers measure the redshifts of galaxies to find how fast they are moving away; police radar uses the shift of reflected microwaves.</p>
<div class="lb-ex"><b>Example 4 · A blueshift</b>A spaceship approaching the Earth at 0.600c sends a signal with wavelength 500 nm in its own frame. What wavelength is received?
<p>f/f₀ = √(1.6/0.4) = {fr4:.1f}, so λ = λ₀/{fr4:.1f} = <b>{lam4:.0f} nm</b>, in the ultraviolet.</p></div>

<h4>7. Relativistic momentum</h4>
<p>With the Lorentz transformations, momentum p = mv would not be conserved in collisions seen from different frames. The fix is</p>
<div class="lb-eq">p = γmv = mv/√(1 − v²/c²)</div>
<p>where m is the ordinary (rest) mass, the same in all frames. At low speed this is mv. As v approaches c, p grows without limit, so a steady force gives ever smaller gains in speed: in Newton’s second law, F = dp/dt, the same force produces less and less acceleration as the speed approaches c.</p>

<h4>8. Relativistic work and energy</h4>
<p>The work done in bringing a particle from rest to speed v is its kinetic energy, and with relativistic momentum this work comes out as</p>
<div class="lb-eq">K = (γ − 1)mc² &nbsp;&nbsp;&nbsp;&nbsp; E = γmc² = K + mc² &nbsp;&nbsp;&nbsp;&nbsp; E² = (mc²)² + (pc)²</div>
<p>The quantity <b>mc²</b> is the <b>rest energy</b>: energy that a particle has simply because it has mass. It is real energy that can be released: in nuclear reactions (Chapter 43) a small decrease in total mass appears as a large release of kinetic energy, and when an electron meets a positron, their entire rest energy becomes gamma-ray photons. In particle physics, energies are given in electron-volts (1 eV = 1.602 × 10<sup>−19</sup> J), and masses as energies: an electron’s rest energy is 0.511 MeV, a proton’s 938 MeV. For a massless particle such as a photon, E = pc.</p>
''' + fig4 + f'''
<div class="lb-ex"><b>Example 5 · A fast electron</b>An electron (mc² = 0.511 MeV) moves at {b5}c. Find γ, its total energy, kinetic energy and momentum. Compare with the Newtonian kinetic energy.
<p>γ = 1/√(1 − {b5}²) = <b>{g5:.2f}</b>. E = γmc² = <b>{E5:.2f} MeV</b>. K = E − mc² = <b>{K5:.2f} MeV</b>. p = γmv = ({g5:.2f})(0.511 MeV/c²)({b5}c) = <b>{p5:.2f} MeV/c</b>. Check: √(0.511² + {p5:.2f}²) = {math.sqrt(0.511 ** 2 + p5 ** 2):.2f} MeV ✓. Newton would give ½mv² = {K5n:.2f} MeV, wrong by a factor of {K5 / K5n:.0f}.</p></div>
<div class="lb-ex"><b>Example 6 · Energy in a gram</b>What is the rest energy of 1.0 g of matter?
<p>E = mc² = (1.0 × 10<sup>−3</sup>)(3.00 × 10<sup>8</sup>)² = <b>{E6:.1e} J</b>, roughly the energy released by twenty thousand tonnes of TNT. Ordinary chemical reactions change masses by only about one part in 10<sup>10</sup>, too little to notice.</p></div>

<h4>9. Newtonian mechanics and relativity</h4>
<p>Relativity does not throw Newtonian mechanics away; it shows where it is valid. Whenever v ≪ c, γ ≈ 1 + ½v²/c², and every relativistic formula reduces to the Newtonian one: p → mv, K → ½mv², and the Lorentz transformations → Galilean ones. Newton’s laws remain the right tool for engineering and everyday motion. This pattern, where a new theory contains the old one as a limiting case, recurs in the quantum physics of the next chapters. Einstein’s later general theory of relativity extends these ideas to gravity and accelerated frames.</p>

<h4>Common mistakes</h4>
<ul>
<li><b>Choosing the wrong frame for proper time or length.</b> Proper time is measured where the two events occur at the same place; proper length is measured in the object’s rest frame. They are the shortest time and the longest length.</li>
<li><b>Adding velocities as u + v</b> at high speed. Use the relativistic rule.</li>
<li><b>Writing K = ½γmv²,</b> or using p = mv near c.</li>
<li><b>Thinking only moving clocks “really” slow down.</b> Each observer sees the other’s clocks slow; the effect is about measurement between frames, not a mechanical fault in clocks.</li>
<li><b>Contracting lengths perpendicular to the motion.</b> Only lengths along the velocity contract.</li>
</ul>

<h4>Check yourself</h4>
<ul>
<li>At what speed is γ = 2? (0.866c.)</li>
<li>A spaceship flies past at 0.8c. Its crew measure a meal to take 30 min. How long does it take by your clocks?</li>
<li>Can a photon have zero momentum? Can an electron have kinetic energy larger than its rest energy?</li>
<li>Two spaceships approach each other, each at 0.5c relative to Earth. At what speed does each crew see the other approaching? (0.8c.)</li>
<li>Why does the muon “see” a thinner atmosphere rather than a longer life?</li>
</ul>

<h4>Summary</h4>
<ul>
<li>Postulates: physics is the same in all inertial frames; c is the same in all inertial frames.</li>
<li>Simultaneity is relative. γ = 1/√(1 − u²/c²).</li>
<li>Time dilation Δt = γΔt₀ (Δt₀ proper time, same place). Length contraction l = l₀/γ (l₀ proper length, rest frame), along the motion only.</li>
<li>Lorentz: x′ = γ(x − ut), t′ = γ(t − ux/c²). Velocities: v′ = (v − u)/(1 − uv/c²); never exceeds c.</li>
<li>Doppler: f = √[(c + u)/(c − u)]f₀ approaching.</li>
<li>p = γmv; K = (γ − 1)mc²; E = γmc² = K + mc²; E² = (mc²)² + (pc)²; photon E = pc.</li>
</ul>
'''
open('rel.html', 'w', encoding='utf-8').write(html)
import re
print('rel.html', len(re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', html, flags=re.S).split()), 'words (rough)')
