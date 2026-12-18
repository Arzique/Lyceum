from ox import *
from rx import *
import math, random
from rdkit import Chem

CH = dict(n=2, short='Aromaticity', title='Benzene and Aromaticity', color='#a78bfa')

# (SMILES, class, pi electrons, reason)
AR = [
    ('c1ccccc1', 'aromatic', 6, 'Cyclic, planar, fully conjugated, 6 π electrons (4n + 2, n = 1).'),
    ('c1ccncc1', 'aromatic', 6, 'Like benzene with N for CH. The N lone pair sits in an sp<sup>2</sup> orbital in the ring plane and is not part of the π system: 6 π electrons.'),
    ('c1cc[nH]c1', 'aromatic', 6, 'Four π electrons from the two C=C plus the N lone pair in a p orbital: 6.'),
    ('c1ccoc1', 'aromatic', 6, 'One O lone pair is in the p orbital (2 π electrons) and the other is in the ring plane: 4 + 2 = 6.'),
    ('c1ccsc1', 'aromatic', 6, 'One S lone pair joins the π system: 6 π electrons.'),
    ('[CH-]1C=CC=C1', 'aromatic', 6, 'The carbanion carbon is sp<sup>2</sup>; its lone pair fills the fifth p orbital: 4 + 2 = 6.'),
    ('[CH+]1C=CC=CC=C1', 'aromatic', 6, 'Tropylium: seven p orbitals, the cationic carbon’s is empty: 6 π electrons.'),
    ('[CH+]1C=C1', 'aromatic', 2, 'Cyclopropenyl cation: 2 π electrons (4n + 2, n = 0).'),
    ('c1ccc2ccccc2c1', 'aromatic', 10, 'Naphthalene: 10 π electrons over two fused rings (4n + 2, n = 2).'),
    ('c1c[nH]cn1', 'aromatic', 6, 'Imidazole: the N–H lone pair is in the π system, the other N’s lone pair is in the plane: 6.'),
    ('c1cncnc1', 'aromatic', 6, 'Pyrimidine: two pyridine-like N atoms, neither lone pair counted: 6.'),
    ('c1ccc2[nH]ccc2c1', 'aromatic', 10, 'Indole: benzene fused to pyrrole, 10 π electrons including the N lone pair.'),
    ('c1ccc2cccc2cc1', 'aromatic', 10, 'Azulene: a 10 π electron perimeter (a 5-ring fused to a 7-ring).'),
    ('c1ccc2cc3ccccc3cc2c1', 'aromatic', 14, 'Anthracene: 14 π electrons (4n + 2, n = 3).'),
    ('C1=CC=C1', 'antiaromatic', 4, 'Cyclobutadiene: cyclic, planar, conjugated, but 4 π electrons (4n): antiaromatic and extremely unstable.'),
    ('[CH+]1C=CC=C1', 'antiaromatic', 4, 'Cyclopentadienyl cation: the empty p orbital keeps conjugation, but only 4 π electrons.'),
    ('[CH-]1C=C1', 'antiaromatic', 4, 'Cyclopropenyl anion: 4 π electrons in a planar conjugated ring.'),
    ('B1C=CC=C1', 'antiaromatic', 4, 'Borole: boron’s empty p orbital completes conjugation, leaving 4 π electrons. Boroles are antiaromatic and strong Lewis acids.'),
    ('C1=CC=CC=CC=C1', 'nonaromatic', 8, 'Cyclooctatetraene has 8 π electrons, but it avoids antiaromaticity by folding into a tub: the p orbitals no longer overlap around the ring.'),
    ('C1=CCC=C1', 'nonaromatic', 4, 'Cyclopentadiene: the CH<sub>2</sub> carbon is sp<sup>3</sup>, so conjugation is broken.'),
    ('C1=CC=CCC=C1', 'nonaromatic', 6, 'Cycloheptatriene: 6 π electrons, but the sp<sup>3</sup> CH<sub>2</sub> interrupts the ring of p orbitals.'),
    ('C1=CC=CCC1', 'nonaromatic', 4, 'Cyclohexa-1,3-diene: two sp<sup>3</sup> carbons break the cycle of p orbitals.'),
    ('C1=CCCCC1', 'nonaromatic', 2, 'Only one C=C: no cyclic conjugation.'),
    ('O=C1C=CC(=O)C=C1', 'nonaromatic', 4, 'p-Benzoquinone: the ring has only two C=C; the C=O π electrons are not counted in a ring current. It behaves as a conjugated dione.'),
    ('C1=CNC=C1', 'aromatic', 6, 'Pyrrole drawn in Kekulé form: the N lone pair completes 6 π electrons.'),
]
PI_EXTRA = [('c1ccc2ncccc2c1', 10), ('c1ccc2occc2c1', 10), ('c1ncc[nH]1', 6), ('C1=CC=CC=CC=CC=C1', 10)]

BASES = [  # (SMILES, pKa of conjugate acid, name)
    ('CCN(CC)CC', 10.8, 'triethylamine'), ('C1CCNCC1', 11.1, 'piperidine'), ('CN', 10.6, 'methylamine'), ('N', 9.3, 'ammonia'),
    ('c1ccncc1', 5.2, 'pyridine'), ('Nc1ccccc1', 4.6, 'aniline'), ('c1cc[nH]c1', -3.8, 'pyrrole'), ('c1c[nH]cn1', 7.0, 'imidazole'),
    ('CC(N)=O', -0.5, 'acetamide'), ('CN(C)c1ccncc1', 9.6, 'DMAP'), ('c1ccc2ncccc2c1', 4.9, 'quinoline'), ('O=[N+]([O-])c1ccc(N)cc1', 1.0, '4-nitroaniline'),
    ('C1CC[NH]C1', 11.3, 'pyrrolidine'), ('c1cnccn1', 0.6, 'pyrazine')]

NAMES = [('Cc1ccccc1', ['toluene', 'methylbenzene']), ('Oc1ccccc1', ['phenol']), ('Nc1ccccc1', ['aniline', 'benzenamine']), ('COc1ccccc1', ['anisole', 'methoxybenzene']),
         ('O=C(O)c1ccccc1', ['benzoic acid']), ('O=Cc1ccccc1', ['benzaldehyde']), ('CC(=O)c1ccccc1', ['acetophenone', '1-phenylethanone', '1-phenylethan-1-one']),
         ('C=Cc1ccccc1', ['styrene', 'ethenylbenzene', 'vinylbenzene']), ('O=[N+]([O-])c1ccccc1', ['nitrobenzene']), ('Clc1ccccc1', ['chlorobenzene']),
         ('Brc1ccccc1', ['bromobenzene']), ('Cc1ccccc1C', ['o-xylene', '1,2-dimethylbenzene', 'ortho-xylene']), ('Cc1cccc(C)c1', ['m-xylene', '1,3-dimethylbenzene', 'meta-xylene']),
         ('Cc1ccc(C)cc1', ['p-xylene', '1,4-dimethylbenzene', 'para-xylene']), ('Cc1ccc([N+](=O)[O-])cc1', ['4-nitrotoluene', 'p-nitrotoluene', '1-methyl-4-nitrobenzene']),
         ('Oc1ccccc1Br', ['2-bromophenol', 'o-bromophenol']), ('Nc1cccc(Cl)c1', ['3-chloroaniline', 'm-chloroaniline']), ('Cc1ccc(C(=O)O)cc1', ['4-methylbenzoic acid', 'p-toluic acid', 'p-methylbenzoic acid']),
         ('Brc1cccc(Br)c1', ['1,3-dibromobenzene', 'm-dibromobenzene']), ('Clc1ccc(Br)cc1', ['1-bromo-4-chlorobenzene', 'p-bromochlorobenzene']), ('N#Cc1ccccc1', ['benzonitrile']),
         ('CC(C)c1ccccc1', ['isopropylbenzene', 'cumene', '(propan-2-yl)benzene', '(1-methylethyl)benzene']), ('CCc1ccccc1', ['ethylbenzene']),
         ('Oc1ccc([N+](=O)[O-])cc1', ['4-nitrophenol', 'p-nitrophenol']), ('Cc1ccccc1O', ['2-methylphenol', 'o-cresol']), ('OCc1ccccc1', ['benzyl alcohol', 'phenylmethanol']),
         ('O=S(=O)(O)c1ccccc1', ['benzenesulfonic acid']), ('Cc1cc([N+](=O)[O-])cc([N+](=O)[O-])c1', ['3,5-dinitrotoluene', '1-methyl-3,5-dinitrobenzene']),
         ('c1ccc(-c2ccccc2)cc1', ['biphenyl']), ('BrCc1ccccc1', ['benzyl bromide', '(bromomethyl)benzene']), ('COc1ccc(C=O)cc1', ['4-methoxybenzaldehyde', 'p-anisaldehyde', 'p-methoxybenzaldehyde'])]

def fig_hyd():
    s = txt(20, 24, 'Benzene is about 150 kJ/mol more stable than a "cyclohexatriene" would be', 'ti', 'start')
    lv = [(0, 'cyclohexane', 380), (-120, 'cyclohexene', 0), (-232, 'cyclohexa-1,3-diene', 0), (-208, 'benzene (actual)', 0), (-360, '"cyclohexatriene" (predicted)', 0)]
    Y = lambda e: 250 + e * 0.48
    s += ln(60, Y(0), 600, Y(0), 'b2') + txt(330, Y(0) + 16, 'cyclohexane (all hydrogenated, energy 0)', 'sm')
    for x, e, lab, col in [(110, -120, 'cyclohexene + H₂', '#38bdf8'), (240, -232, 'cyclohexa-1,3-diene + 2 H₂', '#38bdf8'), (380, -360, '"cyclohexatriene" + 3 H₂ (predicted)', '#94a3b8'), (545, -208, 'benzene + 3 H₂ (measured)', '#fb7185')]:
        y = Y(e)
        s += ln(x - 50, y, x + 50, y, 'b2', ' style="stroke:%s"' % col) + arrow(x, y + 4, x, Y(0) - 4, 'b', col, 7) + txt(x, y - 8, lab, 'sm') + txt(x + 6, (y + Y(0)) / 2, '%d kJ/mol' % e, 'at', 'start')
    s += ln(430, Y(-360), 450, Y(-360), 'b', ' style="stroke:#fbbf24;stroke-dasharray:4 3"') + ln(450, Y(-360), 450, Y(-208), 'b', ' style="stroke:#fbbf24"') + ln(450, Y(-208), 495, Y(-208), 'b', ' style="stroke:#fbbf24;stroke-dasharray:4 3"')
    s += txt(560, Y(-330), '≈ 150 kJ/mol', 'at') + txt(560, Y(-330) + 16, 'aromatic stabilization', 'sm')
    return svg(660, 280, 'Heats of hydrogenation and aromatic stabilization', s)

def frost(cx, cy, n, ne, lab, R=46):
    s = circ(cx, cy, R, 'none', '#475569')
    lv = []
    for k in range(n):
        a = -math.pi / 2 - 2 * math.pi * k / n
        lv.append((cx + R * math.cos(a), cy - R * math.sin(a) * -1))
    pts = sorted([(cx + R * math.cos(math.pi / 2 + 2 * math.pi * k / n), cy + R * math.sin(math.pi / 2 + 2 * math.pi * k / n)) for k in range(n)], key=lambda p: -p[1])
    s += '<polygon points="%s" fill="none" stroke="#64748b" stroke-width="1"/>' % ' '.join('%.1f,%.1f' % p for p in [(cx + R * math.cos(math.pi / 2 + 2 * math.pi * k / n), cy + R * math.sin(math.pi / 2 + 2 * math.pi * k / n)) for k in range(n)])
    left = ne
    ys = sorted({round(p[1], 1) for p in pts}, reverse=True)
    for y in ys:
        here = [p for p in pts if round(p[1], 1) == y]
        for p in here:
            s += ln(p[0] - 11, p[1], p[0] + 11, p[1], 'b2', ' style="stroke:#e2e8f0"')
        # fill: Hund's rule within degenerate set
        cnt = len(here); give = min(left, 2 * cnt); left -= give
        per = [0] * cnt
        for i in range(give):
            per[i % cnt] += 1
        for p, e in zip(here, per):
            s += txt(p[0], p[1] - 4, '↑↓' if e == 2 else '↑' if e == 1 else '', 'sm')
    s += ln(cx - R - 12, cy, cx + R + 12, cy, 'b', ' style="stroke:#fbbf24;stroke-dasharray:3 3"')
    s += txt(cx, cy + R + 22, lab, 'sm')
    return s
def fig_frost():
    s = txt(20, 24, 'Frost circles: a polygon inscribed point-down gives the π MO energies', 'ti', 'start')
    s += frost(85, 110, 6, 6, 'benzene: 6 e⁻ (aromatic)') + frost(248, 110, 4, 4, 'cyclobutadiene: 4 e⁻ (anti)') + frost(411, 110, 5, 6, 'C₅H₅⁻: 6 e⁻ (aromatic)') + frost(574, 110, 7, 6, 'C₇H₇⁺: 6 e⁻ (aromatic)')
    s += txt(330, 196, 'Below the dashed line: bonding; on it: nonbonding; above: antibonding. Aromatic = all bonding MOs exactly filled.', 'sm')
    return svg(660, 208, 'Frost circles', s)
def fig_het():
    return gallery([('c1ccncc1', 'pyridine: N lone pair in plane (basic)'), ('c1cc[nH]c1', 'pyrrole: N lone pair in π system'), ('c1ccoc1', 'furan: one O pair in π'),
                    ('c1c[nH]cn1', 'imidazole: one of each N'), ('c1ccc2[nH]ccc2c1', 'indole'), ('c1ncc2nc[nH]c2n1', 'purine')], 3, 660, 'Aromatic heterocycles', mw=150)
def fig_names():
    return gallery([('Cc1ccccc1', 'toluene'), ('Oc1ccccc1', 'phenol'), ('Nc1ccccc1', 'aniline'), ('COc1ccccc1', 'anisole'), ('O=C(O)c1ccccc1', 'benzoic acid'),
                    ('O=Cc1ccccc1', 'benzaldehyde'), ('CC(=O)c1ccccc1', 'acetophenone'), ('C=Cc1ccccc1', 'styrene'), ('Cc1ccccc1C', 'o-xylene'), ('Cc1cccc(Br)c1', 'm-bromotoluene'),
                    ('Oc1ccc(Cl)cc1', 'p-chlorophenol'), ('BrCc1ccccc1', 'benzyl bromide')], 4, 660, 'Common names of benzene derivatives (IUPAC accepts most of them)', mw=120)

def lesson():
    return md('''
Benzene, C<sub>6</sub>H<sub>6</sub>, has three formal C=C bonds, yet it does not add Br<sub>2</sub>, is not oxidized by KMnO<sub>4</sub>, and gives off far less heat on hydrogenation than three alkenes should. That special stability is called **aromaticity**. This chapter explains where it comes from, gives the rules for deciding whether any ring is aromatic, antiaromatic or neither, and applies them to ions, heterocycles and fused rings. Chapter 3 then uses aromatic stability to explain why benzene does substitution instead of addition.

## 1. The structure of benzene

All six C–C bonds in benzene are 139 pm, between a single (154 pm) and a double bond (134 pm). The molecule is a flat regular hexagon; every carbon is sp<sup>2</sup> with one p orbital perpendicular to the ring. The two Kekulé structures are resonance forms, not two molecules flipping back and forth: the real structure is the hybrid, often drawn with a circle inside the ring. The six p orbitals overlap continuously around the ring, so the six π electrons form a closed loop above and below the plane.

The stability shows up in heats of hydrogenation. Adding H<sub>2</sub> to cyclohexene releases 120 kJ/mol. A hypothetical cyclohexatriene with three isolated double bonds should release about 360 kJ/mol; benzene actually releases 208 kJ/mol.
''') + fig(fig_hyd(), 'Measured versus predicted heats of hydrogenation. The gap is the aromatic stabilization (resonance) energy.') + md('''
## 2. Hückel's rule

A species is **aromatic** if it meets all four conditions:

1) It is **cyclic**.
2) Every ring atom has a **p orbital** (sp<sup>2</sup> or sp; a carbocation, carbanion or heteroatom with a lone pair can qualify).
3) It is **planar**, so the p orbitals overlap all the way around.
4) It has **4n + 2 π electrons** (2, 6, 10, 14, 18, ...).

If the first three conditions hold but the count is **4n** (4, 8, 12...), the species is **antiaromatic**: less stable than an open-chain analog. If any of the first three fails, it is **nonaromatic**. Large or flexible rings avoid antiaromaticity by bending: cyclooctatetraene (8 π electrons) folds into a tub with alternating single and double bonds and reacts like an ordinary alkene.

Counting π electrons: 2 for each ring double bond; 2 for a carbanion lone pair on a ring carbon; 0 for a ring carbocation; and for a heteroatom, 2 **only if** its lone pair is needed to complete the cycle of p orbitals (a pyrrole-type N, a furan O). A heteroatom that already has a double bond in the ring (pyridine-type N) uses its p orbital for that π bond, so its lone pair stays in the plane and is not counted.

## 3. Why 4n + 2? Frost circles

Molecular orbital theory explains the rule. For a planar, cyclic, fully conjugated ring, inscribe the regular polygon point-down in a circle: each vertex is a π MO energy. There is always one lowest MO, then pairs of degenerate MOs. Two electrons fill the lowest, and four fill each pair, so closed shells contain 2, 6, 10... electrons: 4n + 2. With 4n electrons, the last degenerate pair is half-filled, with two unpaired electrons: antiaromatic.
''') + fig(fig_frost(), 'Frost circles for benzene, cyclobutadiene, the cyclopentadienyl anion and the tropylium cation.') + md('''
## 4. Aromatic ions

Rings that are not aromatic as neutral molecules can become aromatic by gaining or losing electrons:

- **Cyclopentadiene** (pK<sub>a</sub> ≈ 16) is about 10<sup>34</sup> times more acidic than cyclopentane, because its conjugate base, the cyclopentadienyl anion, has 6 π electrons and is aromatic. It is as acidic as water.
- **Cycloheptatriene** loses H<sup>−</sup> easily to give the **tropylium** cation (6 π electrons), which is stable enough to isolate as a salt. Tropylium bromide is ionic.
- The **cyclopropenyl cation** (2 π electrons) is aromatic; the cyclopentadienyl cation and cyclopropenyl anion (4 π electrons) are antiaromatic and essentially impossible to make.
- **Boroles** (C<sub>4</sub>B rings) have an empty p orbital on boron and 4 π electrons: antiaromatic, intensely colored, and powerful Lewis acids, because accepting a pair at boron destroys the antiaromatic cycle.

## 5. Aromatic heterocycles

Heterocycles are everywhere in drugs, DNA and vitamins, and their chemistry depends on where the heteroatom's lone pair is.
''') + fig(fig_het(), 'In pyridine the N lone pair points out of the ring (it can grab a proton); in pyrrole it is part of the aromatic sextet (protonating it would destroy aromaticity).') + md('''
**Pyridine** is a benzene with one CH replaced by N. Its lone pair is in an sp<sup>2</sup> orbital in the plane, available for protonation: pyridine is a weak base (pK<sub>a</sub> of pyridinium 5.2), weaker than alkylamines (≈ 10.7) because an sp<sup>2</sup> lone pair is held closer to the nucleus. **Pyrrole**'s N lone pair is part of the six π electrons. Protonating it would destroy aromaticity, so pyrrole is essentially not basic (pK<sub>a</sub> of its conjugate acid ≈ −4) and protonates on carbon, not N. **Furan** and **thiophene** have one lone pair in the π system and one in the plane. **Imidazole** has one N of each kind: the "pyridine-like" N is the basic one (pK<sub>a</sub> 7.0, which is why histidine is a key acid–base catalyst in enzymes).

Fused systems follow the same counting: naphthalene (10 π electrons), anthracene and phenanthrene (14), indole and quinoline (10). Hückel's rule is strictly for single rings, but the perimeter count works well for these.

## 6. Physical evidence for aromaticity

In <sup>1</sup>H NMR, the circulating π electrons (the **ring current**) strongly deshield protons on the outside of the ring: aromatic H appear at δ 6.5 to 8.0, compared with 4.5 to 6.5 for alkene H. Inside a large aromatic ring, the effect reverses: the inner H of [18]annulene appear near δ −3. Aromatic compounds also show IR bands near 1600 and 1500 cm<sup>−1</sup> and C–H stretches just above 3000 cm<sup>−1</sup>. In <sup>13</sup>C NMR, aromatic carbons appear at δ 120 to 150. The number of aromatic signals reveals substitution: para-disubstituted rings with two different groups show two doublets (a symmetric pattern), while ortho and meta isomers usually show four signals.

## 7. Naming benzene derivatives

Monosubstituted benzenes are named as substituent + benzene (bromobenzene, nitrobenzene), but many keep common names that IUPAC accepts as parents: toluene, phenol, aniline, anisole, benzoic acid, benzaldehyde, acetophenone, styrene. For two substituents use numbers or **ortho** (1,2), **meta** (1,3), **para** (1,4); with a named parent, the parent's group is C1 (4-nitrotoluene, 3-chloroaniline). C<sub>6</sub>H<sub>5</sub>– is a **phenyl** group (Ph) and C<sub>6</sub>H<sub>5</sub>CH<sub>2</sub>– is **benzyl** (Bn); a general aryl group is Ar.
''') + fig(fig_names(), 'Common parent names. Use o-, m-, p- or numbers for disubstituted rings; with three or more substituents always use numbers.') + ex('Aromatic, antiaromatic or nonaromatic?', 'Classify the cycloheptatrienyl cation, the cycloheptatrienyl anion and cycloheptatriene itself.',
       'Cation: seven sp<sup>2</sup> carbons in a planar ring, 6 π electrons: **aromatic**. Anion: 8 π electrons in a planar ring would be **antiaromatic** (in reality it distorts and is very hard to form). Neutral cycloheptatriene has an sp<sup>3</sup> CH_{2}: **nonaromatic**.') + ex('Counting π electrons in a heterocycle', 'How many π electrons does furan have, and how many of oxygen’s lone pairs are counted?',
       'Two C=C give 4. Oxygen is sp<sup>2</sup>: one lone pair in the p orbital (counted, 2) and one in the plane (not counted). Total **6**: aromatic.') + ex('Which N is basic?', 'Nicotine contains a pyridine ring and a pyrrolidine (saturated) ring. Which N is protonated first?',
       'The pyrrolidine N: an sp<sup>3</sup> alkylamine lone pair (conjugate acid pK_{a} ≈ 11) versus the sp<sup>2</sup> pyridine N (5.2). Neither lone pair is part of an aromatic sextet, but the sp<sup>3</sup> pair is more available.') + ex('Acidity from aromaticity', 'Explain why cyclopentadiene (pK<sub>a</sub> 16) is so much more acidic than cycloheptatriene (pK<sub>a</sub> ≈ 36).',
       'Removing H<sup>+</sup> from cyclopentadiene gives an **aromatic** 6 π electron anion. Removing H<sup>+</sup> from cycloheptatriene gives an 8 π electron anion that would be antiaromatic, so it gains no such stabilization.') + md('''
## 8. Common mistakes

- Counting the pyridine nitrogen's lone pair as π electrons (it is in the plane).
- Counting both lone pairs of furan's oxygen (only one is in the p orbital).
- Calling cyclooctatetraene antiaromatic: it is nonplanar and nonaromatic.
- Forgetting that an sp<sup>3</sup> carbon anywhere in the ring breaks the cycle.
- Calling every compound with a benzene-like drawing aromatic: check the count for ions and heterocycles.

## 9. Check yourself

- Is the cyclopropenyl anion aromatic? How many π electrons?
- Why does pyrrole protonate on carbon rather than nitrogen?
- How many π electrons does naphthalene have? Anthracene?
- Which is more basic: pyridine or piperidine? Why?

## Summary

Aromatic compounds are cyclic, planar and fully conjugated with 4n + 2 π electrons; they are unusually stable, resist addition, and show deshielded ring protons. 4n electrons in the same setting means antiaromatic; a missing p orbital or a nonplanar ring means nonaromatic. Count lone pairs only when they sit in a p orbital of the ring. Aromaticity explains the acidity of cyclopentadiene, the stability of tropylium, the weak basicity of pyridine and the non-basicity of pyrrole.
''')

CARDS = [('Hückel’s rule', 'Cyclic, planar, fully conjugated rings with 4n + 2 π electrons are aromatic.'),
         ('Antiaromatic', 'Cyclic, planar, fully conjugated with 4n π electrons: destabilized (cyclobutadiene).'),
         ('Nonaromatic', 'Not cyclic, not planar or not fully conjugated (cyclooctatetraene tub, cyclohexadiene).'),
         ('Aromatic stabilization energy of benzene', 'About 150 kJ/mol (from heats of hydrogenation).'),
         ('Frost circle', 'Polygon inscribed point-down in a circle; vertices give the π MO energy levels of a cyclic conjugated system.'),
         ('Cyclopentadienyl anion', '6 π electrons, aromatic; why cyclopentadiene has pKₐ ≈ 16.'),
         ('Tropylium cation', 'C₇H₇⁺, 6 π electrons, aromatic; stable enough to isolate as a salt.'),
         ('Pyridine', 'Aromatic; N lone pair in an sp² orbital in the plane, so it is a weak base (pKₐH 5.2).'),
         ('Pyrrole', 'Aromatic; N lone pair is part of the π sextet, so it is not basic at N.'),
         ('Furan', 'Aromatic; one O lone pair in the π system, one in the plane.'),
         ('Imidazole', 'Aromatic; one pyrrole-type N–H and one basic pyridine-type N (pKₐH 7).'),
         ('Borole', 'C₄B ring with 4 π electrons: antiaromatic and a strong Lewis acid.'),
         ('Ring current', 'Circulating π electrons deshield outer aromatic H (δ 6.5–8) and shield inner H of large annulenes.'),
         ('ortho, meta, para', '1,2-, 1,3- and 1,4-disubstituted benzene.'),
         ('Phenyl vs benzyl', 'Phenyl = C₆H₅–; benzyl = C₆H₅CH₂–.'),
         ('Naphthalene', 'Two fused benzene rings, 10 π electrons, aromatic.')]

CONCEPT = [
    ('Benzene does not react with Br<sub>2</sub> in CH<sub>2</sub>Cl<sub>2</sub> the way cyclohexene does. Why?', 'Addition would destroy the aromatic π system', ['Benzene has no π electrons', 'Br<sub>2</sub> is too large to reach the ring', 'Benzene is a strong acid'], 'An addition product is no longer aromatic and would lose about 150 kJ/mol of stabilization. With a Lewis acid, benzene does substitution instead (Chapter 3).'),
    ('All six C–C bonds of benzene are 139 pm long. This shows that', 'the π electrons are delocalized evenly around the ring', ['benzene rapidly flips between two Kekulé structures', 'benzene has three single and three double bonds', 'the ring is not planar'], 'The real molecule is the resonance hybrid; Kekulé structures are not separate species.'),
    ('Why is cyclooctatetraene not antiaromatic?', 'It adopts a nonplanar tub shape, so its p orbitals do not overlap around the ring', ['It has 10 π electrons', 'It has sp<sup>3</sup> carbons', 'It is aromatic'], 'Antiaromaticity requires planarity. COT avoids it by folding; it reacts like a normal polyene.'),
    ('Which of these increases when a compound is aromatic rather than nonaromatic?', 'its stability (lower energy than expected)', ['its reactivity toward addition', 'its heat of hydrogenation', 'its number of π electrons'], 'Aromatic stabilization lowers energy, so heats of hydrogenation are smaller and additions are disfavored.'),
    ('The N–H proton of pyrrole is more acidic (pK<sub>a</sub> ≈ 17) than that of pyrrolidine (≈ 35) mainly because', 'the pyrrolide anion keeps its aromatic sextet and spreads the charge into the ring', ['pyrrole is more basic', 'the N in pyrrole is sp<sup>3</sup>', 'pyrrolidine is aromatic'], 'Deprotonating N–H leaves the lone pair already in the π system; the new negative charge is delocalized over the aromatic ring.'),
    ('In a Frost circle for a 4n system such as cyclobutadiene, the highest occupied level', 'is a degenerate pair holding two unpaired electrons', ['is completely filled', 'is empty', 'is a single nondegenerate orbital'], 'With 4 electrons: 2 in the lowest MO, then one in each of the two degenerate nonbonding MOs: a diradical, very unstable.'),
    ('Which compound is a stable salt at room temperature?', 'tropylium bromide, C<sub>7</sub>H<sub>7</sub><sup>+</sup> Br<sup>−</sup>', ['cyclopentadienyl bromide as C<sub>5</sub>H<sub>5</sub><sup>+</sup> Br<sup>−</sup>', 'cyclobutadiene', 'cyclopropenyl anion'], 'Tropylium is aromatic (6 π electrons). The C<sub>5</sub>H<sub>5</sub><sup>+</sup> cation would be antiaromatic.'),
    ('Aromatic protons absorb at δ 6.5–8.0 in <sup>1</sup>H NMR, downfield of alkene protons, because', 'the ring current reinforces the applied field at the outer protons', ['the ring is electron-poor', 'aromatic carbons are sp hybridized', 'of hydrogen bonding'], 'Circulating π electrons create a local field that adds to B<sub>0</sub> outside the ring: deshielding.'),
    ('How many π electrons does the pyridine ring contain?', '6', ['8', '4', '5'], 'Three ring π bonds (two C=C and one C=N): 6. The N lone pair is in the plane and not counted.'),
    ('Which statement about boroles is true?', 'They are antiaromatic and strongly Lewis acidic at boron', ['They are aromatic like pyrrole', 'They are strong Brønsted bases', 'They are nonaromatic because boron is sp<sup>3</sup>'], 'Boron’s empty p orbital completes the conjugated ring with 4 π electrons. Adding a Lewis base to B makes it sp<sup>3</sup> and removes the antiaromatic cycle, so binding is very favorable.'),
    ('A ring is cyclic, planar, conjugated and has 10 π electrons. It is', 'aromatic', ['antiaromatic', 'nonaromatic', 'impossible to tell'], '10 = 4(2) + 2.'),
    ('Which ring atom type can contribute an EMPTY p orbital to an aromatic ring?', 'a carbocation carbon (or a boron)', ['an sp<sup>3</sup> carbon', 'a pyrrole-type nitrogen', 'a carbanion carbon'], 'An empty p orbital keeps the ring conjugated while adding no electrons (tropylium, cyclopropenyl cation, borole).'),
]

def aromatic_h_signals(smi):
    m = Chem.AddHs(Chem.MolFromSmiles(smi))
    rk = list(Chem.CanonicalRankAtoms(m, breakTies=False))
    cls = set()
    for a in m.GetAtoms():
        if a.GetSymbol() == 'H':
            c = a.GetNeighbors()[0]
            if c.GetIsAromatic(): cls.add(rk[a.GetIdx()])
    return len(cls)
NMRSET = ['c1ccccc1', 'Cc1ccccc1', 'Cc1ccc(C)cc1', 'Cc1ccccc1C', 'Cc1cccc(C)c1', 'Clc1ccc(Br)cc1', 'Clc1ccccc1Br', 'Clc1cccc(Br)c1', 'Cc1cc(C)cc(C)c1',
          'Brc1ccc(Br)c(Br)c1', 'Oc1ccc(O)cc1', 'Nc1ccc(Cl)cc1', 'Clc1ccc(Cl)c(Cl)c1Cl', 'COc1ccc(OC)cc1', 'Clc1cc(Cl)cc(Cl)c1', 'Cc1ccc(C)c(C)c1', 'Brc1ccccc1', 'O=[N+]([O-])c1cccc([N+](=O)[O-])c1',
          'Cc1cc(Br)ccc1Br', 'Cc1ccc2ccccc2c1', 'c1ccc2ccccc2c1']

def bank(B, n):
    def g_cls(r):
        s, k, pe, why = r.choice(AR)
        return tq('Is this species aromatic, antiaromatic or nonaromatic?', k, [x for x in ['aromatic', 'antiaromatic', 'nonaromatic'] if x != k], why, stem=s)
    t = B.add('c2_cls', n, 'Aromatic, antiaromatic or nonaromatic', g_cls, len(AR)); t['rush'] = True
    def g_pick(r):
        kind = r.choice(['aromatic', 'aromatic', 'antiaromatic'])
        right = r.choice([a for a in AR if a[1] == kind])
        wr = r.sample([a for a in AR if a[1] != kind], 3)
        return mq('Which species is %s?' % kind, right[0], [w[0] for w in wr], right[3])
    B.add('c2_pick', n, 'Find the aromatic ring', g_pick, 40)
    def g_pi(r):
        if r.random() < 0.8:
            s, k, pe, why = r.choice(AR)
        else:
            s, pe = r.choice(PI_EXTRA); why = 'Count 2 for each ring π bond and 2 for each lone pair that must sit in a p orbital to complete the ring.'
        return fill('How many π electrons are in the ring system of this species?', [pe], why, 'number', 1e-9, m=[M(s)])
    B.add('c2_pi', n, 'Count the π electrons', g_pi, 29)
    def g_base(r):
        xs = r.sample(BASES, 4)
        if min(abs(a[1] - b[1]) for a in xs for b in xs if a is not b) < 1.5: return None
        strong = r.random() < 0.65
        xs.sort(key=lambda x: -x[1] if strong else x[1])
        return mq('Which compound is the %s base?' % ('strongest' if strong else 'weakest'), xs[0][0], [x[0] for x in xs[1:]],
                  'Compare pK<sub>a</sub> values of the conjugate acids (higher = stronger base): ' + ', '.join('%s %g' % (x[2], x[1]) for x in sorted(xs, key=lambda x: -x[1])) +
                  '. sp<sup>3</sup> amine lone pairs are most available; sp<sup>2</sup> (pyridine) less; lone pairs delocalized into a ring or C=O (aniline, amide) or part of an aromatic sextet (pyrrole) are weakly basic or not basic.')
    def g_acid(r):
        sets = [('C1=CCC=C1', ['C1CCCC1', 'C1=CC=CCC=C1', 'C1=CCCC1'], 'Cyclopentadiene (pK<sub>a</sub> 16): its conjugate base is the aromatic cyclopentadienyl anion.'),
                ('C1=CC2=CC=CC=C2C1', ['C1=CCC=CC1', 'CC1=CCCC1', 'C1CC=CC1'], 'Indene (pK<sub>a</sub> ≈ 20) loses its CH<sub>2</sub> proton to give an aromatic 10 π electron anion (a cyclopentadienyl anion fused to benzene).'),
                ('c1ccc2c(c1)Cc1ccccc1-2', ['C1=CC=CCC=C1', 'C1CCCCC1', 'C=CC=C'], 'Fluorene (pK<sub>a</sub> ≈ 23): its anion contains an aromatic cyclopentadienyl unit.'),
                ('c1cc[nH]c1', ['C1CCNC1', 'C1=CCNC1', 'CCNCC'], 'Pyrrole N–H (pK<sub>a</sub> ≈ 17): the anion keeps its sextet and delocalizes the charge into the ring; saturated amines are about 35.')]
        right, wr, e = r.choice(sets)
        return mq('Which compound is the strongest acid?', right, wr, e)
    B.add('c2_base', n, 'Acidity and basicity of aromatic compounds', lambda r: g_acid(r) if r.random() < 0.12 else g_base(r), 44)
    def g_nmr(r):
        s = r.choice(NMRSET); k = aromatic_h_signals(s)
        return fill('How many signals does this compound show in the aromatic region (δ 6.5–8.5) of its <sup>1</sup>H NMR spectrum?', [k],
                    'Group the ring H atoms by symmetry; H atoms related by a mirror plane or rotation are equivalent. This compound has **%d** distinct aromatic H environment%s.' % (k, '' if k == 1 else 's'), 'number', 1e-9, m=[M(s)])
    B.add('c2_nmr', n, 'Aromatic H NMR signals', g_nmr, len(NMRSET))
    def g_name(r):
        s, names = r.choice(NAMES)
        wr = [x[1][0] for x in r.sample(NAMES, 5) if x[0] != s]
        return tq('What is the name of this compound?', names[0], wr[:3], 'Accepted names: ' + ', '.join(names) + '.', stem=s)
    B.add('c2_names', n, 'Naming benzene derivatives', g_name, 40)
    def g_namepick(r):
        s, names = r.choice(NAMES)
        wr = [x[0] for x in r.sample(NAMES, 6) if x[0] != s]
        return mq('Which structure is %s?' % names[0], s, wr[:3], '%s: %s.' % (names[0], 'o = 1,2; m = 1,3; p = 1,4. With a parent such as toluene or phenol, the parent group is carbon 1' if any(x in names[0] for x in 'opm-123456') else 'a common name IUPAC still uses'))
    B.add('c2_namepick', n, 'Draw from the name', g_namepick, 40)
    def g_con(r):
        q, a, w, e = r.choice(CONCEPT)
        return mc(q, a, w, e)
    B.add('c2_concept', n, 'Aromaticity concepts', g_con, len(CONCEPT))

def _acidmerge(B):
    pass

RANK = []
_r = random.Random('o2c2')
for s, e in [(['CCN(CC)CC', 'N', 'c1ccncc1', 'Nc1ccccc1'], 'Alkylamine (10.8) > ammonia (9.3) > pyridine (5.2) > aniline (4.6), by pK<sub>a</sub> of the conjugate acid.'),
             (['C1CCNCC1', 'c1c[nH]cn1', 'c1ccncc1', 'c1cc[nH]c1'], 'Piperidine 11.1 > imidazole 7.0 > pyridine 5.2 > pyrrole −3.8 (pK<sub>a</sub> of the conjugate acids).'),
             (['CN(C)c1ccncc1', 'c1ccncc1', 'Nc1ccccc1', 'CC(N)=O'], 'DMAP 9.6 (its NMe<sub>2</sub> donates into the ring N) > pyridine 5.2 > aniline 4.6 > acetamide −0.5.'),
             (['CN', 'Nc1ccccc1', 'O=[N+]([O-])c1ccc(N)cc1', 'c1cc[nH]c1'], 'Methylamine 10.6 > aniline 4.6 > 4-nitroaniline 1.0 > pyrrole −3.8.')]:
    for _ in range(2): RANK.append(rankm('base', 'Order these from strongest base to weakest base.', s, e, _r))
for s, e in [(['C1=CCC=C1', 'C1=CC=CCC=C1', 'C1CCCC1', 'CC'], 'Cyclopentadiene 16 (aromatic anion) > cycloheptatriene 36 > cyclopentane ≈ ethane ≈ 50.')]:
    RANK.append(rankm('acid', 'Order these from strongest acid to weakest acid.', s, e, _r))

TAP = [
    tap('basic', 'Tap the most basic atom.', 'c1cc[nH]c1CCN', [7], 'The side-chain alkylamine N (sp<sup>3</sup>, pK<sub>a</sub>H ≈ 10.6). The pyrrole N lone pair is part of the aromatic sextet.', cand=[3, 7]),
    tap('basic', 'Tap the most basic atom.', 'CN1CCC[C@H]1c1cccnc1', [1], 'Nicotine: the pyrrolidine N (sp<sup>3</sup>, pK<sub>a</sub>H ≈ 8) beats the pyridine N (sp<sup>2</sup>, ≈ 3 in nicotine).', cand=[1, 10]),
    tap('basic', 'Tap the most basic nitrogen.', 'NCCc1c[nH]cn1', [0], 'Histamine: the primary alkylamine (pK<sub>a</sub>H ≈ 9.8) beats the imidazole ring N (≈ 6).', cand=[0, 5, 7]),
    tap('basic', 'Tap the most basic nitrogen.', 'c1c[nH]cn1', [4], 'In imidazole the pyridine-type N (no H) has an in-plane lone pair; the N–H lone pair is part of the aromatic sextet.', cand=[2, 4]),
    tap('basic', 'Tap the most basic nitrogen.', 'CN(C)c1ccncc1', [6], 'DMAP: the ring N is protonated. The NMe<sub>2</sub> lone pair is delocalized into the ring and pushes density onto the ring N.', cand=[1, 6]),
    tap('basic', 'Tap the most basic nitrogen.', 'NC(=O)c1cccnc1', [7], 'Nicotinamide: the amide N lone pair is delocalized into C=O; the pyridine N is the basic site.', cand=[0, 7]),
    tap('arom', 'Tap every heteroatom whose lone pair is part of the aromatic π system.', 'c1cc[nH]c1', [3], 'Pyrrole’s N–H lone pair completes the sextet.', cand=[3]),
    tap('arom', 'Tap every heteroatom whose lone pair is part of the aromatic π system.', 'c1c[nH]cn1', [2], 'Only the N–H nitrogen; the other N already has a π bond in the ring.', cand=[2, 4]),
    tap('arom', 'Tap every heteroatom whose lone pair is part of the aromatic π system.', 'c1ccc2[nH]ccc2c1', [4], 'Indole’s N–H lone pair is in the π system (10 π electrons).', cand=[4]),
    tap('arom', 'Tap every heteroatom whose lone pair is part of the aromatic π system.', 'c1ncc2nc[nH]c2n1', [6], 'Purine: only the N–H nitrogen of the five-membered ring contributes a lone pair; the three other N are pyridine-like.', cand=[1, 4, 6, 8]),
    tap('arom', 'Tap every heteroatom whose lone pair is part of the aromatic π system.', 'c1ccoc1', [3], 'One of furan’s O lone pairs is in the π system.', cand=[3]),
    tap('arom', 'Tap every heteroatom whose lone pair is part of the aromatic π system.', 'Cc1ccc(C)[nH]1', [6], '2,5-Dimethylpyrrole: the N–H lone pair is part of the sextet.', cand=[6]),
    tap('arom', 'Tap every heteroatom whose lone pair is part of the aromatic π system.', 'c1cnc2[nH]ccc2c1', [4], '7-Azaindole: the pyrrole-type N–H contributes; the pyridine N does not.', cand=[2, 4]),
]
NAMES_ACT = [{'m': M(s), 'a': names, 'f': formula(s)} for s, names in NAMES]
SYNTH = []

PI = [('c1ccccc1', 6, 'benzene: three C=C in the ring'), ('c1ccc2ccccc2c1', 10, 'naphthalene: five ring C=C'),
      ('c1cc[nH]c1', 6, 'pyrrole: two C=C plus the N lone pair'), ('c1ccncc1', 6, 'pyridine: three C=C; the N lone pair is in an sp<sup>2</sup> orbital in the ring plane'),
      ('c1ccoc1', 6, 'furan: two C=C plus one O lone pair'), ('c1ccsc1', 6, 'thiophene: two C=C plus one S lone pair'),
      ('[cH-]1cccc1', 6, 'cyclopentadienyl anion: two C=C plus the carbanion lone pair'), ('C1=CC=CC=CC=C1', 8, 'cyclooctatetraene: four C=C (antiaromatic count, so it tub-folds)'),
      ('C1=CC=CC=C1', 6, 'benzene drawn in Kekulé form'), ('c1ccc2[nH]ccc2c1', 10, 'indole: four ring C=C plus the N–H lone pair'),
      ('C1=CC1', 2, 'cyclopropene: one C=C'), ('[CH+]1C=CC=C1', 4, 'cyclopentadienyl cation: two C=C, empty p orbital (antiaromatic)'),
      ('c1ccc2cc3ccccc3cc2c1', 14, 'anthracene: seven ring C=C'), ('c1ncc2nc[nH]c2n1', 10, 'purine: four ring C=C/C=N plus the N–H lone pair'),
      ('C1=CC=CC=CC=CC=C1', 10, 'cyclodecapentaene: five C=C (10 π, but not planar)'), ('c1ccc2c(c1)Cc1ccccc1-2', 12, 'fluorene: six ring C=C (the CH2 carbon is sp3 and contributes none)')]
DRILLS = {'pi': [{'p': 'How many π electrons are in the ring system of the compound shown?', 'a': [str(n)], 'e': e + '.', 'm': [M(s)]} for s, n, e in PI]}
DRILLS['pi'] += [{'p': 'How many π electrons are in the ring system of the tropylium cation (C<sub>7</sub>H<sub>7</sub><sup>+</sup>)?', 'a': ['6'], 'e': 'Three C=C bonds and an empty p orbital on the seventh carbon: 6 π electrons, so it is aromatic (4n + 2, n = 1).'},
                 {'p': 'How many π electrons are in the ring system of the cyclooctatetraene dianion?', 'a': ['10'], 'e': 'Four C=C plus the two added electrons: 10 π, a 4n + 2 count, and the ring flattens to become aromatic.'}]
