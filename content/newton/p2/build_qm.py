# builds qm.html: full chapter notes for Newton Physics 2, Ch 40 (wave functions, Schrodinger equation, particle in a box, wells, tunneling, harmonic oscillator, measurement). Run from this folder.
from figs import *
import math

h = 6.626e-34; e = 1.602e-19; me = 9.109e-31; hbar = h / (2 * math.pi)

# ---------- Figure 1: particle in a box ----------
b = t(20, 26, 'Particle in a box: wave functions (left) and probability densities (right)', 'ti')
for col, (title, sq) in enumerate((('ψ(x)', False), ('|ψ(x)|²', True))):
    ox = 70 + col * 350
    b += t(ox + 120, 50, title, 'ti', 'middle')
    for n in (1, 2, 3):
        yb = 290 - (n * n) * 20 - 10
        b += line(ox, yb, ox + 240, yb, 'gr', '3 3')
        f = (lambda u, n=n: math.sin(n * math.pi * u) ** 2) if sq else (lambda u, n=n: math.sin(n * math.pi * u))
        b += curve(f, 0, 1, lambda u: ox + u * 240, lambda v, yb=yb: yb - v * 24, 80, 'c1' if not sq else 'c2')
        b += t(ox - 8, yb + 4, 'n = %d' % n, 'sm', 'end')
    b += line(ox, 66, ox, 282, 'c3') + line(ox + 240, 66, ox + 240, 282, 'c3')
    b += t(ox, 298, '0', 'sm', 'middle') + t(ox + 240, 298, 'L', 'sm', 'middle')
fig1 = fig(1, svg(720, 306, 'The first three standing-wave wave functions of a particle in a box and their squares, drawn at heights proportional to their energies', b),
           'Inside rigid walls the wave function must vanish at x = 0 and x = L, so only whole numbers of half-wavelengths fit: L = nλ/2. Each curve is drawn at the height of its energy, which grows as n². The probability density |ψ|² shows where the particle is likely to be found; for n = 2 it is never found exactly in the middle.')

# ---------- Figure 2: finite well ----------
b = t(20, 26, 'Finite potential well: the wave function leaks into the walls', 'ti')
x0, x1 = 240, 480
b += poly([(60, 70), (x0, 70), (x0, 250), (x1, 250), (x1, 70), (660, 70)], 'c3') + t(64, 62, 'U₀', 'sm')
L = x1 - x0
kap = 0.025
for n, yb in ((1, 210), (2, 140)):
    k = n * math.pi / (L + 2 / kap) if False else None
    b += line(x0 - 40, yb, x1 + 40, yb, 'gr', '3 3')
    # draw inside cos/sin with decaying tails (schematic)
    def psi(x, n=n):
        u = (x - x0) / L
        if 0 <= u <= 1:
            return math.sin(n * math.pi * (u * 0.84 + 0.08))
        if u < 0:
            return math.sin(n * math.pi * 0.08) * math.exp(kap * (x - x0)) * 1
        return math.sin(n * math.pi * 0.92) * math.exp(-kap * (x - x1))
    b += curve(psi, x0 - 140, x1 + 140, lambda x: x, lambda v, yb=yb: yb - v * 34, 200, 'c1')
    b += t(x1 + 150, yb + 4, 'n = %d' % n, 'sm')
b += t(80, 160, 'classically', 'sm') + t(80, 174, 'forbidden:', 'sm') + t(80, 188, 'ψ decays', 'sm')
b += t(560, 160, 'classically', 'sm') + t(560, 174, 'forbidden', 'sm')
b += t(x0 + L / 2, 270, 'well of width L', 'sm', 'middle')
fig2 = fig(2, svg(720, 282, 'A finite square well with the two lowest wave functions, oscillating inside and decaying exponentially into the walls', b),
           'With walls of finite height U₀, the wave function does not stop at the walls: it decays exponentially into them. The particle has a small probability of being found where classical physics forbids it. Because the waves are a little longer than in a rigid box, the energies are a little lower, and there are only a finite number of bound states.')

# ---------- Figure 3: tunneling ----------
b = t(20, 26, 'Tunneling through a barrier', 'ti')
bx0, bx1 = 330, 420
b += poly([(40, 230), (bx0, 230), (bx0, 80), (bx1, 80), (bx1, 230), (700, 230)], 'c3') + t(bx0 + 4, 72, 'U₀', 'sm')
b += rect(bx0, 80, bx1 - bx0, 150, 'fl2', 0)
b += line(40, 150, 700, 150, 'gr', '3 3') + t(560, 140, 'energy E < U₀', 'sm')
b += curve(lambda x: 1.0 * math.sin(0.09 * (x - 40)), 40, bx0, lambda x: x, lambda v: 150 - v * 50, 200, 'c1')
A = math.sin(0.09 * (bx0 - 40))
b += curve(lambda x: A * math.exp(-0.03 * (x - bx0)) + 0.0, bx0, bx1, lambda x: x, lambda v: 150 - v * 50, 60, 'c1')
Aout = A * math.exp(-0.03 * (bx1 - bx0))
b += curve(lambda x: Aout * math.sin(0.09 * (x - bx1) + math.pi / 2) if A > 0 else Aout, bx1, 700, lambda x: x, lambda v: 150 - v * 50, 200, 'c1')
b += t(bx0 + 45, 254, 'width L', 'sm', 'middle') + line(bx0, 242, bx1, 242, 'ax')
b += t(460, 74, 'T ≈ G e^(−2κL)', 'ti') + t(460, 94, 'κ = √[2m(U₀ − E)]/ħ', 'sm') + t(460, 110, 'G = 16 (E/U₀)(1 − E/U₀)', 'sm')
b += t(60, 270, 'incoming (and reflected) wave', 'sm') + t(560, 270, 'smaller transmitted wave', 'sm')
fig3 = fig(3, svg(720, 284, 'A wave meeting a rectangular barrier higher than its energy, decaying inside and emerging with smaller amplitude', b),
           'A particle meeting a barrier higher than its energy would always bounce back in classical physics. Its wave function decays inside the barrier but does not reach zero, so a small wave emerges on the far side: the particle has a small probability of tunneling through. The probability falls exponentially with the barrier’s width and with √(U₀ − E).')

# ---------- Figure 4: harmonic oscillator ----------
b = t(20, 26, 'Quantum harmonic oscillator', 'ti')
cx, base, sc = 360, 260, 0.0105
b += curve(lambda x: sc * (x - cx) ** 2, cx - 190, cx + 190, lambda x: x, lambda v: base - v * 1, 100, 'c3') if False else ''
b += curve(lambda x: (x - cx) ** 2 / 190 ** 2 * 220, cx - 190, cx + 190, lambda x: x, lambda v: base - v, 120, 'c3')
for n in range(4):
    En = (n + 0.5) * 50
    xt = 190 * math.sqrt(En / 220)
    b += line(cx - xt, base - En, cx + xt, base - En, 'ax')
    def hp(n, u):
        return [1, 2 * u, 4 * u * u - 2, 8 * u ** 3 - 12 * u][n]
    norm = [1, 0.7, 0.36, 0.17][n]
    b += curve(lambda x, n=n: hp(n, (x - cx) / 64) * math.exp(-((x - cx) / 64) ** 2 / 2) * norm, cx - xt - 50, cx + xt + 50, lambda x: x, lambda v, En=En: base - En - v * 20, 200, 'c1')
    b += t(cx + 230, base - En + 4, 'n = %d: E = %s ħω' % (n, ['½', '3/2', '5/2', '7/2'][n]), 'sm')
b += t(cx, base + 16, 'U = ½k′x²', 'sm', 'middle')
fig4 = fig(4, svg(740, 286, 'A parabolic potential with four equally spaced energy levels and their wave functions', b),
           'In a parabolic potential the energy levels are equally spaced, E<sub>n</sub> = (n + ½)ħω, and the lowest is not zero: the zero-point energy ½ħω. The wave functions spread slightly beyond the classical turning points where the levels meet the parabola.')

# ---------- numbers ----------
L1 = 0.50e-9
E1 = h ** 2 / (8 * me * L1 ** 2) / e; E21 = 3 * E1; lam1 = 1239.8 / E21
P2 = 1 / 3 + math.sin(2 * math.pi / 3) / math.pi  # prob in middle third for n=1
E3, U3, L3 = 2.0, 5.0, 0.50e-9
kap3 = math.sqrt(2 * me * (U3 - E3) * e) / hbar; G3 = 16 * (E3 / U3) * (1 - E3 / U3); T3 = G3 * math.exp(-2 * kap3 * L3)
T3b = G3 * math.exp(-2 * kap3 * 1.0e-9)
f4 = 6.42e13; hw4 = h * f4 / e; lam4 = 2.998e8 / f4

html = f'''<h4>What this chapter is for</h4>
<p>The Bohr model mixed classical orbits with quantum rules, and it could not be extended beyond hydrogen. In 1925–26 Schrödinger and Heisenberg built a complete theory, <b>quantum mechanics</b>, in which a particle is described not by a position and velocity but by a <b>wave function</b> ψ that obeys a wave equation. This chapter introduces the wave function and the Schrödinger equation in one dimension, and solves it for the simplest cases: a particle trapped in a box, a particle in a finite well, a particle meeting a barrier, and a particle on a spring. These four models explain an astonishing range of things: why atoms and molecules have discrete energies, how a scanning tunneling microscope sees single atoms, how alpha particles escape nuclei, why quantum dots glow in colours set by their size, and why molecules always vibrate.</p>
<p>By the end you should be able to: interpret |ψ|² as a probability density and normalize a wave function; state the time-independent Schrödinger equation; find the energy levels and wave functions of a particle in a box; describe a finite well; estimate tunneling probabilities; use the harmonic-oscillator levels; and describe what happens when a quantum system is measured.</p>

<h4>1. Wave functions and the Schrödinger equation</h4>
<p>Everything that can be known about a particle is contained in its wave function Ψ(x, t), a complex-valued function. Its physical meaning was given by Born: <b>|Ψ(x, t)|² dx is the probability of finding the particle between x and x + dx</b> at time t. Since the particle must be somewhere,</p>
<div class="lb-eq">∫ |Ψ|² dx = 1 &nbsp;&nbsp;&nbsp;&nbsp; (normalization, over all x)</div>
<p>For a free particle with definite momentum p = ħk and energy E = ħω, the wave function is a travelling wave, Ψ = Ae<sup>i(kx − ωt)</sup>. Its probability density |A|² is the same everywhere: a particle with perfectly known momentum has a completely unknown position, as the uncertainty principle demands. Real particles are <b>wave packets</b>, sums of many such waves, localized in a region but with a spread of momenta.</p>
<p>The wave function obeys the Schrödinger equation. For a particle of mass m in a potential energy U(x), in a state of definite energy E (a <b>stationary state</b>), Ψ(x, t) = ψ(x)e<sup>−iEt/ħ</sup>, and ψ satisfies the <b>time-independent Schrödinger equation</b>:</p>
<div class="lb-eq">−(ħ²/2m) d²ψ/dx² + U(x)ψ = Eψ</div>
<p>Read it as an energy statement: kinetic energy (the curvature term) plus potential energy equals total energy. Where E &gt; U, ψ curves back toward the axis and oscillates, with shorter wavelength where the kinetic energy is larger. Where E &lt; U, a region classically forbidden, ψ curves away from the axis and grows or decays exponentially. For stationary states |Ψ|² = |ψ|² does not change with time, which is why they are “stationary”. To be physically sensible, ψ must be continuous, its slope must be continuous wherever U is finite, and it must not blow up at large distances. These conditions are what produce quantized energies.</p>

<h4>2. Particle in a box</h4>
<p>The simplest bound system is a particle confined between two rigid walls at x = 0 and x = L, with U = 0 inside and U = ∞ outside. The particle cannot be in the walls, so ψ = 0 there, and since ψ must be continuous, ψ(0) = ψ(L) = 0. Inside, the Schrödinger equation is that of a free particle, with sinusoidal solutions. The only ones that vanish at both walls fit a whole number of half-wavelengths: L = nλ/2. Then p = h/λ = nh/2L and E = p²/2m, so</p>
<div class="lb-eq">E<sub>n</sub> = n²h²/(8mL²) = n²π²ħ²/(2mL²) &nbsp;&nbsp;&nbsp;&nbsp; ψ<sub>n</sub>(x) = √(2/L) sin(nπx/L) &nbsp;&nbsp;&nbsp;&nbsp; n = 1, 2, 3, …</div>
<p>Three lessons follow. The energy is <b>quantized</b> purely by confinement. The lowest energy is <b>not zero</b>: a confined particle can never be at rest, as the uncertainty principle requires. And the smaller the box, the larger the energy spacing, which is why quantum effects dominate at atomic sizes but vanish for everyday objects. The factor √(2/L) normalizes ψ.</p>
''' + fig1 + f'''
<div class="lb-ex"><b>Example 1 · An electron in a box</b>An electron is confined in a box 0.50 nm wide (about the size of a small molecule). Find its ground-state energy and the wavelength of the photon emitted when it drops from n = 2 to n = 1.
<p>E₁ = h²/(8mL²) = (6.626 × 10<sup>−34</sup>)²/[8(9.109 × 10<sup>−31</sup>)(0.50 × 10<sup>−9</sup>)²] = <b>{E1:.2f} eV</b>. E₂ = 4E₁, so the photon has energy 3E₁ = {E21:.2f} eV and λ = 1240/{E21:.2f} = <b>{lam1:.0f} nm</b>, in the ultraviolet. A box a few nanometres across would emit visible light: that is how <b>quantum dots</b>, used in some displays, get their colours from their size.</p></div>
<div class="lb-ex"><b>Example 2 · Where is the particle?</b>For the ground state, what is the probability of finding the particle in the middle third of the box? What would classical physics predict?
<p>P = ∫<sub>L/3</sub><sup>2L/3</sup> (2/L) sin²(πx/L) dx. Using sin² = ½(1 − cos 2θ), this works out to P = 1/3 + √3/(2π) = <b>{P2:.3f}</b>. A classical particle bouncing at constant speed would spend exactly 1/3 of its time there. In the ground state the quantum particle prefers the middle; at high n the probability evens out, approaching the classical result (the correspondence principle).</p></div>

<h4>3. Potential wells</h4>
<p>Real walls are not infinitely high. In a <b>finite square well</b> of depth U₀, a particle with E &lt; U₀ is bound. Inside, ψ is sinusoidal; outside, where E &lt; U₀, the Schrödinger equation gives ψ ∝ e<sup>−κ|x|</sup> with κ = √[2m(U₀ − E)]/ħ. Matching ψ and its slope at the walls allows only certain energies. Compared with a rigid box of the same width, the wave functions spread slightly into the walls, the wavelengths are a little longer, and the energies a little lower. There are only a <b>finite number</b> of bound states; particles with E &gt; U₀ are not bound at all and can have any energy.</p>
''' + fig2 + f'''
<p>The leaking of the wave function into the forbidden region is real: there is a small probability of finding the particle where its kinetic energy would be negative. You cannot catch it there with a classical measurement, because locating it so precisely gives it enough momentum uncertainty to make up the energy.</p>

<h4>4. Potential barriers and tunneling</h4>
<p>Now send a particle of energy E toward a barrier of height U₀ &gt; E and width L. Classically it always bounces back. Quantum mechanically, its wave function decays exponentially inside the barrier, and if the barrier is thin enough a small but nonzero wave emerges on the other side. The particle <b>tunnels</b> through. For a barrier that is not too thin, the transmission probability is approximately</p>
<div class="lb-eq">T ≈ G e<sup>−2κL</sup> &nbsp;&nbsp;&nbsp;&nbsp; G = 16(E/U₀)(1 − E/U₀) &nbsp;&nbsp;&nbsp;&nbsp; κ = √[2m(U₀ − E)]/ħ</div>
<p>Because of the exponential, T is extremely sensitive to L and to the mass. Tunneling is negligible for baseballs but common for electrons. Examples: the <b>scanning tunneling microscope</b>, whose tip is held a fraction of a nanometre above a surface, so that the tunneling current changes tenfold for each 0.1 nm change in gap and maps individual atoms; <b>alpha decay</b>, in which an alpha particle tunnels out through the nucleus’s Coulomb barrier (Chapter 43); flash memory, which stores charge by tunneling electrons through a thin insulator; and the nuclear fusion that powers the Sun.</p>
''' + fig3 + f'''
<div class="lb-ex"><b>Example 3 · An electron tunnels</b>An electron of energy 2.0 eV meets a barrier 5.0 eV high and 0.50 nm wide. Estimate the tunneling probability. What if the barrier is 1.00 nm wide?
<p>κ = √[2(9.109 × 10<sup>−31</sup>)(3.0 × 1.602 × 10<sup>−19</sup>)]/(1.055 × 10<sup>−34</sup>) = {kap3:.2e} m<sup>−1</sup>. G = 16(0.40)(0.60) = {G3:.2f}. T ≈ {G3:.2f} e<sup>−2({kap3:.2e})(0.50 × 10<sup>−9</sup>)</sup> = <b>{T3:.1e}</b>. Doubling the width: T ≈ <b>{T3b:.1e}</b>, about {T3 / T3b:.0f} times smaller.</p></div>

<h4>5. The harmonic oscillator</h4>
<p>A particle in the potential U = ½k′x², a mass on an ideal spring, is the model for any system near a stable equilibrium, such as the atoms in a vibrating molecule or crystal. Classically it oscillates at ω = √(k′/m) with any amplitude. Quantum mechanically its energies are</p>
<div class="lb-eq">E<sub>n</sub> = (n + ½)ħω &nbsp;&nbsp;&nbsp;&nbsp; n = 0, 1, 2, …</div>
<p>The levels are <b>equally spaced</b> by ħω, which is why molecules absorb and emit infrared light at a single characteristic frequency for each vibration. The ground state has the <b>zero-point energy</b> ½ħω: even at absolute zero, molecules vibrate. The ground-state wave function is a Gaussian, ψ₀ ∝ e<sup>−mωx²/2ħ</sup>, most likely at the centre (a classical oscillator is most likely near its turning points, where it moves slowest). At large n, |ψ|² again approaches the classical distribution.</p>
''' + fig4 + f'''
<div class="lb-ex"><b>Example 4 · A vibrating molecule</b>A diatomic molecule vibrates at {f4:.2e} Hz. Find the spacing of its vibrational levels, its zero-point energy, and the wavelength of the photon it absorbs in going from n = 0 to n = 1.
<p>ħω = hf = (6.626 × 10<sup>−34</sup>)({f4:.2e})/1.602 × 10<sup>−19</sup> = <b>{hw4:.3f} eV</b>. Zero-point energy ½ħω = <b>{hw4 / 2:.3f} eV</b>. The photon has energy ħω and frequency f, so λ = c/f = <b>{lam4 * 1e6:.2f} μm</b>, in the infrared. This is how infrared spectroscopy and the greenhouse effect work.</p></div>

<h4>6. Measurement in quantum mechanics</h4>
<p>In general a particle is not in a single stationary state but in a <b>superposition</b>, for example ψ = c₁ψ₁ + c₂ψ₂. Such a state has no single definite energy. If you measure the energy, you get one of the allowed values, E₁ or E₂, never anything in between, with probabilities |c₁|² and |c₂|² (which add to 1). Immediately after the measurement the particle is in the state that matches the result: the measurement has changed the state. Repeating the measurement at once gives the same answer. The same holds for position: before measurement, |ψ|² gives only probabilities; after detecting the particle at a point, its wave function is concentrated there.</p>
<p>This probabilistic character troubled many physicists, Einstein among them, who hoped for a deeper theory with definite values. Experiments since the 1980s on <b>entanglement</b> (Chapter 41) have ruled out the simplest such theories: as far as we can tell, the randomness of quantum measurement is a fundamental feature of nature.</p>

<h4>Common mistakes</h4>
<ul>
<li><b>Reading ψ itself as a probability.</b> The probability density is |ψ|², and probabilities come from integrating it over a range.</li>
<li><b>Using E<sub>n</sub> ∝ n for a box.</b> It is n² for a box, (n + ½) for an oscillator, and −1/n² for hydrogen.</li>
<li><b>Starting the box at n = 0.</b> n = 0 gives ψ = 0 everywhere, which is no particle at all. The oscillator, though, does start at n = 0.</li>
<li><b>Forgetting the factor 2 in the exponent</b> of e<sup>−2κL</sup>, or using U₀ instead of U₀ − E in κ.</li>
<li><b>Thinking a tunneling particle loses energy</b> in the barrier. It emerges with the same energy, just smaller probability.</li>
</ul>

<h4>Check yourself</h4>
<ul>
<li>A box is made twice as wide. What happens to the ground-state energy? (It falls to a quarter.)</li>
<li>For the n = 2 state of a box, where is the probability of finding the particle zero?</li>
<li>Why does a proton tunnel through a given barrier far less readily than an electron with the same energy?</li>
<li>Why does a vibrating molecule absorb at one main frequency, while a particle in a box can absorb a whole series of different frequencies?</li>
<li>If a measurement finds the energy E₂, what will a second energy measurement a moment later give?</li>
</ul>

<h4>Summary</h4>
<ul>
<li>|Ψ|² dx is a probability; ∫|Ψ|² dx = 1. Stationary states: Ψ = ψ(x)e<sup>−iEt/ħ</sup> with −(ħ²/2m)ψ″ + Uψ = Eψ.</li>
<li>Box of width L: E<sub>n</sub> = n²h²/(8mL²), ψ<sub>n</sub> = √(2/L) sin(nπx/L), n = 1, 2, 3, …; nonzero ground-state energy.</li>
<li>Finite well: ψ decays as e<sup>−κx</sup> into the walls; lower energies than a rigid box; finitely many bound states.</li>
<li>Tunneling: T ≈ G e<sup>−2κL</sup>, κ = √[2m(U₀ − E)]/ħ. STM, alpha decay, fusion.</li>
<li>Harmonic oscillator: E<sub>n</sub> = (n + ½)ħω, equally spaced; zero-point energy ½ħω.</li>
<li>Measurement gives one allowed value with probability |c<sub>n</sub>|², and leaves the system in that state.</li>
</ul>
'''
open('qm.html', 'w', encoding='utf-8').write(html)
import re
print('qm.html', len(re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', html, flags=re.S).split()), 'words (rough)')
