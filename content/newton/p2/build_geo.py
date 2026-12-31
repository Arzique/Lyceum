# builds geo.html: full chapter notes for Newton Physics 2, Ch 34 (plane and spherical mirrors, refraction at a spherical surface, thin lenses, camera, eye, magnifier, microscope, telescope). Run from this folder.
from figs import *
import math

AY = 150     # screen y of the optical axis

def Y(y):
    return AY - y

def raysys(x0, f, s, h, mirror=False, W=720, label_img=True, lens_h=90, xmin=20, lab_left=False):
    """principal-ray diagram. x0 = lens/mirror position; f = focal length (px, + converging); s = object distance; h = object height (px)."""
    out = ''
    sp = s * f / (s - f)          # image distance
    hi = -h * sp / s
    xo = x0 - s
    if mirror:
        xi = x0 - sp               # real image in front (left), virtual behind
    else:
        xi = x0 + sp
    # axis
    out += line(xmin, Y(0), W - 20, Y(0), 'ax')
    # element
    if mirror:
        R = 2 * abs(f); H = lens_h; d = H * H / (2 * R)
        if f > 0:   # concave: edges toward object (left)
            out += '<path class="c1" d="M %.1f %.1f Q %.1f %.1f %.1f %.1f"/>' % (x0 - d, Y(H), x0 + d, Y(0), x0 - d, Y(-H))
        else:
            out += '<path class="c1" d="M %.1f %.1f Q %.1f %.1f %.1f %.1f"/>' % (x0 + d, Y(H), x0 - d, Y(0), x0 + d, Y(-H))
        for k in range(-4, 5):
            yy = k * H / 4.5
            xx = x0 - (d * (yy / H) ** 2 if f > 0 else -d * (yy / H) ** 2)
            out += line(xx + 1, Y(yy), xx + 8, Y(yy) + 6, 'gr')
        out += circle(x0 - f, Y(0), 3, 'dt') + t(x0 - f, Y(0) + 16, 'F', 'sm', 'middle')
        out += circle(x0 - 2 * f, Y(0), 3, 'dt') + t(x0 - 2 * f, Y(0) + 16, 'C', 'sm', 'middle')
    else:
        H = lens_h
        if f > 0:
            out += '<path class="fl" d="M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f Z"/>' % (x0, Y(H), x0 + 18, Y(0), x0, Y(-H), x0 - 18, Y(0), x0, Y(H))
            out += arrow(x0, Y(0), x0, Y(H), 'c1', '#2dd4bf', 7) + arrow(x0, Y(0), x0, Y(-H), 'c1', '#2dd4bf', 7)
        else:
            out += '<path class="fl" d="M %.1f %.1f L %.1f %.1f Q %.1f %.1f %.1f %.1f L %.1f %.1f Q %.1f %.1f %.1f %.1f Z"/>' % (x0 - 12, Y(H), x0 + 12, Y(H), x0 + 3, Y(0), x0 + 12, Y(-H), x0 - 12, Y(-H), x0 - 3, Y(0), x0 - 12, Y(H))
            out += line(x0, Y(H), x0, Y(-H), 'c1')
            out += line(x0 - 6, Y(H) - 6, x0, Y(H), 'c1') + line(x0 + 6, Y(H) - 6, x0, Y(H), 'c1') + line(x0 - 6, Y(-H) + 6, x0, Y(-H), 'c1') + line(x0 + 6, Y(-H) + 6, x0, Y(-H), 'c1')
        for sign, lab in ((1, 'F′'), (-1, 'F')):
            xf = x0 + sign * f
            out += circle(xf, Y(0), 3, 'dt') + t(xf, Y(0) + 16, lab, 'sm', 'middle')
    # object
    out += arrow(xo, Y(0), xo, Y(h), 'arr', 'arrh', 8) + t(xo, Y(0) + 16, 'object', 'sm', 'middle')
    # three rays: hits on the element
    y3 = h * (-f) / (s - f)
    hits = [((x0, h), 'c2'), ((x0, 0 if mirror else h * 0), 'c3'), ((x0, y3), 'c1')]
    if not mirror:
        hits[1] = ((x0, 0), 'c3')      # through the centre: straight
    real = sp > 0
    for (hx, hy), cls in hits:
        out += line(xo, Y(h), hx, Y(hy), cls)
        # direction after the element passes through the image point
        if mirror:
            if real:
                dx, dy = xi - hx, hi - hy
            else:
                dx, dy = hx - xi, hy - hi
        else:
            if real:
                dx, dy = xi - hx, hi - hy
            else:
                dx, dy = hx - xi, hy - hi
        L = math.hypot(dx, dy); dx, dy = dx / L, dy / L
        # extend to the frame edge
        k = 0
        for k in range(1, 2000):
            X, YY = hx + dx * k, hy + dy * k
            if X < xmin or X > W - 20 or abs(YY) > 108:
                break
        out += line(hx, Y(hy), hx + dx * k, Y(hy + dy * k), cls)
        if not real:
            out += line(hx, Y(hy), xi, Y(hi), cls, '4 4')
    # image
    if abs(hi) > 2:
        out += arrow(xi, Y(0), xi, Y(hi), 'c3' if not real else 'c2', '#f472b6' if not real else '#f59e0b', 8)
        if label_img:
            lab = 'image (%s)' % ('real' if real else 'virtual')
            if hi < 0:      # below the tip, on the side the rays do not use
                out += t(xi + 8, Y(hi) + 17, lab, 'sm') if mirror else t(xi - 8, Y(hi) + 17, lab, 'sm', 'end')
            elif hi < 40:   # small virtual image: under the axis
                out += t(xi - 16, Y(0) + 16, lab, 'sm')
            else:
                out += t(xi, Y(hi) - 8, lab, 'sm', 'middle')
    return out

# ---------- Figure 1: plane mirror ----------
b = t(20, 26, 'A plane mirror: the image is as far behind as the object is in front', 'ti')
x0 = 360
b += line(x0, 50, x0, 250, 'c1') + ''.join(line(x0, y, x0 + 8, y + 6, 'gr') for y in range(54, 250, 14))
b += arrow(200, 200, 200, 120, 'arr', 'arrh', 8) + t(200, 216, 'object P', 'sm', 'middle')
b += arrow(520, 200, 520, 120, 'c3', '#f472b6', 8) + t(520, 216, 'image P′ (virtual)', 'sm', 'middle')
eye = (110, 70)
for dy in (-6, 6):
    ex, ey = eye[0], eye[1] + dy
    tt = (x0 - 520) / (ex - 520); my = 120 + tt * (ey - 120)
    b += line(200, 120, x0, my, 'c2') + arrow(x0, my, ex + 14, ey, 'c2', '#f59e0b', 7) + line(x0, my, 520, 120, 'c2', '4 4')
b += circle(eye[0], eye[1], 9, 'body') + t(eye[0], eye[1] - 16, 'eye', 'sm', 'middle')
b += line(200, 236, x0, 236, 'ax') + line(x0, 236, 520, 236, 'ax', '3 3') + t(280, 250, 's', 'ti', 'middle') + t(440, 250, '|s′| = s', 'ti', 'middle')
fig1 = fig(1, svg(640, 262, 'A plane mirror forming a virtual image the same distance behind it as the object is in front', b),
           'Rays from the object reflect off the mirror and enter the eye as if they came from a point behind it. No light really reaches that point, so the image is <b>virtual</b>. It is upright, the same size, and reversed front-to-back.')

# ---------- Figure 2: concave mirror ----------
b = t(20, 26, 'Concave mirror, object beyond C: real, inverted, reduced image', 'ti')
b += raysys(560, 110, 330, 60, mirror=True, W=720, lab_left=True)
b += t(30, 278, 'Rays: parallel → through F;  through F → parallel;  to the vertex → equal angles.', 'sm')
fig2 = fig(2, svg(720, 290, 'Principal-ray diagram for a concave mirror with the object beyond the centre of curvature', b),
           'Three principal rays locate the image of the arrow’s tip. A ray parallel to the axis reflects through the focal point F (halfway to the centre of curvature C); a ray through F reflects parallel; a ray to the centre of the mirror reflects symmetrically. They meet in front of the mirror, so the image is real and could be caught on a screen.')

# ---------- Figure 3: converging lens ----------
b = t(20, 26, 'Converging lens, object outside F: real, inverted image on the far side', 'ti')
b += raysys(300, 100, 170, 50, W=720)
b += t(30, 278, 'Rays: parallel → through F′;  through the centre → straight on;  through F → parallel.', 'sm')
fig3 = fig(3, svg(720, 290, 'Principal-ray diagram for a converging lens with the object outside the focal point, giving a real inverted image', b),
           'A thin converging lens. The three principal rays from the tip of the object meet on the far side to form a real, inverted image. Here s = 1.7f, so s′ = 2.4f and the image is 1.4 times the size of the object. This is how a projector or a camera works.')

# ---------- Figure 4: diverging lens and magnifier ----------
b = t(20, 26, 'Left: diverging lens.  Right: converging lens used as a magnifier (object inside F).', 'ti')
b += raysys(220, -90, 150, 60, W=360, lens_h=80)
b += raysys(560, 110, 60, 40, W=720, lens_h=80, xmin=380, lab_left=True)
b = b.replace('M 20.0 150.0 L', 'M 20.0 150.0 L')
fig4 = fig(4, svg(720, 290, 'Two ray diagrams: a diverging lens forming a small upright virtual image, and a converging lens with the object inside its focal length forming a large upright virtual image', b),
           'Both images here are virtual and upright, found by tracing the outgoing rays backward (dashed). A diverging lens always gives a smaller image on the same side as the object. A converging lens gives an enlarged virtual image when the object is inside the focal length: a magnifying glass.')

# ---------- Figure 5: microscope / telescope schematic ----------
b = t(20, 26, 'Compound microscope', 'ti')
b += line(20, AY, 700, AY, 'ax')
def lens(x, h, lab):
    return '<path class="fl" d="M %.1f %.1f Q %.1f %.1f %.1f %.1f Q %.1f %.1f %.1f %.1f Z"/>' % (x, AY - h, x + 12, AY, x, AY + h, x - 12, AY, x, AY - h) + line(x, AY - h, x, AY + h, 'c1') + t(x, AY + h + 16, lab, 'sm', 'middle')
xo1, xobj, xim, xe = 120, 60, 300, 370
b += lens(xo1, 40, 'objective, f₁') + lens(xe, 80, 'eyepiece, f₂')
b += circle(xo1 + 45, AY, 3, 'dt') + t(xo1 + 45, AY + 14, 'F₁′', 'sm', 'middle') + circle(xe - 80, AY, 3, 'dt') + t(xe - 80, AY - 8, 'F₂', 'sm', 'middle')
b += arrow(xobj, AY, xobj, AY - 10, 'arr', 'arrh', 5) + t(xobj, AY + 16, 'object', 'sm', 'middle')
b += arrow(xim, AY, xim, AY + 30, 'c2', '#f59e0b', 7) + t(xim - 6, AY + 46, 'real image I₁', 'sm', 'end')
b += line(xobj, AY - 10, xo1, AY - 10, 'c2') + line(xo1, AY - 10, xim, AY + 30, 'c2') + line(xobj, AY - 10, xim, AY + 30, 'c3')
b += line(xim, AY + 30, xe, AY + 30, 'c2') + line(xe, AY + 30, xe + 280, AY + 30 - 280 * 30 / 80, 'c2')
b += line(xim, AY + 30, xe + 280, AY + 30 - (xe + 280 - xim) * 30 / 70, 'c3')
b += circle(664, AY - 88, 9, 'body') + t(664, AY - 104, 'eye', 'sm', 'middle')
b += t(420, 210, 'M = m₁M₂ = (−s₁′/s₁)(25 cm / f₂)', 'ti')
b += t(420, 230, 'objective makes a real, enlarged image;', 'sm') + t(420, 246, 'eyepiece magnifies it like a magnifier.', 'sm')
fig5 = fig(5, svg(720, 262, 'A compound microscope: the objective forms an enlarged real image which the eyepiece views as a magnifier', b),
           'In a compound microscope the objective, of very short focal length, forms an enlarged real image just inside the focal point of the eyepiece, which then acts as a magnifier. The overall magnification is the product of the two. A refracting telescope uses the same two-lens layout, but with a long-focus objective for distant objects.')

# ---------- numbers ----------
def img(f, s):
    sp = 1 / (1 / f - 1 / s)
    return sp, -sp / s
s1, m1 = img(10.0, 30.0)
s2, m2 = img(-10.0, 30.0)
s3, m3 = img(20.0, 30.0)
s4, m4 = img(20.0, 10.0)
f5 = 1 / ((1.52 - 1) * (1 / 20.0 - 1 / -20.0))
# refraction at a spherical surface: fish in a bowl
na, nb, R6, s6 = 1.33, 1.00, -15.0, 10.0
sp6 = nb / ((nb - na) / R6 - na / s6); m6 = -(na * sp6) / (nb * s6)
# microscope
f1, f2, s1m = 0.50, 2.50, 0.52
s1p = 1 / (1 / f1 - 1 / s1m); mobj = -s1p / s1m; Mtot = mobj * 25 / f2
# telescope
Ftel = -100 / 2.0

html = f'''<h4>What this chapter is for</h4>
<p>Mirrors and lenses form images by bending rays with reflection and refraction. This chapter treats light as rays travelling in straight lines (geometric optics) and works out where images form, how large they are, and whether they are upright or inverted, real or virtual. One equation, used with a careful sign convention, covers plane and curved mirrors, single refracting surfaces and thin lenses. With it we can understand cameras, the human eye and its corrective lenses, magnifying glasses, microscopes and telescopes.</p>
<p>By the end you should be able to: locate images by principal-ray diagrams and by calculation; use the object–image relation and the magnification formula with correct signs; use the lensmaker’s equation; describe how a camera and the eye focus, and correct near- and farsightedness; and find the magnification of a magnifier, a microscope and a telescope.</p>

<h4>1. Images and the sign rules</h4>
<p>An <b>image</b> is where the rays from a point on an object meet again (a <b>real</b> image, which can be shown on a screen), or where they <i>appear</i> to come from when traced backward (a <b>virtual</b> image, which can only be seen by looking into the optics). We use these symbols:</p>
<ul>
<li><b>s</b>, object distance: positive when the object is on the side light comes from (always, in this chapter).</li>
<li><b>s′</b>, image distance: positive when the image is on the side the light <i>goes to</i> (in front of a mirror; beyond a lens). Positive s′ means a real image, negative a virtual one.</li>
<li><b>R</b>, radius of curvature: positive when the centre of curvature is on the outgoing side.</li>
<li><b>m = y′/y</b>, lateral magnification: positive for an upright image, negative for an inverted one.</li>
</ul>

<h4>2. Plane mirrors</h4>
<p>Light from a point P on an object reflects from a flat mirror according to θ<sub>r</sub> = θ<sub>a</sub>. All the reflected rays appear to come from a single point P′ behind the mirror, as far behind it as P is in front: s′ = −s. The image is virtual, upright and the same size (m = +1). It is reversed front-to-back, which is why your reflection raises its left hand when you raise your right.</p>
''' + fig1 + f'''

<h4>3. Spherical mirrors</h4>
<p>A <b>concave</b> mirror is part of a sphere seen from the inside. Rays parallel to the axis and close to it reflect through a single point, the <b>focal point</b> F, halfway between the mirror and the centre of curvature: f = R/2. For points near the axis (paraxial rays), every object point has a sharp image given by</p>
<div class="lb-eq">1/s + 1/s′ = 1/f &nbsp;&nbsp;&nbsp;&nbsp; m = −s′/s &nbsp;&nbsp;&nbsp;&nbsp; f = R/2</div>
<p>A <b>convex</b> mirror, curved the other way, makes parallel rays spread out as if from a focal point behind it; use the same equations with f negative. A convex mirror always gives a small, upright, virtual image, and shows a wide field of view: that is why shop security mirrors and car passenger-side mirrors are convex (“objects in mirror are closer than they appear”).</p>
<p><b>Principal rays</b> give a quick picture. From the top of the object, draw (1) a ray parallel to the axis, which reflects through F; (2) a ray through F, which reflects parallel to the axis; (3) a ray to the vertex, which reflects at an equal angle (or a ray through C, which returns along itself). Where the reflected rays cross, or appear to cross, is the image.</p>
''' + fig2 + f'''
<div class="lb-ex"><b>Example 1 · Concave and convex mirrors</b>An object stands 30 cm in front of (a) a concave mirror with f = 10 cm, (b) a convex mirror with f = −10 cm. Find each image.
<p>(a) 1/s′ = 1/10 − 1/30 = 2/30, s′ = <b>{s1:.0f} cm</b> (real, in front); m = −15/30 = <b>{m1:.2f}</b>: inverted, half size. (b) 1/s′ = −1/10 − 1/30 = −4/30, s′ = <b>{s2:.1f} cm</b> (virtual, behind); m = +7.5/30 = <b>+{m2:.2f}</b>: upright, a quarter size.</p></div>
<p>As an object approaches a concave mirror from far away, its real image moves out from F, grows, and goes off to infinity when the object reaches F. Inside F the image becomes virtual, upright and enlarged: the shaving or make-up mirror.</p>

<h4>4. Refraction at a spherical surface</h4>
<p>A single curved boundary between materials of index n<sub>a</sub> (incoming side) and n<sub>b</sub> also forms images. For paraxial rays:</p>
<div class="lb-eq">n<sub>a</sub>/s + n<sub>b</sub>/s′ = (n<sub>b</sub> − n<sub>a</sub>)/R &nbsp;&nbsp;&nbsp;&nbsp; m = −n<sub>a</sub>s′/(n<sub>b</sub>s)</div>
<p>For a flat surface (R → ∞) this gives s′ = −(n<sub>b</sub>/n<sub>a</sub>)s: the apparent depth of a pool, seen from above, is its real depth divided by 1.33.</p>
<div class="lb-ex"><b>Example 2 · A fish in a bowl</b>A fish is 10 cm from the front of a spherical bowl of radius 15 cm. Where does it appear to an observer outside? Ignore the thin glass.
<p>Light goes from water (n<sub>a</sub> = 1.33) into air (n<sub>b</sub> = 1.00). The centre of curvature is inside the bowl, on the incoming side, so R = −15 cm. 1.33/10 + 1.00/s′ = (1.00 − 1.33)/(−15) gives s′ = <b>{sp6:.1f} cm</b> (virtual, inside the bowl), and m = <b>{m6:.2f}</b>: the fish appears slightly closer to the front than it really is, and about {100 * (m6 - 1):.0f}% larger.</p></div>

<h4>5. Thin lenses</h4>
<p>A lens has two refracting surfaces. If it is thin compared with the distances involved, the two surfaces combine into one simple rule, the same as for mirrors:</p>
<div class="lb-eq">1/s + 1/s′ = 1/f &nbsp;&nbsp;&nbsp;&nbsp; m = −s′/s &nbsp;&nbsp;&nbsp;&nbsp; lensmaker: 1/f = (n − 1)(1/R₁ − 1/R₂)</div>
<p>A lens thicker in the middle is <b>converging</b> (f &gt; 0): it brings parallel rays to a real focus F′ on the far side. A lens thinner in the middle is <b>diverging</b> (f &lt; 0): parallel rays spread as if from F′ on the near side. A lens has the same focal length for light from either side. The principal rays for a lens are: (1) parallel to the axis, then through F′ (or away from it, for a diverging lens); (2) through the centre, undeviated; (3) through F (or toward it), then parallel.</p>
''' + fig3 + f'''
<div class="lb-ex"><b>Example 3 · A converging lens</b>A lens has f = 20 cm. Find the image of an object (a) 30 cm away, (b) 10 cm away.
<p>(a) 1/s′ = 1/20 − 1/30, s′ = <b>{s3:.0f} cm</b>, m = <b>{m3:.0f}</b>: real, inverted, twice as large, on the far side. (b) 1/s′ = 1/20 − 1/10, s′ = <b>{s4:.0f} cm</b>, m = <b>+{m4:.0f}</b>: virtual, upright, twice as large, on the same side as the object.</p></div>
<div class="lb-ex"><b>Example 4 · Lensmaker’s equation</b>A double-convex glass lens (n = 1.52) has both surfaces of radius 20 cm. Find f.
<p>Light enters the first surface, whose centre is on the far side: R₁ = +20 cm. The second surface’s centre is on the near side: R₂ = −20 cm. 1/f = 0.52(1/20 + 1/20) = 0.052 cm<sup>−1</sup>, f = <b>{f5:.1f} cm</b>. In water the factor (n − 1) would be replaced by (1.52/1.33 − 1), giving a focal length about 3.6 times longer.</p></div>
''' + fig4 + f'''

<h4>6. Cameras and the eye</h4>
<p>A <b>camera</b> uses a converging lens to form a real, inverted image on a sensor. To focus on near or far objects, the lens moves to change s′. The amount of light is set by the <b>f-number</b>, f/D (focal length over aperture diameter): each step of √2 in f-number halves the light. A long-focus (telephoto) lens gives a large image of a distant object; a short-focus (wide-angle) lens takes in a wide view.</p>
<p>The <b>eye</b> is also a camera. Most of the refraction happens at the curved cornea; the lens behind it fine-tunes the focus by changing shape (accommodation), so that the image always lands on the retina, about 2 cm behind. A normal eye can focus from infinity (its <b>far point</b>) down to about 25 cm (its <b>near point</b>, which recedes with age). Optometrists describe lenses by their <b>power</b> 1/f in <b>diopters</b> (1 D = 1 m<sup>−1</sup>).</p>
<ul>
<li><b>Nearsighted</b> (myopic) eye: too strongly converging; distant objects focus in front of the retina and the far point is closer than infinity. Correct with a <i>diverging</i> lens that makes distant objects appear at the far point.</li>
<li><b>Farsighted</b> (hyperopic) eye: not converging enough; the near point is farther than 25 cm. Correct with a <i>converging</i> lens that makes objects at 25 cm appear at the near point.</li>
</ul>
<div class="lb-ex"><b>Example 5 · Glasses</b>(a) A nearsighted person’s far point is 50 cm. What lens lets them see distant objects? (b) A farsighted person’s near point is 100 cm. What lens lets them read at 25 cm? (Ignore the eye–lens distance.)
<p>(a) Distant object (s = ∞) must have its image at s′ = −50 cm: 1/f = 0 + 1/(−50), f = <b>−50 cm</b>, power <b>−2.0 D</b>. (b) Object at 25 cm, image at −100 cm: 1/f = 1/25 − 1/100 = 3/100, f = <b>+33 cm</b>, power <b>+3.0 D</b>.</p></div>

<h4>7. The magnifier</h4>
<p>How big an object looks depends on the angle it covers at the eye. Bringing it closer makes the angle bigger, but the eye cannot focus closer than its near point, 25 cm. A converging lens held close to the eye, with the object just inside its focal point, makes a virtual image far away that the relaxed eye can see comfortably, while the object itself is much closer than 25 cm. The <b>angular magnification</b>, compared with the object viewed at 25 cm with the naked eye, is</p>
<div class="lb-eq">M = θ′/θ = (25 cm)/f &nbsp;&nbsp;&nbsp;&nbsp; (image at infinity)</div>
<p>A 5 cm magnifier gives M = 5. Simple magnifiers are limited to about 4 to 10 times before lens defects (aberrations) spoil the image.</p>

<h4>8. Microscopes and telescopes</h4>
<p>A <b>compound microscope</b> uses two converging lenses. The <b>objective</b>, of very short focal length, is placed just beyond the object, so it forms an enlarged real image. The <b>eyepiece</b> acts as a magnifier to view that image. The total magnification is the product,</p>
<div class="lb-eq">M = m₁M₂ = (−s₁′/s₁)(25 cm/f₂)</div>
''' + fig5 + f'''
<div class="lb-ex"><b>Example 6 · A microscope</b>An objective of focal length {f1:.2f} cm forms an image of an object placed {s1m:.2f} cm from it, and the eyepiece has f₂ = {f2:.1f} cm. Find the objective’s image distance and magnification, and the overall magnification.
<p>1/s₁′ = 1/{f1:.2f} − 1/{s1m:.2f}, s₁′ = <b>{s1p:.1f} cm</b>; m₁ = −{s1p:.1f}/{s1m:.2f} = <b>{mobj:.0f}</b>. M₂ = 25/{f2:.1f} = 10. M = <b>{Mtot:.0f}</b> (the minus sign means the final image is inverted).</p></div>
<p>A <b>refracting telescope</b> looks at objects so far away that they are effectively at infinity. Its objective has a <i>long</i> focal length f₁ and forms a real image at its focal point; the eyepiece, focal length f₂, views that image as a magnifier. The lenses are separated by f₁ + f₂ and the angular magnification is</p>
<div class="lb-eq">M = −f₁/f₂</div>
<p>For example, a 100 cm objective with a 2.0 cm eyepiece gives M = <b>{Ftel:.0f}</b>. Large astronomical telescopes use a concave mirror instead of an objective lens (a <b>reflecting telescope</b>): a mirror has no dispersion, and can be supported from behind and made many metres across. A wider objective also gathers more light and, as Chapter 36 will show, resolves finer detail.</p>

<h4>Common mistakes</h4>
<ul>
<li><b>Sign errors.</b> Real images have positive s′; virtual ones negative. Diverging lenses and convex mirrors have negative f. Decide signs before you substitute.</li>
<li><b>Using f = R for a mirror.</b> f = R/2.</li>
<li><b>Reading 1/s′ as s′.</b> Invert at the end.</li>
<li><b>Drawing a ray through F for a diverging lens as if it converged.</b> For a diverging lens, a parallel ray leaves as if it came <i>from</i> F′ on the near side.</li>
<li><b>Correcting nearsightedness with a converging lens.</b> A nearsighted eye already converges too much; it needs a diverging lens.</li>
</ul>

<h4>Check yourself</h4>
<ul>
<li>Where must you put an object in front of a concave mirror to get an image the same size, inverted? (At C, s = 2f.)</li>
<li>Can a diverging lens ever form a real image of a real object? Why not?</li>
<li>A lens produces an image with m = −3 on a screen 60 cm from the lens. Where is the object, and what is f? (20 cm; 15 cm.)</li>
<li>Why does a magnifier with a shorter focal length magnify more?</li>
<li>A telescope has M = −40 and an objective of focal length 120 cm. What is the eyepiece focal length? (3.0 cm.)</li>
</ul>

<h4>Summary</h4>
<ul>
<li>Signs: s positive on the incoming side; s′ positive (real) on the outgoing side; R positive with centre on the outgoing side; m positive when upright.</li>
<li>Plane mirror: s′ = −s, m = +1. Spherical mirror: 1/s + 1/s′ = 1/f, f = R/2, m = −s′/s; concave f &gt; 0, convex f &lt; 0.</li>
<li>Spherical surface: n<sub>a</sub>/s + n<sub>b</sub>/s′ = (n<sub>b</sub> − n<sub>a</sub>)/R.</li>
<li>Thin lens: 1/s + 1/s′ = 1/f, m = −s′/s; lensmaker 1/f = (n − 1)(1/R₁ − 1/R₂). Principal rays: parallel → F′, centre → straight, F → parallel.</li>
<li>Eye: near point 25 cm; myopia → diverging lens, hyperopia → converging; power in diopters = 1/f (m).</li>
<li>Magnifier M = 25 cm/f. Microscope M = m₁M₂. Telescope M = −f₁/f₂.</li>
</ul>
'''
open('geo.html', 'w', encoding='utf-8').write(html)
import re
print('geo.html', len(re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', html, flags=re.S).split()), 'words (rough)')
