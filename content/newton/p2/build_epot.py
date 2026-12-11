# builds epot.html: full chapter notes for Newton Physics 2, Ch 23 (electric potential energy and potential). Run from this folder.
import math
from figs import *

k = 8.99e9; qe = 1.602e-19; me = 9.109e-31; mp = 1.673e-27

# ---------- Figure 1: potential energy of two point charges against separation ----------
ox, oy, w, h = 90, 30, 470, 230
X = lambda r: ox + w * r / 5.0
Y = lambda u: oy + h / 2 - (h / 2 - 10) * u / 3.0
b = line(ox, oy + h / 2, ox + w, oy + h / 2) + line(ox, oy, ox, oy + h) + t(ox + w, oy + h / 2 + 18, 'r', 'sm', 'end') + t(ox, oy - 8, 'U', 'ti')
b += curve(lambda r: 1.0 / r, 0.34, 5, X, Y, 90, 'c3') + curve(lambda r: -1.0 / r, 0.34, 5, X, Y, 90, 'c1')
b += t(X(2.2), Y(1.9), 'like charges: U &gt; 0', 'sm') + t(X(2.2), Y(1.9) + 16, 'they repel, and U falls as r grows', 'sm')
b += t(X(2.2), Y(-1.5), 'opposite charges: U &lt; 0', 'sm') + t(X(2.2), Y(-1.5) + 16, 'they attract, and U rises toward 0', 'sm')
b += t(X(1.0), oy + h / 2 - 6, 'U = 0 at r = ∞ (far apart)', 'sm')
b += circle(X(1.5), Y(1 / 1.5), 4, 'dt') + circle(X(3.5), Y(-1 / 3.5), 4, 'dt')
fig1 = fig(1, svg(640, 290, 'Potential energy of two point charges against their separation', b),
           'The electric potential energy of two point charges, U = kq₁q₂/r, taking U = 0 when they are infinitely far apart. Like charges (pink) start high and give up energy as they move apart; opposite charges (teal) sit below zero and need energy to be pulled apart.')

# ---------- Figure 2: potential of a point charge: equipotential circles and field lines ----------
cx, cy = 190, 150
b = ''
for rr, lab in ((40, 'V₀'), (80, 'V₀/2'), (120, 'V₀/3')):
    b += '<circle class="gr" cx="%d" cy="%d" r="%d" fill="none" stroke-dasharray="5 4"/>' % (cx, cy, rr)
    b += t(cx + rr * math.cos(0.39) + 2, cy - rr * math.sin(0.39) - 4, lab, 'sm')
for a in range(0, 360, 45):
    ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
    b += arrow(cx + 14 * ca, cy + 14 * sa, cx + 132 * ca, cy + 132 * sa, 'c3', '#f472b6', 8)
b += circle(cx, cy, 11, 'dt') + t(cx, cy + 5, '+q', 'sm', 'middle')
b += t(400, 70, 'V = kq/r', 'ti') + t(400, 98, 'Doubling the distance halves V.', 'sm') + t(400, 118, 'Dashed circles: points at the same V', 'sm')
b += t(400, 134, '(equipotentials).', 'sm') + t(400, 164, 'Arrows: the electric field. It points', 'sm') + t(400, 180, 'away from +q, from high V to low V,', 'sm')
b += t(400, 196, 'and crosses every equipotential', 'sm') + t(400, 212, 'at a right angle.', 'sm')
fig2 = fig(2, svg(660, 300, 'Equipotential circles and electric field lines around a positive point charge', b),
           'Around a positive point charge the equipotentials are circles and the field lines are radial. The circles are drawn at radii r, 2r and 3r, so the potential there is V₀, V₀/2 and V₀/3.')

# ---------- Figure 3: uniform field between two plates ----------
b = rect(120, 40, 360, 12, 'body', 2) + rect(120, 228, 360, 12, 'body', 2)
b += t(130, 36, '+ plate, V = 300 V', 'sm') + t(130, 258, '− plate, V = 0', 'sm')
for x in (170, 250, 330, 410):
    b += arrow(x, 58, x, 220, 'c3', '#f472b6', 9)
for yy, lab in ((100, '225 V'), (140, '150 V'), (180, '75 V')):
    b += line(120, yy, 480, yy, 'gr', '5 4') + t(486, yy + 4, lab, 'sm')
b += circle(290, 80, 6, 'dt') + t(300, 76, 'a', 'ti') + circle(290, 200, 6, 'dt') + t(300, 206, 'b', 'ti')
b += line(100, 52, 100, 228, 'ax') + arrow(100, 52, 100, 46, 'ax', 'arrh', 1) + t(92, 144, 'd', 'ti', 'end')
b += t(560, 120, 'E = V/d', 'ti') + t(560, 142, 'points from', 'sm') + t(560, 158, 'high V to low V', 'sm')
fig3 = fig(4, svg(660, 270, 'A uniform electric field between two charged parallel plates with equipotential lines', b),
           'Between two parallel plates the field is uniform and the potential changes linearly with position. The dashed equipotentials are equally spaced, each 75 V below the one above it. A positive charge moved from a to b goes down the potential hill and speeds up.')

# ---------- Figure 4: potential along the line through two opposite charges ----------
ox, oy, w, h = 60, 30, 540, 230
X = lambda x: ox + w * (x + 3) / 6.0
Y = lambda v: oy + h / 2 - (h / 2 - 8) * v / 6.0
def V(x):
    return 1.0 / abs(x + 1) - 1.0 / abs(x - 1)
b = line(ox, oy + h / 2, ox + w, oy + h / 2) + line(ox, oy, ox, oy + h) + t(ox + w, oy + h / 2 + 16, 'x', 'sm', 'end') + t(ox, oy - 8, 'V', 'ti')
for lo, hi in ((-3, -1.18), (-0.82, 0.82), (1.18, 3)):
    n = 80
    pts = []
    for i in range(n + 1):
        x = lo + (hi - lo) * i / n
        v = max(-6, min(6, V(x)))
        pts.append((X(x), Y(v)))
    b += poly(pts, 'c1')
b += circle(X(-1), oy + h / 2, 6, 'dt') + t(X(-1), oy + h / 2 + 22, '+q', 'sm', 'middle') + circle(X(1), oy + h / 2, 6, 'dt2') + t(X(1), oy + h / 2 - 12, '−q', 'sm', 'middle')
b += circle(X(0), oy + h / 2, 4, 'dt') + t(X(0) + 10, oy + h / 2 - 12, 'V = 0 midway', 'sm')
b += t(X(-2.9), Y(1.9), 'V &gt; 0 near +q', 'sm') + t(X(1.4), Y(-3.8), 'V &lt; 0 near −q', 'sm')
fig4 = fig(3, svg(660, 290, 'Potential along the line through a positive and a negative charge', b),
           'The potential along the line through +q and −q (equal size). Each charge contributes kq/r with its own sign, and the curve is simply their sum, point by point. It is large and positive close to +q, large and negative close to −q, and crosses zero at the midpoint.')

# ---------- numbers for the examples ----------
U1 = k * 3.0e-9 * (-5.0e-9) / 0.20
V2 = k * (4.0e-9 - 2.0e-9) / 0.25
K3 = 2000 * qe; v3e = math.sqrt(2 * K3 / me); v3p = math.sqrt(2 * K3 / mp)
E4 = 300 / 0.015; F4 = qe * E4; a4 = F4 / me
K5 = 5.0e6 * qe; r5 = k * 2 * 79 * qe * qe / K5

html = '''<h4>What this chapter is for</h4>
<p>Chapters 17 to 20 were about heat and energy in matter. Starting here, the course turns to electricity. You already know the electric force between charges (Coulomb&rsquo;s law) and the electric field it creates. This chapter does for electricity what potential energy did for gravity in mechanics: it replaces force and vectors with <b>energy</b> and numbers, and that usually makes problems far easier.</p>
<p>By the end you should be able to: find the potential energy of a group of point charges; define and calculate electric potential and potential difference; use energy conservation for a charge moving through a potential difference; relate a uniform field to a potential difference with V = Ed; and read equipotential pictures.</p>

<h4>1. Electric potential energy</h4>
<p>Lift a rock and you store gravitational potential energy, because the gravitational force is <b>conservative</b>: the work it does between two points does not depend on the path. The electric force between stationary charges is conservative too. So the work it does when a charge moves from point a to point b can be written as a drop in a potential energy:</p>
<div class="lb-eq">W<sub>a→b</sub> = U<sub>a</sub> − U<sub>b</sub></div>
<p>For two point charges q₁ and q₂ a distance r apart, with U defined to be zero when they are infinitely far apart, the potential energy is</p>
<div class="lb-eq">U = k q₁q₂ / r &nbsp;&nbsp;&nbsp;&nbsp; k = 1/(4πε₀) = 8.99 × 10<sup>9</sup> N·m²/C²</div>
<p>The signs of the charges go into the formula, so U can be positive or negative:</p>
<ul>
<li><b>Like charges</b> (both + or both −): U is positive. They repel, so work must be done to push them closer, and they gain kinetic energy if released and allowed to fly apart.</li>
<li><b>Opposite charges</b>: U is negative. They attract. Zero energy (infinite separation) is <i>higher</i> than where they sit, so you must supply energy, an amount |U|, to pull them infinitely far apart.</li>
</ul>
''' + fig1 + '''
<p>For a collection of more than two charges, add up U for every <i>pair</i>, once each. Three charges have three pairs; four have six. The total is the work needed to assemble the arrangement from infinitely far away. A common slip is to count a pair twice or to forget one.</p>

<h4>2. Electric potential: energy per unit charge</h4>
<p>The potential energy depends on both charges, but often you care about the effect of one set of source charges on whatever charge happens to be placed nearby. The trick, just as with the electric field, is to divide out the test charge. <b>Electric potential</b> is the potential energy per unit charge:</p>
<div class="lb-eq">V = U / q₀ &nbsp;&nbsp;&nbsp;&nbsp; unit: 1 volt = 1 J/C</div>
<p>Potential is a property of the <i>location</i> in the field of the source charges, whether or not a test charge is there. Put a charge q at a point where the potential is V and its potential energy is U = qV.</p>
<p>For a single point charge q the potential at distance r is</p>
<div class="lb-eq">V = k q / r</div>
<p>It is positive near a positive charge, negative near a negative charge, and falls to zero far away. Note the contrast with the field, which falls as 1/r². Potential falls only as 1/r, so it reaches farther.</p>
''' + fig2 + '''
<h4>3. Many charges: potential is a scalar</h4>
<p>The electric field is a vector, so combining the fields of several charges means adding components and angles. Potential is a <b>scalar</b>, a plain number, so the potential at a point is just the algebraic sum of the contributions:</p>
<div class="lb-eq">V = Σ kqᵢ / rᵢ</div>
<p>Each term carries the sign of its own charge, and rᵢ is the distance from that charge to the point where you want V. There are no directions to worry about, which is exactly why finding the potential first and the field afterward is often the easier route. For a continuous distribution (a ring, a rod, a disk) you divide the charge into small pieces dq and integrate k dq / r; the same rule applies, and symmetry often makes r the same for every piece.</p>
''' + fig4 + '''
<h4>4. Potential difference and the motion of charges</h4>
<p>Only <i>differences</i> in potential have physical meaning, just as only differences in height matter for a falling rock. The zero of potential is a choice (for point charges, infinity). The difference between two points is the <b>potential difference</b> or <b>voltage</b>, V<sub>ab</sub> = V<sub>a</sub> − V<sub>b</sub>, and it equals the work per unit charge done by the electric force as a charge moves from a to b.</p>
<p>When a charge q moves from a to b, its potential energy changes by</p>
<div class="lb-eq">ΔU = q (V<sub>b</sub> − V<sub>a</sub>) = qΔV</div>
<p>If only the electric force acts, mechanical energy is conserved:</p>
<div class="lb-eq">K<sub>a</sub> + qV<sub>a</sub> = K<sub>b</sub> + qV<sub>b</sub> &nbsp;&nbsp;&nbsp;&nbsp; so &nbsp;&nbsp; ΔK = −qΔV</div>
<p>Read this carefully for signs. A <i>positive</i> charge speeds up when it moves toward <i>lower</i> potential, like a ball rolling downhill. A <i>negative</i> charge does the opposite: it speeds up when it moves toward <i>higher</i> potential, because for it the &ldquo;downhill&rdquo; direction (lower potential energy) is where V is larger.</p>
<p>The <b>electron volt</b> is an energy unit built for this. One electron volt is the energy an elementary charge e gains going through one volt:</p>
<div class="lb-eq">1 eV = (1.602 × 10<sup>−19</sup> C)(1 V) = 1.602 × 10<sup>−19</sup> J</div>
<p>A particle with charge ±e that moves through 2000 V has 2000 eV of kinetic energy change, with no arithmetic. An alpha particle (charge 2e) through the same 2000 V gains 4000 eV. Be careful to keep the <i>volt</i> (energy per charge) and the <i>electron volt</i> (energy) apart.</p>

<h4>5. Uniform fields: V = Ed</h4>
<p>The simplest field is the uniform field between two large parallel plates. The force on a charge is constant, qE, so the work as it moves a distance d along the field is qEd. Dividing by q gives the potential difference:</p>
<div class="lb-eq">V<sub>ab</sub> = E d &nbsp;&nbsp;&nbsp;&nbsp; E = V<sub>ab</sub> / d</div>
<p>This is only true for a uniform field and for d measured <i>along</i> the field. It also shows that the field has a second, handier unit: volts per meter, equal to N/C. The field points in the direction in which the potential <i>decreases</i> fastest.</p>
''' + fig3 + '''
<p>In general, the field is the (negative) rate of change of potential with position, E<sub>x</sub> = −dV/dx. A steep slope of V means a strong field; a flat region of V means zero field there. In Figure 3, the potential is steepest right next to each charge and gentlest far away, matching the field.</p>

<h4>6. Equipotentials and conductors</h4>
<p>An <b>equipotential surface</b> is a surface on which V has the same value everywhere. No work is done moving a charge along it, so the field can have no component along it: the field is always <b>perpendicular</b> to equipotentials. That is why the circles and the radial arrows in Figure 2 cross at right angles, and why the plates&rsquo; dashed lines in Figure 4 are perpendicular to the field arrows.</p>
<p>For conductors in electrostatic equilibrium this has two consequences. The field inside is zero, so a conductor is a solid <b>equipotential</b>: every point in it, and on its surface, has the same V. And the field just outside the surface is perpendicular to it. This is why charge crowds onto sharp points, where the field is strongest, and why two conductors joined by a wire end up at the same potential.</p>

<h4>7. Common mistakes</h4>
<ul>
<li><b>Adding potentials as vectors.</b> V is a scalar. Add numbers, with signs.</li>
<li><b>Dropping the sign of q.</b> Use the real sign in U = kq₁q₂/r and ΔU = qΔV. An electron moving toward higher V <i>gains</i> kinetic energy.</li>
<li><b>Using V = kq/r².</b> That exponent belongs to the field. Potential has r to the first power.</li>
<li><b>Confusing volts and electron volts,</b> or forgetting to convert eV to joules before using K = ½mv².</li>
<li><b>Using V = Ed when the field is not uniform,</b> or measuring d at an angle to the field.</li>
<li><b>Forgetting the zero of potential.</b> Only differences matter; make sure both potentials use the same reference.</li>
</ul>

<h4>8. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · Energy of two charges</b>A +3.0 nC charge and a −5.0 nC charge are 0.20 m apart. Find their potential energy and the work needed to pull them infinitely far apart.
<p>U = kq₁q₂/r = (8.99 × 10<sup>9</sup>)(3.0 × 10<sup>−9</sup>)(−5.0 × 10<sup>−9</sup>)/(0.20) = −6.74 × 10<sup>−7</sup> J. The negative sign says they are bound. To separate them you must supply +6.74 × 10<sup>−7</sup> J of work, which ends up as potential energy (zero at infinity).</p></div>
<div class="lb-ex"><b>Example 2 · Potential from two charges</b>A +4.0 nC charge sits at the origin and a −2.0 nC charge at x = 0.30 m. Find the potential at the point (0.15 m, 0.20 m).
<p>The point is 0.25 m from each charge (a 0.15, 0.20, 0.25 right triangle). Add the scalar contributions: V = k(q₁/r₁ + q₂/r₂) = (8.99 × 10<sup>9</sup>)(4.0 × 10<sup>−9</sup> − 2.0 × 10<sup>−9</sup>)/(0.25) = ''' + ('%.1f' % V2) + ''' V. No angles were needed.</p></div>
<div class="lb-ex"><b>Example 3 · Accelerating electrons and protons</b>An electron and a proton start from rest and are accelerated through a potential difference of 2000 V. Find their final speeds.
<p>Each gains kinetic energy K = |q|ΔV = e(2000 V) = 2000 eV = ''' + ('%.3f' % (K3 * 1e16)) + ''' × 10<sup>−16</sup> J. Electron: v = √(2K/m) = √(2(3.204 × 10<sup>−16</sup>)/(9.109 × 10<sup>−31</sup>)) = ''' + ('%.2f' % (v3e / 1e7)) + ''' × 10<sup>7</sup> m/s (about 9% of the speed of light). Proton: v = √(2(3.204 × 10<sup>−16</sup>)/(1.673 × 10<sup>−27</sup>)) = ''' + ('%.2f' % (v3p / 1e5)) + ''' × 10<sup>5</sup> m/s. Same energy, very different speeds, because the proton is 1836 times heavier.</p></div>
<div class="lb-ex"><b>Example 4 · Field and force between plates</b>Two parallel plates 1.5 cm apart have a potential difference of 300 V. Find the field and the acceleration of an electron released at the negative plate.
<p>E = V/d = 300/0.015 = 2.00 × 10<sup>4</sup> V/m. Force: F = eE = (1.602 × 10<sup>−19</sup>)(2.00 × 10<sup>4</sup>) = ''' + ('%.2f' % (F4 * 1e15)) + ''' × 10<sup>−15</sup> N. Acceleration: a = F/m = ''' + ('%.2f' % (a4 / 1e15)) + ''' × 10<sup>15</sup> m/s², about 3.6 × 10<sup>14</sup> times g, so gravity is completely negligible here. The electron moves toward the positive plate.</p></div>
<div class="lb-ex"><b>Example 5 · Closest approach</b>An alpha particle (charge +2e) with 5.0 MeV of kinetic energy is fired straight at a gold nucleus (charge +79e), which we treat as fixed. How close does it get?
<p>At closest approach the alpha particle is momentarily at rest, so all its kinetic energy has become electric potential energy: K = k(2e)(79e)/r. Solve: r = k(2e)(79e)/K = (8.99 × 10<sup>9</sup>)(158)(1.602 × 10<sup>−19</sup>)²/(5.0 × 10<sup>6</sup> × 1.602 × 10<sup>−19</sup>) = ''' + ('%.2f' % (r5 * 1e14)) + ''' × 10<sup>−14</sup> m. That is about 45 fm, comparable to the size of the gold nucleus, which is how Rutherford-type scattering experiments measured it.</p></div>

<h4>9. Check yourself</h4>
<ul>
<li>Two positive charges are released from rest near each other. What happens to their total kinetic energy and to U?</li>
<li>Why is potential easier to add up than field? What does that make possible?</li>
<li>A proton and an electron are each released from rest in the same uniform field. Which one ends up at higher potential, and why?</li>
<li>What is the field inside a conductor? What does that say about the potential of the conductor?</li>
<li>A potential difference of 12 V is applied across a gap of 3 mm. What is the field? What does the same V across 6 mm give?</li>
<li>Why can the electric field be zero at a point where the potential is not zero?</li>
</ul>

<h4>Summary</h4>
<p>The electric force is conservative, so charges have potential energy: U = kq₁q₂/r for two point charges, summed over pairs for many. Dividing by the charge gives potential, V = U/q₀ in volts, V = kq/r for a point charge and V = Σkqᵢ/rᵢ for several; it is a scalar. A charge moving through a potential difference changes its kinetic energy by ΔK = −qΔV, conveniently measured in electron volts. In a uniform field V = Ed. The field is perpendicular to equipotentials, points toward falling V, and is the negative slope of V; a conductor in equilibrium is an equipotential.</p>
'''

open('epot.html', 'w', encoding='utf-8').write(html)
import re
print('epot.html', len(re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', html, flags=re.S).split()), 'words (rough)')
print(U1, V2, v3e, v3p, E4, F4, a4, r5)
