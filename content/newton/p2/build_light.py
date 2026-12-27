# builds light.html: full chapter notes for Newton Physics 2, Ch 33 (nature of light, reflection, refraction, total internal reflection, dispersion, polarization, scattering, Huygens). Run from this folder.
from figs import *
import math

def deg(x): return math.degrees(x)
def rad(x): return math.radians(x)

# ---------- Figure 1: reflection and refraction ----------
b = t(20, 26, 'Reflection and refraction at a boundary', 'ti')
cx, cy = 300, 160
b += rect(40, 160, 520, 110, 'fl', 0) + line(40, 160, 560, 160, 'ax')
b += t(50, 150, 'material a (n_a = 1.00, air)', 'sm') + t(50, 260, 'material b (n_b = 1.33, water)', 'sm')
b += line(cx, 50, cx, 270, 'ax', '5 4') + t(cx + 4, 62, 'normal', 'sm')
ta = rad(55); tb = math.asin(math.sin(ta) / 1.33)
L = 120
b += arrow(cx - L * math.sin(ta), cy - L * math.cos(ta), cx - 2, cy - 2, 'c2', '#f59e0b', 9) + t(cx - L * math.sin(ta) - 8, cy - L * math.cos(ta), 'incident', 'sm', 'end')
b += arrow(cx, cy, cx + L * math.sin(ta), cy - L * math.cos(ta), 'c2', '#f59e0b', 9) + t(cx + L * math.sin(ta) + 8, cy - L * math.cos(ta), 'reflected', 'sm')
b += arrow(cx, cy, cx + L * math.sin(tb), cy + L * math.cos(tb), 'c1', '#2dd4bf', 9) + t(cx + L * math.sin(tb) + 8, cy + L * math.cos(tb), 'refracted', 'sm')
b += '<path class="c3" d="M %.1f %.1f A 50 50 0 0 0 %.1f %.1f"/>' % (cx, cy - 50, cx - 50 * math.sin(ta), cy - 50 * math.cos(ta)) + t(cx - 26, cy - 58, 'θ_a', 'sm', 'middle')
b += '<path class="c3" d="M %.1f %.1f A 50 50 0 0 1 %.1f %.1f"/>' % (cx, cy - 50, cx + 50 * math.sin(ta), cy - 50 * math.cos(ta)) + t(cx + 26, cy - 58, 'θ_r', 'sm', 'middle')
b += '<path class="c3" d="M %.1f %.1f A 50 50 0 0 0 %.1f %.1f"/>' % (cx, cy + 50, cx + 50 * math.sin(tb), cy + 50 * math.cos(tb)) + t(cx + 16, cy + 68, 'θ_b', 'sm', 'middle')
b += t(590, 80, 'θ_r = θ_a', 'ti') + t(590, 104, 'n_a sin θ_a = n_b sin θ_b', 'ti') + t(590, 128, '(Snell’s law)', 'sm')
b += t(590, 160, 'Into a denser medium the ray', 'sm') + t(590, 176, 'bends toward the normal.', 'sm')
b += t(590, 200, 'All angles are measured', 'sm') + t(590, 216, 'from the normal.', 'sm')
fig1 = fig(1, svg(780, 280, 'A light ray striking an air-water boundary, partly reflected at an equal angle and partly refracted toward the normal', b),
           'At a smooth boundary part of the light is reflected at the same angle it came in, and part is transmitted and bent. Here a ray at 55° in air enters water and travels on at about 38° from the normal. The incident, reflected and refracted rays and the normal all lie in one plane.')
for k in ('θ_a', 'θ_r', 'θ_b', 'n_a', 'n_b'):
    fig1 = fig1.replace(k, k[0] + '<tspan baseline-shift="sub" font-size="8">' + k[2] + '</tspan>')

# ---------- Figure 2: total internal reflection ----------
b = t(20, 26, 'Total internal reflection: light trying to leave a denser medium', 'ti')
cy = 110
b += rect(30, cy, 460, 150, 'fl', 0) + line(30, cy, 490, cy, 'ax') + t(400, cy - 10, 'air (n = 1.00)', 'sm') + t(400, 250, 'glass (n = 1.52)', 'sm')
n = 1.52; tc = math.asin(1 / n)
src = (140, 250)
for k, ang in enumerate((20, deg(tc), 55)):
    a = rad(ang)
    hx = src[0] + (src[1] - cy) * math.tan(a) + k * 0
    xs = 90 + k * 140
    sx, sy = xs - (src[1] - cy) * math.tan(a), src[1]
    b += arrow(sx, sy, xs, cy, 'c2', '#f59e0b', 8)
    if ang < deg(tc) - 0.1:
        out = math.asin(n * math.sin(a))
        b += arrow(xs, cy, xs + 70 * math.sin(out), cy - 70 * math.cos(out), 'c1', '#2dd4bf', 8)
        b += arrow(xs, cy, xs + 50 * math.sin(a), cy + 50 * math.cos(a), 'gr', '#475569', 6)
        b += t(xs, 278, 'θ < θ_c: most escapes', 'sm', 'middle')
    elif abs(ang - deg(tc)) < 0.1:
        b += arrow(xs, cy, xs + 80, cy, 'c1', '#2dd4bf', 8) + t(xs + 30, cy - 8, 'grazes along', 'sm')
        b += t(xs, 278, 'θ = θ_c', 'sm', 'middle')
    else:
        b += arrow(xs, cy, xs + 90 * math.sin(a), cy + 90 * math.cos(a), 'c2', '#f59e0b', 8)
        b += t(xs + 10, 278, 'θ > θ_c: all reflected', 'sm', 'middle')
    b += line(xs, cy - 40, xs, cy + 60, 'ax', '3 3')
# light pipe
b += t(530, 60, 'Optical fibre', 'ti')
b += '<path class="body" d="M 520 120 Q 620 80 720 140 L 720 170 Q 620 110 520 150 Z"/>'
def wall(u, y0):
    # point at parameter u on a core wall (y0 = 0 top, 30 bottom)
    return (520 * (1 - u) ** 2 + 2 * 620 * u * (1 - u) + 720 * u * u, y0 + 120 * (1 - u) ** 2 + 2 * 80 * u * (1 - u) + 140 * u * u)
pts = [(520, 135)] + [wall(u, y0) for u, y0 in ((.12, 1.5), (.34, 28.5), (.56, 1.5), (.78, 28.5))] + [(720, 146)]
b += poly(pts, 'c2')
b += t(530, 200, 'Light bounces along a thin glass', 'sm') + t(530, 216, 'core by total internal reflection,', 'sm') + t(530, 232, 'losing almost nothing.', 'sm')
fig2 = fig(2, svg(760, 290, 'Three rays leaving glass for air at increasing angles: one refracts out, one grazes the surface at the critical angle, one is totally reflected; and an optical fibre', b),
           'Going from glass into air the ray bends <i>away</i> from the normal. At the critical angle θ<sub>c</sub> (41° for this glass) the refracted ray skims along the surface, and beyond it no light gets out at all: the boundary is a perfect mirror. Optical fibres, binocular prisms and the sparkle of a cut diamond all rely on this.')
fig2 = fig2.replace('θ_c', 'θ<tspan baseline-shift="sub" font-size="8">c</tspan>')

# ---------- Figure 3: dispersion through a prism ----------
b = t(20, 26, 'Dispersion: each colour has its own index of refraction', 'ti')
A, B_, C = (260, 60), (160, 240), (360, 240)
b += polygon([A, B_, C], 'fl') + poly([A, B_, C, A], 'c1')
b += line(40, 175, 208, 150, 'ax') + arrow(150, 158.5, 206, 150.2, 'ax', '#cbd5e1', 7) + t(50, 165, 'white light', 'sm')
cols = ['#ef4444', '#f97316', '#eab308', '#22c55e', '#3b82f6', '#a855f7']
for i, col in enumerate(cols):
    y2 = 166 + i * 7
    b += '<polyline points="208,150 %.1f,%.1f" style="stroke:%s;stroke-width:1.6;fill:none"/>' % (316, y2 - 10, col)
    b += '<polyline points="%.1f,%.1f %.1f,%.1f" style="stroke:%s;stroke-width:2.2;fill:none"/>' % (316, y2 - 10, 560, 170 + i * 18 + (i * i) * 0.6, col)
b += t(570, 176, 'red: smallest n, bent least', 'sm') + t(570, 279, 'violet: largest n, bent most', 'sm')
b += t(40, 268, 'Crown glass: n = 1.513 (red, 700 nm) to 1.532 (violet, 400 nm)', 'sm')
fig3 = fig(3, svg(760, 292, 'White light entering a glass prism and leaving as a fan of colours, red bent least and violet most', b),
           'The index of refraction of glass is slightly larger for short wavelengths, so violet light is bent more than red at each surface and white light spreads into a spectrum. Rainbows form the same way, inside raindrops, with one internal reflection added.')

# ---------- Figure 4: polarization ----------
b = t(20, 26, 'Polarizers and Malus’s law', 'ti')
def pol(x, ang, lab):
    s = '<ellipse class="body" cx="%d" cy="130" rx="22" ry="62"/>' % x
    a = rad(ang)
    for d in (-24, 0, 24):
        s += line(x - 12 * math.sin(a) + d * 0, 130 - 44 * math.cos(a) + d * 0, x + 12 * math.sin(a), 130 + 44 * math.cos(a), 'gr') if False else ''
    s += line(x - 36 * math.sin(a) * 0.35, 130 - 48 * math.cos(a), x + 36 * math.sin(a) * 0.35, 130 + 48 * math.cos(a), 'c2')
    s += t(x, 214, lab, 'sm', 'middle')
    return s
# unpolarized
b += t(60, 70, 'unpolarized', 'sm', 'middle')
for a in (0, 45, 90, 135):
    r = rad(a)
    b += line(60 - 26 * math.cos(r), 130 - 26 * math.sin(r), 60 + 26 * math.cos(r), 130 + 26 * math.sin(r), 'c1')
b += t(60, 214, 'I₀', 'ti', 'middle')
b += arrow(96, 130, 130, 130, 'ax', '#94a3b8', 6)
b += pol(160, 0, 'polarizer')
b += arrow(190, 130, 226, 130, 'ax', '#94a3b8', 6)
b += line(256, 102, 256, 158, 'c1') + t(256, 214, 'I₀/2', 'ti', 'middle') + t(256, 232, '(vertical)', 'sm', 'middle')
b += arrow(282, 130, 316, 130, 'ax', '#94a3b8', 6)
b += pol(346, 30, 'analyzer at φ')
b += arrow(376, 130, 412, 130, 'ax', '#94a3b8', 6)
b += line(442 - 4, 130 - 30, 442 + 4, 130 + 30, 'c1') if False else line(442 - 36 * math.sin(rad(30)) * 0.35 * 0.65, 130 - 48 * math.cos(rad(30)) * 0.65, 442 + 36 * math.sin(rad(30)) * 0.35 * 0.65, 130 + 48 * math.cos(rad(30)) * 0.65, 'c1') + t(442, 214, '(I₀/2)cos²φ', 'ti', 'middle')
# graph of Malus
ox, oy, w, h = 520, 60, 220, 140
b += axes(ox, oy, w, h, '', 'I/I_max')
b += curve(lambda u: math.cos(u) ** 2, 0, math.pi, lambda u: ox + u / math.pi * w, lambda v: oy + h - v * h, 80, 'c1')
b += t(ox, oy + h + 16, '0', 'sm', 'middle') + t(ox + w / 2, oy + h + 16, '90°', 'sm', 'middle') + t(ox + w, oy + h + 16, '180°', 'sm', 'middle')
b += t(ox + 20, 252, 'I = I_max cos²φ (Malus), φ from 0 to 180°', 'sm')
fig4 = fig(4, svg(760, 270, 'Unpolarized light passing a polarizer and an analyzer at angle phi, with a graph of transmitted intensity against angle', b),
           'An ideal polarizer passes only the component of E along its axis. Unpolarized light loses half its intensity at the first polarizer and comes out polarized along the axis. A second polarizer (the analyzer) at angle φ passes the fraction cos²φ of what reaches it: everything at 0°, nothing when crossed at 90°.')
fig4 = fig4.replace('I/I_max', 'I/I<tspan baseline-shift="sub" font-size="8">max</tspan>').replace('I = I_max', 'I = I<tspan baseline-shift="sub" font-size="8">max</tspan>')

# ---------- numbers ----------
n_w = 1.33
tb1 = deg(math.asin(math.sin(rad(60)) / n_w)); v1 = 2.998e8 / n_w; lam1 = 600 / n_w
tc_ga = deg(math.asin(1 / 1.52)); tc_gw = deg(math.asin(1.33 / 1.52))
I2 = 0.5 * math.cos(rad(30)) ** 2
tp = deg(math.atan(n_w)); tref = 90 - tp
tr = deg(math.asin(math.sin(rad(45)) / 1.513)); tv = deg(math.asin(math.sin(rad(45)) / 1.532))

html = f'''<h4>What this chapter is for</h4>
<p>The last chapter showed that light is an electromagnetic wave. This chapter follows that wave as it meets matter: it bounces off surfaces, bends when it crosses from one material into another, gets trapped inside glass, splits into colours, and can be filtered by the direction of its electric field. These few rules explain mirrors, lenses, optical fibres, rainbows, polarizing sunglasses and the blue of the sky, and they are the foundation for the optics chapters that follow.</p>
<p>By the end you should be able to: describe light by rays and wave fronts; use the law of reflection and Snell’s law; find speeds and wavelengths in a material from its index of refraction; find the critical angle for total internal reflection; explain dispersion; use Malus’s law and Brewster’s angle; and explain the colour of the sky with scattering and both laws with Huygens’s principle.</p>

<h4>1. The nature of light</h4>
<p>For centuries people argued whether light was a stream of particles or a wave. Interference experiments in the early 1800s and Maxwell’s theory settled it as a wave, and then in the early 1900s the photoelectric effect showed that light also arrives in lumps of energy, photons (Chapter 38). Today we use whichever description fits: <b>light is emitted and absorbed as photons, and travels as a wave</b>. For the optics in this and the next chapter, the wave picture is all we need.</p>
<p>We describe a wave with <b>wave fronts</b>, surfaces of constant phase such as the crests, and with <b>rays</b>, lines drawn in the direction of travel, perpendicular to the wave fronts. Far from a source the fronts are nearly flat and the rays nearly parallel. When the objects light meets are much larger than its wavelength, rays travel in straight lines and we can do <b>geometric optics</b> with them. When the objects are comparable in size to the wavelength, wave effects (interference and diffraction, Chapters 35 and 36) take over.</p>
<p>In a material, light travels more slowly than in vacuum. The <b>index of refraction</b> is the ratio</p>
<div class="lb-eq">n = c/v &nbsp;&nbsp;&nbsp;&nbsp; (n = 1 for vacuum, 1.0003 for air, 1.33 for water, about 1.5 for glass, 2.42 for diamond)</div>
<p>When light passes into a material its <b>frequency does not change</b> (each crest arriving at the boundary makes one crest leaving it), so its wavelength shrinks in proportion: λ = λ₀/n, where λ₀ is the wavelength in vacuum.</p>

<h4>2. Reflection and refraction</h4>
<p>When light reaches a smooth boundary between two materials, part of it is <b>reflected</b> and part is <b>refracted</b> (transmitted with a change of direction). Measuring every angle from the <b>normal</b>, the line perpendicular to the surface, experiment gives two laws:</p>
<div class="lb-eq">law of reflection: θ<sub>r</sub> = θ<sub>a</sub> &nbsp;&nbsp;&nbsp;&nbsp; law of refraction (Snell): n<sub>a</sub> sin θ<sub>a</sub> = n<sub>b</sub> sin θ<sub>b</sub></div>
<p>The incident, reflected and refracted rays and the normal all lie in the same plane. Going into a material of larger n, the ray bends <b>toward</b> the normal; going into a smaller n, it bends <b>away</b>. A ray along the normal does not bend at all. Rough surfaces scatter light in all directions (<b>diffuse</b> reflection), because each tiny patch has its own normal; that is how we see ordinary objects. A smooth surface gives <b>specular</b> reflection, the kind that makes mirror images.</p>
''' + fig1 + f'''
<div class="lb-ex"><b>Example 1 · Into water</b>A beam of light with vacuum wavelength 600 nm strikes a calm pond at 60° from the normal. Find the refraction angle, and the speed and wavelength in the water (n = 1.33).
<p>sin θ<sub>b</sub> = (1.00) sin 60°/1.33 = {math.sin(rad(60)) / n_w:.3f}, so θ<sub>b</sub> = <b>{tb1:.1f}°</b>. v = c/n = <b>{v1:.3e} m/s</b>. λ = λ₀/n = <b>{lam1:.0f} nm</b>. The frequency, {2.998e8 / 600e-9:.2e} Hz, is the same in both. Because the colour we see depends on frequency, the light does not change colour as it enters the water.</p></div>
<p>A familiar consequence: a straw in a glass of water looks bent, and the bottom of a pool looks shallower than it is. The light from the bottom bends away from the normal as it leaves the water, so it seems to come from a point higher up.</p>

<h4>3. Total internal reflection</h4>
<p>When light goes from a material of larger n to one of smaller n, it bends away from the normal, so the refracted angle is always larger than the incident one. As the incident angle grows, the refracted ray swings toward the surface, and at a particular incident angle it reaches 90°: it grazes along the boundary. That angle is the <b>critical angle</b>:</p>
<div class="lb-eq">sin θ<sub>crit</sub> = n<sub>b</sub>/n<sub>a</sub> &nbsp;&nbsp;&nbsp;&nbsp; (only possible when n<sub>b</sub> &lt; n<sub>a</sub>)</div>
<p>For any larger incident angle, Snell’s law has no solution (it would need sin θ<sub>b</sub> &gt; 1), and <b>all</b> the light is reflected. This is <b>total internal reflection</b>, and unlike reflection from a metal mirror, which always absorbs a few per cent, it loses essentially nothing.</p>
''' + fig2 + f'''
<p>Uses are everywhere. An <b>optical fibre</b> is a hair-thin glass core surrounded by cladding of slightly lower index; light entering one end bounces along by total internal reflection for many kilometres, which is how most of the internet’s data travels. Binoculars use 45° prisms instead of mirrors. A diamond’s large index (critical angle about 24°) traps light inside and sends it out through the top facets, which gives its sparkle.</p>
<div class="lb-ex"><b>Example 2 · Critical angles</b>Find the critical angle for glass (n = 1.52) against air, and against water.
<p>Air: sin θ<sub>crit</sub> = 1.00/1.52, θ<sub>crit</sub> = <b>{tc_ga:.1f}°</b>. A 45° prism therefore reflects totally. Water: sin θ<sub>crit</sub> = 1.33/1.52, θ<sub>crit</sub> = <b>{tc_gw:.1f}°</b>. With water against the glass, a 45° ray escapes, which is why a wet prism stops working as a mirror.</p></div>

<h4>4. Dispersion</h4>
<p>The index of refraction of a material depends slightly on wavelength. For glass and water it is larger for short wavelengths (violet) than for long ones (red). This is <b>dispersion</b>. When white light, a mixture of all visible wavelengths, enters a prism, each colour bends by a different amount and the light fans out into a spectrum.</p>
''' + fig3 + f'''
<div class="lb-ex"><b>Example 3 · Spreading of colours</b>White light strikes a crown-glass surface at 45°. Find the refraction angles for red (n = 1.513) and violet (n = 1.532) light, and the angle between them.
<p>Red: sin θ = sin 45°/1.513, θ = <b>{tr:.2f}°</b>. Violet: sin θ = sin 45°/1.532, θ = <b>{tv:.2f}°</b>. They differ by only <b>{tr - tv:.2f}°</b> at one surface, but a prism’s second surface roughly doubles the spread, and over a metre the colours separate by a centimetre or more.</p></div>
<p>A <b>rainbow</b> is dispersion in raindrops. Sunlight enters a drop, reflects once off the back and comes out again, and the angle between the incoming and outgoing light is about 42° for red and 40° for violet. You see red from drops at 42° from the point directly opposite the Sun and violet from drops at 40°, so red is on the outside of the bow.</p>

<h4>5. Polarization</h4>
<p>Light is a transverse wave, so the electric field has a direction across the line of travel. Light whose E always points along one line is <b>linearly polarized</b>. Light from the Sun or a lamp is <b>unpolarized</b>: it is a jumble of waves from many atoms with all directions of E mixed at random.</p>
<p>A <b>polarizing filter</b> (such as a sheet of stretched polymer with aligned molecules) passes only the component of E along its <b>polarizing axis</b>. Unpolarized light loses half its intensity in an ideal polarizer and comes out polarized along the axis. If polarized light of intensity I<sub>max</sub> meets a second polarizer whose axis makes angle φ with the polarization, the transmitted amplitude is E cos φ and, since intensity goes as E²,</p>
<div class="lb-eq">I = I<sub>max</sub> cos²φ &nbsp;&nbsp;&nbsp;&nbsp; (Malus’s law)</div>
''' + fig4 + f'''
<div class="lb-ex"><b>Example 4 · Polarizers in a row</b>Unpolarized light of intensity I₀ passes two ideal polarizers whose axes are 30° apart. What comes out? Two polarizers are crossed at 90°, so nothing gets through. What happens if a third is slipped between them at 45°?
<p>Two at 30°: I = (I₀/2)cos²30° = <b>{I2:.3f}I₀</b>. Crossed pair: (I₀/2)cos²90° = 0. With a 45° polarizer between: (I₀/2)(cos²45°)(cos²45°) = <b>I₀/8</b>. Adding a filter lets <i>more</i> light through, because each polarizer re-polarizes the light along its own axis.</p></div>
<p><b>Polarization by reflection.</b> Light reflected from a non-metallic surface is partly polarized, with E mostly parallel to the surface. At one special angle of incidence the reflected light is completely polarized: when the reflected and refracted rays are perpendicular. Combining this with Snell’s law gives <b>Brewster’s angle</b>,</p>
<div class="lb-eq">tan θ<sub>p</sub> = n<sub>b</sub>/n<sub>a</sub></div>
<p>For water, θ<sub>p</sub> = arctan 1.33 = <b>{tp:.1f}°</b>. Glare from a lake or a road is mostly horizontally polarized, so polarizing sunglasses, with vertical axes, cut it out while passing other light.</p>

<h4>6. Scattering of light</h4>
<p>When sunlight passes through air, the electric field shakes the electrons in the gas molecules, and they re-radiate in all directions: the light is <b>scattered</b>. Molecules are much smaller than the wavelength, and for such small scatterers the scattered intensity is proportional to 1/λ⁴. Blue light (450 nm) is scattered about (700/450)⁴ ≈ 6 times more strongly than red (700 nm). So the sky away from the Sun looks blue, while the Sun at sunset, seen through a long path of air that has scattered much of the blue out of the beam, looks red or orange. Skylight is also partly polarized, most strongly at 90° from the Sun, because the oscillating electrons cannot radiate along their own direction of motion. Larger particles, such as cloud droplets, scatter all wavelengths about equally, which is why clouds are white.</p>

<h4>7. Huygens’s principle</h4>
<p>Why should light obey the laws of reflection and refraction? Huygens offered a geometric answer that works for any wave: <i>every point on a wave front acts as a source of small secondary wavelets that spread out at the wave speed; the new wave front, a moment later, is the surface tangent to all the wavelets</i>. Apply it to a plane front reaching a boundary at an angle. The part that has already crossed into the slower material spreads its wavelets less far in the same time, so the new front tilts: the ray bends toward the normal, and working out the geometry gives exactly Snell’s law in the form sin θ<sub>a</sub>/v<sub>a</sub> = sin θ<sub>b</sub>/v<sub>b</sub>. The same construction gives equal angles for reflection. Huygens’s principle will return in Chapter 36 to explain how waves bend around obstacles.</p>

<h4>Common mistakes</h4>
<ul>
<li><b>Measuring angles from the surface</b> instead of the normal.</li>
<li><b>Changing the frequency in a new material.</b> The frequency stays the same; the speed and wavelength change.</li>
<li><b>Looking for total internal reflection going into a denser material.</b> It happens only from larger n to smaller n.</li>
<li><b>Forgetting the factor ½ for unpolarized light</b> at the first polarizer, or using cos φ instead of cos²φ.</li>
<li><b>Getting dispersion backwards.</b> Violet has the larger n and bends more.</li>
</ul>

<h4>Check yourself</h4>
<ul>
<li>Light goes from water into glass. Does it bend toward or away from the normal?</li>
<li>What is the wavelength in diamond (n = 2.42) of light that is 590 nm in vacuum? (244 nm.)</li>
<li>Can light be totally reflected at an air-to-glass boundary? Why not?</li>
<li>Through two polarizers the intensity is one quarter of the intensity after the first. What is the angle between their axes? (60°.)</li>
<li>Why is the sky dark on the Moon, even in daytime?</li>
</ul>

<h4>Summary</h4>
<ul>
<li>Light travels as a wave and is emitted and absorbed as photons. Rays are perpendicular to wave fronts. n = c/v; frequency is unchanged in a material, λ = λ₀/n.</li>
<li>Reflection: θ<sub>r</sub> = θ<sub>a</sub>. Refraction: n<sub>a</sub> sin θ<sub>a</sub> = n<sub>b</sub> sin θ<sub>b</sub>; toward the normal into larger n.</li>
<li>Total internal reflection beyond sin θ<sub>crit</sub> = n<sub>b</sub>/n<sub>a</sub>, only from larger to smaller n.</li>
<li>Dispersion: n larger for shorter wavelengths, so prisms and raindrops spread colours.</li>
<li>Polarizer passes the E component along its axis: unpolarized → I₀/2; Malus I = I<sub>max</sub> cos²φ. Brewster: tan θ<sub>p</sub> = n<sub>b</sub>/n<sub>a</sub>.</li>
<li>Small-particle scattering ∝ 1/λ⁴: blue sky, red sunsets. Huygens’s wavelets explain reflection and refraction.</li>
</ul>
'''
open('light.html', 'w', encoding='utf-8').write(html)
import re
print('light.html', len(re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', html, flags=re.S).split()), 'words (rough)')
