# support and beam symbols shared by the Statics chapter builders (from build_fbd.py)
from figsx import *

GREY = '#94a3b8'


def pin(x, y):
    return polygon([(x, y), (x - 14, y + 22), (x + 14, y + 22)], 'body') + circle(x, y, 4, 'dt2') + ground(x - 22, x + 22, y + 22, 8)


def roller(x, y):
    return polygon([(x, y), (x - 13, y + 16), (x + 13, y + 16)], 'body') + circle(x - 7, y + 21, 4.5, 'body') + circle(x + 7, y + 21, 4.5, 'body') + ground(x - 22, x + 22, y + 26, 8)


def wall(x, y1, y2, side=-1):
    s = line(x, y1, x, y2, 'ax')
    y = y1
    while y < y2:
        s += line(x, y, x + side * 8, y + 7, 'gr')
        y += 9
    return s


def beam(x1, x2, y, hgt=12):
    return rect(x1, y - hgt / 2, x2 - x1, hgt, 'body', 2)


def bar(x1, y1, x2, y2, w=8, color='#475569'):
    return '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%.1f" stroke-linecap="round"/>' % (x1, y1, x2, y2, color, w)


def dpoly(pts, color=GREY, w=1.6):
    return '<polyline points="%s" style="fill:none;stroke:%s;stroke-width:%.1f;stroke-dasharray:6 4"/>' % (' '.join('%.1f,%.1f' % p for p in pts), color, w)
