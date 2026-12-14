# builds motor.html: full chapter notes for Newton Physics 2, Ch 27.6-27.9 (force on currents, torque on loops, DC motor, Hall effect). Run from this folder.
from figs import *
import math

def S(s, a, b):
    return s.replace(a, a[0] + '<tspan baseline-shift="sub" font-size="8">' + b + '</tspan>')

def xs(x0, y0, nx, ny, dx, dy):
    s = ''
    for i in range(nx):
        for j in range(ny):
            x, y = x0 + i * dx, y0 + j * dy
            s += line(x - 4, y - 4, x + 4, y + 4, 'ax') + line(x - 4, y + 4, x + 4, y - 4, 'ax')
    return s

def dot_out(x, y, r=9):
    return '<circle class="ax" cx="%.1f" cy="%.1f" r="%.1f"/>' % (x, y, r) + circle(x, y, 2.6, 'dt')

def cross_in(x, y, r=9):
    d = r * 0.6
    return '<circle class="ax" cx="%.1f" cy="%.1f" r="%.1f"/>' % (x, y, r) + line(x - d, y - d, x + d, y + d, 'c1') + line(x - d, y + d, x + d, y - d, 'c1')

# ---------- Figure 1: force on a straight wire ----------
b = t(20, 26, 'Force on a current-carrying wire', 'ti')
b += xs(50, 60, 8, 5, 36, 36) + t(50, 248, 'B into the page', 'sm')
b += line(40, 132, 330, 132, 'c2') + arrow(240, 132, 300, 132, 'c2', '#f59e0b', 8) + t(300, 124, 'I', 'ti')
b += arrow(180, 124, 180, 66, 'arr', 'arrh', 9) + t(188, 84, 'F', 'ti')
b += line(80, 150, 280, 150, 'ax') + line(80, 144, 80, 156, 'ax') + line(280, 144, 280, 156, 'ax') + t(180, 164, 'length l', 'sm', 'middle')
b += t(370, 70, 'F = I l × B', 'ti') + t(370, 92, '|F| = I l B sin φ', '') + t(370, 116, 'l points along the current.', 'sm')
b += t(370, 136, 'Right hand: fingers along I,', 'sm') + t(370, 152, 'curl toward B, thumb gives F.', 'sm')
b += t(370, 178, 'Curved wire or non-uniform field:', 'sm') + t(370, 194, 'add up dF = I dl × B along it.', 'sm')
b += t(370, 222, 'Same rule as F = qv × B, summed', 'sm') + t(370, 238, 'over all the drifting charges.', 'sm')
fig1 = fig(1, svg(640, 260, 'A straight wire carrying current to the right through a magnetic field into the page, pushed upward', b),
           'The magnetic force on a wire. The field pushes sideways on every drifting charge, and the charges pass that push on to the wire. With I to the right and B into the page, the force is up the page.')

# ---------- Figure 2: torque on a loop (top view) ----------
b = t(20, 26, 'Torque on a current loop (seen from above, along its axis of rotation)', 'ti')
for y in (70, 110, 150, 190, 230):
    b += arrow(40, y, 360, y, 'gr', '#334155', 6)
b += t(364, 154, 'B', 'ti')
cx, cy, a = 200, 150, 80
phi = math.radians(60)
th = phi - math.pi / 2
Ax, Ay = -math.cos(th), -math.sin(th)   # maths coords
A = (cx + a * Ax, cy - a * Ay); B = (cx - a * Ax, cy + a * Ay)
b += line(A[0], A[1], B[0], B[1], 'c1')
b += dot_out(*A) + cross_in(*B)
b += arrow(A[0], A[1] - 12, A[0], A[1] - 54, 'arr', 'arrh', 8) + t(A[0] + 8, A[1] - 40, 'F', 'ti')
b += arrow(B[0], B[1] + 12, B[0], B[1] + 54, 'arr', 'arrh', 8) + t(B[0] + 8, B[1] + 44, 'F', 'ti')
mx, my = cx + 90 * math.cos(phi), cy - 90 * math.sin(phi)
b += arrow(cx, cy, mx, my, 'c3', '#f472b6', 9) + t(mx + 6, my, 'μ', 'ti')
b += '<path class="c3" d="M %.1f %.1f A 34 34 0 0 0 %.1f %.1f"/>' % (cx + 34, cy, cx + 34 * math.cos(phi), cy - 34 * math.sin(phi)) + t(cx + 40, cy - 14, 'φ', 'ti')
b += line(cx, cy, cx + 50, cy, 'gr', '3 3')
b += t(410, 70, 'τ = μ × B,  |τ| = μB sin φ', 'ti')
b += t(410, 92, 'μ = NIA, perpendicular to the loop', 'sm') + t(410, 108, '(right hand: fingers with I, thumb = μ)', 'sm')
b += t(410, 134, 'The torque turns μ toward B:', 'sm') + t(410, 150, 'here, clockwise.', 'sm')
b += t(410, 176, 'U = −μ · B = −μB cos φ', 'ti') + t(410, 196, 'lowest when μ is along B', 'sm') + t(410, 212, '(stable), highest when opposite.', 'sm')
fig2 = fig(2, svg(700, 268, 'Top view of a rectangular current loop in a uniform field, with current out of the page on one side and into the page on the other, forming a couple', b),
           'A loop seen edge-on. On the side where the current comes out of the page (dot) the force is up the page; where it goes in (cross), down. The two equal, opposite forces form a couple that turns the loop’s magnetic moment μ toward B. The torque is largest when the plane of the loop is parallel to B (φ = 90°) and zero when μ lines up with B.')

# ---------- Figure 3: DC motor ----------
b = t(20, 26, 'The DC motor: a commutator keeps the torque in one direction', 'ti')
# commutator sketch
cx, cy = 120, 150
b += '<path class="c1" d="M %d %d A 40 40 0 0 0 %d %d"/>' % (cx - 6, cy - 40, cx - 6, cy + 40)
b += '<path class="c2" d="M %d %d A 40 40 0 0 1 %d %d"/>' % (cx + 6, cy - 40, cx + 6, cy + 40)
b += rect(cx - 66, cy - 10, 20, 20, 'fl2', 2) + rect(cx + 46, cy - 10, 20, 20, 'fl2', 2)
b += wire((cx - 66, cy), (cx - 90, cy), (cx - 90, 240)) + wire((cx + 66, cy), (cx + 90, cy), (cx + 90, 240))
b += batv(cx - 90, 210, 240) if False else ''
b += t(cx - 90, 256, '+', 'ti', 'middle') + t(cx + 90, 256, '−', 'ti', 'middle')
b += t(cx, 88, 'split ring', 'sm', 'middle') + t(cx - 56, 130, 'brush', 'sm', 'middle') + t(cx + 56, 130, 'brush', 'sm', 'middle')
b += t(cx, 154, 'to coil', 'sm', 'middle')
# torque graph
ox, oy, w, h = 270, 70, 400, 160
b += line(ox, oy + h / 2, ox + w, oy + h / 2, 'ax') + line(ox, oy, ox, oy + h, 'ax') + t(ox + w, oy + h / 2 + 16, 'angle turned', 'sm', 'end') + t(ox - 6, oy + 6, 'τ', 'ti', 'end')
X = lambda u: ox + u / (4 * math.pi) * w
Y = lambda v: oy + h / 2 - v * 70
b += curve(lambda u: math.sin(u), 0, 4 * math.pi, X, Y, 160, 'gr')
b += curve(lambda u: abs(math.sin(u)), 0, 4 * math.pi, X, Y, 160, 'c1')
for k in (1, 2, 3):
    b += line(X(k * math.pi), oy + 6, X(k * math.pi), oy + h - 6, 'gr', '3 3')
b += t(X(math.pi), oy + h + 14, 'current reversed', 'sm', 'middle') + t(X(3 * math.pi), oy + h + 14, 'reversed again', 'sm', 'middle')
b += t(ox + 8, oy + h - 8, 'grey: without commutator (torque reverses)', 'sm')
fig3 = fig(3, svg(700, 270, 'A split-ring commutator with brushes, and a graph showing the motor torque staying positive because the current reverses every half turn', b),
           'Left: the coil’s ends are joined to two halves of a split ring, and fixed brushes feed in the current. Right: without the commutator the torque on the coil would reverse every half turn and the coil would just rock. The commutator swaps the connections exactly when μ passes B, so the torque always pushes the same way.')

# ---------- Figure 4: Hall effect ----------
b = t(20, 26, 'The Hall effect in a metal strip (B into the page)', 'ti')
b += xs(80, 70, 10, 4, 44, 44)
b += rect(60, 80, 460, 130, 'body', 2)
b += xs(80, 100, 10, 3, 44, 44)
for i in range(10):
    b += t(82 + i * 44, 96, '−', 'ti', 'middle') + t(82 + i * 44, 204, '+', 'ti', 'middle')
b += arrow(150, 145, 260, 145, 'c2', '#f59e0b', 8) + t(204, 138, 'I', 'ti', 'middle')
b += circle(380, 150, 6, 'dt2') + arrow(372, 150, 330, 150, 'c3', '#f472b6', 7) + t(330, 168, 'v_d (electrons)', 'sm')
b += arrow(380, 142, 380, 112, 'arr', 'arrh', 7) + t(386, 124, 'F_B', 'sm')
b += line(540, 80, 560, 80, 'ax') + line(540, 210, 560, 210, 'ax') + line(560, 80, 560, 210, 'ax', '4 3') + t(568, 150, 'V_H', 'ti')
b += t(60, 236, 'Electrons pile up on the top edge until the field E of the separated charge balances the magnetic force: |q|E = |q|v_d B.', 'sm')
b += t(60, 254, 'Positive carriers would pile up on top instead, so the sign of V_H reveals the sign of the carriers.', 'sm')
fig4 = fig(4, svg(720, 266, 'A flat metal strip carrying current in a magnetic field, with electrons pushed to the top edge and a Hall voltage across the width', b),
           'The Hall effect. The magnetic force pushes the drifting carriers to one edge of the strip. The charge that builds up there produces a transverse field and a small voltage V<sub>H</sub> across the width. Measuring V<sub>H</sub> gives the sign and the density of the charge carriers, and Hall sensors use it to measure magnetic fields.')
for k in ('v_d', 'F_B', 'V_H'):
    fig4 = S(fig4, k, k[2:])

# ---------- numbers ----------
I1, l1, B1, a1 = 10.0, 1.5, 0.20, 60.0
F1 = I1 * l1 * B1 * math.sin(math.radians(a1))
N2, A2, I2, B2 = 100, 0.050 * 0.040, 2.0, 0.30
mu2 = N2 * I2 * A2; tmax2 = mu2 * B2; t30 = tmax2 * math.sin(math.radians(30)); W2 = 2 * mu2 * B2
V3, r3, I3 = 120.0, 2.0, 4.0
eb3 = V3 - I3 * r3; Pin3 = V3 * I3; Ph3 = I3 ** 2 * r3; Pm3 = eb3 * I3; Istart3 = V3 / r3
I4, B4, d4, n4 = 10.0, 1.0, 0.50e-3, 8.5e28
VH4 = I4 * B4 / (n4 * 1.602e-19 * d4)
d5, I5, B5, VH5 = 1.0e-3, 5.0e-3, 0.40, 12.0e-3
n5 = I5 * B5 / (d5 * 1.602e-19 * VH5)

html = f'''<h4>What this chapter is for</h4>
<p>Chapter 27 began with the force F = qv × B on a single moving charge. A wire carrying a current is full of moving charges, so a magnetic field pushes on the wire as a whole. That force is what turns electrical energy into motion in almost every machine with a motor: fans, drills, electric cars, hard-drive heads, loudspeakers. This chapter finds the force on a current-carrying wire, the torque on a current loop (which leads to the idea of a <b>magnetic dipole moment</b>), the working of the direct-current motor, and the <b>Hall effect</b>, in which the same force reveals what kind of charge carries the current.</p>
<p>By the end you should be able to: find the size and direction of the force on a straight or curved wire in a field; find the magnetic moment of a coil and the torque and potential energy it has in a uniform field; explain the role of the commutator and of back emf in a DC motor; and use the Hall voltage to find a carrier density or a field strength.</p>

<h4>1. The force on a current-carrying conductor</h4>
<p>Take a straight wire of length l and cross-section A, carrying current I in a uniform field B. The charges drift at v<sub>d</sub>, and there are n of them per unit volume, so the segment contains nAl charges, each feeling qv<sub>d</sub> × B. Adding them up and using I = nqv<sub>d</sub>A gives</p>
<div class="lb-eq">F = I l × B &nbsp;&nbsp;&nbsp;&nbsp; |F| = IlB sin φ</div>
<p>where the vector l has the length of the wire and points in the direction of the current, and φ is the angle between the wire and the field. The force is perpendicular to both the wire and the field; the right-hand rule is the same as for a single positive charge, with your fingers along the current. A wire parallel to the field feels nothing. For a curved wire or a field that varies, split the wire into small pieces dl and add up dF = I dl × B.</p>
<p>The rule works whatever the sign of the carriers. Electrons drifting the opposite way feel a force from q = −e and v reversed, so the two sign changes cancel and the wire is pushed the same way as for positive carriers.</p>
''' + fig1 + f'''
<div class="lb-ex"><b>Example 1 · A wire in a field</b>A straight wire {l1:.1f} m long carries {I1:.0f} A through a uniform {B1:.2f} T field. The wire makes {a1:.0f}° with the field. Find the force. What if it is replaced by a semicircular wire whose ends are 1.5 m apart, lying in a plane perpendicular to B?
<p>F = IlB sin φ = ({I1:.0f})({l1:.1f})({B1:.2f}) sin {a1:.0f}° = <b>{F1:.2f} N</b>. For a curved wire in a <i>uniform</i> field, the total force equals the force on a straight wire joining its ends (the sideways contributions cancel by symmetry). So the semicircle, whose ends are 1.5 m apart across the field, feels IlB = <b>{I1 * l1 * B1:.1f} N</b>, the same as a straight 1.5 m wire across the field.</p></div>
<p>A useful consequence: the net force on any <b>closed</b> loop in a uniform field is zero. But that does not mean the loop is left alone. The forces on opposite sides can form a couple and twist it, which is the subject of the next section.</p>

<h4>2. Torque on a current loop</h4>
<p>Consider a flat rectangular loop carrying current I in a uniform field B, free to rotate about an axis through its centre. On the two sides parallel to the axis, the currents flow in opposite directions, so the forces are equal and opposite. If those forces are not along the same line, they form a couple. Working out its size for a loop of area A gives</p>
<div class="lb-eq">τ = IAB sin φ</div>
<p>where φ is the angle between B and the <b>normal</b> to the loop. The combination IA is so useful it gets a name: the <b>magnetic dipole moment</b> μ, a vector perpendicular to the loop, with direction given by the right-hand rule (curl the fingers with the current; the thumb gives μ). For a coil of N turns, μ = NIA. Then</p>
<div class="lb-eq">μ = NIA &nbsp;&nbsp;&nbsp;&nbsp; τ = μ × B &nbsp;&nbsp;&nbsp;&nbsp; U = −μ · B = −μB cos φ</div>
<p>These hold for a flat loop of any shape. The torque always tends to turn μ to line up with B, exactly as an electric field turns an electric dipole. The potential energy U is lowest (−μB) when μ points along B, which is the stable position, and highest (+μB) when it points the opposite way. A compass needle and a bar magnet behave in the same way, because at the atomic level they too are collections of tiny current loops: orbiting and spinning electrons.</p>
''' + fig2 + f'''
<div class="lb-ex"><b>Example 2 · Torque on a coil</b>A rectangular coil of {N2} turns, 5.0 cm × 4.0 cm, carries {I2:.1f} A in a {B2:.2f} T field. Find its magnetic moment, the largest torque it can feel, the torque when μ makes 30° with B, and the work needed to turn it from the stable position to the unstable one.
<p>μ = NIA = ({N2})({I2:.1f})({A2:.1e} m²) = <b>{mu2:.2f} A·m²</b>. τ<sub>max</sub> = μB = <b>{tmax2:.3f} N·m</b>, when the plane of the coil is parallel to B. At 30°: τ = μB sin 30° = <b>{t30:.3f} N·m</b>. From U = −μB to U = +μB the work is 2μB = <b>{W2:.2f} J</b>.</p></div>
<p>The same torque drives the needle of an analog meter: a coil on a pivot, held back by a spring, turns through an angle proportional to the current through it. That is the galvanometer of Chapter 26.</p>

<h4>3. The direct-current motor</h4>
<p>A loop in a field turns toward the position where μ is along B, overshoots a little, and is pushed back: on its own it only rocks. To keep it turning one way, the current must reverse each time μ swings past B. In a DC motor this is done by a <b>commutator</b>: the ends of the coil are joined to the two halves of a split ring that turns with the coil, and two fixed <b>brushes</b> press against it to feed in current. Every half turn the ring halves swap brushes, the current in the coil reverses, and the torque keeps the same sense. Real motors use many coils at different angles, wound on an iron rotor, so that the torque is nearly constant instead of pulsing.</p>
''' + fig3 + f'''
<p><b>Back emf.</b> A spinning coil in a field is also a generator. As it turns, the flux through it changes and an emf is induced, and by Lenz’s law this emf opposes the current that drives the motor. It is called the <b>back emf</b>, ℰ<sub>back</sub>, and it is proportional to the speed of rotation. For a motor with coil resistance r on a supply voltage V,</p>
<div class="lb-eq">V = ℰ<sub>back</sub> + Ir &nbsp;&nbsp;&nbsp;&nbsp; power in VI = I²r (heat) + ℰ<sub>back</sub>I (mechanical)</div>
<p>When the motor starts, it is not turning, the back emf is zero, and the current V/r can be very large. As it speeds up, the back emf grows and the current falls. A motor that is jammed and cannot turn draws its full starting current continuously and can burn out; this is also why the lights may dim for a moment when a large motor such as a fridge compressor starts.</p>
<div class="lb-ex"><b>Example 3 · Back emf</b>A DC motor with coil resistance {r3:.1f} Ω runs on {V3:.0f} V and draws {I3:.1f} A at full speed. Find the back emf, the power input, the heat produced in the coil, the mechanical power, and the starting current.
<p>ℰ<sub>back</sub> = V − Ir = {V3:.0f} − ({I3:.1f})({r3:.1f}) = <b>{eb3:.0f} V</b>. Power in: VI = <b>{Pin3:.0f} W</b>. Heat: I²r = <b>{Ph3:.0f} W</b>. Mechanical: ℰ<sub>back</sub>I = <b>{Pm3:.0f} W</b> (about {100 * Pm3 / Pin3:.0f}% efficient, ignoring friction). Starting current: V/r = <b>{Istart3:.0f} A</b>, fifteen times the running current.</p></div>

<h4>4. The Hall effect</h4>
<p>Put a flat conducting strip carrying current in a field perpendicular to its face. The drifting carriers are pushed sideways by qv<sub>d</sub> × B toward one edge of the strip. Charge piles up there, and the opposite edge is left with the opposite charge. The separated charge makes a transverse electric field E, which grows until it balances the magnetic push: |q|E = |q|v<sub>d</sub>B. Across a strip of width w this field gives the <b>Hall voltage</b>. Using J = nqv<sub>d</sub> and writing the current as I = Jwd for a strip of thickness d:</p>
<div class="lb-eq">E = v<sub>d</sub>B &nbsp;&nbsp;&nbsp;&nbsp; V<sub>H</sub> = Ew = IB/(n|q|d) &nbsp;&nbsp;&nbsp;&nbsp; n = IB/(|q|d V<sub>H</sub>)</div>
<p>Two things follow. First, the <b>sign</b> of V<sub>H</sub> tells you the sign of the carriers: in Figure 4 electrons collect on the top edge, but positive carriers moving the other way would collect on the top as well, giving the opposite voltage. Hall’s 1879 measurement confirmed that the carriers in most metals are negative, and the effect later showed that some semiconductors conduct by positive “holes”. Second, V<sub>H</sub> is proportional to B, so a small semiconductor chip with a known current is a convenient <b>field sensor</b>. Hall sensors are in phones (for the compass and for detecting a closed cover), in car engines (crankshaft position) and in brushless motors.</p>
''' + fig4 + f'''
<div class="lb-ex"><b>Example 4 · Hall voltage in copper</b>A copper strip {d4 * 1e3:.2f} mm thick carries {I4:.0f} A in a {B4:.1f} T field perpendicular to its face. With n = 8.5 × 10<sup>28</sup> m<sup>−3</sup>, find the Hall voltage.
<p>V<sub>H</sub> = IB/(n|q|d) = ({I4:.0f})({B4:.1f})/[(8.5 × 10<sup>28</sup>)(1.602 × 10<sup>−19</sup>)({d4:.1e})] = <b>{VH4 * 1e6:.2f} μV</b>. Tiny, because a metal has so many carriers that they drift very slowly. Semiconductors have far fewer carriers and much larger Hall voltages, which is why sensors use them.</p></div>
<div class="lb-ex"><b>Example 5 · Finding a carrier density</b>A semiconductor strip {d5 * 1e3:.1f} mm thick carries {I5 * 1e3:.1f} mA in a {B5:.2f} T field. The Hall voltage is {VH5 * 1e3:.0f} mV. Find the carrier density.
<p>n = IB/(|q|dV<sub>H</sub>) = ({I5:.1e})({B5:.2f})/[(1.602 × 10<sup>−19</sup>)({d5:.1e})({VH5:.3f})] = <b>{n5:.2e} m<sup>−3</sup></b>, about a hundred million times fewer carriers than in copper.</p></div>

<h4>Common mistakes</h4>
<ul>
<li><b>Using the electron direction</b> for l in F = Il × B. l points along the conventional current.</li>
<li><b>Measuring φ from the plane of the loop</b> in τ = μB sin φ. φ is between μ (the normal) and B, so the torque is largest when the plane of the loop is <i>parallel</i> to the field.</li>
<li><b>Forgetting N</b> in μ = NIA for a coil.</li>
<li><b>Ignoring back emf,</b> and computing a running motor’s current as V/r.</li>
<li><b>Using the width instead of the thickness</b> in V<sub>H</sub> = IB/(n|q|d). d is the dimension along B.</li>
</ul>

<h4>Check yourself</h4>
<ul>
<li>A horizontal wire runs east–west and carries current east in a field pointing north. Which way is the force? (Up.)</li>
<li>What is the net force on a square loop in a uniform field? Can there still be a torque?</li>
<li>Doubling the current in a coil and halving its area changes the magnetic moment by what factor?</li>
<li>Why does a motor draw less current when it is spinning fast than when it is starting?</li>
<li>In a Hall measurement the top edge comes out positive. With the same geometry as Figure 4, what is the sign of the carriers?</li>
</ul>

<h4>Summary</h4>
<ul>
<li>Force on a wire: F = Il × B, |F| = IlB sin φ; for a curve, add dF = I dl × B. Net force on a closed loop in a uniform field is zero.</li>
<li>Magnetic moment μ = NIA (right-hand rule). Torque τ = μ × B, |τ| = μB sin φ. Energy U = −μ · B, stable when μ ∥ B.</li>
<li>DC motor: a commutator reverses the coil current every half turn. Back emf: V = ℰ<sub>back</sub> + Ir; mechanical power ℰ<sub>back</sub>I; large starting current V/r.</li>
<li>Hall effect: carriers pushed to one edge until E = v<sub>d</sub>B. V<sub>H</sub> = IB/(n|q|d); its sign gives the carrier sign. Used as a field sensor.</li>
</ul>
'''
open('motor.html', 'w', encoding='utf-8').write(html)
import re
print('motor.html', len(re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', html, flags=re.S).split()), 'words (rough)')
