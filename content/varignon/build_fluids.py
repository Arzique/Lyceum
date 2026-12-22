# builds fluids.html: long chapter notes for Varignon, Art. 5/9. Run from this folder.
from nb import *
W_ = '#0ea5e9'
b = t(20, 26, 'Pressure on a gate: a trapezoid of load', 'ti')
b += fillp([(40, 60), (250, 60), (250, 220), (40, 220)], W_, .16) + col(40, 60, 250, 60, W_, 2) + rect(250, 100, 10, 90, 'body', 0) + rect(250, 40, 10, 60, 'body', 0) + rect(250, 190, 10, 34, 'body', 0) + col(250, 100, 262, 100, AMB, 2) + col(250, 190, 262, 190, AMB, 2)
kp = .62
for y in range(100, 191, 15): b += carrow(250 - kp * (y - 60), y, 248, y, SKY, 1.5)
b += cpoly([(250 - kp * 40, 100), (250 - kp * 130, 190)], SKY, 2) + t(60, 78, 'water', 'sm')
yR = 60 + (1 * 0 + 0) if False else 0
h1, h2 = 40, 130; hb = (h1 + h2) / 2; yc = hb + (90 ** 2 / 12) / hb
b += carrow(330, 60 + yc, 268, 60 + yc, PINK, 3) + ct(336, 64 + yc, 'R (center of pressure)', PINK, 'start', 13, True) + circle(255, 60 + hb, 4, 'dt2') + t(272, 60 + hb - 5, 'centroid of the gate', 'sm')
b += dim(28, 60, 28, 100, 'h₁', GREY, 0, 'end', -3, 4).replace('x="25.0"', 'x="22.0"') + ct(250 - kp * 40 - 6, 96, 'ρgh₁', SKY, 'end') + ct(250 - kp * 130 - 6, 194, 'ρgh₂', SKY, 'end')
b += notes(500, 82, ['*p = ρgh', 'always at right angles', 'to the surface', '*R = ρg h̄ A', 'h̄: depth of the centroid', '*R acts lower than that'])
fig1 = fig(1, svg(700, 236, 'Water pressing on a gate in a vertical wall, with pressure arrows growing with depth and the resultant below the centroid', b), 'The size of R comes from the centroid of the gate. The position of R comes from the centroid of the pressure diagram.')
b = t(20, 26, 'Curved wall: isolate the water', 'ti')
r = 120; P = [(60 + r * math.cos(math.radians(a)), 70 + r * math.sin(math.radians(a))) for a in range(0, 91, 5)]
b += fillp([(60, 70)] + P, W_, .25) + cpoly(P, '#94a3b8', 6) + col(60, 70, 180, 70, W_, 2) + dpoly([(60, 70), (60, 190)], GREY, 1.4) + dim(60, 56, 180, 56, 'r', GREY, 0, 'middle', 0, -5) + t(120, 216, 'quarter-circle wall, width b', 'sm', 'middle')
Q = [(x + 240, y) for x, y in P]; b += fillp([(300, 70)] + Q, W_, .25) + cpoly([(300, 70)] + Q + [(300, 70)], W_, 1.6) + carrow(250, 150, 297, 150, SKY, 2.6) + ct(246, 146, 'H', SKY, 'end', 13, True) + carrow(300 + 51, 100, 300 + 51, 152, PINK, 2.6) + ct(358, 128, 'W', PINK, 'start', 13, True)
th = math.atan2(math.pi / 4, .5); e = (300 + r * math.cos(th), 70 + r * math.sin(th)); b += carrow(e[0] + 56 * math.cos(th), e[1] + 56 * math.sin(th), e[0] + 4, e[1] + 4, AMB, 2.8) + ct(e[0] + 64 * math.cos(th), e[1] + 60 * math.sin(th) + 6, 'R (from the wall)', AMB, 'start', 13, True) + t(330, 216, '', 'sm')
b += notes(500, 90, ['*H = ½ρg r · (r b)', '*W = ρg (πr²/4) b', '*R = √(H² + W²)', 'every little force aims', 'at the center of the arc,', 'and so does R'])
fig2 = fig(2, svg(700, 252, 'Water beside a quarter-circle wall, and the quarter circle of water isolated with a horizontal force, its weight and the wall force', b), 'No integral: the block of water is a body in equilibrium under H, W and the push of the wall.')
b = t(20, 26, 'Buoyancy and stability', 'ti')
b += fillp([(30, 110), (330, 110), (330, 220), (30, 220)], W_, .16) + col(30, 110, 330, 110, W_, 2) + rect(110, 80, 130, 80, 'body') + carrow(175, 104, 175, 60, SKY, 2.8).replace('', '') 
b = t(20, 26, 'Buoyancy and stability', 'ti') + fillp([(30, 120), (330, 120), (330, 224), (30, 224)], W_, .16) + col(30, 120, 330, 120, W_, 2) + rect(110, 86, 130, 90, 'body') + circle(175, 131, 4.5, 'dt2') + t(184, 128, 'G', 'ti') + circle(175, 148, 4.5, 'dt2') + t(184, 158, 'B', 'ti') + carrow(168, 131, 168, 210, PINK, 2.6) + ct(160, 206, 'mg', PINK, 'end', 13, True) + carrow(182, 214, 182, 168, SKY, 2.6) + ct(190, 210, 'F', SKY, 'start', 13, True) + dim(270, 120, 270, 176, 'd', AMB, 0, 'start', 6, 4)
b += notes(400, 82, ['*F = ρg V_sub', 'V_sub: the volume under water', '*B: centroid of V_sub', '*floating: ρ_body / ρ = V_sub / V', 'tilted, F moves sideways and rights', 'the body if M (metacenter) is above G'])
fig3 = fig(3, svg(700, 238, 'A box floating in water with its weight through G and the buoyant force through B, the centroid of the submerged part', b), 'The buoyant force equals the weight of the water that would fill the submerged part.')
R3 = 9.81 * 1.5 * 6; 
hc = 2 * math.sin(math.radians(60)) / 2 + 1
html = f'''<h4>What this article is for</h4>
<p>Dams, tanks, lock gates, aquarium windows and ship hulls all carry the push of a fluid. The load is distributed over an area and grows with depth. With centroids you can replace it by a single force, and find where that force acts.</p>
<h4>1. Pressure</h4>
{ul('A fluid at rest cannot rub, so it pushes <b>at right angles</b> to every surface.', 'At one point the pressure is the same in all directions (Pascal’s law).', 'In a liquid of constant density it grows with depth: <b>p = p₀ + ρgh</b>.', 'If air acts on both sides, p₀ cancels. Then use the <b>gage pressure</b> ρgh.')}
<p>For fresh water ρg = 9.81 kN/m³ (62.4 lb/ft³); for sea water about 10.1 kN/m³ (64 lb/ft³).</p>
<h4>2. Flat surfaces</h4>
{fig1}
{eq('R = ρg h̄ A', 'h̄ = vertical depth of the centroid of the plate')}
<p>This holds for any flat plate, at any slope. For a <b>rectangle with a horizontal edge</b> treat the pressure as a beam load: width × pressure is a trapezoid. Split it into a rectangle and a triangle. If the plate reaches the surface, the load is a triangle and R acts at <b>2/3 of the depth</b>.</p>
<p>In general, with distances measured along the plate from the water line: y_P = ȳ + Ī/(ȳA), where Ī is the area moment of inertia of the next topic.</p>
<h4>3. Curved surfaces</h4>
{fig2}
<ol><li>Isolate the block of liquid between the curved surface and flat vertical and horizontal planes.</li>
<li>The horizontal force equals the force on the <b>vertical projection</b> of the surface.</li>
<li>The vertical force is the weight of the liquid block (plus the pressure on its top, if it lies below the surface).</li></ol>
<h4>4. Buoyancy</h4>
{fig3}
{eq('F = ρg V_sub')}
<h4>5. Worked examples</h4>
''' + ex(1, 'Wall of a tank', 'Water stands 3 m deep against a wall. Find the force per meter of length, and where it acts.', 'R = 9.81(1.5)(3·1) = <b>44.1 kN</b> per meter, at 2 m depth, which is <b>1 m above the bottom</b>.') \
 + ex(2, 'Tipping moment', 'How does the tipping moment about the foot of the wall grow with depth?', 'M = (½ρgh²)(h/3) = ρgh³/6 per meter. Twice the depth gives <b>8 times</b> the moment. That is why dams are thick at the base.') \
 + ex(3, 'Submerged gate', 'A gate 2 m wide and 3 m high has its top edge 1 m below the surface.', 'h̄ = 2.5 m, A = 6 m². R = 9.81(2.5)(6) = <b>147 kN</b>.', 'Rectangle part: 9.81(1)(6) = 58.9 kN at 1.5 m below the top edge. Triangle: ½(9.81·3)(6) = 88.3 kN at 2.0 m. Position: (58.9·1.5 + 88.3·2.0)/147.2 = <b>1.80 m</b> below the top edge.') \
 + ex(4, 'Force to open it', 'The gate of Example 3 is hinged at the top. What horizontal force at the bottom edge holds it shut?', '147.2(1.80) = F(3), F = <b>88.3 kN</b>.') \
 + ex(5, 'Quarter-circle wall', 'r = 2 m, width b = 1 m, water to the top (Figure 2).', f'H = 9.81(1)(2) = 19.62 kN. W = 9.81(π·4/4) = 30.8 kN. R = <b>{math.hypot(19.62, 9.81 * math.pi):.1f} kN</b> at {math.degrees(math.atan2(math.pi * 9.81, 19.62)):.1f}° below the horizontal, through the center of the arc.') \
 + ex(6, 'Floating log', 'A log has density 640 kg/m³. What part is under water?', '640/1000 = <b>64%</b>.') \
 + ex(7, 'Raft', 'A raft 3 m × 4 m weighs 5 kN. How much deeper does it sink when 6 kN is loaded on it?', 'Added volume: 6/9.81 = 0.612 m³. Over 12 m²: <b>51 mm</b> deeper. (Total draft: 11/9.81/12 = 93 mm.)') + f'''
<h4>6. Common mistakes</h4>
{ul('Placing R at the centroid of the plate.', 'Using the slanted distance for h in p = ρgh. Depth is vertical.', 'Mixing density and specific weight, or kPa and Pa.', 'Leaving out the width of the plate.', 'Using the whole volume of a floating body instead of the submerged part.')}
<h4>7. Check yourself</h4>
{ul('A lake behind a dam is made twice as long. Does the force change? (No. Only depth and width count.)', 'Why does a deeper gate have R nearer its centroid? (The pressure is more nearly uniform.)', 'Does the line of action of R on a circular arc pass through its center? (Yes.)')}
<h4>Summary</h4>
<p>p = ρgh, at right angles to the surface. On a flat plate R = ρgh̄A, and it acts at the centroid of the pressure diagram, below the plate’s centroid. For a curved surface isolate the liquid. Buoyancy equals the weight of the displaced liquid, through the centroid of the submerged volume.</p>
'''
finish('fluids', html)
