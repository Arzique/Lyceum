# builds bearings.html: long chapter notes for Varignon, Arts. 6/6-6/7. Run from this folder.
from nb import *
D = math.radians
b = t(20, 26, 'The shaft climbs a little, then slips', 'ti')
b += '<path d="M40,70 H240 V220 H40 Z M140,74 a70,70 0 1,0 0.1,0 Z" fill-rule="evenodd" class="body"/>'
ph = 18; cx, cy, r = 146, 150, 62
a = D(ph); e = (cx + r * math.sin(a), cy + r * math.cos(a))
b += '<circle cx="%d" cy="%d" r="%d" style="fill:#475569;stroke:#94a3b8;stroke-width:1.5"/>' % (cx, cy, r) + '<circle cx="%d" cy="%d" r="%.1f" style="fill:none;stroke:%s;stroke-width:1.8;stroke-dasharray:4 3"/>' % (cx, cy, r * math.sin(a), TEAL) + circle(cx, cy, 3.5, 'dt2')
b += carrow(cx, 92, cx, 140, PINK, 2.8) + ct(cx - 8, 112, 'L', PINK, 'end', 13, True) + carrow(e[0], e[1] + 4, e[0], e[1] - 76, SKY, 2.8) + ct(e[0] + 8, e[1] - 62, 'R', SKY, 'start', 13, True) + col(cx, cy, *e, GREY, 1.2) + t(cx + 3, cy + 40, 'φ', 'ti').replace('class="ti"', 'class="ti"') + spin(cx, cy, 44, 210, 130, AMB) + ct(cx - 52, cy + 4, 'M', AMB, 'end', 13, True)
b += notes(310, 80, ['*R = L, but beside it', 'distance r sin φ: tangent to', 'the friction circle (dashed)', '*M = L r sin φ ≈ μ L r', 'μ is small when oiled,', 'so sin φ ≈ tan φ = μ'])
fig1 = fig(1, svg(700, 236, 'A shaft in a loose bearing touching it to the right of the lowest point, with the load and the offset reaction', b), 'The clearance and the angle are exaggerated. The load L and the reaction R form a couple that the driving moment M must balance.')
b = t(20, 26, 'A disk rubs ring by ring', 'ti')
b += circle(130, 135, 80, 'body') + '<circle cx="130" cy="135" r="52" style="fill:none;stroke:%s;stroke-width:9;stroke-opacity:.7"/>' % AMB + circle(130, 135, 3.5, 'dt2') + carrow(130, 135, 130 + 48 * math.cos(.6), 135 - 48 * math.sin(.6), GREY, 1.6) + t(150, 116, 'r', 'ti') + ct(130, 78, 'dr', AMB, 'middle', 12, True) + carrow(182, 140, 182, 176, PINK, 2.2) + t(130, 238, 'ring: dA = 2πr dr,  dM = μ p r dA', 'sm', 'middle')
for ox, nm, f_, fr in ((290, 'new: p constant', lambda q: 34, 'M = ⅔ μPR'), (490, 'worn in: p r constant', lambda q: min(90, 17 / max(q, .05)), 'M = ½ μPR')):
    b += rect(ox, 180, 160, 10, 'body', 0); pts = []
    for i in range(-20, 21):
        q = abs(i) / 20; h = f_(q); pts.append((ox + 80 + 4 * i, 180 - h))
    b += fillp([(ox, 180)] + pts + [(ox + 160, 180)], SKY, .25) + cpoly(pts, SKY, 2.2) + t(ox + 80, 212, nm, 'ti', 'middle') + ct(ox + 80, 234, fr, AMB, 'middle', 14, True) + dpoly([(ox + 80, 80), (ox + 80, 196)], GREY, 1)
b += t(470, 70, 'pressure across the disk', 'sm', 'middle')
fig2 = fig(2, svg(700, 250, 'A disk with a ring element, and two pressure distributions across a disk: constant when new and high at the center when worn in', b), 'The outer parts travel farther and wear faster. The load then moves toward the center, where its lever arm is shorter, so the friction moment falls to 3/4.')
col_new = lambda P, Ro, Ri, m: 2 / 3 * m * P * (Ro ** 3 - Ri ** 3) / (Ro ** 2 - Ri ** 2)
html = f'''<h4>What this article is for</h4>
<p>Every wheel and shaft turns in something, and that something resists. In a bearing we want little friction; in a clutch or a disk brake we want a lot. Both come from the same step: find the friction force on a small piece, multiply by its arm, and add up.</p>
<h4>1. Journal bearings (load across the shaft)</h4>
{fig1}
<p>At rest the shaft sits at the bottom. When it starts to turn it <b>rolls up</b> the bearing until it slips. There the reaction R makes the angle φ with the normal. Its distance from the center is the radius of the <b>friction circle</b>:</p>
{eq('r_f = r sin φ ≈ μr', 'M = Lr_f')}
<p>In problems with levers and pulleys, draw R <b>tangent to the friction circle</b>, on the side where it opposes the turning. Everything else is ordinary statics.</p>
<h4>2. Thrust bearings, clutches and disk brakes (load along the shaft)</h4>
{fig2}
{table(['Surface', 'Full disk R', 'Ring from R_i to R_o'], ['new, uniform p', '⅔μPR', '⅔μP(R_o³ − R_i³)/(R_o² − R_i²)'], ['worn in, pr constant', '½μPR', '½μP(R_o + R_i)'])}
<p>The new-disk formula comes from p = P/(πR²): M = ∫μpr(2πr dr) = 2πμpR³/3 = ⅔μPR. A clutch with several plates has several rubbing pairs. Each carries the <b>full</b> axial force, so multiply M by the number of pairs.</p>
<h4>3. Worked examples</h4>
''' + ex(1, 'Friction in a journal', 'A 50 mm diameter shaft carries 4 kN. μ = 0.08. Find the moment to keep it turning.', 'r_f = 0.08(25) = 2.0 mm. M = 4000(0.0020) = <b>8.0 N·m</b>.') \
 + ex(2, 'Pulley that is not perfect', 'A 300 mm pulley turns on a 30 mm shaft, μ = 0.20. What force P raises a 500 N load?', 'r_f = 15 sin 11.3° = 2.94 mm. The shaft reaction moves 2.94 mm toward the P side for raising... check: P(150 − 2.94) = 500(150 + 2.94), since friction takes away from P’s arm.', f'P = 500(152.94/147.06) = <b>{500 * 152.94 / 147.06:.0f} N</b>. To let it down slowly: 500(147.06/152.94) = <b>{500 * 147.06 / 152.94:.0f} N</b>.').replace('The shaft reaction moves 2.94 mm toward the P side for raising... check: P(150 − 2.94) = 500(150 + 2.94), since friction takes away from P’s arm.', 'For raising, the reaction on the pulley acts 2.94 mm toward the P side. That shortens the arm of P and lengthens the arm of the load: P(150 − 2.94) = 500(150 + 2.94).') \
 + ex(3, 'Clutch', 'One pair of full disks, R = 150 mm, P = 2 kN, μ = 0.30.', 'New: ⅔(0.30)(2000)(0.150) = <b>60 N·m</b>. Worn in: ½(0.30)(2000)(0.150) = <b>45 N·m</b>. Design with the smaller value.') \
 + ex(4, 'Ring', 'The same, but a ring from 100 to 150 mm.', f'New: <b>{col_new(2000, .15, .1, .3):.1f} N·m</b>. Worn: ½(0.30)(2000)(0.250) = <b>75 N·m</b>. A ring beats a full disk, and the two models nearly agree.') \
 + ex(5, 'Multi-plate clutch', 'How many rubbing pairs like Example 4 (worn) does a 280 N·m motor need?', '280/75 = 3.7, so <b>4 pairs</b>.') \
 + ex(6, 'Floor polisher', 'A polisher weighs 250 N and rests on one 400 mm disk, μ = 0.35. What sideways force at the 0.9 m handle holds it from spinning (uniform pressure)?', f'M = ⅔(0.35)(250)(0.200) = {2 / 3 * .35 * 250 * .2:.1f} N·m. As a couple with arm 0.9 m (floor reaction at the disk): <b>{2 / 3 * .35 * 250 * .2 / .9:.0f} N</b>.') + f'''
<h4>4. Common mistakes</h4>
{ul('Using the diameter instead of the radius.', 'Drawing the shaft reaction through the center, which means no friction.', 'Leaving R in mm and calling the answer N·m.', 'Using the uniform-pressure result for worn-in plates.', 'Dividing the axial force among the plates. Each pair feels all of it.')}
<h4>5. Check yourself</h4>
{ul('Why does a thinner shaft waste less energy? (Smaller friction circle.)', 'Which has more torque, new or worn-in plates? (New, by 4/3 for a full disk.)', 'What does the friction circle become when μ = 0? (A point: the reaction passes through the center.)')}
<h4>Summary</h4>
<p>In a journal bearing the reaction is tangent to a circle of radius r sin φ ≈ μr, so M = μLr. On a flat disk integrate μp r dA: ⅔μPR when new and ½μPR when worn in. Rings use the two-radius formulas, and rubbing pairs add.</p>
'''
finish('bearings', html)
