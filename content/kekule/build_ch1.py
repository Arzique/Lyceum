# builds ch1.html: the expanded Chapter 1 lesson of Kekule (Structure: shape and stability)
import math

def ln(x1, y1, x2, y2, cls='b'):
    return '<line class="%s" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (cls, x1, y1, x2, y2)

def dbl(x1, y1, x2, y2, off=3.5):
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy)
    nx, ny = -dy / L * off, dx / L * off
    return ln(x1 + nx, y1 + ny, x2 + nx, y2 + ny) + ln(x1 - nx, y1 - ny, x2 - nx, y2 - ny)

def tri(x1, y1, x2, y2, w=5):
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy)
    nx, ny = -dy / L * w, dx / L * w
    return '<polygon class="wd" points="%.1f,%.1f %.1f,%.1f %.1f,%.1f"/>' % (x1, y1, x2 + nx, y2 + ny, x2 - nx, y2 - ny)

def dash(x1, y1, x2, y2, n=6):
    s = ''
    for i in range(1, n + 1):
        t = i / n
        x, y = x1 + (x2 - x1) * t, y1 + (y2 - y1) * t
        dx, dy = x2 - x1, y2 - y1
        L = math.hypot(dx, dy)
        nx, ny = -dy / L * 5 * t, dx / L * 5 * t
        s += ln(x - nx, y - ny, x + nx, y + ny, 'b2')
    return s

def txt(x, y, t, cls='', anchor='middle'):
    return '<text class="%s" x="%.1f" y="%.1f" text-anchor="%s">%s</text>' % (cls, x, y, anchor, t)

# ---- Figure 1: one molecule, three ways
f1 = '<svg viewBox="0 0 640 262" role="img" aria-label="3-methylbutan-1-ol written as a condensed formula and as a bond-line structure">'
f1 += txt(20, 28, 'Condensed formula', 'ti', 'start') + txt(20, 56, 'CH<tspan dy="4" font-size="10">3</tspan><tspan dy="-4">CH(CH</tspan><tspan dy="4" font-size="10">3</tspan><tspan dy="-4">)CH</tspan><tspan dy="4" font-size="10">2</tspan><tspan dy="-4">CH</tspan><tspan dy="4" font-size="10">2</tspan><tspan dy="-4">OH</tspan>', 'mono', 'start')
f1 += txt(20, 92, 'Bond-line (skeletal) structure', 'ti', 'start')
P = {'C4': (70, 160), 'C3': (120, 130), 'C2': (170, 160), 'C1': (220, 130), 'O': (270, 160), 'Me': (120, 72 + 70)}
P['Me'] = (120, 70 + 0)
P['Me'] = (120, 190)
# chain: C4 - C3 - C2 - C1 - O ; methyl branch from C3 up
P = {'C4': (60, 215), 'C3': (110, 185), 'C2': (160, 215), 'C1': (210, 185), 'O': (260, 215), 'Me': (110, 140)}
for a, b in (('C4', 'C3'), ('C3', 'C2'), ('C2', 'C1'), ('C1', 'O'), ('C3', 'Me')):
    f1 += ln(*P[a], *P[b])
f1 += '<circle cx="260" cy="215" r="11" fill="var(--p1,#0b1220)"/>' + txt(260, 220, 'OH', 'at')
for k, (t, dx, dy) in {'C4': ('CH₃', -2, 22), 'C3': ('CH', -14, -8), 'C2': ('CH₂', 0, 24), 'C1': ('CH₂', 0, -12), 'Me': ('CH₃', 0, -10)}.items():
    f1 += txt(P[k][0] + dx, P[k][1] + dy, t, 'sm')
f1 += txt(330, 150, 'Every corner and every line end is a carbon.', '', 'start')
f1 += txt(330, 176, 'Each carbon gets as many H as it needs to', '', 'start') + txt(330, 194, 'reach four bonds (gray labels). H on C is not drawn.', '', 'start')
f1 += txt(330, 224, 'Atoms other than C and H are always written,', '', 'start') + txt(330, 242, 'with the H attached to them (here, OH).', '', 'start')
f1 += '</svg>'

# ---- Figure 2: shapes of sp3, sp2, sp
f2 = '<svg viewBox="0 0 640 250" role="img" aria-label="Methane, ethene and ethyne drawn with their bond angles">'
# methane
cx, cy = 100, 120
f2 += ln(cx, cy, cx - 50, cy + 20) + ln(cx, cy, cx + 50, cy + 20) + ln(cx, cy, cx, cy - 60) + tri(cx, cy, cx + 20, cy + 60, 5) + dash(cx, cy, cx - 22, cy + 60)
f2 += '<circle class="cc" cx="%d" cy="%d" r="3.5"/>' % (cx, cy)
for (x, y, t) in ((cx - 62, cy + 28, 'H'), (cx + 62, cy + 28, 'H'), (cx, cy - 66, 'H'), (cx + 22, cy + 74, 'H'), (cx - 24, cy + 74, 'H')):
    pass
f2 = f2.replace('<circle class="cc" cx="100" cy="120" r="3.5"/>', '<circle class="cc" cx="100" cy="120" r="3.5"/>')
f2 += txt(cx + 8, cy - 4, 'C', 'sm', 'start') + txt(cx - 56, cy + 28, 'H') + txt(cx + 56, cy + 28, 'H') + txt(cx, cy - 66, 'H') + txt(cx + 24, cy + 74, 'H') + txt(cx - 24, cy + 74, 'H')
f2 += txt(100, 210, 'sp³ · tetrahedral', 'ti') + txt(100, 228, 'CH₄, all angles 109.5°', 'sm')
# ethene
ex, ey = 320, 115
f2 += dbl(ex - 30, ey, ex + 30, ey) + ln(ex - 30, ey, ex - 62, ey - 42) + ln(ex - 30, ey, ex - 62, ey + 42) + ln(ex + 30, ey, ex + 62, ey - 42) + ln(ex + 30, ey, ex + 62, ey + 42)
for (x, y) in ((ex - 70, ey - 52), (ex - 70, ey + 54), (ex + 70, ey - 52), (ex + 70, ey + 54)):
    f2 += txt(x, y, 'H')
f2 += txt(ex - 44, ey + 4, 'C', 'sm', 'end') + txt(ex + 44, ey + 4, 'C', 'sm', 'start')
f2 += '<path class="ax" d="M %d %d A 20 20 0 0 1 %d %d"/>' % (ex - 44, ey - 18, ex - 44, ey + 18) if False else ''
f2 += txt(ex, 210, 'sp² · trigonal planar', 'ti') + txt(ex, 228, 'C₂H₄, all six atoms in one plane, ~120°', 'sm')
# ethyne
yx, yy = 530, 115
f2 += ln(yx - 30, yy - 3, yx + 30, yy - 3) + ln(yx - 30, yy, yx + 30, yy) + ln(yx - 30, yy + 3, yx + 30, yy + 3)
f2 += ln(yx - 30, yy, yx - 75, yy) + ln(yx + 30, yy, yx + 75, yy) + txt(yx - 82, yy + 5, 'H') + txt(yx + 82, yy + 5, 'H')
f2 += txt(yx - 30, yy - 12, 'C', 'sm') + txt(yx + 30, yy - 12, 'C', 'sm')
f2 += txt(yx, 210, 'sp · linear', 'ti') + txt(yx, 228, 'C₂H₂, H–C≡C–H, 180°', 'sm')
f2 += '</svg>'

# ---- Figure 3: sigma and pi overlap in ethene
f3 = '<svg viewBox="0 0 640 300" role="img" aria-label="Sigma bond by head-on overlap and pi bond by side-on overlap of p orbitals">'
c1, c2, y0 = 140, 260, 160
f3 += '<ellipse class="lob" cx="%d" cy="%d" rx="20" ry="46"/><ellipse class="lob" cx="%d" cy="%d" rx="20" ry="46"/>' % (c1, y0 - 50, c1, y0 + 50)
f3 += '<ellipse class="lob" cx="%d" cy="%d" rx="20" ry="46"/><ellipse class="lob" cx="%d" cy="%d" rx="20" ry="46"/>' % (c2, y0 - 50, c2, y0 + 50)
f3 += '<ellipse class="lob2" cx="%d" cy="%d" rx="70" ry="30"/><ellipse class="lob2" cx="%d" cy="%d" rx="70" ry="30"/>' % ((c1 + c2) // 2, y0 - 66, (c1 + c2) // 2, y0 + 66)
f3 += '<circle class="cc" cx="%d" cy="%d" r="5"/><circle class="cc" cx="%d" cy="%d" r="5"/>' % (c1, y0, c2, y0)
f3 += ln(c1, y0, c2, y0, 'b3')
f3 += txt(c1 - 12, y0 + 22, 'C', 'sm', 'end') + txt(c2 + 12, y0 + 22, 'C', 'sm', 'start')
m = (c1 + c2) // 2
f3 += txt(m, y0 + 20, 'σ', 'ti') + txt(m, y0 - 106, 'π (above the plane)', 'ti') + txt(m, y0 + 118, 'π (below the plane)', 'ti')
f3 += txt(380, 96, 'σ bond', 'ti', 'start') + txt(380, 116, 'head-on overlap along the bond axis;', '', 'start') + txt(380, 134, 'density sits between the nuclei.', '', 'start') + txt(380, 154, 'Free rotation about the bond.', 'sm', 'start')
f3 += txt(380, 194, 'π bond', 'ti', 'start') + txt(380, 214, 'side-on overlap of parallel p orbitals;', '', 'start') + txt(380, 232, 'density above and below the plane.', '', 'start') + txt(380, 252, 'Rotation would break it.', 'sm', 'start')
f3 += '<text x="20" y="26" class="ti">Ethene: one σ and one π between the two carbons</text></svg>'

# ---- Figure 4: resonance of acetate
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

f4 = '<svg viewBox="0 0 640 262" role="img" aria-label="Acetate resonance: two contributors and the hybrid">'
f4 += '<text x="20" y="24" class="ti">Acetate: curved arrows move electron pairs, atoms stay put</text>'
f4 += acetate(110, 130, 'A') + acetate(330, 130, 'B') + acetate(550, 130, 'H')
f4 += curved(114, 108, 80, 106, 74, 84, 100, 82)          # pi bond -> O
f4 += curved(150, 150, 140, 128, 128, 128, 120, 144)      # O- lone pair -> C-O bond
f4 += txt(220, 140, '⟷', 'big')
f4 += txt(100, 214, 'contributor A', 'sm') + txt(325, 214, 'contributor B', 'sm') + txt(550, 214, 'resonance hybrid', 'sm')
f4 += txt(320, 246, 'Two identical C–O bonds (about 126 pm, between a single ~134 and a double ~123); the charge is shared equally.', 'sm')
f4 += '</svg>'

# ---- Figure 5: carbocation stability
f5 = '<svg viewBox="0 0 640 285" role="img" aria-label="Relative stability of carbocations">'
bars = [('methyl', 'CH₃⁺', 1), ('1°', 'RCH₂⁺', 2), ('2°', 'R₂CH⁺', 3), ('3°', 'R₃C⁺', 4), ('allyl', 'CH₂=CH–CH₂⁺', 3), ('benzyl', 'PhCH₂⁺', 3.5)]
f5 += '<line class="ax" x1="40" y1="230" x2="620" y2="230"/>'
for i, (n, f, h) in enumerate(bars):
    x = 60 + i * 95
    f5 += '<rect style="fill:%s" x="%d" y="%.1f" width="58" height="%.1f" rx="4"/>' % ('#34d399' if i >= 4 else '#38bdf8', x, 230 - h * 36, h * 36)
    f5 += txt(x + 29, 248, n, '') + txt(x + 29, 266, f, 'sm')
f5 += txt(20, 24, 'More stable cation = taller bar (qualitative)', 'ti', 'start')
f5 += txt(20, 48, 'Alkyl groups donate electron density', 'sm', 'start') + txt(20, 64, '(hyperconjugation, inductive effect).', 'sm', 'start') + txt(20, 80, 'Resonance helps the allyl and benzyl cations.', 'sm', 'start')
f5 += '</svg>'

html = f'''<p>Everything that follows in organic chemistry, from naming to reaction mechanisms, rests on being able to look at a drawing and see the <b>shape</b> of the molecule, where its electrons are, and which structures are more stable than others. This chapter teaches that skill: how to read and write the different ways of drawing molecules, how an atom's hybridization sets the geometry around it, how σ and π bonds differ, why some molecules are polar, how resonance spreads charge around, and why carbocations and radicals are stabilized by substitution. Learn it well. Most mistakes in later chapters (a wrong product, an impossible intermediate) trace back to something in these pages.</p>
<p>By the end you should be able to: convert freely between condensed formulas and bond-line drawings; assign hybridization, geometry and approximate bond angles to any atom; count σ and π bonds; decide whether a molecule has a net dipole; draw resonance contributors with curved arrows and judge which is better; and rank carbocations and radicals by stability.</p>

<h3>1. Valence, octets and formal charge</h3>
<p>Second-row atoms try to surround themselves with eight electrons (an octet; hydrogen takes two). Counting bonds and lone pairs tells you the number of bonds an <i>uncharged</i> atom prefers:</p>
<table><tr><th>Atom</th><th>Bonds</th><th>Lone pairs</th><th>Example</th></tr>
<tr><td>H</td><td>1</td><td>0</td><td>H–C</td></tr><tr><td>C</td><td>4</td><td>0</td><td>CH₄</td></tr><tr><td>N</td><td>3</td><td>1</td><td>NH₃</td></tr><tr><td>O</td><td>2</td><td>2</td><td>H₂O, R–OH</td></tr><tr><td>F, Cl, Br, I</td><td>1</td><td>3</td><td>CH₃Cl</td></tr></table>
<p>When an atom has a different number of bonds, it carries a <b>formal charge</b>, the charge it would have if every bond were shared perfectly equally:</p>
<p style="font-family:'JetBrains Mono',monospace;margin:6px 0">formal charge = (valence electrons) − (nonbonding electrons) − (number of bonds)</p>
<ul><li>N with 4 bonds is +1 (ammonium). O with 3 bonds and one lone pair is +1 (hydronium, an oxonium ion). O with 1 bond and 3 lone pairs is −1 (alkoxide).</li>
<li>C with 3 bonds and no lone pair is a carbocation (+1); C with 3 bonds and a lone pair is a carbanion (−1); C with 3 bonds and one unpaired electron is a radical (no charge).</li>
<li>The sum of the formal charges equals the charge on the whole species. If it does not, you have mis-counted.</li></ul>
<p>Formal charges are bookkeeping, not real charges, but they tell you where reactions happen: a positively charged atom is looking for electrons, and a negatively charged one has electrons to give. Always draw them.</p>

<h3>2. Ways of drawing molecules</h3>
<p>Organic chemists use several notations, and you must switch between them without effort.</p>
<ul><li><b>Molecular formula:</b> only the counts, C₅H₁₂O. It cannot tell isomers apart.</li>
<li><b>Condensed formula:</b> the atoms written in order along the chain. Parentheses show a branch hanging off the atom <i>before</i> them: CH₃CH(CH₃)CH₂CH₂OH has a CH₃ on the second carbon. (CH₂)₄ is four CH₂ groups in a row.</li>
<li><b>Lewis (expanded) structure:</b> every atom, bond and lone pair. Needed for counting electrons and for resonance.</li>
<li><b>Bond-line (skeletal) structure:</b> the working language of organic chemistry (Figure 1). Carbons are at every vertex and every line end, H atoms on carbon are implied, and every heteroatom is shown with its attached H.</li></ul>
<figure class="lf">{f1}<figcaption><b>Figure 1.</b> One molecule, 3-methylbutan-1-ol (C₅H₁₂O), in condensed and bond-line form. Count carbons to check: five corners and ends, five carbons.</figcaption></figure>
<p>Two habits protect you from errors. <b>Check every carbon for four bonds</b>, counting the invisible H. And, when you convert a bond-line drawing to a formula, count H as (2 × carbons + 2) for a saturated acyclic hydrocarbon, minus 2 for each ring or π bond (degrees of unsaturation), adjusted for heteroatoms.</p>

<h3>3. Hybridization and shape</h3>
<p>To explain why carbon makes four equal bonds, we mix its one 2s and three 2p orbitals into new hybrid orbitals. The recipe depends on how many <b>electron domains</b> (σ bonds plus lone pairs) the atom has, and the domains point as far apart as possible (VSEPR):</p>
<table><tr><th>Electron domains</th><th>Hybridization</th><th>Electron geometry</th><th>Ideal angle</th><th>Example</th></tr>
<tr><td>4</td><td>sp³</td><td>tetrahedral</td><td>109.5°</td><td>CH₄, NH₃, H₂O</td></tr><tr><td>3</td><td>sp²</td><td>trigonal planar</td><td>120°</td><td>CH₂=CH₂, C=O, BF₃</td></tr><tr><td>2</td><td>sp</td><td>linear</td><td>180°</td><td>HC≡CH, C=O=C in CO₂, R–C≡N</td></tr></table>
<figure class="lf">{f2}<figcaption><b>Figure 2.</b> The three common carbon geometries. In the methane drawing a solid wedge comes toward you, a dashed wedge goes away, and plain lines lie in the plane of the page.</figcaption></figure>
<ul><li><b>Shape names count only atoms.</b> NH₃ has four domains (three bonds and one lone pair), so it is sp³ with tetrahedral electron geometry but a <b>trigonal pyramidal</b> shape. Water has two lone pairs: sp³ and <b>bent</b> (about 104.5°). Lone pairs take more room than bonds, so the angles are a little less than 109.5°.</li>
<li>A lone pair next to a π bond (the N of an amide, the O of an ester or an enol) is usually <b>delocalized</b> into the π system, so that atom behaves as sp² and is flat. This is why amide bonds are planar.</li>
<li>Count domains on the <i>central</i> atom only, and do each atom in a larger molecule separately. Acetic acid has an sp³ carbon (CH₃), an sp² carbon (C=O), an sp² carbonyl oxygen and, because of delocalization, an essentially sp² hydroxyl oxygen.</li></ul>

<h3>4. σ and π bonds</h3>
<p>A <b>σ bond</b> is formed by head-on overlap along the line between the nuclei. It is strong, and the groups can spin about it, which gives rise to conformations (Chapter 3). A <b>π bond</b> is formed by side-on overlap of two parallel p orbitals, with electron density above and below the bond axis (Figure 3). It is weaker and more exposed, which is why π bonds are the reactive part of alkenes, alkynes and carbonyls, and rotation about a double bond is blocked: this is the origin of cis/trans (E/Z) isomers.</p>
<figure class="lf">{f3}<figcaption><b>Figure 3.</b> The double bond of ethene. The σ bond lies along the C–C axis; the π bond is made of the overlapping p lobes above and below the molecular plane.</figcaption></figure>
<p>The counting rule is: <b>single bond = 1 σ; double = 1 σ + 1 π; triple = 1 σ + 2 π.</b> Do not forget the C–H bonds, each of which is a σ bond. In acrylonitrile, CH₂=CH–C≡N, there are 3 C–H σ bonds, plus the σ bonds of C=C, C–C and C≡N, so <b>6 σ</b> and <b>3 π</b> (one from C=C, two from C≡N).</p>
<h3>5. How hybridization changes bonds</h3>
<p>The more s character a hybrid orbital has (25% in sp³, 33% in sp², 50% in sp), the closer the electrons are held to the nucleus. The consequences are all around the course:</p>
<table><tr><th></th><th>Ethane (sp³)</th><th>Ethene (sp²)</th><th>Ethyne (sp)</th></tr>
<tr><td>C–C length</td><td>154 pm</td><td>134 pm</td><td>120 pm</td></tr><tr><td>C–C bond energy</td><td>~347 kJ/mol</td><td>~614 kJ/mol</td><td>~839 kJ/mol</td></tr><tr><td>C–H length</td><td>110 pm</td><td>109 pm</td><td>106 pm</td></tr><tr><td>C–H acidity, pKₐ</td><td>~50</td><td>~44</td><td>~25</td></tr></table>
<p>More s character means shorter, stronger bonds and a more stable lone pair in the conjugate base, which is why terminal alkynes are the only simple hydrocarbons acidic enough to be deprotonated by amide bases (Chapter 4). A triple bond is stronger than a double, but note that it is <i>not</i> three times as strong as a single bond, because each π bond is weaker than the σ bond.</p>

<h3>6. Polarity and dipole moments</h3>
<p>A bond is polar when the two atoms differ in electronegativity (F 3.98 &gt; O 3.44 &gt; Cl 3.16 &gt; N 3.04 &gt; Br 2.96 &gt; C 2.55 ≈ S 2.58 &gt; H 2.20). The more electronegative atom is δ−. A rough guide: a difference above about 0.5 makes a bond polar covalent, and above about 1.7 mostly ionic. C–H bonds (0.35) are treated as nonpolar.</p>
<p>A <b>molecule</b> is polar only if the bond dipoles (and lone pairs) do not cancel. This depends on shape, not just on the bonds. CO₂ and CCl₄ have polar bonds but zero net dipole because their geometry is symmetric; H₂O (1.85 D) and CH₃Cl (1.9 D) do not cancel. Similarly <i>trans</i>-1,2-dichloroethene is nonpolar (the two C–Cl dipoles point in opposite directions), whereas <i>cis</i> is polar (about 1.9 D). Polarity decides solubility, boiling point and chromatography behavior, so it comes back in Chapter 2.</p>

<h3>7. Resonance</h3>
<p>Sometimes one Lewis structure cannot describe a molecule. The acetate ion, for example, has one C=O and one C–O⁻ in any single drawing, but experiments show two identical C–O bonds. The true structure is a <b>resonance hybrid</b>: a weighted average of the contributors, drawn with a double-headed arrow ⟷ (Figure 4). It is not a rapid switching between forms, and it is not an equilibrium. The molecule is always the hybrid.</p>
<figure class="lf">{f4}<figcaption><b>Figure 4.</b> The two contributors of acetate and the hybrid. Each curved arrow starts at an electron pair (a lone pair or a bond) and points to where that pair ends up. Only electrons move; every atom stays where it is.</figcaption></figure>
<h5 style="margin:10px 0 2px;color:var(--acc)">The rules</h5>
<ol><li>Contributors differ only in the placement of <b>π electrons and lone pairs</b>. Moving an atom (an H, for instance) makes a different compound, a tautomer or isomer, not a resonance form.</li>
<li>Every contributor must be a valid Lewis structure with the same total charge. No carbon has five bonds. No second-row atom has more than an octet.</li>
<li>A pair can move only if there is a p orbital to receive it and a p orbital to push from: the source is a lone pair or π bond, the target is an adjacent atom or bond. This is the "arrow-pushing" pattern: <i>lone pair next to a π bond</i>, <i>π bond next to a cation</i>, or <i>π bond next to a π bond</i>.</li></ol>
<h5 style="margin:10px 0 2px;color:var(--acc)">Which contributor is better?</h5>
<p>Rank in this order: (1) full octets on all second-row atoms; (2) more covalent bonds; (3) fewer formal charges, and no adjacent like charges; (4) negative charge on the more electronegative atom and positive on the less. A contributor with a full octet beats one with a charged but incomplete atom. Equivalent contributors (as in acetate and benzene) contribute equally.</p>
<p>Resonance matters because delocalization <b>stabilizes</b>: the hybrid is lower in energy than any single contributor. More and better contributors mean more stabilization. This single idea explains why carboxylic acids are 10¹¹ times more acidic than alcohols, why amides are planar, why allylic and benzylic cations are unusually stable, and why phenol is acidic.</p>

<h3>8. Carbocations and radicals</h3>
<p>Both carbocations (six electrons, empty p orbital) and radicals (seven electrons) are electron-poor and are stabilized by electron donation from neighboring groups. Two effects do this: the <b>inductive effect</b> (alkyl groups push electron density through σ bonds) and <b>hyperconjugation</b> (the filled C–H or C–C σ bonds next to the empty orbital overlap with it and share electrons). The more alkyl groups on the charged carbon, the better. The order is <b>methyl &lt; 1° &lt; 2° &lt; 3°</b> (Figure 5). Resonance helps even more: a 1° allylic or benzylic cation is about as stable as a 2° alkyl cation, and a 2° or 3° one is better still.</p>
<figure class="lf">{f5}<figcaption><b>Figure 5.</b> Relative stability of carbocations. Alkyl radicals follow the same order (methyl &lt; 1° &lt; 2° &lt; 3°), but allyl and benzyl radicals are more stable than 3° ones (Chapter 10). A carbanion shows the opposite trend (alkyl groups destabilize a negative charge), which will matter for acid–base chemistry.</figcaption></figure>
<p>Stability dictates which intermediate forms in a reaction, and so which product you get. When you see a carbocation in S<sub>N</sub>1, E1 or alkene addition mechanisms, ask: <i>is there a rearrangement that gives a more stable cation?</i> The answer is usually what the problem is testing.</p>

<h3>9. Worked examples</h3>
<div class="lx"><b>Example 1 · Convert condensed to bond-line.</b> Draw CH₃CH₂CH(CH₃)CH₂OH.
<p>Write the main chain as a zigzag: four carbons from CH₃ to CH₂OH. Add the CH₃ branch on the third carbon (counting from the CH₃ end), and the OH on the last carbon. Check: 5 carbons, and each carbon is bonded to enough H to total four bonds, giving C₅H₁₂O, the name 2-methylbutan-1-ol.</p></div>
<div class="lx"><b>Example 2 · Formal charges in nitromethane, CH₃–NO₂.</b>
<p>N has 4 bonds (one to C, a double bond and a single bond to the two O) and no lone pair: 5 − 0 − 4 = <b>+1</b>. The single-bonded O has 3 lone pairs and 1 bond: 6 − 6 − 1 = <b>−1</b>. The double-bonded O has 2 lone pairs and 2 bonds: 6 − 4 − 2 = <b>0</b>. The charges sum to 0, as they must for a neutral molecule. The two N–O bonds are equivalent by resonance.</p></div>
<div class="lx"><b>Example 3 · Hybridization and σ/π count in acrylonitrile, CH₂=CH–C≡N.</b>
<p>CH₂ carbon: 3 σ bonds and no lone pair, so 3 domains, <b>sp²</b>. CH carbon: also <b>sp²</b>. Nitrile carbon: 2 σ bonds (to C and N), so <b>sp</b>. Nitrogen: 1 σ bond and a lone pair, 2 domains, <b>sp</b>. The C≡C–C≡N framework is linear around the nitrile (180°); the alkene part is planar (120°). Bonds: 6 σ and 3 π.</p></div>
<div class="lx"><b>Example 4 · Rank these cations: (CH₃)₃C⁺, CH₃CH₂⁺, CH₂=CH–CH₂⁺, CH₃⁺.</b>
<p>Methyl is least stable (no alkyl groups, no resonance). Ethyl is 1°. The allyl cation is also formally 1° but its charge is delocalized over two carbons by resonance, so it is about as stable as a 2° cation. tert-Butyl is 3° with nine hyperconjugating C–H bonds. Order from most to least stable: <b>(CH₃)₃C⁺ &gt; CH₂=CH–CH₂⁺ &gt; CH₃CH₂⁺ &gt; CH₃⁺</b>.</p></div>
<div class="lx"><b>Example 5 · Is the molecule polar? Compare CCl₄, CHCl₃ and CH₂Cl₂.</b>
<p>CCl₄ is tetrahedral and symmetric: the four C–Cl dipoles cancel, <b>zero dipole</b>. Replace one Cl with H (CHCl₃): the dipoles no longer cancel, and the molecule has a net dipole of about 1.0 D, pointing toward the Cl atoms. CH₂Cl₂ is polar as well (about 1.6 D). Symmetry, not just bond polarity, decides.</p></div>

<h3>10. Check yourself</h3>
<ul><li>How many σ and π bonds are in CH₃–CH=CH–C≡CH? (10 σ: six C–H plus four C–C; 3 π: one from C=C and two from C≡C.)</li>
<li>Which atom is sp² in a protonated amide, N or O? Why?</li>
<li>Draw both resonance contributors of the allyl anion. Which atoms carry the negative charge?</li>
<li>Why is a 2° carbocation more stable than a 1°, and what is the second effect that stabilizes an allylic one?</li>
<li>Why is cis-1,2-dichloroethene polar and trans nonpolar, if both have the same bonds?</li></ul>
<h3>Summary</h3>
<ul><li>Count bonds and lone pairs, then check formal charges. Carbon has four bonds, N three, O two, halogens one.</li>
<li>Bond-line structures put carbon at every corner and end; fill each carbon to four bonds with implied H.</li>
<li>Domains = σ bonds + lone pairs: 4 → sp³ (109.5°), 3 → sp² (120°), 2 → sp (180°). Lone pairs next to a π bond are delocalized, so that atom is sp².</li>
<li>σ bonds rotate and are strong; π bonds are side-on, weaker, and reactive. More s character means shorter, stronger, more acidic bonds.</li>
<li>Net dipole depends on shape as well as bond polarity.</li>
<li>Resonance moves only π electrons and lone pairs; the hybrid is more stable than any contributor. Rank contributors by octets, bonds, charges.</li>
<li>Carbocations and radicals: methyl &lt; 1° &lt; 2° &lt; 3°, with allylic and benzylic positions extra-stabilized.</li></ul>
'''
open('ch1.html', 'w', encoding='utf-8').write(html)
print(len(html.split()), 'tokens')
