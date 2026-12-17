# builds ch7.html: expanded Chapter 7 lesson of Kekule (Alkene and alkyne addition reactions). Run from this folder.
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


def arrow(x1, y, x2, label=''):
    a = '<line class="ax" x1="%d" y1="%d" x2="%d" y2="%d"/><polygon class="cc" points="%d,%d %d,%d %d,%d"/>' % (x1, y, x2 - 8, y, x2, y, x2 - 9, y - 5, x2 - 9, y + 5)
    if label:
        a += txt((x1 + x2) / 2, y - 8, label, 'sm')
    return a


# ---- Figure 1: HBr + propene ----
s = txt(20, 26, 'Electrophilic addition of HBr to propene', 'ti', 'start')
cy = 120
# propene: CH3-CH=CH2 (zig-zag: C3 left, C2, C1 right)
c3, c2, c1 = (50, cy + 20), (90, cy - 4), (130, cy + 20)
s += ln(*c3, *c2) + dbl(*c2, *c1) + txt(c3[0] - 6, c3[1] + 18, 'CH₃', 'sm', 'middle') + txt(c1[0] + 14, c1[1] + 4, 'CH₂', 'sm', 'start')
s += txt(180, cy - 34, 'H', 'at') + ln(190, cy - 38, 220, cy - 38) + txt(232, cy - 34, 'Br', 'at')
s += curved(112, cy + 2, 130, cy - 34, 150, cy - 48, 172, cy - 40)        # pi bond -> H
s += curved(204, cy - 44, 212, cy - 70, 236, cy - 68, 238, cy - 50)      # H-Br -> Br
s += arrow(260, cy, 300, 'slow')
# secondary carbocation
k3, k2, k1 = (330, cy + 20), (370, cy - 4), (410, cy + 20)
s += ln(*k3, *k2) + ln(*k2, *k1) + txt(k2[0], k2[1] - 10, '+', 'ti') + txt(k3[0] - 6, k3[1] + 18, 'CH₃', 'sm') + txt(k1[0] + 4, k1[1] + 18, 'CH₃', 'sm')
s += txt(370, cy + 60, '2° carbocation', 'sm') + txt(370, 76, 'Br⁻', 'at')
s += curved(380, 82, 392, 90, 386, 100, 374, cy - 18)
s += arrow(440, cy, 480, 'fast')
s += ln(510, cy + 20, 550, cy - 4) + ln(550, cy - 4, 590, cy + 20) + ln(550, cy - 4, 550, cy - 40) + txt(550, cy - 48, 'Br', 'at')
s += txt(550, cy + 60, '2-bromopropane', 'sm')
s += txt(330, 214, 'The H goes to the CH₂ end so that the positive charge lands on the more substituted carbon.', 'sm')
s += txt(330, 232, 'The other cation (1°, ⁺CH₂CH₂CH₃) is far less stable and barely forms.', 'sm')
f1 = svg(680, 246, 'Propene attacking hydrogen bromide with its pi bond to form a secondary carbocation, which bromide then captures to give 2-bromopropane', s)

# ---- Figure 2: energy diagram, two cations ----
s = txt(20, 26, 'Markovnikov’s rule is a race between two carbocations', 'ti', 'start')
s += '<line class="ax" x1="40" y1="230" x2="640" y2="230"/><line class="ax" x1="40" y1="230" x2="40" y2="44"/>' + txt(48, 52, 'energy', 'sm', 'start')
s += '<path class="b" d="M 60 170 L 110 170 C 170 170, 190 92, 230 92 C 262 92, 268 140, 300 140 C 330 140, 340 120, 360 120 C 390 120, 420 200, 480 200 L 620 200"/>'
s += '<path class="b2" stroke-dasharray="5 4" d="M 110 170 C 170 170, 190 56, 230 56 C 262 56, 268 100, 300 100"/>'
s += txt(230, 48, 'to the 1° cation: higher barrier', 'sm') + txt(300, 92, '1° cation', 'sm', 'start')
s += txt(190, 200, 'to the 2° cation: lower barrier', 'sm', 'start') + txt(300, 160, '2° cation', 'sm', 'start')
s += txt(80, 162, 'propene + HBr', 'sm') + txt(560, 192, '2-bromopropane', 'sm')
s += txt(380, 70, 'The more stable cation has the', 'sm', 'start') + txt(380, 86, 'lower transition state (Hammond),', 'sm', 'start') + txt(380, 102, 'so it forms much faster.', 'sm', 'start')
f2 = svg(680, 246, 'Energy diagram with a lower path through a secondary carbocation and a higher dashed path toward a primary carbocation', s)

# ---- Figure 3: bromonium ion and anti addition ----
s = txt(20, 26, 'Br₂ adds through a bromonium ion: the two Br end up anti', 'ti', 'start')
cy = 130
a, b2 = (110, cy), (170, cy)
s += dbl(*a, *b2) + ln(a[0], a[1], a[0] - 30, a[1] - 22) + ln(a[0], a[1], a[0] - 30, a[1] + 22) + ln(b2[0], b2[1], b2[0] + 30, b2[1] - 22) + ln(b2[0], b2[1], b2[0] + 30, b2[1] + 22)
s += txt(140, 102, 'Br', 'at') + ln(140, 88, 140, 72) + txt(140, 66, 'Br', 'at')
s += curved(128, cy - 6, 112, cy - 14, 114, cy - 30, 128, cy - 36)
s += arrow(220, cy, 270)
m1, m2 = (310, cy), (370, cy)
s += ln(*m1, *m2) + ln(m1[0], m1[1], 340, cy - 44) + ln(m2[0], m2[1], 340, cy - 44) + txt(340, cy - 50, 'Br⁺', 'at')
s += ln(m1[0], m1[1], m1[0] - 30, m1[1] + 22) + ln(m2[0], m2[1], m2[0] + 30, m2[1] + 22) + ln(m1[0], m1[1], m1[0] - 32, m1[1] - 8) + ln(m2[0], m2[1], m2[0] + 32, m2[1] - 8)
s += txt(340, cy + 70, 'Br⁻', 'at') + curved(334, cy + 56, 320, cy + 40, 316, cy + 22, 314, cy + 8)
s += txt(340, cy + 92, 'bromonium ion: attack from below', 'sm')
s += arrow(410, cy, 460)
p1, p2 = (500, cy), (560, cy)
s += ln(*p1, *p2) + ln(p1[0], p1[1], p1[0], p1[1] + 40) + txt(p1[0], p1[1] + 56, 'Br', 'at') + ln(p2[0], p2[1], p2[0], p2[1] - 40) + txt(p2[0], p2[1] - 46, 'Br', 'at')
s += ln(p1[0], p1[1], p1[0] - 30, p1[1] - 20) + ln(p2[0], p2[1], p2[0] + 30, p2[1] + 20)
s += txt(530, cy + 92, 'anti: Br on opposite faces', 'sm')
f3 = svg(680, 240, 'An alkene attacking bromine to form a three-membered bromonium ion, which bromide opens from the opposite face to give an anti dibromide', s)

# ---- Figure 4: hydroboration ----
s = txt(20, 26, 'Hydroboration: B and H add together, on the same face', 'ti', 'start')
cy = 140
q1, q2 = (120, cy), (180, cy)
s += dbl(*q1, *q2) + txt(q1[0] - 40, cy + 4, 'H₃C', 'sm', 'middle') + ln(q1[0], cy, q1[0] - 26, cy) + ln(q2[0], cy, q2[0] + 22, cy - 14) + ln(q2[0], cy, q2[0] + 22, cy + 14) + txt(q2[0] + 30, cy - 14, 'H', 'sm') + txt(q2[0] + 30, cy + 22, 'H', 'sm')
s += txt(q1[0] - 4, cy - 50, 'H', 'at') + txt(q2[0] + 4, cy - 50, 'BH₂', 'at')
s += '<line class="b2" stroke-dasharray="3 3" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (q1[0], cy - 6, q1[0], cy - 42) + '<line class="b2" stroke-dasharray="3 3" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (q2[0], cy - 6, q2[0], cy - 42)
s += ln(q1[0] + 8, cy - 54, q2[0] - 12, cy - 54)
s += txt(150, cy + 60, 'four-centre transition state', 'sm') + txt(150, cy + 76, 'B to the less hindered carbon', 'sm')
s += arrow(240, cy, 300, 'H₂O₂, NaOH')
r1, r2 = (360, cy), (420, cy)
z = [(340, cy + 12), (372, cy - 8), (404, cy + 12), (436, cy - 8)]
s += ln(*z[0], *z[1]) + ln(*z[1], *z[2]) + ln(*z[2], *z[3]) + txt(z[3][0] + 6, cy - 4, 'OH', 'at', 'start') + txt(z[0][0] - 4, cy + 28, 'CH₃', 'sm') + txt(404, cy + 34, '1-propanol', 'sm')
s += txt(390, cy + 60, 'OH on the less substituted C,', 'sm') + txt(390, cy + 76, 'H and OH syn (same face)', 'sm')
s += txt(490, 70, 'Anti-Markovnikov: boron, the', 'sm', 'start') + txt(490, 86, 'electrophile, goes where there', 'sm', 'start') + txt(490, 102, 'is more room and where the', 'sm', 'start') + txt(490, 118, 'partial + charge is better', 'sm', 'start') + txt(490, 134, 'stabilized on the other carbon.', 'sm', 'start')
s += txt(490, 164, 'No carbocation, so no', 'sm', 'start') + txt(490, 180, 'rearrangement.', 'sm', 'start')
f4 = svg(680, 236, 'Borane adding across a carbon-carbon double bond in one step through a four-centre transition state, then oxidation replacing boron by OH on the same face', s)

html = f'''<p>Alkenes and alkynes are electron-rich: the π bond holds a pair of electrons above and below the plane of the molecule, loosely held and easy to reach. Electrophiles, species that want electrons, are attracted to it. In an <b>addition reaction</b> the π bond breaks and two new σ bonds form, one to each carbon, so the molecule gains two atoms or groups and the double bond becomes single. Additions turn alkenes into alkyl halides, alcohols, diols, epoxides, alkanes and carbonyl compounds, which makes this chapter a toolbox for synthesis. For every reagent you need three answers: what adds, where it adds (<b>regiochemistry</b>) and on which faces (<b>stereochemistry</b>).</p>

<h3>Reagent map</h3>
<table><tr><th>Reagent</th><th>Adds</th><th>Regiochemistry</th><th>Stereochemistry</th></tr>
<tr><td>HX</td><td>H, X</td><td>Markovnikov</td><td>not controlled; rearrangements possible</td></tr>
<tr><td>HBr, ROOR</td><td>H, Br</td><td>anti-Markovnikov (radical)</td><td>not controlled</td></tr>
<tr><td>H<sub>2</sub>O, H<sub>2</sub>SO<sub>4</sub></td><td>H, OH</td><td>Markovnikov</td><td>rearrangements possible</td></tr>
<tr><td>Hg(OAc)<sub>2</sub>, H<sub>2</sub>O; NaBH<sub>4</sub></td><td>H, OH</td><td>Markovnikov</td><td>no rearrangement</td></tr>
<tr><td>BH<sub>3</sub>·THF; H<sub>2</sub>O<sub>2</sub>, NaOH</td><td>H, OH</td><td>anti-Markovnikov</td><td>syn</td></tr>
<tr><td>X<sub>2</sub> (Br<sub>2</sub>, Cl<sub>2</sub>)</td><td>X, X</td><td>n/a</td><td>anti (halonium ion)</td></tr>
<tr><td>X<sub>2</sub>, H<sub>2</sub>O</td><td>X, OH</td><td>OH on more substituted C</td><td>anti</td></tr>
<tr><td>H<sub>2</sub>, Pd/Pt/Ni</td><td>H, H</td><td>n/a</td><td>syn</td></tr>
<tr><td>OsO<sub>4</sub>, NMO (or cold KMnO<sub>4</sub>)</td><td>OH, OH</td><td>n/a</td><td>syn</td></tr>
<tr><td>mCPBA</td><td>O (epoxide)</td><td>n/a</td><td>syn; geometry kept</td></tr>
<tr><td>O<sub>3</sub>; (CH<sub>3</sub>)<sub>2</sub>S</td><td>cleavage</td><td>each C becomes C=O</td><td></td></tr>
<tr><td>KMnO<sub>4</sub>, H<sub>3</sub>O<sup>+</sup>, heat</td><td>cleavage</td><td>=CH → COOH, =CR<sub>2</sub> → ketone, =CH<sub>2</sub> → CO<sub>2</sub></td><td></td></tr></table>

<h3>1. Adding HX: the basic mechanism</h3>
<p>The π electrons attack the hydrogen of H–Br, and the H–Br bond breaks heterolytically. One carbon gains the H; the other is left with only three bonds and a positive charge: a <b>carbocation</b>. In the second, fast step bromide bonds to the cation (Figure 1). The first step is slow because it creates a high-energy cation.</p>
<figure class="lf">{f1}<figcaption><b>Figure 1.</b> Two steps. Arrow 1: the π bond takes the proton, and arrow 2: the H–Br electrons go to bromine. The cation forms on the central carbon (secondary). Arrow 3: bromide captures it. Product: 2-bromopropane, not 1-bromopropane.</figcaption></figure>
<p><b>Markovnikov’s rule</b>, first stated as "H adds to the carbon that already has more H", is really a statement about carbocations: the proton adds so as to make the <b>more stable cation</b>, and the nucleophile ends up on the more substituted carbon. Cation stability (3° &gt; 2° &gt; 1°) carries over into the transition states leading to them (the <b>Hammond postulate</b>), so the more stable cation forms faster (Figure 2).</p>
<figure class="lf">{f2}<figcaption><b>Figure 2.</b> Both cations could form, but the path to the 2° cation has a much lower barrier. Since the products are decided in the slow first step, the rule follows from which cation forms faster.</figcaption></figure>
<p>Because a carbocation is involved, the product is <b>not stereoselective</b> (the cation is flat, attacked from either face), and <b>rearrangements</b> are possible: if a hydride or methyl shift turns a 2° cation into a 3° one, expect the rearranged product. Acid-catalysed hydration (H<sub>2</sub>O, H<sub>2</sub>SO<sub>4</sub>) is the same mechanism with water as the nucleophile, followed by loss of a proton.</p>
<p><b>The peroxide effect.</b> HBr with a peroxide (ROOR) adds by a radical chain instead. A bromine atom adds first, to the end carbon, to give the more stable carbon <i>radical</i>, and the H comes second. Result: <b>anti-Markovnikov</b> addition (Br on the less substituted carbon). This works for HBr only.</p>

<h3>2. Hydration without rearrangement: oxymercuration and hydroboration</h3>
<ul><li><b>Oxymercuration–demercuration</b> (Hg(OAc)<sub>2</sub>, H<sub>2</sub>O; then NaBH<sub>4</sub>) gives the <b>Markovnikov</b> alcohol. A bridged mercurinium ion, not a free carbocation, is opened by water at the more substituted carbon, so there are <b>no rearrangements</b>.</li>
<li><b>Hydroboration–oxidation</b> (BH<sub>3</sub>·THF; then H<sub>2</sub>O<sub>2</sub>, NaOH) gives the <b>anti-Markovnikov</b> alcohol with <b>syn</b> addition. B–H adds across the C=C in one step through a four-centre transition state, boron to the less hindered carbon (Figure 3). Oxidation replaces C–B by C–OH with retention, so the H and OH end up on the same face.</li></ul>
<figure class="lf">{f4}<figcaption><b>Figure 3.</b> Hydroboration of propene. H and BH<sub>2</sub> add at the same time to the same face. Oxidation swaps B for OH in place, giving 1-propanol, the anti-Markovnikov alcohol, with H and OH syn.</figcaption></figure>

<h3>3. Halogens: the halonium ion and anti addition</h3>
<p>Br<sub>2</sub> and Cl<sub>2</sub> add without a free carbocation. The π bond attacks one bromine, and that bromine bridges both carbons in a three-membered <b>bromonium ion</b>. Bromide can only reach a carbon from the face opposite the bridge, so the two bromines end up on <b>opposite faces</b>: <b>anti addition</b> (Figure 4). With cyclohexene the product is trans-1,2-dibromocyclohexane, never cis.</p>
<figure class="lf">{f3}<figcaption><b>Figure 4.</b> Step 1: the alkene attacks Br<sub>2</sub> to form a bridged bromonium ion. Step 2: Br<sup>−</sup> opens it by backside attack (like S<sub>N</sub>2), from the face opposite the bridge. The two bromines end up anti.</figcaption></figure>
<p>If water is the solvent, water outnumbers bromide and opens the bromonium ion instead, giving a <b>halohydrin</b> (Br and OH, anti). Water attacks the <b>more substituted</b> carbon, which carries more of the positive charge in the bridged ion.</p>

<h3>4. Syn additions and oxidations</h3>
<ul><li><b>Catalytic hydrogenation</b> (H<sub>2</sub> on Pd, Pt or Ni) adds two H atoms from the metal surface to one face: syn. Alkene → alkane.</li>
<li><b>Dihydroxylation</b> with OsO<sub>4</sub> (and NMO to recycle it) or cold dilute KMnO<sub>4</sub> adds two OH groups syn, through a cyclic ester: cyclohexene gives cis-1,2-cyclohexanediol.</li>
<li><b>Epoxidation</b> with a peroxy acid (mCPBA) transfers one O to both carbons at once, keeping the alkene’s geometry: a cis alkene gives a cis epoxide.</li>
<li><b>Ozonolysis</b> (O<sub>3</sub>, then (CH<sub>3</sub>)<sub>2</sub>S) cuts the C=C completely and turns each carbon into a C=O. Hot KMnO<sub>4</sub> also cleaves but oxidises further: =CH– becomes COOH and =CH<sub>2</sub> becomes CO<sub>2</sub>.</li></ul>

<h3>5. Alkynes</h3>
<ul><li>H<sub>2</sub>, Lindlar: cis alkene. Na, NH<sub>3</sub>: trans alkene. H<sub>2</sub>, Pd/C: alkane.</li><li>HgSO<sub>4</sub>, H<sub>2</sub>SO<sub>4</sub>, H<sub>2</sub>O: Markovnikov enol → ketone (tautomerization). (sia)<sub>2</sub>BH; H<sub>2</sub>O<sub>2</sub>, NaOH: terminal alkyne → aldehyde.</li>
<li>Terminal alkynes are acidic (pK<sub>a</sub> 25): NaNH<sub>2</sub> makes an acetylide that alkylates 1° halides.</li></ul>
<p>An alkyne has two π bonds, so it can add one or two equivalents of a reagent. Hydration first gives an <b>enol</b> (OH on a C=C), which rearranges at once to the more stable ketone or aldehyde: <b>keto–enol tautomerism</b>.</p>

<h3>6. Worked examples</h3>
<div class="lx"><b>Example 1 · Markovnikov.</b>
<p>2-Methylpropene + HBr. Protonating the CH<sub>2</sub> end gives the tertiary cation (CH<sub>3</sub>)<sub>3</sub>C<sup>+</sup>; bromide captures it: <b>2-bromo-2-methylpropane</b>.</p></div>
<div class="lx"><b>Example 2 · The peroxide switch.</b>
<p>2-Methylpropene + HBr, ROOR. The Br atom adds to the CH<sub>2</sub> end to give the tertiary radical, then H is transferred: <b>1-bromo-2-methylpropane</b>.</p></div>
<div class="lx"><b>Example 3 · A rearrangement.</b>
<p>3-Methyl-1-butene + HCl. Protonation gives a secondary cation on C2, next to the tertiary C3. A 1,2-hydride shift makes the tertiary cation, and chloride captures it: the major product is <b>2-chloro-2-methylbutane</b>, with some unrearranged 2-chloro-3-methylbutane.</p></div>
<div class="lx"><b>Example 4 · Stereochemistry of hydroboration.</b>
<p>1-Methylcyclohexene + BH<sub>3</sub>·THF, then H<sub>2</sub>O<sub>2</sub>, NaOH. OH goes to the less substituted ring carbon (C2), and the H added to C1 is on the same face as the OH, so the methyl ends up on the opposite face: <b>trans-2-methylcyclohexanol</b> (racemic).</p></div>
<div class="lx"><b>Example 5 · Anti addition makes stereoisomers.</b>
<p>cis-2-Butene + Br<sub>2</sub> gives the <b>racemic</b> (2R,3R) and (2S,3S)-2,3-dibromobutane. trans-2-Butene + Br<sub>2</sub> gives the <b>meso</b> isomer. The alkene geometry decides which, because anti addition is stereospecific.</p></div>
<div class="lx"><b>Example 6 · Markovnikov without rearrangement.</b>
<p>3,3-Dimethyl-1-butene + H<sub>2</sub>O/H<sub>2</sub>SO<sub>4</sub> gives mostly the rearranged 2,3-dimethyl-2-butanol (methyl shift). Oxymercuration–demercuration gives the unrearranged <b>3,3-dimethyl-2-butanol</b>.</p></div>
<div class="lx"><b>Example 7 · Reading ozonolysis backwards.</b>
<p>An alkene gives acetone and acetaldehyde on ozonolysis. Join the two carbonyl carbons with a double bond: (CH<sub>3</sub>)<sub>2</sub>C=CHCH<sub>3</sub>, <b>2-methyl-2-butene</b>.</p></div>
<div class="lx"><b>Example 8 · Alkyne reductions.</b>
<p>2-Butyne + H<sub>2</sub>, Lindlar catalyst gives <b>cis-2-butene</b>; with Na in NH<sub>3</sub> it gives <b>trans-2-butene</b>; with H<sub>2</sub>, Pd/C it goes all the way to butane. 1-Hexyne + H<sub>2</sub>O, H<sub>2</sub>SO<sub>4</sub>, HgSO<sub>4</sub> gives <b>2-hexanone</b>.</p></div>

<h3>7. Common mistakes</h3>
<ul><li>Putting the nucleophile on the less substituted carbon in an HX or acid-hydration problem (and forgetting rearrangements).</li>
<li>Using the peroxide effect with HCl or HI. It works for HBr only.</li>
<li>Calling hydroboration "Markovnikov". Boron goes to the less substituted carbon, and the OH replaces it there.</li>
<li>Drawing syn dibromides. Halogen addition is anti.</li>
<li>Forgetting that an enol tautomerises to a carbonyl compound.</li>
<li>Showing H<sup>+</sup> attacking the alkene. Arrows start on electrons: the π bond attacks H.</li></ul>

<h3>8. Check yourself</h3>
<ul><li>Give the product of 1-methylcyclopentene with (a) HBr, (b) HBr/ROOR, (c) BH<sub>3</sub>; H<sub>2</sub>O<sub>2</sub>, NaOH, (d) Br<sub>2</sub>, (e) OsO<sub>4</sub>, NMO, with stereochemistry.</li>
<li>Which alkene gives only cyclohexanone on ozonolysis? (Hint: both carbonyl carbons come from one C=C.)</li>
<li>Draw the mechanism for Br<sub>2</sub>/H<sub>2</sub>O with 2-methylpropene and explain where the OH goes.</li>
<li>Plan a synthesis of 1-butanol from 1-butyne.</li></ul>

<h3>Summary</h3>
<ul><li>Alkenes add electrophiles across the π bond; the three questions are what adds, where (regiochemistry) and on which faces (stereochemistry).</li>
<li>HX and acid hydration go through carbocations: Markovnikov, not stereoselective, rearrangements possible. HBr with peroxides is anti-Markovnikov.</li>
<li>Oxymercuration: Markovnikov alcohol without rearrangement. Hydroboration–oxidation: anti-Markovnikov, syn.</li>
<li>X<sub>2</sub> adds anti through a halonium ion; in water a halohydrin forms with OH on the more substituted carbon.</li>
<li>H<sub>2</sub>/metal, OsO<sub>4</sub> and mCPBA add syn; O<sub>3</sub> and hot KMnO<sub>4</sub> cleave the double bond.</li>
<li>Alkynes: Lindlar gives cis, Na/NH<sub>3</sub> gives trans; hydration gives ketones through enols.</li></ul>
'''
open('ch7.html', 'w', encoding='utf-8').write(html)
print(len(html.split()), 'tokens')
