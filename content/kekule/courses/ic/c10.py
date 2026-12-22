import math, random
from common import md, fig, ex, table, txt, ln, svg, arrow, circ, rect, Plot, bars, mc, fill, multi, match, num_choices, rank, drill, COL
from icfig import orb, level, tie

CH = dict(n=10, short='Methods', title='Spectroscopic and Instrumental Methods', color='#fb7185')

# ---------- data ----------
# (species, ν(CO) cm-1, note)
NUCO = [('free CO', 2143, 'the reference point: no metal, no back-bonding'),
        ('[Mn(CO)_{6}]^{+}', 2090, 'a positive charge leaves little electron density to push into π*'),
        ('Ni(CO)_{4}', 2057, 'neutral, but only four CO to share the back-bonding'),
        ('Fe(CO)_{5}', 2022, 'neutral, five CO'),
        ('Cr(CO)_{6}', 2000, 'the standard neutral hexacarbonyl'),
        ('Mo(CO)_{6}', 2004, 'almost identical to the chromium analogue'),
        ('[V(CO)_{6}]^{−}', 1859, 'a negative charge pushes much more density into π*'),
        ('[Co(CO)_{4}]^{−}', 1890, 'anionic, so strongly back-bonded'),
        ('[Fe(CO)_{4}]^{2−}', 1790, 'a double negative charge: the C–O bond is badly weakened'),
        ('[Ti(CO)_{6}]^{2−}', 1748, 'the most reduced of the series and the lowest frequency')]

# (description, point group, IR-active CO stretches, Raman-active, note)
CARB = [('M(CO)_{6}, octahedral', 'O_{h}', 1, 2, 'Of the a_{1g} + e_{g} + t_{1u} stretches only t_{1u} is IR active; the other two are Raman active, and the rule of mutual exclusion keeps the lists apart.'),
        ('M(CO)_{5}L', 'C_{4v}', 3, 4, 'The five stretches span 2a_{1} + b_{1} + e; the b_{1} mode is IR inactive, leaving three bands.'),
        ('cis-M(CO)_{4}L_{2}', 'C_{2v}', 4, 4, 'All four stretches (2a_{1} + b_{1} + b_{2}) are IR active. Four bands means cis.'),
        ('trans-M(CO)_{4}L_{2}', 'D_{4h}', 1, 2, 'The four stretches span a_{1g} + b_{1g} + e_{u}, and only e_{u} is IR active. One band means trans.'),
        ('fac-M(CO)_{3}L_{3}', 'C_{3v}', 2, 2, 'The three stretches span a_{1} + e: two IR bands, both also Raman active.'),
        ('mer-M(CO)_{3}L_{3}', 'C_{2v}', 3, 3, 'The three stretches span 2a_{1} + b_{1}, all IR active: three bands means mer.')]

# (nucleus, spin I, abundance %, note)
NUC = [('^{1}H', 0.5, 99.99, 'The workhorse, and the most sensitive stable nucleus there is.'),
       ('^{13}C', 0.5, 1.1, 'Spin-½ but dilute, so coupling between two carbons is almost never seen.'),
       ('^{19}F', 0.5, 100.0, 'Spin-½ and fully abundant: every fluorine couples to every neighbour.'),
       ('^{31}P', 0.5, 100.0, 'Spin-½ and fully abundant: the standard handle on a phosphine complex.'),
       ('^{11}B', 1.5, 80.1, 'I = 3/2, so a proton on boron appears as a 1:1:1:1 quartet.'),
       ('^{2}H', 1.0, 0.0115, 'I = 1, which splits a neighbour into a 1:1:1 triplet.'),
       ('^{14}N', 1.0, 99.6, 'I = 1, but it is quadrupolar, so lines are usually broad.'),
       ('^{195}Pt', 0.5, 33.8, 'Spin-½ but only a third abundant, so it makes satellites rather than a clean multiplet.'),
       ('^{103}Rh', 0.5, 100.0, 'Spin-½ and fully abundant, though with a very small magnetogyric ratio.'),
       ('^{119}Sn', 0.5, 8.6, 'Spin-½ and minor: another satellite-producing nucleus.'),
       ('^{59}Co', 3.5, 100.0, 'I = 7/2: a cobalt-coupled neighbour appears as eight lines.'),
       ('^{27}Al', 2.5, 100.0, 'I = 5/2, giving six lines.'),
       ('^{51}V', 3.5, 99.8, 'I = 7/2: the eight-line EPR spectrum of a vanadyl complex is unmistakable.'),
       ('^{55}Mn', 2.5, 100.0, 'I = 5/2, so six hyperfine lines.'),
       ('^{63}Cu', 1.5, 69.2, 'I = 3/2: the four-line EPR pattern of copper(II).')]

ISO = [('one Cl', ['M', 'M+2'], '3 : 1', '^{35}Cl and ^{37}Cl are 75.8% and 24.2% abundant, a ratio of about 3:1.'),
       ('one Br', ['M', 'M+2'], '1 : 1', '^{79}Br and ^{81}Br are 50.7% and 49.3% abundant, so the two peaks are the same height.'),
       ('two Cl', ['M', 'M+2', 'M+4'], '9 : 6 : 1', 'Square the 3:1 ratio: 9 : 6 : 1.'),
       ('two Br', ['M', 'M+2', 'M+4'], '1 : 2 : 1', 'Square the 1:1 ratio: 1 : 2 : 1.'),
       ('three Cl', ['M', 'M+2', 'M+4', 'M+6'], '27 : 27 : 9 : 1', 'Cube the 3:1 ratio, which gives 27 : 27 : 9 : 1.'),
       ('three Br', ['M', 'M+2', 'M+4', 'M+6'], '1 : 3 : 3 : 1', 'Cube the 1:1 ratio: a binomial 1:3:3:1.'),
       ('one Cl and one Br', ['M', 'M+2', 'M+4'], '3 : 4 : 1', 'Multiply (3 + 1) by (1 + 1): 3 : 4 : 1.')]

TECH = [('the oxidation state of iron in a mineral', 'Mössbauer spectroscopy',
         '^{57}Fe Mössbauer gives an isomer shift that separates Fe(II) from Fe(III) and high spin from low spin in the same sample.'),
        ('whether a complex is cis or trans from its carbonyl stretches', 'infrared spectroscopy',
         'Counting ν(CO) bands is the classic structural test: one band for trans, four for cis.'),
        ('the number of unpaired electrons on a metal in solution', 'the Evans NMR method',
         'A paramagnetic solute shifts the solvent signal, and the shift gives the magnetic susceptibility and so μ_{eff}, all in a standard NMR tube.'),
        ('where the unpaired electron sits in a copper(II) complex', 'EPR spectroscopy',
         'The g values and the copper hyperfine coupling report on the orbital holding the unpaired electron.'),
        ('the exact bond lengths and angles in a crystalline complex', 'single-crystal X-ray diffraction',
         'Nothing else gives the structure directly; everything else gives you evidence about it.'),
        ('how many chemically distinct phosphorus environments a complex has', 'phosphorus-31 NMR',
         '^{31}P is spin-½ and 100% abundant, so each environment gives one signal, split by its neighbours.'),
        ('whether an iron couple is electrochemically reversible', 'cyclic voltammetry',
         'A reversible one-electron couple gives ΔE_{p} ≈ 59 mV and equal forward and reverse peak currents.'),
        ('which elements are at the surface of a catalyst and in what oxidation state', 'X-ray photoelectron spectroscopy',
         'XPS measures core-level binding energies, which shift by a few eV with oxidation state, from the top few nanometres.'),
        ('the number of chlorine atoms in an unknown complex', 'mass spectrometry',
         'The isotope pattern counts them: 3:1 for one chlorine, 9:6:1 for two, 27:27:9:1 for three.'),
        ('how a solid’s magnetism changes with temperature', 'a SQUID magnetometer',
         'Plotting 1/χ against T gives a straight line whose slope gives the Curie constant and whose intercept gives θ.')]

BRAGG = [(154.2, 1, 2.82), (154.2, 1, 3.14), (154.2, 1, 2.02), (154.2, 2, 4.05),
         (71.1, 1, 2.35), (71.1, 1, 1.80), (154.2, 1, 1.92), (154.2, 1, 2.46),
         (71.1, 2, 3.20), (154.2, 1, 3.52), (154.2, 1, 4.26), (71.1, 1, 2.86)]

# ---------- figures ----------
def fig_co():
    s = txt(20, 22, 'The carbonyl stretching frequency as an electron-density meter', 'ti', 'start')
    x0, x1, lo, hi = 80, 600, 1700, 2200
    y = 196
    def X(v): return x0 + (v - lo) / (hi - lo) * (x1 - x0)
    s += ln(x0, y, x1, y, 'ax')
    for v in range(1700, 2201, 100):
        s += ln(X(v), y, X(v), y + 6, 'ax') + txt(X(v), y + 22, str(v), 'sm')
    s += txt((x0 + x1) / 2, y + 44, 'ν(CO) / cm^{−1}', 'sm')
    for v, lab, dy, col in [(1748, '[Ti(CO)_{6}]^{2−}', 60, '#34d399'), (1790, '[Fe(CO)_{4}]^{2−}', 92, '#34d399'),
                            (1859, '[V(CO)_{6}]^{−}', 124, '#34d399'), (2000, 'Cr(CO)_{6}', 60, '#38bdf8'),
                            (2057, 'Ni(CO)_{4}', 92, '#38bdf8'), (2090, '[Mn(CO)_{6}]^{+}', 124, '#fb7185'),
                            (2143, 'free CO', 156, '#a78bfa')]:
        s += ln(X(v), y, X(v), y - dy, 'b2', ' style="stroke:%s"' % col) + circ(X(v), y - dy, 4, col, 'none')
        s += txt(X(v), y - dy - 10, lab, 'sm')
    s += arrow(140, 266, 300, 266, 'b2', '#34d399', 6) + txt(220, 286, 'more back-bonding', 'sm')
    s += arrow(540, 266, 380, 266, 'b2', '#fb7185', 6) + txt(460, 286, 'less back-bonding', 'sm')
    s += txt(330, 322, 'Every electron the metal pushes into the CO π* orbital weakens the C–O bond and drops the', 'sm')
    s += txt(330, 340, 'stretch. A single infrared number therefore tells you how electron-rich the metal is: a 400 cm^{−1}', 'sm')
    s += txt(330, 358, 'span from a dianion to free CO.', 'sm')
    return svg(660, 370, 'Carbonyl stretching frequencies', s)

def _sticks(x0, y0, w, h, title, lines, col):
    """lines: list of (position 0-1, relative height 0-1)"""
    s = txt(x0 + w / 2, y0 - 10, title, 'at')
    s += ln(x0, y0 + h, x0 + w, y0 + h, 'ax')
    for p, ht in lines:
        xx = x0 + p * w
        s += ln(xx, y0 + h, xx, y0 + h - ht * h, 'b2', ' style="stroke:%s"' % col)
    return s

def fig_bands():
    s = txt(20, 22, 'Counting carbonyl bands tells you the isomer', 'ti', 'start')
    panels = [('trans-M(CO)_{4}L_{2}', [(0.5, 1.0)], '#38bdf8', 'one band'),
              ('cis-M(CO)_{4}L_{2}', [(0.2, 0.75), (0.38, 1.0), (0.6, 0.6), (0.82, 0.5)], '#fb7185', 'four bands'),
              ('fac-M(CO)_{3}L_{3}', [(0.32, 0.9), (0.68, 1.0)], '#34d399', 'two bands'),
              ('mer-M(CO)_{3}L_{3}', [(0.2, 0.8), (0.5, 1.0), (0.8, 0.55)], '#fbbf24', 'three bands')]
    for i, (title, lines, col, note) in enumerate(panels):
        x0 = 40 + (i % 2) * 320
        y0 = 60 + (i // 2) * 152
        s += _sticks(x0, y0, 250, 76, title, lines, col)
        s += txt(x0 + 125, y0 + 102, note, 'sm')
    s += txt(330, 376, 'The spectra are schematic, but the counts are exact and they come straight from symmetry: more', 'sm')
    s += txt(330, 394, 'symmetry means fewer allowed bands. One band in the 2000 cm^{−1} region settles trans against', 'sm')
    s += txt(330, 412, 'cis without any other measurement.', 'sm')
    return svg(660, 424, 'Carbonyl band counts for the common isomers', s)

def fig_nmr():
    s = txt(20, 22, 'Two patterns worth recognizing in a ^{31}P NMR spectrum', 'ti', 'start')
    s += _sticks(60, 70, 230, 90, 'coupling to one ^{103}Rh (I = ½, 100%)', [(0.36, 1.0), (0.64, 1.0)], '#38bdf8')
    s += txt(175, 182, 'a clean 1:1 doublet', 'sm')
    s += _sticks(380, 70, 230, 90, 'coupling to ^{195}Pt (I = ½, 33.8%)', [(0.24, 0.25), (0.5, 1.0), (0.76, 0.25)], '#fb7185')
    s += txt(495, 182, 'a 1:4:1 pattern: satellites', 'sm')
    s += txt(330, 224, 'A fully abundant spin-½ neighbour splits the signal into a doublet of equal halves. A neighbour', 'sm')
    s += txt(330, 242, 'that is only a third abundant leaves two thirds of the molecules unsplit, so the centre line stays', 'sm')
    s += txt(330, 260, 'and the outer lines carry half of the remaining third each: 1 : 4 : 1. Seeing satellites proves the', 'sm')
    s += txt(330, 278, 'phosphorus is bound to platinum, and their separation gives the coupling constant.', 'sm')
    return svg(660, 290, 'Doublet and satellite patterns in 31P NMR', s)

def fig_iso():
    s = txt(20, 22, 'Isotope patterns count halogens for you', 'ti', 'start')
    for i, (lab, items, col) in enumerate([('one Cl', [('M', 3), ('M+2', 1)], '#38bdf8'),
                                           ('two Cl', [('M', 9), ('M+2', 6), ('M+4', 1)], '#34d399'),
                                           ('one Br', [('M', 1), ('M+2', 1)], '#fb7185'),
                                           ('two Br', [('M', 1), ('M+2', 2), ('M+4', 1)], '#a78bfa')]):
        x0 = 50 + (i % 2) * 320
        y0 = 70 + (i // 2) * 146
        vmax = max(v for _, v in items)
        s += bars(x0, y0, 220, 80, items, vmax, lab, col, '%.0s')
    s += txt(330, 376, 'The pattern is a binomial expansion of the natural abundances: (3 + 1)^{n} for chlorine and', 'sm')
    s += txt(330, 394, '(1 + 1)^{n} for bromine. Counting the peaks and their ratios counts the halogen atoms, which is', 'sm')
    s += txt(330, 412, 'often the fastest way to confirm a formula.', 'sm')
    return svg(660, 424, 'Halogen isotope patterns in a mass spectrum', s)

def fig_bragg():
    s = txt(20, 22, 'Bragg’s law: nλ = 2d sin θ', 'ti', 'start')
    y1, y2 = 150, 220
    for y in (y1, y2):
        s += ln(90, y, 580, y, 'b2', ' style="stroke:#64748b"')
        for x in range(120, 561, 55): s += circ(x, y, 7, '#38bdf8', 'none')
    s += ln(148, 60, 260, y1, 'b2', ' style="stroke:#fbbf24"') + ln(260, y1, 372, 60, 'b2', ' style="stroke:#fbbf24"')
    s += ln(130, 60, 330, y2, 'b2', ' style="stroke:#34d399"') + ln(330, y2, 530, 60, 'b2', ' style="stroke:#34d399"')
    s += arrow(600, y1, 600, y2, 'b2', '#fb7185', 5) + arrow(600, y2, 600, y1, 'b2', '#fb7185', 5)
    s += txt(612, 190, 'd', 'sm', 'start')
    s += txt(284, 140, 'θ', 'sm', 'start') + txt(352, 210, 'θ', 'sm', 'start')
    s += txt(330, 266, 'The lower ray travels an extra 2d sin θ. When that equals a whole number of wavelengths the', 'sm')
    s += txt(330, 284, 'two reflections add and a spot appears; otherwise they cancel. Measuring the angles of hundreds', 'sm')
    s += txt(330, 302, 'of such spots gives the unit cell, and their intensities give the positions of the atoms.', 'sm')
    return svg(660, 314, 'Bragg diffraction from two lattice planes', s)

def fig_cv():
    p = Plot(80, 60, 470, 190, (-0.25, 0.7), (-1.2, 1.2))
    s = txt(20, 22, 'A reversible one-electron couple by cyclic voltammetry', 'ti', 'start')
    s += p.axes('E vs reference (V)', 'current', (-0.2, 0.0, 0.2, 0.4, 0.6), ())
    fwd = [(0.7, 0.02), (0.5, 0.0), (0.4, -0.04), (0.33, -0.12), (0.27, -0.32), (0.22, -0.66),
           (0.16, -1.0), (0.11, -0.9), (0.04, -0.7), (-0.05, -0.58), (-0.15, -0.5), (-0.25, -0.44)]
    rev = [(-0.25, -0.42), (-0.15, -0.32), (-0.06, -0.16), (0.04, 0.1), (0.12, 0.48), (0.18, 0.82),
           (0.24, 0.96), (0.28, 1.0), (0.33, 0.9), (0.4, 0.6), (0.5, 0.36), (0.6, 0.24), (0.7, 0.18)]
    s += p.poly(fwd, '#38bdf8', 2.6) + p.poly(rev, '#fb7185', 2.6)
    s += ln(p.X(0.16), p.Y(-1.0), p.X(0.16), p.Y(1.15), 'dash', ' style="stroke:#64748b;stroke-dasharray:4 4"')
    s += ln(p.X(0.28), p.Y(1.0), p.X(0.28), p.Y(1.15), 'dash', ' style="stroke:#64748b;stroke-dasharray:4 4"')
    s += arrow(p.X(0.16), p.Y(1.12), p.X(0.28), p.Y(1.12), 'b2', '#fbbf24', 5)
    s += p.label(0.22, 1.12, 'ΔE_{p} ≈ 59/n mV', 'sm', dy=-8)
    s += p.label(0.16, -1.0, 'E_{pc}', 'sm', 'end', dx=-8, dy=4)
    s += p.label(0.28, 1.0, 'E_{pa}', 'sm', 'start', dx=10, dy=14)
    s += txt(330, 302, 'The two peaks are 59/n mV apart and of equal height, and E_{1/2} is halfway between them.', 'sm')
    s += txt(330, 320, 'A wider gap means slow electron transfer; a missing reverse peak means the oxidized or reduced', 'sm')
    s += txt(330, 338, 'species did not survive long enough to come back.', 'sm')
    return svg(660, 350, 'A reversible cyclic voltammogram', s)

def lesson():
    return md('''
Everything so far has been a prediction. This chapter is about the measurements that test those predictions: which instrument answers which question, what a spectrum of each kind looks like, and the small number of rules that turn a trace into a structure.

## 1. Vibrational spectroscopy

A molecule of N atoms has 3N − 6 vibrational modes (3N − 5 if it is linear). A mode is **infrared active** if it changes the dipole moment, which by symmetry means it transforms as x, y or z; it is **Raman active** if it changes the polarizability, which means it transforms as a quadratic function. In a centrosymmetric molecule no mode can be both, which is the **rule of mutual exclusion** and is often the quickest way to detect a centre of inversion.

The most useful single number in inorganic chemistry is ν(CO). Free carbon monoxide stretches at 2143 cm<sup>−1</sup>. Coordinate it to a metal and the metal donates electron density into the CO π* orbital, which weakens the C–O bond and lowers the frequency. The more electron-rich the metal, the bigger the drop.

''') + fig(fig_co(), 'A single infrared number measures how much electron density the metal is pushing into CO π*.') + md('''
So the frequency reads the charge on the metal directly: anionic carbonyls stretch low, cationic ones stretch high, and a bridging CO (shared between two metals) falls lower still, to 1850–1750 cm<sup>−1</sup> for μ<sub>2</sub> and below 1730 for μ<sub>3</sub>. Replacing one CO by a better σ donor such as a phosphine leaves more density for the remaining carbonyls and lowers their stretches too.

**Counting** the bands is just as useful as measuring them. The number of IR-active C–O stretches follows from the point group alone:

''') + table(['Complex', 'Point group', 'IR-active ν(CO)', 'Raman-active ν(CO)'],
             [[c[0], c[1], str(c[2]), str(c[3])] for c in CARB]) + md('''
''') + fig(fig_bands(), 'One band means trans, four means cis: a structural assignment from one spectrum.') + md('''
## 2. NMR of inorganic compounds

Organic NMR is mostly <sup>1</sup>H and <sup>13</sup>C. Inorganic NMR uses whatever nucleus is informative, and the first question is always the nuclear spin I and the natural abundance.

- **I = 0** (<sup>12</sup>C, <sup>16</sup>O): invisible, and it causes no splitting either.
- **I = ½** (<sup>1</sup>H, <sup>13</sup>C, <sup>19</sup>F, <sup>31</sup>P, <sup>103</sup>Rh, <sup>195</sup>Pt, <sup>119</sup>Sn): sharp lines and simple multiplets.
- **I > ½** (<sup>2</sup>H, <sup>11</sup>B, <sup>14</sup>N, <sup>27</sup>Al, <sup>59</sup>Co): quadrupolar, so lines are often broad.

Coupling to n equivalent nuclei of spin I gives **2nI + 1** lines, which reduces to the familiar n + 1 rule for spin-½. Abundance matters as much as spin: <sup>31</sup>P is 100% abundant, so every phosphorus couples; <sup>195</sup>Pt is only 33.8% abundant, so two thirds of the molecules show an unsplit line and one third shows a doublet, giving the characteristic 1:4:1 **satellite** pattern.

''') + fig(fig_nmr(), 'A fully abundant spin-½ neighbour gives a 1:1 doublet; a third-abundant one gives 1:4:1 satellites.') + md('''
Two other features are specific to this field. **Paramagnetic** compounds give enormously shifted and broadened signals, which is a nuisance but also the basis of the **Evans method**: dissolve the paramagnetic sample with an inert reference, measure how far the solvent line shifts, and you have the magnetic susceptibility and so μ<sub>eff</sub>, in an ordinary NMR tube. And **fluxional** molecules average their environments: PF<sub>5</sub> has axial and equatorial fluorines but shows one doublet, because Berry pseudorotation exchanges them faster than the NMR timescale. Cooling the sample until the exchange slows is how the two environments are recovered.

## 3. EPR, Mössbauer and magnetism

**EPR** detects unpaired electrons. The resonance condition is ΔE = gμ<sub>B</sub>B<sub>0</sub> = hν, and g (2.0023 for a free electron) shifts away from that value through spin–orbit coupling in a way that identifies the orbital holding the electron. Coupling to a metal nucleus of spin I splits the signal into **2I + 1** hyperfine lines: four for <sup>63</sup>Cu (I = 3/2), six for <sup>55</sup>Mn (I = 5/2), eight for <sup>51</sup>V (I = 7/2). An eight-line spectrum near g = 1.97 is a vanadyl complex and nothing else.

**Mössbauer spectroscopy** uses the recoil-free absorption of γ-rays by <sup>57</sup>Fe (and a few other nuclei, notably <sup>119</sup>Sn). Two numbers come out of it. The **isomer shift** δ reports the s-electron density at the nucleus, so it separates Fe(II) from Fe(III) and high spin from low spin. The **quadrupole splitting** ΔE<sub>Q</sub> reports how asymmetric the electric field at the nucleus is, which is large for high-spin Fe(II) and nearly zero for high-spin Fe(III), whose d<sup>5</sup> shell is spherical. It is the standard way to analyse iron in minerals, proteins and catalysts, because it sees every iron site at once and counts them.

**Magnetic measurements** give the number of unpaired electrons. A balance or a SQUID magnetometer gives the molar susceptibility χ<sub>M</sub>, and

<p class="eq">μ_{eff} = 2.828 √(χ_{M}T) μ_{B}</p>

which is compared with the spin-only value √(n(n + 2)). Measuring χ against temperature separates the cases: a paramagnet obeying the Curie law has χ = C/T, so a plot of 1/χ against T is a straight line through the origin; a non-zero intercept (the Curie–Weiss θ) means the spins are talking to each other, with θ > 0 for ferromagnetic coupling and θ < 0 for antiferromagnetic.

## 4. Mass spectrometry

Besides a molecular mass, a mass spectrum gives an isotope pattern, and for the halogens and several metals that pattern counts atoms.

''') + fig(fig_iso(), 'Chlorine gives a 3:1 pair, bromine a 1:1 pair, and n atoms give the binomial expansion of that ratio.') + md('''
The same logic works for metals with distinctive patterns: ruthenium and molybdenum have seven stable isotopes each and give instantly recognizable clusters, while fluorine, phosphorus and iodine are monoisotopic and contribute nothing.

## 5. Diffraction

X-ray diffraction is the only method that returns a structure rather than evidence about one. Constructive interference between planes separated by d happens when

<p class="eq">nλ = 2d sin θ</p>

''') + fig(fig_bragg(), 'The lower ray travels an extra 2d sin θ; when that is a whole number of wavelengths, a reflection appears.') + md('''
A **powder** pattern gives the unit cell and identifies a phase by fingerprint, and the positions of missing reflections (systematic absences) identify the lattice type: a body-centred lattice extinguishes every reflection with h + k + l odd, a face-centred lattice every one with mixed-parity indices. A **single-crystal** experiment measures thousands of intensities and returns bond lengths to a thousandth of an ångström. Its weakness is hydrogen, which scatters X-rays very poorly; neutron diffraction, which scatters from nuclei, is the answer when hydrogen positions matter.

## 6. Electrochemistry and photoelectron spectroscopy

**Cyclic voltammetry** sweeps the potential and records the current. For a reversible one-electron couple the forward and reverse peaks are 59/n mV apart, equal in height, and E<sub>1/2</sub> is their average.

''') + fig(fig_cv(), 'A reversible couple: two peaks 59/n mV apart with equal currents, and E₁⁄₂ halfway between.') + md('''
A missing reverse peak means the product decomposed; a peak separation that grows with scan rate means slow electron transfer. Changing the ligands and watching E<sub>1/2</sub> move is the cleanest way to measure how electron-rich a metal centre is, and it tracks ν(CO) closely.

**Photoelectron spectroscopy** measures binding energies directly: a photon of known energy ejects an electron, and E<sub>binding</sub> = hν − E<sub>kinetic</sub>. UV photoelectron spectroscopy probes valence levels and was the experiment that confirmed the MO ordering in N<sub>2</sub> and CO; **XPS** uses X-rays to reach core levels, whose binding energies shift by a few electronvolts with oxidation state, and it samples only the top few nanometres, which makes it the standard surface and catalyst technique.

''') + ex('Assign an isomer', 'A molybdenum complex Mo(CO)_{4}(PPh_{3})_{2} shows one strong band at 1900 cm^{−1} in the carbonyl region. Which isomer is it?',
    'The trans isomer is D_{4h}, and of its four C–O stretches (a_{1g} + b_{1g} + e_{u}) only the doubly degenerate e_{u} mode changes the dipole moment, so only **one** band is IR active. The cis isomer is C_{2v}, where all four stretches are IR active and four bands appear. One band means **trans**.') + ex(
    'Read a satellite pattern', 'A ^{31}P{^{1}H} spectrum shows a single resonance flanked by two small lines of about a quarter the central intensity. What does it tell you?',
    'A 1:4:1 pattern is the signature of coupling to a spin-½ nucleus that is only about a third abundant. In 66.2% of molecules the ^{195}Pt is NMR-silent and gives the central line; in 33.8% it splits the signal into a doublet, half of which goes to each satellite, so each outer line is 16.9% against 66.2%, roughly 1:4:1. The phosphorus is **bound to platinum**, and the satellite separation is ^{1}J(Pt–P).') + ex(
    'Use Bragg’s law', 'A first-order reflection from a set of planes appears at θ = 15.9° with Cu Kα radiation (λ = 154.2 pm). What is the spacing?',
    'd = nλ/(2 sin θ) = 154.2/(2 × sin 15.9°) = 154.2/(2 × 0.274) = **281 pm**. That is close to the Cl–Cl plane spacing in rock salt, where the familiar 2.82 Å figure comes from.') + md('''
## 7. Choosing the right method

''') + table(['Question', 'Method'], [[t[0][0].upper() + t[0][1:], t[1]] for t in TECH[:8]]) + md('''
## 8. Common mistakes

- Expecting a mode to be both IR and Raman active in a centrosymmetric molecule. The rule of mutual exclusion forbids it.
- Counting carbonyl bands without first assigning the point group. The count follows from the symmetry, not from the number of CO ligands.
- Forgetting natural abundance when predicting an NMR pattern. Spin-½ is not enough; <sup>195</sup>Pt gives satellites, not a doublet.
- Using the n + 1 rule on a quadrupolar nucleus. The rule is 2nI + 1.
- Reading a fluxional molecule's single averaged signal as a single environment.
- Quoting a spin-only moment for a 4d, 5d or lanthanide ion, where spin–orbit coupling makes it wrong.
- Treating a powder pattern as a structure. It identifies a phase and gives the cell; it does not give atom positions.
- Reporting a cyclic voltammogram as reversible without checking that the reverse peak is there and the separation is near 59/n mV.

## 9. Check yourself

- How many IR-active C–O stretches does fac-Mo(CO)<sub>3</sub>(PMe<sub>3</sub>)<sub>3</sub> have, and how many does the mer isomer have?
- Put [Mn(CO)<sub>6</sub>]<sup>+</sup>, Cr(CO)<sub>6</sub> and [V(CO)<sub>6</sub>]<sup>−</sup> in order of ν(CO), and explain the order.
- A <sup>19</sup>F spectrum shows a 1:1:1:1 quartet. What is the neighbouring nucleus?
- How many EPR hyperfine lines would you expect from a single <sup>55</sup>Mn (I = 5/2)?
- A complex with M = 420 shows peaks at 420, 422 and 424 in a 9:6:1 ratio. How many chlorines does it contain?
- What does a cyclic voltammogram with a forward peak and no reverse peak tell you?

## Summary

A molecule has 3N − 6 vibrations; symmetry decides which are IR active, which are Raman active, and in a centrosymmetric molecule never both. ν(CO) measures back-bonding and so the electron density at the metal, running from 2143 cm<sup>−1</sup> in free CO down below 1800 in a carbonylmetallate, while the number of C–O bands identifies the isomer. NMR needs spin and abundance together: 2nI + 1 lines, satellites from partly abundant nuclei, averaged signals from fluxional molecules, and the Evans method for susceptibility in solution. EPR counts hyperfine lines as 2I + 1 and reads g; Mössbauer separates iron oxidation and spin states through the isomer shift and quadrupole splitting; magnetic susceptibility against temperature distinguishes simple paramagnetism from coupled spins. Mass spectrometry counts halogens from binomial isotope patterns. Bragg's law nλ = 2d sin θ underlies both powder identification and single-crystal structure determination. Cyclic voltammetry tests reversibility with a 59/n mV peak separation, and photoelectron spectroscopy measures binding energies directly, with XPS reading oxidation states at a surface.
''')

CARDS = [('Number of vibrations', '3N − 6, or 3N − 5 for a linear molecule.'),
         ('IR active', 'The mode changes the dipole moment: it transforms as x, y or z.'),
         ('Raman active', 'The mode changes the polarizability: it transforms as a quadratic function.'),
         ('Rule of mutual exclusion', 'In a centrosymmetric molecule no mode is both IR and Raman active.'),
         ('Free CO stretch', '2143 cm^{−1}; every coordinated CO comes in below it.'),
         ('What lowers ν(CO)', 'Back-bonding into π*: a negative charge, more donating co-ligands, a more reduced metal.'),
         ('Bridging CO', 'μ_{2} at 1850–1750 cm^{−1}, μ_{3} below 1730: a lower stretch than any terminal CO.'),
         ('M(CO)_{6} bands', 'One IR-active stretch (t_{1u}) and two Raman-active (a_{1g}, e_{g}).'),
         ('cis vs trans M(CO)_{4}L_{2}', 'Four IR bands for cis (C_{2v}), one for trans (D_{4h}).'),
         ('fac vs mer M(CO)_{3}L_{3}', 'Two IR bands for fac (C_{3v}), three for mer (C_{2v}).'),
         ('Nuclear spin and NMR', 'I = 0 is invisible; I = ½ gives sharp lines; I > ½ is quadrupolar and broad.'),
         ('Multiplicity rule', '2nI + 1 lines from n equivalent neighbours of spin I; n + 1 for spin-½.'),
         ('^{31}P NMR', 'Spin-½ and 100% abundant: one signal per phosphorus environment.'),
         ('Satellites', 'A partly abundant spin-½ nucleus such as ^{195}Pt (33.8%) gives a 1:4:1 pattern.'),
         ('Fluxionality', 'Exchange faster than the NMR timescale averages environments: PF_{5} gives one doublet.'),
         ('Evans method', 'The shift of the solvent line in a paramagnetic solution gives χ and so μ_{eff}.'),
         ('EPR resonance condition', 'ΔE = gμ_{B}B_{0} = hν; g = 2.0023 for a free electron.'),
         ('EPR hyperfine lines', '2I + 1 from the metal nucleus: 4 for ^{63}Cu, 6 for ^{55}Mn, 8 for ^{51}V.'),
         ('Mössbauer isomer shift', 's-electron density at the nucleus: separates Fe(II) from Fe(III), high spin from low.'),
         ('Quadrupole splitting', 'Asymmetry of the electric field: large for high-spin Fe(II), near zero for high-spin Fe(III).'),
         ('Magnetic moment from susceptibility', 'μ_{eff} = 2.828√(χ_{M}T) μ_{B}; compare with √(n(n + 2)).'),
         ('Curie and Curie–Weiss', 'χ = C/T, or C/(T − θ); θ > 0 ferromagnetic coupling, θ < 0 antiferromagnetic.'),
         ('Chlorine isotope pattern', '^{35}Cl : ^{37}Cl ≈ 3 : 1, so one Cl gives M and M+2 at 3:1 and two give 9:6:1.'),
         ('Bromine isotope pattern', '^{79}Br : ^{81}Br ≈ 1 : 1, so one Br gives 1:1 and two give 1:2:1.'),
         ('Monoisotopic elements', 'F, P, I, Na, Al, Co, Au: they add nothing to the isotope pattern.'),
         ('Bragg’s law', 'nλ = 2d sin θ.'),
         ('Systematic absences', 'Body-centred: h + k + l odd absent. Face-centred: mixed-parity hkl absent.'),
         ('Neutron diffraction', 'Scatters from nuclei, so it locates hydrogen, which X-rays barely see.'),
         ('Reversible CV', 'ΔE_{p} ≈ 59/n mV, equal peak currents, E_{1/2} = (E_{pa} + E_{pc})/2.'),
         ('Missing reverse peak', 'The oxidized or reduced species decomposed before the scan came back.'),
         ('Photoelectron spectroscopy', 'E_{binding} = hν − E_{kinetic}; UPS probes valence levels, XPS core levels and surfaces.'),
         ('XPS chemical shift', 'Core binding energies rise by a few eV with oxidation state, which reads the state at a surface.')]

CONCEPT = [
    ('Why does coordinating CO to a metal lower its stretching frequency?',
     'The metal donates electron density into the CO π* orbital, which weakens the C–O bond',
     ['The metal pulls electron density out of the C–O σ bond', 'The CO becomes heavier on coordination',
      'The metal restricts the vibration mechanically'],
     'π back-bonding populates an orbital that is antibonding between C and O. The more electron-rich the metal, the bigger the drop: 2143 cm^{−1} free, 1748 in [Ti(CO)_{6}]^{2−}.'),
    ('A metal carbonyl complex M(CO)_{4}L_{2} shows one C–O band. Which isomer is it?',
     'trans', ['cis', 'Neither: one band is impossible', 'It could be either'],
     'The trans isomer is D_{4h} and only its e_{u} stretch is IR active. The cis isomer is C_{2v}, where all four stretches are allowed and four bands appear.'),
    ('What does the rule of mutual exclusion tell you?',
     'If no vibration is both IR and Raman active, the molecule has a centre of inversion',
     ['Every vibration is either IR or Raman active in any molecule',
      'IR and Raman always give the same information', 'Only linear molecules are Raman active'],
     'In a centrosymmetric molecule, g modes are Raman active and u modes IR active, and never both. Comparing the two spectra is a quick symmetry test.'),
    ('How many lines does coupling to one ^{11}B nucleus (I = 3/2) give?', 'Four, of equal intensity',
     ['Two, of equal intensity', 'Three, in a 1:2:1 ratio', 'Four, in a 1:3:3:1 ratio'],
     '2nI + 1 = 2(1)(3/2) + 1 = 4, and coupling to a single nucleus gives equal intensities. The 1:3:3:1 pattern comes from three equivalent spin-½ neighbours instead.'),
    ('Why does ^{195}Pt give satellites rather than a clean doublet?',
     'It is only 33.8% abundant, so two thirds of the molecules contain an NMR-silent platinum',
     ['Its spin is greater than ½', 'It relaxes too quickly to couple',
      'Its coupling constant is too small to resolve'],
     'The 66.2% with a silent isotope give the central line; the 33.8% give a doublet whose halves appear as the outer lines, for a pattern close to 1:4:1.'),
    ('PF_{5} has axial and equatorial fluorines but its ^{19}F spectrum is one doublet. Why?',
     'Berry pseudorotation exchanges the two environments faster than the NMR timescale',
     ['All five fluorines really are equivalent in the ground state',
      'The axial signals are too broad to see', 'Phosphorus decoupling removes the difference'],
     'Cooling the sample slows the exchange until the two environments separate. Averaged spectra from fluxional molecules are common in main-group and organometallic chemistry.'),
    ('What does the Evans NMR method measure?', 'The magnetic susceptibility, and so μ_{eff}, of a solute in solution',
     ['The exact oxidation state of the metal', 'The coupling constant to the metal nucleus',
      'The rate of ligand exchange'],
     'A paramagnetic solute shifts the solvent resonance, and the size of the shift gives χ. It needs nothing beyond an ordinary NMR tube with a sealed capillary of reference.'),
    ('How many hyperfine lines does a single ^{51}V nucleus (I = 7/2) give in an EPR spectrum?',
     'Eight', ['Seven', 'Four', 'Two'],
     '2I + 1 = 8. The eight-line pattern of a vanadyl complex near g = 1.97 is one of the most recognizable spectra in the field.'),
    ('What does the Mössbauer isomer shift report?',
     'The s-electron density at the iron nucleus, which separates oxidation and spin states',
     ['The number of ligands bound to iron', 'The magnetic ordering temperature',
      'The symmetry of the unit cell'],
     'The companion number, the quadrupole splitting, reports how asymmetric the electric field is: large for high-spin Fe(II) and nearly zero for the spherical d^{5} of high-spin Fe(III).'),
    ('A complex shows peaks at M, M+2 and M+4 in a 1:2:1 ratio. What does it contain?',
     'Two bromine atoms', ['Two chlorine atoms', 'One bromine atom', 'One chlorine and one bromine'],
     '^{79}Br and ^{81}Br are almost equally abundant, so n bromines give a binomial pattern: 1:1 for one, 1:2:1 for two, 1:3:3:1 for three. Two chlorines would give 9:6:1.'),
    ('What does a plot of 1/χ against T that is linear with a negative intercept on the T axis tell you?',
     'Curie–Weiss behaviour with θ < 0: the spins couple antiferromagnetically',
     ['The sample is diamagnetic', 'The sample obeys the simple Curie law',
      'The measurement was made above the decomposition temperature'],
     'χ = C/(T − θ). A line through the origin means isolated spins; θ > 0 means ferromagnetic coupling and θ < 0 antiferromagnetic.'),
    ('Why is neutron diffraction used when hydrogen positions matter?',
     'Neutrons scatter from nuclei, so hydrogen scatters as strongly as any other atom',
     ['Neutrons have a much shorter wavelength than X-rays', 'Hydrogen absorbs X-rays too strongly',
      'Neutron data need no phase information'],
     'X-rays scatter from electrons, and hydrogen has only one, so it is nearly invisible in an X-ray structure. Metal hydride positions almost always need neutrons.'),
    ('A cyclic voltammogram shows a reduction peak but no oxidation peak on the return scan. What does that mean?',
     'The reduced species decomposed before the scan came back',
     ['The couple is reversible', 'The scan rate was too slow to see it',
      'Two electrons were transferred instead of one'],
     'Reversibility needs both peaks, roughly equal in height and 59/n mV apart. A missing reverse peak means a chemical step followed the electron transfer.'),
    ('What makes XPS the standard technique for a catalyst surface?',
     'Core-level binding energies shift with oxidation state, and the escaping electrons come from only the top few nanometres',
     ['It gives bond lengths directly', 'It works only on single crystals',
      'It measures the bulk composition of the whole sample'],
     'E_{binding} = hν − E_{kinetic}. The shallow sampling depth is the point: it reports the chemistry of the surface rather than the bulk.'),
]

def bank(B, n):
    def g_nuco(r):
        four = r.sample(NUCO, 4)
        while len({x[1] for x in four}) < 4: four = r.sample(NUCO, 4)
        if r.random() < .5:
            best = max(four, key=lambda x: x[1])
            q, word = 'Which of these has the highest ν(CO)?', 'highest'
        else:
            best = min(four, key=lambda x: x[1])
            q, word = 'Which of these has the lowest ν(CO)?', 'lowest'
        return mc(q, best[0], [x[0] for x in four if x is not best],
                  '%s is %s at %d cm^{−1} (the others are %s). %s'
                  % (best[0], word, best[1], ', '.join('%d' % x[1] for x in four if x is not best), best[2]))

    def g_nuco2(r):
        sp, v, note = r.choice(NUCO[1:])
        return fill('%s has ν(CO) = %d cm^{−1}. By how many wavenumbers is that below free CO?' % (sp, v), [2143 - v],
                    'Free CO stretches at 2143 cm^{−1}, so the drop is 2143 − %d = %d cm^{−1}. %s' % (v, 2143 - v, note),
                    u='cm^{−1}', tol=1e-9)

    def g_co(r):
        return g_nuco(r) if r.random() < .6 else g_nuco2(r)
    B.add('ic10_co', n, 'Reading ν(CO)', g_co, 24)

    def g_bands2(r):
        name, pg, ir, ram, note = r.choice(CARB)
        if r.random() < .5:
            w = [str(x) for x in (1, 2, 3, 4, 5) if x != ir]
            return mc('How many IR-active C–O stretching bands does %s (%s) show?' % (name, pg), str(ir), w[:3], note)
        w = [str(x) for x in (1, 2, 3, 4, 5) if x != ram]
        return mc('How many Raman-active C–O stretches does %s (%s) have?' % (name, pg), str(ram), w[:3],
                  '%s In Raman the count is %d.%s' % (note, ram,
                  ' With a centre of inversion the IR and Raman lists share nothing.' if pg in ('O_{h}', 'D_{4h}') else ''))
    B.add('ic10_bands', n, 'Counting carbonyl bands', g_bands2, 12)

    def g_isomer(r):
        obs, right, wrong = r.choice([('one band', 'trans-M(CO)_{4}L_{2}', 'cis-M(CO)_{4}L_{2}'),
                                      ('four bands', 'cis-M(CO)_{4}L_{2}', 'trans-M(CO)_{4}L_{2}'),
                                      ('two bands', 'fac-M(CO)_{3}L_{3}', 'mer-M(CO)_{3}L_{3}'),
                                      ('three bands', 'mer-M(CO)_{3}L_{3}', 'fac-M(CO)_{3}L_{3}')])
        metal = r.choice(['Mo', 'W', 'Cr', 'Mn', 'Re'])
        ligand = r.choice(['PPh_{3}', 'PMe_{3}', 'NH_{3}', 'py'])
        note = {c[0]: c[4] for c in CARB}[right]
        kind = right.split('-')[0]
        return mc('A carbonyl complex of %s with %s ligands shows %s in the C–O region. Which isomer is it?' % (metal, ligand, obs),
                  kind, [wrong.split('-')[0], 'either: the two give the same count', 'neither: that count is impossible'], note)
    B.add('ic10_isomer', n, 'Assigning an isomer from the IR', g_isomer, 12)

    def g_modes(r):
        sp, N, lin = r.choice([('H_{2}O', 3, False), ('CO_{2}', 3, True), ('NH_{3}', 4, False), ('BF_{3}', 4, False),
                               ('CH_{4}', 5, False), ('SF_{6}', 7, False), ('PCl_{5}', 6, False), ('XeF_{4}', 5, False),
                               ('HCN', 3, True), ('C_{2}H_{2}', 4, True), ('SO_{2}', 3, False), ('PF_{3}', 4, False),
                               ('[Ni(CO)_{4}]', 9, False), ('N_{2}O', 3, True)])
        v = 3 * N - (5 if lin else 6)
        return fill('How many vibrational modes does %s have?' % sp, [v],
                    '%s has %d atoms and is %s, so it has 3N − %d = %d modes.' % (sp, N, 'linear' if lin else 'non-linear', 5 if lin else 6, v),
                    u='modes', tol=1e-9)
    t = B.add('ic10_modes', n, 'Counting vibrational modes', g_modes, 14); t['rush'] = True

    def g_mult(r):
        nuc, I, ab, note = r.choice([x for x in NUC if x[1] <= 3.5])
        k = r.randint(1, 3) if I == 0.5 else 1
        lines = int(2 * k * I + 1)
        return fill('Into how many lines does coupling to %s %s %s (I = %s) split a signal?'
                    % ('a single' if k == 1 else ('two', 'three')[k - 2], nuc, 'nucleus' if k == 1 else 'equivalent nuclei',
                       '½' if I == 0.5 else ('%g' % I if I == int(I) else '%d/2' % int(2 * I))),
                    [lines], '2nI + 1 = 2(%d)(%s) + 1 = %d.' % (k, '½' if I == 0.5 else '%g' % I, lines), u='lines', tol=1e-9)
    t = B.add('ic10_mult', n, 'NMR multiplicity', g_mult, 16); t['rush'] = True

    def g_nuc(r):
        nuc, I, ab, note = r.choice(NUC)
        if r.random() < .5:
            w = [x for x in ['½', '0', '1', '3/2', '5/2', '7/2'] if x != ('½' if I == 0.5 else ('%g' % I if I == int(I) else '%d/2' % int(2 * I)))]
            right = '½' if I == 0.5 else ('%g' % I if I == int(I) else '%d/2' % int(2 * I))
            return mc('What is the nuclear spin of %s?' % nuc, right, w[:3], note)
        sharp = I == 0.5
        return mc('Would you expect %s to give sharp NMR lines or broad ones?' % nuc,
                  'sharp' if sharp else 'broad', ['broad' if sharp else 'sharp', 'no signal at all', 'two signals'],
                  '%s has I = %s, so it is %s. %s' % (nuc, '½' if I == 0.5 else '%g' % I,
                  'not quadrupolar and gives sharp lines' if sharp else 'quadrupolar, which broadens its lines and those of its neighbours', note))
    B.add('ic10_nuc', n, 'Spin and abundance', g_nuc, 18)

    EPRN = [x for x in NUC if x[1] >= 1] + [('^{53}Cr', 1.5, 9.5, 'I = 3/2, so four lines, though only a tenth of chromium is magnetic.'),
                                            ('^{95}Mo', 2.5, 15.9, 'I = 5/2: six lines.'),
                                            ('^{61}Ni', 1.5, 1.1, 'I = 3/2, but rare enough that most nickel gives no hyperfine at all.')]

    def g_epr(r):
        nuc, I, ab, note = r.choice(EPRN)
        lines = int(2 * I + 1)
        Is = '%g' % I if I == int(I) else '%d/2' % int(2 * I)
        if r.random() < .5:
            return fill('How many hyperfine lines does a single %s nucleus (I = %s) give in an EPR spectrum?' % (nuc, Is),
                        [lines], '2I + 1 = %d. %s' % (lines, note), u='lines', tol=1e-9)
        w = [x for x in ['2', '3', '4', '5', '6', '7', '8'] if x != str(lines)]
        r.shuffle(w)
        return mc('An EPR spectrum of a complex of %s shows hyperfine structure. How many lines should it have?' % nuc,
                  str(lines), w[:3], 'The metal nucleus has I = %s, and 2I + 1 = %d. %s' % (Is, lines, note))
    t = B.add('ic10_epr', n, 'EPR hyperfine lines', g_epr, 16); t['rush'] = True

    def g_iso(r):
        lab, peaks, ratio, why = r.choice(ISO)
        others = [x[2] for x in ISO if x[2] != ratio]; r.shuffle(others)
        if r.random() < .5:
            return mc('A molecule contains %s. What is the pattern of its molecular ion?' % lab, ratio, others[:3], why)
        return mc('A molecular ion shows peaks in a %s ratio. What does the molecule contain?' % ratio,
                  lab, [x[0] for x in ISO if x[2] != ratio][:3], why)
    B.add('ic10_iso', n, 'Isotope patterns', g_iso, 14)

    def g_bragg(r):
        lam, k, d = r.choice(BRAGG)
        d_pm = d * 100
        th = math.degrees(math.asin(k * lam / (2 * d_pm)))
        if r.random() < .5:
            return fill('A reflection of order %d appears at θ = %.1f° with λ = %.1f pm. What is the plane spacing d, in pm?'
                        % (k, th, lam), [round(d_pm)],
                        'd = nλ/(2 sin θ) = %d × %.1f/(2 × sin %.1f°) = %d pm.' % (k, lam, th, round(d_pm)),
                        u='pm', tol=max(3, 0.02 * d_pm))
        return fill('Planes %d pm apart are examined with λ = %.1f pm. At what angle θ does the order-%d reflection appear, in degrees?'
                    % (round(d_pm), lam, k), ['%.1f' % th],
                    'sin θ = nλ/(2d) = %d × %.1f/(2 × %d) = %.3f, so θ = %.1f°.' % (k, lam, round(d_pm), k * lam / (2 * d_pm), th),
                    u='degrees', tol=0.3)
    B.add('ic10_bragg', n, 'Bragg’s law', g_bragg, 14, lv=2)

    def g_mu(n_):
        def g(r):
            chi = r.choice([0.0015, 0.0022, 0.0038, 0.0049, 0.0061, 0.0074, 0.0092, 0.0110, 0.0128, 0.0145])
            T = r.choice([295, 298, 300])
            m = 2.828 * math.sqrt(chi * T)
            return fill('A complex has χ_{M} = %.4f cm³/mol at %d K. What is μ_{eff}, in Bohr magnetons?' % (chi, T),
                        ['%.2f' % m],
                        'μ_{eff} = 2.828√(χ_{M}T) = 2.828 × √(%.4f × %d) = **%.2f μ_{B}**, which is closest to the spin-only value for %d unpaired electrons.'
                        % (chi, T, m, min(range(6), key=lambda k: abs(math.sqrt(k * (k + 2)) - m))),
                        u='μ_{B}', tol=0.05)
        return g
    B.add('ic10_mu', n, 'Magnetic moment from susceptibility', g_mu(n), 16, lv=2)

    def g_tech(r):
        q, right, why = r.choice(TECH)
        w = [x[1] for x in TECH if x[1] != right]; r.shuffle(w)
        return mc('Which method would you use to find %s?' % q, right, w[:3], why)
    t = B.add('ic10_tech', n, 'Choosing a method', g_tech, 14); t['rush'] = True

    def g_cv(r):
        q = r.randint(0, 3)
        if q == 0:
            nn = r.choice([1, 2, 3])
            return fill('What peak separation ΔE_{p} do you expect for a reversible %d-electron couple, in mV?' % nn,
                        [round(59 / nn)], 'ΔE_{p} ≈ 59/n = 59/%d ≈ %d mV at room temperature.' % (nn, round(59 / nn)),
                        u='mV', tol=2)
        if q == 1:
            a, b = r.choice([(0.42, 0.36), (0.18, 0.12), (-0.05, -0.11), (0.74, 0.68), (0.31, 0.25)])
            return fill('A reversible couple has E_{pa} = %.2f V and E_{pc} = %.2f V. What is E_{1/2}, in volts?' % (a, b),
                        ['%.2f' % ((a + b) / 2)], 'E_{1/2} = (E_{pa} + E_{pc})/2 = (%.2f + %.2f)/2 = %.3f V, and the 60 mV separation confirms one electron.' % (a, b, (a + b) / 2),
                        u='V', tol=0.006)
        if q == 2:
            return mc('A voltammogram shows a reduction peak and no return oxidation peak. What does that mean?',
                      'the reduced species decomposed before the reverse scan',
                      ['the couple is reversible', 'two electrons were transferred', 'the scan rate was too high'],
                      'Reversibility needs both peaks. A missing reverse wave means a chemical reaction followed the electron transfer.')
        return mc('A couple gives ΔE_{p} = 180 mV, growing with scan rate. What does that indicate?',
                  'slow electron transfer: the couple is quasi-reversible',
                  ['a reversible one-electron couple', 'a reversible three-electron couple', 'a completely irreversible chemical step'],
                  'A reversible one-electron couple stays near 59 mV at any scan rate. A separation that grows with scan rate is the signature of sluggish electron transfer.')
    B.add('ic10_cv', n, 'Cyclic voltammetry', g_cv, 14)

    def g_concept(r):
        q, right, wrongs, e = r.choice(CONCEPT)
        return mc(q, right, wrongs, e)
    B.add('ic10_concept', n, 'Methods in words', g_concept, 14)

    def g_match(r):
        rows = r.sample([('ν(CO) at 1790 cm^{−1}', 'a strongly back-bonded anionic carbonyl'),
                         ('one C–O band', 'a trans-M(CO)_{4}L_{2} complex'),
                         ('a 1:4:1 ^{31}P pattern', 'phosphorus bound to platinum'),
                         ('eight EPR lines', 'coupling to a single ^{51}V nucleus'),
                         ('isomer shift and quadrupole splitting', 'Mössbauer spectroscopy'),
                         ('nλ = 2d sin θ', 'the condition for a diffraction peak'),
                         ('ΔE_{p} = 59 mV', 'a reversible one-electron couple'),
                         ('a 9:6:1 molecular ion', 'two chlorine atoms'),
                         ('E_{binding} = hν − E_{kinetic}', 'photoelectron spectroscopy'),
                         ('μ_{eff} = 2.828√(χ_{M}T)', 'the magnetic moment from susceptibility'),
                         ('one averaged ^{19}F doublet from PF_{5}', 'fluxional exchange faster than the NMR timescale'),
                         ('no mode both IR and Raman active', 'a centre of inversion')], 4)
        return match('Match each observation with what it means.', [a for a, b in rows], [b for a, b in rows],
                     'Each of these is a one-line diagnosis, and together they are most of what an inorganic characterization section contains.')
    B.add('ic10_match', n, 'Match the observation', g_match, 12, lv=2)

RANK = []
_r = random.Random('ic10')
for items, e in [(['free CO', '[Mn(CO)_{6}]^{+}', 'Cr(CO)_{6}', '[V(CO)_{6}]^{−}'],
                  '2143 > 2090 > 2000 > 1859 cm^{−1}: the more electron-rich the metal, the more back-bonding and the lower the stretch.'),
                 (['Ni(CO)_{4}', 'Fe(CO)_{5}', '[Co(CO)_{4}]^{−}', '[Fe(CO)_{4}]^{2−}'],
                  '2057 > 2022 > 1890 > 1790 cm^{−1}: charge is what matters most.')]:
    for _ in range(2): RANK.append(rank('misc', 'Order by ν(CO), highest wavenumber first.', items, e, _r))
RANK.append(rank('misc', 'Order by the number of IR-active C–O stretches, most first.',
                 ['cis-M(CO)_{4}L_{2}', 'mer-M(CO)_{3}L_{3}', 'fac-M(CO)_{3}L_{3}', 'trans-M(CO)_{4}L_{2}'],
                 'Four, three, two and one: lower symmetry allows more bands.', _r))
RANK.append(rank('misc', 'Order by the number of EPR hyperfine lines, most first.',
                 ['^{51}V (I = 7/2)', '^{55}Mn (I = 5/2)', '^{63}Cu (I = 3/2)', '^{1}H (I = 1/2)'],
                 '2I + 1 gives 8, 6, 4 and 2.', _r))
RANK.append(rank('misc', 'Order by the number of vibrational modes, most first.',
                 ['SF_{6}', 'CH_{4}', 'NH_{3}', 'CO_{2}'],
                 '15, 9, 6 and 4 (CO_{2} is linear, so 3N − 5).', _r))
RANK.append(rank('misc', 'Order these nuclei by natural abundance, highest first.',
                 ['^{31}P', '^{63}Cu', '^{195}Pt', '^{13}C'],
                 '100%, 69.2%, 33.8% and 1.1%: abundance decides whether you see a multiplet, satellites or nothing.', _r))
