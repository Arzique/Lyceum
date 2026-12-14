# builds nuc.html: full chapter notes for Newton Physics 2, Ch 43 (properties of nuclei, binding energy, stability and radioactivity, activity and half-life, biological effects, nuclear reactions, fission, fusion). Run from this folder.
from figs import *
import math

SUB = lambda s: '<tspan baseline-shift="sub" font-size="8">%s</tspan>' % s
SUP = lambda s: '<tspan baseline-shift="super" font-size="8">%s</tspan>' % s

# ---------- data ----------
u = 931.5            # MeV per u
mH, mn = 1.007825, 1.008665
def EB(Z, N, m): return (Z * mH + N * mn - m) * u

# ---------- Figure 1: binding energy per nucleon ----------
b = t(20, 26, 'Binding energy per nucleon', 'ti')
ox, oy, w, hh = 70, 58, 600, 200
b += axes(ox, oy, w, hh, 'mass number A', 'E' + SUB('B') + '/A (MeV)')
X = lambda A: ox + A / 250 * w
Y = lambda v: oy + hh - v / 10 * hh
for v in (2, 4, 6, 8):
    b += line(ox, Y(v), ox + w, Y(v), 'gr') + t(ox - 8, Y(v) + 4, str(v), 'sm', 'end')
for A in (50, 100, 150, 200):
    b += t(X(A), oy + hh + 16, str(A), 'sm', 'middle')
def semf(A):
    Z = A / (2 + 0.0154 * A ** (2 / 3))
    B = 15.8 * A - 18.3 * A ** (2 / 3) - 0.714 * Z * (Z - 1) / A ** (1 / 3) - 23.2 * (A - 2 * Z) ** 2 / A
    return B / A
b += curve(semf, 14, 245, X, Y, 160, 'c1')
pts = [(2, 1.11, '²H'), (4, 7.07, '⁴He'), (6, 5.33, '⁶Li'), (12, 7.68, '¹²C'), (16, 7.98, '¹⁶O'), (56, 8.79, '⁵⁶Fe'), (138, 8.39, '¹³⁸Ba'), (235, 7.59, '²³⁵U')]
offs = {2: (6, 14, 'start'), 4: (-7, 4, 'end'), 6: (7, 14, 'start'), 12: (2, 18, 'middle'), 16: (8, 16, 'start'), 56: (0, 18, 'middle'), 138: (0, -9, 'middle'), 235: (0, -9, 'middle')}
for A, v, s in pts:
    dx, dy, an = offs[A]
    b += circle(X(A), Y(v), 4, 'dt2') + t(X(A) + dx, Y(v) + dy, s, 'sm', an)
b += arrow(X(235) - 6, Y(7.0), X(150), Y(7.0), 'c3', '#f472b6') + t(X(192), Y(7.0) + 16, 'fission', 'sm', 'middle')
b += arrow(X(4) + 14, Y(4.2), X(40), Y(6.6), 'c3', '#f472b6') + t(X(26), Y(4.0), 'fusion', 'sm')
b += t(X(56), Y(9.3), 'most tightly bound', 'sm', 'middle')
fig1 = fig(1, svg(720, 300, 'A graph of binding energy per nucleon against mass number, rising steeply for light nuclei, peaking near iron at about 8.8 MeV and falling slowly for heavy nuclei', b),
           'Binding energy per nucleon against mass number. The curve rises steeply for light nuclei (⁴He is unusually tight), peaks near iron and nickel at about 8.8 MeV, then falls slowly because of proton repulsion. Moving toward the peak from either side releases energy: fusion from the left, fission from the right. The line is the liquid-drop formula; the dots are measured values.')

# ---------- Figure 2: Segre chart + decay moves ----------
b = t(20, 26, 'Stable nuclei and how decays move a nucleus', 'ti')
ox, oy, w, hh = 60, 52, 320, 220
b += axes(ox, oy, w, hh, 'Z (protons)', 'N (neutrons)')
X = lambda Z: ox + Z / 100 * w
Y = lambda N: oy + hh - N / 150 * hh
b += line(X(0), Y(0), X(100), Y(100), 'ax', '4 3') + t(X(88), Y(88) + 18, 'N = Z', 'sm', 'middle')
band = []
for A in range(2, 232, 4):
    Z = A / (2 + 0.0154 * A ** (2 / 3)); band.append((Z, A - Z))
b += polygon([(X(z), Y(n + 4 + n * 0.04)) for z, n in band] + [(X(z), Y(n - 4 - n * 0.04)) for z, n in reversed(band)], 'fl')
b += poly([(X(z), Y(n)) for z, n in band if z <= 83], 'c1')
for Z in (20, 40, 60, 80):
    b += t(X(Z), oy + hh + 16, str(Z), 'sm', 'middle')
for N in (50, 100, 150):
    b += t(ox - 6, Y(N) + 4, str(N), 'sm', 'end')
b += t(X(22), Y(120), 'neutron-rich:', 'sm') + t(X(22), Y(120) + 13, 'β⁻ decay', 'sm')
b += t(X(62), Y(40), 'proton-rich:', 'sm') + t(X(62), Y(40) + 13, 'β⁺ decay or EC', 'sm')
b += t(X(40), Y(150) + 4, 'heavy (Z > 83): α decay', 'sm')
# inset grid
gx, gy, s = 470, 70, 38
for i in range(5):
    for j in range(5):
        b += rect(gx + i * s, gy + j * s, s - 2, s - 2, 'gr', 2)
cx, cy = gx + 2 * s + s / 2 - 1, gy + 2 * s + s / 2 - 1
b += rect(gx + 2 * s, gy + 2 * s, s - 2, s - 2, 'body', 2) 
b += arrow(cx, cy, cx - 2 * s + 6, cy + 2 * s - 6, 'c2', '#f59e0b') + t(cx - 2 * s - 14, cy + 2 * s + 34, 'α: Z − 2, N − 2', 'sm')
b += arrow(cx, cy, cx + s - 6, cy + s - 6, 'c3', '#f472b6') + t(cx + s + 4, cy + s + 26, 'β⁻: Z + 1, N − 1', 'sm', 'middle')
b += arrow(cx, cy, cx - s + 6, cy - s + 6, 'c1', '#2dd4bf') + t(cx - s - 4, cy - s - 26, 'β⁺/EC: Z − 1, N + 1', 'sm', 'middle')
b += arrow(gx - 14, gy + 5 * s, gx + 5 * s, gy + 5 * s, 'ax', '#64748b', 6) + t(gx + 5 * s + 4, gy + 5 * s + 4, 'Z', 'sm')
b += arrow(gx - 14, gy + 5 * s, gx - 14, gy - 10, 'ax', '#64748b', 6) + t(gx - 18, gy - 12, 'N', 'sm', 'end')
fig2 = fig(2, svg(720, 310, 'A chart of neutron number against proton number with the band of stable nuclei curving above the N equals Z line, and a grid showing how alpha, beta-minus and beta-plus decay move a nucleus', b),
           'Left: stable nuclei lie in a narrow band. Light stable nuclei have N ≈ Z, but heavier ones need extra neutrons to dilute the proton repulsion, so the band bends above N = Z. Right: each decay moves a nucleus (outlined square) on the chart. α decay moves it two down and two left; β⁻ converts a neutron to a proton; β⁺ decay or electron capture converts a proton to a neutron. Decays carry a nucleus toward the band.')

# ---------- Figure 3: exponential decay ----------
b = t(20, 26, 'Radioactive decay: N = N₀e' + SUP('−λt'), 'ti')
ox, oy, w, hh = 70, 50, 560, 190
b += axes(ox, oy, w, hh, 'time (half-lives)', 'N/N₀')
X = lambda tt: ox + tt / 5 * w
Y = lambda v: oy + hh - v * hh
b += curve(lambda tt: 0.5 ** tt, 0, 5, X, Y, 150, 'c1')
for k in (1, 2, 3, 4):
    v = 0.5 ** k
    b += line(X(k), Y(v), X(k), Y(0), 'ax', '3 3') + line(ox, Y(v), X(k), Y(v), 'ax', '3 3') + circle(X(k), Y(v), 4, 'dt2')
    b += t(X(k), oy + hh + 16, str(k), 'sm', 'middle')
for v, s in ((1, '1'), (0.5, '½'), (0.25, '¼'), (0.125, '⅛')):
    b += t(ox - 8, Y(v) + 4, s, 'sm', 'end')
b += t(X(1) + 8, Y(0.5) - 8, 'half left after T½', 'sm') + t(X(2) + 8, Y(0.25) - 8, 'a quarter after 2T½', 'sm')
b += t(X(3.2), Y(0.62), 'activity A = λN follows the same curve', 'sm')
fig3 = fig(3, svg(720, 270, 'An exponential decay curve of the number of remaining nuclei, halving every half-life', b),
           'The number of undecayed nuclei halves in every half-life, whatever the starting amount: after n half-lives a fraction (½)ⁿ remains. Each nucleus decays at random; the smooth curve is the average over very many nuclei.')

# ---------- Figure 4: fission ----------
b = t(20, 26, 'Neutron-induced fission of uranium-235', 'ti')
def nucleus(cx, cy, r, cls='fl2'):
    return circle(cx, cy, r, cls) + '<circle class="c2" cx="%.1f" cy="%.1f" r="%.1f"/>' % (cx, cy, r)
def neutron(cx, cy):
    return circle(cx, cy, 6, 'dt')
y0 = 140
b += neutron(40, y0) + arrow(50, y0, 92, y0, 'c1', '#2dd4bf') + t(40, y0 + 26, 'slow n', 'sm', 'middle')
b += nucleus(140, y0, 38) + t(140, y0 + 4, '²³⁵U', '', 'middle')
b += arrow(186, y0, 226, y0)
b += '<ellipse class="fl2" cx="290" cy="%d" rx="56" ry="32"/><ellipse class="c2" fill="none" cx="290" cy="%d" rx="56" ry="32"/>' % (y0, y0)
b += t(290, y0 + 4, '²³⁶U* (oscillating)', 'sm', 'middle')
b += arrow(354, y0, 394, y0)
b += nucleus(452, y0 - 46, 32) + t(452, y0 - 42, '¹⁴¹Ba', '', 'middle')
b += nucleus(452, y0 + 54, 27) + t(452, y0 + 58, '⁹²Kr', '', 'middle')
for k, (nx, ny) in enumerate(((560, 80), (586, 140), (560, 200))):
    b += neutron(nx, ny) + arrow(500, y0 + (ny - y0) * 0.3, nx - 10, ny, 'c1', '#2dd4bf')
b += t(600, 80, 'fast neutrons', 'sm') + t(612, 144, '(2 to 3)', 'sm') + t(600, 204, 'go on to split', 'sm') + t(600, 217, 'more nuclei', 'sm')
b += t(452, 250, 'fragments fly apart: ≈ 170 MeV of kinetic energy', 'sm', 'middle')
fig4 = fig(4, svg(720, 270, 'A slow neutron is absorbed by a uranium-235 nucleus, forming excited uranium-236 that stretches and splits into barium and krypton nuclei plus three fast neutrons', b),
           'A slow neutron is absorbed by ²³⁵U. The excited ²³⁶U nucleus oscillates, stretches until proton repulsion wins over the short-range attraction, and splits, here into ¹⁴¹Ba, ⁹²Kr and three neutrons. About 200 MeV is released in all. The extra neutrons can split further nuclei: a chain reaction.')

# ---------- Figure 5: Coulomb barrier for fusion ----------
b = t(20, 26, 'Why fusion needs high temperature: the Coulomb barrier', 'ti')
ox, oy, w = 70, 50, 560
X = lambda r: ox + r / 12 * w
Y = lambda U: 200 - U * 280
b += line(ox, oy, ox, 250) + line(ox, Y(0), ox + w, Y(0)) + t(ox + w, Y(0) + 16, 'separation r (fm)', 'sm', 'end') + t(ox, oy - 8, 'U (MeV)', 'ti')
rc = 3.02; Ub = 1.44 / rc
b += curve(lambda r: 1.44 / r, rc, 12, X, Y, 120, 'c1')
b += poly([(X(0.2), 246), (X(rc), 246), (X(rc), Y(Ub))], 'c1') + t(X(rc) + 8, 244, 'strong-force well inside (far deeper, not to scale)', 'sm')
for r in (6, 9):
    b += t(X(r), Y(0) + 16, str(r), 'sm', 'middle')
b += t(X(rc) - 4, Y(0) + 16, '3', 'sm', 'end')
for v in (0.25, Ub):
    b += line(ox - 4, Y(v), ox, Y(v)) + t(ox - 8, Y(v) + 4, '%.2f' % v, 'sm', 'end')
b += line(X(rc), Y(Ub), X(8), Y(Ub), 'ax', '3 3') + t(X(rc) + 10, Y(Ub) - 8, 'barrier ≈ %.2f MeV at r ≈ 3 fm (nuclei touching)' % Ub, 'sm')
b += arrow(X(12), Y(0) - 6, X(rc + 0.1), Y(0) - 6, 'c3', '#f472b6', 6)
b += t(X(7.5), Y(0) - 14, 'thermal energy in the Sun’s core ≈ 2 keV: tunnels (rarely)', 'sm', 'middle')
fig5 = fig(5, svg(720, 270, 'Potential energy of two deuterons against separation: a Coulomb hill about half an MeV high outside about 3 femtometres, and a deep attractive well inside', b),
           'Two deuterons repel electrically until they touch (r ≈ 3 fm), where the strong force takes over. The barrier is about half an MeV, hundreds of times the typical thermal energy even at ten million kelvin. Fusion happens because the fastest particles in the tail of the speed distribution tunnel through the barrier (Chapter 40).')

# ---------- numbers ----------
A56 = 56; R56 = 1.2 * A56 ** (1 / 3)
rho = A56 * 1.66054e-27 / (4 / 3 * math.pi * (R56 * 1e-15) ** 3)
EB_He = EB(2, 2, 4.002603); EB_Fe = EB(26, 30, 55.934937); EB_U = EB(92, 143, 235.043930)
Q_Ra = (226.025410 - 222.017578 - 4.002603) * u
K_a = Q_Ra * 222 / 226
Q_C14 = (14.003242 - 14.003074) * u
lamRa = math.log(2) / (1600 * 3.156e7); NRa = 6.022e23 / 226; ARa = lamRa * NRa
f_c14 = 0.18; t_c14 = 5730 * math.log(1 / f_c14) / math.log(2)
dose_J = 0.050 * 70  # 50 mGy to 70 kg
Q_N = (14.003074 + 4.002603 - 16.999132 - 1.007825) * u
Q_DT = (2.014102 + 3.016049 - 4.002603 - 1.008665) * u
E_kg_U = 1000 / 235 * 6.022e23 * 200 * 1.602e-13
coal = E_kg_U / 2.9e7 / 1000  # tonnes of coal at 29 MJ/kg

html = f'''<h4>What this chapter is for</h4>
<p>Every atom has a nucleus a hundred thousand times smaller than the atom itself, holding almost all of its mass. Nuclear physics explains why nuclei hold together at all, why some fall apart and others last forever, and why huge amounts of energy come out when heavy nuclei split or light ones join. Those ideas power the Sun and nuclear reactors, date fossils and rocks, image and treat disease, and set the limits on how much radiation is safe.</p>
<p>By the end you should be able to: find the radius and density of a nucleus; compute binding energies from atomic masses and read the binding-energy curve; balance α, β and γ decays and find the energy they release; use the decay law, half-life and activity; work with absorbed dose and equivalent dose; find the Q value of a reaction; and explain where the energy of fission and fusion comes from.</p>

<h4>1. Properties of nuclei</h4>
<p>A nucleus is made of <b>protons</b> and <b>neutrons</b>, together called nucleons. The <b>atomic number</b> Z counts protons, the <b>neutron number</b> N counts neutrons, and the <b>mass number</b> A = Z + N counts both. A nuclide is written <sup>A</sup>X, for example <sup>12</sup>C or <sup>235</sup>U. Nuclides with the same Z but different N are <b>isotopes</b> of the same element: they have the same chemistry but different nuclear behaviour.</p>
<p>Scattering experiments show that nuclei are roughly spheres with radius</p>
<div class="lb-eq">R = R₀A<sup>1/3</sup> &nbsp;&nbsp;&nbsp;&nbsp; R₀ ≈ 1.2 × 10<sup>−15</sup> m = 1.2 fm</div>
<p>Since the volume ∝ R³ ∝ A, every nucleus has about the same density: nucleons pack together like drops of an incompressible liquid. Masses are given in <b>atomic mass units</b>, with 1 u = 1.6605 × 10<sup>−27</sup> kg, defined so the <sup>12</sup>C atom has exactly 12 u. Its energy equivalent is 1 u·c² = 931.5 MeV. Tables list the masses of whole <b>neutral atoms</b>, electrons included, which matters below.</p>
<p>Protons and neutrons also have spin ½ and magnetic moments. In a magnetic field the proton’s two spin states have slightly different energies; flipping them with radio waves is the basis of magnetic resonance imaging.</p>
<div class="lb-ex"><b>Example 1 · How dense is a nucleus?</b>Find the radius and density of a <sup>56</sup>Fe nucleus.
<p>R = (1.2 fm)(56)<sup>1/3</sup> = <b>{R56:.2f} fm</b>. Mass ≈ 56 u = {56 * 1.66054e-27:.3e} kg, volume (4/3)πR³, so ρ ≈ <b>{rho:.1e} kg/m³</b>. A teaspoon of nuclear matter would weigh about a billion tonnes; neutron stars are made of it.</p></div>

<h4>2. Nuclear binding and nuclear structure</h4>
<p>Positive protons only a few femtometres apart repel enormously, so something stronger holds the nucleus together: the <b>strong nuclear force</b>. It attracts protons and neutrons alike, is about a hundred times stronger than the electric force at nuclear distances, but has a very short range (about 2 fm) and acts only between neighbours. It also becomes repulsive at very short distances, which keeps nucleons from collapsing into each other.</p>
<p>A bound nucleus has <b>less</b> mass than its separate parts. The difference, times c², is the <b>binding energy</b>, the energy needed to pull the nucleus completely apart:</p>
<div class="lb-eq">E<sub>B</sub> = (Zm<sub>H</sub> + Nm<sub>n</sub> − m<sub>atom</sub>)c² &nbsp;&nbsp;&nbsp;&nbsp; m<sub>H</sub> = 1.007825 u, m<sub>n</sub> = 1.008665 u</div>
<p>Using the hydrogen <b>atom</b> mass m<sub>H</sub> instead of the bare proton mass makes the Z electrons cancel against those included in m<sub>atom</sub>. The small atomic binding energies of electrons (eV, not MeV) can be ignored.</p>
<div class="lb-ex"><b>Example 2 · Binding energies</b>Find the binding energy per nucleon of <sup>4</sup>He (4.002603 u), <sup>56</sup>Fe (55.934937 u) and <sup>235</sup>U (235.043930 u).
<p>⁴He: (2 × 1.007825 + 2 × 1.008665 − 4.002603)(931.5 MeV) = <b>{EB_He:.1f} MeV</b>, or {EB_He / 4:.2f} MeV per nucleon. ⁵⁶Fe: E<sub>B</sub> = {EB_Fe:.0f} MeV, <b>{EB_Fe / 56:.2f} MeV</b> per nucleon. ²³⁵U: E<sub>B</sub> = {EB_U:.0f} MeV, <b>{EB_U / 235:.2f} MeV</b> per nucleon. Iron is the most tightly bound of the three.</p></div>
''' + fig1 + f'''
<p>The binding-energy curve (Figure 1) is the key to all of nuclear energy. Its shape is explained by the <b>liquid-drop model</b>. Each nucleon is bound to its neighbours, giving a volume term proportional to A. Nucleons on the surface have fewer neighbours, which reduces the binding (a surface term, important for small nuclei). All Z protons repel each other through the long-range electric force, which grows like Z² and dominates for heavy nuclei. Finally, nuclei prefer roughly equal numbers of protons and neutrons, and prefer pairs. Together these terms give the smooth curve.</p>
<p>The <b>shell model</b> adds what the liquid drop misses. Like electrons in an atom, nucleons fill energy levels, and nuclei with filled shells are especially stable. The “magic numbers” of protons or neutrons are 2, 8, 20, 28, 50, 82 and 126; ⁴He, ¹⁶O and ²⁰⁸Pb (doubly magic) stand out as unusually tightly bound.</p>

<h4>3. Nuclear stability and radioactivity</h4>
<p>Of the roughly 3000 known nuclides only about 250 are stable. Plotting them on a chart of N against Z (Figure 2) shows a narrow <b>band of stability</b>. Light nuclei are stable with N ≈ Z. Heavy nuclei need more neutrons than protons: neutrons add strong-force attraction without adding electric repulsion. Beyond Z = 83 (bismuth), no nucleus is stable at all. Nuclei off the band are <b>radioactive</b>: they decay toward it, releasing energy.</p>
''' + fig2 + f'''
<p><b>Alpha decay.</b> A heavy nucleus emits an α particle, a ⁴He nucleus: <sup>A</sup>X → <sup>A−4</sup>Y + ⁴He. Z drops by 2 and A by 4. It happens when the parent is heavier than the daughter plus the α particle. The α particle is trapped inside by the Coulomb barrier and escapes by tunneling, which is why α half-lives range from microseconds to billions of years for small changes in energy.</p>
<p><b>Beta-minus decay.</b> A neutron-rich nucleus converts a neutron into a proton, emitting an electron and an antineutrino: n → p + e<sup>−</sup> + ν̄. Z rises by 1, A is unchanged. The electrons come out with a range of energies, which is how the (almost undetectable) neutrino was first inferred: it carries off the missing energy and momentum.</p>
<p><b>Beta-plus decay and electron capture.</b> A proton-rich nucleus converts a proton into a neutron, either by emitting a positron (p → n + e<sup>+</sup> + ν) or by capturing one of its own inner electrons (p + e<sup>−</sup> → n + ν). Z drops by 1.</p>
<p><b>Gamma decay.</b> After α or β decay the daughter is often left in an excited state. It drops to its ground state by emitting a γ-ray photon of typically 0.1 to a few MeV, just as atoms emit visible photons. Z and A do not change.</p>
<p>In every decay, charge (Z), nucleon number (A), energy and momentum are conserved. The energy released is the mass decrease times c². With atomic masses, for α and β⁻ decay the electrons balance automatically: Q = (M<sub>parent</sub> − M<sub>daughter</sub> − M<sub>He</sub>)c² for α, and Q = (M<sub>parent</sub> − M<sub>daughter</sub>)c² for β⁻. For β⁺ decay two extra electron masses must be subtracted.</p>
<div class="lb-ex"><b>Example 3 · Energy of alpha and beta decays</b>(a) Radium-226 (226.025410 u) α-decays to radon-222 (222.017578 u). Find the energy released and the α particle’s kinetic energy. (b) Carbon-14 (14.003242 u) β⁻-decays to nitrogen-14 (14.003074 u). Find Q.
<p>(a) Q = (226.025410 − 222.017578 − 4.002603)(931.5 MeV) = <b>{Q_Ra:.2f} MeV</b>. Momentum is shared equally and opposite, so the light α takes the larger share of kinetic energy: K<sub>α</sub> = Q × 222/226 = <b>{K_a:.2f} MeV</b>, and the radon recoils with the rest.</p>
<p>(b) Q = (14.003242 − 14.003074)(931.5 MeV) = <b>{Q_C14 * 1000:.0f} keV</b>, shared among the electron, the antineutrino and the recoiling nucleus.</p></div>
<p>Heavy nuclei often decay in long <b>series</b>. Uranium-238 passes through eight α decays and six β⁻ decays, including radium and radon, before ending at stable lead-206. That is why radon gas seeps from the ground in uranium-bearing rock.</p>

<h4>4. Activities and half-lives</h4>
<p>Radioactive decay is random: each nucleus has the same probability λ per unit time of decaying, regardless of its age or surroundings. λ is the <b>decay constant</b>. In a sample of N nuclei the number decaying per second, the <b>activity</b>, is</p>
<div class="lb-eq">A = −dN/dt = λN &nbsp;&nbsp;&nbsp;&nbsp; ⇒ &nbsp;&nbsp;&nbsp;&nbsp; N(t) = N₀e<sup>−λt</sup></div>
<p>The time for half of any sample to decay is the <b>half-life</b>, and the average lifetime of a nucleus is the <b>mean life</b>:</p>
<div class="lb-eq">T<sub>½</sub> = ln 2/λ = 0.693/λ &nbsp;&nbsp;&nbsp;&nbsp; T<sub>mean</sub> = 1/λ = T<sub>½</sub>/ln 2</div>
<p>Activity decays with the same half-life as N. It is measured in becquerels (1 Bq = 1 decay/s) or curies (1 Ci = 3.70 × 10<sup>10</sup> Bq, originally the activity of 1 g of radium).</p>
''' + fig3 + f'''
<div class="lb-ex"><b>Example 4 · The curie</b>Find the activity of 1.00 g of radium-226 (T<sub>½</sub> = 1600 years).
<p>N = (1.00 g / 226 g/mol)(6.022 × 10²³) = {NRa:.3e} nuclei. λ = 0.693/(1600 × 3.156 × 10⁷ s) = {lamRa:.3e} s<sup>−1</sup>. A = λN = <b>{ARa:.2e} Bq</b>, very close to 1 Ci, as the definition intended.</p></div>
<p><b>Radioactive dating.</b> Cosmic rays keep making ¹⁴C in the atmosphere, and living things take it in, so living carbon has a steady ratio of ¹⁴C to ¹²C (activity about 0.25 Bq per gram of carbon). After death no new ¹⁴C enters and the ratio falls with T<sub>½</sub> = 5730 years. Measuring what remains gives the age, from t = ln(N₀/N)/λ. For rocks, longer-lived nuclides such as ²³⁸U (4.5 × 10⁹ years) or ⁴⁰K are used; they show that the Earth is about 4.5 billion years old.</p>
<div class="lb-ex"><b>Example 5 · Carbon dating</b>Charcoal from an ancient fire has {f_c14 * 100:.0f}% of the ¹⁴C activity of living wood. How old is it?
<p>t = (T<sub>½</sub>/ln 2) ln(N₀/N) = (5730 y/0.693) ln(1/{f_c14}) = <b>{t_c14:,.0f} years</b>, a little under 2½ half-lives, as (½)<sup>2.5</sup> ≈ 0.18 suggests.</p></div>

<h4>5. Biological effects of radiation</h4>
<p>α, β and γ radiation (and X-rays and neutrons) are <b>ionizing</b>: they knock electrons out of molecules, breaking chemical bonds and damaging DNA. Damage depends on how much energy is absorbed and how concentrated it is.</p>
<ul>
<li><b>Absorbed dose</b>: energy absorbed per kilogram of tissue, measured in grays: 1 Gy = 1 J/kg (older unit, 1 rad = 0.01 Gy).</li>
<li><b>Equivalent dose</b> = absorbed dose × RBE (relative biological effectiveness), measured in sieverts (Sv; older unit, rem). RBE is 1 for X-rays, γ and β, but about 20 for α particles and up to 10 for fast neutrons, which deposit their energy densely along short tracks.</li>
</ul>
<p>Penetration differs greatly. α particles are stopped by paper or the outer dead skin, so they are dangerous mainly when an α emitter is inhaled or swallowed (radon is the largest natural source of lung dose). β particles travel millimetres in tissue; γ rays pass through the whole body and need thick lead or concrete to stop them.</p>
<p>For scale: natural background (radon, cosmic rays, rocks, the potassium in our own bodies) gives a typical person about 3 mSv per year; a chest X-ray about 0.1 mSv; a CT scan around 5 to 10 mSv. A whole-body dose of several sieverts in a short time is usually fatal. The same ionizing power is put to use in radiation therapy, which aims beams at tumours from many directions so the tumour gets a large dose and healthy tissue a small one, and in medical tracers such as technetium-99m.</p>
<div class="lb-ex"><b>Example 6 · Dose</b>A 70 kg worker receives a whole-body γ dose of 50 mGy. How much energy is absorbed, and what is the equivalent dose? What if the same absorbed dose were from α particles inside the body?
<p>Energy = (0.050 J/kg)(70 kg) = <b>{dose_J:.1f} J</b>, less than the heat in a sip of warm tea; the danger is in which bonds are broken, not the energy. γ: RBE = 1, so <b>50 mSv</b>. α: RBE = 20, so <b>1.0 Sv</b>, enough to cause radiation sickness.</p></div>

<h4>6. Nuclear reactions</h4>
<p>A nuclear reaction is a collision in which nuclei change identity. Rutherford produced the first in 1919, firing α particles into nitrogen: ⁴He + ¹⁴N → ¹⁷O + ¹H. Charge and nucleon number are conserved (2 + 7 = 8 + 1 and 4 + 14 = 17 + 1). The <b>reaction energy</b> is</p>
<div class="lb-eq">Q = (M<sub>A</sub> + M<sub>B</sub> − M<sub>C</sub> − M<sub>D</sub>)c²</div>
<p>If Q &gt; 0 the reaction is <b>exoergic</b> and releases kinetic energy. If Q &lt; 0 it is <b>endoergic</b>: it can only happen if the incoming particle brings at least |Q| of kinetic energy (a little more, since momentum conservation means the products must keep moving). A positively charged projectile also needs enough energy to get over the Coulomb barrier; neutrons, which have no charge, need none, which is why they are so effective at causing reactions. Neutron absorption is used to make medical and industrial isotopes in reactors.</p>
<div class="lb-ex"><b>Example 7 · Q of Rutherford’s reaction</b>Find Q for ⁴He + ¹⁴N → ¹⁷O + ¹H. Masses: ⁴He 4.002603 u, ¹⁴N 14.003074 u, ¹⁷O 16.999132 u, ¹H 1.007825 u.
<p>Q = (4.002603 + 14.003074 − 16.999132 − 1.007825)(931.5 MeV) = <b>−{abs(Q_N):.2f} MeV</b>. Negative: the α particle must supply more than {abs(Q_N):.2f} MeV of kinetic energy (in practice several MeV, to beat the Coulomb barrier too).</p></div>

<h4>7. Nuclear fission</h4>
<p>A heavy nucleus such as ²³⁵U sits on the falling right side of the binding curve at about 7.6 MeV per nucleon. If it splits into two medium nuclei near 8.5 MeV per nucleon, about 0.9 MeV per nucleon is released: roughly <b>200 MeV per fission</b>, tens of millions of times more than a chemical reaction. ²³⁵U fissions readily after absorbing a slow (thermal) neutron; the excited ²³⁶U nucleus wobbles, stretches and splits (Figure 4). The fragments vary from event to event, with mass numbers clustered around 95 and 140, and they are neutron-rich, so they are radioactive and β⁻-decay for years afterwards. That is the source of most radioactive waste.</p>
''' + fig4 + f'''
<p>Each fission also releases 2 or 3 neutrons. If on average at least one of them causes another fission, the process sustains itself: a <b>chain reaction</b>. In a reactor it is held exactly at that level. A <b>moderator</b> (water or graphite) slows the neutrons, since slow neutrons are far more likely to cause fission in ²³⁵U, and <b>control rods</b> of neutron-absorbing material (boron, cadmium) adjust the rate. A small fraction of neutrons are emitted seconds after fission (delayed neutrons), which slows the response enough for the rods to control it. The fission energy heats water, which drives a steam turbine exactly as in a coal-fired plant. Natural uranium is only 0.7% ²³⁵U, so reactor fuel is usually enriched to a few percent.</p>
<div class="lb-ex"><b>Example 8 · Energy in a kilogram of uranium</b>How much energy is released if all the nuclei in 1.0 kg of ²³⁵U fission, at 200 MeV each? Compare with coal (about 29 MJ/kg).
<p>N = (1000/235)(6.022 × 10²³) = {1000 / 235 * 6.022e23:.2e} nuclei. E = N(200 MeV)(1.602 × 10<sup>−13</sup> J/MeV) = <b>{E_kg_U:.1e} J</b>, the same as burning about <b>{coal:,.0f} tonnes</b> of coal.</p></div>

<h4>8. Nuclear fusion</h4>
<p>On the left of the binding curve, joining light nuclei releases energy. Fusing hydrogen into helium is what powers the Sun and other stars. In the Sun’s core the <b>proton–proton chain</b> turns four protons into one ⁴He nucleus, two positrons and two neutrinos: net 4 ¹H → ⁴He, releasing about 26.7 MeV. The first step, in which two protons join and one turns into a neutron by a weak-force process, is so slow that the Sun will burn steadily for about ten billion years.</p>
<p>The obstacle is the Coulomb repulsion between positive nuclei (Figure 5). They must get within about 3 fm for the strong force to act, which means climbing a barrier of several hundred keV. Even in the Sun’s core at 1.5 × 10⁷ K, the average thermal energy (3/2)kT is only about 2 keV. Fusion still happens because a few nuclei in the fast tail of the distribution tunnel through the barrier. That is why fusion is called <b>thermonuclear</b>: it needs extreme temperatures, plus high density and enough confinement time.</p>
''' + fig5 + f'''
<p>On Earth the most promising reaction is deuterium plus tritium, which has the largest probability at reachable temperatures (about 10<sup>8</sup> K). Hot plasma is confined either magnetically (in a doughnut-shaped tokamak) or by compressing a tiny fuel pellet with intense lasers (inertial confinement); laser experiments have now released more fusion energy than the laser energy delivered to the pellet, though not yet more than the whole facility uses. Fusion fuel is abundant (deuterium in seawater) and its products are not long-lived radioactive waste, but sustained power production remains an engineering challenge.</p>
<div class="lb-ex"><b>Example 9 · D–T fusion</b>Find the energy released in ²H + ³H → ⁴He + n. Masses: ²H 2.014102 u, ³H 3.016049 u, ⁴He 4.002603 u, n 1.008665 u. Where does the energy go?
<p>Q = (2.014102 + 3.016049 − 4.002603 − 1.008665)(931.5 MeV) = <b>{Q_DT:.1f} MeV</b>. Momentum is shared equally, so the light neutron carries about 4/5 of it, <b>{Q_DT * 4 / 5:.1f} MeV</b>, and the α particle {Q_DT / 5:.1f} MeV. Per nucleon that is {Q_DT / 5:.1f} MeV, about four times more than fission gives per nucleon.</p></div>

<h4>Common mistakes</h4>
<ul>
<li><b>Mixing nuclear and atomic masses.</b> With atomic masses use m<sub>H</sub> (not the proton mass) for binding energies; electrons cancel for α and β⁻ decay, but β⁺ needs 2m<sub>e</sub>c² subtracted.</li>
<li><b>Thinking a bound nucleus is heavier than its parts.</b> Binding lowers the mass; the binding energy is the missing mass times c².</li>
<li><b>Thinking a sample is gone after two half-lives.</b> A quarter remains; after n half-lives, (½)ⁿ.</li>
<li><b>Mixing units of λ.</b> If λ is in y<sup>−1</sup>, time must be in years; for activity in becquerels λ must be in s<sup>−1</sup>.</li>
<li><b>Forgetting to balance Z and A.</b> Every decay and reaction must conserve both; check before computing Q.</li>
<li><b>Confusing gray and sievert.</b> Gray is energy per kilogram; sievert includes the RBE weighting for biological harm.</li>
<li><b>Thinking fission and fusion both need heavy nuclei.</b> Fission splits heavy nuclei, fusion joins light ones; both move toward iron.</li>
</ul>

<h4>Check yourself</h4>
<ul>
<li>By what factor is the radius of ²¹⁶Po larger than that of ²⁷Al? (Hint: (216/27)<sup>1/3</sup>.)</li>
<li>Thorium-232 (Z = 90) α-decays. What is the daughter? (Radium-228, Z = 88.)</li>
<li>A source’s activity falls from 800 Bq to 100 Bq in 30 days. What is its half-life? (10 days.)</li>
<li>Why can neutrons start nuclear reactions at very low energies when protons cannot?</li>
<li>Why does iron not fuel either fission or fusion?</li>
</ul>

<h4>Summary</h4>
<ul>
<li>A = Z + N; R = (1.2 fm)A<sup>1/3</sup>, so nuclear density is nearly constant. 1 u = 931.5 MeV/c².</li>
<li>Binding energy E<sub>B</sub> = (Zm<sub>H</sub> + Nm<sub>n</sub> − m<sub>atom</sub>)c²; per nucleon it peaks near ⁵⁶Fe at 8.8 MeV. Liquid-drop and shell models; magic numbers 2, 8, 20, 28, 50, 82, 126.</li>
<li>Decays: α (A − 4, Z − 2), β⁻ (Z + 1), β⁺/EC (Z − 1), γ (no change); Q = mass decrease × c².</li>
<li>N = N₀e<sup>−λt</sup>, A = λN, T<sub>½</sub> = ln 2/λ, mean life 1/λ; 1 Bq = 1 decay/s, 1 Ci = 3.70 × 10<sup>10</sup> Bq.</li>
<li>Dose: Gy = J/kg; equivalent dose (Sv) = Gy × RBE; background ≈ 3 mSv per year.</li>
<li>Reactions: Q = (M<sub>initial</sub> − M<sub>final</sub>)c²; endoergic reactions need a threshold energy.</li>
<li>Fission of ²³⁵U: ≈ 200 MeV and 2 to 3 neutrons, allowing a chain reaction controlled by moderator and control rods.</li>
<li>Fusion: light nuclei join (4 ¹H → ⁴He in the Sun, D–T on Earth: 17.6 MeV); needs very high temperature to tunnel through the Coulomb barrier.</li>
</ul>
'''
open('nuc.html', 'w', encoding='utf-8').write(html)
import re
print('nuc.html', len(re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', html, flags=re.S).split()), 'words (rough)')
