# builds pc4.json: long-form "in depth" sections for Euler, Pre-Calculus unit 4 (Angles and the Unit Circle). Run from this folder.
import json, math
from pc_helpers import *

T = {}
D = math.radians

def L(x1, y1, x2, y2, cls='c1'):
    return '<line class="%s" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (cls, x1, y1, x2, y2)

def tx(x, y, s, cls='tx', a='middle'):
    return '<text class="%s" x="%.1f" y="%.1f" text-anchor="%s">%s</text>' % (cls, x, y, a, s)

def dot(x, y, cls='dt', r=4):
    return '<circle class="%s" cx="%.1f" cy="%.1f" r="%d"/>' % (cls, x, y, r)

def arc(cx, cy, r, a0, a1, cls='c2', head=True):
    """arc from angle a0 to a1 (degrees, counterclockwise positive, y up), with an arrowhead at a1"""
    p0 = (cx + r * math.cos(D(a0)), cy - r * math.sin(D(a0)))
    p1 = (cx + r * math.cos(D(a1)), cy - r * math.sin(D(a1)))
    large = 1 if abs(a1 - a0) > 180 else 0
    sweep = 0 if a1 > a0 else 1
    s = '<path class="%s" fill="none" d="M%.1f,%.1f A%.1f,%.1f 0 %d %d %.1f,%.1f"/>' % (cls, p0[0], p0[1], r, r, large, sweep, p1[0], p1[1])
    if head:
        sg = 1 if a1 > a0 else -1
        tang = D(a1 + 90 * sg)
        ux, uy = math.cos(tang), -math.sin(tang)
        q1 = (p1[0] - 8 * ux + 4 * uy, p1[1] - 8 * uy - 4 * ux)
        q2 = (p1[0] - 8 * ux - 4 * uy, p1[1] - 8 * uy + 4 * ux)
        s += '<polygon class="arh" points="%.1f,%.1f %.1f,%.1f %.1f,%.1f"/>' % (p1[0], p1[1], q1[0], q1[1], q2[0], q2[1])
    return s

# ============ Topic 1: angles and their measure ============
s = ''
for k, (cx, ang, lab) in enumerate(((130, 135, '135°'), (380, -60, '−60°'))):
    cy = 140
    s += L(cx - 100, cy, cx + 100, cy, 'ax') + L(cx, cy - 100, cx, cy + 100, 'ax')
    s += L(cx, cy, cx + 90, cy, 'c3') + L(cx, cy, cx + 90 * math.cos(D(ang)), cy - 90 * math.sin(D(ang)), 'c1')
    s += arc(cx, cy, 34, 0, ang, 'c2')
    s += tx(cx + 92, cy + 16, 'initial side', 'sm', 'end') + tx(cx + 96 * math.cos(D(ang)) + (10 if k else 0), cy - 96 * math.sin(D(ang)) - (0 if k else 6), 'terminal side', 'sm', 'start' if k else 'middle')
    s += tx(cx + 50 * math.cos(D(ang / 2)) + (6 if k else -2), cy - 50 * math.sin(D(ang / 2)) + (14 if k else -2), lab, 'ti')
s += tx(130, 262, 'positive: counterclockwise', 'sm') + tx(380, 262, 'negative: clockwise; coterminal with 300°', 'sm')
s += tx(560, 60, 'Quadrants', 'ti') + tx(530, 90, 'II', 'tx') + tx(590, 90, 'I', 'tx') + tx(530, 130, 'III', 'tx') + tx(590, 130, 'IV', 'tx')
s += L(500, 110, 620, 110, 'ax') + L(560, 70, 560, 150, 'ax')
f1 = fig(s, 640, 276, 'An angle of 135 degrees and an angle of minus 60 degrees in standard position', '<b>Figure 1.</b> Angles in standard position. The vertex is at the origin and the initial side lies along the positive x axis. Counterclockwise rotation gives a positive angle, clockwise a negative one. −60° ends in the same place as 300°: they are coterminal.')
T['pc:angles-and-their-measure'] = f'''
<h2 id="deep-angles">Angles in standard position</h2>
<p>In trigonometry an angle is not just a corner: it is an amount of <b>rotation</b>. Start with a ray, the <b>initial side</b>, and turn it about its endpoint, the <b>vertex</b>, to a new position, the <b>terminal side</b>. The angle measures how far it turned. An angle is in <b>standard position</b> when its vertex is at the origin and its initial side lies along the positive x axis (Figure 1).</p>
<p>Direction matters. A <b>counterclockwise</b> rotation gives a <b>positive</b> angle; a <b>clockwise</b> rotation gives a <b>negative</b> one. And rotation can go on past a full turn: 450° is one full turn plus another 90°. This is what lets trigonometric functions describe things that repeat, like waves and wheels.</p>
{f1}
<p>The axes divide the plane into four <b>quadrants</b>, numbered I to IV counterclockwise starting from the upper right. An angle "lies in" the quadrant that contains its terminal side: 135° is in Quadrant II, −60° is in Quadrant IV. An angle whose terminal side lies on an axis (0°, 90°, 180°, 270°, …) is a <b>quadrantal angle</b> and lies in no quadrant.</p>
<h2 id="deep-cot">Coterminal angles</h2>
<p>Angles that share a terminal side are <b>coterminal</b>. Adding or subtracting a full turn never changes where the terminal side ends up, so the coterminal angles of θ are θ + 360°k for any integer k. To find the coterminal angle between 0° and 360°, add or subtract 360° until you land in that range: 410° − 360° = 50°; −120° + 360° = 240°; 1000° − 2(360°) = 280°.</p>
<p>Two angles are <b>complementary</b> if they add to 90° and <b>supplementary</b> if they add to 180°. Only positive angles have complements and supplements in this sense: the complement of 35° is 55° and its supplement is 145°.</p>
<h2 id="deep-dms">Degrees, minutes and seconds</h2>
<p>One degree is 1/360 of a full turn. For finer measurements, especially in surveying, navigation and astronomy, a degree is split into 60 <b>minutes</b> (′) and a minute into 60 <b>seconds</b> (″), just like an hour. To convert to decimal degrees, divide: 47°24′36″ = 47 + 24/60 + 36/3600 = <b>47.41°</b>. To go the other way, multiply the decimal part by 60 for minutes, then the remaining decimal part by 60 for seconds: 12.345° → 0.345 × 60 = 20.7′ → 0.7 × 60 = 42″, so 12.345° = <b>12°20′42″</b>.</p>
<h2 id="deep-angles-ex">More worked examples</h2>
<p><b>A.</b> Find a positive and a negative angle coterminal with 75°. Positive: 75° + 360° = 435°. Negative: 75° − 360° = −285°.</p>
<p><b>B.</b> In which quadrant is −510°? Add 360° twice: −510° + 720° = 210°, which lies in Quadrant III.</p>
<p><b>C.</b> A wheel turns 2.5 times counterclockwise. Through what angle has a spoke turned? 2.5 × 360° = 900°, coterminal with 900° − 720° = 180°: the spoke points the opposite way from where it began.</p>
'''

# ============ Topic 2: radian measure ============
s = ''
cx, cy, R = 150, 140, 100
s += '<circle class="gh" cx="%d" cy="%d" r="%d" fill="none"/>' % (cx, cy, R)
s += L(cx, cy, cx + R, cy, 'c3') + L(cx, cy, cx + R * math.cos(1), cy - R * math.sin(1), 'c3')
s += arc(cx, cy, R, 0, math.degrees(1), 'c1', False) + arc(cx, cy, 26, 0, math.degrees(1), 'c2', False)
s += tx(cx + 50, cy + 16, 'r', 'ti') + tx(cx + 22, cy - 40, 'r', 'ti') + tx(cx + R * math.cos(0.5) + 18, cy - R * math.sin(0.5), 'arc = r', 'ti', 'start')
s += tx(cx + 36, cy - 8, '1 rad', 'sm', 'start') + dot(cx, cy, 'dt', 3)
s += tx(300, 50, 'θ (radians) = arc length / radius = s / r', 'ti', 'start')
s += tx(300, 80, 'Full turn: s = 2πr, so 360° = 2π rad', 'tx', 'start')
s += tx(300, 102, 'Half turn: 180° = π rad', 'tx', 'start')
s += tx(300, 124, '1 rad = 180°/π ≈ 57.3°', 'tx', 'start')
s += tx(300, 156, 'degrees → radians: multiply by π/180', 'sm', 'start') + tx(300, 174, 'radians → degrees: multiply by 180/π', 'sm', 'start')
rows = [('30°', 'π/6'), ('45°', 'π/4'), ('60°', 'π/3'), ('90°', 'π/2'), ('180°', 'π'), ('270°', '3π/2')]
for i, (a, r) in enumerate(rows):
    x = 300 + i * 52
    s += tx(x + 20, 214, a, 'sm') + tx(x + 20, 234, r, 'ti')
f2 = fig(s, 640, 252, 'One radian: the angle whose arc equals the radius, with the conversions between degrees and radians', '<b>Figure 2.</b> One radian is the central angle that cuts off an arc exactly as long as the radius. Because the whole circumference is 2πr, a full turn is 2π radians. The common angles are worth knowing in both units.')
T['pc:radian-measure'] = f'''
<h2 id="deep-rad">What a radian is</h2>
<p>Degrees are a convention: someone long ago decided that a full turn would be 360 units. Mathematics has a more natural unit, the <b>radian</b>, built from the circle itself. Draw a circle of radius r centred on the vertex of an angle. The angle's measure in radians is the length of the arc it cuts off, divided by the radius:</p>
<p style="text-align:center">θ = s / r</p>
<p>So an angle of <b>1 radian</b> cuts off an arc exactly one radius long (Figure 2). Because it is a length divided by a length, a radian has no physical unit. That is why it is usually not written at all: "θ = 2" means 2 radians.</p>
{f2}
<h2 id="deep-conv">Converting between degrees and radians</h2>
<p>A full circle has circumference 2πr, so a full turn is 2πr / r = <b>2π radians</b>. Therefore 360° = 2π rad, or more simply</p>
<p style="text-align:center">180° = π rad</p>
<p>Every conversion comes from this one fact. Multiply degrees by π/180 to get radians; multiply radians by 180/π to get degrees. So 150° = 150 × π/180 = <b>5π/6</b>, 7π/4 = (7π/4)(180/π) = <b>315°</b>, and 2.5 rad = 2.5 × 180/π ≈ <b>143.2°</b>. One radian is about 57.3°, a bit less than a sixth of a full turn (which is 2π/6 ≈ 1.047 rad).</p>
<p>It helps to think in fractions of π: a half turn is π, a quarter turn is π/2, a twelfth of a turn is π/6. Coterminal angles in radians differ by multiples of 2π: 7π/3 is coterminal with 7π/3 − 2π = π/3.</p>
<h2 id="deep-whyrad">Why calculus insists on radians</h2>
<p>Radians make formulas clean. Arc length is s = rθ and sector area is ½r²θ only when θ is in radians (next topic). In calculus, the derivative of sin x is cos x only when x is in radians; in degrees an awkward factor π/180 appears everywhere. From here on, assume an angle is in radians unless it has a degree sign.</p>
<h2 id="deep-rad-ex">More worked examples</h2>
<p><b>A.</b> Convert 225° to radians. 225 × π/180 = 5π/4.</p>
<p><b>B.</b> Convert −π/9 to degrees. (−π/9)(180/π) = −20°.</p>
<p><b>C.</b> Which is bigger, 3 radians or 170°? 3 rad = 3 × 57.3° ≈ 171.9°, so 3 radians is slightly bigger. (Equivalently, 170° ≈ 2.967 rad.)</p>
'''

# ============ Topic 3: arc length and sector area ============
s = ''
cx, cy, R = 170, 180, 140
th = 150
s += '<path style="fill:#2dd4bf;fill-opacity:.15;stroke:none" d="M%.1f,%.1f L%.1f,%.1f A%d,%d 0 0 0 %.1f,%.1f Z"/>' % (cx, cy, cx + R, cy, R, R, cx + R * math.cos(D(th)), cy - R * math.sin(D(th)))
s += L(cx, cy, cx + R, cy, 'c3') + L(cx, cy, cx + R * math.cos(D(th)), cy - R * math.sin(D(th)), 'c3')
s += arc(cx, cy, R, 0, th, 'c1', False) + arc(cx, cy, 30, 0, th, 'c2', False)
s += tx(cx + R / 2, cy + 16, 'r = 12 cm', 'sm') + tx(cx + 12, cy - 38, 'θ = 150° = 5π/6', 'sm', 'start')
s += tx(cx + R * math.cos(D(70)) + 8, cy - R * math.sin(D(70)) - 8, 'arc s = rθ', 'ti', 'start') + tx(cx - 10, cy - 70, 'sector', 'sm') + dot(cx, cy, 'dt', 3)
s += tx(380, 60, 'Arc length: s = r θ', 'ti', 'start') + tx(380, 82, 'Sector area: A = ½ r² θ', 'ti', 'start')
s += tx(380, 108, '(θ in radians)', 'sm', 'start')
s += tx(380, 140, 's = 12(5π/6) = 10π ≈ 31.4 cm', 'tx', 'start') + tx(380, 162, 'A = ½(144)(5π/6) = 60π ≈ 188.5 cm²', 'tx', 'start')
s += tx(380, 194, 'Fraction of the circle: θ/2π = 5/12', 'sm', 'start') + tx(380, 212, 'so s = (5/12)(2πr), A = (5/12)(πr²)', 'sm', 'start')
f3 = fig(s, 640, 236, 'A sector of a circle of radius 12 cm with central angle 150 degrees, its arc and its area', '<b>Figure 3.</b> A sector is a "pizza slice" of a circle. Its arc and its area are the same fraction θ/2π of the whole circumference and the whole area, which is where s = rθ and A = ½r²θ come from.')
T['pc:arc-length-and-sector-area'] = f'''
<h2 id="deep-arc">Arc length</h2>
<p>The definition of the radian, θ = s/r, rearranges into the most useful formula in this unit:</p>
<p style="text-align:center">s = r θ &nbsp;&nbsp;&nbsp; (θ in radians)</p>
<p>The arc a central angle cuts off is the radius times the angle. It is just a proportion: the arc is the fraction θ/2π of the full circumference 2πr, and (θ/2π)(2πr) = rθ. If an angle is given in degrees, convert it first, or use s = (θ°/360°)(2πr).</p>
<h2 id="deep-sector">Area of a sector</h2>
<p>A <b>sector</b> is the region between two radii and their arc. Its area is the same fraction θ/2π of the whole disc, πr²:</p>
<p style="text-align:center">A = (θ/2π)(πr²) = ½ r² θ &nbsp;&nbsp;&nbsp; (θ in radians)</p>
{f3}
<p>The two formulas look alike for a reason. A thin sector is almost a triangle with base s = rθ and height r, so its area is about ½ × base × height = ½r(rθ). Many problems combine them: for example, the area of a sector can be written as A = ½rs, which needs no angle at all.</p>
<h2 id="deep-arc-app">Applications</h2>
<p>Distances along the Earth's surface are arcs. Two cities on the same meridian whose latitudes differ by 8° are separated by s = rθ = 6371 km × (8π/180) ≈ <b>890 km</b>, using the Earth's mean radius. A pendulum 1.2 m long swinging through 20° moves its bob along an arc of 1.2 × (20π/180) ≈ 0.419 m. A windshield wiper blade 45 cm long whose rubber runs from 15 cm to 45 cm from the pivot, sweeping 120°, cleans an area of ½(0.45² − 0.15²)(2π/3) ≈ 0.188 m²: the difference of two sectors.</p>
<h2 id="deep-arc-ex">More worked examples</h2>
<p><b>A.</b> A circle has radius 8 m. What central angle cuts off an arc of 10 m? θ = s/r = 10/8 = 1.25 rad ≈ 71.6°.</p>
<p><b>B.</b> A sector of radius 6 in has area 24 in². Find its angle. 24 = ½(36)θ, so θ = 4/3 rad ≈ 76.4°.</p>
<p><b>C.</b> A sector has arc length 15 cm and radius 10 cm. Its area is A = ½rs = ½(10)(15) = 75 cm², without ever finding θ (which is 1.5 rad).</p>
'''

# ============ Topic 4: the unit circle ============
s = ''
cx, cy, R = 200, 160, 120
s += '<circle class="c1" cx="%d" cy="%d" r="%d" fill="none"/>' % (cx, cy, R)
s += L(cx - R - 20, cy, cx + R + 20, cy, 'ax') + L(cx, cy - R - 20, cx, cy + R + 20, 'ax')
pts = [(0, '(1, 0)'), (30, '(√3/2, 1/2)'), (45, '(√2/2, √2/2)'), (60, '(1/2, √3/2)'), (90, '(0, 1)'), (120, '(−1/2, √3/2)'), (135, '(−√2/2, √2/2)'), (150, '(−√3/2, 1/2)'), (180, '(−1, 0)'), (210, '(−√3/2, −1/2)'), (225, '(−√2/2, −√2/2)'), (240, '(−1/2, −√3/2)'), (270, '(0, −1)'), (300, '(1/2, −√3/2)'), (315, '(√2/2, −√2/2)'), (330, '(√3/2, −1/2)')]
for a, lab in pts:
    x, y = cx + R * math.cos(D(a)), cy - R * math.sin(D(a))
    s += dot(x, y, 'dt', 3)
    ca = math.cos(D(a))
    anc = 'start' if ca > 0.2 else ('end' if ca < -0.2 else 'middle')
    ox_ = 8 if anc == 'start' else (-8 if anc == 'end' else 0)
    oy_ = -8 if math.sin(D(a)) > 0.5 else (16 if math.sin(D(a)) < -0.5 else 4)
    if a % 90 == 0:
        anc, ox_, oy_ = {0: ('start', 6, -6), 90: ('start', 6, -8), 180: ('end', -6, -6), 270: ('start', 6, 16)}[a]
    s += tx(x + ox_, y + oy_, lab, 'sm', anc)
# point P at 60 with right triangle
P = (cx + R * math.cos(D(60)), cy - R * math.sin(D(60)))
s += L(cx, cy, P[0], P[1], 'c2') + L(P[0], P[1], P[0], cy, 'gh') + tx(P[0] + 6, cy + 14, 'cos θ', 'sm', 'start') + tx(P[0] - 8, (P[1] + cy) / 2 + 20, 'sin θ', 'sm', 'end')
s += tx(430, 60, 'P(θ) = (cos θ, sin θ)', 'ti', 'start') + tx(430, 84, 'radius 1, so cos²θ + sin²θ = 1', 'tx', 'start')
s += tx(430, 112, 'tan θ = sin θ / cos θ', 'tx', 'start') + tx(430, 140, 'Signs: I all +, II sin +,', 'sm', 'start') + tx(430, 156, 'III tan +, IV cos +', 'sm', 'start')
s += tx(430, 188, 'Every other point is a', 'sm', 'start') + tx(430, 204, 'reflection of a Quadrant I point:', 'sm', 'start') + tx(430, 220, 'same numbers, new signs.', 'sm', 'start')
f4 = fig(s, 660, 320, 'The unit circle with the coordinates of the points at multiples of 30 and 45 degrees', '<b>Figure 4.</b> The unit circle. The point where the terminal side of θ meets the circle has coordinates (cos θ, sin θ). The 16 special points come from just three in Quadrant I, (√3/2, 1/2), (√2/2, √2/2) and (1/2, √3/2), reflected into the other quadrants.')
T['pc:the-unit-circle'] = f'''
<h2 id="deep-uc">The unit circle</h2>
<p>The <b>unit circle</b> is the circle of radius 1 centred at the origin, x² + y² = 1. Put an angle θ in standard position. Its terminal side crosses the unit circle at exactly one point P(θ), and we <i>define</i></p>
<p style="text-align:center">cos θ = x-coordinate of P, &nbsp;&nbsp;&nbsp; sin θ = y-coordinate of P, &nbsp;&nbsp;&nbsp; tan θ = sin θ / cos θ</p>
<p>For angles between 0 and π/2 this agrees with the right-triangle definitions you may know (opposite over hypotenuse, with hypotenuse 1). But the unit-circle version works for <b>every</b> angle: obtuse, negative, or many turns round. This is what turns sine and cosine into functions defined for all real numbers. Because the radius is 1, an arc of length t ends at angle t radians, so you can read P(t) as "walk a distance t round the circle from (1, 0)".</p>
{f4}
<h2 id="deep-special">Where the special values come from</h2>
<p>Three triangles give every exact value you need. At 45° the triangle is isosceles, so x = y, and x² + x² = 1 gives x = √2/2. At 30° and 60°, the 30-60-90 triangle (half of an equilateral triangle with side 1) has short side 1/2 and long side √3/2. So P(π/6) = (√3/2, 1/2), P(π/4) = (√2/2, √2/2) and P(π/3) = (1/2, √3/2). Every other special point is one of these reflected across an axis: the numbers stay the same, only the signs change, according to the quadrant.</p>
<h2 id="deep-props">Properties you can read off the circle</h2>
<ul>
<li><b>Pythagorean identity</b>: since P lies on x² + y² = 1, cos²θ + sin²θ = 1 for every θ.</li>
<li><b>Range</b>: x and y never leave [−1, 1], so −1 ≤ sin θ ≤ 1 and −1 ≤ cos θ ≤ 1.</li>
<li><b>Periodicity</b>: θ and θ + 2π give the same point, so sin and cos repeat every 2π.</li>
<li><b>Symmetry</b>: θ and −θ are reflections in the x axis, so cos(−θ) = cos θ (cosine is even) and sin(−θ) = −sin θ (sine is odd).</li>
<li><b>Signs by quadrant</b>: in I both are positive; in II only sine; in III only tangent (both negative, ratio positive); in IV only cosine.</li>
</ul>
<h2 id="deep-uc-ex">More worked examples</h2>
<p><b>A.</b> Find sin, cos and tan of 5π/6. It is in Quadrant II, the reflection of π/6. So cos(5π/6) = −√3/2, sin(5π/6) = 1/2, tan(5π/6) = (1/2)/(−√3/2) = −√3/3.</p>
<p><b>B.</b> Find the point P(7π/4). 7π/4 = 2π − π/4, in Quadrant IV: P = (√2/2, −√2/2), so tan(7π/4) = −1.</p>
<p><b>C.</b> The terminal side of θ passes through (−3/5, 4/5), which is on the unit circle since 9/25 + 16/25 = 1. So cos θ = −3/5, sin θ = 4/5, tan θ = −4/3, and θ is in Quadrant II.</p>
'''

# ============ Topic 5: linear and angular speed ============
s = ''
cx, cy, R = 150, 140, 90
s += '<circle class="c1" cx="%d" cy="%d" r="%d" fill="none"/>' % (cx, cy, R)
for k in range(6):
    a = D(15 + 60 * k)
    s += L(cx, cy, cx + R * math.cos(a), cy - R * math.sin(a), 'gh')
s += dot(cx, cy, 'dt', 4)
s += arc(cx, cy, 40, 20, 100, 'c2') + tx(cx - 4, cy - 50, 'ω', 'ti', 'end')
P = (cx + R * math.cos(D(30)), cy - R * math.sin(D(30)))
s += dot(P[0], P[1], 'dt2', 5)
ux, uy = -math.sin(D(30)), -math.cos(D(30))
s += L(P[0], P[1], P[0] + 70 * ux, P[1] + 70 * uy, 'c3') + '<polygon class="arh" points="%.1f,%.1f %.1f,%.1f %.1f,%.1f"/>' % (P[0] + 70 * ux, P[1] + 70 * uy, P[0] + 60 * ux + 5 * uy, P[1] + 60 * uy - 5 * ux, P[0] + 60 * ux - 5 * uy, P[1] + 60 * uy + 5 * ux)
s += tx(P[0] + 70 * ux + 10, P[1] + 70 * uy, 'v = rω', 'ti', 'start')
s += tx(cx + R / 2 + 4, cy + 18, 'r', 'ti')
s += tx(300, 60, 'Angular speed ω = θ / t (rad per unit time)', 'ti', 'start')
s += tx(300, 84, 'Linear speed v = s / t = r ω', 'ti', 'start')
s += tx(300, 116, 'Every point of the wheel has the same ω;', 'sm', 'start') + tx(300, 132, 'points farther out move faster (v grows with r).', 'sm', 'start')
s += tx(300, 162, 'rpm → rad/s: × 2π / 60', 'tx', 'start') + tx(300, 184, 'one revolution = 2π rad', 'tx', 'start')
s += tx(300, 216, 'Belt or chain: the rims move at the same v,', 'sm', 'start') + tx(300, 232, 'so r₁ω₁ = r₂ω₂', 'sm', 'start')
f5 = fig(s, 640, 252, 'A wheel turning with angular speed omega and a point on its rim moving with linear speed v equals r omega', '<b>Figure 5.</b> Angular speed measures how fast the angle changes; linear speed measures how fast a point travels along its path. On a turning wheel they are linked by v = rω, with ω in radians per unit time.')
T['pc:linear-and-angular-speed'] = f'''
<h2 id="deep-speed">Two kinds of speed</h2>
<p>When something turns, there are two natural ways to say how fast. The <b>angular speed</b> ω (omega) is the angle turned per unit time, ω = θ/t, usually in radians per second or revolutions per minute (rpm). The <b>linear speed</b> v is the distance a point actually travels along its circular path per unit time, v = s/t. Dividing the arc-length formula s = rθ by t links them:</p>
<p style="text-align:center">v = r ω &nbsp;&nbsp;&nbsp; (ω in radians per unit time)</p>
{f5}
<p>Every point on a rigid turning wheel has the same angular speed, but its linear speed depends on how far it is from the centre. A point on the rim of a merry-go-round moves much faster than one near the middle, even though both go round once in the same time. To convert rpm to radians per second, multiply by 2π (radians per revolution) and divide by 60 (seconds per minute).</p>
<h2 id="deep-belts">Belts, chains and gears</h2>
<p>When a belt or chain connects two wheels, every point of the belt moves at the same linear speed, and so do the rims it touches. So r₁ω₁ = r₂ω₂: the smaller wheel spins faster. A 4 cm pulley on a motor at 1800 rpm drives a 12 cm pulley at 1800 × 4/12 = <b>600 rpm</b>. Meshing gears work the same way, with the number of teeth playing the role of the radius. A bicycle's chain does this between the pedals' chainring and the rear sprocket.</p>
<h2 id="deep-speed-ex">More worked examples</h2>
<p><b>A.</b> A bicycle wheel of radius 0.35 m turns at 200 rpm. ω = 200 × 2π/60 = 20.9 rad/s, and v = rω = 0.35 × 20.9 = <b>7.33 m/s</b>, about 26.4 km/h. That is also the bicycle's speed, since the tyre rolls without slipping.</p>
<p><b>B.</b> The Earth turns once in about 24 hours: ω = 2π/(24 × 3600 s) ≈ 7.27 × 10<sup>−5</sup> rad/s. A point on the equator, 6378 km from the axis, moves at v = rω ≈ 464 m/s ≈ <b>1670 km/h</b>.</p>
<p><b>C.</b> A merry-go-round makes one turn every 8 s. How fast is a rider 3 m from the centre moving? ω = 2π/8 = 0.785 rad/s, v = 3 × 0.785 = 2.36 m/s. A rider at 1.5 m moves exactly half as fast.</p>
'''

U = '''
<h2 id="deep-unit">How to use this unit</h2>
<p>Unit 4 sets up everything trigonometry is built on: what an angle is, how to measure it, and how the unit circle turns angles into numbers. Each topic below starts with a full explanation with figures, followed by the reference summary, worked examples, common mistakes and a flashcard deck. Work through them in order.</p>
<ol>
<li><b>Angles and Their Measure.</b> Standard position, positive and negative rotation, quadrants, coterminal angles, degrees-minutes-seconds.</li>
<li><b>Radian Measure.</b> The radian as arc over radius, 180° = π, converting both ways, and why calculus uses radians.</li>
<li><b>Arc Length and Sector Area.</b> s = rθ and A = ½r²θ, with applications to the Earth, pendulums and wipers.</li>
<li><b>The Unit Circle.</b> P(θ) = (cos θ, sin θ), the 16 special points, signs by quadrant, the Pythagorean identity.</li>
<li><b>Linear and Angular Speed.</b> ω and v = rω, rpm conversions, belts, chains and gears.</li>
</ol>
<p><b>What to be able to do when you finish.</b> Draw any angle in standard position and name its quadrant; find coterminal angles; convert between degrees, radians and DMS; compute arc lengths, sector areas and speeds; and write down the coordinates of every special point on the unit circle from memory, with the right signs.</p>
<p>A word on how it connects: Unit 5 defines all six trigonometric functions from the unit circle, Unit 6 graphs them by unwrapping the circle along the x axis, and in Calculus the radian is what makes the derivative of sin x equal cos x.</p>
<div class="cm-meta"><button onclick="openPractice((secById('PC 4') || {}).g, 'PC 4')">Practice unit 4</button></div>
'''

pages = {k: v for k, v in T.items()}
pages['pc:04-angles-and-the-unit-circle'] = U
json.dump(pages, open('pc4.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print({k: len(v.split()) for k, v in pages.items()})
