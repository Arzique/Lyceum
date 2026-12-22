# builds screws.html: long chapter notes for Varignon, Art. 6/5. Run from this folder.
from nb import *
D = math.radians
b = t(20, 26, 'Unroll one turn of the thread', 'ti')
b += rect(70, 60, 70, 150, 'body', 0) + ''.join(line(70, 80 + 26 * i, 140, 66 + 26 * i) + line(70, 86 + 26 * i, 140, 72 + 26 * i) for i in range(5)) + dpoly([(105, 44), (105, 226)], GREY, 1.1) + dim(105, 222, 140, 222, 'r', GREY, 0, 'middle', 0, 14) + dim(54, 106, 54, 132, 'L', AMB, 0, 'end', -4, 4) + carrow(105, 34, 105, 58, PINK, 2.6) + ct(113, 48, 'W', PINK, 'start', 13, True)
x0, y0, w, h = 240, 190, 230, 60; a = math.atan2(h, w); b += '<path d="M%d,%d L%d,%d L%d,%d Z" class="body"/>' % (x0, y0, x0 + w, y0, x0 + w, y0 - h) + dim(x0, 206, x0 + w, 206, '2πr', GREY, 0, 'middle', 0, 16) + dim(484, y0 - h, 484, y0, 'L', AMB, 0, 'start', 6, 4) + t(x0 + 44, y0 - 3, 'α', 'ti')
m = (x0 + 120, y0 - 120 * math.tan(a)); n = (-math.sin(a), -math.cos(a)); q = lambda d, s: (m[0] + d * n[0] + s * math.cos(a), m[1] + d * n[1] - s * math.sin(a))
b += '<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f L%.1f,%.1f Z" style="fill:#475569;stroke:#94a3b8"/>' % (*q(1, -22), *q(1, 22), *q(28, 22), *q(28, -22)) + carrow(q(14, 0)[0], 66, q(14, 0)[0], q(28, 0)[1] - 2, PINK, 2.6) + ct(q(14, 0)[0] + 8, 80, 'W', PINK, 'start', 13, True) + carrow(262, q(14, 0)[1], q(14, -22)[0] - 3, q(14, 0)[1], AMB, 2.6) + ct(264, q(14, 0)[1] - 8, 'P = M/r', AMB, 'start', 13, True)
b += notes(530, 80, ['*tan α = L/(2πr)', 'L: lead, the advance', 'in one turn', 'double thread: L = 2p', '*M = P r'])
fig1 = fig(1, svg(700, 248, 'A square-threaded screw with mean radius and lead, and one turn of its thread unrolled into an incline with a block pushed up it', b), 'Turning the screw against the load W is the same as pushing a block up an incline with the horizontal force M/r.')
b = t(20, 26, 'The reaction decides: α + φ, φ − α, α − φ', 'ti')
for ox, al, ph, s, nm, f_, c in ((130, 14, 18, 1, 'raising', 'P = W tan(α + φ)', AMB), (360, 14, 18, -1, 'lowering, α < φ', 'P = W tan(φ − α), pushes down', TEAL), (590, 24, 10, -1, 'α > φ: runs back', 'P = W tan(α − φ) to hold', PINK)):
    y = 170; dx = 85; b += col(ox - dx, y + dx * math.tan(D(al)) * .9, ox + dx, y - dx * math.tan(D(al)) * .9, '#94a3b8', 3)
    nn = lambda ang, d: (ox - d * math.sin(D(ang)), y - d * math.cos(D(ang)))
    b += dpoly([(ox, y), nn(al, 96)], GREY, 1.2) + dpoly([(ox, y), (ox, y - 100)], '#475569', 1) + carrow(ox, y, *nn(al + s * ph, 92), c, 2.8) + ct(nn(al + s * ph, 104)[0], nn(al + s * ph, 104)[1], 'R', c, 'middle', 13, True) + t(nn(al, 104)[0] - (0 if s > 0 else 6), nn(al, 106)[1], 'n', 'sm', 'middle' if s < 0 else 'start') + t(ox, 226, nm, 'ti', 'middle') + t(ox, 244, f_, 'sm', 'middle')
fig2 = fig(2, svg(700, 254, 'Three inclines with the normal and the total reaction leaning to one side or the other for raising, lowering and holding', b), 'Dashed: the normal n, which leans α from the vertical. R leans φ from n, against the slip. Its angle from the vertical gives P/W.')
def scr(W, r, L, mu):
    a = math.atan(L / (2 * math.pi * r)); p = math.atan(mu); return math.degrees(a), math.degrees(p), W * r * math.tan(a + p), W * r * math.tan(p - a)
a1, p1, up, dn = scr(12, 15, 6, .15); a2, p2, up2, dn2 = scr(12, 15, 12, .15)
html = f'''<h4>What this article is for</h4>
<p>A car jack lifts a tonne with one hand, a vise holds what it grips, and a bolt keeps parts together. All three are screws. A screw is nothing but a <b>wedge wound around a cylinder</b>, so the last article already contains the answer.</p>
<h4>1. From screw to incline</h4>
{fig1}
{ul('r is the <b>mean</b> radius of the thread.', 'The <b>lead</b> L is the advance per turn. For a single thread it equals the pitch p; for a double thread L = 2p.', 'It does not matter over how many turns the load is spread. Every piece of thread has the same angles, so the sum is the same as for one block.')}
<h4>2. The three cases</h4>
{fig2}
{eq('raise: M = Wr tan(α + φ)')}
{eq('lower (α < φ): M = Wr tan(φ − α)'.replace('<', '&lt;'))}
{eq('hold (α > φ): M = Wr tan(α − φ)'.replace('>', '&gt;'))}
<p>The screw is <b>self-locking</b> if φ &gt; α: the load cannot turn it back. A jack and a vise need that. A fast drill (push the handle and it spins) needs the opposite.</p>
<h4>3. Efficiency and collars</h4>
{eq('efficiency = tan α / tan(α + φ)')}
<p>This is the useful work per turn, WL, divided by the work put in, 2πM. A self-locking screw always stays below 50%. If the head or collar rubs too, add its moment (μWr_c, or the disk formula in the next article). V-threads press harder on their faces, so they need more torque. That is good for bolts and bad for jacks.</p>
<h4>4. Worked examples</h4>
''' + ex(1, 'Screw jack', 'W = 12 kN, mean radius 15 mm, single thread with a lead of 6 mm, μ = 0.15.', f'α = tan⁻¹(6/(2π·15)) = {a1:.2f}°, φ = {p1:.2f}°. Raise: M = 12 000(0.015) tan {a1 + p1:.2f}° = <b>{up:.1f} N·m</b>. Lower: M = 180 tan {p1 - a1:.2f}° = <b>{dn:.1f} N·m</b>.') \
 + ex(2, 'Force on the handle', 'The handle of this jack is 0.40 m long.', f'{up:.1f}/0.40 = <b>{up / .4:.0f} N</b> to raise 12 kN, a gain of {12000 / (up / .4):.0f}.') \
 + ex(3, 'Efficiency', 'How efficient is it?', f'tan {a1:.2f}°/tan {a1 + p1:.2f}° = <b>{100 * math.tan(D(a1)) / math.tan(D(a1 + p1)):.0f}%</b>. The rest becomes heat.') \
 + ex(4, 'Double thread', 'Make the thread double with the same pitch.', f'L = 12 mm, α = {a2:.2f}°. Raise: M = <b>{up2:.1f} N·m</b>. Lower: <b>{dn2:.1f} N·m</b>. It is still self-locking, but only just.') \
 + ex(5, 'When does it run back?', 'At what coefficient would the double thread no longer hold?', f'When φ = α: μ = tan {a2:.2f}° = 12/(2π·15) = <b>{12 / (30 * math.pi):.3f}</b>. Grease can do that.') \
 + ex(6, 'Clamp', 'A C-clamp screw has r = 5 mm, L = 2 mm, μ = 0.20. The moment is 6 N·m. Find the clamping force (no collar friction).', f'α = {math.degrees(math.atan(2 / (10 * math.pi))):.2f}°, φ = 11.31°. W = 6/(0.005 tan {math.degrees(math.atan(2 / (10 * math.pi))) + 11.31:.2f}°) = <b>{6 / .005 / math.tan(math.atan(2 / (10 * math.pi)) + math.atan(.2)) / 1000:.2f} kN</b>.') + f'''
<h4>5. Common mistakes</h4>
{ul('Using the diameter where 2πr belongs.', 'Using the pitch instead of the lead for a multiple thread.', 'Mixing up α + φ and φ − α. Raising is always the larger one.', 'Forgetting the collar when the problem mentions it.', 'Forgetting that a turnbuckle has two screws, so the moments add.')}
<h4>6. Check yourself</h4>
{ul('What does a finer thread do to the moment? (It lowers it, but you must turn more often.)', 'What happens to M if W doubles? (It doubles.)', 'Can a frictionless screw hold a load by itself? (No.)')}
<h4>Summary</h4>
<p>One turn of thread is an incline with tan α = L/(2πr). Turning is pushing with P = M/r. Raise with Wr tan(α + φ), lower with Wr tan(φ − α). The screw holds itself when φ &gt; α.</p>
'''
finish('screws', html)
