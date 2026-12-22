# builds trusses.html: long chapter notes for Varignon, Ch 4 (Art. 4/2: plane trusses). Run from this folder.
import math
from st_helpers import *

D = math.radians


def tr(J, M, k, ox, oy, colors=None, w=5):
    s = ''
    for i, (a, c) in enumerate(M):
        p, q = J[a], J[c]
        s += bar(ox + k * p[0], oy - k * p[1], ox + k * q[0], oy - k * q[1], w, (colors or {}).get(i, '#64748b'))
    for p in J.values() if isinstance(J, dict) else J:
        s += circle(ox + k * p[0], oy - k * p[1], 4.5, 'dt2')
    return s


# ---------- Figure 1: triangle rigid, growth ----------
b = t(20, 26, 'The triangle is the building block', 'ti')
sq = [(0, 0), (1, 0), (1, 1), (0, 1)]
b += tr([(0, 0), (1, 0), (1.35, .93), (.35, .93)], [(0, 1), (1, 2), (2, 3), (3, 0)], 74, 40, 160)
b += dpoly([(40, 160), (40, 86), (114, 86), (114, 160)]) + carrow(60, 72, 96, 72, PINK, 2)
b += t(88, 190, 'four bars', 'ti', 'middle') + ct(88, 208, 'collapses', PINK, 'middle')
b += tr([(0, 0), (1.1, 0), (.55, .95)], [(0, 1), (1, 2), (2, 0)], 74, 210, 160) + t(250, 190, 'three bars', 'ti', 'middle') + ct(250, 208, 'rigid', TEAL, 'middle')
J = [(0, 0), (1.1, 0), (.55, .95), (1.65, .95), (2.2, 0), (2.75, .95), (3.3, 0)]
M = [(0, 1), (1, 2), (2, 0), (1, 3), (2, 3), (1, 4), (3, 4), (3, 5), (4, 5), (4, 6), (5, 6)]
c = {i: v for i, v in enumerate(['#cbd5e1'] * 3 + [SKY] * 2 + [TEAL] * 2 + [VIO] * 2 + [AMB] * 2)}
b += tr(J, M, 74, 390, 160, c) + t(512, 190, 'a simple truss', 'ti', 'middle') + t(512, 208, 'each new joint brings two new members (one color)', 'sm', 'middle')
fig1 = fig(1, svg(700, 222, 'A four-bar square leaning over, a rigid triangle, and a truss of five triangles in which each added pair of members has its own color', b),
           'Four pinned bars change shape freely; three cannot. Starting from one triangle and adding two members and one joint at a time gives a simple truss, which is always rigid.')

# ---------- Figure 2: common types ----------
b = t(20, 26, 'Common trusses', 'ti')


def panel(n, diag):
    J = {('b', i): (i, 0) for i in range(n + 1)}
    J.update({('t', i): (i, 1) for i in range(1, n)})
    M = [(('b', i), ('b', i + 1)) for i in range(n)] + [(('t', i), ('t', i + 1)) for i in range(1, n - 1)] + [(('b', i), ('t', i)) for i in range(1, n)] + [(('b', 0), ('t', 1)), (('b', n), ('t', n - 1))]
    return J, M + diag


pr = panel(6, [(('t', 1), ('b', 2)), (('t', 2), ('b', 3)), (('t', 4), ('b', 3)), (('t', 5), ('b', 4))])
ho = panel(6, [(('b', 1), ('t', 2)), (('b', 2), ('t', 3)), (('b', 4), ('t', 3)), (('b', 5), ('t', 4))])
k = 44
for i, (nm, (J_, M_)) in enumerate((('Pratt', pr), ('Howe', ho))):
    ox = 40 + i * 340
    b += tr(J_, M_, k, ox, 110, None, 4) + t(ox + 132, 138, nm, 'ti', 'middle') + t(ox + 132, 155, 'm = %d, j = %d' % (len(M_), len(J_)), 'sm', 'middle')
    assert len(M_) + 3 == 2 * len(J_)
JW = [(i, 0) for i in range(5)] + [(i + .5, .87) for i in range(4)]
MW = [(i, i + 1) for i in range(4)] + [(5 + i, 6 + i) for i in range(3)] + [(i, 5 + i) for i in range(4)] + [(i + 1, 5 + i) for i in range(4)]
b += tr(JW, MW, 62, 50, 250, None, 4) + t(174, 278, 'Warren', 'ti', 'middle') + t(174, 295, 'm = %d, j = %d' % (len(MW), len(JW)), 'sm', 'middle')
JF = [(0, 0), (2, 0), (4, 0), (6, 0), (1.5, .87), (3, 1.73), (4.5, .87)]
MF = [(0, 1), (1, 2), (2, 3), (0, 4), (4, 5), (5, 6), (6, 3), (1, 4), (1, 5), (2, 5), (2, 6)]
b += tr(JF, MF, k, 380, 250, None, 4) + t(512, 278, 'Fink (roof)', 'ti', 'middle') + t(512, 295, 'm = %d, j = %d' % (len(MF), len(JF)), 'sm', 'middle')
fig2 = fig(2, svg(700, 308, 'Four truss outlines: Pratt with diagonals sloping down toward the center, Howe with diagonals sloping up toward the center, Warren made of equal triangles, and a Fink roof truss', b),
           'In a Pratt truss under gravity loads the long diagonals are in tension; in a Howe truss they are in compression, which suited timber. Every one of these satisfies m + 3 = 2j.')

# ---------- Figure 3: tension / compression ----------
b = t(20, 26, 'Reading member forces at the pins', 'ti')
for i, (nm, c, sg) in enumerate((('tension', SKY, 1), ('compression', PINK, -1))):
    y = 84 + i * 92
    x1, x2 = 190, 410
    b += t(20, y + 4, nm, 'ti') + bar(x1, y, x2, y, 9)
    b += carrow(x1 - (6 if sg > 0 else 46), y, x1 - (46 if sg > 0 else 6), y, c) + carrow(x2 + (6 if sg > 0 else 46), y, x2 + (46 if sg > 0 else 6), y, c)
    b += t(300, y + 24, 'member: ' + ('pulled longer' if sg > 0 else 'squeezed shorter'), 'sm', 'middle')
    px = 520
    b += circle(px, y, 9, 'dt2') + (carrow(px + 11, y, px + 58, y, c) if sg > 0 else carrow(px + 58, y, px + 11, y, c))
    b += t(px + 70, y - 2, 'pin at its left end:', 'sm') + t(px + 70, y + 14, 'arrow ' + ('leaves the pin' if sg > 0 else 'points at the pin'), 'sm')
fig3 = fig(3, svg(700, 216, 'A member in tension pulled outward at both ends, whose pin is pulled toward the member; and a member in compression pushed inward, whose pin is pushed away from it', b),
           'The member and the pin feel opposite forces (Newton’s third law). On the free-body diagram of a pin, tension is an arrow leaving the pin along the member, and compression is an arrow pointing at it.')

# ---------- Figure 4: counting is not enough ----------
b = t(20, 26, 'm + 3 = 2j is necessary, not sufficient', 'ti')
J = [(0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (2, 1)]
base = [(0, 1), (1, 2), (3, 4), (4, 5), (0, 3), (1, 4), (2, 5)]
for i, (dg, a1, a2, c) in enumerate((([(0, 4), (1, 5)], 'm = 9: 9 + 3 = 12 = 2j', 'rigid', TEAL), ([(0, 4), (1, 3)], 'm = 9: 9 + 3 = 12 = 2j', 'right panel collapses', PINK), ([(0, 4), (1, 3), (1, 5)], 'm = 10: 10 + 3 > 12', 'one redundant member', AMB))):
    ox = 40 + i * 226
    b += tr(J, base + dg, 82, ox, 150, {7: SKY, 8: SKY, 9: SKY}) + t(ox + 82, 180, a1, 'sm', 'middle') + ct(ox + 82, 198, a2, c, 'middle', 12.5, True)
fig4 = fig(4, svg(700, 212, 'Three two-panel frames: one diagonal in each panel is rigid; two diagonals in the left panel and none in the right collapses although the count is the same; three diagonals has one redundant member', b),
           'The middle frame passes the count but has a double-braced panel on the left and an unbraced one on the right. Always look at the shape as well.')

html = f'''<h4>What this article is for</h4>
<p>Bridges, roofs, cranes and towers cover long distances with very little material by arranging slender bars in triangles. Such a framework is a <b>truss</b>. This article sets out the ideal model that makes trusses easy to analyze, explains why triangles matter, and shows how to tell in advance whether equilibrium alone can find every member force. The next two articles do the finding, by joints and by sections.</p>
<p>By the end you should be able to state the assumptions of the model, build and count a simple truss, test determinacy, find the support reactions, and read tension and compression correctly.</p>

<h4>1. What a truss is</h4>
<p>A truss is a set of members joined at their ends to form a rigid structure. A <b>plane truss</b> lies in a single plane. A bridge usually has two parallel plane trusses, with the deck between them. The load on the deck reaches the trusses through crosswise floor beams that end <b>at the joints</b>.</p>
<p>The simplest rigid shape is a triangle (Figure 1). A quadrilateral of pinned bars folds up; add one diagonal and it becomes two triangles.</p>
{fig1}
<p>A truss built from a triangle by adding two non-collinear members and one joint at a time is a <b>simple truss</b>. Some practical shapes are shown in Figure 2.</p>
{fig2}

<h4>2. The ideal model</h4>
<ol>
<li><b>Members are straight and joined by smooth pins</b> at their ends. Real joints are welded, bolted or riveted to gusset plates, but if the centerlines of the members meet at one point the pin model is very good.</li>
<li><b>Loads and reactions act only at the joints.</b></li>
<li><b>Member weight is negligible.</b> If it matters, put half of each member’s weight at each of its ends.</li>
</ol>
<p>With these assumptions each member is loaded only at its two ends. It is a <b>two-force member</b>, so its force lies along its own axis and is the same at every cross-section. A member can only be stretched (<b>tension</b>, T) or squeezed (<b>compression</b>, C). It does not bend. That is why trusses are so light.</p>
{fig3}
<p>Compression members have to be thicker, because a slender bar that is squeezed can <b>buckle</b> sideways. A cable can serve as a tension member but never as a compression member.</p>

<h4>3. Can statics solve it?</h4>
<p>Count unknowns and equations. A truss with m members and 3 support reactions has m + 3 unknowns. Each of the j joints is a pin in equilibrium under concurrent forces, which gives 2 equations, or 2j in all.</p>
<table><tr><th>Count</th><th>Meaning</th></tr>
<tr><td>m + 3 = 2j</td><td>statically determinate, if properly arranged</td></tr>
<tr><td>m + 3 &gt; 2j</td><td>redundant members: statically indeterminate internally</td></tr>
<tr><td>m + 3 &lt; 2j</td><td>too few members: a mechanism that collapses</td></tr></table>
<p>For a simple truss it always works: the first triangle has m = 3, j = 3, and each step adds 2 to both sides, so <b>m = 2j − 3</b>.</p>
<p>The count is necessary but <b>not sufficient</b> (Figure 4). Members can be wasted in one part and missing in another, and the supports themselves must be adequate: three reactions that are parallel or concurrent will not hold any truss.</p>
{fig4}
<p>Do not confuse <b>internal</b> redundancy (extra members) with <b>external</b> redundancy (extra supports). Pinning both ends of a truss gives 4 reactions, one more than ΣFₓ, ΣF_y and ΣM can find. In practice one end rests on a roller or rocker, which also lets the truss expand on a hot day.</p>

<h4>4. The first step: reactions</h4>
<p>To find support reactions, isolate the <b>whole truss</b> as one rigid body. The member forces are internal and do not appear, so it is exactly a beam problem: moments about the pin give the roller force, then ΣF gives the pin force. Do this before starting on any member. The exception is a cantilever truss, where you can start at the free end.</p>

<h4>5. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · Counting</b>Check the Pratt and Warren trusses of Figure 2.
<p>Pratt: m = {len(pr[1])}, j = {len(pr[0])}: {len(pr[1])} + 3 = {len(pr[1]) + 3} = 2({len(pr[0])}) ✓. Warren: m = {len(MW)}, j = {len(JW)}: {len(MW)} + 3 = {len(MW) + 3} = 2({len(JW)}) ✓. Both are made only of triangles, so both are rigid and <b>determinate</b>.</p></div>
<div class="lb-ex"><b>Example 2 · How many members?</b>A simple truss is to have 12 joints. How many members does it need?
<p>m = 2(12) − 3 = <b>21</b>. With 20 it would be a mechanism; with 22 it would have one redundant member.</p></div>
<div class="lb-ex"><b>Example 3 · Reactions of a truss</b>A truss has four 3 m panels, a pin at A on the left and a roller at B on the right. Loads of 20 kN and 40 kN act at the first and second interior bottom joints. Find the reactions.
<p>ΣM_A = 0: 12B = 20(3) + 40(6) = 300, <b>B = 25 kN</b>. ΣF_y = 0: A_y = 60 − 25 = <b>35 kN</b>; Aₓ = 0. Check about B: 35(12) − 20(9) − 40(6) = 0 ✓. The height and type of truss do not matter at this stage.</p></div>
<div class="lb-ex"><b>Example 4 · The smallest truss</b>A(0, 0) is a pin, B(8, 0) a roller, C(4, 3), in metres. A 12 kN load acts down at C. Find all three member forces.
<p>By symmetry each support carries 6 kN. At joint A, member AC lies on a 3-4-5 slope. ΣF_y: 6 must be balanced by a downward component, so AC <b>pushes</b> on the pin: (3/5)AC = 6, AC = <b>10 kN C</b>. ΣFₓ: AC pushes left with (4/5)(10) = 8 kN, so AB pulls right: <b>AB = 8 kN T</b>. By symmetry BC = <b>10 kN C</b>. The sloping members push outward and the bottom one ties them together, as in every roof.</p></div>
<div class="lb-ex"><b>Example 5 · Member weight</b>A 5.0 m member has a mass of 12 kg/m. How is its weight included?
<p>W = 5.0(12)(9.81) = 589 N, applied as <b>294 N down at each end joint</b>. This gives the average axial force; the slight bending is ignored.</p></div>
<div class="lb-ex"><b>Example 6 · A load between joints</b>A 30 kN axle stands on the deck 1.0 m from the left end of a 3.0 m panel. What loads reach the truss?
<p>The deck beam carries it to the two joints like a simple beam: left 30(2.0/3.0) = <b>20 kN</b>, right 30(1.0/3.0) = <b>10 kN</b>. The nearer joint takes more.</p></div>
<div class="lb-ex"><b>Example 7 · Find the fault</b>A frame has 6 joints and 9 members, but wobbles. Why?
<p>9 + 3 = 12 = 2(6), so the count is satisfied. The fault is the <b>arrangement</b>, as in the middle frame of Figure 4: one panel has both diagonals and the other none. Moving one diagonal fixes it, with no extra member.</p></div>

<h4>6. Common mistakes</h4>
<ul>
<li>Counting the supports or their links as members as well as reactions.</li>
<li>Taking m + 3 = 2j as proof that a truss is stable.</li>
<li>Drawing member forces that are not along the members.</li>
<li>Mixing up the force on the pin with the force on the member (they are opposite).</li>
<li>Applying a load in the middle of a member. The member then bends and is not part of a truss; treat it as a frame member (Art. 4/6).</li>
<li>Counting a point where two diagonals cross without being joined as a joint.</li>
</ul>

<h4>7. Check yourself</h4>
<ul>
<li>Why does a bicycle frame have triangles? Is it an ideal truss? (Rigidity; no, the fork and seat loads bend its tubes.)</li>
<li>A truss has 13 members and 8 joints. What do you conclude? (13 + 3 = 16 = 2(8): determinate, if well arranged.)</li>
<li>A square frame is braced with two crossed cables. How many work at one time? (One: the other goes slack.)</li>
<li>Why is one end of a bridge placed on rollers? (To let it expand, and to keep the reactions determinate.)</li>
<li>If the load in Example 4 were 24 kN, what would happen to each force? (It would double: the equations are linear.)</li>
</ul>

<h4>Summary</h4>
<p>A truss is a rigid framework of straight members, modeled with frictionless pins, loads at joints and weightless bars. Every member is then a two-force member in pure tension or compression. Triangles give rigidity; a simple truss has m = 2j − 3. Test m + 3 against 2j, look at the arrangement, and find the reactions from the whole truss first. On a pin, tension pulls away and compression pushes in.</p>
'''
finish('trusses', html)
