# builds interf.html: full chapter notes for Newton Physics 2, Ch 35 (coherent sources, two-source interference, intensity, thin films, Michelson interferometer). Run from this folder.
from figs import *
import math

# ---------- Figure 1: constructive and destructive ----------
b = t(20, 26, 'Adding two waves of the same frequency', 'ti')
def panel(ox, shift, title, res):
    s = ''
    X = lambda u: ox + u / (4 * math.pi) * 300
    for k, (yy, f) in enumerate(((70, lambda u: math.sin(u)), (130, lambda u: math.sin(u + shift)), (210, lambda u: math.sin(u) + math.sin(u + shift)))):
        s += line(ox, yy, ox + 300, yy, 'gr')
        s += curve(f, 0, 4 * math.pi, X, lambda v, yy=yy: yy - v * 22, 120, 'c1' if k < 2 else 'c2')
    s += t(ox + 150, 100, '+', 'ti', 'middle') + t(ox + 150, 170, '=', 'ti', 'middle')
    s += t(ox + 150, 266, title, 'ti', 'middle') + t(ox + 150, 282, res, 'sm', 'middle')
    return s
b += panel(40, 0, 'In phase: constructive', 'path difference 0, λ, 2λ, … : amplitude doubles')
b += panel(400, math.pi, 'Half a cycle apart: destructive', 'path difference λ/2, 3λ/2, … : they cancel')
fig1 = fig(1, svg(740, 292, 'Two waves in phase adding to double amplitude, and two waves half a cycle apart cancelling', b),
           'Superposition. Waves that arrive in step reinforce; waves that arrive half a cycle out of step cancel. For two coherent sources in phase, what decides which happens at a point is the <b>path difference</b> r₂ − r₁ in wavelengths.')

# ---------- Figure 2: double slit geometry ----------
b = t(20, 26, 'Young’s double-slit experiment', 'ti')
b += rect(140, 40, 8, 84, 'body', 0) + rect(140, 136, 8, 28, 'body', 0) + rect(140, 176, 8, 84, 'body', 0)
for y in range(50, 260, 22):
    b += line(60, y, 120, y, 'gr') if False else ''
for x in (52, 72, 92, 112):
    b += line(x, 60, x, 240, 'c1')
b += t(50, 256, 'plane waves', 'sm')
S1, S2 = (148, 130), (148, 170)
b += t(160, 124, 'S₁', 'sm') + t(160, 184, 'S₂', 'sm')
b += line(150, 130, 150, 170, 'ax') + t(132, 154, 'd', 'ti', 'end')
P = (620, 60)
b += line(620, 30, 620, 270, 'ax') + t(626, 274, 'screen', 'sm')
b += line(S1[0], S1[1], P[0], P[1], 'c2') + line(S2[0], S2[1], P[0], P[1], 'c2') + circle(P[0], P[1], 4, 'dt2') + t(P[0] + 8, P[1] + 4, 'P', 'ti')
b += line(150, 150, 620, 150, 'ax', '4 4') + line(150, 150, P[0], P[1] + 90 * (0), 'gr')
th = math.atan2(150 - P[1], P[0] - 150)
b += line(150, 150, 620, 150 - (620 - 150) * math.tan(th), 'ax', '2 3')
b += '<path class="c3" d="M %.1f %.1f A 70 70 0 0 0 %.1f %.1f"/>' % (220, 150, 150 + 70 * math.cos(th), 150 - 70 * math.sin(th)) + t(226, 140, 'θ', 'ti')
# path difference triangle
fx = S2[0] + 40 * math.sin(th); fy = S2[1] - 40 * math.cos(th) + 0
foot = (S1[0] + (S2[1] - S1[1]) * math.sin(th) * math.cos(th), S1[1] + (S2[1] - S1[1]) * math.sin(th) ** 2)
b += line(620, 150, 640, 150, 'ax') + t(646, 154, 'y = 0 (central bright fringe)', 'sm')
b += line(600, 60, 600, 150, 'ax') + t(592, 108, 'y', 'ti', 'end')
b += line(150, 236, 620, 236, 'ax') + t(385, 252, 'R (much larger than d)', 'sm', 'middle')
b += t(250, 60, 'path difference r₂ − r₁ = d sin θ', 'sm')
fig2 = fig(2, svg(820, 280, 'Two narrow slits a distance d apart illuminated by plane waves, with rays to a point P on a distant screen at angle theta', b),
           'Light from one source passes two narrow slits, which then act as two coherent sources in phase. When the screen is far away, the rays to P are almost parallel, and the ray from S₂ travels farther by d sin θ. Bright fringes appear where d sin θ = mλ.')

# ---------- Figure 3: intensity ----------
b = t(20, 26, 'Two-slit intensity pattern', 'ti')
ox, oy, w, h = 60, 50, 620, 180
b += line(ox, oy + h, ox + w, oy + h, 'ax') + line(ox + w / 2, oy, ox + w / 2, oy + h, 'ax', '3 3')
X = lambda u: ox + w / 2 + u * w / (2 * 3.3)
b += curve(lambda u: math.cos(math.pi * u) ** 2, -3.3, 3.3, X, lambda v: oy + h - v * 160, 300, 'c1')
for m in range(-3, 4):
    b += t(X(m), oy + h + 16, 'm = %d' % m if m == 0 else str(m).replace('-', '−'), 'sm', 'middle')
b += t(ox + w, oy + h + 34, 'd sin θ / λ', 'sm', 'end')
b += t(X(0) + 6, oy + 6, 'I₀', 'sm') + t(X(1.5), oy + h - 166, 'I = I₀ cos²(φ/2),  φ = (2πd/λ) sin θ', 'sm', 'middle')
b += t(X(-2.5), oy + h - 166, 'dark: d sin θ = (m + ½)λ', 'sm', 'middle')
fig3 = fig(3, svg(740, 268, 'A graph of intensity against d sin theta over lambda, with equally bright cos-squared fringes', b),
           'For two very narrow slits all the bright fringes are equally bright, with peaks four times the intensity from one slit alone (I₀ = 4I<sub>one</sub>). The energy is not created; it is moved from the dark fringes to the bright ones. Real slits have a width, which makes the outer fringes fade (Chapter 36).')

# ---------- Figure 4: thin film ----------
b = t(20, 26, 'Thin-film interference', 'ti')
b += rect(40, 120, 640, 46, 'fl', 0) + line(40, 120, 680, 120, 'ax') + line(40, 166, 680, 166, 'ax')
b += t(50, 108, 'air (n = 1.00)', 'sm') + t(50, 146, 'film (n = 1.33, thickness t)', 'sm') + t(50, 186, 'air or glass below', 'sm')
x0 = 280
b += arrow(x0 - 70, 40, x0, 120, 'c2', '#f59e0b', 8) + t(x0 - 78, 40, 'incident', 'sm', 'end')
b += arrow(x0, 120, x0 + 70, 40, 'c2', '#f59e0b', 8) 
b += line(x0, 120, x0 + 36, 166, 'c1') + line(x0 + 36, 166, x0 + 72, 120, 'c1')
b += arrow(x0 + 72, 120, x0 + 142, 40, 'c1', '#2dd4bf', 8) 
b += line(500, 54, 524, 54, 'c2') + t(530, 58, 'ray 1: reflected at the top', 'sm') + line(500, 74, 524, 74, 'c1') + t(530, 78, 'ray 2: reflected at the bottom', 'sm') + t(530, 94, '(travels about 2t more, in the film)', 'sm')
b += t(40, 222, 'Phase rule: reflection from a medium of HIGHER n adds a half-cycle shift; from lower n, none.', 'sm')
b += t(40, 240, 'No net half-cycle shift:  constructive when 2t = mλ_film ;  one net shift:  constructive when 2t = (m + ½)λ_film', 'sm')
b += t(40, 258, 'with λ_film = λ/n_film.', 'sm')
fig4 = fig(4, svg(760, 270, 'Light reflecting from the top and bottom surfaces of a thin film, with the two reflected rays interfering', b),
           'A thin film reflects light from both of its surfaces. The two reflected waves interfere: the result depends on the extra distance 2t travelled in the film and on whether each reflection flips the wave. The colours of soap bubbles and oil slicks come from this, since each thickness reinforces different wavelengths.')
fig4 = fig4.replace('λ_film', 'λ<tspan baseline-shift="sub" font-size="8">film</tspan>').replace('n_film', 'n<tspan baseline-shift="sub" font-size="8">film</tspan>')

# ---------- Figure 5: Michelson ----------
b = t(20, 26, 'The Michelson interferometer', 'ti')
b += circle(60, 150, 10, 'dt2') + t(60, 176, 'source', 'sm', 'middle')
b += line(70, 150, 300, 150, 'c2')
b += line(282, 168, 318, 132, 'c1') + t(326, 186, 'beam splitter', 'sm')
b += line(300, 150, 560, 150, 'c2') + rect(560, 125, 8, 50, 'body', 1) + t(580, 152, 'M₂ (fixed)', 'sm')
b += line(300, 150, 300, 50, 'c2') + rect(275, 42, 50, 8, 'body', 1) + t(334, 50, 'M₁ (movable)', 'sm')
b += arrow(260, 40, 260, 62, 'ax', '#94a3b8', 6) + arrow(260, 62, 260, 40, 'ax', '#94a3b8', 6)
b += line(300, 150, 300, 260, 'c2') + circle(300, 268, 8, 'body') + t(316, 272, 'observer / detector', 'sm')
b += t(420, 220, 'Moving M₁ by λ/2 changes the path', 'sm') + t(420, 236, 'by λ, so one fringe passes:', 'sm') + t(420, 256, 'Δ(path) = 2d = mλ', 'ti')
fig5 = fig(5, svg(720, 286, 'A Michelson interferometer: a beam splitter sends light to two mirrors and recombines it at a detector', b),
           'The Michelson interferometer splits a beam into two arms and recombines it. Moving one mirror a distance d changes that arm’s round trip by 2d, so counting fringes measures distance in units of half a wavelength. The same layout, with 4 km arms, detects gravitational waves.')

# ---------- numbers ----------
lam1, d1, R1 = 500e-9, 0.20e-3, 1.0
dy1 = R1 * lam1 / d1
th2 = [math.degrees(math.asin(m * 0.5)) for m in (0, 1, 2)]
d3, lam3, th3 = 0.10e-3, 600e-9, math.radians(0.10)
ph3 = 2 * math.pi * d3 / lam3 * math.sin(th3); I3 = math.cos(ph3 / 2) ** 2
tsoap = 600 / (4 * 1.33)
tar = 550 / (4 * 1.38)
lam5 = 2 * 0.300e-3 / 1000

html = f'''<h4>What this chapter is for</h4>
<p>Ray optics explains mirrors and lenses, but it cannot explain the colours of a soap bubble, the rainbow sheen of an oil film on a wet road, or the bright and dark bands that appear when light passes through two close slits. These are <b>interference</b> effects: they happen when two waves overlap and their crests and troughs add. Interference is the clearest proof that light is a wave, and it is also a precise measuring tool, able to detect changes in length far smaller than a wavelength.</p>
<p>By the end you should be able to: state when two sources are coherent; find the conditions for constructive and destructive interference from path differences; find the positions of bright and dark fringes in a two-slit pattern and the intensity at any angle; analyse thin films including the half-cycle phase shift on reflection; and explain how a Michelson interferometer measures distances.</p>

<h4>1. Interference and coherent sources</h4>
<p>When two waves overlap, the total displacement at each point is the sum of the separate displacements: the <b>principle of superposition</b>. If two waves of the same frequency arrive in step (crest on crest), they reinforce: <b>constructive interference</b>. If they arrive half a cycle apart (crest on trough), they cancel: <b>destructive interference</b>.</p>
<p>For a steady pattern the sources must be <b>coherent</b>: same frequency, and a fixed phase relation. Two separate light bulbs are not coherent, because each atom emits short, random bursts and the phase between the two sources changes billions of times a second; any pattern averages out. So in practice a single source is split into two (by two slits, two surfaces of a film, or a beam splitter). Lasers produce highly coherent light, which makes interference easy to see.</p>
<p>For two coherent sources that are in phase, what matters at a point P is the difference in their distances to P:</p>
<div class="lb-eq">constructive: r₂ − r₁ = mλ &nbsp;&nbsp;&nbsp;&nbsp; destructive: r₂ − r₁ = (m + ½)λ &nbsp;&nbsp;&nbsp;&nbsp; m = 0, ±1, ±2, …</div>
''' + fig1 + f'''
<div class="lb-ex"><b>Example 1 · Two radio antennas</b>Two antennas 400 m apart broadcast the same 1500 kHz signal in phase. At large distances, in which directions (measured from the perpendicular bisector of the line joining them) is the signal strongest?
<p>λ = c/f = (3.00 × 10<sup>8</sup>)/(1.5 × 10<sup>6</sup>) = 200 m. Far away the condition r₂ − r₁ = mλ becomes d sin θ = mλ, so sin θ = m(200/400) = 0.5m. Maxima at θ = <b>{th2[0]:.0f}°, ±{th2[1]:.0f}° and ±{th2[2]:.0f}°</b> (along the line joining the antennas). Radio stations use such arrays to beam their signal toward cities and away from other stations.</p></div>

<h4>2. Two-source interference of light</h4>
<p>In 1801 Thomas Young passed sunlight through a pinhole and then through two close slits. On a screen beyond he saw alternating bright and dark bands, called <b>fringes</b>. The two slits act as coherent sources in phase. When the screen is at a distance R much larger than the slit separation d, the two rays to a point P at angle θ are nearly parallel, and the extra path for the far slit is d sin θ. So</p>
<div class="lb-eq">bright fringes: d sin θ = mλ &nbsp;&nbsp;&nbsp;&nbsp; dark fringes: d sin θ = (m + ½)λ</div>
<p>For small angles, sin θ ≈ tan θ = y/R, so the bright fringes sit at y<sub>m</sub> = Rmλ/d, equally spaced by Δy = Rλ/d. Measuring the spacing gives the wavelength; this is how the wavelength of light was first measured. Note that closer slits (smaller d) spread the pattern out, and red light (longer λ) gives wider fringes than blue.</p>
''' + fig2 + f'''
<div class="lb-ex"><b>Example 2 · Fringe spacing</b>Light of wavelength {lam1 * 1e9:.0f} nm falls on two slits {d1 * 1e3:.2f} mm apart, and the screen is {R1:.1f} m away. Find the fringe spacing and the angle of the third bright fringe.
<p>Δy = Rλ/d = ({R1:.1f})({lam1:.1e})/({d1:.1e}) = <b>{dy1 * 1e3:.1f} mm</b>. Third bright fringe: sin θ = 3λ/d = {3 * lam1 / d1:.4f}, θ = <b>{math.degrees(math.asin(3 * lam1 / d1)):.2f}°</b>, at y = 3Δy = {3 * dy1 * 1e3:.1f} mm. The fringes are millimetres apart even though the wavelength is half a micrometre: the geometry amplifies the tiny path differences.</p></div>

<h4>3. Intensity in the two-slit pattern</h4>
<p>Where exactly is it bright, and how bright is it in between? Let each slit alone produce an electric field amplitude E at the screen. The two waves arrive with a phase difference φ, which is 2π times the path difference in wavelengths:</p>
<div class="lb-eq">φ = (2π/λ)(r₂ − r₁) = (2πd/λ) sin θ</div>
<p>Adding the two fields as phasors (arrows at angle φ) gives a resultant of amplitude 2E cos(φ/2). Intensity goes as the square of amplitude, so</p>
<div class="lb-eq">I = I₀ cos²(φ/2) &nbsp;&nbsp;&nbsp;&nbsp; I₀ = 4 × (intensity from one slit)</div>
<p>At the bright fringes the intensity is four times that from one slit, not two: amplitudes add, then the sum is squared. At the dark fringes it is zero. On average over the pattern it is exactly twice the one-slit intensity, as energy conservation requires.</p>
''' + fig3 + f'''
<div class="lb-ex"><b>Example 3 · Between the fringes</b>Slits {d3 * 1e3:.2f} mm apart are lit by {lam3 * 1e9:.0f} nm light. At θ = 0.10°, what fraction of the central intensity is there?
<p>φ = (2πd/λ) sin θ = 2π({d3:.1e})(sin 0.10°)/({lam3:.1e}) = {ph3:.3f} rad. I/I₀ = cos²(φ/2) = <b>{I3:.3f}</b>. That point is a little past halfway from the central maximum to the first dark fringe (which is at φ = π).</p></div>

<h4>4. Interference in thin films</h4>
<p>A thin layer, such as a soap film, an oil slick or a coating on a lens, reflects light from its top and bottom surfaces. The two reflected waves overlap and interfere. Two things determine the result.</p>
<p><b>The extra path.</b> For light near normal incidence, the wave reflected from the bottom travels an extra distance 2t inside the film, where the wavelength is λ/n.</p>
<p><b>Phase changes on reflection.</b> Like a pulse on a rope reflecting from a heavier rope, a light wave reflected from a material of <b>higher</b> index is flipped: it gains a half-cycle phase shift. Reflection from a lower index produces no shift. Count the shifts of both reflected waves. If there are none, or one at each surface (no <i>net</i> shift):</p>
<div class="lb-eq">constructive: 2t = mλ/n &nbsp;&nbsp;&nbsp;&nbsp; destructive: 2t = (m + ½)λ/n</div>
<p>If only one of the two reflections is flipped (one net half-cycle shift), the conditions swap:</p>
<div class="lb-eq">constructive: 2t = (m + ½)λ/n &nbsp;&nbsp;&nbsp;&nbsp; destructive: 2t = mλ/n</div>
''' + fig4 + f'''
<p>A soap film in air has one net shift (top surface flips, bottom does not). Where the film thins to almost nothing at the top of a draining bubble, 2t ≈ 0 and all wavelengths cancel: the film looks black just before it pops. Where it is thicker, different wavelengths are reinforced at different thicknesses, giving bands of colour.</p>
<div class="lb-ex"><b>Example 4 · A soap film and a lens coating</b>(a) What is the thinnest soap film (n = 1.33) that strongly reflects 600 nm light? (b) A glass lens (n = 1.52) is coated with magnesium fluoride (n = 1.38) to reduce reflection at 550 nm. What is the thinnest coating that works?
<p>(a) One net shift, so constructive needs 2t = (m + ½)λ/n. Thinnest: m = 0, t = λ/(4n) = 600/(4 × 1.33) = <b>{tsoap:.0f} nm</b>. (b) Air → coating (higher n): flip. Coating → glass (higher n): flip. No net shift, so destructive needs 2t = (m + ½)λ/n; thinnest t = λ/(4n) = 550/(4 × 1.38) = <b>{tar:.1f} nm</b>. This “quarter-wave” coating cancels the reflection of green light, so coated lenses look faintly purple: the red and blue ends are still partly reflected.</p></div>
<p><b>Wedges and Newton’s rings.</b> Two flat glass plates touching at one edge trap a thin wedge of air. Its thickness grows steadily, so bright and dark fringes appear as parallel lines, each fringe marking a thickness change of λ/2. With a curved lens resting on a flat plate, the fringes are circles, Newton’s rings. Lens makers use these patterns to check surfaces to a fraction of a wavelength.</p>

<h4>5. The Michelson interferometer</h4>
<p>A <b>Michelson interferometer</b> splits a beam with a half-silvered mirror into two perpendicular arms, reflects each back from a mirror, and recombines them at a detector. If one mirror moves a distance d, its arm’s round-trip path changes by 2d. Each change of one wavelength moves the pattern by one fringe, so</p>
<div class="lb-eq">2d = mλ &nbsp;&nbsp;&nbsp;&nbsp; (m fringes counted)</div>
''' + fig5 + f'''
<div class="lb-ex"><b>Example 5 · Measuring a wavelength</b>As one mirror of a Michelson interferometer is moved 0.300 mm, 1000 bright fringes pass the detector. What is the wavelength?
<p>λ = 2d/m = 2(0.300 × 10<sup>−3</sup>)/1000 = <b>{lam5 * 1e9:.0f} nm</b>. Conversely, with a known laser wavelength, counting fringes measures lengths to a fraction of a micrometre.</p></div>
<p>The Michelson interferometer has an important place in history. In 1887 Michelson and Morley used one to look for a change in the speed of light as the Earth moves through space. They found none, a key piece of evidence for special relativity (Chapter 37). Today the LIGO detectors, Michelson interferometers with 4 km arms, measure arm-length changes a thousand times smaller than a proton, caused by passing gravitational waves.</p>

<h4>Common mistakes</h4>
<ul>
<li><b>Using the vacuum wavelength inside a film.</b> In the film, λ<sub>film</sub> = λ/n.</li>
<li><b>Forgetting the half-cycle shifts</b>, or counting them for reflection from a <i>lower</i> index.</li>
<li><b>Using y = Rmλ/d at large angles.</b> The small-angle form needs sin θ ≈ tan θ; otherwise use d sin θ = mλ and y = R tan θ.</li>
<li><b>Expecting I₀ = 2I<sub>one</sub></b> at a bright fringe. Amplitudes add, so it is four times.</li>
<li><b>Using d instead of 2d</b> for a Michelson mirror movement.</li>
</ul>

<h4>Check yourself</h4>
<ul>
<li>Why can’t two car headlights produce an interference pattern?</li>
<li>In a two-slit experiment the slit spacing is doubled. What happens to the fringe spacing?</li>
<li>The whole two-slit apparatus is put under water. Do the fringes get closer together or farther apart? (Closer: λ is shorter.)</li>
<li>A soap film looks black where it is thinnest. What would a film of the same thickness on glass (n higher than the film) look like?</li>
<li>How far must a Michelson mirror move to shift the pattern by 200 fringes of 633 nm light? (63.3 μm.)</li>
</ul>

<h4>Summary</h4>
<ul>
<li>Superposition; coherent sources keep a fixed phase. In phase sources: constructive at r₂ − r₁ = mλ, destructive at (m + ½)λ.</li>
<li>Two slits: bright d sin θ = mλ, dark d sin θ = (m + ½)λ; small angles y<sub>m</sub> = Rmλ/d, spacing Rλ/d.</li>
<li>Intensity I = I₀ cos²(φ/2), φ = (2πd/λ) sin θ; I₀ = 4I<sub>one</sub>.</li>
<li>Thin films: extra path 2t in the film, λ<sub>film</sub> = λ/n; half-cycle shift on reflection from higher n. No net shift: bright at 2t = mλ/n; one net shift: bright at 2t = (m + ½)λ/n.</li>
<li>Michelson: moving a mirror d shifts m fringes with 2d = mλ.</li>
</ul>
'''
open('interf.html', 'w', encoding='utf-8').write(html)
import re
print('interf.html', len(re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', html, flags=re.S).split()), 'words (rough)')
