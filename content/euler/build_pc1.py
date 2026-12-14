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

# ============ Topic 1 figures
cells = [('f(x) = x', lambda x: x, -3, 3, 'c1'), ('f(x) = x²', lambda x: x * x, -3, 3, 'c1'), ('f(x) = x³', lambda x: x ** 3, -3, 3, 'c1'), ('f(x) = √x', lambda x: math.sqrt(x), 0, 3, 'c1'),
         ('f(x) = 1/x', None, -3, 3, 'c1'), ('f(x) = |x|', abs, -3, 3, 'c1'), ('f(x) = eˣ', math.exp, -3, 3, 'c2'), ('f(x) = ln x', lambda x: math.log(x), 0.05, 3, 'c2'),
         ('f(x) = sin x', math.sin, -3, 3, 'c3'), ('f(x) = cos x', math.cos, -3, 3, 'c3'), ('1/(1 + e⁻ˣ)', lambda x: 1 / (1 + math.exp(-x)), -3, 3, 'c3'), ('int(x)', None, -3, 3, 'c3')]
s = ''
for i, (name, f, x0, x1, cls) in enumerate(cells):
    r, c = divmod(i, 4)
    p = Plot(24 + c * 155, 30 + r * 118, 128, 84, (-3.2, 3.2), (-3.2, 3.2), grid=False)
    if name == 'f(x) = 1/x':
        p.curve(lambda x: 1 / x, -3, -0.2, 60, cls).curve(lambda x: 1 / x, 0.2, 3, 60, cls)
    elif name == 'int(x)':
        for k in range(-3, 3):
            p.line(k, k, k + 1, k, cls)
            p.pt(k, k, 'dt', 2.5)
    else:
        p.curve(f, x0, x1, 100, cls)
    p.txt(p.ox + p.w / 2, p.oy + p.h + 16, name, 'ti')
    s += p.s
f1 = fig(s, 640, 270, 'Graphs of the twelve basic functions', '<b>Figure 1.</b> The twelve parents on a common window. Teal: polynomial, root, reciprocal and absolute value. Amber: exponential and logarithm. Pink: sine, cosine, the logistic curve and the greatest integer step function.')

p1 = Plot(40, 24, 250, 190, (-4, 6), (-2, 10), xt=[-4, -2, 0, 2, 4, 6], yt=[0, 2, 4, 6, 8, 10])
p1.curve(lambda x: x * x, -3.2, 3.2, 100, 'gh').curve(lambda x: (x - 2) ** 2 + 1, -1.2, 5.2, 100, 'c1').pt(2, 1, 'dt2')
p1.tx(6, 3.2, 'y = (x − 2)² + 1', 'tx', 'end').tx(6, 2.0, 'dashed: parent x²', 'sm', 'end')
s = p1.s
p2 = Plot(340, 24, 250, 190, (-3, 3), (-6, 8), xt=[-3, -2, -1, 0, 1, 2, 3], yt=[-6, -4, -2, 0, 2, 4, 6, 8])
p2.curve(lambda x: x * x, -2.9, 2.9, 100, 'gh').curve(lambda x: 2 * x * x, -2.0, 2.0, 100, 'c1').curve(lambda x: -x * x + 0, -2.9, 2.9, 100, 'c2')
p2.tx(0, 6.6, 'y = 2x² (stretch)', 'tx', 'middle').tx(0, -4.8, 'y = −x² (reflect)', 'tx', 'middle')
s += p2.s + '<text class="ti" x="165" y="238" text-anchor="middle">shift right 2, up 1</text><text class="ti" x="465" y="238" text-anchor="middle">stretch and reflect</text>'
f2 = fig(s, 640, 250, 'Shifts, stretches and reflections of y = x²', '<b>Figure 2.</b> Left: the same parabola moved to the right by 2 and up by 1; the vertex travels with it. Right: a vertical stretch by 2 makes the parabola steeper, and a minus sign flips it over the x-axis. Gray dashed is the parent y = x².')

# ============ Topic 2 figures
def box(x, y, w, h, t1, t2):
    return '<rect class="bx" x="%d" y="%d" width="%d" height="%d" rx="8"/><text class="ti" x="%d" y="%d" text-anchor="middle">%s</text><text class="sm" x="%d" y="%d" text-anchor="middle">%s</text>' % (x, y, w, h, x + w / 2, y + 22, t1, x + w / 2, y + 40, t2)
s = '<text class="ti" x="20" y="22">(f ∘ g)(x): g first, then f. f(x) = x², g(x) = 3x − 1, x = 2</text>'
s += '<text class="tx" x="30" y="78" text-anchor="middle">2</text>' + arrow(46, 74, 96, 74) + box(100, 48, 130, 56, 'g', '3x − 1') + arrow(230, 74, 290, 74) + '<text class="tx" x="258" y="64" text-anchor="middle">5</text>' + box(294, 48, 130, 56, 'f', 'square') + arrow(424, 74, 480, 74) + '<text class="tx" x="515" y="78" text-anchor="middle">25</text>'
s += '<text class="sm" x="30" y="120">(f ∘ g)(2) = f(g(2)) = f(5) = 25</text>'
s += '<text class="ti" x="20" y="152">(g ∘ f)(x): f first, then g. Same two functions, opposite order</text>'
s += '<text class="tx" x="30" y="208" text-anchor="middle">2</text>' + arrow(46, 204, 96, 204) + box(100, 178, 130, 56, 'f', 'square') + arrow(230, 204, 290, 204) + '<text class="tx" x="258" y="194" text-anchor="middle">4</text>' + box(294, 178, 130, 56, 'g', '3x − 1') + arrow(424, 204, 480, 204) + '<text class="tx" x="515" y="208" text-anchor="middle">11</text>'
s += '<text class="sm" x="30" y="250">(g ∘ f)(2) = g(f(2)) = g(4) = 11. Since 25 ≠ 11, composition does not commute.</text>'
f3 = fig(s, 640, 262, 'Composition drawn as two machines in a row', '<b>Figure 3.</b> Composition as machines in series. The function written closest to x acts first. Reversing the order generally gives a different function.')

p = Plot(40, 20, 540, 180, (-6.5, 6.5), (-5, 5), xt=[-6, -4, -2, 0, 2, 4, 6], yt=[-4, -2, 0, 2, 4])
p.curve(lambda x: x / 2, -6.5, 6.5, 40, 'gh').curve(math.sin, -6.5, 6.5, 160, 'c2').curve(lambda x: x / 2 + math.sin(x), -6.5, 6.5, 200, 'c1')
p.tx(5.4, 3.4, 'f(x) = x/2', 'sm', 'start').tx(-6.3, 1.6, 'g(x) = sin x', 'sm', 'start').tx(-6.3, -4.4, '(f + g)(x) = x/2 + sin x', 'ti', 'start')
f4 = fig(p.s, 640, 225, 'Graph of a sum of two functions', '<b>Figure 4.</b> Adding functions means adding heights. Where sin x is 1, the sum sits 1 above the line y = x/2; where sin x is −1, it sits 1 below. The sum wiggles around the line.')

# ============ Topic 3 figures
cx, cy, R = 160, 120, 80
s = '<line class="ax" x1="40" y1="%d" x2="290" y2="%d"/><line class="ax" x1="%d" y1="20" x2="%d" y2="220"/><circle class="ci" cx="%d" cy="%d" r="%d"/>' % (cy, cy, cx, cx, cx, cy, R)
for t, lab, dx, dy, anc in ((0, 't = 0', 8, 14, 'start'), (math.pi / 2, 't = π/2', 6, -6, 'start'), (math.pi, 't = π', -8, 14, 'end'), (3 * math.pi / 2, 't = 3π/2', 6, 18, 'start')):
    x, y = cx + R * math.cos(t), cy - R * math.sin(t)
    s += '<circle class="dt" cx="%.1f" cy="%.1f" r="4.5"/><text class="sm" x="%.1f" y="%.1f" text-anchor="%s">%s</text>' % (x, y, x + dx, y + dy, anc, lab)
s += arrow(cx + R * math.cos(0.55), cy - R * math.sin(0.55), cx + R * math.cos(0.78), cy - R * math.sin(0.78), 'arr')
s += '<text class="ti" x="%d" y="14" text-anchor="middle">x = 3 cos t,  y = 3 sin t</text>' % cx
s += '<text class="ti" x="330" y="50">How to read it</text><text class="tx" x="330" y="76">• Each value of t gives one point (x, y).</text><text class="tx" x="330" y="98">• Increasing t moves the point counterclockwise.</text><text class="tx" x="330" y="120">• It returns to the start at t = 2π (one lap).</text><text class="tx" x="330" y="142">• Eliminating t: x² + y² = 9. That equation gives</text><text class="tx" x="330" y="162">  the shape but not the direction or the speed.</text><text class="sm" x="330" y="196">(The scale here is 1 unit = 27 px; radius 3.)</text>'
f5 = fig(s, 640, 236, 'A circle drawn by parametric equations', '<b>Figure 5.</b> A parametric curve is a path traced as t increases. The circle fails the vertical line test as a graph of y against x, but it is perfectly good as a path.')

p = Plot(50, 20, 230, 200, (-3, 5), (-3, 5), xt=[-2, 0, 2, 4], yt=[-2, 0, 2, 4])
p.line(-3, -3, 5, 5, 'gh').curve(math.exp, -3, 1.65, 100, 'c1').curve(lambda x: math.log(x), 0.05, 5, 120, 'c2')
p.pt(1, math.e, 'dt', 4).pt(math.e, 1, 'dt2', 4)
p.tx(0.9, 3.2, '(1, e)', 'sm', 'end').tx(3.0, 0.6, '(e, 1)', 'sm', 'start').tx(-1.8, 0.8, 'y = eˣ', 'tx', 'start').tx(3.4, 4.7, 'y = ln x', 'tx', 'start').tx(4.5, 3.9, 'y = x', 'sm', 'end')
s = p.s + '<text class="ti" x="330" y="46">Inverse = reflection over y = x</text><text class="tx" x="330" y="74">• If (a, b) is on f, then (b, a) is on f⁻¹.</text><text class="tx" x="330" y="96">• Domain and range trade places:</text><text class="tx" x="344" y="116">eˣ has range (0, ∞),</text><text class="tx" x="344" y="136">ln x has domain (0, ∞).</text><text class="tx" x="330" y="164">• Asymptotes also reflect: y = 0 becomes x = 0.</text>'
f6 = fig(s, 640, 244, 'A function and its inverse reflect across y = x', '<b>Figure 6.</b> eˣ and ln x are inverses. Fold the picture along the dashed line y = x and the curves land on each other; the point (1, e) lands on (e, 1).')

# ============ Topic 4 figures
f = lambda x: x ** 3 / 3 - x
p = Plot(40, 24, 330, 200, (-3, 3), (-3.5, 3.5), xt=[-2, -1, 0, 1, 2], yt=[-3, -2, -1, 0, 1, 2, 3])
p.curve(f, -2.5, 2.5, 140, 'c1')
p.pt(-1, f(-1), 'dt2', 5).pt(1, f(1), 'dt2', 5).pt(-2.5, f(-2.5), 'dt', 5).pt(2.5, f(2.5), 'dt', 5)
p.tx(-1, f(-1) + 0.55, 'local max', 'tx', 'middle').tx(1, f(1) - 0.7, 'local min', 'tx', 'middle').tx(2.45, f(2.5) + 0.45, 'absolute max', 'ti', 'end').tx(-2.45, f(-2.5) - 0.55, 'absolute min', 'ti', 'start')
s = p.s + '<text class="ti" x="410" y="46">f(x) = x³/3 − x on [−2.5, 2.5]</text><text class="tx" x="410" y="74">• Local max at x = −1, value 2/3.</text><text class="tx" x="410" y="96">• Local min at x = 1, value −2/3.</text><text class="tx" x="410" y="124">• The absolute extremes are at the</text><text class="tx" x="410" y="144">  endpoints: about ±2.71.</text><text class="tx" x="410" y="172">• A local extremum is the best value</text><text class="tx" x="410" y="192">  nearby; an absolute one is best on</text><text class="tx" x="410" y="212">  the whole interval.</text>'
f7 = fig(s, 640, 252, 'A cubic with local and absolute extrema', '<b>Figure 7.</b> A graph can have local extrema that are not absolute. On a closed interval, the absolute extremes may sit at endpoints.')

s = ''
for i, (name, fn, cls, verdict) in enumerate((('f(x) = x²', lambda x: x * x, 'c1', 'even: f(−x) = f(x)'), ('f(x) = x³', lambda x: x ** 3, 'c2', 'odd: f(−x) = −f(x)'), ('f(x) = x² + x', lambda x: x * x + x, 'c3', 'neither'))):
    p = Plot(24 + i * 205, 30, 170, 130, (-2.2, 2.2), (-3.5, 4.5), xt=[-2, -1, 0, 1, 2], yt=[])
    p.curve(fn, -2.1, 2.1, 100, cls)
    if i == 0:
        p.line(0, -3.5, 0, 4.5, 'gh'); p.pt(-1.5, 2.25, 'dt', 3.5).pt(1.5, 2.25, 'dt', 3.5)
    if i == 1:
        p.pt(-1.2, -1.728, 'dt', 3.5).pt(1.2, 1.728, 'dt', 3.5)
    s += p.s + '<text class="ti" x="%d" y="22" text-anchor="middle">%s</text><text class="sm" x="%d" y="196" text-anchor="middle">%s</text>' % (p.ox + 85, name, p.ox + 85, verdict)
s += '<text class="sm" x="109" y="212" text-anchor="middle">mirror image across the y-axis</text><text class="sm" x="314" y="212" text-anchor="middle">half turn about the origin</text><text class="sm" x="520" y="212" text-anchor="middle">no symmetry of either kind</text>'
f8 = fig(s, 640, 222, 'Even, odd and neither', '<b>Figure 8.</b> Symmetry in pictures. Even graphs are mirror images across the y-axis; odd graphs look the same after rotating 180° about the origin.')

# ============ Topic 5 figures
s = ''
pL = Plot(30, 30, 250, 150, (0, 6), (0, 14), xt=[1, 2, 3, 4, 5], yt=[0, 4, 8, 12])
pL.curve(lambda x: 2 * x + 1, 1, 5, 20, 'gh')
for x in range(1, 6): pL.pt(x, 2 * x + 1, 'dt', 4)
pE = Plot(350, 30, 250, 150, (0, 6), (0, 60), xt=[1, 2, 3, 4, 5], yt=[0, 20, 40, 60])
pE.curve(lambda x: 3 * 2 ** (x - 1), 1, 5, 60, 'gh')
for x in range(1, 6): pE.pt(x, 3 * 2 ** (x - 1), 'dt2', 4)
s += pL.s + pE.s
s += '<text class="ti" x="155" y="22" text-anchor="middle">3, 5, 7, 9, 11</text><text class="ti" x="475" y="22" text-anchor="middle">3, 6, 12, 24, 48</text>'
s += '<text class="tx" x="155" y="212" text-anchor="middle">equal steps in x give equal differences (+2)</text><text class="sm" x="155" y="230" text-anchor="middle">linear: y = 2x + 1</text>'
s += '<text class="tx" x="475" y="212" text-anchor="middle">equal steps in x give equal ratios (×2)</text><text class="sm" x="475" y="230" text-anchor="middle">exponential: y = 3 · 2ˣ⁻¹</text>'
f9 = fig(s, 640, 244, 'Telling linear from exponential data', '<b>Figure 9.</b> Two data sets that both start at 3. Differences tell you linear; ratios tell you exponential. Checking this before fitting a model saves a lot of guessing.')

p = Plot(40, 24, 300, 180, (0, 6), (0, 150), xt=[0, 1, 2, 3, 4, 5, 6], yt=[0, 50, 100, 150])
V = lambda x: x * (12 - 2 * x) ** 2
p.curve(V, 0, 6, 120, 'c1').pt(2, V(2), 'dt2', 5).tx(2.15, V(2) + 10, 'max V = 128 at x = 2', 'ti', 'start')
s = p.s + '<rect class="bx" x="400" y="40" width="130" height="130"/>'
for (a, b) in ((400, 40), (500, 40), (400, 140), (500, 140)):
    s += '<rect class="sq" x="%d" y="%d" width="30" height="30"/>' % (a, b)
s += '<text class="sm" x="415" y="60" text-anchor="middle">x</text><text class="sm" x="465" y="110" text-anchor="middle">12 in. square</text><text class="tx" x="395" y="196">cut x × x squares, fold up the sides</text><text class="tx" x="395" y="216">V = x(12 − 2x)², 0 &lt; x &lt; 6</text>'
f10 = fig(s, 640, 236, 'Volume of an open box as a function of the cut size', '<b>Figure 10.</b> Modeling turns a picture into a formula in one variable. The domain 0 &lt; x &lt; 6 comes from the geometry; the maximum is read from the graph (calculus will find it exactly).')

# ============ the text
T = {}

T['pc:the-twelve-basic-functions'] = f'''
<h2 id="deep-function">What a function is, in full</h2>
<p>A <b>function</b> is a rule that assigns to each input exactly one output. The set of allowed inputs is the <b>domain</b>, and the set of outputs that actually occur is the <b>range</b>. Two phrases matter: <i>each</i> input, and <i>exactly one</i> output. A rule that gives two outputs for the same input (like x = y², which gives y = 3 and y = −3 for x = 9) is a relation but not a function.</p>
<p>The <b>vertical line test</b> checks this on a graph: if any vertical line meets the graph more than once, one input has two outputs, so it is not a function. Functions can be given in four ways, and you should be able to move between them: a <b>formula</b> (f(x) = x² − 3), a <b>table</b> of values, a <b>graph</b>, and a <b>verbal description</b> ("the cost of parking is $4 for the first hour and $2 for each additional hour or part of one"). The notation f(a) means "the output when the input is a": for f(x) = x² − 3, f(2) = 1, f(−1) = −2, and f(a + 1) = (a + 1)² − 3 = a² + 2a − 2. The last one is where students slip: you substitute the whole expression and then simplify.</p>
<p>To find a <b>domain</b> from a formula, start with all real numbers and remove what breaks the rule: a zero in a denominator, a negative number under an even root, a nonpositive input to a logarithm. For f(x) = √(x + 3)/(x − 1) you need x + 3 ≥ 0 and x ≠ 1, so the domain is [−3, 1) ∪ (1, ∞). To find a <b>range</b>, think about the graph: what heights does it reach? Ranges are usually harder, which is why the library below matters.</p>

<h2 id="deep-library">Why a library of twelve graphs</h2>
<p>Almost every function in this course is one of twelve <b>parents</b> that has been moved or stretched. If you can sketch the parent from memory, you can sketch any relative of it in a few seconds, and you can read off its domain, range, symmetry, asymptotes and end behavior without computing anything. Figure 1 shows all twelve on one window.</p>
{f1}
<p>Study each one for a few things. <b>Shape and direction:</b> x² and |x| both open upward but one is smooth and one has a corner; x³ flattens at the origin while x does not. <b>Behavior near trouble spots:</b> 1/x blows up as x → 0 from either side, with opposite signs; ln x drops without bound as x → 0⁺ but climbs very slowly for large x. <b>Growth:</b> eˣ eventually beats every polynomial; ln x is slower than every power of x; sin x and cos x never leave [−1, 1]. The logistic curve looks like a stretched S: it grows slowly, then fast, then levels off at an upper limit, which is why it models populations that run out of room.</p>
<p>The greatest integer function int(x) (also written ⌊x⌋) gives the largest integer that is not above x, so int(2.7) = 2 and int(−1.2) = −2. Its graph is a staircase with a solid dot at the left end of each step and an open circle at the right end. Remember that int(−1.2) is −2, not −1: "greatest integer not above" always rounds down.</p>

<h2 id="deep-transform">Moving the parents around</h2>
<p>Once you know a parent f, the family y = a·f(x − h) + k is built by four steps, and the order is the one a calculator follows: inside the parentheses first, then the multiplier, then the vertical shift.</p>
<ul>
<li><b>Horizontal shift by h:</b> f(x − h) moves the graph <i>right</i> by h (and left if h is negative). It looks backward, because a point that was at x = 0 now has to be at x = h to produce the same output.</li>
<li><b>Vertical stretch by |a|:</b> a·f(x) multiplies every height by a. If a is negative the graph also flips over the x-axis.</li>
<li><b>Horizontal changes:</b> f(bx) shrinks the graph horizontally by a factor of b (so it is <i>narrower</i> for b &gt; 1), and f(−x) reflects over the y-axis.</li>
<li><b>Vertical shift by k:</b> f(x) + k moves the graph up by k.</li>
</ul>
{f2}
<p>A transformed graph carries its parent's features with it. Everything about y = −2√(x − 3) + 1 follows from √x: the graph starts at the point (3, 1), the "corner" of the half-parabola, opens to the right, and is reflected so it falls from there. Its domain is [3, ∞) and its range is (−∞, 1]. No plotting needed.</p>

<h2 id="deep-piecewise">Piecewise functions and absolute value</h2>
<p>A <b>piecewise</b> function uses different formulas on different parts of its domain, as in f(x) = x² if x &lt; 1 and f(x) = 3 − x if x ≥ 1. To evaluate, find which interval the input is in. To graph, draw each piece only on its interval, with a solid dot where an endpoint is included and an open circle where it is not. The absolute value is piecewise too: |x| = x for x ≥ 0 and −x for x &lt; 0. That is why |x − 2| has a corner at x = 2, where the inside is zero, and why every equation of the form |A| = B splits into two cases (A = B or A = −B).</p>
<h2 id="deep-domain">Reading domain and range from a graph</h2>
<p>For the domain, sweep a vertical line across the picture: the domain is every x where it hits the graph. For the range, sweep a horizontal line: the range is every y it hits. Pay attention to open circles (excluded), solid dots (included), arrows (continues forever) and asymptotes (approached but never reached). For f(x) = 3/(x + 2) − 1, the parent 1/x has been moved left 2 and down 1, so its asymptotes are x = −2 and y = −1, and the domain and range are all reals except −2 and −1 respectively.</p>

<h2 id="deep-examples">More worked examples</h2>
<p><b>A.</b> Evaluate f(x) = x² − 3x for f(a + 1) and for f(x + h) − f(x), h ≠ 0.</p>
<p>f(a + 1) = (a + 1)² − 3(a + 1) = a² + 2a + 1 − 3a − 3 = <b>a² − a − 2</b>. f(x + h) − f(x) = (x + h)² − 3(x + h) − x² + 3x = 2xh + h² − 3h, so dividing by h gives the <b>difference quotient</b> 2x + h − 3, which unit 11 uses to define the derivative.</p>
<p><b>B.</b> Domain of f(x) = √(x + 3)/(x − 1).</p>
<p>The numerator requires x + 3 ≥ 0, so x ≥ −3. The denominator requires x ≠ 1. The domain is <b>[−3, 1) ∪ (1, ∞)</b>.</p>
<p><b>C.</b> Describe y = −2√(x − 3) + 1 by transforming y = √x.</p>
<p>Shift right 3 (replace x with x − 3); stretch vertically by 2 and flip over the x-axis (multiply by −2); shift up 1. Start point (3, 1). Domain <b>[3, ∞)</b>, range <b>(−∞, 1]</b>.</p>
<p><b>D.</b> A parking garage charges $4 for the first hour, then $2 for each additional hour or part of one, up to $20. Write the cost as a piecewise function C(t) for 0 &lt; t ≤ 24.</p>
<p>Charge $4 for t ≤ 1 and then add $2 for every additional started hour: C(t) = 4 + 2(⌈t⌉ − 1) = 2⌈t⌉ + 2, capped at 20. So C(t) = 2⌈t⌉ + 2 for 0 &lt; t ≤ 9, and C(t) = 20 for 9 &lt; t ≤ 24. (⌈t⌉ is the least integer not below t: a step function, a relative of int(x).)</p>
'''

T['pc:building-functions-from-functions'] = f'''
<h2 id="deep-combine">Making new functions from old</h2>
<p>You can combine two functions the way you combine numbers. Adding, subtracting and multiplying work pointwise: at each x you compute f(x) and g(x), then add (or subtract, or multiply) the results. The new function is defined only where <i>both</i> are, which is why the domain of a sum, difference or product is the <b>intersection</b> of the two domains. A quotient also needs g(x) ≠ 0.</p>
{f4}
<p>Graphically, adding functions means adding heights. A useful habit: sketch the simpler graph first and treat the other as a wiggle around it. For x/2 + sin x, the line y = x/2 is the backbone, and sin x pushes the graph up or down by at most 1. The result climbs steadily but pauses and wiggles, because sine's rise and fall are small next to a line with a steady positive slope near the x-axis. Products and quotients are harder to sketch, but their zeros are easy: (fg)(x) = 0 wherever f or g is zero, and (f/g)(x) = 0 only where f is zero and g is not.</p>

<h2 id="deep-compose">Composition: one function feeding another</h2>
<p>Composition is different in kind: the <b>output of one function becomes the input of another</b>. In (f ∘ g)(x) = f(g(x)), the function written next to x, here g, acts first. Think of two machines in a row (Figure 3): put x into g, then put whatever comes out into f.</p>
{f3}
<p>Since the order of the machines matters, f ∘ g and g ∘ f are generally different functions. When they happen to be equal (f(x) = 2x and g(x) = x/2 undo each other and give x both ways), it is a signal that the functions are inverses, which is the subject of the next topic.</p>
<p>Finding a composition algebraically means <b>substituting the entire inner function wherever x appears in the outer function</b>. With f(x) = x² − x and g(x) = x + 1: (f ∘ g)(x) = (x + 1)² − (x + 1) = x² + 2x + 1 − x − 1 = x² + x, but (g ∘ f)(x) = (x² − x) + 1 = x² − x + 1. Evaluate inner first with numbers too: (f ∘ g)(3) = f(g(3)) = f(4) = 12. When the functions are given as tables or graphs, trace it: find g(3) in g's table, then look that value up in f's table.</p>
<h2 id="deep-domain-comp">The domain of a composition</h2>
<p>For f(g(x)) to make sense, two things must hold: x has to be allowed in <b>g</b>, and the output g(x) has to be allowed in <b>f</b>. Both conditions apply, and the first is the one students forget, because after simplifying, the formula may hide it. Take f(x) = √x and g(x) = 1/(x − 2). Then (f ∘ g)(x) = √(1/(x − 2)). Here x ≠ 2 (from g) and 1/(x − 2) ≥ 0 (from f). The second gives x &gt; 2, and the first is already included, so the domain is <b>(2, ∞)</b>. Now try f(x) = x + 1 and g(x) = 1/x. The composition is 1/x + 1, and although the formula "looks harmless" at x = 0, it is not in the domain because g(0) is undefined. The same function written as (1 + x)/x makes the restriction visible again.</p>

<h2 id="deep-decomp">Taking a function apart</h2>
<p>Decomposition reverses composition: given h, find an outer f and an inner g so that h = f ∘ g. Look for the <b>last operation you would perform</b> when evaluating h at a number: that is f. Everything before it is g. For h(x) = √(3x + 1), you would compute 3x + 1 first and take the square root last, so g(x) = 3x + 1 and f(x) = √x. For h(x) = 1/(x² + 4)³: evaluate x² + 4, cube, then take the reciprocal. There are three layers, so use two compositions: g(x) = x² + 4, f(x) = 1/x³. Or, even better, think of h as k ∘ f ∘ g with k(x) = 1/x, f(x) = x³, g(x) = x² + 4.</p>
<p>There is more than one correct split, but the useful ones have an inner function that actually <i>does</i> something. Choosing g(x) = x is legal and useless. In calculus, differentiating a composition (the chain rule) says to differentiate the outer function, evaluated at the inner function, then multiply by the derivative of the inner function. If you cannot see the layers, you cannot start.</p>
<h2 id="deep-transform2">Transformations are compositions</h2>
<p>Every transformation is a composition with a simple function. f(x − 3) is f composed with the shift g(x) = x − 3; 2f(x) is the composition of f with doubling; −f(x) is the composition of f with negation; f(2x) is f composed with g(x) = 2x. This also explains why changes inside the parentheses act opposite to what you expect: they happen before f gets the input. A shift of 3 inside moves the graph right by 3 because you need x − 3 to hit the value f was waiting for.</p>

<h2 id="deep-examples2">More worked examples</h2>
<p><b>A.</b> For f(x) = √(4 − x) and g(x) = x² find (f ∘ g)(x) and its domain.</p>
<p>(f ∘ g)(x) = √(4 − x²). Need 4 − x² ≥ 0, so x² ≤ 4 and <b>−2 ≤ x ≤ 2</b>, i.e. [−2, 2]. The g part (all reals) adds no restriction.</p>
<p><b>B.</b> For f(x) = 1/x and g(x) = √x find f ∘ g and g ∘ f with domains.</p>
<p>(f ∘ g)(x) = 1/√x, domain (0, ∞) (need x ≥ 0 for the root and a nonzero denominator). (g ∘ f)(x) = √(1/x), domain (0, ∞) as well, since 1/x must be nonnegative. Both are equal here: 1/√x = √(1/x). A rare case where the order does not matter, because both are powers of x.</p>
<p><b>C.</b> Decompose h(x) = |2x − 5| + 3.</p>
<p>Evaluate 2x − 5, take the absolute value, add 3. Write h = f ∘ g with g(x) = 2x − 5 and f(x) = |x| + 3 (or three layers, using g(x) = 2x − 5, a(x) = |x|, f(x) = x + 3).</p>
<p><b>D.</b> A balloon's radius grows as r(t) = 2t cm after t seconds. Its volume is V(r) = (4/3)πr³. Write the volume as a function of time.</p>
<p>(V ∘ r)(t) = (4/3)π(2t)³ = (32/3)πt³ cm³. Composition lets you chain two relationships (time to radius, radius to volume) into one.</p>
'''

T['pc:parametric-relations-and-inverses'] = f'''
<h2 id="deep-inverse">Inverse functions: running the machine backward</h2>
<p>A function takes an input to an output. Its <b>inverse</b> f⁻¹ takes that output back to the original input, so the two undo each other: f⁻¹(f(x)) = x and f(f⁻¹(x)) = x. (The −1 is not an exponent: f⁻¹(x) is not 1/f(x).) A real-life example: converting Celsius to Fahrenheit is F = 1.8C + 32, and converting back is C = (F − 32)/1.8. The second formula is the inverse of the first.</p>
<p>An inverse can only exist if the original function never gives the same output for two different inputs, otherwise, going backward, you would not know which input to return. Such a function is <b>one-to-one</b>. The <b>horizontal line test</b> checks it: if every horizontal line meets the graph at most once, the function is one-to-one. y = x² fails (the line y = 4 hits at x = ±2), while y = x³ and y = eˣ pass.</p>
<p><b>To find an inverse</b> follow the recipe: (1) write y = f(x); (2) <b>swap</b> x and y; (3) solve for y; (4) name it f⁻¹(x) and state its domain. For f(x) = (2x + 1)/(x − 3): swap to x = (2y + 1)/(y − 3), so x(y − 3) = 2y + 1, which gives xy − 3x = 2y + 1, then xy − 2y = 3x + 1, so y(x − 2) = 3x + 1, so f⁻¹(x) = (3x + 1)/(x − 2). Check with a number: f(4) = 9/1 = 9 and f⁻¹(9) = 28/7 = 4. ✓</p>
{f6}
<p>Because swapping x and y swaps the coordinates of every point, <b>the graph of f⁻¹ is the graph of f reflected over the line y = x</b> (Figure 6). That reflection also swaps domain and range: if f has domain D and range R, then f⁻¹ has domain R and range D. A good check on any inverse you compute is that its domain matches the original's range.</p>
<h2 id="deep-restrict">Making an inverse exist</h2>
<p>When a function fails the horizontal line test, cut its domain to a piece that passes. f(x) = x² on [0, ∞) is one-to-one, with inverse √x; on (−∞, 0] it is also one-to-one but with inverse −√x. The restriction is a choice, and by convention we take the piece nearest the origin that includes the "principal" values. This is exactly how the inverse trigonometric functions are made in unit 7: sine is restricted to [−π/2, π/2], cosine to [0, π] and tangent to (−π/2, π/2), and each restriction is called the <b>principal range</b>.</p>

<h2 id="deep-param">Parametric equations: paths and motion</h2>
<p>Sometimes y is not a function of x, or it is easier to describe where an object is at each <i>moment</i>. A parametric curve gives both coordinates as functions of a third variable, the <b>parameter</b> t, usually thought of as time: x = f(t), y = g(t). Each value of t produces a point; as t increases, the points trace a path (Figure 5). Because a path can cross itself, loop or even go backward, parametric curves describe shapes that no single function y = f(x) can.</p>
{f5}
<p>To <b>graph</b> a parametric curve by hand, make a table of t, x and y, plot the points in order and connect them with arrows showing the direction of increasing t. To <b>eliminate the parameter</b> (get an equation in x and y), solve one equation for t and substitute, or combine them with an identity: x = 3 cos t and y = 3 sin t give x² + y² = 9(cos²t + sin²t) = 9. But elimination loses information about <i>how</i> the curve is traced. The curve x = cos t, y = sin t, the curve x = cos 2t, y = sin 2t and the curve x = cos t, y = −sin t all satisfy x² + y² = 1, but they differ in speed and direction. And when t is restricted (say 0 ≤ t ≤ π), only part of the rectangular graph is traced: x = t², y = t with t ≥ 0 gives only the upper half of the parabola x = y².</p>
<p>Straight lines have a clean parametrization: the line through (x₀, y₀) and (x₁, y₁) is x = x₀ + (x₁ − x₀)t, y = y₀ + (y₁ − y₀)t. At t = 0 you are at the first point, at t = 1 at the second, and for t between 0 and 1 on the segment between them. It is the simplest example of a pattern ("start plus t times direction") that returns in vectors in unit 10 and again in Calculus III.</p>

<h2 id="deep-examples3">More worked examples</h2>
<p><b>A.</b> Find the inverse of f(x) = ∛(x − 4) + 2.</p>
<p>y = ∛(x − 4) + 2. Swap: x = ∛(y − 4) + 2. Solve: x − 2 = ∛(y − 4), so (x − 2)³ = y − 4, and f⁻¹(x) = (x − 2)³ + 4. Domain and range are all reals for both.</p>
<p><b>B.</b> f(x) = x² − 6x on [3, ∞). Find the inverse.</p>
<p>Complete the square: f(x) = (x − 3)² − 9. On [3, ∞) it is increasing from −9, so range is [−9, ∞). Swap and solve: x = (y − 3)² − 9, so y = 3 + √(x + 9) (the + sign because y ≥ 3). f⁻¹(x) = <b>3 + √(x + 9)</b>, domain [−9, ∞), range [3, ∞). The domain and range swapped.</p>
<p><b>C.</b> Eliminate the parameter: x = 2t − 1, y = 4t². Describe the curve.</p>
<p>t = (x + 1)/2, so y = 4((x + 1)/2)² = (x + 1)². It is a parabola with vertex (−1, 0), traced left to right as t increases (x increases with t).</p>
<p><b>D.</b> A ball is thrown so that x = 12t, y = 16t − 4.9t² (meters, seconds). When does it land and how far has it gone?</p>
<p>It lands when y = 0: t(16 − 4.9t) = 0, so t = 16/4.9 = 3.27 s. Horizontal distance x = 12(3.27) = <b>39.2 m</b>. Eliminating t: y = (4/3)x − (4.9/144)x², a parabola, which is the familiar projectile path.</p>
'''

T['pc:symmetry-boundedness-and-extrema'] = f'''
<h2 id="deep-sym">Symmetry: a shortcut worth having</h2>
<p>If a graph has a symmetry, you only need to understand half of it. There are two kinds you must know (Figure 8).</p>
{f8}
<ul>
<li><b>Even functions</b> satisfy f(−x) = f(x) for every x in the domain. The graph is a mirror image across the y-axis. Examples: x², |x|, cos x, x⁴ + 3x² − 7.</li>
<li><b>Odd functions</b> satisfy f(−x) = −f(x). The graph is unchanged by a 180° rotation about the origin. Examples: x, x³, sin x, 1/x.</li>
</ul>
<p>To test algebraically, <b>substitute −x for x, simplify, and compare with f(x) and with −f(x)</b>. For f(x) = x³ − x: f(−x) = (−x)³ − (−x) = −x³ + x = −(x³ − x) = −f(x), so f is odd. For f(x) = x² + x: f(−x) = x² − x, which equals neither f(x) nor −f(x), so f is neither. Two shortcuts: a polynomial is even if every power is even, odd if every power is odd, and neither if it mixes them; and the domain itself must be symmetric about 0 (a function defined only for x ≥ 0 cannot be even or odd). Combine them like numbers: even × even = even, odd × odd = even, even × odd = odd.</p>
<p>A third kind is symmetry about the line y = x. A relation has it exactly when it equals its own inverse (like y = 1/x), a connection that returns in the previous topic.</p>

<h2 id="deep-bounded">Bounded and unbounded</h2>
<p>A function is <b>bounded above</b> if there is a number M with f(x) ≤ M for all x in the domain, <b>bounded below</b> if there is m with f(x) ≥ m, and <b>bounded</b> if both. In pictures: bounded above means the graph never goes above some horizontal line. x² is bounded below (by 0) but not above; sin x is bounded (between −1 and 1); x³ is neither; 1/(1 + x²) is bounded (between 0 and 1). Boundedness separates behavior that levels off from behavior that runs away, and it is the first step toward the limit ideas of unit 11. A model that predicts a population of 10 billion rabbits is telling you the model's range is unbounded where the physical situation is not.</p>

<h2 id="deep-extrema">Local and absolute extrema</h2>
<p>An <b>absolute (global) maximum</b> is the highest value the function ever reaches on its domain; a <b>local maximum</b> at x = c is the highest value in some interval around c, even if the graph goes higher elsewhere. Minima are the same upside down. Together they are called <b>extrema</b>. In Figure 7, x³/3 − x has a local max at x = −1 and a local min at x = 1, but on the interval [−2.5, 2.5] the absolute max and min are at the <b>endpoints</b>, not at the turning points.</p>
{f7}
<p>Three facts to remember: (1) A function might have no absolute maximum at all (x³ on the reals), or have one without a minimum (−x² has a maximum at 0 and no minimum). (2) On a <b>closed interval</b>, a continuous function always has both an absolute max and an absolute min; this is the Extreme Value Theorem you will meet in Calculus I. (3) To find an absolute extremum on a closed interval, compare the local-extremum values and the values at the endpoints. With a graphing tool you find extrema by reading the turning points; with calculus you will find them exactly by setting the derivative to zero.</p>

<h2 id="deep-incdec">Increasing and decreasing</h2>
<p>A function is <b>increasing</b> on an interval if f gets larger as x moves right: for any a &lt; b in the interval, f(a) &lt; f(b). It is <b>decreasing</b> if f(a) &gt; f(b). State these as <b>intervals of x</b>, not y: "increasing on (−∞, −1) and (1, ∞), decreasing on (−1, 1)". The places where the direction changes are the local extrema. Use parentheses at the turning points, since at the turning point itself the function is neither rising nor falling. A <b>constant</b> interval is flat, like each step of int(x).</p>

<h2 id="deep-examples4">More worked examples</h2>
<p><b>A.</b> Decide whether f(x) = x/(x² + 1) is even, odd or neither.</p>
<p>f(−x) = (−x)/((−x)² + 1) = −x/(x² + 1) = −f(x). <b>Odd</b>. Its graph is symmetric about the origin, so its largest value (at x = 1, value 1/2) is matched by a smallest value (at x = −1, value −1/2).</p>
<p><b>B.</b> Is f(x) = |x| + x even, odd or neither?</p>
<p>f(−x) = |x| − x. For x = 3, f(3) = 6 and f(−3) = 0, which is not f(3) and not −f(3) = −6. <b>Neither.</b> (An even function plus an odd function is generally neither.)</p>
<p><b>C.</b> A graph rises from (−4, −2) to a peak at (−1, 3), falls to a valley at (2, −1), then rises to (5, 4). Describe its extrema on [−4, 5].</p>
<p>Local max 3 at x = −1; local min −1 at x = 2. At the endpoints, f(−4) = −2 and f(5) = 4. Absolute max <b>4 at x = 5</b> (an endpoint); absolute min <b>−2 at x = −4</b> (the other endpoint). Increasing on (−4, −1) and (2, 5); decreasing on (−1, 2).</p>
<p><b>D.</b> Is f(x) = 5/(1 + x²) bounded? Find its absolute maximum.</p>
<p>1 + x² ≥ 1, so 0 &lt; f(x) ≤ 5: bounded. The maximum is <b>5 at x = 0</b>; there is no minimum, since f approaches 0 but never reaches it.</p>
'''

T['pc:modeling-with-functions'] = f'''
<h2 id="deep-process">Modeling as a process</h2>
<p>A <b>mathematical model</b> is a function that describes how one quantity depends on another. Modeling is not a single technique; it is a routine of five steps, and the second one is where most of the thinking happens.</p>
<ol>
<li><b>Understand the situation.</b> Draw a picture, name the quantities, put units on them, and decide what depends on what.</li>
<li><b>Choose a family.</b> Does the quantity change by a constant amount (linear), by a constant percent (exponential), as the square of something (quadratic or power), periodically (sinusoidal), or does it level off (logistic)? The table below gives the usual clues.</li>
<li><b>Find the parameters.</b> Use given values, or two or more points, or a regression on data.</li>
<li><b>Check against reality.</b> Does it match the data you did not use? Does it give sensible values at the extremes? Does it respect the domain (a length cannot be negative)?</li>
<li><b>Use and interpret.</b> Answer the question in context, with units, and say how far to trust it.</li>
</ol>
<table><tr><th>If you see…</th><th>…try</th><th>Typical formula</th></tr>
<tr><td>constant change per unit</td><td>linear</td><td>y = mx + b</td></tr>
<tr><td>constant percent change per unit</td><td>exponential</td><td>y = a·bˣ</td></tr>
<tr><td>area-like or free-fall behavior</td><td>quadratic</td><td>y = ax² + bx + c</td></tr>
<tr><td>y changes as a power of x (scaling)</td><td>power</td><td>y = a·xⁿ</td></tr>
<tr><td>y gets large as x gets large, inverse</td><td>rational / inverse variation</td><td>y = k/x</td></tr>
<tr><td>repeating cycle</td><td>sinusoidal</td><td>y = a sin(b(x − c)) + d</td></tr>
<tr><td>growth that saturates</td><td>logistic</td><td>y = L/(1 + a·e⁻ᵏˣ)</td></tr></table>

<h2 id="deep-data">Reading the data</h2>
<p>When you have a table of values at equal steps, two quick tests tell you the family (Figure 9). Take the differences between consecutive outputs: if they are constant, the data are linear. Take the ratios: if they are constant, the data are exponential, and the common ratio is the growth factor per step. If the second differences are constant, the data are quadratic. For unevenly spaced data, compute slopes between points, or plot them on a graph and compare with the shapes in your library.</p>
{f9}
<p>With real data nothing is exactly constant, so <b>use a calculator regression</b> for each plausible family and compare. A better fit means a smaller sum of squared errors (or a larger R² for linear and a graph that goes through the cloud of points), but a better fit is not a better <i>model</i>: a degree-9 polynomial can pass through ten points exactly and predict nonsense in between. Prefer the simplest family that fits and makes sense. Also watch the difference between <b>interpolation</b> (estimating inside the range of your data, usually safe) and <b>extrapolation</b> (estimating beyond it, often not). A line fit to a child's height from ages 4 to 10 should not be used to predict adult height.</p>

<h2 id="deep-geometry">Models built from geometry</h2>
<p>When no data are given, you can often build a formula by writing the quantity you want in terms of one variable, using the geometry. Say a box is made from a 12-inch square sheet by cutting an x-by-x square from each corner and folding up the sides (Figure 10). The base is (12 − 2x) by (12 − 2x) and the height is x, so V(x) = x(12 − 2x)². The <b>domain comes from the situation</b>: x must be positive, and 2x must be less than 12, so 0 &lt; x &lt; 6. The graph rises, peaks and falls back to zero. Reading the peak from a graph gives a maximum volume of 128 cubic inches at x = 2. (A calculus course will find the exact maximum.) Always state the domain with the model: V(x) = x(12 − 2x)² is a perfectly good formula for x = 10, but it makes no sense for the box.</p>
{f10}
<h2 id="deep-variation">Variation and sinusoids</h2>
<p><b>Direct variation</b> means y = kx: double x, double y. <b>Inverse variation</b> means y = k/x: double x, halve y. <b>Joint variation</b> multiplies several variables: the volume of a cylinder varies jointly as the square of the radius and as the height, V = πr²h, with k = π. To find k, use one known data point, then use it to predict other values: if y varies inversely as x and y = 6 when x = 4, then k = 24 and y = 24/x, giving y = 3 at x = 8.</p>
<p>Anything that repeats on a cycle, such as tides, daily temperature or sound, is a candidate for y = a sin(b(x − c)) + d. The <b>midline</b> d is the average of the maximum and minimum; the <b>amplitude</b> a is half their difference; and the <b>period</b> P = 2π/b is the length of one cycle. Daily temperatures that range from 50 °F at 4 AM to 80 °F at 4 PM have midline 65, amplitude 15 and period 24 hours, so T(t) = 15 sin((π/12)(t − 10)) + 65 with t in hours after midnight (a sine crosses its midline going upward six hours before its peak; the peak is at 4 PM, so that crossing is at 10 AM).</p>

<h2 id="deep-examples5">More worked examples</h2>
<p><b>A.</b> A phone plan costs $20 per month plus $0.05 per text. Model the monthly cost and decide how many texts make it cost $35.</p>
<p>C(n) = 20 + 0.05n (linear: constant change per text). Solve 20 + 0.05n = 35: n = <b>300 texts</b>. Domain: n ≥ 0 and a whole number.</p>
<p><b>B.</b> A town of 8,000 grows 3% per year. Write its population after t years and estimate it after 10 years.</p>
<p>P(t) = 8000(1.03)ᵗ (constant percent change). P(10) = 8000(1.3439) ≈ <b>10,751</b>. For comparison, linear growth of 3% of 8,000 = 240 people per year would give 10,400. Exponential growth always overtakes it.</p>
<p><b>C.</b> A rectangular pen is built against a barn wall with 100 m of fence on the other three sides. Model the area as a function of the width x of the sides.</p>
<p>The length along the barn is 100 − 2x, so A(x) = x(100 − 2x) = −2x² + 100x, 0 &lt; x &lt; 50. This is a parabola with vertex at x = 100/(2·2) = 25, so the maximum area is A(25) = 25(50) = <b>1,250 m²</b>.</p>
<p><b>D.</b> Data: x = 1, 2, 3, 4 and y = 5, 10, 20, 40. Which model?</p>
<p>Differences: 5, 10, 20 (not constant). Ratios: 2, 2, 2 (constant). Exponential with growth factor 2: y = 2.5 · 2ˣ (check: 2.5·2 = 5 ✓, 2.5·16 = 40 ✓).</p>
'''

# ---------- unit page
U = '''
<h2 id="deep-unit">How to use this unit</h2>
<p>Unit 1 is where the course language is set. Each topic page below begins with a full explanation (with figures), then the original reference summary, worked examples, common mistakes and a flashcard. A good order is: read the explanation, try the worked examples before looking at the answers, then do the practice problems for the unit.</p>
<ol>
<li><b>The Twelve Basic Functions.</b> What a function is, the library of twelve graphs, and how to move them around with shifts, stretches and reflections.</li>
<li><b>Building Functions from Functions.</b> Sums, products, quotients and, most importantly, composition and decomposition.</li>
<li><b>Parametric Relations and Inverses.</b> Running a function backward, and describing a curve as a path.</li>
<li><b>Symmetry, Boundedness and Extrema.</b> The vocabulary calculus assumes without defining.</li>
<li><b>Modeling with Functions.</b> Choosing a family for a real situation, fitting it and checking it.</li>
</ol>
<p><b>What to be able to do when you finish.</b> Sketch all twelve parents from memory with their domain and range; transform any of them from its formula; evaluate, combine and compose functions given by formulas, tables or graphs, and state the domain of the result; decompose a composition into inner and outer parts; find an inverse algebraically and graphically; classify a function as even, odd or neither; read bounds and extrema from a graph; and build a function from a verbal description.</p>
<p>A word on why it matters for what follows: unit 2 on polynomials and rational functions uses the library and transformations constantly. Unit 3 on exponentials and logarithms builds on inverses (ln x is the inverse of eˣ), and units 4 to 9 on trigonometry rely on parametrization (the unit circle) and on restricted domains (inverse trig functions). Calculus then asks the same questions about <i>change</i>: composition becomes the chain rule, extrema become derivatives set to zero, and boundedness becomes limits.</p>
<div class="cm-meta"><button onclick="openPractice((secById('PC 1') || {}).g, 'PC 1')">Practice unit 1</button></div>
'''

pages = {k: v for k, v in T.items()}
pages['pc:01-functions-and-their-graphs'] = U
json.dump(pages, open('pc1.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print({k: len(v.split()) for k, v in pages.items()})
