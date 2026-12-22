from ox import *
from rx import *
import random
from rdkit import Chem

CH = dict(n=8, short='Biomolecules', title='Carbohydrates, Amino Acids, Peptides and Lipids', color='#c084fc')

# ---------- data ----------
SUGARS = [('OC[C@H]1OC(O)[C@H](O)[C@@H](O)[C@@H]1O', 'glucose (pyranose)'), ('OC[C@H]1O[C@](O)(CO)[C@@H](O)[C@@H]1O', 'fructose (furanose)'),
          ('OC[C@H]1OC(O)[C@H](O)[C@@H](O)[C@H]1O', 'galactose (pyranose)'), ('OC[C@H]1OC(O)[C@H](O)[C@H]1O', 'ribose (furanose)')]
AA = [('C(C(=O)O)N', 'glycine', 'Gly', 'G', 'nonpolar', 6.0), ('C[C@@H](C(=O)O)N', 'alanine', 'Ala', 'A', 'nonpolar', 6.0),
      ('CC(C)C[C@@H](C(=O)O)N', 'leucine', 'Leu', 'L', 'nonpolar', 6.0), ('OC[C@@H](C(=O)O)N', 'serine', 'Ser', 'S', 'polar', 5.7),
      ('OC(=O)C[C@@H](C(=O)O)N', 'aspartic acid', 'Asp', 'D', 'acidic', 2.8), ('OC(=O)CC[C@@H](C(=O)O)N', 'glutamic acid', 'Glu', 'E', 'acidic', 3.2),
      ('NCCCC[C@@H](C(=O)O)N', 'lysine', 'Lys', 'K', 'basic', 9.7), ('N=C(N)NCCC[C@@H](C(=O)O)N', 'arginine', 'Arg', 'R', 'basic', 10.8),
      ('c1ccc(C[C@@H](C(=O)O)N)cc1', 'phenylalanine', 'Phe', 'F', 'nonpolar', 5.5), ('SC[C@@H](C(=O)O)N', 'cysteine', 'Cys', 'C', 'polar', 5.1),
      ('Oc1ccc(C[C@@H](C(=O)O)N)cc1', 'tyrosine', 'Tyr', 'Y', 'polar', 5.7), ('C[C@H](O)[C@@H](C(=O)O)N', 'threonine', 'Thr', 'T', 'polar', 5.6),
      ('CC(C)[C@@H](C(=O)O)N', 'valine', 'Val', 'V', 'nonpolar', 6.0), ('NC(=O)C[C@@H](C(=O)O)N', 'asparagine', 'Asn', 'N', 'polar', 5.4),
      ('OC(=O)[C@@H]1CCCN1', 'proline', 'Pro', 'P', 'nonpolar', 6.3), ('c1cc2ccccc2[nH]1', 'indole ring of tryptophan', 'Trp', 'W', 'nonpolar', 5.9)]
# (SMILES, name, cis/trans double bonds, melting point in °C)
FATS = [('CCCCCCCCCCCC(=O)O', 'lauric acid (12:0)', 0, 44),
        ('CCCCCCCCCCCCCC(=O)O', 'myristic acid (14:0)', 0, 54),
        ('CCCCCCCCCCCCCCCC(=O)O', 'palmitic acid (16:0)', 0, 63),
        ('CCCCCCCCCCCCCCCCCC(=O)O', 'stearic acid (18:0)', 0, 69),
        ('CCCCCCCCCCCCCCCCCCCC(=O)O', 'arachidic acid (20:0)', 0, 76),
        ('CCCCCCCC/C=C/CCCCCCCC(=O)O', 'elaidic acid (18:1 trans-9)', 1, 45),
        ('CCCCCCCC/C=C\\CCCCCCCCCCCC(=O)O', 'erucic acid (22:1 cis-13)', 1, 34),
        ('CCCCCC/C=C\\CCCCCCCC(=O)O', 'palmitoleic acid (16:1 cis-9)', 1, 0),
        ('CCCCCCCC/C=C\\CCCCCCCC(=O)O', 'oleic acid (18:1 cis-9)', 1, 13),
        ('CCCCC/C=C\\C/C=C\\CCCCCCCC(=O)O', 'linoleic acid (18:2 cis)', 2, -5),
        ('CC/C=C\\C/C=C\\C/C=C\\CCCCCCCC(=O)O', 'linolenic acid (18:3 cis)', 3, -11),
        ('CCCCC/C=C\\C/C=C\\C/C=C\\C/C=C\\CCCC(=O)O', 'arachidonic acid (20:4 cis)', 4, -49)]

# ---------- figures ----------
def fig_fischer():
    s = txt(20, 22, 'D-Glucose: Fischer projection, Haworth and chair', 'ti', 'start')
    # Fischer projection drawn by hand
    x0, y0 = 90, 50
    s += "<line class='b2' x1='%d' y1='%d' x2='%d' y2='%d'/>" % (x0, y0 + 14, x0, y0 + 174)
    s += txt(x0, y0 + 8, 'CHO', 'sm')
    rows = [('H', 'OH'), ('HO', 'H'), ('H', 'OH'), ('H', 'OH')]
    for i, (l, rr) in enumerate(rows):
        y = y0 + 34 + i * 34
        s += "<line class='b2' x1='%d' y1='%d' x2='%d' y2='%d'/>" % (x0 - 26, y, x0 + 26, y)
        s += txt(x0 - 36, y + 5, l, 'sm') + txt(x0 + 38, y + 5, rr, 'sm')
    s += txt(x0, y0 + 190, 'CH₂OH', 'sm')
    s += txt(x0, y0 + 226, 'Fischer: C5 OH on the right = D', 'sm')
    s += mol_at('OC[C@H]1OC(O)[C@H](O)[C@@H](O)[C@@H]1O', 230, 56, 190, 'β-D-glucopyranose (Haworth-style)')
    s += mol_at('OC[C@H]1O[C@@H](O)[C@H](O)[C@@H](O)[C@@H]1O', 440, 56, 190, 'α anomer: OH down at C1')
    s += txt(445, 232, 'The C5 OH attacks the C1 aldehyde, giving a hemiacetal', 'sm')
    s += txt(445, 250, 'with a new stereocenter: the anomeric carbon.', 'sm')
    return svg(660, 292, 'Glucose representations', s)
def fig_muta():
    return scheme([('OC[C@H]1O[C@@H](O)[C@H](O)[C@@H](O)[C@@H]1O', 'α (36%)'), ['', '', 'eq'], ('OC[C@H](O)[C@@H](O)[C@H](O)[C@@H](O)C=O', 'open chain (<0.1%)'), ['', '', 'eq'], ('OC[C@H]1OC(O)[C@H](O)[C@@H](O)[C@@H]1O', 'β (64%)')],
                  'Mutarotation: the ring opens and closes through the free aldehyde', w=660, mw=170)
def fig_aa():
    s = txt(20, 22, 'An amino acid at three pH values (alanine, pI 6.0)', 'ti', 'start')
    for i, (smi, lab, cap) in enumerate([('C[C@@H](C(=O)O)[NH3+]', 'pH 1', 'cation: COOH, NH₃⁺'), ('C[C@@H](C(=O)[O-])[NH3+]', 'pH 6 (pI)', 'zwitterion: net charge 0'), ('C[C@@H](C(=O)[O-])N', 'pH 11', 'anion: COO⁻, NH₂')]):
        x = 20 + i * 215
        s += mol_at(smi, x, 40, 190, cap) + txt(x + 95, 36, lab, 'at')
    s += txt(330, 200, 'Below the pI the molecule is positive and moves to the cathode; above it, negative. At the pI it does not move.', 'sm')
    return svg(660, 216, 'Amino acid charge vs pH', s)
def fig_pep():
    return scheme([('C[C@@H](C(=O)O)N', 'alanine'), '+', ('OC[C@@H](C(=O)O)N', 'serine'), ['−H₂O'], ('C[C@@H](N)C(=O)N[C@@H](CO)C(=O)O', 'Ala–Ser (the peptide bond)')],
                  'A peptide bond is an amide: the N-terminal residue is written first', w=660, mw=150)
def fig_lipid():
    return gallery([('CCCCCCCCCCCCCCCC(=O)O', 'palmitic acid, saturated: straight chain, packs well, solid'),
                    ('CCCCCCCC/C=C\\CCCCCCCC(=O)O', 'oleic acid, one cis C=C: a kink, lower melting point'),
                    ('CCCCCCCC/C=C/CCCCCCCC(=O)O', 'elaidic acid, trans: straight again (a trans fat)'),
                    ('CCCCC/C=C\\C/C=C\\CCCCCCCC(=O)O', 'linoleic acid, two cis C=C: very low melting point')],
                   2, 660, 'Fatty acids: why cis double bonds lower the melting point', mw=250)
def fig_tri():
    return scheme([('CCCC(=O)OCC(OC(=O)CCC)COC(=O)CCC', 'triglyceride (short chains shown)'), ['NaOH, H₂O', 'saponification'], ('CCCCCCCCCCCCCCCC(=O)[O-]', 'soap (carboxylate)'), '+', ('OCC(O)CO', 'glycerol')],
                  'Fats are triesters of glycerol; base hydrolysis gives soap', w=660, mw=160)

def lesson():
    return md('''
The reactions of the last seven chapters are the same ones that run in living systems. Carbohydrates are polyhydroxy aldehydes forming cyclic hemiacetals and acetals; proteins are polyamides; fats are triesters; nucleic acids are phosphate esters. This chapter applies familiar mechanisms to those four families.

## 1. Carbohydrates: structure and naming

A **monosaccharide** is a polyhydroxy aldehyde (**aldose**) or ketone (**ketose**), named by its carbon count: triose, tetrose, pentose, hexose. Glucose is an aldohexose; fructose is a ketohexose. **D** or **L** refers to the stereocenter farthest from the carbonyl: in a Fischer projection, OH on the right is D (almost all natural sugars). An aldohexose has four stereocenters, so there are 2<sup>4</sup> = 16 stereoisomers, eight of them D.

Two sugars that differ at only one stereocenter are **epimers** (glucose and galactose are C4 epimers; glucose and mannose are C2 epimers). Mirror images are **enantiomers** (D- and L-glucose).
''') + fig(fig_fischer(), 'In the Fischer projection, horizontal bonds point toward you. In the cyclic form, the C5 OH adds to the C1 carbonyl, making a hemiacetal; the new OH at C1 can be up (β) or down (α).') + md('''
## 2. Cyclic forms, anomers and mutarotation

The intramolecular hemiacetal is six-membered (**pyranose**) or five-membered (**furanose**). C1, the **anomeric carbon**, is the only carbon with two oxygens; its OH is **α** when it is trans to the CH<sub>2</sub>OH (down in a standard Haworth drawing of a D-sugar) and **β** when cis (up). In the chair form of β-D-glucose every large group is equatorial, which is why glucose is the most common sugar in nature.

Pure α-D-glucose dissolved in water slowly changes its optical rotation from +112° to +52.7°, the equilibrium value: **mutarotation**. The ring opens to the free aldehyde and closes again, so the two anomers equilibrate (64% β, 36% α, almost no open form).
''') + fig(fig_muta(), 'Mutarotation runs through the tiny amount of open-chain aldehyde. Any reaction that consumes the aldehyde pulls the equilibrium along with it.') + md('''
## 3. Reactions of sugars

- **Oxidation**: Tollens, Fehling or Benedict reagent oxidizes the aldehyde, so the sugar is a **reducing sugar** (any sugar with a free anomeric OH qualifies, including ketoses, which isomerize to aldoses in base). Br<sub>2</sub>/H<sub>2</sub>O gives the aldonic acid; dilute HNO<sub>3</sub> oxidizes both ends to the aldaric acid.
- **Reduction**: NaBH<sub>4</sub> gives the **alditol** (glucose → sorbitol).
- **Glycoside formation**: with ROH and acid, the hemiacetal becomes an **acetal** (a glycoside). Glycosides have no free anomeric OH, so they are **not** reducing sugars and do not mutarotate, until acid hydrolysis opens them.
- **Esterification and etherification**: acetic anhydride acetylates every OH; CH<sub>3</sub>I with Ag<sub>2</sub>O methylates them (a classic way to find ring size).
- **Chain lengthening and shortening**: the Kiliani–Fischer synthesis (HCN, then hydrolysis and reduction) adds one carbon; the Wohl degradation removes one.

**Disaccharides** are glycosides of one sugar with the OH of another: maltose (α-1,4), cellobiose (β-1,4), lactose (galactose β-1,4 glucose), sucrose (glucose α-1,2 fructose, joined anomeric to anomeric, so it is **not** reducing). **Polysaccharides**: starch and glycogen are α-1,4 (digestible, helical), cellulose is β-1,4 (flat ribbons, hydrogen bonded, indigestible to humans).

## 4. Amino acids

The 20 standard amino acids share H<sub>2</sub>N–CHR–COOH. All but glycine are chiral and almost all natural ones are **L** (S by Cahn–Ingold–Prelog, except cysteine, where the sulfur changes the priorities). The side chain R decides the class: nonpolar, polar, acidic (Asp, Glu) or basic (Lys, Arg, His).

Because they have both an acid and a base, amino acids exist as **zwitterions**, which is why they are high-melting, water-soluble solids rather than oily amines.
''') + fig(fig_aa(), 'Titrating an amino acid: the COOH (pKₐ ≈ 2) loses its proton first, then the NH₃⁺ (pKₐ ≈ 9.5). The isoelectric point (pI) is the average of the two pKₐ values that flank the neutral form.') + md('''
For a side chain without an ionizable group, pI = ½(pK<sub>a1</sub> + pK<sub>a2</sub>) ≈ 6. For an acidic side chain, average the two acidic values (Asp 2.8); for a basic one, average the two basic values (Lys 9.7). **Electrophoresis** separates amino acids by charge: at a given pH, a residue with pI above the pH is positive and migrates toward the negative electrode.

Laboratory syntheses worth knowing: the **Strecker synthesis** (RCHO + NH<sub>3</sub> + HCN, then hydrolysis), amination of an α-bromo acid made by **Hell–Volhard–Zelinsky**, and the Gabriel–malonic ester route. All give racemic products, which must then be resolved.

## 5. Peptides and proteins

A **peptide bond** is an amide between the COOH of one residue and the NH<sub>2</sub> of the next. It is planar with restricted rotation (amide resonance), usually trans. Peptides are written N-terminus first.
''') + fig(fig_pep(), 'Forming the bond in the lab needs activation (DCC, or an activated ester) and protection of the groups you do not want to react: otherwise all four combinations form.') + md('''
**Solid-phase (Merrifield) synthesis** anchors the C-terminal residue to a resin, then repeats: remove the N-protecting group (Boc with acid, Fmoc with base), couple the next Boc/Fmoc amino acid with DCC, wash. The chain is cleaved from the resin at the end.

Structure levels: **primary** (the sequence), **secondary** (α-helix and β-sheet, held by backbone hydrogen bonds), **tertiary** (the fold, held by side-chain interactions including disulfide bridges from two cysteines) and **quaternary** (several chains). Denaturation (heat, pH, urea) destroys the higher levels and leaves the primary structure intact.

Sequence determination uses complete hydrolysis (6 M HCl) for composition, **Edman degradation** (PhNCS) to remove and identify the N-terminal residue one at a time, and selective cleavage (trypsin after Lys or Arg; chymotrypsin after aromatic residues) to make overlapping fragments.

## 6. Lipids

Lipids are defined by solubility, not by one functional group. **Fatty acids** are long-chain carboxylic acids, nearly always with an even number of carbons and with cis double bonds.
''') + fig(fig_lipid(), 'Saturated chains stack neatly, so the melting point is high. One cis double bond puts a 30° kink in the chain and lowers the melting point by about 50 °C; a trans double bond does not.') + md('''
**Triglycerides** (fats and oils) are triesters of glycerol. They undergo the ester chemistry of Chapter 5:

- **Saponification** (NaOH) gives glycerol and soap (sodium carboxylates, which form micelles).
- **Hydrogenation** (H<sub>2</sub>, Ni) turns oils into solid fats and can isomerize cis bonds into trans.
- **Transesterification** with methanol gives biodiesel.
''') + fig(fig_tri(), 'A soap molecule has a polar head and a nonpolar tail, so it forms micelles that carry grease into water.') + md('''
**Phospholipids** replace one fatty acid with a phosphate ester bearing a polar group; two tails and one polar head give the lipid bilayer of every cell membrane. **Terpenes** are built from five-carbon isoprene units (count the carbons in multiples of five). **Steroids** share the fused four-ring skeleton (cholesterol is the biosynthetic parent of the steroid hormones and of bile acids).

## 7. Nucleic acids, in brief

A **nucleoside** is a base (adenine, guanine, cytosine, thymine or uracil) joined to ribose or 2-deoxyribose by a β-N-glycosidic bond at the anomeric carbon. Adding phosphate at C5′ gives a **nucleotide**; phosphodiester bonds from C3′ to C5′ build the chain. Base pairing is A–T (two hydrogen bonds) and G–C (three), which is why GC-rich DNA melts at a higher temperature.
''') + ex('Reducing or not', 'Is methyl β-D-glucopyranoside a reducing sugar?',
    'No. Its anomeric carbon is an **acetal** (two OR groups), so the ring cannot open to the aldehyde; it also does not mutarotate. Hydrolysis with aqueous acid regenerates glucose, which is reducing.') + ex('Find the pI', 'Glutamic acid has pK_{a} values 2.1 (α-COOH), 4.1 (side-chain COOH) and 9.5 (NH_{3}<sup>+</sup>). What is its pI?',
    'The neutral (zwitterionic) form is flanked by the two acidic groups, so pI = ½(2.1 + 4.1) = **3.1**. At pH 7 glutamic acid carries a net negative charge and moves toward the positive electrode.') + ex('Sequence from fragments', 'A tetrapeptide gives Gly, Ala, Lys and Phe on hydrolysis. Edman degradation releases Ala. Trypsin cleaves it into Ala–Lys and Gly–Phe. What is the sequence?',
    'Edman puts **Ala** at the N-terminus; trypsin cuts after Lys, so Ala–Lys is the N-terminal fragment. The sequence is **Ala–Lys–Gly–Phe**.') + ex('Melting points', 'Rank stearic acid, oleic acid and linoleic acid by melting point.',
    'Stearic (18:0, 69 °C) > oleic (18:1 cis, 13 °C) > linoleic (18:2 cis, −5 °C). Each cis double bond adds a kink that keeps the chains from packing.') + md('''
## 8. Common mistakes

- Calling every sugar with an OH on the anomeric carbon "α" without checking the CH<sub>2</sub>OH reference.
- Saying a ketose cannot be a reducing sugar (in base it isomerizes to an aldose through an enediol).
- Averaging the wrong pair of pK<sub>a</sub> values for the pI of an acidic or basic amino acid.
- Writing a peptide C-terminus first, or forgetting that the peptide bond is planar.
- Treating sucrose as a reducing sugar (both anomeric carbons are tied up in the glycosidic bond).
- Forgetting that fatty acid double bonds are cis, and that hydrogenation can make them trans.

## 9. Check yourself

- Why is β-D-glucose more abundant at equilibrium than the α anomer?
- Which reagent distinguishes maltose from sucrose in one test?
- What charge does lysine (pI 9.7) carry at pH 7, and toward which electrode does it move?
- Why does cellulose give wood its strength while starch is a food store, when both are glucose polymers?

## Summary

Sugars are cyclic hemiacetals: anomers differ at C1, mutarotate through the open chain, reduce Tollens reagent unless they are glycosides (acetals), and link through α- or β-glycosidic bonds into di- and polysaccharides. Amino acids are zwitterions whose charge depends on pH relative to the pI; peptide bonds are planar amides built (in the lab) by protection, activation with DCC and solid-phase cycles, and sequenced by Edman degradation and selective cleavage. Lipids are defined by solubility: triglycerides saponify to soap and glycerol, cis double bonds lower melting points, phospholipids form bilayers, and terpenes and steroids follow isoprene and four-ring patterns.
''')

CARDS = [('Aldose vs ketose', 'A polyhydroxy aldehyde vs a polyhydroxy ketone (glucose vs fructose).'),
         ('D or L sugar', 'Set by the stereocenter farthest from the carbonyl: OH on the right in a Fischer projection = D.'),
         ('Anomeric carbon', 'The former carbonyl carbon, the only one bearing two oxygens in the cyclic form.'),
         ('α vs β anomer', 'α: the anomeric OH is trans to the CH₂OH (down in a Haworth drawing of a D-sugar); β: cis (up).'),
         ('Mutarotation', 'Interconversion of anomers through the open-chain form; glucose settles at 64% β, 36% α.'),
         ('Epimers', 'Diastereomers differing at exactly one stereocenter (glucose and galactose at C4).'),
         ('Reducing sugar', 'Has a free anomeric OH, so it opens to the aldehyde and reduces Tollens/Benedict reagent. Glycosides and sucrose do not.'),
         ('Pyranose and furanose', 'Six-membered and five-membered cyclic forms.'),
         ('Glycosidic bond', 'The acetal link between the anomeric carbon of one sugar and an OH of another (α-1,4 in starch, β-1,4 in cellulose).'),
         ('Zwitterion', 'The neutral form of an amino acid, with COO⁻ and NH₃⁺.'),
         ('Isoelectric point (pI)', 'The pH at which the net charge is zero: the average of the two pKₐ values flanking the neutral form.'),
         ('Amino acid stereochemistry', 'Natural amino acids are L (S by CIP, except cysteine); glycine is achiral.'),
         ('Strecker synthesis', 'RCHO + NH₃ + HCN, then H₃O⁺: a racemic α-amino acid.'),
         ('Peptide bond', 'An amide; planar, usually trans, with restricted C–N rotation. Peptides are written N-terminus first.'),
         ('Merrifield synthesis', 'Solid-phase peptide synthesis: anchor to resin, deprotect (Boc/Fmoc), couple with DCC, repeat, then cleave.'),
         ('Edman degradation', 'PhNCS removes and identifies the N-terminal residue, one per cycle, leaving the rest intact.'),
         ('Trypsin and chymotrypsin', 'Trypsin cleaves after Lys or Arg; chymotrypsin after aromatic residues (Phe, Tyr, Trp).'),
         ('Disulfide bridge', 'Two cysteines oxidized to Cys–S–S–Cys; a tertiary-structure cross-link.'),
         ('Triglyceride', 'Triester of glycerol with three fatty acids. NaOH saponifies it to glycerol and soap.'),
         ('Why oils are liquid', 'Cis double bonds kink the chains, so they pack poorly and melt at a lower temperature.'),
         ('Phospholipid', 'Two fatty acid tails plus a phosphate head on glycerol; forms the lipid bilayer.'),
         ('Terpene', 'Built from five-carbon isoprene units; carbon counts are multiples of five.'),
         ('Nucleoside vs nucleotide', 'Base + sugar = nucleoside; add a phosphate = nucleotide. A–T pair with 2 H-bonds, G–C with 3.')]

CONCEPT = [
    ('Which carbon of a cyclic sugar is the anomeric carbon?', 'The one bonded to two oxygens', ['The one bearing the CH<sub>2</sub>OH', 'C4', 'Any carbon with an OH'], 'It is the former carbonyl carbon, now part of a hemiacetal or acetal.'),
    ('Why is methyl α-D-glucopyranoside not a reducing sugar?', 'Its anomeric carbon is an acetal, so the ring cannot open to an aldehyde', ['It has no OH groups', 'It is a ketose', 'It is an L sugar'], 'Hemiacetals open and close; acetals need aqueous acid to hydrolyze first.'),
    ('Mutarotation happens because', 'the ring opens to the free aldehyde and re-closes from either face', ['the sugar racemizes at every carbon', 'water adds to the ring oxygen', 'the sugar polymerizes'], 'Only the anomeric center changes; the other stereocenters are untouched.'),
    ('D-Glucose and D-galactose differ only at C4. They are', 'epimers (and diastereomers)', ['enantiomers', 'anomers', 'the same compound'], 'Epimers differ at exactly one stereocenter; anomers differ specifically at the anomeric carbon.'),
    ('Why is β-D-glucopyranose the most common form?', 'In the chair, all its large groups are equatorial', ['It is aromatic', 'It has no stereocenters', 'It cannot mutarotate'], 'Every bulky substituent (OH and CH<sub>2</sub>OH) sits equatorial, the lowest-energy arrangement.'),
    ('Why can humans digest starch but not cellulose?', 'Our enzymes hydrolyze α-1,4 bonds, not β-1,4', ['Cellulose has no glucose', 'Cellulose is a protein', 'Starch is a monosaccharide'], 'The two polymers differ only in the configuration of the glycosidic bond, which changes the whole shape.'),
    ('At a pH below its pI, an amino acid is', 'positively charged and moves toward the cathode', ['negatively charged', 'neutral', 'nonpolar'], 'Extra protons are available, so the amine stays protonated and the carboxylate picks up H<sup>+</sup>.'),
    ('The pI of aspartic acid (pK<sub>a</sub> 2.1, 3.9, 9.8) is', '3.0', ['5.9', '6.9', '9.8'], 'Average the two values flanking the neutral form; for an acidic side chain those are the two acidic pK<sub>a</sub>s.'),
    ('Which amino acid is achiral?', 'glycine', ['alanine', 'serine', 'valine'], 'Its side chain is H, so the α carbon has two identical substituents.'),
    ('The peptide bond is planar because', 'the nitrogen lone pair is delocalized into the carbonyl', ['the carbons are sp<sup>3</sup>', 'of hydrogen bonding', 'of steric strain'], 'Amide resonance gives partial C=N character, so rotation about C–N is restricted (about 75 kJ/mol).'),
    ('Edman degradation removes which residue?', 'the N-terminal one', ['the C-terminal one', 'all basic residues', 'a random residue'], 'Phenyl isothiocyanate reacts with the free α-amino group; the rest of the chain survives for the next cycle.'),
    ('Trypsin cleaves a peptide chain', 'on the carboxyl side of Lys and Arg', ['after aromatic residues', 'at every peptide bond', 'only at disulfides'], 'Chymotrypsin is the one that cleaves after Phe, Tyr and Trp.'),
    ('Which pair of residues can form a disulfide bridge?', 'two cysteines', ['two serines', 'lysine and glutamic acid', 'two methionines'], 'Oxidation joins two thiol side chains; this cross-link stabilizes tertiary structure.'),
    ('Why does oleic acid melt far below stearic acid?', 'Its cis double bond kinks the chain, so the molecules pack poorly', ['It is shorter', 'It is more polar', 'It has a branched chain'], 'Both are C18; only the cis double bond differs, and it costs about 56 °C of melting point.'),
    ('Saponification of a triglyceride gives', 'glycerol and three carboxylate salts', ['three alcohols and glycerol', 'fatty acids and water', 'a phospholipid'], 'It is the base hydrolysis of three esters at once; acidifying the soap gives the free fatty acids.'),
    ('A molecule with 20 carbons built from five-carbon units is', 'a terpene (diterpene)', ['a steroid', 'a phospholipid', 'a nucleotide'], 'Terpene carbon counts are multiples of five (isoprene units).'),
    ('In DNA, the base is attached to the sugar at', 'the anomeric carbon, by a β-N-glycosidic bond', ['C3′', 'C5′ through phosphate', 'the 2′ OH'], 'Phosphodiester bonds join C3′ of one sugar to C5′ of the next; the base sits on C1′.'),
    ('Why does GC-rich DNA melt at a higher temperature?', 'G–C pairs have three hydrogen bonds, A–T only two', ['G and C are larger', 'GC pairs are covalent', 'AT pairs are charged'], 'More hydrogen bonds per pair means more energy is needed to separate the strands.'),
]

NAMES = [('OC[C@H]1OC(O)[C@H](O)[C@@H](O)[C@@H]1O', ['glucose', 'd-glucose', 'glucopyranose', 'd-glucopyranose']),
         ('C[C@@H](C(=O)O)N', ['alanine', 'ala', 'l-alanine', '2-aminopropanoic acid']),
         ('C(C(=O)O)N', ['glycine', 'gly', 'aminoacetic acid', '2-aminoethanoic acid']),
         ('OC[C@@H](C(=O)O)N', ['serine', 'ser', 'l-serine']),
         ('c1ccc(C[C@@H](C(=O)O)N)cc1', ['phenylalanine', 'phe', 'l-phenylalanine']),
         ('CCCCCCCCCCCCCCCC(=O)O', ['palmitic acid', 'hexadecanoic acid']),
         ('CCCCCCCCCCCCCCCCCC(=O)O', ['stearic acid', 'octadecanoic acid']),
         ('OCC(O)CO', ['glycerol', 'propane-1,2,3-triol', 'glycerine']),
         ('CC(C)[C@@H](C(=O)O)N', ['valine', 'val', 'l-valine']),
         ('SC[C@@H](C(=O)O)N', ['cysteine', 'cys', 'l-cysteine'])]

def bank(B, n):
    def g_class(r):
        s, nm, three, one, cls, pi = r.choice(AA)
        if r.random() < 0.5:
            wr = [c for c in ['nonpolar', 'polar (uncharged)', 'acidic', 'basic'] if not c.startswith(cls)]
            right = {'nonpolar': 'nonpolar', 'polar': 'polar (uncharged)', 'acidic': 'acidic', 'basic': 'basic'}[cls]
            return tq('How is the side chain of %s classified?' % nm, right, wr, 'Acidic side chains carry COOH (Asp, Glu); basic ones carry an amine or guanidine (Lys, Arg, His); polar ones carry OH, SH or an amide; the rest are nonpolar.', stem=s)
        others = [x for x in AA if x[1] != nm]
        return tq('Which amino acid is shown?', nm, [x[1] for x in r.sample(others, 3)], 'Side chain: %s. Three-letter code %s, one-letter %s.' % (cls, three, one), stem=s)
    B.add('c8_aa', n, 'Amino acid structures and classes', g_class, 32)

    def g_pi(r):
        cases = [('glycine', 2.3, 9.6, None, 6.0), ('alanine', 2.3, 9.7, None, 6.0), ('valine', 2.3, 9.6, None, 6.0),
                 ('aspartic acid', 2.1, 9.8, 3.9, 3.0), ('glutamic acid', 2.1, 9.5, 4.1, 3.1),
                 ('lysine', 2.2, 9.1, 10.5, 9.8), ('arginine', 2.2, 9.0, 12.5, 10.8), ('histidine', 1.8, 9.2, 6.0, 7.6),
                 ('cysteine', 1.9, 10.7, 8.3, 5.1), ('tyrosine', 2.2, 9.1, 10.1, 5.7)]
        nm, a1, a2, a3, pi = r.choice(cases)
        if r.random() < 0.55:
            vals = ['%.1f' % pi] + ['%.1f' % x for x in {round(a1 + a2, 1) / 1, round((a1 + (a3 or a2)) / 2 + 2.0, 1), round((a2 + (a3 or a1)) / 2, 1), round(a2, 1)} if abs(x - pi) > 0.3]
            if len(vals) < 4: return None
            extra = 'pK<sub>a</sub> values: α-COOH %.1f, α-NH<sub>3</sub><sup>+</sup> %.1f%s.' % (a1, a2, ', side chain %.1f' % a3 if a3 else '')
            return tq('What is the isoelectric point of %s? (%s)' % (nm, extra), vals[0], vals[1:4],
                      'Average the two pK<sub>a</sub> values on either side of the neutral form: pI = %.1f.' % pi)
        ph = r.choice([1.0, 3.0, 7.0, 11.0])
        right = 'positive (net +)' if ph < pi - 0.4 else ('negative (net −)' if ph > pi + 0.4 else 'neutral (zwitterion, net 0)')
        wr = [x for x in ['positive (net +)', 'negative (net −)', 'neutral (zwitterion, net 0)'] if x != right]
        wr.append('no charge at any pH')
        return tq('%s has pI %.1f. What is its net charge at pH %.0f?' % (nm.capitalize(), pi, ph), right, wr[:3],
                  'Below the pI the molecule picks up protons and is positive; above it, it loses them and is negative; at the pI the charges cancel.')
    B.add('c8_pi', n, 'Isoelectric point and charge', g_pi, 40)

    def g_sugar(r):
        qs = [('Which of these is a ketohexose?', 'fructose', ['glucose', 'galactose', 'ribose'], 'Fructose has a ketone at C2 and six carbons; glucose and galactose are aldohexoses and ribose is an aldopentose.'),
              ('Glucose and mannose differ only at C2. They are', 'C2 epimers', ['anomers', 'enantiomers', 'identical'], 'Epimers differ at one stereocenter; anomers differ specifically at the anomeric carbon.'),
              ('Which disaccharide is NOT a reducing sugar?', 'sucrose', ['maltose', 'lactose', 'cellobiose'], 'In sucrose both anomeric carbons are used in the glycosidic bond, so neither ring can open.'),
              ('The bond in cellulose is', 'β-1,4', ['α-1,4', 'α-1,6', 'β-1,2'], 'Starch and glycogen use α-1,4 (with α-1,6 branches); the β linkage of cellulose gives flat, hydrogen-bonded ribbons.'),
              ('Which reagent converts glucose into sorbitol?', 'NaBH<sub>4</sub>', ['Br<sub>2</sub>, H<sub>2</sub>O', 'dilute HNO<sub>3</sub>', 'Tollens reagent'], 'Hydride reduces the aldehyde to a primary alcohol, giving the alditol.'),
              ('Dilute HNO<sub>3</sub> oxidizes an aldose to', 'an aldaric acid (both ends oxidized)', ['an aldonic acid', 'an alditol', 'a glycoside'], 'Br<sub>2</sub>/H<sub>2</sub>O is the selective reagent that oxidizes only the aldehyde (aldonic acid).'),
              ('A furanose ring contains', 'four carbons and one oxygen', ['five carbons and one oxygen', 'six carbons', 'two oxygens in the ring'], 'The five-membered ring takes its name from furan; the six-membered one from pyran.'),
              ('Glucose exists in water mostly as', 'the cyclic hemiacetal (pyranose)', ['the open-chain aldehyde', 'an acetal', 'an enediol'], 'Less than 0.1% is open-chain, but that trace is enough for mutarotation and for Tollens oxidation.'),
              ('The Kiliani–Fischer synthesis', 'lengthens an aldose by one carbon', ['shortens it by one carbon', 'inverts every stereocenter', 'forms a glycoside'], 'HCN adds to the aldehyde; hydrolysis and reduction give two epimeric aldoses with one more carbon.'),
              ('Which test tells maltose from sucrose?', 'Benedict (or Tollens) reagent', ['IR spectroscopy', 'the iodoform test', 'a flame test'], 'Maltose has a free anomeric OH and reduces the reagent; sucrose does not.'),
              ('In a Fischer projection, horizontal bonds point', 'toward the viewer', ['away from the viewer', 'in the plane', 'randomly'], 'Vertical bonds point away. That convention is what makes the D/L assignment unambiguous.'),
              ('An aldohexose has how many stereoisomers?', '16', ['8', '4', '32'], 'Four stereocenters: 2<sup>4</sup> = 16, of which eight are D.')]
        q, a, w, e = r.choice(qs)
        return mc(q, a, w, e)
    B.add('c8_sugar', n, 'Carbohydrate structure and reactions', g_sugar, 24)

    def g_anom(r):
        s, nm = r.choice(SUGARS)
        qs = [('Which carbon of the structure shown is the anomeric carbon?', 'the one bonded to two oxygens', ['the one bearing the CH<sub>2</sub>OH group', 'the carbon with the most hydrogens', 'the ring oxygen'], 'The anomeric carbon is the former carbonyl carbon: in a hemiacetal it carries OH and OR.'),
              ('Is the sugar shown a reducing sugar?', 'yes: the anomeric OH is free, so the ring can open', ['no: it is an acetal', 'no: it has no carbonyl group', 'only in acid'], 'A free anomeric OH means a hemiacetal, which opens to the aldehyde and reduces Tollens reagent.'),
              ('Treating this sugar with CH<sub>3</sub>OH and HCl gives', 'a glycoside (an acetal at C1)', ['an ester at every OH', 'an alditol', 'an aldaric acid'], 'Acid-catalyzed acetal formation replaces the anomeric OH with OCH<sub>3</sub>; the product no longer mutarotates.')]
        q, a, w, e = r.choice(qs)
        return mc(q, a, w, e, m=[M(s)])
    B.add('c8_anomeric', n, 'The anomeric carbon', g_anom, 12)

    def g_pep(r):
        res = r.sample([x for x in AA if x[1] not in ('indole ring of tryptophan',)], 4)
        seq = [x[2] for x in res]
        kindq = r.random()
        if kindq < 0.35:
            right = seq[0]
            return tq('Edman degradation of %s releases which residue?' % '–'.join(seq), right, [x for x in seq[1:]], 'Edman degradation removes the N-terminal residue, which is written first.')
        if kindq < 0.7:
            cut = [x for x in res if x[2] in ('Lys', 'Arg')]
            if not cut: return None
            i = seq.index(cut[0][2])
            if i == len(seq) - 1: return None
            right = '%s + %s' % ('–'.join(seq[:i + 1]), '–'.join(seq[i + 1:]))
            wr = ['%s + %s' % ('–'.join(seq[:j + 1]), '–'.join(seq[j + 1:])) for j in range(len(seq) - 1) if j != i]
            wr.append('no cleavage')
            return tq('Trypsin digests %s. What fragments form?' % '–'.join(seq), right, wr[:3], 'Trypsin cleaves on the carboxyl side of lysine and arginine.')
        n_res = len(seq)
        right = str(n_res - 1)
        return tq('How many peptide bonds are in %s?' % '–'.join(seq), right, [str(n_res), str(n_res + 1), str(n_res - 2)], 'A chain of n residues has n − 1 amide bonds, plus a free NH<sub>2</sub> and a free COOH at the ends.')
    B.add('c8_peptide', n, 'Peptides: sequence and cleavage', g_pep, 36)

    def g_lipid(r):
        qs = [('Which fatty acid has the highest melting point?', 'stearic acid (18:0)', ['oleic acid (18:1 cis)', 'linoleic acid (18:2 cis)', 'linolenic acid (18:3 cis)'], 'Saturated chains pack best; every cis double bond adds a kink and lowers the melting point.'),
              ('Saponification of a triglyceride with NaOH gives', 'glycerol and three sodium carboxylates', ['three alcohols', 'glycerol and three aldehydes', 'a phospholipid'], 'It is base hydrolysis of three ester groups.'),
              ('A soap cleans grease because', 'its nonpolar tail dissolves grease while its ionic head stays in water', ['it oxidizes grease', 'it is strongly acidic', 'it evaporates'], 'The molecules assemble into micelles with the grease inside.'),
              ('Partial hydrogenation of a vegetable oil can create', 'trans fatty acids', ['cis double bonds', 'phospholipids', 'glycerol'], 'The catalyst can isomerize a cis bond before adding H<sub>2</sub>, leaving a straight trans chain.'),
              ('A phospholipid differs from a triglyceride in that', 'one fatty acid is replaced by a phosphate with a polar group', ['it has four fatty acids', 'it contains no glycerol', 'it is a steroid'], 'Two tails plus one polar head is what makes a bilayer possible.'),
              ('Terpenes are built from', 'five-carbon isoprene units', ['six-carbon rings', 'glycerol', 'amino acids'], 'Their carbon counts come in multiples of five: C10 monoterpenes, C15 sesquiterpenes, C20 diterpenes.'),
              ('Steroids share', 'a fused four-ring skeleton (three six-membered, one five-membered)', ['a long unbranched chain', 'a phosphate head', 'a glycosidic bond'], 'Cholesterol is the parent of the steroid hormones and bile acids.'),
              ('Why are fats a better energy store than carbohydrates?', 'Their carbons are more reduced, so oxidizing them releases more energy per gram', ['They are heavier', 'They dissolve in water', 'They contain nitrogen'], 'Fats give about 9 kcal/g against 4 kcal/g for carbohydrates, and they are stored without water.'),
              ('Natural fatty acids almost always have', 'an even number of carbons and cis double bonds', ['an odd number of carbons', 'trans double bonds', 'branched chains'], 'They are assembled two carbons at a time from acetyl units.')]
        q, a, w, e = r.choice(qs)
        return mc(q, a, w, e)
    B.add('c8_lipid', n, 'Lipids, fats and membranes', g_lipid, 18)

    def g_mp(r):
        xs = r.sample(FATS, 4)
        if len({x[3] for x in xs}) < 4: return None
        hi = r.random() < .5
        xs.sort(key=lambda x: -x[3] if hi else x[3])
        return mq('Which fatty acid has the %s melting point?' % ('highest' if hi else 'lowest'), xs[0][0], [x[0] for x in xs[1:]],
                  'Melting points: ' + ', '.join('%s %d °C' % (x[1], x[3]) for x in sorted(xs, key=lambda y: -y[3]))
                  + '. A longer saturated chain packs better and melts higher; every cis double bond puts a kink in the chain and drops the melting point sharply, while a trans double bond leaves the chain nearly straight.')
    B.add('c8_fat', n, 'Fatty acid melting points', g_mp, 20)

    def g_name(r):
        s, names = r.choice(NAMES)
        wr = [x[1][0] for x in r.sample(NAMES, 5) if x[0] != s]
        return tq('What is the common name of this compound?', names[0], wr[:3], 'Accepted: ' + ', '.join(names) + '.', stem=s)
    B.add('c8_names', n, 'Name the biomolecule', g_name, 20)

    def g_nuc(r):
        qs = [('A nucleoside consists of', 'a base joined to a sugar', ['a base, a sugar and a phosphate', 'two bases', 'a sugar and a phosphate'], 'Adding a phosphate at C5′ gives a nucleotide.'),
              ('Which base pairs with guanine?', 'cytosine (three hydrogen bonds)', ['adenine', 'thymine', 'uracil'], 'A pairs with T (or U in RNA) through two hydrogen bonds.'),
              ('DNA differs from RNA at the sugar by', 'lacking the 2′ OH', ['lacking the 3′ OH', 'having an extra phosphate', 'using glucose'], '2-Deoxyribose makes DNA less prone to hydrolysis, which suits long-term storage.'),
              ('The backbone of a nucleic acid is held together by', 'phosphodiester bonds from C3′ to C5′', ['peptide bonds', 'glycosidic bonds between sugars', 'disulfide bridges'], 'Each phosphate links the 3′ oxygen of one sugar to the 5′ oxygen of the next.'),
              ('The base is attached to the sugar by', 'a β-N-glycosidic bond at the anomeric carbon', ['an ester bond', 'an amide bond', 'a C–C bond at C3′'], 'It is the same acetal chemistry as any glycoside, with nitrogen as the nucleophile.'),
              ('Which base appears in RNA but not DNA?', 'uracil', ['thymine', 'guanine', 'adenine'], 'Uracil is thymine without the 5-methyl group; DNA uses thymine.'),
              ('Adenine and guanine are', 'purines (two fused rings)', ['pyrimidines (one ring)', 'sugars', 'amino acids'], 'Cytosine, thymine and uracil are the single-ring pyrimidines.'),
              ('GC-rich DNA melts at a higher temperature because', 'each G–C pair has three hydrogen bonds instead of two', ['G and C are heavier', 'GC pairs are covalent', 'GC pairs are charged'], 'More hydrogen bonds per base pair means more energy is needed to separate the strands.'),
              ('The two strands of DNA run', 'antiparallel (5′→3′ against 3′→5′)', ['parallel', 'perpendicular', 'in the same direction'], 'Base pairing geometry only works when the backbones point in opposite directions.'),
              ('A nucleotide is a nucleoside plus', 'one or more phosphate groups', ['a second base', 'an amino acid', 'a fatty acid'], 'The phosphate sits on the 5′ carbon and forms the phosphodiester backbone.')]
        q, a, w, e = r.choice(qs)
        return mc(q, a, w, e)
    B.add('c8_nucleic', n, 'Nucleosides and nucleotides', g_nuc, 10)


    def g_con(r):
        q, a, w, e = r.choice(CONCEPT)
        return mc(q, a, w, e)
    B.add('c8_concept', n, 'Biomolecule concepts', g_con, len(CONCEPT))

RANK = []
_r = random.Random('o2c8')
for s, e in [([x[0] for x in sorted(FATS, key=lambda x: x[2])[:4]], 'Melting point falls with each cis double bond: 63 °C (16:0), 69 °C (18:0), 13 °C (18:1), −5 °C (18:2).')]:
    for _ in range(2): RANK.append(rankm('misc', 'Order by melting point, highest first.', [x for x in [FATS[1][0], FATS[0][0], FATS[2][0], FATS[3][0]]], e, _r))
for s, e in [(['OC(=O)C[C@@H](C(=O)O)N', 'C[C@@H](C(=O)O)N', 'NCCCC[C@@H](C(=O)O)N', 'N=C(N)NCCC[C@@H](C(=O)O)N'], 'pI: aspartic acid 3.0 < alanine 6.0 < lysine 9.7 < arginine 10.8.')]:
    for _ in range(2): RANK.append(rankm('misc', 'Order by isoelectric point (pI), lowest first.', s, e, _r))
for s, e in [(['C[C@@H](C(=O)O)[NH3+]', 'C[C@@H](C(=O)[O-])[NH3+]', 'C[C@@H](C(=O)[O-])N'], 'The cation dominates at low pH, the zwitterion near the pI, the anion at high pH.')]:
    RANK.append(rankm('misc', 'Order these forms of alanine by the pH at which each dominates, lowest pH first.', s, e, _r))

TAP = [tap('elec', 'Tap the anomeric carbon.', 'OC[C@H]1OC(O)[C@H](O)[C@@H](O)[C@@H]1O', [5], 'The carbon bonded to both the ring oxygen and an OH.', cand=[2, 5, 7, 9, 11]),
       tap('basic', 'Tap the nitrogen that is protonated at pH 7 in lysine.', 'NCCCC[C@@H](C(=O)O)N', [0, 9], 'Both amines are protonated at pH 7 (side chain pK<sub>a</sub> 10.5, α-amino 9.1).', cand=[0, 9]),
       tap('alpha', 'Tap the α carbon of this amino acid.', 'CC(C)C[C@@H](C(=O)O)N', [4], 'The carbon bearing both the NH<sub>2</sub> and the COOH.', cand=[1, 3, 4, 5]),
       tap('elec', 'Tap the carbonyl carbon of the peptide bond.', 'C[C@@H](N)C(=O)N[C@@H](CO)C(=O)O', [3], 'The amide C=O, not the C-terminal acid.', cand=[3, 9]),
       tap('basic', 'Tap the atom that attacks C1 when glucose cyclizes.', 'OC[C@H](O)[C@@H](O)[C@H](O)[C@@H](O)C=O', [3], 'The C5 hydroxyl oxygen reaches C1 to close the six-membered pyranose ring.', cand=[0, 3, 5, 7])]

NAMES_ACT = [{'m': M(s), 'a': names, 'f': formula(s)} for s, names in NAMES]
