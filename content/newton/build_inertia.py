# builds inertia.html: long chapter notes for Newton, moment of inertia and rolling. Run from this folder.
from nb import *
D = math.radians

# Figure 1: standard shapes
b = t(20, 26, 'I = βMR² (or ML²): the farther the mass, the larger β', 'ti')
def ell(cx, cy, rx, ry, cls='body', extra=''): return '<ellipse class="%s" cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f"%s/>' % (cls, cx, cy, rx, ry, extra)
items = [('hoop', 'MR²', '1'), ('disk, cylinder', '½MR²', '0.50'), ('hollow sphere', '⅔MR²', '0.67'), ('solid sphere', '⅖MR²', '0.40')]
for i, (n, f, v) in enumerate(items):
    x = 80 + i * 110; y = 96
    b += col(x, 44, x, 150, AMB, 1.2, '6 4')
    if i == 0: b += '<ellipse cx="%d" cy="%d" rx="36" ry="13" style="fill:none;stroke:%s;stroke-width:5"/>' % (x, y, TEAL)
    if i == 1: b += rect(x - 36, y - 8, 72, 16, 'body', 0) + ell(x, y + 8, 36, 12) + ell(x, y - 8, 36, 12, 'fl') + ell(x, y - 8, 36, 12, 'ax')
    if i == 2: b += '<circle cx="%d" cy="%d" r="34" style="fill:none;stroke:%s;stroke-width:4"/>' % (x, y, TEAL) + '<ellipse cx="%d" cy="%d" rx="34" ry="10" style="fill:none;stroke:%s;stroke-width:1;stroke-dasharray:4 3"/>' % (x, y, GREY)
    if i == 3: b += circle(x, y, 34, 'body') + '<circle cx="%d" cy="%d" r="34" class="fl"/>' % (x, y)
    b += t(x, 172, n, 'sm', 'middle') + t(x, 192, f, 'ti', 'middle')
for i, (n, f) in enumerate((('rod, middle', 'ML²/12'), ('rod, end', 'ML²/3'))):
    x = 520 + i * 100
    b += rect(x - 40, 90, 80, 10, 'body', 3) + col(x - 40 * i, 44, x - 40 * i, 150, AMB, 1.2, '6 4') + t(x, 172, n, 'sm', 'middle') + t(x, 192, f, 'ti', 'middle')
fig1 = fig(1, svg(700, 206, 'Six bodies with their axes: hoop, disk, hollow sphere, solid sphere, rod about its middle and rod about its end, each with its moment of inertia', b),
           'Dashed lines are the axes. The hoop has all its mass at R, so β = 1. The solid sphere keeps much of its mass near the axis, so its β is the smallest.')

# Figure 2: parallel axis
b = t(20, 26, 'Parallel-axis theorem: I_P = I_cm + Md²', 'ti')
x0, x1, y, S = 60, 420, 120, 300
b += rect(x0, y - 8, 360, 16, 'body', 3)
cm, P = x0 + 180, x0 + 90
b += col(cm, 64, cm, 170, TEAL, 1.6, '6 4') + ct(cm, 58, 'center of mass', TEAL, 'middle') + col(P, 64, P, 170, AMB, 1.6, '6 4') + ct(P, 58, 'axis P', AMB, 'middle')
b += dim(P, 160, cm, 160, 'd = 0.30 m', PINK, 0, 'middle', 0, -6) + dim(x0, 196, P, 196, 'a = 0.30 m', GREY, 0, 'middle', 0, -6) + dim(x0, 222, x1, 222, 'L = 1.2 m, M = 2.0 kg', GREY, 0, 'middle', 0, -6)
b += notes(470, 90, ['*I_cm = ML²/12 = 0.240', '*Md² = 0.180', '*I_P = 0.420 kg·m²', 'd is measured from the', 'center of mass, not', 'from the end'])
fig2 = fig(2, svg(700, 236, 'A rod with one axis through its center and a parallel axis 0.30 m away, with the distances d, a and L marked', b),
           'I is smallest about the center of mass and grows by Md² for a parallel axis a distance d away.')

# Figure 3: ramp race
b = t(20, 26, 'The great ramp race: energy splits differently', 'ti')
rows = [('sliding, no friction', 0), ('solid sphere', .4), ('disk', .5), ('hollow sphere', 2 / 3), ('hoop', 1)]
for i, (n, be) in enumerate(rows):
    y = 48 + i * 32; W = 300; w = W / (1 + be)
    b += t(150, y + 15, n, 'sm', 'end') + '<rect x="160" y="%d" width="%.1f" height="20" style="fill:%s;fill-opacity:.8"/>' % (y, w, SKY) + '<rect x="%.1f" y="%d" width="%.1f" height="20" style="fill:%s;fill-opacity:.8"/>' % (160 + w, y, W - w, AMB)
    b += t(474, y + 15, 'v = %.3f √(2gh)' % (1 / math.sqrt(1 + be)), 'ti')
b += ct(165, 226, '■ ½Mv² (moving along)', SKY) + ct(330, 226, '■ ½Iω² (spinning)', AMB)
figA = fig(4, svg(700, 240, 'Bars that divide the same energy Mgh into translation and rotation for a slider, a solid sphere, a disk, a hollow sphere and a hoop, with the final speeds', b),
           'Every body starts with the same Mgh. The larger β is, the more energy goes into spin and the less is left for speed. M and R cancel, so a marble and a bowling ball tie.')

# Figure 4: velocities in rolling
b = t(20, 26, 'Rolling = moving along + spinning', 'ti')
for i, (n, tr, ro) in enumerate((('translation', 1, 0), ('rotation', 0, 1), ('rolling', 1, 1))):
    cx, cy, R = 100 + i * 190, 120, 50
    b += circle(cx, cy, R, 'body') + circle(cx, cy, 3, 'dt') + ground(cx - 66, cx + 66, cy + R, 10) + t(cx, 208, n, 'ti', 'middle')
    for dy, v in ((-R, tr + ro), (0, tr), (R, tr - ro)):
        if abs(v) > .1: b += carrow(cx, cy + dy, cx + 38 * v, cy + dy, [SKY, AMB, PINK][i], 2.4)
    if i < 2: b += t(cx + 96, cy + 6, '+' if i == 0 else '=', 'ti', 'middle')
b += notes(580, 84, ['*top: 2v', '*center: v', '*contact: 0'], 36)
figB = fig(3, svg(700, 222, 'Three wheels: all points moving at v; rim points turning; and the sum, with speed 2v at the top, v at the center and zero at the ground', b),
           'The contact point is at rest for an instant, which is why the friction in pure rolling is static and does no work.')

v2 = math.sqrt(2 * 9.8 * 1.5 / 1.4)
html = f'''<h4>What this chapter is for</h4>
<p>In τ = Iα, L = Iω and K = ½Iω², the <b>moment of inertia</b> I plays the part of mass. Unlike mass, it is not a fixed property of a body: it depends on the axis and on how the mass is spread around it. Here you learn to find I for particles, for standard shapes, for shifted axes and for bodies built from pieces, and then to use it for rolling, where a body moves and turns at once.</p>

<h4>1. Definition</h4>
{eq('I = Σmᵢrᵢ²', 'I = ∫r² dm')}
<p>r is the <b>perpendicular distance to the axis</b>, not to a point. The unit is kg·m². Because r is squared, a little mass far out counts more than a lot of mass near the axis: doubling r multiplies its share by four.</p>
{fig1}
<p>For a solid body, slice it into pieces that all lie at the same distance from the axis. A rod about its middle has dm = (M/L)dx, so I = (M/L)∫x²dx from −L/2 to L/2 = ML²/12. A disk is cut into thin rings of radius r, with dm = (2M/R²)r dr, so I = (2M/R²)∫r³dr = ½MR².</p>
<p>The length of a cylinder along its axis does not matter, so a coin and a long solid roller both have ½MR².</p>

<h4>2. The parallel-axis theorem</h4>
{eq('I_P = I_cm + Md²')}
{fig2}
<p>d is the distance between the two parallel axes, one of which <b>must</b> pass through the center of mass. To go from one off-center axis to another, go through the center: I_cm = I₁ − Md₁², then I₂ = I_cm + Md₂².</p>
<p>For a <b>flat</b> body in the xy-plane there is also the perpendicular-axis theorem, I_z = I_x + I_y. A thin disk about a diameter therefore has half of ½MR², or ¼MR².</p>

<h4>3. Bodies made of pieces</h4>
<p>Moments of inertia about the <b>same axis</b> add. Shift each piece to the common axis with its own d, then add. A hole counts as negative mass.</p>

<h4>4. Rolling and energy</h4>
{figB}
<p>A body that rolls without slipping has v = ωR and both kinds of kinetic energy:</p>
{eq('K = ½Mv² + ½I_cm ω² = ½Mv²(1 + β)', 'β = I_cm/(MR²)')}
<p>Going down a height h from rest, Mgh = ½Mv²(1 + β), so</p>
{eq('v = √(2gh/(1 + β))', 'a = g sin θ/(1 + β)')}
{figA}

<h4>5. Worked examples</h4>
''' + ex(1, 'Point masses', 'Masses of 2.0 kg sit at the four corners of a square of side 0.60 m (light rods). Find I about an axis through the center, perpendicular to the square, and about one side.', 'Center: each is 0.60/√2 = 0.424 m away; r² = 0.18. I = 4(2.0)(0.18) = <b>1.44 kg·m²</b>.', 'One side: two masses lie on the axis (r = 0) and two are 0.60 m away. I = 2(2.0)(0.36) = <b>1.44 kg·m²</b>, equal here by coincidence.') \
 + ex(2, 'Rod about any point', 'A 2.0 kg, 1.2 m rod turns about an axis 0.30 m from one end.', 'd = 0.60 − 0.30 = 0.30 m. I = 2.0(1.2)²/12 + 2.0(0.30)² = 0.240 + 0.180 = <b>0.420 kg·m²</b>.') \
 + ex(3, 'Check the end formula', 'Use the theorem to get I of a rod about its end.', 'd = L/2: I = ML²/12 + M(L/2)² = ML²/12 + 3ML²/12 = <b>ML²/3</b> ✓.') \
 + ex(4, 'A pendulum with a bob', 'A 1.0 kg, 0.80 m rod has a 2.0 kg solid disk of radius 0.10 m fixed with its center at the end of the rod. Find I about the top of the rod (axis perpendicular to the disk).', f'Rod: 1.0(0.80)²/3 = {.64 / 3:.3f}. Disk: ½(2.0)(0.10)² + 2.0(0.80)² = 0.010 + 1.280 = 1.290. Total <b>{.64 / 3 + 1.29:.3f} kg·m²</b>. Treating the disk as a point would be less than 1% off.') \
 + ex(5, 'Disk with a hole', 'A disk has R = 0.20 m and would have mass 4.0 kg if whole. A hole of radius 0.10 m is cut at the center.', 'The hole removes (0.10/0.20)² = ¼ of the mass, 1.0 kg. I = ½(4.0)(0.20)² − ½(1.0)(0.10)² = 0.080 − 0.005 = <b>0.075 kg·m²</b>. The mass fell by 25% but I only by 6%, since the lost mass was near the axis.') \
 + ex(6, 'Rolling down', 'A solid sphere rolls from rest down a ramp of height 1.5 m. Find its speed and the fraction of energy in rotation.', f'v = √(2(9.8)(1.5)/1.4) = <b>{v2:.2f} m/s</b>. Fraction = β/(1 + β) = 0.4/1.4 = <b>28.6%</b>. A frictionless slider would reach {math.sqrt(29.4):.2f} m/s.') \
 + ex(7, 'Rolling up', 'A hoop rolls at 3.0 m/s onto a rising slope without slipping. How high does it go?', f'½Mv²(1 + 1) = Mgh, h = v²/g = 9.0/9.8 = <b>{9 / 9.8:.2f} m</b>, twice as high as a sliding block at the same speed.') \
 + ex(8, 'Block unwinding a disk', 'A 2.0 kg block falls 1.2 m from rest while unwinding a rope from a fixed 4.0 kg solid disk. Find its speed.', f'mgh = ½mv² + ½(½MR²)(v/R)² = ½(m + ½M)v². v = √(2(2.0)(9.8)(1.2)/4.0) = <b>{math.sqrt(47.04 / 4):.2f} m/s</b>.') + f'''
<h4>6. Common mistakes</h4>
{ul('Measuring d from the end of a rod instead of from the center of mass.', 'Shifting from one off-center axis straight to another.', 'Adding moments of inertia taken about different axes.', 'Using the diameter for R.', 'Leaving out ½Iω² for something that rolls, or including it for something that slides.', 'Using v = ωR while the body is slipping.')}
<h4>7. Check yourself</h4>
{ul('Can a body have two different moments of inertia at once? (Yes, one for each axis.)', 'A full soup can and an empty one roll down a ramp. The liquid soup hardly spins. Which wins? (The full one: little energy goes into rotation.)', 'What is I of a hoop about a point on its rim, axis perpendicular? (MR² + MR² = 2MR².)', 'Why do racing cyclists care most about light rims? (Rim mass counts twice, ½mv² + ½mv².)')}
<h4>Summary</h4>
<p>I = Σmr² about a stated axis. Know rod ML²/12 and ML²/3, hoop MR², disk ½MR², solid sphere ⅖MR², shell ⅔MR². Shift with I_P = I_cm + Md² and add pieces about one axis. Rolling without slipping: v = ωR and K = ½Mv²(1 + β), so v = √(2gh/(1 + β)), whatever M and R are.</p>
'''
finish('inertia', html)
