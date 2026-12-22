# shared drawing helpers for ch0 (toolbox) and ch10 (radicals)
from ch_helpers import *

SKY, GRN, AMB, PNK, VIO, GRY = '#38bdf8', '#34d399', '#fbbf24', '#fb7185', '#a78bfa', '#94a3b8'


def svg(w, h, label, inner):
    return '<svg viewBox="0 0 %d %d" role="img" aria-label="%s">%s</svg>' % (w, h, label, inner)


def sub(t):
    return '<tspan baseline-shift="sub" font-size="75%%">%s</tspan>' % t


def ctx(x, y, t, color, anchor='middle', size=12, bold=False):
    return '<text x="%.1f" y="%.1f" text-anchor="%s" style="fill:%s;font-size:%dpx;%s">%s</text>' % (x, y, anchor, color, size, 'font-weight:700' if bold else '', t)


def rect(x, y, w, h, color, op=1.0, rx=3):
    return '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%d" style="fill:%s;fill-opacity:%.2f"/>' % (x, y, w, h, rx, color, op)


def frame(x, y, w, h, color):
    return '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="8" style="fill:%s;fill-opacity:.08;stroke:%s;stroke-width:1.3"/>' % (x, y, w, h, color, color)


def elec(x, y, color=AMB, r=2.4):
    return '<circle cx="%.1f" cy="%.1f" r="%.1f" style="fill:%s"/>' % (x, y, r, color)


def lp(x, y, deg, d=15, color=AMB):
    """a lone pair around the atom at (x, y), in direction deg (0 = right, 90 = up)"""
    a = math.radians(deg)
    cx, cy = x + d * math.cos(a), y - d * math.sin(a)
    px, py = 3.6 * math.sin(a), 3.6 * math.cos(a)
    return elec(cx + px, cy + py, color) + elec(cx - px, cy - py, color)


def bond(p, q, n=1, trim=11):
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    ux, uy = dx / L * trim, dy / L * trim
    a = (p[0] + ux, p[1] + uy, q[0] - ux, q[1] - uy)
    return ln(*a) if n == 1 else dbl(*a) if n == 2 else ln(*a) + dbl(*a, 6)


def atom(p, t, dy=5):
    return txt(p[0], p[1] + dy, t, 'at')


def path(d, color, w=2, dashed=False):
    return '<path d="%s" style="fill:none;stroke:%s;stroke-width:%.1f%s"/>' % (d, color, w, ';stroke-dasharray:5 4' if dashed else '')


def arrow(x1, y, x2, label='', below=''):
    a = '<line class="ax" x1="%d" y1="%d" x2="%d" y2="%d"/><polygon class="cc" points="%d,%d %d,%d %d,%d"/>' % (x1, y, x2 - 8, y, x2, y, x2 - 9, y - 5, x2 - 9, y + 5)
    if label: a += txt((x1 + x2) / 2, y - 8, label, 'sm')
    if below: a += txt((x1 + x2) / 2, y + 16, below, 'sm')
    return a


def hook(x1, y1, cx, cy, x2, y2, color=PNK, full=False):
    """curved arrow (quadratic); a one-sided head (fishhook) unless full"""
    ang = math.atan2(y2 - cy, x2 - cx)
    s = path('M %.1f %.1f Q %.1f %.1f %.1f %.1f' % (x1, y1, cx, cy, x2, y2), color)
    side = 1 if (cx - x1) * (y2 - y1) - (cy - y1) * (x2 - x1) < 0 else -1
    for sg in ((1, -1) if full else (side,)):
        s += path('M %.1f %.1f L %.1f %.1f' % (x2, y2, x2 - 10 * math.cos(ang + sg * .5), y2 - 10 * math.sin(ang + sg * .5)), color)
    return s
