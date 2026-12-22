# builds sections.html: long chapter notes for Varignon, Art. 4/4 (method of sections). Run from this folder.
from nb import *
def pratt(ox, oy, k, lo=0, hi=6, hide=(), hl=()):
    P = {('b', i): (ox + 3 * k * i, oy) for i in range(7)}; P.update({('t', i): (ox + 3 * k * i, oy - 4 * k) for i in range(1, 6)})
    M = [(('b', i), ('b', i + 1)) for i in range(6)] + [(('t', i), ('t', i + 1)) for i in range(1, 5)] + [(('b', i), ('t', i)) for i in range(1, 6)]
    M += [(('b', 0), ('t', 1)), (('b', 6), ('t', 5)), (('t', 1), ('b', 2)), (('t', 2), ('b', 3)), (('t', 4), ('b', 3)), (('t', 5), ('b', 4))]
    s = ''
    for a, c in M:
        if lo <= min(a[1], c[1]) and max(a[1], c[1]) <= hi and (a, c) not in hide: s += bar(*P[a], *P[c], 5, AMB if (a, c) in hl else '#64748b')
    for n, p in P.items():
        if lo <= n[1] <= hi: s += circle(*p, 4, 'dt2')
    return s, P
U3, D3, L3 = (('t', 2), ('t', 3)), (('t', 2), ('b', 3)), (('b', 2), ('b', 3))
b = t(20, 26, 'Cut the truss in two, keep one piece', 'ti')
s, P = pratt(50, 150, 19, hl=(U3, D3, L3)); b += s + pin(*P[('b', 0)]) + roller(*P[('b', 6)])
for i in range(1, 6): b += carrow(P[('b', i)][0], 154, P[('b', i)][0], 184, PINK, 2)
xc = P[('b', 2)][0] + 28; b += dpoly([(xc + 8, 54), (xc - 4, 172)], TEAL, 2.2) + ct(xc + 10, 50, 'cut', TEAL, 'middle', 12, True) + t(P[('b', 3)][0], 202, 'five loads of 10 kN', 'sm', 'middle') + t(50, 200, '25 kN', 'sm', 'middle') + t(P[('b', 6)][0], 200, '25 kN', 'sm', 'middle')
b += notes(460, 80, ['*6 panels of 3 m, height 4 m', 'the cut passes through', 'three members (yellow):', 'top chord, diagonal,', 'bottom chord'])
fig1 = fig(1, svg(700, 216, 'A six-panel Pratt truss with equal loads and a cut through the third panel crossing three members', b), 'The cut goes through members, never through a joint, and here meets exactly three unknown forces.')

b = t(20, 26, 'The left piece is a rigid body in equilibrium', 'ti')
s, P = pratt(70, 200, 30, 0, 2); b += s
A, B1, B2, T2 = P[('b', 0)], P[('b', 1)], P[('b', 2)], P[('t', 2)]
b += carrow(A[0], 250, A[0], 210, SKY) + ct(A[0] + 8, 246, '25', SKY, 'start', 13, True)
for q in (B1, B2): b += carrow(q[0], 206, q[0], 244, PINK) + ct(q[0] + 8, 242, '10', PINK, 'start', 13, True)
b += carrow(T2[0] + 6, T2[1], T2[0] + 70, T2[1], AMB, 2.6) + ct(T2[0] + 76, T2[1] + 4, 'F_U', AMB, 'start', 13, True) + carrow(B2[0] + 6, B2[1], B2[0] + 70, B2[1], AMB, 2.6) + ct(B2[0] + 40, B2[1] - 10, 'F_L', AMB, 'start', 13, True) + carrow(T2[0] + 4, T2[1] + 5, T2[0] + 42, T2[1] + 56, AMB, 2.6) + ct(T2[0] + 48, T2[1] + 66, 'F_D', AMB, 'start', 13, True)
X3 = P[('b', 3)]; b += '<circle cx="%.1f" cy="%.1f" r="5" style="fill:none;stroke:%s;stroke-width:2"/>' % (X3[0], X3[1], TEAL) + ct(X3[0] + 10, X3[1] + 5, 'O', TEAL, 'start', 13, True) + dpoly([(T2[0] + 44, T2[1] + 60), X3], TEAL, 1.2)
b += notes(460, 70, ['*about the top joint:', '*4F_L = 25(6) − 10(3)', '*F_L = 30 kN T', '*about O (off the piece):', '*4F_U = −25(9) + 10(6) + 10(3)', '*F_U = −33.75, so C', '*ΣF_y: 25 − 20 = (4/5)F_D', '*F_D = 6.25 kN T'], 21)
fig2 = fig(2, svg(700, 262, 'Left piece of the truss with its reaction, two loads and three unknown forces drawn pulling away at the cut members', b), 'Each moment center lies where two of the unknown lines cross, so each equation has one unknown. O is not even on the piece; that is allowed.')

b = t(20, 26, 'A truss works like a beam', 'ti')
b += '<path d="M40,96 Q150,116 260,96 L260,156 Q150,176 40,156 Z" class="body"/>' + ct(150, 126, 'squeezed (C)', PINK, 'middle', 12, True) + ct(150, 160, 'stretched (T)', SKY, 'middle', 12, True) + carrow(150, 60, 150, 102, AMB) + t(150, 200, 'top chord C, bottom chord T', 'sm', 'middle')
for i, (nm, d, c, l) in enumerate((('Pratt: diagonal falls inward', 1, SKY, 'T'), ('Howe: diagonal rises inward', 0, PINK, 'C'))):
    ox = 330 + i * 190
    b += bar(ox, 160, ox + 100, 160, 5, '#64748b') + bar(ox, 80, ox + 100, 80, 5, '#64748b') + bar(ox, 80, ox, 160, 5, '#64748b') + bar(ox + 100, 80, ox + 100, 160, 5, '#64748b') + (bar(ox, 80, ox + 100, 160, 6, c) if d else bar(ox, 160, ox + 100, 80, 6, c))
    b += ct(ox + 50, 112 if d else 112, l, c, 'middle', 14, True).replace('y="112.0"', 'y="%d.0"' % (108 if d else 108)) + carrow(ox - 14, 160, ox - 14, 110, AMB) + carrow(ox + 114, 80, ox + 114, 130, AMB) + t(ox + 50, 200, nm, 'sm', 'middle')
fig3 = fig(3, svg(700, 214, 'A bent beam with its top squeezed and bottom stretched, and two truss panels left of midspan whose diagonals are in tension or compression', b), 'Use this picture to predict signs. The chords carry the bending. The diagonals carry the shear: here the piece on the left is pushed up and the piece on the right down.')

html = f'''<h4>What this article is for</h4>
<p>To find one member in the middle of a large truss with the method of joints you may have to solve ten pins first. The <b>method of sections</b> goes straight there. Cut the truss in two, and apply rigid-body equilibrium to one piece.</p>

<h4>1. The idea</h4>
<p>If the whole truss is at rest, so is any part of it. A cut turns the internal forces of the cut members into <b>external forces</b> on the piece. Each acts along its member. The piece is a rigid body, so there are <b>three</b> equations now, one more than at a joint, and one of them can be a moment equation.</p>
{fig1}
{fig2}

<h4>2. Choosing the cut and the equation</h4>
{ul('Cut through the member you want, and through <b>at most three</b> members with unknown force.', '<b>Moment rule:</b> to get one force, take moments about the point where the other two lines cross. The point may lie off the piece, or off the truss.', '<b>Parallel rule:</b> if the other two are parallel, as chords often are, use ΣF perpendicular to them.', 'Keep the side with fewer loads. The loads on the discarded side do not enter; you already counted them in the reactions.', 'Assume tension: draw arrows <b>away</b> from the piece. A negative answer means compression.')}
<p>For a slanted member, find its moment by resolving the force into components at any point on its line. Choose the point where one component passes through the moment center.</p>

<h4>3. When more than three are cut</h4>
<p>A cut with four unknowns can still give one of them, if the other three pass through one point (take moments there) or are parallel. Otherwise find one force first with another cut or a joint. A cut does not have to be straight. It may curve around a joint, as long as it separates the truss into two pieces.</p>

<h4>4. Predicting signs</h4>
{fig3}

<h4>5. Worked examples</h4>
''' + ex(1, 'Three members, three equations', 'Find the forces in the cut members of Figure 1 (loads 10 kN, panels 3 m, height 4 m).', 'Reactions: 50/2 = 25 kN each.', 'Bottom chord, moments about the second top joint (6 m from the support): 25(6) − 10(3) = 4F_L, F_L = <b>30 kN T</b>.', 'Top chord, moments about O, 9 m from the support: 25(9) − 10(6) − 10(3) = 135 = 4F_U, F_U = <b>33.75 kN C</b>.', 'Diagonal, ΣF_y: 25 − 10 − 10 = 5 = (4/5)F_D, F_D = <b>6.25 kN T</b>.', 'Check ΣF_x: 30 + 6.25(3/5) − 33.75 = 0 ✓.') \
 + ex(2, 'The vertical', 'Find the vertical member at the second bottom joint of the same truss.', 'At its top joint only the chords (horizontal), the diagonal and the vertical meet, and there is no load. ΣF_y: the diagonal pulls down with 5, so the vertical pushes up with <b>5 kN C</b>. Section first, then one joint.') \
 + ex(3, 'The first diagonal', 'Find the diagonal in the second panel (from the first top joint down to the second bottom joint).', 'Cut the second panel. Loads to the left: one. ΣF_y: 25 − 10 = (4/5)F, F = <b>18.75 kN T</b>. The diagonals grow toward the supports and the chords grow toward the middle.') \
 + ex(4, 'Cantilever', 'A truss sticks out from a wall with parallel chords 2 m apart. A 6 kN load hangs from the tip. Find the top chord force in a panel where the lower joint on the wall side of the cut lies 5 m from the load.', 'Keep the outer piece: no reactions needed. The diagonal and the lower chord meet at that joint, so moments about it give 2F = 6(5), F = <b>15 kN T</b>. In a cantilever the signs are reversed: top T, bottom C.') \
 + ex(5, 'Sloping chord', 'In a roof truss the top chord rises 1 in 2. The other two cut members meet at a point 4 m horizontally from the support and level with it. The reaction there is 12 kN, and there is no other load on the piece. The chord line passes through the support joint. Find the chord force.', f'Resolve the chord force at the support joint: its horizontal part passes through the moment center, and its vertical part is F/√5 with arm 4 m. 12(4) = (F/√5)(4), F = <b>{12 * math.sqrt(5):.1f} kN C</b>.') \
 + ex(6, 'Four cut members', 'A K-truss panel is cut through both chords and both K-diagonals. The chords are parallel, 6 m apart. The two diagonals meet the vertical at its middle. How do you begin?', 'Do not cut the panel straight. Curve the cut around the middle joint, through both chords and the two halves of the vertical. The halves lie on one line with the ends of the chords, so moments about the lower end of the vertical give the top chord at once. After that, the middle joint shows that the diagonals have equal and opposite horizontal parts.') + f'''
<h4>6. Common mistakes</h4>
{ul('Leaving a force from the discarded side in the equations, or leaving out a load on the kept side.', 'Drawing a member force at the cut when the member was not cut.', 'Cutting four unknowns and writing three equations.', 'Taking moments about a joint where all three cut members meet. That gives nothing about them.', 'Using the slant length as the moment arm.', 'Forgetting to find the reactions first when the piece contains a support.')}
<h4>7. Check yourself</h4>
{ul('Can the moment center lie outside the truss? (Yes.)', 'Why are the chords heaviest at midspan? (The bending moment is largest there.)', 'Would the right piece give a different answer? (No; the same forces with opposite arrows.)', 'How does doubling the height change the chord forces? (It halves them.)')}
<h4>Summary</h4>
<p>Cut through at most three unknown members, keep one piece, and write ΣF_x, ΣF_y and ΣM. Take moments where two unknown lines cross, or sum forces perpendicular to two parallel members, to get one unknown per equation. Finish with a joint if needed. Under downward loads a simple truss has its top chord in C and its bottom chord in T.</p>
'''
finish('sections', html)
