# builds wedges.html: long chapter notes for Varignon, Art. 6/4. Run from this folder.
from nb import *
D = math.radians; ph = math.degrees(math.atan(.25)); al = 8; Wt = 2000
R2 = Wt * math.cos(D(ph)) / math.cos(D(al + 2 * ph)); P = Wt * math.tan(D(al + 2 * ph)); Pout = Wt * math.tan(D(2 * ph - al))
b = t(20, 26, 'Push the wedge in, and the block goes up', 'ti')
b += wall(60, 50, 210) + ground(40, 330, 200) + '<path d="M62,70 L200,70 L200,158 L62,177 Z" class="body"/>' + '<path d="M72,199 L72,178 L300,146 L300,199 Z" style="fill:#475569;stroke:#94a3b8;stroke-width:1.5"/>' + carrow(360, 174, 306, 174, AMB, 2.8) + ct(362, 166, 'P', AMB, 'start', 14, True) + carrow(131, 100, 131, 140, PINK) + ct(139, 134, 'W', PINK, 'start', 13, True) + carrow(222, 124, 222, 88, TEAL) + ct(230, 104, 'rises', TEAL, 'start', 12, True)
b += notes(440, 80, ['wall, block and wedge:', 'three rubbing faces', '*each reaction leans by φ', '*from its normal, against', '*the slip on that face'])
fig1 = fig(1, svg(700, 224, 'A block beside a wall being lifted by a wedge that is pushed to the left', b), 'The wedge angle is drawn larger than the 8° of the example. A small push over a long way gives a large lift over a short way.')
b = t(20, 26, 'Two bodies, two force triangles', 'ti')
b += '<path d="M70,80 L170,80 L170,140 L70,154 Z" class="body"/>' + carrow(120, 86, 120, 122, PINK) + ct(127, 118, 'W', PINK, 'start', 13, True)
b += carrow(20, 100, 66, 111, SKY) + ct(18, 92, 'R₁', SKY, 'start', 13, True); r = D(al + ph); b += carrow(124 + 62 * math.sin(r), 150 + 62 * math.cos(r), 124 + 2 * math.sin(r), 150 + 2 * math.cos(r), VIO) + ct(154, 206, 'R₂', VIO, 'start', 13, True) + t(120, 66, 'block', 'ti', 'middle')
b += '<path d="M250,160 L250,142 L400,121 L400,160 Z" style="fill:#475569;stroke:#94a3b8;stroke-width:1.5"/>' + carrow(320 - 62 * math.sin(r), 128 - 62 * math.cos(r), 320 - 2 * math.sin(r), 128 - 2 * math.cos(r), VIO) + ct(294, 66, 'R₂', VIO, 'end', 13, True) + carrow(450, 142, 404, 142, AMB) + ct(452, 136, 'P', AMB, 'start', 13, True) + carrow(330 - 50 * math.sin(D(ph)), 162 + 50 * math.cos(D(ph)), 330 - 2, 163, TEAL) + ct(308, 212, 'R₃', TEAL, 'end', 13, True) + t(360, 100, 'wedge', 'ti', 'middle')
k = .05; x0, y0 = 610, 70
p1 = (x0, y0 + Wt * k); R1 = R2 * math.sin(D(al + ph)) / math.cos(D(ph)); p2 = (p1[0] + k * R1 * math.cos(D(ph)), p1[1] + k * R1 * math.sin(D(ph)))
b += carrow(x0, y0, *p1, PINK) + carrow(*p1, *p2, SKY) + carrow(*p2, x0, y0, VIO) + ct(x0 - 6, 124, 'W', PINK, 'end', 13, True) + ct(x0 + 4, 194, 'R₁', SKY, 'start', 13, True) + ct(x0 + 32, 110, 'R₂', VIO, 'start', 13, True) + t(600, 226, 'triangle for the block', 'sm', 'middle')
fig2 = fig(2, svg(700, 240, 'Separate free-body diagrams of the block and the wedge with reactions tilted by the friction angle, and the closed force triangle of the block', b), 'R₂ is the same force on both, turned around. Solve the block first, because its weight is known.')
b = t(20, 26, 'Will it stay when you let go?', 'ti')
for ox, a, col_, nm in ((60, 26, TEAL, 'thin: 2φ > α, it stays'), (380, 74, PINK, 'blunt: 2φ < α, it pops out')):
    cy = 120; L = 150 if a < 50 else 90; h = L * math.tan(D(a / 2))
    b += '<path d="M%d,%d L%d,%.1f L%d,%.1f Z" class="body"/>' % (ox, cy, ox + L, cy - h, ox + L, cy + h)
    for s in (1, -1):
        m = (ox + L * .55, cy - s * h * .55); n = D(90 + a / 2) if s > 0 else D(-90 - a / 2)   # outward normal
        out = lambda q, d: (m[0] + d * math.cos(q), m[1] - d * math.sin(q))
        b += dpoly([m, out(n, 50)], GREY, 1.1)
        q = n - s * D(min(18, 90)) if a > 50 else n - s * D(a / 2)
        b += carrow(*out(q, 56), *out(q, 3), col_, 2.6)
    b += ct(ox + L / 2 + 10, 232, nm, col_, 'middle', 13, True) + t(ox + 26, cy + 4, 'α', 'ti')
b += t(228, 116, 'reactions on one line', 'sm') + t(486, 116, 'they add up to a push out', 'sm')
fig3 = fig(3, svg(700, 242, 'A thin wedge held by two opposite reactions on one line and a blunt wedge whose reactions push it out', b), 'With the push gone, only two forces are left. They must share one line, and each may lean at most φ from its normal (dashed).')
html = f'''<h4>What this article is for</h4>
<p>Doorstops, axes, shims under a cabinet and the blocks under a truck wheel are all wedges. A wedge turns a moderate push into a much larger force at right angles to it, and friction decides both how hard you must push and whether the wedge stays in place.</p>
<h4>1. How it works</h4>
{fig1}
<p>Without friction a wedge of angle α needs only P = W tan α (rolling block guide, smooth faces). With friction on three faces the push becomes much larger. For a block against a vertical wall with the same φ everywhere:</p>
{eq('insert: P = W tan(α + 2φ)', 'withdraw: P = W tan(2φ − α)')}
<p>Do not lean on these formulas. Other geometries give others. Learn the method.</p>
<h4>2. Method</h4>
<ol><li>Neglect the wedge’s weight, unless it is given as important.</li>
<li>Draw <b>each body alone</b>.</li>
<li>On every sliding face decide how <b>this body slips relative to the other</b>. Tilt R from the normal by φ so that its friction part points against that slip.</li>
<li>Start with the body that has a known force. Three forces make a triangle: use the law of sines, or components with one axis at right angles to an unknown R.</li>
<li>Carry R₂ over to the wedge, reversed, and find P.</li></ol>
{fig2}
<h4>3. Self-locking</h4>
{fig3}
<p>For a wedge with friction on both faces the condition is <b>α &lt; 2φ</b>. If one face is on rollers, φ is zero there, and the condition becomes α &lt; φ. A self-locking wedge must be pulled out. To solve withdrawal, reverse the slip on every face, so that every R leans to the <b>other</b> side.</p>
<h4>4. Worked examples</h4>
''' + ex(1, 'Lifting a block', 'In Figure 1, W = 2000 N, α = 8°, and μ = 0.25 on all faces. Find P.', f'φ = tan⁻¹ 0.25 = {ph:.2f}°. R₁ from the wall leans down by φ; R₂ leans α + φ = {al + ph:.2f}° from the vertical.', f'Block, axis at right angles to R₁: R₂ cos(α + 2φ) = W cos φ, so R₂ = <b>{R2:.0f} N</b>.', f'Wedge, axis at right angles to R₃: P cos φ = R₂ sin(α + 2φ), so P = <b>{P:.0f} N</b>.') \
 + ex(2, 'Pulling it out', 'Same wedge. Which pull removes it?', f'All reactions change sides: P = 2000 tan({2 * ph:.2f}° − 8°) = <b>{Pout:.0f} N</b>. It is self-locking, since 8° &lt; 28.1°.') \
 + ex(3, 'Without friction', 'What would Example 1 need with smooth faces?', f'2000 tan 8° = <b>{2000 * math.tan(D(8)):.0f} N</b>. Friction makes the push about five times as large, and it is the price for a wedge that stays.') \
 + ex(4, 'Splitting wedge', 'A symmetric wedge with a total angle of 20° is driven into a log with 900 N. μ = 0.20. Find the normal force on each side.', f'Along the axis: 2(N sin 10° + 0.20N cos 10°) = 900. N = 450/(0.1736 + 0.1970) = <b>{450 / (math.sin(D(10)) + .2 * math.cos(D(10))):.0f} N</b>.') \
 + ex(5, 'Largest angle that holds', 'Will the wedge of Example 4 stay when the hammer is lifted? What is the limit?', 'φ = 11.3°, so 2φ = 22.6° &gt; 20°: <b>it stays</b>. The limit is a total angle of 22.6°.') \
 + ex(6, 'One face on rollers', 'A 6° wedge slides on a floor with μ = 0.15. Its sloping top carries a guided load W on rollers. Which push raises the load, and does the wedge stay when you let go?', f'The top reaction is at right angles to the face, so its horizontal part is W tan 6°. The floor adds 0.15W. P = (0.105 + 0.15)W = <b>0.255W</b>.', 'φ = 8.5° on the floor and 0 on top, so the condition is α &lt; φ: 6° &lt; 8.5°, <b>it stays</b>. The pull to remove it is (0.15 − 0.105)W = 0.045W.') + f'''
<h4>5. Common mistakes</h4>
{ul('Leaning R toward the motion instead of against it.', 'Forgetting friction on the wall or the guide.', 'Using one diagram for block and wedge together, where R₂ is internal and does not appear.', 'Adding φ to the wrong angle: it is measured from the normal of that face.', 'Assuming that every wedge locks itself.')}
<h4>6. Check yourself</h4>
{ul('Which face directions stay the same when you withdraw the wedge? (The normals. Only the friction parts turn around.)', 'Would oil on a self-locking shim be a good idea? (No: φ falls, and it may pop out.)', 'Why are axes thin? (Small α: more side force for each blow.)')}
<h4>Summary</h4>
<p>Draw block and wedge apart. Give each sliding face one reaction R at the angle φ from its normal, leaning against the slip. Solve the known body first, then the wedge. A wedge with two rough faces holds itself when α &lt; 2φ.</p>
'''
finish('wedges', html)
