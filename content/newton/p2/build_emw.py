# builds emw.html: full chapter notes for Newton Physics 2, Ch 32.1-32.3 (Maxwell's equations, plane waves and the speed of light, sinusoidal waves). Run from this folder.
from figs import *
import math

c = 2.998e8
eps0 = 8.854e-12; mu0 = 4 * math.pi * 1e-7

# ---------- Figure 1: spectrum ----------
b = t(20, 26, 'The electromagnetic spectrum', 'ti')
bands = [('radio', 0, 100), ('microwave', 100, 200), ('infrared', 200, 305.2), ('', 305.2, 313.3), ('UV', 313.3, 366.7), ('X-rays', 366.7, 466.7), ('gamma rays', 466.7, 680)]
for i, (lab, x0, x1) in enumerate(bands):
    b += rect(30 + x0, 60, x1 - x0, 40, 'fl' if i % 2 == 0 else 'fl2', 0)
    if lab:
        b += t(30 + (x0 + x1) / 2, 85, lab, 'sm', 'middle')
# visible rainbow
cols = ['#ef4444', '#f97316', '#eab308', '#22c55e', '#3b82f6', '#6366f1', '#a855f7']
for i, col in enumerate(cols):
    b += '<rect x="%.1f" y="60" width="1.16" height="40" style="fill:%s"/>' % (335.2 + i * 1.157, col)
b += line(339.2, 104, 339.2, 128, 'ax') + line(300, 128, 560, 128, 'ax') + line(300, 128, 300, 138, 'ax') + line(560, 128, 560, 138, 'ax')
for i, col in enumerate(cols):
    b += '<rect x="%.1f" y="140" width="37.1" height="26" style="fill:%s"/>' % (300 + i * 37.14, col)
b += t(300, 182, '700 nm', 'sm') + t(560, 182, '400 nm', 'sm', 'end') + t(430, 198, 'visible light', 'sm', 'middle')
# wavelength scale
ticks = [(30, '10³ m'), (130, '1 m'), (230, '1 mm'), (330, '1 μm'), (430, '1 nm'), (530, '1 pm'), (630, '10⁻¹⁵ m')]
b += line(30, 236, 710, 236, 'ax')
for x, lab in ticks:
    b += line(x, 232, x, 240, 'ax') + t(x, 254, lab, 'sm', 'middle')
b += t(30, 274, 'wavelength gets shorter, frequency and photon energy higher  →', 'sm')
fig1 = fig(4, svg(740, 286, 'The electromagnetic spectrum from radio waves to gamma rays, with the narrow visible band expanded', b),
           'All of these are the same kind of wave, travelling at the same speed c in vacuum; they differ only in wavelength (and so frequency, f = c/λ). The band our eyes detect, about 400 to 700 nm, is a tiny slice. The boundaries between named regions are not sharp.')

# ---------- Figure 2: 3D sinusoidal wave ----------
b = t(20, 26, 'A sinusoidal electromagnetic wave travelling in the +x direction', 'ti')
ox, oy = 150, 170
L = 560
# oblique projection: x right, y up, z toward viewer drawn down-left
def P(x, y, z):
    return (ox + x - 0.55 * z, oy - y + 0.35 * z)
b += line(*P(0, 0, 0), *P(L + 20, 0, 0), 'ax') + t(*P(L + 26, 0, 0), 'x')
b += line(*P(0, -100, 0), *P(0, 100, 0), 'ax') + t(P(0, 104, 0)[0] + 4, P(0, 104, 0)[1], 'y (E)', 'sm')
b += line(*P(0, 0, -100), *P(0, 0, 130), 'ax') + t(P(0, 0, 136)[0] - 6, P(0, 0, 136)[1] + 8, 'z (B)', 'sm', 'end')
lam = 280
Ept = [P(x, 80 * math.sin(2 * math.pi * x / lam), 0) for x in range(0, L + 1, 4)]
Bpt = [P(x, 0, 80 * math.sin(2 * math.pi * x / lam)) for x in range(0, L + 1, 4)]
b += poly(Ept, 'c2') + poly(Bpt, 'c1')
for x in range(14, L, 28):
    e = 80 * math.sin(2 * math.pi * x / lam)
    b += line(*P(x, 0, 0), *P(x, e, 0), 'c2')
    b += line(*P(x, 0, 0), *P(x, 0, e), 'gr')
b += t(*P(lam / 4 - 6, 92, 0), 'E', 'ti') + t(P(lam / 4, 0, 96)[0] - 14, P(lam / 4, 0, 96)[1] + 14, 'B', 'ti')
b += line(*P(lam / 4, 108, 0), *P(lam / 4 + lam, 108, 0), 'ax') + t(*P(lam / 4 + lam / 2, 114, 0), 'λ', 'ti')
b += arrow(*P(L - 60, -112, 0), *P(L + 10, -112, 0), 'arr', 'arrh', 8) + t(*P(L - 74, -108, 0), 'c', 'ti')
fig2 = fig(3, svg(760, 300, 'A three-dimensional sketch of an electromagnetic wave, with the electric field oscillating along y and the magnetic field along z, in step, travelling along x', b),
           'In a sinusoidal plane wave, E and B oscillate in step (both peak at the same place and time), at right angles to each other and to the direction of travel. The wave is <i>transverse</i>. At every point E = cB, and the direction of travel is the direction of E × B.')

# ---------- Figure 3: wave front and directions ----------
b = t(20, 26, 'A plane wave front and the right-hand rule E × B', 'ti')
b += polygon([(300, 70), (360, 40), (360, 210), (300, 240)], 'fl') + poly([(300, 70), (360, 40), (360, 210), (300, 240), (300, 70)], 'c1')
b += t(330, 262, 'wave front, moving right at c', 'sm', 'middle')
b += t(440, 120, 'ahead:', 'sm', 'middle') + t(440, 136, 'E = B = 0', 'sm', 'middle')
b += t(60, 60, 'behind the front: uniform E and B', 'sm')
b += arrow(150, 170, 150, 90, 'c2', '#f59e0b', 9) + t(158, 100, 'E', 'ti')
b += arrow(150, 170, 106, 196, 'c1', '#2dd4bf', 9) + t(96, 210, 'B', 'ti')
b += arrow(150, 170, 250, 170, 'arr', 'arrh', 9) + t(170, 190, 'v (along E × B)', 'sm')
b += t(530, 70, 'Fingers along E, curl toward B:', 'sm') + t(530, 86, 'thumb gives the direction of travel.', 'sm')
b += t(530, 118, 'Faraday’s law across the front:  E = cB', 'sm')
b += t(530, 136, 'Ampère’s law across the front:  B = ε₀μ₀cE', 'sm')
b += t(530, 158, 'Together:  c = 1/√(ε₀μ₀)', 'ti')
b += t(530, 184, 'Both fields lie in the plane of the front:', 'sm') + t(530, 200, 'no component along the direction of travel.', 'sm')
fig3 = fig(2, svg(800, 276, 'A planar wave front moving to the right; behind it E points up and B out of the page, and the velocity is along E cross B', b),
           'The simplest electromagnetic wave: a flat front behind which E and B are uniform and ahead of which both are zero. Applying Faraday’s law and the Ampère–Maxwell law to small rectangles straddling the moving front fixes the speed: the front can only move at c = 1/√(ε₀μ₀), with E = cB.')

# ---------- Figure 4: antenna ----------
b = t(20, 26, 'How waves are made: charges oscillating in an antenna', 'ti')
b += rect(120, 70, 8, 70, 'body', 1) + rect(120, 150, 8, 70, 'body', 1) + acsrc(124, 145, 10)
b += t(100, 90, '+', 'ti', 'middle') + t(100, 210, '−', 'ti', 'middle')
for k, r in enumerate((60, 110, 160, 210, 260)):
    op = 1 - k * 0.15
    b += '<path class="%s" d="M %.1f %.1f A %.1f %.1f 0 0 1 %.1f %.1f" style="opacity:%.2f"/>' % ('c2' if k % 2 == 0 else 'c1', 124 + math.sqrt(r * r - min(r * 0.866, 104) ** 2), 145 - min(r * 0.866, 104), r, r, 124 + math.sqrt(r * r - min(r * 0.866, 104) ** 2), 145 + min(r * 0.866, 104), op)
b += arrow(430, 145, 520, 145, 'arr', 'arrh', 8) + t(530, 149, 'energy flows outward', 'sm')
b += t(440, 70, 'Accelerated charges radiate.', 'sm') + t(440, 86, 'A charge oscillating at f sends out', 'sm') + t(440, 102, 'waves of the same frequency.', 'sm')
b += t(440, 196, 'Far away, the curved fronts are', 'sm') + t(440, 212, 'nearly flat: a plane wave.', 'sm')
b += t(440, 238, 'An antenna of the same length', 'sm') + t(440, 254, 'receives the wave best.', 'sm')
fig4 = fig(1, svg(720, 276, 'A dipole antenna driven by an alternating source, sending out expanding wave fronts', b),
           'An oscillating source drives charge up and down a dipole antenna. The changing electric field makes a changing magnetic field, which makes a changing electric field, and the disturbance spreads outward at c. A receiving antenna works in reverse: the wave’s electric field pushes charges along it.')

# ---------- numbers ----------
c1 = 1 / math.sqrt(eps0 * mu0)
f2 = 98.1e6; lam2 = c / f2
f2b = 2.45e9; lam2b = c / f2b
E3 = 375.0; B3 = E3 / c
lam4 = 500e-9; k4 = 2 * math.pi / lam4; f4 = c / lam4; w4 = 2 * math.pi * f4; Bm4 = 0.050 / c

html = f'''<h4>What this chapter is for</h4>
<p>The chapters on electricity and magnetism have shown that a changing magnetic field makes an electric field (Faraday). In the 1860s James Clerk Maxwell added the missing half: a changing <i>electric</i> field makes a magnetic field. With both effects in hand, the fields can keep each other going in empty space with no charges or currents at all: a disturbance in one makes the other, which remakes the first, and the pattern travels. Maxwell calculated the speed of such a wave from two constants measured in laboratory experiments with charges and currents, and found it equal to the measured speed of light. Light, he concluded, is an electromagnetic wave. So are radio, microwaves, X-rays and the rest of the spectrum.</p>
<p>By the end you should be able to: state Maxwell’s four equations in words and what each one says; explain how an electromagnetic wave is produced; show how the speed c = 1/√(ε₀μ₀) arises; use E = cB and the direction E × B; and write and interpret the equations of a sinusoidal plane wave, finding its wavelength, frequency, wave number and amplitudes.</p>

<h4>1. Maxwell’s equations</h4>
<p>All of classical electromagnetism can be summed up in four equations. You have met each of them:</p>
<ul>
<li><b>Gauss’s law for E:</b> ∮ E · dA = Q<sub>encl</sub>/ε₀. Electric field lines start on positive charges and end on negative ones.</li>
<li><b>Gauss’s law for B:</b> ∮ B · dA = 0. There are no magnetic charges; field lines close on themselves.</li>
<li><b>Ampère’s law with Maxwell’s term:</b> ∮ B · dl = μ₀(i<sub>C</sub> + ε₀ dΦ<sub>E</sub>/dt). Currents, <i>and changing electric fluxes</i>, make magnetic fields.</li>
<li><b>Faraday’s law:</b> ∮ E · dl = −dΦ<sub>B</sub>/dt. Changing magnetic fluxes make electric fields.</li>
</ul>
<p>Maxwell’s contribution was the term ε₀ dΦ<sub>E</sub>/dt, called the <b>displacement current</b>. He needed it to make Ampère’s law consistent. Think of a capacitor being charged: current flows in the wires, but none crosses the gap between the plates, yet a magnetic field is measured around the gap just as around the wire. In the gap the electric flux is growing, and ε₀ dΦ<sub>E</sub>/dt equals exactly the current in the wire. With this term the equations become symmetric: each field’s change creates the other.</p>
<p>Together with the force law F = q(E + v × B), Maxwell’s equations describe every electric and magnetic phenomenon outside the atomic scale: circuits, motors, generators, antennas and optics.</p>

<h4>2. How electromagnetic waves are produced</h4>
<p>A charge at rest makes only an electric field; a charge moving steadily makes a magnetic field too. But a charge that <b>accelerates</b> sends out a disturbance in both fields that travels away from it and carries energy: it <b>radiates</b>. The simplest practical source is an antenna: two conducting rods fed by an alternating source, so that charge surges up and down at the source frequency. The fields near the antenna change in step with the charges, and the changes spread outward as a wave of the same frequency. Far from the antenna the curved wave fronts are nearly flat, and the wave is a <b>plane wave</b>.</p>
''' + fig4 + f'''
<p>Atoms and molecules radiate in the same way, but on a tiny scale: electrons in them change energy states and emit light (Chapter 39), and hot objects radiate because of the random accelerations of their charges.</p>

<h4>3. Plane waves and the speed of light</h4>
<p>Picture the simplest possible wave: a flat <b>wave front</b> moving in the +x direction. Behind it the fields are uniform, E along y and B along z; ahead of it both are zero. Can Maxwell’s equations allow this? Gauss’s laws are satisfied as long as neither field has a component along x, so the wave must be <b>transverse</b>. Now apply Faraday’s law to a thin rectangle in the x–y plane that the front is crossing: the magnetic flux through it grows at the rate B·(cΔt)·a, and the line integral of E around it is Ea, which gives</p>
<div class="lb-eq">E = cB</div>
<p>Applying the Ampère–Maxwell law (with no current) to a rectangle in the x–z plane gives, in the same way, B = ε₀μ₀cE. Both can be true only if</p>
<div class="lb-eq">c = 1/√(ε₀μ₀) = 3.00 × 10<sup>8</sup> m/s</div>
<p>This is the heart of the chapter. The speed of the wave is not a free choice: it is fixed by the constants of electricity and magnetism, and the same for every wavelength and every observer. (That last fact led Einstein to special relativity, Chapter 37.) The directions follow a simple rule: the wave travels in the direction of <b>E × B</b>. Curl the fingers of your right hand from E to B, and your thumb points along the motion.</p>
''' + fig3 + f'''
<div class="lb-ex"><b>Example 1 · The speed of light from two constants</b>Compute 1/√(ε₀μ₀) using ε₀ = 8.854 × 10<sup>−12</sup> C²/(N·m²) and μ₀ = 4π × 10<sup>−7</sup> T·m/A.
<p>ε₀μ₀ = (8.854 × 10<sup>−12</sup>)(1.2566 × 10<sup>−6</sup>) = {eps0 * mu0:.4e} s²/m², so c = <b>{c1:.4e} m/s</b>. This is the measured speed of light. (Since 1983, c has been fixed by definition at exactly 299 792 458 m/s, and the metre is defined from it.)</p></div>
<p>Starting from Maxwell’s equations one can also derive a <b>wave equation</b> for each field, ∂²E<sub>y</sub>/∂x² = ε₀μ₀ ∂²E<sub>y</sub>/∂t², of exactly the form you met for waves on a string, with wave speed 1/√(ε₀μ₀). Any shape of disturbance travels at c.</p>

<h4>4. Sinusoidal electromagnetic waves</h4>
<p>The waves sent out by an antenna driven at one frequency, or by a laser, are sinusoidal. For a wave travelling in the +x direction, with E along y and B along z,</p>
<div class="lb-eq">E<sub>y</sub>(x, t) = E<sub>max</sub> cos(kx − ωt) &nbsp;&nbsp;&nbsp;&nbsp; B<sub>z</sub>(x, t) = B<sub>max</sub> cos(kx − ωt)<br>k = 2π/λ, &nbsp; ω = 2πf, &nbsp; c = ω/k = fλ, &nbsp; E<sub>max</sub> = cB<sub>max</sub></div>
<p>The fields are <b>in phase</b>: they reach their peaks and their zeros at the same points at the same time. For a wave going in the −x direction, the argument becomes kx + ωt, and one of the fields changes sign so that E × B still points along the direction of travel.</p>
''' + fig2 + f'''
<p>Notice how unequal the two amplitudes look in SI units: B<sub>max</sub> = E<sub>max</sub>/c is a very small number. That does not mean the magnetic part is unimportant. We will see when we study energy that the electric and magnetic fields carry exactly equal shares of the wave’s energy.</p>
<p>All the waves in Figure 4 obey the same equations. Their wavelengths range from kilometres (long-wave radio) to less than the size of a nucleus (gamma rays). The relation c = fλ means that once you know one of f or λ, you know the other.</p>
''' + fig1 + f'''
<div class="lb-ex"><b>Example 2 · Radio and microwaves</b>Find the wavelength of an FM station at {f2 / 1e6:.1f} MHz and of a microwave oven’s {f2b / 1e9:.2f} GHz radiation.
<p>λ = c/f = (3.00 × 10<sup>8</sup>)/({f2:.3e}) = <b>{lam2:.2f} m</b>, about the length of a small car. A car’s rod antenna is often a quarter of this, near 0.75 m. For the oven, λ = <b>{lam2b * 100:.1f} cm</b>: the hot and cold spots in an oven without a turntable are about half that apart.</p></div>
<div class="lb-ex"><b>Example 3 · Field amplitudes</b>A wave has electric field amplitude {E3:.0f} V/m. Find the magnetic field amplitude.
<p>B<sub>max</sub> = E<sub>max</sub>/c = {E3:.0f}/(3.00 × 10<sup>8</sup>) = <b>{B3 * 1e6:.2f} μT</b>, a few per cent of the Earth’s field even though this electric field is large.</p></div>
<div class="lb-ex"><b>Example 4 · Writing the wave</b>Green light of wavelength {lam4 * 1e9:.0f} nm travels in the −z direction in vacuum, with E along x and amplitude 0.050 V/m. Find k, f and ω, write E and B, and give the direction of B.
<p>k = 2π/λ = <b>{k4:.3e} rad/m</b>; f = c/λ = <b>{f4:.2e} Hz</b>; ω = 2πf = <b>{w4:.2e} rad/s</b>. B<sub>max</sub> = 0.050/c = {Bm4:.2e} T. With travel along −z: E = x̂ (0.050 V/m) cos(kz + ωt). The direction of travel −ẑ must equal the direction of E × B, and x̂ × (−ŷ) = −ẑ, so B points along −y when E points along +x: B = −ŷ ({Bm4:.2e} T) cos(kz + ωt).</p></div>
<div class="lb-ex"><b>Example 5 · Which way is it going?</b>At some point and instant, E points north and B points up (toward the sky). In which direction is the wave travelling?
<p>Travel direction = E × B = north × up. With east, north, up as a right-handed set (x, y, z), north × up = ŷ × ẑ = x̂: the wave travels <b>east</b>.</p></div>

<h4>5. Electromagnetic waves in matter</h4>
<p>In a transparent material such as glass or water, ε₀ and μ₀ are replaced by the material’s permittivity ε = Kε₀ and permeability μ = K<sub>m</sub>μ₀, and the speed becomes v = 1/√(εμ) = c/√(KK<sub>m</sub>). For most transparent materials K<sub>m</sub> ≈ 1, so v ≈ c/√K. The ratio n = c/v is the <b>index of refraction</b>, which controls how light bends when it enters the material: the topic of the next chapter. (The value of K to use is the one at optical frequencies, which can differ greatly from the static dielectric constant: for water it is about 1.8, not 80.)</p>

<h4>Common mistakes</h4>
<ul>
<li><b>Drawing E and B out of phase</b>, as if they traded energy like a spring. In a travelling wave they peak together.</li>
<li><b>Getting the direction of B wrong.</b> Always check that E × B points along the direction of travel.</li>
<li><b>Using E = B/c.</b> It is E = cB; E in V/m is c times B in teslas.</li>
<li><b>Thinking different colours or frequencies travel at different speeds in vacuum.</b> All travel at c; only in matter does the speed depend on frequency.</li>
<li><b>Mixing f and ω, or λ and k.</b> k = 2π/λ and ω = 2πf; c = fλ = ω/k.</li>
</ul>

<h4>Check yourself</h4>
<ul>
<li>Which of Maxwell’s equations says that a changing magnetic field produces an electric field? Which says the reverse?</li>
<li>Why must an electromagnetic wave in vacuum be transverse?</li>
<li>A wave’s E points along +z and it travels along +y. Which way does B point? (+x.)</li>
<li>What is the wavelength of a 60 Hz wave from power lines? (5000 km.)</li>
<li>If ε₀ were larger, would light be faster or slower?</li>
</ul>

<h4>Summary</h4>
<ul>
<li>Maxwell’s equations: Gauss for E and for B, Ampère with the displacement current ε₀ dΦ<sub>E</sub>/dt, and Faraday. A changing field of either kind produces the other.</li>
<li>Accelerated charges radiate; an oscillating antenna sends out waves at its own frequency.</li>
<li>In vacuum: transverse waves with E ⊥ B ⊥ direction of travel; E = cB; travel along E × B; c = 1/√(ε₀μ₀) = 3.00 × 10<sup>8</sup> m/s for all wavelengths.</li>
<li>Sinusoidal wave: E = E<sub>max</sub> cos(kx − ωt), B in phase, k = 2π/λ, ω = 2πf, c = fλ = ω/k.</li>
<li>In matter, v = 1/√(εμ) = c/n.</li>
</ul>
'''
open('emw.html', 'w', encoding='utf-8').write(html)
import re
print('emw.html', len(re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', html, flags=re.S).split()), 'words (rough)')
