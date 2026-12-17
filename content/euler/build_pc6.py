# builds pc6.json: long-form "in depth" sections for Euler, Pre-Calculus unit 6 (Graphs of Trigonometric Functions). Run from this folder.
import json, math
from pc_helpers import *

T = {}
pi = math.pi
D = math.radians


def L(x1, y1, x2, y2, cls='c1'):
    return '<line class="%s" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (cls, x1, y1, x2, y2)


def tx(x, y, s, cls='tx', a='middle'):
    return '<text class="%s" x="%.1f" y="%.1f" text-anchor="%s">%s</text>' % (cls, x, y, a, s)


def piplot(ox, oy, w, h, xr, yr, xticks, yt=None):
    """Plot with x ticks at multiples of pi: xticks is a list of (value, label)"""
    p = Plot(ox, oy, w, h, xr, yr, True, None, yt)
    for v, lab in xticks:
        p.s += '<line class="gr" x1="%.1f" y1="%d" x2="%.1f" y2="%d"/>' % (p.X(v), oy, p.X(v), oy + h)
        p.s += '<text class="sm" x="%.1f" y="%d" text-anchor="middle">%s</text>' % (p.X(v), oy + h + 13, lab)
    return p


PI_T = [(0, '0'), (pi / 2, 'π/2'), (pi, 'π'), (3 * pi / 2, '3π/2'), (2 * pi, '2π')]
sec = lambda x: 1 / math.cos(x)
csc = lambda x: 1 / math.sin(x)
cot = lambda x: math.cos(x) / math.sin(x)

# ============ Topic 1: graphing sine and cosine ============
s = ''
cx, cy, R = 90, 130, 50
s += L(cx - R - 12, cy, cx + R + 12, cy, 'ax') + L(cx, cy - R - 12, cx, cy + R + 12, 'ax') + '<circle class="ci" cx="%d" cy="%d" r="%d"/>' % (cx, cy, R)
p = piplot(200, 70, 430, 120, (0, 2 * pi), (-1.2, 1.2), PI_T, [-1, 0, 1])
p.curve(math.sin, 0, 2 * pi, 160, 'c1')
for a in (30, 90, 150, 210, 300):
    th = D(a)
    px, py = cx + R * math.cos(th), cy - R * math.sin(th)
    s += '<circle class="dt2" cx="%.1f" cy="%.1f" r="3"/>' % (px, py)
    s += L(px, py, p.X(th), py, 'gh')
    p.pt(th, math.sin(th), 'dt2', 3)
s += tx(cx, 30, 'unit circle', 'ti') + tx(415, 30, 'height of the point against the angle: y = sin x', 'ti')
s += p.s
f1 = fig(s, 660, 230, 'The unit circle on the left with five points whose heights are carried across by dashed lines to the graph of y equals sine x on the right',
         '<b>Figure 1.</b> Unwrapping the unit circle. As the angle x grows, the point (cos x, sin x) goes round the circle; its height is sin x. Plotting that height against x, one turn gives one full wave, and the next turn repeats it.')
s = ''
p = piplot(50, 40, 580, 160, (-0.2, 2 * pi + 0.2), (-1.3, 1.3), PI_T, [-1, 0, 1])
p.curve(math.sin, -0.2, 2 * pi + 0.2, 200, 'c1').curve(math.cos, -0.2, 2 * pi + 0.2, 200, 'c3')
for k in range(5):
    x = k * pi / 2
    p.pt(x, math.sin(x), 'dt', 4).pt(x, math.cos(x), 'dt2', 4)
p.txt(p.X(pi / 2), p.Y(1) - 8, 'y = sin x', 'tx').txt(p.X(2 * pi) - 8, p.Y(1) - 8, 'y = cos x', 'tx', 'end')
s += p.s
f2 = fig(s, 660, 230, 'The graphs of sine and cosine from 0 to 2 pi with their five key points marked',
         '<b>Figure 2.</b> Sine (teal) and cosine (pink) over one period, with the five key points of each: zero, maximum, zero, minimum, zero for sine; maximum, zero, minimum, zero, maximum for cosine. The cosine curve is the sine curve shifted π/2 to the left.')
T['pc:graphing-sine-and-cosine'] = f'''
<h2 id="deep-unwrap">From the circle to the wave</h2>
<p>Unit 4 defined sin x as the height of the point at angle x on the unit circle, and cos x as its horizontal position. A graph of y = sin x simply records that height as the angle grows (Figure 1). Starting at x = 0 the point is on the positive x axis, at height 0. As it moves counterclockwise the height rises to 1 at x = π/2, falls back to 0 at π, reaches −1 at 3π/2 and returns to 0 at 2π, where the point is back where it started. After that everything repeats, because angles that differ by 2π are the same point.</p>
{f1}
<p>The graph of y = cos x is built the same way from the horizontal coordinate. It starts at 1, drops to 0 at π/2, −1 at π, 0 at 3π/2 and back to 1 at 2π. The two curves have exactly the same shape. Cosine is sine shifted π/2 to the left: <b>cos x = sin(x + π/2)</b>. Shapes like these, smooth repeating waves, are called <b>sinusoids</b>.</p>
<h2 id="deep-keypts">The five key points</h2>
<p>To sketch a sinusoid by hand, divide one period into four equal parts and plot the five points at the ends of the quarters (Figure 2). For y = sin x on [0, 2π] they are (0, 0), (π/2, 1), (π, 0), (3π/2, −1), (2π, 0): zero, top, zero, bottom, zero. For y = cos x they are (0, 1), (π/2, 0), (π, −1), (3π/2, 0), (2π, 1): top, zero, bottom, zero, top. Join them with a smooth curve that is rounded at the peaks and steepest where it crosses the middle. A common mistake is to join the points with straight lines and draw a zigzag.</p>
{f2}
<p>Everything else in this unit is a transformation of these two pictures. Stretching changes the height and width, shifting moves them, and the key-point method carries over unchanged: find the new period, cut it into quarters, and place the five points.</p>
<h2 id="deep-sincos-ex">More worked examples</h2>
<p><b>A.</b> Where is sin x = 0? At the start, middle and end of every period: x = kπ for every integer k. Where is it largest? At x = π/2 + 2kπ, where it equals 1.</p>
<p><b>B.</b> Where does cos x reach its minimum on [0, 4π]? At x = π and x = 3π, where cos x = −1.</p>
<p><b>C.</b> Without a calculator, is sin 2 positive or negative? 2 radians is between π/2 ≈ 1.57 and π ≈ 3.14, the second quarter of the period, where the sine curve is above the axis and falling: sin 2 is <b>positive</b> (about 0.91).</p>
<p><b>D.</b> Both functions are bounded, −1 ≤ sin x ≤ 1 and −1 ≤ cos x ≤ 1, and both have period 2π. Sine is odd (its graph is symmetric about the origin); cosine is even (symmetric about the y axis).</p>
'''

# ============ Topic 2: amplitude, period, midline ============
s = ''
p = piplot(50, 30, 580, 190, (-0.1, 2 * pi + 0.1), (-2.6, 4.6), PI_T, [-2, -1, 0, 1, 2, 3, 4])
p.line(-0.1, 1, 2 * pi + 0.1, 1, 'gh')
p.curve(lambda x: 3 * math.sin(2 * x) + 1, -0.1, 2 * pi + 0.1, 240, 'c1')
p.curve(math.sin, -0.1, 2 * pi + 0.1, 200, 'gh')
x0, x1 = p.X(pi / 4), p.Y(4)
s += p.s + '<line class="c2" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (p.X(pi / 4), p.Y(1), p.X(pi / 4), p.Y(4))
s += tx(p.X(pi / 4) + 6, (p.Y(1) + p.Y(4)) / 2, 'amplitude 3', 'sm', 'start')
s += '<line class="c3" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (p.X(pi / 4), p.Y(4.3), p.X(5 * pi / 4), p.Y(4.3)) + tx((p.X(pi / 4) + p.X(5 * pi / 4)) / 2, p.Y(4.3) - 6, 'period π (peak to peak)', 'sm')
s += tx(p.X(2 * pi) - 4, p.Y(1) - 6, 'midline y = 1', 'sm', 'end') + tx(p.X(pi) + 10, p.Y(-2.2), 'y = sin x (dashed)', 'sm', 'start')
f3 = fig(s, 660, 250, 'The graph of y equals 3 sine 2x plus 1 with its midline at y equals 1, amplitude 3 and period pi marked, compared with y equals sine x',
         '<b>Figure 3.</b> y = 3 sin 2x + 1. The midline moves up to y = 1, the wave reaches 3 above and 3 below it (from −2 to 4), and the factor 2 squeezes two full cycles into 2π, so the period is π.')
T['pc:amplitude-period-and-midline'] = f'''
<h2 id="deep-apm">Three numbers describe the shape</h2>
<p>Most sinusoids in applications are not the plain sin x. Tides rise and fall about a mean level, a spring oscillates with some reach and some rhythm, and daylight hours swing around twelve with a one-year cycle. All of these fit the form</p>
<p style="text-align:center">y = A sin(Bx) + D &nbsp;&nbsp; or &nbsp;&nbsp; y = A cos(Bx) + D</p>
<p>and each constant controls one visible feature (Figure 3):</p>
<ul>
<li><b>Midline y = D.</b> The horizontal line the wave oscillates around, halfway between its highest and lowest values: D = (max + min)/2.</li>
<li><b>Amplitude |A|.</b> The distance from the midline to a peak: |A| = (max − min)/2. The range is [D − |A|, D + |A|]. If A is negative the graph is also reflected across the midline, so a sine starts by going <b>down</b> and a cosine starts at a <b>minimum</b>.</li>
<li><b>Period 2π/|B|.</b> B counts how many cycles fit into 2π. B = 2 means two cycles, so each takes π; B = 1/2 means half a cycle, so a full one takes 4π. A bigger B squeezes the graph horizontally.</li>
</ul>
{f3}
<p>To sketch, draw the midline, mark the levels D ± |A|, find the period, cut it into four equal steps of (period)/4, and place the five key points at the new heights. For a sine they go midline, top, midline, bottom, midline (reversed if A &lt; 0); for a cosine, top, midline, bottom, midline, top.</p>
<p>The <b>frequency</b> is the number of cycles per unit of x, 1/period = |B|/2π. In physics the same form appears with the angular frequency ω in place of B: y = A sin(ωt), period 2π/ω.</p>
<h2 id="deep-apm-ex">More worked examples</h2>
<p><b>A.</b> y = −2 cos 3x. Amplitude 2, period 2π/3, midline y = 0. Because A &lt; 0 the graph starts at its minimum −2 at x = 0, crosses the midline at π/6, peaks at 2 when x = π/3, and is back at −2 at x = 2π/3.</p>
<p><b>B.</b> y = 4 sin(x/2) − 1. Amplitude 4, period 2π/(1/2) = 4π, midline y = −1, range [−5, 3].</p>
<p><b>C.</b> A quantity has a maximum of 10 at t = 0 and the next minimum of 2 at t = 6. Midline D = (10 + 2)/2 = 6, amplitude (10 − 2)/2 = 4. Max to min is half a period, so the period is 12 and B = 2π/12 = π/6. Starting at a maximum suggests cosine: <b>y = 4 cos(πt/6) + 6</b>.</p>
<p><b>D.</b> Read the graph in Figure 3 backwards: highest 4, lowest −2, so D = 1 and |A| = 3; peaks at π/4 and 5π/4, so the period is π and B = 2. Rising through the midline at x = 0 means sine with A &gt; 0: y = 3 sin 2x + 1.</p>
'''

# ============ Topic 3: phase shift and vertical shift ============
s = ''
p = piplot(50, 30, 580, 170, (-0.3, 2 * pi + 0.3), (-1.4, 1.4), PI_T + [(pi / 4, 'π/4')], [-1, 0, 1])
p.curve(lambda x: math.sin(2 * x), -0.3, 2 * pi + 0.3, 240, 'gh')
p.curve(lambda x: math.sin(2 * x - pi / 2), -0.3, 2 * pi + 0.3, 240, 'c1')
p.pt(0, 0, 'dt2', 4).pt(pi / 4, 0, 'dt', 4)
s += p.s + '<line class="arr" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/><polygon class="arh" points="%.1f,%.1f %.1f,%.1f %.1f,%.1f"/>' % (p.X(0) + 4, p.Y(0) + 22, p.X(pi / 4) - 8, p.Y(0) + 22, p.X(pi / 4), p.Y(0) + 22, p.X(pi / 4) - 8, p.Y(0) + 18, p.X(pi / 4) - 8, p.Y(0) + 26)
s += tx(p.X(pi / 8), p.Y(0) + 38, 'shift π/4', 'sm')
s += tx(p.X(3 * pi / 2), p.Y(1.25), 'y = sin(2x − π/2) = sin 2(x − π/4)', 'tx') + tx(p.X(pi / 2) - 30, p.Y(1.25), 'y = sin 2x (dashed)', 'sm')
f4 = fig(s, 660, 240, 'The graph of y equals sine 2x dashed and the graph of y equals sine of 2x minus pi over 2, which is the same wave moved pi over 4 to the right',
         '<b>Figure 4.</b> Factor B out of the bracket before reading the shift. sin(2x − π/2) = sin 2(x − π/4): the wave y = sin 2x moved π/4 to the right, not π/2. Its cycle now starts at x = π/4 instead of 0.')
T['pc:phase-shift-and-vertical-shift'] = f'''
<h2 id="deep-shift">Sliding the wave</h2>
<p>The full sinusoidal model has four constants:</p>
<p style="text-align:center">y = A sin(B(x − C)) + D</p>
<p>A, B and D set the amplitude, period and midline as before. <b>C</b> is the <b>phase shift</b>: the whole graph of y = A sin(Bx) + D slides C units to the right (left if C is negative). It is the same rule as for any function, f(x − C) is f moved right by C, and the same "minus means right" surprise applies. <b>D</b> is the <b>vertical shift</b>, which moves the midline.</p>
<p>The trap is the form most equations come in, y = A sin(Bx − c) + D. The phase shift is <b>not</b> c: factor B out first, Bx − c = B(x − c/B), so the shift is <b>c/B</b> (Figure 4). The same factoring gives the new starting point of a cycle: solve Bx − c = 0.</p>
{f4}
<p>A practical way to sketch: the "inside" Bx − c runs over one cycle when it goes from 0 to 2π. Solving Bx − c = 0 and Bx − c = 2π gives the start and end of a cycle on the x axis; cut that interval into quarters and place the five key points, raised or lowered by D and stretched by A.</p>
<p>Because cos x = sin(x + π/2), any sinusoid can be written with either function; only the phase shift changes. Choose whichever makes the shift simplest: a cosine if the data start at a peak, a sine if they start on the midline going up, and −cos if they start at a trough.</p>
<h2 id="deep-shift-ex">More worked examples</h2>
<p><b>A.</b> y = sin(2x − π/2). Factor: sin 2(x − π/4). Period π, shift <b>π/4 right</b>. One cycle runs from π/4 to 5π/4, with key points every π/4.</p>
<p><b>B.</b> y = 3 cos(x + π/3) − 2. Here B = 1 and x + π/3 = x − (−π/3): shift <b>π/3 left</b>, midline y = −2, amplitude 3, range [−5, 1]. The first maximum is at x = −π/3.</p>
<p><b>C.</b> A Ferris wheel of radius 20 m has its centre 22 m above the ground and turns once every 4 minutes. A rider boards at the bottom at t = 0. Midline 22, amplitude 20, period 4 so B = 2π/4 = π/2, and starting at a trough means −cos: <b>h(t) = 22 − 20 cos(πt/2)</b>. Check: h(0) = 2 m (the boarding platform), h(2) = 42 m (the top).</p>
<p><b>D.</b> Write y = 2 sin(3x + π) in shifted form: 3x + π = 3(x + π/3), so the graph is y = 2 sin 3x moved π/3 to the left. Since sin(θ + π) = −sin θ, it is also y = −2 sin 3x: a shift of half a period is the same as a reflection.</p>
'''

# ============ Topic 4: tangent and cotangent ============
s = ''
TK = [(-pi, '−π'), (-pi / 2, '−π/2'), (0, '0'), (pi / 2, 'π/2'), (pi, 'π')]
for k, (fn, name, asym, cls) in enumerate(((math.tan, 'y = tan x', (-pi / 2, pi / 2), 'c1'), (cot, 'y = cot x', (-pi, 0, pi), 'c3'))):
    p = piplot(40 + k * 320, 40, 270, 170, (-pi - 0.05, pi + 0.05), (-4, 4), TK, [-2, 0, 2] if k == 0 else None)
    for a in asym:
        p.line(a, -4, a, 4, 'gh')
    pts = sorted(set([-pi - 0.05] + list(asym) + [pi + 0.05]))
    for a, b in zip(pts, pts[1:]):
        p.curve(fn, a + 0.02, b - 0.02, 160, cls)
    s += p.s + tx(175 + k * 320, 26, name, 'ti')
f5 = fig(s, 660, 240, 'Graphs of tangent and cotangent from minus pi to pi with their vertical asymptotes dashed',
         '<b>Figure 5.</b> Left: tan x rises through each branch, crosses zero at x = kπ, and has asymptotes at x = π/2 + kπ. Right: cot x falls through each branch, crosses zero at x = π/2 + kπ, and has asymptotes at x = kπ. Both have period π.')
T['pc:graphing-tangent-and-cotangent'] = f'''
<h2 id="deep-tan">Why tangent looks so different</h2>
<p>tan x = sin x / cos x is a ratio, and wherever the denominator cos x is zero (x = π/2 + kπ) the ratio blows up. Near those values the graph shoots off to +∞ on one side and −∞ on the other: these are <b>vertical asymptotes</b>. Between them, tan x takes every real value exactly once, rising from −∞ to +∞ and crossing zero where sin x = 0 (Figure 5). On the unit circle, tan x is the slope of the terminal side, which is why it climbs without bound as the side approaches vertical.</p>
<p>The branches repeat every <b>π</b>, not 2π: going half a turn round the circle flips the signs of both sine and cosine, and their ratio is unchanged. Each branch passes through (π/4, 1) and (−π/4, −1) relative to its centre, which gives two handy guide points.</p>
{f5}
<h2 id="deep-cot">Cotangent</h2>
<p>cot x = cos x / sin x = 1/tan x has its asymptotes where sin x = 0 (x = kπ) and its zeros where cos x = 0 (x = π/2 + kπ). Each branch <b>falls</b> from +∞ to −∞, so cotangent is decreasing on each interval where it is defined. Period π again.</p>
<h2 id="deep-tan-tr">Transformations</h2>
<p>For y = A tan(B(x − C)) + D, the <b>period is π/|B|</b> (not 2π/|B|), there is no amplitude because the graph is unbounded, and A stretches the branch vertically (the guide points move to heights ±A). Asymptotes come from setting the inside equal to ±π/2: they bound one branch, and the centre of that branch is where the inside is 0.</p>
<h2 id="deep-tan-ex">More worked examples</h2>
<p><b>A.</b> y = 2 tan(x/2). Period π/(1/2) = 2π. One branch: −π/2 &lt; x/2 &lt; π/2, so asymptotes at x = ±π. Guide points: x/2 = π/4 at x = π/2, where y = 2; and (−π/2, −2).</p>
<p><b>B.</b> y = tan(x − π/4). The branch shifts π/4 right: asymptotes at x = −π/4 and 3π/4, zero at π/4.</p>
<p><b>C.</b> y = −cot 2x. Period π/2, asymptotes at x = kπ/2, zeros at x = π/4 + kπ/2. The minus sign makes each branch rise instead of fall.</p>
<p><b>D.</b> On which intervals is tan x positive? Where sin and cos have the same sign: (0, π/2), (π, 3π/2), and so on, the first half of each branch to the right of a zero.</p>
'''

# ============ Topic 5: secant and cosecant ============
s = ''
for k, (fn, part, name, cls) in enumerate(((sec, math.cos, 'y = sec x  (from y = cos x)', 'c1'), (csc, math.sin, 'y = csc x  (from y = sin x)', 'c3'))):
    p = piplot(40 + k * 320, 40, 270, 170, (-0.1, 2 * pi + 0.1), (-4, 4), PI_T, [-1, 0, 1] if k == 0 else None)
    zeros = [pi / 2, 3 * pi / 2] if k == 0 else [0, pi, 2 * pi]
    for a in zeros:
        p.line(a, -4, a, 4, 'gh')
    p.curve(part, -0.1, 2 * pi + 0.1, 160, 'gh')
    pts = sorted(set([-0.1] + zeros + [2 * pi + 0.1]))
    for a, b in zip(pts, pts[1:]):
        if b - a > 0.05:
            p.curve(fn, a + 0.02, b - 0.02, 160, cls)
    s += p.s + tx(175 + k * 320, 26, name, 'ti')
f6 = fig(s, 660, 240, 'Graphs of secant and cosecant over 0 to 2 pi, each drawn with its partner cosine or sine dashed, showing U shaped branches touching the partner at its peaks and asymptotes at its zeros',
         '<b>Figure 6.</b> Draw the partner first (dashed). Where it is 0, the reciprocal has an asymptote; where it is ±1, the reciprocal touches it; elsewhere the reciprocal is farther from the axis than the partner, so its branches are U shapes opening away from the midline.')
T['pc:graphing-secant-and-cosecant'] = f'''
<h2 id="deep-sec">Graph the partner, then take reciprocals</h2>
<p>sec x = 1/cos x and csc x = 1/sin x are easiest to draw from the curves they are reciprocals of (Figure 6). Sketch the partner lightly, then apply three rules:</p>
<ul>
<li><b>Zeros of the partner become vertical asymptotes.</b> sec x has asymptotes where cos x = 0, at x = π/2 + kπ; csc x where sin x = 0, at x = kπ.</li>
<li><b>Peaks and troughs of the partner are shared.</b> Where the partner is 1, the reciprocal is 1; where it is −1, the reciprocal is −1. These are the turning points of the U-shaped branches.</li>
<li><b>Small becomes large.</b> When the partner is a small positive number, the reciprocal is a large positive number, and the same with negatives, so each branch curves away from the axis toward the asymptotes.</li>
</ul>
{f6}
<p>The result is a row of U shapes: opening upward above each crest of the partner, downward below each trough. Since |cos x| ≤ 1, |sec x| = 1/|cos x| ≥ 1, so the graphs never enter the band −1 &lt; y &lt; 1. That is the gap in the range: (−∞, −1] ∪ [1, ∞). Both functions have period 2π, the same as their partners.</p>
<h2 id="deep-sec-tr">Transformations</h2>
<p>For y = A sec(B(x − C)) + D, transform the partner y = A cos(B(x − C)) + D first, then draw the reciprocal branches from it: asymptotes where the partner crosses its midline, U-turns at its maxima and minima. A becomes the distance from the midline to the vertex of each U, and the range becomes (−∞, D − |A|] ∪ [D + |A|, ∞).</p>
<h2 id="deep-sec-ex">More worked examples</h2>
<p><b>A.</b> y = 2 sec x. Partner y = 2 cos x. Local minimum 2 at x = 0 (a U opening up), local maximum −2 at x = π (a U opening down), asymptotes at π/2 + kπ. Range (−∞, −2] ∪ [2, ∞).</p>
<p><b>B.</b> y = csc 2x. Partner sin 2x has period π and zeros at kπ/2, so the asymptotes are at <b>x = kπ/2</b>. U-turns at x = π/4 (value 1) and 3π/4 (value −1).</p>
<p><b>C.</b> y = sec x + 1. The U shapes move up 1: their vertices are at y = 2 and y = 0, and the range is (−∞, 0] ∪ [2, ∞).</p>
<p><b>D.</b> Solve sec x = 0.5. Impossible: secant never lies strictly between −1 and 1. Equivalently, cos x = 2 has no solution.</p>
'''

U = '''
<h2 id="deep-unit">How to use this unit</h2>
<p>Unit 6 turns the six trigonometric functions into pictures. It starts with the sine and cosine waves, learns to stretch and slide them to fit real data, and finishes with the four functions whose graphs have asymptotes. Each topic opens with a full explanation with figures, followed by the reference summary, worked examples, common mistakes and a flashcard deck. Work through them in order.</p>
<ol>
<li><b>Graphing Sine and Cosine.</b> Unwrapping the unit circle, the five key points, the shared shape.</li>
<li><b>Amplitude, Period and Midline.</b> y = A sin Bx + D: reading and setting the height, width and centre line of a wave.</li>
<li><b>Phase Shift and Vertical Shift.</b> y = A sin(B(x − C)) + D, factoring out B, writing models from data.</li>
<li><b>Graphing Tangent and Cotangent.</b> Asymptotes, period π, guide points.</li>
<li><b>Graphing Secant and Cosecant.</b> Drawing from the partner curve, the gap in the range.</li>
</ol>
<p><b>What to be able to do when you finish.</b> Sketch any sinusoid from its equation using five key points; read amplitude, period, midline and phase shift from a graph or a description and write the equation; and sketch tan, cot, sec and csc with their asymptotes.</p>
<p>A word on how it connects: Unit 7 restricts these graphs to one branch to define the inverse functions, and in calculus the slopes of these waves give the derivatives sin′ = cos and cos′ = −sin.</p>
<div class="cm-meta"><button onclick="openPractice((secById('PC 6') || {}).g, 'PC 6')">Practice unit 6</button></div>
'''

pages = {k: v for k, v in T.items()}
pages['pc:06-graphs-of-trigonometric-functions'] = U
json.dump(pages, open('pc6.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print({k: len(v.split()) for k, v in pages.items()})
