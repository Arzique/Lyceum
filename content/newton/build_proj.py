# builds proj.html: the long chapter notes for Newton, projectile motion. Run from this folder.
import math, re
from figs import *

D = math.radians
SKY, AMB, PINK, TEAL = '#38bdf8', '#f59e0b', '#f472b6', '#2dd4bf'
g = 9.8

def col(x1, y1, x2, y2, color, w=2.2, dash=None):
    d = ' stroke-dasharray="%s"' % dash if dash else ''
    return '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%.1f"%s/>' % (x1, y1, x2, y2, color, w, d)

def carrow(x1, y1, x2, y2, color, w=2.2, size=7):
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - size * math.cos(a - 0.45), y2 - size * math.sin(a - 0.45))
    p2 = (x2 - size * math.cos(a + 0.45), y2 - size * math.sin(a + 0.45))
    return col(x1, y1, x2, y2, color, w) + '<polygon fill="%s" points="%.1f,%.1f %.1f,%.1f %.1f,%.1f"/>' % (color, x2, y2, p1[0], p1[1], p2[0], p2[1])

def ct(x, y, s, color, anchor='start', size=13, bold=True):
    a = ' text-anchor="%s"' % anchor if anchor != 'start' else ''
    w = ' font-weight="700"' if bold else ''
    return '<text x="%.1f" y="%.1f" style="fill:%s;font-size:%spx"%s%s>%s</text>' % (x, y, color, size, a, w, s)

# ---------- Figure 1: trajectory with velocity components ----------
v0, th = 20.0, D(55)
vx, vy = v0 * math.cos(th), v0 * math.sin(th)
T = 2 * vy / g
R = vx * T
ox, oy, sx = 50, 250, 11.0
X = lambda x: ox + sx * x
Y = lambda y: oy - sx * y
b = line(ox - 10, oy, ox + sx * R + 40, oy, 'ax') + t(ox + sx * R + 40, oy + 16, 'x', 'sm', 'end')
b += poly([(X(vx * tt), Y(vy * tt - 0.5 * g * tt * tt)) for tt in [T * i / 80 for i in range(81)]], 'c1')
k = 2.4
for i, tt in enumerate((0, T * 0.25, T * 0.5, T * 0.75, T)):
    x, y = vx * tt, vy * tt - 0.5 * g * tt * tt
    vyy = vy - g * tt
    P = (X(x), Y(y))
    b += circle(P[0], P[1], 4, 'dt')
    b += carrow(P[0], P[1], P[0] + k * vx, P[1], AMB, 2.0, 6)
    if abs(vyy) > 0.5:
        b += carrow(P[0], P[1], P[0], P[1] - k * vyy, PINK, 2.0, 6)
b += ct(X(vx * T * 0.5) - 4, Y(vy * vy / (2 * g)) - 12, 'top: v_y = 0, v = v_x', TEAL, 'middle', 12)
b += t(520, 50, 'v_x (amber): the same at every point', 'sm') + t(520, 68, 'v_y (pink): shrinks by g each second,', 'sm') + t(520, 84, 'zero at the top, then grows downward', 'sm')
b += t(520, 114, 'a = g, straight down, the whole time', 'ti') + t(520, 144, 'Same height, same speed:', 'sm') + t(520, 160, 'the landing v_y is the launch v_y', 'sm') + t(520, 176, 'with its sign flipped.', 'sm')
fig1 = fig(1, svg(790, 280, 'A projectile path with horizontal and vertical velocity components drawn at five instants', b),
           'A projectile on level ground. The horizontal velocity component (amber) never changes. The vertical component (pink) decreases steadily, is zero at the top and grows downward on the way back. The acceleration is g, downward, at every point, including the top.')

# ---------- Figure 2: complementary angles ----------
v0 = 20.0
ox, oy, sx = 50, 230, 10.5
X = lambda x: ox + sx * x
Y = lambda y: oy - sx * y
b = line(ox - 10, oy, ox + sx * 44, oy, 'ax') + t(ox + sx * 44, oy + 16, 'x (m)', 'sm', 'end')
for ang, cls, lab in ((30, 'c2', '30°'), (45, 'c1', '45°'), (60, 'c3', '60°'), (75, 'gr', '75°')):
    a = D(ang)
    vx, vy = v0 * math.cos(a), v0 * math.sin(a)
    TT = 2 * vy / g
    b += poly([(X(vx * tt), Y(vy * tt - 0.5 * g * tt * tt)) for tt in [TT * i / 80 for i in range(81)]], cls)
    Hh = vy * vy / (2 * g)
    b += t(X(vx * TT / 2), Y(Hh) - 6, lab, 'sm', 'middle')
for xm in (0, 10, 20, 30, 40):
    b += line(X(xm), oy, X(xm), oy + 5, 'ax') + t(X(xm), oy + 18, str(xm), 'sm', 'middle')
b += t(530, 60, 'Same launch speed, 20 m/s', 'ti') + t(530, 86, '45° goes farthest: R = v₀²/g = 40.8 m', 'sm')
b += t(530, 112, '30° and 60° land at the same spot', 'sm') + t(530, 128, '(angles adding to 90° share a range)', 'sm')
b += t(530, 154, 'The steeper one goes higher and', 'sm') + t(530, 170, 'stays in the air longer.', 'sm')
fig2 = fig(2, svg(760, 260, 'Four trajectories with the same launch speed at 30, 45, 60 and 75 degrees', b),
           'Four launches at 20 m/s on level ground. The range is largest at 45°. Pairs of angles that add to 90° (30° and 60°, 15° and 75°) have the same range, because sin 2θ is the same for both.')

# ---------- Figure 3: horizontal launch, strobe ----------
ox, oy = 90, 60
b = rect(20, oy, 70, 210, 'body', 2) + t(55, oy + 120, 'cliff', 'sm', 'middle')
b += line(90, 270, 560, 270, 'ax')
vx = 4.0
for i in range(8):
    tt = i * 0.2
    x, yd = vx * tt, 0.5 * g * tt * tt
    P = (ox + 70 * x, oy + 70 * yd * 0.7)
    if P[1] > 268: break
    b += circle(P[0], P[1], 6, 'dt')
    b += line(P[0], oy - 14, P[0], oy - 4, 'ax') + line(30, P[1], 40, P[1], 'gr')
    if i:
        b += circle(ox + 0, P[1], 3, 'dt2')
b += t(ox + 5, oy - 20, 'equal steps sideways', 'sm') + t(ox + 4, 290, 'Amber dots: a ball dropped at the same moment', 'sm')
b += t(400, 100, 'Equal time between dots.', 'ti') + t(400, 124, 'Sideways: equal spacing,', 'sm') + t(400, 140, 'constant v_x.', 'sm')
b += t(400, 166, 'Downward: 1, 3, 5, 7 ... gaps,', 'sm') + t(400, 182, 'exactly like a dropped ball.', 'sm') + t(400, 208, 'Both land at the same time.', 'sm')
fig3 = fig(3, svg(660, 300, 'Strobe picture of a ball launched horizontally beside a ball dropped from rest', b),
           'A ball launched horizontally (teal) and one dropped at the same moment (amber), shown at equal time steps. They are always at the same height, because the horizontal motion has no effect on the vertical one.')

# ---------- Figure 4: launch from a height ----------
v0, th, h = 20.0, D(30), 15.0
vx, vy = v0 * math.cos(th), v0 * math.sin(th)
Tl = (vy + math.sqrt(vy * vy + 2 * g * h)) / g
ox, oy, sx = 60, 90, 7.5
X = lambda x: ox + sx * x
Y = lambda y: oy - sx * y
b = rect(10, oy, ox - 10, sx * h, 'body', 2) + line(10, oy + sx * h, X(vx * Tl) + 60, oy + sx * h, 'ax')
b += poly([(X(vx * tt), Y(vy * tt - 0.5 * g * tt * tt)) for tt in [Tl * i / 90 for i in range(91)]], 'c1')
b += line(ox, oy, X(vx * Tl) + 40, oy, 'gr', '4 3') + t(ox + 6, oy + 14, 'launch level, y = 0', 'sm')
b += t(35, oy + sx * h / 2 + 4, '15 m', 'sm', 'middle')
P = (X(vx * Tl), Y(-h))
b += circle(P[0], P[1], 5, 'dt') + carrow(P[0], P[1], P[0] + 2 * vx, P[1], AMB) + carrow(P[0], P[1], P[0], P[1] + 2 * 19.85 * 0.6, PINK)
b += t(P[0] - 8, P[1] - 10, 'lands at y = −15 m', 'sm', 'end')
b += t(X(vx * vy / g), Y(vy * vy / (2 * g)) - 10, 'top', 'sm', 'middle')
b += t(470, 40, 'Use the full y equation:', 'ti') + t(470, 62, '−15 = 10t − 4.9t²', 'sm') + t(470, 80, '4.9t² − 10t − 15 = 0', 'sm') + t(470, 98, 't = 3.05 s (keep the + root)', 'sm')
b += t(470, 126, 'The level-ground formulas', 'sm') + t(470, 142, 'R = v₀² sin 2θ / g and', 'sm') + t(470, 158, 'T = 2v₀ sin θ / g do not apply.', 'sm')
fig4 = fig(4, svg(700, 230, 'A ball thrown upward from the top of a 15 m cliff, landing below the launch level', b),
           'A ball thrown at 20 m/s and 30° from the top of a 15 m cliff. Because it lands below where it started, the time comes from the full quadratic for y, and the level-ground shortcuts give the wrong answer.')

html = '''<h4>What this chapter is for</h4>
<p>A thrown ball, a long jumper, water from a hose, a package dropped from a plane: once they are moving freely, all follow the same simple rules. This chapter is the first big application of the idea from Chapter 2 that horizontal and vertical motion are <b>independent</b>. A projectile is just two Chapter 1 problems running side by side, one at constant velocity and one at constant acceleration, tied together by the time.</p>
<p>By the end you should be able to: split a launch velocity into components; find the time of flight, maximum height and range on level ground; handle launches from a height and horizontal launches; find the velocity (speed and direction) at any point, including impact; choose a launch angle to hit a target; and say which assumptions make the model work.</p>

<h4>1. The model</h4>
<p>A <b>projectile</b> is any object moving under gravity alone after it has been launched. We assume the air has no effect, the acceleration of gravity g = 9.8 m/s² is constant and points straight down, and the ground is flat. Under those assumptions the acceleration is the same at every instant:</p>
<div class="lb-eq">a<sub>x</sub> = 0 &nbsp;&nbsp;&nbsp;&nbsp; a<sub>y</sub> = −g &nbsp;&nbsp; (taking +y upward)</div>
<p>That single fact gives everything else. Horizontally nothing pushes the object, so its horizontal velocity never changes. Vertically it accelerates exactly as a dropped or tossed ball does in Chapter 1. A bullet fired horizontally and a bullet dropped from the same height hit level ground at the same moment; the fired one simply lands farther away.</p>

<h4>2. Splitting the launch velocity</h4>
<p>If the object is launched with speed v₀ at an angle θ above the horizontal, its initial velocity components are</p>
<div class="lb-eq">v₀<sub>x</sub> = v₀ cos θ &nbsp;&nbsp;&nbsp;&nbsp; v₀<sub>y</sub> = v₀ sin θ</div>
<p>From then on, with the launch point as the origin, the position and velocity at time t are</p>
<div class="lb-eq">x = v₀ cos θ · t &nbsp;&nbsp;&nbsp;&nbsp; y = v₀ sin θ · t − ½ g t²</div>
<div class="lb-eq">v<sub>x</sub> = v₀ cos θ &nbsp;&nbsp;&nbsp;&nbsp; v<sub>y</sub> = v₀ sin θ − g t</div>
<p>The speed at any moment is v = √(v<sub>x</sub>² + v<sub>y</sub>²), and the direction of motion is at an angle tan<sup>−1</sup>(v<sub>y</sub>/v<sub>x</sub>) to the horizontal: above it on the way up, below it on the way down.</p>
''' + fig1 + '''
<p>Three facts in Figure 1 are worth fixing in your mind. At the top of the path the vertical velocity is zero, but the speed is not: the object still moves sideways at v<sub>x</sub>. The acceleration at the top is still g downward; it never switches off. And on level ground the path is symmetric: the time up equals the time down, and the object lands with the same speed it was launched with, at the same angle below the horizontal.</p>
<p>Eliminating t between the x and y equations gives the shape of the path, y = x tan θ − g x²/(2v₀² cos² θ). This is a downward-opening parabola: every projectile without air resistance follows a parabola.</p>

<h4>3. Level ground: time, height and range</h4>
<p>When the object lands at the height it was launched from, setting y = 0 gives the <b>time of flight</b> T, the top of the path gives the <b>maximum height</b> H, and x at time T is the <b>range</b> R:</p>
<div class="lb-eq">T = 2 v₀ sin θ / g &nbsp;&nbsp;&nbsp;&nbsp; H = v₀² sin² θ / (2g) &nbsp;&nbsp;&nbsp;&nbsp; R = v₀² sin 2θ / g</div>
<p>Because sin 2θ is largest when 2θ = 90°, the range for a given launch speed is greatest at <b>θ = 45°</b>, where R = v₀²/g. Angles that add up to 90° give the same range (Figure 2): the low one is fast and flat, the high one is slow and lofted. Doubling the launch speed multiplies the range by four, because R depends on v₀².</p>
''' + fig2 + '''
<p>These three shortcuts are only valid when the launch and landing heights are the same. They are worth remembering, but always know where they come from, so you can rebuild the answer when the heights differ.</p>

<h4>4. Horizontal launches</h4>
<p>An object rolling off a table or fired horizontally from a cliff has θ = 0, so v₀<sub>x</sub> = v₀ and <b>v₀<sub>y</sub> = 0</b>. The vertical motion is just a drop from rest: the fall time comes from h = ½ g t², so t = √(2h/g), and it does not depend on the launch speed at all. The horizontal distance is then x = v₀ t. Figure 3 shows the classic demonstration: a ball launched sideways and a ball dropped at the same instant hit the floor together.</p>
''' + fig3 + '''

<h4>5. Launch and landing at different heights</h4>
<p>When the object lands above or below its launch point, go back to the y equation and put in the landing height. With the launch point at y = 0, landing h below means y = −h:</p>
<div class="lb-eq">−h = v₀ sin θ · t − ½ g t²</div>
<p>This is a quadratic in t. Solve it with the quadratic formula and keep the <b>positive</b> root (the negative root describes a time before the launch, which the equation does not know is impossible). Then use that t in the x equation. For a landing <i>above</i> the launch point there are two positive roots: the object passes that height on the way up and on the way down, and the context tells you which one you want.</p>
''' + fig4 + '''

<h4>6. A routine that works</h4>
<ol>
<li>Draw the path. Choose an origin (usually the launch point) and take +y upward.</li>
<li>Split the launch velocity: v₀<sub>x</sub> = v₀ cos θ, v₀<sub>y</sub> = v₀ sin θ. For a horizontal launch v₀<sub>y</sub> = 0.</li>
<li>List what you know for each direction separately: horizontal (constant v<sub>x</sub>) and vertical (a<sub>y</sub> = −g).</li>
<li>Find the time from whichever direction has enough information. Usually that is the vertical one.</li>
<li>Use that time in the other direction.</li>
<li>For an impact velocity, find v<sub>x</sub> and v<sub>y</sub> at that time, then the speed and angle. Check the speed with energy if you like: v² = v₀² + 2gh for a drop of h.</li>
</ol>

<h4>7. What the model leaves out</h4>
<p>Real projectiles move through air. Drag always opposes the motion, so a real ball goes less high, less far, and lands more steeply than the parabola predicts, and its best launch angle is a little under 45°. For a heavy, slow object over a short distance (a shot put, a ball tossed across a room) the effect is small. For a light, fast object over a long distance (a golf ball, a badminton shuttle) it dominates. Spin can add lift or curve. The model also treats g as constant and the ground as flat, both excellent approximations for anything a person can throw.</p>

<h4>8. Common mistakes</h4>
<ul>
<li>Using R = v₀² sin 2θ / g or T = 2v₀ sin θ / g when the launch and landing heights differ.</li>
<li>Giving the horizontal motion an acceleration, or letting v<sub>x</sub> change.</li>
<li>Saying the velocity is zero at the top. Only v<sub>y</sub> is zero; v = v<sub>x</sub> there.</li>
<li>Saying the acceleration is zero at the top. It is g, downward, throughout the flight.</li>
<li>Using v₀ for v₀<sub>y</sub> in a horizontal launch. A horizontal launch has v₀<sub>y</sub> = 0.</li>
<li>Mixing signs: if +y is up, a landing point below the launch has y negative, and g enters as −g.</li>
<li>Taking the negative root of the time quadratic, or leaving the calculator in radians while using degrees.</li>
</ul>

<h4>9. Worked examples</h4>
<div class="lb-ex"><b>Example 1 · Level ground</b>A ball is kicked at 25 m/s, 40° above the horizontal, and lands at the same height. Find the time of flight, the range and the maximum height.
<p>Components: v₀<sub>x</sub> = 25 cos 40° = 19.15 m/s, v₀<sub>y</sub> = 25 sin 40° = 16.07 m/s. Time: T = 2(16.07)/9.8 = <b>3.28 s</b>. Range: R = v₀<sub>x</sub> T = (19.15)(3.28) = <b>62.8 m</b> (check: 25² sin 80°/9.8 = 62.8 m). Height: H = 16.07²/(2 × 9.8) = <b>13.2 m</b>.</p></div>
<div class="lb-ex"><b>Example 2 · Rolling off a table</b>A marble rolls off a table 1.20 m high at 3.0 m/s. Where does it land, and with what velocity?
<p>Horizontal launch, so v₀<sub>y</sub> = 0. Fall time: t = √(2 × 1.20/9.8) = 0.495 s. Distance: x = (3.0)(0.495) = <b>1.48 m</b> from the table edge. At impact v<sub>x</sub> = 3.0 m/s and v<sub>y</sub> = −(9.8)(0.495) = −4.85 m/s, so v = √(3.0² + 4.85²) = <b>5.70 m/s</b> at tan<sup>−1</sup>(4.85/3.0) = <b>58.3° below the horizontal</b>.</p></div>
<div class="lb-ex"><b>Example 3 · Thrown from a cliff</b>A ball is thrown at 20 m/s, 30° above the horizontal, from the top of a 15 m cliff (Figure 4). How far from the base does it land, and how fast is it going?
<p>v₀<sub>x</sub> = 17.32 m/s, v₀<sub>y</sub> = 10.0 m/s. Landing at y = −15 m: −15 = 10t − 4.9t², or 4.9t² − 10t − 15 = 0. t = [10 + √(100 + 294)]/9.8 = <b>3.05 s</b>. Distance: x = (17.32)(3.05) = <b>52.8 m</b>. At impact v<sub>y</sub> = 10.0 − (9.8)(3.05) = −19.85 m/s, so v = √(17.32² + 19.85²) = <b>26.3 m/s</b>, 48.9° below the horizontal. Energy check: v = √(20² + 2 × 9.8 × 15) = 26.3 m/s.</p></div>
<div class="lb-ex"><b>Example 4 · Choosing the angle</b>A water cannon shoots at 30 m/s. At what angles should it be aimed to hit a target 70 m away at the same height?
<p>R = v₀² sin 2θ / g, so sin 2θ = (70)(9.8)/30² = 0.762. Then 2θ = 49.7° or 180° − 49.7° = 130.3°, so <b>θ = 24.8° or 65.2°</b>. Both work. The low shot arrives after 2(30) sin 24.8°/9.8 = 2.57 s; the high one takes 5.56 s.</p></div>
<div class="lb-ex"><b>Example 5 · Clearing a wall</b>A ball is kicked at 18 m/s and 35° toward a wall 2.5 m high and 20 m away. Does it clear the wall?
<p>v₀<sub>x</sub> = 14.74 m/s and v₀<sub>y</sub> = 10.32 m/s. It reaches the wall at t = 20/14.74 = 1.36 s. Its height then is y = (10.32)(1.36) − 4.9(1.36)² = 14.00 − 9.02 = <b>4.99 m</b>, so it clears the wall by about <b>2.5 m</b>. Here the horizontal direction gave the time, and the vertical one used it.</p></div>

<h4>10. Check yourself</h4>
<ul>
<li>At the highest point of a projectile's path, what are the velocity and the acceleration?</li>
<li>Two balls leave a table at the same time, one rolling off at 2 m/s and one at 4 m/s. Which lands first? Which lands farther away?</li>
<li>For a fixed launch speed, why does 45° give the largest range on level ground? Why is that no longer true when the landing point is below the launch point?</li>
<li>If the launch speed is doubled at the same angle, what happens to T, H and R? (T doubles; H and R quadruple.)</li>
<li>Name two effects of air resistance on a real trajectory.</li>
</ul>

<h4>Summary</h4>
<ul>
<li>A projectile has a<sub>x</sub> = 0 and a<sub>y</sub> = −g. Its horizontal velocity is constant; its vertical motion is Chapter 1 free fall.</li>
<li>Split the launch velocity: v₀<sub>x</sub> = v₀ cos θ, v₀<sub>y</sub> = v₀ sin θ. Time links the two directions.</li>
<li>Level ground only: T = 2v₀ sin θ/g, H = v₀² sin²θ/(2g), R = v₀² sin 2θ/g, largest at 45°, and complementary angles share a range.</li>
<li>Horizontal launch: v₀<sub>y</sub> = 0, fall time √(2h/g), independent of the launch speed.</li>
<li>Different heights: solve the y quadratic for t and keep the physical root.</li>
<li>At the top v<sub>y</sub> = 0 but v = v<sub>x</sub>, and the acceleration is still g downward. The path is a parabola.</li>
</ul>
'''

parts = re.split(r'(<svg.*?</svg>)', html, flags=re.S)
def fix_svg(s):
    return s.replace('v_x', 'vx').replace('v_y', 'vy')
html = ''.join(fix_svg(p) if p.startswith('<svg') else p.replace('v_x', 'v<sub>x</sub>').replace('v_y', 'v<sub>y</sub>') for p in parts)
open('proj.html', 'w', encoding='utf-8').write(html)
print('proj.html', len(re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', html, flags=re.S).split()), 'words (rough)')
