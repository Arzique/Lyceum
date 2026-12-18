from common import *
import math, random

CH = dict(n=13, short='Equilibrium', title='Chemical Equilibrium', color='#2dd4bf')

# reactants, products as (coef, species, phase); ΔH kJ (None = not used for T questions)
RX = [([(1, 'N2', 'g'), (3, 'H2', 'g')], [(2, 'NH3', 'g')], -92),
      ([(2, 'SO2', 'g'), (1, 'O2', 'g')], [(2, 'SO3', 'g')], -198),
      ([(1, 'N2O4', 'g')], [(2, 'NO2', 'g')], 57),
      ([(1, 'CaCO3', 's')], [(1, 'CaO', 's'), (1, 'CO2', 'g')], 178),
      ([(1, 'PCl5', 'g')], [(1, 'PCl3', 'g'), (1, 'Cl2', 'g')], 88),
      ([(1, 'CO', 'g'), (3, 'H2', 'g')], [(1, 'CH4', 'g'), (1, 'H2O', 'g')], -206),
      ([(1, 'C', 's'), (1, 'H2O', 'g')], [(1, 'CO', 'g'), (1, 'H2', 'g')], 131),
      ([(2, 'NO', 'g'), (1, 'O2', 'g')], [(2, 'NO2', 'g')], -114),
      ([(1, 'CO', 'g'), (1, 'H2O', 'g')], [(1, 'CO2', 'g'), (1, 'H2', 'g')], -41),
      ([(2, 'NOBr', 'g')], [(2, 'NO', 'g'), (1, 'Br2', 'g')], 16),
      ([(2, 'H2O', 'g')], [(2, 'H2', 'g'), (1, 'O2', 'g')], 484),
      ([(1, 'AgCl', 's')], [(1, 'Ag^+', 'aq'), (1, 'Cl^-', 'aq')], None),
      ([(1, 'NH3', 'aq'), (1, 'H2O', 'l')], [(1, 'NH4^+', 'aq'), (1, 'OH^-', 'aq')], None),
      ([(1, 'Fe^3+', 'aq'), (1, 'SCN^-', 'aq')], [(1, 'FeSCN^2+', 'aq')], None),
      ([(4, 'HCl', 'g'), (1, 'O2', 'g')], [(2, 'Cl2', 'g'), (2, 'H2O', 'g')], -114),
      ([(1, 'H2', 'g'), (1, 'I2', 's')], [(2, 'HI', 'g')], 53)]

def side(L): return ' + '.join(('%d ' % c if c > 1 else '') + cf(s) + '(%s)' % ph for c, s, ph in L)
def eqn(rx): return side(rx[0]) + ' ⇌ ' + side(rx[1])
def term(c, s, sq=True):
    return ('[%s]' % cf(s) if sq else 'P<sub>%s</sub>' % cf(s)) + ('<sup>%d</sup>' % c if c > 1 else '')
def kexpr(rx, include_all=False, sq=True, flip=False, nocoef=False):
    def part(L):
        L = [(1 if nocoef else c, s, ph) for c, s, ph in L if include_all or ph in ('g', 'aq')]
        if not sq: L = [x for x in L if x[2] == 'g']
        return ''.join(term(c, s, sq) for c, s, ph in L) or '1'
    top, bot = part(rx[1]), part(rx[0])
    if flip: top, bot = bot, top
    if bot == '1': return 'K = ' + top
    return 'K = %s / %s' % (top, bot if len(bot) < 10 or bot.count('[') == 1 else '(' + bot + ')')
def dn(rx): return sum(c for c, s, ph in rx[1] if ph == 'g') - sum(c for c, s, ph in rx[0] if ph == 'g')

def fig_approach():
    p = Plot(70, 40, 440, 160, (0, 100), (0, 1.5))
    p.axes('time', 'concentration (M)', yt=(0, 0.5, 1.0, 1.5))
    k = 0.06
    p.curve(lambda t: 1 - 0.7 * (1 - math.exp(-k * t)), 0, 100, '#38bdf8')
    p.curve(lambda t: 1.4 * (1 - math.exp(-k * t)), 0, 100, '#fbbf24')
    p.poly([(55, 0), (55, 1.0)], '#94a3b8', 1, '4 4')
    s = txt(20, 24, 'N₂O₄(g) ⇌ 2 NO₂(g): concentrations level off, but both reactions continue', 'ti', 'start') + p.s
    s += txt(p.X(80), p.Y(0.30) - 10, '[N₂O₄]', 'at', 'middle') + txt(p.X(80), p.Y(1.4) + 20, '[NO₂]', 'at', 'middle')
    s += txt(p.X(27), p.Y(0.08), 'kinetic region', 'sm') + txt(p.X(78), p.Y(0.08), 'equilibrium: constant concentrations', 'sm')
    return svg(620, 245, 'Approach to equilibrium', s)

def fig_q():
    s = txt(20, 22, 'Compare Q with K to predict the direction of change', 'ti', 'start')
    y = 90
    s += ln(60, y, 580, y, 'b2') + circ(320, y, 6, '#fbbf24', 'none') + txt(320, y - 14, 'Q = K', 'at') + txt(320, y + 26, 'at equilibrium', 'sm')
    s += arrow(120, y + 50, 296, y + 50, 'b2', '#38bdf8', 8) + arrow(520, y + 50, 344, y + 50, 'b2', '#fb7185', 8)
    s += txt(160, y - 14, 'Q < K', 'at') + txt(160, y + 26, 'too much reactant', 'sm') + txt(200, y + 70, 'Q rises to K: reaction goes right', 'sm')
    s += txt(480, y - 14, 'Q > K', 'at') + txt(480, y + 26, 'too much product', 'sm') + txt(440, y + 70, 'Q falls to K: reaction goes left', 'sm')
    s += txt(320, 190, 'Q has the same form as K but uses the current (not equilibrium) concentrations', 'sm')
    return svg(640, 204, 'Reaction quotient compared with K', s)

def fig_lechat():
    p = Plot(70, 40, 470, 160, (0, 100), (0, 3.2))
    p.axes('time', 'concentration (M)', xt=(), yt=(0, 1, 2, 3))
    # N2 + 3H2 <-> 2NH3, H2 added at t=40
    def e(t, a, b, tau=8): return b + (a - b) * math.exp(-(t - 40) / tau)
    p.poly([(0, 2.4), (40, 2.4), (40, 3.1)], '#38bdf8'); p.curve(lambda t: e(t, 3.1, 2.75), 40, 100, '#38bdf8', 80)
    p.poly([(0, 1.0), (40, 1.0)], '#a78bfa'); p.curve(lambda t: e(t, 1.0, 0.88), 40, 100, '#a78bfa', 80)
    p.poly([(0, 0.6), (40, 0.6)], '#fbbf24'); p.curve(lambda t: e(t, 0.6, 0.84), 40, 100, '#fbbf24', 80)
    p.poly([(40, 0), (40, 3.2)], '#94a3b8', 1, '4 4')
    s = txt(20, 24, 'Adding H₂ to N₂ + 3 H₂ ⇌ 2 NH₃ at equilibrium', 'ti', 'start') + p.s
    s += txt(p.X(20), p.Y(2.4) - 8, 'H₂', 'at') + txt(p.X(20), p.Y(1.0) - 8, 'N₂', 'at') + txt(p.X(20), p.Y(0.6) + 18, 'NH₃', 'at')
    s += txt(p.X(41), p.Y(3.15), 'H₂ added', 'sm', 'start') + txt(p.X(74), p.Y(1.55), 'shift right: N₂ and H₂ used up, NH₃ forms', 'sm')
    return svg(620, 240, 'Le Chatelier response to added hydrogen', s)

def lesson():
    L = md('''
Many reactions do not go to completion. They stop at a mixture in which reactants and products coexist with constant concentrations. This chapter describes that **chemical equilibrium** quantitatively with the **equilibrium constant** K, shows how to predict the direction of a reaction with the **reaction quotient** Q, how to calculate equilibrium concentrations with ICE tables, and how a system at equilibrium responds when it is disturbed (**Le Châtelier's principle**). The same ideas run through the next two chapters on acids, bases and solubility.

## 1. Dynamic equilibrium
In a closed flask of N_{2}O_{4}, some molecules split into NO_{2}; as NO_{2} builds up, pairs of NO_{2} recombine. Eventually the forward and reverse rates are equal. Concentrations then stop changing, but both reactions keep going: the equilibrium is **dynamic**. The same equilibrium mixture is reached whether you start from pure N_{2}O_{4}, pure NO_{2} or any mix (at the same temperature and total amounts of N and O).
''')
    L += fig(fig_approach(), '**Figure 1.** Before the dashed line the system is still changing; after it the concentrations are constant because the forward and reverse rates are equal.')
    L += md('''
## 2. The equilibrium constant
For a A + b B ⇌ c C + d D, the **law of mass action** says that at equilibrium

<p class="mono" style="text-align:center">K<sub>c</sub> = [C]<sup>c</sup>[D]<sup>d</sup> / ([A]<sup>a</sup>[B]<sup>b</sup>)</p>

Products go on top, reactants on the bottom, each raised to its coefficient. **Pure solids and pure liquids are left out** (their "concentration" is constant), so for CaCO_{3}(s) ⇌ CaO(s) + CO_{2}(g), K_{c} = [CO_{2}]. Water as the solvent is also left out. K has no units in careful work (each concentration is divided by a 1 M standard), and its value depends only on temperature.

For gases, K can be written with partial pressures, K_{p}. The two are related by

<p class="mono" style="text-align:center">K<sub>p</sub> = K<sub>c</sub>(RT)<sup>Δn</sup></p>

where Δn = (moles of gaseous products) − (moles of gaseous reactants), R = 0.08206 L·atm/(mol·K) and T is in kelvins. When Δn = 0, K_{p} = K_{c}.

**What the size of K means.** K ≫ 1 (say above 10^{3}): products dominate at equilibrium. K ≪ 1 (below 10^{−3}): very little product forms. K near 1: significant amounts of both.

**Manipulating K.**
- Reverse the equation: K' = 1/K.
- Multiply the equation by n: K' = K^{n} (halving it gives √K).
- Add two equations: multiply their K values, K_{3} = K_{1} × K_{2}.

## 3. The reaction quotient Q
Q has the same form as K but uses whatever concentrations are present at the moment. Comparing Q with K tells which way the reaction must go to reach equilibrium.
''')
    L += fig(fig_q(), '**Figure 2.** A system always moves toward Q = K.')
    L += md('''
## 4. Calculating equilibrium concentrations: ICE tables
Write the **I**nitial concentrations, the **C**hange in terms of one unknown x (using the coefficients), and the **E**quilibrium concentrations, then substitute into the K expression.

- If you are given one equilibrium concentration, use it to find x, then the rest, then K.
- If you are given K, solve for x. When the equation is a perfect square, take the square root. Otherwise use the quadratic formula, or, when K is small compared with the initial concentrations, the **small-x approximation**: assume x is negligible next to the initial concentration, solve the easy equation, then check that x is under 5% of the initial value.

## 5. Le Châtelier's principle
If a system at equilibrium is disturbed, it shifts in the direction that partly undoes the disturbance.
''')
    L += table(['Disturbance', 'Shift', 'K changes?'], [
        ['add a reactant or remove a product', 'right (toward products)', 'no'],
        ['add a product or remove a reactant', 'left (toward reactants)', 'no'],
        ['decrease volume (raise pressure) of a gas mixture', 'toward fewer moles of gas', 'no'],
        ['increase volume (lower pressure)', 'toward more moles of gas', 'no'],
        ['add an inert gas at constant volume', 'none (partial pressures unchanged)', 'no'],
        ['raise temperature', 'in the endothermic direction', '**yes**: K rises if ΔH > 0, falls if ΔH < 0'],
        ['lower temperature', 'in the exothermic direction', '**yes**'],
        ['add a catalyst', 'none; equilibrium is reached faster', 'no'],
        ['add or remove a pure solid or liquid', 'none', 'no']])
    L += fig(fig_lechat(), '**Figure 3.** After H_{2} is added, some of it reacts with N_{2} to make more NH_{3}. The new equilibrium has more H_{2} than before, but less than was added. K is unchanged.')
    L += md('''
To handle temperature, treat heat as a reactant (endothermic) or a product (exothermic). For the exothermic Haber process, N_{2} + 3 H_{2} ⇌ 2 NH_{3} + heat, a low temperature favors ammonia but makes the reaction slow; industry compromises at about 400–450 °C, high pressure (favoring the 2 moles of gas over 4) and an iron catalyst, and removes NH_{3} as it forms.

The quantitative temperature dependence is the **van 't Hoff equation**, ln(K_{2}/K_{1}) = −(ΔH°/R)(1/T_{2} − 1/T_{1}), which has the same form as the Arrhenius and Clausius–Clapeyron equations.
''')
    ex_reset()
    L += ex('Writing K', 'Write K_{c} for 3 Fe(s) + 4 H_{2}O(g) ⇌ Fe_{3}O_{4}(s) + 4 H_{2}(g).', 'Leave out the solids: **K_{c} = [H_{2}]^{4}/[H_{2}O]^{4}**.')
    L += ex('K_{p} from K_{c}', 'For N_{2} + 3 H_{2} ⇌ 2 NH_{3}, K_{c} = 0.105 at 472 °C. Find K_{p}.', 'Δn = 2 − 4 = −2; T = 745 K. K_{p} = 0.105 × (0.08206 × 745)^{−2} = 0.105/3737 = **2.81 × 10^{−5}**.')
    L += ex('Q and direction', 'For H_{2} + I_{2} ⇌ 2 HI, K_{c} = 50.5 at 448 °C. A flask holds 0.100 M H_{2}, 0.100 M I_{2} and 1.00 M HI. Which way does the reaction go?', 'Q = (1.00)^{2}/(0.100 × 0.100) = 100 > K, so the reaction proceeds **to the left**, making H_{2} and I_{2}.')
    L += ex('ICE with a perfect square', 'For H_{2} + I_{2} ⇌ 2 HI, K_{c} = 50.5. Starting with 0.200 M H_{2} and 0.200 M I_{2}, find the equilibrium concentrations.',
            'Equilibrium: [H_{2}] = [I_{2}] = 0.200 − x, [HI] = 2x. 50.5 = (2x)^{2}/(0.200 − x)^{2}; √50.5 = 7.106 = 2x/(0.200 − x); x = 0.156. **[H_{2}] = [I_{2}] = 0.044 M, [HI] = 0.312 M**.')
    L += ex('Small-x approximation', 'A reaction A(g) ⇌ B(g) + C(g) has K_{c} = 1.0 × 10^{−5}. Starting with [A]_{0} = 0.50 M, find [B] at equilibrium.',
            'x^{2}/(0.50 − x) = 1.0 × 10^{−5}. Assume 0.50 − x ≈ 0.50: x = √(5.0 × 10^{−6}) = 2.2 × 10^{−3} M, which is 0.45% of 0.50, so the approximation holds. **[B] = 2.2 × 10^{−3} M**.')
    L += md('''
## 6. Common mistakes
- Including solids, pure liquids or the solvent in K.
- Forgetting the coefficients as exponents, or using them as multipliers inside the brackets.
- Thinking K changes when concentrations or pressure change. Only temperature changes K.
- Using initial concentrations in K. K uses equilibrium values; Q uses current values.
- In the ICE table, forgetting to multiply x by the coefficient (2x for 2 HI).
- Saying a catalyst increases the yield. It only speeds the approach to equilibrium.

## 7. Check yourself
- If K for A ⇌ B is 25, what is K for 2 B ⇌ 2 A?
- For 2 SO_{2} + O_{2} ⇌ 2 SO_{3} (exothermic), give three changes that increase the yield of SO_{3}.
- Why does adding argon at constant volume not shift an equilibrium?
- When is K_{p} equal to K_{c}?
- If Q = 0.010 and K = 5.0, which concentrations will rise?

## Summary
- At equilibrium the forward and reverse rates are equal; concentrations are constant.
- K = products^{coef}/reactants^{coef}, with no solids, pure liquids or solvent; K depends only on T.
- K_{p} = K_{c}(RT)^{Δn}; reverse → 1/K; × n → K^{n}; add → multiply.
- Q < K: go right; Q > K: go left; Q = K: at equilibrium.
- ICE tables; small-x approximation with the 5% check.
- Le Châtelier: shifts counteract changes; only temperature changes K.
''')
    return L

CARDS = [
    ('Equilibrium constant K<sub>c</sub>', '[products]<sup>coef</sup>/[reactants]<sup>coef</sup> at equilibrium; omit solids, pure liquids and solvent'),
    ('K<sub>p</sub> and K<sub>c</sub>', 'K<sub>p</sub> = K<sub>c</sub>(RT)<sup>Δn</sup>, Δn = mol gas products − mol gas reactants'),
    ('Reversing a reaction', 'K\' = 1/K'),
    ('Multiplying a reaction by n', 'K\' = K<sup>n</sup>'),
    ('Adding reactions', 'Multiply their K values'),
    ('Q < K', 'Reaction proceeds to the right (toward products)'),
    ('Q > K', 'Reaction proceeds to the left (toward reactants)'),
    ('Le Châtelier\'s principle', 'A disturbed equilibrium shifts to partly counteract the change'),
    ('The only change that alters K', 'Temperature'),
    ('Effect of a catalyst on equilibrium', 'None; equilibrium is reached faster'),
    ('Decreasing volume of a gas equilibrium', 'Shifts toward fewer moles of gas'),
    ('Small-x approximation check', 'x must be less than 5% of the initial concentration'),
    ('Raising T for an exothermic reaction', 'Shifts left; K decreases'),
]

def bank(B, n):
    def expr(r):
        rx = r.choice(RX); right = kexpr(rx)
        wr = [kexpr(rx, flip=True), kexpr(rx, include_all=True), kexpr(rx, nocoef=True)]
        wr = [w for w in wr if w != right]
        if len(set(wr)) < 3: wr.append(kexpr(rx, flip=True, nocoef=True))
        if len(set(wr)) < 3: wr.append(right.replace(' / ', ' × ').replace('(', '').replace(')', ''))
        return mc('Which is the equilibrium-constant expression K<sub>c</sub> for %s?' % eqn(rx), right, wr,
                  'Products over reactants, each raised to its coefficient; solids and pure liquids are omitted.')
    B.add('g13_expr', n, 'Writing equilibrium expressions', expr, 40)['rush'] = True

    def kp(r):
        rx = r.choice([x for x in RX if all(ph in ('g', 's') for c, s, ph in x[0] + x[1]) and dn(x) != 0])
        Kc = round(r.uniform(1, 9.9), 2) * 10 ** r.randint(-4, 3); T = r.choice([298, 350, 400, 500, 700, 745, 1000]); d = dn(rx)
        Kp = Kc * (0.08206 * T) ** d
        if r.random() < .3:
            return mc('For %s, what is Δn used in K<sub>p</sub> = K<sub>c</sub>(RT)<sup>Δn</sup>?' % eqn(rx), str(d), [str(x) for x in (-3, -2, -1, 1, 2, 3) if x != d], 'Δn = moles of gaseous products − moles of gaseous reactants = %d (solids do not count).' % d, sort='num')
        if r.random() < .5:
            return fill('For %s, K<sub>c</sub> = %s at %d K. What is K<sub>p</sub>?' % (eqn(rx), sig(Kc, 3), T), [repr(Kp)], 'Δn = %d; K<sub>p</sub> = %s × (0.08206 × %d)<sup>%d</sup> = %s.' % (d, sig(Kc, 3), T, d, sig(Kp, 3)), tol=0.01)
        return fill('For %s, K<sub>p</sub> = %s at %d K. What is K<sub>c</sub>?' % (eqn(rx), sig(Kp, 3), T), [repr(Kc)], 'Δn = %d; K<sub>c</sub> = K<sub>p</sub>/(RT)<sup>Δn</sup> = %s.' % (d, sig(Kc, 3)), tol=0.01)
    B.add('g13_kp', n, 'K<sub>p</sub> and K<sub>c</sub>', kp, 40)

    def manip(r):
        K = round(r.uniform(1, 9.9), 2) * 10 ** r.randint(-5, 4); kind = r.choice(['rev', 'mult', 'half', 'revmult', 'add'])
        if kind == 'rev': v, how = 1 / K, 'reversed: K\' = 1/K'; d = 'the reverse reaction'
        elif kind == 'mult': v, how = K ** 2, 'doubled: K\' = K<sup>2</sup>'; d = 'the reaction with all coefficients doubled'
        elif kind == 'half': v, how = math.sqrt(K), 'halved: K\' = K<sup>½</sup>'; d = 'the reaction with all coefficients halved'
        elif kind == 'revmult': v, how = K ** -2, 'reversed and doubled: K\' = K<sup>−2</sup>'; d = 'the reverse reaction with all coefficients doubled'
        else:
            K2 = round(r.uniform(1, 9.9), 2) * 10 ** r.randint(-5, 4); v = K * K2
            return fill('Reaction 1 has K<sub>1</sub> = %s and reaction 2 has K<sub>2</sub> = %s. What is K for the overall reaction obtained by adding them?' % (sig(K, 3), sig(K2, 3)), [repr(v)], 'Adding reactions multiplies K: %s.' % sig(v, 3), tol=0.01)
        return fill('A reaction has K = %s. What is K for %s?' % (sig(K, 3), d), [repr(v)], 'The equation is %s = %s.' % (how, sig(v, 3)), tol=0.01)
    B.add('g13_manip', n, 'Manipulating K', manip, 40)

    def calc(r):
        rx = r.choice([x for x in RX if x[0][0][2] in ('g',) and len([1 for c, s, ph in x[0] + x[1] if ph == 'g']) >= 2])
        conc = {s: round(r.uniform(0.05, 1.5), 3) for c, s, ph in rx[0] + rx[1] if ph == 'g'}
        K = 1.0
        for c, s, ph in rx[1]:
            if ph == 'g': K *= conc[s] ** c
        for c, s, ph in rx[0]:
            if ph == 'g': K /= conc[s] ** c
        lst = ', '.join('[%s] = %s M' % (cf(s), sigp(v, 3)) for s, v in conc.items())
        if r.random() < .6:
            return fill('At equilibrium, %s for %s. Calculate K<sub>c</sub>.' % (lst, eqn(rx)), [repr(K)], '%s = %s.' % (kexpr(rx), sig(K, 3)), tol=0.01)
        Kd = float(sigp(K, 3))
        sp = list(conc); Q = 1.0
        qconc = {s: round(v * r.uniform(0.4, 2.2), 3) for s, v in conc.items()}
        for c, s, ph in rx[1]:
            if ph == 'g': Q *= qconc[s] ** c
        for c, s, ph in rx[0]:
            if ph == 'g': Q /= qconc[s] ** c
        if abs(math.log(Q / Kd)) < 0.1: return None
        ql = ', '.join('[%s] = %s M' % (cf(s), sigp(v, 3)) for s, v in qconc.items())
        right = 'to the right, forming more products' if Q < Kd else 'to the left, forming more reactants'
        return mc('For %s, K<sub>c</sub> = %s. A mixture has %s. Which way will it shift?' % (eqn(rx), sig(Kd, 3), ql), right,
                  ['to the left, forming more reactants' if Q < Kd else 'to the right, forming more products', 'no shift: it is at equilibrium', 'it depends on the catalyst'],
                  'Q = %s, which is %s K, so the reaction proceeds %s.' % (sig(Q, 3), 'less than' if Q < Kd else 'greater than', right.split(',')[0]))
    B.add('g13_calc', n, 'K and Q from concentrations', calc, 60)['rush'] = True

    def ice(r):
        kind = r.choice(['given', 'square', 'small', 'quad'])
        if kind == 'given':
            # A + B <=> 2C style with one measured equilibrium value
            a0, b0 = round(r.uniform(0.3, 1.5), 2), round(r.uniform(0.3, 1.5), 2); x = round(r.uniform(0.05, 0.9) * min(a0, b0), 3)
            sys = r.choice([('H2', 'I2', 'HI', 2), ('N2', 'O2', 'NO', 2), ('CO', 'H2O', 'CO2 and H2', 1)])
            if sys[3] == 2:
                K = (2 * x) ** 2 / ((a0 - x) * (b0 - x))
                return fill('%s M %s and %s M %s are mixed. At equilibrium for %s(g) + %s(g) ⇌ 2 %s(g), [%s] = %s M. Calculate K<sub>c</sub>.' % (sigp(a0, 2), cf(sys[0]), sigp(b0, 2), cf(sys[1]), cf(sys[0]), cf(sys[1]), cf(sys[2]), cf(sys[2]), sigp(2 * x, 3)),
                            [repr(K)], 'x = %s/2 = %s; [%s] = %s, [%s] = %s; K = (%s)<sup>2</sup>/(%s × %s) = %s.' % (sigp(2 * x, 3), sigp(x, 3), cf(sys[0]), sigp(a0 - x, 3), cf(sys[1]), sigp(b0 - x, 3), sigp(2 * x, 3), sigp(a0 - x, 3), sigp(b0 - x, 3), sig(K, 3)), tol=0.02)
            K = x * x / ((a0 - x) * (b0 - x))
            return fill('%s M CO and %s M H<sub>2</sub>O are mixed. At equilibrium for CO(g) + H<sub>2</sub>O(g) ⇌ CO<sub>2</sub>(g) + H<sub>2</sub>(g), [CO<sub>2</sub>] = %s M. Calculate K<sub>c</sub>.' % (sigp(a0, 2), sigp(b0, 2), sigp(x, 3)),
                        [repr(K)], '[CO] = %s, [H<sub>2</sub>O] = %s, [CO<sub>2</sub>] = [H<sub>2</sub>] = %s; K = %s.' % (sigp(a0 - x, 3), sigp(b0 - x, 3), sigp(x, 3), sig(K, 3)), tol=0.02)
        if kind == 'square':
            K = round(r.uniform(4, 80), 1); a0 = round(r.uniform(0.1, 1.5), 3); q = math.sqrt(K); x = q * a0 / (2 + q)
            ask = r.choice(['HI', 'H2'])
            v = 2 * x if ask == 'HI' else a0 - x
            return fill('For H<sub>2</sub>(g) + I<sub>2</sub>(g) ⇌ 2 HI(g), K<sub>c</sub> = %s. Starting with %s M each of H<sub>2</sub> and I<sub>2</sub>, what is [%s] at equilibrium?' % (sigp(K, 3), sigp(a0, 3), cf(ask)), [repr(v)],
                        '√K = %s = 2x/(%s − x) → x = %s. [HI] = 2x = %s M; [H<sub>2</sub>] = %s M.' % (sigp(q, 4), sigp(a0, 3), sigp(x, 3), sigp(2 * x, 3), sigp(a0 - x, 3)), tol=0.01)
        if kind == 'small':
            K = round(r.uniform(1, 9.9), 1) * 10 ** r.randint(-9, -5); a0 = round(r.uniform(0.1, 2.0), 2)
            x = (-K + math.sqrt(K * K + 4 * K * a0)) / 2
            return fill('For A(g) ⇌ B(g) + C(g), K<sub>c</sub> = %s. If [A]<sub>0</sub> = %s M and no B or C is present, what is [B] at equilibrium (M)?' % (sig(K, 2), sigp(a0, 2)), [repr(x)],
                        'x<sup>2</sup>/(%s − x) = %s. Small K: x ≈ √(%s × %s) = %s M (%.2g%% of [A]<sub>0</sub>, so the approximation is fine).' % (sigp(a0, 2), sig(K, 2), sig(K, 2), sigp(a0, 2), sig(x, 3), 100 * x / a0), tol=0.02)
        K = round(r.uniform(0.01, 2), 3); a0 = round(r.uniform(0.1, 1.5), 2)
        x = (-K + math.sqrt(K * K + 4 * K * a0)) / 2
        return fill('For PCl<sub>5</sub>(g) ⇌ PCl<sub>3</sub>(g) + Cl<sub>2</sub>(g), K<sub>c</sub> = %s at a high temperature. If [PCl<sub>5</sub>]<sub>0</sub> = %s M, what is [Cl<sub>2</sub>] at equilibrium (M)?' % (sigp(K, 3), sigp(a0, 2)), [repr(x)],
                    'x<sup>2</sup>/(%s − x) = %s → x<sup>2</sup> + %sx − %s = 0. K is not small, so use the quadratic formula: x = %s M.' % (sigp(a0, 2), sigp(K, 3), sigp(K, 3), sigp(K * a0, 3), sig(x, 3)), tol=0.01)
    B.add('g13_ice', n, 'ICE tables', ice, 60, lv=2)

    def lechat(r):
        rx = r.choice([x for x in RX if x[2] is not None]); kind = r.choice(['add', 'remove', 'vol', 'T', 'cat', 'inert', 'solid'])
        gas_r = sum(c for c, s, ph in rx[0] if ph == 'g'); gas_p = sum(c for c, s, ph in rx[1] if ph == 'g')
        opts = ['shifts right', 'shifts left', 'no shift']
        if kind in ('add', 'remove'):
            pool = [(s, 'r') for c, s, ph in rx[0] if ph == 'g'] + [(s, 'p') for c, s, ph in rx[1] if ph == 'g']
            s_, w = r.choice(pool)
            right = 'shifts right' if (w == 'r') == (kind == 'add') else 'shifts left'
            return mc('For %s at equilibrium, %s %s. The equilibrium' % (eqn(rx), 'some' if kind == 'add' else 'some of the', cf(s_) + (' is added' if kind == 'add' else ' is removed')), right, [o for o in opts if o != right],
                      '%s a %s pushes the system %s to use it up / replace it.' % ('Adding' if kind == 'add' else 'Removing', 'reactant' if w == 'r' else 'product', right.split()[1]))
        if kind == 'vol':
            if gas_r == gas_p: right = 'no shift'
            else:
                dec = r.random() < .5
                right = ('shifts right' if gas_p < gas_r else 'shifts left') if dec else ('shifts right' if gas_p > gas_r else 'shifts left')
                return mc('For %s at equilibrium, the volume is %s. The equilibrium' % (eqn(rx), 'decreased (pressure increased)' if dec else 'increased (pressure decreased)'), right, [o for o in opts if o != right],
                          'Gas moles: %d on the left, %d on the right. %s favors the side with %s moles of gas.' % (gas_r, gas_p, 'Compression' if dec else 'Expansion', 'fewer' if dec else 'more'))
            return mc('For %s at equilibrium, the volume is halved. The equilibrium' % eqn(rx), right, [o for o in opts if o != right], 'Equal moles of gas on both sides (%d), so pressure changes do not shift it.' % gas_r)
        if kind == 'T':
            up = r.random() < .5; endo = rx[2] > 0
            right = 'shifts right' if up == endo else 'shifts left'
            kch = 'K increases' if up == endo else 'K decreases'
            if r.random() < .5:
                return mc('For %s, ΔH° = %+d kJ. If the temperature is %s, the equilibrium' % (eqn(rx), rx[2], 'raised' if up else 'lowered'), right, [o for o in opts if o != right], 'Treat heat as a %s. %s, and %s.' % ('reactant' if endo else 'product', right.capitalize(), kch))
            return mc('For %s, ΔH° = %+d kJ. What happens to K when the temperature is %s?' % (eqn(rx), rx[2], 'raised' if up else 'lowered'), kch, ['K increases' if kch == 'K decreases' else 'K decreases', 'K does not change', 'K becomes zero'], 'Only temperature changes K. %s reaction, T %s: %s.' % ('Endothermic' if endo else 'Exothermic', 'up' if up else 'down', kch))
        if kind == 'cat':
            return mc('A catalyst is added to %s at equilibrium. The equilibrium' % eqn(rx), 'no shift', ['shifts right', 'shifts left', 'K increases'], 'A catalyst speeds both directions equally.')
        if kind == 'inert':
            return mc('Argon is added to %s at equilibrium, at constant volume. The equilibrium' % eqn(rx), 'no shift', ['shifts right', 'shifts left', 'shifts toward fewer moles of gas'], 'Partial pressures (and concentrations) of the reacting gases do not change.')
        sol = [s for c, s, ph in rx[0] + rx[1] if ph in ('s', 'l')]
        if not sol: return None
        return mc('More %s is added to %s at equilibrium. The equilibrium' % (cf(sol[0]), eqn(rx)), 'no shift', ['shifts right', 'shifts left', 'K increases'], 'Pure solids and liquids do not appear in K, so adding more does not change Q.')
    B.add('g13_lechat', n, 'Le Châtelier\'s principle', lechat, 60)['rush'] = True

    CQ = [('At equilibrium', 'the forward and reverse rates are equal', ['all reactions have stopped', 'reactant and product concentrations are equal', 'K = 1'], 'Dynamic equilibrium: both directions continue at equal rates.'),
          ('A reaction with K = 2 × 10<sup>12</sup>', 'lies far to the right: mostly products at equilibrium', ['is very fast', 'lies far to the left', 'has equal amounts of reactants and products'], 'K says where equilibrium lies, not how fast it is reached.'),
          ('Which change alters the value of K?', 'changing the temperature', ['adding a reactant', 'compressing the mixture', 'adding a catalyst'], 'K is a function of temperature only.'),
          ('In the Haber process, why is a moderately high temperature used even though the reaction is exothermic?', 'to make the reaction fast enough, with a catalyst, accepting a smaller K', ['because K increases with temperature', 'to shift the equilibrium right', 'to remove ammonia'], 'A trade-off between rate and yield.'),
          ('Why are pure solids and liquids left out of K?', 'their concentrations (activities) are constant', ['they do not react', 'they are always in excess', 'they have no mass'], 'Their effective concentration does not change as the reaction proceeds.'),
          ('The same equilibrium mixture of N<sub>2</sub>O<sub>4</sub> and NO<sub>2</sub> forms whether one starts from pure N<sub>2</sub>O<sub>4</sub> or pure NO<sub>2</sub> (same total N and O, same T). This shows that', 'equilibrium can be approached from either direction', ['the reaction goes to completion', 'K depends on the starting amounts', 'NO<sub>2</sub> does not react'], 'Equilibrium is a state, independent of the path.'),
          ('If Q = 0 for a reaction mixture, it contains', 'no products yet, so it must proceed to the right', ['no reactants, so it must proceed to the left', 'an equilibrium mixture', 'only solids'], 'Q = 0 when a product concentration in the numerator is zero.'),
          ('Removing NH<sub>3</sub> as it forms in the Haber process', 'keeps Q below K so more NH<sub>3</sub> keeps forming', ['raises K', 'lowers the activation energy', 'shifts the equilibrium left'], 'Removing a product shifts the equilibrium to the right.'),
          ('The small-x approximation is justified when', 'x turns out to be less than about 5% of the initial concentration', ['K is larger than 1', 'the reaction is exothermic', 'the temperature is 25 °C'], 'Check x against the initial concentration after solving.'),
          ('For a reaction with K<sub>c</sub> = 1.0, at equilibrium', 'the mass-action ratio equals 1, so both reactants and products are significant', ['the reaction is complete', 'no reaction occurs', 'the rate constants are both 1'], 'K near 1 means neither side dominates.')]
    def concept(r):
        s_, a, w, e = r.choice(CQ); return mc(s_, a, w, e)
    B.add('g13_concept', n, 'Equilibrium: concepts', concept, 10)

RANK = []
def _r():
    r = random.Random(131)
    for _ in range(8):
        ex_ = sorted(r.sample(range(-12, 13, 2), 4), reverse=True)
        RANK.append(rank('misc', 'Order these reactions from most to least product-favored at equilibrium (same form, same starting amounts).', ['K = 1 × 10<sup>%s</sup>' % str(e).replace('-', '−') for e in ex_], 'The larger K, the further the equilibrium lies toward products.', r))
_r()
