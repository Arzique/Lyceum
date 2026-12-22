from common import *
import math, random

CH = dict(n=16, short='Thermodynamics', title='Entropy, Free Energy and Spontaneity', color='#facc15')

R = 8.314
# species: ΔHf° (kJ/mol), ΔGf° (kJ/mol), S° (J/(mol·K)) at 298 K
TD = {'H2(g)': (0, 0, 130.7), 'O2(g)': (0, 0, 205.2), 'N2(g)': (0, 0, 191.6), 'C(s)': (0, 0, 5.7), 'H2O(l)': (-285.8, -237.1, 70.0), 'H2O(g)': (-241.8, -228.6, 188.8),
      'CO2(g)': (-393.5, -394.4, 213.8), 'CO(g)': (-110.5, -137.2, 197.7), 'CH4(g)': (-74.8, -50.8, 186.3), 'NH3(g)': (-46.1, -16.5, 192.5), 'NO(g)': (90.3, 86.6, 210.8),
      'NO2(g)': (33.2, 51.3, 240.1), 'N2O4(g)': (9.2, 97.9, 304.3), 'SO2(g)': (-296.8, -300.2, 248.2), 'SO3(g)': (-395.7, -371.1, 256.8), 'CaCO3(s)': (-1206.9, -1128.8, 92.9),
      'CaO(s)': (-635.1, -604.0, 38.2), 'HCl(g)': (-92.3, -95.3, 186.9), 'Cl2(g)': (0, 0, 223.1), 'C2H6(g)': (-84.7, -32.8, 229.6), 'C2H4(g)': (52.3, 68.2, 219.6),
      'C2H5OH(l)': (-277.7, -174.8, 160.7), 'CH3OH(l)': (-238.7, -166.3, 126.8), 'Fe2O3(s)': (-824.2, -742.2, 87.4), 'Fe(s)': (0, 0, 27.3), 'H2O2(l)': (-187.8, -120.4, 109.6),
      'PCl3(g)': (-287.0, -267.8, 311.8), 'PCl5(g)': (-374.9, -305.0, 364.6), 'HI(g)': (26.5, 1.7, 206.6), 'I2(s)': (0, 0, 116.1), 'NH4Cl(s)': (-314.4, -202.9, 94.6),
      'Hg(l)': (0, 0, 75.9), 'HgO(s)': (-90.8, -58.5, 70.3)}
RXS = [([(1, 'N2(g)'), (3, 'H2(g)')], [(2, 'NH3(g)')]), ([(2, 'SO2(g)'), (1, 'O2(g)')], [(2, 'SO3(g)')]), ([(1, 'CaCO3(s)')], [(1, 'CaO(s)'), (1, 'CO2(g)')]),
       ([(1, 'CH4(g)'), (2, 'O2(g)')], [(1, 'CO2(g)'), (2, 'H2O(l)')]), ([(2, 'NO(g)'), (1, 'O2(g)')], [(2, 'NO2(g)')]), ([(1, 'N2O4(g)')], [(2, 'NO2(g)')]),
       ([(2, 'H2O2(l)')], [(2, 'H2O(l)'), (1, 'O2(g)')]), ([(1, 'C2H4(g)'), (1, 'H2(g)')], [(1, 'C2H6(g)')]), ([(1, 'Fe2O3(s)'), (3, 'CO(g)')], [(2, 'Fe(s)'), (3, 'CO2(g)')]),
       ([(1, 'PCl5(g)')], [(1, 'PCl3(g)'), (1, 'Cl2(g)')]), ([(2, 'HgO(s)')], [(2, 'Hg(l)'), (1, 'O2(g)')]), ([(1, 'NH4Cl(s)')], [(1, 'NH3(g)'), (1, 'HCl(g)')]),
       ([(1, 'H2(g)'), (1, 'Cl2(g)')], [(2, 'HCl(g)')]), ([(1, 'C2H5OH(l)'), (3, 'O2(g)')], [(2, 'CO2(g)'), (3, 'H2O(l)')]), ([(1, 'CO(g)'), (2, 'H2(g)')], [(1, 'CH3OH(l)')]),
       ([(2, 'CO(g)'), (1, 'O2(g)')], [(2, 'CO2(g)')]), ([(1, 'H2(g)'), (1, 'I2(s)')], [(2, 'HI(g)')]), ([(4, 'Fe(s)'), (3, 'O2(g)')], [(2, 'Fe2O3(s)')]),
       ([(1, 'C(s)'), (1, 'H2O(g)')], [(1, 'CO(g)'), (1, 'H2(g)')]), ([(1, 'N2(g)'), (1, 'O2(g)')], [(2, 'NO(g)')])]

def sp(x):
    f, ph = x.split('(')
    return cf(f) + '(' + ph
def eqn(rx): return ' + '.join(('%d ' % c if c > 1 else '') + sp(s) for c, s in rx[0]) + ' → ' + ' + '.join(('%d ' % c if c > 1 else '') + sp(s) for c, s in rx[1])
def delta(rx, i): return sum(c * TD[s][i] for c, s in rx[1]) - sum(c * TD[s][i] for c, s in rx[0])
def dngas(rx): return sum(c for c, s in rx[1] if s.endswith('(g)')) - sum(c for c, s in rx[0] if s.endswith('(g)'))

def fig_entropy_T():
    p = Plot(70, 40, 460, 160, (0, 450), (0, 220))
    p.axes('temperature (K)', 'S° of water (J/(mol·K))', xt=(0, 100, 200, 273, 373, 450), yt=(0, 50, 100, 150, 200))
    pts = [(0, 0)] + [(t, 41 * (t / 273) ** 0.8) for t in range(10, 274, 10)] + [(273, 41), (273, 63.0)] + [(t, 63 + 75.3 * math.log(t / 273)) for t in range(283, 374, 10)] + [(373, 86.5), (373, 195.5)] + [(t, 195.5 + 34 * math.log(t / 373)) for t in range(383, 451, 10)]
    p.poly(pts, '#facc15')
    s = txt(20, 24, 'Entropy rises with temperature and jumps at each phase change', 'ti', 'start') + p.s
    s += txt(p.X(150), p.Y(40), 'ice', 'sm') + txt(p.X(323), p.Y(90), 'liquid', 'sm') + txt(p.X(420), p.Y(215), 'steam', 'sm')
    s += txt(p.X(268), p.Y(52), 'melting', 'sm', 'end') + txt(p.X(368), p.Y(150), 'boiling (big jump)', 'sm', 'end')
    s += txt(p.X(5), p.Y(70), 'S = 0 for a perfect crystal at 0 K', 'sm', 'start')
    return svg(620, 245, 'Entropy of water against temperature', s)

def fig_cases():
    s = txt(20, 22, 'ΔG = ΔH − TΔS: the sign of ΔG as temperature rises', 'ti', 'start')
    p = Plot(80, 40, 500, 170, (0, 1000), (-150, 150))
    p.axes('temperature (K)', 'ΔG (kJ)', xt=(0, 500, 1000), yt=(-150, 0, 150))
    p.poly([(0, 0), (1000, 0)], '#94a3b8', 1, '4 4')
    lines = [(-60, 0.06, '#4ade80', 'ΔH < 0, ΔS > 0: always spontaneous'), (60, -0.06, '#fb7185', 'ΔH > 0, ΔS < 0: never spontaneous'),
             (-100, -0.15, '#38bdf8', 'ΔH < 0, ΔS < 0: spontaneous at low T'), (100, 0.15, '#fbbf24', 'ΔH > 0, ΔS > 0: spontaneous at high T')]
    for dh, ds, col, lab in lines:
        p.curve(lambda T, dh=dh, ds=ds: dh - T * ds, 0, 1000, col, 60)
    s += p.s
    for i, (dh, ds, col, lab) in enumerate(lines):
        x = 60 + (i % 2) * 300; y = 268 + (i // 2) * 20
        s += rect(x, y - 6, 16, 4, col, 'none') + txt(x + 22, y, lab, 'sm', 'start')
    s += txt(p.X(667), p.Y(0) - 8, 'T = ΔH/ΔS', 'sm')
    s += txt(p.X(20), p.Y(-130), 'below the dashed line: spontaneous (ΔG < 0)', 'sm', 'start')
    return svg(640, 300, 'Gibbs free energy against temperature for the four sign cases', s)

def fig_G():
    p = Plot(70, 40, 460, 160, (0, 1), (0.2, 1))
    p.axes('extent of reaction (pure reactants → pure products)', 'G')
    GR, GP, c = 0.85, 0.45, 0.25
    f = lambda x: GR * (1 - x) + GP * x + c * (x * math.log(max(x, 1e-12)) + (1 - x) * math.log(max(1 - x, 1e-12)))
    p.curve(f, 0.0, 1.0, '#facc15', 300)
    xm = min((f(i / 1000), i / 1000) for i in range(1, 1000))[1]
    p.dot(xm, f(xm), '#fb7185')
    s = txt(20, 24, 'Free energy is lowest at the equilibrium mixture', 'ti', 'start') + p.s
    s += txt(p.X(xm), p.Y(f(xm)) + 22, 'equilibrium: Q = K, ΔG = 0', 'sm')
    s += txt(p.X(0.3), p.Y(0.78), 'Q < K: the forward reaction lowers G', 'sm', 'start') + txt(p.X(0.99), p.Y(0.62), 'Q > K: reverse lowers G', 'sm', 'end')
    s += txt(p.X(0.02) + 6, p.Y(GR) + 4, 'G° of reactants', 'sm', 'start') + txt(p.X(1.0) - 4, p.Y(GP) - 10, 'G° of products', 'sm', 'end')
    return svg(620, 245, 'Free energy against extent of reaction', s)

def lesson():
    L = md('''
Chapter 6 measured the heat of reactions. Heat alone does not decide whether a process happens: ice melts at room temperature even though melting absorbs heat, and many salts dissolve endothermically. This chapter introduces **entropy**, the second law of thermodynamics and **Gibbs free energy**, which together predict whether a process is **spontaneous** (thermodynamically favorable) and connect thermodynamics to the equilibrium constant.

## 1. Spontaneous processes and entropy
A spontaneous process happens on its own once started, without continuous outside help; its reverse is nonspontaneous. "Spontaneous" says nothing about speed: diamond turning into graphite is spontaneous but immeasurably slow.

**Entropy** (S) measures how energy and matter are dispersed: the number of microscopic arrangements (microstates, W) consistent with the observed state, S = k ln W. Entropy increases when:
- a solid melts or a liquid vaporizes (S_{gas} ≫ S_{liquid} > S_{solid});
- the number of moles of gas increases in a reaction;
- a solid or liquid dissolves (usually);
- temperature rises;
- molecules are larger or more complex (more ways to vibrate and rotate), or atoms are heavier.
''')
    L += fig(fig_entropy_T(), '**Figure 1.** Standard molar entropy of water: the largest jump is vaporization, where the molecules become free to move through the whole container.')
    L += md('''
The **third law**: the entropy of a perfect crystal at 0 K is zero. So, unlike enthalpy, absolute entropies can be tabulated: **standard molar entropies** S° (J/(mol·K)), positive for all substances, even elements. For a reaction,

<p class="mono" style="text-align:center">ΔS°<sub>rxn</sub> = Σ n S°(products) − Σ n S°(reactants)</p>

**Why dispersal wins.** Imagine one molecule in a pair of connected flasks: it is in the left flask half the time. With two molecules, both are on the left a quarter of the time; with N molecules, (½)^{N} of the time. For a mole of gas that probability is so small that the gas never gathers spontaneously in one flask. Spreading out is not driven by a force; it is overwhelmingly more probable, because far more microstates correspond to the spread-out state. The same counting explains why heat flows from hot to cold: energy shared among more particles can be arranged in more ways.

## 2. The second law
In any spontaneous process the **entropy of the universe increases**: ΔS_{univ} = ΔS_{sys} + ΔS_{surr} > 0. The surroundings gain entropy when the system releases heat into them, more so when they are cold:

<p class="mono" style="text-align:center">ΔS<sub>surr</sub> = −ΔH<sub>sys</sub>/T</p>

That is why exothermic reactions tend to be spontaneous, and why a system's entropy can decrease (water freezing) if enough heat flows to the surroundings.

## 3. Gibbs free energy
Multiplying ΔS_{univ} by −T gives a quantity that depends only on the system:

<p class="mono" style="text-align:center">ΔG = ΔH − TΔS</p>

At constant temperature and pressure, **ΔG < 0 means spontaneous**, ΔG > 0 nonspontaneous (the reverse is spontaneous) and ΔG = 0 means equilibrium. The signs of ΔH and ΔS give four cases:
''')
    L += table(['ΔH', 'ΔS', 'ΔG', 'Example'], [
        ['−', '+', 'always −: spontaneous at all T', '2 H_{2}O_{2}(l) → 2 H_{2}O(l) + O_{2}(g)'],
        ['+', '−', 'always +: never spontaneous', '3 O_{2}(g) → 2 O_{3}(g)'],
        ['−', '−', '− at low T, + at high T', 'water freezing; N_{2} + 3 H_{2} → 2 NH_{3}'],
        ['+', '+', '+ at low T, − at high T', 'ice melting; CaCO_{3} → CaO + CO_{2}']])
    L += fig(fig_cases(), '**Figure 2.** ΔG against T is a straight line with intercept ΔH and slope −ΔS. Where it crosses zero, T = ΔH/ΔS.')
    L += md('''
The temperature where the sign changes is found by setting ΔG = 0: **T = ΔH/ΔS** (watch units: ΔH in kJ, ΔS in J/K). At a phase transition this is the melting or boiling point: T_{b} = ΔH_{vap}/ΔS_{vap}.

**Standard free energies of formation** ΔG°_{f} work like ΔH°_{f}: ΔG°_{rxn} = Σ nΔG°_{f}(products) − Σ nΔG°_{f}(reactants), with ΔG°_{f} = 0 for elements in their standard states. Alternatively use ΔG° = ΔH° − TΔS°, which also estimates ΔG° at other temperatures (assuming ΔH° and ΔS° stay roughly constant).

ΔG is the maximum useful work a process can do. A nonspontaneous reaction can be driven by **coupling** it to a strongly spontaneous one; in cells, the hydrolysis of ATP (ΔG° ≈ −30.5 kJ/mol) drives many biosynthetic steps.

## 4. Free energy and equilibrium
Under nonstandard conditions,

<p class="mono" style="text-align:center">ΔG = ΔG° + RT ln Q</p>

At equilibrium ΔG = 0 and Q = K, so

<p class="mono" style="text-align:center">ΔG° = −RT ln K    K = e<sup>−ΔG°/RT</sup></p>

ΔG° < 0 means K > 1 (products favored); ΔG° > 0 means K < 1; ΔG° = 0 means K = 1. Because of the exponential, a ΔG° of −30 kJ at 25 °C already gives K ≈ 2 × 10^{5}. Use R = 8.314 J/(mol·K) and ΔG° in joules.

''')
    L += fig(fig_G(), '**Figure 3.** G of the mixture falls toward the minimum from either side. The minimum sits nearer the products when ΔG° is negative.')
    L += md('''
## 5. How K changes with temperature
Combining ΔG° = −RT ln K with ΔG° = ΔH° − TΔS° gives

<p class="mono" style="text-align:center">ln K = −ΔH°/(RT) + ΔS°/R</p>

A plot of ln K against 1/T is a straight line with slope −ΔH°/R. For an exothermic reaction (ΔH° < 0), K falls as T rises; for an endothermic one, K rises. This is the quantitative version of Le Châtelier's rule for temperature from Chapter 13, and it explains why the Haber process yields less ammonia at high temperature while limestone decomposes only when strongly heated.

**Thermodynamics versus kinetics.** ΔG tells whether a reaction can proceed and how far; it says nothing about how fast. Gasoline and oxygen have an enormously negative ΔG for combustion yet can sit together for years, because the activation energy is high. A spark or a catalyst supplies the path; thermodynamics supplies the destination.
''')
    ex_reset()
    L += ex('Predicting the sign of ΔS', 'Predict the sign of ΔS for (a) 2 SO_{2}(g) + O_{2}(g) → 2 SO_{3}(g); (b) NH_{4}Cl(s) → NH_{3}(g) + HCl(g); (c) H_{2}O(l) → H_{2}O(s).',
            '(a) 3 mol gas → 2 mol gas: **negative**. (b) solid → 2 mol gas: **positive**. (c) freezing: **negative**.')
    L += ex('ΔS° and ΔG° from tables', 'For N_{2}(g) + 3 H_{2}(g) → 2 NH_{3}(g), find ΔS° and ΔG° at 298 K. (ΔH° = −92.2 kJ)',
            'ΔS° = 2(192.5) − [191.6 + 3(130.7)] = −198.7 J/K. ΔG° = −92.2 − 298(−0.1987) = **−33.0 kJ** (tables of ΔG°_{f}: 2(−16.5) = −33.0 kJ). Spontaneous at 298 K, but less favorable as T rises.')
    L += ex('Crossover temperature', 'CaCO_{3}(s) → CaO(s) + CO_{2}(g): ΔH° = +178.3 kJ, ΔS° = +159.1 J/K. Above what temperature is it spontaneous?',
            'T = ΔH/ΔS = 178,300/159.1 = **1121 K** (848 °C). Lime kilns run above this temperature.')
    L += ex('K from ΔG°', 'For 2 SO_{2} + O_{2} → 2 SO_{3}, ΔG° = −141.8 kJ at 298 K. Find K.',
            'ln K = −ΔG°/RT = 141,800/(8.314 × 298.15) = 57.2; **K = 7 × 10^{24}**.')
    L += md('''
## 6. Common mistakes
- Equating spontaneous with fast.
- Mixing kJ (ΔH, ΔG) with J (ΔS): convert before using ΔG = ΔH − TΔS.
- Using °C for T.
- Setting S° = 0 for elements. Only ΔH°_{f} and ΔG°_{f} are zero for elements; S° is not.
- Forgetting the coefficients when summing S° values.
- Concluding that ΔG° > 0 means no reaction at all. It means K < 1; some product still forms.

## 7. Check yourself
- Which has higher S°: CO_{2}(s) or CO_{2}(g)? He(g) or Xe(g)? CH_{4}(g) or C_{2}H_{6}(g)?
- A reaction has ΔH = −50 kJ and ΔS = −120 J/K. Below what temperature is it spontaneous?
- What is ΔG° for a reaction with K = 1?
- Why does ΔS_{surr} for an exothermic reaction get smaller at high temperature?
- Is a reaction with ΔG° = +10 kJ spontaneous when Q is very small?

## Summary
- Entropy: dispersal of energy and matter; S_{gas} ≫ S_{liquid} > S_{solid}; more moles of gas, higher S.
- Second law: ΔS_{univ} > 0 for spontaneous processes; ΔS_{surr} = −ΔH/T. Third law: S = 0 for a perfect crystal at 0 K.
- ΔG = ΔH − TΔS; ΔG < 0 spontaneous; crossover T = ΔH/ΔS.
- ΔG°_{rxn} from ΔG°_{f} tables; ΔG = ΔG° + RT ln Q; ΔG° = −RT ln K.
- ln K = −ΔH°/RT + ΔS°/R: K falls with T for exothermic reactions, rises for endothermic ones.
''')
    return L

CARDS = [
    ('Second law of thermodynamics', 'ΔS<sub>univ</sub> > 0 for any spontaneous process'),
    ('Third law of thermodynamics', 'S = 0 for a perfect crystal at 0 K'),
    ('ΔS of the surroundings', 'ΔS<sub>surr</sub> = −ΔH<sub>sys</sub>/T'),
    ('Gibbs free energy', 'ΔG = ΔH − TΔS; ΔG < 0 spontaneous at constant T and P'),
    ('ΔH < 0, ΔS > 0', 'Spontaneous at all temperatures'),
    ('ΔH > 0, ΔS > 0', 'Spontaneous only at high T (above ΔH/ΔS)'),
    ('ΔH < 0, ΔS < 0', 'Spontaneous only at low T (below ΔH/ΔS)'),
    ('ΔG° and K', 'ΔG° = −RT ln K'),
    ('ΔG under nonstandard conditions', 'ΔG = ΔG° + RT ln Q'),
    ('ΔG at equilibrium', '0'),
    ('Which has the largest S°: solid, liquid or gas?', 'Gas'),
    ('ΔG°<sub>f</sub> of an element in its standard state', '0 (but S° is not 0)'),
    ('Crossover temperature', 'T = ΔH/ΔS (ΔH and ΔS in matching units)'),
]

def bank(B, n):
    PROC = [('H₂O(l) → H₂O(g)', '+', 'liquid → gas'), ('CO₂(s) → CO₂(g)', '+', 'sublimation'), ('H₂O(l) → H₂O(s)', '−', 'freezing'), ('NaCl(s) → Na⁺(aq) + Cl⁻(aq)', '+', 'ions dispersed in solution'),
            ('2 H₂(g) + O₂(g) → 2 H₂O(l)', '−', '3 mol gas → liquid'), ('N₂(g) + 3 H₂(g) → 2 NH₃(g)', '−', '4 mol gas → 2 mol gas'), ('CaCO₃(s) → CaO(s) + CO₂(g)', '+', 'a gas is produced from a solid'),
            ('N₂O₄(g) → 2 NO₂(g)', '+', '1 mol gas → 2 mol gas'), ('2 SO₂(g) + O₂(g) → 2 SO₃(g)', '−', '3 mol gas → 2 mol gas'), ('a gas is compressed at constant T', '−', 'smaller volume, fewer positions'),
            ('a sample of He is heated from 300 K to 400 K', '+', 'faster motion, more energy states'), ('NH₄NO₃(s) → NH₄⁺(aq) + NO₃⁻(aq)', '+', 'dissolving'), ('Ag⁺(aq) + Cl⁻(aq) → AgCl(s)', '−', 'ions form an ordered solid'),
            ('C₆H₁₂O₆(s) + 6 O₂(g) → 6 CO₂(g) + 6 H₂O(g)', '+', '6 mol gas → 12 mol gas'), ('2 NO(g) + O₂(g) → 2 NO₂(g)', '−', '3 mol gas → 2 mol gas'), ('I₂(s) → I₂(g)', '+', 'sublimation'),
            ('2 KClO₃(s) → 2 KCl(s) + 3 O₂(g)', '+', 'gas produced'), ('HCl(g) + NH₃(g) → NH₄Cl(s)', '−', 'two gases form a solid')]
    def sign(r):
        pr, sgn, why = r.choice(PROC)
        right = 'positive' if sgn == '+' else 'negative'
        return mc('What is the sign of ΔS for %s?' % pr, right, ['negative' if sgn == '+' else 'positive', 'zero', 'it cannot be predicted'], 'ΔS is %s: %s.' % (right, why))
    B.add('g16_sign', n, 'Predicting the sign of ΔS', sign, 18)['rush'] = True

    def dS(r):
        rx = r.choice(RXS); v = delta(rx, 2)
        return fill('Using S° values (J/(mol·K)): %s, calculate ΔS° (J/K) for %s.' % ('; '.join('%s %g' % (sp(s), TD[s][2]) for s in dict.fromkeys([s for c, s in rx[0] + rx[1]])), eqn(rx)), [repr(v)],
                    'ΔS° = Σ nS°(products) − Σ nS°(reactants) = %s J/K.' % sigp(v, 4), tol=0.01)
    B.add('g16_dS', n, 'ΔS° of reaction', dS, 20)

    def dG(r):
        rx = r.choice(RXS); kind = r.choice(['f', 'hs', 'hsT'])
        if kind == 'f':
            v = delta(rx, 1)
            return fill('Using ΔG°<sub>f</sub> values (kJ/mol): %s, calculate ΔG° (kJ) for %s.' % ('; '.join('%s %g' % (sp(s), TD[s][1]) for s in dict.fromkeys([s for c, s in rx[0] + rx[1]])), eqn(rx)), [repr(v)],
                        'ΔG° = Σ nΔG°<sub>f</sub>(products) − Σ nΔG°<sub>f</sub>(reactants) = %s kJ. %s at 25 °C.' % (sigp(v, 4), 'Spontaneous' if v < 0 else 'Nonspontaneous'), tol=0.01)
        dh, ds = delta(rx, 0), delta(rx, 2); T = 298 if kind == 'hs' else r.choice([500, 700, 1000, 1200, 250])
        v = dh - T * ds / 1000
        return fill('For %s, ΔH° = %s kJ and ΔS° = %s J/K. Estimate ΔG° (kJ) at %d K.' % (eqn(rx), sigp(dh, 4), sigp(ds, 4), T), [repr(v)],
                    'ΔG° = ΔH° − TΔS° = %s − %d × (%s/1000) = %s kJ.' % (sigp(dh, 4), T, sigp(ds, 4), sigp(v, 4)), tol=0.01 if abs(v) > 5 else 0.5 / max(abs(v), 0.1))
    B.add('g16_dG', n, 'Calculating ΔG°', dG, 60)['rush'] = True

    def cases(r):
        kind = r.randint(0, 3)
        dh = r.choice([-1, 1]) * r.randint(20, 300); ds = r.choice([-1, 1]) * r.randint(20, 300)
        if dh < 0 and ds > 0: right = 'at all temperatures'
        elif dh > 0 and ds < 0: right = 'at no temperature'
        elif dh < 0: right = 'only below %d K' % round(dh * 1000 / ds)
        else: right = 'only above %d K' % round(dh * 1000 / ds)
        T = round(abs(dh * 1000 / ds))
        opts = ['at all temperatures', 'at no temperature', 'only below %d K' % T, 'only above %d K' % T]
        return mc('A reaction has ΔH = %+d kJ and ΔS = %+d J/K. When is it spontaneous (assume ΔH and ΔS are constant)?' % (dh, ds), right, [o for o in opts if o != right],
                  'ΔG = ΔH − TΔS. ' + ('ΔG is negative at every T.' if right.startswith('at all') else 'ΔG is positive at every T.' if right.startswith('at no') else 'The sign changes at T = ΔH/ΔS = %d K.' % T))
    B.add('g16_cases', n, 'Signs of ΔH, ΔS and ΔG', cases, 50)['rush'] = True

    def cross(r):
        kind = r.choice(['rx', 'phase'])
        if kind == 'phase':
            nm, dh, Tb = r.choice([('water', 40.7, 373.2), ('ethanol', 38.6, 351.6), ('benzene', 30.7, 353.3), ('acetone', 29.1, 329.3), ('methanol', 35.2, 337.9), ('diethyl ether', 26.5, 307.8)])
            if r.random() < .5:
                return fill('ΔH<sub>vap</sub> of %s is %.1f kJ/mol and its normal boiling point is %.1f K. What is ΔS<sub>vap</sub> (J/(mol·K))?' % (nm, dh, Tb), [repr(dh * 1000 / Tb)], 'At the boiling point ΔG = 0, so ΔS = ΔH/T = %s J/(mol·K).' % sigp(dh * 1000 / Tb, 3), tol=0.01)
            ds = round(dh * 1000 / Tb, 1)
            return fill('For vaporizing %s, ΔH = %.1f kJ/mol and ΔS = %.1f J/(mol·K). Estimate its normal boiling point (K).' % (nm, dh, ds), [repr(dh * 1000 / ds)], 'T = ΔH/ΔS = %s K.' % sigp(dh * 1000 / ds, 3), tol=0.01)
        rx = r.choice([x for x in RXS if delta(x, 0) * delta(x, 2) > 0]); dh, ds = delta(rx, 0), delta(rx, 2); T = dh * 1000 / ds
        return fill('For %s, ΔH° = %s kJ and ΔS° = %s J/K. At what temperature (K) does ΔG° change sign?' % (eqn(rx), sigp(dh, 4), sigp(ds, 4)), [repr(T)],
                    'T = ΔH°/ΔS° = %s/%s = %s K. It is spontaneous %s this temperature.' % (sigp(dh * 1000, 4), sigp(ds, 4), sigp(T, 3), 'above' if dh > 0 else 'below'), tol=0.01)
    B.add('g16_cross', n, 'Crossover temperature and phase changes', cross, 40)

    def gk(r):
        kind = r.choice(['K', 'G', 'Q', 'Q'])
        T = r.choice([298, 298, 310, 350, 500, 700, 1000])
        if kind == 'K':
            G = r.choice([-1, 1]) * round(r.uniform(2, 80), 1); v = math.exp(-G * 1000 / (R * T))
            return fill('A reaction has ΔG° = %+.1f kJ at %d K. What is K?' % (G, T), [repr(v)], 'ln K = −ΔG°/RT = %s; K = %s.' % (sigp(-G * 1000 / (R * T), 4), sig(v, 3)), tol=0.03)
        if kind == 'G':
            K = round(r.uniform(1, 9.9), 1) * 10 ** r.randint(-12, 12); v = -R * T * math.log(K) / 1000
            return fill('K = %s at %d K. What is ΔG° (kJ)?' % (sig(K, 2), T), [repr(v)], 'ΔG° = −RT ln K = −8.314 × %d × ln(%s) = %s kJ.' % (T, sig(K, 2), sigp(v, 3)), tol=0.01 if abs(v) > 3 else 0.05 / max(abs(v), 0.1))
        rx = r.choice(RXS[:2] + [RXS[4], RXS[5], RXS[9], RXS[12]]); G0 = delta(rx, 1)
        P = {s: round(r.uniform(0.05, 5), 2) for c, s in rx[0] + rx[1] if s.endswith('(g)')}
        Q = 1.0
        for c, s in rx[1]: Q *= P[s] ** c if s in P else 1
        for c, s in rx[0]: Q /= P[s] ** c if s in P else 1
        v = G0 + R * 298.15 * math.log(Q) / 1000
        return fill('For %s, ΔG° = %s kJ at 25 °C. Find ΔG (kJ) when the partial pressures are %s.' % (eqn(rx), sigp(G0, 4), ', '.join('%s %s atm' % (sp(s), sigp(v_, 3)) for s, v_ in P.items())), [repr(v)],
                    'Q = %s; ΔG = ΔG° + RT ln Q = %s + (8.314 × 298.15/1000) ln(%s) = %s kJ.' % (sig(Q, 3), sigp(G0, 4), sig(Q, 3), sigp(v, 3)), tol=0.01 if abs(v) > 5 else 0.1 / max(abs(v), 0.1))
    B.add('g16_K', n, 'Free energy and K', gk, 60, lv=2)

    def univ(r):
        rx = r.choice(RXS); dh, ds = delta(rx, 0), delta(rx, 2); T = r.choice([298, 298, 400, 600, 1000])
        dss = -dh * 1000 / T; du = ds + dss
        if r.random() < .5:
            return fill('For %s, ΔH° = %s kJ. What is ΔS<sub>surr</sub> (J/K) at %d K?' % (eqn(rx), sigp(dh, 4), T), [repr(dss)], 'ΔS<sub>surr</sub> = −ΔH/T = −(%s J)/%d = %s J/K.' % (sigp(dh * 1000, 4), T, sigp(dss, 4)), tol=0.01)
        return fill('For %s, ΔH° = %s kJ and ΔS° = %s J/K. What is ΔS<sub>univ</sub> (J/K) at %d K?' % (eqn(rx), sigp(dh, 4), sigp(ds, 4), T), [repr(du)],
                    'ΔS<sub>surr</sub> = %s J/K; ΔS<sub>univ</sub> = %s + %s = %s J/K (%s).' % (sigp(dss, 4), sigp(ds, 4), sigp(dss, 4), sigp(du, 4), 'spontaneous' if du > 0 else 'nonspontaneous'), tol=0.01 if abs(du) > 10 else 0.2 / max(abs(du), 0.5))
    B.add('g16_univ', n, 'Entropy of the surroundings and universe', univ, 40, lv=2)

    CQ = [('A spontaneous reaction', 'can be very slow', ['must be fast', 'must be exothermic', 'must have ΔS > 0'], 'Spontaneity is about thermodynamics, not kinetics.'),
          ('If ΔG° for a reaction is positive, then', 'K < 1', ['K > 1', 'K = 1', 'no product ever forms'], 'ΔG° = −RT ln K.'),
          ('Which statement about S° is correct?', 'S° is positive for every substance at 298 K, including elements', ['S° of an element in its standard state is 0', 'S° can be negative for ions in solids', 'S° is measured relative to graphite'], 'The third law gives absolute entropies; only ΔH°<sub>f</sub> and ΔG°<sub>f</sub> are zero for elements.'),
          ('Ice melting at 10 °C is spontaneous mainly because', 'the TΔS term outweighs the positive ΔH', ['ΔH is negative', 'ΔS is negative', 'ΔG is positive'], 'Melting is endothermic but increases entropy; above 0 °C, TΔS > ΔH.'),
          ('The hydrolysis of ATP is used in cells to', 'drive nonspontaneous reactions by coupling', ['lower the temperature', 'raise the entropy of the cell to zero', 'make ΔG positive'], 'Adding a large negative ΔG makes the overall ΔG negative.'),
          ('At equilibrium', 'ΔG = 0 and Q = K', ['ΔG° = 0', 'ΔH = 0', 'ΔS = 0'], 'ΔG = ΔG° + RT ln Q = 0 when Q = K.'),
          ('For a reaction with ΔH < 0 and ΔS < 0, raising the temperature', 'makes it less spontaneous', ['makes it more spontaneous', 'has no effect on ΔG', 'makes ΔH positive'], 'The −TΔS term grows more positive.'),
          ('The value of ΔG gives', 'the maximum useful work obtainable from a process', ['the heat released', 'the rate of reaction', 'the activation energy'], 'w<sub>max</sub> = ΔG.')]
    def concept(r):
        s_, a, w, e = r.choice(CQ); return mc(s_, a, w, e)
    B.add('g16_concept', n, 'Thermodynamics: concepts', concept, 10)

RANK = []
def _r():
    r = random.Random(161)
    sets = [(['H₂O(g)', 'H₂O(l)', 'H₂O(s)'], 'Gas > liquid > solid.'), (['Xe(g)', 'Kr(g)', 'Ar(g)', 'He(g)'], 'Heavier atoms have more closely spaced energy levels: Xe 169.7, Kr 164.1, Ar 154.8, He 126.2 J/(mol·K).'),
            (['C₃H₈(g)', 'C₂H₆(g)', 'CH₄(g)'], 'More atoms, more ways to vibrate: 270.3, 229.6, 186.3 J/(mol·K).'), (['N₂O₄(g)', 'NO₂(g)', 'NO(g)'], 'More atoms per molecule: 304.3, 240.1, 210.8.'),
            (['Br₂(g)', 'Br₂(l)', 'I₂(s)'], 'Gas > liquid > solid: 245.5, 152.2, 116.1.'), (['C₂H₅OH(g)', 'C₂H₅OH(l)', 'CH₃OH(l)'], 'Gas phase highest; the larger liquid beats the smaller one: 282.7, 160.7, 126.8.'),
            (['CO₂(g)', 'CO(g)', 'C(s, graphite)', 'C(s, diamond)'], '213.8, 197.7, 5.7, 2.4: gases ≫ solids; diamond\'s rigid lattice is most ordered.'),
            (['NaCl(aq)', 'NaCl(s)', 'MgO(s)'], 'Dissolved ions are more dispersed; MgO\'s smaller, more highly charged lattice is most rigid (115.5, 72.1, 26.9).')]
    for items, e in sets:
        for _ in range(2): RANK.append(rank('ent', 'Order by standard molar entropy, highest first.', items, e, r))
    rr = [('CaCO₃(s) → CaO(s) + CO₂(g)', 159.1), ('N₂O₄(g) → 2 NO₂(g)', 175.9), ('NH₄Cl(s) → NH₃(g) + HCl(g)', 284.8), ('2 SO₂(g) + O₂(g) → 2 SO₃(g)', -188.0), ('N₂(g) + 3 H₂(g) → 2 NH₃(g)', -198.7), ('H₂(g) + Cl₂(g) → 2 HCl(g)', 20.0)]
    for _ in range(6):
        four = r.sample(rr, 4); o = sorted(four, key=lambda x: -x[1])
        RANK.append(rank('ent', 'Order these reactions by ΔS°, most positive first.', [x[0] for x in o], 'ΔS° (J/K): ' + ', '.join('%s' % sigp(x[1], 4) for x in o) + '. Count moles of gas made or consumed.', r))
_r()
