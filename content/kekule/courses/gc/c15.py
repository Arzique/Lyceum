from common import *
from chem import mm
import math, random

CH = dict(n=15, short='Aqueous Equilibria', title='Buffers, Titrations and Solubility', color='#c084fc')

def p(x): return -math.log10(x)
# weak acid: name, HA, A-, sodium salt name, Ka
BUF = [('acetic acid', 'CH3COOH', 'CH3COO^-', 'sodium acetate', 1.8e-5), ('formic acid', 'HCOOH', 'HCOO^-', 'sodium formate', 1.8e-4), ('hydrofluoric acid', 'HF', 'F^-', 'sodium fluoride', 6.8e-4),
       ('nitrous acid', 'HNO2', 'NO2^-', 'sodium nitrite', 4.5e-4), ('hypochlorous acid', 'HOCl', 'OCl^-', 'sodium hypochlorite', 3.0e-8), ('benzoic acid', 'C6H5COOH', 'C6H5COO^-', 'sodium benzoate', 6.3e-5),
       ('dihydrogen phosphate', 'H2PO4^-', 'HPO4^2-', 'sodium hydrogen phosphate', 6.2e-8), ('ammonium ion', 'NH4^+', 'NH3', 'ammonia', 5.6e-10), ('hydrocyanic acid', 'HCN', 'CN^-', 'sodium cyanide', 4.9e-10)]
# salt, cation, m, anion, n, Ksp
KSP = [('AgCl', 'Ag^+', 1, 'Cl^-', 1, 1.8e-10), ('AgBr', 'Ag^+', 1, 'Br^-', 1, 5.0e-13), ('AgI', 'Ag^+', 1, 'I^-', 1, 8.3e-17), ('BaSO4', 'Ba^2+', 1, 'SO4^2-', 1, 1.1e-10),
       ('CaCO3', 'Ca^2+', 1, 'CO3^2-', 1, 4.5e-9), ('PbSO4', 'Pb^2+', 1, 'SO4^2-', 1, 1.6e-8), ('Ag2CrO4', 'Ag^+', 2, 'CrO4^2-', 1, 1.1e-12), ('Ag2CO3', 'Ag^+', 2, 'CO3^2-', 1, 8.5e-12),
       ('CaF2', 'Ca^2+', 1, 'F^-', 2, 3.9e-11), ('PbCl2', 'Pb^2+', 1, 'Cl^-', 2, 1.7e-5), ('PbI2', 'Pb^2+', 1, 'I^-', 2, 9.8e-9), ('Mg(OH)2', 'Mg^2+', 1, 'OH^-', 2, 5.6e-12),
       ('Ca(OH)2', 'Ca^2+', 1, 'OH^-', 2, 5.0e-6), ('Cu(OH)2', 'Cu^2+', 1, 'OH^-', 2, 2.2e-20), ('BaF2', 'Ba^2+', 1, 'F^-', 2, 1.0e-6), ('Fe(OH)3', 'Fe^3+', 1, 'OH^-', 3, 2.8e-39),
       ('Al(OH)3', 'Al^3+', 1, 'OH^-', 3, 1.3e-33), ('Ca3(PO4)2', 'Ca^2+', 3, 'PO4^3-', 2, 2.0e-29)]
INDIC = [('methyl orange', 3.1, 4.4, 'red to yellow'), ('methyl red', 4.4, 6.2, 'red to yellow'), ('bromothymol blue', 6.0, 7.6, 'yellow to blue'), ('phenolphthalein', 8.2, 10.0, 'colorless to pink'), ('thymolphthalein', 9.4, 10.6, 'colorless to blue')]

def molsol(m, n, K): return (K / (m ** m * n ** n)) ** (1 / (m + n))
def kexp(c, m, a, n):
    return 'K<sub>sp</sub> = [%s]%s[%s]%s' % (cf(c), '<sup>%d</sup>' % m if m > 1 else '', cf(a), '<sup>%d</sup>' % n if n > 1 else '')

def ph_wa_sb(Ca, Va, Cb, Vb, Ka):
    """pH during titration of weak acid (Ca, Va mL) with strong base (Cb, Vb mL)"""
    na, nb = Ca * Va, Cb * Vb; V = Va + Vb
    if nb == 0:
        x = (-Ka + math.sqrt(Ka * Ka + 4 * Ka * Ca)) / 2; return p(x)
    if nb < na - 1e-12: return p(Ka) + math.log10(nb / (na - nb))
    if abs(nb - na) < 1e-12:
        Kb = 1e-14 / Ka; C = na / V; return 14 - p(math.sqrt(Kb * C))
    return 14 - p((nb - na) / V)
def ph_sa_sb(Ca, Va, Cb, Vb):
    na, nb = Ca * Va, Cb * Vb; V = Va + Vb
    if abs(na - nb) < 1e-12: return 7.0
    return p((na - nb) / V) if na > nb else 14 - p((nb - na) / V)

def fig_titr():
    pl = Plot(70, 40, 460, 180, (0, 50), (0, 14))
    pl.axes('volume of 0.100 M NaOH added (mL)', 'pH', xt=(0, 10, 20, 25, 30, 40, 50), yt=(0, 2, 4, 6, 8, 10, 12, 14))
    pl.curve(lambda v: ph_sa_sb(0.1, 25, 0.1, v) if abs(v - 25) > 0.02 else None, 0, 50, '#38bdf8', 600)
    pl.curve(lambda v: ph_wa_sb(0.1, 25, 0.1, v, 1.8e-5) if abs(v - 25) > 0.02 else None, 0, 50, '#fbbf24', 600)
    pl.dot(25, 7.0, '#38bdf8'); pl.dot(25, ph_wa_sb(0.1, 25, 0.1, 25, 1.8e-5), '#fbbf24'); pl.dot(12.5, 4.74, '#fb7185')
    s = txt(20, 24, 'Titrating 25.0 mL of 0.100 M acid with 0.100 M NaOH', 'ti', 'start') + pl.s
    s += txt(pl.X(14), pl.Y(0.4), 'HCl (strong)', 'sm', 'start') + txt(pl.X(1), pl.Y(5.5), 'CH₃COOH (weak)', 'sm', 'start')
    s += txt(pl.X(14), pl.Y(10.2), 'half-equivalence (dot):', 'sm') + txt(pl.X(14), pl.Y(10.2) + 14, 'pH = pK_{a} = 4.74', 'sm')
    s += txt(pl.X(26), pl.Y(8.72), 'equivalence: pH 8.72 (weak acid)', 'sm', 'start') + txt(pl.X(26), pl.Y(7.0) + 4, 'equivalence: pH 7.00 (strong acid)', 'sm', 'start')
    s += txt(pl.X(17), pl.Y(6.4), 'buffer region', 'sm')
    return svg(620, 270, 'Titration curves for a strong and a weak acid', s)

def fig_buffer():
    s = txt(20, 22, 'How a buffer absorbs added acid or base', 'ti', 'start')
    def pair(x, ha, a, lab):
        out = rect(x, 140 - ha, 50, ha, '#38bdf8', 'none') + rect(x + 60, 140 - a, 50, a, '#fbbf24', 'none') + txt(x + 25, 156, 'HA', 'sm') + txt(x + 85, 156, 'A⁻', 'sm') + txt(x + 55, 178, lab, 'sm')
        return out + ln(x - 5, 140, x + 115, 140, 'ax')
    s += pair(250, 60, 60, 'buffer: [HA] = [A⁻], pH = pK_{a}')
    s += pair(30, 76, 44, 'after adding H₃O⁺')
    s += pair(470, 44, 76, 'after adding OH⁻')
    s += arrow(240, 100, 160, 100, 'b2', '#fb7185', 7) + arrow(380, 100, 460, 100, 'b2', '#a78bfa', 7)
    s += txt(85, 198, 'A⁻ + H₃O⁺ → HA + H₂O', 'sm') + txt(525, 198, 'HA + OH⁻ → A⁻ + H₂O', 'sm')
    s += txt(320, 226, 'the ratio [A⁻]/[HA] changes only a little, so the pH changes only a little', 'sm')
    return svg(640, 238, 'Buffer action', s)

def fig_indic():
    s = txt(20, 22, 'Indicator color-change ranges', 'ti', 'start')
    x0, w = 150, 460
    X = lambda ph: x0 + ph / 14 * w
    for i in range(15): s += ln(X(i), 40, X(i), 44 + 5 * 34, 'b2', ' style="opacity:.12"') + txt(X(i), 40 + 5 * 34 + 18, str(i), 'sm')
    cols = {'methyl orange': ('#f87171', '#facc15'), 'methyl red': ('#f87171', '#facc15'), 'bromothymol blue': ('#facc15', '#60a5fa'), 'phenolphthalein': ('#94a3b8', '#f472b6'), 'thymolphthalein': ('#94a3b8', '#60a5fa')}
    for i, (nm, a, b, c) in enumerate(INDIC):
        y = 48 + i * 34; c1, c2 = cols[nm]
        s += txt(x0 - 10, y + 15, nm, 'sm', 'end')
        s += rect(X(0), y + 4, X(a) - X(0), 16, c1, 'none', ' style="opacity:.35"') + rect(X(a), y + 4, X(b) - X(a), 16, 'url(#g%d)' % i, 'none') + rect(X(b), y + 4, X(14) - X(b), 16, c2, 'none', ' style="opacity:.35"')
        s += '<defs><linearGradient id="g%d"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient></defs>' % (i, c1, c2)
    s += txt(x0 + w / 2, 40 + 5 * 34 + 36, 'pH', 'sm')
    return svg(640, 260, 'Indicator ranges', s)

def fig_ksp():
    s = txt(20, 24, 'The common-ion effect: AgCl dissolves less in NaCl solution', 'ti', 'start')
    K = 1.8e-10; base = 200
    s += ln(60, base, 600, base, 'ax')
    for i, c in enumerate([0, 0.001, 0.01, 0.1]):
        sv_ = (-c + math.sqrt(c * c + 4 * K)) / 2; h = (math.log10(sv_) + 10) * 28; x = 90 + i * 130
        s += rect(x, base - h, 70, h, '#38bdf8', 'none') + txt(x + 35, base - h - 8, '%.1f × 10^{−%d} M' % (sv_ / 10 ** math.floor(math.log10(sv_)), -math.floor(math.log10(sv_))), 'sm') + txt(x + 35, base + 18, 'pure water' if c == 0 else '%g M NaCl' % c, 'sm')
    s += txt(330, 236, 'molar solubility of AgCl (bar heights on a log scale: each step down is a factor of 10)', 'sm')
    return svg(640, 248, 'Solubility of AgCl in water and in NaCl solutions', s)

def lesson():
    L = md('''
This chapter applies equilibrium to three practical problems: keeping pH steady (**buffers**), measuring an unknown acid or base (**titrations**), and predicting how much of a "insoluble" salt dissolves or whether a precipitate forms (**solubility equilibria**, K<sub>sp</sub>). All of them are ordinary equilibrium calculations, often made easier by spotting which species are present in large amounts.

## 1. The common-ion effect
Adding an ion that is already part of an equilibrium shifts that equilibrium back (Le Châtelier). Acetate added to acetic acid suppresses its ionization, so a mixture of 0.10 M CH_{3}COOH and 0.10 M CH_{3}COONa has pH 4.74, not 2.87.

## 2. Buffers
A **buffer** holds pH nearly constant when small amounts of acid or base are added. It contains a weak acid and its conjugate base (CH_{3}COOH/CH_{3}COO^{−}) or a weak base and its conjugate acid (NH_{3}/NH_{4}^{+}), both in substantial amounts. Added H_{3}O^{+} is consumed by the base; added OH^{−} by the acid.
''')
    L += fig(fig_buffer(), '**Figure 1.** Strong acid or base is converted into the buffer\'s own weak acid or base.')
    L += md('''
The pH of a buffer follows from K_{a}, rearranged into the **Henderson–Hasselbalch equation**:

<p class="mono" style="text-align:center">pH = pK<sub>a</sub> + log([A<sup>−</sup>]/[HA])</p>

Because both species are in the same volume, you may use mole amounts in the ratio. When [A^{−}] = [HA], pH = pK_{a}. A buffer works best within about ±1 pH unit of pK_{a}, so choose an acid whose pK_{a} is near the target pH. **Buffer capacity** grows with the concentrations of the components: 1.0 M/1.0 M acetate buffer resists far more added acid than 0.010 M/0.010 M.

**Adding strong acid or base to a buffer.** Do the stoichiometry first (the strong reagent reacts completely), then use Henderson–Hasselbalch with the new mole amounts.

Blood is buffered mainly by H_{2}CO_{3}/HCO_{3}^{−} near pH 7.4.

## 3. Acid–base titrations
In a titration a solution of known concentration (the titrant) is added until the **equivalence point**, where moles of acid and base are stoichiometrically equal. An **indicator** signals the **end point** by changing color.

**Strong acid + strong base.** Before equivalence, pH comes from the leftover strong acid; at equivalence the solution holds only a neutral salt, pH 7.00; after, from excess OH^{−}.

**Weak acid + strong base.** Four regions:
- Start: a weak acid alone (√(K_{a}C)).
- Before equivalence: a buffer of HA and A^{−}. At **half-equivalence**, [HA] = [A^{−}], so **pH = pK_{a}**; this is the easiest way to measure pK_{a}.
- Equivalence: only A^{−}, a weak base, so the pH is **above 7**.
- After equivalence: the excess OH^{−} controls pH.

A weak base titrated with strong acid mirrors this: the equivalence point is below 7.
''')
    L += fig(fig_titr(), '**Figure 2.** The weak-acid curve starts higher, rises through a flat buffer region and has a smaller jump, centered above pH 7.')
    L += md('''
Choose an indicator whose color change falls in the steep part of the curve, ideally including the equivalence pH: phenolphthalein for a weak acid titrated with NaOH, methyl red or methyl orange for a weak base titrated with HCl; for strong–strong titrations almost any indicator between 4 and 10 works because the jump is so large.
''')
    L += fig(fig_indic(), '**Figure 3.** An indicator is itself a weak acid whose acid and base forms differ in color; it changes over about two pH units around its own pK_{a}.')
    L += md('''
## 4. Solubility equilibria and K<sub>sp</sub>
A sparingly soluble salt in contact with its saturated solution sets up an equilibrium, for example CaF_{2}(s) ⇌ Ca^{2+}(aq) + 2 F^{−}(aq), with the **solubility product**

<p class="mono" style="text-align:center">K<sub>sp</sub> = [Ca<sup>2+</sup>][F<sup>−</sup>]<sup>2</sup></p>

The **molar solubility** s is how many moles dissolve per liter. For CaF_{2}, [Ca^{2+}] = s and [F^{−}] = 2s, so K_{sp} = s(2s)^{2} = 4s^{3}. In general for M_{m}X_{n}, K_{sp} = m^{m}n^{n}s^{m+n}. Compare solubilities directly with K_{sp} only for salts with the same ion ratio; otherwise calculate s.

**Common-ion effect on solubility.** A salt is much less soluble in a solution that already contains one of its ions.
''')
    L += fig(fig_ksp(), '**Figure 4.** In 0.10 M Cl^{−}, s = K_{sp}/[Cl^{−}] = 1.8 × 10^{−9} M, about 7000 times less than in pure water.')
    L += md('''
**Will a precipitate form?** Calculate the ion product Q (same form as K_{sp}) for the mixed solution, after accounting for dilution. If Q > K_{sp}, a precipitate forms until Q = K_{sp}; if Q < K_{sp}, no precipitate. **Selective precipitation** separates ions by adding a reagent that precipitates one but not the other (Cl^{−} removes Ag^{+} but leaves Cu^{2+}).

**pH and solubility.** Salts with basic anions (OH^{−}, CO_{3}^{2−}, F^{−}, PO_{4}^{3−}, S^{2−}) dissolve better in acid, because H_{3}O^{+} removes the anion. That is why acid rain dissolves marble (CaCO_{3}) and why tooth enamel erodes in acidic conditions. **Complex-ion formation** also raises solubility: AgCl dissolves in aqueous NH_{3} as Ag(NH_{3})_{2}^{+} forms (formation constant K_{f} = 1.7 × 10^{7}).
''')
    ex_reset()
    L += ex('Buffer pH', 'What is the pH of a solution containing 0.25 mol NH_{3} and 0.40 mol NH_{4}Cl in 1.0 L? (K_{b} of NH_{3} = 1.8 × 10^{−5})',
            'pK_{a}(NH_{4}^{+}) = 14.00 − 4.74 = 9.26. pH = 9.26 + log(0.25/0.40) = 9.26 − 0.20 = **9.05**.')
    L += ex('Adding base to a buffer', '1.00 L of buffer has 0.100 mol CH_{3}COOH and 0.100 mol CH_{3}COO^{−} (pH 4.74). What is the pH after adding 0.010 mol NaOH?',
            'OH^{−} converts acid to base: 0.090 mol HA, 0.110 mol A^{−}. pH = 4.74 + log(0.110/0.090) = **4.83**. The same NaOH in pure water would give pH 12.00.')
    L += ex('Weak-acid titration, equivalence point', '25.0 mL of 0.100 M CH_{3}COOH is titrated with 0.100 M NaOH. Find the pH at equivalence.',
            '25.0 mL NaOH needed; 2.50 mmol CH_{3}COO^{−} in 50.0 mL = 0.0500 M. K_{b} = 5.6 × 10^{−10}; [OH^{−}] = √(5.6 × 10^{−10} × 0.0500) = 5.3 × 10^{−6} M; pOH 5.28; pH = **8.72**.')
    L += ex('Molar solubility from K<sub>sp</sub>', 'K_{sp} of PbI_{2} is 9.8 × 10^{−9}. Find its molar solubility and the solubility in g/L.',
            '4s^{3} = 9.8 × 10^{−9}; s = 1.35 × 10^{−3} M. × 461.0 g/mol = **0.62 g/L**.')
    L += ex('Will it precipitate?', 'Equal volumes of 2.0 × 10^{−4} M AgNO_{3} and 2.0 × 10^{−4} M NaCl are mixed. Does AgCl precipitate?',
            'After mixing each is 1.0 × 10^{−4} M. Q = (1.0 × 10^{−4})^{2} = 1.0 × 10^{−8} > 1.8 × 10^{−10}, so **yes**, AgCl precipitates.')
    L += md('''
## 5. Common mistakes
- Forgetting to do the neutralization stoichiometry before using Henderson–Hasselbalch.
- Calling the equivalence point of a weak-acid titration pH 7.
- Using initial concentrations without the dilution that happens when solutions are mixed or titrant is added.
- Writing K_{sp} = s^{2} for every salt: CaF_{2} is 4s^{3}, Ag_{2}CrO_{4} is 4s^{3}, Fe(OH)_{3} is 27s^{4}.
- Ranking solubility by K_{sp} for salts with different formulas.
- Including the solid in K_{sp}.

## 6. Check yourself
- Which pair makes a buffer: HCl/NaCl, HF/NaF or NaOH/NaCl?
- What is the pH at the half-equivalence point when 0.10 M HNO_{2} (pK_{a} 3.35) is titrated with NaOH?
- Which indicator suits the titration of NH_{3} with HCl?
- Write K_{sp} for Ca_{3}(PO_{4})_{2}.
- Is Mg(OH)_{2} more soluble in water or in dilute HCl? Why?

## Summary
- Buffers: weak acid + conjugate base; pH = pK_{a} + log([A^{−}]/[HA]); best within ±1 of pK_{a}.
- Titrations: strong–strong equivalence at 7; weak acid–strong base equivalence > 7; half-equivalence pH = pK_{a}.
- Choose an indicator that changes color in the steep jump.
- K_{sp} = [cation]^{m}[anion]^{n}; for M_{m}X_{n}, K_{sp} = m^{m}n^{n}s^{m+n}.
- Q > K_{sp}: precipitate forms. Common ions lower solubility; acid raises solubility of salts with basic anions.
''')
    return L

CARDS = [
    ('Henderson–Hasselbalch equation', 'pH = pK<sub>a</sub> + log([A<sup>−</sup>]/[HA])'),
    ('Buffer', 'Weak acid + its conjugate base (or weak base + conjugate acid) in similar amounts'),
    ('Effective buffer range', 'pK<sub>a</sub> ± 1'),
    ('Half-equivalence point (weak acid titrated)', 'pH = pK<sub>a</sub>'),
    ('Equivalence pH: weak acid + strong base', 'Above 7 (conjugate base present)'),
    ('Equivalence pH: weak base + strong acid', 'Below 7'),
    ('Indicator for weak acid + NaOH', 'Phenolphthalein (8.2–10.0)'),
    ('K<sub>sp</sub> of CaF<sub>2</sub> in terms of s', '4s<sup>3</sup>'),
    ('K<sub>sp</sub> of M<sub>m</sub>X<sub>n</sub> in terms of s', 'm<sup>m</sup>n<sup>n</sup>s<sup>m+n</sup>'),
    ('Q vs K<sub>sp</sub>', 'Q > K<sub>sp</sub>: precipitate forms; Q < K<sub>sp</sub>: unsaturated'),
    ('Common-ion effect', 'An ion already present suppresses ionization or dissolution'),
    ('Salts more soluble in acid', 'Those with basic anions: hydroxides, carbonates, fluorides, sulfides, phosphates'),
    ('Buffer capacity', 'Grows with the concentrations of the buffer components'),
]

def bank(B, n):
    def buf(r):
        nm, ha, a, sn, Ka = r.choice(BUF); pKa = p(Ka); kind = r.choice(['pH', 'pH', 'ratio', 'mass'])
        if kind == 'pH':
            ca, cb = round(r.uniform(0.05, 1.0), 2), round(r.uniform(0.05, 1.0), 2); v = pKa + math.log10(cb / ca)
            return fill('A buffer contains %s M %s and %s M %s (K<sub>a</sub> of %s = %s). What is its pH?' % (sigp(ca, 2), cf(ha), sigp(cb, 2), cf(a), cf(ha), sig(Ka, 2)), [repr(v)],
                        'pK<sub>a</sub> = %.2f; pH = %.2f + log(%s/%s) = %.2f.' % (pKa, pKa, sigp(cb, 2), sigp(ca, 2), v), tol=0.01 / v)
        if kind == 'ratio':
            target = round(pKa + r.uniform(-0.9, 0.9), 2); v = 10 ** (target - pKa)
            return fill('What ratio [%s]/[%s] gives a buffer of pH %.2f? (K<sub>a</sub> of %s = %s)' % (cf(a), cf(ha), target, cf(ha), sig(Ka, 2)), [repr(v)],
                        'log(ratio) = pH − pK<sub>a</sub> = %.2f − %.2f; ratio = %s.' % (target, pKa, sig(v, 3)), tol=0.03)
        if a in ('NH3',) or '^2-' in a: return None
        salt = 'Na' + a.replace('^-', ''); M = mm(salt.replace('CH3COO', 'C2H3O2').replace('HCOO', 'CHO2').replace('C6H5COO', 'C7H5O2'))
        ca = round(r.uniform(0.1, 0.5), 2); V = r.choice([0.250, 0.500, 1.00]); target = round(pKa + r.uniform(-0.5, 0.5), 2)
        nb = ca * V * 10 ** (target - pKa); g = nb * M
        return fill('How many grams of %s (%s, %.2f g/mol) must be added to %.0f mL of %s M %s to make a buffer of pH %.2f? (K<sub>a</sub> = %s; ignore volume change)' % (sn, cf(salt), M, V * 1000, sigp(ca, 2), cf(ha), target, sig(Ka, 2)), [repr(g)],
                    'Ratio n(A<sup>−</sup>)/n(HA) = 10<sup>%.2f − %.2f</sup> = %s; n(HA) = %s mol; n(A<sup>−</sup>) = %s mol; mass = %s g.' % (target, pKa, sig(10 ** (target - pKa), 3), sig(ca * V, 3), sig(nb, 3), sig(g, 3)), tol=0.02)
    B.add('g15_buffer', n, 'Buffer pH and Henderson–Hasselbalch', buf, 60)['rush'] = True

    def badd(r):
        nm, ha, a, sn, Ka = r.choice(BUF); pKa = p(Ka)
        na, nb = round(r.uniform(0.05, 0.5), 3), round(r.uniform(0.05, 0.5), 3); add = round(r.uniform(0.005, 0.8) * min(na, nb), 3)
        if r.random() < .5:
            v = pKa + math.log10((nb + add) / (na - add)); what = 'NaOH'
            e = 'OH<sup>−</sup> + %s → %s + H<sub>2</sub>O: HA %s − %s = %s mol, A<sup>−</sup> %s + %s = %s mol; pH = %.2f + log(%s/%s) = %.2f.' % (cf(ha), cf(a), sigp(na, 3), sigp(add, 3), sigp(na - add, 3), sigp(nb, 3), sigp(add, 3), sigp(nb + add, 3), pKa, sigp(nb + add, 3), sigp(na - add, 3), v)
        else:
            v = pKa + math.log10((nb - add) / (na + add)); what = 'HCl'
            e = 'H<sub>3</sub>O<sup>+</sup> + %s → %s + H<sub>2</sub>O: A<sup>−</sup> %s − %s = %s mol, HA %s + %s = %s mol; pH = %.2f + log(%s/%s) = %.2f.' % (cf(a), cf(ha), sigp(nb, 3), sigp(add, 3), sigp(nb - add, 3), sigp(na, 3), sigp(add, 3), sigp(na + add, 3), pKa, sigp(nb - add, 3), sigp(na + add, 3), v)
        return fill('A buffer contains %s mol %s and %s mol %s (K<sub>a</sub> of %s = %s). What is the pH after %s mol %s is added?' % (sigp(na, 3), cf(ha), sigp(nb, 3), cf(a), cf(ha), sig(Ka, 2), sigp(add, 3), what), [repr(v)], e, tol=0.012 / v)
    B.add('g15_badd', n, 'Adding acid or base to a buffer', badd, 50, lv=2)

    PAIRS = [('HF and NaF', True, 'weak acid + its conjugate base'), ('NH₃ and NH₄Cl', True, 'weak base + its conjugate acid'), ('CH₃COOH and CH₃COONa', True, 'weak acid + conjugate base'),
             ('NaH₂PO₄ and Na₂HPO₄', True, 'H<sub>2</sub>PO<sub>4</sub><sup>−</sup>/HPO<sub>4</sub><sup>2−</sup> is a conjugate pair'), ('H₂CO₃ and NaHCO₃', True, 'the blood buffer pair'),
             ('HCl and NaCl', False, 'HCl is a strong acid; Cl<sup>−</sup> has no basicity'), ('NaOH and NaCl', False, 'no weak acid–base pair'), ('HNO₃ and KNO₃', False, 'strong acid'),
             ('HCN and KCN', True, 'weak acid + conjugate base'), ('NH₄Cl and HCl', False, 'NH<sub>4</sub><sup>+</sup> is an acid; there is no base present'),
             ('0.20 mol CH₃COOH and 0.10 mol NaOH', True, 'half the acid is converted to acetate, leaving a buffer'), ('0.10 mol NH₃ and 0.05 mol HCl', True, 'half the NH<sub>3</sub> becomes NH<sub>4</sub><sup>+</sup>'),
             ('0.10 mol CH₃COOH and 0.10 mol NaOH', False, 'all the acid is neutralized; only acetate remains'), ('0.10 mol HF and 0.20 mol NaOH', False, 'excess strong base')]
    def ident(r):
        good = [x for x in PAIRS if x[1]]; bad = [x for x in PAIRS if not x[1]]
        g = r.choice(good); bs = r.sample(bad, 3)
        return mc('Which mixture (in 1 L of water) is a buffer?', g[0], [b[0] for b in bs], '%s: %s. ' % (g[0], g[2]) + ' '.join('%s: %s.' % (b[0], b[2]) for b in bs))
    B.add('g15_ident', n, 'Recognizing buffers', ident, 30)

    def titr(r):
        kind = r.choice(['vol', 'ss', 'half', 'before', 'eq', 'after'])
        Ca = round(r.uniform(0.05, 0.25), 3); Va = r.choice([20.0, 25.0, 30.0, 40.0, 50.0]); Cb = round(r.uniform(0.05, 0.25), 3); Veq = Ca * Va / Cb
        if kind == 'vol':
            ac = r.choice([('HCl', 1), ('HNO3', 1), ('H2SO4', 2), ('CH3COOH', 1), ('H3PO4', 3)]); base = r.choice([('NaOH', 1), ('KOH', 1), ('Ba(OH)2', 2)])
            v = Ca * Va * ac[1] / (Cb * base[1])
            return fill('What volume (mL) of %s M %s is needed to completely neutralize %.1f mL of %s M %s?' % (sigp(Cb, 3), cf(base[0]), Va, sigp(Ca, 3), cf(ac[0])), [repr(v)],
                        'mol H<sup>+</sup> = %d × %s × %.1f mL = %s mmol; mL base = %s/(%d × %s) = %s mL.' % (ac[1], sigp(Ca, 3), Va, sigp(Ca * Va * ac[1], 4), sigp(Ca * Va * ac[1], 4), base[1], sigp(Cb, 3), sig(v, 3)), tol=0.01)
        if kind == 'ss':
            Vb = round(Veq * r.choice([0.3, 0.5, 0.8, 0.9, 1.1, 1.3, 1.6]), 1); v = ph_sa_sb(Ca, Va, Cb, Vb)
            return fill('%.1f mL of %s M HCl is titrated with %s M NaOH. What is the pH after %.1f mL of NaOH has been added?' % (Va, sigp(Ca, 3), sigp(Cb, 3), Vb), [repr(v)],
                        'Equivalence at %s mL. mmol HCl = %s, mmol NaOH = %s; %s excess in %.1f mL → pH %.2f.' % (sig(Veq, 3), sigp(Ca * Va, 4), sigp(Cb * Vb, 4), 'H<sup>+</sup>' if Ca * Va > Cb * Vb else 'OH<sup>−</sup>', Va + Vb, v), tol=0.012 / max(v, 1))
        nm, ha, a, sn, Ka = r.choice([b for b in BUF if b[1] not in ('NH4^+', 'H2PO4^-')])
        if kind == 'half':
            return fill('%.1f mL of %s M %s is titrated with %s M NaOH. What is the pH at the half-equivalence point (K<sub>a</sub> = %s)?' % (Va, sigp(Ca, 3), cf(ha), sigp(Cb, 3), sig(Ka, 2)), [repr(p(Ka))], 'At half-equivalence [HA] = [A<sup>−</sup>], so pH = pK<sub>a</sub> = %.2f.' % p(Ka), tol=0.01 / p(Ka))
        if kind == 'before':
            Vb = round(Veq * r.choice([0.2, 0.25, 0.4, 0.6, 0.75, 0.8]), 1); v = ph_wa_sb(Ca, Va, Cb, Vb, Ka)
            return fill('%.1f mL of %s M %s (K<sub>a</sub> = %s) is titrated with %s M NaOH. What is the pH after %.1f mL of NaOH?' % (Va, sigp(Ca, 3), cf(ha), sig(Ka, 2), sigp(Cb, 3), Vb), [repr(v)],
                        'mmol HA = %s, mmol OH<sup>−</sup> = %s. Buffer: pH = %.2f + log(%s/%s) = %.2f.' % (sigp(Ca * Va, 4), sigp(Cb * Vb, 4), p(Ka), sigp(Cb * Vb, 4), sigp(Ca * Va - Cb * Vb, 4), v), tol=0.012 / v)
        if kind == 'eq':
            v = ph_wa_sb(Ca, Va, Cb, Veq, Ka); C = Ca * Va / (Va + Veq)
            return fill('%.1f mL of %s M %s (K<sub>a</sub> = %s) is titrated with %s M NaOH. What is the pH at the equivalence point?' % (Va, sigp(Ca, 3), cf(ha), sig(Ka, 2), sigp(Cb, 3)), [repr(v)],
                        'V<sub>eq</sub> = %s mL; [%s] = %s mmol/%s mL = %s M; K<sub>b</sub> = %s; [OH<sup>−</sup>] = √(K<sub>b</sub>C) = %s; pH = %.2f.' % (sig(Veq, 3), cf(a), sigp(Ca * Va, 4), sig(Va + Veq, 3), sig(C, 3), sig(1e-14 / Ka, 2), sig(math.sqrt(1e-14 / Ka * C), 3), v), tol=0.015 / v)
        Vb = round(Veq * r.choice([1.1, 1.2, 1.5, 2.0]), 1); v = ph_wa_sb(Ca, Va, Cb, Vb, Ka)
        return fill('%.1f mL of %s M %s is titrated with %s M NaOH. What is the pH after %.1f mL of NaOH (past equivalence)?' % (Va, sigp(Ca, 3), cf(ha), sigp(Cb, 3), Vb), [repr(v)],
                    'Excess OH<sup>−</sup> = %s − %s = %s mmol in %.1f mL; pH = %.2f.' % (sigp(Cb * Vb, 4), sigp(Ca * Va, 4), sigp(Cb * Vb - Ca * Va, 3), Va + Vb, v), tol=0.012 / v)
    B.add('g15_titr', n, 'Titration calculations', titr, 60, lv=2)

    TQ = [('At the equivalence point of a weak acid titrated with NaOH, the pH is', 'greater than 7', ['exactly 7', 'less than 7', 'equal to pK<sub>a</sub>'], 'Only the conjugate base remains, and it is basic.'),
          ('At the equivalence point of NH<sub>3</sub> titrated with HCl, the pH is', 'less than 7', ['exactly 7', 'greater than 7', 'equal to pK<sub>b</sub>'], 'NH<sub>4</sub><sup>+</sup> is acidic.'),
          ('At the half-equivalence point of a weak acid titration', 'pH = pK<sub>a</sub>', ['pH = 7', 'pH = pK<sub>b</sub>', 'pH = 14 − pK<sub>a</sub>'], '[HA] = [A<sup>−</sup>].'),
          ('The flattest part of a weak acid–strong base titration curve is', 'the buffer region before equivalence', ['the equivalence point', 'after equivalence', 'the very start'], 'HA and A<sup>−</sup> are both present there.'),
          ('Compared with HCl at the same concentration, a weak acid titration curve', 'starts at higher pH and has a smaller jump at equivalence', ['starts lower and has a bigger jump', 'needs more base to reach equivalence', 'has its equivalence point at pH 7'], 'Same moles of base, but the weak acid is only partly ionized.'),
          ('An indicator changes color most nearly at', 'pH = pK<sub>a</sub> of the indicator (± 1)', ['pH 7 always', 'the equivalence point always', 'pH = pK<sub>a</sub> of the analyte'], 'An indicator is itself a weak acid.')]
    def indic(r):
        if r.random() < .55:
            s_, a, w, e = r.choice(TQ); return mc(s_ + ':', a, w, e)
        kind = r.choice([('acetic acid titrated with NaOH', 'phenolphthalein', 8.7), ('ammonia titrated with HCl', 'methyl red', 5.3), ('formic acid titrated with KOH', 'phenolphthalein', 8.2),
                         ('pyridine titrated with HCl', 'methyl orange', 3.2), ('methylamine titrated with HNO<sub>3</sub>', 'methyl red', 5.9), ('hypochlorous acid titrated with NaOH', 'thymolphthalein', 10.3)])
        nm, ind, eqph = kind
        return mc('The equivalence point of %s is near pH %.1f. Which indicator is best?' % (nm, eqph), ind, [x[0] for x in INDIC if x[0] != ind][:3] if ind != 'methyl orange' else ['phenolphthalein', 'thymolphthalein', 'bromothymol blue'],
                  'Choose an indicator whose range (%s) includes the equivalence pH.' % '; '.join('%s %g–%g' % (x[0], x[1], x[2]) for x in INDIC))
    B.add('g15_indic', n, 'Titration curves and indicators', indic, 18)

    def ksp(r):
        salt, c, m, a, nn, K = r.choice(KSP); kind = r.choice(['expr', 'expr', 's', 's', 'K', 'gL'])
        s = molsol(m, nn, K)
        if kind == 'expr':
            right = kexp(c, m, a, nn); wr = [kexp(c, 1, a, 1), kexp(c, nn, a, m), 'K<sub>sp</sub> = [%s][%s]/[%s]' % (cf(c), cf(a), cf(salt)), 'K<sub>sp</sub> = %d[%s] × %d[%s]' % (m, cf(c), nn, cf(a))]
            return mc('Which is the K<sub>sp</sub> expression for %s?' % cf(salt), right, [w for w in wr if w != right], '%s(s) ⇌ %s%s + %s%s; the solid is omitted.' % (cf(salt), '%d ' % m if m > 1 else '', cf(c), '%d ' % nn if nn > 1 else '', cf(a)))
        if kind == 's':
            return fill('K<sub>sp</sub> of %s is %s. What is its molar solubility (M) in pure water?' % (cf(salt), sig(K, 2)), [repr(s)], 'K<sub>sp</sub> = %s s<sup>%d</sup>; s = %s M.' % ('' if m ** m * nn ** nn == 1 else str(m ** m * nn ** nn), m + nn, sig(s, 3)), tol=0.02)
        if kind == 'gL':
            M = mm(salt); return fill('K<sub>sp</sub> of %s is %s. What is its solubility in g/L? (molar mass %.1f g/mol)' % (cf(salt), sig(K, 2), M), [repr(s * M)], 's = %s M; × %.1f g/mol = %s g/L.' % (sig(s, 3), M, sig(s * M, 3)), tol=0.02)
        sr = float(sigp(s, 2)); Kc = m ** m * nn ** nn * sr ** (m + nn)
        return fill('The molar solubility of %s in water is %s M. Calculate K<sub>sp</sub>.' % (cf(salt), sig(sr, 2)), [repr(Kc)], '[%s] = %s, [%s] = %s; K<sub>sp</sub> = %s.' % (cf(c), sig(m * sr, 2), cf(a), sig(nn * sr, 2), sig(Kc, 2)), tol=0.02)
    B.add('g15_ksp', n, 'K<sub>sp</sub> and molar solubility', ksp, 60)['rush'] = True

    def common(r):
        salt, c, m, a, nn, K = r.choice([k for k in KSP if k[2] == 1]); kind = r.choice(['anion', 'cation'])
        C = round(r.uniform(0.01, 0.5), 3)
        if kind == 'anion':
            src = {'Cl^-': 'NaCl', 'Br^-': 'NaBr', 'I^-': 'NaI', 'SO4^2-': 'Na2SO4', 'CO3^2-': 'Na2CO3', 'F^-': 'NaF', 'OH^-': 'NaOH', 'CrO4^2-': 'K2CrO4', 'PO4^3-': 'Na3PO4'}[a]
            s = (K / C ** nn)
            return fill('What is the molar solubility (M) of %s (K<sub>sp</sub> = %s) in %s M %s?' % (cf(salt), sig(K, 2), sigp(C, 3), cf(src)), [repr(s)],
                        '[%s] ≈ %s M from %s (the salt adds very little). K<sub>sp</sub> = s(%s)<sup>%d</sup> → s = %s M.' % (cf(a), sigp(C, 3), cf(src), sigp(C, 3), nn, sig(s, 3)), tol=0.02)
        src = {'Ag^+': 'AgNO3', 'Ba^2+': 'Ba(NO3)2', 'Ca^2+': 'Ca(NO3)2', 'Pb^2+': 'Pb(NO3)2', 'Mg^2+': 'Mg(NO3)2', 'Cu^2+': 'Cu(NO3)2', 'Fe^3+': 'Fe(NO3)3', 'Al^3+': 'Al(NO3)3'}[c]
        s = (K / C) ** (1 / nn) / nn
        return fill('What is the molar solubility (M) of %s (K<sub>sp</sub> = %s) in %s M %s?' % (cf(salt), sig(K, 2), sigp(C, 3), cf(src)), [repr(s)],
                    '[%s] ≈ %s M. K<sub>sp</sub> = (%s)(%ds)<sup>%d</sup> → s = %s M.' % (cf(c), sigp(C, 3), sigp(C, 3), nn, nn, sig(s, 3)) if nn > 1 else '[%s] ≈ %s M; s = K<sub>sp</sub>/%s = %s M.' % (cf(c), sigp(C, 3), sigp(C, 3), sig(s, 3)), tol=0.02)
    B.add('g15_common', n, 'Common-ion effect on solubility', common, 50, lv=2)

    def precip(r):
        salt, c, m, a, nn, K = r.choice([k for k in KSP if k[0] not in ('Ca3(PO4)2',)])
        srcc = {'Ag^+': 'AgNO3', 'Ba^2+': 'Ba(NO3)2', 'Ca^2+': 'Ca(NO3)2', 'Pb^2+': 'Pb(NO3)2', 'Mg^2+': 'Mg(NO3)2', 'Cu^2+': 'Cu(NO3)2', 'Fe^3+': 'Fe(NO3)3', 'Al^3+': 'Al(NO3)3'}[c]
        srca = {'Cl^-': 'NaCl', 'Br^-': 'NaBr', 'I^-': 'NaI', 'SO4^2-': 'Na2SO4', 'CO3^2-': 'Na2CO3', 'F^-': 'NaF', 'OH^-': 'NaOH', 'CrO4^2-': 'K2CrO4'}[a]
        V1, V2 = r.choice([10.0, 25.0, 50.0, 100.0]), r.choice([10.0, 25.0, 50.0, 100.0])
        # pick concentrations so that log Q is within ±3 of log K
        for _ in range(30):
            c1 = round(r.uniform(1, 9.9), 1) * 10 ** r.randint(-6, -1); c2 = round(r.uniform(1, 9.9), 1) * 10 ** r.randint(-6, -1)
            cc, ca = c1 * V1 / (V1 + V2), c2 * V2 / (V1 + V2); Q = cc ** m * ca ** nn
            if 0.3 < abs(math.log10(Q / K)) < 3: break
        else: return None
        right = 'Yes: Q > K<sub>sp</sub>' if Q > K else 'No: Q < K<sub>sp</sub>'
        return mc('%.0f mL of %s M %s is mixed with %.0f mL of %s M %s. Does %s (K<sub>sp</sub> = %s) precipitate?' % (V1, sig(c1, 2), cf(srcc), V2, sig(c2, 2), cf(srca), cf(salt), sig(K, 2)), right,
                  ['No: Q < K<sub>sp</sub>' if Q > K else 'Yes: Q > K<sub>sp</sub>', 'Only if the solution is heated', 'It cannot be decided without the pH'],
                  'After mixing: [%s] = %s M, [%s] = %s M. Q = %s, %s K<sub>sp</sub>.' % (cf(c), sig(cc, 3), cf(a), sig(ca, 3), sig(Q, 2), 'greater than' if Q > K else 'less than'))
    B.add('g15_precip', n, 'Predicting precipitation', precip, 40)

    SQ = [('Which salt is more soluble in acidic solution than in pure water?', 'CaCO<sub>3</sub>', ['AgCl', 'BaSO<sub>4</sub>', 'PbI<sub>2</sub>'], 'Carbonate is basic: H<sub>3</sub>O<sup>+</sup> converts it to HCO<sub>3</sub><sup>−</sup>/CO<sub>2</sub>, pulling the equilibrium right.'),
          ('Adding aqueous NH<sub>3</sub> to solid AgCl makes it dissolve because', 'Ag<sup>+</sup> forms the complex ion Ag(NH<sub>3</sub>)<sub>2</sub><sup>+</sup>', ['NH<sub>3</sub> is acidic', 'Cl<sup>−</sup> is oxidized', 'K<sub>sp</sub> increases'], 'Complex formation removes free Ag<sup>+</sup>.'),
          ('Why can K<sub>sp</sub> values not always be compared directly to rank solubility?', 'Salts with different ion ratios have different K<sub>sp</sub>–s relationships', ['K<sub>sp</sub> depends on the amount of solid', 'K<sub>sp</sub> has no units', 'K<sub>sp</sub> changes with concentration'], 'AgCl: K = s<sup>2</sup>; Ag<sub>2</sub>CrO<sub>4</sub>: K = 4s<sup>3</sup>.'),
          ('To separate Ag<sup>+</sup> from Cu<sup>2+</sup> in solution, add', 'Cl<sup>−</sup>, which precipitates AgCl only', ['NO<sub>3</sub><sup>−</sup>', 'Na<sup>+</sup>', 'nothing: they cannot be separated'], 'Selective precipitation: CuCl<sub>2</sub> is soluble.'),
          ('Adding NaF to a saturated CaF<sub>2</sub> solution', 'precipitates more CaF<sub>2</sub>', ['dissolves more CaF<sub>2</sub>', 'raises K<sub>sp</sub>', 'has no effect'], 'Common-ion effect.'),
          ('Tooth enamel (hydroxyapatite, containing OH<sup>−</sup> and PO<sub>4</sub><sup>3−</sup>) dissolves faster when the mouth is acidic because', 'H<sub>3</sub>O<sup>+</sup> removes the basic anions, shifting the dissolution equilibrium right', ['acid raises K<sub>sp</sub>', 'acid adds a common ion', 'acid lowers the temperature'], 'Basic anions make a salt more soluble in acid.'),
          ('If Q equals K<sub>sp</sub> for a solution in contact with the solid, the solution is', 'saturated, at equilibrium', ['unsaturated', 'supersaturated', 'about to precipitate'], 'Q = K<sub>sp</sub> means equilibrium.'),
          ('Fe(OH)<sub>3</sub> has K<sub>sp</sub> = 2.8 × 10<sup>−39</sup>. Raising the pH of a solution containing Fe<sup>3+</sup>', 'precipitates Fe(OH)<sub>3</sub> because [OH<sup>−</sup>] rises', ['dissolves Fe(OH)<sub>3</sub>', 'changes K<sub>sp</sub>', 'has no effect'], 'Q = [Fe<sup>3+</sup>][OH<sup>−</sup>]<sup>3</sup> grows rapidly with pH.'),
          ('The molar solubility of AgCl in 0.10 M NaCl compared with pure water is', 'much smaller', ['the same', 'much larger', 'slightly larger'], 'Common-ion effect: s = K<sub>sp</sub>/[Cl<sup>−</sup>].')]
    def sconcept(r):
        s_, a, w, e = r.choice(SQ); return mc(s_, a, w, e)
    B.add('g15_concept', n, 'Solubility: concepts', sconcept, 10)

RANK = []
def _r():
    r = random.Random(151)
    pool = [k for k in KSP]
    tries = 0
    while len(RANK) < 12 and tries < 400:
        tries += 1
        four = r.sample(pool, 4); ss = [molsol(k[2], k[4], k[5]) for k in four]
        if min(abs(math.log10(a / b)) for i, a in enumerate(ss) for b in ss[i + 1:]) < 0.3: continue
        o = sorted(zip(four, ss), key=lambda x: -x[1])
        RANK.append(rank('misc', 'Order by molar solubility in water, most soluble first.', ['%s (K<sub>sp</sub> %s)' % (cf(k[0]), sig(k[5], 2)) for k, s in o],
                         'Calculate s for each: ' + ', '.join('%s %s M' % (cf(k[0]), sig(s, 2)) for k, s in o) + '. Different ion ratios mean K<sub>sp</sub> alone can mislead.', r))
_r()
