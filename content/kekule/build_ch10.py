# builds ch10.html: expanded Chapter 10 lesson of Kekule (Radical reactions). Run from this folder.
from radfigs import *

# ---- Figure 1: homolysis and heterolysis ----
s = ''
for i, (nm, full) in enumerate((('homolysis: one electron each', False), ('heterolysis: both to one atom', True))):
    ox = 20 + 330 * i
    s += txt(ox + 150, 24, nm, 'ti')
    a, b = (ox + 40, 82), (ox + 100, 82)
    s += atom(a, 'Br') + atom(b, 'Br' if not full else 'Br') + bond(a, b, trim=13)
    if full:
        s += hook(ox + 70, 78, ox + 88, 40, ox + 104, 68, PNK, True)
    else:
        s += hook(ox + 66, 78, ox + 52, 42, ox + 38, 68) + hook(ox + 74, 78, ox + 88, 42, ox + 102, 68)
    s += arrow(ox + 130, 82, ox + 180)
    if full:
        s += atom((ox + 212, 82), 'Br<tspan baseline-shift="super" font-size="75%">+</tspan>') + atom((ox + 270, 82), 'Br<tspan baseline-shift="super" font-size="75%">−</tspan>')
    else:
        s += atom((ox + 212, 82), 'Br') + elec(ox + 227, 81, PNK, 3) + atom((ox + 270, 82), 'Br') + elec(ox + 285, 81, PNK, 3)
    s += txt(ox + 241, 87, '+', 'sm') + txt(ox + 150, 124, 'fishhook arrows: single electrons' if not full else 'full arrow: a pair of electrons', 'sm')
f1 = svg(680, 138, 'Left: two one-barbed arrows split a bromine molecule into two bromine radicals. Right: one full curved arrow moves both electrons to one bromine to give ions', s)

# ---- Figure 2: chain ----
s = frame(16, 34, 180, 176, AMB) + frame(214, 34, 270, 176, SKY) + frame(502, 34, 162, 176, GRY)
s += ctx(106, 22, '1 initiation', AMB, bold=True, size=13) + ctx(349, 22, '2 propagation (repeats)', SKY, bold=True, size=13) + ctx(583, 22, '3 termination', GRY, bold=True, size=13)
s += txt(106, 106, 'Cl' + sub(2) + ' → 2 Cl•', 'at') + txt(106, 132, 'light or heat', 'sm') + txt(106, 192, 'radicals made', 'sm')
s += txt(349, 84, 'Cl• + CH' + sub(4) + ' → HCl + •CH' + sub(3), 'at') + txt(349, 146, '•CH' + sub(3) + ' + Cl' + sub(2) + ' → CH' + sub(3) + 'Cl + Cl•', 'at')
s += path('M 440 94 C 462 104 440 122 300 128', PNK, 1.6) + '<polygon points="292,129 301,123 302,133" style="fill:%s"/>' % PNK
s += path('M 462 141 C 480 138 480 54 440 54 L 296 54 Q 284 54 283 63', AMB, 1.6, True) + '<polygon points="283,71 278,62 288,62" style="fill:%s"/>' % AMB
s += txt(349, 192, 'one radical in, one radical out', 'sm')
s += txt(583, 80, '2 Cl• → Cl' + sub(2), 'at') + txt(583, 112, 'Cl• + •CH' + sub(3) + ' → CH' + sub(3) + 'Cl', 'at') + txt(583, 144, '2 •CH' + sub(3) + ' → CH' + sub(3) + 'CH' + sub(3), 'at') + txt(583, 192, 'radicals used up', 'sm')
f2 = svg(680, 222, 'The three stages of methane chlorination: initiation makes two chlorine radicals, two propagation steps pass the radical back and forth, and termination joins two radicals', s)

# ---- Figure 3: C-H bond strengths ----
rows = [('CH' + sub(3) + '–H methyl', 439, GRY), ('1° (ethane)', 423, SKY), ('2° (propane)', 413, SKY), ('3° (2-methylpropane)', 404, SKY), ('benzylic (toluene)', 376, AMB), ('allylic (propene)', 372, AMB), ('vinylic (ethene)', 464, PNK)]
s = txt(20, 24, 'Energy to break C–H homolytically (kJ/mol, approximate)', 'ti', 'start')
for i, (n, v, c) in enumerate(rows):
    y = 40 + i * 25
    s += txt(176, y + 13, n, 'sm', 'end') + rect(186, y, (v - 340) * 3.2, 17, c, .85) + ctx(194 + (v - 340) * 3.2, y + 13, str(v), c, 'start', 12, True)
s += txt(186, 40 + 7 * 25 + 12, 'bars start at 340; shorter bar = weaker bond = more stable radical', 'sm', 'start')
f3 = svg(680, 238, 'Bar chart of carbon-hydrogen bond strengths: methyl 439, primary 423, secondary 413, tertiary 404, benzylic 376, allylic 372, vinylic 464 kilojoules per mole', s)

# ---- Figure 4: energy diagrams ----
s = ''
for i, (nm, dH, dG2, cap, cap2) in enumerate((('chlorination', (-8, -27), (16, 12), 'early transition state: little radical', 'character, barriers nearly equal'), ('bromination', (57, 38), (64, 48), 'late transition state: looks like the', 'radical, barriers clearly different'))):
    ox = 20 + 330 * i
    k = 1.55
    y0 = 128 if i == 0 else 168
    s += txt(ox + 150, 22, 'H abstraction in ' + nm, 'ti')
    s += ln(ox + 10, 40, ox + 10, 200, 'ax') + ln(ox + 10, 200, ox + 300, 200, 'ax')
    s += ln(ox + 18, y0, ox + 66, y0, 'b') + txt(ox + 42, y0 + 17, 'R–H + ' + ('Cl•' if i == 0 else 'Br•'), 'sm')
    pk = ox + (120 if i == 0 else 190)
    for c, d, g, lab in ((SKY, dH[0], dG2[0], '1°'), (AMB, dH[1], dG2[1], '3°')):
        yt, ye = y0 - g * k, y0 - d * k
        s += path('M %d %d C %d %d %d %d %d %.1f C %d %.1f %d %.1f %d %.1f' % (ox + 66, y0, (ox + 66 + pk) // 2, y0, pk - 30, yt, pk, yt, pk + 30, yt, pk + 28, ye, ox + 252, ye), c)
        s += ctx(ox + 260, ye + 4, lab + ' R•', c, 'start', 12, True)
    s += txt(ox + 155, 218, cap, 'sm') + txt(ox + 155, 234, cap2, 'sm')
f4 = svg(680, 246, 'Two energy diagrams. For chlorination the primary and tertiary pathways have nearly equal low barriers and end lower than they start. For bromination both end higher, and the tertiary barrier is clearly lower than the primary', s)

# ---- Figure 5: NBS on 1-butene ----
def zig(x, y, n, up=True, w=30, h=17):
    return [(x + i * w, y - (h if (i % 2 == 0) == up else 0)) for i in range(n)]
def chain(P, dbls=()):
    return ''.join(dbl(*P[i], *P[i + 1]) if i in dbls else ln(*P[i], *P[i + 1]) for i in range(len(P) - 1))
s = ''
P = zig(26, 122, 4, False); s += chain(P, (0,)) + txt(72, 152, '1-butene', 'sm') + ctx(P[2][0] - 2, P[2][1] + 17, 'allylic', AMB, size=11)
s += arrow(140, 114, 204, 'NBS, light')
P = zig(228, 122, 4, False); s += chain(P, (0,)) + elec(P[2][0], P[2][1] + 9, PNK, 3.4)
s += txt(342, 118, '↔', 'at')
P = zig(366, 122, 4, False); s += chain(P, (1,)) + elec(P[0][0] - 8, P[0][1] + 3, PNK, 3.4)
s += path('M 220 88 L 220 82 L 464 82 L 464 88', GRY, 1.2) + txt(342, 74, 'one allylic radical, two reactive ends', 'sm')
s += txt(273, 152, '2° end', 'sm') + txt(411, 152, '1° end', 'sm')
s += arrow(480, 114, 518, 'Br' + sub(2))
P = zig(544, 66, 4, False); s += chain(P, (0,)) + ln(P[2][0], P[2][1], P[2][0], P[2][1] + 0.1) ; s += ln(P[2][0], P[2][1], P[2][0], P[2][1] + 18) + txt(P[2][0], P[2][1] + 32, 'Br', 'at') + txt(588, 28, '3-bromo-1-butene', 'sm')
P = zig(562, 156, 4, False); s += chain(P, (1,)) + ln(P[0][0], P[0][1], P[0][0] - 14, P[0][1] - 10) + txt(P[0][0] - 25, P[0][1] - 10, 'Br', 'at') + txt(596, 184, '1-bromo-2-butene (major)', 'sm')
f5 = svg(680, 196, '1-butene loses an allylic hydrogen to give a radical shared between two carbons, so bromine ends up at either end: 3-bromo-1-butene and 1-bromo-2-butene', s)

# ---- Figure 6: ionic vs radical HBr ----
s = ''
P = zig(40, 112, 3, False); s += chain(P, (0,)) + txt(70, 140, 'propene', 'sm')
s += arrow(130, 66, 220, 'HBr') + arrow(130, 150, 220, 'HBr, ROOR')
s += path('M 112 96 L 130 66 M 112 112 L 130 150', GRY, 1.3)
for y, lab, a, b, c in ((66, 'H⁺ adds first', 'CH' + sub(3) + '–CH<tspan baseline-shift="super" font-size="75%">+</tspan>–CH' + sub(3), 'CH' + sub(3) + '–CHBr–CH' + sub(3), '2-bromopropane (Markovnikov)'), (150, 'Br• adds first', 'CH' + sub(3) + '–CH•–CH' + sub(2) + 'Br', 'CH' + sub(3) + '–CH' + sub(2) + '–CH' + sub(2) + 'Br', '1-bromopropane (anti-Markovnikov)')):
    s += txt(300, y + 5, a, 'at') + txt(300, y - 18, lab, 'sm') + arrow(376, y, 432) + txt(546, y + 5, b, 'at') + txt(546, y + 26, c, 'sm')
    s += txt(300, y + 26, '2° cation' if y == 66 else '2° radical (on the middle C)', 'sm')
f6 = svg(680, 188, 'Propene with HBr alone gives 2-bromopropane through a secondary cation. With peroxides a bromine radical adds first and gives 1-bromopropane through a secondary radical', s)

# ---- Figure 7: polymer ----
s = ''
s += txt(88, 74, 'RO•  +  CH' + sub(2) + '=CHX', 'at') + arrow(166, 69, 206) + txt(282, 74, 'RO–CH' + sub(2) + '–CHX•', 'at') + arrow(352, 69, 420, 'n CH' + sub(2) + '=CHX')
s += txt(536, 74, '–[CH' + sub(2) + '–CHX]' + '<tspan baseline-shift="sub" font-size="75%">n</tspan>–', 'at')
s += txt(88, 104, 'initiation', 'sm') + txt(282, 104, 'radical on the carbon with X', 'sm') + txt(536, 104, 'head to tail: X on every other carbon', 'sm')
s += txt(340, 28, 'Radical chain-growth polymerization', 'ti')
f7 = svg(680, 118, 'An alkoxy radical adds to the CH2 end of an alkene; the new radical sits on the carbon bearing X and adds to more monomer, giving a head-to-tail polymer', s)

html = f'''<p>Every mechanism so far moved electrons in <b>pairs</b>. In this chapter they move one at a time. A <b>radical</b> is an atom or group with an unpaired electron. It has no charge in most cases, but it is short of a full octet and very reactive. Radical reactions do something no earlier chapter could: they turn a plain, unreactive alkane C–H into a functional group. They also make most of the plastics around you.</p>
<p>By the end you should be able to write initiation, propagation and termination steps, rank radicals by stability, predict the product ratio of a chlorination, explain why bromination is so selective, use NBS for allylic and benzylic bromination, and draw the polymer from a given alkene.</p>

<h3>1. Breaking bonds one electron at a time</h3>
<p>In <b>homolysis</b> a bond splits evenly, and each atom keeps one electron. In <b>heterolysis</b> one atom takes both. A one-barbed <b>fishhook</b> arrow shows a single electron moving, so homolysis needs two of them.</p>
<figure class="lf">{f1}<figcaption><b>Figure 1.</b> Two fishhooks, two radicals. One full arrow, two ions.</figcaption></figure>
<p>Weak bonds break first. Cl–Cl (243 kJ/mol), Br–Br (193) and the O–O bond of peroxides (about 150) can be split by light or gentle heat. C–H and C–C bonds (350–440) cannot, so a small amount of halogen or peroxide starts the reaction. Such a compound is an <b>initiator</b>.</p>

<h3>2. The chain mechanism</h3>
<p>Methane and chlorine do nothing in the dark. In light they give CH<sub>3</sub>Cl and HCl, and thousands of molecules react for each photon absorbed. That is the sign of a <b>chain reaction</b>.</p>
<figure class="lf">{f2}<figcaption><b>Figure 2.</b> The radical made in the first propagation step is used in the second, and the second returns the Cl• that the first needs.</figcaption></figure>
<ul><li><b>Initiation:</b> no radicals become two radicals.</li><li><b>Propagation:</b> one radical in, one radical out. Add the two propagation steps and the radicals cancel, leaving the overall equation CH<sub>4</sub> + Cl<sub>2</sub> → CH<sub>3</sub>Cl + HCl.</li><li><b>Termination:</b> two radicals become none. It is rare, because radicals are few and seldom meet.</li></ul>
<div class="lx"><b>Example 1 · Naming the step.</b> <p>Count radicals on each side. Br• + CH<sub>3</sub>CH<sub>3</sub> → HBr + •CH<sub>2</sub>CH<sub>3</sub>: one and one, <b>propagation</b>. •CH<sub>2</sub>CH<sub>3</sub> + Br• → CH<sub>3</sub>CH<sub>2</sub>Br: two and none, <b>termination</b>, even though it makes the product. (CH<sub>3</sub>)<sub>3</sub>CO–OC(CH<sub>3</sub>)<sub>3</sub> → 2 (CH<sub>3</sub>)<sub>3</sub>CO•: none and two, <b>initiation</b>.</p></div>
<div class="lx"><b>Example 2 · Is it favourable?</b> <p>Energy of a step ≈ bonds broken − bonds formed. Cl• + CH<sub>4</sub>: break C–H (439), form H–Cl (431): <b>+8 kJ/mol</b>. •CH<sub>3</sub> + Cl<sub>2</sub>: break Cl–Cl (243), form C–Cl (about 350): <b>−107</b>. Total about <b>−99 kJ/mol</b>, so the chain runs downhill. With iodine the first step costs 439 − 298 = +141 kJ/mol, and the chain does not run.</p></div>

<h3>3. Radical stability</h3>
<p>The easier a C–H bond is to break, the more stable the radical it leaves.</p>
<figure class="lf">{f3}<figcaption><b>Figure 3.</b> C–H bond strengths rank the radicals: methyl &lt; 1° &lt; 2° &lt; 3° &lt; allylic ≈ benzylic. Vinylic is the worst.</figcaption></figure>
<p>The order matches carbocations, and for the same two reasons. A radical carbon has only seven electrons, so neighbouring C–H bonds help by <b>hyperconjugation</b>. A neighbouring π bond helps much more, by <b>resonance</b>. The differences are smaller than for cations, and one habit is <b>not</b> shared: alkyl radicals do <b>not rearrange</b> by hydride or methyl shifts.</p>
<p>Alkyl radicals are close to flat. A radical at a carbon that becomes a stereocenter can be attacked from either face, so the product is <b>racemic</b> (or a mixture of diastereomers if another stereocenter is present).</p>

<h3>4. Chlorination: fast and not very fussy</h3>
<p>Per hydrogen, at 25 °C, chlorine radicals take 1°, 2° and 3° hydrogens at relative rates of about <b>1 : 3.8 : 5</b>. To predict a mixture, multiply the <b>number of hydrogens</b> of each kind by its <b>rate</b>, then divide by the total.</p>
<div class="lx"><b>Example 3 · Butane.</b> <p>1°: 6 × 1 = 6. 2°: 4 × 3.8 = 15.2. Total 21.2. 1-chlorobutane 6/21.2 = <b>28%</b>; 2-chlorobutane 15.2/21.2 = <b>72%</b> (racemic).</p></div>
<div class="lx"><b>Example 4 · 2-Methylpropane.</b> <p>1°: 9 × 1 = 9. 3°: 1 × 5 = 5. Total 14. 1-chloro-2-methylpropane <b>64%</b>; 2-chloro-2-methylpropane <b>36%</b>. The 3° hydrogen is five times as reactive, but it is outnumbered nine to one.</p></div>
<div class="lx"><b>Example 5 · 2-Methylbutane.</b> <p>Four kinds of H. The two equivalent CH<sub>3</sub>: 6 × 1 = 6. The CH: 1 × 5 = 5. The CH<sub>2</sub>: 2 × 3.8 = 7.6. The end CH<sub>3</sub>: 3 × 1 = 3. Total 21.6, giving <b>28%, 23%, 35%, 14%</b>. A mixture like this is why chlorination is useful mainly when all the hydrogens are equivalent, as in cyclohexane or neopentane.</p></div>
<p>Extra chlorine can also react again (CH<sub>3</sub>Cl → CH<sub>2</sub>Cl<sub>2</sub> → …). A large excess of the alkane keeps the reaction at one chlorine.</p>

<h3>5. Bromination: slow and selective</h3>
<p>Bromine radicals prefer 3° over 2° over 1° hydrogens by roughly <b>1600 : 80 : 1</b>. Why so different from chlorine? H–Br (366 kJ/mol) is a weaker bond than H–Cl (431), so hydrogen abstraction by Br• is <b>uphill</b>.</p>
<figure class="lf">{f4}<figcaption><b>Figure 4.</b> Hammond's postulate at work. An uphill step has a transition state that looks like its product, the radical, so radical stability shows fully in the barrier.</figcaption></figure>
<div class="lx"><b>Example 6 · Same alkane, other halogen.</b> <p>2-Methylpropane with Br<sub>2</sub> and light: 1° 9 × 1 = 9; 3° 1 × 1600 = 1600. 2-Bromo-2-methylpropane is 1600/1609 = <b>99.4%</b>. Compare 36% for the 3° chloride in Example 4.</p></div>
<p>For synthesis the rule is: <b>use Br<sub>2</sub> to functionalize the most substituted carbon of an alkane</b>. The alkyl bromide can then go through every S<sub>N</sub> and E reaction from Chapters 5 and 6. (Fluorine reacts explosively with everything; iodine does not react at all.)</p>

<h3>6. Allylic and benzylic bromination: NBS</h3>
<p>Allylic and benzylic C–H bonds are the weakest of all, so radicals form there first. The problem is that Br<sub>2</sub> would also add to the C=C. <b>N-Bromosuccinimide (NBS)</b> with light or a peroxide solves it: it releases Br<sub>2</sub> only in tiny amounts, as HBr is formed. At such a low concentration addition is slow and the radical chain wins.</p>
<figure class="lf">{f5}<figcaption><b>Figure 5.</b> The allylic radical has its unpaired electron (pink) on both ends. Bromine can attach at either one.</figcaption></figure>
<p>So always draw <b>both</b> resonance forms before you write the product. If they are different, expect two products, usually with more of the one that has the more substituted double bond. If they are the same by symmetry, there is one.</p>
<div class="lx"><b>Example 7 · One product or two?</b> <p>Cyclohexene + NBS: both ends of the allylic radical are equivalent, so there is <b>one</b> product, 3-bromocyclohexene (racemic). Ethylbenzene + NBS: the benzylic CH<sub>2</sub> reacts, not the CH<sub>3</sub>, giving <b>(1-bromoethyl)benzene</b>; bromine does not go on the ring, since that would destroy its aromaticity. <i>tert</i>-Butylbenzene has no benzylic H, so it gives <b>no reaction</b>.</p></div>

<h3>7. HBr with peroxides</h3>
<p>In Chapter 7, HBr added to an alkene with H on the carbon that already had more hydrogens. With a peroxide present the order reverses, because now <b>Br• adds first</b> and leaves the more stable radical.</p>
<figure class="lf">{f6}<figcaption><b>Figure 6.</b> Both paths go through the more stable intermediate. What changes is which piece arrives first, H<sup>+</sup> or Br•.</figcaption></figure>
<p>The chain: RO• + HBr → ROH + Br•; Br• + alkene → C radical; C radical + HBr → product + Br•. This works <b>only with HBr</b>. For HCl and HI one of the two propagation steps is too far uphill, so peroxides have no effect.</p>
<div class="lx"><b>Example 8 · Choosing conditions.</b> <p>Make 1-bromohexane from 1-hexene: Br must go on the end carbon, <b>HBr, ROOR</b>. Make 2-bromohexane: <b>HBr alone</b>. Make 3-bromo-1-hexene: the double bond stays and the allylic position reacts, <b>NBS, light</b> (with 1-bromo-2-hexene as the other product).</p></div>

<h3>8. Radical polymerization</h3>
<p>If the carbon radical meets another alkene instead of HBr, it adds to it. The new radical adds to the next, and a chain of thousands of units grows.</p>
<figure class="lf">{f7}<figcaption><b>Figure 7.</b> Each addition puts the radical on the carbon bearing X, where it is most stable. That is why the units line up head to tail.</figcaption></figure>
<table><tr><th>Monomer</th><th>X</th><th>Polymer</th></tr>
<tr><td>ethylene, CH<sub>2</sub>=CH<sub>2</sub></td><td>H</td><td>polyethylene</td></tr>
<tr><td>vinyl chloride</td><td>Cl</td><td>poly(vinyl chloride), PVC</td></tr>
<tr><td>styrene</td><td>C<sub>6</sub>H<sub>5</sub></td><td>polystyrene</td></tr>
<tr><td>acrylonitrile</td><td>CN</td><td>polyacrylonitrile (acrylic fibre)</td></tr>
<tr><td>tetrafluoroethylene, CF<sub>2</sub>=CF<sub>2</sub></td><td>all F</td><td>PTFE (Teflon)</td></tr></table>
<div class="lx"><b>Example 9 · Monomer and polymer.</b> <p><b>Forward:</b> change C=C to C–C, keep every substituent, and put open bonds at both carbons in brackets. Propene, CH<sub>2</sub>=CHCH<sub>3</sub>, gives –[CH<sub>2</sub>–CH(CH<sub>3</sub>)]<sub>n</sub>–. <b>Backward:</b> the chain …CH<sub>2</sub>–CCl<sub>2</sub>–CH<sub>2</sub>–CCl<sub>2</sub>… repeats every two carbons, so the monomer is <b>CH<sub>2</sub>=CCl<sub>2</sub></b>.</p></div>

<h3>9. Radicals and oxygen: antioxidants</h3>
<p>O<sub>2</sub> reacts with carbon radicals to give peroxy radicals, ROO•, which take hydrogens from other molecules and carry on the chain. This <b>autoxidation</b> turns fats rancid at their allylic positions and makes explosive peroxides in old bottles of ether. <b>Antioxidants</b> such as vitamin E and BHT are phenols: they give up the O–H hydrogen easily and form a radical so stabilized that the chain stops.</p>

<h3>10. Common mistakes</h3>
<ul><li>Choosing 3° as the major chlorination product without counting hydrogens.</li>
<li>Rearranging a radical. Hydride and methyl shifts belong to carbocations.</li>
<li>Writing H• as a leaving radical. Propagation removes H with a halogen radical, as H–X.</li>
<li>Calling R• + X• a propagation step. It destroys two radicals.</li>
<li>Drawing one allylic product when the two resonance forms are different.</li>
<li>Using the peroxide effect with HCl or HI.</li>
<li>Drawing a C=C in the polymer backbone. The π bond is used up.</li></ul>

<h3>11. Check yourself</h3>
<ul><li>What are the percentages of the two monochlorides of propane? (Answer: 6 to 7.6, or 44% and 56%.)</li>
<li>How many monochlorination products does 2,2-dimethylpropane give? (One.)</li>
<li>Give the main product of methylcyclohexane with Br<sub>2</sub> and light. (1-Bromo-1-methylcyclohexane.)</li>
<li>Which hydrogen of propylbenzene does NBS replace? (One on the CH<sub>2</sub> next to the ring.)</li>
<li>Why does a chlorination of butane give optically inactive 2-chlorobutane? (The flat radical is attacked equally from both faces.)</li></ul>

<h3>Summary</h3>
<ul><li>Fishhook arrows move one electron. Initiation makes radicals, propagation passes them on, termination removes them.</li>
<li>Radical stability: methyl &lt; 1° &lt; 2° &lt; 3° &lt; allylic ≈ benzylic. No rearrangements; new stereocenters come out mixed.</li>
<li>Chlorination 1 : 3.8 : 5, times the number of H. Bromination about 1 : 80 : 1600, because its transition state is late.</li>
<li>NBS with light brominates allylic and benzylic positions; check both resonance forms.</li>
<li>HBr + ROOR adds anti-Markovnikov. Alkenes with a radical initiator give head-to-tail polymers.</li></ul>
'''

assert round(6 / 21.2 * 100) == 28 and round(9 / 14 * 100) == 64 and [round(v / 21.6 * 100) for v in (6, 5, 7.6, 3)] == [28, 23, 35, 14] and round(1600 / 1609 * 100, 1) == 99.4 and round(6 / 13.6 * 100) == 44
open('ch10.html', 'w').write(html)
print('ch10.html', len(html), 'chars')
