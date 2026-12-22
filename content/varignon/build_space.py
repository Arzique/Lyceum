# builds space.html: long chapter notes for Varignon, Art. 4/5 (space trusses). Run from this folder.
from nb import *
def pr(x, y, z, ox, oy, k): return (ox + k * (y * .95 - x * .55), oy - k * (z - x * .38 - y * .12) + 0)
b = t(20, 26, 'The tetrahedron is the building block in space', 'ti')
A, B_, C, D_ = (55, 180), (150, 210), (200, 160), (125, 70)
E = (270, 90)
for a, c in ((A, B_), (B_, C), (A, D_), (B_, D_), (C, D_)): b += bar(*a, *c, 5, '#94a3b8')
b += dpoly([A, C], '#94a3b8', 3) + ''.join(circle(*q, 5, 'dt2') for q in (A, B_, C, D_))
b += t(125, 240, '6 bars, 4 joints', 'ti', 'middle')
ox = 270
Q = [(x + ox, y) for x, y in (A, B_, C, D_)]; E = (250 + ox, 90)
for a, c in ((0, 1), (1, 2), (0, 3), (1, 3), (2, 3)): b += bar(*Q[a], *Q[c], 5, '#94a3b8')
b += dpoly([Q[0], Q[2]], '#94a3b8', 3)
for q in (Q[1], Q[2], Q[3]): b += bar(*q, *E, 5, TEAL)
b += ''.join(circle(*q, 5, 'dt2') for q in Q + [E]) + t(E[0] + 10, E[1] - 6, 'new joint', 'sm') + t(125 + ox, 240, '+ 3 bars, + 1 joint', 'ti', 'middle')
b += notes(570, 120, ['*m + 6 = 3j', '6 + 6 = 3(4) ✓', '9 + 6 = 3(5) ✓'])
fig1 = fig(1, svg(700, 252, 'A tetrahedron of six bars and the same tetrahedron with a fifth joint attached by three new bars', b), 'Two bars could still swing about the line through their far ends. The third bar stops that.')

b = t(20, 26, 'One joint, three bars, three equations', 'ti')
R = 3; pts = {'A': (3, 0, 0), 'B': (-1.5, 2.598, 0), 'C': (-1.5, -2.598, 0), 'D': (0, 0, 4)}
P = {n: pr(*v, 190, 212, 32) for n, v in pts.items()}; O = pr(0, 0, 0, 190, 212, 32)
b += dpoly([P['A'], P['B'], P['C'], P['A']], '#475569', 1.2) + dpoly([O, P['D']], GREY, 1.4)
for n in 'ABC': b += bar(*P['D'], *P[n], 6, PINK) + circle(*P[n], 5, 'dt2') + t(P[n][0] + (12 if n == 'B' else -12), P[n][1] + 16, n, 'ti', 'middle')
b += circle(*P['D'], 6, 'dt2') + t(P['D'][0] - 14, P['D'][1] - 4, 'D', 'ti', 'end') + carrow(P['D'][0], P['D'][1] - 48, P['D'][0], P['D'][1] - 9, AMB) + ct(P['D'][0] + 8, P['D'][1] - 34, '12 kN', AMB, 'start', 12, True)
dx = pr(1.6, 0, 4, 190, 212, 32); b += carrow(P['D'][0] - 5, P['D'][1] + 4, dx[0] - 8, dx[1] + 5, SKY) + ct(dx[0] - 14, dx[1] + 14, '6 kN (x)', SKY, 'end', 12, True)
b += notes(400, 74, ['*D (0, 0, 4), feet on a circle, R = 3 m', '*each bar is 5 m long', '*n_DA = (0.6, 0, −0.8)', '*n_DB = (−0.3, 0.52, −0.8)', '*n_DC = (−0.3, −0.52, −0.8)', 'ΣF_y: DB = DC', '*DA = 11.67 kN C', '*DB = DC = 1.67 kN C'])
fig2 = fig(2, svg(700, 284, 'A tripod with feet A, B and C and apex D carrying a vertical load of 12 and a horizontal load of 6 kilonewtons', b), 'The horizontal load points toward foot A, so bar DA takes most of the compression.')
A_, Bv = -35 / 3, -5 / 3
assert abs(.6 * A_ - .6 * Bv + 6) < 1e-9 and abs(-.8 * (A_ + 2 * Bv) - 12) < 1e-9
m2 = (0, 0)
html = f'''<h4>What this article is for</h4>
<p>Towers, cranes, stage lighting rigs and roof grids are trusses that do not lie in one plane. The ideas of the last three articles carry over with one more dimension: a third force equation at each joint, and a tetrahedron instead of a triangle.</p>
<h4>1. The model</h4>
<p>Members are straight two-force bars, loads act at the joints, and the joints behave like <b>balls and sockets</b>, which pass forces but no couples. Real welded joints are stiffer, but if the center lines of the bars meet at one point the model works well.</p>
{fig1}
<h4>2. Counting</h4>
{eq('m + 6 = 3j')}
<p>Each of the j joints gives three equations. The unknowns are m bar forces and six reactions. If m + 6 &gt; 3j there are extra bars (statically indeterminate). If m + 6 &lt; 3j the structure can move. The count is <b>necessary, not sufficient</b>: the bars and the supports must also be placed well. Six support links that all cross one line, or are all parallel, cannot hold the truss.</p>
<h4>3. Method of joints in space</h4>
<ol><li>Find the reactions from the whole, with six equations, if you need them.</li><li>Pick a joint with at most <b>three</b> unknown bars.</li><li>Write a unit vector along each bar, <b>from the joint toward the other end</b>. Then a positive F means tension.</li><li>Set the vector sum to zero and solve the three scalar equations.</li></ol>
{eq('F₁n₁ + F₂n₂ + F₃n₃ + L = 0', 'n = (Δx, Δy, Δz)/length')}
{fig2}
<h4>4. Shortcuts</h4>
{ul('<b>Zero-force bars:</b> if all bars but one at an unloaded joint lie in a plane, the one out of the plane is zero. If only three bars that are not in one plane meet at an unloaded joint, all three are zero.', '<b>Symmetry:</b> mirror-image bars under a symmetric load have equal forces.', '<b>Moment about a line:</b> choose an axis that cuts the lines of all unknowns but one. This is the space version of the method of sections, with up to six unknowns and six equations.')}
<h4>5. Worked examples</h4>
''' + ex(1, 'Symmetric tripod', 'The tripod of Figure 2 with the 12 kN load only.', 'By symmetry the bars are equal. ΣF_z: 3F(4/5) = 12, F = <b>5.0 kN C</b> each.') \
 + ex(2, 'Tripod with a side load', 'Add the 6 kN load in the +x direction.', 'Unknown tensions a, b, c. y: 0.52b − 0.52c = 0, so b = c. x: 0.6a − 0.3b − 0.3c + 6 = 0, or a − b = −10. z: −0.8(a + 2b) − 12 = 0, or a + 2b = −15.', 'Subtract: 3b = −5, b = c = <b>−1.67 kN</b> and a = <b>−11.67 kN</b>, all compression.') \
 + ex(3, 'When does a leg lift?', 'How large can the side load P be before bars DB and DC go into tension?', 'With P: a − b = −P/0.6 and a + 2b = −15. b = (−15 + P/0.6)/3 = 0 when P = <b>9.0 kN</b>. Beyond that the feet at B and C must be anchored.') \
 + ex(4, 'Counting', 'A tower has 12 joints and 30 bars and stands on six proper support links.', 'm + 6 = 36 = 3(12) ✓: statically determinate, if the bars are well placed.') \
 + ex(5, 'Bracket on a wall', 'Joint D is 4 m out from a wall (x). Bars run to A (0, 3, 0), B (0, −3, 0) and C (0, 0, 3), and D is at (4, 0, 0). A 9.0 kN load hangs from D (−z). Find the bars.', 'n_DC = (−4, 0, 3)/5. ΣF_z: F_C(3/5) = 9, F_C = <b>15 kN T</b>. y: F_A = F_B. n_DA = (−4, 3, 0)/5. x: −(4/5)(2F_A) − (4/5)(15) = 0, F_A = F_B = <b>−7.5 kN</b>, compression.') + f'''
<h4>6. Common mistakes</h4>
{ul('Using m + 3 = 2j.', 'Forgetting to divide by the length, so the direction vector is not a unit vector.', 'Pointing unit vectors in different senses for different bars. Always go away from the joint.', 'Starting at a joint with four unknown bars.')}
<h4>7. Check yourself</h4>
{ul('How many equations does one joint give? (Three.)', 'Three bars at an unloaded joint lie in one plane, and a fourth sticks out. What is the force in the fourth? (Zero.)', 'Why must a camera tripod have three legs that are not in one plane? (Otherwise nothing resists a push perpendicular to that plane.)')}
<h4>Summary</h4>
<p>Space trusses grow from a tetrahedron by three bars per new joint, so m + 6 = 3j. Each joint gives ΣF = 0 as a vector: write every bar force as F times a unit vector away from the joint, start where three or fewer are unknown, and use symmetry and zero-force rules first.</p>
'''
finish('space', html)
