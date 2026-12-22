from ox import *
from rx import *
import random

CH = dict(n=0, short='OChem I Review', title='Review: The Organic Chemistry I Toolkit', color='#94a3b8')

FG = [  # (SMILES, functional group)
    ('CCC=C', 'alkene'), ('CC#CC', 'alkyne'), ('CCCO', 'alcohol'), ('CCOCC', 'ether'), ('CCC=O', 'aldehyde'),
    ('CCC(C)=O', 'ketone'), ('CCC(=O)O', 'carboxylic acid'), ('CCC(=O)OC', 'ester'), ('CCC(N)=O', 'amide'),
    ('CCCN', 'amine'), ('CCC#N', 'nitrile'), ('CCCBr', 'alkyl halide'), ('CCS', 'thiol'), ('CC1CO1', 'epoxide'),
    ('CCC(=O)Cl', 'acid chloride'), ('CC(=O)OC(C)=O', 'anhydride'), ('Oc1ccccc1', 'phenol'), ('Cc1ccccc1', 'arene'),
    ('O=C1CCCC1', 'ketone'), ('OC1CCCCC1', 'alcohol'), ('C1CCOC1', 'ether'), ('O=CC1CCCCC1', 'aldehyde'),
    ('CC(C)C(=O)O', 'carboxylic acid'), ('O=C1CCCCO1', 'ester'), ('CNC(C)=O', 'amide'), ('CCN(C)C', 'amine'),
    ('N#CC1CCCC1', 'nitrile'), ('ClC1CCCCC1', 'alkyl halide'), ('C1=CCCCC1', 'alkene'), ('C#CC1CCCC1', 'alkyne'),
    ('O=C(Cl)c1ccccc1', 'acid chloride'), ('O=C1OC(=O)CC1', 'anhydride'), ('Cc1ccc(O)cc1', 'phenol'), ('CCCCS', 'thiol')]
CONFUSE = {'aldehyde': ['ketone', 'carboxylic acid', 'alcohol'], 'ketone': ['aldehyde', 'ester', 'ether'], 'ester': ['ketone', 'ether', 'carboxylic acid', 'anhydride'],
           'ether': ['alcohol', 'ester', 'epoxide'], 'amide': ['amine', 'ester', 'ketone'], 'amine': ['amide', 'nitrile', 'imine'],
           'alcohol': ['phenol', 'ether', 'aldehyde'], 'phenol': ['alcohol', 'arene', 'ether'], 'carboxylic acid': ['ester', 'alcohol', 'aldehyde'],
           'nitrile': ['amine', 'alkyne', 'amide'], 'acid chloride': ['alkyl halide', 'ester', 'anhydride'], 'anhydride': ['ester', 'ether', 'acid chloride'],
           'alkyl halide': ['acid chloride', 'alkene', 'amine'], 'thiol': ['alcohol', 'ether', 'sulfide'], 'epoxide': ['ether', 'alcohol', 'ketone'],
           'alkene': ['alkyne', 'arene', 'alkane'], 'alkyne': ['alkene', 'nitrile', 'alkane'], 'arene': ['alkene', 'phenol', 'alkane']}

PKA = [('FC(F)(F)C(=O)O', 0.5, 'trifluoroacetic acid'), ('ClCC(=O)O', 2.9, 'chloroacetic acid'), ('CC(=O)O', 4.8, 'acetic acid'),
       ('O=[N+]([O-])c1ccc(O)cc1', 7.2, '4-nitrophenol'), ('CC(=O)CC(C)=O', 9.0, 'pentane-2,4-dione'), ('Oc1ccccc1', 10.0, 'phenol'),
       ('CCS', 10.6, 'ethanethiol'), ('CCOC(=O)CC(=O)OCC', 13.0, 'diethyl malonate'), ('O', 15.7, 'water'), ('CCO', 16.0, 'ethanol'),
       ('CC(C)=O', 19.2, 'acetone'), ('C#C', 25.0, 'ethyne'), ('N', 36.0, 'ammonia'), ('C=C', 44.0, 'ethene'), ('CC', 50.0, 'ethane'),
       ('CC(C)(C)O', 18.0, 'tert-butanol'), ('CC#N', 25.0, 'acetonitrile (α-H)'), ('c1ccccc1', 43.0, 'benzene')]

ALKENES = ['CC=C', 'CC(C)=C', 'CCC=C', 'CC(C)=CC', 'C1=CCCCC1', 'CC1=CCCCC1', 'C=CCCCC', 'CCC(C)=C', 'C=C1CCCCC1', 'CC1=CCCC1', 'CCC(CC)=C']
AREAG = ['HBr', 'HCl', 'HBrROOR', 'H3O', 'HB', 'Br2', 'Br2H2O', 'H2', 'mCPBA', 'OsO4', 'O3']
AWHY = {'HBr': 'Markovnikov addition: H goes to the less substituted alkene carbon, so Br ends up on the carbon that gives the more stable carbocation.',
        'HCl': 'Markovnikov addition through the more stable carbocation: Cl on the more substituted carbon.',
        'HBrROOR': 'Peroxides start a radical chain: Br• adds first to the less substituted carbon to make the more stable radical, so Br ends up anti-Markovnikov.',
        'H3O': 'Acid-catalyzed hydration is Markovnikov: OH on the more substituted carbon (via the more stable carbocation).',
        'HB': 'Hydroboration–oxidation is anti-Markovnikov and syn: B (then OH) goes to the less hindered, less substituted carbon.',
        'Br2': 'Br<sub>2</sub> adds through a bromonium ion: one Br on each alkene carbon, anti.',
        'Br2H2O': 'In water, the bromonium ion is opened by H<sub>2</sub>O at the more substituted carbon: a bromohydrin with OH on the more substituted carbon, Br on the other.',
        'H2': 'Catalytic hydrogenation adds H<sub>2</sub> syn and removes the C=C: an alkane.',
        'mCPBA': 'A peroxyacid transfers one O to the alkene in one step: an epoxide.',
        'OsO4': 'OsO<sub>4</sub> adds both O atoms to the same face: a syn 1,2-diol.',
        'O3': 'Ozonolysis cuts the C=C; each alkene carbon becomes a C=O (a ring alkene gives one chain with two carbonyls).'}
ALCS = ['CCCCO', 'CC(O)CC', 'OC1CCCCC1', 'CC(C)CO', 'OCc1ccccc1', 'CC(O)c1ccccc1', 'CCCCCO', 'OCC1CCCCC1', 'CC(C)C(C)O', 'OC1CCCC1', 'CC(O)CCC']
OREAG = ['PCC', 'Jones', 'PBr3', 'SOCl2', 'H2SO4heat']
OWHY = {'PCC': 'PCC is a mild oxidant: a 1° alcohol stops at the aldehyde, a 2° alcohol gives a ketone.',
        'Jones': 'Chromic acid in water oxidizes a 1° alcohol all the way to the carboxylic acid (through the hydrate of the aldehyde); a 2° alcohol gives a ketone.',
        'PBr3': 'PBr<sub>3</sub> turns OH into a good leaving group and bromide displaces it (S<sub>N</sub>2, no rearrangement).',
        'SOCl2': 'SOCl<sub>2</sub> with pyridine replaces OH with Cl.',
        'H2SO4heat': 'Hot concentrated acid dehydrates the alcohol (E1 for 2° and 3°); the major alkene is the more substituted one (Zaitsev).'}

SUB = [('CBr', 'methyl'), ('CI', 'methyl'), ('CCCBr', '1°'), ('CCCCBr', '1°'), ('CC(Br)C', '2°'), ('BrC1CCCCC1', '2°'), ('CCC(Br)C', '2°'),
       ('CC(C)(C)Br', '3°'), ('CCC(C)(C)Cl', '3°'), ('CC1(Br)CCCCC1', '3°')]
COND = [  # (reagent text, kind) kind: 'nuc' strong nuc weak base; 'base' strong base; 'bulky'; 'weak' (solvolysis)
    ('NaCN, DMSO', 'nuc'), ('NaN<sub>3</sub>, DMF', 'nuc'), ('NaI, acetone', 'nuc'), ('NaSCH<sub>3</sub>, DMSO', 'nuc'),
    ('NaOCH<sub>2</sub>CH<sub>3</sub>, ethanol, heat', 'base'), ('NaOH, ethanol, heat', 'base'), ('KOC(CH<sub>3</sub>)<sub>3</sub>, heat', 'bulky'),
    ('H<sub>2</sub>O, 25 °C', 'weak'), ('CH<sub>3</sub>OH, 25 °C', 'weak')]
def mech(deg, kind):
    if deg == 'methyl' and kind == 'bulky': return None, ''
    if deg == '3°' and kind == 'nuc': return None, ''
    if deg in ('methyl', '1°'):
        if kind == 'bulky': return 'E2', 'A bulky base cannot reach the carbon of a 1° halide easily, so it removes a β-H: E2.'
        if kind == 'weak': return None, ''
        return 'S<sub>N</sub>2', 'Unhindered carbon and a strong nucleophile: backside attack, S<sub>N</sub>2. 1° and methyl halides never ionize to carbocations.'
    if deg == '2°':
        if kind == 'nuc': return 'S<sub>N</sub>2', 'A 2° carbon with a good nucleophile that is a weak base, in a polar aprotic solvent: S<sub>N</sub>2 with inversion.'
        if kind in ('base', 'bulky'): return 'E2', 'A 2° halide with a strong base and heat: E2 wins over substitution.'
        return 'S<sub>N</sub>1', '2° with only a weak nucleophile in a protic solvent: slow ionization, mainly S<sub>N</sub>1 (with some E1).'
    if kind in ('base', 'bulky'): return 'E2', 'A 3° halide cannot do S<sub>N</sub>2; with a strong base it does E2.'
    if kind == 'weak': return 'S<sub>N</sub>1', 'A 3° halide in a polar protic solvent with no strong base ionizes to a 3° carbocation: S<sub>N</sub>1 (some E1).'
    return 'E2', 'A 3° carbon is too hindered for S<sub>N</sub>2; anions such as CN<sup>−</sup> act as bases here, so elimination (E2) dominates.'

OXPAIRS = [('CCO', 'CC=O', 'oxidation'), ('CC(C)=O', 'CC(C)O', 'reduction'), ('C=CC', 'CCC', 'reduction'), ('C=CC', 'OCC(C)O', 'oxidation'),
           ('C=CC', 'CC(C)O', 'neither'), ('CCBr', 'CCO', 'neither'), ('CC=O', 'CC(=O)O', 'oxidation'), ('CC(=O)OC', 'CCO', 'reduction'),
           ('C1=CCCCC1', 'C1CCC2OC2C1', 'oxidation'), ('CC#CC', 'CC=CC', 'reduction'), ('CC(=O)O', 'CC(=O)Cl', 'neither'),
           ('CC#N', 'CCN', 'reduction'), ('CC(C)=O', 'CC(C)=NC', 'neither'), ('CCO', 'CC(=O)O', 'oxidation'), ('C=CC', 'CC(Br)C', 'neither'),
           ('C=CC', 'BrCC(C)Br', 'oxidation'), ('CC=O', 'CCO', 'reduction'), ('OC1CCCCC1', 'C1=CCCCC1', 'neither'), ('CC(O)C', 'CC(Cl)C', 'neither'),
           ('CC(=O)O', 'CCO', 'reduction'), ('CC#C', 'CC(C)=O', 'neither')]

def fig_fg():
    items = [('CC=C', 'alkene'), ('CC#C', 'alkyne'), ('CCO', 'alcohol'), ('COC', 'ether'), ('CC=O', 'aldehyde'), ('CC(C)=O', 'ketone'),
             ('CC(=O)O', 'carboxylic acid'), ('CC(=O)OC', 'ester'), ('CC(N)=O', 'amide'), ('CC(=O)Cl', 'acid chloride'), ('CCN', 'amine'), ('CC#N', 'nitrile')]
    return gallery(items, 6, 660, 'Functional groups you must recognize instantly', mw=96)

def fig_pka():
    s = txt(20, 22, 'A pKₐ ladder: lower pKₐ, stronger acid, weaker conjugate base', 'ti', 'start')
    x0, x1, y = 30, 640, 110
    s += arrow(x0, y, x1, y, 'b2', '#94a3b8', 9)
    X = lambda p: x0 + 10 + (p + 8) / 60 * (x1 - x0 - 30)
    pts = [(-7, 'HCl', -1), (4.8, 'RCOOH', 1), (9, 'β-diketone', -2), (10, 'phenol', 2), (15.7, 'H₂O', -1), (17, 'ROH', 1), (19.5, 'ketone α-H', -2),
           (25, 'RC≡CH', -1), (36, 'NH₃', 1), (44, 'alkene C–H', -1), (50, 'alkane', 1)]
    for p, lab, t in pts:
        xx = X(p); d = 1 if t > 0 else -1; k = abs(t)
        yl = y + d * (18 + 30 * (k - 1))
        s += ln(xx, y - 6, xx, y + 6, 'b2') + (ln(xx, y + d * 6, xx, yl - d * 12, 'b', ' style="stroke:#475569"') if k > 1 else '')
        s += txt(xx, yl + (4 if d > 0 else 0), '%g  %s' % (p, lab), 'sm')
    s += txt(x0, 186, 'strong acids', 'at', 'start') + txt(x1 - 10, 186, 'very weak acids (strong conjugate bases)', 'at', 'end')
    s += txt(330, 208, 'An acid–base reaction favors the side with the weaker acid (higher pKₐ).', 'sm')
    return svg(660, 220, 'pKa ladder', s)

def fig_ox():
    return scheme([('C', 'methane'), ['[O]'], ('CO', 'methanol'), ['[O]'], ('C=O', 'formaldehyde'), ['[O]'], ('O=CO', 'formic acid'), ['[O]'], ('O=C=O', 'CO₂')],
                  'Oxidation levels of carbon: each step adds a bond to O or removes a bond to H', w=660, mw=92)

def fig_wheel():
    s0 = 'CC1=CCCCC1'
    sp = [('HBr', apply('HBr', s0), 'Markovnikov'), ('HBr, ROOR', apply('HBrROOR', s0), 'anti-Markovnikov'), ('H₂O, H₂SO₄', apply('H3O', s0), 'Markovnikov OH'),
          ('BH₃; H₂O₂, NaOH', apply('HB', s0), 'anti-Markovnikov, syn'), ('mCPBA', apply('mCPBA', s0), 'epoxide'), ('OsO₄', apply('OsO4', s0), 'syn diol'),
          ('O₃; (CH₃)₂S', apply('O3', s0), 'cleavage'), ('Br₂', apply('Br2', s0), 'anti dibromide')]
    return wheel(s0, sp, title='One alkene, eight reagents: the Organic Chemistry I addition map')

def lesson():
    return md('''
Organic Chemistry II builds directly on the first semester. Conjugated and aromatic systems, carbonyl compounds and amines are new, but every reaction you will meet is still a nucleophile attacking an electrophile, an acid meeting a base, or a bond forming as another breaks. This review chapter collects the ideas you will use every day: functional groups, curved arrows, pK<sub>a</sub> values, oxidation levels, the substitution and elimination decision, and the alkene and alcohol reactions that later chapters assume you know. If a later explanation says "this is just an S<sub>N</sub>2" or "Markovnikov, as usual", this is where to check.

## 1. Functional groups

A **functional group** is the part of a molecule where its reactions happen. The carbon skeleton mostly comes along for the ride. Recognize these at a glance, from bond-line drawings, without counting atoms:
''') + fig(fig_fg(), 'The common functional groups. The carbonyl family (aldehyde through nitrile on the second row) is the main subject of Chapters 4 to 6.') + md('''
Pay special attention to the carbonyl family. An **aldehyde** has H on the C=O carbon; a **ketone** has two carbons there. A **carboxylic acid** has OH on the carbonyl carbon; an **ester** has OR; an **amide** has N; an **acid chloride** has Cl; an **anhydride** has O–C=O. The atom attached to the carbonyl decides the reactivity, which is the whole story of Chapter 5. Do not confuse an amide (N on C=O) with an amine (N on an sp<sup>3</sup> carbon), or a phenol (OH on a benzene ring) with an alcohol (OH on sp<sup>3</sup> carbon): they behave very differently.

## 2. Nucleophiles, electrophiles and curved arrows

A **nucleophile** ("nucleus-lover") donates an electron pair: an anion (HO<sup>−</sup>, CN<sup>−</sup>, an enolate), a lone pair (NH<sub>3</sub>, H<sub>2</sub>O, an amine), or a π bond (an alkene, an aromatic ring, an enol). An **electrophile** accepts an electron pair: a carbocation, a proton, a carbon bonded to a leaving group, or the carbon of a C=O, which carries a partial positive charge because O pulls electron density toward itself.

A **curved arrow** shows an electron pair moving. It always starts at electrons (a lone pair or a bond) and points to where they go (an atom, or between two atoms to make a new bond). Never draw an arrow from a positive charge or from a hydrogen atom. Every mechanism in this course is built from four elementary moves: nucleophilic attack, loss of a leaving group, proton transfer, and rearrangement. Organic Chemistry I used them for S<sub>N</sub>1, S<sub>N</sub>2, E1, E2 and alkene additions; carbonyl chemistry uses exactly the same moves.

## 3. Acids, bases and pK<sub>a</sub>

pK<sub>a</sub> = −log K<sub>a</sub>. The lower the pK<sub>a</sub>, the stronger the acid and the weaker (more stable) its conjugate base. An acid–base equilibrium lies toward the **weaker acid**: hydroxide (pK<sub>a</sub> of water 15.7) fully deprotonates a carboxylic acid (pK<sub>a</sub> 5) but only partly deprotonates a ketone (pK<sub>a</sub> 19 to 20), which is why Chapter 6 needs LDA, the conjugate base of diisopropylamine (pK<sub>a</sub> 36), to make enolates completely.
''') + fig(fig_pka(), 'Approximate pKₐ values. Memorize the landmarks: acids 5, phenols 10, water 16, ketones 20, alkynes 25, amines 36, alkanes 50.') + md('''
To compare acids without a table, look at the conjugate base and ask what stabilizes the negative charge (remember **ARIO**):

- **Atom**: across a row, more electronegative is better (CH<sub>3</sub><sup>−</sup> < NH<sub>2</sub><sup>−</sup> < HO<sup>−</sup>); down a column, bigger is better (HF is weaker than HI; thiols are more acidic than alcohols).
- **Resonance**: delocalized charge is stabilized. Carboxylic acids beat alcohols by 11 pK<sub>a</sub> units; phenols beat alcohols because the phenoxide charge spreads into the ring; ketone α-H atoms are acidic because the enolate is a resonance hybrid.
- **Induction**: nearby electronegative atoms pull charge away. Chloroacetic acid (2.9) is stronger than acetic acid (4.8); trifluoroacetic acid (0.5) is stronger still. The effect fades with distance.
- **Orbital**: more s character holds electrons closer. sp C–H (alkyne, 25) is far more acidic than sp<sup>2</sup> (44) or sp<sup>3</sup> (50).

## 4. Oxidation levels

In organic chemistry, **oxidation** at carbon means gaining bonds to O (or N, halogen) or losing bonds to H; **reduction** is the reverse. Adding H–X or H<sub>2</sub>O across a C=C is neither (one carbon gains a bond to H, the other a bond to X). Thinking in oxidation levels tells you immediately what kind of reagent a conversion needs: alcohol to ketone needs an oxidant (PCC, chromic acid); ester to alcohol needs a hydride (LiAlH<sub>4</sub>); acid to acid chloride needs neither, only SOCl<sub>2</sub>.
''') + fig(fig_ox(), 'Oxidation levels. Compounds at the same level interconvert without oxidants or reductants: an ester, an amide, an acid chloride and a nitrile are all at the carboxylic-acid level.') + md('''
## 5. Substitution or elimination?

For an alkyl halide (or a tosylate), decide in three questions:

1) **What is the substrate?** Methyl and 1° carbons cannot form carbocations and are open to backside attack (S<sub>N</sub>2, or E2 with a bulky base). 3° carbons cannot do S<sub>N</sub>2 at all. 2° carbons can go any way.
2) **What is the reagent?** A strong base (HO<sup>−</sup>, RO<sup>−</sup>, especially tert-butoxide) favors E2. A good nucleophile that is a weak base (I<sup>−</sup>, Br<sup>−</sup>, CN<sup>−</sup>, N<sub>3</sub><sup>−</sup>, RS<sup>−</sup>) favors S<sub>N</sub>2. A weak nucleophile and weak base (H<sub>2</sub>O, ROH) means the substrate must ionize: S<sub>N</sub>1 and E1 on 2° or 3° carbons.
3) **What are the conditions?** Polar aprotic solvents (DMSO, DMF, acetone) speed up S<sub>N</sub>2. Heat favors elimination.

E2 needs an anti-periplanar β-H, gives mainly the more substituted (Zaitsev) alkene, but the less substituted (Hofmann) alkene with a bulky base. S<sub>N</sub>1 and E1 go through carbocations, which can rearrange by 1,2-hydride or methyl shifts.

## 6. Reactions of alkenes and alcohols you will reuse

The map below is the most reused page of Organic Chemistry I. Regiochemistry (Markovnikov or not) and stereochemistry (syn or anti) are the two details exams test most.
''') + fig(fig_wheel(), 'Addition reactions of 1-methylcyclohexene. Markovnikov additions put the new group on the more substituted carbon; hydroboration and radical HBr do the opposite.') + table(['Reaction', 'Reagents', 'Regiochemistry, stereochemistry'], [
        ['Hydrohalogenation', 'HX', 'Markovnikov; carbocation (may rearrange)'], ['Radical HBr', 'HBr, ROOR', 'anti-Markovnikov'],
        ['Hydration', 'H_{2}O, H_{2}SO_{4}; or Hg(OAc)_{2}, H_{2}O then NaBH_{4}', 'Markovnikov (oxymercuration: no rearrangement)'],
        ['Hydroboration–oxidation', 'BH_{3}·THF; H_{2}O_{2}, NaOH', 'anti-Markovnikov, syn'], ['Halogenation', 'Br_{2} or Cl_{2}', 'anti'],
        ['Halohydrin', 'Br_{2}, H_{2}O', 'OH on the more substituted C, anti'], ['Hydrogenation', 'H_{2}, Pd/C', 'syn'],
        ['Epoxidation', 'mCPBA', 'syn, keeps alkene geometry'], ['Dihydroxylation', 'OsO_{4} (or cold KMnO_{4})', 'syn'],
        ['Ozonolysis', 'O_{3}; (CH_{3})_{2}S', 'cleaves C=C into two C=O'],
        ['Alcohol oxidation', 'PCC; or Na_{2}Cr_{2}O_{7}, H_{2}SO_{4}', '1°: aldehyde (PCC) or acid (chromic); 2°: ketone'],
        ['Alcohol to halide', 'PBr_{3}; SOCl_{2}, pyridine', 'S_{N}2 at 1°/2°, inversion'], ['Dehydration', 'conc. H_{2}SO_{4}, heat', 'Zaitsev alkene (E1 for 2°/3°)']]) + md('''
## 7. Stereochemistry in one paragraph

A carbon with four different groups is a **chirality center** (R or S by the Cahn–Ingold–Prelog rules). Enantiomers are nonsuperimposable mirror images; diastereomers are stereoisomers that are not mirror images (including cis/trans alkenes). A reaction that makes a new chirality center from an achiral, planar intermediate (a carbocation, a C=O, an enolate) gives a **racemic** mixture unless something chiral is present. S<sub>N</sub>2 inverts configuration; S<sub>N</sub>1 racemizes. Chapter 6 uses the same idea to explain why a chirality center next to a ketone racemizes in acid or base: it becomes planar in the enol.
''') + ex('Predict and justify a product', 'What does 2-methylpropene give with HBr, and with HBr plus peroxides?',
         'With HBr alone, H adds to CH_{2} to give the tertiary carbocation, then Br<sup>−</sup> adds: **2-bromo-2-methylpropane**. With peroxides, Br• adds first to CH_{2} to give the tertiary radical, which takes H from HBr: **1-bromo-2-methylpropane**. Same reagent, opposite regiochemistry, because a different intermediate decides it.') + ex('Which way does the equilibrium lie?', 'Does NaOH deprotonate phenol (pK<sub>a</sub> 10)? Does it deprotonate ethanol (pK<sub>a</sub> 16) completely?',
         'Phenol + HO<sup>−</sup> → phenoxide + H_{2}O: the products contain the weaker acid (water, 15.7), so yes, K ≈ 10^{5.7}. With ethanol the weaker acid is ethanol itself (16 vs 15.7), so K ≈ 0.5: only partial deprotonation. That difference is used to separate phenols from alcohols by extraction with aqueous NaOH.') + ex('Choose the mechanism', '2-Bromobutane is heated with sodium ethoxide in ethanol. Mechanism and major product?',
         'A 2° halide with a strong, unhindered base and heat: **E2**. The major product is the more substituted alkene, **but-2-ene** (mainly trans), with but-1-ene as the minor product. With NaN_{3} in DMF the same substrate would give S<sub>N</sub>2 instead.') + ex('Oxidation level bookkeeping', 'Classify: (a) cyclohexanol → cyclohexanone; (b) propene → 2-propanol; (c) ethyl acetate → ethanol.',
         '(a) oxidation (C loses an H and gains a bond to O); (b) neither (H on one carbon, OH on the other); (c) reduction (the carbonyl carbon loses two bonds to O and gains two to H; LiAlH_{4} does it).') + md('''
## 8. Common mistakes

- Putting Br on the wrong carbon: check whether peroxides are present.
- Drawing an S<sub>N</sub>2 product for a 3° halide, or an S<sub>N</sub>1 product for a 1° halide.
- Forgetting that hot chromic acid takes a 1° alcohol to the carboxylic acid, not the aldehyde.
- Arrows that start at a positive charge or at an H atom instead of at electrons.
- Comparing acid strength by looking at the acid instead of at the stability of its conjugate base.

## 9. Check yourself

- Which is more acidic: a terminal alkyne or water? Can NaOH make an acetylide?
- What reagent turns 1-hexene into hexan-1-ol? Into hexan-2-ol?
- Which reagent cuts 1-methylcyclohexene into a single seven-carbon chain? What functional groups does that chain have?
- Classify methyl ketone → carboxylate + CHI<sub>3</sub> (the haloform reaction, Chapter 6) as oxidation, reduction or neither.

## Summary

Find the nucleophile and the electrophile; use pK<sub>a</sub> values to predict proton transfers; track oxidation levels to choose reagents; decide S<sub>N</sub>1, S<sub>N</sub>2, E1 or E2 from substrate, reagent and conditions; and know the alkene and alcohol reactions cold, with their regiochemistry and stereochemistry. Everything in Organic Chemistry II reuses these steps.
''')

CARDS = [
    ('Nucleophile', 'Electron-pair donor: an anion, a lone pair, or a π bond (alkene, aromatic ring, enol).'),
    ('Electrophile', 'Electron-pair acceptor: H⁺, a carbocation, a C bonded to a leaving group, or a carbonyl carbon (δ+).'),
    ('Curved arrow', 'Shows an electron pair moving; it starts at a lone pair or bond and ends at an atom or a new bond position.'),
    ('pKₐ landmarks', 'RCOOH 5, phenol 10, H₂O 15.7, ROH 16–18, ketone α-H 20, alkyne 25, NH₃ 36, alkane 50.'),
    ('ARIO', 'Factors that stabilize a conjugate base: Atom, Resonance, Induction, Orbital (s character).'),
    ('Markovnikov', 'In HX or acid-catalyzed water addition, H goes to the carbon with more H; X or OH ends on the more substituted carbon.'),
    ('Hydroboration–oxidation', 'BH₃·THF then H₂O₂, NaOH: anti-Markovnikov, syn addition of H and OH.'),
    ('Ozonolysis', 'O₃ then (CH₃)₂S: cleaves C=C into two C=O groups.'),
    ('PCC', 'Mild oxidant: 1° alcohol → aldehyde, 2° → ketone.'),
    ('Chromic acid (Jones)', 'Na₂Cr₂O₇ or CrO₃ with H₂SO₄: 1° alcohol → carboxylic acid, 2° → ketone, 3° no reaction.'),
    ('S_N2', 'One step, backside attack, inversion; methyl > 1° > 2°; strong nucleophile, polar aprotic solvent.'),
    ('S_N1 / E1', 'Carbocation intermediate; 3° > 2°; weak nucleophile, protic solvent; racemization and possible rearrangement.'),
    ('E2', 'One step, anti-periplanar H and leaving group; strong base; Zaitsev product, Hofmann product with a bulky base.'),
    ('Oxidation in organic chemistry', 'More bonds to O (or N, X) or fewer bonds to H at carbon.'),
]

def bank(B, n):
    def g_fg(r):
        smi, fg = r.choice(FG)
        wr = CONFUSE.get(fg, []) + ['ether', 'ketone', 'amine', 'alkene']
        wr = [w for w in dict.fromkeys(wr) if w != fg]
        return tq('Which functional group does this compound contain?', fg, wr[:3], 'It is a(n) **%s**. %s' % (fg, {
            'aldehyde': 'The C=O carbon carries an H.', 'ketone': 'The C=O carbon has two carbons attached.', 'ester': 'O–C=O with a carbon on the single-bonded O.',
            'amide': 'N attached directly to the C=O carbon.', 'amine': 'N on sp<sup>3</sup> carbons only, no C=O.', 'carboxylic acid': 'OH attached directly to C=O.',
            'acid chloride': 'Cl attached directly to C=O.', 'anhydride': 'Two C=O groups sharing one O.', 'phenol': 'OH on an aromatic ring.', 'alcohol': 'OH on an sp<sup>3</sup> carbon.',
            'ether': 'O between two carbons, no C=O.', 'epoxide': 'A three-membered ring containing O.', 'nitrile': 'C≡N.', 'thiol': 'SH group.',
            'alkyl halide': 'Halogen on an sp<sup>3</sup> carbon.', 'alkene': 'A C=C double bond.', 'alkyne': 'A C≡C triple bond.', 'arene': 'A benzene ring.'}.get(fg, '')), stem=smi)
    B.add('r0_fg', n, 'Identify the functional group', g_fg, 34)
    def g_fgpick(r):
        smi, fg = r.choice(FG)
        others = [s for s, f in FG if f != fg and f in CONFUSE.get(fg, []) + ['alkene', 'ether', 'ketone', 'alcohol']]
        r.shuffle(others)
        return mq('Which structure is a(n) %s?' % fg, smi, others[:3], 'The %s is the structure with %s.' % (fg, {'ester': 'C(=O)–O–C', 'amide': 'C(=O)–N', 'amine': 'N on sp<sup>3</sup> carbon',
            'aldehyde': 'a C=O bearing H', 'ketone': 'a C=O between two carbons', 'carboxylic acid': 'C(=O)–OH', 'acid chloride': 'C(=O)–Cl', 'anhydride': 'C(=O)–O–C(=O)',
            'phenol': 'OH on a benzene ring', 'alcohol': 'OH on an sp<sup>3</sup> carbon', 'ether': 'C–O–C with no C=O', 'nitrile': 'C≡N', 'epoxide': 'a three-membered C–C–O ring'}.get(fg, 'that group')))
    B.add('r0_fgpick', n, 'Find the functional group', g_fgpick, 30)

    def g_alk(r):
        s = r.choice(ALKENES); k = r.choice(AREAG)
        p = apply(k, s)
        if not p: return None
        wr = []
        for k2 in AREAG:
            q = apply(k2, s)
            if q and q != p and q not in wr: wr.append(q)
        r.shuffle(wr)
        return mq('What is the major product of this alkene with %s?' % REAG[k][0], p, wr[:3], AWHY[k], stem=s)
    t = B.add('r0_alkene', n, 'Alkene reactions (review)', g_alk, 60); t['rush'] = True
    def g_alc(r):
        s = r.choice(ALCS); k = r.choice(OREAG)
        p = apply(k, s)
        if not p: return None
        wr = [apply(k2, s) for k2 in OREAG if k2 != k]
        wr = [w for w in dict.fromkeys(wr) if w and w != p]
        if len(wr) < 3:
            for x in eliminations(s, '[OX2H1]'):
                if x != p and x not in wr: wr.append(x)
        return mq('What is the product of this alcohol with %s?' % REAG[k][0], p, wr[:3], OWHY[k], stem=s)
    t = B.add('r0_alcohol', n, 'Alcohol reactions (review)', g_alc, 40); t['rush'] = True
    def g_reag(r):
        s = r.choice(ALKENES); k = r.choice(AREAG)
        p = apply(k, s)
        if not p: return None
        wr = [REAG[k2][0] for k2 in AREAG if k2 != k and apply(k2, s) != p]
        r.shuffle(wr)
        return tq('Which reagent carries out this conversion?', REAG[k][0], wr[:3], AWHY[k], stem=[s, p], ml=['starting material', 'product'])
    B.add('r0_reag', n, 'Choose the reagent (review)', g_reag, 50)

    def g_pka(r):
        xs = r.sample(PKA, 4)
        if min(abs(a[1] - b[1]) for a in xs for b in xs if a is not b) < 2: return None
        strong = r.random() < 0.6
        xs.sort(key=lambda x: x[1] if strong else -x[1])
        e = ('Strongest acid = lowest pK<sub>a</sub>. ' if strong else 'Weakest acid = highest pK<sub>a</sub>. ') + '; '.join('%s %g' % (x[2], x[1]) for x in sorted(xs, key=lambda x: x[1])) + '. Compare the stability of each conjugate base (atom, resonance, induction, orbital).'
        return mq('Which is the %s acid?' % ('strongest' if strong else 'weakest'), xs[0][0], [x[0] for x in xs[1:]], e)
    B.add('r0_pka', n, 'Compare acidity with pKₐ values', g_pka, 40)

    def g_mech(r):
        smi, deg = r.choice(SUB); cond, kind = r.choice(COND)
        a, why = mech(deg, kind)
        if not a: return None
        return tq('This %s alkyl halide is treated with %s. Which mechanism dominates?' % (deg, cond), a, [x for x in ['S<sub>N</sub>2', 'S<sub>N</sub>1', 'E2', 'E1'] if x != a], why, stem=smi)
    B.add('r0_mech', n, 'S<sub>N</sub>1, S<sub>N</sub>2, E1 or E2?', g_mech, 40)

    def g_ox(r):
        a, b, k = r.choice(OXPAIRS)
        why = {'oxidation': 'The carbon that changes gains bonds to O (or halogen) or loses bonds to H: oxidation. It needs an oxidizing agent.',
               'reduction': 'The carbon that changes gains bonds to H or loses bonds to O: reduction. It needs H<sub>2</sub> or a hydride reagent.',
               'neither': 'One carbon may gain a bond to H while another gains a bond to O or X, or the heteroatom is simply swapped: no net change in oxidation level.'}[k]
        return tq('Is this conversion an oxidation, a reduction, or neither?', k, [x for x in ['oxidation', 'reduction', 'neither'] if x != k], why, stem=[a, b], ml=['start', 'product'])
    B.add('r0_ox', n, 'Oxidation levels', g_ox, 21)

    def g_ehz(r):
        s = r.choice(['CC(Br)CC', 'CC(C)(Br)CC', 'CC1(Br)CCCCC1', 'CCC(C)(C)Br', 'CC(Br)C(C)C', 'CCC(Br)CC', 'CC(C)C(C)(C)Br'])
        bulky = r.random() < 0.5
        z, h = zaitsev(s, '[Br]'), hofmann(s, '[Br]')
        if z == h: return None
        p = h if bulky else z
        wr = [x for x in eliminations(s, '[Br]') if x != p] + [rx1('[C:1]Br>>[C:1]OCC', s), rx1('[C:1]Br>>[C:1]OC(C)(C)C', s)]
        return mq('What is the major product with %s?' % ('KOC(CH<sub>3</sub>)<sub>3</sub>, heat' if bulky else 'NaOCH<sub>2</sub>CH<sub>3</sub>, heat'), p, [w for w in wr if w][:3],
                  'E2. ' + ('The bulky tert-butoxide removes the most accessible β-H: the less substituted (Hofmann) alkene.' if bulky else 'A small strong base gives the more substituted, more stable (Zaitsev) alkene.'), stem=s)
    B.add('r0_e2', n, 'Zaitsev or Hofmann', g_ehz, 14)

RANK = []
def _ranks():
    r = random.Random('o2c0rank')
    for _ in range(14):
        xs = r.sample(PKA, 4)
        if min(abs(a[1] - b[1]) for a in xs for b in xs if a is not b) < 2: continue
        xs.sort(key=lambda x: x[1])
        RANK.append(rankm('acid', 'Order these from strongest acid to weakest acid.', [x[0] for x in xs],
                          'pK<sub>a</sub>: ' + ', '.join('%s %g' % (x[2], x[1]) for x in xs) + '. Lower pK<sub>a</sub> = stronger acid.', r))
_ranks()

TAP = [
    tap('alpha', 'Tap the atom that carries the most acidic hydrogen.', 'OCCC#C', [0], 'The O–H (pK<sub>a</sub> ≈ 16) beats the alkyne C–H (25).'),
    tap('alpha', 'Tap the atom that carries the most acidic hydrogen.', 'OC(=O)CCO', [0], 'The carboxylic acid O–H (pK<sub>a</sub> ≈ 4.5) beats the alcohol O–H (16): its conjugate base is resonance-stabilized.'),
    tap('alpha', 'Tap the atom that carries the most acidic hydrogen.', 'Oc1ccc(CO)cc1', [0], 'The phenol O–H (pK<sub>a</sub> 10) beats the alcohol (16): phenoxide is delocalized into the ring.'),
    tap('alpha', 'Tap the atom that carries the most acidic hydrogen.', 'SCCO', [0], 'Thiols (pK<sub>a</sub> ≈ 10) are more acidic than alcohols (16): S is larger and holds the charge better.'),
    tap('alpha', 'Tap the atom that carries the most acidic hydrogen.', 'C#CCCN', [0], 'The terminal alkyne C–H (sp, pK<sub>a</sub> 25) beats N–H (36) and every sp<sup>3</sup> C–H.'),
]

SYNTH = []
