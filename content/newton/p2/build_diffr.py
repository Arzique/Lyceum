# builds diffr.html: full chapter notes for Newton Physics 2, Ch 36 (single slit, intensity, multiple slits, gratings, X-ray diffraction, circular apertures and resolution). Run from this folder.
from figs import *
import math

def sinc2(b):
    return 1.0 if abs(b) < 1e-9 else (math.sin(b) / b) ** 2

# ---------- Figure 1: single slit ----------
b = t(20, 26, 'Single-slit diffraction: pairing up the wavelets', 'ti')
b += rect(120, 40, 10, 80, 'body', 0) + rect(120, 200, 10, 80, 'body', 0)
for x in (50, 70, 90, 110):
    b += line(x, 50, x, 270, 'c1')
b += t(40, 290, 'plane wave', 'sm')
# wavelet sources across the slit
ys = [124 + i * 12.8 for i in range(7)]
for y in ys:
    b += circle(132, y, 2.5, 'dt2')
th = math.radians(18)
for y in (124, 162.4, 200):
    b += line(132, y, 132 + 300 * math.cos(th), y - 300 * math.sin(th), 'c2')
b += line(132, 124, 132 + 76 * math.sin(th) * math.cos(th), 124 + 76 * math.sin(th) ** 2, 'gr')
b += line(132, 120, 132, 204, 'ax') + t(136, 184, 'a', 'ti')
b += line(132, 162, 300, 162, 'ax', '4 4')
b += '<path class="c3" d="M 222 162 A 90 90 0 0 0 %.1f %.1f"/>' % (132 + 90 * math.cos(th), 162 - 90 * math.sin(th)) + t(228, 152, 'θ', 'ti')
b += t(340, 210, 'Split the slit into a top half and a bottom half.', 'sm')
b += t(340, 226, 'Each wavelet in the top half pairs with one a/2 below it.', 'sm')
b += t(340, 242, 'If their path difference (a/2) sin θ = λ/2, every pair cancels:', 'sm')
b += t(340, 262, 'first dark fringe at  a sin θ = λ', 'ti')
b += t(340, 282, 'In general, dark fringes at  a sin θ = mλ  (m = ±1, ±2, …)', 'sm')
fig1 = fig(1, svg(760, 296, 'A plane wave passing a single slit of width a, with wavelets from points across the slit travelling at angle theta', b),
           'Huygens’s principle applied to a slit: every point across the opening sends out wavelets. In a direction θ, the wavelets from the two halves of the slit can be paired so that each pair is half a wavelength out of step. Then they all cancel, and the screen is dark there.')

# ---------- Figure 2: single-slit intensity ----------
b = t(20, 26, 'Single-slit intensity pattern', 'ti')
ox, oy, w, h = 60, 50, 620, 190
b += line(ox, oy + h, ox + w, oy + h, 'ax') + line(ox + w / 2, oy, ox + w / 2, oy + h, 'ax', '3 3')
X = lambda u: ox + w / 2 + u * w / (2 * 3.5)
b += curve(lambda u: sinc2(math.pi * u), -3.5, 3.5, X, lambda v: oy + h - v * 170, 400, 'c1')
for m in (-3, -2, -1, 1, 2, 3):
    b += t(X(m), oy + h + 16, str(m).replace('-', '−'), 'sm', 'middle')
b += t(ox + w, oy + h + 34, 'a sin θ / λ', 'sm', 'end')
b += t(X(1.55), oy + h - 26, '4.5%', 'sm', 'middle') + t(X(2.5), oy + h - 16, '1.6%', 'sm', 'middle')
b += t(X(0) + 8, oy + 10, 'I₀', 'sm') + t(X(1.6), oy + 40, 'I = I₀ [sin(β/2)/(β/2)]²', 'sm') + t(X(1.6), oy + 56, 'β = (2πa/λ) sin θ', 'sm')
b += line(X(-1), oy + h - 4, X(1), oy + h - 4, 'c2') + t(X(-2.2), oy + h - 50, 'central maximum (orange bar):', 'sm', 'middle') + t(X(-2.2), oy + h - 36, 'twice as wide as the others', 'sm', 'middle')
fig2 = fig(2, svg(740, 278, 'A graph of single-slit diffraction intensity, with a tall central maximum and much weaker side maxima', b),
           'Most of the light goes into the central maximum, which is twice as wide as the others. The side maxima fall off quickly: the first is only 4.5% of the centre. A narrower slit spreads the whole pattern out.')

# ---------- Figure 3: multiple slits ----------
b = t(20, 26, 'More slits, same spacing: sharper principal maxima', 'ti')
def multi(oy, N, lab):
    s = ''
    ox, w, h = 60, 620, 90
    X = lambda u: ox + w / 2 + u * w / (2 * 2.6)
    def I(u):
        ph = 2 * math.pi * u
        num = math.sin(N * ph / 2); den = math.sin(ph / 2)
        r = N * N if abs(den) < 1e-6 else (num / den) ** 2
        return r / (N * N) * sinc2(math.pi * u / 4)
    s += line(ox, oy + h, ox + w, oy + h, 'ax')
    s += curve(I, -2.6, 2.6, X, lambda v: oy + h - v * 80, 900, 'c1')
    s += t(ox + 4, oy + 12, lab, 'sm')
    return s
b += multi(40, 2, 'N = 2')
b += multi(150, 8, 'N = 8')
for m in (-2, -1, 0, 1, 2):
    b += t(60 + 310 + m * 620 / 5.2, 262, ('m = %d' % m).replace('-', '−'), 'sm', 'middle')
b += t(60, 282, 'Principal maxima stay at d sin θ = mλ; their width shrinks roughly as 1/N. (Outer peaks fade because each slit also diffracts.)', 'sm')
fig3 = fig(3, svg(740, 292, 'Intensity patterns for 2 and 8 slits with the same spacing, showing much narrower peaks for 8 slits', b),
           'With N slits the bright fringes stay at d sin θ = mλ, but they become much narrower and brighter (peak intensity grows as N²), with N − 2 tiny secondary maxima between them. A diffraction grating, with thousands of slits, turns them into very sharp lines.')

# ---------- Figure 4: grating spectrum ----------
b = t(20, 26, 'A diffraction grating spreads light into spectra', 'ti')
b += rect(80, 50, 8, 200, 'body', 0)
for y in range(56, 250, 6):
    b += line(80, y, 88, y, 'gr')
b += arrow(20, 150, 76, 150, 'ax', '#cbd5e1', 7) + t(20, 142, 'white light', 'sm')
b += line(88, 150, 640, 150, 'ax') + t(646, 154, 'm = 0 (all colours)', 'sm')
cols = [('#a855f7', 400), ('#3b82f6', 470), ('#22c55e', 530), ('#eab308', 580), ('#ef4444', 680)]
d = 1667
for m in (1, 2):
    for col, lam in cols:
        s_ = m * lam / d
        if s_ < 1:
            a = math.asin(s_)
            for sg in (1, -1):
                Lr = min(520, 100 / (math.sin(a) * 0.55)); ex, ey = 88 + Lr * math.cos(a), 150 - sg * Lr * math.sin(a) * 0.55
                b += '<line x1="88" y1="150" x2="%.1f" y2="%.1f" style="stroke:%s;stroke-width:1.6"/>' % (ex, ey, col)
b += t(620, 80, 'm = 1', 'sm') + t(262, 42, 'm = 2', 'sm') + t(620, 228, 'm = −1', 'sm')
b += t(110, 276, 'd sin θ = mλ: red (long λ) is bent most. Here d = 1.67 μm (600 lines/mm).', 'sm')
fig4 = fig(4, svg(760, 286, 'White light hitting a diffraction grating and leaving as a central white beam plus first- and second-order spectra on each side', b),
           'A grating sends each wavelength to its own angle, d sin θ = mλ. Unlike a prism, it bends red <i>more</i> than violet, and it gives a series of spectra (orders) on both sides. Higher orders are more spread out and can overlap. (Vertical scale squeezed for clarity.)')

# ---------- Figure 5: Rayleigh criterion ----------
b = t(20, 26, 'Resolving two point sources (Rayleigh’s criterion)', 'ti')
def airy(u):
    if abs(u) < 1e-6:
        return 1
    # J1 approximation via series for moderate u
    x = u
    s, term, k = 0, x / 2, 0
    while k < 40:
        s += term
        k += 1
        term *= -(x / 2) ** 2 / (k * (k + 1))
    return (2 * s / x) ** 2
def pane(ox, sep, lab):
    s = ''
    w, h, oy = 210, 150, 60
    X = lambda u: ox + w / 2 + u * w / 20
    s += line(ox, oy + h, ox + w, oy + h, 'ax')
    s += curve(lambda u: airy(u + sep / 2), -10, 10, X, lambda v: oy + h - v * 78, 300, 'c2')
    s += curve(lambda u: airy(u - sep / 2), -10, 10, X, lambda v: oy + h - v * 78, 300, 'c3')
    s += curve(lambda u: airy(u + sep / 2) + airy(u - sep / 2), -10, 10, X, lambda v: oy + h - v * 78, 300, 'c1')
    s += t(ox + w / 2, oy + h + 22, lab, 'sm', 'middle')
    return s
b += pane(30, 7.5, 'well resolved') + pane(270, 3.83, 'just resolved (θ = 1.22λ/D)') + pane(510, 1.8, 'not resolved')
b += t(30, 268, 'Orange and pink: each source alone. Teal: what you see, their sum. Just resolved means one centre sits on the other’s first dark ring.', 'sm')
fig5 = fig(5, svg(760, 280, 'Combined diffraction patterns of two point sources at three separations: well resolved, just resolved, and merged', b),
           'A circular lens of diameter D turns each point of light into a small disc with faint rings (the Airy pattern). Two points can just be told apart when the centre of one disc falls on the first dark ring of the other. Bigger apertures and shorter wavelengths resolve finer detail.')

# ---------- numbers ----------
a1, lam1, R1 = 0.10e-3, 600e-9, 2.0
y1 = R1 * lam1 / a1
b2 = math.pi; I2 = sinc2(b2 / 2)
d3 = 1e-3 / 600; lam3 = 589e-9
th31 = math.degrees(math.asin(lam3 / d3)); th32 = math.degrees(math.asin(2 * lam3 / d3)); mmax = int(d3 / lam3)
Rp = 589.0 / 0.59
d4, lam4 = 0.282e-9, 0.154e-9
th4 = math.degrees(math.asin(lam4 / (2 * d4)))
D5, lam5 = 2.5e-3, 550e-9; th5 = 1.22 * lam5 / D5; dist5 = 1.2 / th5
th6 = 1.22 * lam5 / 2.4

html = f'''<h4>What this chapter is for</h4>
<p>Sound bends round corners, and so does every other wave. When light passes an edge or through a small opening, it spreads into the region that ray optics says should be in shadow, and it forms bands of light and dark. This is <b>diffraction</b>. It is not a different effect from interference: it is the interference of the many wavelets that come from different parts of one opening. Diffraction sets the ultimate sharpness of every lens and telescope, and it gives us two of science’s most precise tools, the diffraction grating, which measures wavelengths and analyses starlight, and X-ray diffraction, which reveals how atoms are arranged in crystals and molecules.</p>
<p>By the end you should be able to: find the dark fringes and the intensity in a single-slit pattern; describe how many slits sharpen the pattern; use the grating equation and resolving power; apply Bragg’s law to X-ray diffraction; and use Rayleigh’s criterion to find the smallest angle a circular aperture can resolve.</p>

<h4>1. Fresnel and Fraunhofer diffraction</h4>
<p>According to Huygens’s principle, every point of a wave front acts as a source of wavelets. When a wave front is partly blocked, the wavelets from the unblocked part interfere with each other, and the result is the diffraction pattern. If the screen is close to the opening, the analysis is complicated (<b>Fresnel</b> diffraction). If the screen is far away, or a lens brings parallel rays to a focus, all the rays to a given point are parallel, and the analysis is simple (<b>Fraunhofer</b> diffraction). We treat only the Fraunhofer case. Diffraction is noticeable when the opening is not many times bigger than the wavelength: a doorway diffracts sound (λ ≈ 1 m) strongly but light (λ ≈ 0.5 μm) hardly at all.</p>

<h4>2. Diffraction from a single slit</h4>
<p>Let plane light waves of wavelength λ fall on a long, narrow slit of width a. Straight ahead (θ = 0), all the wavelets travel the same distance and add up: a bright central maximum. At an angle θ, wavelets from different parts of the slit have different path lengths. Divide the slit into a top half and a bottom half. For every wavelet in the top half there is one in the bottom half a distance a/2 below it, whose path is longer by (a/2) sin θ. If that difference is λ/2, every pair cancels and the screen is dark. Dividing the slit into 4, 6, … parts gives the other dark fringes:</p>
<div class="lb-eq">dark fringes: a sin θ = mλ &nbsp;&nbsp;&nbsp;&nbsp; m = ±1, ±2, ±3, … &nbsp; (not m = 0)</div>
<p>For small angles the dark fringes are at y<sub>m</sub> = Rmλ/a on a screen at distance R. The central bright fringe extends from the first dark fringe on one side to the first on the other, so it is <b>twice as wide</b> as each of the others. The narrower the slit, the wider the spread: squeezing a wave through a smaller opening spreads it more.</p>
''' + fig1 + f'''
<div class="lb-ex"><b>Example 1 · Width of the central maximum</b>Light of wavelength {lam1 * 1e9:.0f} nm passes a slit {a1 * 1e3:.2f} mm wide onto a screen {R1:.1f} m away. How wide is the central bright fringe?
<p>First dark fringe: sin θ = λ/a = {lam1 / a1:.4f}, so y₁ = Rλ/a = ({R1:.1f})({lam1 / a1:.4f}) = {y1 * 1e3:.0f} mm. The central maximum runs from −{y1 * 1e3:.0f} mm to +{y1 * 1e3:.0f} mm: <b>{2 * y1 * 1e3:.0f} mm</b> wide, two hundred and forty times the width of the slit.</p></div>

<h4>3. Intensity in the single-slit pattern</h4>
<p>Adding up the wavelets with phasors gives the whole intensity curve. Divide the slit into many small strips; their phasors form a chain of tiny arrows, each turned a little from the last, which curls into an arc. The total phase difference between the top and bottom edges of the slit is β = (2πa/λ) sin θ, and the length of the chord across the arc gives the amplitude. The result is</p>
<div class="lb-eq">I = I₀ [sin(β/2)/(β/2)]² &nbsp;&nbsp;&nbsp;&nbsp; β = (2πa/λ) sin θ</div>
<p>The intensity is zero whenever β/2 = mπ, which is the dark-fringe condition again. Between the zeros lie the side maxima, at roughly β/2 = (m + ½)π, with intensities of only about 4.5%, 1.6%, 0.8%, … of the central peak. Almost all the light (about 90%) goes into the central maximum.</p>
''' + fig2 + f'''
<div class="lb-ex"><b>Example 2 · Halfway to the first dark fringe</b>In a single-slit pattern, what is the intensity at the angle where a sin θ = λ/2 (about halfway from the centre to the first dark fringe)?
<p>β = (2π/λ)(λ/2) = π, so β/2 = π/2 and I/I₀ = [sin(π/2)/(π/2)]² = (2/π)² = <b>{I2:.3f}</b>. A straight-line fall from centre to dark fringe would give 0.5, so the real curve drops a little faster: the light is concentrated toward the centre.</p></div>

<h4>4. Multiple slits</h4>
<p>Now take N slits, each of width a, with centres a distance d apart. Two effects combine. Each slit on its own diffracts, giving the single-slit envelope. And the waves from different slits interfere, exactly as in Chapter 35, giving bright fringes where d sin θ = mλ. The pattern is the interference pattern multiplied by the diffraction envelope. With two slits, this is why real double-slit fringes fade toward the sides; if a bright fringe falls exactly on a dark fringe of the envelope, it is missing altogether.</p>
<p>As N increases, the principal maxima stay at d sin θ = mλ, but each becomes narrower, with peak intensity proportional to N², and N − 2 tiny secondary maxima appear between each pair. The reason is that with many slits, even a small step away from the exact angle puts the phasors from the different slits into a nearly closed loop, so they cancel almost completely.</p>
''' + fig3 + f'''

<h4>5. The diffraction grating</h4>
<p>A <b>diffraction grating</b> is an array of a very large number of parallel slits or grooves, often several hundred per millimetre. Transmission gratings are clear plates with opaque lines; reflection gratings are mirrors with fine grooves (the colours on a CD or DVD come from its closely spaced tracks). The principal maxima are extremely sharp lines at</p>
<div class="lb-eq">d sin θ = mλ &nbsp;&nbsp;&nbsp;&nbsp; m = 0, ±1, ±2, … &nbsp;&nbsp; (d = 1/(lines per metre))</div>
<p>Each wavelength appears at its own angle, so white light spreads into a spectrum in each order. A grating <b>spectrometer</b> measures those angles to find wavelengths, the main tool for identifying elements by the light they emit, from a lab flame to a distant star. The ability to separate two close wavelengths λ and λ + Δλ is the <b>resolving power</b>, R = λ/Δλ = Nm: more illuminated lines and higher orders resolve finer differences.</p>
''' + fig4 + f'''
<div class="lb-ex"><b>Example 3 · A grating spectrometer</b>A grating has 600 lines/mm. Find the angles of the first and second orders for sodium light (589 nm), and the highest order visible. How many lines must be illuminated to resolve the sodium doublet (589.00 and 589.59 nm) in first order?
<p>d = 1/600 mm = {d3 * 1e6:.3f} μm. First order: sin θ = λ/d = {lam3 / d3:.3f}, θ = <b>{th31:.1f}°</b>. Second: sin θ = {2 * lam3 / d3:.3f}, θ = <b>{th32:.1f}°</b>. Third would need sin θ = {3 * lam3 / d3:.2f} &gt; 1, so the highest order is <b>m = {mmax}</b>. Resolving power needed: R = 589/0.59 ≈ {Rp:.0f}, so N = R/m ≈ <b>1000 lines</b>, under 2 mm of this grating.</p></div>

<h4>6. X-ray diffraction</h4>
<p>X-rays have wavelengths around 0.1 nm, far too short for a ruled grating, but about the same as the spacing of atoms in a crystal. A crystal acts as a three-dimensional grating. The easiest way to see the result is to think of the atoms as lying in parallel planes a distance d apart. X-rays reflect weakly from each plane, and the reflections from successive planes reinforce when the extra path, 2d sin θ, is a whole number of wavelengths:</p>
<div class="lb-eq">Bragg’s law: 2d sin θ = mλ &nbsp;&nbsp;&nbsp;&nbsp; (θ measured from the planes, not from the normal)</div>
<p>Measuring the angles of strong reflections gives the spacings of the planes and so the arrangement of the atoms. This method revealed the structures of salt, diamond and metals, and later the double helix of DNA and the shapes of thousands of proteins.</p>
<div class="lb-ex"><b>Example 4 · Bragg reflection</b>X-rays of wavelength 0.154 nm reflect from planes in a sodium chloride crystal spaced 0.282 nm apart. Find the angle of the first-order reflection.
<p>sin θ = mλ/(2d) = 0.154/(2 × 0.282) = {lam4 / (2 * d4):.3f}, θ = <b>{th4:.1f}°</b> from the planes (the beam is deflected through 2θ = {2 * th4:.1f}°).</p></div>

<h4>7. Circular apertures and resolving power</h4>
<p>Lenses, mirrors and the pupil of the eye are circular openings, and they diffract too. A distant point of light is imaged not as a point but as a small bright disc surrounded by faint rings, the <b>Airy pattern</b>. Its first dark ring is at</p>
<div class="lb-eq">sin θ₁ = 1.22 λ/D</div>
<p>where D is the aperture diameter (the 1.22 comes from the circular shape). Two point sources whose images overlap too much blur into one. By <b>Rayleigh’s criterion</b>, they are just resolved when the centre of one Airy disc falls on the first dark ring of the other, so the smallest resolvable angle is θ<sub>res</sub> ≈ 1.22λ/D. No lens, however perfectly made, can beat this limit: to see finer detail, use a bigger aperture or a shorter wavelength. That is why astronomers build ever larger telescopes, why radio telescopes are hundreds of metres across or linked across continents, and why electron microscopes (with wavelengths far shorter than light, Chapter 39) can image single atoms.</p>
''' + fig5 + f'''
<div class="lb-ex"><b>Example 5 · The eye and a space telescope</b>(a) A pupil 2.5 mm across views 550 nm light. What is the smallest resolvable angle, and at what distance could car headlights 1.2 m apart just be resolved? (b) Repeat the angle for a 2.4 m telescope mirror.
<p>(a) θ = 1.22(550 × 10<sup>−9</sup>)/(2.5 × 10<sup>−3</sup>) = <b>{th5:.2e} rad</b> (about 1 arc-minute). Distance: 1.2/θ = <b>{dist5 / 1000:.1f} km</b>. (In practice the eye does a little worse.) (b) θ = 1.22(550 × 10<sup>−9</sup>)/2.4 = <b>{th6:.1e} rad</b>, a thousand times finer, which is why a space telescope can separate stars that look single to the eye.</p></div>

<h4>Common mistakes</h4>
<ul>
<li><b>Mixing up the slit formulas.</b> a sin θ = mλ gives <i>dark</i> fringes for a single slit (width a); d sin θ = mλ gives <i>bright</i> fringes for slits with spacing d.</li>
<li><b>Including m = 0 as a single-slit dark fringe.</b> θ = 0 is the bright centre.</li>
<li><b>Forgetting to convert lines per mm to d in metres.</b> 600 lines/mm means d = 1.67 × 10<sup>−6</sup> m.</li>
<li><b>Measuring the Bragg angle from the normal.</b> In 2d sin θ = mλ, θ is measured from the planes.</li>
<li><b>Dropping the 1.22</b> for a circular aperture.</li>
</ul>

<h4>Check yourself</h4>
<ul>
<li>A slit is made narrower. Does the central maximum get wider or narrower? Brighter or dimmer?</li>
<li>Why does a grating with more lines give sharper spectral lines, even with the same spacing?</li>
<li>In which order and colour is the deflection angle of a grating largest: first-order violet or second-order red?</li>
<li>Why are X-rays, and not visible light, used to study crystal structure?</li>
<li>Would a telescope resolve better with blue light or red light? (Blue.)</li>
</ul>

<h4>Summary</h4>
<ul>
<li>Diffraction is interference of wavelets from one opening; it matters when the opening is not much larger than λ. Fraunhofer: screen far away.</li>
<li>Single slit: dark at a sin θ = mλ (m ≠ 0); central maximum twice as wide; I = I₀[sin(β/2)/(β/2)]², β = (2πa/λ) sin θ.</li>
<li>N slits: bright at d sin θ = mλ, peaks ∝ N² and narrower as N grows; multiplied by the single-slit envelope.</li>
<li>Grating: d sin θ = mλ; resolving power R = λ/Δλ = Nm.</li>
<li>X-rays: Bragg 2d sin θ = mλ, θ from the planes.</li>
<li>Circular aperture: first dark ring sin θ₁ = 1.22λ/D; Rayleigh limit θ<sub>res</sub> ≈ 1.22λ/D.</li>
</ul>
'''
open('diffr.html', 'w', encoding='utf-8').write(html)
import re
print('diffr.html', len(re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', html, flags=re.S).split()), 'words (rough)')
