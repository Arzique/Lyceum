# builds dygpm.html: full chapter notes for Varignon Dynamics, Art. 6/5 (general plane motion). Run from this folder.
import math
from figs import *

g = 9.81


def couple(cx, cy, r, a0, a1, color):
    s = f'<path d="M {cx + r * math.cos(math.radians(a0)):.1f} {cy - r * math.sin(math.radians(a0)):.1f} A {r} {r} 0 0 {0 if a1 > a0 else 1} {cx + r * math.cos(math.radians(a1)):.1f} {cy - r * math.sin(math.radians(a1)):.1f}" fill="none" stroke="{color}" stroke-width="2"/>'
    e = math.radians(a1); pdir = 1 if a1 > a0 else -1
    tx, ty = -math.sin(e) * pdir, -math.cos(e) * pdir
    ex, ey = cx + r * math.cos(e), cy - r * math.sin(e)
    s += carrow(ex - tx * 8, ey - ty * 8, ex, ey, color, 2, 7)
    return s


# ---------- numbers ----------
th = math.radians(25)
a1 = g * math.sin(th) / 1.5
F1 = g * math.sin(th) - a1
mu1 = F1 / (g * math.cos(th))
# Example 2: hoop slips
mus2, muk2, r2 = 0.10, 0.08, 0.30
mu_need2 = math.tan(th) / 2
a2 = g * (math.sin(th) - muk2 * math.cos(th))
al2 = muk2 * g * math.cos(th) / r2
# Example 3: bowling ball
v03, mu3, r3 = 8.0, 0.12, 0.11
dec3 = mu3 * g
al3 = 5 * mu3 * g / (2 * r3)
t3 = v03 / (dec3 * 3.5)
vf3 = v03 - dec3 * t3
x3 = v03 * t3 - 0.5 * dec3 * t3 ** 2
# Example 4: yo-yo
m4, r04, R4 = 0.20, 0.010, 0.030
k4sq = 0.5 * R4 ** 2
a4 = g / (1 + k4sq / r04 ** 2)
T4 = m4 * (g - a4)
al4 = a4 / r04
# Example 5: wheel pulled at its center
m5, r5, k5, P5, mus5 = 20.0, 0.40, 0.30, 100.0, 0.20
a5 = P5 / (m5 * (1 + k5 ** 2 / r5 ** 2))
F5 = m5 * k5 ** 2 * a5 / r5 ** 2
N5 = m5 * g
al5 = a5 / r5

# ---------- Figure 1: rolling down an incline ----------
b = t(20, 26, 'A round body rolling down an incline: FBD and kinetic diagram', 'ti')
ang = th
x0, y0, x1 = 30, 220, 300
y1 = y0 - (x1 - x0) * math.tan(ang)
b += line(x0, y0, x1, y1, 'ax') + line(x0, y0, x1, y0, 'ax') + line(x1, y0, x1, y1, 'ax')
b += arcp(x0, y0, 40, 0, 25, 'ax') + t(x0 + 46, y0 - 6, 'θ', 'sm')
R = 40
cxp = 170; cyp = y0 - (cxp - x0) * math.tan(ang)
nx, ny = -math.sin(ang), -math.cos(ang)    # outward normal (screen)
C = (cxp, cyp)
G = (C[0] + R * nx, C[1] + R * ny)
b += circle(G[0], G[1], R, 'body') + circle(G[0], G[1], 4, 'dt2') + t(G[0] + 6, G[1] - 8, 'G', 'ti')
b += circle(C[0], C[1], 3, 'dt') + t(C[0] + 4, C[1] + 16, 'C', 'ti')
b += carrow(G[0], G[1], G[0], G[1] + 60, '#94a3b8') + t(G[0] - 4, G[1] + 64, 'mg', 'sm', 'end')
b += carrow(C[0] - nx * 40, C[1] - ny * 40, C[0], C[1], AMB) + ct(C[0] - nx * 40 + 4, C[1] - ny * 40 + 12, 'N', AMB, 'start', 12, True)
ux, uy = math.cos(ang), -math.sin(ang)   # up-slope on screen
b += carrow(C[0] - ux * 4, C[1] - uy * 4, C[0] + ux * 46, C[1] + uy * 46, TEAL) + ct(C[0] + ux * 46 + 6, C[1] + uy * 46 - 2, 'F', TEAL, 'start', 12, True)
b += t(330, 150, '=', 'ti', 'middle')
K = (440, 130)
b += circle(K[0], K[1], R, 'body') + circle(K[0], K[1], 4, 'dt2')
b += carrow(K[0], K[1], K[0] - ux * 60, K[1] - uy * 60, PINK) + ct(K[0] - ux * 60 - 4, K[1] - uy * 60 + 14, 'm ā', PINK, 'end', 12, True)
b += couple(K[0], K[1], 26, 40, 120, VIO) + ct(K[0] + 22, K[1] - 30, 'Īα', VIO, 'start', 12, True)
b += t(530, 70, 'no slip: ā = rα', 'ti')
b += t(530, 96, 'along slope: mg sin θ − F = m ā', 'sm')
b += t(530, 114, 'about G: F r = Īα', 'sm')
b += t(530, 144, 'ā = g sin θ / (1 + k²/r²)', 'ti')
b += t(530, 176, 'or about C: ΣM_C = I_C α', 'sm')
b += t(530, 192, '(round body, G at the center)', 'sm')
fig1 = fig(1, svg(700, 240, 'A wheel rolling down an incline with weight, normal force and friction up the slope on its free-body diagram, and m a-bar down the slope plus I-bar alpha on its kinetic diagram', b),
           'Friction at the contact is what makes the body turn. With no slip, it takes whatever value ā = rα requires, up to μₛN. Moments about the contact point C remove both N and F in one step.')

# ---------- Figure 2: the race ----------
b = t(20, 26, f'Who wins the race down a {math.degrees(th):.0f}° slope? ā / (g sin θ) = 1 / (1 + k²/r²)', 'ti')
items = [('thin ring', 1.0, PINK), ('solid disk', 0.5, AMB), ('solid sphere', 0.4, TEAL), ('block, no friction', 0.0, SKY)]
bx = 170; bw = 360
for i, (lab, kk, colr) in enumerate(items):
    f = 1 / (1 + kk)
    y = 60 + i * 42
    b += t(bx - 10, y + 18, lab, 'sm', 'end')
    b += f'<rect x="{bx}" y="{y}" width="{bw * f:.1f}" height="26" rx="3" fill="{colr}" fill-opacity="0.85"/>'
    b += t(bx + bw * f + 8, y + 18, f'{f:.3f}  →  ā = {g * math.sin(th) * f:.2f} m/s²', 'sm')
b += t(bx, 236, 'Mass and radius cancel: only the shape (k/r) matters.', 'sm')
fig2 = fig(2, svg(700, 250, 'Bar chart of the acceleration down an incline as a fraction of g sin theta: ring one half, disk two thirds, sphere five sevenths, frictionless block one', b),
           'The more of its mass a body carries far from its center (larger k/r), the more of the weight’s pull goes into spinning it up, and the slower it rolls. A ring always loses to a disk, whatever their masses and sizes.')

# ---------- Figure 3: bowling ball skid to roll ----------
b = t(20, 26, f'A ball launched sliding: v drops, rω grows, until rolling begins at t = {t3:.2f} s', 'ti')
ox, oy, W, H = 80, 210, 360, 160
tmax = 3.0
X = lambda tt: ox + tt / tmax * W
Y = lambda v: oy - v / 9.0 * H
b += line(ox, oy, ox + W + 10, oy, 'ax') + line(ox, oy, ox, oy - H - 10, 'ax')
for v in (0, 2, 4, 6, 8):
    b += t(ox - 8, Y(v) + 4, str(v), 'sm', 'end')
for tt in (0, 1, 2, 3):
    b += t(X(tt), oy + 16, str(tt), 'sm', 'middle')
b += t(ox + W / 2, oy + 34, 't (s)', 'sm', 'middle') + t(ox - 34, oy - H / 2, 'm/s', 'sm', 'end')
b += col(X(0), Y(v03), X(t3), Y(vf3), AMB, 2.4) + col(X(t3), Y(vf3), X(tmax), Y(vf3), AMB, 2.4)
b += col(X(0), Y(0), X(t3), Y(vf3), VIO, 2.4, '6 4') + col(X(t3), Y(vf3), X(tmax), Y(vf3), VIO, 2.4, '6 4')
b += col(X(t3), Y(vf3), X(t3), oy, '#64748b', 1, '3 3') + circle(X(t3), Y(vf3), 4, 'dt2')
b += ct(X(0.15), Y(v03) - 6, 'v of the center', AMB, 'start', 11, True) + ct(X(0.75), Y(1.4) + 4, 'rω', VIO, 'start', 11, True)
b += t(X(t3) + 6, Y(vf3) - 8, f'{vf3:.2f} m/s = (5/7)v₀', 'sm')
b += t(480, 80, f'v₀ = {v03} m/s, ω₀ = 0, μ_k = {mu3}', 'sm')
b += t(480, 104, f'a = −μ_k g = −{dec3:.3f} m/s²', 'sm')
b += t(480, 124, f'α = 5μ_k g/(2r) = {al3:.1f} rad/s²', 'sm')
b += t(480, 156, f'slides {x3:.1f} m, then rolls', 'ti')
b += t(480, 188, 'While slipping, ā and α are', 'sm') + t(480, 204, 'independent: F = μ_k N.', 'sm')
fig3 = fig(3, svg(700, 260, 'Graph of the center speed decreasing and the rim speed r omega increasing linearly until they meet, after which both stay constant', b),
           'While the contact point slips, kinetic friction both slows the center and spins the ball up. The two lines meet when v = rω; from then on there is no slip, no friction is needed on level ground, and the ball rolls at constant speed.')

# ---------- Figure 4: yo-yo ----------
b = t(20, 26, 'A yo-yo: cord unwinding from the axle', 'ti')
Y0 = (190, 140); RR = 70; rr = 24
b += ceiling(140, 240, 44)
b += rope((Y0[0] - rr, 44), (Y0[0] - rr, Y0[1]))
b += circle(Y0[0], Y0[1], RR, 'body') + f'<circle cx="{Y0[0]}" cy="{Y0[1]}" r="{rr}" fill="none" stroke="{VIO}" stroke-width="2"/>' + circle(Y0[0], Y0[1], 4, 'dt2')
b += carrow(Y0[0] - rr - 10, Y0[1] - 10, Y0[0] - rr - 10, Y0[1] - 70, AMB) + ct(Y0[0] - rr - 16, Y0[1] - 60, 'T', AMB, 'end', 12, True)
b += carrow(Y0[0] + 4, Y0[1], Y0[0] + 4, Y0[1] + 60, '#94a3b8') + t(Y0[0] + 10, Y0[1] + 58, 'mg', 'sm')
b += couple(Y0[0], Y0[1], 46, 160, 60, VIO) + ct(Y0[0] + 30, Y0[1] - 50, 'α', VIO, 'start', 12, True)
b += carrow(Y0[0] + RR + 20, Y0[1] - 20, Y0[0] + RR + 20, Y0[1] + 30, PINK) + ct(Y0[0] + RR + 26, Y0[1] + 24, 'ā = r₀α', PINK, 'start', 12, True)
b += t(Y0[0] - rr, 236, 'axle radius r₀', 'sm', 'middle')
b += t(400, 70, f'm = {m4} kg, r₀ = {r04 * 1000:.0f} mm, R = {R4 * 1000:.0f} mm', 'sm')
b += t(400, 92, 'down: mg − T = m ā', 'sm') + t(400, 110, 'about G: T r₀ = m k² α', 'sm')
b += t(400, 144, f'ā = g/(1 + k²/r₀²) = {a4:.2f} m/s²', 'ti')
b += t(400, 170, f'T = {T4:.3f} N  ({T4 / (m4 * g) * 100:.0f}% of mg)', 'ti')
b += t(400, 204, 'The small axle makes k²/r₀² large:', 'sm') + t(400, 220, 'most of the weight goes into spin.', 'sm')
fig4 = fig(4, svg(700, 250, 'A yo-yo with its cord leaving the left side of the axle; weight down at the center, tension up at the axle, and the yo-yo accelerating down while spinning', b),
           'The cord is a "track" for the axle: the yo-yo rolls down it without slipping, so ā = r₀α with the axle radius. Because r₀ is much smaller than k, the yo-yo falls slowly and the tension is nearly the full weight.')

html = f'''<h4>What this module is for</h4>
<p>Fixed-axis rotation and translation are special cases. Most moving parts both translate and rotate: a wheel rolling down a road, a ball skidding on a lane, a yo-yo, a falling ladder, the connecting rod of an engine. This general plane motion needs all three equations of Art. 6/2 at once, together with a kinematic link between ā and α from Chapter 5. Rolling bodies are the most common case and bring a new decision: does the body roll without slipping, or slip?</p>
<p>By the end you should be able to set up and solve the three equations of motion with a kinematic constraint, take moments about the contact point of a rolling body correctly, decide between rolling and slipping and check the assumption, and solve skid-to-roll and cord-unwinding problems.</p>

<h4>1. The equations and the extra condition</h4>
<p>The equations of motion are unchanged:</p>
<div class="lb-eq">ΣF_x = m ā_x &nbsp;&nbsp; ΣF_y = m ā_y &nbsp;&nbsp; ΣM_G = Īα &nbsp;&nbsp;&nbsp; (or ΣM_P = Īα + m ā d)</div>
<p>In general plane motion ā and α are both unknown. The three equations usually also contain unknown forces, so they are not enough on their own. The missing information is <b>kinematic</b>: how the constraints relate ā to α. For a wheel rolling without slipping, ā = rα; for a body sliding on guides, the relative-acceleration equation of Art. 5/6; for a yo-yo on its cord, ā = r₀α. Write the equations, write the constraint, and count unknowns against equations before solving.</p>

<h4>2. Rolling without slipping</h4>
<p>For a round body whose mass center is at its geometric center, rolling without slipping on a fixed surface gives ā = rα (Art. 5/3). The friction force F at the contact is then an unknown: it is whatever the motion requires, as long as it does not exceed μₛN (Figure 1).</p>
''' + fig1 + f'''
<p>For a body rolling down an incline, combining mg sin θ − F = m ā, Fr = mk²α and ā = rα gives</p>
<div class="lb-eq">ā = g sin θ / (1 + k²/r²) &nbsp;&nbsp;&nbsp; F = mg sin θ · (k²/r²)/(1 + k²/r²)</div>
<p>A quicker route is to take moments about the contact point C, which removes both F and N: ΣM_C = Īα + m ā r = (Ī + mr²)α = I_C α. This shortcut works only because ā is parallel to the surface and G is at the center, so the moment of m ā about C is m ā r. For an off-center mass (an unbalanced wheel), use the full ΣM_P = Īα + m ā d.</p>
''' + fig2 + f'''

<h4>3. Rolling or slipping?</h4>
<p>Two cases, two different sets of conditions:</p>
<ul>
<li><b>No slip</b>: ā = rα, and F is unknown with F ≤ μₛN.</li>
<li><b>Slip</b>: ā and α are independent, and F = μ_k N, directed against the slipping of the contact point.</li>
</ul>
<p>The method: assume no slip, solve for F, and compare with μₛN. If F ≤ μₛN, the assumption holds. If not, redo the problem with F = μ_k N and no kinematic link. A body launched sliding (a bowling ball, a car with locked wheels released) starts in the slip case and changes to rolling when its contact point stops slipping (Figure 3).</p>
''' + fig3 + f'''

<h4>4. Cords, spools and yo-yos</h4>
<p>A cord wound round a drum works like a surface: where it leaves the drum, the drum’s point has the cord’s velocity. For a yo-yo whose cord is fixed at the top, the leaving point is momentarily at rest, so the yo-yo "rolls" down the cord with ā = r₀α, where r₀ is the axle radius (Figure 4). A spool pulled by a cord along the floor is treated the same way, with the extra contact at the floor.</p>
''' + fig4 + f'''

<h4>5. Common mistakes</h4>
<ul>
<li>Assuming ā = rα when the body is slipping.</li>
<li>Assuming friction is μN when the body rolls without slipping. Static friction is only as large as needed.</li>
<li>Using ΣM_C = I_C α for a body whose mass center is not at its geometric center, or on a moving surface.</li>
<li>Forgetting to check the friction needed against μₛN.</li>
<li>Getting the friction direction wrong when slipping. It opposes the slip of the contact point, not necessarily the motion of G.</li>
<li>Using the outer radius instead of the axle radius for a yo-yo or spool.</li>
</ul>

<h4>6. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · Solid cylinder down an incline</b>A uniform solid cylinder rolls without slipping down a {math.degrees(th):.0f}° incline. Find its acceleration and the least μₛ that allows it.
<p>k² = r²/2, so ā = g sin {math.degrees(th):.0f}°/(1 + ½) = <b>{a1:.2f} m/s²</b>. Along the slope: F = mg sin θ − m ā = m({g * math.sin(th):.2f} − {a1:.2f}) = {F1:.2f}m. With N = mg cos θ = {g * math.cos(th):.2f}m, μₛ ≥ F/N = <b>{mu1:.3f}</b>.</p></div>
<div class="lb-ex"><b>Example 2 · A hoop that slips</b>A thin hoop of radius {r2} m is released on the same incline, with μₛ = {mus2} and μ_k = {muk2}. Find ā and α.
<p>No slip would need k² = r², ā = g sin θ/2, and F = mg sin θ/2, so μₛ ≥ (tan θ)/2 = {mu_need2:.3f}. Only {mus2} is available, so the hoop slips. Then F = μ_k N = {muk2}mg cos θ, ā = g(sin θ − μ_k cos θ) = <b>{a2:.2f} m/s²</b>, and Fr = mr²α gives α = μ_k g cos θ/r = <b>{al2:.2f} rad/s²</b>. Check: rα = {r2 * al2:.2f} m/s² is less than ā, so the contact really does slip down the slope.</p></div>
<div class="lb-ex"><b>Example 3 · Bowling ball: skid, then roll</b>A ball (uniform sphere, radius {r3} m) is released on a level lane at v₀ = {v03} m/s with no spin. μ_k = {mu3}. When does it start to roll without slipping, how fast is it then going, and how far has it skidded (Figure 3)?
<p>While slipping, friction μ_k mg acts backward: a = −μ_k g = −{dec3:.3f} m/s². Its moment about G spins the ball up: μ_k mg r = ⅖mr²α, so α = 5μ_k g/(2r) = {al3:.1f} rad/s². Rolling begins when v = rω: v₀ − μ_k g t = (5/2)μ_k g t, so t = 2v₀/(7μ_k g) = <b>{t3:.2f} s</b>, v = <b>{vf3:.2f} m/s</b> (5/7 of v₀, whatever μ is), and x = v₀t − ½μ_k g t² = <b>{x3:.1f} m</b>.</p></div>
<div class="lb-ex"><b>Example 4 · Yo-yo</b>A {m4} kg yo-yo is a uniform disk of radius {R4 * 1000:.0f} mm (ignore the thin axle’s own mass), with its cord wound on an axle of radius {r04 * 1000:.0f} mm. The top of the cord is held fixed. Find the acceleration and the tension (Figure 4).
<p>k² = ½R² = {k4sq * 1e4:.1f} cm². Down: mg − T = m ā; about G: T r₀ = mk²α; ā = r₀α. So ā = g/(1 + k²/r₀²) = {g}/(1 + {k4sq / r04 ** 2:.1f}) = <b>{a4:.2f} m/s²</b>, and T = m(g − ā) = <b>{T4:.3f} N</b>. α = ā/r₀ = {al4:.0f} rad/s².</p></div>
<div class="lb-ex"><b>Example 5 · Pulling a wheel by its axle</b>A {m5:.0f} kg wheel of radius {r5} m and radius of gyration {k5} m is pulled along level ground by a horizontal force P = {P5:.0f} N at its center. μₛ = {mus5}. Does it roll without slipping? Find its acceleration.
<p>Assume no slip. P − F = m ā, F r = mk²α, ā = rα give ā = P/[m(1 + k²/r²)] = {P5:.0f}/[{m5:.0f}(1 + {k5 ** 2 / r5 ** 2:.4f})] = <b>{a5:.2f} m/s²</b>, with F = mk²ā/r² = {F5:.1f} N backward. Check: μₛN = {mus5}({N5:.1f}) = {mus5 * N5:.1f} N ≥ {F5:.1f} N, so it <b>rolls</b>, with α = {al5:.1f} rad/s².</p></div>

<h4>7. Check yourself</h4>
<ul>
<li>A ring and a disk are released together on an incline and both roll. Which reaches the bottom first? Does mass matter?</li>
<li>Why does a rolling body need friction to speed up on an incline, but none to keep rolling at constant speed on level ground?</li>
<li>In Example 3, why is the final speed 5/7 of v₀ regardless of μ_k?</li>
<li>In Example 5, how large could P be before the wheel starts to slip?</li>
<li>Why can’t you take moments about the contact point of an unbalanced wheel using I_C α alone?</li>
</ul>

<h4>Summary</h4>
<p>General plane motion uses all three equations, ΣF = m ā and ΣM_G = Īα (or ΣM_P = Īα + m ā d), plus a kinematic link between ā and α. Rolling without slipping: ā = rα and F ≤ μₛN, with ΣM_C = I_C α as a shortcut for round bodies with G at the center; down an incline ā = g sin θ/(1 + k²/r²). Slipping: F = μ_k N and ā, α independent. Assume no slip, find F, and check it. A cord leaving a drum acts as a rolling surface for the drum, so ā = r₀α for a yo-yo.</p>
'''
finish('dygpm', html)
