"""Reference sheet, side panel, rank/tap kinds and drill decks for Organic Chemistry II."""
from common import table, inline

def T(head, rows): return table(head, rows)

PKA = T(['Compound (acidic H)', 'pK_{a}', 'Conjugate base'], [
    ['HCl, {{H2SO4}}', '−7, −3', 'Cl^{−}, {{HSO4^-}}'], ['{{H3O^+}}', '−1.7', '{{H2O}}'], ['RCOOH (carboxylic acid)', '4–5', 'carboxylate'],
    ['ArNH_{3}^{+} (anilinium)', '4.6', 'aniline'], ['pyridinium', '5.2', 'pyridine'], ['β-diketone (between two C=O)', '9', 'stabilized enolate'],
    ['{{NH4^+}}, R_{3}NH^{+}', '9–11', 'amine'], ['phenol', '10', 'phenoxide'], ['β-keto ester / malonic ester', '11–13', 'enolate'],
    ['{{H2O}}', '15.7', 'hydroxide'], ['alcohol', '16–18', 'alkoxide'], ['cyclopentadiene', '16', 'aromatic anion'],
    ['ketone α-H', '19–20', 'enolate'], ['ester α-H', '25', 'enolate'], ['terminal alkyne', '25', 'acetylide'],
    ['{{NH3}}, LDA parent (iPr_{2}NH)', '36–38', 'amide'], ['alkene C–H', '44', 'vinyl anion'], ['alkane C–H', '50', 'alkyl anion']])

EAS = T(['Group on the ring', 'Effect', 'Directs'], [
    ['–NH_{2}, –NHR, –NR_{2}, –OH, –O^{−}', 'strongly activating', 'ortho, para'],
    ['–OR, –NHCOR (amide N)', 'moderately activating', 'ortho, para'],
    ['–R (alkyl), –Ar, –CH=CH_{2}', 'weakly activating', 'ortho, para'],
    ['–F, –Cl, –Br, –I', 'weakly deactivating', 'ortho, para'],
    ['–CHO, –COR, –COOR, –COOH, –CONH_{2}', 'moderately deactivating', 'meta'],
    ['–SO_{3}H, –CN, –CF_{3}, –NO_{2}, –NR_{3}^{+}', 'strongly deactivating', 'meta']])

EASRX = T(['Reaction', 'Reagents', 'Electrophile'], [
    ['Halogenation', 'Br_{2}, FeBr_{3} (or Cl_{2}, AlCl_{3})', 'Br^{+} (Br–Br–FeBr_{3})'],
    ['Nitration', '{{HNO3}}, {{H2SO4}}', '{{NO2^+}} (nitronium)'],
    ['Sulfonation', 'SO_{3}, {{H2SO4}} (fuming); reversible with dilute acid, heat', 'SO_{3}H^{+}'],
    ['Friedel–Crafts alkylation', 'RCl, AlCl_{3}', 'carbocation (can rearrange)'],
    ['Friedel–Crafts acylation', 'RCOCl, AlCl_{3}', 'acylium ion RC≡O^{+} (no rearrangement)'],
    ['Side-chain oxidation', 'KMnO_{4} or {{H2CrO4}}, heat (benzylic C–H needed)', 'gives ArCOOH'],
    ['Benzylic bromination', 'NBS, hν or ROOR', 'benzylic radical'],
    ['Nitro → amine', 'Fe or Sn, HCl; or H_{2}, Pd', 'ArNH_{2}'],
    ['C=O → CH_{2}', 'Zn(Hg), HCl (Clemmensen) or {{N2H4}}, KOH, heat (Wolff–Kishner)', '']])

CARBONYL = T(['Reagent', 'With aldehyde or ketone gives'], [
    ['NaBH_{4} or LiAlH_{4}; then H_{3}O^{+}', '1° alcohol (from aldehyde), 2° alcohol (from ketone)'],
    ['RMgBr or RLi; then H_{3}O^{+}', 'alcohol with a new C–C bond (2° from aldehyde, 3° from ketone; 1° from formaldehyde)'],
    ['HCN / NaCN', 'cyanohydrin'], ['2 ROH, H^{+} (or HOCH_{2}CH_{2}OH)', 'acetal (protecting group; removed with H_{3}O^{+})'],
    ['RNH_{2}, mild acid', 'imine (C=N–R)'], ['R_{2}NH, mild acid', 'enamine'],
    ['Ph_{3}P=CHR (Wittig)', 'alkene, C=O replaced by C=CHR'], ['{{H2O}}', 'hydrate (gem-diol), favored for formaldehyde and electron-poor C=O'],
    ['RNH_{2}, then NaBH_{3}CN', 'amine (reductive amination)'], ['Tollens (Ag^{+}, NH_{3}) or {{H2CrO4}}', 'aldehyde → carboxylic acid (ketones do not react)']])

ACYL = T(['Derivative', 'Leaving group', 'Reactivity'], [
    ['acid chloride RCOCl', 'Cl^{−}', 'most reactive'], ['anhydride (RCO)_{2}O', 'RCOO^{−}', ''],
    ['thioester RCOSR′', 'RS^{−}', ''], ['ester RCOOR′, acid RCOOH', 'R′O^{−}, HO^{−}', ''],
    ['amide RCONR′_{2}', 'R′_{2}N^{−}', 'least reactive (carboxylate is lower still)']]) + T(['Reagent', 'Ester gives', 'Acid chloride gives'], [
    ['LiAlH_{4}; H_{3}O^{+}', '1° alcohol (+ R′OH)', '1° alcohol'], ['DIBAL-H, −78 °C', 'aldehyde', ''], ['LiAlH(Ot-Bu)_{3}', '', 'aldehyde'],
    ['2 RMgBr; H_{3}O^{+}', '3° alcohol (two R added)', '3° alcohol'], ['R_{2}CuLi (Gilman)', 'no reaction', 'ketone'],
    ['NaOH, {{H2O}}; H_{3}O^{+}', 'carboxylic acid (saponification)', 'carboxylic acid'], ['R′NH_{2}', 'amide (slow)', 'amide (fast)']])

ENOL = T(['Reaction', 'Conditions', 'Product'], [
    ['Aldol addition / condensation', 'NaOH or NaOEt; heat to dehydrate', 'β-hydroxy carbonyl → α,β-unsaturated carbonyl'],
    ['Claisen condensation', 'NaOR (matches the ester), then H_{3}O^{+}', 'β-keto ester'],
    ['Dieckmann', 'diester, NaOR', 'cyclic β-keto ester (5- or 6-ring)'],
    ['Michael addition', 'stabilized enolate + α,β-unsaturated C=O', '1,5-dicarbonyl (1,4-addition)'],
    ['Robinson annulation', 'Michael, then intramolecular aldol', 'cyclohexenone'],
    ['Malonic ester synthesis', '1. NaOEt; 2. RX; 3. H_{3}O^{+}, heat', 'RCH_{2}COOH'],
    ['Acetoacetic ester synthesis', '1. NaOEt; 2. RX; 3. H_{3}O^{+}, heat', 'RCH_{2}COCH_{3}'],
    ['Direct alkylation', 'LDA, −78 °C (kinetic enolate), then RX', 'alkylation at the less substituted α-C'],
    ['α-Halogenation', 'Br_{2}, H^{+} (once) or X_{2}, NaOH (all α-H; methyl ketone → haloform)', 'α-halo carbonyl / RCOO^{−} + CHX_{3}']])

AMINE = T(['Reaction', 'Reagents', 'Product'], [
    ['Reductive amination', 'aldehyde/ketone + amine, NaBH_{3}CN', 'amine with one new C–N'],
    ['Gabriel synthesis', 'potassium phthalimide, RX; then {{N2H4}}', '1° amine RNH_{2}'],
    ['Nitrile or amide reduction', 'LiAlH_{4}; H_{2}O', 'RCH_{2}NH_{2}; RCH_{2}NR′_{2}'],
    ['Hofmann elimination', '1. excess CH_{3}I; 2. Ag_{2}O, {{H2O}}, heat', 'less substituted alkene'],
    ['Diazotization', 'NaNO_{2}, HCl, 0 °C', 'ArN_{2}^{+}'],
    ['Sandmeyer', 'ArN_{2}^{+} + CuCl, CuBr, CuCN', 'ArCl, ArBr, ArCN'],
    ['Other diazonium swaps', 'KI; HBF_{4}, heat; H_{2}O, heat; H_{3}PO_{2}', 'ArI; ArF; ArOH; ArH'],
    ['Amide formation', 'RCOCl, pyridine', 'amide']])

SPEC = T(['Feature', 'Typical value'], [
    ['Aromatic H (^{1}H NMR)', 'δ 6.5–8.0'], ['Aldehyde H', 'δ 9–10'], ['Carboxylic acid O–H', 'δ 10–12 (broad)'],
    ['H on C next to C=O', 'δ 2.0–2.5'], ['Benzylic H', 'δ 2.2–2.5'], ['C=O stretch (IR)', 'ketone 1715, aldehyde 1725 (+ 2720, 2820), ester 1735, acid chloride 1800, amide 1650, conjugated −20 to −30 cm^{−1}'],
    ['Aromatic C=C (IR)', '1600 and 1500 cm^{−1}'], ['N–H stretch', '3300–3500 (1° two bands, 2° one band)'],
    ['C≡N', '2250 cm^{−1}'], ['UV-Vis λ_{max}', 'ethene 171 nm, butadiene 217 nm, hexatriene 258 nm; +~30 nm per extra C=C']])

REF = {
    'sub': 'pK<sub>a</sub> values, directing effects, aromatic, carbonyl, acyl, enolate and amine reactions, and spectroscopy values used across the course.',
    'cards': [
        {'t': 'pK<sub>a</sub> values to know', 'h': PKA},
        {'t': 'Substituent effects in aromatic substitution', 'h': EAS},
        {'t': 'Aromatic reactions', 'h': EASRX, 'w': 2},
        {'t': 'Aldehydes and ketones', 'h': CARBONYL, 'w': 2},
        {'t': 'Carboxylic acid derivatives', 'h': ACYL, 'w': 2},
        {'t': 'Enols and enolates', 'h': ENOL, 'w': 2},
        {'t': 'Amines and diazonium salts', 'h': AMINE, 'w': 2},
        {'t': 'Spectroscopy values', 'h': SPEC},
    ]}
REF['side'] = [['pK<sub>a</sub> table', PKA], ['Directing effects', EAS], ['Aromatic reactions', EASRX], ['Carbonyl reagents', CARBONYL],
               ['Acyl derivatives', ACYL], ['Enolates', ENOL], ['Amines', AMINE], ['Spectroscopy', SPEC]]
REF['sideSub'] = 'Formula weights for any formula, plus pKₐ, reagent and spectroscopy tables'

RANK_KINDS = [('eas', 'Aromatic reactivity'), ('acid', 'Acidity'), ('base', 'Basicity'), ('acyl', 'Carbonyl reactivity'),
              ('conj', 'Conjugation and stability'), ('misc', 'Other')]
TAP_KINDS = [('eas', 'Where the electrophile goes'), ('alpha', 'Most acidic H'), ('elec', 'Electrophilic carbon'),
             ('basic', 'Most basic atom'), ('arom', 'Lone pair in the aromatic ring')]
ORDER = ['pi', 'carbons']
DECKS = {
    'pi': {'title': 'Count the π electrons', 'color': '#e879f9', 'mode': 'num', 'tol': 1e-9,
           'desc': 'Type the number of π electrons in the ring system, then decide: aromatic or not.', 'ph': 'a whole number',
           'help': 'Count 2 for each ring C=C or C=N, 2 for a lone pair that sits in a p orbital of the ring (pyrrole N, furan O, a carbanion), 0 for a carbocation.'},
    'carbons': {'title': 'Carbon count', 'color': '#fbbf24', 'mode': 'num', 'tol': 1e-9,
                'desc': 'How many carbons does the product have? Quick bookkeeping for C–C bond-forming reactions.', 'ph': 'a whole number',
                'help': 'Grignard, Wittig, aldol, Claisen, acetylide and enolate alkylations add carbons; ozonolysis and haloform remove them.'},
}
