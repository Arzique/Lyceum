# builds ch9.html: expanded Chapter 9 lesson of Kekule (Spectroscopy: MS, IR, NMR). Run from this folder.
from ch_helpers import *

SKY, GRN, AMB, PNK, VIO, GRY = '#38bdf8', '#34d399', '#fbbf24', '#fb7185', '#a78bfa', '#94a3b8'


def svg(w, h, label, inner):
    return '<svg viewBox="0 0 %d %d" role="img" aria-label="%s">%s</svg>' % (w, h, label, inner)


def rect(x, y, w, h, color, op=1.0, rx=3):
    return '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%d" style="fill:%s;fill-opacity:%.2f"/>' % (x, y, w, h, rx, color, op)


def vline(x, y1, y2, color, w=2.4):
    return '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" style="stroke:%s;stroke-width:%.1f"/>' % (x, y1, x, y2, color, w)


def ctx(x, y, t, color, anchor='middle', size=12, bold=False):
    return '<text x="%.1f" y="%.1f" text-anchor="%s" style="fill:%s;font-size:%dpx;%s">%s</text>' % (x, y, anchor, color, size, 'font-weight:700' if bold else '', t)


# ---- Figure 1: mass spectrum of 1-bromopropane ----
s = txt(20, 26, 'Mass spectrum of 1-bromopropane, CH<tspan baseline-shift="sub" font-size="75%">3</tspan>CH<tspan baseline-shift="sub" font-size="75%">2</tspan>CH<tspan baseline-shift="sub" font-size="75%">2</tspan>Br', 'ti', 'start')
X0, W, base, H = 60, 590, 200, 140
X = lambda m: X0 + (m - 20) / 110 * W
s += ln(X0, base, X0 + W, base, 'ax') + ln(X0, base, X0, base - H - 6, 'ax')
for m in range(20, 131, 10):
    s += ln(X(m), base, X(m), base + 4, 'ax') + txt(X(m), base + 16, str(m), 'sm')
s += txt(X0 + W / 2, base + 32, 'm/z', 'sm')
for v in (0, 50, 100):
    s += txt(X0 - 6, base - H * v / 100 + 4, str(v), 'sm', 'end')
s += txt(X0 - 34, base - H / 2, '%', 'sm')
peaks = [(27, 38, GRY), (29, 30, GRY), (39, 12, GRY), (41, 18, GRY), (42, 8, GRY), (43, 100, AMB), (122, 46, SKY), (124, 45, SKY)]
for m, v, c in peaks:
    s += vline(X(m), base, base - H * v / 100, c, 3)
s += ctx(X(43) + 8, base - H + 10, '43: C<tspan baseline-shift="sub" font-size="75%">3</tspan>H<tspan baseline-shift="sub" font-size="75%">7</tspan><tspan baseline-shift="super" font-size="75%">+</tspan> (base peak, M − Br)', AMB, 'start')
s += ctx(X(122) - 8, base - H * 0.46 - 8, 'M<tspan baseline-shift="super" font-size="75%">+</tspan> 122', SKY, 'end')
s += ctx(X(124) + 6, base - H * 0.45 - 8, '124', SKY, 'start')
s += ctx(X(124) + 4, base - H * 0.46 - 30, 'M : M+2 ≈ 1 : 1 → one Br', SKY, 'end')
f1 = svg(680, 248, 'A bar-graph mass spectrum of 1-bromopropane: a base peak at m/z 43 for the propyl cation, and two nearly equal peaks at 122 and 124 for the molecular ions containing bromine-79 and bromine-81', s)

# ---- Figure 2: IR correlation chart ----
s = txt(20, 26, 'Where the important IR bands fall', 'ti', 'start')
X0, W = 40, 600
X = lambda v: X0 + (4000 - v) / 3500 * W
top, rowh = 44, 22
rows = [('O–H alcohol (strong, broad)', 3200, 3550, SKY), ('O–H carboxylic acid (very broad)', 2500, 3300, SKY), ('N–H amine, amide', 3300, 3500, VIO),
        ('C–H sp, sp², sp³ (≡C–H 3300; =C–H &gt; 3000; C–H &lt; 3000)', 2850, 3310, GRY), ('aldehyde C–H (two weak, 2720 and 2820)', 2700, 2840, GRY),
        ('C≡C, C≡N', 2100, 2260, GRN), ('C=O (strong, sharp)', 1650, 1780, PNK), ('C=C alkene; aromatic C=C', 1450, 1680, AMB)]
fp_top = top - 6
s += rect(X(1500), top + len(rows) * rowh + 2, X(500) - X(1500), 10, GRY, 0.35, 0)
s += txt((X(1500) + X(500)) / 2, top + len(rows) * rowh + 26, 'fingerprint region (below 1500)', 'sm')
for i, (lab, lo, hi, c) in enumerate(rows):
    y = top + i * rowh
    s += rect(X(hi), y, X(lo) - X(hi), 14, c, 0.85)
    if X(lo) + 8 + len(lab) * 5.6 < 670:
        s += txt(X(lo) + 8, y + 11, lab, 'sm', 'start')
    else:
        s += txt(X(hi) - 8, y + 11, lab, 'sm', 'end')
ya = top + len(rows) * rowh + 38
s += ln(X0, ya, X0 + W, ya, 'ax')
for v in (4000, 3500, 3000, 2500, 2000, 1500, 1000, 500):
    s += ln(X(v), ya, X(v), ya + 4, 'ax') + txt(X(v), ya + 16, str(v), 'sm')
s += txt(X0 + W / 2, ya + 32, 'wavenumber (cm⁻¹), high energy on the left', 'sm')
f2 = svg(680, ya + 42, 'A chart along a wavenumber axis from 4000 to 500 per centimetre showing where O–H, N–H, C–H, triple-bond, carbonyl and C=C bands appear, with the fingerprint region below 1500 shaded', s)

# ---- Figure 3: 1H chemical shift chart ----
s = txt(20, 26, 'Typical ¹H chemical shifts', 'ti', 'start')
X0, W = 40, 600
X = lambda d: X0 + (12 - d) / 12 * W
rows = [('C–H alkyl', 0.9, 1.8, GRY), ('H–C–C=O, H–C–C=C, ArC–H', 2.0, 2.7, GRN), ('H–C–O, H–C–X, H–C–N', 3.2, 4.5, SKY), ('=C–H vinyl', 4.5, 6.5, AMB),
        ('Ar–H aromatic', 6.5, 8.2, VIO), ('H–C=O aldehyde', 9.4, 10.2, PNK), ('O=C–O–H acid', 10.5, 12.0, PNK), ('O–H, N–H (variable, broad)', 1.0, 5.5, GRY)]
for i, (lab, lo, hi, c) in enumerate(rows):
    y = 44 + i * 22
    s += rect(X(hi), y, X(lo) - X(hi), 14, c, 0.85 if i < 7 else 0.35)
    if X(lo) + 8 + len(lab) * 5.6 < 670:
        s += txt(X(lo) + 8, y + 11, lab, 'sm', 'start')
    else:
        s += txt(X(hi) - 8, y + 11, lab, 'sm', 'end')
ya = 44 + len(rows) * 22 + 10
s += ln(X0, ya, X0 + W, ya, 'ax')
for d in range(12, -1, -1):
    s += ln(X(d), ya, X(d), ya + 4, 'ax') + txt(X(d), ya + 16, str(d), 'sm')
s += txt(X0 + W / 2, ya + 32, 'δ (ppm): downfield, deshielded ←    → upfield, shielded', 'sm')
f3 = svg(680, ya + 42, 'A chemical-shift chart from 12 to 0 ppm: alkyl hydrogens near 1, hydrogens next to carbonyls near 2 to 2.5, next to oxygen or halogen 3.3 to 4.5, vinyl 4.5 to 6.5, aromatic 6.5 to 8, aldehyde 9.5 to 10, carboxylic acid 10.5 to 12', s)

# ---- Figure 4: 1H NMR of ethyl acetate ----
s = txt(20, 26, '¹H NMR of ethyl acetate, CH<tspan baseline-shift="sub" font-size="75%">3</tspan>CO<tspan baseline-shift="sub" font-size="75%">2</tspan>CH<tspan baseline-shift="sub" font-size="75%">2</tspan>CH<tspan baseline-shift="sub" font-size="75%">3</tspan> (simulated)', 'ti', 'start')
X0, W, base = 50, 600, 196
X = lambda d: X0 + (5 - d) / 5 * W
s += ln(X0, base, X0 + W, base, 'ax')
for d in range(5, -1, -1):
    s += ln(X(d), base, X(d), base + 4, 'ax') + txt(X(d), base + 16, str(d), 'sm')
s += txt(X0 + W / 2, base + 32, 'δ (ppm)', 'sm')
k, sp = 36, 0.045
def mult(d0, nH, pas, color):
    tot = sum(pas); out = ''; n = len(pas)
    for i, p in enumerate(pas):
        d = d0 + (i - (n - 1) / 2) * sp
        out += vline(X(d), base, base - k * nH * p / tot * (2.2 if n > 1 else 1), color, 2)
    return out
s += mult(4.12, 2, [1, 3, 3, 1], SKY) + mult(2.05, 3, [1], AMB) + mult(1.26, 3, [1, 2, 1], GRN)
s += ctx(X(4.12), base - 96, 'quartet, 2H', SKY) + ctx(X(4.12), base - 80, 'δ 4.1 (O–CH<tspan baseline-shift="sub" font-size="75%">2</tspan>)', SKY)
s += ctx(X(2.05), base - 124, 'singlet, 3H', AMB) + ctx(X(2.05), base - 140, 'δ 2.0 (O=C–CH<tspan baseline-shift="sub" font-size="75%">3</tspan>)', AMB)
s += ctx(X(1.26) + 16, base - 60, 'triplet, 3H', GRN, 'start') + ctx(X(1.26) + 16, base - 44, 'δ 1.3 (C–CH<tspan baseline-shift="sub" font-size="75%">3</tspan>)', GRN, 'start')
s += txt(255, 60, 'n neighbours → n + 1 lines', 'sm', 'middle')
for r, row in enumerate(['1', '1  1', '1  2  1', '1  3  3  1']):
    s += txt(255, 78 + r * 14, row, 'sm', 'middle')
f4 = svg(680, 238, 'A simulated proton NMR spectrum of ethyl acetate: a quartet for two hydrogens at 4.1 ppm, a singlet for three hydrogens at 2.0 ppm and a triplet for three hydrogens at 1.3 ppm, with Pascal triangle rows beside it', s)

html = f'''<p>Spectroscopy is how chemists find out what they have made. Each method asks the molecule a different question. <b>Mass spectrometry (MS)</b> weighs it and its fragments. <b>Infrared (IR)</b> spectroscopy shows which bonds vibrate, and so which functional groups are present. <b>Nuclear magnetic resonance (NMR)</b> maps the carbon–hydrogen framework: how many kinds of H and C there are, what they are next to, and how they are connected. Used together with the molecular formula, they almost always pin down a structure.</p>
<p>By the end you should be able to compute degrees of unsaturation, read the molecular ion and isotope pattern from a mass spectrum, name the functional group from a few IR bands, predict the number of signals, shifts, integrations and splitting in <sup>1</sup>H NMR, count <sup>13</sup>C signals, and put all of it together into a structure.</p>

<h3>1. First step: degrees of unsaturation</h3>
<p>Before looking at any spectrum, use the molecular formula. Each ring or π bond removes two hydrogens from the saturated formula C<sub>n</sub>H<sub>2n+2</sub>. The <b>degrees of unsaturation</b> (DoU, also called the index of hydrogen deficiency) count rings plus π bonds:</p>
<p style="text-align:center"><b>DoU = (2C + 2 + N − H − X) / 2</b></p>
<p>Count halogens (X) like hydrogens, add one for each nitrogen, and ignore oxygen and sulfur. One DoU: one ring or one double bond (C=C or C=O). Two: a triple bond, two double bonds, or rings. Four or more with six or more carbons: suspect a benzene ring (three C=C plus one ring).</p>

<h3>2. Mass spectrometry</h3>
<p>In electron-impact MS a high-energy electron knocks one electron out of the molecule, giving the radical cation <b>M<sup>+•</sup></b>, the <b>molecular ion</b>. Its m/z (mass over charge, with charge 1) is the molecular mass. Many molecular ions fall apart; the fragments that carry the charge give the other peaks. The tallest peak, the <b>base peak</b>, is set to 100% and is often a particularly stable cation.</p>
<figure class="lf">{f1}<figcaption><b>Figure 1.</b> The two molecular-ion peaks, 122 and 124, are the same molecule with <sup>79</sup>Br and <sup>81</sup>Br, which are almost equally common. Losing the Br atom leaves the propyl cation, m/z 43, the base peak.</figcaption></figure>
<ul><li><b>Isotope patterns.</b> Chlorine is <sup>35</sup>Cl : <sup>37</sup>Cl ≈ 3 : 1, so one Cl gives M and M+2 peaks in a 3 : 1 ratio. Bromine is about 1 : 1, so one Br gives two nearly equal peaks two units apart (Figure 1). Each carbon has a 1.1% chance of being <sup>13</sup>C, so the M+1 peak is about 1.1% × (number of C) of the M peak.</li>
<li><b>Nitrogen rule.</b> An odd molecular mass means an odd number of nitrogens; an even mass means zero or an even number.</li>
<li><b>Common losses</b> from M: 15 (CH<sub>3</sub>), 18 (H<sub>2</sub>O, typical of alcohols), 29 (C<sub>2</sub>H<sub>5</sub> or CHO), 31 (OCH<sub>3</sub>), 45 (CO<sub>2</sub>H). Cleavage next to a carbonyl gives an acylium ion R–C≡O<sup>+</sup> (m/z 43 for CH<sub>3</sub>CO<sup>+</sup>), and cleavage beside a heteroatom or at a branch gives the more stable cation.</li>
<li><b>High-resolution MS</b> measures the mass to four decimals, which distinguishes formulas with the same nominal mass (C<sub>2</sub>H<sub>4</sub>O 44.0262 versus CO<sub>2</sub> 43.9898).</li></ul>

<h3>3. Infrared spectroscopy</h3>
<p>Bonds vibrate like springs, and each absorbs infrared light at a frequency set by the bond strength and the masses of the atoms. Positions are given as <b>wavenumbers</b> (cm<sup>−1</sup>, higher means more energy). Stronger bonds and lighter atoms absorb at higher wavenumber: C≡C (about 2150) &gt; C=C (1650) &gt; C–C (about 1000), and every X–H stretch is above 2500. A vibration that changes the dipole a lot gives a strong band, which is why C=O and O–H are so easy to see and a symmetric C≡C barely shows.</p>
<figure class="lf">{f2}<figcaption><b>Figure 2.</b> Read the region above 1500 cm<sup>−1</sup> first; it is where the diagnostic bands are. Below 1500, the fingerprint region is unique to each compound but hard to assign band by band.</figcaption></figure>
<ul><li><b>3200–3550, strong and broad:</b> O–H of an alcohol (broad because of hydrogen bonding). N–H is sharper and weaker; a primary amine (NH<sub>2</sub>) shows two spikes, a secondary amine one.</li>
<li><b>2500–3300, very broad, plus C=O near 1710:</b> a carboxylic acid.</li>
<li><b>Just above 3000:</b> C–H on sp<sup>2</sup> carbon (alkene or aromatic). <b>Just below 3000:</b> sp<sup>3</sup> C–H, present in almost every organic compound. <b>A sharp band at 3300 with a weak one near 2120:</b> a terminal alkyne.</li>
<li><b>1650–1780, strong and sharp:</b> C=O. Approximate positions: ester 1735–1750, aldehyde 1725 (plus C–H at 2720 and 2820), ketone 1715, acid 1710, amide 1650–1690. Conjugation with C=C or a ring lowers it by about 20–30.</li></ul>

<h3>4. ¹H NMR: four pieces of information</h3>
<p>In a strong magnetic field, <sup>1</sup>H nuclei absorb radio waves at a frequency that depends slightly on their electronic surroundings. The spectrum gives four things for every set of equivalent hydrogens.</p>
<p><b>(a) Number of signals.</b> Hydrogens that are interchanged by the molecule’s symmetry (or by fast rotation, as in a CH<sub>3</sub> group) are <b>equivalent</b> and give one signal. To test, replace each H in turn with a dummy group Z: if two replacements give the same compound (or enantiomers), the H atoms are equivalent. Diethyl ether has two signals; 1-propanol has four (CH<sub>3</sub>, CH<sub>2</sub>, CH<sub>2</sub>O, OH).</p>
<p><b>(b) Chemical shift (δ, ppm).</b> Electrons around a proton shield it from the field. Electronegative neighbours pull electron density away, <b>deshielding</b> the proton and moving its signal <b>downfield</b> (higher δ). π systems add a second effect: their circulating electrons deshield vinyl, aromatic and aldehyde protons strongly (Figure 3). Effects add: CH<sub>3</sub>Cl 3.1, CH<sub>2</sub>Cl<sub>2</sub> 5.3, CHCl<sub>3</sub> 7.3.</p>
<figure class="lf">{f3}<figcaption><b>Figure 3.</b> Learn these regions and most spectra start to read themselves. The reference, tetramethylsilane (TMS), is at 0. O–H and N–H signals wander with concentration and solvent and are often broad.</figcaption></figure>
<p><b>(c) Integration.</b> The area under a signal is proportional to the number of hydrogens it represents. Integrals give ratios, not absolute numbers, so scale them to fit the molecular formula: ratios 2 : 3 : 3 in a compound with 8 H mean 2H, 3H, 3H.</p>
<p><b>(d) Splitting (multiplicity).</b> A proton’s signal is split by the protons on <b>neighbouring</b> carbons (three bonds away, H–C–C–H) that are not equivalent to it. With <b>n</b> such neighbours the signal has <b>n + 1</b> lines, with intensities from Pascal’s triangle: singlet, doublet, triplet, quartet, quintet and so on. The spacing between the lines is the <b>coupling constant J</b> (in Hz, usually about 7 Hz for alkyl chains), and two protons that split each other show the same J. Protons on O or N usually exchange quickly and appear as singlets that do not split their neighbours. Equivalent protons never split each other: the six H of ethane give one singlet.</p>
<figure class="lf">{f4}<figcaption><b>Figure 4.</b> Ethyl acetate. The CH<sub>2</sub> has three neighbours (the CH<sub>3</sub>) and is a quartet; that CH<sub>3</sub> has two neighbours and is a triplet; the acetyl CH<sub>3</sub> has none and is a singlet. The O–CH<sub>2</sub> is far downfield because it is on oxygen. An ethyl group always shows up as this triplet-plus-quartet pair; an isopropyl group as a 6H doublet plus a 1H septet; a tert-butyl group as a 9H singlet.</figcaption></figure>

<h3>5. ¹³C NMR</h3>
<p><sup>13</sup>C is only 1.1% of carbon, so two <sup>13</sup>C atoms are rarely neighbours and carbon–carbon splitting is not seen. Spectra are normally recorded <b>proton-decoupled</b>, so each set of equivalent carbons gives one sharp line. Integrations are not reliable, so the useful data are the <b>number of signals</b> and their <b>shifts</b>, spread over 0–220 ppm:</p>
<table><tr><th>Carbon</th><th>δ (ppm)</th></tr><tr><td>sp<sup>3</sup> C (alkyl)</td><td>10–50</td></tr><tr><td>C–O, C–N, C–X</td><td>40–80</td></tr><tr><td>C≡C</td><td>65–90</td></tr><tr><td>C=C and aromatic C</td><td>100–150</td></tr><tr><td>C=O of ester, acid, amide</td><td>160–185</td></tr><tr><td>C=O of aldehyde, ketone</td><td>190–220</td></tr></table>
<p>A <b>DEPT</b> experiment tells you how many H each carbon carries: DEPT-90 shows only CH; DEPT-135 shows CH and CH<sub>3</sub> up and CH<sub>2</sub> down; carbons with no H are missing from both.</p>

<h3>6. Solving a structure</h3>
<ol><li>From the formula, compute the DoU.</li>
<li>IR: is there O–H, N–H, C=O, C≡C or C≡N? Check sp<sup>2</sup> C–H above 3000.</li>
<li>MS: confirm M, look for Cl or Br patterns and big fragments.</li>
<li><sup>1</sup>H NMR: scale the integrals to the formula; for each signal note δ, number of H and neighbours. Write down the fragments this gives (CH<sub>3</sub>CH<sub>2</sub>–, (CH<sub>3</sub>)<sub>2</sub>CH–, –CH<sub>2</sub>–O–).</li>
<li><sup>13</sup>C NMR: count carbon environments and look for C=O (above 160) and sp<sup>2</sup> carbons.</li>
<li>Join the fragments so that every atom of the formula is used and the DoU is satisfied, then check every signal against the proposed structure.</li></ol>

<h3>7. Worked examples</h3>
<div class="lx"><b>Example 1 · Degrees of unsaturation.</b> Find the DoU of C<sub>5</sub>H<sub>10</sub>O, C<sub>7</sub>H<sub>7</sub>Br and C<sub>4</sub>H<sub>5</sub>N. <p>(10 + 2 − 10)/2 = <b>1</b> (one C=O or C=C, or one ring). (14 + 2 − 7 − 1)/2 = <b>4</b> (likely a benzene ring). (8 + 2 + 1 − 5)/2 = <b>3</b> (for example a C≡N plus a C=C).</p></div>
<div class="lx"><b>Example 2 · Isotope pattern.</b> A mass spectrum shows peaks at m/z 78 and 80 in a 3 : 1 ratio, with a large peak at 43. Suggest a compound. <p>A 3 : 1 pair two units apart means one Cl. 78 − 35 = 43, a C<sub>3</sub>H<sub>7</sub> group. The compound is C<sub>3</sub>H<sub>7</sub>Cl (1- or 2-chloropropane); losing Cl gives the 43 peak.</p></div>
<div class="lx"><b>Example 3 · Nitrogen rule.</b> The molecular ion of an unknown is at m/z 73. What does that tell you? <p>An odd mass means an odd number of N atoms. C<sub>4</sub>H<sub>11</sub>N (73) fits, for example diethylamine or butylamine.</p></div>
<div class="lx"><b>Example 4 · Reading IR.</b> Compound A (C<sub>4</sub>H<sub>8</sub>O) has a strong band at 1715 cm<sup>−1</sup> and nothing above 3000. Compound B (same formula) has a broad band at 3350 and a band at 1645, plus C–H just above 3000. <p>A: a ketone with only sp<sup>3</sup> C–H, <b>2-butanone</b>. B: an alcohol with a C=C (one DoU used by the alkene), for example <b>but-3-en-1-ol</b> or another unsaturated alcohol; NMR would decide which.</p></div>
<div class="lx"><b>Example 5 · Predicting a ¹H spectrum.</b> Predict the <sup>1</sup>H NMR of 2-butanone, CH<sub>3</sub>COCH<sub>2</sub>CH<sub>3</sub>. <p>Three signals: δ 2.1, singlet, 3H (CH<sub>3</sub> on C=O, no neighbours); δ 2.4, quartet, 2H (CH<sub>2</sub> on C=O, three neighbours); δ 1.05, triplet, 3H (CH<sub>3</sub> of the ethyl, two neighbours).</p></div>
<div class="lx"><b>Example 6 · Counting ¹³C signals.</b> How many <sup>13</sup>C signals do 1-propanol, 2-propanol, 2-butanone and para-xylene (1,4-dimethylbenzene) give? <p>1-propanol <b>3</b>; 2-propanol <b>2</b> (the two CH<sub>3</sub> are equivalent); 2-butanone <b>4</b> (C=O near 209); para-xylene <b>3</b> (CH<sub>3</sub>, the two ring C bearing CH<sub>3</sub>, and the four ring CH).</p></div>
<div class="lx"><b>Example 7 · Splitting patterns.</b> Predict the multiplicity of every signal in 2-chloropropane, (CH<sub>3</sub>)<sub>2</sub>CHCl. <p>Two signals. The six CH<sub>3</sub> hydrogens have one neighbour (the CH): a <b>doublet, 6H</b>, near δ 1.5. The CH has six neighbours: a <b>septet, 1H</b>, near δ 4.1 (on the carbon with Cl).</p></div>
<div class="lx"><b>Example 8 · Whole structure.</b> C<sub>4</sub>H<sub>8</sub>O<sub>2</sub>; IR: strong 1740 cm<sup>−1</sup>, no O–H. <sup>1</sup>H NMR: δ 4.1 (quartet, 2H), 2.0 (singlet, 3H), 1.3 (triplet, 3H). <p>DoU = 1, used by the C=O; 1740 with no O–H means an ester. A triplet 3H plus quartet 2H is an ethyl group, and its CH<sub>2</sub> at 4.1 is on oxygen. The 3H singlet at 2.0 is CH<sub>3</sub> on C=O. Structure: <b>ethyl acetate</b>, CH<sub>3</sub>CO<sub>2</sub>CH<sub>2</sub>CH<sub>3</sub> (Figure 4). The isomer methyl propanoate, CH<sub>3</sub>CH<sub>2</sub>CO<sub>2</sub>CH<sub>3</sub>, would show a 3H singlet near 3.7 (OCH<sub>3</sub>) and a quartet near 2.3 instead.</p></div>
<div class="lx"><b>Example 9 · One signal.</b> C<sub>3</sub>H<sub>6</sub>O shows a single <sup>1</sup>H signal (singlet, δ 2.1) and two <sup>13</sup>C signals, one at 206 ppm. <p>DoU = 1; a ketone carbon at 206; all six H equivalent and next to C=O: <b>acetone</b>, (CH<sub>3</sub>)<sub>2</sub>C=O.</p></div>

<h3>8. Common mistakes</h3>
<ul><li>Counting neighbours on the same carbon. Splitting comes from H on <i>adjacent</i> carbons only, and equivalent H never split each other.</li>
<li>Reading integrals as absolute numbers instead of scaling them to the formula.</li>
<li>Calling every band near 3000 an O–H. O–H is broad and centred near 3300; sharp bands at 2850–2960 are just C–H.</li>
<li>Forgetting halogens and nitrogen in the DoU formula.</li>
<li>Taking the base peak for the molecular ion. M is the highest-mass peak of the main cluster (ignoring M+1 and M+2), and it is often small.</li></ul>

<h3>9. Check yourself</h3>
<ul><li>How many <sup>1</sup>H signals does 1-chlorobutane give, and what is the splitting of the CH<sub>2</sub>Cl signal?</li>
<li>A compound C<sub>3</sub>H<sub>6</sub>O<sub>2</sub> shows a very broad IR band from 2500 to 3300 cm<sup>−1</sup> and a band at 1710. What is it?</li>
<li>Which has more <sup>13</sup>C signals, ortho-xylene or para-xylene?</li>
<li>Why is the C=O band of an ester at higher wavenumber than that of an amide?</li>
<li>What is the M : M+2 : M+4 ratio for a compound with two bromine atoms? (Hint: 1 : 2 : 1.)</li></ul>

<h3>Summary</h3>
<ul><li>DoU = (2C + 2 + N − H − X)/2 counts rings plus π bonds. Start every problem with it.</li>
<li>MS: M<sup>+•</sup> gives the mass; Cl gives M : M+2 = 3 : 1, Br 1 : 1; odd M means odd N; look for losses of 15, 18, 29.</li>
<li>IR: O–H broad 3200–3550; acid O–H 2500–3300; C–H above 3000 for sp<sup>2</sup>, below for sp<sup>3</sup>; C≡C, C≡N 2100–2260; C=O strong 1650–1780.</li>
<li><sup>1</sup>H NMR: number of signals (equivalence), shift (electronegative neighbours and π systems move signals downfield), integration (relative H count), splitting (n neighbours → n + 1 lines).</li>
<li><sup>13</sup>C NMR: one line per carbon environment; C=O 160–220, sp<sup>2</sup> 100–150, C–O 40–80, alkyl 10–50. DEPT tells CH, CH<sub>2</sub>, CH<sub>3</sub> apart.</li></ul>
'''

open('ch9.html', 'w').write(html)
print('ch9.html', len(html), 'chars')
