# builds pc8.json: long-form "in depth" sections for Euler, Pre-Calculus unit 8 (Trigonometric Identities). Run from this folder.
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


PX = [(-2 * pi, '−2π'), (-pi, '−π'), (0, '0'), (pi, 'π'), (2 * pi, '2π')]

# ============ Topic 1: fundamental identities ============
s = ''
cx, cy, R = 170, 160, 110
s += '<circle class="c1" cx="%d" cy="%d" r="%d" fill="none"/>' % (cx, cy, R)
s += L(cx - R - 20, cy, cx + R + 20, cy, 'ax') + L(cx, cy - R - 20, cx, cy + R + 20, 'ax')
th = D(40)
P = (cx + R * math.cos(th), cy - R * math.sin(th))
s += L(cx, cy, P[0], P[1], 'c2') + L(P[0], P[1], P[0], cy, 'c3') + L(cx, cy, P[0], cy, 'c1')
s += dot(*P) + tx(P[0] + 8, P[1] - 6, '(cos θ, sin θ)', 'sm', 'start')
s += tx((cx + P[0]) / 2, cy + 16, 'cos θ', 'sm') + tx(P[0] + 10, (P[1] + cy) / 2 + 4, 'sin θ', 'sm', 'start') + tx((cx + P[0]) / 2 - 12, (cy + P[1]) / 2 - 6, '1', 'tx', 'end')
s += '<path class="ax" fill="none" d="M %.1f %.1f A 24 24 0 0 0 %.1f %.1f"/>' % (cx + 24, cy, cx + 24 * math.cos(th), cy - 24 * math.sin(th)) + tx(cx + 32, cy - 8, 'θ', 'sm', 'start')
s += tx(370, 56, 'Pythagoras on the triangle:', 'tx', 'start') + tx(370, 80, 'sin²θ + cos²θ = 1', 'ti', 'start')
s += tx(370, 112, 'divide by cos²θ:', 'sm', 'start') + tx(370, 132, 'tan²θ + 1 = sec²θ', 'ti', 'start')
s += tx(370, 164, 'divide by sin²θ:', 'sm', 'start') + tx(370, 184, '1 + cot²θ = csc²θ', 'ti', 'start')
s += tx(370, 220, 'True for every θ where both', 'sm', 'start') + tx(370, 236, 'sides are defined.', 'sm', 'start')
f1 = fig(s, 660, 290, 'A unit circle with a point at angle theta, its right triangle with legs cos theta and sin theta and hypotenuse 1, and the three Pythagorean identities',
         '<b>Figure 1.</b> The point at angle θ on the unit circle is (cos θ, sin θ), and the triangle it makes has hypotenuse 1. Pythagoras gives sin²θ + cos²θ = 1, and dividing that one identity by cos²θ or sin²θ gives the other two.')
T['pc:fundamental-trigonometric-identities'] = f'''
<h2 id="deep-fund">What an identity is</h2>
<p>An <b>identity</b> is an equation that is true for every value of the variable where both sides are defined. x² − 1 = (x − 1)(x + 1) is an identity; x² = 4 is an equation that is true only for x = ±2. Trigonometric identities let you rewrite an expression into a form that is easier to evaluate, simplify, solve or (in calculus) differentiate and integrate. This unit builds the standard list from a handful of facts, and the first topic collects the <b>fundamental identities</b> that everything else rests on.</p>
<h2 id="deep-fund-list">The fundamental identities</h2>
<p><b>Reciprocal identities</b> come straight from the definitions:</p>
<p style="text-align:center">csc θ = 1/sin θ &nbsp;&nbsp; sec θ = 1/cos θ &nbsp;&nbsp; cot θ = 1/tan θ</p>
<p><b>Quotient identities:</b> tan θ = sin θ / cos θ and cot θ = cos θ / sin θ.</p>
<p><b>Pythagorean identities</b> come from the unit circle (Figure 1):</p>
<p style="text-align:center">sin²θ + cos²θ = 1 &nbsp;&nbsp; tan²θ + 1 = sec²θ &nbsp;&nbsp; 1 + cot²θ = csc²θ</p>
{f1}
<p><b>Even and odd identities</b> come from reflecting the angle across the x-axis: cos(−θ) = cos θ and sec(−θ) = sec θ (even); sin(−θ) = −sin θ, tan(−θ) = −tan θ, csc(−θ) = −csc θ, cot(−θ) = −cot θ (odd).</p>
<p><b>Cofunction identities</b> come from the two acute angles of a right triangle, which add to π/2: sin(π/2 − θ) = cos θ, cos(π/2 − θ) = sin θ, tan(π/2 − θ) = cot θ, and so on. The "co" in cosine means "sine of the complement".</p>
<p>Notation: sin²θ means (sin θ)², not sin(sin θ) and not sin(θ²).</p>
<h2 id="deep-fund-use">Using them</h2>
<p>The Pythagorean identities can be rearranged in several ways, and each form is useful: sin²θ = 1 − cos²θ, cos²θ = 1 − sin²θ, sec²θ − tan²θ = 1. They also let you find every trig value from one value and the quadrant.</p>
<p><b>A.</b> sin θ = 3/5 and θ is in Quadrant II. Then cos²θ = 1 − 9/25 = 16/25 and cos θ = <b>−4/5</b> (negative in QII). tan θ = (3/5)/(−4/5) = <b>−3/4</b>, sec θ = −5/4, csc θ = 5/3, cot θ = −4/3.</p>
<p><b>B.</b> Simplify sin θ cot θ. Write cot as cos/sin: sin θ · (cos θ / sin θ) = <b>cos θ</b>.</p>
<p><b>C.</b> Simplify (1 − cos²x)/sin x. The numerator is sin²x, so the expression is <b>sin x</b> (wherever sin x ≠ 0).</p>
<p><b>D.</b> Simplify sec²x − tan²x. By the second Pythagorean identity this is <b>1</b>.</p>
<p><b>E.</b> Simplify cos(−x) sec x + sin(−x) csc x. cos(−x) = cos x and sin(−x) = −sin x, so the expression is cos x · (1/cos x) − sin x · (1/sin x) = 1 − 1 = <b>0</b>.</p>
<p><b>F.</b> Write tan θ in terms of sin θ alone, θ in Quadrant I. tan θ = sin θ / cos θ = <b>sin θ / √(1 − sin²θ)</b>.</p>
'''

# ============ Topic 2: verifying ============
s = ''
p = piplot(50, 36, 270, 160, (-2 * pi - 0.2, 2 * pi + 0.2), (-3, 3), PX, [(-2, '−2'), (0, '0'), (2, '2')])
p.curve(lambda x: 1 + math.cos(x), -2 * pi - 0.2, 2 * pi + 0.2, 300, 'c1')
p.curve(lambda x: math.sin(x) ** 2 / (1 - math.cos(x)) if abs(1 - math.cos(x)) > 1e-3 else float('nan'), -2 * pi - 0.2, 2 * pi + 0.2, 300, 'c2')
for k in (-2, 0, 2):
    p.pt(k * pi, 2, 'dt2', 4)
s += p.s + tx(185, 24, 'sin²x / (1 − cos x) and 1 + cos x', 'ti')
s += tx(185, 228, 'same graph (holes where cos x = 1): identity', 'sm')
p = piplot(380, 36, 270, 160, (-2 * pi - 0.2, 2 * pi + 0.2), (-3, 3), PX, [(-2, '−2'), (0, '0'), (2, '2')])
p.curve(lambda x: math.sin(2 * x), -2 * pi - 0.2, 2 * pi + 0.2, 300, 'c1')
p.curve(lambda x: 2 * math.sin(x), -2 * pi - 0.2, 2 * pi + 0.2, 300, 'c2')
s += p.s + tx(515, 24, 'sin 2x and 2 sin x', 'ti')
s += tx(515, 228, 'agree only at a few points: not an identity', 'sm')
f2 = fig(s, 660, 244, 'Left, the graphs of sine squared over one minus cosine and of one plus cosine lie on top of each other; right, sine of 2x and 2 sine x are different curves',
         '<b>Figure 2.</b> A graph is a quick check, not a proof. Left (teal 1 + cos x, gold drawn on top): the two sides coincide everywhere they are defined, so it is worth proving. Right (teal sin 2x, gold 2 sin x): the curves meet at some points (where sin x = 0) but are different functions, so "sin 2x = 2 sin x" is false.')
T['pc:verifying-trigonometric-identities'] = f'''
<h2 id="deep-ver">What "verify" means</h2>
<p>To <b>verify</b> (prove) an identity, start with one side and transform it, one valid step at a time, until it becomes the other side. Do not move terms across the equals sign or do the same thing to both sides: that assumes the statement is already true, which is what you are trying to show. You may also work each side separately until both reach the same expression.</p>
<p>A graph is a useful first check (Figure 2). If the two sides graph differently, the statement is false and one counterexample is enough to prove it (x = π/2 shows sin 2x ≠ 2 sin x: 0 ≠ 2). If they graph the same, you still need the algebra.</p>
{f2}
<h2 id="deep-ver-strat">Strategies, in the order to try them</h2>
<ol>
<li><b>Start with the more complicated side.</b> It is easier to simplify than to complicate.</li>
<li><b>Rewrite in sines and cosines.</b> Replace tan, cot, sec and csc. This alone finishes many problems.</li>
<li><b>Use algebra:</b> combine fractions over a common denominator, factor (difference of squares sin²x − cos²x, or 1 − sin²x = cos²x), expand products.</li>
<li><b>Use a Pythagorean identity</b> wherever you see sin²x + cos²x, 1 − sin²x, sec²x − 1, and so on.</li>
<li><b>Multiply by a conjugate.</b> For 1 ± sin x or 1 ± cos x in a denominator, multiply top and bottom by the conjugate to get 1 − sin²x = cos²x.</li>
<li><b>Keep the target in view.</b> If the other side has only sec x, aim for cos x in a denominator.</li>
</ol>
<h2 id="deep-ver-ex">Worked examples</h2>
<p><b>A.</b> Verify tan x cos x = sin x. Left side: (sin x / cos x) · cos x = sin x. ✓</p>
<p><b>B.</b> Verify (1 + tan²x) cos²x = 1. Left: sec²x · cos²x = (1/cos²x) · cos²x = 1. ✓</p>
<p><b>C.</b> Verify sin²x / (1 − cos x) = 1 + cos x (Figure 2). Left: replace sin²x by 1 − cos²x = (1 − cos x)(1 + cos x); cancel 1 − cos x to get 1 + cos x. ✓ (Valid where cos x ≠ 1.)</p>
<p><b>D.</b> Verify 1/(1 − sin x) + 1/(1 + sin x) = 2 sec²x. Left, common denominator: [(1 + sin x) + (1 − sin x)] / (1 − sin²x) = 2/cos²x = 2 sec²x. ✓</p>
<p><b>E.</b> Verify cos x / (1 − sin x) = sec x + tan x. Multiply the left by the conjugate (1 + sin x)/(1 + sin x): cos x (1 + sin x) / (1 − sin²x) = cos x (1 + sin x)/cos²x = (1 + sin x)/cos x = 1/cos x + sin x/cos x = sec x + tan x. ✓</p>
<p><b>F.</b> Verify sec x − cos x = sin x tan x. Left: 1/cos x − cos x = (1 − cos²x)/cos x = sin²x / cos x = sin x · (sin x / cos x) = sin x tan x. ✓</p>
<p><b>G.</b> Is sin x + cos x = 1 an identity? At x = π/4 the left side is √2 ≈ 1.414. <b>No.</b> (It is an equation, true only for some x.)</p>
'''

# ============ Topic 3: sum and difference ============
s = ''
cx, cy, R = 170, 150, 110
s += '<circle class="c1" cx="%d" cy="%d" r="%d" fill="none"/>' % (cx, cy, R)
s += L(cx - R - 16, cy, cx + R + 16, cy, 'ax') + L(cx, cy - R - 16, cx, cy + R + 16, 'ax')
a, b = D(115), D(40)
Pa = (cx + R * math.cos(a), cy - R * math.sin(a)); Pb = (cx + R * math.cos(b), cy - R * math.sin(b))
A1 = (cx + R, cy); Pd = (cx + R * math.cos(a - b), cy - R * math.sin(a - b))
s += L(cx, cy, Pa[0], Pa[1], 'gh') + L(cx, cy, Pb[0], Pb[1], 'gh') + L(cx, cy, Pd[0], Pd[1], 'gh')
s += L(Pa[0], Pa[1], Pb[0], Pb[1], 'c2') + L(A1[0], A1[1], Pd[0], Pd[1], 'c3')
for q, lab, an, dx, dy in ((Pa, 'P(α)', 'end', -6, -6), (Pb, 'Q(β)', 'start', 6, -4), (A1, 'A(0)', 'start', 6, 14), (Pd, 'R(α − β)', 'start', 6, -8)):
    s += dot(*q) + tx(q[0] + dx, q[1] + dy, lab, 'sm', an)
s += tx(370, 50, 'Chord PQ spans the angle α − β.', 'sm', 'start') + tx(370, 66, 'Chord AR spans the same angle,', 'sm', 'start') + tx(370, 82, 'so the two chords are equal.', 'sm', 'start')
s += tx(370, 112, 'PQ² = (cos α − cos β)² + (sin α − sin β)²', 'sm', 'start')
s += tx(370, 130, 'AR² = (cos(α − β) − 1)² + sin²(α − β)', 'sm', 'start')
s += tx(370, 156, 'Expand, use sin² + cos² = 1, set equal:', 'sm', 'start')
s += tx(370, 182, 'cos(α − β) = cos α cos β + sin α sin β', 'ti', 'start')
s += tx(370, 214, 'Every other sum and difference', 'sm', 'start') + tx(370, 230, 'formula follows from this one.', 'sm', 'start')
f3 = fig(s, 660, 280, 'A unit circle with points at angles alpha, beta, zero and alpha minus beta; the chord between alpha and beta equals the chord between zero and alpha minus beta',
         '<b>Figure 3.</b> Where the difference formula comes from. Rotating the pair of points P and Q by −β moves Q to A(0) and P to R(α − β) without changing the distance between them. Writing both chord lengths with the distance formula and setting them equal gives cos(α − β).')
T['pc:sum-and-difference-identities'] = f'''
<h2 id="deep-sum">sin(α + β) is not sin α + sin β</h2>
<p>The most common mistake in trigonometry is to "distribute" a trig function: sin(30° + 60°) = sin 90° = 1, but sin 30° + sin 60° = 0.5 + 0.866 = 1.366. The correct rules are the <b>sum and difference identities</b>:</p>
<p style="text-align:center">sin(α ± β) = sin α cos β ± cos α sin β</p>
<p style="text-align:center">cos(α ± β) = cos α cos β ∓ sin α sin β</p>
<p style="text-align:center">tan(α ± β) = (tan α ± tan β) / (1 ∓ tan α tan β)</p>
<p>Note the signs: sine keeps the sign of the angle sum ("sin cos, cos sin, same sign"); cosine flips it ("cos cos, sin sin, opposite sign").</p>
<h2 id="deep-sum-why">Why they are true</h2>
<p>Figure 3 proves the cosine difference formula from the distance formula. From it: replace β by −β (using the even/odd identities) to get cos(α + β); use the cofunction identity sin θ = cos(π/2 − θ) to get sin(α − β) and sin(α + β); and divide the sine formula by the cosine formula to get tan(α ± β).</p>
{f3}
<h2 id="deep-sum-use">What they are for</h2>
<p><b>Exact values at new angles.</b> 15° = 45° − 30° and 75° = 45° + 30°, so their sines and cosines are exact.</p>
<p><b>Simplifying.</b> sin(x + π) = sin x cos π + cos x sin π = −sin x, which is the "shift by π flips the sign" rule from the graphs.</p>
<p><b>Combining sine and cosine.</b> a sin x + b cos x = R sin(x + φ) with R = √(a² + b²): any mix of sine and cosine of the same x is a single shifted sine wave.</p>
<h2 id="deep-sum-ex">Worked examples</h2>
<p><b>A.</b> sin 75° = sin(45° + 30°) = (√2/2)(√3/2) + (√2/2)(1/2) = <b>(√6 + √2)/4</b> ≈ 0.966.</p>
<p><b>B.</b> cos 15° = cos(45° − 30°) = (√2/2)(√3/2) + (√2/2)(1/2) = <b>(√6 + √2)/4</b>. It equals sin 75°, as the cofunction identity says it must.</p>
<p><b>C.</b> tan(π/12) = tan(π/3 − π/4) = (√3 − 1)/(1 + √3) = <b>2 − √3</b> after rationalizing.</p>
<p><b>D.</b> sin α = 3/5 (α in QI), cos β = −5/13 (β in QII). Then cos α = 4/5 and sin β = 12/13. sin(α + β) = (3/5)(−5/13) + (4/5)(12/13) = (−15 + 48)/65 = <b>33/65</b>.</p>
<p><b>E.</b> Simplify cos 50° cos 10° − sin 50° sin 10°. This is cos(50° + 10°) = cos 60° = <b>1/2</b>.</p>
<p><b>F.</b> Write sin x + √3 cos x as one sine. R = √(1 + 3) = 2, and sin(x + φ) = sin x cos φ + cos x sin φ needs cos φ = 1/2, sin φ = √3/2, so φ = π/3: <b>2 sin(x + π/3)</b>.</p>
'''

# ============ Topic 4: double angle ============
s = ''
p = piplot(50, 36, 270, 160, (-pi - 0.1, pi + 0.1), (-1.2, 1.2), [(-pi, '−π'), (-pi / 2, '−π/2'), (0, '0'), (pi / 2, 'π/2'), (pi, 'π')], [(-1, '−1'), (0, '0'), (1, '1')])
p.curve(lambda x: math.cos(x), -pi - 0.1, pi + 0.1, 200, 'gh')
p.curve(lambda x: math.cos(2 * x), -pi - 0.1, pi + 0.1, 200, 'c1')
p.curve(lambda x: math.sin(2 * x), -pi - 0.1, pi + 0.1, 200, 'c2')
s += p.s + tx(185, 24, 'cos 2x and sin 2x: period π', 'ti') + tx(185, 228, 'dashed: cos x, period 2π, for comparison', 'sm')
p = piplot(380, 36, 270, 160, (-pi - 0.1, pi + 0.1), (-0.2, 1.2), [(-pi, '−π'), (-pi / 2, '−π/2'), (0, '0'), (pi / 2, 'π/2'), (pi, 'π')], [(0, '0'), (0.5, '½'), (1, '1')])
p.line(-pi - 0.1, 0.5, pi + 0.1, 0.5, 'gh')
p.curve(lambda x: math.cos(x) ** 2, -pi - 0.1, pi + 0.1, 200, 'c1')
p.curve(lambda x: (1 + math.cos(2 * x)) / 2, -pi - 0.1, pi + 0.1, 200, 'c3')
s += p.s + tx(515, 24, 'cos²x = (1 + cos 2x)/2', 'ti') + tx(515, 228, 'a wave of period π around the line y = ½', 'sm')
f4 = fig(s, 660, 244, 'Left, cos 2x and sin 2x with cos x dashed; right, the graph of cosine squared, which is a cosine wave of half the period centred on one half',
         '<b>Figure 4.</b> Doubling the angle halves the period (left: teal cos 2x, gold sin 2x). The power-reducing form on the right shows why: cos²x is itself a cosine wave, with period π, amplitude ½ and midline ½. Squared trig functions are easy to integrate only after this rewrite.')
T['pc:double-angle-identities'] = f'''
<h2 id="deep-dbl">Double-angle identities</h2>
<p>Set β = α in the sum formulas and the <b>double-angle identities</b> drop out:</p>
<p style="text-align:center">sin 2θ = 2 sin θ cos θ</p>
<p style="text-align:center">cos 2θ = cos²θ − sin²θ = 2cos²θ − 1 = 1 − 2sin²θ</p>
<p style="text-align:center">tan 2θ = 2 tan θ / (1 − tan²θ)</p>
<p>The three forms of cos 2θ come from replacing sin²θ or cos²θ with the Pythagorean identity. Pick whichever matches the rest of the problem: if everything else is in cos θ, use 2cos²θ − 1.</p>
<h2 id="deep-dbl-pr">Power-reducing forms</h2>
<p>Solve the last two forms of cos 2θ for the squares:</p>
<p style="text-align:center">cos²θ = (1 + cos 2θ)/2 &nbsp;&nbsp; sin²θ = (1 − cos 2θ)/2 &nbsp;&nbsp; tan²θ = (1 − cos 2θ)/(1 + cos 2θ)</p>
<p>These trade a square for a first power of a double angle (Figure 4). In calculus they are the standard way to integrate sin²x and cos²x, and they also explain why the average value of sin²x over a full period is ½.</p>
{f4}
<h2 id="deep-dbl-ex">Worked examples</h2>
<p><b>A.</b> sin θ = 4/5, θ in Quadrant II. cos θ = −3/5. sin 2θ = 2(4/5)(−3/5) = <b>−24/25</b>; cos 2θ = (−3/5)² − (4/5)² = <b>−7/25</b>; tan 2θ = (−24/25)/(−7/25) = <b>24/7</b>. Check: (−24/25)² + (−7/25)² = 1 ✓.</p>
<p><b>B.</b> Evaluate 2 sin 15° cos 15°. It is sin 30° = <b>1/2</b>.</p>
<p><b>C.</b> Evaluate cos²(π/8) − sin²(π/8). It is cos(π/4) = <b>√2/2</b>.</p>
<p><b>D.</b> Verify (sin x + cos x)² = 1 + sin 2x. Expand: sin²x + 2 sin x cos x + cos²x = 1 + sin 2x ✓.</p>
<p><b>E.</b> Write cos 3x in terms of cos x. cos(2x + x) = cos 2x cos x − sin 2x sin x = (2cos²x − 1)cos x − 2 sin²x cos x = 2cos³x − cos x − 2(1 − cos²x)cos x = <b>4cos³x − 3cos x</b>.</p>
<p><b>F.</b> Rewrite sin⁴x with no powers higher than 1. sin⁴x = [(1 − cos 2x)/2]² = (1 − 2cos 2x + cos²2x)/4, and cos²2x = (1 + cos 4x)/2, so sin⁴x = <b>3/8 − ½ cos 2x + ⅛ cos 4x</b>.</p>
'''

# ============ Topic 5: half angle ============
s = ''
p = piplot(70, 40, 560, 160, (-0.2, 4 * pi + 0.2), (-1.2, 1.2), [(0, '0'), (pi, 'π'), (2 * pi, '2π'), (3 * pi, '3π'), (4 * pi, '4π')], [(-1, '−1'), (0, '0'), (1, '1')])
p.curve(lambda x: math.sqrt((1 - math.cos(x)) / 2), -0.2, 4 * pi + 0.2, 400, 'c3')
p.curve(lambda x: math.sin(x / 2), -0.2, 4 * pi + 0.2, 400, 'c1')
p.tx(pi, 1.08, 'same on [0, 2π]', 'sm')
p.tx(3 * pi, 0.3, 'sin(x/2) &lt; 0 here: take the − sign', 'sm')
s += p.s + tx(350, 26, 'sin(x/2) and √((1 − cos x)/2)', 'ti')
f5 = fig(s, 660, 230, 'The graph of sine of x over 2 compared with the square root of one minus cosine x over 2: they agree from 0 to 2 pi, then the square root stays positive while the sine goes negative',
         '<b>Figure 5.</b> Teal: sin(x/2); pink: the radical. The radical is never negative, but sin(x/2) is negative when x/2 is in Quadrant III or IV. So the half-angle formula is sin(x/2) = ±√((1 − cos x)/2), and the sign is decided by the quadrant of x/2, not of x.')
T['pc:half-angle-identities'] = f'''
<h2 id="deep-half">Half-angle identities</h2>
<p>Put θ = x/2 in the power-reducing forms and take square roots:</p>
<p style="text-align:center">sin(x/2) = ±√((1 − cos x)/2) &nbsp;&nbsp; cos(x/2) = ±√((1 + cos x)/2)</p>
<p>The ± is not a choice of two answers. Exactly one sign is right, and it is the sign of sin or cos in the quadrant where <b>x/2</b> lies (Figure 5). For tangent there are two sign-free forms, which are usually easier:</p>
<p style="text-align:center">tan(x/2) = (1 − cos x)/sin x = sin x/(1 + cos x)</p>
{f5}
<h2 id="deep-half-how">Procedure</h2>
<ol>
<li>Write the angle you want as half of an angle you know: 15° = 30°/2, 22.5° = 45°/2, 105° = 210°/2.</li>
<li>Find cos x (and sin x for tangent) of the known angle.</li>
<li>Decide the quadrant of the half angle and pick the sign.</li>
<li>Simplify the nested radical if asked.</li>
</ol>
<h2 id="deep-half-ex">Worked examples</h2>
<p><b>A.</b> sin 15° = +√((1 − cos 30°)/2) = √((1 − √3/2)/2) = <b>√(2 − √3)/2</b> ≈ 0.2588 (positive: 15° is in QI). This equals (√6 − √2)/4 from the difference formula.</p>
<p><b>B.</b> cos 22.5° = +√((1 + √2/2)/2) = <b>√(2 + √2)/2</b> ≈ 0.9239.</p>
<p><b>C.</b> cos 105° = cos(210°/2). cos 210° = −√3/2, and 105° is in QII where cosine is negative: cos 105° = −√((1 − √3/2)/2) = <b>−√(2 − √3)/2</b> ≈ −0.2588.</p>
<p><b>D.</b> tan(π/8) = (1 − cos(π/4))/sin(π/4) = (1 − √2/2)/(√2/2) = <b>√2 − 1</b>.</p>
<p><b>E.</b> cos x = −7/25 with x in Quadrant III (π &lt; x &lt; 3π/2). Then x/2 is between π/2 and 3π/4, in QII. sin(x/2) = +√((1 + 7/25)/2) = √(16/25) = <b>4/5</b>; cos(x/2) = −√((1 − 7/25)/2) = −√(9/25) = <b>−3/5</b>.</p>
'''

# ============ Topic 6: product to sum ============
s = ''
p = piplot(60, 40, 570, 170, (0, 2 * pi), (-2.3, 2.3), [(0, '0'), (pi / 2, 'π/2'), (pi, 'π'), (3 * pi / 2, '3π/2'), (2 * pi, '2π')], [(-2, '−2'), (0, '0'), (2, '2')])
p.curve(lambda x: 2 * math.cos(x), 0, 2 * pi, 200, 'gh')
p.curve(lambda x: -2 * math.cos(x), 0, 2 * pi, 200, 'gh')
p.curve(lambda x: math.sin(11 * x) + math.sin(9 * x), 0, 2 * pi, 1400, 'c1')
s += p.s + tx(345, 26, 'sin 11x + sin 9x = 2 sin 10x cos x', 'ti')
s += tx(345, 240, 'a fast wave (sin 10x) inside a slow envelope ±2 cos x (dashed): beats', 'sm')
f6 = fig(s, 660, 252, 'The sum of sine 11x and sine 9x drawn as a fast oscillation whose height swells and shrinks inside the dashed envelope plus or minus two cosine x',
         '<b>Figure 6.</b> Adding two waves with nearly equal frequencies gives a fast wave at the average frequency whose loudness rises and falls at half the difference. The sum-to-product identity says exactly that, and it is why two slightly out-of-tune notes "beat".')
T['pc:product-to-sum-and-sum-to-product-identities'] = f'''
<h2 id="deep-pts">Product-to-sum identities</h2>
<p>Add and subtract the sum and difference formulas, for example cos(α − β) + cos(α + β) = 2 cos α cos β, and divide by 2:</p>
<p style="text-align:center">sin α cos β = ½[sin(α + β) + sin(α − β)]</p>
<p style="text-align:center">cos α cos β = ½[cos(α − β) + cos(α + β)]</p>
<p style="text-align:center">sin α sin β = ½[cos(α − β) − cos(α + β)]</p>
<p>A product of two trig functions becomes a sum of single ones, which is far easier to integrate (∫ sin 3x cos x dx, for instance) and to read as a sum of waves.</p>
<h2 id="deep-stp">Sum-to-product identities</h2>
<p>Run the same formulas backwards with u = α + β and v = α − β:</p>
<p style="text-align:center">sin u + sin v = 2 sin((u + v)/2) cos((u − v)/2) &nbsp;&nbsp; sin u − sin v = 2 cos((u + v)/2) sin((u − v)/2)</p>
<p style="text-align:center">cos u + cos v = 2 cos((u + v)/2) cos((u − v)/2) &nbsp;&nbsp; cos u − cos v = −2 sin((u + v)/2) sin((u − v)/2)</p>
<p>These turn a sum into a product, which is what you want when solving an equation (a product is zero when a factor is zero) or describing beats (Figure 6).</p>
{f6}
<p>You do not need to memorize all seven. Remember the sum and difference formulas and how to add them; the rest follow in a line or two.</p>
<h2 id="deep-pts-ex">Worked examples</h2>
<p><b>A.</b> Write sin 5x cos 3x as a sum: ½[sin 8x + sin 2x].</p>
<p><b>B.</b> Write cos 4x cos 2x as a sum: ½[cos 2x + cos 6x].</p>
<p><b>C.</b> Evaluate sin 75° sin 15° exactly: ½[cos 60° − cos 90°] = ½(½ − 0) = <b>1/4</b>.</p>
<p><b>D.</b> Write sin 7x + sin 3x as a product: 2 sin 5x cos 2x.</p>
<p><b>E.</b> Evaluate cos 75° + cos 15° exactly: 2 cos 45° cos 30° = 2(√2/2)(√3/2) = <b>√6/2</b>.</p>
<p><b>F.</b> Solve sin 3x + sin x = 0 on [0, π). As a product: 2 sin 2x cos x = 0, so sin 2x = 0 (x = 0, π/2) or cos x = 0 (x = π/2). Solutions: <b>x = 0, π/2</b>.</p>
'''

U = '''
<h2 id="deep-unit">How to use this unit</h2>
<p>Unit 8 is about rewriting. Every identity here is a way to change the form of an expression without changing its value, and the skill being learned is choosing the right rewrite for the job: simplify, evaluate exactly, solve, or (in calculus) differentiate and integrate. Each topic below opens with a full explanation, figures and worked examples; the short notes and the worked-example bank follow.</p>
<ol>
<li><b>Fundamental Identities.</b> Reciprocal, quotient, Pythagorean, even/odd and cofunction identities, and finding all six values from one.</li>
<li><b>Verifying Identities.</b> What a proof is, the strategy list, conjugates, and how to show a statement is not an identity.</li>
<li><b>Sum and Difference.</b> sin(α ± β), cos(α ± β), tan(α ± β), where they come from, and exact values at 15° and 75°.</li>
<li><b>Double-Angle.</b> sin 2θ, the three forms of cos 2θ, tan 2θ, and the power-reducing forms.</li>
<li><b>Half-Angle.</b> sin(x/2), cos(x/2) with the sign chosen by the quadrant of x/2, and the sign-free tan(x/2).</li>
<li><b>Product-to-Sum and Sum-to-Product.</b> Turning products into sums and back, and beats.</li>
</ol>
<p><b>What to be able to do when you finish.</b> Recite the fundamental, sum/difference and double-angle identities; derive the rest; verify an identity cleanly from one side; evaluate trig functions exactly at 15°, 22.5°, 75° and similar angles.</p>
<p>A word on how it connects: Unit 9 uses these identities to solve trigonometric equations, and in calculus the power-reducing and product-to-sum forms are the standard tools for trigonometric integrals.</p>
<div class="cm-meta"><button onclick="openPractice((secById('PC 8') || {}).g, 'PC 8')">Practice unit 8</button></div>
'''

pages = {k: v for k, v in T.items()}
pages['pc:08-trigonometric-identities'] = U
json.dump(pages, open('pc8.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print({k: len(v.split()) for k, v in pages.items()})
