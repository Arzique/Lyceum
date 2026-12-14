# builds current.html: full chapter notes for Newton Physics 2, Ch 25 (current, resistivity, resistance, emf, power, metallic conduction). Run from this folder.
from figs import *
import math

e = 1.602e-19; me = 9.11e-31

# ---------- Figure 1: drift in a wire ----------
b = t(20, 26, 'Current in a wire: slow drift on top of fast random motion', 'ti')
b += '<ellipse class="body" cx="110" cy="140" rx="34" ry="70"/>'
b += line(110, 70, 520, 70, 'ax') + line(110, 210, 520, 210, 'ax')
b += '<path class="ax" d="M 520 70 A 34 70 0 0 1 520 210"/>' + '<path class="ax" d="M 520 70 A 34 70 0 0 0 520 210" stroke-dasharray="4 3"/>'
b += t(110, 230, 'area A', 'sm', 'middle')
import random
random.seed(4)
for k in range(14):
    x, y = 165 + (k % 7) * 44 + random.random() * 14, 95 + (k // 7) * 50 + random.random() * 30
    b += circle(x, y, 4, 'dt2')
    # zig-zag random path trailing behind
    pts = [(x, y)]
    for j in range(4):
        pts.append((pts[-1][0] + 10 + random.random() * 8, pts[-1][1] + (random.random() - .5) * 22))
    b += poly(pts, 'gr')
b += arrow(300, 250, 200, 250, 'c3', '#f472b6', 8) + t(310, 254, 'electron drift v_d (very slow, ~0.1 mm/s)', 'sm')
b += arrow(200, 42, 330, 42, 'c1', '#2dd4bf', 8) + t(340, 46, 'conventional current I', 'sm')
b += t(560, 100, 'In a time dt, the charge', 'sm') + t(560, 116, 'in a length v_d dt passes:', 'sm')
b += t(560, 140, 'dQ = n|q| A v_d dt', 'ti') + t(560, 164, 'I = n|q| v_d A', 'ti') + t(560, 188, 'J = I/A = n|q| v_d', 'sm')
fig1 = fig(1, svg(720, 266, 'A cylindrical wire with free electrons drifting slowly to the left while the conventional current points right', b),
           'Free electrons in a metal race around at about 10⁶ m/s in random directions, but an electric field adds a tiny average drift, opposite to E for negative charges. Conventional current is defined as the flow of positive charge, so it points opposite to the electron drift.')

# ---------- Figure 2: resistivity vs temperature ----------
b = ''
def panel(ox, title, kind):
    s = axes(ox, 50, 180, 150, 'T', 'ρ') + t(ox + 90, 236, title, 'sm', 'middle')
    X = lambda u: ox + u * 180
    Y = lambda v: 200 - v * 150
    if kind == 'metal':
        s += curve(lambda u: 0.12 + 0.8 * u ** 2 / (u + 0.1), 0, 1, X, Y)
        s += t(ox + 20, 178, 'ρ₀ (impurities)', 'sm')
    elif kind == 'semi':
        s += curve(lambda u: min(0.95, 0.06 + 0.9 * math.exp(-4.5 * (u - 0.05))), 0.05, 1, X, Y)
    else:
        s += line(X(0), Y(0), X(0.3), Y(0), 'c1') + line(X(0.3), Y(0), X(0.3), Y(0.35), 'c1', '3 3')
        s += curve(lambda u: 0.35 + 0.6 * (u - 0.3), 0.3, 1, X, Y)
        s += t(X(0.3), Y(0) + 14, 'T_c', 'sm', 'middle')
    return s
b += panel(50, 'metal: rises roughly linearly', 'metal') + panel(290, 'semiconductor: falls fast', 'semi') + panel(530, 'superconductor: zero below T_c', 'sup')
b += t(20, 26, 'How resistivity depends on temperature', 'ti')
fig2 = fig(2, svg(740, 246, 'Three graphs of resistivity against temperature for a metal, a semiconductor and a superconductor', b),
           'Resistivity against temperature. In a metal, hotter ions vibrate more and scatter electrons more often, so ρ rises, nearly linearly over ordinary ranges: ρ(T) = ρ₀[1 + α(T − T₀)]. In a semiconductor, heat frees more charge carriers and ρ falls. A superconductor loses all resistance below its critical temperature.')
fig2 = fig2.replace('T_c', 'T<tspan baseline-shift="sub" font-size="8">c</tspan>')

# ---------- Figure 3: potential around a circuit ----------
b = t(20, 26, 'A battery with internal resistance driving a resistor', 'ti')
# circuit on left
b += wire((60, 60), (60, 90)) + res(60, 90, 60, 150, 'r', lx=-6) + wire((60, 150), (60, 170)) + batv(60, 170, 230, 'ℰ')
b += wire((60, 230), (60, 250), (250, 250), (250, 230)) + res(250, 230, 250, 80, 'R', lx=10) + wire((250, 80), (250, 60), (60, 60))
b += circle(60, 60, 3, 'dt') + t(48, 56, 'a', 'sm', 'end') + circle(60, 250, 3, 'dt') + t(48, 262, 'b', 'sm', 'end')
b += arrow(110, 48, 200, 48, 'arr', 'arrh', 7) + t(206, 52, 'I', 'ti')
# graph on right
ox, oy, w, h = 350, 60, 330, 180
b += axes(ox, oy, w, h, 'position around the loop', 'V')
pts = [(ox, oy + h), (ox + 40, oy + h), (ox + 40, oy + 30), (ox + 110, oy + 62), (ox + 140, oy + 62), (ox + 270, oy + h), (ox + w, oy + h)]
b += poly(pts, 'c1')
b += t(ox + 6, oy + 26, '+ℰ (rise in battery)', 'sm') + t(ox + 116, oy + 54, '−Ir (inside)', 'sm')
b += t(ox + 210, oy + 104, '−IR', 'sm')
b += line(ox + 140, oy + 62, ox + 300, oy + 62, 'gr', '3 3') + t(ox + 236, oy + 56, 'V_ab = ℰ − Ir', 'sm')
for x, lab in ((ox + 20, 'b'), (ox + 75, 'emf'), (ox + 125, 'r'), (ox + 140, 'a'), (ox + 205, 'R'), (ox + 300, 'b')):
    b += t(x, oy + h + 30, lab, 'sm', 'middle')
fig3 = fig(4, svg(720, 290, 'A circuit of a battery with internal resistance and an external resistor, with a graph of potential around the loop', b),
           'Going round the loop from b: the potential rises by ℰ inside the source, drops by Ir across the internal resistance, and drops by IR across the load, arriving back where it started. The terminal voltage V<sub>ab</sub> = ℰ − Ir is what a voltmeter across the battery reads while current flows.')
fig3 = fig3.replace('V_ab', 'V<tspan baseline-shift="sub" font-size="8">ab</tspan>')

# ---------- Figure 4: I-V curves ----------
b = t(20, 26, 'Ohmic and non-ohmic devices', 'ti')
def iv(ox, title, f):
    s = line(ox, 140, ox + 200, 140, 'ax') + line(ox + 100, 50, ox + 100, 230, 'ax') + t(ox + 196, 156, 'V', 'sm', 'end') + t(ox + 106, 58, 'I', 'ti')
    s += curve(f, -1, 1, lambda u: ox + 100 + 90 * u, lambda v: 140 - 85 * v)
    s += t(ox + 100, 256, title, 'sm', 'middle')
    return s
b += iv(40, 'resistor: straight line, slope 1/R', lambda u: 0.8 * u)
b += iv(270, 'diode: conducts one way only', lambda u: min(1.05, 0.004 * (math.exp(6 * u) - 1)) if u > 0 else -0.02 * (1 - math.exp(6 * u)) / 6)
b += iv(500, 'lamp filament: R grows as it heats', lambda u: 0.95 * math.tanh(1.8 * u))
fig4 = fig(3, svg(740, 270, 'Current against voltage for a resistor, a diode and a lamp filament', b),
           'Ohm’s law, V = IR with constant R, is a property of some materials (metals at steady temperature), not a law of nature. A resistor’s I–V graph is a straight line through the origin. A diode passes current only one way, and a hot filament’s resistance rises with the current, so its graph bends over.')

for k in ('v_d',):
    for name in ('fig1',):
        pass
fig1 = fig1.replace('v_d', 'v<tspan baseline-shift="sub" font-size="8">d</tspan>')

# ---------- numbers ----------
n_cu = 8.5e28; rho_cu = 1.72e-8
d1 = 1.02e-3; I1 = 1.67; A1 = math.pi * (d1 / 2) ** 2; vd1 = I1 / (n_cu * e * A1); J1 = I1 / A1
t1 = 1.0 / vd1
L2, d2 = 50.0, 0.81e-3; A2 = math.pi * (d2 / 2) ** 2; R2 = rho_cu * L2 / A2; E2 = rho_cu * (2.0 / A2)
R3_20, a3 = 35.0, 4.5e-3; R3_hot = 120.0 ** 2 / 60.0; T3 = 20 + (R3_hot / R3_20 - 1) / a3
E4, r4, R4 = 12.0, 0.50, 5.50; I4 = E4 / (R4 + r4); V4 = E4 - I4 * r4
Isc = E4 / r4
P5, V5 = 1500.0, 120.0; I5 = P5 / V5; R5 = V5 ** 2 / P5; kwh5 = P5 / 1000 * (8 / 60) * 30
tau = me / (n_cu * e ** 2 * rho_cu)

html = f'''<h4>What this chapter is for</h4>
<p>Until now, charges have mostly sat still: on capacitor plates, on conductors in equilibrium. This chapter sets them moving. An electric <b>current</b> is charge in motion, and nearly all of electrical technology is about guiding currents through circuits so that they deliver energy where it is wanted: to a motor, a heater, a phone, a light. We need three ideas: what current is at the level of the moving charges; why materials resist it (resistance, and Ohm’s law); and what keeps it flowing (a source of emf), together with the bookkeeping of energy and power.</p>
<p>By the end you should be able to: relate current to the drift velocity of charges; use resistivity to find a conductor’s resistance and its change with temperature; apply V = IR; treat a real battery as an emf in series with an internal resistance; trace the potential around a simple circuit; and compute the power delivered and dissipated by each element.</p>

<h4>1. Current</h4>
<p>The <b>current</b> through a cross-section is the rate at which charge passes it:</p>
<div class="lb-eq">I = dQ/dt &nbsp;&nbsp;&nbsp;&nbsp; 1 ampere = 1 A = 1 C/s</div>
<p>By convention the direction of current is the direction <b>positive</b> charge would flow, from high potential toward low through a resistor. In a metal the moving charges are actually electrons, which drift the other way; for almost every purpose this makes no difference, because negative charge moving left has the same effect as positive charge moving right.</p>
<p>Inside a conductor with a field E in it, the free electrons do not accelerate freely. They move at about 10<sup>6</sup> m/s in random directions, colliding constantly with the vibrating ions of the lattice. The field adds a small average velocity, the <b>drift velocity</b> v<sub>d</sub>, on top of this random motion. If there are n free charges per cubic metre, each of charge q, then in a time dt all the charges within a distance v<sub>d</sub>dt of a cross-section pass through it, giving</p>
<div class="lb-eq">I = n|q|v<sub>d</sub>A &nbsp;&nbsp;&nbsp;&nbsp; current density J = I/A = n|q|v<sub>d</sub></div>
''' + fig1 + f'''
<div class="lb-ex"><b>Example 1 · How slow is the drift?</b>A copper wire of diameter {d1 * 1e3:.2f} mm carries {I1:.2f} A. Copper has n = 8.5 × 10<sup>28</sup> free electrons per m³. Find the current density and the drift speed.
<p>A = πd²/4 = {A1:.3e} m², so J = I/A = <b>{J1 / 1e6:.2f} × 10<sup>6</sup> A/m²</b>. v<sub>d</sub> = J/n|q| = ({J1:.3e})/[(8.5 × 10<sup>28</sup>)(1.602 × 10<sup>−19</sup>)] = <b>{vd1 * 1e3:.2f} mm/s</b>. At that pace an electron would need about {t1 / 3600:.1f} hours to travel one metre. Yet a lamp lights the instant you flip the switch, because the <i>field</i> travels along the wire at nearly the speed of light and sets all the electrons drifting at once, like water in a full hose.</p></div>

<h4>2. Resistivity and resistance</h4>
<p>How much current density a field produces depends on the material. For many materials, especially metals, J is proportional to E, and we write</p>
<div class="lb-eq">ρ = E/J &nbsp;&nbsp;&nbsp;&nbsp; (resistivity, unit Ω·m) &nbsp;&nbsp;&nbsp;&nbsp; σ = 1/ρ (conductivity)</div>
<p>Good conductors have tiny resistivities: silver 1.47 × 10<sup>−8</sup> Ω·m, copper 1.72 × 10<sup>−8</sup>, aluminium 2.75 × 10<sup>−8</sup>. Insulators such as glass and rubber have resistivities 10<sup>20</sup> or more times larger, and semiconductors such as silicon lie in between. A material obeying ρ = constant is called <b>ohmic</b>.</p>
<p>Now take a uniform wire of length L and cross-section A, with a potential difference V across it. The field inside is E = V/L and J = I/A, so ρ = E/J becomes V/L = ρI/A, or</p>
<div class="lb-eq">V = IR &nbsp;&nbsp;&nbsp;&nbsp; R = ρL/A &nbsp;&nbsp;&nbsp;&nbsp; 1 ohm = 1 Ω = 1 V/A</div>
<p>The <b>resistance</b> R depends on both the material (ρ) and the shape. Doubling the length doubles R, because the charges must push through twice as much material. Doubling the area halves R, because there are twice as many parallel paths. This is why power cables are thick and why the thin filament of a lamp has a large resistance.</p>
<p><b>Temperature.</b> In a metal, the ions vibrate more as temperature rises and scatter the electrons more often, so resistivity rises. Over modest ranges the rise is close to linear,</p>
<div class="lb-eq">ρ(T) = ρ₀[1 + α(T − T₀)] &nbsp;&nbsp;&nbsp;&nbsp; and the same for R(T)</div>
<p>where α, the temperature coefficient of resistivity, is about 0.0039 per K for copper and 0.0045 per K for tungsten. Semiconductors have negative α: heating frees more carriers. Superconductors lose all resistance below a critical temperature, a purely quantum effect.</p>
''' + fig2 + f'''
<div class="lb-ex"><b>Example 2 · Resistance of a wire</b>Find the resistance of {L2:.0f} m of copper wire of diameter {d2 * 1e3:.2f} mm. What field exists in the wire when it carries 2.0 A?
<p>A = π({d2 / 2 * 1e3:.3f} × 10<sup>−3</sup>)² = {A2:.3e} m². R = ρL/A = (1.72 × 10<sup>−8</sup>)({L2:.0f})/({A2:.3e}) = <b>{R2:.2f} Ω</b>. The field is E = ρJ = ρI/A = (1.72 × 10<sup>−8</sup>)(2.0)/({A2:.3e}) = <b>{E2:.3f} V/m</b>. A small field drives a large current in a good conductor.</p></div>
<div class="lb-ex"><b>Example 3 · A hot filament</b>A lamp filament of tungsten (α = 4.5 × 10<sup>−3</sup> K<sup>−1</sup>) has resistance {R3_20:.0f} Ω at 20 °C. When the lamp runs at 60 W on 120 V, what is its resistance and roughly how hot is the filament?
<p>Running: R = V²/P = (120)²/60 = <b>{R3_hot:.0f} Ω</b>. Then R/R₀ = 1 + αΔT gives ΔT = ({R3_hot:.0f}/{R3_20:.0f} − 1)/(4.5 × 10<sup>−3</sup>) = {(R3_hot / R3_20 - 1) / a3:.0f} K, so T ≈ <b>{T3:.0f} °C</b>. The linear formula is only rough this far from room temperature (the true value is somewhat lower), but it shows why a cold lamp draws a big surge when first switched on: its resistance is about seven times smaller.</p></div>
<p><b>Ohm’s law is not universal.</b> A resistor’s I–V graph is a straight line, but many useful devices are deliberately non-ohmic. In a diode the current flows easily one way and hardly at all the other. In a lamp the resistance rises with the current because the filament heats. For such devices R = V/I still defines a resistance at each operating point, but it is not a constant.</p>
''' + fig4 + f'''

<h4>3. Electromotive force and circuits</h4>
<p>A steady current needs a closed path, and it needs something to push the charges round it. Through a resistor charge always moves from high potential to low, losing energy. To make it go round again, some device must lift it back “uphill” to high potential. That device is a source of <b>electromotive force</b>, or emf, ℰ: a battery (chemical energy), a generator (mechanical energy through induction), a solar cell (light). The emf is the work done per unit charge by the source, measured in volts; despite the name it is not a force.</p>
<p>An ideal source keeps the potential difference across its terminals equal to ℰ whatever current flows. A real source has some <b>internal resistance</b> r, so when it delivers current I the charges lose Ir inside it, and the terminal voltage is</p>
<div class="lb-eq">V<sub>ab</sub> = ℰ − Ir &nbsp;&nbsp;&nbsp;&nbsp; with a load R: &nbsp; I = ℰ/(R + r)</div>
<p>A good way to check a circuit is to trace the potential around it. Going all the way round a loop you must end where you started, so the rises (across sources, from − to +) must equal the drops (across resistances, in the direction of the current). This is the loop rule that the next chapter uses for whole networks.</p>
''' + fig3 + f'''
<p>Two limiting cases help. With no current (an <b>open circuit</b>, or a perfect voltmeter across the terminals), V<sub>ab</sub> = ℰ: this is how an emf is measured. With the terminals joined by a wire of negligible resistance (a <b>short circuit</b>), V<sub>ab</sub> = 0 and I = ℰ/r, which for a car battery can be hundreds of amperes, enough to melt the wire.</p>
<div class="lb-ex"><b>Example 4 · A battery under load</b>A {E4:.1f} V battery with internal resistance {r4:.2f} Ω is connected to a {R4:.2f} Ω resistor. Find the current, the terminal voltage, and the current if the terminals are shorted.
<p>I = ℰ/(R + r) = {E4:.1f}/{R4 + r4:.2f} = <b>{I4:.2f} A</b>. V<sub>ab</sub> = ℰ − Ir = {E4:.1f} − ({I4:.2f})({r4:.2f}) = <b>{V4:.1f} V</b>, which is also IR = ({I4:.2f})({R4:.2f}). Shorted: I = ℰ/r = <b>{Isc:.0f} A</b>.</p></div>

<h4>4. Energy and power</h4>
<p>When charge dQ moves through a circuit element from a to b, its potential energy changes by dQ·V<sub>ab</sub>. Dividing by dt, the rate at which energy is delivered to (or taken from) the element is</p>
<div class="lb-eq">P = V<sub>ab</sub>I &nbsp;&nbsp;&nbsp;&nbsp; for a resistor: &nbsp; P = I²R = V²/R</div>
<p>In a resistor that energy becomes internal energy, warming it up: this is <b>Joule heating</b>, the working principle of toasters, kettles and fuses, and the waste that heats every wire. In a source, the emf does work at the rate ℰI, of which I²r is lost inside the source and the rest, V<sub>ab</sub>I, is delivered to the outside circuit. In Example 4 the source converts {E4 * I4:.1f} W, the internal resistance wastes {I4 ** 2 * r4:.1f} W, and the load receives {I4 ** 2 * R4:.1f} W.</p>
<p>Utility companies sell energy in kilowatt-hours: 1 kWh = (1000 W)(3600 s) = 3.6 × 10<sup>6</sup> J.</p>
<div class="lb-ex"><b>Example 5 · A kettle</b>A {P5:.0f} W kettle runs on {V5:.0f} V. Find its current and resistance. If it runs 8 minutes a day for a month (30 days), how many kWh does it use?
<p>I = P/V = <b>{I5:.1f} A</b>; R = V²/P = <b>{R5:.1f} Ω</b>. Energy = (1.5 kW)(8/60 h)(30) = <b>{kwh5:.1f} kWh</b>. Note how large the current is: a household circuit rated at 15 A can run only one such appliance at a time.</p></div>

<h4>5. Why metals obey Ohm’s law</h4>
<p>A simple model explains ρ. Between collisions an electron accelerates in the field, gaining extra velocity eE/m in the field direction; at each collision its velocity is randomised and the gain is lost. If the average time between collisions is τ, the average extra velocity is v<sub>d</sub> = eEτ/m. Then J = nev<sub>d</sub> = (ne²τ/m)E, so</p>
<div class="lb-eq">ρ = m/(ne²τ)</div>
<p>which does not depend on E: Ohm’s law. For copper this gives τ = m/(ne²ρ) ≈ <b>{tau:.1e} s</b>, an extremely short time. The model also explains the temperature dependence: hotter ions scatter electrons more often, which shortens τ and raises ρ. (A full treatment needs quantum mechanics to explain why the electrons travel so far between collisions, but the classical picture captures the main idea.)</p>

<h4>Common mistakes</h4>
<ul>
<li><b>Using the diameter as the radius</b> in A = πr², or forgetting to convert mm to m. Both change R by large factors.</li>
<li><b>Assuming the terminal voltage equals the emf</b> when current flows. It is ℰ − Ir.</li>
<li><b>Using P = V²/R with the wrong V.</b> V must be the voltage across that particular resistor, not the source emf.</li>
<li><b>Thinking current gets “used up”.</b> In a single loop the current is the same at every point; it is the <i>energy</i> that is delivered along the way.</li>
<li><b>Confusing drift speed with signal speed.</b> Electrons drift at fractions of a millimetre per second; the field that drives them spreads at nearly the speed of light.</li>
</ul>

<h4>Check yourself</h4>
<ul>
<li>A wire is stretched to twice its length while keeping its volume. By what factor does its resistance change? (Four: L doubles and A halves.)</li>
<li>Two wires of the same material and length carry the same current; one has twice the diameter. Compare their drift speeds.</li>
<li>A battery’s terminal voltage drops from 9.0 V to 8.4 V when it supplies 0.30 A. What is its internal resistance?</li>
<li>Which glows brighter on the same 120 V supply, a 60 W bulb or a 100 W bulb, and which has the larger resistance?</li>
<li>Why does the resistance of a semiconductor fall when it is heated, while a metal’s rises?</li>
</ul>

<h4>Summary</h4>
<ul>
<li>Current I = dQ/dt (A = C/s) = n|q|v<sub>d</sub>A; conventional current is the direction of positive charge flow. Current density J = I/A.</li>
<li>Resistivity ρ = E/J; resistance R = ρL/A; Ohm’s law V = IR for ohmic materials. ρ = ρ₀[1 + α(T − T₀)] for metals.</li>
<li>An emf ℰ is the work per charge done by a source. Real source: V<sub>ab</sub> = ℰ − Ir; with load R, I = ℰ/(R + r); short circuit I = ℰ/r.</li>
<li>Around any loop, rises equal drops.</li>
<li>Power P = V<sub>ab</sub>I; in a resistor P = I²R = V²/R. Source converts ℰI and loses I²r. 1 kWh = 3.6 × 10<sup>6</sup> J.</li>
<li>Metals: ρ = m/(ne²τ) with τ the mean time between collisions.</li>
</ul>
'''
open('current.html', 'w', encoding='utf-8').write(html)
import re
print('current.html', len(re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', html, flags=re.S).split()), 'words (rough)')
