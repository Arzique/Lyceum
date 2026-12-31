# builds ac.html: full chapter notes for Newton Physics 2, Ch 31 (phasors, reactance, L-R-C series, power, resonance, transformers). Run from this folder.
from figs import *
import math

def S(s, a, b):
    return s.replace(a, a[0] + '<tspan baseline-shift="sub" font-size="8">' + b + '</tspan>')

# ---------- Figure 1: phasor and its projection ----------
b = t(20, 26, 'A phasor: a rotating arrow whose shadow is the current', 'ti')
cx, cy, R = 140, 150, 90
b += '<circle class="gr" cx="%d" cy="%d" r="%d"/>' % (cx, cy, R)
b += line(cx - 110, cy, cx + 110, cy, 'ax') + line(cx, cy - 110, cx, cy + 110, 'ax')
ang = math.radians(50)
px, py = cx + R * math.cos(ang), cy - R * math.sin(ang)
b += arrow(cx, cy, px, py, 'c1', '#2dd4bf', 9) + t(px + 6, py - 6, 'I', 'ti')
b += line(px, py, px, cy, 'gr', '3 3') + line(cx, cy, px, cy, 'c2') + t((cx + px) / 2, cy + 16, 'i = I cos ωt', 'sm', 'middle')
b += '<path class="c3" d="M %.1f %.1f A 30 30 0 0 0 %.1f %.1f"/>' % (cx + 30, cy, cx + 30 * math.cos(ang), cy - 30 * math.sin(ang)) + t(cx + 36, cy - 12, 'ωt', 'sm')
b += loop_arrow(cx, cy, 104, False, 'gr', '#64748b') if False else ''
b += t(cx, cy + 128, 'rotates counter-clockwise at ω', 'sm', 'middle')
# graph on right
ox, oy, w = 320, 150, 360
b += line(ox, oy, ox + w, oy, 'ax') + line(ox, oy - 100, ox, oy + 100, 'ax') + t(ox + w, oy + 16, 't', 'sm', 'end') + t(ox - 6, oy - 92, 'i', 'ti', 'end')
b += curve(lambda u: math.cos(u), 0, 4 * math.pi, lambda u: ox + u / (4 * math.pi) * w, lambda v: oy - v * R, 160, 'c2')
b += line(ox, oy - R, ox + w, oy - R, 'gr', '4 4') + t(ox + w * .75, oy - R - 5, 'peak I', 'sm', 'middle')
b += line(ox, oy - R / math.sqrt(2), ox + w, oy - R / math.sqrt(2), 'gr', '2 3') + t(ox + w * .75, oy - R / math.sqrt(2) - 5, 'I_rms = I/√2', 'sm', 'middle')
fig1 = fig(1, svg(760, 290, 'A phasor arrow rotating in a circle, with its horizontal projection traced as a cosine curve against time', b),
           'A sinusoidal current i = I cos ωt is the horizontal shadow of an arrow of length I spinning counter-clockwise at angular speed ω. Several such arrows, all spinning together, keep fixed angles between them, which is what makes phasors useful for adding voltages that are out of step.')
fig1 = S(fig1, 'I_rms', 'rms')

# ---------- Figure 2: R, L, C phase ----------
b = t(20, 26, 'Voltage (amber) and current (teal) for each element', 'ti')
def ph(ox, title, shift, note):
    s = line(ox, 130, ox + 220, 130, 'ax') + line(ox, 60, ox, 200, 'ax')
    X = lambda u: ox + u / (2.5 * math.pi) * 220
    s += curve(lambda u: math.cos(u), 0, 2.5 * math.pi, X, lambda v: 130 - 55 * v, 120, 'c1')
    s += curve(lambda u: 1.0 * math.cos(u + shift), 0, 2.5 * math.pi, X, lambda v: 130 - 45 * v, 120, 'c2')
    s += t(ox + 110, 226, title, 'ti', 'middle') + t(ox + 110, 244, note, 'sm', 'middle')
    return s
b += ph(30, 'Resistor', 0, 'v in phase with i')
b += ph(275, 'Inductor', math.pi / 2, 'v leads i by 90°')
b += ph(520, 'Capacitor', -math.pi / 2, 'v lags i by 90°')
b += t(30, 268, 'Amplitudes: V_R = IR,   V_L = IX_L with X_L = ωL,   V_C = IX_C with X_C = 1/ωC', 'sm')
fig2 = fig(2, svg(760, 280, 'Graphs of voltage and current for a resistor, an inductor and a capacitor in an AC circuit', b),
           'Phase relations. For a resistor the voltage peaks with the current. For an inductor the voltage peaks a quarter cycle <i>before</i> the current (it reacts to the rate of change); for a capacitor a quarter cycle <i>after</i> (charge must build up first). A memory aid: ELI the ICE man, with E (voltage) before I in L, and I before E in C.')
for k in ('V_R', 'V_L', 'X_L', 'V_C', 'X_C'):
    fig2 = S(fig2, k, k[2])

# ---------- Figure 3: series LRC phasor diagram ----------
b = t(20, 26, 'Series L-R-C: adding the voltage phasors', 'ti')
ox, oy, sc = 100, 262, 1.0
VR, VL, VC = 150, 200, 70
b += line(ox - 20, oy, ox + 260, oy, 'ax') + t(ox + 262, oy + 4, 'I (reference)', 'sm')
b += arrow(ox, oy, ox + VR, oy, 'c1', '#2dd4bf', 9) + t(ox + VR / 2, oy + 18, 'V_R = IR', 'sm', 'middle')
b += arrow(ox + VR, oy, ox + VR, oy - VL, 'c2', '#f59e0b', 9) + t(ox + VR - 8, oy - VL + 30, 'V_L = IX_L', 'sm', 'end')
b += arrow(ox + VR + 22, oy - VL, ox + VR + 22, oy - VL + VC, 'c3', '#f472b6', 9) + t(ox + VR + 30, oy - VL + VC / 2 + 4, 'V_C = IX_C', 'sm')
b += line(ox + VR, oy - VL, ox + VR + 22, oy - VL, 'gr', '2 2')
b += arrow(ox, oy, ox + VR, oy - (VL - VC), 'arr', 'arrh', 10) + t(ox + VR / 2 - 30, oy - (VL - VC) / 2 - 14, 'V', 'ti')
b += line(ox + VR, oy - (VL - VC), ox + VR + 60, oy - (VL - VC), 'gr', '3 3')
b += '<path class="c3" d="M %.1f %.1f A 46 46 0 0 0 %.1f %.1f"/>' % (ox + 46, oy, ox + 46 * math.cos(math.atan2(VL - VC, VR)), oy - 46 * math.sin(math.atan2(VL - VC, VR))) + t(ox + 52, oy - 12, 'φ', 'ti')
# impedance triangle
tx, ty = 470, 250
b += t(tx, 60, 'Divide every side by I:', 'sm')
b += polygon([(tx, ty), (tx + 150, ty), (tx + 150, ty - 130)], 'fl') + poly([(tx, ty), (tx + 150, ty), (tx + 150, ty - 130), (tx, ty)], 'c1')
b += t(tx + 75, ty + 18, 'R', 'ti', 'middle') + t(tx + 158, ty - 60, 'X_L − X_C', 'sm') + t(tx + 50, ty - 76, 'Z', 'ti')
b += t(tx, ty + 46, 'Z = √(R² + (X_L − X_C)²),   tan φ = (X_L − X_C)/R', 'sm')
fig3 = fig(3, svg(760, 312, 'A phasor diagram of the resistor, inductor and capacitor voltages in a series circuit and the resulting impedance triangle', b),
           'In a series circuit the current is common, so it is the reference. V<sub>R</sub> lies along it, V<sub>L</sub> points 90° ahead and V<sub>C</sub> 90° behind. Their vector sum is the source voltage V, at phase angle φ ahead of the current. Dividing by I turns the voltage triangle into the impedance triangle.')
for k in ('V_R', 'V_L', 'V_C', 'X_L', 'X_C'):
    fig3 = S(fig3, k, k[2])

# ---------- Figure 4: resonance ----------
b = t(20, 26, 'Resonance: current amplitude against driving frequency', 'ti')
ox, oy, w, h = 70, 50, 560, 190
b += axes(ox, oy, w, h, 'ω', 'I')
X = lambda u: ox + u / 2.5 * w
for Rv, cls, lab in ((0.15, 'c1', 'small R'), (0.35, 'c2', 'medium R'), (0.8, 'c3', 'large R')):
    f = lambda u, Rv=Rv: (1 / Rv) / math.sqrt(1 + ((u - 1 / u) / Rv) ** 2) if u > 0.02 else 0
    b += curve(lambda u: f(u) * 0.15 / 1, 0.05, 2.5, X, lambda v: oy + h - v * 175, 200, cls)
b += line(X(1), oy + h, X(1), oy - 4, 'gr', '4 3') + t(X(1), oy + h + 16, 'ω₀ = 1/√(LC)', 'sm', 'middle')
b += line(450, 70, 474, 70, 'c1') + t(480, 74, 'small R: tall, sharp peak', 'sm') + line(450, 88, 474, 88, 'c2') + t(480, 92, 'medium R', 'sm') + line(450, 106, 474, 106, 'c3') + t(480, 110, 'large R: low, broad', 'sm')
b += t(X(0.3), oy + h - 30, 'X_C large', 'sm', 'middle') + t(X(2.2), oy + h - 30, 'X_L large', 'sm', 'middle')
fig4 = fig(4, svg(700, 270, 'Resonance curves of current amplitude against frequency for three values of resistance', b),
           'At ω₀ = 1/√(LC) the inductive and capacitive reactances cancel, the impedance drops to R, and the current peaks at V/R. Below ω₀ the capacitor limits the current; above it, the inductor. Small resistance gives a tall, narrow peak, which is how a radio picks out one station.')
for k in ('X_C', 'X_L'):
    fig4 = S(fig4, k, k[2])

# ---------- Figure 5: transformer ----------
b = t(20, 26, 'A transformer', 'ti')
b += '<rect class="body" x="200" y="50" width="240" height="190" rx="6"/>' + '<rect x="250" y="100" width="140" height="90" rx="4" style="fill:#0f172a;stroke:#94a3b8;stroke-width:1.5"/>'
for i in range(6):
    y = 70 + i * 26
    b += '<path class="c1" d="M 186 %d q 14 -10 28 0"/>' % (y + 12) + line(186, y + 12, 214, y + 22, 'c1')
for i in range(3):
    y = 90 + i * 40
    b += '<path class="c2" d="M 426 %d q 14 -10 28 0"/>' % (y + 12) + line(426, y + 12, 454, y + 32, 'c2')
b += wire((186, 82), (120, 82)) + wire((186, 222), (120, 222)) + acsrc(110, 152, 18) + wire((110, 134), (110, 82), (120, 82)) + wire((110, 170), (110, 222), (120, 222))
b += wire((454, 102), (540, 102)) + wire((454, 202), (540, 202)) + res(540, 102, 540, 202, 'R', lx=-8)
b += t(200, 262, 'primary: N₁ turns', 'sm') + t(380, 262, 'secondary: N₂ turns', 'sm')
b += t(570, 120, 'V₂/V₁ = N₂/N₁', 'ti') + t(570, 142, 'V₁I₁ = V₂I₂', 'sm') + t(570, 158, '(ideal: no losses)', 'sm')
b += t(320, 92, 'iron core', 'sm', 'middle') + t(320, 150, 'changing flux', 'sm', 'middle') + t(320, 164, 'links both coils', 'sm', 'middle')
fig5 = fig(5, svg(720, 276, 'A transformer: two coils wound on a shared iron core, the primary connected to an AC source and the secondary to a load', b),
           'A transformer. The alternating primary current makes an alternating flux that the iron core guides through the secondary, where it induces an emf. Each turn of either coil has the same emf, so the voltages are in the ratio of the turns. A step-down transformer (N₂ &lt; N₁) lowers the voltage and raises the current.')

# ---------- numbers ----------
Vrms1 = 120.0; Vpk1 = Vrms1 * math.sqrt(2); Irms1 = 60 / Vrms1; Ipk1 = Irms1 * math.sqrt(2)
XL2 = 2 * math.pi * 60 * 0.30; XC2 = 1 / (2 * math.pi * 60 * 20e-6)
R3, L3, C3, w3, V3 = 300.0, 60e-3, 0.50e-6, 10000.0, 50.0
XL3 = w3 * L3; XC3 = 1 / (w3 * C3); Z3 = math.hypot(R3, XL3 - XC3); I3 = V3 / Z3; ph3 = math.degrees(math.atan2(XL3 - XC3, R3))
P3 = I3 ** 2 * R3; pf3 = R3 / Z3
w4 = 1 / math.sqrt(L3 * C3); I4 = V3 / R3; VL4 = I4 * w4 * L3
N5 = 10; V5 = 120.0; V52 = V5 / N5; R5 = 6.0; I52 = V52 / R5; I51 = I52 / N5; Req5 = V5 / I51

html = f'''<h4>What this chapter is for</h4>
<p>The electricity from a wall outlet is not steady. Its voltage swings sinusoidally, positive then negative, 60 times a second in North America and 50 in much of the world. This is <b>alternating current</b> (AC), and it won the early battle with direct current for one reason: with a transformer its voltage can be raised for efficient long-distance transmission and lowered again for safe use at home. This chapter gives the tools to analyse AC circuits: phasors, which turn sinusoids into arrows; reactance, the AC version of resistance for inductors and capacitors; impedance; average power; resonance; and the transformer.</p>
<p>By the end you should be able to: convert between peak and rms values; find the reactance of an inductor or capacitor and state the phase between its voltage and current; analyse a series L-R-C circuit with a phasor diagram; find the average power and power factor; locate and describe resonance; and use the turns ratio of an ideal transformer.</p>

<h4>1. Phasors and rms values</h4>
<p>An AC source produces a voltage v = V cos ωt, where V is the <b>amplitude</b> (peak value) and ω = 2πf the angular frequency. In a circuit driven by it, every current and voltage oscillates at the same ω, but not necessarily in step. To keep track of the amplitudes and the phases, we draw each one as a <b>phasor</b>: an arrow of length equal to the amplitude, rotating counter-clockwise at ω. The actual value at any instant is the projection of the arrow on the horizontal axis. Because all the phasors rotate together, the angles between them never change, and adding sinusoids becomes adding vectors.</p>
''' + fig1 + f'''
<p>Since the current averages to zero over a cycle, we need a better measure of its size. The <b>root-mean-square</b> value is the square root of the average of i², and for a sinusoid it is</p>
<div class="lb-eq">I<sub>rms</sub> = I/√2 &nbsp;&nbsp;&nbsp;&nbsp; V<sub>rms</sub> = V/√2</div>
<p>The rms value is the steady DC value that would deliver the same average power to a resistor, which is why meters and power ratings use it. “120 V AC” means 120 V rms.</p>
<div class="lb-ex"><b>Example 1 · Peak and rms</b>A household supply is 120 V rms. What is the peak voltage? A 60 W lamp runs on it: find its rms and peak current.
<p>V = √2 V<sub>rms</sub> = <b>{Vpk1:.0f} V</b>. The voltage actually swings between +{Vpk1:.0f} V and −{Vpk1:.0f} V. I<sub>rms</sub> = P/V<sub>rms</sub> = 60/120 = <b>{Irms1:.2f} A</b>, and the peak is √2 times that, <b>{Ipk1:.3f} A</b>.</p></div>

<h4>2. Resistance and reactance</h4>
<p><b>Resistor.</b> With i = I cos ωt, the voltage is v<sub>R</sub> = iR = IR cos ωt. Voltage and current are <b>in phase</b>, and V<sub>R</sub> = IR.</p>
<p><b>Inductor.</b> The voltage across an inductor is L di/dt, which is largest when the current is changing fastest, at the moments it passes through zero. With i = I cos ωt, v<sub>L</sub> = −ωLI sin ωt = ωLI cos(ωt + 90°). The voltage <b>leads</b> the current by 90°, and its amplitude is</p>
<div class="lb-eq">V<sub>L</sub> = IX<sub>L</sub> &nbsp;&nbsp;&nbsp;&nbsp; inductive reactance X<sub>L</sub> = ωL</div>
<p><b>Capacitor.</b> The capacitor’s voltage is q/C, and the charge builds up only as current flows in, so the voltage peaks a quarter cycle <i>after</i> the current. Integrating i = I cos ωt gives q = (I/ω) sin ωt, so v<sub>C</sub> = (I/ωC) cos(ωt − 90°). The voltage <b>lags</b> the current by 90°, with</p>
<div class="lb-eq">V<sub>C</sub> = IX<sub>C</sub> &nbsp;&nbsp;&nbsp;&nbsp; capacitive reactance X<sub>C</sub> = 1/ωC</div>
<p>Reactance is measured in ohms, like resistance, and plays the same part in V = IX for the amplitudes. But it depends on frequency in opposite ways. An inductor hardly opposes slow changes and strongly opposes fast ones (X<sub>L</sub> grows with ω); a capacitor blocks steady current completely but passes fast oscillations easily (X<sub>C</sub> falls with ω). That is the basis of filters: a capacitor in series lets the high frequencies (the treble) through to a small speaker, while an inductor in series sends the low frequencies (the bass) to a large one.</p>
<p>Unlike a resistor, a pure reactance uses no energy on average: it stores energy for a quarter cycle and returns it during the next.</p>
''' + fig2 + f'''
<div class="lb-ex"><b>Example 2 · Reactances at 60 Hz</b>Find the reactance of a 0.30 H inductor and of a 20 μF capacitor at 60 Hz. At what frequency would they be equal?
<p>ω = 2π(60) = 377 rad/s. X<sub>L</sub> = ωL = <b>{XL2:.0f} Ω</b>. X<sub>C</sub> = 1/ωC = 1/[(377)(20 × 10<sup>−6</sup>)] = <b>{XC2:.0f} Ω</b>. They are equal when ωL = 1/ωC, so ω = 1/√(LC) = {1 / math.sqrt(0.30 * 20e-6):.0f} rad/s, f = <b>{1 / math.sqrt(0.30 * 20e-6) / (2 * math.pi):.1f} Hz</b>. This frequency will turn out to be the resonance frequency.</p></div>

<h4>3. The L-R-C series circuit</h4>
<p>Connect R, L and C in series to an AC source. The same current flows through all three, so draw the current phasor along the horizontal axis. Then V<sub>R</sub> lies along it, V<sub>L</sub> points straight up and V<sub>C</sub> straight down. The source voltage at every instant is the sum of the three element voltages, so its phasor is the vector sum. Since V<sub>L</sub> and V<sub>C</sub> point in opposite directions they partly cancel:</p>
<div class="lb-eq">V = √[V<sub>R</sub>² + (V<sub>L</sub> − V<sub>C</sub>)²] = IZ &nbsp;&nbsp; Z = √[R² + (X<sub>L</sub> − X<sub>C</sub>)²] &nbsp;&nbsp; tan φ = (X<sub>L</sub> − X<sub>C</sub>)/R</div>
<p>The <b>impedance</b> Z is the AC circuit’s total opposition to current, V = IZ for amplitudes or rms values. The <b>phase angle</b> φ tells how far the source voltage leads the current. If X<sub>L</sub> &gt; X<sub>C</sub> the circuit is inductive and φ is positive; if X<sub>C</sub> &gt; X<sub>L</sub> it is capacitive and φ negative.</p>
''' + fig3 + f'''
<p>A surprise: the element voltages can be larger than the source voltage, because V<sub>L</sub> and V<sub>C</sub> are out of step and largely cancel. Never add the amplitudes as plain numbers; add them as phasors.</p>
<div class="lb-ex"><b>Example 3 · A series circuit</b>R = {R3:.0f} Ω, L = {L3 * 1e3:.0f} mH and C = {C3 * 1e6:.2f} μF are in series with a source of amplitude {V3:.0f} V and ω = {w3:.0f} rad/s. Find X<sub>L</sub>, X<sub>C</sub>, Z, the current amplitude, the phase angle and each element’s voltage amplitude.
<p>X<sub>L</sub> = ωL = <b>{XL3:.0f} Ω</b>; X<sub>C</sub> = 1/ωC = <b>{XC3:.0f} Ω</b>. Z = √({R3:.0f}² + {XL3 - XC3:.0f}²) = <b>{Z3:.0f} Ω</b>. I = V/Z = <b>{I3:.3f} A</b>. φ = arctan({XL3 - XC3:.0f}/{R3:.0f}) = <b>{ph3:.1f}°</b> (inductive: voltage leads). V<sub>R</sub> = IR = {I3 * R3:.0f} V, V<sub>L</sub> = {I3 * XL3:.0f} V, V<sub>C</sub> = {I3 * XC3:.0f} V. Check: √({I3 * R3:.0f}² + ({I3 * XL3:.0f} − {I3 * XC3:.0f})²) = {math.hypot(I3 * R3, I3 * (XL3 - XC3)):.0f} V ✓, even though V<sub>L</sub> alone exceeds the source amplitude.</p></div>

<h4>4. Power in AC circuits</h4>
<p>The instantaneous power delivered to a circuit is p = vi. Averaged over a cycle, inductors and capacitors contribute nothing, and only the resistance takes energy. The average power is</p>
<div class="lb-eq">P<sub>av</sub> = V<sub>rms</sub>I<sub>rms</sub> cos φ = I<sub>rms</sub>²R</div>
<p>The factor <b>cos φ = R/Z</b> is the <b>power factor</b>. In a purely resistive circuit it is 1. When current and voltage are far out of step, a large current can flow while delivering little power, and that current still heats the supply wires. Electric companies therefore ask large industrial users, whose motors are strongly inductive, to keep their power factor close to 1, often by adding capacitors.</p>
<p>In Example 3 the rms current is {I3:.3f}/√2 = {I3 / math.sqrt(2):.4f} A, so P<sub>av</sub> = I<sub>rms</sub>²R = <b>{(I3 / math.sqrt(2)) ** 2 * R3:.2f} W</b>, and the power factor is R/Z = <b>{pf3:.2f}</b>.</p>

<h4>5. Resonance</h4>
<p>Keep the source amplitude fixed and vary its frequency. At low ω the capacitor’s reactance is huge; at high ω the inductor’s is. In between, at the frequency where X<sub>L</sub> = X<sub>C</sub>, they cancel exactly, Z falls to its smallest value R, and the current is largest. This is <b>resonance</b>:</p>
<div class="lb-eq">ω₀ = 1/√(LC) &nbsp;&nbsp;&nbsp;&nbsp; at resonance: Z = R, &nbsp; I = V/R, &nbsp; φ = 0</div>
<p>It is the same frequency at which an L-C circuit oscillates on its own (Chapter 30): driving a system at its natural frequency produces the biggest response, just as pushing a swing in time builds up big swings. The smaller the resistance, the taller and narrower the peak. A radio tuner is a series or parallel L-C circuit whose capacitance you adjust so that ω₀ matches the station you want; signals at other frequencies meet a large impedance and are suppressed.</p>
''' + fig4 + f'''
<div class="lb-ex"><b>Example 4 · At resonance</b>For the circuit of Example 3, find the resonance angular frequency, the current amplitude there, and the voltage amplitude across the inductor.
<p>ω₀ = 1/√(LC) = 1/√[({L3:.3f})({C3:.1e})] = <b>{w4:.0f} rad/s</b>. At resonance Z = R, so I = V/R = {V3:.0f}/{R3:.0f} = <b>{I4:.3f} A</b>. V<sub>L</sub> = Iω₀L = ({I4:.3f})({w4:.0f})({L3:.3f}) = <b>{VL4:.0f} V</b>, larger than the {V3:.0f} V source; V<sub>C</sub> is the same size and exactly cancels it. Resonant circuits can build up dangerously high voltages across individual elements.</p></div>

<h4>6. Transformers</h4>
<p>A <b>transformer</b> is two coils, the primary (N₁ turns) and the secondary (N₂ turns), wound on a shared iron core. An alternating current in the primary makes an alternating flux, which the iron guides through the secondary. Each turn of either coil links the same changing flux, so it has the same emf, dΦ<sub>B</sub>/dt, and the voltages are in the ratio of the numbers of turns:</p>
<div class="lb-eq">V₂/V₁ = N₂/N₁ &nbsp;&nbsp;&nbsp;&nbsp; ideal (no losses): V₁I₁ = V₂I₂</div>
<p>A step-up transformer (N₂ &gt; N₁) raises the voltage and lowers the current in the same ratio, so that power is conserved. Power stations step up to hundreds of kilovolts for transmission because the line losses I²R fall as the square of the current; substations and pole transformers step down again for homes. A transformer only works with AC: a steady current makes a steady flux, which induces nothing. Real transformers lose a few per cent of the power to resistance in the windings and to eddy currents in the core, which is why the core is built of thin insulated sheets.</p>
''' + fig5 + f'''
<div class="lb-ex"><b>Example 5 · A step-down transformer</b>A transformer with turns ratio N₁ : N₂ = {N5} : 1 runs from {V5:.0f} V rms and supplies a {R5:.1f} Ω load. Find the secondary voltage and current, the primary current, and the resistance the source “sees”.
<p>V₂ = V₁N₂/N₁ = <b>{V52:.0f} V</b>. I₂ = V₂/R = <b>{I52:.1f} A</b>. Ideal: I₁ = I₂V₂/V₁ = <b>{I51:.2f} A</b>. The source sees V₁/I₁ = <b>{Req5:.0f} Ω</b> = (N₁/N₂)²R. Transformers can therefore also match a load’s resistance to a source, as in audio amplifiers.</p></div>

<h4>Common mistakes</h4>
<ul>
<li><b>Adding element voltages as numbers.</b> In AC they must be added as phasors; V ≠ V<sub>R</sub> + V<sub>L</sub> + V<sub>C</sub>.</li>
<li><b>Mixing f and ω.</b> X<sub>L</sub> = ωL = 2πfL. Using f gives answers 6.28 times too small.</li>
<li><b>Mixing rms and peak values</b> in the same equation. V = IZ works for both, as long as both sides are the same kind.</li>
<li><b>Using P = V<sub>rms</sub>I<sub>rms</sub> without the power factor.</b> Only the resistive part uses energy.</li>
<li><b>Expecting a transformer to work on DC,</b> or to increase power. It trades voltage for current.</li>
</ul>

<h4>Check yourself</h4>
<ul>
<li>What happens to the reactance of a capacitor if the frequency is tripled? Of an inductor?</li>
<li>In a series L-R-C circuit below resonance, is the circuit inductive or capacitive? Does the current lead or lag the source voltage?</li>
<li>A circuit draws 5.0 A rms at 240 V rms with a power factor of 0.80. What average power does it use?</li>
<li>Why can the voltage across the capacitor in a series circuit exceed the source voltage?</li>
<li>A doorbell transformer gives 12 V from 120 V. If its primary has 400 turns, how many are on the secondary? (40.)</li>
</ul>

<h4>Summary</h4>
<ul>
<li>Phasors: rotating arrows whose projections are the instantaneous values. I<sub>rms</sub> = I/√2, V<sub>rms</sub> = V/√2.</li>
<li>Resistor: in phase, V<sub>R</sub> = IR. Inductor: v leads by 90°, X<sub>L</sub> = ωL. Capacitor: v lags by 90°, X<sub>C</sub> = 1/ωC.</li>
<li>Series L-R-C: Z = √[R² + (X<sub>L</sub> − X<sub>C</sub>)²], V = IZ, tan φ = (X<sub>L</sub> − X<sub>C</sub>)/R.</li>
<li>Average power P<sub>av</sub> = V<sub>rms</sub>I<sub>rms</sub> cos φ = I<sub>rms</sub>²R; power factor cos φ = R/Z.</li>
<li>Resonance at ω₀ = 1/√(LC): Z = R, current largest, φ = 0. Small R gives a sharp peak.</li>
<li>Transformer: V₂/V₁ = N₂/N₁, V₁I₁ = V₂I₂ (ideal); AC only.</li>
</ul>
'''
open('ac.html', 'w', encoding='utf-8').write(html)
import re
print('ac.html', len(re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', html, flags=re.S).split()), 'words (rough)')
