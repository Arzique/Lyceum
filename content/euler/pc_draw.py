# drawing helpers for the later Pre-Calculus unit builders (on top of pc_helpers)
import math
from pc_helpers import *
pi = math.pi
D = math.radians
TEAL, AMB, PINK, SKY = '#2dd4bf', '#fbbf24', '#f472b6', '#38bdf8'


def L(x1, y1, x2, y2, cls='c1'):
    return '<line class="%s" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (cls, x1, y1, x2, y2)


def tx(x, y, s, cls='tx', a='middle'):
    return '<text class="%s" x="%.1f" y="%.1f" text-anchor="%s">%s</text>' % (cls, x, y, a, s)


def dot(x, y, cls='dt', r=4):
    return '<circle class="%s" cx="%.1f" cy="%.1f" r="%d"/>' % (cls, x, y, r)


def hole(x, y, color=TEAL):
    return '<circle cx="%.1f" cy="%.1f" r="4.5" style="fill:var(--s950,#0b0a14);stroke:%s;stroke-width:2"/>' % (x, y, color)


def arr(x1, y1, x2, y2, color, w=2.4, h=9):
    a = math.atan2(y2 - y1, x2 - x1)
    q = [(x2 - h * math.cos(a + d), y2 - h * math.sin(a + d)) for d in (.42, -.42)]
    return '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" style="stroke:%s;stroke-width:%.1f"/><polygon points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" style="fill:%s"/>' % (x1, y1, x2 - 5 * math.cos(a), y2 - 5 * math.sin(a), color, w, x2, y2, q[0][0], q[0][1], q[1][0], q[1][1], color)


def tri(A, B, C, labs=('A', 'B', 'C'), sides=('a', 'b', 'c')):
    # filled triangle with vertex labels pushed outward and side labels at midpoints
    P = [A, B, C]
    g = (sum(p[0] for p in P) / 3, sum(p[1] for p in P) / 3)
    s = '<polygon points="%s" style="fill:rgba(45,212,191,.10);stroke:%s;stroke-width:2.4;stroke-linejoin:round"/>' % (' '.join('%.1f,%.1f' % p for p in P), TEAL)
    def out(p, d):
        r = math.hypot(p[0] - g[0], p[1] - g[1]) or 1
        return p[0] + d * (p[0] - g[0]) / r, p[1] + d * (p[1] - g[1]) / r
    for p, l in zip(P, labs):
        q = out(p, 15); s += tx(q[0], q[1] + 5, l, 'ti')
    for i, l in enumerate(sides):
        u, v = P[(i + 1) % 3], P[(i + 2) % 3]
        m = ((u[0] + v[0]) / 2, (u[1] + v[1]) / 2)
        n = (v[1] - u[1], u[0] - v[0]); r = math.hypot(*n); n = (n[0] / r, n[1] / r)
        if (m[0] - g[0]) * n[0] + (m[1] - g[1]) * n[1] < 0: n = (-n[0], -n[1])
        s += tx(m[0] + 15 * n[0], m[1] + 15 * n[1] + 5, l, 'tx')
    return s


def plot(ox, oy, w, h, xr, yr, xticks, yticks):
    p = Plot(ox, oy, w, h, xr, yr, True, None, None)
    for v, lab in xticks:
        p.s += L(p.X(v), oy, p.X(v), oy + h, 'gr') + tx(p.X(v), oy + h + 13, lab, 'sm')
    for v, lab in yticks:
        p.s += L(ox, p.Y(v), ox + w, p.Y(v), 'gr') + tx(ox - 4, p.Y(v) + 3.5, lab, 'sm', 'end')
    return p


def ints(a, b, step=1):
    return [(i, str(i).replace('-', '−')) for i in range(a, b + 1, step)]


def eq(s):
    return '<p style="text-align:center">%s</p>\n' % s


def save(n, pages):
    import json, re
    for k, v in pages.items():
        assert '`' not in v and '${' not in v
    json.dump(pages, open('pc%d.json' % n, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print({k: len(re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', v, flags=re.S).split()) for k, v in pages.items()})
