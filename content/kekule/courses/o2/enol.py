"""Enol/enolate reaction engine (RDKit graph edits). All functions take and return canonical SMILES (or None)."""
from rdkit import Chem
from mol import canon

CO = Chem.MolFromSmarts('[CX3;!$(C(=O)[OH1]);!$(C(=O)[O-])]=[OX1]')

def _m(s): return Chem.MolFromSmiles(s)
def _fin(rw, keep=None):
    m = rw.GetMol() if hasattr(rw, 'GetMol') else rw
    for a in m.GetAtoms():
        if a.GetSymbol() == 'C' and not a.GetIsAromatic(): a.SetNoImplicit(False); a.SetNumExplicitHs(0)
    try: Chem.SanitizeMol(m)
    except Exception: return None
    if keep is not None:
        for fr in Chem.GetMolFrags(m):
            if keep in fr: return canon(Chem.MolFragmentToSmiles(m, atomsToUse=list(fr)))
    s = Chem.MolToSmiles(m)
    return canon(s) if Chem.MolFromSmiles(s) else None

def kind(m, c):
    """kind of carbonyl carbon c: ald, ket, ester, acid, amide, other"""
    a = m.GetAtomWithIdx(c); hs = a.GetTotalNumHs()
    nb = [n for n in a.GetNeighbors() if not (n.GetSymbol() == 'O' and m.GetBondBetweenAtoms(c, n.GetIdx()).GetBondTypeAsDouble() == 2)]
    syms = [n.GetSymbol() for n in nb]
    if 'N' in syms: return 'amide'
    if 'O' in syms:
        o = [n for n in nb if n.GetSymbol() == 'O'][0]
        return 'acid' if o.GetTotalNumHs() else 'ester'
    if 'Cl' in syms: return 'chloride'
    if hs: return 'ald'
    return 'ket'

def carbonyls(smi):
    m = _m(smi)
    return [(c, o, kind(m, c)) for c, o in m.GetSubstructMatches(CO)]

def alphas(smi, c=None):
    """alpha carbons with H: list of (alphaIdx, carbonylIdx, nH, nC)"""
    m = _m(smi); out = []
    for cc, o, k in carbonyls(smi):
        if c is not None and cc != c: continue
        for n in m.GetAtomWithIdx(cc).GetNeighbors():
            if n.GetSymbol() == 'C' and not n.GetIsAromatic() and n.GetHybridization() == Chem.HybridizationType.SP3 and n.GetTotalNumHs() > 0:
                out.append((n.GetIdx(), cc, n.GetTotalNumHs(), sum(1 for x in n.GetNeighbors() if x.GetSymbol() == 'C')))
    return out

def alkylate_at(smi, a, R):
    m = _m(smi); f = _m(R)
    rw = Chem.RWMol(Chem.CombineMols(m, f))
    rw.AddBond(a, m.GetNumAtoms(), Chem.BondType.SINGLE)
    return _fin(rw)

def enolate_site(smi, mode='kinetic'):
    """alpha carbon used: kinetic = least substituted (most H), thermo = most substituted. Unique or None."""
    al = [x for x in alphas(smi) if kind(_m(smi), x[1]) in ('ket', 'ald', 'ester', 'nitrile')]
    if not al: return None
    key = (lambda x: (x[3], -x[2])) if mode == 'kinetic' else (lambda x: (-x[3], x[2]))
    al.sort(key=key)
    best = [x for x in al if key(x) == key(al[0])]
    prods = {alkylate_at(smi, x[0], 'C') for x in best}
    return best[0][0] if len(prods) == 1 else None

def alkylate(smi, R, mode='kinetic'):
    a = enolate_site(smi, mode)
    return None if a is None else alkylate_at(smi, a, R)

def halogenate(smi, X='Br', mode='acid'):
    """acid: one X on the more substituted alpha C. Returns None for methyl ketones under base (haloform)."""
    if mode == 'acid':
        a = enolate_site(smi, 'thermo')
        return None if a is None else alkylate_at(smi, a, X)
    return None

def haloform(smi):
    """methyl ketone -> carboxylic acid (after workup)"""
    m = _m(smi); patt = Chem.MolFromSmarts('[CH3][CX3](=O)[#6]')
    hits = m.GetSubstructMatches(patt)
    if len(hits) != 1: return None
    me, c, o, r = hits[0]
    rw = Chem.RWMol(m); rw.RemoveBond(me, c)
    rw.AddAtom(Chem.Atom(8)); rw.AddBond(c, rw.GetNumAtoms() - 1, Chem.BondType.SINGLE)
    return _fin(rw, keep=c)

def hvz(smi, X='Br'):
    m = _m(smi); patt = Chem.MolFromSmarts('[CX4;!H0][CX3](=O)[OH1]')
    hits = m.GetSubstructMatches(patt)
    if len(hits) != 1: return None
    return alkylate_at(smi, hits[0][0], X)

def _join(d, a, e, c, mode):
    """bond alpha a of donor d to carbonyl c of acceptor e (index offset). mode: add | cond | claisen"""
    md, me = _m(d), _m(e); off = md.GetNumAtoms()
    rw = Chem.RWMol(Chem.CombineMols(md, me))
    return _edit(rw, a, c + off, mode)

def _edit(rw, a, c, mode):
    o = [n.GetIdx() for n in rw.GetAtomWithIdx(c).GetNeighbors() if n.GetSymbol() == 'O' and rw.GetBondBetweenAtoms(c, n.GetIdx()).GetBondTypeAsDouble() == 2][0]
    rw.AddBond(a, c, Chem.BondType.SINGLE)
    if mode == 'claisen':
        lo = [n.GetIdx() for n in rw.GetAtomWithIdx(c).GetNeighbors() if n.GetSymbol() == 'O' and n.GetIdx() != o]
        if not lo: return None
        rw.RemoveBond(c, lo[0])
        return _fin(rw, keep=c)
    rw.GetBondBetweenAtoms(c, o).SetBondType(Chem.BondType.SINGLE)
    if mode == 'cond':
        A = rw.GetAtomWithIdx(a)
        m0 = rw.GetMol();
        try: Chem.SanitizeMol(m0)
        except Exception: return None
        if m0.GetAtomWithIdx(a).GetTotalNumHs() == 0: return None
        rw.RemoveBond(c, o)
        rw.GetBondBetweenAtoms(a, c).SetBondType(Chem.BondType.DOUBLE)
        return _fin(rw, keep=c)
    return _fin(rw)

def aldol(d, e=None, cond=False, mode='kinetic'):
    """donor d enolate (kinetic site unless mode) adds to acceptor e's aldehyde/ketone C=O. e=None: self-aldol."""
    e = e or d
    a = enolate_site(d, mode)
    if a is None: return None
    acc = [c for c, o, k in carbonyls(e) if k in ('ald', 'ket')]
    if len(acc) != 1: return None
    return _join(d, a, e, acc[0], 'cond' if cond else 'add')

def claisen(d, e=None):
    e = e or d
    al = [x for x in alphas(d) if kind(_m(d), x[1]) in ('ester', 'ket')]
    if not al: return None
    al.sort(key=lambda x: (x[3], -x[2])); a = al[0][0]
    acc = [c for c, o, k in carbonyls(e) if k == 'ester']
    if len(acc) != 1: return None
    p = _join(d, a, e, acc[0], 'claisen')
    return p

def intra(smi, mode, sizes=(5, 6)):
    """intramolecular aldol condensation ('cond'/'add') or Dieckmann ('claisen'); prefers 6- then 5-rings. unique product or None"""
    m = _m(smi); res = {}
    accept = ('ester',) if mode == 'claisen' else ('ald', 'ket')
    for a, c1, nh, nc in alphas(smi):
        if mode == 'claisen' and kind(m, c1) != 'ester': continue
        for c2, o, k in carbonyls(smi):
            if c2 == c1 or k not in accept: continue
            ring = len(Chem.GetShortestPath(m, a, c2))
            if ring not in sizes: continue
            p = _edit(Chem.RWMol(m), a, c2, mode)
            if p: res.setdefault(ring, set()).add(p)
    from rdkit.Chem import rdMolDescriptors as D
    for r in (6, 5):
        if r not in res: continue
        ps = [x for x in res[r] if D.CalcNumBridgeheadAtoms(_m(x)) == 0] or list(res[r])
        if len(ps) == 1: return ps[0]
    return None

BETA = Chem.MolFromSmarts('[CX3;H1,H2,H0:1]=[CX3:2]-[CX3]=[O,N]')
BETAN = Chem.MolFromSmarts('[CX3:1]=[CX3:2]-[CX2]#N')
def michael(donor, acc, a=None, mode='kinetic'):
    """donor alpha carbon (a, or the most acidic / kinetic site) adds to the beta carbon of acceptor"""
    if a is None:
        a = acidic_site(donor) if acidic_site(donor) is not None else enolate_site(donor, mode)
    if a is None: return None
    me = _m(acc); hits = me.GetSubstructMatches(BETA) or me.GetSubstructMatches(BETAN)
    if len(hits) != 1: return None
    b, g = hits[0][0], hits[0][1]
    md = _m(donor); off = md.GetNumAtoms()
    rw = Chem.RWMol(Chem.CombineMols(md, me))
    rw.AddBond(a, b + off, Chem.BondType.SINGLE)
    rw.GetBondBetweenAtoms(b + off, g + off).SetBondType(Chem.BondType.SINGLE)
    return _fin(rw)

def acidic_site(smi):
    """carbon flanked by two carbonyl/nitrile groups (1,3-dicarbonyl), if unique"""
    m = _m(smi)
    p = Chem.MolFromSmarts('[CX4;!H0]([$(C=O),$(C#N)])[$(C=O),$(C#N)]')
    hits = {h[0] for h in m.GetSubstructMatches(p)}
    return list(hits)[0] if len(hits) == 1 else None

def robinson(ketone, acc='C=CC(C)=O'):
    p = michael(ketone, acc)
    return intra(p, 'cond', (6,)) if p else None

def malonic(Rs):
    """malonic ester synthesis: R groups added to CH2 of acetic acid"""
    return canon('OC(=O)C' + ''.join('(%s)' % R for R in Rs))
def acetoacetic(Rs):
    return canon('CC(=O)C' + ''.join('(%s)' % R for R in Rs))
def decarbox(smi):
    """beta-keto acid / malonic acid -> loses CO2"""
    m = _m(smi); p = Chem.MolFromSmarts('[CX3](=O)[CX4][CX3](=O)[OH1]')
    hits = m.GetSubstructMatches(p)
    if not hits: return None
    c, o, ca, cc, o2, oh = hits[0][0], hits[0][1], hits[0][2], hits[0][3], hits[0][4], hits[0][5]
    rw = Chem.RWMol(m); rw.RemoveBond(ca, cc)
    return _fin(rw, keep=ca)

def enol(smi, a):
    """enol tautomer using alpha carbon a"""
    m = _m(smi)
    for c, o, k in carbonyls(smi):
        if m.GetBondBetweenAtoms(a, c):
            rw = Chem.RWMol(m)
            rw.GetBondBetweenAtoms(c, o).SetBondType(Chem.BondType.SINGLE)
            rw.GetBondBetweenAtoms(a, c).SetBondType(Chem.BondType.DOUBLE)
            return _fin(rw)
    return None
def enols(smi):
    return sorted({enol(smi, a) for a, c, h, n in alphas(smi)} - {None})
