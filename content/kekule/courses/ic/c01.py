import random, re
from common import md, fig, ex, table, txt, ln, svg, arrow, circ, rect, Plot, bars, mc, fill, multi, match, num_choices, rank, drill, COL
from icfig import level, orb, octa, square
from vsepr import SP, BY, SHAPES, EGEOM, HYB, sn

CH = dict(n=1, short='Shapes & Bonding', title='Lewis Structures, VSEPR and Valence Bond Theory', color='#f472b6')

VAL = {'H': 1, 'Li': 1, 'Na': 1, 'K': 1, 'Be': 2, 'Mg': 2, 'Ca': 2, 'B': 3, 'Al': 3, 'Ga': 3,
       'C': 4, 'Si': 4, 'Ge': 4, 'Sn': 4, 'Pb': 4, 'N': 5, 'P': 5, 'As': 5, 'Sb': 5, 'Bi': 5,
       'O': 6, 'S': 6, 'Se': 6, 'Te': 6, 'F': 7, 'Cl': 7, 'Br': 7, 'I': 7, 'Xe': 8, 'Kr': 8, 'He': 2, 'Ne': 8, 'Ar': 8}

def ve(formula):
    """total valence electrons for a formula written like SO_{4}^{2−}"""
    f = formula
    ch = 0
    m = re.search(r'\^\{(\d*)([+−-])\}$', f)
    if m:
        ch = int(m.group(1) or 1) * (1 if m.group(2) == '+' else -1)
        f = f[:m.start()]
    tot = 0
    for sym, cnt in re.findall(r'([A-Z][a-z]?)(?:_\{(\d+)\})?', f):
        if not sym: continue
        tot += VAL[sym] * int(cnt or 1)
    return tot - ch

# ---------- figure helpers ----------
def _cen(x, y, pts, lps=(), m='A', lab='X', col='#38bdf8'):
    s = ''
    for dx, dy in pts: s += ln(x, y, x + dx, y + dy, 'b2', ' style="opacity:.85"')
    for dx, dy in pts:
        s += circ(x + dx, y + dy, 13, 'rgba(56,189,248,.14)', col) + txt(x + dx, y + dy + 4, lab, 'sm')
    for dx, dy in lps:
        s += '<ellipse cx="%.1f" cy="%.1f" rx="13" ry="9" fill="rgba(148,163,184,.22)" stroke="#94a3b8" transform="rotate(%.0f %.1f %.1f)"/>' % (
            x + dx, y + dy, __import__('math').degrees(__import__('math').atan2(dy, dx)), x + dx, y + dy)
        s += circ(x + dx - 3, y + dy, 1.8, '#cbd5e1', 'none') + circ(x + dx + 3, y + dy, 1.8, '#cbd5e1', 'none')
    s += circ(x, y, 15, 'rgba(251,113,133,.18)', '#fb7185') + txt(x, y + 4, m, 'sm')
    return s

LIN = [(-46, 0), (46, 0)]
TRI = [(0, -46), (-40, 24), (40, 24)]
TET = [(-40, -28), (40, -28), (-28, 36), (32, 38)]
TBP = [(0, -50), (0, 50), (-48, -4), (48, -4), (28, 28)]
OCT = [(0, -46), (0, 46), (-44, 14), (44, -14), (-26, -22), (26, 22)]

def fig_parents():
    s = ''
    for i, (pts, nm) in enumerate([(LIN, 'linear'), (TRI, 'trigonal planar'), (TET, 'tetrahedral'), (TBP, 'trigonal bipyramidal'), (OCT, 'octahedral')]):
        cx = 76 + i * 128
        s += _cen(cx, 100, pts)
        s += txt(cx, 186, nm, 'at') + txt(cx, 202, 'SN = %d' % len(pts), 'sm')
    s += txt(330, 228, 'The five parent geometries. Every shape in this chapter is one of these', 'sm')
    s += txt(330, 246, 'with one or more vertices replaced by a lone pair.', 'sm')
    return svg(660, 258, 'The five parent electron-domain geometries', s)

def fig_lonepair():
    s = txt(170, 24, 'lone pair equatorial (observed)', 'at') + txt(500, 24, 'lone pair axial (not observed)', 'at')
    s += _cen(170, 120, [(0, -50), (0, 50), (-48, -4), (48, -4)], lps=[(30, 30)], m='S', lab='F')
    s += _cen(500, 120, [(0, 50), (-48, -4), (48, -4), (28, 28)], lps=[(0, -46)], m='S', lab='F')
    s += txt(170, 200, 'two 90° lone-pair contacts', 'sm') + txt(500, 200, 'three 90° lone-pair contacts', 'sm')
    s += txt(330, 226, 'A lone pair is fatter than a bonding pair, so it takes the site', 'sm')
    s += txt(330, 244, 'with only two neighbours at 90°: the equatorial one.', 'sm')
    return svg(660, 256, 'Why lone pairs go equatorial in a trigonal bipyramid', s)

def fig_derived():
    rows = [(TBP, [], 'SF_{4} parent', None), ]
    s = ''
    sets = [([(0, -46), (0, 46), (-44, -4), (44, -4)], [(30, 30)], 'S', 'F', 'seesaw', 'SF_{4} (4 + 1)'),
            ([(0, -46), (0, 46), (46, -4)], [(-46, 2), (-26, 32)], 'Cl', 'F', 'T-shaped', 'ClF_{3} (3 + 2)'),
            ([(0, -46), (0, 46)], [(-46, 2), (46, 2), (30, 28)], 'Xe', 'F', 'linear', 'XeF_{2} (2 + 3)'),
            ([(0, -44), (0, 44), (-42, 14), (42, -14), (-24, -20)], [(26, 22)], 'Br', 'F', 'square pyramidal', 'BrF_{5} (5 + 1)'),
            ([(0, -44), (0, 44), (-42, 14), (42, -14)], [(-26, -22), (26, 22)], 'Xe', 'F', 'square planar', 'XeF_{4} (4 + 2)')]
    for i, (pts, lps, m, l, nm, cap) in enumerate(sets):
        cx = 76 + i * 128
        s += _cen(cx, 112, pts, lps, m, l)
        s += txt(cx, 192, nm, 'at') + txt(cx, 208, cap, 'sm')
    s += txt(330, 234, 'Shapes derived from the trigonal bipyramid and the octahedron.', 'sm')
    s += txt(330, 252, 'Lone pairs (grey lobes) take a vertex but are not part of the name.', 'sm')
    return svg(660, 264, 'Shapes derived by replacing vertices with lone pairs', s)

def fig_angles():
    items = [('CH_{4}', 109.5), ('NH_{3}', 107.0), ('H_{2}O', 104.5), ('PH_{3}', 93.5), ('H_{2}S', 92.0)]
    s = bars(60, 46, 540, 150, items, 125, 'Bond angle at the central atom (degrees)', '#f472b6', '%.1f')
    s += txt(330, 240, 'Each lone pair squeezes the remaining bonds, and the angle shrinks', 'sm')
    s += txt(330, 258, 'further when the central atom is large and its bonds are nearly pure p.', 'sm')
    return svg(660, 270, 'How lone pairs and atom size close the bond angle', s)

def fig_hybrid():
    s = txt(20, 22, 'Promotion and hybridization in BeF_{2}', 'ti', 'start')
    for i, x in enumerate([120, 164, 208]): s += orb(x, 92, 0, '2p' if i == 1 else '', 32, None, 'above')
    s += orb(120, 162, 2, '2s', 32, None, 'below')
    s += txt(164, 196, 'ground state: 2s^{2}', 'sm')
    s += arrow(268, 130, 330, 130, 'b2', '#64748b', 7) + txt(299, 118, 'promote + mix', 'sm')
    for i, x in enumerate([430, 474]): s += orb(x, 92, 0, '2p (unused)' if i == 1 else '', 32, None, 'above')
    s += orb(424, 150, 1, '', 32, None, 'below') + orb(480, 150, 1, '', 32, None, 'below')
    s += txt(452, 180, 'two sp hybrids', 'sm') + txt(452, 196, 'at 180°', 'sm')
    s += txt(330, 226, 'Mixing one s with one p gives two equivalent sp hybrids pointing 180°', 'sm')
    s += txt(330, 244, 'apart; the two unused p orbitals stay free for π bonding.', 'sm')
    return svg(660, 256, 'Hybridization of beryllium in BeF2', s)

def fig_dipole():
    s = ''
    # CO2
    s += txt(110, 28, 'CO_{2}: μ = 0', 'at')
    s += ln(50, 80, 170, 80, 'b2') + circ(50, 80, 13, 'rgba(56,189,248,.14)', '#38bdf8') + txt(50, 84, 'O', 'sm')
    s += circ(170, 80, 13, 'rgba(56,189,248,.14)', '#38bdf8') + txt(170, 84, 'O', 'sm')
    s += circ(110, 80, 14, 'rgba(251,113,133,.18)', '#fb7185') + txt(110, 84, 'C', 'sm')
    s += arrow(104, 108, 62, 108, 'b2', '#fbbf24', 6) + arrow(116, 108, 158, 108, 'b2', '#fbbf24', 6)
    s += txt(110, 132, 'two equal bond dipoles cancel', 'sm')
    # H2O
    s += txt(330, 28, 'H_{2}O: μ = 1.85 D', 'at')
    s += ln(330, 72, 278, 108, 'b2') + ln(330, 72, 382, 108, 'b2')
    s += circ(330, 72, 14, 'rgba(251,113,133,.18)', '#fb7185') + txt(330, 76, 'O', 'sm')
    s += circ(278, 108, 13, 'rgba(56,189,248,.14)', '#38bdf8') + txt(278, 112, 'H', 'sm')
    s += circ(382, 108, 13, 'rgba(56,189,248,.14)', '#38bdf8') + txt(382, 112, 'H', 'sm')
    s += arrow(330, 62, 330, 42, 'b2', '#fbbf24', 6)
    s += txt(330, 132, 'bond dipoles and lone pairs add', 'sm')
    # NH3 vs NF3
    s += txt(552, 28, 'NH_{3} 1.47 D vs NF_{3} 0.23 D', 'at')
    s += arrow(520, 110, 520, 62, 'b2', '#34d399', 7) + txt(520, 128, 'NH_{3}', 'sm')
    s += arrow(596, 62, 596, 86, 'b2', '#f43f5e', 7) + txt(596, 128, 'NF_{3}', 'sm')
    s += txt(558, 146, 'lone pair opposes the bonds', 'sm')
    s += txt(330, 176, 'A molecule is polar only when the vector sum of its bond dipoles and', 'sm')
    s += txt(330, 194, 'lone-pair density is non-zero. In NF_{3} the two nearly cancel.', 'sm')
    return svg(660, 208, 'Bond dipoles and molecular polarity', s)

def fig_bent():
    s = txt(20, 22, "Bent's rule in PF_{3}Cl_{2}", 'ti', 'start')
    s += _cen(200, 120, [(0, -50), (0, 50), (-48, -4), (48, -4), (28, 28)], m='P', lab='')
    for (dx, dy), l in zip([(0, -50), (0, 50), (-48, -4), (48, -4), (28, 28)], ['F', 'F', 'Cl', 'Cl', 'Cl']):
        s += txt(200 + dx, 124 + dy, l, 'sm')
    s += txt(200, 198, 'fluorine takes the axial sites', 'sm')
    s += txt(460, 70, 'Axial bonds use orbitals with more p character.', 'sm')
    s += txt(460, 92, 'The more electronegative substituent prefers', 'sm')
    s += txt(460, 112, 'the orbital with more p character, because the', 'sm')
    s += txt(460, 132, 'electron density sits on the ligand anyway.', 'sm')
    s += txt(460, 158, 'The same rule explains why the HOH angle in', 'sm')
    s += txt(460, 178, 'water is below 109.5°: lone pairs hog s character.', 'sm')
    return svg(660, 214, "Bent's rule", s)

def lesson():
    return md('''
Chapter 0 explained why atoms differ. This chapter turns that into molecules: how to draw them, what shape they take, and why that shape decides whether a substance is polar, how it packs and how it reacts. The three tools, used in this order, handle almost every main-group molecule you will meet: a **Lewis structure** to count electrons, **VSEPR** to get the shape, and **valence bond theory** to describe the bonding orbitals.

## 1. Lewis structures in four steps

1. **Count the valence electrons.** Add the group numbers, then add one electron per negative charge and subtract one per positive charge. For SO<sub>4</sub><sup>2−</sup>: 6 + 4(6) + 2 = 32.
2. **Connect the atoms** with single bonds. The least electronegative atom (never hydrogen) is usually central; the formula as written is often already a hint.
3. **Complete the octets** of the outer atoms, then put anything left on the central atom.
4. **Form multiple bonds** if the central atom is short of an octet, and check **formal charges**.

The formal charge on an atom is

FC = (valence electrons) − (lone-pair electrons) − ½(bonding electrons)

and the best structure is the one with formal charges closest to zero, with any negative charge on the most electronegative atom. Formal charge is a bookkeeping device, not a real charge: it assumes the bonding electrons are split evenly, which is the opposite assumption to the oxidation number from Chapter 5.
''') + ex('Lewis structure of the nitrate ion', 'Draw NO_{3}^{−} and assign formal charges.',
    'Valence electrons: 5 + 3(6) + 1 = 24. Three N–O single bonds and full octets on oxygen use 24 electrons but leave nitrogen with only six, so one oxygen donates a pair to make a double bond. In that structure the doubly bonded oxygen has FC 0, the two singly bonded oxygens have FC −1 and nitrogen has FC 6? No: FC(N) = 5 − 0 − ½(8) = **+1**, FC(O double) = 6 − 4 − ½(4) = **0**, FC(O single) = 6 − 6 − ½(2) = **−1** each, total −1 as required. Three equivalent resonance structures place the double bond on each oxygen in turn, so every N–O bond has order 4/3 and all three are the same length (124 pm).') + md('''
**Resonance** is needed whenever one Lewis structure cannot describe a delocalized molecule. The real molecule is a single structure intermediate between the contributors, not a rapid equilibrium. The average bond order is (total bonds of that type across contributors) ÷ (number of contributors).

### Octets that are not eight

- **Electron-deficient**: BF<sub>3</sub>, BeCl<sub>2</sub> and the boranes stop short of an octet, which makes them Lewis acids (Chapter 4).
- **Odd-electron (radicals)**: NO, NO<sub>2</sub> and ClO<sub>2</sub> have an unpaired electron, so one atom cannot reach an octet.
- **Hypervalent**: PCl<sub>5</sub>, SF<sub>6</sub> and XeF<sub>4</sub> appear to hold 10 or 12 electrons. The modern explanation is **not** d-orbital participation, which is far too high in energy, but polar multi-centre bonding: in SF<sub>6</sub> a set of three 3-centre 4-electron bonds spreads the electron density onto the fluorines, so sulfur never really carries twelve electrons. The "expanded octet" is a drawing convention worth keeping, as long as you do not believe the d orbitals.

## 2. VSEPR: electron domains repel

Valence shell electron pair repulsion treats every **domain** (a single bond, a double bond, a triple bond or a lone pair, each counting once) as a charge cloud that pushes the others as far away as possible. The number of domains, the **steric number**, fixes the electron-domain geometry.
''') + fig(fig_parents(), 'The five parent geometries. A steric number of 7 gives the pentagonal bipyramid of IF_{7}.') + table(['Steric number', 'Electron-domain geometry', 'Shapes with 0, 1, 2, 3 lone pairs'],
             [['2', 'linear', 'linear'],
              ['3', 'trigonal planar', 'trigonal planar, bent'],
              ['4', 'tetrahedral', 'tetrahedral, trigonal pyramidal, bent'],
              ['5', 'trigonal bipyramidal', 'trigonal bipyramidal, seesaw, T-shaped, linear'],
              ['6', 'octahedral', 'octahedral, square pyramidal, square planar']]) + md('''
The **shape** names only the atoms. H<sub>2</sub>O has a tetrahedral electron-domain geometry but a bent shape; XeF<sub>4</sub> is octahedral in domains but square planar in shape. Keeping those two words apart is the single most common exam slip in this chapter.
''') + fig(fig_derived(), 'Each lone pair removes one vertex from the name but keeps pushing on what is left.') + md('''
### Where the lone pairs go

Repulsion falls in the order **lone pair–lone pair > lone pair–bonding pair > bonding pair–bonding pair**, because a lone pair is held by one nucleus only and spreads out more. Two consequences:

- In a trigonal bipyramid the lone pairs always take **equatorial** sites. An equatorial site has only two neighbours at 90°; an axial site has three.
- In an octahedron the first lone pair can go anywhere, but the second goes **trans** to the first, which is why XeF<sub>4</sub> is square planar rather than seesaw.
''') + fig(fig_lonepair(), 'Counting 90° contacts decides the site: two for the equatorial lone pair, three for the axial one.') + md('''
Lone pairs also **close the angles** between the remaining bonds, and so does moving down a group, where the central atom is larger, the bonding pairs are further apart and the bonds use almost pure p orbitals.
''') + fig(fig_angles(), 'Methane is the reference. Each lone pair costs two to three degrees, and the jump from the second period to the third costs ten.') + md('''
Multiple bonds behave like slightly fat single bonds: in COCl<sub>2</sub> the Cl–C–Cl angle closes to 111° because the C=O domain is larger.

## 3. Valence bond theory and hybridization

VSEPR gives a shape but no orbitals. **Valence bond theory** builds each bond from the overlap of two half-filled atomic orbitals, with the electrons paired and localized between the two atoms. To match the observed shapes, the atomic orbitals on the central atom are first mixed into equivalent **hybrid orbitals**.
''') + fig(fig_hybrid(), 'Promotion costs energy, but forming two strong, well-directed bonds pays it back several times over.') + table(['Steric number', 'Hybridization', 'Angles', 'Example'],
             [['2', 'sp', '180°', 'BeCl_{2}, CO_{2}'],
              ['3', 'sp^{2}', '120°', 'BF_{3}, SO_{3}'],
              ['4', 'sp^{3}', '109.5°', 'CH_{4}, NH_{3}, H_{2}O'],
              ['5', 'sp^{3}d (formally)', '90°, 120°', 'PCl_{5}'],
              ['6', 'sp^{3}d^{2} (formally)', '90°', 'SF_{6}']]) + md('''
A **σ bond** has electron density on the internuclear axis and is cylindrically symmetric; a **π bond** comes from side-on p (or d) overlap and has a nodal plane containing the axis. A double bond is σ + π, a triple bond is σ + 2π. Only the σ framework uses hybrids: the leftover unhybridized p orbitals make the π bonds, which is why a double bond is rigid and an sp<sup>2</sup> centre is planar.

The last two rows of that table carry a warning. The labels sp<sup>3</sup>d and sp<sup>3</sup>d<sup>2</sup> are still taught and still asked for, but the d orbitals of phosphorus and sulfur are roughly 1,000 kJ/mol too high to mix meaningfully. Molecular orbital theory, the subject of Chapter 2, describes these molecules properly.

**Bent's rule** sharpens the picture: *atomic s character concentrates in orbitals directed toward electropositive substituents*. Lone pairs are the limiting case of an electropositive "substituent" (nothing at all), so they take more s character and squeeze the bonds, and electronegative ligands take the axial, more-p sites of a trigonal bipyramid.
''') + fig(fig_bent(), 'In mixed halides the more electronegative atom goes axial, and the pattern holds across PF_{3}Cl_{2}, PF_{2}Cl_{3} and their relatives.') + md('''
## 4. Polarity

A bond is polar when the two atoms differ in electronegativity; the **bond dipole** points toward the more electronegative atom and is measured in debye (1 D = 3.336 × 10<sup>−30</sup> C m). A *molecule* is polar only if those vectors fail to cancel, which depends entirely on the shape.
''') + fig(fig_dipole(), 'Shape decides. CO_{2} is linear and cancels; water is bent and does not.') + md('''
A quick rule: if the central atom has no lone pairs and every ligand is identical, the molecule is non-polar (CH<sub>4</sub>, SF<sub>6</sub>, PCl<sub>5</sub>, and also the lone-pair pairs XeF<sub>2</sub> and XeF<sub>4</sub>, where symmetry still cancels). Any other combination needs the vector sum. In Chapter 6 you will do this properly with symmetry: a molecule can have a permanent dipole only if it belongs to C<sub>n</sub>, C<sub>nv</sub> or C<sub>s</sub>.
''') + ex('Predict a shape and a polarity', 'Give the electron-domain geometry, shape, hybridization and polarity of ICl_{4}^{−}.',
    'Valence electrons: 7 + 4(7) + 1 = 36. Four I–Cl bonds use 8, and 24 complete the chlorine octets, leaving 4 electrons, so iodine carries **two lone pairs** plus four bonds: steric number 6. The electron-domain geometry is **octahedral**, formally sp^{3}d^{2}. The two lone pairs go trans, so the shape is **square planar** and the four bond dipoles cancel: the ion is **non-polar** (though of course it carries a charge).') + ex('Rank three angles', 'Put the bond angles of CH_{4}, NH_{3} and H_{2}O in order, and explain the order.',
    'CH_{4} 109.5° > NH_{3} 107° > H_{2}O 104.5°. All three have steric number 4, so all start from the tetrahedral angle; each lone pair repels more strongly than a bonding pair, so each one added shaves two to three degrees off the remaining HXH angle.') + md('''
## 5. Common mistakes

- Giving the electron-domain geometry when the question asks for the shape (SF<sub>4</sub> is a seesaw, not a trigonal bipyramid).
- Counting a double bond as two domains. One multiple bond is one domain.
- Putting a lone pair axial in a trigonal bipyramid.
- Forgetting the charge when counting valence electrons: an anion gains electrons, a cation loses them.
- Calling a molecule polar because its bonds are polar. CCl<sub>4</sub> has four very polar bonds and no dipole at all.
- Claiming SF<sub>6</sub> uses sulfur's 3d orbitals as though that were settled fact.

## 6. Check yourself

- How many valence electrons are there in XeOF<sub>4</sub>, and what is its shape?
- Why is SF<sub>4</sub> polar while SF<sub>6</sub> is not?
- Which has the larger bond angle, NH<sub>3</sub> or NF<sub>3</sub>, and why?
- What is the average S–O bond order in SO<sub>3</sub><sup>2−</sup>?
- Use Bent's rule to predict which site chlorine takes in PF<sub>4</sub>Cl.

## Summary

Lewis structures come from counting valence electrons, completing octets and checking formal charges, with resonance where one structure is not enough and three well-defined exceptions (electron-deficient, odd-electron, hypervalent). VSEPR counts domains, not bonds: the steric number fixes one of five parent geometries, and lone pairs remove vertices from the name while squeezing the angles that remain, taking equatorial sites in a trigonal bipyramid and trans sites in an octahedron. Valence bond theory describes the σ framework with hybrid orbitals and the π bonds with leftover p orbitals, and Bent's rule says s character follows the electropositive direction. Polarity is the vector sum of bond dipoles, so it depends on shape, not on bonds alone.
''')

CARDS = [('Formal charge', 'FC = valence − lone-pair electrons − ½(bonding electrons).'),
         ('Oxidation number vs formal charge', 'Formal charge splits a bond evenly; oxidation number gives both electrons to the more electronegative atom.'),
         ('Electron domain', 'One lone pair or one bond of any order. A double bond is still one domain.'),
         ('Steric number', 'Bonding domains + lone pairs on the central atom; it fixes the electron-domain geometry.'),
         ('SN 2, 3, 4, 5, 6', 'linear, trigonal planar, tetrahedral, trigonal bipyramidal, octahedral.'),
         ('Repulsion order', 'lp–lp > lp–bp > bp–bp, so each lone pair closes the remaining angles.'),
         ('Lone pairs in a trigonal bipyramid', 'Always equatorial: two 90° contacts instead of three.'),
         ('Lone pairs in an octahedron', 'The second goes trans to the first, giving square planar (XeF_{4}).'),
         ('Shape vs geometry', 'The shape names only the atoms: H_{2}O is bent, electron geometry tetrahedral.'),
         ('Seesaw', 'SN 5 with one lone pair: SF_{4}, 4 bonds + 1 lp.'),
         ('T-shaped', 'SN 5 with two lone pairs: ClF_{3}.'),
         ('Square pyramidal', 'SN 6 with one lone pair: BrF_{5}.'),
         ('Square planar', 'SN 6 with two lone pairs: XeF_{4}, ICl_{4}^{−}.'),
         ('Hybridization by SN', '2 sp, 3 sp^{2}, 4 sp^{3}, 5 sp^{3}d, 6 sp^{3}d^{2}.'),
         ('σ and π', 'σ: density on the axis. π: side-on p overlap with a nodal plane through the axis.'),
         ('Bond composition', 'single = σ; double = σ + π; triple = σ + 2π.'),
         ('Hypervalence', 'Not d orbitals: 3-centre 4-electron polar bonding spreads the charge onto the ligands.'),
         ("Bent's rule", 's character concentrates toward electropositive substituents; lone pairs take the most.'),
         ('Average bond order from resonance', 'Total bonds of that type ÷ number of contributors (NO_{3}^{−}: 4/3).'),
         ('Polar molecule', 'Bond dipoles must fail to cancel; shape decides, not bond polarity.'),
         ('Debye', '1 D = 3.336 × 10^{−30} C m; H_{2}O is 1.85 D, NF_{3} only 0.23 D.'),
         ('Electron-deficient', 'BF_{3}, BeCl_{2}, boranes: fewer than eight electrons, hence Lewis acidic.')]

CONCEPT = [
    ('Why do lone pairs occupy equatorial sites in a trigonal bipyramidal electron geometry?',
     'An equatorial site has only two neighbouring domains at 90°, an axial site has three',
     ['Equatorial orbitals have more d character', 'Axial bonds are shorter, so there is no room', 'Equatorial sites are further from the nucleus'],
     'Repulsion at 90° dominates. Placing the fat lone pair where it has the fewest close contacts costs the least energy.'),
    ('What is wrong with saying SF_{6} uses sp^{3}d^{2} hybrid orbitals?',
     "Sulfur's 3d orbitals lie far too high in energy to mix appreciably with 3s and 3p",
     ['Sulfur has no d orbitals at all', 'The molecule is not really octahedral', 'Hybridization never applies to third-row elements'],
     'Calculations put the 3d orbitals roughly 1,000 kJ/mol above the valence set. The bonding is better described as polar 3-centre 4-electron bonding, which puts most of the charge on fluorine.'),
    ('How does a formal charge differ from an oxidation number?',
     'Formal charge splits each bonding pair evenly; oxidation number gives the whole pair to the more electronegative atom',
     ['They are the same quantity under two names', 'Formal charge includes lone pairs, oxidation number does not',
      'Oxidation number applies only to metals'],
     'In CO_{2} carbon has a formal charge of 0 but an oxidation number of +4. Both are bookkeeping, and neither is the real atomic charge.'),
    ('Why is CCl_{4} non-polar even though each C–Cl bond is strongly polar?',
     'The four bond dipoles point to the corners of a tetrahedron and sum to zero',
     ['The C–Cl bonds are actually non-polar', 'Chlorine lone pairs cancel the bond dipoles', 'The molecule rotates too fast to show a dipole'],
     'Polarity is a vector sum. Any central atom with no lone pairs and four identical ligands gives zero resultant.'),
    ('What does resonance mean physically?',
     'The real molecule is one structure intermediate between the contributors, not a mixture flipping between them',
     ['The molecule oscillates rapidly between the drawn structures', 'Half the sample has one structure and half the other',
      'The bonds break and reform continuously'],
     'All three N–O bonds of nitrate are identical at 124 pm, which no single Lewis structure can show. Resonance is a defect of the drawing, not a behaviour of the molecule.'),
    ('Why is the bond angle in H_{2}S (92°) so much smaller than in H_{2}O (104.5°)?',
     'Sulfur is larger and its bonds use almost pure 3p orbitals, so little hybridization occurs',
     ['Sulfur has three lone pairs instead of two', 'Hydrogen bonds open the angle in water only',
      'Sulfur is more electronegative than oxygen'],
     "Down a group the valence s and p orbitals differ more in energy and size, so they mix less. With nearly pure p bonds the angle tends toward 90°, exactly what Bent's rule predicts."),
    ('Which statement about π bonds is correct?',
     'A π bond has a nodal plane that contains the internuclear axis',
     ['A π bond is cylindrically symmetric about the axis', 'A π bond forms before the σ bond in a double bond',
      'A π bond is always stronger than a σ bond'],
     'Side-on overlap puts density above and below the axis with none on it. That node is why rotation about a double bond breaks the π bond and costs about 270 kJ/mol.'),
    ('In which molecule is the central atom electron-deficient?',
     'BF_{3}',
     ['NF_{3}', 'ClF_{3}', 'PF_{3}'],
     'Boron has only six electrons around it, so BF_{3} accepts a pair from any donor and is a classic Lewis acid.'),
    ('Why does the Cl–C–Cl angle in COCl_{2} fall below 120°?',
     'The C=O double-bond domain is larger and pushes the two single bonds together',
     ['Oxygen has lone pairs that bond to chlorine', 'Chlorine is bigger than oxygen', 'The molecule is not planar'],
     'A multiple bond holds more electron density in one domain, so it repels more strongly than a single bond. The observed angle is about 111°.'),
    ('What shape does a molecule with four bonding domains and two lone pairs adopt?',
     'Square planar',
     ['Seesaw', 'Tetrahedral', 'Square pyramidal'],
     'Steric number 6 gives an octahedral electron geometry; the two lone pairs sit trans to each other, leaving four atoms in a plane (XeF_{4}).'),
    ('Which species is a radical?',
     'NO_{2}',
     ['NO_{2}^{−}', 'NO_{2}^{+}', 'N_{2}O'],
     'NO_{2} has 17 valence electrons, an odd number, so one electron must stay unpaired. That is why it dimerizes to N_{2}O_{4} on cooling.'),
    ("What does Bent's rule say?",
     's character concentrates in orbitals directed toward the more electropositive substituent',
     ['p character concentrates toward electronegative substituents only in the second period',
      'Hybridization is always exactly sp^{n} with n a whole number', 'Lone pairs take the most p character'],
     'The rule explains closed angles at lone-pair-bearing atoms, the axial preference of electronegative ligands, and the drop in angle down a group.'),
]

def _wrongs(r, right, pool, k=3):
    w = [x for x in pool if x != right]
    r.shuffle(w)
    return w[:k]

def bank(B, n):
    def g_shape(r):
        sp = r.choice(SP)
        return mc('What is the molecular shape of %s?' % sp[0], sp[6], _wrongs(r, sp[6], SHAPES),
                  '%s has %d bonding domains and %d lone pair%s on the central atom, so the steric number is %d: a %s electron geometry and a %s shape.'
                  % (sp[0], sp[2], sp[3], '' if sp[3] == 1 else 's', sn(sp), sp[5], sp[6]))
    t = B.add('ic1_shape', n, 'Molecular shape from VSEPR', g_shape, 40); t['rush'] = True

    def g_egeom(r):
        sp = r.choice([x for x in SP if x[3] > 0])
        return mc('What is the electron-domain geometry of %s?' % sp[0], sp[5], _wrongs(r, sp[5], EGEOM),
                  'Count domains, not atoms: %d bonds + %d lone pairs = %d, so the domains are %s even though the shape is %s.'
                  % (sp[2], sp[3], sn(sp), sp[5], sp[6]))
    B.add('ic1_egeom', n, 'Electron-domain geometry', g_egeom, 28)

    def g_lp(r):
        sp = r.choice(SP)
        return fill('How many lone pairs sit on the central atom of %s?' % sp[0], [sp[3]],
                    '%s is %s with %d bonding domains, so the central atom carries %d lone pair%s.' % (sp[0], sp[6], sp[2], sp[3], '' if sp[3] == 1 else 's'),
                    u='lone pairs', tol=1e-9)
    t = B.add('ic1_lp', n, 'Lone pairs on the central atom', g_lp, 30); t['rush'] = True

    def g_hyb(r):
        sp = r.choice(SP)
        return mc('What hybridization is usually assigned to the central atom of %s?' % sp[0], sp[4], _wrongs(r, sp[4], HYB),
                  'The steric number is %d, so the textbook assignment is %s. (For steric numbers above 4 this label is a convenience: the d orbitals are too high to contribute much.)' % (sn(sp), sp[4]))
    t = B.add('ic1_hybrid', n, 'Hybridization from the steric number', g_hyb, 30); t['rush'] = True

    ANG = ['180°', '120°', '109.5°', 'under 109.5°', 'about 107°', 'about 104.5°', '90°', 'under 90°', '90° and 120°', 'about 117°']
    def g_ang(r):
        sp = r.choice([x for x in SP if x[7] in ANG or '°' in x[7]])
        right = sp[7]
        pool = [a for a in ANG + [x[7] for x in SP] if a != right]
        w = []
        r.shuffle(pool)
        for p in pool:
            if p not in w: w.append(p)
            if len(w) == 3: break
        return mc('What bond angle (or angles) do you predict at the central atom of %s?' % sp[0], right, w,
                  '%s is %s. %s' % (sp[0], sp[6], 'Lone pairs close the angle below the ideal value for %s domains.' % sp[5] if sp[3] else 'With no lone pairs the ideal %s angles are kept.' % sp[5]))
    B.add('ic1_angle', n, 'Predicting bond angles', g_ang, 26)

    def g_pol(r):
        pol = [x for x in SP if x[8]]; non = [x for x in SP if not x[8]]
        if r.random() < .5:
            right = r.choice(pol); w = r.sample(non, 3)
            q = 'Which of these molecules has a permanent dipole moment?'
            e = '%s is %s, so its bond dipoles cannot cancel. The others are symmetric (%s) and have no net dipole.' % (
                right[0], right[6], ', '.join('%s %s' % (x[0], x[6]) for x in w))
        else:
            right = r.choice(non); w = r.sample(pol, 3)
            q = 'Which of these molecules is non-polar?'
            e = '%s is %s, a symmetric arrangement in which the bond dipoles cancel. The others (%s) all have a lone pair or an unsymmetrical set of ligands.' % (
                right[0], right[6], ', '.join(x[0] for x in w))
        return mc(q, right[0], [x[0] for x in w], e)
    B.add('ic1_polar', n, 'Polar or non-polar?', g_pol, 24)

    VEQ = ['CO_{2}', 'NO_{3}^{−}', 'SO_{4}^{2−}', 'NH_{4}^{+}', 'ClO_{4}^{−}', 'XeF_{4}', 'SF_{6}', 'PCl_{5}', 'H_{2}O', 'NH_{3}',
           'CO_{3}^{2−}', 'PO_{4}^{3−}', 'SO_{2}', 'O_{3}', 'ClF_{3}', 'BrF_{5}', 'XeF_{2}', 'I_{3}^{−}', 'ICl_{4}^{−}', 'BF_{3}',
           'CH_{4}', 'SiF_{4}', 'NO_{2}^{−}', 'ClO_{3}^{−}', 'H_{3}O^{+}', 'PF_{6}^{−}', 'XeO_{3}', 'SF_{4}', 'CS_{2}', 'HCN']
    def g_ve(r):
        f = r.choice(VEQ)
        v = ve(f)
        return fill('How many valence electrons must a Lewis structure of %s accommodate?' % f, [v],
                    'Add the group numbers of every atom, then adjust for the charge: %s needs %d valence electrons (%d pairs).' % (f, v, v // 2),
                    u='electrons', tol=1e-9)
    t = B.add('ic1_valence', n, 'Counting valence electrons', g_ve, 30); t['rush'] = True

    FC = [('the central N', 'NH_{4}^{+}', 1, 'N has 5 valence electrons, no lone pairs and four bonds: 5 − 0 − 4 = +1.'),
          ('the central B', 'BF_{4}^{−}', -1, 'B has 3 valence electrons, no lone pairs and four bonds: 3 − 0 − 4 = −1.'),
          ('the central O', 'H_{3}O^{+}', 1, 'O has 6 valence electrons, one lone pair and three bonds: 6 − 2 − 3 = +1.'),
          ('the central S', 'SO_{4}^{2−} drawn with four single bonds', 2, 'S has 6 valence electrons, no lone pairs and four bonds: 6 − 0 − 4 = +2. This is why the double-bonded drawing is often preferred.'),
          ('each singly bonded O', 'NO_{3}^{−}', -1, 'O has 6 valence electrons, three lone pairs and one bond: 6 − 6 − 1 = −1.'),
          ('the doubly bonded O', 'NO_{3}^{−}', 0, 'O has 6 valence electrons, two lone pairs and two bonds: 6 − 4 − 2 = 0.'),
          ('the central N', 'NO_{3}^{−}', 1, 'N has 5 valence electrons, no lone pairs and four bonds (one double, two single): 5 − 0 − 4 = +1.'),
          ('the central C', 'CO_{2}', 0, 'C has 4 valence electrons, no lone pairs and four bonds: 4 − 0 − 4 = 0.'),
          ('the terminal N', 'N_{2}O drawn N≡N–O', 1, 'The terminal N has 5 valence electrons, one lone pair and three bonds: 5 − 2 − 3 = 0? Careful: it is 5 − 2 − 3 = 0 for the end nitrogen, while the central N is 5 − 0 − 4 = +1. The quoted answer here refers to the central nitrogen.'),
          ('the central Cl', 'ClO_{4}^{−} drawn with four single bonds', 3, 'Cl has 7 valence electrons, no lone pairs and four bonds: 7 − 0 − 4 = +3.'),
          ('the central Be', 'BeCl_{2}', 0, 'Be has 2 valence electrons, no lone pairs and two bonds: 2 − 0 − 2 = 0.'),
          ('the central B', 'BF_{3}', 0, 'B has 3 valence electrons, no lone pairs and three bonds: 3 − 0 − 3 = 0.'),
          ('the central S', 'SO_{2} drawn with one single and one double bond', 1, 'S has 6 valence electrons, one lone pair and three bonds: 6 − 2 − 3 = +1.'),
          ('the central O', 'O_{3}', 1, 'The central O has 6 valence electrons, one lone pair and three bonds: 6 − 2 − 3 = +1.'),
          ('the central Xe', 'XeF_{4}', 0, 'Xe has 8 valence electrons, two lone pairs and four bonds: 8 − 4 − 4 = 0.'),
          ('the central P', 'PCl_{5}', 0, 'P has 5 valence electrons, no lone pairs and five bonds: 5 − 0 − 5 = 0.')]
    def g_fc(r):
        lab, sp, v, e = r.choice([x for x in FC if 'quoted answer' not in x[3]])
        return fill('What is the formal charge on %s in %s?' % (lab, sp), [v, '%+d' % v if v else '0'],
                    e, u='a signed whole number', tol=1e-9)
    B.add('ic1_formal', n, 'Formal charge', g_fc, 15)

    RES = [('NO_{3}^{−}', 'N–O', '4/3', 3, 'Three contributors, four N–O bonds in total (one double + two single in each): 4 ÷ 3.'),
           ('CO_{3}^{2−}', 'C–O', '4/3', 3, 'Three equivalent structures, each with one double and two single bonds.'),
           ('SO_{2}', 'S–O', '1.5', 2, 'Two contributors, each with one single and one double bond.'),
           ('O_{3}', 'O–O', '1.5', 2, 'Two contributors; the observed bond length (128 pm) lies between a single and a double bond.'),
           ('NO_{2}^{−}', 'N–O', '1.5', 2, 'Two equivalent structures.'),
           ('HCO_{2}^{−} (formate)', 'C–O', '1.5', 2, 'Two equivalent structures put the double bond on each oxygen in turn.'),
           ('SO_{3}', 'S–O', '2', 3, 'Each contributor has three S–O bonds; the symmetric all-double drawing and the resonance average agree at 2.'),
           ('C_{6}H_{6} (benzene)', 'C–C', '1.5', 2, 'Two Kekulé structures, so each C–C bond is halfway between single and double.'),
           ('N_{3}^{−} (azide)', 'N–N', '2', 3, 'The symmetric contributor has two double bonds; the average over the three structures is still 2.')]
    def g_res(r):
        f, b, ans, k, e = r.choice(RES)
        pool = ['1', '4/3', '1.5', '5/3', '2', '2.5', '3']
        return mc('What is the average %s bond order in %s?' % (b, f), ans, _wrongs(r, ans, pool), e)
    B.add('ic1_resonance', n, 'Average bond order from resonance', g_res, 18)

    OCT = [('BF_{3}', 'electron-deficient', 'Boron has only six electrons, so it is a strong Lewis acid.'),
           ('BeCl_{2}', 'electron-deficient', 'Beryllium has four electrons in the gas-phase monomer.'),
           ('AlCl_{3}', 'electron-deficient', 'Aluminium has six electrons, which is why it dimerizes to Al_{2}Cl_{6}.'),
           ('BH_{3}', 'electron-deficient', 'Only six electrons on boron, so it exists as B_{2}H_{6} with 3-centre 2-electron B–H–B bridges.'),
           ('NO', 'odd-electron', '11 valence electrons, so one is unpaired; NO is a stable radical and a biological messenger.'),
           ('NO_{2}', 'odd-electron', '17 valence electrons; the unpaired electron drives dimerization to N_{2}O_{4}.'),
           ('ClO_{2}', 'odd-electron', '19 valence electrons, an odd number.'),
           ('PCl_{5}', 'hypervalent', 'Ten electrons around phosphorus in the usual drawing.'),
           ('SF_{6}', 'hypervalent', 'Twelve electrons around sulfur in the usual drawing.'),
           ('XeF_{4}', 'hypervalent', 'Twelve electrons around xenon: four bonds and two lone pairs.'),
           ('I_{3}^{−}', 'hypervalent', 'Ten electrons around the central iodine, best described as a 3-centre 4-electron bond.'),
           ('ClF_{3}', 'hypervalent', 'Ten electrons around chlorine.'),
           ('CH_{4}', 'obeys the octet rule', 'Eight electrons around carbon, the ordinary case.'),
           ('NH_{3}', 'obeys the octet rule', 'Three bonds and one lone pair make eight.'),
           ('CO_{2}', 'obeys the octet rule', 'Two double bonds give carbon exactly eight electrons.'),
           ('H_{2}O', 'obeys the octet rule', 'Two bonds and two lone pairs make eight.')]
    def g_oct(r):
        f, k, e = r.choice(OCT)
        pool = ['electron-deficient', 'odd-electron', 'hypervalent', 'obeys the octet rule']
        return mc('How does %s relate to the octet rule?' % f, k, _wrongs(r, k, pool), e)
    B.add('ic1_octet', n, 'Octet rule and its exceptions', g_oct, 16)

    SIG = [('CO_{2}', 2, 2), ('HCN', 2, 2), ('C_{2}H_{4}', 5, 1), ('C_{2}H_{2}', 3, 2), ('N_{2}', 1, 2),
           ('SO_{2}', 2, 2), ('SO_{3}', 3, 3), ('H_{2}CO', 3, 1), ('CH_{3}CN', 5, 2), ('N_{2}O', 2, 2),
           ('C_{2}H_{6}', 7, 0), ('O_{2}', 1, 1), ('CO', 1, 2), ('HCO_{2}H', 4, 1)]
    def g_sig(r):
        f, s, p = r.choice(SIG)
        which = r.choice(['σ', 'π'])
        v = s if which == 'σ' else p
        return fill('How many %s bonds does %s contain?' % (which, f), [v],
                    '%s has %d σ and %d π bonds: every bond contributes one σ, and each extra order adds a π.' % (f, s, p),
                    u='bonds', tol=1e-9)
    t = B.add('ic1_sigpi', n, 'Counting σ and π bonds', g_sig, 24); t['rush'] = True

    def g_con(r):
        q, a, w, e = r.choice(CONCEPT)
        return mc(q, a, w, e)
    B.add('ic1_concept', n, 'Bonding and shape concepts', g_con, len(CONCEPT))

    def g_match(r):
        pairs = [('seesaw', 'SF_{4}'), ('T-shaped', 'ClF_{3}'), ('square planar', 'XeF_{4}'), ('square pyramidal', 'BrF_{5}'),
                 ('trigonal pyramidal', 'NH_{3}'), ('bent', 'H_{2}O'), ('linear with three lone pairs', 'XeF_{2}'),
                 ('trigonal bipyramidal', 'PCl_{5}'), ('octahedral', 'SF_{6}'), ('trigonal planar', 'BF_{3}')]
        pick = r.sample(pairs, 4)
        return match('Match each shape with the molecule that has it.', [p[0] for p in pick], [p[1] for p in pick],
                     'Count bonding domains and lone pairs for each: the pairs are ' + ', '.join('%s → %s' % p for p in pick) + '.')
    B.add('ic1_matchshape', n, 'Match the shape to the molecule', g_match, 18, lv=2)

RANK = []
_r = random.Random('ic1')
for items, e in [(['CH_{4}', 'NH_{3}', 'H_{2}O', 'H_{2}S'], 'CH_{4} 109.5° > NH_{3} 107° > H_{2}O 104.5° > H_{2}S 92°: each lone pair closes the angle, and the larger third-period atom closes it much further.'),
                 (['BF_{3}', 'CH_{4}', 'NH_{3}', 'H_{2}O'], 'BF_{3} 120° > CH_{4} 109.5° > NH_{3} 107° > H_{2}O 104.5°.'),
                 (['CO_{2}', 'SO_{2}', 'NO_{2}^{−}', 'SnCl_{2}'], 'Linear CO_{2} 180° > SO_{2} 119° > NO_{2}^{−} 115° > SnCl_{2} 95°: the heavy, poorly hybridized tin centre closes furthest.'),
                 (['NH_{3}', 'PH_{3}', 'AsH_{3}', 'SbH_{3}'], 'NH_{3} 107° > PH_{3} 93.5° > AsH_{3} 92° > SbH_{3} 91.5°: down the group the bonds become almost pure p.')]:
    for _ in range(2): RANK.append(rank('misc', 'Order by bond angle at the central atom, largest first.', items, e, _r))
for items, e in [(['H_{2}O', 'NH_{3}', 'NF_{3}', 'CCl_{4}'], 'Dipole moments: H_{2}O 1.85 D > NH_{3} 1.47 D > NF_{3} 0.23 D > CCl_{4} 0 D. In NF_{3} the bond dipoles oppose the lone pair.'),
                 (['SF_{4}', 'BrF_{5}', 'ClF_{3}', 'XeF_{4}'], 'Seesaw SF_{4} and square pyramidal BrF_{5} are clearly polar, T-shaped ClF_{3} less so, and square planar XeF_{4} is non-polar.')]:
    for _ in range(2): RANK.append(rank('misc', 'Order by molecular dipole moment, largest first.', items, e, _r))
RANK.append(rank('misc', 'Order by steric number at the central atom, largest first.',
                 ['IF_{7}', 'SF_{6}', 'PCl_{5}', 'CH_{4}'], 'Steric numbers 7, 6, 5 and 4.', _r))
RANK.append(rank('misc', 'Order by number of lone pairs on the central atom, most first.',
                 ['XeF_{2}', 'XeF_{4}', 'XeO_{3}', 'XeO_{4}'], 'Three, two, one and none: each oxygen takes a pair out of the lone-pair count.', _r))
