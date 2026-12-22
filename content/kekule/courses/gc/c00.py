from common import *
import math

CH = dict(n=0, short='Toolbox', title='Toolbox: Matter, Measurement and Problem Solving', color='#94a3b8')

def fig_targets():
    s = ''
    labs = [('accurate and precise', [(0, 0), (4, 3), (-3, 2), (2, -4), (-2, -2)], 4),
            ('precise, not accurate', [(30, -28), (34, -25), (27, -24), (32, -31), (29, -32)], 4),
            ('accurate on average, not precise', [(-30, 25), (32, -20), (-22, -34), (26, 30), (0, -6)], 4),
            ('neither', [(-36, 30), (-20, 40), (-40, 12), (-14, 22), (-30, 46)], 4)]
    for i, (t, pts, _) in enumerate(labs):
        cx = 85 + i * 160; cy = 90
        for r, op in [(60, .06), (42, .1), (24, .14), (8, .3)]:
            s += circ(cx, cy, r, 'rgba(56,189,248,%s)' % op, '#38bdf8', ' stroke-width="1"')
        for x, y in pts: s += '<circle cx="%.1f" cy="%.1f" r="4.2" style="fill:#fb7185"/>' % (cx + x, cy + y)
        s += txt(cx, 172, t, 'sm')
    return svg(640, 190, 'Accuracy and precision targets', s)

def fig_ruler():
    s = txt(20, 26, 'Reading a scale: every certain digit plus one estimated digit', 'ti', 'start')
    x0, x1 = 60, 580
    s += ln(x0, 90, x1, 90, 'b')
    for i in range(0, 41):
        x = x0 + (x1 - x0) * i / 40
        h = 22 if i % 10 == 0 else (14 if i % 5 == 0 else 8)
        s += ln(x, 90, x, 90 - h, 'b2')
        if i % 10 == 0: s += txt(x, 112, '%d cm' % (i // 10 + 2), 'sm')
    xv = x0 + (x1 - x0) * 23.6 / 40
    s += path('M%.1f 52 L%.1f 82' % (xv, xv), 'arrc') + '<polygon points="%.1f,88 %.1f,78 %.1f,78" class="arrh2"/>' % (xv, xv - 5, xv + 5)
    s += txt(xv + 8, 56, 'reading: 4.36 cm', '', 'start')
    s += txt(320, 145, '4.3 is certain (between the 4.3 and 4.4 marks); the 6 is the estimated digit.', 'sm')
    s += txt(320, 163, 'Three significant figures. Writing 4.360 would claim a precision the scale cannot give.', 'sm')
    return svg(640, 180, 'Reading a ruler to the estimated digit', s)

def fig_temp():
    s = txt(20, 26, 'Three temperature scales', 'ti', 'start')
    cols = [('Kelvin', lambda c: c + 273.15, '%.2f K'), ('Celsius', lambda c: c, '%g °C'), ('Fahrenheit', lambda c: c * 9 / 5 + 32, '%g °F')]
    pts = [(-273.15, 'absolute zero'), (0, 'water freezes'), (37, 'body temperature'), (100, 'water boils')]
    def Y(c): return 250 - (c + 273.15) / 373.15 * 190
    for i, (nm, f, fm) in enumerate(cols):
        x = 210 + i * 150
        s += rect(x - 8, 50, 16, 200, 'rgba(56,189,248,.08)', 'currentColor', ' rx="8"')
        s += txt(x, 44, nm, 'ti')
        for c, lab in pts:
            v = f(c); y = Y(c)
            s += ln(x - 12, y, x + 12, y, 'b2')
            vs = ('%.2f' % v).rstrip('0').rstrip('.') if abs(v - round(v)) > 1e-9 else '%d' % round(v)
            s += txt(x + 18, y + 4, vs.replace('-', '−'), 'sm', 'start')
    for c, lab in pts: s += txt(120, Y(c) + 4, lab, 'sm', 'end')
    s += txt(210, 278, 'K = °C + 273.15', 'sm') + txt(360, 278, '°C', 'sm') + txt(510, 278, '°F = 1.8(°C) + 32', 'sm')
    return svg(640, 292, 'Kelvin, Celsius and Fahrenheit scales', s)

def fig_classify():
    s = ''
    def box(x, y, w, t, col='#38bdf8'):
        return rect(x - w / 2, y - 16, w, 32, 'rgba(56,189,248,.08)', col, ' rx="8"') + txt(x, y + 5, t)
    s += box(320, 30, 110, 'Matter')
    s += box(170, 100, 160, 'Pure substance') + box(470, 100, 130, 'Mixture')
    s += box(95, 175, 110, 'Element') + box(245, 175, 120, 'Compound')
    s += box(400, 175, 140, 'Homogeneous') + box(545, 175, 130, 'Heterogeneous')
    for a, b in [((320, 46), (170, 84)), ((320, 46), (470, 84)), ((170, 116), (95, 159)), ((170, 116), (245, 159)), ((470, 116), (400, 159)), ((470, 116), (545, 159))]:
        s += ln(a[0], a[1], b[0], b[1], 'b2')
    s += txt(95, 210, 'Cu, O₂, S₈', 'sm') + txt(245, 210, 'H₂O, NaCl, CO₂', 'sm') + txt(400, 210, 'salt water, air, brass', 'sm') + txt(545, 210, 'sand in water, granite', 'sm')
    s += txt(170, 238, 'fixed composition; one formula', 'sm') + txt(470, 238, 'variable composition; separable by physical means', 'sm')
    return svg(640, 252, 'Classifying matter', s)

def lesson():
    L = md('''
Every later chapter turns a chemical idea into a number: a mass, a concentration, a pressure, an energy. This toolbox chapter sets up the habits those calculations rely on. You will classify matter, meet the SI units and prefixes, write numbers in scientific notation, decide how many digits a measurement deserves (significant figures), and convert units by multiplying by fractions equal to one (dimensional analysis). None of this is chemistry for its own sake, but almost every wrong answer on a general chemistry exam can be traced back to a unit, a prefix or a misplaced power of ten.

## 1. What chemistry studies: matter and its changes
**Matter** is anything that has mass and takes up space. It exists in three everyday **states**: a solid keeps its shape and volume, a liquid keeps its volume but takes the shape of its container, and a gas fills whatever container it is in. The differences come from how close the particles are and how freely they move, an idea Chapter 8 makes precise.

A **pure substance** has a fixed composition. An **element** cannot be broken into simpler substances by chemical means (copper, oxygen, sulfur); a **compound** is two or more elements chemically combined in a fixed ratio (water is always 11.2% hydrogen by mass). A **mixture** has variable composition. In a **homogeneous** mixture (a solution) the composition is the same throughout, like salt water or air; in a **heterogeneous** mixture you can see regions with different composition, like sand in water.
''')
    L += fig([fig_classify()], '**Figure 1.** Classifying matter. Pure substances have one formula; mixtures can be separated by physical means such as filtration, distillation or evaporation.')
    L += md('''
A **physical change** alters form but not identity: melting ice, dissolving sugar, boiling alcohol. A **chemical change** (a reaction) produces new substances: burning methane, rusting iron, baking bread. Signs of a chemical change include a gas forming from a liquid mix, a color change, a precipitate, or heat and light given off, but none of these alone proves it; boiling also gives a gas.

Properties split the same way. Physical properties (color, density, melting point) can be observed without changing the substance; chemical properties (flammability, reactivity with acid) describe how it changes into something else. A second split matters for calculations: **extensive** properties depend on the amount (mass, volume, heat content) while **intensive** properties do not (density, temperature, boiling point, concentration). Dividing two extensive properties gives an intensive one: mass/volume = density.

## 2. SI units and prefixes
Science uses the International System (SI). The base units you will meet are the meter (m), kilogram (kg), second (s), kelvin (K), mole (mol) and ampere (A). Everything else is derived: volume in m^{3} (chemists usually use liters, 1 L = 1 dm^{3} = 1000 cm^{3}, and 1 mL = 1 cm^{3}), energy in joules (1 J = 1 kg·m^{2}/s^{2}), pressure in pascals.
''')
    L += table(['Prefix', 'Symbol', 'Factor', 'Example'], [
        ['giga', 'G', '10^{9}', '1 GHz = 10^{9} Hz'], ['mega', 'M', '10^{6}', '1 MJ = 10^{6} J'], ['kilo', 'k', '10^{3}', '1 kg = 1000 g'],
        ['deci', 'd', '10^{−1}', '1 dL = 0.1 L'], ['centi', 'c', '10^{−2}', '1 cm = 0.01 m'], ['milli', 'm', '10^{−3}', '1 mL = 10^{−3} L'],
        ['micro', 'μ', '10^{−6}', '1 μm = 10^{−6} m'], ['nano', 'n', '10^{−9}', '1 nm = 10^{−9} m'], ['pico', 'p', '10^{−12}', '1 pm = 10^{−12} m']])
    L += md('''
Read a prefix as "times its factor": 350 nm means 350 × 10^{−9} m. That single habit makes most conversions automatic.

## 3. Scientific notation
A number in scientific notation is written as N × 10^{n} with 1 ≤ N < 10. Avogadro's number is 6.022 × 10^{23}; the mass of an electron is 9.109 × 10^{−31} kg. Moving the decimal point one place left raises the exponent by one. To multiply, multiply the coefficients and add the exponents; to divide, divide and subtract: (3.0 × 10^{4})(2.0 × 10^{−6}) = 6.0 × 10^{−2}. To add or subtract, first rewrite both numbers with the same exponent.

On a calculator, type the exponent with the EE or EXP key, not "× 10 ^". Typing 6.022 × 10 ^ 23 and then dividing by something often divides only the 10^{23} part.

## 4. Uncertainty, accuracy and precision
Every measurement has uncertainty. **Accuracy** is how close a measurement is to the true value; **precision** is how close repeated measurements are to each other. A balance that always reads 0.30 g too high is precise but not accurate: that is a **systematic error**, and it does not average away. Random scatter is **random error**; averaging more trials reduces its effect.
''')
    L += fig([fig_targets()], '**Figure 2.** Accuracy and precision as darts. Precision is the tightness of the cluster; accuracy is where the cluster (or its average) sits relative to the center.')
    L += md('''
## 5. Significant figures
A recorded measurement includes every digit known for certain plus one estimated digit. Those are its **significant figures**. A ruler with millimeter marks lets you read 4.36 cm: 4.3 is certain and the 6 is an estimate.
''')
    L += fig([fig_ruler()], '**Figure 3.** The last digit you record is the estimated one. The number of significant figures tells the reader how good the instrument was.')
    L += md('''
Counting rules:
1) All nonzero digits count: 2.85 has three.
2) Zeros between nonzero digits count: 1.007 has four.
3) Leading zeros never count; they only place the decimal point: 0.0042 has two.
4) Trailing zeros count if there is a decimal point: 2.50 has three, 300. has three, 3.00 × 10^{2} has three. In 300 with no decimal point the trailing zeros are ambiguous; write scientific notation to remove the doubt.
5) Exact numbers have unlimited significant figures: counted objects (12 eggs), defined conversions (1 in = 2.54 cm exactly, 1 kg = 1000 g) and coefficients in a balanced equation.

Calculation rules:
- **Multiplying or dividing**: the answer has as many significant figures as the factor with the fewest. 2.5 × 3.42 = 8.55, reported as 8.6.
- **Adding or subtracting**: the answer has as many decimal places as the number with the fewest decimal places. 12.11 + 18.0 + 1.013 = 31.123, reported as 31.1.
- **Logarithms**: the number of decimal places in a log equals the number of significant figures in the original number. pH = −log(2.5 × 10^{−4}) = 3.60 (two decimals for two sig figs).
- In a multistep problem keep extra digits throughout and round once at the end; rounding each step lets errors pile up.
- Round 5s simply: 2.45 to two figures is 2.5 (some lab courses round half to even; exams accept either if the rest is right).

## 6. Dimensional analysis
To convert units, multiply by a **conversion factor**, a fraction whose top and bottom are equal quantities, so it equals one. Choose the orientation that cancels the unit you have and leaves the unit you want:

<p class="mono" style="text-align:center">given quantity × (wanted unit / given unit) = wanted quantity</p>

Chains work the same way. For powers of units, raise the whole factor to the power: 1 m = 100 cm, so 1 m^{3} = (100 cm)^{3} = 10^{6} cm^{3}. This is the most common place to slip: a factor of 100 instead of 10^{6}.

Dimensional analysis also checks your setup. If the units do not cancel to what was asked, the setup is wrong, even if a calculator happily gives a number.

## 7. Density
Density is mass per unit volume, d = m/V, usually in g/mL (= g/cm^{3}) for liquids and solids and g/L for gases. Water is 1.00 g/mL near room temperature; ice is 0.917 g/mL, which is why it floats; mercury is 13.6 g/mL. Density is a conversion factor between mass and volume: a 25.0 mL sample of ethanol (0.789 g/mL) has a mass of 25.0 × 0.789 = 19.7 g. Volume by displacement: an irregular solid's volume equals the rise in liquid level when it is submerged.

## 8. Temperature
Temperature measures the average kinetic energy of particles. The **Kelvin** scale starts at absolute zero, where that motion is at its minimum, so it has no negative values. Gas laws, kinetics and thermodynamics all need Kelvin.
''')
    L += fig([fig_temp()], '**Figure 4.** The Kelvin and Celsius degrees are the same size; only the zero differs. The Fahrenheit degree is smaller (180 °F between freezing and boiling vs 100 °C).')
    L += md('''
K = °C + 273.15 and °F = 1.8(°C) + 32, so °C = (°F − 32)/1.8. A temperature change of 10 °C is a change of 10 K, but 18 °F.
''')
    L += ex('Significant figures in a calculation', 'A block measures 2.50 cm × 1.2 cm × 3.115 cm and has a mass of 12.62 g. What is its density?',
            'V = 2.50 × 1.2 × 3.115 = 9.345 cm^{3}; d = 12.62 / 9.345 = 1.3504 g/cm^{3}. The width has only two significant figures, so report **1.4 g/cm^{3}**. Keep the unrounded volume in the calculator for the division.')
    L += ex('Cubed units', 'Convert 2.5 m^{3} to liters.',
            '2.5 m^{3} × (100 cm / 1 m)^{3} × (1 mL / 1 cm^{3}) × (1 L / 1000 mL) = 2.5 × 10^{6} cm^{3} × 10^{−3} = **2.5 × 10^{3} L**. Remember: 1 m^{3} = 1000 L.')
    L += ex('A chain of factors', 'A car uses 7.5 L of fuel per 100 km. How many gallons per mile is that? (1 gal = 3.785 L, 1 mi = 1.609 km)',
            '(7.5 L / 100 km) × (1 gal / 3.785 L) × (1.609 km / 1 mi) = **0.032 gal/mi** (two significant figures from 7.5). Every unit except gal/mi cancels.')
    L += ex('Density as a conversion factor', 'What volume of mercury (13.6 g/mL) has a mass of 1.00 kg?',
            'V = m/d = 1000 g / 13.6 g/mL = **73.5 mL**. The 1000 g came from an exact definition, so three significant figures come from 1.00 kg and 13.6.')
    L += ex('Temperature', 'Liquid nitrogen boils at 77 K. What is that in °C and °F?',
            '°C = 77 − 273.15 = −196 °C (whole numbers, as 77 K has no decimal places). °F = 1.8(−196) + 32 = **−321 °F**.')
    L += md('''
## 9. Common mistakes
- Converting cm^{3} to m^{3} with a factor of 100 instead of 100^{3} = 10^{6}.
- Treating defined conversion factors (1 in = 2.54 cm) as limiting the significant figures. They are exact.
- Rounding at every step of a long calculation. Round once at the end.
- Counting leading zeros as significant (0.00250 has three, not six).
- Using °C in a gas-law or kinetics formula. Convert to kelvin.
- Typing "× 10 ^ n" on the calculator instead of the EE key, then dividing only part of the number.

## 10. Check yourself
- How many significant figures are in 0.04050? In 6.0 × 10^{3}? In 1500?
- Report 4.184 × 21.3 + 0.12 with the right number of figures. (Do the multiplication first, then the addition rule.)
- A cube of aluminum (2.70 g/cm^{3}) has a mass of 21.6 g. How long is each edge?
- How many cubic millimeters are in one liter?
- Is "dissolving sugar in tea" a physical or chemical change? Is tea a pure substance?

## Summary
- Matter: pure substances (elements, compounds) have fixed composition; mixtures (homogeneous, heterogeneous) do not.
- Physical changes keep the substance; chemical changes make new ones. Extensive properties depend on amount, intensive ones do not.
- Prefixes are powers of ten: k 10^{3}, c 10^{−2}, m 10^{−3}, μ 10^{−6}, n 10^{−9}, p 10^{−12}.
- Significant figures: certain digits plus one estimated digit. × and ÷: fewest figures. + and −: fewest decimal places. Exact numbers never limit.
- Dimensional analysis: multiply by factors equal to one; for squared or cubed units raise the factor to the same power.
- d = m/V. K = °C + 273.15. °F = 1.8 °C + 32.
''')
    return L

CARDS = [
    ('Accuracy vs precision', 'Accuracy: closeness to the true value. Precision: closeness of repeated measurements to each other.'),
    ('Significant figures: leading, captive, trailing zeros', 'Leading zeros never count; zeros between digits always count; trailing zeros count only with a decimal point.'),
    ('Sig-fig rule for × and ÷', 'Answer has the fewest significant figures of any factor.'),
    ('Sig-fig rule for + and −', 'Answer has the fewest decimal places of any term.'),
    ('Exact numbers', 'Counted items, defined conversions, equation coefficients: unlimited significant figures.'),
    ('1 m<sup>3</sup> in L and cm<sup>3</sup>', '1000 L = 10<sup>6</sup> cm<sup>3</sup>; 1 mL = 1 cm<sup>3</sup>'),
    ('Prefixes μ, n, p', '10<sup>−6</sup>, 10<sup>−9</sup>, 10<sup>−12</sup>'),
    ('Kelvin from Celsius', 'K = °C + 273.15'),
    ('Fahrenheit from Celsius', '°F = 1.8(°C) + 32'),
    ('Intensive property', 'Does not depend on amount: density, temperature, boiling point'),
    ('Homogeneous mixture', 'Uniform composition throughout (a solution): air, salt water, brass'),
    ('Systematic vs random error', 'Systematic: same direction every time, hurts accuracy. Random: scatter, hurts precision, averages out.'),
]

PFX = [('k', 3), ('', 0), ('c', -2), ('m', -3), ('μ', -6), ('n', -9), ('M', 6), ('G', 9), ('p', -12), ('d', -1)]
SUBST = [('copper wire', 'element'), ('sulfur powder', 'element'), ('helium in a balloon', 'element'), ('diamond', 'element'), ('mercury', 'element'),
         ('table salt (NaCl)', 'compound'), ('distilled water', 'compound'), ('carbon dioxide', 'compound'), ('sucrose (table sugar)', 'compound'), ('baking soda (NaHCO₃)', 'compound'),
         ('salt water', 'homogeneous mixture'), ('air', 'homogeneous mixture'), ('brass', 'homogeneous mixture'), ('vinegar', 'homogeneous mixture'), ('apple juice (filtered)', 'homogeneous mixture'),
         ('sand in water', 'heterogeneous mixture'), ('granite', 'heterogeneous mixture'), ('oil and vinegar dressing', 'heterogeneous mixture'), ('chocolate chip cookie', 'heterogeneous mixture'), ('muddy water', 'heterogeneous mixture')]
CHANGES = [('ice melting', 'physical'), ('water boiling', 'physical'), ('sugar dissolving in water', 'physical'), ('chopping wood', 'physical'), ('dry ice subliming', 'physical'), ('bending a copper wire', 'physical'), ('crushing a can', 'physical'), ('filtering sand from water', 'physical'),
           ('iron rusting', 'chemical'), ('wood burning', 'chemical'), ('milk souring', 'chemical'), ('baking soda fizzing in vinegar', 'chemical'), ('a match igniting', 'chemical'), ('food digesting', 'chemical'), ('silver tarnishing', 'chemical'), ('an egg cooking', 'chemical')]
PROPS = [('density', 'intensive'), ('temperature', 'intensive'), ('boiling point', 'intensive'), ('color', 'intensive'), ('concentration', 'intensive'), ('melting point', 'intensive'), ('pressure', 'intensive'),
         ('mass', 'extensive'), ('volume', 'extensive'), ('heat released', 'extensive'), ('number of moles', 'extensive'), ('length', 'extensive'), ('internal energy', 'extensive')]

def sf_count(s):
    t = s.replace('−', '-').lstrip('-')
    if '×' in t: t = t.split('×')[0].strip()
    has_dot = '.' in t
    d = t.replace('.', '')
    d = d.lstrip('0')
    if not has_dot: d = d.rstrip('0') or d
    return len(d)

def rand_measure(rnd):
    k = rnd.choice(['lead', 'trail', 'mid', 'plain', 'sci', 'int'])
    n = rnd.randint(1, 5)
    digits = [str(rnd.randint(1, 9))] + [str(rnd.choice([0, 0, rnd.randint(1, 9)])) for _ in range(n - 1)]
    if k == 'lead':
        z = rnd.randint(1, 3); s = '0.' + '0' * (z - 1) + ''.join(digits)
        if rnd.random() < .5: s += '0'
    elif k == 'trail':
        s = ''.join(digits) + '0' * rnd.randint(1, 2); p = rnd.randint(1, len(s) - 1); s = s[:p] + '.' + s[p:]
    elif k == 'mid':
        s = digits[0] + '0' * rnd.randint(1, 2) + ''.join(digits[1:]) + '.' + str(rnd.randint(0, 9))
    elif k == 'plain':
        s = ''.join(digits); p = rnd.randint(1, len(s)); s = s[:p] + ('.' + s[p:] if p < len(s) else '.')
    elif k == 'sci':
        s = digits[0] + ('.' + ''.join(digits[1:]) if n > 1 else '') + ' × 10^{%d}' % rnd.choice([-7, -4, -3, 3, 5, 8, 23])
    else:
        s = ''.join(digits)
        if s.endswith('0'): return None
    return s

def bank(B, n):
    def sfc(r):
        s = rand_measure(r)
        if not s: return None
        c = sf_count(s)
        e = 'Nonzero digits count, zeros between them count, leading zeros never count, and trailing zeros count only when there is a decimal point.'
        if s.startswith('0.'): e += ' Here the leading zeros just place the decimal point.'
        if '×' in s: e += ' In scientific notation every digit of the coefficient is significant.'
        return mcq(r, 'How many significant figures are in %s?' % s, str(c), [str(x) for x in r.sample([c - 2, c - 1, c + 1, c + 2, len(s.replace('.', '').replace('0.', ''))], 5) if x > 0 and x != c], e, sort='num')
    B.add('g0_sfcount', n, 'Counting significant figures', sfc, 40)['rush'] = True

    def sfcalc(r):
        k = r.choice(['mul', 'div', 'add', 'sub', 'mix'])
        def meas():
            d = r.randint(1, 3); v = round(r.uniform(1, 99), d); return v, ('%.' + str(d) + 'f') % v
        a, sa = meas(); b, sb = meas()
        if k in ('mul', 'div'):
            v = a * b if k == 'mul' else a / b
            na, nb = sf_count(sa), sf_count(sb); nn = min(na, nb)
            opts = num_choices(v, nn, [v], k=1) + [sig(v, nn + 1), sig(v, max(1, nn - 1)), sig(v, nn + 2)]
            stem = '%s %s %s = ? (reported with correct significant figures)' % (sa, '×' if k == 'mul' else '÷', sb)
            e = 'For × and ÷ keep the fewest significant figures: %s has %d, %s has %d, so the answer has %d. Unrounded: %.6g.' % (sa, na, sb, nb, nn, v)
        else:
            v = a + b if k in ('add', 'mix') else a - b
            if abs(v) < 1: return None
            da = len(sa.split('.')[1]); db = len(sb.split('.')[1]); dd = min(da, db)
            fmt = lambda x, d: (('%.' + str(d) + 'f') % x).replace('-', '−')
            right = fmt(v, dd); wr = [fmt(v, dd + 1), fmt(v, max(0, dd - 1)), fmt(v, max(da, db))]
            opts = [right] + wr
            stem = '%s %s %s = ? (reported with correct significant figures)' % (sa, '+' if v == a + b else '−', sb)
            e = 'For + and − keep the fewest decimal places: %s has %d, %s has %d, so the answer has %d. Unrounded: %.6g.' % (sa, da, sb, db, dd, v)
        if len(set(opts)) < 3: return None
        return mc(stem, opts[0], opts[1:], e)
    B.add('g0_sfcalc', n, 'Significant figures in calculations', sfcalc, 40)['rush'] = True

    def conv(r):
        (p1, e1), (p2, e2) = r.sample(PFX[:6], 2)
        u = r.choice(['g', 'm', 'L', 's', 'J', 'mol'])
        if u == 'g' and p1 == '' and p2 == '': return None
        x = round(r.uniform(1, 999), r.choice([0, 1, 2])) * 10 ** r.choice([0, 0, -2, 2])
        v = x * 10 ** (e1 - e2)
        return fill('Convert %s %s%s to %s%s.' % (sig(x, 3), p1, u, p2, u), [repr(v)],
                    '1 %s%s = 10^%d %s, so multiply by 10<sup>%d</sup> and divide by 10<sup>%d</sup>: %s %s%s = %s %s%s.' % (p1, u, e1, u, e1, e2, sig(x, 3), p1, u, sig(v, 3), p2, u),
                    tol=0.01, h='Write both prefixes as powers of ten and go through the base unit.')
    B.add('g0_prefix', n, 'Metric prefix conversions', conv, 40)['rush'] = True

    def conv3(r):
        k = r.choice(['m3L', 'cm3m3', 'mm3mL', 'cm2m2', 'kmh', 'gcm3kgm3', 'ft3L'])
        x = round(r.uniform(1.5, 95), 1)
        if k == 'm3L': v, st, ex_ = x * 1000, '%s m^{3} to liters' % x, '(100 cm/m)^{3} = 10^{6} cm^{3} and 1 L = 1000 cm^{3}, so 1 m^{3} = 1000 L.'
        elif k == 'cm3m3': v, st, ex_ = x * 1e-6, '%s cm^{3} to m^{3}' % x, '1 m^{3} = (100 cm)^{3} = 10^{6} cm^{3}; divide by 10^{6}.'
        elif k == 'mm3mL': v, st, ex_ = x / 1000, '%s mm^{3} to mL' % x, '1 cm = 10 mm, so 1 cm^{3} = 10^{3} mm^{3} = 1 mL.'
        elif k == 'cm2m2': v, st, ex_ = x * 1e-4, '%s cm^{2} to m^{2}' % x, '1 m^{2} = (100 cm)^{2} = 10^{4} cm^{2}.'
        elif k == 'kmh': v, st, ex_ = x / 3.6, '%s km/h to m/s' % x, '× (1000 m/km) × (1 h/3600 s) = ÷ 3.6.'
        elif k == 'gcm3kgm3': v, st, ex_ = x * 1000, '%s g/cm^{3} to kg/m^{3}' % x, '(1 kg/1000 g) × (10^{6} cm^{3}/m^{3}) = × 1000.'
        else: v, st, ex_ = x * 28.3168, '%s ft^{3} to liters (1 in = 2.54 cm exactly)' % x, '1 ft^{3} = (12 × 2.54 cm)^{3} = 28,317 cm^{3} = 28.317 L.'
        wr = [v * 100 if k == 'cm3m3' else v / 1000, v * 10, v / 10, v * 100]
        return mcq(r, 'Convert ' + st + '.', sig(v, 3), [sig(w, 3) for w in wr], ex_ + ' Result: ' + sig(v, 3) + '.')
    B.add('g0_powunits', n, 'Squared, cubed and compound units', conv3, 36)

    MAT = [('aluminum', 2.70), ('iron', 7.87), ('copper', 8.96), ('lead', 11.3), ('gold', 19.3), ('ethanol', 0.789), ('mercury', 13.6), ('glycerol', 1.26), ('olive oil', 0.918), ('silver', 10.5)]
    def dens(r):
        nm, d = r.choice(MAT); k = r.choice(['d', 'm', 'V', 'cube'])
        if k == 'd':
            V = round(r.uniform(5, 80), 1); m = d * V * r.uniform(.995, 1.005); m = round(m, 2); v = m / V
            return fill('A sample of %s has mass %.2f g and volume %.1f mL. What is its density in g/mL?' % (nm, m, V), [repr(v)], 'd = m/V = %.2f / %.1f = %s g/mL.' % (m, V, sig(v, 3)), tol=0.01)
        if k == 'm':
            V = round(r.uniform(5, 250), 1); v = d * V
            return fill('What is the mass in grams of %.1f mL of %s (density %s g/mL)?' % (V, nm, d), [repr(v)], 'm = d × V = %s × %.1f = %s g.' % (d, V, sig(v, 3)), tol=0.01)
        if k == 'V':
            m = round(r.uniform(10, 500), 1); v = m / d
            return fill('What volume in mL does %.1f g of %s (density %s g/mL) occupy?' % (m, nm, d), [repr(v)], 'V = m/d = %.1f / %s = %s mL.' % (m, d, sig(v, 3)), tol=0.01)
        m = round(r.uniform(10, 300), 1); v = (m / d) ** (1 / 3)
        if nm in ('ethanol', 'mercury', 'glycerol', 'olive oil'): return None
        return fill('A cube of %s (density %s g/cm^{3}) has a mass of %.1f g. What is the length of one edge in cm?' % (nm, d, m), [repr(v)], 'V = m/d = %s cm<sup>3</sup>; edge = ∛V = %s cm.' % (sig(m / d, 3), sig(v, 3)), tol=0.01)
    B.add('g0_density', n, 'Density calculations', dens, 40)['rush'] = True

    def temp(r):
        k = r.choice(['CK', 'KC', 'CF', 'FC', 'FK'])
        if k == 'CK': c = r.randint(-200, 900); v = c + 273.15; s, e = '%d °C in kelvin' % c, 'K = °C + 273.15 = %d + 273.15.' % c
        elif k == 'KC': K = r.randint(10, 1200); v = K - 273.15; s, e = '%d K in °C' % K, '°C = K − 273.15.'
        elif k == 'CF': c = r.randint(-80, 400); v = 1.8 * c + 32; s, e = '%d °C in °F' % c, '°F = 1.8(°C) + 32.'
        elif k == 'FC': f = r.randint(-40, 500); v = (f - 32) / 1.8; s, e = '%d °F in °C' % f, '°C = (°F − 32)/1.8.'
        else: f = r.randint(-100, 500); v = (f - 32) / 1.8 + 273.15; s, e = '%d °F in kelvin' % f, 'First °C = (°F − 32)/1.8, then add 273.15.'
        return fill('Express %s.' % s, [repr(v)], e + ' Answer: %.1f.' % v, tol=0.004 if abs(v) > 20 else 0.05)
    B.add('g0_temp', n, 'Temperature conversions', temp, 36)['rush'] = True

    def classify(r):
        nm, k = r.choice(SUBST)
        opts = ['element', 'compound', 'homogeneous mixture', 'heterogeneous mixture']
        e = {'element': 'One kind of atom; it cannot be broken down chemically.', 'compound': 'Two or more elements in a fixed ratio, with one formula.',
             'homogeneous mixture': 'Variable composition but uniform throughout: a solution.', 'heterogeneous mixture': 'Visibly different regions; composition varies from place to place.'}[k]
        return mcq(r, 'How is %s classified?' % nm, k, [o for o in opts if o != k], e)
    B.add('g0_class', n, 'Classifying matter', classify, 20)

    def change(r):
        k = r.choice(['chg', 'prop'])
        if k == 'chg':
            nm, a = r.choice(CHANGES)
            return mcq(r, 'Is %s a physical or a chemical change?' % nm, a, [x for x in ['physical', 'chemical', 'neither; nothing changes'] if x != a],
                       'A chemical change makes a new substance with a different composition; a physical change only alters form or state.' if a == 'chemical' else 'The substance keeps its identity; only its form or state changes.')
        nm, a = r.choice(PROPS)
        return mcq(r, 'Is %s an intensive or an extensive property?' % nm, a, [x for x in ['intensive', 'extensive', 'neither'] if x != a],
                   'Extensive properties scale with the amount of sample; intensive ones are the same for a drop or a barrel.')
    B.add('g0_change', n, 'Physical vs chemical; intensive vs extensive', change, 30)

    def accprec(r):
        true = round(r.uniform(5, 50), 2)
        k = r.choice(['ap', 'p', 'a', 'n'])
        if k == 'ap': vals = [true + r.uniform(-.02, .02) for _ in range(4)]; ans = 'accurate and precise'
        elif k == 'p': off = r.choice([-1, 1]) * r.uniform(.8, 1.5); vals = [true + off + r.uniform(-.02, .02) for _ in range(4)]; ans = 'precise but not accurate'
        elif k == 'a': vals = [true + x for x in r.sample([-1.1, -.6, .7, 1.0, .4, -.4], 4)]; m = sum(vals) / 4; vals = [v - (m - true) for v in vals]; ans = 'accurate on average but not precise'
        else: off = r.choice([-1, 1]) * r.uniform(1.5, 3); vals = [true + off + r.uniform(-1, 1) for _ in range(4)]; ans = 'neither accurate nor precise'
        opts = ['accurate and precise', 'precise but not accurate', 'accurate on average but not precise', 'neither accurate nor precise']
        return mcq(r, 'The true mass of a sample is %.2f g. A student weighs it four times: %s g. The results are best described as' % (true, ', '.join('%.2f' % v for v in vals)), ans, [o for o in opts if o != ans],
                   'Precision: do the four values agree with each other? Accuracy: is their average close to %.2f g? Average here: %.2f g.' % (true, sum(vals) / 4))
    B.add('g0_accprec', n, 'Accuracy and precision', accprec, 24)

    def chain(r):
        k = r.choice(['speed', 'fuel', 'dose', 'paint', 'drip'])
        if k == 'speed':
            mph = r.randint(25, 80); v = mph * 1.609 * 1000 / 3600
            return fill('Convert %d mi/h to m/s (1 mi = 1.609 km).' % mph, [repr(v)], '%d mi/h × 1.609 km/mi × 1000 m/km × 1 h/3600 s = %s m/s.' % (mph, sig(v, 3)), tol=0.01)
        if k == 'fuel':
            l = round(r.uniform(5, 12), 1); v = 100 / l / 1.609 * 3.785
            return fill('A car uses %.1f L of fuel per 100 km. What is that in miles per gallon? (1 mi = 1.609 km, 1 gal = 3.785 L)' % l, [repr(v)], '(100 km / %.1f L) × (1 mi / 1.609 km) × (3.785 L / 1 gal) = %s mi/gal.' % (l, sig(v, 3)), tol=0.01)
        if k == 'dose':
            dose = r.choice([5, 10, 12.5, 15, 20]); kg = r.randint(10, 90); conc = r.choice([25, 50, 100, 125, 160]); v = dose * kg / conc
            return fill('A drug is dosed at %s mg per kg of body mass. The liquid form contains %d mg per 5.00 mL. How many mL does a %d kg patient need?' % (dose, conc, kg), [repr(v * 5)],
                        '%s mg/kg × %d kg = %s mg; × (5.00 mL / %d mg) = %s mL.' % (dose, kg, sig(dose * kg, 3), conc, sig(v * 5, 3)), tol=0.01)
        if k == 'paint':
            a = r.randint(20, 90); th = r.choice([0.10, 0.15, 0.20, 0.25]); v = a * th / 1000 * 1000
            return fill('A coat of paint %.2f mm thick covers %d m<sup>2</sup> of wall. What volume of paint in liters is used?' % (th, a), [repr(v)],
                        'V = area × thickness = %d m<sup>2</sup> × %.2f × 10<sup>−3</sup> m = %s m<sup>3</sup> = %s L (1 m<sup>3</sup> = 1000 L).' % (a, th, sig(a * th / 1000, 3), sig(v, 3)), tol=0.01)
        dr = r.randint(10, 40); rate = r.randint(50, 250); v = rate * dr / 60
        return fill('An IV delivers %d mL per hour. Each mL is %d drops. How many drops per minute is that?' % (rate, dr), [repr(v)], '%d mL/h × %d drops/mL × 1 h/60 min = %s drops/min.' % (rate, dr, sig(v, 3)), tol=0.01)
    B.add('g0_chain', n, 'Multistep dimensional analysis', chain, 40, lv=2)

RANK = []
def _rank():
    import random
    r = random.Random(5)
    for _ in range(10):
        vals = r.sample(['1 km', '1 mi', '1 m', '1 ft', '1 cm', '1 in', '1 mm', '1 μm', '1 nm'], 4)
        sz = {'1 km': 1000, '1 mi': 1609, '1 m': 1, '1 ft': .3048, '1 cm': .01, '1 in': .0254, '1 mm': .001, '1 μm': 1e-6, '1 nm': 1e-9}
        o = sorted(vals, key=lambda x: -sz[x])
        RANK.append(rank('misc', 'Order these lengths from longest to shortest.', o, ' > '.join(o) + '. 1 mi = 1.609 km, 1 ft = 30.48 cm, 1 in = 2.54 cm.', r))
    for _ in range(6):
        vals = r.sample([('0.0050 g', 2), ('5.050 g', 4), ('500 g', 1), ('500. g', 3), ('5.0 × 10^{3} g', 2), ('50.00 g', 4), ('0.505 g', 3), ('5 g', 1)], 4)
        if len({v[1] for v in vals}) < 4: continue
        o = [v[0] for v in sorted(vals, key=lambda v: -v[1])]
        RANK.append(rank('misc', 'Order these measurements from most to fewest significant figures.', o, ', '.join('%s: %d' % v for v in sorted(vals, key=lambda v: -v[1])) + '.', r))
_rank()
