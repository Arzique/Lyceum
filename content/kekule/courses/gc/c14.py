from common import *
import math, random

CH = dict(n=14, short='Acids & Bases', title='Acids and Bases', color='#fb7185')

KW = 1.0e-14
WA = [('hydrofluoric acid', 'HF', 'F^-', 6.8e-4), ('nitrous acid', 'HNO2', 'NO2^-', 4.5e-4), ('formic acid', 'HCOOH', 'HCOO^-', 1.8e-4), ('lactic acid', 'HC3H5O3', 'C3H5O3^-', 1.4e-4),
      ('benzoic acid', 'C6H5COOH', 'C6H5COO^-', 6.3e-5), ('acetic acid', 'CH3COOH', 'CH3COO^-', 1.8e-5), ('hypochlorous acid', 'HOCl', 'OCl^-', 3.0e-8), ('hypobromous acid', 'HOBr', 'OBr^-', 2.5e-9),
      ('hydrocyanic acid', 'HCN', 'CN^-', 4.9e-10), ('phenol', 'C6H5OH', 'C6H5O^-', 1.3e-10)]
WB = [('ammonia', 'NH3', 'NH4^+', 1.8e-5), ('methylamine', 'CH3NH2', 'CH3NH3^+', 4.4e-4), ('dimethylamine', '(CH3)2NH', '(CH3)2NH2^+', 5.4e-4), ('hydrazine', 'N2H4', 'N2H5^+', 1.3e-6),
      ('hydroxylamine', 'HONH2', 'HONH3^+', 1.1e-8), ('pyridine', 'C5H5N', 'C5H5NH^+', 1.7e-9), ('aniline', 'C6H5NH2', 'C6H5NH3^+', 4.3e-10)]
SA = ['HCl', 'HBr', 'HI', 'HNO3', 'HClO4']
SB = [('NaOH', 1), ('KOH', 1), ('LiOH', 1), ('Ca(OH)2', 2), ('Ba(OH)2', 2), ('Sr(OH)2', 2)]
# Brønsted reactions: (equation, acid, base, conjugate acid, conjugate base)
BR = [('HCl + H2O → H3O^+ + Cl^-', 'HCl', 'H2O', 'H3O^+', 'Cl^-'), ('NH3 + H2O ⇌ NH4^+ + OH^-', 'H2O', 'NH3', 'NH4^+', 'OH^-'),
      ('HCO3^- + OH^- ⇌ CO3^2- + H2O', 'HCO3^-', 'OH^-', 'H2O', 'CO3^2-'), ('CH3COOH + NH3 ⇌ CH3COO^- + NH4^+', 'CH3COOH', 'NH3', 'NH4^+', 'CH3COO^-'),
      ('HSO4^- + HCO3^- ⇌ SO4^2- + H2CO3', 'HSO4^-', 'HCO3^-', 'H2CO3', 'SO4^2-'), ('H2PO4^- + OH^- ⇌ HPO4^2- + H2O', 'H2PO4^-', 'OH^-', 'H2O', 'HPO4^2-'),
      ('HF + CN^- ⇌ F^- + HCN', 'HF', 'CN^-', 'HCN', 'F^-'), ('CO3^2- + H2O ⇌ HCO3^- + OH^-', 'H2O', 'CO3^2-', 'HCO3^-', 'OH^-'),
      ('HNO3 + H2O → H3O^+ + NO3^-', 'HNO3', 'H2O', 'H3O^+', 'NO3^-'), ('CH3NH2 + HCl → CH3NH3^+ + Cl^-', 'HCl', 'CH3NH2', 'CH3NH3^+', 'Cl^-')]
CONJ = [('H2SO4', 'HSO4^-'), ('HSO4^-', 'SO4^2-'), ('H3PO4', 'H2PO4^-'), ('H2PO4^-', 'HPO4^2-'), ('HPO4^2-', 'PO4^3-'), ('H2CO3', 'HCO3^-'), ('HCO3^-', 'CO3^2-'),
        ('NH4^+', 'NH3'), ('NH3', 'NH2^-'), ('H2O', 'OH^-'), ('H3O^+', 'H2O'), ('HS^-', 'S^2-'), ('H2S', 'HS^-'), ('CH3COOH', 'CH3COO^-'), ('HCN', 'CN^-'), ('OH^-', 'O^2-')]
# salts: formula, behaviour, reason
SALTS = [('NaCl', 'neutral', 'Na<sup>+</sup> and Cl<sup>−</sup> come from a strong base and a strong acid'), ('KNO3', 'neutral', 'K<sup>+</sup> and NO<sub>3</sub><sup>−</sup> are spectators'),
         ('NaClO4', 'neutral', 'both ions come from strong electrolytes'), ('CaBr2', 'neutral', 'Ca<sup>2+</sup> and Br<sup>−</sup> are spectators'),
         ('NH4Cl', 'acidic', 'NH<sub>4</sub><sup>+</sup> is a weak acid; Cl<sup>−</sup> is a spectator'), ('NH4NO3', 'acidic', 'NH<sub>4</sub><sup>+</sup> is a weak acid'),
         ('Al(NO3)3', 'acidic', 'hydrated Al<sup>3+</sup>, small and highly charged, is acidic'), ('FeCl3', 'acidic', 'hydrated Fe<sup>3+</sup> is acidic'),
         ('CH3NH3Cl', 'acidic', 'CH<sub>3</sub>NH<sub>3</sub><sup>+</sup> is the conjugate acid of a weak base'),
         ('NaF', 'basic', 'F<sup>−</sup> is the conjugate base of the weak acid HF'), ('CH3COONa', 'basic', 'acetate is the conjugate base of a weak acid'),
         ('Na2CO3', 'basic', 'CO<sub>3</sub><sup>2−</sup> is a fairly strong weak base'), ('KCN', 'basic', 'CN<sup>−</sup> is the conjugate base of the very weak acid HCN'),
         ('Na3PO4', 'basic', 'PO<sub>4</sub><sup>3−</sup> is basic'), ('NaOCl', 'basic', 'OCl<sup>−</sup> is the conjugate base of HOCl'), ('K2S', 'basic', 'S<sup>2−</sup> is strongly basic')]
LEWIS = [('BF3 + NH3 → F3B–NH3', 'BF3', 'NH3'), ('AlCl3 + Cl^- → AlCl4^-', 'AlCl3', 'Cl^-'), ('Ag^+ + 2 NH3 → Ag(NH3)2^+', 'Ag^+', 'NH3'),
         ('CO2 + OH^- → HCO3^-', 'CO2', 'OH^-'), ('Fe^3+ + 6 H2O → Fe(H2O)6^3+', 'Fe^3+', 'H2O'), ('Cu^2+ + 4 NH3 → Cu(NH3)4^2+', 'Cu^2+', 'NH3'),
         ('H^+ + H2O → H3O^+', 'H^+', 'H2O'), ('SO3 + H2O → H2SO4', 'SO3', 'H2O'), ('Ni + 4 CO → Ni(CO)4', 'Ni', 'CO'), ('BCl3 + Cl^- → BCl4^-', 'BCl3', 'Cl^-')]

def fig_scale():
    s = txt(20, 22, 'The pH scale at 25 °C', 'ti', 'start')
    x0, w, y = 40, 560, 70
    for i in range(14):
        t = i / 13
        col = 'rgb(%d,%d,%d)' % (int(251 - 200 * t), int(113 + 60 * (1 - abs(2 * t - 1))), int(133 + 100 * t))
        s += rect(x0 + i * w / 14, y, w / 14 + 0.5, 26, col, 'none')
    for i in range(15): s += txt(x0 + i * w / 14, y + 44, str(i), 'sm')
    items = [(0.3, 'battery acid', 1), (2.0, 'lemon juice', 0), (2.9, 'vinegar', 1), (4.2, 'tomato', 0), (5.6, 'rain', 1), (6.5, 'milk', 0), (7.4, 'blood', 1), (8.2, 'seawater', 0), (11.5, 'household ammonia', 1), (12.8, 'bleach', 0)]
    for k, (ph, nm, up) in enumerate(items):
        x = x0 + ph * w / 14
        s += ln(x, y - 2 if up else y + 50, x, y - 12 if up else y + 62, 'b2', ' style="opacity:.6"') + txt(x, y - 18 if up else y + 76, nm, 'sm')
    s += txt(x0, 178, '← more acidic: [H₃O⁺] > [OH⁻]', 'sm', 'start') + txt(x0 + w, 178, 'more basic: [OH⁻] > [H₃O⁺] →', 'sm', 'end') + txt(x0 + w / 2, 178, 'neutral 7', 'sm')
    s += txt(x0 + w / 2, 198, 'each unit is a factor of 10 in [H₃O⁺]', 'sm')
    return svg(640, 210, 'pH scale with common substances', s)

def fig_strong_weak():
    s = txt(20, 22, 'Strong vs weak acid, both 0.10 M', 'ti', 'start')
    def panel(x, title, vals):
        out = txt(x + 120, 50, title, 'at') + ln(x, 190, x + 240, 190, 'ax')
        for i, (lab, v, hv, col) in enumerate(vals):
            h = hv * 1000; bx = x + 20 + i * 75
            out += rect(bx, 190 - h, 50, h, col, 'none') + txt(bx + 25, 206, lab, 'sm') + txt(bx + 25, 184 - h, ('%g M' % v) if v else '≈ 0', 'sm')
        return out
    s += panel(40, 'HCl: ionizes completely', [('HCl', 0.0, 0.0, '#38bdf8'), ('H₃O⁺', 0.10, 0.10, '#fb7185'), ('Cl⁻', 0.10, 0.10, '#fbbf24')])
    s += panel(340, 'CH₃COOH: about 1.3% ionized', [('CH₃COOH', 0.0987, 0.0987, '#38bdf8'), ('H₃O⁺', 0.0013, 0.0013 * 8, '#fb7185'), ('CH₃COO⁻', 0.0013, 0.0013 * 8, '#fbbf24')])
    s += txt(320, 226, 'pH 1.00 for HCl; pH 2.87 for acetic acid (small bars drawn 8× taller to be visible)', 'sm')
    return svg(640, 236, 'Strong and weak acid ionization', s)

def fig_ladder():
    s = txt(20, 22, 'Conjugate pairs: the stronger the acid, the weaker its conjugate base', 'ti', 'start')
    rows = [('HCl', 'Cl⁻', 'strong', 'negligible'), ('H₃O⁺', 'H₂O', '', ''), ('HF', 'F⁻', 'weak', 'weak'), ('CH₃COOH', 'CH₃COO⁻', '', ''), ('NH₄⁺', 'NH₃', '', ''), ('H₂O', 'OH⁻', '', ''), ('C₂H₅OH', 'C₂H₅O⁻', 'negligible', 'strong')]
    y0 = 66
    for i, (a, b, sa, sb) in enumerate(rows):
        y = y0 + i * 22
        s += txt(220, y + 4, a, '', 'end') + txt(420, y + 4, b, '', 'start') + ln(232, y, 408, y, 'b2', ' style="opacity:.35"')
    s += txt(220, 46, 'acid', 'at', 'end') + txt(420, 46, 'conjugate base', 'at', 'start')
    s += arrow(90, y0 + 6 * 22, 90, y0 - 4, 'b2', '#fb7185', 8) + txt(80, y0 + 66, 'acid strength', 'sm', 'end')
    s += arrow(560, y0 - 4, 560, y0 + 6 * 22, 'b2', '#38bdf8', 8) + txt(570, y0 + 66, 'base strength', 'sm', 'start')
    s += txt(320, 226, 'K_{a} × K_{b} = K_{w} = 1.0 × 10^{−14} for every conjugate pair at 25 °C', 'sm')
    return svg(660, 238, 'Ladder of conjugate acid–base pairs', s)

def fig_oxy():
    s = txt(20, 22, 'Structure and acid strength (bar height = strength; number = pK_{a})', 'ti', 'start')
    def bars(x, title, items, lo, hi):
        out = txt(x + 120, 48, title, 'at')
        base = 190
        for i, (lab, pk) in enumerate(items):
            h = (hi - pk) / (hi - lo) * 120; bx = x + 10 + i * 58
            out += rect(bx, base - h, 40, h, '#fb7185', 'none') + txt(bx + 20, base + 16, lab, 'sm') + txt(bx + 20, base - h - 6, ('%g' % pk).replace('-', '−'), 'sm')
        return out + ln(x, base, x + 245, base, 'ax')
    s += bars(30, 'more O atoms on Cl', [('HClO', 7.5), ('HClO₂', 2.0), ('HClO₃', -1), ('HClO₄', -8)], -10, 9)
    s += bars(340, 'more electronegative X in HOX', [('HOI', 10.6), ('HOBr', 8.6), ('HOCl', 7.5)], 0, 12)
    s += txt(320, 226, 'Both pull electron density from the O–H bond and stabilize the conjugate base.', 'sm')
    return svg(640, 236, 'Oxyacid strength trends', s)

def lesson():
    L = md('''
Acids and bases are everywhere: in stomach acid and antacids, vinegar and baking soda, blood buffers and drain cleaners. This chapter defines acids and bases three ways, introduces the pH scale, calculates the pH of strong and weak acids and bases, and explains why some substances are stronger acids than others.

## 1. Three definitions
- **Arrhenius**: an acid produces H^{+} (really H_{3}O^{+}) in water; a base produces OH^{−}.
- **Brønsted–Lowry**: an acid is a **proton donor**; a base is a **proton acceptor**. When an acid loses H^{+} it becomes its **conjugate base**; when a base gains H^{+} it becomes its **conjugate acid**. In NH_{3} + H_{2}O ⇌ NH_{4}^{+} + OH^{−}, water is the acid and OH^{−} its conjugate base; NH_{3} is the base and NH_{4}^{+} its conjugate acid. Water can act either way: it is **amphiprotic**, as are HCO_{3}^{−} and H_{2}PO_{4}^{−}.
- **Lewis**: an acid is an **electron-pair acceptor**, a base is an **electron-pair donor**. This covers reactions with no protons, such as BF_{3} + NH_{3} → F_{3}B–NH_{3} and metal ions binding water or ammonia.

## 2. Water, K<sub>w</sub> and pH
Water ionizes slightly: 2 H_{2}O ⇌ H_{3}O^{+} + OH^{−}, with

<p class="mono" style="text-align:center">K<sub>w</sub> = [H<sub>3</sub>O<sup>+</sup>][OH<sup>−</sup>] = 1.0 × 10<sup>−14</sup> at 25 °C</p>

Because these numbers are tiny, we use logarithms: pH = −log[H_{3}O^{+}], pOH = −log[OH^{−}], and **pH + pOH = 14.00** at 25 °C. Neutral means [H_{3}O^{+}] = [OH^{−}] (pH 7.00 at 25 °C); acidic solutions have pH below 7, basic above. Going back: [H_{3}O^{+}] = 10^{−pH}. In a pH value, only the digits after the decimal point are significant: [H_{3}O^{+}] = 2.5 × 10^{−4} M (two sig figs) gives pH = 3.60.
''')
    L += fig(fig_scale(), '**Figure 1.** Vinegar, at about pH 3, has roughly 10,000 times the [H_{3}O^{+}] of pure water at pH 7.')
    L += md('''
## 3. Strong acids and bases
**Strong acids** ionize completely in water: HCl, HBr, HI, HNO_{3}, HClO_{4} and H_{2}SO_{4} (first proton). For them [H_{3}O^{+}] equals the acid concentration: 0.025 M HNO_{3} has pH = −log 0.025 = 1.60. **Strong bases** are the Group 1 hydroxides and Ca, Sr and Ba hydroxides; remember that Ba(OH)_{2} gives two OH^{−} per formula unit. Only for extremely dilute solutions (below about 10^{−6} M) does water's own ionization matter.

## 4. Weak acids and K<sub>a</sub>
A **weak acid** ionizes only partly: HA + H_{2}O ⇌ H_{3}O^{+} + A^{−}, with

<p class="mono" style="text-align:center">K<sub>a</sub> = [H<sub>3</sub>O<sup>+</sup>][A<sup>−</sup>] / [HA]    pK<sub>a</sub> = −log K<sub>a</sub></p>

The larger K_{a} (smaller pK_{a}), the stronger the acid. To find the pH, set up an ICE table: x = [H_{3}O^{+}] = [A^{−}], [HA] = C − x. If K_{a} is small, x ≈ √(K_{a}C); check that x is under 5% of C, otherwise solve the quadratic. The **percent ionization** = (x/C) × 100 increases as the acid is diluted.
''')
    L += fig(fig_strong_weak(), '**Figure 2.** At the same concentration, a weak acid makes far less H_{3}O^{+}, so its pH is higher.')
    L += md('''
## 5. Weak bases and K<sub>b</sub>
A weak base B accepts a proton from water: B + H_{2}O ⇌ BH^{+} + OH^{−}, K_{b} = [BH^{+}][OH^{−}]/[B]. Ammonia and amines (CH_{3}NH_{2}, pyridine) are typical. Solve for [OH^{−}] just as for a weak acid, then pOH and pH.

For any conjugate pair, **K_{a} × K_{b} = K_{w}**, so pK_{a} + pK_{b} = 14.00. A stronger acid has a weaker conjugate base: Cl^{−} (from strong HCl) has no measurable basicity, while CN^{−} (from very weak HCN) is a noticeable base.
''')
    L += fig(fig_ladder(), '**Figure 3.** Acids at the top give up protons most easily; their conjugate bases at the top are the weakest.')
    L += md('''
## 6. Polyprotic acids
H_{2}SO_{4}, H_{3}PO_{4} and H_{2}CO_{3} can donate more than one proton, one at a time, with K_{a1} > K_{a2} > K_{a3} (it is harder to pull H^{+} from an ion that is already negative). For most polyprotic weak acids, nearly all the H_{3}O^{+} comes from the first step, so treat the acid as monoprotic with K_{a1}. The concentration of the second anion (CO_{3}^{2−} in carbonic acid) is approximately K_{a2}.

## 7. Salts in water
A salt's solution can be acidic, basic or neutral, depending on its ions.
- Cations of strong bases (Na^{+}, K^{+}, Ca^{2+}) and anions of strong acids (Cl^{−}, NO_{3}^{−}, ClO_{4}^{−}) do not react with water.
- Conjugate acids of weak bases (NH_{4}^{+}) and small, highly charged metal ions (Al^{3+}, Fe^{3+}, whose hydrated forms release H^{+}) make the solution **acidic**.
- Conjugate bases of weak acids (F^{−}, CH_{3}COO^{−}, CO_{3}^{2−}, CN^{−}) make it **basic**.
- If both ions react, compare K_{a} of the cation with K_{b} of the anion.

To find the pH of NaF(aq), use K_{b}(F^{−}) = K_{w}/K_{a}(HF) and treat F^{−} as a weak base.

## 8. Acid strength and molecular structure
- **Binary acids H–X**: down a group, the H–X bond gets longer and weaker, so acidity increases: HF ≪ HCl < HBr < HI. Across a period, the more electronegative X, the stronger the acid: CH_{4} < NH_{3} < H_{2}O < HF.
- **Oxyacids H–O–Y**: the more electronegative Y and the more additional O atoms on Y, the more electron density is pulled away from the O–H bond and the more the negative charge of the conjugate base is spread out: HClO < HClO_{2} < HClO_{3} < HClO_{4}, and HOI < HOBr < HOCl.
- **Carboxylic acids** are acidic because the carboxylate anion is resonance-stabilized; electronegative groups nearby (as in CCl_{3}COOH) strengthen them further.
''')
    L += fig(fig_oxy(), '**Figure 4.** Each extra oxygen on chlorine lowers pK_{a} by several units; more electronegative halogens do the same in HOX.')
    ex_reset()
    L += ex('pH of a strong base', 'Find the pH of 0.0040 M Ba(OH)_{2}.', '[OH^{−}] = 2 × 0.0040 = 0.0080 M; pOH = 2.10; pH = **11.90**.')
    L += ex('pH of a weak acid', 'Find the pH and percent ionization of 0.10 M acetic acid (K_{a} = 1.8 × 10^{−5}).',
            'x^{2}/(0.10 − x) = 1.8 × 10^{−5}; x ≈ √(1.8 × 10^{−6}) = 1.34 × 10^{−3} M (1.3% of 0.10, so the approximation holds). pH = **2.87**; percent ionization **1.3%**.')
    L += ex('K<sub>a</sub> from pH', 'A 0.050 M solution of a weak acid HA has pH 3.20. Find K_{a}.',
            '[H_{3}O^{+}] = 10^{−3.20} = 6.3 × 10^{−4} M = [A^{−}]; [HA] = 0.050 − 0.00063 = 0.0494 M. K_{a} = (6.3 × 10^{−4})^{2}/0.0494 = **8.0 × 10^{−6}**.')
    L += ex('pH of a weak base', 'Find the pH of 0.20 M NH_{3} (K_{b} = 1.8 × 10^{−5}).', '[OH^{−}] = √(1.8 × 10^{−5} × 0.20) = 1.9 × 10^{−3} M; pOH = 2.72; pH = **11.28**.')
    L += ex('pH of a salt', 'Find the pH of 0.10 M NaF (K_{a} of HF = 6.8 × 10^{−4}).', 'K_{b}(F^{−}) = 1.0 × 10^{−14}/6.8 × 10^{−4} = 1.5 × 10^{−11}. [OH^{−}] = √(1.5 × 10^{−12}) = 1.2 × 10^{−6} M; pOH = 5.92; pH = **8.08**.')
    L += md('''
## 9. Common mistakes
- Treating a weak acid as if it ionized completely (0.10 M acetic acid is not pH 1).
- Forgetting the 2 in Ca(OH)_{2} and Ba(OH)_{2}.
- Confusing strength with concentration: dilute HCl is still a strong acid; concentrated acetic acid is still weak.
- Using pH + pOH = 14 at temperatures other than 25 °C.
- Calling every anion basic: Cl^{−}, Br^{−}, I^{−}, NO_{3}^{−} and ClO_{4}^{−} are spectators.
- Mixing up conjugate pairs: the conjugate base of H_{2}PO_{4}^{−} is HPO_{4}^{2−}, not PO_{4}^{3−}.

## 10. Check yourself
- What is the conjugate acid of HPO_{4}^{2−}? Its conjugate base?
- A solution has [OH^{−}] = 3.0 × 10^{−5} M. What is its pH?
- Which is the stronger acid, HNO_{2} (K_{a} 4.5 × 10^{−4}) or HOCl (3.0 × 10^{−8})? Which has the stronger conjugate base?
- Is a solution of NH_{4}Cl acidic, basic or neutral? Of KCN?
- In AlCl_{3} + Cl^{−} → AlCl_{4}^{−}, which is the Lewis acid?

## Summary
- Brønsted acid = proton donor, base = proton acceptor; Lewis acid = electron-pair acceptor.
- K_{w} = 1.0 × 10^{−14}; pH = −log[H_{3}O^{+}]; pH + pOH = 14.00 (25 °C).
- Strong acids/bases: complete ionization. Weak: K_{a} or K_{b} with an ICE table; x ≈ √(KC).
- K_{a}K_{b} = K_{w}; stronger acid ↔ weaker conjugate base.
- Salts: ions from weak partners hydrolyze; small, highly charged cations are acidic.
- Strength rises with weaker H–X bonds, more electronegative atoms and more O atoms in oxyacids.
''')
    return L

CARDS = [
    ('Brønsted–Lowry acid / base', 'Proton donor / proton acceptor'),
    ('Lewis acid / base', 'Electron-pair acceptor / electron-pair donor'),
    ('K<sub>w</sub> at 25 °C', '[H<sub>3</sub>O<sup>+</sup>][OH<sup>−</sup>] = 1.0 × 10<sup>−14</sup>'),
    ('pH and pOH', 'pH = −log[H<sub>3</sub>O<sup>+</sup>]; pH + pOH = 14.00 at 25 °C'),
    ('The six common strong acids', 'HCl, HBr, HI, HNO<sub>3</sub>, HClO<sub>4</sub>, H<sub>2</sub>SO<sub>4</sub>'),
    ('Strong bases', 'Group 1 hydroxides; Ca(OH)<sub>2</sub>, Sr(OH)<sub>2</sub>, Ba(OH)<sub>2</sub>'),
    ('Weak acid [H<sub>3</sub>O<sup>+</sup>] (approximation)', 'x ≈ √(K<sub>a</sub>C), valid if x < 5% of C'),
    ('K<sub>a</sub> and K<sub>b</sub> of a conjugate pair', 'K<sub>a</sub> × K<sub>b</sub> = K<sub>w</sub>; pK<sub>a</sub> + pK<sub>b</sub> = 14.00'),
    ('Percent ionization', '(x/C) × 100; rises when the weak acid is diluted'),
    ('Amphiprotic', 'Can act as acid or base: H<sub>2</sub>O, HCO<sub>3</sub><sup>−</sup>, H<sub>2</sub>PO<sub>4</sub><sup>−</sup>'),
    ('Binary acid trend down a group', 'Stronger acid (weaker, longer H–X bond): HF < HCl < HBr < HI'),
    ('Oxyacid trend', 'More O atoms and more electronegative central atom: stronger (HClO < HClO<sub>4</sub>)'),
    ('Acidic salt example', 'NH<sub>4</sub>Cl (NH<sub>4</sub><sup>+</sup> is a weak acid)'),
    ('Basic salt example', 'NaF, CH<sub>3</sub>COONa (conjugate bases of weak acids)'),
]

def p(x): return -math.log10(x)

def bank(B, n):
    def conj(r):
        a, b = r.choice(CONJ)
        if r.random() < .5:
            others = list({x for pair in CONJ for x in pair} - {b, a})
            return mc('What is the conjugate base of %s?' % cf(a), cf(b), [cf(x) for x in r.sample(others, 3)], 'Remove one H<sup>+</sup>: %s → %s.' % (cf(a), cf(b)))
        others = list({x for pair in CONJ for x in pair} - {a, b})
        return mc('What is the conjugate acid of %s?' % cf(b), cf(a), [cf(x) for x in r.sample(others, 3)], 'Add one H<sup>+</sup>: %s → %s.' % (cf(b), cf(a)))
    B.add('g14_conj', n, 'Conjugate acid–base pairs', conj, 40)['rush'] = True

    def bro(r):
        eq, a, b, ca, cb = r.choice(BR); kind = r.choice(['acid', 'base', 'cacid', 'cbase'])
        sp = [a, b, ca, cb]
        ans = {'acid': a, 'base': b, 'cacid': ca, 'cbase': cb}[kind]
        q = {'acid': 'Which species is the Brønsted acid (proton donor) on the left?', 'base': 'Which species is the Brønsted base (proton acceptor) on the left?',
             'cacid': 'Which species is the conjugate acid of the base?', 'cbase': 'Which species is the conjugate base of the acid?'}[kind]
        return mc('In %s: %s' % (cf(eq), q), cf(ans), [cf(x) for x in sp if x != ans], 'Acid %s donates H<sup>+</sup> and becomes %s; base %s accepts it and becomes %s.' % (cf(a), cf(cb), cf(b), cf(ca)))
    B.add('g14_bronsted', n, 'Brønsted acids and bases in reactions', bro, 40)

    def phc(r):
        kind = r.choice(['H', 'OH', 'pH2H', 'pOH2pH', 'pH2OH'])
        m = round(r.uniform(1, 9.9), 1); e = r.randint(-13, -1); c = m * 10 ** e
        if kind == 'H':
            v = p(c); return fill('[H<sub>3</sub>O<sup>+</sup>] = %s M. What is the pH?' % sig(c, 2), [repr(v)], 'pH = −log(%s) = %.2f.' % (sig(c, 2), v), tol=0.006 / max(v, 0.5))
        if kind == 'OH':
            v = 14 - p(c); return fill('[OH<sup>−</sup>] = %s M at 25 °C. What is the pH?' % sig(c, 2), [repr(v)], 'pOH = %.2f; pH = 14.00 − %.2f = %.2f.' % (p(c), p(c), v), tol=0.006 / max(v, 0.5))
        ph = round(r.uniform(0.5, 13.5), 2)
        if kind == 'pH2H':
            v = 10 ** -ph; return fill('A solution has pH %.2f. What is [H<sub>3</sub>O<sup>+</sup>] (M)?' % ph, [repr(v)], '[H<sub>3</sub>O<sup>+</sup>] = 10<sup>−%.2f</sup> = %s M.' % (ph, sig(v, 2)), tol=0.02)
        if kind == 'pH2OH':
            v = 10 ** -(14 - ph); return fill('A solution has pH %.2f at 25 °C. What is [OH<sup>−</sup>] (M)?' % ph, [repr(v)], 'pOH = %.2f; [OH<sup>−</sup>] = 10<sup>−%.2f</sup> = %s M.' % (14 - ph, 14 - ph, sig(v, 2)), tol=0.02)
        return fill('A solution has pOH %.2f at 25 °C. What is its pH?' % ph, [repr(14 - ph)], 'pH = 14.00 − %.2f = %.2f.' % (ph, 14 - ph), tol=0.002)
    B.add('g14_ph', n, 'pH, pOH, [H<sub>3</sub>O<sup>+</sup>] and [OH<sup>−</sup>]', phc, 60)['rush'] = True

    def strong(r):
        kind = r.choice(['acid', 'base', 'dilute', 'mass'])
        if kind == 'acid':
            a = r.choice(SA); c = round(r.uniform(1, 9.9), 2) * 10 ** r.randint(-4, -1); v = p(c)
            return fill('What is the pH of %s M %s?' % (sig(c, 3), cf(a)), [repr(v)], 'Strong acid: [H<sub>3</sub>O<sup>+</sup>] = %s M; pH = %.2f.' % (sig(c, 3), v), tol=0.006 / max(v, .5))
        if kind == 'base':
            b, k = r.choice(SB); c = round(r.uniform(1, 9.9), 2) * 10 ** r.randint(-4, -2); v = 14 - p(k * c)
            return fill('What is the pH of %s M %s?' % (sig(c, 3), cf(b)), [repr(v)], '[OH<sup>−</sup>] = %d × %s = %s M; pOH = %.2f; pH = %.2f.' % (k, sig(c, 3), sig(k * c, 3), p(k * c), v), tol=0.006 / v)
        if kind == 'dilute':
            a = r.choice(SA); c = round(r.uniform(0.1, 2), 2); V1 = r.choice([5.0, 10.0, 25.0]); V2 = r.choice([250.0, 500.0, 1000.0]); cc = c * V1 / V2; v = p(cc)
            return fill('%.1f mL of %s M %s is diluted to %.0f mL. What is the pH?' % (V1, sigp(c, 3), cf(a), V2), [repr(v)], 'C = %s × %.1f/%.0f = %s M; pH = %.2f.' % (sigp(c, 3), V1, V2, sig(cc, 3), v), tol=0.006 / v)
        b, k = r.choice(SB); g = round(r.uniform(0.05, 2), 3); from chem import mm
        M = mm(b); V = r.choice([250.0, 500.0, 1000.0]); oh = k * g / M / (V / 1000); v = 14 - p(oh)
        return fill('%.3f g of %s is dissolved to make %.0f mL of solution. What is the pH?' % (g, cf(b), V), [repr(v)], 'n = %.3f/%.2f = %s mol; [OH<sup>−</sup>] = %d × %s = %s M; pH = %.2f.' % (g, M, sig(g / M, 3), k, sig(g / M / (V / 1000), 3), sig(oh, 3), v), tol=0.006 / v)
    B.add('g14_strong', n, 'Strong acids and bases', strong, 50)['rush'] = True

    def weak(r):
        nm, f, cb, Ka = r.choice(WA); C = round(r.uniform(0.01, 1.0), 3); x = (-Ka + math.sqrt(Ka * Ka + 4 * Ka * C)) / 2
        kind = r.choice(['pH', 'pH', 'pct', 'Ka'])
        if kind == 'pH':
            v = p(x)
            return fill('What is the pH of %s M %s (K<sub>a</sub> = %s)?' % (sigp(C, 3), nm, sig(Ka, 2)), [repr(v)], 'x = [H<sub>3</sub>O<sup>+</sup>] ≈ √(K<sub>a</sub>C) = %s M (%.2g%% ionized); pH = %.2f.' % (sig(x, 3), 100 * x / C, v), tol=0.01 / v)
        if kind == 'pct':
            v = 100 * x / C
            return fill('What percent of %s is ionized in a %s M solution (K<sub>a</sub> = %s)?' % (nm, sigp(C, 3), sig(Ka, 2)), [repr(v)], 'x = %s M; %% ionization = x/C × 100 = %s%%.' % (sig(x, 3), sig(v, 3)), tol=0.02)
        ph = round(p(x), 2); xx = 10 ** -ph; K = xx * xx / (C - xx)
        return fill('A %s M solution of a weak acid HA has pH %.2f. What is K<sub>a</sub>?' % (sigp(C, 3), ph), [repr(K)], '[H<sub>3</sub>O<sup>+</sup>] = [A<sup>−</sup>] = 10<sup>−%.2f</sup> = %s; K<sub>a</sub> = x<sup>2</sup>/(C − x) = %s.' % (ph, sig(xx, 3), sig(K, 3)), tol=0.03)
    B.add('g14_weak', n, 'Weak acids and K<sub>a</sub>', weak, 60)['rush'] = True

    def base(r):
        nm, f, ca, Kb = r.choice(WB); kind = r.choice(['pH', 'pH', 'conv', 'conv2'])
        if kind == 'pH':
            C = round(r.uniform(0.01, 1.0), 3); x = (-Kb + math.sqrt(Kb * Kb + 4 * Kb * C)) / 2; v = 14 - p(x)
            return fill('What is the pH of %s M %s (%s, K<sub>b</sub> = %s)?' % (sigp(C, 3), nm, cf(f), sig(Kb, 2)), [repr(v)], '[OH<sup>−</sup>] ≈ √(K<sub>b</sub>C) = %s M; pOH = %.2f; pH = %.2f.' % (sig(x, 3), p(x), v), tol=0.01 / v)
        if kind == 'conv':
            v = KW / Kb
            return fill('K<sub>b</sub> of %s is %s. What is K<sub>a</sub> of its conjugate acid %s?' % (cf(f), sig(Kb, 2), cf(ca)), [repr(v)], 'K<sub>a</sub> = K<sub>w</sub>/K<sub>b</sub> = %s.' % sig(v, 2), tol=0.02)
        nm2, f2, cb, Ka = r.choice(WA); v = KW / Ka
        return fill('K<sub>a</sub> of %s is %s. What is K<sub>b</sub> of %s?' % (cf(f2), sig(Ka, 2), cf(cb)), [repr(v)], 'K<sub>b</sub> = K<sub>w</sub>/K<sub>a</sub> = %s.' % sig(v, 2), tol=0.02)
    B.add('g14_base', n, 'Weak bases, K<sub>b</sub> and K<sub>a</sub>K<sub>b</sub> = K<sub>w</sub>', base, 50)

    def salt(r):
        if r.random() < .6:
            f, k, why = r.choice(SALTS)
            return mc('Is an aqueous solution of %s acidic, basic or neutral?' % cf(f), k, [x for x in ['acidic', 'basic', 'neutral'] if x != k] + ['impossible to tell without K<sub>sp</sub>'], why[0].upper() + why[1:] + '.')
        if r.random() < .5:
            nm, f, cb, Ka = r.choice([w for w in WA if w[2].endswith('^-')]); C = round(r.uniform(0.05, 1.0), 2); Kb = KW / Ka; x = math.sqrt(Kb * C); v = 14 - p(x)
            return fill('What is the pH of a %s M solution of the sodium salt of %s, which contains %s? (K<sub>a</sub> of the acid = %s)' % (sigp(C, 2), nm, cf(cb), sig(Ka, 2)), [repr(v)],
                        'K<sub>b</sub> = 10<sup>−14</sup>/%s = %s; [OH<sup>−</sup>] = √(K<sub>b</sub>C) = %s; pH = %.2f.' % (sig(Ka, 2), sig(Kb, 2), sig(x, 3), v), tol=0.01 / v)
        nm, f, ca, Kb = r.choice(WB); C = round(r.uniform(0.05, 1.0), 2); Ka = KW / Kb; x = math.sqrt(Ka * C); v = p(x)
        return fill('What is the pH of a %s M solution of the chloride salt of %s, which contains %s? (K<sub>b</sub> of %s = %s)' % (sigp(C, 2), nm, cf(ca), cf(f), sig(Kb, 2)), [repr(v)],
                    'K<sub>a</sub> = 10<sup>−14</sup>/%s = %s; [H<sub>3</sub>O<sup>+</sup>] = √(K<sub>a</sub>C) = %s; pH = %.2f.' % (sig(Kb, 2), sig(Ka, 2), sig(x, 3), v), tol=0.01 / v)
    B.add('g14_salt', n, 'Acid–base properties of salts', salt, 50)

    STR = [('HI', 'HF', 'The H–I bond is much longer and weaker.'), ('HBr', 'HCl', 'Down the group, weaker H–X bonds give stronger acids.'), ('HCl', 'H2S', 'Across a period, the more electronegative atom gives the stronger acid.'),
           ('H2O', 'NH3', 'O is more electronegative than N.'), ('HClO4', 'HClO3', 'More O atoms on Cl: stronger.'), ('HClO2', 'HClO', 'More O atoms on Cl: stronger.'), ('HOCl', 'HOBr', 'Cl is more electronegative than Br.'),
           ('HOBr', 'HOI', 'Br is more electronegative than I.'), ('H2SO4', 'H2SO3', 'More O atoms on S.'), ('HNO3', 'HNO2', 'More O atoms on N.'), ('CCl3COOH', 'CH3COOH', 'The Cl atoms pull electron density away and stabilize the carboxylate.'),
           ('HNO2', 'HOCl', 'K<sub>a</sub> 4.5 × 10<sup>−4</sup> > 3.0 × 10<sup>−8</sup>.'), ('HF', 'HCN', 'K<sub>a</sub> 6.8 × 10<sup>−4</sup> > 4.9 × 10<sup>−10</sup>.'), ('HCOOH', 'CH3COOH', 'K<sub>a</sub> 1.8 × 10<sup>−4</sup> > 1.8 × 10<sup>−5</sup>.'),
           ('H3PO4', 'H2PO4^-', 'Removing H<sup>+</sup> from a neutral molecule is easier than from an anion (K<sub>a1</sub> > K<sub>a2</sub>).'), ('CH3COOH', 'C2H5OH', 'The acetate ion is resonance-stabilized; ethoxide is not.')]
    def strength(r):
        a, b, e = r.choice(STR)
        if r.random() < .5:
            return mc('Which is the stronger acid?', cf(a), [cf(b), 'They are equally strong', 'Neither is an acid'], e)
        return mc('Which has the stronger conjugate base?', cf(b), [cf(a), 'They are equally strong', 'Neither has a conjugate base'], 'The weaker acid has the stronger conjugate base. ' + e)
    B.add('g14_strength', n, 'Acid strength and structure', strength, 32)

    def lewis(r):
        eq, a, b = r.choice(LEWIS)
        if r.random() < .5:
            return mc('In %s, which species is the Lewis acid?' % cf(eq), cf(a), [cf(b), 'neither: no proton is transferred', 'both'], '%s accepts an electron pair from %s.' % (cf(a), cf(b)))
        return mc('In %s, which species is the Lewis base?' % cf(eq), cf(b), [cf(a), 'neither: no proton is transferred', 'both'], '%s donates a lone pair to %s.' % (cf(b), cf(a)))
    B.add('g14_lewis', n, 'Lewis acids and bases', lewis, 20)

RANK = []
DRILLS = {'ph': []}
def _r():
    r = random.Random(141)
    sets = [(['HI', 'HBr', 'HCl', 'HF'], 'Bond strength decreases down the group: HF is weakest.'),
            (['HClO4', 'HClO3', 'HClO2', 'HClO'], 'More O atoms on Cl, stronger acid.'),
            (['HOCl', 'HOBr', 'HOI'], 'More electronegative halogen, stronger acid.'),
            (['HF', 'H2O', 'NH3', 'CH4'], 'Across period 2, electronegativity of the atom bearing H increases.'),
            (['HNO2', 'HCOOH', 'CH3COOH', 'HCN'], 'By K<sub>a</sub>: 4.5 × 10<sup>−4</sup>, 1.8 × 10<sup>−4</sup>, 1.8 × 10<sup>−5</sup>, 4.9 × 10<sup>−10</sup>.'),
            (['HF', 'C6H5COOH', 'HOCl', 'C6H5OH'], 'By K<sub>a</sub>: 6.8 × 10<sup>−4</sup>, 6.3 × 10<sup>−5</sup>, 3.0 × 10<sup>−8</sup>, 1.3 × 10<sup>−10</sup>.'),
            (['H3PO4', 'H2PO4^-', 'HPO4^2-'], 'Successive K<sub>a</sub> values fall: 7.5 × 10<sup>−3</sup>, 6.2 × 10<sup>−8</sup>, 4.2 × 10<sup>−13</sup>.'),
            (['CCl3COOH', 'CH2ClCOOH', 'CH3COOH', 'C2H5OH'], 'Electron-withdrawing Cl strengthens the acid; ethanol is barely acidic.')]
    for items, e in sets:
        for _ in range(2): RANK.append(rank('acid', 'Order from strongest to weakest acid.', [cf(x) for x in items], e, r))
    bsets = [(['CH3NH2', 'NH3', 'C5H5N', 'C6H5NH2'], 'By K<sub>b</sub>: 4.4 × 10<sup>−4</sup>, 1.8 × 10<sup>−5</sup>, 1.7 × 10<sup>−9</sup>, 4.3 × 10<sup>−10</sup>.'),
             (['CN^-', 'OCl^-', 'CH3COO^-', 'F^-'], 'Conjugate bases of HCN, HOCl, CH<sub>3</sub>COOH and HF: the weaker the acid, the stronger the base.')]
    for items, e in bsets:
        for _ in range(2): RANK.append(rank('acid', 'Order from strongest to weakest base.', [cf(x) for x in items], e, r))
    for _ in range(40):
        kind = r.choice(['H', 'OH', 'sa', 'sb'])
        m = round(r.uniform(1, 9.9), 1); e = r.randint(-12, -1); c = m * 10 ** e
        if kind == 'H': v, pr, ex_ = p(c), '[H<sub>3</sub>O<sup>+</sup>] = %s M' % sig(c, 2), 'pH = −log(%s)' % sig(c, 2)
        elif kind == 'OH': v, pr, ex_ = 14 - p(c), '[OH<sup>−</sup>] = %s M' % sig(c, 2), 'pOH = %.2f, pH = 14.00 − pOH' % p(c)
        elif kind == 'sa':
            a = r.choice(SA); c = m * 10 ** r.randint(-4, -1); v, pr, ex_ = p(c), '%s M %s' % (sig(c, 2), cf(a)), 'strong acid: [H<sub>3</sub>O<sup>+</sup>] = %s M' % sig(c, 2)
        else:
            b, k = r.choice(SB); c = m * 10 ** r.randint(-4, -2); v, pr, ex_ = 14 - p(k * c), '%s M %s' % (sig(c, 2), cf(b)), '[OH<sup>−</sup>] = %d × %s M' % (k, sig(c, 2))
        DRILLS['ph'].append(drill('pH of ' + pr, ['%.3f' % v], ex_ + ' → pH %.2f.' % v, tol=0.006 / max(v, 0.3)))
_r()
