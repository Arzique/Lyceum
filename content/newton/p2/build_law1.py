# builds law1.html: full chapter notes for Newton Physics 2, Ch 19 (the first law of thermodynamics). Run from this folder.
import math
from figs import *

# ---------- Figure 1: sign conventions with a piston ----------
b = line(120, 40, 120, 220, 'ax') + line(260, 40, 260, 220, 'ax') + line(120, 220, 260, 220, 'ax')
b += rect(121, 110, 138, 109, 'fl', 0) + rect(118, 96, 144, 14, 'body', 2) + line(190, 96, 190, 60, 'ax')
b += t(190, 170, 'gas', 'sm', 'middle') + t(190, 186, 'U, p, V, T', 'sm', 'middle')
b += arrow(290, 120, 290, 62, 'c2', 'dt2') + t(300, 84, 'piston moves out', 'sm') + t(300, 100, 'gas does work: W &gt; 0', 'sm')
for x in (150, 190, 230):
    b += arrow(x, 262, x, 228, 'c3', '#f472b6')
b += t(190, 278, 'heat flows in: Q &gt; 0', 'sm', 'middle')
b += t(470, 90, 'ΔU = Q − W', 'ti') + t(470, 120, 'Q &lt; 0: heat leaves the gas', 'sm') + t(470, 140, 'W &lt; 0: the gas is compressed', 'sm')
b += t(470, 160, '(work is done on it)', 'sm') + t(470, 190, 'ΔU depends only on the', 'sm') + t(470, 206, 'start and end states', 'sm')
fig1 = fig(1, svg(700, 290, 'A gas in a cylinder with a piston, showing the signs of heat and work', b),
           'The sign conventions used in this chapter. Q is heat added <i>to</i> the system; W is work done <i>by</i> the system. A gas that is heated and pushes its piston out has Q &gt; 0 and W &gt; 0.')

# ---------- Figure 2: work as area, expansion and compression ----------
def panel(ox, forward):
    oy, w, h = 30, 250, 190
    X = lambda V: ox + w * V / 10.0
    Y = lambda p: oy + h - h * p / 10.0
    f = lambda V: 16.0 / V
    pts = [(X(2 + 6 * i / 60), Y(f(2 + 6 * i / 60))) for i in range(61)]
    s = polygon(pts + [(X(8), Y(0)), (X(2), Y(0))], 'fl') + axes(ox, oy, w, h, 'V', 'p') + poly(pts, 'c1')
    s += line(X(2), Y(f(2)), X(2), Y(0), 'gr', '3 3') + line(X(8), Y(f(8)), X(8), Y(0), 'gr', '3 3')
    s += t(X(2), oy + h + 16, 'V₁', 'sm', 'middle') + t(X(8), oy + h + 16, 'V₂', 'sm', 'middle')
    s += circle(X(2), Y(f(2)), 4, 'dt') + circle(X(8), Y(f(8)), 4, 'dt') + t(X(2) + 8, Y(f(2)) - 4, '1', 'sm') + t(X(8) + 4, Y(f(8)) - 8, '2', 'sm')
    if forward:
        s += arrow(X(4.4), Y(f(4.4)), X(5), Y(f(5)), 'c1', 'dt', 11) + t(X(5), Y(1.1), 'W = area &gt; 0', 'sm', 'middle')
        s += t(ox + w / 2, oy + 4, 'expansion 1 → 2', 'sm', 'middle')
    else:
        s += arrow(X(5), Y(f(5)), X(4.4), Y(f(4.4)), 'c1', 'dt', 11) + t(X(5), Y(1.1), 'W = −area &lt; 0', 'sm', 'middle')
        s += t(ox + w / 2, oy + 4, 'compression 2 → 1', 'sm', 'middle')
    return s
b = panel(60, True) + panel(390, False)
fig2 = fig(2, svg(700, 260, 'Work done by a gas as the area under its path on a pressure against volume diagram', b),
           'Work is the area under the path on a pV diagram. Left: the gas expands, so W is positive. Right: the same path run backwards compresses the gas, so W is negative with the same size.')

# ---------- Figure 3: different paths between the same two states ----------
ox, oy, w, h = 80, 30, 460, 210
X = lambda V: ox + w * V / 10.0
Y = lambda p: oy + h - h * p / 10.0
b = axes(ox, oy, w, h, 'V', 'p')
s1, s2, a, c = (2, 8), (8, 2), (8, 8), (2, 2)
b += poly([(X(s1[0]), Y(s1[1])), (X(a[0]), Y(a[1])), (X(s2[0]), Y(s2[1]))], 'c3')
b += poly([(X(s1[0]), Y(s1[1])), (X(c[0]), Y(c[1])), (X(s2[0]), Y(s2[1]))], 'c2')
b += curve(lambda V: 16.0 / V, 2, 8, X, Y, 60, 'c1')
b += arrow(X(4.6), Y(8), X(5.2), Y(8), 'c3', '#f472b6') + arrow(X(8), Y(5.4), X(8), Y(4.6), 'c3', '#f472b6')
b += arrow(X(2), Y(5.4), X(2), Y(4.6), 'c2', 'dt') + arrow(X(4.6), Y(2), X(5.2), Y(2), 'c2', 'dt')
for P, lab, dx, dy in ((s1, '1', -16, -4), (s2, '2', 8, 14), (a, 'a', 8, -6), (c, 'b', -16, 14)):
    b += circle(X(P[0]), Y(P[1]), 4, 'dt') + t(X(P[0]) + dx, Y(P[1]) + dy, lab, 'sm')
b += t(X(5), Y(8) - 10, 'path 1a2: W = p₁(V₂ − V₁), largest', 'sm', 'middle')
b += t(X(5), Y(2) + 18, 'path 1b2: W = p₂(V₂ − V₁), smallest', 'sm', 'middle')
b += t(X(4.5) + 6, Y(16 / 4.5) - 8, 'isotherm: in between', 'sm')
fig3 = fig(3, svg(620, 280, 'Three different paths between the same two states on a pV diagram', b),
           'Three paths from state 1 to state 2. Each one encloses a different area under it, so each does a different amount of work. ΔU is the same for all three, so Q = ΔU + W differs too: heat and work depend on the path, internal energy does not.')

# ---------- Figure 4: the four standard processes from one state ----------
ox, oy, w, h = 70, 30, 470, 220
X = lambda V: ox + w * V / 10.0
Y = lambda p: oy + h - h * p / 10.0
A = (4, 5)
b = axes(ox, oy, w, h, 'V', 'p')
b += curve(lambda V: 20.0 / V, 2.05, 9.5, X, Y, 80, 'c1') + curve(lambda V: 5 * (4.0 / V) ** 1.4, 2.6, 9.5, X, Y, 80, 'c3')
b += arrow(X(4), Y(5), X(8.6), Y(5), 'c2', 'dt2') + arrow(X(4), Y(5), X(4), Y(9.2), 'c2', 'dt2')
b += circle(X(4), Y(5), 5, 'dt') + t(X(4) - 18, Y(5) + 16, 'A', 'ti')
b += t(X(8.7), Y(5) + 4, 'isobaric', 'sm') + t(X(4) + 8, Y(9.2) + 4, 'isochoric', 'sm')
b += t(X(9.5) + 6, Y(20 / 9.5) + 4, 'isothermal', 'sm') + t(X(9.5) + 6, Y(5 * (4 / 9.5) ** 1.4) + 8, 'adiabatic', 'sm')
b += t(X(2.25), Y(9.7), 'adiabat is steeper', 'sm')
fig4 = fig(5, svg(660, 280, 'Isobaric, isochoric, isothermal and adiabatic processes starting from one state', b),
           'The four standard processes for an ideal gas, all starting at state A. Isobaric: constant p (horizontal). Isochoric: constant V (vertical). Isothermal: pV constant. Adiabatic: no heat, pV<sup>γ</sup> constant, so it falls more steeply than the isotherm and the gas cools as it expands.')

# ---------- Figure 5: a cycle ----------
ox, oy, w, h = 80, 30, 460, 210
X = lambda V: ox + w * V / 10.0
Y = lambda p: oy + h - h * p / 10.0
top = [(X(2 + 6 * i / 40), Y(8 - 2.5 * (i / 40) ** 1.3)) for i in range(41)]
bot = [(X(8 - 6 * i / 40), Y(2.5 + 0.6 * math.sin(math.pi * i / 40))) for i in range(41)]
b = polygon(top + [(X(8), Y(5.5)), (X(8), Y(2.5))] + bot + [(X(2), Y(2.5))], 'fl')
b += axes(ox, oy, w, h, 'V', 'p') + poly(top, 'c1') + line(X(8), Y(5.5), X(8), Y(2.5), 'c1') + poly(bot, 'c1') + line(X(2), Y(2.5), X(2), Y(8), 'c1')
b += arrow(X(4.6), Y(8 - 2.5 * (0.43) ** 1.3), X(5.2), Y(8 - 2.5 * (0.53) ** 1.3), 'c1', 'dt', 11)
b += arrow(X(8), Y(4.4), X(8), Y(3.6), 'c1', 'dt', 11) + arrow(X(5.3), Y(2.5 + 0.6 * math.sin(math.pi * 0.45)), X(4.7), Y(2.5 + 0.6 * math.sin(math.pi * 0.55)), 'c1', 'dt', 11)
b += arrow(X(2), Y(4.4), X(2), Y(5.2), 'c1', 'dt', 11)
b += t(X(5), Y(5.0), 'W_net = enclosed area', 'sm', 'middle') + t(X(5), Y(5.0) + 16, 'clockwise: W_net &gt; 0', 'sm', 'middle')
b += t(X(8.3), Y(8), 'one full cycle:', 'sm') + t(X(8.3), Y(8) + 16, 'ΔU = 0, Q = W', 'sm')
fig5 = fig(4, svg(660, 280, 'A cyclic process on a pV diagram with the enclosed area shaded', b),
           'A cyclic process. The gas returns to its starting state, so ΔU = 0 and the net heat in equals the net work out. The net work is the area enclosed by the loop: positive when the loop runs clockwise (an engine), negative when it runs counterclockwise (a refrigerator).')

html = '''<h4>What this chapter is for</h4>
<p>Chapters 17 and 18 gave you temperature, heat and the molecular picture of a gas. This chapter adds work, and ties all three together with one law: energy is conserved. For a gas in a cylinder that statement is the <b>first law of thermodynamics</b>, ΔU = Q − W. It is the bookkeeping rule behind every engine, refrigerator and compressor, and it sets up Chapter 20, where you will learn why no engine can turn all of its heat into work.</p>
<p>By the end you should be able to: compute the work a gas does from a pV diagram or a formula; apply ΔU = Q − W with correct signs; analyze isobaric, isochoric, isothermal and adiabatic processes for an ideal gas; use C<sub>V</sub>, C<sub>p</sub> and γ; and handle cycles.</p>

<h4>1. Systems, surroundings and signs</h4>
<p>A <b>thermodynamic system</b> is whatever you choose to study: usually a gas in a cylinder, sometimes a block of metal or a cup of water. Everything else is the <b>surroundings</b>. Energy crosses the boundary between them in two ways. <b>Heat</b> Q flows because of a temperature difference. <b>Work</b> W is done when the boundary moves against a force, for example when a gas pushes a piston.</p>
<p>The two quantities need a sign convention, and the one used here (and in most physics books) is:</p>
<ul>
<li>Q is positive when heat flows <i>into</i> the system, negative when it flows out.</li>
<li>W is positive when the system does work <i>on</i> its surroundings (the gas expands), negative when the surroundings do work on the system (the gas is compressed).</li>
</ul>
''' + fig1 + '''
<p>Some chemistry and engineering books define W as the work done <i>on</i> the system and write ΔU = Q + W. It is the same physics with the opposite sign on W. Whatever book you are reading, decide which convention is in use before you plug anything in.</p>

<h4>2. Work done when the volume changes</h4>
<p>Picture a gas pushing a piston of area A outward by a small distance dx. The force on the piston is pA, so the work the gas does is dW = pA dx. But A dx is the small change in volume dV, so</p>
<div class="lb-eq">dW = p dV &nbsp;&nbsp;&nbsp;&nbsp; W = ∫<sub>V₁</sub><sup>V₂</sup> p dV</div>
<p>This holds for any shape of container, not just a cylinder, because only the volume swept out matters. On a graph of p against V, that integral is the <b>area under the path</b>. When the gas expands (V increases) the work is positive; when it is compressed the work is negative; when the volume does not change, no work is done, however much the pressure changes.</p>
''' + fig2 + '''
<p>Three cases come up again and again:</p>
<ul>
<li><b>Constant pressure</b>: the path is a horizontal line and W = p(V₂ − V₁).</li>
<li><b>Constant volume</b>: the path is vertical and W = 0.</li>
<li><b>Ideal gas at constant temperature</b>: p = nRT/V, so W = nRT ∫dV/V = nRT ln(V₂/V₁). Since pV is the same at both ends, this is also p₁V₁ ln(V₂/V₁).</li>
</ul>
<p>Units: with p in pascals and V in cubic meters, W comes out in joules. If a graph is in kPa and liters, the product kPa·L is exactly 1 J, which is handy. If it is in atm and liters, multiply by 101.3 J per L·atm.</p>

<h4>3. The path matters</h4>
<p>A state of a gas is a point on the pV diagram. To get from one state to another the gas can follow many different paths, and the area under each path is different. So <b>the work depends on the path</b>, not only on the starting and ending states. The same turns out to be true of heat: you can take a gas from one state to another by heating it a lot and letting it expand a lot, or heating it a little and letting it expand a little.</p>
''' + fig3 + '''
<p>That is why we never speak of the &quot;heat in a gas&quot; or the &quot;work in a gas.&quot; Heat and work are energy <i>in transit</i>. What a gas does contain is internal energy, which brings us to the first law.</p>

<h4>4. Internal energy and the first law</h4>
<p>The <b>internal energy</b> U of a system is the total kinetic and potential energy of all of its molecules, measured in the frame where the system as a whole is at rest. You cannot easily compute U itself, but you can track how it changes. Energy is conserved, so the change in internal energy is the energy that came in as heat minus the energy that left as work:</p>
<div class="lb-eq">ΔU = Q − W &nbsp;&nbsp;&nbsp;&nbsp; (small steps: dU = dQ − dW)</div>
<p>This is the first law of thermodynamics. The striking experimental fact behind it is that while Q and W separately depend on the path, their difference Q − W does not. Every path between the same two states gives the same ΔU. That makes U a <b>state function</b>, like p, V and T: its value is fixed by the state alone.</p>
<p>Two special situations are worth naming:</p>
<ul>
<li><b>Isolated system</b>: no heat and no work cross the boundary, so ΔU = 0. The internal energy of an isolated system is constant.</li>
<li><b>Cyclic process</b>: the system returns to its starting state, so ΔU = 0 and Q = W. The net heat taken in during a cycle equals the net work done. On a pV diagram, the net work is the area enclosed by the loop.</li>
</ul>
''' + fig5 + '''

<h4>5. Four kinds of processes</h4>
<p>Most textbook problems are built from a few idealized processes, each defined by holding one thing fixed:</p>
<ul>
<li><b>Adiabatic</b>: no heat transfer, Q = 0, so ΔU = −W. Fast processes, or processes in well-insulated containers, are close to adiabatic. When a gas expands adiabatically it does work at the expense of its internal energy and cools; when it is compressed adiabatically it heats up. That is how a diesel engine ignites its fuel without a spark.</li>
<li><b>Isochoric</b>: constant volume, W = 0, so ΔU = Q. All the heat goes into internal energy.</li>
<li><b>Isobaric</b>: constant pressure, W = p(V₂ − V₁). Heat goes partly into internal energy and partly into work.</li>
<li><b>Isothermal</b>: constant temperature. For an ideal gas this also means ΔU = 0, so Q = W: every joule of heat that flows in leaves again as work.</li>
</ul>
''' + fig4 + '''
<p>&quot;Isothermal&quot; and &quot;adiabatic&quot; are easy to mix up. Isothermal means T stays the same, which usually requires heat to flow. Adiabatic means no heat flows, which usually makes T change. The two are almost opposites.</p>

<h4>6. The internal energy of an ideal gas</h4>
<p>For an ideal gas, U depends only on temperature. The evidence is an experiment called <b>free expansion</b>: a gas in an insulated box is allowed to rush into an evacuated second chamber. No heat flows (insulated) and no work is done (nothing pushes back), so ΔU = 0. For a gas at low density the temperature is found not to change either, even though the volume and pressure have changed. So U cannot depend on V or p; it depends on T alone.</p>
<p>The molecular picture of Chapter 18 agrees: an ideal gas has no forces between molecules, so its internal energy is purely kinetic, and kinetic energy is set by temperature. (A real gas cools slightly in a free expansion, because its molecules attract each other and must do work against that attraction as they spread out.)</p>
<p>This has a big practical consequence. Heat an ideal gas at constant volume and ΔU = Q = nC<sub>V</sub>ΔT. Since U depends only on T, <b>ΔU = nC<sub>V</sub>ΔT for every process</b> between the same two temperatures, whatever the path. You will use that line in nearly every problem.</p>

<h4>7. Heat capacities of an ideal gas</h4>
<p>It takes more heat to raise the temperature of a gas at constant pressure than at constant volume, because at constant pressure the gas also expands and does work. The difference follows from the first law. For a temperature rise dT:</p>
<ul>
<li>Constant volume: dQ = nC<sub>V</sub> dT, and dW = 0.</li>
<li>Constant pressure: dQ = nC<sub>p</sub> dT, and dW = p dV = nR dT (from pV = nRT with p fixed).</li>
</ul>
<p>The change in internal energy is nC<sub>V</sub> dT in both cases. Putting that into dU = dQ − dW for the constant-pressure case gives nC<sub>V</sub> dT = nC<sub>p</sub> dT − nR dT, so</p>
<div class="lb-eq">C<sub>p</sub> = C<sub>V</sub> + R &nbsp;&nbsp;&nbsp;&nbsp; γ = C<sub>p</sub>/C<sub>V</sub></div>
<p>With the equipartition results from Chapter 18: a monatomic gas has C<sub>V</sub> = (3/2)R = 12.47 J/mol·K, C<sub>p</sub> = (5/2)R = 20.79 J/mol·K and γ = 5/3 = 1.67. A diatomic gas near room temperature has C<sub>V</sub> = (5/2)R = 20.79 J/mol·K, C<sub>p</sub> = (7/2)R = 29.10 J/mol·K and γ = 7/5 = 1.40. Air is mostly diatomic, so γ = 1.40 for air.</p>
<p>The ratio γ appears in the speed of sound and, most importantly here, in adiabatic processes.</p>

<h4>8. Adiabatic processes for an ideal gas</h4>
<p>In an adiabatic process dQ = 0, so dU = −dW, which for an ideal gas reads nC<sub>V</sub> dT = −p dV. Replace p with nRT/V and divide by nC<sub>V</sub>T:</p>
<div class="lb-eq">dT/T + (R/C<sub>V</sub>) dV/V = 0</div>
<p>Now R/C<sub>V</sub> = (C<sub>p</sub> − C<sub>V</sub>)/C<sub>V</sub> = γ − 1. Integrating gives ln T + (γ − 1) ln V = constant, or</p>
<div class="lb-eq">TV<sup>γ−1</sup> = constant &nbsp;&nbsp;&nbsp;&nbsp; pV<sup>γ</sup> = constant</div>
<p>(the second follows by substituting T = pV/nR). Because γ &gt; 1, pV<sup>γ</sup> = constant falls off faster than pV = constant, so on a pV diagram an adiabat is steeper than the isotherm through the same point. Expanding adiabatically from A, the gas ends up at a lower pressure than it would isothermally, because it has also cooled.</p>
<p>The work done in an adiabatic process comes straight from the first law with Q = 0:</p>
<div class="lb-eq">W = −ΔU = nC<sub>V</sub>(T₁ − T₂) = (p₁V₁ − p₂V₂)/(γ − 1)</div>
<p>All of this assumes the process is slow enough that the gas has a single, well-defined pressure and temperature at every moment (a quasi-static process). A sudden free expansion is adiabatic too, but pV<sup>γ</sup> = constant does not apply to it.</p>

<h4>9. A routine that works</h4>
<ol>
<li>Sketch the process on a pV diagram and label the states. Note what is held fixed.</li>
<li>Find any missing p, V or T at each state with pV = nRT (absolute pressure, kelvin).</li>
<li>For each step, compute W (area, or the formula for that process), ΔU = nC<sub>V</sub>ΔT, then Q = ΔU + W.</li>
<li>Check signs: expansion means W &gt; 0; heating means ΔU &gt; 0; for a full cycle the ΔU values must add to zero.</li>
</ol>
<p>A quick reference for an ideal gas:</p>
<ul>
<li>Isochoric: W = 0, ΔU = nC<sub>V</sub>ΔT, Q = nC<sub>V</sub>ΔT.</li>
<li>Isobaric: W = pΔV = nRΔT, ΔU = nC<sub>V</sub>ΔT, Q = nC<sub>p</sub>ΔT.</li>
<li>Isothermal: W = nRT ln(V₂/V₁), ΔU = 0, Q = W.</li>
<li>Adiabatic: Q = 0, ΔU = nC<sub>V</sub>ΔT, W = −ΔU.</li>
</ul>

<h4>10. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · Expansion at constant pressure</b>A gas held at a constant 2.00 atm expands from 3.00 L to 8.00 L while absorbing 1500 J of heat. Find the work done by the gas and the change in its internal energy.
<p>W = pΔV = (2.00 × 1.013 × 10<sup>5</sup> Pa)(5.00 × 10<sup>−3</sup> m³) = 1013 J. Then ΔU = Q − W = 1500 − 1013 = 487 J. About two thirds of the heat left again as work; the rest raised the internal energy.</p></div>
<div class="lb-ex"><b>Example 2 · Isothermal compression</b>0.500 mol of an ideal gas at 350 K is compressed slowly at constant temperature from 12.0 L to 4.0 L. Find W, ΔU and Q.
<p>W = nRT ln(V₂/V₁) = (0.500)(8.314)(350) ln(4.0/12.0) = (1455)(−1.099) = −1.60 × 10³ J. The sign is negative because work is done on the gas. T is constant, so ΔU = 0 and Q = W = −1.60 kJ: the gas gives off as heat exactly the energy that was pushed into it as work.</p></div>
<div class="lb-ex"><b>Example 3 · Two paths, one ΔU</b>A gas goes from state 1 (100 kPa, 2.00 L) to state 2 (300 kPa, 5.00 L). Along path A it first rises in pressure at constant volume, then expands at 300 kPa; along path B it first expands at 100 kPa, then rises in pressure at constant volume. Along path A it absorbs 2000 J of heat. How much heat does it absorb along path B?
<p>Path A: W<sub>A</sub> = (300 kPa)(3.00 L) = 900 J, so ΔU = 2000 − 900 = 1100 J. Path B: W<sub>B</sub> = (100 kPa)(3.00 L) = 300 J. ΔU is the same because the end states are the same, so Q<sub>B</sub> = ΔU + W<sub>B</sub> = 1100 + 300 = 1400 J.</p></div>
<div class="lb-ex"><b>Example 4 · Heating nitrogen at constant pressure</b>3.00 mol of nitrogen (diatomic) is heated at constant pressure by 40.0 K. Find Q, ΔU and W.
<p>Q = nC<sub>p</sub>ΔT = (3.00)(29.10)(40.0) = 3.49 kJ. ΔU = nC<sub>V</sub>ΔT = (3.00)(20.79)(40.0) = 2.49 kJ. W = nRΔT = (3.00)(8.314)(40.0) = 998 J. Check: ΔU + W = 2495 + 998 = 3493 J ≈ Q.</p></div>
<div class="lb-ex"><b>Example 5 · Compression in a diesel engine</b>Air (γ = 1.40) at 20°C and 1.00 atm is compressed adiabatically to 1/18 of its volume. Find the final temperature and pressure, and the work done on 1.00 L of the air.
<p>T₂ = T₁(V₁/V₂)<sup>γ−1</sup> = (293 K)(18)<sup>0.40</sup> = 932 K, about 658°C, hot enough to ignite diesel fuel. p₂ = p₁(V₁/V₂)<sup>γ</sup> = (1.00 atm)(18)<sup>1.40</sup> = 57.2 atm.</p>
<p>Moles: n = pV/RT = (1.013 × 10<sup>5</sup>)(1.00 × 10<sup>−3</sup>)/[(8.314)(293)] = 0.0416 mol. W = nC<sub>V</sub>(T₁ − T₂) = (0.0416)(20.79)(293 − 932) = −552 J, so 552 J of work is done on the air. Checking with (p₁V₁ − p₂V₂)/(γ − 1) gives the same −552 J.</p></div>

<h4>11. Check yourself</h4>
<ul>
<li>A gas is heated but its internal energy does not change. What must be true about the work it does?</li>
<li>Why does a vertical line on a pV diagram represent zero work?</li>
<li>Why is C<sub>p</sub> larger than C<sub>V</sub>? Where does the extra heat go?</li>
<li>Can the temperature of a gas change in a process with Q = 0? Can heat flow in a process with ΔT = 0?</li>
<li>A cycle runs counterclockwise on a pV diagram. Is the net work done by the gas positive or negative?</li>
<li>Why does ΔU = nC<sub>V</sub>ΔT hold even for a process at constant pressure?</li>
</ul>

<h4>Summary</h4>
<p>Heat Q (into the system) and work W (by the system) both depend on the path, but their difference does not: ΔU = Q − W, the first law of thermodynamics, with U a state function. A gas does work W = ∫p dV, the area under its path on a pV diagram; for a cycle the net work is the enclosed area and Q = W. For an ideal gas U depends only on T, so ΔU = nC<sub>V</sub>ΔT for any process, C<sub>p</sub> = C<sub>V</sub> + R, and γ = C<sub>p</sub>/C<sub>V</sub> (5/3 monatomic, 7/5 diatomic). Isochoric: W = 0. Isobaric: W = pΔV. Isothermal: ΔU = 0 and W = Q = nRT ln(V₂/V₁). Adiabatic: Q = 0, pV<sup>γ</sup> and TV<sup>γ−1</sup> are constant, and W = (p₁V₁ − p₂V₂)/(γ − 1).</p>'''

open('law1.html', 'w', encoding='utf-8').write(html)
print('law1.html', len(html.split()), 'words (rough)')
