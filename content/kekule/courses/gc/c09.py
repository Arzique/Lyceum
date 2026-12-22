from common import *
import math, random

CH = dict(n=9, short='Molecular Shape', title='Molecular Shape and Bonding Theories', color='#818cf8')

# formula, bonding domains, lone pairs on central, polar (None for ions), ideal angle text
SH = [('CO2', 2, 0, False, '180°'), ('CS2', 2, 0, False, '180°'), ('HCN', 2, 0, True, '180°'), ('BeCl2', 2, 0, False, '180°'), ('SCN^-', 2, 0, None, '180°'), ('NO2^+', 2, 0, None, '180°'),
      ('BF3', 3, 0, False, '120°'), ('SO3', 3, 0, False, '120°'), ('NO3^-', 3, 0, None, '120°'), ('CO3^2-', 3, 0, None, '120°'), ('H2CO', 3, 0, True, '120°'), ('COCl2', 3, 0, True, '120°'),
      ('SO2', 3, 1, True, 'slightly less than 120°'), ('O3', 3, 1, True, 'slightly less than 120°'), ('NO2^-', 3, 1, None, 'slightly less than 120°'),
      ('CH4', 4, 0, False, '109.5°'), ('CCl4', 4, 0, False, '109.5°'), ('CH2Cl2', 4, 0, True, '109.5°'), ('CHCl3', 4, 0, True, '109.5°'), ('NH4^+', 4, 0, None, '109.5°'), ('SO4^2-', 4, 0, None, '109.5°'), ('SiH4', 4, 0, False, '109.5°'), ('ClO4^-', 4, 0, None, '109.5°'),
      ('NH3', 3, 1, True, 'about 107°'), ('PCl3', 3, 1, True, 'less than 109.5°'), ('NF3', 3, 1, True, 'less than 109.5°'), ('H3O^+', 3, 1, None, 'less than 109.5°'), ('ClO3^-', 3, 1, None, 'less than 109.5°'), ('XeO3', 3, 1, True, 'less than 109.5°'),
      ('H2O', 2, 2, True, 'about 104.5°'), ('H2S', 2, 2, True, 'less than 109.5°'), ('OF2', 2, 2, True, 'less than 109.5°'), ('ClO2^-', 2, 2, None, 'less than 109.5°'), ('NH2^-', 2, 2, None, 'less than 109.5°'),
      ('PCl5', 5, 0, False, '90° and 120°'), ('AsF5', 5, 0, False, '90° and 120°'), ('SF4', 4, 1, True, 'less than 90° and 120°'), ('TeCl4', 4, 1, True, 'less than 90° and 120°'),
      ('ClF3', 3, 2, True, 'less than 90°'), ('BrF3', 3, 2, True, 'less than 90°'), ('XeF2', 2, 3, False, '180°'), ('I3^-', 2, 3, None, '180°'),
      ('SF6', 6, 0, False, '90°'), ('PF6^-', 6, 0, None, '90°'), ('BrF5', 5, 1, True, 'less than 90°'), ('IF5', 5, 1, True, 'less than 90°'), ('XeF4', 4, 2, False, '90°'), ('ICl4^-', 4, 2, None, '90°')]
EG = {2: 'linear', 3: 'trigonal planar', 4: 'tetrahedral', 5: 'trigonal bipyramidal', 6: 'octahedral'}
MG = {(2, 0): 'linear', (3, 0): 'trigonal planar', (2, 1): 'bent', (4, 0): 'tetrahedral', (3, 1): 'trigonal pyramidal', (2, 2): 'bent', (5, 0): 'trigonal bipyramidal', (4, 1): 'seesaw',
      (3, 2): 'T-shaped', (2, 3): 'linear', (6, 0): 'octahedral', (5, 1): 'square pyramidal', (4, 2): 'square planar'}
HYB = {2: 'sp', 3: 'sp<sup>2</sup>', 4: 'sp<sup>3</sup>', 5: 'sp<sup>3</sup>d', 6: 'sp<sup>3</sup>d<sup>2</sup>'}
ALLMG = sorted(set(MG.values()))
# diatomics for MO: species, valence electrons in MO set, period-2 ordering type ('B' = s-p mixing (B2,C2,N2), 'O' = O2,F2)
DIA = [('H_{2}', 2), ('H_{2}^{+}', 1), ('He_{2}', 4), ('He_{2}^{+}', 3), ('Li_{2}', 2), ('Be_{2}', 4), ('B_{2}', 6), ('C_{2}', 8), ('N_{2}', 10), ('N_{2}^{+}', 9), ('N_{2}^{−}', 11),
       ('O_{2}', 12), ('O_{2}^{+}', 11), ('O_{2}^{−}', 13), ('O_{2}^{2−}', 14), ('F_{2}', 14), ('Ne_{2}', 16), ('CN^{−}', 10), ('NO', 11), ('NO^{+}', 10), ('CO', 10)]
def mo(sp, ne):
    """bond order, unpaired for 1s-only (ne<=4 with H/He) or period-2 valence MOs"""
    if sp.startswith(('H', 'He')):
        b = min(ne, 2); a = max(0, ne - 2); bo = (b - a) / 2; up = (1 if b == 1 else 0) + (1 if a == 1 else 0); return bo, up
    mixing = not any(x in sp for x in ('O_{2}', 'F_{2}', 'Ne_{2}'))
    order = [('σ2s', 2, 1), ('σ*2s', 2, -1)] + ([('π2p', 4, 1), ('σ2p', 2, 1)] if mixing else [('σ2p', 2, 1), ('π2p', 4, 1)]) + [('π*2p', 4, -1), ('σ*2p', 2, -1)]
    left = ne; b = a = 0; up = 0
    for nm, cap, sgn in order:
        k = min(left, cap); left -= k
        if sgn > 0: b += k
        else: a += k
        if cap == 4: up += k if k <= 2 else 4 - k
        elif k == 1: up += 1
    return (b - a) / 2, up

def fig_geoms():
    s = txt(20, 22, 'The five electron-domain geometries', 'ti', 'start')
    def atom(x, y, r=9, col='#38bdf8'): return circ(x, y, r, col, 'none')
    def bond(x1, y1, x2, y2, dash=False, wedge=False):
        if wedge:
            a = math.atan2(y2 - y1, x2 - x1); px, py = -math.sin(a) * 5, math.cos(a) * 5
            return '<polygon points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" style="fill:currentColor"/>' % (x1, y1, x2 + px, y2 + py, x2 - px, y2 - py)
        return ln(x1, y1, x2, y2, 'b2', ' style="stroke-dasharray:3 3"' if dash else '')
    cx = [65, 185, 305, 435, 565]; cy = 105
    # linear
    x = cx[0]; s += bond(x - 45, cy, x + 45, cy) + atom(x - 45, cy) + atom(x + 45, cy) + atom(x, cy, 11, '#fbbf24')
    # trigonal planar
    x = cx[1]
    for ang in (90, 210, 330):
        a = math.radians(ang); s += bond(x, cy, x + 45 * math.cos(a), cy - 45 * math.sin(a)) + atom(x + 45 * math.cos(a), cy - 45 * math.sin(a))
    s += atom(x, cy, 11, '#fbbf24')
    # tetrahedral
    x = cx[2]; s += bond(x, cy, x, cy - 48) + atom(x, cy - 48) + bond(x, cy, x - 42, cy + 22) + atom(x - 42, cy + 22) + bond(x, cy, x + 38, cy + 30, wedge=True) + atom(x + 38, cy + 30) + bond(x, cy, x + 30, cy + 8, dash=True) + atom(x + 30, cy + 8, 7) + atom(x, cy, 11, '#fbbf24')
    # tbp
    x = cx[3]; s += bond(x, cy, x, cy - 50) + atom(x, cy - 50) + bond(x, cy, x, cy + 50) + atom(x, cy + 50)
    s += bond(x, cy, x - 46, cy + 6) + atom(x - 46, cy + 6) + bond(x, cy, x + 34, cy + 22, wedge=True) + atom(x + 34, cy + 22) + bond(x, cy, x + 30, cy - 12, dash=True) + atom(x + 30, cy - 12, 7) + atom(x, cy, 11, '#fbbf24')
    # oct
    x = cx[4]; s += bond(x, cy, x, cy - 50) + atom(x, cy - 50) + bond(x, cy, x, cy + 50) + atom(x, cy + 50) + bond(x, cy, x - 46, cy) + atom(x - 46, cy) + bond(x, cy, x + 46, cy) + atom(x + 46, cy)
    s += bond(x, cy, x - 22, cy + 22, wedge=True) + atom(x - 22, cy + 22) + bond(x, cy, x + 22, cy - 20, dash=True) + atom(x + 22, cy - 20, 7) + atom(x, cy, 11, '#fbbf24')
    for x, t, a in zip(cx, ['linear', 'trigonal planar', 'tetrahedral', 'trigonal bipyramidal', 'octahedral'], ['180°', '120°', '109.5°', '90°, 120°', '90°']):
        s += txt(x, 182, t, 'sm') + txt(x, 198, '%s · %s' % ({'linear': '2', 'trigonal planar': '3', 'tetrahedral': '4', 'trigonal bipyramidal': '5', 'octahedral': '6'}[t] + ' domains', a), 'sm')
    return svg(640, 210, 'Electron domain geometries', s)

def fig_lp():
    s = txt(20, 22, 'Lone pairs change the molecular shape (tetrahedral electron domains)', 'ti', 'start')
    def lp(x, y, ang):
        a = math.radians(ang)
        return '<ellipse class="lob" cx="%.1f" cy="%.1f" rx="18" ry="10" transform="rotate(%.1f %.1f %.1f)"/>' % (x + 26 * math.cos(a), y - 26 * math.sin(a), -ang, x + 26 * math.cos(a), y - 26 * math.sin(a))
    def at(x, y, c='#fb7185', r=9): return circ(x, y, r, c, 'none')
    cy = 105
    for i, (nm, mol, lps, ang) in enumerate([('CH₄', 'tetrahedral', 0, '109.5°'), ('NH₃', 'trigonal pyramidal', 1, '107°'), ('H₂O', 'bent', 2, '104.5°')]):
        x = 110 + i * 210
        pos = [(x, cy - 48), (x - 42, cy + 22), (x + 38, cy + 30), (x + 30, cy + 6)]
        for j, (px, py) in enumerate(pos):
            if j < lps: s += lp(x, cy, {0: 90, 1: 150}[j] if lps == 2 else 90)
            else: s += ln(x, cy, px, py, 'b2') + at(px, py, 'rgba(255,255,255,.85)', 7)
        s += at(x, cy, '#38bdf8' if i == 1 else ('#fb7185' if i == 2 else '#94a3b8'), 11)
        s += txt(x, 175, nm + ': ' + mol, 'sm') + txt(x, 192, 'H–X–H angle ' + ang, 'sm')
    s += txt(320, 212, 'Lone pairs spread out more than bonding pairs and squeeze the bond angles.', 'sm')
    return svg(640, 222, 'Effect of lone pairs on shape', s)

def fig_mo():
    s = txt(20, 22, 'Molecular orbital diagram for O₂ (valence electrons)', 'ti', 'start')
    X0, X1, XM = 70, 570, 320
    lev = {'2s': 214, '2p': 122, 'σ2s': 230, 'σ*2s': 198, 'σ2p': 160, 'π2p': 132, 'π*2p': 96, 'σ*2p': 62}
    def lines(x, y, n, e):
        out = ''
        for k in range(n):
            xx = x + (k - (n - 1) / 2) * 34
            out += ln(xx - 13, y, xx + 13, y, 'b')
            ee = 2 if e >= 2 else e; e -= ee
            if ee >= 1: out += arrow(xx - 4, y + 9, xx - 4, y - 9, 'b2', '#fbbf24', 4)
            if ee == 2: out += arrow(xx + 4, y - 9, xx + 4, y + 9, 'b2', '#fbbf24', 4)
        return out
    def fill_p(x, y, e):  # Hund for p sets
        out = ''; per = [0, 0, 0]
        for k in range(e): per[k % 3] += 1
        for k in range(3):
            xx = x + (k - 1) * 34; out += ln(xx - 13, y, xx + 13, y, 'b')
            if per[k] >= 1: out += arrow(xx - 4, y + 9, xx - 4, y - 9, 'b2', '#fbbf24', 4)
            if per[k] == 2: out += arrow(xx + 4, y - 9, xx + 4, y + 9, 'b2', '#fbbf24', 4)
        return out
    def fill2(x, y, e):
        out = ''; per = [0, 0]
        for k in range(e): per[k % 2] += 1
        for k in range(2):
            xx = x + (k - .5) * 34; out += ln(xx - 13, y, xx + 13, y, 'b')
            if per[k] >= 1: out += arrow(xx - 4, y + 9, xx - 4, y - 9, 'b2', '#fbbf24', 4)
            if per[k] == 2: out += arrow(xx + 4, y - 9, xx + 4, y + 9, 'b2', '#fbbf24', 4)
        return out
    s += lines(X0, lev['2s'], 1, 2) + fill_p(X0, lev['2p'], 4) + lines(X1, lev['2s'], 1, 2) + fill_p(X1, lev['2p'], 4)
    s += txt(X0, 250, 'O atom', 'sm') + txt(X1, 250, 'O atom', 'sm') + txt(XM, 250, 'O₂ molecule', 'sm') + txt(X0 - 60, lev['2s'] + 4, '2s', 'sm') + txt(X0 - 60, lev['2p'] + 4, '2p', 'sm')
    s += lines(XM, lev['σ2s'], 1, 2) + lines(XM, lev['σ*2s'], 1, 2) + lines(XM, lev['σ2p'], 1, 2) + fill2(XM, lev['π2p'] - 0, 4) + fill2(XM, lev['π*2p'], 2) + lines(XM, lev['σ*2p'], 1, 0)
    for k, y in lev.items():
        if k in ('2s', '2p'): continue
        s += txt(XM + 60, y + 4, k.replace('*', '*'), 'sm', 'start')
    s += txt(XM, 266, 'bond order = (8 − 4)/2 = 2; two unpaired electrons in π*2p, so O₂ is paramagnetic', 'sm')
    return svg(640, 278, 'MO diagram of O2', s)

def lesson():
    L = md('''
A Lewis structure shows which atoms are bonded, but not the molecule's shape, and shape decides almost everything else: polarity, boiling point, how a drug fits an enzyme. This chapter predicts shape with **VSEPR** theory, uses shape to decide whether a molecule is polar, and then looks at two theories of how bonds form: **valence bond theory** with hybrid orbitals, and **molecular orbital theory**, which explains things Lewis structures cannot, such as why O_{2} is magnetic.

## 1. VSEPR: electron domains
Valence-shell electron-pair repulsion theory says that the electron domains around a central atom arrange themselves as far apart as possible. An **electron domain** is a lone pair or a bond to another atom; a double or triple bond counts as **one** domain. Count domains from the Lewis structure, then read off the **electron-domain geometry**:
''')
    L += fig(fig_geoms(), '**Figure 1.** Two to six domains give linear, trigonal planar, tetrahedral, trigonal bipyramidal and octahedral arrangements. Wedges point toward you, dashes away.')
    L += md('''
## 2. Molecular geometry
The **molecular geometry** names the arrangement of the atoms only. When there are no lone pairs it matches the electron-domain geometry; lone pairs occupy positions but are invisible in the shape.
''')
    L += table(['Domains', 'Bonding', 'Lone pairs', 'Molecular geometry', 'Example'], [
        [2, 2, 0, 'linear', '{{CO2}}'], [3, 3, 0, 'trigonal planar', '{{BF3}}'], [3, 2, 1, 'bent', '{{SO2}}'], [4, 4, 0, 'tetrahedral', '{{CH4}}'], [4, 3, 1, 'trigonal pyramidal', '{{NH3}}'], [4, 2, 2, 'bent', '{{H2O}}'],
        [5, 5, 0, 'trigonal bipyramidal', '{{PCl5}}'], [5, 4, 1, 'seesaw', '{{SF4}}'], [5, 3, 2, 'T-shaped', '{{ClF3}}'], [5, 2, 3, 'linear', '{{XeF2}}'], [6, 6, 0, 'octahedral', '{{SF6}}'], [6, 5, 1, 'square pyramidal', '{{BrF5}}'], [6, 4, 2, 'square planar', '{{XeF4}}']])
    L += md('''
Lone pairs are held by only one nucleus, so they spread out and push bonding pairs together: CH_{4} 109.5°, NH_{3} 107°, H_{2}O 104.5°. Multiple bonds also take more room than single bonds. In a trigonal bipyramid, lone pairs go in the **equatorial** positions (where they have more room, only two 90° neighbors); in an octahedron, two lone pairs sit opposite each other, giving square planar.
''')
    L += fig(fig_lp(), '**Figure 2.** Methane, ammonia and water all have four electron domains. Replacing bonds with lone pairs changes the shape and closes the bond angle.')
    L += md('''
For molecules with several central atoms, apply VSEPR to each one. In acetic acid, CH_{3}COOH, the CH_{3} carbon is tetrahedral, the C=O carbon trigonal planar and the OH oxygen bent.

## 3. Molecular polarity
A molecule is **polar** if its bond dipoles do not cancel. Two steps: are there polar bonds, and does the shape cancel them? Symmetric shapes with identical outer atoms and no lone pairs on the central atom (linear AX_{2}, trigonal planar AX_{3}, tetrahedral AX_{4}, trigonal bipyramidal AX_{5}, octahedral AX_{6}) are nonpolar even with polar bonds: CO_{2}, BF_{3}, CCl_{4}, SF_{6}. So are linear XeF_{2} and square planar XeF_{4}, where lone pairs sit symmetrically. Bent, trigonal pyramidal, seesaw, T-shaped and square pyramidal molecules are polar, and so is any otherwise symmetric molecule with different outer atoms (CH_{2}Cl_{2}, CHCl_{3}). Polarity controls solubility ("like dissolves like") and intermolecular forces (Chapter 10).

## 4. Valence bond theory and hybridization
In valence bond theory, a covalent bond forms when orbitals on two atoms **overlap** and share a pair of electrons. Carbon's ground state, 2s^{2}2p^{2}, has only two unpaired electrons and p orbitals at 90°, yet methane has four equal bonds at 109.5°. The fix is **hybridization**: atomic orbitals mix to make an equal number of new, equivalent **hybrid orbitals** pointed in the VSEPR directions.
''')
    L += table(['Electron domains', 'Hybridization', 'Geometry', 'Unhybridized p left (C, N, O)'], [
        ['2', 'sp', 'linear, 180°', '2'], ['3', 'sp^{2}', 'trigonal planar, 120°', '1'], ['4', 'sp^{3}', 'tetrahedral, 109.5°', '0'], ['5', 'sp^{3}d', 'trigonal bipyramidal', ''], ['6', 'sp^{3}d^{2}', 'octahedral', '']])
    L += md('''
(Modern calculations show that d orbitals contribute little to bonding in SF_{6} and PCl_{5}; "sp^{3}d" and "sp^{3}d^{2}" remain standard labels for those geometries in general chemistry.)

## 5. Sigma and pi bonds
Head-on overlap along the bond axis makes a **sigma (σ) bond**. Sideways overlap of parallel p orbitals above and below the axis makes a **pi (π) bond**. Every single bond is one σ; a double bond is one σ + one π; a triple bond is one σ + two π. Because π overlap needs parallel p orbitals, there is no free rotation about a double bond, which is why cis and trans isomers of alkenes exist. In ethylene, C_{2}H_{4}, each carbon is sp^{2}: three σ bonds in a plane and one p orbital forming the π bond. In acetylene each carbon is sp with two π bonds at right angles.

Resonance structures place π bonds in different positions; the π electrons are **delocalized** over several atoms (in NO_{3}^{−}, over all four atoms; in benzene, around the ring).

## 6. Molecular orbital theory
MO theory combines atomic orbitals into orbitals that belong to the whole molecule. Two atomic orbitals make two MOs: a lower-energy **bonding** MO (electron density between the nuclei) and a higher-energy **antibonding** MO (marked *, with a node between the nuclei). Electrons fill MOs by the same rules as atomic orbitals (Aufbau, Pauli, Hund), and

<p class="mono" style="text-align:center">bond order = ½ (bonding electrons − antibonding electrons)</p>

A bond order of zero means no stable molecule: He_{2} has two bonding and two antibonding electrons, so it does not exist. For the second period, the valence MOs fill in the order σ2s, σ*2s, π2p, σ2p, π*2p, σ*2p for B_{2}, C_{2} and N_{2} (s–p mixing raises σ2p above π2p), and σ2s, σ*2s, σ2p, π2p, π*2p, σ*2p for O_{2}, F_{2} and Ne_{2}.
''')
    L += fig(fig_mo(), '**Figure 3.** O_{2} has 12 valence electrons. The last two go into the two degenerate π* orbitals with parallel spins (Hund\'s rule), which a Lewis structure cannot show. Liquid oxygen sticks to the poles of a magnet.')
    L += md('''
MO theory predicts bond order and magnetism together: N_{2} (bond order 3, diamagnetic), O_{2} (2, paramagnetic), O_{2}^{+} (2.5, stronger and shorter than O_{2}), O_{2}^{−} (1.5), F_{2} (1).
''')
    L += ex('Shape and polarity', 'Predict the shape of SF_{4} and decide whether it is polar.',
            'S has 6 valence electrons; four S–F bonds use 4, leaving one lone pair: 5 domains, trigonal bipyramidal electron geometry. The lone pair takes an equatorial position, giving a **seesaw** shape. The dipoles do not cancel: **polar**.')
    L += ex('Hybridization in a larger molecule', 'Give the hybridization of each carbon in acetonitrile, CH_{3}C≡N, and count σ and π bonds.',
            'CH_{3} carbon: 4 domains, **sp^{3}**. Nitrile carbon: 2 domains (C–C and C≡N), **sp**. Bonds: 3 C–H + 1 C–C + 1 in C≡N = **5 σ**; the triple bond adds **2 π**.')
    L += ex('Bond order and magnetism', 'Compare N_{2}^{+} and N_{2}^{−}.',
            'N_{2} has 10 valence electrons and bond order 3. N_{2}^{+} (9): one fewer bonding electron, bond order **2.5**, one unpaired electron. N_{2}^{−} (11): one electron in π*, bond order **2.5**, also paramagnetic. Same bond order, both weaker than N_{2}.')
    L += md('''
## 7. Common mistakes
- Counting a double bond as two electron domains.
- Naming the electron-domain geometry when the molecular geometry was asked (NH_{3} is trigonal pyramidal, not tetrahedral).
- Calling every molecule with polar bonds polar. Check the symmetry.
- Putting lone pairs in axial positions of a trigonal bipyramid.
- Forgetting that every multiple bond contains exactly one σ bond.
- Using the N_{2} MO ordering for O_{2} and F_{2} (or vice versa). For bond order and magnetism of O_{2} the answer happens to be the same, but not always.

## 8. Check yourself
- Predict the shapes of ClO_{3}^{−}, ICl_{4}^{−} and BrF_{3}.
- Which are polar: SO_{3}, SO_{2}, CHCl_{3}, PF_{5}, BrF_{5}?
- What is the hybridization of the central atom in XeF_{2}? In H_{2}CO?
- How many σ and π bonds are in HC≡C–CH=CH_{2}?
- Which has the shorter bond, O_{2} or O_{2}^{2−}? Which is paramagnetic?

## Summary
- VSEPR: count domains (lone pairs and bonded atoms; multiple bonds count once) → electron geometry; lone pairs → molecular geometry.
- Lone pairs compress bond angles; in TBP they go equatorial.
- Polar = polar bonds + an asymmetric shape.
- Hybridization matches domains: 2 sp, 3 sp^{2}, 4 sp^{3}, 5 sp^{3}d, 6 sp^{3}d^{2}.
- Single = σ; double = σ + π; triple = σ + 2π.
- MO theory: bond order = ½(bonding − antibonding); unpaired electrons → paramagnetic (O_{2}).
''')
    return L

CARDS = [
    ('Electron domain', 'A lone pair or a bonded atom (a double or triple bond counts once)'),
    ('4 domains, 1 lone pair', 'Trigonal pyramidal (NH<sub>3</sub>), about 107°'),
    ('4 domains, 2 lone pairs', 'Bent (H<sub>2</sub>O), about 104.5°'),
    ('5 domains, 1 lone pair', 'Seesaw (SF<sub>4</sub>)'),
    ('5 domains, 2 lone pairs', 'T-shaped (ClF<sub>3</sub>)'),
    ('5 domains, 3 lone pairs', 'Linear (XeF<sub>2</sub>, I<sub>3</sub><sup>−</sup>)'),
    ('6 domains, 2 lone pairs', 'Square planar (XeF<sub>4</sub>)'),
    ('6 domains, 1 lone pair', 'Square pyramidal (BrF<sub>5</sub>)'),
    ('Hybridization for 3 domains', 'sp<sup>2</sup>, 120°, one unhybridized p'),
    ('Triple bond composition', '1 σ + 2 π'),
    ('MO bond order', '½(bonding e<sup>−</sup> − antibonding e<sup>−</sup>)'),
    ('Why is O<sub>2</sub> paramagnetic?', 'Two unpaired electrons in the degenerate π*2p orbitals'),
    ('Nonpolar despite polar bonds', 'Symmetric shapes: CO<sub>2</sub>, BF<sub>3</sub>, CCl<sub>4</sub>, PCl<sub>5</sub>, SF<sub>6</sub>, XeF<sub>4</sub>'),
    ('Where do lone pairs go in a trigonal bipyramid?', 'Equatorial positions'),
]

def bank(B, n):
    def shape(r):
        f, bd, lp, pol, ang = r.choice(SH); dom = bd + lp; mg = MG[(bd, lp)]
        k = r.choice(['mg', 'mg', 'eg', 'angle'])
        if k == 'mg':
            wr = [EG[dom]] if EG[dom] != mg else []
            wr += r.sample([x for x in ALLMG if x not in (mg, EG[dom])], 4)
            return mc('What is the molecular geometry of %s?' % cf(f), mg, wr, '%s has %d bonded atoms and %d lone pair%s on the central atom: %d domains (%s electron geometry), so the shape is %s.' % (cf(f), bd, lp, '' if lp == 1 else 's', dom, EG[dom], mg))
        if k == 'eg':
            return mc('What is the electron-domain geometry around the central atom of %s?' % cf(f), EG[dom], [x for x in EG.values() if x != EG[dom]] + ([mg] if mg != EG[dom] else []), '%d electron domains (%d bonds, %d lone pairs) arrange %s.' % (dom, bd, lp, EG[dom]))
        angs = ['180°', '120°', '109.5°', 'slightly less than 120°', 'less than 109.5°', '90°', '90° and 120°', 'less than 90°', 'about 107°', 'about 104.5°', 'less than 90° and 120°']
        return mc('What is the approximate bond angle in %s?' % cf(f), ang, r.sample([a for a in angs if a != ang], 3), '%s is %s; lone pairs squeeze the ideal angles of the %s arrangement.' % (cf(f), mg, EG[dom]))
    B.add('g9_shape', n, 'VSEPR geometry and bond angles', shape, 70)['rush'] = True

    def polar(r):
        f, bd, lp, pol, ang = r.choice([x for x in SH if x[3] is not None]); mg = MG[(bd, lp)]
        if r.random() < .5:
            a = 'polar' if pol else 'nonpolar'
            return mc('Is %s polar or nonpolar?' % cf(f), a, [x for x in ['polar', 'nonpolar', 'it depends on the temperature'] if x != a],
                      '%s is %s. %s' % (cf(f), mg, 'The bond dipoles do not cancel.' if pol else 'The shape is symmetric with identical outer atoms, so the bond dipoles cancel.'))
        P = [x for x in SH if x[3] is True]; NP = [x for x in SH if x[3] is False]
        want = r.choice(['polar', 'nonpolar'])
        if want == 'polar': rr = r.choice(P); ww = r.sample(NP, 3)
        else: rr = r.choice(NP); ww = r.sample(P, 3)
        return mc('Which molecule is %s?' % want, cf(rr[0]), [cf(x[0]) for x in ww], '%s is %s and %s; the others are %s.' % (cf(rr[0]), MG[(rr[1], rr[2])], want, 'nonpolar' if want == 'polar' else 'polar'))
    B.add('g9_polar', n, 'Molecular polarity', polar, 60)['rush'] = True

    def hyb(r):
        f, bd, lp, pol, ang = r.choice(SH); dom = bd + lp
        return mc('What is the hybridization of the central atom in %s?' % cf(f), HYB[dom], [v for k, v in HYB.items() if k != dom][:4], '%d electron domains → %s.' % (dom, HYB[dom]))
    B.add('g9_hyb', n, 'Hybridization', hyb, 48)['rush'] = True

    SP = [('C_{2}H_{6}', 7, 0), ('C_{2}H_{4}', 5, 1), ('C_{2}H_{2}', 3, 2), ('HCN', 2, 2), ('CO_{2}', 2, 2), ('H_{2}CO', 3, 1), ('CH_{3}COOH', 7, 1), ('CH_{2}=CH–CN (acrylonitrile)', 6, 3),
          ('HC≡C–CH=CH_{2}', 7, 3), ('CH_{3}CN', 5, 2), ('N_{2}', 1, 2), ('benzene, C_{6}H_{6}', 12, 3), ('CH_{2}=C=CH_{2} (allene)', 6, 2), ('HCOOH', 4, 1), ('CO(NH_{2})_{2} (urea)', 7, 1), ('C_{3}H_{8}', 10, 0), ('CH_{3}CHO', 6, 1), ('HC≡C–C≡CH', 5, 4)]
    def sigpi(r):
        f, s_, p_ = r.choice(SP); k = r.choice(['s', 'p'])
        v = s_ if k == 's' else p_
        return mc('How many %s bonds are in %s?' % ('σ' if k == 's' else 'π', f), str(v), [str(x) for x in {v + 1, v - 1, v + 2, s_ + p_, p_ if k == 's' else s_} if x >= 0 and x != v], 'Every bond has one σ; each double bond adds one π and each triple bond two π. Total: %d σ and %d π.' % (s_, p_), sort='num')
    B.add('g9_sigpi', n, 'Sigma and pi bonds', sigpi, 36)['rush'] = True

    def mot(r):
        sp, ne = r.choice(DIA); bo, up = mo(sp, ne)
        k = r.choice(['bo', 'mag', 'cmp'])
        fmt = lambda x: ('%g' % x)
        if k == 'bo':
            return mc('According to MO theory, what is the bond order of %s?' % sp, fmt(bo), [fmt(x) for x in {bo + .5, bo - .5, bo + 1, bo - 1, 0} if x >= 0 and x != bo], '%d valence electrons in MOs. Bond order = ½(bonding − antibonding) = %s.' % (ne, fmt(bo)), sort='num')
        if k == 'mag':
            a = 'paramagnetic' if up else 'diamagnetic'
            return mc('According to MO theory, is %s paramagnetic or diamagnetic?' % sp, a, [x for x in ['paramagnetic', 'diamagnetic'] if x != a] + ['it does not exist, so neither'], '%d valence electrons fill the MOs with %d unpaired.' % (ne, up))
        s2 = r.sample([x for x in DIA if not x[0].startswith('H') and not x[0].startswith('He')], 4); bos = [(x[0], mo(*x)[0]) for x in s2]
        if len({b for _, b in bos}) < 4: return None
        best = max(bos, key=lambda x: x[1])
        return mc('Which species has the strongest (shortest) bond?', best[0], [x[0] for x in bos if x != best], 'Highest bond order wins: ' + ', '.join('%s %g' % x for x in bos) + '.')
    B.add('g9_mo', n, 'Molecular orbital theory', mot, 50)

    def multi_c(r):
        mols = [('acetic acid, CH_{3}COOH', 'the carbonyl carbon', 'trigonal planar', 'sp^{2}'), ('acetic acid, CH_{3}COOH', 'the CH_{3} carbon', 'tetrahedral', 'sp^{3}'), ('acetic acid, CH_{3}COOH', 'the OH oxygen', 'bent', 'sp^{3}'),
                ('acetonitrile, CH_{3}CN', 'the nitrile carbon', 'linear', 'sp'), ('glycine, H_{2}NCH_{2}COOH', 'the nitrogen', 'trigonal pyramidal', 'sp^{3}'), ('formaldehyde, H_{2}CO', 'the carbon', 'trigonal planar', 'sp^{2}'),
                ('acetone, (CH_{3})_{2}CO', 'the central carbon', 'trigonal planar', 'sp^{2}'), ('methylamine, CH_{3}NH_{2}', 'the nitrogen', 'trigonal pyramidal', 'sp^{3}'), ('dimethyl ether, CH_{3}OCH_{3}', 'the oxygen', 'bent', 'sp^{3}'),
                ('propyne, CH_{3}C≡CH', 'the middle carbon', 'linear', 'sp'), ('ethene, C_{2}H_{4}', 'each carbon', 'trigonal planar', 'sp^{2}'), ('carbon dioxide', 'the carbon', 'linear', 'sp')]
        m, at, g, hh = r.choice(mols)
        if r.random() < .5: return mc('In %s, what is the geometry around %s?' % (m, at), g, [x for x in ['linear', 'trigonal planar', 'tetrahedral', 'bent', 'trigonal pyramidal'] if x != g], 'Count domains around that atom only (bonded atoms plus lone pairs).')
        return mc('In %s, what is the hybridization of %s?' % (m, at), hh, [x for x in ['sp', 'sp^{2}', 'sp^{3}', 'sp^{3}d'] if x != hh], 'Domains around that atom: 2 → sp, 3 → sp^{2}, 4 → sp^{3}.')
    B.add('g9_multi', n, 'Shapes in larger molecules', multi_c, 24, lv=2)

RANK = []
def _r():
    r = random.Random(91)
    for _ in range(10):
        sel = r.sample([('CH_{4}', 109.5), ('NH_{3}', 107), ('H_{2}O', 104.5), ('BF_{3}', 120), ('CO_{2}', 180), ('SF_{6}', 90)], 4)
        o = sorted(sel, key=lambda x: -x[1])
        RANK.append(rank('misc', 'Order these molecules from largest to smallest bond angle.', [x[0] for x in o], ', '.join('%s %g°' % x for x in o) + '.', r))
    pool = [x for x in DIA if not x[0].startswith(('H', 'He', 'Li', 'Be'))]
    for _ in range(14):
        s2 = r.sample(pool, 4); bos = [(x[0], mo(*x)[0]) for x in s2]
        if len({b for _, b in bos}) < 4: continue
        o = sorted(bos, key=lambda x: -x[1])
        RANK.append(rank('lat', 'Order from highest to lowest bond order (MO theory).', [x[0] for x in o], ', '.join('%s %g' % x for x in o) + '.', r))
_r()
