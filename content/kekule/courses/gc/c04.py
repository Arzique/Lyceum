from common import *
from chem import AW, NAME, mm, parse, balance
from c01 import CATIONS, ANIONS, ionic
import math, random

CH = dict(n=4, short='Aqueous Reactions', title='Reactions in Aqueous Solution', color='#2dd4bf')

def soluble(c, a):
    """solubility rules: c, a are formula strings of cation and anion"""
    if c in ('Li', 'Na', 'K', 'Rb', 'Cs', 'NH4'): return True
    if a in ('NO3', 'CH3COO', 'ClO4', 'ClO3'): return True
    if a in ('Cl', 'Br', 'I'): return c not in ('Ag', 'Pb', 'Hg2', 'Cu1')
    if a == 'SO4': return c not in ('Ba', 'Sr', 'Pb', 'Ca', 'Ag', 'Hg2')
    if a == 'OH': return c in ('Ba', 'Sr')
    if a in ('CO3', 'PO4', 'S', 'C2O4', 'CrO4', 'SO3'): return False
    return None
SALT_CAT = [('Na', 1, 'sodium'), ('K', 1, 'potassium'), ('NH4', 1, 'ammonium'), ('Ag', 1, 'silver'), ('Pb', 2, 'lead(II)'), ('Ba', 2, 'barium'), ('Ca', 2, 'calcium'), ('Mg', 2, 'magnesium'),
            ('Cu', 2, 'copper(II)'), ('Fe', 3, 'iron(III)'), ('Fe', 2, 'iron(II)'), ('Zn', 2, 'zinc'), ('Al', 3, 'aluminum'), ('Sr', 2, 'strontium'), ('Ni', 2, 'nickel(II)'), ('Co', 2, 'cobalt(II)'), ('Mn', 2, 'manganese(II)')]
SALT_AN = [('NO3', 1, 'nitrate'), ('Cl', 1, 'chloride'), ('Br', 1, 'bromide'), ('I', 1, 'iodide'), ('SO4', 2, 'sulfate'), ('OH', 1, 'hydroxide'), ('CO3', 2, 'carbonate'), ('PO4', 3, 'phosphate'), ('S', 2, 'sulfide'), ('CH3COO', 1, 'acetate'), ('CrO4', 2, 'chromate')]
POLY = {'NO3', 'SO4', 'OH', 'CO3', 'PO4', 'CH3COO', 'CrO4', 'NH4'}
def salt(c, a):
    return ionic((c[0], c[1], c[2], 0), (a[0], a[1], a[2], a[0] in POLY))
def ion_html(f, z):
    return cf(f + '^' + ('' if abs(z) == 1 else str(abs(z))) + ('+' if z > 0 else '-'))

def fig_conduct():
    s = txt(20, 24, 'Electrolytes: does the solution conduct?', 'ti', 'start')
    for i, (lab, sub, glow, ions) in enumerate([('strong electrolyte', 'NaCl(aq): all ions', 1, 10), ('weak electrolyte', 'CH₃COOH(aq): few ions', .35, 3), ('nonelectrolyte', 'C₁₂H₂₂O₁₁(aq): molecules', 0, 0)]):
        x = 30 + i * 205
        s += path('M%d 90 L%d 190 Q%d 200 %d 200 L%d 200 Q%d 200 %d 190 L%d 90' % (x + 20, x + 20, x + 20, x + 30, x + 150, x + 160, x + 160, x + 160), 'b2')
        s += '<rect x="%d" y="115" width="140" height="80" style="fill:rgba(56,189,248,.12)"/>' % (x + 20)
        s += ln(x + 60, 60, x + 60, 170, 'b2') + ln(x + 120, 60, x + 120, 170, 'b2') + ln(x + 60, 60, x + 75, 60, 'b2') + ln(x + 105, 60, x + 120, 60, 'b2')
        s += circ(x + 90, 55, 14, 'rgba(251,191,36,%.2f)' % (0.1 + .8 * glow), '#fbbf24')
        rr = random.Random(i)
        for j in range(ions):
            px, py = x + 30 + rr.random() * 120, 125 + rr.random() * 60
            s += circ(px, py, 5, '#fb7185' if j % 2 else '#38bdf8', 'none') + txt(px, py + 3.5, '+' if j % 2 else '−', 'sm')
        for j in range(8 if ions < 5 else 0):
            px, py = x + 30 + rr.random() * 120, 125 + rr.random() * 60
            s += circ(px, py, 6, 'none', 'currentColor', ' style="opacity:.6"')
        s += txt(x + 90, 222, lab, '') + txt(x + 90, 240, sub, 'sm')
    return svg(640, 255, 'Strong, weak and nonelectrolytes', s)

def fig_titration():
    p = Plot(70, 40, 480, 150, (0, 40), (0, 14))
    p.axes('volume of 0.100 M NaOH added (mL)', 'pH', xt=(0, 10, 20, 30, 40), yt=(0, 2, 4, 6, 8, 10, 12, 14))
    def ph(v):
        na, nb = 25 * .1, v * .1
        if nb < na - 1e-9: return -math.log10((na - nb) / (25 + v))
        if abs(nb - na) < 1e-9: return 7
        return 14 + math.log10((nb - na) / (25 + v))
    p.curve(ph, 0, 40, '#a78bfa', 400)
    p.dot(25, 7); s = p.s + txt(p.X(25) + 8, p.Y(7) + 4, 'equivalence point: 25.0 mL, pH 7', 'sm', 'start')
    s += txt(20, 24, 'Titrating 25.0 mL of 0.100 M HCl with 0.100 M NaOH', 'ti', 'start')
    s += '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" style="fill:rgba(232,121,249,.12)"/>' % (p.X(0), p.Y(10), p.X(40) - p.X(0), p.Y(8.2) - p.Y(10)) + txt(p.X(2), p.Y(9.2), 'phenolphthalein turns pink here (pH 8.2 to 10)', 'sm', 'start')
    return svg(620, 230, 'Strong acid strong base titration curve', s)

def fig_netionic():
    s = txt(20, 24, 'From molecular to net ionic: AgNO₃(aq) + NaCl(aq)', 'ti', 'start')
    X = lambda t: '<tspan style="text-decoration:line-through;fill:#fb7185">%s</tspan>' % t
    rows = [('molecular', 'AgNO₃(aq) + NaCl(aq) → AgCl(s) + NaNO₃(aq)'),
            ('complete ionic', 'Ag⁺ + %s + %s + Cl⁻ → AgCl(s) + %s + %s' % (X('NO₃⁻'), X('Na⁺'), X('Na⁺'), X('NO₃⁻'))),
            ('net ionic', 'Ag⁺(aq) + Cl⁻(aq) → AgCl(s)')]
    for i, (a, b) in enumerate(rows):
        y = 62 + i * 46
        s += txt(30, y, a, 'sm', 'start') + txt(150, y, b, '', 'start', raw=True)
    s += txt(320, 186, 'Na⁺ and NO₃⁻ appear unchanged on both sides: spectator ions, crossed out.', 'sm')
    return svg(640, 200, 'Writing a net ionic equation', s)

def lesson():
    L = md('''
Most of the chemistry in labs, oceans and living cells happens in water. This chapter covers how to describe solutions (molarity and dilution), which substances break into ions, and the three big classes of reactions in water: **precipitation**, **acid–base** and **oxidation–reduction**. It ends with titration, the standard way to measure an unknown concentration.

## 1. Solutions and molarity
A **solution** is a homogeneous mixture: the **solvent** is the component present in larger amount (here water) and the **solutes** are dissolved in it. The most useful concentration unit is **molarity**:

<p class="mono" style="text-align:center">M = moles of solute / liters of solution</p>

Note that the volume is of the whole solution, not of the water added. To make 250.0 mL of 0.150 M NaCl, weigh 0.250 L × 0.150 mol/L × 58.44 g/mol = 2.19 g NaCl, dissolve it, and add water up to the mark of a 250 mL volumetric flask.

Because M = n/V, molarity is a conversion factor between volume and moles: n = M × V. This is the solution entry on the mole road map from Chapter 2.

## 2. Dilution
Adding solvent does not change the number of moles of solute, so

<p class="mono" style="text-align:center">M_{1}V_{1} = M_{2}V_{2}</p>

To make 500 mL of 0.25 M HCl from 6.0 M stock: V_{1} = (0.25)(500)/6.0 = 21 mL of stock, diluted to 500 mL. (Always add acid to water, not water to acid.)

## 3. Electrolytes
A solute that produces ions in water is an **electrolyte**, and its solution conducts electricity.
- **Strong electrolytes** dissociate completely: soluble ionic compounds, strong acids and strong bases.
- **Weak electrolytes** ionize only slightly: weak acids (CH_{3}COOH, HF) and weak bases (NH_{3}).
- **Nonelectrolytes** dissolve as neutral molecules: sugar, ethanol, urea.
''')
    L += fig(fig_conduct(), '**Figure 1.** The bulb glows brightly when there are many ions, dimly with a weak electrolyte, and not at all with a nonelectrolyte.')
    L += md('''
When an ionic compound dissolves, count the ions: 0.10 M Na_{2}SO_{4} gives 0.20 M Na^{+} and 0.10 M SO_{4}^{2−}, 0.30 M ions in total. This count matters again for colligative properties (Chapter 11).

## 4. Precipitation reactions and solubility rules
A **precipitate** is an insoluble solid that forms when two solutions are mixed. Predict precipitation by swapping partners (double displacement) and checking each new combination against the solubility rules (also on the reference sheet):
- Always soluble: compounds of Group 1 cations and NH_{4}^{+}; nitrates, acetates, perchlorates.
- Usually soluble: chlorides, bromides, iodides (except Ag^{+}, Pb^{2+}, Hg_{2}^{2+}); sulfates (except Ba^{2+}, Sr^{2+}, Pb^{2+}, Ca^{2+}, Ag^{+}).
- Usually insoluble: carbonates, phosphates, sulfides, chromates and hydroxides (except with Group 1 or NH_{4}^{+}; Ba(OH)_{2} and Sr(OH)_{2} are fairly soluble).

## 5. Molecular, ionic and net ionic equations
The **molecular equation** writes every substance as a neutral formula. The **complete ionic equation** splits strong electrolytes into their ions and leaves solids, liquids, gases and weak electrolytes intact. Ions that appear unchanged on both sides are **spectator ions**; removing them gives the **net ionic equation**, which shows only the actual chemical change.
''')
    L += fig(fig_netionic(), '**Figure 2.** The same net ionic equation describes mixing any soluble silver salt with any soluble chloride.')
    L += md('''
## 6. Acid–base reactions
In the Arrhenius picture an **acid** produces H^{+} (really H_{3}O^{+}) in water and a **base** produces OH^{−}. In the broader Brønsted–Lowry picture (Chapter 14) an acid donates a proton and a base accepts one, which includes NH_{3} + H_{2}O ⇌ NH_{4}^{+} + OH^{−}.

The six common **strong acids** are HCl, HBr, HI, HNO_{3}, HClO_{4} and H_{2}SO_{4}; all other acids are treated as weak. **Strong bases** are the Group 1 hydroxides and Ca(OH)_{2}, Sr(OH)_{2}, Ba(OH)_{2}.

**Neutralization**: acid + base → salt + water. For any strong acid with any strong base the net ionic equation is H^{+}(aq) + OH^{−}(aq) → H_{2}O(l). With a weak acid, the acid stays intact in the ionic equation: CH_{3}COOH(aq) + OH^{−}(aq) → CH_{3}COO^{−}(aq) + H_{2}O(l).

**Gas-forming reactions**: acids with carbonates or bicarbonates give H_{2}CO_{3}, which falls apart to CO_{2}(g) + H_{2}O; acids with sulfides give H_{2}S(g); bases with ammonium salts give NH_{3}(g).

## 7. Oxidation–reduction
**Oxidation** is loss of electrons; **reduction** is gain ("OIL RIG"). They always occur together. To track electrons, assign **oxidation numbers**:
1) An atom in an element is 0 (Fe, O_{2}, S_{8}).
2) A monatomic ion equals its charge (Na^{+} +1, Cl^{−} −1).
3) F is always −1. O is −2, except −1 in peroxides (H_{2}O_{2}, Na_{2}O_{2}). H is +1 with nonmetals and −1 with metals (NaH).
4) Group 1 metals are +1 and Group 2 metals +2 in compounds.
5) The sum equals the overall charge: zero for a compound, the ion charge for a polyatomic ion.

In SO_{4}^{2−}: S + 4(−2) = −2, so S is +6. In Cr_{2}O_{7}^{2−}: 2Cr + 7(−2) = −2, so Cr is +6.

An element whose oxidation number rises is **oxidized** and is the **reducing agent**; one whose oxidation number falls is **reduced** and is the **oxidizing agent**.

## 8. The activity series
In a single-displacement reaction a metal displaces a metal ion (or H^{+}) that is lower on the **activity series**: Li > K > Ba > Ca > Na > Mg > Al > Mn > Zn > Cr > Fe > Co > Ni > Sn > Pb > (H_{2}) > Cu > Ag > Hg > Pt > Au. Zinc dissolves in HCl (Zn is above H) but copper does not; copper metal does displace silver from AgNO_{3}. Metals above magnesium react with water itself. Chapter 17 explains the series with standard reduction potentials.

## 9. Solution stoichiometry and titration
Combine n = MV with the mole ratio from the balanced equation. In a **titration**, a solution of known concentration (the titrant) is added from a buret to a measured volume of the unknown until the **equivalence point**, where the moles added exactly match the stoichiometry. An **indicator** changes color at the **end point**, ideally very close to the equivalence point.
''')
    L += fig(fig_titration(), '**Figure 3.** pH changes slowly at first, then jumps sharply near the equivalence point. Any indicator that changes color inside the steep region marks it well.')
    L += md('''
For a titration with a 1 : 1 ratio, M_{a}V_{a} = M_{b}V_{b}. For other ratios (H_{2}SO_{4} with NaOH is 1 : 2), go through moles and use the coefficients.
''')
    L += ex('Making a solution', 'How many grams of K_{2}Cr_{2}O_{7} are needed for 500.0 mL of 0.0250 M solution?', 'n = 0.5000 L × 0.0250 mol/L = 0.01250 mol; × 294.18 g/mol = **3.68 g**.')
    L += ex('Precipitate and net ionic equation', 'Predict the product when Pb(NO_{3})_{2}(aq) and KI(aq) are mixed, and write the net ionic equation.',
            'Swap partners: PbI_{2} and KNO_{3}. KNO_{3} is soluble (Group 1, nitrate); PbI_{2} is an iodide exception, so it precipitates (bright yellow). Net ionic: **Pb^{2+}(aq) + 2I^{−}(aq) → PbI_{2}(s)**.')
    L += ex('Oxidation numbers and agents', 'In 2MnO_{4}^{−} + 5H_{2}C_{2}O_{4} + 6H^{+} → 2Mn^{2+} + 10CO_{2} + 8H_{2}O, what is oxidized and what is the oxidizing agent?',
            'Mn goes from +7 to +2 (reduced), so **MnO_{4}^{−} is the oxidizing agent**. C goes from +3 in oxalic acid to +4 in CO_{2}, so **carbon is oxidized** and H_{2}C_{2}O_{4} is the reducing agent.')
    L += ex('A titration', 'Titrating 20.00 mL of H_{2}SO_{4} takes 31.45 mL of 0.1050 M NaOH. What is [H_{2}SO_{4}]?',
            'H_{2}SO_{4} + 2NaOH → Na_{2}SO_{4} + 2H_{2}O. mol NaOH = 0.03145 × 0.1050 = 3.302 × 10^{−3}; mol H_{2}SO_{4} = 1.651 × 10^{−3}; ÷ 0.02000 L = **0.08256 M**.')
    L += ex('Mass of precipitate', '50.0 mL of 0.200 M BaCl_{2} is mixed with 40.0 mL of 0.300 M Na_{2}SO_{4}. What mass of BaSO_{4} forms?',
            'Ba^{2+}: 0.0100 mol; SO_{4}^{2−}: 0.0120 mol; 1 : 1, so Ba^{2+} is limiting. 0.0100 mol × 233.39 g/mol = **2.33 g BaSO_{4}**.')
    L += md('''
## 10. Common mistakes
- Using the volume of water added instead of the final solution volume in M = n/V.
- Splitting weak acids, solids, gases or water into ions in an ionic equation.
- Forgetting that each formula unit can give several ions: [Cl^{−}] in 0.10 M CaCl_{2} is 0.20 M.
- Assuming a 1 : 1 ratio in every titration. Diprotic acids and Ba(OH)_{2} change the ratio.
- Calling the substance that is oxidized the oxidizing agent. It is the reducing agent.
- Giving O −2 in a peroxide or H +1 in a metal hydride.

## 11. Check yourself
- What is the concentration of each ion in 0.040 M Al_{2}(SO_{4})_{3}?
- Will a precipitate form when solutions of Na_{2}CO_{3} and CaCl_{2} are mixed? Write the net ionic equation.
- Assign oxidation numbers to every atom in NH_{4}NO_{3}.
- Will iron metal react with ZnSO_{4} solution? With CuSO_{4}?
- 25.00 mL of a Ba(OH)_{2} solution needs 18.30 mL of 0.1200 M HCl. What is [Ba(OH)_{2}]?

## Summary
- M = mol/L of solution; n = MV; dilution M_{1}V_{1} = M_{2}V_{2}.
- Strong electrolytes: soluble salts, strong acids and bases. Weak: weak acids and bases. Non: molecular solutes.
- Precipitation: swap partners, apply solubility rules. Net ionic equations drop spectator ions.
- Six strong acids; strong bases are Group 1 and heavy Group 2 hydroxides. Strong acid + strong base: H^{+} + OH^{−} → H_{2}O.
- Redox: oxidation numbers track electrons. Oxidized = reducing agent; reduced = oxidizing agent. Activity series predicts displacement.
- Titration: moles of titrant at equivalence follow the balanced equation.
''')
    return L

CARDS = [
    ('Molarity', 'moles of solute per liter of solution'),
    ('Dilution', 'M<sub>1</sub>V<sub>1</sub> = M<sub>2</sub>V<sub>2</sub>'),
    ('Six strong acids', 'HCl, HBr, HI, HNO<sub>3</sub>, HClO<sub>4</sub>, H<sub>2</sub>SO<sub>4</sub>'),
    ('Strong bases', 'Group 1 hydroxides; Ca(OH)<sub>2</sub>, Sr(OH)<sub>2</sub>, Ba(OH)<sub>2</sub>'),
    ('Always soluble', 'Group 1 and NH<sub>4</sub><sup>+</sup> compounds; nitrates, acetates, perchlorates'),
    ('Chloride/bromide/iodide exceptions', 'Ag<sup>+</sup>, Pb<sup>2+</sup>, Hg<sub>2</sub><sup>2+</sup>'),
    ('Insoluble sulfates', 'Ba<sup>2+</sup>, Sr<sup>2+</sup>, Pb<sup>2+</sup>, Ca<sup>2+</sup> (slightly), Ag<sup>+</sup>'),
    ('Spectator ion', 'An ion present unchanged on both sides of a complete ionic equation'),
    ('OIL RIG', 'Oxidation Is Loss, Reduction Is Gain (of electrons)'),
    ('Oxidizing agent', 'The species that is reduced (it takes electrons)'),
    ('Oxidation number of O in H<sub>2</sub>O<sub>2</sub>', '−1 (peroxide)'),
    ('Net ionic: strong acid + strong base', 'H<sup>+</sup>(aq) + OH<sup>−</sup>(aq) → H<sub>2</sub>O(l)'),
    ('Equivalence point', 'Moles of titrant exactly match the analyte by the balanced equation'),
]

OXN = [  # formula (html via cf), element, value
    ('SO4^2-', 'S', 6), ('SO3^2-', 'S', 4), ('H2S', 'S', -2), ('S8', 'S', 0), ('S2O3^2-', 'S', 2), ('S4O6^2-', 'S', 2.5), ('NO3^-', 'N', 5), ('NO2^-', 'N', 3), ('NH3', 'N', -3), ('N2O', 'N', 1),
    ('NO', 'N', 2), ('NO2', 'N', 4), ('N2H4', 'N', -2), ('NH4^+', 'N', -3), ('HNO3', 'N', 5), ('Cr2O7^2-', 'Cr', 6), ('CrO4^2-', 'Cr', 6), ('Cr2O3', 'Cr', 3), ('MnO4^-', 'Mn', 7), ('MnO2', 'Mn', 4),
    ('MnO4^2-', 'Mn', 6), ('ClO4^-', 'Cl', 7), ('ClO3^-', 'Cl', 5), ('ClO2^-', 'Cl', 3), ('ClO^-', 'Cl', 1), ('Cl2', 'Cl', 0), ('HCl', 'Cl', -1), ('H2O2', 'O', -1), ('OF2', 'O', 2), ('Na2O2', 'O', -1),
    ('NaH', 'H', -1), ('CaH2', 'H', -1), ('CH4', 'C', -4), ('CO2', 'C', 4), ('CO', 'C', 2), ('CH3OH', 'C', -2), ('HCHO', 'C', 0), ('HCOOH', 'C', 2), ('C2O4^2-', 'C', 3), ('CO3^2-', 'C', 4),
    ('PO4^3-', 'P', 5), ('H3PO3', 'P', 3), ('PH3', 'P', -3), ('P4O10', 'P', 5), ('Fe3O4', 'Fe', 2.6667), ('Fe2O3', 'Fe', 3), ('K4Fe(CN)6', 'Fe', 2), ('VO2^+', 'V', 5), ('UO2^2+', 'U', 6), ('IO3^-', 'I', 5),
    ('H5IO6', 'I', 7), ('XeF4', 'Xe', 4), ('XeO3', 'Xe', 6), ('BrO3^-', 'Br', 5), ('AsO4^3-', 'As', 5), ('SiO2', 'Si', 4), ('Al2O3', 'Al', 3), ('TiCl4', 'Ti', 4), ('Cu2O', 'Cu', 1), ('PbO2', 'Pb', 4)]
ACT = ['Li', 'K', 'Ba', 'Ca', 'Na', 'Mg', 'Al', 'Mn', 'Zn', 'Cr', 'Fe', 'Co', 'Ni', 'Sn', 'Pb', 'H', 'Cu', 'Ag', 'Hg', 'Pt', 'Au']
ACT_ION = {'Mg': ('Mg', 2, 'magnesium'), 'Al': ('Al', 3, 'aluminum'), 'Zn': ('Zn', 2, 'zinc'), 'Fe': ('Fe', 2, 'iron(II)'), 'Ni': ('Ni', 2, 'nickel(II)'), 'Sn': ('Sn', 2, 'tin(II)'), 'Pb': ('Pb', 2, 'lead(II)'), 'Cu': ('Cu', 2, 'copper(II)'), 'Ag': ('Ag', 1, 'silver'), 'Co': ('Co', 2, 'cobalt(II)'), 'Mn': ('Mn', 2, 'manganese(II)'), 'Cr': ('Cr', 3, 'chromium(III)')}
ELEC = [('NaCl', 'strong'), ('KNO3', 'strong'), ('HCl', 'strong'), ('HNO3', 'strong'), ('NaOH', 'strong'), ('Ba(OH)2', 'strong'), ('MgSO4', 'strong'), ('HClO4', 'strong'), ('CaCl2', 'strong'), ('NH4Cl', 'strong'), ('HBr', 'strong'), ('K2CO3', 'strong'),
        ('CH3COOH', 'weak'), ('HF', 'weak'), ('NH3', 'weak'), ('HNO2', 'weak'), ('H2CO3', 'weak'), ('HCN', 'weak'), ('H3PO4', 'weak'), ('HCOOH', 'weak'), ('H2S', 'weak'), ('HClO', 'weak'),
        ('C6H12O6', 'non'), ('C2H5OH', 'non'), ('C12H22O11', 'non'), ('CH3OH', 'non'), ('CO(NH2)2', 'non'), ('C3H8O3', 'non'), ('CH3COCH3', 'non')]

def bank(B, n):
    def molarity(r):
        f = r.choice(['NaCl', 'KCl', 'NaOH', 'KMnO4', 'CuSO4', 'C6H12O6', 'K2Cr2O7', 'AgNO3', 'Na2CO3', 'NH4NO3', 'CaCl2', 'KNO3', 'MgSO4', 'Na2SO4', 'KI'])
        M = mm(f); k = r.choice(['M', 'g', 'V'])
        if k == 'M':
            g = round(r.uniform(.5, 40), 2); V = r.choice([100, 250, 500, 1000, 50, 200]); v = g / M / (V / 1000)
            return fill('%.2f g of %s is dissolved in enough water to make %d mL of solution. What is the molarity?' % (g, cf(f), V), [repr(v)], '%.2f/%.2f = %.5f mol ÷ %.3f L = %s M.' % (g, M, g / M, V / 1000, sig(v, 3)), tol=0.01)
        if k == 'g':
            c = round(r.uniform(.01, 2), 3); V = r.choice([100, 250, 500, 1000, 50, 200]); v = c * V / 1000 * M
            return fill('What mass of %s (in grams) is needed to make %d mL of %.3f M solution?' % (cf(f), V, c), [repr(v)], '%.3f L × %.3f mol/L × %.2f g/mol = %s g.' % (V / 1000, c, M, sig(v, 3)), tol=0.01)
        c = round(r.uniform(.05, 2), 3); g = round(r.uniform(.5, 20), 2); v = g / M / c * 1000
        return fill('What volume (in mL) of %.3f M %s contains %.2f g of solute?' % (c, cf(f), g), [repr(v)], '%.2f/%.2f = %.5f mol; V = n/M = %s mL.' % (g, M, g / M, sig(v, 3)), tol=0.01)
    B.add('g4_molarity', n, 'Molarity', molarity, 50)['rush'] = True

    def dil(r):
        M1 = r.choice([6.0, 12.0, 18.0, 3.0, 2.00, 1.00, 0.500]); M2 = round(M1 * r.uniform(.01, .4), 3); V2 = r.choice([100, 250, 500, 1000, 50.0])
        k = r.choice(['V1', 'M2', 'water'])
        if k == 'V1':
            v = M2 * V2 / M1
            return fill('What volume (in mL) of %.2f M stock is needed to make %s mL of %.3f M solution?' % (M1, V2, M2), [repr(v)], 'V<sub>1</sub> = M<sub>2</sub>V<sub>2</sub>/M<sub>1</sub> = (%.3f)(%s)/%.2f = %s mL.' % (M2, V2, M1, sig(v, 3)), tol=0.01)
        V1 = round(r.uniform(2, 50), 1)
        if k == 'M2':
            v = M1 * V1 / V2
            return fill('%.1f mL of %.2f M solution is diluted to %s mL. What is the new concentration (M)?' % (V1, M1, V2), [repr(v)], 'M<sub>2</sub> = M<sub>1</sub>V<sub>1</sub>/V<sub>2</sub> = %s M.' % sig(v, 3), tol=0.01)
        Vw = round(r.uniform(10, 200), 1); v = M1 * V1 / (V1 + Vw)
        return fill('%.1f mL of water is added to %.1f mL of %.2f M solution. What is the new concentration (M)? (Assume volumes add.)' % (Vw, V1, M1), [repr(v)], 'Final volume = %.1f mL; M<sub>2</sub> = %.2f × %.1f/%.1f = %s M.' % (V1 + Vw, M1, V1, V1 + Vw, sig(v, 3)), tol=0.01)
    B.add('g4_dilution', n, 'Dilution', dil, 40)['rush'] = True

    def ions(r):
        c = r.choice(SALT_CAT); a = r.choice(SALT_AN)
        if not soluble(c[0], a[0]): return None
        f, nm = salt(c, a); p = parse(f) if c[0] != 'NH4' and a[0] not in POLY else None
        l = c[1] * a[1] // math.gcd(c[1], a[1]); nc, na = l // c[1], l // a[1]
        M = round(r.uniform(.01, .5), 3)
        k = r.choice(['cat', 'an', 'tot'])
        if k == 'cat': v, what = M * nc, ion_html(c[0], c[1])
        elif k == 'an': v, what = M * na, ion_html(a[0], -a[1])
        else: v, what = M * (nc + na), 'all ions combined'
        return mc('What is the concentration of %s in %.3f M %s?' % (what, M, cf(f)), sig(v, 3) + ' M', [sig(x, 3) + ' M' for x in [M, M * (nc + na), M * nc * na, M * 2, M * 3, M / 2] if abs(x - v) > 1e-12],
                  'Each %s gives %d %s and %d %s: %s M.' % (cf(f), nc, ion_html(c[0], c[1]), na, ion_html(a[0], -a[1]), sig(v, 3)))
    B.add('g4_ions', n, 'Concentrations of ions', ions, 40)['rush'] = True

    def sol(r):
        k = r.choice(['which', 'which', 'mix'])
        if k == 'which':
            insol = []; solu = []
            for _ in range(40):
                c = r.choice(SALT_CAT); a = r.choice(SALT_AN); s_ = soluble(c[0], a[0])
                if s_ is None: continue
                (insol if not s_ else solu).append(salt(c, a))
            want = r.choice(['insoluble', 'soluble'])
            right = (insol if want == 'insoluble' else solu); other = (solu if want == 'insoluble' else insol)
            if not right or len(set(x[0] for x in other)) < 3: return None
            rr = right[0]; ww = list(dict.fromkeys(x for x in other if x[0] != rr[0]))[:3]
            return mc('Which compound is %s in water?' % want, cf(rr[0]), [cf(w[0]) for w in ww], '%s (%s) is %s by the solubility rules; the others are %s.' % (cf(rr[0]), rr[1], want, 'soluble' if want == 'insoluble' else 'insoluble'))
        # mixing two solutions
        while True:
            c1, c2 = r.sample(SALT_CAT, 2); a1, a2 = r.sample(SALT_AN, 2)
            if soluble(c1[0], a1[0]) and soluble(c2[0], a2[0]): break
        p1 = soluble(c1[0], a2[0]); p2 = soluble(c2[0], a1[0])
        if p1 is None or p2 is None: return None
        ppt = [salt(c1, a2)[0]] if not p1 else []
        ppt += [salt(c2, a1)[0]] if not p2 else []
        A, Bb = salt(c1, a1)[0], salt(c2, a2)[0]
        if not ppt: right = 'no precipitate forms'
        elif len(ppt) == 1: right = cf(ppt[0])
        else: right = cf(ppt[0]) + ' and ' + cf(ppt[1])
        wr = [cf(A), cf(Bb), cf(salt(c1, a2)[0]), cf(salt(c2, a1)[0]), 'no precipitate forms']
        return mc('Solutions of %s and %s are mixed. What precipitate forms?' % (cf(A), cf(Bb)), right, [w for w in wr if w != right],
                  'Swap partners: %s and %s. %s is %s; %s is %s.' % (cf(salt(c1, a2)[0]), cf(salt(c2, a1)[0]), cf(salt(c1, a2)[0]), 'soluble' if p1 else 'insoluble', cf(salt(c2, a1)[0]), 'soluble' if p2 else 'insoluble'))
    B.add('g4_solubility', n, 'Solubility rules and precipitates', sol, 60)['rush'] = True

    def netionic(r):
        while True:
            c1, c2 = r.sample(SALT_CAT, 2); a1, a2 = r.sample(SALT_AN, 2)
            if soluble(c1[0], a1[0]) and soluble(c2[0], a2[0]) and soluble(c1[0], a2[0]) is False and soluble(c2[0], a1[0]): break
        P = salt(c1, a2)[0]; l = c1[1] * a2[1] // math.gcd(c1[1], a2[1]); nc, na = l // c1[1], l // a2[1]
        right = '%s%s(aq) + %s%s(aq) → %s(s)' % ('%d' % nc if nc > 1 else '', ion_html(c1[0], c1[1]), '%d' % na if na > 1 else '', ion_html(a2[0], -a2[1]), cf(P))
        wr = ['%s(aq) + %s(aq) → %s(s) + %s(aq)' % (cf(salt(c1, a1)[0]), cf(salt(c2, a2)[0]), cf(P), cf(salt(c2, a1)[0])),
              '%s(aq) + %s(aq) → %s(s)' % (ion_html(c2[0], c2[1]), ion_html(a1[0], -a1[1]), cf(salt(c2, a1)[0])),
              '%s(s) → %s%s(aq) + %s%s(aq)' % (cf(P), '%d' % nc if nc > 1 else '', ion_html(c1[0], c1[1]), '%d' % na if na > 1 else '', ion_html(a2[0], -a2[1])),
              '%s(aq) + %s(aq) → %s(s)' % (ion_html(c1[0], c1[1]), ion_html(a2[0], -a2[1]), cf(P)) if nc + na > 2 else 'no reaction occurs']
        return mc('What is the net ionic equation when %s(aq) and %s(aq) are mixed?' % (cf(salt(c1, a1)[0]), cf(salt(c2, a2)[0])), right, wr,
                  '%s is insoluble and precipitates; %s and %s are spectator ions.' % (cf(P), ion_html(c2[0], c2[1]), ion_html(a1[0], -a1[1])))
    B.add('g4_netionic', n, 'Net ionic equations', netionic, 50)

    def electro(r):
        f, k = r.choice(ELEC)
        names = {'strong': 'strong electrolyte', 'weak': 'weak electrolyte', 'non': 'nonelectrolyte'}
        why = {'strong': 'Soluble ionic compounds, strong acids and strong bases ionize completely.', 'weak': 'Weak acids and weak bases ionize only slightly.', 'non': 'A molecular compound that is not an acid or base dissolves as neutral molecules.'}[k]
        return mc('How does %s behave in water?' % cf(f), names[k], [v for v in names.values() if v != names[k]] + ['insoluble, so no ions'], why)
    B.add('g4_electrolyte', n, 'Strong, weak and nonelectrolytes', electro, 29)['rush'] = True

    def oxnum(r):
        f, el, v = r.choice(OXN)
        fmt = lambda x: ('+' if x > 0 else '') + (('%d' % x) if abs(x - round(x)) < 1e-6 else ('%.2f' % x).rstrip('0')).replace('-', '−')
        wr = [fmt(x) for x in {v + 2, v - 2, -v, v + 1, v - 1} if abs(x - v) > 1e-6]
        return mc('What is the oxidation number of %s in %s?' % (el, cf(f)), fmt(v), wr[:4], 'Use the fixed values (O −2, H +1, F −1, Group 1 +1) and make the sum equal the overall charge: %s is %s.' % (el, fmt(v)), sort='num')
    B.add('g4_oxnum', n, 'Oxidation numbers', oxnum, 60)['rush'] = True

    REDOX = [('Zn + Cu^{2+} → Zn^{2+} + Cu', 'Zn', 'Cu^{2+}'), ('2Al + 3Cl_{2} → 2AlCl_{3}', 'Al', 'Cl_{2}'), ('Fe_{2}O_{3} + 3CO → 2Fe + 3CO_{2}', 'CO', 'Fe_{2}O_{3}'),
             ('2Na + 2H_{2}O → 2NaOH + H_{2}', 'Na', 'H_{2}O'), ('Cl_{2} + 2Br^{−} → 2Cl^{−} + Br_{2}', 'Br^{−}', 'Cl_{2}'), ('CH_{4} + 2O_{2} → CO_{2} + 2H_{2}O', 'CH_{4}', 'O_{2}'),
             ('Cu + 2Ag^{+} → Cu^{2+} + 2Ag', 'Cu', 'Ag^{+}'), ('2Fe^{3+} + Sn^{2+} → 2Fe^{2+} + Sn^{4+}', 'Sn^{2+}', 'Fe^{3+}'), ('MnO_{2} + 4HCl → MnCl_{2} + Cl_{2} + 2H_{2}O', 'HCl', 'MnO_{2}'),
             ('2H_{2}S + SO_{2} → 3S + 2H_{2}O', 'H_{2}S', 'SO_{2}'), ('5Fe^{2+} + MnO_{4}^{−} + 8H^{+} → 5Fe^{3+} + Mn^{2+} + 4H_{2}O', 'Fe^{2+}', 'MnO_{4}^{−}'), ('2Mg + O_{2} → 2MgO', 'Mg', 'O_{2}'),
             ('H_{2} + CuO → Cu + H_{2}O', 'H_{2}', 'CuO'), ('Cr_{2}O_{7}^{2−} + 6I^{−} + 14H^{+} → 2Cr^{3+} + 3I_{2} + 7H_{2}O', 'I^{−}', 'Cr_{2}O_{7}^{2−}'), ('2KClO_{3} → 2KCl + 3O_{2}', 'KClO_{3} (its O)', 'KClO_{3} (its Cl)')]
    def redox(r):
        eq, red, ox = r.choice(REDOX)
        k = r.choice(['oa', 'ra'])
        if k == 'oa': return mc('In %s, what is the oxidizing agent?' % eq, ox, [red, 'neither; this is not a redox reaction', r.choice([x for x in eq.replace('→', '+').split(' + ') if x.strip() not in (ox, red)] or ['H_{2}O'])], 'The oxidizing agent is reduced: its oxidation number falls. %s is reduced; %s is oxidized.' % (ox, red))
        return mc('In %s, which species is oxidized (the reducing agent)?' % eq, red, [ox, 'neither; this is not a redox reaction'], 'The reducing agent loses electrons: its oxidation number rises. %s is oxidized; %s is reduced.' % (red, ox))
    B.add('g4_redox', n, 'Oxidizing and reducing agents', redox, 30)

    def activity(r):
        m = r.choice(['Mg', 'Al', 'Zn', 'Fe', 'Ni', 'Sn', 'Pb', 'Cu', 'Ag', 'Co', 'Mn', 'Cr', 'Au'])
        k = r.choice(['ion', 'acid'])
        if k == 'acid':
            yes = ACT.index(m) < ACT.index('H')
            return mc('Does %s metal dissolve in hydrochloric acid, releasing H<sub>2</sub>?' % NAME.get(m, 'gold' if m == 'Au' else m), 'yes' if yes else 'no', ['no' if yes else 'yes', 'only if heated to boiling', 'only in concentrated acid'],
                      '%s is %s hydrogen in the activity series, so it %s H<sup>+</sup> to H<sub>2</sub>.' % (m, 'above' if yes else 'below', 'reduces' if yes else 'cannot reduce'))
        ions = [x for x in ACT_ION if x != m]
        io = r.choice(ions); yes = ACT.index(m) < ACT.index(io); I = ACT_ION[io]
        sal = salt((I[0], I[1], I[2]), ('NO3', 1, 'nitrate'))[0]
        return mc('Is there a reaction when %s metal is placed in a %s solution?' % (NAME.get(m, 'gold' if m == 'Au' else m), cf(sal)), 'yes: %s displaces %s' % (m, io) if yes else 'no reaction', ['no reaction' if yes else 'yes: %s displaces %s' % (m, io), 'yes: hydrogen gas is released', 'yes: the nitrate is reduced to N<sub>2</sub>'],
                  'A metal displaces ions of any metal below it in the activity series. %s is %s %s.' % (m, 'above' if yes else 'below', io))
    B.add('g4_activity', n, 'Activity series', activity, 40)

    def titr(r):
        acids = [('HCl', 1), ('HNO3', 1), ('H2SO4', 2), ('CH3COOH', 1), ('H3PO4', 3), ('H2C2O4', 2)]
        bases = [('NaOH', 1), ('KOH', 1), ('Ba(OH)2', 2), ('Ca(OH)2', 2)]
        (A, ha), (Bs, ob) = r.choice(acids), r.choice(bases)
        if A == 'H3PO4' and Bs != 'NaOH': return None
        k = r.choice(['Ma', 'Va', 'mass'])
        Mb = round(r.uniform(.05, .5), 4); Vb = round(r.uniform(10, 45), 2); nb = Mb * Vb / 1000; na = nb * ob / ha
        if k == 'Ma':
            Va = r.choice([10.00, 20.00, 25.00, 50.00]); v = na / (Va / 1000)
            return fill('%.2f mL of %s solution is titrated to the equivalence point with %.2f mL of %.4f M %s (all acidic H react). What is the molarity of the acid?' % (Va, cf(A), Vb, Mb, cf(Bs)), [repr(v)],
                        'mol base = %.5f; each gives %d OH<sup>−</sup> and each acid gives %d H<sup>+</sup>, so mol acid = %.5f × %d/%d = %.5f; ÷ %.5f L = %s M.' % (nb, ob, ha, nb, ob, ha, na, Va / 1000, sig(v, 4)), tol=0.005)
        if k == 'Va':
            Ma = round(r.uniform(.05, .5), 4); v = na / Ma * 1000
            return fill('What volume (in mL) of %.4f M %s is needed to neutralize %.2f mL of %.4f M %s?' % (Ma, cf(A), Vb, Mb, cf(Bs)), [repr(v)], 'mol OH<sup>−</sup> = %.5f × %d; mol acid = %.5f; V = %.5f / %.4f = %s mL.' % (nb, ob, na, na, Ma, sig(v, 4)), tol=0.005)
        # KHP
        g = round(r.uniform(.3, .9), 4); nk = g / 204.22; Vb2 = round(r.uniform(15, 45), 2); v = nk / (Vb2 / 1000)
        return fill('A %.4f g sample of KHP (KHC<sub>8</sub>H<sub>4</sub>O<sub>4</sub>, 204.22 g/mol, one acidic H) needs %.2f mL of NaOH to reach the end point. What is the molarity of the NaOH?' % (g, Vb2), [repr(v)],
                    'mol KHP = %.4f/204.22 = %.6f = mol NaOH; ÷ %.5f L = %s M.' % (g, nk, Vb2 / 1000, sig(v, 4)), tol=0.005)
    B.add('g4_titration', n, 'Acid–base titrations', titr, 50)

    def pptmass(r):
        while True:
            c1, c2 = r.sample(SALT_CAT, 2); a1, a2 = r.sample(SALT_AN, 2)
            if soluble(c1[0], a1[0]) and soluble(c2[0], a2[0]) and soluble(c1[0], a2[0]) is False and soluble(c2[0], a1[0]): break
        P = salt(c1, a2)[0]; l = c1[1] * a2[1] // math.gcd(c1[1], a2[1]); nc, na = l // c1[1], l // a2[1]
        S1, S2 = salt(c1, a1)[0], salt(c2, a2)[0]
        l1 = c1[1] * a1[1] // math.gcd(c1[1], a1[1]); cat_per = l1 // c1[1]
        l2 = c2[1] * a2[1] // math.gcd(c2[1], a2[1]); an_per = l2 // a2[1]
        V1, V2 = round(r.uniform(20, 80), 1), round(r.uniform(20, 80), 1); M1, M2 = round(r.uniform(.05, .4), 3), round(r.uniform(.05, .4), 3)
        ncat = V1 / 1000 * M1 * cat_per; nan = V2 / 1000 * M2 * an_per; nP = min(ncat / nc, nan / na); g = nP * mm(P)
        return fill('%.1f mL of %.3f M %s is mixed with %.1f mL of %.3f M %s. What mass of precipitate (in grams) forms?' % (V1, M1, cf(S1), V2, M2, cf(S2)), [repr(g)],
                    'Precipitate: %s (%d %s per %d %s). mol %s = %.5f; mol %s = %.5f. The limiting ion gives %.5f mol %s × %.2f g/mol = %s g.' % (cf(P), nc, ion_html(c1[0], c1[1]), na, ion_html(a2[0], -a2[1]), ion_html(c1[0], c1[1]), ncat, ion_html(a2[0], -a2[1]), nan, nP, cf(P), mm(P), sig(g, 3)), tol=0.015)
    B.add('g4_pptmass', n, 'Precipitation stoichiometry', pptmass, 40, lv=2)

DRILLS = {'oxnum': []}
for f, el, v in OXN:
    if abs(v - round(v)) > 1e-6: continue
    DRILLS['oxnum'].append(drill('Oxidation number of <b>%s</b> in %s' % (el, cf(f)), [str(int(v))], 'Sum of oxidation numbers = overall charge.'))
for f, el, v in [('KMnO4', 'Mn', 7), ('K2Cr2O7', 'Cr', 6), ('Na2S2O3', 'S', 2), ('H2SO4', 'S', 6), ('NaClO', 'Cl', 1), ('HClO4', 'Cl', 7), ('NH4NO3', 'N', -3), ('Ca(ClO2)2', 'Cl', 3), ('LiAlH4', 'Al', 3), ('LiAlH4', 'H', -1),
                 ('BaO2', 'O', -1), ('Fe(CO)5', 'Fe', 0), ('[Co(NH3)6]^3+', 'Co', 3), ('[Fe(CN)6]^4-', 'Fe', 2), ('N2O5', 'N', 5), ('NaN3', 'N', -1), ('HCN', 'C', 2), ('C2H6', 'C', -3), ('C2H4', 'C', -2), ('C2H2', 'C', -1)]:
    DRILLS['oxnum'].append(drill('Oxidation number of <b>%s</b> in %s' % (el, cf(f)), [str(v)], ''))

RANK = []
def _r():
    r = random.Random(41)
    for _ in range(8):
        sal = r.sample([('Na3PO4', 4), ('CaCl2', 3), ('NaCl', 2), ('C6H12O6', 1), ('Al2(SO4)3', 5), ('K2SO4', 3), ('KBr', 2), ('FeCl3', 4)], 4)
        if len({x[1] for x in sal}) < 4: continue
        o = sorted(sal, key=lambda x: -x[1])
        RANK.append(rank('misc', 'Order 0.10 M solutions from highest to lowest total concentration of dissolved particles.', [cf(x[0]) for x in o], 'Count particles per formula unit: ' + ', '.join('%s %d' % (cf(x[0]), x[1]) for x in o) + '.', r))
_r()
