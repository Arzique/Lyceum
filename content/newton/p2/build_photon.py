# builds photon.html: full chapter notes for Newton Physics 2, Ch 38 (photoelectric effect, X-ray production, Compton scattering, pair production, wave-particle duality and uncertainty). Run from this folder.
from figs import *
import math, random

h = 6.626e-34; c = 2.998e8; e = 1.602e-19; me = 9.109e-31; hbar = h / (2 * math.pi)
hc_eVnm = 1239.8

# ---------- Figure 1: photoelectric apparatus ----------
b = t(20, 26, 'Photoelectric effect: light knocks electrons out of a metal', 'ti')
b += '<ellipse class="body" cx="260" cy="140" rx="200" ry="80"/>'
b += rect(110, 90, 14, 100, 'fl2', 2) + t(117, 208, 'cathode', 'sm', 'middle') + rect(396, 90, 14, 100, 'fl', 2) + t(403, 208, 'anode', 'sm', 'middle')
for k in range(3):
    b += arrow(30 + k * 12, 60 + k * 8, 104, 110 + k * 22, 'c2', '#f59e0b', 7)
b += t(20, 52, 'light, frequency f', 'sm')
for k, y in enumerate((112, 140, 166)):
    b += circle(150 + k * 50, y, 4, 'dt') + arrow(156 + k * 50, y, 196 + k * 50, y, 'c1', '#2dd4bf', 6)
b += t(250, 96, 'photoelectrons', 'sm', 'middle')
b += wire((117, 190), (117, 260), (240, 260)) + '<circle class="ax" cx="260" cy="260" r="12"/>' + t(260, 264, 'A', 'sm', 'middle') + wire((272, 260), (330, 260)) + batv(340, 260, 260) if False else ''
b += wire((117, 190), (117, 260), (230, 260)) + '<circle class="ax" cx="246" cy="260" r="14"/>' + t(246, 264, 'A', 'sm', 'middle') + wire((260, 260), (300, 260))
b += line(300, 248, 300, 272, 'c2') + line(308, 254, 308, 266, 'c2') + wire((308, 260), (403, 260), (403, 190))
b += t(304, 288, 'adjustable voltage', 'sm', 'middle')
b += t(490, 80, 'Make the anode negative and raise', 'sm') + t(490, 96, 'the voltage until the current just', 'sm') + t(490, 112, 'stops: the stopping potential V₀.', 'sm')
b += t(490, 140, 'eV₀ = K_max = hf − φ', 'ti')
b += t(490, 166, 'Brighter light: more electrons,', 'sm') + t(490, 182, 'same K_max.', 'sm')
b += t(490, 206, 'Below the threshold frequency:', 'sm') + t(490, 222, 'no electrons at all, however bright.', 'sm')
fig1 = fig(1, svg(740, 300, 'An evacuated tube with a metal cathode lit by light, emitting electrons toward an anode, in a circuit with an ammeter and adjustable voltage', b),
           'The photoelectric effect. Light shining on a clean metal surface ejects electrons. Their largest kinetic energy is found by the reverse voltage needed to stop them. The results depend on the light’s frequency, not its brightness, in a way the wave theory cannot explain.')
fig1 = fig1.replace('K_max', 'K<tspan baseline-shift="sub" font-size="8">max</tspan>')

# ---------- Figure 2: V0 vs f ----------
b = t(20, 26, 'Stopping potential against frequency', 'ti')
ox, oy, w, hh = 70, 50, 560, 190
b += line(ox, oy + hh - 50, ox + w, oy + hh - 50, 'ax') + line(ox, oy, ox, oy + hh, 'ax') + t(ox + w, oy + hh - 34, 'f', 'ti', 'end') + t(ox + 6, oy + 6, 'V₀', 'ti')
y0 = oy + hh - 50
for (f0, cls, lab) in ((150, 'c1', 'metal 1'), (260, 'c2', 'metal 2')):
    b += line(ox + f0, y0, ox + w - 20, y0 - (w - 20 - f0) * 0.28, cls)
    b += line(ox, y0 + f0 * 0.28, ox + f0, y0, cls, '4 4')
    b += circle(ox + f0, y0, 3.5, 'dt2') + t(ox + f0, y0 + 16, 'f₀ (%s)' % lab, 'sm', 'middle')
b += t(ox + 10, y0 + 150 * 0.28 + 4, '−φ₁/e', 'sm') + t(ox + 10, y0 + 260 * 0.28 + 4, '−φ₂/e', 'sm')
b += t(ox + 330, y0 + 30, 'parallel lines: the slope h/e', 'sm') + t(ox + 330, y0 + 46, 'is the same for every metal', 'sm')
b += t(ox + 330, y0 + 68, 'V₀ = (h/e) f − φ/e', 'ti')
fig2 = fig(2, svg(720, 272, 'Graph of stopping potential against light frequency for two metals: parallel straight lines starting at different threshold frequencies', b),
           'Millikan’s test of Einstein’s equation. For each metal the stopping potential rises in a straight line with frequency, starting at the threshold f₀ = φ/h. The slope h/e is the same for every metal, and gives Planck’s constant.')

# ---------- Figure 3: X-ray spectrum ----------
b = t(20, 26, 'X-ray spectrum from a tube', 'ti')
ox, oy, w, hh = 70, 50, 560, 190
b += axes(ox, oy, w, hh, 'λ', 'intensity')
lmin = 0.12
def brem(l):
    if l <= lmin:
        return 0
    x = l / lmin
    return 1.6 * (x - 1) / x ** 3
X = lambda l: ox + l / 0.6 * w
Yv = lambda v: oy + hh - v * 150
b += curve(brem, 0.0, 0.6, X, Yv, 200, 'c1')
for lp, hp in ((0.30, 0.95), (0.34, 0.6)):
    b += poly([(X(lp - 0.006), Yv(brem(lp - 0.006))), (X(lp), Yv(hp)), (X(lp + 0.006), Yv(brem(lp + 0.006)))], 'c2')
b += line(X(lmin), oy + hh, X(lmin), oy + hh - 20, 'c3') + t(X(lmin), oy + hh + 16, 'λ_min = hc/eV_AC', 'sm', 'middle')
b += t(X(0.32), Yv(1.0) - 6, 'characteristic lines (depend on target)', 'sm', 'middle')
b += t(X(0.45), Yv(0.35), 'continuous (bremsstrahlung)', 'sm')
fig3 = fig(3, svg(720, 270, 'An X-ray spectrum: a smooth continuous curve starting at a sharp minimum wavelength, with two narrow peaks', b),
           'Electrons accelerated through V<sub>AC</sub> slam into a metal target. Braking radiation gives a smooth spectrum that stops sharply at λ<sub>min</sub>, where one electron gives all its energy eV<sub>AC</sub> to one photon. The sharp peaks come from electrons dropping into inner shells of the target atoms (Chapter 41).')
fig3 = fig3.replace('λ_min', 'λ<tspan baseline-shift="sub" font-size="8">min</tspan>').replace('eV_AC', 'eV<tspan baseline-shift="sub" font-size="8">AC</tspan>')

# ---------- Figure 4: Compton ----------
b = t(20, 26, 'Compton scattering: a photon bounces off an electron', 'ti')
b += arrow(40, 140, 250, 140, 'c2', '#f59e0b', 8) + t(140, 128, 'photon λ, p = h/λ', 'sm', 'middle')
b += circle(262, 140, 8, 'dt') + t(262, 168, 'electron at rest', 'sm', 'middle')
ph = math.radians(55)
b += arrow(272, 136, 272 + 140 * math.cos(ph), 136 - 140 * math.sin(ph), 'c2', '#f59e0b', 8) + t(272 + 140 * math.cos(ph) + 8, 136 - 140 * math.sin(ph) + 6, 'scattered photon λ′ > λ', 'sm')
th = math.radians(-35)
b += arrow(272, 144, 272 + 170 * math.cos(th), 144 - 170 * math.sin(th), 'c1', '#2dd4bf', 8) + t(272 + 170 * math.cos(th) + 6, 144 - 170 * math.sin(th) + 4, 'recoiling electron', 'sm')
b += line(272, 140, 420, 140, 'ax', '4 4')
b += '<path class="c3" d="M 330 140 A 58 58 0 0 0 %.1f %.1f"/>' % (272 + 58 * math.cos(ph), 140 - 58 * math.sin(ph)) + t(334, 118, 'φ', 'ti')
b += t(470, 70, 'λ′ − λ = (h/mc)(1 − cos φ)', 'ti') + t(470, 92, 'h/mc = 2.426 pm (Compton wavelength)', 'sm')
b += t(470, 118, 'Energy and momentum are both', 'sm') + t(470, 134, 'conserved, as in a collision of', 'sm') + t(470, 150, 'two billiard balls.', 'sm')
b = b.replace('</text>', '</text>', 1)
i = b.index('</text>') + 7
b = b[:i] + '<g transform="translate(0,36)">' + b[i:] + '</g>'
fig4 = fig(4, svg(760, 300, 'A photon striking a stationary electron and scattering at angle phi with longer wavelength, while the electron recoils', b),
           'Compton scattering. An X-ray photon collides with an electron, giving it some energy and momentum. The scattered photon has less energy, so a longer wavelength, and the shift depends only on the scattering angle. A wave picture predicts no such shift.')

# ---------- Figure 5: photons building a pattern ----------
b = t(20, 26, 'Photons one at a time through two slits', 'ti')
random.seed(7)
def sample():
    while True:
        x = random.uniform(-1, 1)
        p = math.cos(6 * math.pi * x / 2) ** 2 * (math.sin(2.5 * x) / (2.5 * x) if abs(x) > 1e-6 else 1) ** 2
        if random.random() < p:
            return x
for k, (N, ox) in enumerate(((25, 30), (200, 270), (1200, 510))):
    b += rect(ox, 50, 220, 170, 'body', 4)
    for i in range(N):
        x = sample(); y = random.uniform(0.05, 0.95)
        b += '<circle cx="%.0f" cy="%.0f" r="%.1f" fill="#2dd4bf"/>' % (ox + 110 + x * 105, 50 + y * 170, 1.6 if N < 1000 else 1.0)
    b += t(ox + 110, 240, '%d photons' % N, 'sm', 'middle')
b += t(30, 268, 'Each photon lands at one spot, at random; the pattern of many photons follows the wave intensity.', 'sm')
fig5 = fig(5, svg(760, 280, 'Three screens showing individual photon hits: random at first, then gradually forming two-slit interference fringes', b),
           'With very dim light, a double-slit pattern builds up one photon at a time. No single landing spot can be predicted, but the probability of landing in a region is proportional to the intensity |E|² of the wave. This is wave–particle duality in one picture.')

# ---------- numbers ----------
E1 = hc_eVnm / 500; p1 = h / 500e-9
phi2 = 2.3; E2 = hc_eVnm / 400; K2 = E2 - phi2; l0_2 = hc_eVnm / phi2; vmax2 = math.sqrt(2 * K2 * e / me)
V3 = 25e3; lmin3 = h * c / (e * V3)
dl4 = h / (me * c); l4p = 0.100e-9 + dl4; K4 = (hc_eVnm / 0.100 - hc_eVnm / (l4p * 1e9))
Epair = 2 * 0.511; lpair = hc_eVnm / (Epair * 1e6)
dp6 = hbar / (2 * 0.10e-9); dv6 = dp6 / me

html = f'''<h4>What this chapter is for</h4>
<p>By 1900 light seemed thoroughly understood as an electromagnetic wave. Then a handful of experiments refused to fit. Light falling on a metal ejects electrons with energies that depend on the light’s colour but not its brightness. X-rays scattered from electrons come out with longer wavelengths. A high-energy photon can turn into a pair of particles. All of these are explained by one idea, proposed by Einstein in 1905: <b>light is emitted and absorbed in discrete packets, photons</b>, each carrying energy E = hf and momentum p = h/λ. This chapter develops that idea, and then faces the puzzle it raises: how can light be both a wave and a stream of particles?</p>
<p>By the end you should be able to: find the energy and momentum of a photon; use Einstein’s photoelectric equation with the work function, threshold frequency and stopping potential; explain the continuous and characteristic X-ray spectra and find the minimum wavelength; use the Compton formula; find the threshold for pair production; and explain the probability interpretation and the uncertainty principle for photons.</p>

<h4>1. Photons</h4>
<p>A photon is a quantum of electromagnetic energy. For light of frequency f and wavelength λ,</p>
<div class="lb-eq">E = hf = hc/λ &nbsp;&nbsp;&nbsp;&nbsp; p = E/c = h/λ &nbsp;&nbsp;&nbsp;&nbsp; h = 6.626 × 10<sup>−34</sup> J·s</div>
<p><b>Planck’s constant</b> h is tiny, which is why we do not notice the graininess of everyday light: a 100 W lamp emits around 10<sup>20</sup> photons a second. A handy combination is hc = 1240 eV·nm, so a photon of wavelength λ (in nm) has energy 1240/λ electron-volts. Photons have no mass and always travel at c, consistent with relativity’s E = pc for massless particles.</p>
<div class="lb-ex"><b>Example 1 · A green photon</b>Find the energy and momentum of a 500 nm photon.
<p>E = 1240 eV·nm/500 nm = <b>{E1:.2f} eV</b> = {E1 * e:.2e} J. p = h/λ = <b>{p1:.2e} kg·m/s</b>. That momentum is minute, yet the steady push of sunlight, absorbed by a large thin sail, can propel a spacecraft.</p></div>

<h4>2. Light absorbed as photons: the photoelectric effect</h4>
<p>Light shining on a clean metal surface can eject electrons. The classical wave picture predicts that brighter light, with a stronger electric field, should throw electrons out with more energy, and that any colour should work if it is bright enough and you wait long enough. Experiments show neither:</p>
<ul>
<li>The <b>maximum kinetic energy</b> of the ejected electrons depends on the frequency of the light, not its intensity. Brighter light gives more electrons, not faster ones.</li>
<li>Below a <b>threshold frequency</b> f₀, which depends on the metal, no electrons are ejected at all, however bright the light.</li>
<li>Above threshold, electrons come out immediately, even in very dim light, with no delay to “build up” energy.</li>
</ul>
''' + fig1 + f'''
<p>Einstein explained all three. Each photon gives all its energy hf to a single electron. To escape, the electron must use at least the <b>work function</b> φ, the minimum energy binding an electron to that surface. Whatever is left is kinetic energy:</p>
<div class="lb-eq">K<sub>max</sub> = hf − φ = eV₀ &nbsp;&nbsp;&nbsp;&nbsp; threshold: f₀ = φ/h</div>
<p>More intense light means more photons, so more electrons, but each photon still carries hf. If hf &lt; φ, no single photon can free an electron. The <b>stopping potential</b> V₀ is the reverse voltage that just stops the fastest electrons. Millikan, who expected to disprove Einstein, measured V₀ against f for several metals and found straight lines with the predicted slope h/e.</p>
''' + fig2 + f'''
<div class="lb-ex"><b>Example 2 · Photoelectrons</b>A metal has work function {phi2} eV. Light of 400 nm falls on it. Find the photon energy, the maximum kinetic energy and speed of the electrons, the stopping potential, and the threshold wavelength.
<p>hf = 1240/400 = {E2:.2f} eV. K<sub>max</sub> = {E2:.2f} − {phi2} = <b>{K2:.2f} eV</b>, so V₀ = <b>{K2:.2f} V</b>. Speed: v = √(2K/m) = <b>{vmax2:.2e} m/s</b>. Threshold: λ₀ = hc/φ = 1240/{phi2} = <b>{l0_2:.0f} nm</b>: violet, blue and some green light eject electrons; yellow and red light do not.</p></div>
<p>The photoelectric effect is at work in solar cells, light meters, and in the CCD and CMOS sensors of every digital camera, where each absorbed photon frees an electron that is counted.</p>

<h4>3. Light emitted as photons: X-ray production</h4>
<p>The reverse process makes X-rays. In an X-ray tube, electrons are accelerated through a large potential difference V<sub>AC</sub> (tens of kilovolts) and strike a metal target. As they decelerate in the target they emit <b>bremsstrahlung</b> (braking radiation), with a continuous spread of wavelengths. The spectrum stops sharply at a minimum wavelength. Classically there is no reason for a cutoff; with photons it is obvious. The most energetic photon possible is made when one electron gives up all its kinetic energy eV<sub>AC</sub> in one go:</p>
<div class="lb-eq">eV<sub>AC</sub> = hf<sub>max</sub> = hc/λ<sub>min</sub></div>
<p>The cutoff depends only on the voltage, not on the target. Superimposed on the continuous spectrum are sharp <b>characteristic</b> lines, which do depend on the target element; they come from electrons falling into vacancies in the inner shells of the target atoms (Chapter 41).</p>
''' + fig3 + f'''
<div class="lb-ex"><b>Example 3 · Cutoff wavelength</b>An X-ray tube runs at 25 kV. Find the minimum wavelength.
<p>λ<sub>min</sub> = hc/eV<sub>AC</sub> = (6.626 × 10<sup>−34</sup>)(3.00 × 10<sup>8</sup>)/[(1.602 × 10<sup>−19</sup>)(25 000)] = <b>{lmin3 * 1e9:.4f} nm</b>, about half the spacing of atoms in a crystal, which is why such X-rays are useful for crystal diffraction.</p></div>

<h4>4. Light scattered as photons: Compton scattering</h4>
<p>In 1923 Arthur Compton scattered X-rays from a target containing nearly free electrons. The scattered X-rays had <i>longer</i> wavelengths than the incoming ones, and the shift grew with the scattering angle. A wave would shake the electrons at its own frequency and re-radiate at that same frequency. Photons explain it: treat the scattering as a collision between a photon (energy hc/λ, momentum h/λ) and an electron at rest, and conserve both energy (relativistically) and momentum. The algebra gives</p>
<div class="lb-eq">λ′ − λ = (h/mc)(1 − cos φ) &nbsp;&nbsp;&nbsp;&nbsp; h/mc = 2.426 × 10<sup>−12</sup> m</div>
<p>where φ is the photon’s scattering angle and m the electron mass. The shift is largest, 2h/mc, for a photon bounced straight back. Because the shift is only a few picometres, it is noticeable for X-rays and gamma rays, but not for visible light.</p>
''' + fig4 + f'''
<div class="lb-ex"><b>Example 4 · A scattered X-ray</b>X-rays of wavelength 0.100 nm scatter from electrons at 90°. Find the scattered wavelength and the kinetic energy given to the electron.
<p>Δλ = (h/mc)(1 − cos 90°) = 2.426 pm, so λ′ = <b>{l4p * 1e9:.4f} nm</b>. The photon’s energy falls from 1240/0.100 = 12 400 eV to 1240/{l4p * 1e9:.4f} = {hc_eVnm / (l4p * 1e9):.0f} eV, so the electron receives <b>{K4:.0f} eV</b>.</p></div>
<p><b>Pair production.</b> A photon of high enough energy passing close to a nucleus can turn into an electron and a positron (the electron’s antiparticle, with the same mass and opposite charge). The photon’s energy must at least supply both rest energies, 2mc² = 1.022 MeV; any extra becomes the pair’s kinetic energy. The nucleus is needed to absorb momentum, since a photon alone cannot conserve both energy and momentum while producing two massive particles. The reverse also happens: an electron and a positron meeting can annihilate into two gamma-ray photons, each of 0.511 MeV, which is the basis of PET medical scans.</p>
<div class="lb-ex"><b>Example 5 · Threshold for pair production</b>What is the longest wavelength of a photon that can make an electron–positron pair?
<p>E = 2(0.511 MeV) = {Epair:.3f} MeV, so λ = 1240 eV·nm/(1.022 × 10<sup>6</sup> eV) = <b>{lpair * 1000:.2f} pm</b>, a gamma ray.</p></div>

<h4>5. Wave–particle duality, probability and uncertainty</h4>
<p>So is light a wave or a particle? Interference and diffraction show it behaves as a wave; the photoelectric effect, X-ray production and Compton scattering show it is absorbed and emitted as particles. Experiments with very dim light reveal how the two pictures fit together. Send light through two slits so faintly that only one photon is in the apparatus at a time, and record where each lands. Each photon arrives as a single, localised hit; where it will land cannot be predicted. But after thousands of photons, the hits build up the familiar interference fringes.</p>
''' + fig5 + f'''
<p>The modern interpretation is that the wave describes <b>probability</b>. The intensity of the light wave at a point, proportional to |E|², gives the probability per unit area that a photon will be detected there. The wave is not a wave of “stuff”, but it is real enough to interfere with itself; a single photon can be said to pass through both slits, in the sense that blocking either slit changes where it may land.</p>
<p><b>The uncertainty principle.</b> Diffraction also sets limits on what can be known. Send photons through a single slit of width a to fix their position across the beam to within Δx ≈ a. The slit diffracts them, spreading their directions over an angle about λ/a, so the sideways momentum becomes uncertain by about pλ/a = h/a. The narrower the slit, the better the position is known and the worse the momentum. Heisenberg’s precise statement, which applies to photons and to all particles, is</p>
<div class="lb-eq">Δx Δp<sub>x</sub> ≥ ħ/2 &nbsp;&nbsp;&nbsp;&nbsp; ΔE Δt ≥ ħ/2 &nbsp;&nbsp;&nbsp;&nbsp; ħ = h/2π = 1.055 × 10<sup>−34</sup> J·s</div>
<p>These are not limits of our instruments but of nature: a particle simply does not have a precisely defined position and momentum at the same time. The energy–time form says that a state that lasts only a short time Δt has an energy uncertain by about ħ/Δt.</p>
<div class="lb-ex"><b>Example 6 · Confining an electron</b>An electron is known to be within a region 0.10 nm wide (about the size of an atom). What is the minimum uncertainty in its momentum and velocity?
<p>Δp ≥ ħ/(2Δx) = (1.055 × 10<sup>−34</sup>)/(2 × 0.10 × 10<sup>−9</sup>) = <b>{dp6:.1e} kg·m/s</b>, so Δv ≥ Δp/m = <b>{dv6:.1e} m/s</b>. An electron squeezed into an atom cannot be anywhere near at rest; this is the root of why atoms have a minimum size and energy.</p></div>

<h4>Common mistakes</h4>
<ul>
<li><b>Thinking brighter light gives faster photoelectrons.</b> Intensity sets the number of photons; frequency sets each photon’s energy.</li>
<li><b>Mixing eV and J.</b> 1 eV = 1.602 × 10<sup>−19</sup> J; hc = 1240 eV·nm is the easy route.</li>
<li><b>Using the electron’s scattering angle</b> in the Compton formula. φ is the photon’s angle.</li>
<li><b>Expecting λ<sub>min</sub> to depend on the target metal.</b> It depends only on the accelerating voltage.</li>
<li><b>Writing Δx Δp ≥ h.</b> The precise form uses ħ/2; order-of-magnitude estimates may use h.</li>
</ul>

<h4>Check yourself</h4>
<ul>
<li>Doubling the intensity of light above threshold changes what: the stopping potential, the current, or both?</li>
<li>A metal’s threshold wavelength is 300 nm. Will visible light eject electrons?</li>
<li>Which loses more energy in Compton scattering at 180°: a 0.01 nm X-ray or a 0.1 nm X-ray?</li>
<li>Can a 1.0 MeV photon produce an electron–positron pair?</li>
<li>Why can’t we see the photon nature of light from a desk lamp with our eyes?</li>
</ul>

<h4>Summary</h4>
<ul>
<li>Photon: E = hf = hc/λ, p = h/λ; hc = 1240 eV·nm.</li>
<li>Photoelectric effect: K<sub>max</sub> = hf − φ = eV₀; threshold f₀ = φ/h; intensity changes the number of electrons, not their energy.</li>
<li>X-rays: continuous spectrum with λ<sub>min</sub> = hc/eV<sub>AC</sub>; characteristic lines from inner-shell transitions.</li>
<li>Compton: λ′ − λ = (h/mc)(1 − cos φ). Pair production needs E ≥ 2mc² = 1.022 MeV.</li>
<li>Wave–particle duality: the wave gives the probability of detecting a photon. Uncertainty: Δx Δp<sub>x</sub> ≥ ħ/2, ΔE Δt ≥ ħ/2.</li>
</ul>
'''
open('photon.html', 'w', encoding='utf-8').write(html)
import re
print('photon.html', len(re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', html, flags=re.S).split()), 'words (rough)')
