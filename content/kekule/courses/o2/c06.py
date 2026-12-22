from ox import *
from rx import *
from enol import *
import enol as E
import random
from rdkit import Chem

CH = dict(n=6, short='Enols & Enolates', title='Enols, Enolates and Alpha-Carbon Chemistry', color='#34d399')

def nC(s): return sum(1 for a in Chem.MolFromSmiles(s).GetAtoms() if a.GetSymbol() == 'C')

# ---------- figures ----------
def fig_taut():
    a = scheme([('CC(C)=O', 'keto form (> 99.99%)'), ['H⁺ or HO⁻', '', 'eq'], ('C=C(C)O', 'enol form')], 'Keto–enol tautomerism: a proton and a double bond move', w=660, mw=130)
    b = scheme([('CC(=O)CC(C)=O', 'keto (24%)'), ['', '', 'eq'], ('CC(=O)C=C(C)O', 'enol (76%), H-bonded')], None, w=660, mw=130, label='1,3-dicarbonyl enol')
    return a + b
def fig_pka():
    items = [('CC', 'ethane  ~50'), ('CC(N(C)C)=O', 'amide  ~30'), ('CCOC(C)=O', 'ester  25'), ('CC#N', 'nitrile  25'), ('CC(C)=O', 'ketone  19–20'), ('CC=O', 'aldehyde  17'),
             ('CCOC(=O)CC(=O)OCC', 'malonic ester  13'), ('CCOC(=O)CC(C)=O', 'acetoacetic ester  11'), ('CC(=O)CC(C)=O', '1,3-diketone  9'), ('C[N+](=O)[O-]', 'nitromethane  10')]
    return gallery(items, 5, 660, 'pKₐ of the most acidic C–H (α to the electron-withdrawing group)', mw=104)
def fig_site():
    a = scheme([('CC1CCCCC1=O', '2-methylcyclohexanone'), ['LDA, THF, −78 °C', 'fast, irreversible'], ('CC1CCCC=C1[O-]', 'kinetic enolate (less substituted)'), ['CH₃I'], ('CC1CCCC(C)C1=O', '2,6-dimethyl')],
               'Kinetic vs thermodynamic enolates', w=660, mw=130)
    b = scheme([('CC1CCCCC1=O', ''), ['NaOEt, EtOH, 25 °C', 'reversible'], ('CC1=C([O-])CCCC1', 'thermodynamic enolate (more substituted C=C)'), ['CH₃I'], ('CC1(C)CCCCC1=O', '2,2-dimethyl')], None, w=660, mw=130, label='thermodynamic')
    return a + b
def fig_aldol():
    a = scheme([('[CH2-]C=O', 'enolate'), '+', ('CC=O', 'acetaldehyde'), ['C–C bond forms'], ('CC([O-])CC=O', 'alkoxide'), ['H₂O'], ('CC(O)CC=O', 'β-hydroxy aldehyde')],
               'The aldol reaction: an enolate adds to a second carbonyl', w=660, mw=118)
    b = scheme([('CC(O)CC=O', 'aldol'), ['NaOH, heat', '−H₂O (E1cB)'], ('CC=CC=O', 'α,β-unsaturated aldehyde')], None, w=660, mw=118, label='aldol condensation')
    return a + b
def fig_claisen():
    a = scheme([('CCOC(C)=O', 'ethyl acetate (×2)'), ['1. NaOEt', '2. H₃O⁺'], ('CCOC(=O)CC(C)=O', 'ethyl acetoacetate (β-keto ester)')], 'Claisen condensation and its intramolecular version', w=660, mw=140)
    b = scheme([('CCOC(=O)CCCCC(=O)OCC', 'diethyl hexanedioate'), ['1. NaOEt', '2. H₃O⁺'], ('CCOC(=O)C1CCCC1=O', '5-membered β-keto ester')], None, w=660, mw=140, label='Dieckmann')
    return a + b
def fig_mal():
    a = scheme([('CCOC(=O)CC(=O)OCC', 'diethyl malonate'), ['1. NaOEt', '2. CH₃CH₂Br'], ('CCOC(=O)C(CC)C(=O)OCC', 'alkylated'), ['H₃O⁺, heat', '−CO₂, −2 EtOH'], ('CCCC(=O)O', 'butanoic acid')],
               'Malonic ester synthesis: an acid with two new carbons', w=660, mw=130)
    b = scheme([('CCOC(=O)CC(C)=O', 'ethyl acetoacetate'), ['1. NaOEt', '2. PhCH₂Br'], ('CCOC(=O)C(Cc1ccccc1)C(C)=O', 'alkylated'), ['H₃O⁺, heat', '−CO₂'], ('CC(=O)CCc1ccccc1', 'methyl ketone')], None, w=660, mw=130, label='acetoacetic')
    return a + b
def fig_decarb():
    return scheme([('CC(=O)CC(=O)O', 'β-keto acid'), ['heat', 'cyclic 6-atom TS'], ('C=C(C)O', 'enol'), '+', ('O=C=O', 'CO₂'), ['tautomerize'], ('CC(C)=O', 'ketone')],
                  'Decarboxylation of a β-keto acid (or malonic acid)', w=660, mw=110)
def fig_rob():
    return scheme([('O=C1CCCCC1', 'cyclohexanone'), '+', ('C=CC(C)=O', 'MVK'), ['base', 'Michael'], ('CC(=O)CCC1CCCCC1=O', '1,5-diketone'), ['base, heat', 'aldol, −H₂O'], ('O=C1C=C2CCCCC2CC1', 'fused cyclohexenone')],
                  'Robinson annulation = Michael addition + intramolecular aldol condensation', w=660, mw=118)

def lesson():
    return md('''
A carbonyl group does more than accept nucleophiles. The C–H bonds on the carbon next to it (the **α carbon**) are unusually acidic, because removing that proton gives an anion whose charge is shared with the oxygen. That anion, the **enolate**, is a carbon nucleophile, and it is how chemists build C–C bonds next to carbonyls: alkylations, the aldol reaction, the Claisen condensation, Michael additions, and the malonic and acetoacetic ester syntheses. This chapter is the heart of carbonyl synthesis and a large share of any second-semester exam.

## 1. Enols and tautomerism

A carbonyl compound with an α-H is in equilibrium with its **enol** (ene + ol). The two forms are **tautomers**: constitutional isomers that interconvert by moving a proton and a double bond. They are not resonance structures; atoms move.
''') + fig(fig_taut(), 'Simple ketones are almost entirely keto (C=O is much stronger than C=C). 1,3-Dicarbonyls are mostly enol, because the enol C=C is conjugated with the second C=O and an internal hydrogen bond closes a six-membered ring.') + md('''
Tautomerization is catalyzed by acid (protonate O, then remove the α-H) or base (remove the α-H, then protonate O). Two consequences show up on exams:

- **Racemization**: a stereocenter at the α carbon is lost in acid or base, because the planar enol or enolate can be reprotonated from either face. A stereocenter elsewhere is untouched.
- **Deuterium exchange**: in D<sub>2</sub>O with NaOD, every α-H is replaced by D (acetone becomes CD<sub>3</sub>COCD<sub>3</sub>). Counting exchangeable hydrogens is a quick way to count α-Hs.

The more substituted enol is the more stable one (like alkenes), and conjugation with a ring or second carbonyl increases the enol content.

## 2. Acidity of α hydrogens

An α-H on a ketone has pK<sub>a</sub> ≈ 19–20, an aldehyde about 17, an ester 25, a nitrile 25. Compare ethane at 50: the carbonyl makes the C–H about 10<sup>30</sup> times more acidic. A hydrogen **between two carbonyls** is far more acidic (pK<sub>a</sub> 9–13) because the charge spreads over two oxygens.
''') + fig(fig_pka(), 'Carbon acids. Ester and amide α-Hs are less acidic than ketone α-Hs, because the OR or NR₂ lone pair already donates into the C=O.') + md('''
The base must match the acid. Alkoxides (pK<sub>a</sub> of ROH ≈ 16) only partly deprotonate a ketone, which is fine for reversible reactions such as the aldol. To convert a ketone **completely** into its enolate, use **LDA** (lithium diisopropylamide, pK<sub>a</sub> of the amine ≈ 36), a strong, bulky, non-nucleophilic base. For 1,3-dicarbonyls an alkoxide is already strong enough to deprotonate completely.

## 3. Alkylation and regiochemistry

Enolates attack alkyl halides by S<sub>N</sub>2. The same limits apply as in Chapter 5 of Organic I: methyl, primary, allylic and benzylic halides work; tertiary halides eliminate instead.

An unsymmetrical ketone can form two enolates:
''') + fig(fig_site(), 'LDA at −78 °C removes the more accessible, less hindered proton fastest (kinetic control). Weaker bases at room temperature let the enolates equilibrate to the more substituted, more stable one (thermodynamic control).') + md('''
- **Kinetic enolate**: LDA, THF, −78 °C, base added in excess and quickly. Forms at the **less substituted** α carbon.
- **Thermodynamic enolate**: NaOEt, NaH or t-BuOK at room temperature, slight excess of ketone (so proton transfer can equilibrate). Forms the **more substituted** C=C.

Aldehydes are poor substrates for direct alkylation because their enolates attack another aldehyde molecule (aldol) faster than an alkyl halide. The **Stork enamine** method solves this for ketones and aldehydes: the enamine (Chapter 4) is a neutral, mild carbon nucleophile that alkylates at the α carbon and hydrolyzes back to the carbonyl.

## 4. Halogenation of the α carbon

- **Acid** (Br<sub>2</sub>, CH<sub>3</sub>COOH): goes through the enol and stops after **one** halogen, at the more substituted α carbon. The product's electron-withdrawing halogen makes the enol form more slowly.
- **Base** (Br<sub>2</sub>, NaOH): each halogen makes the remaining α-Hs **more** acidic, so substitution continues. A methyl ketone becomes CX<sub>3</sub>, which then leaves as CX<sub>3</sub><sup>−</sup>: the **haloform reaction** gives a carboxylic acid (after acid workup) with one carbon fewer, plus CHX<sub>3</sub>. With I<sub>2</sub>, yellow iodoform precipitates, a classic test for methyl ketones (and for alcohols that oxidize to them).
- **Hell–Volhard–Zelinsky**: Br<sub>2</sub> with catalytic PBr<sub>3</sub> puts one Br on the α carbon of a **carboxylic acid** (via the acid bromide's enol). The α-bromo acid is an S<sub>N</sub>2 substrate (e.g., NH<sub>3</sub> gives an amino acid).

## 5. The aldol reaction

An enolate adds to the C=O of another aldehyde or ketone. Protonation gives a **β-hydroxy carbonyl** (the "aldol"). With heat, base removes the now doubly activated α-H and hydroxide leaves (E1cB), giving an **α,β-unsaturated carbonyl**: the aldol **condensation**.
''') + fig(fig_aldol(), 'Self-aldol of acetaldehyde. Count carbons: two C₂ pieces give a C₄ product. The new C–C bond joins the α carbon of one partner to the carbonyl carbon of the other.') + md('''
To find the product quickly: draw two copies, connect the α carbon of the first to the carbonyl carbon of the second, turn that C=O into OH, and (for a condensation) turn the new C–C bond into C=C and remove the OH. Aldol additions of ketones are uphill and need the condensation (or removal of product) to drive them.

**Crossed (mixed) aldols** give one major product only when one partner **cannot form an enolate** (no α-H: benzaldehyde, formaldehyde, 2,2-dimethylpropanal) and is the better electrophile, or when one partner is converted completely into its enolate first with LDA (a directed aldol). Benzaldehyde with acetone or acetophenone (the Claisen–Schmidt reaction) gives conjugated enones directly.

**Intramolecular aldols** form five- and six-membered rings preferentially. Hexane-2,5-dione gives a cyclopentenone; heptane-2,6-dione gives a cyclohexenone. To predict the product, number the carbons and look for the α carbon that is four or five bonds from the other carbonyl carbon.

**Retro-aldol**: β-hydroxy carbonyls fall apart in base, the reverse reaction. Working backward is also how you design an aldol: disconnect the bond between the α and β carbons of the product.

## 6. Claisen and Dieckmann condensations

Ester enolates add to a second ester. The tetrahedral intermediate expels alkoxide (acyl substitution instead of addition), giving a **β-keto ester**. The equilibrium lies on the product side only because the β-keto ester (pK<sub>a</sub> 11) is deprotonated by the alkoxide. So the starting ester needs **two** α-Hs, and a full equivalent of base is required; acid workup releases the neutral product. Use the alkoxide that matches the ester (NaOEt for ethyl esters) to avoid transesterification.
''') + fig(fig_claisen(), 'A Claisen condensation joins two esters; a Dieckmann condensation does it inside one diester, closing a five-membered ring from a 1,6-diester or a six-membered ring from a 1,7-diester.') + md('''
**Crossed Claisen** reactions work with a non-enolizable ester partner: ethyl benzoate, diethyl carbonate, ethyl formate, or diethyl oxalate. A ketone enolate with an ester gives a 1,3-diketone.

## 7. Conjugate (Michael) addition

Stabilized, soft nucleophiles add to the **β carbon** of an α,β-unsaturated carbonyl (1,4-addition), not to the C=O (1,2-addition). Good Michael donors are enolates of 1,3-dicarbonyls, enamines, cuprates (R<sub>2</sub>CuLi, Chapter 5) and amines or thiols. Hard, reactive nucleophiles (RLi, RMgBr, LiAlH<sub>4</sub>) add 1,2 to the carbonyl. The product of a Michael reaction with an enolate is a **1,5-dicarbonyl**.

The **Robinson annulation** follows a Michael addition to methyl vinyl ketone (MVK) with an intramolecular aldol condensation, building a new cyclohexenone ring. It is a standard way to make steroid ring systems.
''') + fig(fig_rob(), 'Robinson annulation. The Michael step makes a 1,5-diketone; the CH₃ of the former MVK then attacks the ring C=O to close a six-membered ring, and dehydration gives the conjugated enone.') + md('''
## 8. Malonic and acetoacetic ester syntheses

β-Keto acids and malonic acids lose CO<sub>2</sub> on gentle heating through a cyclic six-atom transition state, giving an enol that tautomerizes.
''') + fig(fig_decarb(), 'Decarboxylation needs a carbonyl β to the COOH. Ordinary carboxylic acids do not lose CO₂ on heating.') + md('''
That makes 1,3-dicarbonyls into easily alkylated "enolate equivalents":

- **Malonic ester synthesis**: deprotonate diethyl malonate (NaOEt), alkylate with RX (once or twice), then hydrolyze and decarboxylate (H<sub>3</sub>O<sup>+</sup>, heat). Product: **R–CH<sub>2</sub>–COOH** (or RR′CH–COOH). A dihalide (Br(CH<sub>2</sub>)<sub>4</sub>Br) gives a cycloalkanecarboxylic acid.
- **Acetoacetic ester synthesis**: the same sequence starting from ethyl acetoacetate gives a **methyl ketone**, R–CH<sub>2</sub>–C(=O)CH<sub>3</sub>.

To plan one: find the CH<sub>2</sub>COOH (or CH<sub>2</sub>COCH<sub>3</sub>) piece in the target. Everything else attached to that α carbon came from alkyl halides.
''') + fig(fig_mal(), 'Both syntheses end the same way: hydrolysis of the ester and loss of CO₂. Each alkyl halide used must be suitable for SN2.') + ex('Kinetic or thermodynamic', '2-Methylcyclohexanone is treated with LDA at −78 °C, then with allyl bromide.',
    'LDA removes a proton from the less hindered CH_{2} (C6), forming the kinetic enolate, which attacks allyl bromide by S_N2: **2-allyl-6-methylcyclohexanone**. With NaOEt at room temperature the more substituted enolate dominates and the allyl group ends up on C2, beside the methyl.') + ex('Aldol condensation', 'What forms when butanal is heated with NaOH?',
    'The α carbon (C2) of one butanal attacks C1 of another: 3-hydroxy-2-ethylhexanal. Heating dehydrates it to **2-ethylhex-2-enal** (C_{8}, conjugated). This is an industrial route to 2-ethylhexanol.') + ex('Plan a malonic ester synthesis', 'Which alkyl halides does diethyl malonate need to give 2-methylpentanoic acid?',
    'Mark the α carbon of CH_{3}CH_{2}CH_{2}CH(CH_{3})COOH: it carries a propyl and a methyl group. Alkylate twice (NaOEt, then **CH_{3}CH_{2}CH_{2}Br**; NaOEt, then **CH_{3}I**), then H_{3}O<sup>+</sup> and heat.') + ex('Dieckmann ring size', 'Diethyl heptanedioate is treated with NaOEt, then H_{3}O<sup>+</sup>.',
    'The α carbon of one ester attacks the other ester carbonyl, six atoms away, closing a **six-membered ring**: ethyl 2-oxocyclohexanecarboxylate. A 1,6-diester would give the five-membered ring.') + md('''
## 9. Common mistakes

- Connecting the aldol bond to the carbonyl **oxygen** or to the wrong carbon. The α carbon of one partner bonds to the carbonyl **carbon** of the other.
- Expecting a mixed aldol of two enolizable aldehydes to give one product (it gives four).
- Using a tertiary halide in an enolate alkylation or a malonic synthesis (it eliminates).
- Using NaOH in a Claisen (it saponifies the ester) or NaOMe with an ethyl ester (transesterification scrambles the products).
- Forgetting that the haloform reaction loses a carbon, or that acid-catalyzed halogenation stops at one halogen.
- Adding a Grignard reagent 1,4 to an enone (it adds 1,2; cuprates add 1,4).

## 10. Check yourself

- Why does a Claisen condensation require an ester with two α-Hs?
- Which C–H in ethyl 3-oxobutanoate is removed by NaOEt, and why can NaOEt deprotonate it completely?
- What two starting materials give 4-phenylbut-3-en-2-one by an aldol condensation?
- Which methyl ketone and alkyl halide does the acetoacetic ester synthesis need to make 5-methylhexan-2-one?

## Summary

α-Hydrogens are acidic (ketone 19–20, ester 25, 1,3-dicarbonyl 9–13). Enolates are carbon nucleophiles: they alkylate (kinetic site with LDA at −78 °C, thermodynamic site with alkoxides at room temperature), halogenate (once in acid; to the haloform in base), add to aldehydes and ketones (aldol → β-hydroxy carbonyl → enone), condense with esters (Claisen, Dieckmann → β-keto esters) and add 1,4 to enones (Michael; with an aldol, the Robinson annulation). Malonic and acetoacetic esters, alkylated and then hydrolyzed and decarboxylated, give substituted acetic acids and methyl ketones.
''')

CARDS = [('Enol', 'Tautomer of a carbonyl compound: C=C–OH. Forms through acid or base catalysis; minor for simple ketones.'),
         ('Tautomers vs resonance', 'Tautomers are different compounds (a proton moves); resonance structures are one compound (only electrons move).'),
         ('pKₐ of α-H', 'Aldehyde ~17, ketone 19–20, ester 25, nitrile 25, 1,3-diketone 9, β-keto ester 11, malonic ester 13.'),
         ('LDA', 'Lithium diisopropylamide: strong, bulky, non-nucleophilic base. Converts ketones fully to the kinetic enolate at −78 °C.'),
         ('Kinetic enolate', 'Less substituted; LDA, −78 °C, fast and irreversible.'), ('Thermodynamic enolate', 'More substituted C=C; alkoxide or NaH at room temperature, equilibrating.'),
         ('Acid-catalyzed α-halogenation', 'Via the enol; one X, at the more substituted α carbon.'),
         ('Haloform reaction', 'Methyl ketone + X₂/NaOH → RCOO⁻ + CHX₃. I₂ gives a yellow precipitate (iodoform test).'),
         ('Hell–Volhard–Zelinsky', 'RCH₂COOH + Br₂, PBr₃ → RCHBrCOOH.'),
         ('Aldol reaction', 'Enolate + aldehyde/ketone → β-hydroxy carbonyl; heat dehydrates it to an α,β-unsaturated carbonyl.'),
         ('Crossed aldol works when…', 'one partner has no α-H (benzaldehyde, formaldehyde) or one is preformed as an enolate with LDA.'),
         ('Claisen condensation', '2 esters + NaOR → β-keto ester; driven by deprotonation of the product; needs two α-Hs.'),
         ('Dieckmann condensation', 'Intramolecular Claisen: 1,6-diester → 5-ring, 1,7-diester → 6-ring β-keto ester.'),
         ('Michael addition', 'Soft nucleophile adds to the β carbon of an α,β-unsaturated carbonyl (1,4-addition) → 1,5-dicarbonyl.'),
         ('Robinson annulation', 'Michael addition to MVK, then intramolecular aldol condensation: a new cyclohexenone ring.'),
         ('Malonic ester synthesis', 'CH₂(CO₂Et)₂: NaOEt, RX, then H₃O⁺, heat → RCH₂COOH.'), ('Acetoacetic ester synthesis', 'CH₃COCH₂CO₂Et: NaOEt, RX, then H₃O⁺, heat → RCH₂COCH₃.'),
         ('Decarboxylation', 'β-Keto acids and malonic acids lose CO₂ on heating via a cyclic six-atom transition state.'),
         ('Racemization at the α carbon', 'Acid or base forms the planar enol/enolate, which is reprotonated on either face.')]

CONCEPT = [
    ('Why is an α-H of a ketone much more acidic than an H of an alkane?', 'The enolate’s negative charge is delocalized onto the electronegative oxygen', ['The α carbon is sp<sup>2</sup>', 'The C–H bond is longer', 'The carbonyl carbon is positively charged after deprotonation'], 'Resonance puts most of the charge on O: pK<sub>a</sub> 19–20 vs about 50 for ethane.'),
    ('Which base converts cyclohexanone completely into its enolate?', 'LDA', ['NaOEt', 'NaOH', 'Et<sub>3</sub>N'], 'Diisopropylamine (pK<sub>a</sub> 36) is far weaker an acid than the ketone (19), so the equilibrium lies completely on the enolate side.'),
    ('Why is LDA preferred over n-BuLi for making enolates?', 'It is too hindered to add to the carbonyl carbon', ['It is a stronger base', 'It is soluble in water', 'It forms the thermodynamic enolate'], 'n-BuLi is also nucleophilic and adds to C=O; the bulky isopropyl groups stop LDA from doing that.'),
    ('(R)-3-Methylpentan-2-one is dissolved in NaOD/D<sub>2</sub>O. What happens to its optical activity?', 'It is lost, because the stereocenter is an α carbon', ['It is unchanged', 'It doubles', 'It inverts completely to (S)'], 'The planar enolate is deuterated from either face, giving a racemic mixture (also deuterated).'),
    ('Why does acid-catalyzed bromination of a ketone stop after one Br?', 'The Br withdraws electrons and slows formation of the next enol', ['Br<sub>2</sub> is consumed', 'The product precipitates', 'The α carbon becomes sp'], 'In base the opposite happens: Br makes the remaining α-Hs more acidic, so all of them are replaced.'),
    ('Which compound gives a positive iodoform test?', 'butan-2-one', ['pentan-3-one', 'butanal', 'cyclohexanone'], 'Only methyl ketones (and alcohols oxidized to them, such as ethanol and propan-2-ol) give CHI<sub>3</sub>.'),
    ('What drives a Claisen condensation to completion?', 'Deprotonation of the β-keto ester product by the alkoxide', ['Precipitation of the product', 'Loss of CO<sub>2</sub>', 'Formation of a stable carbocation'], 'The addition–elimination itself is roughly thermoneutral; forming the stabilized enolate (pK<sub>a</sub> 11) pulls it forward. Esters with only one α-H fail.'),
    ('Why is NaOEt, not NaOH, used in the Claisen condensation of ethyl acetate?', 'NaOH would hydrolyze the ester; ethoxide only regenerates the same ester', ['NaOH is too weak a base', 'Ethoxide is more nucleophilic', 'NaOH does not dissolve in ethanol'], 'Hydroxide saponifies esters irreversibly. A matching alkoxide makes transesterification harmless.'),
    ('Which reagent adds to the β carbon of cyclohex-2-enone?', '(CH<sub>3</sub>)<sub>2</sub>CuLi', ['CH<sub>3</sub>MgBr', 'CH<sub>3</sub>Li', 'LiAlH<sub>4</sub>'], 'Soft cuprates add 1,4; hard organolithiums, Grignards and hydrides add 1,2 to the C=O.'),
    ('A mixed aldol of propanal and butanal (both with NaOH) gives', 'a mixture of four aldol products', ['one product', 'two products', 'no reaction'], 'Each aldehyde can be the enolate or the electrophile: 2 × 2 = 4 combinations.'),
    ('The malonic ester synthesis makes which type of product?', 'a substituted acetic acid, RCH<sub>2</sub>COOH', ['a methyl ketone', 'a β-hydroxy aldehyde', 'a 1,5-diketone'], 'After alkylation, hydrolysis and decarboxylation, only one COOH remains on the alkylated carbon. The acetoacetic ester synthesis gives methyl ketones.'),
    ('Why does a β-keto acid decarboxylate easily while butanoic acid does not?', 'The β C=O accepts the electrons through a cyclic six-membered transition state, giving an enol', ['β-Keto acids are stronger acids', 'CO<sub>2</sub> is a good leaving group from any acid', 'Butanoic acid has no α-H'], 'The enol intermediate tautomerizes to the ketone. Without a β-carbonyl there is no low-energy path.'),
    ('Hexane-2,5-dione with NaOH and heat gives a ring of what size?', 'five-membered', ['three-membered', 'four-membered', 'six-membered'], 'An α-CH<sub>3</sub> attacks the other C=O four bonds away: 3-methylcyclopent-2-enone. A seven-membered ring through the other α-C is not favored.'),
    ('In an aldol condensation, the dehydration step proceeds by', 'E1cB: deprotonation to an enolate, then loss of HO<sup>−</sup>', ['E2 with hydroxide leaving in one step', 'S<sub>N</sub>1', 'a radical chain'], 'Hydroxide is a poor leaving group, but the enolate pushes it out; conjugation of the product makes the step downhill.'),
]

# ---------- banks ----------
KET = ['CC(C)=O', 'CCC(C)=O', 'CC1CCCCC1=O', 'CCC(=O)CC', 'O=C1CCCCC1', 'O=C1CCCC1', 'CC(=O)c1ccccc1', 'CC(C)C(C)=O', 'CCCC(C)=O', 'CC(C)CC(C)=O', 'CC1CCCC1=O']
ALD = ['CCC=O', 'CCCC=O', 'CC(C)CC=O', 'O=CCc1ccccc1', 'CCCCC=O', 'CC=O', 'CC(C)CCC=O', 'O=CCC1CCCCC1', 'CCCCCC=O', 'O=CCCc1ccccc1', 'COCCC=O']
NONENOL = [('O=Cc1ccccc1', 'benzaldehyde'), ('O=Cc1ccco1', 'furfural'), ('CC(C)(C)C=O', '2,2-dimethylpropanal'), ('COc1ccc(C=O)cc1', '4-methoxybenzaldehyde')]
RX = [('C', 'CH<sub>3</sub>I'), ('CC', 'CH<sub>3</sub>CH<sub>2</sub>Br'), ('CC=C', 'CH<sub>2</sub>=CHCH<sub>2</sub>Br'), ('Cc1ccccc1', 'C<sub>6</sub>H<sub>5</sub>CH<sub>2</sub>Br'), ('CCC', 'CH<sub>3</sub>CH<sub>2</sub>CH<sub>2</sub>Br')]
ESTERS = ['CCOC(C)=O', 'CCOC(=O)CC', 'CCOC(=O)CCC', 'COC(=O)CCc1ccccc1', 'CCOC(=O)CC(C)C']
CROSSE = [('CCOC(=O)c1ccccc1', 'ethyl benzoate'), ('CCOC=O', 'ethyl formate'), ('CCOC(=O)OCC', 'diethyl carbonate'), ('CCOC(=O)C(=O)OCC', 'diethyl oxalate')]
DIESTERS = ['CCOC(=O)CCCCC(=O)OCC', 'CCOC(=O)CCCCCC(=O)OCC', 'COC(=O)CCCCC(=O)OC', 'CCOC(=O)CC(C)CCC(=O)OCC']
DIKET = ['CC(=O)CCC(C)=O', 'CC(=O)CCCC(C)=O', 'CC(=O)CCCCC(C)=O', 'O=CCCCCC=O', 'O=C(CCC(C)=O)c1ccccc1', 'CC(=O)CC(C)CC(C)=O', 'CC(=O)CCCC(=O)c1ccccc1', 'CC(C)C(=O)CCCC(C)=O', 'O=C1CCCC1CCC(C)=O', 'O=CCCCCCC=O']
ACCEPT = [('C=CC(C)=O', 'methyl vinyl ketone'), ('O=C1C=CCCC1', 'cyclohex-2-enone'), ('C=CC#N', 'acrylonitrile'), ('C=CC(=O)OCC', 'ethyl acrylate'), ('CC=CC(C)=O', 'pent-3-en-2-one')]
DONORS = [('CCOC(=O)CC(=O)OCC', 'diethyl malonate'), ('CCOC(=O)CC(C)=O', 'ethyl acetoacetate'), ('CC(=O)CC(C)=O', 'pentane-2,4-dione'), ('CCOC(=O)CC#N', 'ethyl cyanoacetate')]
PKA = [('CC', 50, 'ethane'), ('CC(=O)N(C)C', 30, 'N,N-dimethylacetamide'), ('CCOC(C)=O', 25, 'ethyl acetate'), ('CC#N', 25, 'acetonitrile'), ('CC(C)=O', 19.3, 'acetone'),
       ('CC=O', 17, 'acetaldehyde'), ('CCOC(=O)CC(=O)OCC', 13, 'diethyl malonate'), ('CCOC(=O)CC(C)=O', 11, 'ethyl acetoacetate'), ('CC(=O)CC(C)=O', 9, 'pentane-2,4-dione'),
       ('C[N+](=O)[O-]', 10.2, 'nitromethane'), ('CCO', 16, 'ethanol'), ('C#C', 25, 'ethyne'), ('Cc1ccccc1', 41, 'toluene'), ('O=C(CC(=O)c1ccccc1)c1ccccc1', 9, 'dibenzoylmethane')]

def _dist(cands, right):
    out = []
    for x in cands:
        if x and x != right and x not in out and Chem.MolFromSmiles(x).GetNumHeavyAtoms() >= 3: out.append(x)
    return out

def bank(B, n):
    def g_alk(r):
        s = r.choice(KET); R, Rn = r.choice(RX)
        mode = r.choice(['kinetic', 'thermo'])
        right = alkylate(s, R, mode)
        if not right: return None
        other = alkylate(s, R, 'thermo' if mode == 'kinetic' else 'kinetic')
        wr = _dist([other, E.aldol(s, cond=False) if False else None, run1('[CX3:1]=[O:2]>>[C:1](O)' + R, s) if R == 'C' else run1('[CX3:1]=[O:2]>>[C:1]([OH:2])' + R, s),
                    alkylate(right, R, mode), run1('[C:1]=[O:2]>>[C:1]=[O:2]' + R, s) if False else None], right)
        # O-alkylation (enol ether) distractor
        site = enolate_site(s, mode)
        if site is not None:
            en = E.enol(s, site)
            if en: wr += _dist([run1('[OH1:1][C:2]=[C:3]>>[O:1](' + R + ')[C:2]=[C:3]', en)], right)
        wr = _dist(wr, right)
        cond = 'LDA, THF, −78 °C' if mode == 'kinetic' else 'NaOEt, EtOH, 25 °C (equilibrating)'
        e = ('LDA at −78 °C removes the most accessible α-H (kinetic enolate)' if mode == 'kinetic' else 'Equilibrating conditions favor the more substituted enolate (thermodynamic)') + '; the enolate carbon attacks the alkyl halide by S<sub>N</sub>2.'
        if other == right: e = 'Only one kind of α carbon can react, so both conditions give the same product. ' + e
        return mq('This ketone is treated with %s, then %s. What is the major product?' % (cond, Rn), right, wr[:3], e, stem=s)
    t = B.add('c6_alk', n, 'Enolate alkylation (kinetic vs thermodynamic)', g_alk, 60); t['rush'] = True

    def g_aldol(r):
        s = r.choice(ALD + ['CC(C)=O', 'O=C1CCCCC1', 'CC(=O)c1ccccc1'])
        cond = r.random() < 0.5 or s in ('CC(C)=O', 'O=C1CCCCC1', 'CC(=O)c1ccccc1')
        right = E.aldol(s, cond=cond)
        if not right: return None
        add = E.aldol(s, cond=False); con = E.aldol(s, cond=True)
        m = Chem.MolFromSmiles(s); c = [x[0] for x in E.carbonyls(s)][0]
        # wrong: O-linked, beta-carbon linked, Claisen-like
        wr = [add if cond else con, run1('[CX3:1]=[O:2]>>[C:1]([OH:2])', s)]
        al = E.alphas(s)
        if al:
            a = al[0][0]
            far = [x.GetIdx() for x in m.GetAtomWithIdx(a).GetNeighbors() if x.GetSymbol() == 'C' and x.GetIdx() != c]
            if far:
                wr.append(E._join(s, far[0], s, c, 'cond' if cond else 'add'))
        rw = Chem.RWMol(Chem.CombineMols(m, m)); o = [x.GetIdx() for x in m.GetAtomWithIdx(c).GetNeighbors() if x.GetSymbol() == 'O'][0]
        if al:
            rw.AddBond(al[0][0], o + m.GetNumAtoms(), Chem.BondType.SINGLE); rw.GetBondBetweenAtoms(c + m.GetNumAtoms(), o + m.GetNumAtoms()).SetBondType(Chem.BondType.SINGLE)
            rw.GetBondBetweenAtoms(c + m.GetNumAtoms(), o + m.GetNumAtoms()); x = E._fin(rw)
            if x: wr.append(x)
        wr = _dist(wr, right)
        cnd = 'NaOH, heat' if cond else 'NaOH, 5 °C'
        return mq('What is the main product of this compound with %s?' % cnd, right, wr[:3],
                  'The α carbon of one molecule bonds to the carbonyl carbon of a second; ' + ('heat dehydrates the β-hydroxy carbonyl to the conjugated α,β-unsaturated product.' if cond else 'at low temperature the β-hydroxy carbonyl (aldol addition product) is isolated.'), stem=s)
    t = B.add('c6_aldol', n, 'Aldol addition and condensation', g_aldol, 40); t['rush'] = True

    def g_cross(r):
        d = r.choice(['CC(C)=O', 'O=C1CCCCC1', 'CC(=O)c1ccccc1', 'CCC(=O)CC', 'CC=O', 'O=C1CCCC1'])
        e, en = r.choice(NONENOL)
        right = E.aldol(d, e, cond=True)
        if not right: return None
        wr = _dist([E.aldol(d, e, cond=False), E.aldol(d, cond=True), E.aldol(e, d, cond=True) if E.alphas(e) else None,
                    run1('[CX3;H1:1]=[O:2]>>[C:1][OH:2]', e) and None, canon(right.replace('=', '', 0))], right)
        # self-condensation of the ketone and Cannizzaro-like alcohol
        wr = _dist(wr + [run1('[CX3;H1:1]=[O:2]>>[CH2:1][OH:2]', e)], right)
        return mq('The ketone/aldehyde shown first is treated with NaOH and %s, then heated. What is the major product?' % en, right, wr[:3],
                  '%s has no α-H, so it can only be the electrophile. The enolate of the other partner adds to it, and heat dehydrates the aldol to the conjugated enone (Claisen–Schmidt reaction).' % en.capitalize(),
                  stem=[d, e], ml=['enolate source', en])
    B.add('c6_cross', n, 'Crossed aldol reactions', g_cross, 30)

    def g_claisen(r):
        kindq = r.random()
        if kindq < 0.4:
            s = r.choice(ESTERS); right = E.claisen(s); stem = [s]; ml = None
            q = 'What is the product of this ester with 1. NaOEt (1 equiv); 2. H<sub>3</sub>O<sup>+</sup>?'
            e = 'Claisen condensation: the ester enolate attacks a second ester; ethoxide leaves; the product is a β-keto ester (C count doubles minus the OEt).'
        elif kindq < 0.7:
            s = r.choice(DIESTERS); right = E.intra(s, 'claisen'); stem = [s]; ml = None
            q = 'What is the product of this diester with 1. NaOEt; 2. H<sub>3</sub>O<sup>+</sup>?'
            e = 'Dieckmann condensation: an intramolecular Claisen forms the five- or six-membered β-keto ester.'
        else:
            d = r.choice(ESTERS + ['CC(C)=O', 'O=C1CCCCC1']); a, an = r.choice(CROSSE)
            right = E.claisen(d, a); stem = [d, a]; ml = ['enolate source', an]
            q = 'These are combined with NaOEt, then H<sub>3</sub>O<sup>+</sup>. What is the crossed Claisen product?'
            e = '%s has no α-H, so it only accepts. The enolate attacks it and ethoxide leaves.' % an.capitalize()
            s = d
        if not right: return None
        wr = _dist([E.aldol(s, cond=False) if E.carbonyls(s) and E.carbonyls(s)[0][2] in ('ald', 'ket') else None, acyl_sub(s, 'O'),
                    run1('[CX3:1](=[O:2])[OX2][CH2][CH3]>>[C:1](=[O:2])O', right), run1('[CX3:1](=[O:2])[CX4:3][CX3:4]=[O:5]>>[C:1](=[O:2])[C:3][C:4][OH:5]', right),
                    run1('[CX3:1](=[O:2])[OX2:3][CH2][CH3]>>[C:1](=[O:2])', right) and None], right)
        if len(wr) < 3:
            wr += _dist([decarbox(run1('[CX3:1](=[O:2])[OX2][CH2][CH3]>>[C:1](=[O:2])O', right) or 'C'), E.alkylate(right, 'CC') if E.alphas(right) else None], right)
        wr = _dist(wr, right)
        return mq(q, right, wr[:3], e, stem=stem, ml=ml)
    B.add('c6_claisen', n, 'Claisen and Dieckmann condensations', g_claisen, 40)

    def g_intra(r):
        s = r.choice(DIKET); right = E.intra(s, 'cond')
        if not right: return None
        wr = _dist([E.intra(s, 'add'), E.intra(s, 'cond', (5,)) if E.intra(s, 'cond', (5,)) != right else E.intra(s, 'cond', (6,)), E.intra(s, 'cond', (7,)), E.intra(s, 'cond', (4,)),
                    E.intra(s, 'cond', (3,))], right)
        if len(wr) < 3: wr += _dist([E.aldol(right, cond=False) if False else None, run1('[C:1]=[C:2][C:3]=[O:4]>>[C:1][C:2][C:3]=[O:4]', right), run1('[C:1]=[C:2][C:3]=[O:4]>>[C:1]=[C:2][C:3][OH:4]', right)], right)
        wr = _dist(wr, right)
        return mq('What is the product of this dicarbonyl compound with NaOH and heat?', right, wr[:3], 'Intramolecular aldol condensation: the ring that forms is five- or six-membered (six preferred when both are possible), and dehydration gives the conjugated enone.', stem=s)
    B.add('c6_intra', n, 'Intramolecular aldol', g_intra, 24)

    def g_mich(r):
        if r.random() < 0.25:
            k = r.choice(['O=C1CCCCC1', 'O=C1CCCC1', 'CC1C(=O)CCCC1=O', 'CC1(C)CCC(=O)CC1'])
            right = E.robinson(k); mich = E.michael(k, 'C=CC(C)=O')
            if not right or not mich: return None
            wr = _dist([mich, E.aldol(k, 'C=CC(C)=O', cond=True), E.intra(mich, 'add', (6,))], right)
            if len(wr) < 3: wr += _dist([run1('[C:1]=[C:2][C:3]=[O:4]>>[C:1][C:2][C:3]=[O:4]', right)], right)
            return mq('What is the final product of this ketone with methyl vinyl ketone, NaOH, heat (Robinson annulation)?', right, wr[:3],
                      'Michael addition gives a 1,5-diketone; the CH<sub>3</sub> ketone’s enolate then attacks the ring C=O (intramolecular aldol), and dehydration gives the fused cyclohexenone.', stem=[k, 'C=CC(C)=O'], ml=['ketone', 'MVK'])
        d, dn = r.choice(DONORS); a, an = r.choice(ACCEPT)
        right = E.michael(d, a)
        if not right: return None
        acs = Chem.MolFromSmiles(a)
        c12 = run1('[C:5]=[C:6][CX3:1]=[O:2]>>[C:5]=[C:6][C:1]([OH:2])C', a)
        # 1,2-adduct of donor carbon to C=O
        site = E.acidic_site(d)
        one2 = None
        cos = [x for x in E.carbonyls(a)]
        if cos and site is not None: one2 = E._join(d, site, a, cos[0][0], 'add')
        alpha_add = None
        hits = acs.GetSubstructMatches(Chem.MolFromSmarts('[CX3:1]=[CX3:2]-[CX3,CX2]'))
        if hits and site is not None:
            md = Chem.MolFromSmiles(d); rw = Chem.RWMol(Chem.CombineMols(md, acs)); off = md.GetNumAtoms()
            rw.AddBond(site, hits[0][1] + off, Chem.BondType.SINGLE); rw.GetBondBetweenAtoms(hits[0][0] + off, hits[0][1] + off).SetBondType(Chem.BondType.SINGLE)
            alpha_add = E._fin(rw)
        wr = _dist([one2, alpha_add, E.claisen(d, a) if E.carbonyls(a) and E.carbonyls(a)[0][2] == 'ester' else None, E.alkylate_at(d, site, 'C=C') if site is not None else None], right)
        return mq('%s is treated with NaOEt and %s. What is the Michael product?' % (dn.capitalize(), an), right, wr[:3],
                  'The stabilized enolate (from the CH between the two electron-withdrawing groups) adds to the β carbon of the acceptor (1,4-addition), giving a 1,5-relationship between the carbonyls.', stem=[d, a], ml=[dn, an])
    B.add('c6_michael', n, 'Michael addition and Robinson annulation', g_mich, 40)

    def g_mal(r):
        malo = r.random() < 0.5
        Rs = r.sample(RX, r.choice([1, 1, 2]))
        tgt = (malonic if malo else acetoacetic)([x[0] for x in Rs])
        start = 'diethyl malonate' if malo else 'ethyl acetoacetate'
        names = ' then '.join('NaOEt, %s' % x[1] for x in Rs)
        if r.random() < 0.5:
            other = (acetoacetic if malo else malonic)([x[0] for x in Rs])
            wr = _dist([other, (malonic if malo else acetoacetic)([x[0] for x in Rs][:1] + ['C']) if len(Rs) == 1 else (malonic if malo else acetoacetic)([Rs[0][0]]),
                        canon((('CCOC(=O)C' if malo else 'CC(=O)C') + ''.join('(%s)' % x[0] for x in Rs) + ('C(=O)OCC' if malo else 'C(=O)OCC'))),
                        (malonic if malo else acetoacetic)(['C' + x[0] for x in Rs])], tgt)
            return mq('%s is treated with %s; then H<sub>3</sub>O<sup>+</sup>, heat. What is the final product?' % (start.capitalize(), names), tgt, wr[:3],
                      'Alkylation at the doubly activated CH<sub>2</sub>, then ester hydrolysis and decarboxylation: %s.' % ('a substituted acetic acid' if malo else 'a methyl ketone'))
        # reverse: which halides
        right = ' and '.join(x[1] for x in Rs)
        pool = [x[1] for x in RX if x not in Rs]
        wr = []
        for _ in range(12):
            alt = r.sample(RX, len(Rs))
            if set(alt) != set(Rs):
                t = ' and '.join(x[1] for x in alt)
                if t not in wr and t != right: wr.append(t)
        wr = [w for w in wr if (malonic if malo else acetoacetic)([x[0] for x in RX if x[1] in w.split(' and ')]) != tgt]
        return tq('Which alkyl halide(s) does the %s synthesis need to make this product?' % ('malonic ester' if malo else 'acetoacetic ester'), right, wr[:3],
                  'Find the α carbon next to the %s; every group on it other than H came from an alkyl halide.' % ('COOH' if malo else 'C(=O)CH<sub>3</sub>'), stem=tgt)
    B.add('c6_malonic', n, 'Malonic and acetoacetic ester syntheses', g_mal, 40)

    def g_halo(r):
        x = r.random()
        if x < 0.35:
            s = r.choice(['CCC(C)=O', 'CC(=O)c1ccccc1', 'CC(C)C(C)=O', 'CC(=O)C1CCCCC1', 'CCCC(C)=O', 'CC(=O)CC(C)C', 'CC(=O)c1ccc(C)cc1', 'CC(=O)C1CCCC1', 'CC(=O)CCc1ccccc1', 'CC(C)(C)C(C)=O'])
            right = haloform(s)
            wr = _dist([halogenate(s), run1('[CH3:1][C:2]=[O:3]>>[C:1](Br)(Br)(Br)[C:2]=[O:3]', s), run1('[CX3:1]=[O:2]>>[C:1][OH:2]', s), canon(right.replace('O)', 'O)').replace('(=O)O', 'C(=O)O', 1)) if '(=O)O' in right else None], right)
            return mq('What organic product is isolated after this ketone reacts with excess I<sub>2</sub>/NaOH, then H<sub>3</sub>O<sup>+</sup>?', right, wr[:3],
                      'Haloform reaction: the CH<sub>3</sub> is triiodinated, CI<sub>3</sub><sup>−</sup> leaves, and the carboxylic acid (one carbon fewer) remains; CHI<sub>3</sub> precipitates.', stem=s)
        if x < 0.7:
            s = r.choice(['CCC(C)=O', 'CC1CCCCC1=O', 'CC(C)C(C)=O', 'CCCC(C)=O', 'CC(C)CC(C)=O', 'CC1CCCC1=O', 'CCC(=O)CC', 'O=C1CCCCC1', 'CC(=O)Cc1ccccc1', 'CCC1CCCCC1=O'])
            right = halogenate(s)
            if not right: return None
            kin = E.alkylate(s, 'Br', 'kinetic')
            wr = _dist([kin, run1('[CH3:1][C:2]=[O:3]>>[C:1](Br)(Br)(Br)[C:2]=[O:3]', s), E.alkylate(right, 'Br', 'thermo'), run1('[CX3:1]=[O:2]>>[C:1](Br)[OH:2]', s)], right)
            return mq('What is the major product of this ketone with Br<sub>2</sub> in acetic acid?', right, wr[:3],
                      'Acid catalysis forms the more substituted enol; it attacks Br<sub>2</sub> once. The new Br slows further enolization, so one Br is added.', stem=s)
        s = r.choice(['CCC(=O)O', 'CCCC(=O)O', 'CC(C)CC(=O)O', 'O=C(O)Cc1ccccc1', 'CCCCC(=O)O', 'CC(C)C(=O)O', 'O=C(O)CC1CCCCC1', 'CCCCCC(=O)O'])
        right = hvz(s)
        wr = _dist([run1('[CX3:1](=[O:2])[OH]>>[C:1](=[O:2])Br', s), run1('[CH3:1][CH2:2]>>[C:1](Br)[C:2]', s), run1('[CX4:1][CX4:2][CX3:3](=O)[OH]>>[C:1](Br)[C:2][C:3](=O)O', s),
                    run1('[CX4:1][CX4:2][CX3:3](=O)[OH]>>[C:1](Br)[C:2]([Br])[C:3](=O)O', s), canon(right).replace('Br', 'Cl')], right)
        return mq('What is the product of this acid with Br<sub>2</sub>, PBr<sub>3</sub> (cat.), then H<sub>2</sub>O (Hell–Volhard–Zelinsky)?', right, wr[:3],
                  'PBr<sub>3</sub> makes the acid bromide, which enolizes; Br<sub>2</sub> brominates the α carbon; water returns the acid.', stem=s)
    t = B.add('c6_halo', n, 'α-Halogenation, haloform and HVZ', g_halo, 45); t['rush'] = True

    def g_acid(r):
        xs = r.sample(PKA, 4)
        if min(abs(a[1] - b[1]) for a in xs for b in xs if a is not b) < 1.5: return None
        xs.sort(key=lambda x: x[1])
        return mq('Which compound has the most acidic C–H (or O–H)?', xs[0][0], [x[0] for x in xs[1:]],
                  'pK<sub>a</sub>: ' + ', '.join('%s %g' % (x[2], x[1]) for x in xs) + '. A C–H between two carbonyls is the most acidic; esters and amides are less acidic than ketones.')
    B.add('c6_acid', n, 'Acidity of α hydrogens', g_acid, 40)

    def g_enol(r):
        s = r.choice(['CCC(C)=O', 'CC1CCCCC1=O', 'CC(C)C(C)=O', 'CC(=O)CC(C)=O', 'CCC=O', 'CC(=O)c1ccccc1', 'O=C1CCCCC1', 'CCC(=O)CC', 'CC(C)C=O', 'CC(=O)Cc1ccccc1', 'CCCC(C)=O', 'O=C1CCCC1', 'CC1CCCC1=O', 'CCOC(=O)CC(C)=O'])
        es = enols(s)
        if r.random() < 0.5:
            right = r.choice(es)
            wr = _dist([run1('[C:1][CX3:2]=[O:3]>>[C:1][C:2][OH:3]', s), run1('[CX3:1](=[O:2])[CX4:3][CX4;!H0:4]>>[C:1](=[O:2])[C:3]=[C:4]', s), run1('[CX3:1](=[O:2])[CX4:3][CX4;!H0:4]>>[C:1]([OH:2])[C:3][C:4]', s)], right)
            wr += _dist([run1('[CX3:1](=[O:2])>>[C:1]O', s)], right)
            for e2 in es:
                pass
            wr = [w for w in wr if w not in es]
            wr = _dist(wr + [run1('[CX4;!H0:1][CX4:2][CX3:3]=[O:4]>>[C:1]=[C:2][C:3][OH:4]', s)], right)
            wr = [w for w in wr if w not in es]
            return mq('Which structure is an enol tautomer of this compound?', right, wr[:3], 'An enol puts the C=C between the carbonyl carbon and an α carbon, and the H on the oxygen. Moving H to any other place is not tautomerism.', stem=s)
        if len(es) < 2: return None
        from rdkit.Chem import rdMolDescriptors as D
        def subs(x):
            m = Chem.MolFromSmiles(x); b = m.GetSubstructMatch(Chem.MolFromSmarts('[C:1]=[C:2][OH]'))
            return sum(1 for a in m.GetAtomWithIdx(b[0]).GetNeighbors() if a.GetSymbol() == 'C') + (3 if Chem.MolFromSmiles(x).HasSubstructMatch(Chem.MolFromSmarts('C=C-C=O')) else 0) + (2 if Chem.MolFromSmiles(x).HasSubstructMatch(Chem.MolFromSmarts('C=C-c')) else 0)
        es2 = sorted(es, key=lambda x: -subs(x))
        if subs(es2[0]) == subs(es2[1]): return None
        right = es2[0]
        wr = _dist(es2[1:] + [run1('[C:1][CX3:2]=[O:3]>>[C:1][C:2][OH:3]', s), run1('[CX3:1](=[O:2])[CX4:3][CX4;!H0:4]>>[C:1](=[O:2])[C:3]=[C:4]', s)], right)
        return mq('Which enol of this compound is the most stable?', right, wr[:3], 'Like alkenes, the enol with the more substituted (or conjugated) C=C is more stable; a 1,3-dicarbonyl enol is also stabilized by conjugation and an internal H-bond.', stem=s)
    B.add('c6_enol', n, 'Enols and tautomers', g_enol, 30)

    def g_retro(r):
        kind_ = r.random()
        if kind_ < 0.5:
            s = r.choice(ALD + ['CC(C)=O', 'O=C1CCCCC1']); tgt = E.aldol(s, cond=True)
            if not tgt: return None
            wr = _dist([E.aldol(x, cond=True) and x for x in ALD if x != s] + [run1('[C:1]=[C:2][C:3]=[O:4]>>[C:1][C:2][C:3]=[O:4]', tgt)], s)
            r.shuffle(wr)
            return mq('Which single carbonyl compound gives this product by an aldol condensation?', s, wr[:3], 'Disconnect the C=C (the former α–β bond): the α carbon side and the β carbon side each come from a molecule of the starting carbonyl.', stem=tgt)
        d = r.choice(['CC(C)=O', 'O=C1CCCCC1', 'CC(=O)c1ccccc1', 'CC=O']); e, en = r.choice(NONENOL); tgt = E.aldol(d, e, cond=True)
        if not tgt: return None
        right = '%s + %s' % ({'CC(C)=O': 'acetone', 'O=C1CCCCC1': 'cyclohexanone', 'CC(=O)c1ccccc1': 'acetophenone', 'CC=O': 'acetaldehyde'}[d], en)
        wr = ['%s + %s' % (a, b) for a, b in [('acetone', 'acetaldehyde'), ('ethanal', 'ethanal'), ('propanal', 'acetone'), ('cyclohexanone', 'formaldehyde'), ('acetophenone', 'acetone'), ('benzaldehyde', 'acetaldehyde'), ('cyclohexanone', 'benzaldehyde'), ('acetone', 'benzaldehyde'), ('acetophenone', 'benzaldehyde')]]
        wr = [w for w in wr if w != right and set(w.split(' + ')) != set(right.split(' + '))]
        r.shuffle(wr)
        return tq('Which pair of compounds gives this enone by a crossed aldol condensation?', right, wr[:3], 'Break the C=C: the carbon bonded to the carbonyl came from the enolate (ketone side); the other carbon was the aldehyde carbon.', stem=tgt)
    t = B.add('c6_retro', n, 'Retro-aldol: find the starting materials', g_retro, 30); t['lv'] = 2

    def g_con(r):
        q, a, w, e = r.choice(CONCEPT)
        return mc(q, a, w, e)
    B.add('c6_concept', n, 'Enolate concepts', g_con, len(CONCEPT))

RANK = []
_r = random.Random('o2c6')
for s, e in [(['CC(=O)CC(C)=O', 'CCOC(=O)CC(C)=O', 'CCOC(=O)CC(=O)OCC', 'CC(C)=O'], '9 < 11 < 13 < 19: each added carbonyl or ketone (vs ester) increases acidity.'),
             (['CC=O', 'CC(C)=O', 'CCOC(C)=O', 'CC(=O)N(C)C'], '17 < 19 < 25 < 30: lone-pair donation from OR or NR<sub>2</sub> makes the C=O less withdrawing.'),
             (['CC(=O)CC(C)=O', 'CC(C)=O', 'C#C', 'CC'], '9 < 19 < 25 < 50.'),
             (['CCOC(=O)CC(C)=O', 'CCO', 'CC#N', 'Cc1ccccc1'], '11 < 16 < 25 < 41.')]:
    for _ in range(2): RANK.append(rankm('acid', 'Order from most acidic to least acidic.', s, e, _r))
for s, e in [(['CC(=O)CC(C)=O', 'CC(=O)CCC(C)=O', 'CC(C)=O'], 'Enol content: the 1,3-diketone is mostly enol (conjugation + H-bond); the 1,4-diketone and acetone are almost all keto (acetone least, ~10<sup>−6</sup>).')]:
    RANK.append(rankm('misc', 'Order by percentage of enol at equilibrium, highest first.', s, e, _r))

TAP = [tap('alpha', 'Tap the carbon that LDA deprotonates at −78 °C.', 'CC1CCCCC1=O', [5], 'The less substituted α carbon (CH<sub>2</sub>) reacts fastest: kinetic enolate.', cand=[1, 5]),
       tap('alpha', 'Tap the carbon deprotonated by NaOEt.', 'CCOC(=O)CC(C)=O', [5], 'The CH<sub>2</sub> between the two carbonyls (pK<sub>a</sub> 11).', cand=[1, 5, 7]),
       tap('alpha', 'Tap the most acidic carbon.', 'CC(=O)CC(=O)CC', [3], 'C3 sits between two C=O groups.', cand=[0, 3, 6, 7]),
       tap('alpha', 'Tap the carbon that bonds to the aldehyde carbon in a crossed aldol of this ketone with benzaldehyde (NaOH).', 'CC(=O)c1ccccc1', [0], 'Only the CH<sub>3</sub> has α-Hs.', cand=[0]),
       tap('alpha', 'Tap every carbon whose H atoms exchange for D in NaOD/D<sub>2</sub>O.', 'CCC(=O)C(C)C', [1, 4], 'All α-Hs exchange: the CH<sub>2</sub> and the CH beside the C=O.', cand=[0, 1, 4, 5, 6]),
       tap('alpha', 'Tap the stereocenter that racemizes in aqueous NaOH.', 'CC(C(=O)C)CC(C)O', [1], 'Only the α-stereocenter racemizes; the carbinol carbon is not next to the C=O.', cand=[1, 6]),
       tap('alpha', 'Tap the carbon brominated by Br<sub>2</sub> in acetic acid.', 'CCC(C)=O', [1], 'Acid catalysis forms the more substituted enol: Br goes on the CH<sub>2</sub>.', cand=[1, 3]),
       tap('alpha', 'Tap the carbon that the malonate ion uses to attack an alkyl halide.', 'CCOC(=O)CC(=O)OCC', [5], 'The central CH<sub>2</sub>.', cand=[5])]

def _synth():
    r = random.Random('o2c6s'); out = []
    S = {
        'NaOEtEtBr': ('1. NaOEt; 2. CH<sub>3</sub>CH<sub>2</sub>Br', lambda s: E.alkylate_at(s, E.acidic_site(s), 'CC') if E.acidic_site(s) is not None else None),
        'NaOEtMeI': ('1. NaOEt; 2. CH<sub>3</sub>I', lambda s: E.alkylate_at(s, E.acidic_site(s), 'C') if E.acidic_site(s) is not None else None),
        'NaOEtBn': ('1. NaOEt; 2. C<sub>6</sub>H<sub>5</sub>CH<sub>2</sub>Br', lambda s: E.alkylate_at(s, E.acidic_site(s), 'Cc1ccccc1') if E.acidic_site(s) is not None else None),
        'hydro': ('H<sub>3</sub>O<sup>+</sup>, heat', lambda s: (lambda a: E.decarbox(a) if a else None)(_hyd(s))),
        'LDAMe': ('1. LDA, −78 °C; 2. CH<sub>3</sub>I', lambda s: E.alkylate(s, 'C', 'kinetic')),
        'LDAallyl': ('1. LDA, −78 °C; 2. allyl bromide', lambda s: E.alkylate(s, 'CC=C', 'kinetic')),
        'aldolPh': ('PhCHO, NaOH, heat', lambda s: E.aldol(s, 'O=Cc1ccccc1', cond=True)),
        'selfald': ('NaOH, heat', lambda s: E.aldol(s, cond=True)),
        'MVK': ('MVK, NaOH, heat', lambda s: E.robinson(s)),
        'H2Pd': ('H<sub>2</sub>, Pd/C', lambda s: hydrogenate(s)),
        'NaBH4': ('NaBH<sub>4</sub>', lambda s: apply('NaBH4', s)),
        'I2': ('I<sub>2</sub>, NaOH; H<sub>3</sub>O<sup>+</sup>', lambda s: haloform(s)),
        'Br2H': ('Br<sub>2</sub>, CH<sub>3</sub>COOH', lambda s: halogenate(s)),
    }
    def ap(k, s):
        try: return S[k][1](s)
        except Exception: return None
    paths = [('CCOC(=O)CC(=O)OCC', ['NaOEtEtBr', 'hydro']), ('CCOC(=O)CC(C)=O', ['NaOEtBn', 'hydro']), 
             ('CC1CCCCC1=O', ['LDAMe', 'NaBH4']), ('CC(C)=O', ['aldolPh', 'H2Pd']), ('O=C1CCCCC1', ['MVK', 'H2Pd']), ('CCOC(=O)CC(C)=O', ['NaOEtMeI', 'hydro', 'I2']),
             ('O=C1CCCCC1', ['LDAallyl', 'Br2H'])]
    pool = list(S)
    for start, keys in paths:
        cur = start; path = [M(start)]; steps = []; ok = True
        for k in keys:
            nxt = ap(k, cur)
            if not nxt: ok = False; break
            opts, got = [S[k][0]], [M(nxt)]
            for k2 in r.sample(pool, len(pool)):
                if k2 == k or len(opts) == 4: continue
                g = ap(k2, cur)
                if g and g != nxt and S[k2][0] not in opts: opts.append(S[k2][0]); got.append(M(g))
            if len(opts) < 3: ok = False; break
            steps.append({'ok': [S[k][0]], 'opts': opts, 'got': got}); cur = nxt; path.append(M(nxt))
        if ok: out.append({'path': path, 'steps': steps})
        else: print('synth fail', start, keys)
    return out
def _hyd(s):
    m = Chem.MolFromSmiles(s)
    p = run('[CX3:1](=[O:2])[OX2][CX4]>>[C:1](=[O:2])O', s)
    cur = s
    for _ in range(2):
        n2 = rxn('[CX3:1](=[O:2])[OX2:3][CX4:4]>>([C:1](=[O:2])[OH:3].[C:4])', cur)
        if not n2: break
        cur = sorted(n2[0].split('.'), key=lambda x: -Chem.MolFromSmiles(x).GetNumHeavyAtoms())[0]
    return cur if cur != s else None
SYNTH = _synth()

DRILLS = {'carbons': []}
_d = random.Random('o2c6d')
for s in ALD[:5] + ['CC(C)=O', 'O=C1CCCCC1']:
    p = E.aldol(s, cond=True)
    if p: DRILLS['carbons'].append({'p': 'Aldol condensation (NaOH, heat) of the compound shown. How many carbons does the product have?', 'a': [str(nC(p))], 'e': 'Two molecules combine: %d + %d = %d carbons (only H<sub>2</sub>O is lost).' % (nC(s), nC(s), nC(p)), 'm': [M(s)]})
for s in ESTERS[:4]:
    p = E.claisen(s)
    if p: DRILLS['carbons'].append({'p': 'Claisen condensation (NaOEt, then H<sub>3</sub>O<sup>+</sup>) of this ester. How many carbons does the product have?', 'a': [str(nC(p))], 'e': 'Two esters join and one ethoxide (2 C) leaves: 2 × %d − 2 = %d.' % (nC(s), nC(p)), 'm': [M(s)]})
for Rs in [['CC'], ['C', 'Cc1ccccc1'], ['CCC'], ['CC=C', 'C']]:
    p = malonic(Rs); DRILLS['carbons'].append({'p': 'Diethyl malonate is alkylated with %s, then heated with H<sub>3</sub>O<sup>+</sup>. How many carbons does the product acid have?' % ' and '.join({'C': 'CH<sub>3</sub>I', 'CC': 'ethyl bromide', 'CCC': 'propyl bromide', 'Cc1ccccc1': 'benzyl bromide', 'CC=C': 'allyl bromide'}[x] for x in Rs),
                                                'a': [str(nC(p))], 'e': 'CH<sub>2</sub>COOH keeps 2 C; add the alkyl carbons: %d.' % nC(p), 'm': [M(p)] if False else None})
    DRILLS['carbons'][-1].pop('m')
for s in ['CC(=O)c1ccccc1', 'CCC(C)=O', 'CC(=O)C1CCCCC1']:
    p = haloform(s); DRILLS['carbons'].append({'p': 'Haloform reaction (I<sub>2</sub>, NaOH; then H<sub>3</sub>O<sup>+</sup>). How many carbons does the organic acid have?', 'a': [str(nC(p))], 'e': 'The CH<sub>3</sub> leaves as CHI<sub>3</sub>: %d − 1 = %d.' % (nC(s), nC(p)), 'm': [M(s)]})
p = E.robinson('O=C1CCCCC1'); DRILLS['carbons'].append({'p': 'Robinson annulation of cyclohexanone with methyl vinyl ketone. How many carbons does the product have?', 'a': [str(nC(p))], 'e': '6 + 4 = 10; only water is lost.', 'm': [M('O=C1CCCCC1')]})
