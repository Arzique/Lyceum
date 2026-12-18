from common import *
from chem import Z as ZT, NAME
import math, random

CH = dict(n=18, short='Nuclear', title='Nuclear Chemistry', color='#a3e635')

Z = dict(ZT); Z.update({'Ac': 89, 'Pa': 91, 'Np': 93, 'Am': 95, 'Tc': 43, 'Ce': 58, 'Nd': 60, 'Pm': 61, 'Sm': 62, 'Gd': 64, 'Tl': 81, 'Fr': 87})
SYMZ = {v: k for k, v in Z.items()}
PART = {'alpha': ('He', 4, 2, 'α'), 'beta': ('e', 0, -1, 'β⁻'), 'positron': ('e', 0, 1, 'β⁺'), 'neutron': ('n', 1, 0, 'n'), 'proton': ('H', 1, 1, 'p')}

def nuc(sym, A, z=None):
    if z is None: z = Z[sym]
    return '<span class="nuc"><i>%d</i><i>%s</i></span>%s' % (A, str(z).replace('-', '−'), sym)
def part(k):
    s, A, z, g = PART[k]
    return nuc(s, A, z) if k != 'proton' else nuc('H', 1, 1)

# (symbol, A, mode) mode in alpha, beta, positron, ec, gamma
DEC = [('U', 238, 'alpha'), ('Th', 234, 'beta'), ('Ra', 226, 'alpha'), ('C', 14, 'beta'), ('K', 40, 'beta'), ('K', 40, 'ec'), ('Co', 60, 'beta'), ('I', 131, 'beta'), ('Sr', 90, 'beta'),
       ('F', 18, 'positron'), ('C', 11, 'positron'), ('Na', 22, 'positron'), ('Po', 210, 'alpha'), ('Pu', 239, 'alpha'), ('Rn', 222, 'alpha'), ('Am', 241, 'alpha'), ('Be', 7, 'ec'),
       ('P', 32, 'beta'), ('H', 3, 'beta'), ('Fe', 55, 'ec'), ('Cs', 137, 'beta'), ('O', 15, 'positron'), ('Bi', 214, 'beta'), ('Pb', 210, 'beta'), ('Th', 232, 'alpha'), ('Ga', 67, 'ec')]
MODE = {'alpha': 'alpha decay', 'beta': 'beta decay', 'positron': 'positron emission', 'ec': 'electron capture'}
def daughter(sym, A, mode):
    z = Z[sym]
    if mode == 'alpha': return SYMZ[z - 2], A - 4
    if mode == 'beta': return SYMZ[z + 1], A
    return SYMZ[z - 1], A
# induced reactions: (reactants, products) as lists of (sym, A, z)
IND = [([('N', 14, 7), ('He', 4, 2)], [('O', 17, 8), ('H', 1, 1)]), ([('Be', 9, 4), ('He', 4, 2)], [('C', 12, 6), ('n', 1, 0)]),
       ([('Al', 27, 13), ('He', 4, 2)], [('P', 30, 15), ('n', 1, 0)]), ([('H', 2, 1), ('H', 3, 1)], [('He', 4, 2), ('n', 1, 0)]),
       ([('U', 235, 92), ('n', 1, 0)], [('Ba', 141, 56), ('Kr', 92, 36), ('n', 1, 0), ('n', 1, 0), ('n', 1, 0)]), ([('U', 235, 92), ('n', 1, 0)], [('Xe', 140, 54), ('Sr', 94, 38), ('n', 1, 0), ('n', 1, 0)]),
       ([('U', 238, 92), ('n', 1, 0)], [('U', 239, 92)]), ([('Co', 59, 27), ('n', 1, 0)], [('Co', 60, 27)]), ([('Mo', 98, 42), ('n', 1, 0)], [('Mo', 99, 42)]),
       ([('B', 10, 5), ('n', 1, 0)], [('Li', 7, 3), ('He', 4, 2)]), ([('Li', 6, 3), ('n', 1, 0)], [('H', 3, 1), ('He', 4, 2)]), ([('Pu', 239, 94), ('He', 4, 2)], [('Cm', 242, 96), ('n', 1, 0)])]
Z['Cm'] = 96; SYMZ[96] = 'Cm'
# nuclide atomic masses (u)
MASS = [('He', 4, 4.002603), ('Li', 7, 7.016003), ('C', 12, 12.000000), ('N', 14, 14.003074), ('O', 16, 15.994915), ('Ne', 20, 19.992440), ('Ca', 40, 39.962591),
        ('Fe', 56, 55.934937), ('Ni', 58, 57.935342), ('Zn', 64, 63.929142), ('Kr', 84, 83.911498), ('Ba', 138, 137.905247), ('Pb', 208, 207.976652), ('U', 235, 235.043930), ('U', 238, 238.050788)]
MH, MN = 1.007825, 1.008665
ISO = [('carbon-14', 5730, 'y'), ('tritium (H-3)', 12.3, 'y'), ('iodine-131', 8.02, 'd'), ('cobalt-60', 5.27, 'y'), ('strontium-90', 28.8, 'y'), ('phosphorus-32', 14.3, 'd'),
       ('technetium-99m', 6.01, 'h'), ('fluorine-18', 110, 'min'), ('radon-222', 3.82, 'd'), ('cesium-137', 30.2, 'y'), ('polonium-210', 138, 'd'), ('radium-226', 1600, 'y')]
UNIT = {'y': 'years', 'd': 'days', 'h': 'hours', 'min': 'minutes'}

def eq(re_, pr):
    f = lambda L: ' + '.join(nuc('e' if s == 'e' else s, A, z) if s != 'n' else nuc('n', 1, 0) for s, A, z in L)
    return f(re_) + ' → ' + f(pr)

def fig_band():
    p = Plot(70, 40, 300, 220, (0, 90), (0, 140))
    p.axes('protons (Z)', 'neutrons (N)', xt=(0, 20, 40, 60, 83), yt=(0, 20, 40, 60, 80, 100, 120, 140))
    p.poly([(0, 0), (90, 90)], '#94a3b8', 1.2, '5 4')
    band = lambda z: z * (1 + 0.0062 * z)
    up = [(z, band(z) * 1.07 + 1) for z in range(1, 84)]; lo = [(z, band(z) * 0.95 - 1) for z in range(83, 0, -1)]
    s = '<polygon points="%s" style="fill:rgba(163,230,53,.35);stroke:#a3e635;stroke-width:1"/>' % ' '.join('%.1f,%.1f' % (p.X(z), p.Y(n)) for z, n in up + lo)
    s = txt(20, 24, 'The band of stability', 'ti', 'start') + s + p.s
    s += txt(p.X(72), p.Y(58), 'N = Z', 'sm') + txt(p.X(60), p.Y(110), 'stable nuclei', 'sm', 'end')
    s += txt(400, 70, 'above the band (too many neutrons):', 'sm', 'start') + txt(400, 86, 'β⁻ decay converts n → p', 'sm', 'start')
    s += txt(400, 120, 'below the band (too few neutrons):', 'sm', 'start') + txt(400, 136, 'positron emission or electron capture', 'sm', 'start')
    s += txt(400, 170, 'Z > 83: no stable nuclei;', 'sm', 'start') + txt(400, 186, 'α decay lowers both Z and N', 'sm', 'start')
    s += txt(400, 220, 'light nuclei: N/Z ≈ 1; heavy: ≈ 1.5', 'sm', 'start')
    return svg(640, 300, 'Neutron number against proton number for stable nuclei', s)

def fig_be():
    p = Plot(70, 40, 480, 170, (0, 240), (0, 9.5))
    p.axes('mass number A', 'binding energy per nucleon (MeV)', xt=(0, 50, 100, 150, 200, 240), yt=(0, 2, 4, 6, 8))
    pts = [(2, 1.11), (3, 2.83), (4, 7.07), (6, 5.33), (7, 5.61), (9, 6.46), (12, 7.68), (14, 7.48), (16, 7.98), (20, 8.03), (24, 8.26), (28, 8.45), (32, 8.49), (40, 8.55), (48, 8.67), (56, 8.79), (62, 8.79),
           (80, 8.71), (100, 8.62), (120, 8.51), (140, 8.38), (160, 8.25), (180, 8.10), (200, 7.92), (208, 7.87), (235, 7.59), (238, 7.57)]
    p.poly(pts, '#a3e635', 2); p.dot(56, 8.79, '#fbbf24'); p.dot(4, 7.07, '#38bdf8'); p.dot(235, 7.59, '#fb7185')
    s = txt(20, 24, 'Binding energy per nucleon peaks near iron-56', 'ti', 'start') + p.s
    s += txt(p.X(56), p.Y(8.79) - 10, '⁵⁶Fe: most stable', 'sm') + txt(p.X(4), p.Y(7.07) - 12, '⁴He', 'sm') + txt(p.X(235), p.Y(7.59) - 10, '²³⁵U', 'sm')
    s += arrow(p.X(14), p.Y(3.0), p.X(50), p.Y(3.0), 'b2', '#38bdf8', 7) + txt(p.X(12), p.Y(3.0) + 18, 'fusion releases energy', 'sm', 'start')
    s += arrow(p.X(225), p.Y(3.0), p.X(150), p.Y(3.0), 'b2', '#fb7185', 7) + txt(p.X(188), p.Y(3.0) + 18, 'fission releases energy', 'sm')
    return svg(620, 250, 'Binding energy per nucleon against mass number', s)

def fig_decay():
    p = Plot(70, 40, 460, 160, (0, 5), (0, 100))
    p.axes('time (half-lives)', 'percent remaining', xt=(0, 1, 2, 3, 4, 5), yt=(0, 25, 50, 75, 100))
    p.curve(lambda t: 100 * 0.5 ** t, 0, 5, '#a3e635')
    for k in range(1, 5):
        v = 100 * 0.5 ** k; p.dot(k, v, '#fbbf24'); p.label(k, v, '%g%%' % v, 'sm', 'start', 6, -6)
    s = txt(20, 24, 'Radioactive decay is first order', 'ti', 'start') + p.s
    s += txt(p.X(2.6), p.Y(82), 'ln(N/N₀) = −kt,   k = 0.693/t½', 'sm', 'start')
    return svg(620, 245, 'Radioactive decay curve', s)

def fig_pen():
    s = txt(20, 22, 'Penetrating power of radiation', 'ti', 'start')
    for i, (lab, col) in enumerate([('α', '#fb7185'), ('β', '#38bdf8'), ('γ', '#fbbf24')]):
        y = 64 + i * 46
        s += txt(40, y + 5, lab, 'at') + circ(70, y, 7, col, 'none')
    s += rect(180, 40, 8, 150, '#e5e7eb', 'none', ' style="opacity:.6"') + txt(184, 210, 'paper', 'sm')
    s += rect(320, 40, 18, 150, '#94a3b8', 'none') + txt(329, 210, 'aluminum (mm)', 'sm')
    s += rect(470, 40, 46, 150, '#64748b', 'none') + txt(493, 210, 'lead (cm)', 'sm')
    s += arrow(80, 64, 176, 64, 'b2', '#fb7185', 7) + arrow(80, 110, 316, 110, 'b2', '#38bdf8', 7) + arrow(80, 156, 560, 156, 'b2', '#fbbf24', 7)
    s += txt(560, 146, 'mostly blocked', 'sm')
    s += txt(320, 236, 'α: most ionizing, least penetrating (dangerous if inhaled or swallowed); γ: least ionizing, most penetrating', 'sm')
    return svg(640, 248, 'Penetrating power of alpha, beta and gamma radiation', s)

def lesson():
    L = md('''
Chemistry usually leaves the nucleus alone; ordinary reactions only rearrange electrons. **Nuclear reactions** change the nucleus itself, turning one element into another and releasing energies about a million times larger per atom. This chapter covers radioactive decay and how to write nuclear equations, which nuclei are stable, decay kinetics and dating, the energy of nuclear binding, fission and fusion, and the effects and uses of radiation.

## 1. Nuclear notation and radioactive decay
A nuclide is written with its **mass number** A (protons + neutrons) as a superscript and **atomic number** Z as a subscript: <span class="nuc"><i>14</i><i>6</i></span>C has 6 protons and 8 neutrons. In a **nuclear equation**, the sums of A and of Z must be the same on both sides.
''')
    L += table(['Decay', 'Particle', 'Change in A', 'Change in Z', 'Example'], [
        ['alpha (α)', nuc('He', 4, 2) + ' (helium nucleus)', '−4', '−2', nuc('U', 238) + ' → ' + nuc('Th', 234) + ' + ' + nuc('He', 4, 2)],
        ['beta (β⁻)', nuc('e', 0, -1) + ' (electron)', '0', '+1', nuc('C', 14) + ' → ' + nuc('N', 14) + ' + ' + nuc('e', 0, -1)],
        ['positron (β⁺)', nuc('e', 0, 1), '0', '−1', nuc('F', 18) + ' → ' + nuc('O', 18) + ' + ' + nuc('e', 0, 1)],
        ['electron capture', nuc('e', 0, -1) + ' absorbed', '0', '−1', nuc('Be', 7) + ' + ' + nuc('e', 0, -1) + ' → ' + nuc('Li', 7)],
        ['gamma (γ)', 'high-energy photon', '0', '0', 'often follows other decays; <sup>99m</sup>Tc → <sup>99</sup>Tc + γ']])
    L += md('''
In β⁻ decay a neutron becomes a proton (n → p + e⁻); in positron emission and electron capture a proton becomes a neutron. Heavy nuclei often decay through a long **decay series**: <sup>238</sup>U reaches stable <sup>206</sup>Pb after 8 α and 6 β⁻ decays.

**Induced (transmutation) reactions** bombard a nucleus with a particle: Rutherford's first, <span class="nuc"><i>14</i><i>7</i></span>N + <span class="nuc"><i>4</i><i>2</i></span>He → <span class="nuc"><i>17</i><i>8</i></span>O + <span class="nuc"><i>1</i><i>1</i></span>H, and the synthesis of every element beyond uranium.

## 2. Nuclear stability
Protons repel each other; the **strong nuclear force**, acting between all nucleons at very short range, holds the nucleus together, and neutrons add strong force without adding repulsion. Stable light nuclei have N ≈ Z; heavier ones need relatively more neutrons (N/Z ≈ 1.5 near lead). No nucleus with Z > 83 is stable. Nuclei with even numbers of protons and neutrons, and with **magic numbers** (2, 8, 20, 28, 50, 82, 126), are especially stable.
''')
    L += fig(fig_band(), '**Figure 1.** Stable nuclei lie in a narrow band that curves above the N = Z line. A nucleus off the band decays in the direction that brings it back.')
    L += md('''
## 3. Rates of decay and dating
Radioactive decay is first order: each nucleus has a fixed probability of decaying per unit time, regardless of temperature, pressure or chemical form. **Activity** (decays per second, A = kN) is proportional to the number of radioactive nuclei.

<p class="mono" style="text-align:center">ln(N/N<sub>0</sub>) = −kt    t<sub>½</sub> = 0.693/k    N = N<sub>0</sub>(½)<sup>t/t½</sup></p>
''')
    L += fig(fig_decay(), '**Figure 2.** After each half-life, half of what remains decays: 50%, 25%, 12.5%, 6.25%...')
    L += md('''
**Radiocarbon dating**: cosmic rays keep the <sup>14</sup>C/<sup>12</sup>C ratio in living things constant; after death <sup>14</sup>C decays (t_{½} = 5730 y) and the ratio falls, so measuring it gives the age of wood, bone or cloth up to about 50,000 years. For rocks, <sup>238</sup>U → <sup>206</sup>Pb (t_{½} = 4.47 × 10^{9} y) and <sup>40</sup>K → <sup>40</sup>Ar are used; the ratio of daughter to parent gives the age.

## 4. Energy in nuclear reactions
A nucleus weighs **less** than its separate protons and neutrons. This **mass defect** Δm is the mass equivalent of the **binding energy**, the energy needed to pull the nucleus apart, through Einstein's relation

<p class="mono" style="text-align:center">E = Δm c<sup>2</sup>    (1 u ↔ 931.5 MeV; 1 kg ↔ 8.99 × 10<sup>16</sup> J)</p>

Use atomic masses with the mass of the hydrogen atom (1.007825 u) for each proton, so the electrons cancel, and 1.008665 u per neutron. Dividing by A gives the binding energy per nucleon, a measure of stability.
''')
    L += fig(fig_be(), '**Figure 3.** Nuclei near iron are most tightly bound. Splitting heavy nuclei or joining light ones moves toward the peak and releases energy.')
    L += md('''
**Fission**: a slow neutron splits <sup>235</sup>U into two mid-sized nuclei and 2–3 neutrons, releasing about 200 MeV. The neutrons can split more nuclei, a **chain reaction**; a **critical mass** is needed to sustain it. Reactors control the rate with **control rods** (cadmium or boron, which absorb neutrons) and a **moderator** (water or graphite) that slows neutrons; the heat makes steam to turn turbines. The products are radioactive waste that must be stored for a long time.

**Fusion** joins light nuclei, <sup>2</sup>H + <sup>3</sup>H → <sup>4</sup>He + n, releasing even more energy per gram. It powers the Sun but requires temperatures of about 10^{8} K to overcome the repulsion between nuclei, which is why controlled fusion power remains experimental.

## 5. Radiation and its uses
Radiation from nuclear decay is **ionizing**: it knocks electrons off molecules, producing reactive ions and radicals that damage DNA. Alpha particles ionize most but travel only a few centimeters in air and are stopped by paper or skin; they are dangerous mainly inside the body (radon gas, <sup>210</sup>Po). Beta particles penetrate a few millimeters of tissue; gamma rays pass through the body and need lead or concrete shielding.
''')
    L += fig(fig_pen(), '**Figure 4.** Shielding needed to stop each kind of radiation.')
    L += md('''
**Units.** Activity: becquerel (Bq, 1 decay/s) and curie (Ci, 3.7 × 10^{10} Bq). Absorbed dose: gray (Gy, 1 J/kg) and rad (0.01 Gy). Biological effect: sievert (Sv) and rem, which weight the dose by the type of radiation (α counts about 20 times as much as β or γ). A typical background dose is about 3 mSv per year.

**Uses.** Medical imaging with <sup>99m</sup>Tc (γ emitter, 6-hour half-life) and PET scans with <sup>18</sup>F positron emitters; cancer therapy with <sup>60</sup>Co gamma rays or targeted <sup>131</sup>I for thyroid cancer; smoke detectors (<sup>241</sup>Am); tracers that follow atoms through chemical and biological pathways; food irradiation; and dating.
''')
    ex_reset()
    L += ex('Completing a nuclear equation', 'Write the product of the β⁻ decay of strontium-90.', 'Z rises by 1 (38 → 39, yttrium), A stays 90: ' + nuc('Sr', 90) + ' → ' + nuc('Y', 90) + ' + ' + nuc('e', 0, -1) + '.')
    L += ex('Half-life', 'Iodine-131 has t_{½} = 8.02 d. What fraction of a dose remains after 30.0 days?', 'k = 0.693/8.02 = 0.0864 d^{−1}; N/N_{0} = e^{−0.0864 × 30.0} = **0.0749** (7.5%).')
    L += ex('Radiocarbon age', 'A wooden tool has 62.0% of the <sup>14</sup>C activity of living wood. How old is it?', 't = ln(1/0.620)/k = 0.478/(1.21 × 10^{−4} y^{−1}) = **3.95 × 10^{3} years**.')
    L += ex('Binding energy', 'Find the binding energy per nucleon of <sup>4</sup>He (atomic mass 4.002603 u).',
            'Δm = 2(1.007825) + 2(1.008665) − 4.002603 = 0.030377 u. E = 0.030377 × 931.5 = 28.30 MeV; per nucleon **7.07 MeV**.')
    L += md('''
## 6. Common mistakes
- Balancing only A or only Z. Check both sums.
- Confusing β⁻ (Z up by 1) with positron emission (Z down by 1).
- Thinking half-life depends on the starting amount or on temperature.
- Using the mass of a proton (1.007276 u) with atomic masses; use the hydrogen atom, 1.007825 u.
- Forgetting to convert u to kg (1.6605 × 10^{−27} kg) or using c in km/s.
- Assuming the most penetrating radiation is the most damaging inside the body; α is far worse once ingested.

## 7. Check yourself
- What particle is emitted when <sup>234</sup>Th becomes <sup>234</sup>Pa?
- <sup>8</sup>B has too few neutrons. How is it likely to decay?
- What fraction of a sample remains after five half-lives?
- Why do both fission of uranium and fusion of hydrogen release energy?
- Which is more hazardous outside the body, an α or a γ source?

## Summary
- Nuclear equations conserve A and Z. α: A−4, Z−2; β⁻: Z+1; β⁺ and EC: Z−1; γ: no change.
- Stability band: N/Z ≈ 1 for light nuclei, rising to 1.5; Z > 83 unstable. Above the band β⁻; below β⁺/EC.
- Decay is first order: t_{½} = 0.693/k; dating with <sup>14</sup>C and U/Pb.
- Mass defect → binding energy, E = Δmc^{2}; peak near <sup>56</sup>Fe; fission and fusion both release energy.
- Radiation: α stopped by paper, β by aluminum, γ by lead; units Bq, Gy, Sv.
''')
    return L

CARDS = [
    ('Alpha decay', 'Emits <sup>4</sup>He: A − 4, Z − 2'),
    ('Beta (β⁻) decay', 'Neutron → proton + electron: A same, Z + 1'),
    ('Positron emission', 'Proton → neutron + positron: A same, Z − 1'),
    ('Electron capture', 'Nucleus absorbs an inner electron: A same, Z − 1'),
    ('Gamma emission', 'High-energy photon; A and Z unchanged'),
    ('Nucleus above the band of stability', 'Too many neutrons: β⁻ decay'),
    ('Nucleus below the band of stability', 'Too few neutrons: positron emission or electron capture'),
    ('Half-life (first order)', 't<sub>½</sub> = 0.693/k; independent of amount and temperature'),
    ('Carbon-14 half-life', '5730 years'),
    ('Mass–energy conversion', 'E = Δmc<sup>2</sup>; 1 u = 931.5 MeV'),
    ('Most stable nucleus (per nucleon)', 'Iron-56 (≈ 8.8 MeV per nucleon)'),
    ('Penetrating power', 'α < β < γ (paper, aluminum, lead)'),
    ('Units of radiation', 'Bq (decays/s), Gy (J/kg absorbed), Sv (biological effect)'),
    ('Fission vs fusion', 'Fission splits heavy nuclei; fusion joins light nuclei; both move toward Fe'),
]

def bank(B, n):
    def decay(r):
        sym, A, mode = r.choice(DEC); ds, dA = daughter(sym, A, mode)
        kind = r.choice(['prod', 'prod', 'mode'])
        if kind == 'prod':
            right = nuc(ds, dA)
            cands = set()
            for m in ('alpha', 'beta', 'positron'):
                try: cands.add(nuc(*daughter(sym, A, m)))
                except KeyError: pass
            if Z[sym] + 2 in SYMZ: cands.add(nuc(SYMZ[Z[sym] + 2], A + 4))
            cands.add(nuc(sym, A - 1))
            cands = sorted(cands)
            return mc('What nuclide forms when %s undergoes %s?' % (nuc(sym, A), MODE[mode]), right, [c for c in cands if c != right][:3],
                      {'alpha': 'Lose <sup>4</sup><sub>2</sub>He: A − 4, Z − 2.', 'beta': 'A neutron becomes a proton: Z + 1.', 'positron': 'A proton becomes a neutron: Z − 1.', 'ec': 'The captured electron turns a proton into a neutron: Z − 1.'}[mode] + ' Product: %s (%s).' % (right, NAME.get(ds, ds)))
        right = MODE[mode]
        if mode == 'ec':
            alt = ['alpha decay', 'beta decay', 'gamma emission']
            return mc('%s → %s. What type of decay is this (no particle is emitted, and an inner electron is absorbed)?' % (nuc(sym, A), nuc(ds, dA)), right, alt, 'Z drops by 1 with no particle emitted: electron capture.')
        return mc('%s → %s + ?. What type of decay is this?' % (nuc(sym, A), nuc(ds, dA)), right, [m for m in ['alpha decay', 'beta decay', 'positron emission', 'gamma emission'] if m != right], 'A changes by %d and Z by %+d.' % (dA - A, Z[ds] - Z[sym]))
    B.add('g18_decay', n, 'Types of radioactive decay', decay, 50)['rush'] = True

    def missing(r):
        re_, pr = r.choice(IND)
        allp = [(i, x) for i, x in enumerate(pr)]
        i, (s, A, z) = r.choice(allp)
        shown = pr[:i] + [('?', 0, 0)] + pr[i + 1:]
        def fmt(L): return ' + '.join('?' if s_ == '?' else nuc(s_ if s_ != 'n' else 'n', A_, z_) for s_, A_, z_ in L)
        right = nuc(s, A, z)
        cands = [nuc('n', 1, 0), nuc('H', 1, 1), nuc('He', 4, 2), nuc('e', 0, -1), nuc('e', 0, 1)]
        if s not in ('n', 'H', 'He', 'e'):
            cands = [nuc(s, A + 1, z), nuc(SYMZ.get(z + 1, s), A, z + 1), nuc(SYMZ.get(z - 1, s), A - 1, z - 1)]
        return mc('Complete the nuclear equation: %s → %s' % (fmt(re_), fmt(shown)), right, [c for c in cands if c != right][:3],
                  'Sum of A: %d; sum of Z: %d on both sides. The missing species is %s.' % (sum(x[1] for x in re_), sum(x[2] for x in re_), right))
    B.add('g18_missing', n, 'Balancing nuclear equations', missing, 30)

    STAB = [('C', 14, 'β⁻ decay'), ('C', 11, 'positron emission or electron capture'), ('N', 16, 'β⁻ decay'), ('O', 15, 'positron emission or electron capture'), ('Na', 24, 'β⁻ decay'), ('Na', 21, 'positron emission or electron capture'),
            ('U', 238, 'alpha decay'), ('Ra', 226, 'alpha decay'), ('I', 131, 'β⁻ decay'), ('Fe', 52, 'positron emission or electron capture'), ('Co', 60, 'β⁻ decay'), ('Po', 210, 'alpha decay'), ('B', 8, 'positron emission or electron capture'), ('H', 3, 'β⁻ decay'), ('Th', 232, 'alpha decay'), ('Cu', 66, 'β⁻ decay')]
    def stab(r):
        sym, A, right = r.choice(STAB); z = Z[sym]; nn = A - z
        why = 'Z = %d, N = %d (N/Z = %.2f). ' % (z, nn, nn / z) + ('Z > 83: α decay reduces size.' if right == 'alpha decay' else 'Too many neutrons for its Z: β⁻ converts n → p.' if right == 'β⁻ decay' else 'Too few neutrons: positron emission or electron capture converts p → n.')
        return mc('Predict the most likely decay mode of %s.' % nuc(sym, A), right, [x for x in ['β⁻ decay', 'positron emission or electron capture', 'alpha decay', 'it is stable'] if x != right], why)
    B.add('g18_stab', n, 'Nuclear stability', stab, 16)

    def half(r):
        nm, th, u = r.choice(ISO); k = math.log(2) / th; kind = r.choice(['frac', 'time', 'mass', 'thalf', 'nhalf'])
        if kind == 'nhalf':
            m = r.choice([2, 3, 4, 5, 6]); g = r.choice([16.0, 32.0, 64.0, 80.0, 100.0, 200.0])
            return fill('%s has a half-life of %g %s. How many grams of a %g g sample remain after %g %s?' % (nm.capitalize(), th, UNIT[u], g, m * th, UNIT[u]), [repr(g / 2 ** m)], '%d half-lives: %g × (½)<sup>%d</sup> = %s g.' % (m, g, m, sigp(g / 2 ** m, 3)), tol=0.01)
        if kind == 'frac':
            t = round(th * r.uniform(0.3, 6), 1); v = 100 * math.exp(-k * t)
            return fill('%s has t<sub>½</sub> = %g %s. What percent of a sample remains after %g %s?' % (nm.capitalize(), th, UNIT[u], t, UNIT[u]), [repr(v)], 'k = 0.693/%g = %s; N/N<sub>0</sub> = e<sup>−kt</sup> = %s%%.' % (th, sig(k, 3), sig(v, 3)), tol=0.01)
        if kind == 'time':
            pct = r.choice([90, 75, 60, 40, 25, 20, 10, 5, 1]); v = math.log(100 / pct) / k
            return fill('How long (%s) until only %d%% of a sample of %s (t<sub>½</sub> = %g %s) remains?' % (UNIT[u], pct, nm, th, UNIT[u]), [repr(v)], 't = ln(100/%d)/k = %s %s.' % (pct, sig(v, 3), UNIT[u]), tol=0.01)
        if kind == 'mass':
            g = round(r.uniform(1, 100), 1); t = round(th * r.uniform(0.3, 4), 1); v = g * math.exp(-k * t)
            return fill('A %.1f mg sample of %s (t<sub>½</sub> = %g %s) decays for %g %s. How many mg remain?' % (g, nm, th, UNIT[u], t, UNIT[u]), [repr(v)], 'm = %.1f × (½)<sup>%g/%g</sup> = %s mg.' % (g, t, th, sig(v, 3)), tol=0.01)
        t = round(r.uniform(1, 50), 1); f_ = round(r.uniform(0.1, 0.9), 3); v = t * math.log(2) / math.log(1 / f_)
        return fill('The activity of a radioactive sample falls to %.1f%% of its initial value in %.1f h. What is the half-life (h)?' % (f_ * 100, t), [repr(v)], 'k = ln(1/%s)/%.1f; t<sub>½</sub> = 0.693/k = %s h.' % (sigp(f_, 3), t, sig(v, 3)), tol=0.01)
    B.add('g18_half', n, 'Half-life calculations', half, 60)['rush'] = True

    def dating(r):
        if r.random() < .6:
            pct = round(r.uniform(5, 95), 1); v = math.log(100 / pct) * 5730 / math.log(2)
            return fill('A sample has %.1f%% of the <sup>14</sup>C activity of living tissue (t<sub>½</sub> = 5730 y). How old is it (years)?' % pct, [repr(v)], 't = (5730/0.693) ln(100/%.1f) = %s years.' % (pct, sig(v, 3)), tol=0.01)
        ratio = round(r.uniform(0.05, 1.2), 3); v = math.log(1 + ratio) * 4.47e9 / math.log(2)
        return fill('A rock contains %s mol of <sup>206</sup>Pb for every mole of <sup>238</sup>U (t<sub>½</sub> = 4.47 × 10<sup>9</sup> y). Assuming all the lead came from uranium decay, how old is the rock (years)?' % sigp(ratio, 3), [repr(v)],
                    'N<sub>0</sub>/N = 1 + %s; t = (4.47 × 10<sup>9</sup>/0.693) ln(%s) = %s y.' % (sigp(ratio, 3), sigp(1 + ratio, 4), sig(v, 3)), tol=0.01)
    B.add('g18_dating', n, 'Radiometric dating', dating, 40)

    def be(r):
        sym, A, m = r.choice(MASS); z = Z[sym]; nn = A - z; dm = z * MH + nn * MN - m; E = dm * 931.494
        kind = r.choice(['dm', 'E', 'per'])
        if kind == 'dm':
            return fill('Calculate the mass defect (u) of %s (atomic mass %.6f u). Use 1.007825 u for <sup>1</sup>H and 1.008665 u for a neutron.' % (nuc(sym, A), m), [repr(dm)], 'Δm = %d(1.007825) + %d(1.008665) − %.6f = %s u.' % (z, nn, m, sigp(dm, 4)), tol=0.002)
        if kind == 'E':
            return fill('What is the total binding energy (MeV) of %s (atomic mass %.6f u)? (1 u = 931.5 MeV; <sup>1</sup>H 1.007825 u, n 1.008665 u)' % (nuc(sym, A), m), [repr(E)], 'Δm = %s u; E = Δm × 931.5 = %s MeV.' % (sigp(dm, 4), sig(E, 4)), tol=0.003)
        return fill('What is the binding energy per nucleon (MeV) of %s (atomic mass %.6f u)? (1 u = 931.5 MeV; <sup>1</sup>H 1.007825 u, n 1.008665 u)' % (nuc(sym, A), m), [repr(E / A)], 'Δm = %s u; E = %s MeV; ÷ %d = %s MeV per nucleon.' % (sigp(dm, 4), sig(E, 4), A, sig(E / A, 3)), tol=0.003)
    B.add('g18_be', n, 'Mass defect and binding energy', be, 45, lv=2)

    def energy(r):
        kind = r.choice(['kg', 'mol', 'g'])
        if kind == 'g':
            g = round(r.uniform(0.001, 1), 3); v = g / 1000 * 2.998e8 ** 2
            return fill('How much energy (J) is equivalent to %s g of mass? (c = 3.00 × 10<sup>8</sup> m/s)' % sigp(g, 3), [repr(v)], 'E = mc<sup>2</sup> = %s kg × (3.00 × 10<sup>8</sup>)<sup>2</sup> = %s J.' % (sig(g / 1000, 3), sig(v, 3)), tol=0.01)
        dm = round(r.uniform(0.0005, 0.25), 4)
        if kind == 'mol':
            v = dm / 1000 * 2.998e8 ** 2 / 1000
            return fill('A nuclear reaction loses %s g of mass per mole of reaction. How much energy (kJ/mol) is released?' % sigp(dm, 3), [repr(v)], 'E = (%s × 10<sup>−3</sup> kg)(2.998 × 10<sup>8</sup> m/s)<sup>2</sup> = %s kJ/mol, millions of times a chemical reaction.' % (sigp(dm, 3), sig(v, 3)), tol=0.01)
        v = dm * 931.494
        return fill('The products of a nuclear reaction are %s u lighter than the reactants. How much energy (MeV) is released per reaction?' % sigp(dm, 3), [repr(v)], 'E = %s u × 931.5 MeV/u = %s MeV.' % (sigp(dm, 3), sig(v, 3)), tol=0.01)
    B.add('g18_energy', n, 'Mass–energy conversion', energy, 40)

    CQ = [('Which radiation is stopped by a sheet of paper?', 'alpha particles', ['beta particles', 'gamma rays', 'neutrons'], 'α particles are heavy and doubly charged, so they lose energy quickly.'),
          ('In a nuclear reactor, control rods', 'absorb neutrons to slow the chain reaction', ['speed up neutrons', 'provide the fuel', 'cool the core directly'], 'Cd or B rods capture neutrons.'),
          ('The moderator in a reactor', 'slows neutrons so they can be captured by <sup>235</sup>U', ['absorbs all neutrons', 'is the fuel', 'shields gamma rays'], 'Slow neutrons are more likely to cause fission.'),
          ('Fusion is hard to achieve on Earth because', 'nuclei must be heated to about 10<sup>8</sup> K to overcome their repulsion', ['it releases too little energy', 'it needs heavy nuclei', 'it produces long-lived waste'], 'Positive nuclei repel strongly at short range.'),
          ('The unit that accounts for the biological effect of different radiation types is the', 'sievert', ['becquerel', 'gray', 'curie'], 'Sv = Gy × a weighting factor (α ≈ 20).'),
          ('Why is <sup>99m</sup>Tc widely used for medical imaging?', 'It emits only γ rays and has a short (6 h) half-life', ['It emits α particles', 'It has a very long half-life', 'It is not radioactive'], 'γ rays escape the body for imaging; the short half-life limits the dose.'),
          ('Changing the temperature of a radioactive sample', 'does not change its half-life', ['shortens its half-life', 'lengthens its half-life', 'stops the decay'], 'Nuclear decay is independent of chemical and physical conditions.'),
          ('Why is radon in basements a health concern?', 'it is an α emitter that can be inhaled', ['it is a strong γ emitter', 'it is a fission fuel', 'it absorbs oxygen'], 'α particles cause severe damage inside the lungs.'),
          ('A chain reaction requires', 'at least a critical mass of fissionable material', ['a magnetic field', 'a moderator only', 'temperatures of 10<sup>8</sup> K'], 'Enough neutrons must cause further fissions before escaping.')]
    def concept(r):
        s_, a, w, e = r.choice(CQ); return mc(s_, a, w, e)
    B.add('g18_concept', n, 'Nuclear chemistry: concepts', concept, 12)

RANK = []
def _r():
    r = random.Random(181)
    for _ in range(3): RANK.append(rank('misc', 'Order by penetrating power, greatest first.', ['γ rays', 'β particles', 'α particles'], 'γ needs lead; β is stopped by aluminum; α by paper.', r))
    for _ in range(3): RANK.append(rank('misc', 'Order by ionizing power, greatest first.', ['α particles', 'β particles', 'γ rays'], 'Heavier, more highly charged particles ionize more along a shorter path.', r))
    for _ in range(5):
        three = r.sample([('<sup>56</sup>Fe', 8.79), ('<sup>4</sup>He', 7.07), ('<sup>235</sup>U', 7.59), ('<sup>12</sup>C', 7.68), ('<sup>2</sup>H', 1.11), ('<sup>208</sup>Pb', 7.87), ('<sup>7</sup>Li', 5.61)], 4)
        o = sorted(three, key=lambda x: -x[1])
        RANK.append(rank('misc', 'Order by binding energy per nucleon, highest first.', [x[0] for x in o], ', '.join('%s %.2f MeV' % x for x in o) + '.', r))
_r()
