# builds ch6.html: expanded Chapter 6 lesson of Kekule (Elimination: E2 and E1, and choosing between substitution and elimination). Run from this folder.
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


def newman(cx, cy, front, back, title, hl=()):
    r = 26
    o = '<circle class="b2" cx="%d" cy="%d" r="%d"/>' % (cx, cy, r)
    for ang, lab in front:
        a = math.radians(ang)
        o += ln(cx, cy, cx + (r + 14) * math.cos(a), cy + (r + 14) * math.sin(a), 'b2')
        o += txt(cx + (r + 26) * math.cos(a), cy + (r + 26) * math.sin(a) + 4, lab, 'at' if lab in hl else 'sm')
    for ang, lab in back:
        a = math.radians(ang)
        o += ln(cx + r * math.cos(a), cy + r * math.sin(a), cx + (r + 14) * math.cos(a), cy + (r + 14) * math.sin(a), 'b2')
        o += txt(cx + (r + 26) * math.cos(a), cy + (r + 26) * math.sin(a) + 4, lab, 'at' if lab in hl else 'sm')
    return o + txt(cx, cy + 84, title, 'ti')


def chair(ox, oy, subs):
    """chair from three pairs of parallel bonds; subs = list of (index, 'ax'|'eq', label, colour)"""
    A, B, C = (22, -40), (62, 12), (38, -12)
    P = [(0, 20)]
    for v in (A, B, C, (-A[0], -A[1]), (-B[0], -B[1])):
        P.append((P[-1][0] + v[0], P[-1][1] + v[1]))
    up = [-1, 1, -1, 1, -1, 1]
    eqd = [(-B[0], -B[1]), (-C[0], -C[1]), A, B, C, (-A[0], -A[1])]
    k_ = 1.45
    pt = lambda x, y: (ox + k_ * (x - 61), oy + k_ * y)
    Q = [pt(*p) for p in P]
    o = ''
    for k in range(6):
        o += ln(*Q[k], *Q[(k + 1) % 6])
    for (k, kind, lab, colour) in subs:
        if kind == 'ax':
            v = (0, -up[k] * 34)
        else:
            L = math.hypot(*eqd[k]); v = (eqd[k][0] / L * 34, eqd[k][1] / L * 34)
        o += '<line class="b2" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" style="stroke:%s;stroke-width:2.2"/>' % (Q[k][0], Q[k][1], Q[k][0] + v[0], Q[k][1] + v[1], colour)
        L = math.hypot(*v)
        o += txt(Q[k][0] + v[0] * (L + 13) / L, Q[k][1] + v[1] * (L + 13) / L + 5, lab, 'at')
    return o, Q


# ---- Figure 1: E2 mechanism ----
s = txt(20, 26, 'E2: three arrows, one step', 'ti', 'start')
Cb, Ca = (200, 130), (270, 130)
s += ln(*Cb, *Ca) + txt(Cb[0] - 10, Cb[1] + 20, 'Cβ', 'sm', 'end') + txt(Ca[0] + 10, Ca[1] + 20, 'Cα', 'sm', 'start')
s += ln(Cb[0], Cb[1], Cb[0], 84) + txt(Cb[0], 76, 'H', 'at')
s += ln(Ca[0], Ca[1], Ca[0], 174) + txt(Ca[0], 192, 'Br', 'at')
s += ln(Cb[0], Cb[1], Cb[0] - 40, Cb[1] + 24) + txt(Cb[0] - 52, Cb[1] + 40, 'CH₃', 'at') + ln(Cb[0], Cb[1], Cb[0] - 30, Cb[1] - 26) + txt(Cb[0] - 42, Cb[1] - 30, 'H', 'at')
s += ln(Ca[0], Ca[1], Ca[0] + 40, Ca[1] - 24) + txt(Ca[0] + 56, Ca[1] - 28, 'CH₃', 'at') + ln(Ca[0], Ca[1], Ca[0] + 32, Ca[1] + 22) + txt(Ca[0] + 42, Ca[1] + 34, 'H', 'at')
s += txt(78, 66, 'EtO', 'at') + txt(98, 56, '−', 'ti', 'start') + txt(78, 52, '··', 'ti')
s += curved(96, 66, 120, 40, 170, 46, Cb[0] - 8, 76)                         # base -> H
s += curved(Cb[0] + 4, 104, Cb[0] + 30, 100, Cb[0] + 36, 112, Cb[0] + 34, 124)   # C-H bond -> C=C
s += curved(Ca[0] + 4, 152, Ca[0] + 30, 160, Ca[0] + 28, 178, Ca[0] + 14, 186)   # C-Br bond -> Br
s += txt(235, 222, 'H and Br anti (opposite sides, 180°)', 'sm')
s += arrow(370, 130, 430)
X0 = 470
s += ln(X0, 130, X0 + 60, 130) + ln(X0 + 2, 136, X0 + 58, 136)
s += ln(X0, 130, X0 - 26, 108) + txt(X0 - 34, 102, 'H', 'at', 'end') + ln(X0, 133, X0 - 26, 156) + txt(X0 - 34, 168, 'CH₃', 'at', 'end')
s += ln(X0 + 60, 130, X0 + 86, 108) + txt(X0 + 92, 102, 'CH₃', 'at', 'start') + ln(X0 + 60, 133, X0 + 86, 156) + txt(X0 + 94, 168, 'H', 'at', 'start')
s += txt(X0 + 30, 204, 'trans-2-butene', 'sm') + txt(X0 + 30, 222, '+ EtOH + Br⁻', 'sm')
f1 = svg(680, 240, 'Ethoxide removing a hydrogen from the beta carbon of 2-bromobutane while the carbon-hydrogen bond electrons form the new pi bond and bromide leaves, giving trans-2-butene', s)

# ---- Figure 2: anti-periplanar in Newman projections ----
s = txt(20, 26, 'The E2 geometry: H and the leaving group anti-periplanar', 'ti', 'start')
s += newman(150, 120, [(-90, 'H'), (30, 'CH₃'), (150, 'H')], [(90, 'Br'), (-30, 'H'), (210, 'CH₃')], 'anti-periplanar (180°)', ('H', 'Br'))
s += newman(400, 120, [(-90, ''), (30, 'CH₃ / H'), (150, 'H / CH₃')], [(-82, ''), (38, ''), (158, '')], '', ())
s += txt(400, 204, 'syn-periplanar (0°), eclipsed', 'ti') + txt(400, 72, 'H / Br', 'at')
s += txt(560, 90, 'Anti: the C–H and C–Br', 'sm', 'start') + txt(560, 106, 'orbitals lie in one plane', 'sm', 'start') + txt(560, 122, 'and line up to become', 'sm', 'start') + txt(560, 138, 'the new π bond, in a', 'sm', 'start') + txt(560, 154, 'staggered conformation.', 'sm', 'start')
f2 = svg(680, 230, 'Two Newman projections along the carbon-carbon bond: one with hydrogen and bromine anti at 180 degrees, the arrangement E2 uses, and one with them eclipsed at 0 degrees', s)

# ---- Figure 3: Zaitsev versus Hofmann (bars with inline fill) ----
s = txt(20, 26, '2-Bromo-2-methylbutane: the base decides which alkene wins', 'ti', 'start')
s += '<line class="ax" x1="40" y1="200" x2="640" y2="200"/>'
groups = [('NaOEt (small base)', 70, 30, 60), ('KOtBu (bulky base)', 28, 72, 360)]
for name, z, h, x0 in groups:
    for k, (val, col, lab) in enumerate(((z, '#38bdf8', '2-methyl-2-butene'), (h, '#34d399', '2-methyl-1-butene'))):
        x = x0 + k * 120
        s += '<rect style="fill:%s" x="%d" y="%.1f" width="80" height="%.1f" rx="3"/>' % (col, x, 200 - val * 1.65, val * 1.65)
        s += txt(x + 40, 194 - val * 1.65, '~%d%%' % val, 'sm') + txt(x + 40, 216, lab, 'sm')
    s += txt(x0 + 100, 240, name, 'ti')
s += txt(60, 48, 'blue: trisubstituted C=C (Zaitsev)   green: disubstituted =CH₂ (Hofmann)', 'sm', 'start')
f3 = svg(680, 256, 'Bar charts of approximate product percentages: with ethoxide the more substituted alkene is major, with tert-butoxide the less substituted alkene is major', s)

# ---- Figure 4: trans-diaxial in a chair ----
s = txt(20, 26, 'In cyclohexanes E2 needs the leaving group and the H both axial', 'ti', 'start')
PINKC, TEALC, GREY = '#fb7185', '#38bdf8', '#94a3b8'
o, Q = chair(170, 140, [(3, 'ax', 'Cl', PINKC), (2, 'ax', 'H', TEALC), (4, 'ax', 'H', TEALC), (3, 'eq', 'H', GREY)])
s += o + txt(170, 236, 'Cl axial: two anti H, E2 fast', 'ti')
o, Q = chair(490, 140, [(3, 'eq', 'Cl', PINKC), (3, 'ax', 'H', GREY), (2, 'ax', 'H', GREY), (4, 'ax', 'H', GREY)])
s += o + txt(490, 236, 'Cl equatorial: no anti H, no E2', 'ti')
s += txt(330, 140, '⇌', 'big') + txt(330, 164, 'ring flip', 'sm')
f4 = svg(680, 256, 'Two chairs of chlorocyclohexane: with chlorine axial, the axial hydrogens on both neighbouring carbons are anti to it; with chlorine equatorial, none are', s)

html = f'''<p>In Chapter 5 a nucleophile attacked carbon and replaced the leaving group. The same reagents can do something else: act as a <b>base</b>, remove a proton from the carbon <i>next to</i> the one carrying the leaving group, and form a C=C double bond. This is an <b>elimination</b>. A substrate loses H and X from adjacent carbons, so it is also called a <b>β-elimination</b> or <b>dehydrohalogenation</b> (dehydration when the leaving group is water). Elimination is the main way to make alkenes, and it is the constant competitor of substitution: every time you predict a substitution product you should ask whether an alkene forms instead. This chapter covers the two mechanisms, E2 and E1, where the double bond ends up, why E2 has strict geometry, and how to choose among S<sub>N</sub>2, S<sub>N</sub>1, E2 and E1.</p>

<h3>1. Naming the carbons</h3>
<p>The carbon bonded to the leaving group is the <b>α carbon</b>. The carbons attached to it are <b>β carbons</b>, and their hydrogens are <b>β hydrogens</b>. Elimination removes a β-H and the leaving group, and the new π bond forms between the α and β carbons. A substrate with no β hydrogens (CH<sub>3</sub>Br, neopentyl bromide, benzyl bromide) cannot undergo β-elimination at all.</p>

<h3>2. E2: one concerted step</h3>
<p>In the <b>E2</b> mechanism (elimination, bimolecular) a base removes a β-H at the same moment as the C–H electrons swing in to form the π bond and the leaving group departs with its pair (Figure 1). Three arrows, one transition state, no intermediate.</p>
<figure class="lf">{f1}<figcaption><b>Figure 1.</b> E2 on 2-bromobutane. Arrow 1: ethoxide takes the β proton. Arrow 2: the C–H bond electrons become the new C=C π bond. Arrow 3: the C–Br bond electrons leave with bromide. All three happen together, with H and Br on opposite sides of the C–C bond.</figcaption></figure>
<ul><li><b>Rate law:</b> rate = k[substrate][base]. Both are in the one step.</li>
<li><b>Base:</b> strong bases drive E2: HO<sup>−</sup>, RO<sup>−</sup>, NH<sub>2</sub><sup>−</sup>, and especially bulky ones such as potassium tert-butoxide (KOtBu), DBU and LDA.</li>
<li><b>Substrate:</b> 3° &gt; 2° &gt; 1°, the opposite of S<sub>N</sub>2. More alkyl groups make a more substituted, more stable alkene, and they block substitution. Tertiary halides with strong bases give almost only E2.</li>
<li><b>Leaving group:</b> the same order as substitution, I<sup>−</sup> &gt; Br<sup>−</sup> &gt; Cl<sup>−</sup>, because the C–X bond breaks in the rate-determining step.</li></ul>

<h3>3. Geometry: anti-periplanar</h3>
<p>For the C–H bond electrons to become a π bond, the C–H and C–X bonds must lie in one plane, so that the orbitals they occupy can overlap as they turn into p orbitals. E2 strongly prefers the <b>anti-periplanar</b> arrangement, with H and X on opposite sides of the C–C bond at a 180° dihedral angle (Figure 2). It is staggered, so it is also the lower-energy conformation. The syn-periplanar (0°) arrangement is eclipsed and rarely used.</p>
<figure class="lf">{f2}<figcaption><b>Figure 2.</b> Looking down the Cβ–Cα bond. Left: H in front and Br behind point in opposite directions, anti-periplanar, which is the conformation E2 goes through. Right: H and Br eclipsed (syn-periplanar), higher in energy and much slower to eliminate.</figcaption></figure>
<p>Because the anti arrangement fixes how the other groups line up, E2 is <b>stereospecific</b>: a given stereoisomer of the substrate gives one particular E or Z alkene. When several β-Hs are available and free rotation lets each of them be anti, the more stable <b>trans (E)</b> alkene is usually the major product.</p>

<h3>4. Where does the double bond go? Zaitsev and Hofmann</h3>
<p>When the α carbon has more than one kind of β-H, more than one alkene can form. Alkene stability increases with the number of alkyl groups on the C=C (tetrasubstituted &gt; trisubstituted &gt; disubstituted &gt; monosubstituted), because alkyl groups stabilise the π bond by hyperconjugation. So:</p>
<ul><li><b>Zaitsev’s rule:</b> with small strong bases (HO<sup>−</sup>, CH<sub>3</sub>O<sup>−</sup>, EtO<sup>−</sup>) the <b>more substituted</b> alkene is the major product.</li>
<li><b>Hofmann product:</b> with a <b>bulky base</b> (KOtBu, LDA) the base cannot easily reach the more hindered β-H inside the molecule and takes an easier one at the edge, usually on a CH<sub>3</sub> group. The <b>less substituted</b> alkene becomes major (Figure 3).</li></ul>
<figure class="lf">{f3}<figcaption><b>Figure 3.</b> Approximate product ratios for E2 of 2-bromo-2-methylbutane. Ethoxide gives mostly the trisubstituted alkene (Zaitsev); tert-butoxide, too bulky to reach the internal CH<sub>2</sub>, removes a methyl hydrogen and gives mostly the disubstituted alkene (Hofmann).</figcaption></figure>

<h3>5. Cyclohexanes: trans-diaxial</h3>
<p>In a chair, two bonds on neighbouring carbons are anti-periplanar only if <b>both are axial</b>, one up and one down. An equatorial leaving group has no anti β-H at all. So E2 in a cyclohexane happens from the chair in which the leaving group is <b>axial</b>, and only an axial β-H on the next carbon can be removed (Figure 4). If the chair with the leaving group axial is the less stable one, the reaction is slower, and if the only axial β-H leads to the less substituted alkene, that alkene is the major product, Zaitsev or not.</p>
<figure class="lf">{f4}<figcaption><b>Figure 4.</b> Chlorocyclohexane. In the chair with Cl axial (left), the axial H atoms on both neighbouring carbons point the opposite way, anti-periplanar to Cl, and E2 is easy. After a ring flip Cl is equatorial (right) and no β-H is anti to it.</figcaption></figure>

<h3>6. E1: ionize, then lose a proton</h3>
<p>The <b>E1</b> mechanism shares its first step with S<sub>N</sub>1: the leaving group departs to give a carbocation, slowly. Then a weak base (often the solvent, water or an alcohol) removes a β-H from a carbon next to the cation, and the C–H electrons form the π bond.</p>
<ul><li><b>Rate law:</b> rate = k[substrate]. The base is not in the slow step.</li>
<li><b>Substrate:</b> 3° &gt; 2°, exactly as for S<sub>N</sub>1, because both go through the same cation. E1 and S<sub>N</sub>1 always occur together; <b>heat</b> shifts the balance toward E1, since elimination makes more molecules and is favoured by entropy.</li>
<li><b>Regiochemistry:</b> Zaitsev; the more stable alkene forms. There is no anti-periplanar requirement because the cation is flat.</li>
<li><b>Rearrangements:</b> as in S<sub>N</sub>1, a hydride or methyl shift can make a more stable cation before the proton is lost.</li></ul>
<p>The classic E1 is the acid-catalysed <b>dehydration of an alcohol</b>: concentrated H<sub>2</sub>SO<sub>4</sub> or H<sub>3</sub>PO<sub>4</sub> protonates the OH, water leaves, and the cation loses a proton. Ease: 3° &gt; 2° &gt;&gt; 1°. Primary alcohols dehydrate only at high temperature, by an E2-like path.</p>

<h3>7. Choosing among S<sub>N</sub>2, S<sub>N</sub>1, E2 and E1</h3>
<p>Ask three questions: what kind of carbon (methyl, 1°, 2°, 3°), what kind of reagent (good nucleophile but weak base; strong base that is also a nucleophile; bulky base; weak nucleophile and weak base), and is there heat? The table summarises the usual outcome.</p>
<table><tr><th>Substrate</th><th>Good Nu, weak base (I<sup>−</sup>, CN<sup>−</sup>, N<sub>3</sub><sup>−</sup>, RS<sup>−</sup>)</th><th>Strong base/Nu (HO<sup>−</sup>, RO<sup>−</sup>)</th><th>Bulky base (t-BuO<sup>−</sup>)</th><th>Weak Nu/base (H<sub>2</sub>O, ROH)</th></tr>
<tr><td>methyl</td><td>S<sub>N</sub>2</td><td>S<sub>N</sub>2</td><td>S<sub>N</sub>2</td><td>slow</td></tr><tr><td>1°</td><td>S<sub>N</sub>2</td><td>S<sub>N</sub>2 (E2 minor)</td><td>E2</td><td>slow</td></tr>
<tr><td>2°</td><td>S<sub>N</sub>2</td><td>E2 (S<sub>N</sub>2 minor)</td><td>E2</td><td>S<sub>N</sub>1 + E1</td></tr><tr><td>3°</td><td>S<sub>N</sub>1</td><td>E2</td><td>E2</td><td>S<sub>N</sub>1 + E1 (heat → E1)</td></tr></table>
<p>Two patterns are worth memorising. Strong, small bases with secondary and tertiary substrates give mainly E2. Weak nucleophiles with tertiary substrates give an S<sub>N</sub>1/E1 mixture, tipped toward E1 by heat.</p>

<h3>8. Worked examples</h3>
<div class="lx"><b>Example 1 · Zaitsev with a small base.</b>
<p>2-Bromobutane + NaOEt in ethanol, heat. Secondary substrate, strong base: E2 is major. Removing a β-H from C3 gives 2-butene (disubstituted), from C1 gives 1-butene (monosubstituted). Zaitsev: <b>2-butene</b> is major, mostly the <b>trans</b> isomer. Some 2-ethoxybutane (S<sub>N</sub>2) forms as a minor product.</p></div>
<div class="lx"><b>Example 2 · Hofmann with a bulky base.</b>
<p>2-Bromo-2-methylbutane + KOtBu. Tertiary, bulky strong base: E2 only. tert-Butoxide removes a hydrogen from one of the two equivalent CH<sub>3</sub> groups rather than from the CH<sub>2</sub>: the major product is <b>2-methyl-1-butene</b>.</p></div>
<div class="lx"><b>Example 3 · Reading the rate law.</b>
<p>Doubling [NaOEt] doubles the rate of elimination from 2-bromo-2-methylpropane in ethanol: E2. In pure ethanol with no added base the reaction is slower, and its rate depends only on [substrate]: E1 (with S<sub>N</sub>1).</p></div>
<div class="lx"><b>Example 4 · When geometry beats Zaitsev.</b>
<p>trans-1-Bromo-2-methylcyclohexane + NaOEt. For Br to be axial, the trans methyl on C2 must be axial too (trans-1,2 groups are either both axial or both equatorial). With the methyl axial, the hydrogen on C2 is equatorial and not anti to Br. The only anti β-H is the axial one on C6. E2 therefore gives <b>3-methylcyclohexene</b>, the less substituted alkene, not 1-methylcyclohexene.</p></div>
<div class="lx"><b>Example 5 · Dehydration.</b>
<p>2-Methyl-2-butanol + H<sub>2</sub>SO<sub>4</sub>, heat. Protonation, loss of water, tertiary cation, loss of a β-H. Two alkenes are possible; Zaitsev gives <b>2-methyl-2-butene</b> (trisubstituted) as major over 2-methyl-1-butene.</p></div>
<div class="lx"><b>Example 6 · Same substrate, different reagent.</b>
<p>1-Bromopropane + KOtBu gives mainly <b>propene</b> (bulky base, E2). 1-Bromopropane + NaCN in DMSO gives <b>butanenitrile</b> (primary substrate, good nucleophile that is a weak base, S<sub>N</sub>2). The substrate is the same; the reagent decides.</p></div>

<h3>9. Common mistakes</h3>
<ul><li>Removing a hydrogen from the α carbon. The proton comes from a β carbon.</li>
<li>Applying Zaitsev to a bulky base, or to a cyclohexane without checking which β-H is axial.</li>
<li>Drawing E2 with H and the leaving group syn, or both equatorial in a chair.</li>
<li>Forgetting that E1 and S<sub>N</sub>1 come as a pair, and that heat favours elimination.</li>
<li>Missing a carbocation rearrangement in E1 and dehydration reactions.</li>
<li>Choosing elimination for a methyl halide or neopentyl halide, which have no usable β-H.</li></ul>

<h3>10. Check yourself</h3>
<ul><li>Give the major product of 3-bromo-3-methylpentane with NaOMe in methanol, and with KOtBu in tert-butanol.</li>
<li>Which isomer of 1-chloro-2-isopropylcyclohexane reacts faster by E2 with ethoxide, cis or trans? Explain with chairs.</li>
<li>Predict the products of 3,3-dimethyl-2-butanol with H<sub>2</sub>SO<sub>4</sub> and heat. (Look for a methyl shift.)</li>
<li>For each, name the main pathway: 2-bromopropane + NaI/acetone; 2-bromopropane + NaOH/heat; tert-butyl bromide + H<sub>2</sub>O/heat.</li></ul>

<h3>Summary</h3>
<ul><li>Elimination removes H and a leaving group from adjacent carbons to form C=C.</li>
<li>E2: one step, rate = k[RX][base], strong base, 3° &gt; 2° &gt; 1°, anti-periplanar H and LG (trans-diaxial in rings), stereospecific.</li>
<li>E1: through a carbocation, rate = k[RX], weak base, heat, Zaitsev, rearrangements possible; accompanies S<sub>N</sub>1.</li>
<li>Small bases give the more substituted (Zaitsev) alkene; bulky bases give the less substituted (Hofmann) alkene.</li>
<li>Choose the pathway from the substrate class, the reagent (nucleophile versus base, bulky or not) and the temperature.</li></ul>
'''
open('ch6.html', 'w', encoding='utf-8').write(html)
print(len(html.split()), 'tokens')
