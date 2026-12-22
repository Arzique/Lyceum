from ox import *
from rx import *
from enol import *
import enol as E
import alkyne as A
import random
from rdkit import Chem

CH = dict(n=7, short='Synthesis', title='Multistep Synthesis and Retrosynthesis', color='#2dd4bf')

def nC(s): return sum(1 for a in Chem.MolFromSmiles(s).GetAtoms() if a.GetSymbol() == 'C')

# ---------- figures ----------
def fig_grow():
    return gallery([('CCC#CC', 'acetylide + RX'), ('CC(C)(O)c1ccccc1', 'Grignard + C=O'), ('CCOC(=O)CC(C)=O', 'Claisen'), ('CC(O)CC=O', 'aldol'),
                    ('CC(=O)CCC(C)=O', 'Michael (1,5)'), ('CCC(=O)O', 'RMgBr + CO₂'), ('CCC#N', 'RX + NaCN'), ('CC(=O)c1ccccc1', 'Friedel–Crafts acylation')],
                   4, 660, 'Eight ways to make a carbon–carbon bond', mw=120)
def fig_fgi():
    return wheel('CCCO', [('PCC', 'CCC=O', 'aldehyde'), ('Jones (H₂CrO₄)', 'CCC(=O)O', 'acid'), ('SOCl₂ or PBr₃', 'CCCBr', 'alkyl halide'), ('NaCN after PBr₃', 'CCCC#N', 'nitrile'),
                          ('H₂SO₄, heat', 'C=CC', 'alkene'), ('HBr then NaNH₂ ×2', 'C#CC', 'alkyne'), ('TsCl then NaN₃, LiAlH₄', 'CCCN', 'amine'), ('Na, then CH₃I', 'CCCOC', 'ether')],
                 title='Functional group interconversions from one alcohol', h=440)
def fig_retro():
    s = txt(20, 22, 'Retrosynthesis: disconnect at the bond a known reaction makes', 'ti', 'start')
    s += mol_at('OC(c1ccccc1)c1ccccc1', 20, 40, 160, 'target: diphenylmethanol')
    s += txt(205, 100, '⇒', 'at')
    s += mol_at('O=Cc1ccccc1', 230, 40, 160, 'benzaldehyde')
    s += txt(410, 100, '+', 'at')
    s += mol_at('Br[Mg]c1ccccc1', 440, 40, 180, 'phenylmagnesium bromide')
    s += txt(330, 196, 'The C–OH carbon came from a C=O; the second aryl group came from the nucleophile.', 'sm')
    s += txt(330, 216, 'Disconnect the bond between the carbinol carbon and one of its groups.', 'sm')
    return svg(660, 230, 'Retrosynthetic disconnection', s)
def fig_order():
    a = scheme([('c1ccccc1', 'benzene'), ['1. CH₃Cl, AlCl₃'], ('Cc1ccccc1', 'toluene'), ['2. HNO₃, H₂SO₄'], ('Cc1ccc([N+](=O)[O-])cc1', 'para nitrotoluene')],
               'Order matters: the first group decides where the second one goes', w=660, mw=130)
    b = scheme([('c1ccccc1', 'benzene'), ['1. HNO₃, H₂SO₄'], ('O=[N+]([O-])c1ccccc1', 'nitrobenzene'), ['2. CH₃Cl, AlCl₃'], ('O=[N+]([O-])c1ccccc1', 'no reaction')],
               None, w=660, mw=130, label='wrong order')
    return a + b
def fig_protect():
    return scheme([('O=CCCC(C)=O', 'keto aldehyde'), ['HOCH₂CH₂OH, H⁺'], ('CC(=O)CCC1OCCO1', 'acetal protects the aldehyde'), ['1. CH₃MgBr; 2. H₃O⁺'], ('CC(C)(O)CCC=O', '3° alcohol, aldehyde back')],
                  'Protecting groups: hide the more reactive carbonyl, then take it off', w=660, mw=140)
def fig_route():
    return scheme([('C#CC', 'propyne'), ['1. NaNH₂', '2. CH₃CH₂Br'], ('CCC#CC', 'pent-2-yne'), ['H₂, Lindlar'], ('C/C=C\\CC', 'cis-pent-2-ene'), ['OsO₄, NMO'], ('CCC(O)C(C)O', 'syn diol')],
                  'A four-step route: build the chain, set the geometry, add the groups', w=660, mw=130)

def lesson():
    return md('''
Synthesis questions ask you to get from one structure to another. They look open-ended, but they are solved by a routine: compare the two structures, list what has to change, and work **backwards** from the target to familiar starting materials. This chapter collects the reactions of the whole year into that routine.

## 1. Two kinds of change

Every synthesis problem mixes two kinds of step.

- A **functional group interconversion (FGI)** changes what is attached without changing the carbon skeleton: alcohol → ketone (PCC or Jones), alkene → alcohol (H<sub>3</sub>O<sup>+</sup> or hydroboration), nitrile → acid (H<sub>3</sub>O<sup>+</sup>, heat), nitro → amine (Fe/HCl or H<sub>2</sub>, Pd).
- A **carbon–carbon bond formation** changes the skeleton. There are only a handful, so memorize them as a set, with how many carbons each adds.
''') + fig(fig_grow(), 'The C–C bond makers of the course. Count carbons first: the difference between starting material and target tells you which one you need, and how many times.') + md('''
| Reaction | Carbons added | Product type |
| --- | --- | --- |
| Acetylide + R–X | R | internal alkyne |
| Grignard or RLi + aldehyde/ketone | R | 2° or 3° alcohol |
| Grignard + CO<sub>2</sub> | 1 | carboxylic acid |
| Grignard (2 equiv) + ester | 2 R | 3° alcohol |
| Gilman + acid chloride | R | ketone |
| R–X + NaCN | 1 | nitrile (→ acid or amine) |
| Aldol | the whole partner | β-hydroxy or α,β-unsaturated carbonyl |
| Claisen | the whole partner | β-keto ester |
| Michael | the whole acceptor | 1,5-dicarbonyl |
| Wittig | the ylide's carbons | alkene |
| Friedel–Crafts alkylation/acylation | R or RCO | alkylbenzene or aryl ketone |
| Diels–Alder | the dienophile | cyclohexene |

## 2. Working backwards

**Retrosynthesis** means asking "what could have made this?" and drawing the answer with an open arrow (⇒). Each step back is a **disconnection** of a bond that a reaction you know can form.
''') + fig(fig_retro(), 'A disconnection is not a reaction; it is a planning move. Convert it into a real forward step with reagents once the plan is complete.') + md('''
A workable routine:

1. **Count carbons** in the starting material and the target. A difference means at least one C–C bond-forming step.
2. **Find the functional groups** in the target and mark the bonds a known reaction could have made: the C–OH bond of an alcohol (Grignard), a C=C (Wittig, E2, aldol condensation), the α–β bond of a β-hydroxy carbonyl (aldol), the bond between an aryl ring and a carbonyl (Friedel–Crafts acylation), a 1,3-dicarbonyl (Claisen), a 1,5-dicarbonyl (Michael).
3. **Disconnect** at that bond. Write the two pieces as real compounds (the nucleophile becomes an organometallic or an enolate precursor; the electrophile becomes a carbonyl compound or a halide).
4. Repeat until both pieces are allowed starting materials.
5. **Write it forward** with reagents and conditions, and check every step: does the reagent touch another group in the molecule? If so, protect it or change the order.

## 3. Order of steps on a benzene ring

Aromatic syntheses are mostly about order. The group already on the ring decides where the next one goes, so the sequence changes the product.
''') + fig(fig_order(), 'Friedel–Crafts reactions fail on rings bearing a meta director (or an amine). Alkylate first, then nitrate; to get a meta relationship, nitrate first and then find another way to install the second group.') + md('''
Useful tricks:

- **Acylate instead of alkylate** when you need a straight chain (no rearrangement), then remove the C=O with Clemmensen (Zn(Hg)/HCl) or Wolff–Kishner (H<sub>2</sub>NNH<sub>2</sub>, KOH, heat).
- **Nitro as an amine precursor**: NO<sub>2</sub> is a meta director; after Fe/HCl it becomes NH<sub>2</sub>, a strong ortho/para director. Changing the group changes the directing effect mid-synthesis.
- **Acetylate an amine** (Ac<sub>2</sub>O, pyridine) to moderate it before nitration or a Friedel–Crafts reaction, then hydrolyze the amide back.
- **Sulfonate as a blocking group**: SO<sub>3</sub>H occupies the para position, forcing ortho substitution, and dilute H<sub>2</sub>SO<sub>4</sub> with steam removes it later.

## 4. Protecting groups

When one group would react before the one you want, protect it:

- **Alcohol** → silyl ether (TBSCl, imidazole); removed with F<sup>−</sup> (TBAF). Needed before using a Grignard reagent, since an O–H would destroy it.
- **Aldehyde or ketone** → cyclic acetal (HOCH<sub>2</sub>CH<sub>2</sub>OH, H<sup>+</sup>); removed with H<sub>3</sub>O<sup>+</sup>. Acetals are stable to base, hydride and Grignard reagents.
- **Amine** → amide (Ac<sub>2</sub>O); removed by hydrolysis.
''') + fig(fig_protect(), 'An aldehyde is more reactive than a ketone, so protect the aldehyde to let a nucleophile hit the ketone. Protect, react, deprotect: three steps for one selective reaction.') + md('''
## 5. Alkynes: the chain builder with a choice of geometry

A terminal alkyne is deprotonated by NaNH<sub>2</sub> (pK<sub>a</sub> 25) and alkylated by a primary halide. The alkyne can then become whichever alkene you need:

- **H<sub>2</sub>, Lindlar** (Pd poisoned with quinoline): **cis** alkene.
- **Na in liquid NH<sub>3</sub>**: **trans** alkene.
- **H<sub>2</sub> excess, Pd/C**: the alkane.
- **H<sub>2</sub>O, H<sub>2</sub>SO<sub>4</sub>, HgSO<sub>4</sub>**: Markovnikov hydration → methyl ketone. **(sia)<sub>2</sub>BH then H<sub>2</sub>O<sub>2</sub>**: anti-Markovnikov → aldehyde.

Combine with the alkene chemistry of Organic I and the geometry of the alkene fixes the stereochemistry of the product: a cis alkene with OsO<sub>4</sub> (syn addition) gives the meso diol, a trans alkene gives the racemic pair.
''') + fig(fig_route(), 'Each step has one job: build the skeleton, set the geometry, then add the functional groups.') + md('''
## 6. Checking a proposed route

Before you commit to an answer, check four things.

1. **Carbon count** at every step. A step that changes the count must be a known C–C reaction (or a loss: ozonolysis, haloform, decarboxylation, retro-aldol).
2. **Chemoselectivity**: would the reagent attack another group? NaBH<sub>4</sub> leaves esters alone; LiAlH<sub>4</sub> does not. A Grignard reagent is destroyed by O–H, N–H and COOH.
3. **Regiochemistry**: Markovnikov or anti-Markovnikov, ortho/para or meta, kinetic or thermodynamic enolate.
4. **Stereochemistry**: syn (OsO<sub>4</sub>, H<sub>2</sub>, mCPBA then the epoxide's anti opening) versus anti (Br<sub>2</sub>, E2), and whether a new stereocenter gives a racemic mixture.
''') + ex('Count carbons first', 'Make 1-phenylpropan-1-ol from benzene and any two-carbon or smaller pieces.',
    'The target is C_{9}: a benzene ring (C_{6}) plus three carbons, with the OH on the benzylic carbon. Disconnect the C–OH bond: **benzaldehyde + CH_{3}CH_{2}MgBr**. Benzaldehyde comes from toluene or, more simply, use benzene + CH_{3}CH_{2}COCl/AlCl_{3} to make propiophenone, then NaBH_{4}. Either route is two or three steps.') + ex('Order on the ring', 'Prepare 3-nitroacetophenone from benzene.',
    'Acetyl is a meta director, so **acylate first** (CH_{3}COCl, AlCl_{3}), then nitrate (HNO_{3}, H_{2}SO_{4}). Nitrating first would stop the Friedel–Crafts step, since nitrobenzene is too deactivated.') + ex('Protect, then react', 'Convert 4-oxopentanal into 4-hydroxy-4-methylpentanal.',
    'A Grignard reagent would attack the aldehyde first, so protect it: HOCH_{2}CH_{2}OH/H<sup>+</sup>, then CH_{3}MgBr, then H_{3}O<sup>+</sup> (which both works up the alkoxide and removes the acetal).') + ex('Set the geometry', 'Make (2R,3S)-butane-2,3-diol (the meso diol) from propyne.',
    'NaNH_{2} then CH_{3}I gives but-2-yne. **H_{2}, Lindlar** gives cis-but-2-ene; syn dihydroxylation (OsO_{4}, NMO) of the cis alkene gives the **meso** diol. Na/NH_{3} instead would give the trans alkene and the racemic diol.') + md('''
## 7. Common mistakes

- Changing the carbon count with a reaction that cannot (hydration, reduction, substitution).
- Using a Friedel–Crafts reaction on a deactivated ring or on an aniline.
- Using a secondary or tertiary halide in an S<sub>N</sub>2 step (acetylide alkylation, enolate alkylation, Gabriel-type substitutions).
- Forgetting to protect an alcohol before a Grignard reagent, or forgetting the deprotection step at the end.
- Writing a retrosynthetic arrow (⇒) in a forward scheme, or giving a disconnection instead of reagents.
- Ignoring stereochemistry when the target has one: cis or trans alkene, syn or anti addition, meso or racemic.

## 8. Check yourself

- Which two reactions turn a terminal alkyne into a ketone and into an aldehyde?
- You need a three-carbon chain on a benzene ring with no rearrangement. What two steps?
- Which protecting group survives LiAlH<sub>4</sub>, and how is it removed?
- Starting from cyclohexanone, how would you make 1-methylcyclohexene?

## Summary

Compare the target with the starting material: count carbons, list functional group changes, and disconnect at bonds that known reactions make. Build skeletons with acetylides, Grignards, cuprates, aldol, Claisen, Michael, Wittig, Diels–Alder and Friedel–Crafts; adjust with FGIs; control aromatic substitution by the order of steps and by changing directing groups; protect what would react first; and check carbon count, chemoselectivity, regiochemistry and stereochemistry at every step.
''')

CARDS = [('Retrosynthesis', 'Plan backwards from the target, disconnecting bonds that known reactions make (open arrow ⇒).'),
         ('First question in any synthesis', 'How many carbons does the target have compared with the starting material?'),
         ('C–C bond makers', 'Acetylide + RX, Grignard/RLi + C=O, Grignard + CO₂, Gilman + acid chloride, RX + CN⁻, aldol, Claisen, Michael, Wittig, Diels–Alder, Friedel–Crafts.'),
         ('Grignard + CO₂', 'Adds exactly one carbon and gives a carboxylic acid.'),
         ('Acylation then reduction', 'Friedel–Crafts acylation, then Clemmensen (Zn(Hg)/HCl) or Wolff–Kishner (H₂NNH₂, KOH, heat), gives a straight alkyl chain with no rearrangement.'),
         ('NO₂ as a precursor', 'Nitrate (meta director), then Fe/HCl gives NH₂ (strong o/p director). The directing effect changes mid-synthesis.'),
         ('Sulfonic acid as a blocking group', 'SO₃H blocks the para position and is removed with dilute H₂SO₄ and steam.'),
         ('Acetal protection', 'HOCH₂CH₂OH, H⁺ protects an aldehyde or ketone; stable to base, hydride and Grignard; removed with H₃O⁺.'),
         ('Silyl ether protection', 'TBSCl/imidazole protects an alcohol; removed with TBAF (F⁻).'),
         ('Lindlar vs Na/NH₃', 'H₂/Lindlar gives the cis alkene; Na in liquid NH₃ gives the trans alkene.'),
         ('Alkyne hydration', 'H₂O/H₂SO₄/HgSO₄ gives the methyl ketone (Markovnikov); (sia)₂BH then H₂O₂/NaOH gives the aldehyde.'),
         ('Terminal alkyne alkylation', 'NaNH₂ then a primary R–X extends the chain; secondary and tertiary halides eliminate instead.'),
         ('Reactions that lose carbons', 'Ozonolysis, haloform, decarboxylation of β-keto acids, retro-aldol.'),
         ('Chemoselective reduction', 'NaBH₄ reduces aldehydes and ketones only; LiAlH₄ also reduces esters, acids, amides and nitriles.'),
         ('1,2 vs 1,4 addition', 'RLi and RMgBr add 1,2 to an enone; R₂CuLi and stabilized enolates add 1,4.'),
         ('Syn vs anti additions', 'Syn: H₂/Pd, OsO₄, mCPBA (then anti opening). Anti: Br₂, epoxide opening, E2.')]

CONCEPT = [
    ('What is the first thing to check in a multistep synthesis problem?', 'Whether the carbon count changes', ['The solvent', 'Whether the product is chiral', 'The reaction temperature'], 'A change in carbon count tells you a C–C bond-forming (or breaking) reaction is required, which narrows the options to a handful.'),
    ('A retrosynthetic arrow (⇒) means', '"could be made from"', ['"reacts to give"', '"is in equilibrium with"', '"is resonance with"'], 'Retrosynthesis runs from target to starting material; the forward scheme with reagents is written afterward.'),
    ('Which reaction adds exactly one carbon?', 'RMgBr + CO<sub>2</sub>, then H<sub>3</sub>O<sup>+</sup>', ['Aldol condensation', 'Friedel–Crafts acylation with CH<sub>3</sub>COCl', 'Wittig with Ph<sub>3</sub>P=CHCH<sub>3</sub>'], 'Carboxylation adds the carboxyl carbon only. R–X + NaCN also adds one.'),
    ('Why acylate rather than alkylate to put a propyl group on benzene?', 'Friedel–Crafts alkylation rearranges the carbocation to the isopropyl group', ['Acylation is faster', 'Alkylation needs a Lewis base', 'Acyl chlorides are cheaper'], 'The acylium ion is resonance stabilized and does not rearrange; Clemmensen or Wolff–Kishner then gives the straight chain.'),
    ('Which protecting group lets a Grignard reagent attack a ketone in a molecule that also has an alcohol?', 'TBS silyl ether on the alcohol', ['An acetal on the alcohol', 'An amide on the alcohol', 'No protection is needed'], 'A free O–H protonates and destroys the Grignard reagent; the silyl ether has no acidic H and is removed with fluoride.'),
    ('To make a cis alkene from an internal alkyne, use', 'H<sub>2</sub> with Lindlar catalyst', ['Na in liquid NH<sub>3</sub>', 'H<sub>2</sub>, Pd/C', 'HBr then KOtBu'], 'Lindlar’s poisoned palladium delivers both hydrogens to the same face and stops at the alkene.'),
    ('Which sequence makes 3-bromonitrobenzene from benzene?', 'nitrate, then brominate', ['brominate, then nitrate', 'nitrate, then reduce, then brominate', 'acylate, then brominate'], 'NO<sub>2</sub> is a meta director, so the bromine ends up meta. Brominating first would give the ortho/para product.'),
    ('Which target bond does an aldol disconnection break?', 'The bond between the α and β carbons of a β-hydroxy (or α,β-unsaturated) carbonyl', ['The C=O bond', 'The bond between the carbonyl carbon and the α carbon', 'The C–OH bond'], 'That bond was formed when the enolate carbon attacked the other carbonyl carbon.'),
    ('An ester and a ketone in the same molecule: which reagent reduces only the ketone?', 'NaBH<sub>4</sub>', ['LiAlH<sub>4</sub>', 'H<sub>2</sub>/Pd', 'DIBAL-H, excess'], 'Sodium borohydride is mild enough to leave esters, acids and amides untouched.'),
    ('Why does a synthesis sometimes install a sulfonic acid group and remove it later?', 'It blocks the para position so substitution happens ortho', ['It activates the ring', 'It is a meta director that is hard to remove', 'It protects the ring from oxidation'], 'Sulfonation is reversible: dilute H<sub>2</sub>SO<sub>4</sub> and steam take the SO<sub>3</sub>H off after the ortho product is made.'),
    ('Which reaction shortens the carbon chain?', 'Haloform reaction of a methyl ketone', ['Wittig reaction', 'Aldol addition', 'Hydroboration–oxidation'], 'The CH<sub>3</sub> leaves as CHX<sub>3</sub>, giving an acid with one carbon fewer. Ozonolysis and decarboxylation also remove carbons.'),
    ('In a synthesis, "work the problem backwards" mainly helps because', 'the target has fewer reasonable disconnections than the starting material has reactions', ['reactions run in reverse', 'it avoids stereochemistry', 'starting materials are unknown'], 'Forward searching branches enormously; the target’s functional groups point to one or two plausible bond-forming reactions.'),
]

# ---------- data ----------
STEPS = {
    # FGI
    'PCC': ('PCC, CH<sub>2</sub>Cl<sub>2</sub>', lambda s: apply('PCC', s)),
    'Jones': ('H<sub>2</sub>CrO<sub>4</sub> (Jones)', lambda s: apply('Jones', s)),
    'NaBH4': ('NaBH<sub>4</sub>, CH<sub>3</sub>OH', lambda s: apply('NaBH4', s)),
    'LiAlH4k': ('1. LiAlH<sub>4</sub>; 2. H<sub>2</sub>O', lambda s: apply('LiAlH4k', s)),
    'PBr3': ('PBr<sub>3</sub>', lambda s: apply('PBr3', s)),
    'H2SO4heat': ('H<sub>2</sub>SO<sub>4</sub>, heat', lambda s: apply('H2SO4heat', s)),
    'tBuOK': ('KOt-Bu, t-BuOH', lambda s: apply('tBuOK', s)),
    'NaCN': ('NaCN, DMSO', lambda s: apply('NaCNalk', s)),
    'H3Oheat': ('H<sub>3</sub>O<sup>+</sup>, heat', lambda s: apply('H3Oheat', s)),
    'HBr': ('HBr', lambda s: apply('HBr', s)),
    'HBrROOR': ('HBr, ROOR', lambda s: apply('HBrROOR', s)),
    'H3O': ('H<sub>2</sub>O, H<sub>2</sub>SO<sub>4</sub>', lambda s: apply('H3O', s)),
    'HB': ('1. BH<sub>3</sub>·THF; 2. H<sub>2</sub>O<sub>2</sub>, NaOH', lambda s: apply('HB', s)),
    'O3': ('1. O<sub>3</sub>; 2. (CH<sub>3</sub>)<sub>2</sub>S', lambda s: apply('O3', s)),
    'OsO4': ('OsO<sub>4</sub>, NMO', lambda s: apply('OsO4', s)),
    'mCPBA': ('mCPBA', lambda s: apply('mCPBA', s)),
    'Br2': ('Br<sub>2</sub>, CCl<sub>4</sub>', lambda s: apply('Br2', s)),
    'H2': ('H<sub>2</sub>, Pd/C', lambda s: apply('H2', s)),
    # C–C bonds
    'RMgBrC': ('1. CH<sub>3</sub>MgBr; 2. H<sub>3</sub>O<sup>+</sup>', lambda s: apply('RMgBr_C', s)),
    'RMgBrEt': ('1. CH<sub>3</sub>CH<sub>2</sub>MgBr; 2. H<sub>3</sub>O<sup>+</sup>', lambda s: apply('RMgBr_CC', s)),
    'RMgBrPh': ('1. C<sub>6</sub>H<sub>5</sub>MgBr; 2. H<sub>3</sub>O<sup>+</sup>', lambda s: apply('RMgBr_c1ccccc1', s)),
    'wittig1': ('Ph<sub>3</sub>P=CH<sub>2</sub>', lambda s: apply('wittig1', s)),
    'wittig2': ('Ph<sub>3</sub>P=CHCH<sub>3</sub>', lambda s: apply('wittig2', s)),
    'Me2CuLi': ('(CH<sub>3</sub>)<sub>2</sub>CuLi', lambda s: apply('Me2CuLi', s)),
    'SOCl2a': ('SOCl<sub>2</sub>', lambda s: apply('SOCl2a', s)),
    'LDAMe': ('1. LDA, −78 °C; 2. CH<sub>3</sub>I', lambda s: E.alkylate(s, 'C', 'kinetic')),
    'aldolPh': ('C<sub>6</sub>H<sub>5</sub>CHO, NaOH, heat', lambda s: E.aldol(s, 'O=Cc1ccccc1', cond=True)),
    'selfaldol': ('NaOH, heat', lambda s: E.aldol(s, cond=True)),
    'MVK': ('CH<sub>2</sub>=CHCOCH<sub>3</sub>, NaOH, heat', lambda s: E.robinson(s)),
    'I2NaOH': ('1. I<sub>2</sub>, NaOH; 2. H<sub>3</sub>O<sup>+</sup>', lambda s: haloform(s)),
    'Br2AcOH': ('Br<sub>2</sub>, CH<sub>3</sub>COOH', lambda s: halogenate(s)),
    # aromatic
    'EAS_Br': ('Br<sub>2</sub>, FeBr<sub>3</sub>', lambda s: apply('EAS_Br', s)),
    'EAS_NO2': ('HNO<sub>3</sub>, H<sub>2</sub>SO<sub>4</sub>', lambda s: apply('EAS_NO2', s)),
    'EAS_Ac': ('CH<sub>3</sub>COCl, AlCl<sub>3</sub>', lambda s: apply('EAS_Ac', s)),
    'EAS_Me': ('CH<sub>3</sub>Cl, AlCl<sub>3</sub>', lambda s: apply('EAS_Me', s)),
    'Clem': ('Zn(Hg), HCl (Clemmensen)', lambda s: apply('Clem', s)),
    'WK': ('H<sub>2</sub>NNH<sub>2</sub>, KOH, heat', lambda s: apply('WK', s)),
    'FeHCl': ('1. Fe, HCl; 2. NaOH', lambda s: apply('FeHCl', s)),
    'KMnO4': ('KMnO<sub>4</sub>, heat', lambda s: apply('KMnO4', s)),
    'NBS': ('NBS, light', lambda s: apply('NBS', s)),
    # alkynes
    'NaNH2Me': ('1. NaNH<sub>2</sub>; 2. CH<sub>3</sub>I', lambda s: A.alk_alkyl(s, 'C')),
    'NaNH2Et': ('1. NaNH<sub>2</sub>; 2. CH<sub>3</sub>CH<sub>2</sub>Br', lambda s: A.alk_alkyl(s, 'CC')),
    'Lindlar': ('H<sub>2</sub>, Lindlar catalyst', A.lindlar),
    'NaNH3': ('Na, NH<sub>3</sub> (l)', A.nanh3),
    'HgSO4': ('H<sub>2</sub>O, H<sub>2</sub>SO<sub>4</sub>, HgSO<sub>4</sub>', A.alk_hg),
    'HBalk': ('1. (sia)<sub>2</sub>BH; 2. H<sub>2</sub>O<sub>2</sub>, NaOH', A.alk_hb),
    'H2alk': ('H<sub>2</sub> (excess), Pd/C', A.alk_full),
    'NaNH2x2': ('1. NaNH<sub>2</sub> (2 equiv); 2. H<sub>2</sub>O', lambda s: _dehydro(s)),
    # acid derivatives and carbonyl chemistry, mostly as distractors
    'EtOHH': ('CH<sub>3</sub>CH<sub>2</sub>OH, H<sub>2</sub>SO<sub>4</sub>', lambda s: apply('EtOHH', s)),
    'NH3a': ('NH<sub>3</sub>', lambda s: apply('NH3a', s)),
    'LiAlH4a': ('1. LiAlH<sub>4</sub>; 2. H<sub>2</sub>O', lambda s: apply('LiAlH4a', s)),
    'DIBAL': ('1. DIBAL-H, −78 °C; 2. H<sub>2</sub>O', lambda s: apply('DIBAL', s)),
    'MeMgBr2': ('1. CH<sub>3</sub>MgBr (2 equiv); 2. H<sub>3</sub>O<sup>+</sup>', lambda s: apply('MeMgBr2', s)),
    'NaOHsap': ('1. NaOH, H<sub>2</sub>O; 2. H<sub>3</sub>O<sup>+</sup>', lambda s: apply('NaOHsap', s)),
    'dehyd': ('SOCl<sub>2</sub> (amide dehydration)', lambda s: apply('dehyd', s)),
    'HCN': ('HCN, KCN', lambda s: apply('HCN', s)),
    'acetalEG': ('HOCH<sub>2</sub>CH<sub>2</sub>OH, H<sup>+</sup>', lambda s: apply('acetalEG', s)),
    'imineMe': ('CH<sub>3</sub>NH<sub>2</sub>, mild H<sup>+</sup>', lambda s: apply('imineMe', s)),
    'NaOEtE2': ('NaOEt, EtOH, heat', lambda s: apply('NaOEt', s)),
    'LTBA': ('LiAlH(Ot-Bu)<sub>3</sub>, −78 °C', lambda s: apply('LTBA', s)),
}
def _dehydro(s):
    return rx1('[C;!H0:1]([Br])[C;!H0:2]([Br])>>[C:1]#[C:2]', s) or rx1('[C;!H0:1]([Br])[C;!H0:2]([Br])>>[C:2]#[C:1]', s)
def ap(k, s):
    try: return STEPS[k][1](s)
    except Exception: return None

ROUTES = [
    ('C#CC', ['NaNH2Et', 'Lindlar', 'OsO4']),
    ('C#CC', ['NaNH2Me', 'NaNH3', 'Br2']),
    ('C#CCC', ['HgSO4', 'NaBH4', 'PBr3']),
    ('C#CCC', ['Lindlar', 'HB']),
    ('c1ccccc1', ['EAS_Ac', 'EAS_NO2', 'FeHCl']),
    ('c1ccccc1', ['EAS_Ac', 'Clem', 'EAS_Br']),
    ('c1ccccc1', ['EAS_Me', 'EAS_NO2', 'KMnO4']),
    ('CCCO', ['PCC', 'RMgBrPh', 'Jones']),
    ('CCCO', ['Jones', 'SOCl2a', 'Me2CuLi']),
    ('CC(C)CO', ['PCC', 'RMgBrC', 'H2SO4heat']),
    ('O=C1CCCCC1', ['wittig1', 'HB', 'PCC']),
    ('O=C1CCCCC1', ['LDAMe', 'NaBH4']),
    ('O=C1CCCCC1', ['MVK', 'H2']),
    ('CCC=O', ['selfaldol', 'H2']),
    ('CC(=O)c1ccccc1', ['aldolPh', 'H2']),
    ('CCCC(C)=O', ['I2NaOH', 'SOCl2a']),
    ('C=CCCC', ['HBrROOR', 'NaCN', 'H3Oheat']),
    ('C=CCCC', ['HB', 'PCC', 'RMgBrC']),
    ('C=CCC', ['Br2', 'NaNH2x2', 'HgSO4']),
    ('CCC(C)=O', ['wittig1', 'HB']),
    ('CCCCO', ['PBr3', 'NaCN', 'H3Oheat']),
    ('CC(=O)c1ccccc1', ['NaBH4', 'H2SO4heat']),
    ('O=Cc1ccccc1', ['RMgBrEt', 'Jones']),
    ('CCC#C', ['NaNH2Me', 'H2alk']),
]

def _chain(start, keys):
    cur = start; out = [start]
    for k in keys:
        n = ap(k, cur)
        if not n: return None
        cur = n; out.append(n)
    return out

def bank(B, n):
    def g_route(r):
        start, keys = r.choice(ROUTES)
        ch = _chain(start, keys)
        if not ch: return None
        i = r.randrange(len(keys))
        cur, right = ch[i], ch[i + 1]
        wr = []
        for k2 in r.sample(list(STEPS), len(STEPS)):
            g = ap(k2, cur)
            if g and g != right and g not in wr and Chem.MolFromSmiles(g).GetNumHeavyAtoms() >= 3: wr.append(g)
            if len(wr) == 3: break
        if len(wr) < 3: return None
        return mq('Step %d of a synthesis: what does this compound give with %s?' % (i + 1, STEPS[keys[i]][0]), right, wr, 'Full route from %s: %s.' % ('the starting material', ' → '.join(STEPS[k][0] for k in keys)), stem=cur)
    t = B.add('c7_route', n, 'One step of a synthesis', g_route, 70); t['rush'] = True

    def g_reag(r):
        start, keys = r.choice(ROUTES)
        ch = _chain(start, keys)
        if not ch: return None
        i = r.randrange(len(keys))
        cur, nxt = ch[i], ch[i + 1]
        right = STEPS[keys[i]][0]
        wr = []
        for k2 in r.sample(list(STEPS), len(STEPS)):
            if STEPS[k2][0] == right: continue
            g = ap(k2, cur)
            if g != nxt and STEPS[k2][0] not in wr: wr.append(STEPS[k2][0])
            if len(wr) == 3: break
        return tq('Which reagent carries out this transformation?', right, wr, 'Check what changed: the carbon count, the functional group, and the position.', stem=[cur, nxt], ml=['start', 'product'])
    B.add('c7_reag', n, 'Choose the reagent for a step', g_reag, 60)

    def g_count(r):
        start, keys = r.choice(ROUTES)
        ch = _chain(start, keys)
        if not ch: return None
        right = ch[-1]
        wr = []
        for _ in range(20):
            alt = list(keys); j = r.randrange(len(alt)); alt[j] = r.choice(list(STEPS))
            c2 = _chain(start, alt)
            if c2 and c2[-1] != right and c2[-1] not in wr and Chem.MolFromSmiles(c2[-1]).GetNumHeavyAtoms() >= 3: wr.append(c2[-1])
            if len(wr) == 3: break
        if len(wr) < 3: return None
        return mq('What is the final product of this sequence: %s?' % '; '.join('%d. %s' % (i + 1, STEPS[k][0]) for i, k in enumerate(keys)), right, wr,
                  'Work through it one step at a time, checking the carbon count and the functional group after each.', stem=start)
    t = B.add('c7_seq', n, 'Follow a whole sequence', g_count, 40); t['lv'] = 2

    def g_first(r):
        start, keys = r.choice([x for x in ROUTES if len(x[1]) >= 3])
        ch = _chain(start, keys)
        if not ch: return None
        right = STEPS[keys[0]][0]
        wr = [STEPS[k][0] for k in keys[1:]]
        pool = [k for k in STEPS if STEPS[k][0] not in wr + [right]]
        while len(wr) < 3: wr.append(STEPS[r.choice(pool)][0])
        return tq('Which reagent should be used FIRST to turn the starting material into the target?', right, wr[:3],
                  'Full route: %s. Doing the steps in another order fails (wrong directing effect, wrong group reacts, or no reaction).' % ' → '.join(STEPS[k][0] for k in keys),
                  stem=[start, ch[-1]], ml=['start', 'target'])
    t = B.add('c7_order', n, 'Which step comes first', g_first, 30); t['lv'] = 2

    def g_disc(r):
        pairs = [('OC(c1ccccc1)c1ccccc1', 'benzaldehyde + C<sub>6</sub>H<sub>5</sub>MgBr', ['benzophenone + NaBH<sub>4</sub>', 'two molecules of benzaldehyde + NaOH', 'bromobenzene + phenol']),
                 ('CCC(O)(C)C', '2-butanone + CH<sub>3</sub>MgBr', ['propanal + CH<sub>3</sub>MgBr', '2-methylbut-2-ene + H<sub>2</sub>O', 'butanoic acid + CH<sub>3</sub>Li']),
                 ('CC(=O)CC(C)O', 'two molecules of acetaldehyde... no: an aldol of acetone and acetaldehyde', ['a Claisen of two esters', 'a Michael addition', 'a Wittig reaction']),
                 ('CCCC(=O)O', 'propyl bromide + Mg, then CO<sub>2</sub>', ['butanal + NaBH<sub>4</sub>', 'butan-1-ol + PBr<sub>3</sub>', 'propene + HBr']),
                 ('CC(=O)c1ccccc1', 'benzene + CH<sub>3</sub>COCl/AlCl<sub>3</sub>', ['toluene + KMnO<sub>4</sub>', 'benzoic acid + CH<sub>3</sub>OH', 'styrene + H<sub>2</sub>O']),
                 ('CCOC(=O)CC(C)=O', 'two molecules of ethyl acetate + NaOEt', ['ethyl acetate + acetone', 'acetic acid + ethanol', 'ethyl acrylate + NaOEt']),
                 ('CC(=O)CCC(C)=O', 'acetone + methyl vinyl ketone (Michael)', ['two molecules of acetone (aldol)', 'a Claisen condensation', 'an ozonolysis']),
                 ('O=C(C=Cc1ccccc1)c1ccccc1', 'acetophenone + benzaldehyde (crossed aldol)', ['two molecules of acetophenone', 'benzaldehyde + benzaldehyde', 'benzoyl chloride + styrene']),
                 ('CCCCc1ccccc1', 'benzene + butanoyl chloride/AlCl<sub>3</sub>, then Zn(Hg)/HCl', ['benzene + 1-chlorobutane/AlCl<sub>3</sub>', 'toluene + propene', 'styrene + CH<sub>3</sub>CH<sub>2</sub>MgBr']),
                 ('C1=CCCCC1C(=O)OCC', 'a Diels–Alder of butadiene and ethyl acrylate', ['an aldol condensation', 'a Friedel–Crafts acylation', 'a Claisen condensation'])]
        s, right, wrongs = r.choice(pairs)
        if 'no:' in right: return None
        return tq('Which disconnection (starting materials) best explains this target?', right, wrongs, 'Look for the bond a known reaction forms: C–OH next to the former C=O, the α–β bond of an aldol product, the 1,3- or 1,5-dicarbonyl pattern, or the ring–carbonyl bond of an acylation.', stem=s)
    B.add('c7_disc', n, 'Retrosynthetic disconnections', g_disc, 30)

    def g_ccount(r):
        start, keys = r.choice(ROUTES)
        ch = _chain(start, keys)
        if not ch: return None
        d = nC(ch[-1]) - nC(start)
        right = ('+%d' % d) if d > 0 else (str(d) if d < 0 else 'no change')
        wr = [x for x in ['+1', '+2', '+3', '−1', 'no change', '+4'] if x != right][:3]
        return tq('How does the carbon count change over this sequence: %s?' % '; '.join('%d. %s' % (i + 1, STEPS[k][0]) for i, k in enumerate(keys)), right, wr,
                  'Only C–C bond-forming steps (or ozonolysis, haloform, decarboxylation) change the count. Here: %d → %d carbons.' % (nC(start), nC(ch[-1])), stem=start)
    B.add('c7_ccount', n, 'Carbon bookkeeping', g_ccount, 24)

    def g_prot(r):
        qs = [('A molecule has both a ketone and a primary alcohol. You want to add CH<sub>3</sub>MgBr to the ketone. What must you do first?',
               'Protect the alcohol as a TBS silyl ether', ['Protect the ketone as an acetal', 'Oxidize the alcohol', 'Nothing: the Grignard ignores alcohols'],
               'An O–H would protonate and destroy the Grignard reagent. TBSCl/imidazole protects it; TBAF removes the group later.'),
              ('A molecule has both an aldehyde and a ketone. You want to reduce only the ketone. What is the cleanest plan?',
               'Protect the aldehyde as an acetal, reduce, then hydrolyze', ['Use NaBH<sub>4</sub> and hope', 'Use LiAlH<sub>4</sub> in excess', 'Oxidize the aldehyde first, then reduce'],
               'The aldehyde is the more reactive carbonyl, so it must be hidden. Acetals are stable to hydride and to base.'),
              ('Which reagent removes a TBS silyl ether?', 'TBAF (fluoride)', ['H<sub>2</sub>, Pd/C', 'NaOH, H<sub>2</sub>O', 'LiAlH<sub>4</sub>'], 'The Si–F bond is very strong, so fluoride cleaves silyl ethers under mild, neutral conditions.'),
              ('Which protecting group survives both LiAlH<sub>4</sub> and a Grignard reagent?', 'A cyclic acetal on a ketone', ['A tosylate on an alcohol', 'An ester on an alcohol', 'An alkene'], 'Acetals have no electrophilic carbon and no acidic H; only aqueous acid removes them.'),
              ('Before nitrating aniline, chemists first treat it with acetic anhydride because', 'the strongly activating NH<sub>2</sub> would be protonated and oxidized, giving poor yields and meta product',
               ['the amide is a meta director', 'nitration needs a base', 'acetic anhydride is a nitrating agent'], 'The amide moderates the ring’s reactivity; hydrolysis afterward returns the amine.'),
              ('Why protect an alcohol before an oxidation of a different group?', 'Most oxidants would oxidize the alcohol too',
               ['Alcohols react with acetals', 'Alcohols are basic', 'To keep the molecule soluble'], 'Chemoselectivity: if two groups answer the same reagent, hide one of them.'),
              ('An acetal is removed by', 'aqueous acid (H<sub>3</sub>O<sup>+</sup>)', ['aqueous base', 'hydrogenation', 'fluoride'], 'Acetal formation is an acid-catalyzed equilibrium: excess water and acid push it back to the carbonyl.'),
              ('Which group would be destroyed by LiAlH<sub>4</sub> and therefore has to be protected?', 'an ester, if you want to reduce only a nitro group', ['a silyl ether', 'an acetal', 'an alkene'], 'LiAlH<sub>4</sub> reduces esters, acids, amides and nitriles; acetals, silyl ethers and alkenes survive it.'),
              ('A molecule has a carboxylic acid and a ketone. A Grignard reagent is added. What happens first?', 'The Grignard reagent is destroyed by deprotonating the COOH', ['The ketone reacts', 'Both react equally', 'Nothing reacts'], 'Any acidic O–H or N–H quenches an organometallic reagent, so one extra equivalent (or protection) is needed.'),
              ('Which step order makes 4-bromoaniline from benzene?', 'nitrate, brominate, then Fe/HCl', ['brominate, nitrate, then Fe/HCl at the end only', 'Fe/HCl first', 'brominate, then nitrate at the meta position'], 'NO<sub>2</sub> directs the bromine to the para position; reducing it last gives the 1,4-relationship.'),
              ('Why can’t a Friedel–Crafts alkylation be run on nitrobenzene?', 'A strongly deactivated ring is not nucleophilic enough', ['AlCl<sub>3</sub> reacts with nitro groups', 'The carbocation is too stable', 'Nitrobenzene is a liquid'], 'Rings bearing meta directors (or a basic amine) fail in both Friedel–Crafts reactions.'),
              ('In a synthesis you need a straight propyl chain on benzene. Which pair of steps works?', 'propanoyl chloride/AlCl<sub>3</sub>, then Zn(Hg)/HCl', ['1-chloropropane/AlCl<sub>3</sub>', 'propene/H<sub>2</sub>SO<sub>4</sub>', 'propanol/AlCl<sub>3</sub>'], 'Alkylation rearranges the primary cation to isopropyl; acylation then reduction avoids that.')]
        q, a, w, e = r.choice(qs)
        return mc(q, a, w, e)
    B.add('c7_protect', n, 'Protecting groups and selectivity', g_prot, 13)

    def g_con(r):
        q, a, w, e = r.choice(CONCEPT)
        return mc(q, a, w, e)
    B.add('c7_concept', n, 'Synthesis strategy', g_con, len(CONCEPT))

RANK = []
_r = random.Random('o2c7')
for s, e in [(['C#CC', 'C=CC', 'CCC'], 'Degrees of unsaturation: alkyne 2, alkene 1, alkane 0.')]:
    RANK.append(rankm('misc', 'Order by degrees of unsaturation, highest first.', s, e, _r))

def _synth():
    r = random.Random('o2c7s'); out = []
    for start, keys in ROUTES:
        ch = _chain(start, keys)
        if not ch: print('synth fail', start, keys); continue
        path = [M(x) for x in ch]; steps = []; ok = True
        for i, k in enumerate(keys):
            cur, nxt = ch[i], ch[i + 1]
            opts, got = [STEPS[k][0]], [M(nxt)]
            for k2 in r.sample(list(STEPS), len(STEPS)):
                if len(opts) == 4: break
                if STEPS[k2][0] == STEPS[k][0]: continue
                g = ap(k2, cur)
                if g and g != nxt and STEPS[k2][0] not in opts and Chem.MolFromSmiles(g).GetNumHeavyAtoms() >= 3: opts.append(STEPS[k2][0]); got.append(M(g))
            if len(opts) < 3: ok = False; break
            steps.append({'ok': [STEPS[k][0]], 'opts': opts, 'got': got})
        if ok: out.append({'path': path, 'steps': steps})
        else: print('synth short', start, keys)
    return out
SYNTH = _synth()

DRILLS = {'carbons': []}
for start, keys in ROUTES[:14]:
    ch = _chain(start, keys)
    if not ch: continue
    DRILLS['carbons'].append({'p': 'After this sequence (%s), how many carbons does the product have?' % '; '.join(STEPS[k][0] for k in keys),
                              'a': [str(nC(ch[-1]))], 'e': 'Start %d C; C–C bond-forming steps add, haloform and ozonolysis remove: %d.' % (nC(start), nC(ch[-1])), 'm': [M(start)]})
