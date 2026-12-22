# builds centroids.html: long chapter notes for Varignon, Arts. 5/2-5/3. Run from this folder.
from nb import *
b = t(20, 26, 'The balance point: moments of the parts equal the moment of the whole', 'ti')
b += '<path d="M60,130 Q90,60 190,76 Q300,60 320,120 Q300,176 190,160 Q90,190 60,130 Z" class="body"/>'
for x, y in ((100, 118), (160, 100), (230, 130), (285, 112)): b += circle(x, y, 3, 'dt2') + carrow(x, y, x, y + 28, GREY, 1.6)
b += carrow(196, 118, 196, 214, PINK, 2.8) + ct(204, 212, 'W', PINK, 'start', 14, True) + circle(196, 118, 5.5, 'dt2') + t(204, 112, 'G', 'ti')
b += line(30, 60, 30, 200) + dim(30, 226, 196, 226, 'x̄', AMB, 0, 'middle', 0, -6) + t(24, 54, 'O', 'sm')
b += notes(400, 82, ['*W x̄ = Σ (ΔW) x', 'many small weights,', 'one resultant through G', '*x̄ = ∫x dm / m', 'uniform material: ρ cancels,', '*x̄ = ∫x dA / A'])
fig1 = fig(1, svg(700, 240, 'An irregular plate with small weights at several points and one resultant weight through G at distance x-bar from a reference line', b), 'G is where one force can replace all the small ones. This is the resultant of a parallel system once more.')

b = t(20, 26, 'Choose the strip, then find where its own centroid is', 'ti')
f = lambda u: 100 * u * u
def region(ox, oy, w=150):
    p = [(ox + w * i / 30, oy - f(i / 30)) for i in range(31)]
    return fillp(p + [(ox + w, oy)], '#334155', .9) + cpoly(p, TEAL, 2.4) + carrow(ox - 6, oy, ox + w + 26, oy, GREY, 1.4) + carrow(ox, oy + 6, ox, oy - 124, GREY, 1.4) + line(ox + w, oy, ox + w, oy - 100)
b += region(50, 180); x = 50 + 105; h = f(.7)
b += rect(x - 5, 180 - h, 10, h, 'body') + fillp([(x - 5, 180), (x - 5, 180 - h), (x + 5, 180 - h), (x + 5, 180)], AMB, .8) + circle(x, 180 - h / 2, 3.5, 'dt2') + ct(x - 12, 180 - h / 2 - 2, 'c', AMB, 'end', 13, True)
b += t(125, 206, 'vertical strip: dA = y dx', 'ti', 'middle') + t(125, 224, 'x_c = x,  y_c = y/2', 'sm', 'middle')
b += region(290, 180); yy = 50; xl = 290 + 150 * math.sqrt(.5)
b += fillp([(xl, 125), (440, 125), (440, 135), (xl, 135)], AMB, .8) + circle((xl + 440) / 2, 130, 3.5, 'dt2') + t(365, 206, 'horizontal strip: dA = (a − x) dy', 'ti', 'middle') + t(365, 224, 'x_c = (a + x)/2,  y_c = y', 'sm', 'middle')
b += notes(530, 90, ['*curve y = h(x/a)²', '*x̄ = 3a/4', '*ȳ = 3h/10', 'both strips give', 'the same answer'])
fig2 = fig(2, svg(700, 238, 'The region under a parabola cut into a vertical strip and into a horizontal strip, with the centroid of each strip marked', b), 'In the numerator goes the coordinate of the strip’s own centroid, not of its end.')

b = t(20, 26, 'Results worth remembering', 'ti')
b += fillp([(40, 160), (160, 160), (70, 70)], '#334155', .95) + cpoly([(40, 160), (160, 160), (70, 70), (40, 160)], SKY, 2) + circle(90, 130, 5, 'dt2') + dim(174, 160, 174, 130, 'h/3', AMB, 0, 'start', 6, 4) + t(95, 190, 'triangle', 'ti', 'middle')
def half(cx, cy, r, fill, a1=180): return [(cx + r * math.cos(math.radians(a)), cy - r * math.sin(math.radians(a))) for a in range(0, a1 + 1, 5)]
P = half(290, 160, 65, 1); b += fillp(P, '#334155', .95) + cpoly(P + [P[0]], SKY, 2) + circle(290, 160 - 65 * 4 / 3 / math.pi, 5, 'dt2') + dim(370, 160, 370, 160 - 65 * 4 / 3 / math.pi, '4r/3π', AMB, 0, 'start', 6, 4) + t(290, 190, 'half disk', 'ti', 'middle')
P = half(480, 160, 65, 1); b += cpoly(P, SKY, 3.5) + circle(480, 160 - 65 * 2 / math.pi, 5, 'dt2') + dim(560, 160, 560, 160 - 130 / math.pi, '2r/π', AMB, 0, 'start', 6, 4) + t(480, 190, 'half ring (wire)', 'ti', 'middle')
b += '<path d="M610,160 L670,160 L640,66 Z" class="body"/>' + '<ellipse cx="640" cy="160" rx="30" ry="8" class="body"/>' + circle(640, 160 - 94 / 4, 5, 'dt2') + t(640, 190, 'cone: h/4', 'ti', 'middle')
fig3 = fig(3, svg(700, 204, 'Centroid positions of a triangle, a half disk, a semicircular wire and a cone, measured from the base', b), 'Distances from the base. The wire’s centroid is higher than the disk’s, because all its length is at the rim.')

html = f'''<h4>What this chapter is for</h4>
<p>Gravity pulls on every grain of a body. Up to now you put the whole weight at “the center of gravity” without asking where that is. This chapter finds it. The same calculation finds the point where a distributed load acts on a beam, where water pushes on a gate, and the neutral axis of a beam section.</p>
<h4>1. The principle of moments</h4>
{fig1}
{eq('x̄ = ∫x dm / m', 'ȳ = ∫y dm / m', 'z̄ = ∫z dm / m')}
<p>Three names, one idea:</p>
{ul('<b>Center of gravity:</b> the point where the resultant weight acts.', '<b>Center of mass:</b> the same formula with mass. In a uniform gravity field the two coincide.', '<b>Centroid:</b> the geometric center. It coincides with the center of mass when the density is uniform, because ρ cancels.')}
{table(['Body', 'Element', 'Centroid'], ['thin wire', 'dL', 'x̄ = ∫x dL / L'], ['thin plate', 'dA', 'x̄ = ∫x dA / A'], ['solid', 'dV', 'x̄ = ∫x dV / V'])}
<h4>2. Symmetry first</h4>
<p>If a figure has an axis of symmetry, the centroid lies on it, because each bit on one side is balanced by its mirror image. Two axes fix the point with no integral at all. The centroid does not have to be on the material: the center of a ring is in the hole.</p>
<h4>3. Choosing the element</h4>
{fig2}
<ol><li>Use a <b>first-order</b> element (a strip), so that one integral is enough.</li>
<li>Choose the direction in which <b>one strip formula</b> covers the whole region without a break.</li>
<li>Write dA (or dL, dV) in one variable.</li>
<li>Find the strip’s own centroid (x_c, y_c), and use <b>those</b> in ∫x_c dA and ∫y_c dA.</li>
<li>Integrate twice, once for A and once for the moment, and divide.</li></ol>
<p>Match the coordinates to the shape: use polar coordinates with dA = r dr dθ or triangles of area ½r² dθ for circles. For a curve, dL = √(1 + (dy/dx)²) dx, or r dθ on an arc. For a solid of revolution use thin disks, dV = πy² dx.</p>
<h4>4. Results to know</h4>
{fig3}
<h4>5. Worked examples</h4>
''' + ex(1, 'Triangle', 'Show that the centroid of a triangle is at h/3 from the base b.', 'A strip at height y has width b(h − y)/h. A = bh/2. ∫y dA = (b/h)∫₀ʰ (hy − y²) dy = (b/h)(h³/6) = bh²/6.', 'ȳ = (bh²/6)/(bh/2) = <b>h/3</b>.') \
 + ex(2, 'Under a parabola', 'Region under y = h(x/a)² from 0 to a.', 'A = ∫y dx = ah/3. ∫x dA = (h/a²)∫x³ dx = a²h/4, so x̄ = <b>3a/4</b>.', 'With vertical strips y_c = y/2: ∫(y/2) y dx = (h²/2a⁴)(a⁵/5) = ah²/10, so ȳ = <b>3h/10</b>.') \
 + ex(3, 'Semicircular wire', 'Radius r, standing on its diameter.', 'dL = r dθ, y = r sin θ. ∫y dL = r²∫₀^π sin θ dθ = 2r². L = πr. ȳ = <b>2r/π</b> = 0.637r.'.replace('₀^π', ' (0 to π) ')) \
 + ex(4, 'Half disk', 'Radius r.', 'Use thin triangles: dA = ½r² dθ with centroid at (2/3)r from the center. ∫y_c dA = ∫(2/3)r sin θ (½r²) dθ = (2/3)r³. Divide by πr²/2: ȳ = <b>4r/(3π)</b> = 0.424r.') \
 + ex(5, 'Cone', 'Height h, base radius R. Measure from the tip.', 'A disk at distance x has radius Rx/h, so dV is proportional to x². x̄ = ∫x³ dx/∫x² dx = (h⁴/4)/(h³/3) = 3h/4 from the tip, or <b>h/4</b> from the base.') \
 + ex(6, 'Between two curves', 'The region between y = x and y = x² from 0 to 1.', 'dA = (x − x²) dx, A = 1/6. ∫x dA = 1/3 − 1/4 = 1/12, x̄ = <b>1/2</b>. The strip’s center is at (x + x²)/2: ∫½(x² − x⁴) dx = ½(1/3 − 1/5) = 1/15, ȳ = <b>2/5</b>.') \
 + ex(7, 'Density that varies', 'A rod of length L has mass per length λ = λ₀(1 + x/L).', 'm = λ₀L(1 + ½) = 3λ₀L/2. ∫xλ dx = λ₀L²(½ + ⅓) = 5λ₀L²/6. x̄ = <b>5L/9</b>. The centroid is at L/2, so here center of mass and centroid differ.') + f'''
<h4>6. Common mistakes</h4>
{ul('Using y instead of y/2 for a vertical strip.', 'Averaging the end coordinates instead of weighting by area.', 'Dividing by the wrong total, such as an area for a wire.', 'Canceling a density that varies.', 'Forgetting dL = √(dx² + dy²) and using dx for a curve.', 'Not checking: the centroid must lie nearer the wide or heavy side.')}
<h4>7. Check yourself</h4>
{ul('Can a centroid lie outside the figure? (Yes, for an L or a ring.)', 'Where is the centroid of a quarter disk? (4r/3π from both straight edges.)', 'A plate is half steel, half aluminum. Is its center of mass at the centroid? (No.)', 'Which strips suit the region between x = y² and x = 4? (Horizontal ones: one formula; vertical ones work too, by symmetry.)')}
<h4>Summary</h4>
<p>A centroid coordinate is a first moment divided by a total: x̄ = ∫x_c dA/A. Use symmetry first. Pick strips that need one formula, and use each strip’s own centroid. Remember h/3 for a triangle, 4r/3π for a half disk, 2r/π for a half ring and h/4 for a cone.</p>
'''
finish('centroids', html)
