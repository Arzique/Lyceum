# builds induct.html: full chapter notes for Newton Physics 2, Ch 29-30 (Faraday and Lenz background, mutual and self-inductance, magnetic-field energy). Run from this folder.
from figs import *
import math

MU0 = 4 * math.pi * 1e-7

def xs(x0, y0, nx, ny, dx, dy):
    s = ''
    for i in range(nx):
        for j in range(ny):
            x, y = x0 + i * dx, y0 + j * dy
            s += line(x - 4, y - 4, x + 4, y + 4, 'ax') + line(x - 4, y + 4, x + 4, y - 4, 'ax')
    return s

def ccw_arc(cx, cy, r, a0, a1, cls='c2', col='#f59e0b'):
    """arc drawn counter-clockwise on screen from angle a0 to a1 (degrees, maths sense, y up) with a head at a1"""
    p0 = (cx + r * math.cos(math.radians(a0)), cy - r * math.sin(math.radians(a0)))
    p1 = (cx + r * math.cos(math.radians(a1)), cy - r * math.sin(math.radians(a1)))
    s = '<path class="%s" d="M %.1f %.1f A %.1f %.1f 0 0 0 %.1f %.1f"/>' % (cls, p0[0], p0[1], r, r, p1[0], p1[1])
    # tangent for counter-clockwise travel at a1: direction (-sin, -cos) in screen coords
    a = math.radians(a1)
    tx, ty = -math.sin(a), -math.cos(a)
    return s + arrow(p1[0] - tx * 2, p1[1] - ty * 2, p1[0] + tx * 6, p1[1] + ty * 6, cls, col, 8)

# ---------- Figure 1: Lenz's law, increasing B into the page ----------
b = t(20, 26, 'Flux into the page is increasing', 'ti')
b += xs(50, 56, 7, 6, 32, 32)
b += '<circle class="c1" cx="146" cy="136" r="62"/>'
b += ccw_arc(146, 136, 62, 200, 330) + ccw_arc(146, 136, 62, 20, 150)
b += t(146, 262, 'induced current: counter-clockwise', 'sm', 'middle')
b += t(300, 60, '1. Which way does B point through the loop?  Into the page.', 'sm')
b += t(300, 80, '2. Is the flux growing or shrinking?  Growing.', 'sm')
b += t(300, 100, '3. Lenz: the induced field must oppose the change,', 'sm')
b += t(300, 116, '    so inside the loop it points out of the page.', 'sm')
b += t(300, 136, '4. Right-hand rule for a loop: thumb out of the page', 'sm')
b += t(300, 152, '    means fingers (current) counter-clockwise.', 'sm')
b += circle(470, 200, 14, 'fl2') + circle(470, 200, 3, 'dt2') + t(492, 204, 'induced B (out)', 'sm')
b += t(300, 240, 'If the flux were shrinking, the current would flip:', 'sm') + t(300, 256, 'it would try to keep the flux into the page.', 'sm')
fig1 = fig(1, svg(640, 272, 'A wire loop in a magnetic field into the page that is growing stronger, with the induced current counter-clockwise', b),
           'Lenz’s law in four steps. A growing field into the page drives a counter-clockwise current, whose own field points out of the page inside the loop and so opposes the growth. The induced current always fights the <i>change</i> in flux, not the flux itself.')

# ---------- Figure 2: sliding rod ----------
b = xs(70, 60, 11, 5, 40, 34) + t(20, 28, 'Slide-wire generator (B into the page)', 'ti')
b += line(60, 50, 560, 50, 'c1') + line(60, 210, 560, 210, 'c1')
b += res(60, 50, 60, 210, 'R', lx=-4)
b += rect(372, 40, 10, 180, 'body', 2)
b += arrow(390, 130, 450, 130, 'c1', '#2dd4bf', 8) + t(420, 122, 'v', 'ti', 'middle')
b += arrow(366, 196, 366, 70, 'arr', 'arrh', 8) + t(340, 112, 'I', 'ti')
b += arrow(360, 160, 312, 160, 'c3', '#f472b6', 8) + t(300, 152, 'F', 'ti', 'end')
b += arrow(80, 82, 80, 178, 'arr', 'arrh', 8)
b += line(530, 50, 530, 210, 'ax', '3 3') + t(538, 134, 'L', 'ti')
b += t(580, 100, 'ℰ = vBL', 'ti') + t(580, 120, 'I = vBL / R', 'sm') + t(580, 138, 'F = ILB,', 'sm') + t(580, 154, 'against v', 'sm')
fig2 = fig(2, svg(680, 240, 'A metal rod sliding to the right on two rails in a magnetic field into the page, driving a current around the circuit', b),
           'Motional emf. The rod moves right, so the charges in it feel qv × B, which points up the rod. Current flows up the rod and down through the resistor: counter-clockwise, as Lenz’s law demands for a growing area. The current in the rod then feels a force ILB to the left, so you must keep pushing to keep it moving.')

# ---------- Figure 3: mutual inductance ----------
b = t(20, 26, 'Two coils sharing flux', 'ti')
def helix(x0, x1, y, r, n, cls):
    s = ''
    w = (x1 - x0) / n
    for i in range(n):
        x = x0 + i * w
        s += '<ellipse class="%s" cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f"/>' % (cls, x + w / 2, y, w * 0.35, r)
    return s
b += helix(90, 260, 140, 44, 8, 'c1') + t(175, 76, 'coil 1: N₁ turns, current i₁', 'sm', 'middle')
b += helix(340, 520, 140, 52, 9, 'c2') + t(430, 70, 'coil 2: N₂ turns', 'sm', 'middle')
for dy in (-26, 0, 26):
    b += line(60, 140 + dy, 580, 140 + dy, 'gr', '6 4')
b += arrow(470, 140, 590, 140, 'ax', '#94a3b8', 7) + t(596, 144, 'B₁', 'ti')
b += t(90, 222, 'i₁ changes  →  B₁ and the flux Φ₂ through coil 2 change', 'sm')
b += t(90, 240, '→  emf in coil 2:  ℰ₂ = −M di₁/dt', 'sm')
b += t(90, 258, 'M = N₂Φ₂ / i₁, and the same M works the other way: ℰ₁ = −M di₂/dt', 'sm')
fig3 = fig(3, svg(640, 270, 'Two coaxial coils; the field of coil 1 threads coil 2, so a changing current in coil 1 induces an emf in coil 2', b),
           'Mutual inductance. Part of the field made by coil 1 threads coil 2. When i₁ changes, that flux changes and an emf appears in coil 2. The constant M depends only on the geometry (sizes, turns, spacing and any iron core), and the same M works in both directions.')

# ---------- Figure 4: inductor voltage polarity ----------
b = t(20, 26, 'The emf of an inductor opposes changes in its current', 'ti')
rows = [('i constant', 'di/dt = 0', 'no voltage across L', '', ''),
        ('i increasing', 'di/dt > 0', 'V_a − V_b = L di/dt > 0', '+', '−'),
        ('i decreasing', 'di/dt < 0', 'V_a − V_b = L di/dt < 0', '−', '+')]
for k, (a1, a2, a3, pa, pb) in enumerate(rows):
    y = 72 + k * 70
    b += circle(60, y, 3, 'dt') + t(56, y - 10, 'a', 'sm', 'middle') + circle(250, y, 3, 'dt') + t(254, y - 10, 'b', 'sm', 'middle')
    b += coil(60, y, 250, y)
    b += arrow(110, y + 22, 200, y + 22, 'arr', 'arrh', 7) + t(206, y + 26, 'i', 'ti')
    if pa:
        b += t(80, y - 14, pa, 'ti', 'middle') + t(230, y - 14, pb, 'ti', 'middle')
    b += t(300, y - 6, a1 + ' (' + a2 + ')', '') + t(300, y + 12, a3.replace('V_a − V_b', 'Vₐ − V_b'), 'sm')
b += t(300, 262, 'Like inertia: L resists the change, not the current.', 'sm')
fig4 = fig(4, svg(640, 276, 'An inductor between points a and b carrying current to the right, shown with constant, increasing and decreasing current and the resulting polarity', b),
           'Reading an inductor in a circuit. With current flowing from a to b, the potential drop from a to b is L di/dt. A growing current makes a higher than b (the inductor pushes back like a resistor); a falling current makes b higher (the inductor pushes the current onward like a battery).')
fig4 = fig4.replace('V_b', 'V<tspan baseline-shift="sub" font-size="8">b</tspan>')

# ---------- numbers for the examples ----------
# Ex 1 loop in changing field
N1, r1 = 50, 0.040; dB = 0.60 - 0.10; dt1 = 0.20
A1 = math.pi * r1 ** 2; emf1 = N1 * A1 * dB / dt1; R1 = 2.0; I1 = emf1 / R1
# Ex 2 rod
v2, B2, L2, R2 = 5.0, 0.50, 0.40, 2.0
emf2 = v2 * B2 * L2; I2 = emf2 / R2; F2 = I2 * L2 * B2; P2 = F2 * v2
# Ex 3 mutual inductance: solenoid with secondary coil wound on it
n3 = 1000 / 0.50; A3 = 2.0e-4; N3 = 20
M3 = MU0 * n3 * N3 * A3; didt3 = 4.0 / 0.010; emf3 = M3 * didt3
# Ex 4 toroid inductance
N4, h4, a4, b4 = 400, 0.020, 0.040, 0.060
L4 = MU0 * N4 ** 2 * h4 * math.log(b4 / a4) / (2 * math.pi)
L4s = MU0 * N4 ** 2 * (h4 * (b4 - a4)) / (2 * math.pi * 0.050)
# Ex 5 energy
L5, I5 = 0.25, 3.0; U5 = 0.5 * L5 * I5 ** 2
B5 = 1.5; u5 = B5 ** 2 / (2 * MU0)

html = f'''<h4>What this chapter is for</h4>
<p>The last chapter showed that a magnetic field pushes on moving charges. This chapter is about the reverse link, discovered by Faraday in 1831: a <b>changing</b> magnetic field produces an electric field, and so drives currents in loops of wire. That single fact runs the electric power grid. Every generator, transformer, induction cooktop, wireless phone charger and guitar pickup depends on it.</p>
<p>We start with Faraday’s law and Lenz’s law, which your course takes as background, and then build the main idea of this chapter: <b>inductance</b>. A changing current in one coil induces an emf in a neighbouring coil (mutual inductance), and in itself (self-inductance). A coil built to have a large self-inductance is called an <b>inductor</b>, and it behaves in a circuit the way mass behaves in mechanics: it resists changes in current. It also stores energy, in its magnetic field.</p>
<p>By the end you should be able to: find the induced emf from a changing flux, and its direction with Lenz’s law; compute motional emf; find mutual and self-inductance for simple coils; use ℰ = −L di/dt with the correct sign in a circuit; and find the energy stored in an inductor and the energy density of a magnetic field.</p>

<h4>1. Faraday’s law (background)</h4>
<p>Recall the magnetic flux through a surface, Φ<sub>B</sub> = ∫ B · dA, or BA cos φ for a flat area in a uniform field. Faraday found that whenever the flux through a loop <b>changes</b>, an emf appears around the loop. For a coil of N identical turns,</p>
<div class="lb-eq">ℰ = −N dΦ<sub>B</sub>/dt</div>
<p>Only the rate of change matters. A huge steady flux induces nothing; a small flux that changes quickly can induce a large emf. And there are three ways to change Φ<sub>B</sub> = BA cos φ: change the field strength B (move a magnet, or change the current in a nearby coil), change the area A (a sliding rod, a collapsing loop), or change the angle φ (spin the loop, as in a generator).</p>
<p>The emf does not need a battery anywhere. It comes from an <b>induced electric field</b> that curls around the region of changing flux, ∮ E · dl = −dΦ<sub>B</sub>/dt. Unlike the electrostatic field of charges, this field forms closed loops, so it can push charge around a circuit forever as long as the flux keeps changing.</p>

<h4>2. Lenz’s law: which way?</h4>
<p>The minus sign in Faraday’s law hides the direction, and the easiest way to get it is <b>Lenz’s law</b>: <i>the induced current flows in the direction that opposes the change in flux that produced it.</i> In practice, ask four questions: which way does the field point through the loop; is the flux growing or shrinking; which way must the induced field point to fight that change; and which way must current circulate to make that field (curl the fingers of your right hand with the current and your thumb gives the field inside the loop).</p>
''' + fig1 + f'''
<p>Lenz’s law is energy conservation in disguise. If the induced current <i>helped</i> the change, it would make the flux change faster, which would make a bigger current, and so on without limit: free energy from nothing. Instead, pushing a magnet toward a coil always meets a repulsion, and the work you do against it is exactly the electrical energy that appears in the circuit.</p>
<div class="lb-ex"><b>Example 1 · A coil in a growing field</b>A flat coil of {N1} turns and radius {r1 * 100:.1f} cm lies with its plane perpendicular to a uniform field. The field rises steadily from 0.10 T to 0.60 T in {dt1:.2f} s. The coil’s resistance is {R1:.1f} Ω. Find the emf and the current.
<p>Area A = πr² = π({r1:.3f})² = {A1:.3e} m². The flux per turn changes by AΔB = ({A1:.3e})(0.50) = {A1 * dB:.3e} Wb. |ℰ| = NΔΦ/Δt = {N1}({A1 * dB:.3e})/{dt1:.2f} = <b>{emf1:.2f} V</b>, and I = ℰ/R = <b>{I1:.3f} A</b>. Its direction (by Lenz) makes a field opposite to the applied one inside the coil.</p></div>

<h4>3. Motional emf</h4>
<p>When a conductor moves through a field, Faraday’s law can be read in a second, very physical way. The free charges in the moving rod are carried along with it, so each one feels the magnetic force qv × B. In a rod of length L moving at speed v perpendicular to its length and to B, that force pushes charge along the rod and acts exactly like a battery of emf</p>
<div class="lb-eq">ℰ = vBL</div>
<p>The same answer comes from the flux: in a time dt the rod sweeps out area L·v dt, so dΦ<sub>B</sub>/dt = BLv. Both pictures agree, as they must.</p>
''' + fig2 + f'''
<div class="lb-ex"><b>Example 2 · The slide-wire generator</b>A rod with L = {L2:.2f} m slides at {v2:.1f} m/s on rails joined by a {R2:.1f} Ω resistor, in a {B2:.2f} T field (Figure 2). Find the emf, the current, the force needed to keep the rod moving at constant speed, and the power you supply.
<p>ℰ = vBL = ({v2:.1f})({B2:.2f})({L2:.2f}) = <b>{emf2:.2f} V</b>; I = ℰ/R = <b>{I2:.2f} A</b>. The magnetic force on the rod is ILB = ({I2:.2f})({L2:.2f})({B2:.2f}) = {F2:.2f} N, opposing the motion, so you must push with <b>{F2:.2f} N</b>. Your power is Fv = <b>{P2:.2f} W</b>, and the resistor dissipates I²R = ({I2:.2f})²({R2:.1f}) = {I2 ** 2 * R2:.2f} W: every joule you put in comes out as heat.</p></div>

<h4>4. Mutual inductance</h4>
<p>Put two coils near each other. A current i₁ in coil 1 makes a field, and some of that field threads coil 2, giving a flux Φ<sub>B2</sub> through each of its N₂ turns. With no iron nearby the flux is simply proportional to the current, so we write</p>
<div class="lb-eq">N₂Φ<sub>B2</sub> = M i₁ &nbsp;&nbsp;⇒&nbsp;&nbsp; ℰ₂ = −M di₁/dt &nbsp;&nbsp;&nbsp;&nbsp; and likewise &nbsp; ℰ₁ = −M di₂/dt</div>
<p>The constant M is the <b>mutual inductance</b>. Its SI unit is the <b>henry</b>: 1 H = 1 Wb/A = 1 V·s/A = 1 Ω·s. A remarkable result (provable from the energy) is that the same M appears both ways: coil 1 affects coil 2 exactly as strongly as coil 2 affects coil 1, however different the coils look.</p>
''' + fig3 + f'''
<p>Mutual inductance is what a transformer uses (Chapter 31) and what lets a phone charge on a pad: a changing current in the pad’s coil induces an emf in a coil inside the phone. It is also a nuisance: a changing current in one circuit can induce unwanted signals in a nearby one, which is why sensitive cables are twisted or shielded.</p>
<div class="lb-ex"><b>Example 3 · A coil wound on a solenoid</b>A long solenoid is 0.50 m long with 1000 turns and cross-section {A3 * 1e4:.1f} cm². A small coil of {N3} turns is wound tightly around its middle. Find M. If the solenoid current falls steadily from 4.0 A to zero in 10 ms, what emf appears in the small coil?
<p>Inside the solenoid B₁ = μ₀n i₁ with n = 1000/0.50 = {n3:.0f} turns/m. Every turn of the small coil catches the flux B₁A, so M = N₂Φ₂/i₁ = μ₀nN₂A = (4π × 10<sup>−7</sup>)({n3:.0f})({N3})({A3:.1e}) = <b>{M3 * 1e6:.2f} μH</b>. Then |ℰ₂| = M|di₁/dt| = ({M3:.3e})(4.0/0.010) = <b>{emf3 * 1e3:.2f} mV</b>.</p></div>

<h4>5. Self-inductance and inductors</h4>
<p>A coil’s field also threads the coil itself. When its own current changes, its own flux changes and an emf appears in the coil, opposing the change. With N turns and flux Φ<sub>B</sub> per turn,</p>
<div class="lb-eq">L = NΦ<sub>B</sub>/i &nbsp;&nbsp;&nbsp;&nbsp; ℰ = −L di/dt</div>
<p>L is the <b>self-inductance</b> (or just inductance), also measured in henries. A device built to have a useful L, usually a coil of wire, perhaps around an iron or ferrite core, is an <b>inductor</b>, drawn as a row of loops. For a long solenoid (or a toroid with a thin core) of N turns, cross-section A and length l, the field is B = μ₀Ni/l, so NΦ<sub>B</sub> = N(μ₀Ni/l)A and</p>
<div class="lb-eq">L = μ₀N²A/l</div>
<p>Note the N²: doubling the turns doubles both the field and the number of turns it threads. An iron core multiplies L by a large factor, because the iron’s own magnetisation adds to the field.</p>
<p><b>Signs in a circuit.</b> Walk through an inductor in the direction of the current. The potential drops by L di/dt. If the current is steady, there is no drop at all, so an ideal inductor carrying a steady current is just a wire. If the current is growing, the inductor opposes it like an extra resistance; if the current is falling, the inductor tries to keep it going, acting briefly like a battery. This is why inductors smooth out sudden changes, and why breaking the circuit of a large inductor suddenly can make a spark: di/dt is huge, so the voltage is huge.</p>
''' + fig4 + f'''
<p>The analogy with mechanics is worth remembering: <b>L is to current what mass is to velocity</b>. A mass does not resist motion, only changes in motion (F = m dv/dt); an inductor does not resist current, only changes in current (ℰ = L di/dt). The next chapter uses this analogy to understand L-C circuits as electrical springs and masses.</p>
<div class="lb-ex"><b>Example 4 · A toroid</b>A toroid has {N4} turns on a core of rectangular cross-section, height {h4 * 100:.1f} cm, inner radius {a4 * 100:.1f} cm and outer radius {b4 * 100:.1f} cm. Find L.
<p>Inside a toroid B = μ₀Ni/2πr, which varies across the core. Adding up the flux through a strip of width dr: Φ<sub>B</sub> = ∫ (μ₀Ni/2πr) h dr = (μ₀Nih/2π) ln(b/a). So L = NΦ<sub>B</sub>/i = μ₀N²h ln(b/a)/2π = (4π × 10<sup>−7</sup>)({N4}²)({h4:.3f}) ln({b4 / a4:.2f})/2π = <b>{L4 * 1e3:.3f} mH</b>. The thin-core formula μ₀N²A/l with A = h(b − a) and l = 2π(5.0 cm) gives {L4s * 1e3:.3f} mH, only about 1% off: a good check.</p></div>

<h4>6. Energy stored in an inductor</h4>
<p>To build up a current in an inductor you must push against its emf. When the current is i and rising at di/dt, the source delivers power P = Li di/dt into the inductor. Adding this up as the current grows from 0 to I,</p>
<div class="lb-eq">U = ∫₀<sup>I</sup> L i di = ½LI²</div>
<p>This energy is not lost; it is stored, and it comes back when the current falls. Compare U = ½mv² for kinetic energy and U = ½CV² for a capacitor. Where is the energy kept? In the <b>magnetic field</b>. For a long solenoid, U = ½(μ₀N²A/l)I² and B = μ₀NI/l combine into U = (B²/2μ₀)(Al), and Al is the volume of the field region. So the magnetic field stores energy with density</p>
<div class="lb-eq">u = B²/2μ₀</div>
<p>alongside the electric energy density u = ½ε₀E². Both apply to any field, anywhere, including empty space, which will matter when we meet electromagnetic waves.</p>
<div class="lb-ex"><b>Example 5 · Energy in a field</b>(a) How much energy does a {L5:.2f} H inductor store when it carries {I5:.1f} A? (b) What is the energy density in a 1.5 T MRI magnet?
<p>(a) U = ½LI² = ½({L5:.2f})({I5:.1f})² = <b>{U5:.3f} J</b>. (b) u = B²/2μ₀ = (1.5)²/[2(4π × 10<sup>−7</sup>)] = <b>{u5 / 1e5:.2f} × 10<sup>5</sup> J/m³</b>. A cubic metre of that field holds nearly a megajoule, which is why shutting down a large magnet is done slowly and carefully.</p></div>

<h4>Common mistakes</h4>
<ul>
<li><b>Expecting an emf from a steady current or field.</b> Only <i>changes</i> induce anything. A coil sitting next to a strong steady magnet has no induced current.</li>
<li><b>Getting Lenz backwards.</b> The induced field opposes the <i>change</i>. A shrinking flux gives an induced field in the <i>same</i> direction as the original.</li>
<li><b>Writing L = μ₀NA/l.</b> It is N², and A must be in m² (1 cm² = 10<sup>−4</sup> m²).</li>
<li><b>Treating an inductor like a resistor.</b> With a steady current an ideal inductor has no voltage across it. Its voltage depends on di/dt, not on i.</li>
<li><b>Mixing the angle in the flux.</b> φ is measured between B and the normal to the loop, so a loop whose plane is parallel to the field has zero flux.</li>
</ul>

<h4>Check yourself</h4>
<ul>
<li>A magnet’s north pole is pulled <i>away</i> from a loop, along its axis. Seen from the magnet’s side, which way does the induced current flow? (Clockwise: the loop tries to attract the departing north pole.)</li>
<li>How does the emf of a slide-wire generator change if the speed and the field both double?</li>
<li>Two coils have M = 5 mH. If the current in one changes at 200 A/s, what emf appears in the other?</li>
<li>A solenoid’s turns are doubled while its length and area are unchanged. By what factor do L and the stored energy (at the same current) change?</li>
<li>Why does opening a switch in a circuit with a large inductor cause a spark, while closing it does not?</li>
</ul>

<h4>Summary</h4>
<ul>
<li>Faraday: ℰ = −N dΦ<sub>B</sub>/dt; the flux can change through B, A or the angle. Lenz: the induced current opposes the change in flux. Motional emf: ℰ = vBL.</li>
<li>Mutual inductance: N₂Φ<sub>B2</sub> = Mi₁, ℰ₂ = −M di₁/dt, the same M both ways. 1 H = 1 Wb/A = 1 V·s/A.</li>
<li>Self-inductance: L = NΦ<sub>B</sub>/i, ℰ = −L di/dt. Long solenoid or toroid: L = μ₀N²A/l.</li>
<li>An inductor resists changes in current, like mass resists changes in velocity. With steady current it is a plain wire.</li>
<li>Stored energy U = ½LI², held in the field with density u = B²/2μ₀.</li>
</ul>
'''
html = html.replace('Φ<sub>B2</sub>', 'Φ<sub>B2</sub>')
open('induct.html', 'w', encoding='utf-8').write(html)
import re
print('induct.html', len(re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', html, flags=re.S).split()), 'words (rough)')
