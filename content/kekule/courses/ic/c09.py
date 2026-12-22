import math, random
from common import md, fig, ex, table, txt, ln, svg, arrow, circ, rect, Plot, bars, mc, fill, multi, match, num_choices, rank, drill, COL
from icfig import orb, level, tie, barycentre
from data_ic import DIONS, MNAME

CH = dict(n=9, short='Terms and Spectra', title='Terms, Tanabe–Sugano Diagrams and Electronic Spectra', color='#fb7185')

# ---------- term data ----------
# d count -> (term letter, L, S)
TERM = {0: ('S', 0, 0.0), 1: ('D', 2, 0.5), 2: ('F', 3, 1.0), 3: ('F', 3, 1.5), 4: ('D', 2, 2.0),
        5: ('S', 0, 2.5), 6: ('D', 2, 2.0), 7: ('F', 3, 1.5), 8: ('F', 3, 1.0), 9: ('D', 2, 0.5), 10: ('S', 0, 0.0)}
LETTER = {0: 'S', 1: 'P', 2: 'D', 3: 'F', 4: 'G', 5: 'H', 6: 'I'}
LVAL = {v: k for k, v in LETTER.items()}
SPLIT = {'S': ['A_{1g}'], 'P': ['T_{1g}'], 'D': ['E_{g}', 'T_{2g}'],
         'F': ['A_{2g}', 'T_{1g}', 'T_{2g}'], 'G': ['A_{1g}', 'E_{g}', 'T_{1g}', 'T_{2g}']}
BANDS = {0: 0, 1: 1, 2: 3, 3: 3, 4: 1, 5: 0, 6: 1, 7: 3, 8: 3, 9: 1, 10: 0}

def mult(S): return int(2 * S + 1)
def tsym(d):
    l, L, S = TERM[d]
    return '^{%d}%s' % (mult(S), l)
def micro(d): return math.comb(10, d)

# ν1 = Δo directly for these d counts
DIRECT = {1, 3, 4, 6, 8, 9}
SPECTRA = [('[Ti(H_{2}O)_{6}]^{3+}', 'Ti', 3, 1, 20300, 'violet'),
           ('[V(H_{2}O)_{6}]^{3+}', 'V', 3, 2, 17200, 'green'),
           ('[Cr(H_{2}O)_{6}]^{3+}', 'Cr', 3, 3, 17400, 'violet'),
           ('[Cr(NH_{3})_{6}]^{3+}', 'Cr', 3, 3, 21500, 'yellow'),
           ('[Cr(CN)_{6}]^{3−}', 'Cr', 3, 3, 26600, 'yellow'),
           ('[CrCl_{6}]^{3−}', 'Cr', 3, 3, 13600, 'green'),
           ('[Mn(H_{2}O)_{6}]^{2+}', 'Mn', 2, 5, 7800, 'very pale pink'),
           ('[Fe(H_{2}O)_{6}]^{2+}', 'Fe', 2, 6, 10400, 'pale green'),
           ('[Co(H_{2}O)_{6}]^{2+}', 'Co', 2, 7, 9300, 'pink'),
           ('[Co(NH_{3})_{6}]^{3+}', 'Co', 3, 6, 22900, 'orange-yellow'),
           ('[Ni(H_{2}O)_{6}]^{2+}', 'Ni', 2, 8, 8500, 'green'),
           ('[Ni(NH_{3})_{6}]^{2+}', 'Ni', 2, 8, 10750, 'blue'),
           ('[Ni(en)_{3}]^{2+}', 'Ni', 2, 8, 11500, 'violet'),
           ('[Cu(H_{2}O)_{6}]^{2+}', 'Cu', 2, 9, 12600, 'pale blue')]

# (absorbed colour, approximate λ/nm, colour seen)
COLOUR = [('violet', 410, 'yellow'), ('blue', 450, 'orange'), ('blue-green', 490, 'red'),
          ('green', 520, 'purple'), ('yellow', 580, 'blue'), ('orange', 610, 'blue-green'),
          ('red', 680, 'green')]

# (ε, label, note)
EPSK = [(0.03, 'spin-forbidden d–d', 'Both selection rules broken, so the band is almost invisible: this is why high-spin d^{5} ions are so faintly coloured.'),
        (0.2, 'spin-forbidden d–d', 'ΔS ≠ 0 kills the intensity: ε below about 1.'),
        (12, 'Laporte-forbidden d–d in a centrosymmetric complex', 'Only vibronic coupling gives it any intensity at all, so ε is 10–100.'),
        (40, 'Laporte-forbidden d–d in a centrosymmetric complex', 'A typical octahedral d–d band: weak, ε 10–100.'),
        (90, 'Laporte-forbidden d–d in a centrosymmetric complex', 'Still a vibronically allowed d–d band; a hundredfold weaker than charge transfer.'),
        (260, 'd–d in a complex with no centre of inversion', 'A tetrahedral complex has no inversion centre, so the Laporte rule is relaxed by d–p mixing: ε 100–1,000.'),
        (700, 'd–d in a complex with no centre of inversion', 'Tetrahedral d–d bands are the intense ones: [CoCl_{4}]^{2−} is a deep blue.'),
        (2400, 'charge transfer', 'Both spin and Laporte allowed, so ε runs from 1,000 to 50,000.'),
        (9000, 'charge transfer', 'Nothing forbidden about it: this is the intensity of permanganate or a bipyridine complex.'),
        (18000, 'charge transfer', 'Only a fully allowed transition reaches ε of this size.')]

CT = [('MnO_{4}^{−}', 'LMCT', 'Mn(VII) is d^{0}, so there are no d electrons to excite; the intense purple is oxide → metal charge transfer.'),
      ('CrO_{4}^{2−}', 'LMCT', 'Cr(VI) is d^{0}. The yellow comes from oxide → chromium charge transfer.'),
      ('Cr_{2}O_{7}^{2−}', 'LMCT', 'Another d^{0} oxoanion: orange from O → Cr charge transfer.'),
      ('[FeBr_{4}]^{−}', 'LMCT', 'A high oxidation state with an easily oxidized ligand: bromide → iron(III).'),
      ('HgS', 'LMCT', 'Sulfide is very easily oxidized, so the S → Hg band falls in the visible: cinnabar is red.'),
      ('[Co(NH_{3})_{5}I]^{2+}', 'LMCT', 'Iodide is the most easily oxidized halide, so the I → Co(III) band is lowest in energy.'),
      ('[Fe(bpy)_{3}]^{2+}', 'MLCT', 'A low oxidation state with a π-acceptor ligand: Fe(II) → bipyridine π*, which is why it is so deeply red.'),
      ('[Ru(bpy)_{3}]^{2+}', 'MLCT', 'The classic photosensitizer: Ru(II) → bpy π*, and the excited state lives long enough to do chemistry.'),
      ('[Fe(phen)_{3}]^{2+}', 'MLCT', 'Ferroin, the redox indicator: Fe(II) → phenanthroline π*.'),
      ('[W(CO)_{6}]', 'MLCT', 'A zero-valent metal with the best π acceptor there is: W → CO π*.'),
      ('[Cu(phen)_{2}]^{+}', 'MLCT', 'Cu(I) is d^{10}, so no d–d band is possible; the colour is metal → ligand charge transfer.'),
      ('[Ni(CO)_{4}]', 'MLCT', 'Ni(0) is d^{10}: again no d–d transition, so any band is metal → ligand.')]

# (ion, free-ion B, complex, B in the complex)
NEPH = [('Cr^{3+}', 918, '[Cr(H_{2}O)_{6}]^{3+}', 725), ('Cr^{3+}', 918, '[Cr(NH_{3})_{6}]^{3+}', 657),
        ('Cr^{3+}', 918, '[Cr(CN)_{6}]^{3−}', 520), ('Ni^{2+}', 1041, '[Ni(H_{2}O)_{6}]^{2+}', 940),
        ('Ni^{2+}', 1041, '[Ni(NH_{3})_{6}]^{2+}', 890), ('Ni^{2+}', 1041, '[Ni(en)_{3}]^{2+}', 850),
        ('Co^{3+}', 1100, '[Co(NH_{3})_{6}]^{3+}', 615), ('Co^{3+}', 1100, '[Co(CN)_{6}]^{3−}', 460),
        ('Mn^{2+}', 860, '[Mn(H_{2}O)_{6}]^{2+}', 790), ('Fe^{3+}', 1015, '[Fe(H_{2}O)_{6}]^{3+}', 770),
        ('V^{3+}', 862, '[V(H_{2}O)_{6}]^{3+}', 665), ('Co^{2+}', 971, '[Co(H_{2}O)_{6}]^{2+}', 825)]

# ---------- figures ----------
def fig_terms():
    s = txt(20, 22, 'The free-ion terms of a d^{2} ion', 'ti', 'start')
    s += txt(20, 44, 'energies in units of the Racah parameter B, taking C = 4B', 'sm', 'start')
    base, px = 290, 4.2
    def Y(e): return base - (e + 8) * px
    for e, lab, side, col in [(42, '^{1}S (1 microstate)', 'right', '#a78bfa'),
                              (12, '^{1}G (9)', 'right', '#38bdf8'),
                              (7, '^{3}P (9)', 'left', '#fb7185'),
                              (5, '^{1}D (5)', 'right', '#38bdf8'),
                              (-8, '^{3}F (21), the ground term', 'left', '#34d399')]:
        s += orb(330, Y(e), 0, lab, 150, col, side)
    s += arrow(236, 290, 236, 70, 'b2', '#64748b', 6)
    s += '<text class="sm" transform="translate(226 180) rotate(-90)" text-anchor="middle">energy</text>'
    s += txt(330, 322, 'Two d electrons can be arranged in 45 ways. Those 45 microstates group into five terms, and the', 'sm')
    s += txt(330, 340, 'one with the largest spin and then the largest L, ^{3}F, lies lowest: that is Hund’s rule.', 'sm')
    return svg(660, 352, 'Free-ion terms of a d2 ion', s)

def fig_split():
    s = txt(20, 22, 'What an octahedral field does to a free-ion term', 'ti', 'start')
    s += txt(170, 62, 'a D term: d^{1}, d^{4}, d^{6}, d^{9}', 'at')
    s += orb(100, 160, 0, 'D (5-fold)', 52, '#38bdf8', 'left')
    s += orb(250, 118, 0, 'E_{g}', 52, '#38bdf8', 'right') + orb(250, 202, 0, 'T_{2g}', 52, '#38bdf8', 'right')
    s += tie(126, 160, 224, 118) + tie(126, 160, 224, 202)
    s += txt(490, 62, 'an F term: d^{2}, d^{3}, d^{7}, d^{8}', 'at')
    s += orb(420, 160, 0, 'F (7-fold)', 52, '#fb7185', 'left')
    s += orb(560, 110, 0, 'T_{1g}', 52, '#fb7185', 'right') + orb(560, 160, 0, 'T_{2g}', 52, '#fb7185', 'right') + orb(560, 210, 0, 'A_{2g}', 52, '#fb7185', 'right')
    s += tie(446, 160, 534, 110) + tie(446, 160, 534, 160) + tie(446, 160, 534, 210)
    s += txt(330, 254, 'The degeneracy is conserved: 5 = 2 + 3 and 7 = 1 + 3 + 3. An S term does not split at all', 'sm')
    s += txt(330, 272, '(it becomes A_{1g}) and a P term stays 3-fold (T_{1g}). Which of the three F components lies lowest', 'sm')
    s += txt(330, 290, 'depends on the d count: A_{2g} for d^{3} and d^{8}, T_{1g} for d^{2} and d^{7}.', 'sm')
    return svg(660, 302, 'Splitting of free-ion terms in an octahedral field', s)

def fig_orgel():
    s = txt(20, 22, 'The Orgel diagram for D terms', 'ti', 'start')
    cx, cy = 330, 190
    s += ln(40, cy, 620, cy, 'ax')
    s += ln(cx, 70, cx, cy, 'dash', ' style="stroke:#64748b;stroke-dasharray:4 4"')
    s += txt(cx, cy + 20, '0', 'sm')
    s += ln(cx, cy, 610, 86, 'b2', ' style="stroke:#38bdf8"') + ln(cx, cy, 610, 294, 'b2', ' style="stroke:#fb7185"')
    s += ln(cx, cy, 50, 86, 'b2', ' style="stroke:#fb7185"') + ln(cx, cy, 50, 294, 'b2', ' style="stroke:#38bdf8"')
    s += txt(616, 82, 'E_{g}', 'sm', 'start') + txt(616, 298, 'T_{2g}', 'sm', 'start')
    s += txt(44, 82, 'T_{2g}', 'sm', 'end') + txt(44, 298, 'E_{g}', 'sm', 'end')
    s += arrow(540, 268, 540, 112, 'b2', '#fbbf24', 7) + arrow(540, 112, 540, 268, 'b2', '#fbbf24', 7)
    s += txt(548, 154, 'Δ_{o}', 'sm', 'start')
    s += txt(180, 330, 'd^{4}, d^{9} octahedral', 'at') + txt(180, 348, 'd^{1}, d^{6} tetrahedral', 'sm')
    s += txt(490, 330, 'd^{1}, d^{6} octahedral', 'at') + txt(490, 348, 'd^{4}, d^{9} tetrahedral', 'sm')
    s += txt(330, 330, '← field strength →', 'sm')
    s += txt(330, 380, 'One straight line of each colour: a D-term ion has exactly one spin-allowed d–d band, and its', 'sm')
    s += txt(330, 398, 'energy is Δ itself. The two halves are mirror images, which is the hole formalism: adding a hole', 'sm')
    s += txt(330, 416, 'or swapping octahedral for tetrahedral turns the diagram upside down.', 'sm')
    return svg(660, 428, 'Orgel diagram for D-term ions', s)

def fig_ts():
    p = Plot(70, 56, 480, 210, (0, 40), (0, 80))
    s = txt(20, 22, 'A Tanabe–Sugano diagram for d^{6}, drawn schematically', 'ti', 'start')
    s += p.axes('Δ_{o}/B', 'E/B', (0, 10, 20, 30, 40), (0, 20, 40, 60, 80))
    s += p.poly([(0, 0), (20, 0)], '#34d399', 3)
    s += p.poly([(20, 0), (40, 0)], '#38bdf8', 3)
    s += p.poly([(0, 14), (20, 36)], '#34d399')
    s += p.poly([(20, 0), (40, 58)], '#34d399')
    s += p.poly([(20, 22), (40, 40)], '#38bdf8')
    s += p.poly([(20, 44), (40, 72)], '#38bdf8')
    s += ln(p.X(20), p.Y(0), p.X(20), p.Y(80), 'dash', ' style="stroke:#fbbf24;stroke-dasharray:5 4"')
    s += p.label(20, 80, 'spin crossover', 'sm', dy=-8)
    s += p.label(10, 0, '^{5}T_{2g} (high spin)', 'sm', dy=-10)
    s += p.label(31, 0, '^{1}A_{1g} (low spin)', 'sm', dy=-10)
    s += p.label(9, 23, '^{5}E_{g}', 'sm', 'end', dx=-4)
    s += p.label(40, 58, '^{5}T_{2g}', 'sm', 'start', dx=6)
    s += p.label(40, 40, '^{1}T_{1g}', 'sm', 'start', dx=6)
    s += p.label(40, 72, '^{1}T_{2g}', 'sm', 'start', dx=6)
    s += txt(330, 318, 'The ground state is always drawn along the x axis, so the whole diagram kinks at the crossover.', 'sm')
    s += txt(330, 336, 'Left of the dashed line the complex is high spin and only one spin-allowed band is possible; right', 'sm')
    s += txt(330, 354, 'of it the complex is low spin and the allowed bands are singlet to singlet.', 'sm')
    return svg(660, 366, 'Tanabe-Sugano diagram for d6', s)

def _gauss(x, c, h, w): return h * math.exp(-((x - c) / w) ** 2)

def fig_spectrum():
    s = txt(20, 22, 'Two spectra on two very different scales', 'ti', 'start')
    p = Plot(70, 66, 230, 170, (5, 32), (0, 14))
    s += p.axes('ν̄ (10^{3} cm^{−1})', 'ε', (10, 20, 30), (0, 5, 10))
    s += p.curve(lambda x: _gauss(x, 8.5, 2.5, 1.6) + _gauss(x, 13.8, 5.0, 2.2) + _gauss(x, 25.3, 12.0, 2.6), 5, 32, '#34d399')
    s += txt(185, 48, '[Ni(H_{2}O)_{6}]^{2+}: three weak d–d bands', 'at')
    p2 = Plot(400, 66, 210, 170, (12, 40), (0, 3))
    s += p2.axes('ν̄ (10^{3} cm^{−1})', 'ε (10^{3})', (20, 30, 40), (0, 1, 2, 3))
    s += p2.curve(lambda x: _gauss(x, 19.0, 2.4, 2.4) + _gauss(x, 32.0, 1.6, 2.6), 12, 40, '#a78bfa')
    s += txt(505, 48, 'MnO_{4}^{−}: one intense CT band', 'at')
    s += txt(330, 300, 'The ε axes differ by a factor of about 500. A weak, broad band in the visible means a d–d', 'sm')
    s += txt(330, 318, 'transition; an intense one means charge transfer, and in permanganate it is the only option,', 'sm')
    s += txt(330, 336, 'because Mn(VII) has no d electrons at all.', 'sm')
    return svg(660, 348, 'd-d bands against a charge-transfer band', s)

def fig_ct():
    s = txt(20, 22, 'Three kinds of transition on one ligand field diagram', 'ti', 'start')
    s += orb(300, 86, 0, 'ligand π* (empty)', 120, '#a78bfa', 'right')
    s += orb(300, 150, 0, 'e_{g}* (metal d)', 120, '#fb7185', 'right')
    s += orb(300, 200, 6, 't_{2g} (metal d)', 120, '#fb7185', 'right')
    s += orb(300, 286, 2, 'ligand σ and π (filled)', 120, '#38bdf8', 'right')
    s += arrow(252, 200, 252, 150, 'b2', '#fbbf24', 6) + txt(244, 180, 'd–d', 'sm', 'end')
    s += arrow(210, 286, 210, 150, 'b2', '#34d399', 6) + txt(202, 222, 'LMCT', 'sm', 'end')
    s += arrow(168, 200, 168, 86, 'b2', '#a78bfa', 6) + txt(160, 146, 'MLCT', 'sm', 'end')
    s += txt(330, 332, 'A d–d band is weak and sits in the visible. LMCT is favoured by a high oxidation state and an', 'sm')
    s += txt(330, 350, 'easily oxidized ligand (I^{−}, S^{2−}, O^{2−}); MLCT by a low oxidation state and a π acceptor (CO,', 'sm')
    s += txt(330, 368, 'bpy, phen). Both are fully allowed, so both are intense.', 'sm')
    return svg(660, 380, 'd-d, LMCT and MLCT transitions', s)

def lesson():
    return md('''
Chapter 8 gave every complex a single number, Δ<sub>o</sub>, and used it to predict spin states and magnetism. That is enough for magnetism but not for colour. A d<sup>3</sup> ion does not give one absorption band, it gives three, and no single-orbital picture explains why. The missing ingredient is electron–electron repulsion, and the language for it is the term.

## 1. Microstates and term symbols

A d<sup>2</sup> ion has two electrons to place in ten spin-orbitals, which can be done in C(10,2) = 45 ways. Each way is a **microstate**. The microstates are not all at the same energy, because two electrons in the same region of space repel each other more than two in different regions. They sort themselves into groups called **terms**, written

<p class="eq">^{2S+1}L</p>

where S is the total spin and L the total orbital angular momentum, written as a letter: L = 0, 1, 2, 3, 4 give S, P, D, F, G. The superscript 2S + 1 is the **multiplicity**. A term holds (2S + 1)(2L + 1) microstates, and the whole set must account for every one: for d<sup>2</sup>, <sup>3</sup>F (21) + <sup>1</sup>D (5) + <sup>3</sup>P (9) + <sup>1</sup>G (9) + <sup>1</sup>S (1) = 45.

This way of combining the individual ℓ and s values into a total L and a total S first, and only then letting them interact, is **Russell–Saunders coupling**. It works well for the 3d metals, where electron repulsion is much larger than spin–orbit coupling. For 4d and especially 5d metals, and for the lanthanides and actinides, spin–orbit coupling is no longer a small correction and the scheme has to be patched or abandoned.

''') + fig(fig_terms(), 'The 45 microstates of d² sort into five terms; the ground term has the largest multiplicity and then the largest L.') + md('''
## 2. Finding the ground term

You do not need the whole set, only the lowest one, and Hund's rules give it directly:

1. The largest S wins.
2. Among those, the largest L wins.
3. J = |L − S| for a less than half-filled shell, J = L + S for more than half-filled.

In practice: draw the five d orbitals, fill them following Hund's rule, add the m<sub>s</sub> values to get S, add the m<sub>ℓ</sub> values to get the largest possible L. For d<sup>2</sup>, two parallel electrons in m<sub>ℓ</sub> = +2 and +1 give S = 1 and L = 3, so the ground term is <sup>3</sup>F. The pattern across the row is symmetric, because a shell more than half full behaves like the holes in it:

''') + table(['d count', 'Ground term', 'Microstates', 'd count', 'Ground term', 'Microstates'],
             [['d^{1}', '^{2}D', '10', 'd^{6}', '^{5}D', '210'],
              ['d^{2}', '^{3}F', '45', 'd^{7}', '^{4}F', '120'],
              ['d^{3}', '^{4}F', '120', 'd^{8}', '^{3}F', '45'],
              ['d^{4}', '^{5}D', '210', 'd^{9}', '^{2}D', '10'],
              ['d^{5}', '^{6}S', '252', 'd^{10}', '^{1}S', '1']]) + md('''
d<sup>5</sup> is the odd one out: five parallel electrons, one in each orbital, give L = 0 and S = 5/2, so the ground term is <sup>6</sup>S, spherically symmetric and with no orbital contribution at all.

## 3. Terms in a ligand field

A term is a set of states, and a ligand field splits it exactly as it splits a set of orbitals, by symmetry. The results are worth memorizing:

''') + table(['Free-ion term', 'Degeneracy', 'Components in O_{h}'],
             [['S', '1', 'A_{1g}'], ['P', '3', 'T_{1g}'], ['D', '5', 'E_{g} + T_{2g}'],
              ['F', '7', 'A_{2g} + T_{1g} + T_{2g}'], ['G', '9', 'A_{1g} + E_{g} + T_{1g} + T_{2g}']]) + md('''
The components carry the multiplicity of the parent term, so the D term of d<sup>1</sup> gives <sup>2</sup>T<sub>2g</sub> and <sup>2</sup>E<sub>g</sub>, and the gap between them is Δ<sub>o</sub>. In a tetrahedral field the labels lose the g (there is no inversion centre) and the order inverts.

''') + fig(fig_split(), 'Degeneracy is conserved in the splitting: 5 = 2 + 3 for a D term, 7 = 1 + 3 + 3 for an F term.') + md('''
## 4. Orgel diagrams and the hole formalism

An **Orgel diagram** plots the energies of the components against the field strength for the weak-field, high-spin cases. There are only two of them, one for D-term ions and one for F-term ions, and each is drawn double-sided so that it covers octahedral and tetrahedral geometries at once.

''') + fig(fig_orgel(), 'The D-term Orgel diagram. The two halves are mirror images, which is the hole formalism in one picture.') + md('''
The mirror symmetry is the **hole formalism**: one electron in an empty d shell and one hole in a full one behave the same way but with the sign of the field reversed. So d<sup>1</sup> octahedral, d<sup>9</sup> tetrahedral, d<sup>6</sup> octahedral and d<sup>4</sup> tetrahedral all share one diagram, and the other four share its mirror image. Counting the lines gives the number of spin-allowed d–d bands without any calculation:

- **D-term ions** (d<sup>1</sup>, d<sup>4</sup>, d<sup>6</sup>, d<sup>9</sup>): one band, and its energy is Δ itself.
- **F-term ions** (d<sup>2</sup>, d<sup>3</sup>, d<sup>7</sup>, d<sup>8</sup>): three bands, because the P term of the same multiplicity lies close enough to be reached.
- **High-spin d<sup>5</sup>**: no spin-allowed band at all. Every excited term has a different multiplicity, which is why Mn(II) salts are almost colourless.

For d<sup>3</sup> and d<sup>8</sup>, where the ground component is A<sub>2g</sub>, the lowest band (A<sub>2g</sub> → T<sub>2g</sub>) is exactly Δ<sub>o</sub>. For d<sup>2</sup> and d<sup>7</sup> the ground component is T<sub>1g</sub> and the lowest band is not Δ<sub>o</sub>, which is a standard trap.

## 5. Racah parameters and Tanabe–Sugano diagrams

The separations between terms of a free ion are described by the **Racah parameters** A, B and C. A is common to every term and cancels out of any transition energy, so only B and C matter, and for most purposes only B, which is about 500–1,100 cm<sup>−1</sup> for a 3d ion. The gap between the F and P terms of a d<sup>2</sup> or d<sup>3</sup> ion is 15B.

B is always **smaller in a complex than in the free ion**. The d electrons are partly delocalized onto the ligands, so they are further apart on average and repel less. This is the **nephelauxetic** ("cloud-expanding") effect, measured by

<p class="eq">β = B(complex) / B(free ion)</p>

which runs from about 0.9 for fluoride down to 0.3 for iodide or cyanide. A small β means a covalent metal–ligand bond, and the nephelauxetic series F<sup>−</sup> > H<sub>2</sub>O > NH<sub>3</sub> > ox<sup>2−</sup> > Cl<sup>−</sup> > CN<sup>−</sup> > Br<sup>−</sup> > I<sup>−</sup> orders ligands by how covalently they bind, which is not the same order as the spectrochemical series.

A **Tanabe–Sugano diagram** plots E/B against Δ<sub>o</sub>/B for one d count, with the ground state held along the horizontal axis. Because the axes are divided by B, the diagram is universal; because the ground state is the baseline, every line on it is a transition energy you can read off directly. For d<sup>4</sup> to d<sup>7</sup> there is a vertical line where the ground state changes from high spin to low spin, and the whole diagram kinks there.

''') + fig(fig_ts(), 'Left of the crossover line the ground state is the high-spin quintet; right of it, the low-spin singlet.') + md('''
To use one: measure two band positions, take their ratio, slide along the diagram until two calculated ratios match, read Δ<sub>o</sub>/B off the x axis and E/B off the y axis, then get Δ<sub>o</sub> and B separately. That one procedure turns a spectrum into both the ligand field strength and the covalency.

## 6. Selection rules and why d–d bands are weak

Two rules decide whether a transition happens at all.

- **The spin rule**: ΔS = 0. A transition that changes the number of unpaired electrons is forbidden.
- **The Laporte rule**: in a centrosymmetric molecule, only g ↔ u transitions are allowed. All five d orbitals are g, so every d–d transition in an octahedral complex is forbidden.

Both are broken in practice, which is why octahedral complexes are coloured at all. **Vibronic coupling** is the usual escape: an asymmetric vibration momentarily destroys the inversion centre, and for that instant the transition is allowed. Spin–orbit coupling gives a much weaker leak for the spin rule. The results are reliable enough to use as a diagnosis:

''') + table(['Transition', 'ε (dm³ mol^{−1} cm^{−1})', 'Example'],
             [['spin-forbidden d–d', '< 1', '[Mn(H_{2}O)_{6}]^{2+}, barely pink'],
              ['Laporte-forbidden d–d, centrosymmetric', '10–100', '[Ni(H_{2}O)_{6}]^{2+}, pale green'],
              ['d–d with no inversion centre', '100–1,000', '[CoCl_{4}]^{2−}, deep blue'],
              ['charge transfer', '1,000–50,000', 'MnO_{4}^{−}, intense purple']]) + md('''
That is why a tetrahedral cobalt(II) complex is far more strongly coloured than the octahedral aqua ion of the same metal, and why the blue of a dilute [CoCl<sub>4</sub>]<sup>2−</sup> solution swamps the pink of [Co(H<sub>2</sub>O)<sub>6</sub>]<sup>2+</sup>.

''') + fig(fig_spectrum(), 'A d–d spectrum and a charge-transfer band, with ε axes that differ by a factor of about 500.') + md('''
## 7. Charge-transfer bands

A **charge-transfer** transition moves an electron between the metal and a ligand rather than between two metal orbitals. Nothing about it is forbidden, so it is one to three orders of magnitude more intense than a d–d band, and when it falls in the visible it dominates the colour completely.

- **LMCT** (ligand to metal): favoured by a high oxidation state and an easily oxidized ligand. MnO<sub>4</sub><sup>−</sup>, CrO<sub>4</sub><sup>2−</sup> and Cr<sub>2</sub>O<sub>7</sub><sup>2−</sup> are the standard cases, and the giveaway is that all three metals are d<sup>0</sup>, so a d–d band is impossible.
- **MLCT** (metal to ligand): favoured by a low oxidation state and a π-acceptor ligand. [Fe(bpy)<sub>3</sub>]<sup>2+</sup>, [Ru(bpy)<sub>3</sub>]<sup>2+</sup> and the metal carbonyls are the standard cases.
- **Intervalence** charge transfer moves an electron between two metal centres in different oxidation states, which is where Prussian blue gets its colour.

''') + fig(fig_ct(), 'Three transitions on one diagram: the weak d–d band between metal levels, and the two allowed charge-transfer bands.') + md('''
Within a series, the LMCT energy tracks how easily the ligand gives up an electron, so for the halides the band moves to lower energy down the group: [Co(NH<sub>3</sub>)<sub>5</sub>X]<sup>2+</sup> is yellow for X = Cl, orange for Br and brown for I.

## 8. Reading colour off a spectrum

The colour you see is the complement of the colour absorbed. A complex that absorbs at 500 nm (blue-green) looks red; one that absorbs at 600 nm (orange) looks blue-green. Converting between a wavelength and a transition energy needs only

<p class="eq">ν̄ (cm^{−1}) = 10^{7} / λ (nm)</p>

so a band at 500 nm is 20,000 cm<sup>−1</sup>, which for a d<sup>1</sup>, d<sup>3</sup>, d<sup>8</sup> or d<sup>9</sup> complex is Δ<sub>o</sub> directly. [Ti(H<sub>2</sub>O)<sub>6</sub>]<sup>3+</sup> absorbs at 493 nm and is violet, giving Δ<sub>o</sub> = 20,300 cm<sup>−1</sup> — and its band has a shoulder, because the e<sub>g</sub><sup>1</sup> excited state is Jahn–Teller distorted.

''') + ex('Count the bands', 'How many spin-allowed d–d bands do you expect from [Cr(H_{2}O)_{6}]^{3+}, [Mn(H_{2}O)_{6}]^{2+} and [Ti(H_{2}O)_{6}]^{3+}?',
    'Cr(III) is d^{3}, an F-term ion, so **three** bands (^{4}A_{2g} → ^{4}T_{2g}, ^{4}T_{1g}(F), ^{4}T_{1g}(P)); two of them fall in the visible and the third in the UV. Mn(II) is high-spin d^{5}, ground term ^{6}S, and no excited term is a sextet, so **none** are spin-allowed: the salts are almost colourless. Ti(III) is d^{1}, a D-term ion, so exactly **one** band, at Δ_{o}.') + ex(
    'Turn a spectrum into Δ_{o}', 'A d^{8} nickel complex absorbs its lowest-energy band at 1,176 nm. What is Δ_{o}?',
    'ν̄ = 10^{7}/1176 = **8,500 cm^{−1}**. For d^{8} the ground component is ^{3}A_{2g} and the lowest band is ^{3}A_{2g} → ^{3}T_{2g}, which is Δ_{o} exactly, so Δ_{o} = 8,500 cm^{−1}. That is [Ni(H_{2}O)_{6}]^{2+}, and the ammine complex gives 10,750 cm^{−1} because NH_{3} sits above H_{2}O in the spectrochemical series.') + ex(
    'Diagnose a band', 'A yellow solution of a chromium(VI) salt has ε = 4,800 at 370 nm. What kind of transition is it?',
    'ε of several thousand rules out any d–d band, forbidden or not. Chromium(VI) is **d^{0}**, so there are no d electrons to excite in the first place. It must be **LMCT**: an oxide lone pair promoted into an empty chromium orbital.') + md('''
## 9. Common mistakes

- Reporting the lowest band as Δ<sub>o</sub> for a d<sup>2</sup> or d<sup>7</sup> ion. It is Δ<sub>o</sub> only when the ground component is A<sub>2g</sub> or E<sub>g</sub>: d<sup>1</sup>, d<sup>3</sup>, d<sup>4</sup>, d<sup>6</sup>, d<sup>8</sup>, d<sup>9</sup>.
- Expecting d<sup>5</sup> high spin to be strongly coloured. Every transition from <sup>6</sup>S is spin-forbidden.
- Using the free-ion B in a Tanabe–Sugano fit. B is always reduced in the complex; that reduction is the measurement you want.
- Confusing the nephelauxetic series with the spectrochemical series. Cyanide is near the top of one and near the bottom of the other.
- Calling an intense band a d–d transition. Above ε ≈ 1,000 it is charge transfer.
- Forgetting that a tetrahedral complex has no centre of inversion, so its d–d bands are not Laporte-forbidden and are much stronger.
- Reporting the colour absorbed as the colour seen. They are complements.

## 10. Check yourself

- Give the ground term of the free Co<sup>2+</sup> and Fe<sup>3+</sup> ions, and the number of microstates for each.
- Why does a D term split into exactly two components in an octahedral field, and an F term into three?
- How many spin-allowed bands does an octahedral d<sup>7</sup> complex have, and which of them is Δ<sub>o</sub>?
- [Cr(H<sub>2</sub>O)<sub>6</sub>]<sup>3+</sup> has B = 725 cm<sup>−1</sup> against 918 for the free ion. What is β, and what does it tell you?
- Why is [MnO<sub>4</sub>]<sup>−</sup> intensely coloured when it has no d electrons?
- A complex absorbs at 450 nm with ε = 25. What colour is it, and what kind of transition is this?

## Summary

Electron repulsion splits a d<sup>n</sup> configuration into terms <sup>2S+1</sup>L, and Hund's rules pick the lowest: <sup>2</sup>D, <sup>3</sup>F, <sup>4</sup>F, <sup>5</sup>D, <sup>6</sup>S across the first half of the row, mirrored in the second. An octahedral field splits a D term into E<sub>g</sub> + T<sub>2g</sub> and an F term into A<sub>2g</sub> + T<sub>1g</sub> + T<sub>2g</sub>, which is why D-term ions give one band and F-term ions give three, while high-spin d<sup>5</sup> gives none. Orgel diagrams capture the weak-field cases and show the hole formalism as a mirror symmetry; Tanabe–Sugano diagrams scale everything by the Racah parameter B, hold the ground state on the axis, and show the spin crossover for d<sup>4</sup>–d<sup>7</sup>. B is always smaller in a complex than in the free ion, and β = B(complex)/B(free) measures covalency. Band intensity is a diagnosis: below ε = 1 spin-forbidden, 10–100 a centrosymmetric d–d band, hundreds for a complex with no inversion centre, thousands for charge transfer, which is LMCT with a high oxidation state and an oxidizable ligand and MLCT with a low oxidation state and a π acceptor.
''')

CARDS = [('Term symbol', '^{2S+1}L, with L = 0, 1, 2, 3, 4 written S, P, D, F, G.'),
         ('Microstates in a term', '(2S + 1)(2L + 1).'),
         ('Microstates for d^{n}', 'C(10, n): 10, 45, 120, 210, 252, 210, 120, 45, 10, 1.'),
         ('Russell–Saunders coupling', 'Combine ℓ into L and s into S first; valid when repulsion beats spin–orbit coupling, so for 3d metals.'),
         ('Hund’s rules', 'Largest S, then largest L, then J = |L − S| if less than half full and L + S if more.'),
         ('Ground terms d^{1}–d^{5}', '^{2}D, ^{3}F, ^{4}F, ^{5}D, ^{6}S.'),
         ('Ground terms d^{6}–d^{10}', '^{5}D, ^{4}F, ^{3}F, ^{2}D, ^{1}S: a mirror of the first half.'),
         ('Why d^{5} is special', '^{6}S is spherical: no orbital angular momentum and no spin-allowed d–d band.'),
         ('S and P terms in O_{h}', 'S → A_{1g} (no splitting); P → T_{1g} (no splitting).'),
         ('D term in O_{h}', 'E_{g} + T_{2g}, with the gap equal to Δ_{o}.'),
         ('F term in O_{h}', 'A_{2g} + T_{1g} + T_{2g}; 7 = 1 + 3 + 3.'),
         ('Number of spin-allowed bands', 'One for d^{1}, d^{4}, d^{6}, d^{9}; three for d^{2}, d^{3}, d^{7}, d^{8}; none for high-spin d^{5}.'),
         ('When ν_{1} = Δ_{o}', 'When the ground component is A_{2g} or E_{g}: d^{1}, d^{3}, d^{4}, d^{6}, d^{8}, d^{9}. Not d^{2} or d^{7}.'),
         ('Hole formalism', 'd^{n} octahedral behaves like d^{10−n} tetrahedral, and the diagram inverts.'),
         ('Orgel diagram', 'Weak-field energies against field strength; two diagrams cover all the high-spin ions.'),
         ('Racah parameter B', 'Measures interelectron repulsion; 500–1,100 cm^{−1} for a free 3d ion. F to P gap = 15B.'),
         ('Nephelauxetic ratio', 'β = B(complex)/B(free ion), always less than 1; small β means covalent bonding.'),
         ('Nephelauxetic series', 'F^{−} > H_{2}O > NH_{3} > ox^{2−} > Cl^{−} > CN^{−} > Br^{−} > I^{−} (decreasing β).'),
         ('Tanabe–Sugano axes', 'E/B against Δ_{o}/B, with the ground state along the x axis.'),
         ('Crossover line', 'The vertical line on a d^{4}–d^{7} diagram where the ground state changes from high spin to low spin.'),
         ('Spin selection rule', 'ΔS = 0: a change in the number of unpaired electrons gives ε < 1.'),
         ('Laporte rule', 'g ↔ u only in a centrosymmetric complex, so every octahedral d–d band is forbidden.'),
         ('Vibronic coupling', 'An asymmetric vibration briefly destroys the inversion centre and lends the d–d band ε of 10–100.'),
         ('Why tetrahedral is intense', 'No centre of inversion, so d–p mixing is allowed: ε of 100–1,000.'),
         ('Charge transfer intensity', 'ε 1,000–50,000: fully allowed, and it swamps any d–d band.'),
         ('LMCT', 'High oxidation state plus an oxidizable ligand: MnO_{4}^{−}, CrO_{4}^{2−}, [FeBr_{4}]^{−}, HgS.'),
         ('MLCT', 'Low oxidation state plus a π acceptor: [Ru(bpy)_{3}]^{2+}, [Fe(phen)_{3}]^{2+}, metal carbonyls.'),
         ('Intervalence charge transfer', 'An electron moved between two metals in different oxidation states: Prussian blue.'),
         ('Wavenumber from wavelength', 'ν̄ (cm^{−1}) = 10^{7}/λ (nm): 500 nm is 20,000 cm^{−1}.'),
         ('Colour seen', 'The complement of the colour absorbed: absorb green, look purple.')]

CONCEPT = [
    ('Why does a d^{3} complex give three absorption bands when there is only one value of Δ_{o}?',
     'Electron repulsion splits the configuration into terms, and three of them have the right multiplicity to be reached',
     ['Three different values of Δ_{o} are present in solution', 'Each d electron absorbs separately',
      'The three bands are vibrational, not electronic'],
     'The ^{4}F ground term splits into ^{4}A_{2g} + ^{4}T_{2g} + ^{4}T_{1g}, and the ^{4}P term adds a second ^{4}T_{1g}. Three quartet-to-quartet transitions are possible from the ground state.'),
    ('Why are manganese(II) salts almost colourless?',
     'High-spin d^{5} has a ^{6}S ground term, and no excited term is a sextet, so every d–d transition is spin-forbidden',
     ['Mn^{2+} has no d electrons', 'Δ_{o} is too large to absorb visible light',
      'Mn^{2+} is always tetrahedral'],
     'Breaking both the spin rule and the Laporte rule leaves ε below 1, around a hundredth of a normal d–d band.'),
    ('Which d counts give exactly one spin-allowed d–d band in an octahedral field?',
     'd^{1}, d^{4}, d^{6} and d^{9}', ['d^{2}, d^{3}, d^{7} and d^{8}', 'd^{5} and d^{10} only', 'All of them'],
     'Those are the D-term ions. A D term splits into just two components, so there is one transition, and its energy is Δ_{o}.'),
    ('What does the hole formalism say about d^{1} and d^{9}?',
     'One electron in an empty shell and one hole in a full shell behave the same way with the sign of the field reversed',
     ['They have the same ground term and the same spectrum', 'Both are always low spin',
      'Both have zero crystal field stabilization energy'],
     'That mirror symmetry is why one Orgel diagram covers d^{1} and d^{6} octahedral on one side and d^{4} and d^{9} octahedral on the other.'),
    ('Why is the Racah parameter B smaller in a complex than in the free ion?',
     'The d electrons are partly delocalized onto the ligands, so they repel each other less',
     ['The complex is at a lower temperature', 'The ligand field lowers all the d orbitals equally',
      'B is defined differently for a complex'],
     'That is the nephelauxetic effect, and β = B(complex)/B(free ion) measures it. A small β means strongly covalent bonding.'),
    ('What is plotted on a Tanabe–Sugano diagram?', 'E/B on the vertical axis against Δ_{o}/B on the horizontal axis',
     ['Energy against wavelength', 'ε against wavenumber', 'Δ_{o} against the number of d electrons'],
     'Dividing both axes by B makes the diagram universal for a given d count, and holding the ground state on the x axis makes every line a transition energy.'),
    ('What does the vertical line on a d^{6} Tanabe–Sugano diagram mark?',
     'The spin crossover, where the ground state changes from high spin to low spin',
     ['The value of Δ_{o} for the aqua complex', 'The point where the Laporte rule stops applying',
      'The boundary between octahedral and tetrahedral'],
     'Only d^{4} to d^{7} have such a line, and the whole diagram kinks there because the ground state is drawn along the axis.'),
    ('A complex has ε = 20,000 at 540 nm. What kind of transition is it?',
     'Charge transfer', ['A Laporte-forbidden d–d band', 'A spin-forbidden d–d band',
      'A vibrational overtone'],
     'No d–d transition reaches ε in the thousands. Charge transfer breaks neither selection rule, so it is one to three orders of magnitude more intense.'),
    ('Why is the purple of permanganate certainly not a d–d band?',
     'Mn(VII) is d^{0}: there are no d electrons to excite',
     ['Permanganate is tetrahedral, so d–d bands are forbidden', 'The band is in the visible, not the UV',
      'Manganese is a first-row metal'],
     'The colour is ligand-to-metal charge transfer, an oxide lone pair promoted into an empty manganese orbital.'),
    ('Which conditions favour a metal-to-ligand charge-transfer band?',
     'A low oxidation state on the metal and a π-acceptor ligand',
     ['A high oxidation state and an easily oxidized ligand', 'A d^{0} metal and a hard ligand',
      'A tetrahedral geometry with halide ligands'],
     'The metal must be easy to oxidize and the ligand must have a low-lying empty π*. [Ru(bpy)_{3}]^{2+} is the textbook case; the opposite conditions give LMCT.'),
    ('Why are the d–d bands of [CoCl_{4}]^{2−} so much more intense than those of [Co(H_{2}O)_{6}]^{2+}?',
     'The tetrahedral complex has no centre of inversion, so the Laporte rule is relaxed',
     ['Chloride is a stronger-field ligand', 'The tetrahedral complex has more unpaired electrons',
      'Cobalt is in a higher oxidation state'],
     'With no inversion centre, d and p orbitals can mix, and ε rises from tens to hundreds. The deep blue of the chloride swamps the pale pink of the aqua ion.'),
    ('For which octahedral d counts is the lowest-energy spin-allowed band equal to Δ_{o}?',
     'Those whose ground component is A_{2g} or E_{g}: d^{1}, d^{3}, d^{4}, d^{6}, d^{8}, d^{9}',
     ['Every d count', 'Only d^{5}', 'Only the low-spin complexes'],
     'For d^{2} and d^{7} the ground component is T_{1g}, and the lowest band is not Δ_{o}. Reading Δ_{o} straight off those spectra is a standard mistake.'),
    ('What does the spin selection rule forbid?', 'Any transition that changes the total spin',
     ['Any transition between orbitals of the same parity', 'Any transition in a centrosymmetric molecule',
      'Any transition into an antibonding orbital'],
     'ΔS = 0. Spin–orbit coupling gives a slight leak, so ε is not quite zero, but it stays below about 1.'),
    ('A complex absorbs strongly at 600 nm. What colour does it look?',
     'Blue-green', ['Orange', 'Red', 'Yellow'],
     'Light at 600 nm is orange, and the colour you see is the complement of the colour absorbed.'),
]

def bank(B, n):
    def g_term(r):
        d = r.randint(1, 9)
        l, L, S = TERM[d]
        right = tsym(d)
        w = [tsym(x) for x in (d - 1, d + 1, 10 - d) if 0 <= x <= 10 and tsym(x) != right]
        w += ['^{%d}%s' % (mult(S) + 1, l), '^{%d}%s' % (mult(S), LETTER[max(0, L - 1)])]
        w = [x for x in dict.fromkeys(w) if x != right]
        return mc('What is the ground term of a free d^{%d} ion?' % d, right, w[:3],
                  'Fill the five d orbitals following Hund’s rule: S = %s gives a multiplicity of %d, and the largest possible L is %d, which is written %s. So the ground term is %s.'
                  % (('%g' % S) if S == int(S) else '%d/2' % int(2 * S), mult(S), L, l, right))
    B.add('ic9_term', n, 'Ground terms of free ions', g_term, 18)

    def g_micro(r):
        d = r.randint(1, 9)
        return fill('How many microstates does a free d^{%d} ion have?' % d, [micro(d)],
                    'Choose %d spin-orbitals out of the ten a d shell offers: C(10, %d) = %d.' % (d, d, micro(d)),
                    u='microstates', tol=1e-9)
    t = B.add('ic9_micro', n, 'Counting microstates', g_micro, 9); t['rush'] = True

    def g_degen(r):
        L = r.randint(0, 4); S = r.choice([0, 0.5, 1.0, 1.5, 2.0, 2.5])
        tot = mult(S) * (2 * L + 1)
        return fill('How many microstates does the term ^{%d}%s hold?' % (mult(S), LETTER[L]), [tot],
                    'A term holds (2S + 1)(2L + 1) microstates: %d × %d = %d.' % (mult(S), 2 * L + 1, tot),
                    u='microstates', tol=1e-9)
    t = B.add('ic9_degen', n, 'Degeneracy of a term', g_degen, 20); t['rush'] = True

    def g_split(r):
        l = r.choice(['S', 'P', 'D', 'F', 'G'])
        parts = SPLIT[l]
        right = ' + '.join(parts)
        pool = [['A_{1g}'], ['T_{1g}'], ['E_{g}', 'T_{2g}'], ['A_{2g}', 'T_{1g}', 'T_{2g}'],
                ['A_{1g}', 'E_{g}', 'T_{1g}', 'T_{2g}'], ['E_{g}', 'T_{1g}'], ['A_{1g}', 'T_{2g}']]
        w = [' + '.join(p) for p in pool if ' + '.join(p) != right]
        r.shuffle(w)
        deg = {'S': 1, 'P': 3, 'D': 5, 'F': 7, 'G': 9}[l]
        return mc('Into what does an %s term split in an octahedral field?' % l, right, w[:3],
                  'An %s term is %d-fold degenerate, and the components must add back to %d: %s.' % (l, deg, deg, right))
    B.add('ic9_split', n, 'Splitting of a term in an octahedral field', g_split, 10)

    def g_bands(r):
        d = r.randint(1, 9)
        hs = 'high-spin ' if d in (4, 5, 6, 7) else ''
        b = BANDS[d]
        if d == 5: e = 'The ground term is ^{6}S and no excited term is a sextet, so every d–d transition is spin-forbidden.'
        elif TERM[d][0] == 'D': e = 'A D-term ion: the D term splits into only two components, so there is one spin-allowed band, and it equals Δ_{o}.'
        else: e = 'An F-term ion: the F term gives three components and the P term of the same multiplicity adds a fourth state, giving three spin-allowed transitions from the ground state.'
        return fill('How many spin-allowed d–d bands does an octahedral %sd^{%d} complex have?' % (hs, d), [b],
                    'The free-ion ground term is %s. %s' % (tsym(d), e), u='bands', tol=1e-9)
    t = B.add('ic9_bands', n, 'How many d–d bands?', g_bands, 9); t['rush'] = True

    def g_wave(r):
        lam = r.choice([380, 400, 420, 450, 470, 490, 510, 530, 550, 570, 590, 620, 650, 700, 780, 850, 930, 1050, 1176])
        v = round(1e7 / lam, -1)
        return fill('A complex absorbs at %d nm. What is this in wavenumbers?' % lam, [int(v)],
                    'ν̄ = 10^{7}/λ(nm) = 10^{7}/%d = %s cm^{−1}.' % (lam, '{:,}'.format(int(v))),
                    u='cm^{−1}', tol=max(60, 0.01 * v))
    t = B.add('ic9_wave', n, 'Wavelength to wavenumber', g_wave, 19); t['rush'] = True

    def g_delta(r):
        name, m, ox, d, v, col = r.choice([s for s in SPECTRA if s[3] in DIRECT])
        lam = round(1e7 / v)
        return fill('%s absorbs its lowest-energy band at %d nm. What is Δ_{o}, in cm^{−1}?' % (name, lam), [v],
                    'ν̄ = 10^{7}/%d ≈ %s cm^{−1}. %s is d^{%d}, whose ground component is A_{2g} or E_{g}, so the lowest band is Δ_{o} itself.'
                    % (lam, '{:,}'.format(v), name, d),
                    u='cm^{−1}', tol=200)
    B.add('ic9_delta', n, 'Ligand field splitting from a spectrum', g_delta, 12, lv=2)

    def g_eps(r):
        e_, lab, note = r.choice(EPSK)
        kinds = ['spin-forbidden d–d', 'Laporte-forbidden d–d in a centrosymmetric complex',
                 'd–d in a complex with no centre of inversion', 'charge transfer']
        w = [k for k in kinds if k != lab]
        return mc('A band has ε = %s dm³ mol^{−1} cm^{−1}. What kind of transition is it?' % ('{:,}'.format(e_) if e_ >= 1 else e_),
                  lab, w, note)
    t = B.add('ic9_eps', n, 'Diagnosing a band from ε', g_eps, 10); t['rush'] = True

    def g_ct(r):
        sp, kind, why = r.choice(CT)
        other = 'MLCT (metal to ligand)' if kind == 'LMCT' else 'LMCT (ligand to metal)'
        right = 'LMCT (ligand to metal)' if kind == 'LMCT' else 'MLCT (metal to ligand)'
        return mc('What kind of transition gives %s its colour?' % sp, right,
                  [other, 'a Laporte-forbidden d–d band', 'a spin-forbidden d–d band'], why)
    B.add('ic9_ct', n, 'LMCT or MLCT?', g_ct, 12)

    def g_colour(r):
        ab, lam, seen = r.choice(COLOUR)
        if r.random() < .5:
            w = [c[2] for c in COLOUR if c[2] != seen]; r.shuffle(w)
            return mc('A complex absorbs %s light at about %d nm. What colour does it look?' % (ab, lam), seen, w[:3],
                      'You see the complement of what is absorbed: absorbing %s leaves %s.' % (ab, seen))
        w = [c[0] for c in COLOUR if c[0] != ab]; r.shuffle(w)
        return mc('A complex looks %s. Which colour is it absorbing?' % seen, ab, w[:3],
                  '%s and %s are complements, so a %s complex is absorbing %s light, near %d nm.' % (ab.capitalize(), seen, seen, ab, lam))
    B.add('ic9_colour', n, 'Colour absorbed and colour seen', g_colour, 14)

    def g_beta(r):
        ion, b0, cx, b1 = r.choice(NEPH)
        beta = b1 / b0
        return fill('For %s, B = %d cm^{−1} against %d cm^{−1} for the free %s ion. What is the nephelauxetic ratio β?'
                    % (cx, b1, b0, ion), ['%.2f' % beta],
                    'β = B(complex)/B(free ion) = %d/%d = **%.2f**. Less than 1 because the d electrons are spread onto the ligands and repel each other less; the smaller β is, the more covalent the bonding.'
                    % (b1, b0, beta), u='a ratio', tol=0.02)
    B.add('ic9_beta', n, 'The nephelauxetic ratio', g_beta, 12, lv=2)

    def g_ts(r):
        q = r.randint(0, 3)
        if q == 0:
            return mc('On a Tanabe–Sugano diagram, what is plotted on the horizontal axis?', 'Δ_{o}/B',
                      ['Δ_{o}', 'E/B', 'the wavenumber of the band'],
                      'Both axes are divided by the Racah parameter B, which makes one diagram serve every complex of that d count.')
        if q == 1:
            d = r.choice([4, 5, 6, 7])
            return mc('Does the Tanabe–Sugano diagram for d^{%d} have a spin-crossover line?' % d, 'Yes',
                      ['No, only d^{5} has one', 'No, crossover happens only in tetrahedral fields', 'Only for 4d and 5d metals'],
                      'Every d count from d^{4} to d^{7} has one, because only those have a choice between high and low spin. The diagram kinks at the line because the ground state is drawn along the x axis.')
        if q == 2:
            d = r.choice([1, 2, 3, 8, 9])
            return mc('Does the Tanabe–Sugano diagram for d^{%d} have a spin-crossover line?' % d, 'No',
                      ['Yes', 'Yes, but only above Δ_{o}/B = 30', 'Only for a tetrahedral complex'],
                      'Only d^{4} to d^{7} can change spin state. For d^{%d} the filling is the same whatever the field strength, so there is nothing to cross over.' % d)
        return mc('Why is the ground state drawn along the horizontal axis of a Tanabe–Sugano diagram?',
                  'So that the height of every other line is a transition energy you can read off directly',
                  ['Because the ground state has zero energy', 'Because the ground state never changes',
                   'To make the diagram fit on the page'],
                  'Energies are measured from the ground state, which is what a spectrum gives you. It is also why the diagram kinks at a spin crossover.')
    B.add('ic9_ts', n, 'Reading a Tanabe–Sugano diagram', g_ts, 12)

    def g_concept(r):
        q, right, wrongs, e = r.choice(CONCEPT)
        return mc(q, right, wrongs, e)
    B.add('ic9_concept', n, 'Spectra in words', g_concept, 14)

    def g_match(r):
        rows = r.sample([('^{2}D', 'the ground term of d^{1} and d^{9}'),
                         ('^{6}S', 'the ground term of high-spin d^{5}'),
                         ('β', 'B in the complex divided by B in the free ion'),
                         ('Laporte rule', 'g ↔ u only, so d–d is forbidden in an octahedron'),
                         ('vibronic coupling', 'how a forbidden d–d band gets ε of 10–100'),
                         ('LMCT', 'what colours permanganate'),
                         ('MLCT', 'what colours [Ru(bpy)_{3}]^{2+}'),
                         ('Orgel diagram', 'weak-field energies against field strength'),
                         ('Tanabe–Sugano diagram', 'E/B against Δ_{o}/B, ground state on the axis'),
                         ('Racah parameter B', 'the size of the interelectron repulsion'),
                         ('hole formalism', 'why d^{n} octahedral mirrors d^{10−n} tetrahedral'),
                         ('ν̄ = 10^{7}/λ', 'nanometres into wavenumbers')], 4)
        return match('Match each term with what it means.', [a for a, b in rows], [b for a, b in rows],
                     'These are the working vocabulary of an electronic spectrum: a term symbol, a selection rule, a diagram and a ratio.')
    B.add('ic9_match', n, 'Match the vocabulary', g_match, 12, lv=2)

RANK = []
_r = random.Random('ic9')
for items, e in [(['charge transfer', 'd–d with no inversion centre', 'Laporte-forbidden d–d', 'spin-forbidden d–d'],
                  'ε runs 1,000–50,000, then 100–1,000, then 10–100, then below 1.'),
                 (['MnO_{4}^{−}', '[CoCl_{4}]^{2−}', '[Ni(H_{2}O)_{6}]^{2+}', '[Mn(H_{2}O)_{6}]^{2+}'],
                  'Charge transfer (ε ≈ 2,400), a tetrahedral d–d band (ε ≈ 600), an octahedral d–d band (ε ≈ 5) and a spin-forbidden band (ε ≈ 0.02).')]:
    for _ in range(2): RANK.append(rank('misc', 'Order by molar absorptivity ε, most intense first.', items, e, _r))
for items, e in [(['[Cr(CN)_{6}]^{3−}', '[Cr(NH_{3})_{6}]^{3+}', '[Cr(H_{2}O)_{6}]^{3+}', '[CrCl_{6}]^{3−}'],
                  'ν_{1} = Δ_{o} for d^{3}: 26,600 > 21,500 > 17,400 > 13,600 cm^{−1}.'),
                 (['[Ni(en)_{3}]^{2+}', '[Ni(NH_{3})_{6}]^{2+}', '[Ni(H_{2}O)_{6}]^{2+}', '[NiCl_{4}]^{2−}'],
                  '11,500 > 10,750 > 8,500 cm^{−1}, and the tetrahedral chloride is lowest of all at about 3,500.')]:
    for _ in range(2): RANK.append(rank('delta', 'Order by the energy of the lowest d–d band, highest first.', items, e, _r))
RANK.append(rank('misc', 'Order by the nephelauxetic ratio β, largest first.',
                 ['F^{−}', 'H_{2}O', 'Cl^{−}', 'I^{−}'],
                 'The nephelauxetic series: β falls as the bonding becomes more covalent.', _r))
RANK.append(rank('misc', 'Order by number of microstates, most first.',
                 ['d^{5}', 'd^{4}', 'd^{3}', 'd^{2}'], '252, 210, 120 and 45.', _r))
RANK.append(rank('misc', 'Order these free-ion ground terms by multiplicity, highest first.',
                 ['^{6}S (d^{5})', '^{5}D (d^{4})', '^{4}F (d^{3})', '^{2}D (d^{1})'],
                 'Multiplicity 2S + 1 is 6, 5, 4 and 2: it counts the unpaired electrons plus one.', _r))
RANK.append(rank('misc', 'Order by the energy of the LMCT band, highest first.',
                 ['[Co(NH_{3})_{5}F]^{2+}', '[Co(NH_{3})_{5}Cl]^{2+}', '[Co(NH_{3})_{5}Br]^{2+}', '[Co(NH_{3})_{5}I]^{2+}'],
                 'The more easily the halide gives up an electron, the lower the charge-transfer energy: F > Cl > Br > I, so the iodide is the darkest.', _r))
