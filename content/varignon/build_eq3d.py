# builds eq3d.html: long chapter notes for Varignon, Ch 3B (Art. 3/4: equilibrium in three dimensions). Run from this folder.
import math
from st_helpers import *

D = math.radians


class Iso:
    # x toward the lower left, y to the right, z up
    def __init__(s, ox, oy, k): s.ox, s.oy, s.k = ox, oy, k
    def __call__(s, x, y, z): return (s.ox + s.k * (y - 0.55 * x), s.oy + s.k * (0.42 * x - z))
    def ln(s, a, b, color=GREY, w=2, dash=None): p, q = s(*a), s(*b); return col(p[0], p[1], q[0], q[1], color, w, dash)
    def ar(s, a, b, color, w=2.4): p, q = s(*a), s(*b); return carrow(p[0], p[1], q[0], q[1], color, w)
    def tx(s, a, lab, dx=0, dy=0, cls='ti', anchor='start'): p = s(*a); return t(p[0] + dx, p[1] + dy, lab, cls, anchor)
    def ct(s, a, lab, color, dx=0, dy=0, anchor='start'): p = s(*a); return ct(p[0] + dx, p[1] + dy, lab, color, anchor, 12.5, True)
    def dot(s, a, cls='dt2', r=4): p = s(*a); return circle(p[0], p[1], r, cls)
    def poly(s, pts, op=.18, color='#38bdf8'): return '<polygon points="%s" style="fill:%s;fill-opacity:%.2f;stroke:%s;stroke-width:1.6"/>' % (' '.join('%.1f,%.1f' % s(*p) for p in pts), color, op, color)
    def axes(s, a, b, c):
        return s.ar((0, 0, 0), (a, 0, 0), '#64748b', 1.4) + s.ar((0, 0, 0), (0, b, 0), '#64748b', 1.4) + s.ar((0, 0, 0), (0, 0, c), '#64748b', 1.4) + s.tx((a, 0, 0), 'x', -12, 8, 'sm') + s.tx((0, b, 0), 'y', 6, 4, 'sm') + s.tx((0, 0, c), 'z', -4, -6, 'sm')


# ---------- Figure 1: supports ----------
b = t(20, 26, 'What each support supplies in space', 'ti')
S = [('ball or smooth surface', 1, 0, 'one normal force'), ('rough surface', 3, 0, 'normal + friction (2)'), ('ball and socket', 3, 0, 'three forces'), ('journal bearing', 2, 0, 'two radial forces'), ('thrust bearing', 3, 0, 'radial (2) + axial'), ('fixed / welded', 3, 3, 'three forces, three couples')]
for i, (nm, nf, nc, tx_) in enumerate(S):
    I = Iso(62 + i * 113, 126, 30)
    if i == 0: b += circle(I.ox, I.oy - 11, 11, 'body') + ground(I.ox - 28, I.ox + 28, I.oy, 8)
    if i == 1: b += rect(I.ox - 14, I.oy - 24, 28, 24, 'body', 2) + ground(I.ox - 28, I.ox + 28, I.oy, 8)
    if i == 2: b += circle(I.ox, I.oy, 9, 'body') + path('M%d,%d A15,15 0 0 0 %d,%d' % (I.ox - 15, I.oy + 2, I.ox + 15, I.oy + 2), 'ax')
    if i in (3, 4): b += bar(I.ox - 30, I.oy, I.ox + 30, I.oy, 7) + rect(I.ox - 9, I.oy - 12, 18, 24, 'body', 3) + (rect(I.ox + 12, I.oy - 9, 5, 18, 'body', 1) if i == 4 else '')
    if i == 5: b += wall(I.ox - 16, I.oy - 26, I.oy + 26) + bar(I.ox - 14, I.oy, I.ox + 34, I.oy, 9)
    z0 = 34 if i < 2 else 12
    b += carrow(I.ox, I.oy - z0, I.ox, I.oy - z0 - 30, PINK, 2.2)
    if nf >= 2: b += carrow(I.ox, I.oy, I.ox - 24, I.oy + 19, PINK, 2.2)
    if nf == 3: b += carrow(I.ox + (16 if i == 1 else 0), I.oy - (0 if i != 1 else 12), I.ox + 44, I.oy - (0 if i != 1 else 12), PINK, 2.2)
    if nc: b += ct(I.ox + 4, I.oy - 54, '+ 3 couples', VIO, 'middle', 11, True)
    b += t(I.ox, 174, nm.split(' or ')[0] if i == 0 else nm, 'sm', 'middle') + ct(I.ox, 194, '%d unknown%s' % (nf + nc, '' if nf + nc == 1 else 's'), TEAL, 'middle', 12, True)
fig1 = fig(1, svg(700, 208, 'Six supports: a ball, a rough surface, a ball and socket, a journal bearing, a thrust bearing and a fixed end, with the reaction forces each one supplies', b),
           'The rule from two dimensions still works: a support pushes back in every direction in which it blocks movement, and supplies a couple about every axis about which it blocks turning.')

# ---------- Figure 2: mast ----------
b = t(20, 26, 'A mast held by a ball and socket and two guy wires', 'ti')
I = Iso(330, 196, 25)
b += I.axes(3.4, 6.5, 0.01).replace('z</text>', '</text>')
b += I.ln((0, 0, 0), (0, 0, 6), '#cbd5e1', 6)
b += I.ln((0, 0, 6), (2, -3, 0), SKY, 2) + I.ln((0, 0, 6), (-2, -3, 0), SKY, 2) + I.ar((0, 0, 6), (.7, -1.05, 3.9), SKY) + I.ar((0, 0, 6), (-.7, -1.05, 3.9), SKY)
b += I.dot((2, -3, 0)) + I.dot((-2, -3, 0)) + I.dot((0, 0, 0), 'dt', 5)
b += I.tx((2, -3, 0), 'A', -10, 14, 'ti', 'end') + I.tx((-2, -3, 0), 'B', 8, 8)
b += I.ar((0, 0, 6), (0, 3, 6), AMB, 2.8) + I.ct((0, 3, 6), '1200 N', AMB, 8, 4) + I.tx((0, 0, 6), 'C', -6, -8, 'ti', 'end') + I.tx((0, 0, 0), 'O', 10, 16)
b += t(500, 110, 'Moments about the x axis:', 'sm') + t(500, 130, 'O drops out completely', 'sm') + t(500, 158, 'T = 1400 N each', 'ti') + t(500, 180, 'O = 2400 N up', 'ti')
fig2 = fig(2, svg(700, 240, 'A vertical mast on a ball and socket at O with a horizontal pull at the top to the right and two cables running down to the left to ground points A and B', b),
           'In metres: A(2, −3, 0), B(−2, −3, 0), C(0, 0, 6). The wires lie symmetrically on either side of the pull, so their tensions are equal. The reaction at O has no moment about any axis through O.')

# ---------- Figure 3: hinged panel ----------
b = t(20, 26, 'Moments about a line remove everything that meets it', 'ti')
I = Iso(210, 170, 78)
b += I.poly([(0, 0, 0), (2, 0, 0), (2, 1.5, 0), (0, 1.5, 0)])
b += I.ln((-.35, 0, 0), (2.5, 0, 0), AMB, 2, '6 4') + I.dot((.3, 0, 0), 'dt', 5) + I.dot((1.7, 0, 0), 'dt', 5) + I.tx((.3, 0, 0), 'A', -18, 2) + I.tx((1.7, 0, 0), 'B', -18, 2)
b += I.ln((0, 1.5, 0), (0, 0, 1.4), SKY, 2.2) + I.ar((0, 1.5, 0), (0, .9, .56), SKY) + I.ct((0, .75, .7), 'T', SKY, 10, -4) + I.dot((0, 0, 1.4)) + I.ln((0, 0, 0), (0, 0, 1.6), '#64748b', 1.4)
b += I.ar((1, .75, 0), (1, .75, -.62), PINK) + I.ct((1, .75, -.5), '500 N', PINK, 8, 8)
b += I.tx((0, 1.5, 0), 'C', 8, 4) + I.tx((0, 0, 1.4), 'D', -20, 4)
b += t(440, 100, 'About the hinge line AB:', 'ti') + t(440, 124, 'A and B have no moment,', 'sm') + t(440, 141, 'whatever their components', 'sm') + t(440, 170, 'T_z (1.5) = 500 (0.75)', 'ti') + t(440, 194, 'one equation, one unknown', 'sm')
fig3 = fig(3, svg(700, 280, 'A horizontal rectangular panel hinged along one edge and held level by a cable from the far corner to a point above the hinge line; its weight acts at the center', b),
           'The panel is hinged at A and B along the dashed line and held by cable CD. Five unknown hinge components vanish from one well-chosen moment equation.')

# ---------- Figure 4: shaft in two views ----------
b = t(20, 26, 'Split a shaft problem into flat views', 'ti')
b += t(250, 52, 'side view: forces and bearings', 'sm', 'middle')
x0, k, y = 70, 360, 130
X = lambda m: x0 + k * m
b += bar(X(-.03), y, X(1.03), y, 7)
for m, lab in ((0, 'A'), (.8, 'B')):
    b += rect(X(m) - 8, y - 11, 16, 22, 'body', 3) + carrow(X(m), y + 58, X(m), y + 14, PINK) + ct(X(m) + 8, y + 52, lab, PINK, 'start', 13, True)
b += rect(X(.3) - 5, y - 30, 10, 60, 'body', 2) + carrow(X(.3), y - 74, X(.3), y - 32, AMB) + ct(X(.3) + 8, y - 60, '400 + 100 = 500 N', AMB)
b += carrow(X(1), y - 60, X(1), y - 6, SKY) + ct(X(1) + 8, y - 44, 'P', SKY, 'start', 13, True)
b += dim(X(0), 208, X(.3), 208, '0.30', ly=-4, anchor='middle') + dim(X(.3), 208, X(.8), 208, '0.50', ly=-4, anchor='middle') + dim(X(.8), 208, X(1), 208, '0.20 m', ly=-4, anchor='middle')
cx, cy = 580, 130
b += t(cx, 52, 'end view: turning', 'sm', 'middle') + circle(cx, cy, 34, 'body') + circle(cx, cy, 5, 'dt')
b += carrow(cx - 34, cy, cx - 34, cy + 62, AMB) + ct(cx - 40, cy + 58, '400', AMB, 'end') + carrow(cx + 34, cy, cx + 34, cy + 36, AMB) + ct(cx + 28, cy + 56, '100', AMB)
b += bar(cx, cy, cx + 62, cy, 6) + carrow(cx + 62, cy, cx + 62, cy + 48, SKY) + ct(cx + 70, cy + 40, 'P', SKY, 'start', 13, True)
b += t(cx, 214, '(400 − 100)(0.12) = P (0.20)', 'sm', 'middle')
fig4 = fig(4, svg(700, 228, 'A horizontal shaft seen from the side with bearings at A and B, a pulley loaded by belt tensions and a handle force; and the same shaft seen from the end showing the belt tensions and handle turning in opposite senses', b),
           'The end view gives P from moments about the shaft axis. The side view is then an ordinary beam problem. This is often faster than vectors.')

T7 = 250 * 2.5 / 2
html = f'''<h4>What this article is for</h4>
<p>Masts, shafts, shelves, doors and tripods cannot be flattened onto a page. The principle does not change: the resultant force and the resultant moment are both zero. There are simply more components. This article extends free-body diagrams and equilibrium to three dimensions and, just as important, shows how to avoid most of the six equations.</p>
<p>By the end you should be able to draw 3D reactions correctly, solve problems with vectors or with moments about lines, and judge whether a body in space is properly supported.</p>

<h4>1. Six equations</h4>
<div class="lb-eq">ΣF = 0: &nbsp; ΣFₓ = 0, &nbsp; ΣF_y = 0, &nbsp; ΣF_z = 0 &nbsp;&nbsp;&nbsp;&nbsp; ΣM = 0: &nbsp; ΣMₓ = 0, &nbsp; ΣM_y = 0, &nbsp; ΣM_z = 0</div>
<p>One rigid body gives at most <b>six unknowns</b>. The moment equations may be taken about axes through any point, and an axis need not be parallel to x, y or z.</p>
<p>Special cases have fewer independent equations:</p>
<table><tr><th>Force system</th><th>Independent equations</th><th>Example</th></tr>
<tr><td>all through one point</td><td>3: ΣF = 0</td><td>a lamp on three cables</td></tr>
<tr><td>all meeting one line</td><td>5: no moment about that line</td><td>a pole with all forces meeting its axis</td></tr>
<tr><td>all parallel to z</td><td>3: ΣF_z, ΣMₓ, ΣM_y</td><td>a table on its legs</td></tr>
<tr><td>general</td><td>6</td><td>a shaft with belts and gears</td></tr></table>

<h4>2. Reactions in space</h4>
{fig1}
<ul>
<li>A <b>ball and socket</b> lets the body turn freely, so it supplies three forces and <b>no couple</b>.</li>
<li>A <b>journal (radial) bearing</b> holds a shaft sideways in two directions. A <b>thrust bearing</b> also stops it sliding along its axis. Bearings can also resist tilting, but when a shaft has two aligned bearings those couples are normally taken as zero.</li>
<li>A <b>hinge</b> is like a bearing. In a pair of aligned hinges, assume no couples, and let only one of them carry the axial force if the problem says so.</li>
<li>A <b>fixed</b> end supplies all six.</li>
</ul>

<h4>3. Working with vectors</h4>
<p>Write each force as magnitude times unit vector. A cable from P to Q pulls on the body at P with</p>
<div class="lb-eq">T = T · (r_PQ / |r_PQ|)</div>
<p>Then ΣF = 0, and ΣM_O = Σ <b>r</b> × <b>F</b> = 0, where <b>r</b> goes from O to any point on the line of action. Collect the <b>i</b>, <b>j</b> and <b>k</b> parts into scalar equations. Choose O where the most unknowns meet, typically at a ball and socket.</p>
{fig2}

<h4>4. Moments about a line</h4>
<p>The moment of a force about an axis is zero if the force <b>meets</b> the axis or is <b>parallel</b> to it. So a line through two supports eliminates both of them:</p>
<div class="lb-eq">ΣM_AB = Σ (r × F) · n_AB = 0 &nbsp;&nbsp;&nbsp; (n_AB: unit vector along AB; r from any point of AB)</div>
<p>When the line is one of the axes, you can read the moment directly as force component times perpendicular distance (Figure 3).</p>
{fig3}

<h4>5. Two-dimensional views</h4>
<p>Project the body and all its forces onto a coordinate plane and the projection must also be in equilibrium. A side view, an end view and a top view give the same six equations as the vectors, usually with easier geometry (Figure 4). In each view, forces perpendicular to the page disappear.</p>
{fig4}

<h4>6. Enough supports?</h4>
<p>With exactly six suitably arranged unknowns the body is determinate. More are redundant. But six are not enough if they are badly arranged: if all the reactions <b>meet one line</b>, nothing stops rotation about it; if all are <b>parallel to one plane</b>, nothing stops motion perpendicular to that plane. Test by asking, for each axis, "what stops it sliding this way, and what stops it turning this way?"</p>

<h4>7. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · Three cables (concurrent)</b>A 600 N load hangs at O from cables to P(0, −3, 4), Q(4, 2, 4) and S(−4, 2, 4), in metres. Find the tensions.
<p>Lengths: 5, 6, 6 m. ΣFₓ: (4/6)T_Q − (4/6)T_S = 0, so T_Q = T_S. ΣF_y: −(3/5)T_P + 2(2/6)T_Q = 0, so T_P = (10/9)T_Q. ΣF_z: (4/5)T_P + 2(4/6)T_Q = 600, so (8/9 + 4/3)T_Q = 600. <b>T_Q = T_S = 270 N, T_P = 300 N</b>.</p></div>
<div class="lb-ex"><b>Example 2 · A plate on three wires (parallel)</b>A horizontal 2.4 m × 1.6 m plate weighs 600 N. Vertical wires hold it at A(0, 0), B(2.4, 0) and C(1.2, 1.6). A 300 N box sits at (2.0, 0.4). Find the tensions.
<p>Moments about the x axis (edge AB): 1.6C = 600(0.8) + 300(0.4) = 600, <b>C = 375 N</b>. About the y axis: 2.4B + 1.2(375) = 600(1.2) + 300(2.0) = 1320, <b>B = 362.5 N</b>. ΣF_z: A = 900 − 737.5 = <b>162.5 N</b>. All positive, so no wire goes slack.</p></div>
<div class="lb-ex"><b>Example 3 · The mast</b>Find the wire tensions and the reaction at O in Figure 2.
<p>Each wire is √(2² + 3² + 6²) = 7 m long. At C the wires pull with y components −(3/7)T each. Moments about the x axis through O: the pull and the wires all act at height 6 m, so 6(1200) = 6(2)(3/7)T, <b>T = 1400 N</b>. ΣF_z: O_z = 2(6/7)(1400) = <b>2400 N</b> up. ΣF_y: O_y + 1200 − 2(3/7)(1400) = 0, so O_y = 0. The mast is a two-force member, in pure compression.</p></div>
<div class="lb-ex"><b>Example 4 · The hinged panel</b>The panel in Figure 3 is 1.5 m wide and weighs 500 N at its center. Cable CD joins the free corner C to a point D 2.0 m directly above the hinge line. Find T.
<p>About the hinge line only the vertical part of T and the weight have moments (the horizontal part of T points at the hinge line and meets it). T_z(1.5) = 500(0.75), T_z = 250 N. The cable is √(1.5² + 2.0²) = 2.5 m long, so T_z = (2.0/2.5)T and <b>T = {T7:.1f} N</b>. The dimension along the hinge was never needed.</p></div>
<div class="lb-ex"><b>Example 5 · A shaft in bearings</b>The pulley in Figure 4 has radius 0.12 m and belt tensions 400 N and 100 N, both down. A vertical force P on a 0.20 m handle keeps the shaft from turning. Find P and the bearing forces.
<p>About the shaft axis: (400 − 100)(0.12) = 36 N·m = P(0.20), <b>P = 180 N</b>. Side view, moments about A: 0.80B = 500(0.30) + 180(1.00) = 330, <b>B = 412.5 N</b>. A = 500 + 180 − 412.5 = <b>267.5 N</b>. Both are up.</p></div>
<div class="lb-ex"><b>Example 6 · A door</b>A 30 kg door, 0.90 m wide, hangs on hinges 1.60 m apart. Only the lower hinge carries vertical load. Find the hinge forces.
<p>W = 294.3 N at 0.45 m from the hinge line. Moments about the lower hinge: H(1.60) = 294.3(0.45), H = <b>{294.3 * .45 / 1.6:.1f} N</b>. The top hinge pulls the door toward the frame; the lower hinge pushes it away with the same force and lifts with <b>294.3 N</b>.</p></div>
<div class="lb-ex"><b>Example 7 · A fixed end</b>A bent pipe is welded to a wall at O and its free end is at <b>r</b> = 2<b>i</b> + 1.5<b>j</b> m. The end carries <b>F</b> = 200<b>j</b> − 300<b>k</b> N. Find the reaction.
<p>Force: <b>R</b> = −200<b>j</b> + 300<b>k</b> N. Moment of the load: <b>r</b> × <b>F</b> = <b>i</b>(1.5)(−300) − <b>j</b>(2)(−300) + <b>k</b>(2)(200) = −450<b>i</b> + 600<b>j</b> + 400<b>k</b> N·m. The weld supplies the opposite, <b>M</b> = <b>450i − 600j − 400k N·m</b>.</p></div>

<h4>8. Common mistakes</h4>
<ul>
<li>Giving a ball and socket or a cable a couple.</li>
<li>Reversing <b>r</b> × <b>F</b>. The position vector comes first, and starts at the moment center.</li>
<li>Forgetting that a force parallel to an axis has no moment about it.</li>
<li>Starting with the force equations. One moment about a good axis is almost always the better first step.</li>
<li>Accepting a negative cable tension. It means the cable is slack and the assumed arrangement cannot hold.</li>
</ul>

<h4>9. Check yourself</h4>
<ul>
<li>How many unknowns does a body have if it is held by a ball and socket and three cables? Is it determinate? (Six; yes, if the cables are arranged to stop all three rotations.)</li>
<li>In Example 2, how far toward the corner opposite A could the box go before wire A goes slack? Which equation decides?</li>
<li>Why does a stool with three legs never wobble, while one with four can? (Three parallel unknowns, three equations.)</li>
<li>A pole is held at its base by a ball and socket and by cables that all meet the pole’s axis. What motion is left free? (Rotation about its own axis.)</li>
<li>In Example 4, would moving D along a line parallel to the hinge change T_z? (No.)</li>
</ul>

<h4>Summary</h4>
<p>A body in space satisfies six scalar equations: three forces and three moments. Fewer apply when forces are concurrent (3), parallel (3) or all meet a line (5). Draw reactions by asking which motions are blocked. Take moments about a point or, better, a <b>line</b> that eliminates unknowns, or split the problem into flat views. Finally, check that the supports stop every translation and every rotation.</p>
'''
finish('eq3d', html)
