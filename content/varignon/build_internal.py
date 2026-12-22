# builds internal.html: long chapter notes for Varignon, Art. 5/7 (shear and moment). Run from this folder.
from nb import *
b = t(20, 26, 'Cut the beam: three internal effects appear', 'ti')
b += rect(40, 110, 200, 30, 'body', 0) + carrow(60, 196, 60, 144, SKY) + ct(68, 192, 'A', SKY, 'start', 13, True) + carrow(140, 60, 140, 106, PINK) + ct(148, 72, 'load', PINK, 'start', 12, True)
b += carrow(248, 102, 248, 156, AMB, 2.8) + ct(248, 174, 'V', AMB, 'middle', 14, True) + spin(262, 125, 30, -60, 60, VIO) + ct(300, 129, 'M', VIO, 'start', 14, True)
b += rect(430, 110, 200, 30, 'body', 0) + carrow(610, 196, 610, 144, SKY) + ct(602, 192, 'B', SKY, 'end', 13, True) + carrow(422, 148, 422, 94, AMB, 2.8) + ct(422, 86, 'V', AMB, 'middle', 14, True) + spin(408, 125, 30, 240, 120, VIO) + ct(370, 129, 'M', VIO, 'end', 14, True)
b += t(140, 226, 'left piece: V down, M counterclockwise', 'ti', 'middle') + t(520, 226, 'right piece: the opposite', 'ti', 'middle')
fig1 = fig(1, svg(700, 240, 'A beam cut in two with positive shear force and bending moment drawn on both cut faces', b), 'These directions are <b>positive</b>. Draw them this way every time and let the algebra give the sign.')
b = t(20, 26, 'What the signs look like', 'ti')
for ox, d, nm, c in ((40, 1, 'M positive: sags (smile)', TEAL), (370, -1, 'M negative: hogs (frown)', PINK)):
    b += '<path d="M%d,%d Q%d,%d %d,%d L%d,%d Q%d,%d %d,%d Z" class="body"/>' % (ox, 90, ox + 130, 90 + 44 * d, ox + 260, 90, ox + 260, 126, ox + 130, 126 + 44 * d, ox, 126)
    yy = 108 + 22 * d; b += t(ox + 130, yy - 4, 'squeezed' if d > 0 else 'stretched', 'sm', 'middle') + t(ox + 130, yy + 12, 'stretched' if d > 0 else 'squeezed', 'sm', 'middle') + ct(ox + 130, 178, nm, c, 'middle', 13, True)
fig2 = fig(2, svg(700, 192, 'A beam bent into a smile with its bottom stretched and a beam bent into a frown with its top stretched', b), 'Concrete is weak in tension, so the steel bars go where the beam is stretched. The sign of M tells the builder which side.')
# example beam: 8 m simple, uniform 3 kN/m on first 4 m, 12 kN at x=6
Rb = (12 * 2 + 12 * 6) / 8; Ra = 24 - Rb
V = lambda x: Ra - 3 * min(x, 4) - (12 if x > 6 else 0)
def M(x): return Ra * x - 1.5 * x * x if x <= 4 else Ra * x - 12 * (x - 2) - (12 * (x - 6) if x > 6 else 0)
assert abs(M(8)) < 1e-9 and Ra == 12
ox, s = 80, 50; b = t(20, 26, 'Load, shear and moment, one under the other', 'ti')
Y = 90; b += fillp([(ox, 90), (ox, 58), (ox + 200, 58), (ox + 200, 90)], SKY, .18) + cpoly([(ox, 58), (ox + 200, 58)], SKY, 2) + ''.join(carrow(ox + 25 * i, 58, ox + 25 * i, 88, SKY, 1.4) for i in range(9)) + ct(ox + 100, 50, '3 kN/m', SKY, 'middle', 12, True) + rect(ox, 90, 400, 9, 'body', 0) + carrow(ox + 300, 46, ox + 300, 88, PINK, 2.8) + ct(ox + 308, 58, '12 kN', PINK, 'start', 12, True) + pin(ox, 99) + roller(ox + 400, 99) + t(ox - 24, 96, 'A', 'ti', 'end') + t(ox + 424, 96, 'B', 'ti')
v0, kv = 200, 3.6; pts = [(0, 12), (4, 0), (6, 0), (6, -12), (8, -12)]
pv = [(ox + s * x, v0 - kv * v) for x, v in pts]
b += fillp([(ox, v0)] + pv + [(ox + 400, v0)], AMB, .2) + cpoly([(ox, v0)] + pv + [(ox + 400, v0)], AMB, 2.4) + line(ox, v0, ox + 420, v0) + t(ox - 30, v0 + 4, 'V', 'ti', 'end') + ct(ox - 6, v0 - kv * 12 + 4, '12', AMB, 'end') + ct(ox + 350, v0 + kv * 12 + 16, '−12 kN', AMB, 'middle') + ct(ox + 66, v0 - 12, '+24', AMB, 'middle', 12, True) + ct(ox + 350, v0 + 26, '−24', AMB, 'middle', 12, True)
m0, km = 350, 3.0; pm = [(ox + s * i / 10, m0 - km * M(i / 10)) for i in range(81)]
b += fillp([(ox, m0)] + pm + [(ox + 400, m0)], VIO, .22) + cpoly(pm, VIO, 2.6) + line(ox, m0, ox + 420, m0) + t(ox - 30, m0 + 4, 'M', 'ti', 'end') + ct(ox + 250, m0 - km * 24 - 8, '24 kN·m', VIO, 'middle', 12, True) + ct(ox + 60, m0 - 14, 'parabola', VIO, 'middle') + ct(ox + 250, m0 - 26, 'flat (V = 0)', VIO, 'middle') + ct(ox + 332, m0 - 12, 'line', VIO, 'middle')
for x in (4, 6): b += dpoly([(ox + s * x, 102), (ox + s * x, m0)], GREY, 1)
b += notes(530, 150, ['*slope of V = −w', '*slope of M = V', '*jump of V = point force', '*ΔM = area under V', 'uniform w: V is a line,', 'M is a parabola', '*V = 0: M is extreme'], 24)
fig3 = fig(3, svg(700, 366, 'An eight meter beam with a uniform load on its left half and a point load, with its shear diagram and moment diagram drawn below', b), 'Read it from left to right. V starts at the reaction 12, falls 3 for each meter, stays at zero, jumps down 12 and is closed by B.')
html = f'''<h4>What this article is for</h4>
<p>A shelf does not break at its supports. It breaks in the middle, because that is where it is bent most. To design a beam you must know what happens <b>inside</b> it at every point: how hard one half shears against the other, and how hard it is bent. The two diagrams of this article show that at a glance.</p>
<h4>1. Internal effects</h4>
{fig1}
<p>Cut the beam at x. For the left piece to stay in equilibrium, the other piece must act on it with a <b>shear force V</b>, a <b>bending moment M</b> and, if there are loads along the beam, an axial force P. In space a twisting moment T (torsion) can also occur.</p>
{fig2}
<h4>2. Method 1: cut and solve</h4>
<ol><li>Find the reactions.</li><li>Divide the beam into intervals. A new interval starts at each point force, couple, support, and start or end of a distributed load.</li>
<li>Cut in each interval at a general x. Keep the easier piece.</li>
<li>Replace the distributed load on the <b>kept piece only</b> by its resultant.</li>
<li>ΣF_y = 0 gives V(x). ΣM about the <b>cut</b> gives M(x).</li></ol>
<h4>3. Method 2: use the relations</h4>
<p>Equilibrium of a slice dx gives two relations that let you sketch the diagrams with hardly any algebra:</p>
{eq('dV/dx = −w', 'dM/dx = V')}
{eq('ΔV = −(area under w)', 'ΔM = area under V')}
{table(['At this point', 'V', 'M'], ['point force F down', 'jumps down by F', 'has a corner'], ['clockwise couple C', 'no change', 'jumps up by C'], ['no load on a stretch', 'constant', 'straight line'], ['uniform load', 'straight line', 'parabola'], ['triangular load', 'parabola', 'cubic'])}
<p>M has its largest value where V passes through <b>zero</b>, or at a support or couple. At a free end and at an end pin without a couple, M = 0.</p>
<h4>4. Reading a full example</h4>
{fig3}
<h4>5. Worked examples</h4>
''' + ex(1, 'The beam of Figure 3', 'An 8 m simple beam, 3 kN/m over the first 4 m, and 12 kN at 6 m.', 'B(8) = 12(2) + 12(6) = 96, B = 12 kN, A = 12 kN.', 'For 0 &lt; x &lt; 4: V = 12 − 3x, M = 12x − 1.5x². At x = 4: V = 0 and M = 48 − 24 = <b>24 kN·m</b>.', 'For 4 &lt; x &lt; 6: V = 0, M = 24. For 6 &lt; x &lt; 8: V = −12, M = 12(8 − x), which falls to 0 at B ✓.') \
 + ex(2, 'Point load at midspan', 'Simple beam, span L, load P in the middle.', 'V = +P/2, then −P/2. M_max = (P/2)(L/2) = <b>PL/4</b>.') \
 + ex(3, 'Uniform load', 'Simple beam, w over the full span.', 'V = wL/2 − wx, zero at L/2. M_max = area of the triangle = ½(L/2)(wL/2) = <b>wL²/8</b>. That is half of what the same total load gives when concentrated at midspan.') \
 + ex(4, 'Cantilever', 'Fixed at the left, length L, load P at the free end.', 'V = <b>+P</b> all along. M = −P(L − x): largest at the wall, <b>−PL</b>. The top is stretched.') \
 + ex(5, 'Overhang', 'A beam with A at 0 and B at 6 m, 3 kN/m from 0 to 4 m, and 6 kN at 7 m (A = 7 kN, B = 11 kN).', f'V = 7 − 3x is zero at x = 2.33 m. M there = 7(2.33) − 1.5(2.33)² = <b>{7 * 7 / 3 - 1.5 * (7 / 3) ** 2:.2f} kN·m</b>. At B: M = −6(1) = <b>−6 kN·m</b>. The beam sags on the left and hogs at B.') \
 + ex(6, 'A couple in the middle', 'A clockwise couple of 12 kN·m acts at the middle of a 6 m simple beam.', 'The reactions form a couple: 12/6 = 2 kN, down at A and up at B. V = −2 everywhere. M goes from 0 to −6, jumps up by 12 to +6, and returns to 0.') \
 + ex(7, 'Triangular load', 'w = w₀x/L on a simple beam.', 'A = w₀L/6. V = w₀L/6 − w₀x²/(2L), zero at x = L/√3 = <b>0.577L</b>. M_max = w₀L²/(9√3) = <b>0.0642w₀L²</b>.') + f'''
<h4>6. Common mistakes</h4>
{ul('Replacing the whole distributed load by its resultant <b>before</b> cutting.', 'Taking moments about the support instead of the cut.', 'Changing the positive directions from one interval to the next.', 'Forgetting that the diagrams must close: V and M return to 0 at the right end.', 'Looking for M_max only where V = 0, and missing a support of an overhanging beam.', 'Drawing a jump in M at a point force. Only couples do that.')}
<h4>7. Check yourself</h4>
{ul('V is constant at 5 kN over 3 m. How much does M change? (+15 kN·m.)', 'What does the V diagram look like under a uniform load? (A straight line of slope −w.)', 'M is constant over a stretch. What is V? (Zero.)', 'Why do long cantilevers get thicker toward the wall? (M is largest there.)')}
<h4>Summary</h4>
<p>Cut, draw V and M in their positive directions, and use ΣF_y and ΣM about the cut. The slope of V is −w and the slope of M is V. Point forces make V jump, couples make M jump. The greatest bending moment occurs where V crosses zero, or at a support or couple.</p>
'''
finish('internal', html)
