# builds pc1.json: long-form "in depth" sections for Euler, Pre-Calculus unit 1 (Functions and Their Graphs)
import json, math

class Plot:
    def __init__(self, ox, oy, w, h, xr, yr, grid=True, xt=None, yt=None, xlab='x', ylab='y'):
        self.ox, self.oy, self.w, self.h, self.xr, self.yr = ox, oy, w, h, xr, yr
        self.s = ''
        if grid:
            for t in (xt or []):
                self.s += '<line class="gr" x1="%.1f" y1="%d" x2="%.1f" y2="%d"/>' % (self.X(t), oy, self.X(t), oy + h)
            for t in (yt or []):
                self.s += '<line class="gr" x1="%d" y1="%.1f" x2="%d" y2="%.1f"/>' % (ox, self.Y(t), ox + w, self.Y(t))
        if xr[0] <= 0 <= xr[1]:
            self.s += '<line class="ax" x1="%.1f" y1="%d" x2="%.1f" y2="%d"/>' % (self.X(0), oy, self.X(0), oy + h)
        if yr[0] <= 0 <= yr[1]:
            self.s += '<line class="ax" x1="%d" y1="%.1f" x2="%d" y2="%.1f"/>' % (ox, self.Y(0), ox + w, self.Y(0))
        self.s += '<rect class="fr" x="%d" y="%d" width="%d" height="%d"/>' % (ox, oy, w, h)
        for t in (xt or []):
            self.s += '<text class="sm" x="%.1f" y="%d" text-anchor="middle">%g</text>' % (self.X(t), oy + h + 13, t)
        for t in (yt or []):
            self.s += '<text class="sm" x="%d" y="%.1f" text-anchor="end">%g</text>' % (ox - 4, self.Y(t) + 3.5, t)
    def X(self, x): return self.ox + self.w * (x - self.xr[0]) / (self.xr[1] - self.xr[0])
    def Y(self, y): return self.oy + self.h - self.h * (y - self.yr[0]) / (self.yr[1] - self.yr[0])
    def curve(self, f, x0, x1, n=120, cls='c1', clip=True):
        segs, cur = [], []
        for i in range(n + 1):
            x = x0 + (x1 - x0) * i / n
            try:
                y = f(x)
            except Exception:
                y = None
            ok = y is not None and not (isinstance(y, float) and (math.isnan(y) or math.isinf(y))) and self.yr[0] - 0.5 <= y <= self.yr[1] + 0.5
            if ok:
                cur.append('%.1f,%.1f' % (self.X(x), self.Y(max(self.yr[0], min(self.yr[1], y)))))
            else:
                if len(cur) > 1: segs.append(cur)
                cur = []
        if len(cur) > 1: segs.append(cur)
        for c in segs:
            self.s += '<polyline class="%s" points="%s"/>' % (cls, ' '.join(c))
        return self
    def pt(self, x, y, cls='dt', r=4): self.s += '<circle class="%s" cx="%.1f" cy="%.1f" r="%d"/>' % (cls, self.X(x), self.Y(y), r); return self
    def txt(self, x, y, t, cls='tx', anchor='middle'): self.s += '<text class="%s" x="%.1f" y="%.1f" text-anchor="%s">%s</text>' % (cls, x, y, anchor, t); return self
    def tx(self, x, y, t, cls='tx', anchor='middle'): return self.txt(self.X(x), self.Y(y), t, cls, anchor)
    def line(self, x1, y1, x2, y2, cls='gh'): self.s += '<line class="%s" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (cls, self.X(x1), self.Y(y1), self.X(x2), self.Y(y2)); return self

def fig(inner, w, h, label, cap):
    return '<figure class="ef"><svg viewBox="0 0 %d %d" role="img" aria-label="%s">%s</svg><figcaption>%s</figcaption></figure>' % (w, h, label, inner, cap)

def arrow(x1, y1, x2, y2, cls='arr'):
    a = math.atan2(y2 - y1, x2 - x1); h = 8
    return '<line class="%s" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/><polygon class="arh" points="%.1f,%.1f %.1f,%.1f %.1f,%.1f"/>' % (cls, x1, y1, x2 - 2 * math.cos(a), y2 - 2 * math.sin(a), x2, y2, x2 - h * math.cos(a - .4), y2 - h * math.sin(a - .4), x2 - h * math.cos(a + .4), y2 - h * math.sin(a + .4))
