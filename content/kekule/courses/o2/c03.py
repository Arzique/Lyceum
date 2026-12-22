from ox import *
from rx import *
import math, random
from rdkit import Chem

CH = dict(n=3, short='Aromatic Substitution', title='Reactions of Aromatic Compounds', color='#f97316')

MONO = ['Cc1ccccc1', 'COc1ccccc1', 'CC(=O)Nc1ccccc1', 'Brc1ccccc1', 'Clc1ccccc1', 'O=[N+]([O-])c1ccccc1', 'CC(=O)c1ccccc1', 'O=Cc1ccccc1', 'COC(=O)c1ccccc1',
        'N#Cc1ccccc1', 'O=S(=O)(O)c1ccccc1', 'FC(F)(F)c1ccccc1', 'CCc1ccccc1', 'CC(C)(C)c1ccccc1', 'Oc1ccccc1', 'c1ccc(-c2ccccc2)cc1', 'O=C(O)c1ccccc1', 'Fc1ccccc1', 'CN(C)c1ccccc1', 'CC(=O)Oc1ccccc1']
SUBNAME = {'Cc1ccccc1': 'toluene', 'COc1ccccc1': 'anisole', 'CC(=O)Nc1ccccc1': 'acetanilide', 'Brc1ccccc1': 'bromobenzene', 'Clc1ccccc1': 'chlorobenzene',
           'O=[N+]([O-])c1ccccc1': 'nitrobenzene', 'CC(=O)c1ccccc1': 'acetophenone', 'O=Cc1ccccc1': 'benzaldehyde', 'COC(=O)c1ccccc1': 'methyl benzoate', 'N#Cc1ccccc1': 'benzonitrile',
           'O=S(=O)(O)c1ccccc1': 'benzenesulfonic acid', 'FC(F)(F)c1ccccc1': '(trifluoromethyl)benzene', 'CCc1ccccc1': 'ethylbenzene', 'CC(C)(C)c1ccccc1': 'tert-butylbenzene', 'Oc1ccccc1': 'phenol',
           'c1ccc(-c2ccccc2)cc1': 'biphenyl', 'O=C(O)c1ccccc1': 'benzoic acid', 'Fc1ccccc1': 'fluorobenzene', 'CN(C)c1ccccc1': 'N,N-dimethylaniline', 'CC(=O)Oc1ccccc1': 'phenyl acetate', 'Nc1ccccc1': 'aniline', 'c1ccccc1': 'benzene'}
DI = ['Cc1ccc(C)cc1', 'Cc1ccccc1[N+](=O)[O-]', 'Cc1ccc([N+](=O)[O-])cc1', 'COc1ccc(C)cc1', 'CC(=O)Nc1ccc(C)cc1', 'Oc1ccc(Cl)cc1', 'O=[N+]([O-])c1cccc([N+](=O)[O-])c1',
      'Cc1cccc(C)c1', 'COc1cccc(C(C)=O)c1', 'O=C(O)c1ccc(Br)cc1', 'Cc1ccc(Br)cc1', 'COc1ccccc1C', 'CC(=O)Nc1ccccc1Br', 'Cc1ccc(C(=O)O)cc1', 'COc1ccc([N+](=O)[O-])cc1', 'Cc1cccc([N+](=O)[O-])c1',
      'CC(C)(C)c1ccc(C)cc1', 'O=Cc1cccc(Br)c1']
ELEC = ['Br', 'Cl', 'NO2', 'SO3H', 'Ac']

def rank_rate(s):
    m, ring, subs = ring_subs(s)
    return sum((w if k == 'op' and w >= 3 else -4 if k == 'op' else -8 - (2 if 'strongly' in why else 0)) for (_, _, k, w, why) in subs)

def fig_mech():
    s = txt(20, 22, 'Every EAS reaction: (1) the ring attacks E⁺, (2) a base removes H⁺ to restore aromaticity', 'ti', 'start')
    s += mol_at('c1ccccc1', 10, 40, 120, 'benzene')
    s += rarrow(132, 192, 80, 'E⁺', 'slow')
    s += mol_at('[H]C1([N+](=O)[O-])C=CC=C[CH+]1', 196, 34, 132, 'arenium ion (σ complex)')
    s += txt(262, 150, 'cation shared by 3 carbons', 'sm')
    s += rarrow(334, 394, 80, '−H⁺', 'fast')
    s += mol_at('O=[N+]([O-])c1ccccc1', 400, 40, 120, 'substituted product')
    s += txt(330, 186, 'Step 1 breaks aromaticity (rate-determining); step 2 restores it. Addition would not restore it, so substitution wins.', 'sm')
    return svg(660, 198, 'EAS mechanism', s)
def fig_energy():
    p = Plot(70, 36, 470, 170, (0, 10), (0, 10))
    p.axes('reaction progress', 'energy')
    s = p.s + txt(20, 22, 'Energy profile of nitration', 'ti', 'start')
    out = []
    for (a, ya), (b, yb) in zip([(0.3, 5), (2.6, 9.2), (5, 6.5), (6.9, 7.4), (9.4, 2.0)], [(2.6, 9.2), (5, 6.5), (6.9, 7.4), (9.4, 2.0), (9.6, 2.0)]):
        for k in range(21):
            t = k / 20; f = (1 - math.cos(math.pi * t)) / 2; out.append((a + (b - a) * t, ya + (yb - ya) * f))
    s += p.poly(out, '#f97316')
    s += p.label(0.3, 4.2, 'ArH + E⁺', 'sm', 'start') + p.label(2.6, 9.6, 'TS1 (highest)', 'sm') + p.label(5, 5.6, 'arenium ion') + p.label(6.9, 8.0, 'TS2', 'sm') + p.label(9.0, 1.2, 'ArE + H⁺', 'sm', 'end')
    return svg(660, 254, 'EAS energy profile', s)
def fig_dir():
    s = txt(20, 22, 'Why an OCH₃ group directs ortho/para and an NO₂ group directs meta', 'ti', 'start')
    s += mol_at('COC1=CC=[C+]C([H])(Br)C1', 20, 34, 150) if False else ''
    s += mol_at('C[O+]=C1C=CC(Br)C=C1', 18, 38, 150, 'anisole, para: O carries the +')
    s += mol_at('O=[N+]([O-])C1=CC=[C+]C(Br)C1', 240, 38, 150, 'nitrobenzene, meta attack')
    s += mol_at('O=[N+]([O-])[C+]1C=CC(Br)C=C1', 462, 38, 150, 'nitrobenzene, para: + next to N⁺')
    s += txt(330, 172, 'Donors stabilize the arenium ion when the + lands on the carbon bearing them (ortho/para attack).', 'sm')
    s += txt(330, 190, 'Acceptors destabilize exactly those carbons, so meta attack, which avoids them, is the least bad.', 'sm')
    return svg(660, 202, 'Directing effects through arenium ion resonance', s)
def fig_fc():
    return scheme([('c1ccccc1', 'benzene'), ['CH₃CH₂CH₂Cl', 'AlCl₃'], ('CC(C)c1ccccc1', 'isopropylbenzene (major)')], 'Friedel–Crafts alkylation: the carbocation rearranges', w=640, mw=140) + \
           scheme([('c1ccccc1', 'benzene'), ['CH₃CH₂COCl, AlCl₃', 'then Zn(Hg), HCl'], ('CCCc1ccccc1', 'propylbenzene')], None, w=640, mw=140, label='Acylation then reduction')
def fig_side():
    return gallery([('CCc1ccccc1', 'ethylbenzene'), ('O=C(O)c1ccccc1', 'KMnO₄, heat → benzoic acid'), ('CC(Br)c1ccccc1', 'NBS, hν → benzylic bromide'),
                    ('O=[N+]([O-])c1ccccc1', 'nitrobenzene'), ('Nc1ccccc1', 'Fe, HCl → aniline'), ('CCC(=O)c1ccccc1', 'aryl ketone → Zn(Hg), HCl → alkylbenzene')], 3, 660, 'Reactions at the side chain', mw=140)
def fig_snar():
    return scheme([('O=[N+]([O-])c1ccc(Cl)c([N+](=O)[O-])c1', 'aryl chloride with o/p NO₂'), ['NaOCH₃'], ('COC1([Cl])C=CC(=[N+]([O-])[O-])C=C1[N+](=O)[O-]', 'Meisenheimer complex'), ['−Cl⁻'], ('COc1ccc([N+](=O)[O-])cc1[N+](=O)[O-]', 'substitution product')],
                  'Nucleophilic aromatic substitution: addition, then elimination', w=660, mw=140)

def lesson():
    return md('''
Aromatic rings are nucleophiles, but weak ones: their π electrons are tied up in the aromatic sextet. They react with strong electrophiles, and instead of adding (which would cost the aromatic stabilization) they **substitute**: an electrophile replaces a ring hydrogen. This chapter covers the five classic electrophilic aromatic substitution (EAS) reactions, how substituents already on the ring control the rate and position of the next one, the planning of multistep syntheses on benzene, side-chain reactions, and nucleophilic aromatic substitution.

## 1. The general mechanism

Every EAS reaction has the same two steps. The ring's π electrons attack the electrophile, forming a carbocation called the **arenium ion** (or σ complex); this slow step breaks aromaticity. Then a weak base removes the proton from the sp<sup>3</sup> carbon, and the electrons return to the ring, restoring aromaticity.
''') + fig(fig_mech(), 'The arenium ion is resonance-stabilized: the + charge sits on the two carbons ortho and the carbon para to the new sp³ carbon.') + fig(fig_energy(), 'Step 1 has the highest barrier, so anything that stabilizes the arenium ion speeds up the whole reaction.') + md('''
## 2. The five standard reactions

Each reaction is a recipe for making a strong electrophile:
''') + table(['Reaction', 'Reagents', 'Electrophile', 'Notes'], [
        ['Halogenation', 'Br_{2}, FeBr_{3} (or Cl_{2}, AlCl_{3})', 'Br–Br–FeBr_{3} complex (Br^{+} equivalent)', 'the Lewis acid polarizes X_{2}'],
        ['Nitration', 'HNO_{3}, H_{2}SO_{4}', 'nitronium ion NO_{2}^{+}', 'NO_{2} can be reduced to NH_{2} later'],
        ['Sulfonation', 'SO_{3}, H_{2}SO_{4} (fuming)', 'HSO_{3}^{+}', 'reversible: dilute acid and heat remove it (a blocking group)'],
        ['Friedel–Crafts alkylation', 'RCl, AlCl_{3}', 'carbocation R^{+}', 'rearranges; polyalkylation; fails on deactivated rings'],
        ['Friedel–Crafts acylation', 'RCOCl, AlCl_{3}', 'acylium ion RC≡O^{+}', 'no rearrangement; stops after one; fails on deactivated rings']]) + md('''
Friedel–Crafts **alkylation** has three problems. The carbocation can **rearrange**: 1-chloropropane gives mainly isopropylbenzene, because the primary cation (or its AlCl<sub>4</sub><sup>−</sup> complex) shifts a hydride to become secondary. The product, an alkylbenzene, is *more* reactive than benzene, so **polyalkylation** occurs. And it fails on rings bearing meta directors or amino groups. **Acylation** avoids the first two: the acylium ion is resonance-stabilized and does not rearrange, and the acyl group deactivates the ring so the reaction stops after one. To put a straight-chain alkyl group on a ring, acylate first and then reduce the ketone with Zn(Hg)/HCl (Clemmensen) or H<sub>2</sub>NNH<sub>2</sub>/KOH (Wolff–Kishner).
''') + fig(fig_fc(), 'Direct alkylation with a 1° halide rearranges. Acylation followed by reduction gives the unrearranged chain.') + md('''
## 3. Substituent effects: rate and orientation

A group already on the ring changes both how fast the ring reacts and where the next electrophile goes. Two electronic effects combine:

- **Resonance donation**: a lone pair on the atom attached to the ring (–OH, –OR, –NH<sub>2</sub>, –NHCOR, halogens) can push into the ring.
- **Inductive and resonance withdrawal**: an atom attached to the ring that is electronegative or part of a polar multiple bond (C=O, C≡N, NO<sub>2</sub>, SO<sub>3</sub>H) pulls density out.

Donors stabilize the arenium ion when the + charge lands on the carbon bearing them, which happens only for **ortho** and **para** attack. They are **activators** and **ortho/para directors**. Withdrawing groups make every position worse but are worst for ortho and para attack (where the + lands right next to them), so **meta** attack wins by default: **deactivators**, **meta directors**. Halogens are the exception that tests understanding: their inductive pull deactivates the ring, but their lone pairs still stabilize ortho/para attack. They are **deactivating ortho/para directors**.
''') + fig(fig_dir(), 'Key resonance contributors of the arenium ions. An o/p director can carry the + charge itself; a meta director must never be next to it.') + table(['Group', 'Rate effect', 'Directs'], [
        ['–NH_{2}, –NR_{2}, –OH, –O^{−}', 'strongly activating', 'o, p'], ['–OR, –NHCOR, –OCOR', 'moderately activating', 'o, p'],
        ['–R, –Ar, –CH=CH_{2}', 'weakly activating', 'o, p'], ['–F, –Cl, –Br, –I', 'weakly deactivating', 'o, p'],
        ['–CHO, –COR, –COOR, –COOH', 'moderately deactivating', 'm'], ['–C≡N, –SO_{3}H, –CF_{3}, –NO_{2}, –NR_{3}^{+}', 'strongly deactivating', 'm']]) + md('''
For an ortho/para director, the para product usually dominates because ortho attack is crowded, especially for bulky groups (tert-butylbenzene gives almost only para). Statistically there are two ortho positions, so small groups such as –CH<sub>3</sub> still give substantial ortho product; on exams, draw para as the major product and remember that ortho forms too.

**Two substituents.** If they reinforce each other, the answer is clear. If they conflict, the **stronger activator wins** (–OH, –NR<sub>2</sub> > –OR, –NHCOR > alkyl > halogen > meta directors). The position between two groups that are meta to each other is too hindered and is rarely substituted.

## 4. Planning syntheses on benzene

Order matters because each group directs the next. To make m-bromonitrobenzene, nitrate first (NO<sub>2</sub> directs meta), then brominate; brominating first would give o- and p-bromonitrobenzene. To make p-bromonitrobenzene, brominate first. Useful tricks:

- **Change a director**: NO<sub>2</sub> (meta) → NH<sub>2</sub> (o/p) with Fe/HCl or H<sub>2</sub>/Pd; an acyl group (meta) → alkyl (o/p) with Zn(Hg)/HCl; an alkyl group (o/p) → COOH (meta) with hot KMnO<sub>4</sub>.
- **Tame an amine**: aniline is too reactive (it gives tribromoaniline with Br<sub>2</sub>, is oxidized by HNO<sub>3</sub>, and kills Friedel–Crafts catalysts). Acetylate it to acetanilide, do the substitution (para), then hydrolyze the amide.
- **Blocking group**: install SO<sub>3</sub>H at the para position, substitute ortho, then remove SO<sub>3</sub>H with dilute acid and heat.
- **Friedel–Crafts last**: no Friedel–Crafts reaction on a ring that already has a meta director.

## 5. Reactions at the side chain

The benzylic position (the carbon attached to the ring) is special: benzylic radicals, cations and anions are resonance-stabilized by the ring.
''') + fig(fig_side(), 'Hot KMnO₄ oxidizes any alkyl group with at least one benzylic H to COOH (tert-butyl is untouched). NBS brominates the benzylic position.') + md('''
- **Oxidation**: KMnO<sub>4</sub> or Na<sub>2</sub>Cr<sub>2</sub>O<sub>7</sub>, heat: ArCH<sub>2</sub>R → ArCOOH. The whole chain is cut off at the benzylic carbon. A benzylic carbon with no H (tert-butyl) does not react.
- **Benzylic bromination**: NBS with light or peroxide gives ArCHBrR through the benzylic radical; the bromide then does S<sub>N</sub>1 or S<sub>N</sub>2 easily.
- **Reductions**: aryl ketone → alkyl (Clemmensen or Wolff–Kishner; also H<sub>2</sub>/Pd for aryl ketones); nitro → amino (Fe or Sn, HCl; or H<sub>2</sub>, Pd). Benzene itself is hydrogenated only under forcing conditions (high pressure, Rh or Pt).

## 6. Nucleophilic aromatic substitution

Aryl halides do not do S<sub>N</sub>1 or S<sub>N</sub>2. Two other paths exist:

- **Addition–elimination (S<sub>N</sub>Ar)**: when strong electron-withdrawing groups (NO<sub>2</sub>) sit **ortho or para** to the leaving group, a nucleophile adds to the carbon bearing the halide, giving a resonance-stabilized anion (the **Meisenheimer complex**) whose charge spreads onto the nitro groups; then halide leaves. More nitro groups, faster reaction. Fluoride is the best leaving group here (the slow step is addition, which F's electronegativity speeds up).
- **Elimination–addition (benzyne)**: with a very strong base such as NaNH<sub>2</sub>, an unactivated aryl halide loses HX to form **benzyne**, a ring with a strained triple bond; the nucleophile then adds to either end. With a substituted ring this gives two products (the nucleophile can end up on the carbon that held the halide or the one next to it).
''') + fig(fig_snar(), 'S_{N}Ar: the negative charge of the Meisenheimer complex is shared with the ortho and para nitro groups.') + ex('Predict the major product', 'Anisole + Br<sub>2</sub>, FeBr<sub>3</sub>.',
         '–OCH_{3} is an activating ortho/para director; para is less hindered, so the major product is **4-bromoanisole** (with some 2-bromoanisole). The reaction is faster than with benzene.') + ex('Two substituents in conflict', 'Where does 4-methylanisole (CH<sub>3</sub>O at C1, CH<sub>3</sub> at C4) undergo nitration?',
         'The OCH_{3} is the stronger activator; its para position is taken, so it directs **ortho to OCH_{3}** (C2). The methyl would prefer C3 (ortho to itself), but it loses. Product: 4-methyl-2-nitroanisole.') + ex('Plan a synthesis', 'Make 3-bromobenzoic acid from toluene.',
         'COOH is a meta director, CH_{3} is ortho/para. So oxidize first: KMnO_{4}, heat gives benzoic acid; then Br_{2}, FeBr_{3} puts Br meta. Brominating first would place Br ortho/para to the methyl and give 4-bromobenzoic acid instead.') + ex('Friedel–Crafts trap', 'Benzene + 1-chloro-2-methylpropane and AlCl<sub>3</sub>. Product?',
         'The 1° carbocation (or its complex) undergoes a 1,2-hydride shift to the 3° tert-butyl cation: **tert-butylbenzene**, not isobutylbenzene. To get isobutylbenzene, acylate with 2-methylpropanoyl chloride and reduce.') + ex('S<sub>N</sub>Ar', 'Which reacts faster with NaOCH<sub>3</sub>: 1-chloro-4-nitrobenzene or 1-chloro-3-nitrobenzene?',
         'The **para** isomer: the negative charge of its Meisenheimer complex can move onto the NO_{2} oxygens. A meta nitro group cannot accept the charge by resonance, so it helps only inductively.') + md('''
## 7. Common mistakes

- Drawing addition products (losing aromaticity) instead of substitution products.
- Calling halogens meta directors because they deactivate. They are deactivating **ortho/para** directors.
- Doing Friedel–Crafts on nitrobenzene, benzaldehyde, aniline or any ring with a meta director.
- Forgetting the rearrangement in Friedel–Crafts alkylation with 1° halides.
- Getting the order wrong in a synthesis: always ask which group should be on the ring when the next one goes in.
- Oxidizing tert-butylbenzene with KMnO<sub>4</sub> (no benzylic H, no reaction).

## 8. Check yourself

- Why is the arenium ion formation the rate-determining step?
- Rank toward nitration: benzene, phenol, nitrobenzene, chlorobenzene.
- How would you make p-nitroaniline from benzene without oxidizing the amine?
- Why does 2,4-dinitrochlorobenzene react with NaOH at room temperature while chlorobenzene needs 350 °C?

## Summary

EAS = attack by the ring on E<sup>+</sup> (slow, through the arenium ion), then loss of H<sup>+</sup>. Halogenation, nitration, sulfonation and Friedel–Crafts alkylation/acylation each generate a strong electrophile. Donors activate and direct ortho/para; acceptors deactivate and direct meta; halogens deactivate but direct ortho/para. The strongest activator controls a polysubstituted ring. Plan syntheses by the order of directing effects, use side-chain oxidation and reductions to switch directors, and use S<sub>N</sub>Ar or benzyne chemistry to put nucleophiles on a ring.
''')

CARDS = [('Arenium ion (σ complex)', 'Resonance-stabilized carbocation formed when the ring attacks E⁺; its formation is rate-determining.'),
         ('Nitration', 'HNO₃, H₂SO₄ → NO₂⁺ (nitronium ion).'), ('Halogenation of benzene', 'Br₂ with FeBr₃ (or Cl₂ with AlCl₃); the Lewis acid polarizes X₂.'),
         ('Sulfonation', 'SO₃, H₂SO₄; reversible, so SO₃H can be a temporary blocking group.'),
         ('Friedel–Crafts alkylation', 'RCl, AlCl₃; carbocations rearrange, polyalkylation occurs, fails on deactivated rings.'),
         ('Friedel–Crafts acylation', 'RCOCl, AlCl₃ → aryl ketone via the acylium ion; no rearrangement, stops after one.'),
         ('Clemmensen reduction', 'Zn(Hg), HCl: aryl ketone C=O → CH₂.'), ('Wolff–Kishner reduction', 'H₂NNH₂, KOH, heat: C=O → CH₂ under basic conditions.'),
         ('Activating ortho/para directors', '–NH₂, –OH, –OR, –NHCOR, alkyl, aryl.'), ('Deactivating meta directors', '–NO₂, –CN, –SO₃H, –CF₃, –CHO, –COR, –COOH, –COOR, –NR₃⁺.'),
         ('Halogens in EAS', 'Weakly deactivating (induction) but ortho/para directing (lone-pair resonance).'),
         ('Two substituents disagree', 'The stronger activator controls where the electrophile goes.'),
         ('Side-chain oxidation', 'KMnO₄ or H₂CrO₄, heat: any alkyl with a benzylic H → COOH.'),
         ('Nitro reduction', 'Fe or Sn with HCl (or H₂, Pd): ArNO₂ → ArNH₂, turning a meta director into an o/p director.'),
         ('S_NAr', 'Addition–elimination at an aryl halide with NO₂ ortho/para; goes through a Meisenheimer complex.'),
         ('Benzyne', 'Formed from ArX and NaNH₂; the nucleophile adds to either end of the strained triple bond.'),
         ('Acetanilide trick', 'Protect aniline as its amide to moderate it, do EAS (para), then hydrolyze back.')]

SEQ = [  # target, (right sequence), wrong sequences, explanation
    ('Brc1cccc([N+](=O)[O-])c1', '1. HNO<sub>3</sub>, H<sub>2</sub>SO<sub>4</sub>; 2. Br<sub>2</sub>, FeBr<sub>3</sub>', ['1. Br<sub>2</sub>, FeBr<sub>3</sub>; 2. HNO<sub>3</sub>, H<sub>2</sub>SO<sub>4</sub>', '1. HNO<sub>3</sub>, H<sub>2</sub>SO<sub>4</sub>; 2. Fe, HCl; 3. Br<sub>2</sub>, FeBr<sub>3</sub>', '1. Br<sub>2</sub>; 2. NBS, hν'], 'NO<sub>2</sub> is a meta director, so it must be on the ring first.'),
    ('Brc1ccc([N+](=O)[O-])cc1', '1. Br<sub>2</sub>, FeBr<sub>3</sub>; 2. HNO<sub>3</sub>, H<sub>2</sub>SO<sub>4</sub>; separate the para isomer', ['1. HNO<sub>3</sub>, H<sub>2</sub>SO<sub>4</sub>; 2. Br<sub>2</sub>, FeBr<sub>3</sub>', '1. HNO<sub>3</sub>, H<sub>2</sub>SO<sub>4</sub>; 2. NBS, hν', '1. Br<sub>2</sub>, FeBr<sub>3</sub>; 2. Fe, HCl'], 'Br is an ortho/para director; brominate first and nitration goes para (and ortho).'),
    ('O=C(O)c1cccc(Br)c1', '1. KMnO<sub>4</sub>, heat; 2. Br<sub>2</sub>, FeBr<sub>3</sub> (from toluene)', ['1. Br<sub>2</sub>, FeBr<sub>3</sub>; 2. KMnO<sub>4</sub>, heat (from toluene)', '1. NBS, hν; 2. KMnO<sub>4</sub>, heat (from toluene)', '1. Br<sub>2</sub>, FeBr<sub>3</sub>; 2. CH<sub>3</sub>Cl, AlCl<sub>3</sub> (from benzene)'], 'Oxidize first: COOH directs meta.'),
    ('O=C(O)c1ccc(Br)cc1', '1. Br<sub>2</sub>, FeBr<sub>3</sub>; 2. KMnO<sub>4</sub>, heat (from toluene)', ['1. KMnO<sub>4</sub>, heat; 2. Br<sub>2</sub>, FeBr<sub>3</sub> (from toluene)', '1. NBS, hν; 2. KMnO<sub>4</sub> (from toluene)', '1. CH<sub>3</sub>COCl, AlCl<sub>3</sub>; 2. Br<sub>2</sub>, FeBr<sub>3</sub> (from benzene)'], 'Brominate while the methyl (o/p director) is still there, then oxidize.'),
    ('CCCc1ccccc1', '1. CH<sub>3</sub>CH<sub>2</sub>COCl, AlCl<sub>3</sub>; 2. Zn(Hg), HCl', ['CH<sub>3</sub>CH<sub>2</sub>CH<sub>2</sub>Cl, AlCl<sub>3</sub>', '1. CH<sub>3</sub>CH<sub>2</sub>CH<sub>2</sub>Cl, AlCl<sub>3</sub>; 2. H<sub>2</sub>, Pd', '1. CH<sub>3</sub>CH<sub>2</sub>COCl, AlCl<sub>3</sub>; 2. NaBH<sub>4</sub>'], 'Direct alkylation with a 1° chloride rearranges to isopropylbenzene. Acylate (no rearrangement), then reduce C=O to CH<sub>2</sub>.'),
    ('Nc1ccc(Br)cc1', '1. HNO<sub>3</sub>, H<sub>2</sub>SO<sub>4</sub>; 2. Fe, HCl; 3. (CH<sub>3</sub>CO)<sub>2</sub>O; 4. Br<sub>2</sub>, FeBr<sub>3</sub>; 5. H<sub>3</sub>O<sup>+</sup>, heat', ['1. HNO<sub>3</sub>, H<sub>2</sub>SO<sub>4</sub>; 2. Br<sub>2</sub>, FeBr<sub>3</sub>; 3. Fe, HCl', '1. HNO<sub>3</sub>, H<sub>2</sub>SO<sub>4</sub>; 2. Fe, HCl; 3. Br<sub>2</sub> (excess)', '1. Br<sub>2</sub>, FeBr<sub>3</sub>; 2. NH<sub>3</sub>, heat'], 'Br must go para to N, so N must be an o/p director (NH<sub>2</sub>) when Br is added; protect it as the amide to stop tribromination. (Brominating first, then nitrating and reducing, also works.)'),
    ('Cc1ccc([N+](=O)[O-])cc1', 'HNO<sub>3</sub>, H<sub>2</sub>SO<sub>4</sub> on toluene; separate para from ortho', ['CH<sub>3</sub>Cl, AlCl<sub>3</sub> on nitrobenzene', 'HNO<sub>3</sub>, H<sub>2</sub>SO<sub>4</sub> on benzene, then CH<sub>3</sub>Cl, AlCl<sub>3</sub>', 'KMnO<sub>4</sub> on toluene, then HNO<sub>3</sub>, H<sub>2</sub>SO<sub>4</sub>'], 'Friedel–Crafts fails on nitrobenzene, so the methyl must come first.'),
    ('CC(=O)c1cccc([N+](=O)[O-])c1', '1. CH<sub>3</sub>COCl, AlCl<sub>3</sub>; 2. HNO<sub>3</sub>, H<sub>2</sub>SO<sub>4</sub>', ['1. HNO<sub>3</sub>, H<sub>2</sub>SO<sub>4</sub>; 2. CH<sub>3</sub>COCl, AlCl<sub>3</sub>', '1. CH<sub>3</sub>Cl, AlCl<sub>3</sub>; 2. HNO<sub>3</sub>, H<sub>2</sub>SO<sub>4</sub>; 3. KMnO<sub>4</sub>', '1. HNO<sub>3</sub>, H<sub>2</sub>SO<sub>4</sub>; 2. Fe, HCl; 3. CH<sub>3</sub>COCl'], 'Both groups are meta to each other and both are meta directors, but Friedel–Crafts cannot be done on nitrobenzene: acylate first.'),
    ('CC(C)(C)c1ccccc1Br', '1. (CH<sub>3</sub>)<sub>3</sub>CCl, AlCl<sub>3</sub>; 2. SO<sub>3</sub>, H<sub>2</sub>SO<sub>4</sub>; 3. Br<sub>2</sub>, FeBr<sub>3</sub>; 4. dilute H<sub>2</sub>SO<sub>4</sub>, heat', ['1. (CH<sub>3</sub>)<sub>3</sub>CCl, AlCl<sub>3</sub>; 2. Br<sub>2</sub>, FeBr<sub>3</sub>', '1. Br<sub>2</sub>, FeBr<sub>3</sub>; 2. (CH<sub>3</sub>)<sub>3</sub>CCl, AlCl<sub>3</sub>', '1. (CH<sub>3</sub>)<sub>3</sub>CCl, AlCl<sub>3</sub>; 2. NBS, hν'], 'tert-Butyl strongly favors para. Block para with SO<sub>3</sub>H, brominate ortho, then remove the blocking group.'),
    ('Oc1ccc(C)cc1', 'not by EAS: 1. HNO<sub>3</sub>/H<sub>2</sub>SO<sub>4</sub> on toluene; 2. Fe, HCl; 3. NaNO<sub>2</sub>, HCl; 4. H<sub>2</sub>O, heat', ['1. Br<sub>2</sub>, FeBr<sub>3</sub>; 2. NaOH, 25 °C (from toluene)', '1. KMnO<sub>4</sub>; 2. H<sub>2</sub>O (from toluene)', '1. NBS, hν; 2. NaOH (from toluene)'], 'There is no direct "hydroxylation" EAS. Go through the nitro compound, the amine and the diazonium salt (Chapter 7). Aryl bromides do not react with NaOH at 25 °C, and NBS/NaOH gives benzyl alcohol.')]

NAS = [('O=[N+]([O-])c1ccc(Cl)c([N+](=O)[O-])c1', 'NaOH, H<sub>2</sub>O, 25 °C', 'O=[N+]([O-])c1ccc(O)c([N+](=O)[O-])c1', ['O=[N+]([O-])c1ccc(Cl)c([N+](=O)[O-])c1O', 'Nc1ccc(Cl)c(N)c1', 'O=[N+]([O-])c1ccc(Cl)cc1'], 'S<sub>N</sub>Ar: two nitro groups ortho and para to Cl stabilize the Meisenheimer complex; OH replaces Cl.'),
       ('O=[N+]([O-])c1ccc(F)cc1', 'NaOCH<sub>3</sub>, CH<sub>3</sub>OH', 'COc1ccc([N+](=O)[O-])cc1', ['COc1ccc(F)cc1', 'COc1cc([N+](=O)[O-])ccc1F', 'O=[N+]([O-])c1ccccc1'], 'S<sub>N</sub>Ar at the C–F carbon (para-NO<sub>2</sub> stabilizes the anion). F is the best leaving group in S<sub>N</sub>Ar.'),
       ('O=[N+]([O-])c1ccc(Cl)c([N+](=O)[O-])c1', 'CH<sub>3</sub>NH<sub>2</sub>', 'CNc1ccc([N+](=O)[O-])cc1[N+](=O)[O-]', ['CNc1cc([N+](=O)[O-])ccc1Cl', 'CN(C)c1ccccc1', 'Clc1ccc(N)cc1N'], 'The amine adds at the carbon bearing Cl; nitro groups are untouched.'),
       ('Clc1ccccc1', 'NaNH<sub>2</sub>, NH<sub>3</sub>(l)', 'Nc1ccccc1', ['Clc1ccc(N)cc1', 'NC1=CC=CCC1', 'Nc1ccccc1Cl'], 'Benzyne mechanism: NH<sub>2</sub><sup>−</sup> removes the H ortho to Cl, Cl<sup>−</sup> leaves, and NH<sub>2</sub><sup>−</sup> adds to the triple bond: aniline.'),
       ('Cc1ccc(Cl)cc1', 'NaNH<sub>2</sub>, NH<sub>3</sub>(l)', 'Cc1ccc(N)cc1.Cc1cccc(N)c1', ['Cc1ccc(N)cc1', 'Cc1ccc(Cl)c(N)c1', 'NCc1ccc(Cl)cc1'], 'The benzyne can be attacked at either end of its triple bond, so the NH<sub>2</sub> lands para (on the old C–Cl carbon) and meta: a mixture.'),
       ('Clc1ccc([N+](=O)[O-])cc1', 'NaSCH<sub>2</sub>CH<sub>3</sub>', 'CCSc1ccc([N+](=O)[O-])cc1', ['CCSc1ccc(Cl)cc1', 'CCSc1cc([N+](=O)[O-])ccc1Cl', 'O=[N+]([O-])c1ccccc1'], 'S<sub>N</sub>Ar: thiolate replaces Cl activated by the para nitro group.'),
       ('Fc1c(F)c(F)c(F)c(F)c1F', 'NaOCH<sub>3</sub> (1 equiv)', 'COc1c(F)c(F)c(F)c(F)c1F', ['COc1ccccc1', 'Fc1c(F)c(F)c(OC)c(F)c1', 'CC1(F)C(F)=C(F)C(F)=C(F)C1F'], 'Five electronegative F atoms activate the ring for S<sub>N</sub>Ar; one F is replaced.'),
       ('Brc1ccc(Br)cc1', 'NaOH, H<sub>2</sub>O, 25 °C', '@no reaction (no activating group)', ['@4-bromophenol', '@hydroquinone', '@phenol'], 'Without electron-withdrawing groups ortho or para, aryl halides do not undergo S<sub>N</sub>Ar under mild conditions.')]

CONCEPT = [
    ('Which step of electrophilic aromatic substitution is rate-determining?', 'attack of the ring on the electrophile to form the arenium ion', ['loss of H<sup>+</sup> from the arenium ion', 'formation of the Lewis acid–base complex', 'diffusion of the products'], 'It breaks aromaticity and has the highest barrier; deprotonation restores aromaticity quickly.'),
    ('Why does the arenium ion lose H<sup>+</sup> rather than add Br<sup>−</sup>?', 'Losing H<sup>+</sup> restores the aromatic ring', ['Br<sup>−</sup> is a strong base', 'The arenium ion is not a cation', 'Addition products are aromatic'], 'Substitution gives back about 150 kJ/mol of aromatic stabilization that addition would forfeit.'),
    ('Why are halogens ortho/para directors even though they deactivate the ring?', 'Their lone pairs stabilize the arenium ion for o/p attack, while induction slows all positions', ['They are electron donors by induction', 'They are too large to allow meta attack', 'They form σ complexes with FeBr<sub>3</sub>'], 'Induction (−I) dominates the rate; resonance (+R) still decides the orientation.'),
    ('Why does Friedel–Crafts alkylation often give polyalkylated products?', 'The alkylated product is more reactive than the starting arene', ['Alkyl groups are meta directors', 'AlCl<sub>3</sub> is consumed', 'Carbocations rearrange'], 'Alkyl groups activate the ring; acylation avoids this because the acyl group deactivates it.'),
    ('Which electrophile is formed from HNO<sub>3</sub> and H<sub>2</sub>SO<sub>4</sub>?', 'NO<sub>2</sub><sup>+</sup>', ['NO<sub>3</sub><sup>−</sup>', 'NO<sup>+</sup>', 'HNO<sub>2</sub>'], 'H<sub>2</sub>SO<sub>4</sub> protonates HNO<sub>3</sub>, which loses water to give the nitronium ion.'),
    ('Why does Friedel–Crafts acylation not rearrange?', 'The acylium ion is resonance-stabilized (RC≡O<sup>+</sup>)', ['It is a radical reaction', 'There is no cation involved', 'AlCl<sub>3</sub> blocks rearrangement'], 'The positive charge is delocalized onto O; there is no more stable cation to shift to.'),
    ('Aniline cannot be used in Friedel–Crafts reactions because', 'the NH<sub>2</sub> lone pair complexes AlCl<sub>3</sub>, making a strongly deactivating group', ['it is too unreactive', 'it is not aromatic', 'it forms benzyne'], 'ArNH<sub>2</sub>–AlCl<sub>3</sub> carries a positive N next to the ring, like NR<sub>3</sub><sup>+</sup>.'),
    ('Sulfonation is useful as a "blocking" step because', 'it is reversible: SO<sub>3</sub>H can be removed with dilute acid and heat', ['SO<sub>3</sub>H is an ortho director', 'it activates the ring', 'it can be reduced to SH'], 'Install it at para, substitute ortho, then remove it.'),
    ('In nucleophilic aromatic substitution (addition–elimination), a nitro group helps most when it is', 'ortho or para to the leaving group', ['meta to the leaving group', 'on a different ring', 'anywhere; position does not matter'], 'Only o/p nitro groups can take the negative charge of the Meisenheimer complex by resonance.'),
    ('Which aryl halide reacts fastest with NaOCH<sub>3</sub> by S<sub>N</sub>Ar?', '1-fluoro-2,4-dinitrobenzene', ['1-iodo-2,4-dinitrobenzene', 'fluorobenzene', '1-fluoro-3-nitrobenzene'], 'The rate-determining step is addition; F makes that carbon most electrophilic, and two o/p nitro groups stabilize the intermediate (Sanger’s reagent).'),
    ('tert-Butylbenzene + KMnO<sub>4</sub>, heat gives', 'no reaction', ['benzoic acid', '2-phenyl-2-propanol', 'phenol'], 'Side-chain oxidation needs at least one benzylic C–H.'),
    ('Which reagent converts acetophenone into ethylbenzene?', 'Zn(Hg), HCl (Clemmensen) or H<sub>2</sub>NNH<sub>2</sub>, KOH', ['NaBH<sub>4</sub>', 'KMnO<sub>4</sub>', 'LiAlH<sub>4</sub>'], 'These reduce an aryl ketone C=O all the way to CH<sub>2</sub>; NaBH<sub>4</sub> and LiAlH<sub>4</sub> stop at the alcohol.'),
]

def bank(B, n):
    def g_dir(r):
        s = r.choice(MONO)
        m, ring, subs = ring_subs(s)
        _, _, k, w, why = subs[0]
        act = 'activating' if (k == 'op' and w >= 3) else 'deactivating'
        right = '%s, %s' % (act, 'ortho/para' if k == 'op' else 'meta')
        opts = ['activating, ortho/para', 'deactivating, ortho/para', 'deactivating, meta', 'activating, meta']
        return tq('How does the substituent on %s affect electrophilic aromatic substitution?' % SUBNAME.get(s, 'this ring'), right, [o for o in opts if o != right],
                  'The group is %s. Donors (lone pair or alkyl on the ring atom) activate and direct o/p; groups with a polar multiple bond or + charge on the ring atom deactivate and direct meta; halogens deactivate but direct o/p.' % why, stem=s)
    B.add('c3_dir', n, 'Activating or deactivating, o/p or meta', g_dir, 20)
    def g_prod(r):
        s = r.choice(MONO + ['c1ccccc1']); E = r.choice(ELEC)
        p = eas(s, E)
        if not p: return None
        if s == 'Oc1ccccc1' and E in ('Ac',): return None
        allp = [x for x in eas_all(s, E) if x != p]
        m, ring, subs = ring_subs(s) if s != 'c1ccccc1' else (None, None, [])
        k = subs[0][2] if subs else 'op'
        if k == 'op': wr = [x for x in allp if 'meta' in rel_of(s, x)] + [hydrogenate_ring_fake(p)]
        else: wr = allp
        wr = [w for w in dict.fromkeys(wr) if w and w != p]
        if s == 'c1ccccc1':
            wr = [eas(s, e2) for e2 in ELEC if e2 != E]
        if len(wr) < 3:
            extra = [eas(s, e2) for e2 in ELEC if e2 != E]
            wr += [x for x in extra if x]
        e = ('Benzene: one product.' if s == 'c1ccccc1' else 'The %s group is %s, so the %s product is major%s.' % (SUBNAME.get(s, 'existing'), subs[0][4], 'para' if k == 'op' else 'meta', ' (ortho also forms; para is less hindered)' if k == 'op' else ''))
        return mq('What is the major product of %s with %s?' % (SUBNAME.get(s, 'this compound'), EAS_E[E][1]), p, wr[:3], e, stem=s)
    t = B.add('c3_prod', n, 'Predict the EAS product', g_prod, 70); t['rush'] = True
    def g_two(r):
        s = r.choice(DI); E = r.choice(['Br', 'NO2', 'Cl', 'Ac'])
        p = eas(s, E)
        if not p: return None
        wr = [x for x in eas_all(s, E) if x != p]
        if len(wr) < 3: return None
        m, ring, subs = ring_subs(s)
        best = max(subs, key=lambda x: (x[3] if x[2] == 'op' else 0))
        e = 'Rank the groups: %s. The stronger activator controls the position; positions between two groups are too hindered.' % '; '.join(x[4] for x in subs)
        return mq('What is the major monosubstitution product with %s?' % EAS_E[E][1], p, wr[:3], e, stem=s)
    B.add('c3_two', n, 'Two substituents: where does E go?', g_two, 40, lv=2)
    def g_rate(r):
        xs = r.sample(MONO + ['c1ccccc1'], 4)
        sc = [(rank_rate(x) if x != 'c1ccccc1' else 0, x) for x in xs]
        sc.sort(reverse=True)
        if len({v for v, _ in sc}) < 4: return None
        most = r.random() < 0.6
        order = sc if most else sc[::-1]
        return mq('Which compound reacts %s with Br<sub>2</sub>/FeBr<sub>3</sub>?' % ('fastest' if most else 'slowest'), order[0][1], [x for _, x in order[1:]],
                  'Order of rate: ' + ' > '.join(SUBNAME.get(x, x) for _, x in sc) + '. Strong donors (O, N lone pairs) > alkyl > H > halogen > meta directors.')
    B.add('c3_rate', n, 'Which ring reacts fastest?', g_rate, 40)
    def g_reag(r):
        s = r.choice(MONO + ['c1ccccc1']); E = r.choice(ELEC + ['Me'])
        p = eas(s, E)
        if not p: return None
        wr = [EAS_E[x][1] for x in ['Br', 'Cl', 'NO2', 'SO3H', 'Ac', 'Me'] if x != E]
        r.shuffle(wr)
        return tq('Which reagents accomplish this conversion?', EAS_E[E][1], wr[:3], 'The new group is introduced by %s.' % EAS_E[E][1], stem=[s, p], ml=['start', 'product'])
    B.add('c3_reag', n, 'Choose the EAS reagents', g_reag, 50)
    def g_fc(r):
        pool = [('CCCCl', 'CC(C)c1ccccc1', ['CCCc1ccccc1', 'CCC(C)c1ccccc1', 'CC(C)(C)c1ccccc1'], '1-chloropropane'),
                ('CCCCCl', 'CCC(C)c1ccccc1', ['CCCCc1ccccc1', 'CC(C)(C)c1ccccc1', 'CC(C)Cc1ccccc1'], '1-chlorobutane'),
                ('CC(C)CCl', 'CC(C)(C)c1ccccc1', ['CC(C)Cc1ccccc1', 'CCC(C)c1ccccc1', 'CCCCc1ccccc1'], '1-chloro-2-methylpropane'),
                ('CC(C)(C)CCl', 'CCC(C)(C)c1ccccc1', ['CC(C)(C)Cc1ccccc1', 'CC(C)C(C)c1ccccc1', 'CC(C)(C)c1ccccc1'], '1-chloro-2,2-dimethylpropane'),
                ('CCC(=O)Cl', 'CCC(=O)c1ccccc1', ['CC(C)c1ccccc1', 'CC(C=O)c1ccccc1', 'CCCc1ccccc1'], 'propanoyl chloride'),
                ('CC(C)CC(=O)Cl', 'CC(C)CC(=O)c1ccccc1', ['CC(C)(C)CC(=O)c1ccccc1', 'CC(C)Cc1ccccc1', 'CCC(C)(C)C(=O)c1ccccc1'], '3-methylbutanoyl chloride'),
                ('C=CC', 'CC(C)c1ccccc1', ['CCCc1ccccc1', 'C=CCc1ccccc1', 'CC=Cc1ccccc1'], 'propene (with HF or H<sub>3</sub>PO<sub>4</sub>)'),
                ('CC(C)(C)O', 'CC(C)(C)c1ccccc1', ['CC(C)(C)Oc1ccccc1', 'CC(C)Cc1ccccc1', 'Oc1ccccc1'], 'tert-butanol (with H<sub>2</sub>SO<sub>4</sub>)'),
                ('ClCc1ccccc1', 'c1ccc(Cc2ccccc2)cc1', ['ClCc1ccc(Cl)cc1', 'Clc1ccccc1', 'c1ccc(-c2ccccc2)cc1'], 'benzyl chloride'),
                ('ClC1CCCCC1', 'c1ccc(C2CCCCC2)cc1', ['Clc1ccc(C2CCCCC2)cc1', 'C1=CCCCC1', 'CC1CCCC1c1ccccc1'], 'chlorocyclohexane')]
        rg, p, wr, name = r.choice(pool)
        e = 'Acylium ions do not rearrange, so the chain is attached unchanged.' if 'C(=O)' in rg else 'The carbocation (or its AlCl<sub>4</sub><sup>−</sup> complex) rearranges by hydride or methyl shift to the most stable cation before attacking the ring.' if 'Cl' in rg and rg not in ('ClCc1ccccc1', 'ClC1CCCCC1') else 'Any route to a carbocation works: protonated alkenes and alcohols, or stabilized benzylic and secondary cations.'
        return mq('Benzene reacts with %s and AlCl<sub>3</sub> (or the acid shown). What is the major product?' % name, p, wr, e, stem=rg)
    t = B.add('c3_fc', n, 'Friedel–Crafts reactions and rearrangements', g_fc, 10); t['rush'] = True
    def g_seq(r):
        tgt, right, wr, e = r.choice(SEQ)
        return tq('Which sequence makes this compound from benzene (or from the starting material named)?', right, wr, e, stem=tgt)
    B.add('c3_seq', n, 'Order of steps in aromatic synthesis', g_seq, len(SEQ), lv=2)
    def g_side(r):
        pool = ['CCc1ccccc1', 'Cc1ccc(Br)cc1', 'CC(C)c1ccccc1', 'CCCc1ccc([N+](=O)[O-])cc1', 'Cc1ccccc1C', 'CC(=O)c1ccccc1', 'CCC(=O)c1ccc(Cl)cc1', 'O=[N+]([O-])c1ccc(C)cc1', 'Cc1cccc([N+](=O)[O-])c1', 'CC(C)(C)c1ccc(C)cc1', 'CCc1ccc(OC)cc1']
        s = r.choice(pool); k = r.choice(['KMnO4', 'NBS', 'Clem', 'FeHCl'])
        p = apply(k, s)
        if not p: return None
        wr = [apply(k2, s) for k2 in ['KMnO4', 'NBS', 'Clem', 'FeHCl'] if k2 != k] + [eas(s, 'Br')]
        wr = [w for w in dict.fromkeys(wr) if w and w != p]
        if len(wr) < 3:
            wr += [x for x in eas_all(s, 'Br')[:3] if x != p]
        e = {'KMnO4': 'Hot KMnO<sub>4</sub> oxidizes every benzylic carbon that has an H to COOH, cutting off the rest of the chain.',
             'NBS': 'NBS/light brominates the benzylic C–H (the most stable radical), not the ring.',
             'Clem': 'Clemmensen reduction removes the aryl ketone oxygen: C=O → CH<sub>2</sub>.',
             'FeHCl': 'Fe/HCl reduces ArNO<sub>2</sub> to ArNH<sub>2</sub>; other groups are untouched.'}[k]
        return mq('What is the product with %s?' % REAG[k][0], p, wr[:3], e, stem=s)
    t = B.add('c3_side', n, 'Side-chain reactions', g_side, 30); t['rush'] = True
    def g_nas(r):
        s, rg, p, wr, e = r.choice(NAS)
        return mq('What is the product of this aryl halide with %s?' % rg, p, wr, e, stem=s)
    B.add('c3_nas', n, 'Nucleophilic aromatic substitution and benzyne', g_nas, len(NAS))
    def g_con(r):
        q, a, w, e = r.choice(CONCEPT)
        return mc(q, a, w, e)
    B.add('c3_concept', n, 'EAS concepts', g_con, len(CONCEPT))

def rel_of(s, p):
    """'ortho'/'meta'/'para' relation of the new group in p to the first substituent of s"""
    m0, ring0, subs0 = ring_subs(s)
    m, ring, subs = ring_subs(p)
    from rdkit.Chem import rdmolops
    dm = rdmolops.GetDistanceMatrix(m)
    ats = [x[0] for x in subs]
    if len(ats) < 2: return ''
    d = int(dm[ats[0]][ats[1]])
    return {1: 'ortho', 2: 'meta', 3: 'para'}.get(d, '')
def hydrogenate_ring_fake(p): return None

RANK = []
_r = random.Random('o2c3')
SETS = [['Oc1ccccc1', 'Cc1ccccc1', 'c1ccccc1', 'Clc1ccccc1'], ['Nc1ccccc1', 'COc1ccccc1', 'Brc1ccccc1', 'O=[N+]([O-])c1ccccc1'], ['CC(=O)Nc1ccccc1', 'Cc1ccccc1', 'CC(=O)c1ccccc1', 'O=[N+]([O-])c1ccccc1'],
        ['COc1ccccc1', 'c1ccccc1', 'Fc1ccccc1', 'N#Cc1ccccc1'], ['Cc1ccc(C)cc1', 'Cc1ccccc1', 'c1ccccc1', 'O=Cc1ccccc1'], ['CN(C)c1ccccc1', 'CC(=O)Oc1ccccc1', 'Clc1ccccc1', 'O=S(=O)(O)c1ccccc1'],
        ['Oc1ccccc1', 'CCc1ccccc1', 'COC(=O)c1ccccc1', 'O=[N+]([O-])c1cccc([N+](=O)[O-])c1']]
for s in SETS:
    RANK.append(rankm('eas', 'Order these by rate of electrophilic aromatic substitution, fastest first.', s, 'Strong donors (–NR<sub>2</sub>, –OH) > moderate (–OR, –NHCOR) > alkyl > H > halogen > carbonyl > NO<sub>2</sub>, SO<sub>3</sub>H, CN.', _r))
for s in [['O=[N+]([O-])c1ccc(F)cc1[N+](=O)[O-]', 'O=[N+]([O-])c1ccc(Cl)cc1[N+](=O)[O-]', 'O=[N+]([O-])c1ccc(Cl)cc1', 'Clc1ccccc1']]:
    RANK.append(rankm('eas', 'Order these by rate of S<sub>N</sub>Ar with NaOCH<sub>3</sub>, fastest first.', s, 'More o/p nitro groups and F as the leaving group speed the addition step.', _r))

def _taps():
    out = []
    for s in ['Cc1ccccc1', 'COc1ccccc1', 'O=[N+]([O-])c1ccccc1', 'CC(=O)c1ccccc1', 'Brc1ccccc1', 'Cc1ccc(C)cc1', 'COc1ccc(C)cc1', 'Cc1ccccc1[N+](=O)[O-]', 'CC(=O)Nc1ccc(C)cc1',
              'O=C(O)c1ccc(Br)cc1', 'N#Cc1ccccc1', 'Oc1ccc(Cl)cc1', 'O=[N+]([O-])c1cccc([N+](=O)[O-])c1', 'CC(C)(C)c1ccccc1', 'COc1cccc(C(C)=O)c1']:
        m, ring, subs, sc = eas_sites(s)
        best = sc[0][0]
        ans = [p for v, p in sc if v >= best - 0.6]
        cand = [p for v, p in sc]
        kinds = '; '.join(x[4] for x in subs)
        out.append(tap('eas', 'Tap every ring position where an electrophile mainly attacks (ignore the minor products).', s, ans,
                       'Directing effects: %s. %s' % (kinds, 'Ortho and para both count for an o/p director; para is usually the larger share.' if len(subs) == 1 and subs[0][2] == 'op' else 'The stronger activator decides; crowded positions between groups are avoided.'), cand=cand))
    return out
TAP = _taps()

def _synth():
    from rx import REAG
    paths = [('c1ccccc1', ['EAS_NO2', 'EAS_Br', 'FeHCl']), ('c1ccccc1', ['EAS_Br', 'EAS_NO2', 'FeHCl']), ('Cc1ccccc1', ['KMnO4', 'EAS_NO2']), ('Cc1ccccc1', ['EAS_Br', 'KMnO4']),
             ('c1ccccc1', ['EAS_Prop', 'Clem', 'EAS_Br']), ('c1ccccc1', ['EAS_Ac', 'EAS_Br', 'Clem']), ('c1ccccc1', ['EAS_Me', 'EAS_NO2', 'KMnO4']), ('CCc1ccccc1', ['NBS', 'NaOEt']),
             ('c1ccccc1', ['EAS_Ac', 'EAS_NO2', 'FeHCl']), ('c1ccccc1', ['EAS_Et', 'NBS'])]
    pool = ['EAS_Br', 'EAS_Cl', 'EAS_NO2', 'EAS_SO3H', 'EAS_Ac', 'EAS_Me', 'KMnO4', 'NBS', 'Clem', 'FeHCl', 'EAS_Prop', 'NaOEt', 'EAS_Et']
    r = random.Random('o2c3synth'); out = []
    for start, keys in paths:
        cur = start; path = [M(start)]; steps = []; ok = True
        for k in keys:
            nxt = apply(k, cur)
            if not nxt: ok = False; break
            opts, got = [REAG[k][0]], [M(nxt)]
            cand = pool[:]; r.shuffle(cand)
            for k2 in cand:
                if k2 == k or len(opts) == 4: continue
                g = apply(k2, cur)
                if g and g != nxt and REAG[k2][0] not in opts: opts.append(REAG[k2][0]); got.append(M(g))
            if len(opts) < 3: ok = False; break
            steps.append({'ok': [REAG[k][0]], 'opts': opts, 'got': got}); cur = nxt; path.append(M(nxt))
        if ok: out.append({'path': path, 'steps': steps})
    return out
SYNTH = _synth()
