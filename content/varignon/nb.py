# short writing helpers for the long chapter notes (used with figsx): examples, lists, curved arrows
from st_helpers import *
import math
import re as _re



def ex(n, title, q, *sol):
    return '<div class="lb-ex"><b>Example %d · %s</b>%s%s</div>\n' % (n, title, q, ''.join('<p>%s</p>' % s for s in sol))


def ul(*items):
    return '<ul>\n%s</ul>\n' % ''.join('<li>%s</li>\n' % i for i in items)


def eq(*parts):
    return '<div class="lb-eq">%s</div>\n' % ' &nbsp;&nbsp;&nbsp; '.join(parts)


def table(head, *rows):
    return '<table><tr>%s</tr>\n%s</table>\n' % (''.join('<th>%s</th>' % h for h in head), ''.join('<tr>%s</tr>\n' % ''.join('<td>%s</td>' % c for c in r) for r in rows))


def spin(cx, cy, r, a0, a1, color=AMB, w=2.2):
    """circular arrow from angle a0 to a1 (degrees, counterclockwise when a1 > a0), head at a1"""
    n = 40
    P = [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy - r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
    s = '<polyline points="%s" style="fill:none;stroke:%s;stroke-width:%.1f"/>' % (' '.join('%.1f,%.1f' % p for p in P), color, w)
    a = math.atan2(P[-1][1] - P[-4][1], P[-1][0] - P[-4][0])
    x, y = P[-1]
    return s + '<polygon points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" style="fill:%s"/>' % (x + 4 * math.cos(a), y + 4 * math.sin(a), x - 6 * math.cos(a - .55), y - 6 * math.sin(a - .55), x - 6 * math.cos(a + .55), y - 6 * math.sin(a + .55), color)


def cpoly(pts, color, w=2.4):
    return '<polyline points="%s" style="fill:none;stroke:%s;stroke-width:%.1f"/>' % (' '.join('%.1f,%.1f' % p for p in pts), color, w)


def fillp(pts, color, op=.22):
    return '<polygon points="%s" style="fill:%s;fill-opacity:%.2f"/>' % (' '.join('%.1f,%.1f' % p for p in pts), color, op)


def notes(x, y, rows, step=22):
    """a column of text; rows starting with '*' are bold"""
    s = ''
    for r in rows:
        s += t(x, y, r[1:], 'ti') if r.startswith('*') else t(x, y, r, 'sm')
        y += step if r.startswith('*') else step - 4
    return s


_finish = finish


def finish(tid, html):
    """number the figures in the order in which they appear, then finish as usual"""
    order = []
    for m in _re.finditer(r'<figcaption><b>Figure (\d+)\.', html):
        order.append(m.group(1))
    mp = {old: str(i + 1) for i, old in enumerate(order)}
    html = _re.sub(r'Figure (\d+)', lambda m: 'Figure ' + mp.get(m.group(1), m.group(1)), html)
    html = _re.sub(r'(?<=_s)(?=[NWR]\b)', ' ', html)   # mu_sN -> mu_s N
    _finish(tid, html)
