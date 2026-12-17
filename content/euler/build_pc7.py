# builds pc7.json: long-form "in depth" sections for Euler, Pre-Calculus unit 7 (Inverse Trigonometric Functions). Run from this folder.
import json, math
from pc_helpers import *

T = {}
pi = math.pi
D = math.radians


def L(x1, y1, x2, y2, cls='c1'):
    return '<line class="%s" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (cls, x1, y1, x2, y2)


def tx(x, y, s, cls='tx', a='middle'):
    return '<text class="%s" x="%.1f" y="%.1f" text-anchor="%s">%s</text>' % (cls, x, y, a, s)


def piplot(ox, oy, w, h, xr, yr, xticks, yticks, xlab=True):
    p = Plot(ox, oy, w, h, xr, yr, True, None, None)
    for v, lab in xticks:
        p.s += '<line class="gr" x1="%.1f" y1="%d" x2="%.1f" y2="%d"/>' % (p.X(v), oy, p.X(v), oy + h)
        p.s += '<text class="sm" x="%.1f" y="%d" text-anchor="middle">%s</text>' % (p.X(v), oy + h + 13, lab)
    for v, lab in yticks:
        p.s += '<line class="gr" x1="%d" y1="%.1f" x2="%d" y2="%.1f"/>' % (ox, p.Y(v), ox + w, p.Y(v))
        p.s += '<text class="sm" x="%d" y="%.1f" text-anchor="end">%s</text>' % (ox - 4, p.Y(v) + 3.5, lab)
    return p


# ============ Topic 1: inverse sine, cosine, tangent ============
s = ''
p = piplot(50, 40, 580, 150, (-2 * pi - 0.1, 2 * pi + 0.1), (-1.4, 1.4), [(-2 * pi, '−2π'), (-pi, '−π'), (-pi / 2, '−π/2'), (0, '0'), (pi / 2, 'π/2'), (pi, 'π'), (2 * pi, '2π')], [(-1, '−1'), (0, '0'), (1, '1')])
p.curve(math.sin, -2 * pi - 0.1, 2 * pi + 0.1, 400, 'gh')
p.curve(math.sin, -pi / 2, pi / 2, 120, 'c1')
p.line(-2 * pi - 0.1, 0.5, 2 * pi + 0.1, 0.5, 'c2')
for k in range(-2, 2):
    for x0 in (pi / 6 + 2 * k * pi, 5 * pi / 6 + 2 * k * pi):
        if -2 * pi <= x0 <= 2 * pi:
            p.pt(x0, 0.5, 'dt2' if abs(x0 - pi / 6) > 1e-9 else 'dt', 4)
p.txt(p.X(2 * pi) - 4, p.Y(0.5) + 16, 'y = 1/2 meets sin x again and again', 'sm', 'end')
p.txt(p.X(-2 * pi) + 6, p.Y(1.22), 'solid: the piece on [−π/2, π/2] passes the horizontal line test', 'sm', 'start')
s += p.s
f1 = fig(s, 660, 220, 'The full sine curve, which a horizontal line at one half crosses many times, with the piece between minus pi over 2 and pi over 2 highlighted',
         '<b>Figure 1.</b> sin x is not one-to-one: the line y = 1/2 crosses it infinitely often (dots). Keeping only the solid piece on [−π/2, π/2], which rises from −1 to 1 exactly once, gives a function that can be inverted. Its one crossing is at x = π/6, so sin⁻¹(1/2) = π/6.')
s = ''
specs = [('y = sin⁻¹ x', math.asin, (-1, 1), (-pi / 2 - 0.2, pi / 2 + 0.2), [(-pi / 2, '−π/2'), (0, '0'), (pi / 2, 'π/2')], 'range [−π/2, π/2]'),
         ('y = cos⁻¹ x', math.acos, (-1, 1), (-0.2, pi + 0.2), [(0, '0'), (pi / 2, 'π/2'), (pi, 'π')], 'range [0, π]'),
         ('y = tan⁻¹ x', math.atan, (-6, 6), (-pi / 2 - 0.2, pi / 2 + 0.2), [(-pi / 2, '−π/2'), (0, '0'), (pi / 2, 'π/2')], 'range (−π/2, π/2)')]
for i, (name, f, xr, yr, yt, rng) in enumerate(specs):
    ox = 50 + i * 210
    xt = [(-1, '−1'), (0, '0'), (1, '1')] if xr[1] == 1 else [(-5, '−5'), (0, '0'), (5, '5')]
    p = piplot(ox, 40, 170, 150, (xr[0] - (0.1 if xr[1] == 1 else 0), xr[1] + (0.1 if xr[1] == 1 else 0)), yr, xt, yt)
    if name.startswith('y = tan'):
        p.line(xr[0], pi / 2, xr[1], pi / 2, 'gh').line(xr[0], -pi / 2, xr[1], -pi / 2, 'gh')
    p.curve(f, xr[0], xr[1], 160, 'c1')
    if xr[1] == 1:
        p.pt(-1, f(-1), 'dt2', 3).pt(1, f(1), 'dt2', 3)
    s += p.s + tx(ox + 85, 28, name, 'ti') + tx(ox + 85, 218, rng, 'sm')
f2 = fig(s, 660, 230, 'Graphs of inverse sine, inverse cosine and inverse tangent with their ranges',
         '<b>Figure 2.</b> The three inverse functions. Each is the matching restricted piece of sin, cos or tan reflected across the line y = x. sin⁻¹ and cos⁻¹ accept only −1 ≤ x ≤ 1; tan⁻¹ accepts every real number and levels off toward ±π/2 (dashed).')
T['pc:inverse-sine-cosine-and-tangent'] = f'''
<h2 id="deep-inv">Running the functions backwards</h2>
<p>Units 5 and 6 went from an angle to a number: given θ, find sin θ. Many real problems go the other way. A ramp rises 1 m over a 12 m run: what angle does it make? A force has components 3 and 4: in which direction does it point? These questions ask for the <b>angle whose</b> sine, cosine or tangent is a given number, and the inverse trigonometric functions answer them.</p>
<p>There is a catch. A function can only be inverted if it is <b>one-to-one</b>, giving each output once, and sine gives every output infinitely often (Figure 1). The fix is to agree on one piece of each graph that takes every output exactly once, and invert only that piece:</p>
<ul>
<li><b>sin⁻¹ x</b> (also written arcsin x) is the angle in <b>[−π/2, π/2]</b> whose sine is x. Domain −1 ≤ x ≤ 1.</li>
<li><b>cos⁻¹ x</b> (arccos x) is the angle in <b>[0, π]</b> whose cosine is x. Domain −1 ≤ x ≤ 1.</li>
<li><b>tan⁻¹ x</b> (arctan x) is the angle in <b>(−π/2, π/2)</b> whose tangent is x. Domain all real numbers.</li>
</ul>
{f1}
<p>Why does cosine get a different interval? On [−π/2, π/2] cosine is never negative and repeats each value twice (cos(−θ) = cos θ), so it fails. [0, π] is the natural piece where cosine falls steadily from 1 to −1. In unit-circle terms, sin⁻¹ answers in the right half of the circle (Quadrants I and IV), cos⁻¹ in the upper half (I and II), and tan⁻¹ in the open right half.</p>
<p>The notation sin⁻¹ x means the inverse function, <b>not</b> 1/sin x. The reciprocal is (sin x)⁻¹ = csc x. The output of every inverse trig function is an <b>angle</b>, in radians unless a problem asks for degrees.</p>
{f2}
<h2 id="deep-inv-cancel">Cancellation, and where it fails</h2>
<p>Like any inverse pair, sin(sin⁻¹ x) = x for every x in [−1, 1]: find the angle whose sine is x, then take its sine, and you get x back. The other order works only on the restricted interval: sin⁻¹(sin θ) = θ <b>only if θ is in [−π/2, π/2]</b>. Otherwise the answer is the angle in that interval with the same sine (see the Compositions topic).</p>
<h2 id="deep-inv-ex">More worked examples</h2>
<p><b>A.</b> sin⁻¹(1/2): the angle in [−π/2, π/2] with sine 1/2 is <b>π/6</b>. (5π/6 also has sine 1/2 but is outside the range.)</p>
<p><b>B.</b> cos⁻¹(−1/2): cosine is negative in Quadrant II, inside [0, π]; reference angle π/3, so the answer is π − π/3 = <b>2π/3</b>.</p>
<p><b>C.</b> tan⁻¹(−1) = <b>−π/4</b>, in Quadrant IV, not 3π/4.</p>
<p><b>D.</b> sin⁻¹(2) is <b>undefined</b>: no angle has sine 2. A calculator reports an error.</p>
<p><b>E.</b> A ramp rises 1 m over a horizontal 12 m. Its angle is tan⁻¹(1/12) ≈ 0.0831 rad ≈ <b>4.76°</b>.</p>
'''

# ============ Topic 2: evaluating ============
s = ''
for i, (name, a0, a1, note) in enumerate((('sin⁻¹: right half', -90, 90, '[−π/2, π/2]'), ('cos⁻¹: upper half', 0, 180, '[0, π]'), ('tan⁻¹: right half, open', -89, 89, '(−π/2, π/2)'))):
    cx, cy, R = 110 + i * 220, 125, 62
    s += L(cx - R - 14, cy, cx + R + 14, cy, 'ax') + L(cx, cy - R - 14, cx, cy + R + 14, 'ax')
    s += '<circle class="gh" cx="%d" cy="%d" r="%d"/>' % (cx, cy, R)
    p0 = (cx + R * math.cos(D(a0)), cy - R * math.sin(D(a0))); p1 = (cx + R * math.cos(D(a1)), cy - R * math.sin(D(a1)))
    s += '<path class="c1" fill="none" d="M%.1f,%.1f A%d,%d 0 0 0 %.1f,%.1f"/>' % (p0[0], p0[1], R, R, p1[0], p1[1])
    if i == 2:
        s += '<circle class="ci" cx="%.1f" cy="%.1f" r="4" style="fill:#0b0a17"/>' % (cx, cy - R) + '<circle class="ci" cx="%.1f" cy="%.1f" r="4" style="fill:#0b0a17"/>' % (cx, cy + R)
    else:
        s += '<circle class="dt" cx="%.1f" cy="%.1f" r="4"/>' % p0 + '<circle class="dt" cx="%.1f" cy="%.1f" r="4"/>' % p1
    s += tx(cx, 30, name, 'ti') + tx(cx, 222, note, 'sm')
f3 = fig(s, 660, 236, 'Three unit circles showing where each inverse function takes its answers: inverse sine on the right half, inverse cosine on the upper half, inverse tangent on the right half without its endpoints',
         '<b>Figure 3.</b> Where the answers live. A negative input sends sin⁻¹ and tan⁻¹ into Quadrant IV (a negative angle) but sends cos⁻¹ into Quadrant II (an angle between π/2 and π).')
T['pc:evaluating-inverse-trigonometric-expressions'] = f'''
<h2 id="deep-eval">One question, asked carefully</h2>
<p>To evaluate sin⁻¹ x, cos⁻¹ x or tan⁻¹ x exactly, ask: <b>which angle in the allowed range</b> has this sine (cosine, tangent)? Two steps answer it. First ignore the sign and find the reference angle from the special-angle table of Unit 5. Then use the sign to pick the quadrant inside the range (Figure 3).</p>
{f3}
<ul>
<li><b>Positive input:</b> all three answer in Quadrant I, with the reference angle itself.</li>
<li><b>Negative input to sin⁻¹ or tan⁻¹:</b> Quadrant IV. The answer is the <b>negative</b> of the reference angle: sin⁻¹(−x) = −sin⁻¹ x and tan⁻¹(−x) = −tan⁻¹ x (both functions are odd).</li>
<li><b>Negative input to cos⁻¹:</b> Quadrant II. The answer is π minus the reference angle: cos⁻¹(−x) = π − cos⁻¹ x. It is never negative.</li>
</ul>
<p>For non-special values use a calculator, in the mode the problem wants. The calculator is programmed with exactly these ranges, so its answers can be trusted as principal values; only the second solutions of an equation (Unit 9) have to be found by hand.</p>
<h2 id="deep-eval-recip">The other three inverse functions</h2>
<p>sec⁻¹, csc⁻¹ and cot⁻¹ are defined through the first three: <b>sec⁻¹ x = cos⁻¹(1/x)</b> and <b>csc⁻¹ x = sin⁻¹(1/x)</b> for |x| ≥ 1. (Conventions for cot⁻¹ differ between books; most use the range (0, π).) Inputs between −1 and 1 are outside the domain of sec⁻¹ and csc⁻¹, mirroring the gap in the ranges of sec and csc.</p>
<h2 id="deep-eval-ex">More worked examples</h2>
<p><b>A.</b> sin⁻¹(−√3/2). Reference angle π/3; negative input to sin⁻¹: <b>−π/3</b>.</p>
<p><b>B.</b> cos⁻¹(−√2/2). Reference angle π/4; negative input to cos⁻¹: π − π/4 = <b>3π/4</b>.</p>
<p><b>C.</b> tan⁻¹(√3) = <b>π/3</b>, and tan⁻¹(−√3/3) = <b>−π/6</b>.</p>
<p><b>D.</b> sec⁻¹(2) = cos⁻¹(1/2) = <b>π/3</b>. csc⁻¹(−2) = sin⁻¹(−1/2) = <b>−π/6</b>.</p>
<p><b>E.</b> sin⁻¹(0.3) ≈ <b>0.3047 rad</b> ≈ 17.46° (calculator). cos⁻¹(1.5) is undefined.</p>
'''

# ============ Topic 3: compositions ============
s = ''
A, B, C = (60, 200), (240, 200), (240, 65)
s += '<polygon class="ci" points="%d,%d %d,%d %d,%d"/>' % (A + B + C)
s += '<path class="ax" fill="none" d="M%d,%d L%d,%d L%d,%d"/>' % (B[0] - 12, B[1], B[0] - 12, B[1] - 12, B[0], B[1] - 12)
s += '<path class="c2" fill="none" d="M%.1f,%.1f A40,40 0 0 0 %.1f,%.1f"/>' % (A[0] + 40, A[1], A[0] + 40 * math.cos(math.atan2(135, 180)), A[1] - 40 * math.sin(math.atan2(135, 180)))
s += tx(A[0] + 54, A[1] - 10, 'θ', 'ti') + tx(150, 218, '4 (from Pythagoras)', 'tx') + tx(250, 136, '3', 'ti', 'start') + tx(138, 120, '5', 'ti', 'end')
s += tx(150, 30, 'θ = sin⁻¹(3/5): opposite 3, hypotenuse 5', 'ti')
s += tx(450, 80, 'tan(sin⁻¹(3/5)) = tan θ = 3/4', 'ti', 'start') + tx(450, 106, 'cos(sin⁻¹(3/5)) = cos θ = 4/5', 'ti', 'start')
s += tx(450, 140, 'With a variable x:', 'sm', 'start') + tx(450, 162, 'sides x and 1, third side √(1 − x²)', 'sm', 'start') + tx(450, 184, 'cos(sin⁻¹ x) = √(1 − x²)', 'ti', 'start')
f4 = fig(s, 660, 236, 'A right triangle with angle theta, opposite side 3, hypotenuse 5 and adjacent side 4, used to evaluate tangent and cosine of inverse sine of three fifths',
         '<b>Figure 4.</b> The triangle method. Name the inner angle θ, draw a right triangle whose sides match the given ratio, find the third side by Pythagoras, and read off the outer function. Check the quadrant for the sign.')
s = ''
p = piplot(60, 30, 560, 170, (-2 * pi - 0.1, 2 * pi + 0.1), (-pi / 2 - 0.3, pi / 2 + 0.3), [(-2 * pi, '−2π'), (-pi, '−π'), (0, '0'), (pi, 'π'), (2 * pi, '2π')], [(-pi / 2, '−π/2'), (0, '0'), (pi / 2, 'π/2')])
p.line(-pi / 2 - 0.3, -pi / 2 - 0.3, pi / 2 + 0.3, pi / 2 + 0.3, 'gh')
p.curve(lambda x: math.asin(math.sin(x)), -2 * pi - 0.1, 2 * pi + 0.1, 600, 'c1')
s += p.s + tx(p.X(0), p.Y(-1.7), 'equal to x only on [−π/2, π/2]', 'sm') + tx(p.X(pi * 1.1), p.Y(1.75), 'y = sin⁻¹(sin x)', 'tx', 'start')
f5 = fig(s, 660, 230, 'The graph of inverse sine of sine x, a zigzag that equals x only between minus pi over 2 and pi over 2',
         '<b>Figure 5.</b> sin⁻¹(sin x) agrees with x only on [−π/2, π/2]. Outside it the output must stay in [−π/2, π/2], so the graph folds back and forth in a zigzag. Always check whether the inner angle is in the range before cancelling.')
T['pc:compositions-of-trigonometric-and-inverse-functions'] = f'''
<h2 id="deep-comp">Three kinds of composition</h2>
<p>Expressions like sin(sin⁻¹ x), sin⁻¹(sin θ) and tan(cos⁻¹ x) appear constantly in calculus, especially in integration. They fall into three groups:</p>
<ul>
<li><b>Function of its own inverse, trig outside:</b> sin(sin⁻¹ x) = x, cos(cos⁻¹ x) = x for x in [−1, 1], and tan(tan⁻¹ x) = x for all x. Always true when defined.</li>
<li><b>Inverse of its own function, inverse outside:</b> sin⁻¹(sin θ) = θ only when θ is already in [−π/2, π/2]; cos⁻¹(cos θ) = θ only when θ is in [0, π]. Otherwise find the angle in the range with the same value (Figure 5).</li>
<li><b>Mixed:</b> a trig function of a <i>different</i> inverse, such as tan(sin⁻¹ x). Use a right triangle (Figure 4).</li>
</ul>
{f4}
<h2 id="deep-comp-tri">The triangle method</h2>
<p>Let θ be the inner inverse expression, so θ = sin⁻¹(3/5) means sin θ = 3/5 with θ in [−π/2, π/2]. Draw a right triangle with an angle θ, opposite side 3 and hypotenuse 5. Pythagoras gives the adjacent side √(25 − 9) = 4, and any other function of θ can be read from the triangle. When the input is negative, draw the triangle for the positive value and attach the sign from the quadrant: sin⁻¹ and tan⁻¹ of a negative number lie in Quadrant IV (cosine positive, sine and tangent negative), cos⁻¹ of a negative number lies in Quadrant II (sine positive).</p>
<p>The method works just as well with a variable. For θ = sin⁻¹ x, label the opposite side x and the hypotenuse 1; the adjacent side is √(1 − x²), so cos(sin⁻¹ x) = √(1 − x²). These algebraic forms are exactly what the substitution x = sin θ produces in integral calculus.</p>
{f5}
<h2 id="deep-comp-ex">More worked examples</h2>
<p><b>A.</b> sin(sin⁻¹ 0.4) = <b>0.4</b>. cos(cos⁻¹ 2) is undefined, because cos⁻¹ 2 does not exist.</p>
<p><b>B.</b> sin⁻¹(sin(5π/6)). 5π/6 is outside [−π/2, π/2]. sin(5π/6) = 1/2, and the angle in the range with sine 1/2 is <b>π/6</b>.</p>
<p><b>C.</b> cos⁻¹(cos(−π/3)). −π/3 is outside [0, π]. cos(−π/3) = 1/2, so the answer is <b>π/3</b>.</p>
<p><b>D.</b> tan(sin⁻¹(3/5)) = <b>3/4</b> (Figure 4).</p>
<p><b>E.</b> sin(cos⁻¹(−5/13)). The angle is in Quadrant II, where sine is positive. Triangle: adjacent 5, hypotenuse 13, opposite 12. So the answer is <b>12/13</b>.</p>
<p><b>F.</b> Write cos(tan⁻¹ x) without trig functions. Opposite x, adjacent 1, hypotenuse √(1 + x²): cos(tan⁻¹ x) = <b>1/√(1 + x²)</b>, positive for every x because tan⁻¹ x is in Quadrant I or IV.</p>
'''

U = '''
<h2 id="deep-unit">How to use this unit</h2>
<p>Unit 7 runs the trigonometric functions backwards: given a ratio, find the angle. Because the trig functions repeat, each inverse is defined on one carefully chosen piece of the graph, and most of the unit is learning those pieces and what happens at their edges. Each topic opens with a full explanation with figures, followed by the reference summary, worked examples, common mistakes and a flashcard deck. Work through them in order.</p>
<ol>
<li><b>Inverse Sine, Cosine and Tangent.</b> Why the domains are restricted, the ranges [−π/2, π/2], [0, π] and (−π/2, π/2), notation, graphs, cancellation.</li>
<li><b>Evaluating Inverse Trigonometric Expressions.</b> Reference angle plus quadrant, negative inputs, sec⁻¹ and csc⁻¹, inputs outside the domain.</li>
<li><b>Compositions.</b> When sin⁻¹(sin θ) = θ and when it does not, and the right-triangle method for mixed compositions.</li>
</ol>
<p><b>What to be able to do when you finish.</b> Evaluate any inverse trig function at a special value exactly, and at any value with a calculator; state each range from memory; simplify compositions, including algebraic forms like cos(sin⁻¹ x) = √(1 − x²).</p>
<p>A word on how it connects: Unit 9 uses the inverse functions to solve trigonometric equations, and in calculus the derivatives of sin⁻¹ x and tan⁻¹ x, 1/√(1 − x²) and 1/(1 + x²), make them central to integration.</p>
<div class="cm-meta"><button onclick="openPractice((secById('PC 7') || {}).g, 'PC 7')">Practice unit 7</button></div>
'''

pages = {k: v for k, v in T.items()}
pages['pc:07-inverse-trigonometric-functions'] = U
json.dump(pages, open('pc7.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print({k: len(v.split()) for k, v in pages.items()})
