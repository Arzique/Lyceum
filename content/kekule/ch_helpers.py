# builds ch1.html: the expanded Chapter 1 lesson of Kekule (Structure: shape and stability)
import math

def ln(x1, y1, x2, y2, cls='b'):
    return '<line class="%s" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (cls, x1, y1, x2, y2)

def dbl(x1, y1, x2, y2, off=3.5):
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy)
    nx, ny = -dy / L * off, dx / L * off
    return ln(x1 + nx, y1 + ny, x2 + nx, y2 + ny) + ln(x1 - nx, y1 - ny, x2 - nx, y2 - ny)

def tri(x1, y1, x2, y2, w=5):
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy)
    nx, ny = -dy / L * w, dx / L * w
    return '<polygon class="wd" points="%.1f,%.1f %.1f,%.1f %.1f,%.1f"/>' % (x1, y1, x2 + nx, y2 + ny, x2 - nx, y2 - ny)

def dash(x1, y1, x2, y2, n=6):
    s = ''
    for i in range(1, n + 1):
        t = i / n
        x, y = x1 + (x2 - x1) * t, y1 + (y2 - y1) * t
        dx, dy = x2 - x1, y2 - y1
        L = math.hypot(dx, dy)
        nx, ny = -dy / L * 5 * t, dx / L * 5 * t
        s += ln(x - nx, y - ny, x + nx, y + ny, 'b2')
    return s

def txt(x, y, t, cls='', anchor='middle'):
    return '<text class="%s" x="%.1f" y="%.1f" text-anchor="%s">%s</text>' % (cls, x, y, anchor, t)
