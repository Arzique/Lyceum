# builds temp.html: full chapter notes for Newton Physics 2, Ch 17 (temperature and heat). Run from this folder.
from figs import *

# ---------- Figure 1: three temperature scales ----------
Y = lambda K: 262 - 220 * K / 400.0
marks = [(0, 'absolute zero', '−273.15', '−459.67', '0'), (273.15, 'water freezes', '0', '32', '273.15'),
         (310.15, 'body temperature', '37.0', '98.6', '310.15'), (373.15, 'water boils (1 atm)', '100', '212', '373.15')]
b = ''
cols = [(200, '°C', 2), (330, '°F', 3), (460, 'K', 4)]
for x, name, i in cols:
    b += rect(x - 9, 30, 18, 236, 'body', 9) + t(x, 22, name, 'ti', 'middle')
for K, lab, *vals in marks:
    y = Y(K)
    b += line(150, y, 520, y, 'gr', '4 3') + t(140, y + 4, lab, 'sm', 'end')
    for (x, name, i), v in zip(cols, vals):
        b += circle(x, y, 4, 'dt2') + t(x + 14, y + 4, v, 'sm')
b += polygon([(196, Y(310.15)), (204, Y(310.15)), (204, 262), (196, 262)], 'fl')
b += t(560, 120, 'One kelvin = one Celsius degree', 'sm') + t(560, 136, '= 9/5 Fahrenheit degree.', 'sm') + t(560, 160, 'Only kelvin starts at', 'sm') + t(560, 176, 'the true zero, so use K', 'sm') + t(560, 192, 'in any ratio or power of T.', 'sm')
fig1 = fig(1, svg(720, 280, 'Celsius, Fahrenheit and Kelvin scales with four landmark temperatures', b),
           'Four landmark temperatures on the three scales. The spacing is drawn to scale in kelvin. Celsius and Kelvin differ only by a shift of 273.15; Fahrenheit also stretches each degree by 9/5.')

# ---------- Figure 2: heating curve of 1.00 kg of water ----------
segs = [(-20, 0, 42), (0, 0, 334), (0, 100, 419), (100, 100, 2256), (100, 120, 40)]
ox, oy, w, h = 70, 30, 560, 210
Qtot = sum(s[2] for s in segs)
X = lambda q: ox + w * q / 3200.0
Yt = lambda T: oy + h - h * (T + 30) / 160.0
b = line(ox, oy + h, ox + w, oy + h) + line(ox, oy, ox, oy + h) + t(ox + w, oy + h + 32, 'Q added (kJ)', 'sm', 'end') + t(ox, oy - 8, 'T (°C)', 'ti')
for T in (-20, 0, 50, 100):
    b += line(ox, Yt(T), ox + w, Yt(T), 'gr') + t(ox - 6, Yt(T) + 4, '%d' % T, 'sm', 'end')
for q in (0, 500, 1000, 1500, 2000, 2500, 3000):
    b += t(X(q), oy + h + 16, '%d' % q, 'sm', 'middle')
pts, q = [], 0
names = ['ice warms', 'ice melts (L_f)', 'water warms', 'water boils (L_v)', 'steam']
for (T0, T1, dq), nm in zip(segs, names):
    pts.append((X(q), Yt(T0))); q += dq; pts.append((X(q), Yt(T1)))
b += poly(pts, 'c1')
b += t(X(0) + 8, Yt(-14), names[0], 'sm') + t(X(42 + 40), Yt(0) - 6, names[1] + ': 334 kJ', 'sm')
b += t(X(376 + 260), Yt(50) - 4, names[2] + ': 419 kJ', 'sm') + t(X(795 + 600), Yt(100) - 10, names[3] + ': 2256 kJ', 'sm') + t(X(3051) - 10, Yt(120) - 10, names[4], 'sm', 'end')
b += t(X(2000), Yt(40), 'flat parts: phase changes at constant T', 'sm', 'middle') + t(X(2000), Yt(40) + 14, 'sloped parts: Q = mcΔT, slope = 1/(mc)', 'sm', 'middle')
fig2 = fig(2, svg(660, 290, 'Temperature against heat added for one kilogram of water from ice at minus 20 to steam at 120 degrees Celsius', b),
           '1.00 kg of H₂O heated from ice at −20°C to steam at 120°C at atmospheric pressure. The flat steps are phase changes: all the heat goes into rearranging molecules and none into raising T. Boiling takes almost seven times the heat of melting.')

# ---------- Figure 3: plate with a hole, before and after heating ----------
b = rect(60, 60, 200, 150, 'body', 6) + circle(160, 135, 38, 'gr') + '<circle cx="160" cy="135" r="38" fill="var(--ly-bg,#020617)" stroke="var(--ly-mut,#94a3b8)" stroke-width="1.5"/>'
b += t(160, 235, 'at T₀', 'ti', 'middle')
b += '<rect x="360" y="52" width="224" height="168" rx="6" fill="#f59e0b" fill-opacity=".14" stroke="#f59e0b" stroke-width="1.5"/>' + '<circle cx="472" cy="136" r="42.5" fill="var(--ly-bg,#020617)" stroke="#f59e0b" stroke-width="1.5"/>'
b += '<rect x="372" y="61" width="200" height="150" rx="6" fill="none" stroke="var(--ly-mut,#94a3b8)" stroke-width="1" stroke-dasharray="4 3"/>'
b += arrow(472, 136, 514, 136) + t(494, 128, 'r grows', 'sm', 'middle') + t(472, 245, 'at T₀ + ΔT (exaggerated)', 'ti', 'middle')
b += arrow(290, 135, 340, 135, 'c2', 'arrh') + t(315, 122, 'heat', 'sm', 'middle')
fig3 = fig(3, svg(640, 260, 'A metal plate with a hole before and after heating; the hole gets larger', b),
           'Heating a plate scales every length by (1 + αΔT), including the diameter of the hole. The hole grows as if it were made of the same metal. This is how a tight ring is fitted onto a shaft: heat the ring, slide it on, let it cool.')

# ---------- Figure 4: temperature profile through a two-layer wall ----------
ox, oy = 130, 40
k1, L1, k2, L2, Ti, To = 0.6, 0.10, 0.04, 0.05, 20.0, -10.0
R1, R2 = L1 / k1, L2 / k2; q = (Ti - To) / (R1 + R2); Tm = Ti - q * R1
sx = 2400.0  # px per m
x1, x2, x3 = ox, ox + L1 * sx, ox + (L1 + L2) * sx
Yw = lambda T: 230 - 170 * (T + 15) / 40.0
b = '<rect x="%.1f" y="40" width="%.1f" height="200" fill="#b45309" fill-opacity=".25" stroke="none"/>' % (x1, L1 * sx)
b += '<rect x="%.1f" y="40" width="%.1f" height="200" fill="#34d399" fill-opacity=".18" stroke="none"/>' % (x2, L2 * sx)
b += line(x1, 40, x1, 240) + line(x2, 40, x2, 240) + line(x3, 40, x3, 240)
b += poly([(x1 - 60, Yw(Ti)), (x1, Yw(Ti)), (x2, Yw(Tm)), (x3, Yw(To)), (x3 + 60, Yw(To))], 'c2')
b += circle(x2, Yw(Tm), 4, 'dt2') + t(x2 + 8, Yw(Tm) - 8, '%.1f°C' % Tm, 'sm')
b += t(x1 - 64, Yw(Ti) - 8, 'inside 20°C', 'sm') + t(x3 + 4, Yw(To) - 8, 'outside −10°C', 'sm')
b += t((x1 + x2) / 2, 258, 'brick 10 cm, k = 0.6', 'sm', 'middle') + t((x2 + x3) / 2 + 30, 274, 'foam 5 cm, k = 0.04', 'sm', 'middle')
b += arrow(x1 + 20, 60, x3 - 20, 60) + t((x1 + x3) / 2, 52, 'H/A = %.1f W/m² through both' % q, 'sm', 'middle')
fig4 = fig(4, svg(640, 285, 'Temperature against position through a brick layer and a foam layer', b),
           'Steady conduction through two layers. The same heat current crosses both, so the temperature falls fastest across the layer with the largest L/k. Here the thin foam takes %.0f of the 30 degrees.' % (Tm - To))

html = '''<h4>What this chapter is for</h4>
<p>Physics 1 was about objects you could follow one at a time. Thermal physics is about matter in bulk: a cup of coffee has around 10<sup>25</sup> molecules, and nobody tracks them individually. Instead we use a few large-scale quantities, temperature, heat and internal energy, and find rules that connect them. This chapter sets up that vocabulary and the bookkeeping that comes with it. The next three chapters build on it: Chapter 18 explains temperature in terms of molecules, and Chapters 19 and 20 turn heat and work into the laws of thermodynamics and the theory of engines.</p>
<p>By the end you should be able to: convert between temperature scales and know when kelvin is required; predict how much a solid or liquid expands; compute the heat needed to change a temperature or a phase; solve mixture (calorimetry) problems, including the case where the ice does not all melt; and estimate heat flow by conduction and radiation.</p>

<h4>1. Temperature and thermal equilibrium</h4>
<p>Put a hot pan and a cold pan in contact and wait. Heat leaves the hot one and enters the cold one until they stop changing. At that point they are in <b>thermal equilibrium</b>, and we say they are at the same <b>temperature</b>. That is really what temperature is: the property that decides which way energy flows when two objects touch, and that is equal for objects that have stopped exchanging energy.</p>
<p>One more fact makes this useful. If A is in equilibrium with C, and B is also in equilibrium with C, then A and B are in equilibrium with each other, even if they never touch. This is the <b>zeroth law of thermodynamics</b>. It is why a thermometer works: the thermometer is the object C. Once it settles in your mouth it reads your temperature, and any other object that gives the same reading would exchange no heat with you.</p>
<p>A material that lets objects come to equilibrium quickly is a thermal <b>conductor</b> (metals); one that slows the process down is an <b>insulator</b> (foam, still air, wood). No insulator is perfect. It only stretches the time it takes.</p>

<h4>2. Temperature scales and absolute zero</h4>
<p>A thermometer is any device with a property that changes with temperature: the length of a liquid column, the resistance of a wire, the pressure of a gas held at fixed volume. To make a scale you pick reference points. The Celsius scale puts the freezing point of water at 0°C and the boiling point (at 1 atm) at 100°C. The Fahrenheit scale puts them at 32°F and 212°F, so there are 180 Fahrenheit degrees between them instead of 100:</p>
<div class="lb-eq">T<sub>F</sub> = (9/5)T<sub>C</sub> + 32° &nbsp;&nbsp;&nbsp; T<sub>C</sub> = (5/9)(T<sub>F</sub> − 32°)</div>
<p>The gas thermometer suggests a deeper choice of zero. Hold a dilute gas at constant volume and plot its pressure against Celsius temperature: every gas gives a straight line, and every line, extended downward, reaches zero pressure at the same temperature, −273.15°C. Nothing can be colder than the point where the pressure would vanish, so it is called <b>absolute zero</b>, and the <b>Kelvin scale</b> starts there:</p>
<div class="lb-eq">T<sub>K</sub> = T<sub>C</sub> + 273.15</div>
<p>On the Kelvin scale the ratio of two temperatures equals the ratio of the gas-thermometer pressures, T<sub>2</sub>/T<sub>1</sub> = p<sub>2</sub>/p<sub>1</sub>. Kelvin temperatures are written without a degree sign (300 K, not 300°K).</p>
''' + fig1 + '''
<div class="lb-note"><b>When must you use kelvin?</b> Whenever T appears by itself, in a ratio, or to a power: the gas laws, radiation (T⁴), engine efficiencies (T<sub>C</sub>/T<sub>H</sub>) and entropy. When only a <i>difference</i> ΔT appears, as in Q = mcΔT or ΔL = αL₀ΔT, Celsius and kelvin give the same number, because a kelvin and a Celsius degree are the same size.</div>

<h4>3. Thermal expansion</h4>
<p>Most materials grow when heated, because their atoms vibrate harder and sit, on average, a little farther apart. For a solid rod the change in length is very nearly proportional to the original length and to the temperature change:</p>
<div class="lb-eq">ΔL = αL<sub>0</sub>ΔT &nbsp;&nbsp;&nbsp; L = L<sub>0</sub>(1 + αΔT)</div>
<p>The <b>coefficient of linear expansion</b> α has units of K<sup>−1</sup> (or (C°)<sup>−1</sup>, the same thing). Typical values are small: steel about 1.2 × 10<sup>−5</sup> K<sup>−1</sup>, aluminum 2.4 × 10<sup>−5</sup>, glass around 0.4 to 0.9 × 10<sup>−5</sup>. Small, but bridges are long. A 120 m steel span that sees temperatures from −20°C to 40°C changes length by 1.2 × 10<sup>−5</sup> × 120 × 60 ≈ 8.6 cm, which is why bridges have expansion joints.</p>
<p>Every length scales by the same factor, so areas scale by (1 + αΔT)² and volumes by (1 + αΔT)³. For small αΔT that gives ΔA ≈ 2αA₀ΔT and</p>
<div class="lb-eq">ΔV = βV<sub>0</sub>ΔT, &nbsp;&nbsp; β ≈ 3α for an isotropic solid</div>
<p>Liquids have only a volume coefficient β, usually larger than solids’ (mercury 18 × 10<sup>−5</sup> K<sup>−1</sup>). The famous exception is water between 0°C and 4°C, which <i>shrinks</i> as it warms. Water is densest at 4°C, so in winter the coldest water floats to the top of a lake and freezes there, and the bottom stays liquid.</p>
''' + fig3 + '''
<p><b>Thermal stress.</b> If a rod is clamped so it cannot change length, heating it is like compressing it back by ΔL. From the definition of Young’s modulus (stress = Y × strain, with strain ΔL/L<sub>0</sub> = αΔT) the stress needed is</p>
<div class="lb-eq">F/A = −YαΔT</div>
<p>The minus sign says heating (ΔT &gt; 0) produces compression and cooling produces tension. The stress does not depend on the length of the rod. Cooling a clamped aluminum rod (Y = 7.0 × 10<sup>10</sup> Pa) by 30 K gives a tension of 7.0 × 10<sup>10</sup> × 2.4 × 10<sup>−5</sup> × 30 ≈ 50 MPa, enough to matter in engineering design.</p>

<h4>4. Heat and specific heat</h4>
<p><b>Heat</b> Q is energy that moves from one object to another because of a temperature difference. It is measured in joules like any energy. (An older unit, the calorie, is the heat that warms 1 g of water by 1 C°: 1 cal = 4.186 J. A food Calorie is 1000 cal.) Heat is energy <i>in transit</i>: an object does not “contain heat,” it contains internal energy, and heat is one way to change it. The sign convention is that Q is positive when heat flows into the object and negative when it flows out.</p>
<p>How much heat does it take to change an object’s temperature? Experiment says it is proportional to the mass and to ΔT, with a constant that depends on the material, the <b>specific heat</b> c:</p>
<div class="lb-eq">Q = mcΔT</div>
<p>Water has an unusually large specific heat, about 4190 J/kg·K, which is why oceans moderate climates and why a water-filled radiator works so well. Metals are much lower: aluminum 910, iron 470, copper 390, lead 130 J/kg·K. A large c means a material warms slowly for a given heat input and stores a lot of energy per degree.</p>
<p>Chemists often count moles instead of kilograms. With n moles and molar mass M (so m = nM), the <b>molar heat capacity</b> is C = Mc and Q = nCΔT. Many solid elements have C close to 25 J/mol·K, a regularity that Chapter 18 explains with molecules.</p>

<h4>5. Phase changes and latent heat</h4>
<p>Add heat to ice at −20°C and its temperature rises steadily until it reaches 0°C. Then something different happens: the temperature stops rising while the ice melts, even though heat is still flowing in. Only when all the ice has become water does the temperature start climbing again. The heat during the flat stretch goes into breaking the bonds that hold the solid together, not into making molecules move faster.</p>
<p>The heat needed to change the phase of a mass m at constant temperature is</p>
<div class="lb-eq">Q = ±mL</div>
<p>where L is the <b>latent heat</b> (heat of transformation). For water, the heat of fusion (melting) is L<sub>f</sub> = 3.34 × 10<sup>5</sup> J/kg and the heat of vaporization (boiling) is L<sub>v</sub> = 2.256 × 10<sup>6</sup> J/kg. Use + when the phase change absorbs heat (melting, boiling) and − when it releases heat (freezing, condensing). Steam burns are worse than boiling-water burns for exactly this reason: condensing steam on your skin dumps L<sub>v</sub> before the water even starts to cool.</p>
''' + fig2 + '''
<p>Reading the curve: the slope of each sloped segment is ΔT/Q = 1/(mc), so a steeper segment means a smaller specific heat (ice and steam have c ≈ 2100 and 2010 J/kg·K, about half of liquid water’s). The length of each flat step is mL.</p>

<h4>6. Calorimetry: the bookkeeping</h4>
<p>When several objects exchange heat only with each other (an insulated container, quick mixing), energy conservation says the heats add to zero:</p>
<div class="lb-eq">Q<sub>1</sub> + Q<sub>2</sub> + Q<sub>3</sub> + … = 0</div>
<p>Write every term as “final minus initial,” Q = mc(T<sub>f</sub> − T<sub>i</sub>), with the same unknown T<sub>f</sub> in each. Hot objects then automatically get negative Q and cold ones positive Q. Do not try to put in signs by hand; let the algebra do it. If a phase change happens, add a ±mL term for it.</p>
<p>The trap is ice. Before writing the equation, ask: is there enough heat available to melt all the ice? Compare the heat the warm parts would give up cooling to 0°C with the heat the ice needs to warm to 0°C and melt. If the warm parts cannot supply it, the mixture ends at exactly 0°C with some ice left, and the unknown becomes the mass that melted, not T<sub>f</sub>. Example 4 below shows both cases side by side.</p>

<h4>7. How heat travels: conduction, convection, radiation</h4>
<p><b>Conduction</b> is heat flow through a material without bulk motion: faster-vibrating atoms (and, in metals, free electrons) pass energy to their slower neighbors. For a slab of area A and thickness L with faces held at T<sub>H</sub> and T<sub>C</sub>, the <b>heat current</b> (energy per unit time) is</p>
<div class="lb-eq">H = dQ/dt = kA(T<sub>H</sub> − T<sub>C</sub>)/L</div>
<p>The <b>thermal conductivity</b> k is large for metals (copper 385 W/m·K) and tiny for gases (air 0.024 W/m·K). Most insulators work by trapping still air. For layers in series, the same H passes through each layer, and the thermal resistances L/k add like resistors in series: H = A(T<sub>H</sub> − T<sub>C</sub>)/Σ(L/k). Building codes quote R-values, which are exactly L/k (in U.S. units).</p>
''' + fig4 + '''
<p><b>Convection</b> is heat carried by moving fluid: warm air rises from a radiator, cooler air replaces it, and the circulation carries energy around the room. It is complicated to calculate, but in practice it is often the main way heat leaves a surface. A layer of still air next to a window, protected from convection, is a large part of a window’s insulation.</p>
<p><b>Radiation</b> is energy carried by electromagnetic waves, mostly infrared at everyday temperatures. It needs no material at all, which is how sunlight crosses empty space. A surface of area A at absolute temperature T radiates</p>
<div class="lb-eq">H = AeσT<sup>4</sup>, &nbsp;&nbsp; σ = 5.67 × 10<sup>−8</sup> W/m²·K⁴</div>
<p>where the <b>emissivity</b> e is between 0 (a perfect mirror) and 1 (a perfect absorber, a blackbody). An object also absorbs radiation from surroundings at T<sub>s</sub>, and a good emitter is equally a good absorber, so the net rate is H<sub>net</sub> = Aeσ(T⁴ − T<sub>s</sub>⁴). Because of the fourth power, doubling the absolute temperature multiplies the emission by 16.</p>

<h4>8. A routine that works</h4>
<ol>
<li><b>Name the process.</b> Temperature change only (mcΔT)? Phase change (mL)? Expansion (αL₀ΔT)? Heat flow rate (conduction or radiation)?</li>
<li><b>Decide on units.</b> Differences can stay in °C. Anything with T alone, a ratio or T⁴ needs kelvin. Convert grams, cm and kJ to SI.</li>
<li><b>For mixtures,</b> list every object and every step (warm, melt, warm). Check whether all the ice melts before solving for T<sub>f</sub>.</li>
<li><b>Write ΣQ = 0</b> with Q = mc(T<sub>f</sub> − T<sub>i</sub>) for every term, and solve.</li>
<li><b>Check:</b> T<sub>f</sub> must lie between the starting temperatures; the heat lost by the hot parts should equal the heat gained by the cold parts.</li>
</ol>

<h4>9. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · Converting a fever</b>A thermometer reads 102.2°F. What is that in Celsius and in kelvin, and how much above a normal 98.6°F is it in each scale?
<p>T<sub>C</sub> = (5/9)(102.2 − 32) = (5/9)(70.2) = 39.0°C. T<sub>K</sub> = 39.0 + 273.15 = 312.2 K. The difference is 3.6 F° = 2.0 C° = 2.0 K. Differences convert by the factor 5/9 only; the 32 drops out.</p></div>
<div class="lb-ex"><b>Example 2 · A clamped rod cools</b>An aluminum rod is fixed between two rigid walls at 35°C with no stress. What stress does it carry at 5°C? (α = 2.4 × 10<sup>−5</sup> K<sup>−1</sup>, Y = 7.0 × 10<sup>10</sup> Pa.)
<p>ΔT = −30 K. F/A = −YαΔT = −(7.0 × 10<sup>10</sup>)(2.4 × 10<sup>−5</sup>)(−30) = +5.0 × 10<sup>7</sup> Pa. Positive here means tension: the rod “wants” to shrink and the walls hold it out. 50 MPa is a quarter of the yield stress of a typical aluminum alloy, from a modest temperature change.</p></div>
<div class="lb-ex"><b>Example 3 · Iced tea</b>You add 0.040 kg of ice at −10°C to 0.250 kg of tea (treat it as water) at 85°C in an insulated cup. Find the final temperature. (c<sub>ice</sub> = 2100, c<sub>water</sub> = 4190 J/kg·K, L<sub>f</sub> = 3.34 × 10<sup>5</sup> J/kg.)
<p><i>Will all the ice melt?</i> To warm the ice to 0°C: 0.040(2100)(10) = 840 J. To melt it: 0.040(3.34 × 10<sup>5</sup>) = 13 360 J. Total 14 200 J. The tea can give up 0.250(4190)(85) ≈ 89 000 J before reaching 0°C, so yes.</p>
<p><i>Balance:</i> 840 + 13 360 + 0.040(4190)(T − 0) + 0.250(4190)(T − 85) = 0, so 167.6T + 1047.5T = 89 037 − 14 200, giving T = 74 837/1215.1 = 61.6°C.</p>
<p><i>Check:</i> between 0 and 85°C ✓. The melting took most of the cooling; warming the 40 g of meltwater to 61.6°C took about 10 kJ more.</p></div>
<div class="lb-ex"><b>Example 4 · When the ice wins</b>0.500 kg of ice at 0°C is dropped into 1.00 kg of water at 20°C. Find the final state.
<p>Heat available if the water cools to 0°C: 1.00(4190)(20) = 83 800 J. Heat needed to melt all the ice: 0.500(3.34 × 10<sup>5</sup>) = 167 000 J. Not enough. The mixture ends at 0°C with ice left. The water’s 83 800 J melts 83 800/3.34 × 10<sup>5</sup> = 0.251 kg, so 0.249 kg of ice remains floating in 1.25 kg of water at 0°C.</p>
<p>Writing ΣQ = 0 blindly here gives T<sub>f</sub> ≈ −16°C, which is impossible for a mixture containing liquid water. That is the signal you skipped the check.</p></div>
<div class="lb-ex"><b>Example 5 · Single versus double glazing</b>A 1.5 m² window separates a room at 20°C from air at −5°C. Compare the conduction heat current through (a) one pane of glass 4.0 mm thick (k = 0.80 W/m·K) and (b) two such panes with a 10 mm layer of still air (k = 0.024 W/m·K) between them. Ignore the air films on the surfaces.
<p>(a) H = kAΔT/L = 0.80(1.5)(25)/0.0040 = 7500 W. (b) ΣL/k = 2(0.0040/0.80) + 0.010/0.024 = 0.010 + 0.417 = 0.427 m²·K/W, so H = AΔT/ΣL/k = 1.5(25)/0.427 ≈ 88 W.</p>
<p>The thin air gap does nearly all the work. (Real single panes lose far less than 7500 W because the still-air films on each surface add resistance; that is also why wind makes a window feel colder.)</p></div>
<div class="lb-ex"><b>Example 6 · Radiating body heat</b>Bare skin of area 1.2 m² at 34°C (emissivity 0.97) is in a room whose walls are at 20°C. Find the net radiation loss.
<p>Convert first: T = 307 K, T<sub>s</sub> = 293 K. H<sub>net</sub> = (1.2)(0.97)(5.67 × 10<sup>−8</sup>)(307⁴ − 293⁴) = (6.60 × 10<sup>−8</sup>)(8.883 × 10⁹ − 7.370 × 10⁹) ≈ 100 W, about the same as your resting metabolism. Using Celsius would give 1.2(0.97)(5.67 × 10<sup>−8</sup>)(34⁴ − 20⁴) ≈ 0.08 W, off by a factor of more than a thousand.</p></div>

<h4>10. Check yourself</h4>
<ul>
<li>Why does a thermometer have to come to equilibrium with you before you read it? Which law makes the reading meaningful for other objects?</li>
<li>A temperature <i>change</i> of 10 C° is how many kelvins? How many F°?</li>
<li>A metal ring is too tight to slide onto a rod. Should you heat the ring or the rod?</li>
<li>Two blocks of equal mass, one aluminum and one lead, receive the same heat. Which warms more, and by roughly what factor?</li>
<li>In a mixture problem, what quick check tells you whether all the ice melts?</li>
<li>A layer of foam is added to a brick wall. Across which layer is the temperature drop larger, and why?</li>
<li>Why is it wrong to use °C in H = AeσT⁴?</li>
</ul>

<h4>Summary</h4>
<p>Temperature decides the direction of heat flow, and objects in thermal equilibrium share a temperature (zeroth law). The Kelvin scale starts at absolute zero, −273.15°C, and must be used whenever T appears alone, in a ratio or to a power. Solids expand by ΔL = αL₀ΔT and ΔV = βV₀ΔT with β ≈ 3α; a clamped rod develops stress −YαΔT. Heat changes temperature by Q = mcΔT or phase by Q = ±mL at constant T. In an isolated mixture ΣQ = 0, after first checking whether any ice melts completely. Heat moves by conduction (H = kAΔT/L, resistances L/k in series), convection, and radiation (H = AeσT⁴, net Aeσ(T⁴ − T<sub>s</sub>⁴)).</p>'''

open('temp.html', 'w', encoding='utf-8').write(html)
print('temp.html', len(html.split()), 'words (rough)')
