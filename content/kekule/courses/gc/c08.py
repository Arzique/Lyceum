from common import *
from chem import AW, NAME
from c07 import EN
import math, random

CH = dict(n=8, short='Bonding', title='Chemical Bonding: Ionic and Covalent', color='#fb7185')

BE = {'H–H': 436, 'C–H': 413, 'C–C': 348, 'C=C': 614, 'C≡C': 839, 'O–H': 463, 'O=O': 495, 'C=O': 799, 'C–O': 358, 'N≡N': 941, 'N–H': 391, 'H–Cl': 431, 'Cl–Cl': 242,
      'H–F': 567, 'F–F': 155, 'H–Br': 366, 'Br–Br': 193, 'C–Cl': 328, 'C–Br': 276, 'N=N': 418, 'N–N': 163, 'C–N': 293, 'C≡N': 891, 'O–O': 146, 'H–I': 299, 'I–I': 151, 'C–F': 485}
BERX = [  # equation, broken {bond: n}, formed {bond: n}
    ('CH_{4} + 2O_{2} → CO_{2} + 2H_{2}O(g)', {'C–H': 4, 'O=O': 2}, {'C=O': 2, 'O–H': 4}), ('H_{2} + Cl_{2} → 2HCl', {'H–H': 1, 'Cl–Cl': 1}, {'H–Cl': 2}),
    ('N_{2} + 3H_{2} → 2NH_{3}', {'N≡N': 1, 'H–H': 3}, {'N–H': 6}), ('C_{2}H_{4} + H_{2} → C_{2}H_{6}', {'C=C': 1, 'H–H': 1}, {'C–C': 1, 'C–H': 2}),
    ('C_{2}H_{4} + Br_{2} → C_{2}H_{4}Br_{2}', {'C=C': 1, 'Br–Br': 1}, {'C–C': 1, 'C–Br': 2}), ('CH_{4} + Cl_{2} → CH_{3}Cl + HCl', {'C–H': 1, 'Cl–Cl': 1}, {'C–Cl': 1, 'H–Cl': 1}),
    ('2H_{2} + O_{2} → 2H_{2}O(g)', {'H–H': 2, 'O=O': 1}, {'O–H': 4}), ('H_{2} + F_{2} → 2HF', {'H–H': 1, 'F–F': 1}, {'H–F': 2}),
    ('C_{2}H_{2} + 2H_{2} → C_{2}H_{6}', {'C≡C': 1, 'H–H': 2}, {'C–C': 1, 'C–H': 4}), ('HCN + 2H_{2} → CH_{3}NH_{2}', {'C≡N': 1, 'H–H': 2}, {'C–N': 1, 'C–H': 2, 'N–H': 2}),
    ('2H_{2}O_{2} → 2H_{2}O + O_{2}', {'O–O': 2, 'O–H': 4}, {'O–H': 4, 'O=O': 1}), ('C_{2}H_{4} + HBr → C_{2}H_{5}Br', {'C=C': 1, 'H–Br': 1}, {'C–C': 1, 'C–H': 1, 'C–Br': 1}),
    ('CH_{4} + F_{2} → CH_{3}F + HF', {'C–H': 1, 'F–F': 1}, {'C–F': 1, 'H–F': 1}), ('H_{2} + I_{2} → 2HI', {'H–H': 1, 'I–I': 1}, {'H–I': 2}),
    ('N_{2}H_{4} → N_{2} + 2H_{2}', {'N–N': 1, 'N–H': 4}, {'N≡N': 1, 'H–H': 2}), ('CO_{2} + 4H_{2} → CH_{4} + 2H_{2}O(g)', {'C=O': 2, 'H–H': 4}, {'C–H': 4, 'O–H': 4})]
LATT = {'LiF': 1030, 'LiCl': 834, 'LiI': 730, 'NaF': 910, 'NaCl': 788, 'NaBr': 732, 'NaI': 682, 'KF': 808, 'KCl': 701, 'KBr': 671, 'CsCl': 657, 'CsI': 600, 'MgCl2': 2326, 'SrCl2': 2127, 'MgO': 3795, 'CaO': 3414, 'SrO': 3217}
BH = [('NaCl', 'Na', 'Cl', 108, 496, 121, -349, -411), ('KCl', 'K', 'Cl', 89, 419, 121, -349, -437), ('LiF', 'Li', 'F', 159, 520, 79, -328, -617), ('NaF', 'Na', 'F', 108, 496, 79, -328, -575),
      ('KF', 'K', 'F', 89, 419, 79, -328, -567), ('LiCl', 'Li', 'Cl', 159, 520, 121, -349, -409), ('RbCl', 'Rb', 'Cl', 81, 403, 121, -349, -435), ('CsF', 'Cs', 'F', 76, 376, 79, -328, -554)]
FC = [  # species, atom, FC, explanation
    ('NH_{4}^{+}', 'N', 1, 'N: 5 valence − 0 nonbonding − 4 bonds = +1'), ('H_{3}O^{+}', 'O', 1, 'O: 6 − 2 − 3 = +1'), ('CO (:C≡O:)', 'C', -1, 'C: 4 − 2 − 3 = −1'), ('CO (:C≡O:)', 'O', 1, 'O: 6 − 2 − 3 = +1'),
    ('CN^{−} (:C≡N:)', 'C', -1, 'C: 4 − 2 − 3 = −1'), ('NO_{3}^{−}, a single-bonded O', 'O', -1, 'O: 6 − 6 − 1 = −1'), ('NO_{3}^{−}', 'N', 1, 'N: 5 − 0 − 4 = +1'), ('NO_{3}^{−}, the double-bonded O', 'O', 0, 'O: 6 − 4 − 2 = 0'),
    ('BF_{4}^{−}', 'B', -1, 'B: 3 − 0 − 4 = −1'), ('O_{3}, the central O', 'O', 1, 'O: 6 − 2 − 3 = +1'), ('O_{3}, the single-bonded end O', 'O', -1, 'O: 6 − 6 − 1 = −1'), ('OH^{−}', 'O', -1, 'O: 6 − 6 − 1 = −1'),
    ('CH_{3}^{−} (carbanion)', 'C', -1, 'C: 4 − 2 − 3 = −1'), ('CH_{3}^{+} (carbocation)', 'C', 1, 'C: 4 − 0 − 3 = +1'), ('SO_{4}^{2−} drawn with four S–O single bonds', 'S', 2, 'S: 6 − 0 − 4 = +2'), ('N_{2}O (N=N=O), the central N', 'N', 1, 'N: 5 − 0 − 4 = +1'),
    ('NH_{2}^{−}', 'N', -1, 'N: 5 − 4 − 2 = −1'), ('H_{2}O', 'O', 0, 'O: 6 − 4 − 2 = 0'), ('SCN^{−} as S=C=N', 'N', -1, 'N: 5 − 4 − 2 = −1'), ('CO_{3}^{2−}, a single-bonded O', 'O', -1, 'O: 6 − 6 − 1 = −1')]
VAL = {'H': 1, 'He': 2, 'Li': 1, 'Be': 2, 'B': 3, 'C': 4, 'N': 5, 'O': 6, 'F': 7, 'Ne': 8, 'Na': 1, 'Mg': 2, 'Al': 3, 'Si': 4, 'P': 5, 'S': 6, 'Cl': 7, 'Ar': 8, 'Br': 7, 'I': 7, 'Xe': 8, 'Se': 6, 'As': 5, 'Kr': 8, 'Te': 6}
from chem import parse
SPECIES = ['CO2', 'H2O', 'NH3', 'CH4', 'SO2', 'SO3', 'BF3', 'PCl3', 'PCl5', 'SF4', 'SF6', 'XeF2', 'XeF4', 'ClF3', 'BrF5', 'HCN', 'CCl4', 'NO3^-', 'CO3^2-', 'SO4^2-', 'PO4^3-', 'NH4^+', 'H3O^+', 'ClO4^-', 'ClO3^-', 'NO2^-', 'O3', 'N2', 'O2', 'HNO3', 'C2H4', 'C2H2', 'CH3OH', 'H2CO', 'I3^-', 'OF2', 'NF3', 'CS2', 'SCN^-', 'XeO3', 'IF5', 'SiCl4', 'BeCl2', 'H2O2', 'N2H4', 'C2H6']
def nval(sp):
    f, chg = (sp.split('^') + [''])[:2]
    v = sum(VAL[e] * k for e, k in parse(f).items())
    if chg: n = int(chg[:-1] or 1); v += n if chg[-1] == '-' else -n
    return v
RES = [('NO_{3}^{−}', 3), ('CO_{3}^{2−}', 3), ('O_{3}', 2), ('SO_{2} (octet structures)', 2), ('NO_{2}^{−}', 2), ('HCO_{2}^{−} (formate)', 2), ('benzene, C_{6}H_{6} (Kekulé structures)', 2), ('SO_{3} (octet structures)', 3), ('CH_{3}COO^{−}', 2), ('N_{3}^{−} (all-octet structures)', 3)]

def fig_pe():
    p = Plot(70, 40, 480, 160, (0, 300), (-500, 400))
    p.axes('H–H distance (pm)', 'energy (kJ/mol)', xt=(0, 74, 150, 300), yt=(-436, 0, 400), fmt='%d')
    De, re_, a = 436, 74, 0.019
    p.curve(lambda r: De * (1 - math.exp(-a * (r - re_))) ** 2 - De, 40, 300, '#38bdf8', 300)
    p.poly([(0, 0), (300, 0)], '#94a3b8', 1, '4 4'); p.dot(74, -436)
    s = txt(20, 24, 'Potential energy of two H atoms', 'ti', 'start') + p.s
    s += txt(p.X(95), p.Y(-400), 'bond length 74 pm, bond energy 436 kJ/mol', 'sm', 'start')
    s += txt(p.X(200), p.Y(40), 'atoms far apart: no interaction', 'sm') + txt(p.X(48), p.Y(300), 'nuclei repel', 'sm', 'start')
    return svg(620, 240, 'Potential energy curve for H2', s)

def fig_bh():
    s = txt(20, 24, 'Born–Haber cycle for NaCl (kJ/mol)', 'ti', 'start')
    Y = lambda E: 232 - (E + 411) / (725 + 411) * 190
    levels = [(0, 'Na(s) + ½Cl₂(g)'), (108, 'Na(g) + ½Cl₂(g)'), (604, 'Na⁺(g) + e⁻ + ½Cl₂(g)'), (725, 'Na⁺(g) + e⁻ + Cl(g)'), (376, 'Na⁺(g) + Cl⁻(g)'), (-411, 'NaCl(s)')]
    for E, t in levels: s += ln(40, Y(E), 440, Y(E), 'b2') + txt(450, Y(E) + 4, t, 'sm', 'start')
    s += arrow(70, Y(0), 70, Y(108), 'b2', '#38bdf8', 6) + txt(78, Y(54) + 4, '+108 sublimation', 'sm', 'start')
    s += arrow(70, Y(108), 70, Y(604), 'b2', '#38bdf8', 6) + txt(78, Y(356), '+496 ionization of Na', 'sm', 'start')
    s += arrow(70, Y(604), 70, Y(725), 'b2', '#38bdf8', 6) + txt(78, Y(664) + 4, '+121 half of Cl–Cl bond', 'sm', 'start')
    s += arrow(250, Y(725), 250, Y(376), 'b2', '#34d399', 6) + txt(258, Y(560), '−349 electron affinity', 'sm', 'start')
    s += arrow(330, Y(376), 330, Y(-411), 'b2', '#fb7185', 6) + txt(338, Y(-150), '−787 lattice formation', 'sm', 'start')
    s += arrow(200, Y(0), 200, Y(-411), 'b2', '#fbbf24', 6) + txt(192, Y(-250), 'ΔH°f = −411', 'sm', 'end')
    return svg(640, 245, 'Born-Haber cycle for sodium chloride', s)

def fig_polarity():
    s = txt(20, 24, 'From nonpolar covalent to ionic', 'ti', 'start')
    s += '<defs><linearGradient id="pol" x1="0" x2="1"><stop offset="0" stop-color="#38bdf8"/><stop offset=".5" stop-color="#a78bfa"/><stop offset="1" stop-color="#fb7185"/></linearGradient></defs>'
    s += '<rect x="40" y="50" width="560" height="18" rx="9" fill="url(#pol)"/>'
    X = lambda d: 40 + d / 3.3 * 560
    for d in (0, 0.4, 1.0, 1.8, 2.5, 3.2): s += ln(X(d), 70, X(d), 78, 'ax') + txt(X(d), 92, '%.1f' % d, 'sm')
    s += txt(320, 112, 'ΔEN (electronegativity difference)', 'sm')
    for d, lab, ex_ in [(0, 'nonpolar covalent', 'Cl–Cl 0'), (1.15, 'polar covalent', 'H–Cl 0.96'), (3.0, 'ionic', 'NaCl 2.23, KF 3.16')]:
        s += txt(X(d) if d else 40, 140, lab, '', 'middle' if d else 'start') + txt(X(d) if d else 40, 158, ex_, 'sm', 'middle' if d else 'start')
    s += txt(320, 190, 'Rough guide: ΔEN < 0.4 nonpolar; 0.4 to about 1.8 polar covalent; above about 1.8 largely ionic.', 'sm')
    return svg(640, 205, 'Bond polarity versus electronegativity difference', s)

def lesson():
    L = md('''
Atoms stick together because the arrangement lowers their energy. This chapter covers the two main ways that happens: **ionic bonding**, where electrons are transferred and oppositely charged ions attract, and **covalent bonding**, where electrons are shared. You will learn to draw Lewis structures, judge them with formal charge, recognize resonance and octet exceptions, and estimate reaction enthalpies from bond energies. Chapter 9 turns these structures into three-dimensional shapes.

## 1. Lewis symbols and the octet rule
A **Lewis symbol** shows an element's valence electrons as dots around its symbol: one dot for Na, seven for Cl. Main-group atoms tend to gain, lose or share electrons until they have eight valence electrons (two for H), the **octet rule**, matching a noble gas.

## 2. Ionic bonding and lattice energy
When a metal with a low ionization energy meets a nonmetal with a strongly negative electron affinity, electrons transfer and the ions pack into a crystal lattice. Forming the gaseous ions actually costs energy (Na's IE, 496 kJ/mol, is larger than Cl's EA, −349); what makes ionic compounds stable is the enormous energy released when the ions come together, the **lattice energy** (defined here as the energy needed to separate one mole of the solid into gaseous ions).

Coulomb's law sets its size: E ∝ Q_{1}Q_{2}/d, where Q are the ion charges and d the distance between ion centers. Lattice energy is larger for **higher charges** (the bigger effect: MgO 3795 vs NaF 910 kJ/mol) and for **smaller ions** (LiF 1030 > NaF 910 > KF 808). Large lattice energies mean high melting points and often lower solubility.

Lattice energies cannot be measured directly, so they are found with a **Born–Haber cycle**, an application of Hess's law.
''')
    L += fig(fig_bh(), '**Figure 1.** Going from the elements to the ionic solid in steps. The steps must add up to ΔH°_{f}, so the one unknown step, the lattice energy, can be calculated: 787 kJ/mol for NaCl.')
    L += md('''
## 3. Covalent bonding
In a covalent bond two nuclei share a pair of electrons that sits between them, attracting both. As two H atoms approach, energy falls until the nuclei start to repel; the minimum sets the **bond length** and the depth is the **bond energy**.
''')
    L += fig(fig_pe(), '**Figure 2.** The H–H bond: too far apart, the atoms do not interact; too close, the nuclei repel. The bond is the energy well between.')
    L += md('''
Two atoms can share one, two or three pairs: single, double or triple bonds. More shared pairs means a **higher bond order**, a **shorter** and **stronger** bond: C–C 154 pm and 348 kJ/mol; C=C 134 pm, 614 kJ/mol; C≡C 120 pm, 839 kJ/mol.

## 4. Electronegativity and bond polarity
**Electronegativity** (EN) is an atom's ability to attract shared electrons. It rises across a period and up a group; F (3.98) is the highest, then O, N and Cl. When two bonded atoms differ in EN, the electrons are shared unequally: the more electronegative atom carries a partial negative charge (δ−) and the bond has a **dipole moment**, drawn as an arrow toward the negative end.
''')
    L += fig(fig_polarity(), '**Figure 3.** Bond character changes smoothly with ΔEN. The cutoffs are guides, not sharp boundaries.')
    L += md('''
## 5. Drawing Lewis structures
1) Count the total valence electrons. Add one for each negative charge, subtract one for each positive charge.
2) Pick the central atom: usually the least electronegative (never H; C before N, O). Connect the other atoms to it with single bonds (2 electrons each).
3) Complete the octets of the outer atoms with lone pairs.
4) Put any remaining electrons on the central atom.
5) If the central atom lacks an octet, turn outer lone pairs into double or triple bonds.

For CO_{2}: 4 + 2(6) = 16 electrons. O–C–O uses 4; outer octets use 12; C has only 4 electrons, so make two double bonds: O=C=O.

## 6. Formal charge
When several structures satisfy the octet rule, **formal charge** picks the best:

<p class="mono" style="text-align:center">FC = valence electrons − nonbonding electrons − ½(bonding electrons)</p>

The formal charges add up to the overall charge. Prefer structures with formal charges closest to zero, and with any negative formal charge on the more electronegative atom. For the thiocyanate ion SCN^{−}, [S=C=N]^{−} with −1 on N is preferred over structures with −1 on S.

## 7. Resonance
Sometimes one Lewis structure cannot describe a molecule. Ozone has two equivalent structures, O=O–O and O–O=O, but both O–O bonds are measured to be the same length, between a single and a double bond. The real molecule is a **resonance hybrid**, an average of the **resonance structures** (drawn with ↔). The electrons are delocalized; the molecule does not flip between forms. The bond order of each N–O bond in NO_{3}^{−} is 4/3 (four bonds shared among three positions). Benzene's six equal C–C bonds have bond order 1.5.

## 8. Exceptions to the octet rule
- **Odd electron counts** (radicals): NO (11 valence electrons), NO_{2} (17). At least one atom must lack an octet.
- **Incomplete octets**: Be and B often have 4 or 6 electrons (BeCl_{2}, BF_{3}). Such molecules are electron-pair acceptors (Lewis acids).
- **Expanded octets**: elements in period 3 and below can hold more than eight electrons because they are large enough to fit more atoms around them: PCl_{5} (10), SF_{6} (12), XeF_{4} (12). Period-2 elements never exceed an octet.

## 9. Bond enthalpies
The **bond enthalpy** is the enthalpy needed to break one mole of a given bond in the gas phase. Average values (the reference table in this chapter's practice) let you estimate reaction enthalpies:

<p class="mono" style="text-align:center">ΔH ≈ Σ(bonds broken) − Σ(bonds formed)</p>

Breaking bonds costs energy; forming bonds releases it. A reaction is exothermic when the bonds formed are stronger than those broken. The estimate is rougher than one from formation enthalpies, because real bond energies vary from molecule to molecule.
''')
    L += ex('Lewis structure with a charge', 'Draw the Lewis structure of the chlorate ion, ClO_{3}^{−}.',
            'Electrons: 7 + 3(6) + 1 = 26. Cl in the center with three single bonds (6 electrons), 18 for the O lone pairs, and the last 2 as a lone pair on Cl. Every atom has an octet. Formal charges: each O −1, Cl +2 (an expanded-octet version with two Cl=O bonds lowers them, and both forms are seen in textbooks).')
    L += ex('Formal charge decides', 'Which is the better structure for N_{2}O: N=N=O or N≡N–O?',
            'N=N=O: formal charges −1, +1, 0. N≡N–O: 0, +1, −1. Both are acceptable, but the second puts the negative charge on O, the most electronegative atom, so it contributes more. The real molecule is a hybrid of the two.')
    L += ex('Lattice energy from a Born–Haber cycle', 'For KCl: sublimation of K 89, IE of K 419, ½ bond energy of Cl_{2} 121, EA of Cl −349, ΔH°_{f}(KCl) −437 kJ/mol. Find the lattice energy.',
            '−437 = 89 + 419 + 121 − 349 − U, so U = 89 + 419 + 121 − 349 + 437 = **717 kJ/mol**.')
    L += ex('Bond-enthalpy estimate', 'Estimate ΔH for CH_{4} + 2O_{2} → CO_{2} + 2H_{2}O(g).',
            'Broken: 4 C–H (4 × 413) + 2 O=O (2 × 495) = 2642 kJ. Formed: 2 C=O (2 × 799) + 4 O–H (4 × 463) = 3450 kJ. ΔH ≈ 2642 − 3450 = **−808 kJ** (the value from formation enthalpies is −802 kJ).')
    L += md('''
## 10. Common mistakes
- Forgetting to add or subtract electrons for the charge of an ion.
- Putting H in the center or giving it more than one bond.
- Expanding the octet of C, N, O or F.
- Treating resonance structures as different molecules that interconvert.
- Writing ΔH = formed − broken. It is broken minus formed.
- Comparing lattice energies by size only and ignoring charge, which matters more.

## 11. Check yourself
- How many valence electrons are in SO_{4}^{2−}? In NH_{4}^{+}?
- Draw the resonance structures of the carbonate ion. What is the C–O bond order?
- Which has the larger lattice energy: NaCl or MgO? KCl or KF?
- Rank the bonds C–N, C=N and C≡N by length and by strength.
- Which molecule breaks the octet rule: CO_{2}, BF_{3}, NH_{3} or CH_{4}?

## Summary
- Ionic bonds: electron transfer; lattice energy ∝ Q_{1}Q_{2}/d, found from a Born–Haber cycle.
- Covalent bonds: shared pairs; higher bond order = shorter, stronger.
- EN difference sets polarity: nonpolar, polar covalent, ionic.
- Lewis structures: count electrons, single bonds, outer octets, then multiple bonds. FC = V − N − B/2; best structure has FCs near zero, negative on the most electronegative atom.
- Resonance hybrids have fractional bond orders. Octet exceptions: radicals, B and Be, expanded octets from period 3 down.
- ΔH ≈ Σ broken − Σ formed.
''')
    return L

CARDS = [
    ('Lattice energy depends on', 'Ion charges (most) and ion sizes: E ∝ Q<sub>1</sub>Q<sub>2</sub>/d'),
    ('Born–Haber cycle', 'Hess\'s law cycle from elements to an ionic solid; used to find lattice energy'),
    ('Formal charge', 'valence e<sup>−</sup> − nonbonding e<sup>−</sup> − ½ bonding e<sup>−</sup>'),
    ('Best Lewis structure', 'Formal charges near zero; negative charge on the most electronegative atom'),
    ('Resonance hybrid', 'The real structure is an average of the resonance forms; electrons are delocalized'),
    ('Bond order and bond length', 'Higher bond order: shorter, stronger bond'),
    ('Expanded octets', 'Only period 3 and below (P, S, Cl, Xe…); never C, N, O, F'),
    ('Incomplete octet examples', 'BF<sub>3</sub>, BeCl<sub>2</sub>, odd-electron NO, NO<sub>2</sub>'),
    ('ΔH from bond enthalpies', 'Σ bonds broken − Σ bonds formed'),
    ('Most electronegative elements', 'F > O > N ≈ Cl'),
    ('Polar covalent bond', 'Unequal sharing; the more electronegative atom is δ−'),
    ('N–O bond order in NO<sub>3</sub><sup>−</sup>', '4/3 (one double bond shared over three positions)'),
]

def bank(B, n):
    def nve(r):
        sp = r.choice(SPECIES); v = nval(sp)
        f, chg = (sp.split('^') + [''])[:2]
        return mc('How many valence electrons are in the Lewis structure of %s?' % cf(sp), str(v), [str(x) for x in {v + 2, v - 2, v + 1, v - 1, v + 8} if x != v and x > 0], 'Add the valence electrons of each atom%s: %d.' % (', then %s one per unit of charge' % ('add' if chg.endswith('-') else 'subtract') if chg else '', v), sort='num')
    B.add('g8_nve', n, 'Counting valence electrons', nve, 46)['rush'] = True

    def fc(r):
        sp, at, v, e = r.choice(FC)
        f = lambda x: ('+%d' % x if x > 0 else ('0' if x == 0 else '−%d' % -x))
        return mc('What is the formal charge on %s in %s?' % (at, sp), f(v), [f(x) for x in [-2, -1, 0, 1, 2] if x != v][:4], 'FC = valence − nonbonding − ½(bonding). ' + e + '.', sort='num')
    B.add('g8_fc', n, 'Formal charge', fc, 20)['rush'] = True

    def res(r):
        sp, k = r.choice(RES)
        return mc('How many equivalent resonance structures does %s have?' % sp, str(k), [str(x) for x in [1, 2, 3, 4] if x != k], 'Count the positions the multiple bond (or charge) can occupy while keeping the same atom connections and octets.', sort='num')
    B.add('g8_res', n, 'Resonance structures', res, 10)

    def bo(r):
        k = r.choice(['order', 'len', 'str'])
        sets = [('C–C', 'C=C', 'C≡C'), ('C–N', 'C=N', 'C≡N'), ('C–O', 'C=O', 'C≡O'), ('N–N', 'N=N', 'N≡N'), ('O–O', 'O=O', 'O<sub>2</sub><sup>2−</sup> vs O<sub>2</sub>')]
        a, b, c_ = r.choice(sets[:4])
        if k == 'len': return mc('Which bond is the shortest?', c_, [a, b, 'They are the same length'], 'More shared pairs pull the atoms closer: triple < double < single in length.')
        if k == 'str': return mc('Which bond is the weakest?', a, [b, c_, 'They are equally strong'], 'Single bonds are weakest; bond energy rises with bond order.')
        sp, o = r.choice([('NO_{3}^{−}', '4/3'), ('CO_{3}^{2−}', '4/3'), ('O_{3}', '3/2'), ('NO_{2}^{−}', '3/2'), ('benzene C–C', '3/2'), ('SO_{4}^{2−} (octet structure)', '1'), ('CO_{2}', '2'), ('N_{2}', '3'), ('formate C–O', '3/2'), ('ClO_{4}^{−} (octet structure)', '1')])
        return mc('What is the average bond order of the bonds in %s?' % sp, o, [x for x in ['1', '4/3', '3/2', '2', '5/3', '3'] if x != o][:3], 'Bond order = total bonds between the central atom and its equivalent neighbors ÷ number of neighbors, averaged over the resonance structures.')
    B.add('g8_bondorder', n, 'Bond order, length and strength', bo, 30)

    def pol(r):
        k = r.choice(['most', 'type', 'neg'])
        pairs = [(a, b) for a in EN for b in EN if a < b]
        if k == 'most':
            ps = r.sample(pairs, 4); d = lambda p: abs(EN[p[0]] - EN[p[1]])
            if len({round(d(p), 2) for p in ps}) < 4: return None
            best = max(ps, key=d)
            return mc('Which bond is the most polar?', '%s–%s' % best, ['%s–%s' % p for p in ps if p != best], 'Largest electronegativity difference: ' + ', '.join('%s–%s %.2f' % (p[0], p[1], d(p)) for p in ps) + '.')
        if k == 'neg':
            a, b = r.choice([p for p in pairs if abs(EN[p[0]] - EN[p[1]]) > .3]); neg = a if EN[a] > EN[b] else b
            return mc('In a %s–%s bond, which atom carries the partial negative charge (δ−)?' % (a, b), neg, [b if neg == a else a, 'neither; the bond is nonpolar', 'both equally'], 'EN: %s %.2f, %s %.2f; the more electronegative atom pulls the shared electrons toward itself.' % (a, EN[a], b, EN[b]))
        a, b = r.choice(pairs); d = abs(EN[a] - EN[b])
        t = 'nonpolar covalent' if d < .4 else ('polar covalent' if d < 1.8 else 'ionic')
        if 1.6 < d < 2.0 or 0.3 < d < 0.5: return None
        return mc('Based on electronegativity difference, how would you classify the bond between %s and %s?' % (a, b), t, [x for x in ['nonpolar covalent', 'polar covalent', 'ionic'] if x != t] + ['metallic'], 'ΔEN = |%.2f − %.2f| = %.2f.' % (EN[a], EN[b], d))
    B.add('g8_polarity', n, 'Electronegativity and bond polarity', pol, 50)['rush'] = True

    def latt(r):
        k = r.choice(['pick', 'pick', 'bh'])
        if k == 'pick':
            cs = r.sample(list(LATT), 4)
            if len({LATT[x] for x in cs}) < 4: return None
            w = r.choice(['largest', 'smallest']); t = (max if w == 'largest' else min)(cs, key=lambda x: LATT[x])
            return mc('Which compound has the %s lattice energy?' % w, cf(t), [cf(x) for x in cs if x != t], 'Higher ion charges and smaller ions give larger lattice energies. Values (kJ/mol): ' + ', '.join('%s %d' % (cf(x), LATT[x]) for x in cs) + '.')
        f, M, X, sub, ie_, half, ea, hf = r.choice(BH); U = sub + ie_ + half + ea - hf
        return fill('Calculate the lattice energy (kJ/mol) of %s from: sublimation of %s %d, first ionization energy of %s %d, ½ bond energy of %s<sub>2</sub> %d, electron affinity of %s %d, ΔH°<sub>f</sub>(%s) %d kJ/mol.' % (cf(f), M, sub, M, ie_, X, half, X, ea, cf(f), hf), [repr(U)],
                    'ΔH°<sub>f</sub> = sub + IE + ½BE + EA − U, so U = %d + %d + %d + (%d) − (%d) = %d kJ/mol.' % (sub, ie_, half, ea, hf, U), tol=0.003)
    B.add('g8_lattice', n, 'Lattice energy', latt, 40)

    def bhe(r):
        eq, br, fo = r.choice(BERX); v = sum(BE[b] * k for b, k in br.items()) - sum(BE[b] * k for b, k in fo.items())
        used = ', '.join('%s %d' % (b, BE[b]) for b in dict.fromkeys(list(br) + list(fo)))
        return fill('Estimate ΔH (kJ) for %s using bond enthalpies (kJ/mol): %s.' % (eq, used), [repr(v)],
                    'Broken: %s = %d. Formed: %s = %d. ΔH ≈ %d − %d = %d kJ.' % (' + '.join('%d(%s)' % (k, b) for b, k in br.items()), sum(BE[b] * k for b, k in br.items()), ' + '.join('%d(%s)' % (k, b) for b, k in fo.items()), sum(BE[b] * k for b, k in fo.items()), sum(BE[b] * k for b, k in br.items()), sum(BE[b] * k for b, k in fo.items()), v), tol=0.002)
    B.add('g8_bondH', n, 'ΔH from bond enthalpies', bhe, 16)['rush'] = True

    OCT = [('BF_{3}', 'incomplete octet (6 electrons on B)'), ('BeCl_{2}', 'incomplete octet (4 electrons on Be)'), ('NO', 'odd number of electrons (11)'), ('NO_{2}', 'odd number of electrons (17)'), ('ClO_{2}', 'odd number of electrons (19)'),
           ('PCl_{5}', 'expanded octet (10 electrons on P)'), ('SF_{6}', 'expanded octet (12 electrons on S)'), ('XeF_{4}', 'expanded octet (12 electrons on Xe)'), ('I_{3}^{−}', 'expanded octet (10 electrons on the central I)'), ('SF_{4}', 'expanded octet (10 electrons on S)'), ('AlCl_{3}', 'incomplete octet (6 electrons on Al)'), ('ClF_{3}', 'expanded octet (10 electrons on Cl)')]
    FINE = ['CO_{2}', 'NH_{3}', 'CH_{4}', 'H_{2}O', 'CCl_{4}', 'HCN', 'NF_{3}', 'CO_{3}^{2−}', 'N_{2}', 'H_{2}CO', 'C_{2}H_{4}', 'OF_{2}']
    def octet(r):
        sp, why = r.choice(OCT)
        return mc('Which species does not obey the octet rule?', sp, r.sample(FINE, 3), sp + ': ' + why + '. The others have eight electrons around every atom except H.')
    B.add('g8_octet', n, 'Exceptions to the octet rule', octet, 30)

    def lewis_mc(r):
        sp = r.choice(['CO2', 'H2O', 'NH3', 'CH4', 'SO2', 'BF3', 'PCl3', 'HCN', 'CCl4', 'NO3^-', 'NH4^+', 'H3O^+', 'O3', 'H2CO', 'OF2', 'NF3', 'CS2', 'XeF2', 'SF4', 'ClF3', 'XeF4', 'I3^-', 'SCN^-'])
        LP = {'CO2': (4, 0), 'H2O': (2, 2), 'NH3': (3, 1), 'CH4': (4, 0), 'SO2': (3, 1), 'BF3': (3, 0), 'PCl3': (3, 1), 'HCN': (4, 0), 'CCl4': (4, 0), 'NO3^-': (4, 0), 'NH4^+': (4, 0), 'H3O^+': (3, 1), 'O3': (3, 1), 'N2': (3, 1),
              'H2CO': (4, 0), 'OF2': (2, 2), 'NF3': (3, 1), 'CS2': (4, 0), 'XeF2': (2, 3), 'SF4': (4, 1), 'ClF3': (3, 2), 'XeF4': (4, 2), 'I3^-': (2, 3), 'SCN^-': (4, 0)}
        bonds, lp = LP[sp]; tot = nval(sp); tlp = (tot - 2 * (bonds if sp not in ('N2',) else 3)) // 2
        k = r.choice(['lp', 'tlp'])
        if k == 'lp':
            return mc('In the best Lewis structure of %s, how many lone pairs are on the central atom?' % cf(sp), str(lp), [str(x) for x in range(0, 5) if x != lp][:4], '%d valence electrons; after the bonds and the outer atoms\' octets, %d lone pair%s remain%s on the central atom.' % (tot, lp, '' if lp == 1 else 's', 's' if lp == 1 else ''), sort='num')
        return mc('How many lone pairs are there in total in the Lewis structure of %s?' % cf(sp), str(tlp), [str(x) for x in {tlp + 1, tlp - 1, tlp + 2, tlp - 2} if x >= 0], '%d valence electrons − %d in bonds = %d nonbonding electrons = %d lone pairs.' % (tot, tot - 2 * tlp, 2 * tlp, tlp), sort='num')
    B.add('g8_lewis', n, 'Lewis structures: bonds and lone pairs', lewis_mc, 48)['rush'] = True

DRILLS = {'lewis': []}
for sp in SPECIES:
    DRILLS['lewis'].append(drill('Total valence electrons in %s' % cf(sp), [str(nval(sp))], 'Sum the group valence electrons; adjust for the charge.'))

RANK = []
def _r():
    r = random.Random(81)
    for _ in range(16):
        cs = r.sample(list(LATT), 4)
        if min(abs(LATT[a] - LATT[b]) for a in cs for b in cs if a != b) < 25: continue
        o = sorted(cs, key=lambda x: -LATT[x])
        RANK.append(rank('lat', 'Order from largest to smallest lattice energy.', [cf(x) for x in o], ', '.join('%s %d' % (cf(x), LATT[x]) for x in o) + ' kJ/mol. Charge matters most, then ion size.', r))
    for grp in [('C–C', 'C=C', 'C≡C', 'C–H'), ('N–N', 'N=N', 'N≡N', 'N–H'), ('H–F', 'H–Cl', 'H–Br', 'H–I'), ('F–F', 'Cl–Cl', 'Br–Br', 'I–I'), ('C–O', 'C=O', 'O–O', 'O–H')]:
        o = sorted(grp, key=lambda x: -BE[x])
        for _ in range(2): RANK.append(rank('lat', 'Order these bonds from strongest to weakest.', o, ', '.join('%s %d' % (x, BE[x]) for x in o) + ' kJ/mol.', r))
_r()
