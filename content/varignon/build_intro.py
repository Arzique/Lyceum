# builds intro.html: long chapter notes for Varignon, Ch 1 (units, Newton's laws, problem solving)
import math

def arrow(x1, y1, x2, y2, cls='arr', head=9):
    a = math.atan2(y2 - y1, x2 - x1)
    hx1, hy1 = x2 - head * math.cos(a - 0.4), y2 - head * math.sin(a - 0.4)
    hx2, hy2 = x2 - head * math.cos(a + 0.4), y2 - head * math.sin(a + 0.4)
    return '<line class="%s" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/><polygon class="arrh" points="%.1f,%.1f %.1f,%.1f %.1f,%.1f"/>' % (cls, x1, y1, x2 - 3 * math.cos(a), y2 - 3 * math.sin(a), x2, y2, hx1, hy1, hx2, hy2)

# Fig 1: a force is a vector: magnitude, direction, sense, line of action
f1 = '<svg viewBox="0 0 640 250" role="img" aria-label="A force drawn as an arrow on a block with its line of action dashed">'
f1 += '<line class="gr" x1="40" y1="200" x2="400" y2="200"/>'
f1 += '<rect class="body" x="150" y="130" width="110" height="70" rx="4"/>'
f1 += '<line class="ax" x1="70" y1="215" x2="360" y2="30" stroke-dasharray="6 4"/>'
f1 += arrow(205, 165, 330, 85, 'arr', 11) + '<circle class="dt2" cx="205" cy="165" r="4.5"/>'
f1 += '<line class="gr" x1="205" y1="165" x2="345" y2="165" stroke-dasharray="3 3"/>'
f1 += '<path class="ax" d="M 262 165 A 57 57 0 0 0 253 135"/><text x="270" y="155">θ</text>'
f1 += '<text x="338" y="80" class="ti">F</text>'
f1 += '<text class="sm" x="190" y="186" text-anchor="end">point of application</text>'
f1 += '<text class="sm" x="85" y="238">line of action (the infinite line through the force)</text>'
f1 += '<text x="430" y="60" class="ti">A force has four things</text>'
f1 += '<text x="430" y="88">1. magnitude: the length of the arrow, in N or lb</text>'
f1 += '<text x="430" y="112">2. direction: the angle θ of the line of action</text>'
f1 += '<text x="430" y="136">3. sense: which way along that line (arrowhead)</text>'
f1 += '<text x="430" y="160">4. point of application (where it acts)</text>'
f1 += '<text class="sm" x="430" y="188">For a rigid body (Ch 2) the point can slide along the</text><text class="sm" x="430" y="203">line of action without changing the outside effect.</text></svg>'

# Fig 2: Newton's third law on a book on a table
f2 = '<svg viewBox="0 0 640 290" role="img" aria-label="A book on a table and the free-body diagram of the book">'
f2 += '<text class="ti" x="20" y="28">The situation</text>'
f2 += '<rect class="body" x="40" y="150" width="230" height="22"/><text class="sm" x="48" y="188">table</text>'
f2 += '<rect class="body" x="100" y="86" width="110" height="64" rx="3"/><text x="130" y="124">book</text>'
f2 += '<text class="ti" x="340" y="28">Free-body diagram of the book</text>'
f2 += '<rect class="body" x="380" y="80" width="110" height="64" rx="3"/><text x="410" y="118">book</text>'
f2 += arrow(435, 112, 435, 190, 'arr', 10) + '<text class="ti" x="445" y="186">W</text>'
f2 += arrow(405, 198, 405, 146, 'arr', 10).replace('class="arr"', 'class="arr" style="stroke:#2dd4bf"').replace('class="arrh"', 'class="arrh" style="fill:#2dd4bf"')
f2 += '<text class="ti" x="383" y="190" style="fill:#2dd4bf">N</text>'
f2 += '<text class="sm" x="520" y="104">W: pull of the Earth on the book (down)</text><text class="sm" x="520" y="122">N: push of the table on the book (up)</text>'
f2 += '<text x="20" y="236" class="ti">Third-law pairs (always on two different bodies)</text>'
f2 += '<text x="20" y="258">book pushes down on table ↔ table pushes up on book (N)</text>'
f2 += '<text x="20" y="278">book pulls Earth up ↔ Earth pulls book down (W)</text>'
f2 += '<text class="sm" x="400" y="258">W and N are equal here only because ΣF = 0</text><text class="sm" x="400" y="274">(first law). They are not a third-law pair.</text></svg>'

# Fig 3: mass and weight in the two systems
f3 = '<svg viewBox="0 0 640 235" role="img" aria-label="The same crate described in SI and in U.S. customary units">'
f3 += '<rect class="body" x="30" y="30" width="270" height="170" rx="10"/><rect class="body" x="340" y="30" width="270" height="170" rx="10"/>'
f3 += '<text class="ti" x="48" y="56" style="fill:#2dd4bf">SI units</text><text class="ti" x="358" y="56" style="fill:#f59e0b">U.S. customary units</text>'
f3 += '<text x="48" y="86">base units: kg, m, s</text><text x="358" y="86">base units: lb, ft, s</text>'
f3 += '<text x="48" y="110">mass m = 60 kg (base)</text><text x="358" y="110">weight W = 132 lb (base)</text>'
f3 += '<text x="48" y="134">W = mg = 60(9.81)</text><text x="358" y="134">m = W/g = 132.3/32.2</text>'
f3 += '<text x="48" y="158" class="ti">W = 589 N (derived)</text><text x="358" y="158" class="ti">m = 4.11 slug (derived)</text>'
f3 += '<text class="sm" x="48" y="184">1 N = 1 kg·m/s²</text><text class="sm" x="358" y="184">1 slug = 1 lb·s²/ft = 14.59 kg</text>'
f3 += '<text class="sm" x="320" y="222" text-anchor="middle">Same crate, same physics: 589 N = 132 lb (1 lb = 4.448 N, course factor 4.45)</text></svg>'

# Fig 4: problem-solving flow
f4 = '<svg viewBox="0 0 640 200" role="img" aria-label="Five steps for solving a statics problem">'
steps = [('1  Read', 'given, find,', 'units, sketch'), ('2  Model', 'idealize: particle,', 'rigid body, loads'), ('3  Diagram', 'free-body diagram,', 'axes, signs'), ('4  Equations', 'ΣF = 0, ΣM = 0,', 'solve symbolically'), ('5  Check', 'units, size,', 'second method')]
for i, (a, b, c) in enumerate(steps):
    x = 14 + i * 124
    f4 += '<rect class="body" x="%d" y="50" width="108" height="96" rx="8"/><text class="ti" x="%d" y="78" style="fill:#2dd4bf">%s</text><text class="sm" x="%d" y="104">%s</text><text class="sm" x="%d" y="120">%s</text>' % (x, x + 10, a, x + 10, b, x + 10, c)
    if i < 4:
        f4 += arrow(x + 108, 98, x + 124, 98, 'arr', 8)
f4 += '<path class="ax" d="M 560 150 Q 560 184 320 184 Q 80 184 68 152" stroke-dasharray="4 4"/>'
f4 += '<text class="sm" x="320" y="180" text-anchor="middle">if the check fails, go back to step 2 or 3</text>'
f4 += '<text class="ti" x="14" y="30">Five steps, every problem</text></svg>'

html = f'''
<h4>What this chapter is for</h4>
<p>Statics is the part of mechanics that studies bodies that are <b>at rest, or moving at a steady velocity</b>, under the action of forces. In such a body every force is balanced by others, and the whole subject comes down to writing down that balance correctly. Before you can do that you need three things, and they are what this chapter builds: a clear idea of what a force is and how it behaves (Newton's laws), a way to attach numbers to it that does not break (units), and a routine for setting a problem up so that mistakes are caught early (problem solving). None of the mathematics here is hard. Most of the points lost on statics exams come from the habits in this chapter: a unit slipped, a sign dropped, a free-body diagram skipped.</p>
<p>By the end you should be able to: state Newton's three laws and the law of gravitation and say what each is used for; keep SI and U.S. customary units straight, including the difference between mass and weight; convert between systems with the course factors; give answers with a sensible number of digits; and follow a five-step routine for every problem in the course.</p>

<h4>1. Mechanics and where statics fits</h4>
<p><b>Mechanics</b> is the physical science of the effects of forces on bodies. It splits into two parts: <b>statics</b>, where bodies are in equilibrium (no acceleration), and <b>dynamics</b>, where they accelerate. Statics is really the special case of dynamics in which the acceleration is zero, but it is worth its own course because the questions are different. In dynamics you ask "how does it move?". In statics you ask "what forces must the supports, cables and joints provide so that it does not?". The answers are the loads that decide how strong a beam, a pin or a truss member must be, which is why statics is the base of structural and machine design.</p>

<h4>2. Basic concepts</h4>
<ul>
<li><b>Space</b> is the region occupied by bodies, with positions given by coordinates measured from a reference point. Three coordinates for three-dimensional problems, two for plane problems.</li>
<li><b>Time</b> is needed for dynamics. Statics does not need it, because nothing is changing.</li>
<li><b>Mass</b> is the measure of a body's resistance to a change in its motion, and also the source of its gravitational attraction. It does not depend on where the body is.</li>
<li><b>Force</b> is the action of one body on another. It can be a contact force (a push, a tension in a cable, friction) or a body force acting through a distance (gravity, magnetic attraction). A force is a <b>vector</b>: it has magnitude, direction and sense, and the point where it is applied (Figure 1).</li>
</ul>
<figure>{f1}<figcaption><b>Figure 1.</b> A force on a block. The arrow shows the magnitude (its length) and the sense (its head); the dashed line is the line of action, and the dot is the point of application. Forces are added as vectors, never as plain numbers.</figcaption></figure>
<p>Two idealizations are used throughout. A <b>particle</b> has mass but negligible size, so every force on it passes through one point, and only force balance matters. A <b>rigid body</b> is a body whose deformation is so small compared with its size that it can be ignored when finding the forces. For a rigid body, forces at different points matter through their <i>moments</i>, which is the subject of Chapter 2. A beam that sags a few millimeters over six meters is a rigid body for the purpose of finding its reactions. The deflection itself is a different question that belongs to strength of materials.</p>
<p>A force that is spread over an area or a length is a <b>distributed load</b>. It is usually replaced by a single <b>concentrated force</b> acting at a point. That is another idealization. It is allowed when you only want the total effect on the body, and it will be justified properly in Chapter 5.</p>

<h4>3. Scalars and vectors</h4>
<p>A <b>scalar</b> has only a magnitude: mass, time, length, temperature, energy. Scalars add like ordinary numbers. A <b>vector</b> has magnitude, direction and sense, and adds by the <b>parallelogram law</b>: two vectors <b>P</b> and <b>Q</b> drawn from the same point have a sum <b>R</b> equal to the diagonal of the parallelogram they span, or equivalently by placing them head to tail. Because of this, 30 N plus 40 N is not 70 N unless the two forces point the same way; at right angles it is 50 N, and for opposite senses it is 10 N.</p>
<p>Force, velocity, acceleration, displacement and moment are vectors. In this course a vector is written in bold (<b>F</b>), and its magnitude in plain italics (F). A <b>free</b> vector can be moved anywhere (a couple, as you will see in Chapter 2). A <b>sliding</b> vector can be moved along its line of action (a force on a rigid body). A <b>fixed</b> vector must stay at its point of application. Which of these a given vector is decides what you are allowed to do with it, which is one of the first ideas that pays off later.</p>
<p>Any vector can be <b>resolved</b> into components along chosen axes. The most common choice is rectangular: <b>F</b> = F<sub>x</sub><b>i</b> + F<sub>y</sub><b>j</b>, with F<sub>x</sub> = F cos θ and F<sub>y</sub> = F sin θ when θ is measured from the x-axis. Chapter 2 is mostly about doing this well.</p>

<h4>4. Newton's laws</h4>
<p>Everything in statics follows from three laws that Newton stated for a particle, plus the law of gravitation.</p>
<h5>First law</h5>
<p>A particle at rest, or moving in a straight line at constant speed, stays that way unless an unbalanced force acts on it. This is the law that makes the idea of equilibrium meaningful: <b>no change in motion means no net force</b>. It is why ΣF = 0 is the condition used for every problem in this course.</p>
<h5>Second law</h5>
<p>The acceleration of a particle is proportional to the resultant force on it and in the direction of that force:</p>
<div class="lb-eq">ΣF = ma</div>
<p>In statics a = 0, so ΣF = 0. This is the same law, with the motion removed. You will often use the full form in SI or U.S. units to turn a mass into a weight, and the units of force are defined by it: <b>1 N = 1 kg·m/s²</b>, and <b>1 lb = 1 slug·ft/s²</b>.</p>
<h5>Third law</h5>
<p>The forces of action and reaction between two bodies are equal in magnitude, opposite in direction and along the same line. Students who find free-body diagrams confusing often mix up this law with the first. Figure 2 shows the difference: the weight W and the table's push N both act on the <i>book</i>, so they are <b>not</b> a third-law pair, even though they happen to be equal in magnitude. A third-law pair always acts on <b>two different bodies</b>. When you isolate a body in a free-body diagram, you draw only the forces <i>on</i> that body.</p>
<figure>{f2}<figcaption><b>Figure 2.</b> A book resting on a table. On the free-body diagram of the book there are two forces, W and N, which balance. The partner of N (the book pushing down on the table) is drawn on the table's free-body diagram, not on the book's.</figcaption></figure>
<h5>Law of gravitation</h5>
<p>Any two particles attract each other with a force along the line joining them:</p>
<div class="lb-eq">F = G m₁m₂ / r² &nbsp;&nbsp; G = 6.673 × 10⁻¹¹ m³/(kg·s²)</div>
<p>For a body near the Earth's surface this becomes the familiar weight W = mg. Writing F = G m M / R² and defining g = GM/R² gives g = 9.81 m/s² (32.2 ft/s²). It varies a little with latitude and altitude, but 9.81 is good enough for this course unless a problem says otherwise.</p>

<h4>5. Units: SI and U.S. customary</h4>
<p>Statics problems in this course use two systems of units, and often one problem will give some data in each. The only truly safe habit is to carry <b>units on every number</b> and to convert everything to one system before doing arithmetic.</p>
<table><tr><th>Quantity</th><th>SI</th><th>U.S. customary</th></tr>
<tr><td>Length</td><td>meter, m (base)</td><td>foot, ft (base); 1 ft = 0.3048 m, 1 ft = 12 in.</td></tr>
<tr><td>Time</td><td>second, s (base)</td><td>second, s (base)</td></tr>
<tr><td>Mass</td><td>kilogram, kg (base)</td><td>slug (derived): 1 slug = 1 lb·s²/ft = 14.59 kg</td></tr>
<tr><td>Force</td><td>newton, N (derived): 1 N = 1 kg·m/s²</td><td>pound, lb (base); 1 kip = 1000 lb</td></tr>
<tr><td>Moment</td><td>N·m, kN·m</td><td>lb·ft, lb·in., kip·ft</td></tr>
<tr><td>Line load</td><td>N/m, kN/m</td><td>lb/ft, kip/ft</td></tr>
<tr><td>Pressure, stress</td><td>Pa = N/m², MPa = N/mm²</td><td>psi = lb/in.², ksi = kip/in.²</td></tr></table>
<h5>The key difference: what is the base unit?</h5>
<p>In SI, <b>mass is the base quantity</b> and force is derived. In U.S. customary, <b>force is the base quantity</b> and mass is derived. This is the single most common source of unit mistakes. The pound is a <i>force</i>. If a problem says a crate "weighs 200 lb", that is a force, and its mass is 200/32.2 = 6.21 slug. If it says a crate "has a mass of 200 kg", then its weight is 200(9.81) = 1962 N. Never put pounds into ΣF = ma as a mass.</p>
<figure>{f3}<figcaption><b>Figure 3.</b> One crate, described both ways. SI starts from the mass and derives the weight; U.S. customary starts from the weight and derives the mass. Both give the same physical crate.</figcaption></figure>
<h5>Prefixes and good habits</h5>
<ul>
<li>Use prefixes that keep numbers between 0.1 and 1000: write 12.5 kN, not 12,500 N; write 4.7 mm, not 0.0047 m.</li>
<li>In a moment M = Fd, convert the length to meters first. A force in kN and a length in mm gives a moment in N·m only after a factor of 1000 is accounted for.</li>
<li>Check <b>dimensional homogeneity</b>: every term in an equation must have the same units. If a force equation has a term in N·m, something is wrong.</li>
<li>For conversions, use the factors this course uses and stick with them: 1 lb = 4.45 N (exactly 4.4482), 1 ft = 0.3048 m, g = 9.81 m/s² = 32.2 ft/s². Changing the factor between steps creates differences in the last digit.</li>
</ul>

<h4>6. Accuracy, limits and approximations</h4>
<p>Real data are never exact: a measured length of 3.2 m means somewhere between 3.15 and 3.25 m. Reporting an answer to six digits implies precision the data do not have. The working rule for this course is:</p>
<ul>
<li>Give answers to <b>three significant figures</b>, or to four if the leading digit is 1 (so 1.234 kN, but 56.7 kN).</li>
<li>Keep extra digits in the intermediate steps, and round only at the end. Rounding at every step builds up error.</li>
<li>Data like "2 m" or "100 N" in a textbook problem are treated as exact unless the problem says otherwise.</li>
</ul>
<p>Be wary of <b>subtracting nearly equal numbers</b>, which loses digits, and of trusting a calculator display. Check the size of the result: a bolt that must carry a tension of 3×10¹² N, or a person with a mass of 0.2 kg, is a sign that a unit or a power of ten went wrong.</p>

<p><b>Limits and approximations.</b> Two kinds of simplification appear all the time. A <b>differential element</b> (an element of length dx, say) may be treated as having a negligible second-order change, which is how integrals for centroids and distributed loads are set up in Chapter 5. And for a <b>small angle</b>, measured in <i>radians</i>, you may use sin θ ≈ tan θ ≈ θ and cos θ ≈ 1 − θ²/2. At θ = 5° (0.0873 rad), sin θ = 0.08716 and θ = 0.08727, a difference of about 0.1%. The approximations fail quickly after about 10°, and they are only valid in radians: using θ in degrees in these formulas gives nonsense.</p>
<h4>7. How to solve a statics problem</h4>
<p>Problem solving in this course is a skill with a routine, not a talent. Follow the same five steps every time (Figure 4), and write them down: a grader, and you, six weeks later, will be able to follow your work.</p>
<figure>{f4}<figcaption><b>Figure 4.</b> The routine. Most errors that are found at the check step come from steps 2 and 3, so spend your time there.</figcaption></figure>
<ol>
<li><b>Read.</b> Identify what is given, what is asked, and the units. Draw a clear sketch, large enough to label.</li>
<li><b>Model.</b> Decide what idealizations are reasonable: particle or rigid body, smooth or rough surfaces, weightless cables or members, concentrated or distributed loads. State them.</li>
<li><b>Draw the free-body diagram.</b> Isolate the body, draw every external force <i>on</i> it, including the reactions where supports were removed, label them, and choose axes and a sign convention (counterclockwise moments positive, for instance). From Chapter 3 on, this is the most important step.</li>
<li><b>Write the equations and solve.</b> Apply ΣF = 0 and ΣM = 0. Solve in symbols as far as you can, then substitute numbers with units. Count unknowns against equations first, because you cannot solve three unknowns from two equations.</li>
<li><b>Check.</b> Are the units right? Is the size reasonable? Does the sign agree with what the picture suggests? If possible, verify with a second method, for example by taking moments about a different point.</li>
</ol>

<h4>8. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · Mass or weight, in both systems</b>A person weighs 150 lb. Find the weight in newtons and the mass in slugs and in kilograms.
<p>Weight in newtons: W = 150(4.45) = <b>667 N</b>. Mass in slugs: m = W/g = 150/32.2 = <b>4.66 slug</b>. Mass in kilograms: m = 667/9.81 = <b>68.0 kg</b>. Check: 4.66 slug × 14.59 kg/slug = 68.0 kg. ✓</p></div>
<div class="lb-ex"><b>Example 2 · A car in U.S. units</b>A car has a mass of 2000 kg. What is its weight in kN, and in pounds?
<p>W = mg = 2000(9.81) = 19 620 N = <b>19.6 kN</b>. In pounds, W = 19 620/4.45 = <b>4410 lb</b>. As a check, a 2000-kg car is about 4400 lb, in line with a typical sedan.</p></div>
<div class="lb-ex"><b>Example 3 · A moment with mixed units</b>A force of 2.5 kN acts at a perpendicular distance of 350 mm from a pivot. Find the moment about the pivot.
<p>Put the distance in meters first: 350 mm = 0.350 m. M = Fd = 2.5(0.350) = 0.875 kN·m = <b>875 N·m</b>. If you had multiplied 2.5 by 350 you would have got 875 and unit confusion: the number is the same, but kN·mm is not N·m, and the mix of units is how factors of 1000 get lost.</p></div>
<div class="lb-ex"><b>Example 4 · The second law in both systems</b>A 500-lb crate sits on a smooth floor and is pulled horizontally with a force of 100 lb. Find its acceleration.
<p>U.S. units: m = W/g = 500/32.2 = 15.5 slug. a = F/m = 100/15.5 = <b>6.44 ft/s²</b>. SI check: F = 100(4.45) = 445 N and m = 500(4.45)/9.81 = 227 kg, so a = 445/227 = 1.96 m/s². Converting, 6.44 ft/s² × 0.3048 = 1.96 m/s². ✓ The accelerations agree, which they must.</p></div>
<div class="lb-ex"><b>Example 5 · Gravitation, big and small</b>(a) Two 1000-kg objects are 2.0 m apart. What force of attraction acts between them? (b) How does the weight of an object at the altitude of the International Space Station (about 400 km) compare with its weight on the ground?
<p>(a) F = Gm₁m₂/r² = (6.673×10⁻¹¹)(1000)(1000)/2.0² = <b>1.7×10⁻⁵ N</b>, a force far too small to notice. This is why gravity between everyday objects is ignored in statics. (b) Weight scales with 1/r², so the ratio is (R/(R + h))² with R = 6371 km: (6371/6771)² = <b>0.885</b>. A person at that altitude still has about 89% of their weight. Astronauts are "weightless" because they are in free fall, not because gravity is absent.</p></div>

<div class="lb-ex"><b>Example 6 · A small angle</b>A taut cable carries a tension T = 400 N and sags so that each half makes 4° with the horizontal. Find the vertical force it applies to the point where the halves meet.
<p>Exact: 2T sin 4° = 2(400)(0.06976) = 55.8 N. Small-angle form: 2T θ with θ = 4° = 0.06981 rad, giving 2(400)(0.06981) = 55.8 N. The two agree to three significant figures, so the approximation is fine at this size of angle. (Note: the approximation requires radians; using θ = 4 would give 3200 N, a large error.)</p></div>
<h4>9. Check yourself</h4>
<ul>
<li>A block rests on a table. Name the two forces on the block that balance. Are they an action–reaction pair? (No. They act on the same body.)</li>
<li>A crate "weighs 80 lb". What is its mass in slugs? What is its weight in newtons?</li>
<li>Why does an answer of 4.456 kN appear to be more precise than it should be if the data have three significant figures?</li>
<li>What are the first three things to do when starting any statics problem?</li>
<li>Two forces of 30 N and 40 N act on a particle. What are the largest and smallest possible resultants? (70 N and 10 N.)</li>
<li>Check the units: is ΣF = ma consistent in the U.S. customary system when F is in lb, m in slugs and a in ft/s²? (1 lb = 1 slug·ft/s², so yes.)</li>
</ul>
<h4>Summary</h4>
<p>Statics is the study of bodies in equilibrium, and it rests on Newton's laws: no net force means no change of motion (first), ΣF = ma (second), and forces between two bodies come in equal, opposite pairs acting on different bodies (third). A force is a vector with magnitude, direction, sense and point of application. In SI, mass is base and force derived (1 N = 1 kg·m/s²); in U.S. units force is base and mass derived (1 slug = 1 lb·s²/ft). Weight is W = mg. Carry units on every number, convert with one set of factors, and report three significant figures. And solve every problem with the same five steps: read, model, draw the free-body diagram, write and solve the equations, check.</p>
'''
open('intro.html', 'w', encoding='utf-8').write(html)
print(len(html.split()), 'tokens')
