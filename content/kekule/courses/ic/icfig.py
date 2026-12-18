"""Figure helpers for the Inorganic Chemistry course: energy-level and MO
diagrams, d-orbital splitting diagrams, unit cells and simple plots."""
import math
from common import txt, ln, path, rect, circ, arrow, svg, esc, Plot, COL

LW = 26  # default level width


def level(x, y, w=LW, cls='b2', col=None):
    st = ' style="stroke:%s"' % col if col else ''
    return ln(x - w / 2, y, x + w / 2, y, cls, st)


def spins(x, y, n, w=LW, col='#fbbf24'):
    """n electrons (0-2) drawn as up/down arrows on a level at (x, y)"""
    s = ''
    if n >= 1: s += arrow(x - (w * .18 if n > 1 else 0), y + 9, x - (w * .18 if n > 1 else 0), y - 9, 'b2', col, 5)
    if n >= 2: s += arrow(x + w * .18, y - 9, x + w * .18, y + 9, 'b2', col, 5)
    return s


def orb(x, y, n=0, lab='', w=LW, col=None, labside='right', cls='b2', sub=''):
    s = level(x, y, w, cls, col) + spins(x, y, n, w)
    if lab:
        if labside == 'right': s += txt(x + w / 2 + 6, y + 4, lab, 'sm', 'start')
        elif labside == 'left': s += txt(x - w / 2 - 6, y + 4, lab, 'sm', 'end')
        elif labside == 'above': s += txt(x, y - 12, lab, 'sm')
        else: s += txt(x, y + 18, lab, 'sm')
    if sub: s += txt(x, y + 20, sub, 'sm')
    return s


def tie(x1, y1, x2, y2, col='#64748b'):
    return ln(x1, y1, x2, y2, 'dash', ' style="stroke:%s;stroke-dasharray:3 3;opacity:.6"' % col)


def mo(w, h, title, left, right, center, links=(), llab='', rlab='', clab='', note=''):
    """Generic MO diagram.
    left/right/center: lists of (y, electrons, label) with x fixed per column.
    links: list of (side, index_in_side, index_in_center) with side 'l' or 'r'."""
    xl, xc, xr = w * .16, w * .5, w * .84
    s = txt(20, 22, title, 'ti', 'start') if title else ''
    for (y, n, lab) in left: s += orb(xl, y, n, lab, LW, None, 'left')
    for (y, n, lab) in right: s += orb(xr, y, n, lab, LW, None, 'right')
    for (y, n, lab) in center: s += orb(xc, y, n, lab, LW + 6, None, 'right')
    for side, i, j in links:
        src = left[i] if side == 'l' else right[i]
        x0 = xl + LW / 2 if side == 'l' else xr - LW / 2
        s += tie(x0, src[0], xc - (LW + 6) / 2 if side == 'l' else xc + (LW + 6) / 2, center[j][0])
    if llab: s += txt(xl, h - 10, llab, 'sm')
    if rlab: s += txt(xr, h - 10, rlab, 'sm')
    if clab: s += txt(xc, h - 10, clab, 'sm')
    if note: s += txt(w / 2, 40, note, 'sm')
    s += arrow(26, h - 36, 26, 40, 'b2', '#64748b', 6) + '<text class="sm" transform="translate(16 %.0f) rotate(-90)" text-anchor="middle">energy</text>' % ((h - 10) / 2)
    return svg(w, h, title or 'Molecular orbital diagram', s)


def dsplit(x, y, items, title='', w=240, lab=''):
    """d-orbital splitting column. items: list of (dy, electrons, label) measured downward from y."""
    s = txt(x, y - 40, title, 'at') if title else ''
    for dy, n, l in items:
        s += orb(x, y + dy, n, l, 34, None, 'right')
    if lab: s += txt(x, y + max(i[0] for i in items) + 40, lab, 'sm')
    return s


def barycentre(x, y, w=180, lab='barycentre (spherical field)'):
    return ln(x - w / 2, y, x + w / 2, y, 'dash', ' style="stroke:#64748b;stroke-dasharray:4 4;opacity:.7"') + txt(x, y - 6, lab, 'sm')


def cube(x, y, a, corners=True, body=False, face=False, col='#38bdf8'):
    """simple cubic unit cell in oblique projection"""
    d = a * .42
    pts = [(x, y), (x + a, y), (x + a, y - a), (x, y - a)]
    back = [(p[0] + d, p[1] - d) for p in pts]
    s = ''
    for i in range(4):
        s += ln(*pts[i], *pts[(i + 1) % 4], 'b2') + ln(*back[i], *back[(i + 1) % 4], 'b2', ' style="opacity:.55"') + ln(*pts[i], *back[i], 'b2', ' style="opacity:.75"')
    if corners:
        for p in pts + back: s += circ(p[0], p[1], 7, col, 'none', ' style="opacity:.95"')
    if body: s += circ(x + a / 2 + d / 2, y - a / 2 - d / 2, 8, '#fbbf24', 'none')
    if face:
        fc = [((pts[0][0] + pts[2][0]) / 2, (pts[0][1] + pts[2][1]) / 2), ((back[0][0] + back[2][0]) / 2, (back[0][1] + back[2][1]) / 2),
              ((pts[0][0] + back[1][0]) / 2, (pts[0][1] + back[1][1]) / 2), ((pts[3][0] + back[2][0]) / 2, (pts[3][1] + back[2][1]) / 2),
              ((pts[1][0] + back[2][0]) / 2, (pts[1][1] + back[2][1]) / 2), ((pts[0][0] + back[3][0]) / 2, (pts[0][1] + back[3][1]) / 2)]
        for p in fc: s += circ(p[0], p[1], 7, '#34d399', 'none')
    return s


def octa(x, y, r=52, labels=('L', 'L', 'L', 'L', 'L', 'L'), metal='M', col='#38bdf8'):
    """octahedral complex sketch: 4 in plane, 2 axial"""
    s = ''
    pos = [(x, y - r), (x, y + r), (x - r, y + r * .36), (x + r, y - r * .36), (x - r * .62, y - r * .5), (x + r * .62, y + r * .5)]
    for (px, py), lab in zip(pos, labels):
        s += ln(x, y, px, py, 'b2', ' style="opacity:.8"')
    for (px, py), lab in zip(pos, labels):
        s += circ(px, py, 13, 'rgba(56,189,248,.14)', col) + txt(px, py + 4, lab, 'sm')
    s += circ(x, y, 15, 'rgba(251,113,133,.18)', '#fb7185') + txt(x, y + 4, metal, 'sm')
    return s


def tetra(x, y, r=50, labels=('L', 'L', 'L', 'L'), metal='M', col='#34d399'):
    s = ''
    pos = [(x, y - r), (x - r * .9, y + r * .55), (x + r * .9, y + r * .55), (x + r * .25, y + r * .15)]
    for (px, py) in pos: s += ln(x, y, px, py, 'b2', ' style="opacity:.8"')
    for (px, py), lab in zip(pos, labels):
        s += circ(px, py, 13, 'rgba(52,211,153,.14)', col) + txt(px, py + 4, lab, 'sm')
    s += circ(x, y, 15, 'rgba(251,113,133,.18)', '#fb7185') + txt(x, y + 4, metal, 'sm')
    return s


def square(x, y, r=46, labels=('L', 'L', 'L', 'L'), metal='M', col='#a78bfa'):
    s = ''
    pos = [(x, y - r), (x, y + r), (x - r, y), (x + r, y)]
    for (px, py) in pos: s += ln(x, y, px, py, 'b2', ' style="opacity:.8"')
    for (px, py), lab in zip(pos, labels):
        s += circ(px, py, 13, 'rgba(167,139,250,.14)', col) + txt(px, py + 4, lab, 'sm')
    s += circ(x, y, 15, 'rgba(251,113,133,.18)', '#fb7185') + txt(x, y + 4, metal, 'sm')
    return s


def latimer(x, y, items, w=96, title=''):
    """items: [(species, E to the next), ...] last has E None"""
    s = txt(20, 22, title, 'ti', 'start') if title else ''
    for i, (sp, E) in enumerate(items):
        cx = x + i * w
        s += txt(cx, y, sp, 'at')
        if E is not None:
            s += ln(cx + 26, y - 5, cx + w - 26, y - 5, 'b2') + txt(cx + w / 2, y - 12, E, 'sm')
    return s
