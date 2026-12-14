# builds dyvib.html: full chapter notes for Varignon Dynamics, Arts. 8/1-8/3 (vibration of particles). Run from this folder.
import math
from figs import *

g = 9.81

# ---------- numbers ----------
# Example 1: machine on springs (topic example)
m1, k1, f1 = 20.0, 80000.0, 8.0
wn1 = math.sqrt(k1 / m1)
fn1 = wn1 / (2 * math.pi)
dst1 = m1 * g / k1
r1 = 2 * math.pi * f1 / wn1
M1 = 1 / abs(1 - r1 ** 2)
# Example 2: free vibration from initial conditions
m2, k2, x02, v02 = 2.0, 800.0, 0.030, 0.40
wn2 = math.sqrt(k2 / m2)
A2 = math.sqrt(x02 ** 2 + (v02 / wn2) ** 2)
psi2 = math.degrees(math.atan2(x02, v02 / wn2))
# Example 3: damping
c3 = 16.0
z3 = c3 / (2 * m2 * wn2)
wd3 = wn2 * math.sqrt(1 - z3 ** 2)
dl3 = 2 * math.pi * z3 / math.sqrt(1 - z3 ** 2)
# Example 4: springs
ka, kb, m4 = 3000.0, 6000.0, 5.0
ks = 1 / (1 / ka + 1 / kb); kp = ka + kb
ws4, wp4 = math.sqrt(ks / m4), math.sqrt(kp / m4)
# Example 5: forced, damped
F05, z5 = 200.0, 0.10
st5 = F05 / k1
X5 = st5 / math.sqrt((1 - r1 ** 2) ** 2 + (2 * z5 * r1) ** 2)
X5u = st5 * M1

# ---------- Figure 1: spring-mass from equilibrium ----------
b = t(20, 26, 'A mass on a spring, measured from its equilibrium position', 'ti')
X = 120
b += ceiling(X - 50, X + 50, 50)
def spring(x, y0, y1, n=6, w=12):
    pts = [(x, y0), (x, y0 + 8)]
    step = (y1 - y0 - 16) / (2 * n)
    for i in range(2 * n):
        pts.append((x + (w if i % 2 == 0 else -w), y0 + 8 + step * (i + 0.5)))
    pts += [(x, y1 - 8), (x, y1)]
    return '<polyline fill="none" stroke="%s" stroke-width="1.8" points="%s"/>' % (TEAL, ' '.join('%.1f,%.1f' % p for p in pts))
# unstretched, equilibrium, displaced
for i, (ybot, lab) in enumerate(((120, 'unstretched'), (150, 'equilibrium'), (185, 'displaced x'))):
    xx = X + i * 120
    if i:
        b += ceiling(xx - 50, xx + 50, 50)
    b += spring(xx, 50, ybot)
    b += block(xx - 24, ybot, 48, 34, 'm')
    b += t(xx, ybot + 54, lab, 'sm', 'middle')
b += line(X + 60, 150, X + 300, 150, 'ax', '4 4')
b += dim(X + 170, 120, X + 170, 150, 'δ_st', lx=6)
b += dim(X + 290, 150, X + 290, 185, 'x', lx=6)
b += t(450, 70, 'At equilibrium: kδ_st = mg', 'sm')
b += t(450, 96, 'Measured from there, gravity drops out:', 'sm')
b += t(450, 124, 'm ẍ + kx = 0', 'ti')
b += t(450, 156, 'ω_n = √(k/m) = √(g/δ_st)', 'ti')
b += t(450, 186, 'x = A sin(ω_n t + ψ)', 'ti')
b += t(450, 212, 'τ = 2π/ω_n,  f_n = ω_n/2π', 'sm')
fig1 = fig(1, svg(700, 250, 'Three copies of a block on a spring: unstretched, at static equilibrium with deflection delta static, and displaced a further x', b),
           'Hanging the mass stretches the spring by δ_st, where the spring force balances the weight. Measuring x from that equilibrium position, the weight and the static spring force cancel, leaving m ẍ + kx = 0: the motion is the same as if gravity were absent.')

# ---------- Figure 2: free responses ----------
b = t(20, 26, 'Free vibration from the same start, for four damping ratios', 'ti')
ox, oy, W, H = 70, 140, 560, 80
tmax = 4 * math.pi / 1.0
b += line(ox, oy, ox + W, oy, 'ax') + line(ox, oy - H - 10, ox, oy + H + 10, 'ax')
b += t(ox + W + 6, oy + 4, 't', 'sm') + t(ox - 6, oy - H, 'x₀', 'sm', 'end')
def resp(z, tt):
    if z < 1:
        wd = math.sqrt(1 - z * z)
        return math.exp(-z * tt) * (math.cos(wd * tt) + z / wd * math.sin(wd * tt))
    if z == 1:
        return math.exp(-tt) * (1 + tt)
    s1 = -z + math.sqrt(z * z - 1); s2 = -z - math.sqrt(z * z - 1)
    c1 = -s2 / (s1 - s2); c2 = s1 / (s1 - s2)
    return c1 * math.exp(s1 * tt) + c2 * math.exp(s2 * tt)
cases = [(0.0, SKY, 'ζ = 0 (undamped)'), (0.15, AMB, 'ζ = 0.15 (underdamped)'), (1.0, PINK, 'ζ = 1 (critical)'), (2.0, VIO, 'ζ = 2 (overdamped)')]
for i, (z, colr, lab) in enumerate(cases):
    pts = []
    for j in range(241):
        tt = tmax * j / 240
        pts.append((ox + W * j / 240, oy - H * resp(z, tt)))
    b += '<polyline fill="none" stroke="%s" stroke-width="2" points="%s"/>' % (colr, ' '.join('%.1f,%.1f' % p for p in pts))
    b += f'<rect x="{ox + 20 + i * 150}" y="{oy + H + 22}" width="14" height="4" fill="{colr}"/>' + t(ox + 40 + i * 150, oy + H + 28, lab, 'sm')
fig2 = fig(3, svg(700, 260, 'Four response curves starting from the same displacement: a steady sine wave with no damping, a decaying oscillation for light damping, and smooth returns without oscillation for critical and heavy damping', b),
           'With no damping the motion repeats forever. Light damping (ζ < 1) gives an oscillation whose amplitude decays exponentially. At ζ = 1 the mass returns as fast as possible without overshooting; heavier damping returns more slowly. Time is in units of 1/ω_n.')

# ---------- Figure 3: magnification factor ----------
b = t(20, 26, 'Steady forced response: magnification M = X/(F₀/k) against frequency ratio r = ω/ω_n', 'ti')
ox, oy, W, H = 80, 220, 420, 170
rmax, Mmax = 3.0, 5.0
Xp = lambda r: ox + r / rmax * W
Yp = lambda M: oy - min(M, Mmax) / Mmax * H
b += line(ox, oy, ox + W + 10, oy, 'ax') + line(ox, oy, ox, oy - H - 10, 'ax')
for r in (0, 1, 2, 3):
    b += t(Xp(r), oy + 16, str(r), 'sm', 'middle')
for M in (1, 2, 3, 4, 5):
    b += t(ox - 8, Yp(M) + 4, str(M), 'sm', 'end') + line(ox, Yp(M), ox + W, Yp(M), 'ax', '2 6')
b += t(ox + W / 2, oy + 34, 'r = ω/ω_n', 'sm', 'middle') + t(ox - 30, oy - H / 2, 'M', 'sm', 'end')
for z, colr in ((0.0, SKY), (0.1, AMB), (0.25, PINK), (0.5, VIO), (1.0, TEAL)):
    segs, cur = [], []
    for j in range(1, 600):
        r = rmax * j / 600
        den = math.sqrt((1 - r * r) ** 2 + (2 * z * r) ** 2)
        M = 1 / den if den > 1e-9 else 99
        if M > Mmax:
            if cur:
                segs.append(cur); cur = []
            continue
        cur.append((Xp(r), Yp(M)))
    if cur:
        segs.append(cur)
    for sg in segs:
        b += '<polyline fill="none" stroke="%s" stroke-width="2" points="%s"/>' % (colr, ' '.join('%.1f,%.1f' % p for p in sg))
for i, (z, colr) in enumerate(((0.0, SKY), (0.1, AMB), (0.25, PINK), (0.5, VIO), (1.0, TEAL))):
    b += f'<rect x="540" y="{70 + i * 22}" width="14" height="4" fill="{colr}"/>' + t(560, 76 + i * 22, f'ζ = {z}', 'sm')
b += col(Xp(1), oy, Xp(1), oy - H, '#64748b', 1, '4 3') + t(Xp(1) + 4, oy - H + 10, 'resonance', 'sm')
b += t(540, 196, 'r < 1: in phase, M > 1', 'sm') + t(540, 214, 'r > √2: M < 1 (isolation)', 'sm')
fig3 = fig(4, svg(700, 260, 'Curves of magnification factor against frequency ratio for several damping ratios; all peak near r equal one and fall below one beyond r equal root two', b),
           'Near r = 1 the forcing matches the natural frequency and the response grows large, limited only by damping. Well below resonance the mass follows the force (M ≈ 1); well above it the mass barely moves. Vibration isolators are designed to run at r > √2.')

# ---------- Figure 4: springs in parallel and series ----------
b = t(20, 26, 'Combining springs', 'ti')
# parallel
P0 = 150
b += ceiling(P0 - 70, P0 + 70, 50)
b += spring(P0 - 35, 50, 150) + spring(P0 + 35, 50, 150)
b += block(P0 - 60, 150, 120, 36, 'm')
b += ct(P0 - 60, 100, 'k₁', TEAL, 'end', 12, True) + ct(P0 + 52, 100, 'k₂', TEAL, 'start', 12, True)
b += t(P0, 210, 'parallel: same stretch', 'sm', 'middle') + t(P0, 232, 'k = k₁ + k₂', 'ti', 'middle')
# series
S0 = 400
b += ceiling(S0 - 50, S0 + 50, 50)
b += spring(S0, 50, 100, 3) + rect(S0 - 10, 100, 20, 8, 'body', 2) + spring(S0, 108, 158, 3)
b += block(S0 - 30, 158, 60, 32, 'm')
b += ct(S0 + 20, 80, 'k₁', TEAL, 'start', 12, True) + ct(S0 + 20, 136, 'k₂', TEAL, 'start', 12, True)
b += t(S0, 210, 'series: same force', 'sm', 'middle') + t(S0, 232, '1/k = 1/k₁ + 1/k₂', 'ti', 'middle')
b += t(530, 90, 'Parallel springs share', 'sm') + t(530, 106, 'the load: stiffer.', 'sm')
b += t(530, 140, 'Series springs each take', 'sm') + t(530, 156, 'the full load: softer.', 'sm')
fig4 = fig(2, svg(700, 250, 'A block hung from two springs side by side, which add stiffnesses, and a block hung from two springs end to end, which add flexibilities', b),
           'Side by side, both springs stretch the same amount and their forces add, so their stiffnesses add. End to end, both carry the same force and their stretches add, so their flexibilities 1/k add. The effective k goes straight into ω_n = √(k/m).')

html = f'''<h4>What this module is for</h4>
<p>Anything with mass and elasticity can vibrate: a machine on its mounts, a car on its suspension, a building in an earthquake, a bridge under marching feet. Usually vibration is unwanted, because it causes noise, fatigue and discomfort, and in the worst case, at resonance, it destroys the structure. This module is a short introduction to the vibration of a single mass on a spring (a particle with one degree of freedom): the natural frequency, the effect of damping, and the response to a steady harmonic force. These ideas underpin every later course on vibrations and control.</p>
<p>By the end you should be able to write and solve the equation of free vibration, find the natural frequency from k and m or from the static deflection, combine springs, classify damping with the damping ratio, use the logarithmic decrement, and find the steady amplitude of forced vibration near and away from resonance.</p>

<h4>1. Free undamped vibration</h4>
<p>A mass m on a spring of stiffness k, measured by x from its <b>static equilibrium</b> position (Figure 1), obeys</p>
<div class="lb-eq">m ẍ + kx = 0 &nbsp;&nbsp;&nbsp; ω_n = √(k/m)</div>
<p>The weight drops out because the static spring force kδ_st exactly balances it at equilibrium. The solution is simple harmonic motion:</p>
<div class="lb-eq">x = A sin(ω_n t + ψ) &nbsp;&nbsp;&nbsp; A = √(x₀² + (v₀/ω_n)²)</div>
<p>with A and ψ fixed by the initial displacement x₀ and velocity v₀. The period is τ = 2π/ω_n and the frequency f_n = ω_n/2π (Hz). The maximum speed is Aω_n and the maximum acceleration Aω_n². Because kδ_st = mg, the natural frequency can also be found from the static deflection alone: ω_n = √(g/δ_st). A machine that sags 2.5 mm on its mounts has f_n ≈ 10 Hz, whatever its mass.</p>
''' + fig1 + f'''

<h4>2. Combining springs</h4>
<p>Real mounts often use several springs (Figure 2). In <b>parallel</b> (side by side, same deflection) stiffnesses add: k = k₁ + k₂. In <b>series</b> (end to end, same force) flexibilities add: 1/k = 1/k₁ + 1/k₂. A rubber pad under a steel spring is a series arrangement; four springs under a machine are in parallel.</p>
''' + fig4 + f'''

<h4>3. Damped free vibration</h4>
<p>Real systems lose energy. The simplest model is a viscous damper (a dashpot), with force c ẋ opposing the motion:</p>
<div class="lb-eq">m ẍ + c ẋ + kx = 0 &nbsp;&nbsp;&nbsp; ζ = c/(2mω_n) = c/c_cr</div>
<p>The <b>damping ratio</b> ζ compares c with the critical value c_cr = 2mω_n and decides the character of the motion (Figure 3):</p>
<ul>
<li><b>ζ < 1, underdamped</b>: decaying oscillation x = Ce^(−ζω_n t) sin(ω_d t + ψ), at the damped frequency ω_d = ω_n√(1 − ζ²).</li>
<li><b>ζ = 1, critically damped</b>: the fastest return without overshoot. Door closers and instrument needles aim near this.</li>
<li><b>ζ > 1, overdamped</b>: a slow creep back with no oscillation.</li>
</ul>
''' + fig2 + f'''
<p>Damping is measured from a recorded oscillation. The ratio of two successive peaks is constant, and its logarithm, the <b>logarithmic decrement</b>, gives ζ:</p>
<div class="lb-eq">δ = ln(x₁/x₂) = 2πζ/√(1 − ζ²) ≈ 2πζ for small ζ</div>
<p>Most structures have ζ of only 0.01 to 0.05, so ω_d is practically equal to ω_n.</p>

<h4>4. Forced vibration and resonance</h4>
<p>A harmonic force F₀ sin ωt (an unbalanced rotor, a reciprocating engine) gives m ẍ + c ẋ + kx = F₀ sin ωt. The free part dies out, leaving a steady vibration at the forcing frequency with amplitude</p>
<div class="lb-eq">X = (F₀/k) / √((1 − r²)² + (2ζr)²) &nbsp;&nbsp;&nbsp; r = ω/ω_n</div>
<p>The ratio M = X/(F₀/k), the <b>magnification factor</b>, depends only on r and ζ (Figure 4). At r ≈ 1, <b>resonance</b>, the undamped amplitude grows without bound and the damped one is limited to about 1/(2ζ). Below resonance the mass moves with the force; above it the mass moves opposite to it, and for r > √2 the motion is smaller than the static deflection. Designers keep operating speeds well away from r = 1, and isolation mounts are made soft so that r is large.</p>
''' + fig3 + f'''
<p>Forcing through a moving support (a car on a bumpy road) gives the same equation, with F₀ = kb for a support moving as b sin ωt, so the same curves apply to the relative motion.</p>

<h4>5. Common mistakes</h4>
<ul>
<li>Including the weight in m ẍ + kx = 0 when x is measured from equilibrium. It has already been balanced.</li>
<li>Mixing ω (rad/s) and f (Hz). ω = 2πf.</li>
<li>Adding stiffnesses of springs in series. Add their flexibilities.</li>
<li>Using ω_n where the damped frequency ω_d is meant (or the reverse, when ζ is large).</li>
<li>Assuming more damping always helps. Above r = √2, damping slightly increases the transmitted motion.</li>
<li>Forgetting that A depends on both x₀ and v₀.</li>
</ul>

<h4>6. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · Machine on springs</b>A {m1:.0f} kg machine rests on springs of total stiffness {k1 / 1000:.0f} kN/m. Find its natural frequency and static deflection, and the magnification if it is driven at {f1:.0f} Hz with negligible damping.
<p>ω_n = √({k1:.0f}/{m1:.0f}) = <b>{wn1:.1f} rad/s</b>, f_n = <b>{fn1:.2f} Hz</b>. δ_st = mg/k = <b>{dst1 * 1000:.2f} mm</b> (check: √(g/δ_st) = {math.sqrt(g / dst1):.1f} rad/s). Forcing: ω = 2π({f1:.0f}) = {2 * math.pi * f1:.1f} rad/s, r = {r1:.3f}, M = 1/|1 − r²| = <b>{M1:.2f}</b>. Running at {f1:.0f} Hz, close below resonance, the machine vibrates almost three times as much as the static deflection the same force would cause.</p></div>
<div class="lb-ex"><b>Example 2 · Free vibration from a push</b>A {m2:.0f} kg mass on a {k2:.0f} N/m spring is displaced {x02 * 1000:.0f} mm from equilibrium and given {v02} m/s away from it. Find the natural frequency, amplitude, maximum speed and maximum acceleration.
<p>ω_n = √({k2:.0f}/{m2:.0f}) = {wn2:.0f} rad/s (f_n = {wn2 / (2 * math.pi):.2f} Hz). A = √({x02}² + ({v02}/{wn2:.0f})²) = <b>{A2 * 1000:.1f} mm</b>, phase ψ = {psi2:.1f}°. v_max = Aω_n = <b>{A2 * wn2:.3f} m/s</b>; a_max = Aω_n² = <b>{A2 * wn2 ** 2:.1f} m/s²</b>.</p></div>
<div class="lb-ex"><b>Example 3 · Adding a damper</b>A dashpot with c = {c3:.0f} N·s/m is added to the system of Example 2. Find ζ, ω_d and the ratio of successive peaks.
<p>c_cr = 2mω_n = 2({m2:.0f})({wn2:.0f}) = {2 * m2 * wn2:.0f} N·s/m, so ζ = {c3:.0f}/{2 * m2 * wn2:.0f} = <b>{z3:.2f}</b> (underdamped). ω_d = {wn2:.0f}√(1 − {z3:.2f}²) = <b>{wd3:.2f} rad/s</b>. δ = 2πζ/√(1 − ζ²) = {dl3:.3f}, so each peak is e^(−δ) = <b>{math.exp(-dl3):.3f}</b> of the one before: the amplitude falls by about 72% every cycle.</p></div>
<div class="lb-ex"><b>Example 4 · Springs in series and parallel</b>Springs of {ka:.0f} N/m and {kb:.0f} N/m support a {m4:.0f} kg mass. Find the natural frequency with them in series and in parallel.
<p>Series: 1/k = 1/{ka:.0f} + 1/{kb:.0f}, k = {ks:.0f} N/m, ω_n = <b>{ws4:.1f} rad/s</b>. Parallel: k = {kp:.0f} N/m, ω_n = <b>{wp4:.1f} rad/s</b>. Same springs, a factor of {wp4 / ws4:.2f} in frequency.</p></div>
<div class="lb-ex"><b>Example 5 · Forced vibration with damping</b>The machine of Example 1 has an unbalance that gives F₀ = {F05:.0f} N at {f1:.0f} Hz, and its mounts have ζ = {z5}. Find the steady amplitude.
<p>F₀/k = {F05:.0f}/{k1:.0f} = {st5 * 1000:.2f} mm. With r = {r1:.3f}: (1 − r²)² = {(1 - r1 ** 2) ** 2:.4f}, (2ζr)² = {(2 * z5 * r1) ** 2:.4f}, so X = {st5 * 1000:.2f}/√{(1 - r1 ** 2) ** 2 + (2 * z5 * r1) ** 2:.4f} = <b>{X5 * 1000:.2f} mm</b>. Without damping it would be {X5u * 1000:.2f} mm: away from resonance, light damping makes little difference. Moving the operating speed or stiffening the mounts would help far more.</p></div>

<h4>7. Check yourself</h4>
<ul>
<li>Why does gravity not change the natural frequency of a mass hanging on a spring?</li>
<li>A car sags 50 mm when four people get in. Estimate the natural frequency of its bounce.</li>
<li>Two identical springs: by what factor does ω_n change between series and parallel?</li>
<li>A recorded vibration drops to half amplitude in one cycle. Estimate ζ.</li>
<li>To isolate a machine running at 25 Hz, should its mounts have a natural frequency above or below 25 Hz? Roughly what value?</li>
</ul>

<h4>Summary</h4>
<p>Measured from equilibrium, a mass on a spring obeys m ẍ + kx = 0 and moves as x = A sin(ω_n t + ψ), with ω_n = √(k/m) = √(g/δ_st), τ = 2π/ω_n and A from x₀ and v₀. Springs in parallel add k; in series add 1/k. Viscous damping gives m ẍ + c ẋ + kx = 0 with ζ = c/(2mω_n): underdamped below 1 (decaying oscillation at ω_d = ω_n√(1 − ζ²), log decrement δ = 2πζ/√(1 − ζ²)), critical at 1, overdamped above. A harmonic force gives a steady amplitude X = (F₀/k)/√((1 − r²)² + (2ζr)²), which peaks at resonance (r ≈ 1) and falls below the static value for r > √2.</p>
'''
finish('dyvib', html)
