# builds matwave.html: full chapter notes for Newton Physics 2, Ch 39 (electron waves, nuclear atom and spectra, Bohr model, lasers, blackbody radiation, uncertainty). Run from this folder.
from figs import *
import math

h = 6.626e-34; c = 2.998e8; e = 1.602e-19; me = 9.109e-31; hbar = h / (2 * math.pi)
hc = 1239.8

# ---------- Figure 1: Rutherford scattering ----------
b = t(20, 26, 'Rutherford scattering: most alpha particles pass, a few bounce back', 'ti')
cx, cy = 380, 150
b += circle(cx, cy, 5, 'dt2') + t(cx + 8, cy + 20, 'nucleus (tiny, positive, nearly all the mass)', 'sm')
for bpar in (-90, -50, -26, -12, -4, 0.0, 5, 14, 30, 60, 95):
    x, y, vx, vy = -340.0, float(bpar), 1.0, 0.0
    pts = [(cx + x, cy + y)]
    for step in range(4000):
        r2 = x * x + y * y; r = math.sqrt(r2)
        ax_, ay_ = 3 * x / (r2 * r), 3 * y / (r2 * r)
        vx += ax_ * 0.5; vy += ay_ * 0.5
        x += vx * 0.5; y += vy * 0.5
        if step % 6 == 0:
            pts.append((cx + x, cy + y))
        if abs(x) > 360 or abs(y) > 108:
            break
    pts.append((cx + x, cy + y))
    b += poly(pts, 'c1')
b += t(40, 276, 'Deflection grows sharply for paths aimed close to the nucleus; a head-on alpha particle comes straight back.', 'sm')
b += t(40, 52, 'beam of alpha particles →', 'sm')
fig1 = fig(1, svg(760, 280, 'Paths of alpha particles past a tiny positive nucleus, most barely deflected and a few turned back', b),
           'In Rutherford’s experiment alpha particles were fired at thin gold foil. Most passed almost straight through, but about one in 8000 was deflected by more than 90°. Only a tiny, massive, positively charged core could push so hard: the nucleus, about 10⁻¹⁴ m across in an atom 10⁻¹⁰ m across.')

# ---------- Figure 2: Bohr orbits as standing waves ----------
b = t(20, 26, 'Bohr orbits fit a whole number of de Broglie wavelengths', 'ti')
for k, n in enumerate((3, 4, 6)):
    cx, cy, R = 120 + k * 240, 140, 60 + k * 10
    b += '<circle class="gr" cx="%d" cy="%d" r="%d"/>' % (cx, cy, R)
    pts = [(cx + (R + 9 * math.sin(n * a)) * math.cos(a), cy + (R + 9 * math.sin(n * a)) * math.sin(a)) for a in [i * 2 * math.pi / 200 for i in range(201)]]
    b += poly(pts, 'c1') + circle(cx, cy, 4, 'dt2')
    b += t(cx, 246, 'n = %d: 2πr = %dλ' % (n, n), 'sm', 'middle')
b += t(20, 270, 'Angular momentum is quantized: L = mvr = nħ, which is the same as 2πr = nλ with λ = h/mv.', 'sm')
fig2 = fig(2, svg(720, 282, 'Three circular orbits with waves of one, two and three wavelengths fitting around them', b),
           'De Broglie’s picture of the Bohr model: an electron wave going round an orbit must join up with itself. That only happens when the circumference holds a whole number of wavelengths, which gives Bohr’s quantized angular momentum and the allowed energies.')

# ---------- Figure 3: hydrogen energy levels ----------
b = t(20, 26, 'Energy levels of hydrogen and its spectral series', 'ti')
x1, x2 = 120, 640
def Yl(E):
    return 60 + (E + 13.6) / 13.6 * 0 + (1 - (13.6 + E) / 13.6) * 190
for n in (1, 2, 3, 4, 5, 6):
    E = -13.6 / n ** 2
    y = 250 - (13.6 + E) / 13.6 * 190
    b += line(x1, y, x2, y, 'ax')
    if n <= 4: b += t(x1 - 8, y + 4, 'n = %d' % n, 'sm', 'end') + t(x2 + 6, y + 4, '%.2f eV' % E, 'sm')
yinf = 250 - 190
b += line(x1, yinf, x2, yinf, 'ax', '4 4') + t(x1 - 8, yinf - 6, 'n = ∞', 'sm', 'end') + t(x2 + 6, yinf - 6, '0', 'sm')
def Ly(n):
    return 250 - (13.6 - 13.6 / n ** 2) / 13.6 * 190
for k, n in enumerate((2, 3, 4, 5)):
    x = 170 + k * 26
    b += arrow(x, Ly(n), x, Ly(1) - 1, 'c3', '#f472b6', 6)
b += t(200, 268, 'Lyman (UV)', 'sm', 'middle')
cols = ['#ef4444', '#22d3ee', '#3b82f6', '#a855f7']
for k, n in enumerate((3, 4, 5, 6)):
    x = 340 + k * 26
    b += '<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" style="stroke:%s;stroke-width:2.2"/>' % (x, Ly(n), x, Ly(2) - 6, cols[k]) + '<polygon points="%d,%.1f %d,%.1f %d,%.1f" fill="%s"/>' % (x, Ly(2), x - 4, Ly(2) - 8, x + 4, Ly(2) - 8, cols[k])
b += t(380, Ly(2) + 18, 'Balmer (visible)', 'sm', 'middle')
for k, n in enumerate((4, 5, 6)):
    x = 520 + k * 26
    b += arrow(x, Ly(n), x, Ly(3) - 1, 'c2', '#f59e0b', 6)
b += t(546, Ly(3) + 18, 'Paschen (IR)', 'sm', 'middle')
fig3 = fig(3, svg(740, 280, 'The hydrogen energy-level diagram from n = 1 to infinity, with downward arrows for the Lyman, Balmer and Paschen series', b),
           'Hydrogen’s levels E<sub>n</sub> = −13.6 eV/n² crowd together toward zero, the ionization limit. Each downward jump emits a photon whose energy is the difference between levels. Jumps ending on n = 1 (Lyman) are ultraviolet, on n = 2 (Balmer) visible, on n = 3 (Paschen) infrared.')

# ---------- Figure 4: blackbody ----------
b = t(20, 26, 'Blackbody radiation (Planck’s law)', 'ti')
ox, oy, w, hh = 70, 50, 580, 190
b += axes(ox, oy, w, hh, 'wavelength (μm)', 'intensity per unit λ')
def planck(lam_um, T):
    lam = lam_um * 1e-6
    return 2 * h * c ** 2 / lam ** 5 / (math.exp(h * c / (lam * 1.381e-23 * T)) - 1)
X = lambda l: ox + l / 3.0 * w
peak = planck(2.898e-3 / 6000 * 1e6, 6000)
for T, cls in ((6000, 'c1'), (5000, 'c2'), (4000, 'c3')):
    b += curve(lambda l, T=T: planck(l, T) / peak, 0.08, 3.0, X, lambda v: oy + hh - v * 170, 200, cls)
    lp = 2.898e-3 / T * 1e6
    b += circle(X(lp), oy + hh - planck(lp, T) / peak * 170, 3.5, 'dt2') + t(X(lp) + 6, oy + hh - planck(lp, T) / peak * 170 - 6, '%d K' % T, 'sm')
for l in (0.5, 1.0, 1.5, 2.0, 2.5):
    b += t(X(l), oy + hh + 16, '%.1f' % l, 'sm', 'middle')
cols = ['#a855f7', '#3b82f6', '#22c55e', '#eab308', '#ef4444']
for i, col in enumerate(cols):
    b += '<rect x="%.1f" y="%.1f" width="%.1f" height="6" fill="%s"/>' % (X(0.4 + i * 0.06), oy + hh - 6, X(0.06) - ox, col)
b += t(X(1.6), oy + 40, 'peak: λ_m T = 2.90 × 10⁻³ m·K (Wien)', 'sm') + t(X(1.6), oy + 56, 'total: I = σT⁴ (Stefan–Boltzmann)', 'sm')
fig4 = fig(5, svg(740, 276, 'Planck blackbody curves for 4000, 5000 and 6000 kelvin, with peaks moving to shorter wavelength as temperature rises', b),
           'The light from a hot, dense object depends only on its temperature. Hotter objects radiate much more at every wavelength, and their peak moves to shorter wavelengths: a stove element glows dull red, a lamp filament yellow-white, a hot star blue-white. Classical physics could not explain the shape; Planck did, by quantizing the energy of the oscillators.')
fig4 = fig4.replace('λ_m', 'λ<tspan baseline-shift="sub" font-size="8">m</tspan>')

# ---------- Figure 5: laser ----------
b = t(20, 26, 'How a laser works', 'ti')
for k, (title, lo, hi) in enumerate((('absorption', 1, 0), ('spontaneous emission', 0, 1), ('stimulated emission', 0, 1))):
    ox = 30 + k * 240
    b += line(ox + 40, 70, ox + 160, 70, 'ax') + line(ox + 40, 170, ox + 160, 170, 'ax')
    b += t(ox + 166, 74, 'E₂', 'sm') + t(ox + 166, 174, 'E₁', 'sm')
    b += t(ox + 100, 210, title, 'ti', 'middle')
    if k == 0:
        b += '<path class="c2" d="M %d 120 q 8 -10 16 0 t 16 0 t 16 0"/>' % (ox) + arrow(ox + 48, 120, ox + 62, 120, 'c2', '#f59e0b', 6)
        b += circle(ox + 100, 166, 6, 'dt') + arrow(ox + 100, 158, ox + 100, 80, 'ax', '#94a3b8', 6)
    elif k == 1:
        b += circle(ox + 100, 74, 6, 'dt') + arrow(ox + 100, 82, ox + 100, 162, 'ax', '#94a3b8', 6)
        b += '<path class="c2" d="M %d 110 q 8 -10 16 0 t 16 0 t 16 0"/>' % (ox + 120) + t(ox + 140, 140, 'random direction', 'sm', 'middle')
    else:
        b += '<path class="c2" d="M %d 110 q 8 -10 16 0 t 16 0 t 16 0"/>' % (ox) + circle(ox + 100, 74, 6, 'dt') + arrow(ox + 100, 82, ox + 100, 162, 'ax', '#94a3b8', 6)
        b += '<path class="c2" d="M %d 104 q 8 -10 16 0 t 16 0 t 16 0"/>' % (ox + 120) + '<path class="c2" d="M %d 124 q 8 -10 16 0 t 16 0 t 16 0"/>' % (ox + 120)
        b += t(ox + 150, 150, 'two identical photons:', 'sm', 'middle') + t(ox + 150, 164, 'same direction and phase', 'sm', 'middle')
b += t(30, 248, 'A laser needs a population inversion (more atoms in the upper level than the lower), so stimulated emission beats absorption,', 'sm')
b += t(30, 264, 'and mirrors at each end so the light passes through the medium many times, building a strong coherent beam.', 'sm')
fig5 = fig(4, svg(740, 276, 'Three two-level diagrams showing absorption, spontaneous emission and stimulated emission of photons', b),
           'The three ways atoms and light exchange energy. In stimulated emission, a passing photon triggers an excited atom to emit an identical photon. With more atoms excited than not, each photon makes more like itself: Light Amplification by Stimulated Emission of Radiation.')

# ---------- numbers ----------
V1 = 54.0; lam1 = h / math.sqrt(2 * me * e * V1); lamb = h / (0.145 * 40)
E32 = 13.6 * (1 / 4 - 1 / 9); lam32 = hc / E32
lamL = hc / (13.6 * (1 - 1 / 4))
a0 = 0.0529; r3 = 9 * a0; v1 = 2.19e6
Tsun = 2.898e-3 / 500e-9; Isun = 5.67e-8 * Tsun ** 4
P5, lam5 = 1.0e-3, 633e-9; N5 = P5 / (h * c / lam5)
dt6 = 1.0e-8; dE6 = hbar / (2 * dt6) / e

html = f'''<h4>What this chapter is for</h4>
<p>The last chapter showed that light, a wave, also behaves as particles. This chapter turns the idea around: <b>particles also behave as waves</b>. That insight, due to de Broglie, together with the discovery of the nucleus and the pattern of light emitted by atoms, led to the first quantum model of the atom, Bohr’s model of hydrogen. Along the way we meet the laser, the spectrum of light from hot objects that started quantum theory, and the uncertainty principle applied to matter. The next chapter replaces Bohr’s model with full quantum mechanics, but the key ideas, energy levels and photons emitted when atoms jump between them, start here.</p>
<p>By the end you should be able to: find the de Broglie wavelength of a particle and explain electron diffraction; describe Rutherford’s experiment and the nuclear atom; use the Bohr model to find the energy levels, radii and spectral lines of hydrogen; explain absorption, spontaneous and stimulated emission and how a laser works; use Wien’s and the Stefan–Boltzmann laws; and apply the uncertainty principle to particles.</p>

<h4>1. Electron waves</h4>
<p>In 1924 Louis de Broglie suggested that if light waves carry momentum p = h/λ, then particles with momentum p should have a wavelength:</p>
<div class="lb-eq">λ = h/p = h/mv &nbsp;&nbsp;&nbsp;&nbsp; (for an electron accelerated from rest through V: &nbsp; λ = h/√(2meV))</div>
<p>For everyday objects λ is absurdly small, so no wave effects show. For electrons, with tiny mass, it can be about the size of an atom. In 1927 Davisson and Germer fired electrons at a nickel crystal and found strong reflections at particular angles, exactly as for X-rays: electrons diffract. The <b>electron microscope</b> uses this: electrons accelerated through tens of kilovolts have wavelengths thousands of times shorter than light, so by the Rayleigh limit of Chapter 36 they can resolve far finer detail.</p>
<div class="lb-ex"><b>Example 1 · Wavelengths of matter</b>Find the de Broglie wavelength of (a) an electron accelerated through 54 V, (b) a 0.145 kg baseball thrown at 40 m/s.
<p>(a) λ = h/√(2meV) = 6.626 × 10<sup>−34</sup>/√[2(9.109 × 10<sup>−31</sup>)(1.602 × 10<sup>−19</sup>)(54)] = <b>{lam1 * 1e9:.3f} nm</b>, close to the spacing of atoms in a crystal. (b) λ = h/mv = <b>{lamb:.1e} m</b>, far smaller than a nucleus; there is nothing it could diffract from.</p></div>

<h4>2. The nuclear atom and atomic spectra</h4>
<p>Around 1910 Rutherford’s group fired alpha particles (helium nuclei) at thin gold foil. If an atom were a diffuse sphere of positive charge with electrons scattered through it, the alphas would all pass with small deflections. Most did, but a few bounced back almost the way they came. Rutherford realised that the positive charge and nearly all the mass must be concentrated in a tiny <b>nucleus</b>, about 10<sup>−14</sup> m across, with the electrons spread through a region ten thousand times larger.</p>
''' + fig1 + f'''
<p>This raised a serious problem. Electrons orbiting a nucleus are accelerating, and classical electromagnetism says accelerating charges radiate. An orbiting electron should spiral into the nucleus in about 10<sup>−10</sup> s, emitting a continuous smear of light. Real atoms are stable, and the light from a hot gas is a <b>line spectrum</b>: a set of sharp wavelengths that act as the element’s fingerprint. Hydrogen’s visible lines fit a simple pattern found by Balmer: 1/λ = R(1/2² − 1/n²), with n = 3, 4, 5, … and R = 1.097 × 10<sup>7</sup> m<sup>−1</sup>. A cool gas in front of a hot source absorbs exactly the same wavelengths, giving dark lines; that is how we know which elements are in the Sun.</p>

<h4>3. Energy levels and the Bohr model</h4>
<p>Bohr’s 1913 model of hydrogen rests on two bold assumptions, later justified by quantum mechanics:</p>
<ol>
<li>An atom can exist only in certain <b>stationary states</b>, with definite energies E<sub>n</sub>, in which it does not radiate.</li>
<li>When an atom jumps from a higher level to a lower one it emits one photon, with energy equal to the difference: hf = E<sub>i</sub> − E<sub>f</sub>. Absorbing a photon of exactly the right energy raises it.</li>
</ol>
<p>To find the levels, Bohr assumed the electron moves in circular orbits whose angular momentum is a whole multiple of ħ: L = mvr = nħ. De Broglie later showed this is the same as requiring the electron wave to fit round the orbit: 2πr = nλ. Combining this with the Coulomb force as the centripetal force gives</p>
<div class="lb-eq">r<sub>n</sub> = n²a₀ (a₀ = 0.0529 nm) &nbsp;&nbsp;&nbsp;&nbsp; E<sub>n</sub> = −13.6 eV/n² &nbsp;&nbsp;&nbsp;&nbsp; n = 1, 2, 3, …</div>
<p>The <b>ground state</b> (n = 1) has the lowest energy, −13.6 eV; it takes 13.6 eV to remove the electron entirely (the <b>ionization energy</b>). Energies are negative because the electron is bound; E = 0 means just free. Photon energies from jumps between levels reproduce Balmer’s formula exactly, and also predicted the ultraviolet Lyman series (jumps to n = 1) and infrared series (to n = 3 and beyond), which were then found.</p>
''' + fig2 + fig3 + f'''
<div class="lb-ex"><b>Example 2 · Lines of hydrogen</b>(a) Find the wavelength of the photon emitted when hydrogen goes from n = 3 to n = 2. (b) What is the longest Lyman-series wavelength? (c) How much energy does it take to ionize hydrogen from n = 2?
<p>(a) ΔE = 13.6(1/4 − 1/9) = {E32:.2f} eV, so λ = 1240/{E32:.2f} = <b>{lam32:.0f} nm</b>: the red H-α line that colours many nebulae. (b) The longest is 2 → 1: ΔE = 13.6(3/4) = 10.2 eV, λ = <b>{lamL:.0f} nm</b>, ultraviolet. (c) From n = 2 the electron needs 13.6/4 = <b>3.40 eV</b>.</p></div>
<div class="lb-ex"><b>Example 3 · Size and speed</b>Find the radius of the n = 3 orbit and the electron’s speed in the ground state.
<p>r₃ = 9a₀ = <b>{r3:.3f} nm</b>. In the ground state v = ħ/(ma₀) = (1.055 × 10<sup>−34</sup>)/[(9.109 × 10<sup>−31</sup>)(5.29 × 10<sup>−11</sup>)] = <b>{hbar / (me * 5.29e-11):.2e} m/s</b>, under 1% of c, so the non-relativistic treatment is fair.</p></div>
<p>The Bohr model works for hydrogen and for ions with one electron (with the nuclear charge Z included: E<sub>n</sub> = −13.6 Z²/n² eV). It fails for atoms with more electrons, it cannot explain why some lines are brighter than others, and its picture of definite orbits is wrong. Its energy levels, however, are exactly right, and so is its central idea that atoms have discrete levels. Franck and Hertz confirmed those levels directly in 1914, by finding that electrons passing through mercury vapour lose energy only in lumps of 4.9 eV.</p>

<h4>4. The laser</h4>
<p>Atoms interact with light in three ways. In <b>absorption</b>, a photon of the right energy raises an atom to a higher level. In <b>spontaneous emission</b>, an excited atom drops back on its own after a short time (typically 10<sup>−8</sup> s), emitting a photon in a random direction. Einstein showed there must be a third process, <b>stimulated emission</b>: a passing photon of the right energy can trigger an excited atom to emit, and the new photon is an exact copy of the first, with the same frequency, phase, polarization and direction.</p>
<p>Normally most atoms are in the lower level, so absorption wins. A <b>laser</b> pumps energy into a material (with light, an electric discharge or a current) to create a <b>population inversion</b>, with more atoms in a long-lived upper level than in the lower one. Then stimulated emission wins, and one photon becomes two, four, eight… Mirrors at the ends send the light back and forth through the material; one mirror lets a small fraction escape as the beam. The result is light that is nearly monochromatic, highly directional and coherent, which is what makes interference, holography, fibre-optic communication, barcode scanners and laser surgery possible.</p>
''' + fig5 + f'''
<div class="lb-ex"><b>Example 4 · Photons from a laser pointer</b>A 1.0 mW laser pointer emits 633 nm light. How many photons does it emit each second?
<p>Each photon has E = hc/λ = {h * c / lam5:.2e} J, so N = P/E = <b>{N5:.1e} photons per second</b>.</p></div>

<h4>5. Continuous spectra</h4>
<p>Hot, dense objects such as a lamp filament, a star or your skin emit a <b>continuous</b> spectrum whose shape depends mainly on temperature. An ideal absorber and emitter is a <b>blackbody</b>. Two empirical laws describe its radiation: the total intensity grows as the fourth power of the absolute temperature, and the wavelength of the peak is inversely proportional to it:</p>
<div class="lb-eq">I = σT⁴ (σ = 5.67 × 10<sup>−8</sup> W/(m²·K⁴)) &nbsp;&nbsp;&nbsp;&nbsp; λ<sub>m</sub>T = 2.90 × 10<sup>−3</sup> m·K</div>
<p>Classical physics predicted an intensity that grows without limit at short wavelengths, the “ultraviolet catastrophe”. In 1900 Max Planck found the correct formula by assuming that the oscillators in the walls could only have energies in multiples of hf. That assumption, which Planck himself thought a mathematical trick, was the birth of quantum physics.</p>
''' + fig4 + f'''
<div class="lb-ex"><b>Example 5 · The Sun’s temperature</b>Sunlight peaks near 500 nm. Estimate the temperature of the Sun’s surface and the power it radiates per square metre.
<p>T = 2.90 × 10<sup>−3</sup>/500 × 10<sup>−9</sup> ≈ <b>{Tsun:.0f} K</b>. I = σT⁴ = <b>{Isun / 1e7:.1f} × 10<sup>7</sup> W/m²</b>. Your body at 310 K peaks near 9.4 μm, in the infrared, which is what thermal cameras see.</p></div>

<h4>6. The uncertainty principle revisited</h4>
<p>Since particles are waves, the uncertainty principle of Chapter 38 applies to them too: Δx Δp<sub>x</sub> ≥ ħ/2 and ΔE Δt ≥ ħ/2. It explains why the electron in hydrogen does not fall into the nucleus. Confining it to a smaller region would raise the spread in its momentum, and so its kinetic energy, by more than the potential energy it would gain; the ground state is the balance point. The energy–time relation explains why spectral lines have a natural width: an excited state that lasts only Δt has an energy spread of about ħ/Δt.</p>
<div class="lb-ex"><b>Example 6 · Width of a level</b>An excited state of an atom lives about 1.0 × 10<sup>−8</sup> s. What is the minimum uncertainty in its energy?
<p>ΔE ≥ ħ/(2Δt) = (1.055 × 10<sup>−34</sup>)/(2 × 10<sup>−8</sup>) J = <b>{dE6:.1e} eV</b>. Compared with a photon energy of a few eV this is tiny, so atomic lines are very sharp, but it can be measured.</p></div>

<h4>Common mistakes</h4>
<ul>
<li><b>Using λ = h/mv for a photon,</b> or E = ½mv² with E = hf for an electron. For a photon, λ = hc/E; for a slow particle, λ = h/√(2mK).</li>
<li><b>Sign of the energy levels.</b> E<sub>n</sub> is negative; the photon energy is the positive difference E<sub>upper</sub> − E<sub>lower</sub>.</li>
<li><b>Writing E<sub>n</sub> = −13.6/n eV.</b> It is n².</li>
<li><b>Using Celsius in Wien or Stefan–Boltzmann.</b> T must be in kelvins.</li>
<li><b>Thinking a laser photon has more energy</b> than other light of the same wavelength. It is the coherence and direction that differ, not the photon energy.</li>
</ul>

<h4>Check yourself</h4>
<ul>
<li>An electron and a proton have the same speed. Which has the longer de Broglie wavelength?</li>
<li>Why did the few alpha particles that bounced back show that the nucleus is tiny?</li>
<li>How many different photon energies can hydrogen emit as it drops from n = 4 to the ground state by any route? (Six.)</li>
<li>Which is hotter, a red star or a blue star? By what factor does the radiated power per area change if T doubles? (16.)</li>
<li>Why is a population inversion needed for laser action?</li>
</ul>

<h4>Summary</h4>
<ul>
<li>De Broglie: λ = h/p; electrons diffract (Davisson–Germer); electron microscopes use short electron wavelengths.</li>
<li>Rutherford: tiny massive positive nucleus. Atoms emit and absorb line spectra.</li>
<li>Bohr: stationary states, hf = E<sub>i</sub> − E<sub>f</sub>; L = nħ (2πr = nλ); r<sub>n</sub> = n²a₀; E<sub>n</sub> = −13.6 eV/n². Lyman (to 1, UV), Balmer (to 2, visible), Paschen (to 3, IR).</li>
<li>Absorption, spontaneous and stimulated emission; lasers need a population inversion and mirrors; light is coherent and monochromatic.</li>
<li>Blackbody: I = σT⁴, λ<sub>m</sub>T = 2.90 × 10<sup>−3</sup> m·K; Planck’s quantization explained the spectrum.</li>
<li>Uncertainty: Δx Δp ≥ ħ/2 keeps atoms from collapsing; ΔE Δt ≥ ħ/2 gives natural line widths.</li>
</ul>
'''
open('matwave.html', 'w', encoding='utf-8').write(html)
import re
print('matwave.html', len(re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', html, flags=re.S).split()), 'words (rough)')
