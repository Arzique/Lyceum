"""Molecule drawings for Kekulé courses: SMILES -> small SVG in the same style
as the Organic Chemistry I bank (RDKit layout, bonds in currentColor so they
follow the theme, heteroatoms in light colors that read on a dark card).

M(smiles) returns a molecule id and stores its SVG in MOLS; pts(id) gives the
atom coordinates used by "Tap the atoms"."""
import hashlib, re
from rdkit import Chem
from rdkit.Chem import AllChem, Descriptors, rdMolDescriptors
from rdkit.Chem.Draw import rdMolDraw2D
from rdkit.Chem import rdDepictor
rdDepictor.SetPreferCoordGen(True)

MOLS, PTS, SMI = {}, {}, {}
PAL = {8: (0.97, 0.45, 0.45), 7: (0.49, 0.61, 1.0), 17: (0.29, 0.87, 0.5), 35: (0.85, 0.45, 0.35), 9: (0.55, 0.9, 0.6),
       16: (0.98, 0.8, 0.08), 15: (1.0, 0.6, 0.2), 53: (0.75, 0.5, 0.95), 12: (0.6, 0.85, 0.4), 3: (0.8, 0.5, 1.0), 11: (0.7, 0.5, 1.0),
       5: (1.0, 0.7, 0.7), 14: (0.85, 0.75, 0.6), 29: (0.9, 0.6, 0.3)}

def canon(smi):
    m = Chem.MolFromSmiles(smi)
    if m is None: raise ValueError('bad SMILES: ' + smi)
    return Chem.MolToSmiles(m)

def draw(smi, w=240, h=160, bond=27, fmin=13, fmax=17):
    m = Chem.MolFromSmiles(smi)
    if m is None: raise ValueError('bad SMILES: ' + smi)
    rdDepictor.Compute2DCoords(m)
    d = rdMolDraw2D.MolDraw2DSVG(w, h)
    o = d.drawOptions()
    o.clearBackground = False
    o.bondLineWidth = 2
    o.minFontSize = fmin
    o.maxFontSize = fmax
    o.fixedBondLength = bond
    o.padding = 0.08
    o.additionalAtomLabelPadding = 0.08
    o.updateAtomPalette(PAL)
    o.setBackgroundColour((0, 0, 0, 0))
    d.DrawMolecule(m)
    d.FinishDrawing()
    s = d.GetDrawingText()
    pts = [list(map(lambda v: round(v, 1), d.GetDrawCoords(i))) for i in range(m.GetNumAtoms())]
    body = re.findall(r'<path [^>]*?/>', s, re.S)
    out = []
    for p in body:
        dd = re.search(r"d='([^']*)'", p).group(1)
        dd = re.sub(r'(\d+\.\d)\d+', r'\1', dd)
        dd = re.sub(r'\s+', ' ', dd).strip()
        st = re.search(r'stroke:(#[0-9A-Fa-f]{6})', p)
        fl = re.search(r"fill='(#[0-9A-Fa-f]{6})'", p) or re.search(r'fill:(#[0-9A-Fa-f]{6})', p)
        dash = 'stroke-dasharray' in p
        if fl:
            c = fl.group(1).upper(); c = 'currentColor' if c == '#000000' else c
            out.append("<path d='%s' fill='%s'/>" % (dd, c))
        elif st:
            c = st.group(1).upper(); c = 'currentColor' if c == '#000000' else c
            out.append("<path d='%s' stroke='%s'%s/>" % (dd, c, " stroke-dasharray='5,3'" if dash else ''))
    # wedge/hash bonds are drawn as filled polygons with class bond: keep them
    return "<svg class='mol' xmlns='http://www.w3.org/2000/svg' viewBox='0 0 %d %d'>%s</svg>" % (w, h, ''.join(out)), pts

def M(smi, w=240, h=160):
    c = canon(smi)
    mid = 'p' + hashlib.md5(c.encode()).hexdigest()[:8]
    if mid not in MOLS:
        MOLS[mid], PTS[mid] = draw(c, w, h)
        SMI[mid] = c
    return mid
FIG = {}
def figmol(smi, w, h):
    """drawing for a lesson figure at its real pixel size (bond length 21 px)"""
    c = canon(smi); k = (c, int(w), int(h))
    if k not in FIG: FIG[k] = draw(c, int(w), int(h), bond=21, fmin=10, fmax=12)[0]
    return FIG[k]

def same(a, b): return canon(a) == canon(b)
def formula(smi):
    f = rdMolDescriptors.CalcMolFormula(Chem.MolFromSmiles(smi))
    return re.sub(r'(\d+)', r'<sub>\1</sub>', f)
def mw(smi): return Descriptors.MolWt(Chem.MolFromSmiles(smi))
