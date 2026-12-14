# builds atom.html: full chapter notes for Newton Physics 2, Ch 41 (3D Schrodinger equation, 3D box, hydrogen atom, Zeeman effect, spin, many-electron atoms, X-ray spectra, entanglement). Run from this folder.
from figs import *
import math

# ---------- Figure 1: radial probability ----------
b = t(20, 26, 'Hydrogen: radial probability distributions P(r)', 'ti')
ox, oy, w, hh = 70, 50, 580, 190
b += axes(ox, oy, w, hh, 'r / a₀', 'P(r)')
X = lambda r: ox + r / 20 * w
def P1s(r): return 4 * r * r * math.exp(-2 * r)
def P2s(r): return r * r * (2 - r) ** 2 * math.exp(-r) / 8
def P2p(r): return r ** 4 * math.exp(-r) / 24
def P3s(r): return r * r * (27 - 18 * r + 2 * r * r) ** 2 * math.exp(-2 * r / 3) * (4 / 19683)
for f, cls, lab, x0 in ((P1s, 'c1', '1s', 1), (P2s, 'c2', '2s', 5.2), (P2p, 'c3', '2p', 4), (P3s, 'ax', '3s', 13)):
    m = max(f(i * 0.02) for i in range(1, 1000))
    b += curve(lambda r, f=f, m=m: f(r) / m * 0.95 if f is P1s else f(r) / m * 0.55, 0, 20, X, lambda v: oy + hh - v * 170, 300, cls)
b += line(450, 60, 474, 60, 'c1') + t(480, 64, '1s: peak at a₀ (Bohr radius)', 'sm') + line(450, 78, 474, 78, 'c2') + t(480, 82, '2s: two humps, one node', 'sm') + line(450, 96, 474, 96, 'c3') + t(480, 100, '2p: one hump near 4a₀', 'sm') + line(450, 114, 474, 114, 'ax') + t(480, 118, '3s: three humps', 'sm')
for r in (2, 5, 10, 15):
    b += t(X(r), oy + hh + 16, str(r), 'sm', 'middle')
fig1 = fig(2, svg(740, 280, 'Graphs of radial probability against distance for the 1s, 2s, 2p and 3s states of hydrogen', b),
           'P(r) dr is the probability of finding the electron between r and r + dr from the nucleus. Instead of Bohr’s sharp orbits, each state is a cloud. The ground state is most likely at exactly the Bohr radius, and higher-n states spread farther out, with n − l − 1 nodes where P = 0. (Heights rescaled for comparison.)')

# ---------- Figure 2: space quantization ----------
b = t(20, 26, 'Space quantization for l = 2', 'ti')
cx, cy, R = 240, 160, 100
b += line(cx, cy + 120, cx, cy - 125, 'ax') + t(cx + 6, cy - 118, 'z (field direction)', 'sm')
Lmag = math.sqrt(6)
for m in (2, 1, 0, -1, -2):
    y = cy - m / Lmag * R
    xx = math.sqrt(max(0, R * R - (m / Lmag * R) ** 2))
    b += line(cx - xx, y, cx + xx, y, 'gr', '3 3') + '<ellipse class="gr" cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f"/>' % (cx, y, xx, xx * 0.18)
    b += arrow(cx, cy, cx + xx, y, 'c1', '#2dd4bf', 7)
    b += t(cx - R - 14, y + 4, 'm_l = %+d' % m if m else 'm_l = 0', 'sm', 'end')
b += '<circle class="gr" cx="%d" cy="%d" r="%d"/>' % (cx, cy, R)
b += t(420, 70, '|L| = √(l(l + 1)) ħ = √6 ħ', 'ti') + t(420, 94, 'L_z = m_l ħ, with m_l = −l … +l', 'sm')
b += t(420, 118, 'L can never point exactly along z:', 'sm') + t(420, 134, 'the largest L_z is 2ħ, less than √6 ħ.', 'sm')
b += t(420, 160, 'Only L<tspan baseline-shift="sub" font-size="8">z</tspan> is definite; L<tspan baseline-shift="sub" font-size="8">x</tspan> and L<tspan baseline-shift="sub" font-size="8">y</tspan> are not,', 'sm') + t(420, 176, 'so L lies somewhere on a cone.', 'sm')
for k in ('m_l', 'L_z'):
    b = b.replace(k, k[0] + '<tspan baseline-shift="sub" font-size="8">' + k[2:] + '</tspan>')
fig2 = fig(1, svg(720, 290, 'The angular momentum vector of length root six h-bar at five allowed angles to the z axis, on cones', b),
           'For l = 2 the angular momentum has magnitude √6 ħ, but its z component can only be 2ħ, ħ, 0, −ħ or −2ħ. The vector lies on one of five cones around the z axis. This restriction of the direction is called space quantization.')

# ---------- Figure 3: Zeeman ----------
b = t(20, 26, 'The normal Zeeman effect', 'ti')
b += t(110, 56, 'B = 0', 'sm', 'middle') + t(420, 56, 'B ≠ 0', 'sm', 'middle')
b += line(60, 100, 160, 100, 'c1') + t(54, 104, 'l = 1 (2p)', 'sm', 'end')
b += line(60, 230, 160, 230, 'c1') + t(54, 234, 'l = 0 (1s)', 'sm', 'end')
b += arrow(110, 104, 110, 226, 'c3', '#f472b6', 7) + t(118, 170, 'one line', 'sm')
b += line(160, 100, 340, 70, 'gr', '3 3') + line(160, 100, 340, 100, 'gr', '3 3') + line(160, 100, 340, 130, 'gr', '3 3') + line(160, 230, 340, 230, 'gr', '3 3')
for k, (y, m) in enumerate(((70, '+1'), (100, '0'), (130, '−1'))):
    b += line(340, y, 520, y, 'c1') + t(526, y + 4, 'm_l = %s' % m, 'sm')
    b += arrow(380 + k * 50, y + 4, 380 + k * 50, 226, 'c3', '#f472b6', 7)
b += line(340, 230, 520, 230, 'c1') + t(526, 234, 'm_l = 0', 'sm')
b += line(560, 70, 560, 100, 'ax') + t(566, 88, 'ΔE = μ_B B', 'sm')
b += t(340, 262, 'three lines, equally spaced', 'sm')
for k in ('m_l', 'μ_B'):
    b = b.replace(k, k[0] + '<tspan baseline-shift="sub" font-size="8">' + k[2:] + '</tspan>')
fig3 = fig(3, svg(720, 276, 'An energy-level diagram showing a 2p level splitting into three in a magnetic field, giving three spectral lines instead of one', b),
           'In a magnetic field the energy of a state depends on m<sub>l</sub>: U = m<sub>l</sub>μ<sub>B</sub>B. A p level splits into three, and the single 2p → 1s line becomes three closely spaced lines. Electron spin complicates the pattern in most real atoms (the anomalous Zeeman effect).')

# ---------- Figure 4: Moseley ----------
b = t(20, 26, 'Moseley’s law: X-ray Kα frequency and atomic number', 'ti')
ox, oy, w, hh = 80, 66, 540, 180
b += axes(ox, oy, w, hh, 'atomic number Z', '√f (10⁹ Hz^½)')
X = lambda Z: ox + Z / 50 * w
Y = lambda v: oy + hh - v / 2.5 * hh
k = math.sqrt(2.48e15) / 1e9
b += line(X(1), Y(0), X(50), Y(49 * k), 'c1')
for Z, sym in ((13, 'Al'), (20, 'Ca'), (26, 'Fe'), (29, 'Cu'), (42, 'Mo'), (47, 'Ag')):
    v = (Z - 1) * k
    b += circle(X(Z), Y(v), 4, 'dt2') + t(X(Z) - 8, Y(v) - 6, sym, 'sm', 'end')
for Z in (10, 20, 30, 40):
    b += t(X(Z), oy + hh + 16, str(Z), 'sm', 'middle')
for v in (1, 2):
    b += line(ox - 4, Y(v), ox, Y(v)) + t(ox - 8, Y(v) + 4, str(v), 'sm', 'end')
b += t(X(30), Y(0.6), 'straight line: √f ∝ (Z − 1)', 'sm')
fig4 = fig(4, svg(720, 290, 'A straight-line graph of the square root of X-ray K-alpha frequency against atomic number for several elements', b),
           'Moseley found that the square root of each element’s Kα X-ray frequency lies on a straight line against atomic number. An electron dropping from n = 2 to a vacancy in n = 1 sees the nuclear charge Z screened by the one remaining 1s electron, so E ≈ (Z − 1)²(10.2 eV). This ordered the periodic table by Z and revealed missing elements.')
fig4 = fig4.replace('Hz^½', 'Hz<tspan baseline-shift="super" font-size="8">½</tspan>')

# ---------- numbers ----------
muB = 5.788e-5
dE3 = muB * 2.0
ZCu = 29; EKa = 10.2 * (ZCu - 1) ** 2; lamKa = 1239.8 / EKa
Zeff_Li = math.sqrt(5.39 / 3.40)

html = f'''<h4>What this chapter is for</h4>
<p>Real atoms are three-dimensional and most have many electrons. This chapter extends the Schrödinger equation to three dimensions and applies it to the hydrogen atom, where it reproduces Bohr’s energies but replaces his orbits with probability clouds labelled by <b>quantum numbers</b>. Adding electron <b>spin</b> and the <b>Pauli exclusion principle</b> then explains the structure of every atom: why the periodic table has the shape it does, why some elements are inert and others reactive, and why the X-rays from each element have characteristic energies. The chapter ends with entanglement, the most puzzling and now most useful feature of quantum mechanics.</p>
<p>By the end you should be able to: find energies and degeneracies in a three-dimensional box; list the allowed quantum numbers n, l, m<sub>l</sub> and m<sub>s</sub> and the magnitudes of orbital angular momentum and its z component; describe the hydrogen wave functions; calculate Zeeman splittings; write electron configurations and explain the periodic table; use Moseley’s law; and describe what entanglement means.</p>

<h4>1. The Schrödinger equation in three dimensions</h4>
<p>In three dimensions the wave function depends on x, y and z, and the kinetic-energy term includes curvature in all three directions:</p>
<div class="lb-eq">−(ħ²/2m)(∂²ψ/∂x² + ∂²ψ/∂y² + ∂²ψ/∂z²) + Uψ = Eψ</div>
<p>|ψ(x, y, z)|² dV is now the probability of finding the particle in a small volume dV. A three-dimensional problem usually needs <b>three</b> quantum numbers, one for each independent direction.</p>

<h4>2. Particle in a three-dimensional box</h4>
<p>For a particle in a cubical box of side L, the wave function is a product of one-dimensional box solutions, and the energy is the sum of three one-dimensional energies:</p>
<div class="lb-eq">E = (n<sub>X</sub>² + n<sub>Y</sub>² + n<sub>Z</sub>²) π²ħ²/(2mL²) &nbsp;&nbsp;&nbsp;&nbsp; n<sub>X</sub>, n<sub>Y</sub>, n<sub>Z</sub> = 1, 2, 3, …</div>
<p>A new feature appears: <b>degeneracy</b>. Different states can have the same energy. The ground state (1, 1, 1) is unique, but (2, 1, 1), (1, 2, 1) and (1, 1, 2) all have n<sub>X</sub>² + n<sub>Y</sub>² + n<sub>Z</sub>² = 6, so the first excited level is threefold degenerate. Degeneracy comes from symmetry: the cube looks the same along all three axes. Stretching the box in one direction breaks the symmetry and splits the level.</p>
<div class="lb-ex"><b>Example 1 · Levels in a cube</b>List the four lowest energy levels of a particle in a cubical box, in units of E₀ = π²ħ²/(2mL²), with their degeneracies.
<p>(1,1,1): <b>3E₀</b>, 1 state. (2,1,1) and permutations: <b>6E₀</b>, 3 states. (2,2,1) and permutations: <b>9E₀</b>, 3 states. (3,1,1) and permutations: <b>11E₀</b>, 3 states. (Next comes (2,2,2) at 12E₀, a single state.)</p></div>

<h4>3. The hydrogen atom</h4>
<p>The electron in hydrogen moves in the spherically symmetric Coulomb potential U = −e²/(4πε₀r). Solving the Schrödinger equation in spherical coordinates gives exactly Bohr’s energies,</p>
<div class="lb-eq">E<sub>n</sub> = −13.60 eV/n²</div>
<p>but each level contains several states, labelled by three quantum numbers:</p>
<ul>
<li><b>Principal</b> quantum number n = 1, 2, 3, …: sets the energy and the overall size.</li>
<li><b>Orbital</b> quantum number l = 0, 1, …, n − 1: sets the magnitude of the orbital angular momentum, L = √(l(l + 1)) ħ. States with l = 0, 1, 2, 3 are called s, p, d, f.</li>
<li><b>Magnetic</b> quantum number m<sub>l</sub> = −l, …, 0, …, +l: sets the z component, L<sub>z</sub> = m<sub>l</sub>ħ.</li>
</ul>
<p>Two surprises compared with Bohr. First, the ground state has l = 0: zero orbital angular momentum, so the electron does not “orbit” at all. Second, L is never exactly along any axis: since |L<sub>z</sub>| ≤ lħ &lt; √(l(l + 1)) ħ, the vector can only lie on certain cones (space quantization). Counting, a level n has n² orbital states (2n² with spin, below).</p>
''' + fig2 + f'''
<p>The wave functions are clouds rather than orbits. The <b>radial probability distribution</b> P(r) shows how likely the electron is to be at each distance. For the 1s state it peaks at exactly the Bohr radius a₀ = 0.0529 nm; higher states extend farther and have nodes. The shapes of the p and d clouds, lobed and pointing along particular directions, are what give molecules their bond angles (Chapter 42).</p>
''' + fig1 + f'''
<div class="lb-ex"><b>Example 2 · Counting states</b>List the allowed (l, m<sub>l</sub>) values for n = 3, and find the magnitude of L and the angles it can make with the z axis for l = 2.
<p>l = 0: m<sub>l</sub> = 0 (1 state); l = 1: m<sub>l</sub> = −1, 0, 1 (3); l = 2: m<sub>l</sub> = −2 … 2 (5). Total <b>9 = n²</b> orbital states. For l = 2: L = √6 ħ = <b>{math.sqrt(6):.3f}ħ</b>. cos θ = m<sub>l</sub>/√6 gives θ = <b>{math.degrees(math.acos(2 / math.sqrt(6))):.1f}°, {math.degrees(math.acos(1 / math.sqrt(6))):.1f}°, 90°, {math.degrees(math.acos(-1 / math.sqrt(6))):.1f}° and {math.degrees(math.acos(-2 / math.sqrt(6))):.1f}°</b>.</p></div>

<h4>4. The Zeeman effect</h4>
<p>An electron with orbital angular momentum is a tiny current loop, so it has a magnetic moment, μ<sub>z</sub> = −m<sub>l</sub>μ<sub>B</sub>, where the <b>Bohr magneton</b> is μ<sub>B</sub> = eħ/2m = 5.788 × 10<sup>−5</sup> eV/T. In a magnetic field B along z, its energy shifts by</p>
<div class="lb-eq">U = −μ<sub>z</sub>B = m<sub>l</sub>μ<sub>B</sub>B</div>
<p>States with different m<sub>l</sub>, which had the same energy, now separate: a p level splits into three, a d level into five. Spectral lines split accordingly; this is the <b>Zeeman effect</b>, the first direct evidence for m<sub>l</sub>. Astronomers use the splitting of lines in sunlight to measure the magnetic fields of sunspots.</p>
''' + fig3 + f'''
<div class="lb-ex"><b>Example 3 · Size of the splitting</b>A hydrogen atom in the 2p state is in a 2.0 T field. How far apart are adjacent m<sub>l</sub> levels?
<p>ΔE = μ<sub>B</sub>B = (5.788 × 10<sup>−5</sup> eV/T)(2.0 T) = <b>{dE3:.2e} eV</b>, about a hundred-thousandth of the 10.2 eV photon energy, but easily resolved with a good grating.</p></div>

<h4>5. Electron spin</h4>
<p>Careful spectroscopy showed lines split even with no field (fine structure), and some atoms split in a field into even numbers of levels, which orbital m<sub>l</sub> cannot produce. The explanation is that the electron has an intrinsic angular momentum, <b>spin</b>, with its own quantum number s = ½. Its z component is S<sub>z</sub> = m<sub>s</sub>ħ with only two values, <b>m<sub>s</sub> = +½ (“spin up”) or −½ (“spin down”)</b>. The Stern–Gerlach experiment, in which a beam of silver atoms passing through a non-uniform field split into exactly two beams, shows this directly. Spin has no classical picture; it is not literally the electron spinning, but it does carry a magnetic moment of about one Bohr magneton, which makes iron magnetic and is the basis of MRI (using the spin of protons).</p>
<p>So a full description of a hydrogen electron needs four quantum numbers: n, l, m<sub>l</sub> and m<sub>s</sub>. Each level n holds <b>2n²</b> states.</p>

<h4>6. Many-electron atoms and the exclusion principle</h4>
<p>In an atom with many electrons, each electron feels the nucleus and the average repulsion of the others. This is solved approximately by giving each electron its own set of quantum numbers in a hydrogen-like state, with energies that now depend on both n and l. Then a single rule builds the whole periodic table, the <b>Pauli exclusion principle</b>: <i>no two electrons in an atom can have the same four quantum numbers</i>. Each orbital (n, l, m<sub>l</sub>) holds at most two electrons, with opposite spins.</p>
<p>Electrons fill the lowest available states first. A <b>shell</b> is all states with the same n (K, L, M, … for n = 1, 2, 3, …); a <b>subshell</b> has the same n and l, holding 2(2l + 1) electrons: 2 for s, 6 for p, 10 for d. Inner electrons <b>screen</b> part of the nuclear charge, so outer electrons feel an effective charge Z<sub>eff</sub> smaller than Z, and s electrons, which penetrate closer to the nucleus, are bound more tightly than p or d electrons of the same n. The filling order is 1s, 2s, 2p, 3s, 3p, 4s, 3d, 4p, … Examples: lithium 1s²2s¹; neon 1s²2s²2p⁶; sodium 1s²2s²2p⁶3s¹.</p>
<p>The chemistry follows. Atoms with filled shells or subshells (helium, neon, argon) hold their electrons tightly and are inert. Alkali metals (lithium, sodium) have one loosely bound electron outside a filled core and give it up easily. Halogens are one electron short of a full subshell and grab one. Elements in the same column have the same outer arrangement, which is why the table repeats.</p>
<div class="lb-ex"><b>Example 4 · Effective charge in lithium</b>Lithium’s ionization energy is 5.39 eV. Treating its 2s electron as hydrogen-like with n = 2, find the effective nuclear charge it feels.
<p>E = −Z<sub>eff</sub>²(13.6 eV)/n², so Z<sub>eff</sub>² = 5.39 × 4/13.6 and Z<sub>eff</sub> = <b>{Zeff_Li:.2f}</b>. The two 1s electrons screen most, but not all, of two of the three protons, because the 2s electron spends some time inside them.</p></div>

<h4>7. X-ray spectra</h4>
<p>The characteristic X-ray lines of Chapter 38 come from the inner shells. When an electron beam knocks out a 1s (K-shell) electron, an electron from the L shell (n = 2) drops into the vacancy and emits a <b>Kα</b> X-ray. That electron sees the nuclear charge Z screened by the one remaining K electron, so it is roughly a hydrogen-like transition with Z − 1:</p>
<div class="lb-eq">E<sub>Kα</sub> ≈ (Z − 1)²(10.2 eV) &nbsp;&nbsp;&nbsp;&nbsp; (Moseley’s law: √f ∝ Z − 1)</div>
<p>In 1913 Moseley measured these lines for many elements and found the straight line in Figure 4. It showed that the true order of the elements is by nuclear charge Z, not by mass, and pointed to gaps at Z = 43, 61, 72 and 75, elements found later.</p>
''' + fig4 + f'''
<div class="lb-ex"><b>Example 5 · Copper’s K-alpha line</b>Estimate the energy and wavelength of the Kα X-ray of copper (Z = 29).
<p>E ≈ (28)²(10.2 eV) = <b>{EKa / 1000:.2f} keV</b>, λ = 1240/{EKa:.0f} nm = <b>{lamKa:.4f} nm</b>. The measured value is 0.154 nm: this is the X-ray most used for crystal diffraction (see the Bragg example in Chapter 36).</p></div>

<h4>8. Quantum entanglement</h4>
<p>Two particles can be prepared in a joint state that cannot be written as “particle A in some state and particle B in some state”. For example, two electrons with total spin zero must have opposite spins, but neither has a definite spin until one is measured. Measure A and find spin up along z; B is then certainly spin down along z, however far away it is. Such particles are <b>entangled</b>. Einstein called this “spooky action at a distance” and argued it showed quantum mechanics was incomplete. In 1964 John Bell showed that any theory in which the results were fixed in advance by hidden local properties must obey certain limits on the correlations between measurements at different angles; quantum mechanics predicts violations. Experiments, refined since the 1980s and honoured with the 2022 Nobel Prize, agree with quantum mechanics. Entanglement cannot send messages faster than light, because each individual result is random, but it is the resource behind quantum computers, quantum cryptography and quantum teleportation of states.</p>

<h4>Common mistakes</h4>
<ul>
<li><b>Allowing l = n.</b> l runs from 0 to n − 1, and m<sub>l</sub> from −l to +l.</li>
<li><b>Writing |L| = lħ.</b> The magnitude is √(l(l + 1)) ħ; lħ is the largest z component.</li>
<li><b>Counting n² states per shell with spin.</b> With spin it is 2n² (2, 8, 18, …).</li>
<li><b>Using Z instead of Z − 1</b> in Moseley’s law, or treating outer electrons as if they felt the full nuclear charge.</li>
<li><b>Thinking entanglement allows faster-than-light signals.</b> The correlations only appear when results are compared, which needs ordinary communication.</li>
</ul>

<h4>Check yourself</h4>
<ul>
<li>How many states (with spin) are in the n = 4 shell of hydrogen? (32.)</li>
<li>What are the possible values of L<sub>z</sub> for an f electron?</li>
<li>Why do helium and neon not form compounds, while sodium reacts violently with water?</li>
<li>In a 3D box with sides L, L and 2L, is the (1, 1, 2) state degenerate with (2, 1, 1)?</li>
<li>Which has the shorter Kα wavelength, iron or molybdenum?</li>
</ul>

<h4>Summary</h4>
<ul>
<li>3D Schrödinger equation; three quantum numbers; |ψ|²dV is a probability. Cubical box: E ∝ n<sub>X</sub>² + n<sub>Y</sub>² + n<sub>Z</sub>², with degeneracy from symmetry.</li>
<li>Hydrogen: E<sub>n</sub> = −13.60 eV/n²; l = 0 … n − 1 (s, p, d, f); |L| = √(l(l + 1)) ħ; m<sub>l</sub> = −l … l, L<sub>z</sub> = m<sub>l</sub>ħ. 1s peaks at a₀.</li>
<li>Zeeman: U = m<sub>l</sub>μ<sub>B</sub>B, μ<sub>B</sub> = 5.788 × 10<sup>−5</sup> eV/T.</li>
<li>Spin: m<sub>s</sub> = ±½; four quantum numbers; 2n² states per shell.</li>
<li>Exclusion principle: no two electrons share all four quantum numbers. Filling order with screening gives the periodic table.</li>
<li>Kα X-rays: E ≈ (Z − 1)²(10.2 eV); Moseley ordered the elements by Z.</li>
<li>Entangled particles show correlations no local hidden-variable theory can match.</li>
</ul>
'''
open('atom.html', 'w', encoding='utf-8').write(html)
import re
print('atom.html', len(re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', html, flags=re.S).split()), 'words (rough)')
