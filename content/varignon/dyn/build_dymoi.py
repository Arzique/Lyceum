# builds dymoi.html: full chapter notes for Varignon Dynamics, App. B/1 (mass moments of inertia). Run from this folder.
import math
from figs import *

# ---------- numbers ----------
# Example 1: rod about an end
# Example 2: pendulum (topic example)
mr, lr, md, rd = 4.0, 0.8, 3.0, 0.10
I_rod = mr * lr ** 2 / 3
I_disk = 0.5 * md * rd ** 2 + md * lr ** 2
I2 = I_rod + I_disk
k2 = math.sqrt(I2 / (mr + md))
# Example 3: plate with hole
pa, pb, pm, rh, dh = 0.40, 0.30, 12.0, 0.06, 0.10
sig = pm / (pa * pb)
mh = sig * math.pi * rh ** 2
I_pl = pm * (pa ** 2 + pb ** 2) / 12
I_h = 0.5 * mh * rh ** 2 + mh * dh ** 2
I3 = I_pl - I_h
# Example 4: flywheel
m_rim, R_rim, m_hub, r_hub, m_sp, n_sp = 40.0, 0.50, 10.0, 0.10, 2.0, 4
l_sp = R_rim - r_hub; c_sp = (R_rim + r_hub) / 2
I_rim = m_rim * R_rim ** 2
I_hub = 0.5 * m_hub * r_hub ** 2
I_sp1 = m_sp * l_sp ** 2 / 12 + m_sp * c_sp ** 2
I4 = I_rim + I_hub + n_sp * I_sp1
m4 = m_rim + m_hub + n_sp * m_sp
k4 = math.sqrt(I4 / m4)
# Example 5: rod about an interior point
m5, l5, d5 = 2.0, 1.0, 0.25
Ig5 = m5 * l5 ** 2 / 12
I_end5 = m5 * l5 ** 2 / 3
I5 = Ig5 + m5 * (l5 / 2 - d5) ** 2
I5_wrong = I_end5 + m5 * d5 ** 2

# ---------- Figure 1: definition and radius of gyration ----------
b = t(20, 26, 'Moment of inertia about an axis, and the radius of gyration', 'ti')
O = (140, 140)
b += path(f'M {O[0] - 90} {O[1] + 30} C {O[0] - 100} {O[1] - 60}, {O[0] + 20} {O[1] - 95}, {O[0] + 90} {O[1] - 50} S {O[0] + 110} {O[1] + 60}, {O[0] + 20} {O[1] + 80} S {O[0] - 80} {O[1] + 70}, {O[0] - 90} {O[1] + 30} Z', 'fl')
b += circle(O[0], O[1], 6, 'body') + line(O[0] - 4, O[1] - 4, O[0] + 4, O[1] + 4, 'ax') + line(O[0] - 4, O[1] + 4, O[0] + 4, O[1] - 4, 'ax')
b += t(O[0] - 10, O[1] + 22, 'axis O (out of page)', 'sm', 'middle')
dm = (O[0] + 70, O[1] - 40)
b += col(O[0], O[1], dm[0], dm[1], SKY, 1.6) + t((O[0] + dm[0]) / 2 - 4, (O[1] + dm[1]) / 2 - 8, 'r', 'ti', 'end')
b += rect(dm[0] - 5, dm[1] - 5, 10, 10, 'body', 1) + ct(dm[0] + 10, dm[1] - 6, 'dm', AMB, 'start', 12, True)
# equivalent ring
E = (430, 140)
b += circle(E[0], E[1], 6, 'body') + line(E[0] - 4, E[1] - 4, E[0] + 4, E[1] + 4, 'ax') + line(E[0] - 4, E[1] + 4, E[0] + 4, E[1] - 4, 'ax')
b += f'<circle cx="{E[0]}" cy="{E[1]}" r="70" fill="none" stroke="{AMB}" stroke-width="5" stroke-dasharray="2 6" stroke-linecap="round"/>'
b += col(E[0], E[1], E[0] + 70 * math.cos(math.radians(30)), E[1] - 70 * math.sin(math.radians(30)), SKY, 1.6) + t(E[0] + 34, E[1] - 30, 'k', 'ti')
b += t(E[0], E[1] + 96, 'same mass m on a ring of radius k', 'sm', 'middle')
b += t(326, 146, '=', 'ti', 'middle') + t(326, 124, 'same I', 'sm', 'middle')
b += t(530, 90, 'I = ∫ r² dm', 'ti') + t(530, 112, 'r: perpendicular distance', 'sm') + t(530, 128, 'from the axis', 'sm')
b += t(530, 164, 'I = mk²,  k = √(I/m)', 'ti') + t(530, 186, 'units: kg·m²', 'sm')
fig1 = fig(1, svg(700, 250, 'A body with an axis through O and a mass element dm at distance r; beside it, a ring of the same mass at radius k with the same moment of inertia', b),
           'Each element of mass contributes r² dm, where r is its perpendicular distance from the axis, so mass far from the axis counts much more than mass near it. The radius of gyration k is the radius at which all the mass, placed on a thin ring, would give the same I.')

# ---------- Figure 2: common bodies ----------
b = t(20, 26, 'Moments of inertia of common uniform bodies', 'ti')
cells = [(80, 'slender rod'), (215, 'thin ring'), (350, 'solid disk'), (485, 'solid sphere'), (620, 'rectangular plate')]
cy = 120
# rod
x = cells[0][0]
b += line(x - 50, cy, x + 50, cy, 'c2') + f'<line x1="{x - 50}" y1="{cy}" x2="{x + 50}" y2="{cy}" stroke="{AMB}" stroke-width="6" stroke-linecap="round"/>'
b += col(x, cy - 30, x, cy + 30, '#94a3b8', 1, '4 3') + col(x - 50, cy - 30, x - 50, cy + 30, '#94a3b8', 1, '4 3')
b += t(x, 182, 'Ī = ml²/12', 'ti', 'middle') + t(x, 202, 'end: ml²/3', 'sm', 'middle')
# ring
x = cells[1][0]
b += f'<circle cx="{x}" cy="{cy}" r="42" fill="none" stroke="{AMB}" stroke-width="5"/>' + circle(x, cy, 4, 'body')
b += t(x, 182, 'Ī = mr²', 'ti', 'middle') + t(x, 202, 'axis ⟂ to the ring', 'sm', 'middle')
# disk
x = cells[2][0]
b += f'<circle cx="{x}" cy="{cy}" r="42" fill="{AMB}" fill-opacity="0.35" stroke="{AMB}" stroke-width="2"/>' + circle(x, cy, 4, 'body')
b += t(x, 182, 'Ī = ½mr²', 'ti', 'middle') + t(x, 202, 'also a solid cylinder', 'sm', 'middle')
# sphere
x = cells[3][0]
b += f'<circle cx="{x}" cy="{cy}" r="42" fill="{VIO}" fill-opacity="0.35" stroke="{VIO}" stroke-width="2"/>' + f'<ellipse cx="{x}" cy="{cy}" rx="42" ry="12" fill="none" stroke="{VIO}" stroke-width="1"/>'
b += col(x, cy - 58, x, cy + 58, '#94a3b8', 1, '4 3')
b += t(x, 182, 'Ī = ⅖mr²', 'ti', 'middle') + t(x, 202, 'thin shell: ⅔mr²', 'sm', 'middle')
# plate
x = cells[4][0]
b += f'<rect x="{x - 45}" y="{cy - 32}" width="90" height="64" fill="{TEAL}" fill-opacity="0.35" stroke="{TEAL}" stroke-width="2"/>' + circle(x, cy, 4, 'body')
b += t(x, cy + 48, 'a', 'sm', 'middle') + t(x + 52, cy + 4, 'b', 'sm')
b += t(x, 182, 'Ī = m(a² + b²)/12', 'ti', 'middle') + t(x, 202, 'axis ⟂ to the plate', 'sm', 'middle')
b += t(350, 236, 'All about the axis through the mass center G, except where noted; dot = axis out of the page.', 'sm', 'middle')
fig2 = fig(2, svg(700, 250, 'Five uniform bodies with their mass moments of inertia about axes through the mass center: slender rod, thin ring, solid disk, solid sphere, rectangular plate', b),
           'The handful of results worth memorising. Compare the ring and the disk of equal mass and radius: the ring has all its mass at the rim and twice the moment of inertia. For the rod, the axis is perpendicular to it, through the middle or through an end.')

# ---------- Figure 3: parallel-axis theorem ----------
b = t(20, 26, 'Parallel-axis theorem: from the mass-center axis to any parallel axis', 'ti')
G = (220, 140); A3 = (380, 90)
b += f'<ellipse cx="{G[0]}" cy="{G[1]}" rx="120" ry="70" fill="{TEAL}" fill-opacity="0.18" stroke="{TEAL}" stroke-width="1.6"/>'
b += circle(G[0], G[1], 6, 'dt2') + t(G[0] - 10, G[1] + 22, 'G', 'ti', 'end')
b += circle(A3[0], A3[1], 6, 'body') + t(A3[0] + 10, A3[1] - 8, 'O', 'ti')
b += col(G[0], G[1], A3[0], A3[1], PINK, 2) + ct((G[0] + A3[0]) / 2 + 4, (G[1] + A3[1]) / 2 + 20, 'd', PINK, 'start', 14, True)
b += t(G[0], G[1] + 96, 'Ī: about the axis through G', 'sm', 'middle')
b += t(470, 80, 'I_O = Ī + md²', 'ti')
b += t(470, 112, 'Ī is always the smallest I', 'sm') + t(470, 128, 'for that axis direction.', 'sm')
b += t(470, 160, 'Moving between two axes that', 'sm') + t(470, 176, 'are not through G: go via G.', 'sm')
b += t(470, 208, 'I_A = I_B − md_B² + md_A²', 'ti')
fig3 = fig(3, svg(700, 250, 'A body with its mass center G and a parallel axis O at distance d; the moment of inertia about O equals the moment about G plus m d squared', b),
           'The theorem only connects an axis through the mass center with a parallel axis. Ī is the minimum, and every parallel axis adds md². To go from one off-center axis to another, subtract md² back to G first, then add md² for the new axis.')

# ---------- Figure 4: flywheel ----------
b = t(20, 26, 'A composite flywheel: rim + hub + four spokes', 'ti')
F = (180, 140); Sc = 190
b += f'<circle cx="{F[0]}" cy="{F[1]}" r="{R_rim * Sc}" fill="none" stroke="{AMB}" stroke-width="8"/>'
b += f'<circle cx="{F[0]}" cy="{F[1]}" r="{r_hub * Sc}" fill="{VIO}" fill-opacity="0.5" stroke="{VIO}" stroke-width="2"/>'
for i in range(4):
    a = math.radians(45 + 90 * i)
    b += f'<line x1="{F[0] + r_hub * Sc * math.cos(a):.1f}" y1="{F[1] - r_hub * Sc * math.sin(a):.1f}" x2="{F[0] + R_rim * Sc * math.cos(a):.1f}" y2="{F[1] - R_rim * Sc * math.sin(a):.1f}" stroke="{TEAL}" stroke-width="4"/>'
b += circle(F[0], F[1], 4, 'body')
b += ct(F[0] + 100, F[1] - 92, 'rim', AMB, 'start', 12, True) + ct(F[0] + 22, F[1] + 6, 'hub', VIO, 'start', 11, True)
b += ct(F[0] + 46, F[1] - 42, 'spoke', TEAL, 'start', 11, True)
b += t(360, 64, f'rim (ring): {m_rim:.0f}(0.50²) = {I_rim:.3f}', 'sm')
b += t(360, 86, f'hub (disk): ½({m_hub:.0f})(0.10²) = {I_hub:.3f}', 'sm')
b += t(360, 108, f'one spoke: {m_sp:.0f}(0.40²)/12 + {m_sp:.0f}(0.30²) = {I_sp1:.4f}', 'sm')
b += t(360, 130, f'four spokes: {n_sp * I_sp1:.4f}', 'sm')
b += t(360, 164, f'I = {I4:.2f} kg·m²', 'ti')
b += t(360, 188, f'm = {m4:.0f} kg,  k = √(I/m) = {k4:.3f} m', 'ti')
b += t(360, 220, f'The rim is {m_rim / m4 * 100:.0f}% of the mass but {I_rim / I4 * 100:.0f}% of I.', 'sm')
fig4 = fig(4, svg(700, 250, 'A flywheel made of a heavy rim, a small hub and four spokes, with the moment of inertia of each part added', b),
           'Split the body into simple parts, find each part’s I about the common axis (with md² for any part whose own G is off the axis), and add. A hole would be subtracted. Mass at the rim dominates, which is why flywheels are built this way.')

html = f'''<h4>What this module is for</h4>
<p>Newton’s second law for translation, ΣF = ma, has mass as the measure of how hard a body is to accelerate. For rotation the same role is played by the <b>mass moment of inertia</b> I: in Chapter 6, ΣM = Iα for a body rotating about a fixed axis, and the kinetic energy of rotation is ½Iω². Every rigid-body kinetics problem needs I, so this short appendix-style module comes just before Chapter 6.</p>
<p>By the end you should be able to explain what I measures, find it by integration for simple shapes, use the table of common bodies, convert between I and the radius of gyration, move I between parallel axes correctly, and build up I for composite bodies, including holes.</p>

<h4>1. Definition</h4>
<p>Divide the body into mass elements dm. If r is the perpendicular distance of an element from a chosen axis, then</p>
<div class="lb-eq">I = ∫ r² dm &nbsp;&nbsp;&nbsp; (kg·m², or lb·ft·s² = slug·ft²)</div>
<p>Because r is squared, mass far from the axis counts far more than mass near it (Figure 1). I is always positive, it depends on the axis chosen as well as on the body, and for a given axis direction it is smallest when the axis passes through the mass center G.</p>
<p>The <b>radius of gyration</b> k packages I as a length: I = mk², so k = √(I/m). It is the radius of the thin ring that would have the same mass and the same I. Tables and catalogues often give k instead of I.</p>
''' + fig1 + f'''

<h4>2. Integration and the standard results</h4>
<p>For simple shapes the integral is short. For a slender uniform rod of mass m and length l, about a perpendicular axis through one end, the mass per length is m/l and dm = (m/l)dx:</p>
<div class="lb-eq">I = ∫₀ˡ x² (m/l) dx = ml²/3</div>
<p>For a thin ring every element is at r, so I = mr². For a solid disk, build it from rings of radius ρ and mass dm = (m/πr²)(2πρ dρ): I = ∫ρ² dm = ½mr². Other standard bodies (Figure 2) are found the same way and are listed in every dynamics text; it pays to remember the rod, ring, disk and sphere.</p>
''' + fig2 + f'''
<p>The formulas assume uniform density. A long solid cylinder about its axis has the same ½mr² as a thin disk, because the length only adds more disks along the axis. The plate result m(a² + b²)/12 is the sum of the rod results in the two directions, an example of the perpendicular-axis theorem for thin flat bodies.</p>

<h4>3. The parallel-axis theorem</h4>
<p>If Ī is the moment of inertia about an axis through G and d is the distance to a parallel axis O (Figure 3), then</p>
<div class="lb-eq">I_O = Ī + md² &nbsp;&nbsp;&nbsp;&nbsp; k_O² = k̄² + d²</div>
<p>For the rod, Ī = ml²/12 and d = l/2 give ml²/12 + ml²/4 = ml²/3, the end result found above. The theorem always connects an axis through G with a parallel one. Two common errors are adding md² to a result that is already about the required axis, and applying it between two axes neither of which passes through G.</p>
''' + fig3 + f'''

<h4>4. Composite bodies</h4>
<p>Moments of inertia about the same axis add. To find I for a body made of simple parts:</p>
<ol>
<li>Split it into parts whose Ī you know (rods, disks, rings, plates).</li>
<li>For each part, find I about the required axis: Ī + md² with d from that part’s own G.</li>
<li>Add them. Treat a hole or cut-out as a part with negative mass.</li>
</ol>
<p>A flywheel (Figure 4) shows why the distribution matters: most of its I comes from the rim even though the rim is not most of its mass.</p>
''' + fig4 + f'''
<p>Do not confuse these with the <b>area</b> moments of inertia of Statics and Mechanics of Materials (∫y² dA, units m⁴). The algebra is similar, but the mass moment of inertia has units of kg·m² and governs rotational dynamics, not bending.</p>

<h4>5. Common mistakes</h4>
<ul>
<li>Measuring r as the distance from a point instead of the perpendicular distance from the axis.</li>
<li>Adding md² when a part’s own G is already on the axis, or forgetting it when it is not.</li>
<li>Using the parallel-axis theorem between two axes, neither through G. Go back to G first.</li>
<li>Using ml²/3 for a rod pivoted somewhere other than its end.</li>
<li>Forgetting to subtract a hole, or subtracting it with the plate’s density but the wrong area.</li>
<li>Confusing I = mk² (k is a radius of gyration) with I = mr² for a body that is not a ring.</li>
</ul>

<h4>6. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · Rod about an end, two ways</b>Show that a slender rod of mass m and length l has I = ml²/3 about an end.
<p>Integration: dm = (m/l)dx, I = (m/l)∫₀ˡ x² dx = (m/l)(l³/3) = <b>ml²/3</b>. Parallel axis: Ī = ml²/12 and d = l/2, so I = ml²/12 + m(l²/4) = (1/12 + 3/12)ml² = <b>ml²/3</b>. The radius of gyration about the end is k = l/√3 = 0.577l.</p></div>
<div class="lb-ex"><b>Example 2 · Pendulum: rod plus disk</b>A {mr:.0f} kg slender rod {lr} m long is pinned at one end O. A {md:.0f} kg disk of radius {rd} m is centred on its free end, in the plane of swing. Find I_O and the radius of gyration about O.
<p>Rod: ml²/3 = {mr:.0f}({lr}²)/3 = {I_rod:.3f} kg·m². Disk: ½({md:.0f})({rd}²) + {md:.0f}({lr}²) = {0.5 * md * rd ** 2:.3f} + {md * lr ** 2:.2f} = {I_disk:.3f} kg·m². I_O = <b>{I2:.2f} kg·m²</b>. k_O = √({I2:.3f}/{mr + md:.0f}) = <b>{k2:.3f} m</b>. Note that the disk’s own ½mr² is less than 1% of its contribution: almost all of it comes from md².</p></div>
<div class="lb-ex"><b>Example 3 · Plate with a hole</b>A uniform plate {pa} m × {pb} m would have a mass of {pm:.0f} kg if solid. A hole of radius {rh} m is cut with its center {dh} m from the plate’s center, along the long side. Find I about the axis perpendicular to the plate through the plate’s center O.
<p>Mass per area: {pm:.0f}/({pa} × {pb}) = {sig:.0f} kg/m². Hole mass: {sig:.0f}π({rh}²) = {mh:.3f} kg. Solid plate: {pm:.0f}({pa}² + {pb}²)/12 = {I_pl:.4f} kg·m². Hole about O: ½({mh:.3f})({rh}²) + {mh:.3f}({dh}²) = {I_h:.4f} kg·m². I_O = {I_pl:.4f} − {I_h:.4f} = <b>{I3:.4f} kg·m²</b>.</p></div>
<div class="lb-ex"><b>Example 4 · Flywheel</b>A flywheel has a {m_rim:.0f} kg rim (treat as a thin ring of radius {R_rim} m), a {m_hub:.0f} kg hub (solid disk of radius {r_hub} m) and four {m_sp:.0f} kg spokes (slender rods from the hub to the rim). Find I about the axle and the radius of gyration (Figure 4).
<p>Rim: {m_rim:.0f}({R_rim}²) = {I_rim:.2f}. Hub: ½({m_hub:.0f})({r_hub}²) = {I_hub:.3f}. Each spoke: length {l_sp:.2f} m, center {c_sp:.2f} m from the axle: {m_sp:.0f}({l_sp:.2f}²)/12 + {m_sp:.0f}({c_sp:.2f}²) = {I_sp1:.4f}; four give {n_sp * I_sp1:.4f}. I = <b>{I4:.2f} kg·m²</b>; m = {m4:.0f} kg, k = <b>{k4:.3f} m</b>.</p></div>
<div class="lb-ex"><b>Example 5 · Rod about an interior point</b>A {m5:.0f} kg rod {l5:.1f} m long turns about an axis {d5} m from one end. Find I.
<p>The axis is {l5 / 2 - d5:.2f} m from the center, so I = ml²/12 + m({l5 / 2 - d5:.2f})² = {Ig5:.4f} + {m5 * (l5 / 2 - d5) ** 2:.4f} = <b>{I5:.4f} kg·m²</b>. The tempting shortcut ml²/3 + m({d5})² = {I5_wrong:.4f} kg·m² is wrong, because the end axis does not pass through G.</p></div>

<h4>7. Check yourself</h4>
<ul>
<li>A ring and a disk have the same mass and radius. Which is harder to spin up, and by what factor?</li>
<li>Why is Ī the smallest moment of inertia among all parallel axes?</li>
<li>A rod’s radius of gyration about its center is 0.289l. What is it about one end?</li>
<li>In Example 2, how much would I_O change if the disk were replaced by a point mass of the same 3 kg?</li>
<li>Why do figure skaters spin faster when they pull their arms in? Which quantity changes?</li>
</ul>

<h4>Summary</h4>
<p>The mass moment of inertia I = ∫r² dm, with r the perpendicular distance from the axis, measures resistance to angular acceleration; I = mk² defines the radius of gyration. Standard results about G: rod ml²/12 (end ml²/3), ring mr², disk ½mr², sphere ⅖mr², plate m(a² + b²)/12. The parallel-axis theorem I = Ī + md² links the G axis to any parallel axis. For composite bodies, add each part’s I about the common axis and subtract holes.</p>
'''
finish('dymoi', html)
