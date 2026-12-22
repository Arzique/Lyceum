# builds frames.html: long chapter notes for Varignon, Art. 4/6 (frames and machines). Run from this folder.
from nb import *
b = t(20, 26, 'Take the frame apart: every pin force appears twice', 'ti')
k = 34; ox, oy = 60, 210
p = lambda x, y: (ox + k * x, oy - k * y)
b += wall(ox, 60, 240) + bar(*p(0, 3), *p(5, 3), 9) + bar(*p(0, 0), *p(3, 3), 9, '#64748b') + ''.join(circle(*p(*q), 5, 'dt2') for q in ((0, 0), (0, 3), (3, 3)))
b += carrow(p(5, 3)[0], p(5, 3)[1] + 6, p(5, 3)[0], p(5, 3)[1] + 50, PINK) + ct(p(5, 3)[0] - 8, p(5, 3)[1] + 48, '4 kN', PINK, 'end', 12, True) + t(p(0, 3)[0] + 6, p(0, 3)[1] - 12, 'B', 'ti') + t(p(3, 3)[0], p(3, 3)[1] - 12, 'C', 'ti', 'middle') + t(p(5, 3)[0], p(5, 3)[1] - 12, 'D', 'ti', 'middle') + t(p(0, 0)[0] + 12, p(0, 0)[1] + 12, 'A', 'ti')
b += t(ox + 85, 252, 'whole frame', 'sm', 'middle')
ox2 = 300; q = lambda x, y: (ox2 + k * x, 100 - k * (y - 3))
b += bar(*q(0, 3), *q(5, 3), 9) + circle(*q(0, 3), 5, 'dt2') + circle(*q(3, 3), 5, 'dt2')
b += carrow(q(5, 3)[0], 106, q(5, 3)[0], 150, PINK) + ct(q(5, 3)[0] + 8, 148, '4', PINK, 'start', 12, True) + carrow(q(3, 3)[0] - 46, 146, q(3, 3)[0] - 5, 105, AMB, 2.6) + ct(q(3, 3)[0] - 50, 158, '9.43', AMB, 'end', 12, True) + carrow(q(0, 3)[0] - 6, 100, q(0, 3)[0] - 50, 100, SKY) + ct(q(0, 3)[0] - 48, 92, '6.67', SKY, 'start', 12, True) + carrow(q(0, 3)[0], 106, q(0, 3)[0], 140, SKY) + ct(q(0, 3)[0] + 6, 140, '2.67', SKY, 'start', 12, True)
b += t(q(2.5, 3)[0], 74, 'beam (multiforce)', 'ti', 'middle')
b += bar(330, 240, 410, 180, 9, '#64748b').replace('y2="180.0"', 'y2="176.0"') + carrow(412 + 34, 146, 414, 174, AMB, 2.6) + carrow(296, 268, 326, 243, AMB, 2.6) + t(420, 236, 'strut: two-force,', 'sm') + t(420, 252, 'pushed along its line', 'sm')
b += notes(530, 90, ['*about B:', '*F sin 45° (3) = 4(5)', '*F = 9.43 kN C', '*B_x = 6.67 kN ←', '*B_y = 2.67 kN ↓'])
fig1 = fig(1, svg(700, 278, 'A beam hinged to a wall at B, propped by a strut from A to C and loaded at its end D; beside it the beam and strut drawn apart with their forces', b), 'The strut pushes the beam up and to the right; the beam pushes back on the strut with exactly the opposite force. B even pulls the beam down.')

b = t(20, 26, 'Pliers: one lever feeding another', 'ti')
b += '<path d="M40,96 L250,133 L330,148" style="fill:none;stroke:#64748b;stroke-width:10;stroke-linecap:round;stroke-linejoin:round"/>' + '<path d="M40,172 L250,135 L330,120" style="fill:none;stroke:#94a3b8;stroke-width:10;stroke-linecap:round;stroke-linejoin:round"/>' + circle(250, 134, 6, 'dt2') + rect(318, 127, 16, 14, 'body', 7)
b += carrow(50, 52, 50, 88, AMB) + ct(58, 64, 'P = 80 N', AMB, 'start', 12, True) + carrow(50, 216, 50, 182, AMB) + dim(50, 236, 250, 236, 'a = 100 mm', GREY, 0, 'middle', 0, -6) + dim(250, 236, 326, 236, 'b = 25', GREY, 0, 'middle', 0, -6)
b += bar(430, 110, 590, 110, 9) + circle(560, 110, 6, 'dt2') + carrow(440, 66, 440, 103, AMB) + ct(448, 74, '80', AMB, 'start', 12, True) + carrow(588, 66, 588, 103, PINK) + ct(596, 76, 'Q = 320', PINK, 'start', 12, True) + carrow(560, 160, 560, 118, SKY) + ct(568, 156, 'pin 400', SKY, 'start', 12, True) + t(510, 186, 'one half as a free body', 'sm', 'middle') + t(440, 214, 'Pa = Qb,  MA = Q/P = a/b = 4', 'ti')
fig2 = fig(2, svg(700, 252, 'A pair of pliers gripping a rod, and one half drawn alone with the hand force, the jaw force and the pin force', b), 'Take one half by itself. (Its shape is drawn straight here; only the distances from the pin matter.)')

b = t(20, 26, 'Three pieces that look alike and are not', 'ti')
for i, (n, c1, c2) in enumerate((('two-force member', 'pins at both ends, no load', '1 unknown, along the pins'), ('multiforce member', 'a load or third pin on it', '2 unknowns at each pin'), ('bent two-force member', 'shape does not matter', 'force along A to B'))):
    ox = 50 + i * 225
    if i < 2: b += bar(ox, 130, ox + 140, 84, 8) + circle(ox, 130, 5, 'dt2') + circle(ox + 140, 84, 5, 'dt2')
    u = (.95, -.312)
    if i == 0: b += carrow(ox + 146, 82, ox + 178, 71.5, SKY) + carrow(ox - 6, 132, ox - 38, 142.5, SKY)
    if i == 1: b += carrow(ox + 70, 60, ox + 70, 100, PINK) + carrow(ox, 172, ox, 138, SKY) + carrow(ox - 38, 130, ox - 7, 130, SKY) + carrow(ox + 140, 126, ox + 140, 92, SKY) + carrow(ox + 178, 84, ox + 147, 84, SKY)
    if i == 2: b += '<path d="M%d,130 L%d,70 L%d,70 L%d,120" style="fill:none;stroke:#475569;stroke-width:8;stroke-linejoin:round"/>' % (ox, ox, ox + 120, ox + 120) + circle(ox, 130, 5, 'dt2') + circle(ox + 120, 120, 5, 'dt2') + dpoly([(ox, 130), (ox + 120, 120)], SKY) + carrow(ox + 126, 119.5, ox + 160, 116.7, SKY) + carrow(ox - 6, 130.5, ox - 38, 133, SKY)
    b += t(ox + 70, 198, n, 'ti', 'middle') + t(ox + 70, 215, c1, 'sm', 'middle') + t(ox + 70, 231, c2, 'sm', 'middle')
fig3 = fig(3, svg(700, 244, 'A straight two-force member pulled along its length, a bar with a load in its middle and two components at each pin, and a bent bar with its force along the line joining its pins', b), 'Look for two-force members first. Each one you find removes an unknown.')

html = f'''<h4>What this article is for</h4>
<p>A truss needs loads only at its joints. A folding chair, a crane, an engine hoist or a pair of scissors does not play by that rule: at least one member carries loads along its length, or has three pins. The force at a pin then has an unknown direction, and a joint-by-joint attack fails. The method is to <b>take the structure apart</b> and apply rigid-body equilibrium to each piece.</p>
{ul('A <b>frame</b> is built to stand still and carry loads.', 'A <b>machine</b> has moving parts and changes an input force into an output force.')}
<h4>1. Know your members</h4>
{fig3}
<h4>2. Newton’s third law at the pins</h4>
{fig1}
<p>If the pin at C pushes member 1 with C_x to the right and C_y up, then on member 2 the same C_x acts to the left and C_y down. Choose the direction once, on one member. On the other, draw the <b>opposite</b>, with the <b>same letters</b>. If an answer comes out negative, it is negative on both.</p>
<p>If a load is applied right at a pin, give it to one of the members (or treat the pin as its own body), but not to both.</p>
<h4>3. Strategy</h4>
<ol><li>Mark the two-force members.</li>
<li>Draw the whole structure. If it would stay <b>rigid</b> after being lifted off its supports, the three equations give all external reactions, if there are only three. If it would <b>collapse</b>, you still get useful equations, but not all the reactions.</li>
<li>Take it apart, and draw each member with its loads and pin forces.</li>
<li>Count: three equations per member. Begin with a member that has known loads and at most three unknowns.</li>
<li>Take moments about a pin to remove two unknowns.</li>
<li>Check on a member that you have not used.</li></ol>
<h4>4. Machines</h4>
{fig2}
{eq('mechanical advantage MA = output force / input force')}
<p>Compound tools such as bolt cutters and toggle clamps connect two levers, so their advantages multiply. A <b>hydraulic cylinder</b> is a two-force member with F = pA. A toggle, two links almost in a line, gives a very large force just before it is straight.</p>
<h4>5. Worked examples</h4>
''' + ex(1, 'Beam and strut', 'In Figure 1, B is 3 m above A, C is 3 m from the wall and the 4 kN load is 5 m from it.', 'The strut AC is a two-force member at 45°. Beam, moments about B: F sin 45° (3) = 4(5), F = <b>9.43 kN C</b>.', 'ΣF_x: B_x = 9.43 cos 45° = 6.67 kN, to the left on the beam. ΣF_y: 6.67 − 4 = <b>2.67 kN down</b> at B. Total at B: √(6.67² + 2.67²) = <b>7.18 kN</b>.') \
 + ex(2, 'Stepladder', 'Two legs are joined at the top, 3 m above a smooth floor. Their feet are 2.4 m apart. A cord joins them 1 m above the floor. A 600 N person stands at the top. Find the cord tension.', 'By symmetry each foot carries 300 N. One leg, moments about the top pin: 300(1.2) = T(2), T = <b>180 N</b>. The legs push each other at the top with 180 N, horizontally.') \
 + ex(3, 'Pliers', 'Grip 80 N at 100 mm, jaw 25 mm from the pin.', 'Q = 80(100/25) = <b>320 N</b>. Pin: 80 + 320 = <b>400 N</b>. The pin carries more than either.') \
 + ex(4, 'Compound cutter', 'The output of a first lever with a/b = 8 is the input to a second with a/b = 5. The hands give 90 N.', '90(8)(5) = <b>3600 N</b>. The jaws move 1/40 of the distance of the handles.') \
 + ex(5, 'Hydraulic lift', 'A 1.5 m boom is hinged at its lower end and held at 40° by a cylinder that pushes on it 0.5 m from the hinge, at right angles to the boom. The load is 2.0 kN at the tip. The bore is 40 mm.', f'About the hinge: F(0.5) = 2.0(1.5 cos 40°), F = <b>{6 * math.cos(math.radians(40)):.2f} kN</b>. p = F/A = {6 * math.cos(math.radians(40)):.2f} × 10³/(π(0.020)²) = <b>{6000 * math.cos(math.radians(40)) / (math.pi * .0004) / 1e6:.1f} MPa</b>.') \
 + ex(6, 'Toggle', 'Two equal links, each 10° from straight, are pushed at the middle joint with P = 100 N. Find the force along each link.', f'At the middle pin: 2F sin 10° = 100, F = <b>{50 / math.sin(math.radians(10)):.0f} N</b>. At 2° it would be {50 / math.sin(math.radians(2)):.0f} N.') \
 + ex(7, 'Three-hinged arch', 'Two rigid halves meet at a top pin C and stand on pins A and B at the same level, 8 m apart. C is 4 m up, in the middle. A 12 kN load acts down on the left half, 2 m from A.', 'Whole, about A: B_y(8) = 12(2), B_y = 3 kN, A_y = 9 kN. The right half has no load, so it is a two-force member along BC (45°): B_x = <b>3 kN</b> inward. So A_x = 3 kN inward, and C passes (3, 3) kN between the halves.') + f'''
<h4>6. Common mistakes</h4>
{ul('Drawing a pin force in the same direction on both members.', 'Assuming the force at a pin runs along a multiforce member.', 'Putting internal pin forces on the diagram of the whole structure.', 'Counting a load at a pin twice.', 'Treating a member with a load in its middle as a two-force member.', 'Giving a new letter to the same force on the other member, which adds an unknown.')}
<h4>7. Check yourself</h4>
{ul('How many unknowns does a pin between two multiforce members bring? (Two.)', 'When is a member two-force? (Forces at only two points and no couple.)', 'A frame has three members. How many independent equations do you have at most? (Nine.)', 'Why does a nutcracker work with the nut close to the hinge? (Small b, large a/b.)')}
<h4>Summary</h4>
<p>Frames and machines have multiforce members, so take them apart. Find two-force members first. Use the whole for external reactions when it is rigid. Draw pin forces equal and opposite on mating members, and take moments about pins. For machines, MA = output/input, and the advantages of levers in a chain multiply.</p>
'''
finish('frames', html)
