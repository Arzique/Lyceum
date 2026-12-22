# builds belts.html: long chapter notes for Varignon, Arts. 6/8-6/9. Run from this folder.
from nb import *
D = math.radians; E = math.exp
b = t(20, 26, 'Friction collects along the wrap', 'ti')
cx, cy, r = 130, 130, 56
b += circle(cx, cy, r, 'body') + '<path d="M%d,215 V%d A%d,%d 0 0 1 %d,%d V215" style="fill:none;stroke:%s;stroke-width:4"/>' % (cx - r, cy, r, r, cx + r, cy, AMB) + carrow(cx - r, 200, cx - r, 238, AMB, 2.6) + carrow(cx + r, 200, cx + r, 238, AMB, 2.6) + ct(cx - r - 10, 232, 'T₁', AMB, 'end', 13, True) + ct(cx + r + 10, 232, 'T₂ (larger)', AMB, 'start', 13, True) + t(cx, cy + 6, 'β = 180°', 'ti', 'middle')
b += t(360, 56, 'one small piece', 'ti', 'middle')
R = 150; c = (360, 262); f = lambda a, d=R: (c[0] + d * math.sin(D(a)), c[1] - d * math.cos(D(a)))
b += cpoly([f(a) for a in range(-15, 16)], AMB, 5) + dpoly([c, f(-15)], GREY, 1) + dpoly([c, f(15)], GREY, 1) + t(c[0], c[1] - 40, 'dθ', 'sm', 'middle')
p, q = f(-15), f(15); b += carrow(*p, p[0] - 48 * math.cos(D(15)), p[1] + 48 * math.sin(D(15)), AMB) + ct(p[0] - 50, p[1] + 32, 'T', AMB, 'middle', 13, True) + carrow(*q, q[0] + 60 * math.cos(D(15)), q[1] + 60 * math.sin(D(15)), AMB) + ct(q[0] + 56, q[1] + 36, 'T + dT', AMB, 'middle', 13, True) + carrow(360, 168, 360, 118, SKY) + ct(368, 160, 'dN', SKY, 'start', 13, True).replace('y="160.0"', 'y="138.0"').replace('x="368.0"', 'x="368.0"') + carrow(352, 124, 310, 122, VIO) + ct(316, 90, 'μ dN', VIO, 'middle', 13, True)
b += notes(500, 90, ['along: dT = μ dN', 'across: dN = T dθ', '*dT/T = μ dθ', '*T₂ = T₁ e<tspan dy="-5" style="font-size:10px">μβ</tspan>', 'β in radians', 'the radius drops out'])
fig1 = fig(1, svg(700, 276, 'A belt over a fixed drum with a small and a large tension, and a small belt element with its tensions, normal force and friction', b), 'Each piece adds a little friction in proportion to the tension already there. Such growth is always exponential.')
b = t(20, 26, 'How fast the ratio grows (μ = 0.30)', 'ti')
b += carrow(70, 210, 70, 44, GREY, 1.4) + carrow(70, 210, 400, 210, GREY, 1.4) + t(76, 50, 'T₂/T₁', 'sm') + t(398, 246, 'turns', 'sm', 'end')
X = lambda n: 70 + 150 * n; Y = lambda v: 210 - 3.2 * v
b += cpoly([(X(i / 40), Y(E(.3 * 2 * math.pi * i / 40))) for i in range(81)], TEAL, 3)
for n in (.5, 1, 1.5, 2):
    v = E(.6 * math.pi * n); b += circle(X(n), Y(v), 4, 'dt2') + ct(X(n) - 8, Y(v) - 8, '%.1f' % v, AMB, 'end', 13, True) + t(X(n), 228, '%g' % n, 'sm', 'middle')
b += notes(440, 84, ['two turns around a post:', '*43 times', 'so 100 N holds 4.3 kN', '*band brake:', '*M = (T₂ − T₁) r'])
fig2 = fig(2, svg(700, 256, 'Curve of the tension ratio against the number of turns, reaching 43 at two turns', b), 'That is how one sailor holds a ship with a rope around a bollard.')
b = t(20, 26, 'Rolling resistance is something else', 'ti')
b += '<path d="M40,190 H128 Q165,214 200,186 H320 V214 H40 Z" class="body"/>' + '<circle cx="165" cy="130" r="72" style="fill:#334155;stroke:#94a3b8;stroke-width:2"/>' + circle(165, 130, 4, 'dt2') + carrow(165, 134, 165, 178, PINK, 2.6) + ct(157, 172, 'L', PINK, 'end', 13, True) + carrow(169, 130, 226, 130, AMB, 2.6) + ct(216, 122, 'P', AMB, 'middle', 13, True) + carrow(193, 236, 187, 200, SKY, 2.6) + ct(202, 238, 'R', SKY, 'start', 13, True) + dim(165, 226, 187, 226, 'a', GREY, 0, 'end', -16, 4)
b += notes(400, 84, ['the ground gives way, so R', 'acts a little ahead of center', '*about the contact: P r = L a', '*P = (a/r) L', 'no sliding is involved', 'big wheels roll more easily'])
fig3 = fig(3, svg(700, 250, 'A wheel sinking slightly into soft ground, with the reaction acting a small distance ahead of the center', b), 'The dent is drawn far too large. For steel wheels on rails a is less than a millimeter.')
html = f'''<h4>What this article is for</h4>
<p>Wind a rope twice around a post, and you can hold a car with one hand. Belt drives, band brakes, capstans and climbing gear all use the same effect. The law behind it is short and surprising: the <b>size of the drum does not matter</b>.</p>
<h4>1. The belt equation</h4>
{fig1}
{eq('T₂ = T₁ e<sup>μβ</sup>', 'μβ = ln(T₂/T₁)')}
{ul('<b>T₂ is the larger tension</b>, on the side toward which the belt slips or is about to slip.', 'β is the angle of contact in <b>radians</b>: 180° = π, n turns = 2πn.', 'It holds only when slip <b>impends</b> or occurs (then with μ_k). Before that, T₂/T₁ is anything up to e<sup>μβ</sup>.', 'It also holds if the drum turns under the belt, and for drums that are not round.')}
{fig2}
<h4>2. Drives and brakes</h4>
<p>The torque on a pulley is (T₂ − T₁)r. In an open belt drive the <b>smaller</b> pulley has the smaller contact angle and slips first. Tightening the belt raises T₁, and so the torque that it can carry. V-belts wedge into a groove, which multiplies the friction.</p>
<h4>3. Rolling resistance</h4>
{fig3}
<h4>4. Worked examples</h4>
''' + ex(1, 'Rope over a beam', 'A 100 kg load hangs over a fixed round beam, with a contact angle of 90° and μ = 0.30.', f'e<sup>0.30π/2</sup> = 1.602. To raise it: 981(1.602) = <b>{981 * E(.15 * math.pi):.0f} N</b>. To keep it from falling: 981/1.602 = <b>{981 / E(.15 * math.pi):.0f} N</b>. Between these it rests.') \
 + ex(2, 'How many turns?', 'A 20 kN pull is to be held with 150 N, μ = 0.25.', f'β = ln(133.3)/0.25 = {math.log(20000 / 150) / .25:.2f} rad = {math.log(20000 / 150) / .25 / 2 / math.pi:.2f} turns. Take <b>3½ turns</b> (hands on the same side as needed).'.replace(' (hands on the same side as needed)', '')) \
 + ex(3, 'Belt drive', 'The slack side is at 200 N, the contact angle is 165°, μ = 0.35 and the pulley radius is 80 mm. Find the largest torque.', f'T₂ = 200e<sup>0.35(2.880)</sup> = {200 * E(.35 * D(165)):.0f} N. M = ({200 * E(.35 * D(165)):.0f} − 200)(0.080) = <b>{(200 * E(.35 * D(165)) - 200) * .08:.1f} N·m</b>.') \
 + ex(4, 'Band brake', 'A band covers 270° of a drum of radius 150 mm. μ_k = 0.30. The lever pulls the slack end with 250 N. Find the braking moment.', f'T₂ = 250e<sup>0.30(4.712)</sup> = {250 * E(.3 * 1.5 * math.pi):.0f} N. M = ({250 * E(.3 * 1.5 * math.pi):.0f} − 250)(0.150) = <b>{250 * (E(.45 * math.pi) - 1) * .15:.0f} N·m</b>. If the drum turns the other way, the lever holds the tight end and the brake is four times weaker.') \
 + ex(5, 'Measuring μ', 'A cord over a rod with 180° of contact slips when the weights are 5.0 N and 11.0 N.', f'μ = ln(2.2)/π = <b>{math.log(2.2) / math.pi:.2f}</b>.') \
 + ex(6, 'Block and rope', 'A 40 kg block on a floor (μ_s = 0.40) is tied to a rope that goes over a fixed rod (90°, μ_s = 0.20) and hangs down. What hanging mass starts it?', f'The block needs 0.40(40)g = 16g. The hanging side is the larger: m = 16e<sup>0.20π/2</sup> = <b>{16 * E(.1 * math.pi):.1f} kg</b>.') \
 + ex(7, 'Rolling', 'A cart weighs 3 kN and has 300 mm radius wheels, with a = 4 mm on gravel. Find the pull.', 'P = (4/300)(3000) = <b>40 N</b>. To drag it with μ_k = 0.5 would take 1500 N.') + f'''
<h4>5. Common mistakes</h4>
{ul('Using degrees in the exponent.', 'Putting the larger tension in the place of T₁.', 'Using the equation where no slip impends.', 'Adding ratios for two drums. They <b>multiply</b> (the angles add if μ is the same).', 'Applying it to a pulley on a free axle. There T₁ = T₂.', 'Confusing rolling resistance with the friction that keeps a wheel from slipping.')}
<h4>6. Check yourself</h4>
{ul('One turn gives a ratio of 6. What do two turns give? (36.)', 'Would a thicker post help? (Not by the law.)', 'Which pulley slips first in an open drive? (The small one.)')}
<h4>Summary</h4>
<p>At impending slip T₂ = T₁e<sup>μβ</sup>, with β in radians and T₂ on the side toward which the belt would slip. Radius does not matter for the ratio, only for the torque (T₂ − T₁)r. Rolling resistance P = (a/r)L comes from the dent in the ground, not from sliding.</p>
'''
finish('belts', html)
