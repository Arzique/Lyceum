import random
from common import md, fig, ex, table, txt, ln, svg, arrow, circ, rect, Plot, bars, mc, fill, multi, match, num_choices, rank, drill, COL
from icfig import level, orb, tie

CH = dict(n=2, short='MO Theory', title='Molecular Orbital Theory and Diatomic Molecules', color='#60a5fa')

# ---------- MO engine ----------
MIX = [('σ_{2s}', 2, 'b'), ('σ*_{2s}', 2, 'a'), ('π_{2p}', 4, 'b'), ('σ_{2p}', 2, 'b'), ('π*_{2p}', 4, 'a'), ('σ*_{2p}', 2, 'a')]
NOMIX = [('σ_{2s}', 2, 'b'), ('σ*_{2s}', 2, 'a'), ('σ_{2p}', 2, 'b'), ('π_{2p}', 4, 'b'), ('π*_{2p}', 4, 'a'), ('σ*_{2p}', 2, 'a')]
ONES = [('σ_{1s}', 2, 'b'), ('σ*_{1s}', 2, 'a')]

def fill_mo(nv, slots):
    occ, left = [], nv
    for name, cap, kind in slots:
        k = min(cap, left); left -= k
        occ.append((name, k, cap, kind))
    b = sum(k for _, k, _, kind in occ if kind == 'b')
    a = sum(k for _, k, _, kind in occ if kind == 'a')
    up = 0
    for name, k, cap, kind in occ:
        if cap == 4: up += k if k <= 2 else 4 - k
        else: up += k % 2
    homo = [o for o in occ if o[1] > 0]
    return occ, (b - a) / 2, up, (homo[-1][0] if homo else None)

# formula, name, valence electrons, slot set
SPEC = [
    ('H_{2}^{+}', 'dihydrogen cation', 1, ONES), ('H_{2}', 'dihydrogen', 2, ONES),
    ('He_{2}^{+}', 'dihelium cation', 3, ONES), ('He_{2}', 'dihelium', 4, ONES),
    ('Li_{2}', 'dilithium', 2, MIX), ('Be_{2}', 'diberyllium', 4, MIX),
    ('B_{2}', 'diboron', 6, MIX), ('C_{2}', 'dicarbon', 8, MIX), ('C_{2}^{2−}', 'acetylide', 10, MIX),
    ('N_{2}', 'dinitrogen', 10, MIX), ('N_{2}^{+}', 'dinitrogen cation', 9, MIX), ('N_{2}^{−}', 'dinitrogen anion', 11, MIX),
    ('O_{2}', 'dioxygen', 12, NOMIX), ('O_{2}^{+}', 'dioxygenyl', 11, NOMIX), ('O_{2}^{−}', 'superoxide', 13, NOMIX),
    ('O_{2}^{2−}', 'peroxide', 14, NOMIX), ('F_{2}', 'difluorine', 14, NOMIX), ('F_{2}^{−}', 'difluoride anion', 15, NOMIX),
    ('Ne_{2}', 'dineon', 16, NOMIX),
    ('CO', 'carbon monoxide', 10, MIX), ('CN^{−}', 'cyanide', 10, MIX), ('CN', 'cyanyl radical', 9, MIX),
    ('NO^{+}', 'nitrosonium', 10, MIX), ('NO', 'nitric oxide', 11, MIX), ('NO^{−}', 'nitroxide', 12, MIX),
    ('BN', 'boron nitride (diatomic)', 8, MIX), ('BO', 'boron monoxide', 9, MIX),
]
BYF = {s[0]: s for s in SPEC}
def dat(f):
    s = BYF[f]
    occ, bo, up, homo = fill_mo(s[2], s[3])
    return s, occ, bo, up, homo
def bostr(bo):
    return str(int(bo)) if bo == int(bo) else '%.1f' % bo

# ---------- figures ----------
def _col(x, items, w=34):
    s = ''
    for y, n, lab, side in items: s += orb(x, y, n, lab, w, None, side)
    return s

def fig_h2():
    s = txt(20, 22, 'H_{2}: two 1s orbitals combine', 'ti', 'start')
    s += orb(110, 150, 1, '1s', 30, None, 'left') + orb(330, 150, 1, '1s', 30, None, 'right')
    s += orb(220, 90, 0, 'σ*_{1s} (antibonding, one node)', 36, None, 'right')
    s += orb(220, 206, 2, 'σ_{1s} (bonding)', 36, None, 'right')
    s += tie(125, 150, 202, 90) + tie(125, 150, 202, 206) + tie(315, 150, 238, 90) + tie(315, 150, 238, 206)
    s += txt(110, 240, 'H', 'sm') + txt(330, 240, 'H', 'sm')
    s += txt(330, 268, 'Two atomic orbitals always give two molecular orbitals. The bonding one drops', 'sm')
    s += txt(330, 286, 'a little less than the antibonding one rises, so He_{2} (4 electrons) does not form.', 'sm')
    return svg(660, 298, 'Molecular orbitals of dihydrogen', s)

def _p3(k):
    """three degenerate p orbitals filled by Hund's rule"""
    return [(1 if k >= i + 1 else 0) + (1 if k >= i + 4 else 0) for i in range(3)]

def _diag(cx, nv, slots, title, atoms, ael=(2, 3)):
    """full MO diagram: atomic 2s/2p on both sides, MOs in the middle"""
    s = txt(cx, 26, title, 'at')
    occ, bo, up, homo = fill_mo(nv, slots)
    order = [o[0] for o in occ]
    Y = {'σ*_{2p}': 60, 'π*_{2p}': 96, 'σ_{2p}': 132, 'π_{2p}': 168, 'σ*_{2s}': 226, 'σ_{2s}': 272}
    if slots is NOMIX: Y['σ_{2p}'], Y['π_{2p}'] = 168, 132
    for name, k, cap, kind in occ:
        y = Y[name]
        if cap == 4:
            a = (1 if k >= 1 else 0) + (1 if k >= 3 else 0)
            b = (1 if k >= 2 else 0) + (1 if k >= 4 else 0)
            s += orb(cx - 22, y, a, '', 30) + orb(cx + 22, y, b, '', 30)
            s += txt(cx + 54, y + 4, name, 'sm', 'start')
        else:
            s += orb(cx, y, k, '', 32) + txt(cx + 52, y + 4, name, 'sm', 'start')
    pf = _p3(ael[1])
    for sx in (cx - 150, cx + 150):
        side = 'left' if sx < cx else 'right'
        for i, dx in enumerate((-24, 0, 24)): s += orb(sx + dx, 150, pf[i], '', 20)
        s += txt(sx + (42 if side == 'right' else -42), 154, '2p', 'sm', 'start' if side == 'right' else 'end')
        s += orb(sx, 250, ael[0], '2s', 20, None, side)
    s += txt(cx - 150, 300, atoms[0], 'at') + txt(cx + 150, 300, atoms[1], 'at')
    s += txt(cx, 300, 'bond order %s, %d unpaired' % (bostr(bo), up), 'at')
    return s

def fig_n2():
    s = _diag(330, 10, MIX, 'N_{2}: 10 valence electrons, s–p mixing', ('N', 'N'), (2, 3))
    s += txt(330, 330, 'Mixing pushes σ_{2p} above π_{2p}, so the HOMO of N_{2} is σ_{2p}: a lone pair', 'sm')
    s += txt(330, 348, 'pointing out of the molecule, which is how N_{2} and CO bind to metals.', 'sm')
    return svg(660, 360, 'MO diagram of dinitrogen', s)

def fig_o2():
    s = _diag(330, 12, NOMIX, 'O_{2}: 12 valence electrons, no s–p mixing', ('O', 'O'), (2, 4))
    s += txt(330, 330, "Two electrons sit singly in the degenerate π* pair, so O_{2} is paramagnetic.", 'sm')
    s += txt(330, 348, 'No Lewis structure predicts that; it was molecular orbital theory’s first triumph.', 'sm')
    return svg(660, 360, 'MO diagram of dioxygen', s)

def fig_gap():
    items = [('Li', 1.9), ('Be', 3.4), ('B', 5.7), ('C', 8.7), ('N', 12.4), ('O', 16.5), ('F', 21.5)]
    s = bars(60, 46, 540, 140, items, 25, 'Energy gap between 2s and 2p (eV)', '#60a5fa', '%.1f')
    s += ln(60, 108, 600, 108, 'dash', ' style="stroke:#f43f5e;stroke-dasharray:5 4"')
    s += txt(290, 100, 'mixing swaps the order below here', 'sm')
    s += txt(330, 234, 'The 2s–2p gap widens across the period. For Li_{2} to N_{2} it is small enough that σ_{2s}', 'sm')
    s += txt(330, 252, 'and σ_{2p} mix and swap σ_{2p} above π_{2p}; from O_{2} on, the orbitals stay in the simple order.', 'sm')
    return svg(660, 264, 'The 2s–2p gap and s–p mixing', s)

def fig_co():
    s = txt(20, 22, 'CO: a heteronuclear diatomic', 'ti', 'start')
    for dx, k in zip((-24, 0, 24), _p3(2)): s += orb(140 + dx, 150, k, '', 20)
    s += txt(182, 154, '2p', 'sm', 'start') + orb(140, 248, 2, '2s', 20, None, 'left')
    for dx, k in zip((-24, 0, 24), _p3(4)): s += orb(522 + dx, 182, k, '', 20)
    s += txt(564, 186, '2p', 'sm', 'start') + orb(522, 286, 2, '2s', 20, None, 'right')
    for name, y, k in [('σ*', 70, 0), ('π*', 112, 0), ('σ (HOMO)', 158, 2), ('π', 212, 4), ('σ', 300, 2)]:
        if name in ('π*', 'π'):
            s += orb(308, y, k // 2 if k else 0, '', 28) + orb(352, y, k - k // 2 if k else 0, '', 28)
            s += txt(386, y + 4, name, 'sm', 'start')
        else:
            s += orb(330, y, k, '', 32) + txt(386, y + 4, name, 'sm', 'start')
    s += txt(140, 324, 'C', 'at') + txt(522, 326, 'O', 'at')
    s += txt(330, 324, 'bond order 3', 'at')
    s += txt(330, 352, 'Oxygen is more electronegative, so its orbitals start lower: the bonding MOs are mostly', 'sm')
    s += txt(330, 370, 'oxygen, the antibonding mostly carbon. The HOMO is a carbon-based lone pair, which is', 'sm')
    s += txt(330, 388, 'why CO binds metals through carbon and accepts π back-donation into its π* orbitals.', 'sm')
    return svg(660, 400, 'MO diagram of carbon monoxide', s)

def fig_bolen():
    p = Plot(70, 40, 530, 170, (0.5, 3.5), (90, 160))
    s = p.axes('bond order', 'bond length (pm)', (1, 1.5, 2, 2.5, 3), (100, 120, 140, 160))
    pts = [('F_{2}', 1, 142, 36, 4), ('O_{2}^{2−}', 1, 149, -40, 4), ('B_{2}', 1, 159, 0, -12),
           ('O_{2}^{−}', 1.5, 133, 0, -12), ('C_{2}', 2, 124, -30, -2), ('O_{2}', 2, 121, 30, 8),
           ('O_{2}^{+}', 2.5, 112, -34, 4), ('NO', 2.5, 115, 0, -12), ('N_{2}', 3, 110, -30, 10), ('NO^{+}', 3, 106, -34, -12)]
    for lab, bo, d, dx, dy in pts:
        s += p.dot(bo, d, '#60a5fa', 4.5) + p.label(bo, d, lab, 'sm', dx=dx, dy=dy)
    s += txt(330, 266, 'Bond order from the MO diagram predicts bond length and dissociation energy', 'sm')
    s += txt(330, 284, 'across unrelated species: every π* electron lengthens and weakens the bond.', 'sm')
    return svg(660, 296, 'Bond order against bond length', s)

def lesson():
    return md('''
Valence bond theory puts each pair of electrons between two atoms. That works for most of main-group chemistry and fails, famously, for O<sub>2</sub>: the Lewis structure O=O has every electron paired, yet liquid oxygen sticks to a magnet. **Molecular orbital theory** fixes this by letting electrons occupy orbitals that belong to the whole molecule, and it is the language of the rest of this course: band theory in Chapter 3, π donation and acceptance in Chapter 7 and the whole of ligand field theory in Chapter 8 are molecular orbital arguments.

## 1. Combining atomic orbitals

Atomic orbitals on different atoms combine into molecular orbitals by the **linear combination of atomic orbitals** (LCAO). Three conditions decide whether two orbitals interact usefully:

1. **Symmetry**: they must have the same symmetry with respect to the internuclear axis. An s orbital cannot combine with a p<sub>x</sub> orbital perpendicular to the axis; their net overlap is exactly zero.
2. **Energy**: they must be close in energy. Orbitals more than about 12–15 eV apart barely mix.
3. **Overlap**: they must physically overlap, which means comparable size and a sensible distance.

**n atomic orbitals always give n molecular orbitals.** In-phase addition concentrates density between the nuclei and gives a **bonding** orbital; out-of-phase subtraction puts a node between them and gives an **antibonding** orbital, marked with an asterisk. The antibonding orbital is destabilized slightly more than the bonding one is stabilized, which is why filling both is worse than filling neither.
''') + fig(fig_h2(), 'The simplest case. H_{2} fills only σ_{1s}, giving a bond order of 1; He_{2} would fill σ* as well and is not a molecule.') + md('''
The useful number is the **bond order**:

bond order = ½ (bonding electrons − antibonding electrons)

A bond order of zero means no molecule. Fractional bond orders are perfectly normal for ions and radicals: H<sub>2</sub><sup>+</sup> is a real species with bond order ½.

## 2. Homonuclear diatomics of the second period

Here the valence orbitals are 2s and 2p. Along the axis, 2s combines with 2s and 2p<sub>z</sub> with 2p<sub>z</sub> to give σ and σ*; perpendicular to it, the two 2p pairs give a **degenerate pair** of π orbitals and a degenerate pair of π*.

The subtlety is **s–p mixing**. σ<sub>2s</sub> and σ<sub>2p</sub> have the same symmetry, so they interact as well: the lower one is pushed down and the upper one up. When the 2s–2p gap is small the push is large enough to lift σ<sub>2p</sub> **above** π<sub>2p</sub>.
''') + fig(fig_gap(), 'The crossover sits between nitrogen and oxygen, so Li_{2} through N_{2} use one order and O_{2}, F_{2} and Ne_{2} the other.') + fig(fig_n2(), 'Dinitrogen: bond order 3, every electron paired, and a σ HOMO that points away from the molecule.') + fig(fig_o2(), 'Dioxygen: bond order 2, but two unpaired electrons in the π* pair. Paramagnetism falls straight out of the diagram.') + table(['Species', 'Valence e⁻', 'Bond order', 'Unpaired e⁻', 'Magnetism'],
             [['N_{2}', '10', '3', '0', 'diamagnetic'],
              ['O_{2}^{+}', '11', '2.5', '1', 'paramagnetic'],
              ['O_{2}', '12', '2', '2', 'paramagnetic'],
              ['O_{2}^{−}', '13', '1.5', '1', 'paramagnetic'],
              ['O_{2}^{2−}', '14', '1', '0', 'diamagnetic'],
              ['F_{2}', '14', '1', '0', 'diamagnetic'],
              ['B_{2}', '6', '1', '2', 'paramagnetic']]) + md('''
B<sub>2</sub> is the second test case: with s–p mixing its last two electrons go into the degenerate π pair singly, so B<sub>2</sub> is paramagnetic. Without mixing they would pair in σ<sub>2p</sub> and it would not be. Experiment agrees with mixing.
''') + fig(fig_bolen(), 'The same bond order gives the same kind of bond whatever the atoms: this is the quantitative payoff of the diagram.') + md('''
## 3. Heteronuclear diatomics

When the two atoms differ, their atomic orbitals start at different energies. The more electronegative atom sits lower, and each molecular orbital is **weighted toward the atom it most resembles in energy**: bonding orbitals look mostly like the electronegative atom, antibonding orbitals mostly like the electropositive one. That single idea is the orbital version of bond polarity.
''') + fig(fig_co(), 'Carbon monoxide. Everything about its coordination chemistry is visible here.') + md('''
CO repays a careful look, because Chapter 7 uses it constantly:

- The **HOMO** is a weakly antibonding σ orbital concentrated on **carbon**, so CO donates from carbon.
- The **LUMO** is the π* pair, also weighted toward carbon, so CO accepts electron density from a metal's filled d orbitals. This **π back-donation** strengthens the metal–carbon bond and weakens the C–O bond, which is why the infrared C–O stretch drops from 2,143 cm<sup>−1</sup> in free CO to 1,850–2,100 cm<sup>−1</sup> in carbonyl complexes (Chapter 10).
- The isoelectronic series CO, CN<sup>−</sup>, NO<sup>+</sup> and N<sub>2</sub> all have 10 valence electrons, bond order 3, and the same diagram.

For a very lopsided pair such as HF, the hydrogen 1s (−13.6 eV) is far above the fluorine 2p (−18.7 eV) and nowhere near the 2s (−40.2 eV). Only one combination is worth drawing: σ and σ* from H 1s and F 2p<sub>z</sub>, with the other two fluorine 2p orbitals left **non-bonding**. Non-bonding orbitals are the MO picture of lone pairs.
''') + ex('Compare two ions', 'Which has the longer bond, O_{2}^{+} or O_{2}^{−}, and which is paramagnetic?',
    'O_{2}^{+} has 11 valence electrons: σ_{2s}^{2}σ*_{2s}^{2}σ_{2p}^{2}π_{2p}^{4}π*_{2p}^{1}, so bond order ½(8 − 3) = **2.5** with **one** unpaired electron. O_{2}^{−} has 13: π*^{3}, so bond order ½(8 − 5) = **1.5**, also one unpaired electron. Both are paramagnetic, but the superoxide bond is longer (133 pm) and weaker than the dioxygenyl bond (112 pm), because its extra electrons are antibonding.') + md('''
## 4. Beyond diatomics

For a polyatomic molecule the outer atoms are first combined into **symmetry-adapted linear combinations** (SALCs) that match the symmetry of the central atom's orbitals, and only then combined with them. Chapter 6 supplies the machinery; the result for an octahedral complex is the diagram at the heart of Chapter 8, in which the famous t<sub>2g</sub>/e<sub>g</sub> splitting turns out to be the gap between a non-bonding set and an antibonding set.

Two general results carry over without any group theory:

- A **three-centre four-electron bond** (two electrons in a bonding orbital, two in a non-bonding one) explains hypervalence without d orbitals: in XeF<sub>2</sub> and I<sub>3</sub><sup>−</sup> the bonding electrons are shared over three atoms and the non-bonding pair sits on the two ends, which is why those ends carry most of the negative charge.
- A **three-centre two-electron bond** explains diborane: the B–H–B bridges hold one pair over three atoms, so B<sub>2</sub>H<sub>6</sub> needs no extra electrons at all.

## 5. Common mistakes

- Using the s–p-mixed order for O<sub>2</sub> or F<sub>2</sub>. From oxygen onward σ<sub>2p</sub> lies **below** π<sub>2p</sub>.
- Counting core electrons. Bond order uses valence electrons only; the 1s pairs cancel.
- Pairing electrons in a degenerate π* set before both orbitals are singly occupied.
- Forgetting the charge: adding an electron to an anion usually goes into an antibonding orbital and lowers the bond order.
- Saying the HOMO of CO is on oxygen because oxygen is more electronegative. The bonding orbitals are oxygen-rich, but the weakly antibonding HOMO is carbon-rich.

## 6. Check yourself

- Work out the bond order and the number of unpaired electrons in CN<sup>−</sup>, NO and F<sub>2</sub><sup>−</sup>.
- Why is the C–O stretching frequency a sensitive probe of how electron-rich a metal centre is?
- Which species in the series N<sub>2</sub><sup>+</sup>, N<sub>2</sub>, N<sub>2</sub><sup>−</sup> has the shortest bond?
- Sketch the MO diagram of HF and say where the lone pairs are.

## Summary

Molecular orbitals come from in-phase and out-of-phase combinations of atomic orbitals of matching symmetry, similar energy and real overlap, and n atomic orbitals give n molecular orbitals. Bond order is half the difference between bonding and antibonding electrons, and it predicts bond length, strength and stability. For Li<sub>2</sub> to N<sub>2</sub>, s–p mixing lifts σ<sub>2p</sub> above π<sub>2p</sub>; from O<sub>2</sub> on it does not, and the degenerate π* pair makes O<sub>2</sub> paramagnetic. In a heteronuclear diatomic each orbital is weighted toward the atom closest to it in energy, which makes the CO HOMO carbon-based and its π* LUMO the acceptor used in back-donation.
''')

CARDS = [('LCAO conditions', 'Matching symmetry, similar energy, real spatial overlap.'),
         ('n in, n out', 'n atomic orbitals always give n molecular orbitals.'),
         ('Bond order', '½(bonding electrons − antibonding electrons).'),
         ('Antibonding orbital', 'Out-of-phase combination; a node between the nuclei; destabilized more than the bonding one is stabilized.'),
         ('Order for Li_{2}–N_{2}', 'σ_{2s} σ*_{2s} π_{2p} σ_{2p} π*_{2p} σ*_{2p} (s–p mixing).'),
         ('Order for O_{2}–Ne_{2}', 'σ_{2s} σ*_{2s} σ_{2p} π_{2p} π*_{2p} σ*_{2p} (no mixing).'),
         ('Why mixing stops at O', 'The 2s–2p gap widens across the period: 1.9 eV at Li, 16.5 eV at O.'),
         ('O_{2} paramagnetism', 'Two unpaired electrons in the degenerate π* pair; no Lewis structure shows it.'),
         ('HOMO of N_{2}', 'σ_{2p}, a lone pair pointing out of the molecule, hence its ligand chemistry.'),
         ('HOMO of CO', 'A weakly antibonding σ concentrated on carbon: CO donates through C.'),
         ('LUMO of CO', 'The π* pair, carbon-weighted: the acceptor orbital for π back-donation.'),
         ('CO stretch', '2,143 cm^{−1} free; back-donation lowers it, so ν(CO) measures electron richness.'),
         ('Isoelectronic 10-electron set', 'N_{2}, CO, CN^{−}, NO^{+}: all bond order 3.'),
         ('Heteronuclear weighting', 'Bonding MOs resemble the electronegative atom; antibonding MOs the electropositive one.'),
         ('Non-bonding orbital', 'No partner of matching symmetry; the MO version of a lone pair (HF 2p_{x}, 2p_{y}).'),
         ('3c–4e bond', 'XeF_{2}, I_{3}^{−}: hypervalence without d orbitals; charge sits on the ends.'),
         ('3c–2e bond', 'B_{2}H_{6} B–H–B bridges: one pair over three atoms.'),
         ('Paramagnetic', 'At least one unpaired electron; attracted into a magnetic field.'),
         ('Bond order and length', 'Higher bond order means shorter and stronger: O_{2}^{+} 112 < O_{2} 121 < O_{2}^{−} 133 < O_{2}^{2−} 149 pm.'),
         ('Degenerate set', 'Orbitals of equal energy; fill singly with parallel spins first (Hund).')]

CONCEPT = [
    ('Why is O_{2} paramagnetic?', 'Its last two electrons occupy the two degenerate π* orbitals singly',
     ['It has an odd number of electrons', 'The O=O double bond leaves one electron unpaired',
      'Oxygen atoms are paramagnetic, so the molecule must be'],
     "Twelve valence electrons fill through π*^{2}. Hund's rule puts one electron in each of the two π* orbitals with parallel spins, so O_{2} has two unpaired electrons and is drawn into a magnetic field."),
    ('Why does s–p mixing change the order of σ_{2p} and π_{2p}?',
     'σ_{2s} and σ_{2p} share the same symmetry, so they repel each other and push σ_{2p} above π_{2p}',
     ['π orbitals overlap better than σ orbitals in small atoms', 'The 2p orbitals are degenerate, so their energy is undefined',
      'Mixing adds d character to the σ orbitals'],
     'Two orbitals of the same symmetry always interact; the effect is large only when they are close in energy, which is true for Li through N and not for O, F and Ne.'),
    ('Which species has the shortest bond?', 'NO^{+}',
     ['NO', 'NO^{−}', 'They are all the same'],
     'NO^{+} has 10 valence electrons and bond order 3 (106 pm). NO has 11 with one π* electron (bond order 2.5, 115 pm) and NO^{−} has 12 (bond order 2).'),
    ('What does a bond order of zero mean?', 'The molecule does not form: bonding and antibonding electrons cancel',
     ['The bond is purely ionic', 'The molecule is a radical', 'The bond is a single bond'],
     'He_{2} and Ne_{2} both come out at zero, and neither exists as a normal molecule, though very weak van der Waals dimers can be detected at a few kelvin.'),
    ('Why does CO bind metals through carbon rather than oxygen?',
     'Its HOMO is a weakly antibonding σ orbital concentrated on carbon',
     ['Carbon is more electronegative than oxygen', 'Oxygen has no lone pairs',
      'The carbon end carries a large negative charge'],
     'Energy weighting puts the bonding orbitals on oxygen and the frontier orbitals on carbon. Both the σ donor and the π* acceptor are carbon-based.'),
    ('What happens to ν(CO) when a metal back-donates strongly into the carbonyl?',
     'It falls, because electrons enter the C–O antibonding π* orbital',
     ['It rises, because the metal–carbon bond strengthens', 'It stays the same: ν(CO) depends only on the C–O bond',
      'It disappears, because the mode becomes infrared-inactive'],
     'Back-donation weakens C–O while strengthening M–C. In [Ti(CO)_{6}]^{2−} ν(CO) falls to about 1,750 cm^{−1}; in cationic complexes it can rise above the free-CO value of 2,143 cm^{−1}.'),
    ('Which pair of orbitals cannot combine in a diatomic molecule?',
     '2s on one atom and 2p_{x} on the other (x perpendicular to the axis)',
     ['2s and 2s', '2p_{z} and 2p_{z} along the axis', '2p_{x} and 2p_{x} perpendicular to the axis'],
     'Their net overlap is exactly zero: the positive lobe of p_{x} overlaps the s orbital as much as the negative lobe does. Symmetry, not energy, forbids it.'),
    ('In HF, what are the two fluorine 2p orbitals perpendicular to the axis?',
     'Non-bonding orbitals, which hold two of the lone pairs',
     ['Bonding orbitals, because they overlap with hydrogen 1s', 'Antibonding orbitals',
      'They mix with the fluorine 2s to form hybrids'],
     'Hydrogen has nothing of the right symmetry to pair with them, so they stay at the free-atom energy. Non-bonding orbitals are what Lewis theory calls lone pairs.'),
    ('Why is B_{2} paramagnetic?', 'With s–p mixing the last two electrons go singly into the degenerate π_{2p} pair',
     ['Boron has an odd number of valence electrons', 'The bond order is zero', 'The π* orbitals are filled'],
     'Six valence electrons fill σ_{2s}^{2}σ*_{2s}^{2}π_{2p}^{2}. Without mixing they would pair in σ_{2p} and B_{2} would be diamagnetic; the observed paramagnetism is evidence that the mixed order is right.'),
    ('How does a 3-centre 4-electron bond explain XeF_{2}?',
     'Two electrons occupy an orbital spread over all three atoms and two sit in a non-bonding orbital on the fluorines',
     ['Xenon promotes an electron into a 5d orbital', 'The molecule is really ionic, Xe^{2+}2F^{−}',
      'Each Xe–F bond is an ordinary two-electron bond'],
     'The scheme needs no d orbitals, gives a formal bond order of ½ per Xe–F bond, and puts the negative charge on fluorine, which matches both the long bonds and the reactivity.'),
    ('Adding an electron to N_{2} to give N_{2}^{−} does what to the bond?',
     'Weakens and lengthens it, because the electron enters a π* orbital',
     ['Strengthens it, because there are more electrons', 'Leaves it unchanged',
      'Breaks the molecule apart immediately'],
     'Bond order falls from 3 to 2.5. The same argument explains why O_{2}^{−} and O_{2}^{2−} have progressively longer bonds.'),
    ('Which statement about antibonding orbitals is true?',
     'They are raised in energy slightly more than the matching bonding orbital is lowered',
     ['They are raised by exactly the same amount the bonding orbital is lowered',
      'They cannot be occupied', 'They have no node between the nuclei'],
     'The asymmetry comes from the overlap integral in the normalization. It is the reason filling both orbitals of a pair gives a net repulsion, as in He_{2}.'),
]

def bank(B, n):
    def g_bo(r):
        f = r.choice([s[0] for s in SPEC])
        sp, occ, bo, up, homo = dat(f)
        cfg = ' '.join('%s^{%d}' % (nm, k) for nm, k, c, kd in occ if k)
        return fill('What is the bond order of %s?' % f, [bostr(bo), bo],
                    '%s has %d valence electrons: %s. Bonding %d, antibonding %d, so the bond order is %s.'
                    % (f, sp[2], cfg, sum(k for _, k, _, kd in occ if kd == 'b'), sum(k for _, k, _, kd in occ if kd == 'a'), bostr(bo)),
                    u='a number', tol=1e-6)
    t = B.add('ic2_bo', n, 'Bond order from an MO diagram', g_bo, 27); t['rush'] = True

    def g_up(r):
        f = r.choice([s[0] for s in SPEC])
        sp, occ, bo, up, homo = dat(f)
        return fill('How many unpaired electrons does %s have?' % f, [up],
                    'Filling to %d valence electrons leaves %s, so %d unpaired electron%s: %s.'
                    % (sp[2], homo, up, '' if up == 1 else 's', 'paramagnetic' if up else 'diamagnetic'),
                    u='electrons', tol=1e-9)
    t = B.add('ic2_unpaired', n, 'Unpaired electrons in a diatomic', g_up, 26); t['rush'] = True

    def g_mag(r):
        f = r.choice([s[0] for s in SPEC])
        sp, occ, bo, up, homo = dat(f)
        right = 'paramagnetic' if up else 'diamagnetic'
        return mc('Is %s paramagnetic or diamagnetic?' % f, right,
                  ['diamagnetic' if up else 'paramagnetic', 'ferromagnetic', 'it has a bond order of zero, so neither applies'] if bo else
                  ['diamagnetic' if up else 'paramagnetic', 'ferromagnetic', 'it is a strong permanent magnet'],
                  '%s has %d valence electrons and %d unpaired, so it is %s.' % (f, sp[2], up, right))
    B.add('ic2_mag', n, 'Paramagnetic or diamagnetic?', g_mag, 24)

    def g_homo(r):
        f = r.choice([s[0] for s in SPEC if s[3] is not ONES])
        sp, occ, bo, up, homo = dat(f)
        pool = [o[0] for o in occ]
        w = [x for x in pool if x != homo]; r.shuffle(w)
        return mc('Which orbital is the HOMO of %s?' % f, homo, w[:3],
                  'Fill %d valence electrons in the %s order; the last orbital reached is %s.'
                  % (sp[2], 's–p mixed' if sp[3] is MIX else 'unmixed (O_{2} onward)', homo))
    B.add('ic2_homo', n, 'Identify the HOMO', g_homo, 22)

    def g_cmp(r):
        a, b = r.sample([s[0] for s in SPEC if s[3] is not ONES], 2)
        da, db = dat(a), dat(b)
        if da[2] == db[2]: return None
        which = r.choice(['shorter', 'longer'])
        right = a if (da[2] > db[2]) == (which == 'shorter') else b
        other = b if right == a else a
        return mc('Which has the %s bond, %s or %s?' % (which, a, b), right, [other, 'they are identical', 'neither: both bond orders are zero'],
                  '%s has bond order %s and %s has %s. Higher bond order means a shorter, stronger bond.'
                  % (a, bostr(da[2]), b, bostr(db[2])))
    B.add('ic2_compare', n, 'Compare two bond lengths', g_cmp, 24)

    ISO = [('N_{2}', ['CO', 'CN^{−}', 'NO^{+}']), ('CO', ['N_{2}', 'CN^{−}', 'NO^{+}']),
           ('O_{2}^{2−}', ['F_{2}']), ('O_{2}^{−}', ['F_{2}^{+}']), ('C_{2}^{2−}', ['N_{2}', 'CN^{−}', 'CO'])]
    def g_iso(r):
        f, part = r.choice(ISO)
        right = r.choice(part)
        sp, occ, bo, up, homo = dat(f)
        pool = [s[0] for s in SPEC if s[0] not in part and s[0] != f and s[3] is not ONES]
        w = r.sample(pool, 3)
        return mc('Which species is isoelectronic with %s (same number of valence electrons)?' % f, right, w,
                  '%s has %d valence electrons, and so does %s, so the two share a molecular orbital diagram and a bond order of %s.' % (f, sp[2], right, bostr(bo)))
    B.add('ic2_iso', n, 'Isoelectronic species', g_iso, 16)

    ORD = [('Li_{2}', True, '1.9'), ('Be_{2}', True, '3.4'), ('B_{2}', True, '5.7'), ('C_{2}', True, '8.7'), ('N_{2}', True, '12.4'),
           ('O_{2}', False, '16.5'), ('F_{2}', False, '21.5'), ('Ne_{2}', False, 'over 25'), ('C_{2}^{2−}', True, '8.7'),
           ('N_{2}^{+}', True, '12.4'), ('O_{2}^{−}', False, '16.5'), ('O_{2}^{2−}', False, '16.5'), ('F_{2}^{−}', False, '21.5'),
           ('N_{2}^{−}', True, '12.4'), ('O_{2}^{+}', False, '16.5'), ('B_{2}^{+}', True, '5.7')]
    def g_ord(r):
        f, mix, gap = r.choice(ORD)
        if r.random() < .5:
            right = 'π_{2p} lies below σ_{2p}' if mix else 'σ_{2p} lies below π_{2p}'
            return mc('In the MO diagram of %s, which of the bonding 2p orbitals lies lower?' % f, right,
                      ['σ_{2p} lies below π_{2p}' if mix else 'π_{2p} lies below σ_{2p}',
                       'they are exactly degenerate', 'the 2p orbitals do not combine at all'],
                      '%s. The 2s–2p gap is about %s eV, so s–p mixing is %s here.' % (right, gap, 'strong' if mix else 'too weak to swap the order'))
        right = 'yes, σ_{2p} is pushed above π_{2p}' if mix else 'no, the orbitals keep the simple order'
        return mc('Does s–p mixing change the orbital order in %s?' % f, right,
                  ['no, the orbitals keep the simple order' if mix else 'yes, σ_{2p} is pushed above π_{2p}',
                   'mixing removes the π orbitals entirely', 'mixing applies only to heteronuclear molecules'],
                  'The 2s–2p gap is about %s eV. Mixing matters through nitrogen and fades from oxygen onward.' % gap)
    B.add('ic2_order', n, 'Does s–p mixing apply?', g_ord, 20)

    def g_con(r):
        q, a, w, e = r.choice(CONCEPT)
        return mc(q, a, w, e)
    B.add('ic2_concept', n, 'Molecular orbital concepts', g_con, len(CONCEPT))

    def g_cfg(r):
        f = r.choice([s[0] for s in SPEC if s[3] is not ONES and 4 <= s[2] <= 14])
        sp, occ, bo, up, homo = dat(f)
        right = ' '.join('%s^{%d}' % (nm, k) for nm, k, c, kd in occ if k)
        alt = fill_mo(sp[2], NOMIX if sp[3] is MIX else MIX)[0]
        w = [' '.join('%s^{%d}' % (nm, k) for nm, k, c, kd in alt if k)]
        for d in (2, -2):
            o2 = fill_mo(max(2, sp[2] + d), sp[3])[0]
            w.append(' '.join('%s^{%d}' % (nm, k) for nm, k, c, kd in o2 if k))
        w = [x for x in dict.fromkeys(w) if x != right][:3]
        if len(w) < 3: return None
        return mc('Which is the valence electron configuration of %s?' % f, right, w,
                  '%s has %d valence electrons and uses the %s ordering.' % (f, sp[2], 's–p mixed' if sp[3] is MIX else 'unmixed'))
    B.add('ic2_config', n, 'Molecular electron configurations', g_cfg, 18, lv=2)

RANK = []
_r = random.Random('ic2')
for items, e in [(['N_{2}', 'O_{2}', 'O_{2}^{−}', 'O_{2}^{2−}'], 'Bond orders 3 > 2 > 1.5 > 1, so the bonds lengthen in that order.'),
                 (['NO^{+}', 'NO', 'NO^{−}', 'O_{2}^{2−}'], 'Bond orders 3 > 2.5 > 2 > 1.'),
                 (['N_{2}', 'N_{2}^{+}', 'C_{2}', 'B_{2}'], 'Bond orders 3 > 2.5 > 2 > 1.'),
                 (['O_{2}^{+}', 'O_{2}', 'F_{2}', 'He_{2}'], 'Bond orders 2.5 > 2 > 1 > 0; He_{2} does not form at all.')]:
    for _ in range(2): RANK.append(rank('misc', 'Order by bond order, highest first.', items, e, _r))
for items, e in [(['O_{2}^{2−}', 'O_{2}^{−}', 'O_{2}', 'O_{2}^{+}'], 'Bond length falls as bond order rises: 149 > 133 > 121 > 112 pm.'),
                 (['B_{2}', 'C_{2}', 'N_{2}', 'NO^{+}'], 'B_{2} 159 > C_{2} 124 > N_{2} 110 > NO^{+} 106 pm.')]:
    for _ in range(2): RANK.append(rank('misc', 'Order by bond length, longest first.', items, e, _r))
RANK.append(rank('misc', 'Order by number of unpaired electrons, most first.',
                 ['O_{2}', 'O_{2}^{−}', 'N_{2}', 'CO'], 'O_{2} has 2 (π*^{2}), O_{2}^{−} has 1 (π*^{3}), and N_{2} and CO are both closed-shell with none.', _r))
RANK.append(rank('misc', 'Order by C–O stretching frequency, highest first.',
                 ['free CO', '[Mn(CO)_{6}]^{+}', 'Cr(CO)_{6}', '[V(CO)_{6}]^{−}'],
                 'Free CO 2,143 > the cation 2,090 > neutral Cr(CO)_{6} 2,000 > the anion 1,860 cm^{−1}: the more electron-rich the metal, the more it back-donates into π*.', _r))

DRILLS = {'bo': [drill('%s' % f, [bostr(dat(f)[2])], 'Valence electrons %d, bonding %d, antibonding %d.'
                       % (dat(f)[0][2], sum(k for _, k, _, kd in dat(f)[1] if kd == 'b'), sum(k for _, k, _, kd in dat(f)[1] if kd == 'a')))
                 for f in ['H_{2}', 'He_{2}^{+}', 'He_{2}', 'Li_{2}', 'B_{2}', 'C_{2}', 'N_{2}', 'N_{2}^{+}', 'O_{2}', 'O_{2}^{+}',
                           'O_{2}^{−}', 'O_{2}^{2−}', 'F_{2}', 'F_{2}^{−}', 'Ne_{2}', 'CO', 'CN^{−}', 'NO', 'NO^{+}', 'NO^{−}',
                           'C_{2}^{2−}', 'BN', 'BO', 'H_{2}^{+}']]}
