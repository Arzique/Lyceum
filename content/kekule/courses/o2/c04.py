from ox import *
from rx import *
from rx import _drop_o
import math, random
from rdkit import Chem

CH = dict(n=4, short='Aldehydes & Ketones', title='Aldehydes and Ketones: Nucleophilic Addition', color='#34d399')

CARB = ['CCC=O', 'CCCC=O', 'O=Cc1ccccc1', 'CC(C)=O', 'CCC(C)=O', 'O=C1CCCCC1', 'O=C1CCCC1', 'CC(=O)c1ccccc1', 'CCC(=O)CC', 'CC(C)C=O', 'CC1CCC(=O)CC1', 'O=CC1CCCCC1']
CNAME = {'CCC=O': 'propanal', 'CCCC=O': 'butanal', 'O=Cc1ccccc1': 'benzaldehyde', 'CC(C)=O': 'acetone', 'CCC(C)=O': 'butan-2-one', 'O=C1CCCCC1': 'cyclohexanone', 'O=C1CCCC1': 'cyclopentanone',
         'CC(=O)c1ccccc1': 'acetophenone', 'CCC(=O)CC': 'pentan-3-one', 'CC(C)C=O': '2-methylpropanal', 'CC1CCC(=O)CC1': '4-methylcyclohexanone', 'O=CC1CCCCC1': 'cyclohexanecarbaldehyde', 'C=O': 'formaldehyde', 'CC=O': 'acetaldehyde'}
KEYS = ['NaBH4', 'RMgBr_C', 'RMgBr_CC', 'RMgBr_c1ccccc1', 'HCN', 'acetalMe', 'acetalEG', 'imineMe', 'oxime', 'wittig1', 'wittig2', 'WK', 'redam', 'enamine', 'tollens', 'hydrazone']
WHY = {'NaBH4': 'Hydride adds to the carbonyl carbon, then the alkoxide is protonated: aldehyde → 1° alcohol, ketone → 2° alcohol.',
       'RMgBr_C': 'The Grignard carbon (a carbanion equivalent) adds to C=O; acid workup protonates the alkoxide. A new C–C bond forms.',
       'RMgBr_CC': 'The ethyl group adds to the carbonyl carbon; workup gives the alcohol with one more C–C bond.', 'RMgBr_c1ccccc1': 'The phenyl group adds to the carbonyl carbon, giving an alcohol after workup.',
       'HCN': 'Cyanide adds to C=O and the alkoxide is protonated: a cyanohydrin (new C–C bond).',
       'acetalMe': 'Acid-catalyzed addition of two ROH with loss of water gives an acetal (through the hemiacetal and an oxocarbenium ion).',
       'acetalEG': 'A diol gives a cyclic acetal (a 1,3-dioxolane); this is the standard protecting group for C=O.',
       'imineMe': 'A primary amine adds, then water is lost: an imine (C=N–R). Best at mildly acidic pH (about 4–5).', 'oxime': 'Hydroxylamine gives an oxime (C=N–OH).',
       'wittig1': 'The Wittig ylide replaces C=O with C=CH<sub>2</sub> (via an oxaphosphetane; Ph<sub>3</sub>P=O is the by-product).', 'wittig2': 'The ylide replaces C=O with C=CHCH<sub>3</sub>.',
       'WK': 'Wolff–Kishner: the hydrazone loses N<sub>2</sub> under strong base and heat; C=O becomes CH<sub>2</sub>.',
       'redam': 'Reductive amination: the imine forms and NaBH<sub>3</sub>CN reduces it to the amine.', 'enamine': 'A secondary amine cannot form a neutral imine, so it loses an α-H instead: an enamine (N–C=C).',
       'tollens': 'Aldehydes are easily oxidized to carboxylic acids (Tollens gives a silver mirror); ketones do not react.', 'hydrazone': 'Hydrazine condenses with C=O to give a hydrazone (C=N–NH<sub>2</sub>).'}
GRIG = [('C', 'CH<sub>3</sub>MgBr', 'C[Mg]Br'), ('CC', 'CH<sub>3</sub>CH<sub>2</sub>MgBr', 'CC[Mg]Br'), ('c1ccccc1', 'C<sub>6</sub>H<sub>5</sub>MgBr', 'Br[Mg]c1ccccc1'), ('CC(C)', '(CH<sub>3</sub>)<sub>2</sub>CHMgBr', 'CC(C)[Mg]Br'), ('C=C', 'CH<sub>2</sub>=CHMgBr', 'C=C[Mg]Br')]
GCARB = ['C=O', 'CC=O', 'CCC=O', 'O=Cc1ccccc1', 'CC(C)=O', 'O=C1CCCCC1', 'CCC(C)=O', 'CC(=O)c1ccccc1', 'O=C1CCCC1']

def fig_polar():
    s = txt(20, 22, 'The carbonyl group: a polarized, flat, open target', 'ti', 'start')
    s += mol_at('CC(C)=O', 30, 40, 150, 'trigonal planar, 120°')
    s += txt(122, 64, 'δ−', 'at') + txt(92, 108, 'δ+', 'at')
    s += mol_at('C[C+](C)[O-]', 230, 40, 150, 'polar resonance form')
    s += txt(330, 172, 'Nucleophiles attack C from above or below the plane at about 107° (the Bürgi–Dunitz angle).', 'sm')
    s += mol_at('CC(C)(O)C#N', 460, 40, 150, 'after addition: sp³, tetrahedral')
    s += txt(205, 90, '⟷', 'at') + arrow(392, 90, 452, 90, 'b2', '#94a3b8', 7) + txt(422, 80, 'Nu⁻', 'sm')
    return svg(660, 186, 'The carbonyl group', s)
def fig_mech():
    a = scheme([('CC(C)=O', 'ketone'), ['Nu⁻', 'adds'], ('CC(C)([O-])C#N', 'tetrahedral alkoxide'), ['H₃O⁺'], ('CC(C)(O)C#N', 'alcohol product')], 'Basic (strong) nucleophiles: add first, protonate second', w=640, mw=130)
    b = scheme([('CC(C)=O', 'ketone'), ['H⁺'], ('CC(C)=[OH+]', 'protonated C=O'), ['NuH', 'then −H⁺'], ('CC(C)(O)OC', 'addition product')], 'Weak nucleophiles: acid activates the C=O first', w=640, mw=130)
    return a + b
def fig_acetal():
    return scheme([('CC=O', 'aldehyde'), ['ROH, H⁺'], ('CC(O)OC', 'hemiacetal'), ['H⁺, −H₂O'], ('C[CH+]OC', 'oxocarbenium ion'), ['ROH, −H⁺'], ('CC(OC)OC', 'acetal')],
                  'Acetal formation: every step is reversible', w=660, mw=112)
def fig_n():
    return gallery([('CC(C)=NC', 'imine (1° amine)'), ('CC(C)=NO', 'oxime (NH₂OH)'), ('CC(C)=NN', 'hydrazone (NH₂NH₂)'), ('C=C(C)N1CCCC1', 'enamine (2° amine)'),
                    ('CNC(C)C', 'amine (reductive amination)'), ('CC(C)=NNc1ccc([N+](=O)[O-])cc1[N+](=O)[O-]', '2,4-DNP derivative')], 3, 660, 'Nitrogen nucleophiles with acetone', mw=150)
def fig_wittig():
    return scheme([('O=C1CCCCC1', 'ketone'), '+', ('C=P(c1ccccc1)(c1ccccc1)c1ccccc1', 'ylide Ph₃P=CH₂'), ['via oxaphosphetane'], ('C=C1CCCCC1', 'alkene'), '+', ('O=P(c1ccccc1)(c1ccccc1)c1ccccc1', 'Ph₃P=O')],
                  'The Wittig reaction makes a C=C exactly where the C=O was', w=660, mw=112)

def lesson():
    return md('''
Aldehydes and ketones are the center of organic synthesis. Their C=O bond is polarized: oxygen pulls electron density toward itself, leaving the carbonyl carbon partly positive and the trigonal-planar carbon wide open to attack. Almost every reaction in this chapter is **nucleophilic addition**: a nucleophile bonds to the carbonyl carbon, the carbon becomes tetrahedral, and the oxygen ends up as OH, or leaves as water if the nucleophile can form a double bond in its place.

## 1. Structure, names and properties

An **aldehyde** has at least one H on the carbonyl carbon (RCHO); a **ketone** has two carbon groups (RCOR'). IUPAC names replace the -e of the alkane with **-al** (the CHO carbon is C1, so it needs no number: butanal) or **-one** (with a number: pentan-2-one). Ring aldehydes are named as **-carbaldehyde** (cyclohexanecarbaldehyde). Common names you must know: formaldehyde (methanal), acetaldehyde (ethanal), acetone (propanone), benzaldehyde, acetophenone.

The C=O dipole gives aldehydes and ketones higher boiling points than alkanes of similar mass, but lower than alcohols (no O–H hydrogen bonding). Small ones are water-soluble because water can hydrogen-bond to the carbonyl oxygen. Spectroscopy: a strong IR C=O stretch at 1715 cm<sup>−1</sup> (ketone) or 1725 cm<sup>−1</sup> (aldehyde, plus two weak C–H stretches near 2720 and 2820), about 1690 when conjugated; the aldehyde H at δ 9–10 in <sup>1</sup>H NMR; the carbonyl carbon at δ 190–215 in <sup>13</sup>C NMR.
''') + fig(fig_polar(), 'The carbonyl carbon is electrophilic. Addition turns the flat sp² carbon into a tetrahedral sp³ carbon.') + md('''
**Reactivity.** Aldehydes are more reactive than ketones for two reasons: less steric crowding (H instead of R) and less electron donation to the partly positive carbon (alkyl groups donate, H does not). Electron-withdrawing groups make the carbon more electrophilic (Cl<sub>3</sub>C–CHO is extremely reactive); conjugation with a ring or C=C makes it less reactive. Formaldehyde > other aldehydes > ketones.

## 2. Two mechanistic patterns

- **Strong, anionic nucleophiles** (H<sup>−</sup> from NaBH<sub>4</sub> or LiAlH<sub>4</sub>, R<sup>−</sup> from Grignard and organolithium reagents, CN<sup>−</sup>, ylides) add directly. The alkoxide is protonated in a separate workup step. These additions are essentially irreversible.
- **Weak, neutral nucleophiles** (H<sub>2</sub>O, ROH, RNH<sub>2</sub>) need help: acid protonates the carbonyl oxygen, making the carbon much more electrophilic. These additions are reversible, so the conditions (excess reagent, removal of water) decide where the equilibrium lies.
''') + fig(fig_mech(), 'Addition under basic conditions (top) and under acidic conditions (bottom).') + md('''
## 3. Hydride and carbon nucleophiles

**NaBH<sub>4</sub>** (in methanol or ethanol) and **LiAlH<sub>4</sub>** (in ether, then aqueous workup) reduce aldehydes to 1° alcohols and ketones to 2° alcohols. NaBH<sub>4</sub> is mild and does not touch esters, acids or amides; LiAlH<sub>4</sub> reduces almost every carbonyl (Chapter 5). A new chirality center forms from an achiral ketone as a racemic mixture, because H<sup>−</sup> attacks both faces of the flat carbonyl equally.

**Grignard reagents** (RMgBr, made from RBr and Mg in ether) and organolithiums (RLi) act as carbanions. They add to C=O and, after acid workup, give alcohols with a new C–C bond:

- formaldehyde → 1° alcohol (RCH<sub>2</sub>OH, one carbon longer)
- other aldehydes → 2° alcohols
- ketones → 3° alcohols

Grignard reagents are also very strong bases: any O–H, N–H or terminal alkyne C–H in the molecule (or water in the solvent) destroys them. **Retrosynthesis** of an alcohol: disconnect any bond to the carbinol carbon (the carbon bearing OH); that bond came from the Grignard, the rest is the carbonyl compound. A tertiary alcohol with three different groups has three possible disconnections.

**Cyanide** adds to give a **cyanohydrin** (HCN, usually generated from NaCN and acid). The CN can later be hydrolyzed to COOH or reduced to CH<sub>2</sub>NH<sub>2</sub>.

## 4. Oxygen nucleophiles: hydrates and acetals

Water adds reversibly to give a **hydrate** (gem-diol). For most ketones the equilibrium lies far toward the ketone; for formaldehyde it lies toward the hydrate (99.9%), and electron-poor aldehydes such as chloral (Cl<sub>3</sub>CCHO) form stable hydrates.

One equivalent of alcohol gives a **hemiacetal**, which is usually unstable (except in sugars, Chapter 9, where the ring is intramolecular). With acid and excess alcohol, the hemiacetal's OH is protonated and leaves as water, giving a resonance-stabilized **oxocarbenium ion**; a second ROH adds to give the **acetal**, R<sub>2</sub>C(OR')<sub>2</sub>.
''') + fig(fig_acetal(), 'Acid-catalyzed acetal formation. The oxocarbenium ion is the key intermediate; there is no carbanion or free alkoxide under acidic conditions.') + md('''
Acetal formation is driven forward by excess alcohol and by removing water (a Dean–Stark trap); aqueous acid reverses it. Acetals are stable to bases, nucleophiles, hydrides and Grignard reagents, which makes the cyclic acetal from ethylene glycol the standard **protecting group** for aldehydes and ketones: protect, do the reaction elsewhere in the molecule, then remove the acetal with H<sub>3</sub>O<sup>+</sup>.

## 5. Nitrogen nucleophiles

Primary amines add and then lose water to give **imines** (C=N–R, also called Schiff bases); the rate is fastest near pH 4–5 (enough acid to protonate the OH so it leaves, not so much that the amine is protonated and no longer nucleophilic). Related reagents give **oxime** (NH<sub>2</sub>OH), **hydrazone** (NH<sub>2</sub>NH<sub>2</sub>) and **2,4-dinitrophenylhydrazone** (a classic test that gives colored crystals). Secondary amines cannot lose an N–H to form a neutral C=N, so they lose a proton from the α-carbon instead, giving an **enamine** (N–C=C), a useful carbon nucleophile in Chapter 6. **Reductive amination**: form the imine in the presence of NaBH<sub>3</sub>CN, which reduces C=N faster than C=O, to make amines (Chapter 7).
''') + fig(fig_n(), 'Products from acetone and nitrogen nucleophiles. Only a secondary amine gives the enamine.') + md('''
The **Wolff–Kishner reduction** heats the hydrazone with KOH: N<sub>2</sub> is lost and C=O becomes CH<sub>2</sub>. It complements the acidic Clemmensen reduction (Chapter 3).

## 6. The Wittig reaction

A **phosphorus ylide**, Ph<sub>3</sub>P=CHR (made from Ph<sub>3</sub>P, an alkyl halide and a strong base such as BuLi), attacks the carbonyl carbon. The resulting betaine/oxaphosphetane collapses to an alkene and triphenylphosphine oxide; the very strong P=O bond drives the reaction. The great advantage is that the new C=C appears exactly where the C=O was, with no rearrangement or regiochemical ambiguity. Unstabilized ylides give mainly (Z)-alkenes; ylides stabilized by a carbonyl give mainly (E).
''') + fig(fig_wittig(), 'Wittig olefination. Retrosynthesis: cut the C=C; one side becomes C=O, the other the ylide.') + md('''
## 7. Oxidation, and making aldehydes and ketones

Aldehydes are oxidized easily to carboxylic acids by chromic acid, KMnO<sub>4</sub> or even Ag<sup>+</sup> (the **Tollens test** gives a silver mirror); ketones resist oxidation. To make aldehydes and ketones: oxidize alcohols (PCC for aldehydes), ozonolyze alkenes, hydrate alkynes (Hg<sup>2+</sup>, H<sub>3</sub>O<sup>+</sup> gives methyl ketones; hydroboration gives aldehydes), Friedel–Crafts acylation (aryl ketones), or use acid derivatives (Chapter 5: DIBAL-H on esters, Gilman reagents on acid chlorides, Grignard reagents on nitriles).

## 8. Conjugate addition

In an α,β-unsaturated aldehyde or ketone, the β carbon is also electrophilic (resonance puts δ+ there). Hard, strong nucleophiles (RLi, RMgBr, LiAlH<sub>4</sub>) add **1,2** to the carbonyl carbon; soft or weaker nucleophiles (Gilman reagents R<sub>2</sub>CuLi, amines, thiols, enolates) add **1,4** to the β carbon. Chapter 6 uses 1,4-addition for the Michael reaction.
''') + ex('Grignard retrosynthesis', 'Give two Grignard routes to 2-phenylbutan-2-ol.',
          'The carbinol carbon carries CH_{3}, CH_{2}CH_{3} and C_{6}H_{5}. Cut any one: **C_{6}H_{5}MgBr + butan-2-one**, or **CH_{3}CH_{2}MgBr + acetophenone**, or CH_{3}MgBr + 1-phenylpropan-1-one. Each gives the same 3° alcohol after H_{3}O^{+}.') + ex('Protecting group strategy', 'How can you add CH<sub>3</sub>MgBr to the ester of methyl 4-oxopentanoate without touching the ketone?',
          'The Grignard would attack the ketone first. Protect it: HOCH_{2}CH_{2}OH, H<sup>+</sup> (cyclic acetal). Then 2 CH_{3}MgBr adds twice to the ester. Finally H_{3}O<sup>+</sup> both protonates the alkoxide and removes the acetal, returning the ketone.') + ex('Imine or enamine?', 'Cyclohexanone reacts with (a) methylamine, (b) pyrrolidine, each with a trace of acid.',
          '(a) A 1° amine: the carbinolamine loses water to give the **imine** N-methylcyclohexanimine. (b) A 2° amine: the iminium ion has no N–H to lose, so an α C–H is lost instead: the **enamine** 1-(cyclohex-1-en-1-yl)pyrrolidine.') + ex('Wittig planning', 'Which carbonyl compound and ylide make 2-methylbut-2-ene?',
          'Cut the C=C. Either **acetone + Ph_{3}P=CHCH_{3}** or **acetaldehyde + Ph_{3}P=C(CH_{3})_{2}**. The first uses the easier, less hindered ylide.') + md('''
## 9. Common mistakes

- Adding a Grignard reagent in the presence of OH, NH or COOH (it is destroyed by proton transfer first).
- Forgetting the workup step (H<sub>3</sub>O<sup>+</sup>) after a Grignard or LiAlH<sub>4</sub>.
- Drawing a carbanion or an alkoxide as an intermediate in acid-catalyzed acetal or imine formation.
- Using a secondary amine and drawing an imine (it gives an enamine).
- Expecting NaBH<sub>4</sub> to reduce esters or acids.
- Placing the Wittig alkene anywhere other than at the old carbonyl carbon.

## 10. Check yourself

- Rank formaldehyde, acetaldehyde and acetone by the size of their hydration equilibrium constant.
- Which Grignard and carbonyl make 1-cyclohexylethanol? Give two routes.
- Why is imine formation slow at both pH 1 and pH 10?
- What product does benzaldehyde give with Ph<sub>3</sub>P=CHCH<sub>3</sub>?

## Summary

Aldehydes and ketones react by nucleophilic addition. Strong nucleophiles (hydride, Grignard, cyanide, ylides) add irreversibly and are protonated in workup; weak ones (water, alcohols, amines) add reversibly with acid catalysis and may lose water to form C=N, C=C or acetal products. Aldehydes beat ketones in reactivity. Know the products: alcohols (hydride, Grignard), cyanohydrins, hydrates, hemiacetals and acetals (protecting groups), imines and enamines, alkenes (Wittig), and CH<sub>2</sub> (Wolff–Kishner).
''')

CARDS = [('Aldehyde vs ketone reactivity', 'Aldehydes are more reactive: less hindered and less electron-donation to the carbonyl carbon.'),
         ('NaBH₄', 'Reduces aldehydes → 1° alcohols, ketones → 2° alcohols; leaves esters, acids and amides alone.'),
         ('Grignard + formaldehyde / aldehyde / ketone', '1° / 2° / 3° alcohol after H₃O⁺ workup.'),
         ('Grignard incompatibilities', 'Destroyed by O–H, N–H, S–H, COOH and terminal alkyne C–H (and by water).'),
         ('Cyanohydrin', 'R₂C(OH)CN, from HCN (NaCN + acid) adding to C=O.'),
         ('Hydrate', 'Gem-diol R₂C(OH)₂; favored for formaldehyde and electron-poor carbonyls such as chloral.'),
         ('Hemiacetal', 'R₂C(OH)OR′; formed from one ROH; usually unstable except in cyclic sugars.'),
         ('Acetal', 'R₂C(OR′)₂; formed with acid and excess ROH, removing water; stable to base; removed by H₃O⁺.'),
         ('Oxocarbenium ion', 'R₂C=O⁺R′; the key cation intermediate in acetal formation and hydrolysis.'),
         ('Imine', 'C=N–R from an aldehyde/ketone and a 1° amine with loss of water; fastest at pH ≈ 4–5.'),
         ('Enamine', 'N–C=C from an aldehyde/ketone and a 2° amine.'),
         ('Wittig reaction', 'Ph₃P=CHR + R₂C=O → R₂C=CHR + Ph₃P=O; the C=C forms where the C=O was.'),
         ('Wolff–Kishner', 'H₂NNH₂, KOH, heat: C=O → CH₂ (basic conditions).'),
         ('Tollens test', 'Ag⁺ in NH₃ oxidizes aldehydes (silver mirror); ketones give no reaction.'),
         ('Reductive amination', 'Carbonyl + amine + NaBH₃CN → amine.'),
         ('1,2- vs 1,4-addition', 'RLi/RMgBr add to C=O (1,2); R₂CuLi, amines, thiols, enolates add to the β carbon (1,4).'),
         ('Aldehyde spectroscopy', 'IR 1725 and 2720/2820 cm⁻¹; ¹H NMR δ 9–10.')]

CONCEPT = [
    ('Why are ketones less reactive than aldehydes toward nucleophiles?', 'Two alkyl groups crowd the carbonyl carbon and donate electron density to it', ['Ketones have no π bond', 'Ketone oxygens are less electronegative', 'Aldehydes are more stable'], 'Steric hindrance and electron donation both lower the electrophilicity of a ketone carbonyl.'),
    ('Which compound has the largest equilibrium constant for hydrate formation?', 'Cl<sub>3</sub>CCHO (chloral)', ['acetone', 'acetaldehyde', 'benzaldehyde'], 'Three electron-withdrawing Cl atoms make the carbonyl carbon very electrophilic; chloral hydrate is a stable solid.'),
    ('Why is imine formation slow at pH 1?', 'Most of the amine is protonated and no longer nucleophilic', ['The carbonyl is not protonated', 'Water cannot leave', 'Imines are bases'], 'At low pH RNH<sub>3</sub><sup>+</sup> dominates; at high pH the carbinolamine OH cannot be protonated to leave. pH 4–5 balances the two.'),
    ('Acetals are useful protecting groups because they are', 'stable to bases, nucleophiles and hydride reagents, but removed by aqueous acid', ['stable to aqueous acid', 'reactive toward Grignard reagents', 'easily oxidized'], 'An acetal is an ether at the carbonyl oxidation level: no C=O to attack until acid unmasks it.'),
    ('What drives acetal formation to completion?', 'excess alcohol and removal of water', ['adding base', 'adding water', 'lowering the temperature to −78 °C'], 'Every step is reversible; Le Châtelier: remove a product (water) or flood with a reactant (ROH).'),
    ('Why does a Grignard reagent fail with 4-hydroxybutan-2-one?', 'It deprotonates the OH faster than it adds to the C=O', ['The ketone is too hindered', 'Grignard reagents do not add to ketones', 'The OH group is a meta director'], 'RMgBr is a very strong base (pK<sub>a</sub> of RH ≈ 50). Protect the OH (for example as a silyl ether) first.'),
    ('Which reagent reduces a C=N bond much faster than a C=O bond, at pH 6?', 'NaBH<sub>3</sub>CN', ['LiAlH<sub>4</sub>', 'H<sub>2</sub>NNH<sub>2</sub>, KOH', 'PCC'], 'Cyanoborohydride is a weak hydride donor that reduces the more electrophilic iminium ion selectively: ideal for reductive amination.'),
    ('The driving force of the Wittig reaction is', 'formation of the very strong P=O bond in Ph<sub>3</sub>P=O', ['loss of N<sub>2</sub>', 'aromaticity of the product', 'formation of a carbocation'], 'P=O (about 575 kJ/mol) is one of the strongest double bonds.'),
    ('NaBH<sub>4</sub> reduction of butan-2-one gives butan-2-ol as', 'a racemic mixture', ['pure (R)', 'pure (S)', 'a meso compound'], 'Hydride attacks either face of the flat carbonyl with equal probability.'),
    ('Which reagent adds 1,4 (conjugate addition) to cyclohex-2-en-1-one?', '(CH<sub>3</sub>)<sub>2</sub>CuLi', ['CH<sub>3</sub>Li', 'CH<sub>3</sub>MgBr', 'LiAlH<sub>4</sub>'], 'Soft organocuprates add to the β carbon; hard RLi, RMgBr and LiAlH<sub>4</sub> add to the carbonyl carbon.'),
    ('In <sup>1</sup>H NMR, an aldehyde proton appears at about', 'δ 9–10', ['δ 2–3', 'δ 5–6', 'δ 11–12'], 'The C=O anisotropy and electronegativity strongly deshield the CHO proton.'),
    ('A hemiacetal is', 'a carbon bearing both OH and OR', ['a carbon bearing two OR groups', 'an enol ether', 'a protonated carbonyl'], 'Hemiacetal = half-way to the acetal: one OH, one OR on the former carbonyl carbon.'),
]

NAMES = [('CCC=O', ['propanal']), ('CCCC=O', ['butanal']), ('CCCCC=O', ['pentanal']), ('CC(C)CC=O', ['3-methylbutanal']), ('CCC(C)=O', ['butan-2-one', '2-butanone', 'butanone']),
         ('CCCC(C)=O', ['pentan-2-one', '2-pentanone']), ('CCC(=O)CC', ['pentan-3-one', '3-pentanone']), ('CC(C)CC(C)=O', ['4-methylpentan-2-one', '4-methyl-2-pentanone']),
         ('O=C1CCCCC1', ['cyclohexanone']), ('O=C1CCCC1', ['cyclopentanone']), ('CC1CCCCC1=O', ['2-methylcyclohexanone', '2-methylcyclohexan-1-one']), ('CC1CCCC(=O)C1', ['3-methylcyclohexanone', '3-methylcyclohexan-1-one']),
         ('C=CC(C)=O', ['but-3-en-2-one', '3-buten-2-one']), ('CCCCCCC=O', ['heptanal']), ('CC(C)C(=O)C(C)C', ['2,4-dimethylpentan-3-one', '2,4-dimethyl-3-pentanone']),
         ('CCC(=O)c1ccccc1', ['1-phenylpropan-1-one', 'propiophenone', '1-phenyl-1-propanone']), ('O=CCCc1ccccc1', ['3-phenylpropanal']), ('O=CC1CCCCC1', ['cyclohexanecarbaldehyde']),
         ('CC(C)C=O', ['2-methylpropanal']), ('CCCC(=O)CCC', ['heptan-4-one', '4-heptanone']), ('CC=CC=O', ['but-2-enal', '2-butenal', 'crotonaldehyde']), ('O=CCC(Cl)C', ['3-chlorobutanal'])]

def bank(B, n):
    def g_rx(r):
        s = r.choice(CARB); k = r.choice(KEYS)
        p = apply(k, s)
        if not p: return None
        wr = []
        for k2 in r.sample(KEYS, len(KEYS)):
            q = apply(k2, s)
            if q and q != p and q not in wr: wr.append(q)
        return mq('What is the product when %s reacts with %s?' % (CNAME.get(s, 'this compound'), REAG[k][0]), p, wr[:3], WHY[k], stem=s)
    t = B.add('c4_rx', n, 'Nucleophilic addition products', g_rx, 90); t['rush'] = True
    def g_reag(r):
        s = r.choice(CARB); k = r.choice(KEYS)
        p = apply(k, s)
        if not p: return None
        wr = [REAG[k2][0] for k2 in r.sample(KEYS, len(KEYS)) if k2 != k and apply(k2, s) != p and REAG[k2][0] != REAG[k][0]]
        return tq('Which reagent converts the first structure into the second?', REAG[k][0], wr[:3], WHY[k], stem=[s, p], ml=['start', 'product'])
    B.add('c4_reag', n, 'Choose the carbonyl reagent', g_reag, 70)
    def g_grig(r):
        R, lab, gsm = r.choice(GRIG); c = r.choice(GCARB)
        p = rx1(AK + '>>[C:1](-%s)-[O:2]' % R, c)
        if not p: return None
        wrong = []
        for R2, l2, g2 in GRIG:
            for c2 in GCARB:
                q = rx1(AK + '>>[C:1](-%s)-[O:2]' % R2, c2)
                if q and q != p: wrong.append(g2 + '.' + c2)
        r.shuffle(wrong)
        # other correct pairs give the same product: exclude them
        good = gsm + '.' + c
        return mq('Which Grignard reagent and carbonyl compound give this alcohol after H<sub>3</sub>O<sup>+</sup> workup?', good, wrong[:3],
                  'Disconnect a bond to the carbinol carbon: the group you cut off was the Grignard (%s); the carbinol carbon with its other groups was the C=O compound (%s). Other disconnections can also work.' % (lab, CNAME.get(c, 'the carbonyl compound')), stem=p)
    B.add('c4_grig', n, 'Grignard retrosynthesis', g_grig, 40, lv=2)
    def g_class(r):
        R, lab, gsm = r.choice(GRIG); c = r.choice(GCARB)
        p = rx1(AK + '>>[C:1](-%s)-[O:2]' % R, c)
        m = Chem.MolFromSmiles(p)
        patt = {'1°': '[CH2][OH]', '2°': '[CH1;!$(C=*)]([#6])([#6])[OH]', '3°': '[CX4;H0]([#6])([#6])([#6])[OH]'}
        k = next(k for k, v in patt.items() if m.HasSubstructMatch(Chem.MolFromSmarts(v)))
        return tq('%s adds to %s; after workup, what class of alcohol forms?' % (lab, CNAME.get(c, 'this carbonyl compound')), k + ' alcohol', [x + ' alcohol' for x in ['1°', '2°', '3°'] if x != k] + ['a carboxylic acid'],
                  'Formaldehyde → 1°, other aldehydes → 2°, ketones → 3°: the carbinol carbon ends up bonded to as many carbons as it had plus one.', stem=c)
    B.add('c4_class', n, 'Grignard: 1°, 2° or 3° alcohol?', g_class, 40)
    def g_wit(r):
        c = r.choice(GCARB[1:]); y = r.choice([('wittig1', 'C=P(c1ccccc1)(c1ccccc1)c1ccccc1'), ('wittig2', 'CC=P(c1ccccc1)(c1ccccc1)c1ccccc1')])
        p = apply(y[0], c)
        if not p: return None
        wr = []
        for c2 in GCARB[1:]:
            for y2 in ['C=P(c1ccccc1)(c1ccccc1)c1ccccc1', 'CC=P(c1ccccc1)(c1ccccc1)c1ccccc1', 'CCC=P(c1ccccc1)(c1ccccc1)c1ccccc1']:
                if (c2, y2) != (c, y[1]):
                    q = _drop_o(ak('[C:1]=' + y2.split('=P')[0].replace('C', 'C', 1) + '.[O:2]', c2)) if False else None
                    wr.append(c2 + '.' + y2)
        r.shuffle(wr)
        # make sure distractors give a different alkene
        def wp(pair):
            c2, y2 = pair.split('.', 1)
            tail = {'C=P(c1ccccc1)(c1ccccc1)c1ccccc1': 'C', 'CC=P(c1ccccc1)(c1ccccc1)c1ccccc1': 'CC', 'CCC=P(c1ccccc1)(c1ccccc1)c1ccccc1': 'CCC'}[y2]
            return _drop_o(ak('[C:1]=%s.[O:2]' % tail, c2))
        wr = [w for w in wr if wp(w) != p][:3]
        return mq('Which carbonyl compound and ylide give this alkene by a Wittig reaction?', c + '.' + y[1], wr, 'Cut the C=C: one carbon was the C=O carbon of %s, the other was the ylide carbon.' % CNAME.get(c, 'the carbonyl compound'), stem=p)
    B.add('c4_wittig', n, 'Wittig retrosynthesis', g_wit, 30, lv=2)
    def g_int(r):
        c = r.choice(['CC(C)=O', 'CC=O', 'O=C1CCCCC1', 'CCC=O', 'CC(=O)c1ccccc1'])
        kind = r.choice(['acetal', 'imine'])
        if kind == 'acetal':
            right = r.choice([ak('[C:1](-OC)-[O:2]', c), _drop_o(ak('[C+:1]-OC.[O:2]', c)), ak('[C:1]=[OH+:2]', c)])
            wr = [ak('[C:1](-OC)-[O-:2]', c), ak('[C-:1]-[O:2]', c), (enamine(c, 'O') or ak('[C:1](-C)-[O:2]', c)), ak('[C:1](-[O-])-[O-:2]', c)]
            e = 'Acid-catalyzed acetal formation goes: protonated C=O → hemiacetal → protonated hemiacetal → oxocarbenium ion → protonated acetal → acetal. Under acid, no alkoxide or carbanion forms.'
            q = 'Which species is an intermediate in the acid-catalyzed reaction of %s with excess methanol?' % CNAME.get(c, 'this compound')
        else:
            right = r.choice([ak('[C:1](-NC)-[O:2]', c), _drop_o(ak('[C:1]=[NH+]C.[O:2]', c)), ak('[C:1](-[NH2+]C)-[O-:2]', c)])
            wr = [ak('[C-:1]-[O:2]', c), ak('[C:1](-N(C)C)-[O:2]', c), _drop_o(ak('[C+:1].[O:2]', c)), ak('[C:1](-C)-[O:2]', c)]
            e = 'Imine formation: the amine adds (zwitterion → carbinolamine), the OH is protonated and leaves as water, giving an iminium ion, which loses H<sup>+</sup> from N.'
            q = 'Which species is an intermediate when %s reacts with CH<sub>3</sub>NH<sub>2</sub> (mild acid)?' % CNAME.get(c, 'this compound')
        wr = [w for w in wr if w and w != right]
        if not right or len(wr) < 3: return None
        return mq(q, right, wr[:3], e, stem=c)
    B.add('c4_int', n, 'Mechanism intermediates (acetal, imine)', g_int, 40)
    def g_name(r):
        s, names = r.choice(NAMES)
        wr = [x[1][0] for x in r.sample(NAMES, 5) if x[0] != s]
        return tq('What is the IUPAC name of this compound?', names[0], wr[:3], 'Accepted: ' + ', '.join(names) + '. Aldehyde carbon = C1 (-al); ketones get the lowest number for the C=O (-one).', stem=s)
    B.add('c4_names', n, 'Naming aldehydes and ketones', g_name, 40)
    def g_con(r):
        q, a, w, e = r.choice(CONCEPT)
        return mc(q, a, w, e)
    B.add('c4_concept', n, 'Carbonyl concepts', g_con, len(CONCEPT))
    def g_count(r):
        R, lab, gsm = r.choice(GRIG); c = r.choice(GCARB)
        p = rx1(AK + '>>[C:1](-%s)-[O:2]' % R, c)
        nC = sum(1 for a in Chem.MolFromSmiles(p).GetAtoms() if a.GetSymbol() == 'C')
        return fill('%s adds to %s, then H<sub>3</sub>O<sup>+</sup>. How many carbons does the product have?' % (lab, CNAME.get(c, 'the carbonyl compound')), [nC], 'Carbons add up: the Grignard brings its R group, the carbonyl compound keeps all of its carbons. Product has **%d** C.' % nC, 'number', 1e-9, m=[M(c)])
    B.add('c4_count', n, 'Carbon bookkeeping', g_count, 40)

RANK = []
_r = random.Random('o2c4')
for s in [['C=O', 'CC=O', 'CC(C)=O', 'CC(C)(C)C(=O)C(C)(C)C'], ['ClC(Cl)(Cl)C=O', 'CC=O', 'O=Cc1ccccc1', 'CC(C)=O'], ['C=O', 'CCC=O', 'CCC(C)=O', 'CC(=O)c1ccccc1']]:
    for _ in range(2): RANK.append(rankm('acyl', 'Order by reactivity toward nucleophilic addition (most reactive first).', s, 'Less hindrance and more electron withdrawal → more electrophilic C=O. Formaldehyde and chloral are most reactive; conjugated and crowded ketones least.', _r))

TAP = [tap('elec', 'Tap the carbonyl carbon that reacts fastest with NaBH<sub>4</sub>.', 'CC(=O)CCC=O', [5], 'The aldehyde carbon: less hindered and less electron-rich than the ketone.', cand=[1, 5]),
       tap('elec', 'Tap the carbon that a Gilman reagent (R<sub>2</sub>CuLi) attacks.', 'CC=CC(C)=O', [1], 'Cuprates add 1,4: to the β carbon of the α,β-unsaturated ketone.', cand=[1, 2, 3]),
       tap('elec', 'Tap the carbon that CH<sub>3</sub>Li attacks.', 'CC=CC(C)=O', [3], 'Organolithiums add 1,2: directly to the carbonyl carbon.', cand=[1, 2, 3]),
       tap('elec', 'Tap the carbonyl carbon that reacts fastest with a Grignard reagent.', 'CC(=O)CCC(=O)OC', [1], 'Ketones are much more electrophilic than esters (the ester O donates into its C=O).', cand=[1, 5]),
       tap('elec', 'Tap the most electrophilic carbon.', 'O=CC1CCC(=O)CC1', [1], 'The aldehyde C beats the ring ketone C.', cand=[1, 5]),
       tap('elec', 'Tap the carbon attacked by an amine in a Michael (1,4) addition.', 'C=CC(=O)OC', [0], 'The β carbon of the acrylate ester.', cand=[0, 1, 2]),
       tap('elec', 'Tap the carbonyl carbon a hydride attacks first.', 'O=C(C)c1ccc(C=O)cc1', [7], 'Aldehyde beats aryl ketone.', cand=[1, 7])]
NAMES_ACT = [{'m': M(s), 'a': names, 'f': formula(s)} for s, names in NAMES]

def _synth():
    r = random.Random('o2c4s'); out = []
    paths = [('CCCO', ['PCC', 'RMgBr_CC']), ('CC(O)C', ['PCC', 'wittig1']), ('OC1CCCCC1', ['PCC', 'RMgBr_C', 'H2SO4heat']), ('CCC=C', ['HB', 'PCC', 'redam']),
             ('C=C1CCCCC1', ['O3', 'RMgBr_c1ccccc1']), ('CCCO', ['PCC', 'wittig2']), ('O=C1CCCCC1', ['RMgBr_C', 'H2SO4heat', 'O3']), ('CC(C)=C', ['O3', 'HCN'])]
    pool = ['PCC', 'Jones', 'NaBH4', 'RMgBr_C', 'RMgBr_CC', 'RMgBr_c1ccccc1', 'HCN', 'wittig1', 'wittig2', 'redam', 'acetalEG', 'H2SO4heat', 'O3', 'HB', 'H3O', 'WK', 'PBr3']
    for start, keys in paths:
        cur = start; path = [M(start)]; steps = []; ok = True
        for k in keys:
            nxt = apply(k, cur)
            if not nxt: ok = False; break
            opts, got = [REAG[k][0]], [M(nxt)]
            for k2 in r.sample(pool, len(pool)):
                if k2 == k or len(opts) == 4: continue
                g = apply(k2, cur)
                if g and g != nxt and REAG[k2][0] not in opts: opts.append(REAG[k2][0]); got.append(M(g))
            if len(opts) < 3: ok = False; break
            steps.append({'ok': [REAG[k][0]], 'opts': opts, 'got': got}); cur = nxt; path.append(M(nxt))
        if ok: out.append({'path': path, 'steps': steps})
    return out
SYNTH = _synth()
