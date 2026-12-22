# builds pappus.html: long chapter notes for Varignon, Art. 5/5. Run from this folder.
from nb import *
b = t(20, 26, 'Turn a curve and you get a surface; turn an area and you get a volume', 'ti')
for ox, lab, eqn, solid in ((30, 'curve of length L', 'A = 2π r̄ L', 0), (270, 'area A', 'V = 2π r̄ A', 1)):
    ax = ox + 90; b += dpoly([(ax, 50), (ax, 200)], GREY, 1.4)
    b += '<ellipse cx="%d" cy="130" rx="86" ry="24" style="fill:none;stroke:%s;stroke-width:1.4;stroke-dasharray:4 4"/>' % (ax, TEAL)
    if solid: b += '<circle cx="%d" cy="130" r="17" style="fill:%s;fill-opacity:.45;stroke:%s;stroke-width:2.4"/>' % (ax + 86, SKY, SKY)
    else: b += '<path d="M%d,96 Q%d,130 %d,164" style="fill:none;stroke:%s;stroke-width:4"/>' % (ax + 74, ax + 98, ax + 74, SKY)
    b += circle(ax + 86, 130, 4, 'dt2') + dim(ax, 130, ax + (69 if solid else 84), 130, 'r̄', AMB, 0, 'middle', 0, -6) + t(ax, 222, lab, 'sm', 'middle') + t(ax, 242, eqn, 'ti', 'middle') + t(ax, 44, 'axis', 'sm', 'middle')
b += notes(490, 90, ['*distance the centroid travels:', '*2π r̄ (full turn)', '*θ r̄ (part of a turn, θ in rad)', 'multiply by the length', 'or area that is carried along'])
fig1 = fig(1, svg(700, 256, 'A short curve and a small disk each carried once around a vertical axis, with the path of the centroid drawn as a dashed circle', b), 'The dashed circle is the path of the centroid. Its length is what you multiply by.')
b = t(20, 26, 'Run it backwards: a known volume gives a centroid', 'ti')
P = [(120 + 80 * math.sin(math.radians(a)), 130 - 80 * math.cos(math.radians(a))) for a in range(0, 181, 5)]
b += dpoly([(120, 36), (120, 226)], GREY, 1.4) + fillp(P, SKY, .35) + cpoly(P, SKY, 2.4) + line(120, 50, 120, 210) + circle(120 + 80 * 4 / 3 / math.pi, 130, 5, 'dt2') + dim(120, 130, 154, 130, 'r̄', AMB, 0, 'middle', 0, -6) + t(206, 134, 'half disk', 'sm')
b += carrow(300, 130, 350, 130, GREY) + circle(440, 130, 80, 'body') + '<ellipse cx="440" cy="130" rx="80" ry="20" style="fill:none;stroke:%s;stroke-width:1.2;stroke-dasharray:4 4"/>' % TEAL + t(440, 126, 'sphere', 'ti', 'middle')
b += notes(550, 90, ['*V = 2π r̄ A', '(4/3)πr³ =', '2π r̄ (πr²/2)', '*r̄ = 4r/(3π)'])
fig2 = fig(2, svg(700, 238, 'A half disk beside its diameter turning into a sphere', b), 'No integral needed. The same trick with the half ring and 4πr² gives 2r/π.')
html = f'''<h4>What this article is for</h4>
<p>How much paint covers a dome, how much rubber is in an O-ring, how much steel is in a pulley rim? Shapes made by turning have a shortcut found by Pappus of Alexandria. Multiply the curve or area by <b>how far its centroid travels</b>.</p>
<h4>1. The two theorems</h4>
{fig1}
{eq('surface A = θ r̄ L', 'volume V = θ r̄ A')}
{ul('L is the length of the curve that is turned and A the area that is turned.', 'r̄ is the distance from the <b>axis</b> to the <b>centroid</b> of that curve or area.', 'θ is in radians: 2π for a full turn.', 'The curve or area must lie in a plane with the axis and may touch it but <b>not cross</b> it.')}
<p><b>Why it works.</b> A small piece dA at distance r sweeps a ring of volume 2πr dA. Adding up gives 2π∫r dA, and ∫r dA = r̄A by the definition of the centroid.</p>
<h4>2. Two different centroids</h4>
<p>The outline of a figure (a curve) and its interior (an area) do <b>not</b> in general have the same centroid. Use the curve’s for the surface and the area’s for the volume. For a half circle these are 2r/π and 4r/3π.</p>
<h4>3. Composite sections</h4>
<p>You need not find a common centroid first. Sum over the parts: V = 2πΣr̄A and A = 2πΣr̄L. For the surface, include every edge that is exposed, and leave out edges on the axis.</p>
<h4>4. Backwards</h4>
{fig2}
<h4>5. Worked examples</h4>
''' + ex(1, 'O-ring', 'A ring has a circular section of radius 4 mm, centered 30 mm from the axis.', f'V = 2π(30)(π·4²) = <b>{2 * math.pi * 30 * math.pi * 16:.0f} mm³</b>. A = 2π(30)(2π·4) = <b>{4 * math.pi ** 2 * 120:.0f} mm²</b>.') \
 + ex(2, 'Cone', 'A right triangle with base R on the ground and height h along the axis is turned.', 'A = Rh/2 and r̄ = R/3. V = 2π(R/3)(Rh/2) = <b>πR²h/3</b> ✓. The slanted side has length s and r̄ = R/2, so its surface is <b>πRs</b> ✓.') \
 + ex(3, 'Pulley rim', 'A steel rim (7830 kg/m³) has a rectangular section 20 mm wide and 10 mm thick, from r = 90 to r = 100 mm.', f'r̄ = 95 mm, A = 200 mm². V = 2π(95)(200) = {2 * math.pi * 95 * 200:.0f} mm³. m = <b>{2 * math.pi * 95 * 200e-9 * 7830:.2f} kg</b>.') \
 + ex(4, 'Part of a turn', 'A 90° pipe elbow has a bend radius of 150 mm to its center line and an outer diameter of 60 mm. Find the outside area to paint.', f'θ = π/2. A = (π/2)(150)(π·60) = <b>{math.pi / 2 * 150 * math.pi * 60:.0f} mm²</b>, or 0.044 m².') \
 + ex(5, 'Tank', 'A tank is a cylinder of radius 1.2 m and height 2 m with an open top and a cone below it, 0.9 m deep. Find the inside surface.', f'Cylinder: L = 2, r̄ = 1.2. Cone side: L = √(1.2² + 0.9²) = 1.5, r̄ = 0.6. A = 2π(2·1.2 + 1.5·0.6) = 2π(3.3) = <b>{6.6 * math.pi:.1f} m²</b>.') \
 + ex(6, 'Rim with a groove', 'From a rectangular rim, 40 mm wide and reaching from r = 60 to 80 mm, a half-disk groove of radius 10 mm is cut into the outer face. Find the volume.', f'Rectangle: 2π(70)(800). Groove: A = 157.1 mm², r̄ = 80 − 4(10)/3π = 75.76 mm. V = 2π(56 000 − 11 900) = <b>{2 * math.pi * (56000 - 157.08 * 75.756):.3g} mm³</b>.').replace('2.77e+05', '277 000') + f'''
<h4>6. Common mistakes</h4>
{ul('Using the area’s centroid for the surface.', 'Measuring r̄ from the inner edge instead of the axis.', 'Turning a full circle about its own diameter, which counts everything twice. Turn a half.', 'Leaving θ in degrees.', 'Forgetting the inner or end faces when the whole surface is asked for.')}
<h4>7. Check yourself</h4>
{ul('How do you double the volume of a thin ring without changing its section? (Double r̄.)', 'What is the volume of a cylinder by Pappus? (2π(R/2)(Rh) = πR²h.)', 'Why can the area not cross the axis? (The two sides would cancel in ∫r dA.)')}
<h4>Summary</h4>
<p>Surface = length × path of the curve’s centroid. Volume = area × path of the area’s centroid. The path is θr̄, with θ in radians. Sum over parts for composite sections, and turn the formulas around to find a centroid from a known surface or volume.</p>
'''
finish('pappus', html)
