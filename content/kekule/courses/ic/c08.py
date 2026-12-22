import math, random
from common import md, fig, ex, table, txt, ln, svg, arrow, circ, rect, Plot, bars, mc, fill, multi, match, num_choices, rank, drill, COL
from icfig import orb, level, dsplit, barycentre, octa, tetra, square
from data_ic import DIONS, GROUP, MNAME, LIGANDS

CH = dict(n=8, short='Ligand Field', title='Crystal Field and Ligand Field Theory', color='#fb7185')

# ---------- crystal field engine ----------
def oct_fill(d, low):
    """returns (t2g, eg, unpaired, CFSE in Δo, extra pairs beyond the free ion)"""
    if low:
        t = min(d, 6); e = d - t
    else:
        t = e = 0
        for i in range(d):
            if i < 3: t += 1
            elif i < 5: e += 1
            elif i < 8: t += 1
            else: e += 1
    up = (t if t <= 3 else 6 - t) + (e if e <= 2 else 4 - e)
    cfse = -0.4 * t + 0.6 * e
    pairs = (max(0, t - 3) + max(0, e - 2))
    free = max(0, d - 5)
    return t, e, up, cfse, pairs - free

def tet_fill(d):
    """tetrahedral: e (2 orbitals) below t2 (3); always high spin"""
    e = t = 0
    for i in range(d):
        if i < 2: e += 1
        elif i < 5: t += 1
        elif i < 7: e += 1
        else: t += 1
    up = (e if e <= 2 else 4 - e) + (t if t <= 3 else 6 - t)
    return e, t, up, -0.6 * e + 0.4 * t

def mu(nu): return math.sqrt(nu * (nu + 2))

def cstr(c):
    return ('%+.1f' % c).replace('.0', '') + 'Δ_{o}' if c else '0'

SPECTRO = ['I^{−}', 'Br^{−}', 'S^{2−}', 'SCN^{−} (S-bound)', 'Cl^{−}', 'NO_{3}^{−}', 'F^{−}', 'OH^{−}', 'ox^{2−}', 'H_{2}O',
           'NCS^{−} (N-bound)', 'CH_{3}CN', 'py', 'NH_{3}', 'en', 'bpy', 'phen', 'NO_{2}^{−}', 'PPh_{3}', 'CN^{−}', 'CO']

DELTA = [('[CrCl_{6}]^{3−}', 13600), ('[CrF_{6}]^{3−}', 15000), ('[Cr(H_{2}O)_{6}]^{3+}', 17400),
         ('[Cr(NH_{3})_{6}]^{3+}', 21500), ('[Cr(CN)_{6}]^{3−}', 26600),
         ('[Co(H_{2}O)_{6}]^{2+}', 9300), ('[Co(H_{2}O)_{6}]^{3+}', 18200), ('[Co(NH_{3})_{6}]^{3+}', 22900),
         ('[Co(CN)_{6}]^{3−}', 34800), ('[Ni(H_{2}O)_{6}]^{2+}', 8500), ('[Ni(NH_{3})_{6}]^{2+}', 10800),
         ('[Ni(en)_{3}]^{2+}', 11500), ('[Fe(H_{2}O)_{6}]^{2+}', 10400), ('[Fe(CN)_{6}]^{4−}', 32200),
         ('[Rh(NH_{3})_{6}]^{3+}', 34000), ('[Ir(NH_{3})_{6}]^{3+}', 41000), ('[Mn(H_{2}O)_{6}]^{2+}', 7800)]

JT = [(1, False, 'weak', 't_{2g}^{1}: the hole is in the t_{2g} set, which points between the ligands'),
      (2, False, 'weak', 't_{2g}^{2}'),
      (3, False, 'none', 't_{2g}^{3} is a filled sub-shell, so there is no degeneracy to remove'),
      (4, False, 'strong', 'high-spin d^{4}: t_{2g}^{3}e_{g}^{1}, with one electron in the e_{g} pair that points at the ligands'),
      (4, True, 'weak', 'low-spin d^{4}: t_{2g}^{4}'),
      (5, False, 'none', 'high-spin d^{5} is a half-filled shell, perfectly symmetric'),
      (5, True, 'weak', 'low-spin d^{5}: t_{2g}^{5}'),
      (6, False, 'weak', 'high-spin d^{6}: t_{2g}^{4}e_{g}^{2}'),
      (6, True, 'none', 'low-spin d^{6}: t_{2g}^{6}, the most symmetric arrangement of all'),
      (7, False, 'weak', 'high-spin d^{7}: t_{2g}^{5}e_{g}^{2}'),
      (7, True, 'strong', 'low-spin d^{7}: t_{2g}^{6}e_{g}^{1}'),
      (8, False, 'none', 'd^{8}: t_{2g}^{6}e_{g}^{2}, both sets evenly occupied'),
      (9, False, 'strong', 'd^{9}: t_{2g}^{6}e_{g}^{3}, the classic Cu^{2+} elongation'),
      (10, False, 'none', 'd^{10} is a full shell')]

PI = [('CO', 'π acceptor', 'large', 'Empty π* orbitals accept from the metal t_{2g}, pushing t_{2g} down and Δ_{o} up.'),
      ('CN^{−}', 'π acceptor', 'large', 'A strong σ donor and a π acceptor: the top of the spectrochemical series.'),
      ('PPh_{3}', 'π acceptor', 'large', 'Phosphines accept into P–C σ* orbitals.'),
      ('bpy', 'π acceptor', 'large', 'The aromatic π* system accepts from the metal.'),
      ('NH_{3}', 'σ donor only', 'medium', 'No π orbitals of the right symmetry, so Δ_{o} comes from the σ interaction alone.'),
      ('en', 'σ donor only', 'medium', 'Like ammonia, with a small chelate bonus.'),
      ('H_{2}O', 'weak π donor', 'medium', 'The oxygen lone pairs donate weakly into t_{2g}, raising it and lowering Δ_{o}.'),
      ('F^{−}', 'π donor', 'small', 'Filled p orbitals push the metal t_{2g} up, so Δ_{o} is small.'),
      ('Cl^{−}', 'π donor', 'small', 'A stronger π donor than fluoride, and lower still in the series.'),
      ('Br^{−}', 'π donor', 'small', 'Weaker σ donor and good π donor: very low Δ_{o}.'),
      ('I^{−}', 'π donor', 'small', 'The bottom of the spectrochemical series.'),
      ('OH^{−}', 'π donor', 'small', 'Two filled lone pairs available for π donation.')]

# ---------- figures ----------
def fig_oct():
    s = txt(20, 22, 'The octahedral crystal field', 'ti', 'start')
    s += octa(110, 130, 48)
    s += txt(110, 206, 'six ligands on the axes', 'sm')
    s += barycentre(380, 140, 200)
    s += orb(340, 96, 0, '', 34) + orb(420, 96, 0, 'e_{g}', 34, None, 'right')
    s += orb(320, 192, 0, '', 34) + orb(380, 192, 0, '', 34) + orb(440, 192, 0, 't_{2g}', 34, None, 'right')
    s += arrow(276, 96, 276, 192, 'b2', '#fb7185', 6) + arrow(276, 192, 276, 96, 'b2', '#fb7185', 6)
    s += txt(262, 148, 'Δ_{o}', 'sm', 'end')
    s += txt(560, 100, '+0.6Δ_{o}', 'sm') + txt(560, 196, '−0.4Δ_{o}', 'sm')
    s += txt(560, 118, '(d_{z²}, d_{x²−y²})', 'sm') + txt(560, 214, '(d_{xy}, d_{xz}, d_{yz})', 'sm')
    s += txt(330, 246, 'The e_{g} orbitals point straight at the ligands and are pushed up; the t_{2g} orbitals point', 'sm')
    s += txt(330, 264, 'between them and drop. The weighted centre (the barycentre) does not move: 2(+0.6) = 3(+0.4).', 'sm')
    return svg(660, 276, 'Octahedral crystal field splitting', s)

def fig_spin():
    s = txt(20, 22, 'High spin and low spin: the d^{6} case', 'ti', 'start')
    for i, (cx, lab, t, e, note) in enumerate([(170, 'weak field (Δ_{o} < P)', [1, 2, 1], [1, 1], 'high spin: 4 unpaired, [Fe(H_{2}O)_{6}]^{2+}'),
                                               (490, 'strong field (Δ_{o} > P)', [2, 2, 2], [0, 0], 'low spin: 0 unpaired, [Fe(CN)_{6}]^{4−}')]):
        s += txt(cx, 56, lab, 'at')
        for j, k in enumerate(e): s += orb(cx - 40 + j * 80, 92, k, '', 36)
        for j, k in enumerate(t): s += orb(cx - 76 + j * 76, 182, k, '', 36)
        s += txt(cx + 118, 96, 'e_{g}', 'sm') + txt(cx + 118, 186, 't_{2g}', 'sm')
        s += txt(cx, 222, note, 'sm')
    s += ln(330, 50, 330, 200, 'dash', ' style="stroke:#334155;stroke-dasharray:4 4"')
    s += txt(330, 256, 'The competition is between Δ_{o} and the pairing energy P (15,000–20,000 cm^{−1} for a 3d ion).', 'sm')
    s += txt(330, 274, 'Only d^{4} to d^{7} have a choice; d^{1}–d^{3} and d^{8}–d^{10} fill the same way either way.', 'sm')
    return svg(660, 286, 'High spin and low spin', s)

def fig_series():
    items = [('I^{−}', 1), ('Br^{−}', 2), ('Cl^{−}', 3), ('F^{−}', 5), ('OH^{−}', 6), ('ox^{2−}', 7), ('H_{2}O', 8),
             ('NH_{3}', 11), ('en', 12), ('bpy', 13), ('NO_{2}^{−}', 15), ('CN^{−}', 18), ('CO', 20)]
    s = bars(50, 46, 560, 150, items, 22, 'Relative ligand field strength (the spectrochemical series)', '#fb7185', '%.0s')
    s += txt(140, 240, 'π donors: small Δ', 'sm') + txt(340, 240, 'σ only', 'sm') + txt(540, 240, 'π acceptors: large Δ', 'sm')
    s += txt(330, 270, 'The order barely depends on the metal, which is the surprising part: it is set by whether the', 'sm')
    s += txt(330, 288, 'ligand donates into t_{2g} (shrinking Δ) or accepts from it (growing Δ).', 'sm')
    return svg(660, 300, 'The spectrochemical series', s)

def fig_geoms():
    s = txt(20, 22, 'Splitting patterns for the three common geometries', 'ti', 'start')
    s += dsplit(140, 110, [(0, 0, 'e_{g}'), (96, 0, 't_{2g}')], 'octahedral', 240, 'Δ_{o}')
    s += dsplit(360, 110, [(0, 0, 't_{2}'), (60, 0, 'e')], 'tetrahedral', 240, 'Δ_{t} = (4/9)Δ_{o}')
    s += dsplit(540, 110, [(0, 0, 'd_{x²−y²}'), (58, 0, 'd_{xy}'), (92, 0, 'd_{z²}'), (126, 0, 'd_{xz}, d_{yz}')], 'square planar', 200, '')
    s += txt(330, 288, 'A tetrahedron has only four ligands and none of them points at a d orbital, so Δ_{t} is small:', 'sm')
    s += txt(330, 306, 'tetrahedral complexes are always high spin. Square planar, the d^{8} limit of a Jahn–Teller', 'sm')
    s += txt(330, 324, 'elongation, leaves d_{x²−y²} far above everything else, so d^{8} is diamagnetic.', 'sm')
    return svg(660, 336, 'Splitting in octahedral, tetrahedral and square planar fields', s)

def fig_jt():
    s = txt(20, 22, 'The Jahn–Teller effect in d^{9} (Cu^{2+})', 'ti', 'start')
    s += orb(128, 104, 2, '', 40) + orb(212, 104, 1, '', 40)
    s += txt(170, 74, 'e_{g}: degenerate, one hole', 'sm')
    s += orb(124, 200, 2, '', 36) + orb(170, 200, 2, '', 36) + orb(216, 200, 2, '', 36)
    s += txt(170, 230, 't_{2g}', 'sm')
    s += txt(170, 256, 'regular octahedron: unstable', 'sm')
    s += arrow(300, 150, 360, 150, 'b2', '#fb7185', 7) + txt(330, 136, 'elongate z', 'sm')
    s += orb(440, 72, 1, 'd_{x²−y²}', 40, None, 'right') + orb(440, 134, 2, 'd_{z²}', 40, None, 'right')
    s += orb(420, 196, 2, '', 36) + orb(466, 196, 2, '', 36)
    s += orb(443, 230, 2, 'd_{xy}', 36, None, 'right')
    s += txt(450, 256, 'distorted: d_{z²} drops, the hole rises', 'sm')
    s += txt(330, 292, 'A degenerate electronic state in a non-linear molecule always distorts to remove the', 'sm')
    s += txt(330, 310, 'degeneracy. In d^{9} and high-spin d^{4} the hole sits in e_{g}, which points at the ligands, so the', 'sm')
    s += txt(330, 328, 'distortion is large: [Cu(H_{2}O)_{6}]^{2+} has four bonds at 195 pm and two at 238 pm.', 'sm')
    return svg(660, 340, 'Jahn–Teller distortion', s)

def fig_lfmo():
    s = txt(20, 22, 'Where Δ_{o} really comes from: the ligand field MO diagram', 'ti', 'start')
    s += orb(130, 96, 0, '', 24) + orb(160, 96, 0, '', 24) + orb(190, 96, 0, 'metal p (t_{1u})', 24, None, 'right')
    s += orb(130, 150, 0, 'metal s (a_{1g})', 24, None, 'left')
    for j, x in enumerate((110, 140, 170, 200, 230)):
        s += orb(x, 206, 0, '', 22)
    s += txt(170, 232, 'metal d', 'sm')
    s += orb(540, 268, 2, '', 26) + orb(570, 268, 2, '', 26) + orb(600, 268, 2, '', 26)
    s += txt(570, 296, 'six ligand σ SALCs', 'sm') + txt(570, 314, 'a_{1g} + e_{g} + t_{1u}', 'sm')
    for j, x in enumerate((330, 360, 390)):
        s += orb(x, 206, 0, '', 24)
    s += txt(360, 182, 't_{2g} (non-bonding)', 'sm')
    s += orb(345, 140, 0, '', 26) + orb(378, 140, 0, 'e_{g}* (antibonding)', 26, None, 'right')
    s += arrow(300, 140, 300, 206, 'b2', '#fb7185', 6) + arrow(300, 206, 300, 140, 'b2', '#fb7185', 6)
    s += txt(286, 178, 'Δ_{o}', 'sm', 'end')
    s += orb(360, 290, 2, 'bonding set', 26, None, 'right')
    s += txt(360, 318, 'twelve σ electrons', 'sm')
    s += txt(330, 350, 'Δ_{o} is the gap between a non-bonding set and an antibonding set, not an electrostatic', 'sm')
    s += txt(330, 368, 'repulsion. A π-acceptor ligand pulls t_{2g} down and widens the gap; a π donor pushes it up.', 'sm')
    return svg(660, 380, 'Ligand field molecular orbital diagram', s)

def lesson():
    return md('''
Chapter 7 built the complexes; this chapter explains their colour, their magnetism and a long list of structural oddities, all from the way five degenerate d orbitals stop being degenerate when ligands arrive.

## 1. Crystal field theory

Pretend each ligand is a point negative charge. The d orbitals that point **at** those charges are raised in energy, and the ones that point **between** them are lowered. In an octahedron the ligands sit on the axes, so **d<sub>z²</sub> and d<sub>x²−y²</sub>** (the **e<sub>g</sub>** pair) go up while **d<sub>xy</sub>, d<sub>xz</sub> and d<sub>yz</sub>** (the **t<sub>2g</sub>** set) go down.
''') + fig(fig_oct(), 'The splitting is Δ_{o}, and the barycentre is conserved: e_{g} rises by 0.6Δ_{o} and t_{2g} falls by 0.4Δ_{o}.') + md('''
The labels come straight from the O<sub>h</sub> character table of Chapter 6: the d orbitals span e<sub>g</sub> + t<sub>2g</sub>, and that is the whole derivation.

## 2. High spin and low spin

Filling the orbitals is a contest between Δ<sub>o</sub>, which rewards staying low, and the **pairing energy P**, which punishes putting two electrons in one orbital. For a first-row metal P is roughly 15,000–20,000 cm<sup>−1</sup>.

- Δ<sub>o</sub> **< P** (weak field): spread out, maximize unpaired spins. **High spin.**
- Δ<sub>o</sub> **> P** (strong field): fill t<sub>2g</sub> first. **Low spin.**

The choice exists only for **d<sup>4</sup> to d<sup>7</sup>**. For d<sup>1</sup>–d<sup>3</sup> and d<sup>8</sup>–d<sup>10</sup> both pictures give the same configuration.
''') + fig(fig_spin(), '[Fe(H_{2}O)_{6}]^{2+} is pale green and paramagnetic; [Fe(CN)_{6}]^{4−} is yellow and diamagnetic. Same metal, same oxidation state.') + table(['d count', 'High spin (t_{2g}, e_{g})', 'unpaired', 'Low spin', 'unpaired'],
             [['d^{4}', 't_{2g}³e_{g}¹', '4', 't_{2g}⁴', '2'],
              ['d^{5}', 't_{2g}³e_{g}²', '5', 't_{2g}⁵', '1'],
              ['d^{6}', 't_{2g}⁴e_{g}²', '4', 't_{2g}⁶', '0'],
              ['d^{7}', 't_{2g}⁵e_{g}²', '3', 't_{2g}⁶e_{g}¹', '1']]) + md('''
### Magnetic moments

For a first-row complex the orbital contribution is mostly quenched, so the **spin-only formula** works well:

μ = √(n(n + 2)) μ<sub>B</sub>

giving 1.73, 2.83, 3.87, 4.90 and 5.92 μ<sub>B</sub> for one to five unpaired electrons. Measuring μ counts the unpaired electrons, which tells you high spin or low spin, which tells you where the ligand sits in the series.

## 3. What makes Δ large

Three factors, in order of importance:

1. **The ligand**, through the **spectrochemical series**.
2. **The oxidation state**: higher charge pulls the ligands closer, so Δ<sub>o</sub> for Co(III) is about twice that for Co(II).
3. **The row**: Δ<sub>o</sub> rises by roughly 50% from 3d to 4d and again from 4d to 5d, because the larger orbitals overlap better. That is why **4d and 5d complexes are essentially always low spin**.
''') + fig(fig_series(), 'The series runs from iodide to carbon monoxide and is nearly independent of the metal.') + table(['Complex', 'Δ_{o} (cm^{−1})', 'Complex', 'Δ_{o} (cm^{−1})'],
             [['[CrCl_{6}]^{3−}', '13,600', '[Co(H_{2}O)_{6}]^{2+}', '9,300'],
              ['[Cr(H_{2}O)_{6}]^{3+}', '17,400', '[Co(H_{2}O)_{6}]^{3+}', '18,200'],
              ['[Cr(NH_{3})_{6}]^{3+}', '21,500', '[Co(NH_{3})_{6}]^{3+}', '22,900'],
              ['[Cr(CN)_{6}]^{3−}', '26,600', '[Co(CN)_{6}]^{3−}', '34,800'],
              ['[Ni(H_{2}O)_{6}]^{2+}', '8,500', '[Rh(NH_{3})_{6}]^{3+}', '34,000'],
              ['[Ni(NH_{3})_{6}]^{2+}', '10,800', '[Ir(NH_{3})_{6}]^{3+}', '41,000']]) + md('''
## 4. Crystal field stabilization energy

**CFSE** is the energy a complex gains from the splitting:

CFSE = (−0.4 n<sub>t2g</sub> + 0.6 n<sub>eg</sub>) Δ<sub>o</sub> + (extra pairs) P

High-spin d<sup>5</sup> and d<sup>10</sup> get zero, and low-spin d<sup>6</sup> gets the maximum of −2.4Δ<sub>o</sub>. That single number explains a remarkable amount:

- The **double-humped** plot of lattice energies and hydration enthalpies across the 3d series, with dips at Ca<sup>2+</sup>, Mn<sup>2+</sup> and Zn<sup>2+</sup> where the CFSE is zero.
- The **Irving–Williams series** of Chapter 7.
- **Kinetic inertness**: d<sup>3</sup> and low-spin d<sup>6</sup> centres lose the most CFSE on reaching a five-coordinate transition state, so Cr<sup>3+</sup> and Co<sup>3+</sup> substitute slowly.
- **Site preferences in spinels**: Cr<sup>3+</sup> (d<sup>3</sup>) insists on octahedral sites, which is why chromite is a normal spinel while magnetite is inverse.

## 5. Other geometries
''') + fig(fig_geoms(), 'Tetrahedral splitting is inverted and small; square planar is a four-level pattern with a large top gap.') + md('''
**Tetrahedral**: only four ligands, and none of them points along a d orbital, so **Δ<sub>t</sub> ≈ (4/9)Δ<sub>o</sub>**. That is always smaller than P, so **tetrahedral complexes are high spin without exception**. The order is inverted: the e pair is lower and the t<sub>2</sub> set higher. Tetrahedral complexes are also more intensely coloured, because there is no centre of inversion to make the d–d transitions Laporte-forbidden; this is why [CoCl<sub>4</sub>]<sup>2−</sup> is a deep blue while [Co(H<sub>2</sub>O)<sub>6</sub>]<sup>2+</sup> is a pale pink.

**Square planar**: take an octahedron and pull the two z ligands away to infinity. d<sub>z²</sub> plunges, d<sub>xz</sub> and d<sub>yz</sub> drop, and **d<sub>x²−y²</sub> is left far above everything**. A d<sup>8</sup> metal fills the lower four orbitals and leaves d<sub>x²−y²</sub> empty, so square planar d<sup>8</sup> complexes are **diamagnetic**: [Ni(CN)<sub>4</sub>]<sup>2−</sup>, [PtCl<sub>4</sub>]<sup>2−</sup>, all of Pd(II), Pt(II), Rh(I), Ir(I) and Au(III).

## 6. The Jahn–Teller effect

**Any non-linear molecule in a degenerate electronic state will distort to remove the degeneracy.** The distortion is strong when the degeneracy is in the **e<sub>g</sub>** set, because those orbitals point directly at the ligands: that means **high-spin d<sup>4</sup>, low-spin d<sup>7</sup> and d<sup>9</sup>**. A t<sub>2g</sub> degeneracy gives only a weak, usually undetectable distortion.
''') + fig(fig_jt(), 'Elongation along z is the usual outcome: two long bonds and four short ones.') + md('''
Copper(II) is the standard example: [Cu(H<sub>2</sub>O)<sub>6</sub>]<sup>2+</sup> has four bonds at 195 pm and two at 238 pm, CuF<sub>2</sub> is a distorted rutile, and copper(II) complexes are famously hard to crystallize in a regular octahedral form. Taken to the limit, the elongation becomes square planar, which is why d<sup>8</sup> and d<sup>9</sup> chemistry is full of four-coordinate compounds.

## 7. Ligand field theory: the honest version

Crystal field theory treats ligands as point charges, which is plainly wrong: CO is neutral and non-polar yet sits at the top of the spectrochemical series. **Ligand field theory** is the molecular orbital version, and it rescues everything.

Build the six ligand σ orbitals into SALCs (Chapter 6 gives a<sub>1g</sub> + e<sub>g</sub> + t<sub>1u</sub>), then combine them with the metal orbitals of matching symmetry. The metal s and p find partners; the metal **e<sub>g</sub>** pair finds a partner and becomes antibonding; and the metal **t<sub>2g</sub>** set finds nothing of matching symmetry and stays **non-bonding**.
''') + fig(fig_lfmo(), 'Δ_{o} is the gap between the non-bonding t_{2g} and the antibonding e_{g}*. The twelve σ electrons fill the bonding set below.') + md('''
Now bring in π bonding, which is where the spectrochemical series comes from:

- A **π donor** (F<sup>−</sup>, Cl<sup>−</sup>, Br<sup>−</sup>, I<sup>−</sup>, OH<sup>−</sup>, H<sub>2</sub>O) has filled p orbitals of t<sub>2g</sub> symmetry. They push the metal t<sub>2g</sub> **up**, so **Δ<sub>o</sub> shrinks**. These ligands sit at the bottom of the series.
- A **π acceptor** (CO, CN<sup>−</sup>, PR<sub>3</sub>, bipy) has empty π* orbitals of t<sub>2g</sub> symmetry. They pull the metal t<sub>2g</sub> **down**, so **Δ<sub>o</sub> grows**. These sit at the top.
- A pure **σ donor** (NH<sub>3</sub>, en) sits in the middle, with no π interaction at all.

That single picture explains the order of the series, the low ν(CO) of electron-rich carbonyls from Chapter 2, and the **nephelauxetic effect** (the "cloud-expanding" reduction of electron repulsion in a complex), which shows the metal–ligand bonding is genuinely covalent.
''') + ex('Work out a configuration', 'For [Fe(H_{2}O)_{6}]^{3+} and [Fe(CN)_{6}]^{3−}, give the configuration, the number of unpaired electrons, the CFSE and the spin-only moment.',
    'Both are Fe(III), d^{5}. Water is a weak-field π donor, so the aqua ion is **high spin t_{2g}³e_{g}²**: five unpaired electrons, CFSE = −0.4(3) + 0.6(2) = **0**, μ = √(5 × 7) = **5.92 μ_{B}**. Cyanide is a strong-field π acceptor, so the cyanide complex is **low spin t_{2g}⁵**: one unpaired electron, CFSE = −0.4(5) = **−2.0Δ_{o}** (less two pairing energies), μ = √(1 × 3) = **1.73 μ_{B}**. The measured moments, 5.9 and 2.3 μ_{B}, confirm it.') + ex('Predict a distortion', 'Which of [Cr(H_{2}O)_{6}]^{3+}, [Mn(H_{2}O)_{6}]^{3+} and [Zn(H_{2}O)_{6}]^{2+} shows a strong Jahn–Teller distortion?',
    'Cr^{3+} is d^{3} (t_{2g}³): a filled sub-shell, no degeneracy, **no distortion**. Mn^{3+} is high-spin d^{4} (t_{2g}³e_{g}¹): an unevenly occupied e_{g} set, so a **strong distortion**, and indeed Mn^{3+} complexes are markedly tetragonal. Zn^{2+} is d^{10}: a full shell, **no distortion**.') + md('''
## 8. Common mistakes

- Using Δ<sub>t</sub> as though it could exceed P. No tetrahedral complex is low spin.
- Asking whether d<sup>3</sup> or d<sup>8</sup> is high or low spin. Only d<sup>4</sup>–d<sup>7</sup> have a choice.
- Forgetting that 4d and 5d metals are essentially always low spin.
- Quoting CFSE without the sign convention, or forgetting the pairing energy term in low-spin cases.
- Expecting a Jahn–Teller distortion from a t<sub>2g</sub> degeneracy to be visible. It is almost never structurally significant.
- Explaining the spectrochemical series electrostatically. The order needs π bonding, which crystal field theory does not have.

## 9. Check yourself

- Give the configuration and μ for [Co(NH<sub>3</sub>)<sub>6</sub>]<sup>3+</sup> and [CoF<sub>6</sub>]<sup>3−</sup>.
- Why is Δ<sub>t</sub> only about 4/9 of Δ<sub>o</sub>?
- Which of d<sup>4</sup> (high spin), d<sup>6</sup> (low spin) and d<sup>9</sup> distort?
- Why is [Ni(CN)<sub>4</sub>]<sup>2−</sup> square planar and diamagnetic while [NiCl<sub>4</sub>]<sup>2−</sup> is tetrahedral and paramagnetic?
- Use π bonding to explain why CO sits above NH<sub>3</sub> in the spectrochemical series.

## Summary

Six ligands on the axes split the d orbitals into t<sub>2g</sub> (−0.4Δ<sub>o</sub>) and e<sub>g</sub> (+0.6Δ<sub>o</sub>). Whether a d<sup>4</sup>–d<sup>7</sup> complex is high or low spin depends on Δ<sub>o</sub> against the pairing energy, and the spin-only formula μ = √(n(n+2)) turns that into a measurement. Δ<sub>o</sub> grows along the spectrochemical series, with oxidation state, and down a group, so 4d and 5d complexes are always low spin. CFSE explains hydration enthalpies, the Irving–Williams series, kinetic inertness and spinel site preferences. Tetrahedral splitting is inverted and 4/9 as large, so those complexes are always high spin; square planar is the d<sup>8</sup> limit and is diamagnetic. Degenerate e<sub>g</sub> occupations distort by the Jahn–Teller theorem, most famously in Cu<sup>2+</sup>. Ligand field theory replaces the point-charge fiction with molecular orbitals, where Δ<sub>o</sub> is a non-bonding-to-antibonding gap tuned by π donation and π acceptance.
''')

CARDS = [('Octahedral splitting', 't_{2g} (d_{xy}, d_{xz}, d_{yz}) at −0.4Δ_{o}; e_{g} (d_{z²}, d_{x²−y²}) at +0.6Δ_{o}.'),
         ('Barycentre rule', '2(+0.6Δ_{o}) = 3(+0.4Δ_{o}): the weighted average energy is unchanged.'),
         ('High vs low spin', 'Δ_{o} < P gives high spin, Δ_{o} > P gives low spin; only d^{4}–d^{7} have a choice.'),
         ('Pairing energy', 'About 15,000–20,000 cm^{−1} for a first-row ion.'),
         ('Spin-only moment', 'μ = √(n(n + 2)) μ_{B}: 1.73, 2.83, 3.87, 4.90, 5.92.'),
         ('Spectrochemical series', 'I^{−} < Br^{−} < Cl^{−} < F^{−} < OH^{−} < ox^{2−} < H_{2}O < NH_{3} < en < bpy < NO_{2}^{−} < CN^{−} < CO.'),
         ('Δ and oxidation state', 'Higher charge, larger Δ: Co(III) is about twice Co(II).'),
         ('Δ down a group', 'Up about 50% per row, so 4d and 5d complexes are always low spin.'),
         ('CFSE', '(−0.4n_{t2g} + 0.6n_{eg})Δ_{o}, plus the pairing term for low spin.'),
         ('Zero CFSE', 'High-spin d^{5} and d^{10}, and of course d^{0}.'),
         ('Maximum CFSE', 'Low-spin d^{6}: −2.4Δ_{o}.'),
         ('CFSE consequences', 'Double-humped hydration enthalpies, the Irving–Williams series, inertness, spinel site preference.'),
         ('Tetrahedral splitting', 'e below t_{2}, Δ_{t} ≈ (4/9)Δ_{o}: always high spin.'),
         ('Why tetrahedral complexes are intense', 'No centre of inversion, so the d–d transitions are not Laporte-forbidden.'),
         ('Square planar', 'd_{x²−y²} far above the rest; d^{8} is diamagnetic (Ni(II) with strong ligands, Pd, Pt, Rh(I), Au(III)).'),
         ('Jahn–Teller theorem', 'A non-linear molecule in a degenerate electronic state distorts to remove the degeneracy.'),
         ('Strong Jahn–Teller cases', 'High-spin d^{4}, low-spin d^{7} and d^{9}: an unevenly filled e_{g} set.'),
         ('Cu^{2+} distortion', '[Cu(H_{2}O)_{6}]^{2+}: four bonds at 195 pm, two at 238 pm.'),
         ('Ligand field theory', 'The MO version: Δ_{o} is the gap between non-bonding t_{2g} and antibonding e_{g}*.'),
         ('Γ_{σ} for six ligands', 'a_{1g} + e_{g} + t_{1u}; the metal t_{2g} has no σ partner.'),
         ('π donor', 'Filled t_{2g}-symmetry orbitals push t_{2g} up and shrink Δ_{o}: the halides, OH^{−}, H_{2}O.'),
         ('π acceptor', 'Empty π* pulls t_{2g} down and grows Δ_{o}: CO, CN^{−}, PR_{3}, bipy.'),
         ('Nephelauxetic effect', 'Electron repulsion is reduced in the complex, showing the bonding is covalent.'),
         ('Why CO tops the series', 'It is a strong σ donor and a strong π acceptor, both of which widen Δ_{o}.')]

CONCEPT = [
    ('Why are the e_{g} orbitals raised in an octahedral field?',
     'd_{z²} and d_{x²−y²} point directly at the six ligands, so electrons in them are repelled most',
     ['They are larger than the t_{2g} orbitals', 'They hold more electrons',
      'They are antibonding with respect to the metal s orbital'],
     'The t_{2g} orbitals point between the ligands, so they are stabilized instead. The barycentre is conserved: +0.6Δ_{o} for two orbitals against −0.4Δ_{o} for three.'),
    ('For which d counts does the high-spin/low-spin question arise in an octahedral field?', 'd^{4} to d^{7}',
     ['d^{1} to d^{5}', 'd^{5} to d^{10}', 'All of them'],
     'Below d^{4} the electrons go into t_{2g} singly either way, and from d^{8} on the e_{g} set must be occupied however you fill it.'),
    ('Why are all tetrahedral complexes high spin?',
     'Δ_{t} is only about 4/9 of Δ_{o} and is always smaller than the pairing energy',
     ['Tetrahedral geometry forbids electron pairing', 'The e set holds only two electrons',
      'Tetrahedral complexes always have small d counts'],
     'There are four ligands instead of six, and none of them points along a d orbital. No low-spin tetrahedral complex of a first-row metal is known.'),
    ('Why is [Ni(CN)_{4}]^{2−} diamagnetic?',
     'It is square planar d^{8}, so all eight electrons pair in the four lower orbitals',
     ['Cyanide removes the nickel d electrons', 'It is tetrahedral with a large Δ_{t}',
      'Nickel(II) is d^{10}'],
     'Strong-field cyanide pushes d_{x²−y²} far above the rest. [NiCl_{4}]^{2−}, with weak-field chloride, stays tetrahedral and has two unpaired electrons.'),
    ('Which configuration gives the largest CFSE in an octahedral field?', 'Low-spin d^{6}',
     ['High-spin d^{5}', 'd^{10}', 'High-spin d^{4}'],
     't_{2g}^{6} gives 6 × (−0.4Δ_{o}) = −2.4Δ_{o}, the maximum possible. It is also why Co(III) and Rh(III) complexes are so inert.'),
    ('Why does CO produce a larger Δ_{o} than NH_{3}, even though it is neutral and barely polar?',
     'CO is a π acceptor: its empty π* orbitals pull the metal t_{2g} set down',
     ['CO is a much stronger σ donor only', 'CO carries a large negative charge on carbon',
      'CO is smaller, so it approaches more closely'],
     'Crystal field theory cannot explain this at all. Ligand field theory can: π acceptance lowers t_{2g} and widens the non-bonding to antibonding gap.'),
    ('Which ion shows the strongest Jahn–Teller distortion?', 'Cu^{2+} (d^{9})',
     ['Cr^{3+} (d^{3})', 'Mn^{2+} (high-spin d^{5})', 'Zn^{2+} (d^{10})'],
     'The three electrons in e_{g} of d^{9} are unevenly distributed in orbitals that point at the ligands. The other three configurations are evenly filled and do not distort.'),
    ('What does the spin-only magnetic moment of 3.87 μ_{B} tell you?', 'There are three unpaired electrons',
     ['There are four unpaired electrons', 'The complex is diamagnetic',
      'The complex is tetrahedral'],
     'μ = √(n(n+2)): n = 3 gives √15 = 3.87. Measuring μ is the standard way to count unpaired electrons and so to assign the spin state.'),
    ('Why does the metal t_{2g} set stay non-bonding in a σ-only octahedral complex?',
     'The six ligand σ SALCs span a_{1g} + e_{g} + t_{1u}, with nothing of t_{2g} symmetry',
     ['The t_{2g} orbitals are too low in energy', 'The t_{2g} orbitals are already full',
      'They bond only to the metal s orbital'],
     'That is the symmetry argument of Chapter 6 applied here, and it is the whole origin of Δ_{o}: a non-bonding set below an antibonding set.'),
    ('Why are 4d and 5d complexes essentially always low spin?',
     'Δ_{o} rises by roughly 50% per row, so it easily exceeds the pairing energy',
     ['Their pairing energies are much larger', 'They are always tetrahedral',
      'They have fewer d electrons'],
     'The larger, more diffuse 4d and 5d orbitals overlap the ligands better. [Rh(NH_{3})_{6}]^{3+} has Δ_{o} = 34,000 cm^{−1} against 22,900 for the cobalt analogue.'),
    ('Why is [CoCl_{4}]^{2−} a much deeper colour than [Co(H_{2}O)_{6}]^{2+}?',
     'A tetrahedron has no centre of inversion, so its d–d transitions are not Laporte-forbidden',
     ['Chloride is a stronger-field ligand than water', 'The tetrahedral splitting is larger',
      'It has more unpaired electrons'],
     'The Laporte rule forbids g → g transitions in a centrosymmetric complex, so octahedral d–d bands are weak (ε ≈ 10). Tetrahedral bands can be a hundred times stronger.'),
    ('What is the nephelauxetic effect?',
     'The reduction of interelectron repulsion in a complex compared with the free ion',
     ['The expansion of the ligand cloud on coordination', 'The increase in Δ_{o} with oxidation state',
      'The distortion of an octahedron into a square plane'],
     'The name means "cloud expanding": the d electrons are spread over the ligands too, which is direct evidence that metal–ligand bonding is covalent rather than purely electrostatic.'),
]

def bank(B, n):
    def g_set(r):
        o = r.choice(['d_{xy}', 'd_{xz}', 'd_{yz}', 'd_{z²}', 'd_{x²−y²}'])
        eg = o in ('d_{z²}', 'd_{x²−y²}')
        if r.random() < .5:
            return mc('In an octahedral field, which set does %s belong to?' % o, 'e_{g}' if eg else 't_{2g}',
                      ['t_{2g}' if eg else 'e_{g}', 'a_{1g}', 't_{1u}'],
                      '%s points %s the ligands, so it is %s, at %s.' % (o, 'directly at' if eg else 'between',
                      'e_{g}' if eg else 't_{2g}', '+0.6Δ_{o}' if eg else '−0.4Δ_{o}'))
        return mc('By how much is %s shifted in an octahedral field?' % o, '+0.6Δ_{o}' if eg else '−0.4Δ_{o}',
                  ['−0.4Δ_{o}' if eg else '+0.6Δ_{o}', '+0.4Δ_{o}' if eg else '−0.6Δ_{o}', 'it is unchanged'],
                  'The barycentre is conserved: the two e_{g} orbitals rise 0.6Δ_{o} each and the three t_{2g} fall 0.4Δ_{o} each. %s is %s.'
                  % (o, 'e_{g}' if eg else 't_{2g}'))
    t = B.add('ic8_set', n, 'Which set does an orbital belong to?', g_set, 12); t['rush'] = True

    def g_conf(r):
        m, ox, d = r.choice([x for x in DIONS if 1 <= x[2] <= 9])
        low = r.random() < .5
        t_, e_, up, cfse, extra = oct_fill(d, low)
        right = 't_{2g}^{%d}e_{g}^{%d}' % (t_, e_)
        other = oct_fill(d, not low)
        pool = ['t_{2g}^{%d}e_{g}^{%d}' % (other[0], other[1]),
                'e_{g}^{%d}t_{2g}^{%d}' % (min(4, d), max(0, d - 4)),
                'e^{%d}t_{2}^{%d}' % (min(4, d), max(0, d - 4))]
        if t_ >= 1 and e_ <= 3: pool.append('t_{2g}^{%d}e_{g}^{%d}' % (t_ - 1, e_ + 1))
        if e_ >= 1 and t_ <= 5: pool.append('t_{2g}^{%d}e_{g}^{%d}' % (t_ + 1, e_ - 1))
        w = [x for x in dict.fromkeys(pool) if x != right]
        if len(w) < 3: return None
        return mc('What is the configuration of %s^{%d+} (d^{%d}) in a %s octahedral field?'
                  % (m, ox, d, 'strong' if low else 'weak'), right, w[:3],
                  'A %s field means %s spin, so the %d d electrons go %s, giving %d unpaired.'
                  % ('strong' if low else 'weak', 'low' if low else 'high', d, right, up))
    B.add('ic8_config', n, 'Octahedral configurations', g_conf, 30, lv=2)

    def g_up(r):
        m, ox, d = r.choice(DIONS)
        geom = r.choice(['octahedral strong field', 'octahedral weak field', 'tetrahedral'])
        if geom == 'tetrahedral':
            e_, t_, up, cfse = tet_fill(d)
            e = 'Tetrahedral complexes are always high spin: e^{%d}t_{2}^{%d} gives %d unpaired.' % (e_, t_, up)
        else:
            low = 'strong' in geom
            t_, e_, up, cfse, extra = oct_fill(d, low)
            e = 'A %s-field octahedral d^{%d} ion is t_{2g}^{%d}e_{g}^{%d}, so %d unpaired.' % ('strong' if low else 'weak', d, t_, e_, up)
        return fill('How many unpaired electrons does %s^{%d+} (d^{%d}) have in a %s complex?' % (m, ox, d, geom), [up],
                    e, u='electrons', tol=1e-9)
    t = B.add('ic8_unpaired', n, 'Counting unpaired electrons', g_up, 36); t['rush'] = True

    def g_mu(r):
        nu = r.randint(0, 5)
        v = mu(nu)
        if r.random() < .5:
            return fill('What is the spin-only magnetic moment of a complex with %d unpaired electron%s, in μ_{B}?' % (nu, '' if nu == 1 else 's'),
                        [round(v, 2)], 'μ = √(n(n + 2)) = √(%d × %d) = **%.2f μ_{B}**.' % (nu, nu + 2, v), u='μ_{B}', tol=0.03)
        return fill('A complex has a measured magnetic moment of %.2f μ_{B}. How many unpaired electrons does it have?' % v, [nu],
                    'Solve √(n(n + 2)) = %.2f: n = %d. The spin-only values are 0, 1.73, 2.83, 3.87, 4.90 and 5.92 μ_{B}.' % (v, nu),
                    u='electrons', tol=1e-9)
    t = B.add('ic8_mu', n, 'Spin-only magnetic moments', g_mu, 12); t['rush'] = True

    def g_cfse(r):
        m, ox, d = r.choice(DIONS)
        low = r.random() < .5
        t_, e_, up, cfse, extra = oct_fill(d, low)
        return fill('What is the CFSE of a %s-spin octahedral d^{%d} ion, in units of Δ_{o} (ignore the pairing term)?'
                    % ('low' if low else 'high', d), [round(cfse, 1)],
                    'The configuration is t_{2g}^{%d}e_{g}^{%d}, so CFSE = −0.4(%d) + 0.6(%d) = **%.1fΔ_{o}**.%s'
                    % (t_, e_, t_, e_, cfse, ' Add %dP for the extra pairs.' % extra if extra > 0 else ''),
                    u='Δ_{o}', tol=0.05)
    B.add('ic8_cfse', n, 'Crystal field stabilization energy', g_cfse, 24, lv=2)

    def g_spec(r):
        a, b = r.sample(SPECTRO, 2)
        ia, ib = SPECTRO.index(a), SPECTRO.index(b)
        right = a if ia > ib else b
        return mc('Which ligand produces the larger Δ_{o}, %s or %s?' % (a, b), right,
                  [b if right == a else a, 'they are the same', 'it depends entirely on the metal'],
                  'The spectrochemical series runs I^{−} < Br^{−} < Cl^{−} < F^{−} < OH^{−} < ox^{2−} < H_{2}O < NH_{3} < en < bpy < NO_{2}^{−} < CN^{−} < CO, and %s is higher in it.' % right)
    t = B.add('ic8_spectro', n, 'The spectrochemical series', g_spec, 30); t['rush'] = True

    def g_delta(r):
        a, b = r.sample(DELTA, 2)
        if abs(a[1] - b[1]) < 1200: return None
        right = a[0] if a[1] > b[1] else b[0]
        return mc('Which has the larger Δ_{o}, %s or %s?' % (a[0], b[0]), right,
                  [b[0] if right == a[0] else a[0], 'they are equal', 'neither has a measurable Δ_{o}'],
                  'Δ_{o} = %s cm^{−1} against %s cm^{−1}. Δ grows along the spectrochemical series, with oxidation state, and down a group.'
                  % ('{:,}'.format(a[1]), '{:,}'.format(b[1])))
    B.add('ic8_delta', n, 'Comparing ligand field splittings', g_delta, 24)

    def g_jt(r):
        d, low, kind, why = r.choice(JT)
        return mc('Does an octahedral %s-spin d^{%d} complex show a Jahn–Teller distortion?' % ('low' if low else 'high', d),
                  {'none': 'no', 'weak': 'yes, but only weakly', 'strong': 'yes, strongly'}[kind],
                  [x for x in ['no', 'yes, but only weakly', 'yes, strongly'] if x != {'none': 'no', 'weak': 'yes, but only weakly', 'strong': 'yes, strongly'}[kind]] + ['only below 100 K'],
                  '%s. A degeneracy in the e_{g} set gives a strong distortion because those orbitals point at the ligands; a t_{2g} degeneracy gives only a weak one.' % why)
    B.add('ic8_jt', n, 'The Jahn–Teller effect', g_jt, 14)

    def g_pi(r):
        lig, kind, size, why = r.choice(PI)
        return mc('In ligand field terms, how does %s interact with the metal t_{2g} orbitals?' % lig, kind,
                  [x for x in ['π acceptor', 'π donor', 'σ donor only', 'weak π donor'] if x != kind][:3],
                  '%s Δ_{o} ends up %s.' % (why, size))
    B.add('ic8_pi', n, 'π donors and π acceptors', g_pi, 12)

    GEOM = [('tetrahedral', 'e below t_{2}', 'Δ_{t} ≈ (4/9)Δ_{o}, so the complex is always high spin.'),
            ('octahedral', 't_{2g} below e_{g}', 'The ligands lie on the axes, so the axial orbitals rise.'),
            ('square planar', 'd_{x²−y²} alone at the top', 'The limit of a Jahn–Teller elongation; d^{8} is diamagnetic.')]
    SQP = [('[Ni(CN)_{4}]^{2−}', 'square planar', 'Strong-field cyanide on d^{8} nickel: diamagnetic.'),
           ('[NiCl_{4}]^{2−}', 'tetrahedral', 'Weak-field chloride on d^{8} nickel: two unpaired electrons.'),
           ('[PtCl_{4}]^{2−}', 'square planar', 'All Pt(II) is square planar: Δ is far larger for a 5d metal.'),
           ('[CoCl_{4}]^{2−}', 'tetrahedral', 'd^{7} with weak-field chloride; deep blue because the transitions are not Laporte-forbidden.'),
           ('[Zn(NH_{3})_{4}]^{2+}', 'tetrahedral', 'd^{10} has no ligand field preference, so sterics win.'),
           ('[PdCl_{4}]^{2−}', 'square planar', 'Palladium(II) is d^{8} and second row.'),
           ('[AuCl_{4}]^{−}', 'square planar', 'Gold(III) is d^{8} and third row.'),
           ('[FeCl_{4}]^{−}', 'tetrahedral', 'High-spin d^{5} iron(III) with weak-field chloride.')]
    def g_geom(r):
        pick = r.random()
        if pick < .4:
            g, pat, why = r.choice(GEOM)
            w = [x[1] for x in GEOM if x[1] != pat]; r.shuffle(w)
            return mc('What splitting pattern does a %s field give?' % g, pat, w[:2] + ['all five orbitals stay degenerate'], why)
        if pick < .5:
            return mc('In which geometry is a complex always high spin?', 'tetrahedral',
                      ['octahedral', 'square planar', 'linear'],
                      'Δ_{t} is only about 4/9 of Δ_{o} and never beats the pairing energy, so no tetrahedral complex of a first-row metal is low spin.')
        f, geo, why = r.choice(SQP)
        return mc('Is %s square planar or tetrahedral?' % f, geo,
                  ['tetrahedral' if geo == 'square planar' else 'square planar', 'octahedral', 'trigonal planar'], why)
    B.add('ic8_geom', n, 'Splitting in different geometries', g_geom, 14)

    def g_con(r):
        q, a, w, e = r.choice(CONCEPT)
        return mc(q, a, w, e)
    B.add('ic8_concept', n, 'Ligand field concepts', g_con, len(CONCEPT))

RANK = []
_r = random.Random('ic8')
for items, e in [(['CO', 'CN^{−}', 'NH_{3}', 'H_{2}O'], 'The spectrochemical series: CO ≈ CN^{−} > NH_{3} > H_{2}O.'),
                 (['CN^{−}', 'en', 'F^{−}', 'I^{−}'], 'CN^{−} > en > F^{−} > I^{−}.'),
                 (['NO_{2}^{−}', 'NH_{3}', 'ox^{2−}', 'Cl^{−}'], 'NO_{2}^{−} > NH_{3} > ox^{2−} > Cl^{−}.')]:
    for _ in range(2): RANK.append(rank('delta', 'Order these ligands by the size of Δ_{o} they produce, largest first.', items, e, _r))
for items, e in [(['[Ir(NH_{3})_{6}]^{3+}', '[Rh(NH_{3})_{6}]^{3+}', '[Co(NH_{3})_{6}]^{3+}', '[Co(H_{2}O)_{6}]^{2+}'],
                  'Δ_{o} 41,000 > 34,000 > 22,900 > 9,300 cm^{−1}: down the group and up in oxidation state.'),
                 (['[Cr(CN)_{6}]^{3−}', '[Cr(NH_{3})_{6}]^{3+}', '[Cr(H_{2}O)_{6}]^{3+}', '[CrCl_{6}]^{3−}'],
                  'Δ_{o} 26,600 > 21,500 > 17,400 > 13,600 cm^{−1}: one metal, four ligands.')]:
    for _ in range(2): RANK.append(rank('delta', 'Order by Δ_{o}, largest first.', items, e, _r))
RANK.append(rank('misc', 'Order by number of unpaired electrons, most first.',
                 ['high-spin d^{5}', 'high-spin d^{6}', 'low-spin d^{5}', 'low-spin d^{6}'],
                 '5, 4, 1 and 0: the pairing energy decides.', _r))
RANK.append(rank('misc', 'Order by CFSE magnitude in an octahedral field, largest first.',
                 ['low-spin d^{6}', 'd^{3}', 'high-spin d^{4}', 'high-spin d^{5}'],
                 '−2.4Δ_{o}, −1.2Δ_{o}, −0.6Δ_{o} and 0.', _r))
RANK.append(rank('misc', 'Order by spin-only magnetic moment, largest first.',
                 ['[Mn(H_{2}O)_{6}]^{2+}', '[Cr(H_{2}O)_{6}]^{3+}', '[Ni(H_{2}O)_{6}]^{2+}', '[Zn(H_{2}O)_{6}]^{2+}'],
                 'd^{5} 5.92, d^{3} 3.87, d^{8} 2.83 and d^{10} 0 μ_{B}.', _r))

DRILLS = {'unpaired': []}
_seen = set()
for m, ox, d in DIONS:
    for lab, low in [('with strong-field ligands', True), ('with weak-field ligands', False)]:
        t_, e_, up, cfse, extra = oct_fill(d, low)
        k = (d, low)
        if k in _seen: continue
        _seen.add(k)
        DRILLS['unpaired'].append(drill('octahedral %s^{%d+} (d^{%d}) %s' % (m, ox, d, lab), [up],
                                        'Configuration t_{2g}^{%d}e_{g}^{%d}.' % (t_, e_)))
for m, ox, d in DIONS[:12]:
    e_, t_, up, cfse = tet_fill(d)
    DRILLS['unpaired'].append(drill('tetrahedral %s^{%d+} (d^{%d})' % (m, ox, d), [up],
                                    'Tetrahedral complexes are always high spin: e^{%d}t_{2}^{%d}.' % (e_, t_)))
