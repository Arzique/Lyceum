# builds cap.html: full chapter notes for Newton Physics 2, Ch 24 (capacitance, networks, energy, dielectrics). Run from this folder.
from figs import *

# ---------- Figure 1: parallel-plate capacitor ----------
b = rect(140, 50, 300, 12, 'body', 2) + rect(140, 198, 300, 12, 'body', 2)
for i in range(9):
    x = 158 + i * 33
    b += t(x, 47, '+', 'ti', 'middle') + t(x, 226, '−', 'ti', 'middle')
for x in (170, 220, 360, 410):
    b += arrow(x, 68, x, 190, 'c3', '#f472b6', 8)
b += line(470, 62, 470, 198, 'ax') + line(464, 62, 476, 62, 'ax') + line(464, 198, 476, 198, 'ax') + t(480, 134, 'd', 'ti')
b += t(150, 30, '+Q on plate of area A', 'sm') + t(150, 248, '−Q', 'sm')
b += t(290, 134, 'E = σ/ε₀ (uniform)', 'sm', 'middle')
b += line(140, 56, 60, 56, 'c1') + line(140, 204, 60, 204, 'c1') + line(60, 56, 60, 112, 'c1') + line(60, 148, 60, 204, 'c1')
b += line(46, 112, 74, 112, 'c1') + line(52, 120, 68, 120, 'c1') + line(46, 136, 74, 136, 'c1') + line(52, 144, 68, 144, 'c1')
b += t(24, 132, 'V', 'ti', 'middle')
b += t(520, 80, 'C = Q / V', 'ti') + t(520, 104, 'C = ε₀A / d', 'ti') + t(520, 134, 'Bigger plates: more C.', 'sm') + t(520, 152, 'Closer plates: more C.', 'sm') + t(520, 170, 'V and Q do not change C;', 'sm') + t(520, 186, 'only geometry and the', 'sm') + t(520, 202, 'material between do.', 'sm')
fig1 = fig(1, svg(680, 262, 'Parallel-plate capacitor connected to a battery, with the field between the plates', b),
           'A parallel-plate capacitor. The battery moves charge Q from one plate to the other until the plates are at its voltage V. Between the plates the field is uniform and points from + to −; outside it is nearly zero.')

# ---------- Figure 2: series and parallel ----------
def cap(x, y, vert=False):
    if vert:
        return line(x - 14, y - 4, x + 14, y - 4, 'c1') + line(x - 14, y + 4, x + 14, y + 4, 'c1')
    return line(x - 4, y - 14, x - 4, y + 14, 'c1') + line(x + 4, y - 14, x + 4, y + 14, 'c1')
b = t(30, 28, 'Parallel: same V', 'ti')
b += line(40, 60, 40, 180, 'ax') + line(250, 60, 250, 180, 'ax')
for y, lab in ((70, 'C₁'), (120, 'C₂'), (170, 'C₃')):
    b += line(40, y, 141, y, 'ax') + line(149, y, 250, y, 'ax') + cap(145, y) + t(160, y - 10, lab, 'sm')
b += t(30, 214, 'C = C₁ + C₂ + C₃', 'ti') + t(30, 232, 'charges add: Q = Q₁ + Q₂ + Q₃', 'sm')
b += t(360, 28, 'Series: same Q', 'ti')
b += line(360, 120, 401, 120, 'ax') + cap(405, 120) + line(409, 120, 481, 120, 'ax') + cap(485, 120) + line(489, 120, 561, 120, 'ax') + cap(565, 120) + line(569, 120, 620, 120, 'ax')
for x, lab in ((405, 'C₁'), (485, 'C₂'), (565, 'C₃')):
    b += t(x, 98, lab, 'sm', 'middle') + t(x, 152, '+Q −Q', 'sm', 'middle')
b += t(360, 214, '1/C = 1/C₁ + 1/C₂ + 1/C₃', 'ti') + t(360, 232, 'voltages add: V = V₁ + V₂ + V₃', 'sm')
fig2 = fig(2, svg(660, 250, 'Three capacitors in parallel and three in series, with the combination rules', b),
           'Parallel capacitors share the same voltage and their capacitances add. Series capacitors carry the same charge and their reciprocals add, so a series combination is smaller than its smallest member. These are the opposite of the resistor rules.')

# ---------- Figure 3: Q against V, energy as area ----------
ox, oy, w, h = 80, 30, 300, 200
X = lambda v: ox + w * v / 12.0
Y = lambda q: oy + h - h * q / 12.0
b = axes(ox, oy, w, h, 'voltage', 'charge')
b += polygon([(X(0), Y(0)), (X(10), Y(10)), (X(10), Y(0))], 'fl')
b += line(X(0), Y(0), X(11.5), Y(11.5), 'c1') + line(X(10), Y(10), X(10), Y(0), 'ax', '4 3') + line(X(0), Y(10), X(10), Y(10), 'ax', '4 3')
b += t(X(10), Y(0) + 16, 'V', 'sm', 'middle') + t(X(0) - 6, Y(10) + 4, 'Q', 'sm', 'end') + t(X(6.5), Y(2.2), 'area = ½QV', 'ti', 'middle')
b += t(X(4.3), Y(6.6), 'slope = C', 'sm', 'end')
b += t(420, 70, 'Each small extra charge dq', 'sm') + t(420, 86, 'is pushed through the voltage', 'sm') + t(420, 102, 'already there: dW = v dq.', 'sm')
b += t(420, 132, 'Adding up gives the triangle:', 'sm') + t(420, 156, 'U = ½QV = ½CV² = Q²/2C', 'ti') + t(420, 186, 'Not QV: the early charge', 'sm') + t(420, 202, 'moved through almost no voltage.', 'sm')
fig3 = fig(3, svg(660, 260, 'Charge against voltage for a capacitor; the shaded triangle is the stored energy', b),
           'For a capacitor Q is proportional to V, so the graph is a straight line with slope C. The work done to charge it is the area under the line, a triangle, which is why the stored energy carries the factor ½.')

# ---------- Figure 4: dielectric ----------
b = rect(60, 40, 220, 10, 'body', 2) + rect(60, 210, 220, 10, 'body', 2)
b += rect(70, 70, 200, 120, 'fl2', 6)
for i in range(4):
    for j in range(3):
        x, y = 95 + i * 50, 92 + j * 38
        b += '<ellipse cx="%.1f" cy="%.1f" rx="9" ry="14" class="body"/>' % (x, y) + t(x, y - 4, '−', 'sm', 'middle') + t(x, y + 11, '+', 'sm', 'middle')
b += t(60, 34, '+Q', 'sm') + t(60, 238, '−Q', 'sm') + t(170, 204, 'dielectric, constant K', 'sm', 'middle')
b += t(310, 60, 'Molecules line up (or stretch) in the field.', 'sm') + t(310, 76, 'Their − ends face the + plate, so a layer of', 'sm') + t(310, 92, 'induced charge partly cancels the plate charge.', 'sm')
b += t(310, 120, 'Field inside drops: E = E₀ / K', 'ti') + t(310, 140, 'Capacitance rises: C = K C₀', 'ti')
b += t(310, 172, 'Battery connected: V fixed, Q and U grow by K.', 'sm') + t(310, 190, 'Battery removed: Q fixed, V and U shrink by K.', 'sm')
fig4 = fig(4, svg(660, 250, 'A dielectric between capacitor plates, with polarized molecules and the resulting rules', b),
           'A dielectric slab between the plates. The polarized molecules produce induced surface charge that opposes the plate charge, lowering the field for the same Q. The capacitance is multiplied by the dielectric constant K.')

html = '''<h4>What this chapter is for</h4>
<p>The previous chapter turned electric forces into energy and potential. This chapter applies those ideas to the first real circuit element: the <b>capacitor</b>, a device that stores separated charge and, with it, energy. Capacitors are in every electronic device. They smooth the output of power supplies, set the timing in circuits, store the burst of energy for a camera flash or a defibrillator, and sense touch in phone screens. They also come back in the RC circuits of Chapter 26 and the AC circuits of Chapter 31.</p>
<p>By the end you should be able to: use the definition C = Q/V; find the capacitance of a parallel-plate capacitor; reduce a network of capacitors in series and parallel and find the charge and voltage on each one; find the energy stored in a capacitor and the energy density of an electric field; and predict what a dielectric does, depending on whether the capacitor stays connected to its battery.</p>

<h4>1. What a capacitor is</h4>
<p>Any two conductors separated by an insulator (or vacuum) form a capacitor. To charge it, connect it to a battery: the battery pulls electrons off one conductor and pushes them onto the other, until the potential difference between the conductors equals the battery voltage. One conductor ends up with charge +Q and the other with −Q. The net charge on the capacitor is zero; when we say "the charge on a capacitor" we mean Q, the size of the charge on either conductor.</p>
<p>Doubling the voltage doubles the charge, because every field and potential in the problem simply scales up. So Q is proportional to V, and the constant of proportionality is the <b>capacitance</b>:</p>
<div class="lb-eq">C = Q / V<sub>ab</sub> &nbsp;&nbsp;&nbsp;&nbsp; unit: 1 farad = 1 F = 1 C/V</div>
<p>Capacitance measures how much charge the device holds per volt. It depends only on the <i>shape, size and separation</i> of the conductors and on the material between them. It does not depend on Q or V, any more than the volume of a bucket depends on how much water is in it. A farad is huge: real capacitors are usually measured in microfarads (μF, 10<sup>−6</sup> F), nanofarads (nF, 10<sup>−9</sup> F) and picofarads (pF, 10<sup>−12</sup> F).</p>

<h4>2. The parallel-plate capacitor</h4>
<p>The standard example is two flat plates of area A a small distance d apart (Figure 1). The charge spreads evenly over the inner faces, with surface density σ = Q/A, and the field between the plates is uniform with size E = σ/ε₀. The potential difference is the field times the distance, V = Ed = Qd/(ε₀A). Dividing,</p>
<div class="lb-eq">C = ε₀ A / d &nbsp;&nbsp;&nbsp;&nbsp; ε₀ = 8.854 × 10<sup>−12</sup> F/m</div>
''' + fig1 + '''
<p>Two plain-language consequences follow. Larger plates hold more charge at the same voltage, because the charge has more room to spread out. Closer plates hold more charge too, because the same field then gives a smaller voltage. That is why practical capacitors use thin insulating films rolled up into small cylinders: a huge area and a tiny gap. The formula assumes d is small compared with the plate size, so the field near the edges (the "fringing" field) can be ignored.</p>
<p>Other shapes have their own formulas. Two concentric spheres of radii r<sub>a</sub> &lt; r<sub>b</sub> give C = 4πε₀ r<sub>a</sub>r<sub>b</sub>/(r<sub>b</sub> − r<sub>a</sub>); a coaxial cable of length L gives C = 2πε₀L/ln(r<sub>b</sub>/r<sub>a</sub>). Every one of them has the same structure: ε₀ times a length built from the geometry.</p>

<h4>3. Capacitors in series and in parallel</h4>
<p>Circuits often combine capacitors, and you can replace any combination by a single <b>equivalent capacitance</b> that holds the same charge at the same voltage.</p>
<ul>
<li><b>Parallel</b> (each capacitor connected across the same two points): every capacitor has the same voltage V. The charges add, Q = Q₁ + Q₂ + …, so <b>C<sub>eq</sub> = C₁ + C₂ + …</b>. Putting capacitors in parallel is like making the plate area bigger.</li>
<li><b>Series</b> (connected end to end, one path): the charge that leaves one plate must arrive at the next, so every capacitor carries the <i>same charge</i> Q. The voltages add, V = V₁ + V₂ + …, and with Vᵢ = Q/Cᵢ this gives <b>1/C<sub>eq</sub> = 1/C₁ + 1/C₂ + …</b>. Putting capacitors in series is like making the gap bigger, so the result is always smaller than the smallest capacitor. For two in series, C<sub>eq</sub> = C₁C₂/(C₁ + C₂).</li>
</ul>
''' + fig2 + '''
<p>To solve a network, <b>reduce</b> it one step at a time: find a group that is purely in series or purely in parallel, replace it with its equivalent, redraw, and repeat until one capacitor is left. Then find the total charge Q = C<sub>eq</sub>V and <b>work backwards</b> through your drawings: series pieces share the charge, parallel pieces share the voltage. Keep every intermediate drawing; you need them on the way back.</p>

<h4>4. Energy stored in a capacitor</h4>
<p>Charging a capacitor takes work, because each bit of charge has to be pushed onto a plate that already repels it. When the charge is q, the voltage is v = q/C, and moving a further dq takes dW = v dq. Adding this up from zero to Q is the area under the straight line in Figure 3:</p>
<div class="lb-eq">U = Q²/(2C) = ½ C V² = ½ Q V</div>
''' + fig3 + '''
<p>The three forms are equal; choose the one that uses what you know. If the voltage is fixed (a battery stays connected), ½CV² is the natural one. If the charge is fixed (the capacitor is isolated), Q²/2C is. The battery that charges a capacitor actually supplies QV of energy; half is stored and the other half is lost as heat in the wires during charging, whatever their resistance.</p>
<p>Where is the energy? It is useful to say it is stored in the <b>electric field</b> between the plates. For the parallel-plate capacitor the volume between the plates is Ad, and dividing U by it gives an energy per unit volume that depends only on the field:</p>
<div class="lb-eq">u = ½ ε₀ E²</div>
<p>This energy density holds for any electric field in vacuum, not just inside capacitors. It is one of the ideas that makes electromagnetic waves (Chapter 32) possible: a field in empty space carries energy.</p>

<h4>5. Dielectrics</h4>
<p>Most capacitors have an insulating material, a <b>dielectric</b>, between the plates. Filling the gap with a dielectric multiplies the capacitance by a number K, the <b>dielectric constant</b> of the material (K = 1 for vacuum, about 1.0006 for air, 2 to 4 for plastics and paper, about 80 for water):</p>
<div class="lb-eq">C = K C₀ &nbsp;&nbsp;&nbsp;&nbsp; for parallel plates: C = K ε₀ A / d = ε A / d, ε = Kε₀</div>
<p>Why does this happen? The field between the plates <b>polarizes</b> the molecules of the dielectric: polar molecules rotate to line up with it, and nonpolar ones are stretched so their electron clouds shift slightly. Either way the surface of the dielectric next to the + plate gets a thin layer of negative induced charge, and the other surface a positive layer (Figure 4). This induced charge partly cancels the plate charge, so for the same Q the field is smaller, E = E₀/K, and so is the voltage. Smaller voltage for the same charge means larger capacitance.</p>
''' + fig4 + '''
<p>Dielectrics have two other benefits. They keep the plates apart mechanically, so d can be very small. And they can withstand a stronger field before sparking through, a limit called the <b>dielectric strength</b> (about 3 × 10<sup>6</sup> V/m for air, much more for good plastics), so the capacitor can be charged to a higher voltage.</p>
<p>The one question you must always ask when a dielectric goes in or comes out: <b>what is held fixed?</b> If the battery stays connected, V is fixed, so Q = CV grows by K and the stored energy ½CV² grows by K (the battery supplies the extra). If the capacitor was charged and then disconnected, Q is fixed, so V = Q/C drops by K and U = Q²/2C drops by K. In that case the missing energy has done work pulling the slab into the gap.</p>

<h4>6. Common mistakes</h4>
<ul>
<li>Using the resistor rules for capacitors. They are reversed: <b>capacitors in parallel add directly</b>, capacitors in series add as reciprocals.</li>
<li>Assuming that capacitors in series share the voltage equally. They share the <i>charge</i> equally; the smallest capacitor gets the largest voltage.</li>
<li>Forgetting unit prefixes. Convert μF, nF and pF to farads and cm² or mm² to m² before using ε₀ = 8.854 × 10<sup>−12</sup> F/m.</li>
<li>Writing U = QV instead of ½QV.</li>
<li>Not deciding whether Q or V stays fixed before reasoning about a change (moving the plates, inserting a dielectric, disconnecting the battery).</li>
<li>Adding the "net charge" of a capacitor as 2Q or as 0 in a calculation. Use Q, the charge on one plate.</li>
</ul>

<h4>7. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · A parallel-plate capacitor</b>Two plates each 10 cm × 20 cm are 1.5 mm apart in air and connected to a 50 V battery. Find the capacitance, the charge and the field between the plates.
<p>A = 0.10 × 0.20 = 0.020 m², d = 1.5 × 10<sup>−3</sup> m. C = ε₀A/d = (8.854 × 10<sup>−12</sup>)(0.020)/(1.5 × 10<sup>−3</sup>) = <b>1.18 × 10<sup>−10</sup> F = 118 pF</b>. Q = CV = (1.18 × 10<sup>−10</sup>)(50) = <b>5.90 × 10<sup>−9</sup> C = 5.90 nC</b>. E = V/d = 50/(1.5 × 10<sup>−3</sup>) = <b>3.33 × 10<sup>4</sup> V/m</b>, pointing from the + plate to the − plate.</p></div>
<div class="lb-ex"><b>Example 2 · Reducing a network</b>C₁ = 4.0 μF and C₂ = 2.0 μF are in parallel, and that pair is in series with C₃ = 3.0 μF. The whole network is across 18 V. Find the charge and voltage on each capacitor.
<p>Parallel pair: C₁₂ = 4.0 + 2.0 = 6.0 μF. In series with C₃: C<sub>eq</sub> = (6.0)(3.0)/(6.0 + 3.0) = 2.0 μF. Total charge Q = (2.0 μF)(18 V) = 36 μC. Work back: series pieces share Q, so C₃ and the pair each carry 36 μC. V₃ = 36/3.0 = <b>12 V</b>, and V₁₂ = 36/6.0 = <b>6.0 V</b> (check: 12 + 6 = 18 V). The pair shares that voltage: Q₁ = (4.0)(6.0) = <b>24 μC</b> and Q₂ = (2.0)(6.0) = <b>12 μC</b>, which add to 36 μC as they should.</p></div>
<div class="lb-ex"><b>Example 3 · Energy and energy density</b>For the capacitor of Example 1, find the stored energy two ways.
<p>From the circuit: U = ½CV² = ½(1.18 × 10<sup>−10</sup>)(50)² = <b>1.48 × 10<sup>−7</sup> J</b>. From the field: u = ½ε₀E² = ½(8.854 × 10<sup>−12</sup>)(3.33 × 10<sup>4</sup>)² = 4.92 × 10<sup>−3</sup> J/m³, and the volume between the plates is Ad = (0.020)(1.5 × 10<sup>−3</sup>) = 3.0 × 10<sup>−5</sup> m³, so U = uAd = <b>1.48 × 10<sup>−7</sup> J</b>. The two agree, as they must. For scale, a 150 μF flash capacitor charged to 300 V stores ½(150 × 10<sup>−6</sup>)(300)² = 6.75 J; released in 1.0 ms that is an average power of about 6.8 kW.</p></div>
<div class="lb-ex"><b>Example 4 · Inserting a dielectric two ways</b>The capacitor of Example 1 is filled with a plastic of dielectric constant K = 2.5. Find the new charge, voltage and energy (a) if the battery stays connected and (b) if the capacitor was charged to 50 V and disconnected first.
<p>The new capacitance is KC = 2.5 × 118 pF = 295 pF either way. (a) Connected: V stays 50 V, so Q = (295 pF)(50 V) = <b>14.8 nC</b> and U = ½(295 × 10<sup>−12</sup>)(50)² = <b>3.69 × 10<sup>−7</sup> J</b>, 2.5 times larger; the battery supplied the difference. (b) Disconnected: Q stays 5.90 nC, so V = Q/C = <b>20 V</b> and U = Q²/2C = <b>5.90 × 10<sup>−8</sup> J</b>, 2.5 times smaller. The field pulled the slab in and did that much work on it.</p></div>
<div class="lb-ex"><b>Example 5 · Charge sharing</b>A 5.0 μF capacitor is charged to 12 V, disconnected, and then connected plate-to-plate (+ to +) across an uncharged 1.0 μF capacitor. Find the final voltage and the energy before and after.
<p>Charge is conserved: Q = (5.0 μF)(12 V) = 60 μC, now spread over two capacitors in parallel, 6.0 μF in total. V = 60/6.0 = <b>10 V</b>. Before: U = ½(5.0 × 10<sup>−6</sup>)(12)² = <b>360 μJ</b>. After: U = ½(6.0 × 10<sup>−6</sup>)(10)² = <b>300 μJ</b>. The missing 60 μJ went into heat in the connecting wires (and a little radiation), however small their resistance. Charge is conserved here; stored energy is not.</p></div>

<h4>8. Check yourself</h4>
<ul>
<li>If you double the plate separation of an isolated, charged parallel-plate capacitor, what happens to C, Q, V, E and U? (C halves, Q same, V doubles, E same, U doubles; you did work pulling the plates apart.)</li>
<li>Three identical capacitors C: what are the largest and smallest equivalent capacitances you can make with all three? (3C in parallel, C/3 in series.)</li>
<li>Why does a series combination have a smaller capacitance than any of its members?</li>
<li>A 2 μF and a 4 μF capacitor are in series across 12 V. Which has the larger voltage? (The 2 μF: 8 V against 4 V.)</li>
<li>Why does inserting a dielectric into a connected capacitor increase the stored energy, while inserting it into an isolated one decreases it?</li>
</ul>

<h4>Summary</h4>
<ul>
<li>C = Q/V depends only on geometry and the material between the conductors. Parallel plates: C = ε₀A/d, or Kε₀A/d with a dielectric.</li>
<li>Parallel: same V, C<sub>eq</sub> = ΣC. Series: same Q, 1/C<sub>eq</sub> = Σ1/C. Reduce step by step, then work back.</li>
<li>Stored energy U = ½CV² = Q²/2C = ½QV; energy density of a field u = ½ε₀E².</li>
<li>A dielectric multiplies C by K and divides the field (for fixed Q) by K. Always ask whether Q or V is held fixed.</li>
<li>When charge moves between capacitors, charge is conserved but stored energy is not.</li>
</ul>
'''
open('cap.html', 'w', encoding='utf-8').write(html)
import re
print('cap.html', len(re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', html, flags=re.S).split()), 'words (rough)')
