# builds joints.html: long chapter notes for Varignon, Art. 4/3 (method of joints). Run from this folder.
from nb import *
T_, C_ = SKY, PINK
J = {'A': (0, 0), 'C': (6, 0), 'E': (12, 0), 'B': (3, 4), 'D': (9, 4)}
FM = {'AB': -18.75, 'AC': 11.25, 'BC': 18.75, 'BD': -22.5, 'CD': 11.25, 'CE': 15.75, 'DE': -26.25}
LOAD = {'A': (0, 15), 'E': (0, 21), 'C': (0, -24), 'D': (0, -12), 'B': (0, 0)}
for j, p in J.items():   # every joint must balance
    sx, sy = LOAD[j]
    for m, f in FM.items():
        if j in m:
            q = J[m.replace(j, '')]; L = math.hypot(q[0] - p[0], q[1] - p[1])
            sx += f * (q[0] - p[0]) / L; sy += f * (q[1] - p[1]) / L
    assert abs(sx) < 1e-9 and abs(sy) < 1e-9, j

def truss(ox, oy, k, forces=True):
    s = ''
    P = {n: (ox + k * x, oy - k * y) for n, (x, y) in J.items()}
    for m, f in FM.items():
        a, c = P[m[0]], P[m[1]]
        s += bar(*a, *c, 6, (T_ if f > 0 else C_) if forces else '#64748b')
    for n, p in P.items():
        s += circle(*p, 5, 'dt2') + t(p[0] + (14 if n == 'D' else -14 if n == 'B' else -12 if n == 'A' else 12 if n == 'E' else 0), p[1] - 12 if n in 'BD' else p[1] - 12, n, 'ti', 'middle')
    return s, P

b = t(20, 26, 'The truss and its member forces (kN)', 'ti')
s, P = truss(60, 200, 30); b += s
b += pin(P['A'][0], P['A'][1] + 4) + roller(P['E'][0], P['E'][1] + 4) + carrow(P['C'][0], 206, P['C'][0], 246, AMB) + ct(P['C'][0] + 8, 244, '24', AMB, 'start', 13, True) + carrow(P['D'][0], 34, P['D'][0], 72, AMB) + ct(P['D'][0] + 8, 46, '12', AMB, 'start', 13, True)
for m, dx, dy, a in (('AB', -8, -4, 'end'), ('AC', 0, 18, 'middle'), ('BC', -8, 10, 'end'), ('BD', 0, -8, 'middle'), ('CD', 8, 10, 'start'), ('CE', 0, 18, 'middle'), ('DE', 8, -4, 'start')):
    x, y = (P[m[0]][0] + P[m[1]][0]) / 2, (P[m[0]][1] + P[m[1]][1]) / 2; f = FM[m]
    b += ct(x + dx, y + dy, '%.2f %s' % (abs(f), 'T' if f > 0 else 'C'), T_ if f > 0 else C_, a, 11, True)
b += t(36, 252, '15 kN up', 'sm', 'middle').replace('x="36.0"', 'x="60.0"') + t(P['E'][0], 252, '21 kN up', 'sm', 'middle')
b += notes(480, 80, ['*panels 6 m, height 4 m', 'slopes are 3-4-5', '*blue: tension (T)', '*pink: compression (C)', 'order: A, B, C, E;', 'joint D is the check'])
fig1 = fig(1, svg(700, 262, 'A five-joint truss with loads of 24 and 12 kilonewtons, supported at both ends, with every member force written on the member', b), 'The example solved below. The bottom chord and the inner diagonals pull; the top chord and the end posts push.')

b = t(20, 26, 'Two pins, one after the other', 'ti')
def pinfbd(cx, cy, name, arrows, cap):
    s = circle(cx, cy, 7, 'dt2') + t(cx, 210, cap, 'sm', 'middle')
    for dx, dy, lab, c, toward in arrows:
        L = math.hypot(dx, dy); u = (dx / L, dy / L); r0, r1 = 12, L
        a, e = (cx + u[0] * r0, cy + u[1] * r0), (cx + u[0] * r1, cy + u[1] * r1)
        s += (carrow(*e, *a, c, 2.6) if toward else carrow(*a, *e, c, 2.6)) + ct(e[0] + 10 * u[0], e[1] + 12 * u[1] + 4, lab, c, 'start' if u[0] > .1 else 'end' if u[0] < -.1 else 'middle', 12, True)
    return s + t(cx, 60, 'joint ' + name, 'ti', 'middle')
b += pinfbd(130, 140, 'A', [(48, -64, 'AB 18.75', C_, True), (74, 0, 'AC 11.25', T_, False), (0, 40, '15', AMB, True)], 'ΣF_y gives AB, then ΣF_x gives AC')
b += pinfbd(410, 100, 'B', [(-42, 56, 'AB 18.75', C_, True), (42, 56, 'BC 18.75', T_, False), (80, 0, 'BD 22.5', C_, True)], 'AB is known now: two unknowns left')
b += notes(560, 80, ['*away from the pin: T', '*toward the pin: C', 'a member does the same', 'at both of its pins'])
fig2 = fig(2, svg(700, 224, 'Free-body diagrams of pin A and pin B with arrows toward the pin for compression and away from it for tension', b), 'Draw each force on the side where the member is. AB pushes on pin A and on pin B with the same 18.75 kN.')

b = t(20, 26, 'Members you can read off without solving (joint not loaded)', 'ti')
def st(cx, cy, dirs, cap, cap2):
    s = ''
    for a, lab, c in dirs:
        r = math.radians(a); e = (cx + 62 * math.cos(r), cy - 62 * math.sin(r))
        s += bar(cx, cy, *e, 6, c) + ct(cx + 78 * math.cos(r), cy - 78 * math.sin(r) + 4, lab, c if c != '#475569' else GREY, 'middle', 12, True)
    return s + circle(cx, cy, 5.5, 'dt2') + t(cx, 196, cap, 'ti', 'middle') + t(cx, 213, cap2, 'sm', 'middle')
b += st(130, 100, [(-50, '0', '#475569'), (-130, '0', '#475569')], 'two members, not in line', 'both are zero')
b += st(350, 110, [(0, 'F₁', T_), (180, 'F₁', T_), (60, '0', '#475569')], 'two in line + a third', 'the third is zero, the pair is equal')
b += st(570, 105, [(20, 'F₁', T_), (200, 'F₁', T_), (110, 'F₂', C_), (290, 'F₂', C_)], 'two lines crossing', 'each pair is equal')
fig3 = fig(3, svg(700, 226, 'Three unloaded joints: a corner of two members, a straight pair with a third member, and two crossing straight pairs', b), 'Each rule is one force equation taken perpendicular to a line of members. A load or a support at the joint cancels the rule.')

html = f'''<h4>What this article is for</h4>
<p>Once the reactions on a truss are known, the next question is how hard each member is pulled or pushed. That decides how thick it must be. The method of joints answers it for <b>every</b> member by treating each pin as a particle in equilibrium.</p>

<h4>1. The idea</h4>
<p>Truss members are two-force members, so each force runs <b>along its member</b>. At a pin all the forces meet in one point, so a moment equation says nothing, and two equations are left:</p>
{eq('ΣF_x = 0', 'ΣF_y = 0')}
<p>You can therefore start only at a joint with <b>at most two unknown</b> member forces, and at least one known force. Solve it, carry the answers to the neighbors, and go on.</p>

<h4>2. Tension and compression</h4>
{fig2}
<p>There are two ways to handle signs. Both work, but do not mix them.</p>
{ul('<b>Assume tension everywhere.</b> Draw all unknowns pointing away from the pin. A positive answer is T, a negative one is C. Carry the sign along to the next joint.', '<b>Draw the real direction.</b> Guess it from the loads. If an answer is negative, the guess was wrong, and you flip the arrow.')}

<h4>3. Procedure</h4>
<ol><li>Find the support reactions from the whole truss. (A truss that sticks out from a wall can be started at its free tip without them.)</li>
<li>Mark the zero-force members by inspection.</li>
<li>Go to a joint with two unknowns. If they are at awkward angles, take one axis <b>perpendicular to one unknown</b>, which then drops out.</li>
<li>Solve, write the value and T or C on the sketch, and move on.</li>
<li>At the last joint everything is known. Its equations must come out as zero, and that is a free check of all the work.</li></ol>

<h4>4. Zero-force members</h4>
{fig3}
<p>A zero-force member is not useless. It carries load when the load moves, and it keeps long compression members from buckling. Apply the rules again after you find one: removing it can reveal another.</p>

<h4>5. A full example</h4>
{fig1}
''' + ex(1, 'The whole truss', 'Bottom panels are 6 m, the height is 4 m, loads are 24 kN at C and 12 kN at D. Find all member forces.',
 '<b>Reactions.</b> ΣM_A: E(12) = 24(6) + 12(9), E = 21 kN. ΣF_y: A = 15 kN.',
 '<b>Joint A.</b> ΣF_y: 15 = AB(4/5), AB = <b>18.75 kN C</b>. ΣF_x: AC = 18.75(3/5) = <b>11.25 kN T</b>.',
 '<b>Joint B.</b> AB pushes up with 15, so BC pulls down with 15: BC = <b>18.75 kN T</b>. ΣF_x: BD = 11.25 + 11.25 = <b>22.5 kN C</b>.',
 '<b>Joint C.</b> ΣF_y: 15 + CD(4/5) = 24, CD = <b>11.25 kN T</b>. ΣF_x: CE = 11.25 + 18.75(3/5) − 11.25(3/5) = <b>15.75 kN T</b>.',
 '<b>Joint E.</b> ΣF_y: DE = 21(5/4) = <b>26.25 kN C</b>. ΣF_x: 26.25(3/5) = 15.75 ✓.',
 '<b>Check at D.</b> x: 22.5 − 6.75 − 15.75 = 0 ✓. y: −12 − 9 + 21 = 0 ✓.') \
 + ex(2, 'A bracket from its tip', 'Two members meet at a free tip that carries 10 kN: one is horizontal to the wall, the other runs down to the wall at 30° below the horizontal.', 'ΣF_y: the lower member pushes up on the pin, F sin 30° = 10, F = <b>20 kN C</b>. ΣF_x: the horizontal member pulls with 20 cos 30° = <b>17.3 kN T</b>. No reactions were needed.') \
 + ex(3, 'Tilted axes', 'At a joint, member 1 is horizontal, member 2 is at 60° above it, and a 9.0 kN load pushes straight down. Find member 2 alone.', 'Take the axis perpendicular to member 1, which is the y-axis: F₂ sin 60° + (−9.0) = 0, so the pin needs 10.4 kN upward from member 2. The member lies above the pin and pulls it: <b>10.4 kN T</b>. One equation, one unknown.') \
 + ex(4, 'Finding zeros', 'In the truss of Figure 1, remove the load at C and put a vertical member from C up to the middle M of the top chord BD. What is its force?', 'Look at M: BM and MD are in line, CM is the third member, and M has no load. So CM = <b>0</b>, whatever loads act on the other joints.') \
 + ex(5, 'Scaling', 'All loads in Example 1 are doubled. The span and height are then both doubled as well. What are the forces?', 'Doubling the loads doubles every force. Changing the size but not the angles changes nothing. AB = <b>37.5 kN C</b>, and so on.') \
 + ex(6, 'A flatter truss', 'Keep the panels of Example 1 but make the height 2 m. What happens to AB and AC?', f'The slope is now 2 in 3, with length √13 = 3.606. AB = 15(3.606/2) = <b>{15 * math.sqrt(13) / 2:.1f} kN C</b>; AC = 15(3/2) = <b>22.5 kN T</b>. Shallow trusses carry much larger forces.') + f'''
<h4>6. Common mistakes</h4>
{ul('Starting at a joint with three unknowns.', 'Turning an arrow around at the second pin. A member in compression points at <b>both</b> pins.', 'Forgetting a load or reaction at a pin, and so using a zero-force rule that does not hold.', 'Rounding early. An error travels through all later joints.', 'Giving a magnitude with no T or C.', 'Swapping sine and cosine for the slope. With a 3-4-5 slope, write the fractions.')}
<h4>7. Check yourself</h4>
{ul('Why are there only two equations at a plane joint? (All forces pass through the pin, so moments vanish.)', 'A joint has one unknown left and a second equation. What do you do with it? (Use it as a check.)', 'How many equations do the joints of a plane truss with j pins give in total? (2j, for m member forces and 3 reactions.)', 'You need a single force in the middle of a 20-panel truss. Is this the best method? (No; use a section.)')}
<h4>Summary</h4>
<p>Each pin is a particle: ΣF_x = 0 and ΣF_y = 0. Begin where at most two forces are unknown. Arrow away from the pin is tension, toward it is compression. Read off zero-force members at unloaded joints. The last joint is a free check.</p>
'''
finish('joints', html)
