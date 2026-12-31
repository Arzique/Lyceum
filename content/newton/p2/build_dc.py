# builds dc.html: full chapter notes for Newton Physics 2, Ch 26 (series/parallel, Kirchhoff, meters, R-C circuits, household wiring). Run from this folder.
from figs import *
import math

def sub(s, a, b):
    return s.replace(a, a[0] + '<tspan baseline-shift="sub" font-size="8">' + b + '</tspan>')

# ---------- Figure 1: series vs parallel ----------
b = t(20, 26, 'Series', 'ti') + t(370, 26, 'Parallel', 'ti')
b += wire((40, 70), (60, 70)) + res(60, 70, 140, 70, 'R₁') + res(140, 70, 220, 70, 'R₂') + res(220, 70, 300, 70, 'R₃') + wire((300, 70), (320, 70))
b += circle(40, 70, 3, 'dt') + circle(320, 70, 3, 'dt')
b += arrow(60, 100, 120, 100, 'arr', 'arrh', 7) + t(126, 104, 'same I through each', 'sm')
b += t(40, 136, 'V = V₁ + V₂ + V₃ = I(R₁ + R₂ + R₃)', 'sm')
b += t(40, 160, 'R_eq = R₁ + R₂ + R₃', 'ti')
b += t(40, 184, 'R_eq is larger than any one resistor.', 'sm')
b += t(40, 202, 'One break stops the whole chain.', 'sm')
# parallel
b += wire((380, 120), (410, 120)) + wire((620, 120), (650, 120))
for k, (y, lab) in enumerate(((60, 'R₁'), (120, 'R₂'), (180, 'R₃'))):
    b += wire((410, 120), (410, y), (440, y)) + res(440, y, 590, y, lab) + wire((590, y), (620, y), (620, 120))
b += circle(380, 120, 3, 'dt') + circle(650, 120, 3, 'dt') + circle(410, 120, 3, 'dt') + circle(620, 120, 3, 'dt')
b += t(380, 220, 'same V across each; I = I₁ + I₂ + I₃', 'sm')
b += t(380, 242, '1/R_eq = 1/R₁ + 1/R₂ + 1/R₃', 'ti')
b += t(380, 264, 'R_eq is smaller than any one resistor.', 'sm')
fig1 = fig(1, svg(680, 278, 'Three resistors in series and three resistors in parallel, with the rules for combining them', b),
           'Series resistors share one current and their voltages add, so their resistances add. Parallel resistors share one voltage and their currents add, so their <i>conductances</i> 1/R add. Two in parallel: R<sub>eq</sub> = R₁R₂/(R₁ + R₂).')
fig1 = fig1.replace('R_eq', 'R<tspan baseline-shift="sub" font-size="8">eq</tspan>')

# ---------- Figure 2: two-loop Kirchhoff circuit ----------
E1, R1, E2, R2, R3 = 12.0, 2.0, 6.0, 4.0, 6.0
# solve: E1 = I1 R1 + (I1+I2) R3 ; E2 = I2 R2 + (I1+I2) R3
a11, a12, a21, a22 = R1 + R3, R3, R3, R2 + R3
det = a11 * a22 - a12 * a21
I1 = (E1 * a22 - a12 * E2) / det
I2 = (a11 * E2 - a21 * E1) / det
I3 = I1 + I2
b = t(20, 26, 'A network that cannot be reduced to series and parallel', 'ti')
xl, xm, xr, yt, yb = 80, 260, 440, 60, 250
b += wire((xl, yt), (xr, yt)) + wire((xl, yb), (xr, yb))
b += wire((xl, yt), (xl, 90)) + res(xl, 90, xl, 150, '2.0 Ω', lx=-12) + wire((xl, 150), (xl, 170)) + batv(xl, 170, 230, '12 V') + wire((xl, 230), (xl, yb))
b += wire((xm, yt), (xm, 110)) + res(xm, 110, xm, 200, '6.0 Ω', lx=48) + wire((xm, 200), (xm, yb))
b += wire((xr, yt), (xr, 90)) + res(xr, 90, xr, 150, '4.0 Ω', lx=-12) + wire((xr, 150), (xr, 170)) + batv(xr, 170, 230, '6 V') + wire((xr, 230), (xr, yb))
b += circle(xm, yt, 4, 'dt') + circle(xm, yb, 4, 'dt') + t(xm, yt - 10, 'junction', 'sm', 'middle')
b += arrow(xl + 14, 200, xl + 14, 160, 'arr', 'arrh', 7) + t(xl + 22, 186, 'I₁', 'ti')
b += arrow(xr - 14, 200, xr - 14, 160, 'arr', 'arrh', 7) + t(xr - 32, 186, 'I₂', 'ti')
b += arrow(xm - 16, 120, xm - 16, 170, 'arr', 'arrh', 7) + t(xm - 36, 150, 'I₃', 'ti')
# loop arrows (clockwise) in each window
b += loop_arrow(170, 155, 26, True) + t(170, 159, '1', 'ti', 'middle') + loop_arrow(350, 155, 26, False) + t(350, 159, '2', 'ti', 'middle')
b += t(505, 80, 'Junction: I₃ = I₁ + I₂', 'sm')
b += t(505, 104, 'Loop 1 (clockwise):', 'sm') + t(505, 120, '12 − 2.0 I₁ − 6.0 I₃ = 0', 'sm')
b += t(505, 144, 'Loop 2 (counter-clockwise):', 'sm') + t(505, 160, '6 − 4.0 I₂ − 6.0 I₃ = 0', 'sm')
b += t(505, 190, 'Result:', 'sm') + t(505, 206, 'I₁ = %.2f A,  I₃ = %.2f A' % (I1, I3), 'sm') + t(505, 222, 'I₂ = −%.2f A (negative!)' % abs(I2), 'sm')
fig2 = fig(2, svg(700, 266, 'A two-loop circuit with a 12 volt and a 6 volt battery and three resistors, with assumed currents and loop directions', b),
           'Kirchhoff’s rules at work. Guess a direction for each branch current, apply the junction rule at one junction, and walk each window loop adding rises and drops. Here the answer for I₂ comes out negative, which only means that current really flows <i>down</i> through the 6 V battery: the 12 V battery is charging it.')

# ---------- Figure 3: meters ----------
b = t(20, 26, 'Ammeter in series, voltmeter in parallel', 'ti')
b += wire((60, 70), (60, 80)) + batv(60, 80, 180, 'ℰ') + wire((60, 180), (60, 230), (360, 230), (360, 180))
b += res(360, 180, 360, 100, 'R', lx=10) + wire((360, 100), (360, 70), (236, 70))
b += '<circle class="ax" cx="220" cy="70" r="16"/>' + t(220, 75, 'A', 'ti', 'middle') + wire((204, 70), (60, 70))
b += wire((360, 112), (440, 112), (440, 124)) + '<circle class="ax" cx="440" cy="140" r="16"/>' + t(440, 145, 'V', 'ti', 'middle') + wire((440, 156), (440, 168), (360, 168))
b += t(150, 98, 'the current must pass through it:', 'sm', 'middle') + t(150, 112, 'resistance as SMALL as possible', 'sm', 'middle')
b += t(470, 120, 'connected across R:', 'sm') + t(470, 136, 'resistance as LARGE', 'sm') + t(470, 152, 'as possible', 'sm')
b += t(60, 262, 'A real meter disturbs the circuit slightly; a good one disturbs it very little.', 'sm')
fig3 = fig(3, svg(640, 276, 'A circuit with an ammeter in series with the resistor and a voltmeter across it', b),
           'Where the meters go. An ammeter measures the current through itself, so it is placed in the path of the current. A voltmeter measures the potential difference between its two leads, so it is connected across the element.')

# ---------- Figure 4: R-C charging and discharging ----------
b = t(20, 26, 'R-C circuit: charging (left) and discharging (right)', 'ti')
def panel(ox, f, lab1, lab2, ylab, mark):
    s = axes(ox, 60, 260, 170, 't', ylab)
    X = lambda u: ox + u / 5 * 250
    Y = lambda v: 230 - v * 150
    s += curve(f, 0, 5, X, Y)
    s += line(X(1), 230, X(1), Y(mark), 'gr', '3 3') + line(ox, Y(mark), X(1), Y(mark), 'gr', '3 3')
    s += t(X(1), 246, 'τ = RC', 'sm', 'middle') + t(X(2), 246, '2τ', 'sm', 'middle') + t(X(3), 246, '3τ', 'sm', 'middle')
    s += t(ox - 4, Y(mark) + 4, lab1, 'sm', 'end') + t(ox - 4, Y(1) + 4, lab2, 'sm', 'end')
    s += line(ox, Y(1), ox + 255, Y(1), 'gr', '5 4')
    return s
b += panel(90, lambda u: 1 - math.exp(-u), '0.63Q_f', 'Q_f', 'q', 1 - math.exp(-1))
b += t(200, 196, 'q = Q_f(1 − e^(−t/RC))', 'sm') + t(200, 212, 'i = (ℰ/R)e^(−t/RC)', 'sm')
b += panel(450, lambda u: math.exp(-u), '0.37Q₀', 'Q₀', 'q', math.exp(-1))
b += t(560, 120, 'q = Q₀e^(−t/RC)', 'sm')
fig4 = fig(4, svg(740, 262, 'Graphs of capacitor charge against time while charging toward a final value and while discharging toward zero', b),
           'Charging and discharging follow exponentials with the same time constant τ = RC. After one τ a charging capacitor has 63% of its final charge; a discharging one keeps 37%. After 5τ either process is more than 99% complete. The current in both cases decays as e<sup>−t/RC</sup>.')
fig4 = fig4.replace('Q_f', 'Q<tspan baseline-shift="sub" font-size="8">f</tspan>')

# ---------- numbers ----------
# Ex1: topic example
Rp = 6 * 3 / 9; Req = Rp + 4; I = 18 / Req; Vp = I * Rp
# Ex 3 meters
Ifs, Rc = 1.0e-3, 20.0
Rsh = Ifs * Rc / (50e-3 - Ifs); Rser = 10.0 / Ifs - Rc
# Ex 4 RC charging
R4, C4, E4 = 2.0e3, 500e-6, 9.0
tau4 = R4 * C4; Qf4 = C4 * E4; q4 = Qf4 * (1 - math.exp(-2.0 / tau4)); i04 = E4 / R4; th4 = tau4 * math.log(2)
# Ex 5 RC discharge
R5, C5, V5 = 50e3, 20e-6, 100.0
tau5 = R5 * C5; t10 = tau5 * math.log(10); U5 = 0.5 * C5 * V5 ** 2

html = f'''<h4>What this chapter is for</h4>
<p>Real circuits have many elements: lamps on a string, components on a circuit board, appliances on a household line. This chapter gives the tools for analysing any network of resistors and batteries. First come the shortcuts, series and parallel combinations. Then the general method, <b>Kirchhoff’s rules</b>, which always works. After a look at how meters measure current and voltage, we add a capacitor and meet the first circuit whose behaviour changes with time, the <b>R-C circuit</b>, which sets the timing in everything from camera flashes to heart pacemakers. A short section on household wiring closes the chapter.</p>
<p>By the end you should be able to: reduce series–parallel networks; set up and solve Kirchhoff equations with consistent signs; explain how ammeters and voltmeters are built and connected; and find the charge, current and energy in a charging or discharging R-C circuit at any time.</p>

<h4>1. Resistors in series and in parallel</h4>
<p>Resistors are in <b>series</b> when they lie one after another on a single path with no junction between them. The same current I passes through each, and the voltages add: V = IR₁ + IR₂ + … So the combination behaves as a single resistor</p>
<div class="lb-eq">R<sub>eq</sub> = R₁ + R₂ + R₃ + … &nbsp;&nbsp;&nbsp;&nbsp; (series)</div>
<p>Resistors are in <b>parallel</b> when each one is connected between the same two points. They all have the same voltage V across them, and the currents add: I = V/R₁ + V/R₂ + … So</p>
<div class="lb-eq">1/R<sub>eq</sub> = 1/R₁ + 1/R₂ + 1/R₃ + … &nbsp;&nbsp;&nbsp;&nbsp; (parallel; for two: R<sub>eq</sub> = R₁R₂/(R₁ + R₂))</div>
<p>Two quick checks catch most errors: a series combination is always larger than its largest member, and a parallel combination is always smaller than its smallest member. Adding a resistor in parallel always <i>lowers</i> the total resistance, because it opens another path.</p>
''' + fig1 + f'''
<div class="lb-ex"><b>Example 1 · Reducing a network</b>A 6.0 Ω and a 3.0 Ω resistor are in parallel, and the pair is in series with a 4.0 Ω resistor across an 18 V battery of negligible internal resistance. Find the current in each resistor.
<p>Parallel pair: R = (6.0)(3.0)/(6.0 + 3.0) = {Rp:.1f} Ω. Total: R<sub>eq</sub> = {Rp:.1f} + 4.0 = {Req:.1f} Ω, so the battery current is I = 18/{Req:.1f} = <b>{I:.1f} A</b>, which flows through the 4.0 Ω resistor. The voltage across the pair is ({I:.1f})({Rp:.1f}) = {Vp:.1f} V, so I₆ = {Vp:.1f}/6.0 = <b>{Vp / 6:.1f} A</b> and I₃ = {Vp:.1f}/3.0 = <b>{Vp / 3:.1f} A</b>. Check: {Vp / 6:.1f} + {Vp / 3:.1f} = {I:.1f} A. The smaller resistor takes the larger share, always.</p></div>

<h4>2. Kirchhoff’s rules</h4>
<p>Many networks cannot be reduced by series and parallel steps, for example a circuit with batteries in more than one branch. For these, two rules are enough. A <b>junction</b> is a point where three or more wires meet; a <b>loop</b> is any closed path.</p>
<div class="lb-eq">Junction rule: ΣI = 0 at every junction (current in = current out)<br>Loop rule: ΣV = 0 around every closed loop</div>
<p>The junction rule is conservation of charge: charge cannot pile up at a point in a steady circuit. The loop rule is conservation of energy: a charge carried round a closed loop ends up at the same potential it started from.</p>
<p><b>The method, step by step.</b></p>
<ol>
<li>Label a current in every branch, and guess its direction. Do not worry about guessing wrong.</li>
<li>Apply the junction rule at all junctions but one (the last one gives nothing new).</li>
<li>Choose enough loops that every element is in at least one (the “windows” of the circuit work well), and pick a direction to walk each one.</li>
<li>Walk each loop and add up the changes in potential. Crossing a resistor <i>in</i> the direction of its assumed current: −IR. Against it: +IR. Crossing a source from − to +: +ℰ. From + to −: −ℰ. Set the total to zero.</li>
<li>Solve the equations. A negative current means the real current flows opposite to your arrow; its size is still right, and you should keep the minus sign when substituting into other equations.</li>
</ol>
''' + fig2 + f'''
<div class="lb-ex"><b>Example 2 · Solving the two-loop circuit</b>Find all three currents in Figure 2 and the power of each battery.
<p>The junction rule gives I₃ = I₁ + I₂. Loop 1 runs clockwise round the left window, starting at the bottom left corner. Going up the left branch we cross the 12 V battery from − to + (+12) and then the 2.0 Ω resistor in the direction of I₁ (−2.0I₁); coming down the middle branch we cross the 6.0 Ω resistor with I₃ (−6.0I₃). So 12 − 2.0I₁ − 6.0I₃ = 0. Loop 2 runs counter-clockwise round the right window, so it too goes up the outer branch and down the middle: 6 − 4.0I₂ − 6.0I₃ = 0.</p>
<p>Substituting I₃ = I₁ + I₂: 8.0I₁ + 6.0I₂ = 12 and 6.0I₁ + 10.0I₂ = 6. Solving: <b>I₁ = {I1:.2f} A</b>, <b>I₂ = −{abs(I2):.3f} A</b>, <b>I₃ = {I3:.2f} A</b>. The negative I₂ means the current in the right branch flows <i>down</i>, into the + terminal of the 6 V battery. So the 12 V battery delivers ℰI = (12)({I1:.2f}) = {12 * I1:.1f} W, while the 6 V battery <i>absorbs</i> (6)({-I2:.3f}) = {6 * -I2:.2f} W: it is being charged. Check with energy: the resistors dissipate {I1 ** 2 * R1:.2f} + {I2 ** 2 * R2:.2f} + {I3 ** 2 * R3:.2f} = {I1 ** 2 * R1 + I2 ** 2 * R2 + I3 ** 2 * R3:.1f} W, and {12 * I1:.1f} − {6 * -I2:.2f} = {12 * I1 + 6 * I2:.1f} W. ✓</p></div>
<p>A tidy habit: always finish with an energy check like this one. The power delivered by sources must equal the power dissipated in resistors plus the power absorbed by any batteries being charged.</p>

<h4>3. Measuring current and voltage</h4>
<p>An <b>ammeter</b> measures the current through itself, so it must be placed in series in the branch whose current you want. To disturb the circuit as little as possible it must have a very small resistance. A <b>voltmeter</b> measures the potential difference between its terminals, so it is connected in parallel across the element. It must have a very large resistance, so that it draws almost no current. Connecting an ammeter in parallel by mistake places a near-short across the element, which can blow the meter’s fuse.</p>
<p>The classic analog meter is built around a <b>galvanometer</b>: a coil in a magnetic field whose needle deflects in proportion to the current (Chapter 27 explains the torque). It might reach full scale at 1 mA with a coil resistance of 20 Ω. To make an ammeter with a larger range, a small <b>shunt</b> resistance is placed in parallel to carry most of the current. To make a voltmeter, a large resistance is placed in series so that the full-scale current corresponds to the desired voltage. Modern digital meters work differently inside, but the rules for connecting them are the same, and a typical digital voltmeter has a resistance of about 10 MΩ.</p>
''' + fig3 + f'''
<div class="lb-ex"><b>Example 3 · Building meters</b>A galvanometer has coil resistance {Rc:.0f} Ω and reads full scale at {Ifs * 1e3:.1f} mA. What shunt makes it a 0–50 mA ammeter? What series resistance makes it a 0–10 V voltmeter?
<p>Ammeter: at full scale 1.0 mA flows in the coil and 49 mA in the shunt, with the same voltage across both: R<sub>sh</sub> = (1.0 mA)({Rc:.0f} Ω)/(49 mA) = <b>{Rsh:.3f} Ω</b>. Voltmeter: total resistance at full scale must be 10 V/1.0 mA = 10 000 Ω, so R<sub>s</sub> = 10 000 − {Rc:.0f} = <b>{Rser:.0f} Ω</b>.</p></div>

<h4>4. R-C circuits</h4>
<p>Now put a capacitor C in series with a resistor R and a battery ℰ, with a switch. The capacitor starts uncharged. When the switch closes, there is no voltage across C at first, so the whole emf appears across R and the current jumps to ℰ/R: at that instant an uncharged capacitor behaves like a plain wire. As charge builds up, the capacitor’s voltage q/C grows and opposes the battery, so the current falls. The loop rule at any moment reads</p>
<div class="lb-eq">ℰ − iR − q/C = 0, &nbsp; with i = dq/dt</div>
<p>This is a differential equation, and its solution is an exponential approach to the final charge Q<sub>f</sub> = Cℰ:</p>
<div class="lb-eq">charging: &nbsp; q = Cℰ(1 − e<sup>−t/RC</sup>), &nbsp;&nbsp; i = (ℰ/R)e<sup>−t/RC</sup></div>
<p>The product <b>τ = RC</b> is the <b>time constant</b>; with R in ohms and C in farads it comes out in seconds. A large resistance slows the flow of charge, and a large capacitance needs more charge, so both make the process slower. After one time constant q has reached 1 − 1/e ≈ 63% of its final value; after 5τ it is above 99%. Once fully charged, no current flows: a charged capacitor in a steady DC circuit acts like a break in the wire.</p>
<p>To discharge, remove the battery and connect the charged capacitor (charge Q₀) across R. Now the loop rule gives iR + q/C = 0, and</p>
<div class="lb-eq">discharging: &nbsp; q = Q₀e<sup>−t/RC</sup>, &nbsp;&nbsp; i = −(Q₀/RC)e<sup>−t/RC</sup></div>
<p>The minus sign says the current flows the opposite way to the charging current. After one time constant 37% of the charge remains.</p>
''' + fig4 + f'''
<p><b>Energy.</b> During charging the battery does work Q<sub>f</sub>ℰ = Cℰ². The capacitor ends up storing only ½Cℰ². The other half is dissipated in the resistor, <i>whatever the value of R</i>: a smaller R just makes the same heat appear faster.</p>
<div class="lb-ex"><b>Example 4 · Charging</b>A {R4 / 1e3:.1f} kΩ resistor and an uncharged {C4 * 1e6:.0f} μF capacitor are connected in series to a {E4:.1f} V battery. Find τ, the initial current, the final charge, the charge after 2.0 s, and the time to reach half the final charge.
<p>τ = RC = ({R4:.0f})({C4:.1e}) = <b>{tau4:.1f} s</b>. i₀ = ℰ/R = <b>{i04 * 1e3:.1f} mA</b>. Q<sub>f</sub> = Cℰ = <b>{Qf4 * 1e3:.1f} mC</b>. At 2.0 s: q = {Qf4 * 1e3:.1f}(1 − e<sup>−2.0</sup>) = <b>{q4 * 1e3:.2f} mC</b>. Half charge: 1 − e<sup>−t/τ</sup> = ½ gives t = τ ln 2 = <b>{th4:.2f} s</b>.</p></div>
<div class="lb-ex"><b>Example 5 · Discharging</b>A {C5 * 1e6:.0f} μF capacitor charged to {V5:.0f} V discharges through {R5 / 1e3:.0f} kΩ. How long until its voltage is 10 V, and how much energy has the resistor received by then?
<p>τ = ({R5:.0f})({C5:.1e}) = {tau5:.1f} s. V = V₀e<sup>−t/τ</sup> = 10 gives t = τ ln(100/10) = <b>{t10:.2f} s</b>. Energy at start ½CV² = {U5:.3f} J; at 10 V it is {0.5 * C5 * 100:.4f} J; so the resistor has received <b>{U5 - 0.5 * C5 * 100:.3f} J</b> (99% of the energy is gone when 10% of the voltage remains, because U ∝ V²).</p></div>

<h4>5. Power distribution in the home</h4>
<p>Household outlets are wired in <b>parallel</b> across the supply (about 120 V in North America, 230 V in much of the world), so every appliance gets the full voltage and can be switched on and off independently. Each added appliance draws more current from the line. To stop the wires overheating, each circuit is protected by a <b>fuse</b> or <b>circuit breaker</b> that opens if the current exceeds a rating such as 15 or 20 A. Three-prong plugs add a <b>ground</b> wire connected to the metal case of an appliance: if a fault connects the live wire to the case, a large current flows to ground and trips the breaker instead of flowing through a person. Ground-fault interrupters in kitchens and bathrooms go further, comparing the current in the live and neutral wires and cutting the power within milliseconds if they differ by a few milliamperes.</p>

<h4>Common mistakes</h4>
<ul>
<li><b>Calling resistors “in series” when a junction lies between them.</b> Series means the same current, with nowhere else for it to go.</li>
<li><b>Changing sign conventions halfway round a loop.</b> Decide the walking direction first and apply the same rules to every element.</li>
<li><b>Dropping the minus sign</b> of a current that came out negative before using it in the next equation.</li>
<li><b>τ = R/C, or μF left as μF.</b> τ = RC with C in farads.</li>
<li><b>Treating an uncharged capacitor as an open circuit at t = 0.</b> It is the fully charged capacitor that blocks steady current; at the first instant it acts like a wire.</li>
</ul>

<h4>Check yourself</h4>
<ul>
<li>Three identical 12 Ω resistors: what are the four different equivalent resistances you can make using all three? (36, 4, 18 and 8 Ω.)</li>
<li>Adding a bulb in parallel to a string of household lamps: does the total current from the supply go up or down?</li>
<li>A voltmeter with resistance 10 kΩ is used across a 10 kΩ resistor in a circuit. Why will it read low?</li>
<li>In an R-C circuit, what is the current through R after a very long time while charging, and what is the voltage across C?</li>
<li>Doubling R in an R-C charging circuit changes which of these: the final charge, the initial current, the time constant?</li>
</ul>

<h4>Summary</h4>
<ul>
<li>Series: same current, R<sub>eq</sub> = ΣR. Parallel: same voltage, 1/R<sub>eq</sub> = Σ1/R.</li>
<li>Kirchhoff: ΣI = 0 at a junction (charge), ΣV = 0 round a loop (energy). Resistor with the current −IR, source − to + gives +ℰ. A negative answer means the other direction.</li>
<li>Ammeter: in series, tiny resistance (galvanometer with a shunt). Voltmeter: in parallel, huge resistance (galvanometer with a series resistor).</li>
<li>R-C: τ = RC. Charging q = Cℰ(1 − e<sup>−t/RC</sup>), discharging q = Q₀e<sup>−t/RC</sup>; i decays as e<sup>−t/RC</sup>. 63% / 37% after one τ.</li>
<li>Half the energy supplied while charging a capacitor through a resistor is lost as heat.</li>
<li>Household circuits are parallel, protected by fuses or breakers, with a ground wire for safety.</li>
</ul>
'''
open('dc.html', 'w', encoding='utf-8').write(html)
import re
print('dc.html', len(re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', html, flags=re.S).split()), 'words (rough)')
