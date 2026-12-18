"""alkyne reactions for the synthesis chapter"""
from rdkit import Chem
from rdkit.Chem.EnumerateStereoisomers import EnumerateStereoisomers, StereoEnumerationOptions
from mol import canon
from rx import rx1, reagent

def _semi(s, cis):
    m = Chem.RWMol(Chem.MolFromSmiles(s))
    b = [b for b in m.GetBonds() if b.GetBondType() == Chem.BondType.TRIPLE]
    if len(b) != 1: return None
    b = b[0]; b.SetBondType(Chem.BondType.DOUBLE)
    for a in (b.GetBeginAtom(), b.GetEndAtom()): a.SetNoImplicit(False); a.SetNumExplicitHs(0)
    m = m.GetMol(); Chem.SanitizeMol(m)
    if b.GetBeginAtom().GetDegree() < 2 or b.GetEndAtom().GetDegree() < 2: return canon(Chem.MolToSmiles(m))
    want = Chem.BondStereo.STEREOZ if cis else Chem.BondStereo.STEREOE
    for iso in EnumerateStereoisomers(m, options=StereoEnumerationOptions(onlyUnassigned=True)):
        sm = Chem.MolToSmiles(iso); x = Chem.MolFromSmiles(sm)
        Chem.AssignStereochemistry(x, cleanIt=True, force=True)
        st = [bb.GetStereo() for bb in x.GetBonds() if bb.GetBondType() == Chem.BondType.DOUBLE and bb.GetStereo() != Chem.BondStereo.STEREONONE]
        if want in st: return canon(sm)
    return None
def lindlar(s): return _semi(s, True)
def nanh3(s): return _semi(s, False)
def alk_alkyl(s, R): return rx1('[CH1:1]#[C:2]>>[C:1](%s)#[C:2]' % R, s)
def alk_full(s): return rx1('[C:1]#[C:2]>>[C:1][C:2]', s)
def alk_hg(s):
    o = rx1('[CH1:1]#[C:2]>>[CH3:1][C:2]=O', s)
    return o
def alk_hb(s): return rx1('[CH1:1]#[C:2]>>[C:1](=O)[C:2]', s)
reagent('NaNH2Me', '1. NaNH<sub>2</sub>; 2. CH<sub>3</sub>I', lambda s: alk_alkyl(s, 'C'))
reagent('NaNH2Et', '1. NaNH<sub>2</sub>; 2. CH<sub>3</sub>CH<sub>2</sub>Br', lambda s: alk_alkyl(s, 'CC'))
reagent('Lindlar', 'H<sub>2</sub>, Lindlar catalyst', lindlar)
reagent('NaNH3', 'Na, NH<sub>3</sub>(l)', nanh3)
reagent('H2alk', 'H<sub>2</sub> (excess), Pd/C', alk_full)
reagent('HgSO4', 'H<sub>2</sub>O, H<sub>2</sub>SO<sub>4</sub>, HgSO<sub>4</sub>', alk_hg)
reagent('HBalk', '1. (sia)<sub>2</sub>BH; 2. H<sub>2</sub>O<sub>2</sub>, NaOH', alk_hb)
