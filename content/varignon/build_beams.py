# builds beams.html: long chapter notes for Varignon, Art. 5/6. Run from this folder.
from nb import *
def load(x0, x1, y, h0, h1, col=SKY, n=None):
    n = n or max(3, int((x1 - x0) / 20)); s = fillp([(x0, y), (x0, y - h0), (x1, y - h1), (x1, y)], col, .18) + cpoly([(x0, y - h0), (x1, y - h1)], col, 2)
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n; h = h0 + (h1 - h0) * i / n
        if h > 12: s += carrow(x, y - h, x, y - 2, col, 1.4)
    return s
b = t(20, 26, 'Replace each block of load by one force at its centroid', 'ti')
for i, (h0, h1, R, d, nm) in enumerate(((46, 46, 'wL', .5, 'L/2'), (0, 60, '½ w₀L', 2 / 3, '2L/3'), (28, 64, '', 0, ''))):
    ox = 30 + i * 225; b += load(ox, ox + 170, 130, h0, h1) + rect(ox, 130, 170, 9, 'body')
    if i < 2: b += carrow(ox + 170 * d, 58, ox + 170 * d, 128, PINK, 3) + ct(ox + 170 * d + 6, 56, 'R = ' + R, PINK, 'middle' if i == 0 else 'start', 13, True) + dim(ox, 160, ox + 170 * d, 160, nm, AMB, 0, 'middle', 0, 16)
    else: b += dpoly([(ox, 102), (ox + 170, 102)], AMB, 1.8) + carrow(ox + 85, 72, ox + 85, 128, PINK, 3) + carrow(ox + 113, 54, ox + 113, 128, VIO, 3) + t(ox + 85, 176, 'rectangle at L/2', 'sm', 'middle') + t(ox + 85, 192, '+ triangle at 2L/3', 'sm', 'middle')
b += t(115, 206, 'uniform', 'ti', 'middle') + t(340, 206, 'triangular', 'ti', 'middle') + t(565, 212, 'trapezoid', 'ti', 'middle')
fig1 = fig(1, svg(700, 222, 'Uniform, triangular and trapezoidal loads on beams with their resultants', b), 'R is the area of the load picture and acts through the centroid of that area.')
b = t(20, 26, 'Beam types', 'ti')
def bm(ox, y, L=170): return rect(ox, y, L, 9, 'body')
def sup(x, y): return pin(x, y)
Y = 80
b += bm(30, Y) + pin(36, Y + 9) + roller(194, Y + 9) + t(115, Y - 12, 'simply supported', 'ti', 'middle')
b += wall(260, 56, 114) + bm(260, Y) + t(345, Y - 12, 'cantilever', 'ti', 'middle')
b += bm(490, Y) + pin(496, Y + 9) + roller(610, Y + 9) + t(575, Y - 12, 'overhanging', 'ti', 'middle')
Y = 180
b += wall(30, 156, 214) + bm(30, Y) + roller(194, Y + 9) + ct(115, Y - 12, 'propped (4 unknowns)', PINK, 'middle', 13, True)
b += wall(260, 156, 214) + bm(260, Y) + wall(430, 156, 214, 1) + ct(345, Y - 12, 'fixed at both ends (6)', PINK, 'middle', 13, True)
b += bm(490, Y) + pin(496, Y + 9) + roller(575, Y + 9) + roller(654, Y + 9) + ct(575, Y - 12, 'continuous (4)', PINK, 'middle', 13, True)
fig2 = fig(2, svg(700, 230, 'Three statically determinate beams and three statically indeterminate beams', b), 'Top row: three unknown reactions, solvable now. Bottom row: too many unknowns. Mechanics of materials adds the stiffness that is needed.')
b = t(20, 26, 'Example 1', 'ti')
ox, s = 60, 62; Y = 130
b += load(ox, ox + 4 * s, Y, 34, 34) + load(ox + 4 * s, ox + 7 * s, Y, 0, 0, SKY, 1) + bm(ox, Y, 7 * s) + pin(ox + 4, Y + 9) + roller(ox + 6 * s, Y + 9) + carrow(ox + 7 * s, 80, ox + 7 * s, Y - 2, PINK, 2.8) + ct(ox + 7 * s + 8, 96, '6 kN', PINK, 'start', 13, True) + ct(ox + 2 * s, 84, '3 kN/m', SKY, 'middle', 13, True)
b += dim(ox, 186, ox + 4 * s, 186, '4 m', GREY, 0, 'middle', 0, -6) + dim(ox + 4 * s, 186, ox + 6 * s, 186, '2 m', GREY, 0, 'middle', 0, -6) + dim(ox + 6 * s, 186, ox + 7 * s, 186, '1 m', GREY, 0, 'middle', 0, -6) + t(ox - 14, 126, 'A', 'ti', 'end') + t(ox + 6 * s, 122, 'B', 'ti', 'middle')
b += notes(546, 110, ['*R = 12 kN at 2 m', 'B = (24 + 42)/6', '*B = 11 kN', '*A = 7 kN'])
fig3 = fig(3, svg(700, 206, 'Overhanging beam with a uniform load of 3 kilonewtons per meter over 4 meters and a 6 kilonewton load at the overhanging end', b), 'The resultant 12 kN stands in the middle of the loaded 4 m, not in the middle of the beam.')
html = f'''<h4>What this article is for</h4>
<p>A beam is a long bar that carries loads across its length: floor joists, bridge girders, axles, wings. Before you can ask how strong it must be, you need the forces from its supports. This is ordinary equilibrium with one new step: turning <b>distributed loads</b> into single forces.</p>
<h4>1. Distributed loads</h4>
<p>Load intensity w is force per length (N/m, kN/m, lb/ft). A stretch dx carries w dx. Add up, and use the principle of moments to place the resultant:</p>
{eq('R = ∫w dx', 'x̄ = ∫x w dx / R')}
<p>These are the area and the centroid of the load diagram.</p>
{fig1}
{ul('Split a trapezoid into a rectangle and a triangle, or into two triangles.', 'A triangle’s resultant is L/3 from its <b>tall</b> end.', 'A gap or a jump in w means separate blocks.', 'If w = f(x) is a curve, integrate.')}
<h4>2. Beam types</h4>
{fig2}
<h4>3. Finding the reactions</h4>
<ol><li>Draw the beam free of its supports: a pin gives two forces, a roller one, a fixed end two forces and a <b>couple</b>.</li>
<li>Replace each load block by its resultant.</li>
<li>Take moments about one support to get the other.</li>
<li>Use ΣF_y for the remaining one, and check with moments about another point.</li></ol>
<p>A beam with an <b>internal hinge</b> has one more unknown but also one more equation: the moment at the hinge is zero. Take it apart there and solve the piece with fewer unknowns first.</p>
<p>The resultant is good for <b>external</b> effects only. When you cut the beam in the next article, go back to the actual load and replace only the part on the piece you keep.</p>
<h4>4. Worked examples</h4>
{fig3}
''' + ex(1, 'Overhanging beam', 'The beam of Figure 3.', 'R = 3(4) = 12 kN at 2 m from A. ΣM_A: B(6) = 12(2) + 6(7) = 66, B = <b>11 kN</b>. ΣF_y: A = 18 − 11 = <b>7 kN</b>. Check about B: 7(6) − 12(4) + 6(1) = 0 ✓.') \
 + ex(2, 'Triangular load', 'A 6 m simple beam carries a load that grows from 0 at A to 4 kN/m at B.', 'R = ½(4)(6) = 12 kN at 4 m from A. B = 12(4)/6 = <b>8 kN</b>, A = <b>4 kN</b>.') \
 + ex(3, 'Trapezoid', 'The load runs from 2 kN/m at A to 5 kN/m at B over 6 m.', 'Rectangle: 12 kN at 3 m. Triangle: ½(3)(6) = 9 kN at 4 m. B = (36 + 36)/6 = <b>12 kN</b>, A = <b>9 kN</b>.') \
 + ex(4, 'Cantilever', 'Fixed at A, length 3 m, uniform 2 kN/m, plus 4 kN down at the free end.', 'V_A = 6 + 4 = <b>10 kN up</b>. M_A = 6(1.5) + 4(3) = <b>21 kN·m</b>, turning against the loads.') \
 + ex(5, 'Curved load', 'w = w₀ sin(πx/L) on a simple beam.', 'R = ∫w dx = <b>2w₀L/π</b>. By symmetry it acts at midspan, and each support takes w₀L/π.') \
 + ex(6, 'Beam with a hinge', 'Fixed at A, hinge at B 3 m away, roller at C 4 m further. Uniform 2 kN/m on BC only.', 'Piece BC is a simple beam: C = <b>4 kN</b>, and the hinge carries 4 kN. Piece AB has 4 kN down at its end: V_A = <b>4 kN</b>, M_A = 4(3) = <b>12 kN·m</b>.') \
 + ex(7, 'Load over the full beam or not', 'A 10 m simple beam has 1.5 kN/m from x = 6 m to 10 m.', 'R = 6 kN at x = 8 m. B = 6(8)/10 = <b>4.8 kN</b>, A = <b>1.2 kN</b>.') + f'''
<h4>5. Common mistakes</h4>
{ul('Putting the triangle’s resultant L/3 from the pointed end.', 'Using w itself as a force: 3 kN/m is not 3 kN.', 'Placing the resultant at midspan of the beam instead of the middle of the block.', 'Leaving out the couple at a fixed end.', 'Leaving the distributed load on the diagram <b>and</b> adding its resultant.')}
<h4>6. Check yourself</h4>
{ul('Which end of a triangular load takes the larger reaction? (The tall end.)', 'How many reactions has a cantilever in a plane? (Three.)', 'Can a support of an overhanging beam be pulled up? (Yes; then it needs a hold-down.)')}
<h4>Summary</h4>
<p>R is the area under the load diagram and acts at the centroid of that area. Replace blocks, take moments about a support, and finish with ΣF_y. A determinate plane beam has three reactions; with a hinge, split it. The resultant may be used only for external effects.</p>
'''
finish('beams', html)
