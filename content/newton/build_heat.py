# builds heat.html: long chapter notes for Newton, heat, gases and thermodynamics. Run from this folder.
from nb import *
R = 8.314

b = t(20, 26, 'Heating 1.0 kg of ice at a steady rate', 'ti')
ox, oy, w, h = 70, 60, 420, 180
E = [0, 41.8, 41.8 + 334, 41.8 + 334 + 418.6, 41.8 + 334 + 418.6 + 2260, 3154]
X = lambda q: ox + (w - 6) * q / 3200; Y = lambda T: oy + h - 26 - 120 * T / 100
b += axes(ox, oy, w, h, 'heat added (kJ)', 'T (°C)') + cpoly([(X(E[0]), Y(-20)), (X(E[1]), Y(0)), (X(E[2]), Y(0)), (X(E[3]), Y(100)), (X(E[4]), Y(100)), (X(E[5]), Y(120))], AMB)
b += dpoly([(ox, Y(0)), (X(E[1]), Y(0))]) + dpoly([(ox, Y(100)), (X(E[3]), Y(100))]) + t(ox - 8, Y(0) + 4, '0', 'sm', 'end') + t(ox - 8, Y(100) + 4, '100', 'sm', 'end')
b += t(X(400), Y(0) + 4, 'melting 334', 'sm') + t(X(620) + 6, Y(44), 'water 419', 'sm') + t(X(1900), Y(100) - 8, 'boiling 2260', 'ti', 'middle')
b += notes(520, 90, ['*slopes: Q = mcΔT', '*flat parts: Q = mL', 'boiling takes over five', 'times as much heat as', 'warming from 0 to 100 °C'])
fig1 = fig(1, svg(700, 258, 'Temperature against heat added for one kilogram of ice from minus 20 degrees to steam, with a short flat part for melting and a long one for boiling', b), 'While the ice melts or the water boils, heat goes into separating molecules and the temperature does not change.')

b = t(20, 26, 'Work is the area under the path', 'ti')
ox, oy, w, h = 70, 56, 270, 180
X = lambda V: ox + 60 * V; Y = lambda P: oy + h - 40 * P
g = 5 / 3
iso = [(1 + 3 * i / 40, 4 / (1 + 3 * i / 40)) for i in range(41)]; adi = [(v, 4 / v ** g) for v, _ in iso]
b += axes(ox, oy, w, h, 'V', 'P') + fillp([(X(1), Y(0))] + [(X(v), Y(p)) for v, p in iso] + [(X(4), Y(0))], TEAL, .18)
b += cpoly([(X(v), Y(p)) for v, p in iso], TEAL) + cpoly([(X(v), Y(p)) for v, p in adi], PINK) + col(X(1), Y(4), X(4), Y(4), SKY, 2.4) + col(X(1), Y(4), X(1), Y(0.4), AMB, 2.4) + circle(X(1), Y(4), 5, 'dt2')
b += ct(X(2.6), Y(4) - 7, 'isobaric', SKY, 'middle') + ct(X(2.5), Y(1.75), 'isothermal', TEAL) + ct(X(2.5) - 8, Y(.32), 'adiabatic', PINK) + ct(X(1) - 8, Y(1.6), 'isochoric', AMB, 'end')
b += notes(390, 84, ['*isobaric: W = PΔV', '*isochoric: W = 0', '*isothermal: W = nRT ln(V₂/V₁)', '*adiabatic: Q = 0, W = −ΔU', '    PV<tspan baseline-shift="super" font-size="8">γ</tspan> constant', 'expanding: W positive'])
figB = fig(3, svg(700, 256, 'Pressure-volume graph with four paths from one point: constant pressure, constant temperature, no heat, and constant volume', b), 'Four paths from the same state. The shaded area is the work done by the gas in the isothermal expansion. The adiabat is steeper because the gas also cools.')

b = t(20, 26, 'An engine takes heat in, does work, and must throw some heat away', 'ti')
for i, (nm, up) in enumerate((('heat engine', 1), ('refrigerator', 0))):
    ox = 60 + i * 330
    b += rect(ox, 46, 170, 32, 'body') + ct(ox + 85, 67, 'hot, T_h', PINK, 'middle', 13, True) + rect(ox, 206, 170, 32, 'body') + ct(ox + 85, 227, 'cold, T_c', SKY, 'middle', 13, True) + circle(ox + 85, 142, 26, 'body')
    if up: b += carrow(ox + 85, 80, ox + 85, 114, PINK, 7, 13) + carrow(ox + 85, 170, ox + 85, 203, SKY, 4, 10) + carrow(ox + 113, 142, ox + 168, 142, AMB, 4, 10) + ct(ox + 174, 146, 'W', AMB, 'start', 13, True)
    else: b += carrow(ox + 85, 113, ox + 85, 81, PINK, 7, 13) + carrow(ox + 85, 204, ox + 85, 171, SKY, 4, 10) + carrow(ox + 168, 142, ox + 114, 142, AMB, 4, 10) + ct(ox + 174, 146, 'W', AMB, 'start', 13, True)
    b += ct(ox + 70, 102, 'Q_h', PINK, 'end', 13, True) + ct(ox + 70, 194, 'Q_c', SKY, 'end', 13, True) + t(ox + 85, 260, nm, 'ti', 'middle')
b += notes(590, 100, ['*Q_h = W + Q_c', '*e = W/Q_h', '*e ≤ 1 − T_c/T_h'])
figC = fig(4, svg(720, 272, 'A heat engine passing heat from hot to cold and giving work, and a refrigerator using work to move heat from cold to hot', b), 'The energy arrows must balance. A refrigerator is an engine run backward: work moves heat from cold to hot.')

b = t(20, 26, 'Speeds of nitrogen molecules', 'ti')
ox, oy, w, h = 60, 60, 380, 160; M = .028
def f(v, T): a = M / (2 * R * T); return 4 * math.pi * (a / math.pi) ** 1.5 * v * v * math.exp(-a * v * v)
X = lambda v: ox + w * v / 2000; Y = lambda p: oy + h - p * 72000
b += axes(ox, oy, w, h, 'speed (m/s)', 'share of molecules')
for T, c in ((300, SKY), (1000, PINK)):
    P = [(X(v), Y(f(v, T))) for v in range(0, 2001, 25)]; b += cpoly(P, c) + fillp([(X(0), Y(0))] + P + [(X(2000), Y(0))], c, .12)
    vr = math.sqrt(3 * R * T / M); b += col(X(vr), Y(0), X(vr), Y(f(vr, T)), c, 1.6, '4 4')
for v in (500, 1000, 1500): b += t(X(v), oy + h + 16, str(v), 'sm', 'middle')
b += ct(X(560), Y(.0019), '300 K, v_rms = %d m/s' % round(math.sqrt(3 * R * 300 / M)), SKY) + ct(X(1080), Y(.0009), '1000 K, v_rms = %d m/s' % round(math.sqrt(3 * R * 1000 / M)), PINK)
b += notes(480, 90, ['*average K = (3/2)k_B T', '*v_rms = √(3RT/M)', 'hotter: faster and more', 'spread out', 'lighter gas: faster'])
figA = fig(2, svg(700, 250, 'Distribution of molecular speeds in nitrogen at 300 kelvin, narrow and tall, and at 1000 kelvin, wide and shifted to higher speed', b), 'Molecules at one temperature have many different speeds. Temperature fixes only the average kinetic energy. Dashed lines: v_rms.')

Wi = 2 * R * 300 * math.log(3)
html = f'''<h4>What this chapter is for</h4>
<p>Rub your hands and they warm up; energy that seems to vanish into friction turns up as temperature. <b>Thermodynamics</b> tracks that energy. It says how much heat is needed to warm or melt things, how gases push pistons, and why no engine can turn all its heat into work. This chapter is a broad first tour. Physics 2 takes each topic further.</p>

<h4>1. Temperature and heat</h4>
<p><b>Temperature</b> measures the average random kinetic energy of the molecules. <b>Heat</b> Q is energy on the move because of a temperature difference. A body contains internal energy, not “heat”. Use kelvin, T = T(°C) + 273.15, in every formula that has T by itself. A <b>difference</b> ΔT is the same in K and °C.</p>
{eq('Q = mcΔT (temperature changes)', 'Q = mL (phase changes)')}
{fig1}
{table(['Substance', 'c, J/(kg·K)', 'Latent heat, J/kg'], ['water', '4186', 'L_v = 2.26 × 10⁶'], ['ice', '2090', 'L_f = 3.34 × 10⁵'], ['aluminum', '900', ''], ['copper', '385', ''])}
<p><b>Mixtures.</b> In an insulated container the heats add to zero, ΣQ = 0. If ice is present, <b>first</b> check whether there is enough heat to melt all of it.</p>
<p><b>Heat moves</b> in three ways: conduction through a material, H = κAΔT/L in watts; convection, carried by a moving fluid; and radiation, H = εσAT⁴, which needs no material at all.</p>

<h4>2. The ideal gas</h4>
{eq('PV = nRT = Nk_B T', 'R = 8.314 J/(mol·K)')}
<p>For a fixed amount of gas, P₁V₁/T₁ = P₂V₂/T₂. Molecules that bounce off the walls make the pressure, and working out the average gives</p>
{eq('KE_avg = (3/2)k_B T', 'v_rms = √(3RT/M)')}
{figA}
<p>M is the molar mass in <b>kg/mol</b>. For a monatomic gas the internal energy is all motion, U = (3/2)nRT. It depends on T only.</p>

<h4>3. The first law</h4>
{eq('ΔU = Q − W')}
<p>Q is heat <b>into</b> the gas and W is work done <b>by</b> the gas. It is energy conservation. The work is W = ∫P dV, the area under the path on a PV graph.</p>
{figB}
<p>ΔU depends only on the end states, but Q and W depend on the path. Around a closed loop ΔU = 0, and the net work equals the area inside the loop. For heating at constant volume Q = nC_vΔT; at constant pressure Q = nC_pΔT, with C_p = C_v + R. The ratio γ = C_p/C_v is 5/3 for a monatomic gas and about 1.4 for air.</p>

<h4>4. The second law</h4>
<p>Heat flows by itself only from hot to cold. No engine that runs in a cycle can turn all of its heat into work.</p>
{figC}
<p>The best possible engine between two temperatures is the <b>Carnot</b> engine, with e = 1 − T_c/T_h in kelvin. The deeper statement uses <b>entropy</b>: ΔS = ∫dQ/T along a reversible path. For an isolated system ΔS ≥ 0. Useful forms are ΔS = Q/T at constant temperature, mc ln(T₂/T₁) for warming, and nR ln(V₂/V₁) for an ideal gas at constant T.</p>

<h4>5. Worked examples</h4>
''' + ex(1, 'From ice to steam', 'How much heat turns 1.0 kg of ice at −20 °C into steam at 100 °C?', '2090(20) + 3.34 × 10⁵ + 4186(100) + 2.26 × 10⁶ = 0.042 + 0.334 + 0.419 + 2.26 = <b>3.05 MJ</b>.') \
 + ex(2, 'Hot metal in water', 'A 0.25 kg aluminum block at 150 °C is dropped into 0.60 kg of water at 20 °C.', f'0.25(900)(T − 150) + 0.60(4186)(T − 20) = 0. T = (33 750 + 50 232)/(225 + 2511.6) = <b>{(33750 + 50232) / 2736.6:.1f} °C</b>. Water’s large c keeps the change small.') \
 + ex(3, 'Not enough heat', '0.20 kg of ice at 0 °C goes into 0.50 kg of water at 20 °C.', 'Heat available: 0.50(4186)(20) = 41.9 kJ. Needed to melt it all: 66.8 kJ. Not enough, so the end is <b>0 °C</b> with 41 860/3.34 × 10⁵ = 0.125 kg melted and <b>75 g of ice left</b>.') \
 + ex(4, 'Window', 'Find the heat lost through a 1.5 m² window 4.0 mm thick (κ = 0.80 W/(m·K)) with its surfaces at 12 °C and 8 °C.', 'H = 0.80(1.5)(4)/0.0040 = <b>1200 W</b>. Air layers next to the glass do most of the insulating; without them the loss would be far worse.') \
 + ex(5, 'Tire', 'A tire has 2.2 atm <b>gauge</b> at 10 °C. Find its gauge pressure at 40 °C (same volume).', f'Use absolute pressure and kelvin: P₂ = 3.2(313/283) = {3.2 * 313 / 283:.2f} atm, or <b>{3.2 * 313 / 283 - 1:.1f} atm gauge</b>.') \
 + ex(6, 'Isothermal expansion', '2.0 mol of gas at 300 K triples its volume at constant temperature.', f'W = nRT ln 3 = 2.0(8.314)(300)(1.099) = <b>{Wi / 1000:.2f} kJ</b>. ΔU = 0, so Q = W. ΔS = Q/T = <b>{Wi / 300:.1f} J/K</b>.') \
 + ex(7, 'Isobaric expansion', 'A monatomic gas at 1.0 × 10⁵ Pa expands from 0.020 to 0.030 m³ at constant pressure.', 'W = PΔV = <b>1000 J</b>. ΔU = (3/2)nRΔT = (3/2)PΔV = <b>1500 J</b>. Q = <b>2500 J</b>. Only 40% of the heat became work.') \
 + ex(8, 'Adiabatic compression', 'Air (γ = 1.4) at 300 K is squeezed to 1/15 of its volume, as in a diesel engine.', f'TV<sup>γ−1</sup> is constant: T₂ = 300(15)<sup>0.4</sup> = <b>{300 * 15 ** .4:.0f} K</b>, hot enough to light the fuel with no spark.') \
 + ex(9, 'Engine', 'An engine takes 2000 J from a source at 600 K and gives out 1400 J at 300 K each cycle.', 'W = <b>600 J</b>, e = <b>30%</b>. Carnot limit: 1 − 300/600 = 50%. Allowed. Entropy per cycle: −2000/600 + 1400/300 = <b>+1.33 J/K</b>, positive as it must be.') + f'''
<h4>6. Common mistakes</h4>
{ul('Celsius in PV = nRT, in the Carnot formula or in ln(T₂/T₁).', 'Gauge pressure in the gas law.', 'Assuming that all the ice melts.', 'Sign errors in the first law. If the gas is compressed, W by the gas is negative and ΔU goes up.', 'Thinking that adiabatic means constant temperature. It means Q = 0; the temperature changes.', 'M in g/mol inside v_rms.')}
<h4>7. Check yourself</h4>
{ul('Which burns worse, water at 100 °C or steam at 100 °C? (Steam: it also releases 2.26 MJ/kg as it condenses.)', 'A gas expands into an empty insulated box. What happens to T of an ideal gas? (No change: Q = 0 and W = 0.)', 'Can you cool a kitchen by leaving the refrigerator door open? (No; it gives out Q_c plus W behind it.)', 'The absolute temperature doubles. What happens to v_rms? (Up by √2.)')}
<h4>Summary</h4>
<p>Q = mcΔT or mL, with ΣQ = 0 in an insulated mixture. PV = nRT, and temperature is average kinetic energy, (3/2)k_B T. First law: ΔU = Q − W with W = ∫P dV. Second law: the entropy of an isolated system never falls, so e ≤ 1 − T_c/T_h. Use kelvin and absolute pressure.</p>
'''
finish('heat', html)
