import random
from common import md, fig, ex, table, txt, ln, svg, arrow, circ, rect, Plot, bars, mc, fill, multi, match, num_choices, rank, drill, COL
from icfig import octa, tetra, square, orb
from data_ic import DIONS, GROUP, MNAME, LIGANDS

CH = dict(n=7, short='Coordination', title='Coordination Compounds: Ligands, Isomers and Stability', color='#38bdf8')

LBY = {l[0]: l for l in LIGANDS}

# complex formula, metal, oxidation state, d count, CN, geometry, name
CX = [('[Co(NH_{3})_{6}]^{3+}', 'Co', 3, 6, 6, 'octahedral', 'hexaamminecobalt(III)'),
      ('[Fe(CN)_{6}]^{3−}', 'Fe', 3, 5, 6, 'octahedral', 'hexacyanidoferrate(III)'),
      ('[Fe(CN)_{6}]^{4−}', 'Fe', 2, 6, 6, 'octahedral', 'hexacyanidoferrate(II)'),
      ('[Cr(H_{2}O)_{6}]^{3+}', 'Cr', 3, 3, 6, 'octahedral', 'hexaaquachromium(III)'),
      ('[Ni(H_{2}O)_{6}]^{2+}', 'Ni', 2, 8, 6, 'octahedral', 'hexaaquanickel(II)'),
      ('[PtCl_{4}]^{2−}', 'Pt', 2, 8, 4, 'square planar', 'tetrachloridoplatinate(II)'),
      ('[NiCl_{4}]^{2−}', 'Ni', 2, 8, 4, 'tetrahedral', 'tetrachloridonickelate(II)'),
      ('[Ni(CN)_{4}]^{2−}', 'Ni', 2, 8, 4, 'square planar', 'tetracyanidonickelate(II)'),
      ('[CoCl_{4}]^{2−}', 'Co', 2, 7, 4, 'tetrahedral', 'tetrachloridocobaltate(II)'),
      ('[MnO_{4}]^{−}', 'Mn', 7, 0, 4, 'tetrahedral', 'tetraoxidomanganate(VII)'),
      ('[Cu(NH_{3})_{4}]^{2+}', 'Cu', 2, 9, 4, 'square planar', 'tetraamminecopper(II)'),
      ('[Ag(NH_{3})_{2}]^{+}', 'Ag', 1, 10, 2, 'linear', 'diamminesilver(I)'),
      ('[Co(en)_{3}]^{3+}', 'Co', 3, 6, 6, 'octahedral', 'tris(ethylenediamine)cobalt(III)'),
      ('[Cr(ox)_{3}]^{3−}', 'Cr', 3, 3, 6, 'octahedral', 'trioxalatochromate(III)'),
      ('[Fe(EDTA)]^{−}', 'Fe', 3, 5, 6, 'octahedral', 'ethylenediaminetetraacetatoferrate(III)'),
      ('[PtCl_{2}(NH_{3})_{2}]', 'Pt', 2, 8, 4, 'square planar', 'diamminedichloridoplatinum(II)'),
      ('[CoCl_{2}(NH_{3})_{4}]^{+}', 'Co', 3, 6, 6, 'octahedral', 'tetraamminedichloridocobalt(III)'),
      ('[Mn(H_{2}O)_{6}]^{2+}', 'Mn', 2, 5, 6, 'octahedral', 'hexaaquamanganese(II)'),
      ('[Ti(H_{2}O)_{6}]^{3+}', 'Ti', 3, 1, 6, 'octahedral', 'hexaaquatitanium(III)'),
      ('[V(H_{2}O)_{6}]^{3+}', 'V', 3, 2, 6, 'octahedral', 'hexaaquavanadium(III)'),
      ('[Zn(NH_{3})_{4}]^{2+}', 'Zn', 2, 10, 4, 'tetrahedral', 'tetraamminezinc(II)'),
      ('[PtCl_{6}]^{2−}', 'Pt', 4, 6, 6, 'octahedral', 'hexachloridoplatinate(IV)'),
      ('[Cu(H_{2}O)_{6}]^{2+}', 'Cu', 2, 9, 6, 'distorted octahedral', 'hexaaquacopper(II)'),
      ('[Rh(CO)_{2}I_{2}]^{−}', 'Rh', 1, 8, 4, 'square planar', 'dicarbonyldiiodidorhodate(I)'),
      ('[Co(NO_{2})_{6}]^{3−}', 'Co', 3, 6, 6, 'octahedral', 'hexanitrito-κN-cobaltate(III)')]

ISOM = [('[Co(NH_{3})_{5}Br]SO_{4} and [Co(NH_{3})_{5}SO_{4}]Br', 'ionization isomerism',
         'The two swap a ligand inside the coordination sphere for the counter-ion outside it; one gives a precipitate with BaCl_{2} and the other with AgNO_{3}.'),
        ('[Cr(H_{2}O)_{6}]Cl_{3} and [Cr(H_{2}O)_{5}Cl]Cl_{2}·H_{2}O', 'hydrate isomerism',
         'Water moves between the coordination sphere and the lattice; the three known violet, green and blue-green forms differ in conductivity.'),
        ('[Co(NH_{3})_{5}(NO_{2})]^{2+} and [Co(NH_{3})_{5}(ONO)]^{2+}', 'linkage isomerism',
         'The ambidentate nitrite ion binds through N (yellow nitrito-κN) or O (red nitrito-κO).'),
        ('[Co(NH_{3})_{6}][Cr(CN)_{6}] and [Cr(NH_{3})_{6}][Co(CN)_{6}]', 'coordination isomerism',
         'Both ions are complexes, and the ligand sets are exchanged between the two metals.'),
        ('cis- and trans-[PtCl_{2}(NH_{3})_{2}]', 'geometric (cis–trans) isomerism',
         'Same bonds, different arrangement in space: cisplatin is the anticancer drug and the trans isomer is inactive.'),
        ('fac- and mer-[Co(NH_{3})_{3}Cl_{3}]', 'geometric (fac–mer) isomerism',
         'In an MA_{3}B_{3} octahedron the three identical ligands occupy either one face or a meridian.'),
        ('Δ- and Λ-[Co(en)_{3}]^{3+}', 'optical isomerism',
         'The two propeller forms are non-superimposable mirror images; Werner resolved them in 1911.'),
        ('[Co(SCN)(NH_{3})_{5}]^{2+} and [Co(NCS)(NH_{3})_{5}]^{2+}', 'linkage isomerism',
         'Thiocyanate is ambidentate: hard metals take the N end and soft metals the S end.'),
        ('[PtCl_{2}(NH_{3})_{4}]Br_{2} and [PtBr_{2}(NH_{3})_{4}]Cl_{2}', 'ionization isomerism',
         'The halides swap between the inside and the outside of the coordination sphere.')]
ISOTYPES = sorted({x[1] for x in ISOM})

# complex, number of geometric isomers, explanation
GEOCOUNT = [('square planar MA_{2}B_{2}', 2, 'cis and trans; this is how cisplatin and its inactive partner differ.'),
            ('octahedral MA_{4}B_{2}', 2, 'cis (90°) and trans (180°).'),
            ('octahedral MA_{3}B_{3}', 2, 'facial and meridional.'),
            ('octahedral MA_{6}', 1, 'all six positions are equivalent.'),
            ('octahedral MA_{5}B', 1, 'every position is equivalent to every other before B is placed.'),
            ('tetrahedral MA_{2}B_{2}', 1, 'all four positions of a tetrahedron are adjacent, so there is no cis or trans.'),
            ('square planar MABCD', 3, 'three isomers, according to which ligand sits trans to A.'),
            ('octahedral M(AA)_{2}B_{2} with a bidentate AA', 2, 'cis and trans, and only the cis form is chiral.'),
            ('octahedral MA_{2}B_{2}C_{2}', 6, 'six, of which one pair is a chiral all-cis couple.'),
            ('tetrahedral MABCD', 1, 'no geometric isomers, but the molecule is chiral and exists as two enantiomers.')]

# organometallic, total valence electrons, note
EC18 = [('Cr(CO)_{6}', 18, 'Cr(0) is 6 and six CO give 12.'),
        ('Fe(CO)_{5}', 18, 'Fe(0) is 8 and five CO give 10.'),
        ('Ni(CO)_{4}', 18, 'Ni(0) is 10 and four CO give 8.'),
        ('Mn_{2}(CO)_{10}', 18, 'Each Mn(0) is 7, five CO give 10 and the Mn–Mn bond adds 1.'),
        ('[Mn(CO)_{5}]^{−}', 18, 'Mn is 7, the charge adds 1 and five CO give 10.'),
        ('V(CO)_{6}', 17, 'A rare stable 17-electron radical: V is 5 and six CO give 12.'),
        ('Ferrocene, Fe(C_{5}H_{5})_{2}', 18, 'Fe(0) is 8 and each η^{5}-cyclopentadienyl gives 5.'),
        ('[Co(CO)_{4}]^{−}', 18, 'Co is 9, the charge adds 1 and four CO give 8.'),
        ('HMn(CO)_{5}', 18, 'Mn 7, H 1 and five CO 10.'),
        ('(η^{6}-C_{6}H_{6})Cr(CO)_{3}', 18, 'Cr 6, benzene 6 and three CO 6.'),
        ('Co_{2}(CO)_{8}', 18, 'Co 9, four CO 8 and one Co–Co bond.'),
        ('[Rh(CO)_{2}I_{2}]^{−}', 16, 'A square planar d^{8} complex: 16 electrons is the stable count for those.'),
        ('Vaska’s complex, IrCl(CO)(PPh_{3})_{2}', 16, 'Square planar d^{8} again, which is why it adds H_{2} oxidatively.'),
        ('Wilkinson’s catalyst, RhCl(PPh_{3})_{3}', 16, 'Square planar d^{8}; the vacant site is what makes it a hydrogenation catalyst.'),
        ('W(CO)_{6}', 18, 'W(0) is 6 and six CO give 12.'),
        ('Cr(η^{6}-C_{6}H_{6})_{2}', 18, 'Cr 6 plus two benzene rings at 6 each.')]

# log β values for stepwise comparison
BETA = [('[Ni(NH_{3})_{6}]^{2+}', 8.6, '[Ni(en)_{3}]^{2+}', 18.3, 'six N donors each way, yet the chelate wins by nearly ten orders of magnitude'),
        ('[Cd(NH_{3})_{4}]^{2+}', 7.1, '[Cd(en)_{2}]^{2+}', 10.6, 'four N donors each way'),
        ('[Cu(NH_{3})_{4}]^{2+}', 13.0, '[Cu(en)_{2}]^{2+}', 20.0, 'four N donors each way'),
        ('[Co(NH_{3})_{6}]^{2+}', 5.1, '[Co(en)_{3}]^{2+}', 13.9, 'six N donors each way')]

# ---------- figures ----------
def fig_geom():
    s = txt(20, 22, 'Coordination geometries', 'ti', 'start')
    s += ln(60, 100, 140, 100, 'b2') + circ(60, 100, 12, 'rgba(56,189,248,.18)', '#38bdf8') + txt(60, 104, 'L', 'sm')
    s += circ(140, 100, 12, 'rgba(56,189,248,.18)', '#38bdf8') + txt(140, 104, 'L', 'sm')
    s += circ(100, 100, 14, 'rgba(251,113,133,.2)', '#fb7185') + txt(100, 104, 'M', 'sm')
    s += txt(100, 152, 'linear, CN 2', 'at') + txt(100, 170, '[Ag(NH_{3})_{2}]^{+}', 'sm')
    s += tetra(250, 96, 44)
    s += txt(250, 152, 'tetrahedral, CN 4', 'at') + txt(250, 170, '[CoCl_{4}]^{2−}', 'sm')
    s += square(410, 100, 42)
    s += txt(410, 152, 'square planar, CN 4', 'at') + txt(410, 170, '[PtCl_{4}]^{2−}', 'sm')
    s += octa(570, 100, 46)
    s += txt(570, 152, 'octahedral, CN 6', 'at') + txt(570, 170, '[Co(NH_{3})_{6}]^{3+}', 'sm')
    s += txt(330, 204, 'Six-coordinate octahedral is by far the commonest. Four-coordinate splits by d count: d^{8} metals', 'sm')
    s += txt(330, 222, '(Pt^{2+}, Pd^{2+}, Ni^{2+} with strong-field ligands, Au^{3+}) go square planar, most others tetrahedral.', 'sm')
    return svg(660, 234, 'Coordination geometries', s)

def fig_iso():
    s = txt(20, 22, 'Geometric isomers', 'ti', 'start')
    s += square(110, 104, 42, ('Cl', 'NH_{3}', 'Cl', 'NH_{3}'), 'Pt')
    s += txt(110, 176, 'cis (cisplatin)', 'at')
    s += square(286, 104, 42, ('Cl', 'Cl', 'NH_{3}', 'NH_{3}'), 'Pt')
    s += txt(286, 176, 'trans (inactive)', 'at')
    s += octa(452, 104, 40, ('Cl', 'NH_{3}', 'Cl', 'NH_{3}', 'Cl', 'NH_{3}'), 'Co')
    s += txt(452, 176, 'fac-[CoCl_{3}(NH_{3})_{3}]', 'at')
    s += octa(598, 104, 40, ('Cl', 'Cl', 'Cl', 'NH_{3}', 'NH_{3}', 'NH_{3}'), 'Co')
    s += txt(598, 176, 'mer isomer', 'at')
    s += txt(330, 208, 'cis and trans differ by 90° against 180°; fac puts the three identical ligands on one triangular', 'sm')
    s += txt(330, 226, 'face and mer puts them round a meridian. Infrared and NMR tell them apart at once.', 'sm')
    return svg(660, 238, 'Geometric isomerism', s)

def fig_chiral():
    s = txt(20, 22, 'Δ and Λ: the two propeller forms of [M(L–L)_{3}]', 'ti', 'start')
    def prop(cx, cy, sense, lab):
        t = ''
        import math
        for k in range(3):
            a0 = math.radians(90 + k * 120 + (0 if sense > 0 else 0))
            a1 = a0 + math.radians(52 * sense)
            x0, y0 = cx + 52 * math.cos(a0), cy - 52 * math.sin(a0)
            x1, y1 = cx + 52 * math.cos(a1), cy - 52 * math.sin(a1)
            t += ln(cx, cy, x0, y0, 'b2') + ln(cx, cy, x1, y1, 'b2')
            t += ln(x0, y0, x1, y1, 'b2', ' style="stroke:#38bdf8;stroke-width:3"')
            for (px, py) in ((x0, y0), (x1, y1)):
                t += circ(px, py, 10, 'rgba(56,189,248,.2)', '#38bdf8') + txt(px, py + 4, 'N', 'sm')
        t += circ(cx, cy, 15, 'rgba(251,113,133,.2)', '#fb7185') + txt(cx, cy + 4, 'Co', 'sm')
        t += txt(cx, cy + 90, lab, 'at')
        return t
    s += prop(180, 120, 1, 'Λ (left-handed)') + prop(480, 120, -1, 'Δ (right-handed)')
    s += ln(330, 50, 330, 200, 'dash', ' style="stroke:#94a3b8;stroke-dasharray:5 4"') + txt(330, 42, 'mirror', 'sm')
    s += txt(330, 244, 'Three chelate rings make a propeller with no mirror plane, so the complex is chiral. Werner’s', 'sm')
    s += txt(330, 262, 'resolution of [Co(en)_{3}]^{3+} in 1911 proved that six-coordinate complexes are octahedral.', 'sm')
    return svg(660, 274, 'Optical isomerism in tris-chelates', s)

def fig_chelate():
    items = [('[Ni(NH_{3})_{6}]^{2+}', 8.6), ('[Ni(en)_{3}]^{2+}', 18.3), ('[Cu(NH_{3})_{4}]^{2+}', 13.0),
             ('[Cu(en)_{2}]^{2+}', 20.0), ('[Cd(NH_{3})_{4}]^{2+}', 7.1), ('[Cd(en)_{2}]^{2+}', 10.6)]
    s = bars(60, 46, 540, 150, items, 23, 'log β for ammine and the matching chelate complex', '#38bdf8', '%.1f')
    s += txt(330, 240, 'The donor atoms are the same in each pair. Replacing monodentate ammonia with the', 'sm')
    s += txt(330, 258, 'bidentate chelate releases more particles than it consumes, so ΔS is positive and the', 'sm')
    s += txt(330, 276, 'complex is thousands to billions of times more stable: the chelate effect.', 'sm')
    return svg(660, 288, 'The chelate effect', s)

def fig_trans():
    s = txt(20, 22, 'The trans effect in platinum(II) chemistry', 'ti', 'start')
    s += square(120, 100, 40, ('Cl', 'Cl', 'Cl', 'Cl'), 'Pt')
    s += txt(120, 172, '[PtCl_{4}]^{2−}', 'at')
    s += arrow(190, 100, 250, 100, 'b2', '#38bdf8', 7) + txt(220, 86, '2 NH_{3}', 'sm')
    s += square(330, 100, 40, ('Cl', 'NH_{3}', 'Cl', 'NH_{3}'), 'Pt')
    s += txt(330, 172, 'cis isomer (cisplatin)', 'at')
    s += txt(330, 204, 'Chloride has a larger trans effect than ammonia, so the second ammonia enters trans to a', 'sm')
    s += txt(330, 222, 'chloride, giving the cis product. Starting from [Pt(NH_{3})_{4}]^{2+} and adding chloride gives the', 'sm')
    s += txt(330, 240, 'trans isomer instead. Order: CN^{−} ≈ CO ≈ C_{2}H_{4} > PR_{3} > NO_{2}^{−} > I^{−} > Br^{−} > Cl^{−} > NH_{3} > OH^{−} > H_{2}O.', 'sm')
    return svg(660, 252, 'The trans effect', s)

def lesson():
    return md('''
A **coordination compound** is a metal ion surrounded by **ligands** that each donate an electron pair: a Lewis acid with several Lewis bases attached. Alfred Werner worked the structures out between 1893 and 1913 without ever seeing one, by counting ions in solution and isomers in a bottle, and the vocabulary he invented is still in use.

## 1. The vocabulary

The **coordination number** is the number of donor atoms bonded to the metal, not the number of ligands. The **coordination sphere** is everything inside the square brackets; anything outside is a counter-ion and behaves as a free ion in solution. The **denticity** of a ligand is the number of donor atoms it uses: monodentate (H<sub>2</sub>O, NH<sub>3</sub>, Cl<sup>−</sup>, CN<sup>−</sup>, CO), bidentate (ethylenediamine "en", oxalate, 2,2′-bipyridine), or polydentate (EDTA<sup>4−</sup> with six). A polydentate ligand forms a **chelate** ring, from the Greek for a crab's claw.

Two more terms you will meet constantly. An **ambidentate** ligand has two different possible donor atoms (NO<sub>2</sub><sup>−</sup> through N or O, SCN<sup>−</sup> through S or N), which creates linkage isomers. **Hapticity**, written η<sup>n</sup>, counts the contiguous atoms a π-bonded ligand uses: cyclopentadienyl is usually η<sup>5</sup>.
''') + fig(fig_geom(), 'The four geometries that cover most of the subject.') + md('''
### Naming

1. Name the **ligands first, alphabetically**, then the metal.
2. Use the prefixes di-, tri-, tetra- for simple ligands, and **bis-, tris-, tetrakis-** for ligands whose own names contain a numeral prefix (tris(ethylenediamine)).
3. Anionic ligands end in **-o** (chlorido, cyanido, hydroxido, oxalato); neutral ligands keep their names, with the exceptions **aqua** (H<sub>2</sub>O), **ammine** (NH<sub>3</sub>), **carbonyl** (CO) and **nitrosyl** (NO).
4. Give the metal's oxidation state in Roman numerals in parentheses.
5. If the complex ion is an **anion**, the metal name takes the suffix **-ate**, sometimes with the Latin stem: ferrate, cuprate, argentate, aurate, plumbate, stannate.
6. The cation is named before the anion, as in any salt.

So [Co(NH<sub>3</sub>)<sub>5</sub>Cl]Cl<sub>2</sub> is pentaamminechloridocobalt(III) chloride, and K<sub>3</sub>[Fe(CN)<sub>6</sub>] is potassium hexacyanidoferrate(III).

### Oxidation state and d count

Strip the ligands with their own charges, and whatever is left on the metal is its oxidation state. Then

**d count = group number − oxidation state**

So iron (group 8) in [Fe(CN)<sub>6</sub>]<sup>3−</sup> is Fe(III) and d<sup>5</sup>; platinum (group 10) in [PtCl<sub>4</sub>]<sup>2−</sup> is Pt(II) and d<sup>8</sup>. Every argument in Chapters 8 and 9 starts from that number.

## 2. Isomerism

Werner's evidence was isomer counting, and it is still the best way to learn the geometry.

**Structural isomers** differ in which atoms are bonded:

- **Ionization**: [Co(NH<sub>3</sub>)<sub>5</sub>Br]SO<sub>4</sub> against [Co(NH<sub>3</sub>)<sub>5</sub>SO<sub>4</sub>]Br. Adding BaCl<sub>2</sub> or AgNO<sub>3</sub> tells them apart instantly.
- **Hydrate**: CrCl<sub>3</sub>·6H<sub>2</sub>O exists as violet [Cr(H<sub>2</sub>O)<sub>6</sub>]Cl<sub>3</sub>, green [Cr(H<sub>2</sub>O)<sub>5</sub>Cl]Cl<sub>2</sub>·H<sub>2</sub>O and dark green [Cr(H<sub>2</sub>O)<sub>4</sub>Cl<sub>2</sub>]Cl·2H<sub>2</sub>O.
- **Linkage**: the ambidentate case, [Co(NH<sub>3</sub>)<sub>5</sub>(NO<sub>2</sub>)]<sup>2+</sup> (yellow, N-bound) against [Co(NH<sub>3</sub>)<sub>5</sub>(ONO)]<sup>2+</sup> (red, O-bound).
- **Coordination**: [Co(NH<sub>3</sub>)<sub>6</sub>][Cr(CN)<sub>6</sub>] against [Cr(NH<sub>3</sub>)<sub>6</sub>][Co(CN)<sub>6</sub>].

**Stereoisomers** have the same bonds in a different arrangement:
''') + fig(fig_iso(), 'The four standard stereochemical labels: cis, trans, fac and mer.') + md('''
- **cis–trans** for MA<sub>2</sub>B<sub>2</sub> square planar and MA<sub>4</sub>B<sub>2</sub> octahedral. Cisplatin, *cis*-[PtCl<sub>2</sub>(NH<sub>3</sub>)<sub>2</sub>], binds adjacent guanines in DNA and is a front-line anticancer drug; the trans isomer cannot and is inactive.
- **fac–mer** for MA<sub>3</sub>B<sub>3</sub> octahedral: three ligands on one face, or round a meridian.
- **optical** isomerism when the complex has no improper axis. The classic case is [M(L–L)<sub>3</sub>] with three chelate rings, labelled **Δ** and **Λ** for the two propeller senses. *cis*-[CoCl<sub>2</sub>(en)<sub>2</sub>]<sup>+</sup> is also chiral while the trans isomer is not.
''') + fig(fig_chiral(), 'Δ and Λ. There is no mirror plane and no S_{n} axis at all, so the point group is D_{3}.') + md('''
Note that **tetrahedral MA<sub>2</sub>B<sub>2</sub> has no isomers**: all four vertices of a tetrahedron are adjacent. That observation is what let Werner distinguish an octahedron from a trigonal prism and a hexagon: only the octahedron predicts exactly two isomers of MA<sub>4</sub>B<sub>2</sub> and exactly two of MA<sub>3</sub>B<sub>3</sub>, which is what he found.

## 3. Stability

Complex formation in water is a **substitution**, since the metal already carries aqua ligands. Each step has its own constant:

M + L ⇌ ML, K<sub>1</sub>;  ML + L ⇌ ML<sub>2</sub>, K<sub>2</sub>;  …

and the **overall constant** is β<sub>n</sub> = K<sub>1</sub>K<sub>2</sub>…K<sub>n</sub>, so log β<sub>n</sub> = Σ log K<sub>i</sub>. The stepwise constants normally fall (fewer sites available, more charge repulsion, more crowding), and a sudden break in the sequence usually signals a change of geometry.
''') + fig(fig_chelate(), 'Three pairs with identical donor atoms. The chelate always wins.') + md('''
### The chelate effect

A chelating ligand gives a far more stable complex than the same number of equivalent monodentate donors. The cause is mostly **entropy**:

[Ni(H<sub>2</sub>O)<sub>6</sub>]<sup>2+</sup> + 3 en → [Ni(en)<sub>3</sub>]<sup>2+</sup> + 6 H<sub>2</sub>O

turns four particles into seven, while the ammonia reaction turns seven into seven. A positive ΔS of about 100 J K<sup>−1</sup> mol<sup>−1</sup> is worth roughly 30 kJ/mol at room temperature, and that is most of the ten orders of magnitude in the nickel pair. Five- and six-membered chelate rings are best; smaller rings strain and larger ones are entropically disfavoured. The **macrocyclic effect** goes further still: a pre-organized ring such as a porphyrin or a crown ether pays no conformational entropy to close, which is why haem and vitamin B<sub>12</sub> hold their metals so tightly.

Beyond the chelate effect, stability follows the **Irving–Williams series** for high-spin divalent first-row ions,

Mn<sup>2+</sup> < Fe<sup>2+</sup> < Co<sup>2+</sup> < Ni<sup>2+</sup> < Cu<sup>2+</sup> > Zn<sup>2+</sup>

which is almost independent of the ligand: the rise follows the falling ionic radius and the growing ligand field stabilization, and the peak at copper is the Jahn–Teller distortion of Chapter 8. HSAB applies too, so hard Fe<sup>3+</sup> prefers O donors and soft Pt<sup>2+</sup> prefers P and S donors.

## 4. Reactions

**Substitution** at an octahedral centre is usually **dissociative**: the rate depends on how easily a ligand leaves, so it is largely independent of the incoming group. Complexes are called **labile** if they exchange ligands in seconds and **inert** if they take hours; the distinction is kinetic and has nothing to do with thermodynamic stability. [Co(NH<sub>3</sub>)<sub>6</sub>]<sup>3+</sup> is thermodynamically unstable in acid yet survives for days, while [Ni(H<sub>2</sub>O)<sub>6</sub>]<sup>2+</sup> exchanges its water tens of thousands of times a second. Inert centres are the d<sup>3</sup> and low-spin d<sup>6</sup> ions (Cr<sup>3+</sup>, Co<sup>3+</sup>, Rh<sup>3+</sup>, Pt<sup>4+</sup>) with the largest ligand field stabilization.

**Square planar** substitution, by contrast, is **associative** through a five-coordinate intermediate, and it shows the **trans effect**: a ligand directs the incoming group to the position *trans* to itself, in the order

CN<sup>−</sup> ≈ CO ≈ C<sub>2</sub>H<sub>4</sub> > PR<sub>3</sub> > NO<sub>2</sub><sup>−</sup> > I<sup>−</sup> > Br<sup>−</sup> > Cl<sup>−</sup> > NH<sub>3</sub> > OH<sup>−</sup> > H<sub>2</sub>O
''') + fig(fig_trans(), 'The trans effect is a synthetic tool, not a curiosity: it chooses which isomer you get.') + md('''
Two causes are at work: σ donors weaken the bond trans to themselves (a ground-state effect), and π acceptors stabilize the trigonal bipyramidal transition state (a kinetic effect).

## 5. Organometallics and the 18-electron rule

When a ligand bonds through carbon the compound is **organometallic**, and a different counting rule takes over. The **18-electron rule** says a stable complex fills the nine valence orbitals (one s, three p, five d). Count by the neutral method: the metal contributes its group number, each 2-electron donor (CO, PR<sub>3</sub>, NH<sub>3</sub>) gives 2, H and halide give 1, η<sup>5</sup>-C<sub>5</sub>H<sub>5</sub> gives 5, η<sup>6</sup>-C<sub>6</sub>H<sub>6</sub> gives 6, a metal–metal bond gives 1, and a negative charge adds 1.

So Cr(CO)<sub>6</sub> is 6 + 12 = 18, Fe(CO)<sub>5</sub> is 8 + 10 = 18, Ni(CO)<sub>4</sub> is 10 + 8 = 18 and ferrocene is 8 + 5 + 5 = 18. The famous exception is **square planar d<sup>8</sup>**, where 16 electrons is the stable count because the fourth p orbital points at nothing: Wilkinson's catalyst and Vaska's complex are 16-electron compounds, and the empty site is exactly what makes them catalysts.
''') + ex('Name and count', 'Give the systematic name, oxidation state and d count for K_{3}[Fe(C_{2}O_{4})_{3}].',
    'Oxalate is 2−, so three of them carry 6−; with three K^{+} outside, the complex ion is 3− and iron must be **+3**. Iron is in group 8, so the d count is 8 − 3 = **d^{5}**. The name is **potassium tris(oxalato)ferrate(III)**: "tris" because oxalato already has a prefix-like name, "-ate" because the complex is an anion, and the coordination number is 6 because each oxalate is bidentate.') + ex('Predict the product', 'What happens when [Pt(NH_{3})_{4}]^{2+} is treated with two equivalents of chloride?',
    'The first chloride substitutes anywhere. For the second, the trans effect decides: chloride has a larger trans effect than ammonia, so the second chloride enters **trans** to the first, giving **trans-[PtCl_{2}(NH_{3})_{2}]**. Starting instead from [PtCl_{4}]^{2−} and adding ammonia gives the cis isomer, which is how cisplatin is made.') + md('''
## 6. Common mistakes

- Confusing coordination number with the number of ligands. [Co(en)<sub>3</sub>]<sup>3+</sup> has three ligands and a coordination number of six.
- Forgetting to subtract the ligand charges before reading off the d count.
- Naming the metal before the ligands, or alphabetizing by the multiplying prefix rather than by the ligand name.
- Assuming a tetrahedral MA<sub>2</sub>B<sub>2</sub> complex has cis and trans forms.
- Mixing up labile and unstable. They are kinetic and thermodynamic words for different things.
- Applying the 18-electron rule to square planar d<sup>8</sup> complexes, which stop at 16.

## 7. Check yourself

- Name [Cr(H<sub>2</sub>O)<sub>4</sub>Cl<sub>2</sub>]Cl and give the oxidation state and d count.
- How many isomers does [CoCl<sub>2</sub>(en)<sub>2</sub>]<sup>+</sup> have, and which are chiral?
- Why is log β for [Ni(en)<sub>3</sub>]<sup>2+</sup> nearly ten units above that for [Ni(NH<sub>3</sub>)<sub>6</sub>]<sup>2+</sup>?
- Count the electrons in (η<sup>5</sup>-C<sub>5</sub>H<sub>5</sub>)Mn(CO)<sub>3</sub>.
- Which isomer of [PtCl<sub>2</sub>(NH<sub>3</sub>)<sub>2</sub>] forms from [PtCl<sub>4</sub>]<sup>2−</sup> and ammonia, and why?

## Summary

A coordination compound is a Lewis acid–base assembly in which the coordination number counts donor atoms and the d count is the group number minus the oxidation state. Ligands are classified by denticity, ambidentate character and hapticity, and the nomenclature rules put ligands first, alphabetically, with -o for anions and -ate for anionic complexes. Isomerism splits into structural (ionization, hydrate, linkage, coordination) and stereochemical (cis–trans, fac–mer, Δ–Λ), and isomer counting is what proved the octahedral geometry. Stability is measured by stepwise K and overall β, enhanced enormously by the entropy-driven chelate and macrocyclic effects, and ordered by the Irving–Williams series. Octahedral substitution is usually dissociative and square planar substitution associative with a trans effect that controls which isomer forms, while organometallic stability is governed by the 18-electron rule, with 16 for square planar d<sup>8</sup>.
''')

CARDS = [('Coordination number', 'The number of donor atoms bonded to the metal, not the number of ligands.'),
         ('d count', 'Group number − oxidation state.'),
         ('Denticity', 'Donor atoms per ligand: en 2, oxalate 2, EDTA^{4−} 6.'),
         ('Ambidentate', 'Two possible donor atoms: NO_{2}^{−} (N or O), SCN^{−} (S or N).'),
         ('Hapticity η^{n}', 'The number of contiguous atoms a π ligand uses: η^{5}-C_{5}H_{5}.'),
         ('Naming order', 'Ligands alphabetically, then metal; oxidation state in Roman numerals.'),
         ('bis, tris, tetrakis', 'Used when the ligand name already contains a numeral prefix.'),
         ('Anionic complex', 'The metal takes -ate: ferrate, cuprate, argentate, plumbate.'),
         ('Ionization isomers', '[Co(NH_{3})_{5}Br]SO_{4} and [Co(NH_{3})_{5}SO_{4}]Br.'),
         ('Hydrate isomers', 'The three colours of CrCl_{3}·6H_{2}O.'),
         ('Linkage isomers', 'Nitrito-κN (yellow) against nitrito-κO (red).'),
         ('Coordination isomers', 'Ligand sets exchanged between two complex ions.'),
         ('cis and trans', 'MA_{2}B_{2} square planar and MA_{4}B_{2} octahedral: two isomers.'),
         ('fac and mer', 'MA_{3}B_{3} octahedral: one face or one meridian.'),
         ('Δ and Λ', 'The two propeller senses of a tris-chelate; D_{3} and chiral.'),
         ('Tetrahedral MA_{2}B_{2}', 'No geometric isomers: all vertices are adjacent.'),
         ('Stepwise and overall constants', 'β_{n} = K_{1}K_{2}…K_{n}; log β_{n} = Σ log K_{i}.'),
         ('Chelate effect', 'Chelates are far more stable, mostly because ΔS is positive.'),
         ('Best ring size', 'Five- and six-membered chelate rings.'),
         ('Macrocyclic effect', 'A pre-organized ring (porphyrin, crown ether) binds even more tightly.'),
         ('Irving–Williams series', 'Mn^{2+} < Fe^{2+} < Co^{2+} < Ni^{2+} < Cu^{2+} > Zn^{2+}.'),
         ('Labile vs inert', 'Kinetic terms. d^{3} and low-spin d^{6} centres are inert.'),
         ('Octahedral substitution', 'Usually dissociative: the leaving group controls the rate.'),
         ('Square planar substitution', 'Associative, through a five-coordinate intermediate.'),
         ('Trans effect order', 'CN^{−} ≈ CO ≈ C_{2}H_{4} > PR_{3} > NO_{2}^{−} > I^{−} > Br^{−} > Cl^{−} > NH_{3} > OH^{−} > H_{2}O.'),
         ('18-electron rule', 'Nine valence orbitals filled: Cr(CO)_{6}, Fe(CO)_{5}, Ni(CO)_{4}, ferrocene.'),
         ('16-electron exception', 'Square planar d^{8}: Wilkinson’s and Vaska’s complexes.'),
         ('Cisplatin', 'cis-[PtCl_{2}(NH_{3})_{2}]; the trans isomer is inactive.')]

CONCEPT = [
    ('What is the coordination number of [Co(en)_{3}]^{3+}?', 'Six',
     ['Three', 'Four', 'Twelve'],
     'Ethylenediamine is bidentate, so three ligands supply six donor nitrogens. The coordination number counts donor atoms, not ligands.'),
    ('Why is [Ni(en)_{3}]^{2+} far more stable than [Ni(NH_{3})_{6}]^{2+}?',
     'The chelate reaction releases more particles than it consumes, so ΔS is strongly positive',
     ['Ethylenediamine is a much stronger base than ammonia', 'Nickel prefers nitrogen donors from en only',
      'The en complex has a larger ligand field splitting'],
     'Both have six nitrogen donors and nearly the same ΔH. Replacing six water molecules with three en molecules turns four particles into seven, worth about 30 kJ/mol at room temperature.'),
    ('How many geometric isomers does tetrahedral [MA_{2}B_{2}] have?', 'One: there are no cis and trans forms',
     ['Two: cis and trans', 'Three', 'Four'],
     'Every vertex of a tetrahedron is adjacent to every other, so no two arrangements differ. Werner used exactly this to rule out alternatives to the octahedron.'),
    ('What does it mean to call [Co(NH_{3})_{6}]^{3+} inert?',
     'It exchanges its ligands slowly, whatever its thermodynamic stability',
     ['It is thermodynamically very stable', 'It does not react with anything',
      'It has no unpaired electrons'],
     'Inert and labile are kinetic words. [Co(NH_{3})_{6}]^{3+} is thermodynamically unstable in acid but takes days to decompose, because low-spin d^{6} has the largest ligand field stabilization.'),
    ('Which isomer of [PtCl_{2}(NH_{3})_{2}] is the anticancer drug?', 'The cis isomer',
     ['The trans isomer', 'Both are equally active', 'Neither: the active drug is the tetrachloride'],
     'Cisplatin forms a 1,2-intrastrand crosslink between adjacent guanines, which the trans isomer is geometrically unable to do.'),
    ('In the trans effect series, which ligand directs most strongly?', 'CN^{−}',
     ['Cl^{−}', 'NH_{3}', 'H_{2}O'],
     'The order is CN^{−} ≈ CO ≈ C_{2}H_{4} > PR_{3} > NO_{2}^{−} > I^{−} > Br^{−} > Cl^{−} > NH_{3} > OH^{−} > H_{2}O. Strong π acceptors and strong σ donors head the list.'),
    ('How many valence electrons does ferrocene have?', '18',
     ['16', '20', '12'],
     'Fe(0) contributes 8 and each η^{5}-cyclopentadienyl ring 5, giving 18. That closed shell is why ferrocene is so unusually stable and air-tolerant.'),
    ('Why do square planar d^{8} complexes stop at 16 electrons?',
     'The p orbital perpendicular to the plane points at no ligand and stays too high to fill',
     ['They have only eight valence orbitals', 'The 18-electron rule applies only to first-row metals',
      'Two of the d orbitals are non-bonding'],
     'Wilkinson’s catalyst RhCl(PPh_{3})_{3} and Vaska’s complex are 16-electron species, and that vacancy is exactly the site a substrate binds.'),
    ('What is the oxidation state and d count of platinum in [PtCl_{6}]^{2−}?', 'Pt(IV), d^{6}',
     ['Pt(II), d^{8}', 'Pt(VI), d^{4}', 'Pt(0), d^{10}'],
     'Six chlorides carry 6−, so platinum is +4; platinum is in group 10, so d = 10 − 4 = 6.'),
    ('What distinguishes ionization isomers experimentally?',
     'They give different precipitates, because different ions are free in solution',
     ['They have different colours only', 'They have different melting points only',
      'They cannot be distinguished without X-ray diffraction'],
     '[Co(NH_{3})_{5}Br]SO_{4} gives a precipitate with BaCl_{2} (free sulfate) while [Co(NH_{3})_{5}SO_{4}]Br gives one with AgNO_{3} (free bromide).'),
    ('Why does the Irving–Williams series peak at copper?',
     'Cu^{2+} gains extra stabilization from the Jahn–Teller distortion of its d^{9} configuration',
     ['Copper has the largest ionic radius', 'Copper(II) is the only ion with unpaired electrons',
      'Copper forms only tetrahedral complexes'],
     'Across Mn^{2+} to Cu^{2+} the radius falls and the ligand field stabilization grows; copper adds the Jahn–Teller term. Zn^{2+} is d^{10} with no ligand field stabilization at all, so it drops back.'),
    ('Which ligand is ambidentate?', 'SCN^{−}',
     ['NH_{3}', 'en', 'EDTA^{4−}'],
     'Thiocyanate can bind through sulfur or through nitrogen, giving linkage isomers. Hard metals take the N end, soft metals the S end.'),
]

def bank(B, n):
    def g_name(r):
        f, m, ox, d, cn, geo, name = r.choice(CX)
        if r.random() < .5:
            w = [x[6] for x in CX if x[6] != name]; r.shuffle(w)
            return mc('What is the systematic name of %s?' % f, name, w[:3],
                      'Ligands first and alphabetically, then the metal with its oxidation state in Roman numerals (and -ate if the complex is an anion): %s.' % name)
        w = [x[0] for x in CX if x[0] != f]; r.shuffle(w)
        return mc('Which formula matches %s?' % name, f, w[:3],
                  '%s is %s: %s(%s) with coordination number %d.' % (name, f, MNAME.get(m, m), 'I' * ox if ox <= 3 else str(ox), cn))
    t = B.add('ic7_name', n, 'Naming coordination compounds', g_name, 40); t['rush'] = True

    def g_ox(r):
        f, m, ox, d, cn, geo, name = r.choice(CX)
        if r.random() < .5:
            return fill('What is the oxidation state of the metal in %s?' % f, [ox, '+%d' % ox],
                        'Remove the ligands with their own charges; the remainder is the metal’s oxidation state, +%d.' % ox, u='a number', tol=1e-9)
        return fill('How many d electrons does the metal in %s have?' % f, [d],
                    '%s is in group %d and is in oxidation state +%d, so the d count is %d − %d = d^{%d}.'
                    % (m, GROUP.get(m, 0), ox, GROUP.get(m, 0), ox, d), u='d electrons', tol=1e-9)
    t = B.add('ic7_dcount', n, 'Oxidation state and d count', g_ox, 40); t['rush'] = True

    def g_cn(r):
        f, m, ox, d, cn, geo, name = r.choice(CX)
        if r.random() < .5:
            return fill('What is the coordination number of the metal in %s?' % f, [cn],
                        'Count donor atoms, not ligands: %s is %s with a coordination number of %d.' % (f, geo, cn), u='donor atoms', tol=1e-9)
        w = [x for x in ['octahedral', 'tetrahedral', 'square planar', 'linear', 'trigonal bipyramidal'] if x != geo]; r.shuffle(w)
        return mc('What geometry does %s adopt?' % f, geo, w[:3],
                  '%s has a coordination number of %d. %s' % (f, cn, 'Four-coordinate d^{8} metals are square planar; most other four-coordinate complexes are tetrahedral.' if cn == 4 else 'Six-coordinate complexes are almost always octahedral.'))
    B.add('ic7_cn', n, 'Coordination number and geometry', g_cn, 30)

    def g_lig(r):
        f, ch, den, nm, fs = r.choice(LIGANDS)
        which = r.choice(['name', 'denticity', 'charge'])
        if which == 'name':
            w = [x[3] for x in LIGANDS if x[3] != nm]; r.shuffle(w)
            return mc('What name does the ligand %s take in a complex?' % f, nm, w[:3],
                      'Anionic ligands end in -o (chlorido, cyanido, oxalato); neutral ones keep their names, except aqua, ammine, carbonyl and nitrosyl. %s is %s.' % (f, nm))
        if which == 'denticity':
            return fill('How many donor atoms does one %s ligand use?' % f, [den],
                        '%s is %s, so it supplies %d donor atom%s.' % (f, 'monodentate' if den == 1 else ('bidentate' if den == 2 else 'hexadentate'), den, '' if den == 1 else 's'),
                        u='donor atoms', tol=1e-9)
        return fill('What charge does the ligand %s carry?' % f, [ch, '%+d' % ch if ch else '0'],
                    'You need the ligand charges to get the metal’s oxidation state: %s is %s.' % (f, 'neutral' if ch == 0 else '%+d' % ch),
                    u='a signed number', tol=1e-9)
    B.add('ic7_ligands', n, 'Ligands, names and denticity', g_lig, 30)

    def g_iso(r):
        pair, kind, e = r.choice(ISOM)
        w = [x for x in ISOTYPES if x != kind]; r.shuffle(w)
        return mc('What kind of isomerism relates %s?' % pair, kind, w[:3], e)
    B.add('ic7_isomer', n, 'Types of isomerism', g_iso, 18)

    def g_count(r):
        desc, k, e = r.choice(GEOCOUNT)
        return fill('How many geometric isomers does a %s complex have?' % desc, [k],
                    '%s' % e, u='isomers', tol=1e-9)
    B.add('ic7_isocount', n, 'Counting isomers', g_count, 10)

    def g_beta(r):
        a, la, b, lb, note = r.choice(BETA)
        if r.random() < .5:
            return mc('Which is more stable, %s (log β = %.1f) or %s (log β = %.1f)?' % (a, la, b, lb),
                      b if lb > la else a, [a if lb > la else b, 'they are equally stable', 'neither forms in water'],
                      'The chelate complex wins: %s. The difference is mostly entropic.' % note)
        d = abs(lb - la)
        return fill('%s has log β = %.1f and %s has log β = %.1f. By what factor is the chelate more stable?' % (a, la, b, lb),
                    ['10^{%.1f}' % d, round(10 ** d, 0), '%.1f' % d],
                    'Δlog β = %.1f, so the chelate is 10^{%.1f} ≈ %.0e times more stable. (Answer %.1f if you are quoting the log difference.)'
                    % (d, d, 10 ** d, d), u='Δlog β or the factor', tol=max(0.05, 10 ** d * 0.02))
    B.add('ic7_beta', n, 'Stability constants and the chelate effect', g_beta, 8)

    def g_18(r):
        f, k, e = r.choice(EC18)
        return fill('How many valence electrons does %s have?' % f, [k],
                    '%s Total: %d. %s' % (e, k, 'Sixteen is the stable count for square planar d^{8}.' if k == 16 else ''),
                    u='electrons', tol=1e-9)
    B.add('ic7_18e', n, 'Electron counting', g_18, 16, lv=2)

    TRANS = ['CN^{−}', 'CO', 'C_{2}H_{4}', 'PR_{3}', 'NO_{2}^{−}', 'I^{−}', 'Br^{−}', 'Cl^{−}', 'NH_{3}', 'OH^{−}', 'H_{2}O']
    def g_trans(r):
        a, b = r.sample(TRANS, 2)
        ia, ib = TRANS.index(a), TRANS.index(b)
        right = a if ia < ib else b
        return mc('Which ligand has the larger trans effect, %s or %s?' % (a, b), right,
                  [b if right == a else a, 'they are the same', 'neither shows a trans effect'],
                  'The order is CN^{−} ≈ CO ≈ C_{2}H_{4} > PR_{3} > NO_{2}^{−} > I^{−} > Br^{−} > Cl^{−} > NH_{3} > OH^{−} > H_{2}O, so %s directs more strongly.' % right)
    B.add('ic7_trans', n, 'The trans effect', g_trans, 24)

    LAB = [('[Cr(H_{2}O)_{6}]^{3+}', 'inert', 'd^{3}: the maximum ligand field stabilization for an octahedral high-spin ion.'),
           ('[Co(NH_{3})_{6}]^{3+}', 'inert', 'Low-spin d^{6}, the other classic inert configuration.'),
           ('[Ni(H_{2}O)_{6}]^{2+}', 'labile', 'd^{8} exchanges water about 3 × 10^{4} times a second.'),
           ('[Cu(H_{2}O)_{6}]^{2+}', 'labile', 'The Jahn–Teller elongated axial waters exchange almost at the diffusion limit.'),
           ('[Rh(NH_{3})_{6}]^{3+}', 'inert', 'Low-spin d^{6} of a second-row metal: even more inert than cobalt.'),
           ('[Mn(H_{2}O)_{6}]^{2+}', 'labile', 'High-spin d^{5} has zero ligand field stabilization.'),
           ('[Zn(H_{2}O)_{6}]^{2+}', 'labile', 'd^{10} has no ligand field stabilization either.'),
           ('[Pt(NH_{3})_{4}]^{2+}', 'inert', 'Square planar d^{8} of a third-row metal; its slow substitution is what makes cisplatin work.'),
           ('[Fe(H_{2}O)_{6}]^{3+}', 'labile', 'High-spin d^{5}, so it exchanges fast despite the high charge.'),
           ('[V(H_{2}O)_{6}]^{2+}', 'inert', 'd^{3}, like chromium(III).')]
    def g_lab(r):
        f, k, e = r.choice(LAB)
        return mc('Is %s kinetically labile or inert?' % f, k, ['inert' if k == 'labile' else 'labile',
                  'it depends only on the charge', 'neither term applies to aqua ions'],
                  '%s Labile and inert are kinetic labels, quite separate from thermodynamic stability.' % e)
    B.add('ic7_labile', n, 'Labile and inert complexes', g_lab, 10)

    def g_con(r):
        q, a, w, e = r.choice(CONCEPT)
        return mc(q, a, w, e)
    B.add('ic7_concept', n, 'Coordination chemistry concepts', g_con, len(CONCEPT))

RANK = []
_r = random.Random('ic7')
for items, e in [(['[Cu(en)_{2}]^{2+}', '[Cu(NH_{3})_{4}]^{2+}', '[Ni(NH_{3})_{6}]^{2+}', '[Cd(NH_{3})_{4}]^{2+}'],
                  'log β 20.0 > 13.0 > 8.6 > 7.1: chelates beat monodentate ligands and the Irving–Williams series puts copper on top.'),
                 (['Cu^{2+}', 'Ni^{2+}', 'Co^{2+}', 'Mn^{2+}'], 'The Irving–Williams series: Mn^{2+} < Fe^{2+} < Co^{2+} < Ni^{2+} < Cu^{2+}.')]:
    for _ in range(2): RANK.append(rank('misc', 'Order by complex stability, most stable first.', items, e, _r))
for items, e in [(['CN^{−}', 'PR_{3}', 'Cl^{−}', 'H_{2}O'], 'The trans effect order: CN^{−} > PR_{3} > Cl^{−} > H_{2}O.'),
                 (['CO', 'NO_{2}^{−}', 'Br^{−}', 'NH_{3}'], 'CO ≈ CN^{−} head the series, then NO_{2}^{−}, then the halides, then the N donors.')]:
    for _ in range(2): RANK.append(rank('misc', 'Order by trans effect, strongest first.', items, e, _r))
RANK.append(rank('misc', 'Order these ligands by denticity, highest first.',
                 ['EDTA^{4−}', 'ox^{2−}', 'en', 'NH_{3}'], 'Six, two, two and one; EDTA wraps an entire octahedron.', _r))
RANK.append(rank('misc', 'Order by rate of water exchange, fastest first.',
                 ['[Cu(H_{2}O)_{6}]^{2+}', '[Mn(H_{2}O)_{6}]^{2+}', '[Ni(H_{2}O)_{6}]^{2+}', '[Cr(H_{2}O)_{6}]^{3+}'],
                 'About 10^{9}, 10^{7}, 10^{4} and 10^{−6} exchanges per second: d^{3} chromium(III) is the classic inert ion.', _r))
RANK.append(rank('misc', 'Order these complexes by the metal’s d count, highest first.',
                 ['[Zn(NH_{3})_{4}]^{2+}', '[Ni(H_{2}O)_{6}]^{2+}', '[Fe(CN)_{6}]^{3−}', '[Cr(H_{2}O)_{6}]^{3+}'],
                 'd^{10}, d^{8}, d^{5} and d^{3}: group number minus oxidation state each time.', _r))

DRILLS = {'dcount': [drill(f, [d], 'Group %d metal in oxidation state +%d, so d = %d − %d.' % (GROUP.get(m, 0), ox, GROUP.get(m, 0), ox))
                     for f, m, ox, d, cn, geo, name in CX] +
                    [drill('[%s(H_{2}O)_{6}]^{%d+}' % (m, ox), [d], '%s is in group %d; %d − %d = %d.' % (m, GROUP.get(m, 0), GROUP.get(m, 0), ox, d))
                     for m, ox, d in DIONS[:14]]}
