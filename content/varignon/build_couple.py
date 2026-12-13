# builds couple.html: long chapter notes for Varignon, Ch 2A (Art. 2/5: couples and force-couple systems). Run from this folder.
import math, re
from figs import *

D = math.radians
SKY, AMB, PINK, VIO, TEAL = '#38bdf8', '#f59e0b', '#f472b6', '#a78bfa', '#2dd4bf'

def col(x1, y1, x2, y2, color, w=2.2, dash=None):
    d = ' stroke-dasharray="%s"' % dash if dash else ''
    return '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%.1f"%s/>' % (x1, y1, x2, y2, color, w, d)

def carrow(x1, y1, x2, y2, color, w=2.6, size=8):
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - size * math.cos(a - 0.45), y2 - size * math.sin(a - 0.45))
    p2 = (x2 - size * math.cos(a + 0.45), y2 - size * math.sin(a + 0.45))
    return col(x1, y1, x2, y2, color, w) + '<polygon fill="%s" points="%.1f,%.1f %.1f,%.1f %.1f,%.1f"/>' % (color, x2, y2, p1[0], p1[1], p2[0], p2[1])

def ct(x, y, s, color, anchor='start', size=13, bold=True):
    a = ' text-anchor="%s"' % anchor if anchor != 'start' else ''
    w = ' font-weight="700"' if bold else ''
    return '<text x="%.1f" y="%.1f" style="fill:%s;font-size:%spx"%s%s>%s</text>' % (x, y, color, size, a, w, s)

def arcp(cx, cy, r, a0, a1, cls='ax'):
    p0 = (cx + r * math.cos(D(a0)), cy - r * math.sin(D(a0)))
    p1 = (cx + r * math.cos(D(a1)), cy - r * math.sin(D(a1)))
    large = 1 if abs(a1 - a0) > 180 else 0
    sweep = 0 if a1 > a0 else 1
    return '<path class="%s" d="M%.1f,%.1f A%.1f,%.1f 0 %d %d %.1f,%.1f"/>' % (cls, p0[0], p0[1], r, r, large, sweep, p1[0], p1[1])

def carc(cx, cy, r, a0, a1, color, ccw=True):
    # arc with an arrowhead at a1 (degrees, math convention)
    s = '<path d="M%.1f,%.1f A%.1f,%.1f 0 %d %d %.1f,%.1f" stroke="%s" stroke-width="2.2" fill="none"/>' % (
        cx + r * math.cos(D(a0)), cy - r * math.sin(D(a0)), r, r, 1 if abs(a1 - a0) > 180 else 0, 0 if ccw else 1,
        cx + r * math.cos(D(a1)), cy - r * math.sin(D(a1)), color)
    ex, ey = cx + r * math.cos(D(a1)), cy - r * math.sin(D(a1))
    tang = D(a1 + (90 if ccw else -90))
    tx, ty = math.cos(tang), -math.sin(tang)
    p1 = (ex - 8 * tx + 4 * ty, ey - 8 * ty - 4 * tx)
    p2 = (ex - 8 * tx - 4 * ty, ey - 8 * ty + 4 * tx)
    return s + '<polygon fill="%s" points="%.1f,%.1f %.1f,%.1f %.1f,%.1f"/>' % (color, ex, ey, p1[0], p1[1], p2[0], p2[1])

# ---------- Figure 1: a couple and its moment about any point ----------
b = t(20, 26, 'A couple: equal, opposite, parallel, not collinear', 'ti')
x1, x2, yc = 300, 420, 150
b += carrow(x1, yc + 60, x1, yc - 60, SKY) + ct(x1 - 10, yc - 50, 'F', SKY, 'end')
b += carrow(x2, yc - 60, x2, yc + 60, SKY) + ct(x2 + 10, yc + 56, '−F', SKY, 'start')
b += col(x1, yc - 80, x1, yc + 80, '#64748b', 1, '3 3') + col(x2, yc - 80, x2, yc + 80, '#64748b', 1, '3 3')
b += line(x1, 240, x2, 240, 'ax') + line(x1, 234, x1, 246, 'ax') + line(x2, 234, x2, 246, 'ax') + t((x1 + x2) / 2, 256, 'd', 'ti', 'middle')
O = (130, yc)
b += circle(O[0], O[1], 5) + t(O[0] - 8, O[1] + 18, 'O (any point)', 'sm')
b += line(O[0], yc + 96, x1, yc + 96, 'ax') + t((O[0] + x1) / 2, yc + 90, 'a', 'ti', 'middle')
b += carc((x1 + x2) / 2, yc, 38, 200, 340, PINK, False) + ct((x1 + x2) / 2, yc + 6, 'M = Fd', PINK, 'middle', 12)
b += t(470, 80, 'About O (counterclockwise +):', 'sm')
b += t(470, 100, 'F gives +F a,  −F gives −F (a + d)', 'sm')
b += t(470, 120, 'sum: −F d, whatever a is', 'sm')
b += t(470, 150, 'Net force: zero.', 'ti') + t(470, 170, 'Net moment: Fd, the same', 'ti') + t(470, 188, 'about every point.', 'ti')
fig1 = fig(1, svg(680, 266, 'Two equal and opposite parallel forces a distance d apart, and a point O at distance a from the nearer one', b),
           'A couple. The two forces cancel as a push, so the body is not pushed anywhere, but they turn it. The moment about any point O is F(a) − F(a + d) = −Fd: the distance a drops out, so the couple has the same moment Fd (here clockwise) about every point.')

# ---------- Figure 2: equivalent couples ----------
b = t(20, 26, 'Three equivalent couples: all M = 120 N·m counterclockwise', 'ti')
def pair(cx, cy, F_len, d, ang, lab_f, lab_d):
    u = (math.cos(D(ang)), -math.sin(D(ang)))          # direction of the force arrows on screen
    n = (-u[1], u[0])                                   # perpendicular (screen)
    A = (cx - n[0] * d / 2, cy - n[1] * d / 2)
    Bp = (cx + n[0] * d / 2, cy + n[1] * d / 2)
    s = carrow(A[0] + u[0] * F_len / 2, A[1] + u[1] * F_len / 2, A[0] - u[0] * F_len / 2, A[1] - u[1] * F_len / 2, SKY)
    s += carrow(Bp[0] - u[0] * F_len / 2, Bp[1] - u[1] * F_len / 2, Bp[0] + u[0] * F_len / 2, Bp[1] + u[1] * F_len / 2, SKY)
    s += col(A[0], A[1], Bp[0], Bp[1], '#94a3b8', 1.2, '3 3')
    s += t(cx, cy + 92, lab_f, 'sm', 'middle') + t(cx, cy + 108, lab_d, 'sm', 'middle')
    return s
b += pair(120, 130, 100, 60, -90, '400 N, d = 0.30 m', 'two forces 0.30 m apart')
b += pair(330, 130, 60, 120, -90, '200 N, d = 0.60 m', 'smaller forces, wider apart')
b += pair(540, 130, 100, 60, -30, '400 N, d = 0.30 m', 'same pair turned in its plane')
for cx in (120, 330, 540):
    b += carc(cx, 130, 22, 300, 60, PINK, True)
fig2 = fig(2, svg(680, 262, 'Three couples with the same moment: a 400 N pair 0.30 m apart, a 200 N pair 0.60 m apart, and the first pair rotated', b),
           'Equivalent couples. Only the product Fd and the sense matter. A couple can be shifted anywhere in its plane, turned, or rebuilt with different forces and spacing, and its effect on a rigid body is unchanged. That is why a couple is drawn simply as a curved arrow with its moment.')

# ---------- Figure 3: moving a force to a new point ----------
b = t(20, 26, 'Moving a force F from A to B: add a couple', 'ti')
def panel(x0, title):
    s = t(x0, 52, title, 'sm')
    s += rect(x0, 70, 170, 120, 'body', 8)
    return s
yA, yB = 100, 160
for k, x0 in enumerate((20, 240, 460)):
    b += panel(x0, ('(a) F acts at A', '(b) add F and −F at B', '(c) F at B plus a couple')[k])
    A = (x0 + 40, yA); Bq = (x0 + 40, yB)
    b += circle(A[0], A[1], 4) + t(A[0] - 14, A[1] + 4, 'A', 'ti', 'end') + circle(Bq[0], Bq[1], 4) + t(Bq[0] - 14, Bq[1] + 4, 'B', 'ti', 'end')
    if k in (0, 1):
        b += carrow(A[0], A[1], A[0] + 100, A[1], AMB) + ct(A[0] + 104, A[1] + 4, 'F', AMB, 'start', 12)
    if k == 1:
        b += carrow(Bq[0], Bq[1], Bq[0] + 100, Bq[1], AMB) + ct(Bq[0] + 104, Bq[1] + 4, 'F', AMB, 'start', 12)
        b += carrow(Bq[0] + 2, Bq[1] + 14, Bq[0] - 34, Bq[1] + 14, PINK) + ct(Bq[0] - 20, Bq[1] + 30, '−F', PINK, 'start', 11)
        b += t(x0 + 6, 206, 'F at A and −F at B form', 'sm') + t(x0 + 6, 220, 'a couple of moment F d', 'sm')
    if k == 2:
        b += carrow(Bq[0], Bq[1], Bq[0] + 100, Bq[1], AMB) + ct(Bq[0] + 104, Bq[1] + 4, 'F', AMB, 'start', 12)
        b += carc(Bq[0], Bq[1], 26, 200, 60, PINK, False) + ct(Bq[0] + 30, Bq[1] - 22, 'M = Fd', PINK, 'start', 12)
        b += t(x0 + 6, 206, 'M has the sense of the', 'sm') + t(x0 + 6, 220, 'moment of F (at A) about B', 'sm')
    if k == 0:
        b += line(x0 + 150, yA, x0 + 150, yB, 'ax') + line(x0 + 144, yA, x0 + 156, yA, 'ax') + line(x0 + 144, yB, x0 + 156, yB, 'ax') + t(x0 + 158, (yA + yB) / 2 + 4, 'd', 'ti')
fig3 = fig(3, svg(680, 236, 'Three panels: a force at A; equal and opposite forces added at B; the result, the force at B plus a couple', b),
           'The force-couple transformation. Adding equal and opposite forces at B changes nothing. But F at A and −F at B now form a couple of moment Fd, leaving F acting at B. So a force can be moved to any parallel line if a couple equal to its moment about the new point is added. Here F points to the right on a line above B, so it turns the body clockwise about B, and M is clockwise.')

# ---------- Figure 4: force plus couple back to a single force ----------
b = t(20, 26, 'Reverse: a force and a couple become one force', 'ti')
O = (170, 140)
b += circle(O[0], O[1], 5) + t(O[0] - 10, O[1] - 10, 'O', 'ti', 'end')
b += carrow(O[0], O[1] - 70, O[0], O[1] - 4, AMB) + ct(O[0] - 8, O[1] - 46, '800 N', AMB, 'end', 12)
b += carc(O[0], O[1], 30, 150, -60, PINK, False) + ct(O[0] - 34, O[1] + 46, '240 N·m', PINK, 'end', 12)
b += t(300, 140, '=', 'ti')
O2 = (420, 140)
b += circle(O2[0], O2[1], 5) + t(O2[0] - 10, O2[1] - 10, 'O', 'ti', 'end')
b += col(O2[0] + 120, 50, O2[0] + 120, 220, '#64748b', 1, '3 3')
b += carrow(O2[0] + 120, O2[1] - 70, O2[0] + 120, O2[1] - 4, AMB) + ct(O2[0] + 128, O2[1] - 46, '800 N', AMB, 'start', 12)
b += line(O2[0], 200, O2[0] + 120, 200, 'ax') + line(O2[0], 194, O2[0], 206, 'ax') + line(O2[0] + 120, 194, O2[0] + 120, 206, 'ax') + t(O2[0] + 60, 218, 'd = M/F = 0.30 m', 'sm', 'middle')
b += t(40, 236, 'Place the force on the side where its moment about O has the couple\'s sense (clockwise here: to the right of O).', 'sm')
fig4 = fig(4, svg(680, 252, 'An 800 N downward force at O with a 240 N·m clockwise couple, equivalent to the 800 N force moved 0.30 m to the right', b),
           'Going the other way. A force F at O plus a couple M in the same plane is equivalent to the single force F moved a distance d = M/F, to the side that makes its moment about O equal to M.')

html = '''<h4>What this module is for</h4>
<p>Article 2/4 introduced the moment of a single force: its tendency to turn a body about a point. This module looks at a special pair of forces whose <i>only</i> effect is to turn: the <b>couple</b>. Couples are everywhere in engineering. Your two hands on a steering wheel apply one; so do the two arms of a tap handle, a screwdriver's twist, and the torque a motor delivers to a shaft. The idea that makes couples powerful is the <b>force-couple system</b>: any force can be moved to a new point if a couple is added. That single trick is how every resultant in Article 2/6, every support reaction in Chapter 3 and every internal bending moment in Chapter 5 is found.</p>
<p>By the end you should be able to: say what a couple is and why it cannot be replaced by a single force; compute the moment of a couple and explain why it is the same about every point; recognise equivalent couples and add couples together; replace a force by a force and a couple at another point; and reverse the process, combining a force and a couple into a single force.</p>

<h4>1. What a couple is</h4>
<p>A <b>couple</b> is a pair of forces with equal size, opposite directions and parallel but separate lines of action. Because the forces are equal and opposite, their vector sum is zero: a couple does not push the body anywhere. But because their lines of action are apart, they do turn it. No single force can do that (a single force always pushes as well as turns), so a couple is a genuinely different kind of action and is treated as a quantity in its own right.</p>
<p>Its strength is measured by the <b>moment of the couple</b>,</p>
<div class="lb-eq">M = F d</div>
<p>where F is the size of either force and d is the <b>perpendicular distance</b> between their lines of action. The unit is the same as for any moment, N·m. The sense is the way the pair would turn the body: counterclockwise or clockwise in a 2D drawing.</p>

<h4>2. The moment of a couple is the same about every point</h4>
<p>Take any point O in the plane, a distance a from the nearer force (Figure 1). With counterclockwise positive, the upward force on the left, a distance a from O, gives +Fa; the downward force, a distance a + d away, gives −F(a + d). The total is −Fd: a clockwise moment of size Fd. The distance a has dropped out, so the result is the same for every choice of O, including points between the forces or beyond them.</p>
''' + fig1 + '''
<p>This has a striking consequence. A couple has no particular point of application: its effect on a rigid body is the same wherever it acts in the plane. In the language of vectors, the moment of a couple is a <b>free vector</b>, M = r × F, where r is any vector from a point on the line of −F to a point on the line of F. In 2D it points perpendicular to the plane, and we simply write it as a number with a sense, drawn as a curved arrow.</p>

<h4>3. Equivalent couples and adding couples</h4>
<p>Two couples are <b>equivalent</b> if they produce the same moment, in size and sense. What the actual forces are does not matter to the rigid body. Figure 2 shows three couples that are all 120 N·m counterclockwise: 400 N forces 0.30 m apart, 200 N forces 0.60 m apart, and the first pair turned through 60°. You may move a couple anywhere in its plane (or to a parallel plane), rotate it in its plane, or change F and d together as long as their product stays the same.</p>
''' + fig2 + '''
<p>Because couples in a plane are all perpendicular to that plane, they add like ordinary signed numbers: total M = ΣM, counting counterclockwise as positive and clockwise as negative. A body acted on by couples of +150 N·m and −160 N·m feels a net couple of −10 N·m, a small clockwise twist, regardless of where on the body each couple acts.</p>
<p>Keep in mind that "equivalent" means equivalent for the motion and equilibrium of the body as a whole. The internal stresses do depend on where the forces act: a couple applied at the end of a shaft twists the whole shaft, while the same couple applied in the middle twists only half of it. That distinction matters in mechanics of materials but not in statics of rigid bodies.</p>

<h4>4. Force-couple systems</h4>
<p>Here is the key result. Suppose a force F acts at point A, and we would like it to act at a different point B instead (for example, at the centre of a bolt or at a support). Add two equal and opposite forces, F and −F, at B (Figure 3b). They cancel, so the body is not affected. But now look at the three forces differently: the original F at A and the new −F at B form a couple of moment Fd, where d is the perpendicular distance from B to the line of action of the original force. What remains is F acting at B. So:</p>
<div class="lb-eq">F at A &nbsp;≡&nbsp; F at B &nbsp;+&nbsp; a couple M = F d</div>
''' + fig3 + '''
<p>The sense of the couple is the sense of the moment that the original force has about B. A quick check: imagine pinning the body at B and applying the original force; whichever way the body would turn is the way M turns. This replacement is called a <b>force-couple system</b>. It is used constantly: a load hung from a bracket is equivalent to the same force at the wall plus a couple that the wall must resist; a force on the rim of a pulley is equivalent to the same force at the axle plus a torque on the axle.</p>

<h4>5. Reducing a force and a couple to a single force</h4>
<p>The process runs backwards as well. A force F at a point O together with a couple M in the same plane is equivalent to the single force F moved sideways by</p>
<div class="lb-eq">d = M / F</div>
<p>on the side that makes the moment of the moved force about O have the same sense as M (Figure 4). This is how we will find the single resultant of a whole system of forces in the next article: first move every force to one point, adding couples, then add the forces and add the couples, and finally shift the total force by M/R to get rid of the couple.</p>
''' + fig4 + '''

<h4>6. A routine that works</h4>
<ol>
<li>Choose a sign convention (counterclockwise positive is common) and state it.</li>
<li>For a couple: find the perpendicular distance d between the two lines of action, then M = Fd with the sense the pair would turn the body.</li>
<li>To move a force to point B: keep the force (same size and direction), and add a couple equal to the moment of the original force about B. Use M = Fd with d the perpendicular distance from B to the line of action, or use components with Varignon's theorem if the geometry is awkward.</li>
<li>To combine a force and a couple: shift the force by d = M/F to the side that reproduces the couple's sense.</li>
<li>Check: compute the moment of your final system about some other point. Equivalent systems must give the same moment about every point.</li>
</ol>

<h4>7. Common mistakes</h4>
<ul>
<li>Using the distance between the points of application instead of the perpendicular distance between the lines of action.</li>
<li>Thinking the moment of a couple depends on the point you take moments about. It does not; that is the whole point.</li>
<li>Moving a force to a new point and forgetting the couple, or adding a couple with the wrong sense.</li>
<li>Treating "equal and opposite" forces on the same line as a couple. If the lines of action coincide, d = 0 and there is no couple.</li>
<li>Adding couples in different planes as plain numbers. In 3D couples are vectors and add as vectors (Art. 2/8).</li>
<li>Calling a couple a "force" in an equilibrium equation. Couples appear only in the moment equation, never in ΣF.</li>
</ul>

<h4>8. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · Moment of a couple</b>Two 250 N forces act on a plate, one pointing up and one down, along vertical lines 0.40 m apart. The upward force is on the right. Find the moment of the couple, and its moment about a point 1.2 m to the left of both.
<p>M = Fd = 250 × 0.40 = <b>100 N·m</b>. With the upward force on the right, the pair turns the plate <b>counterclockwise</b>. About the point 1.2 m to the left of the nearer (downward) force: the upward force, 1.6 m away, gives +250 × 1.6 = +400 N·m; the downward force, 1.2 m away, gives −250 × 1.2 = −300 N·m. The total is +100 N·m, the same as before.</p></div>
<div class="lb-ex"><b>Example 2 · Adding couples</b>A plate carries three couples: a pair of 300 N forces 0.50 m apart turning counterclockwise, a pair of 200 N forces 0.80 m apart turning clockwise, and a 60 N·m counterclockwise couple applied by a motor. Find the net couple.
<p>Counterclockwise positive: M = (300)(0.50) − (200)(0.80) + 60 = 150 − 160 + 60 = <b>50 N·m counterclockwise</b>. Where each couple acts on the plate does not matter.</p></div>
<div class="lb-ex"><b>Example 3 · An equivalent pair</b>Replace the 150 N·m counterclockwise couple by two horizontal forces acting at points 0.25 m apart on a vertical line.
<p>F = M/d = 150/0.25 = <b>600 N</b>. For counterclockwise turning, the upper force points <b>left</b> and the lower force points <b>right</b>. Any other spacing works too; at 0.50 m the forces would be 300 N each.</p></div>
<div class="lb-ex"><b>Example 4 · Moving a force to a support</b>A horizontal 600 N force acts to the right at point A on a bracket. The bracket is bolted to a wall at B, which is 0.25 m directly below A. Replace the force by an equivalent force-couple system at B.
<p>The force stays the same: <b>600 N to the right, at B</b>. The couple equals the moment of the original force about B: M = Fd = 600 × 0.25 = <b>150 N·m</b>. A rightward force above B turns the bracket <b>clockwise</b> about B, so M is clockwise. The bolt group at B must therefore resist both a 600 N shear and a 150 N·m clockwise twist.</p></div>
<div class="lb-ex"><b>Example 5 · Back to a single force</b>At point O a beam carries an 800 N downward force and a 240 N·m clockwise couple. Replace them by a single force.
<p>d = M/F = 240/800 = <b>0.30 m</b>. A downward force produces a clockwise moment about O when it lies to the <b>right</b> of O, so the single equivalent is <b>800 N downward, 0.30 m to the right of O</b>. Check: its moment about O is 800 × 0.30 = 240 N·m clockwise, as required.</p></div>
<div class="lb-ex"><b>Example 6 · Why lug wrenches have two handles</b>A cross-shaped wheel wrench needs 75 N·m to loosen a nut. Compare pushing with both hands 0.25 m from the centre on opposite sides, and pulling with one hand on a 0.25 m arm.
<p>Two hands form a couple with d = 0.50 m, so each hand needs F = 75/0.50 = <b>150 N</b>, and the net force on the nut is zero. One hand needs F = 75/0.25 = <b>300 N</b>, and that 300 N force, moved to the nut, is 300 N plus the 75 N·m couple: the nut and wheel also feel a 300 N sideways push. The couple does the job with half the effort and no side load.</p></div>

<h4>9. Check yourself</h4>
<ul>
<li>Why can't a couple be balanced by a single force? What can balance it?</li>
<li>Two 50 N forces act in opposite directions along the same line. Is this a couple? What is its moment?</li>
<li>A force of 400 N is moved 0.15 m sideways to a new parallel line. How big is the couple you must add?</li>
<li>A 120 N·m couple is applied to a shaft. Does it matter whether it is applied near the left bearing or near the right bearing, for the bearing reactions? For the twisting of the shaft?</li>
<li>Replace a 500 N upward force at A by a force-couple system at a point B that is 0.20 m to the right of A.</li>
</ul>

<h4>Summary</h4>
<p>A couple is two equal, opposite, parallel, noncollinear forces. Its resultant force is zero and its moment M = Fd is the same about every point, so a couple is a free vector: it may be moved anywhere in its plane, rotated, or replaced by any other pair with the same Fd and sense. Couples in a plane add as signed numbers. Any force F at A can be replaced by the same force at B plus a couple equal to the moment of F about B (M = Fd, d the perpendicular distance from B to the line of action). Conversely, a force F and a couple M combine into the single force F shifted by d = M/F to the side that gives the right sense. These steps are the foundation of resultants (Art. 2/6) and of every equilibrium analysis that follows.</p>
'''

open('couple.html', 'w', encoding='utf-8').write(html)
print('couple.html', len(re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', html, flags=re.S).split()), 'words (rough)')
