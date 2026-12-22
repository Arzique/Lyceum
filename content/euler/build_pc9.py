# builds pc9.json: long-form "in depth" sections for Euler, Pre-Calculus unit 9 (Trigonometric Equations). Run from this folder.
import json, math
from pc_helpers import *

T = {}
pi = math.pi
D = math.radians


def L(x1, y1, x2, y2, cls='c1'):
    return '<line class="%s" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (cls, x1, y1, x2, y2)


def tx(x, y, s, cls='tx', a='middle'):
    return '<text class="%s" x="%.1f" y="%.1f" text-anchor="%s">%s</text>' % (cls, x, y, a, s)


def dot(x, y, cls='dt', r=4):
    return '<circle class="%s" cx="%.1f" cy="%.1f" r="%d"/>' % (cls, x, y, r)


def piplot(ox, oy, w, h, xr, yr, xticks, yticks):
    p = Plot(ox, oy, w, h, xr, yr, True, None, None)
    for v, lab in xticks:
        p.s += '<line class="gr" x1="%.1f" y1="%d" x2="%.1f" y2="%d"/>' % (p.X(v), oy, p.X(v), oy + h)
        p.s += '<text class="sm" x="%.1f" y="%d" text-anchor="middle">%s</text>' % (p.X(v), oy + h + 13, lab)
    for v, lab in yticks:
        p.s += '<line class="gr" x1="%d" y1="%.1f" x2="%d" y2="%.1f"/>' % (ox, p.Y(v), ox + w, p.Y(v))
        p.s += '<text class="sm" x="%d" y="%.1f" text-anchor="end">%s</text>' % (ox - 4, p.Y(v) + 3.5, lab)
    return p


def ucircle(cx, cy, R):
    s = '<circle class="c1" cx="%d" cy="%d" r="%d" fill="none"/>' % (cx, cy, R)
    s += L(cx - R - 18, cy, cx + R + 18, cy, 'ax') + L(cx, cy - R - 18, cx, cy + R + 18, 'ax')
    return s


def ray(cx, cy, R, a, cls='c2'):
    P = (cx + R * math.cos(a), cy - R * math.sin(a))
    return L(cx, cy, P[0], P[1], cls) + dot(*P), P


PI4 = [(0, '0'), (pi / 2, 'π/2'), (pi, 'π'), (3 * pi / 2, '3π/2'), (2 * pi, '2π')]

# ============ Topic 1: solving trig equations ============
# Fig 1: graph of sin x and y = 1/2 on [0, 4pi]
s = ''
xt = [(0, '0'), (pi, 'π'), (2 * pi, '2π'), (3 * pi, '3π'), (4 * pi, '4π')]
p = piplot(50, 40, 580, 150, (0, 4 * pi), (-1.3, 1.3), xt, [(-1, '−1'), (0, '0'), (0.5, '½'), (1, '1')])
p.curve(math.sin, 0, 4 * pi, 400, 'c1')
p.line(0, 0.5, 4 * pi, 0.5, 'c3')
for k in range(2):
    for a, lab in ((pi / 6, 'π/6'), (5 * pi / 6, '5π/6')):
        x = a + 2 * pi * k
        p.pt(x, 0.5)
        p.txt(p.X(x) + (-10 if a < 1 else 10), p.Y(0.5) - 12, lab if k == 0 else ('13π/6' if a < 1 else '17π/6'), 'sm', 'middle')
s += p.s + tx(340, 26, 'sin x = ½: two solutions in every period of 2π', 'ti')
s += tx(p.X(pi / 6) + (p.X(2 * pi + pi / 6) - p.X(pi / 6)) / 2, 224, 'add 2π to each to get the next pair', 'sm')
f1 = fig(s, 660, 236, 'The graph of sine x from 0 to 4 pi crossed by the horizontal line y equals one half; it meets the curve at pi over 6, 5 pi over 6, 13 pi over 6 and 17 pi over 6',
         '<b>Figure 1.</b> Every solution of sin x = ½ is where the sine curve meets the line y = ½. In one period there are exactly two; the rest are copies shifted by whole periods. That is why a general solution is "the solutions in one period, plus 2kπ".')
# Fig 2: unit circle, y = 1/2 line meets circle twice
s = ''
cx, cy, R = 170, 150, 100
s += ucircle(cx, cy, R)
s += L(cx - R - 18, cy - R / 2, cx + R + 18, cy - R / 2, 'c3') + tx(cx + R + 22, cy - R / 2 + 4, 'y = ½', 'sm', 'start')
r1, P1 = ray(cx, cy, R, pi / 6)
r2, P2 = ray(cx, cy, R, 5 * pi / 6)
s += r1 + r2 + tx(P1[0] + 6, P1[1] - 8, 'π/6', 'sm', 'start') + tx(P2[0] - 6, P2[1] - 8, '5π/6', 'sm', 'end')
s += tx(cx + 40, cy + 16, 'QI', 'sm') + tx(cx - 40, cy + 16, 'QII', 'sm')
s += tx(330, 60, 'Sine is the y-coordinate, so', 'tx', 'start') + tx(330, 80, 'sin θ = ½ where the line y = ½', 'tx', 'start') + tx(330, 100, 'cuts the circle: twice.', 'tx', 'start')
s += tx(330, 136, 'reference angle π/6', 'sm', 'start') + tx(330, 154, 'QI: θ = π/6', 'sm', 'start') + tx(330, 172, 'QII: θ = π − π/6 = 5π/6', 'sm', 'start')
s += tx(330, 208, 'cos θ = c: a vertical line x = c', 'sm', 'start') + tx(330, 226, 'tan θ = c: the line through the', 'sm', 'start') + tx(330, 244, 'origin with slope c', 'sm', 'start')
f2 = fig(s, 660, 280, 'A unit circle cut by the horizontal line y equals one half at the angles pi over 6 and 5 pi over 6',
         '<b>Figure 2.</b> On the unit circle the two solutions of sin θ = ½ are mirror images across the y-axis. The same picture works for cosine (a vertical line, mirror images across the x-axis) and tangent (a line through the origin, solutions π apart).')
T['pc:solving-trigonometric-equations'] = f'''
<h2 id="deep-solve">What it means to solve a trigonometric equation</h2>
<p>A trigonometric equation such as 2 sin x − 1 = 0 asks for every angle x that makes it true. Unlike an identity, it is true only for some values, and unlike a polynomial equation it usually has <b>infinitely many</b> solutions, because the functions repeat. So every problem comes with one of two requests: list the solutions in a given interval (most often [0, 2π) or 0° ≤ θ &lt; 360°), or give the <b>general solution</b>, a formula for all of them.</p>
{f1}
<h2 id="deep-solve-method">The method, step by step</h2>
<ol>
<li><b>Isolate</b> the trig function: get sin x, cos x or tan x alone on one side, equal to a number c. Use ordinary algebra; treat sin x as a single unknown.</li>
<li><b>Check that c is possible.</b> sin x and cos x lie between −1 and 1, so sin x = 1.4 has no solution. tan x can be any number.</li>
<li><b>Find the reference angle</b> from |c|: an exact value from the special angles, or an inverse function (next two topics).</li>
<li><b>Place it in the right quadrants.</b> The sign of c decides them (Figure 2): sine is positive in QI and QII, cosine in QI and QIV, tangent in QI and QIII.</li>
<li><b>Write the answer</b> in the requested form. In [0, 2π): list the angles. General solution: add 2kπ for sine and cosine, kπ for tangent, where k is any integer.</li>
</ol>
{f2}
<h2 id="deep-solve-multiple">Multiple angles: x is not the variable you solved for</h2>
<p>For sin 3x = c or cos(x/2) = c, solve for the inner angle u = 3x first, over the <b>stretched</b> interval. If x runs over [0, 2π), then 3x runs over [0, 6π), which holds three periods, so you collect three times as many values of u before dividing by 3. For x/2 the interval shrinks to [0, π) and you may get fewer solutions than usual. Forgetting to stretch the interval is the most common way to lose answers.</p>
<h2 id="deep-solve-ex">Worked examples</h2>
<p><b>A.</b> 2 sin x − 1 = 0 on [0, 2π). sin x = ½; reference angle π/6; sine positive in QI and QII: <b>x = π/6, 5π/6</b>. General solution: x = π/6 + 2kπ or x = 5π/6 + 2kπ.</p>
<p><b>B.</b> √2 cos x + 1 = 0 on [0, 2π). cos x = −√2/2; reference angle π/4; cosine negative in QII and QIII: <b>x = 3π/4, 5π/4</b>.</p>
<p><b>C.</b> tan x = −√3, general solution. Reference angle π/3; tangent negative in QII: x = 2π/3, and tangent repeats every π: <b>x = 2π/3 + kπ</b>. In [0, 2π) that is 2π/3 and 5π/3.</p>
<p><b>D.</b> 4 sin²x − 3 = 0 on [0, 2π). sin²x = ¾, so sin x = ±√3/2. Both signs count, so all four quadrants: <b>x = π/3, 2π/3, 4π/3, 5π/3</b> (general: x = π/3 + kπ or 2π/3 + kπ).</p>
<p><b>E.</b> 2 cos 3x = 1 on [0, 2π). cos 3x = ½ with 3x in [0, 6π): 3x = π/3, 5π/3, 7π/3, 11π/3, 13π/3, 17π/3. Divide by 3: <b>x = π/9, 5π/9, 7π/9, 11π/9, 13π/9, 17π/9</b>. Six solutions, two per period of cos 3x.</p>
<p><b>F.</b> sec x = 2 on [0, 2π). Rewrite as cos x = ½: <b>x = π/3, 5π/3</b>.</p>
<p><b>G.</b> tan(x/2) = 1 on [0, 2π). x/2 lies in [0, π), where tan u = 1 only at u = π/4. So <b>x = π/2</b>, a single solution.</p>
<p><b>H.</b> sin x = −2. No solution: sine never goes below −1.</p>
<h2 id="deep-solve-check">Checking your answers</h2>
<p>Substitute each answer back, or graph both sides and count crossings in the interval (Figure 1). The count is a quick test: sin x = c or cos x = c with |c| &lt; 1 gives exactly two solutions per period, tan x = c exactly one per period π.</p>
'''

# ============ Topic 2: equations requiring identities ============
s = ''
p = piplot(50, 40, 580, 160, (0, 2 * pi), (-2.2, 2.2), PI4, [(-2, '−2'), (-1, '−1'), (0, '0'), (1, '1'), (2, '2')])
p.curve(lambda x: math.sin(2 * x), 0, 2 * pi, 300, 'c1')
p.curve(math.cos, 0, 2 * pi, 300, 'c2')
for x, lab, dy in ((pi / 6, 'π/6', -12), (pi / 2, 'π/2', -12), (5 * pi / 6, '5π/6', 18), (3 * pi / 2, '3π/2', -12)):
    y = math.cos(x)
    p.pt(x, y)
    p.txt(p.X(x) + 4, p.Y(y) + dy, lab, 'sm', 'start')
s += p.s + tx(340, 26, 'sin 2x (teal) and cos x (amber) meet four times', 'ti')
f3 = fig(s, 660, 230, 'Graphs of sine 2x and cosine x from 0 to 2 pi, crossing at pi over 6, pi over 2, 5 pi over 6 and 3 pi over 2',
         '<b>Figure 3.</b> sin 2x = cos x has four solutions in [0, 2π). The double-angle identity turns it into cos x (2 sin x − 1) = 0: cos x = 0 gives π/2 and 3π/2, sin x = ½ gives π/6 and 5π/6.')
s = ''
p = piplot(50, 40, 580, 160, (0, 2 * pi), (-2.0, 1.6), PI4, [(-1, '−1'), (0, '0'), (1, '1')])
p.curve(lambda x: math.sin(x) + math.cos(x), 0, 2 * pi, 300, 'c1')
p.line(0, 1, 2 * pi, 1, 'c3')
p.line(0, -1, 2 * pi, -1, 'gh')
for x in (0, pi / 2):
    p.pt(x, 1)
for x in (pi, 3 * pi / 2):
    p.pt(x, -1, 'dt2')
p.txt(p.X(pi) - 8, p.Y(-1.75), 'π: extraneous', 'sm', 'end')
p.txt(p.X(3 * pi / 2) + 8, p.Y(-1.75), '3π/2: extraneous', 'sm', 'start')
p.txt(p.X(pi / 2) + 6, p.Y(1) - 8, 'π/2', 'sm', 'start')
p.txt(p.X(0) + 6, p.Y(1) - 8, '0', 'sm', 'start')
s += p.s + tx(340, 26, 'sin x + cos x = 1 after squaring', 'ti')
f4 = fig(s, 660, 230, 'The graph of sine x plus cosine x with the line y equals 1, which it meets at 0 and pi over 2, and the dashed line y equals minus 1, which it meets at pi and 3 pi over 2',
         '<b>Figure 4.</b> Squaring sin x + cos x = 1 gives an equation that is also true where sin x + cos x = −1 (dashed line). Those two extra points, π and 3π/2, are extraneous. Only 0 and π/2 solve the original.')
T['pc:equations-requiring-identities'] = f'''
<h2 id="deep-ident">When the basic method is not enough</h2>
<p>The method of the first topic needs a single trig function of a single angle. Many equations mix them: sin 2x next to cos x, cos²x next to sin x, sec²x next to tan x. The job is to use an identity from Unit 8 so that <b>one function of one angle</b> remains, or so that the equation factors into pieces that each have that form. Then you finish with the basic method.</p>
<h2 id="deep-ident-tools">Which identity to reach for</h2>
<ul>
<li><b>Squared and linear terms of different functions</b> (cos²x and sin x): use sin²x + cos²x = 1 to rewrite the square, then solve a quadratic in one function.</li>
<li><b>Different angles</b> (2x and x): expand with a double-angle identity. For cos 2x choose the form that matches the other function: 1 − 2 sin²x next to sin x, 2 cos²x − 1 next to cos x.</li>
<li><b>sec²x with tan x, or csc²x with cot x</b>: use 1 + tan²x = sec²x or 1 + cot²x = csc²x.</li>
<li><b>A sum like sin 3x + sin x</b>: sum-to-product turns it into a product, and a product is zero when a factor is.</li>
<li><b>a sin x + b cos x = c</b>: write the left side as one sine, R sin(x + φ), with R = √(a² + b²).</li>
</ul>
<h2 id="deep-ident-traps">Two traps</h2>
<p><b>Never divide by a trig function.</b> In sin x cos x = sin x, dividing by sin x throws away every solution with sin x = 0. Instead move everything to one side and factor: sin x (cos x − 1) = 0, so sin x = 0 (x = 0, π) or cos x = 1 (x = 0). Solutions on [0, 2π): <b>0, π</b>.</p>
<p><b>Squaring can add solutions.</b> Squaring both sides is sometimes the only quick way to reach one function, but the squared equation also holds where the original sides were opposites. Check every answer in the original equation (Figure 4).</p>
{f3}
<h2 id="deep-ident-ex">Worked examples</h2>
<p><b>A.</b> 2 sin²x − sin x − 1 = 0 on [0, 2π). A quadratic in sin x: (2 sin x + 1)(sin x − 1) = 0. sin x = −½ gives 7π/6, 11π/6; sin x = 1 gives π/2. <b>x = π/2, 7π/6, 11π/6</b>.</p>
<p><b>B.</b> 2 cos²x + 3 sin x − 3 = 0. Replace cos²x by 1 − sin²x: 2 − 2 sin²x + 3 sin x − 3 = 0, so 2 sin²x − 3 sin x + 1 = 0 and (2 sin x − 1)(sin x − 1) = 0. <b>x = π/6, π/2, 5π/6</b>.</p>
<p><b>C.</b> sin 2x = cos x. Expand: 2 sin x cos x − cos x = 0, so cos x (2 sin x − 1) = 0. <b>x = π/6, π/2, 5π/6, 3π/2</b> (Figure 3).</p>
<p><b>D.</b> cos 2x = sin x. Use cos 2x = 1 − 2 sin²x: 2 sin²x + sin x − 1 = 0, (2 sin x − 1)(sin x + 1) = 0. <b>x = π/6, 5π/6, 3π/2</b>.</p>
<p><b>E.</b> sec²x − 2 tan x = 0. Replace sec²x by 1 + tan²x: tan²x − 2 tan x + 1 = 0, (tan x − 1)² = 0, tan x = 1. <b>x = π/4, 5π/4</b>.</p>
<p><b>F.</b> cos 3x + cos x = 0. Sum-to-product: 2 cos 2x cos x = 0. cos x = 0 gives π/2, 3π/2; cos 2x = 0 with 2x in [0, 4π) gives 2x = π/2, 3π/2, 5π/2, 7π/2. <b>x = π/4, π/2, 3π/4, 5π/4, 3π/2, 7π/4</b>.</p>
<p><b>G.</b> sin x + cos x = 1. Squaring: 1 + 2 sin x cos x = 1, so sin 2x = 0 and x = 0, π/2, π, 3π/2. Checking: π gives −1 and 3π/2 gives −1, not 1. <b>x = 0, π/2</b>. Without squaring: sin x + cos x = √2 sin(x + π/4) = 1, so sin(x + π/4) = √2/2 and x + π/4 = π/4 or 3π/4, which gives the same two answers with nothing to discard.</p>
{f4}
'''

# ============ Topic 3: inverse functions ============
s = ''
p = piplot(50, 40, 580, 150, (-pi / 2, 2 * pi), (-1.3, 1.3), [(-pi / 2, '−π/2'), (0, '0'), (pi / 2, 'π/2'), (pi, 'π'), (3 * pi / 2, '3π/2'), (2 * pi, '2π')], [(-1, '−1'), (0, '0'), (0.4, '0.4'), (1, '1')])
p.s += '<rect x="%.1f" y="40" width="%.1f" height="150" fill="rgba(56,189,248,.10)"/>' % (p.X(-pi / 2), p.X(pi / 2) - p.X(-pi / 2))
p.curve(math.sin, -pi / 2, 2 * pi, 300, 'c1')
p.line(-pi / 2, 0.4, 2 * pi, 0.4, 'c3')
a = math.asin(0.4)
p.pt(a, 0.4)
p.pt(pi - a, 0.4)
p.txt(p.X(a) - 8, p.Y(0.4) - 10, 'sin⁻¹ 0.4 ≈ 0.4115', 'sm', 'end')
p.txt(p.X(pi - a) + 6, p.Y(0.4) - 10, 'π − 0.4115 ≈ 2.7301', 'sm', 'start')
s += p.s + tx(340, 26, 'sin x = 0.4: the inverse finds only one of them', 'ti')
s += tx(p.X(0), 222, 'shaded: the range of sin⁻¹, [−π/2, π/2]', 'sm')
f5 = fig(s, 660, 234, 'The sine curve with the line y equals 0.4; the band from minus pi over 2 to pi over 2 is shaded, and inside it sits the one crossing that inverse sine reports, 0.4115, while the second crossing at 2.7301 lies outside',
         '<b>Figure 5.</b> sin⁻¹ only answers inside its range, the shaded band. The second solution in [0, 2π) is outside the band, and you build it from the reference angle: π − 0.4115.')
s = ''
cx, cy, R = 170, 150, 100
s += ucircle(cx, cy, R)
c = -0.3
s += L(cx + c * R, cy - R - 18, cx + c * R, cy + R + 18, 'c3') + tx(cx + c * R - 4, cy + R + 32, 'x = −0.3', 'sm', 'middle')
t1 = math.acos(c)
r1, P1 = ray(cx, cy, R, t1)
r2, P2 = ray(cx, cy, R, 2 * pi - t1)
s += r1 + r2
s += '<path class="ax" fill="none" d="M %.1f %.1f A 22 22 0 0 0 %.1f %.1f"/>' % (cx + 22, cy, cx + 22 * math.cos(t1), cy - 22 * math.sin(t1))
s += tx(P1[0] - 6, P1[1] - 8, '1.8755', 'sm', 'end') + tx(P2[0] - 6, P2[1] + 16, '4.4077', 'sm', 'end')
s += tx(330, 56, 'cos θ = −0.3', 'ti', 'start')
s += tx(330, 84, 'reference angle: cos⁻¹(0.3) ≈ 1.2661', 'sm', 'start')
s += tx(330, 104, 'cosine negative: QII and QIII', 'sm', 'start')
s += tx(330, 132, 'QII: π − 1.2661 ≈ 1.8755', 'tx', 'start')
s += tx(330, 154, 'QIII: π + 1.2661 ≈ 4.4077', 'tx', 'start')
s += tx(330, 188, 'cos⁻¹(−0.3) gives 1.8755 directly;', 'sm', 'start') + tx(330, 206, 'the QIII answer never comes', 'sm', 'start') + tx(330, 224, 'from the calculator.', 'sm', 'start')
f6 = fig(s, 660, 290, 'A unit circle cut by the vertical line x equals minus 0.3 at two angles, 1.8755 in the second quadrant and 4.4077 in the third',
         '<b>Figure 6.</b> cos θ = −0.3 meets the circle twice, mirror images across the x-axis. Work from the positive reference angle cos⁻¹(0.3) and place it in each quadrant the sign allows.')
T['pc:inverse-functions-in-trigonometric-equations'] = f'''
<h2 id="deep-inv">When the value is not a special one</h2>
<p>sin x = ½ has an exact answer you know by heart. sin x = 0.4 does not, so you need the inverse function to get an angle. The calculator's sin⁻¹, cos⁻¹ and tan⁻¹ each return <b>one</b> angle, chosen from a fixed range: [−π/2, π/2] for sin⁻¹ and tan⁻¹ (open at the ends for tan⁻¹), [0, π] for cos⁻¹. The equation has two solutions per period (Figure 5). So the inverse is a tool for the reference angle, and the quadrant reasoning from the first topic still does the rest.</p>
{f5}
<h2 id="deep-inv-proc">The reliable procedure</h2>
<ol>
<li>Isolate the function: sin x = c, cos x = c or tan x = c.</li>
<li>Find the <b>reference angle</b> θ′ = sin⁻¹|c|, cos⁻¹|c| or tan⁻¹|c|. Using |c| keeps θ′ in (0, π/2), so it really is a reference angle.</li>
<li>Decide the quadrants from the sign of c.</li>
<li>Build the solutions in [0, 2π): QI: θ′; QII: π − θ′; QIII: π + θ′; QIV: 2π − θ′.</li>
<li>Round only at the end, and check that your calculator is in the mode (radians or degrees) the problem uses.</li>
</ol>
<p>You can also use the inverse of c itself, but then you must know where its answer lands: sin⁻¹ of a negative number is a negative angle, which is not in [0, 2π) until you add 2π. The |c| route avoids that bookkeeping.</p>
{f6}
<h2 id="deep-inv-ex">Worked examples</h2>
<p><b>A.</b> sin x = 0.4 on [0, 2π). θ′ = sin⁻¹ 0.4 ≈ 0.4115; QI and QII: <b>x ≈ 0.4115, 2.7301</b>.</p>
<p><b>B.</b> cos x = −0.3 on [0, 2π). θ′ = cos⁻¹ 0.3 ≈ 1.2661; QII and QIII: <b>x ≈ 1.8755, 4.4077</b> (Figure 6).</p>
<p><b>C.</b> tan x = 2.5 on [0, 2π). θ′ = tan⁻¹ 2.5 ≈ 1.1903; QI and QIII: <b>x ≈ 1.1903, 4.3319</b>. General solution x ≈ 1.1903 + kπ.</p>
<p><b>D.</b> sin x = −0.75 on [0, 2π). θ′ = sin⁻¹ 0.75 ≈ 0.8481; QIII and QIV: <b>x ≈ 3.9897, 5.4351</b>.</p>
<p><b>E.</b> 5 cos θ + 2 = 0 for 0° ≤ θ &lt; 360°. cos θ = −0.4; θ′ = cos⁻¹ 0.4 ≈ 66.42°; QII and QIII: <b>θ ≈ 113.58°, 246.42°</b>.</p>
<p><b>F.</b> 3 tan²x − 2 tan x − 1 = 0 on [0, 2π). Factor: (3 tan x + 1)(tan x − 1) = 0. tan x = 1 gives π/4, 5π/4. tan x = −⅓: θ′ = tan⁻¹(⅓) ≈ 0.3218, QII and QIV: 2.8198, 5.9614. <b>x = π/4, 5π/4, ≈ 2.8198, ≈ 5.9614</b>.</p>
<p><b>G.</b> sin 2x = 0.6 on [0, 2π). 2x runs over [0, 4π); θ′ = sin⁻¹ 0.6 ≈ 0.6435. 2x ≈ 0.6435, 2.4981, 6.9267, 8.7813, so <b>x ≈ 0.3218, 1.2490, 3.4633, 4.3906</b>.</p>
<h2 id="deep-inv-exact">Exact forms</h2>
<p>When a problem asks for exact answers, leave the inverse in: the solutions of sin x = 0.4 in [0, 2π) are x = sin⁻¹(0.4) and x = π − sin⁻¹(0.4). The general solution of tan x = 2.5 is x = tan⁻¹(2.5) + kπ.</p>
'''

U = '''
<h2 id="deep-unit">How to use this unit</h2>
<p>Unit 9 puts Units 6 to 8 to work. A trigonometric equation is solved by reducing it to one function of one angle equal to a number, and then reading every angle that gives that number from the unit circle or the graph. The three topics add one difficulty at a time. Each opens with a full explanation, figures and worked examples; the short notes and the worked-example bank follow.</p>
<ol>
<li><b>Solving Trigonometric Equations.</b> Isolate, reference angle, quadrants, period. Solutions in an interval and general solutions; multiple angles.</li>
<li><b>Equations Requiring Identities.</b> Quadratics in one function, double angles, sum-to-product, a sin x + b cos x, and the traps of dividing and squaring.</li>
<li><b>Inverse Functions in Trigonometric Equations.</b> Non-special values: the inverse supplies the reference angle, you supply the quadrants.</li>
</ol>
<p><b>What to be able to do when you finish.</b> Solve any equation that reduces to sin, cos or tan of one angle equal to a number, on an interval or in general form, exactly when the value is special and to four decimals otherwise, and say how many solutions to expect before you find them.</p>
<p>A word on how it connects: Unit 10 solves triangles with the laws of sines and cosines, where the ambiguous case is this unit's "two angles with the same sine". In calculus you will solve f′(x) = 0 for trigonometric f to find maxima and minima, which is exactly this skill.</p>
<div class="cm-meta"><button onclick="openPractice((secById('PC 9') || {}).g, 'PC 9')">Practice unit 9</button></div>
'''

pages = {k: v for k, v in T.items()}
pages['pc:09-trigonometric-equations'] = U
json.dump(pages, open('pc9.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print({k: len(v.split()) for k, v in pages.items()})
