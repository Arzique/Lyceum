from common import *
from chem import AW, NAME
import math, random

CH = dict(n=17, short='Electrochemistry', title='Electrochemistry', color='#4ade80')

F = 96485
# metal couples: symbol, ion, charge, E°
MET = [('Li', 'Li^+', 1, -3.04), ('K', 'K^+', 1, -2.93), ('Ca', 'Ca^2+', 2, -2.87), ('Na', 'Na^+', 1, -2.71), ('Mg', 'Mg^2+', 2, -2.37), ('Al', 'Al^3+', 3, -1.66),
       ('Mn', 'Mn^2+', 2, -1.18), ('Zn', 'Zn^2+', 2, -0.76), ('Cr', 'Cr^3+', 3, -0.74), ('Fe', 'Fe^2+', 2, -0.44), ('Cd', 'Cd^2+', 2, -0.40), ('Co', 'Co^2+', 2, -0.28), ('Ni', 'Ni^2+', 2, -0.26),
       ('Sn', 'Sn^2+', 2, -0.14), ('Pb', 'Pb^2+', 2, -0.13), ('Cu', 'Cu^2+', 2, 0.34), ('Ag', 'Ag^+', 1, 0.80), ('Hg', 'Hg^2+', 2, 0.85), ('Au', 'Au^3+', 3, 1.50)]
CELLM = [m for m in MET if m[0] not in ('Li', 'K', 'Ca', 'Na')]
# other couples: oxidized, reduced, E°
OTH = [('F2', 'F^-', 2.87), ('MnO4^- (acid)', 'Mn^2+', 1.51), ('Cl2', 'Cl^-', 1.36), ('Cr2O7^2- (acid)', 'Cr^3+', 1.33), ('O2 (acid)', 'H2O', 1.23), ('Br2', 'Br^-', 1.07),
       ('Ag^+', 'Ag', 0.80), ('Fe^3+', 'Fe^2+', 0.77), ('I2', 'I^-', 0.54), ('Cu^2+', 'Cu', 0.34), ('H^+', 'H2', 0.00), ('Pb^2+', 'Pb', -0.13), ('Ni^2+', 'Ni', -0.26), ('Fe^2+', 'Fe', -0.44),
       ('Zn^2+', 'Zn', -0.76), ('Al^3+', 'Al', -1.66), ('Mg^2+', 'Mg', -2.37), ('Na^+', 'Na', -2.71), ('Li^+', 'Li', -3.04)]
# redox equations: (unbalanced skeleton, medium, balanced list [(coef, species)] reactants, products, electrons transferred)
RDX = [('MnO4^- + Fe^2+ → Mn^2+ + Fe^3+', 'acidic', [(1, 'MnO4^-'), (5, 'Fe^2+'), (8, 'H^+')], [(1, 'Mn^2+'), (5, 'Fe^3+'), (4, 'H2O')], 5),
       ('Cr2O7^2- + I^- → Cr^3+ + I2', 'acidic', [(1, 'Cr2O7^2-'), (6, 'I^-'), (14, 'H^+')], [(2, 'Cr^3+'), (3, 'I2'), (7, 'H2O')], 6),
       ('Cu + NO3^- → Cu^2+ + NO', 'acidic', [(3, 'Cu'), (2, 'NO3^-'), (8, 'H^+')], [(3, 'Cu^2+'), (2, 'NO'), (4, 'H2O')], 6),
       ('MnO4^- + C2O4^2- → Mn^2+ + CO2', 'acidic', [(2, 'MnO4^-'), (5, 'C2O4^2-'), (16, 'H^+')], [(2, 'Mn^2+'), (10, 'CO2'), (8, 'H2O')], 10),
       ('H2O2 + Fe^2+ → Fe^3+ + H2O', 'acidic', [(1, 'H2O2'), (2, 'Fe^2+'), (2, 'H^+')], [(2, 'Fe^3+'), (2, 'H2O')], 2),
       ('MnO4^- + SO3^2- → MnO2 + SO4^2-', 'basic', [(2, 'MnO4^-'), (3, 'SO3^2-'), (1, 'H2O')], [(2, 'MnO2'), (3, 'SO4^2-'), (2, 'OH^-')], 6),
       ('Zn + NO3^- → Zn^2+ + NH4^+', 'acidic', [(4, 'Zn'), (1, 'NO3^-'), (10, 'H^+')], [(4, 'Zn^2+'), (1, 'NH4^+'), (3, 'H2O')], 8),
       ('Cr(OH)3 + ClO3^- → CrO4^2- + Cl^-', 'basic', [(2, 'Cr(OH)3'), (1, 'ClO3^-'), (4, 'OH^-')], [(2, 'CrO4^2-'), (1, 'Cl^-'), (5, 'H2O')], 6),
       ('Ag + NO3^- → Ag^+ + NO2', 'acidic', [(1, 'Ag'), (1, 'NO3^-'), (2, 'H^+')], [(1, 'Ag^+'), (1, 'NO2'), (1, 'H2O')], 1),
       ('Cl2 → Cl^- + ClO3^-', 'basic', [(3, 'Cl2'), (6, 'OH^-')], [(5, 'Cl^-'), (1, 'ClO3^-'), (3, 'H2O')], 5),
       ('MnO4^- + I^- → MnO2 + I2', 'basic', [(2, 'MnO4^-'), (6, 'I^-'), (4, 'H2O')], [(2, 'MnO2'), (3, 'I2'), (8, 'OH^-')], 6),
       ('Sn^2+ + Fe^3+ → Sn^4+ + Fe^2+', 'acidic', [(1, 'Sn^2+'), (2, 'Fe^3+')], [(1, 'Sn^4+'), (2, 'Fe^2+')], 2),
       ('Al + Cu^2+ → Al^3+ + Cu', 'acidic', [(2, 'Al'), (3, 'Cu^2+')], [(2, 'Al^3+'), (3, 'Cu')], 6),
       ('ClO^- + Cr(OH)4^- → Cl^- + CrO4^2-', 'basic', [(3, 'ClO^-'), (2, 'Cr(OH)4^-'), (2, 'OH^-')], [(3, 'Cl^-'), (2, 'CrO4^2-'), (5, 'H2O')], 6)]

def side(L): return ' + '.join(('%d ' % c if c > 1 else '') + cf(s) for c, s in L)
def lcm(a, b): return a * b // math.gcd(a, b)
def cellpair(r, gap=0.1):
    while True:
        a, b = r.sample(CELLM, 2)
        if abs(a[3] - b[3]) >= gap: break
    an, ca = (a, b) if a[3] < b[3] else (b, a)
    return an, ca

def fig_cell():
    s = txt(20, 22, 'A galvanic cell: Zn | Zn²⁺ ‖ Cu²⁺ | Cu', 'ti', 'start')
    for x, lab, col in [(60, 'Zn²⁺(aq), 1 M', 'rgba(148,163,184,.18)'), (400, 'Cu²⁺(aq), 1 M', 'rgba(56,189,248,.22)')]:
        s += rect(x, 160, 180, 100, col, 'none') + path('M%d 140 V260 H%d V140' % (x, x + 180), 'b2', ' style="fill:none"') + txt(x + 90, 280, lab, 'sm')
    s += rect(110, 110, 24, 130, '#94a3b8', 'none') + txt(104, 130, 'Zn', 'at', 'end') + rect(506, 110, 24, 130, '#f59e0b', 'none') + txt(538, 130, 'Cu', 'at', 'start')
    s += path('M190 230 V100 H450 V230', 'b2', ' style="fill:none;stroke-width:16;stroke:rgba(251,191,36,.35)"') + txt(320, 126, 'salt bridge (KNO₃)', 'sm')
    s += path('M122 110 V60 H290', 'b2', ' style="fill:none"') + path('M350 60 H518 V110', 'b2', ' style="fill:none"') + circ(320, 60, 22, 'none', 'currentColor') + txt(320, 65, '1.10 V', 'sm')
    s += arrow(190, 46, 260, 46, 'b2', '#fbbf24', 7) + arrow(380, 46, 450, 46, 'b2', '#fbbf24', 7) + txt(225, 40, 'e⁻', 'sm') + txt(415, 40, 'e⁻', 'sm')
    s += txt(150, 316, 'anode (−): oxidation', 'at') + txt(150, 334, 'Zn → Zn²⁺ + 2e⁻', 'sm') + txt(490, 316, 'cathode (+): reduction', 'at') + txt(490, 334, 'Cu²⁺ + 2e⁻ → Cu', 'sm')
    s += txt(320, 180, 'NO₃⁻ → anode', 'sm') + txt(320, 198, 'K⁺ → cathode', 'sm')
    return svg(640, 346, 'Zinc–copper galvanic cell', s)

def fig_ladder():
    s = txt(20, 22, 'Standard reduction potentials (V, 25 °C)', 'ti', 'start')
    items = [('F₂ + 2e⁻ → 2F⁻', 2.87), ('Cl₂ + 2e⁻ → 2Cl⁻', 1.36), ('O₂ + 4H⁺ + 4e⁻ → 2H₂O', 1.23), ('Ag⁺ + e⁻ → Ag', 0.80), ('Cu²⁺ + 2e⁻ → Cu', 0.34), ('2H⁺ + 2e⁻ → H₂', 0.00),
             ('Pb²⁺ + 2e⁻ → Pb', -0.13), ('Fe²⁺ + 2e⁻ → Fe', -0.44), ('Zn²⁺ + 2e⁻ → Zn', -0.76), ('Al³⁺ + 3e⁻ → Al', -1.66), ('Li⁺ + e⁻ → Li', -3.04)]
    y0 = 50
    for i, (t, e) in enumerate(items):
        y = y0 + i * 20
        s += txt(320, y, t, '', 'end') + txt(340, y, ('%+.2f' % e).replace('-', '−').replace('+0.00', '0.00'), 'mono', 'start')
    s += arrow(120, y0 + 200, 120, y0 - 10, 'b2', '#fb7185', 8) + txt(110, y0 + 90, 'stronger', 'sm', 'end') + txt(110, y0 + 106, 'oxidizing agents', 'sm', 'end') + txt(110, y0 + 122, '(left side)', 'sm', 'end')
    s += arrow(500, y0 - 10, 500, y0 + 200, 'b2', '#38bdf8', 8) + txt(510, y0 + 90, 'stronger', 'sm', 'start') + txt(510, y0 + 106, 'reducing agents', 'sm', 'start') + txt(510, y0 + 122, '(right side)', 'sm', 'start')
    s += txt(320, 268, 'a species on the left oxidizes any species on the right that sits below it', 'sm')
    return svg(640, 280, 'Ladder of standard reduction potentials', s)

def fig_nernst():
    p = Plot(70, 40, 460, 160, (-6, 6), (0.9, 1.3))
    p.axes('log Q', 'E (V)', xt=(-6, -4, -2, 0, 2, 4, 6), yt=(0.9, 1.0, 1.1, 1.2, 1.3))
    p.curve(lambda q: 1.10 - 0.05916 / 2 * q, -6, 6, '#4ade80', 20)
    p.poly([(0, 0.9), (0, 1.10), (-6, 1.10)], '#94a3b8', 1, '4 4'); p.dot(0, 1.10, '#fbbf24')
    s = txt(20, 24, 'Nernst equation for the Zn–Cu cell: E = 1.10 − (0.0592/2) log Q', 'ti', 'start') + p.s
    s += txt(p.X(0.2), p.Y(1.10) - 10, 'Q = 1: E = E° = 1.10 V', 'sm', 'start') + txt(p.X(4), p.Y(1.07), 'slope −0.0296 V per decade of Q', 'sm')
    s += txt(p.X(-5.5), p.Y(0.93), 'Q = [Zn²⁺]/[Cu²⁺]; at equilibrium E = 0 and Q = K = 10^{37}', 'sm', 'start')
    return svg(620, 245, 'Cell potential against log Q', s)

def fig_electrolysis():
    s = txt(20, 22, 'Electrolysis of molten NaCl: an outside source forces a nonspontaneous reaction', 'ti', 'start')
    s += rect(150, 110, 340, 120, 'rgba(251,191,36,.12)', 'none') + path('M150 90 V230 H490 V90', 'b2', ' style="fill:none"') + txt(320, 250, 'molten NaCl (Na⁺ and Cl⁻ free to move)', 'sm')
    s += rect(200, 80, 20, 130, '#94a3b8', 'none') + rect(420, 80, 20, 130, '#94a3b8', 'none')
    s += path('M210 80 V50 H290', 'b2', ' style="fill:none"') + path('M350 50 H430 V80', 'b2', ' style="fill:none"') + rect(290, 38, 60, 24, 'none', 'currentColor') + txt(320, 55, 'battery', 'sm')
    s += txt(296, 78, '+', 'at') + txt(344, 78, '−', 'at')
    s += txt(210, 278, 'anode (+): oxidation', 'at') + txt(210, 296, '2Cl⁻ → Cl₂(g) + 2e⁻', 'sm') + txt(430, 278, 'cathode (−): reduction', 'at') + txt(430, 296, 'Na⁺ + e⁻ → Na(l)', 'sm')
    for k in range(4): s += txt(250 + k * 18, 150 + (k % 2) * 30, 'Cl⁻', 'sm')
    for k in range(4): s += txt(340 + k * 18, 160 + (k % 2) * 30, 'Na⁺', 'sm')
    s += arrow(300, 205, 240, 205, 'b2', '#4ade80', 6) + arrow(345, 125, 405, 125, 'b2', '#a78bfa', 6)
    s += txt(560, 130, 'In a galvanic cell the', 'sm') + txt(560, 146, 'anode is negative; in an', 'sm') + txt(560, 162, 'electrolytic cell it is', 'sm') + txt(560, 178, 'positive. Oxidation is', 'sm') + txt(560, 194, 'always at the anode.', 'sm')
    return svg(660, 310, 'Electrolysis of molten sodium chloride', s)

def lesson():
    L = md('''
Electrochemistry connects chemical reactions to electricity. A spontaneous redox reaction can push electrons through a wire (a battery), and an electric current can force a nonspontaneous reaction to happen (electrolysis, electroplating, aluminum production). This chapter balances redox equations, builds galvanic cells, uses standard reduction potentials to predict cell voltages and spontaneity, ties E° to ΔG° and K, adjusts for concentration with the Nernst equation, and calculates the products of electrolysis.

## 1. Balancing redox equations: half-reactions
Oxidation is loss of electrons (the oxidation number rises); reduction is gain (it falls). The species reduced is the **oxidizing agent**; the species oxidized is the **reducing agent**. To balance in **acidic** solution:
1. Split into an oxidation and a reduction half-reaction.
2. Balance atoms other than O and H.
3. Balance O by adding H_{2}O, then H by adding H^{+}.
4. Balance charge by adding electrons.
5. Multiply so both halves transfer the same number of electrons; add and cancel.

In **basic** solution, finish as if acidic, then add OH^{−} to both sides to neutralize every H^{+} (H^{+} + OH^{−} → H_{2}O) and cancel waters. Check: atoms and total charge must balance.

## 2. Galvanic (voltaic) cells
Put a zinc strip in Zn^{2+} solution and a copper strip in Cu^{2+} solution, connect the metals by a wire and the solutions by a **salt bridge**, and electrons flow from Zn to Cu. Oxidation occurs at the **anode** (Zn, the negative electrode); reduction at the **cathode** (Cu, positive). The salt bridge lets ions move to keep both solutions neutral: anions toward the anode, cations toward the cathode.
''')
    L += fig(fig_cell(), '**Figure 1.** Electrons leave the zinc anode through the wire; inside the cell, ions carry the charge through the salt bridge.')
    L += md('''
**Cell notation** lists the anode first: Zn(s) | Zn^{2+}(aq) ‖ Cu^{2+}(aq) | Cu(s). A single line separates phases, the double line is the salt bridge. Inert electrodes (Pt, graphite) are used when no metal takes part: Pt | Fe^{2+}, Fe^{3+} ‖ ...

## 3. Standard reduction potentials
Each half-cell has a tendency to be reduced, measured against the **standard hydrogen electrode** (2H^{+} + 2e^{−} → H_{2}, E° = 0.00 V) with 1 M solutions, 1 atm gases and 25 °C. Tables list every half-reaction as a reduction.
''')
    L += fig(fig_ladder(), '**Figure 2.** The higher the E°, the more easily the left-side species is reduced (strong oxidizer). The lower the E°, the more easily the right-side species is oxidized (strong reducer).')
    L += md('''
For a cell,

<p class="mono" style="text-align:center">E°<sub>cell</sub> = E°<sub>cathode</sub> − E°<sub>anode</sub></p>

using both values as tabulated reduction potentials. The half-reaction with the higher E° is the cathode. A **positive E°_{cell} means a spontaneous reaction**. Multiplying a half-reaction to balance electrons does **not** change its E° (potential is an intensive property, energy per charge).

Predicting reactions: a metal dissolves in 1 M acid, releasing H_{2}, if its E° is below 0 (Zn, Fe, Mg yes; Cu, Ag, Au no). A more active metal displaces a less active metal's ions: Zn in CuSO_{4} plates out copper.

## 4. E°, ΔG° and K
The electrical work a cell can do relates to free energy:

<p class="mono" style="text-align:center">ΔG° = −nFE°    E° = (RT/nF) ln K = (0.0592 V/n) log K at 25 °C</p>

n is the number of moles of electrons transferred in the balanced equation and F = 96,485 C/mol e^{−} (the **Faraday constant**). Positive E° ↔ negative ΔG° ↔ K > 1. For the Zn–Cu cell, n = 2 and E° = 1.10 V give ΔG° = −212 kJ and K ≈ 10^{37}.

## 5. The Nernst equation
Away from standard conditions:

<p class="mono" style="text-align:center">E = E° − (RT/nF) ln Q = E° − (0.0592 V/n) log Q (25 °C)</p>

As a battery runs, Q grows, E falls, and at equilibrium E = 0 ("dead battery"). A **concentration cell** has the same half-reaction on both sides at different concentrations; E° = 0, and the voltage comes entirely from the Nernst term. pH meters work on this principle.
''')
    L += fig(fig_nernst(), '**Figure 3.** Each tenfold increase in Q lowers the Zn–Cu cell voltage by 0.0296 V.')
    L += md('''
## 6. Batteries, fuel cells and corrosion
- **Alkaline cell** (1.5 V): Zn anode, MnO_{2} cathode, KOH electrolyte.
- **Lead–acid battery** (2.0 V per cell, six cells in a car battery): Pb anode, PbO_{2} cathode, H_{2}SO_{4}; both electrodes become PbSO_{4} on discharge, and recharging reverses it.
- **Lithium-ion**: Li^{+} shuttles between a graphite anode and a metal-oxide cathode (LiCoO_{2}); light, high voltage (3.7 V), rechargeable.
- **Fuel cells** are fed continuously: 2 H_{2} + O_{2} → 2 H_{2}O at about 1.2 V, with only water as product.

**Corrosion** of iron is a galvanic process: Fe is oxidized at an anodic region, O_{2} is reduced at a cathodic region, and the Fe^{2+} is further oxidized to rust (Fe_{2}O_{3}·xH_{2}O). Salt speeds it by improving conduction. Protection: paint, galvanizing (zinc coating), or a **sacrificial anode** of a more active metal (Mg or Zn blocks on ships and pipelines), which is oxidized instead of the iron.

## 7. Electrolysis
In an **electrolytic cell** an outside power source drives a nonspontaneous reaction. Oxidation is still at the anode, but here the anode is the positive terminal.
''')
    L += fig(fig_electrolysis(), '**Figure 4.** Downs cell chemistry: molten NaCl gives sodium metal at the cathode and chlorine gas at the anode.')
    L += md('''
In **aqueous** electrolysis water competes: very active metal ions (Na^{+}, K^{+}, Al^{3+}) are not reduced; H_{2}O is reduced to H_{2} instead. Electrolysis of brine (aqueous NaCl) gives H_{2}, Cl_{2} and NaOH, the chlor-alkali process.

**Faraday's law** turns current into amounts: charge q = I × t (coulombs = amperes × seconds); moles of electrons = q/F; then use the half-reaction stoichiometry. Depositing one mole of Cu (Cu^{2+} + 2e^{−} → Cu) takes 2 mol e^{−} = 192,970 C.
''')
    ex_reset()
    L += ex('Balancing in acid', 'Balance MnO_{4}^{−} + Fe^{2+} → Mn^{2+} + Fe^{3+} in acidic solution.',
            'Reduction: MnO_{4}^{−} + 8H^{+} + 5e^{−} → Mn^{2+} + 4H_{2}O. Oxidation: Fe^{2+} → Fe^{3+} + e^{−} (× 5). Sum: **MnO_{4}^{−} + 5Fe^{2+} + 8H^{+} → Mn^{2+} + 5Fe^{3+} + 4H_{2}O**. Charge: +17 on each side.')
    L += ex('E°<sub>cell</sub> and ΔG°', 'A cell is built from Ag^{+}/Ag (+0.80 V) and Ni^{2+}/Ni (−0.26 V). Find E°_{cell}, the anode, and ΔG°.',
            'Ag^{+}/Ag has the higher E°: cathode. Ni is the anode. E° = 0.80 − (−0.26) = **1.06 V**. Ni + 2Ag^{+} → Ni^{2+} + 2Ag, n = 2. ΔG° = −2 × 96,485 × 1.06 = **−205 kJ**.')
    L += ex('Nernst equation', 'Find E for Zn | Zn^{2+}(0.010 M) ‖ Cu^{2+}(2.0 M) | Cu at 25 °C.', 'Q = [Zn^{2+}]/[Cu^{2+}] = 0.0050. E = 1.10 − (0.0592/2) log 0.0050 = 1.10 + 0.068 = **1.17 V**.')
    L += ex('Electroplating', 'How many grams of copper plate out when 2.50 A flows through CuSO_{4}(aq) for 45.0 min?',
            'q = 2.50 × 2700 = 6750 C; mol e^{−} = 6750/96,485 = 0.0700; mol Cu = 0.0350; mass = 0.0350 × 63.55 = **2.22 g**.')
    L += md('''
## 8. Common mistakes
- Multiplying E° by the coefficient used to balance electrons.
- Flipping the sign of E° and also subtracting (double-counting). Use E°_{cathode} − E°_{anode} with table values as written.
- Forgetting that the anode is negative in a galvanic cell but positive in an electrolytic cell.
- Using minutes or hours instead of seconds in q = It.
- Using the wrong n: count electrons in the **balanced overall** equation.
- In basic solution, leaving H^{+} in the final equation.

## 9. Check yourself
- In Mg | Mg^{2+} ‖ Ag^{+} | Ag, which electrode gains mass?
- Which is the stronger oxidizing agent, Cl_{2} or I_{2}? The stronger reducing agent, Zn or Cu?
- Will copper metal dissolve in 1 M HCl? In HNO_{3}?
- What happens to the voltage of a Zn–Cu cell if [Cu^{2+}] is increased?
- How long does it take 10.0 A to produce 1.00 kg of aluminum from Al^{3+}?

## Summary
- Half-reaction method: balance atoms, O with H_{2}O, H with H^{+}, charge with e^{−}; in base add OH^{−}.
- Galvanic cell: anode (oxidation, −), cathode (reduction, +); E°_{cell} = E°_{cathode} − E°_{anode} > 0 is spontaneous.
- ΔG° = −nFE°; E° = (0.0592/n) log K; Nernst E = E° − (0.0592/n) log Q.
- Batteries, fuel cells, corrosion and sacrificial anodes are galvanic processes.
- Electrolysis: nonspontaneous, driven by a power source; mol e^{−} = It/F.
''')
    return L

CARDS = [
    ('Anode / cathode', 'Oxidation at the anode; reduction at the cathode (both cell types)'),
    ('Sign of the anode in a galvanic cell', 'Negative (in an electrolytic cell, positive)'),
    ('E°<sub>cell</sub>', 'E°<sub>cathode</sub> − E°<sub>anode</sub> (reduction potentials as tabulated)'),
    ('ΔG° and E°', 'ΔG° = −nFE°'),
    ('E° and K at 25 °C', 'E° = (0.0592/n) log K'),
    ('Nernst equation (25 °C)', 'E = E° − (0.0592/n) log Q'),
    ('Faraday constant', '96,485 C per mole of electrons'),
    ('Charge from current', 'q = I × t (A × s)'),
    ('Salt bridge', 'Completes the circuit; anions move to the anode, cations to the cathode'),
    ('Strongest common oxidizing agent', 'F<sub>2</sub> (E° = +2.87 V)'),
    ('Sacrificial anode', 'A more active metal (Mg, Zn) corroded instead of iron'),
    ('Balancing redox in base', 'Balance as in acid, then add OH<sup>−</sup> to both sides to remove H<sup>+</sup>'),
    ('Concentration cell', 'Same half-cells at different concentrations; E° = 0, voltage from the Nernst term'),
]

def bank(B, n):
    def redox(r):
        sk, med, re_, pr, ne = r.choice(RDX); kind = r.choice(['coef', 'coef', 'n', 'water', 'agent'])
        bal = side(re_) + ' → ' + side(pr)
        if kind == 'coef':
            c, s_ = r.choice([x for x in re_ + pr if x[1] not in ('H2O',)])
            return mc('When %s is balanced in %s solution with the smallest whole numbers, what is the coefficient of %s?' % (cf(sk), med, cf(s_)), str(c), [str(x) for x in sorted({1, 2, 3, 4, 5, 6, 8, c + 1, c + 2, 2 * c}) if x != c][:5], 'Balanced: %s.' % bal, sort='num')
        if kind == 'n':
            return mc('How many electrons are transferred in the balanced equation for %s (%s solution)?' % (cf(sk), med), str(ne), [str(x) for x in sorted({1, 2, 3, 4, 5, 6, 8, 10, ne + 1, 2 * ne}) if x != ne][:5], 'Balanced: %s; each half-reaction carries %d e<sup>−</sup>.' % (bal, ne), sort='num')
        if kind == 'water':
            w = [(c, 'reactant') for c, s_ in re_ if s_ == 'H2O'] + [(c, 'product') for c, s_ in pr if s_ == 'H2O']
            if not w: return None
            c, sd = w[0]; right = '%d H<sub>2</sub>O as a %s' % (c, sd)
            wr = ['%d H<sub>2</sub>O as a %s' % (x, y) for x in (c, c + 1, max(1, c - 1), 2 * c) for y in ('reactant', 'product') if '%d H<sub>2</sub>O as a %s' % (x, y) != right]
            return mc('Balancing %s in %s solution, how does water appear in the final equation?' % (cf(sk), med), right, r.sample(wr, 3), 'Balanced: %s.' % bal)
        ox = {'MnO4^-': 'MnO<sub>4</sub><sup>−</sup>', 'Cr2O7^2-': 'Cr<sub>2</sub>O<sub>7</sub><sup>2−</sup>', 'NO3^-': 'NO<sub>3</sub><sup>−</sup>', 'H2O2': 'H<sub>2</sub>O<sub>2</sub>', 'ClO3^-': 'ClO<sub>3</sub><sup>−</sup>', 'Fe^3+': 'Fe<sup>3+</sup>', 'Cu^2+': 'Cu<sup>2+</sup>', 'ClO^-': 'ClO<sup>−</sup>', 'Cl2': 'Cl<sub>2</sub>'}
        oxid = [s_ for c, s_ in re_ if s_ in ox][0]
        red = [s_ for c, s_ in re_ if s_ not in ox and s_ not in ('H^+', 'H2O', 'OH^-')]
        if not red: return None
        return mc('In %s, which species is the oxidizing agent?' % cf(sk), cf(oxid), [cf(red[0])] + [cf(s_) for c, s_ in pr if s_ not in ('H2O', 'OH^-')][:2], 'The oxidizing agent is reduced (gains electrons): %s. %s is the reducing agent.' % (cf(oxid), cf(red[0])))
    B.add('g17_redox', n, 'Balancing redox equations', redox, 50)['rush'] = True

    def cell(r):
        an, ca = cellpair(r); E = ca[3] - an[3]; kind = r.choice(['E', 'E', 'anode', 'notation', 'mass'])
        if kind == 'E':
            return fill('A galvanic cell uses %s/%s (E° = %+.2f V) and %s/%s (E° = %+.2f V). What is E°<sub>cell</sub> (V)?' % (cf(an[1]), an[0], an[3], cf(ca[1]), ca[0], ca[3]), [repr(E)],
                        'Cathode: higher E° (%s). E° = %+.2f − (%+.2f) = %.2f V.' % (ca[0], ca[3], an[3], E), tol=0.005 / E)
        if kind == 'anode':
            return mc('In a galvanic cell made from %s/%s (E° = %+.2f V) and %s/%s (E° = %+.2f V), which electrode is the anode?' % (cf(an[1]), an[0], an[3], cf(ca[1]), ca[0], ca[3]), an[0], [ca[0], 'either one: it depends on the wire', 'the salt bridge'], 'The lower E° couple is oxidized: %s is the anode (−).' % an[0])
        if kind == 'notation':
            right = '%s(s) | %s(aq) ‖ %s(aq) | %s(s)' % (an[0], cf(an[1]), cf(ca[1]), ca[0])
            wr = ['%s(s) | %s(aq) ‖ %s(aq) | %s(s)' % (ca[0], cf(ca[1]), cf(an[1]), an[0]), '%s(aq) | %s(s) ‖ %s(s) | %s(aq)' % (cf(an[1]), an[0], ca[0], cf(ca[1])), '%s(s) | %s(aq) ‖ %s(aq) | %s(s)' % (an[0], cf(ca[1]), cf(an[1]), ca[0])]
            return mc('Which is the correct cell notation for the spontaneous cell built from %s/%s (%+.2f V) and %s/%s (%+.2f V)?' % (an[0], cf(an[1]), an[3], ca[0], cf(ca[1]), ca[3]), right, wr, 'Anode on the left, written electrode | solution; cathode on the right, solution | electrode.')
        right = '%s electrode gains mass' % ca[0]
        return mc('In the spontaneous cell made from %s/%s and %s/%s, what happens at the electrodes over time?' % (an[0], cf(an[1]), ca[0], cf(ca[1])), 'the %s electrode gains mass and the %s electrode loses mass' % (ca[0], an[0]),
                  ['the %s electrode gains mass and the %s electrode loses mass' % (an[0], ca[0]), 'both electrodes gain mass', 'neither electrode changes'], '%s<sup></sup> is reduced and plates onto the %s cathode; the %s anode is oxidized and dissolves.' % (cf(ca[1]), ca[0], an[0]))
    B.add('g17_cell', n, 'Galvanic cells and E°<sub>cell</sub>', cell, 60)['rush'] = True

    def spont(r):
        kind = r.choice(['metal', 'acid', 'ox'])
        if kind == 'metal':
            a, b = r.sample(CELLM, 2)
            yes = a[3] < b[3]
            right = 'Yes: %s is oxidized and %s plates out' % (a[0], b[0]) if yes else 'No reaction'
            return mc('Is %s metal placed in 1 M %s(aq) expected to react?' % (a[0], cf(b[1])), right, ['No reaction' if yes else 'Yes: %s is oxidized and %s plates out' % (a[0], b[0]), 'Yes: %s<sup></sup> is oxidized' % cf(b[1]), 'Only if heated'],
                      'E° for %s → %s = %+.2f − (%+.2f) = %+.2f V; %s.' % (a[0], b[0], b[3], a[3], b[3] - a[3], 'positive, so spontaneous' if yes else 'negative, so no reaction'))
        if kind == 'acid':
            m = r.choice(CELLM); yes = m[3] < 0
            return mc('Does %s dissolve in 1 M HCl, releasing H<sub>2</sub>?' % m[0], 'Yes' if yes else 'No', ['No' if yes else 'Yes', 'Only in the dark', 'Only if the acid is concentrated nitric acid'], 'E°(%s) = %+.2f V; metals below hydrogen (E° < 0) reduce H<sup>+</sup>.' % (cf(m[1]), m[3]))
        a, b = r.sample(OTH, 2)
        if abs(a[2] - b[2]) < 0.05: return None
        strong = a if a[2] > b[2] else b
        if r.random() < .5:
            return mc('Which is the stronger oxidizing agent: %s or %s?' % (cf(a[0].split(' ')[0]), cf(b[0].split(' ')[0])), cf(strong[0].split(' ')[0]), [cf((b if strong is a else a)[0].split(' ')[0]), 'they are equally strong', 'neither can be reduced'], 'Higher reduction potential, stronger oxidizer: %s %+.2f V vs %+.2f V.' % (cf(strong[0].split(' ')[0]), strong[2], (b if strong is a else a)[2]))
        weak = b if strong is a else a
        return mc('Which is the stronger reducing agent: %s or %s?' % (cf(a[1]), cf(b[1])), cf(weak[1]), [cf(strong[1]), 'they are equally strong', 'neither can be oxidized'], 'The lower the E° of its couple, the more easily the reduced form is oxidized: %s (%+.2f V).' % (cf(weak[1]), weak[2]))
    B.add('g17_spont', n, 'Predicting redox reactions', spont, 50)

    def gk(r):
        an, ca = cellpair(r, 0.05); E = round(ca[3] - an[3], 2); nn = lcm(an[2], ca[2]); kind = r.choice(['G', 'K', 'n'])
        eq = '%s%s + %s%s → %s%s + %s%s' % ('%d ' % (nn // an[2]) if nn // an[2] > 1 else '', an[0], '%d ' % (nn // ca[2]) if nn // ca[2] > 1 else '', cf(ca[1]), '%d ' % (nn // an[2]) if nn // an[2] > 1 else '', cf(an[1]), '%d ' % (nn // ca[2]) if nn // ca[2] > 1 else '', ca[0])
        if kind == 'n':
            return mc('How many moles of electrons (n) are transferred in %s?' % eq, str(nn), [str(x) for x in sorted({1, 2, 3, 4, 6, nn + 1, 2 * nn}) if x != nn][:4], 'Each %s loses %d e<sup>−</sup>, each %s<sup></sup> gains %d; the balanced equation transfers %d.' % (an[0], an[2], cf(ca[1]), ca[2], nn), sort='num')
        if kind == 'G':
            v = -nn * F * E / 1000
            return fill('For %s, E° = %.2f V. What is ΔG° (kJ)?' % (eq, E), [repr(v)], 'n = %d; ΔG° = −nFE° = −%d × 96,485 × %.2f = %s kJ.' % (nn, nn, E, sigp(v, 3)), tol=0.01)
        lk = nn * E / 0.05916
        return fill('For %s, E° = %.2f V at 25 °C. What is log K?' % (eq, E), [repr(lk)], 'log K = nE°/0.0592 = %d × %.2f/0.0592 = %s, so K ≈ 10<sup>%d</sup>.' % (nn, E, sigp(lk, 3), round(lk)), tol=0.01)
    B.add('g17_gk', n, 'E°, ΔG° and K', gk, 50)

    def nern(r):
        an, ca = cellpair(r, 0.05); E0 = round(ca[3] - an[3], 2); nn = lcm(an[2], ca[2]); a, c = nn // an[2], nn // ca[2]
        ma, mc_ = round(r.uniform(0.001, 2), 3), round(r.uniform(0.001, 2), 3)
        Q = ma ** a / mc_ ** c; E = E0 - 0.05916 / nn * math.log10(Q)
        return fill('Calculate E at 25 °C for %s(s) | %s(%s M) ‖ %s(%s M) | %s(s). (E° = %.2f V)' % (an[0], cf(an[1]), sigp(ma, 3), cf(ca[1]), sigp(mc_, 3), ca[0], E0), [repr(E)],
                    'n = %d; Q = [%s]%s/[%s]%s = %s; E = %.2f − (0.0592/%d) log Q = %.3f V.' % (nn, cf(an[1]), '<sup>%d</sup>' % a if a > 1 else '', cf(ca[1]), '<sup>%d</sup>' % c if c > 1 else '', sig(Q, 3), E0, nn, E), tol=0.004 / max(E, 0.05))
    B.add('g17_nernst', n, 'The Nernst equation', nern, 50, lv=2)

    def faraday(r):
        m = r.choice([('Cu', 2), ('Ag', 1), ('Ni', 2), ('Zn', 2), ('Au', 3), ('Al', 3), ('Cr', 3), ('Cd', 2), ('Na', 1), ('Mg', 2)]); el, z = m; M = AW[el]
        kind = r.choice(['mass', 'time', 'current'])
        I = round(r.uniform(0.5, 25), 2); t = r.choice([10, 15, 30, 45, 60, 90, 120, 180]) * 60
        mass = I * t / F / z * M
        nm = NAME.get(el, el)
        if kind == 'mass':
            return fill('What mass (g) of %s is deposited from a solution of %s by a current of %.2f A for %d min?' % (nm, cf({1: el + '^+', 2: el + '^2+', 3: el + '^3+'}[z]), I, t // 60), [repr(mass)],
                        'q = %.2f × %d s = %s C; mol e<sup>−</sup> = %s; mol %s = ÷%d = %s; mass = × %.2f = %s g.' % (I, t, sigp(I * t, 4), sig(I * t / F, 3), el, z, sig(I * t / F / z, 3), M, sig(mass, 3)), tol=0.01)
        g = round(mass, 2)
        if kind == 'time':
            tt = g * z * F / (M * I) / 60
            return fill('How many minutes does it take to plate %.2f g of %s from %s at %.2f A?' % (g, nm, cf({1: el + '^+', 2: el + '^2+', 3: el + '^3+'}[z]), I), [repr(tt)],
                        'mol e<sup>−</sup> = %.2f/%.2f × %d = %s; t = nF/I = %s s = %s min.' % (g, M, z, sig(g / M * z, 3), sig(tt * 60, 3), sig(tt, 3)), tol=0.01)
        II = g * z * F / (M * t)
        return fill('What current (A) deposits %.2f g of %s from %s in %d min?' % (g, nm, cf({1: el + '^+', 2: el + '^2+', 3: el + '^3+'}[z]), t // 60), [repr(II)],
                    'mol e<sup>−</sup> = %s; I = nF/t = %s A.' % (sig(g / M * z, 3), sig(II, 3)), tol=0.01)
    B.add('g17_faraday', n, 'Electrolysis and Faraday\'s law', faraday, 60)['rush'] = True

    CQ = [('In a galvanic cell, electrons flow through the wire', 'from the anode to the cathode', ['from the cathode to the anode', 'through the salt bridge', 'in both directions equally'], 'Oxidation at the anode releases electrons.'),
          ('The purpose of the salt bridge is to', 'let ions flow so each half-cell stays electrically neutral', ['carry electrons between the beakers', 'supply the reactants', 'raise the cell voltage'], 'Without it, charge builds up and the current stops.'),
          ('Zinc blocks bolted to a steel ship hull protect it because', 'zinc is more easily oxidized than iron, so it corrodes instead', ['zinc is a better conductor', 'zinc reduces the salt', 'zinc raises the pH of seawater'], 'Sacrificial anode: E°(Zn) < E°(Fe).'),
          ('When a battery is "dead"', 'its reaction has reached equilibrium, so E = 0', ['E° has become zero', 'all the electrolyte has evaporated', 'the anode has become the cathode'], 'Q = K, E = 0.'),
          ('In the electrolysis of aqueous NaCl, the product at the cathode is', 'H<sub>2</sub> gas', ['sodium metal', 'Cl<sub>2</sub> gas', 'O<sub>2</sub> gas'], 'Water is reduced more easily than Na<sup>+</sup>.'),
          ('In an electrolytic cell the anode is', 'positive, and oxidation occurs there', ['negative, and oxidation occurs there', 'positive, and reduction occurs there', 'negative, and reduction occurs there'], 'The power source pulls electrons away from the anode.'),
          ('Doubling every coefficient of a cell reaction', 'leaves E° unchanged but doubles ΔG°', ['doubles both E° and ΔG°', 'halves E°', 'leaves ΔG° unchanged'], 'E° is intensive (per coulomb); ΔG° = −nFE° grows with n.'),
          ('A concentration cell made of two Cu/Cu<sup>2+</sup> half-cells produces a voltage because', 'the two Cu<sup>2+</sup> concentrations differ', ['E° is large', 'copper is a strong reducing agent', 'the salt bridge reacts'], 'E° = 0; E = −(0.0592/n) log Q.'),
          ('In a hydrogen–oxygen fuel cell, the only chemical product is', 'water', ['carbon dioxide', 'hydrogen peroxide', 'ozone'], '2 H<sub>2</sub> + O<sub>2</sub> → 2 H<sub>2</sub>O.')]
    def concept(r):
        s_, a, w, e = r.choice(CQ); return mc(s_, a, w, e)
    B.add('g17_concept', n, 'Electrochemistry: concepts', concept, 12)

RANK = []
def _r():
    r = random.Random(171)
    for _ in range(10):
        four = r.sample(OTH, 4)
        if min(abs(a[2] - b[2]) for i, a in enumerate(four) for b in four[i + 1:]) < 0.05: continue
        o = sorted(four, key=lambda x: -x[2])
        RANK.append(rank('misc', 'Order these as oxidizing agents, strongest first.', [cf(x[0].split(' ')[0]) for x in o], 'By E°: ' + ', '.join('%s %+.2f V' % (cf(x[0].split(' ')[0]), x[2]) for x in o) + '.', r))
    for _ in range(6):
        four = r.sample(CELLM, 4)
        if min(abs(a[3] - b[3]) for i, a in enumerate(four) for b in four[i + 1:]) < 0.05: continue
        o = sorted(four, key=lambda x: x[3])
        RANK.append(rank('misc', 'Order these metals as reducing agents, strongest first.', [x[0] for x in o], 'Lowest E° is most easily oxidized: ' + ', '.join('%s %+.2f V' % (x[0], x[3]) for x in o) + '.', r))
_r()
