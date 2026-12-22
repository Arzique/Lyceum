# builds shm.html: long chapter notes for Newton, simple harmonic motion. Run from this folder.
from nb import *
pi = math.pi
def spring(x1, x2, y, n=9, hgt=9):
    P = [(x1, y), (x1 + 8, y)]; w = (x2 - x1 - 16) / (2 * n)
    P += [(x1 + 8 + w * (i + .5) * 1, y + (hgt if i % 2 else -hgt)) for i in range(2 * n)] + [(x2 - 8, y), (x2, y)]
    return cpoly(P, '#cbd5e1', 1.8)

b = t(20, 26, 'The spring always pulls toward x = 0', 'ti')
for i, (x, lab) in enumerate(((80, 'x = +A: v = 0, a to the left'), (0, 'x = 0: v largest, a = 0'), (-80, 'x = −A: v = 0, a to the right'))):
    y = 66 + i * 62
    b += line(40, y - 22, 40, y + 18) + ground(40, 420, y + 18) + spring(40, 228 + x, y) + block(228 + x, y - 18, 44, 36, 'm')
    if x: b += carrow(250 + x, y - 28, 250 + x - x * .55, y - 28, PINK, 2.6) + ct(250 + x - x * .55 + (-6 if x > 0 else 6), y - 24, 'F', PINK, 'end' if x > 0 else 'start', 13, True)
    else: b += carrow(272, y, 330, y, SKY, 2.6) + ct(336, y + 4, 'v', SKY, 'start', 13, True)
    b += t(450, y + 4, lab, 'ti')
b += dpoly([(250, 34), (250, 216)]) + t(250, 230, 'x = 0', 'sm', 'middle')
fig1 = fig(1, svg(700, 240, 'A block on a spring stretched to plus A with the force to the left, at the middle moving fastest with no force, and compressed to minus A with the force to the right', b), 'F = −kx. The minus sign means “back toward the middle”. The block overshoots because it is moving fastest exactly where the force is zero.')

b = t(20, 26, 'x, v and a are the same wave, a quarter period apart', 'ti')
for i, (n, f, c) in enumerate((('x', lambda u: math.cos(u), TEAL), ('v', lambda u: -math.sin(u), SKY), ('a', lambda u: -math.cos(u), PINK))):
    y = 78 + i * 74
    b += line(60, y, 470, y) + line(60, y - 32, 60, y + 32) + cpoly([(60 + 200 * j / 60, y - 28 * f(2 * pi * j / 60)) for j in range(121)], c) + ct(50, y + 4, n, c, 'end', 14, True)
    b += ct(486, y + 4, ['x = A cos ωt', 'v = −Aω sin ωt', 'a = −Aω² cos ωt'][i], c, 'start', 13, True) + t(486, y + 20, ['largest A', 'largest Aω', 'largest Aω²'][i], 'sm')
for q in (0, 1, 2, 3, 4): b += col(60 + 50 * q, 46, 60 + 50 * q, 258, '#475569', 1, '3 4') + t(60 + 50 * q, 274, ['0', 'T/4', 'T/2', '3T/4', 'T'][q], 'sm', 'middle')
fig2 = fig(2, svg(700, 286, 'Three stacked graphs of position, velocity and acceleration against time for motion that starts at plus A', b), 'Released from rest at x = A. a is always −ω²x: the mirror image of x. v is zero at the ends and largest in the middle.')

b = t(20, 26, 'Energy trades places', 'ti')
ox, oy, w, h = 60, 50, 320, 170
X = lambda x: ox + w / 2 + x * 140; Y = lambda e: oy + h - 140 * e
b += line(ox, oy + h, ox + w, oy + h) + line(X(0), oy + h, X(0), oy + 6) + cpoly([(X(j / 30), Y((j / 30) ** 2)) for j in range(-31, 32)], PINK) + cpoly([(X(j / 30), Y(1 - (j / 30) ** 2)) for j in range(-30, 31)], SKY) + col(X(-1), Y(1), X(1), Y(1), AMB, 2.4)
b += t(X(-1), oy + h + 16, '−A', 'sm', 'middle') + t(X(1), oy + h + 16, 'A', 'sm', 'middle') + t(X(0), oy + h + 16, '0', 'sm', 'middle')
x7 = 1 / math.sqrt(2); b += circle(X(x7), Y(.5), 4, 'dt2') + circle(X(-x7), Y(.5), 4, 'dt2')
b += notes(430, 80, ['*E = ½kA²', '*U = ½kx²', '*K = ½mv²']) + col(500, 98 - 3, 500, 95, PINK) + ct(530, 102, '(U-shaped curve)', PINK) + ct(530, 124, '(hill-shaped curve)', SKY) + ct(530, 80, '(flat line)', AMB) + notes(430, 160, ['K = U at x = ±A/√2 = ±0.707A', 'v = ω√(A² − x²)'])
fig3 = fig(3, svg(700, 246, 'Potential energy as a parabola, kinetic energy as the inverted parabola and their constant sum, against position from minus A to A', b), 'All kinetic in the middle, all potential at the ends, and the same total everywhere (without friction).')

b = t(20, 26, 'Pendulums', 'ti')
px, py, L, th = 130, 46, 150, math.radians(25)
q = (px + L * math.sin(th), py + L * math.cos(th))
b += ceiling(80, 180, py) + rope((px, py), q) + dpoly([(px, py), (px, py + L + 12)]) + circle(q[0], q[1], 11, 'body') + carrow(q[0], q[1], q[0], q[1] + 56, PINK) + ct(q[0] + 8, q[1] + 54, 'mg', PINK, 'start', 13, True)
b += carrow(q[0], q[1], q[0] - 46 * math.cos(th), q[1] + 46 * math.sin(th), AMB, 2.6) + ct(q[0] - 52, q[1] + 34, 'mg sin θ', AMB, 'end', 12, True) + t(px + 10, py + 52, 'θ', 'ti') + t((px + q[0]) / 2 + 12, (py + q[1]) / 2, 'L', 'ti')
b += t(130, 268, 'simple: T = 2π√(L/g)', 'ti', 'middle')
x0, y0 = 400, 52
b += '<g transform="rotate(-20 %d %d)">' % (x0, y0) + '<path d="M%d,%d q34,50 18,110 q-18,42 -40,0 q-18,-60 22,-110" class="body"/>' % (x0, y0 - 8) + '</g>'
cm = (x0 + 88 * math.sin(math.radians(20)), y0 + 88 * math.cos(math.radians(20)))
b += circle(x0, y0, 4.5, 'dt2') + circle(cm[0], cm[1], 4, 'dt') + dpoly([(x0, y0), (x0, y0 + 150)]) + col(x0, y0, cm[0], cm[1], TEAL, 1.6) + ct(cm[0] + 8, cm[1] + 14, 'CM', TEAL) + ct(x0 + 26, y0 + 40, 'd', TEAL, 'start', 13, True) + carrow(cm[0], cm[1], cm[0], cm[1] + 60, PINK) + ct(cm[0] + 8, cm[1] + 58, 'Mg', PINK, 'start', 13, True)
b += t(410, 268, 'physical: T = 2π√(I/(Mgd))', 'ti', 'middle') + notes(530, 100, ['Small swings only:', 'sin θ ≈ θ (radians).', 'At 10° the error in T', 'is 0.2%; at 45°, 4%.', '', 'I is about the pivot.'])
fig4 = fig(4, svg(700, 282, 'A simple pendulum with the component of its weight along the arc, and an irregular body swinging about a pivot above its center of mass', b), 'For small angles the restoring force is proportional to θ, so both swing in simple harmonic motion.')

w = 20
html = f'''<h4>What this chapter is for</h4>
<p>Push almost any stable thing a little and let go: a guitar string, a tree, a car on its springs, an atom in a crystal. It swings back and forth. If the restoring force is proportional to the displacement, the motion is <b>simple harmonic</b>, a pure cosine. Near a stable equilibrium almost every force looks like that, which makes this one of the most used ideas in physics.</p>

<h4>1. The force and the equation</h4>
{fig1}
{eq('F = −kx', 'a = −(k/m)x = −ω²x', 'ω = √(k/m)')}
<p>In words: the acceleration is proportional to the displacement and opposite to it. Any system that obeys a = −(constant)·x is simple harmonic, and <b>ω is the square root of that constant</b>. This is the fastest way to find a period: get the equation into this form and read off ω².</p>

<h4>2. The motion</h4>
{eq('x = A cos(ωt + φ)', 'T = 2π/ω', 'f = 1/T')}
<p>A is the <b>amplitude</b>, the largest distance from the center. ω is the <b>angular frequency</b> in rad/s, f is the frequency in Hz (cycles per second), and φ is set by how the motion starts. Differentiate for the rest:</p>
{fig2}
<p>To find φ: if released from rest at x = A, φ = 0. If it starts at x = 0 moving in the + direction, φ = −π/2, so x = A sin ωt. In general x(0) = A cos φ and v(0) = −Aω sin φ, so A = √(x₀² + (v₀/ω)²).</p>
<p><b>The period does not depend on A.</b> A bigger swing covers more distance, but the force is larger in the same proportion.</p>
<h4>3. Springs</h4>
{eq('T = 2π√(m/k)')}
<p>A stiffer spring is faster; a larger mass is slower. If the spring hangs <b>vertically</b>, gravity only moves the equilibrium point down by mg/k. Measured from that point the motion is the same, with the same T. Two springs side by side (parallel) give k₁ + k₂. End to end (series), 1/k = 1/k₁ + 1/k₂.</p>

<h4>4. Energy</h4>
{fig3}
{eq('E = ½kA² = ½mv² + ½kx²', 'v = ω√(A² − x²)', 'v_max = Aω')}
<p>Use energy when the question connects speed and position. Use cosines when it asks about time.</p>

<h4>5. Pendulums</h4>
{fig4}
<p>For a simple pendulum the force along the arc is −mg sin θ ≈ −mgθ, so ω² = g/L. The mass cancels. For a rigid body, τ = −Mgd sin θ = Iα gives ω² = Mgd/I, with I about the pivot from the parallel-axis theorem.</p>

<h4>6. Damping and resonance</h4>
<p>Real oscillators lose energy, and the amplitude dies away, roughly as an exponential. If you drive an oscillator with a periodic push, the response is largest when the driving frequency is near its natural frequency ω₀ = √(k/m). That is <b>resonance</b>. It is why you push a swing in time with its motion, and why engineers keep machines away from the natural frequencies of buildings.</p>

<h4>7. Worked examples</h4>
''' + ex(1, 'Block on a spring', '0.50 kg, k = 200 N/m, released from rest at 0.10 m.', 'ω = √(200/0.50) = <b>20 rad/s</b>. T = 2π/20 = <b>0.314 s</b>, f = 3.18 Hz. v_max = Aω = <b>2.0 m/s</b>. a_max = Aω² = <b>40 m/s²</b>. x = 0.10 cos 20t.') \
 + ex(2, 'Where is it at a given time?', 'For Example 1, find x and v at t = 0.050 s.', f'ωt = 1.0 <b>rad</b>. x = 0.10 cos 1.0 = <b>{.1 * math.cos(1):.3f} m</b>. v = −2.0 sin 1.0 = <b>−{2 * math.sin(1):.2f} m/s</b>. With the calculator in degrees both would be wrong.') \
 + ex(3, 'Speed at a position', 'For Example 1, find the speed at x = 0.060 m.', 'v = 20√(0.10² − 0.060²) = 20(0.080) = <b>1.6 m/s</b>.') \
 + ex(4, 'Reading a formula', 'x = 0.25 cos(4πt + π/3), SI units. Find A, f, T, v_max and x(0).', f'A = 0.25 m, ω = 4π, f = <b>2.0 Hz</b>, T = <b>0.50 s</b>, v_max = 0.25(4π) = <b>{math.pi:.2f} m/s</b>, x(0) = 0.25(½) = <b>0.125 m</b>, moving in the − direction since −sin(π/3) is negative.') \
 + ex(5, 'Finding k by stretching', 'A 0.30 kg mass stretches a vertical spring by 6.0 cm. Find T when it bounces.', f'k = mg/Δ = 2.94/0.060 = 49 N/m. T = 2π√(0.30/49) = <b>{2 * pi * math.sqrt(.3 / 49):.2f} s</b>. In fact T = 2π√(Δ/g): you never needed m.') \
 + ex(6, 'Pendulum clock', 'What length gives T = 2.00 s? What is T on the Moon (g = 1.62 m/s²)?', f'L = gT²/(4π²) = <b>{9.8 * 4 / 4 / pi ** 2:.3f} m</b>. On the Moon, T = 2.00√(9.8/1.62) = <b>{2 * math.sqrt(9.8 / 1.62):.2f} s</b>.') \
 + ex(7, 'Swinging rod', 'A 1.0 m uniform rod swings about one end.', f'I = ML²/3 and d = L/2, so T = 2π√(2L/3g) = <b>{2 * pi * math.sqrt(2 / 3 / 9.8):.2f} s</b>. A simple pendulum 1.0 m long takes {2 * pi / math.sqrt(9.8):.2f} s.') \
 + ex(8, 'A bullet starts the motion', 'A 0.010 kg bullet at 300 m/s stops inside a 0.99 kg block at rest on a spring, k = 400 N/m. Find A.', 'Collision: 0.010(300) = 1.00v, v = 3.0 m/s. Then ω = √(400/1.00) = 20 rad/s and A = v/ω = <b>0.15 m</b>. Momentum first, energy after: the collision itself loses energy.') + f'''
<h4>8. Common mistakes</h4>
{ul('Calculator in degrees for cos(ωt).', 'Mixing ω (rad/s) with f (Hz): ω = 2πf.', 'Expecting a larger amplitude to take longer.', 'Using constant-acceleration equations. Here a changes all the time.', 'Putting the largest acceleration in the middle. It is at the ends.', 'For a physical pendulum, using I about the center of mass instead of the pivot.')}
<h4>9. Check yourself</h4>
{ul('The mass on a spring is made four times larger. What happens to T? (It doubles.)', 'The amplitude doubles. What happens to E, v_max and T? (×4, ×2, no change.)', 'How far does the block travel in one period? (4A.)', 'Where is the speed zero and the acceleration largest? (At x = ±A.)', 'Would a pendulum clock run fast or slow on a mountain? (Slow: g is smaller, T longer.)')}
<h4>Summary</h4>
<p>a = −ω²x gives x = A cos(ωt + φ) with T = 2π/ω, whatever the amplitude. Spring: ω = √(k/m). Simple pendulum: ω = √(g/L). Physical pendulum: ω = √(Mgd/I). Energy ½kA² is constant, v_max = Aω in the middle and a_max = Aω² at the ends.</p>
'''
finish('shm', html)
