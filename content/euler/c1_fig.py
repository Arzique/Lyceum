# figure helpers shared by the later Calculus I builders (units 8 to 12), on top of c1_draw
from c1_draw import *

FT, FA, FP, FS = 'rgba(45,212,191,.12)', 'rgba(251,191,36,.14)', 'rgba(244,114,182,.16)', 'rgba(56,189,248,.14)'
GRY = '#94a3b8'


def poly(pts, fill, stroke='none', w=1.6):
    return '<polygon points="%s" style="fill:%s;stroke:%s;stroke-width:%s;stroke-linejoin:round"/>' % (' '.join('%.1f,%.1f' % q for q in pts), fill, stroke, w)


def rect(x, y, w, h, fill, stroke='none', sw=1.4):
    return '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" style="fill:%s;stroke:%s;stroke-width:%s"/>' % (x, y, w, h, fill, stroke, sw)


def ell(x, y, rx, ry, fill='none', stroke=GRY, w=1.6, dash=''):
    return '<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" style="fill:%s;stroke:%s;stroke-width:%s%s"/>' % (x, y, rx, ry, fill, stroke, w, ';stroke-dasharray:' + dash if dash else '')


def para(p, pts, color, w=2.6, dash=''):
    return '<polyline points="%s" style="fill:none;stroke:%s;stroke-width:%s;stroke-linejoin:round%s"/>' % (' '.join('%.1f,%.1f' % (p.X(x), p.Y(y)) for x, y in pts), color, w, ';stroke-dasharray:' + dash if dash else '')


def gr(p, f, a, b, color, w=2.6, dash='', n=160):
    return para(p, [(a + (b - a) * i / n, f(a + (b - a) * i / n)) for i in range(n + 1)], color, w, dash)


def sg(p, x1, y1, x2, y2, c, w=2, dash=''):
    return seg(p.X(x1), p.Y(y1), p.X(x2), p.Y(y2), c, w, dash)


def area(p, f, a, b, fill, g=lambda x: 0, stroke='none', n=80):
    xs = [a + (b - a) * i / n for i in range(n + 1)]
    return poly([(p.X(x), p.Y(f(x))) for x in xs] + [(p.X(x), p.Y(g(x))) for x in reversed(xs)], fill, stroke)


def band(p, a, b, fill):
    return rect(p.X(a), p.oy, p.X(b) - p.X(a), p.h, fill)


def pt(p, x, y, cls='dt2', r=4):
    return dot(p.X(x), p.Y(y), cls, r)


def tang(p, x, y, m, c=PINK, r=36, w=2.4):
    # short tangent segment of slope m, r pixels each way
    kx, ky = p.X(1) - p.X(0), p.Y(0) - p.Y(1)
    a = math.atan2(m * ky, kx)
    return seg(p.X(x) - r * math.cos(a), p.Y(y) + r * math.sin(a), p.X(x) + r * math.cos(a), p.Y(y) - r * math.sin(a), c, w)


def note(x, y, lines, step=19):
    # stacked side notes: '!' = title, '#c' = coloured (t a p s), '' = small gap
    out = ''
    for l in lines:
        if not l:
            y += 11
            continue
        if l[0] == '!': out += tx(x, y, l[1:], 'ti', 'start')
        elif l[0] == '#': out += col(x, y, l[2:], {'t': TEAL, 'a': AMB, 'p': PINK, 's': SKY}[l[1]], 'start')
        else: out += tx(x, y, l, 'tx', 'start')
        y += step
    return out


def link(i, t):
    return '<a class="cm-l" data-p="c1:%s">%s</a>' % (i, t)
