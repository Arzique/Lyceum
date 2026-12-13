# builds ch2.html: expanded Chapter 2 lesson of Kekule (Nomenclature, functional groups, properties)
from ch_helpers import *

def svg(w, h, label, inner):
    return '<svg viewBox="0 0 %d %d" role="img" aria-label="%s">%s</svg>' % (w, h, label, inner)

# ---- Figure 1: numbering 2,2,4-trimethylpentane
P = [(60, 175), (110, 145), (160, 175), (210, 145), (260, 175)]
s = ''
for a, b in zip(P, P[1:]): s += ln(*a, *b)
s += ln(110, 145, 88, 104) + ln(110, 145, 140, 108) + ln(210, 145, 210, 100)
for i, (x, y) in enumerate(P):
    s += txt(x, y + (22 if y > 160 else 20) if i % 2 == 0 else x, '', 'sm') if False else ''
labs = [(60, 197, '1'), (110, 168, '2'), (160, 197, '3'), (210, 168, '4'), (260, 197, '5')]
for x, y, t in labs: s += txt(x, y, t, 'sm')
s += txt(30, 28, 'Number from the end that gives the lower locants at the first difference', 'ti', 'start')
s += txt(330, 80, 'Left to right: substituents at 2, 2, 4', '', 'start') + txt(330, 100, 'Right to left: substituents at 2, 4, 4', '', 'start')
s += txt(330, 130, '{2,2,4} beats {2,4,4}: the first difference', '', 'start') + txt(330, 150, 'is 2 against 4. Use the left-to-right numbering.', '', 'start')
s += txt(330, 184, 'Name: 2,2,4-trimethylpentane', 'ti', 'start')
f1 = svg(640, 215, 'Bond-line drawing of 2,2,4-trimethylpentane with the main chain numbered 1 to 5', s)

# ---- Figure 2: carbonyl family
s = ''
fam = [('aldehyde', '-al', 'H'), ('ketone', '-one', 'R′'), ('carboxylic acid', '-oic acid', 'OH'), ('ester', '-oate', 'OR′'), ('amide', '-amide', 'NH₂')]
for i, (nm, suf, X) in enumerate(fam):
    cx = 70 + 125 * i
    s += dbl(cx, 110, cx, 66) + ln(cx, 110, cx - 34, 130) + ln(cx, 110, cx + 34, 130)
    s += txt(cx, 56, 'O', 'at') + txt(cx - 38, 142, 'R', 'at') + txt(cx + 36, 142, X, 'at', 'start')
    s += txt(cx, 182, nm, 'ti') + txt(cx, 200, suffix if False else suf, 'sm')
s = txt(20, 24, 'Every member has a C=O carbon; what is on the other side of it tells the family', 'ti', 'start') + s
f2 = svg(640, 214, 'The carbonyl family: aldehyde, ketone, carboxylic acid, ester and amide drawn as R-C(=O)-X', s)

# ---- Figure 3: substituents
s = ''
def sub(cx, name, alt, bonds):
    o = ''
    for (x1, y1, x2, y2, kind) in bonds:
        o += ln(cx + x1, 100 + y1, cx + x2, 100 + y2, 'b').replace('<line ','<line stroke-dasharray="4 4" ' if kind == 'p' else '<line ')
    return o + txt(cx, 190, name, 'ti') + txt(cx, 208, alt, 'sm')
# isopropyl: parent lower-left, C at 0,0, Me lower-right, Me up
s += sub(80, 'isopropyl', '1-methylethyl', [(-35, 20, 0, 0, 'p'), (0, 0, 35, 20, 'b'), (0, 0, 0, -40, 'b')])
# sec-butyl
s += sub(230, 'sec-butyl', '1-methylpropyl', [(-35, 20, 0, 0, 'p'), (0, 0, 0, -40, 'b'), (0, 0, 35, 20, 'b'), (35, 20, 70, 0, 'b')])
# isobutyl
s += sub(380, 'isobutyl', '2-methylpropyl', [(-35, 20, 0, 0, 'p'), (0, 0, 35, 20, 'b'), (35, 20, 70, 0, 'b'), (35, 20, 35, 62, 'b')])
# tert-butyl
s += sub(540, 'tert-butyl', '1,1-dimethylethyl', [(-38, 0, 0, 0, 'p'), (0, 0, 0, -38, 'b'), (0, 0, 0, 38, 'b'), (0, 0, 38, 0, 'b')])
s = txt(20, 24, 'Dashed line = the bond to the main chain. Every other corner and end is a carbon.', 'ti', 'start') + s
f3 = svg(640, 222, 'Bond-line drawings of isopropyl, sec-butyl, isobutyl and tert-butyl groups', s)

# ---- Figure 4: boiling points
data = [('butane', 'M 58', -0.5), ('methoxyethane (ether)', 'M 60', 7.4), ('propanal (aldehyde)', 'M 58', 48), ('propan-1-ol (alcohol)', 'M 60', 97), ('ethanoic acid', 'M 60', 118)]
s = txt(20, 24, 'Boiling points of molecules with nearly the same mass (°C)', 'ti', 'start')
x0, sc = 250, 2.6
s += '<line class="ax" x1="%d" y1="40" x2="%d" y2="212"/>' % (x0, x0)
for i, (n, m, bp) in enumerate(data):
    y = 52 + 32 * i
    w = max(bp, 0) * sc
    s += txt(x0 - 10, y + 15, n, '', 'end') + '<rect style="fill:#38bdf8" x="%d" y="%d" width="%.1f" height="20" rx="3"/>' % (x0, y, max(w, 2))
    s += txt(x0 + max(w, 2) + 8, y + 15, ('%g' % bp) + ' °C', 'sm', 'start')
f4 = svg(640, 220, 'Bar chart of boiling points of butane, methoxyethane, propanal, propan-1-ol and ethanoic acid', s)

html = f'''<p>A name is a recipe: from the name alone a chemist should be able to draw the molecule, and from the molecule alone should be able to write its one correct name. This chapter teaches both directions. You will learn the ten parent-chain stems, how to number a chain and arrange substituents, how to recognize and rank the functional groups, and how the groups present in a molecule predict its boiling point and solubility. Naming is not memorization for its own sake: every later chapter assumes you can read "2-bromo-2-methylbutane" or "ethyl benzoate" and see the structure instantly.</p>
<p>By the end you should be able to: name any alkane, cycloalkane, alkene, alkyne and monofunctional or polyfunctional compound with the IUPAC rules; draw a structure from its name; identify the functional groups in a drawing and choose the principal one; and rank compounds by boiling point and water solubility.</p>

<h3>1. Parent chains and the stems</h3>
<p>The name of an organic compound is built around the <b>parent</b>, the longest continuous carbon chain (or a ring) that carries the principal functional group. The number of carbons in the parent gives the stem:</p>
<table><tr><th>C</th><th>Stem</th><th>C</th><th>Stem</th></tr>
<tr><td>1</td><td>meth-</td><td>6</td><td>hex-</td></tr><tr><td>2</td><td>eth-</td><td>7</td><td>hept-</td></tr><tr><td>3</td><td>prop-</td><td>8</td><td>oct-</td></tr><tr><td>4</td><td>but-</td><td>9</td><td>non-</td></tr><tr><td>5</td><td>pent-</td><td>10</td><td>dec-</td></tr></table>
<p>The first four stems are historical; from five on they are Greek numbers. Memorize all ten now, because every name starts with one. A saturated acyclic hydrocarbon is an <b>alkane</b> with the suffix <i>-ane</i> (formula C<sub>n</sub>H<sub>2n+2</sub>). A ring gets the prefix <i>cyclo-</i> (cyclohexane, C<sub>6</sub>H<sub>12</sub>), and each ring or π bond removes two H from the formula.</p>

<h3>2. IUPAC naming in five steps</h3>
<ol><li>Find the parent: the longest chain (or ring) that contains the main functional group.</li><li>Number from the end that gives the functional group (suffix) the lowest locant; then double/triple bonds; then substituents at the first point of difference.</li>
<li>Name substituents (methyl, ethyl, isopropyl, tert-butyl, halo, etc.) with locants; use di-, tri-, tetra- for repeats.</li><li>List substituents alphabetically (ignore di-, tri-, sec-, tert-; isopropyl is alphabetized under i).</li><li>Add the suffix: -ane, -ene, -yne, -ol, -al, -one, -oic acid, -oate, -amine.</li></ol>
<p>Current style puts the locant right before the suffix (pentan-2-ol, but-1-ene); older style (2-pentanol, 1-butene) is still common on exams. The full name is assembled in this order: <i>substituent locants and names, then the stem, then the unsaturation (-an-, -en-, -yn-), then the suffix with its locant.</i> Separate numbers from numbers with commas and numbers from words with hyphens; the whole name is one word.</p>
<figure class="lf">{f1}<figcaption><b>Figure 1.</b> Numbering a chain. Compare the two possible numberings and pick the one whose list of locants is lower at the first point of difference. The comparison is made on the whole list, not on its sum.</figcaption></figure>
<p>Two points cause most errors. First, the parent chain is the <i>longest</i> chain, not the one drawn horizontally; a bent drawing can hide a longer chain. When two chains are equally long, choose the one with more substituents. Second, with an alkene or alkyne in a chain, the parent must contain the multiple bond even if a longer chain exists elsewhere, and the multiple bond is numbered from the end that gives it the lower locant (but-1-ene, not but-3-ene).</p>

<h3>3. Substituents</h3>
<p>A substituent is a group attached to the parent. A saturated carbon branch is an <b>alkyl group</b>, named by changing <i>-ane</i> to <i>-yl</i> (methyl, ethyl, propyl). Four branched groups appear so often that their common names are accepted (Figure 2). Halogens are named as prefixes: fluoro, chloro, bromo, iodo. Other prefixes you need: nitro (NO₂), amino (NH₂), hydroxy (OH), methoxy (OCH₃), ethoxy, oxo (=O), cyano (CN), and phenyl (C₆H₅).</p>
<figure class="lf">{f3}<figcaption><b>Figure 2.</b> Four branched alkyl groups. In the systematic name the carbon attached to the chain is carbon 1 of the substituent, which is why isopropyl is also called 1-methylethyl. For alphabetizing, isopropyl and isobutyl count under <i>i</i>, but sec- and tert- are ignored (tert-butyl is under <i>b</i>).</figcaption></figure>
<p>When the same substituent appears more than once, repeat the locant for each and use di-, tri- or tetra-: 2,2-dimethyl, not 2-dimethyl. Do not let these multiplying prefixes count when you alphabetize, but a prefix that is part of a complex substituent name does count (dimethylamino is under <i>d</i>).</p>

<h3>4. Functional groups and priority</h3>
<p>The <b>functional group</b> is the atom or group of atoms that sets how a molecule reacts. Only one group is named as the suffix, the <b>principal group</b>; any others are named as prefixes. The principal group is the one highest in this list:</p>
<p><b>carboxylic acid &gt; ester &gt; amide &gt; nitrile &gt; aldehyde &gt; ketone &gt; alcohol &gt; amine &gt; alkene/alkyne &gt; ether, halide.</b></p>
<table><tr><th>Group</th><th>Suffix (principal)</th><th>Prefix (not principal)</th></tr>
<tr><td>Carboxylic acid</td><td>-oic acid</td><td>carboxy</td></tr><tr><td>Ester</td><td>alkyl -oate</td><td>alkoxycarbonyl</td></tr><tr><td>Amide</td><td>-amide</td><td>carbamoyl</td></tr><tr><td>Nitrile</td><td>-nitrile</td><td>cyano</td></tr><tr><td>Aldehyde</td><td>-al</td><td>oxo (or formyl)</td></tr><tr><td>Ketone</td><td>-one</td><td>oxo</td></tr><tr><td>Alcohol</td><td>-ol</td><td>hydroxy</td></tr><tr><td>Amine</td><td>-amine</td><td>amino</td></tr><tr><td>Alkene / alkyne</td><td>-ene / -yne</td><td>(never a prefix)</td></tr><tr><td>Ether, halide, nitro</td><td>(never a suffix)</td><td>alkoxy, halo, nitro</td></tr></table>
<p>The carbonyl carbon of an acid, ester, amide, nitrile or aldehyde is at the end of the chain, so it is carbon 1 and needs no locant (pentanal, not pentan-1-al). A ketone carbonyl is inside the chain and does need one (pentan-2-one).</p>
<figure class="lf">{f2}<figcaption><b>Figure 3.</b> The carbonyl family. The same R–C(=O)– unit appears in all five; the atom on the right is what changes the family and its reactivity. In the ester R′ is an alkyl group that is named first (methyl ethanoate).</figcaption></figure>
<h5 style="margin:10px 0 2px;color:var(--acc)">Recognizing functional groups</h5>
<ul><li>C=O with O–H: carboxylic acid. C=O with O–C: ester. C=O with N: amide.</li><li>C=O with H: aldehyde; C=O between two carbons: ketone.</li><li>OH on an sp<sup>3</sup> carbon: alcohol; OH on a benzene ring: phenol. O between two carbons (no C=O): ether.</li>
<li>Alcohols and amines are classed by the carbon (alcohol) or the nitrogen (amine) substitution: primary (1°), secondary (2°), tertiary (3°) means one, two or three carbon groups on the carbon bearing OH, or on N.</li></ul>

<h3>5. Rings, benzene and common names</h3>
<p>For a ring parent, number the ring so the principal group (or, for a plain substituted ring, the first-listed substituent alphabetically in a tie) gets the lowest locant, then go around the direction that gives the next substituent the lowest number. With only one substituent on a ring no locant is needed (methylcyclohexane, bromocyclopentane). If the chain attached to the ring is longer than the ring, the ring becomes a substituent (cyclopropyl). Benzene derivatives use benzene as the parent: bromobenzene, nitrobenzene, and with two groups the prefixes <i>ortho</i> (1,2), <i>meta</i> (1,3) and <i>para</i> (1,4). Several benzene derivatives have accepted names that replace the systematic one: toluene (methylbenzene), phenol, aniline, benzaldehyde, benzoic acid and styrene.</p>
<p>A short list of common names you will see everywhere: formic acid (methanoic), acetic acid (ethanoic), acetone (propanone), acetaldehyde (ethanal), formaldehyde (methanal), ethylene (ethene), acetylene (ethyne) and chloroform (trichloromethane). Learn both the name and the structure.</p>

<h3>6. Intermolecular forces and properties</h3>
<p>Molecules in a liquid are held together by attractions between molecules, not by the covalent bonds inside them. Boiling means pulling the molecules apart, so a stronger attraction means a higher boiling point. In order of strength:</p>
<ul><li><b>Hydrogen bonding</b> (O–H, N–H or H–F with a lone pair on a neighboring molecule) is the strongest.</li><li><b>Dipole–dipole</b> attraction occurs between polar molecules such as ketones, aldehydes, esters and nitriles.</li><li><b>London dispersion</b> acts in every molecule and grows with the surface area (and number of electrons). Long, straight chains pack and touch more than compact, branched ones.</li></ul>
<figure class="lf">{f4}<figcaption><b>Figure 4.</b> Five molecules of nearly equal mass. The only difference between them is the kind of attraction: dispersion only (butane), weak dipole (ether), stronger dipole (aldehyde), hydrogen bonding (alcohol), and an acid that hydrogen-bonds strongly enough to form pairs.</figcaption></figure>
<ul><li>Boiling point rises with stronger forces and larger surface area; branching lowers it. Pentane boils at 36 °C, isopentane (2-methylbutane) at 28 °C and neopentane (2,2-dimethylpropane) at 9.5 °C.</li>
<li>Within a family, each extra CH₂ adds about 20–30 °C at the small end, because dispersion increases.</li>
<li>Ethers, aldehydes, ketones and esters cannot donate hydrogen bonds to themselves, so they boil lower than alcohols and acids of similar mass, though they can accept hydrogen bonds from water.</li>
<li>Water solubility: small molecules with O–H/N–H or O/N lone pairs; roughly one polar group can carry three or four carbons into water. Long hydrocarbon chains are <b>hydrophobic</b>; the "like dissolves like" rule says polar solutes dissolve in polar solvents and nonpolar solutes in nonpolar ones.</li>
<li>Melting point depends also on how well molecules pack in a crystal, so symmetrical molecules often melt higher than their boiling points would suggest.</li></ul>

<h3>7. Worked examples</h3>
<div class="lx"><b>Example 1 · Name the bond-line structure in Figure 1.</b>
<p>Longest chain: 5 carbons, so pentane. There are three methyl groups: two on one carbon and one on another. Numbering left to right gives locants 2,2,4; right to left gives 2,4,4; the first is lower. Name: <b>2,2,4-trimethylpentane</b> (the "isooctane" of fuel ratings).</p></div>
<div class="lx"><b>Example 2 · Name CH₃CH(OH)CH₂CH=CH₂.</b>
<p>Five carbons, with an OH and a C=C. The alcohol outranks the alkene, so the suffix is <i>-ol</i> and it gets the lowest locant: numbering from the CH₃ end puts OH on C2 (from the other end it would be C4). The double bond is then between C4 and C5. Name: <b>pent-4-en-2-ol</b>.</p></div>
<div class="lx"><b>Example 3 · Draw 3-ethyl-2,4-dimethylhexane.</b>
<p>Hexane: a six-carbon chain. Put CH₃ groups on carbon 2 and carbon 4, and an ethyl group (CH₂CH₃) on carbon 3. The formula is C₁₀H₂₂. Check by counting: six chain carbons, two methyls and the two carbons of the ethyl make ten, and 2(10) + 2 = 22 hydrogens. In the name, ethyl comes before methyl alphabetically (e before m), so it is listed first, and "di" is ignored.</p></div>
<div class="lx"><b>Example 4 · Name a ring: bromine and a methyl on cyclohexane, 1,3 to each other.</b>
<p>Locants 1,3 are the same whichever substituent gets 1, so alphabetical order decides: bromo gets 1. Name: <b>1-bromo-3-methylcyclohexane</b>.</p></div>
<div class="lx"><b>Example 5 · Name CH₃COCH₂CH₂COOH.</b>
<p>A carboxylic acid and a ketone. The acid is the principal group, so the chain is numbered from the COOH carbon (C1). The ketone carbonyl is carbon 4 and is named as a prefix, <i>oxo</i>. The chain has five carbons. Name: <b>4-oxopentanoic acid</b>.</p></div>
<div class="lx"><b>Example 6 · Which boils higher: ethanol or dimethyl ether (both C₂H₆O)?</b>
<p>Ethanol has an O–H, so its molecules hydrogen-bond to each other; dimethyl ether has none. Ethanol boils at 78 °C, dimethyl ether at −24 °C, even though the formula and mass are the same. This is the standard example of structure (not mass) controlling a property.</p></div>

<h3>8. Common mistakes</h3>
<ul><li>Choosing the horizontal chain instead of the longest chain.</li>
<li>Numbering from the wrong end because the substituent looked closer, when the functional group should have decided.</li>
<li>Alphabetizing on di-, tri- or sec-/tert- (they are ignored; iso- is not ignored).</li>
<li>Forgetting the locant for each repeated group, or writing "2-dimethyl".</li>
<li>Calling a molecule an "alkane" when it contains a ring or a π bond: check the formula, C<sub>n</sub>H<sub>2n+2</sub> only for saturated acyclic.</li>
<li>Treating an ester as a ketone or an amide as an amine: look at what is attached to the C=O carbon.</li></ul>

<h3>9. Check yourself</h3>
<ul><li>Name CH₃CH₂CH(CH₃)CH₂CH₂Br and then draw it as a bond-line structure. (1-bromo-3-methylpentane.)</li>
<li>Why is the name "3-ethyl-1-methylhexane" never correct?</li>
<li>Rank by boiling point: pentan-1-ol, pentanal, pentane. Explain in one sentence each.</li>
<li>Which group is the principal one in 4-hydroxybutanoic acid, and what would the molecule be called if the OH were the principal group?</li>
<li>Classify 2-methylpropan-2-ol and N-methylethanamine as 1°, 2° or 3°.</li></ul>
<h3>Summary</h3>
<ul><li>Parent = longest chain containing the principal group. Memorize meth through dec.</li>
<li>Number to give the principal group the lowest locant, then multiple bonds, then substituents at the first difference.</li>
<li>List substituents alphabetically, ignoring di-/tri-/sec-/tert-; repeat a locant for each copy.</li>
<li>Priority: acid &gt; ester &gt; amide &gt; nitrile &gt; aldehyde &gt; ketone &gt; alcohol &gt; amine &gt; alkene/alkyne &gt; ether, halide. Lower-priority groups become prefixes (hydroxy, oxo, amino, halo).</li>
<li>Recognize functional groups from what is on the carbonyl carbon (H, R, OH, OR, N).</li>
<li>Hydrogen bonding &gt; dipole–dipole &gt; dispersion. Branching lowers boiling point; surface area raises it. Polar groups bring small molecules into water.</li></ul>
'''
open('ch2.html', 'w', encoding='utf-8').write(html)
print(len(html.split()), 'tokens')
