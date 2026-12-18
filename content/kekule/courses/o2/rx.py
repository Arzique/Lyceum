"""Reaction engine for the Organic Chemistry II course: small, explicit
functions that edit RDKit molecules (regiochemistry decided here, not left to
SMARTS), so product and distractor structures are always computed."""
from rdkit import Chem
from rdkit.Chem import AllChem
from mol import canon

def _cc_double(m):
    for b in m.GetBonds():
        if b.GetBondType() == Chem.BondType.DOUBLE and b.GetBeginAtom().GetSymbol() == 'C' and b.GetEndAtom().GetSymbol() == 'C' and not b.GetIsAromatic():
            return b
    return None
def _csub(a): return sum(1 for n in a.GetNeighbors() if n.GetSymbol() == 'C')

def _attach(rw, idx, grp):
    """attach group to atom idx: 'Br', 'Cl', 'I', 'F', 'O' (OH), 'OC' (OMe), 'N' (NH2), 'C' (Me), 'CN'"""
    if grp is None: return
    if grp == 'OC':
        o = rw.AddAtom(Chem.Atom(8)); c = rw.AddAtom(Chem.Atom(6)); rw.AddBond(idx, o, Chem.BondType.SINGLE); rw.AddBond(o, c, Chem.BondType.SINGLE); return
    if grp == 'CN':
        c = rw.AddAtom(Chem.Atom(6)); n = rw.AddAtom(Chem.Atom(7)); rw.AddBond(idx, c, Chem.BondType.SINGLE); rw.AddBond(c, n, Chem.BondType.TRIPLE); return
    z = {'Br': 35, 'Cl': 17, 'I': 53, 'F': 9, 'O': 8, 'N': 7, 'C': 6, 'S': 16}[grp]
    a = rw.AddAtom(Chem.Atom(z)); rw.AddBond(idx, a, Chem.BondType.SINGLE)

def alkene_add(smi, more, less):
    """add more-group to the more substituted alkene carbon, less-group to the other; returns canonical SMILES"""
    m = Chem.MolFromSmiles(smi); Chem.Kekulize(m, clearAromaticFlags=False)
    b = _cc_double(m)
    if b is None: return None
    a1, a2 = b.GetBeginAtom(), b.GetEndAtom()
    if _csub(a1) < _csub(a2): a1, a2 = a2, a1
    rw = Chem.RWMol(m); rw.GetBondWithIdx(b.GetIdx()).SetBondType(Chem.BondType.SINGLE)
    for at in (a1, a2): rw.GetAtomWithIdx(at.GetIdx()).SetNoImplicit(False); rw.GetAtomWithIdx(at.GetIdx()).SetNumExplicitHs(0)
    _attach(rw, a1.GetIdx(), more); _attach(rw, a2.GetIdx(), less)
    p = rw.GetMol(); Chem.SanitizeMol(p)
    return canon(Chem.MolToSmiles(p))
def alkene_sym(smi):
    m = Chem.MolFromSmiles(smi); b = _cc_double(m)
    return b is not None and _csub(b.GetBeginAtom()) == _csub(b.GetEndAtom())

def rxn(smarts, smi, other=None, allp=False):
    r = AllChem.ReactionFromSmarts(smarts)
    ms = (Chem.MolFromSmiles(smi),) if other is None else (Chem.MolFromSmiles(smi), Chem.MolFromSmiles(other))
    out = []
    for ps in r.RunReactants(ms):
        try:
            if allp:
                pp = []
                for p in ps:
                    p = Chem.Mol(p); Chem.SanitizeMol(p); pp.append(Chem.MolToSmiles(p))
                s = canon('.'.join(pp))
            else:
                p = Chem.Mol(ps[0]); Chem.SanitizeMol(p); s = canon(Chem.MolToSmiles(p))
        except Exception: continue
        if s not in out: out.append(s)
    return out
def rx1(smarts, smi, other=None, allp=False):
    o = rxn(smarts, smi, other, allp)
    return o[0] if len(o) == 1 else None

# common transformations
OZONE = '[C:1]=[C:2]>>([C:1]=O.[C:2]=O)'
def ozonolysis(smi): return rx1(OZONE, smi)
def hydrogenate(smi): return rx1('[C:1]=[C:2]>>[C:1][C:2]', smi)
def epoxide(smi): return rx1('[C:1]=[C:2]>>[C:1]1[C:2]O1', smi)
def diol(smi): return rx1('[C:1]=[C:2]>>[C:1](O)[C:2]O', smi)
def dibromide(smi): return rx1('[C:1]=[C:2]>>[C:1](Br)[C:2]Br', smi)
def halohydrin(smi): return alkene_add(smi, 'O', 'Br')

def alcohol_ox(smi, strong):
    """PCC (strong=False) or chromic acid (strong=True)"""
    m = Chem.MolFromSmiles(smi)
    if m.HasSubstructMatch(Chem.MolFromSmarts('[CH2;!$(C=*)][OX2H]')):
        return rx1('[CH2:1][OH:2]>>[CH1:1]=[O:2]', smi) if not strong else rx1('[CH2:1][OH:2]>>[C:1](=[O:2])O', smi)
    if m.HasSubstructMatch(Chem.MolFromSmarts('[CH1;!$(C=*)]([#6])([#6])[OX2H]')):
        return rx1('[CH1:1][OH:2]>>[C:1]=[O:2]', smi)
    return None

def _alk_score(s):
    m = Chem.MolFromSmiles(s); b = _cc_double(m)
    if b is None: return -1
    conj = any(n.GetIsAromatic() for a in (b.GetBeginAtom(), b.GetEndAtom()) for n in a.GetNeighbors())
    return _csub(b.GetBeginAtom()) + _csub(b.GetEndAtom()) + (2 if conj else 0)
def eliminations(smi, lg='[OX2H1,Cl,Br,I]'):
    """all alkenes from removing the leaving group and a β-H, most substituted (Zaitsev) first"""
    out = rxn('[C;!$(C=*):1]%s>>[C:1]' % '', smi) if False else []
    r = AllChem.ReactionFromSmarts('[C:1](-%s)-[C;!H0:2]>>[C:1]=[C:2]' % lg)
    res = []
    for ps in r.RunReactants((Chem.MolFromSmiles(smi),)):
        try:
            p = Chem.Mol(ps[0]); Chem.SanitizeMol(p); s = canon(Chem.MolToSmiles(p))
        except Exception: continue
        if s not in res: res.append(s)
    res.sort(key=lambda s: -_alk_score(s))
    return res
def zaitsev(smi, lg='[OX2H1,Cl,Br,I]'):
    e = eliminations(smi, lg)
    if not e: return None
    if len(e) > 1 and _alk_score(e[0]) == _alk_score(e[1]): return e[0]
    return e[0]
def hofmann(smi, lg='[OX2H1,Cl,Br,I]'):
    e = eliminations(smi, lg)
    return e[-1] if e else None

# ---------- reagent registry for synthesis puzzles and "which reagent" questions ----------
REAG = {}
def reagent(key, label, fn): REAG[key] = (label, fn)
def apply(key, smi):
    try: return REAG[key][1](smi)
    except Exception: return None
reagent('HBr', 'HBr', lambda s: alkene_add(s, 'Br', None))
reagent('HCl', 'HCl', lambda s: alkene_add(s, 'Cl', None))
reagent('HBrROOR', 'HBr, ROOR (peroxides)', lambda s: None if alkene_sym(s) else alkene_add(s, None, 'Br'))
reagent('H3O', 'H<sub>2</sub>O, H<sub>2</sub>SO<sub>4</sub>', lambda s: alkene_add(s, 'O', None))
reagent('HB', '1. BH<sub>3</sub>·THF; 2. H<sub>2</sub>O<sub>2</sub>, NaOH', lambda s: alkene_add(s, None, 'O'))
reagent('Br2', 'Br<sub>2</sub>, CH<sub>2</sub>Cl<sub>2</sub>', lambda s: dibromide(s) if _cc_double(Chem.MolFromSmiles(s)) else None)
reagent('Br2H2O', 'Br<sub>2</sub>, H<sub>2</sub>O', lambda s: halohydrin(s) if _cc_double(Chem.MolFromSmiles(s)) else None)
reagent('H2', 'H<sub>2</sub>, Pd/C', lambda s: hydrogenate(s))
reagent('mCPBA', 'mCPBA', lambda s: epoxide(s))
reagent('OsO4', '1. OsO<sub>4</sub>; 2. NaHSO<sub>3</sub>', lambda s: diol(s))
reagent('O3', '1. O<sub>3</sub>; 2. (CH<sub>3</sub>)<sub>2</sub>S', lambda s: ozonolysis(s))
reagent('PCC', 'PCC, CH<sub>2</sub>Cl<sub>2</sub>', lambda s: alcohol_ox(s, False))
reagent('Jones', 'Na<sub>2</sub>Cr<sub>2</sub>O<sub>7</sub>, H<sub>2</sub>SO<sub>4</sub>', lambda s: alcohol_ox(s, True))
reagent('PBr3', 'PBr<sub>3</sub>', lambda s: rx1('[C;!$(C=*):1][OH]>>[C:1]Br', s))
reagent('SOCl2', 'SOCl<sub>2</sub>, pyridine', lambda s: rx1('[C;!$(C=*):1][OH]>>[C:1]Cl', s))
reagent('H2SO4heat', 'conc. H<sub>2</sub>SO<sub>4</sub>, heat', lambda s: zaitsev(s, '[OX2H1]'))
reagent('tBuOK', 'KOC(CH<sub>3</sub>)<sub>3</sub>, heat', lambda s: hofmann(s, '[Cl,Br,I]'))
reagent('NaOEt', 'NaOCH<sub>2</sub>CH<sub>3</sub>, heat', lambda s: zaitsev(s, '[Cl,Br,I]'))
reagent('NaCN', 'NaCN, DMSO', lambda s: rx1('[CH2,CH3;!$(C=*):1][Cl,Br,I]>>[C:1]C#N', s))

# ---------- electrophilic aromatic substitution ----------
from rdkit.Chem import rdmolops
def sub_class(m, ring_atom, a):
    """classify the substituent attached through atom a: returns (kind, weight) with kind 'op' or 'm'"""
    s = a.GetSymbol(); ch = a.GetFormalCharge()
    nb = [x for x in a.GetNeighbors() if x.GetIdx() != ring_atom]
    def dbl_o(x): return any(b.GetBondType() == Chem.BondType.DOUBLE and b.GetOtherAtom(x).GetSymbol() == 'O' for b in x.GetBonds())
    if s in ('F', 'Cl', 'Br', 'I'): return ('op', 2, 'halogen: weakly deactivating, ortho/para')
    if s == 'N':
        if ch == 1: return ('m', 1, 'strongly deactivating, meta')
        if any(dbl_o(x) for x in nb if x.GetSymbol() == 'C'): return ('op', 6, 'amide N: moderately activating, ortho/para')
        return ('op', 10, 'amino group: strongly activating, ortho/para')
    if s == 'O':
        if ch == -1: return ('op', 11, 'oxide: strongly activating, ortho/para')
        if a.GetTotalNumHs() == 1: return ('op', 10, 'OH: strongly activating, ortho/para')
        if any(dbl_o(x) for x in nb if x.GetSymbol() == 'C'): return ('op', 5, 'ester O: moderately activating, ortho/para')
        return ('op', 7, 'alkoxy: strongly/moderately activating, ortho/para')
    if s == 'S': return ('m', 1, 'SO₃H: strongly deactivating, meta')
    if s == 'C':
        if a.GetIsAromatic(): return ('op', 3, 'aryl: weakly activating, ortho/para')
        if dbl_o(a): return ('m', 1, 'carbonyl: moderately deactivating, meta')
        if any(b.GetBondType() == Chem.BondType.TRIPLE for b in a.GetBonds()): return ('m', 1, 'cyano: strongly deactivating, meta')
        if sum(1 for x in nb if x.GetSymbol() == 'F') >= 3: return ('m', 1, 'CF₃: strongly deactivating, meta')
        if any(b.GetBondType() == Chem.BondType.DOUBLE for b in a.GetBonds()): return ('op', 3, 'vinyl: weakly activating, ortho/para')
        return ('op', 3, 'alkyl: weakly activating, ortho/para')
    return ('op', 1, '')
def ring_subs(smi):
    m = Chem.MolFromSmiles(smi)
    ri = m.GetRingInfo()
    ring = next(set(r) for r in ri.AtomRings() if len(r) == 6 and all(m.GetAtomWithIdx(i).GetIsAromatic() for i in r))
    subs = []
    for i in ring:
        for x in m.GetAtomWithIdx(i).GetNeighbors():
            if x.GetIdx() not in ring: subs.append((i, x.GetIdx()) + sub_class(m, i, x))
    return m, ring, subs
def eas_sites(smi):
    """scores for each free ring CH; returns list of (score, ring idx, notes)"""
    m, ring, subs = ring_subs(smi)
    dm = rdmolops.GetDistanceMatrix(m)
    out = []
    for p in ring:
        a = m.GetAtomWithIdx(p)
        if a.GetTotalNumHs() == 0: continue
        sc, ortho_n = 0.0, 0
        for (ri_, sa, kind, w, why) in subs:
            d = int(dm[p][ri_])
            rel = {1: 'o', 2: 'm', 3: 'p'}[d]
            if rel == 'o': ortho_n += 1
            if kind == 'op' and rel in 'op': sc += w + (0.5 if rel == 'p' else 0)
            if kind == 'm' and rel == 'm': sc += w
            bulky = m.GetAtomWithIdx(sa).GetSymbol() == 'C' and m.GetAtomWithIdx(sa).GetDegree() >= 4
            if rel == 'o' and bulky: sc -= 2.5
        if ortho_n >= 2: sc -= 4
        out.append((sc, p))
    out.sort(reverse=True)
    return m, ring, subs, out
EAS_E = {'Br': ('Br', 'Br<sub>2</sub>, FeBr<sub>3</sub>'), 'Cl': ('Cl', 'Cl<sub>2</sub>, AlCl<sub>3</sub>'), 'NO2': ('[N+](=O)[O-]', 'HNO<sub>3</sub>, H<sub>2</sub>SO<sub>4</sub>'),
         'SO3H': ('S(=O)(=O)O', 'SO<sub>3</sub>, H<sub>2</sub>SO<sub>4</sub>'), 'Ac': ('C(C)=O', 'CH<sub>3</sub>COCl, AlCl<sub>3</sub>'), 'Me': ('C', 'CH<sub>3</sub>Cl, AlCl<sub>3</sub>'),
         'Et': ('CC', 'CH<sub>3</sub>CH<sub>2</sub>Cl, AlCl<sub>3</sub>'), 'iPr': ('C(C)C', '(CH<sub>3</sub>)<sub>2</sub>CHCl, AlCl<sub>3</sub>'), 'tBu': ('C(C)(C)C', '(CH<sub>3</sub>)<sub>3</sub>CCl, AlCl<sub>3</sub>'),
         'Prop': ('C(=O)CC', 'CH<sub>3</sub>CH<sub>2</sub>COCl, AlCl<sub>3</sub>'), 'Bz': ('C(=O)c1ccccc1', 'C<sub>6</sub>H<sub>5</sub>COCl, AlCl<sub>3</sub>')}
def add_at(m, p, frag):
    rw = Chem.RWMol(m)
    f = Chem.MolFromSmiles(frag)
    combo = Chem.RWMol(Chem.CombineMols(rw, f))
    combo.AddBond(p, m.GetNumAtoms(), Chem.BondType.SINGLE)
    a = combo.GetAtomWithIdx(p); a.SetNoImplicit(False); a.SetNumExplicitHs(0)
    out = combo.GetMol(); Chem.SanitizeMol(out)
    return canon(Chem.MolToSmiles(out))
def eas_ok(smi, E):
    m, ring, subs = ring_subs(smi)
    if E in ('Ac', 'Me', 'Et', 'iPr', 'tBu', 'Prop', 'Bz'):
        if any(k == 'm' for (_, _, k, w, _) in subs): return False, 'Friedel–Crafts reactions fail on rings with a meta-directing (moderately or strongly deactivating) group.'
        if any(m.GetAtomWithIdx(sa).GetSymbol() == 'N' and w >= 10 for (_, sa, k, w, _) in subs): return False, 'Friedel–Crafts reactions fail with amino groups: the N lone pair binds AlCl<sub>3</sub> and turns the group into a strong deactivator.'
    if E in ('NO2', 'SO3H') and any(m.GetAtomWithIdx(sa).GetSymbol() == 'N' and w >= 10 for (_, sa, k, w, _) in subs): return False, 'In strong acid the amino group is protonated (–NH<sub>3</sub><sup>+</sup>, a meta director) and the ring is oxidized; protect it as an amide first.'
    return True, ''
def eas(smi, E):
    """major monosubstitution product (para preferred for o/p directors) or None"""
    ok, _ = eas_ok(smi, E)
    if not ok: return None
    m, ring, subs, sc = eas_sites(smi)
    if not sc: return None
    best = sc[0][0]
    tops = {add_at(m, p, EAS_E[E][0]) for s, p in sc if abs(s - best) < 1e-6}
    if len(tops) != 1: return None
    return tops.pop()
def eas_all(smi, E):
    m, ring, subs, sc = eas_sites(smi)
    return list(dict.fromkeys(add_at(m, p, EAS_E[E][0]) for s, p in sc))
def eas_major_sites(smi, tol=1.0):
    """ring indices of the main sites, counting ortho and para of an o/p director as main"""
    m, ring, subs, sc = eas_sites(smi)
    best = sc[0][0]
    return [p for s, p in sc if s >= best - tol]
for k, (frag, lab) in EAS_E.items():
    reagent('EAS_' + k, lab, (lambda kk: lambda s: eas(s, kk))(k))
def side_ox(smi):
    """KMnO4, heat: every alkyl chain on an aromatic ring whose benzylic carbon has an H becomes COOH"""
    cur = smi; changed = False
    for _ in range(4):
        m = Chem.MolFromSmiles(cur)
        hits = [h for h in m.GetSubstructMatches(Chem.MolFromSmarts('[c][CX4;!H0]'))]
        if not hits: break
        ca, cb = hits[0]
        from collections import deque
        remove, seen, q = {cb}, {ca, cb}, deque(n.GetIdx() for n in m.GetAtomWithIdx(cb).GetNeighbors() if n.GetIdx() != ca)
        while q:
            x = q.popleft()
            if x in seen: continue
            seen.add(x)
            at = m.GetAtomWithIdx(x)
            if at.GetIsAromatic() or at.IsInRing(): return None
            remove.add(x); q.extend(n.GetIdx() for n in at.GetNeighbors())
        rw = Chem.RWMol(m); rw.GetAtomWithIdx(ca).SetAtomMapNum(99)
        for x in sorted(remove, reverse=True): rw.RemoveAtom(x)
        mm = rw.GetMol(); Chem.SanitizeMol(mm)
        idx = next(a.GetIdx() for a in mm.GetAtoms() if a.GetAtomMapNum() == 99)
        mm.GetAtomWithIdx(idx).SetAtomMapNum(0)
        cur = add_at(mm, idx, 'C(=O)O'); changed = True
    return canon(cur) if changed else None
def nbs(smi):
    m = Chem.MolFromSmiles(smi)
    best = None
    for patt in ['[c:1][CX4;H1:2]', '[c:1][CX4;H2:2]', '[c:1][CX4;H3:2]']:
        o = rxn(patt + '>>' + patt.replace(';H1', '').replace(';H2', '').replace(';H3', '').replace('[CX4', '[C') + 'Br', smi)
        if o: return o[0]
    return None
reagent('KMnO4', 'KMnO<sub>4</sub>, H<sub>2</sub>O, heat', side_ox)
reagent('NBS', 'NBS, hν', nbs)
reagent('Clem', 'Zn(Hg), HCl, heat', lambda s: rx1('[c:1][CX3:2](=O)[#6:3]>>[c:1][C:2][#6:3]', s))
reagent('FeHCl', 'Fe, HCl; then NaOH', lambda s: rx1('[c:1][N+](=O)[O-]>>[c:1]N', s))
reagent('H2PdArom', 'H<sub>2</sub>, Pd/C', lambda s: rx1('[c:1][N+](=O)[O-]>>[c:1]N', s) or rx1('[C:1]=[C:2]>>[C:1][C:2]', s))
reagent('Ac2Opyr', '(CH<sub>3</sub>CO)<sub>2</sub>O, pyridine', lambda s: rx1('[c:1][NH2]>>[c:1]NC(C)=O', s))
reagent('amidehyd', 'H<sub>3</sub>O<sup>+</sup>, heat', lambda s: rx1('[c:1]NC(C)=O>>[c:1]N', s))
reagent('desulf', 'dilute H<sub>2</sub>SO<sub>4</sub>, heat', lambda s: rx1('[c:1]S(=O)(=O)O>>[cH:1]', s))

# ---------- aldehydes and ketones ----------
AK = '[CX3;!$(C-[O,N,S,Cl,Br]);!$(C=C);$(C=O):1]=[O:2]'   # aldehyde/ketone carbonyl carbon
def ak(prod, smi):
    o = rxn(AK + '>>' + prod, smi)
    return o[0] if len(o) == 1 else None
reagent('NaBH4', 'NaBH<sub>4</sub>, CH<sub>3</sub>OH', lambda s: ak('[C:1]-[O:2]', s))
reagent('LiAlH4k', '1. LiAlH<sub>4</sub>; 2. H<sub>3</sub>O<sup>+</sup>', lambda s: ak('[C:1]-[O:2]', s))
for R, lab in [('C', 'CH<sub>3</sub>MgBr'), ('CC', 'CH<sub>3</sub>CH<sub>2</sub>MgBr'), ('c1ccccc1', 'C<sub>6</sub>H<sub>5</sub>MgBr'), ('C=C', 'CH<sub>2</sub>=CHMgBr'), ('CC(C)', '(CH<sub>3</sub>)<sub>2</sub>CHMgBr')]:
    reagent('RMgBr_' + R, '1. %s, ether; 2. H<sub>3</sub>O<sup>+</sup>' % lab, (lambda RR: lambda s: ak('[C:1](-%s)-[O:2]' % RR, s))(R))
reagent('HCN', 'NaCN, HCl (HCN)', lambda s: ak('[C:1](-C#N)-[O:2]', s))
reagent('acetalMe', 'CH<sub>3</sub>OH (excess), H<sup>+</sup>', lambda s: ak('[C:1](-OC)-OC.[O:2]', s) and canon(ak('[C:1](-OC)-OC.[O:2]', s).split('.')[0] if '.' in ak('[C:1](-OC)-OC.[O:2]', s) else ak('[C:1](-OC)-OC.[O:2]', s)))
reagent('acetalEG', 'HOCH<sub>2</sub>CH<sub>2</sub>OH, H<sup>+</sup>', lambda s: _drop_o(ak('[C:1]1-OCCO1.[O:2]', s)))
reagent('hydrate', 'H<sub>2</sub>O', lambda s: ak('[C:1](-O)-[O:2]', s))
reagent('imineMe', 'CH<sub>3</sub>NH<sub>2</sub>, mild H<sup>+</sup>', lambda s: _drop_o(ak('[C:1]=NC.[O:2]', s)))
reagent('oxime', 'NH<sub>2</sub>OH, mild H<sup>+</sup>', lambda s: _drop_o(ak('[C:1]=NO.[O:2]', s)))
reagent('hydrazone', 'NH<sub>2</sub>NH<sub>2</sub>, mild H<sup>+</sup>', lambda s: _drop_o(ak('[C:1]=NN.[O:2]', s)))
reagent('wittig1', 'Ph<sub>3</sub>P=CH<sub>2</sub>', lambda s: _drop_o(ak('[C:1]=C.[O:2]', s)))
reagent('wittig2', 'Ph<sub>3</sub>P=CHCH<sub>3</sub>', lambda s: _drop_o(ak('[C:1]=CC.[O:2]', s)))
reagent('WK', 'H<sub>2</sub>NNH<sub>2</sub>, KOH, heat', lambda s: _drop_o(ak('[C:1].[O:2]', s)))
reagent('redam', 'CH<sub>3</sub>NH<sub>2</sub>, NaBH<sub>3</sub>CN', lambda s: _drop_o(ak('[C:1]NC.[O:2]', s)))
def _drop_o(x):
    if not x: return None
    parts = [p for p in x.split('.') if p not in ('O', '[OH2]')]
    return canon('.'.join(parts)) if parts else None
def enamine(smi, amine='N1CCCC1'):
    for h in ('H2', 'H1', 'H3'):
        o = rxn('[CX3;!$(C-[O,N,S,Cl,Br]);$(C=O):1](=[O:2])-[CX4;%s:3]>>[C:1](%s)=[C:3].[O:2]' % (h, amine), smi)
        o = [x for x in dict.fromkeys(_drop_o(y) for y in o) if x]
        if o: return o[0]
    return None
reagent('enamine', 'pyrrolidine, mild H<sup>+</sup>', enamine)
reagent('tollens', 'Ag<sub>2</sub>O, NH<sub>3</sub>, H<sub>2</sub>O (Tollens)', lambda s: rx1('[CX3H1;!$(C-[O,N]):1]=[O:2]>>[C:1](=[O:2])O', s))

# ---------- carboxylic acids and derivatives ----------
ACYL = {
    'chloride': '[CX3:1](=[O:2])-[Cl]', 'anhydride': '[CX3:1](=[O:2])-[OX2]-[CX3]=O', 'ester': '[CX3:1](=[O:2])-[OX2]-[#6;!$(C=O)]',
    'acid': '[CX3:1](=[O:2])-[OX2H1]', 'amide': '[CX3:1](=[O:2])-[NX3]', 'nitrile': '[CX2:1]#[NX1:2]'}
def acyl_class(smi):
    m = Chem.MolFromSmiles(smi)
    for k in ('chloride', 'anhydride', 'ester', 'acid', 'amide', 'nitrile'):
        if m.HasSubstructMatch(Chem.MolFromSmarts(ACYL[k])): return k
    return None
def _major(prods):
    """from 'A.B' strings keep the fragment with the most heavy atoms unless keepall"""
    out = []
    for p in prods:
        fr = sorted(p.split('.'), key=lambda x: -Chem.MolFromSmiles(x).GetNumHeavyAtoms())
        out.append(canon(fr[0]))
    out = list(dict.fromkeys(out))
    return out[0] if len(out) == 1 else None
def acyl_sub(smi, nu):
    """replace the leaving group of an acid derivative by nu (SMILES fragment); keeps the acyl part"""
    k = acyl_class(smi)
    if k in (None, 'nitrile'): return None
    lg = {'chloride': '[CX3:1](=[O:2])-Cl', 'anhydride': '[CX3:1](=[O:2])-[OX2:3]-[CX3:4]=[O:5]', 'ester': '[CX3:1](=[O:2])-[OX2:3]-[#6;!$(C=O):4]',
          'acid': '[CX3:1](=[O:2])-[OX2H1:3]', 'amide': '[CX3:1](=[O:2])-[NX3:3]'}[k]
    keep = {'chloride': '', 'anhydride': '.[O:3][C:4]=[O:5]', 'ester': '.[O:3][#6:4]', 'acid': '.[O:3]', 'amide': '.[N:3]'}[k]
    o = rxn(lg + '>>([C:1](=[O:2])' + nu + keep + ')', smi)
    return _major(o) if o else None
def acyl_red(smi, kind):
    """kind: 'alc' (LiAlH4 to alcohol / amide to amine), 'ald' (DIBAL / LiAlH(OtBu)3)"""
    k = acyl_class(smi)
    if k == 'nitrile':
        return rx1('[CX2:1]#[NX1:2]>>[CH2:1][NH2:2]', smi) if kind == 'alc' else _major(rxn('[CX2:1]#[NX1:2]>>[CH1:1]=O.[N:2]', smi))
    if k == 'amide' and kind == 'alc': return _major(rxn('[CX3:1](=[O:2])-[NX3:3]>>[CH2:1]-[N:3].[O:2]', smi))
    if k in ('ester', 'chloride', 'anhydride', 'acid'):
        prod = '[CH2:1]-[OH:2]' if kind == 'alc' else '[CH1:1]=[O:2]'
        lg = {'chloride': '[CX3:1](=[O:2])-Cl', 'anhydride': '[CX3:1](=[O:2])-[OX2]-[CX3]=O', 'ester': '[CX3:1](=[O:2])-[OX2:3]-[#6;!$(C=O):4]', 'acid': '[CX3:1](=[O:2])-[OX2H1]'}[k]
        keep = '.[O:3][#6:4]' if k == 'ester' else ''
        o = rxn(lg + '>>(' + prod + keep + ')', smi)
        if not o: return None
        if k == 'ester' and kind == 'alc': return canon(o[0]) if len(set(o)) == 1 else None
        return _major(o)
        return _major(o)
    return None
def acyl_grig(smi, R):
    k = acyl_class(smi)
    if k == 'nitrile': return _major(rxn('[CX2:1]#[NX1:2]>>[C:1](%s)=O.[N:2]' % R, smi))
    lg = {'chloride': '[CX3:1](=[O:2])-Cl', 'ester': '[CX3:1](=[O:2])-[OX2:3]-[#6;!$(C=O):4]', 'anhydride': None, 'acid': None, 'amide': None}.get(k)
    if not lg: return None
    keep = '.[O:3][#6:4]' if k == 'ester' else ''
    return _major(rxn(lg + '>>([C:1](%s)(%s)-[OH:2]%s)' % (R, R, keep), smi))
def gilman(smi, R):
    if acyl_class(smi) != 'chloride': return None
    return rx1('[CX3:1](=[O:2])-Cl>>[C:1](=[O:2])%s' % R, smi)
reagent('SOCl2a', 'SOCl<sub>2</sub>', lambda s: acyl_sub(s, 'Cl') if acyl_class(s) == 'acid' else None)
reagent('H2Oa', 'H<sub>2</sub>O (pyridine)', lambda s: acyl_sub(s, 'O') if acyl_class(s) in ('chloride', 'anhydride') else None)
reagent('MeOHpyr', 'CH<sub>3</sub>OH, pyridine', lambda s: acyl_sub(s, 'OC') if acyl_class(s) in ('chloride', 'anhydride') else None)
reagent('EtOHH', 'CH<sub>3</sub>CH<sub>2</sub>OH, H<sub>2</sub>SO<sub>4</sub>, heat', lambda s: acyl_sub(s, 'OCC') if acyl_class(s) in ('acid', 'ester') else None)
reagent('NH3a', 'NH<sub>3</sub> (excess)', lambda s: acyl_sub(s, 'N') if acyl_class(s) in ('chloride', 'anhydride', 'ester') else None)
reagent('Me2NH', '(CH<sub>3</sub>)<sub>2</sub>NH (2 equiv)', lambda s: acyl_sub(s, 'N(C)C') if acyl_class(s) in ('chloride', 'anhydride') else None)
reagent('NaOHsap', '1. NaOH, H<sub>2</sub>O, heat; 2. H<sub>3</sub>O<sup>+</sup>', lambda s: acyl_sub(s, 'O') if acyl_class(s) in ('ester', 'amide', 'chloride', 'anhydride') else (_major(rxn('[CX2:1]#[NX1:2]>>[C:1](=O)O.[N:2]', s)) if acyl_class(s) == 'nitrile' else None))
reagent('H3Oheat', 'H<sub>3</sub>O<sup>+</sup>, heat', lambda s: acyl_sub(s, 'O') if acyl_class(s) in ('ester', 'amide', 'anhydride', 'chloride') else (_major(rxn('[CX2:1]#[NX1:2]>>[C:1](=O)O.[N:2]', s)) if acyl_class(s) == 'nitrile' else None))
reagent('LiAlH4a', '1. LiAlH<sub>4</sub>; 2. H<sub>2</sub>O', lambda s: acyl_red(s, 'alc'))
reagent('DIBAL', '1. DIBAL-H, −78 °C; 2. H<sub>2</sub>O', lambda s: acyl_red(s, 'ald') if acyl_class(s) in ('ester', 'nitrile') else None)
reagent('LTBA', 'LiAlH(Ot-Bu)<sub>3</sub>, −78 °C', lambda s: acyl_red(s, 'ald') if acyl_class(s) == 'chloride' else None)
reagent('MeMgBr2', '1. CH<sub>3</sub>MgBr (excess); 2. H<sub>3</sub>O<sup>+</sup>', lambda s: acyl_grig(s, 'C'))
reagent('PhMgBr2', '1. C<sub>6</sub>H<sub>5</sub>MgBr (excess); 2. H<sub>3</sub>O<sup>+</sup>', lambda s: acyl_grig(s, 'c1ccccc1'))
reagent('Me2CuLi', '(CH<sub>3</sub>)<sub>2</sub>CuLi', lambda s: gilman(s, 'C'))
reagent('Et2CuLi', '(CH<sub>3</sub>CH<sub>2</sub>)<sub>2</sub>CuLi', lambda s: gilman(s, 'CC'))
reagent('dehyd', 'SOCl<sub>2</sub>, heat (or P<sub>4</sub>O<sub>10</sub>)', lambda s: rx1('[CX3:1](=O)[NH2]>>[C:1]#N', s))
reagent('NaCNalk', 'NaCN, DMSO', lambda s: rx1('[CH2,CH3;!$(C=*):1][Cl,Br,I]>>[C:1]C#N', s))
