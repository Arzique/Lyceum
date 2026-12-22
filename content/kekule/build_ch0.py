# builds ch0.html: expanded Chapter 0 lesson of Kekule (Toolbox: general chemistry for organic). Run from this folder.
from radfigs import *

S = sub
def sup(t): return '<tspan baseline-shift="super" font-size="75%%">%s</tspan>' % t

# ---- Figure 1: bond-line to formula (3-buten-2-ol style: 4-penten-2-ol) ----
s = ''
P = [(40, 112), (74, 92), (108, 112), (142, 92), (176, 112)]
s += ''.join(dbl(*P[i], *P[i + 1]) if i == 3 else ln(*P[i], *P[i + 1]) for i in range(4)) + ln(74, 92, 74, 66) + txt(74, 58, 'OH', 'at')
s += txt(108, 150, 'bond-line drawing', 'sm') + arrow(200, 100, 252)
Q = [(284, 100), (364, 100), (444, 100), (524, 100), (604, 100)]
for p, t in zip(Q, ('CH' + S(3), 'CH', 'CH' + S(2), 'CH', 'CH' + S(2))): s += atom(p, t)
for i in range(4): s += bond(Q[i], Q[i + 1], 2 if i == 3 else 1, 20)
s += ln(364, 88, 364, 64) + txt(364, 56, 'OH', 'at')
for p, t in zip(Q, ('1 bond drawn', '3 drawn', '2 drawn', '3 drawn', '2 drawn')): s += txt(p[0], 128, t, 'sm')
for p, t in zip(Q, ('+ 3 H', '+ 1 H', '+ 2 H', '+ 1 H', '+ 2 H')): s += ctx(p[0], 144, t, AMB, bold=True)
s += txt(444, 176, 'C' + S(5) + 'H' + S(10) + 'O  (9 H on carbon + 1 on oxygen)', 'ti')
f1 = svg(680, 190, 'A five-carbon bond-line drawing with an OH group and a double bond, beside the same molecule with every carbon and its hydrogens written out, giving C5H10O', s)

# ---- Figure 2: bonding patterns ----
s = ''
cols = [('−1', PNK, 'one bond fewer, one lone pair more'), ('0', GRY, 'the normal pattern'), ('+1', SKY, 'one bond more, one lone pair fewer')]
CX = (230, 385, 540)
for (q, c, _), x in zip(cols, CX): s += ctx(x, 24, 'formal charge ' + q, c, bold=True, size=13)
def patt(x, y, el, bonds, lone):
    t = atom((x, y), el)
    for d in bonds: t += ln(x + 12 * math.cos(math.radians(d)), y - 12 * math.sin(math.radians(d)), x + 32 * math.cos(math.radians(d)), y - 32 * math.sin(math.radians(d)))
    for d in lone: t += lp(x, y, d, 15)
    return t
rows = [('C', [([90, 210, 330], [30]), ([0, 90, 180, 270], []), ([90, 210, 330], [])], ('3 bonds, 1 lone pair', '4 bonds', '3 bonds, no lone pair')),
        ('N', [([0, 180], [90, 270]), ([90, 210, 330], [30]), ([0, 90, 180, 270], [])], ('2 bonds, 2 lone pairs', '3 bonds, 1 lone pair', '4 bonds')),
        ('O', [([180], [0, 90, 270]), ([0, 180], [90, 270]), ([90, 210, 330], [30])], ('1 bond, 3 lone pairs', '2 bonds, 2 lone pairs', '3 bonds, 1 lone pair'))]
for r, (el, ps, labs) in enumerate(rows):
    y = 78 + r * 108
    s += txt(70, y + 6, {'C': 'carbon (4)', 'N': 'nitrogen (5)', 'O': 'oxygen (6)'}[el], 'ti')
    for (b, l), lab, x in zip(ps, labs, CX): s += patt(x, y, el, b, l) + txt(x, y + 50, lab, 'sm')
f2 = svg(680, 356, 'A three by three grid showing carbon, nitrogen and oxygen with formal charges minus one, zero and plus one, with their bonds and lone pairs', s)

# ---- Figure 3: electronegativity ----
els = [('F', 3.98, PNK), ('O', 3.44, PNK), ('Cl', 3.16, PNK), ('N', 3.04, PNK), ('Br', 2.96, PNK), ('I', 2.66, GRY), ('S', 2.58, GRY), ('C', 2.55, AMB), ('H', 2.20, GRY), ('B', 2.04, SKY), ('Mg', 1.31, SKY), ('Li', 0.98, SKY)]
s = txt(20, 24, 'Electronegativity (Pauling)', 'ti', 'start')
for i, (e, v, c) in enumerate(els):
    x = 40 + i * 51
    s += rect(x, 176 - v * 32, 34, v * 32, c, .85) + txt(x + 17, 194, e, 'at') + ctx(x + 17, 190 - v * 32, '%.2f' % v, '#ffffff', size=11)
yc = 176 - 2.55 * 32
s += path('M 34 %.1f L 650 %.1f' % (yc, yc), AMB, 1.2, True) + ctx(652, yc - 6, 'carbon', AMB, 'end', 11)
f3 = svg(680, 206, 'Bar chart of electronegativity from fluorine 3.98 down to lithium 0.98, with a dashed line at carbon 2.55', s)

# ---- Figure 4: polarity of molecules ----
def dip(x1, y1, x2, y2, c=PNK):
    a = math.atan2(y2 - y1, x2 - x1); h = lambda t: '%.1f,%.1f' % (x2 - 9 * math.cos(a + t), y2 - 9 * math.sin(a + t))
    mx, my = x1 + 7 * math.cos(a), y1 + 7 * math.sin(a)
    return path('M %.1f %.1f L %.1f %.1f' % (x1, y1, x2 - 5 * math.cos(a), y2 - 5 * math.sin(a)), c, 1.8) + '<polygon points="%.1f,%.1f %s %s" style="fill:%s"/>' % (x2, y2, h(.45), h(-.45), c) + path('M %.1f %.1f L %.1f %.1f' % (mx + 4 * math.sin(a), my - 4 * math.cos(a), mx - 4 * math.sin(a), my + 4 * math.cos(a)), c, 1.8)
s = ''
a, b, c = (50, 84), (110, 84), (170, 84)
s += atom(a, 'O') + atom(b, 'C') + atom(c, 'O') + bond(a, b, 2) + bond(b, c, 2) + dip(98, 62, 56, 62) + dip(122, 62, 164, 62) + txt(110, 132, 'CO' + S(2) + ': dipoles cancel', 'sm') + ctx(110, 150, 'nonpolar', GRY, bold=True)
o, h1, h2 = (340, 66), (296, 104), (384, 104)
s += atom(o, 'O') + atom(h1, 'H') + atom(h2, 'H') + bond(o, h1) + bond(o, h2) + lp(340, 66, 55) + lp(340, 66, 125) + dip(340, 112, 340, 82) + txt(340, 132, 'H' + S(2) + 'O: dipoles add up', 'sm') + ctx(340, 150, 'polar', PNK, bold=True)
k, cl, hh = (570, 80), (570, 38), None
s += atom(k, 'C') + atom(cl, 'Cl') + bond(k, cl) + atom((526, 104), 'H') + atom((614, 104), 'H') + bond(k, (526, 104)) + atom((570, 112), 'H') + bond(k, (614, 104)) + ln(570, 90, 570, 100) + dip(592, 76, 592, 40) + txt(570, 136, 'CH' + S(3) + 'Cl: one strong dipole', 'sm') + ctx(570, 154, 'polar', PNK, bold=True)
f4 = svg(680, 164, 'Carbon dioxide with two opposite dipole arrows that cancel, water with dipoles adding upward toward oxygen, and chloromethane with one dipole toward chlorine', s)

# ---- Figure 5: oxidation ladder ----
s = txt(20, 24, 'Oxidation state of the carbon', 'ti', 'start')
st = [('CH' + S(4), 'methane', '−4'), ('CH' + S(3) + 'OH', 'alcohol', '−2'), ('H' + S(2) + 'C=O', 'aldehyde', '0'), ('HCO' + S(2) + 'H', 'acid', '+2'), ('CO' + S(2), 'carbon dioxide', '+4')]
for i, (f, n, q) in enumerate(st):
    x, y = 80 + i * 130, 168 - i * 26
    s += frame(x - 48, y - 20, 96, 34, AMB) + txt(x, y + 2, f, 'at') + txt(x, y + 30, n, 'sm') + ctx(x, y - 28, q, AMB, bold=True, size=14)
s += path('M 250 206 L 610 134', GRN, 1.6) + '<polygon points="618,132 608,130 610,139" style="fill:%s"/>' % GRN + ctx(500, 196, 'oxidation: more C–O bonds, fewer C–H', GRN, 'start', 12).replace('x="500.0"', 'x="420.0"')
f5 = svg(680, 216, 'A rising staircase from methane at minus 4 through methanol, formaldehyde and formic acid to carbon dioxide at plus 4', s)

html = f'''<p>Organic chemistry assumes a handful of skills from general chemistry. None is hard, but each one is used on almost every page that follows. If you cannot place the lone pairs, you cannot draw a curved arrow; if you cannot see which carbon is δ+, you cannot predict where a nucleophile goes. Work through this chapter once, and come back whenever a later one feels shaky.</p>
<p>By the end you should be able to read a formula from a bond-line drawing, compute a molar mass, draw lone pairs and formal charges by pattern, decide which bonds and molecules are polar, assign the oxidation state of a carbon, and balance a combustion equation.</p>

<h3>1. Valence electrons and the octet</h3>
<p>Atoms bond with their outer, <b>valence</b> electrons. For the main groups the count comes straight from the column: C 4, N 5, O 6, halogens 7, H 1. Second-row atoms (C, N, O, F) can hold <b>at most eight</b> electrons. This is the one rule with no exceptions in this course: a carbon with five bonds is always wrong. They can hold fewer: a carbocation has six. Third-row atoms such as P and S can go beyond eight.</p>
<p>An atom's usual number of bonds is the number of electrons it needs to reach eight: C 4, N 3, O 2, halogen 1, H 1.</p>

<h3>2. Drawing a Lewis structure</h3>
<ol><li>Add up the valence electrons. Add one for each negative charge; subtract one for each positive charge.</li><li>Join the atoms with single bonds. H and halogens go on the outside.</li><li>Complete the octets of the outer atoms with lone pairs, then put what is left on the central atom.</li><li>If a central atom has less than an octet, turn a neighbour's lone pair into a double or triple bond.</li><li>Assign formal charges.</li></ol>
<div class="lx"><b>Example 1 · Formaldehyde, CH<sub>2</sub>O.</b> <p>Electrons: 4 + 2 + 6 = 12. Three single bonds (C–H, C–H, C–O) use 6. Six are left, all on O as three lone pairs. Carbon has only six electrons, so one O lone pair becomes a second bond: <b>H<sub>2</sub>C=O with two lone pairs on O</b>. Count: 4 bonds + 2 lone pairs = 12 electrons ✓.</p></div>

<h3>3. Formal charge</h3>
<p style="text-align:center"><b>formal charge = valence electrons − nonbonding electrons − number of bonds</b></p>
<p>A double bond counts as two bonds. The formal charges must add up to the charge of the whole species. Rather than compute every time, learn the patterns.</p>
<figure class="lf">{f2}<figcaption><b>Figure 1.</b> The nine patterns that cover nearly all of organic chemistry. The number of valence electrons is in parentheses. For halogens: 1 bond is neutral, 0 bonds is −1, 2 bonds is +1.</figcaption></figure>
<div class="lx"><b>Example 2 · Nitromethane, CH<sub>3</sub>NO<sub>2</sub>.</b> <p>N has four bonds (one to C, one to O<sup>a</sup>, two to O<sup>b</sup>) and no lone pair: 5 − 0 − 4 = <b>+1</b>. O<sup>a</sup> has one bond and three lone pairs: 6 − 6 − 1 = <b>−1</b>. O<sup>b</sup> has two bonds and two lone pairs: <b>0</b>. The total is 0 ✓.</p></div>
<div class="lx"><b>Example 3 · Lone pairs from the charge.</b> <p>Textbooks often leave lone pairs out. The pattern tells you how many are hidden. An O<sup>−</sup> with one bond has <b>three</b>. An NH<sub>4</sub><sup>+</sup> nitrogen has <b>none</b>. A neutral NH<sub>2</sub> group on carbon has <b>one</b>. A C<sup>−</sup> with three bonds has <b>one</b>; a C<sup>+</sup> has <b>none</b>.</p></div>

<h3>4. From drawing to formula</h3>
<p>In a bond-line drawing every corner and every line end is a carbon. Hydrogens on carbon are not shown: give each carbon enough to reach four bonds. Hydrogens on O and N are always shown.</p>
<figure class="lf">{f1}<figcaption><b>Figure 2.</b> Count the bonds you can see at each carbon and fill up to four.</figcaption></figure>
<p>A quick check on any formula: a compound with only C, H and O always has an <b>even</b> number of H. Each N or halogen changes that by one.</p>
<h3>5. Molar mass and percent composition</h3>
<p>Molar mass is the sum of (count × atomic mass): C 12.011, H 1.008, N 14.007, O 15.999, Cl 35.45, Br 79.904.</p>
<div class="lx"><b>Example 4 · Aspirin, C<sub>9</sub>H<sub>8</sub>O<sub>4</sub>.</b> <p>9(12.011) + 8(1.008) + 4(15.999) = 108.099 + 8.064 + 63.996 = <b>180.16 g/mol</b>. Percent carbon: 108.099/180.16 = <b>60.0%</b>. A 0.500 g sample is 0.500/180.16 = <b>2.78 × 10<sup>−3</sup> mol</b>.</p></div>
<div class="lx"><b>Example 5 · Formula from percentages.</b> <p>A compound is 52.1% C, 13.1% H and 34.7% O, with molar mass 46 g/mol. In 100 g: C 52.1/12.011 = 4.34 mol; H 13.1/1.008 = 13.0; O 34.7/15.999 = 2.17. Divide by the smallest: 2 : 6 : 1. The empirical formula is C<sub>2</sub>H<sub>6</sub>O, mass 46, so the molecular formula is the same: <b>C<sub>2</sub>H<sub>6</sub>O</b>. It could be ethanol or dimethyl ether; a formula alone does not say which.</p></div>

<h3>6. Electronegativity and polar bonds</h3>
<figure class="lf">{f3}<figcaption><b>Figure 3.</b> Anything taller than carbon pulls electrons away from it and leaves the carbon δ+. Metals do the reverse and leave it δ−.</figcaption></figure>
<p>The bigger the difference, the more polar the bond. Below about 0.5 call it nonpolar covalent (C–H is 0.35). Between 0.5 and about 1.8 it is polar covalent (C–O 0.89, C–Cl 0.61). Above that it is mostly <b>ionic</b>, the case of a metal with a nonmetal, such as NaCl. These limits are only guides; there is no sharp line.</p>
<p>Polar bonds decide where reactions happen. In CH<sub>3</sub>Br the carbon is δ+ and attracts nucleophiles. In CH<sub>3</sub>MgBr the carbon is δ− and <b>is</b> the nucleophile.</p>
<div class="lx"><b>Example 6 · Ionic, covalent or both?</b> <p>NaCl: metal and nonmetal, <b>ionic</b>. CH<sub>3</sub>OH: only nonmetals, <b>covalent</b>. CH<sub>3</sub>CO<sub>2</sub>Na: <b>both</b>, since covalent bonds hold the acetate together and an ionic attraction holds it to Na<sup>+</sup>. Look for a metal ion, or for ammonium (NH<sub>4</sub>Cl is ionic with no metal at all).</p></div>

<h3>7. Polar molecules</h3>
<p>A molecule is polar if its bond dipoles do not cancel. You need the <b>shape</b> as well as the bonds.</p>
<figure class="lf">{f4}<figcaption><b>Figure 4.</b> Dipole arrows point toward the negative end. In CO<sub>2</sub> they are equal and opposite. In water, which is bent, they add.</figcaption></figure>
<div class="lx"><b>Example 7 · Polar or not?</b> <p>CCl<sub>4</sub>: four equal dipoles in a tetrahedron, <b>nonpolar</b>. CHCl<sub>3</sub>: <b>polar</b>. <i>trans</i>-1,2-Dichloroethene: the C–Cl dipoles point opposite ways, <b>nonpolar</b>. The <i>cis</i> isomer: both on the same side, <b>polar</b>. NH<sub>3</sub>: pyramidal, <b>polar</b>; BF<sub>3</sub>: flat, <b>nonpolar</b>.</p></div>
<p>Polarity controls physical properties. Hydrogen bonding (H on N, O or F) is the strongest attraction between small molecules, then dipole–dipole, then London forces, which grow with size. That is why ethanol (78 °C) boils far above dimethyl ether (−24 °C) with the same formula.</p>

<h3>8. Oxidation state of carbon</h3>
<p>For each bond at the carbon you are looking at, add <b>−1 for a bond to H</b> (or a metal), <b>0 for a bond to C</b>, and <b>+1 for a bond to O, N or a halogen</b>. Count a double bond twice.</p>
<figure class="lf">{f5}<figcaption><b>Figure 5.</b> Each step to the right trades a C–H bond for a C–O bond and raises the carbon by 2.</figcaption></figure>
<div class="lx"><b>Example 8 · Oxidized, reduced or neither?</b> <p>CH<sub>3</sub>CH<sub>2</sub>OH → CH<sub>3</sub>CHO: C1 goes from (H, H, O, C) = −1 to (H, O, O, C) = +1, an <b>oxidation</b>. CH<sub>2</sub>=CH<sub>2</sub> + H<sub>2</sub> → CH<sub>3</sub>CH<sub>3</sub>: each C goes from −2 to −3, a <b>reduction</b>. CH<sub>2</sub>=CH<sub>2</sub> + H<sub>2</sub>O → CH<sub>3</sub>CH<sub>2</sub>OH: one carbon −2 → −3, the other −2 → −1, total unchanged, <b>neither</b>. CH<sub>3</sub>Cl → CH<sub>3</sub>OH: Cl and O both count +1, <b>neither</b>.</p></div>

<h3>9. Balancing combustion</h3>
<p>Complete combustion of a compound with C, H and O gives CO<sub>2</sub> and H<sub>2</sub>O. Balance <b>C first, then H, then O last</b>, because O<sub>2</sub> is the only place where oxygen can be adjusted by itself. If you need half an O<sub>2</sub>, double everything.</p>
<div class="lx"><b>Example 9 · 1-Propanol, C<sub>3</sub>H<sub>8</sub>O.</b> <p>C: 3 CO<sub>2</sub>. H: 4 H<sub>2</sub>O. O on the right: 6 + 4 = 10; the alcohol brings 1, so 9 must come from O<sub>2</sub>, which is 9/2. Double: <b>2 C<sub>3</sub>H<sub>8</sub>O + 9 O<sub>2</sub> → 6 CO<sub>2</sub> + 8 H<sub>2</sub>O</b>. Check O: 2 + 18 = 20 and 12 + 8 = 20 ✓.</p></div>
<div class="lx"><b>Example 10 · Working back from the products.</b> <p>Burning 0.150 g of a hydrocarbon gives 0.440 g CO<sub>2</sub> and 0.270 g H<sub>2</sub>O. C: 0.440/44.01 = 0.0100 mol. H: 2 × 0.270/18.015 = 0.0300 mol. Ratio 1 : 3, so CH<sub>3</sub> is the empirical formula and the only possible molecule is <b>C<sub>2</sub>H<sub>6</sub></b>, ethane.</p></div>
<div class="lx"><b>Example 11 · Limiting reactant and yield.</b> <p>5.00 g of 1-butene (56.11 g/mol) reacts with 10.0 g of HBr (80.91 g/mol) to give 9.50 g of 2-bromobutane (137.02 g/mol). Moles: 0.0891 butene, 0.124 HBr. They react 1 : 1, so <b>butene is limiting</b>. Theoretical yield 0.0891 × 137.02 = 12.2 g. Percent yield 9.50/12.2 = <b>77.8%</b>.</p></div>

<h3>10. Common mistakes</h3>
<ul><li>Giving carbon five bonds. Count the hidden hydrogens before you add a bond.</li>
<li>Counting a bond as two electrons in the formal charge. Each atom owns one electron of each bond.</li>
<li>Thinking that a formal charge shows where the electrons really are. In H<sub>3</sub>O<sup>+</sup> the + is on O, yet O is still the electron-rich atom and the H's are the electron-poor ones.</li>
<li>Calling a molecule polar because its bonds are polar. Check the shape.</li>
<li>Calling the addition of water or HBr to an alkene an oxidation.</li>
<li>Balancing O before C and H.</li></ul>

<h3>11. Check yourself</h3>
<ul><li>What is the formal charge on the N of (CH<sub>3</sub>)<sub>4</sub>N? (+1.)</li>
<li>How many lone pairs are on the oxygen of CH<sub>3</sub>O<sup>−</sup>? (Three.)</li>
<li>What is the formula of cyclohexanol, and its molar mass? (C<sub>6</sub>H<sub>12</sub>O, 100.16 g/mol.)</li>
<li>What is the oxidation state of the central carbon of acetone, (CH<sub>3</sub>)<sub>2</sub>C=O? (+2.)</li>
<li>Balance the combustion of benzene, C<sub>6</sub>H<sub>6</sub>. (2 C<sub>6</sub>H<sub>6</sub> + 15 O<sub>2</sub> → 12 CO<sub>2</sub> + 6 H<sub>2</sub>O.)</li></ul>

<h3>Summary</h3>
<ul><li>C, N, O and F never exceed eight electrons. Usual bonds: C 4, N 3, O 2, halogen 1.</li>
<li>Formal charge = valence − nonbonding electrons − bonds. One more bond than usual is +1, one fewer (with an extra lone pair) is −1.</li>
<li>Bond-line drawings hide the H's on carbon: fill to four bonds.</li>
<li>Electronegativity F &gt; O &gt; Cl &gt; N &gt; Br &gt; I ≈ S ≈ C &gt; H &gt; metals. The less electronegative atom is δ+.</li>
<li>Polar molecule = polar bonds that do not cancel.</li>
<li>Oxidation state of C: −1 per H, 0 per C, +1 per O, N or halogen. Combustion: balance C, H, then O.</li></ul>
'''
M = lambda c, h, o=0: 12.011 * c + 1.008 * h + 15.999 * o
assert abs(M(9, 8, 4) - 180.16) < .01 and abs(M(6, 12, 1) - 100.16) < .01 and round(108.099 / 180.16 * 100, 1) == 60.0
by = 5 / 56.11 * 137.02; assert abs(by - 12.2) < .05 and abs(9.5 / by * 100 - 77.8) < .1
open('ch0.html', 'w').write(html)
print('ch0.html', len(html), 'chars')
