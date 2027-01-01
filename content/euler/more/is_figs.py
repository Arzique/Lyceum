from ca_figs import *
from scipy import stats as S
FIG = {}
def pic(name, s, w, h, alt, cap): FIG[name] = fig(s, w, h, alt, cap)
def dot(x, y, c='#64748b', r=5, f=1): return '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s" fill-opacity="%g"/>' % (x, y, r, c, f)
def shade(p, f, a, b, c=B, n=80):
    pts = ['%.1f,%.1f' % (p.X(a), p.Y(0))] + ['%.1f,%.1f' % (p.X(a + (b - a) * i / n), p.Y(f(a + (b - a) * i / n))) for i in range(n + 1)] + ['%.1f,%.1f' % (p.X(b), p.Y(0))]
    p.s += '<polygon points="%s" fill="%s" fill-opacity=".28"/>' % (' '.join(pts), c); return p
def bell(w=530, h=180, lo=-4, hi=4, top=.44, xt=None, f=S.norm.pdf, lab='z'):
    return Plot(60, 12, w, h, (lo, hi), (0, top), True, xt if xt is not None else [-3, -2, -1, 0, 1, 2, 3], [], lab, '')
import random
# unit 1
s = ''; random.seed(4)
for k, (name, sub) in enumerate((('Simple random', 'any 8 of 40'), ('Stratified', '2 from each row'), ('Cluster', 'all of 1 row'), ('Systematic', 'every 5th'))):
    ox = 20 + k * 156
    srs = set(random.sample(range(40), 8)); st = {r * 8 + c for r in range(5) for c in random.sample(range(8), 2)}
    pick = [srs, st, {16 + c for c in range(8)}, set(range(2, 40, 5))][k]
    for i in range(40): s += dot(ox + 10 + (i % 8) * 16, 42 + (i // 8) * 20, O if i in pick else '#64748b', 5.5 if i in pick else 4.5, 1 if i in pick else .45)
    s += tx(ox + 66, 18, name) + tx(ox + 66, 152, sub, 'sm')
pic('samples', s, 640, 162, 'Four grids of dots showing which are picked by each sampling method', '<b>Figure 1.</b> The same 40 people, five groups of 8 in rows, sampled four ways. Orange means picked.')
# unit 2
s = ''
for k, (name, hs) in enumerate((('symmetric', [1, 3, 6, 8, 6, 3, 1]), ('skewed right', [5, 8, 6, 4, 2, 1, 1]), ('skewed left', [1, 1, 2, 4, 6, 8, 5]), ('bimodal', [2, 6, 4, 1, 4, 7, 3]))):
    for i, h in enumerate(hs): s += block(24 + k * 156 + i * 18, 110 - h * 11, 18, h * 11, B)
    s += tx(24 + k * 156 + 63, 130, name, 'sm')
pic('shapes', s, 640, 142, 'Four histograms: symmetric, skewed right, skewed left, bimodal', '<b>Figure 1.</b> Common shapes. Skew is named for the side with the long tail.')
p = bell(h=190); shade(p, S.norm.pdf, -3, 3, B); shade(p, S.norm.pdf, -2, 2, B); shade(p, S.norm.pdf, -1, 1, B); p.curve(S.norm.pdf, -4, 4)
p.txt(p.X(0), p.Y(.16), '68%').txt(p.X(1.5), p.Y(.04), '13.5%', 'sm').txt(p.X(-1.5), p.Y(.04), '13.5%', 'sm').txt(p.X(2.75), p.Y(.05), '2.35%', 'sm').txt(p.X(-2.75), p.Y(.05), '2.35%', 'sm')
pic('empirical', p.s, 640, 222, 'Bell curve cut at one, two and three standard deviations', '<b>Figure 1.</b> The 68–95–99.7 rule. The axis counts standard deviations from the mean.')
X = lambda v: 60 + v * 12
s = ln(X(0), 100, X(44), 100, 'ax') + ''.join(ln(X(v), 96, X(v), 104, 'ax') + tx(X(v), 120, str(v), 'sm') for v in range(0, 45, 5))
s += block(X(8), 40, X(15) - X(8), 36, B) + ln(X(12), 40, X(12), 76, 'c2') + ln(X(5), 58, X(8), 58, 'c1') + ln(X(15), 58, X(15), 58, 'c1') + ln(X(15), 58, X(15), 58, 'c1') + dot(X(40), 58, R_)
s += tx(X(5), 84, 'min 5', 'sm') + tx(X(8), 30, 'Q₁ 8', 'sm') + tx(X(12), 30, 'median 12', 'sm') + tx(X(15) + 12, 30, 'Q₃ 15', 'sm', 'start') + tx(X(40), 44, 'outlier 40', 'sm')
pic('box', s, 640, 130, 'Boxplot of 5, 8, 9, 12, 14, 15, 40 with 40 marked as an outlier', '<b>Figure 1.</b> Boxplot of 5, 8, 9, 12, 14, 15, 40. The fence is at 25.5, so 40 is drawn by itself, and the right whisker ends at 15, the edge of the box.')
# unit 3
s = ''; random.seed(7)
for k, r in enumerate((0.95, 0.6, 0, -0.85)):
    ox = 20 + k * 156; s += rect(ox, 24, 132, 120)
    for _ in range(32):
        a = random.gauss(0, 1); b = r * a + math.sqrt(1 - r * r) * random.gauss(0, 1)
        a, b = max(-2.5, min(2.5, a)), max(-2.5, min(2.5, b)); s += dot(ox + 66 + a * 24, 84 - b * 22, B, 3)
    s += tx(ox + 66, 162, 'r ≈ %g' % r, 'sm')
pic('corr', s, 640, 172, 'Four scatterplots with correlations 0.95, 0.6, 0 and negative 0.85', '<b>Figure 1.</b> What different values of r look like.')
p = Plot(60, 15, 530, 210, (0, 9), (40, 100), True, [0, 2, 4, 6, 8], [40, 60, 80, 100], 'hours', 'score')
pts = [(1, 60), (2, 57), (3, 68), (4, 66), (5, 78), (6, 84), (7, 80), (8, 89)]
for a, b in pts: p.line(a, b, a, 52 + 4.5 * a, 'gh')
p.curve(lambda x: 52 + 4.5 * x, 0, 9)
for a, b in pts: p.pt(a, b, 'dt')
p.txt(p.X(6) - 8, p.Y(84) - 8, 'residual +5', 'sm', 'end')
pic('residual', p.s, 640, 255, 'Scatterplot of score against hours with a line and dashed residuals', '<b>Figure 1.</b> The line ŷ = 52 + 4.5x. The dashed segments are the misses. Least squares makes the sum of their squares as small as possible.')
s = ''; random.seed(3)
for k, (name, f) in enumerate((('good: no pattern', lambda u: random.gauss(0, .4)), ('bad: a curve', lambda u: 1.6 * u * u - .55 + random.gauss(0, .12)), ('bad: a fan', lambda u: random.gauss(0, .12 + .55 * (u + 1) / 2)))):
    ox = 24 + k * 206; s += rect(ox, 16, 180, 100) + ln(ox, 66, ox + 180, 66, 'ax')
    for i in range(34): u = -1 + 2 * i / 33; s += dot(ox + 90 + u * 82, 66 - max(-1.05, min(1.05, f(u))) * 42, B, 3)
    s += tx(ox + 90, 134, name, 'sm')
pic('resplot', s, 640, 144, 'Three residual plots: no pattern, a curve, a fan', '<b>Figure 1.</b> Residual plots. Only the first says that a line is the right model.')
# unit 4
s = '<circle cx="270" cy="90" r="70" fill="%s" fill-opacity=".2" stroke="%s"/><circle cx="370" cy="90" r="70" fill="%s" fill-opacity=".2" stroke="%s"/>' % (B, B, O, O) + rect(120, 8, 400, 164)
s += tx(238, 95, '0.15') + tx(320, 95, '0.15') + tx(402, 95, '0.25') + tx(490, 160, '0.45') + tx(238, 50, 'rain', 'sm') + tx(402, 50, 'wind', 'sm')
pic('venn', s, 640, 180, 'Venn diagram of rain 0.3 and wind 0.4 with overlap 0.15', '<b>Figure 1.</b> P(rain) = 0.30 and P(wind) = 0.40 overlap in 0.15. The circles together cover 0.55, and 0.45 is outside.')
s = ln(90, 100, 230, 50) + ln(90, 100, 230, 150) + ''.join(ln(262, y, 410, y + d) for y in (50, 150) for d in (-26, 26)) + dot(90, 100, B)
s += tx(246, 55, 'A') + tx(246, 155, 'B') + tx(150, 62, '0.70', 'sm') + tx(150, 146, '0.30', 'sm') + tx(336, 28, '0.02', 'sm') + tx(336, 84, '0.98', 'sm') + tx(336, 128, '0.05', 'sm') + tx(336, 184, '0.95', 'sm')
s += tx(420, 28, 'bad: 0.014', 'tx', 'start') + tx(420, 80, 'good: 0.686', 'tx', 'start') + tx(420, 128, 'bad: 0.015', 'tx', 'start') + tx(420, 180, 'good: 0.285', 'tx', 'start')
pic('tree', s, 640, 196, 'Tree diagram for two machines and bad parts', '<b>Figure 1.</b> Multiply along each path. The four results add to 1, and the two "bad" paths add to 0.029.')
# unit 5
def bars(f, ks, top, lab, hi=None):
    p = Plot(60, 12, 530, 170, (min(ks) - .7, max(ks) + .7), (0, top), True, list(ks), [], lab, '')
    for k in ks:
        v = float(f(k)); c = O if hi and k in hi else B
        p.s += block(p.X(k - .42), p.Y(v), p.X(k + .42) - p.X(k - .42), p.Y(0) - p.Y(v), c)
        if v > .004: p.txt(p.X(k), p.Y(v) - 5, ('%.3f' % v).lstrip('0'), 'sm')
    return p
pic('binom', bars(lambda k: S.binom.pmf(k, 5, .3), range(6), .44, 'successes', [2]).s, 640, 212, 'Binomial distribution for 5 tries with chance 0.3', '<b>Figure 1.</b> The binomial distribution with n = 5 and p = 0.3. The chance of exactly 2 successes is marked.')
pic('poisson', bars(lambda k: S.poisson.pmf(k, 3), range(11), .28, 'calls in an hour').s, 640, 212, 'Poisson distribution with mean 3', '<b>Figure 1.</b> Poisson with λ = 3. The tail on the right has no end, but the chances become tiny.')
# unit 6
p = bell(h=190, lo=-6, hi=8, top=.85, xt=[-6, -4, -2, 0, 2, 4, 6, 8], lab='x')
p.curve(S.norm(0, 1).pdf, -6, 8, 300); p.curve(S.norm(0, 2).pdf, -6, 8, 300, 'c2'); p.curve(S.norm(4, .5).pdf, -6, 8, 400, 'c3')
p.txt(p.X(-.9), p.Y(.38), 'N(0, 1)', 'sm', 'end').txt(p.X(-3), p.Y(.12), 'N(0, 2)', 'sm', 'end').txt(p.X(4.8), p.Y(.6), 'N(4, 0.5)', 'sm', 'start')
pic('bells', p.s, 640, 232, 'Three normal curves with different means and standard deviations', '<b>Figure 1.</b> The mean slides the curve. The standard deviation sets its width. The area is always 1.')
f = S.norm(40, 6).pdf; p = bell(h=180, lo=18, hi=62, top=.075, xt=[22, 28, 34, 40, 46, 52, 58], lab='hours'); shade(p, f, 35, 50); p.curve(f, 18, 62, 200)
p.line(35, 0, 35, float(f(35)), 'gh').line(50, 0, 50, float(f(50)), 'gh'); p.txt(p.X(41.5), p.Y(.025), '%.1f%%' % (100 * (S.norm.cdf(10 / 6) - S.norm.cdf(-5 / 6)))).txt(p.X(35), p.Y(f(35)) - 8, '35', 'sm', 'end').txt(p.X(50) + 4, p.Y(f(50)) - 6, '50', 'sm', 'start')
pic('between', p.s, 640, 222, 'Normal curve with the area from 35 to 50 shaded', '<b>Figure 1.</b> The chance that a battery lasts between 35 and 50 hours is the shaded area.')
# unit 7
s = ''
for k, n in enumerate((1, 2, 5, 30)):
    g = S.gamma(n, scale=1 / n).pdf; hi = 4 if n < 30 else 4; top = [1.05, .85, 1, 2.4][k]
    p = Plot(20 + k * 156, 24, 132, 110, (0, 4), (0, top), False); shade(p, g, 1e-6, 4, B, 120); p.curve(g, 1e-6, 4, 160)
    s += p.s + tx(20 + k * 156 + 66, 16, 'one value' if n == 1 else 'mean of %d' % n, 'sm') + ln(p.X(1), 134, p.X(1), 139, 'ax') + tx(p.X(1), 150, 'μ', 'sm')
pic('clt', s, 640, 158, 'Skewed population, then the distribution of means of 2, 5 and 30', '<b>Figure 1.</b> A very skewed population, and the distribution of averages from it. As n grows the averages gather around μ and the shape becomes a bell.')
# unit 8
random.seed(11); s = ln(320, 8, 320, 186, 'gh'); miss = 0
for i in range(20):
    c = random.gauss(0, 1); c = [2.3, c][i != 12] if abs(c) < 1.9 or i == 12 else c * .6
    bad = abs(c) > 1.96; x = 320 + c * 42; col = R_ if bad else B
    s += '<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="2"/>' % (x - 82, 14 + i * 8.6, x + 82, 14 + i * 8.6, col) + dot(x, 14 + i * 8.6, col, 3)
s += tx(320, 202, 'true value', 'sm') + tx(520, 14 + 12 * 8.6 + 4, 'missed', 'sm', 'start')
pic('ci', s, 640, 210, 'Twenty confidence intervals, one of which misses the true value', '<b>Figure 1.</b> Intervals from 20 samples. At 95% confidence, about 1 in 20 misses the true value. You only ever see one of them.')
p = bell(h=180, top=.44, lab='t'); p.curve(S.norm.pdf, -4, 4); p.curve(S.t(3).pdf, -4, 4, cls='c2'); p.txt(p.X(.85), p.Y(.36), 'normal', 'sm', 'start').txt(p.X(2.35), p.Y(.09), 't with df = 3', 'sm', 'start')
pic('tcurve', p.s, 640, 222, 'A t curve with heavier tails than the normal', '<b>Figure 1.</b> The t curve is lower in the middle and has more area in its tails than the normal, so t* is larger than z*.')
p = Plot(60, 12, 530, 190, (0, 3000), (0, 10), True, [0, 500, 1000, 1500, 2000, 2500, 3000], [0, 2, 4, 6, 8, 10], 'n', '%'); p.curve(lambda n: 98 / math.sqrt(n) if n > 96 else None, 97, 3000, 300)
for n in (400, 1600): p.pt(n, 98 / math.sqrt(n), 'dt2'); p.txt(p.X(n) + 8, p.Y(98 / math.sqrt(n)) - 7, 'n = %d: ±%.1f%%' % (n, 98 / math.sqrt(n)), 'sm', 'start')
pic('size', p.s, 640, 232, 'Margin of error falling as the sample size grows', '<b>Figure 1.</b> Margin of error at 95% confidence with p = 0.5. The gain is large at first and then gets slow and expensive.')
# unit 9
p = bell(h=170, lab='z'); shade(p, S.norm.pdf, 1.92, 4, R_); p.curve(S.norm.pdf, -4, 4); p.line(1.92, 0, 1.92, .2, 'gh'); p.txt(p.X(1.92), p.Y(.2) - 6, 'your result, z = 1.92', 'sm').txt(p.X(2.45), p.Y(.06), 'P = 0.027', 'sm', 'start').txt(p.X(0), p.Y(.12), 'what H₀ says should happen', 'sm')
pic('pval', p.s, 640, 212, 'Normal curve with the right tail beyond 1.92 shaded', '<b>Figure 1.</b> The P-value is the area at and beyond your result, on the curve that H₀ predicts.')
p = bell(h=180, lo=-4, hi=7, xt=[-3, -2, -1, 0, 1, 2, 3, 4, 5, 6], lab=''); g = S.norm(3, 1).pdf
shade(p, S.norm.pdf, 1.645, 4, R_); shade(p, g, -1, 1.645, O); p.curve(S.norm.pdf, -4, 7, 200); p.curve(g, -4, 7, 200, 'c2'); p.line(1.645, 0, 1.645, .43, 'gh')
p.txt(p.X(-.9), p.Y(.38), 'H₀ true', 'sm', 'end').txt(p.X(3.9), p.Y(.38), 'real effect', 'sm', 'start').txt(p.X(1.645) + 6, p.Y(.415), 'reject to the right', 'sm', 'start').txt(p.X(2.02), p.Y(.012), 'α', 'sm').txt(p.X(1.15), p.Y(.03), 'β', 'sm')
pic('errors', p.s, 640, 222, 'Two overlapping normal curves with the areas alpha and beta', '<b>Figure 1.</b> α is the false alarm area under the left curve, and β is the missed area under the right one. Moving the line trades one for the other. More data makes both curves narrower.')
# unit 10
bx = lambda x, y, w, t, c='#64748b': '<rect x="%d" y="%d" width="%d" height="30" rx="6" fill="%s" fill-opacity=".15" stroke="%s"/>' % (x, y, w, c, c) + tx(x + w / 2, y + 19, t, 'sm')
s = bx(250, 6, 140, 'What is measured?') + bx(80, 62, 150, 'yes or no: proportion') + bx(400, 62, 150, 'a number: mean') + ln(300, 36, 170, 62, 'ax') + ln(340, 36, 460, 62, 'ax')
s += bx(20, 126, 120, 'one group: z', B) + bx(160, 126, 130, 'two groups: z', B) + bx(310, 126, 92, 'one: t', O) + bx(412, 126, 92, 'pairs: t', O) + bx(514, 126, 112, 'two groups: t', O)
s += ln(130, 92, 82, 126, 'ax') + ln(180, 92, 222, 126, 'ax') + ln(440, 92, 358, 126, 'ax') + ln(472, 92, 460, 126, 'ax') + ln(510, 92, 566, 126, 'ax')
s += tx(80, 174, 'p̂ against p₀', 'sm') + tx(225, 174, 'p̂₁ − p̂₂, pooled', 'sm') + tx(356, 174, 'x̄, df = n − 1', 'sm') + tx(458, 174, 'differences', 'sm') + tx(570, 174, 'smaller n − 1', 'sm')
pic('which', s, 640, 184, 'Chart for choosing between z and t tests', '<b>Figure 1.</b> Choosing a test. Proportions use z, and means use t because σ is unknown.')
# unit 11
f = S.chi2(5).pdf; p = Plot(60, 12, 530, 170, (0, 20), (0, .17), True, [0, 4, 8, 12, 16, 20], [], 'χ²', ''); shade(p, f, 13.4, 20, R_); p.curve(f, 0, 20, 200); p.line(13.4, 0, 13.4, .06, 'gh'); p.txt(p.X(13.4), p.Y(.06) - 6, 'χ² = 13.4, P = 0.020', 'sm')
pic('chi', p.s, 640, 212, 'Chi-square curve with 5 degrees of freedom and the tail beyond 13.4 shaded', '<b>Figure 1.</b> The chi-square curve with df = 5. Only the right tail counts.')
s = ''; random.seed(5)
for k, (sdv, name) in enumerate(((.35, 'large F: groups clearly apart'), (1.25, 'small F: same means, more scatter'))):
    ox = 30 + k * 310; s += rect(ox, 10, 270, 130)
    for g, m in enumerate((-.9, 0, .9)):
        for _ in range(12): s += dot(ox + 60 + g * 75 + random.uniform(-14, 14), 75 - max(-2.4, min(2.4, m + random.gauss(0, sdv))) * 24, [B, O, G][g], 3, .8)
        s += ln(ox + 40 + g * 75, 75 - m * 24, ox + 80 + g * 75, 75 - m * 24, 'ax')
    s += tx(ox + 135, 158, name, 'sm')
pic('anova', s, 640, 168, 'Two sets of three groups with the same means but different scatter', '<b>Figure 1.</b> The group means (bars) are the same in both pictures. On the left the scatter inside the groups is small, so the difference is clear. On the right it could be luck.')
