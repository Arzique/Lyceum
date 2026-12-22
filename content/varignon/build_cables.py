# builds cables.html: long chapter notes for Varignon, Art. 5/8. Run from this folder.
from nb import *
b = t(20, 26, 'From the lowest point to P: three forces, one triangle', 'ti')
f = lambda x: 180 - 110 * (x / 190) ** 2
pts = [(230 + x, f(x)) for x in range(-190, 191, 5)]; b += cpoly(pts, '#94a3b8', 2) + ceiling(26, 60, 70).replace('xx', '') + ceiling(400, 440, 70)
pp = [(230 + x, f(x)) for x in range(0, 141, 5)]; b += cpoly(pp, TEAL, 4) + circle(230, 180, 4, 'dt2') + circle(370, f(140), 4, 'dt2')
sl = 220 * 140 / 190 ** 2; u = (1 / math.hypot(1, sl), -sl / math.hypot(1, sl))
b += carrow(226, 180, 160, 180, SKY, 2.6) + ct(164, 198, 'T₀', SKY, 'middle', 13, True) + carrow(372, f(140) - 2, 372 + 78 * u[0], f(140) + 78 * u[1], AMB, 2.6) + ct(372 + 82 * u[0] + 4, f(140) + 82 * u[1] + 14, 'T', AMB, 'start', 13, True) + carrow(300, 172, 300, 226, PINK, 2.6) + ct(308, 224, 'W = wx', PINK, 'start', 13, True)
b += dpoly([(230, 180), (230, 244)], GREY, 1) + dpoly([(370, f(140)), (370, 244)], GREY, 1) + dim(230, 244, 370, 244, 'x', GREY, 0, 'middle', 0, -5) + t(226, 172, 'lowest', 'sm', 'end') + t(378, f(140) + 16, 'P', 'ti')
b += col(500, 190, 610, 190, SKY, 2.6) + col(610, 190, 610, 110, PINK, 2.6) + col(500, 190, 610, 110, AMB, 2.6) + ct(555, 208, 'T₀', SKY, 'middle', 13, True) + ct(618, 154, 'W', PINK, 'start', 13, True) + ct(546, 142, 'T', AMB, 'end', 13, True) + t(555, 234, 'tan θ = W/T₀', 'ti', 'middle') + t(526, 186, 'θ', 'sm')
fig1 = fig(1, svg(700, 256, 'A hanging cable with the piece between its lowest point and a point P isolated, and the force triangle of the horizontal pull, the load and the tension', b), 'At the lowest point the cable is horizontal, so it can only pull sideways with T₀. That T₀ is the horizontal part of the tension everywhere.')
b = t(20, 26, 'Same span and sag, two loadings', 'ti')
from math import cosh
a = 1.0
lo, hi = .2, 5
for _ in range(80):
    mid = (lo + hi) / 2
    if mid * (cosh(1 / mid) - 1) > 1: lo = mid
    else: hi = mid
c = lo
ox, oy, S = 210, 230, 150
b += cpoly([(ox + S * i / 40, oy - S * (i / 40) ** 2) for i in range(-40, 41)], SKY, 2.6) + cpoly([(ox + S * i / 40, oy - S * c * (cosh(i / 40 / c) - 1)) for i in range(-40, 41)], AMB, 2.6)
b += circle(ox - S, oy - S, 5, 'dt2') + circle(ox + S, oy - S, 5, 'dt2') + dpoly([(ox - S, oy - S), (ox + S, oy - S)], GREY, 1) + dim(ox, oy - S, ox, oy, 'h', GREY, 0, 'start', 6, 4) + t(ox, oy - S - 8, 'L = 2h', 'sm', 'middle')
b += ct(400, 96, 'parabola: deck load,', SKY, 'start', 14, True) + ct(400, 116, 'w constant per horizontal meter', SKY, 'start', 12) + ct(400, 156, 'catenary: own weight,', AMB, 'start', 14, True) + ct(400, 176, 'μ constant per meter of cable', AMB, 'start', 12) + t(400, 210, 'the steep parts weigh more,', 'sm') + t(400, 226, 'so the catenary is fuller there', 'sm')
fig2 = fig(2, svg(700, 246, 'A parabola and a catenary with the same end points and lowest point; the catenary lies slightly outside', b), 'Even with this very deep sag the curves are close. For a tight cable you can hardly tell them apart.')
T0 = 20 * 200 ** 2 / (8 * 25); Tm = math.hypot(T0, 20 * 100)
def cat(L, S_):
    lo, hi = 1e-3, 5   # x = mu L / 2T0
    return None
muL = 12 * 9.81
lo, hi = 1, 1e6
for _ in range(100):
    m = (lo + hi) / 2
    if m / muL * (cosh(muL * 50 / m) - 1) > 10: lo = m
    else: hi = m
TC = lo
html = f'''<h4>What this article is for</h4>
<p>Suspension bridges, power lines, ropeways and guy wires use cables because a cable is light and carries its load in pure tension. A cable cannot push or resist bending, so it <b>changes its shape</b> to suit the load. The question is always the same: given span, sag and load, how large is the tension?</p>
<h4>1. The basic equation</h4>
{fig1}
{ul('Horizontal: T cos θ = T₀, the same at every point.', 'Vertical: T sin θ = W, the load between the lowest point and P.', 'So dy/dx = tan θ = W/T₀. The slope at a point equals the load up to there divided by T₀.')}
{eq('d²y/dx² = w/T₀', 'T = √(T₀² + W²)')}
<p>T is <b>smallest at the lowest point</b> (T₀) and largest at the highest support.</p>
<h4>2. Parabolic cable</h4>
<p>If the load w is constant per <b>horizontal</b> meter, as with a bridge deck, integrate twice:</p>
{eq('y = wx²/(2T₀)')}
<p>For supports at the same height with span L and sag h, put x = L/2, y = h:</p>
{eq('T₀ = wL²/(8h)', 'T_max = √(T₀² + (wL/2)²)')}
<p>The length is close to S = L(1 + (8/3)(h/L)²) for small sag. If the supports are at <b>different heights</b>, measure x and y from the lowest point: h_A = wx_A²/(2T₀), h_B = wx_B²/(2T₀) and x_A + x_B = L.</p>
<h4>3. Catenary</h4>
<p>A cable that carries only its own weight μ per meter <b>of cable</b> takes the form of a catenary (from the Latin for chain):</p>
{eq('y = (T₀/μ)(cosh(μx/T₀) − 1)', 's = (T₀/μ) sinh(μx/T₀)', 'T = T₀ + μy')}
<p>To find T₀ from span and sag you must solve by trial or with a solver. Start from the parabola’s value.</p>
{fig2}
<h4>4. Point loads</h4>
<p>If a light cable carries a few hanging weights, it is a chain of straight segments. Each segment is a two-force member, and each load point is a joint. T₀, the horizontal component, is again the same in all segments.</p>
<h4>5. Worked examples</h4>
''' + ex(1, 'Bridge cable', 'Span 200 m, sag 25 m, load 20 kN per horizontal meter on this cable.', f'T₀ = 20(200)²/(8·25) = <b>4000 kN</b>. Load on one half: 2000 kN. T_max = √(4000² + 2000²) = <b>{Tm:.0f} kN</b>, at the towers.') \
 + ex(2, 'Angle at the tower', 'In Example 1, what is the slope at the tower?', 'tan θ = 2000/4000, θ = <b>26.6°</b>. Check: for a parabola the slope at the end is 4h/L = 0.5 ✓.') \
 + ex(3, 'Less sag', 'What if the sag is only 10 m?', f'T₀ = 20(200)²/80 = <b>10 000 kN</b>. T_max = <b>{math.hypot(10000, 2000):.0f} kN</b>. A flat cable is an expensive cable.') \
 + ex(4, 'Length', 'Find the length of the cable in Example 1.', f'S = 200(1 + (8/3)(0.125)²) = <b>{200 * (1 + 8 / 3 / 64):.1f} m</b>. (The next term lowers this by {200 * 32 / 5 * .125 ** 4:.1f} m.)') \
 + ex(5, 'Supports at different heights', 'A cable with w = 5 kN/m spans 90 m. The left support is 8 m above the lowest point and the right one 32 m.', 'x is proportional to √h, so x_B = 2x_A: x_A = 30 m, x_B = 60 m. T₀ = 5(30)²/(2·8) = <b>281 kN</b>. T_B = √(281² + 300²) = <b>411 kN</b>.') \
 + ex(6, 'Power line', 'A line of 12 kg/m hangs between supports 100 m apart with a sag of 10 m.', f'μ = 12(9.81) = 117.7 N/m. Parabola: T₀ = 117.7(100)²/80 = {muL * 1e4 / 80 / 1000:.2f} kN. Solving the catenary equation gives T₀ = <b>{TC / 1000:.2f} kN</b>, about 2% more. T_max = T₀ + μh = <b>{(TC + muL * 10) / 1000:.2f} kN</b>.') \
 + ex(7, 'One hanging weight', 'A 300 N lamp hangs from the middle of a light wire between posts 8 m apart, 0.5 m below the posts.', f'Joint: 2T sin θ = 300 with sin θ = 0.5/√(16.25) = 0.124. T = <b>{150 / (.5 / math.sqrt(16.25)):.0f} N</b>, four times the lamp’s weight.') + f'''
<h4>6. Common mistakes</h4>
{ul('Using L in y = wx²/2T₀ where x = L/2 belongs.', 'Measuring from a support instead of the lowest point.', 'Calling T₀ the largest tension. It is the smallest.', 'Mixing weight per horizontal meter with weight per meter of cable.', 'Putting the lowest point at midspan when the supports have different heights.')}
<h4>7. Check yourself</h4>
{ul('Why can no cable be pulled perfectly straight if it has weight? (T₀ would be infinite.)', 'You double the sag. What happens to T₀? (It halves.)', 'Where does an overloaded uniform cable break? (At the highest support.)')}
<h4>Summary</h4>
<p>Isolate the cable from its lowest point to P: T₀, W and T form a triangle, and d²y/dx² = w/T₀. Load per horizontal meter gives a parabola with T₀ = wL²/8h. Own weight gives a catenary with T = T₀ + μy. The greatest tension is at the highest support, and less sag means more tension.</p>
'''
finish('cables', html)
