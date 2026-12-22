import random, math
from common import md, fig, ex, table, txt, ln, svg, arrow, circ, rect, Plot, bars, mc, fill, sig, sigp, num_choices, rank, drill, COL
from icfig import orb, level, spins, tie
from data_ic import EL, BY

CH = dict(n=0, short='Atoms & Trends', title='Atomic Structure, Z_eff and Periodic Trends', color='#38bdf8')

# ---------- Slater ----------
SHELLS = ['1s', '2s2p', '3s3p', '3d', '4s4p', '4d', '4f', '5s5p', '5d', '6s6p']
def groups(cfg):
    """expand a condensed configuration into Slater groups: dict label -> electron count"""
    full = {'[He]': '1s2', '[Ne]': '1s2 2s2 2p6', '[Ar]': '1s2 2s2 2p6 3s2 3p6',
            '[Kr]': '1s2 2s2 2p6 3s2 3p6 3d10 4s2 4p6', '[Xe]': '1s2 2s2 2p6 3s2 3p6 3d10 4s2 4p6 4d10 5s2 5p6'}
    import re as _re
    s = _re.sub(r'\^\{(\d+)\}', r'\1 ', cfg)
    for k, v in full.items(): s = s.replace(k, v + ' ')
    out = {}
    for tok in s.split():
        orbn, nel = tok[:2], int(tok[2:])
        n, l = int(orbn[0]), orbn[1]
        key = '%d%s' % (n, 'sp' if l in 'sp' else l)
        out[key] = out.get(key, 0) + nel
    return out

def zeff(sym, orbital=None):
    """Slater Z_eff for the outermost (or named) electron. orbital like '4s' or '3d'."""
    e = BY[sym]; g = groups(e[3])
    keys = sorted(g, key=lambda k: (int(k[0]), 0 if k[1:] == 'sp' else (1 if k[1:] == 'd' else 2)))
    if orbital is None:
        tgt = keys[-1]
    else:
        n, l = int(orbital[0]), orbital[1]
        tgt = '%d%s' % (n, 'sp' if l in 'sp' else l)
    n = int(tgt[0]); kind = tgt[1:]
    sigma = 0.0
    for k, cnt in g.items():
        kn, kk = int(k[0]), k[1:]
        c = cnt - (1 if k == tgt else 0)
        if c <= 0 and k != tgt: continue
        if kind == 'sp':
            if k == tgt: sigma += 0.35 * c if n > 1 else 0.30 * c
            elif kn == n: sigma += 0.35 * c if kk == 'sp' else 1.00 * c
            elif kn == n - 1: sigma += 0.85 * c
            elif kn < n - 1: sigma += 1.00 * c
        else:
            if k == tgt: sigma += 0.35 * c
            elif (kn, kk) < (n, kind) or kn < n or (kn == n and kk == 'sp'): sigma += 1.00 * c
    return e[0] - sigma, sigma

# ---------- figures ----------
def fig_zeff():
    syms = ['Li', 'Be', 'B', 'C', 'N', 'O', 'F', 'Ne']
    vals = [round(zeff(s)[0], 2) for s in syms]
    s = bars(60, 40, 540, 150, list(zip(syms, vals)), max(vals) * 1.15, 'Slater Z_{eff} for a valence electron across period 2', '#38bdf8', '%.2f')
    s += txt(330, 226, 'Each step right adds one proton but only 0.35 of a screening electron, so Z_{eff} climbs steadily.', 'sm')
    return svg(660, 240, 'Effective nuclear charge across period 2', s)
def fig_radial():
    def rdf(nl):
        n, l = nl
        def R(r):
            rho = 2 * r / n
            if (n, l) == (3, 0): f = (6 - 6 * rho + rho * rho)
            elif (n, l) == (3, 1): f = (4 - rho) * rho
            else: f = rho * rho
            return (f * math.exp(-rho / 2)) ** 2 * r * r
        return R
    fns = {k: rdf(k) for k in [(3, 0), (3, 1), (3, 2)]}
    peak = {k: max(f(x / 10) for x in range(1, 260)) for k, f in fns.items()}
    p = Plot(80, 40, 520, 165, (0, 26), (0, 1.12))
    p.axes('distance from the nucleus r (a₀)', 'radial probability 4πr²R²', (0, 5, 10, 15, 20, 25), ())
    for (k, c, lab) in [((3, 0), COL[0], '3s'), ((3, 1), COL[1], '3p'), ((3, 2), COL[2], '3d')]:
        p.curve(lambda x, k=k: fns[k](x) / peak[k], 0.02, 26, c)
    p.label(14.5, 1.02, '3s', 'at', dy=-6); p.label(11.6, 0.70, '3p', 'at', dy=-6); p.label(7.6, 0.98, '3d', 'at', dy=-6)
    s = p.s
    s += txt(330, 262, 'The 3s curve has two small inner humps: it penetrates to the nucleus, so it feels a larger Z_{eff} and lies lowest in energy.', 'sm')
    return svg(660, 276, 'Radial distribution functions', s)
def fig_ie():
    p = Plot(70, 36, 540, 180, (1, 20), (0, 2500))
    p.axes('atomic number Z', 'first ionization energy (kJ/mol)', (1, 5, 10, 15, 20), (0, 500, 1000, 1500, 2000, 2500))
    pts = [(e[0], e[4]) for e in EL if e[0] <= 20]
    p.poly(pts, '#38bdf8')
    for z, v in pts: p.dot(z, v, '#fbbf24', 3)
    for sym in ['He', 'Ne', 'Ar', 'Be', 'B', 'N', 'O']:
        e = BY[sym]; p.label(e[0], e[4], sym, 'sm', dy=-10)
    s = p.s + txt(330, 252, 'Two dips break the rise: B (a 2p electron is easier to remove than a paired 2s) and O (pairing in one 2p orbital costs energy).', 'sm')
    return svg(660, 266, 'First ionization energies, H to Ca', s)
def fig_exch():
    s = txt(20, 22, 'Why a half-filled subshell is stable: exchange beats pairing', 'ti', 'start')
    for i, (lab, occ, note) in enumerate([('p^{3} (half filled)', [1, 1, 1], '3 exchange pairs, no pairing cost'),
                                          ('p^{4}', [2, 1, 1], '3 exchange pairs + 1 pairing cost Π_{c}')]):
        x0 = 120 + i * 330
        for j, n in enumerate(occ):
            s += orb(x0 + j * 46 - 46, 100, n, '', 34)
        s += txt(x0, 70, lab, 'at') + txt(x0, 140, note, 'sm')
    s += txt(330, 176, 'Exchange energy Π_{e} is a stabilizing quantum effect between electrons of parallel spin in degenerate orbitals;', 'sm')
    s += txt(330, 194, 'pairing energy Π_{c} is the Coulomb cost of putting two electrons in one orbital. Half-filled shells maximize Π_{e} and avoid Π_{c}.', 'sm')
    return svg(660, 206, 'Exchange and pairing energy', s)
def fig_contract():
    p = Plot(80, 40, 500, 158, (0, 11.6), (115, 202))
    p.axes('', 'metallic radius (pm)', (), (120, 140, 160, 180, 200))
    rows = [('3d: Sc→Zn', [170, 160, 153, 139, 139, 132, 126, 124, 132, 122], COL[0], 14),
            ('4d: Y→Cd', [190, 175, 164, 154, 147, 146, 142, 139, 145, 144], COL[1], -6),
            ('5d: Lu→Hg', [187, 175, 170, 162, 151, 144, 141, 136, 136, 132], COL[2], -6)]
    for lab, vals, c, dy in rows:
        p.poly(list(zip(range(len(vals)), vals)), c)
        p.label(9, vals[-1], lab, 'sm', 'start', dx=8, dy=dy)
    s = p.s + txt(330, 222, 'The 5d radii are almost the same as the 4d radii: the 4f shell inserted before them shields poorly, so Z_{eff} rises', 'sm')
    s += txt(330, 240, 'and the expected increase is cancelled. This lanthanide contraction is why Zr/Hf and Nb/Ta are so hard to separate.', 'sm')
    return svg(660, 252, 'The lanthanide contraction', s)

def lesson():
    return md('''
Inorganic chemistry covers the whole periodic table, so it starts where the differences between elements come from: how tightly a given atom holds its electrons. Almost every trend in this course, from acid strength to ligand field splitting, comes back to **effective nuclear charge**, the pull an electron actually feels once the other electrons are in the way.

## 1. Hydrogenic atoms

One electron and one nucleus is the only atom solved exactly. Its orbital energies depend on n alone:

E<sub>n</sub> = −13.6 eV × Z<sup>2</sup>/n<sup>2</sup> = −hcR<sub>H</sub>Z<sup>2</sup>/n<sup>2</sup>

with R<sub>H</sub> = 1.097 × 10<sup>5</sup> cm<sup>−1</sup>. Spectroscopists quote energies in **wavenumbers** (cm<sup>−1</sup>, the reciprocal of wavelength) as often as in joules or electron volts: 1 eV = 8,066 cm<sup>−1</sup>. For He<sup>+</sup> (Z = 2) every level is four times deeper than in H, and for Li<sup>2+</sup> nine times. Any atom with more than one electron needs approximations, because the electrons repel each other as well as feeling the nucleus.

## 2. Quantum numbers, nodes and penetration

Each orbital is labelled by n, ℓ and m<sub>ℓ</sub>, and each electron adds m<sub>s</sub> = ±½.
''') + table(['Quantum number', 'Values', 'What it fixes'],
             [['n', '1, 2, 3, …', 'shell: size and (for one electron) energy'],
              ['ℓ', '0 to n − 1 (s, p, d, f)', 'subshell shape; angular nodes = ℓ'],
              ['m_{ℓ}', '−ℓ to +ℓ', 'orientation; 2ℓ + 1 orbitals per subshell'],
              ['m_{s}', '+½ or −½', 'spin']]) + md('''
The wavefunction splits into a radial part R(r) and an angular part (a spherical harmonic). The **radial distribution function** 4πr<sup>2</sup>R<sup>2</sup> gives the chance of finding the electron at a distance r. It has n − ℓ − 1 radial nodes, and those inner humps matter.
''') + fig(fig_radial(), 'Penetration. A 3s electron spends part of its time very close to the nucleus, a 3p less so and a 3d almost none, so in a many-electron atom E(3s) < E(3p) < E(3d).') + md('''
**Shielding** is the reduction in the nuclear pull caused by electrons that lie between the nucleus and the electron of interest. **Penetration** is the ability of an orbital to put electron density inside the inner shells, escaping that shielding. Together they explain why subshells of the same n split in energy, and why 4s fills before 3d.

## 3. Slater's rules

Slater's rules give a usable number for the shielding constant σ, so that **Z<sub>eff</sub> = Z − σ**. Write the configuration in groups: (1s)(2s,2p)(3s,3p)(3d)(4s,4p)(4d)(4f)…

- For an **s or p** electron: other electrons in the same group contribute 0.35 each (0.30 in 1s); electrons in the n − 1 group contribute 0.85 each; everything deeper contributes 1.00.
- For a **d or f** electron: others in the same group contribute 0.35 each; **everything in any lower group contributes 1.00**. That is why d electrons are so poorly shielded by the core and so sensitive to oxidation state.
''') + fig(fig_zeff(), 'Z_{eff} rises by about 0.65 per element across a period, which is why atoms shrink from left to right even though they gain electrons.') + ex('Work out Z_eff', 'Find Z_{eff} for a 3p electron of sulfur and for a 3d electron of iron.',
    'Sulfur, (1s^{2})(2s^{2}2p^{6})(3s^{2}3p^{4}): σ = 5(0.35) + 8(0.85) + 2(1.00) = 1.75 + 6.8 + 2 = 10.55, so Z_{eff} = 16 − 10.55 = **5.45**. Iron 3d, (1s^{2})(2s^{2}2p^{6})(3s^{2}3p^{6})(3d^{6})(4s^{2}): the other five 3d electrons give 5(0.35) = 1.75 and the 18 deeper electrons give 18.00, so σ = 19.75 and Z_{eff} = 26 − 19.75 = **6.25**. The 4s electrons do not shield the 3d at all.') + md('''
## 4. Ionization energy and electron affinity

The **ionization energy** I is the energy to remove the least tightly bound electron from a gaseous atom; the **electron affinity** A<sub>e</sub> is the energy released when a gaseous atom gains one (the matching enthalpy, the electron-gain enthalpy, carries the opposite sign). Both follow Z<sub>eff</sub>, so both rise to the upper right of the table, with helium the hardest to ionize and fluorine and chlorine the keenest to accept an electron.
''') + fig(fig_ie(), 'The pattern is a rise across each period broken at two places, with a crash at the start of every new period where a new, well-shielded shell begins.') + md('''
Two irregularities are worth the detour:

- **s to p**: boron's 2p electron lies above the filled 2s, so it is easier to remove than beryllium's 2s electron.
- **pairing**: in oxygen, the fourth 2p electron has to share an orbital, paying the pairing energy Π<sub>c</sub>, so it leaves more easily than nitrogen's unpaired electron.
''') + fig(fig_exch(), 'The real reason a half-filled subshell is stable: the exchange interaction Π_{e} stabilizes every pair of parallel spins in degenerate orbitals, and no pairing energy has been paid yet. It is also why Cr is 3d⁵4s¹ and Cu is 3d¹⁰4s¹.') + md('''
**Electronegativity** combines the two: Mulliken defined it as roughly ½(I + A<sub>e</sub>), while the Pauling scale (the one usually quoted) comes from bond energies and runs from 0.79 for caesium to 3.98 for fluorine. **Polarizability** is the opposite property: how easily an atom's electron cloud is distorted by a field. Large, diffuse, low-charge species (I<sup>−</sup>, Se<sup>2−</sup>, Ag<sup>+</sup>) are polarizable, and that single idea becomes the hard–soft acid–base rules of Chapter 4.

## 5. Transition metals: which electron leaves first?

For the 3d elements the 4s and 3d levels are very close. In the neutral atom 4s is slightly lower, so it fills first (with the exceptions Cr 3d<sup>5</sup>4s<sup>1</sup> and Cu 3d<sup>10</sup>4s<sup>1</sup>). **Once the atom is ionized, the 4s electrons always go first**: Fe is [Ar]3d<sup>6</sup>4s<sup>2</sup> but Fe<sup>2+</sup> is [Ar]3d<sup>6</sup>, not [Ar]3d<sup>4</sup>4s<sup>2</sup>, and Fe<sup>3+</sup> is [Ar]3d<sup>5</sup>. The reason is the poor shielding of d electrons: as the charge grows, Z<sub>eff</sub> for 3d grows faster than for 4s, so 3d drops below 4s. Every ion in the rest of this course is therefore written d<sup>n</sup> with nothing in the s shell.

## 6. The lanthanide contraction

Filling 4f adds fourteen protons but very poor shielding (f electrons are diffuse and shield badly), so the elements after the lanthanides are smaller than periodic trends alone would suggest.
''') + fig(fig_contract(), 'Hafnium is essentially the same size as zirconium, and their chemistry is nearly identical, which is why they are found together and separated only with difficulty. The same contraction makes gold and platinum dense, and gives them unusually high ionization energies.') + ex('Rank by ionization energy', 'Put Na, Mg, Al and Si in order of first ionization energy.',
    'Z_{eff} rises left to right, so the trend is Na (496) < Al (578) < Mg (738) < Si (787) kJ/mol. Aluminium falls below magnesium because its 3p electron is higher in energy and better shielded than magnesium\'s paired 3s electron.') + ex('Which electron is removed?', 'Write the configuration of Mn^{2+} and Cu^{2+}.',
    'Mn is [Ar]3d^{5}4s^{2}, so Mn^{2+} is **[Ar]3d^{5}** (a stable half-filled d shell, which is why Mn^{2+} is so common). Cu is [Ar]3d^{10}4s^{1}, so Cu^{2+} is **[Ar]3d^{9}**: one electron comes from 4s and one from 3d.') + md('''
## 7. Common mistakes

- Forgetting that the 4s electrons ionize before the 3d, and writing Fe<sup>3+</sup> as 3d<sup>3</sup>4s<sup>2</sup>.
- Using the 0.85 rule for a d electron. For d and f electrons every deeper group counts 1.00.
- Counting the electron itself when summing σ.
- Reading electron affinity signs without checking the convention (a positive electron affinity and a negative electron-gain enthalpy both mean the anion is favourable).
- Saying half-filled shells are stable "because of symmetry" without mentioning exchange energy.
- Assuming the radius always increases down a group: the lanthanide contraction flattens the 4d to 5d step.

## 8. Check yourself

- How many radial and angular nodes does a 4d orbital have?
- Calculate Z<sub>eff</sub> for a 4s and a 3d electron of nickel. Which is larger, and why does that matter for ionization?
- Why is the second ionization energy of sodium enormous compared with the first?
- Why do Zr and Hf have nearly the same radius?

## Summary

Hydrogenic energies go as −13.6 eV × Z<sup>2</sup>/n<sup>2</sup>. In many-electron atoms, penetration and shielding split subshells (ns < np < nd), and Slater's rules estimate Z<sub>eff</sub> = Z − σ. Ionization energy, electron affinity and electronegativity all track Z<sub>eff</sub> and rise toward the upper right, with the s→p and pairing dips breaking the pattern. Exchange energy stabilizes half-filled and filled subshells. In transition-metal ions the 4s electrons are lost first, so ions are d<sup>n</sup>. The lanthanide contraction makes the 5d elements almost the same size as their 4d partners.
''')

CARDS = [('Hydrogenic energy', 'E_{n} = −13.6 eV × Z²/n²; one electron only.'),
         ('Wavenumber', 'Energy in cm⁻¹ (1/λ). 1 eV = 8,066 cm⁻¹; R_H = 1.097 × 10⁵ cm⁻¹.'),
         ('Quantum numbers', 'n (shell), ℓ = 0…n−1 (shape), m_ℓ = −ℓ…+ℓ (orientation), m_s = ±½.'),
         ('Nodes', 'Radial nodes = n − ℓ − 1; angular nodes = ℓ; total = n − 1.'),
         ('Shielding', 'Reduction of the nuclear pull by electrons lying between the nucleus and the electron of interest.'),
         ('Penetration', 'Ability of an orbital to put density inside inner shells; ns > np > nd, which is why they differ in energy.'),
         ('Slater, s or p electron', 'Same group 0.35 each, (n−1) group 0.85 each, deeper 1.00 each.'),
         ('Slater, d or f electron', 'Same group 0.35 each; every lower group 1.00 each (no 0.85 term).'),
         ('Z_eff', 'Z − σ: the charge an electron actually feels. Rises left to right across a period.'),
         ('Ionization energy', 'Energy to remove the least tightly bound electron from a gaseous atom. Highest for He.'),
         ('Electron affinity', 'Energy released when a gaseous atom gains an electron; largest for Cl and F.'),
         ('Why B < Be in ionization energy', 'B’s electron comes from a higher, better-shielded 2p orbital.'),
         ('Why O < N in ionization energy', 'O’s fourth 2p electron is paired, so pairing energy makes it easier to remove.'),
         ('Exchange energy Π_e', 'Stabilizing interaction between parallel-spin electrons in degenerate orbitals; maximized by half-filled shells.'),
         ('Pairing energy Π_c', 'Coulomb cost of two electrons in the same orbital; destabilizing.'),
         ('Electronegativity', 'Power to attract electrons in a bond; Mulliken ≈ ½(I + A_e); Pauling scale F 3.98 to Cs 0.79.'),
         ('Polarizability', 'How easily the electron cloud is distorted; large for big, soft, diffuse ions.'),
         ('Ionizing a 3d metal', '4s electrons leave first: Fe [Ar]3d⁶4s² → Fe²⁺ [Ar]3d⁶ → Fe³⁺ [Ar]3d⁵.'),
         ('Lanthanide contraction', 'Poor 4f shielding shrinks the elements after the lanthanides, so 5d radii ≈ 4d radii (Zr ≈ Hf).')]

CONCEPT = [
    ('Why do the 3s, 3p and 3d orbitals differ in energy in a many-electron atom but not in hydrogen?', 'Penetration and shielding make the effective nuclear charge different for each', ['The quantum number ℓ changes the nuclear charge', 'Electron spin differs', 'Only d orbitals have nodes'], 'In hydrogen there is nothing to shield, so energy depends only on n.'),
    ('How many radial nodes does a 4d orbital have?', '1', ['0', '2', '3'], 'n − ℓ − 1 = 4 − 2 − 1 = 1 radial node (plus two angular nodes).'),
    ('Which electron is removed first when iron is ionized?', 'a 4s electron', ['a 3d electron', 'a 3p electron', 'an electron from any orbital at random'], 'Once the nuclear charge is felt more strongly, 3d drops below 4s, so the 4s electrons are the loosest and leave first.'),
    ('In Slater’s rules, how much does a 3s electron of silicon contribute to the shielding of another 3p electron?', '0.35', ['0.85', '1.00', '0.30'], '3s and 3p form one group, and electrons within the group contribute 0.35 each.'),
    ('For a 3d electron, how much does each 3p electron contribute to σ?', '1.00', ['0.85', '0.35', '0'], 'For d and f electrons, every electron in a lower group shields completely.'),
    ('Why is the first ionization energy of boron lower than that of beryllium?', 'The 2p electron removed from boron is higher in energy and better shielded than beryllium’s 2s electron', ['Boron has a smaller nuclear charge', 'Boron is a metal', 'Beryllium has a half-filled shell'], 'The same s→p dip appears between Mg and Al.'),
    ('Why is the first ionization energy of oxygen lower than that of nitrogen?', 'Oxygen’s fourth 2p electron is paired, and the pairing energy makes it easier to remove', ['Oxygen has a smaller Z_{eff}', 'Nitrogen is larger', 'Oxygen has a filled subshell'], 'Nitrogen’s half-filled p³ configuration also gains exchange stabilization.'),
    ('The exchange interaction Π_{e} is', 'stabilizing, and acts between electrons with parallel spins in degenerate orbitals', ['destabilizing, and acts between paired electrons', 'a classical Coulomb repulsion', 'only important in f-block elements'], 'It is the quantum-mechanical reason half-filled subshells are unusually stable.'),
    ('The lanthanide contraction occurs because', '4f electrons shield poorly, so Z_{eff} rises sharply across the lanthanides', ['f orbitals are very large', 'the lanthanides are radioactive', 'relativistic effects expand the 6s orbital'], 'Hf, Ta and W end up almost the same size as Zr, Nb and Mo.'),
    ('Which property measures how easily an electron cloud is distorted?', 'polarizability', ['electronegativity', 'ionization energy', 'electron affinity'], 'Soft, diffuse ions such as I⁻ and Ag⁺ are highly polarizable; this underlies hard–soft acid–base behaviour.'),
    ('Mulliken electronegativity is roughly', 'the average of the ionization energy and the electron affinity', ['the difference between the two', 'the ionization energy alone', 'the bond dissociation energy'], 'Pauling’s scale is derived from bond energies instead, but the two correlate well.'),
    ('An atom with a large positive electron affinity', 'releases energy when it gains an electron', ['requires energy to gain an electron', 'cannot form anions', 'is always a metal'], 'Chlorine, at 349 kJ/mol, is the largest of the common elements.'),
    ('How many orbitals are in a subshell with ℓ = 3?', '7', ['5', '3', '9'], '2ℓ + 1 = 7 f orbitals, holding 14 electrons.'),
    ('Which ion has a half-filled d subshell?', 'Mn^{2+}', ['Fe^{2+}', 'Co^{3+}', 'Cu^{2+}'], 'Mn²⁺ is [Ar]3d⁵, which is why it resists both oxidation and reduction in water.'),
]

def bank(B, n):
    pool = [e for e in EL if e[0] <= 38]
    def g_zeff(r):
        e = r.choice([x for x in pool if x[0] >= 4])
        sym = e[1]
        orb_ = '3d' if ('3d' in e[3] and r.random() < 0.4 and e[0] >= 21 and e[0] <= 30) else None
        z, sg = zeff(sym, orb_)
        label = orb_ or 'valence'
        return fill('Use Slater’s rules: what is Z_{eff} for %s electron of %s (Z = %d)?' % ('a ' + orb_ if orb_ else 'a valence', e[2], e[0]),
                    ['%.2f' % z, '%.1f' % round(z, 1)], 'σ = %.2f, so Z_{eff} = %d − %.2f = %.2f. Group the configuration %s and apply 0.35 / 0.85 / 1.00 (or 0.35 / 1.00 for a d electron).' % (sg, e[0], sg, z, e[3]),
                    u='number', tol=0.02)
    t = B.add('ic0_zeff', n, 'Slater’s rules and effective nuclear charge', g_zeff, 36); t['rush'] = True

    def g_hyd(r):
        Z = r.choice([1, 2, 3, 4]); nq = r.randint(1, 4)
        E = -13.6 * Z * Z / (nq * nq)
        ion = {1: 'H', 2: 'He^{+}', 3: 'Li^{2+}', 4: 'Be^{3+}'}[Z]
        if r.random() < 0.5:
            return fill('What is the energy of the n = %d level of %s, in eV?' % (nq, ion), [sigp(E, 3), '%.1f' % E, '%.2f' % E],
                        'E = −13.6 Z²/n² = −13.6 × %d²/%d² = %s eV.' % (Z, nq, sig(E, 3)), u='eV', tol=0.02)
        n2 = nq + r.randint(1, 3)
        dE = abs(-13.6 * Z * Z / (n2 * n2) - E)
        lam = 1239.8 / dE
        return fill('What wavelength (nm) of light does the n = %d → n = %d transition of %s absorb?' % (nq, n2, ion), [sigp(lam, 3)],
                    'ΔE = 13.6 Z²(1/n₁² − 1/n₂²) = %s eV; λ = 1240/ΔE = %s nm.' % (sig(dE, 3), sig(lam, 3)), u='nm', tol=max(1.0, lam * 0.01))
    B.add('ic0_hydrogenic', n, 'Hydrogenic energies and spectra', g_hyd, 32)

    def g_nodes(r):
        nq = r.randint(2, 5); l = r.randint(0, min(3, nq - 1))
        name = '%d%s' % (nq, 'spdf'[l])
        kind = r.choice(['radial', 'angular', 'total', 'orbitals'])
        if kind == 'radial': a, e = nq - l - 1, 'Radial nodes = n − ℓ − 1 = %d − %d − 1 = %d.' % (nq, l, nq - l - 1)
        elif kind == 'angular': a, e = l, 'Angular nodes (nodal planes or cones) = ℓ = %d.' % l
        elif kind == 'total': a, e = nq - 1, 'Total nodes = n − 1 = %d.' % (nq - 1)
        else: a, e = 2 * l + 1, 'A subshell with ℓ = %d holds 2ℓ + 1 = %d orbitals.' % (l, 2 * l + 1)
        q = {'radial': 'How many radial nodes does a %s orbital have?', 'angular': 'How many angular nodes does a %s orbital have?',
             'total': 'How many nodes in total does a %s orbital have?', 'orbitals': 'How many orbitals are in the %s subshell?'}[kind]
        return fill(q % name, [a], e, u='number')
    t = B.add('ic0_nodes', n, 'Nodes and quantum numbers', g_nodes, 30); t['rush'] = True

    def g_qn(r):
        good = [(nq, l, ml) for nq in range(1, 5) for l in range(0, nq) for ml in range(-l, l + 1)]
        if r.random() < 0.5:
            nq, l, ml = r.choice(good)
            bad = []
            for _ in range(30):
                n2, l2, m2 = r.randint(1, 4), r.randint(0, 4), r.randint(-3, 3)
                if not (l2 < n2 and abs(m2) <= l2):
                    s = 'n = %d, ℓ = %d, m_{ℓ} = %d' % (n2, l2, m2)
                    if s not in bad: bad.append(s)
            if len(bad) < 3: return None
            right = 'n = %d, ℓ = %d, m_{ℓ} = %d' % (nq, l, ml)
            return mc('Which set of quantum numbers is allowed?', right, bad[:3], 'ℓ must be less than n, and m_{ℓ} must lie between −ℓ and +ℓ.')
        nq, l, ml = r.choice([g for g in good if g[0] >= 2])
        right = '%d%s' % (nq, 'spdf'[l])
        wrongs = []
        for n2, l2 in [(nq, min(l + 1, nq - 1)), (nq - 1, max(0, l - 1)), (nq + 1, l), (nq, max(0, l - 1))]:
            s = '%d%s' % (n2, 'spdf'[l2])
            if s != right and s not in wrongs and l2 < n2: wrongs.append(s)
        if len(wrongs) < 3: return None
        return mc('Which orbital has n = %d and ℓ = %d?' % (nq, l), right, wrongs[:3], 'ℓ = 0, 1, 2, 3 are s, p, d, f.')
    B.add('ic0_qn', n, 'Allowed quantum numbers', g_qn, 26)

    def g_conf(r):
        e = r.choice([x for x in EL if 3 <= x[0] <= 36])
        charge = r.choice([0, 0, 1, 2, 2, 3]) if e[0] >= 11 else 0
        cfg = e[3]
        if charge:
            # remove electrons: p/s outermost first, then (for d metals) 4s before 3d
            import re as _re
            toks = _re.findall(r'(\[\w+\]|\d[spdf])\^?\{?(\d*)\}?', cfg)
            parts = []
            for sym_, cnt in toks:
                if sym_.startswith('['): parts.append([sym_, 0])
                else: parts.append([sym_, int(cnt)])
            left = charge
            order = sorted([i for i, p in enumerate(parts) if p[1]], key=lambda i: (-int(parts[i][0][0]), 0 if parts[i][0][1] in 'sp' else 1), reverse=False)
            # outermost shell first; within a shell take s/p before d
            order = sorted([i for i, p in enumerate(parts) if p[1]], key=lambda i: (-int(parts[i][0][0]), {'s': 0, 'p': 0, 'd': 1, 'f': 2}[parts[i][0][1]]))
            for i in order:
                take = min(left, parts[i][1]); parts[i][1] -= take; left -= take
                if not left: break
            if left: return None
            cfg2 = ''.join(p[0] if p[0].startswith('[') else ('%s^{%d}' % (p[0], p[1]) if p[1] else '') for p in parts)
        else:
            cfg2 = cfg
        name = e[1] + ('^{%d+}' % charge if charge > 1 else ('^{+}' if charge == 1 else ''))
        wrongs = []
        for e2 in r.sample(EL, 8):
            if e2[3] != cfg2 and e2[3] not in wrongs: wrongs.append(e2[3])
        if charge and '3d' in cfg:
            import re as _re
            m = _re.search(r'3d\^\{(\d+)\}', cfg)
            if m:
                alt = cfg.replace('3d^{%s}' % m.group(1), '3d^{%d}' % (int(m.group(1)) - charge)) if int(m.group(1)) >= charge else None
                if alt and alt != cfg2: wrongs.insert(0, alt)
        return mc('What is the ground-state electron configuration of %s?' % name, cfg2, wrongs[:3],
                  'Fill in order, and remember that a transition-metal ion loses its ns electrons before its (n−1)d electrons.' if charge else 'Cr and Cu are the period-4 exceptions (3d⁵4s¹ and 3d¹⁰4s¹).')
    t = B.add('ic0_config', n, 'Electron configurations of atoms and ions', g_conf, 40); t['rush'] = True

    def g_trend(r):
        xs = r.sample([e for e in pool if e[4]], 4)
        prop = r.choice(['ie', 'ie', 'radius', 'en'])
        if prop == 'ie':
            if len({e[4] for e in xs}) < 4: return None
            hi = r.random() < 0.6
            xs.sort(key=lambda e: -e[4] if hi else e[4])
            return mc('Which element has the %s first ionization energy?' % ('highest' if hi else 'lowest'), xs[0][1], [e[1] for e in xs[1:]],
                      'Values (kJ/mol): ' + ', '.join('%s %d' % (e[1], e[4]) for e in sorted(xs, key=lambda e: -e[4])) + '. Ionization energy follows Z_{eff}: up and to the right.')
        if prop == 'radius':
            if len({e[7] for e in xs}) < 4: return None
            big = r.random() < 0.6
            xs.sort(key=lambda e: -e[7] if big else e[7])
            return mc('Which atom is %s?' % ('largest' if big else 'smallest'), xs[0][1], [e[1] for e in xs[1:]],
                      'Covalent radii (pm): ' + ', '.join('%s %d' % (e[1], e[7]) for e in sorted(xs, key=lambda e: -e[7])) + '. Radius falls across a period and grows down a group.')
        xs = [e for e in xs if e[6]]
        if len(xs) < 4 or len({e[6] for e in xs}) < 4: return None
        hi = r.random() < 0.6
        xs.sort(key=lambda e: -e[6] if hi else e[6])
        return mc('Which element is %s electronegative?' % ('most' if hi else 'least'), xs[0][1], [e[1] for e in xs[1:]],
                  'Pauling values: ' + ', '.join('%s %.2f' % (e[1], e[6]) for e in sorted(xs, key=lambda e: -e[6])) + '.')
    t = B.add('ic0_trend', n, 'Periodic trends', g_trend, 40); t['rush'] = True

    def g_slater_rule(r):
        qs = [('For an s or p valence electron, how much does each electron in the (n − 1) shell contribute to σ?', '0.85', ['0.35', '1.00', '0.30'], 'Only s and p valence electrons get the 0.85 term.'),
              ('For a 3d electron, how much does each 3s or 3p electron contribute to σ?', '1.00', ['0.85', '0.35', '0.65'], 'For d and f electrons every lower group shields completely.'),
              ('How much does another electron in the same (ns, np) group contribute?', '0.35', ['0.85', '1.00', '0.30'], 'Except in 1s, where the other electron contributes 0.30.'),
              ('In Slater’s grouping, which orbitals share a group?', 'ns and np', ['ns and (n−1)d', 'np and nd', 'all orbitals with the same ℓ'], 'The groups are (1s)(2s,2p)(3s,3p)(3d)(4s,4p)(4d)(4f)…'),
              ('Which electron does Slater’s rules treat as unshielded by the 4s electrons?', 'a 3d electron', ['a 4p electron', 'a 2p electron', 'a 1s electron'], 'Electrons in higher groups never shield a lower one, which is why d electrons feel the full rise in nuclear charge.'),
              ('In 1s, how much does the other 1s electron contribute to σ?', '0.30', ['0.35', '0.85', '1.00'], 'The 1s group is the one exception to the 0.35 rule.'),
              ('Does the electron whose Z_{eff} you are calculating shield itself?', 'no: never count it in σ', ['yes, 0.35', 'yes, 1.00', 'only for d electrons'], 'Count the other electrons in its group, not the electron itself.'),
              ('Slater’s Z_{eff} for a valence electron of fluorine is closest to', '5.20', ['9.00', '3.50', '7.00'], 'σ = 6(0.35) + 2(0.85) = 3.80, so Z_{eff} = 9 − 3.80 = 5.20.'),
              ('Why does Z_{eff} for the 3d electrons rise so steeply as a metal is oxidized?', 'The 4s electrons removed were never shielding the 3d electrons anyway, while the nuclear pull on them stays', ['The nuclear charge increases', 'The 3d orbitals get bigger', 'Pairing energy falls'], 'That is why the 3d level drops below 4s in every cation, so ions are written d^{n}.'),
              ('Which pair of orbitals belongs to the same Slater group?', '4s and 4p', ['3p and 3d', '4s and 3d', '2s and 3s'], 'The grouping is (1s)(2s,2p)(3s,3p)(3d)(4s,4p)(4d)(4f).')]
        q, a, w, e = r.choice(qs)
        return mc(q, a, w, e)
    B.add('ic0_slater', n, 'Using Slater’s rules', g_slater_rule, 10)

    def g_ion2(r):
        e = r.choice([x for x in EL if 21 <= x[0] <= 30])
        ch = r.choice([2, 3])
        import re as _re
        m = _re.search(r'3d\^\{(\d+)\}', e[3]); s4 = _re.search(r'4s\^\{(\d+)\}', e[3])
        d0 = int(m.group(1)); s0 = int(s4.group(1)) if s4 else 0
        dn = d0 + s0 - ch
        if dn < 0: return None
        right = '[Ar]3d^{%d}' % dn
        wrongs = ['[Ar]3d^{%d}4s^{%d}' % (d0, s0 - ch) if s0 >= ch else '[Ar]3d^{%d}4s^{1}' % (dn - 1),
                  '[Ar]3d^{%d}' % (d0 - ch) if d0 >= ch else '[Ar]3d^{%d}' % (dn + 1), '[Ar]3d^{%d}4s^{2}' % (dn - 2 if dn >= 2 else dn)]
        wrongs = [w for w in wrongs if w != right]
        if len(set(wrongs)) < 3: wrongs.append('[Ar]4s^{2}3d^{%d}' % (dn - 2 if dn >= 2 else dn + 1))
        return mc('What is the ground-state configuration of %s^{%d+}?' % (e[1], ch), right, wrongs[:3],
                  '%s is %s. The 4s electrons are removed first, leaving d^{%d}.' % (e[2].capitalize(), e[3], dn))
    B.add('ic0_dions', n, 'Configurations of transition-metal ions', g_ion2, 24)

    def g_con(r):
        q, a, w, e = r.choice(CONCEPT)
        return mc(q, a, w, e)
    B.add('ic0_concept', n, 'Atomic structure concepts', g_con, len(CONCEPT))

RANK = []
_r = random.Random('ic0')
for items, e in [(['F', 'O', 'C', 'Li'], 'First ionization energy (kJ/mol): F 1681 > O 1314 > C 1086 > Li 520.'),
                 (['He', 'Ne', 'Ar', 'Kr'], 'Ionization energy falls down a group: He 2372 > Ne 2081 > Ar 1521 > Kr 1351.'),
                 (['N', 'O', 'Be', 'B'], 'N 1402 > O 1314 > Be 900 > B 801: the s→p and pairing dips invert the simple trend.'),
                 (['Cl', 'S', 'Si', 'Na'], 'Cl 1251 > S 1000 > Si 787 > Na 496.')]:
    for _ in range(2): RANK.append(rank('trend', 'Order by first ionization energy, highest first.', items, e, _r))
for items, e in [(['Cs', 'K', 'Na', 'Li'], 'Atomic radius grows down a group: Cs 244 > K 203 > Na 166 > Li 128 pm.'),
                 (['Na', 'Mg', 'Si', 'Cl'], 'Radius falls across a period: Na 166 > Mg 141 > Si 111 > Cl 102 pm.'),
                 (['K^{+}', 'Ca^{2+}', 'Sc^{3+}', 'Ti^{4+}'], 'Isoelectronic ions shrink as the charge rises: K⁺ > Ca²⁺ > Sc³⁺ > Ti⁴⁺.'),
                 (['S^{2−}', 'Cl^{−}', 'K^{+}', 'Ca^{2+}'], 'All are isoelectronic with argon; more protons pull the same 18 electrons in tighter.')]:
    for _ in range(2): RANK.append(rank('trend', 'Order by size, largest first.', items, e, _r))
for items, e in [(['F', 'O', 'N', 'B'], 'Pauling electronegativity: F 3.98 > O 3.44 > N 3.04 > B 2.04.'),
                 (['Cl', 'Br', 'I', 'Cs'], 'Electronegativity falls down a group and to the left: Cl 3.16 > Br 2.96 > I 2.66 > Cs 0.79.')]:
    for _ in range(2): RANK.append(rank('trend', 'Order by electronegativity, highest first.', items, e, _r))
RANK.append(rank('trend', 'Order by polarizability, most polarizable first.', ['I^{−}', 'Br^{−}', 'Cl^{−}', 'F^{−}'],
                 'Polarizability grows with size and falls with charge density: the soft iodide is the most distortable.', _r))
RANK.append(rank('trend', 'Order these 3d species by the number of unpaired electrons, most first.',
                 ['Mn^{2+}', 'Fe^{2+} (high spin)', 'Ni^{2+}', 'Zn^{2+}'], 'd⁵ 5 > d⁶ (high spin) 4 > d⁸ 2 > d¹⁰ 0.', _r))
