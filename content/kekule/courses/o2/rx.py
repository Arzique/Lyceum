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
