import math, random
from common import md, fig, ex, table, txt, ln, svg, arrow, circ, rect, Plot, bars, mc, fill, multi, match, num_choices, rank, drill, sig, COL
from icfig import level, orb, tie

CH = dict(n=3, short='Solids & Bands', title='Ionic Solids, Lattice Energy and Band Theory', color='#fbbf24')

# ---------- unit cell drawing ----------
def cell(x, y, a, sites, edge='#64748b'):
    """oblique projection of a cubic cell. sites: list of ([(u,v,w),...], colour, radius, label)"""
    d = a * 0.42
    def P(u, v, w): return (x + u * a + w * d, y - v * a - w * d)
    s = ''
    es = [((0,0,0),(1,0,0)), ((0,0,0),(0,1,0)), ((0,0,0),(0,0,1)), ((1,1,1),(0,1,1)), ((1,1,1),(1,0,1)), ((1,1,1),(1,1,0)),
          ((1,0,0),(1,1,0)), ((1,0,0),(1,0,1)), ((0,1,0),(1,1,0)), ((0,1,0),(0,1,1)), ((0,0,1),(1,0,1)), ((0,0,1),(0,1,1))]
    for p, q in es:
        s += ln(*P(*p), *P(*q), 'b2', ' style="stroke:%s;opacity:.5"' % edge)
    drawn = []
    for coords, col, r, lab in sites:
        for (u, v, w) in coords:
            px, py = P(u, v, w)
            drawn.append((w + v * .01, px, py, col, r, lab))
    for _, px, py, col, r, lab in sorted(drawn):
        s += circ(px, py, r, col, 'rgba(15,23,42,.9)')
    return s

FCC = [(0,0,0),(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,0,1),(0,1,1),(1,1,1),
       (.5,.5,0),(.5,0,.5),(0,.5,.5),(.5,.5,1),(.5,1,.5),(1,.5,.5)]
EDGEC = [(.5,0,0),(.5,1,0),(.5,0,1),(.5,1,1),(0,.5,0),(1,.5,0),(0,.5,1),(1,.5,1),(0,0,.5),(1,0,.5),(0,1,.5),(1,1,.5)]
CORN = [(0,0,0),(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,0,1),(0,1,1),(1,1,1)]
TET = [(.25,.25,.25),(.75,.75,.25),(.75,.25,.75),(.25,.75,.75)]
TET8 = TET + [(.75,.75,.75),(.25,.25,.75),(.25,.75,.25),(.75,.25,.25)]

def fig_cells():
    s = ''
    sets = [([(FCC, 'rgba(96,165,250,.85)', 8, 'Cl'), (EDGEC + [(.5,.5,.5)], 'rgba(251,191,36,.9)', 5, 'Na')], 'rock salt', 'NaCl, 6:6, Z = 4'),
            ([(CORN, 'rgba(96,165,250,.85)', 8, 'Cl'), ([(.5,.5,.5)], 'rgba(251,191,36,.9)', 7, 'Cs')], 'caesium chloride', 'CsCl, 8:8, Z = 1'),
            ([(FCC, 'rgba(96,165,250,.85)', 8, 'S'), (TET, 'rgba(52,211,153,.9)', 5.5, 'Zn')], 'zinc blende', 'ZnS, 4:4, Z = 4'),
            ([(FCC, 'rgba(251,113,133,.85)', 8, 'Ca'), (TET8, 'rgba(96,165,250,.9)', 4.5, 'F')], 'fluorite', 'CaF_{2}, 8:4, Z = 4')]
    for i, (sites, nm, cap) in enumerate(sets):
        cx = 40 + i * 160
        s += cell(cx, 142, 84, sites)
        s += txt(cx + 58, 192, nm, 'at') + txt(cx + 58, 210, cap, 'sm')
    s += txt(330, 240, 'Four of the common binary structures. The large ions define the close-packed array', 'sm')
    s += txt(330, 258, 'and the small ones fill the holes, so counting holes is the same as counting formula units.', 'sm')
    return svg(660, 270, 'Common ionic unit cells', s)

def fig_pack():
    s = txt(20, 22, 'Close packing and the holes between the layers', 'ti', 'start')
    def layer(x0, y0, col, n=5, r=16, dx=0):
        t = ''
        for i in range(n): t += circ(x0 + dx + i * 2 * r, y0, r, col, 'rgba(15,23,42,.8)')
        return t
    s += layer(60, 92, 'rgba(96,165,250,.55)') + txt(44, 96, 'A', 'sm', 'end')
    s += layer(60, 126, 'rgba(251,191,36,.5)', 4, 16, 16) + txt(44, 130, 'B', 'sm', 'end')
    s += layer(60, 160, 'rgba(96,165,250,.55)') + txt(44, 164, 'A', 'sm', 'end')
    s += txt(140, 196, 'hcp: ABAB', 'at')
    s += layer(380, 92, 'rgba(96,165,250,.55)') + txt(364, 96, 'A', 'sm', 'end')
    s += layer(380, 126, 'rgba(251,191,36,.5)', 4, 16, 16) + txt(364, 130, 'B', 'sm', 'end')
    s += layer(396, 160, 'rgba(52,211,153,.5)', 4, 16, -16) + txt(364, 164, 'C', 'sm', 'end')
    s += txt(460, 196, 'ccp (= fcc): ABCABC', 'at')
    s += txt(330, 226, 'Both pack spheres to 74% of space. n close-packed anions create n octahedral holes', 'sm')
    s += txt(330, 244, 'and 2n tetrahedral holes, which is why stoichiometry and structure type go together.', 'sm')
    return svg(660, 256, 'Close packing', s)

def fig_bh():
    s = txt(20, 22, 'Born–Haber cycle for NaCl', 'ti', 'start')
    rows = [(60, 'Na(s) + ½Cl_{2}(g)', ''), (108, 'Na(g) + ½Cl_{2}(g)', '+107 sublimation'),
            (156, 'Na(g) + Cl(g)', '+122 ½ dissociation'), (204, 'Na^{+}(g) + Cl(g) + e^{−}', '+496 ionization'),
            (252, 'Na^{+}(g) + Cl^{−}(g)', '−349 electron affinity'), (300, 'NaCl(s)', '−787 lattice enthalpy')]
    for i, (y, lab, step) in enumerate(rows):
        s += ln(152, y, 312, y, 'b2') + txt(146, y + 4, lab, 'sm', 'end')
        if step: s += txt(326, y - 20, step, 'sm', 'start')
        if i: s += arrow(232, rows[i - 1][0] + 4, 232, y - 4, 'b2', '#fbbf24', 6)
    s += arrow(606, 60, 606, 300, 'b2', '#f43f5e', 7) + txt(606, 44, '−411 formation', 'sm')
    s += ln(312, 60, 606, 60, 'dash', ' style="stroke:#64748b;stroke-dasharray:3 3;opacity:.6"') + ln(312, 300, 606, 300, 'dash', ' style="stroke:#64748b;stroke-dasharray:3 3;opacity:.6"')
    s += txt(330, 336, 'Hess’s law closes the loop: every step but the lattice enthalpy can be measured, so the', 'sm')
    s += txt(330, 354, 'cycle gives the lattice enthalpy. All values in kJ/mol.', 'sm')
    return svg(660, 366, 'Born–Haber cycle for sodium chloride', s)

def fig_bands():
    s = txt(20, 22, 'Band structures', 'ti', 'start')
    def band(x, y0, h, col):
        return '<rect x="%d" y="%.0f" width="88" height="%d" rx="4" fill="%s"/>' % (x, y0, h, col)
    CB, VB, VBI = 86, 166, 206
    panels = [('metal', None, None), ('semiconductor', '1.11', None), ('insulator', '5.5', None),
              ('n-type Si', '1.11', 'donor'), ('p-type Si', '1.11', 'acceptor')]
    for i, (nm, gap, lv) in enumerate(panels):
        x = 24 + i * 128
        if gap is None:
            s += band(x, 86, 64, 'rgba(148,163,184,.3)') + band(x, 118, 32, 'rgba(96,165,250,.65)')
            s += txt(x + 44, 166, 'one partly filled band', 'sm') + txt(x + 44, 182, 'no gap at all', 'sm')
        else:
            vb = VBI if nm == 'insulator' else VB
            s += band(x, CB, 36, 'rgba(148,163,184,.3)') + band(x, vb, 36, 'rgba(96,165,250,.65)')
            if i == 1: s += txt(x + 44, CB + 22, 'conduction', 'sm') + txt(x + 44, vb + 22, 'valence', 'sm')
            s += txt(x + 44, 160 if lv == 'donor' else (134 if lv == 'acceptor' else (CB + 36 + vb) / 2 + 4), 'E_{g} = %s eV' % gap, 'sm')
            if lv == 'donor':
                s += ln(x + 22, 140, x + 66, 140, 'b2', ' style="stroke:#fbbf24"') + txt(x + 44, 134, 'donor level', 'sm')
            if lv == 'acceptor':
                s += ln(x + 22, 158, x + 66, 158, 'b2', ' style="stroke:#f43f5e"') + txt(x + 44, 152, 'acceptor level', 'sm')
        s += txt(x + 44, 262, nm, 'at')
    s += txt(330, 292, 'A metal has a partly filled band, so there is always an empty level just above the highest', 'sm')
    s += txt(330, 310, 'filled one. Doping puts a level inside the gap: donors just below the conduction band give', 'sm')
    s += txt(330, 328, 'n-type silicon, acceptors just above the valence band give p-type.', 'sm')
    return svg(660, 340, 'Band structures of metals, semiconductors and doped silicon', s)

def fig_lattplot():
    p = Plot(80, 46, 510, 160, (0.0024, 0.0048), (560, 1080))
    s = p.axes('1 / (r_{+} + r_{−})  (pm^{−1})', 'U (kJ/mol)',
               (0.003, 0.0035, 0.004, 0.0045), (600, 700, 800, 900, 1000), '%g')
    pts = [('LiF', 1 / 209., 1046, 0, -12), ('NaF', 1 / 235., 928, 28, 6), ('LiCl', 1 / 257., 861, -30, 2),
           ('KF', 1 / 274., 826, -26, 6), ('NaCl', 1 / 283., 787, 30, 8), ('NaBr', 1 / 298., 751, 0, -12),
           ('KCl', 1 / 319., 717, 4, -12), ('KBr', 1 / 333., 689, 26, 2), ('CsCl', 1 / 349., 668, -30, 4),
           ('KI', 1 / 358., 648, 0, 16)]
    for lab, xx, yy, dx, dy in pts:
        s += p.dot(xx, yy, '#fbbf24', 4.5) + p.label(xx, yy, lab, 'sm', dx=dx, dy=dy)
    s += txt(330, 266, 'Lattice enthalpy is almost exactly proportional to 1/(r_{+} + r_{−}), as the Born–Landé', 'sm')
    s += txt(330, 284, 'equation requires. Charge matters even more: MgO reaches 3,795 kJ/mol.', 'sm')
    return svg(660, 296, 'Lattice enthalpy against inverse interionic distance', s)

def fig_defects():
    s = txt(20, 22, 'Point defects', 'ti', 'start')
    def grid(x0, y0, miss=(), extra=None, moved=None):
        t = ''
        for i in range(5):
            for j in range(4):
                if (i, j) in miss: continue
                cat = (i + j) % 2 == 0
                if moved and (i, j) == moved[0]: continue
                t += circ(x0 + i * 34, y0 + j * 34, 11 if cat else 14,
                          'rgba(251,191,36,.75)' if cat else 'rgba(96,165,250,.6)', 'rgba(15,23,42,.8)')
        if moved: t += circ(x0 + moved[1][0] * 34, y0 + moved[1][1] * 34, 11, 'rgba(251,191,36,.75)', '#f43f5e')
        return t
    s += grid(60, 70, miss=[(1, 1), (3, 2)])
    s += txt(128, 230, 'Schottky', 'at') + txt(128, 248, 'one cation and one anion vacancy;', 'sm') + txt(128, 264, 'the density falls', 'sm')
    s += grid(400, 70, moved=((2, 1), (2.5, 1.5)))
    s += txt(468, 230, 'Frenkel', 'at') + txt(468, 248, 'a cation moves into an interstitial site;', 'sm') + txt(468, 264, 'the density is unchanged', 'sm')
    s += txt(330, 292, 'Both keep the crystal electrically neutral. Schottky defects suit similar-sized ions (NaCl),', 'sm')
    s += txt(330, 310, 'Frenkel defects suit a small cation with room to move (AgCl, AgBr).', 'sm')
    return svg(660, 322, 'Schottky and Frenkel defects', s)

def lesson():
    return md('''
Most inorganic compounds are solids, and a solid is not a very large molecule: its properties come from a repeating pattern of sites. This chapter covers the two models that do most of the work, the **ionic model** with its lattice energies and the **band model** that explains why some solids conduct.

## 1. Close packing and holes

Treat ions as hard spheres. The most efficient way to stack identical spheres fills 74% of space and comes in two varieties: **hexagonal close packing** (ABAB) and **cubic close packing** (ABCABC, the same as a face-centred cubic lattice). Body-centred cubic reaches 68% and simple cubic only 52%.
''') + fig(fig_pack(), 'The two close-packed sequences differ only in where the third layer sits.') + md('''
Between the layers are two kinds of hole. An **octahedral hole** sits between six spheres and can take a sphere of radius 0.414r; a **tetrahedral hole** sits between four and takes 0.225r. Crucially, **n close-packed spheres give n octahedral holes and 2n tetrahedral holes**. Fill every octahedral hole in a ccp array and you get MX (rock salt); fill half the tetrahedral holes and you get MX (zinc blende); fill every tetrahedral hole and you get MX<sub>2</sub> (fluorite).

Counting atoms in a cubic cell uses the familiar fractions: a corner is shared by 8 cells (⅛), an edge by 4 (¼), a face by 2 (½) and a body position belongs entirely to one cell.
''') + fig(fig_cells(), 'Rock salt, caesium chloride, zinc blende and fluorite, with coordination numbers and formula units per cell.') + table(['Structure', 'Anion array', 'Cation sites', 'CN (cation:anion)', 'Z', 'Examples'],
             [['rock salt', 'ccp', 'all octahedral', '6:6', '4', 'NaCl, MgO, KBr, AgCl'],
              ['caesium chloride', 'simple cubic', 'cubic hole', '8:8', '1', 'CsCl, CsBr, NH_{4}Cl'],
              ['zinc blende', 'ccp', '½ tetrahedral', '4:4', '4', 'ZnS, GaAs, CuCl'],
              ['wurtzite', 'hcp', '½ tetrahedral', '4:4', '2', 'ZnO, AgI, BeO'],
              ['fluorite', 'ccp cations', 'all tetrahedral', '8:4', '4', 'CaF_{2}, UO_{2}, ZrO_{2}'],
              ['antifluorite', 'ccp anions', 'all tetrahedral', '4:8', '4', 'Na_{2}O, K_{2}S'],
              ['rutile', 'distorted hcp', '½ octahedral', '6:3', '2', 'TiO_{2}, SnO_{2}, MgF_{2}'],
              ['nickel arsenide', 'hcp', 'all octahedral', '6:6', '2', 'NiAs, FeS'],
              ['perovskite', 'ccp (A + O)', 'B in ¼ octahedral', '12 (A), 6 (B)', '1', 'CaTiO_{3}, BaTiO_{3}']]) + md('''
The **radius ratio** r<sub>+</sub>/r<sub>−</sub> predicts which hole the cation can occupy: below 0.225 it fits a trigonal site, 0.225–0.414 a tetrahedral one, 0.414–0.732 an octahedral one and above 0.732 a cubic one. The rule is a useful first guess and fails often enough (roughly a third of the time) that you should treat it as a hint rather than a law; it ignores covalency, polarization and the fact that ions are not hard spheres.

## 2. Lattice energy

The **lattice enthalpy** is the energy change for MX(s) → M<sup>+</sup>(g) + X<sup>−</sup>(g); quoted as a positive number it is the energy needed to pull the solid apart. The **Born–Landé equation** builds it from electrostatics:

U = − (N<sub>A</sub> M z<sub>+</sub> z<sub>−</sub> e<sup>2</sup>) / (4πε<sub>0</sub> d) × (1 − 1/n)

Here **M** is the **Madelung constant**, a pure number fixed by the geometry (1.748 for rock salt, 1.763 for CsCl, 1.638 for zinc blende, 2.519 for fluorite), d is the interionic distance and n is the Born exponent (5–12), which corrects for short-range repulsion. The **Kapustinskii equation** replaces the Madelung constant with the number of ions, so you can estimate a lattice energy for a structure you do not know.

Two features dominate everything:

- **Charge**: the product z<sub>+</sub>z<sub>−</sub> appears directly, so MgO (2 × 2) has about four times the lattice energy of NaCl despite a similar size.
- **Size**: U goes as 1/d, so lattice energy falls steadily down a group.
''') + fig(fig_lattplot(), 'Ten alkali halides, computed from their Born–Haber cycles, on one straight line.') + md('''
Lattice energies cannot be measured directly, so they come from a **Born–Haber cycle**: a closed loop of steps whose enthalpies are known, closed by Hess's law.
''') + fig(fig_bh(), 'The lattice enthalpy of NaCl is the one unknown in the loop, so the cycle supplies it.') + ex('Close a Born–Haber cycle', 'For KBr, ΔH_{f} = −394, sublimation of K = +89, I_{1}(K) = +419, ½D(Br_{2}) = +112 and A_{e}(Br) = −325 kJ/mol. Find the lattice enthalpy.',
    'Going up from the elements and back down into the solid: −394 = 89 + 419 + 112 − 325 + ΔH_{lattice}. The four gas-phase steps add to +295, so ΔH_{lattice} = −394 − 295 = **−689 kJ/mol**, that is 689 kJ/mol to break the lattice apart.') + md('''
A Born–Haber cycle also explains why some compounds do not exist. NaCl<sub>2</sub> would need the second ionization energy of sodium (4,562 kJ/mol, because it breaks a noble-gas core); no lattice energy can repay that. CaF, by contrast, fails for the opposite reason: it would disproportionate to Ca and CaF<sub>2</sub>, because doubling the charge more than doubles the lattice energy.

Lattice energy also drives solubility, through the competition between the lattice enthalpy and the **hydration enthalpies** of the separate ions. The two quantities are of similar size and both fall with 1/r, so the balance is delicate: that is why salts with ions of very different size (LiI, CsF) tend to be soluble while matched pairs (LiF, CsI) are less so.

## 3. Defects

No real crystal is perfect, and above 0 K defects are thermodynamically required because they raise the entropy.

- A **Schottky defect** is a matched pair of vacancies, one cation and one anion. The crystal keeps its stoichiometry but loses density.
- A **Frenkel defect** moves an ion into an interstitial site. The density is unchanged, and it is favoured when the cation is much smaller than the anion (AgCl, AgBr: the basis of photographic film).
''') + fig(fig_defects(), 'Both defect types preserve charge balance; only the Schottky pair removes matter from the cell.') + md('''
**Non-stoichiometry** goes further: Fe<sub>1−x</sub>O ("FeO") is always iron-deficient, with some Fe<sup>3+</sup> balancing the missing cations. **Colour centres** (F-centres) are anion vacancies that trap an electron, and the trapped electron's transitions give the crystal colour, which is why irradiated NaCl turns yellow-brown.

Defects are also what make **ionic conductors** work: in α-AgI almost the whole silver sublattice is mobile, and in zirconia doped with Y<sub>2</sub>O<sub>3</sub> the oxide vacancies carry current, which is the basis of the solid oxide fuel cell and the car oxygen sensor.

## 4. Band theory

Take the MO argument from Chapter 2 and run it to N ≈ 10<sup>23</sup> atoms. N atomic orbitals give N molecular orbitals spread over a finite energy range, so close together that they form a continuous **band**. The width of a band measures the overlap: a wide band means strong interaction and delocalized electrons.

The **band gap** E<sub>g</sub> between the filled **valence band** and the empty **conduction band** decides the electrical behaviour.
''') + fig(fig_bands(), 'The three classes of solid, plus the two kinds of doped semiconductor.') + table(['Class', 'Band gap', 'Conductivity with rising T', 'Examples'],
             [['metal', 'none (band partly filled)', 'falls (more lattice scattering)', 'Na, Cu, Al'],
              ['semimetal', 'bands just touch', 'roughly flat', 'graphite, Bi'],
              ['semiconductor', '0.1–3 eV', 'rises steeply', 'Si 1.11, Ge 0.67, GaAs 1.42'],
              ['insulator', 'over about 4 eV', 'negligible', 'diamond 5.5, SiO_{2} 9']]) + md('''
The temperature dependence is the practical test. A metal conducts **less** well when heated, because the ions vibrate more and scatter the electrons. A semiconductor conducts **far better** when heated, because more electrons are promoted across the gap; the carrier density follows exp(−E<sub>g</sub>/2kT).

**Doping** controls that artificially. Adding a group 15 atom (P, As) to silicon gives an extra electron in a **donor level** just below the conduction band: **n-type**, with electrons as carriers. Adding a group 13 atom (B, Ga) leaves a hole in an **acceptor level** just above the valence band: **p-type**, with positive holes as carriers. Put the two together and you have a p–n junction, and so a diode, a transistor and a solar cell.

Band widths also explain metallic structure chemistry: across the d block the bands narrow as the orbitals contract, which is why melting points peak in the middle of each row (tungsten, 3,422 °C) and fall away at both ends.

## 5. Common mistakes

- Reading the structure name as a composition: "zinc blende" tells you the arrangement, not that the compound contains zinc (GaAs is zinc blende).
- Forgetting that a lattice *enthalpy* is negative while a lattice *energy* is usually quoted as a positive magnitude. Say which you mean.
- Using the radius ratio as though it were reliable.
- Counting both ions in the formula unit twice when working out Z.
- Saying a semiconductor is "a poor metal". The sign of dσ/dT is the opposite, and that is a qualitative difference.
- Assuming a Frenkel defect changes the density. It does not; a Schottky defect does.

## 6. Check yourself

- How many formula units are in a rock-salt unit cell, and how do you count them?
- Why is the lattice energy of MgO roughly four times that of NaCl?
- Calculate the density of NaCl (a = 564 pm, M = 58.44 g/mol).
- Silicon doped with boron: n-type or p-type, and which carrier moves?
- Why does the conductivity of copper fall as it is heated while that of silicon rises?

## Summary

Ionic solids are close-packed anion arrays with cations in the octahedral or tetrahedral holes, and the number of holes filled fixes both the stoichiometry and the structure type. Lattice energy follows z<sub>+</sub>z<sub>−</sub>/d with a Madelung constant for the geometry, is obtained experimentally from a Born–Haber cycle, and competes with hydration enthalpy to set solubility. Real crystals carry Schottky and Frenkel defects, which make ionic conduction and colour centres possible. Treating the whole crystal as one giant molecular orbital problem gives bands; the gap between the filled valence band and the empty conduction band separates metals, semiconductors and insulators, and doping places donor or acceptor levels inside that gap.
''')

CARDS = [('Close packing efficiency', 'ccp and hcp 74%, bcc 68%, simple cubic 52%.'),
         ('Holes from n spheres', 'n octahedral and 2n tetrahedral holes.'),
         ('Octahedral hole size', 'Takes a sphere of radius 0.414r; a tetrahedral hole takes 0.225r.'),
         ('Rock salt', 'ccp anions, all octahedral holes filled, 6:6, Z = 4 (NaCl, MgO).'),
         ('Caesium chloride', 'Simple cubic anions, cation in the cubic hole, 8:8, Z = 1.'),
         ('Zinc blende', 'ccp anions, half the tetrahedral holes, 4:4, Z = 4 (ZnS, GaAs).'),
         ('Fluorite', 'ccp cations, all tetrahedral holes filled by anions, 8:4, Z = 4 (CaF_{2}).'),
         ('Rutile', 'TiO_{2}: 6:3 coordination, Z = 2.'),
         ('Counting a cubic cell', 'corner ⅛, edge ¼, face ½, body 1.'),
         ('Radius ratio', '>0.732 cubic, 0.414–0.732 octahedral, 0.225–0.414 tetrahedral. A hint, not a law.'),
         ('Born–Landé', 'U ∝ M z_{+}z_{−}/d × (1 − 1/n), with M the Madelung constant.'),
         ('Madelung constants', 'NaCl 1.748, CsCl 1.763, zinc blende 1.638, fluorite 2.519.'),
         ('Born–Haber cycle', 'ΔH_{f} = sublimation + ionization + ½dissociation + electron affinity + lattice enthalpy.'),
         ('Charge beats size', 'MgO 3,795 vs NaCl 787 kJ/mol: z_{+}z_{−} enters directly.'),
         ('Solubility balance', 'Lattice enthalpy against the sum of the hydration enthalpies; mismatched sizes dissolve.'),
         ('Schottky defect', 'A cation and an anion vacancy; density falls.'),
         ('Frenkel defect', 'An ion in an interstitial site; density unchanged (AgCl).'),
         ('F-centre', 'An anion vacancy holding a trapped electron; it gives the crystal colour.'),
         ('Band', 'N atomic orbitals over N atoms become a continuum; width measures overlap.'),
         ('Band gap classes', 'metal none, semiconductor 0.1–3 eV, insulator above ~4 eV.'),
         ('Si, Ge, GaAs, C gaps', '1.11, 0.67, 1.42 and 5.5 eV.'),
         ('Conductivity vs T', 'Metals fall, semiconductors rise steeply (exp(−E_{g}/2kT)).'),
         ('n-type', 'Group 15 dopant, donor level below the conduction band, electrons carry the current.'),
         ('p-type', 'Group 13 dopant, acceptor level above the valence band, holes carry the current.'),
         ('Ionic conductors', 'α-AgI and yttria-stabilized zirconia conduct by moving ions through vacancies.')]

STRUCT = [('NaCl', 'rock salt', 'ccp', 'all octahedral', '6:6', 4), ('MgO', 'rock salt', 'ccp', 'all octahedral', '6:6', 4),
          ('KBr', 'rock salt', 'ccp', 'all octahedral', '6:6', 4), ('AgCl', 'rock salt', 'ccp', 'all octahedral', '6:6', 4),
          ('CsCl', 'caesium chloride', 'simple cubic', 'the cubic hole', '8:8', 1), ('CsBr', 'caesium chloride', 'simple cubic', 'the cubic hole', '8:8', 1),
          ('ZnS (sphalerite)', 'zinc blende', 'ccp', 'half the tetrahedral', '4:4', 4), ('GaAs', 'zinc blende', 'ccp', 'half the tetrahedral', '4:4', 4),
          ('ZnO', 'wurtzite', 'hcp', 'half the tetrahedral', '4:4', 2), ('AgI', 'wurtzite', 'hcp', 'half the tetrahedral', '4:4', 2),
          ('CaF_{2}', 'fluorite', 'ccp cations', 'all tetrahedral', '8:4', 4), ('UO_{2}', 'fluorite', 'ccp cations', 'all tetrahedral', '8:4', 4),
          ('Na_{2}O', 'antifluorite', 'ccp anions', 'all tetrahedral', '4:8', 4), ('K_{2}S', 'antifluorite', 'ccp anions', 'all tetrahedral', '4:8', 4),
          ('TiO_{2}', 'rutile', 'distorted hcp', 'half the octahedral', '6:3', 2), ('SnO_{2}', 'rutile', 'distorted hcp', 'half the octahedral', '6:3', 2),
          ('NiAs', 'nickel arsenide', 'hcp', 'all octahedral', '6:6', 2), ('CaTiO_{3}', 'perovskite', 'ccp A and O together', 'a quarter of the octahedral', '12 and 6', 1)]
STNAMES = sorted({x[1] for x in STRUCT})

# salt, ΔHf, sublimation, IE, ½D, EA  (kJ/mol); lattice enthalpy follows from the cycle
BH = [('LiF', -616, 159, 520, 79, -328), ('LiCl', -409, 159, 520, 122, -349), ('LiBr', -351, 159, 520, 112, -325), ('LiI', -270, 159, 520, 107, -295),
      ('NaF', -574, 107, 496, 79, -328), ('NaCl', -411, 107, 496, 122, -349), ('NaBr', -361, 107, 496, 112, -325), ('NaI', -288, 107, 496, 107, -295),
      ('KF', -567, 89, 419, 79, -328), ('KCl', -436, 89, 419, 122, -349), ('KBr', -394, 89, 419, 112, -325), ('KI', -328, 89, 419, 107, -295),
      ('RbF', -558, 81, 403, 79, -328), ('RbCl', -435, 81, 403, 122, -349), ('RbBr', -394, 81, 403, 112, -325), ('RbI', -334, 81, 403, 107, -295),
      ('CsF', -554, 76, 376, 79, -328), ('CsCl', -443, 76, 376, 122, -349), ('CsBr', -405, 76, 376, 112, -325), ('CsI', -337, 76, 376, 107, -295)]
def latt(row): return row[1] - (row[2] + row[3] + row[4] + row[5])

GAPS = [('silicon', 1.11, 'semiconductor'), ('germanium', 0.67, 'semiconductor'), ('gallium arsenide', 1.42, 'semiconductor'),
        ('diamond', 5.5, 'insulator'), ('silicon carbide', 3.0, 'wide-gap semiconductor'), ('gallium nitride', 3.4, 'wide-gap semiconductor'),
        ('indium antimonide', 0.17, 'narrow-gap semiconductor'), ('zinc oxide', 3.3, 'wide-gap semiconductor'), ('silica', 9.0, 'insulator')]

CONCEPT = [
    ('How many formula units of NaCl are in its unit cell?', '4',
     ['1', '2', '8'],
     'Chloride: 8 corners × ⅛ + 6 faces × ½ = 4. Sodium: 12 edges × ¼ + 1 body = 4. So Z = 4.'),
    ('Why is the lattice energy of MgO about four times that of NaCl?',
     'Both ions carry twice the charge, and the product z_{+}z_{−} appears directly in the Born–Landé equation',
     ['MgO has a different Madelung constant', 'Mg^{2+} is much larger than Na^{+}', 'MgO is covalent rather than ionic'],
     'MgO 3,795 against NaCl 787 kJ/mol. The ions are actually slightly smaller too, which helps, but 2 × 2 = 4 against 1 × 1 does almost all of it.'),
    ('What happens to the density of a crystal when Frenkel defects form?', 'Nothing: the ion moves within the crystal rather than leaving it',
     ['It falls, because sites are empty', 'It rises, because the interstitial site is denser packed',
      'It falls, then rises as the defect anneals'],
     'A Schottky defect removes a cation and an anion from the bulk, so the density falls. A Frenkel defect only relocates an ion.'),
    ('Why does the conductivity of silicon rise sharply on heating while that of copper falls?',
     'Heating promotes more electrons across the band gap in silicon, while in copper it only increases scattering',
     ['Silicon melts at a lower temperature', 'Copper loses electrons to the air',
      'Silicon has more electrons than copper'],
     'Carrier density in a semiconductor goes as exp(−E_{g}/2kT) and swamps the scattering term. A metal has a fixed carrier density, so only scattering matters.'),
    ('Silicon doped with phosphorus is which kind of semiconductor?', 'n-type, with electrons as the majority carriers',
     ['p-type, with holes as the majority carriers', 'intrinsic, because phosphorus is also in period 3',
      'an insulator, because the dopant blocks conduction'],
     'Phosphorus has one more valence electron than silicon. It occupies a donor level a few hundredths of an eV below the conduction band, from which it is easily promoted.'),
    ('What does the Madelung constant describe?', 'The geometric sum of all the electrostatic interactions in a particular lattice type',
     ['The repulsion between electron clouds at short range', 'The charge on the ions',
      'The energy to vaporize one mole of the solid'],
     'It depends only on the structure type, not on the ions: 1.748 for rock salt whatever the ions. Short-range repulsion is the separate (1 − 1/n) term.'),
    ('Why does NaCl_{2} not exist?', 'The second ionization energy of sodium breaks into a noble-gas core and no lattice energy can repay it',
     ['Chloride cannot form a 2:1 lattice', 'Sodium is too small to take eight neighbours',
      'The electron affinity of chlorine is too small'],
     'I_{2}(Na) is 4,562 kJ/mol. A Born–Haber cycle for the hypothetical NaCl_{2} comes out strongly endothermic, so the compound would decompose at once.'),
    ('In a close-packed array of n anions, how many tetrahedral holes are there?', '2n',
     ['n', 'n/2', '4n'],
     'There are n octahedral and 2n tetrahedral holes. Filling all the octahedral holes gives rock salt; filling half the tetrahedral ones gives zinc blende.'),
    ('What is an F-centre?', 'An anion vacancy that has trapped an electron',
     ['A cation that has moved to an interstitial site', 'A fluorine impurity in an oxide',
      'A face-centred lattice position'],
     'The trapped electron has particle-in-a-box-like levels, and transitions between them absorb visible light, so irradiated NaCl becomes coloured.'),
    ('Which structure has a cation coordination number of 8 and an anion coordination number of 4?', 'Fluorite, CaF_{2}',
     ['Rock salt, NaCl', 'Zinc blende, ZnS', 'Rutile, TiO_{2}'],
     'Each Ca^{2+} is surrounded by eight F^{−} and each F^{−} by four Ca^{2+}, which is the 2:1 stoichiometry inverted into coordination numbers.'),
    ('Why do metals near the middle of the d block melt at the highest temperatures?',
     'They have the most electrons available to fill bonding levels of a narrow, strongly overlapping d band',
     ['They have the largest atoms', 'Their lattice energies are the highest',
      'They form the strongest ionic bonds'],
     'Tungsten (5d^{4}6s^{2}) melts at 3,422 °C. Early in the row there are too few electrons for the bonding levels, and later the antibonding levels start to fill.'),
    ('Why is the radius ratio rule unreliable?',
     'Ions are not hard spheres, their radii depend on coordination number, and covalency and polarization matter',
     ['It uses the wrong value of the Madelung constant', 'It applies only to oxides',
      'It was derived for hexagonal lattices'],
     'It gets the right structure for perhaps two-thirds of simple binary compounds, which makes it a useful first guess and nothing more.'),
]

def bank(B, n):
    def g_struct(r):
        f, nm, arr, holes, cn, z = r.choice(STRUCT)
        w = [x for x in STNAMES if x != nm]; r.shuffle(w)
        return mc('Which structure type does %s adopt?' % f, nm, w[:3],
                  '%s: %s array with %s holes filled, coordination %s, Z = %d.' % (f, arr, holes, cn, z))
    t = B.add('ic3_struct', n, 'Structure types', g_struct, 24); t['rush'] = True

    def g_cn(r):
        f, nm, arr, holes, cn, z = r.choice(STRUCT)
        if r.random() < .5:
            w = [x for x in ['6:6', '8:8', '4:4', '8:4', '4:8', '6:3', '12 and 6'] if x != cn]; r.shuffle(w)
            return mc('What are the coordination numbers (cation:anion) in the %s structure of %s?' % (nm, f), cn, w[:3],
                      'In %s the cations sit in %s holes of a %s array, giving %s.' % (nm, holes, arr, cn))
        return fill('How many formula units are there in one unit cell of %s (the %s structure)?' % (f, nm), [z],
                    'Counting corners as ⅛, edges as ¼ and faces as ½ gives Z = %d for %s.' % (z, nm), u='formula units', tol=1e-9)
    t = B.add('ic3_cn', n, 'Coordination numbers and Z', g_cn, 26); t['rush'] = True

    CELLS = [('simple cubic', 1, '52%'), ('body-centred cubic', 2, '68%'), ('face-centred cubic', 4, '74%'), ('hexagonal close-packed', 6, '74%')]
    def g_cell(r):
        nm, z, pk = r.choice(CELLS)
        if r.random() < .5:
            return fill('How many atoms belong to one %s unit cell of a pure metal?' % nm, [z],
                        'A corner counts ⅛, a face ½, an edge ¼ and a body atom 1, giving %d atom%s per %s cell.' % (z, '' if z == 1 else 's', nm), u='atoms', tol=1e-9)
        w = [x[2] for x in CELLS if x[2] != pk] + ['34%', '60%']
        w = list(dict.fromkeys(w))[:3]
        return mc('What fraction of space is filled in a %s array of identical spheres?' % nm, pk, w,
                  'Close packing (ccp and hcp) reaches 74%, body-centred cubic 68% and simple cubic only 52%.')
    B.add('ic3_cell', n, 'Unit cells and packing efficiency', g_cell, 14)

    def g_bh(r):
        row = r.choice(BH)
        salt, hf, sub, ie, hd, ea = row
        L = latt(row)
        miss = r.choice(['L', 'hf', 'ie', 'ea'])
        known = {'ΔH_{f}': hf, 'sublimation of the metal': sub, 'ionization energy': ie,
                 'half the dissociation enthalpy of the halogen': hd, 'electron affinity of the halogen': ea, 'lattice enthalpy': L}
        key = {'L': 'lattice enthalpy', 'hf': 'ΔH_{f}', 'ie': 'ionization energy', 'ea': 'electron affinity of the halogen'}[miss]
        v = known.pop(key)
        txtk = ', '.join('%s %+d' % (k, x) for k, x in known.items())
        return fill('For %s the Born–Haber cycle gives %s kJ/mol. What is the %s, in kJ/mol?' % (salt, txtk, key), [v],
                    'The cycle reads ΔH_{f} = sublimation + ionization + ½dissociation + electron affinity + lattice enthalpy, '
                    'so %+d = %+d %+d %+d %+d %+d and the missing term is %+d kJ/mol.' % (hf, sub, ie, hd, ea, L, v),
                    u='kJ/mol', tol=1.5)
    B.add('ic3_born', n, 'Born–Haber cycles', g_bh, 24, lv=2)

    def g_latt(r):
        a, b = r.sample(BH, 2)
        la, lb = abs(latt(a)), abs(latt(b))
        if abs(la - lb) < 15: return None
        right = a[0] if la > lb else b[0]
        other = b[0] if right == a[0] else a[0]
        return mc('Which has the larger lattice enthalpy in magnitude, %s or %s?' % (a[0], b[0]), right, [other, 'they are equal', 'neither has a measurable lattice enthalpy'],
                  '%s: %d kJ/mol; %s: %d kJ/mol. Lattice energy goes as 1/(r_{+} + r_{−}) at constant charge, so the smaller ions win.'
                  % (a[0], la, b[0], lb))
    B.add('ic3_lattcmp', n, 'Comparing lattice energies', g_latt, 24)

    RR = [(0.1, 2, 'linear'), (0.2, 3, 'trigonal'), (0.3, 4, 'tetrahedral'), (0.5, 6, 'octahedral'), (0.8, 8, 'cubic')]
    def g_rr(r):
        rp = r.randint(55, 160); rm = r.choice([133, 140, 167, 181, 196, 220])
        q = rp / rm
        if q > 1: return None
        cn, nm = (3, 'trigonal') if q < .225 else (4, 'tetrahedral') if q < .414 else (6, 'octahedral') if q < .732 else (8, 'cubic')
        w = [x[2] for x in RR if x[2] != nm]; r.shuffle(w)
        return mc('A cation of radius %d pm sits in a lattice of anions of radius %d pm. What coordination does the radius-ratio rule predict?' % (rp, rm),
                  '%s (CN %d)' % (nm, cn), ['%s (CN %d)' % (x[2], x[1]) for x in RR if x[2] != nm][:3],
                  'r_{+}/r_{−} = %d/%d = %.3f, which falls in the %s range (%s). The rule is only a guide.' % (rp, rm, q, nm,
                  '0.225–0.414' if nm == 'tetrahedral' else '0.414–0.732' if nm == 'octahedral' else 'above 0.732' if nm == 'cubic' else 'below 0.225'))
    B.add('ic3_radratio', n, 'The radius ratio rule', g_rr, 22)

    def g_gap(r):
        nm, g, cls = r.choice(GAPS)
        if r.random() < .5:
            w = [x for x in ['metal', 'insulator', 'semiconductor', 'wide-gap semiconductor', 'narrow-gap semiconductor', 'superconductor'] if x != cls]
            r.shuffle(w)
            return mc('With a band gap of %.2f eV, %s is best described as what?' % (g, nm), cls, w[:3],
                      'Gaps below about 3 eV give useful thermal promotion of carriers; above roughly 4 eV the material is an insulator.')
        a, b = r.sample(GAPS, 2)
        if a[1] == b[1]: return None
        right = a[0] if a[1] < b[1] else b[0]
        return mc('Which conducts better at room temperature, %s or %s?' % (a[0], b[0]), right,
                  [b[0] if right == a[0] else a[0], 'both are perfect insulators', 'both are metals'],
                  'Band gaps: %s %.2f eV, %s %.2f eV. The smaller gap promotes far more carriers, since the density goes as exp(−E_{g}/2kT).' % (a[0], a[1], b[0], b[1]))
    B.add('ic3_band', n, 'Band gaps and conduction', g_gap, 20)

    DOP = [('phosphorus', 15, 'n-type'), ('arsenic', 15, 'n-type'), ('antimony', 15, 'n-type'),
           ('boron', 13, 'p-type'), ('gallium', 13, 'p-type'), ('aluminium', 13, 'p-type'), ('indium', 13, 'p-type')]
    def g_dop(r):
        el, grp, kind = r.choice(DOP)
        host = r.choice(['silicon', 'germanium'])
        return mc('%s is doped with %s. What is the result?' % (host.capitalize(), el), kind, 
                  ['p-type' if kind == 'n-type' else 'n-type', 'an intrinsic semiconductor', 'a metallic conductor'],
                  '%s is in group %d, so it brings %s silicon or germanium. The level it creates sits %s, and the majority carriers are %s.'
                  % (el.capitalize(), grp, 'one electron more than' if grp == 15 else 'one electron fewer than',
                     'just below the conduction band' if grp == 15 else 'just above the valence band',
                     'electrons' if grp == 15 else 'holes'))
    B.add('ic3_dope', n, 'Doping semiconductors', g_dop, 14)

    DEF = [('a matched pair of cation and anion vacancies', 'Schottky defect', 'The stoichiometry is kept but the density falls; common in NaCl and CsCl.'),
           ('an ion displaced into an interstitial site', 'Frenkel defect', 'The density does not change; favoured when the cation is small, as in AgCl and AgBr.'),
           ('an anion vacancy holding a trapped electron', 'F-centre (colour centre)', 'The trapped electron absorbs visible light, colouring the crystal.'),
           ('a crystal whose composition varies continuously, such as Fe_{1−x}O', 'non-stoichiometric compound', 'Some Fe^{2+} is replaced by Fe^{3+} to balance the missing cations.'),
           ('a lattice in which one whole sublattice is mobile, as in α-AgI', 'fast-ion conductor', 'The silver ions move almost as freely as in a liquid, giving ionic conductivity near 1 S/cm.')]
    def g_def(r):
        d, nm, e = r.choice(DEF)
        w = [x[1] for x in DEF if x[1] != nm]; r.shuffle(w)
        return mc('What is %s called?' % d, nm, w[:3], e)
    B.add('ic3_defect', n, 'Defects in solids', g_def, 10)

    DENS = [('NaCl', 564, 58.44, 4), ('KCl', 629, 74.55, 4), ('MgO', 421, 40.30, 4), ('CsCl', 411, 168.36, 1),
            ('CaF_{2}', 546, 78.08, 4), ('KBr', 660, 119.00, 4), ('LiF', 403, 25.94, 4), ('AgCl', 555, 143.32, 4)]
    def g_dens(r):
        f, a, M, z = r.choice(DENS)
        rho = z * M / (6.022e23 * (a * 1e-10) ** 3)
        return fill('%s has a cubic cell of edge %d pm with Z = %d and M = %.2f g/mol. What is its density, in g/cm^{3}?' % (f, a, z, M),
                    [round(rho, 2)],
                    'ρ = ZM/(N_{A}a^{3}) = %d × %.2f / (6.022 × 10^{23} × (%.3g cm)^{3}) = **%.2f g/cm^{3}**.' % (z, M, a * 1e-10, rho),
                    u='g/cm^{3}', tol=max(0.05, rho * 0.02))
    B.add('ic3_density', n, 'Density from a unit cell', g_dens, 8, lv=2)

    def g_con(r):
        q, a, w, e = r.choice(CONCEPT)
        return mc(q, a, w, e)
    B.add('ic3_concept', n, 'Solid-state concepts', g_con, len(CONCEPT))

RANK = []
_r = random.Random('ic3')
for items, e in [(['MgO', 'LiF', 'NaCl', 'CsI'], 'Lattice enthalpies 3,795 > 1,046 > 787 > 601 kJ/mol: charge first, then size.'),
                 (['LiF', 'NaF', 'KF', 'CsF'], '1,046 > 928 > 826 > 757 kJ/mol: U goes as 1/(r_{+} + r_{−}).'),
                 (['NaF', 'NaCl', 'NaBr', 'NaI'], '928 > 787 > 751 > 703 kJ/mol as the anion grows.'),
                 (['Al_{2}O_{3}', 'MgO', 'NaCl', 'CsCl'], '15,916 > 3,795 > 787 > 668 kJ/mol: the charge product dominates everything else.')]:
    for _ in range(2): RANK.append(rank('lat', 'Order by lattice enthalpy magnitude, largest first.', items, e, _r))
for items, e in [(['diamond', 'gallium nitride', 'silicon', 'germanium'], 'Band gaps 5.5 > 3.4 > 1.11 > 0.67 eV.'),
                 (['silica', 'diamond', 'gallium arsenide', 'indium antimonide'], '9.0 > 5.5 > 1.42 > 0.17 eV.')]:
    for _ in range(2): RANK.append(rank('misc', 'Order by band gap, largest first.', items, e, _r))
RANK.append(rank('misc', 'Order by packing efficiency, highest first.',
                 ['cubic close packed', 'body-centred cubic', 'simple cubic', 'diamond lattice'],
                 '74% > 68% > 52% > 34%: the diamond network is very open because each atom has only four neighbours.', _r))
RANK.append(rank('misc', 'Order by melting point, highest first.', ['tungsten', 'iron', 'aluminium', 'sodium'],
                 '3,422 > 1,538 > 660 > 98 °C: the d band is widest and best filled in the middle of the third row.', _r))
