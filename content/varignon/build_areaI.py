# builds areaI.html: long chapter notes for Varignon, App. A. Run from this folder.
from nb import *
b = t(20, 26, 'Same area, different resistance to bending', 'ti')
for ox, w, h, l in ((60, 120, 30, '1×'), (240, 60, 60, '4×'), (360, 30, 120, '16×')):
    b += rect(ox, 120 - h / 2, w, h, 'body', 0) + dpoly([(ox - 14, 120), (ox + w + 14, 120)], AMB, 1.4) + t(ox + w / 2, 206, l, 'ti', 'middle')
b += rect(440, 62, 80, 12, 'body', 0) + rect(440, 166, 80, 12, 'body', 0) + rect(475, 74, 10, 92, 'body', 0) + dpoly([(426, 120), (534, 120)], AMB, 1.4)
I1 = 120 * 30 ** 3 / 12; I4 = (80 * 116 ** 3 - 70 * 92 ** 3) / 12; A4 = 80 * 12 * 2 + 920
b += t(480, 206, '%.0f× (with %.0f%% of the area)' % (I4 / I1, 100 * A4 / 3600), 'ti', 'middle')
b += notes(580, 90, ['*I = ∫y² dA', 'area far from the', 'axis counts most', '*2× the distance:', '*4× the effect'], 20)
fig1 = fig(1, svg(700, 220, 'A flat plank, a square, an upright plank and an I-section with their area moments of inertia compared', b), 'A plank on edge is 16 times as stiff as the same plank lying flat, for these proportions.')
b = t(20, 26, 'The parallel-axis theorem', 'ti')
b += '<path d="M70,110 Q90,50 170,60 Q250,66 240,112 Q226,152 150,148 Q74,150 70,110 Z" class="body"/>' + circle(158, 104, 5, 'dt2') + t(166, 98, 'C', 'ti') + dpoly([(40, 104), (290, 104)], AMB, 1.6) + ct(296, 108, 'x_C (through the centroid)', AMB, 'start', 12, True) + col(40, 200, 290, 200, SKY, 2) + ct(296, 204, 'x (parallel)', SKY, 'start', 12, True) + dim(262, 104, 262, 200, 'd', GREY, 0, 'start', 6, 4)
b += notes(490, 90, ['*I_x = Ī + A d²', 'Ī is about the centroidal axis,', 'and it is the smallest of all', 'parallel axes', 'd = distance between the axes'])
fig2 = fig(2, svg(700, 218, 'An area with an axis through its centroid and a parallel axis at distance d', b), 'You can go from the centroid out, or from outside back to the centroid with Ī = I − Ad². Never directly between two outside axes.')
Yc = 244000 / 3600
b = t(20, 26, 'T-section: find the centroid, then shift each part', 'ti')
ox, oy, k = 60, 210, 1.5
b += rect(ox + 40 * k, oy - 80 * k, 20 * k, 80 * k, 'body', 0) + rect(ox, oy - 100 * k, 100 * k, 20 * k, 'body', 0)
cy = oy - Yc * k; b += dpoly([(ox - 20, cy), (ox + 230, cy)], AMB, 1.8) + ct(ox + 236, cy + 4, 'Ȳ = 67.8', AMB, 'start', 12, True) + circle(ox + 50 * k, oy - 90 * k, 4, 'dt2') + circle(ox + 50 * k, oy - 40 * k, 4, 'dt2')
b += dim(ox + 184, cy, ox + 184, oy - 90 * k, '22.2', GREY, 0, 'start', 6, 4) + dim(ox + 120, cy, ox + 120, oy - 40 * k, '27.8', GREY, 0, 'start', 6, 4)
If = 100 * 20 ** 3 / 12 + 2000 * (90 - Yc) ** 2; Iw = 20 * 80 ** 3 / 12 + 1600 * (Yc - 40) ** 2
b += notes(400, 80, ['*flange 100 × 20: Ī = 0.067, Ad² = %.3f' % (2000 * (90 - Yc) ** 2 / 1e6), '*web 20 × 80: Ī = 0.853, Ad² = %.3f' % (1600 * (Yc - 40) ** 2 / 1e6), '*I = %.2f × 10⁶ mm⁴' % ((If + Iw) / 1e6), 'the flange counts almost only', 'through its distance'])
fig3 = fig(3, svg(700, 226, 'A T-section with its centroidal axis and the distances from that axis to the centroids of the flange and the web', b), 'All values in millimeters. The terms are in 10⁶ mm⁴.')
It = (If + Iw) / 1e6
html = f'''<h4>What this topic is for</h4>
<p>Hold a ruler flat over a gap and press: it bends. Turn it on edge and it hardly moves. The material and the area are the same; what changed is <b>how far the area lies from the bending axis</b>. The area moment of inertia I measures exactly that. You need it for beams, columns, submerged plates and shafts.</p>
<h4>1. Definition</h4>
{fig1}
{eq('I_x = ∫y² dA', 'I_y = ∫x² dA', 'J_O = ∫r² dA = I_x + I_y')}
{ul('It comes up whenever a stress grows in proportion to the distance from an axis: force p dA with p = ky, moment y·ky dA.', 'It is always positive, and its unit is length to the fourth power (mm⁴, m⁴, in.⁴).', 'It depends on the axis. Say which one.', 'It is <b>not</b> the mass moment of inertia of dynamics, although the math looks alike.')}
<h4>2. Basic results</h4>
{table(['Shape', 'About its centroid', 'About its base'], ['rectangle b × h', 'bh³/12', 'bh³/3'], ['triangle', 'bh³/36', 'bh³/12'], ['circle, radius r', 'πr⁴/4 (J = πr⁴/2)', ''], ['half circle', '0.110r⁴', 'πr⁴/8'])}
<p>The dimension with the cube is the one <b>perpendicular</b> to the axis. For the integral choose strips <b>parallel</b> to the axis, so that all points of a strip have the same y. With strips across the axis, use the rectangle result: dI = ⅓y³ dx.</p>
<h4>3. Parallel-axis theorem</h4>
{fig2}
<p>Why: ∫(y + d)² dA = ∫y² dA + 2d∫y dA + d²A, and the middle term is zero because y is measured from the centroid.</p>
<h4>4. Radius of gyration</h4>
{eq('k = √(I/A)')}
<p>All the area placed at the distance k would have the same I. It is used for columns, which buckle about the axis with the smallest k. For parallel axes k² = k̄² + d².</p>
<h4>5. Composite sections</h4>
{fig3}
<ol><li>Find the centroid, if the axis through it is asked for.</li><li>List Ī, A and d of each part (d from the part’s centroid to the common axis).</li><li>Add Ī + Ad². Holes are negative.</li></ol>
<h4>6. Worked examples</h4>
''' + ex(1, 'Rectangle by integration', 'Find I about the base.', 'dA = b dy. I = ∫₀ʰ y² b dy = <b>bh³/3</b>. Shift to the centroid: bh³/3 − bh(h/2)² = <b>bh³/12</b> ✓.') \
 + ex(2, 'Plank', 'A 40 × 200 mm plank: compare on edge and flat.', 'On edge: 40(200)³/12 = <b>26.7 × 10⁶ mm⁴</b>. Flat: 200(40)³/12 = <b>1.07 × 10⁶ mm⁴</b>. The ratio is (200/40)² = 25.') \
 + ex(3, 'T-section', 'The section of Figure 3 (centroid at 67.8 mm).', f'Flange: 0.067 + {2000 * (90 - Yc) ** 2 / 1e6:.3f}. Web: 0.853 + {1600 * (Yc - 40) ** 2 / 1e6:.3f}. I = <b>{It:.2f} × 10⁶ mm⁴</b>. k = √({It:.2f} × 10⁶/3600) = <b>{math.sqrt(It * 1e6 / 3600):.1f} mm</b>.') \
 + ex(4, 'Hollow box', 'Outside 100 × 150 mm, wall 10 mm.', f'Both rectangles share the centroid, so subtract: [100(150)³ − 80(130)³]/12 = <b>{(100 * 150 ** 3 - 80 * 130 ** 3) / 12e6:.1f} × 10⁶ mm⁴</b>.') \
 + ex(5, 'Pipe', 'Outer radius 50 mm, inner 45 mm. Find J and I.', f'J = (π/2)(50⁴ − 45⁴) = <b>{math.pi / 2 * (50 ** 4 - 45 ** 4) / 1e6:.2f} × 10⁶ mm⁴</b>. By symmetry I = J/2 = <b>{math.pi / 4 * (50 ** 4 - 45 ** 4) / 1e6:.2f} × 10⁶ mm⁴</b>.') \
 + ex(6, 'Between two outside axes', 'An area of 500 mm² has I = 1.00 × 10⁶ mm⁴ about an axis 40 mm from its centroid. Find I about a parallel axis 60 mm from the centroid.', 'Ī = 1.00 × 10⁶ − 500(1600) = 0.20 × 10⁶. Then I = 0.20 × 10⁶ + 500(3600) = <b>2.00 × 10⁶ mm⁴</b>.') \
 + ex(7, 'Under a parabola', 'I_x of the region under y = h(x/a)², from 0 to a.', 'dI = ⅓y³ dx: I = (h³/3a⁶)∫x⁶ dx = <b>ah³/21</b>.') + f'''
<h4>7. Common mistakes</h4>
{ul('Cubing the wrong side of a rectangle.', 'Shifting from an axis that is not through the centroid.', 'Adding Ī values without the Ad² terms.', 'Adding radii of gyration. Add I and A, then take the root.', 'Subtracting parts that are not about the same axis.')}
<h4>8. Check yourself</h4>
{ul('All lengths double. What happens to I? (16 times.)', 'Why does an I-beam have flanges? (They put area far from the axis.)', 'About which axis is I the smallest among parallel ones? (The one through the centroid.)')}
<h4>Summary</h4>
<p>I = ∫(distance)² dA. Know bh³/12, bh³/36 and πr⁴/4. Shift with I = Ī + Ad², always through the centroid, and add the parts of a composite section. J = I_x + I_y and k = √(I/A).</p>
'''
finish('areaI', html)
