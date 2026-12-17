from common import *
from chem import mm, AW, NAME
import math, random

CH = dict(n=10, short='Liquids & Solids', title='Intermolecular Forces, Liquids and Solids', color='#22d3ee')

# substance, strongest IMF, bp (°C), forces list
IMF = [('CH4', 'dispersion', -162), ('C2H6', 'dispersion', -89), ('C3H8', 'dispersion', -42), ('C4H10', 'dispersion', -1), ('C5H12', 'dispersion', 36), ('C8H18', 'dispersion', 126), ('CCl4', 'dispersion', 77),
       ('Cl2', 'dispersion', -34), ('Br2', 'dispersion', 59), ('I2', 'dispersion', 184), ('F2', 'dispersion', -188), ('N2', 'dispersion', -196), ('O2', 'dispersion', -183), ('CO2', 'dispersion', -78), ('He', 'dispersion', -269), ('Ar', 'dispersion', -186), ('Xe', 'dispersion', -108),
       ('HCl', 'dipole–dipole', -85), ('HBr', 'dipole–dipole', -67), ('HI', 'dipole–dipole', -35), ('H2S', 'dipole–dipole', -60), ('CH3Cl', 'dipole–dipole', -24), ('CH2Cl2', 'dipole–dipole', 40), ('CHCl3', 'dipole–dipole', 61), ('CH3OCH3', 'dipole–dipole', -24), ('CH3CHO', 'dipole–dipole', 20), ('CH3COCH3', 'dipole–dipole', 56), ('SO2', 'dipole–dipole', -10), ('PH3', 'dipole–dipole', -88),
       ('H2O', 'hydrogen bonding', 100), ('NH3', 'hydrogen bonding', -33), ('HF', 'hydrogen bonding', 20), ('CH3OH', 'hydrogen bonding', 65), ('C2H5OH', 'hydrogen bonding', 78), ('CH3NH2', 'hydrogen bonding', -6), ('CH3COOH', 'hydrogen bonding', 118), ('H2O2', 'hydrogen bonding', 150), ('C3H7OH', 'hydrogen bonding', 97)]
BP = {x[0]: x[2] for x in IMF}
VAP = [('water', 40.7, 100.0), ('ethanol', 38.6, 78.4), ('diethyl ether', 26.5, 34.6), ('benzene', 30.7, 80.1), ('acetone', 29.1, 56.1), ('methanol', 35.2, 64.7), ('hexane', 28.9, 68.7)]
CELL = {'simple cubic': (1, 6, 0.524), 'body-centered cubic': (2, 8, 0.680), 'face-centered cubic': (4, 12, 0.740)}
METALS = [('Po', 'simple cubic', 335.9), ('Fe', 'body-centered cubic', 286.7), ('Na', 'body-centered cubic', 429.1), ('Cr', 'body-centered cubic', 288.5), ('W', 'body-centered cubic', 316.5), ('K', 'body-centered cubic', 532.8),
          ('Cu', 'face-centered cubic', 361.5), ('Al', 'face-centered cubic', 404.9), ('Ag', 'face-centered cubic', 408.6), ('Au', 'face-centered cubic', 407.8), ('Ni', 'face-centered cubic', 352.4), ('Pb', 'face-centered cubic', 495.0), ('Pt', 'face-centered cubic', 392.4)]
SOLIDS = [('ice (H₂O)', 'molecular'), ('dry ice (CO₂)', 'molecular'), ('sucrose', 'molecular'), ('I₂', 'molecular'), ('naphthalene', 'molecular'), ('solid argon', 'molecular'), ('P₄', 'molecular'),
          ('diamond', 'covalent network'), ('quartz (SiO₂)', 'covalent network'), ('graphite', 'covalent network'), ('silicon carbide (SiC)', 'covalent network'), ('boron nitride', 'covalent network'),
          ('NaCl', 'ionic'), ('CaF₂', 'ionic'), ('MgO', 'ionic'), ('KNO₃', 'ionic'), ('CaCO₃', 'ionic'),
          ('copper', 'metallic'), ('iron', 'metallic'), ('sodium', 'metallic'), ('brass', 'metallic'), ('gold', 'metallic')]
SPROP = {'molecular': 'soft, low melting point, nonconducting', 'covalent network': 'very hard, very high melting point, usually nonconducting', 'ionic': 'hard and brittle, high melting point, conducts only when molten or dissolved', 'metallic': 'malleable and ductile, wide range of melting points, conducts as a solid'}

def fig_imf():
    s = txt(20, 22, 'Intermolecular forces, weakest to strongest', 'ti', 'start')
    def mol(x, y, d='δ+', e='δ−', w=70, col1='#38bdf8', col2='#fb7185'):
        return rect(x, y - 14, w, 28, 'none', 'currentColor', ' rx="14" style="opacity:.6"') + txt(x + 16, y + 4, d, 'sm') + txt(x + w - 16, y + 4, e, 'sm')
    # dispersion
    s += rect(30, 50, 60, 36, 'rgba(56,189,248,.12)', '#38bdf8', ' rx="18"') + rect(100, 50, 60, 36, 'rgba(56,189,248,.12)', '#38bdf8', ' rx="18"')
    s += txt(45, 72, 'δ−', 'sm') + txt(75, 72, 'δ+', 'sm') + txt(115, 72, 'δ−', 'sm') + txt(145, 72, 'δ+', 'sm') + txt(95, 108, 'dispersion (all molecules)', 'sm') + txt(95, 124, 'temporary dipoles', 'sm')
    # dipole-dipole
    s += txt(245, 72, 'δ+ H–Cl δ−', 'sm') + txt(365, 72, 'δ+ H–Cl δ−', 'sm') + ln(282, 68, 328, 68, 'b2', ' style="stroke-dasharray:2 3"') + txt(305, 108, 'dipole–dipole', 'sm') + txt(305, 124, 'polar molecules', 'sm')
    # H-bond: water O ... H-O of a second water
    s += ln(474, 68, 458, 54, 'b2') + ln(474, 76, 458, 90, 'b2') + txt(452, 52, 'H', 'sm') + txt(452, 98, 'H', 'sm') + txt(478, 76, 'O', '')
    s += ln(490, 72, 520, 72, 'b2', ' style="stroke-dasharray:2 3;stroke:#fbbf24"') + txt(528, 76, 'H', '') + ln(536, 72, 552, 72, 'b2') + txt(560, 76, 'O', '') + ln(566, 66, 580, 52, 'b2') + txt(586, 50, 'H', 'sm')
    s += txt(505, 108, 'hydrogen bond', 'sm') + txt(505, 124, 'H on N, O or F ··· N, O or F', 'sm')
    s += arrow(40, 150, 600, 150, 'b2', '#fbbf24', 8) + txt(320, 170, 'typical strength: dispersion 0.1–10, dipole 5–25, H-bond 10–40 kJ/mol; ion–dipole and ionic bonds are stronger still', 'sm')
    return svg(640, 182, 'Types of intermolecular forces', s)

def fig_heating():
    p = Plot(70, 40, 500, 160, (0, 780), (-40, 140))
    p.axes('heat added (kJ per mole of H₂O)', 'temperature (°C)', yt=(-25, 0, 50, 100, 125))
    pts = [(0, -25), (0.9, 0), (6.9, 0), (14.4, 100), (55.1, 100), (56.0, 125)]
    sc = 780 / 56.0
    p.poly([(x * sc, y) for x, y in pts], '#22d3ee')
    s = txt(20, 24, 'Heating curve of water (1 mol, −25 °C to 125 °C)', 'ti', 'start') + p.s
    for (x, y, t, dx, dy) in [(0.45, -12, 'A', 10, 4), (3.9, 0, 'B', 0, -8), (10.65, 50, 'C', -12, 0), (34.7, 100, 'D', 0, -8), (55.5, 112, 'E', -12, 0)]:
        s += txt(p.X(x * sc) + dx, p.Y(y) + dy, t, 'sm b')
    for i, t in enumerate(['A  ice warms (−25 → 0 °C): 0.9 kJ', 'B  melting at 0 °C: 6.0 kJ', 'C  water warms (0 → 100 °C): 7.5 kJ', 'D  boiling at 100 °C: 40.7 kJ', 'E  steam warms (100 → 125 °C): 0.9 kJ']):
        s += txt(p.X(270), p.Y(80) + i * 16, t, 'sm', 'start')
    s += txt(p.X(270), p.Y(80) + 5 * 16 + 4, 'temperature is constant on the flat (phase-change) segments', 'sm', 'start')
    return svg(620, 245, 'Heating curve of water', s)

def fig_vp():
    p = Plot(70, 40, 480, 160, (0, 110), (0, 900))
    p.axes('temperature (°C)', 'vapor pressure (torr)', xt=(0, 20, 40, 60, 80, 100), yt=(0, 200, 400, 600, 760))
    for nm, dh, bp, col in [('diethyl ether', 26.5, 34.6, '#fb7185'), ('ethanol', 38.6, 78.4, '#fbbf24'), ('water', 40.7, 100.0, '#38bdf8')]:
        f = lambda t, dh=dh, bp=bp: 760 * math.exp(-dh * 1000 / 8.314 * (1 / (t + 273.15) - 1 / (bp + 273.15)))
        p.curve(f, 0, 110, col, 220); p.dot(bp, 760, col)
        lt = {'diethyl ether': 13, 'ethanol': 61, 'water': 90}[nm]
        p.label(lt, f(lt), nm, 'sm', 'start', 8, 10)
    p.poly([(0, 760), (110, 760)], '#94a3b8', 1, '5 4')
    s = txt(20, 24, 'Vapor pressure rises steeply with temperature', 'ti', 'start') + p.s + txt(p.X(38), p.Y(760) + 14, '760 torr: normal boiling point', 'sm', 'start')
    return svg(620, 240, 'Vapor pressure curves', s)

def fig_phase():
    s = txt(20, 22, 'Phase diagrams (not to scale)', 'ti', 'start')
    for i, (nm, neg) in enumerate([('H₂O', True), ('CO₂', False)]):
        x0 = 60 + i * 300; y0 = 40; w, h = 240, 150
        s += ln(x0, y0 + h, x0 + w, y0 + h, 'ax') + ln(x0, y0, x0, y0 + h, 'ax') + txt(x0 + w / 2, y0 + h + 18, 'temperature', 'sm') + txt(x0 - 8, y0 + 10, 'P', 'sm', 'end')
        tx, ty = x0 + 80, y0 + 105
        s += path('M%d %d Q%d %d %d %d' % (x0 + 10, y0 + h - 2, tx - 30, ty + 20, tx, ty), 'b2')
        s += path('M%d %d Q%d %d %d %d' % (tx, ty, tx + 90, ty - 30, x0 + w - 20, y0 + 25), 'b2') + circ(x0 + w - 20, y0 + 25, 4, '#fbbf24', 'none')
        s += ln(tx, ty, tx - 12 if neg else tx + 30, y0 + 5, 'b2') + circ(tx, ty, 4, '#fb7185', 'none')
        s += txt(x0 + 35, y0 + 50, 'solid', 'sm') + txt(tx + 50, y0 + 60, 'liquid', 'sm') + txt(x0 + 175, y0 + 125, 'gas', 'sm')
        s += txt(tx + 8, ty + 18, 'triple point', 'sm', 'start') + txt(x0 + w - 20, y0 + 15, 'critical point', 'sm') + txt(x0 + w / 2, y0 + h + 36, nm + (': solid–liquid line tilts left' if neg else ': triple point above 1 atm'), 'sm')
    return svg(640, 235, 'Phase diagrams of water and carbon dioxide', s)

def fig_cells():
    s = txt(20, 22, 'Cubic unit cells', 'ti', 'start')
    def cube(x, y, a, extra):
        o = 0.35 * a; out = ''
        F = [(x, y + a), (x + a, y + a), (x + a, y), (x, y)]; Bk = [(px + o, py - o) for px, py in F]
        for P in (F, Bk): out += '<polygon points="%s" fill="none" style="stroke:currentColor;stroke-width:1.2;opacity:.6"/>' % ' '.join('%.1f,%.1f' % p for p in P)
        for p, q in zip(F, Bk): out += ln(p[0], p[1], q[0], q[1], 'b2', ' style="opacity:.6"')
        for p in F + Bk: out += circ(p[0], p[1], 6, '#38bdf8', 'none')
        out += extra(x, y, a, o)
        return out
    bcc = lambda x, y, a, o: circ(x + a / 2 + o / 2, y + a / 2 - o / 2, 9, '#fbbf24', 'none')
    def fcc(x, y, a, o):
        pts = [(x + a / 2, y + a / 2), (x + a / 2 + o, y + a / 2 - o), (x + o / 2, y + a / 2 - o / 2), (x + a + o / 2, y + a / 2 - o / 2), (x + a / 2 + o / 2, y - o / 2), (x + a / 2 + o / 2, y + a - o / 2)]
        return ''.join(circ(px, py, 7, '#fb7185', 'none') for px, py in pts)
    for i, (nm, ex, info) in enumerate([('simple cubic', lambda *a: '', '8 × ⅛ = 1 atom; CN 6; 52% filled'), ('body-centered cubic', bcc, '8 × ⅛ + 1 = 2 atoms; CN 8; 68%'), ('face-centered cubic', fcc, '8 × ⅛ + 6 × ½ = 4 atoms; CN 12; 74%')]):
        x = 50 + i * 205
        s += cube(x, 70, 100, ex) + txt(x + 65, 200, nm, 'sm') + txt(x + 65, 216, info, 'sm')
    return svg(640, 228, 'Simple, body-centered and face-centered cubic unit cells', s)

def lesson():
    L = md('''
Within a molecule, atoms are held by covalent bonds. Between molecules, much weaker attractions, **intermolecular forces** (IMFs), decide whether a substance is a gas, liquid or solid at room temperature, how high it boils, how fast it evaporates and what it dissolves in. This chapter sorts out the kinds of IMFs, applies them to the properties of liquids, phase changes and phase diagrams, and then looks at the structures of solids.

## 1. Kinds of intermolecular forces
- **London dispersion forces** act between all molecules. Electrons are always moving, so at any instant a molecule can have a temporary dipole, which induces dipoles in its neighbors. Dispersion grows with **polarizability**, which grows with the number of electrons (molar mass) and with surface contact: elongated pentane (bp 36 °C) beats compact neopentane (9.5 °C), though both are C_{5}H_{12}.
- **Dipole–dipole forces** act between polar molecules: the δ+ end of one attracts the δ− end of another.
- **Hydrogen bonds** are an especially strong dipole–dipole attraction between an H bonded to N, O or F and a lone pair on another N, O or F. The tiny, nearly bare proton gets very close to the lone pair.
- **Ion–dipole forces** act between ions and polar molecules, as when NaCl dissolves in water. They are the strongest of the group.
''')
    L += fig(fig_imf(), '**Figure 1.** Dispersion is present in every substance and often dominates for large molecules. Hydrogen bonds explain water\'s unusually high boiling point.')
    L += md('''
To compare boiling points: substances held by stronger IMFs need more energy to separate, so they boil higher. Compare molecules of **similar size** by the type of IMF (hydrogen bonding > dipole–dipole > dispersion only); compare molecules of the **same type** by size (more electrons, stronger dispersion). Size can win: I_{2} (nonpolar, bp 184 °C) boils far above HCl (polar, −85 °C). In the series H_{2}O (100 °C), H_{2}S (−60), H_{2}Se (−41), H_{2}Te (−2), water is the outlier because of hydrogen bonding.

## 2. Properties of liquids
- **Viscosity**, resistance to flow, rises with stronger IMFs and longer, tangling molecules, and falls as temperature rises. Glycerol is viscous; hexane is not.
- **Surface tension**, the energy needed to increase a liquid's surface, comes from molecules at the surface being pulled inward. Water's is high; insects can stand on it.
- **Capillary action** is the rise of a liquid in a narrow tube when its attraction to the walls (adhesion) exceeds its attraction to itself (cohesion). Water forms a concave meniscus in glass; mercury, with strong cohesion, forms a convex one.

## 3. Phase changes
Melting (fusion), vaporization and sublimation absorb energy (endothermic); freezing, condensation and deposition release it. Water's ΔH_{fus} is 6.01 kJ/mol and ΔH_{vap} is 40.7 kJ/mol; vaporizing takes much more energy because the molecules must be separated completely.

During a phase change, added heat breaks IMFs rather than speeding molecules up, so the temperature stays constant. A **heating curve** alternates sloped regions (q = mcΔT, using the specific heat of that phase) and flat regions (q = nΔH).
''')
    L += fig(fig_heating(), '**Figure 2.** Heating one mole of ice from −25 °C to steam at 125 °C. The longest segment by far is boiling.')
    L += md('''
## 4. Vapor pressure and boiling
In a closed container, molecules escape from a liquid until the rates of evaporation and condensation are equal; the pressure of the vapor at that **dynamic equilibrium** is the **vapor pressure**. Liquids with weak IMFs are **volatile** (high vapor pressure). Vapor pressure increases sharply with temperature, because more molecules have enough kinetic energy to escape.

A liquid **boils** when its vapor pressure equals the external pressure. The **normal boiling point** is the temperature where the vapor pressure is 1 atm. At high altitude, lower air pressure means water boils below 100 °C; a pressure cooker raises the boiling point.
''')
    L += fig(fig_vp(), '**Figure 3.** Ether has weaker IMFs than ethanol or water, so its vapor pressure is higher at every temperature and it reaches 760 torr first.')
    L += md('''
The **Clausius–Clapeyron equation** relates vapor pressure to temperature:

<p class="mono" style="text-align:center">ln(P_{2}/P_{1}) = (ΔH_{vap}/R)(1/T_{1} − 1/T_{2})</p>

with R = 8.314 J/(mol·K), ΔH_{vap} in J/mol and T in K. A plot of ln P against 1/T is a straight line with slope −ΔH_{vap}/R.

## 5. Phase diagrams
A **phase diagram** maps which phase is stable at each temperature and pressure. The lines are conditions where two phases coexist. At the **triple point** all three coexist. Beyond the **critical point** (critical temperature and pressure) liquid and gas become indistinguishable, a **supercritical fluid**; no pressure can liquefy a gas above its critical temperature.
''')
    L += fig(fig_phase(), '**Figure 4.** Water\'s solid–liquid line slopes left because ice is less dense than liquid water: squeezing ice can melt it. CO_{2}\'s triple point is at 5.1 atm, so at 1 atm dry ice sublimes instead of melting.')
    L += md('''
## 6. Types of solids
''')
    L += table(['Type', 'Particles', 'Held by', 'Typical properties', 'Examples'], [
        ['molecular', 'molecules or atoms', 'IMFs', SPROP['molecular'], 'ice, sugar, I_{2}, CO_{2}'],
        ['covalent network', 'atoms', 'covalent bonds throughout', SPROP['covalent network'], 'diamond, quartz, SiC (graphite conducts)'],
        ['ionic', 'cations and anions', 'electrostatic attraction', SPROP['ionic'], 'NaCl, MgO, CaCO_{3}'],
        ['metallic', 'metal cations in a sea of electrons', 'delocalized electrons', SPROP['metallic'], 'Cu, Fe, Na, alloys']])
    L += md('''
Crystalline solids have long-range order; **amorphous** solids such as glass and many plastics do not, so they soften over a range instead of melting sharply.

## 7. Unit cells
A crystal is built by repeating a small **unit cell** in three dimensions. For cubic metals:
''')
    L += fig(fig_cells(), '**Figure 5.** A corner atom is shared by 8 cells, an edge atom by 4, a face atom by 2; a body atom belongs to one cell. The coordination number (CN) is the number of nearest neighbors.')
    L += md('''
Relationships between the edge length a and atomic radius r: simple cubic a = 2r; body-centered cubic, atoms touch along the body diagonal, a√3 = 4r; face-centered cubic, atoms touch along the face diagonal, a√2 = 4r. The density of a crystal follows from one unit cell:

<p class="mono" style="text-align:center">d = (atoms per cell × M / N_{A}) / a^{3}</p>

Face-centered cubic and hexagonal close packing are the two ways to pack spheres most efficiently (74%).
''')
    L += ex('Ranking boiling points', 'Order CH_{3}CH_{2}OH, CH_{3}OCH_{3}, CH_{3}CH_{2}CH_{3} and CH_{3}CH_{2}CH_{2}CH_{2}OH by boiling point.',
            'Propane: dispersion only (−42 °C). Dimethyl ether: dipole–dipole (−24 °C). Ethanol: hydrogen bonding (78 °C). Butanol: hydrogen bonding and a bigger molecule (118 °C). Order: **propane < dimethyl ether < ethanol < butanol**.')
    L += ex('Heat along a heating curve', 'How much heat turns 50.0 g of ice at −10.0 °C into water at 25.0 °C? (c_{ice} 2.09, c_{water} 4.184 J/(g·°C); ΔH_{fus} 6.01 kJ/mol)',
            'Warm ice: 50.0 × 2.09 × 10.0 = 1.05 kJ. Melt: (50.0/18.02) × 6.01 = 16.7 kJ. Warm water: 50.0 × 4.184 × 25.0 = 5.23 kJ. Total **22.9 kJ**. Melting dominates.')
    L += ex('Clausius–Clapeyron', 'Ethanol\'s vapor pressure is 760 torr at 78.4 °C and ΔH_{vap} = 38.6 kJ/mol. Estimate its vapor pressure at 25.0 °C.',
            'ln(P_{2}/760) = (38,600/8.314)(1/351.55 − 1/298.15) = 4643 × (−5.095 × 10^{−4}) = −2.366. P_{2} = 760 × e^{−2.366} = **71 torr** (measured: 59 torr; ΔH_{vap} is not quite constant).')
    L += ex('Density from a unit cell', 'Copper is face-centered cubic with a = 361.5 pm. Calculate its density.',
            'Mass of 4 atoms: 4 × 63.55/6.022 × 10^{23} = 4.221 × 10^{−22} g. Volume: (361.5 × 10^{−10} cm)^{3} = 4.724 × 10^{−23} cm^{3}. d = **8.94 g/cm^{3}** (measured 8.96).')
    L += md('''
## 8. Common mistakes
- Thinking boiling breaks covalent bonds. Boiling water separates H_{2}O molecules; the O–H bonds stay intact.
- Claiming hydrogen bonding wherever there is H. The H must be bonded to N, O or F (CH_{4} and CH_{3}OCH_{3} have none).
- Ignoring dispersion forces: they are present in every substance and dominate for large molecules.
- Using °C in Clausius–Clapeyron or J vs kJ mismatches with R = 8.314.
- Counting a corner atom as a whole atom in a unit cell.
- Forgetting that temperature stays constant during a phase change.

## 9. Check yourself
- Which has the higher boiling point: Br_{2} or ICl (similar molar mass)? Why?
- What IMFs must be overcome to boil CH_{3}OH? To melt CO_{2}(s)?
- Why does a pressure cooker cook food faster?
- What phase is CO_{2} at −60 °C and 1 atm? At 31 °C and 80 atm?
- Silver is face-centered cubic with a = 408.6 pm. What is its atomic radius?

## Summary
- IMFs: dispersion (all, grows with size), dipole–dipole (polar), hydrogen bonding (H on N, O, F), ion–dipole.
- Stronger IMFs: higher boiling point, viscosity and surface tension; lower vapor pressure.
- Phase change at constant T: q = nΔH; within a phase q = mcΔT.
- Boiling: vapor pressure = external pressure. Clausius–Clapeyron: ln(P_{2}/P_{1}) = (ΔH_{vap}/R)(1/T_{1} − 1/T_{2}).
- Phase diagrams: triple point, critical point, supercritical fluid; water's negative melting slope.
- Solids: molecular, covalent network, ionic, metallic. Cubic cells hold 1, 2 or 4 atoms; d = (Z·M/N_{A})/a^{3}.
''')
    return L

CARDS = [
    ('London dispersion forces', 'Temporary dipoles; present in all molecules; increase with molar mass and surface area'),
    ('Hydrogen bonding requires', 'H bonded to N, O or F, attracted to a lone pair on N, O or F'),
    ('Normal boiling point', 'Temperature where vapor pressure = 1 atm'),
    ('Clausius–Clapeyron equation', 'ln(P<sub>2</sub>/P<sub>1</sub>) = (ΔH<sub>vap</sub>/R)(1/T<sub>1</sub> − 1/T<sub>2</sub>)'),
    ('ΔH<sub>fus</sub> and ΔH<sub>vap</sub> of water', '6.01 and 40.7 kJ/mol'),
    ('Triple point', 'T and P where solid, liquid and gas coexist'),
    ('Critical point', 'Above it, liquid and gas are indistinguishable (supercritical fluid)'),
    ('Why does ice float?', 'Hydrogen-bonded open lattice makes ice less dense than liquid water'),
    ('Atoms per cell: SC, BCC, FCC', '1, 2, 4'),
    ('Coordination numbers: SC, BCC, FCC', '6, 8, 12'),
    ('Covalent network solids', 'Very hard, very high melting: diamond, quartz, SiC'),
    ('Capillary rise happens when', 'Adhesion to the walls exceeds cohesion'),
    ('Sublimation', 'Solid → gas directly (dry ice at 1 atm)'),
]

def bank(B, n):
    def strongest(r):
        f, k, bp = r.choice(IMF)
        opts = ['dispersion', 'dipole–dipole', 'hydrogen bonding', 'ion–dipole']
        why = {'dispersion': 'Nonpolar molecule: only London dispersion forces.', 'dipole–dipole': 'Polar molecule without H on N, O or F: dipole–dipole (plus dispersion).', 'hydrogen bonding': 'H bonded to N, O or F: hydrogen bonding (plus dipole–dipole and dispersion).'}[k]
        return mc('What is the strongest intermolecular force in pure %s?' % cf(f), k, [o for o in opts if o != k], why)
    B.add('g10_imf', n, 'Identifying intermolecular forces', strongest, 38)['rush'] = True

    def bp(r):
        a, b = r.sample(IMF, 2)
        if abs(a[2] - b[2]) < 15: return None
        hi = a if a[2] > b[2] else b; lo = b if hi is a else a
        return mc('Which has the higher boiling point: %s or %s?' % (cf(a[0]), cf(b[0])), cf(hi[0]), [cf(lo[0]), 'They boil at the same temperature'],
                  '%s (%s, bp %d °C) vs %s (%s, bp %d °C). Compare IMF type for similar sizes; compare size within the same type.' % (cf(hi[0]), hi[1], hi[2], cf(lo[0]), lo[1], lo[2]))
    B.add('g10_bp', n, 'Comparing boiling points', bp, 60)['rush'] = True

    def heat(r):
        g = round(r.uniform(10, 150), 1); k = r.choice(['ice-water', 'water-steam', 'melt', 'boil', 'full'])
        nn = g / 18.015
        if k == 'melt':
            v = nn * 6.01; return fill('How much heat (kJ) is needed to melt %.1f g of ice at 0 °C? (ΔH<sub>fus</sub> = 6.01 kJ/mol)' % g, [repr(v)], 'n = %.1f/18.02 = %.3f mol; q = nΔH<sub>fus</sub> = %s kJ.' % (g, nn, sig(v, 3)), tol=0.01)
        if k == 'boil':
            v = nn * 40.7; return fill('How much heat (kJ) is released when %.1f g of steam condenses at 100 °C? (ΔH<sub>vap</sub> = 40.7 kJ/mol; give a positive number)' % g, [repr(v)], 'q = nΔH<sub>vap</sub> = %.3f × 40.7 = %s kJ.' % (nn, sig(v, 3)), tol=0.01)
        if k == 'ice-water':
            t1 = -r.randint(5, 30); t2 = r.randint(10, 80); v = (g * 2.09 * -t1 + nn * 6010 + g * 4.184 * t2) / 1000
            return fill('How much heat (kJ) converts %.1f g of ice at %d °C to liquid water at %d °C? (c<sub>ice</sub> 2.09, c<sub>water</sub> 4.184 J/(g·°C), ΔH<sub>fus</sub> 6.01 kJ/mol)' % (g, t1, t2), [repr(v)],
                        'Warm ice %.2f kJ + melt %.2f kJ + warm water %.2f kJ = %s kJ.' % (g * 2.09 * -t1 / 1000, nn * 6.01, g * 4.184 * t2 / 1000, sig(v, 3)), tol=0.01)
        if k == 'water-steam':
            t1 = r.randint(10, 90); t2 = r.randint(105, 150); v = (g * 4.184 * (100 - t1) + nn * 40700 + g * 2.01 * (t2 - 100)) / 1000
            return fill('How much heat (kJ) converts %.1f g of water at %d °C to steam at %d °C? (c<sub>water</sub> 4.184, c<sub>steam</sub> 2.01 J/(g·°C), ΔH<sub>vap</sub> 40.7 kJ/mol)' % (g, t1, t2), [repr(v)],
                        'Warm water %.2f + boil %.2f + warm steam %.2f = %s kJ.' % (g * 4.184 * (100 - t1) / 1000, nn * 40.7, g * 2.01 * (t2 - 100) / 1000, sig(v, 3)), tol=0.01)
        t1 = -r.randint(5, 30); t2 = r.randint(105, 140); v = (g * 2.09 * -t1 + nn * 6010 + g * 4.184 * 100 + nn * 40700 + g * 2.01 * (t2 - 100)) / 1000
        return fill('How much heat (kJ) turns %.1f g of ice at %d °C into steam at %d °C? (c<sub>ice</sub> 2.09, c<sub>water</sub> 4.184, c<sub>steam</sub> 2.01 J/(g·°C); ΔH<sub>fus</sub> 6.01, ΔH<sub>vap</sub> 40.7 kJ/mol)' % (g, t1, t2), [repr(v)],
                    'Five steps: warm ice, melt, warm water 0 → 100, boil, warm steam. Total = %s kJ.' % sig(v, 3), tol=0.01)
    B.add('g10_heat', n, 'Heating curves and phase-change heat', heat, 50)['rush'] = True

    def cc(r):
        nm, dh, bp_ = r.choice(VAP); k = r.choice(['P', 'T', 'H'])
        if k == 'P':
            t = r.randint(0, int(bp_) - 5); v = 760 * math.exp(dh * 1000 / 8.314 * (1 / (bp_ + 273.15) - 1 / (t + 273.15)))
            return fill('The normal boiling point of %s is %.1f °C and ΔH<sub>vap</sub> = %.1f kJ/mol. Estimate its vapor pressure (torr) at %d °C.' % (nm, bp_, dh, t), [repr(v)],
                        'ln(P/760) = (%d/8.314)(1/%.2f − 1/%.2f) = %.3f; P = %s torr.' % (dh * 1000, bp_ + 273.15, t + 273.15, math.log(v / 760), sig(v, 3)), tol=0.02)
        if k == 'T':
            P = r.choice([400, 500, 600, 300, 200, 1000, 1500]); T2 = 1 / (1 / (bp_ + 273.15) - 8.314 / (dh * 1000) * math.log(P / 760)); v = T2 - 273.15
            return fill('%s boils at %.1f °C at 760 torr (ΔH<sub>vap</sub> = %.1f kJ/mol). At what temperature (°C) does it boil when the pressure is %d torr?' % (nm.capitalize(), bp_, dh, P), [repr(v)],
                        '1/T<sub>2</sub> = 1/%.2f − (8.314/%d) ln(%d/760) → T<sub>2</sub> = %.1f K = %.1f °C.' % (bp_ + 273.15, dh * 1000, P, T2, v), tol=0.01)
        t1, t2 = sorted(r.sample(range(10, 90), 2)); P1 = 760 * math.exp(dh * 1000 / 8.314 * (1 / (bp_ + 273.15) - 1 / (t1 + 273.15))); P2 = 760 * math.exp(dh * 1000 / 8.314 * (1 / (bp_ + 273.15) - 1 / (t2 + 273.15)))
        P1, P2 = round(P1, 1), round(P2, 1); v = 8.314 * math.log(P2 / P1) / (1 / (t1 + 273.15) - 1 / (t2 + 273.15)) / 1000
        return fill('A liquid has a vapor pressure of %.1f torr at %d °C and %.1f torr at %d °C. What is ΔH<sub>vap</sub> in kJ/mol?' % (P1, t1, P2, t2), [repr(v)],
                    'ΔH<sub>vap</sub> = R ln(P<sub>2</sub>/P<sub>1</sub>)/(1/T<sub>1</sub> − 1/T<sub>2</sub>) = 8.314 × %.4f / %.4e = %s kJ/mol.' % (math.log(P2 / P1), 1 / (t1 + 273.15) - 1 / (t2 + 273.15), sig(v, 3)), tol=0.02)
    B.add('g10_cc', n, 'Vapor pressure and Clausius–Clapeyron', cc, 50, lv=2)

    PH = [('At 1 atm and −78 °C, solid CO<sub>2</sub>', 'sublimes', ['melts', 'boils', 'stays solid indefinitely'], 'CO<sub>2</sub>\'s triple point is at 5.1 atm; below it the liquid cannot exist.'),
          ('Increasing the pressure on ice at −1 °C can', 'melt it, because the solid–liquid line slopes to the left', ['make it sublime', 'raise its melting point', 'turn it into a supercritical fluid'], 'Ice is less dense than water, so pressure favors the liquid.'),
          ('Above the critical temperature, a gas', 'cannot be liquefied by any pressure', ['liquefies at 1 atm', 'freezes', 'has zero vapor pressure'], 'Above T<sub>c</sub> the molecules have too much kinetic energy to condense.'),
          ('At the triple point', 'solid, liquid and gas coexist in equilibrium', ['only liquid exists', 'liquid and gas become identical', 'the substance decomposes'], 'Three phase lines meet there.'),
          ('Water boils at about 70 °C on Mount Everest because', 'the air pressure is lower, so less vapor pressure is needed to boil', ['the air is colder', 'oxygen is scarcer', 'water\'s IMFs are weaker at altitude'], 'Boiling happens when vapor pressure equals external pressure.'),
          ('A substance whose solid is denser than its liquid has a solid–liquid line that', 'slopes to the right (positive slope)', ['slopes to the left', 'is vertical', 'does not exist'], 'Pressure then favors the denser solid, raising the melting point.'),
          ('Moving along a horizontal line at 1 atm from low to high temperature on water\'s phase diagram you cross', 'the melting line, then the boiling line', ['the sublimation line only', 'the critical point', 'the triple point'], 'The normal melting (0 °C) and boiling (100 °C) points lie on that line.'),
          ('Freeze-drying coffee works by', 'lowering the pressure below the triple point so ice sublimes', ['boiling the coffee at high pressure', 'raising the temperature above the critical point', 'melting the ice quickly'], 'Below the triple-point pressure, ice goes straight to vapor.')]
    def phase(r):
        s_, a, w, e = r.choice(PH); return mc(s_ + ':' if not s_.endswith('?') else s_, a, w, e)
    B.add('g10_phase', n, 'Phase diagrams', phase, 8)

    def solid(r):
        nm, k = r.choice(SOLIDS)
        if r.random() < .6:
            return mc('What type of solid is %s?' % nm, k, [x for x in SPROP if x != k], 'Typical properties of a %s solid: %s.' % (k, SPROP[k]))
        return mc('A solid is %s. What type of solid is it most likely to be?' % SPROP[k], k, [x for x in SPROP if x != k], 'That combination of properties is characteristic of %s solids (e.g. %s).' % (k, nm))
    B.add('g10_solid', n, 'Types of solids', solid, 40)

    def cell(r):
        el, kind, a = r.choice(METALS); Zc, CN, pf = CELL[kind]; M = AW[el]
        k = r.choice(['atoms', 'cn', 'rad', 'dens'])
        if k == 'atoms': return mc('How many atoms belong to one %s unit cell?' % kind, str(Zc), [str(x) for x in [1, 2, 4, 6, 8, 14] if x != Zc][:4], 'Corners count ⅛, faces ½, body center 1. %s: %d atoms.' % (kind, Zc), sort='num')
        if k == 'cn': return mc('What is the coordination number of an atom in a %s lattice?' % kind, str(CN), [str(x) for x in [4, 6, 8, 12] if x != CN], 'Nearest neighbors: SC 6, BCC 8, FCC 12.', sort='num')
        rr = {'simple cubic': a / 2, 'body-centered cubic': a * math.sqrt(3) / 4, 'face-centered cubic': a * math.sqrt(2) / 4}[kind]
        if k == 'rad': return fill('%s crystallizes in a %s lattice with edge length %.1f pm. What is its atomic radius (pm)?' % (NAME[el].capitalize() if el in NAME else el, kind, a), [repr(rr)],
                                   '%s: %s, so r = %s pm.' % (kind, {'simple cubic': 'a = 2r', 'body-centered cubic': 'a√3 = 4r', 'face-centered cubic': 'a√2 = 4r'}[kind], sig(rr, 3)), tol=0.01)
        d = Zc * M / 6.022e23 / (a * 1e-10) ** 3
        return fill('%s is %s with a = %.1f pm. Calculate its density (g/cm<sup>3</sup>).' % (NAME.get(el, el).capitalize(), kind, a), [repr(d)],
                    'Mass in the cell = %d × %.2f/6.022 × 10<sup>23</sup> = %s g; V = (%.1f × 10<sup>−10</sup> cm)<sup>3</sup> = %s cm<sup>3</sup>; d = %s g/cm<sup>3</sup>.' % (Zc, M, sig(Zc * M / 6.022e23, 4), a, sig((a * 1e-10) ** 3, 4), sig(d, 3)), tol=0.01)
    B.add('g10_cell', n, 'Unit cells', cell, 44, lv=2)

    PR = [('Which liquid has the highest surface tension at 20 °C?', 'water', ['hexane', 'diethyl ether', 'acetone'], 'Extensive hydrogen bonding gives water a very high surface tension.'),
          ('Viscosity of a liquid generally', 'decreases as temperature increases', ['increases as temperature increases', 'does not depend on temperature', 'depends only on molar mass'], 'Faster molecules overcome IMFs more easily.'),
          ('Mercury forms a convex meniscus in glass because', 'its cohesive forces are stronger than its adhesion to glass', ['it is denser than glass', 'it hydrogen-bonds to glass', 'its vapor pressure is high'], 'Strong metallic bonding between Hg atoms outweighs Hg–glass attraction.'),
          ('Which liquid has the highest vapor pressure at 25 °C?', 'diethyl ether', ['water', 'ethanol', 'glycerol'], 'Weakest IMFs, most volatile.'),
          ('Why does n-pentane boil higher than neopentane (2,2-dimethylpropane)?', 'Its longer shape gives more surface contact and stronger dispersion forces', ['It is polar', 'It hydrogen-bonds', 'It has a larger molar mass'], 'Same formula; shape changes the contact area.'),
          ('The boiling points H₂O ≫ H₂Te > H₂Se > H₂S show that', 'hydrogen bonding makes water anomalous; otherwise size raises boiling point', ['boiling point always decreases down a group', 'heavier molecules always boil lower', 'H₂S hydrogen-bonds strongly'], 'Without H-bonding, dispersion grows with size.'),
          ('When a liquid boils at constant pressure, its temperature', 'stays constant until it has all vaporized', ['rises steadily', 'falls', 'oscillates'], 'Added energy breaks IMFs instead of raising kinetic energy.'),
          ('Why does a burn from steam at 100 °C hurt more than one from water at 100 °C?', 'Condensing steam releases its large heat of vaporization onto the skin', ['Steam is hotter', 'Steam is denser', 'Water does not transfer heat'], 'ΔH<sub>vap</sub> = 40.7 kJ/mol is released as the steam condenses.')]
    def prop(r):
        s_, a, w, e = r.choice(PR); return mc(s_, a, w, e)
    B.add('g10_liquids', n, 'Properties of liquids', prop, 8)

RANK = []
def _r():
    r = random.Random(101)
    for _ in range(30):
        s4 = r.sample(IMF, 4)
        if min(abs(a[2] - b[2]) for a in s4 for b in s4 if a != b) < 12: continue
        o = sorted(s4, key=lambda x: -x[2])
        RANK.append(rank('bp', 'Order from highest to lowest boiling point.', [cf(x[0]) for x in o], ', '.join('%s %d °C (%s)' % (cf(x[0]), x[2], x[1]) for x in o) + '.', r))
    for _ in range(6):
        o = ['water', 'ethanol', 'acetone', 'diethyl ether']
        RANK.append(rank('bp', 'Order these liquids from lowest to highest vapor pressure at 25 °C.', o, 'Stronger IMFs, lower vapor pressure: water (H-bonds, 24 torr) < ethanol (59) < acetone (230) < diethyl ether (530).', r))
_r()
RANK = RANK[:26]
