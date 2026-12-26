# builds c1u5.json: long-form "in depth" sections for Euler, Calculus I unit 5 (Derivatives of Transcendental Functions). Run from this folder.
from c1_draw import *

T = {}
FT, FA, FP, FS = 'rgba(45,212,191,.12)', 'rgba(251,191,36,.14)', 'rgba(244,114,182,.16)', 'rgba(56,189,248,.14)'


def box(x, y, w, h, fill, stroke):
    return '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="6" style="fill:%s;stroke:%s;stroke-width:1.6"/>' % (x, y, w, h, fill, stroke)


def tang(p, x, y, m, c=PINK, r=36):
    # short tangent segment of slope m, r pixels each way
    kx, ky = p.X(1) - p.X(0), p.Y(0) - p.Y(1)
    a = math.atan2(m * ky, kx)
    return seg(p.X(x) - r * math.cos(a), p.Y(y) + r * math.sin(a), p.X(x) + r * math.cos(a), p.Y(y) - r * math.sin(a), c, 2.4)


def para(p, pts, color, w=2.6, dash=''):
    return '<polyline points="%s" style="fill:none;stroke:%s;stroke-width:%s;stroke-linejoin:round%s"/>' % (' '.join('%.1f,%.1f' % (p.X(x), p.Y(y)) for x, y in pts), color, w, ';stroke-dasharray:' + dash if dash else '')


def gr(p, f, a, b, color, w=2.6, dash='', n=160):
    return para(p, [(a + (b - a) * i / n, f(a + (b - a) * i / n)) for i in range(n + 1)], color, w, dash)


# ============ 1. exponentials ============
p = plot(50, 22, 300, 240, (-1.5, 1.5), (0, 4), ints(-1, 1), ints(1, 4))
s = p.s
for b, c in ((2, SKY), (math.e, TEAL), (4, AMB)):
    s += gr(p, lambda x: b ** x, -1.5, min(1.5, math.log(4) / math.log(b)), c)
s += tang(p, 0, 1, 1, r=70) + dot(p.X(0), p.Y(1), 'dt2')
s += tx(390, 56, 'slope at x = 0', 'ti', 'start') + col(390, 86, 'y = 2ˣ:  0.693', SKY, 'start', 14) + col(390, 112, 'y = eˣ:  1 exactly', TEAL, 'start', 14) + col(390, 138, 'y = 4ˣ:  1.386', AMB, 'start', 14) + tx(390, 174, 'All three pass through (0, 1).', 'tx', 'start') + col(390, 200, 'pink: the line y = x + 1', PINK, 'start') + tx(390, 226, 'Only eˣ leaves along it.', 'tx', 'start')
a1 = fig(s, 660, 290, 'Graphs of 2 to the x, e to the x and 4 to the x through 0, 1, with the line of slope 1 touching only e to the x',
         '<b>Figure 1.</b> The number e is the base whose graph crosses the y-axis with slope exactly 1.')
p = plot(56, 22, 310, 220, (0, 16), (0, 105), ints(0, 15, 5), ints(0, 100, 50))
f = lambda t: 100 * math.exp(-t / 5)
s = p.s + gr(p, f, 0, 16, TEAL)
for t0 in (0, 4): s += seg(p.X(t0), p.Y(f(t0)), p.X(t0 + 5), p.Y(0), PINK, 2) + dot(p.X(t0), p.Y(f(t0)), 'dt2')
s += tx(406, 60, 'N = 100e^(−t/5)', 'ti', 'start') + tx(406, 88, 'N′ = −N/5', 'tx', 'start') + tx(406, 124, 'From any point, the tangent', 'tx', 'start') + tx(406, 142, 'line reaches 0 after 5 more', 'tx', 'start') + tx(406, 160, 'units of time.', 'tx', 'start') + tx(406, 194, '5 is called the time constant.', 'tx', 'start')
a2 = fig(s, 660, 270, 'A decay curve from 100 with tangent lines at t equals 0 and t equals 4, each reaching zero 5 units later',
         '<b>Figure 2.</b> In exponential decay the rate is proportional to what is left, so every tangent has the same reach.')
T['c1:derivatives-of-exponential-functions'] = f'''
<h2 id="deep-ex-pic">What makes e special</h2>
{a1}
<p>You can find these slopes with a calculator. Put a tiny h into (b<sup>h</sup> − 1)/h:</p>
{table([['h', 'b = 2', 'b = e', 'b = 3'], ['0.1', '0.7177', '1.0517', '1.1612'], ['0.001', '0.6934', '1.0005', '1.0992'], ['limit', 'ln 2 = 0.6931', '1', 'ln 3 = 1.0986']])}
<h2 id="deep-ex-any">Every base is e in disguise</h2>
<p>Since b = e<sup>ln b</sup>, b<sup>x</sup> = e<sup>x ln b</sup>. Now the chain rule gives e<sup>x ln b</sup>·ln b = <b>b<sup>x</sup> ln b</b>. The ln b is just an inner derivative. For a base below 1, ln b is negative and the curve falls, as it should.</p>
<h2 id="deep-ex-rate">A rate proportional to the amount</h2>
{a2}
<p>If N = Ce<sup>kt</sup>, then N′ = kN. The number k is the <b>relative</b> growth rate. With k = 0.03 per year, the amount grows at 3% of its current size per year, however large it is.</p>
<h2 id="deep-ex-ex">Worked examples</h2>
<p><b>A. Doubling.</b> A culture has P = 500·2<sup>t/3</sup> cells after t hours. The exponent t/3 has derivative 1/3, so P′ = 500·2<sup>t/3</sup>·(ln 2)/3. At t = 6, P = 2000 and P′ = 2000·0.2310 ≈ <b>462 cells per hour</b>.</p>
<p><b>B. Half-life.</b> A = 200·2<sup>−t/8</sup> mg, with t in days. After 8 days A = 100 and A′ = −100(ln 2)/8 ≈ <b>−8.7 mg per day</b>.</p>
<p><b>C. A drug's peak.</b> C = 20(e<sup>−0.2t</sup> − e<sup>−t</sup>). Then C′ = 20(−0.2e<sup>−0.2t</sup> + e<sup>−t</sup>) = 0 when e<sup>0.8t</sup> = 5, so t = (ln 5)/0.8 ≈ <b>2.0 hours</b>. The level there is about 10.7. At the peak the drug enters the blood exactly as fast as the body removes it.</p>
<p><b>D. The bell curve.</b> y = e<sup>−x²/2</sup> has y′ = −xe<sup>−x²/2</sup> and, by the product rule, y″ = (x² − 1)e<sup>−x²/2</sup>. The slope is steepest where y″ = 0, at <b>x = ±1</b>, one standard deviation from the center.</p>
<p><b>E. Logistic growth.</b> P = 1000/(1 + 9e<sup>−t/2</sup>). The reciprocal rule gives P′ = 1000·4.5e<sup>−t/2</sup>/(1 + 9e<sup>−t/2</sup>)². Halfway up, P = 500 and 9e<sup>−t/2</sup> = 1. The top is then 500 and the bottom 4, so P′ = <b>125 per unit time</b>, the fastest growth of all.</p>
'''

# ============ 2. logarithms ============
p = plot(50, 22, 320, 240, (-4, 4), (-2.5, 2), ints(-4, 4, 2), ints(-2, 2))
s = p.s + gr(p, math.log, .085, 4, TEAL) + gr(p, lambda x: math.log(-x), -4, -.085, AMB)
for x in (1, 3): s += tang(p, x, math.log(x), 1 / x, r=34) + dot(p.X(x), p.Y(math.log(x))) + tang(p, -x, math.log(x), -1 / x, r=34) + dot(p.X(-x), p.Y(math.log(x)), 'dt2')
s += col(410, 60, 'y = ln x  (x &gt; 0)', TEAL, 'start', 14) + col(410, 84, 'y = ln(−x)  (x &lt; 0)', AMB, 'start', 14) + tx(410, 120, 'slope at 1:  1', 'tx', 'start') + tx(410, 140, 'slope at 3:  1/3', 'tx', 'start') + tx(410, 160, 'slope at −1:  −1', 'tx', 'start') + tx(410, 180, 'slope at −3:  −1/3', 'tx', 'start') + tx(410, 214, 'One formula, 1/x, covers both.', 'ti', 'start')
b1 = fig(s, 660, 290, 'The two mirror-image branches of the natural log of the absolute value of x with tangents at 1, 3, minus 1 and minus 3',
         '<b>Figure 1.</b> The left branch is a mirror image, so its slopes are negative. 1/x is negative there too.')
p = plot(50, 22, 320, 220, (0, 5), (-1.5, 3.5), ints(0, 5), ints(-1, 3))
s = p.s + gr(p, lambda x: math.log(5 * x), .0447, 5, AMB) + gr(p, math.log, .2232, 5, TEAL)
for f, c in ((lambda x: math.log(5 * x), 'dt2'), (math.log, 'dt')): s += tang(p, 2, f(2), .5, r=44) + dot(p.X(2), p.Y(f(2)), c)
s += seg(p.X(2), p.Y(math.log(2)) - 6, p.X(2), p.Y(math.log(10)) + 6, SKY, 1.6, '4 3') + col(p.X(2) + 8, p.Y(1.45), 'ln 5', SKY, 'start')
s += col(410, 64, 'y = ln 5x', AMB, 'start', 14) + col(410, 90, 'y = ln x', TEAL, 'start', 14) + tx(410, 126, 'ln 5x = ln 5 + ln x', 'ti', 'start') + tx(410, 154, 'A graph moved straight up', 'tx', 'start') + tx(410, 172, 'keeps every slope, so both', 'tx', 'start') + tx(410, 190, 'derivatives are 1/x.', 'tx', 'start')
b2 = fig(s, 660, 270, 'The graphs of ln x and ln 5x, the second a copy raised by ln 5, with parallel tangents at x equals 2',
         '<b>Figure 2.</b> Why (ln 5x)′ is 1/x and not 5/x or 1/(5x).')
T['c1:derivatives-of-logarithmic-functions'] = f'''
<h2 id="deep-ln-pic">Seeing 1/x as a slope</h2>
{b1}
<p>The slope of ln x is large near 0 and small far out, but it never reaches 0. So ln x climbs forever, more and more slowly. From x = 100 to x = 101 it rises only about 1/100.</p>
<h2 id="deep-ln-const">Constants inside a logarithm vanish</h2>
{b2}
<h2 id="deep-ln-expand">Expand first, then differentiate</h2>
<p><b>Example.</b> y = ln((1 + x)/(1 − x)).</p>
<p>1. Expand: y = ln(1 + x) − ln(1 − x)<br>2. Differentiate: 1/(1 + x) − (−1)/(1 − x)<br>3. Combine: [(1 − x) + (1 + x)]/(1 − x²) = <b>2/(1 − x²)</b></p>
<p>Without step 1 you would need a quotient rule inside a chain rule.</p>
<p><b>A domain detail.</b> ln(x²) is defined for negative x, but 2 ln x is not. The safe expansion is 2 ln|x|. The derivative is 2/x on both sides.</p>
<h2 id="deep-ln-ex">Worked examples</h2>
<p><b>A. A tangent through the origin.</b> Which tangent to y = ln x passes through (0, 0)? At x = a the slope is 1/a. The line from the origin to the point has slope (ln a)/a. They match when ln a = 1, so a = e and the line is <b>y = x/e</b>.</p>
<p><b>B. A lowest point.</b> y = x² ln x has y′ = 2x ln x + x = x(2 ln x + 1). This is 0 at x = e<sup>−1/2</sup> ≈ <b>0.607</b>, where y = −1/(2e) ≈ −0.184.</p>
<p><b>C. The variable in the base.</b> y = log<sub>x</sub>5 = (ln 5)/(ln x). The top is constant, so y′ = <b>−(ln 5)/(x(ln x)²)</b>.</p>
<p><b>D. A surprise.</b> y = ln(x + √(x² + 1)). The inside has derivative 1 + x/√(x² + 1) = (√(x² + 1) + x)/√(x² + 1). Dividing by the inside cancels almost everything: <b>y′ = 1/√(x² + 1)</b>. You will meet this function again as sinh<sup>−1</sup>x.</p>
<h2 id="deep-ln-sci">Logarithmic scales</h2>
<p><b>E. Sound.</b> The level is L = 10 log<sub>10</sub>(I/I₀) decibels, so dL/dI = 10/(I ln 10) ≈ 4.34/I. A small change in level is about 4.34 times the <i>fractional</i> change in intensity. Raising the intensity by 5% adds only about 0.2 dB, whether the sound is a whisper or a jet.</p>
<p><b>F. Acidity.</b> pH = −log<sub>10</sub>[H⁺], so a small change is −0.434 times the fractional change in [H⁺]. A 5% rise lowers the pH by about <b>0.02</b>.</p>
'''

# ============ 3. inverse trig ============
p = plot(50, 34, 250, 220, (-1.4, 1.4), (-1.8, 1.8), ints(-1, 1), [(-pi / 2, '−π/2'), (0, '0'), (pi / 2, 'π/2')])
s = p.s + para(p, [(math.sin(D(t)), D(t)) for t in range(-90, 91, 2)], TEAL) + tang(p, 0, 0, 1, r=34) + dot(p.X(0), p.Y(0))
for g in (1, -1): s += seg(p.X(g), p.Y(g * pi / 2) - 0, p.X(g), p.Y(g * pi / 2) + g * 44, PINK, 2.4) + dot(p.X(g), p.Y(g * pi / 2), 'dt2')
q = plot(370, 34, 260, 220, (-5, 5), (-1.8, 1.8), ints(-4, 4, 2), [(-pi / 2, '−π/2'), (0, '0'), (pi / 2, 'π/2')])
s += q.s + seg(q.X(-5), q.Y(pi / 2), q.X(5), q.Y(pi / 2), '#94a3b8', 1.4, '5 4') + seg(q.X(-5), q.Y(-pi / 2), q.X(5), q.Y(-pi / 2), '#94a3b8', 1.4, '5 4')
s += gr(q, math.atan, -5, 5, AMB) + tang(q, 0, 0, 1, r=34) + tang(q, 3, math.atan(3), .1, r=34) + dot(q.X(0), q.Y(0), 'dt2') + dot(q.X(3), q.Y(math.atan(3)), 'dt2')
s += tx(175, 22, 'y = arcsin x', 'ti') + tx(500, 22, 'y = arctan x', 'ti') + tx(175, 292, 'slope 1 at 0, vertical at ±1', 'tx') + tx(500, 292, 'slope 1 at 0, 1/10 at x = 3', 'tx')
c1 = fig(s, 660, 308, 'Graph of arcsine with vertical tangents at its two ends, beside the graph of arctangent flattening toward plus and minus pi over 2',
         '<b>Figure 1.</b> The formulas match the pictures: 1/√(1 − x²) blows up at ±1, and 1/(1 + x²) fades toward 0.')
s = seg(60, 230, 330, 230, '#94a3b8', 1.6) + seg(310, 230, 310, 60, '#94a3b8', 1.6, '4 3') + seg(80, 230, 310, 80, SKY, 2.2)
s += '<path d="M132 230 A52 52 0 0 0 %.1f %.1f" style="fill:none;stroke:%s;stroke-width:2"/>' % (80 + 52 * math.cos(math.atan2(150, 230)), 230 - 52 * math.sin(math.atan2(150, 230)), PINK)
s += '<polygon points="302,92 318,92 318,72 310,58 302,72" style="fill:%s;stroke:%s;stroke-width:1.6"/>' % (FA, AMB) + arr(334, 92, 334, 54, AMB)
s += dot(80, 230, 'dt2', 5) + tx(80, 252, 'camera', 'sm') + tx(195, 252, '500 m', 'tx') + tx(320, 160, 'h', 'ti', 'start') + tx(344, 78, '100 m/s', 'tx', 'start') + col(146, 214, 'θ', PINK, 'start', 14)
s += tx(420, 88, 'θ = arctan(h/500)', 'ti', 'start') + tx(420, 124, 'dθ/dh = 500/(500² + h²)', 'tx', 'start') + tx(420, 152, 'At h = 500 m:', 'tx', 'start') + tx(420, 174, 'dθ/dh = 0.001 rad per m', 'tx', 'start') + tx(420, 196, 'dθ/dt = 0.001 · 100', 'tx', 'start') + col(420, 222, '= 0.1 rad/s ≈ 5.7° per second', TEAL, 'start')
c2 = fig(s, 660, 268, 'A camera 500 meters from a launch pad follows a rocket at height h; the viewing angle theta is the inverse tangent of h over 500',
         '<b>Figure 2.</b> Angles measured from distances lead straight to arctan. The camera has to turn fastest at the start, when h = 0.')
T['c1:derivatives-of-inverse-trigonometric-functions'] = f'''
<h2 id="deep-it-pic">Match each formula to its graph</h2>
{c1}
<p>arcsin is steep at the ends for a reason. Near a right angle, sin y hardly changes, so a tiny change in x means a large change in y.</p>
<h2 id="deep-it-scaled">The versions with a number in them</h2>
<p>For a &gt; 0, the chain rule and a little algebra give two forms that you will use often:</p>
<p><b>d/dx[arcsin(x/a)] = 1/√(a² − x²)</b> &nbsp; and &nbsp; <b>d/dx[arctan(x/a)] = a/(a² + x²)</b></p>
<p>Only the second keeps an a on top.</p>
<h2 id="deep-it-use">Where they show up</h2>
{c2}
<h2 id="deep-it-ex">Worked examples</h2>
<p><b>A. The best place to stand.</b> A poster's bottom edge is 1 m above your eyes and its top edge is 4 m above them. From x meters away the poster fills the angle θ = arctan(4/x) − arctan(1/x).</p>
<p>θ′ = −4/(x² + 16) + 1/(x² + 1)</p>
<p>Set it to 0: x² + 16 = 4(x² + 1), so x² = 4 and <b>x = 2 m</b>. There θ = 63.4° − 26.6° = 36.9°. In general the best distance is √(bottom · top).</p>
<p><b>B. Terms that cancel.</b> y = x arcsin x + √(1 − x²).</p>
<p>y′ = arcsin x + x/√(1 − x²) − x/√(1 − x²) = <b>arcsin x</b></p>
<p>So y is an antiderivative of arcsin x.</p>
<p><b>C. Why sec<sup>−1</sup> needs |x|.</b> At x = −2 the formula gives 1/(2√3) ≈ 0.289, a positive slope. The graph of sec<sup>−1</sup> rises on both of its pieces, so a negative slope must be wrong. Some books choose a different range for sec<sup>−1</sup> and then drop the bars. Check which one yours uses.</p>
<p><b>D. Same derivative, same function?</b> y = arctan((1 + x)/(1 − x)) simplifies to y′ = 1/(1 + x²), the derivative of arctan x. So for x &lt; 1 the two differ by a constant. At x = 0 the difference is arctan 1 = <b>π/4</b>.</p>
<p><b>E. An inverse that does not undo.</b> y = arcsin(sin x) has y′ = cos x/|cos x|, which is 1 or −1. At x = 2 the slope is −1. The graph is a zigzag and equals x only between −π/2 and π/2.</p>
<h2 id="deep-it-note">Two ways to write it</h2>
<p>sin<sup>−1</sup>x and arcsin x mean the same thing. If you find yourself reading sin<sup>−1</sup>x as 1/sin x, write arcsin until the habit is gone.</p>
'''

# ============ 4. hyperbolic functions ============
p = plot(50, 22, 300, 270, (-2.6, 2.6), (-4, 5), ints(-2, 2), ints(-4, 4, 2))
ch, sh = math.cosh, math.sinh
k = math.log(8)
s = p.s + gr(p, lambda x: math.exp(x) / 2, -2.6, math.log(10), '#94a3b8', 1.6, '5 4') + gr(p, lambda x: math.exp(-x) / 2, -math.log(10), 2.6, '#94a3b8', 1.6, '2 3')
s += gr(p, ch, -math.acosh(5), math.acosh(5), TEAL) + gr(p, sh, -math.asinh(4), math.asinh(5), AMB) + dot(p.X(0), p.Y(1)) + dot(p.X(0), p.Y(0), 'dt2')
s += col(390, 62, 'cosh x: the sum', TEAL, 'start', 14) + col(390, 88, 'sinh x: the difference', AMB, 'start', 14) + tx(390, 124, 'dashed: ½eˣ', 'tx', 'start') + tx(390, 144, 'dotted: ½e⁻ˣ', 'tx', 'start') + tx(390, 180, 'For large x the dotted part dies', 'tx', 'start') + tx(390, 198, 'out, and cosh x and sinh x are', 'tx', 'start') + tx(390, 216, 'both very close to ½eˣ.', 'tx', 'start')
d1 = fig(s, 660, 320, 'Graphs of cosh x and sinh x together with half e to the x and half e to the minus x',
         '<b>Figure 1.</b> Every hyperbolic function is built from two simple exponentials.')
p = plot(50, 22, 290, 250, (-.4, 3.2), (-1.7, 1.7), ints(0, 3), ints(-1, 1))
t0 = 1.0
pts = [(ch(t0 * i / 40), sh(t0 * i / 40)) for i in range(41)]
s = p.s + '<polygon points="%s" style="fill:%s;stroke:none"/>' % (' '.join('%.1f,%.1f' % (p.X(x), p.Y(y)) for x, y in [(0, 0)] + pts), FP)
s += para(p, [(ch(t), sh(t)) for t in [-1.3 + 2.6 * i / 80 for i in range(81)]], TEAL) + seg(p.X(0), p.Y(0), p.X(ch(t0)), p.Y(sh(t0)), SKY, 1.8)
s += seg(p.X(0), p.Y(0), p.X(1.7), p.Y(1.7), '#94a3b8', 1.3, '5 4') + seg(p.X(0), p.Y(0), p.X(1.7), p.Y(-1.7), '#94a3b8', 1.3, '5 4')
s += dot(p.X(ch(t0)), p.Y(sh(t0)), 'dt2') + tx(p.X(ch(t0)) + 10, p.Y(sh(t0)) + 6, '(cosh t, sinh t)', 'sm', 'start')
s += tx(390, 62, 'x² − y² = 1', 'ti', 'start') + tx(390, 92, 'The point (cosh t, sinh t)', 'tx', 'start') + tx(390, 110, 'moves along the right branch.', 'tx', 'start') + col(390, 146, 'shaded area = t/2', PINK, 'start', 14) + tx(390, 178, 'On the unit circle, the sector for', 'tx', 'start') + tx(390, 196, 'angle t also has area t/2.', 'tx', 'start') + tx(390, 230, 'dashed: the asymptotes y = ±x', 'sm', 'start')
d2 = fig(s, 660, 300, 'The right branch of the hyperbola x squared minus y squared equals 1 with the region between the x-axis, the curve and the line to the point cosh t, sinh t shaded',
         '<b>Figure 2.</b> The number t is not an angle here. It is twice an area, just as it is for a circle.')
T['c1:hyperbolic-functions'] = f'''
<h2 id="deep-hy-build">Built from two exponentials</h2>
{d1}
<p>Any function splits into an even part and an odd part. cosh x is the even part of eˣ and sinh x is its odd part, so <b>eˣ = cosh x + sinh x</b>.</p>
{table([['x', 'cosh x', 'sinh x', 'tanh x'], ['0', '1', '0', '0'], ['1', '1.543', '1.175', '0.762'], ['2', '3.762', '3.627', '0.964'], ['5', '74.210', '74.203', '0.9999']])}
<h2 id="deep-hy-name">Where "hyperbolic" comes from</h2>
{d2}
<h2 id="deep-hy-ln">Exact values at logarithms</h2>
<p>When x is a logarithm the exponentials turn into plain numbers.</p>
<p><b>A.</b> cosh(ln 3) = (3 + 1/3)/2 = <b>5/3</b> and sinh(ln 3) = (3 − 1/3)/2 = <b>4/3</b>. Check: 25/9 − 16/9 = 1 ✓</p>
<h2 id="deep-hy-one">One value gives all six</h2>
<p><b>B.</b> Suppose sinh x = 3/4. Then cosh²x = 1 + 9/16 = 25/16. cosh is always positive, so cosh x = 5/4 with no choice of sign. Then tanh x = 3/5, sech x = 4/5, csch x = 4/3 and coth x = 5/3. Also eˣ = 5/4 + 3/4 = 2, so <b>x = ln 2</b>.</p>
<p>If you are given cosh x instead, you must also be told the sign of x, because cosh is even.</p>
<h2 id="deep-hy-solve">Solving an equation</h2>
<p><b>C.</b> cosh x = 2. Write u = eˣ. Then u + 1/u = 4, so u² − 4u + 1 = 0 and u = 2 ± √3. Both are positive, and they are reciprocals, so <b>x = ±ln(2 + √3) ≈ ±1.317</b>.</p>
<h2 id="deep-hy-id">Proving an identity</h2>
<p><b>D.</b> Show that sinh 2x = 2 sinh x cosh x. Start from the right:</p>
<p>2·(eˣ − e<sup>−x</sup>)/2·(eˣ + e<sup>−x</sup>)/2 = (e<sup>2x</sup> − e<sup>−2x</sup>)/2 = sinh 2x ✓</p>
<p>It is a difference of squares. Every hyperbolic identity can be checked this way, so you never have to trust a remembered sign.</p>
<p><b>E.</b> (cosh x + sinh x)⁵ = (eˣ)⁵ = e<sup>5x</sup> = <b>cosh 5x + sinh 5x</b>.</p>
<h2 id="deep-hy-calc">On a calculator</h2>
<p>Hyperbolic functions have no degree or radian setting, since x is not an angle. Look for a "hyp" key, or type the exponentials yourself.</p>
'''

# ============ 5. derivatives of hyperbolic ============
p = plot(60, 34, 340, 200, (-60, 60), (0, 90), [(-50, '−50'), (0, '0'), (50, '50')], ints(0, 90, 30))
s = p.s + gr(p, lambda x: 50 * ch(x / 50), -50, 50, TEAL) + gr(p, lambda x: 50 + 25 * x * x / 2500, -50, 50, '#94a3b8', 1.6, '5 4')
s += seg(p.X(-50), p.Y(0), p.X(-50), p.Y(50 * ch(1)), AMB, 4) + seg(p.X(50), p.Y(0), p.X(50), p.Y(50 * ch(1)), AMB, 4) + tang(p, 50, 50 * ch(1), sh(1), r=30) + dot(p.X(0), p.Y(50))
s += tx(436, 60, 'y = 50 cosh(x/50)', 'ti', 'start') + tx(436, 86, 'y′ = sinh(x/50)', 'tx', 'start') + tx(436, 122, 'lowest: 50 m', 'tx', 'start') + tx(436, 142, 'at the towers: 77.2 m', 'tx', 'start') + col(436, 176, 'slope there: sinh 1 = 1.175', PINK, 'start') + tx(436, 200, 'an angle of 49.6°', 'tx', 'start') + tx(436, 226, 'dashed: y = 50 + x²/100', 'sm', 'start')
e1_ = fig(s, 660, 266, 'A cable hanging between two towers 100 meters apart, following 50 cosh of x over 50, with a slightly lower parabola dashed',
          '<b>Figure 1.</b> A hanging cable. The parabola that matches it at the bottom falls short near the towers.')
p = plot(60, 22, 330, 220, (0, 16), (0, 60), ints(0, 15, 5), ints(0, 60, 10))
vt, g = 50, 9.8
v = lambda t: vt * math.tanh(g * t / vt)
s = p.s + seg(p.X(0), p.Y(50), p.X(16), p.Y(50), '#94a3b8', 1.5, '5 4') + seg(p.X(0), p.Y(0), p.X(60 / 9.8), p.Y(60), PINK, 2) + gr(p, v, 0, 16, TEAL) + dot(p.X(5), p.Y(v(5)))
s += tx(430, 58, 'v = 50 tanh(9.8t/50)', 'ti', 'start') + tx(430, 84, 'a = 9.8 sech²(9.8t/50)', 'tx', 'start') + tx(430, 120, 'at t = 5 s:', 'tx', 'start') + col(430, 142, 'v = 37.7 m/s, a = 4.2 m/s²', TEAL, 'start') + col(430, 178, 'pink: no air, v = 9.8t', PINK, 'start') + tx(430, 204, 'dashed: top speed 50 m/s', 'sm', 'start') + tx(225, 268, 'time (s)', 'sm') + tx(66, 15, 'speed (m/s)', 'sm', 'start')
e2 = fig(s, 660, 280, 'Speed of a falling body with air drag rising toward 50 meters per second, compared with the straight line for free fall',
         '<b>Figure 2.</b> tanh describes a speed that levels off. Its derivative sech² is the shrinking acceleration.')
T['c1:derivatives-of-hyperbolic-functions'] = f'''
<h2 id="deep-dh-four">Getting the last four from the first two</h2>
<p>You need only (sinh x)′ = cosh x and (cosh x)′ = sinh x. For sech x = 1/cosh x, the reciprocal rule gives −sinh x/cosh²x = <b>−sech x tanh x</b>. In the same way (csch x)′ = −cosh x/sinh²x = −csch x coth x. These minus signs come from the reciprocal rule.</p>
<p>A graph check works too. For x &gt; 0, cosh x rises, so its derivative must be positive. sech x falls, so its derivative must be negative.</p>
<h2 id="deep-dh-cable">A hanging cable</h2>
{e1_}
<p>One identity makes this curve easy to work with. Since y′ = sinh(x/50), <b>1 + (y′)² = cosh²(x/50)</b>, a perfect square. That is why the length of a catenary comes out exactly in Calculus II. Here it is 100 sinh 1 ≈ 117.5 m.</p>
<h2 id="deep-dh-fall">Falling with air drag</h2>
{e2}
<p>Check the ends. At t = 0, sech 0 = 1 and the acceleration is the full 9.8. As t grows, sech² → 0 and the speed stops changing.</p>
<h2 id="deep-dh-ex">Worked examples</h2>
<p><b>A. A lowest point.</b> y = 5 cosh x − 4 sinh x. y′ = 5 sinh x − 4 cosh x = 0 when tanh x = 4/5. Then (eˣ − e<sup>−x</sup>)/(eˣ + e<sup>−x</sup>) = 4/5 gives e<sup>2x</sup> = 9, so <b>x = ln 3</b>. There y = 5·(5/3) − 4·(4/3) = <b>3</b>.</p>
<p><b>B. Trig meets hyperbolic.</b> y = arctan(sinh x). y′ = cosh x/(1 + sinh²x) = cosh x/cosh²x = <b>sech x</b>.</p>
<p><b>C. A half-angle collapse.</b> y = ln(tanh(x/2)), x &gt; 0. y′ = ½sech²(x/2)/tanh(x/2) = 1/(2 sinh(x/2)cosh(x/2)) = <b>csch x</b>, using sinh 2u = 2 sinh u cosh u.</p>
<p><b>D. An initial value problem.</b> Find y with y″ = 4y, y(0) = 3 and y′(0) = 2. Try y = A cosh 2x + B sinh 2x. Differentiating twice brings out 4, as needed. y(0) = A = 3 and y′(0) = 2B = 2, so <b>y = 3 cosh 2x + sinh 2x</b>. Using cosh and sinh makes the conditions at 0 easy, because cosh 0 = 1 and sinh 0 = 0.</p>
<p><b>E. Simplify first.</b> y = cosh(ln x) = (x + 1/x)/2 for x &gt; 0. So y′ = <b>½(1 − 1/x²)</b>.</p>
'''

# ============ 6. inverse hyperbolic ============
s = ''
for ox, f, a, b, xr, yr, xt, yt, name, note, c in ((40, math.asinh, -4, 4, (-4, 4), (-3, 3), ints(-4, 4, 2), ints(-2, 2), 'sinh⁻¹x', 'every x', TEAL), (255, math.acosh, 1, 5, (0, 5), (-3, 3), ints(1, 5, 2), ints(-2, 2), 'cosh⁻¹x', 'x ≥ 1', AMB), (470, math.atanh, -.9950, .9950, (-1.5, 1.5), (-3, 3), ints(-1, 1), ints(-2, 2), 'tanh⁻¹x', '−1 &lt; x &lt; 1', PINK)):
    p = plot(ox, 34, 170, 190, xr, yr, xt, yt)
    s += p.s
    if c == PINK: s += ''.join(seg(p.X(v), 34, p.X(v), 224, '#94a3b8', 1.4, '5 4') for v in (-1, 1))
    s += (para(p, [(ch(3 * (i / 80) * .7642), 3 * (i / 80) * .7642) for i in range(81)], c) if c == AMB else gr(p, f, a, b, c, n=600))
    if c == AMB: s += dot(p.X(1), p.Y(0), 'dt2')
    s += tx(ox + 85, 22, name, 'ti') + tx(ox + 85, 262, note, 'tx')
f1 = fig(s, 660, 276, 'Three graphs: inverse sinh rising slowly for all x, inverse cosh starting at 1, 0, and inverse tanh between vertical asymptotes at minus 1 and 1',
         '<b>Figure 1.</b> The domains are the ranges of sinh, cosh and tanh. Each graph is a mirror image across y = x.')
T['c1:inverse-hyperbolic-functions'] = f'''
<h2 id="deep-ih-pic">The three graphs</h2>
{f1}
<p>cosh<sup>−1</sup> starts with a vertical tangent at x = 1, which is where its derivative 1/√(x² − 1) blows up. sinh<sup>−1</sup> keeps growing like a logarithm. For large x it is close to ln 2x: at x = 10 the two are 2.998 and 2.996.</p>
<h2 id="deep-ih-exact">Turning them into numbers</h2>
{table([['Value', 'Logarithm', 'Answer'], ['sinh<sup>−1</sup>(3/4)', 'ln(3/4 + 5/4)', 'ln 2'], ['cosh<sup>−1</sup>(5/3)', 'ln(5/3 + 4/3)', 'ln 3'], ['tanh<sup>−1</sup>(3/5)', '½ ln((8/5)/(2/5)) = ½ ln 4', 'ln 2']])}
<h2 id="deep-ih-cosh">Deriving cosh<sup>−1</sup>: both roots count</h2>
<p>Set cosh y = x and u = e<sup>y</sup>. This gives u² − 2xu + 1 = 0, so u = x ± √(x² − 1). This time <b>both</b> roots are positive. Their product is 1, so their logarithms are y and −y. The two answers reflect the fact that cosh is even. We keep y ≥ 0, which means the plus sign.</p>
<h2 id="deep-ih-tanh">Deriving tanh<sup>−1</sup></h2>
<p>x = (e<sup>2y</sup> − 1)/(e<sup>2y</sup> + 1). Solve for e<sup>2y</sup>: x·e<sup>2y</sup> + x = e<sup>2y</sup> − 1, so e<sup>2y</sup> = (1 + x)/(1 − x). Take logs and halve.</p>
<p>Now the derivative is quick. y = ½[ln(1 + x) − ln(1 − x)], so y′ = ½[1/(1 + x) + 1/(1 − x)] = <b>1/(1 − x²)</b>.</p>
<h2 id="deep-ih-ex">Worked examples</h2>
<p><b>A. Reaching 90% of top speed.</b> A falling body has v = 50 tanh(9.8t/50). Set tanh(0.196t) = 0.9. Then 0.196t = tanh<sup>−1</sup>(0.9) = ½ ln 19 ≈ 1.472, so <b>t ≈ 7.5 s</b>.</p>
<p><b>B. How far out?</b> A cable follows y = 50 cosh(x/50). It is 75 m high where cosh(x/50) = 1.5, so x = 50 ln(1.5 + √1.25) ≈ <b>48.1 m</b> on either side.</p>
<p><b>C. With a number inside.</b> For a &gt; 0, d/dx[sinh<sup>−1</sup>(x/a)] = (1/a)/√(x²/a² + 1) = <b>1/√(x² + a²)</b>.</p>
<p><b>D. A trig function inside.</b> y = tanh<sup>−1</sup>(sin x). y′ = cos x/(1 − sin²x) = cos x/cos²x = <b>sec x</b>.</p>
<p><b>E. A product.</b> y = x sinh<sup>−1</sup>x − √(x² + 1). y′ = sinh<sup>−1</sup>x + x/√(x² + 1) − x/√(x² + 1) = <b>sinh<sup>−1</sup>x</b>.</p>
<h2 id="deep-ih-trap">Two functions with the derivative 1/(1 − x²)</h2>
<p>coth<sup>−1</sup>x = ½ ln((x + 1)/(x − 1)) also has derivative 1/(1 − x²), but it lives where |x| &gt; 1. So the derivative formula alone does not tell you which function you have. The domain does.</p>
'''

# ============ 7. catalogue ============
s = box(235, 14, 190, 40, FS, SKY) + tx(330, 39, 'What is done last?', 'ti')
for i, (a, b, c, d, e, fl, st) in enumerate((('+ or −', 'term by', 'term', 'eˣ + x³', 'eˣ + 3x²', FT, TEAL), ('×', 'product', 'rule', 'x ln x', 'ln x + 1', FT, TEAL), ('÷', 'quotient', 'rule', 'eˣ/x', 'eˣ(x − 1)/x²', FT, TEAL), ('a function', 'chain', 'rule', 'tan(x²)', '2x sec²(x²)', FA, AMB), ('x in both', 'take ln', 'first', 'xˣ', 'xˣ(ln x + 1)', FP, PINK))):
    x = 14 + 128 * i
    s += arr(330 + (i - 2) * 34, 56, x + 60, 88, '#94a3b8', 1.8, 8) + box(x, 92, 120, 84, fl, st) + tx(x + 60, 114, a, 'ti') + tx(x + 60, 138, b, 'tx') + tx(x + 60, 156, c, 'tx') + tx(x + 60, 200, d, 'ti') + tx(x + 60, 222, e, 'sm')
g1 = fig(s, 660, 240, 'A flow chart from the question what is done last to five branches: sum, product, quotient, function of a function, and variable base with variable exponent',
         '<b>Figure 1.</b> One question picks the first rule. Ask it again for each piece that is left.')
T['c1:catalogue-of-derivative-rules'] = f'''
<h2 id="deep-ct-flow">Choosing the first rule</h2>
{g1}
<h2 id="deep-ct-few">How little you really have to memorize</h2>
<p>Four facts produce every row on this page: <b>xⁿ, eˣ, sin x</b> and the <b>chain rule</b> (with products).</p>
<ul><li>cos x is sin(π/2 − x), so the chain rule gives −sin x.</li><li>tan, cot, sec and csc are quotients of sin and cos.</li><li>The logarithm and the inverse trig functions come from the inverse rule.</li><li>bˣ is e<sup>x ln b</sup>.</li><li>The hyperbolic functions are sums of exponentials.</li></ul>
<p>If a row slips your mind on a test, rebuild it. Each one takes about a minute.</p>
<h2 id="deep-ct-mix">Ten mixed problems</h2>
<p>Cover the right side. Name the first rule, then differentiate.</p>
{table([['Function', 'First rule', 'Derivative'], ['x²e<sup>−x</sup>', 'product', 'xe<sup>−x</sup>(2 − x)'], ['ln(sin x)', 'chain', 'cot x'], ['arctan(ln x)', 'chain', '1/(x(1 + (ln x)²))'], ['5<sup>√x</sup>', 'chain', '5<sup>√x</sup> ln 5/(2√x)'], ['(cosh x)/x', 'quotient', '(x sinh x − cosh x)/x²'], ['√(1 + e<sup>2x</sup>)', 'chain', 'e<sup>2x</sup>/√(1 + e<sup>2x</sup>)'], ['x<sup>cos x</sup>', 'take ln', 'x<sup>cos x</sup>((cos x)/x − sin x ln x)'], ['sec³(2x)', 'chain, twice', '6 sec³(2x) tan(2x)'], ['e² + π²', 'constants', '0'], ['arcsin(e<sup>−x</sup>)', 'chain', '−e<sup>−x</sup>/√(1 − e<sup>−2x</sup>)']])}
<h2 id="deep-ct-check">Three quick checks on any answer</h2>
<ol><li><b>Numbers.</b> Compare f′(1) with (f(1.001) − f(0.999))/0.002.</li><li><b>Sign.</b> Where the graph rises, f′ must be positive.</li><li><b>Symmetry.</b> The derivative of an even function is odd, and the derivative of an odd function is even. If y = x² cosh x is even, y′ = 2x cosh x + x² sinh x must be odd, and it is.</li></ol>
'''

# ============ unit page ============
T['c1:05-derivatives-of-transcendental-functions'] = '''
<h2 id="deep-unit">How to study this unit</h2>
<ol><li>Learn the topics in pairs: exponentials with logarithms, inverse trig with its triangles, and hyperbolic functions with their inverses.</li><li>For each formula, write down one graph fact that supports it. For example, arctan x is steepest at 0, and 1/(1 + x²) is largest at 0.</li><li>Derive the arcsin, arctan and tanh<sup>−1</sup> formulas once a day until each takes under two minutes.</li><li>Finish with the ten mixed problems in <a class="cm-l" data-p="c1:catalogue-of-derivative-rules">Catalogue of Derivative Rules</a>.</li></ol>
<h2 id="deep-unit-pairs">Look-alikes side by side</h2>
<div class="cm-tw"><table><thead><tr><th>Derivative</th><th>Comes from</th><th>Where</th></tr></thead><tbody><tr><td>1/√(1 − x²)</td><td>arcsin x</td><td>−1 &lt; x &lt; 1</td></tr><tr><td>1/√(x² + 1)</td><td>sinh<sup>−1</sup>x</td><td>every x</td></tr><tr><td>1/√(x² − 1)</td><td>cosh<sup>−1</sup>x</td><td>x &gt; 1</td></tr><tr><td>1/(1 + x²)</td><td>arctan x</td><td>every x</td></tr><tr><td>1/(1 − x²)</td><td>tanh<sup>−1</sup>x</td><td>−1 &lt; x &lt; 1</td></tr><tr><td>1/x</td><td>ln|x|</td><td>x ≠ 0</td></tr></tbody></table></div>
<p>You will read this table from left to right when you integrate, so learn it in both directions now.</p>
<h2 id="deep-unit-check">Check yourself</h2>
<p><b>1.</b> Slope of y = e<sup>−3x</sup>cos 2x at x = 0. &nbsp; <b>2.</b> Slope of y = log<sub>2</sub>(x² + 1) at x = 1. &nbsp; <b>3.</b> Slope of y = arctan 3x at x = 1/3. &nbsp; <b>4.</b> Solve tanh x = 1/2. &nbsp; <b>5.</b> Where is y = x − ln x level? &nbsp; <b>6.</b> y = ln(cosh 2x), find y′.</p>
<p><b>Answers:</b> −3; 1/ln 2 ≈ 1.44; 3/2; ½ ln 3 ≈ 0.549; x = 1; 2 tanh 2x.</p>
'''
write('c1u5.json', T)
