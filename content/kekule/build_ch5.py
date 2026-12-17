# builds ch5.html: expanded Chapter 5 lesson of Kekule (Nucleophilic substitution: SN2 and SN1). Run from this folder.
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


def dotted(x1, y1, x2, y2):
    return '<line class="b2" stroke-dasharray="3 4" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (x1, y1, x2, y2)


def arrow(x1, y, x2, label=''):
    a = '<line class="ax" x1="%d" y1="%d" x2="%d" y2="%d"/><polygon class="cc" points="%d,%d %d,%d %d,%d"/>' % (x1, y, x2 - 8, y, x2, y, x2 - 9, y - 5, x2 - 9, y + 5)
    if label:
        a += txt((x1 + x2) / 2, y - 8, label, 'sm')
    return a


# ---- Figure 1: SN2 with inversion ----
s = txt(20, 26, 'SN2: backside attack, one step, inversion', 'ti', 'start')
cy = 130
# reactant: HO- and (R)-2-bromobutane, groups leaning toward the nucleophile
s += txt(52, cy + 5, 'HO', 'at') + txt(70, cy - 6, '−', 'ti', 'start') + txt(52, cy - 10, '··', 'ti')
C = (200, cy)
s += ln(C[0], C[1], 252, cy) + txt(268, cy + 5, 'Br', 'at')
s += ln(C[0], C[1], 178, 92) + txt(172, 84, 'H', 'at')
s += tri(C[0], C[1], 172, 168) + txt(166, 186, 'CH₃', 'at', 'end')
s += dash(C[0], C[1], 212, 176) + txt(222, 194, 'C₂H₅', 'at')
s += curved(80, cy + 4, 115, cy + 20, 160, cy + 18, C[0] - 9, cy + 4)
s += curved(228, cy - 4, 236, cy - 40, 262, cy - 36, 268, cy - 12)
# transition state
X = 400
s += '<text class="big" x="%d" y="%d">[</text><text class="big" x="%d" y="%d">]</text>' % (X - 100, cy + 12, X + 90, cy + 12)
s += txt(X - 66, cy + 5, 'HO', 'at') + txt(X - 66, cy - 12, 'δ−', 'sm') + dotted(X - 50, cy, X - 6, cy) + dotted(X + 6, cy, X + 44, cy)
s += txt(X + 58, cy + 5, 'Br', 'at') + txt(X + 58, cy - 12, 'δ−', 'sm')
s += ln(X, cy, X, cy - 40) + txt(X, cy - 48, 'H', 'at') + tri(X, cy, X - 22, cy + 34) + txt(X - 26, cy + 52, 'CH₃', 'at', 'end') + dash(X, cy, X + 22, cy + 34) + txt(X + 26, cy + 52, 'C₂H₅', 'at', 'start')
s += txt(X + 102, cy - 18, '‡', 'ti')
s += txt(X, 222, 'carbon is five-coordinate for an instant', 'sm')
# product: groups now lean the other way
P = (600, cy)
s += txt(530, cy + 5, 'HO', 'at') + ln(546, cy, P[0], cy)
s += ln(P[0], cy, 622, 92) + txt(628, 84, 'H', 'at')
s += tri(P[0], cy, 628, 168) + txt(634, 186, 'CH₃', 'at', 'start')
s += dash(P[0], cy, 588, 176) + txt(578, 194, 'C₂H₅', 'at')
s += txt(660, 128, '+ Br⁻', 'at', 'start')
s += txt(150, 222, '(R)-2-bromobutane', 'sm') + txt(600, 222, '(S)-2-butanol', 'sm')
s += txt(360, 250, 'The three groups flip through a flat arrangement like an umbrella turning inside out in the wind.', 'sm')
f1 = svg(720, 262, 'Hydroxide attacking 2-bromobutane from the side opposite bromine, a five-coordinate transition state, and the product alcohol with inverted configuration', s)

# ---- Figure 2: energy diagrams ----
s = txt(20, 26, 'One step or two: reaction energy diagrams', 'ti', 'start')
s += '<line class="ax" x1="30" y1="230" x2="320" y2="230"/><line class="ax" x1="30" y1="230" x2="30" y2="50"/>' + txt(36, 50, 'energy', 'sm', 'start')
s += '<path class="b" d="M 40 180 L 70 180 C 120 180, 130 80, 165 80 C 200 80, 210 200, 260 200 L 300 200"/>'
s += txt(165, 70, 'transition state ‡', 'sm') + txt(60, 172, 'reactants', 'sm') + txt(285, 192, 'products', 'sm')
s += '<line class="b2" stroke-dasharray="3 3" x1="80" y1="180" x2="150" y2="180"/>' + '<line class="ax" x1="110" y1="178" x2="110" y2="84"/>' + txt(116, 140, 'Ea', 'ti', 'start')
s += txt(175, 250, 'SN2: one step, rate = k[RX][Nu]', 'sm')
s += '<line class="ax" x1="360" y1="230" x2="690" y2="230"/><line class="ax" x1="360" y1="230" x2="360" y2="50"/>'
s += '<path class="b" d="M 370 180 L 395 180 C 440 180, 445 64, 475 64 C 505 64, 505 128, 530 128 C 552 128, 556 104, 572 104 C 592 104, 610 206, 650 206 L 685 206"/>'
s += txt(475, 54, 'TS 1 (slow)', 'sm') + txt(530, 146, 'carbocation', 'sm') + txt(574, 94, 'TS 2', 'sm')
s += txt(388, 172, 'RX', 'sm') + txt(668, 198, 'products', 'sm')
s += txt(525, 250, 'SN1: two steps, rate = k[RX]', 'sm')
f2 = svg(720, 262, 'Two energy diagrams: SN2 with a single transition state, and SN1 with a high first transition state, a carbocation intermediate in a dip, and a lower second transition state', s)

# ---- Figure 3: SN1 through a flat carbocation ----
s = txt(20, 26, 'SN1: ionize first, then the nucleophile can arrive from either face', 'ti', 'start')
cy = 130
C = (90, cy)
s += ln(C[0], cy, 138, cy) + txt(152, cy + 5, 'Br', 'at')
s += ln(C[0], cy, 72, 92) + txt(66, 84, 'R¹', 'at') + tri(C[0], cy, 52, 150) + txt(44, 168, 'R²', 'at', 'end') + dash(C[0], cy, 84, 174) + txt(84, 192, 'R³', 'at')
s += curved(112, cy - 4, 118, cy - 36, 142, cy - 34, 150, cy - 12)
s += arrow(178, cy, 250, 'slow')
# planar cation, edge-on, with a p orbital
K = (350, cy)
s += '<ellipse class="lob" cx="%d" cy="%d" rx="14" ry="34"/>' % (K[0], cy - 36) + '<ellipse class="lob" cx="%d" cy="%d" rx="14" ry="34"/>' % (K[0], cy + 36)
s += ln(K[0], cy, K[0] - 52, cy) + txt(K[0] - 64, cy + 5, 'R¹', 'at', 'end') + tri(K[0], cy, K[0] + 46, cy + 16) + txt(K[0] + 52, cy + 24, 'R²', 'at', 'start') + dash(K[0], cy, K[0] + 44, cy - 14) + txt(K[0] + 52, cy - 14, 'R³', 'at', 'start')
s += txt(K[0] - 16, cy - 10, 'C⁺', 'at', 'end')
s += txt(K[0], 36, 'Nu', 'at') + '<line class="arrc" x1="%d" y1="44" x2="%d" y2="58"/><polygon class="arrh2" points="%d,64 %d,55 %d,55"/>' % (K[0], K[0], K[0], K[0] - 5, K[0] + 5)
s += txt(K[0], 238, 'Nu', 'at') + '<line class="arrc" x1="%d" y1="222" x2="%d" y2="206"/><polygon class="arrh2" points="%d,200 %d,209 %d,209" />' % (K[0], K[0], K[0], K[0] - 5, K[0] + 5)
s += txt(K[0], 256, 'flat (sp²), empty p orbital', 'sm') + txt(250, 150, '+ Br⁻', 'sm')
s += arrow(430, 90, 490) + arrow(430, 170, 490)
s += txt(500, 82, 'attack from the top face', 'sm', 'start') + txt(500, 100, 'one enantiomer', 'ti', 'start')
s += txt(500, 162, 'attack from the bottom face', 'sm', 'start') + txt(500, 180, 'the other enantiomer', 'ti', 'start')
s += txt(500, 222, 'about 50 : 50, so a chiral substrate', 'sm', 'start') + txt(500, 238, 'gives a (nearly) racemic product', 'sm', 'start')
s = s[:s.index('</text>') + 7] + '<g transform="translate(0,22)">' + s[s.index('</text>') + 7:] + '</g>'
f3 = svg(720, 290, 'A tertiary alkyl bromide ionizing slowly to a flat carbocation with an empty p orbital, which a nucleophile can attack from above or below to give both enantiomers', s)

# ---- Figure 4: substrate effects (log bars, inline fill) ----
s = txt(20, 26, 'Substrate structure pulls the two mechanisms in opposite directions', 'ti', 'start')
s += '<line class="ax" x1="30" y1="200" x2="330" y2="200"/>'
sn2 = [('methyl', 30, '30'), ('1°', 1, '1'), ('2°', 0.03, '0.03'), ('neopentyl', 1e-5, '10⁻⁵'), ('3°', None, '≈ 0')]
for i, (n, r, lab) in enumerate(sn2):
    x = 40 + i * 58
    h = 0 if r is None else (math.log10(r) + 6) * 18
    if h:
        s += '<rect style="fill:#38bdf8" x="%d" y="%.1f" width="40" height="%.1f" rx="3"/>' % (x, 200 - h, h)
    s += txt(x + 20, 194 - h, lab, 'sm') + txt(x + 20, 216, n, 'sm')
s += txt(180, 238, 'SN2 relative rates (log scale, approximate)', 'sm') + txt(180, 254, 'crowding at carbon blocks the backside', 'sm')
s += '<line class="ax" x1="390" y1="200" x2="690" y2="200"/>'
sn1 = [('methyl', 0, '~1'), ('1°', 0, '~1'), ('2°', 2, '~10²'), ('3°', 6, '~10⁶')]
for i, (n, lg, lab) in enumerate(sn1):
    x = 404 + i * 72
    h = (lg + 1) * 18
    s += '<rect style="fill:#34d399" x="%d" y="%.1f" width="46" height="%.1f" rx="3"/>' % (x, 200 - h, h)
    s += txt(x + 23, 194 - h, lab, 'sm') + txt(x + 23, 216, n, 'sm')
s += txt(540, 238, 'SN1 relative rates (log scale, rough)', 'sm') + txt(540, 254, 'more alkyl groups stabilize the carbocation', 'sm')
f4 = svg(720, 266, 'Two bar charts on log scales: SN2 rates fall from methyl to primary to secondary and are nearly zero for tertiary; SN1 rates rise steeply from methyl and primary to secondary and tertiary', s)

html = f'''<p>A <b>nucleophilic substitution</b> swaps one group on a carbon for another: a nucleophile brings in a pair of electrons and forms a new bond to carbon, and a leaving group departs with the pair from the old bond. It is the first full reaction family in organic chemistry and the model for many later ones. Alkyl halides become alcohols, ethers, nitriles, azides and amines this way, and the same steps run in the body when enzymes move methyl groups. This chapter explains the two mechanisms, S<sub>N</sub>2 and S<sub>N</sub>1, and how the substrate, nucleophile, leaving group and solvent decide which one happens.</p>

<h3>The two mechanisms at a glance</h3>
<table><tr><th></th><th>S<sub>N</sub>2</th><th>S<sub>N</sub>1</th></tr>
<tr><td>Steps</td><td>one, concerted backside attack</td><td>two: ionization (slow), then capture</td></tr>
<tr><td>Rate law</td><td>k[substrate][Nu]</td><td>k[substrate]</td></tr>
<tr><td>Substrate</td><td>methyl &gt; 1° &gt; 2°; 3° no</td><td>3° &gt; 2° (also allylic, benzylic); 1° and methyl no</td></tr>
<tr><td>Nucleophile</td><td>strong (often anionic)</td><td>weak (H<sub>2</sub>O, ROH) is fine</td></tr>
<tr><td>Solvent</td><td>polar aprotic (DMSO, DMF, acetone)</td><td>polar protic (water, alcohols)</td></tr>
<tr><td>Stereochemistry</td><td>inversion</td><td>racemization (mostly)</td></tr>
<tr><td>Rearrangement</td><td>never</td><td>possible (hydride/methyl shifts)</td></tr></table>

<h3>1. The players</h3>
<ul><li><b>Substrate.</b> A carbon bonded to an electronegative leaving group. In an alkyl halide the C–X bond is polarised, C<sup>δ+</sup>–X<sup>δ−</sup>, so that carbon is <b>electrophilic</b>. Substrates are classed by the carbon carrying the leaving group: methyl (CH<sub>3</sub>X), primary (1°, one carbon attached), secondary (2°), tertiary (3°).</li>
<li><b>Nucleophile (Nu).</b> A Lewis base: a species with a lone pair (or a π bond) that it donates to carbon. HO<sup>−</sup>, RO<sup>−</sup>, CN<sup>−</sup>, N<sub>3</sub><sup>−</sup>, I<sup>−</sup>, RS<sup>−</sup>, NH<sub>3</sub>, H<sub>2</sub>O and ROH are all nucleophiles.</li>
<li><b>Leaving group (LG).</b> The group that leaves with the bonding pair. It must be stable on its own, which means it must be a <b>weak base</b>.</li></ul>
<p>Chapter 4's acid–base reasoning carries straight over: a nucleophile is a base that attacks carbon instead of a proton, and a good leaving group is the conjugate base of a strong acid.</p>

<h3>2. S<sub>N</sub>2: one concerted step</h3>
<p>In the S<sub>N</sub>2 mechanism (substitution, nucleophilic, <b>bimolecular</b>) the nucleophile attacks the carbon from the side <b>directly opposite</b> the leaving group, while the C–LG bond breaks. The new bond forms and the old one breaks in the same step, so there is no intermediate, just one <b>transition state</b> in which carbon is partly bonded to both groups and its other three substituents lie in a plane (Figure 1).</p>
<figure class="lf">{f1}<figcaption><b>Figure 1.</b> S<sub>N</sub>2 on (R)-2-bromobutane. Arrow 1: a lone pair of hydroxide attacks the back of carbon, 180° from Br. Arrow 2: the C–Br bond electrons leave with bromide. The three other groups swing through a plane, so the configuration is inverted; here the product is (S)-2-butanol.</figcaption></figure>
<p>Three consequences follow, and each is a way to recognise S<sub>N</sub>2:</p>
<ul><li><b>Rate law.</b> Both the substrate and the nucleophile are in the one step, so rate = k[RX][Nu]. Doubling either concentration doubles the rate.</li>
<li><b>Inversion of configuration</b> (Walden inversion). Backside attack turns the molecule inside out. At a stereocentre the product has the opposite spatial arrangement. Whether the R/S <i>label</i> also changes depends on the priorities: it does when the nucleophile takes the leaving group's priority rank, as in Figure 1.</li>
<li><b>Steric sensitivity.</b> The nucleophile has to reach the back of carbon. Every alkyl group in the way slows it: methyl &gt; 1° &gt; 2°, and tertiary substrates essentially never react by S<sub>N</sub>2. Even branching one carbon away matters: neopentyl bromide, (CH<sub>3</sub>)<sub>3</sub>CCH<sub>2</sub>Br, is primary but reacts about 10<sup>5</sup> times slower than a simple primary halide (Figure 4).</li></ul>

<h3>3. S<sub>N</sub>1: ionize, then capture</h3>
<p>In the S<sub>N</sub>1 mechanism (substitution, nucleophilic, <b>unimolecular</b>) the leaving group leaves first, on its own, to give a <b>carbocation</b>. Only then does the nucleophile bond to the cation. The first step is slow because it breaks a bond without making one; the second is fast because a cation and a lone pair attract strongly.</p>
<figure class="lf">{f2}<figcaption><b>Figure 2.</b> Left: S<sub>N</sub>2 climbs over one transition state. Right: S<sub>N</sub>1 climbs to a high first transition state (the slow, rate-determining ionization), dips into the carbocation intermediate, then passes a small second barrier as the nucleophile adds.</figcaption></figure>
<ul><li><b>Rate law.</b> Only the substrate is in the slow step, so rate = k[RX]. The nucleophile's concentration and strength do not change the rate, which is why weak nucleophiles such as water and alcohols work. When the solvent itself is the nucleophile the reaction is called a <b>solvolysis</b>.</li>
<li><b>Carbocation stability decides the rate.</b> Alkyl groups stabilise a positive carbon by donating electron density (hyperconjugation and induction): 3° &gt; 2° &gt; 1° &gt; methyl. Resonance helps even more, so allylic and benzylic substrates ionise readily. Primary and methyl cations are too unstable to form in solution.</li>
<li><b>Stereochemistry.</b> The carbocation is sp<sup>2</sup> and flat, with an empty p orbital above and below the plane. The nucleophile can bond to either face (Figure 3), so a chiral substrate gives both enantiomers: <b>racemization</b>. In practice there is often a small excess of inversion, because the departing leaving group briefly shields the front face.</li>
<li><b>Rearrangements.</b> A carbocation can become more stable if a neighbouring H (with its bonding pair) or alkyl group shifts over: a <b>1,2-hydride shift</b> or <b>1,2-methyl shift</b>. When a secondary cation sits next to a carbon that could become tertiary, expect the rearranged product.</li></ul>
<figure class="lf">{f3}<figcaption><b>Figure 3.</b> The rate-determining step makes a flat carbocation. Because both faces of the empty p orbital are open, the nucleophile adds from above or below about equally, and a single enantiomer of starting material gives a nearly racemic product.</figcaption></figure>

<h3>4. Four factors that choose the mechanism</h3>
<p><b>Substrate.</b> This is usually the deciding factor, and it pushes the two mechanisms in opposite directions (Figure 4). Methyl and primary: S<sub>N</sub>2 only. Tertiary: S<sub>N</sub>1 only. Secondary: either, so the other three factors decide. Allylic and benzylic substrates can do both well. Vinyl and aryl halides (X on an sp<sup>2</sup> carbon) do neither under these conditions.</p>
<figure class="lf">{f4}<figcaption><b>Figure 4.</b> Approximate relative rates on log scales. S<sub>N</sub>2 drops by orders of magnitude with each alkyl group around the reacting carbon. S<sub>N</sub>1 rises by orders of magnitude as the carbocation gains alkyl groups. Secondary substrates sit in the middle, where conditions decide.</figcaption></figure>
<p><b>Nucleophile.</b> Matters for S<sub>N</sub>2, not for S<sub>N</sub>1. Trends: a negative charge makes a better nucleophile than its neutral form (HO<sup>−</sup> &gt; H<sub>2</sub>O); across a row nucleophilicity follows basicity (NH<sub>2</sub><sup>−</sup> &gt; HO<sup>−</sup> &gt; F<sup>−</sup>); down a group in protic solvents larger atoms win (I<sup>−</sup> &gt; Br<sup>−</sup> &gt; Cl<sup>−</sup>; RS<sup>−</sup> &gt; RO<sup>−</sup>) because their electron clouds are more polarisable and less tightly solvated. Bulky bases such as tert-butoxide are poor nucleophiles.</p>
<p><b>Leaving group.</b> Matters for both, since the C–LG bond breaks in the rate-determining step of each. Good leaving groups are weak bases, the conjugate bases of strong acids: TsO<sup>−</sup> (tosylate) &gt; I<sup>−</sup> &gt; Br<sup>−</sup> &gt; H<sub>2</sub>O &gt; Cl<sup>−</sup> ≫ F<sup>−</sup>. HO<sup>−</sup>, RO<sup>−</sup> and NH<sub>2</sub><sup>−</sup> are strong bases and do not leave; an alcohol must first be converted (section 5).</p>
<p><b>Solvent.</b> Polar <b>protic</b> solvents (water, alcohols, carboxylic acids) have O–H or N–H bonds. They stabilise the carbocation and the leaving anion by solvation, which speeds S<sub>N</sub>1, but they also hydrogen-bond to anionic nucleophiles and slow S<sub>N</sub>2. Polar <b>aprotic</b> solvents (DMSO, DMF, acetone, acetonitrile) dissolve salts but cannot hydrogen-bond to anions, leaving the nucleophile "naked" and reactive, which speeds S<sub>N</sub>2.</p>

<h3>5. Alcohols as substrates</h3>
<p>The OH group is a poor leaving group, so alcohols do not substitute directly. Three common fixes:</p>
<ul><li><b>Protonate it.</b> With HBr or HCl, the OH becomes −OH<sub>2</sub><sup>+</sup>, and water leaves. Tertiary alcohols then react by S<sub>N</sub>1 (watch for rearrangements); primary alcohols by S<sub>N</sub>2 on the protonated alcohol.</li>
<li><b>PBr<sub>3</sub> or SOCl<sub>2</sub>.</b> These convert 1° and 2° alcohols to alkyl bromides and chlorides by an S<sub>N</sub>2 step: inversion at a stereocentre, and no carbocation, so no rearrangement.</li>
<li><b>Make a sulfonate ester.</b> TsCl (tosyl chloride) with pyridine converts R–OH into R–OTs <b>without touching the C–O bond</b>, so the configuration is kept. The tosylate is an excellent leaving group for a following S<sub>N</sub>2, which then inverts.</li></ul>

<h3>6. Deciding: a short procedure</h3>
<ol><li>Find the leaving group. No good leaving group (and no way to make one), no substitution.</li>
<li>Classify the carbon: methyl or 1° → S<sub>N</sub>2; 3° → S<sub>N</sub>1; 2°, allylic or benzylic → go on.</li>
<li>Strong, unhindered nucleophile in a polar aprotic solvent → S<sub>N</sub>2. Weak nucleophile in a polar protic solvent (often the solvent itself) → S<sub>N</sub>1.</li>
<li>Predict the stereochemistry (inversion or racemization) and, for S<sub>N</sub>1, check for a possible hydride or methyl shift.</li>
<li>Remember the competitor: strong bases and heat also cause <b>elimination</b>, which the next chapter covers. Substitution and elimination usually happen side by side.</li></ol>

<h3>7. Worked examples</h3>
<div class="lx"><b>Example 1 · Predict the product and its configuration.</b>
<p>(R)-2-bromobutane + NaCN in DMSO. Secondary substrate, strong unhindered nucleophile, polar aprotic solvent: S<sub>N</sub>2. Cyanide replaces bromide with inversion, giving 2-methylbutanenitrile, CH<sub>3</sub>CH<sub>2</sub>CH(CH<sub>3</sub>)C≡N. CN takes the top priority that Br had (ethyl and methyl keep theirs), and the arrangement is inverted, so the product is <b>(S)</b>.</p></div>
<div class="lx"><b>Example 2 · Reading a rate law.</b>
<p>Doubling [NaN<sub>3</sub>] doubles the rate of reaction with 1-bromopropane, but doubling [CH<sub>3</sub>OH] has no effect on the rate of reaction with 2-bromo-2-methylpropane. The first rate depends on the nucleophile: S<sub>N</sub>2. The second does not: S<sub>N</sub>1 (a solvolysis, giving 2-methoxy-2-methylpropane).</p></div>
<div class="lx"><b>Example 3 · A rearrangement.</b>
<p>2-Bromo-3-methylbutane is warmed in ethanol. Weak nucleophile, protic solvent, secondary substrate: S<sub>N</sub>1. The first-formed cation is secondary (on C2), but C3 next door carries an H and two methyls. A 1,2-hydride shift moves the positive charge to C3, which is tertiary. Ethanol traps that cation, and the main substitution product is <b>2-ethoxy-2-methylbutane</b>, not 2-ethoxy-3-methylbutane. (Some alkene from elimination also forms.)</p></div>
<div class="lx"><b>Example 4 · Leaving groups.</b>
<p>Which reacts faster with NaI in acetone, 1-chlorobutane or 1-bromobutane? Both are primary (S<sub>N</sub>2), so compare leaving groups: Br<sup>−</sup> is the weaker base and leaves faster. In acetone NaBr and NaCl are much less soluble than NaI and precipitate, which pulls the equilibrium toward the iodide.</p></div>
<div class="lx"><b>Example 5 · Converting an alcohol with control of configuration.</b>
<p>(S)-2-butanol + PBr<sub>3</sub> gives <b>(R)</b>-2-bromobutane: one S<sub>N</sub>2 step, so one inversion, and Br takes the priority rank OH had. The two-step route, TsCl/pyridine then NaBr in acetone, gives the same (R) product: the first step keeps the configuration ((S)-tosylate) and the second inverts it. Count the S<sub>N</sub>2 steps: each one inverts once. Leaving the product with excess bromide for a long time slowly racemizes it, because every bromide-for-bromide exchange inverts another molecule.</p></div>
<div class="lx"><b>Example 6 · Solvent choice.</b>
<p>Bromoethane + NaN<sub>3</sub> is much faster in DMF than in methanol. In methanol the azide ion is wrapped in hydrogen bonds; in DMF it is free to attack. For S<sub>N</sub>2 with an anionic nucleophile, pick a polar aprotic solvent.</p></div>

<h3>8. Common mistakes</h3>
<ul><li>Drawing S<sub>N</sub>2 on a tertiary carbon. The backside is blocked.</li>
<li>Drawing a primary or methyl carbocation. They do not form in solution: primary substrates go S<sub>N</sub>2.</li>
<li>Assuming the R/S label always flips in S<sub>N</sub>2. The geometry always inverts; the label flips only if the priority order is the same.</li>
<li>Making HO<sup>−</sup> a leaving group. Protonate it, or turn it into a tosylate or halide first.</li>
<li>Thinking a stronger nucleophile speeds S<sub>N</sub>1. The nucleophile is not in the rate-determining step.</li>
<li>Forgetting to look for a hydride or methyl shift whenever a carbocation forms next to a more substituted carbon.</li></ul>

<h3>9. Check yourself</h3>
<ul><li>Rank for S<sub>N</sub>2 with NaI in acetone: 2-bromopropane, bromomethane, 1-bromo-2,2-dimethylpropane, 1-bromopropane.</li>
<li>Rank for S<sub>N</sub>1 in water: 2-bromopropane, 2-bromo-2-methylpropane, 3-bromo-1-propene (allyl bromide), bromoethane. Which two might be close, and why?</li>
<li>Draw the curved arrows for both steps of the solvolysis of 2-chloro-2-methylpropane in water, including the final proton transfer to solvent.</li>
<li>(R)-3-chloro-3-methylhexane is dissolved in methanol. Name the substitution product and describe its stereochemistry.</li>
<li>Suggest reagents to turn (R)-2-pentanol into (S)-2-azidopentane in as few steps as possible.</li></ul>

<h3>Summary</h3>
<ul><li>Substitution: a nucleophile replaces a leaving group on an sp<sup>3</sup> carbon.</li>
<li>S<sub>N</sub>2: one step, backside attack, rate = k[RX][Nu], inversion, methyl &gt; 1° &gt; 2°, favoured by strong nucleophiles and polar aprotic solvents.</li>
<li>S<sub>N</sub>1: two steps through a flat carbocation, rate = k[RX], racemization, 3° &gt; 2°, rearrangements possible, favoured by weak nucleophiles and polar protic solvents.</li>
<li>Good leaving groups are weak bases: TsO<sup>−</sup>, I<sup>−</sup>, Br<sup>−</sup>, H<sub>2</sub>O. Alcohols need activation (HX, PBr<sub>3</sub>, SOCl<sub>2</sub>, TsCl).</li>
<li>Elimination competes with both mechanisms (next chapter).</li></ul>
'''
open('ch5.html', 'w', encoding='utf-8').write(html)
print(len(html.split()), 'tokens')
