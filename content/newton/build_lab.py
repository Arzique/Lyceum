# builds lab.html: long chapter notes for Newton, the free fall lab. Run from this folder.
from nb import *
import random
random.seed(4)
g = 9.8
ts = [i / 30 for i in range(0, 19)]
ys = [.5 * g * u * u + random.uniform(-.004, .004) for u in ts]

b = t(20, 26, 'The set-up', 'ti')
b += ground(30, 250, 240) + col(70, 60, 70, 240, '#475569', 1.4) + rect(58, 60, 12, 180, 'body', 1) + ''.join(line(58, 60 + 15 * i, 64 if i % 6 else 70, 60 + 15 * i) for i in range(13)) + line(58, 150, 70, 150)
b += t(50, 154, '2 yd = 1.829 m', 'sm', 'end').replace('x="50.0"', 'x="150.0"')
for i, u in enumerate((0, .15, .3, .45, .6)): b += '<circle cx="176" cy="%.1f" r="9" style="fill:%s;fill-opacity:%.2f"/>' % (62 + 165 * (u / .607) ** 2, AMB, .3 + .14 * i)
b += carrow(200, 62, 200, 110, SKY) + ct(206, 104, '+y', SKY, 'start', 13, True) + t(196, 54, 'origin on the ball', 'sm')
b += rect(330, 130, 46, 30, 'body', 3) + circle(326, 145, 9, 'body') + dpoly([(316, 145), (182, 62)]) + dpoly([(316, 145), (182, 232)]) + t(352, 180, 'camera, level with', 'sm', 'middle') + t(352, 196, 'the middle of the fall', 'sm', 'middle')
b += notes(450, 80, ['*keep the camera still', '*scale beside the ball,', '*  not behind it', 'same distance from the lens,', 'or the scale is wrong', '*down is positive'])
fig1 = fig(1, svg(700, 258, 'A ball dropped beside two stacked yardsticks and filmed by a level camera at a distance', b), 'The yardsticks turn pixels into meters. If they are farther from the camera than the ball, the ball looks too large and every distance comes out too big.')

b = ''
for i, (nm, yl) in enumerate((('position: a parabola', 'y (m)'), ('velocity: a straight line', 'v (m/s)'))):
    ox, oy, w, h = 60 + 345 * i, 60, 230, 160
    X = lambda u: ox + 350 * u; top = 1.9 if i == 0 else 6.4; Y = lambda v: oy + h - v / top * h
    b += t(ox - 40, 26, nm, 'ti') + axes(ox, oy, w, h, 't (s)', yl)
    if i == 0:
        b += cpoly([(X(u / 100), Y(4.9 * (u / 100) ** 2)) for u in range(62)], TEAL) + ''.join(circle(X(u), Y(y), 3.2, 'dt2') for u, y in zip(ts, ys)) + t(ox + 14, oy + 24, 'y = At² + Bt + C', 'ti') + t(ox + 14, oy + 42, 'a = 2A', 'ti')
    else:
        vs = [(ys[j + 1] - ys[j - 1]) * 15 for j in range(1, 18)]
        b += cpoly([(X(0), Y(0)), (X(.61), Y(g * .61))], TEAL) + ''.join(circle(X(ts[j + 1]), Y(v), 3.2, 'dt2') for j, v in enumerate(vs)) + t(ox + 14, oy + 24, 'v = at + v₀', 'ti') + t(ox + 14, oy + 42, 'a = slope', 'ti')
    for k in (.2, .4, .6): b += t(X(k), oy + h + 16, str(k), 'sm', 'middle') if k != .6 else ''
fig2 = fig(2, svg(700, 246, 'Position against time curving upward with a fitted parabola, and velocity against time with a fitted straight line', b), 'The same drop seen twice (sample data). Differentiating magnifies noise: the velocity points scatter more than the positions, and acceleration points would scatter far more.')

b = t(20, 26, 'Precise or accurate?', 'ti')
for i, (nm, mu, sd) in enumerate((('precise, not accurate', 9.35, .05), ('accurate, not precise', 9.8, .3), ('both', 9.78, .06))):
    y = 64 + i * 52; X = lambda a: 220 + 260 * (a - 9.0)
    b += line(210, y, 620, y) + t(200, y + 4, nm, 'ti', 'end') + ''.join(circle(X(mu + sd * z), y, 4.5, 'dt2') for z in (-1.4, -.7, -.1, .5, .9, 1.2))
b += col(220 + 260 * .8, 44, 220 + 260 * .8, 186, TEAL, 1.8, '5 4') + ct(220 + 260 * .8, 204, 'accepted 9.80 m/s²', TEAL, 'middle')
fig3 = fig(3, svg(700, 216, 'Three rows of measured values of a against the accepted value: close together but shifted, spread around it, and close together on it', b), 'A shift of every value points to a systematic error, such as a wrong scale. Scatter points to random error, such as judging the center of the ball.')

html = f'''<h4>What this chapter is for</h4>
<p>The best way to believe that a falling body has a constant acceleration is to measure it. In this lab you film a falling ball, mark its position in each frame, and get its acceleration in several independent ways. The physics is Chapter 1. What is new is the craft: scales, fits, errors, and writing down what you found so that someone else can check it.</p>

<h4>1. The set-up</h4>
{fig1}
<p>Drop two different balls, three times each, from the same measured height. Track the same point (the center) in every frame. Put the origin on the ball at the first frame, with <b>down positive</b>, so that positions, velocities and the acceleration are all positive numbers.</p>
<p>A camera at 30 frames per second gives a position every 1/30 s = 0.0333 s. A 1.8 m drop takes about 0.6 s, so you get about 18 points. At 60 or 120 frames per second you get more, with less blur.</p>

<h4>2. Four ways to get a</h4>
{fig2}
{table(['Method', 'What you do', 'Strength and weakness'], ['Rough', 'a = 2(d_f − d_i)/(t_f − t_i)²', 'Quick, but uses only two points and needs release from rest exactly at t_i'], ['Quadratic fit', 'fit y = At² + Bt + C; a = 2A', 'Uses all points, and does not need v = 0 at the start'], ['Slope of v(t)', 'linear fit of v; a = slope', 'Uses all points; shows clearly if a is constant'], ['Derivative of v', 'average the a column', 'Very noisy; leave out the first and last frames'])}
<p>B in the quadratic fit is the velocity at t = 0 and C the position. If you started the clock a frame late, B is not zero, and the rough method is wrong while the fit is still right.</p>

<h4>3. How good is the result?</h4>
{eq('% error = |a − 9.80|/9.80 × 100')}
<p>Compare the <b>average</b> of your trials with the accepted value, and state the spread as well: the standard deviation s of the trials, and s/√n for the uncertainty of their mean. If the accepted value is within about two such uncertainties, your result agrees with it.</p>
{fig3}
<h4>4. Where errors come from</h4>
{table(['Source', 'Effect on a', 'What helps'], ['Yardsticks farther from the camera than the ball', 'all distances too large, a too large', 'same distance as the ball; stand far back and zoom'], ['Yardstick tilted in the picture', 'scale wrong by a constant factor', 'hang it or use a level'], ['Motion blur', 'random scatter, worse near the end', 'more light, shorter exposure'], ['Air drag', 'a too small, worse for a light, large ball', 'denser ball, shorter drop'], ['Clock starts before release', 'rough method too small', 'use a fit'])}
<p>“Human error” is not an answer. Name the cause, say <b>which way</b> it pushes a, and estimate how much.</p>

<h4>5. How big is drag?</h4>
<p>Drag is ½ρC_d A v², with C_d about 0.5 for a ball. The acceleration is g reduced by drag/m. A light ball with a large area loses more. This is also why the velocity graph of a light ball bends slightly toward the end instead of staying straight.</p>

<h4>6. Worked examples</h4>
''' + ex(1, 'Rough method', 'The ball falls from 0.000 to 1.795 m in 0.607 s.', f'a = 2(1.795)/(0.607)² = <b>{3.59 / .607 ** 2:.2f} m/s²</b>. % error = {abs(3.59 / .607 ** 2 - 9.8) / 9.8 * 100:.1f}%.') \
 + ex(2, 'One frame matters', 'In Example 1 the release was really one frame (0.033 s) earlier than the clock says. What would the rough method give with the correct time?', f't = 0.640 s: a = 3.59/0.4096 = <b>{3.59 / .4096:.2f} m/s²</b>. One frame changes a by 10%, since t is squared. The fit does not care when t = 0 is.') \
 + ex(3, 'Quadratic fit', 'A fit gives y = 4.86t² + 0.12t + 0.003 (SI). Read off a, the starting velocity, and the % error.', f'a = 2(4.86) = <b>9.72 m/s²</b>; v₀ = <b>0.12 m/s</b>, so the ball was already moving at t = 0. Error {.08 / 9.8 * 100:.1f}%.') \
 + ex(4, 'Velocity from positions', 'At t = 0.300, 0.333 and 0.367 s the positions are 0.441, 0.544 and 0.659 m. Find v at the middle time.', f'v ≈ (0.659 − 0.441)/(0.067) = <b>{.218 / .067:.2f} m/s</b>. Theory: 9.8(0.333) = 3.26 m/s.') \
 + ex(5, 'A wrong scale', 'You enter the yardsticks as 2.00 m instead of 1.829 m. What happens to a?', f'All lengths are 2.00/1.829 = 1.093 times too large, and so is a: <b>{9.8 * 2 / 1.829:.1f} m/s²</b>, a 9.3% error that no number of trials will remove.') \
 + ex(6, 'Averaging trials', 'Three trials give 9.72, 9.85 and 9.65 m/s².', f'Mean 9.74. s = {math.sqrt(((9.72 - 9.74) ** 2 + (9.85 - 9.74) ** 2 + (9.65 - 9.74) ** 2) / 2):.2f}, s/√3 = {math.sqrt(((9.72 - 9.74) ** 2 + (9.85 - 9.74) ** 2 + (9.65 - 9.74) ** 2) / 2) / math.sqrt(3):.2f}. Result: <b>9.74 ± 0.06 m/s²</b>. 9.80 is one uncertainty away: agreement.') \
 + ex(7, 'Estimating drag', 'A ball of mass 0.43 kg and radius 0.11 m moves at 5.0 m/s near the floor. By how much does drag reduce its acceleration then?', f'A = π(0.11)² = 0.038 m². Drag = ½(1.2)(0.5)(0.038)(25) = {.5 * 1.2 * .5 * math.pi * .0121 * 25:.2f} N. Divide by m: <b>{.5 * 1.2 * .5 * math.pi * .0121 * 25 / .43:.2f} m/s²</b>, about 7% at the end of the fall, but on average over the fall only about half of that.') + f'''
<h4>7. Writing it up</h4>
{ul('<b>Data and results:</b> tables with units, graphs with fits, one table that compares the methods.', '<b>Background and process:</b> what you did, in enough detail that someone could repeat it, and the equations you used.', '<b>Error analysis:</b> % error, spread, named causes with a direction and a size.', '<b>Theory:</b> why the graph shapes had to come out as they did, and what drag would change.')}
<p>Round at the end, to the precision your data support. Three significant figures is as much as a video gives.</p>

<h4>8. Common mistakes</h4>
{ul('Using the coefficient A as the acceleration. a = 2A.', 'Including frames after the bounce or before the release in the fit.', 'Changing the tracked point from the center to the edge of the ball halfway down.', 'Mixing yards, feet and meters. 1 yd = 0.9144 m.', 'Dropping a trial only because its value looks bad.')}
<h4>9. Check yourself</h4>
{ul('Does the mass of the ball matter without air? (No.)', 'Your v(t) line does not pass through the origin. Is the slope still g? (Yes; the intercept is the velocity at t = 0.)', 'If + were up instead of down, what would change? (The signs of v and a, not the size.)', 'Which method would you trust most, and why? (The fits: they use every point and need no assumption about the start.)')}
<h4>Summary</h4>
<p>Film with a still, level camera and a scale beside the ball. Get a from the rough formula, from a quadratic fit (a = 2A), from the slope of v(t), and from the derivative. Fits beat two-point methods. Report the mean, the spread and the % error, and explain each error by its cause, direction and size.</p>
'''
finish('lab', html)
