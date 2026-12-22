from common import *
from chem import AW, NAME, mm, parse, balance
import math, random

CH = dict(n=6, short='Thermochemistry', title='Thermochemistry: Heat and Enthalpy', color='#f97316')

CS = [('water', 4.184), ('aluminum', 0.897), ('iron', 0.449), ('copper', 0.385), ('gold', 0.129), ('ethanol', 2.44), ('granite', 0.79), ('glass', 0.84), ('lead', 0.128), ('silver', 0.235), ('ice', 2.09), ('steam', 2.01)]
HF = {'H2O(l)': -285.8, 'H2O(g)': -241.8, 'CO2(g)': -393.5, 'CO(g)': -110.5, 'CH4(g)': -74.8, 'C2H6(g)': -84.7, 'C3H8(g)': -103.8, 'C2H5OH(l)': -277.7, 'C6H12O6(s)': -1273.3,
      'NH3(g)': -46.1, 'NO(g)': 90.3, 'NO2(g)': 33.2, 'SO2(g)': -296.8, 'SO3(g)': -395.7, 'HCl(g)': -92.3, 'CaCO3(s)': -1206.9, 'CaO(s)': -635.1, 'Fe2O3(s)': -824.2, 'Al2O3(s)': -1675.7,
      'C2H4(g)': 52.3, 'C2H2(g)': 226.7, 'CH3OH(l)': -238.7, 'N2O4(g)': 9.2, 'H2O2(l)': -187.8, 'C8H18(l)': -250.1, 'C6H6(l)': 49.0, 'O2(g)': 0, 'N2(g)': 0, 'H2(g)': 0, 'Fe(s)': 0, 'Al(s)': 0, 'C(s)': 0, 'Cl2(g)': 0, 'S(s)': 0, 'MgO(s)': -601.7, 'Mg(s)': 0, 'NaCl(s)': -411.2, 'Na(s)': 0, 'HF(g)': -271.1, 'F2(g)': 0, 'PCl3(g)': -287.0, 'PCl5(g)': -374.9, 'H2S(g)': -20.6}
RXH = [  # reactants, products (with states) for ΔH from ΔHf
    (['CH4(g)', 'O2(g)'], ['CO2(g)', 'H2O(l)']), (['C3H8(g)', 'O2(g)'], ['CO2(g)', 'H2O(l)']), (['C2H6(g)', 'O2(g)'], ['CO2(g)', 'H2O(l)']), (['C2H5OH(l)', 'O2(g)'], ['CO2(g)', 'H2O(l)']),
    (['C6H12O6(s)', 'O2(g)'], ['CO2(g)', 'H2O(l)']), (['CaCO3(s)'], ['CaO(s)', 'CO2(g)']), (['NH3(g)', 'O2(g)'], ['NO(g)', 'H2O(g)']), (['Fe2O3(s)', 'Al(s)'], ['Al2O3(s)', 'Fe(s)']),
    (['SO2(g)', 'O2(g)'], ['SO3(g)']), (['NO(g)', 'O2(g)'], ['NO2(g)']), (['C2H4(g)', 'H2(g)'], ['C2H6(g)']), (['C2H2(g)', 'O2(g)'], ['CO2(g)', 'H2O(l)']), (['CH3OH(l)', 'O2(g)'], ['CO2(g)', 'H2O(l)']),
    (['Fe2O3(s)', 'CO(g)'], ['Fe(s)', 'CO2(g)']), (['H2O2(l)'], ['H2O(l)', 'O2(g)']), (['NO2(g)'], ['N2O4(g)']), (['C8H18(l)', 'O2(g)'], ['CO2(g)', 'H2O(g)']), (['C6H6(l)', 'O2(g)'], ['CO2(g)', 'H2O(l)']),
    (['Mg(s)', 'CO2(g)'], ['MgO(s)', 'C(s)']), (['PCl3(g)', 'Cl2(g)'], ['PCl5(g)']), (['H2S(g)', 'O2(g)'], ['SO2(g)', 'H2O(l)']), (['N2(g)', 'H2(g)'], ['NH3(g)']), (['C2H4(g)', 'O2(g)'], ['CO2(g)', 'H2O(l)'])]
def sp(x): return x.split('(')[0]
def rxh(re_, pr):
    co = balance([sp(x) for x in re_], [sp(x) for x in pr])
    dh = sum(c * HF[x] for c, x in zip(co[len(re_):], pr)) - sum(c * HF[x] for c, x in zip(co, re_))
    return co, dh
def eqs(re_, pr, co):
    f = lambda c, x: ('' if c == 1 else '%d' % c) + cf(sp(x)) + '(' + x.split('(')[1]
    return ' + '.join(f(c, x) for c, x in zip(co, re_)) + ' → ' + ' + '.join(f(c, x) for c, x in zip(co[len(re_):], pr))

def fig_diagram():
    s = txt(20, 24, 'Enthalpy diagrams', 'ti', 'start')
    for i, (lab, hr, hp, dh, col) in enumerate([('exothermic: CH₄ + 2O₂ → CO₂ + 2H₂O', 70, 170, 'ΔH = −890 kJ', '#fb7185'), ('endothermic: CaCO₃ → CaO + CO₂', 170, 80, 'ΔH = +178 kJ', '#38bdf8')]):
        x0 = 40 + i * 310
        s += arrow(x0, 200, x0, 50, 'ax', None, 6) + txt(x0 - 6, 45, 'H', 'sm', 'end')
        s += ln(x0 + 20, hr, x0 + 110, hr, 'b') + txt(x0 + 65, hr - 8, 'reactants', 'sm')
        s += ln(x0 + 150, hp, x0 + 240, hp, 'b') + txt(x0 + 195, hp - 8, 'products', 'sm')
        s += arrow(x0 + 130, hr, x0 + 130, hp, 'b2', col, 8) + txt(x0 + 136, (hr + hp) / 2 + 4, dh, 'sm', 'start')
        s += txt(x0 + 130, 225, lab, 'sm')
    return svg(640, 240, 'Exothermic and endothermic enthalpy diagrams', s)

def fig_cal():
    s = txt(20, 24, 'Two calorimeters', 'ti', 'start')
    # coffee cup
    s += path('M70 70 L80 190 L170 190 L180 70', 'b2') + path('M90 80 L96 180 L154 180 L160 80', 'b2', ' style="stroke-dasharray:3 3"')
    s += '<rect x="96" y="120" width="58" height="60" style="fill:rgba(56,189,248,.2)"/>' + rect(60, 60, 130, 10, 'rgba(148,163,184,.3)', 'none')
    s += ln(140, 30, 140, 160, 'b2') + circ(140, 162, 4, '#fb7185', 'none') + txt(150, 45, 'thermometer', 'sm', 'start')
    s += txt(125, 210, 'coffee-cup (constant P): q = ΔH', 'sm') + txt(125, 226, 'q_{rxn} = −(m c ΔT)_{solution}', 'sm')
    # bomb
    x = 360
    s += rect(x, 60, 200, 135, 'rgba(56,189,248,.12)', 'currentColor', ' rx="8"') + rect(x + 70, 95, 60, 80, 'rgba(148,163,184,.25)', 'currentColor', ' rx="6"')
    s += txt(x + 100, 140, 'steel', 'sm') + txt(x + 100, 154, 'bomb', 'sm') + txt(x + 140, 80, 'water', 'sm', 'end') + ln(x + 175, 30, x + 175, 150, 'b2') + circ(x + 175, 152, 4, '#fb7185', 'none')
    s += path('M%d 110 l-6 -10 l12 0 z' % (x + 100), 'b2') + txt(x + 100, 210, 'bomb (constant V): q = ΔE', 'sm') + txt(x + 100, 226, 'q_{rxn} = −C_{cal} ΔT', 'sm')
    return svg(640, 240, 'Coffee cup and bomb calorimeters', s)

def fig_hess():
    s = txt(20, 24, "Hess's law: the path does not matter", 'ti', 'start')
    lv = [(60, 'C(s) + O₂(g)'), (130, 'CO(g) + ½O₂(g)'), (210, 'CO₂(g)')]
    for y, t in lv: s += ln(200, y, 330, y, 'b') + txt(340, y + 4, t, '', 'start')
    s += arrow(180, 60, 180, 210, 'b2', '#fb7185', 8) + txt(172, 140, 'ΔH = −393.5 kJ', 'sm', 'end') + txt(172, 156, '(one step)', 'sm', 'end')
    s += arrow(265, 62, 265, 128, 'b2', '#38bdf8', 8) + txt(275, 100, '−110.5 kJ', 'sm', 'start')
    s += arrow(265, 132, 265, 208, 'b2', '#38bdf8', 8) + txt(275, 175, '−283.0 kJ', 'sm', 'start')
    s += txt(470, 90, 'Two steps:', 'sm', 'start') + txt(470, 108, '−110.5 + (−283.0)', 'sm', 'start') + txt(470, 126, '= −393.5 kJ', 'sm', 'start') + txt(470, 150, 'Enthalpy is a state function.', 'sm', 'start')
    return svg(640, 230, "Hess's law diagram for carbon burning", s)

def lesson():
    L = md('''
Every chemical reaction either releases energy or absorbs it. Burning fuels, metabolism, cold packs and explosives all come down to the energy stored in chemical bonds. **Thermochemistry** measures those energy changes. This chapter defines the vocabulary (system, heat, work, enthalpy), shows how heat is measured with calorimeters, and gives two ways to find reaction enthalpies without measuring them directly: Hess's law and standard enthalpies of formation.

## 1. Energy, system and surroundings
**Energy** is the capacity to do work or transfer heat. **Kinetic energy** is energy of motion (½mv^{2}); **potential energy** is stored energy of position or composition, including the energy in chemical bonds. The SI unit is the joule (J); 1 calorie = 4.184 J exactly, and a food Calorie (capital C) is 1 kcal.

The **system** is the part of the universe we study (the reacting chemicals); the **surroundings** are everything else (the flask, the water, the room). Energy moves between them as **heat** (q), transfer caused by a temperature difference, or as **work** (w), such as a gas pushing back the atmosphere.

## 2. The first law of thermodynamics
Energy is conserved. The change in the system's **internal energy** is

<p class="mono" style="text-align:center">ΔE = q + w</p>

with signs from the system's point of view: q > 0 when the system absorbs heat, w > 0 when work is done on the system. A gas expanding against a constant external pressure does work w = −P_{ext}ΔV (1 L·atm = 101.3 J).

Internal energy is a **state function**: its change depends only on the initial and final states, not on the path. Heat and work separately are not state functions.

## 3. Enthalpy
Most reactions happen open to the atmosphere, at constant pressure. For that case chemists use **enthalpy**, H = E + PV, because the heat absorbed at constant pressure equals ΔH:

<p class="mono" style="text-align:center">q_{P} = ΔH</p>

A reaction with ΔH < 0 is **exothermic** (releases heat; the surroundings warm up). ΔH > 0 is **endothermic** (absorbs heat; the surroundings cool). ΔH and ΔE differ only by the PV work, which is small unless gases are made or consumed.
''')
    L += fig(fig_diagram(), '**Figure 1.** In an exothermic reaction the products lie lower in enthalpy than the reactants; in an endothermic one, higher.')
    L += md('''
## 4. Thermochemical equations
A **thermochemical equation** is a balanced equation with its ΔH:

<p class="mono" style="text-align:center">CH_{4}(g) + 2O_{2}(g) → CO_{2}(g) + 2H_{2}O(l)   ΔH = −890 kJ</p>

Three rules follow because enthalpy is extensive and a state function:
- ΔH scales with the amounts: doubling the equation doubles ΔH. The value means "per mole of reaction as written": 890 kJ per mole of CH_{4}, or per 2 mol O_{2}.
- Reversing the equation changes the sign of ΔH.
- States matter: forming H_{2}O(g) instead of H_{2}O(l) releases 44 kJ/mol less, the enthalpy needed to vaporize water.

So ΔH works as a stoichiometric factor: burning 4.00 g of CH_{4} (0.249 mol) releases 0.249 × 890 = 222 kJ.

## 5. Heat capacity and calorimetry
Adding heat raises temperature by an amount that depends on the substance:

<p class="mono" style="text-align:center">q = m c ΔT   (or q = C ΔT for a whole object)</p>

The **specific heat** c is the heat to raise 1 g by 1 °C; water's is unusually large, 4.184 J/(g·°C), which is why oceans moderate climate. Metals have small specific heats and heat up quickly. **Heat capacity** C (J/°C) belongs to a whole object; **molar heat capacity** is per mole.

A **calorimeter** measures heat flow. Whatever heat the reaction releases, the calorimeter contents absorb: q_{rxn} = −q_{cal}.
''')
    L += fig(fig_cal(), '**Figure 2.** A coffee-cup calorimeter runs at constant pressure and measures ΔH directly. A bomb calorimeter runs at constant volume and measures ΔE; its heat capacity is found by burning a standard such as benzoic acid.')
    L += md('''
When a hot object is dropped into cooler water, heat lost = heat gained: m_{1}c_{1}(T_{f} − T_{1}) + m_{2}c_{2}(T_{f} − T_{2}) = 0. Solve for T_{f}, which must lie between the two starting temperatures.

## 6. Hess's law
Because ΔH is a state function, if a reaction can be written as the sum of other reactions, its ΔH is the sum of their ΔH values. To use Hess's law, rearrange the given equations (reverse some, multiply others) until they add up to the target equation, applying the same operations to each ΔH.
''')
    L += fig(fig_hess(), '**Figure 3.** Burning carbon straight to CO_{2}, or first to CO and then to CO_{2}, gives the same total enthalpy change.')
    L += md('''
## 7. Standard enthalpies of formation
The **standard enthalpy of formation**, ΔH°_{f}, is the enthalpy change to form one mole of a compound from its elements in their standard states (the most stable form at 1 bar and the stated temperature, usually 25 °C): for water, H_{2}(g) + ½O_{2}(g) → H_{2}O(l), ΔH°_{f} = −285.8 kJ/mol. By definition ΔH°_{f} = 0 for an element in its standard state (O_{2}(g), C(graphite), Fe(s), Br_{2}(l)), but not for O_{3}(g), C(diamond) or Br_{2}(g).

Any reaction's standard enthalpy then follows from a table (see the reference sheet):

<p class="mono" style="text-align:center">ΔH°_{rxn} = Σ n ΔH°_{f}(products) − Σ n ΔH°_{f}(reactants)</p>

This is Hess's law in disguise: decompose the reactants into elements (minus their formation enthalpies), then build the products (plus theirs).

## 8. Fuels and foods
The **fuel value** of a substance is the heat released per gram when it burns. Fats give about 38 kJ/g (9 Cal/g); carbohydrates and proteins about 17 kJ/g (4 Cal/g). Hydrogen has the highest fuel value per gram of any fuel, 142 kJ/g, though it is bulky to store.
''')
    L += ex('Heat to warm a sample', 'How much heat is needed to warm 250 g of water from 22.0 °C to 98.0 °C?', 'q = mcΔT = 250 × 4.184 × 76.0 = 79,500 J = **79.5 kJ**.')
    L += ex('Final temperature', 'A 45.0 g piece of iron at 150.0 °C is dropped into 120.0 g of water at 20.0 °C. Find the final temperature.',
            '45.0(0.449)(T_{f} − 150.0) + 120.0(4.184)(T_{f} − 20.0) = 0 → 20.21T_{f} − 3031 + 502.1T_{f} − 10,042 = 0 → T_{f} = 13,073/522.3 = **25.0 °C**. Water\'s large heat capacity keeps the change small.')
    L += ex('Coffee-cup calorimetry', '50.0 mL of 1.00 M HCl and 50.0 mL of 1.00 M NaOH, both at 21.0 °C, are mixed; the temperature rises to 27.6 °C. Find ΔH of neutralization per mole of water. (Use 100.0 g and c = 4.184 J/(g·°C).)',
            'q_{soln} = 100.0 × 4.184 × 6.6 = 2,760 J. q_{rxn} = −2,760 J for 0.0500 mol H_{2}O, so ΔH = −2.76 kJ/0.0500 mol = **−55 kJ/mol** (the accepted value is −56).')
    L += ex("Hess's law", 'Find ΔH for C_{2}H_{4}(g) + H_{2}(g) → C_{2}H_{6}(g) from the combustion enthalpies: C_{2}H_{4} −1411 kJ, H_{2} −286 kJ, C_{2}H_{6} −1560 kJ per mole.',
            'Burn C_{2}H_{4} and H_{2} as written (−1411 − 286) and run the combustion of C_{2}H_{6} in reverse (+1560): ΔH = −1411 − 286 + 1560 = **−137 kJ**.')
    L += ex('Formation enthalpies', 'Find ΔH° for C_{3}H_{8}(g) + 5O_{2}(g) → 3CO_{2}(g) + 4H_{2}O(l).',
            'ΔH° = [3(−393.5) + 4(−285.8)] − [(−103.8) + 5(0)] = −2323.7 + 103.8 = **−2219.9 kJ**.')
    L += md('''
## 9. Common mistakes
- Sign errors in calorimetry. If the water warms up, the reaction is exothermic: q_{rxn} is negative.
- Forgetting to scale ΔH when you multiply an equation, or to flip its sign when you reverse it.
- Giving elements in their standard states a nonzero ΔH°_{f}, or giving O_{3} or Br_{2}(g) zero.
- Subtracting in the wrong order: products minus reactants.
- Using the mass of solute only, instead of the whole solution, in q = mcΔT for a coffee-cup calorimeter.
- Confusing heat (energy transferred) with temperature (average kinetic energy).

## 10. Check yourself
- A gas absorbs 250 J of heat and expands, doing 90 J of work. What is ΔE?
- 2H_{2}(g) + O_{2}(g) → 2H_{2}O(l), ΔH = −571.6 kJ. How much heat is released when 10.0 g of H_{2} burns?
- Which warms more when 100 J is added to 10 g of each: aluminum or gold?
- Using the reference table, is the decomposition of CaCO_{3} exothermic or endothermic?

## Summary
- ΔE = q + w (signs from the system). At constant P, q = ΔH. Exothermic: ΔH < 0; endothermic: ΔH > 0.
- ΔH scales with amounts, changes sign when reversed, and depends on states.
- q = mcΔT; q_{rxn} = −q_{calorimeter}. Coffee cup gives ΔH; bomb gives ΔE.
- Hess's law: add equations, add ΔH. ΔH° = ΣnΔH°_{f}(products) − ΣnΔH°_{f}(reactants); elements in standard states have ΔH°_{f} = 0.
''')
    return L

CARDS = [
    ('First law', 'ΔE = q + w (q > 0 heat in; w > 0 work done on the system)'),
    ('Pressure–volume work', 'w = −P<sub>ext</sub>ΔV; 1 L·atm = 101.3 J'),
    ('ΔH at constant pressure', 'ΔH = q<sub>P</sub>'),
    ('Exothermic', 'ΔH < 0; releases heat; surroundings warm'),
    ('Specific heat of water', '4.184 J/(g·°C)'),
    ('q = ?', 'm c ΔT'),
    ('Calorimetry sign rule', 'q<sub>rxn</sub> = −q<sub>calorimeter</sub>'),
    ('Hess\'s law', 'If equations add to the target, their ΔH values add'),
    ('Standard enthalpy of formation', 'ΔH for forming 1 mol of compound from elements in standard states'),
    ('ΔH°<sub>rxn</sub> from formation enthalpies', 'Σ nΔH°<sub>f</sub>(products) − Σ nΔH°<sub>f</sub>(reactants)'),
    ('ΔH°<sub>f</sub> of O<sub>2</sub>(g), C(graphite), Br<sub>2</sub>(l)', 'Zero (elements in their standard states)'),
    ('State function', 'Depends only on initial and final states (E, H, not q or w)'),
    ('1 cal and 1 Cal', '1 cal = 4.184 J; 1 Cal = 1 kcal = 4184 J'),
]

def bank(B, n):
    def qmc(r):
        nm, c = r.choice(CS); m = round(r.uniform(5, 500), 1); t1 = r.randint(-10, 40); dT = r.choice([-1, 1]) * round(r.uniform(5, 70), 1)
        if nm == 'ice': t1 = r.randint(-40, -15); dT = round(r.uniform(2, abs(t1) - 1), 1)
        if nm == 'steam': t1 = r.randint(105, 140); dT = round(r.uniform(2, 60), 1)
        if nm == 'water' and not (0 < t1 + dT < 100): return None
        k = r.choice(['q', 'q', 'm', 'dT', 'c'])
        q = m * c * dT
        if k == 'q': return fill('How much heat (in J) is needed to change the temperature of %.1f g of %s from %d °C to %.1f °C? (c = %s J/(g·°C); use a negative sign for heat released.)' % (m, nm, t1, t1 + dT, c), [repr(q)], 'q = mcΔT = %.1f × %s × %.1f = %s J.' % (m, c, dT, sig(q, 3)), tol=0.01)
        if k == 'm': return fill('Adding %s J of heat warms a sample of %s (c = %s J/(g·°C)) by %.1f °C. What is its mass (g)?' % (sig(abs(q), 3), nm, c, abs(dT)), [repr(m)], 'm = q/(cΔT) = %s g.' % sig(m, 3), tol=0.01)
        if k == 'dT': return fill('%s J of heat is added to %.1f g of %s (c = %s J/(g·°C)). By how many degrees does its temperature rise?' % (sig(abs(q), 3), m, nm, c), [repr(abs(dT))], 'ΔT = q/(mc) = %s °C.' % sig(abs(dT), 3), tol=0.01)
        return fill('%s J warms %.1f g of an unknown metal by %.1f °C. What is its specific heat in J/(g·°C)?' % (sig(abs(q), 3), m, abs(dT)), [repr(c)], 'c = q/(mΔT) = %s J/(g·°C) (consistent with %s).' % (sig(c, 3), nm), tol=0.01)
    B.add('g6_qmc', n, 'Heat and specific heat', qmc, 60)['rush'] = True

    def mix(r):
        nm, c = r.choice([x for x in CS if x[0] not in ('water', 'ice', 'steam')]); m1 = round(r.uniform(10, 200), 1); T1 = r.randint(60, 300); m2 = round(r.uniform(50, 400), 1); T2 = r.randint(5, 30)
        if r.random() < .3: nm, c, T1 = 'water', 4.184, r.randint(50, 95)
        Tf = (m1 * c * T1 + m2 * 4.184 * T2) / (m1 * c + m2 * 4.184)
        return fill('%.1f g of %s at %d °C is placed in %.1f g of water at %d °C. What is the final temperature (°C)? (c of %s = %s J/(g·°C); no heat lost.)' % (m1, nm, T1, m2, T2, nm, c), [repr(Tf)],
                    '%.1f(%s)(T<sub>f</sub> − %d) + %.1f(4.184)(T<sub>f</sub> − %d) = 0 → T<sub>f</sub> = %s °C.' % (m1, c, T1, m2, T2, sig(Tf, 3)), tol=0.005)
    B.add('g6_mix', n, 'Final temperature after mixing', mix, 40)

    def coffee(r):
        k = r.choice(['neut', 'dissolve'])
        if k == 'neut':
            V = r.choice([25.0, 50.0, 75.0, 100.0]); M = r.choice([0.500, 1.00, 1.50, 2.00]); dH = -55.8
            nn = V / 1000 * M; m = 2 * V; dT = -dH * 1000 * nn / (m * 4.184); dT = round(dT, 2); v = -m * 4.184 * dT / nn / 1000
            return fill('%.1f mL of %.2f M HCl and %.1f mL of %.2f M NaOH (both at 22.00 °C) are mixed in a coffee-cup calorimeter; the temperature rises by %.2f °C. What is ΔH of neutralization in kJ per mole of water? (Assume %.1f g of solution, c = 4.184 J/(g·°C).)' % (V, M, V, M, dT, m), [repr(v)],
                        'q<sub>soln</sub> = %.1f × 4.184 × %.2f = %.0f J; q<sub>rxn</sub> = −%.0f J for %.4f mol H<sub>2</sub>O; ΔH = %s kJ/mol.' % (m, dT, m * 4.184 * dT, m * 4.184 * dT, nn, sig(v, 3)), tol=0.01)
        salt_, dh, M_ = r.choice([('NH4NO3', 25.7, 80.04), ('KCl', 17.2, 74.55), ('CaCl2', -82.8, 110.98), ('NaOH', -44.5, 40.00), ('KNO3', 34.9, 101.10), ('LiCl', -37.0, 42.39)])
        g = round(r.uniform(2, 12), 2); mw = round(r.uniform(60, 150), 1); dT = -dh * 1000 * g / M_ / ((g + mw) * 4.184); dT = round(dT, 2); v = -(g + mw) * 4.184 * dT / (g / M_) / 1000
        return fill('Dissolving %.2f g of %s in %.1f g of water changes the temperature by %+.2f °C. What is ΔH of solution in kJ/mol? (Use the total mass and c = 4.184 J/(g·°C).)' % (g, cf(salt_), mw, dT), [repr(v)],
                    'q<sub>soln</sub> = %.2f × 4.184 × %.2f = %.0f J; q<sub>rxn</sub> = %.0f J for %.4f mol; ΔH = %s kJ/mol (%s).' % (g + mw, dT, (g + mw) * 4.184 * dT, -(g + mw) * 4.184 * dT, g / M_, sig(v, 3), 'endothermic: the water cooled' if v > 0 else 'exothermic: the water warmed'), tol=0.015)
    B.add('g6_coffee', n, 'Coffee-cup calorimetry', coffee, 40)

    def bomb(r):
        fuel, dE, M_ = r.choice([('C6H5COOH (benzoic acid)', -3227, 122.12), ('C12H22O11 (sucrose)', -5640, 342.30), ('C10H8 (naphthalene)', -5157, 128.17), ('C6H12O6 (glucose)', -2803, 180.16), ('C8H18 (octane)', -5470, 114.23)])
        Cc = round(r.uniform(8, 12), 2); g = round(r.uniform(.4, 1.5), 4); dT = -dE * g / M_ / Cc; dT = round(dT, 3)
        if r.random() < .5:
            v = -Cc * dT / (g / M_)
            return fill('Burning %.4f g of %s in a bomb calorimeter (C<sub>cal</sub> = %.2f kJ/°C) raises the temperature by %.3f °C. What is ΔE of combustion in kJ/mol?' % (g, fuel, Cc, dT), [repr(v)],
                        'q<sub>cal</sub> = %.2f × %.3f = %.3f kJ; q<sub>rxn</sub> = −%.3f kJ for %.5f mol; ΔE = %s kJ/mol.' % (Cc, dT, Cc * dT, Cc * dT, g / M_, sig(v, 4)), tol=0.01)
        v = -dE * g / M_ / dT
        return fill('Burning %.4f g of %s (ΔE<sub>comb</sub> = %d kJ/mol) in a bomb calorimeter raises the temperature by %.3f °C. What is the heat capacity of the calorimeter (kJ/°C)?' % (g, fuel, dE, dT), [repr(v)],
                    'Heat released = %.5f mol × %d kJ/mol = %.3f kJ; C = %.3f/%.3f = %s kJ/°C.' % (g / M_, -dE, -dE * g / M_, -dE * g / M_, dT, sig(v, 4)), tol=0.01)
    B.add('g6_bomb', n, 'Bomb calorimetry', bomb, 40, lv=2)

    def thermo(r):
        re_, pr = r.choice(RXH); co, dh = rxh(re_, pr); eq = eqs(re_, pr, co)
        k = r.choice(['scale', 'rev', 'mass'])
        if k == 'scale':
            f = r.choice([2, 3, 0.5]); v = dh * f
            return mc('%s, ΔH° = %.1f kJ. What is ΔH° for the reaction with every coefficient multiplied by %s?' % (eq, dh, f), '%.1f kJ' % v, ['%.1f kJ' % x for x in [dh, -v, dh / f, -dh]], 'ΔH is extensive: multiplying the equation by %s multiplies ΔH by %s.' % (f, f))
        if k == 'rev':
            return mc('%s, ΔH° = %.1f kJ. What is ΔH° for the reverse reaction?' % (eq, dh), '%+.1f kJ' % -dh, ['%+.1f kJ' % x for x in [dh, dh / 2, -dh * 2]], 'Reversing a reaction changes the sign of ΔH.')
        sub = r.choice(range(len(re_))); x = re_[sub]; g = round(r.uniform(1, 100), 1); v = g / mm(sp(x)) / co[sub] * dh
        return fill('%s, ΔH° = %.1f kJ. How much heat (kJ) is %s when %.1f g of %s reacts? (Give a positive number.)' % (eq, dh, 'released' if dh < 0 else 'absorbed', g, cf(sp(x))), [repr(abs(v))],
                    '%.1f/%.2f = %.4f mol %s; × (%.1f kJ / %d mol) = %s kJ.' % (g, mm(sp(x)), g / mm(sp(x)), cf(sp(x)), dh, co[sub], sig(v, 3)), tol=0.01)
    B.add('g6_thermoeq', n, 'Thermochemical equations', thermo, 60)['rush'] = True

    def hf(r):
        re_, pr = r.choice(RXH); co, dh = rxh(re_, pr); eq = eqs(re_, pr, co)
        data = '; '.join('%s %.1f' % (cf(sp(x)) + '(' + x.split('(')[1], HF[x]) for x in dict.fromkeys(re_ + pr))
        return fill('Using ΔH°<sub>f</sub> values (kJ/mol): %s, find ΔH° (kJ) for %s.' % (data, eq), [repr(dh)],
                    'ΔH° = Σ nΔH°<sub>f</sub>(products) − Σ nΔH°<sub>f</sub>(reactants) = [%s] − [%s] = %.1f kJ.' % (' + '.join('%d(%.1f)' % (c, HF[x]) for c, x in zip(co[len(re_):], pr)), ' + '.join('%d(%.1f)' % (c, HF[x]) for c, x in zip(co, re_)), dh), tol=0.003)
    B.add('g6_hf', n, 'ΔH° from enthalpies of formation', hf, 23)['rush'] = True

    HESS = [  # target, steps (eq, dh), combination coefficients, answer
        ('2C(s) + H_{2}(g) → C_{2}H_{2}(g)', [('C(s) + O_{2}(g) → CO_{2}(g)', -393.5), ('H_{2}(g) + ½O_{2}(g) → H_{2}O(l)', -285.8), ('2C_{2}H_{2}(g) + 5O_{2}(g) → 4CO_{2}(g) + 2H_{2}O(l)', -2598.8)], [2, 1, -0.5]),
        ('N_{2}(g) + 2O_{2}(g) → 2NO_{2}(g)', [('N_{2}(g) + O_{2}(g) → 2NO(g)', 180.6), ('2NO(g) + O_{2}(g) → 2NO_{2}(g)', -114.2)], [1, 1]),
        ('C(s) + ½O_{2}(g) → CO(g)', [('C(s) + O_{2}(g) → CO_{2}(g)', -393.5), ('2CO(g) + O_{2}(g) → 2CO_{2}(g)', -566.0)], [1, -0.5]),
        ('C_{2}H_{4}(g) + H_{2}(g) → C_{2}H_{6}(g)', [('C_{2}H_{4}(g) + 3O_{2}(g) → 2CO_{2}(g) + 2H_{2}O(l)', -1411), ('2H_{2}(g) + O_{2}(g) → 2H_{2}O(l)', -571.6), ('2C_{2}H_{6}(g) + 7O_{2}(g) → 4CO_{2}(g) + 6H_{2}O(l)', -3120)], [1, 0.5, -0.5]),
        ('2S(s) + 3O_{2}(g) → 2SO_{3}(g)', [('S(s) + O_{2}(g) → SO_{2}(g)', -296.8), ('2SO_{2}(g) + O_{2}(g) → 2SO_{3}(g)', -197.8)], [2, 1]),
        ('3C(s) + 4H_{2}(g) → C_{3}H_{8}(g)', [('C_{3}H_{8}(g) + 5O_{2}(g) → 3CO_{2}(g) + 4H_{2}O(l)', -2220), ('C(s) + O_{2}(g) → CO_{2}(g)', -393.5), ('H_{2}(g) + ½O_{2}(g) → H_{2}O(l)', -285.8)], [-1, 3, 4]),
        ('CH_{4}(g) + 2O_{2}(g) → CO_{2}(g) + 2H_{2}O(g)', [('CH_{4}(g) + 2O_{2}(g) → CO_{2}(g) + 2H_{2}O(l)', -890.3), ('H_{2}O(l) → H_{2}O(g)', 44.0)], [1, 2]),
        ('PCl_{5}(g) → PCl_{3}(g) + Cl_{2}(g)', [('P_{4}(s) + 6Cl_{2}(g) → 4PCl_{3}(g)', -1148), ('P_{4}(s) + 10Cl_{2}(g) → 4PCl_{5}(g)', -1500)], [0.25, -0.25]),
        ('2NO_{2}(g) → N_{2}O_{4}(g)', [('N_{2}(g) + 2O_{2}(g) → 2NO_{2}(g)', 66.4), ('N_{2}(g) + 2O_{2}(g) → N_{2}O_{4}(g)', 9.2)], [-1, 1]),
        ('Ca(s) + ½O_{2}(g) + CO_{2}(g) → CaCO_{3}(s)', [('Ca(s) + ½O_{2}(g) → CaO(s)', -635.1), ('CaCO_{3}(s) → CaO(s) + CO_{2}(g)', 178.3)], [1, -1])]
    def hess(r):
        tgt, steps, coef = r.choice(HESS); v = sum(c * d for c, (e, d) in zip(coef, steps))
        st = '; '.join('(%d) %s, ΔH = %s kJ' % (i + 1, e, d) for i, (e, d) in enumerate(steps))
        expl = ' + '.join('%s × (%s)' % (('%g' % c).replace('-', '−'), d) for c, (e, d) in zip(coef, steps))
        how = '; '.join('%s equation %d%s' % ('reverse' if c < 0 else 'use', i + 1, '' if abs(c) == 1 else ' × %g' % abs(c)) for i, c in enumerate(coef))
        return fill('Use Hess\'s law to find ΔH (kJ) for %s, given: %s.' % (tgt, st), [repr(v)], '%s. ΔH = %s = %.1f kJ.' % (how.capitalize(), expl, v), tol=0.003)
    B.add('g6_hess', n, "Hess's law", hess, 10, lv=2)

    def work(r):
        k = r.choice(['dE', 'w', 'q'])
        if k == 'w':
            P = round(r.uniform(.5, 3), 2); V1 = round(r.uniform(1, 10), 1); V2 = round(V1 + r.choice([-1, 1]) * r.uniform(.5, 8), 1)
            if V2 <= 0.2: return None
            v = -P * (V2 - V1) * 101.325
            return fill('A gas %s from %.1f L to %.1f L against a constant external pressure of %.2f atm. What is w in joules? (1 L·atm = 101.3 J)' % ('expands' if V2 > V1 else 'is compressed', V1, V2, P), [repr(v)], 'w = −P<sub>ext</sub>ΔV = −%.2f × (%.1f) L·atm = %s J. %s' % (P, V2 - V1, sig(v, 3), 'Expansion: the system does work, w < 0.' if v < 0 else 'Compression: work is done on the system, w > 0.'), tol=0.01)
        q = r.choice([-1, 1]) * r.randint(50, 900); w = r.choice([-1, 1]) * r.randint(20, 600)
        qd = '%s %d J of heat' % ('absorbs' if q > 0 else 'releases', abs(q)); wd = '%s %d J of work' % ('does' if w < 0 else 'has', abs(w)) + ('' if w < 0 else ' done on it')
        return fill('A system %s and %s. What is ΔE in joules?' % (qd, wd), [repr(q + w)], 'ΔE = q + w = (%+d) + (%+d) = %+d J.' % (q, w, q + w), tol=1e-6)
    B.add('g6_work', n, 'First law: heat, work and ΔE', work, 40)['rush'] = True

    CON = [('A reaction in a beaker makes the beaker feel cold. Which is true?', 'The reaction is endothermic; ΔH > 0', ['The reaction is exothermic; ΔH < 0', 'Heat flows from the system to the surroundings', 'q for the system is negative'], 'The system absorbs heat from the beaker and your hand, so q > 0 and ΔH > 0.'),
           ('Which substance has ΔH°<sub>f</sub> = 0?', 'Br<sub>2</sub>(l)', ['Br<sub>2</sub>(g)', 'O<sub>3</sub>(g)', 'C(diamond)'], 'Only an element in its standard state (most stable form at 1 bar, 25 °C) has ΔH°<sub>f</sub> = 0. Bromine is a liquid; graphite and O<sub>2</sub> are the standard forms of carbon and oxygen.'),
           ('Which of these is a state function?', 'enthalpy', ['heat', 'work', 'the path taken'], 'Enthalpy depends only on the state; q and w depend on the path.'),
           ('Equal masses of copper and water absorb the same amount of heat. Which has the larger temperature change?', 'copper', ['water', 'both the same', 'it depends on the starting temperature'], 'ΔT = q/(mc); copper\'s specific heat (0.385) is much smaller than water\'s (4.184).'),
           ('Which calorimeter measures ΔE directly?', 'a bomb calorimeter (constant volume)', ['a coffee-cup calorimeter (constant pressure)', 'both', 'neither'], 'At constant volume no PV work is done, so q<sub>V</sub> = ΔE.'),
           ('The ΔH for H<sub>2</sub>(g) + ½O<sub>2</sub>(g) → H<sub>2</sub>O(g) is less negative than for forming H<sub>2</sub>O(l) because', 'condensing water vapor to liquid releases additional heat', ['gases have no enthalpy', 'liquids are less stable than gases', 'the reaction is slower'], 'H<sub>2</sub>O(g) → H<sub>2</sub>O(l) is exothermic by 44 kJ/mol.'),
           ('A gas expands at constant temperature against an external pressure. The work w is', 'negative: the system does work on the surroundings', ['positive: work is done on the system', 'zero', 'equal to ΔH'], 'w = −PΔV; ΔV > 0 gives w < 0.'),
           ('Which reaction\'s ΔH° is the standard enthalpy of formation of CO<sub>2</sub>(g)?', 'C(graphite) + O<sub>2</sub>(g) → CO<sub>2</sub>(g)', ['CO(g) + ½O<sub>2</sub>(g) → CO<sub>2</sub>(g)', 'C(diamond) + O<sub>2</sub>(g) → CO<sub>2</sub>(g)', '2C(graphite) + 2O<sub>2</sub>(g) → 2CO<sub>2</sub>(g)'], 'Exactly one mole of product, from elements in their standard states.')]
    def con(r):
        s_, a, w, e = r.choice(CON); return mc(s_, a, w, e)
    B.add('g6_concept', n, 'Enthalpy concepts', con, 8)

RANK = []
def _r():
    r = random.Random(61)
    for _ in range(10):
        s = r.sample(CS, 4)
        if len({x[1] for x in s}) < 4: continue
        o = sorted(s, key=lambda x: x[1])
        RANK.append(rank('misc', 'Equal masses absorb the same heat. Order from largest to smallest temperature rise.', [x[0] for x in o], 'ΔT = q/(mc): smaller specific heat, larger rise. ' + ', '.join('%s %s' % (x[0], x[1]) for x in o) + ' J/(g·°C).', r))
_r()
