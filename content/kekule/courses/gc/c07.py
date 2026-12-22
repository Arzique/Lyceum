from common import *
from chem import AW, NAME, SYM, Z, econf, ec_str, unpaired
import math, random

CH = dict(n=7, short='Electrons & Periodicity', title='Electronic Structure and Periodic Trends', color='#e879f9')

h, c, NA = 6.626e-34, 2.998e8, 6.022e23
IE1 = [1312, 2372, 520, 899, 801, 1086, 1402, 1314, 1681, 2081, 496, 738, 578, 787, 1012, 1000, 1251, 1521, 419, 590, 633, 659, 651, 653, 717, 762, 760, 737, 746, 906, 579, 762, 947, 941, 1140, 1351, 403, 550]
RAD = {'H': 37, 'Li': 152, 'Be': 112, 'B': 85, 'C': 77, 'N': 75, 'O': 73, 'F': 72, 'Na': 186, 'Mg': 160, 'Al': 143, 'Si': 118, 'P': 110, 'S': 103, 'Cl': 99, 'K': 227, 'Ca': 197, 'Ga': 135, 'Ge': 122, 'As': 120, 'Se': 119, 'Br': 114, 'Rb': 248, 'Sr': 215, 'In': 167, 'Sn': 140, 'Te': 142, 'I': 133, 'Cs': 265, 'Ba': 222}
EN = {'H': 2.20, 'Li': 0.98, 'Be': 1.57, 'B': 2.04, 'C': 2.55, 'N': 3.04, 'O': 3.44, 'F': 3.98, 'Na': 0.93, 'Mg': 1.31, 'Al': 1.61, 'Si': 1.90, 'P': 2.19, 'S': 2.58, 'Cl': 3.16, 'K': 0.82, 'Ca': 1.00, 'Ga': 1.81, 'Ge': 2.01, 'As': 2.18, 'Se': 2.55, 'Br': 2.96, 'Rb': 0.82, 'Sr': 0.95, 'I': 2.66, 'Cs': 0.79, 'Ba': 0.89}
IONR = [('Li^+', 76), ('Na^+', 102), ('K^+', 138), ('Rb^+', 152), ('Mg^2+', 72), ('Ca^2+', 100), ('Sr^2+', 118), ('Ba^2+', 135), ('Al^3+', 54), ('F^-', 133), ('Cl^-', 181), ('Br^-', 196), ('I^-', 220), ('O^2-', 140), ('S^2-', 184), ('N^3-', 146)]
ISOEL = [['N^3-', 'O^2-', 'F^-', 'Ne', 'Na^+', 'Mg^2+', 'Al^3+'], ['P^3-', 'S^2-', 'Cl^-', 'Ar', 'K^+', 'Ca^2+', 'Sc^3+'], ['Se^2-', 'Br^-', 'Kr', 'Rb^+', 'Sr^2+']]
def ie(e): return IE1[Z[e] - 1]

def fig_spectrum():
    s = txt(20, 24, 'The electromagnetic spectrum', 'ti', 'start')
    bands = [('γ rays', 1e-12), ('X rays', 1e-10), ('UV', 1e-8), ('visible', 5e-7), ('infrared', 1e-5), ('microwave', 1e-2), ('radio', 1)]
    x0, x1 = 40, 600
    X = lambda lam: x0 + (math.log10(lam) + 13) / 14 * (x1 - x0)
    s += ln(x0, 90, x1, 90, 'ax')
    for e in range(-12, 1, 2): s += ln(X(10 ** e), 86, X(10 ** e), 94, 'ax') + txt(X(10 ** e), 110, '10^{%d}' % e, 'sm')
    s += txt(x1, 128, 'wavelength (m)', 'sm', 'end')
    for nm, lam in bands: s += txt(X(lam), 72, nm, 'sm')
    gx0, gx1 = X(3.8e-7), X(7.5e-7)
    s += '<defs><linearGradient id="vis" x1="0" x2="1"><stop offset="0" stop-color="#8b5cf6"/><stop offset=".25" stop-color="#3b82f6"/><stop offset=".45" stop-color="#22c55e"/><stop offset=".65" stop-color="#eab308"/><stop offset=".8" stop-color="#f97316"/><stop offset="1" stop-color="#ef4444"/></linearGradient></defs>'
    s += '<rect x="160" y="145" width="320" height="22" fill="url(#vis)" rx="4"/>' + txt(160, 185, '400 nm', 'sm', 'start') + txt(480, 185, '700 nm', 'sm', 'end') + txt(320, 185, 'visible light', 'sm')
    s += ln(gx0, 94, 160, 145, 'b2', ' style="stroke-dasharray:3 3"') + ln(gx1, 94, 480, 145, 'b2', ' style="stroke-dasharray:3 3"')
    s += arrow(200, 205, 60, 205, 'b2', '#fb7185', 6) + txt(205, 209, 'higher energy and frequency', 'sm', 'start')
    return svg(640, 220, 'Electromagnetic spectrum', s)

def fig_bohr():
    s = txt(20, 24, 'Energy levels of the hydrogen atom', 'ti', 'start')
    Y = lambda n: 50 + 160 / n
    for n in range(1, 7):
        E = -13.6 / n / n; y = Y(n)
        s += ln(90, y, 560, y, 'b2') + (txt(80, y + 4, 'n = %d' % n, 'sm', 'end') + txt(570, y + 4, ('%.2f eV' % E).replace('-', '−'), 'sm', 'start') if n <= 4 else '')
    s += ln(90, 50, 560, 50, 'b2', ' style="stroke-dasharray:4 4"') + txt(80, 54, 'n = ∞', 'sm', 'end') + txt(570, 54, '0 eV', 'sm', 'start')
    for i, nn in enumerate([2, 3, 4, 5]): s += arrow(130 + i * 25, Y(nn), 130 + i * 25, Y(1) - 2, 'b2', '#a78bfa', 6)
    s += txt(168, 228, 'Lyman (UV)', 'sm')
    cols = ['#ef4444', '#22d3ee', '#3b82f6', '#8b5cf6']
    for i, nn in enumerate([3, 4, 5, 6]): s += arrow(300 + i * 25, Y(nn), 300 + i * 25, Y(2) - 2, 'b2', cols[i], 6)
    s += txt(340, Y(2) + 18, 'Balmer (visible)', 'sm')
    for i, nn in enumerate([4, 5, 6]): s += arrow(460 + i * 25, Y(nn), 460 + i * 25, Y(3) - 2, 'b2', '#f97316', 6)
    s += txt(485, Y(3) + 18, 'Paschen (IR)', 'sm')
    return svg(640, 240, 'Hydrogen atom energy levels and spectral series', s)

def fig_orbitals():
    s = txt(20, 24, 'Shapes of s, p and d orbitals (boundary surfaces)', 'ti', 'start')
    def lobe(cx, cy, ang, L=34, W=15, cls='lob'):
        a = math.radians(ang); dx, dy = math.cos(a), math.sin(a)
        x2, y2 = cx + dx * L * 2, cy + dy * L * 2
        return '<ellipse class="%s" cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" transform="rotate(%.1f %.1f %.1f)"/>' % (cls, cx + dx * L, cy + dy * L, L, W, ang, cx + dx * L, cy + dy * L)
    def axes(cx, cy):
        return ln(cx - 55, cy, cx + 55, cy, 'ax', ' style="opacity:.5"') + ln(cx, cy - 55, cx, cy + 55, 'ax', ' style="opacity:.5"')
    cx, cy = 70, 110
    s += axes(cx, cy) + '<circle class="lob" cx="%d" cy="%d" r="34"/>' % (cx, cy) + txt(cx, 190, 's (l = 0)', 'sm')
    for i, (ang, nm) in enumerate([(0, 'p_{x}'), (90, 'p_{y}')]):
        x = 190 + i * 120
        s += axes(x, cy) + lobe(x, cy, ang, 30, 13) + lobe(x, cy, ang + 180, 30, 13, 'lob2') + txt(x, 190, nm, 'sm')
    x = 430
    s += axes(x, cy) + ''.join(lobe(x, cy, a, 24, 11, 'lob' if k % 2 == 0 else 'lob2') for k, a in enumerate([45, 135, 225, 315])) + txt(x, 190, 'd_{xy}', 'sm')
    x = 560
    s += axes(x, cy) + lobe(x, cy, 90, 28, 11) + lobe(x, cy, 270, 28, 11) + '<ellipse class="lob2" cx="%d" cy="%d" rx="22" ry="8"/>' % (x, cy) + txt(x, 190, 'd_{z²}', 'sm')
    s += txt(320, 215, 'Blue and red lobes have opposite signs of the wavefunction; a node separates them.', 'sm')
    return svg(640, 228, 'Orbital shapes', s)

def fig_aufbau():
    s = txt(20, 24, 'Filling order (Aufbau): follow the diagonals', 'ti', 'start')
    rows = [['1s'], ['2s', '2p'], ['3s', '3p', '3d'], ['4s', '4p', '4d', '4f'], ['5s', '5p', '5d', '5f'], ['6s', '6p', '6d'], ['7s', '7p']]
    for i, row in enumerate(rows):
        for j, o in enumerate(row): s += txt(60 + j * 60, 55 + i * 26, o)
    for k in range(8):
        pts = [(i, k - i) for i in range(7) if 0 <= k - i < len(rows[i])]
        if len(pts) < 1: continue
        (i0, j0), (i1, j1) = pts[-1], pts[0]
        if (i0, j0) == (i1, j1): continue
    order = '1s 2s 2p 3s 3p 4s 3d 4p 5s 4d 5p 6s 4f 5d 6p 7s 5f 6d 7p'.split()
    for k in range(1, 9):
        cells = [(i, j) for i in range(7) for j in range(len(rows[i])) if i + j + 1 == k + j * 0 and False]
    # diagonals: n + l constant, higher n later
    for s_ in range(1, 9):
        cells = [(i, j) for i in range(7) for j in range(len(rows[i])) if (i + 1) + j == s_]
        if len(cells) >= 2:
            (ia, ja), (ib, jb) = max(cells, key=lambda x: x[1]), min(cells, key=lambda x: x[1])
            s += '<g style="opacity:.55">' + arrow(60 + ja * 60 + 16, 55 + ia * 26 - 12, 60 + jb * 60 - 16, 55 + ib * 26 + 2, 'b2', '#fbbf24', 6) + '</g>'
    s += txt(320, 60, 'Order:', 'sm', 'start')
    for i in range(0, len(order), 7): s += txt(320, 80 + i // 7 * 20, ' '.join(order[i:i + 7]), 'mono', 'start')
    s += txt(320, 160, 'Rule: lower n + l fills first;', 'sm', 'start') + txt(320, 176, 'for equal n + l, lower n first.', 'sm', 'start')
    return svg(640, 240, 'Aufbau filling order diagram', s)

def fig_ie():
    p = Plot(70, 40, 500, 160, (0, 39), (0, 2500))
    p.axes('atomic number Z', 'first ionization energy (kJ/mol)', xt=(2, 10, 18, 36), yt=(0, 500, 1000, 1500, 2000, 2500))
    p.poly([(i + 1, v) for i, v in enumerate(IE1)], '#e879f9', 1.8)
    for z in (2, 10, 18, 36): p.dot(z, IE1[z - 1], '#fbbf24'); p.label(z, IE1[z - 1], SYM[z - 1], 'sm', 'middle', 0, -8)
    for z in (3, 11, 19, 37): p.dot(z, IE1[z - 1], '#38bdf8'); p.label(z, IE1[z - 1], SYM[z - 1], 'sm', 'middle', 0, 16)
    s = txt(20, 24, 'First ionization energy across the first four periods', 'ti', 'start') + p.s
    s += txt(p.X(6.5), p.Y(330), 'dips at B and O', 'sm') + arrow(p.X(6.5), p.Y(450), p.X(6.2), p.Y(700), 'b2', None, 5)
    return svg(620, 250, 'First ionization energy versus atomic number', s)

def lesson():
    L = md('''
Why do sodium and potassium behave alike? Why does chlorine grab electrons while argon ignores them? The answers lie in how electrons are arranged in atoms, and that arrangement was worked out by studying light. This chapter follows the path from light and line spectra to the quantum-mechanical atom, then uses orbitals and electron configurations to explain the periodic table and its trends in size, ionization energy and electron affinity.

## 1. Light as a wave
Light is electromagnetic radiation, a wave with **wavelength** λ (distance between crests) and **frequency** ν (crests passing per second, in s^{−1} = Hz). All light travels at c = 2.998 × 10^{8} m/s in vacuum, so

<p class="mono" style="text-align:center">c = λν</p>

Long wavelength means low frequency. Visible light spans about 400 nm (violet) to 700 nm (red).
''')
    L += fig(fig_spectrum(), '**Figure 1.** Visible light is a narrow slice of the electromagnetic spectrum. Shorter wavelengths carry more energy per photon.')
    L += md('''
## 2. Light as particles: quantization
Two observations could not be explained by waves. Max Planck (1900) explained the colors of glowing hot objects by assuming energy is emitted only in whole-number multiples of a **quantum**, E = hν, with **Planck's constant** h = 6.626 × 10^{−34} J·s. Einstein (1905) explained the **photoelectric effect**, the ejection of electrons from a metal by light: no electrons come out below a threshold frequency, however bright the light, and above it the electrons' kinetic energy rises with frequency, not intensity. Light comes in packets, **photons**, each with

<p class="mono" style="text-align:center">E_{photon} = hν = hc/λ</p>

The photoelectric equation is KE_{electron} = hν − Φ, where Φ is the metal's work function (the minimum energy to remove an electron).

## 3. Line spectra and the Bohr model
Hot hydrogen gas emits light at only a few wavelengths, a **line spectrum**. Niels Bohr (1913) explained it by letting the electron occupy only certain circular orbits with fixed energies:

<p class="mono" style="text-align:center">E_{n} = −2.178 × 10^{−18} J (1/n^{2}),   n = 1, 2, 3, …</p>

When the electron drops from a higher level to a lower one, the atom emits a photon whose energy equals the difference: ΔE = −2.178 × 10^{−18} J (1/n_{f}^{2} − 1/n_{i}^{2}). Absorption is the reverse. The lowest level, n = 1, is the **ground state**; others are **excited states**. Removing the electron entirely (n = ∞) takes 2.178 × 10^{−18} J per atom, 1312 kJ/mol, hydrogen's ionization energy.
''')
    L += fig(fig_bohr(), '**Figure 2.** Transitions down to n = 1 give ultraviolet lines (Lyman series); down to n = 2, the four visible Balmer lines; down to n = 3, infrared (Paschen).')
    L += md('''
The Bohr model works only for one-electron species (H, He^{+}, Li^{2+}), but its key idea, quantized energy levels, survives.

## 4. Matter waves and uncertainty
Louis de Broglie proposed that moving particles have wavelengths, λ = h/(mv). For an electron moving at 10^{6} m/s, λ = 0.73 nm, comparable to atomic sizes, and electron diffraction confirmed it. For a baseball the wavelength is far too small to notice. **Heisenberg's uncertainty principle** says we cannot know both an electron's position and momentum precisely at once, so we cannot draw its path; we can only give the probability of finding it in a region of space.

## 5. Quantum numbers and orbitals
Schrödinger's equation treats the electron as a wave; its solutions, **orbitals**, describe where the electron is likely to be found. Each orbital is labeled by three quantum numbers, and each electron by a fourth:
''')
    L += table(['Quantum number', 'Allowed values', 'Describes'], [
        ['principal n', '1, 2, 3, …', 'shell: size and energy'], ['angular momentum l', '0 to n − 1 (s, p, d, f for 0, 1, 2, 3)', 'subshell: shape'],
        ['magnetic m_{l}', '−l to +l (2l + 1 values)', 'orientation; number of orbitals in the subshell'], ['spin m_{s}', '+½ or −½', 'electron spin']])
    L += md('''
So shell n has n subshells and n^{2} orbitals: n = 2 has one 2s and three 2p orbitals. An s subshell holds 2 electrons, p 6, d 10, f 14.
''')
    L += fig(fig_orbitals(), '**Figure 3.** An s orbital is spherical; p orbitals are dumbbells along the x, y and z axes; most d orbitals have four lobes. Larger n gives larger orbitals with more nodes.')
    L += md('''
## 6. Electron configurations
In atoms with more than one electron, subshells within a shell have different energies (s < p < d < f) because outer electrons are **shielded** from the nucleus by inner ones, and s electrons penetrate closer to the nucleus. Three rules give the ground-state configuration:
- **Aufbau principle**: fill orbitals from lowest energy up (Figure 4).
- **Pauli exclusion principle**: no two electrons in an atom share all four quantum numbers, so an orbital holds at most two electrons, with opposite spins.
- **Hund's rule**: in a set of equal-energy orbitals, electrons occupy separate orbitals with parallel spins before pairing.
''')
    L += fig(fig_aufbau(), '**Figure 4.** The diagonal rule. Reading the periodic table left to right gives the same order: the s block (groups 1 and 2), d block (transition metals), p block (groups 13 to 18) and f block.')
    L += md('''
Examples: N is 1s^{2}2s^{2}2p^{3} with three unpaired 2p electrons; Fe is [Ar]4s^{2}3d^{6}, using the noble-gas core [Ar] = 1s^{2}2s^{2}2p^{6}3s^{2}3p^{6}. The electrons beyond the core in the highest shell are **valence electrons**; they determine chemistry, which is why group members behave alike.

Exceptions: Cr is [Ar]4s^{1}3d^{5} and Cu is [Ar]4s^{1}3d^{10}, because half-filled and filled d subshells are especially stable (likewise Mo and Ag).

**Ions**: main-group ions gain or lose electrons to reach a noble-gas configuration. Transition metals lose their **4s electrons before 3d**: Fe^{2+} is [Ar]3d^{6}, not [Ar]4s^{2}3d^{4}. An atom or ion with unpaired electrons is **paramagnetic** (attracted to a magnet); with all electrons paired it is **diamagnetic**.

## 7. Periodic trends
**Effective nuclear charge** Z_{eff} ≈ Z − S (S = shielding by inner electrons) is the net pull felt by valence electrons. It rises across a period (protons are added, but electrons in the same shell shield each other poorly) and changes little down a group.
- **Atomic radius** decreases across a period (higher Z_{eff}) and increases down a group (more shells).
- **Ionic radius**: cations are smaller than their atoms (fewer electrons, often a whole shell gone); anions are larger. In an **isoelectronic series** (same number of electrons), more protons means smaller: O^{2−} > F^{−} > Na^{+} > Mg^{2+}.
- **Ionization energy** (energy to remove an electron from the gas-phase atom) increases across a period and decreases down a group. Two dips: B < Be (the 2p electron is higher in energy than 2s) and O < N (the first paired 2p electron is easier to remove).
- **Successive ionization energies** rise slowly until the valence electrons are gone, then jump enormously: Mg's IE_{3} is five times its IE_{2}, because the third electron comes from the core.
- **Electron affinity** (energy change when a gas atom gains an electron) is most negative for the halogens; noble gases and Group 2 do not want extra electrons.
- **Metallic character** increases down a group and decreases across a period.
''')
    L += fig(fig_ie(), '**Figure 5.** Ionization energy peaks at the noble gases and drops to a minimum at each alkali metal, where a new shell begins. The small dips at B and O come from subshell structure.')
    L += ex('Photon energy', 'What is the energy of one photon of 532 nm green laser light, and of a mole of them?',
            'E = hc/λ = (6.626 × 10^{−34})(2.998 × 10^{8})/(532 × 10^{−9}) = **3.73 × 10^{−19} J** per photon; × 6.022 × 10^{23} = **225 kJ/mol**, comparable to bond energies.')
    L += ex('A Balmer line', 'What wavelength is emitted when hydrogen\'s electron drops from n = 4 to n = 2?',
            'ΔE = −2.178 × 10^{−18}(1/4 − 1/16) = −4.084 × 10^{−19} J. λ = hc/|ΔE| = 4.86 × 10^{−7} m = **486 nm**, the blue-green Balmer line.')
    L += ex('Quantum numbers', 'Which set is not allowed: (3, 2, −2, +½), (2, 2, 0, −½), (4, 0, 0, +½)?', '**(2, 2, 0, −½)**: l must be less than n, so for n = 2, l can only be 0 or 1.')
    L += ex('Configurations', 'Write configurations for S, Co^{3+} and Se^{2−}, and say which are paramagnetic.',
            'S: [Ne]3s^{2}3p^{4}, two unpaired electrons, **paramagnetic**. Co is [Ar]4s^{2}3d^{7}; remove 4s first, then one 3d: Co^{3+} is [Ar]3d^{6}, four unpaired, **paramagnetic**. Se^{2−}: [Ar]4s^{2}3d^{10}4p^{6} = [Kr], **diamagnetic**.')
    L += ex('Trends', 'Order Mg, Na, P, Cl by ionization energy, and K^{+}, Cl^{−}, S^{2−}, Ca^{2+} by radius.',
            'Same period, IE increases left to right: **Na < Mg < P < Cl**. The ions are isoelectronic (18 electrons); more protons pull tighter: **Ca^{2+} < K^{+} < Cl^{−} < S^{2−}**.')
    L += md('''
## 8. Common mistakes
- Removing 3d electrons before 4s when forming transition-metal cations.
- Forgetting that λ must be in meters in E = hc/λ (convert nm × 10^{−9}).
- Thinking brighter light ejects faster photoelectrons. Intensity changes the number of electrons; frequency changes their energy.
- Allowing l = n or |m_{l}| > l.
- Saying atomic radius increases across a period because Z increases. More protons pull the same shell in tighter.
- Pairing electrons in a p or d set before each orbital has one (Hund's rule).

## 9. Check yourself
- A radio station broadcasts at 98.5 MHz. What is the wavelength?
- How many orbitals have n = 4? How many electrons can have n = 3, l = 2?
- Write the configuration of Mn^{2+}. How many unpaired electrons does it have?
- Why is the second ionization energy of Na so much larger than its first, while Mg's big jump comes at the third?
- Which is larger: Fe^{2+} or Fe^{3+}? S or S^{2−}?

## Summary
- c = λν; E = hν = hc/λ; photoelectric effect: KE = hν − Φ.
- Hydrogen: E_{n} = −2.178 × 10^{−18} J/n^{2}; emitted photon energy = energy difference between levels.
- de Broglie λ = h/mv. Orbitals: n, l (0 to n − 1), m_{l} (−l to +l), m_{s} (±½).
- Aufbau, Pauli, Hund. Cr and Cu exceptions. Transition metals lose ns electrons first.
- Across a period: radius ↓, IE ↑, EN ↑. Down a group: radius ↑, IE ↓. Isoelectronic: more protons, smaller.
''')
    return L

CARDS = [
    ('c = ?', 'λν (2.998 × 10<sup>8</sup> m/s)'),
    ('Photon energy', 'E = hν = hc/λ; h = 6.626 × 10<sup>−34</sup> J·s'),
    ('Hydrogen energy levels', 'E<sub>n</sub> = −2.178 × 10<sup>−18</sup> J / n<sup>2</sup>'),
    ('de Broglie wavelength', 'λ = h/(mv)'),
    ('Allowed l values', '0 to n − 1 (s, p, d, f = 0, 1, 2, 3)'),
    ('Orbitals in shell n', 'n<sup>2</sup>; electrons 2n<sup>2</sup>'),
    ('Pauli exclusion principle', 'No two electrons share all four quantum numbers; max 2 per orbital, opposite spins'),
    ('Hund\'s rule', 'Fill degenerate orbitals singly with parallel spins before pairing'),
    ('Cr and Cu configurations', '[Ar]4s<sup>1</sup>3d<sup>5</sup> and [Ar]4s<sup>1</sup>3d<sup>10</sup>'),
    ('Which electrons leave first from a transition metal?', 'ns (4s) before (n−1)d'),
    ('Atomic radius trend', 'Decreases across a period, increases down a group'),
    ('Ionization energy trend', 'Increases across a period, decreases down a group (dips at group 13 and 16)'),
    ('Isoelectronic series radius', 'More protons → smaller'),
    ('Paramagnetic', 'Has unpaired electrons; attracted into a magnetic field'),
    ('Balmer series', 'Hydrogen emission ending at n = 2; visible lines'),
]

def bank(B, n):
    def light(r):
        k = r.choice(['lnu', 'nul', 'Elam', 'lamE', 'mol', 'count'])
        lam = r.choice([r.uniform(1e-10, 1e-8), r.uniform(1e-7, 4e-7), r.uniform(4e-7, 7e-7), r.uniform(7e-7, 1e-4), r.uniform(1e-3, 3)])
        lam = float(sig(lam, 3).replace(' × 10<sup>', 'e').replace('</sup>', '').replace('−', '-')) if '×' in sig(lam, 3) else round(lam, 6)
        nu = c / lam; E = h * nu
        if k == 'lnu': return fill('What is the frequency (s<sup>−1</sup>) of light with λ = %s m? (Write e.g. 5.6e14.)' % sig(lam, 3), [repr(nu)], 'ν = c/λ = 2.998 × 10<sup>8</sup>/%s = %s s<sup>−1</sup>.' % (sig(lam, 3), sig(nu, 3)), tol=0.01)
        if k == 'nul':
            nu2 = float('%.3g' % nu); return fill('What is the wavelength (m) of radiation with ν = %s s<sup>−1</sup>?' % sig(nu2, 3), [repr(c / nu2)], 'λ = c/ν = %s m.' % sig(c / nu2, 3), tol=0.01)
        if k == 'Elam':
            nm = r.randint(150, 900); v = h * c / (nm * 1e-9)
            return fill('What is the energy (J) of one photon of %d nm light?' % nm, [repr(v)], 'E = hc/λ = (6.626 × 10<sup>−34</sup>)(2.998 × 10<sup>8</sup>)/(%d × 10<sup>−9</sup>) = %s J.' % (nm, sig(v, 3)), tol=0.01)
        if k == 'lamE':
            EE = round(r.uniform(2.5, 9), 2) * 1e-19; v = h * c / EE * 1e9
            return fill('A photon has energy %s J. What is its wavelength in nm?' % sig(EE, 3), [repr(v)], 'λ = hc/E = %s m = %s nm.' % (sig(v * 1e-9, 3), sig(v, 3)), tol=0.01)
        if k == 'mol':
            nm = r.randint(150, 900); v = h * c / (nm * 1e-9) * NA / 1000
            return fill('What is the energy (kJ) of one mole of photons of %d nm light?' % nm, [repr(v)], 'E per photon = hc/λ = %s J; × 6.022 × 10<sup>23</sup> = %s kJ/mol.' % (sig(h * c / (nm * 1e-9), 3), sig(v, 3)), tol=0.01)
        nm = r.randint(300, 1100); Etot = round(r.uniform(.1, 50), 2); v = Etot / (h * c / (nm * 1e-9))
        return fill('A %d nm laser pulse delivers %.2f J. How many photons does it contain? (Write e.g. 2.5e18.)' % (nm, Etot), [repr(v)], 'Each photon: %s J; %.2f / that = %s photons.' % (sig(h * c / (nm * 1e-9), 3), Etot, sig(v, 3)), tol=0.01)
    B.add('g7_light', n, 'Wavelength, frequency and photon energy', light, 60)['rush'] = True

    def bohr(r):
        nf = r.choice([1, 2, 2, 3]); ni = r.randint(nf + 1, nf + 5); dE = 2.178e-18 * (1 / nf ** 2 - 1 / ni ** 2); lam = h * c / dE
        k = r.choice(['lam', 'E', 'region', 'abs'])
        if k == 'lam': return fill('What wavelength (nm) does a hydrogen atom emit when its electron drops from n = %d to n = %d?' % (ni, nf), [repr(lam * 1e9)], 'ΔE = 2.178 × 10<sup>−18</sup>(1/%d − 1/%d) = %s J; λ = hc/ΔE = %s nm.' % (nf * nf, ni * ni, sig(dE, 4), sig(lam * 1e9, 4)), tol=0.005)
        if k == 'E': return fill('How much energy (J) must a hydrogen atom absorb to move its electron from n = %d to n = %d? (Write e.g. 4.09e-19.)' % (nf, ni), [repr(dE)], 'ΔE = 2.178 × 10<sup>−18</sup>(1/%d − 1/%d) = %s J.' % (nf * nf, ni * ni, sig(dE, 4)), tol=0.005)
        if k == 'region':
            reg = 'ultraviolet' if lam < 400e-9 else ('visible' if lam < 700e-9 else 'infrared')
            return mc('In which region of the spectrum is the photon emitted when hydrogen\'s electron falls from n = %d to n = %d?' % (ni, nf), reg, [x for x in ['ultraviolet', 'visible', 'infrared', 'X ray'] if x != reg], 'λ = %s nm. Transitions to n = 1 are UV, to n = 2 mostly visible, to n = 3 infrared.' % sig(lam * 1e9, 3))
        n0 = r.choice([1, 2]); v = 2.178e-18 / n0 ** 2 * NA / 1000
        return fill('How much energy (kJ/mol) is needed to ionize hydrogen atoms whose electrons are in n = %d?' % n0, [repr(v)], 'From n = %d to n = ∞: 2.178 × 10<sup>−18</sup>/%d J per atom × 6.022 × 10<sup>23</sup> = %s kJ/mol.' % (n0, n0 * n0, sig(v, 4)), tol=0.005)
    B.add('g7_bohr', n, 'Hydrogen spectrum (Bohr model)', bohr, 60)['rush'] = True

    def debroglie(r):
        k = r.choice(['e', 'ball', 'pe'])
        if k == 'e':
            v = r.choice([1e5, 5e5, 1e6, 2.2e6, 3e6, 7e6]); lam = h / (9.109e-31 * v)
            return fill('What is the de Broglie wavelength (nm) of an electron (9.109 × 10<sup>−31</sup> kg) moving at %s m/s?' % sig(v, 2), [repr(lam * 1e9)], 'λ = h/mv = 6.626 × 10<sup>−34</sup>/(9.109 × 10<sup>−31</sup> × %s) = %s m.' % (sig(v, 2), sig(lam, 3)), tol=0.01)
        if k == 'ball':
            m = round(r.uniform(.05, .5), 3); v = r.randint(10, 50); lam = h / (m * v)
            return fill('What is the de Broglie wavelength (m) of a %.3f kg ball moving at %d m/s? (Write e.g. 4.1e-34.)' % (m, v), [repr(lam)], 'λ = h/mv = %s m, far too small to detect.' % sig(lam, 3), tol=0.01)
        f0 = round(r.uniform(4.5, 12), 2) * 1e14; nu = f0 * r.uniform(1.2, 2.5); nu = float('%.3g' % nu); KE = h * (nu - f0)
        return fill('A metal has a threshold frequency of %s s<sup>−1</sup>. What is the maximum kinetic energy (J) of electrons ejected by light of frequency %s s<sup>−1</sup>?' % (sig(f0, 3), sig(nu, 3)), [repr(KE)], 'KE = h(ν − ν<sub>0</sub>) = 6.626 × 10<sup>−34</sup> × %s = %s J.' % (sig(nu - f0, 3), sig(KE, 3)), tol=0.02)
    B.add('g7_wave', n, 'Matter waves and the photoelectric effect', debroglie, 40, lv=2)

    def qn(r):
        k = r.choice(['valid', 'count', 'count2', 'label'])
        if k == 'valid':
            nn = r.randint(1, 5); l = r.randint(0, nn - 1); ml = r.randint(-l, l); ms = r.choice(['+½', '−½'])
            good = (nn, l, ml, ms)
            bads = []
            if nn <= 4: bads.append((nn, nn, 0, ms))
            bads.append((nn, l, l + 1, ms)); bads.append((nn + 1, -1 if l == 0 else l, 0, ms)); bads.append((0, 0, 0, ms)); bads.append((nn, l, ml, '+1'))
            r.shuffle(bads); f = lambda t: '(%s, %s, %s, %s)' % t
            if r.random() < .5:
                return mc('Which set of quantum numbers (n, l, m<sub>l</sub>, m<sub>s</sub>) is allowed?', f(good), [f(b) for b in bads[:3]], 'Rules: n ≥ 1; 0 ≤ l ≤ n − 1; −l ≤ m<sub>l</sub> ≤ l; m<sub>s</sub> = ±½.')
            b = bads[0]
            return mc('Which set of quantum numbers (n, l, m<sub>l</sub>, m<sub>s</sub>) is NOT allowed?', f(b), [f(good)] + [f((x, y, 0, '+½')) for x, y in [(nn + 1, 0), (3, 2), (2, 1)] if (x, y) != (b[0], b[1])][:2], 'Rules: 0 ≤ l ≤ n − 1, −l ≤ m<sub>l</sub> ≤ l, m<sub>s</sub> = ±½. %s breaks one of them.' % f(b))
        if k == 'count':
            nn = r.randint(1, 6); kind = r.choice(['orbitals', 'electrons', 'subshells'])
            v = {'orbitals': nn * nn, 'electrons': 2 * nn * nn, 'subshells': nn}[kind]
            return mc('How many %s are in the n = %d shell?' % (kind, nn), str(v), [str(x) for x in {nn, nn * nn, 2 * nn * nn, 2 * nn, nn + 1, nn + 2, 4 * nn} if x != v], 'Shell n has n subshells, n<sup>2</sup> orbitals and 2n<sup>2</sup> electrons.', sort='num')
        if k == 'count2':
            nn = r.randint(2, 5); l = r.randint(1, min(3, nn - 1)); v = 2 * (2 * l + 1)
            return mc('What is the maximum number of electrons with n = %d and l = %d?' % (nn, l), str(v), [str(x) for x in [2 * l + 1, 2 * nn * nn, nn * nn, 2, 2 * l] if x != v], 'l = %d is a %s subshell: %d orbitals × 2 electrons = %d.' % (l, 'spdf'[l], 2 * l + 1, v), sort='num')
        nn = r.randint(2, 6); l = r.randint(0, min(3, nn - 1))
        return mc('Which subshell has n = %d, l = %d?' % (nn, l), '%d%s' % (nn, 'spdf'[l]), ['%d%s' % (nn, 'spdf'[x]) for x in range(4) if x != l][:2] + ['%d%s' % (nn + 1, 'spdf'[l])], 'l = 0, 1, 2, 3 are s, p, d, f.')
    B.add('g7_qn', n, 'Quantum numbers and orbitals', qn, 60)['rush'] = True

    def config(r):
        z = r.randint(3, 38); e = SYM[z - 1]
        ch = 0
        if r.random() < .35:
            if 21 <= z <= 30: ch = r.choice([2, 3]) if e not in ('Zn', 'Sc', 'Cu') else {'Zn': 2, 'Sc': 3, 'Cu': r.choice([1, 2])}[e]
            elif e in ('Na', 'K', 'Li', 'Rb'): ch = 1
            elif e in ('Mg', 'Ca', 'Sr', 'Be'): ch = 2
            elif e in ('O', 'S', 'Se'): ch = -2
            elif e in ('F', 'Cl', 'Br'): ch = -1
            elif e in ('N', 'P'): ch = -3
            elif e == 'Al': ch = 3
        conf = econf(z, ch); right = ec_str(conf, html=True)
        sp = e + ('' if ch == 0 else '<sup>%s%s</sup>' % (abs(ch) if abs(ch) > 1 else '', '+' if ch > 0 else '−'))
        wr = []
        if ch > 0 and 21 <= z <= 30:
            # remove d first (wrong)
            c0 = econf(z); cc = [list(x) for x in c0]; rem = ch
            for x in reversed(cc):
                if x[0].endswith('d') and rem:
                    t = min(rem, x[1]); x[1] -= t; rem -= t
            for x in cc:
                if x[0] == '4s' and rem: x[1] -= rem
            wr.append(ec_str([x for x in cc if x[1] > 0], html=True))
        wr.append(ec_str(econf(z), html=True) if ch else ec_str(econf(z + 1), html=True))
        wr.append(ec_str(econf(z - 1, 0), html=True))
        if e in ('Cr', 'Cu', 'Mo', 'Ag') and ch == 0:
            cc = [list(x) for x in econf(z - 1)] ; wr.insert(0, ec_str([[o, (2 if o.endswith('s') and o == ('4s' if z < 36 else '5s') else k)] for o, k in econf(z)], html=True).replace('4s<sup>1</sup>', '4s<sup>2</sup>'))
            wr[0] = wr[0].replace('3d<sup>5</sup>', '3d<sup>4</sup>').replace('3d<sup>10</sup>', '3d<sup>9</sup>')
        cc2 = [list(x) for x in conf]
        if cc2 and cc2[-1][1] > 1: cc2[-1][1] -= 1; cc2.append(['5s' if cc2[-1][0] == '4p' else '4s', 1]) if False else None
        wr = [w for w in dict.fromkeys(wr) if w != right]
        if len(wr) < 2: wr.append(ec_str(econf(z + 2), html=True))
        return mc('What is the ground-state electron configuration of %s?' % sp, right, wr, 'Fill by the Aufbau order (Hund and Pauli).%s%s Answer: %s.' % (' Cations of transition metals lose 4s electrons before 3d.' if ch > 0 and 21 <= z <= 30 else '', ' Cr and Cu (and Mo, Ag) take one s electron into the d subshell.' if e in ('Cr', 'Cu') else '', right))
    B.add('g7_config', n, 'Electron configurations', config, 70)['rush'] = True

    def unp(r):
        z = r.randint(3, 36); e = SYM[z - 1]; ch = 0
        if 21 <= z <= 30 and r.random() < .6: ch = r.choice([2, 3]) if e != 'Zn' else 2
        conf = econf(z, ch); u = unpaired(conf)
        sp = e + ('' if ch == 0 else '<sup>%d+</sup>' % ch)
        if r.random() < .5:
            return mc('How many unpaired electrons does a ground-state %s have?' % sp, str(u), [str(x) for x in range(0, 7) if x != u][:4] if u < 4 else [str(x) for x in range(1, 6) if x != u], 'Configuration %s; by Hund\'s rule %d electron%s unpaired.' % (ec_str(conf, html=True), u, ' is' if u == 1 else 's are'), sort='num')
        a = 'paramagnetic' if u else 'diamagnetic'
        return mc('Is %s paramagnetic or diamagnetic?' % sp, a, [x for x in ['paramagnetic', 'diamagnetic', 'neither; it is nonmagnetic'] if x != a], '%s: %d unpaired electron%s.' % (ec_str(conf, html=True), u, '' if u == 1 else 's'))
    B.add('g7_unpaired', n, 'Unpaired electrons and magnetism', unp, 50)

    def trend(r):
        k = r.choice(['rad', 'ie', 'en', 'ion', 'iso'])
        if k == 'rad':
            es = r.sample(list(RAD), 4)
            if len({RAD[x] for x in es}) < 4: return None
            big = max(es, key=lambda x: RAD[x]); w = r.choice(['largest', 'smallest']); tgt = big if w == 'largest' else min(es, key=lambda x: RAD[x])
            return mc('Which atom has the %s atomic radius?' % w, tgt, [x for x in es if x != tgt], 'Radius grows down a group and shrinks across a period. Values (pm): ' + ', '.join('%s %d' % (x, RAD[x]) for x in es) + '.')
        if k == 'ie':
            es = r.sample([SYM[i] for i in range(0, 38)], 4)
            if len({ie(x) for x in es}) < 4: return None
            w = r.choice(['highest', 'lowest']); tgt = (max if w == 'highest' else min)(es, key=ie)
            return mc('Which atom has the %s first ionization energy?' % w, tgt, [x for x in es if x != tgt], 'IE rises across a period and falls down a group. Values (kJ/mol): ' + ', '.join('%s %d' % (x, ie(x)) for x in es) + '.')
        if k == 'en':
            es = r.sample(list(EN), 4)
            if len({EN[x] for x in es}) < 4: return None
            tgt = max(es, key=lambda x: EN[x])
            return mc('Which atom is the most electronegative?', tgt, [x for x in es if x != tgt], 'Electronegativity rises toward fluorine (up and to the right). Pauling values: ' + ', '.join('%s %.2f' % (x, EN[x]) for x in es) + '.')
        if k == 'ion':
            es = r.sample(IONR, 4)
            if len({x[1] for x in es}) < 4: return None
            tgt = max(es, key=lambda x: x[1])
            return mc('Which ion is the largest?', cf(tgt[0]), [cf(x[0]) for x in es if x != tgt], 'Anions are larger than cations; down a group ions grow. Radii (pm): ' + ', '.join('%s %d' % (cf(x[0]), x[1]) for x in es) + '.')
        ser = r.choice(ISOEL); es = r.sample(ser, 4); order_ = [x for x in ser if x in es]
        w = r.choice(['largest', 'smallest']); tgt = order_[0] if w == 'largest' else order_[-1]
        return mc('These species are isoelectronic. Which is the %s?' % w, cf(tgt), [cf(x) for x in es if x != tgt], 'Same number of electrons: the one with the fewest protons is largest. From largest to smallest: ' + ' > '.join(cf(x) for x in order_) + '.')
    B.add('g7_trends', n, 'Periodic trends', trend, 70)['rush'] = True

    SIE = {'Na': [496, 4562, 6910, 9543], 'Mg': [738, 1451, 7733, 10543], 'Al': [578, 1817, 2745, 11577], 'Si': [787, 1577, 3232, 4356, 16091], 'Li': [520, 7298, 11815], 'Be': [899, 1757, 14849], 'B': [801, 2427, 3660, 25026], 'C': [1086, 2353, 4621, 6223, 37831], 'K': [419, 3052, 4420, 5877], 'Ca': [590, 1145, 4912, 6491]}
    GRP = {'Na': 1, 'Li': 1, 'K': 1, 'Mg': 2, 'Be': 2, 'Ca': 2, 'Al': 13, 'B': 13, 'Si': 14, 'C': 14}
    def sie(r):
        e = r.choice(list(SIE)); v = SIE[e]; g = GRP[e]
        st = ', '.join('IE<sub>%d</sub> = %s' % (i + 1, '{:,}'.format(x)) for i, x in enumerate(v))
        right = 'group %d' % g
        return mc('An element in period 2 or 3 (or 4) has these successive ionization energies (kJ/mol): %s. Which group is it in?' % st, right, ['group %d' % x for x in [1, 2, 13, 14, 15] if x != g][:3],
                  'The huge jump comes after the valence electrons are gone: here after IE<sub>%d</sub>, so it has %d valence electron%s (%s).' % ([1, 2, 3, 4][[1, 2, 13, 14].index(g)], [1, 2, 3, 4][[1, 2, 13, 14].index(g)], '' if g == 1 else 's', e))
    B.add('g7_sie', n, 'Successive ionization energies', sie, 10, lv=2)

    CON = [('Why is the first ionization energy of O lower than that of N?', 'O\'s fourth 2p electron is paired, and repulsion makes it easier to remove', ['O has a smaller nuclear charge', 'O\'s valence electron is in a higher shell', 'N is larger than O'], 'N is 2p<sup>3</sup> (all unpaired); in O the paired electron feels extra repulsion.'),
           ('Why is the first ionization energy of B lower than that of Be?', 'B\'s outermost electron is in a 2p orbital, higher in energy than 2s', ['B has fewer protons', 'B\'s electron is paired', 'Be is a metal'], '2p electrons are shielded by the 2s pair and penetrate less.'),
           ('Doubling the intensity of light above the threshold frequency on a metal', 'doubles the number of electrons ejected, not their energy', ['doubles the kinetic energy of each electron', 'has no effect on the current', 'lowers the threshold frequency'], 'Each photon ejects at most one electron; photon energy depends on frequency only.'),
           ('Which principle says two electrons in the same orbital must have opposite spins?', 'Pauli exclusion principle', ['Hund\'s rule', 'Aufbau principle', 'Heisenberg uncertainty principle'], 'No two electrons can share all four quantum numbers.'),
           ('Why do elements in the same group have similar chemistry?', 'They have the same valence-electron configuration', ['They have the same atomic mass', 'They have the same number of shells', 'They have the same effective nuclear charge'], 'Chemistry is driven by valence electrons, e.g. ns<sup>1</sup> for every alkali metal.'),
           ('Across period 3 from Na to Cl, atomic radius decreases mainly because', 'effective nuclear charge increases while electrons stay in the same shell', ['electrons are removed', 'the number of shells decreases', 'electron–electron repulsion increases'], 'Each added proton pulls the n = 3 electrons closer; same-shell electrons shield each other poorly.'),
           ('Which has the most negative electron affinity?', 'Cl', ['Ar', 'Mg', 'Na'], 'Halogens gain one electron to reach a noble-gas configuration; Cl\'s is the most negative of all elements (−349 kJ/mol).'),
           ('The Bohr model fails for which species?', 'He atom', ['H atom', 'He<sup>+</sup>', 'Li<sup>2+</sup>'], 'It only works for one-electron species; electron–electron repulsion is not included.')]
    def con(r):
        s_, a, w, e = r.choice(CON); return mc(s_, a, w, e)
    B.add('g7_concept', n, 'Explaining periodic behavior', con, 8)

DRILLS = {'econfig': []}
def _d():
    for z in range(1, 39):
        e = SYM[z - 1]
        for ch in ([0] + ([2, 3] if 21 <= z <= 30 and e not in ('Sc', 'Zn') else []) + ([1] if e in ('Na', 'K', 'Cu', 'Ag') else []) + ([-1] if e in ('F', 'Cl', 'Br') else []) + ([-2] if e in ('O', 'S', 'Se') else []) + ([2] if e in ('Zn', 'Mg', 'Ca') else [])):
            conf = econf(z, ch)
            ans = {ec_str(conf), ec_str(conf, sort_n=True), ec_str(conf, core=False), ec_str(conf, core=False, sort_n=True)}
            if ch < 0:
                # isoelectronic noble gas core
                for s_, zc in [('Ne', 10), ('Ar', 18), ('Kr', 36)]:
                    if z - ch == zc: ans.add('[%s]' % s_)
            sp = e + ('' if ch == 0 else '<sup>%s%s</sup>' % (abs(ch) if abs(ch) > 1 else '', '+' if ch > 0 else '−'))
            DRILLS['econfig'].append(drill('Configuration of %s (Z = %d)' % (sp, z), sorted(ans, key=len), 'Answer: %s.' % ec_str(conf, html=True)))
_d()

RANK = []
def _r():
    r = random.Random(71)
    for _ in range(16):
        es = r.sample(list(RAD), 4)
        if len({RAD[x] for x in es}) < 4 or min(abs(RAD[a] - RAD[b]) for a in es for b in es if a != b) < 4: continue
        o = sorted(es, key=lambda x: -RAD[x])
        RANK.append(rank('size', 'Order these atoms from largest to smallest radius.', o, ', '.join('%s %d pm' % (x, RAD[x]) for x in o) + '. Down a group: larger; across a period: smaller.', r))
    for ser in ISOEL:
        for _ in range(4):
            es = r.sample(ser, 4); o = [x for x in ser if x in es]
            RANK.append(rank('size', 'Order these isoelectronic species from largest to smallest.', [cf(x) for x in o], 'Same electron count: more protons pull the electrons in tighter.', r))
    for _ in range(16):
        es = r.sample([SYM[i] for i in range(0, 38) if SYM[i] not in ('He',)], 4)
        if min(abs(ie(a) - ie(b)) for a in es for b in es if a != b) < 25: continue
        o = sorted(es, key=lambda x: -ie(x))
        RANK.append(rank('ie', 'Order from highest to lowest first ionization energy.', o, ', '.join('%s %d' % (x, ie(x)) for x in o) + ' kJ/mol.', r))
    for _ in range(10):
        es = r.sample(list(EN), 4)
        if min(abs(EN[a] - EN[b]) for a in es for b in es if a != b) < .1: continue
        o = sorted(es, key=lambda x: -EN[x])
        RANK.append(rank('ie', 'Order from most to least electronegative.', o, 'Pauling values: ' + ', '.join('%s %.2f' % (x, EN[x]) for x in o) + '.', r))
_r()
