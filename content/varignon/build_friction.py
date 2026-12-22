# builds friction.html: long chapter notes for Varignon, Arts. 6/1-6/3. Run from this folder.
from nb import *
b = t(20, 26, 'Push harder and harder: what friction does', 'ti')
b += carrow(60, 200, 60, 50, GREY, 1.5) + carrow(60, 200, 360, 200, GREY, 1.5) + t(66, 56, 'friction F', 'sm') + t(356, 218, 'push P', 'sm', 'end')
b += cpoly([(60, 200), (190, 82)], SKY, 3) + cpoly([(190, 82), (196, 108), (350, 108)], PINK, 3) + dpoly([(60, 82), (190, 82)], GREY, 1.2) + dpoly([(190, 82), (190, 200)], GREY, 1.2) + ct(54, 86, 'μ_s N', AMB, 'end', 13, True) + ct(54, 112, 'μ_k N', AMB, 'end', 13, True) + dpoly([(60, 108), (196, 108)], GREY, 1)
b += ct(108, 190, 'rest: F = P', SKY, 'start', 13, True) + ct(214, 98, 'sliding: F = μ_k N', PINK, 'start', 13, True) + t(190, 234, 'slip impends', 'sm', 'middle')
b += rect(470, 90, 110, 70, 'body') + ground(420, 650, 160) + carrow(410, 118, 466, 118, AMB) + ct(410, 110, 'P', AMB, 'start', 13, True) + carrow(525, 125, 525, 186, PINK) + ct(518, 184, 'mg', PINK, 'end', 13, True) + carrow(548, 214, 548, 164, SKY) + ct(556, 212, 'N', SKY, 'start', 13, True) + carrow(500, 168, 446, 168, VIO) + ct(442, 184, 'F', VIO, 'end', 13, True) + t(525, 60, 'free-body diagram', 'ti', 'middle')
fig1 = fig(1, svg(700, 244, 'Graph of friction force against push, rising to a peak and dropping to a constant, beside a block with push, weight, normal force and friction', b), 'μ_s N is a ceiling, not a value that friction always has. N moves toward the front of the block so that the moments balance.')
b = t(20, 26, 'The friction angle and the cone', 'ti')
b += rect(70, 110, 120, 60, 'body') + ground(30, 240, 170) + fillp([(130, 170), (130 + 130 * math.tan(math.radians(22)), 40), (130 - 130 * math.tan(math.radians(22)), 40)], TEAL, .2) + dpoly([(130, 170), (130, 40)], GREY, 1.2) + col(130, 170, 130 + 130 * math.tan(math.radians(22)), 40, TEAL, 2) + col(130, 170, 130 - 130 * math.tan(math.radians(22)), 40, TEAL, 2) + ct(142, 62, 'φ_s', TEAL, 'start', 13, True)
b += carrow(130, 170, 118, 84, AMB, 2.8) + ct(112, 82, 'R', AMB, 'end', 13, True) + t(130, 206, 'R inside the cone: rest', 'sm', 'middle')
a = math.radians(22); g = lambda s, h: (330 + s * math.cos(a) - h * math.sin(a), 200 - s * math.sin(a) - h * math.cos(a))
b += fillp([(300, 212), (540, 212), (540, 212 - 240 * math.tan(a))], '#334155', .8) + col(300, 212, 540, 212 - 240 * math.tan(a), '#94a3b8', 2.4)
b += '<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f L%.1f,%.1f Z" class="body"/>' % (*g(70, 0), *g(140, 0), *g(140, 46), *g(70, 46))
c = g(105, 23); b += carrow(*c, c[0], c[1] + 72, PINK) + ct(c[0] + 8, c[1] + 70, 'mg', PINK, 'start', 13, True) + t(334, 207, 'θ', 'ti').replace('x="334.0"', 'x="336.0"')
b += t(420, 236, 'slides when θ > φ_s, whatever the mass', 'sm', 'middle') + notes(560, 70, ['*tan φ_s = μ_s', '*tan φ_k = μ_k', 'R = N and F together', '*repose angle:', '*θ_max = φ_s'])
fig2 = fig(2, svg(700, 248, 'A block with its friction cone, and a block on an incline whose angle is compared with the friction angle', b), 'Replacing N and F by one reaction R at the angle φ removes an unknown. The next article uses this all the time.')
b = t(20, 26, 'Slip or tip?', 'ti')
for ox, h, nm, c in ((60, 60, 'push low: it slips', TEAL), (260, 128, 'push high: it tips', PINK)):
    b += rect(ox, 60, 80, 140, 'body') + ground(ox - 30, ox + 120, 200) + carrow(ox - 50, 200 - h, ox - 4, 200 - h, AMB) + ct(ox - 48, 192 - h, 'P', AMB, 'start', 13, True) + carrow(ox + 40, 120, ox + 40, 174, PINK) + ct(ox + 34, 170, 'W', PINK, 'end', 13, True)
    x = ox + (62 if h < 100 else 80); b += carrow(x, 246, x, 204, SKY) + ct(x + 8, 244, 'N', SKY, 'start', 13, True) + carrow(ox + 24, 210, ox - 20, 210, VIO) + ct(ox - 24, 226, 'F', VIO, 'end', 13, True) + ct(ox + 40, 50, nm, c, 'middle', 13, True)
b += notes(440, 90, ['*slip: P = μ_s W', '*tip: P h = W b/2', 'the smaller P happens first', '*slips if h < b/(2μ_s)', 'at tipping N sits at the edge'])
fig3 = fig(3, svg(700, 258, 'Two equal tall boxes pushed at a low and at a high point, the normal force moving to the front edge for the high push', b), 'The normal force moves forward as the push rises. It cannot leave the base. When it reaches the edge, the box tips.')
N = 981 * math.cos(math.radians(20)) + 100 * math.sin(math.radians(20)); F = 981 * math.sin(math.radians(20)) - 100 * math.cos(math.radians(20))
html = f'''<h4>What this article is for</h4>
<p>So far most surfaces were smooth. Real surfaces resist sliding. Without friction you could not walk, brake, or keep a nail in a wall. With it, machines get hot and wear. This article gives the simple model for <b>dry friction</b> and, most of all, a safe way to decide whether something slides.</p>
<h4>1. The model</h4>
{fig1}
{table(['Case', 'Friction force', 'What you may write'], ['at rest', '0 ≤ F ≤ μ_s N', 'F from equilibrium'], ['slip impends', 'F = μ_s N', 'this and equilibrium'], ['sliding', 'F = μ_k N', 'this; ΣF may not be zero'])}
{ul('Friction acts <b>along</b> the contact and opposes the slip that occurs or that would occur without it.', 'μ belongs to a <b>pair</b> of surfaces. Values in tables can be off by 25% or more.', 'It hardly depends on the area of contact or on speed.', 'μ_k is usually a little smaller than μ_s. That is why things start with a jerk.')}
<h4>2. The friction angle</h4>
{fig2}
{eq('tan φ_s = μ_s')}
<h4>3. Three types of problem</h4>
<ol><li><b>Slip is said to impend.</b> (“the smallest force to move”, “the largest angle”.) Set F = μ_s N and solve.</li>
<li><b>Not known.</b> Assume rest. Solve for the F that is <b>needed</b>. Compare with μ_s N. If F ≤ μ_s N, the body rests and F is the needed value. If not, it slides and F = μ_k N.</li>
<li><b>Sliding is given.</b> F = μ_k N at once.</li></ol>
<p>With <b>several contacts</b>, slip does not have to begin at all of them at the same time. Guess one, solve, and check that the others need no more than μ_s N.</p>
<h4>4. Slipping or tipping</h4>
{fig3}
<h4>5. Worked examples</h4>
''' + ex(1, 'Does it slide?', 'A 100 kg block on a 20° incline (μ_s = 0.20, μ_k = 0.17) is pushed toward the incline by a horizontal 100 N.', f'N = 981 cos 20° + 100 sin 20° = {N:.0f} N. Needed: F = 981 sin 20° − 100 cos 20° = {F:.0f} N up the slope.', f'Available: 0.20({N:.0f}) = {.2 * N:.0f} N. Not enough, so it slides down, and F = 0.17({N:.0f}) = <b>{.17 * N:.0f} N</b>.') \
 + ex(2, 'Range of a force', 'For the same block, between which horizontal pushes does it stay at rest?', f'Use the reaction R at φ_s = 11.31° from the normal. Down impends: P = 981 tan(20° − 11.31°) = <b>{981 * math.tan(math.radians(20 - 11.3099)):.0f} N</b>. Up impends: P = 981 tan(20° + 11.31°) = <b>{981 * math.tan(math.radians(31.3099)):.0f} N</b>.') \
 + ex(3, 'Pull at an angle', 'Which direction of pull moves a crate of weight W on a level floor with the least force?', 'P cos θ = μ_s(W − P sin θ), so P = μ_s W/(cos θ + μ_s sin θ). The bottom is largest for tan θ = μ_s: pull at <b>θ = φ_s</b>, and P = <b>W sin φ_s</b>.') \
 + ex(4, 'Slip or tip', 'A cabinet weighs 600 N, is 0.8 m wide and is pushed 1.5 m above the floor. μ_s = 0.30.', 'Slip: 0.30(600) = 180 N. Tip: 600(0.4)/1.5 = <b>160 N</b>. It tips first. Push lower than 0.4/0.30 = 1.33 m to make it slide.') \
 + ex(5, 'Ladder', 'A uniform ladder leans on a smooth wall at angle θ to the floor. What is the smallest θ?', 'N_floor = W, F = N_wall. About the foot: N_wall(L sin θ) = W(L/2) cos θ, so F = W/(2 tan θ) ≤ μ_s W. <b>tan θ ≥ 1/(2μ_s)</b>. With μ_s = 0.30 that is 59°.') \
 + ex(6, 'Two blocks', 'Block A (200 N) lies on block B (300 N). μ_s = 0.40 between the blocks and 0.20 on the floor. A cord holds A to a wall. What pull on B moves it?', 'B slips on both faces: P = 0.40(200) + 0.20(500) = <b>180 N</b>. Without the cord both would move together at 0.20(500) = 100 N.') \
 + ex(7, 'Rear or all wheels', 'A car of weight W has 45% of it on the rear wheels, which alone are braked. μ_s = 0.7. What slope can it stand on?', 'If the slope hardly changes the shares, F = 0.7(0.45)W cos θ = W sin θ, tan θ = 0.315, θ = <b>17.5°</b>. With all wheels braked: 35°.') + f'''
<h4>6. Common mistakes</h4>
{ul('Writing F = μ_s N without knowing that slip impends.', 'Taking N = mg out of habit. Other forces and slopes change N.', 'Drawing friction in the wrong direction. Ask which way the body would slip on ice.', 'Forgetting that friction on the other body is opposite.', 'Not checking for tipping when the body is tall.', 'Keeping the static value after you have found that the body slides.')}
<h4>7. Check yourself</h4>
{ul('A 50 N block lies on a floor with μ_s = 0.4 and nobody touches it. How large is F? (Zero.)', 'You double the mass on an incline. Does the slip angle change? (No.)', 'Can friction act in the direction of motion? (Yes: a box on a truck that speeds up.)')}
<h4>Summary</h4>
<p>At rest F comes from equilibrium and is at most μ_s N. At impending slip F = μ_s N, and in sliding F = μ_k N. The total reaction leans away from the normal by at most φ_s = tan⁻¹ μ_s. If you do not know the state, assume rest and check. For tall bodies compare slip with tip.</p>
'''
finish('friction', html)
