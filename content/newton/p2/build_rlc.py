# builds rlc.html: full chapter notes for Newton Physics 2, Ch 30.4-30.6 (R-L, L-C and L-R-C circuits). Run from this folder.
from figs import *
import math

def sub(s, a, b):
    return s.replace(a, a[0] + '<tspan baseline-shift="sub" font-size="8">' + b + '</tspan>')

# ---------- Figure 1: R-L growth and decay ----------
b = t(20, 26, 'R-L circuit: current growth (left) and decay (right)', 'ti')
# small circuit sketch at top-left
def panel(ox, f, lab1, lab2, mark, eq):
    s = axes(ox, 60, 260, 170, 't', 'i')
    X = lambda u: ox + u / 5 * 250
    Y = lambda v: 230 - v * 150
    s += curve(f, 0, 5, X, Y)
    s += line(X(1), 230, X(1), Y(mark), 'gr', '3 3') + line(ox, Y(mark), X(1), Y(mark), 'gr', '3 3')
    s += t(X(1), 246, 'τ = L/R', 'sm', 'middle') + t(X(2), 246, '2τ', 'sm', 'middle') + t(X(3), 246, '3τ', 'sm', 'middle')
    s += t(ox - 4, Y(mark) + 4, lab1, 'sm', 'end') + t(ox - 4, Y(1) + 4, lab2, 'sm', 'end')
    s += line(ox, Y(1), ox + 255, Y(1), 'gr', '5 4')
    s += t(ox + 120, 196, eq, 'sm')
    return s
b += panel(90, lambda u: 1 - math.exp(-u), '0.63ℰ/R', 'ℰ/R', 1 - math.exp(-1), 'i = (ℰ/R)(1 − e^(−Rt/L))')
b += panel(460, lambda u: math.exp(-u), '0.37I₀', 'I₀', math.exp(-1), 'i = I₀e^(−Rt/L)')
fig1 = fig(1, svg(740, 262, 'Graphs of current against time in an R-L circuit when it is switched on and when the source is removed', b),
           'An inductor makes the current change gradually. Switched on, the current rises toward ℰ/R with time constant τ = L/R; with the source removed and the loop closed, it dies away with the same τ. Compare the R-C capacitor charge curves of Chapter 26: same shapes, different τ.')

# ---------- Figure 2: L-C oscillation snapshots ----------
b = t(20, 26, 'Energy sloshing between capacitor and inductor', 'ti')
def snap(ox, title, qtop, cur, ue, ub):
    s = t(ox + 70, 52, title, 'sm', 'middle')
    s += wire((ox + 20, 70), (ox + 120, 70), (ox + 120, 100)) + coil(ox + 120, 100, ox + 120, 180) + wire((ox + 120, 180), (ox + 120, 210), (ox + 20, 210), (ox + 20, 160))
    s += capv(ox + 20, 110, 160) + wire((ox + 20, 110), (ox + 20, 70))
    if qtop:
        s += t(ox + 46, 132, qtop[0], 'ti', 'middle') + t(ox + 46, 150, qtop[1], 'ti', 'middle')
    if cur == 'cw':
        s += arrow(ox + 50, 84, ox + 100, 84, 'arr', 'arrh', 7)
    elif cur == 'ccw':
        s += arrow(ox + 100, 84, ox + 50, 84, 'arr', 'arrh', 7)
    # energy bars
    s += rect(ox + 30, 262 - 40 * ue, 26, 40 * ue + 0.01, 'fl', 1) + rect(ox + 84, 262 - 40 * ub, 26, 40 * ub + 0.01, 'fl2', 1)
    s += line(ox + 22, 262, ox + 118, 262, 'ax') + t(ox + 43, 276, 'U_E', 'sm', 'middle') + t(ox + 97, 276, 'U_B', 'sm', 'middle')
    return s
b += snap(10, 't = 0: C full', ('+', '−'), None, 1, 0)
b += snap(185, 't = T/4: i maximum', None, 'cw', 0, 1)
b += snap(360, 't = T/2: C reversed', ('−', '+'), None, 1, 0)
b += snap(535, 't = 3T/4: i reversed', None, 'ccw', 0, 1)
b = b.replace('U_E', 'U<tspan baseline-shift="sub" font-size="8">E</tspan>').replace('U_B', 'U<tspan baseline-shift="sub" font-size="8">B</tspan>')
fig2 = fig(2, svg(720, 290, 'Four snapshots of an L-C circuit over one cycle, with bars showing electric and magnetic energy', b),
           'One cycle of an L-C circuit. The charged capacitor drives current through the inductor; the inductor’s emf keeps the current going after the capacitor is empty, charging it the other way; then the process reverses. The total energy U<sub>E</sub> + U<sub>B</sub> = Q²/2C stays constant, just as a mass on a spring trades potential and kinetic energy.')

# ---------- Figure 3: q and i in LC ----------
b = t(20, 26, 'Charge and current in an L-C circuit', 'ti')
ox, oy, w, h = 60, 50, 600, 180
b += line(ox, oy + h / 2, ox + w, oy + h / 2, 'ax') + line(ox, oy, ox, oy + h, 'ax') + t(ox + w, oy + h / 2 + 16, 't', 'sm', 'end')
X = lambda u: ox + u * w / (2 * 2 * math.pi)
Y = lambda v: oy + h / 2 - v * 70
b += curve(lambda u: math.cos(u), 0, 4 * math.pi, X, Y, 160, 'c1') 
b += curve(lambda u: -math.sin(u) * 0.8, 0, 4 * math.pi, X, Y, 160, 'c2') 
b += line(440, 30, 464, 30, 'c1') + t(470, 34, 'charge q = Q cos ωt', 'sm') + line(440, 46, 464, 46, 'c2') + t(470, 50, 'current i = −ωQ sin ωt', 'sm')
b += line(X(0), oy + h + 6, X(2 * math.pi), oy + h + 6, 'ax') + t(X(math.pi), oy + h + 20, 'period T = 2π√(LC)', 'sm', 'middle')
b += line(X(2 * math.pi), oy + h, X(2 * math.pi), oy + h + 10, 'ax') + line(X(0), oy + h, X(0), oy + h + 10, 'ax')
fig3 = fig(3, svg(700, 262, 'Graphs of charge and current against time in an L-C circuit, a quarter cycle out of step', b),
           'In an ideal L-C circuit the charge oscillates as q = Q cos ωt with ω = 1/√(LC). The current is a quarter cycle out of step with the charge: its size is largest when the capacitor is empty and zero when it is full.')

# ---------- Figure 4: damping ----------
b = t(20, 26, 'L-R-C circuit: three kinds of damping', 'ti')
ox, oy, w, h = 60, 50, 600, 200
b += line(ox, oy + h / 2, ox + w, oy + h / 2, 'ax') + line(ox, oy, ox, oy + h, 'ax') + t(ox + w, oy + h / 2 + 16, 't', 'sm', 'end') + t(ox - 6, oy + 6, 'q', 'ti', 'end')
X = lambda u: ox + u * w / 12
Y = lambda v: oy + h / 2 - v * 90
b += curve(lambda u: math.exp(-0.18 * u) * math.cos(2.2 * u), 0, 12, X, Y, 240, 'c1')
b += curve(lambda u: (1 + 2.2 * u) * math.exp(-2.2 * u), 0, 12, X, Y, 240, 'c2')
b += curve(lambda u: 1.06 * math.exp(-0.45 * u) - 0.06 * math.exp(-8 * u), 0, 12, X, Y, 240, 'c3')
b += line(440, 44, 464, 44, 'c1') + t(470, 48, 'underdamped: R² < 4L/C', 'sm') + line(440, 60, 464, 60, 'c2') + t(470, 64, 'critical: R² = 4L/C', 'sm') + line(440, 76, 464, 76, 'c3') + t(470, 80, 'overdamped: R² > 4L/C', 'sm')
fig4 = fig(4, svg(700, 270, 'Charge against time for an underdamped, a critically damped and an overdamped L-R-C circuit', b),
           'Adding resistance to an L-C circuit damps it, exactly like friction on a spring. With small R the charge oscillates inside a decaying envelope e<sup>−Rt/2L</sup>; at R = 2√(L/C) it returns to zero as fast as possible without overshoot; with larger R it creeps back slowly.')

# ---------- numbers ----------
E1, R1, L1 = 12.0, 6.0, 0.30
tau1 = L1 / R1; If1 = E1 / R1; i1 = If1 * (1 - math.exp(-0.10 / tau1)); t90 = tau1 * math.log(10); didt0 = E1 / L1
U1 = 0.5 * L1 * If1 ** 2
L2, C2, V2 = 10e-3, 25e-6, 50.0
w2 = 1 / math.sqrt(L2 * C2); f2 = w2 / (2 * math.pi); Q2 = C2 * V2; Im2 = w2 * Q2; U2 = 0.5 * C2 * V2 ** 2
L3, C3 = 0.20, 50e-6
w0 = 1 / math.sqrt(L3 * C3); Rc3 = 2 * math.sqrt(L3 / C3); R3 = 40.0
wd = math.sqrt(1 / (L3 * C3) - R3 ** 2 / (4 * L3 ** 2)); thalf = 2 * L3 / R3 * math.log(2)

html = f'''<h4>What this chapter is for</h4>
<p>The last chapter introduced the inductor: a coil whose emf, −L di/dt, opposes any change in its current. Here we put inductors into circuits with resistors and capacitors and watch what happens in time. Three circuits cover everything. In the <b>R-L circuit</b> the current rises and falls smoothly, with a time constant L/R. In the <b>L-C circuit</b> energy sloshes back and forth between the capacitor’s electric field and the inductor’s magnetic field, and the charge oscillates like a mass on a spring. In the <b>L-R-C circuit</b> a resistor adds friction, and the oscillation dies away. These circuits are the electrical heart of radios, filters, timers and the alternating-current circuits of the next chapter.</p>
<p>By the end you should be able to: write and use the current in an R-L circuit when it is switched on and off; find the frequency, maximum current and energies in an L-C circuit; use the mechanical analogy (L ↔ m, 1/C ↔ k, R ↔ damping); and decide whether an L-R-C circuit is under-, critically or over-damped and find its oscillation frequency.</p>

<h4>1. The R-L circuit</h4>
<p>Connect a resistor R and an inductor L in series with a battery ℰ and close the switch at t = 0. The current cannot jump, because that would need an infinite emf from the inductor (ℰ<sub>L</sub> = −L di/dt). So at the first instant i = 0, there is no voltage across R, and the full emf appears across the inductor: the current starts rising at the rate di/dt = ℰ/L. As the current grows, more of the emf is used up across R and less is left for the inductor, so the growth slows. The loop rule gives</p>
<div class="lb-eq">ℰ − iR − L di/dt = 0</div>
<p>with the solution</p>
<div class="lb-eq">i = (ℰ/R)(1 − e<sup>−(R/L)t</sup>) &nbsp;&nbsp;&nbsp;&nbsp; time constant τ = L/R</div>
<p>The final current ℰ/R is what you would get with no inductor at all: once the current is steady, an ideal inductor is just a wire. After one time constant the current has reached 63% of its final value. A large inductance makes the rise slower, and, unlike the R-C circuit, a large <i>resistance</i> makes it faster (τ = L/R, not LR).</p>
<p>Now suppose the current has reached I₀ and the battery is suddenly removed while the R-L loop is kept closed (a switch shorts out the battery). The inductor keeps the current going, its stored energy ½LI₀² is gradually turned into heat in R, and</p>
<div class="lb-eq">i = I₀e<sup>−(R/L)t</sup></div>
<p>If instead the circuit is simply <i>broken</i>, the current must fall almost instantly, di/dt is enormous, and the inductor’s emf can be thousands of volts: the spark across a switch, and the working principle of a car’s ignition coil. Circuits with relays and motors include a diode across the coil to give that current somewhere safe to go.</p>
''' + fig1 + f'''
<div class="lb-ex"><b>Example 1 · Switching on an R-L circuit</b>A {E1:.0f} V battery, a {R1:.1f} Ω resistor and a {L1:.2f} H inductor are connected in series at t = 0. Find the time constant, the final current, the initial rate of rise, the current after 0.10 s, the time to reach 90% of the final current, and the final stored energy.
<p>τ = L/R = {L1:.2f}/{R1:.1f} = <b>{tau1:.3f} s</b>. I<sub>f</sub> = ℰ/R = <b>{If1:.1f} A</b>. At t = 0, di/dt = ℰ/L = <b>{didt0:.0f} A/s</b>. At 0.10 s: i = {If1:.1f}(1 − e<sup>−{0.10 / tau1:.0f}</sup>) = <b>{i1:.2f} A</b>. 90%: e<sup>−t/τ</sup> = 0.10 so t = τ ln 10 = <b>{t90:.3f} s</b>. Energy ½LI<sub>f</sub>² = ½({L1:.2f})({If1:.1f})² = <b>{U1:.2f} J</b>.</p></div>

<h4>2. The L-C circuit</h4>
<p>Now remove the resistance. Charge a capacitor to Q and connect it across an inductor. The capacitor starts to discharge through the coil, but the inductor slows the build-up of current. By the time the capacitor is empty, the current is at its largest, and all the energy that was in the capacitor’s electric field is in the inductor’s magnetic field. The current cannot stop suddenly, so it keeps flowing and charges the capacitor the other way. Then the whole process runs in reverse. With no resistance, this goes on for ever.</p>
''' + fig2 + f'''
<p>For the equation, walk round the loop: the voltage across the capacitor q/C must balance the inductor’s emf, so L di/dt + q/C = 0. Since i = dq/dt,</p>
<div class="lb-eq">d²q/dt² + (1/LC) q = 0</div>
<p>This is exactly the equation of simple harmonic motion, d²x/dt² + (k/m)x = 0, with q in place of x. Its solution is</p>
<div class="lb-eq">q = Q cos(ωt + φ) &nbsp;&nbsp; i = −ωQ sin(ωt + φ) &nbsp;&nbsp; ω = 1/√(LC) &nbsp;&nbsp; f = 1/(2π√(LC))</div>
<p>The analogy is complete and worth learning as a table. Charge q plays the role of displacement x; current i = dq/dt is velocity; inductance L is mass (it resists changes in current); 1/C is the spring constant (a small capacitor “pushes back” hard); and the energies match: ½Li² is kinetic energy ½mv², and q²/2C is spring energy ½kx². Energy conservation then gives the current at any charge:</p>
<div class="lb-eq">½Li² + q²/2C = Q²/2C &nbsp;&nbsp;⇒&nbsp;&nbsp; i = ±√[(Q² − q²)/LC]</div>
''' + fig3 + f'''
<div class="lb-ex"><b>Example 2 · An L-C oscillator</b>A {C2 * 1e6:.0f} μF capacitor charged to {V2:.0f} V is connected across a {L2 * 1e3:.0f} mH inductor. Find the angular frequency, frequency and period, the maximum current, and the total energy. What is the current when the charge has fallen to half its maximum?
<p>ω = 1/√(LC) = 1/√[({L2:.3f})({C2:.1e})] = <b>{w2:.0f} rad/s</b>, so f = <b>{f2:.0f} Hz</b> and T = <b>{1 / f2 * 1e3:.2f} ms</b>. Q = CV = {Q2 * 1e3:.2f} mC, so I<sub>max</sub> = ωQ = <b>{Im2:.1f} A</b>. Energy: ½CV² = <b>{U2 * 1e3:.1f} mJ</b>; check ½LI<sub>max</sub>² = ½({L2:.3f})({Im2:.1f})² = {0.5 * L2 * Im2 ** 2 * 1e3:.1f} mJ ✓. At q = Q/2: i = ω√(Q² − Q²/4) = (√3/2)I<sub>max</sub> = <b>{Im2 * math.sqrt(3) / 2:.2f} A</b>. Three quarters of the energy is then magnetic.</p></div>
<p>Radio tuners use exactly this circuit. Changing C with a variable capacitor changes the frequency at which the circuit naturally oscillates, and the circuit responds strongly only to signals near that frequency (resonance, developed in the next chapter).</p>

<h4>3. The L-R-C series circuit</h4>
<p>Every real circuit has resistance, which turns electrical energy into heat on every swing. The loop equation gains a term,</p>
<div class="lb-eq">L d²q/dt² + R dq/dt + q/C = 0</div>
<p>which is the equation of a damped oscillator, m d²x/dt² + b dx/dt + kx = 0, with R playing the part of the friction constant b. What happens depends on how big R is compared with 2√(L/C):</p>
<ul>
<li><b>Underdamped</b>, R² &lt; 4L/C: the charge still oscillates, but inside a shrinking envelope,
<div class="lb-eq">q = Ae<sup>−(R/2L)t</sup> cos(ω′t + φ), &nbsp;&nbsp; ω′ = √(1/LC − R²/4L²)</div>
The frequency is a little lower than the undamped 1/√(LC).</li>
<li><b>Critically damped</b>, R² = 4L/C: no oscillation, and the charge returns to zero as fast as possible. This is the design target for meters and many control circuits, which should settle quickly without overshooting.</li>
<li><b>Overdamped</b>, R² &gt; 4L/C: no oscillation, and a slow creep back to zero.</li>
</ul>
''' + fig4 + f'''
<div class="lb-ex"><b>Example 3 · How much resistance?</b>An L-R-C circuit has L = {L3:.2f} H and C = {C3 * 1e6:.0f} μF. (a) What resistance gives critical damping? (b) With R = {R3:.0f} Ω, find the oscillation frequency and compare it with the undamped value. (c) How long does it take for the amplitude to halve?
<p>(a) R = 2√(L/C) = 2√({L3:.2f}/{C3:.1e}) = <b>{Rc3:.0f} Ω</b>. (b) R = {R3:.0f} Ω is well below that, so the circuit is underdamped. ω₀ = 1/√(LC) = {w0:.1f} rad/s; ω′ = √(ω₀² − R²/4L²) = √({w0 ** 2:.0f} − {R3 ** 2 / (4 * L3 ** 2):.0f}) = <b>{wd:.1f} rad/s</b>, so f′ = <b>{wd / (2 * math.pi):.2f} Hz</b>, about {100 * (1 - wd / w0):.0f}% below the undamped {w0 / (2 * math.pi):.2f} Hz. (c) The envelope e<sup>−Rt/2L</sup> halves when t = (2L/R) ln 2 = <b>{thalf * 1e3:.1f} ms</b>.</p></div>

<h4>4. The three circuits side by side</h4>
<p>A short comparison helps fix the ideas. In an <b>R-C</b> circuit, τ = RC and the capacitor voltage cannot jump. In an <b>R-L</b> circuit, τ = L/R and the inductor current cannot jump. In an <b>L-C</b> circuit there is no time constant but a natural frequency 1/√(LC), and energy is conserved. In an <b>L-R-C</b> circuit both ideas appear: an oscillation at ω′ that decays with time constant 2L/R. Checking units is a good habit: L/R and RC are in seconds, and LC is in seconds squared.</p>
<p>A practical rule for switching problems: just after a switch moves, use the facts that capacitor <i>voltages</i> and inductor <i>currents</i> have not changed yet. Long after, treat capacitors as breaks and inductors as wires. Those two snapshots usually give the starting and final values, and the time constant joins them.</p>

<h4>Common mistakes</h4>
<ul>
<li><b>Using τ = RL or τ = R/L.</b> For an R-L circuit τ = L/R.</li>
<li><b>Letting the inductor current jump</b> at the moment of switching. It starts from whatever it was just before.</li>
<li><b>Mixing up which quantity is largest when.</b> In an L-C circuit the current is largest when the capacitor is empty, not when it is full.</li>
<li><b>Writing ω = √(LC) or ω = 1/LC.</b> ω = 1/√(LC); with L in henries and C in farads it is in rad/s, and f = ω/2π.</li>
<li><b>Calling an L-R-C circuit underdamped</b> without checking R² against 4L/C.</li>
</ul>

<h4>Check yourself</h4>
<ul>
<li>In an R-L circuit, what is the voltage across the inductor just after the switch closes, and long after?</li>
<li>If the capacitance in an L-C circuit is made four times larger, what happens to the frequency? (It halves.)</li>
<li>What mechanical quantity corresponds to the current in an L-C circuit, and what to the capacitor’s stored energy?</li>
<li>An L-C circuit’s energy is 40% electric at some moment. What fraction of the maximum charge is on the capacitor? (√0.40 ≈ 0.63.)</li>
<li>Why is critical damping, rather than heavy overdamping, preferred in a meter movement?</li>
</ul>

<h4>Summary</h4>
<ul>
<li>R-L: τ = L/R. On: i = (ℰ/R)(1 − e<sup>−Rt/L</sup>), initial di/dt = ℰ/L. Off (loop closed): i = I₀e<sup>−Rt/L</sup>. Inductor current cannot jump.</li>
<li>L-C: d²q/dt² + q/LC = 0; q = Q cos(ωt + φ), ω = 1/√(LC). Energy ½Li² + q²/2C = Q²/2C is constant; I<sub>max</sub> = ωQ.</li>
<li>Analogy: q ↔ x, i ↔ v, L ↔ m, 1/C ↔ k, R ↔ damping b.</li>
<li>L-R-C: underdamped if R² &lt; 4L/C, with ω′ = √(1/LC − R²/4L²) and envelope e<sup>−Rt/2L</sup>; critical at R = 2√(L/C); overdamped above.</li>
<li>Switching: capacitor voltage and inductor current are continuous. Long after: C is a break, L is a wire.</li>
</ul>
'''
open('rlc.html', 'w', encoding='utf-8').write(html)
import re
print('rlc.html', len(re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', html, flags=re.S).split()), 'words (rough)')
