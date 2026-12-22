from common import *
from chem import AW, NAME, mm, parse
import math, random
from fractions import Fraction

CH = dict(n=2, short='The Mole', title='The Mole and Chemical Formulas', color='#a78bfa')

NA = 6.022e23
COMPOUNDS = ['H2O', 'CO2', 'NaCl', 'C6H12O6', 'CaCO3', 'NH3', 'H2SO4', 'C2H5OH', 'Ca(OH)2', 'Al2(SO4)3', 'Mg3(PO4)2', 'KMnO4', 'Fe2O3', 'C8H18', 'NaHCO3',
             'CH4', 'C3H8', 'HNO3', 'Na2CO3', 'K2Cr2O7', 'CuSO4', 'Ba(NO3)2', 'NH4Cl', '(NH4)2SO4', 'C12H22O11', 'SO2', 'P4O10', 'CH3COOH', 'AgNO3', 'Pb(NO3)2', 'C6H6', 'N2O5', 'Ca3(PO4)2', 'MgCl2', 'KClO3']
def hill(f):
    c = parse(f)
    keys = (['C', 'H'] if 'C' in c else []) + sorted(k for k in c if not ('C' in c and k in ('C', 'H')))
    return ''.join(k + (str(c[k]) if c[k] > 1 else '') for k in keys)
# empirical / molecular formula sets: (empirical, molecular, name)
EMP = [('CH2O', 'C6H12O6', 'glucose'), ('CH', 'C6H6', 'benzene'), ('C2H5', 'C4H10', 'butane'), ('CH2', 'C6H12', 'cyclohexane'), ('C4H5N2O', 'C8H10N4O2', 'caffeine'),
       ('C3H4O3', 'C6H8O6', 'ascorbic acid'), ('C9H8O4', 'C9H8O4', 'aspirin'), ('HO', 'H2O2', 'hydrogen peroxide'), ('NO2', 'N2O4', 'dinitrogen tetroxide'), ('P2O5', 'P4O10', 'tetraphosphorus decoxide'),
       ('CH2O', 'C2H4O2', 'acetic acid'), ('C5H4', 'C10H8', 'naphthalene'), ('C2H6O', 'C2H6O', 'ethanol'), ('CH3O', 'C2H6O2', 'ethylene glycol'), ('C3H8O', 'C3H8O', 'propanol'), ('CH4N', 'C2H8N2', 'ethylenediamine'), ('C2H3Cl', 'C2H3Cl', 'vinyl chloride'), ('CHCl', 'C2H2Cl2', 'dichloroethene')]

def fig_map():
    s = txt(20, 24, 'Moles are the hub: every conversion goes through them', 'ti', 'start')
    box = lambda x, y, t, c='#38bdf8', w=124: rect(x - w / 2, y - 22, w, 44, 'rgba(56,189,248,.08)', c, ' rx="10"') + txt(x, y + 5, t)
    s += box(85, 90, 'mass (g)') + box(320, 90, 'moles (mol)', '#fbbf24') + box(555, 90, 'particles')
    s += arrow(149, 82, 256, 82, 'b2', '#a78bfa', 7) + arrow(256, 98, 149, 98, 'b2', '#a78bfa', 7)
    s += txt(202, 72, '÷ molar mass', 'sm') + txt(202, 118, '× molar mass', 'sm')
    s += arrow(384, 82, 491, 82, 'b2', '#34d399', 7) + arrow(491, 98, 384, 98, 'b2', '#34d399', 7)
    s += txt(437, 72, '× 6.022 × 10²³', 'sm') + txt(437, 118, '÷ 6.022 × 10²³', 'sm')
    s += box(320, 190, 'moles of one atom', '#fb7185', 160) + arrow(320, 114, 320, 166, 'b2', '#fb7185', 7) + txt(330, 145, '× subscript', 'sm', 'start')
    s += box(100, 190, 'volume of solution', '#38bdf8', 160) + txt(100, 228, 'mol = M × V (Chapter 4)', 'sm') + box(540, 190, 'volume of gas', '#38bdf8', 150) + txt(540, 228, 'mol = PV/RT (Chapter 5)', 'sm')
    s += ln(160, 168, 262, 114, 'b2', ' style="stroke-dasharray:3 4"') + ln(480, 168, 378, 114, 'b2', ' style="stroke-dasharray:3 4"')
    return svg(640, 242, 'Mole road map', s)

def fig_pct():
    s = txt(20, 24, 'Mass composition of glucose, C₆H₁₂O₆ (180.16 g/mol)', 'ti', 'start')
    parts = [('C', 6 * 12.011, '#38bdf8'), ('H', 12 * 1.008, '#fbbf24'), ('O', 6 * 15.999, '#fb7185')]
    x = 40; tot = sum(p[1] for p in parts)
    for e, m, c in parts:
        w = 560 * m / tot
        s += '<rect x="%.1f" y="50" width="%.1f" height="44" style="fill:%s;opacity:.8"/>' % (x, w, c)
        s += txt(x + w / 2, 77, '%s %.1f%%' % (e, 100 * m / tot)) + txt(x + w / 2, 115, '%.2f g' % m, 'sm')
        x += w
    s += txt(320, 145, 'Atoms: H is the most numerous (12 of 24), but carbon and oxygen carry almost all of the mass.', 'sm')
    return svg(640, 160, 'Percent composition of glucose', s)

def fig_comb():
    s = txt(20, 24, 'Combustion analysis', 'ti', 'start')
    s += rect(40, 70, 150, 50, 'rgba(251,113,133,.10)', '#fb7185', ' rx="8"') + txt(115, 100, 'sample + O₂, heated')
    s += rect(250, 70, 140, 50, 'rgba(56,189,248,.10)', '#38bdf8', ' rx="8"') + txt(320, 92, 'H₂O absorber') + txt(320, 110, '(mass gain)', 'sm')
    s += rect(450, 70, 140, 50, 'rgba(52,211,153,.10)', '#34d399', ' rx="8"') + txt(520, 92, 'CO₂ absorber') + txt(520, 110, '(mass gain)', 'sm')
    s += arrow(190, 95, 248, 95, 'b2', None, 7) + arrow(390, 95, 448, 95, 'b2', None, 7) + arrow(590, 95, 625, 95, 'b2', None, 7)
    s += txt(320, 150, 'all C ends up in CO₂: g C = g CO₂ × 12.011/44.009', 'sm') + txt(320, 168, 'all H ends up in H₂O: g H = g H₂O × 2(1.008)/18.015', 'sm')
    s += txt(320, 186, 'O (if present) = sample mass − g C − g H', 'sm')
    return svg(640, 200, 'Combustion analysis train', s)

def lesson():
    L = md('''
Atoms are far too small to count one by one, so chemists count them by weighing, the way a bank counts coins by weighing a bag. The unit that makes this work is the **mole**. This chapter shows how the mole links the mass you can measure on a balance to the number of particles that actually react, and how to use that link to find what a compound is made of: percent composition, empirical formulas and molecular formulas.

## 1. The mole and Avogadro's number
One **mole** is 6.022 × 10^{23} particles (**Avogadro's number**, N_{A}). The number was chosen so that one mole of carbon-12 atoms has a mass of exactly 12 g. The payoff is that an atom's mass in atomic mass units equals the mass of one mole of those atoms in grams. One iron atom is 55.85 u; one mole of iron atoms is 55.85 g.

A mole is a count, like a dozen. You can have a mole of atoms, molecules, ions, formula units or electrons, and you must always say which. One mole of O_{2} molecules contains two moles of O atoms.

## 2. Molar mass
The **molar mass** M of a substance is the mass of one mole of it, in g/mol. Add the atomic masses of every atom in the formula: for Ca(NO_{3})_{2}, M = 40.08 + 2(14.01) + 6(16.00) = 164.09 g/mol. The subscript after a parenthesis multiplies everything inside it. For a hydrate, add the water: CuSO_{4}·5H_{2}O is 159.61 + 5(18.02) = 249.69 g/mol.

Molar mass is a conversion factor between grams and moles. Avogadro's number is a conversion factor between moles and particles. Together they connect anything you can weigh to anything you can count.
''')
    L += fig(fig_map(), '**Figure 1.** The mole road map. Mass, particle count, solution volume and gas volume all convert to moles, and moles are what balanced equations relate (Chapter 3).')
    L += md('''
## 3. Conversions in practice
Set up each problem as a chain of factors (Chapter 0) and let the units guide you.

- grams → moles: divide by molar mass.
- moles → molecules: multiply by N_{A}.
- molecules → atoms of one element: multiply by that element's subscript.

The mass of one molecule is M/N_{A}: one water molecule weighs 18.02/6.022 × 10^{23} = 2.99 × 10^{−23} g.

## 4. Percent composition
The **mass percent** of an element in a compound is

<p class="mono" style="text-align:center">% element = (subscript × atomic mass of element) / molar mass × 100%</p>

The percentages always add to 100%, which makes a good check. Percent composition is what an elemental analysis laboratory reports, and it is the starting point for finding a formula.
''')
    L += fig(fig_pct(), '**Figure 2.** Percent by mass is not percent by atoms. Half of glucose\'s atoms are hydrogen, but hydrogen is only 6.7% of its mass.')
    L += md('''
## 5. Empirical formulas
The **empirical formula** gives the simplest whole-number ratio of atoms; the **molecular formula** gives the actual number in one molecule. Glucose, C_{6}H_{12}O_{6}, has the empirical formula CH_{2}O, which it shares with formaldehyde (CH_{2}O) and acetic acid (C_{2}H_{4}O_{2}). Ionic compounds are always written with empirical formulas.

To find an empirical formula from mass data:
1) Assume a 100 g sample, so each percent becomes grams.
2) Convert grams of each element to moles.
3) Divide every mole amount by the smallest one.
4) If the ratios are not whole numbers, multiply all of them by the smallest integer that makes them whole: x.5 → ×2, x.33 or x.67 → ×3, x.25 or x.75 → ×4.

Do not round 1.5 to 2, or 1.33 to 1. Experimental data gives ratios within about 0.05 of a whole number or a simple fraction; anything farther is a sign you need to multiply.

## 6. Molecular formulas
The molecular formula is a whole-number multiple n of the empirical formula. If you know the molar mass (from mass spectrometry, a gas density in Chapter 5, or a freezing-point depression in Chapter 11):

<p class="mono" style="text-align:center">n = molar mass / empirical formula mass</p>

## 7. Combustion analysis
For compounds of C, H and O, burning a weighed sample in excess oxygen turns all the carbon into CO_{2} and all the hydrogen into H_{2}O, which are trapped and weighed.
''')
    L += fig(fig_comb(), '**Figure 3.** The masses of CO_{2} and H_{2}O give the masses of C and H in the sample; oxygen is found by difference, because the O in the products came partly from the O_{2} supply.')
    L += md('''
## 8. Hydrates
Heating a hydrate drives off its water. Weighing before and after gives the mass of water and of the anhydrous salt; converting both to moles gives x in salt·xH_{2}O.
''')
    L += ex('Grams to atoms', 'How many oxygen atoms are in 25.0 g of calcium nitrate, Ca(NO_{3})_{2}?',
            '25.0 g ÷ 164.09 g/mol = 0.1524 mol Ca(NO_{3})_{2}. Each formula unit has 6 O, so 0.9141 mol O. × 6.022 × 10^{23} = **5.50 × 10^{23} O atoms**.')
    L += ex('Percent composition', 'What is the mass percent of nitrogen in ammonium sulfate, (NH_{4})_{2}SO_{4}?',
            'M = 2(14.007) + 8(1.008) + 32.06 + 4(15.999) = 132.13 g/mol. %N = 2(14.007)/132.13 × 100 = **21.20%**. (That is why it is sold as a fertilizer.)')
    L += ex('Empirical formula with a fraction', 'A compound is 40.92% C, 4.58% H and 54.50% O. Find its empirical formula.',
            'Per 100 g: C 40.92/12.011 = 3.407 mol; H 4.58/1.008 = 4.544 mol; O 54.50/15.999 = 3.406 mol. Divide by 3.406: C 1.000, H 1.334, O 1.000. 1.334 is 4/3, so multiply by 3: **C_{3}H_{4}O_{3}**. With a molar mass of 176.1 g/mol, n = 176.1/88.06 = 2, giving C_{6}H_{8}O_{6} (vitamin C).')
    L += ex('Combustion analysis', 'Burning 0.2000 g of a compound of C, H and O gives 0.3824 g CO_{2} and 0.2346 g H_{2}O. Find the empirical formula.',
            'C: 0.3824 × 12.011/44.009 = 0.10437 g = 8.690 × 10^{−3} mol. H: 0.2346 × 2.016/18.015 = 0.02625 g = 2.605 × 10^{−2} mol. O: 0.2000 − 0.10437 − 0.02625 = 0.06938 g = 4.337 × 10^{−3} mol. Ratio C : H : O = 2.00 : 6.01 : 1, so **C_{2}H_{6}O** (ethanol or dimethyl ether).')
    L += ex('A hydrate', 'Heating 2.500 g of MgSO_{4}·xH_{2}O leaves 1.221 g of MgSO_{4}. Find x.',
            'Water lost: 1.279 g = 0.07100 mol. MgSO_{4}: 1.221/120.37 = 0.01014 mol. x = 0.07100/0.01014 = 7.00, so **MgSO_{4}·7H_{2}O** (Epsom salt).')
    L += md('''
## 9. Common mistakes
- Forgetting that a subscript outside parentheses multiplies everything inside: Ca(NO_{3})_{2} has 6 O, not 3.
- Mixing up moles of a compound and moles of an atom in it. Multiply by the subscript.
- Rounding 1.33 to 1 or 1.5 to 2 when finding an empirical formula.
- Finding O by combustion analysis from the mass of CO_{2} or H_{2}O. Oxygen comes by difference.
- Using the empirical formula mass where the molar mass is needed (or the reverse).
- Writing N_{A} as 6.022 × 10^{−23}. A mole is a huge number; one atom has a tiny mass.

## 10. Check yourself
- Which contains more atoms: 1.0 g of H_{2} or 1.0 g of He? By what factor?
- What is the mass of one molecule of sucrose, C_{12}H_{22}O_{11}?
- A compound is 85.6% C and 14.4% H with a molar mass near 56 g/mol. What is it?
- How many grams of sulfur are in 10.0 g of Al_{2}(SO_{4})_{3}?

## Summary
- 1 mol = 6.022 × 10^{23} particles; the molar mass in g/mol equals the formula mass in u.
- grams ÷ M = moles; moles × N_{A} = particles; moles of compound × subscript = moles of that atom.
- Mass percent = (n × atomic mass)/M × 100%.
- Empirical formula: grams → moles → divide by smallest → clear fractions. Molecular formula: multiply by n = M/(empirical mass).
- Combustion analysis: C from CO_{2}, H from H_{2}O, O by difference. Hydrates: moles of water per mole of salt.
''')
    return L

CARDS = [
    ('Avogadro\'s number', '6.022 × 10<sup>23</sup> per mole'),
    ('Molar mass', 'Mass of one mole of a substance in g/mol; numerically equal to the formula mass in u'),
    ('Empirical formula', 'Simplest whole-number ratio of atoms'),
    ('Molecular formula from empirical', 'n = molar mass / empirical formula mass; multiply every subscript by n'),
    ('Clearing fractions in empirical formulas', '.5 → ×2, .33/.67 → ×3, .25/.75 → ×4'),
    ('Combustion analysis: where O comes from', 'By difference: sample mass − mass C − mass H'),
    ('Mass of C from CO<sub>2</sub>', 'g CO<sub>2</sub> × 12.011/44.009'),
    ('Mass of H from H<sub>2</sub>O', 'g H<sub>2</sub>O × 2.016/18.015'),
    ('Mass of one molecule', 'M / N<sub>A</sub>'),
    ('Percent composition', '(subscript × atomic mass)/molar mass × 100%'),
]

def ratio_formula(moles, els):
    mn = min(moles); rr = [m / mn for m in moles]
    for k in (1, 2, 3, 4, 5, 6):
        if all(abs(x * k - round(x * k)) < 0.08 for x in rr): return [round(x * k) for x in rr], k, rr
    return None, None, rr

def bank(B, n):
    def molar(r):
        f = r.choice(COMPOUNDS); v = mm(f)
        wr = [v + AW['O'], v - AW['H'] * 2, sum(AW[k] for k in parse(f)), v * 2]
        c = parse(f); e = ' + '.join('%d(%.3f)' % (c[k], AW[k]) if c[k] > 1 else '%.3f' % AW[k] for k in c)
        return mc('What is the molar mass of %s?' % cf(f), '%.2f g/mol' % v, ['%.2f g/mol' % w for w in wr], e + ' = %.2f g/mol.' % v)
    B.add('g2_molar', n, 'Molar mass', molar, 34)['rush'] = True

    def conv(r):
        f = r.choice(COMPOUNDS); M = mm(f); c = parse(f)
        k = r.choice(['gmol', 'molg', 'gpart', 'partg', 'atoms', 'onemol'])
        g = round(r.uniform(1, 200), 2 if r.random() < .5 else 1)
        if k == 'gmol':
            v = g / M; return fill('How many moles are in %s g of %s?' % (g, cf(f)), [repr(v)], '%s g ÷ %.2f g/mol = %s mol.' % (g, M, sig(v, 3)), tol=0.01)
        if k == 'molg':
            m = round(r.uniform(.05, 5), 3); v = m * M; return fill('What is the mass in grams of %s mol of %s?' % (m, cf(f)), [repr(v)], '%s mol × %.2f g/mol = %s g.' % (m, M, sig(v, 3)), tol=0.01)
        if k == 'gpart':
            v = g / M * NA; return fill('How many formula units (or molecules) are in %s g of %s? (Write e.g. 3.2e22.)' % (g, cf(f)), [repr(v)], '%s g ÷ %.2f g/mol × 6.022 × 10<sup>23</sup> = %s.' % (g, M, sig(v, 3)), tol=0.01)
        if k == 'partg':
            p = round(r.uniform(1, 9.9), 2) * 10 ** r.randint(19, 24); v = p / NA * M
            return fill('What is the mass in grams of %s molecules (or formula units) of %s?' % (sig(p, 3), cf(f)), [repr(v)], '%s ÷ 6.022 × 10<sup>23</sup> × %.2f g/mol = %s g.' % (sig(p, 3), M, sig(v, 3)), tol=0.01)
        if k == 'atoms':
            el = r.choice(list(c)); v = g / M * c[el] * NA
            return fill('How many %s atoms are in %s g of %s? (Write e.g. 3.2e22.)' % (NAME[el], g, cf(f)), [repr(v)], '%s g ÷ %.2f g/mol = %s mol; × %d %s per formula × 6.022 × 10<sup>23</sup> = %s atoms.' % (g, M, sig(g / M, 4), c[el], el, sig(v, 3)), tol=0.01)
        v = M / NA
        return fill('What is the mass in grams of one molecule (or formula unit) of %s? (Write e.g. 2.99e-23.)' % cf(f), [repr(v)], '%.2f g/mol ÷ 6.022 × 10<sup>23</sup>/mol = %s g.' % (M, sig(v, 3)), tol=0.01)
    B.add('g2_conv', n, 'Grams, moles and particles', conv, 60)['rush'] = True

    def pct(r):
        f = r.choice(COMPOUNDS); M = mm(f); c = parse(f); el = r.choice(list(c)); v = c[el] * AW[el] / M * 100
        if r.random() < .55:
            return fill('What is the mass percent of %s in %s?' % (NAME[el], cf(f)), [repr(v)], '%d × %.3f / %.2f × 100 = %.2f%%.' % (c[el], AW[el], M, v), tol=0.005)
        g = round(r.uniform(5, 150), 1)
        return fill('How many grams of %s are in %s g of %s?' % (NAME[el], g, cf(f)), [repr(g * v / 100)], 'Mass fraction of %s = %d(%.3f)/%.2f = %.4f; %s g × %.4f = %s g.' % (el, c[el], AW[el], M, v / 100, g, v / 100, sig(g * v / 100, 3)), tol=0.01)
    B.add('g2_pct', n, 'Percent composition', pct, 50)['rush'] = True

    def emp(r):
        e, mol, nm = r.choice(EMP); c = parse(e); M = mm(e)
        els = list(c)
        pcs = [c[k] * AW[k] / M * 100 for k in els]
        st = ', '.join('%.2f%% %s' % (p, k) for p, k in zip(pcs, els))
        moles = [p / AW[k] for p, k in zip(pcs, els)]
        mn = min(moles); rr = ['%s %.3f' % (k, m / mn) for k, m in zip(els, moles)]
        wr = [hill(v) for v in [mol] + [e + 'O' if 'O' not in e else e.replace('O', '', 1) or 'CH']] if mol != e else []
        from chem import variants
        wr = [w for w in wr if w != e] + variants(e, r)
        return mc('A compound is %s by mass. What is its empirical formula?' % st, cf(e), [cf(w) for w in wr],
                  'Per 100 g: ' + ', '.join('%s %.3f mol' % (k, m) for k, m in zip(els, moles)) + '. Divide by the smallest: ' + ', '.join(rr) + '. Whole-number ratio: %s.' % cf(e))
    B.add('g2_emp', n, 'Empirical formula from percent composition', emp, 36)

    def molf(r):
        e, mol, nm = r.choice(EMP); Me = mm(e); M = mm(mol); k = round(M / Me)
        cands = [mol] + list({hill(''.join(x + str(parse(e)[x] * j) for x in parse(e))) for j in (1, 2, 3, 4, 6) if j != k})
        return mc('A compound has the empirical formula %s and a molar mass of %.1f g/mol. What is its molecular formula?' % (cf(e), M), cf(mol), [cf(x) for x in cands[1:]],
                  'Empirical formula mass = %.2f g/mol. n = %.1f/%.2f = %d, so multiply every subscript by %d: %s.' % (Me, M, Me, k, k, cf(mol)))
    B.add('g2_molf', n, 'Molecular formula from molar mass', molf, 30)['rush'] = True

    def comb(r):
        e, mol, nm = r.choice([x for x in EMP if set(parse(x[0])) <= {'C', 'H', 'O'} and 'C' in parse(x[0])])
        c = parse(mol); Mm = mm(mol); g = round(r.uniform(.1, .6), 4); nmol = g / Mm
        gco2 = nmol * c['C'] * mm('CO2'); gh2o = nmol * c['H'] / 2 * mm('H2O')
        mC = gco2 * 12.011 / 44.009; mH = gh2o * 2.016 / 18.015; mO = g - mC - mH
        mols = [mC / 12.011, mH / 1.008] + ([mO / 15.999] if 'O' in c else [])
        from chem import variants
        st = 'Combustion of %.4f g of a compound containing %s gives %.4f g CO<sub>2</sub> and %.4f g H<sub>2</sub>O. What is the empirical formula?' % (g, 'C, H and O' if 'O' in c else 'only C and H', gco2, gh2o)
        mn = min(mols)
        return mc(st, cf(e), [cf(w) for w in variants(e, r)],
                  'C: %.4f × 12.011/44.009 = %.4f g (%.3e mol). H: %.4f × 2.016/18.015 = %.4f g (%.3e mol). ' % (gco2, mC, mC / 12.011, gh2o, mH, mH / 1.008) +
                  ('O by difference: %.4f g (%.3e mol). ' % (mO, mO / 15.999) if 'O' in c else '') + 'Ratio: ' + ' : '.join('%.2f' % (m / mn) for m in mols) + ' → %s.' % cf(e))
    B.add('g2_comb', n, 'Combustion analysis', comb, 36, lv=2)

    HY = [('CuSO4', 5), ('MgSO4', 7), ('CaCl2', 2), ('Na2CO3', 10), ('CoCl2', 6), ('BaCl2', 2), ('FeSO4', 7), ('Na2SO4', 10), ('ZnSO4', 7), ('NiCl2', 6)]
    def hyd(r):
        s_, x = r.choice(HY); g = round(r.uniform(1.5, 6), 3); Ms = mm(s_); Mh = Ms + x * mm('H2O')
        an = g * Ms / Mh
        return fill('Heating %.3f g of %s·xH<sub>2</sub>O drives off all the water and leaves %.3f g of %s. What is x?' % (g, cf(s_), an, cf(s_)), [str(x)],
                    'Water: %.3f − %.3f = %.3f g = %.4f mol. Salt: %.3f/%.2f = %.4f mol. x = %.4f/%.4f = %d.' % (g, an, g - an, (g - an) / 18.015, an, Ms, an / Ms, (g - an) / 18.015, an / Ms, x), tol=0.03)
    B.add('g2_hydrate', n, 'Formula of a hydrate', hyd, 30, lv=2)

    def compare(r):
        k = r.choice(['mol', 'atoms', 'mass'])
        fs = r.sample(['H2', 'He', 'CH4', 'H2O', 'O2', 'N2', 'CO2', 'NH3', 'Ne', 'C2H6', 'Ar', 'SO2'], 4)
        if k == 'mol':
            g = r.choice([1.0, 10.0, 5.0]); vals = [(f, g / mm(f)) for f in fs]
            best = max(vals, key=lambda x: x[1])
            return mc('Which %.1f g sample contains the most moles?' % g, cf(best[0]), [cf(f) for f, _ in vals if f != best[0]], 'Same mass, so the smallest molar mass gives the most moles: ' + ', '.join('%s %.1f' % (cf(f), mm(f)) for f in fs) + ' g/mol.')
        if k == 'atoms':
            g = 10.0; vals = [(f, g / mm(f) * sum(parse(f).values())) for f in fs]
            best = max(vals, key=lambda x: x[1])
            if sorted(v for _, v in vals)[-2] > best[1] * .97: return None
            return mc('Which 10.0 g sample contains the most atoms in total?', cf(best[0]), [cf(f) for f, _ in vals if f != best[0]], 'Moles of atoms = (10.0/M) × atoms per formula: ' + ', '.join('%s %.2f' % (cf(f), v) for f, v in vals) + ' mol.')
        vals = [(f, mm(f)) for f in fs]; best = max(vals, key=lambda x: x[1])
        return mc('Which 1.00 mol sample has the greatest mass?', cf(best[0]), [cf(f) for f, _ in vals if f != best[0]], 'One mole has a mass equal to the molar mass: ' + ', '.join('%s %.1f g' % (cf(f), m) for f, m in vals) + '.')
    B.add('g2_compare', n, 'Comparing amounts', compare, 40)

    def emp2(r):
        # metal oxide from mass data
        M_, O_ = r.choice([('Fe', [(2, 3), (1, 1), (3, 4)]), ('Cu', [(1, 1), (2, 1)]), ('Mn', [(1, 2), (2, 3), (1, 1)]), ('Cr', [(2, 3), (1, 1)]), ('Sn', [(1, 2), (1, 1)]), ('Pb', [(1, 1), (1, 2), (3, 4)])])
        a, b = r.choice(O_); gm = round(r.uniform(1, 5), 3); go = gm / AW[M_] / a * b * AW['O']
        f = '%s%s%s%s' % (M_, a if a > 1 else '', 'O', b if b > 1 else '')
        wr = ['%s%s%s%s' % (M_, x if x > 1 else '', 'O', y if y > 1 else '') for x, y in [(1, 1), (1, 2), (2, 3), (2, 1), (3, 4), (2, 5)] if (x, y) != (a, b)]
        return mc('%.3f g of %s combines with oxygen to form %.3f g of an oxide. What is its empirical formula?' % (gm, NAME[M_], gm + go), cf(f), [cf(w) for w in wr[:4]],
                  'O = %.3f − %.3f = %.3f g = %.4f mol; %s = %.3f/%.2f = %.4f mol. Ratio %s : O = %.3f, giving %s.' % (gm + go, gm, go, go / 16, M_, gm, AW[M_], gm / AW[M_], M_, (gm / AW[M_]) / (go / 16), cf(f)))
    B.add('g2_oxide', n, 'Empirical formula from mass data', emp2, 30, lv=2)

DRILLS = {'molar': []}
def _d():
    for f in COMPOUNDS + ['CuSO4.5H2O', 'MgSO4.7H2O', 'Na2CO3.10H2O', 'C9H8O4', 'C8H10N4O2', 'K4Fe(CN)6', 'Cu(NH3)4SO4', 'C3H5(NO3)3', 'Ca(H2PO4)2', 'NaCH3COO']:
        DRILLS['molar'].append(drill('Molar mass of %s' % cf(f), ['%.3f' % mm(f)], '%s: %.2f g/mol.' % (cf(f), mm(f))))
_d()

RANK = []
def _r():
    r = random.Random(21)
    for _ in range(12):
        fs = r.sample(['H2', 'He', 'CH4', 'H2O', 'O2', 'N2', 'CO2', 'NH3', 'Ne', 'C2H6', 'Ar', 'SO2', 'Cl2', 'C3H8'], 4)
        if len({round(mm(f), 1) for f in fs}) < 4: continue
        o = sorted(fs, key=lambda f: -1 / mm(f))
        o = sorted(fs, key=lambda f: mm(f))
        RANK.append(rank('misc', 'Order 10.0 g samples from the most moles to the fewest.', [cf(f) for f in o], 'Same mass: moles = 10.0/M, so the lightest molar mass gives the most moles. ' + ', '.join('%s %.1f' % (cf(f), mm(f)) for f in o) + ' g/mol.', r))
_r()
