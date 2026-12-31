# builds c1u4.json: long-form "in depth" sections for Euler, Calculus I unit 4 (Chain Rule and Implicit Differentiation). Run from this folder.
from c1_draw import *

T = {}


def box(x, y, w, h, fill, stroke):
    return '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="6" style="fill:%s;stroke:%s;stroke-width:1.6"/>' % (x, y, w, h, fill, stroke)


FT, FA, FP, FS = 'rgba(45,212,191,.12)', 'rgba(251,191,36,.14)', 'rgba(244,114,182,.16)', 'rgba(56,189,248,.14)'


def tang(p, x, y, m, c=PINK, r=36):
    # short tangent segment of slope m, r pixels each way
    kx, ky = p.X(1) - p.X(0), p.Y(0) - p.Y(1)
    a = math.atan2(m * ky, kx)
    return seg(p.X(x) - r * math.cos(a), p.Y(y) + r * math.sin(a), p.X(x) + r * math.cos(a), p.Y(y) - r * math.sin(a), c, 2.4)


def para(p, pts, color, w=2.6):
    return '<polyline points="%s" style="fill:none;stroke:%s;stroke-width:%s;stroke-linejoin:round"/>' % (' '.join('%.1f,%.1f' % (p.X(x), p.Y(y)) for x, y in pts), color, w)


# ============ 1. chain rule ============
s = ''
for x, n, a, b, c, f in ((30, 'x', '1 → 1.01', 'change 0.01', SKY, FS), (260, 'u = x² + 1', '2 → 2.0201', 'change 0.0201', TEAL, FT), (490, 'y = u³', '8 → 8.2436', 'change 0.2436', AMB, FA)):
    s += box(x, 50, 140, 84, f, c) + tx(x + 70, 74, n, 'ti') + tx(x + 70, 98, a, 'tx') + tx(x + 70, 120, b, 'sm')
s += arr(174, 92, 256, 92, PINK) + arr(404, 92, 486, 92, PINK) + col(215, 78, '× 2.01', PINK) + col(445, 78, '× 12.1', PINK)
s += tx(215, 118, 'du/dx = 2', 'sm') + tx(445, 118, 'dy/du = 12', 'sm')
s += '<path d="M100 144 V172 H560 V144" style="fill:none;stroke:#94a3b8;stroke-width:1.5;stroke-dasharray:4 3"/>' + tx(330, 194, 'overall: × 24.4, close to 12 · 2 = 24', 'ti')
a1 = fig(s, 660, 212, 'A change of 0.01 in x is multiplied by about 2 to give the change in u, then by about 12 to give the change in y',
         '<b>Figure 1.</b> Follow a small change at x = 1 through y = (x² + 1)³. Each step multiplies it, so the two slopes multiply.')
s = box(30, 30, 330, 170, FA, AMB) + box(66, 68, 258, 114, FT, TEAL) + box(102, 108, 186, 56, FS, SKY)
s += tx(195, 54, 'cube:  (  )³', 'ti') + tx(195, 92, 'sine:  sin(  )', 'ti') + tx(195, 142, '2x', 'ti')
s += tx(400, 50, 'peel from the outside', 'ti', 'start') + col(400, 82, '3(sin 2x)²', AMB, 'start', 14) + col(400, 112, '× cos 2x', TEAL, 'start', 14) + col(400, 142, '× 2', SKY, 'start', 14) + tx(400, 178, 'Three layers, three factors.', 'tx', 'start')
a2 = fig(s, 660, 220, 'Three nested boxes for sine cubed of 2x: the cube outside, sine inside it, and 2x in the middle, with one derivative factor for each',
         '<b>Figure 2.</b> Count the layers of sin³(2x) before you start. The answer needs one factor from each.')
T['c1:the-chain-rule'] = f'''
<h2 id="deep-ch-why">Why the slopes multiply</h2>
{a1}
<p>If u changes 2 times as fast as x, and y changes 12 times as fast as u, then y changes 24 times as fast as x. That is the whole idea. In symbols, Δy/Δx = (Δy/Δu)·(Δu/Δx), and each fraction goes to a derivative as Δx → 0. A full proof also has to cover inner functions with Δu = 0 for some small steps, but the picture stays the same.</p>
<p>The figure also shows <b>where</b> to evaluate. The second slope, 3u² = 12, is taken at u = 2, the inner <i>value</i>. It is not taken at x = 1.</p>
<h2 id="deep-ch-layers">Seeing the layers</h2>
<p>Ask what you would do <b>last</b> if you put a number in for x. That is the outer function.</p>
{a2}
<p>Two pairs that look alike:</p>
{table([['Function', 'Last step', 'Derivative'], ['sin(x²)', 'take a sine', '2x cos(x²)'], ['sin²x = (sin x)²', 'square', '2 sin x cos x'], ['e<sup>3x</sup>', 'raise e to a power', '3e<sup>3x</sup>'], ['(eˣ + 1)³', 'cube', '3(eˣ + 1)²eˣ']])}
<h2 id="deep-ch-table">With a table and no formulas</h2>
{table([['x', 'f(x)', 'f′(x)', 'g(x)', 'g′(x)'], ['1', '6', '7', '3', '−2'], ['3', '2', '4', '1', '5']])}
<p>For h(x) = f(g(x)), h′(1) = f′(g(1))·g′(1) = f′(3)·(−2) = 4·(−2) = <b>−8</b>. The trap is using f′(1) = 7. The outer slope is read in the row of the inner value, g(1) = 3.</p>
<h2 id="deep-ch-ex">Worked examples</h2>
<p><b>A. Product and chain together.</b> y = x²(3x − 1)⁴.</p>
<p>y′ = 2x(3x − 1)⁴ + x²·4(3x − 1)³·3<br>= 2x(3x − 1)³[(3x − 1) + 6x]<br>= <b>2x(3x − 1)³(9x − 1)</b></p>
<p>Factor out the lowest power of each piece. The level points x = 0, 1/3 and 1/9 can then be read off.</p>
<p><b>B. A fading vibration.</b> y = e<sup>−t/2</sup>cos 3t. Both factors need the chain rule: y′ = −½e<sup>−t/2</sup>cos 3t − 3e<sup>−t/2</sup>sin 3t = <b>−e<sup>−t/2</sup>(½cos 3t + 3 sin 3t)</b>. At t = 0 the velocity is −½.</p>
<p><b>C. A balloon.</b> The air cools 6.5 °C for each kilometer up, and a balloon rises 0.3 km per minute. dT/dt = (dT/dz)(dz/dt) = (−6.5)(0.3) = <b>−1.95 °C per minute</b>. The kilometers cancel, which is a good check on any chain rule problem with units.</p>
<p><b>D. A ripple.</b> A circle's radius grows 2 cm/s. dA/dt = (dA/dr)(dr/dt) = 2πr·2 = 4πr. When r = 10 cm the area grows <b>40π ≈ 126 cm²/s</b>.</p>
<p><b>E. A root in a root.</b> y = √(1 + √x). Outer: 1/(2√(1 + √x)). Inner: 1/(2√x). So <b>y′ = 1/(4√x·√(1 + √x))</b>.</p>
<p><b>F. Why calculus uses radians.</b> The sine of x degrees is sin(πx/180). Its derivative is (π/180)cos(πx/180). The extra π/180 is an inner derivative, and radians make it 1.</p>
<h2 id="deep-ch-avoid">When to rewrite first</h2>
<p>1/(x² + 1)³ is (x² + 1)<sup>−3</sup>, so its derivative is −6x(x² + 1)<sup>−4</sup> with no quotient rule. ln(x⁵) is 5 ln x, so its derivative is 5/x with no chain rule.</p>
'''

# ============ 2. implicit ============
p = plot(50, 22, 280, 280, (-7, 7), (-7, 7), ints(-6, 6, 2), ints(-6, 6, 2))
s = p.s + para(p, [(5 * math.cos(D(t)), 5 * math.sin(D(t))) for t in range(0, 361, 4)], TEAL)
for y, m in ((4, -.75), (-4, .75)): s += seg(p.X(0), p.Y(0), p.X(3), p.Y(y), SKY, 1.8) + tang(p, 3, y, m, r=52) + dot(p.X(3), p.Y(y), 'dt2')
s += tx(p.X(3) + 10, p.Y(4) - 8, '(3, 4)', 'sm', 'start') + tx(p.X(3) + 10, p.Y(-4) + 16, '(3, −4)', 'sm', 'start')
s += tx(370, 66, 'x² + y² = 25', 'ti', 'start') + tx(370, 94, 'dy/dx = −x/y', 'tx', 'start') + col(370, 128, 'top: −3/4', PINK, 'start') + col(370, 150, 'bottom: −3/(−4) = 3/4', PINK, 'start') + col(370, 184, 'radius slope at (3, 4): 4/3', SKY, 'start') + tx(370, 208, '(4/3)(−3/4) = −1, so the', 'tx', 'start') + tx(370, 226, 'tangent is perpendicular.', 'tx', 'start')
b1 = fig(s, 660, 328, 'A circle of radius 5 with tangent segments at 3, 4 and 3, minus 4, each perpendicular to the radius drawn to its point',
         '<b>Figure 1.</b> One x-value, two points, two slopes. That is why the answer needs y as well as x.')
p = plot(50, 22, 290, 290, (-4.5, 4.5), (-4.5, 4.5), ints(-4, 4, 2), ints(-4, 4, 2))
pts = []
for i in range(-300, 1300):
    t = i / 1300 * pi * 3 / 2 * .66
    c, q = math.cos(t), math.sin(t); k = c ** 3 + q ** 3
    if t > -.75 and t < 2.32 and abs(k) > .02:
        r = 6 * c * q / k
        if abs(r * c) <= 4.5 and abs(r * q) <= 4.5: pts.append((r * c, r * q))
s = p.s + para(p, pts, TEAL)
hx, hy = 2 * 2 ** (1 / 3), 2 * 4 ** (1 / 3)
s += tang(p, 3, 3, -1, r=44) + dot(p.X(3), p.Y(3), 'dt2') + tang(p, hx, hy, 0, AMB, 40) + dot(p.X(hx), p.Y(hy))
s += tx(380, 62, 'x³ + y³ = 6xy', 'ti', 'start') + tx(380, 90, 'y′ = (2y − x²)/(y² − 2x)', 'tx', 'start') + col(380, 124, 'at (3, 3):  −3/3 = −1', PINK, 'start') + col(380, 156, 'level where 2y = x²:', AMB, 'start') + col(380, 176, '(2∛2, 2∛4) ≈ (2.52, 3.17)', AMB, 'start') + tx(380, 210, 'At (0, 0) the formula gives 0/0.', 'tx', 'start') + tx(380, 228, 'Two branches cross there.', 'tx', 'start')
b2 = fig(s, 660, 338, 'The folium of Descartes, a loop with two tails, with a tangent of slope minus 1 at 3, 3 and a level tangent near 2.52, 3.17',
         '<b>Figure 2.</b> A curve that is hard to solve for y. The slope formula works at every point except the crossing.')
p = plot(50, 22, 270, 270, (-4, 4), (-4, 4), ints(-4, 4, 2), ints(-4, 4, 2))
s = p.s
for c in (1, 3):
    for g in (1, -1): s += para(p, [(g * (c / 4 + (4 - c / 4) * i / 80), g * c / (c / 4 + (4 - c / 4) * i / 80)) for i in range(81)], TEAL, 2.2)
for c in (1, 5):
    m = math.sqrt(16 - c)
    for g in (1, -1): s += para(p, [(g * math.sqrt(c + y * y), y) for y in [-m + 2 * m * i / 60 for i in range(61)]], AMB, 2.2)
P0 = math.sqrt((5 + math.sqrt(61)) / 2); Q0 = 3 / P0
s += dot(p.X(P0), p.Y(Q0), 'dt2') + dot(p.X(-P0), p.Y(-Q0), 'dt2')
s += col(360, 66, 'xy = c:  y′ = −y/x', TEAL, 'start', 14) + col(360, 96, 'x² − y² = k:  y′ = x/y', AMB, 'start', 14) + tx(360, 134, 'At a shared point:', 'tx', 'start') + tx(360, 156, '(−y/x)(x/y) = −1', 'ti', 'start') + tx(360, 190, 'Every crossing is a right angle.', 'tx', 'start')
b3 = fig(s, 660, 318, 'Two families of hyperbolas crossing each other at right angles',
         '<b>Figure 3.</b> Implicit slopes prove that two whole families of curves always cross at right angles. Maps of electric field and voltage lines work this way.')
T['c1:implicit-differentiation'] = f'''
<h2 id="deep-im-see">What the slope formula means</h2>
{b1}
<p>Check it the long way. The top half is y = √(25 − x²), and the chain rule gives y′ = −x/√(25 − x²). The root is y, so this is −x/y again. The bottom half gives the same formula. Implicit differentiation does both halves at once.</p>
<h2 id="deep-im-full">One example with every step</h2>
<p>Find the slope of x²y + y³ = 10 at (1, 2).</p>
<p><b>0. Is the point on the curve?</b> 1·2 + 8 = 10 ✓<br><b>1. Differentiate.</b> x²y is a product: (2x·y + x²·y′) + 3y²·y′ = 0<br><b>2. Collect.</b> y′(x² + 3y²) = −2xy<br><b>3. Divide.</b> y′ = −2xy/(x² + 3y²)<br><b>4. Substitute.</b> y′ = −4/13</p>
<p><b>Check with numbers.</b> Move to x = 1.01. The tangent predicts y ≈ 2 − 0.01·4/13 = 1.99692. Then 1.0201·1.99692 + 1.99692³ ≈ 10.0002, almost exactly 10.</p>
<p>If you only need a slope at one point, put the numbers in right after step 1. Here 4 + y′ + 12y′ = 0 gives −4/13 with less algebra.</p>
<h2 id="deep-im-curves">A curve you cannot easily solve</h2>
{b2}
<h2 id="deep-im-ex">Worked examples</h2>
<p><b>A. Highest and lowest points.</b> For x² + xy + y² = 7, y′ = −(2x + y)/(x + 2y). The tangent is level when y = −2x. Put that back into the <i>curve</i>: x² − 2x² + 4x² = 7, so x = ±√(7/3) ≈ ±1.53 and y ≈ ∓3.06. The tangent is vertical when the bottom is 0, at x = −2y.</p>
<p><b>B. An exponential.</b> e<sup>xy</sup> = x + y at (0, 1). Differentiate: e<sup>xy</sup>(y + xy′) = 1 + y′. At (0, 1) this is 1·(1 + 0) = 1 + y′, so <b>y′ = 0</b>.</p>
<p><b>C. Fractional powers.</b> x<sup>2/3</sup> + y<sup>2/3</sup> = 4 at (−3√3, 1). Dividing (2/3)x<sup>−1/3</sup> + (2/3)y<sup>−1/3</sup>y′ = 0 by 2/3 gives y′ = −(y/x)<sup>1/3</sup>. Here (y/x)<sup>1/3</sup> = −1/√3, so the slope is 1/√3 and the tangent is <b>y = x/√3 + 4</b>.</p>
<p><b>D. Second derivative.</b> x² − y² = 1 gives y′ = x/y. Then y″ = (y − x·y′)/y² = (y − x²/y)/y² = (y² − x²)/y³ = <b>−1/y³</b>. The last step uses the original equation. Where y &gt; 0 the curve bends down.</p>
<p><b>E. A gas at constant temperature.</b> PV = C and P is the variable, so V + P·dV/dP = 0 and dV/dP = −V/P. At 150 kPa and 2 L that is <b>−0.0133 L per kPa</b>. No value of C was needed.</p>
<h2 id="deep-im-orth">Curves that cross at right angles</h2>
{b3}
<h2 id="deep-im-warn">The formula does not check the point</h2>
<p>x² + y² = −1 also leads to y′ = −x/y, yet no point satisfies it. Implicit differentiation tells you the slope <i>if</i> there is a curve. Always test the point first.</p>
'''

# ============ 3. inverse ============
p = plot(50, 22, 290, 290, (-.5, 5.5), (-.5, 5.5), ints(0, 5), ints(0, 5))
f = lambda x: x ** 3 + 2 * x + 1
xs = [-.6 + i * (1.82) / 100 for i in range(101)]
xs = [x for x in xs if -.5 <= x and -.5 <= f(x) <= 5.5]
s = p.s + seg(p.X(-.5), p.Y(-.5), p.X(5.5), p.Y(5.5), '#94a3b8', 1.4, '5 4') + para(p, [(x, f(x)) for x in xs], TEAL) + para(p, [(f(x), x) for x in xs], AMB)
s += seg(p.X(1), p.Y(4), p.X(4), p.Y(1), '#94a3b8', 1.2, '2 3') + tang(p, 1, 4, 5, r=40) + tang(p, 4, 1, .2, r=40) + dot(p.X(1), p.Y(4)) + dot(p.X(4), p.Y(1), 'dt2')
s += tx(p.X(1) + 12, p.Y(4) + 4, '(1, 4)', 'sm', 'start') + tx(p.X(4), p.Y(1) + 20, '(4, 1)', 'sm') + tx(p.X(5) - 14, p.Y(5) - 2, 'y = x', 'sm', 'end')
s += col(380, 66, 'f(x) = x³ + 2x + 1', TEAL, 'start', 14) + tx(380, 88, 'slope at x = 1 is 5', 'tx', 'start') + col(380, 124, 'f⁻¹', AMB, 'start', 14) + tx(380, 146, 'slope at x = 4 is 1/5', 'tx', 'start') + tx(380, 184, 'Rise 5, run 1 becomes', 'sm', 'start') + tx(380, 201, 'rise 1, run 5 in the mirror.', 'sm', 'start')
c1 = fig(s, 660, 338, 'A steep curve and its mirror image across y equals x, with slope 5 at 1, 4 and slope one fifth at 4, 1',
         '<b>Figure 1.</b> The mirror swaps x with y, and with them rise and run. The two slopes sit at <i>different</i> x-values, 1 and 4.')


def rt(x, y, w, h, a, b, c, ang):
    s = '<polygon points="%d,%d %d,%d %d,%d" style="fill:%s;stroke:%s;stroke-width:2.2"/>' % (x, y, x + w, y, x + w, y - h, FT, TEAL)
    s += '<path d="M%d %d h-10 v10" style="fill:none;stroke:#94a3b8;stroke-width:1.4"/>' % (x + w, y - 10)
    t = math.atan2(h, w)
    s += '<path d="M%.1f %.1f A34 34 0 0 0 %.1f %.1f" style="fill:none;stroke:%s;stroke-width:1.8"/>' % (x + 34, y, x + 34 * math.cos(t), y - 34 * math.sin(t), PINK)
    return s + tx(x + 48, y - 9, ang, 'ti') + tx(x + w / 2, y + 19, a, 'tx') + tx(x + w + 9, y - h / 2, b, 'tx', 'start') + tx(x + w / 2 - 12, y - h / 2 - 12, c, 'tx', 'end')


s = rt(60, 170, 170, 110, '√(1 − x²)', 'x', '1', 'y') + rt(390, 170, 170, 110, '1', 'x', '√(1 + x²)', 'y')
s += tx(145, 28, 'y = arcsin x, so sin y = x', 'ti') + tx(475, 28, 'y = arctan x, so tan y = x', 'ti')
s += tx(145, 216, 'y′ = 1/cos y = 1/√(1 − x²)', 'tx') + tx(475, 216, 'y′ = cos²y = 1/(1 + x²)', 'tx')
c2 = fig(s, 660, 236, 'Two right triangles: one with hypotenuse 1 and opposite side x, the other with adjacent side 1 and opposite side x',
         '<b>Figure 2.</b> Draw the angle y, label the two sides you know, and find the third by Pythagoras. Then read cos y from the picture.')
T['c1:derivatives-of-inverse-functions'] = f'''
<h2 id="deep-iv-pic">Two graphs, two places</h2>
{c1}
<p>In Leibniz notation the rule is easy to remember: <b>dx/dy = 1/(dy/dx)</b>. Suppose a tank gains 5 liters each minute. Then each liter takes 1/5 of a minute. The units turn over with the number.</p>
<h2 id="deep-iv-exist">First make sure there is an inverse</h2>
<p>If f′ is positive on a whole interval (or negative on all of it), f never repeats a value there, so it has an inverse. For x³ + 2x + 1 the derivative 3x² + 2 is at least 2 everywhere. For x² you must pick a side, such as x ≥ 0.</p>
<h2 id="deep-iv-table">From a table</h2>
{table([['x', 'f(x)', 'f′(x)'], ['2', '6', '−3'], ['6', '1', '−1/2']])}
<p>To find (f<sup>−1</sup>)′(6), look for 6 in the <b>f(x)</b> column. It is in the row x = 2, so the answer is 1/f′(2) = <b>−1/3</b>. Using the row x = 6 would give −2, which is (f<sup>−1</sup>)′(1).</p>
<h2 id="deep-iv-tri">Inverse trig from a triangle</h2>
{c2}
<p>The triangle shows only positive x. The answers also hold for negative x, because cos y ≥ 0 on the range of both functions.</p>
<h2 id="deep-iv-ex">Worked examples</h2>
<p><b>A. No algebra can solve it.</b> f(x) = x + eˣ. Find (f<sup>−1</sup>)′(1). Try x = 0: f(0) = 1. Then f′(0) = 1 + 1 = 2 and the answer is <b>1/2</b>. The tangent to f<sup>−1</sup> at (1, 0) is y = (x − 1)/2.</p>
<p><b>B. With a cosine.</b> f(x) = 2x + cos x. Again f(0) = 1, and f′(0) = 2 − sin 0 = 2, so (f<sup>−1</sup>)′(1) = <b>1/2</b>. Since f′ = 2 − sin x ≥ 1, the inverse exists everywhere.</p>
<p><b>C. A check you can do in your head.</b> F = 1.8C + 32 has slope 1.8. The inverse C = (F − 32)/1.8 has slope 1/1.8 = 5/9.</p>
<p><b>D. Falling.</b> A dropped stone falls s = 4.9t² meters. At t = 2 s it has fallen 19.6 m at 19.6 m/s. So dt/ds = 1/19.6 ≈ <b>0.051 s per meter</b>, the time it needs for about one more meter.</p>
<p><b>E. Which way does the inverse bend?</b> Differentiate g′(x) = 1/f′(g(x)) once more: g″(b) = −f″(a)/(f′(a))³. For f = x³ + 2x + 1 at a = 1 this is <b>−6/125</b>. An increasing curve that bends up has an inverse that bends down, which you can see in Figure 1.</p>
<h2 id="deep-iv-notation">Do not mix up two notations</h2>
<p>f<sup>−1</sup>(x) is the inverse function. (f(x))<sup>−1</sup> is 1/f(x). For f = x³ the first is ∛x, with derivative 1/(3∛(x²)). The second is x<sup>−3</sup>, with derivative −3x<sup>−4</sup>.</p>
'''

# ============ 4. logarithmic ============
s = ''
cells = ((190, 58, 'x³', 'power rule', '3x²', TEAL, FT), (420, 58, 'x to the power x', 'take ln first', 'xˣ(ln x + 1)', PINK, FP), (190, 150, '2³ = 8', 'a number', '0', SKY, FS), (420, 150, '3ˣ', 'exponential rule', '3ˣ ln 3', AMB, FA))
for x, y, a, b, c, st, fl in cells:
    s += box(x, y, 210, 80, fl, st) + tx(x + 105, y + 22, a, 'ti') + tx(x + 105, y + 43, b, 'tx') + tx(x + 105, y + 65, c, 'ti')
s += tx(295, 44, 'constant exponent', 'ti') + tx(525, 44, 'variable exponent', 'ti') + tx(170, 102, 'variable base', 'ti', 'end') + tx(170, 194, 'constant base', 'ti', 'end')
d1 = fig(s, 660, 248, 'A two by two table sorting powers by whether the base and the exponent are constant or variable',
         '<b>Figure 1.</b> Look at the base and the exponent separately. Only the top right box needs logarithms.')
p = plot(50, 22, 320, 220, (0, 2.2), (0, 4), [(.5, '0.5'), (1, '1'), (1.5, '1.5'), (2, '2')], [(0, '0'), (2, '2'), (3, '3'), (4, '4')])
f = lambda x: x ** x if x > 0 else 1
p.curve(f, .0005, 1.98, 200)
e1 = 1 / math.e
s = p.s + hole(p.X(0), p.Y(1)) + tang(p, 1, 1, 1, r=46) + dot(p.X(1), p.Y(1), 'dt2') + tang(p, e1, f(e1), 0, AMB, 34) + dot(p.X(e1), p.Y(f(e1)))
s += tx(410, 62, 'y = xˣ', 'ti', 'start') + tx(410, 88, 'y′ = xˣ(ln x + 1)', 'tx', 'start') + col(410, 122, 'level when ln x = −1:', AMB, 'start') + col(410, 142, 'x = 1/e ≈ 0.368, y ≈ 0.692', AMB, 'start') + col(410, 176, 'slope 1 at (1, 1)', PINK, 'start') + tx(410, 210, 'As x → 0 the height goes to 1.', 'tx', 'start')
d2 = fig(s, 660, 270, 'The graph of x to the power x, falling from height 1 to a lowest point near x equals 0.368 and then rising steeply',
         '<b>Figure 2.</b> The curve xˣ for x &gt; 0. Its lowest point comes straight from the derivative.')
T['c1:logarithmic-differentiation'] = f'''
<h2 id="deep-lg-which">Which kind of power is it?</h2>
{d1}
<h2 id="deep-lg-both">What the two wrong answers are telling you</h2>
<p>For x<sup>x</sup>, the power rule would give x·x<sup>x−1</sup> = x<sup>x</sup>, and the exponential rule would give x<sup>x</sup> ln x. Each is half of the truth. The first lets only the base change. The second lets only the exponent change. Both change at once, so the real derivative is their <b>sum</b>, x<sup>x</sup>(1 + ln x). This works for any f<sup>g</sup> with f &gt; 0:</p>
<p><b>(f<sup>g</sup>)′ = g·f<sup>g−1</sup>·f′ + f<sup>g</sup>·ln f·g′</b></p>
<p>You do not need to memorize it. It is a good check after you use logarithms.</p>
{d2}
<h2 id="deep-lg-exp">Another way to write it</h2>
<p>Since x = e<sup>ln x</sup>, x<sup>x</sup> = e<sup>x ln x</sup>. The chain rule gives e<sup>x ln x</sup>(ln x + 1), the same answer in one line. Use whichever you find easier.</p>
<h2 id="deep-lg-ex">Worked examples</h2>
<p><b>A. A long quotient at one point.</b> y = x³√(x + 1)/(2x − 1)² at x = 3.</p>
<p>ln y = 3 ln x + ½ln(x + 1) − 2 ln(2x − 1)<br>y′/y = 3/x + 1/(2(x + 1)) − 4/(2x − 1)</p>
<p>At x = 3, y = 27·2/25 = 2.16 and y′/y = 1 + 0.125 − 0.8 = 0.325. So y′ = 2.16·0.325 = <b>0.702</b>. The 4 is 2 times the inner derivative 2.</p>
<p><b>B. A root in the exponent.</b> y = x<sup>√x</sup>. ln y = √x ln x, so y′/y = (ln x)/(2√x) + √x/x = (ln x + 2)/(2√x). At x = 4, y = 16 and y′ = 16(ln 4 + 2)/4 ≈ <b>13.5</b>.</p>
<p><b>C. Which is bigger, e<sup>π</sup> or π<sup>e</sup>?</b> The derivative of x<sup>1/x</sup> has the sign of 1 − ln x, so x<sup>1/x</sup> is highest at x = e. Then e<sup>1/e</sup> &gt; π<sup>1/π</sup>. Raise both sides to the power πe to get <b>e<sup>π</sup> &gt; π<sup>e</sup></b> (23.14 and 22.46).</p>
<p><b>D. A sum blocks the logarithm.</b> For y = x<sup>x</sup> + 3x, ln y does not split. Differentiate the parts separately: y′ = x<sup>x</sup>(ln x + 1) + 3.</p>
<h2 id="deep-lg-rel">Percent change, for free</h2>
<p>The quantity y′/y is the <b>relative rate</b>, the growth per unit of y. Logarithmic differentiation shows that relative rates add for products, subtract for quotients and scale for powers.</p>
<p><b>E.</b> Total income grows 4% a year and population 1.5% a year. Income per person grows about 4 − 1.5 = <b>2.5% a year</b>.</p>
<p><b>F.</b> Kinetic energy is K = ½mv². With m fixed, K′/K = 2v′/v. A 1% error in speed makes about a <b>2% error</b> in energy. Lab reports use this rule for every formula made of products and powers.</p>
'''

# ============ unit page ============
T['c1:04-chain-rule-and-implicit-differentiation'] = '''
<h2 id="deep-unit">How to study this unit</h2>
<ol><li>Spend a day on layers alone. For twenty functions, name the outer and inner function and stop there.</li><li>Then differentiate them, and count factors. The number of factors must match the number of layers.</li><li>For implicit problems, circle every y before you start. Each circle must produce a y′.</li><li>For inverse problems, write "f(a) = b" with numbers before you use the formula.</li><li>Check answers with numbers. Compare your f′(1) with (f(1.001) − f(0.999))/0.002.</li></ol>
<h2 id="deep-unit-pick">Which method first?</h2>
<div class="cm-tw"><table><thead><tr><th>You see</th><th>Use</th></tr></thead><tbody><tr><td>a function inside parentheses, a root, sin, ln or an exponent</td><td>chain rule</td></tr><tr><td>a product or quotient whose parts have insides</td><td>product or quotient rule, with the chain rule in each part</td></tr><tr><td>x and y mixed in one equation</td><td>implicit differentiation</td></tr><tr><td>(f<sup>−1</sup>)′ at a number</td><td>find a, then 1/f′(a)</td></tr><tr><td>x in the base and in the exponent</td><td>logarithms</td></tr><tr><td>three or more factors, or high powers in a fraction</td><td>logarithms</td></tr><tr><td>rates per second of linked quantities</td><td>chain rule with t, as in related rates</td></tr></tbody></table></div>
<h2 id="deep-unit-check">Check yourself</h2>
<p><b>1.</b> y = cos³(5x), find y′. &nbsp; <b>2.</b> Slope of x² + 3y² = 12 at (3, 1). &nbsp; <b>3.</b> f(x) = x³ + x. Find (f<sup>−1</sup>)′(10). &nbsp; <b>4.</b> y = (2x)<sup>x</sup>, find y′. &nbsp; <b>5.</b> g(2) = 5, g′(2) = 3, f′(5) = −4. Find (f ∘ g)′(2). &nbsp; <b>6.</b> Where is y = xe<sup>−x²</sup> level?</p>
<p><b>Answers:</b> −15 cos²(5x) sin(5x); −1; 1/13; (2x)<sup>x</sup>(ln(2x) + 1); −12; x = ±1/√2.</p>
'''
write('c1u4.json', T)
