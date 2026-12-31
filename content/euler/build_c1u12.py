# builds c1u12.json: long-form "in depth" sections for Euler, Calculus I unit 12 (optional: Precise Limits and Rates in the Sciences). Run from this folder.
from c1_fig import *

T = {}
LIM = lambda a: 'lim<sub>x→%s</sub>' % a

# ============ 1. epsilon-delta ============
p = plot(50, 24, 340, 210, (0, 8), (0, 3.2), [(0, '0'), (2.25, '2.25'), (4, '4'), (6.25, '6.25')], [(0, '0'), (1.5, '1.5'), (2, '2'), (2.5, '2.5')])
s = p.s + rect(p.X(0), p.Y(2.5), p.w, p.Y(1.5) - p.Y(2.5), FA) + band(p, 2.25, 5.75, FT) + sg(p, 0, 1.5, 8, 1.5, AMB, 1.6, '5 4') + sg(p, 0, 2.5, 8, 2.5, AMB, 1.6, '5 4')
s += gr(p, math.sqrt, 0, 8, SKY) + pt(p, 4, 2) + pt(p, 2.25, 1.5, 'dt', 3) + pt(p, 6.25, 2.5, 'dt', 3)
s += arr(p.X(4), p.Y(.35), p.X(2.25) + 2, p.Y(.35), TEAL, 1.8, 7) + arr(p.X(4), p.Y(.35), p.X(5.75) - 2, p.Y(.35), TEAL, 1.8, 7) + col(p.X(3.1), p.Y(.48), 'δ', TEAL, 'middle', 14) + col(p.X(4.9), p.Y(.48), 'δ', TEAL, 'middle', 14)
s += note(424, 56, ['!√x near 4, with ε = 0.5', '', '#ayellow: the target, 2 ± 0.5', '', 'The curve stays in it', 'from x = 2.25 to 6.25.', '', 'Room: 1.75 left, 2.25 right', '#ttake the smaller: δ = 1.75'])
a1 = fig(s, 660, 262, 'Root x near 4 with a horizontal target band around 2 and the vertical window that keeps the curve inside it',
         '<b>Figure 1.</b> The window must be symmetric about a, so the tighter side decides.')
p = plot(50, 24, 340, 190, (-2, 2), (-1.7, 1.7), ints(-2, 2), ints(-1, 1))
s = p.s + rect(p.X(-2), p.Y(1.5), p.w, p.Y(.5) - p.Y(1.5), FA) + sg(p, -2, 1.5, 2, 1.5, AMB, 1.6, '5 4') + sg(p, -2, .5, 2, .5, AMB, 1.6, '5 4') + band(p, -.5, .5, FT)
s += sg(p, -2, -1, 0, -1, SKY, 2.8) + sg(p, 0, 1, 2, 1, SKY, 2.8) + hole(p.X(0), p.Y(-1), SKY) + hole(p.X(0), p.Y(1), SKY) + sg(p, -.5, -1, 0, -1, PINK, 4) + hole(p.X(0), p.Y(-1), PINK)
s += note(424, 62, ['!|x|/x near 0', '', '#aclaim: the limit is 1', '#atarget 1 ± ½', '', '#pEvery window around 0', '#pincludes points at height −1.', '', 'No δ can work, so', 'the limit is not 1.'])
a2 = fig(s, 660, 246, 'A step function with a target band around 1 that misses the left half of the graph',
         '<b>Figure 2.</b> How a limit fails. One bad ε is enough.')
T['c1:the-precise-definition-of-a-limit'] = f'''
<h2 id="deep-ed-game">A game for two players</h2>
<p>The first player picks a tolerance ε. The second must answer with a δ. The limit exists if the second player can <b>always</b> answer, however small ε is.</p>
{a1}
<p>A machinist thinks the same way. The customer says how accurate the part must be (ε). The machinist decides how carefully to set the machine (δ).</p>
<h2 id="deep-ed-fail">When there is no answer</h2>
{a2}
<p>The same picture rules out every other candidate L. The values 1 and −1 are 2 apart, so no band of half-width ½ holds both.</p>
<h2 id="deep-ed-ex">Worked examples</h2>
<p><b>A. A root.</b> Prove {LIM('4')} √x = 2.</p>
<p>1. |√x − 2| = |x − 4|/(√x + 2) ≤ |x − 4|/2<br>2. That is under ε when |x − 4| &lt; 2ε.<br>3. The root also needs x ≥ 0, so stay within 4.<br>4. Take <b>δ = min(4, 2ε)</b>.</p>
<p><b>B. A reciprocal.</b> Prove {LIM('2')} 1/x = 1/2.</p>
<p>1. |1/x − 1/2| = |x − 2|/(2|x|)<br>2. If |x − 2| &lt; 1 then x &gt; 1, so this is less than |x − 2|/2.<br>3. Take <b>δ = min(1, 2ε)</b>.</p>
<p><b>C. A quadratic.</b> Prove {LIM('1')} (x² + x) = 2.</p>
<p>1. |x² + x − 2| = |x − 1||x + 2|<br>2. If |x − 1| &lt; 1 then x &lt; 2, so |x + 2| &lt; 4.<br>3. Take <b>δ = min(1, ε/4)</b>.</p>
<p><b>D. The largest δ.</b> For x² → 4 as x → 2 with ε = 0.1, solve x² = 3.9 and x² = 4.1. The distances from 2 are 0.0252 and 0.0248. The largest δ is about <b>0.0248</b>. A proof does not need the largest one. Any smaller δ also works.</p>
<p><b>E. At infinity.</b> lim<sub>x→∞</sub> 1/x² = 0 means: for every ε there is an N so that x &gt; N gives 1/x² &lt; ε. Take <b>N = 1/√ε</b>. For ε = 0.01, N = 10.</p>
<h2 id="deep-ed-layout">How to write it up</h2>
<p>The scratch work goes backward, from ε to δ. The proof goes forward. For example A:</p>
<p><i>Let ε &gt; 0. Choose δ = min(4, 2ε). Suppose 0 &lt; |x − 4| &lt; δ. Then x &gt; 0, and |√x − 2| = |x − 4|/(√x + 2) ≤ |x − 4|/2 &lt; 2ε/2 = ε. Therefore the limit is 2.</i></p>
'''

# ============ 2. rates ============
s = rect(50, 44, 300, 172, FP) + seg(50, 44, 350, 44, PINK, 3) + seg(50, 216, 350, 216, PINK, 3) + seg(50, 130, 350, 130, GRY, 1.3, '6 5')
for k in range(-4, 5):
    r = k / 5
    s += arr(90, 130 + 86 * r, 90 + 180 * (1 - r * r), 130 + 86 * r, SKY, 2, 7)
s += '<polyline points="%s" style="fill:none;stroke:%s;stroke-width:2.4"/>' % (' '.join('%.1f,%.1f' % (90 + 180 * (1 - (k / 30) ** 2), 130 + 86 * k / 30) for k in range(-30, 31)), TEAL)
s += tx(200, 32, 'vessel wall: speed 0', 'sm') + tx(312, 124, 'center', 'sm')
s += note(396, 66, ['!v(r) = k(R² − r²)', '', '#tfastest at the center, r = 0', '#pzero at the wall, r = R', '', 'v′(r) = −2kr', 'Neighboring layers differ most', 'near the wall. That is where', 'the blood rubs hardest.'])
b1 = fig(s, 660, 240, 'Arrows showing blood speed across a vessel: longest at the center and zero at the walls',
         '<b>Figure 1.</b> Laminar flow. The derivative is the change in speed from one layer to the next.')
p = plot(50, 24, 330, 200, (0, 500), (0, 18), ints(0, 500, 100), ints(0, 15, 5))
av = lambda x: 400 / x + 5 + .01 * x
s = p.s + gr(p, av, 32, 500, TEAL) + sg(p, 0, 5, 500, 15, PINK, 2.6) + pt(p, 200, 9) + sg(p, 200, 0, 200, 9, GRY, 1.4, '4 3')
s += col(p.X(84), p.Y(13.6), 'average', TEAL, 'start') + col(p.X(385), p.Y(14.2), 'marginal', PINK, 'end') + tx(p.X(250), 258, 'items made, x', 'sm')
s += note(414, 62, ['!C(x) = 400 + 5x + 0.01x²', '', '#taverage: C(x)/x', '#pmarginal: C′(x) = 5 + 0.02x', '', 'They cross at x = 200,', 'where both are $9.', 'That is the lowest average.'])
b2 = fig(s, 660, 272, 'An average cost curve that falls and then rises, crossed at its lowest point by the marginal cost line',
         '<b>Figure 2.</b> Cost per item. The marginal line passes through the bottom of the average curve.')
T['c1:rates-of-change-in-the-natural-and-social-sciences'] = f'''
<h2 id="deep-rt-flow">Blood in a vessel</h2>
{b1}
<h2 id="deep-rt-cost">Why the curves cross at the bottom</h2>
{b2}
<p>Think of your grade average. If the next grade is below the average, the average falls. If it is above, the average rises. The average is lowest exactly when "next" equals "average". The quotient rule says the same: (C/x)′ = (xC′ − C)/x² is 0 when C′ = C/x.</p>
<h2 id="deep-rt-ex">Worked examples</h2>
<p><b>A. A reaction slows down.</b> [A] = 1/(1 + 2t) mol/L, with t in minutes. The rate of reaction is −d[A]/dt = 2/(1 + 2t)². At the start it is <b>2</b>, and after 2 min it is 2/25 = <b>0.08 mol/(L·min)</b>. Notice that the rate equals 2[A]². Half the concentration means a quarter of the rate.</p>
<p><b>B. Squeezing a gas.</b> At constant temperature V = c/P. Then dV/dP = −c/P², and β = −(1/V)(dV/dP) = (P/c)(c/P²) = <b>1/P</b>. A gas at high pressure is harder to squeeze further.</p>
<p><b>C. A draining tank.</b> V = 1000(1 − t/40)² liters. Then V′ = −50(1 − t/40). It drains at 50 L/min at first and at <b>37.5 L/min</b> when t = 10. The average over the whole 40 min is 25 L/min. It slows because less water means less pressure at the bottom.</p>
<p><b>D. A growing ball.</b> V = (4/3)πr³, so dV/dr = <b>4πr²</b>, the surface area. That is no accident. A thin new coat has volume (surface area) × (thickness).</p>
<p><b>E. The best output.</b> With the cost in Figure 2 and a selling price of 50 − 0.1x dollars, revenue is 50x − 0.1x². Profit peaks where marginal revenue equals marginal cost: 50 − 0.2x = 5 + 0.02x, so x ≈ 204.5. Make <b>about 205 items</b>.</p>
<h2 id="deep-rt-table">One idea, many names</h2>
{table([['Field', 'y', 'x', 'dy/dx is called'], ['Motion', 'position (m)', 'time (s)', 'velocity (m/s)'], ['Electricity', 'charge (C)', 'time (s)', 'current (A)'], ['Heat', 'temperature (°C)', 'depth (m)', 'temperature gradient'], ['Chemistry', 'concentration', 'time', 'reaction rate'], ['Biology', 'population', 'time', 'growth rate'], ['Business', 'cost ($)', 'items', 'marginal cost ($/item)']])}
<p>When a word problem feels strange, write the units first. "Dollars per item" tells you what is on top and what is on the bottom.</p>
'''

# ============ 3. growth ============
p = plot(50, 34, 270, 180, (0, 6), (0, 110), [(k + .5, '%d' % k) for k in range(6)], [(0, '0'), (50, '50'), (100, '100')])
s = p.s
for k in range(6): s += rect(p.X(k + .5) - 15, p.Y(100 / 2 ** k), 30, p.Y(0) - p.Y(100 / 2 ** k), FT, TEAL) + tx(p.X(k + .5), p.Y(100 / 2 ** k) - 5, ('100', '50', '25', '12.5', '6.25', '3.1')[k] + '%', 'sm')
q = plot(376, 34, 254, 180, (0, 6), (0, 36), [(k + .5, '%d' % k) for k in range(6)], ints(0, 32, 8))
s += q.s
for k in range(6): s += rect(q.X(k + .5) - 14, q.Y(2 ** k), 28, q.Y(0) - q.Y(2 ** k), FA, AMB) + tx(q.X(k + .5), q.Y(2 ** k) - 5, '×%d' % 2 ** k, 'sm')
s += tx(185, 22, 'decay', 'ti') + tx(503, 22, 'growth', 'ti') + tx(185, 250, 'half-lives passed', 'tx') + tx(503, 250, 'doubling times passed', 'tx')
c1 = fig(s, 660, 264, 'Bars that halve with each half-life and bars that double with each doubling time',
         '<b>Figure 1.</b> Equal times multiply by equal factors. After 10 half-lives, less than 0.1% is left.')
h = lambda t: 20 + 70 * (5 / 7) ** (t / 10)
t4 = 10 * math.log(20 / 70) / math.log(5 / 7)
p = plot(50, 24, 330, 200, (0, 70), (0, 100), ints(0, 70, 10), ints(0, 100, 20))
s = p.s + sg(p, 0, 20, 70, 20, PINK, 2, '6 5') + gr(p, h, 0, 70, TEAL) + pt(p, 0, 90) + pt(p, 10, 70) + pt(p, t4, 40) + sg(p, t4, 20, t4, 40, AMB, 2.2) + col(p.X(t4) + 8, p.Y(27), 'gap 20', AMB, 'start') + sg(p, 1.2, 20, 1.2, 88, AMB, 2.2) + col(p.X(3), p.Y(44), 'gap 70', AMB, 'start') + col(p.X(56), p.Y(11), 'room 20°', PINK, 'middle') + tx(p.X(35), 260, 'minutes', 'sm')
s += note(414, 62, ['!Coffee: 90° to 70° in 10 min', '', '#aThe gap above the room', '#adecays, not the temperature.', '', 'gap: 70, then 50', 'factor 5/7 every 10 min', '', '!T = 20 + 70(5/7)<tspan dy="-5" font-size="10">t/10</tspan>'])
c2 = fig(s, 660, 274, 'A cooling curve falling from 90 degrees toward a room temperature of 20 degrees',
         '<b>Figure 2.</b> Newton’s law of cooling. The curve levels off at the room, not at zero.')
T['c1:natural-growth-decay-and-cooling'] = f'''
<h2 id="deep-gr-factor">Equal times, equal factors</h2>
{c1}
<p>A line adds the same amount each hour. An exponential <b>multiplies</b> by the same amount each hour. To test data, divide each value by the one before it. If the ratios match, use e<sup>kt</sup>.</p>
<h2 id="deep-gr-cool">Cooling is decay of a gap</h2>
{c2}
<p>When is the coffee 40°? The gap must be 20: 70(5/7)<sup>t/10</sup> = 20. Take logs: t = 10 ln(2/7)/ln(5/7) ≈ <b>37 min</b>.</p>
<h2 id="deep-gr-70">The rule of 70</h2>
<p>Doubling takes ln 2/k. Since ln 2 ≈ 0.70, something growing at r percent per year doubles in <b>about 70/r years</b>.</p>
{table([['Growth per year', '70/r', 'Exact (continuous)'], ['2%', '35 yr', '34.7 yr'], ['5%', '14 yr', '13.9 yr'], ['7%', '10 yr', '9.9 yr'], ['10%', '7 yr', '6.9 yr']])}
<h2 id="deep-gr-ex">Worked examples</h2>
<p><b>A. Carbon dating.</b> Carbon-14 has a half-life of 5730 years. A piece of wood has 35% of its original amount. Then t = 5730 · ln(1/0.35)/ln 2 ≈ <b>8,700 years</b>. Check: 35% is between one half-life (50%) and two (25%), so t must be between 5730 and 11,460.</p>
<p><b>B. No starting value given.</b> A culture has 400 cells at 3 h and 2000 at 10 h. Divide: e<sup>7k</sup> = 5, so k = (ln 5)/7 ≈ <b>0.230 per hour</b>. Go back 3 hours: y(0) = 400e<sup>−3k</sup> ≈ <b>201 cells</b>.</p>
<p><b>C. Checking a solution.</b> Does y = 5e<sup>−3t</sup> satisfy dy/dt = −3y with y(0) = 5? The derivative is −15e<sup>−3t</sup>, which is −3 times y. At t = 0, y = 5. <b>Yes.</b></p>
<p><b>D. Repeated doses.</b> A drug has a half-life of 6 h, and a patient takes 100 mg every 8 h. The fraction left after 8 h is 2<sup>−8/6</sup> ≈ 0.397. In the long run the peak P satisfies P = 0.397P + 100, so <b>P ≈ 166 mg</b>. It does not build up forever.</p>
<h2 id="deep-gr-limits">Where the model stops</h2>
<p>Bacteria cannot double forever. They run out of food. The law of natural growth is good while the resources are large compared with the population. Differential Equations shows how to add a ceiling.</p>
'''

# ============ 4. graphing ============
f = lambda x: x ** 3 - .03 * x
p = plot(50, 42, 260, 190, (-2, 2), (-6, 6), ints(-2, 2), ints(-6, 6, 3))
q = plot(380, 42, 250, 190, (-.24, .24), (-.006, .006), [(-.2, '−0.2'), (-.1, '−0.1'), (0, '0'), (.1, '0.1'), (.2, '0.2')], [(-.004, '−0.004'), (0, '0'), (.004, '0.004')])
s = p.s + q.s + gr(p, f, -1.8, 1.8, TEAL) + rect(p.X(0) - 9, p.Y(0) - 9, 18, 18, FP, PINK, 1.8) + seg(p.X(0) + 9, p.Y(0) - 9, 380, 42, PINK, 1.2, '4 4') + seg(p.X(0) + 9, p.Y(0) + 9, 380, 232, PINK, 1.2, '4 4')
s += gr(q, f, -.232, .232, TEAL) + pt(q, -.1, .002) + pt(q, .1, -.002) + col(q.X(-.1), q.Y(.0026), 'max', AMB) + col(q.X(.1), q.Y(-.0034), 'min', AMB) + tx(180, 28, 'the usual window', 'ti') + tx(505, 28, 'near 0', 'ti')
d1 = fig(s, 660, 262, 'The curve x cubed minus 0.03x looks like a plain cubic in a wide window but has two bumps when enlarged near 0',
         '<b>Figure 1.</b> y = x³ − 0.03x. The derivative, 3x² − 0.03, is zero at x = ±0.1. It told us where to zoom.')
s = ''
for i, (c, ttl, cc) in enumerate(((-3, 'c = −3: two bumps', PINK), (0, 'c = 0: one flat spot', AMB), (3, 'c = 3: always rising', TEAL))):
    q = plot(36 + 214 * i, 42, 180, 180, (-2.4, 2.4), (-6, 6), ints(-2, 2), ints(-4, 4, 2))
    g = lambda x: x ** 3 + c * x
    m = 2.35 if c == -3 else (1.8 if c == 0 else 1.28)
    s += q.s + gr(q, g, -m, m, cc) + tx(126 + 214 * i, 28, ttl, 'ti')
    s += (pt(q, -1, 2) + pt(q, 1, -2)) if c == -3 else (pt(q, 0, 0) if c == 0 else '')
d2 = fig(s, 660, 246, 'Three members of the family x cubed plus cx, with c equal to minus 3, 0 and 3',
         '<b>Figure 2.</b> The family y = x³ + cx. The shape changes when c passes through 0.')
T['c1:graphing-with-calculus-and-technology'] = f'''
<h2 id="deep-gt-hide">What the first window hides</h2>
{d1}
<p>A graphing tool only samples points. It cannot tell you that it missed something. Calculus can.</p>
<h2 id="deep-gt-family">Families of curves</h2>
{d2}
<p>To study a family, find the critical numbers in terms of the letter. Then ask for which values of c they exist, merge or change type. Those special values are where the pictures change.</p>
<h2 id="deep-gt-ex">Worked examples</h2>
<p><b>A. A feature far away.</b> f(x) = x² − 0.01x³ looks like a parabola near 0. But f′ = 2x − 0.03x² is zero at x = 0 and at x = 66.7. There is a local maximum of about <b>1481</b> at x ≈ 66.7, and the graph crosses the axis at x = 100. A good window is [−40, 120] by [−1000, 2000].</p>
<p><b>B. A fast wave.</b> y = sin(50x) has period 2π/50 ≈ 0.126. In the window [−10, 10] there are about 160 waves, and the picture is a smear, or even a <i>false</i> slow wave. Use a window about <b>0.25 wide</b> to see two clean waves.</p>
<p><b>C. How many roots?</b> For x³ − 3x + c, the critical points are at x = ±1, with values c + 2 and c − 2. There are three real roots when one is positive and the other negative, so <b>−2 &lt; c &lt; 2</b>. At c = ±2 there are two, and otherwise there is one.</p>
<p><b>D. A family with asymptotes.</b> y = 1/(x² + c). If c &gt; 0, it is a smooth hill of height 1/c. If c = 0, there is one vertical asymptote. If c &lt; 0, there are two, at <b>x = ±√(−c)</b>, and the piece between them opens downward with its top at 1/c.</p>
<h2 id="deep-gt-routine">A five-minute routine</h2>
<ol><li>By hand: domain, asymptotes and end behavior.</li><li>By hand or tool: solve f′ = 0 and f″ = 0.</li><li>Pick a window that holds all of those x-values.</li><li>Zoom on any two that are close together.</li><li>Compare the picture with your sign chart. If they disagree, one of them is wrong. Find out which.</li></ol>
<h2 id="deep-gt-warn">Signs that the picture is lying</h2>
{table([['You see', 'It may be'], ['a vertical line', 'an asymptote, joined up by the tool'], ['a flat stretch', 'two bumps too small to see'], ['a jagged or striped graph', 'a fast wave, sampled too rarely'], ['an empty window', 'a graph far above or below it'], ['a smooth curve through a hole', 'a missing point the tool cannot show']])}
'''

# ============ unit page ============
T['c1:12-precise-limits-and-rates-in-the-sciences'] = f'''
<h2 id="deep-unit">How to study this unit</h2>
<ol><li>The four topics are separate. Read them in any order, or only the ones your class covers.</li><li>For ε-δ proofs, copy two proofs by hand and then write a third without looking.</li><li>For rates, write the units of the derivative before you compute it.</li><li>For growth and cooling, sketch the curve first. Ask what it levels off to.</li></ol>
<h2 id="deep-unit-when">Is it worth your time?</h2>
{table([['If you plan to take', 'Read'], ['more proof-based math', link('the-precise-definition-of-a-limit', 'The precise definition')], ['physics, chemistry or economics', link('rates-of-change-in-the-natural-and-social-sciences', 'Rates in the sciences')], ['biology, medicine or Differential Equations', link('natural-growth-decay-and-cooling', 'Growth, decay and cooling')], ['any lab course', link('graphing-with-calculus-and-technology', 'Graphing with technology')]])}
<h2 id="deep-unit-check">Check yourself</h2>
<p><b>1.</b> For lim (5x + 1) = 11 as x → 2, find δ in terms of ε. &nbsp; <b>2.</b> A rod's mass from its left end is x² + 3x kg. Find its density at x = 2 m. &nbsp; <b>3.</b> 80 g of a substance has a half-life of 5 days. How much is left after 15 days? &nbsp; <b>4.</b> Soup at 80° in a 20° room is 50° after 12 min. When is it 35°? &nbsp; <b>5.</b> For which c does x³ + cx + 1 have no local extrema?</p>
<p><b>Answers:</b> ε/5; 7 kg/m; 10 g; after 24 min (the gap goes 60, 30, 15); c ≥ 0.</p>
'''
write('c1u12.json', T)
