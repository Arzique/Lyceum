"""Organic Chemistry II helpers: reaction SMARTS, molecule questions, reaction
scheme figures built from the RDKit drawings in mol.py."""
import re, random
from rdkit import Chem, RDLogger
from rdkit.Chem import AllChem
RDLogger.DisableLog('rdApp.*')
from common import *
from mol import M, MOLS, PTS, SMI, canon, same, formula, figmol

# ---------- reactions ----------
_RX = {}
def run(smarts, *reactants, all_products=False):
    """apply a reaction SMARTS; returns sorted unique canonical product SMILES (first product of each outcome)"""
    r = _RX.get(smarts) or _RX.setdefault(smarts, AllChem.ReactionFromSmarts(smarts))
    ms = [Chem.MolFromSmiles(x) for x in reactants]
    out = []
    for ps in r.RunReactants(tuple(ms)):
        for p in (ps if all_products else ps[:1]):
            try:
                p = Chem.Mol(p); Chem.SanitizeMol(p)
                s = Chem.MolToSmiles(p)
                s = canon(s)
            except Exception: continue
            if s not in out: out.append(s)
    return out
def run1(smarts, *reactants):
    o = run(smarts, *reactants)
    return o[0] if len(o) == 1 else None

def has(smi, smarts):
    return Chem.MolFromSmiles(smi).HasSubstructMatch(Chem.MolFromSmarts(smarts))

# ---------- questions with drawn structures ----------
def mm(smi): return {'m': M(smi)}
def mq(s, right, wrongs, e, stem=None, ml=None, h=None):
    """multiple choice with molecule choices; right/wrongs are SMILES (or dicts/strings for text)"""
    conv = lambda x: mm(x) if isinstance(x, str) and not x.startswith('@') else (x[1:] if isinstance(x, str) else x)
    r = conv(right); ws = []
    for w in wrongs:
        try:
            if isinstance(w, str) and not w.startswith('@') and same(w, right): continue
        except Exception: continue
        ws.append(conv(w))
    if len({json.dumps(x, sort_keys=True) for x in [r] + ws}) < 4: return None
    m = None
    if stem: m = [M(x) for x in (stem if isinstance(stem, (list, tuple)) else [stem])]
    return mc(s, r, ws, e, h=h, m=m, ml=ml)
def tq(s, right, wrongs, e, stem=None, ml=None, h=None):
    """text choices with molecule(s) in the stem"""
    m = [M(x) for x in (stem if isinstance(stem, (list, tuple)) else [stem])] if stem else None
    return mc(s, right, wrongs, e, h=h, m=m, ml=ml)

def rankm(k, p, smis_in_order, e, rnd=random):
    idx = list(range(len(smis_in_order))); rnd.shuffle(idx)
    if idx == sorted(idx): idx.reverse()
    items = [{'m': M(smis_in_order[i])} for i in idx]
    order = [idx.index(i) for i in range(len(smis_in_order))]
    return {'k': k, 'p': inline(p), 'items': items, 'order': order, 'e': inline(e)}

def tap(k, p, smi, ans_atoms, e, cand=None, multi=True):
    """Tap-the-atoms item: answers and candidates are RDKit atom indices of smi (as written, canonicalized by M)"""
    mol = Chem.MolFromSmiles(smi); c = canon(smi); mid = M(smi)
    # map atom indices of the given SMILES onto the canonical drawing
    cm = Chem.MolFromSmiles(c)
    mp = cm.GetSubstructMatch(mol)
    ans = [mp[i] for i in ans_atoms]
    cand = [mp[i] for i in (cand if cand is not None else range(mol.GetNumAtoms()))]
    if any(a not in cand for a in ans): cand = sorted(set(cand) | set(ans))
    return {'k': k, 'p': inline(p), 'm': mid, 'pts': PTS[mid], 'cand': sorted(cand), 'ans': sorted(ans), 'multi': 1 if multi else 0, 'e': inline(e)}

# ---------- figures with structures ----------
def mol_at(smi, x, y, w=150, label=None):
    """place a drawing (aspect 3:2) with its top-left at x, y"""
    h = w * 2 / 3
    inner = re.sub(r"^<svg[^>]*>|</svg>$", '', figmol(smi, w, h))
    s = "<svg class='mol' x='%.1f' y='%.1f' width='%d' height='%d' viewBox='0 0 %d %d'>%s</svg>" % (x, y, int(w), int(h), int(w), int(h), inner)
    if label: s += txt(x + w / 2, y + h + 12, label, 'sm')
    return s
def rarrow(x1, x2, y, top='', bot='', col=None, eq=False):
    s = arrow(x1, y, x2, y, 'b2', col, 8)
    if eq: s = arrow(x1, y - 3, x2, y - 3, 'b2', col, 7) + arrow(x2, y + 3, x1, y + 3, 'b2', col, 7)
    if top: s += txt((x1 + x2) / 2, y - 10, top, 'sm')
    if bot: s += txt((x1 + x2) / 2, y + 18, bot, 'sm')
    return s
def scheme(parts, title=None, w=640, mw=150, label='Reaction scheme', gap=None):
    """parts: list alternating SMILES (or (SMILES, caption)) and arrow specs (top, bottom) / '+'.
    Lays one row; returns svg."""
    mols = [p for p in parts if not (isinstance(p, tuple) and len(p) == 2 and not _is_mol(p[0])) and p != '+' and not isinstance(p, list)]
    y0 = 34 if title else 8
    h = mw * 2 / 3
    n_m = sum(1 for p in parts if _molspec(p))
    n_a = sum(1 for p in parts if isinstance(p, list))
    n_p = sum(1 for p in parts if p == '+')
    aw = (w - 20 - n_m * mw - n_p * 22) / max(1, n_a) if n_a else 0
    x = 10 + max(0, (w - 20 - n_m * mw - n_p * 22 - n_a * aw)) / 2
    s = txt(20, 22, title, 'ti', 'start') if title else ''
    cy = y0 + h / 2
    for p in parts:
        if p == '+': s += txt(x + 11, cy + 6, '+', 'at'); x += 22
        elif isinstance(p, list):
            top = p[0] if len(p) > 0 else ''; bot = p[1] if len(p) > 1 else ''; eq = len(p) > 2 and p[2] == 'eq'
            s += rarrow(x + 6, x + aw - 6, cy, top, bot, eq=eq); x += aw
        else:
            smi, cap = (p if isinstance(p, tuple) else (p, None))
            s += mol_at(smi, x, y0, mw, cap); x += mw
    hh = y0 + h + (22 if any(isinstance(p, tuple) for p in parts) else 6)
    return svg(w, hh, label if not title else title, s)
def _is_mol(x):
    try: return Chem.MolFromSmiles(x) is not None
    except Exception: return False
def _molspec(p):
    return (isinstance(p, str) and p != '+') or (isinstance(p, tuple))

def gallery(items, cols=4, w=640, title=None, label='Structures', mw=None):
    """grid of (SMILES, caption) drawings"""
    mw = mw or min(150, (w - 20) / cols - 10)
    cw = (w - 20) / cols; mh = mw * 2 / 3
    y0 = 34 if title else 6
    s = txt(20, 22, title, 'ti', 'start') if title else ''
    rows = (len(items) + cols - 1) // cols
    for i, it in enumerate(items):
        smi, cap = it if isinstance(it, tuple) else (it, None)
        r, c = divmod(i, cols)
        x = 10 + c * cw + (cw - mw) / 2; y = y0 + r * (mh + 30)
        s += mol_at(smi, x, y, mw, cap)
    return svg(w, y0 + rows * (mh + 30), title or label, s)

def wheel(center, spokes, w=660, h=480, title=None, mw=130):
    """reaction map on a 3x3 grid: center structure, up to 8 products around it (clockwise from the top).
    spokes: (reagent label, product SMILES, caption)"""
    y0 = 34 if title else 6
    cw, chh = w / 3, (h - y0) / 3
    cells = [(1, 0), (2, 0), (2, 1), (2, 2), (1, 2), (0, 2), (0, 1), (0, 0)]
    s = txt(20, 22, title, 'ti', 'start') if title else ''
    C = lambda c, r: (c * cw + cw / 2, y0 + r * chh + chh / 2)
    cx, cy = C(1, 1)
    s += mol_at(center, cx - 75, cy - 50, 150)
    for (lab, smi, cap), (c, r) in zip(spokes, cells):
        px, py = C(c, r)
        s += mol_at(smi, px - mw / 2, py - mw / 3 - 6, mw, cap)
        dx, dy = px - cx, py - cy
        x1, y1 = cx + dx * (0.34 if dx else 0), cy + dy * (0.36 if dy else 0)
        x2, y2 = cx + dx * (0.62 if dx else 0), cy + dy * (0.6 if dy else 0)
        s += arrow(x1, y1, x2, y2, 'b2', '#94a3b8', 7)
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        if dx == 0: s += txt(mx + 8, my + 4, lab, 'sm', 'start')
        elif dy == 0: s += txt(mx, my - 8, lab, 'sm')
        else: s += txt(mx + (12 if dx > 0 else -12), my + (14 if dy < 0 else -6), lab, 'sm', 'start' if dx > 0 else 'end')
    return svg(w, h, title or 'Reaction map', s)
