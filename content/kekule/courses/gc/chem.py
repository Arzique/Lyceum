"""Chemistry utilities for the General Chemistry builders: formula parsing, molar
mass, equation balancing, electron configurations."""
import re
from fractions import Fraction
from math import gcd
from functools import reduce

AW = dict(zip("H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba".split(),
    [1.008, 4.003, 6.94, 9.012, 10.81, 12.011, 14.007, 15.999, 18.998, 20.180, 22.990, 24.305, 26.982, 28.085, 30.974, 32.06, 35.45, 39.95, 39.098, 40.078, 44.956, 47.867, 50.942, 51.996, 54.938, 55.845, 58.933, 58.693, 63.546, 65.38, 69.723, 72.630, 74.922, 78.971, 79.904, 83.798, 85.468, 87.62, 88.906, 91.224, 92.906, 95.95, 98, 101.07, 102.91, 106.42, 107.87, 112.41, 114.82, 118.71, 121.76, 127.60, 126.90, 131.29, 132.91, 137.33]))
AW.update({'Pt': 195.08, 'Au': 196.97, 'Hg': 200.59, 'Pb': 207.2, 'Bi': 208.98, 'U': 238.03, 'W': 183.84, 'Tl': 204.38, 'Po': 209, 'At': 210, 'Rn': 222, 'Ra': 226, 'Fr': 223, 'La': 138.91, 'Ir': 192.22, 'Os': 190.23, 'Re': 186.21, 'Ta': 180.95, 'Hf': 178.49, 'Th': 232.04, 'Pu': 244})
SYM = "H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba".split()
NAME = dict(zip(SYM, "hydrogen helium lithium beryllium boron carbon nitrogen oxygen fluorine neon sodium magnesium aluminum silicon phosphorus sulfur chlorine argon potassium calcium scandium titanium vanadium chromium manganese iron cobalt nickel copper zinc gallium germanium arsenic selenium bromine krypton rubidium strontium yttrium zirconium niobium molybdenum technetium ruthenium rhodium palladium silver cadmium indium tin antimony tellurium iodine xenon cesium barium".split()))
NAME.update({'Pt': 'platinum', 'Au': 'gold', 'Hg': 'mercury', 'Pb': 'lead', 'Bi': 'bismuth', 'U': 'uranium', 'W': 'tungsten', 'Tl': 'thallium', 'Po': 'polonium', 'At': 'astatine', 'Rn': 'radon', 'Ra': 'radium', 'Fr': 'francium', 'La': 'lanthanum', 'Ir': 'iridium', 'Os': 'osmium', 'Re': 'rhenium', 'Ta': 'tantalum', 'Hf': 'hafnium', 'Th': 'thorium', 'Pu': 'plutonium'})
Z = {s: i + 1 for i, s in enumerate(SYM)}
Z.update({'La': 57, 'Hf': 72, 'Ta': 73, 'W': 74, 'Re': 75, 'Os': 76, 'Ir': 77, 'Pt': 78, 'Au': 79, 'Hg': 80, 'Tl': 81, 'Pb': 82, 'Bi': 83, 'Po': 84, 'At': 85, 'Rn': 86, 'Fr': 87, 'Ra': 88, 'Th': 90, 'U': 92, 'Pu': 94})

def parse(f):
    """'Ca(NO3)2', 'CuSO4.5H2O' -> {el: n}"""
    f = f.replace('·', '.')
    tot = {}
    for part in f.split('.'):
        m = re.match(r'^(\d*)(.*)$', part); mult = int(m.group(1) or 1)
        for k, v in _parse(m.group(2)).items(): tot[k] = tot.get(k, 0) + v * mult
    return tot
def _parse(f):
    stack = [{}]; i = 0
    while i < len(f):
        c = f[i]
        if c in '([':
            stack.append({}); i += 1
        elif c in ')]':
            i += 1; m = re.match(r'\d+', f[i:]); n = int(m.group()) if m else 1; i += len(m.group()) if m else 0
            top = stack.pop()
            for k, v in top.items(): stack[-1][k] = stack[-1].get(k, 0) + v * n
        else:
            m = re.match(r'([A-Z][a-z]?)(\d*)', f[i:])
            if not m: raise ValueError(f)
            stack[-1][m.group(1)] = stack[-1].get(m.group(1), 0) + int(m.group(2) or 1); i += len(m.group())
    return stack[0]
def mm(f): return sum(AW[k] * v for k, v in parse(f).items())

def balance(reac, prod):
    """smallest integer coefficients for reac -> prod (formula strings, charges as ^2+ allowed)."""
    sp = reac + prod
    els = sorted({e for s in sp for e in parse(s.split('^')[0])})
    rows = []
    for e in els: rows.append([Fraction(parse(s.split('^')[0]).get(e, 0)) * (1 if j < len(reac) else -1) for j, s in enumerate(sp)])
    def chg(s):
        if '^' not in s: return 0
        c = s.split('^')[1]; n = int(c[:-1] or 1); return n if c[-1] == '+' else -n
    if any(chg(s) for s in sp): rows.append([Fraction(chg(s)) * (1 if j < len(reac) else -1) for j, s in enumerate(sp)])
    # nullspace by Gaussian elimination
    n = len(sp); M = [r[:] for r in rows]; piv = []; r = 0
    for c in range(n):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        M[r] = [x / M[r][c] for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0: M[i] = [a - M[i][c] * b for a, b in zip(M[i], M[r])]
        piv.append(c); r += 1
    free = [c for c in range(n) if c not in piv]
    if len(free) != 1: return None
    fcol = free[0]; x = [Fraction(0)] * n; x[fcol] = Fraction(1)
    for i, c in enumerate(piv): x[c] = -M[i][fcol]
    if any(v <= 0 for v in x): return None
    L = reduce(lambda a, b: a * b // gcd(a, b), [v.denominator for v in x])
    ints = [int(v * L) for v in x]; g = reduce(gcd, ints)
    return [v // g for v in ints]

# electron configurations (Aufbau with Cr, Cu, Mo, Ag exceptions)
ORB = ['1s', '2s', '2p', '3s', '3p', '4s', '3d', '4p', '5s', '4d', '5p', '6s', '4f', '5d', '6p']
CAP = {'s': 2, 'p': 6, 'd': 10, 'f': 14}
NOBLE = [('He', 2), ('Ne', 10), ('Ar', 18), ('Kr', 36), ('Xe', 54)]
def econf(z, charge=0):
    """list of (orbital, n) in Aufbau order, ions remove from highest n first"""
    n = z; out = []
    for o in ORB:
        if n <= 0: break
        k = min(n, CAP[o[-1]]); out.append([o, k]); n -= k
    d = dict((o, k) for o, k in out)
    sym = SYM[z - 1]
    if sym in ('Cr', 'Cu', 'Mo', 'Ag'):
        s = '4s' if sym in ('Cr', 'Cu') else '5s'; dd = '3d' if sym in ('Cr', 'Cu') else '4d'
        out = [[o, (1 if o == s else (d[dd] + 1 if o == dd else k))] for o, k in out]
    if charge > 0:
        for _ in range(charge):
            # remove from highest principal n, p before s within same n
            cand = [i for i, (o, k) in enumerate(out) if k > 0]
            i = max(cand, key=lambda i: (int(out[i][0][0]), 'spdf'.index(out[i][0][1])))
            out[i][1] -= 1
        out = [x for x in out if x[1] > 0]
    elif charge < 0:
        for _ in range(-charge):
            for x in out:
                if x[1] < CAP[x[0][1]] and x is out[-1]: x[1] += 1; break
            else:
                nxt = ORB[len(out)]; out.append([nxt, 1])
    return out
def ec_str(conf, core=True, sort_n=False, html=False):
    tot = sum(k for _, k in conf); pre = ''; items = conf
    if core:
        for s, zc in reversed(NOBLE):
            if tot > zc:
                # core only if the first zc electrons are exactly the noble gas config
                cc = econf(zc); seen = 0; rest = []
                ok = True
                cd = dict((o, k) for o, k in cc)
                for o, k in conf:
                    if o in cd and k == cd[o]: continue
                    if o in cd and k != cd[o]: ok = False
                    rest.append([o, k])
                if ok and sum(cd.values()) == zc:
                    pre = '[%s] ' % s; items = rest
                break
    if sort_n: items = sorted(items, key=lambda x: (int(x[0][0]), 'spdf'.index(x[0][1])))
    f = (lambda o, k: '%s<sup>%d</sup>' % (o, k)) if html else (lambda o, k: '%s%d' % (o, k))
    return (pre + ' '.join(f(o, k) for o, k in items)).strip()
def unpaired(conf):
    u = 0
    for o, k in conf:
        cap = CAP[o[1]]; orbs = cap // 2
        u += k if k <= orbs else cap - k
    return u

def variants(f, rnd=None):
    """plausible wrong formulas for a simple formula (no parentheses): change and swap subscripts"""
    toks = re.findall(r'([A-Z][a-z]?)(\d*)', f)
    toks = [(e, int(n or 1)) for e, n in toks]
    def s(t): return ''.join(e + (str(n) if n > 1 else '') for e, n in t)
    out = []
    for i in range(len(toks)):
        for d in (1, -1, 2):
            t = list(toks); n = t[i][1] + d
            if n < 1: continue
            t[i] = (t[i][0], n); out.append(s(t))
    if len(toks) >= 2:
        t = list(toks); t[0], t[-1] = (t[0][0], toks[-1][1]), (t[-1][0], toks[0][1]); out.append(s(t))
    out = [x for x in dict.fromkeys(out) if x != f]
    if rnd: rnd.shuffle(out)
    return out
