# builds grav.html: long chapter notes for Newton, universal gravitation and orbits. Run from this folder.
from nb import *
G, ME, RE = 6.674e-11, 5.97e24, 6.37e6
GM = G * ME

b = t(20, 26, 'Gravity weakens as 1/r²', 'ti')
ox, oy, w, h = 60, 56, 330, 170
b += axes(ox, oy, w, h, 'r / R', 'g (m/s²)')
X = lambda r: ox + (w - 10) * r / 5; Y = lambda g: oy + h - (h - 10) * g / 10
b += dpoly([(X(0), Y(0)), (X(1), Y(9.8))]) + cpoly([(X(1 + i / 20), Y(9.8 / (1 + i / 20) ** 2)) for i in range(81)], TEAL)
for r in (1, 2, 3, 4):
    b += circle(X(r), Y(9.8 / r ** 2), 4, 'dt2') + t(X(r), oy + h + 16, str(r), 'sm', 'middle') + t(X(r) + 8, Y(9.8 / r ** 2) - 6, '%.2f' % (9.8 / r ** 2), 'sm')
b += t(X(.5) + 4, Y(3.4), 'inside', 'sm') + t(X(2.4), Y(5), 'outside: g = GM/r²', 'ti')
b += notes(430, 90, ['*at the surface, r = R: 9.8', '*r = 2R: a quarter', '*r = 3R: a ninth', 'r is measured from the center.', 'Inside a uniform sphere only the', 'mass below you pulls: g ∝ r'])
fig1 = fig(1, svg(700, 254, 'Graph of the strength of gravity against distance from the center in units of the radius: a straight rise inside, then a fall as one over r squared', b), 'Doubling the distance from the <b>center</b> cuts gravity to a quarter. A satellite 400 km up is at r = 1.06R, where g is still 8.7 m/s².')

b = t(20, 26, 'An orbit is a fall that keeps missing the ground', 'ti')
cx, cy, R = 200, 150, 62
b += circle(cx, cy, R, 'body') + t(cx, cy + 5, 'Earth', 'ti', 'middle')
b += '<circle cx="%d" cy="%d" r="104" style="fill:none;stroke:%s;stroke-width:2.2"/>' % (cx, cy, TEAL)
y0 = cy - 104
b += dpoly([(cx + 40 * i / 20 * 1.0, y0 + 42 * (i / 20) ** 2 * 1.0) for i in range(21)], PINK) + ct(cx + 46, cy - 66, 'too slow', PINK, 'start', 11)
b += circle(cx, y0, 6, 'dt2') + carrow(cx, y0, cx + 74, y0, SKY, 2.6) + ct(cx + 80, y0 + 2, 'v = √(GM/r)', SKY, 'start', 12, True) + carrow(cx, y0, cx, y0 + 32, AMB, 2.6) + ct(cx - 8, y0 + 28, 'F', AMB, 'end', 13, True)
b += notes(430, 80, ['*GMm/r² = mv²/r', '*v = √(GM/r)', '*T = 2πr/v', '*T² = (4π²/GM) r³', 'm cancels: a bolt and a space', 'station share the same orbit'])
fig2 = fig(2, svg(700, 268, 'A satellite on a circular orbit with its velocity along the orbit and the gravitational force toward the center; a slower launch falls back to Earth', b), 'Gravity is the centripetal force. Astronauts float because they and their ship fall together, not because gravity is absent.')

b = t(20, 26, 'Energy near a planet', 'ti')
ox, oy, w, h = 70, 50, 340, 200
zero = oy + 60
b += line(ox, oy, ox, oy + h) + line(ox, zero, ox + w, zero) + t(ox + w, zero - 8, 'r', 'ti', 'end') + t(ox - 8, zero + 4, '0', 'sm', 'end') + t(ox + 6, oy + 4, 'energy', 'sm')
X = lambda r: ox + 62 * r; Y = lambda e: zero - 130 * e
b += cpoly([(X(1 + i / 25), Y(-1 / (1 + i / 25))) for i in range(110)], PINK) + ct(X(4.2), Y(-.33), 'U = −GMm/r', PINK, 'start', 12, True)
b += cpoly([(X(1 + i / 25), Y(.5 / (1 + i / 25))) for i in range(110)], SKY) + ct(X(1.7), Y(.36), 'K = GMm/2r', SKY, 'start', 12, True)
b += cpoly([(X(1 + i / 25), Y(-.5 / (1 + i / 25))) for i in range(110)], AMB)
b += ct(X(1.0) - 6, Y(-.52), 'E', AMB, 'end', 13, True)
b += notes(460, 90, ['*E = K + U = −GMm/2r', 'negative: bound', 'zero: just escapes', 'positive: never returns', 'A higher orbit has more total', 'energy but less speed'])
fig3 = fig(3, svg(700, 266, 'Potential, kinetic and total energy of circular orbits against radius; the total is negative and rises toward zero', b), 'For every circular orbit K is half the size of U, and E = −K. With zero at infinity, all bound orbits have negative total energy.')

b = t(20, 26, 'Kepler’s laws', 'ti')
cx, cy, a, bb = 210, 140, 160, 100; c = math.sqrt(a * a - bb * bb)
b += '<ellipse cx="%d" cy="%d" rx="%d" ry="%d" style="fill:none;stroke:%s;stroke-width:2.2"/>' % (cx, cy, a, bb, TEAL)
sx = cx - c
def pt(E): return (cx - a * math.cos(E), cy - bb * math.sin(E))
def sweep(E0, dM):
    e = c / a; M = E0 - e * math.sin(E0) + dM; E = E0
    for _ in range(60): E = M + e * math.sin(E)
    return E
for E0 in (-.62, math.pi - .1255):
    E1 = sweep(E0, .33 if E0 < 0 else .33); 
    P = [pt(E0 + (E1 - E0) * i / 20) for i in range(21)]
    b += fillp([(sx, cy)] + P, AMB, .35)
b += circle(sx, cy, 9, 'dt2') + t(sx, cy + 26, 'Sun', 'sm', 'middle') + t(cx - a - 8, cy + 4, 'fast', 'sm', 'end') + t(cx + a + 8, cy + 4, 'slow', 'sm') + dim(cx - a, 256, cx + a, 256, '2a', GREY, 0, 'middle', 0, -6)
b += notes(450, 84, ['*1. Ellipses, Sun at a focus', '*2. Equal areas in equal times', '   (angular momentum is constant)', '*3. T² ∝ a³', '   (a = half the long axis)'])
fig4 = fig(4, svg(700, 272, 'An elliptical orbit with the Sun at one focus and two shaded sectors of equal area, one short and wide near the Sun and one long and thin far away', b), 'The two shaded sectors have equal areas and take equal times, so the planet moves faster near the Sun.')

r = 6.77e6; v = math.sqrt(GM / r); T = 2 * math.pi * r / v
rg = (GM * 86164 ** 2 / 4 / math.pi ** 2) ** (1 / 3)
html = f'''<h4>What this chapter is for</h4>
<p>Newton’s great step was to see that the force on a falling apple and the force that holds the Moon in its orbit are the same. One short law, F = Gm₁m₂/r², explains weight, tides, satellites and the motion of the planets. Here you use it as a force, as a field and as an energy.</p>

<h4>1. The law</h4>
{eq('F = Gm₁m₂/r²', 'G = 6.674 × 10⁻¹¹ N·m²/kg²')}
<p>Every two masses attract each other along the line between them, with equal and opposite forces. G is tiny, so gravity matters only when at least one mass is huge. A body with spherical symmetry attracts things <b>outside</b> it as if all its mass were at its center, so r is always measured <b>center to center</b>.</p>
<p>With several masses, find each force separately and add them as vectors.</p>

<h4>2. Weight and g</h4>
<p>Set the force on m equal to mg: the mass m cancels, and</p>
{eq('g = GM/r²', 'at the surface: g = GM/R²')}
{fig1}
<p>This is why all bodies fall alike. It also lets you “weigh” a planet: M = gR²/G. For Earth, 9.8(6.37 × 10⁶)²/(6.674 × 10⁻¹¹) = 5.96 × 10²⁴ kg.</p>

<h4>3. Circular orbits</h4>
{fig2}
<p>Nothing holds a satellite “up”. Its sideways speed is just right for the curve of its fall to match the circle. The speed depends only on M and r: <b>larger orbit, slower speed, longer period</b>.</p>
<p>A satellite with a period of one day above the equator stays over one spot (geosynchronous). Its radius is about 4.22 × 10⁷ m, or 6.6 Earth radii.</p>

<h4>4. Kepler’s laws</h4>
{fig4}
<p>The third law, T² = 4π²a³/(GM), works for anything orbiting the same central body. As a ratio, (T₁/T₂)² = (a₁/a₂)³, no value of G or M is needed. For planets, use years and astronomical units: T² = a³.</p>

<h4>5. Gravitational potential energy</h4>
<p>mgh assumes that g is constant, so it works only close to the surface. In general, integrate the force from r to infinity and take U = 0 there:</p>
{eq('U = −GMm/r')}
{fig3}
<p>The minus sign says that you must <b>add</b> energy to pull the masses apart. To <b>escape</b>, a body needs a total energy of at least zero:</p>
{eq('½mv² − GMm/R = 0', 'v_esc = √(2GM/R)')}
<p>v_esc is √2 times the speed of a circular orbit at the same r, and does not depend on the direction (ignoring air) or the mass.</p>

<h4>6. Worked examples</h4>
''' + ex(1, 'Two people', 'Find the attraction between two 70 kg people 1.0 m apart (treated as points).', f'F = 6.674 × 10⁻¹¹(70)² = <b>3.3 × 10⁻⁷ N</b>, about two billionths of their weight.') \
 + ex(2, 'g on Mars', 'M = 6.42 × 10²³ kg, R = 3.39 × 10⁶ m.', f'g = GM/R² = <b>{G * 6.42e23 / 3.39e6 ** 2:.2f} m/s²</b>. A 70 kg person weighs {70 * G * 6.42e23 / 3.39e6 ** 2:.0f} N there instead of 686 N; the mass is still 70 kg.') \
 + ex(3, 'Scaling', 'A planet has twice Earth’s mass and twice its radius. Find g.', 'g ∝ M/R² = 2/4 = ½, so g = <b>4.9 m/s²</b>. Ratios are faster than putting in numbers.') \
 + ex(4, 'Low orbit', 'Find the speed and period of a satellite 400 km above Earth.', f'r = 6.37 × 10⁶ + 0.40 × 10⁶ = 6.77 × 10⁶ m. v = √(GM/r) = <b>{v / 1000:.2f} km/s</b>. T = 2πr/v = {T:.0f} s = <b>{T / 60:.1f} min</b>.') \
 + ex(5, 'Geosynchronous radius', 'Find r for T = 86 164 s (one turn of Earth relative to the stars).', f'r³ = GMT²/(4π²), r = <b>{rg / 1e7:.2f} × 10⁷ m</b>, a height of {(rg - RE) / 1e6:.1f} × 10⁶ m.') \
 + ex(6, 'A year on Jupiter', 'Jupiter’s orbit has a = 5.20 AU.', f'T = 5.20<sup>3/2</sup> = <b>{5.2 ** 1.5:.1f} years</b>.') \
 + ex(7, 'Escape speed', 'Find v_esc from Earth’s surface.', f'√(2GM/R) = <b>{math.sqrt(2 * GM / RE) / 1000:.1f} km/s</b>.') \
 + ex(8, 'Falling from far away', 'A rock is released from rest at r = 3R (Earth). Ignoring air, how fast does it hit?', f'½v² = GM(1/R − 1/3R) = (2/3)GM/R, v = √(4GM/3R) = <b>{math.sqrt(4 * GM / 3 / RE) / 1000:.1f} km/s</b>. Using mgh with h = 2R would give {math.sqrt(4 * 9.8 * RE) / 1000:.1f} km/s, far too much.') \
 + ex(9, 'Raising an orbit', 'How much energy moves a 500 kg satellite from r = 6.77 × 10⁶ m to 2(6.77 × 10⁶) m?', f'E = −GMm/2r. ΔE = GMm/(2r)(1 − ½) = <b>{GM * 500 / (4 * r) / 1e9:.2f} × 10⁹ J</b>. K falls by this amount while U rises by twice as much.') + f'''
<h4>7. Common mistakes</h4>
{ul('Using the height for r. Add the planet’s radius.', 'Forgetting to square r, or leaving it in km.', 'Saying that there is no gravity in orbit.', 'Using mgh for heights that are not small compared with R.', 'Dropping the minus sign of U, or using 1/r² instead of 1/r in it.', 'Thinking a heavier satellite needs a higher orbital speed.')}
<h4>8. Check yourself</h4>
{ul('The distance between two bodies triples. What happens to F? (It falls to 1/9.)', 'Two satellites: which moves faster, the higher or the lower? (The lower.)', 'Why does the Moon not fall to Earth? (It does fall, but its sideways speed keeps it on its orbit.)', 'If Earth shrank to half its radius with the same mass, what would g be at its surface? Would the Moon’s orbit change? (4g; no.)', 'What is the total energy of a body that just escapes? (Zero.)')}
<h4>Summary</h4>
<p>F = Gm₁m₂/r² center to center, so g = GM/r². For a circular orbit gravity is the centripetal force: v = √(GM/r), T² = 4π²r³/(GM). Potential energy is −GMm/r, orbit energy is −GMm/2r, and v_esc = √(2GM/R). Kepler: ellipses, equal areas, T² ∝ a³.</p>
'''
html = html.replace('Figure 3.', 'Figure X.').replace('Figure 4.', 'Figure 3.').replace('Figure X.', 'Figure 4.')
finish('grav', html)
