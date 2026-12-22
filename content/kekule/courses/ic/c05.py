import math, random, re
from common import md, fig, ex, table, txt, ln, svg, arrow, circ, rect, Plot, bars, mc, fill, multi, match, num_choices, rank, drill, COL
from icfig import latimer

CH = dict(n=5, short='Redox', title='Oxidation States, Potentials and Redox Diagrams', color='#f97316')

# ---------- data ----------
# Latimer diagrams: (element, medium, [(species, oxidation state), ...], [(E, n), ...])
LAT = {
 'manganese (acid)': ([('MnO_{4}^{−}', 7), ('MnO_{4}^{2−}', 6), ('MnO_{2}', 4), ('Mn^{3+}', 3), ('Mn^{2+}', 2), ('Mn', 0)],
                      [(0.56, 1), (2.27, 2), (0.95, 1), (1.54, 1), (-1.18, 2)]),
 'chlorine (acid)': ([('ClO_{4}^{−}', 7), ('ClO_{3}^{−}', 5), ('HClO_{2}', 3), ('HClO', 1), ('Cl_{2}', 0), ('Cl^{−}', -1)],
                     [(1.20, 2), (1.18, 2), (1.70, 2), (1.63, 1), (1.36, 1)]),
 'copper (acid)': ([('Cu^{2+}', 2), ('Cu^{+}', 1), ('Cu', 0)], [(0.153, 1), (0.521, 1)]),
 'iron (acid)': ([('Fe^{3+}', 3), ('Fe^{2+}', 2), ('Fe', 0)], [(0.77, 1), (-0.44, 2)]),
 'oxygen (acid)': ([('O_{2}', 0), ('H_{2}O_{2}', -1), ('H_{2}O', -2)], [(0.70, 2), (1.76, 2)]),
 'nitrogen (acid)': ([('NO_{3}^{−}', 5), ('HNO_{2}', 3), ('NO', 2), ('N_{2}O', 1), ('N_{2}', 0), ('NH_{4}^{+}', -3)],
                     [(0.94, 2), (1.00, 1), (1.59, 1), (1.77, 1), (0.27, 6)]),
 'chromium (acid)': ([('Cr_{2}O_{7}^{2−}', 6), ('Cr^{3+}', 3), ('Cr^{2+}', 2), ('Cr', 0)], [(1.33, 3), (-0.41, 1), (-0.91, 2)]),
 'thallium (acid)': ([('Tl^{3+}', 3), ('Tl^{+}', 1), ('Tl', 0)], [(1.25, 2), (-0.34, 1)]),
}

E0 = [('F_{2}/F^{−}', 2.87), ('Co^{3+}/Co^{2+}', 1.92), ('H_{2}O_{2}/H_{2}O', 1.78), ('MnO_{4}^{−}/Mn^{2+}', 1.51),
      ('Au^{3+}/Au', 1.50), ('Cl_{2}/Cl^{−}', 1.36), ('Cr_{2}O_{7}^{2−}/Cr^{3+}', 1.33), ('O_{2}/H_{2}O', 1.23),
      ('Br_{2}/Br^{−}', 1.09), ('NO_{3}^{−}/NO', 0.96), ('Ag^{+}/Ag', 0.80), ('Fe^{3+}/Fe^{2+}', 0.77),
      ('I_{2}/I^{−}', 0.54), ('Cu^{2+}/Cu', 0.34), ('Sn^{4+}/Sn^{2+}', 0.15), ('H^{+}/H_{2}', 0.00),
      ('Pb^{2+}/Pb', -0.13), ('Ni^{2+}/Ni', -0.26), ('Cd^{2+}/Cd', -0.40), ('Fe^{2+}/Fe', -0.44),
      ('Cr^{3+}/Cr', -0.74), ('Zn^{2+}/Zn', -0.76), ('H_{2}O/H_{2}', -0.83), ('Mn^{2+}/Mn', -1.18),
      ('Al^{3+}/Al', -1.66), ('Mg^{2+}/Mg', -2.37), ('Na^{+}/Na', -2.71), ('Ca^{2+}/Ca', -2.87), ('Li^{+}/Li', -3.04)]

# compound, element, oxidation state, explanation
OXN = [('KMnO_{4}', 'Mn', 7, 'K is +1 and each O is −2: 1 + x + 4(−2) = 0.'),
       ('K_{2}Cr_{2}O_{7}', 'Cr', 6, '2(+1) + 2x + 7(−2) = 0.'),
       ('H_{2}SO_{4}', 'S', 6, '2(+1) + x + 4(−2) = 0.'),
       ('Na_{2}S_{2}O_{3}', 'S', 2, '2(+1) + 2x + 3(−2) = 0, so x = +2 as an average; the two sulfurs are really +5 and −1.'),
       ('S_{4}O_{6}^{2−}', 'S', 2.5, '4x + 6(−2) = −2 gives the fractional average +2.5, typical of a chain with S–S bonds.'),
       ('Fe_{3}O_{4}', 'Fe', 2.67, '3x + 4(−2) = 0, an average of +8/3: the solid is really Fe^{II}Fe^{III}_{2}O_{4}.'),
       ('H_{2}O_{2}', 'O', -1, 'Peroxide: the O–O bond is shared evenly, so each oxygen is −1, not −2.'),
       ('OF_{2}', 'O', 2, 'Fluorine is always −1, and it is more electronegative than oxygen.'),
       ('NaH', 'H', -1, 'In a metal hydride hydrogen is the more electronegative partner.'),
       ('CaH_{2}', 'H', -1, 'Again an ionic hydride, so hydrogen is −1.'),
       ('KO_{2}', 'O', -0.5, 'Superoxide: the O_{2}^{−} ion gives an average of −½.'),
       ('ClO_{4}^{−}', 'Cl', 7, 'x + 4(−2) = −1.'), ('ClO_{3}^{−}', 'Cl', 5, 'x + 3(−2) = −1.'),
       ('NO_{3}^{−}', 'N', 5, 'x + 3(−2) = −1.'), ('NH_{4}^{+}', 'N', -3, 'x + 4(+1) = +1.'),
       ('N_{2}H_{4}', 'N', -2, '2x + 4(+1) = 0.'), ('CrO_{4}^{2−}', 'Cr', 6, 'x + 4(−2) = −2.'),
       ('VO_{2}^{+}', 'V', 5, 'x + 2(−2) = +1.'), ('VO^{2+}', 'V', 4, 'x + (−2) = +2.'),
       ('[Fe(CN)_{6}]^{3−}', 'Fe', 3, 'Each cyanide is −1: x + 6(−1) = −3.'),
       ('[Co(NH_{3})_{6}]^{3+}', 'Co', 3, 'Ammonia is neutral, so the metal carries the whole charge.'),
       ('[PtCl_{4}]^{2−}', 'Pt', 2, 'x + 4(−1) = −2.'), ('MnO_{2}', 'Mn', 4, 'x + 2(−2) = 0.'),
       ('Mn_{2}O_{7}', 'Mn', 7, '2x + 7(−2) = 0.'), ('XeO_{3}', 'Xe', 6, 'x + 3(−2) = 0.'),
       ('S_{2}O_{8}^{2−}', 'S', 6, 'Peroxodisulfate has one O–O bond: two oxygens are −1, so 2x + 6(−2) + 2(−1) = −2.'),
       ('Cu_{2}O', 'Cu', 1, '2x + (−2) = 0.'), ('Hg_{2}Cl_{2}', 'Hg', 1, 'The mercury(I) ion is the dimer Hg_{2}^{2+}.'),
       ('Fe(CO)_{5}', 'Fe', 0, 'Carbon monoxide is a neutral ligand, so the metal is in oxidation state zero.')]

def comb(es):
    """combine consecutive Latimer steps: E = Σ n_i E_i / Σ n_i"""
    tot = sum(e * n for e, n in es); nn = sum(n for e, n in es)
    return tot / nn, nn

def frost(el):
    sp, es = LAT[el]
    pts = []
    base = sp[-1]
    # build nE values from the lowest species upward
    vals = {sp[-1][0]: (sp[-1][1], 0.0)}
    acc = 0.0
    for i in range(len(es) - 1, -1, -1):
        e, nn = es[i]
        acc = acc + e * nn
        vals[sp[i][0]] = (sp[i][1], acc)
    return [(v[0], v[1]) for k, v in vals.items()], vals

# ---------- figures ----------
def fig_latimer():
    sp, es = LAT['manganese (acid)']
    s = txt(20, 22, 'Latimer diagram for manganese in acid', 'ti', 'start')
    x0, w = 46, 102
    for i, (f, ox) in enumerate(sp):
        cx = x0 + i * w
        s += txt(cx, 96, f, 'at') + txt(cx, 114, '+%d' % ox if ox else '0', 'sm')
        if i < len(es):
            s += ln(cx + 28, 88, cx + w - 28, 88, 'b2', ' style="stroke:#f97316"') + arrow(cx + w - 36, 88, cx + w - 28, 88, 'b2', '#f97316', 5)
            s += txt(cx + w / 2, 78, '%+.2f' % es[i][0], 'sm')
    s += txt(330, 152, 'Each arrow carries the standard potential for that one step in acid. To combine steps,', 'sm')
    s += txt(330, 170, 'weight by electrons: E° = Σn_{i}E_{i}/Σn_{i}, never a plain average.', 'sm')
    s += txt(330, 198, 'A species disproportionates when the potential on its right exceeds the one on its left:', 'sm')
    s += txt(330, 216, 'MnO_{4}^{2−} (2.27 to the right, 0.56 to the left) does exactly that in acid.', 'sm')
    return svg(660, 228, 'Latimer diagram for manganese', s)

def fig_frost():
    pts, vals = frost('manganese (acid)')
    p = Plot(80, 46, 500, 180, (-0.5, 7.5), (-3, 6))
    s = p.axes('oxidation state', 'nE° (volt-equivalents)', (0, 1, 2, 3, 4, 5, 6, 7), (-2, 0, 2, 4, 6))
    order = sorted(pts)
    s += p.poly(order, '#f97316', 2.4)
    names = {v[0]: k for k, v in vals.items()}
    for ox, y in order:
        dx, dy = (0, -12) if ox in (0, 3, 6) else (34, 6)
        if ox == 2: dx, dy = -36, 4
        s += p.dot(ox, y, '#fbbf24', 5) + p.label(ox, y, names[ox], 'sm', dx=dx, dy=dy)
    s += txt(330, 282, 'The steepness of the line joining two points is their standard potential. A species on a', 'sm')
    s += txt(330, 300, 'convex bulge (MnO_{4}^{2−}, Mn^{3+}) lies above the line between its neighbours and', 'sm')
    s += txt(330, 318, 'disproportionates; one in a valley (Mn^{2+}) is the stable form.', 'sm')
    return svg(660, 330, 'Frost diagram for manganese in acid', s)

def fig_water():
    p = Plot(80, 46, 500, 180, (0, 14), (-1.1, 1.5))
    s = p.axes('pH', 'E (V)', (0, 2, 4, 6, 8, 10, 12, 14), (-1.0, -0.5, 0, 0.5, 1.0, 1.5), '%g')
    s += p.poly([(0, 1.23), (14, 1.23 - 0.059 * 14)], '#38bdf8', 2.4, '6 4')
    s += p.poly([(0, 0), (14, -0.059 * 14)], '#f43f5e', 2.4, '6 4')
    s += p.label(3.4, 1.17, 'O_{2}/H_{2}O: water is oxidized above this line', 'sm', dx=56, dy=-8)
    s += p.label(2.0, -0.8, 'H^{+}/H_{2}: water is reduced below this line', 'sm', dx=92, dy=0)
    for lab, ph, e, dx, dy in [('MnO_{4}^{−}', 1.0, 1.51, 36, 4), ('Ce^{4+}', 1.0, 1.72, 30, 4), ('Fe^{3+}', 1.0, 0.77, 32, 4),
                               ('Cu^{2+}', 1.0, 0.34, 32, 4), ('Zn^{2+}', 1.0, -0.76, 32, 4), ('Na^{+}', 1.0, -2.0, 0, 0)]:
        if e < -1.05: continue
        s += p.dot(ph, e, '#fbbf24', 4.5) + p.label(ph, e, lab, 'sm', dx=dx, dy=dy)
    s += txt(330, 284, 'The band between the two lines is the window in which a species can survive in water.', 'sm')
    s += txt(330, 302, 'Permanganate and Ce^{4+} lie above it and are only kinetically stable; sodium and zinc lie', 'sm')
    s += txt(330, 320, 'below it, so they reduce water, zinc only slowly because of its oxide film.', 'sm')
    return svg(660, 332, 'The stability window of water', s)

def fig_ellingham():
    p = Plot(80, 46, 500, 190, (0, 2000), (-1200, 0))
    s = p.axes('temperature (°C)', 'ΔG° per mole of O_{2} (kJ)', (0, 500, 1000, 1500, 2000), (-1200, -900, -600, -300, 0), '%g')
    lines = [('2MgO', -1140, 0.40, '#38bdf8', 900), ('⅔Al_{2}O_{3}', -1050, 0.34, '#a78bfa', 1850),
             ('SiO_{2}', -870, 0.30, '#34d399', 1250), ('2FeO', -520, 0.21, '#fbbf24', 1850),
             ('2CO', -220, -0.18, '#f43f5e', 1600)]
    for lab, y0, sl, col, tl in lines:
        pts = [(t, y0 + sl * t) for t in (0, 2000)]
        pts = [(t, max(v, -1200)) for t, v in pts]
        s += p.poly(pts, col, 2.2)
        s += p.label(tl, y0 + sl * tl, lab, 'sm', dy=-10)
    s += txt(330, 282, 'Each line is ΔG° per mole of O_{2} for 2M + O_{2} → 2MO. Carbon is the odd one out: its', 'sm')
    s += txt(330, 300, 'line falls, because 2C + O_{2} → 2CO makes more gas. Above a crossing point carbon', 'sm')
    s += txt(330, 318, 'reduces the oxide, which is why iron is smelted with coke and aluminium is electrolysed.', 'sm')
    return svg(660, 330, 'Ellingham diagram', s)

def fig_ladder():
    s = txt(20, 22, 'A potential ladder: anything higher oxidizes anything lower', 'ti', 'start')
    items = [('F_{2}/F^{−}', 2.87), ('MnO_{4}^{−}/Mn^{2+}', 1.51), ('Cl_{2}/Cl^{−}', 1.36), ('O_{2}/H_{2}O', 1.23),
             ('Fe^{3+}/Fe^{2+}', 0.77), ('I_{2}/I^{−}', 0.54), ('Cu^{2+}/Cu', 0.34), ('H^{+}/H_{2}', 0.00),
             ('Zn^{2+}/Zn', -0.76), ('Al^{3+}/Al', -1.66), ('Li^{+}/Li', -3.04)]
    y0, y1 = 56, 268
    s += ln(330, y0 - 6, 330, y1 + 6, 'b2', ' style="stroke:#64748b"')
    for i, (lab, e) in enumerate(items):
        y = y0 + i * (y1 - y0) / (len(items) - 1)
        s += ln(300, y, 360, y, 'b2', ' style="stroke:#f97316"')
        s += txt(292, y + 4, lab, 'sm', 'end') + txt(368, y + 4, '%+.2f V' % e, 'sm', 'start')
    s += arrow(140, y1, 140, y0, 'b2', '#38bdf8', 7) + txt(140, y0 - 16, 'stronger oxidizing agent', 'sm')
    s += arrow(520, y0, 520, y1, 'b2', '#34d399', 7) + txt(520, y1 + 20, 'stronger reducing agent', 'sm')
    s += txt(330, 306, 'E°_{cell} = E°(cathode) − E°(anode); a positive value means the reaction is spontaneous.', 'sm')
    s += txt(330, 324, 'The rungs are evenly spaced here for legibility; the volts beside them are the real scale.', 'sm')
    return svg(660, 336, 'Standard reduction potentials', s)

def lesson():
    return md('''
Redox chemistry is where the periodic trends of Chapter 0 meet thermodynamics. An inorganic course needs it in three forms: **bookkeeping** (oxidation states and balanced equations), **numbers** (standard potentials and the Nernst equation) and **pictures** (Latimer, Frost and Ellingham diagrams), which compress a whole element's redox behaviour into something you can read at a glance.

## 1. Oxidation states

The oxidation state is the charge an atom *would* carry if every bond were fully ionic, with each shared pair given to the more electronegative atom. It is not a real charge, and unlike formal charge it deliberately exaggerates.

The rules, in order of priority: free elements are 0; the sum equals the overall charge; group 1 is +1 and group 2 is +2; fluorine is always −1; hydrogen is +1 except in metal hydrides, where it is −1; oxygen is −2 except in peroxides (−1), superoxides (−½) and compounds with fluorine (positive).

Fractional values are perfectly legitimate and simply mean the atoms are inequivalent or that the electrons are delocalized: Fe<sub>3</sub>O<sub>4</sub> averages +8/3 because it is really Fe<sup>II</sup>Fe<sup>III</sup><sub>2</sub>O<sub>4</sub>, and S<sub>4</sub>O<sub>6</sub><sup>2−</sup> averages +2.5 along a chain.

**Balancing** in aqueous solution uses half reactions: balance the element, then oxygen with H<sub>2</sub>O, then hydrogen with H<sup>+</sup>, then charge with electrons. In base, add OH<sup>−</sup> to both sides to neutralize the H<sup>+</sup> at the end.

## 2. Standard potentials

A half reaction's **standard reduction potential** E° is measured against the standard hydrogen electrode at 1 M, 1 bar, 298 K. The cell potential is

E°<sub>cell</sub> = E°(cathode) − E°(anode)

and it relates to free energy by ΔG° = −nFE°, with F = 96,485 C/mol. A positive E°<sub>cell</sub> means a spontaneous reaction. Note that E° is an **intensive** quantity: multiplying a half reaction by two does not change it, while ΔG° doubles. That is exactly why combining Latimer steps needs an electron-weighted average.
''') + fig(fig_ladder(), 'Any couple oxidizes the reduced form of any couple below it. Fluorine oxidizes everything; lithium reduces everything.') + md('''
Away from standard conditions, the **Nernst equation** applies:

E = E° − (RT/nF) ln Q = E° − (0.0592/n) log Q  at 298 K

Two consequences matter constantly. First, any couple that consumes H<sup>+</sup> becomes a weaker oxidant as the pH rises: MnO<sub>4</sub><sup>−</sup> + 8H<sup>+</sup> + 5e<sup>−</sup> → Mn<sup>2+</sup> + 4H<sub>2</sub>O shifts by 0.0592 × 8/5 ≈ 0.095 V per pH unit. Second, complexation or precipitation of one form changes the potential dramatically: E°(Ag<sup>+</sup>/Ag) = +0.80 V, but E°(AgCl/Ag) = +0.22 V, because chloride removes the Ag<sup>+</sup>.

## 3. Stability in water

Water itself can be oxidized (to O<sub>2</sub>, E° = 1.23 V at pH 0) and reduced (to H<sub>2</sub>, E° = 0.00 V at pH 0), and both potentials fall by 0.0592 V per pH unit. The band between the two lines is the **stability window**.
''') + fig(fig_water(), 'A simplified Pourbaix picture. Outside the band a species is thermodynamically unstable toward water.') + md('''
Thermodynamics is not the whole story: permanganate sits well above the upper line and should oxidize water, but the reaction is kinetically slow, so solutions of KMnO<sub>4</sub> keep for months. Aluminium sits far below the lower line, yet aluminium saucepans survive because a 4 nm oxide film passivates the metal. **Overpotential**, the extra voltage a reaction needs beyond E°, is the reason electrolysis of brine gives Cl<sub>2</sub> rather than the thermodynamically preferred O<sub>2</sub>.

## 4. Latimer diagrams

A Latimer diagram lines up an element's species in order of oxidation state with the standard potential over each arrow.
''') + fig(fig_latimer(), 'Manganese in acid, from +7 to 0.') + md('''
Two operations do most of the work:

- **Combine adjacent steps** with E° = Σn<sub>i</sub>E<sub>i</sub>/Σn<sub>i</sub>. For MnO<sub>4</sub><sup>−</sup> → Mn<sup>2+</sup> (5 electrons in total): [1(0.56) + 2(2.27) + 1(0.95) + 1(1.54)]/5 = 1.51 V, the familiar value.
- **Spot disproportionation**: a species is unstable with respect to disproportionation when **the potential to its right is larger than the potential to its left**, because then it is a better oxidant than it is a reductant toward itself. Cu<sup>+</sup> (0.52 right, 0.15 left) disproportionates to Cu<sup>2+</sup> and Cu; MnO<sub>4</sub><sup>2−</sup> does the same in acid.

The reverse condition gives **comproportionation**: Ag<sup>2+</sup> and Ag give Ag<sup>+</sup>, and in general an element with a stable middle oxidation state will form it from both ends.

## 5. Frost diagrams

A **Frost diagram** plots nE° (the "volt-equivalent", proportional to ΔG°) against oxidation state, taking the element itself as zero. It turns the Latimer numbers into a landscape.
''') + fig(fig_frost(), 'Manganese again, now as free energies. The lowest point is the thermodynamically stable state.') + md('''
How to read one:

- The **slope** of the line joining any two points is the standard potential of that couple. Steeper up to the right means a stronger oxidizing agent.
- The **lowest point** is the most stable oxidation state (Mn<sup>2+</sup> for manganese in acid, Fe<sup>2+</sup> for iron).
- A point **above** the line joining its neighbours (a convex bulge) disproportionates.
- A point **below** that line (a concave dip) is formed by comproportionation.
- A steep drop from a high oxidation state marks a powerful oxidant: the plunge from MnO<sub>4</sub><sup>−</sup> is why permanganate oxidizes almost anything.

## 6. Extraction: Ellingham diagrams

Getting a metal out of its ore is a redox problem with a budget. An **Ellingham diagram** plots ΔG° per mole of O<sub>2</sub> against temperature for metal oxidation reactions. Each line slopes upward because gaseous O<sub>2</sub> is consumed and entropy falls, with a kink at each phase change.
''') + fig(fig_ellingham(), 'Carbon is unique: its line slopes down, so it eventually undercuts everything.') + md('''
A metal oxide can be reduced by any element whose line lies **below** it at that temperature. Carbon's line falls with temperature because 2C + O<sub>2</sub> → 2CO produces more gas than it consumes, so above about 700 °C carbon reduces iron oxide: that is the blast furnace. Aluminium and magnesium lines lie too low for carbon to reach at any workable temperature, so those metals are won by electrolysis (the Hall–Héroult process) instead. The same diagram explains the thermite reaction: aluminium's line lies below iron's, so Al reduces Fe<sub>2</sub>O<sub>3</sub> with a great deal of heat to spare.
''') + ex('Use a Latimer diagram', 'From the chlorine diagram ClO_{3}^{−} →(1.18) HClO_{2} →(1.70) HClO, each step 2 electrons, find E° for ClO_{3}^{−} → HClO, and say whether HClO_{2} disproportionates.',
    'Combining: E° = [2(1.18) + 2(1.70)]/4 = (2.36 + 3.40)/4 = **1.44 V**. For HClO_{2} the potential on its right (1.70 V, toward HClO) is larger than the one on its left (1.18 V, toward ClO_{3}^{−}), so HClO_{2} **does disproportionate**, which is why chlorous acid cannot be isolated as a pure substance.') + ex('Apply the Nernst equation', 'What is E for the couple Fe^{3+}/Fe^{2+} when [Fe^{3+}] = 0.0010 M and [Fe^{2+}] = 0.10 M?',
    'E = E° − (0.0592/1)log([Fe^{2+}]/[Fe^{3+}]) = 0.77 − 0.0592 log(0.10/0.0010) = 0.77 − 0.0592(2) = **0.65 V**. Diluting the oxidized form makes the couple a weaker oxidant, exactly as Le Chatelier would suggest.') + md('''
## 7. Common mistakes

- Averaging Latimer potentials without weighting by electrons.
- Multiplying E° when you multiply a half reaction. E° is intensive; ΔG° is not.
- Reading disproportionation backwards. The condition is **right > left**.
- Forgetting that potentials in base are different numbers, not the acid values with a sign change.
- Treating a thermodynamically unstable species as impossible. Permanganate, Ce<sup>4+</sup> and even H<sub>2</sub>O<sub>2</sub> survive on kinetics.
- Assigning oxidation state −2 to every oxygen, including in peroxides and OF<sub>2</sub>.

## 8. Check yourself

- Find the oxidation state of sulfur in S<sub>2</sub>O<sub>3</sub><sup>2−</sup>, S<sub>4</sub>O<sub>6</sub><sup>2−</sup> and S<sub>2</sub>O<sub>8</sub><sup>2−</sup>.
- Combine the iron Latimer steps to get E° for Fe<sup>3+</sup> → Fe.
- Does Tl<sup>+</sup> disproportionate in acid, given Tl<sup>3+</sup> →(1.25) Tl<sup>+</sup> →(−0.34) Tl?
- Why does chlorine, not oxygen, come off the anode when brine is electrolysed?
- Why is magnesium made by electrolysis rather than by carbon reduction?

## Summary

Oxidation states are deliberate bookkeeping, and fractional values simply flag inequivalent atoms. Standard potentials combine as E°<sub>cell</sub> = E°(cathode) − E°(anode), relate to free energy through ΔG° = −nFE°, and shift with concentration and pH through the Nernst equation. Water's own oxidation and reduction set a stability window that kinetics often lets species break. A Latimer diagram carries one potential per step, combines by an electron-weighted average and shows disproportionation when the right-hand potential exceeds the left. A Frost diagram turns the same information into free energies, where slopes are potentials, valleys are stable and bulges disproportionate. An Ellingham diagram extends the argument to metal extraction, and carbon's downward-sloping line is why iron is smelted and aluminium is electrolysed.
''')

CARDS = [('Oxidation state', 'The charge if every bond were ionic: electrons go to the more electronegative atom.'),
         ('Oxygen exceptions', 'Peroxide −1, superoxide −½, OF_{2} +2.'),
         ('Hydrogen exception', '−1 in metal hydrides (NaH, CaH_{2}).'),
         ('Fractional oxidation state', 'Flags inequivalent atoms: Fe_{3}O_{4} = +8/3, S_{4}O_{6}^{2−} = +2.5.'),
         ('Balancing in acid', 'Balance the element, O with H_{2}O, H with H^{+}, charge with electrons.'),
         ('Balancing in base', 'Balance as in acid, then add OH^{−} to both sides to cancel the H^{+}.'),
         ('E°_{cell}', 'E°(cathode) − E°(anode); positive means spontaneous.'),
         ('ΔG° and E°', 'ΔG° = −nFE°, F = 96,485 C/mol.'),
         ('E° is intensive', 'Doubling a half reaction leaves E° unchanged but doubles ΔG°.'),
         ('Nernst equation', 'E = E° − (0.0592/n)log Q at 298 K.'),
         ('pH dependence', 'A couple consuming 8 H^{+} per 5 e^{−} shifts about 0.095 V per pH unit.'),
         ('Complexation shifts E°', 'Ag^{+}/Ag +0.80 V but AgCl/Ag +0.22 V.'),
         ('Water stability window', 'Upper line 1.23 − 0.0592pH; lower line 0.00 − 0.0592pH.'),
         ('Overpotential', 'Extra voltage beyond E°; it is why brine electrolysis gives Cl_{2}, not O_{2}.'),
         ('Latimer diagram', 'Species in order of oxidation state with E° over each arrow.'),
         ('Combining Latimer steps', 'E° = Σn_{i}E_{i}/Σn_{i}, weighted by electrons.'),
         ('Disproportionation test', 'Unstable when the potential to the right exceeds the one to the left.'),
         ('Cu^{+}', 'Disproportionates in water: 0.52 right against 0.15 left.'),
         ('Comproportionation', 'The reverse case: two states converge on a stable middle one.'),
         ('Frost diagram', 'nE° (volt-equivalents) against oxidation state; the slope between points is E°.'),
         ('Reading a Frost diagram', 'Lowest point is most stable; a convex bulge disproportionates; a dip comproportionates.'),
         ('Ellingham diagram', 'ΔG° per mole of O_{2} against T; lower line reduces the oxide above it.'),
         ('Why carbon is special', '2C + O_{2} → 2CO makes more gas, so its line slopes downward.'),
         ('Hall–Héroult', 'Aluminium is electrolysed from alumina in molten cryolite; carbon cannot reduce it.'),
         ('Thermite', 'Al reduces Fe_{2}O_{3} because the aluminium line lies below the iron line.')]

CONCEPT = [
    ('Why must Latimer potentials be combined with an electron-weighted average?',
     'Potentials are intensive; the extensive quantity that adds is ΔG° = −nFE°',
     ['Because the steps happen at different rates', 'Because electrons are consumed in each step',
      'Because the pH changes along the diagram'],
     'Adding ΔG° values and converting back gives E° = Σn_{i}E_{i}/Σn_{i}. A plain average is right only when every step has the same n.'),
    ('When does a species disproportionate, according to its Latimer diagram?',
     'When the potential on its right is larger than the potential on its left',
     ['When both potentials are positive', 'When the potential on its left is larger',
      'When the oxidation state is odd'],
     'That condition makes the species a better oxidant toward itself than a reductant, so it converts into its neighbours. Cu^{+}: 0.52 right against 0.15 left.'),
    ('On a Frost diagram, what does the slope of the line joining two points represent?',
     'The standard potential of the couple linking those two oxidation states',
     ['The equilibrium constant of the reaction', 'The rate of the reaction',
      'The number of electrons transferred'],
     'The y-axis is nE°, so the change in nE° divided by the change in oxidation state is E° itself. Steep downhill to the left means a powerful oxidant.'),
    ('Why do solutions of KMnO_{4} survive, even though permanganate should oxidize water?',
     'The oxidation of water is kinetically slow, so the instability is never realized',
     ['Permanganate is below the oxygen line and so is stable', 'Water is not oxidizable at pH 7',
      'The reaction is endothermic'],
     'E°(MnO_{4}^{−}/Mn^{2+}) = 1.51 V sits above the O_{2}/H_{2}O line at 1.23 V, so the reaction is favourable but slow. Light and MnO_{2} both catalyse it, which is why solutions are kept dark and filtered.'),
    ('Why is E°(AgCl/Ag) = +0.22 V much lower than E°(Ag^{+}/Ag) = +0.80 V?',
     'Chloride removes free Ag^{+}, so the silver is much harder to reduce',
     ['Chloride is itself reduced in the half reaction', 'Solid AgCl has a lower activity than silver metal',
      'The chloride ion is oxidized to chlorine'],
     'Anything that stabilizes the oxidized form lowers the potential. The shift gives K_{sp} directly: the 0.58 V difference corresponds to K_{sp} ≈ 1.8 × 10^{−10}.'),
    ('Why can carbon reduce iron oxide but not magnesium oxide?',
     'The carbon line falls with temperature but never gets below the magnesium line at a workable temperature',
     ['Magnesium oxide is covalent', 'Carbon reacts with magnesium to form a carbide instead',
      'Magnesium oxide melts before it can be reduced'],
     'An element reduces any oxide whose Ellingham line lies above its own. Carbon crosses iron near 700 °C, but MgO sits about 500 kJ lower, so magnesium is electrolysed.'),
    ('What is the oxidation state of oxygen in KO_{2}?', '−½',
     ['−2', '−1', '0'],
     'Potassium superoxide contains the O_{2}^{−} ion, so the charge is shared between two oxygens. Peroxides give −1 and ordinary oxides −2.'),
    ('How does raising the pH affect the oxidizing power of MnO_{4}^{−}?',
     'It falls, because the half reaction consumes H^{+}',
     ['It rises, because OH^{−} stabilizes Mn^{2+}', 'It is unaffected, because E° is a constant',
      'It falls only above pH 12'],
     'MnO_{4}^{−} + 8H^{+} + 5e^{−} → Mn^{2+} + 4H_{2}O loses about 0.095 V per pH unit. In base permanganate stops at MnO_{2} rather than going to Mn^{2+}.'),
    ('What does overpotential explain in the electrolysis of brine?',
     'Chlorine is produced instead of the thermodynamically easier oxygen',
     ['Sodium metal appears at the cathode', 'The cell voltage is lower than E°_{cell}',
      'The solution becomes acidic'],
     'O_{2} evolution at the anode has a large overpotential on most electrodes, so Cl_{2} (E° 1.36 V) comes off instead of O_{2} (1.23 V). The whole chlor-alkali industry depends on it.'),
    ('In Fe_{3}O_{4}, what does the average oxidation state of +8/3 mean?',
     'The solid contains one Fe^{2+} for every two Fe^{3+}',
     ['Every iron atom carries a fractional charge', 'The formula is wrong',
      'The oxygen is partly peroxide'],
     'Magnetite is an inverse spinel, Fe^{III}[Fe^{II}Fe^{III}]O_{4}. The average is a bookkeeping artefact of mixed valence, not a real fractional charge.'),
    ('Why does E° not change when a half reaction is multiplied by two?',
     'E° is an intensive property: both ΔG° and n double, and their ratio is unchanged',
     ['Because the electrons cancel', 'Because the concentration is fixed at 1 M',
      'It does change: E° doubles as well'],
     'ΔG° = −nFE°. Doubling the equation doubles ΔG° and n, so E° is the same. This is the single most common slip in redox problems.'),
    ('Which statement about a Frost diagram is correct?',
     'A species lying above the line joining its neighbours disproportionates',
     ['A species lying below that line disproportionates', 'The highest point is the most stable species',
      'The x-axis is the number of electrons transferred'],
     'Above the line means a higher free energy than the mixture of its neighbours, so converting into them releases energy. The lowest point is the stable state.'),
]

def bank(B, n):
    def g_oxn(r):
        f, el, ox, e = r.choice(OXN)
        val = ('%+g' % ox) if ox == int(ox) else ('%+g' % ox)
        return fill('What is the oxidation state of %s in %s?' % (el, f), [val, ox, '%g' % ox],
                    '%s so the oxidation state is %s.' % (e, val), u='a signed number', tol=1e-6)
    t = B.add('ic5_oxnum', n, 'Oxidation states', g_oxn, 29); t['rush'] = True

    def g_lat(r):
        el = r.choice([k for k in LAT if len(LAT[k][1]) >= 2])
        sp, es = LAT[el]
        i = r.randrange(0, len(es) - 1)
        j = r.randint(i + 1, min(i + 3, len(es) - 1))
        E, nn = comb(es[i:j + 1])
        chain = ' → '.join('%s' % s[0] for s in sp[i:j + 2])
        steps = ', '.join('%+.2f (%d e^{−})' % (e, k) for e, k in es[i:j + 1])
        return fill('In the Latimer diagram for %s the steps %s have potentials %s. What is E° for %s → %s?'
                    % (el, chain, steps, sp[i][0], sp[j + 1][0]), [round(E, 2)],
                    'Weight by electrons: E° = (%s)/%d = **%+.2f V** over %d electrons.'
                    % (' + '.join('%d×%+.2f' % (k, e) for e, k in es[i:j + 1]), nn, E, nn), u='V', tol=0.02)
    B.add('ic5_latimer', n, 'Combining Latimer steps', g_lat, 26, lv=2)

    def g_disp(r):
        el = r.choice([k for k in LAT if len(LAT[k][1]) >= 2])
        sp, es = LAT[el]
        i = r.randrange(1, len(es))
        leftE, rightE = es[i - 1][0], es[i][0]
        disp = rightE > leftE
        return mc('In %s, is %s stable with respect to disproportionation? The potential on its left is %+.2f V and on its right %+.2f V.'
                  % (el, sp[i][0], leftE, rightE),
                  'no, it disproportionates' if disp else 'yes, it is stable',
                  ['yes, it is stable' if disp else 'no, it disproportionates',
                   'only at high pH', 'the diagram does not say'],
                  'The right-hand potential (%+.2f) is %s the left-hand one (%+.2f), so %s %s.'
                  % (rightE, 'greater than' if disp else 'less than', leftE, sp[i][0],
                     'disproportionates into its neighbours' if disp else 'is stable (its neighbours comproportionate to it instead)'))
    B.add('ic5_disp', n, 'Disproportionation from a Latimer diagram', g_disp, 24)

    def g_cell(r):
        a, b = r.sample(E0, 2)
        if abs(a[1] - b[1]) < 0.05: return None
        cat, an = (a, b) if a[1] > b[1] else (b, a)
        E = cat[1] - an[1]
        return fill('A cell is built from %s (E° = %+.2f V) and %s (E° = %+.2f V). What is E°_{cell} for the spontaneous direction, in volts?'
                    % (a[0], a[1], b[0], b[1]), [round(E, 2)],
                    'The couple with the higher potential is reduced: %s is the cathode and %s the anode. E°_{cell} = %+.2f − (%+.2f) = **%+.2f V**.'
                    % (cat[0], an[0], cat[1], an[1], E), u='V', tol=0.02)
    t = B.add('ic5_cell', n, 'Cell potentials', g_cell, 26); t['rush'] = True

    def g_agent(r):
        a, b = r.sample(E0, 2)
        if abs(a[1] - b[1]) < 0.1: return None
        strong = a if a[1] > b[1] else b
        weak = b if strong == a else a
        if r.random() < .5:
            return mc('Which is the stronger oxidizing agent, the oxidized form of %s or of %s?' % (a[0], b[0]),
                      strong[0].split('/')[0], [weak[0].split('/')[0], 'they are equal', 'neither is an oxidizing agent'],
                      'E° %+.2f V against %+.2f V. The higher the reduction potential, the stronger the oxidant.' % (strong[1], weak[1]))
        return mc('Which is the stronger reducing agent, the reduced form of %s or of %s?' % (a[0], b[0]),
                  weak[0].split('/')[1], [strong[0].split('/')[1], 'they are equal', 'neither is a reducing agent'],
                  'E° %+.2f V against %+.2f V. The lower the reduction potential, the more readily the reduced form gives up electrons.' % (weak[1], strong[1]))
    B.add('ic5_agent', n, 'Oxidizing and reducing strength', g_agent, 26)

    def g_nernst(r):
        couple, E, nn = r.choice([('Fe^{3+}/Fe^{2+}', 0.77, 1), ('Cu^{2+}/Cu', 0.34, 2), ('Zn^{2+}/Zn', -0.76, 2),
                                  ('Ag^{+}/Ag', 0.80, 1), ('Ni^{2+}/Ni', -0.26, 2), ('Sn^{4+}/Sn^{2+}', 0.15, 2)])
        q = r.choice([0.001, 0.01, 0.1, 10, 100, 1000])
        Ev = E - (0.0592 / nn) * math.log10(q)
        return fill('For %s (E° = %+.2f V, n = %d), what is E when the reaction quotient Q = %g?' % (couple, E, nn, q),
                    [round(Ev, 3)],
                    'E = E° − (0.0592/n)log Q = %+.2f − (0.0592/%d)(%+.0f) = **%+.3f V**.'
                    % (E, nn, math.log10(q), Ev), u='V', tol=0.01)
    B.add('ic5_nernst', n, 'The Nernst equation', g_nernst, 22, lv=2)

    def g_dg(r):
        E = round(r.uniform(-2.5, 2.5), 2)
        nn = r.choice([1, 2, 3, 4, 5, 6])
        dG = -nn * 96485 * E / 1000
        return fill('A redox reaction has E°_{cell} = %+.2f V and transfers %d electrons. What is ΔG°, in kJ/mol?' % (E, nn),
                    [round(dG, 1)],
                    'ΔG° = −nFE° = −(%d)(96,485 C/mol)(%+.2f V) = **%+.1f kJ/mol**. %s'
                    % (nn, E, dG, 'Negative, so the reaction is spontaneous.' if dG < 0 else 'Positive, so it is not spontaneous as written.'),
                    u='kJ/mol', tol=max(1.5, abs(dG) * 0.01))
    B.add('ic5_dg', n, 'Free energy from a cell potential', g_dg, 20)

    HALF = [('MnO_{4}^{−} → Mn^{2+} in acid', 'MnO_{4}^{−} + 8H^{+} + 5e^{−} → Mn^{2+} + 4H_{2}O', 5),
            ('Cr_{2}O_{7}^{2−} → Cr^{3+} in acid', 'Cr_{2}O_{7}^{2−} + 14H^{+} + 6e^{−} → 2Cr^{3+} + 7H_{2}O', 6),
            ('NO_{3}^{−} → NO in acid', 'NO_{3}^{−} + 4H^{+} + 3e^{−} → NO + 2H_{2}O', 3),
            ('ClO_{3}^{−} → Cl^{−} in acid', 'ClO_{3}^{−} + 6H^{+} + 6e^{−} → Cl^{−} + 3H_{2}O', 6),
            ('MnO_{4}^{−} → MnO_{2} in base', 'MnO_{4}^{−} + 2H_{2}O + 3e^{−} → MnO_{2} + 4OH^{−}', 3),
            ('SO_{4}^{2−} → SO_{2} in acid', 'SO_{4}^{2−} + 4H^{+} + 2e^{−} → SO_{2} + 2H_{2}O', 2),
            ('H_{2}O_{2} → H_{2}O in acid', 'H_{2}O_{2} + 2H^{+} + 2e^{−} → 2H_{2}O', 2),
            ('O_{2} → H_{2}O in acid', 'O_{2} + 4H^{+} + 4e^{−} → 2H_{2}O', 4),
            ('ClO^{−} → Cl^{−} in base', 'ClO^{−} + H_{2}O + 2e^{−} → Cl^{−} + 2OH^{−}', 2),
            ('S_{2}O_{8}^{2−} → SO_{4}^{2−}', 'S_{2}O_{8}^{2−} + 2e^{−} → 2SO_{4}^{2−}', 2),
            ('VO_{2}^{+} → VO^{2+} in acid', 'VO_{2}^{+} + 2H^{+} + e^{−} → VO^{2+} + H_{2}O', 1),
            ('I_{2} → I^{−}', 'I_{2} + 2e^{−} → 2I^{−}', 2)]
    def g_half(r):
        nm, eq, ne = r.choice(HALF)
        if r.random() < .5:
            w = [x[1] for x in HALF if x[1] != eq]; r.shuffle(w)
            return mc('Which is the correctly balanced half reaction for %s?' % nm, eq, w[:3],
                      'Balance the element first, then oxygen with water, then hydrogen with H^{+} (adding OH^{−} to both sides for a basic solution), and finally the charge with %d electrons.' % ne)
        return fill('How many electrons are transferred in the balanced half reaction for %s?' % nm, [ne],
                    'The balanced equation is %s, so %d electron%s.' % (eq, ne, '' if ne == 1 else 's'), u='electrons', tol=1e-9)
    B.add('ic5_half', n, 'Balancing half reactions', g_half, 24)

    def g_water(r):
        couple, E = r.choice(E0)
        if -0.05 < E < 0.05: return None
        if E > 1.23: right, e = 'it can oxidize water to O_{2}', 'E° = %+.2f V lies above the O_{2}/H_{2}O line at 1.23 V, so water is thermodynamically unstable toward it (though the reaction is often slow).' % E
        elif E < 0.0: right, e = 'its reduced form can reduce water to H_{2}', 'E° = %+.2f V lies below the H^{+}/H_{2} line at 0.00 V, so the reduced form should liberate hydrogen from acid.' % E
        else: right, e = 'it sits inside the stability window of water', 'E° = %+.2f V is between 0.00 and 1.23 V, so neither water oxidation nor water reduction is favourable at pH 0.' % E
        pool = ['it can oxidize water to O_{2}', 'its reduced form can reduce water to H_{2}', 'it sits inside the stability window of water', 'it cannot exist in aqueous solution at all']
        return mc('The couple %s has E° = %+.2f V at pH 0. What does that imply about water?' % (couple, E), right,
                  [x for x in pool if x != right][:3], e)
    B.add('ic5_water', n, 'Stability in water', g_water, 22)

    ELL = [('iron', 'carbon', True, 'The carbon line drops below the iron line near 700 °C, which is what a blast furnace exploits.'),
           ('zinc', 'carbon', True, 'ZnO is reduced by coke above about 950 °C, above the boiling point of zinc, so the metal comes off as vapour.'),
           ('magnesium', 'carbon', False, 'The MgO line lies far below the carbon line at any workable temperature, so magnesium is made by electrolysis.'),
           ('aluminium', 'carbon', False, 'Alumina cannot be reduced by carbon; the Hall–Héroult cell electrolyses it in molten cryolite.'),
           ('iron', 'aluminium', True, 'The aluminium line lies below the iron line everywhere, which is the thermite reaction.'),
           ('copper', 'carbon', True, 'Copper oxides are reduced very easily; copper was the first smelted metal for exactly this reason.'),
           ('calcium', 'carbon', False, 'CaO sits near the bottom of the diagram, so calcium is also electrolytic.'),
           ('lead', 'carbon', True, 'Lead oxide is reduced by coke below 1,000 °C; the metal has been smelted since antiquity.'),
           ('nickel', 'carbon', True, 'NiO is reduced readily, which is the first step of the Mond process.'),
           ('titanium', 'carbon', False, 'Carbon gives titanium carbide rather than the metal, so TiO_{2} is converted to TiCl_{4} and reduced with magnesium (the Kroll process).'),
           ('silicon', 'carbon', True, 'SiO_{2} is reduced in an electric arc furnace above 1,700 °C, where the carbon line has dropped far enough.'),
           ('chromium', 'aluminium', True, 'Aluminothermic reduction of Cr_{2}O_{3} gives chromium metal free of carbon.'),
           ('manganese', 'aluminium', True, 'The aluminium line lies below the manganese line, so the thermite-style reduction works.'),
           ('sodium', 'carbon', False, 'Na_{2}O lies well below the carbon line; sodium is made by electrolysing molten NaCl in a Downs cell.')]
    def g_ell(r):
        met, red, ok, e = r.choice(ELL)
        return mc('Can %s be used to reduce the oxide of %s at a practical temperature?' % (red, met),
                  'yes' if ok else 'no', ['no' if ok else 'yes', 'only under pressure', 'only in the absence of oxygen'],
                  'On an Ellingham diagram, an element reduces any oxide whose line lies above its own. %s' % e)
    B.add('ic5_ellingham', n, 'Ellingham diagrams and extraction', g_ell, 10)

    def g_con(r):
        q, a, w, e = r.choice(CONCEPT)
        return mc(q, a, w, e)
    B.add('ic5_concept', n, 'Redox concepts', g_con, len(CONCEPT))

RANK = []
_r = random.Random('ic5')
for items, e in [(['F_{2}', 'MnO_{4}^{−}', 'Cl_{2}', 'Fe^{3+}'], 'E° 2.87 > 1.51 > 1.36 > 0.77 V.'),
                 (['Cr_{2}O_{7}^{2−}', 'O_{2}', 'I_{2}', 'Cu^{2+}'], 'E° 1.33 > 1.23 > 0.54 > 0.34 V.'),
                 (['Co^{3+}', 'Br_{2}', 'Ag^{+}', 'Sn^{4+}'], 'E° 1.92 > 1.09 > 0.80 > 0.15 V.')]:
    for _ in range(2): RANK.append(rank('redox', 'Order by strength as an oxidizing agent, strongest first.', items, e, _r))
for items, e in [(['Li', 'Mg', 'Zn', 'Cu'], 'E° of the couple −3.04 < −2.37 < −0.76 < +0.34 V, so the metal with the most negative potential is the best reductant.'),
                 (['Ca', 'Al', 'Fe', 'Ag'], 'E° −2.87 < −1.66 < −0.44 < +0.80 V.')]:
    for _ in range(2): RANK.append(rank('redox', 'Order by strength as a reducing agent, strongest first.', items, e, _r))
RANK.append(rank('redox', 'Order these manganese species by oxidation state, highest first.',
                 ['MnO_{4}^{−}', 'MnO_{4}^{2−}', 'MnO_{2}', 'Mn^{2+}'], '+7, +6, +4, +2.', _r))
RANK.append(rank('redox', 'Order these sulfur species by the oxidation state of sulfur, highest first.',
                 ['SO_{4}^{2−}', 'SO_{3}^{2−}', 'S_{8}', 'S^{2−}'], '+6, +4, 0, −2.', _r))
RANK.append(rank('redox', 'Order these nitrogen species by oxidation state, highest first.',
                 ['NO_{3}^{−}', 'NO_{2}', 'N_{2}O', 'NH_{3}'], '+5, +4, +1, −3.', _r))
RANK.append(rank('redox', 'Order these elements by how easily carbon reduces their oxides, easiest first.',
                 ['copper', 'iron', 'silicon', 'aluminium'],
                 'The lower an oxide’s Ellingham line, the harder it is to reduce: copper oxide goes at a few hundred degrees, alumina never.', _r))
