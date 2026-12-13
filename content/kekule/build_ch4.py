# builds ch4.html: expanded Chapter 4 lesson of Kekule (Acids and bases)
import math
from ch_helpers import *
def curved(x1, y1, c1x, c1y, c2x, c2y, x2, y2):
    ang = math.atan2(y2 - c2y, x2 - c2x)
    h = 9
    p1 = (x2 - h * math.cos(ang - 0.45), y2 - h * math.sin(ang - 0.45))
    p2 = (x2 - h * math.cos(ang + 0.45), y2 - h * math.sin(ang + 0.45))
    return '<path class="arrc" d="M %d %d C %d %d %d %d %d %d"/><polygon class="arrh2" points="%d,%d %.1f,%.1f %.1f,%.1f"/>' % (x1, y1, c1x, c1y, c2x, c2y, x2, y2, x2, y2, p1[0], p1[1], p2[0], p2[1])

def acetate(cx, cy, kind):
    # kind: 'A' (C=O up, O- lower right), 'B' (O- up, C=O lower right), 'H' (hybrid)
    s = ln(cx, cy, cx - 45, cy + 26) + txt(cx - 56, cy + 44, 'CH₃')
    up = (cx, cy - 46)
    lo = (cx + 40, cy + 24)
    if kind == 'A':
        s += dbl(cx, cy, up[0], up[1] + 8) + ln(cx, cy, lo[0] - 7, lo[1] - 4)
        s += txt(up[0], up[1] - 2, 'O') + txt(lo[0] + 6, lo[1] + 14, 'O') + txt(lo[0] + 20, lo[1] + 12, '−', 'ti')
    elif kind == 'B':
        s += ln(cx, cy, up[0], up[1] + 8) + dbl(cx, cy, lo[0] - 7, lo[1] - 4)
        s += txt(up[0], up[1] - 2, 'O') + txt(up[0] + 13, up[1] - 8, '−', 'ti') + txt(lo[0] + 6, lo[1] + 14, 'O')
    else:
        s += ln(cx, cy, up[0], up[1] + 8).replace('class="b"', 'class="b" stroke-dasharray="5 3"') + ln(cx, cy, lo[0] - 7, lo[1] - 4).replace('class="b"', 'class="b" stroke-dasharray="5 3"')
        s += txt(up[0], up[1] - 2, 'O') + txt(up[0] + 14, up[1] - 6, 'δ−', 'sm', 'start') + txt(lo[0] + 6, lo[1] + 14, 'O') + txt(lo[0] + 18, lo[1] + 8, 'δ−', 'sm', 'start')
    s += txt(cx - 8, cy - 6, 'C', 'sm', 'end')
    return s

def svg(w, h, label, inner):
    return '<svg viewBox="0 0 %d %d" role="img" aria-label="%s">%s</svg>' % (w, h, label, inner)

# ---- Figure 1: proton transfer acetic acid + hydroxide
s = txt(20, 26, 'A proton transfer: two curved arrows', 'ti', 'start')
cx, cy = 110, 120
s += ln(cx, cy, cx - 45, cy + 26) + txt(cx - 56, cy + 44, 'CH₃')
s += dbl(cx, cy, cx, cy - 38) + txt(cx, cy - 46, 'O')
s += ln(cx, cy, cx + 33, cy + 19) + txt(cx + 44, cy + 30, 'O')
s += ln(cx + 54, cy + 26, cx + 84, cy + 26) + txt(cx + 94, cy + 31, 'H')
s += txt(cx + 175, cy + 31, 'O', 'at') + txt(cx + 193, cy + 31, 'H', 'at', 'start') + txt(cx + 181, cy + 20, '−', 'ti', 'start')
s += txt(cx + 175, cy + 14, '··', 'ti') + txt(cx + 162, cy + 34, ':', 'ti')
s += curved(cx + 165, cy + 22, cx + 150, cy - 10, cx + 112, cy - 10, cx + 98, cy + 14)    # O lone pair -> H
s += curved(cx + 70, cy + 32, cx + 70, cy + 64, cx + 50, cy + 64, cx + 46, cy + 44)        # O-H bond -> O
s += txt(350, cy + 34, '⇌', 'big')
px = 450
s += ln(px, cy, px - 45, cy + 26) + txt(px - 56, cy + 44, 'CH₃')
s += dbl(px, cy, px, cy - 38) + txt(px, cy - 46, 'O')
s += ln(px, cy, px + 33, cy + 19) + txt(px + 44, cy + 30, 'O') + txt(px + 58, cy + 22, '−', 'ti')
s += txt(px + 120, cy + 31, 'H–O–H', 'at')
s += txt(110, 222, 'acid (pKa 4.8)', 'sm') + txt(290, 222, 'base', 'sm') + txt(450, 222, 'conjugate base', 'sm') + txt(575, 222, 'conj. acid (15.7)', 'sm')
s += txt(320, 250, 'Arrow 1: a lone pair on the base takes the proton. Arrow 2: the O–H bond electrons stay behind on oxygen.', 'sm')
f1 = svg(640, 262, 'Acetic acid giving a proton to hydroxide, drawn with two curved arrows, forming acetate and water', s)

# ---- Figure 2: pKa ladder
s = txt(20, 26, 'The pKa scale: stronger acids on the left', 'ti', 'start')
X = lambda p: 40 + (p + 10) * 9.4
s += '<line class="ax" x1="%.1f" y1="130" x2="%.1f" y2="130"/>' % (X(-10), X(52))
for p in range(-10, 51, 10):
    s += '<line class="ax" x1="%.1f" y1="125" x2="%.1f" y2="135"/>' % (X(p), X(p)) + txt(X(p), 150, str(p), 'sm')
acids = [('HCl', -7, 1), ('H₃O⁺', -1.7, -1), ('CH₃COOH', 4.8, 1), ('NH₄⁺', 9.2, -1), ('PhOH', 10, 2), ('H₂O', 15.7, -2), ('EtOH', 16, 1),
         ('HC≡CH', 25, -1), ('H₂', 35, 1), ('NH₃', 38, -1), ('CH₂=CH₂', 44, 1), ('CH₃CH₃', 50, -1)]
for name, p, lvl in acids:
    y = 130 - 26 * lvl if lvl > 0 else 130 - 26 * lvl + 22
    s += '<line class="b2" x1="%.1f" y1="130" x2="%.1f" y2="%.1f"/>' % (X(p), X(p), y + (6 if lvl > 0 else -14))
    s += txt(X(p), y, name, 'sm')
    s += '<circle class="cc" cx="%.1f" cy="130" r="3"/>' % X(p)
s += txt(X(-10), 238, '← stronger acid, weaker conjugate base', 'sm', 'start') + txt(X(52), 238, 'weaker acid, stronger conjugate base →', 'sm', 'end')
f2 = svg(640, 250, 'A pKa scale from minus 10 to 50 with common acids placed on it', s)

# ---- Figure 3: conjugate base stability (resonance) acetate vs ethoxide
s = txt(20, 26, 'Same atom, different stability: resonance spreads the charge', 'ti', 'start')
s += acetate(130, 120, 'H')
s += txt(130, 200, 'acetate: −1 shared by two O', 'sm') + txt(130, 218, 'acetic acid pKa 4.8', 'ti')
ex = 430
s += ln(ex - 80, 140, ex - 50, 120) + ln(ex - 50, 120, ex - 20, 140) + ln(ex - 20, 140, ex + 8, 124) + txt(ex + 18, 128, 'O', 'at') + txt(ex + 32, 118, '−', 'ti')
s += txt(ex - 30, 200, 'ethoxide: −1 on one O', 'sm') + txt(ex - 30, 218, 'ethanol pKa 16', 'ti')
s += txt(320, 246, 'pKa differs by about 11 units: acetic acid is roughly 10¹¹ times stronger.', 'sm')
f3 = svg(640, 256, 'Acetate ion with its charge spread over two oxygens compared with ethoxide with the charge on one oxygen', s)

# ---- Figure 4: induction and orbital effects as bar charts
s = txt(20, 26, 'Induction and hybridization, in numbers', 'ti', 'start')
s += '<line class="ax" x1="30" y1="200" x2="300" y2="200"/>'
ind = [('CH₃COOH', 4.76), ('ClCH₂COOH', 2.86), ('Cl₂CHCOOH', 1.29), ('Cl₃CCOOH', 0.65)]
for i, (n, p) in enumerate(ind):
    x = 40 + i * 66
    s += '<rect style="fill:#38bdf8" x="%d" y="%.1f" width="44" height="%.1f" rx="3"/>' % (x, 200 - p * 28, p * 28)
    s += txt(x + 22, 194 - p * 28, '%.2f' % p, 'sm') + txt(x + 22, 216, n, 'sm')
s += txt(165, 244, 'more Cl pulling: lower pKa (stronger)', 'sm')
s += '<line class="ax" x1="360" y1="200" x2="620" y2="200"/>'
orb = [('sp³ C–H', 50, 'ethane'), ('sp² C–H', 44, 'ethene'), ('sp C–H', 25, 'ethyne')]
for i, (n, p, nm) in enumerate(orb):
    x = 380 + i * 82
    s += '<rect class="bar2" x="%d" y="%.1f" width="52" height="%.1f" rx="3"/>' % (x, 200 - p * 2.9, p * 2.9)
    s += txt(x + 26, 194 - p * 2.9, str(p), 'sm') + txt(x + 26, 216, n, 'sm') + txt(x + 26, 230, nm, 'sm')
s += txt(490, 250, 'more s character: lone pair held closer, lower pKa', 'sm')
f4 = svg(640, 262, 'Bar charts of pKa: chloroacetic acids getting stronger with more chlorine, and C–H acids getting stronger with more s character', s)

html = f'''<p>Almost every reaction in organic chemistry begins with one molecule giving electrons to another, and the simplest version of that event is an acid–base reaction: a base uses a lone pair to take a proton. This chapter treats acid–base chemistry as the training ground for everything that follows. You will learn the two definitions of acids and bases, how to read and use pK<sub>a</sub> values, how to predict which way an acid–base equilibrium lies, and how to explain acid strength from structure with four factors (atom, resonance, induction, orbital). Along the way you will draw your first full curved-arrow mechanisms. The same reasoning later tells you which proton a base removes, which leaving group leaves, and which nucleophile attacks.</p>

<h3>1. Two definitions</h3>
<ul><li><b>Brønsted–Lowry</b>: an acid is a proton (H<sup>+</sup>) donor and a base is a proton acceptor. When an acid HA gives up its proton it becomes its <b>conjugate base</b> A<sup>−</sup>; when a base B accepts one it becomes its <b>conjugate acid</b> BH<sup>+</sup>. Every Brønsted reaction has two acid/conjugate-base pairs.</li>
<li><b>Lewis</b>: an acid is an <b>electron-pair acceptor</b> and a base is an <b>electron-pair donor</b>. This is broader: BF<sub>3</sub>, AlCl<sub>3</sub>, FeBr<sub>3</sub> and carbocations are Lewis acids even though they have no proton to give. In mechanism language, a Lewis base that attacks carbon is called a <b>nucleophile</b> and a Lewis acid that accepts electrons is an <b>electrophile</b>.</li></ul>
<p>A Brønsted base is always a Lewis base too: it donates a lone pair to the proton. The two definitions describe the same electron movement from two angles.</p>

<h3>2. Drawing acid–base reactions with curved arrows</h3>
<p>A curved arrow shows where a <b>pair of electrons</b> goes. It starts at the electrons (a lone pair or a bond) and ends where they end up (an atom, or between two atoms to make a new bond). A proton transfer always needs two arrows: one from the base's lone pair to the proton, and one from the H–A bond onto A, which keeps those electrons as a new lone pair.</p>
<figure class="lf">{f1}<figcaption><b>Figure 1.</b> Acetic acid and hydroxide. The first arrow forms the new O–H bond in water; the second breaks the old O–H bond and leaves its electrons on acetate's oxygen, which becomes negative. Charge is conserved: −1 on the left, −1 on the right.</figcaption></figure>
<p>Arrows never start at a proton or a positive charge; protons have no electrons to move. Check every drawing by counting charges before and after: they must balance.</p>

<h3>3. pK<sub>a</sub>: measuring acid strength</h3>
<p>For HA + H<sub>2</sub>O ⇌ A<sup>−</sup> + H<sub>3</sub>O<sup>+</sup>, the acidity constant is K<sub>a</sub> = [A<sup>−</sup>][H<sub>3</sub>O<sup>+</sup>]/[HA], and pK<sub>a</sub> = −log K<sub>a</sub>. The numbers span a huge range, from about −10 for the strongest mineral acids to about 50 for alkanes, which is why the log scale is used (Figure 2). Remember three rules:</p>
<ul><li><b>Lower pK<sub>a</sub> means stronger acid.</b> Each unit is a factor of 10 in K<sub>a</sub>.</li>
<li><b>The stronger the acid, the weaker (more stable) its conjugate base.</b> HCl (pK<sub>a</sub> −7) gives Cl<sup>−</sup>, a very weak base; ethane (pK<sub>a</sub> 50) would give CH<sub>3</sub>CH<sub>2</sub><sup>−</sup>, an extremely strong base.</li>
<li>To compare the strength of <b>bases</b>, compare the pK<sub>a</sub> values of their <b>conjugate acids</b>: the higher the conjugate acid's pK<sub>a</sub>, the stronger the base. NH<sub>2</sub><sup>−</sup> (conjugate acid NH<sub>3</sub>, 38) is a far stronger base than HO<sup>−</sup> (conjugate acid H<sub>2</sub>O, 15.7).</li></ul>
<figure class="lf">{f2}<figcaption><b>Figure 2.</b> Approximate pK<sub>a</sub> values worth memorising. The positions matter more than the exact numbers: mineral acids below 0, carboxylic acids around 5, ammonium and phenol around 10, water and alcohols around 16, terminal alkynes 25, amines 38, alkenes 44, alkanes 50.</figcaption></figure>

<h3>4. Predicting the position of equilibrium</h3>
<p>Every acid–base reaction has an acid on each side. The equilibrium favours the side with the <b>weaker acid</b> (the higher pK<sub>a</sub>), which is also the side with the weaker base. Quantitatively, the equilibrium constant is</p>
<p style="text-align:center">K<sub>eq</sub> = 10<sup>(pK<sub>a</sub> of product acid − pK<sub>a</sub> of reactant acid)</sup></p>
<p>A difference of 2 pK<sub>a</sub> units gives K<sub>eq</sub> = 100: essentially complete. This is how chemists choose a base. To remove a proton completely, use a base whose conjugate acid has a pK<sub>a</sub> at least a few units <i>higher</i> than the acid you want to deprotonate. Hydroxide (conjugate acid 15.7) easily deprotonates a carboxylic acid (4.8) but not a terminal alkyne (25); for the alkyne you need amide, NH<sub>2</sub><sup>−</sup> (conjugate acid 38).</p>

<h3>5. Explaining acid strength: ARIO</h3>
<p>Acid strength is really a statement about the <b>stability of the conjugate base</b>: anything that stabilises the negative charge left behind makes the acid stronger. Four factors, checked roughly in this order, explain most comparisons.</p>
<ol>
<li><b>Atom.</b> Which atom carries the charge? Down a group, <b>size</b> wins: a larger atom spreads the charge over more volume, so HI &gt; HBr &gt; HCl &gt; HF and RSH (pK<sub>a</sub> ~10) &gt; ROH (~16). Across a row, <b>electronegativity</b> wins: CH<sub>4</sub> &lt; NH<sub>3</sub> &lt; H<sub>2</sub>O &lt; HF.</li>
<li><b>Resonance.</b> If the charge can be delocalised over several atoms, the base is more stable. Acetate shares its charge between two oxygens; ethoxide has it on one (Figure 3). Phenoxide spreads it into the ring, so phenol (10) sits between them.</li>
<li><b>Induction.</b> Electronegative atoms nearby pull electron density through σ bonds and stabilise the charge. The effect adds up with more such atoms and fades quickly with distance (Figure 4, left). 2,2,2-Trifluoroethanol (12.4) is far more acidic than ethanol (16).</li>
<li><b>Orbital.</b> A lone pair in an orbital with more <b>s character</b> is held closer to the nucleus and is more stable. So C–H acidity runs sp (25) &gt; sp<sup>2</sup> (44) &gt; sp<sup>3</sup> (50) (Figure 4, right), which is why terminal alkynes can be deprotonated and alkanes cannot.</li>
</ol>
<figure class="lf">{f3}<figcaption><b>Figure 3.</b> Resonance stabilisation of a conjugate base. In acetate the negative charge is shared equally by two oxygens (dashed bonds show the hybrid); in ethoxide it sits on a single oxygen. Both acids lose a proton from O–H, so the difference in strength comes almost entirely from this.</figcaption></figure>
<figure class="lf">{f4}<figcaption><b>Figure 4.</b> Left: each chlorine pulls electron density away from the carboxylate and stabilises it, lowering the pK<sub>a</sub>. Right: hybridisation of the carbon carrying the charge. Both effects are about the same idea, keeping the negative charge as close to the nuclei, or as spread out, as possible.</figcaption></figure>
<p>When factors conflict, the <b>atom</b> factor usually dominates: an O–H is more acidic than a C–H even when the C–H is helped by resonance, with a few exceptions (such as the C–H between two carbonyls, around 9 to 11, which you will meet later).</p>

<h3>6. Lewis acids and bases</h3>
<p>Many reactions have no proton transfer but still follow the same pattern: an electron-rich atom donates a pair to an electron-poor one. Boron trifluoride, with only six valence electrons on boron, accepts a lone pair from the oxygen of diethyl ether to form a stable complex; one curved arrow from O to B shows it. Metal halides such as AlCl<sub>3</sub> and FeBr<sub>3</sub> act the same way in aromatic substitution, and carbocations are Lewis acids that accept a pair from water or a halide. Learning to spot the electron-rich site (lone pairs, π bonds, negative charges) and the electron-poor site (empty orbitals, positive charges, δ+ atoms) is the single most useful habit in mechanisms.</p>

<h3>7. Acids and bases in water and in the body</h3>
<p>The pH of a solution and the pK<sub>a</sub> of an acid decide how much of the acid is in each form, through the Henderson–Hasselbalch relation: pH = pK<sub>a</sub> + log([A<sup>−</sup>]/[HA]). When pH = pK<sub>a</sub> the two forms are equal; each pH unit above the pK<sub>a</sub> multiplies the ratio [A<sup>−</sup>]/[HA] by 10. At the body's pH of 7.4, carboxylic acids (pK<sub>a</sub> about 4 to 5) exist almost entirely as carboxylate ions, and amines (conjugate acid pK<sub>a</sub> about 10) almost entirely as ammonium ions. That is why amino acids are drawn as zwitterions and why drug molecules are often sold as salts: the charged form dissolves in water.</p>

<h3>8. Worked examples</h3>
<div class="lx"><b>Example 1 · Label the pairs.</b>
<p>In NH<sub>3</sub> + HCl → NH<sub>4</sub><sup>+</sup> + Cl<sup>−</sup>, HCl is the acid and Cl<sup>−</sup> its conjugate base; NH<sub>3</sub> is the base and NH<sub>4</sub><sup>+</sup> its conjugate acid. Two arrows: N lone pair to H, and the H–Cl bond onto Cl.</p></div>
<div class="lx"><b>Example 2 · Which way does it go, and how far?</b>
<p>CH<sub>3</sub>COOH + NH<sub>3</sub> ⇌ CH<sub>3</sub>COO<sup>−</sup> + NH<sub>4</sub><sup>+</sup>. Reactant acid: acetic acid, pK<sub>a</sub> 4.8. Product acid: ammonium, 9.2. The weaker acid is on the product side, so products are favoured, with K<sub>eq</sub> = 10<sup>9.2 − 4.8</sup> ≈ <b>3 × 10<sup>4</sup></b>.</p></div>
<div class="lx"><b>Example 3 · Choosing a base.</b>
<p>Will NaOH deprotonate ethanol? Reactant acid ethanol (16), product acid water (15.7): K<sub>eq</sub> = 10<sup>−0.3</sup> ≈ 0.5, so only partly. Sodium hydride works completely, because its conjugate acid H<sub>2</sub> has pK<sub>a</sub> about 35. To deprotonate a terminal alkyne (25), NaNH<sub>2</sub> gives K<sub>eq</sub> = 10<sup>38 − 25</sup> = 10<sup>13</sup>, while NaOH would give 10<sup>−9</sup>.</p></div>
<div class="lx"><b>Example 4 · Rank by acidity.</b>
<p>Ethanol, phenol, acetic acid, 2,2,2-trifluoroethanol. All lose H from O, so the atom factor is the same. Acetic acid (resonance over two O, 4.8) &gt; phenol (resonance into the ring, 10) &gt; trifluoroethanol (induction only, 12.4) &gt; ethanol (no help, 16).</p></div>
<div class="lx"><b>Example 5 · A Lewis acid–base pair.</b>
<p>BF<sub>3</sub> + (CH<sub>3</sub>CH<sub>2</sub>)<sub>2</sub>O → F<sub>3</sub>B<sup>−</sup>–O<sup>+</sup>(CH<sub>2</sub>CH<sub>3</sub>)<sub>2</sub>. One arrow, from an oxygen lone pair to boron. Formal charges: boron now has four bonds and no lone pairs (−1), oxygen three bonds and one lone pair (+1); the complex is neutral overall.</p></div>
<div class="lx"><b>Example 6 · How much is ionised?</b>
<p>What fraction of acetic acid (pK<sub>a</sub> 4.76) is ionised at pH 7.4? [A<sup>−</sup>]/[HA] = 10<sup>7.4 − 4.76</sup> = 10<sup>2.64</sup> ≈ 437, so the acid is 437/438 ≈ <b>99.8%</b> acetate.</p></div>

<h3>9. Common mistakes</h3>
<ul><li>Saying a higher pK<sub>a</sub> means a stronger acid. It is the other way round.</li>
<li>Comparing base strength by the base's own pK<sub>a</sub>; use the pK<sub>a</sub> of its conjugate acid.</li>
<li>Starting a curved arrow on H<sup>+</sup> or on a positive charge. Arrows start on electrons.</li>
<li>Drawing only one arrow for a proton transfer; the broken bond needs its own arrow.</li>
<li>Using electronegativity to compare HF and HI. Down a group, size decides: HI is the stronger acid.</li>
<li>Forgetting that inductive effects fade fast: a Cl four carbons away barely changes the pK<sub>a</sub>.</li></ul>

<h3>10. Check yourself</h3>
<ul><li>Which is the stronger base, CH<sub>3</sub>O<sup>−</sup> or CH<sub>3</sub>COO<sup>−</sup>? Explain using the conjugate acids.</li>
<li>Estimate K<sub>eq</sub> for HC≡CH + CH<sub>3</sub>O<sup>−</sup> ⇌ HC≡C<sup>−</sup> + CH<sub>3</sub>OH. Is methoxide a good choice to make the acetylide?</li>
<li>Put in order of acidity: CH<sub>3</sub>CH<sub>2</sub>SH, CH<sub>3</sub>CH<sub>2</sub>OH, CH<sub>3</sub>CH<sub>2</sub>NH<sub>2</sub>. Which ARIO factor decides each comparison?</li>
<li>Why is 2-chlorobutanoic acid stronger than 4-chlorobutanoic acid?</li>
<li>Draw the curved arrows for H<sub>2</sub>O + AlCl<sub>3</sub> forming a Lewis acid–base complex.</li></ul>

<h3>Summary</h3>
<ul><li>Brønsted: acids donate H<sup>+</sup>, bases accept it; each side has an acid and a base. Lewis: acids accept an electron pair, bases donate one.</li>
<li>Curved arrows start on electrons and end where the electrons go; a proton transfer needs two.</li>
<li>Lower pK<sub>a</sub> = stronger acid = weaker conjugate base. Compare bases by their conjugate acids' pK<sub>a</sub>.</li>
<li>Equilibrium favours the weaker acid; K<sub>eq</sub> = 10<sup>ΔpK<sub>a</sub></sup> (product acid minus reactant acid).</li>
<li>ARIO: atom (size down a group, electronegativity across), resonance, induction, orbital (more s character).</li>
<li>Henderson–Hasselbalch: pH = pK<sub>a</sub> + log([A<sup>−</sup>]/[HA]); at pH 7.4 acids are mostly ionised and amines mostly protonated.</li></ul>
'''
open('ch4.html', 'w', encoding='utf-8').write(html)
print(len(html.split()), 'tokens')
