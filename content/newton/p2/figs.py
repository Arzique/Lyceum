# small SVG helpers shared by the Physics 2 chapter builders (classes come from the .lb svg CSS in Newton)
import math

def svg(w, h, label, body):
    return '<svg viewBox="0 0 %d %d" role="img" aria-label="%s">%s</svg>' % (w, h, label, body)

def fig(n, svg_html, caption):
    return '<figure>%s<figcaption><b>Figure %d.</b> %s</figcaption></figure>' % (svg_html, n, caption)

def t(x, y, s, cls='', anchor='start'):
    c = ' class="%s"' % cls if cls else ''
    a = ' text-anchor="%s"' % anchor if anchor != 'start' else ''
    return '<text%s x="%.1f" y="%.1f"%s>%s</text>' % (c, x, y, a, s)

def line(x1, y1, x2, y2, cls='ax', dash=None):
    d = ' stroke-dasharray="%s"' % dash if dash else ''
    return '<line class="%s" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"%s/>' % (cls, x1, y1, x2, y2, d)

def poly(pts, cls='c1'):
    return '<polyline class="%s" points="%s"/>' % (cls, ' '.join('%.1f,%.1f' % p for p in pts))

def polygon(pts, cls='fl'):
    return '<polygon class="%s" points="%s"/>' % (cls, ' '.join('%.1f,%.1f' % p for p in pts))

def rect(x, y, w, h, cls='body', rx=4):
    return '<rect class="%s" x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%d"/>' % (cls, x, y, w, h, rx)

def circle(x, y, r, cls='dt'):
    return '<circle class="%s" cx="%.1f" cy="%.1f" r="%.1f"/>' % (cls, x, y, r)

def arrow(x1, y1, x2, y2, cls='arr', head='arrh', size=7):
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - size * math.cos(a - 0.45), y2 - size * math.sin(a - 0.45))
    p2 = (x2 - size * math.cos(a + 0.45), y2 - size * math.sin(a + 0.45))
    hc = ' fill="%s"' % head if head.startswith('#') else ' class="%s"' % head
    return line(x1, y1, x2, y2, cls) + '<polygon%s points="%.1f,%.1f %.1f,%.1f %.1f,%.1f"/>' % (hc, x2, y2, p1[0], p1[1], p2[0], p2[1])

def curve(f, a, b, X, Y, n=80, cls='c1'):
    return poly([(X(a + (b - a) * i / n), Y(f(a + (b - a) * i / n))) for i in range(n + 1)], cls)

def axes(ox, oy, w, h, xl, yl):
    return line(ox, oy + h, ox + w, oy + h) + line(ox, oy, ox, oy + h) + t(ox + w, oy + h + 16, xl, 'sm', 'end') + t(ox, oy - 8, yl, 'ti')

# ---- circuit symbols (added for the circuit chapters) ----
def wire(*pts):
    return poly(list(pts), 'ax')

def res(x1, y1, x2, y2, label=None, n=6, amp=7, lx=0, ly=0):
    """zig-zag resistor from (x1,y1) to (x2,y2); leads take 20% each end"""
    L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L; px, py = -uy, ux
    a, b = 0.2 * L, 0.8 * L
    pts = [(x1, y1), (x1 + ux * a, y1 + uy * a)]
    for i in range(n):
        s = a + (b - a) * (i + 0.5) / n; sg = 1 if i % 2 == 0 else -1
        pts.append((x1 + ux * s + px * amp * sg, y1 + uy * s + py * amp * sg))
    pts += [(x1 + ux * b, y1 + uy * b), (x2, y2)]
    s = '<polyline class="c1" points="%s"/>' % ' '.join('%.1f,%.1f' % p for p in pts)
    if label:
        s += t((x1 + x2) / 2 + px * 18 + lx, (y1 + y2) / 2 + py * 18 + 4 + ly, label, 'sm', 'middle')
    return s

def coil(x1, y1, x2, y2, label=None, n=4, lx=0, ly=0):
    """inductor (bumps) from (x1,y1) to (x2,y2)"""
    L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L; px, py = -uy, ux
    a, b = 0.2 * L, 0.8 * L; w = (b - a) / n
    d = 'M %.1f %.1f L %.1f %.1f' % (x1, y1, x1 + ux * a, y1 + uy * a)
    for i in range(n):
        e = a + w * (i + 1)
        d += ' A %.1f %.1f 0 0 1 %.1f %.1f' % (w / 2, w / 2, x1 + ux * e, y1 + uy * e)
    d += ' L %.1f %.1f' % (x2, y2)
    s = '<path class="c2" d="%s"/>' % d
    if label:
        s += t((x1 + x2) / 2 + px * 22 + lx, (y1 + y2) / 2 + py * 22 + 4 + ly, label, 'sm', 'middle')
    return s

def capv(x, y1, y2, label=None, gap=8, w=26):
    """capacitor in a vertical wire from y1 to y2 at x"""
    m = (y1 + y2) / 2
    s = line(x, y1, x, m - gap / 2, 'ax') + line(x, m + gap / 2, x, y2, 'ax')
    s += line(x - w / 2, m - gap / 2, x + w / 2, m - gap / 2, 'c3') + line(x - w / 2, m + gap / 2, x + w / 2, m + gap / 2, 'c3')
    if label: s += t(x + w / 2 + 6, m + 4, label, 'sm')
    return s

def caph(x1, x2, y, label=None, gap=8, w=26):
    m = (x1 + x2) / 2
    s = line(x1, y, m - gap / 2, y, 'ax') + line(m + gap / 2, y, x2, y, 'ax')
    s += line(m - gap / 2, y - w / 2, m - gap / 2, y + w / 2, 'c3') + line(m + gap / 2, y - w / 2, m + gap / 2, y + w / 2, 'c3')
    if label: s += t(m, y - w / 2 - 6, label, 'sm', 'middle')
    return s

def batv(x, y1, y2, label=None, up=True):
    """battery in a vertical wire; long plate (+) on top if up"""
    m = (y1 + y2) / 2; g = 5
    ya, yb = (m - g, m + g) if up else (m + g, m - g)
    s = line(x, y1, x, min(ya, yb), 'ax') + line(x, max(ya, yb), x, y2, 'ax')
    s += line(x - 14, ya, x + 14, ya, 'c2') + line(x - 7, yb, x + 7, yb, 'c2')
    s += t(x - 24, ya + 4, '+', 'sm', 'middle')
    if label: s += t(x + 20, m + 4, label, 'sm')
    return s

def acsrc(x, y, r=14, label=None):
    s = '<circle class="ax" cx="%.1f" cy="%.1f" r="%.1f"/>' % (x, y, r)
    s += '<path class="c2" d="M %.1f %.1f q %.1f %.1f %.1f 0 t %.1f 0"/>' % (x - r * .6, y, r * .3, -r * .7, r * .6, r * .6)
    if label: s += t(x + r + 6, y + 4, label, 'sm')
    return s

def loop_arrow(cx, cy, r, cw=True, cls='c3', col='#f472b6'):
    """circular arrow (300 degrees) drawn as a polyline; cw = clockwise on screen"""
    pts = []
    for i in range(41):
        a = math.radians(120 + (300 * i / 40) * (1 if cw else -1))   # screen angle, y down: +angle is clockwise
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    s = poly(pts, cls)
    (x1, y1), (x2, y2) = pts[-2], pts[-1]
    return s + arrow(x1, y1, x2, y2, cls, col, 8)


# ---- shared finishing step (added for the remaining chapters) ----
import re as _re
_SUBRX = _re.compile(r'(?<![A-Za-z_&#;])([A-Za-zαβγδεθλμρτωΣ\u0100-\u017F\u1E00-\u1EFF′]+)_([A-Za-z0-9θφω]+(?:/[A-Z](?![a-z_]))?)')
def _subs(seg, svgmode):
    if svgmode:
        return _SUBRX.sub(lambda m: m.group(1) + '<tspan baseline-shift="sub" font-size="8.5">' + m.group(2) + '</tspan>', seg)
    return _SUBRX.sub(lambda m: m.group(1) + '<sub>' + m.group(2) + '</sub>', seg)
def _sci(seg):
    return _re.sub(r'(?<![\w.])(-?)(\d+\.\d+)e([+-])(\d+)\b',
                   lambda m: ('−' if m.group(1) else '') + m.group(2) + ' × 10<sup>' + ('−' if m.group(3) == '-' else '') + str(int(m.group(4))) + '</sup>', seg)
def finish(tid, html):
    """x_y -> subscripts (tspan inside SVG text, <sub> in prose), e-notation -> x 10^n, write <tid>.html"""
    out = []
    html = _re.sub(r'<(?=[\s\d=√])', '&lt;', html)   # a bare '<' in text would hide everything up to the next '>' from the subscript pass
    for part in _re.split(r'(<svg.*?</svg>)', html, flags=_re.S):
        svgmode = part.startswith('<svg')
        # only touch text between tags, never attributes
        pieces = _re.split(r'(<[^>]+>)', part)
        pieces = [p if p.startswith('<') else _subs(_sci(p), svgmode) for p in pieces]
        s = ''.join(pieces)
        if svgmode:  # attributes: plain letters for screen readers
            s = _re.sub(r'aria-label="([^"]*)"', lambda m: 'aria-label="%s"' % m.group(1).replace('_', ''), s)
        out.append(s)
    html = ''.join(out)
    assert '`' not in html and '${' not in html
    open(tid + '.html', 'w', encoding='utf-8').write(html)
    print(tid + '.html', len(_re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', html, flags=_re.S).split()), 'words (rough)')

