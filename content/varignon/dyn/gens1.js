    // ================= Ch 1 · Introduction =================
    P(['dyintro'], 'both', 'Weight and mass in both unit systems', () => {
        const W = pr([120, 135, 150, 160, 175, 180, 200, 220, 250, 322, 400, 500, 644, 800, 1000, 1500, 2400, 3220, 4000, 6440]), m = W / 32.2, N = W * 4.4482, kg = N / 9.81;
        return { tag: 'Units', statement: `A test rig weighs ${sp('amb', W + ' lb')} at the earth’s surface. Find its mass in slugs, its weight in newtons and its mass in kilograms (1 lb = 4.4482 N).`,
            givens: [`W = ${W} lb`, 'g = 32.2 ft/sec² = 9.81 m/s²', '1 lb = 4.4482 N'], required: ['m (slug)', 'W (N)', 'm (kg)'], eqs: ['m = W/g', 'W (N) = 4.4482 W (lb)', 'm = W/g (SI)'],
            inputs: [inp('m', 'm', 'slug', m, 'W/32.2'), inp('N', 'W', 'N', N, '× 4.4482'), inp('kg', 'm', 'kg', kg, 'N/9.81')],
            setup: ['Mass in U.S. units is in slugs: m = W/g with g = 32.2 ft/sec².', 'Convert the force, then divide by 9.81 m/s² for kilograms.'],
            steps: [`m = ${W}/32.2 = <b>${s3(m)} slug</b>`, `W = ${W}(4.4482) = <b>${s3(N)} N</b>`, `m = ${s3(N)}/9.81 = <b>${s3(kg)} kg</b>`],
            draw: () => ground(120, 620, 300) + block(300, 200, 140, 100, 'rig') + ar(370, 250, 370, 340, CL.amb) + tx(385, 330, `W = ${W} lb`, CL.amb, 13, 'start') + card(['Mass is the same everywhere', 'weight depends on g'], 470, 40) };
    });
    P(['dyintro'], 'both', 'Gravity and weight at altitude', () => {
        const h = pr([200, 400, 800, 1200, 2000, 5000]), m = pr([500, 1200, 2500, 80]), g0 = 9.825, R = 6371, gh = g0 * R * R / ((R + h) * (R + h)), W = m * gh;
        return { tag: 'Gravitation', statement: `A ${sp('sky', m + ' kg')} spacecraft is ${sp('amb', h + ' km')} above the earth’s surface. Using g₀ = 9.825 m/s² (absolute, at the surface) and R = 6371 km, find g at that altitude and the gravitational force on the spacecraft.`,
            givens: [`m = ${m} kg`, `h = ${h} km`, 'g₀ = 9.825 m/s²', 'R = 6371 km'], required: ['g at h', 'W at h'], eqs: ['g = g₀R²/(R + h)²', 'W = mg'],
            inputs: [inp('g', 'g', 'm/s²', gh, 'g₀R²/(R+h)²'), inp('W', 'W', 'N', W, 'm g')],
            setup: ['Gravity falls off with the square of the distance from the earth’s center.', 'Kilometers cancel in the ratio R/(R + h).'],
            steps: [`g = 9.825(${R})²/(${R + h})² = <b>${s3(gh)} m/s²</b>`, `W = ${m}(${s3(gh)}) = <b>${s3(W)} N</b> (${s3(100 * gh / g0)}% of the surface value)`],
            draw: () => ci(200, 260, 90, '#0c2a3a', CL.sky) + tx(200, 265, 'earth', CL.sky, 13) + ln(200, 260, 200 + 90 + Math.min(260, h / 20), 260 - Math.min(130, h / 40), CL.dim, 1.5, '5,4') + dot(200 + 90 + Math.min(260, h / 20), 260 - Math.min(130, h / 40), 7, CL.amb) + tx(210 + 90 + Math.min(260, h / 20), 250 - Math.min(130, h / 40), `m = ${m} kg, h = ${h} km`, CL.amb, 12, 'start') + ar(200 + 90 + Math.min(260, h / 20), 260 - Math.min(130, h / 40), 200 + 60 + Math.min(260, h / 20), 260 - Math.min(130, h / 40) + 18, CL.rose) + tx(120, 380 - 30, 'R = 6371 km', CL.mute, 12) };
    });
    P(['dyintro'], 'both', 'Gravitational attraction between two bodies', () => {
        const m1 = pr([20, 50, 100, 250]), m2 = pr([5, 10, 40]), r = pr([0.2, 0.5, 1.0, 1.5]), G = 6.673e-11, F = G * m1 * m2 / (r * r);
        return { tag: 'Gravitation', statement: `Two lead spheres of mass ${sp('sky', m1 + ' kg')} and ${sp('sky', m2 + ' kg')} have centers ${sp('amb', r + ' m')} apart. Find the force each exerts on the other, in nanonewtons.`,
            givens: [`m₁ = ${m1} kg`, `m₂ = ${m2} kg`, `r = ${r} m`, 'G = 6.673 × 10⁻¹¹ m³/(kg·s²)'], required: ['F (nN)'], eqs: ['F = Gm₁m₂/r²'],
            inputs: [inp('F', 'F', 'nN', F * 1e9, 'G m₁m₂/r²')],
            setup: ['Newton’s law of gravitation; equal and opposite on the two bodies.'],
            steps: [`F = 6.673 × 10⁻¹¹(${m1})(${m2})/${r}² = ${s3(F)} N = <b>${s3(F * 1e9)} nN</b>`],
            draw: () => ci(230, 190, 50, '#1e293b', CL.mute) + ci(510, 190, 30, '#1e293b', CL.mute) + tx(230, 195, `${m1} kg`) + tx(510, 195, `${m2} kg`) + ar(290, 190, 340, 190, CL.amb) + ar(470, 190, 420, 190, CL.amb) + ln(230, 270, 510, 270, CL.mute, 1.5) + tx(370, 290, `r = ${r} m`, CL.mute) };
    });

    // ================= Ch 2 · Rectilinear =================
    P(['dyrect'], 'both', 'Constant acceleration: braking distance', () => {
        const vk = pr([54, 72, 90, 108]), v0 = vk / 3.6, a = pr([4, 5, 6, 7]), tr = pr([0.5, 0.75, 1.0]), s1 = v0 * tr, s2 = v0 * v0 / (2 * a), t2 = v0 / a;
        return { tag: 'Constant a', statement: `A driver traveling at ${sp('sky', vk + ' km/h')} sees an obstacle. After a reaction time of ${sp('amb', tr + ' s')} the brakes give a constant deceleration of ${sp('amb', a + ' m/s²')}. Find the total stopping distance and the time from first seeing the obstacle to stopping.`,
            givens: [`v₀ = ${vk} km/h = ${s3(v0)} m/s`, `t_r = ${tr} s`, `a = −${a} m/s²`], required: ['total distance s', 'total time t'], eqs: ['s₁ = v₀t_r', 'v² = v₀² + 2aΔs', 'v = v₀ + at'],
            inputs: [inp('s', 's', 'm', s1 + s2, 'reaction + braking'), inp('t', 't', 's', tr + t2, 't_r + v₀/a')],
            setup: ['During the reaction time the speed is constant.', 'While braking, a is constant: use v² = v₀² + 2aΔs with v = 0.'],
            steps: [`v₀ = ${vk}/3.6 = ${s3(v0)} m/s`, `reaction: s₁ = ${s3(v0)}(${tr}) = ${s3(s1)} m`, `braking: s₂ = v₀²/(2a) = ${s3(v0)}²/(2·${a}) = ${s3(s2)} m, t₂ = ${s3(v0)}/${a} = ${s3(t2)} s`, `s = <b>${s3(s1 + s2)} m</b>, t = <b>${s3(tr + t2)} s</b>`],
            draw: () => { const k = 520 / (s1 + s2); return ground(60, 700, 260) + rc(70, 222, 60, 30, '#0f2236', CL.sky, 6) + ci(85, 256, 6, '#0b1220', CL.mute) + ci(115, 256, 6, '#0b1220', CL.mute) + ar(135, 237, 185, 237, CL.sky) + tx(160, 228, `${vk} km/h`, CL.sky, 12) + ln(100, 300, 100 + s1 * k, 300, CL.amb, 3) + ln(100 + s1 * k, 300, 100 + (s1 + s2) * k, 300, CL.rose, 3) + tx(100 + s1 * k / 2, 322, 'reaction', CL.amb, 12) + tx(100 + s1 * k + s2 * k / 2, 322, 'braking', CL.rose, 12) + rc(100 + (s1 + s2) * k + 6, 200, 18, 60, '#3f1d1d', CL.rose, 3); } };
    });
    P(['dyrect'], 'both', 'Acceleration given as a function of time', () => {
        let k, c, t, v0; do { k = pr([2, 3, 4, 6]); c = pr([0.5, 1, 1.5]); t = pr([2, 3, 4]); v0 = pr([0, 1, 2]); } while (Math.abs(v0 * t + k * t * t / 2 - c * t ** 4 / 12) < 0.3);
        // a = k − c·t² (m/s²), s0 = 0
        const v = v0 + k * t - c * t * t * t / 3, s = v0 * t + k * t * t / 2 - c * t ** 4 / 12;
        return { tag: 'a = f(t)', statement: `A particle moves along a straight line with acceleration ${sp('amb', `a = ${k} − ${c}t²`)} (m/s², t in s). At t = 0 it is at s = 0 with v = ${sp('sky', v0 + ' m/s')}. Find its velocity and position at ${sp('amb', 't = ' + t + ' s')}.`,
            givens: [`a = ${k} − ${c}t² m/s²`, `v₀ = ${v0} m/s, s₀ = 0`, `t = ${t} s`], required: ['v', 's'], eqs: ['v = v₀ + ∫a dt', 's = s₀ + ∫v dt'],
            inputs: [inp('v', 'v', 'm/s', v, '∫a dt'), inp('s', 's', 'm', s, '∫v dt')],
            setup: ['a is a function of time, so integrate directly in time.', `v = ${v0} + ${k}t − ${c}t³/3; s = ${v0}t + ${k}t²/2 − ${c}t⁴/12.`],
            steps: [`v = ${v0} + ${k}(${t}) − ${c}(${t})³/3 = <b>${s3(v)} m/s</b>`, `s = ${v0}(${t}) + ${k}(${t})²/2 − ${c}(${t})⁴/12 = <b>${s3(s)} m</b>`],
            draw: () => plot([{ pts: fpts(x => k - c * x * x, 0, t * 1.2), col: CL.amb, lab: [t * 0.1, k * 0.9, 'a(t)'] }, { vl: [t, k - c * t * t] }], { x0: 0, x1: t * 1.25, y0: Math.min(0, k - c * t * t * 1.44) * 1.1, y1: k * 1.2, xl: 't (s)', yl: 'a (m/s²)', xt: [t], yt: [k] }) };
    });
    P(['dyrect'], 'both', 'Velocity-dependent deceleration (drag)', () => {
        const k = pr([0.002, 0.004, 0.005, 0.01]), v0 = pr([30, 40, 50, 60]), v1 = v0 / pr([2, 3, 4]);
        // a = −k v²
        const s = Math.log(v0 / v1) / k, t = (1 / v1 - 1 / v0) / k;
        return { tag: 'a = f(v)', statement: `A boat cuts its engine at ${sp('sky', v0 + ' m/s')} and slows with ${sp('amb', `a = −${k}v²`)} (m/s², v in m/s). Find the distance and the time it takes to slow to ${sp('sky', s3(v1) + ' m/s')}.`,
            givens: [`a = −${k}v²`, `v₀ = ${v0} m/s`, `v = ${s3(v1)} m/s`], required: ['distance s', 'time t'], eqs: ['v dv = a ds', 'dt = dv/a'],
            inputs: [inp('s', 's', 'm', s, 'ds = v dv/a'), inp('t', 't', 's', t, 'dt = dv/a')],
            setup: ['a depends on v: separate variables.', 'Distance: ds = v dv/(−kv²) = −dv/(kv) → s = (1/k) ln(v₀/v).', 'Time: dt = dv/(−kv²) → t = (1/k)(1/v − 1/v₀).'],
            steps: [`s = (1/${k}) ln(${v0}/${s3(v1)}) = <b>${s3(s)} m</b>`, `t = (1/${k})(1/${s3(v1)} − 1/${v0}) = <b>${s3(t)} s</b>`],
            draw: () => plot([{ pts: fpts(x => v0 / (1 + k * v0 * x), 0, t * 1.2), col: CL.sky, lab: [t * 0.05, v0 * 1.02, 'v(t)'] }, { dot: [t, v1, `${s3(v1)} m/s`] }], { x0: 0, x1: t * 1.25, y0: 0, y1: v0 * 1.15, xl: 't (s)', yl: 'v (m/s)', xt: [t], yt: [v0] }) };
    });
    P(['dyrect'], 'both', 'Position-dependent acceleration', () => {
        const k = pr([1, 4, 9, 16, 25, 36, 49, 64, 100]), x0 = rnd(0.10, 0.60, 0.05), x1 = 0;
        // a = −k x (spring-like); released from rest at x0: v at x=0
        const v = Math.sqrt(k) * x0;
        return { tag: 'a = f(s)', statement: `A slider is released from rest at ${sp('amb', `x = ${x0} m`)} and moves with acceleration ${sp('amb', `a = −${k}x`)} (m/s², x in m). Find its speed as it passes x = 0 and the maximum acceleration.`,
            givens: [`a = −${k}x`, `x₀ = ${x0} m, v₀ = 0`], required: ['v at x = 0', '|a|max'], eqs: ['v dv = a dx', '½(v² − v₀²) = ∫a dx'],
            inputs: [inp('v', 'v', 'm/s', v, '√k x₀'), inp('a', '|a|max', 'm/s²', k * x0, 'k x₀')],
            setup: ['a depends on position: use v dv = a dx.', `½v² = ∫ from ${x0} to 0 of (−${k}x) dx = ½(${k})(${x0})².`],
            steps: [`v² = ${k}(${x0})² → v = <b>${s3(v)} m/s</b>`, `|a| is largest at the end points: ${k}(${x0}) = <b>${s3(k * x0)} m/s²</b>`],
            draw: () => ground(100, 640, 260) + wall(140, 140, 260) + spring(140, 210, 300 + x0 * 300, 210) + block(300 + x0 * 300, 175, 70, 70, 'm') + ln(370, 270, 370, 290, CL.mute) + tx(370, 306, 'x = 0', CL.mute, 12) + ar(370, 300, 370 + x0 * 300, 300, CL.amb, 2) + tx(370 + x0 * 150, 320, `x₀ = ${x0} m`, CL.amb, 12) };
    });
    P(['dyrect'], 'both', 'Area under a v–t graph', () => {
        const vm = pr([12, 15, 18, 20]), t1 = pr([4, 5, 6]), t2 = t1 + pr([8, 10, 12]), t3 = t2 + pr([3, 4, 5]);
        const s = 0.5 * vm * t1 + vm * (t2 - t1) + 0.5 * vm * (t3 - t2), a1 = vm / t1, a3 = -vm / (t3 - t2);
        return { tag: 'Graphs', statement: `A train starts from rest, accelerates uniformly to ${sp('sky', vm + ' m/s')} in ${sp('amb', t1 + ' s')}, runs at that speed until t = ${sp('amb', t2 + ' s')}, then brakes uniformly to rest at t = ${sp('amb', t3 + ' s')}. Find the distance traveled and the braking deceleration.`,
            givens: [`v_max = ${vm} m/s`, `t₁ = ${t1} s, t₂ = ${t2} s, t₃ = ${t3} s`], required: ['distance s', 'braking a'], eqs: ['Δs = area under v–t', 'a = slope of v–t'],
            inputs: [inp('s', 's', 'm', s, 'trapezoid area'), inp('a', 'a (braking)', 'm/s²', a3, 'slope, negative')],
            setup: ['The v–t graph is a trapezoid; its area is the distance.', 'Each straight segment has a constant slope = acceleration.'],
            steps: [`s = ½(${vm})(${t1}) + ${vm}(${t2 - t1}) + ½(${vm})(${t3 - t2}) = <b>${s3(s)} m</b>`, `braking a = −${vm}/${t3 - t2} = <b>${s3(a3)} m/s²</b> (start-up a = ${s3(a1)} m/s²)`],
            draw: () => plot([{ pts: [[0, 0], [t1, vm], [t2, vm], [t3, 0]], col: CL.sky }, { area: [[0, 0], [t1, vm], [t2, vm], [t3, 0]] }, { lab: [t2 * 0.45, vm * 0.45, 'area = distance', 'middle'], col: CL.mute }], { x0: 0, x1: t3 * 1.1, y0: 0, y1: vm * 1.25, xl: 't (s)', yl: 'v (m/s)', xt: [t1, t2, t3], yt: [vm] }) };
    });

    // ================= Ch 2 · x-y and projectiles =================
    P(['dyxy'], '2D', 'Projectile from a height', () => {
        const v0 = pr([15, 18, 20, 24]), th = pr([20, 30, 35, 40]), h = pr([10, 15, 20, 30]);
        const vx = v0 * cos(th * D), vy = v0 * sin(th * D), t = (vy + sq(vy * vy + 2 * g * h)) / g, x = vx * t, vyf = vy - g * t, v = sq(vx * vx + vyf * vyf);
        return { tag: 'Projectile', statement: `A ball is thrown from the top of a ${sp('amb', h + ' m')} wall at ${sp('sky', v0 + ' m/s')}, ${sp('sky', th + '°')} above the horizontal. Find how far from the base of the wall it lands, the time of flight and its speed at impact.`,
            givens: [`v₀ = ${v0} m/s`, `θ = ${th}°`, `h = ${h} m`, 'g = 9.81 m/s²'], required: ['x', 't', 'v at impact'], eqs: ['x = (v₀cos θ)t', 'y = h + (v₀sin θ)t − ½gt²', 'v_y = v₀sin θ − gt'],
            inputs: [inp('x', 'x', 'm', x, 'vₓ t'), inp('t', 't', 's', t, 'y = 0'), inp('v', 'v', 'm/s', v, '√(vₓ² + v_y²)')],
            setup: ['x and y motions are independent; a_y = −g, aₓ = 0.', 'Landing: y = 0 → solve the quadratic, keep the positive root.'],
            steps: [`vₓ = ${v0} cos ${th}° = ${s3(vx)} m/s, v_y0 = ${s3(vy)} m/s`, `0 = ${h} + ${s3(vy)}t − 4.905t² → t = <b>${s3(t)} s</b>`, `x = ${s3(vx)}(${s3(t)}) = <b>${s3(x)} m</b>`, `v_y = ${s3(vy)} − 9.81(${s3(t)}) = ${s3(vyf)} m/s → v = <b>${s3(v)} m/s</b>`],
            draw: () => { const k = Math.min(480 / x, 200 / (h + vy * vy / (2 * g))), X = (q) => 130 + q * k, Y = (q) => 320 - q * k; return ground(60, 700, 320) + rc(80, Y(h), 50, h * k, '#1e293b', CL.mute, 2) + pl(fpts(tt => tt, 0, t).map(([, tt]) => [X(vx * tt), Y(h + vy * tt - 4.905 * tt * tt)]), CL.teal, 2.5, 'none', '6,5') + ar(X(0), Y(h), X(0) + 60 * cos(th * D), Y(h) - 60 * sin(th * D), CL.sky) + tx(X(0) + 70, Y(h) - 50, `${v0} m/s, ${th}°`, CL.sky, 12, 'start') + tx(100, Y(h / 2), `${h} m`, CL.mute, 12, 'end') + dot(X(x), 320, 5) + tx(X(x), 345, 'x = ?', CL.amb, 12); } };
    });
    P(['dyxy'], '2D', 'Projectile over level ground: range and height', () => {
        const v0 = pr([20, 25, 30, 35]), th = pr([25, 35, 45, 55, 65]), R = v0 * v0 * sin(2 * th * D) / g, H = (v0 * sin(th * D)) ** 2 / (2 * g), t = 2 * v0 * sin(th * D) / g;
        return { tag: 'Projectile', statement: `A ball is kicked from level ground at ${sp('sky', v0 + ' m/s')} and ${sp('sky', th + '°')} above horizontal. Ignoring air resistance, find the range, the maximum height and the time of flight.`,
            givens: [`v₀ = ${v0} m/s`, `θ = ${th}°`], required: ['R', 'h_max', 't'], eqs: ['R = v₀²sin 2θ/g', 'h = (v₀sin θ)²/(2g)', 't = 2v₀sin θ/g'],
            inputs: [inp('R', 'R', 'm', R, 'v₀² sin 2θ / g'), inp('H', 'h_max', 'm', H, 'v_y0²/2g'), inp('t', 't', 's', t, '2 v_y0 / g')],
            setup: ['Launch and landing heights are equal, so the level-ground results apply.'],
            steps: [`R = ${v0}² sin ${2 * th}°/9.81 = <b>${s3(R)} m</b>`, `h = (${v0} sin ${th}°)²/(2·9.81) = <b>${s3(H)} m</b>`, `t = 2(${s3(v0 * sin(th * D))})/9.81 = <b>${s3(t)} s</b>`],
            draw: () => { const k = Math.min(520 / R, 220 / H), X = (q) => 110 + q * k, Y = (q) => 310 - q * k; return ground(60, 700, 310) + pl(fpts(x => x, 0, R).map(([x]) => [X(x), Y(x * tan(th * D) - g * x * x / (2 * (v0 * cos(th * D)) ** 2))]), CL.teal, 2.5) + ar(X(0), Y(0), X(0) + 60 * cos(th * D), Y(0) - 60 * sin(th * D), CL.sky) + angLab(X(0), Y(0), 30, 0, th, th + '°') + ln(X(R / 2), Y(H), X(R / 2), 310, CL.dim, 1.5, '4,4') + tx(X(R / 2) + 8, Y(H / 2), 'h', CL.mute, 12, 'start') + tx(X(R / 2), 335, 'R', CL.amb, 13); } };
    });
    P(['dyxy'], '2D', 'Velocity and acceleration from x(t) and y(t)', () => {
        const A = pr([2, 3, 4]), B = pr([1, 2, 3]), t = pr([1, 1.5, 2, 2.5]);
        // x = A t², y = B t³ − 2t
        const vx = 2 * A * t, vy = 3 * B * t * t - 2, ax = 2 * A, ay = 6 * B * t, v = sq(vx * vx + vy * vy), a = sq(ax * ax + ay * ay), th = Math.atan2(vy, vx) / D;
        return { tag: 'x(t), y(t)', statement: `A particle moves in the x-y plane with ${sp('sky', `x = ${A}t²`)} and ${sp('sky', `y = ${B}t³ − 2t`)} (m, t in s). At ${sp('amb', 't = ' + t + ' s')} find its speed, the direction of travel measured from the x-axis and the magnitude of its acceleration.`,
            givens: [`x = ${A}t² m`, `y = ${B}t³ − 2t m`, `t = ${t} s`], required: ['v', 'θ', 'a'], eqs: ['vₓ = ẋ, v_y = ẏ', 'aₓ = ẍ, a_y = ÿ', 'tan θ = v_y/vₓ'],
            inputs: [inp('v', 'v', 'm/s', v, '√(ẋ² + ẏ²)'), inp('th', 'θ', '°', th, 'atan(v_y/vₓ)'), inp('a', 'a', 'm/s²', a, '√(ẍ² + ÿ²)')],
            setup: [`ẋ = ${2 * A}t, ẏ = ${3 * B}t² − 2; ẍ = ${2 * A}, ÿ = ${6 * B}t.`],
            steps: [`vₓ = ${s3(vx)}, v_y = ${s3(vy)} m/s → v = <b>${s3(v)} m/s</b>`, `θ = atan(${s3(vy)}/${s3(vx)}) = <b>${s3(th)}°</b>`, `aₓ = ${ax}, a_y = ${s3(ay)} → a = <b>${s3(a)} m/s²</b>`],
            draw: () => { const tm = t * 1.25, xs = fpts(q => q, 0, tm).map(([q]) => [A * q * q, B * q ** 3 - 2 * q]), xm = Math.max(...xs.map(p => p[0])), ymn = Math.min(...xs.map(p => p[1])), ymx = Math.max(...xs.map(p => p[1])); const kx = 420 / xm, ky = 260 / (ymx - ymn), k = Math.min(kx, ky), X = (q) => 120 + q * k, Y = (q) => 320 - (q - ymn) * k, px = A * t * t, py = B * t ** 3 - 2 * t; return ln(100, Y(0), 620, Y(0), CL.mute, 1.5) + ln(X(0), 330, X(0), 30, CL.mute, 1.5) + tx(630, Y(0) + 4, 'x', CL.mute, 12, 'start') + tx(X(0), 22, 'y', CL.mute, 12) + pl(xs.map(([a_, b_]) => [X(a_), Y(b_)]), CL.teal) + dot(X(px), Y(py), 5) + ar(X(px), Y(py), X(px) + 60 * vx / v, Y(py) - 60 * vy / v, CL.sky) + tx(X(px) + 64 * vx / v, Y(py) - 64 * vy / v - 6, 'v', CL.sky, 13) + ar(X(px), Y(py), X(px) + 50 * ax / a, Y(py) - 50 * ay / a, CL.rose) + tx(X(px) + 54 * ax / a + 6, Y(py) - 54 * ay / a, 'a', CL.rose, 13, 'start'); } };
    });

    // ================= Ch 2 · n-t =================
    P(['dynt'], '2D', 'Car on a curve: total acceleration', () => {
        const vk = pr([54, 72, 90, 100]), v = vk / 3.6, rho = pr([80, 120, 150, 200, 250]), at = pr([-2, -1.5, 1, 1.5, 2.5]), an = v * v / rho, a = sq(an * an + at * at);
        return { tag: 'n-t', statement: `A car travels around a curve of radius ${sp('amb', rho + ' m')}. At the instant its speed is ${sp('sky', vk + ' km/h')}, it is ${at < 0 ? 'braking' : 'speeding up'} at ${sp('amb', Math.abs(at) + ' m/s²')}. Find the normal acceleration and the magnitude of the total acceleration.`,
            givens: [`ρ = ${rho} m`, `v = ${vk} km/h = ${s3(v)} m/s`, `aₜ = ${at} m/s²`], required: ['aₙ', 'a'], eqs: ['aₙ = v²/ρ', 'a = √(aₙ² + aₜ²)'],
            inputs: [inp('an', 'aₙ', 'm/s²', an, 'v²/ρ'), inp('a', 'a', 'm/s²', a, '√(aₙ² + aₜ²)')],
            setup: ['Convert km/h to m/s (÷ 3.6).', 'aₙ points toward the center of curvature; aₜ along or against the velocity.'],
            steps: [`v = ${vk}/3.6 = ${s3(v)} m/s`, `aₙ = ${s3(v)}²/${rho} = <b>${s3(an)} m/s²</b>`, `a = √(${s3(an)}² + ${at}²) = <b>${s3(a)} m/s²</b>`],
            draw: () => { const cx = 370, cy = 360, R = 260, a0 = 60; return arc(cx, cy, R + 24, 30, 150, CL.dim, 1.5) + arc(cx, cy, R - 24, 30, 150, CL.dim, 1.5) + arc(cx, cy, R, 30, 150, CL.mute, 1.5) + dot(cx, cy - 2, 4, CL.mute) + tx(cx + 10, cy - 10, 'center', CL.mute, 11, 'start') + (() => { const px = cx + R * cos(a0 * D), py = cy - R * sin(a0 * D), tx_ = -sin(a0 * D), ty_ = -cos(a0 * D); return rc(px - 16, py - 10, 32, 20, '#0f2236', CL.sky, 5) + ar(px, py, px + 70 * cos((a0 + 90) * D), py - 70 * sin((a0 + 90) * D), CL.sky) + tx(px + 80 * cos((a0 + 90) * D), py - 80 * sin((a0 + 90) * D), 'v', CL.sky, 13) + ar(px, py, px - 60 * cos(a0 * D), py + 60 * sin(a0 * D), CL.rose) + tx(px - 70 * cos(a0 * D) + 4, py + 70 * sin(a0 * D) + 6, 'aₙ', CL.rose, 13, 'start') + ln(px, py, cx, cy, CL.dim, 1, '4,4') + tx((px + cx) / 2 + 12, (py + cy) / 2, `ρ = ${rho} m`, CL.mute, 12, 'start'); })(); } };
    });
    P(['dynt'], '2D', 'Speed from the total acceleration on a circle', () => {
        const r = pr([40, 60, 75, 100]), at = pr([1.5, 2, 3]), a = at + pr([2, 3, 4, 5]), an = sq(a * a - at * at), v = sq(an * r);
        return { tag: 'n-t', statement: `A cart moves on a circular track of radius ${sp('amb', r + ' m')} and speeds up at a constant ${sp('amb', at + ' m/s²')}. At the instant its total acceleration is ${sp('rose', s3(a) + ' m/s²')}, find its speed and the angle between the acceleration and the velocity.`,
            givens: [`r = ${r} m`, `aₜ = ${at} m/s²`, `a = ${s3(a)} m/s²`], required: ['v', 'angle between a and v'], eqs: ['a² = aₙ² + aₜ²', 'aₙ = v²/r', 'tan φ = aₙ/aₜ'],
            inputs: [inp('v', 'v', 'm/s', v, '√(aₙ r)'), inp('phi', 'φ', '°', Math.atan2(an, at) / D, 'atan(aₙ/aₜ)')],
            setup: ['Find aₙ from the total: aₙ = √(a² − aₜ²).', 'Then v = √(aₙ r). The angle from v is atan(aₙ/aₜ).'],
            steps: [`aₙ = √(${s3(a)}² − ${at}²) = ${s3(an)} m/s²`, `v = √(${s3(an)}(${r})) = <b>${s3(v)} m/s</b>`, `φ = atan(${s3(an)}/${at}) = <b>${s3(Math.atan2(an, at) / D)}°</b>`],
            draw: () => { const cx = 260, cy = 190, R = 130, px = cx + R, py = cy, phi = Math.atan2(an, at); return ci(cx, cy, R, 'none', CL.mute, 1.5) + dot(cx, cy, 4, CL.mute) + ln(cx, cy, px, py, CL.dim, 1, '4,4') + tx(cx + R / 2, cy - 8, `r = ${r} m`, CL.mute, 12) + rc(px - 12, py - 9, 24, 18, '#0f2236', CL.sky, 4) + ar(px, py, px, py - 90, CL.sky) + tx(px + 10, py - 92, 'v', CL.sky, 13, 'start') + ar(px, py, px - 90 * sin(phi), py - 90 * cos(phi), CL.rose) + tx(px - 96 * sin(phi) - 6, py - 96 * cos(phi), 'a', CL.rose, 13, 'end') + card(['aₜ along v (speeding up)', 'aₙ toward the center'], 450, 60); } };
    });
    P(['dynt'], '2D', 'Radius of curvature of a projectile path', () => {
        const v0 = pr([20, 25, 30]), th = pr([30, 40, 50, 60]), t = pr([0.5, 1.0, 1.5]);
        const vx = v0 * cos(th * D), vy = v0 * sin(th * D) - g * t, v = sq(vx * vx + vy * vy), an = g * vx / v, rho = v * v / an, at = -g * vy / v;
        return { tag: 'n-t', statement: `A projectile is launched at ${sp('sky', v0 + ' m/s')}, ${sp('sky', th + '°')} above horizontal. At ${sp('amb', 't = ' + t + ' s')} find the tangential and normal components of its acceleration and the radius of curvature of the path.`,
            givens: [`v₀ = ${v0} m/s`, `θ = ${th}°`, `t = ${t} s`, 'a = g downward'], required: ['aₜ', 'aₙ', 'ρ'], eqs: ['aₜ = a·eₜ', 'aₙ = v²/ρ', 'eₜ = v/|v|'],
            inputs: [inp('at', 'aₜ', 'm/s²', at, 'g along −v'), inp('an', 'aₙ', 'm/s²', an, 'g ⟂ v'), inp('rho', 'ρ', 'm', rho, 'v²/aₙ')],
            setup: ['The only acceleration is g, straight down. Split it along and across the velocity.', 'aₜ = −g v_y/v, aₙ = g vₓ/v, then ρ = v²/aₙ.'],
            steps: [`vₓ = ${s3(vx)}, v_y = ${s3(vy)} m/s, v = ${s3(v)} m/s`, `aₜ = −9.81(${s3(vy)})/${s3(v)} = <b>${s3(at)} m/s²</b>`, `aₙ = 9.81(${s3(vx)})/${s3(v)} = <b>${s3(an)} m/s²</b>`, `ρ = ${s3(v)}²/${s3(an)} = <b>${s3(rho)} m</b>`],
            draw: () => { const tf = 2 * v0 * sin(th * D) / g, R = vx * tf, H = (v0 * sin(th * D)) ** 2 / (2 * g), k = Math.min(500 / R, 230 / H), X = (q) => 110 + q * k, Y = (q) => 310 - q * k, px = vx * t, py = v0 * sin(th * D) * t - 4.905 * t * t; return ground(60, 700, 310) + pl(fpts(q => q, 0, tf).map(([q]) => [X(vx * q), Y(v0 * sin(th * D) * q - 4.905 * q * q)]), CL.teal, 2, 'none', '6,5') + dot(X(px), Y(py), 5) + ar(X(px), Y(py), X(px) + 60 * vx / v, Y(py) - 60 * vy / v, CL.sky) + tx(X(px) + 66 * vx / v, Y(py) - 66 * vy / v - 4, 'v', CL.sky, 13) + ar(X(px), Y(py), X(px), Y(py) + 60, CL.rose) + tx(X(px) + 8, Y(py) + 60, 'g', CL.rose, 13, 'start'); } };
    });

    // ================= Ch 2 · polar =================
    P(['dypolar'], '2D', 'Collar sliding on a rotating rod', () => {
        const r = pr([0.3, 0.4, 0.5, 0.6]), rd = pr([0.4, 0.6, 0.8, 1.2]), rdd = pr([0, -0.5, 1.5]), w = pr([2, 3, 4, 5]), al = pr([0, 2, -1.5]);
        const vr = rd, vt = r * w, v = sq(vr * vr + vt * vt), ar_ = rdd - r * w * w, at = r * al + 2 * rd * w, a = sq(ar_ * ar_ + at * at);
        return { tag: 'r-θ', statement: `A collar slides along a rod that rotates about a fixed pivot O. At the instant shown ${sp('sky', `r = ${r} m`)}, ${sp('sky', `ṙ = ${rd} m/s`)}, ${sp('sky', `r̈ = ${rdd} m/s²`)}, ${sp('amb', `θ̇ = ${w} rad/s`)} and ${sp('amb', `θ̈ = ${al} rad/s²`)}. Find the radial and transverse acceleration components and the magnitudes of v and a.`,
            givens: [`r = ${r} m, ṙ = ${rd} m/s, r̈ = ${rdd} m/s²`, `θ̇ = ${w} rad/s, θ̈ = ${al} rad/s²`], required: ['aᵣ', 'a_θ', 'v', 'a'], eqs: ['vᵣ = ṙ, v_θ = rθ̇', 'aᵣ = r̈ − rθ̇²', 'a_θ = rθ̈ + 2ṙθ̇'],
            inputs: [inp('ar', 'aᵣ', 'm/s²', ar_, 'r̈ − rθ̇²'), inp('at', 'a_θ', 'm/s²', at, 'rθ̈ + 2ṙθ̇'), inp('v', 'v', 'm/s', v, '√(ṙ² + (rθ̇)²)'), inp('a', 'a', 'm/s²', a, '√(aᵣ² + a_θ²)')],
            setup: ['Polar coordinates centered at the pivot O.', 'Keep the −rθ̇² and 2ṙθ̇ terms.'],
            steps: [`vᵣ = ${rd}, v_θ = ${r}(${w}) = ${s3(vt)} → v = <b>${s3(v)} m/s</b>`, `aᵣ = ${rdd} − ${r}(${w})² = <b>${s3(ar_)} m/s²</b>`, `a_θ = ${r}(${al}) + 2(${rd})(${w}) = <b>${s3(at)} m/s²</b>`, `a = <b>${s3(a)} m/s²</b>`],
            draw: () => { const O = [180, 280], th = 35 * D, Lr = 360, k = 400; const px = O[0] + r * k * cos(th), py = O[1] - r * k * sin(th); return ci(O[0], O[1], 8, '#0b1220', CL.mute) + tx(O[0] - 14, O[1] + 20, 'O', CL.mute, 13) + ln(O[0], O[1], O[0] + Lr * cos(th), O[1] - Lr * sin(th), CL.mute, 5) + rc(px - 18, py - 12, 36, 24, '#0f2236', CL.sky, 4).replace('<rect', `<rect transform="rotate(${-35} ${px} ${py})"`) + ar(px, py, px + 70 * cos(th), py - 70 * sin(th), CL.teal) + tx(px + 80 * cos(th), py - 80 * sin(th), 'eᵣ', CL.teal, 13) + ar(px, py, px - 60 * sin(th), py - 60 * cos(th), CL.vio) + tx(px - 70 * sin(th), py - 70 * cos(th), 'e_θ', CL.vio, 13) + rotArrow(O[0], O[1], 40, true, CL.amb, 'θ̇') + ln(O[0], O[1], O[0] + 120, O[1], CL.dim, 1.5, '4,4') + angLab(O[0], O[1], 70, 0, 35, 'θ'); } };
    });
    P(['dypolar'], '2D', 'Radar tracking in polar coordinates', () => {
        const r = pr([3000, 4000, 5000, 6000]), th = pr([30, 40, 50]), v = pr([150, 200, 250]), phi = 0; // plane flying horizontally at speed v, to the left toward tracking station? use horizontal flight away
        const vr = v * cos(th * D), vt = -v * sin(th * D), thd = vt / r, rd = vr;
        return { tag: 'r-θ', statement: `A radar station tracks an airplane flying horizontally away from it at a constant ${sp('sky', v + ' m/s')}. At the instant the line of sight makes ${sp('amb', th + '°')} with the horizontal, the range is ${sp('amb', `r = ${r} m`)}. Find ṙ and θ̇ at that instant.`,
            givens: [`v = ${v} m/s horizontal`, `r = ${r} m`, `θ = ${th}°`], required: ['ṙ', 'θ̇'], eqs: ['vᵣ = ṙ = v cos θ', 'v_θ = rθ̇ = −v sin θ'],
            inputs: [inp('rd', 'ṙ', 'm/s', rd, 'v cos θ'), inp('thd', 'θ̇', 'rad/s', thd, '−v sin θ / r')],
            setup: ['Split the plane’s velocity along the line of sight (eᵣ) and perpendicular to it (e_θ).', 'Flying away horizontally, the angle of the line of sight decreases: θ̇ < 0.'],
            steps: [`ṙ = ${v} cos ${th}° = <b>${s3(rd)} m/s</b>`, `rθ̇ = −${v} sin ${th}° = ${s3(vt)} m/s → θ̇ = <b>${s3(thd)} rad/s</b>`],
            draw: () => { const O = [140, 320], L_ = 330, px = O[0] + L_ * cos(th * D), py = O[1] - L_ * sin(th * D); return ground(60, 700, 320) + pg([[O[0] - 14, O[1]], [O[0] + 14, O[1]], [O[0], O[1] - 22]], '#1e293b', CL.mute) + ln(O[0], O[1] - 20, px, py, CL.dim, 1.5, '6,4') + tx((O[0] + px) / 2 - 10, (O[1] + py) / 2 - 10, `r = ${r} m`, CL.mute, 12, 'end') + pg([[px - 24, py], [px + 20, py - 4], [px + 26, py], [px + 20, py + 4]], '#0f2236', CL.sky) + ar(px, py, px + 90, py, CL.sky) + tx(px + 96, py + 4, `${v} m/s`, CL.sky, 12, 'start') + angLab(O[0], O[1] - 20, 60, 0, th, th + '°'); } };
    });
    P(['dypolar'], '2D', 'Pin in a rotating slot with r(θ)', () => {
        const b = pr([0.2, 0.25, 0.3]), c = pr([0.1, 0.15]), w = pr([2, 3, 4]), th = pr([30, 45, 60]);
        // r = b + c sinθ? use r = b + c cos θ, θ̇ constant
        const r = b + c * cos(th * D), rd = -c * sin(th * D) * w, rdd = -c * cos(th * D) * w * w, ar_ = rdd - r * w * w, at = 2 * rd * w, a = sq(ar_ * ar_ + at * at);
        return { tag: 'r-θ', statement: `A pin is driven by a slotted arm that turns at a constant ${sp('amb', `θ̇ = ${w} rad/s`)}, while a fixed cam keeps the pin at ${sp('sky', `r = ${b} + ${c} cos θ`)} (m). Find aᵣ, a_θ and the magnitude of the pin’s acceleration when ${sp('amb', `θ = ${th}°`)}.`,
            givens: [`r = ${b} + ${c} cos θ m`, `θ̇ = ${w} rad/s (constant)`, `θ = ${th}°`], required: ['aᵣ', 'a_θ', 'a'], eqs: ['ṙ = −c sin θ·θ̇', 'r̈ = −c cos θ·θ̇² (θ̈ = 0)', 'aᵣ = r̈ − rθ̇²', 'a_θ = rθ̈ + 2ṙθ̇'],
            inputs: [inp('ar', 'aᵣ', 'm/s²', ar_, 'r̈ − rθ̇²'), inp('at', 'a_θ', 'm/s²', at, '2ṙθ̇'), inp('a', 'a', 'm/s²', a, '√(aᵣ² + a_θ²)')],
            setup: ['Differentiate r(θ) with the chain rule, then use the polar acceleration formulas.'],
            steps: [`r = ${s3(r)} m, ṙ = ${s3(rd)} m/s, r̈ = ${s3(rdd)} m/s²`, `aᵣ = ${s3(rdd)} − ${s3(r)}(${w})² = <b>${s3(ar_)} m/s²</b>`, `a_θ = 0 + 2(${s3(rd)})(${w}) = <b>${s3(at)} m/s²</b>`, `a = <b>${s3(a)} m/s²</b>`],
            draw: () => { const O = [260, 190], k = 520; const cam = fpts(q => q, 0, 2 * PI, 90).map(([q]) => [O[0] + (b + c * cos(q)) * k * cos(q), O[1] - (b + c * cos(q)) * k * sin(q)]); const px = O[0] + r * k * cos(th * D), py = O[1] - r * k * sin(th * D); return pl(cam, CL.dim, 2) + ci(O[0], O[1], 7, '#0b1220', CL.mute) + ln(O[0], O[1], O[0] + 230 * cos(th * D), O[1] - 230 * sin(th * D), CL.mute, 8) + ln(O[0], O[1], O[0] + 230 * cos(th * D), O[1] - 230 * sin(th * D), '#0b1220', 3) + dot(px, py, 7, CL.amb) + rotArrow(O[0], O[1], 34, true, CL.vio, 'θ̇') + card([`r = ${b} + ${c} cos θ`, `θ̇ = ${w} rad/s constant`], 470, 40); } };
    });

    // ================= Ch 2 · space =================
    P(['dyspace'], '3D', 'Helical path in cylindrical coordinates', () => {
        const R = pr([10, 12, 15, 20]), drop = pr([3, 4, 5, 6]), v = pr([2, 3, 4, 5]);
        const gam = Math.atan(drop / (2 * PI * R)), vth = v * cos(gam), vz = v * sin(gam), thd = vth / R, ar_ = R * thd * thd;
        return { tag: 'Cylindrical', dimLabel: '3D', statement: `A vehicle moves down a helical ramp of radius ${sp('amb', R + ' m')} that drops ${sp('amb', drop + ' m')} per full turn, at a constant speed of ${sp('sky', v + ' m/s')} along the ramp. Find θ̇, the vertical velocity and the magnitude of the acceleration.`,
            givens: [`R = ${R} m`, `drop = ${drop} m/turn`, `v = ${v} m/s`], required: ['θ̇', 'v_z', 'a'], eqs: ['tan γ = drop/(2πR)', 'v_θ = Rθ̇ = v cos γ', 'v_z = v sin γ', 'aᵣ = −Rθ̇²'],
            inputs: [inp('thd', 'θ̇', 'rad/s', thd, 'v cos γ / R'), inp('vz', '|v_z|', 'm/s', vz, 'v sin γ'), inp('a', 'a', 'm/s²', ar_, 'Rθ̇²')],
            setup: ['Unroll one turn: horizontal length 2πR, drop per turn, so the slope angle γ follows.', 'With constant r, θ̇ and ż, the only acceleration is the radial −Rθ̇².'],
            steps: [`γ = atan(${drop}/(2π·${R})) = ${s3(gam / D)}°`, `θ̇ = ${v} cos γ/${R} = <b>${s3(thd)} rad/s</b>`, `v_z = ${v} sin γ = <b>${s3(vz)} m/s</b> (down)`, `a = ${R}(${s3(thd)})² = <b>${s3(ar_)} m/s²</b> toward the axis`],
            draw: () => { let pts = []; for (let i = 0; i <= 200; i++) { const q = i / 200 * 4 * PI; pts.push([370 + 170 * cos(q), 70 + i * 1.2 + 40 * sin(q)]); } return pl(pts, CL.teal, 2.2) + ln(370, 40, 370, 340, CL.dim, 1.5, '5,4') + tx(380, 40, 'z', CL.mute, 12, 'start') + ar(540, 70 + 100 * 1.2, 540, 70 + 100 * 1.2 + 60, CL.sky) + tx(550, 70 + 120 * 1.2 + 10, 'v_z', CL.sky, 12, 'start') + tx(270, 360, `R = ${R} m, ${drop} m per turn`, CL.mute, 12); } };
    });
    P(['dyspace'], '3D', 'Velocity and acceleration in x-y-z', () => {
        const A = pr([2, 3]), B = pr([1, 2]), C = pr([4, 5]), t = pr([1, 2]);
        // x = A t², y = B t³, z = C t
        const vx = 2 * A * t, vy = 3 * B * t * t, vz = C, v = sq(vx * vx + vy * vy + vz * vz), ax = 2 * A, ay = 6 * B * t, a = sq(ax * ax + ay * ay);
        return { tag: 'x-y-z', dimLabel: '3D', statement: `A drone’s position is ${sp('sky', `x = ${A === 1 ? '' : A}t²`)}, ${sp('sky', `y = ${B === 1 ? '' : B}t³`)}, ${sp('sky', `z = ${C === 1 ? '' : C}t`)} (m, t in s). Find its speed and the magnitude of its acceleration at ${sp('amb', 't = ' + t + ' s')}.`,
            givens: [`x = ${A === 1 ? '' : A}t², y = ${B === 1 ? '' : B}t³, z = ${C === 1 ? '' : C}t`, `t = ${t} s`], required: ['v', 'a'], eqs: ['v = ẋi + ẏj + żk', 'a = ẍi + ÿj + z̈k'],
            inputs: [inp('v', 'v', 'm/s', v, '√(ẋ² + ẏ² + ż²)'), inp('a', 'a', 'm/s²', a, '√(ẍ² + ÿ² + z̈²)')],
            setup: ['Differentiate each coordinate separately; the unit vectors are fixed.'],
            steps: [`ẋ = ${s3(vx)}, ẏ = ${s3(vy)}, ż = ${vz} → v = <b>${s3(v)} m/s</b>`, `ẍ = ${ax}, ÿ = ${s3(ay)}, z̈ = 0 → a = <b>${s3(a)} m/s²</b>`],
            draw: () => ln(260, 280, 520, 280, CL.mute, 1.5) + ln(260, 280, 260, 60, CL.mute, 1.5) + ln(260, 280, 150, 350, CL.mute, 1.5) + tx(530, 284, 'y', CL.mute, 12, 'start') + tx(260, 50, 'z', CL.mute, 12) + tx(140, 360, 'x', CL.mute, 12) + pl(fpts(q => q, 0, t * 1.2).map(([q]) => [260 - 110 * A * q * q / (A * t * t * 1.44 + 1) + 230 * B * q ** 3 / (B * t ** 3 * 1.8 + 1), 280 + 70 * A * q * q / (A * t * t * 1.44 + 1) - 200 * q / (t * 1.2)]), CL.teal) + card(['Rectangular axes do not turn,', 'so each component is', 'differentiated on its own'], 470, 40) };
    });

    // ================= Ch 2 · relative motion =================
    P(['dyrel'], '2D', 'Relative velocity of two vehicles', () => {
        const vA = pr([60, 72, 90]), vB = pr([40, 54, 80]), ang = pr([60, 90, 120]);
        // A goes east, B goes at angle ang measured from east (CCW)
        const ax = vA, ay = 0, bx = vB * cos(ang * D), by = vB * sin(ang * D), rx = ax - bx, ry = ay - by, vr = sq(rx * rx + ry * ry), dir = Math.atan2(ry, rx) / D;
        return { tag: 'Relative', statement: `Car A drives east at ${sp('sky', vA + ' km/h')}. Car B drives at ${sp('amb', vB + ' km/h')} in a direction ${sp('amb', ang + '°')} counterclockwise from east. Find the velocity of A relative to B: its magnitude and its direction measured counterclockwise from east.`,
            givens: [`v_A = ${vA} km/h east`, `v_B = ${vB} km/h at ${ang}°`], required: ['|v_A/B|', 'direction'], eqs: ['v_A/B = v_A − v_B'],
            inputs: [inp('v', '|v_A/B|', 'km/h', vr, '|v_A − v_B|'), inp('d', 'direction', '°', dir, 'atan2 from east')],
            setup: ['Write both velocities in i, j components and subtract (A minus B).'],
            steps: [`v_A = ${vA}i; v_B = ${s3(bx)}i + ${s3(by)}j`, `v_A/B = ${s3(rx)}i + ${s3(ry)}j`, `|v_A/B| = <b>${s3(vr)} km/h</b>, at <b>${s3(dir)}°</b> from east`],
            draw: () => { const k = 1.6, O = [200, 220]; return ar(O[0], O[1], O[0] + ax * k, O[1], CL.sky) + tx(O[0] + ax * k + 6, O[1] + 4, 'v_A', CL.sky, 13, 'start') + ar(O[0], O[1], O[0] + bx * k, O[1] - by * k, CL.amb) + tx(O[0] + bx * k - 6, O[1] - by * k - 6, 'v_B', CL.amb, 13, 'end') + ar(O[0] + bx * k, O[1] - by * k, O[0] + ax * k, O[1], CL.rose) + tx((O[0] + bx * k + O[0] + ax * k) / 2 + 10, (O[1] - by * k + O[1]) / 2, 'v_A/B', CL.rose, 13, 'start') + tx(O[0], O[1] + 30, 'v_A = v_B + v_A/B', CL.mute, 12, 'start'); } };
    });
    P(['dyrel'], '2D', 'Crossing a river with a current', () => {
        const w = pr([60, 80, 100, 150]), vb = pr([2, 2.5, 3]), vc = pr([1, 1.2, 1.5]);
        const thHead = Math.asin(vc / vb) / D, vg = sq(vb * vb - vc * vc), t = w / vg, tdrift = w / vb, drift = vc * tdrift;
        return { tag: 'Relative', statement: `A boat moves at ${sp('sky', vb + ' m/s')} relative to the water across a river ${sp('amb', w + ' m')} wide that flows at ${sp('amb', vc + ' m/s')}. (a) At what angle upstream from straight across must it head to land directly opposite, and how long does that take? (b) If instead it heads straight across, how far downstream does it land?`,
            givens: [`v_boat/water = ${vb} m/s`, `v_water = ${vc} m/s`, `width = ${w} m`], required: ['heading angle', 'time (a)', 'drift (b)'], eqs: ['v_boat = v_water + v_boat/water', 'sin θ = v_water/v_b/w'],
            inputs: [inp('th', 'θ upstream', '°', thHead, 'asin(v_c/v_b)'), inp('t', 't (a)', 's', t, 'w / √(v_b² − v_c²)'), inp('d', 'drift (b)', 'm', drift, 'v_c · w/v_b')],
            setup: ['(a) The ground velocity must point straight across: the upstream part of the boat’s velocity cancels the current.', '(b) Heading across, the crossing time is w/v_b; the current carries it downstream meanwhile.'],
            steps: [`sin θ = ${vc}/${vb} → θ = <b>${s3(thHead)}°</b>`, `ground speed √(${vb}² − ${vc}²) = ${s3(vg)} m/s → t = ${w}/${s3(vg)} = <b>${s3(t)} s</b>`, `(b) t = ${w}/${vb} = ${s3(tdrift)} s, drift = ${vc}(${s3(tdrift)}) = <b>${s3(drift)} m</b>`],
            draw: () => rc(60, 90, 620, 200, '#0c2a3a', CL.sky, 0) + ln(60, 90, 680, 90, CL.grn, 3) + ln(60, 290, 680, 290, CL.grn, 3) + ar(80, 190, 200, 190, CL.sky, 2) + tx(140, 180, `${vc} m/s`, CL.sky, 12) + pg([[370, 270], [362, 285], [378, 285]], '#0f2236', CL.amb) + ar(370, 270, 370 - 80 * sin(thHead * D), 270 - 80 * cos(thHead * D), CL.amb) + ln(370, 270, 370, 110, CL.dim, 1.5, '5,4') + tx(380, 120, 'straight across', CL.mute, 12, 'start') + tx(700, 194, `${w} m`, CL.mute, 12, 'end') };
    });
    P(['dyrel'], '2D', 'Rain seen from a moving car', () => {
        const vr = rnd(4, 12, 1), vc = rnd(10, 35, 5), ang = Math.atan2(vr, vc) / D, rel = sq(vr * vr + vc * vc);
        return { tag: 'Relative', statement: `Rain falls vertically at ${sp('sky', vr + ' m/s')}. A car drives at ${sp('amb', vc + ' m/s')}. Find the speed of the rain relative to the driver and the angle its streaks make with the horizontal on the side window.`,
            givens: [`v_rain = ${vr} m/s down`, `v_car = ${vc} m/s`], required: ['|v_rain/car|', 'angle'], eqs: ['v_rain/car = v_rain − v_car'],
            inputs: [inp('v', '|v_rain/car|', 'm/s', rel, '√(v_r² + v_c²)'), inp('a', 'angle', '°', ang, 'atan(v_r/v_c)')],
            setup: ['Subtract the car’s velocity from the rain’s: the rain seems to come from ahead.'],
            steps: [`v_rain/car = −${vc}i − ${vr}j m/s`, `|v| = <b>${s3(rel)} m/s</b>`, `angle = atan(${vr}/${vc}) = <b>${s3(ang)}°</b> below horizontal`],
            draw: () => { let s = ''; for (let i = 0; i < 10; i++) s += ln(120 + i * 50, 60, 120 + i * 50, 100, CL.sky, 1.5); return s + ground(60, 700, 320) + rc(420, 260, 160, 50, '#0f2236', CL.amb, 10) + ar(600, 285, 680, 285, CL.amb) + tx(640, 276, `${vc} m/s`, CL.amb, 12) + ar(300, 130, 300, 210, CL.sky) + tx(310, 170, 'v_rain', CL.sky, 12, 'start') + ar(300, 130, 300 - 200 * vc / rel * 0.5, 130 + 200 * vr / rel * 0.5, CL.rose) + tx(150, 150, 'v_rain/car', CL.rose, 12, 'start'); } };
    });

    // ================= Ch 2 · constrained motion =================
    P(['dycon'], 'both', 'Block lifted by a pulley system', () => {
        const n = pr([2, 3, 4, 5, 6]), vc = rnd(0.4, 2.4, 0.2), ac = rnd(0.1, 0.8, 0.1), vb = vc / n, ab = ac / n;
        return { tag: 'Pulleys', statement: `A load hangs from a movable pulley block supported by ${sp('amb', n + ' strands')} of a single cable; the free end is pulled down by a winch at ${sp('sky', vc + ' m/s')} and is speeding up at ${sp('sky', ac + ' m/s²')}. Find the velocity and acceleration of the load.`,
            givens: [`n = ${n} supporting strands`, `v_end = ${vc} m/s`, `a_end = ${ac} m/s²`], required: ['v_load', 'a_load'], eqs: ['L = n·y_load + y_end + const', 'n v_load + v_end = 0'],
            inputs: [inp('v', 'v_load (up)', 'm/s', vb, 'v_end / n'), inp('a', 'a_load (up)', 'm/s²', ab, 'a_end / n')],
            setup: ['Measure y down from the fixed support for both the load and the free end.', `L = ${n}y_load + y_end + const → ${n}ẏ_load + ẏ_end = 0.`],
            steps: [`ẏ_load = −${vc}/${n} = −${s3(vb)} m/s → load rises at <b>${s3(vb)} m/s</b>`, `similarly the load accelerates upward at <b>${s3(ab)} m/s²</b>`],
            draw: () => { let s = ceil(200, 520, 50); const xs = []; for (let i = 0; i < n; i++) xs.push(260 + i * 50); xs.forEach((x, i) => s += rope(x, 50, x, 230)); s += rc(240, 225, 60 + (n - 1) * 50, 30, '#1e293b', CL.mute, 6) + block(250 + (n - 1) * 25 - 10, 270, 80, 60, 'load') + rope(290 + (n - 1) * 25, 255, 290 + (n - 1) * 25, 270); s += rope(560, 50, 560, 260) + pulley(560, 50, 12) + ar(560, 270, 560, 330, CL.sky) + tx(572, 310, `${vc} m/s`, CL.sky, 12, 'start') + tx(370, 365, `${n} strands hold the pulley block`, CL.mute, 12); return s; } };
    });
    P(['dycon'], 'both', 'Two blocks on one cable over pulleys', () => {
        const vA = rnd(0.2, 2.4, 0.1);
        // block A on a horizontal surface; its cable runs around a pulley on hanging block B: x_A + 2y_B = L, so |v_B| = |v_A|/2
        const vB = vA / 2;
        return { tag: 'Pulleys', statement: `Block A slides on a table. Its cable runs over a fixed pulley at the table edge, down around a movable pulley that carries block B, and up to a fixed hook. If A moves toward the edge at ${sp('sky', vA + ' m/s')}, find the speed of B.`,
            givens: [`v_A = ${vA} m/s toward the edge`, 'single inextensible cable'], required: ['v_B'], eqs: ['L = x_A + 2y_B + const', 'ẋ_A + 2ẏ_B = 0'],
            inputs: [inp('v', 'v_B (down)', 'm/s', vB, 'v_A / 2')],
            setup: ['x_A: distance from A to the edge pulley (shrinks as A moves toward it). y_B: depth of B below the pulleys.', 'Two strands support B, so B moves half as fast as the cable end.'],
            steps: [`ẋ_A = −${vA}; ẋ_A + 2ẏ_B = 0 → ẏ_B = ${s3(vB)} m/s`, `B moves down at <b>${s3(vB)} m/s</b>`],
            draw: () => ground(60, 420, 160) + rc(420, 160, 20, 200, '#1e293b', CL.mute, 0) + block(150, 110, 80, 50, 'A') + rope(230, 135, 440, 135) + pulley(450, 145, 12) + rope(462, 145, 462, 270) + pulley(482, 280, 20) + rope(502, 280, 502, 60) + ceil(470, 560, 60) + block(452, 310, 60, 45, 'B') + ar(140, 135, 210, 135, CL.sky) + tx(170, 100, `v_A = ${vA} m/s`, CL.sky, 12) };
    });
    P(['dycon'], 'both', 'Crate pulled up by a truck over a pulley', () => {
        const h = rnd(4, 12, 1), x = rnd(3, 14, 1), vT = rnd(0.5, 3, 0.5);
        // cable from truck at ground level x from below pulley at height h to crate at ground below pulley: L = sqrt(x²+h²) + y
        const vC = vT * x / sq(x * x + h * h);
        return { tag: 'Pulleys', statement: `A truck drives away at ${sp('sky', vT + ' m/s')}, pulling a cable that runs over a pulley ${sp('amb', h + ' m')} above the truck’s hitch and down to a crate hanging below the pulley. When the truck is ${sp('amb', x + ' m')} (horizontally) from the point below the pulley, how fast is the crate rising?`,
            givens: [`v_truck = ${vT} m/s`, `h = ${h} m`, `x = ${x} m`], required: ['v_crate'], eqs: ['L = √(x² + h²) + y', 'L̇ = 0: xẋ/√(x² + h²) + ẏ = 0'],
            inputs: [inp('v', 'v_crate (up)', 'm/s', vC, 'v_T x/√(x² + h²)')],
            setup: ['The slanted segment lengthens as the truck moves: d/dt √(x² + h²) = xẋ/√(x² + h²).', 'The hanging segment must shorten by the same rate.'],
            steps: [`√(${x}² + ${h}²) = ${s3(sq(x * x + h * h))} m`, `v_crate = ${vT}(${x})/${s3(sq(x * x + h * h))} = <b>${s3(vC)} m/s</b>`],
            draw: () => { const P0 = [200, 60], k = 22; return ground(60, 700, 300) + pulley(P0[0], P0[1], 12) + ln(P0[0], P0[1] - 12, P0[0], 10, CL.mute, 2) + rope(P0[0] + 10, P0[1] + 6, P0[0] + x * k, 280) + rope(P0[0] - 12, P0[1], P0[0] - 12, 230) + block(P0[0] - 42, 230, 60, 50, 'crate') + rc(P0[0] + x * k, 255, 110, 40, '#0f2236', CL.sky, 6) + ar(P0[0] + x * k + 115, 275, P0[0] + x * k + 175, 275, CL.sky) + ln(P0[0], 310, P0[0] + x * k, 310, CL.mute, 1.5) + tx(P0[0] + x * k / 2, 330, `x = ${x} m`, CL.mute, 12) + tx(P0[0] + x * k + 6, 160, `h = ${h} m`, CL.mute, 12, 'start'); } };
    });
