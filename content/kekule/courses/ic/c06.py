import random
from common import md, fig, ex, table, txt, ln, svg, arrow, circ, rect, Plot, bars, mc, fill, multi, match, num_choices, rank, drill, COL
from chars import G, reduce_rep, build
from vsepr import SP

CH = dict(n=6, short='Symmetry', title='Symmetry, Point Groups and Character Tables', color='#a78bfa')

# formula, point group, polar, chiral, note
PG = [
    ('CHFClBr', 'C_{1}', True, True, 'four different groups on one carbon: no symmetry at all beyond E'),
    ('SOFCl', 'C_{1}', True, True, 'three different ligands on a pyramidal sulfur'),
    ('NOCl', 'C_{s}', True, False, 'bent and planar: only E and the molecular plane'),
    ('CH_{2}ClF', 'C_{s}', True, False, 'one mirror plane through the two halogens'),
    ('H_{2}O_{2}', 'C_{2}', True, True, 'the skew HOOH dihedral leaves only a C_{2} axis'),
    ('[Co(en)_{3}]^{3+}', 'D_{3}', False, True, 'three chelate rings give C_{3} and three C_{2}, and no mirror plane: the classic resolvable complex'),
    ('H_{2}O', 'C_{2v}', True, False, 'C_{2} plus two mirror planes containing it'),
    ('SO_{2}', 'C_{2v}', True, False, 'bent triatomic'),
    ('SF_{4}', 'C_{2v}', True, False, 'seesaw'),
    ('ClF_{3}', 'C_{2v}', True, False, 'T-shaped'),
    ('cis-N_{2}F_{2}', 'C_{2v}', True, False, 'the cis isomer keeps a C_{2} in the plane'),
    ('pyridine', 'C_{2v}', True, False, 'the nitrogen breaks the sixfold symmetry of benzene'),
    ('NH_{3}', 'C_{3v}', True, False, 'C_{3} plus three vertical mirror planes'),
    ('CHCl_{3}', 'C_{3v}', True, False, 'a tetrahedron with one vertex different'),
    ('POCl_{3}', 'C_{3v}', True, False, 'tetrahedral geometry but only threefold symmetry'),
    ('BrF_{5}', 'C_{4v}', True, False, 'square pyramidal'),
    ('HCl', 'C_{∞v}', True, False, 'any heteronuclear diatomic'),
    ('HCN', 'C_{∞v}', True, False, 'linear with no centre of inversion'),
    ('OCS', 'C_{∞v}', True, False, 'linear and unsymmetrical: polar, unlike CO_{2}'),
    ('trans-N_{2}F_{2}', 'C_{2h}', False, False, 'C_{2}, a horizontal plane and therefore i'),
    ('trans-1,2-dichloroethene', 'C_{2h}', False, False, 'the trans isomer has a centre of inversion'),
    ('BF_{3}', 'D_{3h}', False, False, 'trigonal planar: C_{3}, three C_{2} and σ_{h}'),
    ('PCl_{5}', 'D_{3h}', False, False, 'trigonal bipyramidal'),
    ('CO_{3}^{2−}', 'D_{3h}', False, False, 'planar with three equivalent oxygens'),
    ('eclipsed ethane', 'D_{3h}', False, False, 'the eclipsed conformer gains σ_{h}'),
    ('XeF_{4}', 'D_{4h}', False, False, 'square planar'),
    ('[PtCl_{4}]^{2−}', 'D_{4h}', False, False, 'square planar d^{8} complex'),
    ('trans-[CoCl_{2}(NH_{3})_{4}]^{+}', 'D_{4h}', False, False, 'the trans isomer keeps the fourfold axis'),
    ('benzene', 'D_{6h}', False, False, 'C_{6}, six C_{2}, σ_{h} and i'),
    ('CO_{2}', 'D_{∞h}', False, False, 'linear and symmetrical, so it has i'),
    ('N_{2}', 'D_{∞h}', False, False, 'any homonuclear diatomic'),
    ('XeF_{2}', 'D_{∞h}', False, False, 'linear with three equatorial lone pairs'),
    ('C_{2}H_{2}', 'D_{∞h}', False, False, 'linear acetylene'),
    ('staggered ethane', 'D_{3d}', False, False, 'the staggered conformer has S_{6} and i instead of σ_{h}'),
    ('chair cyclohexane', 'D_{3d}', False, False, 'the chair has a centre of inversion'),
    ('staggered ferrocene', 'D_{5d}', False, False, 'the lower-energy conformer of Fe(C_{5}H_{5})_{2}'),
    ('CH_{4}', 'T_{d}', False, False, 'four C_{3}, three S_{4}, six σ_{d}'),
    ('SO_{4}^{2−}', 'T_{d}', False, False, 'regular tetrahedral anion'),
    ('Ni(CO)_{4}', 'T_{d}', False, False, 'tetrahedral d^{10} carbonyl'),
    ('P_{4}', 'T_{d}', False, False, 'white phosphorus, a tetrahedron of atoms'),
    ('SF_{6}', 'O_{h}', False, False, 'the full octahedral group, order 48'),
    ('[Co(NH_{3})_{6}]^{3+}', 'O_{h}', False, False, 'six identical ligands on a metal'),
    ('C_{60}', 'I_{h}', False, False, 'buckminsterfullerene, order 120'),
    ('[B_{12}H_{12}]^{2−}', 'I_{h}', False, False, 'an icosahedral borane cage'),
]
PGS = sorted({p[1] for p in PG})

ELEM = [('E', 'the identity: do nothing. Every molecule has it, and some have nothing else.'),
        ('C_{n}', 'a proper rotation by 360°/n about an axis.'),
        ('σ', 'a reflection: σ_{h} perpendicular to the principal axis, σ_{v} containing it, σ_{d} bisecting two C_{2} axes.'),
        ('i', 'inversion through a centre: every point (x, y, z) goes to (−x, −y, −z).'),
        ('S_{n}', 'an improper rotation: rotate by 360°/n, then reflect through the perpendicular plane. S_{1} = σ and S_{2} = i.')]

# molecule, symmetry elements present (beyond E)
HASEL = [('H_{2}O', ['C_{2}', 'σ_{v}'], ['i', 'S_{4}', 'C_{3}', 'σ_{h}']),
         ('NH_{3}', ['C_{3}', 'σ_{v}'], ['i', 'C_{2}', 'σ_{h}', 'S_{4}']),
         ('CH_{4}', ['C_{3}', 'C_{2}', 'S_{4}', 'σ_{d}'], ['i', 'σ_{h}', 'C_{4}']),
         ('SF_{6}', ['C_{4}', 'C_{3}', 'C_{2}', 'i', 'S_{4}', 'σ_{h}', 'σ_{d}'], []),
         ('benzene', ['C_{6}', 'C_{3}', 'C_{2}', 'i', 'σ_{h}', 'σ_{v}', 'S_{6}'], ['S_{4}']),
         ('CO_{2}', ['C_{∞}', 'C_{2}', 'i', 'σ_{h}', 'σ_{v}'], ['S_{4}']),
         ('XeF_{4}', ['C_{4}', 'C_{2}', 'i', 'S_{4}', 'σ_{h}', 'σ_{v}'], ['C_{3}']),
         ('BF_{3}', ['C_{3}', 'C_{2}', 'σ_{h}', 'σ_{v}', 'S_{3}'], ['i', 'S_{4}']),
         ('trans-1,2-dichloroethene', ['C_{2}', 'i', 'σ_{h}'], ['C_{3}', 'S_{4}', 'σ_{v}']),
         ('H_{2}O_{2}', ['C_{2}'], ['i', 'σ_{h}', 'σ_{v}', 'S_{4}', 'C_{3}'])]

MODES = [('H_{2}O', 'C_{2v}', 3, '2A_{1} + B_{1}', 3, 3, 'All three modes are both IR and Raman active, because every irrep here spans both a linear and a quadratic function.'),
         ('CO_{2}', 'D_{∞h}', 4, 'σ_{g}^{+} + σ_{u}^{+} + π_{u}', 3, 1, 'Mutual exclusion applies: the symmetric stretch is Raman-only and the other three modes are IR-only.'),
         ('NH_{3}', 'C_{3v}', 6, '2A_{1} + 2E', 6, 6, 'A_{1} spans z and E spans (x, y), so every mode is both IR and Raman active.'),
         ('SF_{6}', 'O_{h}', 15, 'A_{1g} + E_{g} + 2T_{1u} + T_{2g} + T_{2u}', 6, 6, 'Only the two T_{1u} modes are IR active and only A_{1g}, E_{g} and T_{2g} are Raman active: mutual exclusion again.'),
         ('CH_{4}', 'T_{d}', 9, 'A_{1} + E + 2T_{2}', 6, 9, 'There is no centre of inversion, so the two T_{2} modes are active in both.'),
         ('BF_{3}', 'D_{3h}', 6, 'A_{1}′ + A_{2}″ + 2E′', 5, 5, 'A_{1}′ is Raman-only and A_{2}″ IR-only; the E′ pairs are active in both.')]

# ---------- figures ----------
def fig_elements():
    s = txt(20, 22, 'Symmetry elements of water and ammonia', 'ti', 'start')
    # water
    ox, oy = 150, 130
    s += ln(ox, oy - 70, ox, oy + 70, 'dash', ' style="stroke:#a78bfa;stroke-dasharray:5 4"') + txt(ox + 14, oy - 70, 'C_{2}', 'sm', 'start')
    s += '<ellipse cx="%d" cy="%d" rx="18" ry="74" fill="rgba(56,189,248,.12)" stroke="#38bdf8" stroke-dasharray="4 3"/>' % (ox, oy)
    s += '<ellipse cx="%d" cy="%d" rx="78" ry="16" fill="none" stroke="#34d399" stroke-dasharray="4 3" transform="rotate(-72 %d %d)"/>' % (ox, oy, ox, oy)
    s += ln(ox, oy, ox - 48, oy + 38, 'b2') + ln(ox, oy, ox + 48, oy + 38, 'b2')
    s += circ(ox, oy, 15, 'rgba(251,113,133,.2)', '#fb7185') + txt(ox, oy + 4, 'O', 'sm')
    s += circ(ox - 48, oy + 38, 12, 'rgba(96,165,250,.2)', '#60a5fa') + txt(ox - 48, oy + 42, 'H', 'sm')
    s += circ(ox + 48, oy + 38, 12, 'rgba(96,165,250,.2)', '#60a5fa') + txt(ox + 48, oy + 42, 'H', 'sm')
    s += txt(150, 232, 'H_{2}O: E, C_{2}, σ_{v}(xz), σ_{v}′(yz) → C_{2v}', 'sm')
    # ammonia
    nx, ny = 470, 136
    s += ln(nx, ny - 76, nx, ny + 60, 'dash', ' style="stroke:#a78bfa;stroke-dasharray:5 4"') + txt(nx + 14, ny - 70, 'C_{3}', 'sm', 'start')
    s += '<ellipse cx="%d" cy="%d" rx="16" ry="74" fill="rgba(56,189,248,.12)" stroke="#38bdf8" stroke-dasharray="4 3"/>' % (nx, ny)
    for dx, dy in [(0, 52), (-46, 20), (46, 20)]:
        s += ln(nx, ny - 14, nx + dx, ny + dy, 'b2')
        s += circ(nx + dx, ny + dy, 12, 'rgba(96,165,250,.2)', '#60a5fa') + txt(nx + dx, ny + dy + 4, 'H', 'sm')
    s += circ(nx, ny - 14, 15, 'rgba(251,113,133,.2)', '#fb7185') + txt(nx, ny - 10, 'N', 'sm')
    s += txt(470, 232, 'NH_{3}: E, 2C_{3}, 3σ_{v} → C_{3v}', 'sm')
    s += txt(330, 262, 'An element is the axis or plane; an operation is the act of using it. The C_{3} axis of ammonia', 'sm')
    s += txt(330, 280, 'generates two operations (C_{3} and C_{3}²), so the group C_{3v} has order 6.', 'sm')
    return svg(660, 292, 'Symmetry elements', s)

def fig_flow():
    s = txt(20, 22, 'Assigning a point group', 'ti', 'start')
    steps = [(54, 'Linear?', 'yes → has i? D_{∞h} : C_{∞v}'),
             (102, 'Two or more C_{n} with n > 2?', 'yes → T_{d}, O_{h} or I_{h}'),
             (150, 'Any C_{n} at all?', 'no → has σ? C_{s} : has i? C_{i} : C_{1}'),
             (198, 'n C_{2} axes perpendicular to the principal C_{n}?', 'yes → D groups, no → C groups'),
             (246, 'In D: σ_{h}? D_{nh}. n σ_{d}? D_{nd}. Neither? D_{n}', ''),
             (294, 'In C: σ_{h}? C_{nh}. n σ_{v}? C_{nv}. Neither? C_{n}', '')]
    for i, (y, q, a) in enumerate(steps):
        s += '<rect x="40" y="%d" width="300" height="32" rx="8" fill="rgba(167,139,250,.14)"/>' % (y - 22)
        s += txt(190, y, q, 'sm')
        if a: s += txt(360, y, a, 'sm', 'start')
        if i: s += arrow(190, y - 38, 190, y - 26, 'b2', '#a78bfa', 5)
    s += txt(330, 336, 'Work down the list and stop at the first yes. Finding the highest-order rotation axis first', 'sm')
    s += txt(330, 354, 'saves most of the trouble; after that, look for perpendicular C_{2} axes, then planes.', 'sm')
    return svg(660, 366, 'Point group flow chart', s)

def fig_table():
    classes, irreps, h = G['C_{2v}']
    s = txt(20, 22, 'The C_{2v} character table, and what each column is for', 'ti', 'start')
    x0, w = 150, 84
    s += txt(70, 70, 'C_{2v}', 'at')
    for j, (lab, order) in enumerate(classes):
        s += txt(x0 + j * w, 70, lab, 'at')
    s += txt(x0 + 4 * w + 30, 70, 'functions', 'at', 'start')
    s += ln(40, 82, 620, 82, 'b2', ' style="stroke:#a78bfa"')
    for i, (name, ch, fn) in enumerate(irreps):
        y = 108 + i * 32
        s += txt(70, y, name, 'at')
        for j, c in enumerate(ch):
            s += txt(x0 + j * w, y, '%+d' % c if c < 0 else '%d' % c, 'sm')
        s += txt(x0 + 4 * w + 30, y, fn, 'sm', 'start')
    s += txt(330, 268, 'A capital letter gives the degeneracy (A and B are singly degenerate, E doubly, T triply);', 'sm')
    s += txt(330, 286, 'A is symmetric under the principal rotation and B antisymmetric. The last column is the', 'sm')
    s += txt(330, 304, 'working part: x, y and z mark infrared activity and the quadratic terms mark Raman activity.', 'sm')
    return svg(660, 316, 'C2v character table', s)

def fig_salc():
    from icfig import orb as _o
    s = txt(20, 22, 'SALCs and the MO diagram of water', 'ti', 'start')
    s += txt(40, 56, 'The two H 1s orbitals combine first:', 'sm', 'start')
    for cx, lab, signs in [(110, 'a_{1} (in phase)', ('+', '+')), (268, 'b_{1} (out of phase)', ('+', '−'))]:
        s += circ(cx - 24, 100, 14, 'rgba(96,165,250,.45)' if signs[0] == '+' else 'rgba(244,63,94,.45)', '#60a5fa')
        s += circ(cx + 24, 100, 14, 'rgba(96,165,250,.45)' if signs[1] == '+' else 'rgba(244,63,94,.45)', '#60a5fa')
        s += txt(cx - 24, 104, signs[0], 'sm') + txt(cx + 24, 104, signs[1], 'sm') + txt(cx, 136, lab, 'sm')
    s += txt(40, 174, 'Each one then meets the oxygen orbital of matching symmetry:', 'sm', 'start')
    s += txt(40, 196, 'a_{1} with O 2s and 2p_{z}, b_{1} with O 2p_{x}.', 'sm', 'start')
    s += txt(40, 218, 'O 2p_{y} is b_{2} and has no partner at all.', 'sm', 'start')
    for y, k, lab in [(78, 0, '3a_{1}*, 2b_{1}* (empty)'), (118, 2, '1b_{2} (lone pair)'), (156, 2, '2a_{1} (lone pair)'),
                      (196, 2, '1b_{1} (bonding)'), (234, 2, '1a_{1} (bonding)')]:
        s += _o(430, y, k, lab, 34, None, 'right')
    s += txt(430, 264, 'two bonds + two inequivalent lone pairs', 'sm')
    s += txt(330, 296, 'Symmetry does the work: an oxygen orbital can only interact with a hydrogen combination', 'sm')
    s += txt(330, 314, 'carrying the same label. The lone pairs come out inequivalent, not as matching "rabbit', 'sm')
    s += txt(330, 332, 'ears", and photoelectron spectra show exactly those two different energies.', 'sm')
    return svg(660, 344, 'SALCs of water', s)

def fig_modes():
    s = txt(20, 22, 'Normal modes, infrared and Raman', 'ti', 'start')
    def tri(cx, cy, arrows, lab, act):
        t = ln(cx, cy, cx - 36, cy + 30, 'b2') + ln(cx, cy, cx + 36, cy + 30, 'b2')
        t += circ(cx, cy, 13, 'rgba(251,113,133,.2)', '#fb7185') + txt(cx, cy + 4, 'O', 'sm')
        t += circ(cx - 36, cy + 30, 11, 'rgba(96,165,250,.2)', '#60a5fa') + circ(cx + 36, cy + 30, 11, 'rgba(96,165,250,.2)', '#60a5fa')
        t += txt(cx - 36, cy + 34, 'H', 'sm') + txt(cx + 36, cy + 34, 'H', 'sm')
        for (x0, y0, x1, y1) in arrows: t += arrow(cx + x0, cy + y0, cx + x1, cy + y1, 'b2', '#fbbf24', 5)
        t += txt(cx, cy + 66, lab, 'sm') + txt(cx, cy + 84, act, 'sm')
        return t
    s += tri(110, 78, [(-48, 44, -62, 58), (48, 44, 62, 58)], 'symmetric stretch (A_{1})', 'IR and Raman')
    s += tri(330, 78, [(-48, 44, -62, 58), (48, 44, 34, 30)], 'antisymmetric stretch (B_{1})', 'IR and Raman')
    s += tri(550, 78, [(-48, 44, -34, 52), (48, 44, 34, 52)], 'bend (A_{1})', 'IR and Raman')
    s += ln(40, 200, 620, 200, 'b2', ' style="stroke:#334155"')
    def lin(cx, cy, arrows, lab, act):
        t = ln(cx - 56, cy, cx + 56, cy, 'b2')
        for dx, col, el in [(-56, '#60a5fa', 'O'), (0, '#fb7185', 'C'), (56, '#60a5fa', 'O')]:
            t += circ(cx + dx, cy, 13, 'rgba(96,165,250,.2)' if el == 'O' else 'rgba(251,113,133,.2)', col) + txt(cx + dx, cy + 4, el, 'sm')
        for (x0, y0, x1, y1) in arrows: t += arrow(cx + x0, cy + y0, cx + x1, cy + y1, 'b2', '#fbbf24', 5)
        t += txt(cx, cy + 44, lab, 'sm') + txt(cx, cy + 62, act, 'sm')
        return t
    s += lin(150, 240, [(-74, 0, -92, 0), (74, 0, 92, 0)], 'symmetric stretch (σ_{g}^{+})', 'Raman only')
    s += lin(380, 240, [(-74, 0, -92, 0), (74, 0, 58, 0)], 'antisymmetric stretch (σ_{u}^{+})', 'IR only')
    s += lin(580, 240, [(0, -18, 0, -34), (-56, 16, -56, 30), (56, 16, 56, 30)], 'bend (π_{u}, doubly degenerate)', 'IR only')
    s += txt(330, 346, 'Water has no centre of inversion, so every mode can be both IR and Raman active. CO_{2} has', 'sm')
    s += txt(330, 364, 'one, so the rule of mutual exclusion applies: no mode is active in both techniques.', 'sm')
    return svg(660, 376, 'Normal modes of water and carbon dioxide', s)

def lesson():
    return md('''
Symmetry is the bookkeeping that makes the rest of inorganic chemistry tractable. Once a molecule is assigned to a **point group**, a published table tells you which orbitals can combine, whether the molecule can be polar or chiral, how many infrared bands to expect and which d orbitals are degenerate. Nothing in this chapter needs new chemistry: it needs care.

## 1. Symmetry elements and operations

An **element** is the geometric object (an axis, a plane, a point); an **operation** is the act of using it. Five kinds exist.
''') + table(['Element', 'What it does'], [[e, d] for e, d in ELEM]) + md('''
Some conventions that save errors: the **principal axis** is the C<sub>n</sub> of highest n, and is taken as z. A C<sub>n</sub> axis generates n − 1 distinct rotation operations plus E. S<sub>1</sub> is the same as σ and S<sub>2</sub> is the same as i, so those two are never listed separately. A molecule with a C<sub>n</sub> axis and a perpendicular C<sub>2</sub> actually has n of those C<sub>2</sub> axes.
''') + fig(fig_elements(), 'Water and ammonia, with the axis and planes drawn in.') + md('''
The full set of operations for a molecule forms a mathematical **group**: the product of any two operations is another member, there is an identity, every operation has an inverse, and the products are associative. The **order** h is the number of operations, and it is the number you divide by in the reduction formula.

## 2. Assigning a point group

Work through the questions in order and stop at the first yes.
''') + fig(fig_flow(), 'The standard flow chart. Mis-assignments almost always come from missing a perpendicular C_{2} axis.') + table(['Point group', 'Examples', 'What to look for'],
             [['C_{1}', 'CHFClBr', 'no symmetry at all'],
              ['C_{s}', 'NOCl, CH_{2}ClF', 'one mirror plane only'],
              ['C_{2v}', 'H_{2}O, SO_{2}, SF_{4}, ClF_{3}', 'C_{2} plus two planes containing it'],
              ['C_{3v}', 'NH_{3}, CHCl_{3}, POCl_{3}', 'C_{3} plus three vertical planes'],
              ['C_{∞v}', 'HCl, HCN, OCS', 'linear, no centre'],
              ['D_{3h}', 'BF_{3}, PCl_{5}, CO_{3}^{2−}', 'C_{3}, three C_{2}, σ_{h}'],
              ['D_{4h}', 'XeF_{4}, [PtCl_{4}]^{2−}', 'square planar'],
              ['D_{∞h}', 'CO_{2}, N_{2}, XeF_{2}', 'linear with a centre'],
              ['D_{3d}', 'staggered ethane, chair cyclohexane', 'C_{3}, three C_{2}, σ_{d} but no σ_{h}'],
              ['T_{d}', 'CH_{4}, SO_{4}^{2−}, Ni(CO)_{4}, P_{4}', 'four C_{3} axes, order 24'],
              ['O_{h}', 'SF_{6}, [Co(NH_{3})_{6}]^{3+}', 'three C_{4} and four C_{3}, order 48'],
              ['I_{h}', 'C_{60}, [B_{12}H_{12}]^{2−}', 'six C_{5} axes, order 120']]) + md('''
## 3. Two instant payoffs

**Polarity.** A molecule can have a permanent dipole only if the dipole vector survives every operation of the group. That restricts polarity to **C<sub>1</sub>, C<sub>s</sub>, C<sub>n</sub> and C<sub>nv</sub>** (including C<sub>∞v</sub>). Any D group, any group with i, and T<sub>d</sub>, O<sub>h</sub> and I<sub>h</sub> are non-polar. This is why OCS is polar and CO<sub>2</sub> is not.

**Chirality.** A molecule is chiral if it cannot be superimposed on its mirror image, which happens exactly when it has **no improper axis S<sub>n</sub>** of any kind, remembering that σ = S<sub>1</sub> and i = S<sub>2</sub>. So only **C<sub>1</sub>, C<sub>n</sub> and D<sub>n</sub>** can be chiral. [Co(en)<sub>3</sub>]<sup>3+</sup> is D<sub>3</sub>, and Alfred Werner resolved it into enantiomers in 1911, which settled the structure of coordination compounds.

## 4. Character tables

A **character table** lists, for each **irreducible representation** (irrep) of the group, how a function behaves under each class of operations. A character of +1 means symmetric, −1 antisymmetric, and a number larger than 1 marks a degenerate set.
''') + fig(fig_table(), 'C_{2v} in full. Every inorganic chemist ends up knowing this one by heart.') + md('''
Reading the labels: **A** is symmetric under the principal rotation and **B** antisymmetric; **E** is a doubly degenerate pair and **T** a triply degenerate set (so an E irrep has character 2 under E and a T irrep has 3). Subscripts **g** (*gerade*) and **u** (*ungerade*) say whether the function survives inversion, and are present only in groups that contain i. Primes mark behaviour under σ<sub>h</sub>.

The last two columns are what you actually use: **x, y, z** mark the irreps that are infrared active, and the **quadratic functions** (x<sup>2</sup>, xy, …) mark the Raman-active ones. The d orbitals appear here too, which is how Chapter 8 gets t<sub>2g</sub> and e<sub>g</sub> straight out of the O<sub>h</sub> table.

## 5. Reducible representations

Most real problems start with a set of objects (the hydrogen 1s orbitals, the M–L stretches, the 3N Cartesian displacements) that is not an irrep. Build the **reducible representation** Γ by counting, for each operation, how many objects stay **in place** (contributing +1 each, or the appropriate ±1 for a vector), then split Γ into irreps with the **reduction formula**:

n<sub>i</sub> = (1/h) Σ<sub>R</sub> g(R) χ(R) χ<sub>i</sub>(R)

where h is the order of the group, g(R) the number of operations in that class, χ(R) the reducible character and χ<sub>i</sub>(R) the irreducible one.
''') + ex('Reduce a representation', 'In C_{2v}, Γ has characters (E, C_{2}, σ_{v}, σ_{v}′) = (4, 0, 2, 2). What irreps does it contain?',
    'h = 4 and every class has one operation. n(A_{1}) = ¼[4(1) + 0(1) + 2(1) + 2(1)] = **2**. n(A_{2}) = ¼[4 + 0 − 2 − 2] = **0**. n(B_{1}) = ¼[4 − 0 + 2 − 2] = **1**. n(B_{2}) = ¼[4 − 0 − 2 + 2] = **1**. So Γ = 2A_{1} + B_{1} + B_{2}, and as a check the dimensions add to 4.') + md('''
Applied to the ligand σ orbitals of an octahedral complex, the same procedure gives Γ<sub>σ</sub> = a<sub>1g</sub> + e<sub>g</sub> + t<sub>1u</sub>, which is the whole starting point of ligand field theory.

## 6. SALCs and molecular orbitals

A **symmetry-adapted linear combination** is a combination of outer-atom orbitals that transforms as one irrep. Only then can it be matched with a central-atom orbital of the same label: everything else has zero overlap by symmetry.
''') + fig(fig_salc(), 'Water in the molecular orbital picture. The two lone pairs are inequivalent, which photoelectron spectroscopy confirms.') + md('''
## 7. Vibrational spectroscopy

A non-linear molecule of N atoms has **3N − 6** vibrational modes (3N − 5 if linear). Take Γ for all 3N Cartesian displacements, subtract the irreps of translation (x, y, z) and rotation (R<sub>x</sub>, R<sub>y</sub>, R<sub>z</sub>), and the rest are the vibrations.

A mode is **infrared active** if its irrep spans x, y or z (its dipole changes) and **Raman active** if its irrep spans a quadratic function (its polarizability changes).
''') + fig(fig_modes(), 'Water: three modes, all active in both. Carbon dioxide: four modes, none active in both.') + md('''
The **rule of mutual exclusion** follows immediately: in a molecule with a centre of inversion, x, y, z are always u and the quadratic functions are always g, so **no mode can be both IR and Raman active**. Comparing the two spectra is therefore a direct test for a centre of symmetry, and it is how the structures of N<sub>2</sub>O<sub>4</sub>, B<sub>2</sub>H<sub>6</sub> and many metal carbonyls were settled.
''') + table(['Molecule', 'Point group', 'Vibrational modes', 'Irreps'],
             [[m[0], m[1], str(m[2]), m[3]] for m in MODES]) + md('''
Counting carbonyl stretches is the most common exam use. *cis*-M(CO)<sub>2</sub>L<sub>4</sub> (C<sub>2v</sub>) shows **two** CO bands, while *trans*-M(CO)<sub>2</sub>L<sub>4</sub> (D<sub>4h</sub>) shows **one**, because the symmetric stretch of the trans isomer has no dipole change. A single glance at an infrared spectrum assigns the isomer.

## 8. Common mistakes

- Missing the perpendicular C<sub>2</sub> axes and calling a D group a C group.
- Forgetting that σ = S<sub>1</sub> and i = S<sub>2</sub>, so a molecule with a mirror plane is never chiral.
- Thinking a molecule with polar bonds must be polar. Only the point group decides.
- Using the wrong order h in the reduction formula, or forgetting the class sizes g(R).
- Treating water's two lone pairs as equivalent. Symmetry says one is a<sub>1</sub> and the other b<sub>2</sub>.
- Claiming a mode is "IR inactive because it is symmetric". Check the character table: the test is whether the irrep spans x, y or z.

## 9. Check yourself

- Assign point groups to SF<sub>4</sub>, XeF<sub>4</sub>, PF<sub>5</sub> and *trans*-N<sub>2</sub>F<sub>2</sub>.
- Which of those can be polar? Which can be chiral?
- How many vibrational modes does SF<sub>6</sub> have, and how many IR bands?
- Reduce Γ = (6, 0, 2, 4) in C<sub>2v</sub>.
- How many CO stretching bands distinguish *fac*- from *mer*-M(CO)<sub>3</sub>L<sub>3</sub>?

## Summary

Five kinds of symmetry element (E, C<sub>n</sub>, σ, i, S<sub>n</sub>) generate the operations that make up a point group, assigned by a short flow chart. The group alone decides whether a molecule can be polar (C<sub>1</sub>, C<sub>s</sub>, C<sub>n</sub>, C<sub>nv</sub> only) or chiral (C<sub>1</sub>, C<sub>n</sub>, D<sub>n</sub> only). Character tables list how functions behave under each class, with x, y, z marking infrared activity and the quadratic functions marking Raman activity. Any set of orbitals or displacements gives a reducible representation, split into irreps by n<sub>i</sub> = (1/h)Σg(R)χ(R)χ<sub>i</sub>(R); the results are the SALCs used to build molecular orbitals and the normal modes used to read a vibrational spectrum, where the rule of mutual exclusion detects a centre of inversion.
''')

CARDS = [('Symmetry element vs operation', 'The element is the axis or plane; the operation is the act of using it.'),
         ('The five elements', 'E, C_{n}, σ (h, v, d), i, S_{n}.'),
         ('S_{1} and S_{2}', 'S_{1} = σ and S_{2} = i, so neither is listed separately.'),
         ('Principal axis', 'The C_{n} of highest n; it defines z.'),
         ('Order h', 'The number of operations in the group; it is the divisor in the reduction formula.'),
         ('Polar point groups', 'Only C_{1}, C_{s}, C_{n} and C_{nv} (including C_{∞v}).'),
         ('Chiral point groups', 'Only C_{1}, C_{n} and D_{n}: no improper axis of any kind.'),
         ('C_{2v}', 'E, C_{2}, two σ_{v}: H_{2}O, SO_{2}, SF_{4}, ClF_{3}.'),
         ('C_{3v}', 'E, 2C_{3}, 3σ_{v}: NH_{3}, CHCl_{3}, POCl_{3}.'),
         ('D_{3h}', 'C_{3}, 3C_{2}, σ_{h}: BF_{3}, PCl_{5}, CO_{3}^{2−}.'),
         ('D_{4h}', 'Square planar: XeF_{4}, [PtCl_{4}]^{2−}.'),
         ('D_{∞h} vs C_{∞v}', 'Linear with a centre (CO_{2}, N_{2}) against linear without (HCl, OCS).'),
         ('T_{d}', 'Order 24: CH_{4}, SO_{4}^{2−}, Ni(CO)_{4}, P_{4}.'),
         ('O_{h}', 'Order 48: SF_{6}, [Co(NH_{3})_{6}]^{3+}.'),
         ('A vs B', 'A is symmetric under the principal rotation, B antisymmetric.'),
         ('E and T labels', 'Doubly and triply degenerate; their character under E is 2 and 3.'),
         ('g and u', 'Gerade survives inversion, ungerade changes sign; only in groups containing i.'),
         ('Reduction formula', 'n_{i} = (1/h) Σ g(R) χ(R) χ_{i}(R).'),
         ('SALC', 'A combination of outer-atom orbitals transforming as one irrep; only then can it mix with a central orbital.'),
         ('Γ_{σ} for octahedral ligands', 'a_{1g} + e_{g} + t_{1u}: the basis of ligand field theory.'),
         ('Mode count', '3N − 6 vibrations, or 3N − 5 if linear.'),
         ('IR active', 'The mode’s irrep spans x, y or z (the dipole changes).'),
         ('Raman active', 'The mode’s irrep spans a quadratic function (the polarizability changes).'),
         ('Rule of mutual exclusion', 'With a centre of inversion, no mode is both IR and Raman active.'),
         ('CO stretches', 'cis-M(CO)_{2}L_{4} gives two bands, trans-M(CO)_{2}L_{4} only one.')]

CONCEPT = [
    ('Which point groups can have a permanent dipole moment?', 'C_{1}, C_{s}, C_{n} and C_{nv}',
     ['Any group without a centre of inversion', 'Only C_{1}', 'All C and D groups'],
     'The dipole vector has to survive every operation. A perpendicular C_{2} or a σ_{h} reverses it, so every D group is non-polar, and so are T_{d}, O_{h} and I_{h}.'),
    ('What makes a molecule chiral in symmetry terms?', 'It has no improper axis S_{n}, remembering that σ = S_{1} and i = S_{2}',
     ['It has no C_{2} axis', 'It has at least one asymmetric carbon', 'It belongs to a D group'],
     'Only C_{1}, C_{n} and D_{n} qualify. [Co(en)_{3}]^{3+} is D_{3} and was resolved by Werner, which proved that octahedral complexes really are octahedral.'),
    ('Why is CO_{2} not polar while OCS is?', 'CO_{2} is D_{∞h} and has a centre of inversion; OCS is C_{∞v} and does not',
     ['The C=O bonds of CO_{2} are not polar', 'OCS is bent', 'Sulfur is less electronegative than oxygen, so the bonds cancel'],
     'Both are linear, and both have polar bonds, but only the symmetrical one cancels. The point group settles it immediately.'),
    ('What does the rule of mutual exclusion tell you?',
     'If no vibrational mode is active in both IR and Raman, the molecule has a centre of inversion',
     ['A molecule can be studied by only one of the two techniques', 'IR and Raman always give the same bands',
      'Only linear molecules show Raman spectra'],
     'With i present, x, y and z are u while the quadratic functions are g, so no irrep carries both. Comparing spectra is a direct structural test.'),
    ('How many vibrational modes does a non-linear molecule of N atoms have?', '3N − 6',
     ['3N', '3N − 5', '3N − 3'],
     'Three of the 3N degrees of freedom are translations and three are rotations. A linear molecule has only two rotations, so it keeps 3N − 5.'),
    ('In the reduction formula, what is g(R)?', 'The number of operations in that class',
     ['The order of the group', 'The character of the reducible representation',
      'The degeneracy of the irrep'],
     'In C_{3v} the class 2C_{3} has g = 2 and 3σ_{v} has g = 3, and h = 1 + 2 + 3 = 6. Forgetting g is the commonest arithmetic slip in the whole chapter.'),
    ('Why can an oxygen 2p_{y} orbital in water not bond to the hydrogens?',
     'No combination of the two hydrogen 1s orbitals transforms as b_{2}',
     ['It is too high in energy', 'It points the wrong way in space but could still overlap',
      'It is already full, so it cannot bond'],
     'The two H 1s orbitals give only a_{1} and b_{1} SALCs. The b_{2} oxygen orbital is strictly non-bonding, and it is one of the two inequivalent lone pairs.'),
    ('What is the point group of staggered ethane?', 'D_{3d}',
     ['D_{3h}', 'C_{3v}', 'D_{3}'],
     'Staggered ethane has C_{3}, three perpendicular C_{2} axes and three σ_{d} planes but no σ_{h}, so it is D_{3d} (and it contains i). The eclipsed conformer has σ_{h} and is D_{3h}.'),
    ('How many CO stretching bands does trans-M(CO)_{2}L_{4} show in the infrared?', 'One',
     ['Two', 'Three', 'None'],
     'The two CO groups give a symmetric and an antisymmetric combination; in D_{4h} the symmetric one is a_{1g} with no dipole change, so only the e_{u} mode appears. The cis (C_{2v}) isomer shows two bands.'),
    ('What does a character of −1 mean in a character table?', 'The function changes sign under that operation',
     ['The operation is not present in the group', 'The orbital is empty',
      'The function is doubly degenerate'],
     '+1 means unchanged, −1 means reversed. A character larger than 1 counts the dimension of a degenerate set, so E has 2 and T has 3 under the identity.'),
    ('Why is the subscript g or u absent from the C_{2v} table?', 'C_{2v} has no centre of inversion',
     ['The convention is simply different for C groups', 'C_{2v} molecules are always non-polar',
      'The labels are omitted for brevity'],
     'Gerade and ungerade describe behaviour under i, so they appear only in centrosymmetric groups such as D_{4h}, D_{∞h}, D_{nd}, O_{h} and I_{h}.'),
    ('Γ_{σ} for the six ligand σ orbitals of an octahedral complex reduces to what?', 'a_{1g} + e_{g} + t_{1u}',
     ['t_{2g} + e_{g}', 'a_{1g} + t_{2g} + t_{1u}', '2a_{1g} + 2t_{1u}'],
     'Those three sets match the metal s, d_{z²}/d_{x²−y²} and p orbitals. The metal t_{2g} set finds no ligand partner and stays non-bonding, which is where Δ_{o} comes from.'),
]

def bank(B, n):
    def g_pg(r):
        f, pg, pol, chi, note = r.choice(PG)
        w = [x for x in PGS if x != pg]; r.shuffle(w)
        return mc('What is the point group of %s?' % f, pg, w[:3], '%s: %s.' % (f, note))
    t = B.add('ic6_pg', n, 'Assigning point groups', g_pg, 40); t['rush'] = True

    def g_pol(r):
        f, pg, pol, chi, note = r.choice(PG)
        return mc('Can %s (point group %s) be polar?' % (f, pg), 'yes' if pol else 'no',
                  ['no' if pol else 'yes', 'only in a polar solvent', 'only if it is also chiral'],
                  'A molecule can be polar only in C_{1}, C_{s}, C_{n} or C_{nv}. %s is %s, so the answer is %s.'
                  % (f, pg, 'yes' if pol else 'no'))
    t = B.add('ic6_polar', n, 'Polarity from the point group', g_pol, 24); t['rush'] = True

    def g_chi(r):
        f, pg, pol, chi, note = r.choice(PG)
        return mc('Can %s (point group %s) be chiral?' % (f, pg), 'yes' if chi else 'no',
                  ['no' if chi else 'yes', 'only at low temperature', 'only if it has a stereocentre'],
                  'Chirality requires the absence of every improper axis (σ = S_{1}, i = S_{2}), so only C_{1}, C_{n} and D_{n} qualify. %s is %s.'
                  % (f, pg))
    B.add('ic6_chiral', n, 'Chirality from the point group', g_chi, 24)

    def g_has(r):
        f, yes, no = r.choice(HASEL)
        if not no: return None
        if r.random() < .5:
            el = r.choice(yes)
            right = 'yes'
        else:
            el = r.choice(no); right = 'no'
        return mc('Does %s have a %s symmetry element?' % (f, el), right, ['no' if right == 'yes' else 'yes',
                  'only in an excited state', 'only if it is planar'],
                  '%s has %s%s.' % (f, ', '.join(yes), (' but no ' + ', '.join(no)) if no else ''))
    B.add('ic6_elements', n, 'Finding symmetry elements', g_has, 20)

    ORD = [('C_{1}', 1, 'E alone'), ('C_{s}', 2, 'E and σ'), ('C_{i}', 2, 'E and i'), ('C_{2}', 2, 'E and C_{2}'),
           ('C_{2v}', 4, 'E, C_{2}, 2σ_{v}'), ('C_{3v}', 6, 'E, 2C_{3}, 3σ_{v}'), ('C_{4v}', 8, 'E, 2C_{4}, C_{2}, 4σ_{v}'),
           ('C_{2h}', 4, 'E, C_{2}, σ_{h}, i'), ('D_{3}', 6, 'E, 2C_{3}, 3C_{2}'), ('D_{2h}', 8, 'E, 3C_{2}, i, 3σ'),
           ('D_{3h}', 12, 'E, 2C_{3}, 3C_{2}, σ_{h}, 2S_{3}, 3σ_{v}'), ('D_{4h}', 16, 'twice the order of C_{4v}'),
           ('D_{3d}', 12, 'E, 2C_{3}, 3C_{2}, i, 2S_{6}, 3σ_{d}'), ('D_{6h}', 24, 'benzene'),
           ('T_{d}', 24, 'E, 8C_{3}, 3C_{2}, 6S_{4}, 6σ_{d}'), ('O_{h}', 48, 'twice the order of T_{d}'),
           ('I_{h}', 120, 'the icosahedral group of C_{60}')]
    def g_order(r):
        g, h, why = r.choice(ORD)
        return fill('What is the order h of the point group %s?' % g, [h],
                    'Count the operations (%s): h = %d.' % (why, h), u='operations', tol=1e-9)
    B.add('ic6_order', n, 'Order of a point group', g_order, 17)

    def g_char(r):
        g = r.choice(list(G))
        classes, irreps, h = G[g]
        name, ch, fn = r.choice(irreps)
        j = r.randrange(len(classes))
        right = ch[j]
        w = list(dict.fromkeys([x for x in [right + 1, right - 1, -right, right + 2, 0, 1] if x != right]))[:3]
        return mc('In the %s character table, what is the character of %s under %s?' % (g, name, classes[j][0]),
                  str(right), [str(x) for x in w],
                  'The %s row reads %s, so under %s the character is %d. %s'
                  % (name, ' '.join(str(c) for c in ch), classes[j][0], right,
                     'Under E the character gives the degeneracy.' if j == 0 else ''))
    B.add('ic6_char', n, 'Reading a character table', g_char, 30)

    def g_reduce(r):
        g = r.choice(['C_{2v}', 'C_{3v}', 'D_{3h}', 'T_{d}'])
        classes, irreps, h = G[g]
        counts = []
        for name, ch, fn in irreps:
            k = r.choice([0, 0, 1, 1, 2])
            if k: counts.append((name, k))
        if not counts or sum(k for _, k in counts) > 4: return None
        gamma = build(g, counts)
        if gamma[0] > 9: return None
        red = reduce_rep(g, gamma)
        ask = r.choice([x for x in red])
        return fill('In %s, a reducible representation has characters (%s) = (%s). How many times does %s appear?'
                    % (g, ', '.join(l for l, o in classes), ', '.join(str(x) for x in gamma), ask[0]), [ask[1]],
                    'n = (1/%d)[%s] = %d. The full reduction is %s.'
                    % (h, ' + '.join('%d(%d)(%d)' % (o, gamma[i], dict((nm, c) for nm, c, f in irreps)[ask[0]][i]) for i, (l, o) in enumerate(classes)),
                       ask[1], ' + '.join('%d%s' % (k, nm) if k > 1 else nm for nm, k in red if k)),
                    u='times', tol=1e-9)
    B.add('ic6_reduce', n, 'The reduction formula', g_reduce, 24, lv=2)

    def g_modes(r):
        f, pg, nm, irr, ira, ram, note = r.choice(MODES)
        which = r.choice(['modes', 'ir', 'raman'])
        if which == 'modes':
            return fill('How many vibrational modes does %s have?' % f, [nm],
                        '%s. Use 3N − 6 (or 3N − 5 if linear); the modes span %s.' % (note, irr), u='modes', tol=1e-9)
        if which == 'ir':
            return fill('How many of the vibrational modes of %s are infrared active, counting degenerate pairs once each?' % f, [ira],
                        '%s' % note, u='modes', tol=1e-9)
        return fill('How many vibrational modes of %s are Raman active, counting degenerate sets once each?' % f, [ram],
                    '%s' % note, u='modes', tol=1e-9)
    B.add('ic6_modes', n, 'Counting vibrational modes', g_modes, 18, lv=2)

    def g_mutual(r):
        f, pg, pol, chi, note = r.choice(PG)
        centro = pg in ('D_{∞h}', 'D_{4h}', 'D_{6h}', 'D_{3d}', 'D_{5d}', 'O_{h}', 'I_{h}', 'C_{2h}')
        return mc('Does the rule of mutual exclusion apply to %s (%s)?' % (f, pg),
                  'yes: no mode can be both IR and Raman active' if centro else 'no: a mode can be active in both',
                  ['no: a mode can be active in both' if centro else 'yes: no mode can be both IR and Raman active',
                   'only for stretching modes', 'only above room temperature'],
                  'The rule applies exactly when the group contains a centre of inversion. %s %s a centre, so %s.'
                  % (pg, 'contains' if centro else 'does not contain', 'the rule applies' if centro else 'it does not'))
    B.add('ic6_mutual', n, 'Mutual exclusion', g_mutual, 20)

    def g_match(r):
        pairs = [('C_{2v}', 'H_{2}O'), ('C_{3v}', 'NH_{3}'), ('D_{3h}', 'BF_{3}'), ('D_{4h}', 'XeF_{4}'),
                 ('T_{d}', 'CH_{4}'), ('O_{h}', 'SF_{6}'), ('D_{∞h}', 'CO_{2}'), ('C_{∞v}', 'HCN'),
                 ('D_{3d}', 'staggered ethane'), ('I_{h}', 'C_{60}')]
        pick = r.sample(pairs, 4)
        return match('Match each point group with a molecule that belongs to it.', [p[0] for p in pick], [p[1] for p in pick],
                     'Work through the flow chart for each: ' + ', '.join('%s → %s' % p for p in pick) + '.')
    B.add('ic6_match', n, 'Match the point group', g_match, 18)

    def g_con(r):
        q, a, w, e = r.choice(CONCEPT)
        return mc(q, a, w, e)
    B.add('ic6_concept', n, 'Symmetry concepts', g_con, len(CONCEPT))

RANK = []
_r = random.Random('ic6')
for items, e in [(['I_{h}', 'O_{h}', 'T_{d}', 'D_{4h}'], 'Orders 120 > 48 > 24 > 16.'),
                 (['O_{h}', 'D_{3h}', 'C_{3v}', 'C_{2v}'], 'Orders 48 > 12 > 6 > 4.')]:
    for _ in range(2): RANK.append(rank('misc', 'Order these point groups by their order h, largest first.', items, e, _r))
RANK.append(rank('misc', 'Order these molecules by number of vibrational modes, most first.',
                 ['SF_{6}', 'CH_{4}', 'NH_{3}', 'H_{2}O'], '15, 9, 6 and 3 modes: 3N − 6 in each case.', _r))
RANK.append(rank('misc', 'Order these molecules by the order n of their highest proper rotation axis, highest first.',
                 ['benzene', 'C_{60}', 'XeF_{4}', 'NH_{3}'],
                 'Benzene has C_{6}, C_{60} has C_{5} (six of them), XeF_{4} has C_{4} and NH_{3} has C_{3}.', _r))
RANK.append(rank('misc', 'Order by number of IR-active CO stretching bands, most first.',
                 ['cis-M(CO)_{4}L_{2}', 'fac-M(CO)_{3}L_{3}', 'cis-M(CO)_{2}L_{4}', 'trans-M(CO)_{2}L_{4}'],
                 'Four, two, two and one; the higher the symmetry, the fewer the bands, and the trans isomer’s symmetric stretch is silent.', _r))
