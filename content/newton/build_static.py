# builds static.html: long chapter notes for Newton, static equilibrium of rigid bodies. Run from this folder.
from nb import *
D = math.radians
def tri(x, y): return polygon([(x, y), (x - 12, y + 20), (x + 12, y + 20)], 'body')
def wall(x, y1, y2):
    return line(x, y1, x, y2, 'ax') + ''.join(line(x, y, x - 8, y + 7, 'gr') for y in range(int(y1), int(y2), 10))

b = t(20, 26, 'A couple: the forces cancel, the torques do not', 'ti')
for i, (n, s) in enumerate((('ΣF = 0 and Στ = 0: at rest', 0), ('ΣF = 0 but Στ ≠ 0: it spins', 1))):
    ox = 60 + i * 350
    b += rect(ox, 96, 200, 16, 'body', 3) + circle(ox + 100, 104, 4, 'dt')
    if s == 0: b += carrow(ox + 100, 96, ox + 100, 50, SKY) + carrow(ox + 100, 112, ox + 100, 158, PINK) + ct(ox + 108, 60, 'F', SKY, 'start', 13, True) + ct(ox + 108, 156, 'F', PINK, 'start', 13, True)
    else: b += carrow(ox + 180, 96, ox + 180, 50, SKY) + carrow(ox + 20, 112, ox + 20, 158, PINK) + ct(ox + 188, 60, 'F', SKY, 'start', 13, True) + ct(ox + 28, 156, 'F', PINK, 'start', 13, True) + spin(ox + 100, 104, 34, 20, 150)
    b += t(ox + 100, 184, n, 'sm', 'middle')
fig1 = fig(1, svg(700, 198, 'Two bars, one with equal and opposite forces along the same line, one with the same forces at opposite ends', b), 'A particle only needs ΣF = 0. A rigid body also needs Στ = 0, because the same forces can turn it.')

b = t(20, 26, 'Plank on two supports', 'ti')
x0 = 60; k = 100
b += rect(x0, 100, 400, 12, 'body', 2) + tri(x0 + 8, 112) + tri(x0 + 392, 112) + ground(x0 - 20, x0 + 430, 132)
b += carrow(x0 + 8, 100, x0 + 8, 50, SKY) + ct(x0 + 16, 56, 'N_L', SKY, 'start', 13, True) + carrow(x0 + 392, 100, x0 + 392, 64, SKY) + ct(x0 + 400, 68, 'N_R', SKY, 'start', 13, True)
b += carrow(x0 + 200, 106, x0 + 200, 172, PINK) + ct(x0 + 208, 172, '196 N at 2.0 m', PINK) + carrow(x0 + 100, 44, x0 + 100, 98, AMB) + ct(x0 + 108, 56, '588 N at 1.0 m', AMB)
b += notes(520, 84, ['*about the left end:', '*N_R(4.0) = 588(1.0)', '*      + 196(2.0)', '*N_R = 245 N', '*N_L = 784 − 245', '*      = 539 N'])
fig2 = fig(2, svg(700, 216, 'A four metre plank on supports at its ends with a person one metre from the left and its own weight in the middle', b), 'Taking torques about the left support removes N_L from the equation, so N_R comes out at once. The nearer support carries more of the person.')

b = t(20, 26, 'Hinged beam and cable', 'ti')
hx, hy, L = 70, 200, 220; a = 35
b += wall(hx, 40, 230) + rect(hx, hy - 6, L, 12, 'body', 2) + circle(hx, hy, 5, 'dt2')
ty = hy - (L - 10) * math.tan(D(a)); b += rope((hx, ty), (hx + L - 10, hy - 6))
b += carrow(hx + L - 10, hy - 6, hx + L - 10 - 70 * math.cos(D(a)), hy - 6 - 70 * math.sin(D(a)), SKY, 2.8) + ct(hx + L - 60, hy - 58, 'T', SKY, 'start', 13, True) + arcp(hx + L - 10, hy - 4, 40, 180 - a, 180) + t(hx + L - 66, hy - 12, 'θ', 'ti', 'end')
b += carrow(hx + L / 2, hy + 6, hx + L / 2, hy + 48, PINK) + ct(hx + L / 2 + 8, hy + 46, 'w = 200 N', PINK) + carrow(hx + L - 10, hy + 6, hx + L - 10, hy + 60, PINK) + ct(hx + L, hy + 56, 'W = 300 N', PINK)
b += carrow(hx, hy, hx + 58, hy, AMB) + ct(hx + 40, hy + 22, 'H_x', AMB) + carrow(hx, hy, hx, hy - 44, AMB) + ct(hx + 8, hy - 34, 'H_y', AMB)
T = (200 / 2 + 300) / math.sin(D(35)); Hx = T * math.cos(D(35)); Hy = 500 - T * math.sin(D(35))
b += notes(470, 70, ['*about the hinge:', '*T sin 35° L = 200(L/2) + 300L', '*T = %.0f N' % T, '*H_x = T cos 35° = %.0f N' % Hx, '*H_y = 500 − T sin 35°', '*      = %.0f N' % Hy])
fig3 = fig(3, svg(700, 262, 'A horizontal beam hinged to a wall, held by a cable at 35 degrees, with its own weight at the middle and a load at its end', b), 'The hinge can push in any direction, so draw two components and let the equations decide. Torques about the hinge give T first.')

b = t(20, 26, 'Ladder on a smooth wall', 'ti')
gx, gy, Lp = 90, 230, 190; th = 60
top = (gx + Lp * math.cos(D(th)), gy - Lp * math.sin(D(th)))
b += col(top[0] + 2, 40, top[0] + 2, gy, GREY, 1.4) + ''.join(line(top[0] + 2, y, top[0] + 10, y + 7, 'gr') for y in range(40, 228, 10)) + ground(40, 260, gy) + col(gx, gy, top[0], top[1], '#64748b', 7)
m = ((gx + top[0]) / 2, (gy + top[1]) / 2)
b += carrow(gx, gy, gx, gy - 74, SKY) + ct(gx - 8, gy - 62, 'N', SKY, 'end', 13, True) + carrow(gx, gy, gx + 50, gy, AMB, 2.8) + ct(gx + 40, gy + 22, 'f', AMB, 'start', 13, True) + carrow(top[0], top[1], top[0] - 50, top[1], TEAL) + ct(top[0] - 54, top[1] - 6, 'P', TEAL, 'end', 13, True) + carrow(m[0], m[1], m[0], m[1] + 60, PINK) + ct(m[0] + 8, m[1] + 56, 'W', PINK, 'start', 13, True)
b += arcp(gx, gy, 28, 0, th) + t(gx + 32, gy - 10, 'θ', 'ti')
b += notes(320, 80, ['*ΣF_y: N = W', '*ΣF_x: f = P', '*about the foot: P L sin θ = W (L/2) cos θ', '*f = W/(2 tan θ) ≤ μ_s N', '*μ_s ≥ 1/(2 tan θ)', 'steeper ladder, less friction needed'])
fig4 = fig(4, svg(700, 252, 'A ladder at 60 degrees on rough ground against a smooth wall, with normal force and friction at the foot, a horizontal push from the wall and its weight at the middle', b), 'The wall pushes the top away, so friction must hold the foot in. The length of the ladder cancels.')

N1 = 40 * 9.8
html = f'''<h4>What this chapter is for</h4>
<p>Bridges, shelves, ladders and your own forearm all have to stay still under load. For a point particle that means ΣF = 0. A rigid body can also turn, so a second condition is needed: Στ = 0. With these two conditions and a good free-body diagram you can find the force in any support.</p>

<h4>1. The two conditions</h4>
{eq('ΣF_x = 0', 'ΣF_y = 0', 'Στ = 0')}
{fig1}
<p>In a plane there are three equations, so you can solve for <b>three unknowns</b> per body. If ΣF = 0, the torque sum has the same value about <b>every</b> point, so the axis for torques is yours to choose, even a point that is not on the body.</p>

<h4>2. Where forces act</h4>
{ul('<b>Weight</b> acts at the center of gravity: the middle, for a uniform beam.', '<b>Rope or cable:</b> a pull along the rope.', '<b>Smooth surface:</b> a push perpendicular to the surface.', '<b>Rough surface:</b> a normal force and a friction force along the surface, f ≤ μ_s N.', '<b>Hinge or pin:</b> any direction, so two unknown components.')}

<h4>3. Method</h4>
<ol><li>Pick one body and draw all the forces on it where they act.</li><li>Choose axes.</li><li>Choose the torque point where the <b>most unknowns</b> meet. They drop out.</li><li>Write Στ = 0 and solve for one unknown.</li><li>Use ΣF_x and ΣF_y for the rest.</li><li>Check with torques about a different point.</li></ol>
<p>A negative answer means that the force points opposite to your arrow. You do not need to redraw.</p>

<h4>4. Three classic setups</h4>
{fig2}
{fig3}
{fig4}

<h4>5. Tipping</h4>
<p>As you push a tall box near its top, the normal force shifts toward the far edge. When it reaches that edge, the box is about to tip. Taking torques about the edge, a push P at height h tips a box of width b when Ph = W(b/2). It slides first if μ_s W is smaller than that P. In the same way, an object standing on a slope tips when the vertical line from its center of gravity passes outside its base.</p>

<h4>6. Worked examples</h4>
''' + ex(1, 'Seesaw', 'A 25 kg child sits 1.8 m from the pivot of a balanced plank. Where must a 40 kg child sit?', 'Torques about the pivot, with the plank’s weight acting there: 25g(1.8) = 40g x, x = <b>1.13 m</b> on the other side. g cancels.') \
 + ex(2, 'Plank on supports', 'A 4.0 m, 20 kg plank rests on end supports. A 60 kg person stands 1.0 m from the left end.', 'About the left: N_R(4.0) = 588(1.0) + 196(2.0) = 980, N_R = <b>245 N</b>. N_L = 784 − 245 = <b>539 N</b>. Check about the right end: 539(4.0) = 588(3.0) + 196(2.0) = 2156 ✓.') \
 + ex(3, 'How far can you walk?', 'A 5.0 m, 30 kg uniform plank lies on a deck with 1.5 m hanging over the edge. How far past the edge can a 60 kg person walk?', 'At the limit the plank pivots on the edge. Its center is 2.5 − 1.5 = 1.0 m inside. 30(1.0) = 60x, x = <b>0.50 m</b>.') \
 + ex(4, 'Beam and cable', 'A 200 N uniform beam is hinged at a wall and held level by a cable from its end at 35° to the beam. A 300 N load hangs from the end.', f'About the hinge: T sin 35° (L) = 200(L/2) + 300L, T = 400/sin 35° = <b>{T:.0f} N</b>. H_x = <b>{Hx:.0f} N</b> and H_y = 500 − 400 = <b>{Hy:.0f} N</b>, upward. The hinge force is not along the beam.') \
 + ex(5, 'Forearm', 'The biceps pulls up 4.0 cm from the elbow. The forearm (1.5 kg) has its center of mass 15 cm from the elbow, and the hand holds 5.0 kg at 35 cm.', f'About the elbow: B(4.0) = 1.5(9.8)(15) + 5.0(9.8)(35) = {14.7 * 15 + 49 * 35:.0f} N·cm, so B = <b>{(14.7 * 15 + 49 * 35) / 4:.0f} N</b>, about ten times the weight held. The elbow joint pushes <b>down</b> with {(14.7 * 15 + 49 * 35) / 4 - 63.7:.0f} N.') \
 + ex(6, 'Ladder', 'A 5.0 m, 15 kg ladder leans at 60° on a smooth wall. Find the friction and the smallest μ_s.', f'f = W/(2 tan θ) = 147/(2 tan 60°) = <b>{147 / (2 * math.tan(D(60))):.1f} N</b>. μ_s ≥ 1/(2 tan 60°) = <b>{1 / (2 * math.tan(D(60))):.3f}</b>.') \
 + ex(7, 'Climbing the ladder', 'A 70 kg person stands 4.0 m up the ladder of Example 6.', f'About the foot: P(5.0 sin 60°) = 147(2.5 cos 60°) + 686(4.0 cos 60°) = {147 * 1.25 + 686 * 2:.0f} N·m, P = f = {(147 * 1.25 + 686 * 2) / (5 * math.sin(D(60))):.0f} N. N = 833 N, so μ_s ≥ <b>{(147 * 1.25 + 686 * 2) / (5 * math.sin(D(60))) / 833:.2f}</b>. The danger grows as you climb.') \
 + ex(8, 'Slide or tip?', 'A 400 N box, 0.60 m wide and 1.2 m tall, is pushed horizontally at its top edge. μ_s = 0.40.', 'Tip: P = 400(0.30)/1.2 = 100 N. Slide: P = 0.40(400) = 160 N. The smaller wins: it <b>tips at 100 N</b>. Pushed below h = 0.30/0.40 = 0.75 m it would slide instead.') + f'''
<h4>7. Common mistakes</h4>
{ul('Leaving out the beam’s own weight.', 'Keeping a force in the torque equation after choosing a pivot on its line.', 'Using r instead of the lever arm for a slanted cable: it is T sin θ × L.', 'Assuming a hinge pushes along the beam.', 'Writing f = μ_s N when nothing says that the body is about to slip.', 'Using more than one torque equation plus both force equations and expecting new information. There are only three independent equations.')}
<h4>8. Check yourself</h4>
{ul('Can a moving body be in equilibrium? (Yes, with constant v and ω, but it is not static.)', 'Why is it hard to stand with your heels and back against a wall and touch your toes? (Your center of gravity moves beyond your feet.)', 'A cable holds a beam at 20° instead of 40°. Is the tension larger or smaller? (Larger; sin θ is smaller.)', 'A picture hangs from two vertical wires of equal length at its corners. Its center of gravity is off to the left. Which wire carries more? (The left one.)')}
<h4>Summary</h4>
<p>Static equilibrium means ΣF = 0 and Στ = 0 about any point. Draw every force at its point of action, take torques where the unknowns meet, then use the force equations. Weight acts at the center of gravity, hinges have two components, and static friction is only as large as needed. For a ladder on a smooth wall μ_s ≥ 1/(2 tan θ).</p>
'''
finish('static', html)
