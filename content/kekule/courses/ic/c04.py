import math, random
from common import md, fig, ex, table, txt, ln, svg, arrow, circ, rect, Plot, bars, mc, fill, multi, match, num_choices, rank, drill, COL
from icfig import level, orb, tie

CH = dict(n=4, short='Acids & Bases', title='Acids, Bases and Hard–Soft Theory', color='#34d399')

# ---------- data ----------
# acid, conjugate base, pKa, terminal oxygens p, note
OXO = [('HClO_{4}', 'ClO_{4}^{−}', -8, 3, 'perchloric acid'), ('H_{2}SO_{4}', 'HSO_{4}^{−}', -3, 2, 'sulfuric acid'),
       ('HNO_{3}', 'NO_{3}^{−}', -1.4, 2, 'nitric acid'), ('HClO_{3}', 'ClO_{3}^{−}', -1, 2, 'chloric acid'),
       ('H_{2}SO_{3}', 'HSO_{3}^{−}', 1.8, 1, 'sulfurous acid'), ('HClO_{2}', 'ClO_{2}^{−}', 2.0, 1, 'chlorous acid'),
       ('H_{3}PO_{4}', 'H_{2}PO_{4}^{−}', 2.1, 1, 'phosphoric acid'), ('H_{3}AsO_{4}', 'H_{2}AsO_{4}^{−}', 2.2, 1, 'arsenic acid'),
       ('H_{2}SeO_{3}', 'HSeO_{3}^{−}', 2.6, 1, 'selenous acid'), ('HNO_{2}', 'NO_{2}^{−}', 3.3, 1, 'nitrous acid'),
       ('H_{2}CO_{3}', 'HCO_{3}^{−}', 3.6, 1, 'carbonic acid (true value)'), ('H_{3}PO_{3}', 'H_{2}PO_{3}^{−}', 1.5, 1, 'phosphorous acid, which has a P–H bond'),
       ('HClO', 'ClO^{−}', 7.5, 0, 'hypochlorous acid'), ('HBrO', 'BrO^{−}', 8.7, 0, 'hypobromous acid'),
       ('HIO', 'IO^{−}', 10.6, 0, 'hypoiodous acid'), ('H_{3}BO_{3}', 'B(OH)_{4}^{−}', 9.2, 0, 'boric acid, which acts as a Lewis acid toward water'),
       ('H_{4}SiO_{4}', 'H_{3}SiO_{4}^{−}', 9.9, 0, 'silicic acid'), ('H_{6}TeO_{6}', 'H_{5}TeO_{6}^{−}', 7.7, 0, 'telluric acid')]

AQUA = [('Na^{+}', 14.5, 1, 102), ('Li^{+}', 13.6, 1, 76), ('K^{+}', 14.5, 1, 138), ('Ca^{2+}', 12.7, 2, 100),
        ('Mg^{2+}', 11.4, 2, 72), ('Mn^{2+}', 10.6, 2, 83), ('Ni^{2+}', 9.9, 2, 69), ('Co^{2+}', 9.7, 2, 75),
        ('Fe^{2+}', 9.5, 2, 78), ('Zn^{2+}', 9.0, 2, 74), ('Cu^{2+}', 8.0, 2, 73), ('La^{3+}', 8.5, 3, 103),
        ('Be^{2+}', 5.7, 2, 45), ('Y^{3+}', 7.7, 3, 90), ('Sc^{3+}', 4.3, 3, 75), ('Al^{3+}', 5.0, 3, 54),
        ('Cr^{3+}', 4.0, 3, 62), ('Hg^{2+}', 3.4, 2, 102), ('Fe^{3+}', 2.2, 3, 65), ('Th^{4+}', 3.2, 4, 94), ('Zr^{4+}', 0.2, 4, 72)]

HARD_A = ['H^{+}', 'Li^{+}', 'Na^{+}', 'K^{+}', 'Mg^{2+}', 'Ca^{2+}', 'Al^{3+}', 'Cr^{3+}', 'Fe^{3+}', 'Co^{3+}', 'Ti^{4+}',
          'BF_{3}', 'AlCl_{3}', 'SO_{3}', 'CO_{2}', 'Be^{2+}', 'Sc^{3+}', 'La^{3+}', 'Zr^{4+}', 'UO_{2}^{2+}', 'Si^{4+}']
SOFT_A = ['Cu^{+}', 'Ag^{+}', 'Au^{+}', 'Hg^{2+}', 'Hg_{2}^{2+}', 'Cd^{2+}', 'Pd^{2+}', 'Pt^{2+}', 'Tl^{+}', 'BH_{3}', 'I_{2}', 'Br_{2}']
BORD_A = ['Fe^{2+}', 'Co^{2+}', 'Ni^{2+}', 'Cu^{2+}', 'Zn^{2+}', 'Pb^{2+}', 'Sn^{2+}', 'Bi^{3+}', 'Rh^{3+}', 'SO_{2}', 'B(CH_{3})_{3}']
HARD_B = ['F^{−}', 'OH^{−}', 'O^{2−}', 'H_{2}O', 'NH_{3}', 'NO_{3}^{−}', 'CO_{3}^{2−}', 'SO_{4}^{2−}', 'PO_{4}^{3−}',
          'ClO_{4}^{−}', 'CH_{3}CO_{2}^{−}', 'RO^{−}', 'R_{2}O', 'Cl^{−}']
SOFT_B = ['I^{−}', 'H^{−}', 'CN^{−}', 'CO', 'S^{2−}', 'RS^{−}', 'R_{3}P', 'R_{2}S', 'SCN^{−} (through S)', 'C_{2}H_{4}', 'C_{6}H_{6}', 'R_{3}As']
BORD_B = ['Br^{−}', 'NO_{2}^{−}', 'N_{3}^{−}', 'SO_{3}^{2−}', 'pyridine', 'aniline', 'N_{2}']

AUTO = [('water', '2 H_{2}O ⇌ H_{3}O^{+} + OH^{−}', 'H_{3}O^{+}', 'OH^{−}'),
        ('liquid ammonia', '2 NH_{3} ⇌ NH_{4}^{+} + NH_{2}^{−}', 'NH_{4}^{+}', 'NH_{2}^{−}'),
        ('pure sulfuric acid', '2 H_{2}SO_{4} ⇌ H_{3}SO_{4}^{+} + HSO_{4}^{−}', 'H_{3}SO_{4}^{+}', 'HSO_{4}^{−}'),
        ('liquid hydrogen fluoride', '3 HF ⇌ H_{2}F^{+} + HF_{2}^{−}', 'H_{2}F^{+}', 'HF_{2}^{−}'),
        ('bromine trifluoride', '2 BrF_{3} ⇌ BrF_{2}^{+} + BrF_{4}^{−}', 'BrF_{2}^{+}', 'BrF_{4}^{−}'),
        ('dinitrogen tetroxide', 'N_{2}O_{4} ⇌ NO^{+} + NO_{3}^{−}', 'NO^{+}', 'NO_{3}^{−}'),
        ('acetic acid', '2 CH_{3}COOH ⇌ CH_{3}COOH_{2}^{+} + CH_{3}COO^{−}', 'CH_{3}COOH_{2}^{+}', 'CH_{3}COO^{−}')]

CONJ = [('HCl', 'Cl^{−}'), ('H_{2}SO_{4}', 'HSO_{4}^{−}'), ('HSO_{4}^{−}', 'SO_{4}^{2−}'), ('H_{3}O^{+}', 'H_{2}O'),
        ('H_{2}O', 'OH^{−}'), ('NH_{4}^{+}', 'NH_{3}'), ('NH_{3}', 'NH_{2}^{−}'), ('H_{2}CO_{3}', 'HCO_{3}^{−}'),
        ('HCO_{3}^{−}', 'CO_{3}^{2−}'), ('H_{3}PO_{4}', 'H_{2}PO_{4}^{−}'), ('H_{2}PO_{4}^{−}', 'HPO_{4}^{2−}'),
        ('HPO_{4}^{2−}', 'PO_{4}^{3−}'), ('HF', 'F^{−}'), ('HCN', 'CN^{−}'), ('[Fe(H_{2}O)_{6}]^{3+}', '[Fe(H_{2}O)_{5}(OH)]^{2+}'),
        ('[Al(H_{2}O)_{6}]^{3+}', '[Al(H_{2}O)_{5}(OH)]^{2+}'), ('HS^{−}', 'S^{2−}'), ('H_{2}S', 'HS^{−}'),
        ('CH_{3}COOH', 'CH_{3}COO^{−}'), ('HNO_{2}', 'NO_{2}^{−}'), ('HClO_{4}', 'ClO_{4}^{−}'), ('H_{2}SO_{3}', 'HSO_{3}^{−}')]

ADDUCT = [('BF_{3} + NH_{3} → F_{3}B–NH_{3}', 'BF_{3}', 'NH_{3}', 'Boron has an empty 2p orbital; nitrogen supplies the lone pair.'),
          ('AlCl_{3} + Cl^{−} → AlCl_{4}^{−}', 'AlCl_{3}', 'Cl^{−}', 'Aluminium completes its octet by accepting a chloride lone pair.'),
          ('SbF_{5} + F^{−} → SbF_{6}^{−}', 'SbF_{5}', 'F^{−}', 'This is the step that makes HF/SbF_{5} a superacid.'),
          ('BH_{3} + CO → H_{3}B–CO', 'BH_{3}', 'CO', 'Carbon monoxide donates from its carbon-based HOMO.'),
          ('Ag^{+} + 2 NH_{3} → [Ag(NH_{3})_{2}]^{+}', 'Ag^{+}', 'NH_{3}', 'Every metal–ligand bond is a Lewis acid–base interaction.'),
          ('SO_{3} + H_{2}O → H_{2}SO_{4}', 'SO_{3}', 'H_{2}O', 'Water attacks the electron-poor sulfur.'),
          ('CO_{2} + OH^{−} → HCO_{3}^{−}', 'CO_{2}', 'OH^{−}', 'Hydroxide attacks the carbon, the classic first step of carbonate chemistry.'),
          ('SiF_{4} + 2 F^{−} → SiF_{6}^{2−}', 'SiF_{4}', 'F^{−}', 'Silicon expands its coordination number to six.'),
          ('I_{2} + I^{−} → I_{3}^{−}', 'I_{2}', 'I^{−}', 'A soft acid and a soft base; the σ* of I_{2} is the acceptor orbital.'),
          ('Fe^{3+} + 6 CN^{−} → [Fe(CN)_{6}]^{3−}', 'Fe^{3+}', 'CN^{−}', 'A metal ion is always the Lewis acid in a complex.'),
          ('PF_{5} + F^{−} → PF_{6}^{−}', 'PF_{5}', 'F^{−}', 'Fluoride adds to give an octahedral anion.'),
          ('B(OH)_{3} + H_{2}O → B(OH)_{4}^{−} + H^{+}', 'B(OH)_{3}', 'H_{2}O', 'Boric acid is a Lewis acid, not a proton donor: it takes OH^{−} from water.')]

OXIDES = [('Na_{2}O', 'basic'), ('MgO', 'basic'), ('CaO', 'basic'), ('K_{2}O', 'basic'), ('BaO', 'basic'),
          ('Al_{2}O_{3}', 'amphoteric'), ('ZnO', 'amphoteric'), ('PbO', 'amphoteric'), ('SnO_{2}', 'amphoteric'),
          ('Cr_{2}O_{3}', 'amphoteric'), ('BeO', 'amphoteric'), ('Ga_{2}O_{3}', 'amphoteric'),
          ('SO_{3}', 'acidic'), ('CO_{2}', 'acidic'), ('P_{4}O_{10}', 'acidic'), ('N_{2}O_{5}', 'acidic'),
          ('Cl_{2}O_{7}', 'acidic'), ('SiO_{2}', 'acidic'), ('CrO_{3}', 'acidic'), ('Mn_{2}O_{7}', 'acidic')]

# ---------- figures ----------
def fig_pauling():
    p = Plot(80, 46, 510, 160, (-0.4, 3.4), (-10, 12))
    s = p.axes('terminal (non-OH) oxygens, p', 'pK_{a1}', (0, 1, 2, 3), (-10, -5, 0, 5, 10))
    s += p.poly([(x, 8 - 5 * x) for x in (-0.3, 3.3)], '#f43f5e', 2, '5 4')
    pts = [('HClO', 0, 7.5, 34, 8), ('HBrO', 0, 8.7, -38, 2), ('H_{3}BO_{3}', 0, 9.2, 44, -6), ('HIO', 0, 10.6, -32, -8),
           ('HNO_{2}', 1, 3.3, 32, 4), ('H_{3}PO_{4}', 1, 2.1, -38, 2), ('HClO_{2}', 1, 2.0, 32, 18), ('H_{2}SO_{3}', 1, 1.8, -38, 16),
           ('HNO_{3}', 2, -1.4, 34, 4), ('H_{2}SO_{4}', 2, -3, -38, 4), ('HClO_{3}', 2, -1, 0, -12),
           ('HClO_{4}', 3, -8, -40, 4)]
    for lab, x, y, dx, dy in pts:
        s += p.dot(x, y, '#34d399', 4.5) + p.label(x, y, lab, 'sm', dx=dx, dy=dy)
    s += txt(470, 92, 'pK_{a} ≈ 8 − 5p', 'sm')
    s += txt(330, 262, 'Pauling’s first rule. Each terminal oxygen pulls electron density off the O–H bond and', 'sm')
    s += txt(330, 280, 'stabilizes the anion, worth about five pK_{a} units. Successive ionizations also cost +5.', 'sm')
    return svg(660, 292, 'Oxoacid strength and Pauling’s rules', s)

def fig_aqua():
    p = Plot(80, 46, 510, 160, (0, 0.35), (-1, 16))
    s = p.axes('z^{2}/r  (charge^{2} per pm)', 'pK_{a} of the aqua ion', (0.05, 0.1, 0.15, 0.2, 0.25, 0.3), (0, 4, 8, 12, 16), '%g')
    pts = [('Na^{+}', 1 / 102., 14.5, 0, -12), ('Ca^{2+}', 4 / 100., 12.7, 0, -12), ('Mg^{2+}', 4 / 72., 11.4, 36, 4),
           ('Fe^{2+}', 4 / 78., 9.5, -36, 4), ('Zn^{2+}', 4 / 74., 9.0, 0, 18), ('La^{3+}', 9 / 103., 8.5, 0, -12),
           ('Be^{2+}', 4 / 45., 5.7, 36, 4), ('Sc^{3+}', 9 / 75., 4.3, -36, 4), ('Fe^{3+}', 9 / 65., 2.2, 0, 18),
           ('Al^{3+}', 9 / 54., 5.0, -36, -2), ('Th^{4+}', 16 / 94., 3.2, 36, 6), ('Zr^{4+}', 16 / 72., 0.2, -36, 4)]
    for lab, x, y, dx, dy in pts:
        s += p.dot(x, y, '#34d399', 4.5) + p.label(x, y, lab, 'sm', dx=dx, dy=dy)
    s += txt(330, 262, 'Small, highly charged cations polarize their coordinated water and make it acidic:', 'sm')
    s += txt(330, 280, '[Fe(H_{2}O)_{6}]^{3+} is about as strong an acid as acetic acid, which is why iron(III) salts are yellow.', 'sm')
    return svg(660, 292, 'Acidity of aqua ions', s)

def fig_window():
    s = txt(20, 22, 'Solvent windows and the levelling effect', 'ti', 'start')
    ax = 300
    s += ln(60, ax, 600, ax, 'b2') + arrow(60, ax, 40, ax, 'b2', '#64748b', 6) + arrow(600, ax, 620, ax, 'b2', '#64748b', 6)
    s += txt(60, ax + 24, 'stronger base', 'sm') + txt(600, ax + 24, 'stronger acid', 'sm')
    wins = [('water', 150, 470, 'H_{3}O^{+} / OH^{−}', 80, '#38bdf8'),
            ('liquid ammonia', 60, 350, 'NH_{4}^{+} / NH_{2}^{−}', 126, '#a78bfa'),
            ('acetic acid', 300, 560, 'CH_{3}COOH_{2}^{+} / CH_{3}COO^{−}', 172, '#fbbf24'),
            ('HF / SbF_{5} (superacid)', 430, 620, 'H_{2}F^{+} / SbF_{6}^{−}', 218, '#f43f5e')]
    for nm, a, b, ends, y, col in wins:
        s += '<rect x="%d" y="%d" width="%d" height="20" rx="6" fill="%s" opacity=".3"/>' % (a, y, b - a, col)
        s += ln(a, y, a, y + 20, 'b2', ' style="stroke:%s"' % col) + ln(b, y, b, y + 20, 'b2', ' style="stroke:%s"' % col)
        s += txt((a + b) / 2, y + 14, nm, 'sm')
        s += txt(b + 8, y + 14, ends, 'sm', 'start') if b < 500 else txt(a - 8, y + 14, ends, 'sm', 'end')
    for x, lab in [(520, 'HClO_{4}'), (470, 'HCl'), (330, 'CH_{3}COOH'), (180, 'NH_{3}'), (110, 'H^{−}')]:
        s += ln(x, ax - 8, x, ax + 8, 'b2', ' style="stroke:#94a3b8"') + txt(x, ax - 14, lab, 'sm')
    s += txt(330, 346, 'Any acid to the right of a solvent’s window is levelled to that solvent’s cationic form, and any', 'sm')
    s += txt(330, 364, 'base to the left is levelled to its anion. A narrow window means more things are levelled.', 'sm')
    return svg(660, 376, 'Solvent windows', s)

def fig_hsab():
    s = txt(20, 22, 'Hard and soft acids and bases', 'ti', 'start')
    cols = [('hard', '#38bdf8', 'small, high charge,\nlow polarizability'), ('borderline', '#a78bfa', 'in between'),
            ('soft', '#f43f5e', 'large, low charge,\neasily polarized')]
    rows = [('acids (acceptors)', [['H^{+}', 'Al^{3+}', 'Fe^{3+}', 'BF_{3}'], ['Fe^{2+}', 'Cu^{2+}', 'Zn^{2+}', 'Pb^{2+}'], ['Ag^{+}', 'Hg^{2+}', 'Pt^{2+}', 'BH_{3}']]),
            ('bases (donors)', [['F^{−}', 'OH^{−}', 'H_{2}O', 'NH_{3}'], ['Br^{−}', 'NO_{2}^{−}', 'N_{3}^{−}', 'pyridine'], ['I^{−}', 'CN^{−}', 'CO', 'R_{3}P']])]
    for ci, (nm, col, desc) in enumerate(cols):
        x = 196 + ci * 156
        s += '<rect x="%d" y="54" width="144" height="190" rx="8" fill="%s" opacity=".10"/>' % (x - 72, col)
        s += txt(x, 76, nm, 'at')
    for ri, (rn, sets) in enumerate(rows):
        y0 = 104 + ri * 72
        s += txt(112, y0 + 6, rn.split(' ')[0], 'sm', 'end') + txt(112, y0 + 24, rn.split(' ')[1], 'sm', 'end')
        for ci, items in enumerate(sets):
            x = 196 + ci * 156
            s += txt(x, y0, ', '.join(items[:2]), 'sm') + txt(x, y0 + 18, ', '.join(items[2:]), 'sm')
    s += txt(330, 274, 'Hard prefers hard and soft prefers soft. Hard–hard bonding is mostly ionic and driven by', 'sm')
    s += txt(330, 292, 'charge; soft–soft bonding is covalent and driven by orbital overlap between similar energies.', 'sm')
    return svg(660, 304, 'The hard and soft classification', s)

def fig_oxides():
    s = txt(20, 22, 'Oxides across period 3', 'ti', 'start')
    row = [('Na_{2}O', 'basic', '#38bdf8'), ('MgO', 'basic', '#38bdf8'), ('Al_{2}O_{3}', 'amphoteric', '#a78bfa'),
           ('SiO_{2}', 'acidic', '#f43f5e'), ('P_{4}O_{10}', 'acidic', '#f43f5e'), ('SO_{3}', 'acidic', '#f43f5e'), ('Cl_{2}O_{7}', 'acidic', '#f43f5e')]
    for i, (f, kind, col) in enumerate(row):
        x = 54 + i * 92
        s += '<rect x="%d" y="70" width="80" height="56" rx="8" fill="%s" opacity=".22"/>' % (x - 40, col)
        s += txt(x, 96, f, 'at') + txt(x, 114, kind, 'sm')
    s += arrow(40, 150, 620, 150, 'b2', '#64748b', 7)
    s += txt(140, 172, 'ionic, dissolve to give OH^{−}', 'sm') + txt(500, 172, 'covalent, dissolve to give H^{+}', 'sm')
    s += txt(330, 206, 'Al_{2}O_{3} sits on the boundary and reacts with both acid and base: with HCl it gives', 'sm')
    s += txt(330, 224, '[Al(H_{2}O)_{6}]^{3+}, with NaOH it gives [Al(OH)_{4}]^{−}. The same crossover happens in every period.', 'sm')
    return svg(660, 236, 'Acid–base character of oxides across a period', s)

def fig_adduct():
    s = txt(20, 22, 'A Lewis acid–base reaction is a frontier-orbital reaction', 'ti', 'start')
    s += orb(140, 210, 2, 'HOMO of the base (NH_{3} lone pair)', 36, None, 'right')
    s += orb(520, 130, 0, '', 36, None, 'left') + txt(560, 134, 'LUMO of the acid', 'sm', 'start') + txt(560, 152, '(empty 2p of BF_{3})', 'sm', 'start')
    s += orb(330, 100, 0, 'σ* (empty)', 36, None, 'right')
    s += orb(330, 254, 2, 'σ (the new B–N bond)', 36, None, 'right')
    s += tie(158, 210, 312, 254) + tie(158, 210, 312, 100) + tie(502, 130, 348, 254) + tie(502, 130, 348, 100)
    s += txt(330, 300, 'The donor pair drops in energy, and that drop is the strength of the adduct.', 'sm')
    s += txt(330, 318, 'A small HOMO–LUMO gap (soft–soft) means strong mixing; a large gap (hard–hard)', 'sm')
    s += txt(330, 336, 'means little mixing, and the bonding is electrostatic instead.', 'sm')
    return svg(660, 348, 'Frontier orbital picture of adduct formation', s)

def lesson():
    return md('''
Acid–base chemistry in an inorganic course is broader than proton transfer. The same reaction type covers metal ions binding ligands, fluoride adding to SbF<sub>5</sub>, and oxides dissolving in water, so the chapter builds three nested definitions and then the rules that predict which partners actually react.

## 1. Three definitions

- **Arrhenius**: an acid gives H<sup>+</sup> in water, a base gives OH<sup>−</sup>. Correct as far as it goes, and useless outside water.
- **Brønsted–Lowry**: an acid is a **proton donor**, a base a **proton acceptor**. Every acid has a **conjugate base**, differing by one H<sup>+</sup>. This definition covers all solvents.
- **Lewis**: an acid is an **electron-pair acceptor**, a base an **electron-pair donor**. This is the most general, and it is the one the rest of the course needs, because a metal ion plus ligands is nothing but a Lewis acid plus Lewis bases.

A fourth, the **solvent-system** definition, is useful in non-aqueous chemistry: an acid raises the concentration of the solvent's cation and a base raises the concentration of its anion. In BrF<sub>3</sub>, SbF<sub>5</sub> is an acid because it generates BrF<sub>2</sub><sup>+</sup>, and KF is a base because it generates BrF<sub>4</sub><sup>−</sup>.
''') + table(['Solvent', 'Autoionization', 'Acid species', 'Base species'],
             [[a[0], a[1], a[2], a[3]] for a in AUTO[:6]]) + fig(fig_adduct(), 'The Lewis picture in orbitals: the base HOMO and the acid LUMO make a bonding pair and an empty antibonding orbital.') + md('''
## 2. Strength in water, and the levelling effect

In water, K<sub>a</sub> and pK<sub>a</sub> = −log K<sub>a</sub> measure strength, and K<sub>a</sub> × K<sub>b</sub> = K<sub>w</sub> = 10<sup>−14</sup> links an acid to its conjugate base. But water sets a limit: any acid stronger than H<sub>3</sub>O<sup>+</sup> reacts completely, so HCl, HBr, HI, HNO<sub>3</sub> and HClO<sub>4</sub> all look equally strong. This is the **levelling effect**. To rank them you need a less basic solvent such as glacial acetic acid, which is a **differentiating** solvent and shows the true order HClO<sub>4</sub> > HBr > H<sub>2</sub>SO<sub>4</sub> > HCl > HNO<sub>3</sub>.
''') + fig(fig_window(), 'Each solvent has a window between its own conjugate acid and conjugate base. Anything outside is levelled to the window edge.') + md('''
At the far end sit the **superacids**: HF/SbF<sub>5</sub> (fluoroantimonic acid) and HSO<sub>3</sub>F/SbF<sub>5</sub> (magic acid), which reach Hammett acidities H<sub>0</sub> near −20, far beyond pure sulfuric acid at −12. They protonate hydrocarbons, which is how CH<sub>5</sub><sup>+</sup> was first made. The trick in each is a Lewis acid that ties up the solvent's anion: SbF<sub>5</sub> + 2 HF → H<sub>2</sub>F<sup>+</sup> + SbF<sub>6</sub><sup>−</sup>.

## 3. What makes a Brønsted acid strong

**Binary acids HX.** Across a period, acidity follows the electronegativity of X: CH<sub>4</sub> < NH<sub>3</sub> < H<sub>2</sub>O < HF. Down a group, it follows the **bond strength**, which weakens faster than electronegativity falls: HF ≪ HCl < HBr < HI. The second trend is the stronger one, which is why HI is a strong acid and HF is not.

**Oxoacids.** Pauling's rules say the first pK<sub>a</sub> of an acid O<sub>p</sub>E(OH)<sub>q</sub> is roughly **8 − 5p**, where p counts the terminal (non-hydroxyl) oxygens, and that each successive ionization raises pK<sub>a</sub> by about 5.
''') + fig(fig_pauling(), 'Twelve oxoacids against the Pauling line. The rule is good to a unit or two over sixteen orders of magnitude.') + md('''
The physical reason is inductive: each terminal oxygen pulls electron density away from the O–H bonds and spreads the charge of the resulting anion. Two useful corollaries: for a fixed p, acidity rises with the electronegativity of E (HClO > HBrO > HIO), and an acid with an E–H bond rather than an E–OH bond has one fewer ionizable proton than the formula suggests. H<sub>3</sub>PO<sub>3</sub> is **diprotic**, not triprotic, because one hydrogen sits on phosphorus.

**Aqua ions.** A hydrated metal ion is an acid: the cation pulls electron density from the coordinated water, which then loses a proton. Acidity tracks the **charge density** z<sup>2</sup>/r.
''') + fig(fig_aqua(), 'Monocations are essentially neutral, M^{3+} ions are weak acids and M^{4+} ions are strong ones.') + ex('Use Pauling’s rules', 'Estimate pK_{a1} and pK_{a2} for selenic acid, H_{2}SeO_{4}, and say whether it is stronger or weaker than sulfuric acid.',
    'H_{2}SeO_{4} is O_{2}Se(OH)_{2}, so p = 2 and pK_{a1} ≈ 8 − 10 = **−2**; the second ionization adds 5, giving pK_{a2} ≈ **+3** (observed 1.9). It is very slightly weaker than sulfuric acid, because selenium is a little less electronegative than sulfur, but both are strong in their first ionization and weak in their second.') + md('''
## 4. Hard and soft acids and bases

Pearson's HSAB principle explains which partners pair up when several are available. **Hard** species are small, highly charged and not easily polarized, with frontier orbitals far apart in energy. **Soft** species are large, of low charge and polarizable, with frontier orbitals close together.
''') + fig(fig_hsab(), 'The classification is about polarizability, not about strength: a hard acid can be weak and a soft acid strong.') + md('''
The rule is simply **hard prefers hard, soft prefers soft**, and the reason is in the orbital picture: hard–hard interactions are mostly electrostatic, so a large charge-to-size ratio helps, while soft–soft interactions are covalent, so matching orbital energies and good overlap help. The consequences are everywhere:

- Mineralogy: hard Mg<sup>2+</sup>, Al<sup>3+</sup> and Ca<sup>2+</sup> occur as oxides, silicates and carbonates, while soft Cu<sup>+</sup>, Ag<sup>+</sup>, Hg<sup>2+</sup> and Pb<sup>2+</sup> occur as sulfides.
- Solubility: AgF is soluble, AgI is not; LiF has the matched-size problem while LiI dissolves easily.
- Metathesis: a reaction runs toward the hard–hard and soft–soft pairing, so CH<sub>3</sub>HgOH + HSO<sub>3</sub><sup>−</sup> → CH<sub>3</sub>HgSO<sub>3</sub><sup>−</sup> + OH<sup>−</sup> goes forward even though it looks unpromising on charge alone.
- Toxicity: soft Hg<sup>2+</sup>, Cd<sup>2+</sup> and Pb<sup>2+</sup> bind the soft thiol sulfurs of cysteine, which is why chelation therapy uses soft sulfur donors such as dimercaprol.
- Ambidentate ligands: SCN<sup>−</sup> binds hard metals through nitrogen and soft metals through sulfur.

HSAB is qualitative. For numbers, the **Drago–Wayland equation** −ΔH = E<sub>A</sub>E<sub>B</sub> + C<sub>A</sub>C<sub>B</sub> splits an adduct's enthalpy into an electrostatic term (E) and a covalent term (C), and reproduces hundreds of adduct enthalpies to a few kJ/mol.

## 5. Oxides

An oxide's acid–base character follows the metal–non-metal divide: ionic oxides of electropositive elements are **basic** (they contain O<sup>2−</sup>, which is a very strong base and reacts with water to give OH<sup>−</sup>), covalent oxides of electronegative elements are **acidic**, and those on the boundary are **amphoteric**.
''') + fig(fig_oxides(), 'The crossover happens at aluminium in period 3, and at the matching place in every other period.') + md('''
The same logic applies to one element in different oxidation states: CrO is basic, Cr<sub>2</sub>O<sub>3</sub> is amphoteric and CrO<sub>3</sub> is acidic, because higher oxidation states mean more covalency and a greater pull on the oxygen lone pairs. Mn<sub>2</sub>O<sub>7</sub> dissolves to give permanganic acid.
''') + ex('Predict a direction with HSAB', 'Does the reaction CuI + AgCl → CuCl + AgI go forward?',
    'Ag^{+} is a soft acid and Cu^{+} is also soft, but silver is the softer of the two; I^{−} is a soft base and Cl^{−} a hard one. Pairing the softest acid with the softest base gives AgI and leaves the harder chloride with copper, so the reaction **goes forward**. The lattice energies agree: AgI is famously insoluble.') + md('''
## 6. Common mistakes

- Treating "hard" as "strong". A hard acid such as Na<sup>+</sup> is extremely weak; hardness is about polarizability.
- Using Pauling's rule with all the oxygens. Count only the terminal ones, not those in OH groups.
- Forgetting that H<sub>3</sub>PO<sub>3</sub> and H<sub>3</sub>PO<sub>2</sub> have P–H bonds, so they are diprotic and monoprotic.
- Explaining HI > HF by electronegativity. Across a period electronegativity wins; down a group bond strength wins, and it points the other way.
- Saying HCl is a stronger acid than HNO<sub>3</sub> "in water". In water both are levelled; the difference shows only in a differentiating solvent.
- Treating an aqua ion as a spectator. [Fe(H<sub>2</sub>O)<sub>6</sub>]<sup>3+</sup> has pK<sub>a</sub> 2.2 and makes solutions genuinely acidic.

## 7. Check yourself

- Write the conjugate base of H<sub>2</sub>PO<sub>4</sub><sup>−</sup> and the conjugate acid of HPO<sub>4</sub><sup>2−</sup>.
- Use Pauling's rules to predict pK<sub>a1</sub> for H<sub>2</sub>SO<sub>3</sub>, HClO<sub>3</sub> and H<sub>3</sub>AsO<sub>4</sub>.
- Why is [Al(H<sub>2</sub>O)<sub>6</sub>]<sup>3+</sup> a stronger acid than [Mg(H<sub>2</sub>O)<sub>6</sub>]<sup>2+</sup>?
- Which end of SCN<sup>−</sup> binds Pt<sup>2+</sup>, and which binds Fe<sup>3+</sup>?
- Why is liquid ammonia able to support the amide ion while water is not?

## Summary

Brønsted theory tracks protons and Lewis theory tracks electron pairs, with the solvent-system picture useful in non-aqueous media. Water levels every acid stronger than H<sub>3</sub>O<sup>+</sup> and every base stronger than OH<sup>−</sup>, so comparisons at the extremes need a differentiating solvent, and superacids go far beyond. Binary acid strength follows electronegativity across a period and bond strength down a group; oxoacid strength follows Pauling's 8 − 5p rule; aqua ion acidity follows z<sup>2</sup>/r. Pearson's hard and soft classification predicts which partners pair: hard with hard through electrostatics, soft with soft through covalency. Oxides run from basic through amphoteric to acidic as the element becomes more electronegative or more highly oxidized.
''')

CARDS = [('Brønsted acid', 'A proton donor; its conjugate base has one H^{+} fewer.'),
         ('Lewis acid', 'An electron-pair acceptor; a metal ion in a complex is always one.'),
         ('Solvent-system acid', 'Raises the concentration of the solvent’s own cation (SbF_{5} in BrF_{3}).'),
         ('K_{a}K_{b}', 'K_{a} × K_{b} = K_{w} = 10^{−14}, so pK_{a} + pK_{b} = 14.'),
         ('Levelling effect', 'Water levels every acid stronger than H_{3}O^{+} and every base stronger than OH^{−}.'),
         ('Differentiating solvent', 'A less basic solvent (acetic acid) that still distinguishes strong acids.'),
         ('True strong-acid order', 'HClO_{4} > HBr > H_{2}SO_{4} > HCl > HNO_{3}, measured in acetic acid.'),
         ('Superacid', 'Stronger than pure H_{2}SO_{4}: HF/SbF_{5}, HSO_{3}F/SbF_{5}; H_{0} near −20.'),
         ('Binary acids across a period', 'CH_{4} < NH_{3} < H_{2}O < HF: electronegativity.'),
         ('Binary acids down a group', 'HF ≪ HCl < HBr < HI: bond strength falls faster.'),
         ('Pauling’s first rule', 'pK_{a1} ≈ 8 − 5p, with p the number of terminal oxygens.'),
         ('Pauling’s second rule', 'Each successive ionization raises pK_{a} by about 5.'),
         ('H_{3}PO_{3}', 'Diprotic, not triprotic: one hydrogen is bonded to phosphorus.'),
         ('Aqua ion acidity', 'Follows z^{2}/r: [Fe(H_{2}O)_{6}]^{3+} pK_{a} 2.2, [Na(H_{2}O)_{6}]^{+} 14.5.'),
         ('Hard species', 'Small, highly charged, weakly polarizable, large HOMO–LUMO gap (H^{+}, Al^{3+}, F^{−}, OH^{−}).'),
         ('Soft species', 'Large, low charge, polarizable, small HOMO–LUMO gap (Ag^{+}, Hg^{2+}, I^{−}, CN^{−}, CO).'),
         ('HSAB rule', 'Hard prefers hard (ionic), soft prefers soft (covalent).'),
         ('HSAB in minerals', 'Hard ions occur as oxides and carbonates, soft ions as sulfides.'),
         ('Ambidentate SCN^{−}', 'Binds hard metals through N, soft metals through S.'),
         ('Drago–Wayland', '−ΔH = E_{A}E_{B} + C_{A}C_{B}: an electrostatic term plus a covalent term.'),
         ('Basic oxide', 'Ionic, contains O^{2−}, reacts with acid (Na_{2}O, MgO, CaO).'),
         ('Acidic oxide', 'Covalent, reacts with base (SO_{3}, CO_{2}, Cl_{2}O_{7}).'),
         ('Amphoteric oxide', 'Reacts with both (Al_{2}O_{3}, ZnO, PbO, Cr_{2}O_{3}).'),
         ('Oxidation state and oxides', 'CrO basic, Cr_{2}O_{3} amphoteric, CrO_{3} acidic.'),
         ('Autoionization of ammonia', '2 NH_{3} ⇌ NH_{4}^{+} + NH_{2}^{−}; amide is a usable base there.')]

CONCEPT = [
    ('Why do HCl, HBr, HI and HNO_{3} all appear equally strong in water?',
     'Each is a stronger acid than H_{3}O^{+}, so each is levelled to H_{3}O^{+}',
     ['They all have the same pK_{a} by coincidence', 'Water catalyses their decomposition',
      'They form the same conjugate base'],
     'Water is basic enough to take the proton completely from all of them. Only a less basic solvent such as glacial acetic acid distinguishes them.'),
    ('Why is HI a stronger acid than HF?', 'The H–I bond is much weaker, and that outweighs the higher electronegativity of fluorine',
     ['Iodine is more electronegative than fluorine', 'Iodide is a harder base than fluoride',
      'HF is not soluble in water'],
     'H–F is 567 kJ/mol against H–I at 298 kJ/mol. Down a group bond enthalpy decides; across a period electronegativity does.'),
    ('How many ionizable protons does H_{3}PO_{3} have?', 'Two',
     ['Three', 'One', 'Four'],
     'Its structure is HPO(OH)_{2}: one hydrogen is bonded directly to phosphorus and is not acidic. The same applies to H_{3}PO_{2}, which is monoprotic.'),
    ('Pauling’s rule estimates pK_{a1} for H_{2}SO_{4} as what?', 'About −2',
     ['About +3', 'About +8', 'About −12'],
     'H_{2}SO_{4} is O_{2}S(OH)_{2}, so p = 2 and pK_{a1} ≈ 8 − 5(2) = −2. The measured value is near −3, well within the rule’s accuracy.'),
    ('Why is [Fe(H_{2}O)_{6}]^{3+} acidic?',
     'The 3+ charge polarizes the coordinated water, weakening its O–H bonds',
     ['Iron catalyses the autoionization of water', 'Water is displaced by hydroxide from solution',
      'Fe^{3+} is a Brønsted base, so it releases protons'],
     'Its pK_{a} of 2.2 is comparable to that of a carboxylic acid. Acidity tracks z^{2}/r, so Fe^{3+} is far more acidic than Fe^{2+} (pK_{a} 9.5).'),
    ('What does "soft" mean in HSAB terms?', 'Large, of low charge and easily polarized, with frontier orbitals close in energy',
     ['A weak acid or base', 'An acid that reacts slowly', 'A species that dissolves readily in water'],
     'Hardness and softness describe polarizability and orbital energies, not strength. Ag^{+} is a soft acid and also a reasonably strong one.'),
    ('Why do soft metals such as Hg^{2+} and Cd^{2+} occur in nature as sulfides?',
     'Sulfide is a soft base and pairs preferentially with soft acids',
     ['Sulfides are always less soluble than oxides', 'Sulfur is more abundant in the crust than oxygen',
      'Soft metals cannot form bonds with oxygen at all'],
     'Hard Mg^{2+}, Ca^{2+} and Al^{3+} are found as oxides, carbonates and silicates; soft Cu^{+}, Ag^{+}, Hg^{2+} and Pb^{2+} as sulfides. Geochemists call these the lithophiles and chalcophiles.'),
    ('Which end of the thiocyanate ion binds Pt^{2+}?', 'Sulfur, because Pt^{2+} is a soft acid',
     ['Nitrogen, because nitrogen is more electronegative', 'Both ends at once, forming a bridge in every case',
      'Neither: SCN^{−} does not bind platinum'],
     'SCN^{−} is ambidentate. Hard Fe^{3+} and Cr^{3+} bind through nitrogen (isothiocyanato), soft Pt^{2+}, Pd^{2+} and Hg^{2+} through sulfur.'),
    ('What makes HF/SbF_{5} a superacid?', 'SbF_{5} is a strong Lewis acid that removes F^{−}, driving HF to give H_{2}F^{+}',
     ['SbF_{5} donates extra protons', 'Antimony oxidizes the fluoride to fluorine',
      'The mixture has a very high dielectric constant'],
     'SbF_{5} + 2 HF → H_{2}F^{+} + SbF_{6}^{−}. The anion is extremely weakly basic, so the proton is almost unstabilized: H_{0} reaches about −21, around 10^{9} times more acidic than pure sulfuric acid.'),
    ('Which oxide is amphoteric?', 'Al_{2}O_{3}',
     ['Na_{2}O', 'SO_{3}', 'Cl_{2}O_{7}'],
     'Alumina dissolves in acid to give [Al(H_{2}O)_{6}]^{3+} and in base to give [Al(OH)_{4}]^{−}. It lies on the metal–non-metal boundary of period 3.'),
    ('Why is CrO_{3} acidic while CrO is basic?',
     'The higher oxidation state makes the bonding more covalent and pulls harder on the oxygen lone pairs',
     ['CrO_{3} contains more oxygen, which is itself acidic', 'CrO is a stronger oxidizing agent',
      'CrO_{3} is a smaller molecule'],
     'The rule holds for every element with several oxidation states: Mn_{2}O_{7} gives permanganic acid, while MnO is a simple basic oxide.'),
    ('What does the Drago–Wayland equation add to HSAB?',
     'Numbers: it splits the adduct enthalpy into an electrostatic term and a covalent term',
     ['It predicts reaction rates rather than equilibria', 'It replaces hardness with electronegativity',
      'It applies only to Brønsted acids'],
     '−ΔH = E_{A}E_{B} + C_{A}C_{B}, with four tabulated parameters per pair. It reproduces hundreds of gas-phase and solution adduct enthalpies to a few kJ/mol.'),
]

def bank(B, n):
    def g_conj(r):
        a, b = r.choice(CONJ)
        if r.random() < .5:
            w = [x[1] for x in CONJ if x[1] != b]; r.shuffle(w)
            return mc('What is the conjugate base of %s?' % a, b, w[:3],
                      'Remove one H^{+} and lower the charge by one: %s → %s + H^{+}.' % (a, b))
        w = [x[0] for x in CONJ if x[0] != a]; r.shuffle(w)
        return mc('What is the conjugate acid of %s?' % b, a, w[:3],
                  'Add one H^{+} and raise the charge by one: %s + H^{+} → %s.' % (b, a))
    t = B.add('ic4_conj', n, 'Conjugate acids and bases', g_conj, 36); t['rush'] = True

    def g_lewis(r):
        eq, acid, base, e = r.choice(ADDUCT)
        which = r.choice(['acid', 'base'])
        right = acid if which == 'acid' else base
        pool = [x[1] if which == 'acid' else x[2] for x in ADDUCT if (x[1] if which == 'acid' else x[2]) != right]
        pool += [base if which == 'acid' else acid]
        w = list(dict.fromkeys(pool)); r.shuffle(w)
        return mc('In the reaction %s, which species is the Lewis %s?' % (eq, which), right, w[:3],
                  '%s The Lewis acid accepts the electron pair and the Lewis base donates it.' % e)
    t = B.add('ic4_lewis', n, 'Lewis acids and bases', g_lewis, 24); t['rush'] = True

    def g_hsab(r):
        kind = r.choice(['acid', 'base'])
        sets = ([('hard', HARD_A), ('soft', SOFT_A), ('borderline', BORD_A)] if kind == 'acid'
                else [('hard', HARD_B), ('soft', SOFT_B), ('borderline', BORD_B)])
        lab, pool = r.choice(sets)
        sp = r.choice(pool)
        return mc('In Pearson’s classification, %s is which kind of Lewis %s?' % (sp, kind), lab,
                  [x[0] for x in sets if x[0] != lab] + ['neither: it is not a Lewis %s at all' % kind],
                  'Hard means small, highly charged and weakly polarizable; soft means large, of low charge and polarizable. %s is %s.' % (sp, lab))
    t = B.add('ic4_hsab', n, 'Hard, soft or borderline?', g_hsab, 36); t['rush'] = True

    PAIR = [('Ag^{+}', 'I^{−}', 'Cl^{−}', 'soft', 'Silver(I) is soft and prefers the soft iodide; AgI has a solubility product of 8 × 10^{−17}.'),
            ('Hg^{2+}', 'S^{2−}', 'O^{2−}', 'soft', 'Mercury is soft, which is why it is mined as cinnabar, HgS.'),
            ('Al^{3+}', 'F^{−}', 'I^{−}', 'hard', 'Aluminium is a hard acid: AlF_{3} is stable while AlI_{3} is a Lewis-acidic, easily hydrolysed solid.'),
            ('Fe^{3+}', 'OH^{−}', 'SH^{−}', 'hard', 'Iron(III) is hard, so it hydrolyses readily to hydroxo and oxo species.'),
            ('Pt^{2+}', 'R_{3}P', 'R_{2}O', 'soft', 'Platinum(II) is a classic soft acid and binds phosphines, sulfides and alkenes.'),
            ('Li^{+}', 'F^{−}', 'I^{−}', 'hard', 'The small, hard lithium ion pairs best with the small, hard fluoride.'),
            ('Cu^{+}', 'CN^{−}', 'F^{−}', 'soft', 'Copper(I) is soft; [Cu(CN)_{4}]^{3−} is extremely stable.'),
            ('Mg^{2+}', 'CO_{3}^{2−}', 'S^{2−}', 'hard', 'Magnesium occurs as the carbonate and the silicate, never as a sulfide ore.'),
            ('Pd^{2+}', 'SCN^{−} through S', 'SCN^{−} through N', 'soft', 'Soft palladium takes the soft sulfur end of the ambidentate ligand.'),
            ('Cr^{3+}', 'SCN^{−} through N', 'SCN^{−} through S', 'hard', 'Hard chromium(III) takes the harder nitrogen end.')]
    def g_pair(r):
        acid, good, bad, kind, e = r.choice(PAIR)
        return mc('Which base does %s prefer?' % acid, good, [bad, 'it has no preference between them', 'both equally, since HSAB applies only to neutral molecules'],
                  '%s is a %s acid, and %s is the %s base of the two. %s' % (acid, kind, good, kind, e))
    B.add('ic4_pair', n, 'HSAB predictions', g_pair, 20)

    def g_oxo(r):
        a, b, pka, p, note = r.choice(OXO)
        est = 8 - 5 * p
        if r.random() < .5:
            w = [str(8 - 5 * x) for x in (0, 1, 2, 3) if x != p]
            return mc('Using Pauling’s rule pK_{a1} ≈ 8 − 5p, what is the predicted pK_{a1} of %s?' % a, str(est), w,
                      '%s is %s, with p = %d terminal oxygen%s, so pK_{a1} ≈ 8 − %d = %d (measured %.1f).'
                      % (a, note, p, '' if p == 1 else 's', 5 * p, est, pka))
        return fill('How many terminal (non-hydroxyl) oxygens does %s have?' % a, [p],
                    '%s is %s. Writing it as O_{p}E(OH)_{q} gives p = %d, so pK_{a1} ≈ %d.' % (a, note, p, est), u='oxygens', tol=1e-9)
    B.add('ic4_oxo', n, 'Pauling’s rules for oxoacids', g_oxo, 30, lv=2)

    def g_strong(r):
        a, b = r.sample(OXO, 2)
        if abs(a[2] - b[2]) < 1: return None
        right = a[0] if a[2] < b[2] else b[0]
        other = b[0] if right == a[0] else a[0]
        return mc('Which is the stronger acid, %s or %s?' % (a[0], b[0]), right, [other, 'they are equally strong', 'neither is an acid in water'],
                  'pK_{a1}: %s %.1f, %s %.1f. Lower pK_{a} means stronger, and the difference comes mainly from the number of terminal oxygens (%d against %d).'
                  % (a[0], a[2], b[0], b[2], a[3], b[3]))
    B.add('ic4_strong', n, 'Comparing acid strengths', g_strong, 26)

    BIN = [(['CH_{4}', 'NH_{3}', 'H_{2}O', 'HF'], 'across period 2, acidity follows electronegativity'),
           (['HF', 'HCl', 'HBr', 'HI'], 'down group 17, acidity follows the falling bond enthalpy'),
           (['H_{2}O', 'H_{2}S', 'H_{2}Se', 'H_{2}Te'], 'down group 16, again bond enthalpy'),
           (['NH_{3}', 'PH_{3}', 'AsH_{3}'], 'down group 15'),
           (['SiH_{4}', 'PH_{3}', 'H_{2}S', 'HCl'], 'across period 3')]
    def g_bin(r):
        series, why = r.choice(BIN)
        if r.random() < .5:
            return mc('Which is the strongest acid of %s?' % ', '.join(series), series[-1], series[:-1],
                      'Taking the series %s: %s, so the last member is the strongest.' % (' < '.join(series), why))
        return mc('Which is the weakest acid of %s?' % ', '.join(series), series[0], series[1:],
                  'Taking the series %s: %s, so the first member is the weakest.' % (' < '.join(series), why))
    B.add('ic4_binary', n, 'Binary acid trends', g_bin, 10)

    def g_aqua(r):
        a, b = r.sample(AQUA, 2)
        if abs(a[1] - b[1]) < 1: return None
        right = a[0] if a[1] < b[1] else b[0]
        other = b[0] if right == a[0] else a[0]
        return mc('Which hexaaqua ion is the stronger acid, [%s(H_{2}O)_{6}] or [%s(H_{2}O)_{6}]?' % (a[0], b[0]), right,
                  [other, 'neither: aqua ions are neutral', 'they are equally acidic'],
                  'pK_{a}: %s %.1f (z = %d, r = %d pm), %s %.1f (z = %d, r = %d pm). Acidity follows z^{2}/r.'
                  % (a[0], a[1], a[2], a[3], b[0], b[1], b[2], b[3]))
    B.add('ic4_aqua', n, 'Acidity of aqua ions', g_aqua, 24)

    def g_auto(r):
        nm, eq, cat, an = r.choice(AUTO)
        which = r.choice(['acid', 'base'])
        right = cat if which == 'acid' else an
        pool = [x[2] if which == 'acid' else x[3] for x in AUTO if (x[2] if which == 'acid' else x[3]) != right]
        r.shuffle(pool)
        return mc('In the solvent-system definition, which species is the characteristic %s of %s?' % (which, nm), right, pool[:3],
                  'The autoionization is %s, so the %s species is %s.' % (eq, which, right))
    B.add('ic4_solvent', n, 'Non-aqueous solvent systems', g_auto, 14)

    def g_oxide(r):
        f, kind = r.choice(OXIDES)
        return mc('Is %s an acidic, basic or amphoteric oxide?' % f, kind,
                  [x for x in ['acidic', 'basic', 'amphoteric'] if x != kind] + ['neutral: it does not react with acid or base'],
                  'Oxides of electropositive metals are basic, those of electronegative non-metals are acidic, and those on the boundary (Al, Zn, Pb, Sn, Cr^{III}, Be) are amphoteric. %s is %s.' % (f, kind))
    t = B.add('ic4_oxide', n, 'Acidic, basic and amphoteric oxides', g_oxide, 20); t['rush'] = True

    def g_pka(r):
        pka = round(r.uniform(1.5, 10.5), 1)
        c = r.choice([0.01, 0.05, 0.1, 0.2, 0.5])
        ka = 10 ** -pka
        h = math.sqrt(ka * c)
        return fill('A weak acid has pK_{a} = %.1f. What is the pH of a %.2f M solution?' % (pka, c), [round(-math.log10(h), 2)],
                    'K_{a} = 10^{−%.1f} = %.3g. For a weak acid, [H^{+}] ≈ √(K_{a}c) = √(%.3g × %.2f) = %.3g M, so pH = **%.2f**.'
                    % (pka, ka, ka, c, h, -math.log10(h)), u='pH', tol=0.06)
    B.add('ic4_pka', n, 'pH of a weak acid', g_pka, 18, lv=2)

    def g_con(r):
        q, a, w, e = r.choice(CONCEPT)
        return mc(q, a, w, e)
    B.add('ic4_concept', n, 'Acid–base concepts', g_con, len(CONCEPT))

RANK = []
_r = random.Random('ic4')
for items, e in [(['HClO_{4}', 'HClO_{3}', 'HClO_{2}', 'HClO'], 'pK_{a} −8, −1, 2.0, 7.5: each terminal oxygen is worth about five units.'),
                 (['H_{2}SO_{4}', 'H_{2}SO_{3}', 'HClO', 'H_{3}BO_{3}'], 'pK_{a1} −3 < 1.8 < 7.5 < 9.2.'),
                 (['HI', 'HBr', 'HCl', 'HF'], 'Down group 17 the H–X bond weakens: HI is a strong acid and HF is weak (pK_{a} 3.2).'),
                 (['HF', 'H_{2}O', 'NH_{3}', 'CH_{4}'], 'Across period 2 acidity follows electronegativity.'),
                 (['HClO', 'HBrO', 'HIO', 'H_{2}O'], 'pK_{a} 7.5 < 8.7 < 10.6 < 15.7: the more electronegative the halogen, the stronger the acid.')]:
    for _ in range(2): RANK.append(rank('acid', 'Order by acid strength, strongest first.', items, e, _r))
for items, e in [(['Zr^{4+}', 'Fe^{3+}', 'Al^{3+}', 'Mg^{2+}'], 'pK_{a} of the aqua ion 0.2 < 2.2 < 5.0 < 11.4: acidity follows z^{2}/r.'),
                 (['Fe^{3+}', 'Cu^{2+}', 'Ca^{2+}', 'Na^{+}'], 'pK_{a} 2.2 < 8.0 < 12.7 < 14.5.')]:
    for _ in range(2): RANK.append(rank('acid', 'Order these cations by the acidity of their hexaaqua ions, most acidic first.', items, e, _r))
RANK.append(rank('acid', 'Order by base strength in water, strongest first.',
                 ['O^{2−}', 'OH^{−}', 'CO_{3}^{2−}', 'Cl^{−}'],
                 'Oxide is levelled instantly by water; then hydroxide, carbonate (pK_{b} 3.7) and chloride, which is not basic at all.', _r))
RANK.append(rank('acid', 'Order these oxides from most basic to most acidic.',
                 ['Na_{2}O', 'MgO', 'Al_{2}O_{3}', 'SO_{3}'], 'Basic, basic, amphoteric, acidic: the character changes across the period.', _r))
RANK.append(rank('acid', 'Order by hardness as a Lewis acid, hardest first.',
                 ['Al^{3+}', 'Fe^{2+}', 'Cu^{+}', 'Hg^{2+}'], 'Hard, borderline, soft, very soft: hardness falls as the ion grows and its charge drops.', _r))
