from ox import *
from rx import *
import math, random
from rdkit import Chem

CH = dict(n=1, short='Conjugated Systems', title='Conjugated Dienes, Diels–Alder Reactions and UV-Vis', color='#38bdf8')

# ---------- Diels–Alder engine ----------
DA = '[C:1]=[C:2]-[C:3]=[C:4].[C:5]=[C:6]>>[C:1]1-[C:2]=[C:3]-[C:4]-[C:6]-[C:5]-1'
DAY = '[C:1]=[C:2]-[C:3]=[C:4].[C:5]#[C:6]>>[C:1]1-[C:2]=[C:3]-[C:4]-[C:6]=[C:5]-1'
def da_all(diene, dp):
    sm = DAY if '#' in dp and 'C#N' not in dp else DA
    out = rxn(sm, diene, dp)
    return [o for o in out if Chem.MolFromSmiles(o).GetRingInfo().NumRings() >= 1]
def _subst_ring_atoms(smi):
    m = Chem.MolFromSmiles(smi); ri = m.GetRingInfo()
    six = [set(r) for r in ri.AtomRings() if len(r) == 6]
    ring = None
    for r in six:
        if sum(1 for b in m.GetBonds() if b.GetBeginAtomIdx() in r and b.GetEndAtomIdx() in r and b.GetBondType() == Chem.BondType.DOUBLE) >= 1: ring = r; break
    if ring is None: return m, set(), []
    subs = [a for a in ring if any(n.GetIdx() not in ring for n in m.GetAtomWithIdx(a).GetNeighbors())]
    return m, ring, subs
def da_major(diene, dp, pos):
    """pos: 1 (1-substituted diene: 'ortho' product) or 2 (2-substituted: 'para') or 0 (only one product)"""
    ps = da_all(diene, dp)
    if not ps: return None, []
    if len(ps) == 1 or pos == 0: return ps[0], ps[1:]
    want = 1 if pos == 1 else 3
    best, rest = None, []
    from rdkit.Chem import rdmolops
    for p in ps:
        m, ring, subs = _subst_ring_atoms(p)
        if len(subs) != 2: rest.append(p); continue
        d = rdmolops.GetDistanceMatrix(m)[subs[0]][subs[1]]
        if d == want and best is None: best = p
        else: rest.append(p)
    return best, rest

DIENES = [('C=CC=C', 0, 'buta-1,3-diene'), ('C=CC(C)=C', 2, 'isoprene (2-methylbuta-1,3-diene)'), ('C=C(C)C(C)=C', 0, '2,3-dimethylbuta-1,3-diene'),
          ('C1=CCC=C1', 0, 'cyclopentadiene'), ('C1=CC=CCC1', 0, 'cyclohexa-1,3-diene'), ('COC=CC=C', 1, '1-methoxybuta-1,3-diene'),
          ('C=CC(OC)=C', 2, '2-methoxybuta-1,3-diene'), ('CC=CC=C', 1, 'penta-1,3-diene'), ('C=C1CCCCC1=C', 0, '1,2-dimethylenecyclohexane')]
DPH = [('O=C1OC(=O)C=C1', 'maleic anhydride', 0), ('C=CC=O', 'propenal (acrolein)', 1), ('C=CC(=O)OC', 'methyl propenoate', 1), ('C=CC#N', 'propenenitrile', 1),
       ('C=CC(C)=O', 'but-3-en-2-one', 1), ('COC(=O)C#CC(=O)OC', 'dimethyl acetylenedicarboxylate', 0), ('O=C1C=CC(=O)N1', 'maleimide', 0),
       ('COC(=O)C=CC(=O)OC', 'dimethyl butenedioate', 0)]

def da_q(diene, dp):
    dn = next(d for d in DIENES if d[0] == diene); dd = next(d for d in DPH if d[0] == dp)
    pos = dn[1] if dd[2] else 0
    p, others = da_major(diene, dp, pos)
    return p, others, dn, dd

# 1,2 and 1,4 addition data: (diene, reagent, 1,2-product, 1,4-product, wrong)
ADD = [('C=CC=C', 'HBr', 'CC(Br)C=C', 'CC=CCBr', ['BrCCC=C', 'CC(Br)C(C)Br', 'CCC(Br)=C']),
       ('C=CC(C)=C', 'HBr', 'CC(C)(Br)C=C', 'CC(C)=CCBr', ['C=CC(C)CBr', 'CC(Br)C(C)=C', 'CC(Br)C(C)(C)Br']),
       ('C=C(C)C(C)=C', 'HBr', 'C=C(C)C(C)(C)Br', 'CC(C)=C(C)CBr', ['C=C(C)C(C)CBr', 'CC(C)C(C)(C)Br', 'CC(Br)(C)C(C)(C)Br']),
       ('C=CC=C', 'HCl', 'CC(Cl)C=C', 'CC=CCCl', ['ClCCC=C', 'CC(Cl)C(C)Cl', 'CCC(Cl)=C']),
       ('C=CC(C)=C', 'HCl', 'CC(C)(Cl)C=C', 'CC(C)=CCCl', ['C=CC(C)CCl', 'CC(Cl)C(C)=C', 'CC(Cl)C(C)(C)Cl']),
       ('C=C(C)C(C)=C', 'HCl', 'C=C(C)C(C)(C)Cl', 'CC(C)=C(C)CCl', ['C=C(C)C(C)CCl', 'CC(C)C(C)(C)Cl', 'CC(Cl)(C)C(C)(C)Cl']),
       ('C=CC=C', 'Br<sub>2</sub>', 'BrCC(Br)C=C', 'BrCC=CCBr', ['BrCCC(Br)=C', 'BrC(Br)CC=C', 'BrCC(Br)C(Br)CBr']),
       ('C=C(C)C(C)=C', 'Br<sub>2</sub>', 'C=C(C)C(C)(Br)CBr', 'CC(CBr)=C(C)CBr', ['CC(Br)(CBr)C(C)(Br)CBr', 'C=C(C)C(C)CBr', 'BrC=C(C)C(C)=C'])]

def mo_fig(N, ne, title, w=330, x0=0, label_pre='ψ'):
    """π MO diagram for a linear polyene of N p orbitals with ne electrons"""
    s = txt(x0 + w / 2, 22, title, 'at')
    gap, top = (62 if N <= 4 else 50), 44
    for k in range(N, 0, -1):
        y = top + (N - k) * gap + 24
        for j in range(1, N + 1):
            c = math.sin(j * k * math.pi / (N + 1))
            xx = x0 + 60 + (j - 1) * (min(40, (w - 160) / max(1, N - 1)))
            rr = 3 + 8 * abs(c)
            if abs(c) < 0.05:
                s += circ(xx, y, 2, '#64748b', 'none'); continue
            up, dn = ('#38bdf8', '#334155') if c > 0 else ('#334155', '#38bdf8')
            s += '<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s" stroke="#94a3b8" stroke-width=".6"/>' % (xx, y - rr * 0.9, rr * 0.55, rr * 0.9, up)
            s += '<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s" stroke="#94a3b8" stroke-width=".6"/>' % (xx, y + rr * 0.9, rr * 0.55, rr * 0.9, dn)
        s += txt(x0 + 20, y + 4, '%s_{%d}' % (label_pre, k), 'sm', 'start')
        nodes = k - 1
        filled = max(0, min(2, ne - 2 * (k - 1)))
        s += txt(x0 + w - 10, y - 2, ('↑↓' if filled == 2 else '↑' if filled == 1 else ''), 'at', 'end')
        s += txt(x0 + w - 10, y + 14, '%d node%s' % (nodes, '' if nodes == 1 else 's'), 'sm', 'end')
    return s

def fig_types():
    return gallery([('C=CC=CC', 'conjugated'), ('C=CCC=C', 'isolated'), ('CC=C=CC', 'cumulated (allene)'), ('C=CC=CC=C', 'conjugated triene'),
                    ('C1=CCC=C1', 'conjugated, s-cis locked'), ('C=C1CCCC=C1', 'conjugated, s-trans locked')], 3, 640, 'Conjugated, isolated and cumulated double bonds', mw=150)
def fig_mo():
    s = mo_fig(4, 4, 'buta-1,3-diene: 4 π electrons', 320) + mo_fig(6, 6, 'hexa-1,3,5-triene: 6 π electrons', 330, 320)
    s += txt(160, 368, 'HOMO = ψ₂ (1 node), LUMO = ψ₃', 'at') + txt(485, 368, 'HOMO = ψ₃ (2 nodes), LUMO = ψ₄', 'at')
    return svg(660, 380, 'Pi molecular orbitals of butadiene and hexatriene', s)
def fig_kt():
    p = Plot(70, 40, 470, 190, (0, 10), (0, 10))
    p.axes('reaction progress', 'energy')
    s = txt(20, 24, 'HBr + buta-1,3-diene: kinetic vs thermodynamic control', 'ti', 'start') + p.s
    def path(pts, col):
        out = []
        for (a, ya), (b, yb) in zip(pts, pts[1:]):
            for k in range(21):
                t = k / 20; f = (1 - math.cos(math.pi * t)) / 2
                out.append((a + (b - a) * t, ya + (yb - ya) * f))
        return p.poly(out, col)
    s += path([(0.3, 6.4), (2.3, 8.8), (4.5, 5.2)], '#94a3b8')
    s += path([(4.5, 5.2), (6.3, 6.9), (8.6, 3.2)], '#fb7185')
    s += path([(4.5, 5.2), (6.5, 8.0), (8.6, 1.8)], '#34d399')
    s += p.label(0.3, 5.6, 'diene + HBr', 'sm', 'start') + p.label(4.5, 4.4, 'allylic cation + Br⁻') + p.label(8.8, 3.2, '1,2-product', 'sm', 'start', dy=4) + p.label(8.8, 1.8, '1,4-product', 'sm', 'start', dy=4)
    s += p.label(6.0, 6.9, 'lower Eₐ (1,2)', 'sm', 'end', dx=-4) + p.label(6.8, 8.2, 'higher Eₐ (1,4)', 'sm', 'start', dx=6)
    s += txt(330, 272, 'Cold (−80 °C): the faster-formed 1,2-product dominates (kinetic control).', 'sm')
    s += txt(330, 290, 'Warm (40 °C): reversible; the more stable 1,4-product dominates (thermodynamic control).', 'sm')
    return svg(660, 300, 'Kinetic versus thermodynamic control', s)
def fig_da():
    return scheme([('C=CC=C', 'diene (s-cis)'), '+', ('C=CC(=O)OC', 'dienophile'), ['heat'], ('COC(=O)C1CC=CCC1', 'cyclohexene')], 'Diels–Alder: three π bonds break, two σ bonds and one π bond form in one step', w=640, mw=140)
def fig_regio():
    p1, _, _, _ = da_q('COC=CC=C', 'C=CC=O'); p2, _, _, _ = da_q('C=CC(OC)=C', 'C=CC=O')
    a = scheme([('COC=CC=C', '1-substituted diene'), '+', 'C=CC=O', ['Δ'], (p1, '"ortho" (1,2) product')], w=640, mw=118)
    b = scheme([('C=CC(OC)=C', '2-substituted diene'), '+', 'C=CC=O', ['Δ'], (p2, '"para" (1,4) product')], w=640, mw=118)
    import re as _re
    inner = lambda z: _re.sub(r'^<svg[^>]*>|</svg>$', '', z)
    return svg(640, 260, 'Diels-Alder regiochemistry', txt(20, 20, 'Regiochemistry: the "ortho/para rule"', 'ti', 'start') + '<g transform="translate(0,28)">' + inner(a) + '</g><g transform="translate(0,140)">' + inner(b) + '</g>')
def fig_uv():
    items = [('ethene', 171), ('buta-1,3-diene', 217), ('hexa-1,3,5-triene', 258), ('octa-1,3,5,7-tetraene', 290), ('β-carotene (11 C=C)', 455)]
    s = txt(20, 24, 'More conjugation: smaller HOMO–LUMO gap, longer λmax', 'ti', 'start')
    for i, (n, l) in enumerate(items):
        y = 50 + i * 34; L = (l - 100) / 400 * 380
        s += rect(220, y, L, 22, 'rgba(56,189,248,.25)', '#38bdf8', ' rx="4"') + txt(210, y + 16, n, 'sm', 'end') + txt(228 + L, y + 16, '%d nm' % l, 'at', 'start')
    s += txt(330, 230, 'Each extra conjugated C=C adds about 30–40 nm; long polyenes absorb visible light.', 'sm')
    return svg(660, 242, 'UV absorption and conjugation', s)

def lesson():
    return md('''
Two double bonds separated by exactly one single bond are **conjugated**. Their p orbitals overlap across the middle bond, so the π electrons are shared over four (or more) atoms. That one structural feature explains a surprising amount of chemistry: conjugated dienes are more stable than isolated ones, they add electrophiles in two places, they undergo the Diels–Alder reaction, and they absorb ultraviolet and visible light. This chapter covers all four, plus the allylic intermediates that conjugation stabilizes.

## 1. Conjugated, isolated and cumulated dienes

If two C=C bonds are separated by one single bond they are conjugated; by two or more sp<sup>3</sup> carbons, **isolated** (they behave like two separate alkenes); if they share a carbon, **cumulated** (an allene, whose two π bonds are perpendicular and cannot overlap).
''') + fig(fig_types(), 'Conjugation needs adjacent p orbitals. The bottom-right diene is conjugated but held s-trans by the ring, so it cannot do a Diels–Alder reaction.') + md('''
Conjugation lowers energy. The heat of hydrogenation of buta-1,3-diene (−237 kJ/mol) is about 15 kJ/mol smaller than twice that of but-1-ene (2 × −126 kJ/mol): that difference is the **delocalization energy**. The central C2–C3 bond is also shorter (148 pm) than a normal C–C single bond (154 pm), because it has some double-bond character.

A conjugated diene can rotate about its central single bond between two planar conformations: **s-cis** (both double bonds on the same side of the single bond) and **s-trans**. s-trans is slightly more stable, but only s-cis can do the Diels–Alder reaction.

## 2. Molecular orbitals of conjugated systems

Combining N p orbitals gives N π molecular orbitals. They are numbered ψ<sub>1</sub> (lowest, no nodes between atoms) to ψ<sub>N</sub>; each higher orbital has one more node. The lower half of the orbitals are bonding, the upper half antibonding. Fill electrons from the bottom, two per orbital. The highest occupied orbital is the **HOMO**; the lowest empty one is the **LUMO**.
''') + fig(fig_mo(), 'π MOs of buta-1,3-diene and hexa-1,3,5-triene. ψₙ has n − 1 nodes. Lobe size shows each carbon’s contribution; the color shows the phase.') + md('''
Useful rules: for a neutral polyene with N carbons (N even), the HOMO is ψ<sub>N/2</sub> and the LUMO is ψ<sub>N/2+1</sub>. The HOMO of hexatriene is ψ<sub>3</sub>, with two nodes. For the three-carbon **allyl** system, ψ<sub>2</sub> is *nonbonding*, with a node on the central carbon: the allyl cation has 2 π electrons (ψ<sub>2</sub> empty, so the + charge sits on C1 and C3), the radical 3, the anion 4. Absorbing a photon promotes an electron from HOMO to LUMO; in the excited state the old LUMO becomes the new HOMO.

## 3. Electrophilic addition: 1,2 versus 1,4

HBr protonates a conjugated diene at a terminal carbon, because that gives an **allylic carbocation** whose positive charge is shared by two carbons. Bromide can attack either one. Attack next to the protonated carbon gives the **1,2-adduct**; attack at the far end gives the **1,4-adduct**, with the double bond moved to the middle.
''') + fig(scheme(['C=CC=C', ['HBr'], ('C[CH+]C=C', 'allylic cation'), ['Br⁻'], ('CC(Br)C=C', '1,2-adduct'), '+', ('CC=CCBr', '1,4-adduct')], 'Two products from one allylic cation', w=660, mw=120),
        'The allylic cation has + character at C2 and C4. Which product wins depends on temperature.') + md('''
At low temperature (−80 °C) the reaction is irreversible and the product that forms **faster** dominates: the 1,2-adduct (**kinetic control**). Bromide is still next to C2 when the ion pair forms, and C2 (secondary) carries more of the positive charge. At higher temperature (40 °C) the addition becomes reversible, and the mixture drifts to the **more stable** product: the 1,4-adduct, with the more substituted (internal) double bond (**thermodynamic control**).
''') + fig(fig_kt(), 'The kinetic product has the lower activation energy; the thermodynamic product sits lower in energy.') + md('''
The same idea applies to Br<sub>2</sub> (1,2- and 1,4-dibromides) and to allylic radicals: **NBS** with light brominates the allylic position of an alkene, and if the allylic radical is unsymmetrical you get both products, with the double bond in either place.

## 4. The Diels–Alder reaction

A conjugated diene (in its s-cis form) and an alkene or alkyne, the **dienophile**, combine in one concerted step to form a cyclohexene ring. Two new C–C σ bonds form at the diene ends (C1 and C4); the remaining double bond appears between C2 and C3. It is a [4+2] **cycloaddition**, one of the most powerful ring-forming reactions in synthesis.
''') + fig(fig_da(), 'Count: C1 and C4 of the diene bond to the two dienophile carbons; the new ring double bond is between the old C2 and C3.') + md('''
What makes it fast:

- **Dienophile with electron-withdrawing groups** (C=O, CN, COOR): its LUMO is lower and closer to the diene HOMO. Maleic anhydride, acrolein and quinones are classic. Plain ethene reacts only under forcing conditions.
- **Diene with electron-donating groups** (alkyl, OR) raises the diene HOMO.
- **s-cis available**: cyclic dienes locked s-cis (cyclopentadiene, cyclohexa-1,3-diene, 1,2-dimethylenecyclohexane) are very reactive; dienes locked s-trans cannot react; bulky groups that clash in the s-cis form slow it down.

Stereochemistry is **stereospecific**: the reaction is suprafacial on both partners, so groups cis on the dienophile end up cis on the ring (maleic ester gives the cis product, fumaric ester the trans). With cyclic dienes, the **endo** product (the dienophile's substituents tucked under the diene, pointing toward the new C=C) forms faster than exo, thanks to secondary orbital overlap. Cyclopentadiene plus a dienophile gives a bicyclic **norbornene** skeleton.

**Regiochemistry.** With an unsymmetrical diene and dienophile, match the partial charges: a 1-substituted diene gives the "ortho" (1,2-disubstituted) product, a 2-substituted diene gives the "para" (1,4) product. The "meta" product is minor.
''') + fig(fig_regio(), 'Electron-rich end of the diene bonds to the electron-poor end of the dienophile.') + md('''
Alkynes work as dienophiles too and give cyclohexa-1,4-dienes. The reverse reaction (retro-Diels–Alder) happens on strong heating: dicyclopentadiene is "cracked" to cyclopentadiene before use.

## 5. UV-visible spectroscopy

UV-Vis spectroscopy measures the energy of the HOMO → LUMO (π → π*) transition. More conjugation narrows the gap, so the absorption moves to longer wavelength (λ<sub>max</sub>). Absorbance follows the Beer–Lambert law, A = εcl, where ε is the molar absorptivity.
''') + fig(fig_uv(), 'λmax grows with conjugation length. Alkyl groups add about 5 nm each; ring residues and exocyclic double bonds add more (the Woodward–Fieser rules).') + ex('1,2 or 1,4?', 'Isoprene (2-methylbuta-1,3-diene) is treated with one equivalent of HBr at 40 °C. What is the major product?',
       'Protonation at C1 (next to the methyl-bearing carbon) gives an allylic cation that is **tertiary** at C2 and primary at C4. At 40 °C the thermodynamic product wins: the 1,4-adduct **1-bromo-3-methylbut-2-ene**, which has the more substituted, trisubstituted double bond. At −80 °C the 1,2-adduct, 3-bromo-3-methylbut-1-ene, dominates.') + ex('Draw the Diels–Alder product', 'Cyclopentadiene + maleic anhydride, room temperature.',
       'C1 and C4 of cyclopentadiene bond to the two alkene carbons of the anhydride; the CH_{2} of cyclopentadiene becomes the one-carbon bridge. The product is a bicyclo[2.2.1]heptene with the anhydride ring fused **endo** (on the side of the new C=C). The two anhydride carbonyls stay cis, as they were in the dienophile.') + ex('HOMO of a triene', 'How many nodes does the HOMO of hexa-1,3,5-triene have, and what happens on UV excitation?',
       'Six p orbitals give ψ_{1} to ψ_{6}; six electrons fill ψ_{1}–ψ_{3}. The HOMO is ψ_{3}, with **2 nodes**. Absorbing light (λ_{max} ≈ 258 nm) promotes one electron to ψ_{4}, which becomes the HOMO of the excited state (3 nodes).') + ex('Which diene cannot react?', 'Rank for Diels–Alder: cyclopentadiene, buta-1,3-diene, 3-methylenecyclohexene.',
       'Cyclopentadiene is locked s-cis: fastest. Butadiene must rotate into its minor s-cis conformer: slower. 3-Methylenecyclohexene is locked **s-trans** by the ring: it cannot react at all.') + md('''
## 6. Common mistakes

- Putting the new ring double bond at a diene end instead of between the old C2 and C3.
- Forgetting that the dienophile's substituents keep their cis/trans relationship.
- Calling the 1,4-adduct the kinetic product. Kinetic means faster; at low temperature that is the 1,2-adduct.
- Counting nodes wrong: ψ<sub>n</sub> has n − 1 nodes, not n.
- Treating isolated dienes as conjugated (they show no 1,4-addition and no Diels–Alder).

## 7. Check yourself

- Why does an allene not count as conjugated?
- Which is the LUMO of buta-1,3-diene, and how many nodes does it have?
- Predict the product of buta-1,3-diene and methyl propenoate. Which carbons form the new bonds?
- Which absorbs at a longer wavelength: hexa-1,3,5-triene or hexa-1,5-diene?

## Summary

Conjugation delocalizes π electrons over overlapping p orbitals, which stabilizes dienes, allylic cations and radicals. HX and X<sub>2</sub> add 1,2 (kinetic, cold) or 1,4 (thermodynamic, warm). The Diels–Alder reaction joins an s-cis diene and a dienophile in one stereospecific step, favored by electron-poor dienophiles, endo with cyclic dienes, "ortho/para" with unsymmetrical partners. More conjugation means a smaller HOMO–LUMO gap and a longer λ<sub>max</sub>.
''')

CARDS = [('Conjugated diene', 'Two C=C bonds separated by one single bond; the p orbitals overlap across all four carbons.'),
         ('Isolated diene', 'C=C bonds separated by two or more sp³ carbons; they react independently.'),
         ('Cumulated diene (allene)', 'C=C=C: the two π bonds are perpendicular and not conjugated.'),
         ('s-cis conformation', 'Both double bonds on the same side of the central single bond; required for the Diels–Alder reaction.'),
         ('Kinetic control', 'Low temperature, irreversible: the product that forms faster dominates (1,2-adduct of a diene).'),
         ('Thermodynamic control', 'Higher temperature, reversible: the more stable product dominates (1,4-adduct of a diene).'),
         ('Diels–Alder reaction', 'Concerted [4+2] cycloaddition of an s-cis diene and a dienophile to give a cyclohexene.'),
         ('Good dienophile', 'C=C or C≡C bearing electron-withdrawing groups (C=O, CN, COOR): low LUMO.'),
         ('Endo rule', 'With cyclic dienes, the dienophile’s substituents point toward the new double bond (kinetic product).'),
         ('Ortho/para rule', '1-substituted dienes give 1,2-products; 2-substituted dienes give 1,4-products.'),
         ('HOMO / LUMO', 'Highest occupied and lowest unoccupied molecular orbitals; their gap sets λmax.'),
         ('Nodes in ψn', 'ψₙ of a linear π system has n − 1 nodes.'),
         ('Allyl cation', 'Three p orbitals, 2 π electrons; the + charge is shared by the two end carbons (ψ₂ is nonbonding).'),
         ('NBS, hν', 'Allylic bromination through a resonance-stabilized allylic radical.'),
         ('λmax and conjugation', 'Each added conjugated C=C raises λmax by about 30–40 nm.'),
         ('Retro-Diels–Alder', 'Strong heating reverses the cycloaddition (dicyclopentadiene → cyclopentadiene).')]

CONCEPT = [
    ('Why does HBr add to buta-1,3-diene at C1 first?', 'Protonating C1 gives a resonance-stabilized allylic carbocation', ['Protonating C1 gives a primary carbocation', 'C1 is the most hindered carbon', 'Bromide attacks before the proton adds'], 'H<sup>+</sup> on C1 leaves + charge shared by C2 and C4 (allylic). Protonating C2 would give a primary, non-allylic cation.'),
    ('At −80 °C, HBr and buta-1,3-diene give mainly the 1,2-adduct. Why?', 'It forms faster (lower activation energy): kinetic control', ['It is more stable', 'It has the more substituted double bond', 'The 1,4-adduct cannot form at low temperature'], 'At low temperature the additions are irreversible, so the faster-forming product accumulates. The 1,4-adduct is actually more stable.'),
    ('Warming the 1,2-adduct of HBr and butadiene to 40 °C converts it mostly to the 1,4-adduct. Why?', 'Ionization is reversible at 40 °C, so the more stable product accumulates', ['The 1,4-adduct forms faster at higher temperature', 'Bromide migrates by an S<sub>N</sub>2 reaction', 'Heat breaks the C=C bond'], 'Thermodynamic control: the allylic bromide re-ionizes and the system settles on the lower-energy, internal alkene.'),
    ('Which feature makes maleic anhydride an excellent dienophile?', 'Two electron-withdrawing carbonyls lower its LUMO', ['It is a conjugated diene', 'It is aromatic', 'It has an s-cis conformation'], 'Normal-demand Diels–Alder reactions pair a diene HOMO with a dienophile LUMO; EWGs lower the LUMO and narrow the gap.'),
    ('In a Diels–Alder reaction, cis substituents on the dienophile end up', 'cis on the new ring', ['trans on the new ring', 'as a 50:50 mixture', 'on the diene carbons'], 'The reaction is concerted and suprafacial, so the dienophile’s geometry is preserved (stereospecific).'),
    ('Why is cyclopentadiene far more reactive in Diels–Alder reactions than buta-1,3-diene?', 'It is locked in the s-cis conformation', ['It is aromatic', 'It is a better dienophile', 'It is locked s-trans'], 'Butadiene spends most of its time s-trans and must rotate; cyclopentadiene’s ring holds it s-cis.'),
    ('The endo adduct of cyclopentadiene and maleic anhydride forms faster than the exo adduct because of', 'secondary orbital overlap between the carbonyls and the diene', ['less steric hindrance in the endo transition state', 'the endo product being more stable', 'a stepwise mechanism'], 'Endo is the kinetic product; exo is usually more stable. The extra overlap of the C=O π orbitals with C2/C3 of the diene stabilizes the endo transition state.'),
    ('How many π molecular orbitals does hexa-1,3,5-triene have?', '6', ['3', '4', '12'], 'N p orbitals combine into N MOs: six p orbitals, six π MOs (three bonding, three antibonding).'),
    ('In the allyl cation, where is the positive charge?', 'Shared equally by C1 and C3', ['On C2', 'Only on C1', 'Spread over all three carbons equally'], 'The empty orbital is ψ<sub>2</sub>, which has a node at C2; its lobes sit on C1 and C3.'),
    ('Which absorbs light at the longest wavelength?', 'octa-1,3,5,7-tetraene', ['hexa-1,3,5-triene', 'buta-1,3-diene', 'octa-1,7-diene'], 'λ<sub>max</sub> increases with the number of conjugated double bonds; isolated double bonds do not add up.'),
    ('UV absorption by a conjugated diene promotes an electron', 'from the HOMO to the LUMO (π → π*)', ['from a σ bond to a σ* orbital', 'from the LUMO to the HOMO', 'from a lone pair to σ*'], 'π → π* is the lowest-energy transition in a conjugated hydrocarbon.'),
    ('The C2–C3 bond in buta-1,3-diene is shorter than a typical C–C single bond because', 'the p orbitals overlap across it, giving partial double-bond character', ['C2 and C3 are sp hybridized', 'it is a double bond', 'of hyperconjugation with C–H bonds only'], 'Delocalization adds some π character between C2 and C3; also, sp<sup>2</sup>–sp<sup>2</sup> σ bonds are shorter than sp<sup>3</sup>–sp<sup>3</sup>.'),
    ('A Diels–Alder reaction forms how many new σ bonds?', '2', ['1', '3', '4'], 'Two new C–C σ bonds (diene C1 and C4 to the dienophile) and one new π bond (C2=C3).'),
    ('Heating dicyclopentadiene to about 170 °C regenerates cyclopentadiene. This is', 'a retro-Diels–Alder reaction', ['an electrocyclic ring closure', 'a [2+2] cycloaddition', 'a 1,4-addition'], 'Diels–Alder reactions are reversible at high temperature; entropy favors the two separate molecules.'),
]

def bank(B, n):
    def g_kind(r):
        pool = [('C=CC=CC', 'conjugated'), ('CC=CC=CC', 'conjugated'), ('C1=CC=CCC1', 'conjugated'), ('C=CC(=C)C', 'conjugated'), ('C=CC=O', 'conjugated'),
                ('C=CCC=C', 'isolated'), ('C=CCCC=C', 'isolated'), ('C1=CCC=CC1', 'isolated'), ('C=CCCCC=C', 'isolated'),
                ('C=C=CC', 'cumulated'), ('CC=C=CC', 'cumulated'), ('C=C=C', 'cumulated'), ('C=C=C1CCCC1', 'cumulated'), ('C=CC=CC=C', 'conjugated'), ('C=CC#N', 'conjugated')]
        s, k = r.choice(pool)
        return tq('How are the multiple bonds in this compound related?', k, [x for x in ['conjugated', 'isolated', 'cumulated', 'aromatic'] if x != k],
                  {'conjugated': 'The π bonds are separated by exactly one single bond, so their p orbitals overlap.', 'isolated': 'At least two sp<sup>3</sup> carbons separate the π bonds: no overlap.',
                   'cumulated': 'Both π bonds share one sp carbon (an allene); they are perpendicular and do not overlap.'}[k], stem=s)
    B.add('c1_kind', n, 'Conjugated, isolated or cumulated', g_kind, 15)
    def g_add(r):
        d, rg, p12, p14, wr = r.choice(ADD)
        cold = r.random() < 0.5
        p = p12 if cold else p14
        return mq('Buta-1,3-diene derivative + %s at %s. What is the major product?' % (rg, '−80 °C' if cold else '40 °C'), p, [p14 if cold else p12] + wr[:2],
                  ('Low temperature: kinetic control. The halide attacks the allylic cation at the carbon next to where H (or Br) added: the **1,2-adduct**.' if cold else
                   'Higher temperature: thermodynamic control. The more stable **1,4-adduct**, with the more substituted internal C=C, accumulates.') + ' The first electrophile always adds to an end carbon to give the more stable allylic cation.', stem=d)
    t = B.add('c1_add', n, '1,2- and 1,4-addition', g_add, 16); t['rush'] = True
    def g_da(r):
        d = r.choice(DIENES); dp = r.choice(DPH)
        p, others, dn, dd = da_q(d[0], dp[0])
        if not p: return None
        wr = list(others)
        if '#' not in dp[0] or 'C#N' in dp[0]:
            for sm in ['[C:1]=[C:2]-[C:3]=[C:4].[C:5]=[C:6]>>[C:1]1-[C:2](-[C:3]=[C:4])-[C:6]-[C:5]-1', '[C:1]=[C:2]-[C:3]=[C:4].[C:5]=[C:6]>>[C:1]1=[C:2]-[C:3]-[C:4]-[C:6]-[C:5]-1']:
                o = rxn(sm, d[0], dp[0])
                if o: wr.append(r.choice(o))
        sat = hydrogenate(p)
        if sat: wr.append(sat)
        wr = [w for w in dict.fromkeys(wr) if w and w != p]
        if len(wr) < 3: return None
        e = 'C1 and C4 of the diene bond to the two %s carbons; the new ring C=C sits between the old diene C2 and C3.' % ('alkyne' if '#' in dp[0] and 'C#N' not in dp[0] else 'alkene')
        if dn[1] and dd[2]: e += ' Regiochemistry: a %s-substituted diene gives the "%s" product.' % (dn[1], 'ortho' if dn[1] == 1 else 'para')
        if dp[0].startswith('COC(=O)C#'): e += ' With an alkyne dienophile the ring keeps a second C=C (a cyclohexa-1,4-diene).'
        return mq('What is the Diels–Alder product of %s and %s?' % (dn[2], dd[1]), p, wr[:3], e, stem=[d[0], dp[0]], ml=['diene', 'dienophile'])
    t = B.add('c1_da', n, 'Diels–Alder products', g_da, 60); t['rush'] = True
    def g_retro(r):
        d = r.choice(DIENES); dp = r.choice(DPH)
        p, others, dn, dd = da_q(d[0], dp[0])
        if not p: return None
        wr = []
        for _ in range(12):
            d2 = r.choice(DIENES); dp2 = r.choice(DPH)
            if (d2[0], dp2[0]) == (d[0], dp[0]): continue
            p2, _, _, _ = da_q(d2[0], dp2[0])
            if p2 and p2 != p: wr.append(d2[0] + '.' + dp2[0])
        wr = list(dict.fromkeys(wr))
        if len(wr) < 3: return None
        return mq('Which diene and dienophile combine to give this Diels–Alder product?', d[0] + '.' + dp[0], wr[:3],
                  'Find the cyclohexene ring and its C=C. The two ring carbons beside the C=C (allylic) and the C=C carbons came from the diene; the other two ring carbons, with their substituents, came from the dienophile. Answer: %s + %s.' % (dn[2], dd[1]), stem=p)
    B.add('c1_retro', n, 'Diels–Alder in reverse', g_retro, 40, lv=2)
    def g_react(r):
        good = ['C1=CCC=C1', 'C=C1CCCCC1=C', 'C=CC=C', 'C1=CC=CCC1', 'C=C(C)C(C)=C', 'COC=CC=C', 'C=CC(C)=C']
        bad = [('C=C1CCCC=C1', 'it is locked s-trans by the ring'), ('C=CCC=C', 'its double bonds are isolated, not conjugated'), ('C=C=CC', 'it is an allene (cumulated), not a conjugated diene'),
               ('c1ccccc1', 'it is aromatic; reacting would destroy its aromatic stabilization'), ('C=CCCC=C', 'its double bonds are isolated')]
        b, why = r.choice(bad)
        return mq('Which compound cannot act as the diene in a Diels–Alder reaction?', b, r.sample(good, 3), 'It cannot react because %s. The others can adopt (or are locked in) the s-cis conformation of a conjugated diene.' % why)
    B.add('c1_react', n, 'Which dienes react?', g_react, 25)
    def g_mo(r):
        sysm = [('ethene', 2, 2), ('buta-1,3-diene', 4, 4), ('hexa-1,3,5-triene', 6, 6), ('octa-1,3,5,7-tetraene', 8, 8), ('the allyl cation', 3, 2), ('the allyl radical', 3, 3), ('the allyl anion', 3, 4),
                ('the pentadienyl cation', 5, 4), ('the pentadienyl anion', 5, 6)]
        name, N, ne = r.choice(sysm)
        homo = (ne + 1) // 2; lumo = homo + 1 if ne % 2 == 0 else homo
        kind = r.choice(['homo', 'homonodes', 'lumo', 'count', 'excited'])
        if kind == 'homo':
            return fill('Which π MO is the HOMO of %s? Type the subscript n of ψ<sub>n</sub>.' % name, [homo], '%d p orbitals give ψ_{1}…ψ_{%d}; %d π electrons fill ψ_{1}%s. HOMO = ψ_{%d}.' % (N, N, ne, ('–ψ_{%d}' % homo) if homo > 1 else '', homo), 'number', 1e-9)
        if kind == 'homonodes':
            return fill('How many nodes does the HOMO of %s have?' % name, [homo - 1], 'HOMO = ψ_{%d}; ψ_{n} has n − 1 nodes, so **%d**.' % (homo, homo - 1), 'number', 1e-9)
        if kind == 'lumo':
            if ne % 2 and False: return None
            l = homo + 1 if ne % 2 == 0 else homo + 1
            if l > N: return None
            return fill('Which π MO is the LUMO of %s? Type n of ψ<sub>n</sub>.' % name, [l], 'Electrons fill up to ψ_{%d}%s; the lowest empty orbital is ψ_{%d}.' % (homo, ' (half-filled)' if ne % 2 else '', l), 'number', 1e-9)
        if kind == 'count':
            return fill('How many π molecular orbitals does %s have?' % name, [N], '%d conjugated p orbitals combine into %d π MOs.' % (N, N), 'number', 1e-9)
        if ne % 2 or N == 2 and False: return None
        return fill('In the first excited state of %s (one electron promoted by light), which MO is the new HOMO? Type n.' % name, [homo + 1], 'Light moves one electron from ψ_{%d} to ψ_{%d}, so the singly occupied ψ_{%d} becomes the highest occupied orbital.' % (homo, homo + 1, homo + 1), 'number', 1e-9)
    B.add('c1_mo', n, 'π molecular orbitals, HOMO and LUMO', g_mo, 40)
    def g_uv(r):
        pool = [('C=C', 1), ('C=CC=C', 2), ('C=CC=CC=C', 3), ('C=CC=CC=CC=C', 4), ('CC=CC=CC=CC=CC', 5), ('C=CCC=C', 1), ('C=CCCC=C', 1), ('C1=CC=CCC1', 2), ('C=CC=CCC=C', 2), ('CC(=C)C=C', 2)]
        xs = r.sample(pool, 4)
        mx = max(x[1] for x in xs)
        if sum(1 for x in xs if x[1] == mx) > 1: return None
        xs.sort(key=lambda x: -x[1])
        return mq('Which compound has the longest-wavelength UV absorption (largest λ<sub>max</sub>)?', xs[0][0], [x[0] for x in xs[1:]],
                  'The longest conjugated chain (%d conjugated C=C) has the smallest HOMO–LUMO gap. Isolated C=C bonds do not extend conjugation.' % xs[0][1])
    B.add('c1_uv', n, 'Conjugation and λ<sub>max</sub>', g_uv, 30)
    def g_cat(r):
        sets = [['[CH2+]c1ccccc1', '[CH2+]C=C', '[CH2+]CC', '[CH3+]'], ['C=C[C+](C)C', '[C+](C)(C)C', 'C[CH+]C', '[CH2+]C'], ['[CH2+]C=CC=C', '[CH2+]C=C', 'C[CH+]C', '[CH2+]CCC'],
                ['C=C[CH+]C', 'C[CH+]C', '[CH2+]CC', 'C=[CH+]'], ['C1=C[CH+]CC1', '[CH+]1CCCC1', '[CH2+]C1CCCC1', 'C1=[C+]CCC1']]
        s = r.choice(sets)
        return mq('Which carbocation is the most stable?', s[0], s[1:], 'Resonance beats hyperconjugation: an allylic (or benzylic) cation shares its charge over two or more carbons. Vinyl and primary cations are the least stable.')
    def g_nbs(r):
        pool = [('C1=CCCCC1', 'BrC1C=CCCC1', ['BrC1=CCCCC1', 'BrC1CCCCC1Br', 'BrC1CCCCC1']), ('C1=CCCC1', 'BrC1C=CCC1', ['BrC1=CCCC1', 'BrC1CCCC1Br', 'BrC1CCCC1']),
                ('C=CC', 'C=CCBr', ['CC(Br)CBr', 'BrC=CC', 'CC(C)Br']), ('Cc1ccccc1', 'BrCc1ccccc1', ['Cc1ccc(Br)cc1', 'Cc1ccccc1Br', 'BrC1(Br)C=CC=CC1C']),
                ('CCc1ccccc1', 'CC(Br)c1ccccc1', ['BrCCc1ccccc1', 'CCc1ccc(Br)cc1', 'C=Cc1ccccc1']), ('C1=CCC=C1', 'BrC1C=CC=C1', ['BrC1=CCC=C1', 'BrC1CC=CC1Br', 'C1=CC=CC1'])]
        s, p, wr = r.choice(pool)
        return mq('What is the product of NBS (1 equiv), light?', p, wr, 'NBS keeps the Br<sub>2</sub> concentration tiny, so radical substitution at the weakest C–H wins over addition to the C=C. The allylic or benzylic C–H gives a resonance-stabilized radical.', stem=s)
    B.add('c1_allyl', n, 'Allylic and benzylic intermediates', lambda r: g_cat(r) if r.random() < 0.45 else g_nbs(r), 11)
    def g_con(r):
        q, a, w, e = r.choice(CONCEPT)
        return mc(q, a, w, e)
    B.add('c1_concept', n, 'Conjugation and cycloaddition concepts', g_con, len(CONCEPT))

RANK = []
_r = random.Random('o2c1')
for _ in range(6):
    xs = [('C=CC=CC=CC=C', 290), ('C=CC=CC=C', 258), ('C=CC=C', 217), ('C=C', 171)]
    RANK.append(rankm('conj', 'Order by λ<sub>max</sub>, longest wavelength first.', [x[0] for x in xs], 'More conjugated C=C bonds, smaller HOMO–LUMO gap: 290 > 258 > 217 > 171 nm.', _r))
for s in [['C1=CCC=C1', 'C=CC=C', 'CC=CC=CC', 'C=C1CCCC=C1'], ['C=C1CCCCC1=C', 'C=C(C)C(C)=C', 'C=CC=C', 'C=CCC=C']]:
    RANK.append(rankm('conj', 'Order these dienes by Diels–Alder reactivity, fastest first.', s, 'Locked s-cis dienes react fastest; dienes that rarely adopt s-cis (or never: s-trans locked, isolated) are slowest or unreactive.', _r))
for s in [['O=C1OC(=O)C=C1', 'C=CC=O', 'CC=CC', 'C=C'], ['N#CC(C#N)=C(C#N)C#N', 'O=C1OC(=O)C=C1', 'C=CC(=O)OC', 'C=C']]:
    RANK.append(rankm('conj', 'Order these dienophiles by Diels–Alder reactivity, fastest first.', s, 'More (and stronger) electron-withdrawing groups lower the dienophile LUMO and speed the reaction; electron-rich or plain alkenes are slow.', _r))
for s in [['[CH2+]c1ccccc1', '[CH2+]C=C', 'C[CH+]C', '[CH2+]C'], ['C=C[C+](C)C', 'CC(C)=C[CH2+]', '[CH2+]C=C', '[CH2+]CC']]:
    RANK.append(rankm('conj', 'Order these carbocations from most to least stable.', s, 'Delocalization (benzylic, allylic) and substitution both stabilize; a primary cation with no resonance is worst.', _r))

TAP = []
SYNTH = []
