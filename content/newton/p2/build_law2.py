# builds law2.html: full chapter notes for Newton Physics 2, Ch 20 (the second law: engines, refrigerators and entropy). Run from this folder.
import math
from figs import *

PK = '#f472b6'

def device(cx, title, fridge=False, qc=True, w_on=True, cross=False):
    """energy-flow diagram centred at cx: hot reservoir on top, cold below, device in the middle"""
    s = rect(cx - 110, 30, 220, 34, 'body', 6) + t(cx, 52, 'hot reservoir, T_H', 'sm', 'middle')
    if qc:
        s += rect(cx - 110, 216, 220, 34, 'body', 6) + t(cx, 238, 'cold reservoir, T_C', 'sm', 'middle')
    else:
        s += rect(cx - 110, 216, 220, 34, 'body', 6) + t(cx, 238, 'cold reservoir, T_C', 'sm', 'middle')
    s += circle(cx, 140, 30, 'body') + t(cx, 144, 'engine' if not fridge else 'fridge', 'sm', 'middle')
    if not fridge:
        s += arrow(cx, 66, cx, 108, 'c3', PK) + t(cx + 8, 92, 'Q_H', 'sm')
        if qc:
            s += arrow(cx, 172, cx, 214, 'c1', 'dt') + t(cx + 8, 198, '|Q_C|', 'sm')
        if w_on:
            s += arrow(cx + 32, 140, cx + 100, 140, 'c2', 'dt2') + t(cx + 66, 132, 'W', 'sm', 'middle')
    else:
        s += arrow(cx, 108, cx, 66, 'c3', PK) + t(cx + 8, 92, '|Q_H|', 'sm')
        s += arrow(cx, 214, cx, 172, 'c1', 'dt') + t(cx + 8, 198, 'Q_C', 'sm')
        if w_on:
            s += arrow(cx + 100, 140, cx + 32, 140, 'c2', 'dt2') + t(cx + 66, 132, '|W|', 'sm', 'middle')
    if cross:
        s += line(cx - 100, 118, cx - 56, 162, 'c3') + line(cx - 56, 118, cx - 100, 162, 'c3')
    s += t(cx, 278, title, 'sm', 'middle')
    return s

# ---------- Figure 1: engine and refrigerator ----------
b = device(175, 'heat engine: Q_H = W + |Q_C|') + device(525, 'refrigerator: |Q_H| = |W| + Q_C', fridge=True)
fig1 = fig(1, svg(700, 290, 'Energy flow diagrams for a heat engine and a refrigerator', b),
           'Energy flow in a heat engine (left) and a refrigerator (right). The engine takes heat from the hot reservoir, turns part of it into work and dumps the rest into the cold reservoir. The refrigerator runs the other way: work is put in to move heat from cold to hot.')

# ---------- Figure 2: the two impossible devices ----------
b = device(175, 'impossible: all heat into work (Kelvin–Planck)', qc=False, cross=True)
b += device(525, 'impossible: cold to hot with no work (Clausius)', fridge=True, w_on=False, cross=True)
fig2 = fig(3, svg(700, 290, 'Two devices forbidden by the second law of thermodynamics', b),
           'The two classic statements of the second law say these machines cannot be built. Left: an engine that turns heat completely into work, with no heat rejected. Right: a refrigerator that moves heat from cold to hot with no work put in. If either existed, the other could be built from it.')

# ---------- Figure 3: Otto cycle ----------
g, r = 1.4, 6.0
ox, oy, w, h = 80, 30, 460, 220
X = lambda V: ox + w * V / 7.0
Y = lambda p: oy + h - h * p / 26.0
pa, pb = 1.0, r ** g
pc, pd = 2 * pb, 2.0
b = axes(ox, oy, w, h, 'V', 'p')
b += curve(lambda V: pa * (r / V) ** g, r, 1, X, Y, 80, 'c1') + curve(lambda V: pd * (r / V) ** g, 1, r, X, Y, 80, 'c1')
b += line(X(1), Y(pb), X(1), Y(pc), 'c3') + line(X(r), Y(pd), X(r), Y(pa), 'c2')
b += arrow(X(1), Y(pb + 4), X(1), Y(pb + 7), 'c3', PK, 11) + arrow(X(r), Y(1.75), X(r), Y(1.2), 'c2', 'dt2', 9)
b += arrow(X(2.0), Y(pd * (r / 2.0) ** g), X(2.3), Y(pd * (r / 2.3) ** g), 'c1', 'dt', 11)
b += arrow(X(2.3), Y(pa * (r / 2.3) ** g), X(2.0), Y(pa * (r / 2.0) ** g), 'c1', 'dt', 11)
for (V, p, lab, dx, dy) in ((r, pa, 'a', 8, 6), (1, pb, 'b', -16, 4), (1, pc, 'c', -16, 4), (r, pd, 'd', 8, -4)):
    b += circle(X(V), Y(p), 4, 'dt') + t(X(V) + dx, Y(p) + dy, lab, 'sm')
lx = X(3.2)
for i, txt in enumerate(('a → b: adiabatic compression', 'b → c: fuel burns, Q_H in', 'c → d: power stroke (adiabatic)', 'd → a: exhaust, Q_C out')):
    b += t(lx, oy + 14 + 18 * i, txt, 'sm')
b += line(X(1), oy + h, X(1), oy + h + 5, 'ax') + line(X(r), oy + h, X(r), oy + h + 5, 'ax')
b += t(X(1), oy + h + 18, 'V', 'sm', 'middle') + t(X(r), oy + h + 18, 'rV', 'sm', 'middle')
fig3 = fig(2, svg(660, 280, 'The Otto cycle on a pressure against volume diagram', b),
           'The Otto cycle, an idealized gasoline engine, drawn to scale for r = 6 and γ = 1.4. Two adiabats (compression a → b, power stroke c → d) and two constant-volume steps (burning fuel b → c, exhaust d → a). Its efficiency depends only on the compression ratio r.')

# ---------- Figure 4: Carnot cycle ----------
g = 5.0 / 3.0
TH, TC = 4.0, 2.0
Va, Vb = 1.0, 2.0
Vc, Vd = Vb * (TH / TC) ** (1 / (g - 1)), Va * (TH / TC) ** (1 / (g - 1))
ox, oy, w, h = 80, 30, 460, 220
X = lambda V: ox + w * V / 6.5
Y = lambda p: oy + h - h * p / 4.4
b = axes(ox, oy, w, h, 'V', 'p')
b += curve(lambda V: TH / V, 0.95, 6.3, X, Y, 80, 'gr') + curve(lambda V: TC / V, 0.6, 6.3, X, Y, 80, 'gr')
b += curve(lambda V: TH / V, Va, Vb, X, Y, 60, 'c3') + curve(lambda V: TC / V, Vd, Vc, X, Y, 60, 'c1')
b += curve(lambda V: (TH / Vb) * (Vb / V) ** g, Vb, Vc, X, Y, 60, 'c2') + curve(lambda V: (TH / Va) * (Va / V) ** g, Va, Vd, X, Y, 60, 'c2')
b += arrow(X(1.45), Y(TH / 1.45), X(1.6), Y(TH / 1.6), 'c3', PK, 11)
b += arrow(X(4.2), Y(TC / 4.2), X(4.0), Y(TC / 4.0), 'c1', 'dt', 11)
pbc = lambda V: (TH / Vb) * (Vb / V) ** g
pda = lambda V: (TH / Va) * (Va / V) ** g
b += arrow(X(3.3), Y(pbc(3.3)), X(3.6), Y(pbc(3.6)), 'c2', 'dt2', 11) + arrow(X(2.1), Y(pda(2.1)), X(1.9), Y(pda(1.9)), 'c2', 'dt2', 11)
for (V, T, lab, dx, dy) in ((Va, TH, 'a', -14, -2), (Vb, TH, 'b', 6, -6), (Vc, TC, 'c', 6, -6), (Vd, TC, 'd', -6, 18)):
    b += circle(X(V), Y(T / V), 4, 'dt') + t(X(V) + dx, Y(T / V) + dy, lab, 'sm')
lx = X(3.4)
for i, txt in enumerate(('a → b: isothermal at T_H, Q_H in', 'b → c: adiabatic expansion', 'c → d: isothermal at T_C, Q_C out', 'd → a: adiabatic compression')):
    b += t(lx, oy + 14 + 18 * i, txt, 'sm')
fig4 = fig(4, svg(660, 280, 'The Carnot cycle made of two isotherms and two adiabats', b),
           'The Carnot cycle: isothermal expansion at T<sub>H</sub> (a → b), adiabatic expansion to T<sub>C</sub> (b → c), isothermal compression at T<sub>C</sub> (c → d) and adiabatic compression back to T<sub>H</sub> (d → a). Every step is reversible, and heat only flows at the two reservoir temperatures. The faint curves are the full isotherms.')

# ---------- Figure 5: microstates of four molecules ----------
ox, oy, w, h = 90, 30, 460, 190
counts = [1, 4, 6, 4, 1]
labs = ['4 | 0', '3 | 1', '2 | 2', '1 | 3', '0 | 4']
b = axes(ox, oy, w, h, '', 'w') + t(ox + w / 2, oy + h + 36, 'molecules in left half | right half', 'sm', 'middle')
bw = 54
for i, (c, lab) in enumerate(zip(counts, labs)):
    x = ox + 30 + i * 88
    hh = h * c / 7.0
    b += rect(x, oy + h - hh, bw, hh, 'fl', 2) + t(x + bw / 2, oy + h - hh - 6, str(c), 'sm', 'middle') + t(x + bw / 2, oy + h + 16, lab, 'sm', 'middle')
b += t(ox + w - 4, oy + 10, '4 molecules, 16 microstates', 'sm', 'end') + t(ox + w - 4, oy + 26, 'spread out evenly: most likely', 'sm', 'end')
fig5 = fig(5, svg(620, 275, 'Number of ways to arrange four molecules between the two halves of a box', b),
           'Four molecules in a box, each in the left or right half. There is only 1 way to have all four on the left, but 6 ways to have two on each side. With 10<sup>23</sup> molecules the even split is so overwhelmingly more likely that the gas is never seen gathered in one half.')

html = '''<h4>What this chapter is for</h4>
<p>The first law says energy is conserved, but it does not say which way things go. A hot cup of coffee cools in a room; it never warms up by drawing heat from the cooler air, even though that would conserve energy just as well. A spinning wheel slows down by friction and gets warm; a warm wheel never starts spinning on its own. This chapter is about that one-way character of nature. It leads to the <b>second law of thermodynamics</b>, to a hard limit on how efficient any engine can be, and to a new state function, <b>entropy</b>, that measures how far a system has moved in the direction nature prefers.</p>
<p>By the end you should be able to: find the efficiency of an engine and the coefficient of performance of a refrigerator or heat pump; analyze the Otto and Carnot cycles; state the second law in its engine, refrigerator and entropy forms; compute entropy changes for common processes; and explain entropy in terms of the number of microscopic arrangements.</p>

<h4>1. Which way do processes go?</h4>
<p>Processes that happen on their own in nature are <b>irreversible</b>: heat flowing from hot to cold, a gas rushing into a vacuum, friction turning motion into internal energy, two liquids mixing. You can reverse them only by doing something else to the surroundings, such as putting in work.</p>
<p>A <b>reversible process</b> is an idealization: one that passes through equilibrium states the whole way, so that an infinitesimal change in conditions could send it back along the same path. A gas compressed very slowly by a frictionless piston, with heat flowing across temperature differences too small to measure, comes close. Reversible processes are the limit that real processes approach but never reach, and they turn out to give the best possible performance for any machine.</p>

<h4>2. Heat engines</h4>
<p>A <b>heat engine</b> is any device that turns part of the heat it takes in into mechanical work and then returns to its starting state, so it can repeat the process. A car engine, a steam turbine in a power plant and a jet engine are all heat engines. The working substance (a gas, or water and steam) goes through a cycle, so its ΔU = 0 every cycle.</p>
<p>Every engine works between a hot reservoir at T<sub>H</sub> (burning fuel, a reactor) and a cold reservoir at T<sub>C</sub> (the surrounding air, a river). Per cycle it takes in heat Q<sub>H</sub>, does work W, and rejects heat |Q<sub>C</sub>| to the cold reservoir. With ΔU = 0 the first law gives</p>
<div class="lb-eq">W = Q<sub>H</sub> − |Q<sub>C</sub>| &nbsp;&nbsp;&nbsp;&nbsp; e = W/Q<sub>H</sub> = 1 − |Q<sub>C</sub>|/Q<sub>H</sub></div>
<p>The <b>thermal efficiency</b> e is the fraction of the input heat that becomes work: what you get divided by what you pay for. In this chapter Q<sub>C</sub> is a negative number (heat leaves the working substance), so the absolute value signs keep the bookkeeping clear.</p>
''' + fig1 + '''

<h4>3. Internal-combustion engines</h4>
<p>In a gasoline engine a mixture of air and fuel is drawn into a cylinder, compressed, ignited by a spark, and the hot gas pushes the piston out (the power stroke) before the exhaust is pushed out and the cycle repeats. The <b>Otto cycle</b> idealizes this with four steps for an ideal gas: adiabatic compression from volume rV to V, heating at constant volume (the fuel burns so fast the piston barely moves), adiabatic expansion back to rV, and cooling at constant volume. The number r is the <b>compression ratio</b>.</p>
''' + fig3 + '''
<p>The heat comes in during b → c and leaves during d → a, both at constant volume, so Q<sub>H</sub> = nC<sub>V</sub>(T<sub>c</sub> − T<sub>b</sub>) and |Q<sub>C</sub>| = nC<sub>V</sub>(T<sub>d</sub> − T<sub>a</sub>). On the adiabats TV<sup>γ−1</sup> is constant, which gives T<sub>b</sub> = T<sub>a</sub>r<sup>γ−1</sup> and T<sub>c</sub> = T<sub>d</sub>r<sup>γ−1</sup>. Putting these into e = 1 − |Q<sub>C</sub>|/Q<sub>H</sub>, the temperatures cancel and</p>
<div class="lb-eq">e<sub>Otto</sub> = 1 − 1/r<sup>γ−1</sup></div>
<p>A higher compression ratio means a more efficient engine. With r = 8 and γ = 1.4 the ideal efficiency is 56%; real gasoline engines reach about 35% because of friction, heat loss to the cylinder walls and incomplete combustion. The compression ratio of a gasoline engine is limited because the mixture heats up as it is compressed and can ignite too early (knocking). The <b>Diesel cycle</b> avoids this by compressing air alone, to r of 15 to 20, and spraying fuel in at the top of the stroke, where the hot air ignites it.</p>

<h4>4. Refrigerators and heat pumps</h4>
<p>A <b>refrigerator</b> is a heat engine run backward. It takes heat Q<sub>C</sub> from the cold inside of the fridge, needs work |W| from the electric motor, and dumps |Q<sub>H</sub>| = Q<sub>C</sub> + |W| into the kitchen (feel the coils at the back). What you want is heat removed; what you pay for is work. So the measure of performance is the <b>coefficient of performance</b>:</p>
<div class="lb-eq">K = Q<sub>C</sub>/|W| = Q<sub>C</sub>/(|Q<sub>H</sub>| − Q<sub>C</sub>)</div>
<p>K is usually larger than 1; a typical kitchen refrigerator has K around 2 to 3. A <b>heat pump</b> is the same machine used to warm a house: it pulls heat from the cold outdoors and delivers it inside. Now what you want is the heat delivered, so its coefficient of performance is |Q<sub>H</sub>|/|W|, which is always larger than 1. That is why a heat pump can deliver three or four joules of heat to a house for every joule of electricity, while an electric heater delivers just one.</p>
<p>In practice the working fluid in a refrigerator is a refrigerant that evaporates in coils inside the cold space (absorbing its latent heat), is compressed by the motor, and condenses in coils outside (releasing latent heat), then passes through an expansion valve and starts again.</p>

<h4>5. The second law of thermodynamics</h4>
<p>Experience with real engines and refrigerators sums up in two statements, which turn out to say the same thing:</p>
<ul>
<li><b>Engine statement (Kelvin–Planck)</b>: no process is possible whose only result is to take heat from a reservoir and turn it completely into work. Every engine must reject some heat to a colder reservoir, so e &lt; 1.</li>
<li><b>Refrigerator statement (Clausius)</b>: no process is possible whose only result is to move heat from a colder body to a hotter one. Heat does not flow uphill without work being put in, so a refrigerator needs a motor.</li>
</ul>
''' + fig2 + '''
<p>The two statements are equivalent. If you had a perfect engine, you could use its work to drive an ordinary refrigerator; the pair together would move heat from cold to hot with nothing else happening, breaking the Clausius statement. And if you had a perfect refrigerator, you could pair it with an ordinary engine so that the heat the engine rejects is carried straight back up, making a perfect engine. Break one statement and you break the other.</p>
<p>Notice what the second law does not say: it does not say e is small, or that engines are wasteful because of poor design. It says that even a flawless engine must reject heat. The next section finds exactly how much.</p>

<h4>6. The Carnot cycle: the best possible engine</h4>
<p>To get the most work from heat flowing between two reservoirs, an engine must avoid every irreversible step. In particular, heat must never flow across a finite temperature difference: the working substance must be at T<sub>H</sub> while it takes in heat and at T<sub>C</sub> while it rejects heat, and in between it must change temperature without exchanging heat. That gives a unique cycle, invented by Sadi Carnot in 1824: two isotherms joined by two adiabats.</p>
''' + fig4 + '''
<p>For an ideal gas the analysis is short. On the isotherms ΔU = 0, so Q = W: Q<sub>H</sub> = nRT<sub>H</sub> ln(V<sub>b</sub>/V<sub>a</sub>) and Q<sub>C</sub> = nRT<sub>C</sub> ln(V<sub>d</sub>/V<sub>c</sub>), which is negative. On the adiabats T<sub>H</sub>V<sub>b</sub><sup>γ−1</sup> = T<sub>C</sub>V<sub>c</sub><sup>γ−1</sup> and T<sub>H</sub>V<sub>a</sub><sup>γ−1</sup> = T<sub>C</sub>V<sub>d</sub><sup>γ−1</sup>; dividing them gives V<sub>b</sub>/V<sub>a</sub> = V<sub>c</sub>/V<sub>d</sub>. The logarithms cancel and</p>
<div class="lb-eq">|Q<sub>C</sub>|/Q<sub>H</sub> = T<sub>C</sub>/T<sub>H</sub> &nbsp;&nbsp;&nbsp;&nbsp; e<sub>Carnot</sub> = 1 − T<sub>C</sub>/T<sub>H</sub></div>
<p>Run backward, the same cycle is the best possible refrigerator, with K<sub>Carnot</sub> = T<sub>C</sub>/(T<sub>H</sub> − T<sub>C</sub>).</p>
<p>Three things make this result important:</p>
<ul>
<li><b>No engine can beat it.</b> If an engine more efficient than a Carnot engine existed, it could drive a Carnot refrigerator and the pair would move heat from cold to hot with no work, breaking the second law. So every engine working between T<sub>H</sub> and T<sub>C</sub> has e ≤ 1 − T<sub>C</sub>/T<sub>H</sub>, and every reversible engine between them has exactly that efficiency, whatever its working substance.</li>
<li><b>Temperatures must be in kelvin.</b> The formula comes from absolute temperatures. A power plant with steam at 500°C and cooling water at 30°C has e<sub>max</sub> = 1 − 303/773 = 0.61, not 1 − 30/500.</li>
<li><b>It defines temperature.</b> Because |Q<sub>C</sub>|/Q<sub>H</sub> = T<sub>C</sub>/T<sub>H</sub> for any reversible engine, temperature ratios can be defined by heat ratios, with no reference to any material. This is the Kelvin temperature scale, and it matches the ideal-gas scale of Chapter 17. Absolute zero is the temperature at which a Carnot engine would reject no heat at all, which the second law says cannot be reached.</li>
</ul>

<h4>7. Entropy</h4>
<p>The Carnot result can be rewritten as Q<sub>H</sub>/T<sub>H</sub> + Q<sub>C</sub>/T<sub>C</sub> = 0, with Q<sub>C</sub> negative. In other words, around a reversible cycle the sum of Q/T is zero. Any reversible cycle can be built from many thin Carnot cycles, so for every reversible cycle ∮dQ/T = 0. That is exactly the property of a state function: its total change around a closed loop is zero. The quantity whose change is dQ/T is called <b>entropy</b>, S:</p>
<div class="lb-eq">dS = dQ/T &nbsp;&nbsp;&nbsp;&nbsp; ΔS = ∫<sub>1</sub><sup>2</sup> dQ/T &nbsp; (along a reversible path)</div>
<p>Its unit is J/K. Because S is a state function, ΔS between two states is the same no matter how the system actually got there, even by an irreversible process. To compute it, invent any convenient <i>reversible</i> path between the same two states and integrate dQ/T along that.</p>
<p>The cases that come up most:</p>
<ul>
<li><b>Constant temperature</b> (melting, boiling, a large reservoir): ΔS = Q/T. Melting mass m: ΔS = mL<sub>f</sub>/T.</li>
<li><b>Heating with constant specific heat</b>: dQ = mc dT, so ΔS = mc ln(T₂/T₁). Cooling gives a negative ΔS.</li>
<li><b>Ideal gas, any change</b>: ΔS = nC<sub>V</sub> ln(T₂/T₁) + nR ln(V₂/V₁). An isothermal expansion gives nR ln(V₂/V₁); so does a free expansion between the same states, even though no heat flows in a free expansion, because ΔS depends only on the end states.</li>
<li><b>Reversible adiabatic process</b>: dQ = 0, so ΔS = 0. That is why a reversible adiabatic process is also called isentropic.</li>
</ul>
<p>Now the key fact. Take an isolated system (or the system plus everything it interacts with) and add up the entropy changes of every part. For any reversible process the total is zero. For any irreversible process the total is positive. It is never negative:</p>
<div class="lb-eq">ΔS<sub>total</sub> ≥ 0</div>
<p>This is the second law in its most general form. The entropy of one part can decrease (water freezing in a freezer loses entropy), but only if some other part gains at least as much (the kitchen, which receives the heat the freezer pumps out). Heat Q flowing from a body at T<sub>H</sub> to one at T<sub>C</sub> is a clear example: the hot body loses Q/T<sub>H</sub>, the cold body gains Q/T<sub>C</sub>, and since T<sub>C</sub> &lt; T<sub>H</sub> the gain wins. Heat flowing the other way would decrease the total entropy, which is why it never happens on its own.</p>

<h4>8. What entropy means: counting arrangements</h4>
<p>Why should a number built from dQ/T always increase? The answer comes from the molecules. A <b>macrostate</b> is what you can measure: pressure, volume, temperature. A <b>microstate</b> is a complete description of where every molecule is and how it moves. Many different microstates look the same from outside. Let w be the number of microstates that give a particular macrostate. Boltzmann showed that</p>
<div class="lb-eq">S = k ln w</div>
''' + fig5 + '''
<p>With four molecules in a box, the &quot;all on the left&quot; macrostate has only one arrangement, while &quot;two on each side&quot; has six. Molecules move randomly, so the system spends most of its time in the macrostates with the most arrangements. With N molecules the number of arrangements for the even split grows roughly like 2<sup>N</sup>, and for N ≈ 10<sup>23</sup> the chance of seeing all the gas in one half is so small that it never happens in the age of the universe.</p>
<p>The formula reproduces the result for a free expansion. When N molecules spread from V into 2V, each molecule has twice as many places to be, so w grows by a factor 2<sup>N</sup> and ΔS = k ln 2<sup>N</sup> = Nk ln 2 = nR ln 2, exactly what the macroscopic calculation gives. Entropy increases because systems move toward the macrostates that can happen in the most ways. &quot;Disorder&quot; is a useful word for this, as long as you remember that it means &quot;number of arrangements.&quot;</p>

<h4>9. A routine that works</h4>
<ol>
<li>For an engine or refrigerator, draw the energy-flow diagram first and write Q<sub>H</sub> = W + |Q<sub>C</sub>| (engine) or |Q<sub>H</sub>| = |W| + Q<sub>C</sub> (refrigerator).</li>
<li>Decide what you want and what you pay for: e = W/Q<sub>H</sub>, K = Q<sub>C</sub>/|W|, heat pump |Q<sub>H</sub>|/|W|.</li>
<li>If the question asks for the best possible performance, use the Carnot formulas with kelvin temperatures.</li>
<li>For entropy, pick a reversible path between the end states and integrate dQ/T. Add up every part of the system to check ΔS<sub>total</sub> ≥ 0.</li>
<li>Per-cycle and per-second quantities go together: power = (work per cycle) × (cycles per second).</li>
</ol>

<h4>10. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · An engine's efficiency and power</b>An engine takes in 5000 J of heat and rejects 3500 J each cycle, running at 20 cycles per second. Find its efficiency and power output.
<p>W = Q<sub>H</sub> − |Q<sub>C</sub>| = 5000 − 3500 = 1500 J per cycle, so e = 1500/5000 = 0.30. Power = (1500 J)(20 s<sup>−1</sup>) = 30.0 kW. Fuel must supply heat at 100 kW, and 70 kW goes out as waste heat.</p></div>
<div class="lb-ex"><b>Example 2 · The Carnot limit</b>A reversible engine runs between 650 K and 290 K and takes in 4000 J per cycle. Find its efficiency, the work per cycle and the heat rejected.
<p>e = 1 − 290/650 = 0.554. W = (0.554)(4000) = 2.22 kJ, and |Q<sub>C</sub>| = 4000 − 2215 = 1.78 kJ. Check: |Q<sub>C</sub>|/Q<sub>H</sub> = 1785/4000 = 0.446 = 290/650. No real engine between these temperatures can do better.</p></div>
<div class="lb-ex"><b>Example 3 · A refrigerator</b>A freezer keeps its inside at −5°C in a 25°C kitchen. (a) What is the best possible coefficient of performance? (b) A real freezer with K = 3.0 removes heat from its inside at 150 W. How much electric power does it use, and how much heat goes into the kitchen?
<p>(a) K<sub>Carnot</sub> = T<sub>C</sub>/(T<sub>H</sub> − T<sub>C</sub>) = 268/30 = 8.9. (b) |W|/t = (150 W)/3.0 = 50 W, and the kitchen receives 150 + 50 = 200 W. Running a refrigerator with its door open warms the kitchen.</p></div>
<div class="lb-ex"><b>Example 4 · Ideal efficiency of a gasoline engine</b>Find the Otto-cycle efficiency for a compression ratio of 9.0 with γ = 1.40.
<p>e = 1 − 1/9.0<sup>0.40</sup> = 1 − 1/2.41 = 0.585, or 58.5%. A real engine with this compression ratio reaches roughly half of that.</p></div>
<div class="lb-ex"><b>Example 5 · Entropy of melting and of heating</b>Find the entropy change when 0.500 kg of ice melts at 0°C, and when 1.00 kg of water is heated from 20°C to 80°C. (L<sub>f</sub> = 334 kJ/kg, c = 4190 J/kg·K.)
<p>Melting is at constant T: ΔS = mL<sub>f</sub>/T = (0.500)(334 × 10³)/273 = 611 J/K. Heating changes T, so integrate: ΔS = mc ln(T₂/T₁) = (1.00)(4190) ln(353/293) = 780 J/K. Using Q/T with an average temperature gives nearly the same number here, but the logarithm is the correct form.</p></div>
<div class="lb-ex"><b>Example 6 · Mixing hot and cold water</b>1.00 kg of water at 80°C is mixed with 1.00 kg at 20°C in an insulated container. Find the total entropy change.
<p>The final temperature is 50°C (323 K). Hot water: ΔS = (1.00)(4190) ln(323/353) = −372 J/K. Cold water: ΔS = (1.00)(4190) ln(323/293) = +408 J/K. Total: +36 J/K. The same heat left the hot water as entered the cold water, but it was worth more entropy at the lower temperature. The positive total is the signature of an irreversible process: the two halves will never separate back into hot and cold by themselves.</p></div>

<h4>11. Check yourself</h4>
<ul>
<li>Why must every heat engine reject some heat to a cold reservoir?</li>
<li>Could a refrigerator be used to cool a closed kitchen by leaving its door open? Why or why not?</li>
<li>Which raises the Carnot efficiency more: raising T<sub>H</sub> by 10 K or lowering T<sub>C</sub> by 10 K?</li>
<li>Why can a heat pump deliver more heat than the electric energy it uses, without breaking energy conservation?</li>
<li>Water freezes in a freezer and its entropy decreases. Why does this not break the second law?</li>
<li>In a free expansion no heat flows. Why is ΔS still positive?</li>
</ul>

<h4>Summary</h4>
<p>Natural processes are irreversible and go one way. A heat engine takes Q<sub>H</sub>, does W and rejects |Q<sub>C</sub>|, with e = W/Q<sub>H</sub> = 1 − |Q<sub>C</sub>|/Q<sub>H</sub>; a refrigerator uses work to move heat from cold to hot, with K = Q<sub>C</sub>/|W|. The Otto cycle gives e = 1 − 1/r<sup>γ−1</sup>. The second law says no engine turns heat completely into work and no refrigerator works without work input. The reversible Carnot cycle is the best possible engine between two temperatures: e = 1 − T<sub>C</sub>/T<sub>H</sub>, K = T<sub>C</sub>/(T<sub>H</sub> − T<sub>C</sub>), kelvin only. Entropy, dS = dQ/T along a reversible path, is a state function; ΔS = Q/T at constant T, mc ln(T₂/T₁) for heating, nR ln(V₂/V₁) for an isothermal or free expansion. The total entropy of an isolated system never decreases. Microscopically, S = k ln w: systems move toward the macrostates with the most arrangements.</p>'''

open('law2.html', 'w', encoding='utf-8').write(html)
print('law2.html', len(html.split()), 'words (rough)')
