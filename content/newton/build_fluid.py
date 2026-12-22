# builds fluid.html: long chapter notes for Newton, fluid statics and flow. Run from this folder.
from nb import *
WAT = '#38bdf8'
def water(x, y, w, h, op=.22): return '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" style="fill:%s;fill-opacity:%.2f"/>' % (x, y, w, h, WAT, op)

b = t(20, 26, 'Pressure depends on depth, not on shape', 'ti')
y0, yb = 70, 200
shapes = [[(50, y0 - 14), (50, yb), (110, yb), (110, y0 - 14)], [(150, y0 - 14), (190, yb), (240, yb), (280, y0 - 14)], [(335, y0 - 14), (335, 130), (310, yb), (400, yb), (375, 130), (375, y0 - 14)]]
fills = [[(50, y0), (50, yb), (110, yb), (110, y0)], [(154.3, y0), (190, yb), (240, yb), (275.7, y0)], [(335, y0), (335, 130), (310, yb), (400, yb), (375, 130), (375, y0)]]
for s, f in zip(shapes, fills): b += fillp(f, WAT) + cpoly(s, '#cbd5e1', 2)
b += dpoly([(40, 160), (410, 160)]) + ''.join(circle(x, 160, 4, 'dt2') for x in (80, 215, 355)) + dim(424, y0, 424, 160, 'h', GREY, 0, 'start', 6, 4) + ct(70, y0 - 6 - 14, 'P₀ (air)', GREY, 'start', 11)
b += notes(480, 86, ['*P = P₀ + ρgh', 'same at all three dots', '*gauge pressure = ρgh', 'water: about 1 atm', 'for every 10.3 m', 'pushes at right angles', 'on every surface'])
fig1 = fig(1, svg(700, 216, 'Three containers of different shapes filled to the same level, with equal pressure at the same depth', b), 'The pressure at depth h is the same in a narrow tube and in a lake. Dams are thicker at the bottom for this reason.')

b = t(20, 26, 'Buoyancy: the push from below is larger', 'ti')
b += water(40, 60, 190, 170) + cpoly([(40, 48), (40, 230), (230, 230), (230, 48)], '#cbd5e1', 2) + block(100, 110, 70, 70, '')
for x in (112, 135, 158): b += carrow(x, 86, x, 108, PINK, 2) + carrow(x, 224, x, 182, SKY, 2.4)
b += ct(180, 100, 'ρg h₁', PINK, 'start', 11) + ct(178, 206, 'ρg h₂', SKY, 'start', 11) + t(135, 150, 'V', 'ti', 'middle')
b += water(290, 100, 170, 130) + cpoly([(290, 60), (290, 230), (460, 230), (460, 60)], '#cbd5e1', 2) + block(335, 82, 80, 70, '') + '<rect x="335" y="100" width="80" height="52" style="fill:%s;fill-opacity:.3"/>' % TEAL + t(375, 130, 'V_sub', 'ti', 'middle')
b += carrow(375, 152, 375, 206, PINK) + ct(383, 204, 'W', PINK, 'start', 13, True) + carrow(375, 82, 375, 46, SKY) + ct(383, 56, 'F_B', SKY, 'start', 13, True)
b += notes(500, 84, ['*F_B = ρ_f V_sub g', 'the weight of the', 'displaced fluid', '*floating: F_B = W', '*V_sub / V = ρ_obj/ρ_f', 'ice in sea water: 0.89'])
fig2 = fig(2, svg(700, 244, 'A submerged block with larger pressure arrows underneath than on top, and a floating block with part of its volume under water', b), 'Left: the difference in pressure over the height of the block gives a net push ρgV. Right: a floating body sinks just until it displaces its own weight.')

b = t(20, 26, 'Narrow means fast, and fast means low pressure', 'ti')
top = [(40, 110), (170, 110), (230, 134), (330, 134), (390, 110), (500, 110)]; bot = [(x, 330 - y) for x, y in top]; bot = [(x, 190 if y > 200 else y) for x, y in bot]
bot = [(40, 210), (170, 210), (230, 186), (330, 186), (390, 210), (500, 210)]
b += fillp(top + bot[::-1], WAT) + cpoly(top, '#cbd5e1', 2) + cpoly(bot, '#cbd5e1', 2)
for x, yt, hh in ((105, 110, 62), (280, 134, 22), (445, 110, 56)):
    b += water(x - 6, yt - hh, 12, hh, .5) + cpoly([(x - 6, 44), (x - 6, yt)], '#cbd5e1', 1.4) + cpoly([(x + 6, 44), (x + 6, yt)], '#cbd5e1', 1.4)
b += carrow(60, 160, 96, 160, SKY, 2.6) + ct(100, 164, 'v₁', SKY, 'start', 13, True) + carrow(240, 160, 308, 160, SKY, 2.6) + ct(312, 164, 'v₂', SKY, 'start', 13, True) + t(60, 200, 'A₁', 'ti') + t(275, 181, 'A₂', 'ti')
b += notes(530, 90, ['*A₁v₁ = A₂v₂', 'same volume each second', '*P + ½ρv² + ρgy', '*  = constant', 'energy per volume', 'steady, no friction'])
fig3 = fig(3, svg(700, 226, 'A pipe that narrows in the middle, with longer velocity arrows there and a lower column of water in the tube above it', b), 'The columns show the pressure. In the narrow part the fluid moves faster and the column is lower.')

b = t(20, 26, 'Water leaving a tank', 'ti')
b += water(50, 70, 140, 150) + cpoly([(50, 54), (50, 220), (190, 220), (190, 176)], '#cbd5e1', 2) + cpoly([(190, 166), (190, 54)], '#cbd5e1', 2)
P = [(190 + 130 * i / 20 * 1.35, 171 + 79 * (i / 20) ** 2) for i in range(21)]
b += cpoly(P, WAT, 5) + ground(30, 420, 252) + dim(210, 70, 210, 166, 'h', AMB, 0, 'start', 6, 4) + dpoly([(190, 70), (218, 70)]) + dim(34, 171, 34, 250, 'y', GREY, 0, 'end', -6, 4) + ct(206, 164 + 22, '', SKY)
b += dim(192, 240, 364, 240, 'x = 2√(hy)', GREY, 0, 'middle', -20, -6)
b += notes(460, 100, ['*v = √(2gh)', 'same speed as a stone', 'dropped from height h', '*Q = Av', 'then projectile motion'])
fig4 = fig(4, svg(700, 268, 'A tank with a small hole a depth h below the surface; the jet leaves horizontally and follows a parabola to the ground', b), 'Torricelli’s result: Bernoulli between the surface (at rest, open to air) and the hole (also open to air).')

v2 = 2 * 9; dP = .5 * 1000 * (v2 ** 2 - 4) if False else None
html = f'''<h4>What this chapter is for</h4>
<p>A <b>fluid</b>, a liquid or a gas, flows because it cannot hold a sideways force at rest. So we stop following separate particles and use <b>density</b> and <b>pressure</b> instead. Two ideas carry the whole chapter. In a fluid at rest, pressure grows with depth. In a moving one, mass and energy are conserved.</p>

<h4>1. Density and pressure</h4>
{eq('ρ = m/V', 'P = F/A', '1 Pa = 1 N/m²')}
<p>Water has ρ = 1000 kg/m³ and air about 1.2 kg/m³. Normal air pressure is 1 atm = 1.013 × 10⁵ Pa, about the weight of a 1 kg mass on each square centimeter. Pressure is <b>not a vector</b>: at a point it pushes equally in all directions, and on a surface it pushes at right angles.</p>

<h4>2. Pressure and depth</h4>
<p>Take a column of fluid of area A and height h. It does not move, so the push from below must hold up its weight and the push from above: PA = P₀A + ρ(Ah)g.</p>
{eq('P = P₀ + ρgh')}
{fig1}
<p>P is the <b>absolute</b> pressure. The <b>gauge</b> pressure, P − P_atm, is what a tire gauge reads. If the outside air pushes on both sides of a wall or hatch, only the gauge pressure matters for the net force.</p>
<p><b>Pascal’s principle:</b> a pressure added to an enclosed fluid reaches every part of it. In a hydraulic lift F₁/A₁ = F₂/A₂, so a small force on a small piston holds up a car on a large one. There is no free energy: the small piston moves farther, with the same F·d.</p>

<h4>3. Buoyancy</h4>
{fig2}
<p><b>Archimedes’ principle:</b> the buoyant force equals the weight of the fluid displaced. It uses the density of the <b>fluid</b> and the volume that is <b>under the surface</b>. Compare densities to see what happens: ρ_obj &gt; ρ_f sinks, ρ_obj &lt; ρ_f floats.</p>
<p>A submerged object on a scale appears lighter by F_B. That lets you find its density without measuring its volume: ρ_obj/ρ_f = W/(W − W_apparent).</p>

<h4>4. Moving fluids</h4>
<p>For a fluid that does not compress, what goes in must come out, so the volume per second is the same everywhere along a pipe:</p>
{eq('Q = A₁v₁ = A₂v₂')}
<p>If the fluid speeds up, something did work on it: a higher pressure behind than ahead. Work and energy per unit volume give <b>Bernoulli’s equation</b>:</p>
{eq('P₁ + ½ρv₁² + ρgy₁ = P₂ + ½ρv₂² + ρgy₂')}
{fig3}
<p>It needs steady flow, constant density, and no friction, along one streamline. With v = 0 it becomes P = P₀ + ρgh again.</p>
{fig4}

<h4>5. Worked examples</h4>
''' + ex(1, 'Hatch under water', 'Find the absolute pressure 12 m deep in fresh water, and the net force on a 0.20 m² hatch with normal air inside.', f'P = 1.013 × 10⁵ + 1000(9.8)(12) = <b>2.19 × 10⁵ Pa</b>. Net: gauge pressure × area = 1.18 × 10⁵(0.20) = <b>2.35 × 10⁴ N</b>, the weight of 2.4 tonnes.') \
 + ex(2, 'Hydraulic lift', 'Pistons have radii 2.0 cm and 15 cm. What force holds up a 1200 kg car, and how far does the small piston move to raise it 10 cm?', f'The area ratio is (15/2.0)² = 56.25. F₁ = 11 760/56.25 = <b>{11760 / 56.25:.0f} N</b>. Distance 56.25(10 cm) = <b>5.6 m</b>, done in many strokes.') \
 + ex(3, 'U-tube', 'Oil 20 cm high in one arm of an open U-tube balances water 17 cm above the level where they meet. Find the oil’s density.', 'Equal pressure at the meeting level: ρ_oil g(20) = 1000g(17), so ρ_oil = <b>850 kg/m³</b>.') \
 + ex(4, 'Is the crown gold?', 'A crown weighs 9.00 N in air and 8.40 N in water.', 'F_B = 0.60 N. ρ = 1000(9.00/0.60) = <b>15 000 kg/m³</b>. Gold is 19 300, so it is not pure.') \
 + ex(5, 'Loading a raft', 'A 2.0 m × 3.0 m × 0.20 m wooden raft has density 600 kg/m³. How many 70 kg people can stand on it before the top is level with fresh water?', 'V = 1.2 m³. It can hold up ρ_f V = 1200 kg, and has a mass of 720 kg itself. 480/70 = 6.9, so <b>6 people</b>.') \
 + ex(6, 'Held under water', 'What force holds a 0.50 kg ball of volume 4.0 × 10⁻³ m³ under water, and what is its acceleration when released (ignoring drag)?', 'F_B = 1000(4.0 × 10⁻³)(9.8) = 39.2 N, W = 4.9 N. Hold with <b>34.3 N</b> downward. a = 34.3/0.50 = <b>69 m/s²</b> at first. In reality the water that must move with it makes this much smaller.') \
 + ex(7, 'A pipe that narrows', 'Water flows at 2.0 m/s in a level 6.0 cm pipe that narrows to 3.0 cm. Find the speed there and the pressure drop.', 'Half the diameter is a quarter of the area: v₂ = <b>8.0 m/s</b>. P₁ − P₂ = ½(1000)(64 − 4.0) = <b>3.0 × 10⁴ Pa</b>.') \
 + ex(8, 'Tank with a hole', 'A hole is 1.8 m below the surface and 0.80 m above the floor. Find the speed of the jet and where it lands.', f'v = √(2(9.8)(1.8)) = <b>{math.sqrt(35.28):.2f} m/s</b>. Fall time √(2(0.80)/9.8) = {math.sqrt(1.6 / 9.8):.3f} s, so x = <b>{math.sqrt(35.28) * math.sqrt(1.6 / 9.8):.1f} m</b>.') \
 + ex(9, 'Water upstairs', 'Water enters a house at 4.0 × 10⁵ Pa gauge and 1.5 m/s and flows through the same size of pipe to a tap 6.0 m higher. Find the pressure there.', 'Same area, same v, so only height matters: P = 4.0 × 10⁵ − 1000(9.8)(6.0) = <b>3.4 × 10⁵ Pa</b> gauge.') + f'''
<h4>6. Common mistakes</h4>
{ul('Using the density of the object in F_B, or its whole volume when only part is submerged.', 'Mixing absolute and gauge pressure in one equation.', 'Thinking that a deeper submerged block feels a bigger buoyant force. The difference in pressure stays the same.', 'Taking the diameter ratio as the area ratio. Square it.', 'Saying that fast fluid has high pressure. At the same height it is the opposite.', 'Using Bernoulli where friction matters, as in long thin pipes or thick syrup.')}
<h4>7. Check yourself</h4>
{ul('An ice cube floats in a full glass of water. Does the water spill over when it melts? (No; it displaced exactly its own weight.)', 'A boat carrying a stone floats in a small pool. The stone is dropped in the water. Does the level rise or fall? (Falls: in the boat it displaced its weight, on the bottom only its volume.)', 'Why does a shower curtain blow inward? (Moving air inside, lower pressure.)', 'You partly cover the end of a garden hose. Why does the water go farther? (Smaller area, higher speed.)')}
<h4>Summary</h4>
<p>At rest: P = P₀ + ρgh, the same at equal depth. Buoyant force = ρ_f V_sub g, and a floating body has V_sub / V = ρ_obj/ρ_f. In flow: Av is constant, and P + ½ρv² + ρgy is constant along a streamline without friction. A hole at depth h gives v = √(2gh).</p>
'''
finish('fluid', html)
