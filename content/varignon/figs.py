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
