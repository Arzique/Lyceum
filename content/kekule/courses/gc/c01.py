from common import *
from chem import AW, SYM, NAME, Z, mm, variants
import math, random

CH = dict(n=1, short='Atoms & Ions', title='Atoms, Ions and Chemical Compounds', color='#38bdf8')

# ---------- naming data (shared with later chapters) ----------
CATIONS = [  # formula, charge, name, fixed?
    ('Li', 1, 'lithium', 1), ('Na', 1, 'sodium', 1), ('K', 1, 'potassium', 1), ('Rb', 1, 'rubidium', 1), ('Cs', 1, 'cesium', 1),
    ('Mg', 2, 'magnesium', 1), ('Ca', 2, 'calcium', 1), ('Sr', 2, 'strontium', 1), ('Ba', 2, 'barium', 1), ('Al', 3, 'aluminum', 1),
    ('Zn', 2, 'zinc', 1), ('Ag', 1, 'silver', 1), ('Cd', 2, 'cadmium', 1), ('NH4', 1, 'ammonium', 1),
    ('Fe', 2, 'iron(II)', 0), ('Fe', 3, 'iron(III)', 0), ('Cu', 1, 'copper(I)', 0), ('Cu', 2, 'copper(II)', 0), ('Co', 2, 'cobalt(II)', 0), ('Co', 3, 'cobalt(III)', 0),
    ('Cr', 3, 'chromium(III)', 0), ('Cr', 2, 'chromium(II)', 0), ('Mn', 2, 'manganese(II)', 0), ('Ni', 2, 'nickel(II)', 0), ('Pb', 2, 'lead(II)', 0), ('Pb', 4, 'lead(IV)', 0),
    ('Sn', 2, 'tin(II)', 0), ('Sn', 4, 'tin(IV)', 0), ('Hg2', 2, 'mercury(I)', 0), ('Hg', 2, 'mercury(II)', 0), ('Ti', 4, 'titanium(IV)', 0), ('V', 3, 'vanadium(III)', 0)]
ANIONS = [  # formula, charge, name, polyatomic?
    ('F', 1, 'fluoride', 0), ('Cl', 1, 'chloride', 0), ('Br', 1, 'bromide', 0), ('I', 1, 'iodide', 0), ('O', 2, 'oxide', 0), ('S', 2, 'sulfide', 0), ('N', 3, 'nitride', 0), ('P', 3, 'phosphide', 0), ('H', 1, 'hydride', 0),
    ('OH', 1, 'hydroxide', 1), ('CN', 1, 'cyanide', 1), ('NO3', 1, 'nitrate', 1), ('NO2', 1, 'nitrite', 1), ('SO4', 2, 'sulfate', 1), ('SO3', 2, 'sulfite', 1), ('HSO4', 1, 'hydrogen sulfate', 1),
    ('PO4', 3, 'phosphate', 1), ('HPO4', 2, 'hydrogen phosphate', 1), ('H2PO4', 1, 'dihydrogen phosphate', 1), ('CO3', 2, 'carbonate', 1), ('HCO3', 1, 'hydrogen carbonate', 1),
    ('CH3COO', 1, 'acetate', 1), ('C2O4', 2, 'oxalate', 1), ('ClO4', 1, 'perchlorate', 1), ('ClO3', 1, 'chlorate', 1), ('ClO2', 1, 'chlorite', 1), ('ClO', 1, 'hypochlorite', 1),
    ('MnO4', 1, 'permanganate', 1), ('CrO4', 2, 'chromate', 1), ('Cr2O7', 2, 'dichromate', 1), ('S2O3', 2, 'thiosulfate', 1), ('O2', 2, 'peroxide', 1)]
def ionic(cat, an):
    cf_, cc, cn, _ = cat; af, ac, an_, poly = an
    l = cc * ac // math.gcd(cc, ac); nc, na = l // cc, l // ac
    cpoly = cf_ in ('NH4',)
    cs = ('(%s)%d' % (cf_, nc) if cpoly else '%s%d' % (cf_, nc)) if nc > 1 else cf_
    if cf_ == 'Hg2': cs = 'Hg2'
    if af == 'O2' and poly: as_ = 'O2' if na == 1 else '(O2)%d' % na
    else: as_ = ('(%s)%d' % (af, na) if poly else '%s%d' % (af, na)) if na > 1 else af
    return cs + as_, cn + ' ' + an_
def html(f): return cf(f)
PREFIX = ['', 'mono', 'di', 'tri', 'tetra', 'penta', 'hexa', 'hepta', 'octa', 'nona', 'deca']
MOLEC = [('CO', 'carbon monoxide'), ('CO2', 'carbon dioxide'), ('NO', 'nitrogen monoxide'), ('NO2', 'nitrogen dioxide'), ('N2O', 'dinitrogen monoxide'), ('N2O4', 'dinitrogen tetroxide'),
         ('N2O5', 'dinitrogen pentoxide'), ('SO2', 'sulfur dioxide'), ('SO3', 'sulfur trioxide'), ('PCl3', 'phosphorus trichloride'), ('PCl5', 'phosphorus pentachloride'),
         ('P4O10', 'tetraphosphorus decoxide'), ('SF6', 'sulfur hexafluoride'), ('CCl4', 'carbon tetrachloride'), ('SiO2', 'silicon dioxide'), ('ClF3', 'chlorine trifluoride'),
         ('XeF4', 'xenon tetrafluoride'), ('BF3', 'boron trifluoride'), ('N2O3', 'dinitrogen trioxide'), ('Cl2O7', 'dichlorine heptoxide'), ('IF5', 'iodine pentafluoride'),
         ('S2Cl2', 'disulfur dichloride'), ('CS2', 'carbon disulfide'), ('OF2', 'oxygen difluoride'), ('NCl3', 'nitrogen trichloride'), ('SCl2', 'sulfur dichloride'), ('BrF5', 'bromine pentafluoride'), ('P4S3', 'tetraphosphorus trisulfide')]
ACIDS = [('HCl', 'hydrochloric acid'), ('HBr', 'hydrobromic acid'), ('HI', 'hydroiodic acid'), ('HF', 'hydrofluoric acid'), ('H2S', 'hydrosulfuric acid'), ('HCN', 'hydrocyanic acid'),
         ('HNO3', 'nitric acid'), ('HNO2', 'nitrous acid'), ('H2SO4', 'sulfuric acid'), ('H2SO3', 'sulfurous acid'), ('H3PO4', 'phosphoric acid'), ('H2CO3', 'carbonic acid'),
         ('HClO4', 'perchloric acid'), ('HClO3', 'chloric acid'), ('HClO2', 'chlorous acid'), ('HClO', 'hypochlorous acid'), ('CH3COOH', 'acetic acid'), ('H2C2O4', 'oxalic acid'), ('HBrO3', 'bromic acid'), ('HIO4', 'periodic acid')]
HYDRATES = [('CuSO4.5H2O', 'copper(II) sulfate pentahydrate'), ('MgSO4.7H2O', 'magnesium sulfate heptahydrate'), ('CaCl2.2H2O', 'calcium chloride dihydrate'), ('Na2CO3.10H2O', 'sodium carbonate decahydrate'),
            ('CoCl2.6H2O', 'cobalt(II) chloride hexahydrate'), ('BaCl2.2H2O', 'barium chloride dihydrate'), ('FeSO4.7H2O', 'iron(II) sulfate heptahydrate'), ('Na2SO4.10H2O', 'sodium sulfate decahydrate')]

ISO = [  # element, [(mass number, isotopic mass, abundance %)]
    ('B', [(10, 10.0129, 19.9), (11, 11.0093, 80.1)]), ('Cl', [(35, 34.9689, 75.78), (37, 36.9659, 24.22)]), ('Cu', [(63, 62.9296, 69.15), (65, 64.9278, 30.85)]),
    ('Br', [(79, 78.9183, 50.69), (81, 80.9163, 49.31)]), ('Li', [(6, 6.0151, 7.59), (7, 7.0160, 92.41)]), ('Ga', [(69, 68.9256, 60.11), (71, 70.9247, 39.89)]),
    ('Mg', [(24, 23.9850, 78.99), (25, 24.9858, 10.00), (26, 25.9826, 11.01)]), ('Si', [(28, 27.9769, 92.23), (29, 28.9765, 4.68), (30, 29.9738, 3.09)]),
    ('Ag', [(107, 106.9051, 51.84), (109, 108.9048, 48.16)]), ('Rb', [(85, 84.9118, 72.17), (87, 86.9092, 27.83)])]

def fig_rutherford():
    s = txt(20, 24, 'Gold-foil experiment (Geiger and Marsden, 1909; interpreted by Rutherford, 1911)', 'ti', 'start')
    s += rect(30, 90, 70, 40, 'rgba(251,191,36,.15)', '#fbbf24', ' rx="6"') + txt(65, 150, 'alpha source', 'sm')
    s += rect(300, 50, 8, 120, 'rgba(251,191,36,.5)', '#fbbf24') + txt(304, 190, 'thin gold foil', 'sm')
    s += path('M 342 42 A 80 80 0 0 1 342 178', 'b2', ' style="stroke-dasharray:4 4"') + txt(470, 200, 'detector screen (all around)', 'sm')
    for dy in (-12, -6, 0, 6, 12):
        s += arrow(100, 110 + dy, 296, 110 + dy, 'b2', '#38bdf8', 6)
        s += arrow(310, 110 + dy, 430, 110 + dy * 1.3, 'b2', '#38bdf8', 6)
    s += arrow(310, 104, 400, 55, 'b2', '#fb7185', 6) + arrow(310, 116, 395, 170, 'b2', '#fb7185', 6) + arrow(304, 110, 205, 70, 'b2', '#fb7185', 6)
    s += txt(520, 105, 'most pass straight through:', 'sm', 'start') + txt(520, 121, 'the atom is mostly empty', 'sm', 'start')
    s += txt(410, 45, 'a few deflect', 'sm', 'start') + txt(200, 60, 'about 1 in 8000 bounces back:', 'sm', 'end') + txt(200, 76, 'a tiny, dense, positive nucleus', 'sm', 'end')
    return svg(660, 215, 'Rutherford gold foil experiment', s)

def fig_notation():
    s = txt(20, 24, 'Nuclide symbol', 'ti', 'start')
    s += '<text class="big" x="282" y="120">Cl</text>' + '<text x="250" y="88" style="font-size:18px">37</text>' + '<text x="250" y="125" style="font-size:18px">17</text>'
    s += arrow(230, 82, 247, 82, 'b2', '#fbbf24', 6) + txt(225, 86, 'mass number A = protons + neutrons', 'sm', 'end')
    s += arrow(230, 120, 247, 120, 'b2', '#38bdf8', 6) + txt(225, 124, 'atomic number Z = protons', 'sm', 'end')
    s += txt(370, 70, 'protons = Z = 17', '', 'start') + txt(370, 95, 'neutrons = A − Z = 20', '', 'start') + txt(370, 120, 'electrons = 17 (neutral atom)', '', 'start')
    s += txt(30, 160, 'For the ion ³⁷Cl⁻: 17 p, 20 n, 18 e⁻ (one extra electron). Isotopes share Z and differ in A: ³⁵Cl and ³⁷Cl.', 'sm', 'start')
    return svg(640, 180, 'Nuclide symbol notation', s)

def fig_ms():
    p = Plot(70, 40, 480, 140, (22.5, 27.5), (0, 100))
    p.axes('mass (u)', 'relative abundance (%)', xt=(23, 24, 25, 26, 27), yt=(0, 25, 50, 75, 100))
    s = p.s
    for m, a, lab in [(23.985, 78.99, '²⁴Mg 78.99%'), (24.986, 10.00, '²⁵Mg 10.00%'), (25.983, 11.01, '²⁶Mg 11.01%')]:
        s += '<rect x="%.1f" y="%.1f" width="10" height="%.1f" style="fill:#38bdf8" rx="2"/>' % (p.X(m) - 5, p.Y(a), p.Y(0) - p.Y(a)) + txt(p.X(m), p.Y(a) - 6, lab, 'sm')
    s += txt(20, 24, 'Mass spectrum of magnesium', 'ti', 'start')
    s += txt(560, 70, 'average = 0.7899(23.985)', 'sm', 'end') + txt(560, 86, '+ 0.1000(24.986)', 'sm', 'end') + txt(560, 102, '+ 0.1101(25.983)', 'sm', 'end') + txt(560, 120, '= 24.31 u', '', 'end')
    return svg(600, 225, 'Mass spectrum of magnesium', s)

PT = [['H', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', '', 'He'],
      ['Li', 'Be', '', '', '', '', '', '', '', '', '', '', 'B', 'C', 'N', 'O', 'F', 'Ne'],
      ['Na', 'Mg', '', '', '', '', '', '', '', '', '', '', 'Al', 'Si', 'P', 'S', 'Cl', 'Ar'],
      ['K', 'Ca', 'Sc', 'Ti', 'V', 'Cr', 'Mn', 'Fe', 'Co', 'Ni', 'Cu', 'Zn', 'Ga', 'Ge', 'As', 'Se', 'Br', 'Kr'],
      ['Rb', 'Sr', 'Y', 'Zr', 'Nb', 'Mo', 'Tc', 'Ru', 'Rh', 'Pd', 'Ag', 'Cd', 'In', 'Sn', 'Sb', 'Te', 'I', 'Xe'],
      ['Cs', 'Ba', 'La', 'Hf', 'Ta', 'W', 'Re', 'Os', 'Ir', 'Pt', 'Au', 'Hg', 'Tl', 'Pb', 'Bi', 'Po', 'At', 'Rn'],
      ['Fr', 'Ra', 'Ac', 'Rf', 'Db', 'Sg', 'Bh', 'Hs', 'Mt', 'Ds', 'Rg', 'Cn', 'Nh', 'Fl', 'Mc', 'Lv', 'Ts', 'Og']]
METALLOID = {'B', 'Si', 'Ge', 'As', 'Sb', 'Te'}
NONMETAL = {'H', 'He', 'C', 'N', 'O', 'F', 'Ne', 'P', 'S', 'Cl', 'Ar', 'Se', 'Br', 'Kr', 'I', 'Xe', 'Rn', 'At', 'Ts', 'Og'}
def fig_pt(color=None, title='The periodic table: metals, nonmetals and metalloids', legend=True, labels=None):
    s = txt(20, 22, title, 'ti', 'start'); w, h, x0, y0 = 33, 30, 25, 50
    for r, row in enumerate(PT):
        for c, e in enumerate(row):
            if not e: continue
            if color: col = color(e, r, c)
            else: col = 'rgba(52,211,153,.30)' if e in METALLOID else ('rgba(251,113,133,.25)' if e in NONMETAL else 'rgba(56,189,248,.22)')
            s += rect(x0 + c * w, y0 + r * h, w - 2, h - 2, col, 'none', ' rx="3"') + txt(x0 + c * w + (w - 2) / 2, y0 + r * h + 19, e, 'sm')
    for c in range(18): s += txt(x0 + c * w + 15, y0 - 6, str(c + 1), 'sm')
    for r in range(7): s += txt(x0 - 8, y0 + r * h + 19, str(r + 1), 'sm', 'end')
    if legend:
        for i, (col, t) in enumerate([('rgba(56,189,248,.22)', 'metal'), ('rgba(52,211,153,.30)', 'metalloid'), ('rgba(251,113,133,.25)', 'nonmetal')]):
            s += rect(105 + i * 105, 60, 14, 14, col, 'none') + txt(124 + i * 105, 72, t, 'sm', 'start')
    if labels: s += labels
    return svg(630, 275, title, s)

def lesson():
    L = md('''
Everything in chemistry rests on one idea: matter is made of atoms, and atoms combine in definite ways. This chapter follows how that idea was established, what an atom is made of, how isotopes explain non-integer atomic masses, how the periodic table is laid out, and how atoms gain or lose electrons to become ions. It ends with the naming rules you will use for the rest of the course: once you can go from "iron(III) sulfate" to Fe_{2}(SO_{4})_{3} and back without thinking, every stoichiometry problem gets easier.

## 1. The atomic theory
John Dalton (1808) proposed that each element is made of tiny indivisible atoms, that all atoms of an element are alike, that compounds are atoms combined in small whole-number ratios, and that reactions rearrange atoms without creating or destroying them. Three laws he was explaining still make good checks:
- **Conservation of mass**: total mass is unchanged in a reaction (Lavoisier).
- **Definite proportions**: a given compound always has the same elements in the same mass ratio (Proust). All pure water is 88.8% oxygen by mass.
- **Multiple proportions**: when two elements form more than one compound, the masses of one element that combine with a fixed mass of the other are in small whole-number ratios. In CO and CO_{2}, the mass of O per gram of C is in a 1 : 2 ratio.

Dalton's atoms turned out to be divisible. J. J. Thomson's cathode-ray experiments (1897) showed that all atoms contain the same light, negative particle, the **electron**, and measured its charge-to-mass ratio. Millikan's oil-drop experiment (1909) fixed its charge at 1.602 × 10^{−19} C, which gave its mass, 9.109 × 10^{−31} kg. Thomson pictured the atom as a diffuse positive sphere with electrons embedded in it.
''')
    L += fig(fig_rutherford(), '**Figure 1.** Alpha particles fired at gold foil. If positive charge were spread out, all should pass with small deflections. The rare large-angle bounces showed that the positive charge and almost all of the mass sit in a nucleus about 10^{−15} m across, inside an atom about 10^{−10} m across.')
    L += md('''
## 2. Inside the atom
The nucleus holds **protons** (charge +1, mass about 1 u) and **neutrons** (no charge, mass about 1 u). Electrons (charge −1, mass about 1/1836 u) occupy the space around it. One atomic mass unit (u, also called the dalton) is defined as 1/12 of the mass of one carbon-12 atom, 1.6605 × 10^{−27} kg.
''')
    L += table(['Particle', 'Charge', 'Mass (u)', 'Where'], [['proton', '+1', '1.00728', 'nucleus'], ['neutron', '0', '1.00866', 'nucleus'], ['electron', '−1', '0.000549', 'around the nucleus']])
    L += md('''
The **atomic number** Z, the number of protons, defines the element: every atom with 26 protons is iron. The **mass number** A is protons plus neutrons. In a neutral atom electrons equal protons; an ion has gained or lost electrons, never protons.
''')
    L += fig(fig_notation(), '**Figure 2.** The nuclide symbol. Read Z from the element (or the subscript), then neutrons = A − Z and electrons = Z − charge.')
    L += md('''
## 3. Isotopes and average atomic mass
**Isotopes** are atoms of the same element with different numbers of neutrons. They behave almost identically in chemical reactions because chemistry is about electrons. Most elements occur as a fixed mixture of isotopes, and the atomic mass printed on the periodic table is the abundance-weighted average:

<p class="mono" style="text-align:center">average atomic mass = Σ (fractional abundance × isotopic mass)</p>

A **mass spectrometer** measures it directly: atoms are ionized, accelerated, and separated by mass-to-charge ratio, giving a peak for each isotope whose height is its abundance.
''')
    L += fig(fig_ms(), '**Figure 3.** Magnesium has three stable isotopes. The weighted average, 24.31 u, matches no single atom; it is the average of a very large population.')
    L += md('''
This explains why chlorine's mass is 35.45 and not a whole number: about three quarters of chlorine atoms are ^{35}Cl and one quarter ^{37}Cl. Run the calculation backwards and you can find abundances from an average (Example 2).

## 4. The periodic table
Mendeleev (1869) arranged the elements by atomic mass and grouped those with similar properties, leaving gaps for elements not yet found (gallium and germanium were found soon after with the properties he predicted). Today's table is ordered by atomic number. Vertical columns are **groups** (numbered 1 to 18) and horizontal rows are **periods**. Elements in a group have similar chemistry because they have the same number of outer electrons (Chapter 7 shows why).
''')
    L += fig(fig_pt(), '**Figure 4.** Metals (left and center) are shiny, conduct electricity and tend to lose electrons. Nonmetals (upper right) are poor conductors and tend to gain or share electrons. Metalloids along the staircase have intermediate properties.')
    L += md('''
Named groups to know: **alkali metals** (group 1, not H), **alkaline earth metals** (group 2), **halogens** (group 17), **noble gases** (group 18). Groups 3 to 12 are the **transition metals**; groups 1, 2 and 13 to 18 are the **main-group** elements. Seven elements exist as diatomic molecules: H_{2}, N_{2}, O_{2}, F_{2}, Cl_{2}, Br_{2}, I_{2}.

## 5. Ions and their charges
Main-group atoms tend to gain or lose electrons to reach the electron count of the nearest noble gas. That predicts charges from the group:
''')
    L += table(['Group', '1', '2', '13', '15', '16', '17'], [['Typical ion', '+1 (Na^{+})', '+2 (Mg^{2+})', '+3 (Al^{3+})', '−3 (N^{3−})', '−2 (O^{2−})', '−1 (Cl^{−})']])
    L += md('''
Transition metals often form more than one cation (Fe^{2+} and Fe^{3+}, Cu^{+} and Cu^{2+}); a few have only one common charge: Ag^{+}, Zn^{2+}, Cd^{2+}. **Polyatomic ions** are charged groups of covalently bonded atoms that stay together through reactions; the reference sheet lists the common ones, and they must be memorized. A useful pattern for oxyanions: the -ate ion has one more oxygen than the -ite ion with the same charge (nitrate NO_{3}^{−}, nitrite NO_{2}^{−}); for the chlorine family, per-...-ate has one more O than -ate and hypo-...-ite one fewer than -ite (ClO_{4}^{−}, ClO_{3}^{−}, ClO_{2}^{−}, ClO^{−}). Adding H^{+} to a polyatomic anion makes "hydrogen ...": HCO_{3}^{−} is hydrogen carbonate (bicarbonate).

## 6. Ionic and molecular compounds
An **ionic compound** is a lattice of cations and anions held by electrostatic attraction, typically a metal with a nonmetal (or with a polyatomic ion). Its formula gives the simplest ratio (a **formula unit**), chosen so the charges cancel. A **molecular compound** is made of discrete molecules held together by shared electrons, typically between nonmetals; its formula gives the actual atoms in one molecule.

To write an ionic formula, find the least common multiple of the charges: Al^{3+} and O^{2−} need 6 of each charge, so 2 Al and 3 O, Al_{2}O_{3}. Use parentheses when more than one polyatomic ion is needed: Ca(NO_{3})_{2}, not CaNO_{32}.

## 7. Naming ionic compounds
- Cation first, then anion. Monatomic anions end in **-ide** (chloride, oxide, nitride).
- Metals that form only one cation are named as the element: NaCl, sodium chloride.
- Metals with more than one possible charge get a Roman numeral for the charge (the **Stock system**): FeCl_{3} is iron(III) chloride, because three Cl^{−} require Fe^{3+}. The older names (ferric, ferrous, cupric, cuprous) still appear on bottles.
- Polyatomic ions keep their names: NH_{4}NO_{3} is ammonium nitrate.
- Hydrates add a Greek prefix + "hydrate": CuSO_{4}·5H_{2}O is copper(II) sulfate pentahydrate.

Working backwards from a formula: the anion's charge is fixed, so the cation's charge follows. In Fe_{2}(SO_{4})_{3} the three sulfates carry −6, so each Fe is +3.

## 8. Naming molecular compounds and acids
Binary molecular compounds (two nonmetals) use Greek prefixes for the number of each atom: mono, di, tri, tetra, penta, hexa, hepta, octa, nona, deca. The first element drops "mono" (CO is carbon monoxide, not monocarbon monoxide), and the final vowel of a prefix is dropped before "oxide" (pentoxide, monoxide). N_{2}O_{5} is dinitrogen pentoxide; SF_{6} is sulfur hexafluoride. Never use prefixes for ionic compounds: MgCl_{2} is magnesium chloride.

Acids are named from their anions:
- Anion ending in **-ide** → **hydro...ic acid**: HCl (chloride) is hydrochloric acid; HCN (cyanide) is hydrocyanic acid.
- Anion ending in **-ate** → **...ic acid**: H_{2}SO_{4} (sulfate) is sulfuric acid; HNO_{3} is nitric acid.
- Anion ending in **-ite** → **...ous acid**: HNO_{2} (nitrite) is nitrous acid; HClO (hypochlorite) is hypochlorous acid.
''')
    L += ex('Counting particles', 'How many protons, neutrons and electrons are in ^{56}Fe^{3+}?', 'Fe has Z = 26, so 26 protons. Neutrons = 56 − 26 = **30**. The 3+ charge means three electrons were lost: 26 − 3 = **23** electrons.')
    L += ex('Abundances from the average', 'Boron (10.81 u) has two isotopes: ^{10}B (10.013 u) and ^{11}B (11.009 u). Find the abundance of ^{10}B.',
            'Let x be the fraction of ^{10}B: 10.013x + 11.009(1 − x) = 10.81, so 11.009 − 0.996x = 10.81 and x = 0.199. Boron is about **19.9%** ^{10}B and 80.1% ^{11}B. The average sits closer to 11, so the heavier isotope must be the more abundant.')
    L += ex('Formula from a name', 'Write the formula of chromium(III) sulfate.', 'Cr^{3+} and SO_{4}^{2−}: LCM of 3 and 2 is 6, so 2 Cr and 3 SO_{4}: **Cr_{2}(SO_{4})_{3}**.')
    L += ex('Name from a formula', 'Name Co(NO_{3})_{2}, Mn_{2}O_{3}, N_{2}O_{4} and HClO_{3}.',
            'Two nitrates carry −2, so cobalt is +2: **cobalt(II) nitrate**. Three oxides carry −6 shared by 2 Mn: **manganese(III) oxide**. Two nonmetals: **dinitrogen tetroxide**. ClO_{3}^{−} is chlorate, so HClO_{3} is **chloric acid**.')
    L += ex('Multiple proportions', 'One oxide of nitrogen is 46.7% N by mass, another 30.4% N. Show that they obey the law of multiple proportions.',
            'Per 1.000 g N: first oxide 53.3/46.7 = 1.141 g O; second 69.6/30.4 = 2.289 g O. Ratio 2.289/1.141 = 2.006 ≈ **2 : 1**, a small whole number (they are NO and NO_{2}).')
    L += md('''
## 9. Common mistakes
- Changing the number of protons to make an ion. Only electrons change; protons define the element.
- Using Greek prefixes for ionic compounds (MgCl_{2} is not "magnesium dichloride") or forgetting them for molecular ones.
- Writing a Roman numeral equal to the subscript instead of the charge: FeO is iron(II) oxide, Fe_{2}O_{3} is iron(III) oxide.
- Leaving out parentheses around polyatomic ions: Mg(OH)_{2}, not MgOH_{2}.
- Thinking the periodic-table mass is the mass of a real atom. No chlorine atom has a mass of 35.45 u.
- Confusing -ate/-ite with -ic/-ous: -ate → -ic, -ite → -ous ("I ate something icky").

## 10. Check yourself
- An ion has 34 protons, 45 neutrons and 36 electrons. Write its symbol.
- Copper is 69.15% ^{63}Cu (62.930 u) and the rest ^{65}Cu (64.928 u). Calculate its atomic mass.
- Write formulas: ammonium phosphate, tin(IV) oxide, calcium hypochlorite, diphosphorus pentoxide.
- Name: K_{2}Cr_{2}O_{7}, CuCl, PBr_{3}, H_{2}SO_{3}, NaHCO_{3}.
- Why do ^{12}C and ^{14}C have the same chemical properties?

## Summary
- Atoms: a tiny dense nucleus (protons + neutrons) with electrons around it. Z = protons defines the element; A = protons + neutrons.
- Isotopes differ in neutrons. Atomic mass = abundance-weighted average of isotope masses.
- Periodic table: groups share outer-electron counts and chemistry; metals left, nonmetals upper right, metalloids on the staircase.
- Main-group ion charges follow the group: +1, +2, +3, −3, −2, −1 for groups 1, 2, 13, 15, 16, 17.
- Ionic formulas balance charge; name cation then anion, with a Roman numeral for variable-charge metals. Molecular compounds use Greek prefixes.
- Acids: -ide → hydro-ic, -ate → -ic, -ite → -ous.
''')
    return L

CARDS = [
    ('Atomic number Z', 'Number of protons; defines the element'),
    ('Mass number A', 'Protons + neutrons'),
    ('Isotopes', 'Same element (same Z), different numbers of neutrons (different A)'),
    ('Rutherford gold foil result', 'Atom is mostly empty space with a tiny, dense, positive nucleus'),
    ('Law of multiple proportions', 'Masses of one element combining with a fixed mass of another form small whole-number ratios'),
    ('Seven diatomic elements', 'H<sub>2</sub>, N<sub>2</sub>, O<sub>2</sub>, F<sub>2</sub>, Cl<sub>2</sub>, Br<sub>2</sub>, I<sub>2</sub>'),
    ('Sulfate, sulfite', 'SO<sub>4</sub><sup>2−</sup>, SO<sub>3</sub><sup>2−</sup>'),
    ('Phosphate, carbonate, nitrate', 'PO<sub>4</sub><sup>3−</sup>, CO<sub>3</sub><sup>2−</sup>, NO<sub>3</sub><sup>−</sup>'),
    ('Permanganate, dichromate', 'MnO<sub>4</sub><sup>−</sup>, Cr<sub>2</sub>O<sub>7</sub><sup>2−</sup>'),
    ('Perchlorate, chlorate, chlorite, hypochlorite', 'ClO<sub>4</sub><sup>−</sup>, ClO<sub>3</sub><sup>−</sup>, ClO<sub>2</sub><sup>−</sup>, ClO<sup>−</sup>'),
    ('Acid names from anions', '-ide → hydro-…-ic acid; -ate → -ic acid; -ite → -ous acid'),
    ('Ammonium, hydroxide, cyanide, acetate', 'NH<sub>4</sub><sup>+</sup>, OH<sup>−</sup>, CN<sup>−</sup>, CH<sub>3</sub>COO<sup>−</sup>'),
    ('Halogens / alkali metals / alkaline earth metals', 'Group 17 / group 1 / group 2'),
]

def group_of(e):
    for r, row in enumerate(PT):
        if e in row: return row.index(e) + 1, r + 1
def bank(B, n):
    def pne(r):
        e = r.choice(SYM[:56]); z = Z[e]
        A = round(AW[e]) + r.choice([-1, 0, 0, 1, 2]) if e not in ('Tc',) else 98
        if A <= z: return None
        g, _ = group_of(e)
        ch = {1: 1, 2: 2, 13: 3, 15: -3, 16: -2, 17: -1}.get(g, 0) if r.random() < .6 and e != 'H' else 0
        if g in range(3, 13) and r.random() < .5: ch = r.choice([2, 3])
        if e in ('He', 'Ne', 'Ar', 'Kr', 'Xe', 'B', 'C', 'Si', 'Ge'): ch = 0
        cs = '' if ch == 0 else ('%s%s' % (abs(ch) if abs(ch) > 1 else '', '+' if ch > 0 else '−'))
        sym = '<sup>%d</sup>%s%s' % (A, e, '<sup>%s</sup>' % cs if cs else '')
        p, nn, el = z, A - z, z - ch
        right = '%d p, %d n, %d e<sup>−</sup>' % (p, nn, el)
        wr = ['%d p, %d n, %d e<sup>−</sup>' % x for x in [(p, nn, z + ch), (p, A, el), (nn, p, el), (A - z, z, z), (p, nn + 1, el)] if x != (p, nn, el)]
        return mc('How many protons, neutrons and electrons are in %s?' % sym, right, wr,
                  'Z = %d for %s, so %d protons. Neutrons = A − Z = %d − %d = %d. Electrons = protons − charge = %d − (%d) = %d.' % (z, NAME[e], z, A, z, nn, z, ch, el))
    B.add('g1_pne', n, 'Protons, neutrons and electrons', pne, 50)['rush'] = True

    def avg(r):
        e, iso = r.choice(ISO)
        jit = [(A, m, a) for A, m, a in iso]
        v = sum(m * a / 100 for A, m, a in jit)
        st = ', '.join('<sup>%d</sup>%s %.4f u (%.2f%%)' % (A, e, m, a) for A, m, a in jit)
        return fill('Calculate the average atomic mass of %s from its isotopes: %s.' % (NAME[e], st), [repr(v)],
                    'Average = Σ(fraction × mass) = ' + ' + '.join('%.4f(%.4f)' % (a / 100, m) for A, m, a in jit) + ' = %.3f u.' % v, tol=0.0005,
                    h='Convert each percentage to a fraction, multiply by the isotope mass, and add.')
    B.add('g1_avgmass', n, 'Average atomic mass', avg, 10)

    def avg2(r):
        # invented two-isotope element
        m1 = r.randint(40, 120) + round(r.uniform(-.08, .08), 4); m2 = m1 + r.choice([1, 2, 2, 3]) + round(r.uniform(-.01, .01), 4)
        f1 = round(r.uniform(.15, .85), 3); v = f1 * m1 + (1 - f1) * m2
        k = r.choice(['avg', 'ab'])
        if k == 'avg':
            return fill('Element X has two isotopes: %.4f u (%.1f%%) and %.4f u (%.1f%%). What is its average atomic mass?' % (m1, f1 * 100, m2, 100 - f1 * 100), [repr(v)],
                        '%.3f(%.4f) + %.3f(%.4f) = %.3f u.' % (f1, m1, 1 - f1, m2, v), tol=0.0003)
        vv = round(v, 3); f = (m2 - vv) / (m2 - m1)
        return fill('Element X (average atomic mass %.3f u) has two isotopes, %.4f u and %.4f u. What percentage of X is the lighter isotope?' % (vv, m1, m2), [repr(f * 100)],
                    'Let x = fraction of the lighter isotope: %.4f x + %.4f(1 − x) = %.3f, so x = (%.4f − %.3f)/(%.4f − %.4f) = %.3f, i.e. %.1f%%.' % (m1, m2, vv, m2, vv, m2, m1, f, f * 100), tol=0.01)
    B.add('g1_isomath', n, 'Isotope abundance calculations', avg2, 36, lv=2)

    def ioncharge(r):
        g = r.choice([1, 2, 13, 15, 16, 17]); el = [e for e in [row[g - 1] for row in PT[1:6]] if e not in ('Tl', 'Bi', 'Po', 'At', 'Sb', 'As', 'Te', 'Ga', 'In', 'Fr', 'Ra')]
        e = r.choice(el); c = {1: 1, 2: 2, 13: 3, 15: -3, 16: -2, 17: -1}[g]
        f = lambda c: '%s%s' % (abs(c) if abs(c) > 1 else '', '+' if c > 0 else '−')
        return mc('What charge does %s (%s) most commonly take as a monatomic ion?' % (NAME[e], e), f(c), [f(x) for x in [-c, c + (1 if c > 0 else -1), c - (1 if c > 0 else -1) or (2 if c > 0 else -2), 2 * c]],
                  '%s is in group %d. It %s %d electron%s to match the nearest noble gas, giving %s<sup>%s</sup>.' % (NAME[e].capitalize(), g, 'loses' if c > 0 else 'gains', abs(c), '' if abs(c) == 1 else 's', e, f(c)))
    B.add('g1_ion', n, 'Predicting ion charges', ioncharge, 30)['rush'] = True

    def pairs(r):
        while True:
            c = r.choice(CATIONS); a = r.choice(ANIONS)
            if c[0] == 'NH4' and a[0] in ('H', 'N', 'P', 'O2', 'O'): continue
            if a[0] in ('H', 'N', 'P') and c[3] == 0: continue
            if a[0] == 'O2' and c[0] not in ('Na', 'K', 'Li', 'Ba', 'Ca', 'Mg', 'Sr'): continue
            return c, a
    def iname(r):
        c, a = pairs(r); f, nm = ionic(c, a)
        wr = []
        # wrong numeral / prefixes / ite-ate swap
        if c[3] == 0:
            for alt in CATIONS:
                if alt[0] == c[0] and alt[1] != c[1]: wr.append(alt[2] + ' ' + a[2])
            wr.append(NAME.get(c[0], c[2].split('(')[0]) + ' ' + a[2])
        else:
            l = c[1] * a[1] // math.gcd(c[1], a[1])
            pre = PREFIX[l // a[1]] if l // a[1] > 1 else ''
            wr.append(c[2] + ' ' + pre + a[2])
            wr.append(c[2].split('(')[0] + '(%s) ' % ['', 'I', 'II', 'III', 'IV'][min(4, l // a[1])] + a[2])
        sw = {'sulfate': 'sulfite', 'sulfite': 'sulfate', 'nitrate': 'nitrite', 'nitrite': 'nitrate', 'chlorate': 'chlorite', 'chlorite': 'chlorate', 'chloride': 'chlorate', 'oxide': 'oxygenide', 'sulfide': 'sulfate', 'phosphate': 'phosphide', 'carbonate': 'carbide', 'hydroxide': 'hydride', 'cyanide': 'cyanate', 'acetate': 'acetite'}
        wr.append(c[2] + ' ' + sw.get(a[2], a[2] + 'ate'))
        wr.append(c[2] + ' ' + a[2].replace('ide', 'ite') if a[2].endswith('ide') else c[2].replace('(', ' (') + ' ' + a[2] + ' hydrate')
        r.shuffle(wr)
        e = 'The anion %s is %s (%s). ' % (cf(a[0] + '^' + (str(a[1]) if a[1] > 1 else '') + '-'), a[2], 'polyatomic' if a[3] else 'monatomic, -ide ending')
        e += ('The charges must cancel, so each %s is %s+, written as a Roman numeral.' % (c[0], c[1]) if c[3] == 0 else '%s forms only one common ion, so no Roman numeral or prefixes.' % c[2].capitalize())
        return mc('What is the name of %s?' % cf(f), nm, [w for w in wr if w != nm], e)
    B.add('g1_name', n, 'Naming ionic compounds', iname, 60)['rush'] = True

    def iform(r):
        c, a = pairs(r); f, nm = ionic(c, a)
        wr = set()
        wr.add(c[0] + a[0] if c[0] != 'Hg2' else 'HgCl')
        wr.add(ionic((c[0], a[1], '', 0), (a[0], c[1], '', a[3]))[0] if c[1] != a[1] else c[0] + '2' + a[0] + '2')
        if a[3]: wr.add(f.replace('(', '').replace(')', ''))
        wr.add(ionic(c, (a[0], a[1] + 1, '', a[3]))[0]); wr.add(ionic((c[0], c[1] + 1, '', 0), a)[0])
        wr = [w for w in wr if w != f]
        return mc('What is the formula of %s?' % nm, cf(f), [cf(w) for w in wr],
                  '%s is %s and %s is %s. Use the least common multiple of the charges so they cancel: %s.' % (c[2].capitalize(), cf(c[0] + '^' + (str(c[1]) if c[1] > 1 else '') + '+'), a[2], cf(a[0] + '^' + (str(a[1]) if a[1] > 1 else '') + '-'), cf(f)))
    B.add('g1_formula', n, 'Formulas of ionic compounds', iform, 60)['rush'] = True

    def mol(r):
        k = r.choice(['n', 'f', 'acid', 'acidf', 'hyd'])
        if k in ('n', 'f'):
            f, nm = r.choice(MOLEC)
            others = [x for x in MOLEC if x[0] != f]
            fake = nm.replace('di', 'tri') if 'di' in nm else ('di' + nm if not nm.startswith('di') else nm[2:])
            if k == 'n':
                wr = [fake, r.choice(others)[1]]
                wr.append(nm.replace('ide', 'ate') if nm.endswith('ide') else nm + ' oxide')
                return mc('What is the name of %s?' % cf(f), nm, wr, 'Two nonmetals: a molecular compound, so Greek prefixes give the number of each atom (mono is dropped on the first element).')
            # formula from name
            wr = [cf(x) for x in variants(f, r)][:3]
            return mc('What is the formula of %s?' % nm, cf(f), [w for w in wr if w != cf(f)], 'Each Greek prefix is a subscript: mono 1, di 2, tri 3, tetra 4, penta 5, hexa 6, hepta 7, deca 10.')
        if k in ('acid', 'acidf'):
            f, nm = r.choice(ACIDS)
            stem = nm.replace(' acid', '')
            alts = {'ic': 'ous', 'ous': 'ic'}
            wr = []
            if nm.startswith('hydro'): wr += [nm.replace('hydro', ''), nm.replace('ic acid', 'ous acid')]
            elif 'ous' in nm: wr += [nm.replace('ous', 'ic'), 'hydro' + nm]
            else: wr += [nm.replace('ic acid', 'ous acid'), 'hydro' + nm]
            wr.append(r.choice([x for x in ACIDS if x[1] != nm])[1])
            if k == 'acid':
                return mc('What is the name of the acid %s (in water)?' % cf(f), nm, wr, '-ide anions give hydro-…-ic acids; -ate anions give -ic acids; -ite anions give -ous acids.')
            fw = list({cf(x[0]) for x in ACIDS if x[0] != f and (x[0][:2] == f[:2] or x[0][-2:] == f[-2:])})
            r.shuffle(fw)
            if f != 'CH3COOH': fw = [cf(x) for x in variants(f, r)][:2] + fw
            return mc('What is the formula of %s?' % nm, cf(f), fw[:3], 'Find the anion first (-ic from -ate, -ous from -ite, hydro-ic from -ide), then add enough H<sup>+</sup> to cancel its charge.')
        f, nm = r.choice(HYDRATES)
        wr = [nm.replace(nm.split()[-1], p + 'hydrate') for p in ['mono', 'di', 'tri', 'penta', 'hexa', 'hepta', 'deca'] if p + 'hydrate' != nm.split()[-1]]
        r.shuffle(wr)
        return mc('What is the name of %s?' % cf(f), nm, wr[:3], 'The number of waters per formula unit is given by a Greek prefix before "hydrate".')
    B.add('g1_molname', n, 'Naming molecular compounds, acids and hydrates', mol, 60)['rush'] = True

    def classify(r):
        k = r.choice(['mnm', 'group', 'ionmol', 'block'])
        if k == 'mnm':
            e = r.choice([x for row in PT[:6] for x in row if x])
            a = 'metalloid' if e in METALLOID else ('nonmetal' if e in NONMETAL else 'metal')
            return mc('Is %s (%s) a metal, nonmetal or metalloid?' % (NAME.get(e, e), e), a, [x for x in ['metal', 'nonmetal', 'metalloid'] if x != a], 'Metalloids lie along the staircase: B, Si, Ge, As, Sb, Te. Nonmetals are to its upper right (plus H).')
        if k == 'group':
            opts = [('alkali metal', [1]), ('alkaline earth metal', [2]), ('halogen', [17]), ('noble gas', [18]), ('transition metal', list(range(3, 13)))]
            nm, gs = r.choice(opts); g = r.choice(gs)
            e = r.choice([row[g - 1] for row in PT[1:6] if row[g - 1]])
            return mc('%s (%s) belongs to which family?' % (NAME.get(e, e).capitalize(), e), nm, [o[0] for o in opts if o[0] != nm], '%s is in group %d.' % (NAME.get(e, e).capitalize(), g))
        if k == 'ionmol':
            c, a = pairs(r); f = ionic(c, a)[0]
            if r.random() < .5: return mc('Is %s ionic or molecular?' % cf(f), 'ionic', ['molecular', 'neither: it is an element', 'metallic'], 'A metal (or NH<sub>4</sub><sup>+</sup>) with a nonmetal or polyatomic anion forms an ionic compound.')
            f = r.choice(MOLEC)[0]
            return mc('Is %s ionic or molecular?' % cf(f), 'molecular', ['ionic', 'neither: it is an element', 'metallic'], 'Two nonmetals share electrons: a molecular compound.')
        e = r.choice(['Na', 'Ca', 'Fe', 'Cu', 'Al', 'P', 'Br', 'Xe', 'Zn', 'Si', 'Ba', 'Sn', 'Ni', 'Kr', 'S'])
        g, p = group_of(e)
        return mc('In which group and period is %s?' % NAME[e], 'group %d, period %d' % (g, p), ['group %d, period %d' % x for x in [(p, g), (g, p + 1), (g + 1 if g < 18 else g - 1, p), (g, p - 1)] if x != (g, p) and x[0] <= 18 and x[1] >= 1],
                   'Groups are columns (1 to 18); periods are rows.')
    B.add('g1_table', n, 'The periodic table and compound types', classify, 50)

    def law(r):
        k = r.choice(['mp', 'cons', 'def'])
        if k == 'mp':
            pairs_ = [('C', 'O', 1, 1, 1, 2, 'CO and CO₂'), ('N', 'O', 1, 1, 1, 2, 'NO and NO₂'), ('S', 'O', 1, 2, 1, 3, 'SO₂ and SO₃'), ('Fe', 'O', 1, 1, 2, 3, 'FeO and Fe₂O₃'), ('Cu', 'O', 2, 1, 1, 1, 'Cu₂O and CuO'), ('P', 'Cl', 1, 3, 1, 5, 'PCl₃ and PCl₅')]
            a, b, x1, y1, x2, y2, names = r.choice(pairs_)
            r1 = y1 * AW[b] / (x1 * AW[a]); r2 = y2 * AW[b] / (x2 * AW[a])
            from fractions import Fraction
            fr = Fraction(r2 / r1).limit_denominator(4)
            return mc('Two compounds of %s and %s contain %.3f g and %.3f g of %s per gram of %s. What is the ratio of these masses (second : first)?' % (NAME[a], NAME[b], r1, r2, NAME[b], NAME[a]),
                      '%d : %d' % (fr.numerator, fr.denominator), ['%d : %d' % x for x in [(1, 1), (3, 1), (3, 4), (2, 1), (4, 3), (5, 2), (3, 2)] if x != (fr.numerator, fr.denominator)],
                      '%.3f / %.3f = %.3f, a small whole-number ratio, as the law of multiple proportions requires (the compounds are %s).' % (r2, r1, r2 / r1, names))
        if k == 'cons':
            a = round(r.uniform(2, 20), 2); b = round(r.uniform(2, 20), 2); p = round(r.uniform(1, a + b - 1), 2)
            return fill('%.2f g of A reacts completely with %.2f g of B. One product weighs %.2f g and there is only one other product. What is its mass in grams?' % (a, b, p), [repr(a + b - p)],
                        'Conservation of mass: total products = total reactants = %.2f g, so the other product is %.2f − %.2f = %.2f g.' % (a + b, a + b, p, a + b - p), tol=0.002)
        f = r.choice(['H2O', 'CO2', 'NaCl', 'CH4', 'NH3', 'MgO', 'SO2', 'CaCO3'])
        from chem import parse
        el = list(parse(f).items()); e0, c0 = el[0]; pc = c0 * AW[e0] / mm(f) * 100
        m = round(r.uniform(5, 80), 1)
        return fill('A pure sample of %s is %.2f%% %s by mass. How many grams of %s are in %.1f g of %s from a different source?' % (cf(f), pc, NAME[e0], NAME[e0], m, cf(f)), [repr(m * pc / 100)],
                    'Law of definite proportions: every sample of %s has the same composition, so %.1f × %.4f = %.2f g.' % (cf(f), m, pc / 100, m * pc / 100), tol=0.005)
    B.add('g1_laws', n, 'Laws of chemical combination', law, 40, lv=2)

DRILLS = {'names': [], 'formulas': []}
def _drills():
    r = random.Random(11)
    seen = set()
    for c in CATIONS:
        for a in ANIONS:
            if c[0] == 'NH4' and a[0] in ('H', 'N', 'P', 'O2', 'O'): continue
            if a[0] in ('H', 'N', 'P', 'O2'): continue
            f, nm = ionic(c, a)
            if f in seen: continue
            seen.add(f)
            if r.random() < .22: DRILLS['names'].append(drill('Name: %s' % cf(f), [nm], 'Cation first (Roman numeral if the metal has more than one charge), then the anion.'))
            if r.random() < .22: DRILLS['formulas'].append(drill('Formula: %s' % nm, [f], 'Charges: %s and %s. Balance them with the smallest whole numbers.' % (c[1], -a[1])))
    for f, nm in MOLEC + ACIDS + HYDRATES:
        DRILLS['names'].append(drill('Name: %s' % cf(f), [nm], ''))
        DRILLS['formulas'].append(drill('Formula: %s' % nm, [f, f.replace('.', '*'), f.replace('.', '·')] + (['HC2H3O2', 'CH3CO2H'] if f == 'CH3COOH' else []), ''))
_drills()

RANK = []
