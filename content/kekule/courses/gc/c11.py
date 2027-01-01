from common import *
from chem import mm
import math, random

CH = dict(n=11, short='Solutions', title='Solutions and Colligative Properties', color='#60a5fa')

# name, formula, ideal van 't Hoff factor
SOLUTES = [('glucose', 'C6H12O6', 1), ('sucrose', 'C12H22O11', 1), ('urea', 'CH4N2O', 1), ('ethylene glycol', 'C2H6O2', 1), ('glycerol', 'C3H8O3', 1), ('methanol', 'CH3OH', 1),
           ('sodium chloride', 'NaCl', 2), ('potassium bromide', 'KBr', 2), ('potassium nitrate', 'KNO3', 2), ('magnesium sulfate', 'MgSO4', 2), ('ammonium nitrate', 'NH4NO3', 2), ('lithium chloride', 'LiCl', 2),
           ('calcium chloride', 'CaCl2', 3), ('magnesium chloride', 'MgCl2', 3), ('sodium sulfate', 'Na2SO4', 3), ('potassium carbonate', 'K2CO3', 3),
           ('aluminum chloride', 'AlCl3', 4), ('potassium phosphate', 'K3PO4', 4), ('iron(III) nitrate', 'Fe(NO3)3', 4)]
# solvent: Kb, Kf, normal bp, normal fp
SOLV = {'water': (0.512, 1.86, 100.0, 0.0), 'benzene': (2.53, 5.12, 80.1, 5.5), 'cyclohexane': (2.79, 20.0, 80.7, 6.6), 'acetic acid': (3.07, 3.90, 117.9, 16.6), 'camphor': (None, 37.7, None, 179.8), 'carbon tetrachloride': (5.03, 30.0, 76.8, -22.9)}
HENRY = {'O₂': 1.3e-3, 'N₂': 6.1e-4, 'CO₂': 3.4e-2, 'He': 3.7e-4}
SOLUB = {'KNO₃': [(0, 13.3), (20, 31.6), (40, 63.9), (60, 110), (80, 169), (100, 246)], 'NaNO₃': [(0, 73), (20, 88), (40, 104), (60, 124), (80, 148), (100, 180)],
         'KCl': [(0, 27.6), (20, 34.0), (40, 40.0), (60, 45.5), (80, 51.1), (100, 56.7)], 'NaCl': [(0, 35.7), (20, 36.0), (40, 36.6), (60, 37.3), (80, 38.4), (100, 39.8)],
         'Ce₂(SO₄)₃': [(0, 20.8), (20, 10.1), (40, 6.0), (60, 4.0), (80, 2.5), (100, 1.5)]}

def interp(pts, t):
    for (a, x), (b, y) in zip(pts, pts[1:]):
        if a <= t <= b: return x + (y - x) * (t - a) / (b - a)
    return pts[-1][1]

def fig_dissolve():
    s = txt(20, 22, 'Dissolving NaCl: ions leave the lattice and become hydrated', 'ti', 'start')
    # lattice
    for i in range(4):
        for j in range(4):
            na = (i + j) % 2 == 0
            s += circ(50 + i * 26, 60 + j * 26, 9 if na else 12, '#a78bfa' if na else '#4ade80', 'none')
    s += txt(89, 176, 'NaCl lattice', 'sm')
    s += arrow(170, 100, 230, 100, 'b2', '#fbbf24', 8)
    def water(cx, cy, ang, toward_O):
        # O at distance, H's pointing away (for cation) or toward (for anion)
        r = 30; ox, oy = cx + r * math.cos(ang), cy + r * math.sin(ang)
        out = circ(ox, oy, 7, '#fb7185', 'none')
        for d in (-0.6, 0.6):
            a2 = ang + d if toward_O else ang + math.pi + d
            hx, hy = ox + 11 * math.cos(a2 if toward_O else a2 + math.pi), oy + 11 * math.sin(a2 if toward_O else a2 + math.pi)
            out += circ(hx, hy, 4, '#e2e8f0', 'none')
        return out
    # Na+ hydrated: O toward the ion, H's outward
    cx, cy = 300, 100
    for k in range(6):
        a = k * math.pi / 3
        ox, oy = cx + 30 * math.cos(a), cy + 30 * math.sin(a)
        s += circ(ox, oy, 7, '#fb7185', 'none')
        for d in (-0.55, 0.55):
            s += circ(ox + 11 * math.cos(a + d), oy + 11 * math.sin(a + d), 4, '#e2e8f0', 'none')
    s += circ(cx, cy, 10, '#a78bfa', 'none') + txt(cx, cy + 4, '+', 'at')
    s += txt(cx, 176, 'Na⁺: water\'s O (δ−) faces the ion', 'sm')
    # Cl- hydrated: H toward the ion
    cx = 480
    for k in range(6):
        a = k * math.pi / 3 + math.pi / 6
        hx, hy = cx + 24 * math.cos(a), cy + 24 * math.sin(a)
        ox, oy = cx + 35 * math.cos(a), cy + 35 * math.sin(a)
        s += circ(hx, hy, 4, '#e2e8f0', 'none') + circ(ox, oy, 7, '#fb7185', 'none')
        s += circ(ox + 11 * math.cos(a + 1.3), oy + 11 * math.sin(a + 1.3), 4, '#e2e8f0', 'none')
    s += circ(cx, cy, 13, '#4ade80', 'none') + txt(cx, cy + 4, '−', 'at')
    s += txt(cx, 176, 'Cl⁻: water\'s H (δ+) faces the ion', 'sm')
    s += txt(320, 204, 'ΔH(soln) = energy to break the lattice (+) + energy released by hydration (−)', 'sm')
    return svg(640, 216, 'Hydration of sodium and chloride ions', s)

def fig_solub():
    p = Plot(70, 40, 440, 170, (0, 100), (0, 250))
    p.axes('temperature (°C)', 'solubility (g per 100 g water)', xt=(0, 20, 40, 60, 80, 100), yt=(0, 50, 100, 150, 200, 250))
    cols = {'KNO₃': '#fbbf24', 'NaNO₃': '#fb7185', 'KCl': '#38bdf8', 'NaCl': '#4ade80', 'Ce₂(SO₄)₃': '#a78bfa'}
    for nm, pts in SOLUB.items():
        p.curve(lambda t, pts=pts: interp(pts, t), 0, 100, cols[nm], 120)
    s = txt(20, 24, 'Solubility of some salts in water (approximate)', 'ti', 'start') + p.s
    for nm, (t, dy) in {'KNO₃': (78, -6), 'NaNO₃': (100, 0), 'KCl': (100, -2), 'NaCl': (100, 8), 'Ce₂(SO₄)₃': (100, -6)}.items():
        s += txt(p.X(t) + 8 if t == 100 else p.X(t) - 8, p.Y(interp(SOLUB[nm], t)) + 4 + dy, nm, 'sm', 'start' if t == 100 else 'end')
    s += txt(p.X(3), p.Y(232), 'a point above a curve: supersaturated', 'sm', 'start') + txt(p.X(3), p.Y(214), 'a point below a curve: unsaturated', 'sm', 'start')
    return svg(640, 255, 'Solubility curves', s)

def fig_colligative():
    s = txt(20, 22, 'A nonvolatile solute lowers vapor pressure, so it lowers fp and raises bp', 'ti', 'start')
    x0, y0, w, h = 70, 40, 470, 170
    s += ln(x0, y0 + h, x0 + w, y0 + h, 'ax') + ln(x0, y0, x0, y0 + h, 'ax') + txt(x0 + w / 2, y0 + h + 30, 'temperature', 'sm') + txt(x0 - 10, y0 + 6, 'P', 'sm', 'end')
    tx, ty = 180, 150
    # solvent lines
    s += path('M%d %d Q%d %d %d %d' % (x0 + 10, y0 + h - 4, tx - 40, ty + 14, tx, ty), 'b2')
    s += path('M%d %d Q%d %d %d %d' % (tx, ty, tx + 150, ty - 40, x0 + w - 20, y0 + 10), 'b2', ' style="stroke:#38bdf8"')
    s += ln(tx, ty, tx - 8, y0 + 5, 'b2', ' style="stroke:#38bdf8"')
    # solution lines (shifted)
    t2x, t2y = 160, 158
    s += path('M%d %d Q%d %d %d %d' % (t2x, t2y, t2x + 165, t2y - 40, x0 + w - 20, y0 + 30), 'b2', ' style="stroke:#fb7185;stroke-dasharray:6 4"')
    s += ln(t2x, t2y, t2x - 8, y0 + 5, 'b2', ' style="stroke:#fb7185;stroke-dasharray:6 4"')
    # 1 atm line
    y1 = 95
    s += ln(x0, y1, x0 + w, y1, 'b2', ' style="stroke:#94a3b8;stroke-dasharray:3 4"') + txt(x0 - 6, y1 + 4, '1 atm', 'sm', 'end')
    # intersections (approximate): freezing ~ x 164 (solvent) / 146 (solution); boiling solvent ~ 395, solution ~ 440
    for x, c in [(176, '#38bdf8'), (156, '#fb7185'), (374, '#38bdf8'), (418, '#fb7185')]:
        s += ln(x, y1, x, y0 + h, 'b2', ' style="stroke:%s;opacity:.6;stroke-dasharray:2 3"' % c)
    s += txt(166, y0 + h + 14, 'ΔT<tspan dy="3" font-size="9">f</tspan>', 'sm', 'middle', True) + txt(396, y0 + h + 14, 'ΔT<tspan dy="3" font-size="9">b</tspan>', 'sm', 'middle', True)
    s += txt(110, 70, 'solid', 'sm') + txt(275, 70, 'liquid', 'sm') + txt(470, 170, 'gas', 'sm')
    s += ln(250, 180, 275, 180, 'b2', ' style="stroke:#38bdf8"') + txt(282, 184, 'pure solvent', 'sm', 'start') + ln(250, 198, 275, 198, 'b2', ' style="stroke:#fb7185;stroke-dasharray:6 4"') + txt(282, 202, 'solution', 'sm', 'start')
    return svg(600, 252, 'Freezing-point depression and boiling-point elevation on a phase diagram', s)

def fig_osmosis():
    s = txt(20, 22, 'Osmosis through a semipermeable membrane', 'ti', 'start')
    def tube(x, lvl_l, lvl_r, label):
        out = path('M%d 50 V180 H%d V50' % (x, x + 70), 'b2', ' style="fill:none"') + path('M%d 50 V180 H%d V50' % (x + 110, x + 180), 'b2', ' style="fill:none"')
        out += path('M%d 180 V200 H%d V180' % (x, x + 180), 'b2', ' style="fill:none"')
        out += rect(x + 1, lvl_l, 68, 180 - lvl_l, 'rgba(56,189,248,.25)', 'none') + rect(x + 111, lvl_r, 68, 180 - lvl_r, 'rgba(251,113,133,.25)', 'none') + rect(x + 1, 180, 178, 19, 'rgba(56,189,248,.18)', 'none')
        out += ln(x + 90, 150, x + 90, 199, 'b2', ' style="stroke:#fbbf24;stroke-dasharray:3 2"')
        for k in range(6): out += circ(x + 125 + (k % 3) * 20, lvl_r + 22 + (k // 3) * 18, 3.5, '#fb7185', 'none')
        out += txt(x + 35, 44, 'water', 'sm') + txt(x + 145, 44, 'solution', 'sm') + txt(x + 90, 222, label, 'sm')
        return out
    s += tube(40, 110, 110, 'start: equal levels')
    s += tube(340, 140, 80, 'later: solvent has moved in')
    s += arrow(400, 190, 425, 190, 'b2', '#fbbf24', 7) + ln(532, 80, 532, 140, 'b2', ' style="stroke-dasharray:2 3"') + ln(526, 80, 538, 80, 'b2') + ln(526, 140, 538, 140, 'b2')
    s += txt(545, 106, 'height difference', 'sm', 'start') + txt(545, 122, 'measures osmotic pressure Π', 'sm', 'start')
    return svg(700, 236, 'Osmosis in a U-tube', s)

def lesson():
    L = md('''
A **solution** is a homogeneous mixture: the **solute** is dispersed molecule by molecule (or ion by ion) in the **solvent**. This chapter explains why some things dissolve and others do not, how to express concentration in several units, and the **colligative properties**, which depend only on how many solute particles are present, not on what they are: vapor-pressure lowering, boiling-point elevation, freezing-point depression and osmotic pressure.

## 1. The solution process
Dissolving can be imagined in three steps: separate solute particles (endothermic), separate solvent molecules to make room (endothermic), and let solute and solvent attract each other (exothermic). For ionic solids the first is the lattice energy and the last is the **hydration energy**:

<p class="mono" style="text-align:center">ΔH<sub>soln</sub> = (lattice-breaking, +) + (hydration, −)</p>

The sign of ΔH<sub>soln</sub> can go either way: dissolving NH_{4}NO_{3} is endothermic (instant cold packs), dissolving CaCl_{2} is exothermic (hot packs). Even endothermic dissolving can happen because mixing increases entropy.
''')
    L += fig(fig_dissolve(), '**Figure 1.** Ion–dipole attractions pull ions out of the crystal. Water molecules turn their oxygen toward cations and their hydrogens toward anions.')
    L += md('''
**"Like dissolves like."** Polar and ionic solutes dissolve in polar solvents; nonpolar solutes dissolve in nonpolar solvents. Methanol and water are **miscible** (mix in all proportions) because both hydrogen-bond; oil and water are immiscible. In a long-chain alcohol the nonpolar tail dominates, so solubility in water falls as the chain grows (methanol to butanol to octanol). Soaps and detergents have a polar head and a nonpolar tail and carry grease into water inside **micelles**.

## 2. Saturation and the effects of temperature and pressure
A **saturated** solution holds as much solute as it can at that temperature, in dynamic equilibrium with undissolved solid. **Unsaturated** solutions hold less. A **supersaturated** solution holds more than the equilibrium amount; it is unstable, and a seed crystal makes the excess crystallize.

Most solids become more soluble as temperature rises, though by very different amounts (Figure 2). Gases always become **less** soluble in water as temperature rises, which is why warm soda goes flat and warm water holds less O_{2} for fish.
''')
    L += fig(fig_solub(), '**Figure 2.** KNO_{3}\'s solubility climbs steeply with temperature, which makes it easy to purify by recrystallization; NaCl barely changes; cerium(III) sulfate becomes less soluble.')
    L += md('''
Pressure has little effect on solids and liquids, but the solubility of a gas is proportional to its partial pressure above the solution (**Henry's law**):

<p class="mono" style="text-align:center">C = k<sub>H</sub> × P<sub>gas</sub></p>

Henry's constants at 25 °C in water: O_{2} 1.3 × 10^{−3}, N_{2} 6.1 × 10^{−4}, CO_{2} 3.4 × 10^{−2} mol/(L·atm). A soda is bottled under several atm of CO_{2}; opening it drops the pressure and the gas comes out of solution.

## 3. Ways to express concentration
''')
    L += table(['Unit', 'Definition', 'Notes'], [
        ['molarity, M', 'mol solute / L solution', 'changes slightly with temperature (volume expands)'],
        ['molality, m', 'mol solute / kg solvent', 'temperature independent; used for bp and fp changes'],
        ['mole fraction, X', 'mol of component / total mol', 'no units; all X add to 1'],
        ['mass percent', '(mass solute / mass solution) × 100', 'also ppm (× 10^{6}) and ppb (× 10^{9}) for traces'],
    ])
    L += md('''
To convert between molarity and molality you need the **density** of the solution: it turns a volume of solution into a mass, and subtracting the solute's mass leaves the mass of solvent. For dilute aqueous solutions molarity and molality are nearly equal, because 1 L of solution contains nearly 1 kg of water.

## 4. Vapor-pressure lowering: Raoult's law
Solute particles at the surface take the place of some solvent molecules, so fewer solvent molecules escape. For a nonvolatile solute,

<p class="mono" style="text-align:center">P<sub>solution</sub> = X<sub>solvent</sub> × P°<sub>solvent</sub>  and  ΔP = X<sub>solute</sub> × P°<sub>solvent</sub></p>

If both components are volatile, each contributes its own Raoult's-law pressure and the total is P = X_{A}P°_{A} + X_{B}P°_{B}. The vapor is richer than the liquid in the more volatile component, which is the basis of **fractional distillation**. Solutions with stronger solute–solvent attractions than in the pure liquids show negative deviations (lower P than predicted); weaker attractions give positive deviations.

## 5. Boiling-point elevation and freezing-point depression
A lower vapor pressure means the solution must be hotter to reach 1 atm, so it boils higher; and the solvent freezes out at a lower temperature (Figure 3).

<p class="mono" style="text-align:center">ΔT<sub>b</sub> = i K<sub>b</sub> m    ΔT<sub>f</sub> = i K<sub>f</sub> m</p>

K_{b} and K_{f} belong to the solvent (water: 0.512 and 1.86 °C/m), m is molality, and **i** is the **van 't Hoff factor**, the number of particles each formula unit produces: 1 for molecular solutes such as glucose, 2 for NaCl, 3 for CaCl_{2}, 4 for AlCl_{3}. Measured i values are a bit smaller than these ideal values because some ions pair up in solution, especially at higher concentration and for highly charged ions.
''')
    L += fig(fig_colligative(), '**Figure 3.** The solution\'s liquid region is wider: the solid–liquid line moves to lower temperature and the liquid–gas line to higher temperature.')
    L += table(['Solvent', 'normal bp (°C)', 'K<sub>b</sub> (°C/m)', 'normal fp (°C)', 'K<sub>f</sub> (°C/m)'], [
        ['water', '100.0', '0.512', '0.0', '1.86'], ['benzene', '80.1', '2.53', '5.5', '5.12'], ['cyclohexane', '80.7', '2.79', '6.6', '20.0'],
        ['acetic acid', '117.9', '3.07', '16.6', '3.90'], ['camphor', '', '', '179.8', '37.7']])
    L += md('''
## 6. Osmotic pressure
**Osmosis** is the net flow of solvent through a semipermeable membrane from the more dilute side to the more concentrated side. The pressure needed to stop it is the **osmotic pressure**:

<p class="mono" style="text-align:center">Π = i M R T</p>

with R = 0.08206 L·atm/(mol·K). Osmotic pressures are large even for dilute solutions, so osmometry is the best way to find the molar mass of proteins and polymers. Red blood cells in pure water swell and burst (hypotonic surroundings); in concentrated salt they shrivel (hypertonic); IV fluids are made **isotonic** (about 0.30 M particles). **Reverse osmosis** pushes water the other way by applying more than Π, which desalinates seawater.
''')
    L += fig(fig_osmosis(), '**Figure 4.** The dashed yellow line is the membrane: water passes, solute does not. Water moves toward the solution until the extra height of liquid pushes back with a pressure equal to Π.')
    L += md('''
## 7. Finding molar mass from a colligative property
Measure ΔT_{f}, ΔT_{b} or Π, solve for molality or molarity, convert to moles of solute, then divide the mass of solute by those moles. Freezing-point depression in a solvent with a large K_{f} (camphor, cyclohexane) gives a big, easy-to-measure ΔT.

## 8. Colloids
A **colloid** has dispersed particles of 1 to 1000 nm: bigger than molecules but too small to settle. Examples are milk (emulsion), fog (aerosol), gelatin (gel) and whipped cream (foam). Colloids scatter a light beam (the **Tyndall effect**), which true solutions do not.
''')
    ex_reset()
    L += ex('Molality and mole fraction', 'A solution contains 25.0 g of ethylene glycol (C_{2}H_{6}O_{2}, 62.07 g/mol) in 200.0 g of water. Find the molality and the mole fraction of glycol.',
            'n(glycol) = 25.0/62.07 = 0.4028 mol. m = 0.4028/0.2000 kg = **2.01 m**. n(water) = 200.0/18.02 = 11.10 mol; X = 0.4028/(0.4028 + 11.10) = **0.0350**.')
    L += ex('Molarity to molality', 'A 2.00 M NaCl solution has density 1.08 g/mL. Find its molality.',
            'Take 1.000 L: mass of solution 1080 g; NaCl is 2.00 × 58.44 = 116.9 g; water = 963 g. m = 2.00/0.963 = **2.08 m**.')
    L += ex('Freezing point of a salt solution', 'Estimate the freezing point of 0.150 m CaCl_{2}(aq).',
            'i = 3 (Ca^{2+} + 2 Cl^{−}). ΔT_{f} = 3 × 1.86 × 0.150 = 0.837 °C, so the solution freezes at about **−0.84 °C** (slightly higher in reality because of ion pairing).')
    L += ex('Molar mass by osmotic pressure', '0.500 g of a protein in 100.0 mL of solution has Π = 3.82 torr at 25 °C. Find the molar mass.',
            'Π = 3.82/760 = 5.03 × 10^{−3} atm. M = Π/RT = 5.03 × 10^{−3}/(0.08206 × 298.15) = 2.05 × 10^{−4} mol/L; in 0.1000 L: 2.05 × 10^{−5} mol. Molar mass = 0.500/2.05 × 10^{−5} = **2.43 × 10^{4} g/mol**.')
    L += ex('Raoult\'s law with two volatile liquids', 'At 25 °C, P°(benzene) = 95.1 torr and P°(toluene) = 28.4 torr. What is the vapor pressure of a solution with X_{benzene} = 0.400, and what is the mole fraction of benzene in the vapor?',
            'P_{B} = 0.400 × 95.1 = 38.0 torr; P_{T} = 0.600 × 28.4 = 17.0 torr; total **55.1 torr**. In the vapor, X_{B} = 38.0/55.1 = **0.690**, much richer in benzene.')
    L += md('''
## 9. Common mistakes
- Dividing by liters of solution for molality (it is kilograms of **solvent**) or by kilograms for molarity.
- Forgetting the van 't Hoff factor for ionic solutes, or using i = 2 for CaCl_{2}.
- Reporting ΔT as the new freezing point. The freezing point is T°_{f} − ΔT_{f}; the boiling point is T°_{b} + ΔT_{b}.
- Using °C in Π = iMRT; T must be in kelvins.
- Assuming higher temperature always raises solubility: gases (and a few salts) become less soluble.
- Using the solute's mole fraction in P = X P° for a nonvolatile solute; it is the solvent's mole fraction.

## 10. Check yourself
- Which is more soluble in hexane, I_{2} or KI? Why?
- Why does a lake's dissolved O_{2} drop in summer?
- Which freezes lowest: 0.10 m glucose, 0.10 m NaCl or 0.060 m CaCl_{2}?
- A cell is placed in a solution and shrivels. Is the solution hypertonic or hypotonic?
- How does the van 't Hoff factor of MgSO_{4} measured at 0.1 m compare with its ideal value?

## Summary
- ΔH<sub>soln</sub> balances lattice energy against hydration; like dissolves like; mixing always raises entropy.
- Solids are usually more soluble when hot; gases are less soluble when hot and more soluble under pressure (C = k<sub>H</sub>P).
- Concentration: M (mol/L solution), m (mol/kg solvent), X (mol fraction), mass %, ppm.
- Colligative properties depend on particle count: P = X<sub>solvent</sub>P°, ΔT<sub>b</sub> = iK<sub>b</sub>m, ΔT<sub>f</sub> = iK<sub>f</sub>m, Π = iMRT.
- Colligative data give molar masses; osmotic pressure is the most sensitive.
''')
    return L

CARDS = [
    ('Henry\'s law', 'C = k<sub>H</sub>P<sub>gas</sub>: gas solubility is proportional to its partial pressure'),
    ('Molality (m)', 'mol solute / kg solvent'),
    ('Molarity (M)', 'mol solute / L solution'),
    ('Raoult\'s law (nonvolatile solute)', 'P<sub>solution</sub> = X<sub>solvent</sub> P°<sub>solvent</sub>'),
    ('Freezing-point depression', 'ΔT<sub>f</sub> = i K<sub>f</sub> m (water K<sub>f</sub> = 1.86 °C/m)'),
    ('Boiling-point elevation', 'ΔT<sub>b</sub> = i K<sub>b</sub> m (water K<sub>b</sub> = 0.512 °C/m)'),
    ('Osmotic pressure', 'Π = i M R T (R = 0.08206 L·atm/(mol·K), T in K)'),
    ('van \'t Hoff factor i', 'Particles per formula unit: glucose 1, NaCl 2, CaCl<sub>2</sub> 3, AlCl<sub>3</sub> 4'),
    ('Colligative property', 'Depends on the number of solute particles, not their identity'),
    ('Effect of temperature on gas solubility', 'Gases are less soluble in warmer water'),
    ('Supersaturated solution', 'Holds more solute than at equilibrium; a seed crystal triggers crystallization'),
    ('Tyndall effect', 'Colloids scatter a light beam; true solutions do not'),
    ('Isotonic', 'Same osmotic pressure as the cell (about 0.30 M particles for blood)'),
]

def nm_of(f): return cf(f)

def bank(B, n):
    def conc(r):
        name, f, i = r.choice(SOLUTES); M = mm(f); k = r.choice(['M', 'm', 'X', 'pct', 'ppm', 'mass'])
        g = round(r.uniform(2, 60), 2)
        if k == 'M':
            V = r.choice([100.0, 250.0, 500.0, 750.0, 1000.0, 200.0]); v = g / M / (V / 1000)
            return fill('%.2f g of %s (%s) is dissolved in enough water to make %.1f mL of solution. What is the molarity?' % (g, name, cf(f), V), [repr(v)], 'n = %.2f/%.2f = %s mol; M = n/V = %s M.' % (g, M, sig(g / M, 4), sig(v, 3)), tol=0.01)
        if k == 'm':
            W = round(r.uniform(100, 900), 1); v = g / M / (W / 1000)
            return fill('%.2f g of %s (%s) is dissolved in %.1f g of water. What is the molality?' % (g, name, cf(f), W), [repr(v)], 'n = %s mol; m = n/kg solvent = %s/%.4f = %s m.' % (sig(g / M, 4), sig(g / M, 4), W / 1000, sig(v, 3)), tol=0.01)
        if k == 'X':
            W = round(r.uniform(50, 500), 1); ns = g / M; nw = W / 18.015; v = ns / (ns + nw)
            return fill('What is the mole fraction of %s in a solution of %.2f g %s in %.1f g of water?' % (name, g, cf(f), W), [repr(v)], 'n(solute) = %s, n(water) = %s; X = %s.' % (sig(ns, 4), sig(nw, 4), sig(v, 3)), tol=0.01)
        if k == 'pct':
            W = round(r.uniform(50, 500), 1); v = g / (g + W) * 100
            return fill('What is the mass percent of %s in a solution of %.2f g %s dissolved in %.1f g of water?' % (name, g, cf(f), W), [repr(v)], 'mass %% = %.2f/(%.2f + %.1f) × 100 = %s%%.' % (g, g, W, sig(v, 3)), tol=0.01)
        if k == 'ppm':
            mg = round(r.uniform(0.5, 30), 2); kg = round(r.uniform(0.5, 5), 2); v = mg / 1000 / (kg * 1000) * 1e6
            return fill('A %.2f kg water sample contains %.2f mg of dissolved lead. What is the concentration in ppm (by mass)?' % (kg, mg), [repr(v)], 'ppm = (g solute / g solution) × 10<sup>6</sup> = (%.5f/%.0f) × 10<sup>6</sup> = %s ppm. (1 ppm ≈ 1 mg/kg.)' % (mg / 1000, kg * 1000, sig(v, 3)), tol=0.01)
        Mol = round(r.uniform(0.05, 2.5), 3); V = r.choice([100.0, 250.0, 500.0, 50.0]); v = Mol * V / 1000 * M
        return fill('What mass (g) of %s (%s) is needed to make %.1f mL of %.3f M solution?' % (name, cf(f), V, Mol), [repr(v)], 'n = %.3f × %.4f = %s mol; mass = n × %.2f = %s g.' % (Mol, V / 1000, sig(Mol * V / 1000, 4), M, sig(v, 3)), tol=0.01)
    B.add('g11_conc', n, 'Concentration units', conc, 60)['rush'] = True

    def convert(r):
        name, f, i = r.choice([s for s in SOLUTES if s[1] in ('NaCl', 'KBr', 'C6H12O6', 'C12H22O11', 'CaCl2', 'KNO3', 'C2H6O2', 'CH4N2O')]); M = mm(f)
        Mol = round(r.uniform(0.5, 3.0), 2); d = round(1 + Mol * M / 1000 * r.uniform(0.55, 0.7), 3)
        msol = d * 1000; msolute = Mol * M; mw = msol - msolute; v = Mol / (mw / 1000)
        if r.random() < .6:
            return fill('A %.2f M aqueous %s (%s) solution has a density of %.3f g/mL. What is its molality?' % (Mol, name, cf(f), d), [repr(v)],
                        'Take 1.000 L: solution %.0f g, solute %.2f × %.2f = %.1f g, water %.1f g. m = %.2f/%.4f = %s m.' % (msol, Mol, M, msolute, mw, Mol, mw / 1000, sig(v, 3)), tol=0.01)
        X = Mol / (Mol + mw / 18.015)
        return fill('A %.2f M aqueous %s (%s) solution has a density of %.3f g/mL. What is the mole fraction of the solute?' % (Mol, name, cf(f), d), [repr(X)],
                    'Per liter: %.2f mol solute; water = %.0f − %.1f = %.1f g = %s mol. X = %s.' % (Mol, msol, msolute, mw, sig(mw / 18.015, 4), sig(X, 3)), tol=0.01)
    B.add('g11_convert', n, 'Converting concentration units', convert, 40, lv=2)

    DIS = [('I₂', 'hexane', 'water', 'Nonpolar I<sub>2</sub> dissolves in nonpolar hexane.'), ('KCl', 'water', 'hexane', 'Ionic solids need a polar solvent to supply ion–dipole forces.'),
           ('naphthalene (C₁₀H₈)', 'benzene', 'water', 'A nonpolar hydrocarbon dissolves in a nonpolar solvent.'), ('glucose', 'water', 'carbon tetrachloride', 'Glucose has many O–H groups that hydrogen-bond to water.'),
           ('motor oil', 'hexane', 'water', 'Long hydrocarbons are nonpolar.'), ('ethanol', 'water', 'it is equally insoluble in both', 'Ethanol is miscible with water: both hydrogen-bond.'),
           ('CH₃OH', 'water', 'octane', 'Small alcohols hydrogen-bond with water.'), ('Br₂', 'CCl₄', 'water', 'Nonpolar Br<sub>2</sub> prefers nonpolar CCl<sub>4</sub>.'),
           ('NaNO₃', 'water', 'benzene', 'Ionic compound, polar solvent.'), ('vitamin A (mostly hydrocarbon)', 'fat (nonpolar)', 'water', 'Fat-soluble vitamins are largely nonpolar; vitamin C, with many OH groups, is water-soluble.')]
    WS = [('CH₃OH', 'C₄H₉OH', 'C₈H₁₇OH'), ('CH₃COOH', 'C₅H₁₁COOH', 'C₉H₁₉COOH'), ('HOCH₂CH₂OH', 'CH₃CH₂CH₂OH', 'CH₃CH₂CH₂CH₃')]
    def dissolve(r):
        if r.random() < .7:
            sol, good, bad, e = r.choice(DIS)
            return mc('In which solvent is %s more soluble?' % sol, good, [bad, 'it is equally soluble in both', 'neither: it reacts with both'], e)
        a = r.choice(WS)
        return mc('Which is most soluble in water?', a[0], list(a[1:]) + ['all are equally soluble'], 'The more of the molecule that is polar (OH groups) relative to its hydrocarbon chain, the more soluble it is in water.')
    B.add('g11_dissolve', n, 'Like dissolves like', dissolve, 22)

    def henry(r):
        g = r.choice(list(HENRY)); k = HENRY[g]; P = round(r.uniform(0.2, 5), 2); k2 = r.choice(['C', 'P', 'air', 'ratio'])
        if k2 == 'C':
            v = k * P; return fill('The Henry\'s-law constant for %s in water at 25 °C is %s mol/(L·atm). What is its solubility (M) at a partial pressure of %.2f atm?' % (g, sig(k, 2), P), [repr(v)], 'C = k<sub>H</sub>P = %s × %.2f = %s M.' % (sig(k, 2), P, sig(v, 3)), tol=0.02)
        if k2 == 'P':
            C = round(k * r.uniform(0.3, 4), 6); v = C / k
            return fill('What partial pressure (atm) of %s is needed to dissolve %s M of it in water at 25 °C? (k<sub>H</sub> = %s mol/(L·atm))' % (g, sig(C, 3), sig(k, 2)), [repr(v)], 'P = C/k<sub>H</sub> = %s atm.' % sig(v, 3), tol=0.02)
        if k2 == 'air':
            frac = {'O₂': 0.21, 'N₂': 0.78, 'CO₂': 0.00042, 'He': 5.2e-6}[g]
            if g == 'He': return None
            v = k * frac
            return fill('Air is %s%% %s by moles. What is the solubility (M) of %s in water exposed to air at 1.00 atm and 25 °C? (k<sub>H</sub> = %s mol/(L·atm))' % (sigp(frac * 100, 2), g, g, sig(k, 2)), [repr(v)],
                        'P<sub>%s</sub> = %s atm; C = %s × %s = %s M.' % (g, sigp(frac, 2), sig(k, 2), sigp(frac, 2), sig(v, 3)), tol=0.03)
        f = r.choice([2, 3, 4, 0.5]); return mc('If the partial pressure of %s above water is multiplied by %g at constant temperature, its solubility' % (g, f), 'is multiplied by %g' % f, ['is multiplied by %g' % (f * f), 'does not change', 'is divided by %g' % f], 'Henry\'s law: C ∝ P.')
    B.add('g11_henry', n, 'Henry\'s law', henry, 36)

    def raoult(r):
        k = r.choice(['nv', 'nv', 'two', 'drop'])
        if k == 'two':
            A = [('benzene', 95.1), ('toluene', 28.4), ('hexane', 151.0), ('heptane', 45.8), ('acetone', 230.0), ('ethanol', 59.0)]
            a, b = r.sample(A, 2); X = round(r.uniform(0.1, 0.9), 2); Pa = X * a[1]; Pb = (1 - X) * b[1]; P = Pa + Pb
            if r.random() < .5:
                return fill('At 25 °C, P°(%s) = %.1f torr and P°(%s) = %.1f torr. What is the total vapor pressure (torr) of an ideal solution with X<sub>%s</sub> = %.2f?' % (a[0], a[1], b[0], b[1], a[0], X), [repr(P)],
                            'P = %.2f × %.1f + %.2f × %.1f = %.1f + %.1f = %s torr.' % (X, a[1], 1 - X, b[1], Pa, Pb, sig(P, 3)), tol=0.01)
            return fill('At 25 °C, P°(%s) = %.1f torr and P°(%s) = %.1f torr. For an ideal solution with X<sub>%s</sub> = %.2f, what is the mole fraction of %s in the vapor?' % (a[0], a[1], b[0], b[1], a[0], X, a[0]), [repr(Pa / P)],
                        'P<sub>A</sub> = %.1f, P<sub>B</sub> = %.1f torr; y<sub>A</sub> = P<sub>A</sub>/P = %s.' % (Pa, Pb, sig(Pa / P, 3)), tol=0.01)
        name, f, i = r.choice([s for s in SOLUTES if s[2] == 1 and s[1] != 'CH3OH']); M = mm(f)
        g = round(r.uniform(10, 120), 1); W = round(r.uniform(100, 500), 1); T = r.choice([(25, 23.76), (30, 31.82), (50, 92.5), (80, 355.1), (100, 760.0)])
        ns, nw = g / M, W / 18.015; X = nw / (ns + nw); P = X * T[1]
        if k == 'drop':
            return fill('By how many torr does dissolving %.1f g of %s (%s) in %.1f g of water lower the vapor pressure at %d °C? (P°<sub>water</sub> = %.2f torr)' % (g, name, cf(f), W, T[0], T[1]), [repr(T[1] - P)],
                        'X<sub>solute</sub> = %s/(%s + %s) = %s; ΔP = X<sub>solute</sub>P° = %s torr.' % (sig(ns, 3), sig(ns, 3), sig(nw, 4), sig(1 - X, 3), sig(T[1] - P, 3)), tol=0.02)
        return fill('What is the vapor pressure (torr) at %d °C of a solution of %.1f g %s (%s, nonvolatile) in %.1f g of water? (P°<sub>water</sub> = %.2f torr)' % (T[0], g, name, cf(f), W, T[1]), [repr(P)],
                    'X<sub>water</sub> = %s/(%s + %s) = %s; P = X<sub>water</sub>P° = %s torr.' % (sig(nw, 4), sig(nw, 4), sig(ns, 3), sig(X, 4), sig(P, 4)), tol=0.003)
    B.add('g11_raoult', n, 'Vapor pressure and Raoult\'s law', raoult, 44)

    def vh(r):
        k = r.choice(['i', 'i', 'low', 'high'])
        if k == 'i':
            name, f, i = r.choice(SOLUTES)
            return mc('What is the ideal van \'t Hoff factor of %s (%s)?' % (name, cf(f)), str(i), [str(x) for x in (1, 2, 3, 4, 5) if x != i], '%s gives %d particle%s per formula unit.' % (cf(f), i, '' if i == 1 else 's'), sort='num')
        while True:
            four = r.sample(SOLUTES, 4); ms = [r.choice([0.05, 0.10, 0.15, 0.20, 0.30]) for _ in four]
            eff = [s[2] * m for s, m in zip(four, ms)]
            if len(set(eff)) == 4: break
        lab = ['%s m %s' % (sigp(m, 2), cf(s[1])) for s, m in zip(four, ms)]
        j = eff.index(max(eff)) if k == 'low' else eff.index(max(eff))
        q = 'Which aqueous solution has the lowest freezing point?' if k == 'low' else 'Which aqueous solution has the highest boiling point?'
        return mc(q, lab[j], [l for t, l in enumerate(lab) if t != j], 'Compare i × m: ' + ', '.join('%s → %s' % (l, sigp(e_, 2)) for l, e_ in zip(lab, eff)) + '. The largest particle concentration changes the temperature most.')
    B.add('g11_vhoff', n, 'Particles in solution (van \'t Hoff factor)', vh, 50)['rush'] = True

    def bpfp(r):
        name, f, i = r.choice(SOLUTES); M = mm(f)
        sv = 'water' if i > 1 or r.random() < .6 else r.choice(['benzene', 'cyclohexane', 'acetic acid', 'carbon tetrachloride'])
        if i == 1 and f in ('CH3OH',) and sv != 'water': return None
        Kb, Kf, Tb, Tf = SOLV[sv]; g = round(r.uniform(5, 80), 1); W = round(r.uniform(100, 800), 1); m = g / M / (W / 1000)
        if sv != 'water': i = 1
        if r.random() < .5:
            v = Tf - i * Kf * m
            return fill('What is the freezing point (°C) of a solution of %.1f g %s (%s) in %.1f g of %s? (K<sub>f</sub> = %s °C/m, normal fp %s °C%s)' % (g, name, cf(f), W, sv, Kf, Tf, '; assume i = %d' % i if i > 1 else ''), [repr(v)],
                        'm = %s/%.4f = %s m; ΔT<sub>f</sub> = %d × %s × %s = %s °C; fp = %s °C.' % (sig(g / M, 4), W / 1000, sig(m, 3), i, Kf, sig(m, 3), sig(i * Kf * m, 3), sigp(v, 4)), tol=None if abs(v) > 1 else None)
        v = Tb + i * Kb * m
        return fill('What is the boiling point (°C) of a solution of %.1f g %s (%s) in %.1f g of %s? (K<sub>b</sub> = %s °C/m, normal bp %s °C%s)' % (g, name, cf(f), W, sv, Kb, Tb, '; assume i = %d' % i if i > 1 else ''), [repr(v)],
                    'm = %s m; ΔT<sub>b</sub> = %d × %s × %s = %s °C; bp = %s °C.' % (sig(m, 3), i, Kb, sig(m, 3), sig(i * Kb * m, 3), sigp(v, 4)))
    def bpfp2(r):
        q = bpfp(r)
        if q is None: return None
        v = float(q['a'][0]); q['a'][0] = '%.*f' % (3 if abs(v) < 1 else 2, v); q['tol'] = 0.02 / max(abs(v), 0.05) if abs(v) < 10 else 0.0006 if abs(v) < 130 else 0.0004
        return q
    B.add('g11_bpfp', n, 'Freezing-point depression and boiling-point elevation', bpfp2, 50)['rush'] = True

    def molar(r):
        name, f, i = r.choice([s for s in SOLUTES if s[2] == 1]); M = mm(f); k = r.choice(['fp', 'fp', 'bp', 'osm'])
        g = round(r.uniform(1, 15), 3)
        if k in ('fp', 'bp'):
            sv = r.choice(['water', 'benzene', 'cyclohexane', 'camphor'] if k == 'fp' else ['water', 'benzene', 'carbon tetrachloride'])
            Kb, Kf, Tb, Tf = SOLV[sv]; K = Kf if k == 'fp' else Kb; W = round(r.uniform(50, 300), 1); dT = round(K * g / M / (W / 1000), 3)
            if dT < 0.05: return None
            Mc = g / (dT / K * W / 1000)
            word = 'lowers the freezing point of' if k == 'fp' else 'raises the boiling point of'
            return fill('%.3f g of an unknown nonelectrolyte dissolved in %.1f g of %s %s the solvent by %.3f °C (K<sub>%s</sub> = %s °C/m). What is the molar mass (g/mol)?' % (g, W, sv, word, dT, 'f' if k == 'fp' else 'b', K), [repr(Mc)],
                        'm = ΔT/K = %s m; n = m × kg = %s mol; M = %.3f g/n = %s g/mol.' % (sig(dT / K, 4), sig(dT / K * W / 1000, 4), g, sig(Mc, 3)), tol=0.015)
        g = round(r.uniform(0.05, 2), 3); Mx = r.choice([5000, 12000, 25000, 48000, 66000, 150000, 340]); V = r.choice([10.0, 25.0, 50.0, 100.0]); T = 298.15
        Pi = g / Mx / (V / 1000) * 0.08206 * T * 760
        return fill('A solution of %.3f g of a nonelectrolyte in %.1f mL of solution has an osmotic pressure of %s torr at 25 °C. What is the molar mass (g/mol)?' % (g, V, sigp(Pi, 3)), [repr(Mx)],
                    'Π = %s atm; M = Π/RT = %s mol/L; n = %s mol; molar mass = %s g/mol.' % (sig(Pi / 760, 3), sig(Pi / 760 / 0.08206 / T, 3), sig(Pi / 760 / 0.08206 / T * V / 1000, 3), sig(Mx, 3)), tol=0.02)
    B.add('g11_molar', n, 'Molar mass from colligative properties', molar, 44, lv=2)

    def osm(r):
        name, f, i = r.choice(SOLUTES); Mol = round(r.uniform(0.005, 0.5), 3); t = r.choice([20, 25, 37]); T = t + 273.15
        v = i * Mol * 0.08206 * T
        if r.random() < .3:
            return mc('Red blood cells (about 0.30 M particles inside) are placed in %s M %s. What happens?' % (sigp(Mol * 2, 2), cf(f)),
                      *({True: ('They shrivel (the solution is hypertonic)', ['They swell and may burst', 'Nothing: the solution is isotonic', 'They dissolve']),
                         False: ('They swell and may burst (the solution is hypotonic)', ['They shrivel', 'Nothing: the solution is isotonic', 'They dissolve'])}[i * Mol * 2 > 0.33]),
                      'Particle concentration outside = %d × %s = %s M. Water moves toward the side with more particles.' % (i, sigp(Mol * 2, 2), sigp(i * Mol * 2, 2))) if abs(i * Mol * 2 - 0.30) > 0.04 else None
        return fill('What is the osmotic pressure (atm) of %s M %s (%s) at %d °C?%s' % (sigp(Mol, 3), name, cf(f), t, ' Assume i = %d.' % i if i > 1 else ''), [repr(v)],
                    'Π = iMRT = %d × %s × 0.08206 × %.2f = %s atm.' % (i, sigp(Mol, 3), T, sig(v, 3)), tol=0.01)
    B.add('g11_osm', n, 'Osmotic pressure', osm, 40)

    CQ = [('How does the solubility of most gases in water change as temperature rises?', 'It decreases', ['It increases', 'It does not change', 'It increases, then decreases'], 'Gas molecules escape more easily from warmer water.'),
          ('Dissolving NH₄NO₃ in water makes the water cold. ΔH(soln) is', 'positive (endothermic)', ['negative (exothermic)', 'zero', 'impossible to tell'], 'Heat is absorbed from the surroundings, so the water cools. The process is driven by entropy.'),
          ('A single crystal of sodium acetate is added to a sodium acetate solution and a large mass of crystals forms at once. The solution was', 'supersaturated', ['saturated', 'unsaturated', 'a colloid'], 'Only a supersaturated solution deposits solute when seeded.'),
          ('Which is a colligative property?', 'osmotic pressure', ['color', 'density', 'viscosity'], 'Colligative properties depend on the number of solute particles: vapor-pressure lowering, ΔT<sub>b</sub>, ΔT<sub>f</sub> and Π.'),
          ('Why is salt spread on icy roads?', 'Dissolved ions lower the freezing point of water', ['Salt reacts exothermically with ice', 'Salt raises the boiling point', 'Salt absorbs sunlight'], 'Freezing-point depression: brine stays liquid below 0 °C.'),
          ('A beam of light is visible as it passes through a liquid but no particles settle out. The liquid is most likely', 'a colloid', ['a true solution', 'a pure substance', 'a suspension that is settling'], 'The Tyndall effect identifies colloids.'),
          ('Why do measured van \'t Hoff factors fall below the ideal values for concentrated salt solutions?', 'Some oppositely charged ions pair up and move as one particle', ['Salts do not dissolve completely', 'Water molecules break apart', 'Ions evaporate'], 'Ion pairing reduces the number of independent particles.'),
          ('Reverse osmosis desalinates seawater by', 'applying pressure greater than the osmotic pressure on the seawater side', ['boiling the seawater', 'adding more salt to the fresh side', 'freezing the seawater'], 'Pushing harder than Π forces water out through the membrane.'),
          ('Which technique gives the most precise molar mass for a protein?', 'osmotic pressure', ['freezing-point depression', 'boiling-point elevation', 'vapor-pressure lowering'], 'Π is large even for tiny molar concentrations.'),
          ('Opening a bottle of soda releases bubbles because', 'the CO₂ partial pressure above the liquid drops, so less CO₂ can stay dissolved', ['the temperature suddenly rises', 'CO₂ reacts with air', 'water evaporates rapidly'], 'Henry\'s law: C = k<sub>H</sub>P.'),
          ('A solution of two liquids has a lower vapor pressure than Raoult\'s law predicts. The solute–solvent attractions are', 'stronger than in the pure liquids', ['weaker than in the pure liquids', 'the same as in the pure liquids', 'absent'], 'Stronger attractions hold molecules in the liquid: a negative deviation.'),
          ('In fractional distillation of a benzene–toluene mixture, the first vapor is richer in', 'benzene, the more volatile component', ['toluene', 'neither: it matches the liquid', 'whichever has the larger mole fraction'], 'The more volatile component has the larger P°, so it is enriched in the vapor.')]
    def concept(r):
        s_, a, w, e = r.choice(CQ); return mc(s_, a, w, e)
    B.add('g11_concept', n, 'Solutions: concepts', concept, 12)

RANK = []
def _r():
    r = random.Random(111)
    tries = 0
    while len(RANK) < 14 and tries < 500:
        tries += 1
        four = r.sample(SOLUTES, 4); ms = [r.choice([0.05, 0.10, 0.15, 0.20, 0.30]) for _ in four]
        eff = [s[2] * m for s, m in zip(four, ms)]
        if len(set(round(e, 3) for e in eff)) < 4: continue
        o = sorted(zip(four, ms, eff), key=lambda x: x[2])
        RANK.append(rank('misc', 'Order these aqueous solutions from highest to lowest freezing point.', ['%s m %s' % (sigp(m, 2), cf(s[1])) for s, m, e_ in o],
                         'Freezing point falls as i × m rises: ' + ' < '.join('%s' % sigp(e_, 2) for s, m, e_ in o) + ' m particles.', r))
    for _ in range(4):
        RANK.append(rank('misc', 'Order by solubility in water, most soluble first.', ['CH₃OH', 'CH₃CH₂CH₂CH₂OH', 'CH₃(CH₂)₆CH₂OH', 'CH₃(CH₂)₆CH₃'], 'The longer the nonpolar chain, the lower the water solubility; octane has no OH at all.', r))
_r()
