from common import *
from chem import AW, NAME, mm, parse, balance
import math, random

CH = dict(n=3, short='Stoichiometry', title='Chemical Reactions and Stoichiometry', color='#34d399')

RX = [  # reactants, products, type
    (['H2', 'O2'], ['H2O'], 'combination'), (['Na', 'Cl2'], ['NaCl'], 'combination'), (['Mg', 'O2'], ['MgO'], 'combination'), (['Al', 'O2'], ['Al2O3'], 'combination'),
    (['N2', 'H2'], ['NH3'], 'combination'), (['SO2', 'O2'], ['SO3'], 'combination'), (['P4', 'O2'], ['P4O10'], 'combination'), (['CaO', 'H2O'], ['Ca(OH)2'], 'combination'),
    (['Fe', 'O2'], ['Fe2O3'], 'combination'), (['Al', 'Br2'], ['AlBr3'], 'combination'), (['Li', 'N2'], ['Li3N'], 'combination'), (['P4', 'Cl2'], ['PCl3'], 'combination'),
    (['KClO3'], ['KCl', 'O2'], 'decomposition'), (['CaCO3'], ['CaO', 'CO2'], 'decomposition'), (['H2O2'], ['H2O', 'O2'], 'decomposition'), (['NaN3'], ['Na', 'N2'], 'decomposition'),
    (['NaHCO3'], ['Na2CO3', 'H2O', 'CO2'], 'decomposition'), (['HgO'], ['Hg', 'O2'], 'decomposition'), (['NH4NO3'], ['N2O', 'H2O'], 'decomposition'), (['Ag2O'], ['Ag', 'O2'], 'decomposition'),
    (['CH4', 'O2'], ['CO2', 'H2O'], 'combustion'), (['C3H8', 'O2'], ['CO2', 'H2O'], 'combustion'), (['C2H6', 'O2'], ['CO2', 'H2O'], 'combustion'), (['C8H18', 'O2'], ['CO2', 'H2O'], 'combustion'),
    (['C2H5OH', 'O2'], ['CO2', 'H2O'], 'combustion'), (['C6H12O6', 'O2'], ['CO2', 'H2O'], 'combustion'), (['C4H10', 'O2'], ['CO2', 'H2O'], 'combustion'), (['C2H2', 'O2'], ['CO2', 'H2O'], 'combustion'),
    (['CH3OH', 'O2'], ['CO2', 'H2O'], 'combustion'), (['C6H6', 'O2'], ['CO2', 'H2O'], 'combustion'), (['C5H12', 'O2'], ['CO2', 'H2O'], 'combustion'), (['C3H6O', 'O2'], ['CO2', 'H2O'], 'combustion'),
    (['Zn', 'HCl'], ['ZnCl2', 'H2'], 'single displacement'), (['Fe', 'CuSO4'], ['FeSO4', 'Cu'], 'single displacement'), (['Al', 'HCl'], ['AlCl3', 'H2'], 'single displacement'),
    (['Cu', 'AgNO3'], ['Cu(NO3)2', 'Ag'], 'single displacement'), (['Na', 'H2O'], ['NaOH', 'H2'], 'single displacement'), (['Cl2', 'NaBr'], ['NaCl', 'Br2'], 'single displacement'),
    (['Mg', 'HCl'], ['MgCl2', 'H2'], 'single displacement'), (['Al', 'Fe2O3'], ['Al2O3', 'Fe'], 'single displacement'), (['Al', 'CuSO4'], ['Al2(SO4)3', 'Cu'], 'single displacement'), (['K', 'H2O'], ['KOH', 'H2'], 'single displacement'),
    (['AgNO3', 'NaCl'], ['AgCl', 'NaNO3'], 'double displacement'), (['BaCl2', 'Na2SO4'], ['BaSO4', 'NaCl'], 'double displacement'), (['Pb(NO3)2', 'KI'], ['PbI2', 'KNO3'], 'double displacement'),
    (['HCl', 'NaOH'], ['NaCl', 'H2O'], 'double displacement'), (['H2SO4', 'KOH'], ['K2SO4', 'H2O'], 'double displacement'), (['CaCl2', 'Na3PO4'], ['Ca3(PO4)2', 'NaCl'], 'double displacement'),
    (['H3PO4', 'Ca(OH)2'], ['Ca3(PO4)2', 'H2O'], 'double displacement'), (['FeCl3', 'NaOH'], ['Fe(OH)3', 'NaCl'], 'double displacement'), (['Na2CO3', 'HCl'], ['NaCl', 'H2O', 'CO2'], 'double displacement'),
    (['Al2(SO4)3', 'Ca(OH)2'], ['Al(OH)3', 'CaSO4'], 'double displacement'),
    (['Fe2O3', 'CO'], ['Fe', 'CO2'], 'other'), (['NH3', 'O2'], ['NO', 'H2O'], 'other'), (['NO2', 'H2O'], ['HNO3', 'NO'], 'other'), (['FeS2', 'O2'], ['Fe2O3', 'SO2'], 'other'),
    (['Cu', 'HNO3'], ['Cu(NO3)2', 'NO', 'H2O'], 'other'), (['KMnO4', 'HCl'], ['KCl', 'MnCl2', 'Cl2', 'H2O'], 'other'), (['Ca3(PO4)2', 'SiO2', 'C'], ['CaSiO3', 'P4', 'CO'], 'other'),
    (['C3H5(NO3)3'], ['N2', 'CO2', 'H2O', 'O2'], 'decomposition'), (['Fe3O4', 'H2'], ['Fe', 'H2O'], 'other'), (['SiCl4', 'H2O'], ['SiO2', 'HCl'], 'other'), (['PCl5', 'H2O'], ['H3PO4', 'HCl'], 'other'),
    (['NH3', 'CuO'], ['Cu', 'N2', 'H2O'], 'other'), (['H2S', 'O2'], ['SO2', 'H2O'], 'combustion'), (['CS2', 'O2'], ['CO2', 'SO2'], 'combustion'), (['B2H6', 'O2'], ['B2O3', 'H2O'], 'combustion')]
RXB = []
for re_, pr, ty in RX:
    co = balance(re_, pr)
    assert co, (re_, pr)
    RXB.append((re_, pr, co, ty))
def eq_html(re_, pr, co, blank=False):
    f = lambda c, s: ('' if (c == 1 and not blank) else ('__ ' if blank else str(c) + ' ')) + cf(s)
    return ' + '.join(f(c, s) for c, s in zip(co, re_)) + ' → ' + ' + '.join(f(c, s) for c, s in zip(co[len(re_):], pr))
# stoichiometry-friendly reactions: (reactants, products) with molar masses available
STO = [r for r in RXB if all(set(parse(s)) <= set(AW) for s in r[0] + r[1]) and r[3] != 'other' or r[0] in (['Fe2O3', 'CO'], ['NH3', 'O2'])]

def fig_particles():
    s = txt(20, 24, 'Limiting reactant at the particle level: 2 H₂ + O₂ → 2 H₂O', 'ti', 'start')
    def H2(x, y): return circ(x - 6, y, 6, 'rgba(255,255,255,.85)', 'none') + circ(x + 6, y, 6, 'rgba(255,255,255,.85)', 'none')
    def O2(x, y): return circ(x - 8, y, 8, '#fb7185', 'none') + circ(x + 8, y, 8, '#fb7185', 'none')
    def W(x, y): return circ(x, y, 9, '#fb7185', 'none') + circ(x - 10, y + 7, 6, 'rgba(255,255,255,.85)', 'none') + circ(x + 10, y + 7, 6, 'rgba(255,255,255,.85)', 'none')
    s += rect(30, 45, 250, 150, 'none', 'currentColor', ' rx="12" style="opacity:.5"') + rect(360, 45, 250, 150, 'none', 'currentColor', ' rx="12" style="opacity:.5"')
    for i, (x, y) in enumerate([(70, 80), (130, 70), (190, 85), (240, 75), (90, 130), (160, 125)]): s += H2(x, y)
    for x, y in [(80, 170), (150, 165), (220, 140), (240, 175)]: s += O2(x, y)
    for x, y in [(400, 80), (460, 75), (520, 85), (580, 78), (410, 130), (480, 125)]: s += W(x, y)
    for x, y in [(560, 158)]: s += O2(x, y)
    s += arrow(290, 120, 350, 120, 'b', None, 8)
    s += txt(155, 215, 'before: 6 H₂, 4 O₂', 'sm') + txt(485, 215, 'after: 6 H₂O, 1 O₂ left over', 'sm')
    s += txt(320, 238, '6 H₂ need only 3 O₂, so H₂ runs out first (limiting) and one O₂ is in excess.', 'sm')
    return svg(640, 250, 'Particle diagram of a limiting reactant', s)

def fig_flow():
    s = txt(20, 24, 'The stoichiometry path', 'ti', 'start')
    xs = [80, 240, 400, 560]; lab = ['grams of A', 'moles of A', 'moles of B', 'grams of B']
    for x, t in zip(xs, lab): s += rect(x - 62, 55, 124, 44, 'rgba(56,189,248,.08)', '#fbbf24' if 'moles' in t else '#38bdf8', ' rx="10"') + txt(x, 82, t)
    for (a, b), t in zip([(142, 178), (302, 338), (462, 498)], ['÷ M(A)', '× mole ratio (B/A)', '× M(B)']):
        s += arrow(a, 77, b, 77, 'b2', None, 7) + txt((a + b) / 2, 125, t, 'sm')
    s += txt(320, 155, 'The mole ratio comes only from the balanced equation\'s coefficients.', 'sm')
    return svg(640, 170, 'Stoichiometry path from grams to grams', s)

def fig_yield():
    p = Plot(70, 45, 500, 130, (0, 10), (0, 5))
    p.axes('grams of Fe₂O₃ added (with 5.00 g Al)', 'g Fe formed', xt=(0, 2, 4, 6, 8, 10), yt=(0, 1, 2, 3, 4, 5))
    # Fe2O3 + 2Al -> Al2O3 + 2Fe. 5 g Al = 0.1853 mol -> needs 0.0927 mol Fe2O3 = 14.8 g... adjust: use 2.00 g Al
    s = txt(20, 24, 'Product formed vs. amount of one reactant', 'ti', 'start')
    alm = 2.00 / 26.982; brk = alm / 2 * 159.69; femax = alm * 55.845
    p.poly([(0, 0), (brk, femax), (10, femax)], '#34d399')
    p.dot(brk, femax)
    s += p.s + txt(p.X(brk) + 8, p.Y(femax) - 10, 'stoichiometric point: %.2f g Fe₂O₃' % brk, 'sm', 'start')
    s += txt(p.X(3.6), p.Y(1.6), 'Fe₂O₃ limiting', 'sm') + txt(p.X(8.2), p.Y(femax) + 20, 'Al limiting: extra Fe₂O₃ does nothing', 'sm')
    s = s.replace('(with 5.00 g Al)', '(with 2.00 g Al)')
    return svg(620, 225, 'Yield versus amount of reactant', s)

def lesson():
    L = md('''
A balanced chemical equation is a recipe written in moles. Once you can balance one, you can answer the questions chemists and engineers actually ask: how much product will this make, how much of each reactant do I need, which one runs out first, and how well did the reaction work? This chapter covers writing and balancing equations, the main reaction types, and the calculations built on them (stoichiometry).

## 1. Chemical equations
An equation lists reactants on the left and products on the right, with physical states in parentheses: (s) solid, (l) liquid, (g) gas, (aq) dissolved in water. The numbers in front are **coefficients**; they count molecules or formula units (and so moles). Subscripts belong to the formulas and must never be changed to balance an equation: changing H_{2}O to H_{2}O_{2} makes a different substance.

A balanced equation has the same number of atoms of each element on both sides (conservation of mass) and the same total charge.

## 2. Balancing by inspection
1) Write correct formulas for everything.
2) Balance elements that appear in only one reactant and one product first; leave H and O for last if they appear in several places, and leave free elements (O_{2}, Fe, Cl_{2}) for the very end, since changing them does not upset anything else.
3) Treat a polyatomic ion that survives unchanged (SO_{4}^{2−}, NO_{3}^{−}) as a single unit.
4) If you end up with a fractional coefficient on a free element, multiply everything by the denominator.
5) Reduce to the smallest whole numbers and check every element.

For a hydrocarbon combustion such as C_{3}H_{8} + O_{2} → CO_{2} + H_{2}O: carbon gives 3 CO_{2}, hydrogen gives 4 H_{2}O, which together need 10 O atoms, so 5 O_{2}: C_{3}H_{8} + 5O_{2} → 3CO_{2} + 4H_{2}O. With C_{2}H_{6} you reach 3.5 O_{2}; double everything: 2C_{2}H_{6} + 7O_{2} → 4CO_{2} + 6H_{2}O.

## 3. Patterns of reactivity
Recognizing a reaction type often tells you the products before you balance.
- **Combination (synthesis)**: A + B → AB. 2Mg + O_{2} → 2MgO.
- **Decomposition**: AB → A + B, often on heating. CaCO_{3} → CaO + CO_{2}.
- **Combustion**: a fuel reacts with O_{2}; a compound of C, H (and O) gives CO_{2} and H_{2}O if oxygen is plentiful (CO or soot if it is not).
- **Single displacement**: an element replaces another in a compound. Zn + 2HCl → ZnCl_{2} + H_{2}. Whether it happens depends on the activity series (Chapter 4).
- **Double displacement (metathesis)**: partners swap. AgNO_{3} + NaCl → AgCl(s) + NaNO_{3}. Precipitation and acid–base neutralization reactions are of this kind (Chapter 4).

## 4. Mole ratios and the stoichiometry path
The coefficients give the mole ratio between any two substances. In N_{2} + 3H_{2} → 2NH_{3}, 3 mol H_{2} react per 1 mol N_{2} and produce 2 mol NH_{3}. Every stoichiometry problem follows the same path:
''')
    L += fig(fig_flow(), '**Figure 1.** Convert what you know to moles, use the mole ratio, convert to what you want. Never apply a mole ratio to grams.')
    L += md('''
## 5. Limiting reactants
Reactants are rarely mixed in exactly the ratio of the equation. The **limiting reactant** is the one that runs out first; it decides how much product forms. The others are **in excess**, and some of each is left over.
''')
    L += fig(fig_particles(), '**Figure 2.** Six H_{2} and four O_{2} molecules. Every two H_{2} use one O_{2}, so the H_{2} is used up after three O_{2} react.')
    L += md('''
Two reliable ways to find the limiting reactant:
- **Product method**: calculate how much product each reactant could make on its own. The smaller amount is the real answer, and that reactant is limiting.
- **Ratio method**: divide the moles of each reactant by its coefficient. The smallest quotient marks the limiting reactant.

Then use the limiting reactant for every other calculation, including how much of the excess reactant is consumed. Leftover excess = starting amount − amount consumed.

The limiting reactant is not necessarily the one with the smaller mass, or even the smaller number of moles; the coefficients matter.
''')
    L += fig(fig_yield(), '**Figure 3.** Adding Fe_{2}O_{3} to a fixed 2.00 g of Al in the thermite reaction Fe_{2}O_{3} + 2Al → Al_{2}O_{3} + 2Fe. Product rises until the reactants are in the 1 : 2 mole ratio; past that point Al is limiting and the line goes flat.')
    L += md('''
## 6. Theoretical, actual and percent yield
The **theoretical yield** is the amount of product the limiting reactant could make if every molecule reacted as written. The **actual yield** is what you collect. Side reactions, incomplete reactions and losses during purification make the actual yield smaller:

<p class="mono" style="text-align:center">percent yield = actual yield / theoretical yield × 100%</p>

A percent yield above 100% means the product is impure (often still wet). For a sequence of steps, the overall yield is the product of the step yields: three steps at 80% give 0.80^{3} = 51% overall.

## 7. Reactions in sequence
When the product of one reaction is a reactant in the next, chain the mole ratios. In the Ostwald process, 4NH_{3} + 5O_{2} → 4NO + 6H_{2}O, then 2NO + O_{2} → 2NO_{2}, then 3NO_{2} + H_{2}O → 2HNO_{3} + NO. Moles of HNO_{3} from 1 mol NH_{3}: 1 × (4/4) × (2/2) × (2/3) = 0.667 mol (if the NO made in the last step is not recycled).
''')
    L += ex('Grams to grams', 'How many grams of O_{2} are needed to burn 15.0 g of propane, C_{3}H_{8}?',
            'C_{3}H_{8} + 5O_{2} → 3CO_{2} + 4H_{2}O. 15.0 g ÷ 44.10 g/mol = 0.3401 mol C_{3}H_{8}; × 5 = 1.701 mol O_{2}; × 32.00 g/mol = **54.4 g O_{2}**.')
    L += ex('Limiting reactant and leftover', '10.0 g of Al reacts with 35.0 g of Cl_{2}: 2Al + 3Cl_{2} → 2AlCl_{3}. Which is limiting, how much AlCl_{3} forms, and how much of the excess remains?',
            'Al: 10.0/26.98 = 0.3706 mol, ÷ 2 = 0.1853. Cl_{2}: 35.0/70.90 = 0.4937 mol, ÷ 3 = 0.1646. Cl_{2} has the smaller quotient: **Cl_{2} is limiting**. AlCl_{3} = 0.4937 × 2/3 = 0.3291 mol × 133.33 g/mol = **43.9 g**. Al used = 0.3291 mol = 8.88 g, so **1.12 g Al** remains. Check: 10.0 + 35.0 = 43.9 + 1.1.')
    L += ex('Percent yield', 'Heating 25.0 g of CaCO_{3} gives 12.8 g of CaO. What is the percent yield?',
            'Theoretical: 25.0/100.09 = 0.2498 mol CaO × 56.08 = 14.01 g. Percent yield = 12.8/14.01 × 100 = **91.4%**.')
    L += ex('Working backward from a target', 'You need 5.00 g of aspirin (180.16 g/mol) from salicylic acid (138.12 g/mol), 1 : 1, and the reaction gives an 80.0% yield. How much salicylic acid should you start with?',
            'Moles of aspirin needed: 5.00/180.16 = 0.02775 mol. At 80.0% yield you must aim for a theoretical 0.02775/0.800 = 0.03469 mol, which needs 0.03469 mol salicylic acid × 138.12 = **4.79 g**.')
    L += md('''
## 8. Common mistakes
- Changing subscripts to balance an equation.
- Using a mole ratio on grams (grams of A × 3/1 is meaningless). Convert to moles first.
- Picking the reactant with the smaller mass as limiting without checking the coefficients.
- Basing the theoretical yield on the excess reactant.
- Forgetting the 2 in diatomic elements (O_{2}, H_{2}, N_{2}, Cl_{2}) when writing equations.
- Reporting percent yield above 100% without questioning the purity of the product.

## 9. Check yourself
- Balance: Fe_{2}O_{3} + C → Fe + CO_{2}. Then: NH_{3} + O_{2} → NO + H_{2}O.
- 4.00 g of H_{2} and 16.0 g of O_{2} react. Which is limiting and what mass of water forms?
- In 2KClO_{3} → 2KCl + 3O_{2}, how many grams of KClO_{3} produce 5.00 g of O_{2}?
- A two-step synthesis has yields of 75% and 60%. What is the overall yield?

## Summary
- Balance with coefficients only; check atoms and charge.
- Reaction types: combination, decomposition, combustion (CO_{2} + H_{2}O), single and double displacement.
- Stoichiometry: grams → moles → mole ratio → moles → grams.
- The limiting reactant gives the least product; compare moles ÷ coefficient. Excess left = start − used.
- Percent yield = actual/theoretical × 100%; overall yield of a sequence is the product of step yields.
''')
    return L

CARDS = [
    ('Can you change subscripts to balance?', 'No. Only coefficients; subscripts define the substance.'),
    ('Complete combustion products of C<sub>x</sub>H<sub>y</sub>O<sub>z</sub>', 'CO<sub>2</sub> and H<sub>2</sub>O'),
    ('Limiting reactant', 'The reactant used up first; it fixes the amount of product'),
    ('Fast test for the limiting reactant', 'Smallest (moles ÷ coefficient)'),
    ('Theoretical yield', 'Product possible from the limiting reactant, assuming complete reaction'),
    ('Percent yield', 'actual / theoretical × 100%'),
    ('Overall yield of a multistep synthesis', 'Product of the step yields (as decimals)'),
    ('Double displacement (metathesis)', 'AB + CD → AD + CB; includes precipitation and neutralization'),
    ('Single displacement', 'A + BC → AC + B (e.g. Zn + 2HCl → ZnCl<sub>2</sub> + H<sub>2</sub>)'),
    ('Stoichiometry path', 'grams A → moles A → (mole ratio) → moles B → grams B'),
]

def bank(B, n):
    def bal(r):
        re_, pr, co, ty = r.choice(RXB)
        k = r.choice(['sum', 'coef', 'coef'])
        if k == 'sum':
            v = sum(co)
            return mc('Balance with the smallest whole numbers: %s. What is the sum of all the coefficients?' % eq_html(re_, pr, co, True), str(v), [str(v + d) for d in r.sample([-3, -2, -1, 1, 2, 3, 4, 5, 6], 9) if v + d >= len(co)][:4],
                      'Balanced: %s. Sum = %s = %d (remember the 1s).' % (eq_html(re_, pr, co), ' + '.join(map(str, co)), v), sort='num')
        sp = re_ + pr; i = r.randrange(len(sp)); v = co[i]
        return mc('When %s is balanced with the smallest whole numbers, what is the coefficient of %s?' % (eq_html(re_, pr, co, True), cf(sp[i])), str(v), [str(x) for x in r.sample([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 13], 6) if x != v],
                  'Balanced: %s.' % eq_html(re_, pr, co), sort='num')
    B.add('g3_balance', n, 'Balancing equations', bal, 70)['rush'] = True

    def rtype(r):
        re_, pr, co, ty = r.choice([x for x in RXB if x[3] != 'other'])
        opts = ['combination', 'decomposition', 'combustion', 'single displacement', 'double displacement']
        why = {'combination': 'Two or more reactants form a single product.', 'decomposition': 'One reactant breaks into simpler substances.', 'combustion': 'A fuel reacts with O<sub>2</sub>, giving oxides (CO<sub>2</sub> and H<sub>2</sub>O for compounds of C and H).',
               'single displacement': 'An element replaces another element in a compound.', 'double displacement': 'Two compounds exchange partners (cations swap anions).'}[ty]
        return mc('What type of reaction is %s?' % eq_html(re_, pr, co), ty, [o for o in opts if o != ty], why)
    B.add('g3_type', n, 'Classifying reactions', rtype, 50)['rush'] = True

    def ratio(r):
        re_, pr, co, ty = r.choice(RXB); sp = re_ + pr
        i, j = r.sample(range(len(sp)), 2); m = round(r.uniform(.2, 6), 2); v = m * co[j] / co[i]
        wr = [m * co[i] / co[j], m, m * co[j], m / co[i] if co[i] > 1 else m * 2, m * (co[j] + 1) / co[i], m / 2]
        return mc('In %s, how many moles of %s %s %.2f mol of %s?' % (eq_html(re_, pr, co), cf(sp[j]), 'react with' if (i < len(re_)) == (j < len(re_)) and j < len(re_) else ('are produced from' if i < len(re_) else 'are needed to make' if j < len(re_) else 'form along with'), m, cf(sp[i])),
                  sig(v, 3) + ' mol', [sig(w, 3) + ' mol' for w in wr], 'Mole ratio from the coefficients: %d %s per %d %s. %.2f × %d/%d = %s mol.' % (co[j], cf(sp[j]), co[i], cf(sp[i]), m, co[j], co[i], sig(v, 3)))
    B.add('g3_ratio', n, 'Mole ratios', ratio, 60)['rush'] = True

    def mass(r):
        re_, pr, co, ty = r.choice(STO); sp = re_ + pr
        i, j = r.sample(range(len(sp)), 2)
        if sp[i] in ('P4',) or sp[j] in ('P4',): pass
        g = round(r.uniform(2, 120), 1); Mi, Mj = mm(sp[i]), mm(sp[j]); v = g / Mi * co[j] / co[i] * Mj
        return fill('In %s, what mass of %s (in grams) %s %.1f g of %s?' % (eq_html(re_, pr, co), cf(sp[j]), 'reacts with' if i < len(re_) and j < len(re_) else ('forms from' if i < len(re_) else ('is needed to make' if j < len(re_) else 'forms along with')), g, cf(sp[i])), [repr(v)],
                    '%.1f g ÷ %.2f g/mol = %.4f mol %s; × %d/%d = %.4f mol %s; × %.2f g/mol = %s g.' % (g, Mi, g / Mi, cf(sp[i]), co[j], co[i], g / Mi * co[j] / co[i], cf(sp[j]), Mj, sig(v, 3)), tol=0.01,
                    h='grams → moles → mole ratio → moles → grams.')
    B.add('g3_mass', n, 'Mass-to-mass stoichiometry', mass, 60)['rush'] = True

    def limit(r):
        re_, pr, co, ty = r.choice([x for x in STO if len(x[0]) == 2])
        a, b = re_; ca, cb = co[0], co[1]; Ma, Mb = mm(a), mm(b)
        ga = round(r.uniform(5, 60), 1); f = r.choice([.5, .7, .85, 1.2, 1.5, 2.2]); gb = round(ga / Ma * cb / ca * Mb * f, 1)
        if gb < .5: return None
        na, nb = ga / Ma, gb / Mb; lim = a if na / ca < nb / cb else b
        P = pr[0]; cp = co[len(re_)]; nP = min(na / ca, nb / cb) * cp; gP = nP * mm(P)
        k = r.choice(['which', 'yield'])
        e = '%s: %.1f/%.2f = %.4f mol, ÷ %d = %.4f. %s: %.1f/%.2f = %.4f mol, ÷ %d = %.4f. The smaller quotient is %s, so it is limiting.' % (cf(a), ga, Ma, na, ca, na / ca, cf(b), gb, Mb, nb, cb, nb / cb, cf(lim))
        if k == 'which':
            return mc('%.1f g of %s and %.1f g of %s react: %s. Which reactant is limiting?' % (ga, cf(a), gb, cf(b), eq_html(re_, pr, co)), cf(lim), [cf(a if lim == b else b), 'neither; they are in the exact ratio', 'cannot tell without the product mass'], e)
        return fill('%.1f g of %s and %.1f g of %s react: %s. What mass of %s (in grams) can form?' % (ga, cf(a), gb, cf(b), eq_html(re_, pr, co), cf(P)), [repr(gP)], e + ' %s = %.4f × %d = %.4f mol × %.2f g/mol = %s g.' % (cf(P), min(na / ca, nb / cb), cp, nP, mm(P), sig(gP, 3)), tol=0.01)
    B.add('g3_limit', n, 'Limiting reactant and theoretical yield', limit, 60)

    def pyield(r):
        re_, pr, co, ty = r.choice(STO); a = re_[0]; P = pr[0]
        g = round(r.uniform(5, 80), 1); th = g / mm(a) * co[len(re_)] / co[0] * mm(P); y = r.uniform(.55, .97); act = round(th * y, 2)
        k = r.choice(['pct', 'act', 'need'])
        if k == 'pct':
            return fill('%.1f g of %s reacts completely (other reactants in excess): %s. %.2f g of %s is collected. What is the percent yield?' % (g, cf(a), eq_html(re_, pr, co), act, cf(P)), [repr(act / th * 100)],
                        'Theoretical: %.1f/%.2f × %d/%d × %.2f = %.3f g. Percent yield = %.2f/%.3f × 100 = %.1f%%.' % (g, mm(a), co[len(re_)], co[0], mm(P), th, act, th, act / th * 100), tol=0.01)
        if k == 'act':
            p = round(y * 100)
            return fill('%s: %.1f g of %s reacts with excess of the other reactant(s) and the yield of %s is %d%%. What mass of %s (in grams) is obtained?' % (eq_html(re_, pr, co), g, cf(a), cf(P), p, cf(P)), [repr(th * p / 100)],
                        'Theoretical: %.3f g; × %.2f = %s g.' % (th, p / 100, sig(th * p / 100, 3)), tol=0.01)
        p = round(y * 100); want = round(r.uniform(2, 50), 1); need = want / (p / 100) / mm(P) * co[0] / co[len(re_)] * mm(a)
        return fill('%s. The yield is %d%%. What mass of %s (in grams) must react to obtain %.1f g of %s?' % (eq_html(re_, pr, co), p, cf(a), want, cf(P)), [repr(need)],
                    'Aim for a theoretical %.1f/%.2f = %.3f g of %s, i.e. %.4f mol; × %d/%d mol %s × %.2f g/mol = %s g.' % (want, p / 100, want / (p / 100), cf(P), want / (p / 100) / mm(P), co[0], co[len(re_)], cf(a), mm(a), sig(need, 3)), tol=0.01)
    B.add('g3_yield', n, 'Percent yield', pyield, 50)['rush'] = True

    def excess(r):
        re_, pr, co, ty = r.choice([x for x in STO if len(x[0]) == 2])
        a, b = re_; ca, cb = co[0], co[1]; Ma, Mb = mm(a), mm(b)
        ga = round(r.uniform(5, 60), 1); f = r.choice([.5, .7, 1.4, 1.8]); gb = round(ga / Ma * cb / ca * Mb * f, 1)
        if gb < .5: return None
        na, nb = ga / Ma, gb / Mb
        if na / ca < nb / cb: lim, ex, nl, cl, nx, cx, Mx, gx = a, b, na, ca, nb, cb, Mb, gb
        else: lim, ex, nl, cl, nx, cx, Mx, gx = b, a, nb, cb, na, ca, Ma, ga
        used = nl / cl * cx * Mx; left = gx - used
        return fill('%.1f g of %s reacts with %.1f g of %s: %s. What mass of the excess reactant (in grams) remains when the reaction is complete?' % (ga, cf(a), gb, cf(b), eq_html(re_, pr, co)), [repr(left)],
                    '%s is limiting (%.4f mol ÷ %d is the smaller quotient). It consumes %.4f × %d/%d = %.4f mol %s = %.3f g. Left: %.1f − %.3f = %s g.' % (cf(lim), nl, cl, nl, cx, cl, nl / cl * cx, cf(ex), used, gx, used, sig(left, 3)), tol=0.015)
    B.add('g3_excess', n, 'Excess reactant remaining', excess, 50, lv=2)

    def seq(r):
        k = r.choice(['overall', 'ostwald', 'steps'])
        if k == 'overall':
            ys = [r.choice([55, 60, 65, 70, 75, 80, 85, 90, 95]) for _ in range(r.choice([2, 3, 4]))]
            v = 100
            for y in ys: v *= y / 100
            return fill('A synthesis has %d steps with yields of %s. What is the overall percent yield?' % (len(ys), ', '.join('%d%%' % y for y in ys)), [repr(v)], 'Multiply the yields as decimals: %s = %.1f%%.' % (' × '.join('%.2f' % (y / 100) for y in ys), v), tol=0.01)
        if k == 'ostwald':
            g = round(r.uniform(10, 200), 0); v = g / mm('NH3') * 2 / 3 * mm('HNO3')
            return fill('Nitric acid is made in three steps: 4NH<sub>3</sub> + 5O<sub>2</sub> → 4NO + 6H<sub>2</sub>O; 2NO + O<sub>2</sub> → 2NO<sub>2</sub>; 3NO<sub>2</sub> + H<sub>2</sub>O → 2HNO<sub>3</sub> + NO. Assuming 100%% yields and no recycling of NO, what mass of HNO<sub>3</sub> (in grams) is made from %d g of NH<sub>3</sub>?' % g, [repr(v)],
                        '%d/17.03 = %.3f mol NH<sub>3</sub> → %.3f mol NO → %.3f mol NO<sub>2</sub> → × 2/3 = %.3f mol HNO<sub>3</sub> × 63.01 = %s g.' % (g, g / 17.031, g / 17.031, g / 17.031, g / 17.031 * 2 / 3, sig(v, 3)), tol=0.01)
        g = round(r.uniform(5, 50), 1); v = g / mm('CaCO3') * mm('CaC2')
        # CaCO3 -> CaO + CO2 ; CaO + 3C -> CaC2 + CO ; CaC2 + 2H2O -> C2H2 + Ca(OH)2
        v = g / mm('CaCO3') * mm('C2H2')
        return fill('Acetylene is made from limestone: CaCO<sub>3</sub> → CaO + CO<sub>2</sub>; CaO + 3C → CaC<sub>2</sub> + CO; CaC<sub>2</sub> + 2H<sub>2</sub>O → C<sub>2</sub>H<sub>2</sub> + Ca(OH)<sub>2</sub>. What mass of C<sub>2</sub>H<sub>2</sub> (in grams) can be made from %.1f g of CaCO<sub>3</sub>?' % g, [repr(v)],
                    'Each step is 1 : 1 for the calcium-containing species, so mol C<sub>2</sub>H<sub>2</sub> = mol CaCO<sub>3</sub> = %.1f/100.09 = %.4f mol; × 26.04 = %s g.' % (g, g / mm('CaCO3'), sig(v, 3)), tol=0.01)
    B.add('g3_seq', n, 'Reactions in sequence and overall yield', seq, 36, lv=2)

DRILLS = {'balance': []}
for re_, pr, co, ty in RXB:
    DRILLS['balance'].append(drill(eq_html(re_, pr, co, True), [', '.join(map(str, co))], 'Balanced: ' + eq_html(re_, pr, co) + '.', h='Count each element on both sides; leave free elements such as O<sub>2</sub> for last.'))

RANK = []
