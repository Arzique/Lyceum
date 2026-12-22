# builds ch8.html: expanded Chapter 8 lesson of Kekule (Alcohols and ethers). Run from this folder.
import math
from ch_helpers import *


def curved(x1, y1, c1x, c1y, c2x, c2y, x2, y2):
    ang = math.atan2(y2 - c2y, x2 - c2x)
    h = 9
    p1 = (x2 - h * math.cos(ang - 0.45), y2 - h * math.sin(ang - 0.45))
    p2 = (x2 - h * math.cos(ang + 0.45), y2 - h * math.sin(ang + 0.45))
    return '<path class="arrc" d="M %d %d C %d %d %d %d %d %d"/><polygon class="arrh2" points="%d,%d %.1f,%.1f %.1f,%.1f"/>' % (x1, y1, c1x, c1y, c2x, c2y, x2, y2, x2, y2, p1[0], p1[1], p2[0], p2[1])


def svg(w, h, label, inner):
    return '<svg viewBox="0 0 %d %d" role="img" aria-label="%s">%s</svg>' % (w, h, label, inner)


def arrow(x1, y, x2, label='', below=''):
    a = '<line class="ax" x1="%d" y1="%d" x2="%d" y2="%d"/><polygon class="cc" points="%d,%d %d,%d %d,%d"/>' % (x1, y, x2 - 8, y, x2, y, x2 - 9, y - 5, x2 - 9, y + 5)
    if label:
        a += txt((x1 + x2) / 2, y - 8, label, 'sm')
    if below:
        a += txt((x1 + x2) / 2, y + 16, below, 'sm')
    return a


def bar(x, y0, h, w, color):
    y = y0 - h if h > 0 else y0
    return '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="3" style="fill:%s"/>' % (x, y, w, abs(h), color)


# ---- Figure 1: boiling points and hydrogen bonding ----
s = txt(20, 26, 'Same size, very different boiling points', 'ti', 'start')
base = 170; k = 1.0
data = [('butane', '58 g/mol', -0.5, '#64748b'), ('diethyl ether', '74 g/mol', 34.6, '#38bdf8'), ('1-butanol', '74 g/mol', 117.7, '#34d399')]
s += '<line class="ax" x1="40" y1="%d" x2="370" y2="%d"/>' % (base, base)
for i, (nm, f, bp, colr) in enumerate(data):
    x = 56 + i * 110
    s += bar(x, base, bp * k, 60, colr)
    s += txt(x + 30, base - bp * k - 8 if bp > 0 else base - 8, '%.0f °C' % bp if abs(bp) >= 1 else '−0.5 °C', 'sm')
    s += txt(x + 30, base + 18, nm, 'sm') + txt(x + 30, base + 34, f, 'sm')
# H-bond sketch
ox, oy = 430, 100
s += txt(ox, oy, 'O', 'at') + ln(ox + 6, oy - 4, ox + 30, oy - 4) + txt(ox + 38, oy, 'H', 'at')
s += ln(ox - 6, oy - 8, ox - 26, oy - 22) + txt(ox - 34, oy - 24, 'R', 'at')
s += '<line class="b2" stroke-dasharray="3 3" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (ox + 46, oy - 4, ox + 84, oy + 20)
s += txt(ox + 92, oy + 30, 'O', 'at') + ln(ox + 98, oy + 26, ox + 122, oy + 26) + txt(ox + 130, oy + 30, 'H', 'at') + ln(ox + 92, oy + 38, ox + 92, oy + 58) + txt(ox + 92, oy + 72, 'R', 'at')
s += txt(ox + 76, oy + 4, 'H-bond', 'sm', 'start')
s += txt(500, 196, 'Alcohols donate and accept H-bonds;', 'sm') + txt(500, 212, 'ethers only accept (no O–H).', 'sm')
f1 = svg(680, 230, 'Bar chart of boiling points: butane about minus 0.5 degrees, diethyl ether 35 degrees, 1-butanol 118 degrees, and a sketch of a hydrogen bond between two alcohol molecules', s)

# ---- Figure 2: oxidation ladder ----
s = txt(20, 26, 'What an oxidant can do depends on how many H the carbinol carbon has', 'ti', 'start')
rows = [('1°', 'R–CH₂–OH', [('PCC', 'R–CH=O', 'aldehyde'), ('Jones', 'R–COOH', 'acid')]),
        ('2°', 'R₂CH–OH', [('PCC or Jones', 'R₂C=O', 'ketone')]),
        ('3°', 'R₃C–OH', [('PCC or Jones', 'no reaction', 'no C–H to lose')])]
for i, (deg, start, steps) in enumerate(rows):
    y = 76 + i * 60
    s += txt(40, y + 5, deg, 'ti') + txt(120, y + 5, start, 'at')
    x = 180
    for lab, prod, note in steps:
        s += arrow(x, y, x + 100, lab)
        s += txt(x + 160, y + 5, prod, 'at') + txt(x + 160, y + 22, note, 'sm')
        x += 220
s += txt(340, 254, 'PCC stops at the aldehyde (no water); Jones (CrO₃, H₂SO₄, H₂O) goes on to the acid.', 'sm')
f2 = svg(680, 266, 'Three rows: a primary alcohol oxidized to an aldehyde by PCC and to a carboxylic acid by Jones reagent; a secondary alcohol to a ketone; a tertiary alcohol does not react', s)

# ---- Figure 3: Williamson disconnections ----
s = txt(20, 26, 'Williamson ether synthesis: choose the side that can do S<tspan baseline-shift="sub" font-size="9">N</tspan>2', 'ti', 'start')
s += txt(30, 80, '(CH₃)₃C–O⁻  +  CH₃–I', 'at', 'start') + arrow(232, 75, 302, 'S<tspan baseline-shift="sub" font-size="8">N</tspan>2') + txt(312, 80, '(CH₃)₃C–O–CH₃', 'at', 'start') + txt(470, 80, '✓ methyl halide, no hindrance', 'sm', 'start')
s += txt(30, 150, 'CH₃–O⁻  +  (CH₃)₃C–Br', 'at', 'start') + arrow(232, 145, 302, 'E2') + txt(312, 150, '(CH₃)₂C=CH₂', 'at', 'start') + txt(470, 150, '✗ 3° halide: the base eliminates', 'sm', 'start')
s += txt(340, 208, 'Same ether, two possible disconnections. Put the bulky group on the alkoxide', 'sm') + txt(340, 224, 'and the small group (methyl or 1°) on the halide.', 'sm')
f3 = svg(680, 240, 'Two routes to tert-butyl methyl ether: tert-butoxide with methyl iodide gives the ether by SN2; methoxide with tert-butyl bromide gives isobutylene by E2 instead', s)

# ---- Figure 4: epoxide opening, base vs acid ----
s = txt(20, 26, 'Opening an unsymmetrical epoxide: base vs acid', 'ti', 'start')
cx, cy = 340, 120
C1, C2, O = (cx - 28, cy + 20), (cx + 28, cy + 20), (cx, cy - 22)
s += ln(*C1, *C2) + ln(*C1, *O) + ln(*C2, *O) + txt(O[0], O[1] - 4, 'O', 'at')
s += ln(C2[0], C2[1], C2[0] + 28, C2[1] - 14) + ln(C2[0], C2[1], C2[0], C2[1] + 28)
s += txt(C2[0] + 36, C2[1] - 12, 'CH₃', 'sm', 'start') + txt(C2[0], C2[1] + 42, 'CH₃', 'sm') + txt(C1[0] - 10, C1[1] - 6, 'CH₂', 'sm', 'end')
s += txt(160, 168, 'CH₃O⁻', 'at') + curved(176, 160, 220, 170, 280, 160, C1[0] - 2, C1[1] + 4)
s += txt(540, 150, 'CH₃OH', 'at') + curved(514, 146, 470, 150, 420, 150, C2[0] + 10, C2[1] + 2)
s += txt(420, cy - 30, 'H⁺ on O first', 'sm', 'start')
s += txt(140, 214, 'basic: Nu hits the less hindered CH₂', 'sm') + txt(140, 230, '→ HO–C(CH₃)₂–CH₂–OCH₃', 'sm')
s += txt(540, 214, 'acidic: Nu hits the more substituted C', 'sm') + txt(540, 230, '→ CH₃O–C(CH₃)₂–CH₂–OH', 'sm')
f4 = svg(680, 244, '2,2-dimethyloxirane in the centre; on the left methoxide attacks the unhindered CH2 carbon under basic conditions, on the right methanol attacks the substituted carbon of the protonated epoxide under acidic conditions', s)

html = f'''<p>Alcohols (R–OH) and ethers (R–O–R′) are the two families built around an sp<sup>3</sup> oxygen. Alcohols are everywhere in synthesis because the OH group can be turned into almost anything: oxidised to aldehydes, ketones and acids, swapped for a halide, made into a good leaving group, or deprotonated into a strong nucleophile. Ethers, by contrast, are prized for doing almost nothing, which makes them good solvents, until they are strained into a three-membered ring: epoxides are among the most useful reactive intermediates in the course. This chapter covers what makes these compounds behave as they do and the standard reactions that make and transform them.</p>
<p>By the end you should be able to rank boiling points and acidities, predict oxidation and reduction products, convert OH into a leaving group with the right stereochemistry, plan a Williamson ether synthesis, and predict which carbon of an epoxide a nucleophile attacks.</p>

<h3>1. Structure, hydrogen bonding and physical properties</h3>
<p>Classify an alcohol by the carbon carrying the OH (the <b>carbinol carbon</b>): methanol has none, a <b>1°</b> alcohol’s carbinol carbon is bonded to one other carbon, <b>2°</b> to two, <b>3°</b> to three. The class decides oxidation and substitution behaviour.</p>
<p>The O–H bond lets alcohols <b>donate</b> hydrogen bonds as well as accept them, so they stick to each other far more strongly than alkanes or ethers of the same size (Figure 1). That is why 1-butanol boils over 80 °C higher than diethyl ether, its isomer. Ethers have a lone-pair oxygen but no O–H, so they only accept H-bonds: they boil like alkanes but dissolve in water a little and dissolve many polar organics well. Small alcohols (methanol to propanol) mix with water completely; solubility falls as the hydrocarbon part grows.</p>
<figure class="lf">{f1}<figcaption><b>Figure 1.</b> Three compounds with nearly the same size. Only 1-butanol can donate an H-bond (O–H···O), and it boils far higher. The ether’s polar C–O bonds help a little; the alkane has only weak dispersion forces.</figcaption></figure>
<p><b>Acidity.</b> Alcohols are about as acidic as water (pK<sub>a</sub> 15.5 to 18). Strong bases such as NaH or Na metal convert them fully into <b>alkoxides</b> RO<sup>−</sup>, which are strong bases and good nucleophiles. Bulky groups make an alcohol slightly <i>less</i> acidic in solution (the alkoxide is harder to solvate), so the order is CH<sub>3</sub>OH &gt; 1° &gt; 2° &gt; 3°. Electron-withdrawing groups nearby (CF<sub>3</sub>CH<sub>2</sub>OH, pK<sub>a</sub> 12.4) make them more acidic.</p>

<h3>2. Oxidation of alcohols</h3>
<table><tr><th>Alcohol</th><th>PCC or DMP (CH<sub>2</sub>Cl<sub>2</sub>)</th><th>Na<sub>2</sub>Cr<sub>2</sub>O<sub>7</sub> / H<sub>2</sub>SO<sub>4</sub> (Jones), KMnO<sub>4</sub></th></tr>
<tr><td>1°</td><td>aldehyde</td><td>carboxylic acid</td></tr><tr><td>2°</td><td>ketone</td><td>ketone</td></tr><tr><td>3°</td><td>no reaction</td><td>no reaction</td></tr></table>
<p>Oxidation removes the O–H hydrogen and one C–H hydrogen from the carbinol carbon and forms C=O. A 3° alcohol has no C–H on that carbon, so it cannot be oxidised this way. A 1° alcohol gives an aldehyde first; in water the aldehyde adds water to form a hydrate, which is oxidised again to the acid. That is why <b>PCC</b> or <b>Dess–Martin periodinane (DMP)</b>, used in dry CH<sub>2</sub>Cl<sub>2</sub>, stop at the aldehyde, while aqueous chromic acid (Jones) or KMnO<sub>4</sub> go all the way (Figure 2).</p>
<figure class="lf">{f2}<figcaption><b>Figure 2.</b> The oxidation ladder. Count the H atoms on the carbinol carbon: two (1°) allow two steps, one (2°) allows one step, none (3°) allows none.</figcaption></figure>

<h3>3. Making alcohols by reduction</h3>
<ul><li><b>NaBH<sub>4</sub></b> (in methanol or ethanol): aldehydes → 1° alcohols; ketones → 2° alcohols. It is mild and ignores esters, acids and amides.</li>
<li><b>LiAlH<sub>4</sub></b> (in ether, then H<sub>3</sub>O<sup>+</sup> workup): does all of that and also reduces esters to two alcohols and carboxylic acids to 1° alcohols. It reacts violently with water, so never in a protic solvent.</li></ul>
<p>Both deliver hydride (H<sup>−</sup>) to the carbonyl carbon; the oxygen picks up a proton in workup. Reducing a ketone with a new stereocentre gives a racemic mixture unless something in the molecule biases one face. Grignard additions to carbonyls, which build alcohols with new C–C bonds, are covered with carbonyl chemistry.</p>

<h3>4. Making OH a leaving group</h3>
<p>HO<sup>−</sup> is a poor leaving group (strong base). Every substitution of an alcohol therefore begins by converting OH into something better:</p>
<ul><li><b>HX</b>: protonation gives R–OH<sub>2</sub><sup>+</sup>, which loses water. 3° and 2° alcohols react through carbocations (S<sub>N</sub>1, with possible rearrangement); 1° alcohols react by S<sub>N</sub>2.</li>
<li><b>PBr<sub>3</sub></b> (→ RBr) and <b>SOCl<sub>2</sub>, pyridine</b> (→ RCl): best for 1° and 2° alcohols; S<sub>N</sub>2 with <b>inversion</b> at the carbinol carbon and no rearrangement.</li>
<li><b>TsCl, pyridine</b> (→ R–OTs, a tosylate): the O–H, not the C–O bond, reacts, so the configuration is <b>retained</b>. The tosylate then reacts with nucleophiles like an alkyl halide (S<sub>N</sub>2, inversion) or with strong bases (E2).</li></ul>
<p>So tosylation followed by S<sub>N</sub>2 gives net inversion, while PBr<sub>3</sub> also inverts. To retain the original configuration overall, use two S<sub>N</sub>2 steps.</p>

<h3>5. Protecting groups</h3>
<p>An OH group’s acidic proton destroys Grignard reagents and strong bases. If a molecule needs such a reagent elsewhere, temporarily mask the OH as a <b>silyl ether</b>: TBSCl (tert-butyldimethylsilyl chloride) with imidazole gives R–O–TBS, which survives bases, nucleophiles, Grignard reagents, and most oxidants. Fluoride (TBAF) removes it at the end, because the Si–F bond is extremely strong.</p>

<h3>6. Ethers: Williamson synthesis and cleavage</h3>
<p>The <b>Williamson ether synthesis</b> is an S<sub>N</sub>2 reaction: an alkoxide attacks an alkyl halide (or tosylate). Because S<sub>N</sub>2 needs an unhindered carbon and alkoxides are strong bases, the halide must be methyl or 1°. When planning, look at both C–O bonds of the target and choose the disconnection that puts the bulky group on the alkoxide (Figure 3). Aryl halides do not react (no backside attack on an sp<sup>2</sup> carbon), but phenoxides are excellent nucleophiles, so aryl alkyl ethers are made from ArO<sup>−</sup> + R–X.</p>
<figure class="lf">{f3}<figcaption><b>Figure 3.</b> Two disconnections of the same ether. Only one works: with a 3° halide the alkoxide acts as a base, and E2 wins.</figcaption></figure>
<p>Ethers are unreactive toward bases, nucleophiles, oxidants and reductants, which is why diethyl ether and THF are standard solvents (THF also dissolves Grignard reagents by coordinating Mg). Strong acids HBr and HI <b>cleave</b> them: protonate the oxygen, then halide attacks by S<sub>N</sub>2 at the less hindered carbon (or S<sub>N</sub>1 if one side is 3°). With excess acid both sides end as alkyl halides.</p>

<h3>7. Epoxides</h3>
<p>An epoxide (oxirane) is a three-membered cyclic ether. Its 60° angles make it strained by about 110 kJ/mol, so it opens readily, which makes it far more reactive than other ethers. Make epoxides from alkenes with <b>mCPBA</b> (syn, alkene geometry kept), or from a <b>halohydrin</b> with NaOH (the alkoxide does an intramolecular S<sub>N</sub>2 on the neighbouring C–X, anti).</p>
<p>The regiochemistry of opening depends on conditions (Figure 4):</p>
<ul><li><b>Basic or strong nucleophile</b> (RO<sup>−</sup>, HO<sup>−</sup>, CN<sup>−</sup>, RMgX, LiAlH<sub>4</sub>): pure S<sub>N</sub>2, so the nucleophile attacks the <b>less substituted</b> carbon.</li>
<li><b>Acidic</b> (H<sub>3</sub>O<sup>+</sup>, ROH/H<sup>+</sup>, HX): the oxygen is protonated first and the C–O bonds loosen. The more substituted carbon carries more of the developing positive charge, so the weak nucleophile attacks <b>there</b>, still from the back side.</li></ul>
<p>Both are backside attacks, so the new group and the OH end up <b>anti</b>: cyclohexene oxide and water give trans-1,2-cyclohexanediol, the stereochemical opposite of OsO<sub>4</sub> dihydroxylation.</p>
<figure class="lf">{f4}<figcaption><b>Figure 4.</b> Base: the strong nucleophile cannot wait for help and goes to the unhindered carbon. Acid: protonation makes the substituted carbon partly cationic, and the weak nucleophile goes there. The two conditions give constitutional isomers.</figcaption></figure>

<h3>8. Worked examples</h3>
<div class="lx"><b>Example 1 · Boiling points.</b> Rank pentane, 1-butanol and diethyl ether (all about 72–74 g/mol). <p>Only the alcohol donates H-bonds: 1-butanol (118 °C) &gt; diethyl ether (35 °C) ≈ pentane (36 °C). The ether and alkane are close because neither can H-bond to itself.</p></div>
<div class="lx"><b>Example 2 · Choosing an oxidant.</b> Give the product of 1-butanol with PCC, 1-butanol with Jones reagent, 2-butanol with Jones, and 2-methyl-2-propanol with Jones. <p>Butanal; butanoic acid; 2-butanone; no reaction (3°).</p></div>
<div class="lx"><b>Example 3 · Which reducing agent?</b> Methyl 4-oxopentanoate (a ketone and an ester) is treated with (a) NaBH<sub>4</sub>, (b) LiAlH<sub>4</sub> then H<sub>3</sub>O<sup>+</sup>. <p>(a) Only the ketone is reduced: methyl 4-hydroxypentanoate. (b) Both: pentane-1,4-diol plus methanol from the ester’s OCH<sub>3</sub>.</p></div>
<div class="lx"><b>Example 4 · Inverting an alcohol.</b> How do you turn (R)-2-butanol into (S)-2-butanol? <p>TsCl, pyridine gives (R)-2-butyl tosylate (retention). Then NaOH in DMSO (S<sub>N</sub>2, inversion) gives <b>(S)-2-butanol</b>. A strong, bulky base would instead give E2 alkenes; keep the nucleophile unhindered.</p></div>
<div class="lx"><b>Example 5 · Planning a Williamson synthesis.</b> Make ethyl isopropyl ether. <p>Disconnection 1: (CH<sub>3</sub>)<sub>2</sub>CHO<sup>−</sup> + CH<sub>3</sub>CH<sub>2</sub>Br (1° halide, good). Disconnection 2: CH<sub>3</sub>CH<sub>2</sub>O<sup>−</sup> + (CH<sub>3</sub>)<sub>2</sub>CHBr (2° halide, E2 competes). Choose the first: NaH with 2-propanol, then bromoethane.</p></div>
<div class="lx"><b>Example 6 · Epoxide regiochemistry.</b> 2,2-dimethyloxirane is opened (a) with NaOCH<sub>3</sub> in CH<sub>3</sub>OH, (b) with CH<sub>3</sub>OH and a trace of H<sub>2</sub>SO<sub>4</sub>. <p>(a) Methoxide attacks CH<sub>2</sub>: <b>1-methoxy-2-methyl-2-propanol</b>. (b) Methanol attacks the 3° carbon: <b>2-methoxy-2-methyl-1-propanol</b> (Figure 4).</p></div>
<div class="lx"><b>Example 7 · Anti diol vs syn diol.</b> Cyclohexene is converted to a 1,2-diol (a) with OsO<sub>4</sub>, NMO, (b) with mCPBA, then H<sub>3</sub>O<sup>+</sup>. <p>(a) cis-1,2-cyclohexanediol (syn addition). (b) The epoxide is opened from the back side: trans-1,2-cyclohexanediol (racemic).</p></div>
<div class="lx"><b>Example 8 · A protecting group in action.</b> 4-Bromo-1-butanol must be turned into a Grignard reagent and added to acetone. Why does it fail directly, and how do you fix it? <p>The Grignard would be destroyed by the molecule’s own O–H. Protect: TBSCl, imidazole. Then Mg, ether; acetone; H<sub>3</sub>O<sup>+</sup> workup; finally TBAF removes TBS to give 5-methylhexane-1,5-diol.</p></div>
<div class="lx"><b>Example 9 · Ether cleavage.</b> Predict the products of methyl tert-butyl ether with excess HI. <p>Protonation, then the 3° side leaves as a cation (S<sub>N</sub>1): tert-butyl iodide and methanol, which excess HI turns into methyl iodide.</p></div>

<h3>9. Common mistakes</h3>
<ul><li>Oxidising a 3° alcohol. There is no H on the carbinol carbon to remove.</li>
<li>Using Jones reagent when the aldehyde is wanted. Use PCC or DMP.</li>
<li>Assuming NaBH<sub>4</sub> reduces esters. It does not; LiAlH<sub>4</sub> does.</li>
<li>Getting the stereochemistry of tosylation wrong: making the tosylate retains configuration; the next S<sub>N</sub>2 inverts.</li>
<li>Planning a Williamson synthesis with a 2° or 3° halide, or with an aryl halide.</li>
<li>Opening an epoxide at the same carbon under acid and base. Base: less substituted; acid: more substituted.</li>
<li>Drawing epoxide openings syn. They are backside (anti) attacks.</li></ul>

<h3>10. Check yourself</h3>
<ul><li>Why does ethanol (46 g/mol) boil at 78 °C while dimethyl ether (46 g/mol) boils at −24 °C?</li>
<li>Give a reagent to make cyclohexanone from cyclohexanol, and one to make hexanal from 1-hexanol.</li>
<li>Propose a synthesis of (S)-2-bromobutane from (S)-2-butanol. (Hint: PBr<sub>3</sub> alone gives the R bromide. Every S<sub>N</sub>2 step inverts, so plan an even number of them.)</li>
<li>Which product forms from 1,2-epoxypropane with NaCN, and which with HBr?</li>
<li>Why is THF a good solvent for Grignard reagents but ethanol is not?</li></ul>

<h3>Summary</h3>
<ul><li>Alcohols H-bond (donor and acceptor) and boil far higher than ethers or alkanes of similar size; pK<sub>a</sub> about 16; NaH makes alkoxides.</li>
<li>Oxidation: 1° → aldehyde (PCC, DMP) or acid (Jones, KMnO<sub>4</sub>); 2° → ketone; 3° no reaction. Reduction: NaBH<sub>4</sub> for aldehydes and ketones; LiAlH<sub>4</sub> also for esters and acids.</li>
<li>OH → leaving group: HX (S<sub>N</sub>1 or S<sub>N</sub>2), PBr<sub>3</sub> and SOCl<sub>2</sub> (inversion), TsCl (retention, then the tosylate reacts like a halide).</li>
<li>Silyl ethers (TBS) protect OH from bases and Grignard reagents; TBAF removes them.</li>
<li>Williamson: alkoxide + methyl or 1° halide. Ethers are inert except to HBr/HI.</li>
<li>Epoxides: made by mCPBA or halohydrin + base; opened anti, at the less substituted carbon under basic conditions and at the more substituted carbon under acidic conditions.</li></ul>
'''

open('ch8.html', 'w').write(html)
print('ch8.html', len(html), 'chars')
