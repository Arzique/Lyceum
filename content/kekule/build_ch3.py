# builds ch3.html: expanded Chapter 3 lesson of Kekule (Stereochemistry and conformations)
import math
from ch_helpers import *

def svg(w, h, label, inner):
    return '<svg viewBox="0 0 %d %d" role="img" aria-label="%s">%s</svg>' % (w, h, label, inner)

def box(x, y, w, h):
    return '<rect class="ax" x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="8"/>' % (x - w / 2, y - h / 2, w, h)

def arrowhead(x, y, dx, dy, s=9):
    L = math.hypot(dx, dy); ux, uy = dx / L, dy / L
    bx, by = x - ux * s, y - uy * s
    return '<polygon class="arrh2" points="%.1f,%.1f %.1f,%.1f %.1f,%.1f"/>' % (x, y, bx - uy * s * 0.5, by + ux * s * 0.5, bx + uy * s * 0.5, by - ux * s * 0.5)

# ---- Figure 1: the isomer family tree
s = txt(20, 26, 'Two molecules with the same formula: how are they related?', 'ti', 'start')
nodes = {
    'iso': (320, 64, 210, 'Isomers', 'same molecular formula'),
    'con': (150, 140, 230, 'Constitutional isomers', 'atoms connected differently'),
    'ste': (490, 140, 230, 'Stereoisomers', 'same connections, different 3-D'),
    'ena': (375, 222, 220, 'Enantiomers', 'non-superimposable mirror images'),
    'dia': (565, 222, 130, 'Diastereomers', 'not mirror images'),
}
for k, (x, y, w, a, b) in nodes.items():
    s += box(x, y, w, 46) + txt(x, y - 4, a, 'ti') + txt(x, y + 13, b, 'sm')
for a, b in [('iso', 'con'), ('iso', 'ste'), ('ste', 'ena'), ('ste', 'dia')]:
    x1, y1 = nodes[a][0], nodes[a][1] + 23
    x2, y2 = nodes[b][0], nodes[b][1] - 23
    s += ln(x1, y1, x2, y2, 'b2')
s += txt(150, 186, 'butane and 2-methylpropane;', 'sm') + txt(150, 202, 'ethanol and dimethyl ether', 'sm')
s += txt(565, 262, 'cis/trans, E/Z,', 'sm') + txt(565, 278, 'many 2-center pairs', 'sm')
s += txt(375, 262, '(R)- and (S)-butan-2-ol', 'sm')
s += txt(20, 256, 'Not isomers: conformers. They interconvert', 'sm', 'start') + txt(20, 272, 'by bond rotation and cannot be separated.', 'sm', 'start')
f1 = svg(640, 290, 'Tree of isomer types: constitutional isomers and stereoisomers, which split into enantiomers and diastereomers', s)

# ---- Figure 2: assigning R to butan-2-ol
cx, cy = 150, 140
s = txt(20, 26, 'Assigning R or S: (R)-butan-2-ol', 'ti', 'start')
s += ln(cx, cy, cx, cy - 58)                      # OH up, in plane
s += ln(cx, cy, cx - 56, cy + 30)                  # CH3 lower left, in plane
s += tri(cx, cy, cx + 58, cy + 30)                 # ethyl lower right, wedge
s += dash(cx, cy, cx + 6, cy + 60, 7)              # H back, dash
s += txt(cx, cy - 66, 'OH', 'at') + txt(cx - 62, cy + 40, 'H₃C', 'at', 'end') + txt(cx + 64, cy + 40, 'CH₂CH₃', 'at', 'start') + txt(cx + 8, cy + 80, 'H', 'at')
for x, y, n in [(cx + 20, cy - 54, '1'), (cx + 70, cy + 14, '2'), (cx - 72, cy + 14, '3'), (cx + 34, cy + 70, '4')]:
    s += '<circle class="ax" cx="%d" cy="%d" r="9"/>' % (x, y) + txt(x, y + 4, n, 'sm')
R = 40
a0, a1 = math.radians(-70), math.radians(155)
x0, y0 = cx + R * math.cos(a0), cy + R * math.sin(a0)
xe, ye = cx + R * math.cos(a1), cy + R * math.sin(a1)
s += '<path class="arrc" d="M %.1f %.1f A %d %d 0 1 1 %.1f %.1f"/>' % (x0, y0, R, R, xe, ye)
s += arrowhead(xe, ye, -math.sin(a1), math.cos(a1))
s += txt(340, 66, '1. Rank by atomic number of the attached atom:', '', 'start')
s += txt(356, 86, 'O (8) > C, C > H (1)', 'sm', 'start')
s += txt(340, 110, '2. Tie between the two carbons: list their atoms', '', 'start')
s += txt(356, 130, 'CH₂CH₃ has (C, H, H); CH₃ has (H, H, H)', 'sm', 'start')
s += txt(356, 148, 'C beats H at the first difference, so ethyl is 2', 'sm', 'start')
s += txt(340, 172, '3. Lowest priority (H) points away: good.', '', 'start')
s += txt(340, 196, '4. Trace 1 → 2 → 3: clockwise, so R.', '', 'start')
s += txt(340, 222, 'If 4 pointed toward you, reverse the answer.', 'sm', 'start')
f2 = svg(640, 250, 'Butan-2-ol drawn with wedge and dash bonds, groups numbered 1 to 4 by priority and a clockwise arrow giving R', s)

# ---- Figure 3: butane conformational energy
A0, A1, A2, A3 = 9.7667, 2.2667, -0.2667, 7.2333
def E(p):
    r = math.radians(p)
    return A0 + A1 * math.cos(r) + A2 * math.cos(2 * r) + A3 * math.cos(3 * r)
X0, X1, Y0, Y1 = 60, 400, 240, 66
sx = lambda p: X0 + (X1 - X0) * p / 360
sy = lambda e: Y0 - (Y0 - Y1) * e / 20
s = txt(20, 26, 'Rotating about C2–C3 of butane', 'ti', 'start')
s += ln(X0, Y0, X1, Y0, 'ax') + ln(X0, Y0, X0, Y1 - 10, 'ax')
for p in range(0, 361, 60):
    s += ln(sx(p), Y0, sx(p), Y0 + 5, 'ax') + txt(sx(p), Y0 + 18, '%d°' % p, 'sm')
for e in (0, 5, 10, 15, 20):
    s += ln(X0 - 5, sy(e), X0, sy(e), 'ax') + txt(X0 - 8, sy(e) + 4, str(e), 'sm', 'end')
s += txt(X0 - 8, Y1 - 16, 'kJ/mol', 'sm', 'end') + txt((X0 + X1) / 2, Y0 + 36, 'dihedral angle between the two CH₃ groups', 'sm')
pts = ' '.join('%.1f,%.1f' % (sx(p), sy(E(p))) for p in range(0, 361, 3))
s += '<polyline class="b" points="%s" style="stroke:#38bdf8"/>' % pts
for p in (0, 60, 120, 180, 240, 300):
    s += '<circle class="cc" cx="%.1f" cy="%.1f" r="3.5"/>' % (sx(p), sy(E(p)))
s += txt(sx(0) + 14, sy(19) + 4, 'syn 19', 'sm', 'start') + txt(sx(120), sy(16) - 10, 'eclipsed 16', 'sm') + txt(sx(240), sy(16) - 10, 'eclipsed 16', 'sm')
for p, lab in [(60, 'gauche'), (180, 'anti'), (300, 'gauche')]:
    s += txt(sx(p), sy(10.5), lab, 'sm') + txt(sx(p), sy(10.5) + 14, '3.8' if p != 180 else '0', 'sm')

def newman(cx, cy, front, back, title):
    r = 26
    o = '<circle class="b2" cx="%d" cy="%d" r="%d"/>' % (cx, cy, r)
    for ang, lab in front:
        a = math.radians(ang)
        o += ln(cx, cy, cx + (r + 14) * math.cos(a), cy + (r + 14) * math.sin(a), 'b2')
        o += txt(cx + (r + 26) * math.cos(a), cy + (r + 26) * math.sin(a) + 4, lab, 'sm')
    for ang, lab in back:
        a = math.radians(ang)
        o += ln(cx + r * math.cos(a), cy + r * math.sin(a), cx + (r + 14) * math.cos(a), cy + (r + 14) * math.sin(a), 'b2')
        o += txt(cx + (r + 26) * math.cos(a), cy + (r + 26) * math.sin(a) + 4, lab, 'sm')
    return o + txt(cx, cy + 82, title, 'ti')
s += newman(452, 140, [(-90, 'CH₃'), (30, 'H'), (150, 'H')], [(90, 'CH₃'), (-30, 'H'), (210, 'H')], 'anti (180°)')
s += newman(562, 140, [(-90, 'CH₃'), (30, 'H'), (150, 'H')], [(-30, 'CH₃'), (90, 'H'), (210, 'H')], 'gauche (60°)')
f3 = svg(640, 290, 'Energy of butane against dihedral angle with minima at anti and gauche and maxima at the eclipsed forms, plus Newman projections of anti and gauche butane', s)

# ---- Figure 4: chair cyclohexane, axial and equatorial, ring flip
def chair(ox, oy, mirror=False, sub=None):
    """Textbook chair from three pairs of parallel bonds. Index 3 is the high right tip (left tip if mirrored).
    sub = (index, 'ax'|'eq', label)."""
    A, B, C = (22, -40), (62, 12), (38, -12)
    P = [(0, 20)]
    for v in (A, B, C, (-A[0], -A[1]), (-B[0], -B[1])):
        P.append((P[-1][0] + v[0], P[-1][1] + v[1]))
    up = [-1, 1, -1, 1, -1, 1]                       # axial direction, +1 = up
    eqd = [(-B[0], -B[1]), (-C[0], -C[1]), A, B, C, (-A[0], -A[1])]
    k_ = 1.45
    m = -1 if mirror else 1
    pt = lambda x, y: (ox + m * k_ * (x - 61), oy + k_ * (y))
    Q = [pt(*p) for p in P]
    o = ''
    for k in range(6):
        o += ln(*Q[k], *Q[(k + 1) % 6])
    for k in range(6):
        ax = (0, -up[k] * 34)
        L = math.hypot(*eqd[k])
        eq = (m * eqd[k][0] / L * 34, eqd[k][1] / L * 34)
        o += '<line class="b2" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" style="stroke:#fb7185"/>' % (Q[k][0], Q[k][1], Q[k][0] + ax[0], Q[k][1] + ax[1])
        o += '<line class="b2" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" style="stroke:#34d399"/>' % (Q[k][0], Q[k][1], Q[k][0] + eq[0], Q[k][1] + eq[1])
        if sub and sub[0] == k:
            v = ax if sub[1] == 'ax' else eq
            L = math.hypot(*v)
            o += txt(Q[k][0] + v[0] * (L + 16) / L, Q[k][1] + v[1] * (L + 16) / L + 5, sub[2], 'at')
    return o

s = txt(20, 26, 'Chair cyclohexane: every carbon has one axial and one equatorial position', 'ti', 'start')
s += chair(140, 150, False, (3, 'ax', 'CH₃'))
s += chair(470, 150, True, (0, 'eq', 'CH₃'))
s += txt(305, 132, '⇌', 'big') + txt(305, 156, 'ring flip', 'sm')
s += txt(140, 232, 'CH₃ axial: two gauche', 'sm') + txt(140, 248, 'interactions with ring CH₂', 'sm')
s += txt(470, 232, 'CH₃ equatorial: about 95%', 'sm') + txt(470, 248, 'at 25 °C (7.3 kJ/mol lower)', 'sm')
s += '<line x1="40" y1="272" x2="60" y2="272" style="stroke:#fb7185;stroke-width:2"/>' + txt(66, 276, 'axial (parallel to the ring axis)', 'sm', 'start')
s += '<line x1="330" y1="272" x2="350" y2="272" style="stroke:#34d399;stroke-width:2"/>' + txt(356, 276, 'equatorial (around the "equator")', 'sm', 'start')
f4 = svg(640, 290, 'Two chair conformations of methylcyclohexane related by a ring flip, with axial bonds in red and equatorial bonds in green', s)

html = f'''<p>Two molecules can have exactly the same atoms joined in exactly the same order and still be different compounds, because their atoms are arranged differently in space. One of them may be a drug and its mirror image inactive; one may smell of spearmint and its mirror image of caraway. This chapter is about that third dimension. You will learn to sort isomers into families, find chirality centers and label them R or S, count stereoisomers, read optical rotation, name alkenes E or Z, and follow the shapes a molecule takes as its single bonds rotate, ending with the cyclohexane chair. Stereochemistry is the language every mechanism chapter uses: S<sub>N</sub>2 inversion, anti addition and E2 geometry all make sense only once you can see molecules in 3-D.</p>

<h3>1. Kinds of isomers</h3>
<p><b>Isomers</b> have the same molecular formula but are different compounds. The first question to ask about any pair is whether the atoms are connected the same way.</p>
<ul><li><b>Constitutional (structural) isomers</b> differ in connectivity: butane and 2-methylpropane (C<sub>4</sub>H<sub>10</sub>), or ethanol and dimethyl ether (C<sub>2</sub>H<sub>6</sub>O). They usually have quite different physical properties and different names.</li>
<li><b>Stereoisomers</b> have the same connectivity but a different arrangement in space. They split into <b>enantiomers</b>, which are non-superimposable mirror images of each other, and <b>diastereomers</b>, which are every other kind of stereoisomer: cis/trans pairs, E/Z alkenes, and many molecules with two or more chirality centers.</li></ul>
<p><b>Conformers</b> are not on the tree. They are shapes of the <i>same</i> molecule that interconvert by rotation about single bonds, usually millions of times a second at room temperature, so they cannot be separated or put in separate bottles.</p>
<figure class="lf">{f1}<figcaption><b>Figure 1.</b> The isomer family tree. Ask first whether the connectivity is the same. If it is not, the pair are constitutional isomers. If it is, they are stereoisomers, and the mirror test decides between enantiomers and diastereomers.</figcaption></figure>

<h3>2. Chirality and chirality centers</h3>
<p>An object is <b>chiral</b> if it cannot be superimposed on its mirror image. Your hands are the standard example: a left glove does not fit a right hand however you turn it. An object is <b>achiral</b> if it is identical to its mirror image, which happens whenever it has an internal <b>plane of symmetry</b> (a mirror plane cutting it into two matching halves).</p>
<p>In organic molecules the most common cause of chirality is a <b>chirality center</b> (also called a stereocenter or asymmetric carbon): an sp<sup>3</sup> carbon bonded to <b>four different groups</b>. Butan-2-ol has one: carbon 2 carries H, OH, CH<sub>3</sub> and CH<sub>2</sub>CH<sub>3</sub>. Propan-2-ol does not, because its central carbon has two identical CH<sub>3</sub> groups.</p>
<p>To find chirality centers quickly:</p>
<ul><li>Skip every CH<sub>2</sub> and CH<sub>3</sub> carbon (two or three identical H atoms) and every sp<sup>2</sup> or sp carbon.</li>
<li>For each remaining carbon, compare the four groups <i>all the way out</i>, not just the first atom. In 3-methylhexane, C3 carries H, CH<sub>3</sub>, ethyl and propyl: four different groups, so it is a chirality center.</li>
<li>In rings, go around the ring both ways from the carbon. If the two paths differ, they count as different groups. C1 of 2-methylcyclohexanol is a chirality center; C1 of cyclohexanol is not.</li></ul>
<p>A molecule with exactly one chirality center is always chiral. A molecule with two or more may or may not be (see the meso compounds in section 5).</p>

<h3>3. Naming configurations: R and S</h3>
<p>Enantiomers need different names. The Cahn–Ingold–Prelog (CIP) rules assign each chirality center a label, <b>R</b> (rectus, right) or <b>S</b> (sinister, left).</p>
<ol><li><b>Rank the four attached atoms by atomic number.</b> Higher atomic number means higher priority: I &gt; Br &gt; Cl &gt; S &gt; F &gt; O &gt; N &gt; C &gt; H. For isotopes, the heavier one wins (D &gt; H).</li>
<li><b>Break ties at the first point of difference.</b> If two attached atoms are the same, list the three atoms attached to each, in decreasing order, and compare the lists item by item. The first difference decides; you do not add anything up. If the lists are identical, move one atom further out along the highest-ranked branch.</li>
<li><b>Multiple bonds count as duplicated atoms.</b> A C=O carbon is treated as carrying (O, O, ...) and a C≡N carbon as (N, N, N). So –CHO, with (O, O, H), outranks –CH<sub>2</sub>OH, with (O, H, H).</li>
<li><b>Orient the molecule with the lowest priority (4) pointing away</b> from you, then trace 1 → 2 → 3. Clockwise is R; counterclockwise is S.</li></ol>
<figure class="lf">{f2}<figcaption><b>Figure 2.</b> Assigning (R)-butan-2-ol. The ethyl group beats methyl because, at the first point of difference, its carbon carries a C where methyl carries only H. With H on the dashed bond (pointing away), the path 1 → 2 → 3 runs clockwise.</figcaption></figure>
<p>Three shortcuts save a lot of turning molecules in your head:</p>
<ul><li>If the lowest priority group is on a <b>wedge</b> (toward you), trace 1 → 2 → 3 as drawn and <b>reverse</b> the answer.</li>
<li><b>Swapping any two groups</b> changes R to S. Swapping twice gets you back to the original.</li>
<li>In a <b>Fischer projection</b>, horizontal bonds come toward you and vertical bonds go away. If the lowest priority is on a vertical bond, read the direction directly; if it is horizontal, reverse.</li></ul>
<p>R and S describe the arrangement of groups; they say nothing about which way the compound rotates polarized light. A compound labelled R may be (+) or (−).</p>

<h3>4. Optical activity</h3>
<p>Enantiomers have identical melting points, boiling points, solubilities and spectra in an ordinary (achiral) environment. They differ in two ways: they react differently with other chiral molecules (including enzymes and receptors), and they rotate the plane of plane-polarized light by equal amounts in opposite directions. A compound that rotates light clockwise is <b>dextrorotatory</b>, written (+); counterclockwise is <b>levorotatory</b>, (−).</p>
<p>The observed rotation α depends on how much material the light passes through, so it is converted to a <b>specific rotation</b>:</p>
<p style="text-align:center">[α] = α / (l × c)</p>
<p>with path length l in decimetres and concentration c in g/mL. A 50:50 mixture of enantiomers, a <b>racemic mixture</b> or racemate, shows no rotation because the two contributions cancel. For a mixture that is not 50:50, the <b>enantiomeric excess</b> measures how far it is from racemic:</p>
<p style="text-align:center">ee = (observed [α] / [α] of the pure enantiomer) × 100%</p>
<p>The major enantiomer makes up ee + (100 − ee)/2 percent of the mixture. An ee of 80% means 90% of one enantiomer and 10% of the other.</p>

<h3>5. Two or more chirality centers</h3>
<p>Each chirality center can be R or S independently, so a molecule with n chirality centers has <b>at most 2<sup>n</sup> stereoisomers</b>. With two centers the four combinations are RR, SS, RS and SR.</p>
<ul><li>RR and SS are mirror images: <b>enantiomers</b>. So are RS and SR.</li>
<li>RR and RS differ at one center only: they are <b>diastereomers</b>. Diastereomers are not mirror images and have different physical properties, so they can be separated by ordinary distillation, crystallization or chromatography.</li></ul>
<p>The count drops below 2<sup>n</sup> when the molecule has identical halves. In 2,3-dibromobutane, CH<sub>3</sub>CHBrCHBrCH<sub>3</sub>, the RS form has a mirror plane between C2 and C3: it is superimposable on its mirror image (SR), so RS and SR are the same compound. A compound like this, with chirality centers but achiral overall, is a <b>meso compound</b>. 2,3-Dibromobutane therefore has three stereoisomers, not four: the (R,R)/(S,S) pair of enantiomers and the meso form. Tartaric acid is the classic historical example of the same pattern. A meso compound is optically inactive for the same reason a racemate is, but it is a single pure compound, not a mixture.</p>

<h3>6. Cis/trans and E/Z</h3>
<p>Rotation about a C=C double bond would break the π bond, so the groups on an alkene are fixed in place, and an alkene can have two stereoisomers when <b>each</b> double-bond carbon carries two different groups. If either carbon carries two identical groups (as in 2-methylbut-2-ene, (CH<sub>3</sub>)<sub>2</sub>C=CHCH<sub>3</sub>), there are no stereoisomers at that bond.</p>
<p>When each carbon has one H, the simple <b>cis</b> (same side) and <b>trans</b> (opposite sides) labels work. For the general case, rank the two groups on each carbon with the same CIP rules used for R/S. If the two higher-priority groups are on the same side, the alkene is <b>Z</b> (zusammen, together); on opposite sides, <b>E</b> (entgegen, opposite). E and Z usually match trans and cis, but not always, because priority is decided by atomic number, not by size.</p>
<p>Rings behave the same way. A ring cannot rotate about its ring bonds without breaking, so substituents on a ring are fixed on the same face (cis) or opposite faces (trans), and cis- and trans-1,2-dimethylcyclohexane are diastereomers.</p>

<h3>7. Conformations of open chains</h3>
<p>Rotation about a C–C single bond is fast, but not free of cost. The clearest way to see it is a <b>Newman projection</b>: look straight down the bond, draw the front carbon as a point where three bonds meet and the back carbon as a circle with its three bonds coming out from the edge.</p>
<ul><li><b>Ethane</b> has two extreme shapes. In the <b>staggered</b> conformation the front and back C–H bonds are 60° apart; in the <b>eclipsed</b> conformation they line up. Eclipsed ethane is about 12 kJ/mol higher in energy, roughly 4 kJ/mol for each pair of eclipsing H atoms. This energy cost from eclipsing bonds is <b>torsional strain</b>.</li>
<li><b>Butane</b>, rotated about C2–C3, has more shapes because the methyl groups are bulky. The <b>anti</b> conformation (methyls 180° apart) is the lowest. The two <b>gauche</b> conformations (methyls 60° apart) are about 3.8 kJ/mol higher because the methyls crowd each other: <b>steric strain</b>. The eclipsed forms are higher still, about 16 kJ/mol when a methyl eclipses an H and about 19 kJ/mol when the two methyls eclipse each other (the syn form).</li></ul>
<figure class="lf">{f3}<figcaption><b>Figure 3.</b> Energy of butane as the C2–C3 bond turns. Minima are staggered (anti and the two gauche forms), maxima are eclipsed. Even the highest barrier (19 kJ/mol) is low enough for ordinary collisions at room temperature to supply it, so the rotation never stops; it only spends most of its time near the minima.</figcaption></figure>
<p>A useful habit: the gauche butane interaction (3.8 kJ/mol) is the unit cost of crowding, and it reappears in cyclohexane rings below.</p>

<h3>8. Cyclohexane and the chair</h3>
<p>A flat six-membered ring would have 120° angles and every bond eclipsed. Instead cyclohexane puckers into a <b>chair</b> conformation, in which every C–C–C angle is close to the tetrahedral 109.5° and every C–C bond is staggered. The chair is essentially free of angle strain and torsional strain, which is why six-membered rings are so common in nature.</p>
<p>Each carbon in a chair has two positions for substituents:</p>
<ul><li><b>Axial</b> bonds point straight up or down, parallel to the ring's axis, alternating up, down, up around the ring.</li>
<li><b>Equatorial</b> bonds point outward, roughly around the ring's "equator", tilted slightly opposite to the axial bond on the same carbon.</li></ul>
<p>The ring is not frozen. In a <b>ring flip</b> the chair passes through higher-energy shapes (half-chair, twist-boat) into the other chair, and in doing so <b>every axial position becomes equatorial and every equatorial becomes axial</b>. Up stays up: a group on the top face stays on the top face; only its axial/equatorial character changes.</p>
<figure class="lf">{f4}<figcaption><b>Figure 4.</b> Methylcyclohexane before and after a ring flip. Axial bonds are drawn in red, equatorial in green. The methyl that is axial in one chair is equatorial in the other; the equatorial chair is lower in energy and dominates the equilibrium.</figcaption></figure>
<p>Axial substituents are crowded by the two other axial H atoms on the same face, three carbons apart: <b>1,3-diaxial interactions</b>. Seen along the ring bonds, an axial methyl is gauche to two ring carbons, so it costs about 2 × 3.8 ≈ 7.6 kJ/mol; the measured value is 7.3 kJ/mol. That energy gap gives an equilibrium constant of about 19 at 25 °C, so about 95% of methylcyclohexane molecules have the methyl equatorial at any instant. Bigger groups pay more: a tert-butyl group costs over 20 kJ/mol axial, so it effectively <b>locks</b> the ring with tert-butyl equatorial.</p>
<p>For disubstituted rings, decide cis or trans first, then place groups:</p>
<table><tr><th>Pattern</th><th>cis</th><th>trans</th></tr>
<tr><td>1,2</td><td>axial + equatorial</td><td>both equatorial or both axial</td></tr>
<tr><td>1,3</td><td>both equatorial or both axial</td><td>axial + equatorial</td></tr>
<tr><td>1,4</td><td>axial + equatorial</td><td>both equatorial or both axial</td></tr></table>
<p>When one chair can have both groups equatorial, that chair wins. When each chair must have one group axial, the larger group takes the equatorial position.</p>

<h3>9. Worked examples</h3>
<div class="lx"><b>Example 1 · Classify the pairs.</b>
<p>(a) cis- and trans-but-2-ene: same connectivity, not mirror images, so <b>diastereomers</b>. (b) Pentane and 2,2-dimethylpropane: different connectivity, so <b>constitutional isomers</b>. (c) The anti and gauche forms of butane: interconvert by rotation, so <b>conformers</b>, not isomers.</p></div>
<div class="lx"><b>Example 2 · Assign R or S to an alanine drawing.</b>
<p>Alanine is CH<sub>3</sub>CH(NH<sub>2</sub>)COOH. The drawing has H on a dash, NH<sub>2</sub> at the top, COOH lower right and CH<sub>3</sub> lower left. Priorities: N (7) is 1. COOH carbon carries (O, O, O) and CH<sub>3</sub> carries (H, H, H), so COOH is 2 and CH<sub>3</sub> is 3; H is 4. With H away, top → lower right → lower left is clockwise: <b>R</b>. Swapping the COOH and CH<sub>3</sub> positions gives S, which is the form found in proteins (L-alanine).</p></div>
<div class="lx"><b>Example 3 · The lowest group points at you.</b>
<p>A drawing of 2-chlorobutane has H on a wedge, and the path Cl → ethyl → methyl appears counterclockwise. Because H is toward the viewer, reverse: the center is <b>R</b>.</p></div>
<div class="lx"><b>Example 4 · How many stereoisomers does pentane-2,3-diol have? And butane-2,3-diol?</b>
<p>Pentane-2,3-diol, CH<sub>3</sub>CH(OH)CH(OH)CH<sub>2</sub>CH<sub>3</sub>, has two different chirality centers and no internal symmetry, so it has 2<sup>2</sup> = <b>4</b> stereoisomers (two pairs of enantiomers). Butane-2,3-diol has two centers but identical halves, so the RS form is meso: <b>3</b> stereoisomers.</p></div>
<div class="lx"><b>Example 5 · Enantiomeric excess.</b>
<p>A sample of a compound whose pure (+) enantiomer has [α] = +12.0° shows [α] = +9.0°. ee = 9.0/12.0 × 100% = <b>75%</b>. The (+) enantiomer makes up 75 + 25/2 = <b>87.5%</b> and the (−) enantiomer 12.5%.</p></div>
<div class="lx"><b>Example 6 · E or Z?</b>
<p>In CH<sub>3</sub>CBr=CHCH<sub>3</sub>, Br outranks CH<sub>3</sub> on C2, and CH<sub>3</sub> outranks H on C3. If Br and the C3 methyl are on the same side, the alkene is <b>(Z)-2-bromobut-2-ene</b>, even though the two methyl groups are on opposite sides (which a cis/trans label based on the chain would call trans).</p></div>
<div class="lx"><b>Example 7 · The most stable chair of cis-1-tert-butyl-4-methylcyclohexane.</b>
<p>1,4-cis means one axial and one equatorial in either chair. tert-Butyl is far bulkier, so it takes the equatorial position and the methyl is <b>axial</b>. The ring is effectively locked in that chair.</p></div>

<h3>10. Common mistakes</h3>
<ul><li>Ranking by the size or mass of a whole group instead of by atomic number at the first point of difference.</li>
<li>Adding up atomic numbers in a branch: CIP compares lists item by item, it never sums.</li>
<li>Forgetting to reverse R/S when the lowest priority group is on a wedge or on a horizontal Fischer bond.</li>
<li>Assuming (+) means R. Sign of rotation is measured; R/S is assigned from the drawing. They are unrelated.</li>
<li>Counting 2<sup>n</sup> stereoisomers without checking for a meso form when the two halves of a molecule are the same.</li>
<li>Calling conformers isomers, or thinking a ring flip changes cis to trans. It changes axial to equatorial; it never moves a group to the other face.</li>
<li>Drawing axial bonds tilted. Axial bonds are vertical in a standard chair drawing; equatorial bonds are parallel to ring bonds one carbon removed.</li></ul>

<h3>11. Check yourself</h3>
<ul><li>Which of these have a chirality center: 2-chlorobutane, 2-chloropropane, 3-chloropentane, 2-chloropentane? (Only 2-chlorobutane and 2-chloropentane.)</li>
<li>Rank –CH<sub>2</sub>OH, –CHO, –COOH and –CH(CH<sub>3</sub>)<sub>2</sub> by CIP priority, and explain each step in one line.</li>
<li>Why is meso-tartaric acid optically inactive even though it has two chirality centers?</li>
<li>A sample is 70% (R) and 30% (S). What is its ee, and what fraction of the pure enantiomer's rotation will it show?</li>
<li>Draw both chairs of trans-1,2-dimethylcyclohexane and say which is more stable and why.</li></ul>

<h3>Summary</h3>
<ul><li>Isomers: constitutional (different connectivity) or stereoisomers (same connectivity). Stereoisomers are enantiomers (mirror images) or diastereomers (everything else). Conformers are not isomers.</li>
<li>A chirality center is an sp<sup>3</sup> carbon with four different groups. A molecule with a mirror plane is achiral.</li>
<li>CIP: rank by atomic number, break ties at the first difference, duplicate atoms for multiple bonds. Lowest priority away; clockwise R, counterclockwise S; reverse if it points toward you.</li>
<li>Enantiomers rotate light equally and oppositely; [α] = α/(l·c); ee = observed/pure × 100%; racemates and meso compounds show no rotation.</li>
<li>n centers give at most 2<sup>n</sup> stereoisomers; identical halves give meso forms and fewer.</li>
<li>Alkenes and rings: E/Z by CIP priority; cis/trans when the groups are simple.</li>
<li>Staggered beats eclipsed (torsional strain); anti beats gauche (3.8 kJ/mol steric strain).</li>
<li>Cyclohexane chair: axial and equatorial positions swap on a ring flip; large groups prefer equatorial (methyl 7.3 kJ/mol, about 95:5; tert-butyl locks the ring).</li></ul>
'''
open('ch3.html', 'w', encoding='utf-8').write(html)
print(len(html.split()), 'tokens')
