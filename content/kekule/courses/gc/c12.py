from common import *
import math, random

CH = dict(n=12, short='Kinetics', title='Chemical Kinetics', color='#f97316')

R = 8.314

def fig_conc():
    p = Plot(70, 40, 440, 160, (0, 100), (0, 1.0))
    p.axes('time (s)', 'concentration (M)', xt=(0, 20, 40, 60, 80, 100), yt=(0, 0.25, 0.5, 0.75, 1.0))
    k = 0.03
    p.curve(lambda t: math.exp(-k * t), 0, 100, '#38bdf8')
    p.curve(lambda t: 1 - math.exp(-k * t), 0, 100, '#fbbf24')
    t0 = 30; y0 = math.exp(-k * t0); sl = -k * y0
    p.poly([(t0 - 22, y0 - 22 * sl), (t0 + 22, y0 + 22 * sl)], '#fb7185', 1.6, '5 3'); p.dot(t0, y0, '#fb7185')
    p.poly([(10, math.exp(-k * 10)), (60, math.exp(-k * 60))], '#a78bfa', 1.4, '2 3'); p.dot(10, math.exp(-k * 10), '#a78bfa', 3); p.dot(60, math.exp(-k * 60), '#a78bfa', 3)
    s = txt(20, 24, 'Reactant A → product B', 'ti', 'start') + p.s
    s += txt(p.X(4), p.Y(0.97), '[A]', 'at', 'start') + txt(p.X(86), p.Y(0.84), '[B]', 'at', 'start')
    s += txt(p.X(36), p.Y(0.52) - 2, 'slope of tangent = instantaneous rate', 'sm', 'start')
    s += txt(p.X(62), p.Y(0.24), 'slope of secant = average rate (10 to 60 s)', 'sm', 'start')
    return svg(620, 245, 'Concentration against time with tangent and secant lines', s)

def fig_integrated():
    s = txt(20, 22, 'Which plot is a straight line tells you the order', 'ti', 'start')
    k = [0.009, 0.03, 0.06]
    specs = [('zero order', '[A]', lambda t: max(0, 1 - k[0] * t), (0, 1.05), 'slope = −k'),
             ('first order', 'ln[A]', lambda t: -k[1] * t, (-3.2, 0.1), 'slope = −k'),
             ('second order', '1/[A]', lambda t: 1 + k[2] * t, (0, 7.5), 'slope = +k')]
    for i, (nm, yl, f, yr, sl) in enumerate(specs):
        p = Plot(60 + i * 200, 50, 140, 110, (0, 100), yr)
        p.axes('time', yl)
        p.curve(f, 0, 100, ['#38bdf8', '#fbbf24', '#fb7185'][i])
        s += p.s + txt(60 + i * 200 + 70, 214, nm, 'at') + txt(60 + i * 200 + 70, 230, sl, 'sm')
    return svg(640, 242, 'Linear plots for zero, first and second order reactions', s)

def fig_energy():
    s = txt(20, 22, 'Energy profile: a catalyst lowers the activation energy', 'ti', 'start')
    x0, y0, w, h = 70, 40, 470, 170
    s += ln(x0, y0 + h, x0 + w, y0 + h, 'ax') + ln(x0, y0, x0, y0 + h, 'ax') + txt(x0 + w / 2, y0 + h + 18, 'reaction progress', 'sm')
    s += '<text class="sm" transform="translate(%d %d) rotate(-90)" text-anchor="middle">potential energy</text>' % (x0 - 18, y0 + h / 2)
    R_, P_, T1, T2 = 150, 185, 55, 110
    s += path('M%d %d L140 %d C200 %d 250 %d 290 %d C330 %d 380 %d 440 %d L%d %d' % (x0 + 10, R_, R_, R_, T1, T1, T1, P_, P_, x0 + w - 10, P_), 'b2', ' style="fill:none;stroke:#38bdf8"')
    s += path('M140 %d C190 %d 210 %d 240 %d C260 %d 270 %d 290 %d C310 %d 320 %d 340 %d C370 %d 400 %d 440 %d' % (R_, R_, T2, T2, T2, 140, 140, 140, T2 + 5, T2 + 5, T2 + 5, P_, P_), 'b2', ' style="fill:none;stroke:#fbbf24;stroke-dasharray:6 4"')
    s += arrow(110, R_, 110, T1 + 2, 'b2', '#38bdf8', 6) + txt(104, 100, 'E_{a}', 'sm', 'end') + arrow(200, R_, 200, T2 + 2, 'b2', '#fbbf24', 6) + txt(205, R_ + 16, 'E_{a} (cat)', 'sm')
    s += arrow(500, R_, 500, P_ - 2, 'b2', '#4ade80', 6) + ln(440, R_, 505, R_, 'b2', ' style="stroke-dasharray:2 3;opacity:.6"') + txt(506, 172, 'ΔH', 'sm', 'start')
    s += txt(80, R_ + 16, 'reactants', 'sm', 'start') + txt(470, P_ + 16, 'products', 'sm') + ln(110, T1, 280, T1, 'b2', ' style="stroke-dasharray:2 3;opacity:.6"') + ln(200, T2, 236, T2, 'b2', ' style="stroke-dasharray:2 3;opacity:.6"') + txt(290, T1 - 8, 'transition state (activated complex)', 'sm')
    s += txt(290, 158, 'intermediate', 'sm')
    return svg(600, 240, 'Energy profile with and without a catalyst', s)

def fig_mb():
    p = Plot(70, 40, 470, 150, (0, 10), (0, 0.5))
    p.axes('kinetic energy', 'fraction of molecules')
    f1 = lambda E: 2 * math.sqrt(E / math.pi) * (1 / 1.2) ** 1.5 * math.exp(-E / 1.2)
    f2 = lambda E: 2 * math.sqrt(E / math.pi) * (1 / 2.2) ** 1.5 * math.exp(-E / 2.2)
    Ea = 6.0
    pts = [(Ea, 0)] + [(Ea + i * 0.05, f2(Ea + i * 0.05)) for i in range(81)] + [(10, 0)]
    s = '<polygon points="%s" style="fill:rgba(251,113,133,.30);stroke:none"/>' % ' '.join('%.1f,%.1f' % (p.X(x), p.Y(y)) for x, y in pts)
    pts = [(Ea, 0)] + [(Ea + i * 0.05, f1(Ea + i * 0.05)) for i in range(81)] + [(10, 0)]
    s += '<polygon points="%s" style="fill:rgba(56,189,248,.55);stroke:none"/>' % ' '.join('%.1f,%.1f' % (p.X(x), p.Y(y)) for x, y in pts)
    p.curve(f1, 0.001, 10, '#38bdf8'); p.curve(f2, 0.001, 10, '#fb7185')
    p.poly([(Ea, 0), (Ea, 0.42)], '#fbbf24', 1.5, '5 4')
    s = txt(20, 24, 'Raising T increases the fraction of molecules with E ≥ E_{a}', 'ti', 'start') + s + p.s
    s += txt(p.X(Ea) + 6, p.Y(0.4), 'E_{a}', 'sm', 'start') + txt(p.X(1.3), p.Y(0.46), 'T_{1}', 'at', 'start') + txt(p.X(3.2), p.Y(0.27), 'T_{2} > T_{1}', 'at', 'start')
    s += txt(p.X(7.9), p.Y(0.12), 'shaded: molecules that can react', 'sm', 'middle')
    return svg(600, 235, 'Maxwell–Boltzmann distributions at two temperatures', s)

def lesson():
    L = md('''
Thermodynamics says whether a reaction can happen; **kinetics** says how fast. Diamond turning into graphite is favorable but takes geologic time, while an explosion is over in microseconds. This chapter measures reaction rates, expresses them in rate laws, connects concentration to time with integrated rate laws, explains temperature effects through activation energy, and links the observed rate law to the step-by-step **mechanism**.

## 1. Reaction rates
The rate of a reaction is the change in concentration per unit time. For a A + b B → c C + d D, all species give the same rate once divided by their coefficients:

<p class="mono" style="text-align:center">rate = −(1/a)Δ[A]/Δt = −(1/b)Δ[B]/Δt = (1/c)Δ[C]/Δt = (1/d)Δ[D]/Δt</p>

Reactant concentrations fall, so their changes get a minus sign. In 2 N_{2}O_{5} → 4 NO_{2} + O_{2}, NO_{2} forms twice as fast as N_{2}O_{5} disappears and four times as fast as O_{2} forms. Rates usually slow down as reactants are used up. The **average rate** over an interval is the slope of the secant line; the **instantaneous rate** is the slope of the tangent (Figure 1). The **initial rate** is the instantaneous rate at t = 0.
''')
    L += fig(fig_conc(), '**Figure 1.** The reactant curve gets flatter as the reaction proceeds: the rate falls as [A] falls.')
    L += md('''
## 2. Rate laws
A **rate law** shows how the rate depends on concentrations:

<p class="mono" style="text-align:center">rate = k[A]<sup>m</sup>[B]<sup>n</sup></p>

k is the **rate constant** (it depends on temperature, not on concentration), and the **orders** m and n must be found by experiment; they are usually small whole numbers (0, 1, 2) and are **not** the balanced-equation coefficients in general. The overall order is m + n. The units of k make the rate come out in M/s: zero order M/s, first order s^{−1}, second order M^{−1}s^{−1}, third order M^{−2}s^{−1}.

**Method of initial rates.** Run the reaction several times, changing one initial concentration at a time. If doubling [A] doubles the rate, the order in A is 1; if it quadruples the rate, 2; if the rate does not change, 0. In general, (rate ratio) = (concentration ratio)^{order}. Once the orders are known, any one experiment gives k.

## 3. Integrated rate laws and half-lives
Integrated rate laws give concentration as a function of time.
''')
    L += table(['Order', 'Rate law', 'Integrated form', 'Straight-line plot', 'Half-life'], [
        ['0', 'rate = k', '[A] = [A]_{0} − kt', '[A] vs t, slope −k', 't_{½} = [A]_{0}/(2k)'],
        ['1', 'rate = k[A]', 'ln[A] = ln[A]_{0} − kt', 'ln[A] vs t, slope −k', 't_{½} = 0.693/k (constant)'],
        ['2', 'rate = k[A]^{2}', '1/[A] = 1/[A]_{0} + kt', '1/[A] vs t, slope +k', 't_{½} = 1/(k[A]_{0})']])
    L += fig(fig_integrated(), '**Figure 2.** Plot the data three ways; the one that is linear identifies the order, and its slope gives k.')
    L += md('''
For a first-order reaction the half-life does not depend on how much you start with: after n half-lives, the fraction left is (½)^{n}. Radioactive decay is first order (Chapter 18). For second order, each half-life is twice as long as the one before; for zero order, each is half as long.

## 4. Temperature and the Arrhenius equation
**Collision theory**: molecules must collide, with enough energy (at least the **activation energy** E_{a}) and the right orientation. The energy barrier corresponds to the **transition state** or activated complex at the top of the energy profile (Figure 3).
''')
    L += fig(fig_energy(), '**Figure 3.** The catalyzed path (dashed) has a lower barrier and may pass through an intermediate. ΔH is the same for both paths, so a catalyst does not change the equilibrium.')
    L += md('''
Raising the temperature increases the fraction of collisions with energy ≥ E_{a} (Figure 4), which is why many reactions roughly double in rate for every 10 °C rise. The **Arrhenius equation** expresses this:

<p class="mono" style="text-align:center">k = A e<sup>−Ea/RT</sup>    ln(k<sub>2</sub>/k<sub>1</sub>) = (E<sub>a</sub>/R)(1/T<sub>1</sub> − 1/T<sub>2</sub>)</p>

A is the frequency factor (collision frequency times the orientation factor). A plot of ln k against 1/T is a straight line with slope −E_{a}/R.
''')
    L += fig(fig_mb(), '**Figure 4.** At the higher temperature the distribution spreads out, and the area beyond E_{a} grows several times over even though the average energy rises only a little.')
    L += md('''
## 5. Reaction mechanisms
Most reactions occur in a series of **elementary steps**. For an elementary step, and only for one, the rate law follows from its molecularity: a **unimolecular** step A → products has rate = k[A]; a **bimolecular** step A + B → products has rate = k[A][B]; termolecular steps are rare. An **intermediate** is formed in one step and consumed in a later one; a **catalyst** is consumed in an early step and regenerated later. Neither appears in the overall equation.

The slowest step is the **rate-determining step**: the overall rate law is the rate law of that step. If the slow step contains an intermediate, replace it using a fast equilibrium that comes before it (forward rate = reverse rate). A mechanism is acceptable only if its steps add up to the overall equation and it predicts the observed rate law; agreement does not prove the mechanism.

## 6. Catalysis
A catalyst speeds a reaction by providing a path with lower E_{a}; it speeds the forward and reverse reactions equally. **Homogeneous** catalysts are in the same phase as the reactants (I^{−} in H_{2}O_{2} decomposition); **heterogeneous** catalysts are usually solids with gases or liquids adsorbed on their surface (Pt in a catalytic converter, Fe in the Haber process). **Enzymes** are biological catalysts with an active site that binds a specific substrate.
''')
    ex_reset()
    L += ex('Relating rates', 'In 4 NH_{3} + 5 O_{2} → 4 NO + 6 H_{2}O, O_{2} is consumed at 0.250 M/s. How fast is H_{2}O formed?',
            'Rate = (1/5)(0.250) = 0.0500 M/s; Δ[H_{2}O]/Δt = 6 × 0.0500 = **0.300 M/s**.')
    L += ex('Method of initial rates', 'For 2 NO + O_{2} → 2 NO_{2}: Exp 1 [NO] 0.010, [O_{2}] 0.010, rate 2.5 × 10^{−5} M/s; Exp 2 [NO] 0.020, [O_{2}] 0.010, rate 1.0 × 10^{−4}; Exp 3 [NO] 0.010, [O_{2}] 0.020, rate 5.0 × 10^{−5}. Find the rate law and k.',
            'Exp 1 → 2: [NO] × 2, rate × 4, so second order in NO. Exp 1 → 3: [O_{2}] × 2, rate × 2, first order in O_{2}. Rate = k[NO]^{2}[O_{2}]; k = 2.5 × 10^{−5}/((0.010)^{2}(0.010)) = **25 M^{−2}s^{−1}**.')
    L += ex('First-order decay', 'N_{2}O_{5} decomposes with k = 6.2 × 10^{−4} s^{−1}. Starting at 0.500 M, what is [N_{2}O_{5}] after 20.0 min, and what is the half-life?',
            't = 1200 s. ln[A] = ln 0.500 − (6.2 × 10^{−4})(1200) = −0.693 − 0.744 = −1.437; [A] = **0.238 M**. t_{½} = 0.693/k = **1.12 × 10^{3} s** (18.6 min).')
    L += ex('Two-point Arrhenius', 'A rate constant rises from 1.5 × 10^{−3} s^{−1} at 25 °C to 6.0 × 10^{−3} s^{−1} at 45 °C. What is E_{a}?',
            'ln(4.0) = (E_{a}/8.314)(1/298.15 − 1/318.15) = (E_{a}/8.314)(2.108 × 10^{−4}). E_{a} = 1.386 × 8.314/2.108 × 10^{−4} = **54.7 kJ/mol**.')
    L += ex('Rate law from a mechanism', 'Proposed: NO_{2} + NO_{2} → NO_{3} + NO (slow); NO_{3} + CO → NO_{2} + CO_{2} (fast). Overall equation and rate law?',
            'Adding the steps and cancelling NO_{3} and one NO_{2}: **NO_{2} + CO → NO + CO_{2}**. NO_{3} is an intermediate. The slow step gives **rate = k[NO_{2}]^{2}**, independent of [CO], which matches experiment above 500 K.')
    L += md('''
## 7. Common mistakes
- Taking orders from the balanced equation. Orders come from data (or from the slow elementary step of a mechanism).
- Forgetting that k changes with temperature but not with concentration.
- Mixing time units: if k is in s^{−1}, time must be in seconds.
- Using log instead of ln in the first-order and Arrhenius equations, or °C instead of K.
- Saying a catalyst shifts equilibrium or changes ΔH. It changes only the path and the speed.
- Leaving an intermediate in a rate law. Rate laws contain only reactants (and sometimes products or catalysts) of the overall reaction.

## 8. Check yourself
- If doubling [A] multiplies the rate by 8, what is the order in A?
- What are the units of k for a reaction that is first order in A and first order in B?
- A first-order reaction is 75% complete after 30 min. What is its half-life?
- Why does a 10 °C increase often double the rate even though it raises the average kinetic energy by only about 3%?
- In a mechanism, how do you tell an intermediate from a catalyst?

## Summary
- Rate = −(1/a)Δ[A]/Δt; rate law rate = k[A]^{m}[B]^{n}, orders from experiment.
- Integrated laws: zero [A] linear; first ln[A] linear, t_{½} = 0.693/k; second 1/[A] linear.
- Arrhenius: k = Ae^{−Ea/RT}; ln(k_{2}/k_{1}) = (E_{a}/R)(1/T_{1} − 1/T_{2}).
- Mechanisms: elementary steps, molecularity, intermediates, rate-determining step.
- Catalysts lower E_{a} for both directions, are regenerated, and do not change ΔH or K.
''')
    return L

CARDS = [
    ('Rate law', 'rate = k[A]<sup>m</sup>[B]<sup>n</sup>; orders found by experiment'),
    ('First-order integrated rate law', 'ln[A] = ln[A]<sub>0</sub> − kt'),
    ('Second-order integrated rate law', '1/[A] = 1/[A]<sub>0</sub> + kt'),
    ('Zero-order integrated rate law', '[A] = [A]<sub>0</sub> − kt'),
    ('First-order half-life', 't<sub>½</sub> = 0.693/k, independent of [A]<sub>0</sub>'),
    ('Units of k (overall order 0, 1, 2)', 'M/s, s<sup>−1</sup>, M<sup>−1</sup>s<sup>−1</sup>'),
    ('Arrhenius equation', 'k = A e<sup>−Ea/RT</sup>; ln k vs 1/T has slope −E<sub>a</sub>/R'),
    ('Two-point Arrhenius', 'ln(k<sub>2</sub>/k<sub>1</sub>) = (E<sub>a</sub>/R)(1/T<sub>1</sub> − 1/T<sub>2</sub>)'),
    ('Rate-determining step', 'The slowest elementary step; its rate law is the overall rate law'),
    ('Intermediate', 'Formed in one step and used up in a later one'),
    ('Catalyst', 'Used in one step and regenerated later; lowers E<sub>a</sub>; does not change ΔH or K'),
    ('Molecularity', 'Number of particles colliding in an elementary step (uni-, bi-, termolecular)'),
    ('Collision theory requirements', 'Collisions with enough energy (≥ E<sub>a</sub>) and proper orientation'),
]

RXN = [('2 N2O5 → 4 NO2 + O2', ['N2O5', 'NO2', 'O2'], [2, 4, 1], [True, False, False]),
       ('4 NH3 + 5 O2 → 4 NO + 6 H2O', ['NH3', 'O2', 'NO', 'H2O'], [4, 5, 4, 6], [True, True, False, False]),
       ('2 NO + O2 → 2 NO2', ['NO', 'O2', 'NO2'], [2, 1, 2], [True, True, False]),
       ('N2 + 3 H2 → 2 NH3', ['N2', 'H2', 'NH3'], [1, 3, 2], [True, True, False]),
       ('2 H2O2 → 2 H2O + O2', ['H2O2', 'H2O', 'O2'], [2, 2, 1], [True, False, False]),
       ('C3H8 + 5 O2 → 3 CO2 + 4 H2O', ['C3H8', 'O2', 'CO2', 'H2O'], [1, 5, 3, 4], [True, True, False, False]),
       ('2 HI → H2 + I2', ['HI', 'H2', 'I2'], [2, 1, 1], [True, False, False]),
       ('5 Br⁻ + BrO3⁻ + 6 H⁺ → 3 Br2 + 3 H2O', ['Br⁻', 'BrO3⁻', 'H⁺', 'Br2'], [5, 1, 6, 3], [True, True, True, False])]

# mechanisms: steps [(eq, speed)], overall, intermediates, catalysts, rate law
MECH = [([('NO2 + NO2 → NO3 + NO', 'slow'), ('NO3 + CO → NO2 + CO2', 'fast')], 'NO2 + CO → NO + CO2', ['NO3'], [], 'rate = k[NO2]<sup>2</sup>'),
        ([('NO + NO ⇌ N2O2', 'fast equilibrium'), ('N2O2 + O2 → 2 NO2', 'slow')], '2 NO + O2 → 2 NO2', ['N2O2'], [], 'rate = k[NO]<sup>2</sup>[O2]'),
        ([('H2O2 + I⁻ → H2O + IO⁻', 'slow'), ('H2O2 + IO⁻ → H2O + O2 + I⁻', 'fast')], '2 H2O2 → 2 H2O + O2', ['IO⁻'], ['I⁻'], 'rate = k[H2O2][I⁻]'),
        ([('2 NO ⇌ N2O2', 'fast equilibrium'), ('N2O2 + H2 → N2O + H2O', 'slow'), ('N2O + H2 → N2 + H2O', 'fast')], '2 NO + 2 H2 → N2 + 2 H2O', ['N2O2', 'N2O'], [], 'rate = k[NO]<sup>2</sup>[H2]'),
        ([('O3 ⇌ O2 + O', 'fast equilibrium'), ('O + O3 → 2 O2', 'slow')], '2 O3 → 3 O2', ['O'], [], 'rate = k[O3]<sup>2</sup>/[O2]'),
        ([('Cl + O3 → ClO + O2', 'slow'), ('ClO + O → Cl + O2', 'fast')], 'O3 + O → 2 O2', ['ClO'], ['Cl'], 'rate = k[Cl][O3]'),
        ([('NO2Cl → NO2 + Cl', 'slow'), ('NO2Cl + Cl → NO2 + Cl2', 'fast')], '2 NO2Cl → 2 NO2 + Cl2', ['Cl'], [], 'rate = k[NO2Cl]'),
        ([('(CH3)3CBr → (CH3)3C⁺ + Br⁻', 'slow'), ('(CH3)3C⁺ + OH⁻ → (CH3)3COH', 'fast')], '(CH3)3CBr + OH⁻ → (CH3)3COH + Br⁻', ['(CH3)3C⁺'], [], 'rate = k[(CH3)3CBr]'),
        ([('Ce⁴⁺ + Mn²⁺ → Ce³⁺ + Mn³⁺', 'slow'), ('Ce⁴⁺ + Mn³⁺ → Ce³⁺ + Mn⁴⁺', 'fast'), ('Mn⁴⁺ + Tl⁺ → Tl³⁺ + Mn²⁺', 'fast')], '2 Ce⁴⁺ + Tl⁺ → 2 Ce³⁺ + Tl³⁺', ['Mn³⁺', 'Mn⁴⁺'], ['Mn²⁺'], 'rate = k[Ce⁴⁺][Mn²⁺]'),
        ([('H2 + ICl → HI + HCl', 'slow'), ('HI + ICl → I2 + HCl', 'fast')], 'H2 + 2 ICl → I2 + 2 HCl', ['HI'], [], 'rate = k[H2][ICl]')]
WRONG_RL = ['rate = k[NO2][CO]', 'rate = k[NO]<sup>2</sup>', 'rate = k[NO][O2]', 'rate = k[H2O2]<sup>2</sup>', 'rate = k[NO]<sup>2</sup>[H2]<sup>2</sup>', 'rate = k[O3]', 'rate = k[NO2Cl]<sup>2</sup>',
            'rate = k[(CH3)3CBr][OH⁻]', 'rate = k[Ce⁴⁺]<sup>2</sup>[Tl⁺]', 'rate = k[H2][ICl]<sup>2</sup>', 'rate = k[O3][O]', 'rate = k[NO2]<sup>2</sup>[CO]', 'rate = k[H2O2]']

def law_of(eq):
    """naive rate law from the reactant side of an equation, as if it were elementary"""
    lhs = eq.replace('⇌', '→').split('→')[0]
    cnt = {}
    for x in lhs.split('+'):
        x = x.strip(); n = 1
        if x[0].isdigit() and ' ' in x: n, x = int(x.split(' ')[0]), x.split(' ', 1)[1]
        cnt[x] = cnt.get(x, 0) + n
    return 'rate = k' + ''.join('[%s]%s' % (x, '<sup>%d</sup>' % n if n > 1 else '') for x, n in cnt.items())

def rl(m, n, a='A', b='B'):
    def part(sp, o): return '' if o == 0 else '[%s]' % sp if o == 1 else '[%s]<sup>%d</sup>' % (sp, o)
    s = 'rate = k' + part(a, m) + part(b, n)
    return s
def kunit(o):
    return {0: 'M s<sup>−1</sup>', 1: 's<sup>−1</sup>', 2: 'M<sup>−1</sup> s<sup>−1</sup>', 3: 'M<sup>−2</sup> s<sup>−1</sup>', 4: 'M<sup>−3</sup> s<sup>−1</sup>'}[o]

def bank(B, n):
    def rel(r):
        eq, sp, co, re = r.choice(RXN); i, j = r.sample(range(len(sp)), 2)
        v = round(r.uniform(0.01, 0.9), 3); w = v * co[j] / co[i]
        si = cf(sp[i]); sj = cf(sp[j])
        s_ = 'For %s, %s is %s at %s M/s. At what rate (M/s) is %s %s?' % (cf(eq), si, 'consumed' if re[i] else 'formed', sigp(v, 3), sj, 'consumed' if re[j] else 'formed')
        return fill(s_, [repr(w)], 'Divide by coefficients: rate = %s/%d = %s M/s; %s changes at %d × that = %s M/s.' % (sigp(v, 3), co[i], sig(v / co[i], 3), sj, co[j], sig(w, 3)), tol=0.01)
    B.add('g12_rel', n, 'Relating rates through stoichiometry', rel, 40)['rush'] = True

    def init(r):
        m, nn = r.choice([0, 1, 2]), r.choice([0, 1, 2])
        if m + nn == 0: return None
        A0, B0 = r.choice([0.010, 0.020, 0.050, 0.10, 0.15]), r.choice([0.010, 0.020, 0.050, 0.10, 0.20])
        k = round(r.uniform(0.5, 9.5), 1) * 10 ** r.choice([-3, -2, -1, 0, 1, 2])
        fa, fb = r.choice([2, 3]), r.choice([2, 3])
        ex_ = [(A0, B0), (A0 * fa, B0), (A0, B0 * fb)]
        if r.random() < .5: ex_ = [ex_[0], ex_[2], ex_[1]]
        rates = [k * a ** m * b ** nn for a, b in ex_]
        tab = '<table class="mini"><tr><th>Exp</th><th>[A] (M)</th><th>[B] (M)</th><th>initial rate (M/s)</th></tr>' + ''.join(
            '<tr><td>%d</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (i + 1, sigp(a, 2), sigp(b, 2), sig(rt, 3)) for i, ((a, b), rt) in enumerate(zip(ex_, rates))) + '</table>'
        why = 'When only [A] changes by ×%d the rate changes by ×%s, so the order in A is %d; when only [B] changes by ×%d the rate changes by ×%s, so the order in B is %d.' % (fa, sigp(fa ** m, 2), m, fb, sigp(fb ** nn, 2), nn)
        kind = r.choice(['law', 'law', 'k', 'new'])
        if kind == 'law':
            right = rl(m, nn); wr = [rl(x, y) for x in (0, 1, 2) for y in (0, 1, 2) if (x, y) != (m, nn) and x + y > 0]
            r.shuffle(wr); wr = sorted(wr, key=lambda t: abs(len(t) - len(right)))
            return mc('Use the data for A + B → products to find the rate law.' + tab, right, wr[:3], why)
        if kind == 'k':
            return fill('For A + B → products, %s (orders from the data below). Find k (in %s).%s' % (rl(m, nn), kunit(m + nn), tab), [repr(k)], why + ' k = rate/([A]<sup>%d</sup>[B]<sup>%d</sup>) from experiment 1 = %s %s.' % (m, nn, sig(k, 3), kunit(m + nn)), tol=0.02)
        a2, b2 = r.choice([0.030, 0.040, 0.060, 0.080, 0.25]), r.choice([0.030, 0.040, 0.060, 0.080, 0.25])
        v = k * a2 ** m * b2 ** nn
        return fill('Using the data below for A + B → products, predict the initial rate (M/s) when [A] = %s M and [B] = %s M.%s' % (sigp(a2, 2), sigp(b2, 2), tab), [repr(v)], why + ' k = %s, so rate = %s M/s.' % (sig(k, 3), sig(v, 3)), tol=0.02)
    B.add('g12_initial', n, 'Rate laws from initial rates', init, 50)['rush'] = True

    def order(r):
        k = r.choice(['units', 'units', 'double', 'overall'])
        if k == 'units':
            o = r.choice([0, 1, 2, 3])
            return mc('What are the units of k for a reaction that is %s overall?' % ['zero order', 'first order', 'second order', 'third order'][o], kunit(o), [kunit(x) for x in (0, 1, 2, 3) if x != o], 'Rate (M/s) = k × M<sup>order</sup>, so k has units M<sup>1−order</sup> s<sup>−1</sup>.')
        if k == 'double':
            o = r.choice([0, 1, 2, 3]); f = r.choice([2, 3, 4])
            if f ** o > 30: return None
            return mc('A reaction is order %d in A. If [A] is multiplied by %d (all else equal), the rate is multiplied by' % (o, f), str(f ** o), [str(x) for x in sorted({1, f, f * f, f ** 3, 2 * f}) if x != f ** o], 'Rate ∝ [A]<sup>%d</sup>, so the factor is %d<sup>%d</sup> = %d.' % (o, f, o, f ** o), sort='num')
        m, nn = r.choice([0, 1, 2]), r.choice([1, 2])
        return mc('What is the overall order of %s?' % rl(m, nn, 'NO', 'H<sub>2</sub>'), str(m + nn), [str(x) for x in range(0, 5) if x != m + nn], 'Add the exponents: %d + %d.' % (m, nn), sort='num')
    B.add('g12_order', n, 'Orders and units of k', order, 40)

    def first(r):
        k = round(r.uniform(1, 9.9), 2) * 10 ** r.choice([-4, -3, -2]); A0 = round(r.uniform(0.1, 2.0), 3); kind = r.choice(['conc', 'time', 'half', 'frac', 'k'])
        if kind == 'conc':
            t = round(r.uniform(0.2, 2.5) / k); v = A0 * math.exp(-k * t)
            return fill('A first-order reaction has k = %s s<sup>−1</sup>. If [A]<sub>0</sub> = %s M, what is [A] after %d s?' % (sig(k, 3), sigp(A0, 3), t), [repr(v)], 'ln[A] = ln(%s) − (%s)(%d) → [A] = %s M.' % (sigp(A0, 3), sig(k, 3), t, sig(v, 3)), tol=0.01)
        if kind == 'time':
            p_ = r.choice([10, 20, 25, 40, 50, 60, 75, 90, 95]); v = math.log(100 / (100 - p_)) / k
            return fill('How long (s) does it take for a first-order reaction with k = %s s<sup>−1</sup> to be %d%% complete?' % (sig(k, 3), p_), [repr(v)], '%d%% complete means %d%% remains: t = ln(100/%d)/k = %s s.' % (p_, 100 - p_, 100 - p_, sig(v, 3)), tol=0.01)
        if kind == 'half':
            v = math.log(2) / k
            return fill('What is the half-life (s) of a first-order reaction with k = %s s<sup>−1</sup>?' % sig(k, 3), [repr(v)], 't<sub>½</sub> = 0.693/k = %s s.' % sig(v, 3), tol=0.01)
        if kind == 'frac':
            nh = r.choice([2, 3, 4, 5]); th = r.choice([12, 15, 20, 30, 45, 8]); v = 0.5 ** nh * 100
            return fill('A first-order reaction has a half-life of %d min. What percent of the reactant remains after %d min?' % (th, nh * th), [repr(v)], '%d min = %d half-lives; (½)<sup>%d</sup> = %s%%.' % (nh * th, nh, nh, sigp(v, 3)), tol=0.01)
        t = round(r.uniform(0.3, 2) / k); A = A0 * math.exp(-k * t)
        return fill('In a first-order reaction [A] falls from %s M to %s M in %d s. What is k (s<sup>−1</sup>)?' % (sigp(A0, 3), sigp(A, 3), t), [repr(math.log(A0 / round(float(sigp(A, 3)), 6)) / t)], 'k = ln([A]<sub>0</sub>/[A])/t = ln(%s/%s)/%d = %s s<sup>−1</sup>.' % (sigp(A0, 3), sigp(A, 3), t, sig(k, 3)), tol=0.02)
    B.add('g12_first', n, 'First-order kinetics and half-life', first, 60)['rush'] = True

    def other(r):
        o = r.choice([0, 2, 2]); A0 = round(r.uniform(0.2, 2.0), 2)
        if o == 2:
            k = round(r.uniform(0.01, 2), 3); kind = r.choice(['conc', 'half', 'time'])
            if kind == 'conc':
                t = round(r.uniform(0.5, 5) / (k * A0)); v = 1 / (1 / A0 + k * t)
                return fill('A second-order reaction (rate = k[A]<sup>2</sup>) has k = %s M<sup>−1</sup>s<sup>−1</sup>. If [A]<sub>0</sub> = %s M, what is [A] after %d s?' % (sigp(k, 3), sigp(A0, 2), t), [repr(v)], '1/[A] = 1/%s + %s × %d = %s M<sup>−1</sup>; [A] = %s M.' % (sigp(A0, 2), sigp(k, 3), t, sigp(1 / v, 4), sig(v, 3)), tol=0.01)
            if kind == 'half':
                v = 1 / (k * A0)
                return fill('What is the first half-life (s) of a second-order reaction with k = %s M<sup>−1</sup>s<sup>−1</sup> and [A]<sub>0</sub> = %s M?' % (sigp(k, 3), sigp(A0, 2)), [repr(v)], 't<sub>½</sub> = 1/(k[A]<sub>0</sub>) = %s s. The next half-life will be twice as long.' % sig(v, 3), tol=0.01)
            A = round(A0 * r.uniform(0.1, 0.8), 3); v = (1 / A - 1 / A0) / k
            return fill('How long (s) does it take [A] to fall from %s M to %s M in a second-order reaction with k = %s M<sup>−1</sup>s<sup>−1</sup>?' % (sigp(A0, 2), sigp(A, 3), sigp(k, 3)), [repr(v)], 't = (1/[A] − 1/[A]<sub>0</sub>)/k = %s s.' % sig(v, 3), tol=0.01)
        k = round(r.uniform(0.001, 0.05), 4); kind = r.choice(['conc', 'half'])
        if kind == 'conc':
            t = round(r.uniform(0.1, 0.9) * A0 / k); v = A0 - k * t
            return fill('A zero-order reaction has k = %s M/s. If [A]<sub>0</sub> = %s M, what is [A] after %d s?' % (sigp(k, 3), sigp(A0, 2), t), [repr(v)], '[A] = [A]<sub>0</sub> − kt = %s − %s × %d = %s M.' % (sigp(A0, 2), sigp(k, 3), t, sig(v, 3)), tol=0.01)
        v = A0 / (2 * k)
        return fill('What is the half-life (s) of a zero-order reaction with k = %s M/s and [A]<sub>0</sub> = %s M?' % (sigp(k, 3), sigp(A0, 2)), [repr(v)], 't<sub>½</sub> = [A]<sub>0</sub>/(2k) = %s s.' % sig(v, 3), tol=0.01)
    B.add('g12_other', n, 'Zero- and second-order kinetics', other, 44, lv=2)

    PL = [('A plot of ln[A] against time is a straight line. The reaction is', 'first order in A', ['zero order in A', 'second order in A', 'third order in A'], 'ln[A] = ln[A]<sub>0</sub> − kt is linear in t.'),
          ('A plot of 1/[A] against time is a straight line with positive slope. The reaction is', 'second order in A', ['first order in A', 'zero order in A', 'impossible to tell'], '1/[A] = 1/[A]<sub>0</sub> + kt.'),
          ('A plot of [A] against time is a straight line. The reaction is', 'zero order in A', ['first order in A', 'second order in A', 'at equilibrium'], '[A] = [A]<sub>0</sub> − kt.'),
          ('Successive half-lives of a reaction are 20 s, 20 s, 20 s. The reaction is', 'first order', ['zero order', 'second order', 'third order'], 'Only first-order half-lives are independent of concentration.'),
          ('Successive half-lives of a reaction are 10 s, 20 s, 40 s. The reaction is', 'second order', ['first order', 'zero order', 'third order'], 'For second order t<sub>½</sub> = 1/(k[A]<sub>0</sub>) doubles each time [A]<sub>0</sub> halves.'),
          ('Successive half-lives of a reaction are 40 s, 20 s, 10 s. The reaction is', 'zero order', ['first order', 'second order', 'third order'], 'For zero order t<sub>½</sub> = [A]<sub>0</sub>/(2k) halves each time.'),
          ('For a first-order reaction, the slope of ln[A] against t equals', '−k', ['k', '1/k', '−1/k'], 'ln[A] = −kt + ln[A]<sub>0</sub>.'),
          ('An Arrhenius plot (ln k against 1/T) has slope', '−E<sub>a</sub>/R', ['E<sub>a</sub>/R', '−R/E<sub>a</sub>', 'ln A'], 'ln k = ln A − (E<sub>a</sub>/R)(1/T).')]
    def plots(r):
        s_, a, w, e = r.choice(PL); return mc(s_ + ':', a, w, e)
    B.add('g12_plots', n, 'Graphs and half-lives', plots, 8)

    def arr(r):
        Ea = r.randint(25, 160) * 1000; T1 = r.choice([273, 288, 298, 300, 310, 323, 350]); T2 = T1 + r.choice([10, 15, 20, 25, 30, 50]); k1 = round(r.uniform(1, 9.9), 2) * 10 ** r.choice([-5, -4, -3, -2])
        k2 = k1 * math.exp(Ea / R * (1 / T1 - 1 / T2)); kind = r.choice(['Ea', 'k2', 'ratio'])
        if kind == 'Ea':
            k2r = float(sigp(k2, 3))
            v = R * math.log(k2r / k1) / (1 / T1 - 1 / T2) / 1000
            return fill('A rate constant is %s s<sup>−1</sup> at %d K and %s s<sup>−1</sup> at %d K. What is E<sub>a</sub> (kJ/mol)?' % (sig(k1, 3), T1, sig(k2r, 3), T2), [repr(v)], 'E<sub>a</sub> = R ln(k<sub>2</sub>/k<sub>1</sub>)/(1/T<sub>1</sub> − 1/T<sub>2</sub>) = 8.314 × %s/%s = %s kJ/mol.' % (sigp(math.log(k2r / k1), 4), sig(1 / T1 - 1 / T2, 4), sig(v, 3)), tol=0.01)
        if kind == 'k2':
            return fill('A reaction has E<sub>a</sub> = %d kJ/mol and k = %s s<sup>−1</sup> at %d K. What is k (s<sup>−1</sup>) at %d K?' % (Ea // 1000, sig(k1, 3), T1, T2), [repr(k2)], 'ln(k<sub>2</sub>/k<sub>1</sub>) = (%d/8.314)(1/%d − 1/%d) = %s; k<sub>2</sub> = %s s<sup>−1</sup>.' % (Ea, T1, T2, sigp(math.log(k2 / k1), 3), sig(k2, 3)), tol=0.02)
        v = math.exp(Ea / R * (1 / T1 - 1 / T2))
        return fill('By what factor does the rate constant increase when the temperature rises from %d K to %d K, if E<sub>a</sub> = %d kJ/mol?' % (T1, T2, Ea // 1000), [repr(v)], 'k<sub>2</sub>/k<sub>1</sub> = exp[(E<sub>a</sub>/R)(1/T<sub>1</sub> − 1/T<sub>2</sub>)] = %s.' % sig(v, 3), tol=0.02)
    B.add('g12_arrhenius', n, 'Activation energy and the Arrhenius equation', arr, 50, lv=2)

    def mech(r):
        steps, ov, ints, cats, law = r.choice(MECH)
        st = '<br>'.join('Step %d: %s (%s)' % (i + 1, cf(e), sp) for i, (e, sp) in enumerate(steps))
        kind = r.choice(['int', 'law', 'overall', 'cat', 'mol'])
        lead = 'Consider the mechanism<br>' + st + '<br>'
        sp_all = sorted({x.strip() for e, _ in steps for side in e.replace('⇌', '→').split('→') for x in side.split('+')} - {''})
        sp_all = [x.split(' ', 1)[1] if x[0].isdigit() and ' ' in x else x for x in sp_all]
        if kind == 'int':
            others = [x for x in sp_all if x not in ints and x not in cats]
            return mc(lead + 'Which species is an intermediate?', cf(ints[0]), [cf(x) for x in r.sample(others, min(3, len(others)))], 'An intermediate is formed in one step and consumed in a later step: %s.' % ', '.join(cf(x) for x in ints) + (' %s is a catalyst (consumed first, regenerated later).' % cf(cats[0]) if cats else ''))
        if kind == 'cat':
            if not cats: return None
            others = [x for x in sp_all if x not in cats]
            return mc(lead + 'Which species acts as a catalyst?', cf(cats[0]), [cf(x) for x in r.sample(others, min(3, len(others)))], '%s is used in step 1 and regenerated later; %s is an intermediate.' % (cf(cats[0]), ', '.join(cf(x) for x in ints)))
        if kind == 'law':
            cands = [law_of(ov)] + [law_of(e) for e, _ in steps]
            near = []
            for w in cands:
                if w != law and w not in near: near.append(w)
            if len(near) < 3:
                wr = [w for w in WRONG_RL if w != law and w not in near and any('[%s]' % x in w for x in sp_all)]
                near += wr[:3 - len(near)]
            if len(near) < 3: return None
            return mc(lead + 'What rate law does this mechanism predict?', cf(law), [cf(w) for w in near], 'The slow step sets the rate.' + (' Its intermediate is replaced using the fast equilibrium before it.' if 'equilibrium' in steps[0][1] else '') + ' Result: %s.' % cf(law))
        if kind == 'overall':
            fake = [ov.replace('→', '+ %s →' % ints[0])] if ints else []
            alt = [steps[0][0].replace('⇌', '→'), steps[-1][0].replace('⇌', '→')] + fake
            return mc(lead + 'What is the overall reaction?', cf(ov), [cf(a) for a in alt if a != ov], 'Add the steps and cancel species that appear on both sides (the intermediates' + (' and catalyst' if cats else '') + ').')
        e0 = steps[0][0].replace('⇌', '→').split('→')[0]
        cnt = sum(int(x.strip().split(' ')[0]) if x.strip()[0].isdigit() else 1 for x in e0.split('+'))
        if cnt > 3: return None
        nm = {1: 'unimolecular', 2: 'bimolecular', 3: 'termolecular'}[cnt]
        return mc(lead + 'What is the molecularity of step 1?', nm, [x for x in ['unimolecular', 'bimolecular', 'termolecular', 'zero-molecular'] if x != nm], 'Count the reactant particles in the elementary step: %d.' % cnt)
    B.add('g12_mech', n, 'Reaction mechanisms', mech, 40)

    CQ = [('A catalyst increases the rate of a reaction by', 'providing a pathway with a lower activation energy', ['increasing ΔH', 'shifting the equilibrium toward products', 'raising the kinetic energy of the molecules'], 'Same ΔH and K, lower E<sub>a</sub>.'),
          ('Which change does NOT affect the rate constant k?', 'doubling the concentration of a reactant', ['raising the temperature', 'adding a catalyst', 'using a different solvent'], 'k depends on temperature, catalyst and medium, not on concentration.'),
          ('Increasing temperature speeds up most reactions mainly because', 'a larger fraction of collisions have energy at least E<sub>a</sub>', ['the activation energy decreases', 'molecules become larger', 'ΔH becomes more negative'], 'The high-energy tail of the distribution grows strongly with T.'),
          ('A reaction with a large activation energy', 'is very sensitive to temperature', ['is always fast', 'is always exothermic', 'does not depend on temperature'], 'The larger E<sub>a</sub>, the steeper the Arrhenius plot.'),
          ('Grinding a solid reactant into a fine powder speeds a heterogeneous reaction because', 'it increases the surface area available for collisions', ['it raises E<sub>a</sub>', 'it changes ΔH', 'it increases the temperature'], 'More exposed particles mean more collisions per second.'),
          ('For an exothermic reaction, E<sub>a</sub> of the reverse reaction is', 'larger than E<sub>a</sub> of the forward reaction', ['smaller than E<sub>a</sub> forward', 'equal to E<sub>a</sub> forward', 'zero'], 'E<sub>a,rev</sub> = E<sub>a,fwd</sub> − ΔH, and ΔH < 0.'),
          ('The activated complex is', 'the highest-energy arrangement along the reaction path', ['a stable intermediate that can be isolated', 'the product of the slow step', 'a catalyst'], 'It sits at the top of the energy barrier and cannot be isolated.'),
          ('A catalytic converter in a car is an example of', 'heterogeneous catalysis', ['homogeneous catalysis', 'enzyme catalysis', 'autocatalysis'], 'Solid Pt/Pd/Rh surfaces with gaseous reactants.'),
          ('Why must a mechanism\'s rate law match experiment but cannot prove the mechanism?', 'Different mechanisms can predict the same rate law', ['Rate laws are always guesses', 'Mechanisms cannot be tested', 'Elementary steps have no rate laws'], 'Agreement rules a mechanism in, not out the alternatives.')]
    def concept(r):
        s_, a, w, e = r.choice(CQ); return mc(s_, a, w, e)
    B.add('g12_concept', n, 'Kinetics: concepts', concept, 9)

RANK = []
def _r():
    r = random.Random(121)
    for _ in range(10):
        Eas = sorted(r.sample(range(30, 150, 10), 4))
        RANK.append(rank('misc', 'Four reactions have the same frequency factor A. Order them from fastest to slowest at 298 K.', ['E<sub>a</sub> = %d kJ/mol' % e for e in Eas], 'k = Ae<sup>−Ea/RT</sup>: the lower the barrier, the faster.', r))
_r()
