"""Shared helpers for the Kekulé course builders (General Chemistry, Organic
Chemistry II, Inorganic Chemistry): lesson markup, SVG figures, and question
constructors that match Kekulé's bank format."""
import html as _h, json, math, random, re

# ---------------- chemistry text ----------------
SUP = {'+': '+', '-': '−'}
def cf(t):
    """Formula shorthand: H2SO4 -> H<sub>2</sub>SO<sub>4</sub>; SO4^2- -> SO<sub>4</sub><sup>2−</sup>; Fe^3+; CuSO4.5H2O."""
    charge = ''
    if '^' in t:
        t, c = t.split('^', 1)
        charge = '<sup>' + c.replace('-', '−') + '</sup>'
    t = t.replace('.', '·')
    out = re.sub(r'(?<=[A-Za-z)\]])(\d+)', r'<sub>\1</sub>', t)
    return out + charge

def inline(t):
    t = re.sub(r'\{\{(.+?)\}\}', lambda m: cf(m.group(1)), t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
    t = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?!\w)', r'<i>\1</i>', t)
    t = re.sub(r'\^\{(.+?)\}', r'<sup>\1</sup>', t)
    t = re.sub(r'_\{(.+?)\}', r'<sub>\1</sub>', t)
    t = t.replace(' -> ', ' → ').replace(' <=> ', ' ⇌ ')
    return t

def md(src):
    """Lesson markup: '## Heading', paragraphs, '- ' lists, '1) ' ordered lists, raw HTML lines starting with '<'."""
    out, para, lst, kind = [], [], [], None
    def flush():
        nonlocal para, lst, kind
        if para: out.append('<p>' + inline(' '.join(para)) + '</p>'); para = []
        if lst: out.append('<%s>%s</%s>' % (kind, ''.join('<li>' + inline(x) + '</li>' for x in lst), kind)); lst = []; kind = None
    for raw in src.strip('\n').split('\n'):
        line = raw.strip()
        if not line: flush(); continue
        if line.startswith('## '): flush(); out.append('<h3>' + inline(line[3:]) + '</h3>'); continue
        if line.startswith('<'): flush(); out.append(line); continue
        m = re.match(r'^(- |\d+\) )(.*)', line)
        if m:
            k = 'ul' if m.group(1) == '- ' else 'ol'
            if para: flush()
            if kind and kind != k: flush()
            kind = k; lst.append(m.group(2)); continue
        if lst and raw.startswith('  '): lst[-1] += ' ' + line; continue
        if lst: flush()
        para.append(line)
    flush()
    return '\n'.join(out)

def table(head, rows):
    h = '<tr>' + ''.join('<th>%s</th>' % inline(x) for x in head) + '</tr>'
    return '<table>' + h + ''.join('<tr>' + ''.join('<td>%s</td>' % inline(str(x)) for x in r) + '</tr>' for r in rows) + '</table>'

_exn = [0]
def ex_reset(): _exn[0] = 0
def ex(title, *paras):
    _exn[0] += 1
    return '<div class="lx"><b>Example %d · %s.</b>%s</div>' % (_exn[0], inline(title), ''.join('<p>' + inline(p) + '</p>' for p in paras))

# ---------------- figures ----------------
def esc(s): return _h.escape(str(s), quote=False)
def txt(x, y, t, cls='', anchor='middle', raw=False):
    return '<text class="%s" x="%.1f" y="%.1f" text-anchor="%s">%s</text>' % (cls, x, y, anchor, t if raw else sv(t))
def sv(t):
    """svg text: x^{2} and x_{2} to tspans, keep the rest escaped"""
    t = esc(t)
    t = re.sub(r'\^\{(.+?)\}', r'<tspan dy="-5" font-size="80%">\1</tspan><tspan dy="5"> </tspan>', t)
    t = re.sub(r'_\{(.+?)\}', r'<tspan dy="4" font-size="80%">\1</tspan><tspan dy="-4"> </tspan>', t)
    return t
def ln(x1, y1, x2, y2, cls='b', extra=''):
    return '<line class="%s" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"%s/>' % (cls, x1, y1, x2, y2, extra)
def path(d, cls='b', extra=''): return '<path class="%s" d="%s"%s/>' % (cls, d, extra)
def rect(x, y, w, h, fill='none', stroke='currentColor', extra=''):
    return '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s" stroke="%s"%s/>' % (x, y, w, h, fill, stroke, extra)
def circ(x, y, r, fill='none', stroke='currentColor', extra=''):
    return '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s" stroke="%s"%s/>' % (x, y, r, fill, stroke, extra)
def arrow(x1, y1, x2, y2, cls='b', col=None, h=8):
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - h * math.cos(a - .4), y2 - h * math.sin(a - .4)); p2 = (x2 - h * math.cos(a + .4), y2 - h * math.sin(a + .4))
    st = ' style="stroke:%s"' % col if col else ''
    fl = 'fill:%s' % (col or 'currentColor')
    return ln(x1, y1, x2, y2, cls, st) + '<polygon points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" style="%s"/>' % (x2, y2, p1[0], p1[1], p2[0], p2[1], fl)
def svg(w, h, label, inner):
    return '<svg viewBox="0 0 %d %d" role="img" aria-label="%s">%s</svg>' % (w, h, esc(label), inner)
def fig(svgs, cap):
    if isinstance(svgs, (list, tuple)): svgs = ''.join(svgs)
    return '<figure class="lf">%s<figcaption>%s</figcaption></figure>' % (svgs, inline(cap))

COL = ['#38bdf8', '#fb7185', '#34d399', '#fbbf24', '#a78bfa', '#f97316']
class Plot:
    """x/y axes in a box; X(x), Y(y) map data to pixels"""
    def __init__(self, x0, y0, w, h, xr, yr):
        self.x0, self.y0, self.w, self.h, self.xr, self.yr = x0, y0, w, h, xr, yr
        self.s = ''
    def X(self, x): return self.x0 + (x - self.xr[0]) / (self.xr[1] - self.xr[0]) * self.w
    def Y(self, y): return self.y0 + self.h - (y - self.yr[0]) / (self.yr[1] - self.yr[0]) * self.h
    def axes(self, xl='', yl='', xt=(), yt=(), fmt='%g'):
        s = ln(self.x0, self.y0 + self.h, self.x0 + self.w, self.y0 + self.h, 'ax') + ln(self.x0, self.y0, self.x0, self.y0 + self.h, 'ax')
        for v in xt: s += ln(self.X(v), self.y0 + self.h, self.X(v), self.y0 + self.h + 5, 'ax') + txt(self.X(v), self.y0 + self.h + 18, fmt % v if not isinstance(v, str) else v, 'sm')
        for v in yt: s += ln(self.x0 - 5, self.Y(v), self.x0, self.Y(v), 'ax') + txt(self.x0 - 8, self.Y(v) + 4, fmt % v, 'sm', 'end')
        if xl: s += txt(self.x0 + self.w / 2, self.y0 + self.h + 36, xl, 'sm')
        if yl: s += '<text class="sm" transform="translate(%.1f %.1f) rotate(-90)" text-anchor="middle">%s</text>' % (self.x0 - 40, self.y0 + self.h / 2, sv(yl))
        self.s += s; return s
    def curve(self, f, a, b, col='#38bdf8', n=160, width=2.2, dash=None):
        pts = []
        for i in range(n + 1):
            x = a + (b - a) * i / n
            try: y = f(x)
            except Exception: continue
            if y is None or not math.isfinite(y): continue
            pts.append('%.1f,%.1f' % (self.X(x), self.Y(max(self.yr[0] - (self.yr[1] - self.yr[0]), min(self.yr[1] + (self.yr[1] - self.yr[0]), y)))))
        d = '<polyline points="%s" fill="none" style="stroke:%s;stroke-width:%s%s"/>' % (' '.join(pts), col, width, ';stroke-dasharray:%s' % dash if dash else '')
        self.s += d; return d
    def poly(self, pts, col='#38bdf8', width=2.2, dash=None):
        d = '<polyline points="%s" fill="none" style="stroke:%s;stroke-width:%s%s"/>' % (' '.join('%.1f,%.1f' % (self.X(x), self.Y(y)) for x, y in pts), col, width, ';stroke-dasharray:%s' % dash if dash else '')
        self.s += d; return d
    def dot(self, x, y, col='#fbbf24', r=4):
        d = '<circle cx="%.1f" cy="%.1f" r="%s" style="fill:%s"/>' % (self.X(x), self.Y(y), r, col); self.s += d; return d
    def label(self, x, y, t, cls='sm', anchor='middle', dx=0, dy=0):
        d = txt(self.X(x) + dx, self.Y(y) + dy, t, cls, anchor); self.s += d; return d

def bars(x0, y0, w, h, items, vmax, title='', col='#38bdf8', fmt='%g'):
    """vertical bar chart; items [(label, value)]"""
    s = txt(x0, y0 - 8, title, 'ti', 'start') if title else ''
    n = len(items); bw = w / n
    s += ln(x0, y0 + h, x0 + w, y0 + h, 'ax')
    for i, (lab, v) in enumerate(items):
        bh = h * v / vmax; x = x0 + i * bw + bw * .15
        s += '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" style="fill:%s" rx="2"/>' % (x, y0 + h - bh, bw * .7, bh, col if isinstance(col, str) else col[i % len(col)])
        s += txt(x + bw * .35, y0 + h + 15, lab, 'sm') + txt(x + bw * .35, y0 + h - bh - 5, fmt % v, 'sm')
    return s

# ---------------- numbers ----------------
SUPD = str.maketrans('0123456789-', '⁰¹²³⁴⁵⁶⁷⁸⁹⁻')
def sig(v, n=3):
    """v to n significant figures, plain or ×10ⁿ, as HTML"""
    if v == 0: return '0'
    e = int(math.floor(math.log10(abs(v))))
    if -3 <= e < 5:
        d = max(0, n - 1 - e)
        s = ('%.' + str(d) + 'f') % round(v, d)
        return s.replace('-', '−')
    m = v / 10 ** e
    ms = ('%.' + str(max(0, n - 1)) + 'f') % m
    if ms.startswith('10'): ms = ('%.' + str(max(0, n - 1)) + 'f') % (m / 10); e += 1
    return '%s × 10<sup>%s</sup>' % (ms.replace('-', '−'), str(e).replace('-', '−'))
def sigp(v, n=3):
    """plain-text version (for typed answers)"""
    if v == 0: return '0'
    e = int(math.floor(math.log10(abs(v))))
    if -3 <= e < 5:
        d = max(0, n - 1 - e); return ('%.' + str(d) + 'f') % round(v, d)
    return ('%.' + str(n - 1) + 'e') % v

def num_choices(v, n=3, wrongs=(), unit='', k=4, rnd=random):
    """correct value first, then distinct plausible distractors"""
    out, seen = [], set()
    def add(x):
        if x is None or not math.isfinite(x) or x == 0 and v != 0: return
        t = sig(x, n) + (' ' + unit if unit else '')
        if t in seen: return
        seen.add(t); out.append(t)
    add(v)
    for w in wrongs:
        if len(out) >= k: break
        add(w)
    f = [0.5, 2, 0.1, 10, 1.5, 0.75, 1.25, 3, 1 / 3, 0.9, 1.1]
    rnd.shuffle(f)
    for m in f:
        if len(out) >= k: break
        add(v * m)
    return out[:k]

# ---------------- questions ----------------
def _i(x): return inline(x) if isinstance(x, str) else x
def mc(s, right, wrongs, e, h=None, m=None, sort=None, ml=None):
    s, e, h, right, wrongs = _i(s), _i(e), _i(h), _i(right), [_i(w) for w in wrongs]
    c = [right] + [w for w in wrongs if w != right]
    seen, cc = set(), []
    for x in c:
        key = json.dumps(x, sort_keys=True).replace(' ', '')
        if key in seen: continue
        seen.add(key); cc.append(x)
    q = {'s': s, 'c': cc[:4], 'e': e}
    if h: q['h'] = h
    if m: q['m'] = m
    if ml: q['ml'] = ml
    if sort: q['sort'] = sort
    return q
SUPC = {'0':'\u2070','1':'\u00b9','2':'\u00b2','3':'\u00b3','4':'\u2074','5':'\u2075','6':'\u2076','7':'\u2077',
        '8':'\u2078','9':'\u2079','+':'\u207a','-':'\u207b','\u2212':'\u207b','n':'\u207f','i':'\u2071'}
SUBC = {'0':'\u2080','1':'\u2081','2':'\u2082','3':'\u2083','4':'\u2084','5':'\u2085','6':'\u2086','7':'\u2087',
        '8':'\u2088','9':'\u2089','+':'\u208a','-':'\u208b','a':'\u2090','e':'\u2091','o':'\u2092','x':'\u2093',
        'h':'\u2095','k':'\u2096','l':'\u2097','m':'\u2098','n':'\u2099','p':'\u209a','s':'\u209b','t':'\u209c'}

def plain_label(t):
    """A short unit label as plain text: 'cm^{-1}' -> 'cm⁻¹'. Used where HTML cannot render."""
    def rep(m, table):
        body = m.group(1)
        return ''.join(table.get(c, c) for c in body) if all(c in table for c in body) else body
    t = re.sub(r'\^\{(.+?)\}', lambda m: rep(m, SUPC), str(t))
    t = re.sub(r'_\{(.+?)\}', lambda m: rep(m, SUBC), t)
    return re.sub(r'<[^>]+>', '', t)

def _numlike(a):
    try:
        float(str(a).replace('−', '-')); return True
    except Exception:
        return False

def _tidy(a, win):
    """Trim binary float noise and over-precision from a typed numeric answer.

    win is the absolute half-width the grader will accept; the rounded value stays
    within a tenth of it, so grading is unchanged and the revealed answer is readable."""
    s0 = str(a)
    if '.' not in s0 and 'e' not in s0.lower(): return s0
    try:
        v = float(s0.replace('−', '-'))
    except Exception:
        return s0
    lim = win / 10.0 if win else abs(v) * 1e-9
    for n in range(4, 13):
        t = '%.*g' % (n, v)
        if abs(float(t) - v) <= lim: return t
    return s0

def fill(s, answers, e, u='number', tol=None, h=None, m=None):
    """Typed answer. For a numeric answer tol is the absolute tolerance when u names a
    unit ('cm^{-1}', 'V', 'lines'...), and the fraction of the answer when u is 'number'.
    Either way the question that reaches the app carries u='number' and a relative tol,
    which is the only form the grader treats as a number."""
    s, e, h = _i(s), _i(e), _i(h)
    aa = [str(a) for a in answers]
    label = None
    if aa and all(_numlike(a) for a in aa):
        v0 = abs(float(aa[0].replace('−', '-')))
        if u not in ('number', 'formula', 'name'):
            label, u = u, 'number'
            if tol is not None: tol = (tol / v0) if v0 else 1e-9
        aa = [_tidy(a, (tol or 0) * v0) for a in aa]
    q = {'s': s, 'a': aa, 'u': u, 'e': e, 'f': 'fill'}
    if label: q['un'] = plain_label(label)
    if tol: q['tol'] = tol
    if h: q['h'] = h
    if m: q['m'] = m
    return q
def multi(s, choices, right_idx, e, h=None, m=None):
    s, e, h, choices = _i(s), _i(e), _i(h), [_i(c) for c in choices]
    q = {'s': s, 'c': choices, 'a': sorted(right_idx), 'e': e, 'f': 'multi'}
    if h: q['h'] = h
    if m: q['m'] = m
    return q
def order(s, items_in_order, ends, e, h=None):
    s, e, h, items_in_order = _i(s), _i(e), _i(h), [_i(c) for c in items_in_order]
    q = {'s': s, 'c': items_in_order, 'ends': ends, 'e': e, 'f': 'order'}
    if h: q['h'] = h
    return q
def match(s, left, right_in_order, e, h=None):
    s, e, h, left, right_in_order = _i(s), _i(e), _i(h), [_i(c) for c in left], [_i(c) for c in right_in_order]
    q = {'s': s, 'L': left, 'c': right_in_order, 'e': e, 'f': 'match'}
    if h: q['h'] = h
    return q

class Bank:
    def __init__(self, prefix):
        self.types, self.prefix = [], prefix
    def add(self, tid, ch, title, gen, n=36, lv=None, seed=0, tries=40):
        rnd = random.Random(hash((self.prefix, tid, seed)) & 0xffffffff)
        rnd.seed('%s:%s:%s' % (self.prefix, tid, seed))
        qs, seen = [], set()
        for _ in range(n * tries):
            if len(qs) >= n: break
            q = gen(rnd)
            if q is None: continue
            if isinstance(q, list):
                for x in q:
                    k = x['s'] + json.dumps(x.get('c') or x.get('a'))
                    if k not in seen: seen.add(k); qs.append(x)
                continue
            k = q['s'] + json.dumps(q.get('c') or q.get('a'), ensure_ascii=False) + json.dumps(q.get('m'))
            if k in seen: continue
            seen.add(k); qs.append(q)
        t = {'id': tid, 'ch': ch, 'title': title, 'n': len(qs), 'qs': qs}
        if lv: t['lv'] = lv
        self.types.append(t)
        return t
    def check(self):
        bad = []
        for t in self.types:
            for q in t['qs']:
                f = q.get('f', 'mc')
                if f == 'mc' and (len(q['c']) < 3 or len(set(json.dumps(c) for c in q['c'])) != len(q['c'])): bad.append((t['id'], q['s'][:60], q['c']))
                if t['n'] < 8: bad.append((t['id'], 'few', t['n']))
        return bad

def rank(k, p, items_in_order, e, rnd=random):
    """Rank-it item: items given best-first (in the order the prompt asks for); shuffled for display."""
    idx = list(range(len(items_in_order))); rnd.shuffle(idx)
    if idx == sorted(idx): idx.reverse()
    items = [{'t': inline(items_in_order[i])} for i in idx]
    order = [idx.index(i) for i in range(len(items_in_order))]
    return {'k': k, 'p': inline(p), 'items': items, 'order': order, 'e': inline(e)}

def drill(p, answers, e='', h=None, mode=None, tol=None):
    d = {'p': inline(p), 'a': [str(a) for a in answers], 'e': inline(e)}
    if h: d['h'] = inline(h)
    if mode: d['mode'] = mode
    if tol: d['tol'] = tol
    return d

def mcq(rnd, s, right, wrongs, e, **kw): return mc(s, right, wrongs, e, **kw)
