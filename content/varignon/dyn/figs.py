# small SVG helpers shared by the Dynamics chapter builders (classes come from the .lb svg CSS in Varignon)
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

def ground(x1, x2, y, step=12):
    s = line(x1, y, x2, y, 'ax')
    x = x1
    while x < x2:
        s += line(x, y + 1, x - 7, y + 8, 'gr')
        x += step
    return s

def path(d, cls='c1', dash=None):
    da = ' stroke-dasharray="%s"' % dash if dash else ''
    return '<path class="%s" d="%s"%s/>' % (cls, d, da)

def arcp(cx, cy, r, a0, a1, cls='ax'):
    # arc from angle a0 to a1 in degrees (math convention, y up on screen means minus)
    p0 = (cx + r * math.cos(math.radians(a0)), cy - r * math.sin(math.radians(a0)))
    p1 = (cx + r * math.cos(math.radians(a1)), cy - r * math.sin(math.radians(a1)))
    large = 1 if abs(a1 - a0) > 180 else 0
    sweep = 0 if a1 > a0 else 1
    return '<path class="%s" d="M%.1f,%.1f A%.1f,%.1f 0 %d %d %.1f,%.1f"/>' % (cls, p0[0], p0[1], r, r, large, sweep, p1[0], p1[1])

def col(x1, y1, x2, y2, color, w=2.2, dash=None):
    d = ' stroke-dasharray="%s"' % dash if dash else ''
    return '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%.1f"%s/>' % (x1, y1, x2, y2, color, w, d)

def carrow(x1, y1, x2, y2, color, w=2.2, size=7):
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - size * math.cos(a - 0.45), y2 - size * math.sin(a - 0.45))
    p2 = (x2 - size * math.cos(a + 0.45), y2 - size * math.sin(a + 0.45))
    return col(x1, y1, x2, y2, color, w) + '<polygon fill="%s" points="%.1f,%.1f %.1f,%.1f %.1f,%.1f"/>' % (color, x2, y2, p1[0], p1[1], p2[0], p2[1])

def ct(x, y, s, color, anchor='start', size=12, bold=False):
    a = ' text-anchor="%s"' % anchor if anchor != 'start' else ''
    w = ' font-weight="700"' if bold else ''
    return '<text x="%.1f" y="%.1f" style="fill:%s;font-size:%spx"%s%s>%s</text>' % (x, y, color, size, a, w, s)

SKY, AMB, PINK, VIO, TEAL = '#38bdf8', '#f59e0b', '#f472b6', '#a78bfa', '#2dd4bf'
