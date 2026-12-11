# builds dyintro.html: full chapter notes for Varignon Dynamics, Ch 1 (introduction). Run from this folder.
from figs import *

G = 6.673e-11
R = 6371.0
g0 = 9.825

# ---------- Figure 1: the map of dynamics ----------
b = ''
b += rect(250, 14, 220, 40, 'body', 8) + t(360, 39, 'DYNAMICS', 'ti', 'middle')
b += rect(40, 96, 280, 128, 'body', 8) + rect(400, 96, 280, 128, 'body', 8)
b += t(180, 120, 'KINEMATICS', 'ti', 'middle') + t(180, 140, 'the geometry of motion', 'sm', 'middle')
b += t(60, 166, 'position r, velocity v, acceleration a', 'sm') + t(60, 184, 'how they change with time', 'sm') + t(60, 202, 'no forces, no masses', 'sm')
b += t(540, 120, 'KINETICS', 'ti', 'middle') + t(540, 140, 'motion and its causes', 'sm', 'middle')
b += t(420, 166, 'forces, masses, moments', 'sm') + t(420, 184, 'ΣF = ma, work-energy,', 'sm') + t(420, 202, 'impulse-momentum', 'sm')
b += arrow(320, 54, 200, 94) + arrow(400, 54, 520, 94)
b += carrow(322, 160, 396, 160, TEAL) + ct(359, 152, 'a', TEAL, 'middle', 12, True)
b += t(360, 250, 'Kinetics needs the acceleration that kinematics supplies.', 'sm', 'middle')
fig1 = fig(1, svg(720, 264, 'Dynamics splits into kinematics, which describes motion, and kinetics, which relates motion to forces', b),
           'The two halves of the course. Kinematics (Chapters 2 and 5) describes motion with no reference to forces. Kinetics (Chapters 3, 4 and 6) connects the forces on a body to the acceleration they produce. Almost every kinetics problem has a kinematics step inside it.')

# ---------- Figure 2: free-body diagram = kinetic diagram ----------
b = ''
# FBD
bx, by = 120, 120
b += rect(bx - 40, by - 30, 80, 60, 'body', 6) + t(bx, by + 4, 'm', 'ti', 'middle')
b += carrow(bx, by + 30, bx, by + 95, PINK) + ct(bx + 8, by + 90, 'W = mg', PINK)
b += carrow(bx, by - 95, bx, by - 30, VIO) + ct(bx + 8, by - 80, 'N', VIO)
b += carrow(bx + 40, by, bx + 115, by - 30, AMB) + ct(bx + 118, by - 32, 'P', AMB)
b += carrow(bx - 40, by + 20, bx - 100, by + 20, SKY) + ct(bx - 100, by + 12, 'F', SKY)
b += t(bx, 260, 'free-body diagram', 'ti', 'middle') + t(bx, 276, 'every external force', 'sm', 'middle')
b += t(300, 128, '=', 'ti', 'middle').replace('class="ti"', 'class="ti" style="font-size:28px"')
# kinetic diagram
kx = 470
b += rect(kx - 40, by - 30, 80, 60, 'body', 6) + t(kx, by + 4, 'm', 'ti', 'middle')
b += carrow(kx + 40, by, kx + 130, by, TEAL, 3) + ct(kx + 136, by + 4, 'ma', TEAL, 'start', 13, True)
b += t(kx, 260, 'kinetic diagram', 'ti', 'middle') + t(kx, 276, 'the resultant, shown as ma', 'sm', 'middle')
fig2 = fig(2, svg(680, 290, 'A block with weight, normal force, pull and friction on its free-body diagram, equal to a kinetic diagram showing m a', b),
           'Newton’s second law drawn as a picture. The free-body diagram on the left shows every force acting on the block. The kinetic diagram on the right shows what those forces add up to: the vector ma. Writing “left side = right side” in each direction gives the equations of motion.')

# ---------- Figure 3: g against altitude ----------
ox, oy, w, h = 80, 30, 520, 200
X = lambda km: ox + w * km / 40000.0
Y = lambda gg: oy + h - h * gg / 10.0
b = line(ox, oy + h, ox + w, oy + h) + line(ox, oy, ox, oy + h) + t(ox + w, oy + h + 32, 'altitude h (km)', 'sm', 'end') + t(ox, oy - 10, 'g (m/s²)', 'ti')
for gg in (2, 4, 6, 8, 10):
    b += line(ox, Y(gg), ox + w, Y(gg), 'gr') + t(ox - 6, Y(gg) + 4, '%d' % gg, 'sm', 'end')
for km in (0, 10000, 20000, 30000, 40000):
    b += t(X(km), oy + h + 16, '{:,}'.format(km), 'sm', 'middle')
b += curve(lambda km: g0 * (R / (R + km)) ** 2, 0, 40000, X, Y, 120, 'c1')
pts = [(400, 'ISS orbit'), (20200, 'GPS satellites'), (35786, 'geostationary')]
for km, nm in pts:
    gg = g0 * (R / (R + km)) ** 2
    b += circle(X(km), Y(gg), 4, 'dt2') + t(X(km) + 8, Y(gg) - 8, '%s: %.2f' % (nm, gg), 'sm')
fig3 = fig(3, svg(660, 270, 'Gravitational acceleration falls off with altitude, from 9.8 at the surface to about 0.22 meters per second squared at geostationary orbit', b),
           'Gravitational acceleration against altitude, g = g₀R²/(R + h)². At the height of the space station gravity is still about 89% of its surface value, which is why astronauts are weightless only because they are falling, not because gravity is gone.')

# ---------- worked numbers ----------
# Example 1: truck weight 3220 lb
W_lb = 3220.0
m_slug = W_lb / 32.2
m_kg = W_lb * 0.45359
W_N = W_lb * 4.4482
# Example 2: probe at 2000 km
hP = 2000.0
gP = g0 * (R / (R + hP)) ** 2
mP = 500.0
# Example 3: two lead spheres
m1, m2, d = 50.0, 50.0, 0.5
F3 = G * m1 * m2 / d ** 2
W3 = m1 * 9.81
# Example 4: drag constant units
html = f'''<h4>What this chapter is for</h4>
<p>Statics dealt with bodies that stay put, or move at a constant velocity, so every force balanced. Dynamics is the study of bodies that <b>accelerate</b>: cars braking, wheels spinning up, satellites in orbit, a crank driving a piston. This short chapter sets the ground rules for the whole course. It names the two halves of the subject, restates Newton’s laws in the form engineers use, settles the units, and gives the law of gravitation so you can compute weight correctly.</p>
<p>By the end you should be able to: say whether a question is a kinematics question or a kinetics question; convert weight to mass in both SI and U.S. customary units; compute g at any altitude; check an equation by its dimensions; and follow a reliable step-by-step method for dynamics problems.</p>

<h4>1. Kinematics and kinetics</h4>
<p>Dynamics has two parts. <b>Kinematics</b> is the geometry of motion: where a body is, how fast it moves, how fast its velocity changes, all as functions of time. It never mentions force or mass. <b>Kinetics</b> asks why the body moves as it does. It relates the forces acting on a body to the motion they produce.</p>
{fig1}
<p>The two are not separate topics so much as two steps of one process. To find the tension in a cable that swings a load around a curve, you first need the load’s acceleration (kinematics), then you apply Newton’s second law (kinetics). If the kinematics is wrong, the force will be wrong no matter how carefully you draw the free-body diagram. That is why the course spends Chapter 2 on particle kinematics before Chapter 3 on particle kinetics, and Chapter 5 on rigid-body kinematics before Chapter 6 on rigid-body kinetics.</p>

<h4>2. Basic concepts</h4>
<p>A few words are used precisely in this course.</p>
<ul>
<li><b>Space</b> is the region where bodies move, located with a coordinate system. The coordinate system that does not accelerate is called an <b>inertial</b> (or primary) frame. Newton’s laws hold in it. For nearly every engineering problem, axes fixed to the earth are close enough to inertial.</li>
<li><b>Time</b> measures the order of events. In statics it never appeared. In dynamics nearly every quantity depends on it.</li>
<li><b>Mass</b> measures a body’s resistance to a change of velocity (its inertia). It is the same everywhere: on the earth, on the moon, in orbit.</li>
<li><b>Force</b> is the action of one body on another. A force changes a body’s motion; in statics it changed only its shape or was balanced by others.</li>
<li>A <b>particle</b> is a body whose size and rotation do not matter for the question asked. A car on a highway curve can be a particle when you want its speed; it cannot be a particle when you want the load on each wheel. A <b>rigid body</b> is one whose deformation is small enough to ignore, so the distance between any two points stays fixed. Chapters 2 to 4 treat particles; Chapters 5 and 6 treat rigid bodies.</li>
</ul>
<p>Most quantities in dynamics are <b>vectors</b>: displacement, velocity, acceleration, force, momentum. Speed, mass, time, work and energy are <b>scalars</b>. Keeping track of which is which avoids many errors, especially when you add velocities or momenta.</p>

<h4>3. Newton’s laws</h4>
<p>Newton’s three laws, in engineering form:</p>
<ol>
<li><b>Law I.</b> A particle with no net force on it stays at rest or keeps moving in a straight line at constant speed.</li>
<li><b>Law II.</b> The acceleration of a particle is proportional to the resultant force on it and has the same direction: <b>ΣF = ma</b>.</li>
<li><b>Law III.</b> The forces of action and reaction between two bodies are equal in size, opposite in direction and act along the same line.</li>
</ol>
<div class="lb-eq">ΣF = ma &nbsp;&nbsp;&nbsp; (a measured in an inertial frame)</div>
<p>The first law is really a special case of the second (ΣF = 0 gives a = 0), and it is the whole of statics. The second law is the heart of dynamics. It holds only when the acceleration is measured in an inertial frame. Measured from inside a car that is braking, a coffee cup slides forward with no forward force on it; measured from the road, the cup simply keeps going while the car slows down. Always write ΣF = ma as seen from the ground, then convert.</p>
<p>The third law matters as soon as two bodies interact. When you separate them into free-body diagrams, the force that A exerts on B and the force that B exerts on A must appear with equal magnitudes and opposite directions. In Chapter 4 this is what makes internal forces cancel for a system of particles.</p>
{fig2}
<p>The picture in Figure 2 is how this course writes Newton’s second law. The <b>free-body diagram</b> (FBD) isolates the body and shows every external force on it: weight, contact forces, cable tensions, friction, springs, applied loads. The <b>kinetic diagram</b> shows the result, ma, drawn in the direction you expect the body to accelerate. The two diagrams are equivalent, so the sum of the force components in any direction equals the matching component of ma. In Chapter 6 a rigid-body kinetic diagram will also include a couple Īα.</p>

<h4>4. Units</h4>
<p>Newton’s second law ties together four quantities (force, mass, length, time), so only three of them can have independent units. The two systems in use make different choices.</p>
<table><tr><th></th><th>SI</th><th>U.S. customary</th></tr>
<tr><td>Base units</td><td>mass (kg), length (m), time (s)</td><td>force (lb), length (ft), time (sec)</td></tr>
<tr><td>Derived unit</td><td>force: 1 N = 1 kg·m/s²</td><td>mass: 1 slug = 1 lb·sec²/ft</td></tr>
<tr><td>Standard g</td><td>9.81 m/s²</td><td>32.2 ft/sec²</td></tr>
<tr><td>Weight from mass</td><td>W (N) = m (kg) × 9.81</td><td>m (slug) = W (lb) / 32.2</td></tr></table>
<p>In SI the kilogram is a mass, and the newton is defined as the force that gives one kilogram an acceleration of 1 m/s². In U.S. units the pound is a <b>force</b>, and mass is derived: one slug is the mass that a one-pound force accelerates at 1 ft/sec². A body that “weighs 161 lb” has a mass of 161/32.2 = 5.00 slugs. Writing ΣF = ma with m = 161 is the most common unit error in the course; it makes every acceleration 32 times too small.</p>
<p>Useful conversions: 1 lb = 4.4482 N, 1 ft = 0.3048 m, 1 slug = 14.594 kg, and 1 lbm (a pound of mass, used in commerce) = 0.45359 kg. Keep prefixes straight inside an equation: if forces are in kN, masses in kg and accelerations in m/s², the units do not match. Convert everything to N, kg, m and s first.</p>
<div class="lb-ex"><b>Example 1 · Weight and mass of a truck</b>A pickup weighs 3220 lb on a truck scale. Find its mass in slugs and kilograms and its weight in newtons.
<p>Mass in slugs: m = W/g = 3220/32.2 = <b>{m_slug:.0f} slugs</b>.</p>
<p>Mass in kilograms: a body that weighs 1 lb has a mass of 0.45359 kg, so m = 3220(0.45359) = <b>{m_kg:.0f} kg</b>. (Check: {m_slug:.0f} slugs × 14.594 = {m_slug*14.594:.0f} kg. The small difference comes from rounding g to 32.2 ft/sec² ✓.)</p>
<p>Weight in newtons: W = 3220(4.4482) = {W_N:,.0f} N = <b>{W_N/1000:.1f} kN</b>. (Check: mg = {m_kg:.0f}(9.81) = {m_kg*9.81:,.0f} N ✓.)</p></div>

<h4>5. The law of gravitation</h4>
<p>Any two particles attract each other with a force along the line between them:</p>
<div class="lb-eq">F = G m₁m₂ / r² &nbsp;&nbsp;&nbsp; G = 6.673 × 10⁻¹¹ m³/(kg·s²)</div>
<p>For two people standing next to each other the force is far too small to notice. For the earth and a body near its surface it is the body’s weight. Treating the earth as a sphere of radius R = 6371 km and putting r = R + h in the formula shows how weight changes with altitude h:</p>
<div class="lb-eq">g = g₀ R² / (R + h)² &nbsp;&nbsp;&nbsp; g₀ ≈ 9.825 m/s² (absolute, at the surface)</div>
{fig3}
<p>Two details are worth knowing. First, the value 9.825 m/s² is the “absolute” value, measured in a frame that does not spin with the earth. The earth’s rotation reduces the apparent value slightly, by an amount that depends on latitude, so standard engineering work uses g = 9.81 m/s² (32.2 ft/sec²) and ignores the difference. Second, near the surface the change with height is tiny: going up 10 km lowers g by only 0.3%. The 1/(R + h)² law matters for spacecraft, not for buildings.</p>
<div class="lb-ex"><b>Example 2 · A probe at 2000 km</b>A {mP:.0f} kg probe is {hP:,.0f} km above the earth’s surface. Find g there and the probe’s weight.
<p>g = 9.825 (6371)²/(6371 + 2000)² = 9.825({(R/(R+hP))**2:.4f}) = <b>{gP:.2f} m/s²</b>.</p>
<p>W = mg = {mP:.0f}({gP:.2f}) = <b>{mP*gP:,.0f} N</b>, about {100*gP/g0:.0f}% of its weight on the surface. The mass is still {mP:.0f} kg.</p></div>
<div class="lb-ex"><b>Example 3 · How weak gravity is between ordinary objects</b>Two {m1:.0f} kg lead spheres sit with their centers {d} m apart. Find the attraction between them and compare it with the weight of one sphere.
<p>F = (6.673 × 10⁻¹¹)({m1:.0f})({m2:.0f})/({d})² = <b>{F3*1e7:.2f} × 10⁻⁷ N</b>.</p>
<p>Each sphere weighs {m1:.0f}(9.81) = {W3:.1f} N, so the attraction is about {F3/W3*1e9:.1f} × 10⁻⁹ of its weight. This is why gravity between bodies on the earth is ignored, and only the earth’s pull is kept.</p></div>

<h4>6. Dimensions and checking equations</h4>
<p>Every term of a correct equation has the same <b>dimensions</b>. Use M for mass, L for length and T for time. Velocity has dimensions L/T, acceleration L/T², force ML/T² (from F = ma), work and energy ML²/T². Before using a formula, or after deriving one, check each term. The test cannot prove an equation right, but it catches a large share of algebra slips.</p>
<p>For example, in v² = v₀² + 2a(s − s₀) the left side is (L/T)², and the last term is (L/T²)(L) = L²/T². Both match, so the equation is at least dimensionally sound. If you had written v² = v₀² + 2at, the last term would be L/T, and you would know something was wrong.</p>
<p>Dimensions also tell you the units of constants. A drag force written F = cv² must have c in units of force/(velocity)², which in SI is N·s²/m² = kg/m. A spring constant k in F = kx has units N/m.</p>
<div class="lb-ex"><b>Example 4 · Checking a formula by its dimensions</b>A student derives the period of a mass bouncing on a spring as τ = 2π√(k/m). Is it possible?
<p>k has dimensions of force/length = (ML/T²)/L = M/T². Then k/m has dimensions 1/T², and √(k/m) has dimensions 1/T. A period must have dimensions of T, so the formula is upside down. The correct result (Chapter 8) is τ = 2π√(m/k), whose dimensions are T ✓.</p></div>
<div class="lb-note"><b>Dot notation.</b> Time derivatives are written with dots: ẋ = dx/dt and ẍ = d²x/dt². You will see this everywhere from Chapter 2 on, for instance v = ṡ and a = s̈ = v̇.</div>

<h4>7. How to solve problems in dynamics</h4>
<p>Dynamics problems reward a steady method much more than cleverness. The steps below work for every chapter.</p>
<ol>
<li><b>Read and sketch.</b> Draw the situation, label known values with units, and state what is asked.</li>
<li><b>Choose the approach.</b> Is it kinematics only, or kinetics? If kinetics: does the question link forces to acceleration (use ΣF = ma), forces to speed and position (work-energy), or forces to time and velocity (impulse-momentum)?</li>
<li><b>Choose coordinates.</b> Rectangular, normal-tangential or polar, whichever makes the acceleration simplest to write. Fix a positive direction and stick to it.</li>
<li><b>Draw the diagrams.</b> For kinetics, a complete free-body diagram and a kinetic diagram. Every force shown must come from a contact or from gravity.</li>
<li><b>Write the equations.</b> One per direction, plus any kinematic or constraint relations. Count unknowns against equations before solving.</li>
<li><b>Solve and check.</b> Solve symbolically as far as you can, then substitute numbers. Check the units, the signs, and whether the size of the answer is sensible.</li>
</ol>
<p>Two habits pay off. First, assume a direction for every unknown force and acceleration, and let the sign of the answer tell you whether the guess was right. Second, keep three or four significant figures through a calculation and round only at the end. Engineering data are rarely better than 0.2%, so answers are usually given to three significant figures.</p>

<h4>8. Check yourself</h4>
<ul>
<li>A question asks how far a sliding block travels before it stops. Is that kinematics or kinetics? What if the friction coefficient is given and you must find the acceleration first?</li>
<li>Why can a satellite in orbit have a weight close to its surface weight and still float in the cabin?</li>
<li>A crate “weighs 64.4 lb.” What number do you put for m in ΣF = ma?</li>
<li>Is ΣF = ma true when measured from inside an accelerating elevator?</li>
<li>What are the SI units of the constant c in a drag law F = cv?</li>
<li>Can a car on a highway be treated as a particle? Give one question where it can and one where it cannot.</li>
</ul>

<h4>Summary</h4>
<p>Dynamics has two halves: kinematics describes motion, kinetics relates it to forces through ΣF = ma, with the acceleration measured in an inertial frame. Newton’s third law makes action and reaction equal and opposite. SI takes mass, length and time as base units, so force is derived (1 N = 1 kg·m/s²); U.S. units take force as base, so mass is derived (1 slug = 1 lb·sec²/ft, m = W/32.2). Gravitation gives F = Gm₁m₂/r² and g = g₀R²/(R + h)². Every correct equation is dimensionally consistent, which is a quick check worth making every time. Solve by sketching, choosing a method and coordinates, drawing the free-body and kinetic diagrams, writing one equation per unknown, and checking the result.</p>
'''

open('dyintro.html', 'w', encoding='utf-8').write(html)
print('dyintro.html', len(html.split()), 'words (rough)')
