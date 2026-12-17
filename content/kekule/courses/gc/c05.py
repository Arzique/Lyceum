from common import *
from chem import AW, NAME, mm, parse
import math, random

CH = dict(n=5, short='Gases', title='Gases', color='#fbbf24')
R = 0.08206
GASES = ['H2', 'He', 'CH4', 'NH3', 'Ne', 'N2', 'O2', 'Ar', 'CO2', 'Cl2', 'SO2', 'C3H8', 'C2H6', 'Kr', 'Xe', 'NO2', 'CO', 'F2', 'N2O', 'SF6', 'C4H10', 'HCl', 'H2S']
VDW = {'He': (0.0346, 0.0238), 'N2': (1.37, 0.0387), 'O2': (1.38, 0.0319), 'CO2': (3.64, 0.0427), 'CH4': (2.28, 0.0428), 'NH3': (4.23, 0.0371), 'H2O': (5.54, 0.0305), 'Cl2': (6.49, 0.0562), 'Ar': (1.36, 0.0320)}
WATER_VP = [(15, 12.8), (18, 15.5), (20, 17.5), (21, 18.7), (22, 19.8), (23, 21.1), (24, 22.4), (25, 23.8), (26, 25.2), (27, 26.7), (28, 28.3), (30, 31.8), (35, 42.2)]

def fig_laws():
    p1 = Plot(60, 50, 230, 125, (0, 4), (0, 4))
    p1.axes('V (L)', 'P (atm)', xt=(0, 1, 2, 3, 4), yt=(0, 1, 2, 3, 4))
    for k, c in [(1, '#38bdf8'), (2, '#a78bfa'), (3, '#fb7185')]: p1.curve(lambda v: k / v, k / 4, 4, c)
    p1.label(3.3, 1.05, 'higher T', 'sm', 'middle', 0, -6)
    p2 = Plot(380, 50, 230, 125, (-300, 200), (0, 30))
    p2.axes('T (°C)', 'V (L)', xt=(-273, -100, 0, 100, 200), yt=(0, 10, 20, 30))
    for k, c in [(0.03, '#38bdf8'), (0.045, '#a78bfa'), (0.06, '#fb7185')]:
        p2.curve(lambda t: k * (t + 273.15), 0, 200, c); p2.curve(lambda t: k * (t + 273.15), -273.15, 0, c, dash='4 4')
    s = txt(60, 28, "Boyle's law: P ∝ 1/V (fixed n, T)", 'ti', 'start') + txt(380, 28, "Charles's law: V ∝ T (fixed n, P)", 'ti', 'start') + p1.s + p2.s
    s += txt(p2.X(-260), p2.Y(24), 'all lines meet at', 'sm', 'start') + txt(p2.X(-260), p2.Y(24) + 14, '−273.15 °C = 0 K', 'sm', 'start')
    return svg(660, 225, "Boyle's and Charles's laws", s)

def fig_mb():
    p = Plot(70, 40, 490, 150, (0, 2500), (0, 1.2))
    p.axes('molecular speed (m/s)', 'fraction of molecules', xt=(0, 500, 1000, 1500, 2000, 2500))
    def f(v, M, T):
        m = M / 1000; a = m / (2 * 8.314 * T)
        return 4 * math.pi * (a / math.pi) ** 1.5 * v * v * math.exp(-a * v * v)
    sc = 1 / f(math.sqrt(2 * 8.314 * 300 / .028), 28, 300)
    for M, T, c, lab in [(28, 300, '#38bdf8', 'N₂, 300 K'), (28, 1000, '#fb7185', 'N₂, 1000 K'), (4, 300, '#34d399', 'He, 300 K')]:
        p.curve(lambda v: f(v, M, T) * sc, 1, 2500, c, 300)
        vp = math.sqrt(2 * 8.314 * T / (M / 1000)); p.label(vp + 60, f(vp, M, T) * sc + .02, lab, 'sm', 'start')
    s = txt(20, 24, 'Distribution of molecular speeds', 'ti', 'start') + p.s
    return svg(620, 230, 'Maxwell-Boltzmann speed distributions', s)

def fig_real():
    p = Plot(70, 40, 490, 150, (0, 1000), (0, 2.2))
    p.axes('P (atm)', 'PV/nRT', xt=(0, 200, 400, 600, 800, 1000), yt=(0, 0.5, 1, 1.5, 2))
    p.poly([(0, 1), (1000, 1)], '#94a3b8', 1.5, '6 4')
    p.curve(lambda P: 1 + 0.00062 * P, 0, 1000, '#34d399'); p.label(700, 1.52, 'H₂', 'sm')
    p.curve(lambda P: 1 - 0.00035 * P + 1.1e-6 * P * P, 0, 1000, '#38bdf8'); p.label(720, 1.2, 'N₂', 'sm')
    p.curve(lambda P: 1 - 0.0021 * P + 2.9e-6 * P * P if P < 1000 else None, 0, 1000, '#fb7185'); p.label(620, 0.78, 'CH₄', 'sm')
    s = txt(20, 24, 'Real gases at 0 °C: deviation from ideal behavior', 'ti', 'start') + p.s
    s += txt(p.X(330), p.Y(0.45), 'attractions win: PV/nRT < 1', 'sm') + txt(p.X(300), p.Y(1.75), 'molecular volume wins: PV/nRT > 1', 'sm')
    return svg(620, 230, 'Compressibility factor of real gases', s)

def lesson():
    L = md('''
Gases are the simplest state of matter to describe with equations, because their molecules are far apart and barely interact. A single relationship, the ideal gas law, covers the behavior of air in a tire, oxygen in the lungs and the products of an exploding airbag. This chapter builds that law from the experimental gas laws, uses it for stoichiometry, density and mixtures, and then explains it with the kinetic-molecular theory. It ends with when and why real gases deviate.

## 1. Pressure
**Pressure** is force per unit area. Gas molecules exert pressure by colliding with the walls of their container. Units you will meet:
''')
    L += table(['Unit', 'Equivalent to 1 atm'], [['atmosphere (atm)', '1 atm'], ['millimeters of mercury (mmHg) = torr', '760 mmHg = 760 torr'], ['pascal (Pa = N/m^{2})', '101,325 Pa = 101.325 kPa'], ['bar', '1.01325 bar'], ['pounds per square inch (psi)', '14.7 psi']])
    L += md('''
A **barometer** measures atmospheric pressure: the atmosphere supports a column of mercury 760 mm tall at sea level. A **manometer** compares a gas sample to the atmosphere; the difference in mercury heights gives the difference in pressure.

## 2. The simple gas laws
Four variables describe a gas sample: pressure P, volume V, temperature T and amount n. Holding two of them fixed reveals a simple relationship between the other two.
- **Boyle's law** (fixed n, T): P_{1}V_{1} = P_{2}V_{2}. Squeeze a gas into half the volume and its pressure doubles.
- **Charles's law** (fixed n, P): V_{1}/T_{1} = V_{2}/T_{2}, with T in kelvin. Extrapolating volume–temperature lines to zero volume gives −273.15 °C for every gas, the origin of the Kelvin scale.
- **Gay-Lussac's law** (fixed n, V): P_{1}/T_{1} = P_{2}/T_{2}. Heated aerosol cans can burst.
- **Avogadro's law** (fixed P, T): V_{1}/n_{1} = V_{2}/n_{2}. Equal volumes of gases at the same T and P contain equal numbers of molecules.
''')
    L += fig(fig_laws(), '**Figure 1.** Left: pressure–volume curves at three temperatures (hyperbolas). Right: volume–temperature lines for three samples; extended (dashed), they reach zero volume at absolute zero.')
    L += md('''
Combining them gives the **combined gas law** for a fixed amount: P_{1}V_{1}/T_{1} = P_{2}V_{2}/T_{2}. Cancel whatever is held constant.

## 3. The ideal gas law
All four laws are special cases of

<p class="mono" style="text-align:center">PV = nRT</p>

where R = 0.08206 L·atm/(mol·K) = 8.314 J/(mol·K). Pick the value of R that matches your units: L, atm, mol and K with 0.08206. At **STP** (0 °C and 1 atm) one mole of any ideal gas occupies 22.4 L; at 25 °C and 1 atm it is 24.5 L.

Two rearrangements are used constantly:
- **Density**: d = PM/RT (M = molar mass). Gases with heavier molecules are denser: CO_{2} pools near the floor.
- **Molar mass from density**: M = dRT/P. Measure the density of an unknown gas and you have its molar mass, which with an empirical formula gives the molecular formula.

## 4. Gas stoichiometry
Gas volumes enter stoichiometry through n = PV/RT. Because equal volumes at the same T and P contain equal moles, volumes of gases measured under the same conditions combine in the ratio of the coefficients: 2 L of H_{2} react with exactly 1 L of O_{2}.

## 5. Mixtures: Dalton's law of partial pressures
In a mixture each gas behaves as if it were alone. Its **partial pressure** is the pressure it would exert by itself, and the total is the sum:

<p class="mono" style="text-align:center">P_{total} = P_{A} + P_{B} + …,   P_{A} = X_{A}P_{total}</p>

where X_{A} = n_{A}/n_{total} is the **mole fraction**. Air is 78% N_{2} by moles, so at 1.00 atm P_{N2} = 0.78 atm.

A gas collected over water is mixed with water vapor, so P_{gas} = P_{total} − P_{H2O}, where P_{H2O} is the vapor pressure of water at that temperature (23.8 torr at 25 °C).

## 6. Kinetic-molecular theory
The gas laws follow from a simple model:
1) A gas is made of particles whose own volume is negligible compared with the container.
2) The particles move constantly and randomly, in straight lines between collisions.
3) Collisions are elastic, and the particles neither attract nor repel each other.
4) The average kinetic energy of the particles is proportional to the Kelvin temperature.

From these assumptions, pressure comes from wall collisions, and the average kinetic energy per mole is (3/2)RT, the same for every gas at a given temperature. Since KE = ½mu^{2}, lighter molecules must move faster:

<p class="mono" style="text-align:center">u_{rms} = √(3RT/M)   (R = 8.314 J/(mol·K), M in kg/mol)</p>

N_{2} at 25 °C has u_{rms} = 515 m/s; H_{2} at the same temperature, 1920 m/s.
''')
    L += fig(fig_mb(), '**Figure 2.** Molecules in a gas have a spread of speeds. Raising the temperature or lowering the molar mass shifts the distribution to higher speeds and flattens it.')
    L += md('''
## 7. Effusion and diffusion
**Effusion** is escape through a tiny hole; **diffusion** is mixing of gases. Both are faster for lighter molecules. **Graham's law**:

<p class="mono" style="text-align:center">rate_{A}/rate_{B} = √(M_{B}/M_{A})</p>

Helium escapes from a balloon about 2.7 times faster than the N_{2} and O_{2} in air. The same principle was used to separate ^{235}UF_{6} from ^{238}UF_{6}, whose rates differ by only 0.4%. Time is inversely proportional to rate: if gas A effuses in half the time of gas B, it is twice as fast.

## 8. Real gases
Real molecules have volume and attract each other. At high pressure the molecules' own volume is a noticeable fraction of the container, making V (and so PV) larger than ideal; at moderate pressure and low temperature, attractions pull molecules away from the walls and lower P. The **van der Waals equation** corrects for both:

<p class="mono" style="text-align:center">(P + an^{2}/V^{2})(V − nb) = nRT</p>

The constant a measures attractions (large for polar or large molecules) and b measures molecular volume. Gases behave most ideally at **high temperature and low pressure**.
''')
    L += fig(fig_real(), '**Figure 3.** For an ideal gas PV/nRT = 1 at every pressure. Methane dips below 1 because attractions dominate at moderate pressure; at very high pressure every gas rises above 1.')
    L += ex('Combined gas law', 'A weather balloon holds 25.0 L of helium at 22 °C and 755 torr. What is its volume at an altitude where it is −40 °C and 210 torr?',
            'V_{2} = V_{1}(P_{1}/P_{2})(T_{2}/T_{1}) = 25.0 × (755/210) × (233/295) = **71.0 L**. Lower pressure expands it; lower temperature shrinks it a little.')
    L += ex('Molar mass from density', 'A gas has a density of 1.96 g/L at 0 °C and 1.00 atm. What is its molar mass?',
            'M = dRT/P = 1.96 × 0.08206 × 273.15 / 1.00 = **43.9 g/mol**. With the empirical formula CO_{2} (44.01) it is carbon dioxide; it could also be N_{2}O or C_{3}H_{8}, so other data are needed.')
    L += ex('Airbag stoichiometry', '2NaN_{3}(s) → 2Na(s) + 3N_{2}(g). What mass of sodium azide fills a 65.0 L airbag at 1.10 atm and 25 °C?',
            'n(N_{2}) = PV/RT = (1.10)(65.0)/(0.08206 × 298.15) = 2.922 mol. n(NaN_{3}) = 2.922 × 2/3 = 1.948 mol × 65.01 g/mol = **127 g**.')
    L += ex('Collected over water', 'Zinc and HCl produce H_{2}, collected over water at 24 °C: 248 mL at 752 torr total. How many moles of H_{2}?',
            'P_{H2} = 752 − 22.4 = 729.6 torr = 0.9600 atm. n = PV/RT = (0.9600)(0.248)/(0.08206 × 297.15) = **9.76 × 10^{−3} mol**.')
    L += ex('Graham\'s law', 'An unknown gas effuses 0.629 times as fast as O_{2}. What is its molar mass?',
            'rate_{x}/rate_{O2} = √(32.00/M_{x}) = 0.629, so 32.00/M_{x} = 0.3956 and M_{x} = **80.9 g/mol** (close to HBr, 80.91).')
    L += md('''
## 9. Common mistakes
- Using °C in any gas law. Always convert to kelvin.
- Mixing units: R = 0.08206 needs atm and L; with kPa use 8.314 L·kPa/(mol·K).
- Forgetting to subtract water's vapor pressure when a gas is collected over water.
- Using g/mol instead of kg/mol in u_{rms} = √(3RT/M).
- Flipping Graham's law: the lighter gas has the larger rate, so the molar masses go in the opposite order to the rates.
- Assuming 22.4 L/mol at conditions other than 0 °C and 1 atm.

## 10. Check yourself
- A 2.00 L flask holds 0.500 mol of O_{2} at 300 K. What is the pressure?
- Which is denser at the same T and P: SO_{2} or CO_{2}? By what factor?
- A mixture contains 2.0 g He and 16 g O_{2} at a total pressure of 1.5 atm. What is P_{He}?
- Rank N_{2}, CO_{2} and He by average kinetic energy at 25 °C, then by u_{rms}.
- Under what conditions is the ideal gas law least accurate, and why?

## Summary
- 1 atm = 760 torr = 101.325 kPa. Gas laws: Boyle (P ∝ 1/V), Charles (V ∝ T), Gay-Lussac (P ∝ T), Avogadro (V ∝ n).
- PV = nRT, R = 0.08206 L·atm/(mol·K); d = PM/RT; molar volume 22.4 L at STP.
- Dalton: P_{total} = ΣP_{i}; P_{i} = X_{i}P_{total}; subtract P_{H2O} for gases collected over water.
- KMT: average KE ∝ T; u_{rms} = √(3RT/M). Graham: rate ∝ 1/√M.
- Real gases deviate at high P and low T; van der Waals a corrects attractions, b corrects molecular volume.
''')
    return L

CARDS = [
    ('1 atm in torr and kPa', '760 torr (mmHg) = 101.325 kPa'),
    ('Ideal gas law', 'PV = nRT; R = 0.08206 L·atm/(mol·K) = 8.314 J/(mol·K)'),
    ('Molar volume at STP', '22.4 L/mol (0 °C, 1 atm)'),
    ('Gas density', 'd = PM/RT'),
    ('Dalton\'s law', 'P<sub>total</sub> = sum of partial pressures; P<sub>A</sub> = X<sub>A</sub>P<sub>total</sub>'),
    ('Graham\'s law', 'rate<sub>A</sub>/rate<sub>B</sub> = √(M<sub>B</sub>/M<sub>A</sub>)'),
    ('Root-mean-square speed', 'u<sub>rms</sub> = √(3RT/M), M in kg/mol'),
    ('Average KE of a gas depends only on', 'Temperature (kelvin)'),
    ('Van der Waals a and b', 'a: attractions between molecules; b: volume of the molecules'),
    ('Most ideal conditions', 'High temperature, low pressure'),
    ('Charles\'s law', 'V<sub>1</sub>/T<sub>1</sub> = V<sub>2</sub>/T<sub>2</sub> (T in K)'),
    ('Boyle\'s law', 'P<sub>1</sub>V<sub>1</sub> = P<sub>2</sub>V<sub>2</sub>'),
]

PU = [('atm', 1), ('torr', 760), ('mmHg', 760), ('kPa', 101.325), ('Pa', 101325), ('bar', 1.01325), ('psi', 14.696)]
def bank(B, n):
    def units(r):
        (u1, f1), (u2, f2) = r.sample(PU, 2)
        if {u1, u2} == {'torr', 'mmHg'}: return None
        x = round(r.uniform(.2, 3) * f1, 3 if f1 < 10 else 0); v = x / f1 * f2
        return fill('Convert %s %s to %s.' % (sig(x, 4) if f1 < 10 else '%d' % x, u1, u2), [repr(v)], '1 atm = %s %s = %s %s, so %s %s × (%s/%s) = %s %s.' % (f1, u1, f2, u2, sig(x, 4), u1, f2, f1, sig(v, 4), u2), tol=0.005)
    B.add('g5_units', n, 'Pressure units', units, 30)['rush'] = True

    def combined(r):
        k = r.choice(['boyle', 'charles', 'gay', 'comb', 'avog'])
        if k == 'boyle':
            P1 = round(r.uniform(.5, 3), 2); V1 = round(r.uniform(1, 20), 1); P2 = round(r.uniform(.5, 5), 2); v = P1 * V1 / P2
            return fill('A gas occupies %.1f L at %.2f atm. What is its volume (L) at %.2f atm, same temperature?' % (V1, P1, P2), [repr(v)], 'Boyle: V<sub>2</sub> = P<sub>1</sub>V<sub>1</sub>/P<sub>2</sub> = %s L.' % sig(v, 3), tol=0.01)
        if k == 'charles':
            V1 = round(r.uniform(1, 20), 1); t1 = r.randint(-20, 60); t2 = r.randint(-50, 300); v = V1 * (t2 + 273.15) / (t1 + 273.15)
            if t1 == t2: return None
            return fill('A balloon holds %.1f L at %d °C. What is its volume (L) at %d °C, same pressure?' % (V1, t1, t2), [repr(v)], 'Charles (in K): V<sub>2</sub> = %.1f × %.2f/%.2f = %s L.' % (V1, t2 + 273.15, t1 + 273.15, sig(v, 3)), tol=0.01)
        if k == 'gay':
            P1 = round(r.uniform(1, 3), 2); t1 = r.randint(10, 30); t2 = r.randint(40, 500); v = P1 * (t2 + 273.15) / (t1 + 273.15)
            return fill('A sealed rigid can is at %.2f atm and %d °C. What is the pressure (atm) at %d °C?' % (P1, t1, t2), [repr(v)], 'Fixed V and n: P<sub>2</sub> = P<sub>1</sub>T<sub>2</sub>/T<sub>1</sub> = %.2f × %.2f/%.2f = %s atm.' % (P1, t2 + 273.15, t1 + 273.15, sig(v, 3)), tol=0.01)
        if k == 'comb':
            V1 = round(r.uniform(1, 30), 1); P1 = r.randint(600, 800); t1 = r.randint(10, 40); P2 = r.randint(150, 1500); t2 = r.randint(-60, 150); v = V1 * P1 / P2 * (t2 + 273.15) / (t1 + 273.15)
            return fill('A gas sample is %.1f L at %d torr and %d °C. What is its volume (L) at %d torr and %d °C?' % (V1, P1, t1, P2, t2), [repr(v)], 'V<sub>2</sub> = V<sub>1</sub>(P<sub>1</sub>/P<sub>2</sub>)(T<sub>2</sub>/T<sub>1</sub>) = %.1f × (%d/%d) × (%.2f/%.2f) = %s L.' % (V1, P1, P2, t2 + 273.15, t1 + 273.15, sig(v, 3)), tol=0.01)
        n1 = round(r.uniform(.2, 2), 2); V1 = round(r.uniform(2, 30), 1); n2 = round(n1 + r.uniform(.1, 2), 2); v = V1 * n2 / n1
        return fill('%.2f mol of gas occupies %.1f L. What volume (L) does %.2f mol occupy at the same T and P?' % (n1, V1, n2), [repr(v)], 'Avogadro: V ∝ n, so %.1f × %.2f/%.2f = %s L.' % (V1, n2, n1, sig(v, 3)), tol=0.01)
    B.add('g5_laws', n, 'Gas laws (Boyle, Charles, combined)', combined, 60)['rush'] = True

    def ideal(r):
        g = r.choice(GASES); M = mm(g); k = r.choice(['P', 'V', 'n', 'T', 'g'])
        P = round(r.uniform(.5, 5), 2); V = round(r.uniform(.5, 50), 2); t = r.randint(-50, 300); T = t + 273.15; nn = P * V / (R * T)
        if k == 'P': return fill('%.3f mol of %s is in a %.2f L container at %d °C. What is the pressure in atm?' % (nn, cf(g), V, t), [repr(nn * R * T / V)], 'P = nRT/V = (%.3f)(0.08206)(%.2f)/%.2f = %s atm.' % (nn, T, V, sig(nn * R * T / V, 3)), tol=0.01)
        if k == 'V': return fill('What volume (L) does %.3f mol of %s occupy at %.2f atm and %d °C?' % (nn, cf(g), P, t), [repr(nn * R * T / P)], 'V = nRT/P = %s L.' % sig(nn * R * T / P, 3), tol=0.01)
        if k == 'n': return fill('How many moles of gas are in %.2f L at %.2f atm and %d °C?' % (V, P, t), [repr(nn)], 'n = PV/RT = (%.2f)(%.2f)/(0.08206 × %.2f) = %s mol.' % (P, V, T, sig(nn, 3)), tol=0.01)
        if k == 'T': return fill('At what temperature (in K) does %.3f mol of gas exert %.2f atm in %.2f L?' % (nn, P, V), [repr(T)], 'T = PV/nR = %s K.' % sig(T, 3), tol=0.01)
        gg = nn * M
        return fill('What mass of %s (in grams) fills a %.2f L tank at %.2f atm and %d °C?' % (cf(g), V, P, t), [repr(gg)], 'n = PV/RT = %.4f mol; × %.2f g/mol = %s g.' % (nn, M, sig(gg, 3)), tol=0.01)
    B.add('g5_ideal', n, 'Ideal gas law', ideal, 60)['rush'] = True

    def dens(r):
        g = r.choice(GASES); M = mm(g); P = round(r.uniform(.5, 3), 2); t = r.randint(-20, 200); T = t + 273.15; d = P * M / (R * T)
        if r.random() < .5:
            return fill('What is the density (g/L) of %s at %.2f atm and %d °C?' % (cf(g), P, t), [repr(d)], 'd = PM/RT = (%.2f)(%.2f)/(0.08206 × %.2f) = %s g/L.' % (P, M, T, sig(d, 3)), tol=0.01)
        dd = round(d, 3)
        wr = [x for x in GASES if abs(mm(x) - M) > 3]
        return mc('An unknown gas has a density of %.3f g/L at %.2f atm and %d °C. Which gas could it be?' % (dd, P, t), cf(g), [cf(x) for x in r.sample(wr, 3)], 'M = dRT/P = (%.3f)(0.08206)(%.2f)/%.2f = %.1f g/mol, matching %s (%.2f g/mol).' % (dd, T, P, dd * R * T / P, cf(g), M))
    B.add('g5_density', n, 'Gas density and molar mass', dens, 50)['rush'] = True

    RXG = [('2NaN3(s) → 2Na(s) + 3N2(g)', 'NaN3', 2, 'N2', 3), ('2KClO3(s) → 2KCl(s) + 3O2(g)', 'KClO3', 2, 'O2', 3), ('CaCO3(s) → CaO(s) + CO2(g)', 'CaCO3', 1, 'CO2', 1),
           ('Zn(s) + 2HCl(aq) → ZnCl2(aq) + H2(g)', 'Zn', 1, 'H2', 1), ('2Al(s) + 6HCl(aq) → 2AlCl3(aq) + 3H2(g)', 'Al', 2, 'H2', 3), ('C3H8(g) + 5O2(g) → 3CO2(g) + 4H2O(l)', 'C3H8', 1, 'CO2', 3),
           ('2H2O2(aq) → 2H2O(l) + O2(g)', 'H2O2', 2, 'O2', 1), ('Mg(s) + 2HCl(aq) → MgCl2(aq) + H2(g)', 'Mg', 1, 'H2', 1), ('NH4NO3(s) → N2O(g) + 2H2O(g)', 'NH4NO3', 1, 'N2O', 1), ('C6H12O6(s) + 6O2(g) → 6CO2(g) + 6H2O(l)', 'C6H12O6', 1, 'CO2', 6)]
    def stoich(r):
        eq, a, ca, g, cg = r.choice(RXG); eqh = inline(re_sub(eq))
        P = round(r.uniform(.8, 1.5), 3); t = r.randint(0, 40); T = t + 273.15
        if r.random() < .5:
            m = round(r.uniform(1, 50), 2); ng = m / mm(a) * cg / ca; V = ng * R * T / P
            return fill('%s. What volume (L) of %s is produced from %.2f g of %s at %.3f atm and %d °C?' % (eqh, cf(g), m, cf(a), P, t), [repr(V)], '%.2f/%.2f × %d/%d = %.4f mol %s; V = nRT/P = %s L.' % (m, mm(a), cg, ca, ng, cf(g), sig(V, 3)), tol=0.01)
        V = round(r.uniform(.5, 40), 2); ng = P * V / (R * T); m = ng * ca / cg * mm(a)
        return fill('%s. What mass of %s (in grams) is needed to produce %.2f L of %s at %.3f atm and %d °C?' % (eqh, cf(a), V, cf(g), P, t), [repr(m)], 'n(%s) = PV/RT = %.4f mol; × %d/%d × %.2f g/mol = %s g.' % (cf(g), ng, ca, cg, mm(a), sig(m, 3)), tol=0.01)
    B.add('g5_stoich', n, 'Gas stoichiometry', stoich, 50)

    def dalton(r):
        gs = r.sample(['He', 'N2', 'O2', 'Ar', 'CO2', 'H2', 'Ne', 'CH4'], r.choice([2, 3]))
        k = r.choice(['frac', 'mass', 'sum'])
        if k == 'sum':
            ps = [round(r.uniform(.1, 2), 2) for _ in gs]; v = sum(ps)
            return fill('A flask contains %s at partial pressures %s atm. What is the total pressure (atm)?' % (', '.join(cf(x) for x in gs), ', '.join('%.2f' % p for p in ps)), [repr(v)], 'Dalton: P<sub>total</sub> = sum = %.2f atm.' % v, tol=0.002)
        if k == 'frac':
            ns = [round(r.uniform(.1, 3), 2) for _ in gs]; Pt = round(r.uniform(.5, 5), 2); i = r.randrange(len(gs)); v = ns[i] / sum(ns) * Pt
            return fill('A mixture of %s contains %s mol respectively at a total pressure of %.2f atm. What is the partial pressure of %s (atm)?' % (', '.join(cf(x) for x in gs), ', '.join('%.2f' % x for x in ns), Pt, cf(gs[i])), [repr(v)],
                        'X = %.2f/%.2f = %.4f; P = X × P<sub>total</sub> = %s atm.' % (ns[i], sum(ns), ns[i] / sum(ns), sig(v, 3)), tol=0.01)
        ms = [round(r.uniform(1, 30), 1) for _ in gs]; ns = [m / mm(x) for m, x in zip(ms, gs)]; Pt = round(r.uniform(.5, 5), 2); i = r.randrange(len(gs)); v = ns[i] / sum(ns) * Pt
        return fill('A mixture contains %s at a total pressure of %.2f atm. What is the partial pressure of %s (atm)?' % (', '.join('%.1f g %s' % (m, cf(x)) for m, x in zip(ms, gs)), Pt, cf(gs[i])), [repr(v)],
                    'Moles: ' + ', '.join('%s %.4f' % (cf(x), nn) for x, nn in zip(gs, ns)) + '. X = %.4f; P = %s atm.' % (ns[i] / sum(ns), sig(v, 3)), tol=0.01)
    B.add('g5_dalton', n, 'Partial pressures and mole fractions', dalton, 50)['rush'] = True

    def water(r):
        t, vp = r.choice(WATER_VP); Pt = r.randint(735, 775); V = round(r.uniform(50, 500), 1); T = t + 273.15
        g = r.choice(['H2', 'O2', 'N2']); ng = (Pt - vp) / 760 * V / 1000 / (R * T)
        if r.random() < .5:
            return fill('%s is collected over water at %d °C (water vapor pressure %.1f torr). The total pressure is %d torr and the volume %.1f mL. How many moles of %s were collected?' % (cf(g), t, vp, Pt, V, cf(g)), [repr(ng)],
                        'P<sub>gas</sub> = %d − %.1f = %.1f torr = %.4f atm. n = PV/RT = %s mol.' % (Pt, vp, Pt - vp, (Pt - vp) / 760, sig(ng, 3)), tol=0.01)
        return fill('Oxygen from 2KClO<sub>3</sub> → 2KCl + 3O<sub>2</sub> is collected over water at %d °C (vapor pressure %.1f torr): %.1f mL at %d torr total. What mass of KClO<sub>3</sub> (in grams) decomposed?' % (t, vp, V, Pt), [repr(ng * 2 / 3 * mm('KClO3'))],
                    'P<sub>O2</sub> = %.1f torr; n(O<sub>2</sub>) = %.5f mol; × 2/3 × 122.55 = %s g.' % (Pt - vp, ng, sig(ng * 2 / 3 * mm('KClO3'), 3)), tol=0.01)
    B.add('g5_water', n, 'Gases collected over water', water, 40, lv=2)

    def kin(r):
        k = r.choice(['rms', 'graham', 'grahamM', 'time'])
        if k == 'rms':
            g = r.choice(GASES); t = r.randint(-50, 500); v = math.sqrt(3 * 8.314 * (t + 273.15) / (mm(g) / 1000))
            return fill('What is the root-mean-square speed (m/s) of %s at %d °C?' % (cf(g), t), [repr(v)], 'u<sub>rms</sub> = √(3RT/M) = √(3 × 8.314 × %.2f / %.5f) = %s m/s. (M must be in kg/mol.)' % (t + 273.15, mm(g) / 1000, sig(v, 3)), tol=0.01)
        a, b = r.sample(GASES, 2)
        if k == 'graham':
            v = math.sqrt(mm(b) / mm(a))
            return fill('How many times faster does %s effuse than %s at the same temperature?' % (cf(a), cf(b)), [repr(v)], 'rate<sub>A</sub>/rate<sub>B</sub> = √(M<sub>B</sub>/M<sub>A</sub>) = √(%.2f/%.2f) = %s.' % (mm(b), mm(a), sig(v, 3)), tol=0.01)
        if k == 'grahamM':
            f = round(math.sqrt(mm(b) / mm(a)), 3)
            wr = [x for x in GASES if abs(mm(x) - mm(a)) > 4]
            return mc('An unknown gas effuses %.3f times as fast as %s. Which gas could it be?' % (f, cf(b)), cf(a), [cf(x) for x in r.sample(wr, 3)], 'M<sub>x</sub> = M<sub>%s</sub>/(rate ratio)<sup>2</sup> = %.2f/%.3f<sup>2</sup> = %.1f g/mol.' % (cf(b), mm(b), f, mm(b) / f / f))
        ta = round(r.uniform(20, 120), 1); tb = ta * math.sqrt(mm(b) / mm(a))
        return fill('A sample of %s takes %.1f s to effuse through a pinhole. How long (s) does the same amount of %s take under the same conditions?' % (cf(a), ta, cf(b)), [repr(tb)], 'Time ∝ √M: t<sub>B</sub> = %.1f × √(%.2f/%.2f) = %s s.' % (ta, mm(b), mm(a), sig(tb, 3)), tol=0.01)
    B.add('g5_kinetic', n, 'Molecular speeds and Graham\'s law', kin, 50)['rush'] = True

    CON = [('Which assumption of kinetic-molecular theory fails most at very high pressure?', 'Gas particles have negligible volume', ['Collisions are elastic', 'Average kinetic energy is proportional to T', 'Particles move in straight lines between collisions'], 'At high pressure the molecules are crowded, so their own volume is a significant fraction of the container.'),
           ('Under which conditions does a real gas behave most ideally?', 'High temperature and low pressure', ['Low temperature and high pressure', 'Low temperature and low pressure', 'High temperature and high pressure'], 'Fast-moving, widely spaced molecules barely feel attractions and their own volume is negligible.'),
           ('At the same temperature, how do the average kinetic energies of H<sub>2</sub> and CO<sub>2</sub> molecules compare?', 'They are equal', ['H<sub>2</sub> is larger', 'CO<sub>2</sub> is larger', 'It depends on the pressure'], 'Average kinetic energy depends only on the Kelvin temperature. H<sub>2</sub> molecules move faster but are lighter.'),
           ('Which gas has the largest van der Waals a constant?', 'Cl<sub>2</sub>', ['He', 'N<sub>2</sub>', 'H<sub>2</sub>'], 'Larger, more polarizable molecules attract each other more strongly (a for Cl<sub>2</sub> is 6.49 vs 0.035 for He).'),
           ('Why is PV/nRT less than 1 for CH<sub>4</sub> at 100 atm and 0 °C?', 'Intermolecular attractions reduce the force of wall collisions', ['The molecules occupy volume', 'Collisions are inelastic', 'Some molecules decompose'], 'Attractions pull molecules toward each other, lowering the pressure below the ideal value.'),
           ('If the Kelvin temperature of a gas is doubled, the rms speed', 'increases by a factor of √2', ['doubles', 'quadruples', 'is unchanged'], 'u<sub>rms</sub> ∝ √T.'),
           ('Equal volumes of two gases at the same T and P contain', 'equal numbers of molecules', ['equal masses', 'equal densities', 'molecules with equal speeds'], 'Avogadro\'s law.'),
           ('A gas is heated in a rigid container. What happens to the pressure, and why?', 'It rises because molecules hit the walls harder and more often', ['It falls because molecules spread out', 'It is unchanged because the volume is fixed', 'It rises because the molecules get larger'], 'Higher T means faster molecules: more frequent and more forceful collisions.'),
           ('Which gas diffuses fastest at 25 °C?', 'He', ['Ne', 'N<sub>2</sub>', 'CO<sub>2</sub>'], 'Lowest molar mass, highest speed (rate ∝ 1/√M).'),
           ('In the van der Waals equation, the term nb is subtracted from V because', 'the molecules themselves take up part of the volume', ['molecules attract each other', 'the pressure is too low', 'collisions lose energy'], 'V − nb is the free volume the molecules can move in.')]
    def concept(r):
        s_, a, w, e = r.choice(CON); return mc(s_, a, w, e)
    B.add('g5_kmt', n, 'Kinetic-molecular theory and real gases', concept, 10)

    def vdw(r):
        g = r.choice(list(VDW)); a, b = VDW[g]; nn = round(r.uniform(.5, 3), 2); V = round(r.uniform(.5, 5), 2); t = r.randint(0, 200); T = t + 273.15
        Pi = nn * R * T / V; Pv = nn * R * T / (V - nn * b) - a * nn * nn / V / V
        return fill('Use the van der Waals equation to find the pressure (atm) of %.2f mol of %s in %.2f L at %d °C (a = %s L<sup>2</sup>·atm/mol<sup>2</sup>, b = %s L/mol).' % (nn, cf(g), V, t, a, b), [repr(Pv)],
                    'P = nRT/(V − nb) − an<sup>2</sup>/V<sup>2</sup> = %.3f − %.3f = %s atm (ideal: %s atm).' % (nn * R * T / (V - nn * b), a * nn * nn / V / V, sig(Pv, 3), sig(Pi, 3)), tol=0.01)
    B.add('g5_vdw', n, 'Van der Waals equation', vdw, 30, lv=2)

def re_sub(eq):
    import re
    return re.sub(r'(?<=[A-Za-z)])(\d+)', r'_{\1}', eq)

RANK = []
def _r():
    r = random.Random(51)
    for _ in range(14):
        gs = r.sample(GASES, 4)
        if len({round(mm(x)) for x in gs}) < 4: continue
        o = sorted(gs, key=lambda x: mm(x))
        RANK.append(rank('misc', 'Order these gases from fastest to slowest average speed at 25 °C.', [cf(x) for x in o], 'Lighter molecules move faster (u<sub>rms</sub> ∝ 1/√M): ' + ', '.join('%s %.1f' % (cf(x), mm(x)) for x in o) + ' g/mol.', r))
    for _ in range(6):
        gs = r.sample(GASES, 4)
        if len({round(mm(x)) for x in gs}) < 4: continue
        o = sorted(gs, key=lambda x: -mm(x))
        RANK.append(rank('misc', 'Order these gases from densest to least dense at the same T and P.', [cf(x) for x in o], 'd = PM/RT, so density follows molar mass.', r))
_r()
