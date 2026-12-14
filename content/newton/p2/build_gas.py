# builds gas.html: full chapter notes for Newton Physics 2, Ch 18 (thermal properties of matter). Run from this folder.
import math
from figs import *

# ---------- Figure 1: isotherms ----------
ox, oy, w, h = 70, 30, 500, 210
X = lambda V: ox + w * V / 10.0
Y = lambda p: oy + h - h * p / 10.0
b = axes(ox, oy, w, h, 'V', 'p')
for k, cls, lab in ((6, 'c1', 'T₁'), (12, 'c2', 'T₂ = 2T₁'), (20, 'c3', 'T₃')):
    b += curve(lambda V: k / V, k / 9.5, 9.6, X, Y, 80, cls) + t(X(9.6) + 6, Y(k / 9.6) + 4, lab, 'sm')
b += circle(X(2), Y(3), 4, 'dt2') + circle(X(4), Y(3), 4, 'dt2') + line(X(2), Y(3), X(4), Y(3), 'gr', '4 3')
b += t(X(2) - 16, Y(3) + 14, 'A', 'sm') + t(X(4) + 7, Y(3) - 6, 'B', 'sm')
b += circle(X(3), Y(2), 4, 'dt') + circle(X(3), Y(4), 4, 'dt') + line(X(3), Y(2), X(3), Y(4), 'gr', '4 3')
b += t(X(3) + 7, Y(2) + 14, 'C', 'sm') + t(X(3) + 7, Y(4) - 6, 'D', 'sm')
b += t(X(4.6), Y(8.6), 'A → B: same p, T doubles, V doubles', 'sm') + t(X(4.6), Y(7.6), 'C → D: same V, T doubles, p doubles', 'sm')
fig1 = fig(1, svg(660, 270, 'Isotherms of an ideal gas on a pressure against volume diagram', b),
           'Isotherms of a fixed amount of ideal gas: on each curve pV = nRT is constant, so p ∝ 1/V. Hotter isotherms lie farther from the origin. Going from A to B (constant p) or from C to D (constant V) shows Charles’s and Gay-Lussac’s laws.')

# ---------- Figure 2: one molecule hitting a wall ----------
b = rect(90, 40, 360, 200, 'body', 6) + '<rect x="450" y="40" width="14" height="200" fill="var(--ly-mut,#94a3b8)"/>'
b += circle(330, 110, 9, 'dt') + arrow(330, 110, 430, 80) + t(370, 80, 'v before', 'sm', 'middle')
b += circle(330, 190, 9, 'dt') + arrow(330, 190, 230, 160) + t(270, 155, 'v after', 'sm', 'middle')
b += arrow(340, 220, 430, 220, 'c1', 'dt') + t(385, 236, '+v_x', 'sm', 'middle') + arrow(320, 220, 230, 220, 'c3', 'dt') + t(275, 236, '−v_x', 'sm', 'middle')
b += t(500, 110, 'wall area A', 'sm') + t(500, 140, 'each hit: Δp_x = 2mv_x', 'sm') + t(500, 160, 'v_y, v_z unchanged', 'sm') + t(500, 190, 'p = F/A = (1/3)(N/V)m(v²)_av', 'sm')
fig2 = fig(2, svg(700, 260, 'A gas molecule bouncing elastically off a container wall', b),
           'Kinetic theory in one picture. A molecule bounces elastically: its x-velocity reverses, so it gives the wall momentum 2mv<sub>x</sub> per hit. Adding up all the hits per second over area A gives the pressure.')

# ---------- Figure 3: Maxwell–Boltzmann speeds for N2 ----------
kB, m = 1.381e-23, 0.028 / 6.022e23
def fMB(v, T):
    a = m / (2 * math.pi * kB * T)
    return 4 * math.pi * a ** 1.5 * v * v * math.exp(-m * v * v / (2 * kB * T))
ox, oy, w, h = 70, 30, 520, 200
X = lambda v: ox + w * v / 1600.0
Y = lambda y: oy + h - h * y / 2.2e-3
b = axes(ox, oy, w, h, 'v (m/s)', 'f(v)')
for v in (0, 400, 800, 1200):
    b += t(X(v), oy + h + 16, '%d' % v, 'sm', 'middle')
for T, cls in ((300, 'c1'), (1000, 'c2')):
    b += curve(lambda v: fMB(v, T), 0, 1600, X, Y, 120, cls)
    vmp, vav, vrms = math.sqrt(2 * kB * T / m), math.sqrt(8 * kB * T / (math.pi * m)), math.sqrt(3 * kB * T / m)
    if T == 300:
        for v, lab, dy in ((vmp, 'v_mp', -8), (vav, 'v_av', -22), (vrms, 'v_rms', -36)):
            b += line(X(v), oy + h, X(v), Y(fMB(v, T)), 'gr', '3 3') + t(X(v) + 3, Y(fMB(vmp, T)) + dy, '%s %d' % (lab, v), 'sm')
b += t(X(520) + 20, Y(fMB(422, 300)) + 20, '300 K', 'sm') + t(X(900), Y(fMB(900, 1000)) - 8, '1000 K', 'sm')
fig3 = fig(3, svg(660, 260, 'Distribution of molecular speeds for nitrogen at 300 kelvin and 1000 kelvin', b),
           'The Maxwell–Boltzmann distribution of speeds for N₂. The area under each curve is 1. At 300 K the most probable speed is about 420 m/s, the average 476 m/s and the rms speed 517 m/s. Heating flattens the curve and shifts it to higher speeds.')

# ---------- Figure 4: phase diagram ----------
ox, oy, w, h = 80, 30, 480, 210
b = axes(ox, oy, w, h, 'T', 'p')
tp, cp = (ox + 170, oy + 150), (ox + 380, oy + 45)
b += poly([(ox + 20, oy + h - 5), (ox + 90, oy + 190), tp], 'c1')
b += poly([tp, (ox + 250, oy + 105), cp], 'c2')
b += poly([tp, (ox + 185, oy + 70), (ox + 200, oy + 5)], 'c3')
b += circle(*tp, 5, 'dt2') + t(tp[0] + 10, tp[1] + 16, 'triple point', 'sm') + circle(*cp, 5, 'dt2') + t(cp[0] + 8, cp[1] - 8, 'critical point', 'sm')
b += t(ox + 70, oy + 60, 'SOLID', 'ti') + t(ox + 250, oy + 60, 'LIQUID', 'ti') + t(ox + 300, oy + 175, 'VAPOR', 'ti')
b += t(ox + 40, oy + 175, 'sublimation', 'sm') + t(ox + 255, oy + 130, 'vaporization', 'sm') + t(ox + 205, oy + 25, 'fusion', 'sm')
b += line(ox, oy + 120, ox + w, oy + 120, 'gr', '5 4') + t(ox + w, oy + 114, 'a constant-pressure heating path', 'sm', 'end')
fig4 = fig(4, svg(620, 270, 'A pressure against temperature phase diagram with solid, liquid and vapor regions', b),
           'A typical pT phase diagram. Each line is a phase boundary where two phases coexist; all three meet at the triple point. Above the critical point liquid and vapor stop being distinct. Water is unusual: its fusion line tilts slightly to the left, so pressure can melt ice.')

html = '''<h4>What this chapter is for</h4>
<p>Chapter 17 treated temperature and heat as large-scale quantities you can measure with a thermometer and a calorimeter. This chapter looks underneath, at the molecules. The goal is to explain the ideal gas law, to see that temperature is really a measure of the average kinetic energy of molecules, and to predict heat capacities from that picture. The same ideas set up the first law of thermodynamics in Chapter 19, where ideal gases are the main example.</p>
<p>By the end you should be able to: use pV = nRT in moles or molecules with correct units; relate temperature to molecular kinetic energy and rms speed; explain where C<sub>V</sub> = 3R/2 and 5R/2 come from; estimate a mean free path; and read a phase diagram.</p>

<h4>1. Equations of state and the ideal gas law</h4>
<p>The large-scale state of a fixed amount of material is described by a few <b>state variables</b>: pressure p, volume V, temperature T and amount (mass m or moles n). They are not independent. An <b>equation of state</b> is the relation among them. For most materials it is complicated, but for a gas at low density it takes a strikingly simple form:</p>
<div class="lb-eq">pV = nRT, &nbsp;&nbsp; R = 8.314 J/mol·K</div>
<p>This is the <b>ideal gas law</b>. It holds for every gas when the molecules are far apart compared with their size and the temperature is well above the point where the gas would condense. Air at room conditions is close enough for nearly all purposes.</p>
<p>A <b>mole</b> is Avogadro’s number of particles, N<sub>A</sub> = 6.022 × 10<sup>23</sup>. The <b>molar mass</b> M is the mass of one mole (4.00 g/mol for helium, about 28.0 for N<sub>2</sub>, 32.0 for O<sub>2</sub>, 29 for air). So a sample of mass m<sub>total</sub> contains n = m<sub>total</sub>/M moles and N = nN<sub>A</sub> molecules. Dividing R by N<sub>A</sub> gives <b>Boltzmann’s constant</b>, the gas constant per molecule:</p>
<div class="lb-eq">k = R/N<sub>A</sub> = 1.381 × 10<sup>−23</sup> J/K &nbsp;&nbsp;&nbsp; pV = NkT</div>
<p>For a fixed amount of gas, nR is constant, so</p>
<div class="lb-eq">p<sub>1</sub>V<sub>1</sub>/T<sub>1</sub> = p<sub>2</sub>V<sub>2</sub>/T<sub>2</sub></div>
<p>which contains Boyle’s law (constant T: pV constant), Charles’s law (constant p: V ∝ T) and Gay-Lussac’s law (constant V: p ∝ T). Writing the law as p = (m<sub>total</sub>/V)(RT/M) also gives the density, ρ = pM/RT: at the same p and T, heavier gases are denser, which is why a helium balloon rises.</p>
''' + fig1 + '''
<div class="lb-note"><b>Units trip people up more than physics here.</b> T must be in kelvin. p must be <i>absolute</i> pressure, not gauge pressure (a tire gauge reads p − p<sub>atm</sub>). V must be in m³ (1 L = 10<sup>−3</sup> m³, 1 cm³ = 10<sup>−6</sup> m³). And M must be in kg/mol whenever it appears next to R in a formula with SI units.</div>
<p><b>Real gases.</b> At high density two things the ideal law ignores start to matter: molecules take up room, and they attract each other slightly. The van der Waals equation, (p + an²/V²)(V − nb) = nRT, patches in both effects with two constants a and b for each gas. It is a good qualitative model of why gases condense, and it reduces to the ideal law when V is large.</p>

<h4>2. The molecular picture of matter</h4>
<p>Molecules attract each other weakly when they are a few diameters apart and repel strongly when they are pushed together. In a solid, molecules sit near fixed positions and vibrate about them. In a liquid they are about as close but slide past one another. In a gas they are far apart, moving freely in straight lines between brief collisions. Most of a gas is empty space: in air at room conditions the molecules are about ten diameters apart on average.</p>
<p>Because the numbers of molecules are enormous, averages are extremely sharp. A liter of air holds about 2.5 × 10<sup>22</sup> molecules; fluctuations away from the average are of order one part in 10<sup>11</sup>. That is why a few averaged quantities, p, V and T, describe the gas so well.</p>

<h4>3. Kinetic theory: where pressure and temperature come from</h4>
<p>The <b>kinetic-molecular model</b> of an ideal gas makes four assumptions: a very large number N of identical molecules in a container of volume V; molecules are points (their size is negligible); they move in random directions and collide elastically with the walls; and they exert no forces on each other except during collisions.</p>
''' + fig2 + '''
<p>Follow one molecule of mass m. When it hits the right-hand wall, its x-velocity reverses from +v<sub>x</sub> to −v<sub>x</sub>, so its momentum changes by 2mv<sub>x</sub> and the wall receives that much momentum. In a short time dt, the molecules that hit an area A of the wall are those within a distance v<sub>x</sub>dt of it and moving toward it, which is half of the (N/V)Av<sub>x</sub>dt molecules in that slab. The total momentum delivered per unit time is a force, and the force per area is the pressure:</p>
<div class="lb-eq">p = (N/V) m (v<sub>x</sub>²)<sub>av</sub></div>
<p>The motion is random, so the three directions are equivalent and (v<sub>x</sub>²)<sub>av</sub> = (v²)<sub>av</sub>/3. Rewriting,</p>
<div class="lb-eq">pV = (2/3) N [½m(v²)<sub>av</sub>] = (2/3) K<sub>tr</sub></div>
<p>where K<sub>tr</sub> is the total translational kinetic energy of all the molecules. Compare this with the experimental law pV = NkT. They agree if and only if</p>
<div class="lb-eq">½m(v²)<sub>av</sub> = (3/2)kT &nbsp;&nbsp;&nbsp; K<sub>tr</sub> = (3/2)nRT</div>
<p>This is the central result of the chapter: <b>the absolute temperature is a direct measure of the average translational kinetic energy per molecule.</b> At the same temperature, a helium atom and a xenon atom have the same average kinetic energy. Absolute zero would be the temperature where that energy vanishes (quantum mechanics says some motion remains, but the classical picture is right everywhere in this course).</p>

<h4>4. Molecular speeds</h4>
<p>Taking the square root of the average of v² gives the <b>root-mean-square speed</b>:</p>
<div class="lb-eq">v<sub>rms</sub> = √((v²)<sub>av</sub>) = √(3kT/m) = √(3RT/M)</div>
<p>Same energy, different masses: lighter molecules move faster, in proportion to 1/√M. At 300 K, N<sub>2</sub> has v<sub>rms</sub> ≈ 517 m/s, while H<sub>2</sub> moves about 3.7 times faster, near 1.9 km/s. A small fraction of hydrogen and helium molecules in the upper atmosphere exceed Earth’s escape speed of 11.2 km/s, which is why our atmosphere has almost none of either.</p>
''' + fig3 + '''
<p>Not every molecule has the rms speed. The distribution of speeds, worked out by Maxwell and Boltzmann, rises from zero, peaks, and has a long high-speed tail. Three “typical” speeds are in common use, and their ratios are fixed: v<sub>mp</sub> = √(2kT/m) (most probable), v<sub>av</sub> = √(8kT/πm) (mean), and v<sub>rms</sub> = √(3kT/m). The long tail matters chemically: reactions and evaporation depend on the few molecules with much more than average energy, which is why reaction rates climb so fast with temperature.</p>
<p><b>Mean free path.</b> Real molecules have a radius r and collide with each other. The average distance between collisions is</p>
<div class="lb-eq">λ = V / (4π√2 r² N)</div>
<p>Doubling the density halves λ. In air at 0°C and 1 atm, with r ≈ 2 × 10<sup>−10</sup> m, λ ≈ 5 × 10<sup>−8</sup> m, a few hundred molecular diameters, and each molecule collides several billion times a second. That is why a smell spreads across a room slowly even though the molecules themselves move at hundreds of meters per second.</p>

<h4>5. Heat capacities from molecules</h4>
<p>If the only energy a gas can store is translational kinetic energy, then its internal energy is U = (3/2)nRT. Adding heat at constant volume does no work, so all of it goes into U, and the molar heat capacity at constant volume is</p>
<div class="lb-eq">C<sub>V</sub> = (1/n) dU/dT = (3/2)R = 12.47 J/mol·K &nbsp;&nbsp; (monatomic ideal gas)</div>
<p>Helium, neon and argon match this very well. Diatomic gases such as N<sub>2</sub> and O<sub>2</sub> measure about 20.8 J/mol·K, larger. The explanation is the <b>equipartition of energy</b>: in equilibrium, each independent way a molecule can store energy in a squared term (a <b>degree of freedom</b>) holds on average ½kT per molecule. A point atom has three (motion in x, y, z). A dumbbell molecule can also rotate about two axes perpendicular to its length, for five in all:</p>
<div class="lb-eq">C<sub>V</sub> = (5/2)R = 20.79 J/mol·K &nbsp;&nbsp; (diatomic, ordinary temperatures)</div>
<p>At high temperatures the bond can also vibrate, adding two more degrees of freedom (kinetic and potential), and C<sub>V</sub> creeps toward (7/2)R. At low temperatures even rotation “freezes out.” That step-like behavior cannot be explained classically. It was one of the first signs that energy is quantized, a thread picked up again in Chapters 38 to 40.</p>
<p><b>Solids.</b> An atom in a crystal vibrates in three directions, each with kinetic and potential energy, so six squared terms: U = 3nRT and C = 3R ≈ 24.9 J/mol·K. This is the rule of Dulong and Petit, the regularity noted in Chapter 17. It holds for many elements near room temperature and fails at low temperature, again for quantum reasons.</p>

<h4>6. Phases of matter</h4>
<p>A <b>phase diagram</b> shows, for each pressure and temperature, which phase is stable. Along the lines between regions two phases coexist in equilibrium. Crossing a line means a phase change, with its latent heat from Chapter 17.</p>
''' + fig4 + '''
<p>Two special points stand out. At the <b>triple point</b> solid, liquid and vapor coexist; for water it is 273.16 K and 610 Pa, and it defines the kelvin. Below the triple-point pressure there is no liquid at all, and a solid goes straight to vapor (<b>sublimation</b>). Carbon dioxide’s triple point is at 5.1 atm, so at 1 atm dry ice sublimes instead of melting. At the <b>critical point</b> the liquid–vapor line ends; above it (647 K and 22 MPa for water) there is a single fluid phase, and you can go from “gas” to “liquid” without ever boiling.</p>
<p>A horizontal line on the diagram is a constant-pressure heating path, the same path as the heating curve of Chapter 17: solid, melt, liquid, boil, vapor. Lowering the pressure moves the boiling point down, which is why water boils at about 90°C at 3000 m and pasta takes longer to cook there.</p>

<h4>7. A routine that works</h4>
<ol>
<li><b>Convert first:</b> kelvin, absolute pascals, cubic meters, kilograms per mole.</li>
<li><b>Moles or molecules?</b> Use pV = nRT with n, or pV = NkT with N. Never mix R with N or k with n.</li>
<li><b>Same gas, two states?</b> Write p<sub>1</sub>V<sub>1</sub>/T<sub>1</sub> = p<sub>2</sub>V<sub>2</sub>/T<sub>2</sub> and cancel what is constant.</li>
<li><b>Molecular question?</b> Energy per molecule (3/2)kT; speed √(3RT/M); count molecules with N = pV/kT.</li>
<li><b>Heat capacity?</b> Count degrees of freedom: 3 (monatomic), 5 (diatomic), 6 (solid), times ½R per mole each.</li>
</ol>

<h4>8. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · A tire on a hot road</b>A tire gauge reads 210 kPa on a cool morning at 15°C. After driving, the air inside is at 45°C. Assuming the volume stays the same, what does the gauge read? (p<sub>atm</sub> = 101.3 kPa.)
<p>Convert to absolute pressure and kelvin: p<sub>1</sub> = 311.3 kPa, T<sub>1</sub> = 288.15 K, T<sub>2</sub> = 318.15 K. At constant V, p<sub>2</sub> = p<sub>1</sub>T<sub>2</sub>/T<sub>1</sub> = 311.3(318.15/288.15) = 343.7 kPa absolute, so the gauge reads 343.7 − 101.3 ≈ 242 kPa.</p>
<p>Using gauge pressure and Celsius directly would give 210(45/15) = 630 kPa, wildly wrong. Units first.</p></div>
<div class="lb-ex"><b>Example 2 · The air in a room</b>A room is 5.0 m × 4.0 m × 3.0 m, at 20°C and 1.00 atm. How many molecules of air does it hold, and what is the mass of the air? (M<sub>air</sub> = 0.029 kg/mol.)
<p>V = 60 m³, T = 293.15 K, p = 1.013 × 10<sup>5</sup> Pa. N = pV/kT = (1.013 × 10<sup>5</sup>)(60)/[(1.381 × 10<sup>−23</sup>)(293.15)] = 1.50 × 10<sup>27</sup> molecules. In moles, n = pV/RT = 2494 mol, so m = nM = 72 kg. The air in an ordinary room weighs about as much as a person.</p></div>
<div class="lb-ex"><b>Example 3 · Hydrogen versus nitrogen</b>Find v<sub>rms</sub> for N<sub>2</sub> (M = 0.0280 kg/mol) and H<sub>2</sub> (M = 0.00202 kg/mol) at 300 K, and the average translational kinetic energy of one molecule of each.
<p>N<sub>2</sub>: √(3(8.314)(300)/0.0280) = 517 m/s. H<sub>2</sub>: √(3(8.314)(300)/0.00202) = 1.92 × 10³ m/s, larger by √(28.0/2.02) = 3.7. The kinetic energy per molecule is the same for both: (3/2)(1.381 × 10<sup>−23</sup>)(300) = 6.21 × 10<sup>−21</sup> J.</p></div>
<div class="lb-ex"><b>Example 4 · Heating helium versus nitrogen</b>How much heat raises the temperature of 2.00 mol of each gas by 50.0 K at constant volume?
<p>Helium (monatomic): Q = nC<sub>V</sub>ΔT = 2.00(12.47)(50.0) = 1.25 kJ. Nitrogen (diatomic): Q = 2.00(20.79)(50.0) = 2.08 kJ. The extra 0.83 kJ goes into rotation, energy the nitrogen stores but the helium cannot.</p></div>
<div class="lb-ex"><b>Example 5 · Mean free path in air</b>Estimate the mean free path of an air molecule at 0°C and 1 atm, taking r = 2.0 × 10<sup>−10</sup> m.
<p>Number density N/V = p/kT = 1.013 × 10<sup>5</sup>/[(1.381 × 10<sup>−23</sup>)(273)] = 2.69 × 10<sup>25</sup> m<sup>−3</sup>. Then λ = 1/[4π√2 r²(N/V)] = 1/[(17.8)(4.0 × 10<sup>−20</sup>)(2.69 × 10<sup>25</sup>)] ≈ 5.2 × 10<sup>−8</sup> m. At about 450 m/s that is a collision every 10<sup>−10</sup> s.</p></div>

<h4>9. Check yourself</h4>
<ul>
<li>Why must you use absolute pressure in pV = nRT? What goes wrong with gauge pressure?</li>
<li>Two gases are at the same temperature. Which has the larger average kinetic energy per molecule? Which has the larger rms speed?</li>
<li>If the absolute temperature of a gas doubles, by what factor does v<sub>rms</sub> change?</li>
<li>Why is C<sub>V</sub> for N<sub>2</sub> larger than for He?</li>
<li>What happens to the mean free path if the gas is compressed to half its volume at constant temperature?</li>
<li>On a phase diagram, what does it mean to be below the triple-point pressure?</li>
</ul>

<h4>Summary</h4>
<p>A dilute gas obeys pV = nRT = NkT, with T in kelvin and absolute p. Kinetic theory derives this from elastic molecular collisions and shows that the average translational kinetic energy of a molecule is (3/2)kT, so temperature measures molecular motion. Molecular speeds follow the Maxwell–Boltzmann distribution, with v<sub>rms</sub> = √(3RT/M). Equipartition gives ½kT per degree of freedom: C<sub>V</sub> = (3/2)R for monatomic gases, (5/2)R for diatomic gases near room temperature, and about 3R for solids. Phase diagrams show which phase is stable at each p and T, with the triple point where all three coexist and the critical point where liquid and vapor merge.</p>'''

open('gas.html', 'w', encoding='utf-8').write(html)
print('gas.html', len(html.split()), 'words (rough)')
