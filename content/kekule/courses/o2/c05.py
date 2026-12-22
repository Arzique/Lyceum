from ox import *
from rx import *
from rx import _major
import math, random
from rdkit import Chem

CH = dict(n=5, short='Acid Derivatives', title='Carboxylic Acids and Their Derivatives', color='#fbbf24')

SUBS = {'chloride': ['CC(=O)Cl', 'CCC(=O)Cl', 'O=C(Cl)c1ccccc1', 'CC(C)C(=O)Cl', 'O=C(Cl)C1CCCCC1'],
        'anhydride': ['CC(=O)OC(C)=O', 'CCC(=O)OC(=O)CC', 'O=C1CCC(=O)O1'],
        'ester': ['CC(=O)OCC', 'CCC(=O)OC', 'O=C(OC)c1ccccc1', 'O=C1CCCCO1', 'CC(=O)OC(C)C', 'CCCC(=O)OCC'],
        'acid': ['CC(=O)O', 'CCC(=O)O', 'O=C(O)c1ccccc1', 'CC(C)CC(=O)O', 'O=C(O)C1CCCCC1'],
        'amide': ['CC(N)=O', 'CC(=O)N(C)C', 'O=C(N)c1ccccc1', 'O=C1CCCCN1', 'CCC(=O)NC'],
        'nitrile': ['CC#N', 'CCC#N', 'N#Cc1ccccc1', 'CC(C)C#N']}
CLS_NAME = {'chloride': 'acid chloride', 'anhydride': 'anhydride', 'ester': 'ester', 'acid': 'carboxylic acid', 'amide': 'amide', 'nitrile': 'nitrile'}
KEYS = ['SOCl2a', 'H2Oa', 'MeOHpyr', 'EtOHH', 'NH3a', 'Me2NH', 'NaOHsap', 'H3Oheat', 'LiAlH4a', 'DIBAL', 'LTBA', 'MeMgBr2', 'PhMgBr2', 'Me2CuLi', 'Et2CuLi', 'dehyd']
WHY = {'SOCl2a': 'SOCl<sub>2</sub> turns COOH into the acid chloride (the OH becomes a chlorosulfite leaving group).',
       'H2Oa': 'Hydrolysis: water attacks the carbonyl carbon, the tetrahedral intermediate expels the leaving group: the carboxylic acid.',
       'MeOHpyr': 'Alcoholysis of a reactive derivative gives the ester; pyridine mops up the HCl or acid by-product.',
       'EtOHH': 'Fischer esterification (or transesterification): acid catalysis, excess alcohol, equilibrium.',
       'NH3a': 'Aminolysis: NH<sub>3</sub> attacks the carbonyl, the leaving group departs: a 1° amide.',
       'Me2NH': 'A 2° amine gives an N,N-disubstituted amide; the second equivalent of amine neutralizes the acid formed.',
       'NaOHsap': 'Base hydrolysis (saponification for esters): irreversible because the carboxylate forms; acid workup gives the acid.',
       'H3Oheat': 'Acid hydrolysis converts esters, amides and nitriles into the carboxylic acid.',
       'LiAlH4a': 'LiAlH<sub>4</sub> reduces acids, esters, acid chlorides and anhydrides to 1° alcohols (an ester also releases its alcohol part); amides become amines and nitriles become 1° amines.',
       'DIBAL': 'DIBAL-H at −78 °C delivers one hydride and stops: esters and nitriles give aldehydes.',
       'LTBA': 'The bulky, mild LiAlH(Ot-Bu)<sub>3</sub> reduces only the very reactive acid chloride, stopping at the aldehyde.',
       'MeMgBr2': 'Grignard reagents add twice to esters and acid chlorides (the ketone formed reacts faster than the ester): a 3° alcohol with two identical new groups. With a nitrile they add once, and hydrolysis gives a ketone.',
       'PhMgBr2': 'Two phenyl groups add to the ester or acid chloride carbon: a 3° alcohol. A nitrile gives a ketone.',
       'Me2CuLi': 'Gilman reagents react only with acid chlorides and stop at the ketone.', 'Et2CuLi': 'The organocuprate transfers one ethyl group to the acid chloride: a ketone.',
       'dehyd': 'Dehydration of a 1° amide (loss of H<sub>2</sub>O) gives the nitrile.'}

ACIDS = [('CC(=O)O', 4.76, 'acetic acid'), ('ClCC(=O)O', 2.86, 'chloroacetic acid'), ('ClC(Cl)C(=O)O', 1.29, 'dichloroacetic acid'), ('ClC(Cl)(Cl)C(=O)O', 0.65, 'trichloroacetic acid'),
         ('O=C(O)C(F)(F)F', 0.23, 'trifluoroacetic acid'), ('O=CO', 3.75, 'formic acid'), ('CCC(=O)O', 4.87, 'propanoic acid'), ('O=C(O)c1ccccc1', 4.20, 'benzoic acid'),
         ('O=C(O)c1ccc([N+](=O)[O-])cc1', 3.44, '4-nitrobenzoic acid'), ('COc1ccc(C(=O)O)cc1', 4.47, '4-methoxybenzoic acid'), ('O=C(O)c1ccc(Cl)cc1', 3.98, '4-chlorobenzoic acid'),
         ('CCC(Cl)C(=O)O', 2.86, '2-chlorobutanoic acid'), ('CC(Cl)CC(=O)O', 4.05, '3-chlorobutanoic acid'), ('O=C(O)CCCCl', 4.52, '4-chlorobutanoic acid'), ('CCCC(=O)O', 4.82, 'butanoic acid'),
         ('Oc1ccccc1', 10.0, 'phenol'), ('CCO', 16.0, 'ethanol'), ('FCC(=O)O', 2.59, 'fluoroacetic acid'), ('BrCC(=O)O', 2.90, 'bromoacetic acid'), ('ICC(=O)O', 3.18, 'iodoacetic acid')]
IR = [('chloride', '≈ 1800 cm<sup>−1</sup>'), ('anhydride', 'two bands, ≈ 1820 and 1760 cm<sup>−1</sup>'), ('ester', '≈ 1735 cm<sup>−1</sup>'), ('acid', '≈ 1710 cm<sup>−1</sup> plus a very broad O–H band 2500–3300'),
      ('amide', '≈ 1650–1690 cm<sup>−1</sup>'), ('nitrile', 'no C=O; C≡N near 2250 cm<sup>−1</sup>')]
NAMES = [('CC(=O)O', ['ethanoic acid', 'acetic acid']), ('CCCC(=O)O', ['butanoic acid', 'butyric acid']), ('CC(C)C(=O)O', ['2-methylpropanoic acid', 'isobutyric acid']),
         ('O=C(O)C1CCCCC1', ['cyclohexanecarboxylic acid']), ('CC(=O)OCC', ['ethyl ethanoate', 'ethyl acetate']), ('CCC(=O)OC', ['methyl propanoate', 'methyl propionate']),
         ('O=C(OC)c1ccccc1', ['methyl benzoate']), ('CC(=O)OC(C)C', ['isopropyl acetate', 'propan-2-yl ethanoate', 'isopropyl ethanoate', '1-methylethyl ethanoate']),
         ('CC(=O)Cl', ['ethanoyl chloride', 'acetyl chloride']), ('CCC(=O)Cl', ['propanoyl chloride', 'propionyl chloride']), ('O=C(Cl)c1ccccc1', ['benzoyl chloride']),
         ('CC(=O)OC(C)=O', ['ethanoic anhydride', 'acetic anhydride']), ('CC(N)=O', ['ethanamide', 'acetamide']), ('CC(=O)N(C)C', ['N,N-dimethylethanamide', 'N,N-dimethylacetamide']),
         ('CCC(=O)NC', ['N-methylpropanamide']), ('O=C(N)c1ccccc1', ['benzamide']), ('CC#N', ['ethanenitrile', 'acetonitrile']), ('CCCC#N', ['butanenitrile', 'butyronitrile']),
         ('N#Cc1ccccc1', ['benzonitrile']), ('CCCCC(=O)O', ['pentanoic acid', 'valeric acid']), ('O=C(O)CC(=O)O', ['propanedioic acid', 'malonic acid']), ('O=C1CCCO1', ['butan-4-olide', 'γ-butyrolactone', 'gamma-butyrolactone', 'oxolan-2-one'])]

def fig_order():
    s = txt(20, 22, 'Reactivity follows leaving-group ability (and how much the group donates into C=O)', 'ti', 'start')
    items = [('CC(=O)Cl', 'acid chloride', 'Cl⁻ (pKₐH −7)'), ('CC(=O)OC(C)=O', 'anhydride', 'RCOO⁻ (4.8)'), ('CC(=O)OC', 'ester', 'RO⁻ (16)'), ('CC(N)=O', 'amide', 'NH₂⁻ (36)'), ('CC(=O)[O-]', 'carboxylate', 'O²⁻ (no)')]
    for i, (smi, nm, lg) in enumerate(items):
        x = 14 + i * 128
        s += mol_at(smi, x, 36, 112, nm) + txt(x + 56, 140, 'leaving group', 'sm') + txt(x + 56, 155, lg, 'sm')
        if i < 4: s += txt(x + 122, 76, '>', 'at')
    s += arrow(40, 178, 620, 178, 'b2', '#fbbf24', 8) + txt(330, 198, 'less reactive, more stable; a derivative can be converted only into those to its right (downhill)', 'sm')
    return svg(660, 208, 'Acyl derivative reactivity', s)
def fig_mech():
    return scheme([('CC(=O)Cl', 'acid chloride'), ['CH₃O⁻ adds'], ('CC([O-])(Cl)OC', 'tetrahedral intermediate'), ['C=O re-forms,', 'Cl⁻ leaves'], ('COC(C)=O', 'ester')],
                  'Nucleophilic acyl substitution: addition, then elimination', w=640, mw=130)
def fig_fischer():
    return scheme([('CC(=O)O', 'acid'), ['H⁺'], ('CC(O)=[OH+]', 'activated C=O'), ['ROH'], ('CCOC(C)(O)O', 'tetrahedral'), ['−H₂O, −H⁺'], ('CCOC(C)=O', 'ester')],
                  'Fischer esterification: an equilibrium driven by excess alcohol or removal of water', w=660, mw=110)
def fig_red():
    return wheel('CCC(=O)OC', [('LiAlH₄', 'CCCO', '1° alcohol'), ('DIBAL-H, −78 °C', 'CCC=O', 'aldehyde'), ('2 CH₃MgBr', 'CCC(C)(C)O', '3° alcohol'), ('NaOH, H₂O', 'CCC(=O)[O-]', 'carboxylate'),
                                 ('NH₃', 'CCC(N)=O', 'amide'), ('EtOH, H⁺', 'CCC(=O)OCC', 'new ester'), ('H₃O⁺, heat', 'CCC(=O)O', 'acid'), ('1. NH₃ 2. LiAlH₄', 'CCCN', 'amine')],
                 title='What an ester (methyl propanoate) can become', h=440)
def fig_ketone():
    a = scheme([('CC(C)C(=O)O', 'acid'), ['SOCl₂'], ('CC(C)C(=O)Cl', 'acid chloride'), ['(CH₃)₂CuLi'], ('CC(=O)C(C)C', 'ketone')], 'Two ways to stop at a ketone', w=640, mw=130)
    b = scheme([('CC(C)C#N', 'nitrile'), ['1. CH₃MgBr', '2. H₃O⁺'], ('CC(=N)C(C)C', 'imine (after addition)'), ['H₃O⁺'], ('CC(=O)C(C)C', 'ketone')], None, w=640, mw=130, label='nitrile route')
    return a + b

def lesson():
    return md('''
Carboxylic acids and the compounds made from them (acid chlorides, anhydrides, esters, amides and nitriles) share one carbon oxidation level and one central reaction: **nucleophilic acyl substitution**. A nucleophile adds to the carbonyl carbon, the tetrahedral intermediate collapses, and a leaving group departs, so the carbonyl survives with a new group attached. Knowing the order of reactivity tells you which conversions are possible and which reagents you need. Esters and amides are everywhere (fats, polyesters, proteins, penicillin); this chapter is the chemistry behind all of them.

## 1. Carboxylic acids

Carboxylic acids (pK<sub>a</sub> 4–5) are far more acidic than alcohols (16) because the carboxylate's negative charge is shared equally by two oxygens. Electron-withdrawing groups nearby make them stronger: chloroacetic acid 2.86, dichloroacetic 1.29, trichloroacetic 0.65. The effect falls off with distance: 2-chlorobutanoic acid 2.86, 3-chloro 4.05, 4-chloro 4.52, butanoic 4.82. On benzoic acids, groups that withdraw (NO<sub>2</sub>) raise acidity and donors (OCH<sub>3</sub>) lower it. At physiological pH (7.4) carboxylic acids exist almost entirely as carboxylate ions, which is why they dissolve in aqueous NaHCO<sub>3</sub> (a handy way to separate them from phenols, which need NaOH).

Acids hydrogen-bond strongly and form dimers, so their boiling points are high. Names: replace -e with **-oic acid** (butanoic acid); salts are **-oates** (sodium butanoate). Spectra: IR C=O at 1710 cm<sup>−1</sup> with a very broad O–H from 2500 to 3300; the acidic H at δ 10–12.

Making acids: oxidation of 1° alcohols or aldehydes, side-chain oxidation of alkylbenzenes, hydrolysis of nitriles (so RX → RCN → RCOOH adds one carbon), and **carboxylation of Grignard reagents** (RMgBr + CO<sub>2</sub>, then H<sub>3</sub>O<sup>+</sup> → RCOOH, also one more carbon).

## 2. Nucleophilic acyl substitution
''') + fig(fig_mech(), 'Addition gives a tetrahedral intermediate; elimination re-forms C=O and expels the best leaving group.') + md('''
Compare with aldehydes and ketones: they cannot do substitution because H<sup>−</sup> and R<sup>−</sup> are terrible leaving groups, so their tetrahedral intermediates just get protonated. Acid derivatives carry a real leaving group.

The order of reactivity is **acid chloride > anhydride > ester ≈ acid > amide** (and carboxylate ions are unreactive). Two things set it: the leaving group's stability (Cl<sup>−</sup> is a very weak base, the amide ion is a very strong one) and how much the attached atom donates its lone pair into C=O (N donates most, which also makes amides planar, with restricted C–N rotation). A more reactive derivative can be converted into any less reactive one, but not the reverse without first going through the acid.
''') + fig(fig_order(), 'The reactivity ladder. Going downhill needs only the right nucleophile; going uphill means hydrolyzing to the acid and activating it (SOCl₂).') + md('''
## 3. The derivatives one by one

**Acid chlorides** (from the acid + SOCl<sub>2</sub>) react rapidly with water (acid), alcohols (esters), ammonia or amines (amides) and carboxylates (anhydrides). A weak base such as pyridine, or a second equivalent of amine, neutralizes the HCl formed.

**Anhydrides** do the same chemistry more gently; acetic anhydride acetylates alcohols and amines (aspirin is made this way from salicylic acid).

**Esters.** **Fischer esterification**, acid + alcohol with an acid catalyst, is an equilibrium (K ≈ 1–5), pushed forward with excess alcohol or by removing water. The mechanism is the reverse of acid-catalyzed ester hydrolysis.
''') + fig(fig_fischer(), 'Acid makes the carbonyl a better electrophile; the alcohol oxygen ends up in the ester (isotope labeling proves the C–O bond to the acid breaks, not the alcohol’s).') + md('''
**Saponification** (NaOH, water, heat) hydrolyzes esters irreversibly because the carboxylic acid formed is immediately deprotonated to the unreactive carboxylate. Soaps are the sodium salts of long-chain fatty acids made this way from fats. **Transesterification** swaps the alcohol part (biodiesel).

**Amides** are the most stable derivatives: hydrolysis needs strong acid or base and prolonged heating, which is why proteins survive in water. LiAlH<sub>4</sub> reduces amides to **amines** (the C=O becomes CH<sub>2</sub>). Dehydrating a primary amide (SOCl<sub>2</sub> or P<sub>4</sub>O<sub>10</sub>) gives a nitrile. Cyclic esters are **lactones**; cyclic amides are **lactams** (the β-lactam ring of penicillin is strained and reactive).

**Nitriles** (R–C≡N) are at the same oxidation level. They hydrolyze (acid or base, heat) to carboxylic acids via amides, are reduced by LiAlH<sub>4</sub> to 1° amines and by DIBAL-H to aldehydes, and react with Grignard reagents to give ketones after hydrolysis (the imine anion intermediate cannot react a second time).

## 4. Hydride and organometallic reagents

These reagents add more than once unless something stops them:
''') + fig(fig_red(), 'One ester, many products. Note that LiAlH₄ and Grignard reagents add twice; DIBAL-H at low temperature stops after one hydride.') + md('''
- **LiAlH<sub>4</sub>** reduces acids, esters, acid chlorides and anhydrides to **1° alcohols** (two hydrides: the aldehyde formed in between is more reactive than the ester). NaBH<sub>4</sub> is too weak for esters and acids. Borane (BH<sub>3</sub>·THF) reduces carboxylic acids selectively.
- **DIBAL-H** at −78 °C (esters, nitriles) and **LiAlH(Ot-Bu)<sub>3</sub>** (acid chlorides) stop at the **aldehyde**.
- **Grignard reagents** add **twice** to esters and acid chlorides, giving 3° alcohols with two identical groups (formates give 2° alcohols). With a carboxylic acid they simply deprotonate it.
- **Gilman reagents** (R<sub>2</sub>CuLi) react with acid chlorides **once**, giving ketones; they ignore esters, ketones and aldehydes.
''') + fig(fig_ketone(), 'Ketones from acids: activate with SOCl₂ and use a cuprate, or go through the nitrile and a Grignard reagent.') + md('''
## 5. Spectroscopy

The C=O stretch tracks reactivity: acid chloride ≈ 1800, anhydride two bands ≈ 1820 and 1760, ester ≈ 1735, acid ≈ 1710, amide ≈ 1650–1690 cm<sup>−1</sup>; nitrile C≡N ≈ 2250. Conjugation lowers each by 20–30 cm<sup>−1</sup>. In <sup>1</sup>H NMR, the H on the carbon attached to an ester oxygen (O–CH) appears at δ 3.5–4.5, while H next to the C=O is near δ 2.0–2.5; N–H of amides appears at δ 5–8 (broad).
''') + ex('Predict the product', 'Methyl benzoate is treated with excess CH<sub>3</sub>MgBr, then H<sub>3</sub>O<sup>+</sup>.',
          'The first CH_{3}<sup>−</sup> adds and methoxide leaves, giving acetophenone, which is more reactive than the ester and immediately takes a second CH_{3}<sup>−</sup>. Workup gives **2-phenylpropan-2-ol**, a 3° alcohol with two methyl groups that both came from the Grignard.') + ex('Choose a reagent', 'Convert butanoyl chloride into butanal, and into pentan-2-one.',
          'Aldehyde: **LiAlH(Ot-Bu)_{3}** at −78 °C (one hydride). Ketone: **(CH_{3})_{2}CuLi**; a Grignard would add twice and give a 3° alcohol.') + ex('Uphill conversion', 'How do you turn N,N-dimethylacetamide into methyl acetate?',
          'An amide is below an ester on the ladder, so go through the acid: H_{3}O<sup>+</sup>, heat → acetic acid (+ dimethylammonium). Then CH_{3}OH, H_{2}SO_{4} (Fischer), or SOCl_{2} then CH_{3}OH/pyridine.') + ex('Acidity', 'Rank: acetic acid, 2-chloropropanoic acid, 3-chloropropanoic acid, propanoic acid.',
          'Induction fades with distance: **2-chloropropanoic (2.8) > 3-chloropropanoic (4.0) > acetic (4.76) > propanoic (4.87)**. The extra CH_{3} of propanoic acid donates slightly and weakens it.') + md('''
## 6. Common mistakes

- Stopping a Grignard at the ketone with an ester (it adds twice) or adding a Grignard to an acid (it just deprotonates it).
- Using NaBH<sub>4</sub> for esters, acids or amides.
- Drawing an alcohol from LiAlH<sub>4</sub> reduction of an amide (it gives an amine).
- Converting a less reactive derivative directly into a more reactive one (amide → acid chloride).
- Forgetting that base hydrolysis gives the carboxylate until acid workup.

## 7. Check yourself

- Why is saponification irreversible but Fischer esterification reversible?
- Which reagents turn benzoic acid into benzaldehyde (two steps)?
- What does propanenitrile give with C<sub>6</sub>H<sub>5</sub>MgBr, then H<sub>3</sub>O<sup>+</sup>?
- Which absorbs at a higher IR frequency: an acid chloride or an amide? Why?

## Summary

Acid derivatives react by addition–elimination. Reactivity runs acid chloride > anhydride > ester ≈ acid > amide, so convert downhill directly and uphill through the acid and SOCl<sub>2</sub>. Hydrolysis gives acids; alcoholysis gives esters; aminolysis gives amides. LiAlH<sub>4</sub> gives 1° alcohols (amines from amides and nitriles); DIBAL-H and LiAlH(Ot-Bu)<sub>3</sub> stop at aldehydes; Grignard reagents add twice to esters (once to nitriles, giving ketones); Gilman reagents convert acid chlorides into ketones.
''')

CARDS = [('Nucleophilic acyl substitution', 'Addition of a nucleophile to C=O, then loss of the leaving group from the tetrahedral intermediate.'),
         ('Reactivity order of acid derivatives', 'Acid chloride > anhydride > ester ≈ acid > amide (> carboxylate).'),
         ('Fischer esterification', 'RCOOH + R′OH with H⁺ ⇌ RCOOR′ + H₂O; driven by excess alcohol or removing water.'),
         ('Saponification', 'Ester + NaOH → carboxylate + alcohol; irreversible because the carboxylate forms.'),
         ('SOCl₂ with a carboxylic acid', 'Gives the acid chloride.'), ('LiAlH₄ with esters and acids', 'Reduces them to 1° alcohols.'),
         ('LiAlH₄ with amides and nitriles', 'Amide → amine (C=O → CH₂); nitrile → 1° amine RCH₂NH₂.'),
         ('DIBAL-H, −78 °C', 'Ester or nitrile → aldehyde.'), ('LiAlH(Ot-Bu)₃', 'Acid chloride → aldehyde.'),
         ('Grignard + ester', 'Adds twice: 3° alcohol with two identical R groups.'), ('Grignard + nitrile', 'Adds once; H₃O⁺ gives a ketone.'),
         ('Gilman reagent + acid chloride', 'R₂CuLi gives a ketone; does not react further.'), ('Grignard + CO₂', 'RMgBr + CO₂, then H₃O⁺ → RCOOH (one more carbon).'),
         ('Inductive effect on acidity', 'Electronegative groups near COOH stabilize the carboxylate and lower pKₐ; the effect fades with distance.'),
         ('Lactone / lactam', 'Cyclic ester / cyclic amide.'), ('IR C=O of acid derivatives', 'Acid chloride 1800, anhydride 1820 + 1760, ester 1735, acid 1710, amide 1650–1690 cm⁻¹.'),
         ('Amide resonance', 'N lone pair delocalized into C=O: planar, restricted C–N rotation, weak base, least reactive derivative.')]

CONCEPT = [
    ('Why do aldehydes and ketones undergo addition, while acid chlorides undergo substitution?', 'Acid chlorides have a good leaving group on the carbonyl carbon; H<sup>−</sup> and R<sup>−</sup> cannot leave', ['Acid chlorides are less electrophilic', 'Aldehydes cannot form tetrahedral intermediates', 'Substitution requires a carbocation'], 'Both form tetrahedral intermediates; only the derivative can re-form C=O by expelling a stable anion.'),
    ('Why is saponification irreversible?', 'The carboxylic acid is deprotonated to a carboxylate, which alkoxide cannot attack', ['The alcohol evaporates', 'NaOH is a catalyst', 'Esters are more stable than acids'], 'RCOO<sup>−</sup> + R′OH: the negatively charged carboxylate is not electrophilic.'),
    ('Why does a Grignard reagent add twice to an ester?', 'The ketone formed after the first addition is more reactive than the ester', ['The ester is more reactive than the ketone', 'Grignard reagents are catalysts', 'Esters have two carbonyl groups'], 'Ketones are more electrophilic than esters (no O lone-pair donation), so they react as soon as they form.'),
    ('Which statement about amides is true?', 'The C–N bond has partial double-bond character, so amides are planar', ['Amides are strong bases', 'Amides are the most reactive acid derivatives', 'The N lone pair is in an sp<sup>3</sup> orbital'], 'Resonance donation of the N lone pair into C=O makes amides planar, unreactive and only weakly basic.'),
    ('In Fischer esterification using CH<sub>3</sub><sup>18</sup>OH, where does the <sup>18</sup>O end up?', 'in the ester (as the OCH<sub>3</sub> oxygen)', ['in the water', 'in the carbonyl oxygen', 'split evenly between ester and water'], 'The alcohol oxygen attacks the carbonyl carbon; the acid’s OH leaves as water.'),
    ('Which reagent converts an acid chloride into a ketone without over-addition?', 'R<sub>2</sub>CuLi', ['RMgBr', 'LiAlH<sub>4</sub>', 'NaBH<sub>4</sub>'], 'Gilman reagents react with acid chlorides but not with the ketone product.'),
    ('Which reagent converts an ester into an aldehyde?', 'DIBAL-H at −78 °C', ['LiAlH<sub>4</sub>', 'NaBH<sub>4</sub>', 'H<sub>3</sub>O<sup>+</sup>'], 'At low temperature the tetrahedral aluminum intermediate survives until workup, so only one hydride is delivered.'),
    ('Why is the β-lactam ring of penicillin unusually reactive?', 'Ring strain and poor amide resonance in the four-membered ring', ['It is aromatic', 'It contains an acid chloride', 'It has no carbonyl group'], 'The strained ring cannot be planar, so the N lone pair donates poorly and the C=O behaves more like a ketone: it acylates the bacterial enzyme.'),
    ('Which conversion requires going through the carboxylic acid?', 'amide → ester', ['acid chloride → amide', 'anhydride → ester', 'ester → amide'], 'An amide is less reactive than an ester; hydrolyze to the acid first, then esterify.'),
    ('Carboxylic acids dissolve in aqueous NaHCO<sub>3</sub>, but most phenols do not, because', 'acids (pK<sub>a</sub> ≈ 5) are deprotonated by bicarbonate (pK<sub>a</sub> of H<sub>2</sub>CO<sub>3</sub> 6.4); phenols (10) are not', ['phenols are more acidic', 'bicarbonate is a strong base', 'acids are more polar'], 'An acid–base reaction goes toward the weaker acid: RCOOH + HCO<sub>3</sub><sup>−</sup> → RCOO<sup>−</sup> + H<sub>2</sub>CO<sub>3</sub>.'),
    ('LiAlH<sub>4</sub> reduction of N,N-dimethylbenzamide gives', 'N,N-dimethylbenzylamine', ['benzyl alcohol', 'benzaldehyde', 'benzoic acid'], 'For amides, the oxygen is lost: C=O → CH<sub>2</sub>, giving an amine.'),
]

def bank(B, n):
    allsub = [(k, s) for k, v in SUBS.items() for s in v]
    def g_rx(r):
        cls, s = r.choice(allsub); k = r.choice(KEYS)
        p = apply(k, s)
        if not p: return None
        wr = []
        for k2 in r.sample(KEYS, len(KEYS)):
            q = apply(k2, s)
            if q and q != p and q not in wr: wr.append(q)
        if len(wr) < 3:
            for x in [acyl_red(s, 'ald'), acyl_red(s, 'alc'), acyl_sub(s, 'O'), acyl_sub(s, 'N'), gilman('CC(=O)Cl', 'C')]:
                if x and x != p and x not in wr: wr.append(x)
        return mq('What is the main organic product of this %s with %s?' % (CLS_NAME[cls], REAG[k][0]), p, wr[:3], WHY[k], stem=s)
    t = B.add('c5_rx', n, 'Acyl substitution and reduction products', g_rx, 100); t['rush'] = True
    def g_reag(r):
        cls, s = r.choice(allsub); k = r.choice(KEYS)
        p = apply(k, s)
        if not p: return None
        wr = [REAG[k2][0] for k2 in r.sample(KEYS, len(KEYS)) if k2 != k and apply(k2, s) != p and REAG[k2][0] != REAG[k][0]]
        return tq('Which reagent accomplishes this conversion?', REAG[k][0], wr[:3], WHY[k], stem=[s, p], ml=['start', 'product'])
    B.add('c5_reag', n, 'Choose the reagent (acid derivatives)', g_reag, 70)
    def g_react(r):
        cls = r.sample(['chloride', 'anhydride', 'ester', 'amide'], 4)
        order = ['chloride', 'anhydride', 'ester', 'amide']
        most = r.random() < 0.6
        pick = min(cls, key=order.index) if most else max(cls, key=order.index)
        ss = {c: r.choice([x for x in SUBS[c] if 'O=C1' not in x]) for c in cls}
        return mq('Which compound reacts %s with water?' % ('fastest' if most else 'slowest'), ss[pick], [ss[c] for c in cls if c != pick],
                  'Acid chloride > anhydride > ester > amide: better leaving group and less lone-pair donation into C=O mean faster attack.')
    B.add('c5_react', n, 'Reactivity of acid derivatives', g_react, 30)
    def g_acid(r):
        xs = r.sample(ACIDS, 4)
        if min(abs(a[1] - b[1]) for a in xs for b in xs if a is not b) < 0.25: return None
        strong = r.random() < 0.65
        xs.sort(key=lambda x: x[1] if strong else -x[1])
        return mq('Which is the %s acid?' % ('strongest' if strong else 'weakest'), xs[0][0], [x[0] for x in xs[1:]],
                  'pK<sub>a</sub>: ' + ', '.join('%s %g' % (x[2], x[1]) for x in sorted(xs, key=lambda x: x[1])) + '. Electronegative groups close to COOH stabilize the carboxylate.')
    B.add('c5_acid', n, 'Acidity of carboxylic acids', g_acid, 40)
    def g_ir(r):
        cls, s = r.choice(allsub)
        right = dict(IR)[cls]
        return tq('Which IR absorption best identifies this %s?' % ('compound'), right, [v for k, v in IR if k != cls][:5], 'Carbonyl frequency rises with reactivity: acid chloride 1800 > anhydride (two bands) > ester 1735 > acid 1710 > amide 1650–1690; nitriles show C≡N at 2250.', stem=s)
    B.add('c5_ir', n, 'IR of acid derivatives', lambda r: (lambda q: (q.update({'c': q['c'][:4]}) or q) if q else q)(g_ir(r)), 28)
    def g_name(r):
        s, names = r.choice(NAMES)
        wr = [x[1][0] for x in r.sample(NAMES, 5) if x[0] != s]
        return tq('What is the name of this compound?', names[0], wr[:3], 'Accepted: ' + ', '.join(names) + '. Acids -oic acid, esters alkyl -oate, acid chlorides -oyl chloride, amides -amide, nitriles -nitrile.', stem=s)
    B.add('c5_names', n, 'Naming acids and derivatives', g_name, 40)
    def g_tet(r):
        cls, s = r.choice([(k, x) for k, v in SUBS.items() if k in ('chloride', 'ester', 'anhydride') for x in v])
        nu = r.choice([('OC', 'CH<sub>3</sub>O<sup>−</sup>'), ('N', 'NH<sub>3</sub>'), ('O', 'HO<sup>−</sup>')])
        lg = {'chloride': '[CX3:1](=[O:2])-[Cl:3]', 'ester': '[CX3:1](=[O:2])-[OX2:3]-[#6;!$(C=O):4]', 'anhydride': '[CX3:1](=[O:2])-[OX2:3]-[CX3:4]=[O:5]'}[cls]
        prod = {'chloride': '[C:1]([O-:2])(%s)[Cl:3]', 'ester': '[C:1]([O-:2])(%s)[O:3][#6:4]', 'anhydride': '[C:1]([O-:2])(%s)[O:3][C:4]=[O:5]'}[cls] % nu[0]
        t = rxn(lg + '>>' + prod, s)
        if not t: return None
        right = t[0]
        wr = [acyl_sub(s, nu[0]), (rxn(lg + '>>[C+:1](-[O:2])-' + ({'chloride': '[Cl:3]', 'ester': '[O:3][#6:4]', 'anhydride': '[O:3][C:4]=[O:5]'}[cls]), s) or [None])[0],
              (rxn(lg + '>>[C-:1](-[O:2])-' + ({'chloride': '[Cl:3]', 'ester': '[O:3][#6:4]', 'anhydride': '[O:3][C:4]=[O:5]'}[cls]), s) or [None])[0]]
        wr = [w for w in wr if w and w != right]
        if len(wr) < 3: return None
        return mq('Which structure is the tetrahedral intermediate when %s attacks this %s?' % (nu[1], CLS_NAME[cls]), right, wr, 'The nucleophile bonds to the carbonyl carbon, which becomes sp<sup>3</sup> and carries O<sup>−</sup>, the nucleophile and the leaving group. No carbocation or carbanion forms.', stem=s)
    B.add('c5_tet', n, 'The tetrahedral intermediate', g_tet, 30)
    def g_con(r):
        q, a, w, e = r.choice(CONCEPT)
        return mc(q, a, w, e)
    B.add('c5_concept', n, 'Acid derivative concepts', g_con, len(CONCEPT))

RANK = []
_r = random.Random('o2c5')
for s in [['CC(=O)Cl', 'CC(=O)OC(C)=O', 'CC(=O)OC', 'CC(N)=O'], ['O=C(Cl)c1ccccc1', 'O=C(OC)c1ccccc1', 'O=C(N)c1ccccc1', 'O=C([O-])c1ccccc1'], ['CCC(=O)Cl', 'CCC(=O)OC(=O)CC', 'CCC(=O)OC', 'CCC(=O)N(C)C']]:
    for _ in range(2): RANK.append(rankm('acyl', 'Order by reactivity toward nucleophilic acyl substitution, most reactive first.', s, 'Acid chloride > anhydride > ester > amide > carboxylate.', _r))
for s, e in [(['ClC(Cl)(Cl)C(=O)O', 'ClC(Cl)C(=O)O', 'ClCC(=O)O', 'CC(=O)O'], 'pK<sub>a</sub> 0.65 < 1.29 < 2.86 < 4.76: each Cl stabilizes the carboxylate.'),
             (['CCC(Cl)C(=O)O', 'CC(Cl)CC(=O)O', 'O=C(O)CCCCl', 'CCCC(=O)O'], '2.86 < 4.05 < 4.52 < 4.82: induction fades with distance.'),
             (['O=C(O)c1ccc([N+](=O)[O-])cc1', 'O=C(O)c1ccc(Cl)cc1', 'O=C(O)c1ccccc1', 'COc1ccc(C(=O)O)cc1'], '3.44 < 3.98 < 4.20 < 4.47: withdrawing groups strengthen, donors weaken.'),
             (['FCC(=O)O', 'ClCC(=O)O', 'BrCC(=O)O', 'ICC(=O)O'], '2.59 < 2.86 < 2.90 < 3.18: more electronegative halogen, stronger acid.'),
             (['O=C(O)C(F)(F)F', 'CC(=O)O', 'Oc1ccccc1', 'CCO'], '0.23 < 4.76 < 10 < 16.')]:
    for _ in range(2): RANK.append(rankm('acid', 'Order from strongest acid to weakest acid.', s, e, _r))

TAP = [tap('elec', 'Tap the carbonyl carbon that reacts fastest with CH<sub>3</sub>OH.', 'CC(=O)CCC(=O)Cl', [5], 'The acid chloride carbon: best leaving group, most electrophilic.', cand=[1, 5]),
       tap('elec', 'Tap the carbonyl carbon that LiAlH(Ot-Bu)<sub>3</sub> reduces.', 'COC(=O)CCC(=O)Cl', [6], 'Only the acid chloride is reactive enough for this mild hydride.', cand=[2, 6]),
       tap('elec', 'Tap the carbonyl carbon attacked first by NH<sub>3</sub>.', 'CC(=O)OC(=O)CCC(N)=O', [1, 4], 'Either anhydride carbonyl; the amide carbonyl is far less reactive.', cand=[1, 4, 8]),
       tap('elec', 'Tap the carbonyl carbon NaBH<sub>4</sub> reduces.', 'CCOC(=O)CCC(C)=O', [7], 'NaBH<sub>4</sub> reduces the ketone but not the ester.', cand=[3, 7]),
       tap('elec', 'Tap the carbonyl carbon a Gilman reagent attacks.', 'CC(=O)CCC(=O)Cl', [5], 'Cuprates react with acid chlorides and leave ketones alone.', cand=[1, 5])]
NAMES_ACT = [{'m': M(s), 'a': names, 'f': formula(s)} for s, names in NAMES]

def _synth():
    r = random.Random('o2c5s'); out = []
    paths = [('CCC(=O)O', ['SOCl2a', 'Me2CuLi']), ('O=C(O)c1ccccc1', ['SOCl2a', 'LTBA']), ('CCCC#N', ['H3Oheat', 'EtOHH']), ('CC(C)C(=O)O', ['EtOHH', 'MeMgBr2']),
             ('CCC(=O)OC', ['NH3a', 'LiAlH4a']), ('CCCC(=O)O', ['SOCl2a', 'Me2NH', 'LiAlH4a']), ('CCC(N)=O', ['dehyd', 'MeMgBr2']), ('CC(=O)OCC', ['DIBAL', 'wittig1'])]
    pool = ['SOCl2a', 'H2Oa', 'MeOHpyr', 'EtOHH', 'NH3a', 'Me2NH', 'NaOHsap', 'H3Oheat', 'LiAlH4a', 'DIBAL', 'LTBA', 'MeMgBr2', 'PhMgBr2', 'Me2CuLi', 'dehyd', 'NaCNalk', 'NaBH4', 'wittig1', 'RMgBr_C', 'HCN', 'acetalMe', 'imineMe', 'LiAlH4k', 'PBr3', 'Jones', 'NaOEt']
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
        else: print('synth fail', start, keys)
    return out
SYNTH = _synth()
