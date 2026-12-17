"""Helpers for the Differential Equations course in Euler (content/euler/de).

md(): a small markup -> the Library's html.
  blank line separates blocks; '## id | Title' = h2; '- ' = list item; '1) ' = ordered item;
  '> ' = blockquote; '!fig' blocks are raw html; lines starting '<' are passed through raw.
  inline: **bold**, *italic*, ^{sup}, _{sub}, [[page-id|text]] = library link.
"""
import re, math, json
from pc_helpers import Plot, fig, arrow

def inline(s):
    s = re.sub(r'\[\[([^|\]]+)\|([^\]]+)\]\]', lambda m: '<a class="cm-l" data-p="%s">%s</a>' % (pid(m.group(1)), m.group(2)), s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])', r'<i>\1</i>', s)
    s = re.sub(r'\^\{(.+?)\}', r'<sup>\1</sup>', s)
    s = re.sub(r'_\{(.+?)\}', r'<sub>\1</sub>', s)
    return s

def pid(x):
    return x if ':' in x else 'de:' + x

def md(text):
    out = []
    blocks = re.split(r'\n\s*\n', text.strip('\n'))
    for b in blocks:
        b = b.strip('\n')
        if not b.strip():
            continue
        if b.lstrip().startswith('<'):
            out.append(b.strip()); continue
        lines = b.split('\n')
        if lines[0].startswith('## '):
            h = lines[0][3:]
            i, t = [x.strip() for x in h.split('|', 1)] if '|' in h else (slug(h), h.strip())
            out.append('<h2 id="%s">%s</h2>' % (i, inline(t)))
            rest = '\n'.join(lines[1:]).strip()
            if rest:
                out.append(md(rest))
            continue
        if all(l.startswith('- ') for l in lines):
            out.append('<ul>' + ''.join('<li>%s</li>' % inline(l[2:]) for l in lines) + '</ul>'); continue
        if all(re.match(r'\d+\) ', l) for l in lines):
            out.append('<ol>' + ''.join('<li>%s</li>' % inline(re.sub(r'^\d+\) ', '', l)) for l in lines) + '</ol>'); continue
        if lines[0].startswith('> '):
            out.append('<blockquote><p>%s</p></blockquote>' % inline(' '.join(l[2:] for l in lines))); continue
        out.append('<p>%s</p>' % inline('<br>'.join(lines) if any(l.startswith('  ') for l in lines[1:]) else ' '.join(lines)))
    return '\n'.join(out)

def slug(t):
    t = re.sub(r'<[^>]+>', '', t).lower()
    t = re.sub(r'[^a-z0-9]+', '-', t).strip('-')
    return t

def table(head, rows):
    return '<div class="cm-tw"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (
        ''.join('<th>%s</th>' % inline(h) for h in head), ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % inline(str(c)) for c in r) for r in rows))

def examples(items, start=1):
    """items: [(question, solution_lines)] -> numbered worked problems in the Library's format"""
    out = []
    for k, (q, sol) in enumerate(items):
        out.append('<p><b>%d.</b> %s</p>' % (start + k, inline(q)))
        out.append('<p>%s</p>' % '<br>'.join(inline(x) for x in (sol if isinstance(sol, list) else [sol])))
    return '\n'.join(out)

def fc(q, a):
    return '<details class="cm-fc cm-co-question"><summary>%s</summary><div><p>%s</p></div></details>' % (inline(q), inline(a))

# ---------- figures ----------
SEG = '#64748b'

def slope_field(p, F, xs, ys, L=10, cls=None):
    s = ''
    for x in xs:
        for y in ys:
            try:
                m = F(x, y)
            except Exception:
                continue
            X, Y = p.X(x), p.Y(y)
            # direction in screen space
            dx = p.X(x + 1) - p.X(x); dy = p.Y(y + m) - p.Y(y)
            n = math.hypot(dx, dy)
            if n == 0: continue
            ux, uy = dx / n * L / 2, dy / n * L / 2
            s += '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="1.3"/>' % (X - ux, Y - uy, X + ux, Y + uy, SEG)
    p.s += s
    return p

def rk4(F, x0, y0, x1, n=400):
    """integrate y' = F(x, y) (y may be a tuple) from x0 to x1; returns list of (x, y)"""
    h = (x1 - x0) / n; x, y = x0, y0; pts = [(x, y)]
    vec = isinstance(y0, (tuple, list))
    def add(a, b, c=1.0):
        return tuple(ai + c * bi for ai, bi in zip(a, b)) if vec else a + c * b
    for _ in range(n):
        k1 = F(x, y); k2 = F(x + h / 2, add(y, k1, h / 2)); k3 = F(x + h / 2, add(y, k2, h / 2)); k4 = F(x + h, add(y, k3, h))
        if vec:
            y = tuple(yi + h / 6 * (a + 2 * b + 2 * c + d) for yi, a, b, c, d in zip(y, k1, k2, k3, k4))
        else:
            y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        x += h
        if (not vec and abs(y) > 1e6) or (vec and max(abs(v) for v in y) > 1e6): break
        pts.append((x, y))
    return pts

def poly(p, pts, cls='c1'):
    segs, cur = [], []
    for x, y in pts:
        if p.yr[0] - 0.01 <= y <= p.yr[1] + 0.01 and p.xr[0] - 0.01 <= x <= p.xr[1] + 0.01:
            cur.append('%.1f,%.1f' % (p.X(x), p.Y(y)))
        else:
            if len(cur) > 1: segs.append(cur)
            cur = []
    if len(cur) > 1: segs.append(cur)
    for c in segs:
        p.s += '<polyline class="%s" points="%s"/>' % (cls, ' '.join(c))
    return p

def phase_field(p, F, xs, ys, L=10):
    """direction field of a planar system x' = F(x, y)[0], y' = F(x, y)[1], drawn as short arrows"""
    for x in xs:
        for y in ys:
            u, v = F(x, y)
            dx = p.X(x + u) - p.X(x); dy = p.Y(y + v) - p.Y(y); n = math.hypot(dx, dy)
            if n == 0: continue
            ux, uy = dx / n * L / 2, dy / n * L / 2
            X, Y = p.X(x), p.Y(y)
            p.s += '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="1.2"/>' % (X - ux, Y - uy, X + ux, Y + uy, SEG)
            a = math.atan2(uy, ux); h = 4
            p.s += '<polygon fill="%s" points="%.1f,%.1f %.1f,%.1f %.1f,%.1f"/>' % (SEG, X + ux, Y + uy, X + ux - h * math.cos(a - .5), Y + uy - h * math.sin(a - .5), X + ux - h * math.cos(a + .5), Y + uy - h * math.sin(a + .5))
    return p

def traj(p, F, x0, y0, T=6, n=600, cls='c1', both=False, arrow_at=0.3):
    G = lambda t, z: F(z[0], z[1])
    pts = rk4(G, 0, (x0, y0), T, n)
    xy = [(z[0], z[1]) for _, z in pts]
    poly2(p, xy, cls)
    if both:
        back = rk4(lambda t, z: tuple(-c for c in F(z[0], z[1])), 0, (x0, y0), T, n)
        poly2(p, [(z[0], z[1]) for _, z in back], cls)
    k = int(len(xy) * arrow_at)
    if 0 < k < len(xy) - 1:
        (a, b), (c, d) = xy[k], xy[k + 1]
        if p.xr[0] < a < p.xr[1] and p.yr[0] < b < p.yr[1]:
            p.s += arrowhead(p.X(a), p.Y(b), p.X(c), p.Y(d))
    return p

def poly2(p, xy, cls):
    segs, cur = [], []
    for x, y in xy:
        if p.xr[0] <= x <= p.xr[1] and p.yr[0] <= y <= p.yr[1]:
            cur.append('%.1f,%.1f' % (p.X(x), p.Y(y)))
        else:
            if len(cur) > 1: segs.append(cur)
            cur = []
    if len(cur) > 1: segs.append(cur)
    for c in segs:
        p.s += '<polyline class="%s" points="%s"/>' % (cls, ' '.join(c))

def arrowhead(x1, y1, x2, y2, h=8):
    a = math.atan2(y2 - y1, x2 - x1)
    return '<polygon class="arh" points="%.1f,%.1f %.1f,%.1f %.1f,%.1f"/>' % (x2, y2, x2 - h * math.cos(a - .45), y2 - h * math.sin(a - .45), x2 - h * math.cos(a + .45), y2 - h * math.sin(a + .45))

def tx(x, y, s, cls='tx', a='middle'):
    return '<text class="%s" x="%.1f" y="%.1f" text-anchor="%s">%s</text>' % (cls, x, y, a, s)

def ln(x1, y1, x2, y2, cls='c1'):
    return '<line class="%s" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (cls, x1, y1, x2, y2)

def rng(a, b, step):
    out = []; v = a
    while v <= b + 1e-9:
        out.append(round(v, 6)); v += step
    return out

def sv(t):
    """^{..} and _{..} -> svg tspans (for figure labels)"""
    t = re.sub(r'\^\{(.+?)\}', r'<tspan baseline-shift="super" font-size="9">\1</tspan>', t)
    return re.sub(r'_\{(.+?)\}', r'<tspan baseline-shift="sub" font-size="9">\1</tspan>', t)

_ptxt = Plot.txt
def _txt(self, x, y, t, cls='tx', anchor='middle'): return _ptxt(self, x, y, sv(t), cls, anchor)
Plot.txt = _txt
_tx0 = tx
def tx(x, y, s, cls='tx', a='middle'): return _tx0(x, y, sv(s), cls, a)
