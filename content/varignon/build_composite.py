# builds composite.html: long chapter notes for Varignon, Art. 5/4. Run from this folder.
from nb import *
parts = [(120 * 20, 60, 10), (20 * 100, 10, 70)]
Aa = sum(p[0] for p in parts); X = sum(p[0] * p[1] for p in parts) / Aa; Y = sum(p[0] * p[2] for p in parts) / Aa
b = t(20, 26, 'An angle section is two rectangles', 'ti')
k = 1.35; ox, oy = 60, 224
p = lambda x, y: (ox + k * x, oy - k * y)
b += rect(*p(0, 20), 120 * k, 20 * k, 'body') + rect(*p(0, 120), 20 * k, 100 * k, 'body')
b += fillp([p(0, 0), p(120, 0), p(120, 20), p(0, 20)], SKY, .35) + fillp([p(0, 20), p(20, 20), p(20, 120), p(0, 120)], VIO, .4)
b += circle(*p(60, 10), 4, 'dt2') + ct(p(60, 10)[0] + 8, p(60, 10)[1] + 4, '1', SKY, 'start', 13, True) + circle(*p(10, 70), 4, 'dt2') + ct(p(10, 70)[0] + 20, p(10, 70)[1] + 4, '2', VIO, 'start', 13, True)
b += dpoly([p(60, 10), p(10, 70)], GREY, 1.2) + '<circle cx="%.1f" cy="%.1f" r="6" style="fill:%s"/>' % (*p(X, Y), AMB) + ct(p(X, Y)[0] + 10, p(X, Y)[1] - 6, 'C (%.1f, %.1f)' % (X, Y), AMB, 'start', 13, True)
b += carrow(ox, oy, ox + 200, oy, GREY, 1.4) + carrow(ox, oy, ox, oy - 176, GREY, 1.4) + t(ox + 206, oy + 4, 'x', 'sm') + t(ox - 6, oy - 172, 'y', 'sm', 'end') + dim(ox, 244, ox + 162, 244, '120 mm', GREY, 0, 'middle', 0, 16) + dim(36, oy, 36, oy - 162, '120', GREY, 0, 'end', -4, 0)
b += notes(380, 70, ['*part 1: A = 2400, center (60, 10)', '*part 2: A = 2000, center (10, 70)', 'x̄ = (2400·60 + 2000·10)/4400 = %.1f' % X, 'ȳ = (2400·10 + 2000·70)/4400 = %.1f' % Y, '*C is on the line joining 1 and 2,', '*nearer the larger part'])
fig1 = fig(1, svg(700, 270, 'An L-shaped section split into a horizontal and a vertical rectangle, with the centroid of each and the common centroid between them outside the material', b), 'All legs are 20 mm thick. The common centroid is off the material here, in the open corner.')

b = t(20, 26, 'A hole is a part with negative area', 'ti')
k = 1.1; bx, by = 40, 190
b += rect(bx, by - 100 * k, 160 * k, 100 * k, 'body') + '<circle cx="%.1f" cy="%.1f" r="%.1f" style="fill:#0f172a;stroke:%s;stroke-width:2"/>' % (bx + 115 * k, by - 50 * k, 30 * k, PINK)
Ah = math.pi * 900; Xh = (16000 * 80 - Ah * 115) / (16000 - Ah)
b += '<circle cx="%.1f" cy="%.1f" r="5.5" style="fill:%s"/>' % (bx + Xh * k, by - 50 * k, AMB) + ct(bx + Xh * k - 8, by - 50 * k - 8, 'C', AMB, 'end', 13, True) + dpoly([(bx + 80 * k, by - 100 * k), (bx + 80 * k, by)], GREY, 1.1)
b += t(bx + 80 * k, 210, 'middle of the plate', 'sm', 'middle') + t(236, 140, '=', 'ti', 'middle') + rect(256, by - 110, 130, 82, 'body') + t(321, 125, '+16 000', 'ti', 'middle') + t(404, 140, '−', 'ti', 'middle') + '<circle cx="448" cy="135" r="26" style="fill:none;stroke:%s;stroke-width:2"/>' % PINK + ct(448, 140, '−2827', PINK, 'middle', 12, True)
b += notes(496, 92, ['*160 × 100 plate,', 'hole r = 30 at x = 115', '*x̄ = (16 000·80 − 2827·115)', '*     / (16 000 − 2827)', '*x̄ = %.1f mm' % Xh, 'away from the hole'])
fig2 = fig(2, svg(700, 224, 'A rectangular plate with an off-center hole shown as the full plate minus a disk, and the centroid shifted away from the hole', b), 'Subtract the hole in the top <b>and</b> in the bottom of the fraction.')

b = t(20, 26, 'No formula for the outline? Use strips', 'ti')
hs = [18, 34, 46, 50, 42, 26]; ox, oy, w = 50, 180, 48
for i, h in enumerate(hs): b += rect(ox + i * w, oy - 2.2 * h, w, 2.2 * h, 'body') + t(ox + (i + .5) * w, oy + 16, str(h), 'sm', 'middle') + circle(ox + (i + .5) * w, oy - 1.1 * h, 3, 'dt2')
ys = [8, 27, 41, 49, 48, 35, 15]; pp = [(ox + i * w, oy - 2.2 * y) for i, y in enumerate(ys)]
d = 'M%.1f,%.1f ' % pp[0]
for i in range(6):
    a, c = pp[i], pp[i + 1]; a0 = pp[max(i - 1, 0)]; c1 = pp[min(i + 2, 6)]
    d += 'C%.1f,%.1f %.1f,%.1f %.1f,%.1f ' % (a[0] + (c[0] - a0[0]) / 6, a[1] + (c[1] - a0[1]) / 6, c[0] - (c1[0] - a[0]) / 6, c[1] - (c1[1] - a[1]) / 6, *c)
b += '<path d="%s" style="fill:none;stroke:%s;stroke-width:2.6"/>' % (d, TEAL)
Sx = sum(h * (i + .5) * 10 for i, h in enumerate(hs)) / sum(hs)
b += '<circle cx="%.1f" cy="%.1f" r="5.5" style="fill:%s"/>' % (ox + Sx / 10 * w, oy - 2.2 * sum(h * h / 2 for h in hs) / sum(hs), AMB)
b += notes(400, 80, ['*six strips, Δx = 10 mm', 'mid-heights below each strip', '*A = 10 Σh = %d mm²' % (10 * sum(hs)), '*x̄ = Σ x_c h / Σh = %.1f mm' % Sx, '*ȳ = Σ (h/2) h / Σh = %.1f mm' % (sum(h * h / 2 for h in hs) / sum(hs))])
fig3 = fig(3, svg(700, 210, 'A curved region approximated by six rectangular strips with their mid-heights and centroids', b), 'More strips give a better answer. A computer does the same thing with thousands of them.')

html = f'''<h4>What this article is for</h4>
<p>Real parts are rarely one simple curve. They are rectangles, disks, triangles, plates and holes put together. If you know the centroid of each part, <b>you do not need to integrate</b>: treat every part as a single particle at its own centroid.</p>
<h4>1. The formula</h4>
{eq('X̄ = ΣA x̄ / ΣA', 'Ȳ = ΣA ȳ / ΣA')}
<p>For wires use lengths, for solids volumes, and for parts of <b>different material</b> use masses. The x̄ of each part is measured from the <b>common</b> axes, not from the part’s own edge.</p>
<h4>2. Make a table</h4>
<ol><li>Draw one set of axes, best along edges so that all coordinates are positive.</li>
<li>Split the body into parts whose centroids you know. Fewer parts are better.</li>
<li>Fill in A, x̄, ȳ, Ax̄, Aȳ for each part, with holes negative.</li>
<li>Add the columns, and divide.</li>
<li>Check that the answer sits between the parts, closer to the heavier one.</li></ol>
{fig1}
{table(['Part', 'A (mm²)', 'x̄', 'ȳ', 'Ax̄', 'Aȳ'], ['1: 120 × 20', '2400', '60', '10', '144 000', '24 000'], ['2: 20 × 100', '2000', '10', '70', '20 000', '140 000'], ['Sum', '4400', '', '', '164 000', '164 000'])}
<h4>3. Holes and cutouts</h4>
{fig2}
<h4>4. Approximation by strips</h4>
{fig3}
<h4>5. Worked examples</h4>
''' + ex(1, 'Angle section', 'The section of Figure 1.', f'X̄ = 164 000/4400 = <b>{X:.1f} mm</b>. The section is symmetric about the 45° line, so Ȳ is the same: <b>{Y:.1f} mm</b>.') \
 + ex(2, 'T-section', 'A flange 100 × 20 mm on top of a web 20 × 80 mm. Find the height of the centroid.', 'Web: A = 1600, ȳ = 40. Flange: A = 2000, ȳ = 90. Ȳ = (64 000 + 180 000)/3600 = <b>67.8 mm</b> above the bottom. The other coordinate is on the axis of symmetry.') \
 + ex(3, 'Plate with a hole', 'The plate of Figure 2.', f'X̄ = (1 280 000 − {Ah * 115:,.0f})/(16 000 − 2827) = <b>{Xh:.1f} mm</b>; Ȳ = 50 mm by symmetry.'.replace(',', ' ')) \
 + ex(4, 'Bent wire', 'A wire runs 300 mm along x from the origin, then 400 mm straight up.', 'Part 1: L = 300, center (150, 0). Part 2: L = 400, center (300, 200). X̄ = (45 000 + 120 000)/700 = <b>236 mm</b>; Ȳ = 80 000/700 = <b>114 mm</b>.') \
 + ex(5, 'Two materials', 'A steel cylinder (7830 kg/m³) 60 mm long is joined end to end to an aluminum one (2690 kg/m³) 100 mm long with the same diameter. Where is the center of mass from the steel end?', f'The area cancels. Weights 7830(60) = 469 800 and 2690(100) = 269 000. X̄ = (469 800(30) + 269 000(110))/738 800 = <b>{(469800 * 30 + 269000 * 110) / 738800:.1f} mm</b>. The centroid would be at 80 mm.') \
 + ex(6, 'Hemisphere on a cylinder', 'A solid hemisphere of radius r sits on a cylinder of radius r and height r. Find the centroid above the cylinder’s base.', 'Cylinder: V = πr³, ȳ = r/2. Hemisphere: V = (2/3)πr³, ȳ = r + 3r/8 = 11r/8. Ȳ = (r/2 + 11r/12)/(5/3) = (17/12)(3/5)r = <b>0.85r</b>.') \
 + ex(7, 'Balance a mobile', 'An L-shaped plate as in Figure 1 hangs from its outer corner at the origin. What angle does its long bottom leg make with the vertical?', 'In equilibrium the centroid hangs straight below the pin. Since C lies on the 45° line, each leg makes <b>45°</b> with the vertical.') + f'''
<h4>6. Common mistakes</h4>
{ul('Measuring a part’s centroid from its own corner.', 'Subtracting a hole in only one of the two sums.', 'Averaging the centroids without weights.', 'Counting the corner where two rectangles overlap twice.', 'Using areas when the parts have different thickness or density.', 'Mixing wires and plates: a length is not an area.')}
<h4>7. Check yourself</h4>
{ul('Two equal parts: where is the common centroid? (Halfway between their centroids.)', 'You drill a hole exactly at the centroid. Does it move? (No.)', 'When are area weights allowed for plates of the same material? (When the thickness is the same.)')}
<h4>Summary</h4>
<p>Replace each simple part by its area (or length, volume, mass) at its centroid. X̄ = ΣAx̄/ΣA, with common axes and holes negative. Use masses for mixed materials and strips for irregular outlines. Check that the result lies toward the heavier part.</p>
'''
finish('composite', html)
