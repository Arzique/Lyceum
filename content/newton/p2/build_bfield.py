# builds bfield.html: full chapter notes for Newton Physics 2, Ch 27 (magnetic field, force on moving charges, flux, circular motion, applications). Run from this folder.
from figs import *
import math

def xs(x0, y0, nx, ny, dx, dy):
    """grid of 'into the page' crosses"""
    s = ''
    for i in range(nx):
        for j in range(ny):
            x, y = x0 + i * dx, y0 + j * dy
            s += line(x - 4, y - 4, x + 4, y + 4, 'ax') + line(x - 4, y + 4, x + 4, y - 4, 'ax')
    return s

# ---------- Figure 1: force on + and - charges in B into the page ----------
b = xs(40, 60, 8, 5, 34, 34)
b += t(40, 36, 'B into the page (×)', 'ti')
b += circle(110, 128, 9, 'dt') + t(110, 132, '+', 'ti', 'middle')
b += arrow(122, 128, 200, 128, 'c1', '#2dd4bf', 8) + t(160, 120, 'v', 'ti', 'middle')
b += arrow(110, 116, 110, 62, 'arr', 'arrh', 8) + t(118, 80, 'F', 'ti')
b += circle(110, 196, 9, 'dt2') + t(110, 200, '−', 'ti', 'middle')
b += arrow(122, 196, 200, 196, 'c1', '#2dd4bf', 8) + t(160, 188, 'v', 'ti', 'middle')
b += arrow(110, 208, 110, 246, 'arr', 'arrh', 8) + t(118, 240, 'F', 'ti')
b += t(330, 70, 'F = q v × B', 'ti') + t(330, 92, 'size: |F| = |q| v B sin φ', '')
b += t(330, 118, 'Right hand: fingers along v,', 'sm') + t(330, 134, 'curl them toward B; thumb gives v × B.', 'sm')
b += t(330, 156, 'Positive charge: F along the thumb.', 'sm') + t(330, 172, 'Negative charge: F the opposite way.', 'sm')
b += t(330, 198, 'F is always perpendicular to v and to B,', 'sm') + t(330, 214, 'so the field never changes the speed.', 'sm')
b += t(330, 240, 'v parallel to B (φ = 0): no force at all.', 'sm')
fig1 = fig(1, svg(640, 262, 'A positive and a negative charge moving right through a magnetic field into the page, with forces up and down', b),
           'The magnetic force on a moving charge. With B into the page and v to the right, v × B points up the page, so a positive charge is pushed up and a negative charge down. Only the component of v across the field counts.')

# ---------- Figure 2: circle and helix ----------
b = xs(30, 60, 7, 6, 34, 34) + t(30, 36, 'Uniform B into the page', 'ti')
cx, cy, R = 132, 145, 70
b += '<circle class="c1" cx="%d" cy="%d" r="%d"/>' % (cx, cy, R)
b += circle(cx, cy + R, 7, 'dt2') + arrow(cx + 8, cy + R, cx + 60, cy + R, 'c1', '#2dd4bf', 8) + t(cx + 36, cy + R + 18, 'v', 'ti', 'middle')
b += arrow(cx, cy + R - 9, cx, cy + R - 44, 'arr', 'arrh', 8) + t(cx + 6, cy + R - 30, 'F', 'ti')
b += line(cx, cy, cx + R * math.cos(math.radians(-35)), cy + R * math.sin(math.radians(-35)), 'ax', '4 3') + t(cx + 24, cy - 26, 'R', 'ti')
b += circle(cx, cy, 2.5, 'dt')
b += t(cx, 266, 'positive charge circles counter-clockwise', 'sm', 'middle')
# helix (side view): B to the right
hx0, hy = 300, 150
b += arrow(300, 228, 620, 228, 'ax', '#94a3b8', 7) + t(600, 246, 'B', 'ti')
pts = []
for i in range(361):
    th = i / 360 * 6 * math.pi
    pts.append((hx0 + 20 + 290 * i / 360, hy + 46 * math.cos(th)))
b += poly(pts, 'c1')
b += arrow(252, 150, 296, 150, 'c2', '#f59e0b', 7) + t(250, 138, 'v∥', 'sm')
b += line(417, 104, 417, 196, 'ax', '3 3') + t(423, 152, '2R', 'sm')
b += line(320, 88, 417, 88, 'ax') + line(320, 82, 320, 94, 'ax') + line(417, 82, 417, 94, 'ax') + t(368, 80, 'pitch p = v∥T', 'sm', 'middle')
b += t(300, 36, 'v at an angle to B: a helix', 'ti')
b += t(300, 54, 'R = m v⊥ / |q|B,  T = 2πm / |q|B', 'sm')
fig2 = fig(3, svg(640, 272, 'A charged particle moving in a circle in a uniform magnetic field, and a helix when the velocity has a component along the field', b),
           'Left: across a uniform field the force always points to the centre, so the path is a circle of radius R = mv/|q|B. Right: if the velocity has a part along B, that part is untouched and the circle is stretched into a helix.')

# ---------- Figure 3: velocity selector ----------
b = rect(60, 46, 440, 12, 'body', 2) + rect(60, 214, 440, 12, 'body', 2)
b += t(66, 40, '+ plate', 'sm') + t(66, 244, '− plate', 'sm')
b += xs(100, 84, 11, 4, 34, 36)
for x in (150, 290, 430):
    b += arrow(x, 66, x, 104, 'c3', '#f472b6', 7)
b += t(158, 98, 'E', 'ti')
b += t(500, 40, 'B into page (×)', 'sm', 'end')
b += circle(30, 136, 6, 'dt2') + arrow(10, 136, 50, 136, 'c2', '#f59e0b', 7)
b += line(56, 136, 580, 136, 'c1') + t(586, 140, 'v = E/B', 'ti')
b += poly([(56, 136), (200, 133), (340, 122), (440, 104)], 'c3') + t(450, 100, 'too fast: magnetic wins', 'sm')
b += poly([(56, 136), (200, 139), (340, 150), (440, 168)], 'c2') + t(450, 176, 'too slow: electric wins', 'sm')
b += t(586, 160, 'qE = qvB', 'sm')
fig3 = fig(4, svg(680, 256, 'A velocity selector: crossed electric and magnetic fields pass only particles with speed E over B', b),
           'A velocity selector. For a positive charge moving right, the electric force points down (toward the − plate) and the magnetic force up. They cancel only when qE = qvB, that is v = E/B; faster particles bend up, slower ones down, and a slit at the far end lets only the chosen speed through.')

# ---------- Figure 4: flux through a tilted area ----------
b = t(30, 30, 'Magnetic flux Φ = B A cos φ', 'ti')
for y in range(62, 210, 28):
    b += arrow(40, y, 600, y, 'ax', '#94a3b8', 6)
b += t(604, 66, 'B', 'ti')
# tilted rectangle seen edge-on-ish as parallelogram
P = [(260, 70), (320, 50), (340, 210), (280, 230)]
b += polygon(P, 'fl') + poly(P + [P[0]], 'c1')
nx, ny = 300, 140
ang = math.radians(-20)
b += arrow(nx, ny, nx + 95 * math.cos(ang), ny + 95 * math.sin(ang), 'c2', '#f59e0b', 8) + t(nx + 100, ny - 62, 'normal n', 'sm')
b += '<path class="c3" d="M %.1f %.1f A 40 40 0 0 1 %.1f %.1f"/>' % (nx + 40 * math.cos(ang), ny + 40 * math.sin(ang), nx + 40, ny) + t(nx + 46, ny - 2, 'φ', 'ti')
b += t(210, 250, 'area A', 'sm')
b += t(380, 230, 'φ = 0: face-on, Φ = BA (largest)', 'sm') + t(380, 246, 'φ = 90°: edge-on, Φ = 0', 'sm') + t(380, 262, 'unit: 1 Wb = 1 T·m²', 'sm')
fig4 = fig(2, svg(660, 276, 'A flat area tilted in a uniform magnetic field, with its normal at angle phi to the field', b),
           'Magnetic flux counts how much field passes through a surface. Only the component of B along the normal to the area gets through, so Φ<sub>B</sub> = BA cos φ, where φ is measured from B to the normal, not to the surface itself.')

html = '''<h4>What this chapter is for</h4>
<p>So far in this course, charges pushed on charges through the electric field. This chapter introduces the second field of electromagnetism, the <b>magnetic field</b>, and the rule for how it pushes on <i>moving</i> charges. That one rule explains a remarkable range of things: why charged particles spiral along the Earth's field lines into the auroras, how a mass spectrometer weighs single atoms, how old television tubes steered their electron beams, and how a particle accelerator holds its beam in a ring. In the next chapters the same force acts on the moving charges inside wires, which is how motors work, and changing magnetic fields turn out to make electric fields, which is how generators work.</p>
<p>By the end you should be able to: find the size and direction of the magnetic force on a moving charge with the right-hand rule; explain why a magnetic force does no work; find the radius, period and frequency of a charge's circular path; describe helical motion; analyse a velocity selector and a mass spectrometer; and compute the magnetic flux through a surface.</p>

<h4>1. Magnets and the magnetic field</h4>
<p>Every magnet has two ends, a <b>north pole</b> and a <b>south pole</b>. Like poles repel and unlike poles attract, much like charges. The big difference is that poles never come alone: cut a bar magnet in half and you get two smaller magnets, each with its own north and south. No isolated magnetic "charge" (a <i>monopole</i>) has ever been found.</p>
<p>We describe the effect of magnets with a field, just as we did for charges. The <b>magnetic field</b> B is a vector at every point in space. A compass needle lines up with it, its north end pointing along B. Outside a bar magnet the field runs from the north pole round to the south pole. The Earth itself behaves like a large bar magnet whose south magnetic pole sits near the geographic North Pole, which is why the north end of a compass points north.</p>
<p>Today we know that magnetic fields are produced by <i>moving charges</i>: currents in wires, and the spin and orbital motion of electrons inside magnetic materials. Chapter 28 shows how to calculate the field a current makes. This chapter takes the field as given and asks what it does.</p>

<h4>2. The magnetic force on a moving charge</h4>
<p>Experiments give a force with four surprising features. It is proportional to the charge q and to the speed v. It is zero if the charge is at rest, and zero if the charge moves along the field. In general its size is proportional to sin φ, where φ is the angle between v and B. And its direction is <b>perpendicular to both v and B</b>. All four are captured by one vector product:</p>
<div class="lb-eq">F = q v × B &nbsp;&nbsp;&nbsp;&nbsp; |F| = |q| v B sin φ</div>
<p>This equation also defines the unit of B. A field of one <b>tesla</b> exerts a force of 1 N on a charge of 1 C moving at 1 m/s at right angles to the field: 1 T = 1 N·s/(C·m) = 1 N/(A·m). A tesla is a strong field. The Earth's field at the surface is about 5 × 10<sup>−5</sup> T; a fridge magnet is around 0.01 T; a hospital MRI magnet is 1.5 to 3 T. The older unit, the gauss, is 10<sup>−4</sup> T.</p>
<p><b>Finding the direction.</b> Point the fingers of your <i>right</i> hand along v and curl them toward B through the smaller angle; your thumb points along v × B. That is the force on a <b>positive</b> charge. For a negative charge, such as an electron, the force points the <b>opposite</b> way. In diagrams a field pointing into the page is drawn as a grid of crosses (×, the tail of an arrow flying away from you) and a field out of the page as dots (•, the arrow's tip coming toward you).</p>
''' + fig1 + '''
<p>Because the force is always perpendicular to the velocity, it can change the <i>direction</i> of motion but never the speed. A force at right angles to the motion does no work (W = F·s = 0), so <b>a magnetic field alone never changes a particle's kinetic energy</b>. This is the deepest difference from the electric force, which speeds charges up and slows them down.</p>
<p>If both fields are present, the total force on the charge is the <b>Lorentz force</b>, F = q(E + v × B). The electric part does the work; the magnetic part steers.</p>

<h4>3. Field lines and magnetic flux</h4>
<p>Magnetic field lines are drawn the same way as electric ones: tangent to B at every point, crowded where the field is strong. Two differences matter. First, magnetic field lines are <b>not lines of force</b>: the force on a moving charge is perpendicular to them, not along them. Second, they <b>never start or end</b>. Outside a magnet they run north to south; inside it they continue south to north, so every line is a closed loop.</p>
<p>The <b>magnetic flux</b> through a surface measures how much field passes through it. For a flat area A in a uniform field,</p>
<div class="lb-eq">Φ<sub>B</sub> = B A cos φ &nbsp;&nbsp;&nbsp;&nbsp; unit: 1 weber = 1 Wb = 1 T·m²</div>
<p>where φ is the angle between B and the <b>normal</b> (the perpendicular) to the area. A surface facing the field head-on catches the most flux; one turned edge-on catches none. For a curved surface or a field that varies, the flux is the sum over small pieces, Φ<sub>B</sub> = ∫ B · dA. Since 1 T = 1 Wb/m², you can read a field strength as a <i>flux density</i>: webers per square metre of area facing the field.</p>
''' + fig4 + '''
<p>Because field lines form closed loops, every line that enters a closed surface also leaves it. So the total flux through any <b>closed</b> surface is zero: ∮ B · dA = 0. This is Gauss's law for magnetism, and it is just the statement that there are no magnetic monopoles. Flux becomes the central quantity in Chapter 29, where a changing flux through a loop drives a current.</p>

<h4>4. Circular motion in a uniform field</h4>
<p>Fire a charged particle at right angles into a uniform field. The force has constant size |q|vB, is always perpendicular to v, and so always points to the same centre: exactly the condition for uniform circular motion. Setting the magnetic force equal to the centripetal force,</p>
<div class="lb-eq">|q| v B = m v² / R &nbsp;&nbsp;⇒&nbsp;&nbsp; R = m v / |q| B</div>
<p>Faster or heavier particles move in bigger circles; stronger fields and larger charges make tighter ones. The angular speed is ω = v/R = |q|B/m, so the period T = 2πm/|q|B and the <b>cyclotron frequency</b> f = |q|B/2πm do <b>not depend on the speed</b>. A fast particle goes round a bigger circle in exactly the same time as a slow one. That fact is what makes the cyclotron accelerator work: a fixed-frequency electric kick can stay in step with the particles as they spiral outward.</p>
<p>A positive charge in a field into the page circles counter-clockwise; a negative charge circles clockwise. You can check the sense with the right-hand rule at any point of the orbit.</p>
''' + fig2 + '''
<p>If the velocity is at an angle to B, split it into a part v<sub>∥</sub> along the field and a part v<sub>⊥</sub> across it. The field ignores v<sub>∥</sub>, so the particle keeps drifting along B at that speed, while v<sub>⊥</sub> carries it round a circle of radius R = mv<sub>⊥</sub>/|q|B. Together they make a <b>helix</b>. Its <b>pitch</b>, the distance moved along B in one turn, is p = v<sub>∥</sub>T. Charged particles from the Sun spiral along the Earth's field lines this way, down toward the poles, where they light up the upper atmosphere as the aurora.</p>

<h4>5. Applications: velocity selectors and mass spectrometers</h4>
<p><b>Velocity selector.</b> Place a uniform electric field and a uniform magnetic field at right angles to each other and to a beam of charged particles (Figure 4). The electric force qE is the same for every particle; the magnetic force qvB grows with speed. They point in opposite directions, so they cancel only for particles with exactly</p>
<div class="lb-eq">v = E / B</div>
<p>Those particles go straight through; faster ones curve one way, slower ones the other. Notice that the result does not depend on the charge or the mass, so the same selector works for electrons, protons or ions.</p>
''' + fig3 + '''
<p><b>Mass spectrometer.</b> After a velocity selector, every ion in the beam has the same speed v. Send the beam into a region with only a magnetic field B′ and each ion bends round a semicircle of radius R = mv/|q|B′. Ions of different mass land at different places on a detector, so measuring R gives the mass: m = |q|B′R/v. This is how isotopes were discovered and how chemists identify molecules today.</p>
<p><b>The charge-to-mass ratio of the electron.</b> J. J. Thomson's 1897 experiment used crossed fields in exactly this way to show that cathode rays are particles with a definite ratio e/m, the first discovery of a subatomic particle. Accelerating electrons through a potential V gives ½mv² = eV; balancing them in crossed fields gives v = E/B; together, e/m = E²/(2VB²).</p>

<h4>6. Common mistakes</h4>
<ul>
<li>Using the right-hand rule for an electron without reversing the answer. The rule gives the force on a <i>positive</i> charge.</li>
<li>Expecting a magnetic field to speed up or slow down a charge. It only turns it; the kinetic energy is constant.</li>
<li>Forgetting sin φ, or using the whole speed in R = mv/|q|B when the velocity is not perpendicular to B. Only v<sub>⊥</sub> sets the radius.</li>
<li>Thinking the period of the circular motion depends on the speed. It does not: T = 2πm/|q|B.</li>
<li>In Φ = BA cos φ, measuring φ from the surface instead of from its normal. A surface lying along the field has φ = 90° and zero flux.</li>
<li>Drawing the magnetic force along the field lines, as you would for an electric force. It is always perpendicular to B.</li>
<li>Leaving masses in grams or fields in gauss. Use kilograms and teslas (1 G = 10<sup>−4</sup> T).</li>
</ul>

<h4>7. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · Size and direction of the force</b>A proton moves at 2.0 × 10<sup>6</sup> m/s in the +x direction through a 0.50 T field that lies in the xy plane at 30° to the x axis. Find the force.
<p>Size: F = |q|vB sin φ = (1.602 × 10<sup>−19</sup>)(2.0 × 10<sup>6</sup>)(0.50)(sin 30°) = <b>8.0 × 10<sup>−14</sup> N</b>. Direction: v along +x, B tilted from +x toward +y. Curling the fingers from x toward y puts the thumb along +z, so the force on the (positive) proton is in the <b>+z</b> direction, perpendicular to both v and B. An electron at the same velocity would feel the same size of force in the −z direction.</p></div>
<div class="lb-ex"><b>Example 2 · An electron in a circle</b>An electron moves at 3.0 × 10<sup>6</sup> m/s perpendicular to a uniform 1.0 mT field. Find the radius of its path and its cyclotron frequency.
<p>R = mv/|q|B = (9.11 × 10<sup>−31</sup>)(3.0 × 10<sup>6</sup>)/[(1.602 × 10<sup>−19</sup>)(1.0 × 10<sup>−3</sup>)] = <b>1.7 × 10<sup>−2</sup> m = 1.7 cm</b>. f = |q|B/2πm = (1.602 × 10<sup>−19</sup>)(1.0 × 10<sup>−3</sup>)/[2π(9.11 × 10<sup>−31</sup>)] = <b>2.8 × 10<sup>7</sup> Hz = 28 MHz</b>. Even in a field only 20 times stronger than the Earth's, the light electron is turned into a tight circle millions of times a second.</p></div>
<div class="lb-ex"><b>Example 3 · Selector plus spectrometer</b>A velocity selector has E = 1.5 × 10<sup>4</sup> V/m and B = 0.030 T. The selected singly charged ions then enter a 0.10 T field and land 10.4 cm from the centre of their semicircle. Find the speed and the mass, and identify the ion.
<p>Speed: v = E/B = (1.5 × 10<sup>4</sup>)/(0.030) = <b>5.0 × 10<sup>5</sup> m/s</b>. Mass: m = |q|B′R/v = (1.602 × 10<sup>−19</sup>)(0.10)(0.104)/(5.0 × 10<sup>5</sup>) = <b>3.33 × 10<sup>−27</sup> kg</b>. Dividing by the atomic mass unit (1.661 × 10<sup>−27</sup> kg) gives about 2.0 u: a <b>deuteron</b>, the nucleus of heavy hydrogen. Ordinary protons at the same speed would land at about half the radius, 5.2 cm.</p></div>
<div class="lb-ex"><b>Example 4 · A helix</b>A proton enters a 0.20 T field at 4.0 × 10<sup>5</sup> m/s, with its velocity at 60° to the field. Find the radius, period and pitch of its helix.
<p>Split the velocity: v<sub>⊥</sub> = v sin 60° = 3.46 × 10<sup>5</sup> m/s and v<sub>∥</sub> = v cos 60° = 2.0 × 10<sup>5</sup> m/s. R = mv<sub>⊥</sub>/|q|B = (1.673 × 10<sup>−27</sup>)(3.46 × 10<sup>5</sup>)/[(1.602 × 10<sup>−19</sup>)(0.20)] = <b>1.8 cm</b>. T = 2πm/|q|B = 2π(1.673 × 10<sup>−27</sup>)/[(1.602 × 10<sup>−19</sup>)(0.20)] = <b>3.28 × 10<sup>−7</sup> s</b>. Pitch p = v<sub>∥</sub>T = (2.0 × 10<sup>5</sup>)(3.28 × 10<sup>−7</sup>) = <b>6.6 cm</b>.</p></div>
<div class="lb-ex"><b>Example 5 · Flux through a tilted loop</b>A square loop 5.0 cm on a side sits in a uniform 0.40 T field, with its normal at 60° to the field. Find the flux. What is the flux through a closed box placed anywhere in the same field?
<p>A = (0.050)² = 2.5 × 10<sup>−3</sup> m². Φ<sub>B</sub> = BA cos φ = (0.40)(2.5 × 10<sup>−3</sup>)(cos 60°) = <b>5.0 × 10<sup>−4</sup> Wb</b>. Turning the loop face-on would double this to 1.0 × 10<sup>−3</sup> Wb; turning it edge-on would make it zero. Through any closed box the total flux is <b>zero</b>: whatever field enters one face leaves through another.</p></div>

<h4>8. Check yourself</h4>
<ul>
<li>An electron moves north through a field that points straight up. Which way is the force on it? (West.)</li>
<li>A proton and an alpha particle (twice the charge, four times the mass) enter the same field with the same speed. Which has the larger radius, and by what factor?</li>
<li>Why can't a static magnetic field be used to speed up a charged particle, while a cyclotron (which uses one) does accelerate particles?</li>
<li>A velocity selector passes 2.0 × 10<sup>5</sup> m/s protons. Will it pass electrons of the same speed? Of a different speed?</li>
<li>What is the flux through a 10 cm × 10 cm sheet lying flat on a table in a 0.30 T field that points straight up? Straight north?</li>
</ul>

<h4>Summary</h4>
<ul>
<li>A magnetic field acts only on moving charges: F = qv × B, |F| = |q|vB sin φ, perpendicular to v and B. Right-hand rule for positive charge, reversed for negative. 1 T = 1 N/(A·m).</li>
<li>The magnetic force does no work: speed and kinetic energy stay the same. With both fields, F = q(E + v × B).</li>
<li>Field lines are closed loops, so the flux through any closed surface is zero (no monopoles). For a flat area, Φ<sub>B</sub> = BA cos φ, φ from B to the normal.</li>
<li>Across a uniform field: a circle with R = mv/|q|B, ω = |q|B/m, f = |q|B/2πm, all independent of speed except R. At an angle: a helix, radius from v<sub>⊥</sub>, pitch v<sub>∥</sub>T.</li>
<li>Crossed E and B pass only v = E/B. A mass spectrometer then gives m = |q|B′R/v.</li>
</ul>
'''
open('bfield.html', 'w', encoding='utf-8').write(html)
import re
print('bfield.html', len(re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', html, flags=re.S).split()), 'words (rough)')
