    // ================= Ch 3A · F = ma, rectilinear =================
    P(['dynsl'], 'both', 'Crate pulled by an inclined force', () => {
        const m = pr([30, 40, 50, 60]), F = pr([200, 250, 300, 350]), th = pr([20, 25, 30, 35]), mu = pr([0.2, 0.25, 0.3]);
        const N = m * g - F * sin(th * D), a = (F * cos(th * D) - mu * N) / m;
        return { tag: 'F = ma', statement: `A ${sp('sky', m + ' kg')} crate is pulled across a level floor by a rope with tension ${sp('amb', F + ' N')} at ${sp('amb', th + '°')} above horizontal. The coefficient of kinetic friction is ${sp('sky', 'μₖ = ' + mu)}. Find the normal force and the acceleration.`,
            givens: [`m = ${m} kg`, `T = ${F} N at ${th}°`, `μₖ = ${mu}`], required: ['N', 'a'], eqs: ['ΣF_y = 0', 'ΣFₓ = maₓ', 'F_f = μₖN'],
            inputs: [inp('N', 'N', 'N', N, 'mg − T sin θ'), inp('a', 'a', 'm/s²', a, '(T cos θ − μN)/m')],
            setup: ['FBD: weight mg down, N up, tension T at θ, friction μₖN backward.', 'No vertical acceleration: N = mg − T sin θ (not mg).'],
            steps: [`N = ${m}(9.81) − ${F} sin ${th}° = <b>${s3(N)} N</b>`, `${F} cos ${th}° − ${mu}(${s3(N)}) = ${m}a → a = <b>${s3(a)} m/s²</b>`],
            draw: () => ground(80, 660, 280) + block(260, 190, 120, 90, `${m} kg`) + rope(380, 220, 380 + 140 * cos(th * D), 220 - 140 * sin(th * D)) + ar(380, 220, 380 + 110 * cos(th * D), 220 - 110 * sin(th * D), CL.amb) + tx(395 + 120 * cos(th * D), 215 - 120 * sin(th * D), `T = ${F} N`, CL.amb, 12, 'start') + angLab(380, 220, 50, 0, th, th + '°') + ar(320, 235, 320, 330, CL.rose, 2.5) + tx(330, 330, 'mg', CL.rose, 12, 'start') + ar(250, 278, 190, 278, CL.vio, 2.5) + tx(200, 268, 'μₖN', CL.vio, 12) };
    });
    P(['dynsl'], 'both', 'Block sliding down an incline', () => {
        const th = pr([25, 30, 35, 40]), mu = pr([0.15, 0.2, 0.25, 0.3]), d = pr([3, 4, 5, 6]);
        const a = g * (sin(th * D) - mu * cos(th * D)), v = sq(2 * a * d), t = sq(2 * d / a);
        return { tag: 'Incline', statement: `A block is released from rest on a ${sp('amb', th + '°')} incline with ${sp('sky', 'μₖ = ' + mu)}. Find its acceleration and its speed and the elapsed time after it has slid ${sp('amb', d + ' m')}.`,
            givens: [`θ = ${th}°`, `μₖ = ${mu}`, `d = ${d} m, v₀ = 0`], required: ['a', 'v', 't'], eqs: ['a = g(sin θ − μₖcos θ)', 'v² = 2ad', 'd = ½at²'],
            inputs: [inp('a', 'a', 'm/s²', a, 'g(sin θ − μ cos θ)'), inp('v', 'v', 'm/s', v, '√(2ad)'), inp('t', 't', 's', t, '√(2d/a)')],
            setup: ['Axes along and normal to the incline. N = mg cos θ, friction μₖN up the slope.', 'Mass cancels; a is constant, so use the constant-acceleration equations.'],
            steps: [`a = 9.81(sin ${th}° − ${mu} cos ${th}°) = <b>${s3(a)} m/s²</b>`, `v = √(2(${s3(a)})(${d})) = <b>${s3(v)} m/s</b>`, `t = √(2(${d})/${s3(a)}) = <b>${s3(t)} s</b>`],
            draw: () => { const x0 = 120, y0 = 320, L_ = 480, xe = x0 + L_ * cos(th * D), ye = y0 - L_ * sin(th * D); const bx = x0 + 300 * cos(th * D), by = y0 - 300 * sin(th * D); return pg([[x0, y0], [x0 + L_ * cos(th * D), y0], [x0 + L_ * cos(th * D), y0 - L_ * sin(th * D)]], '#111827', CL.mute) + `<g transform="rotate(${-th} ${bx} ${by})">${rc(bx - 30, by - 40, 60, 40, '#0f2236', CL.sky, 4)}</g>` + ar(bx - 22 * sin(th * D), by - 22 * cos(th * D), bx - 22 * sin(th * D) - 80 * cos(th * D), by - 22 * cos(th * D) + 80 * sin(th * D), CL.teal) + tx(bx - 110 * cos(th * D), by + 60 * sin(th * D) - 10, 'a', CL.teal, 13) + angLab(x0, y0, 60, 0, th, th + '°'); } };
    });
    P(['dynsl'], 'both', 'Atwood machine with a table block', () => {
        const mA = pr([4, 5, 6, 8]), mB = pr([2, 3, 4, 5]), mu = pr([0, 0.1, 0.2, 0.25]);
        const a = (mB * g - mu * mA * g) / (mA + mB), T = mB * (g - a);
        return { tag: 'Connected', statement: `Block A (${sp('sky', mA + ' kg')}) rests on a table with ${sp('sky', 'μₖ = ' + mu)}; a light cord runs over a light, frictionless pulley at the edge to block B (${sp('amb', mB + ' kg')}) hanging below. When released, find the acceleration of the blocks and the tension in the cord.`,
            givens: [`m_A = ${mA} kg`, `m_B = ${mB} kg`, `μₖ = ${mu}`], required: ['a', 'T'], eqs: ['A: T − μₖm_A g = m_A a', 'B: m_B g − T = m_B a'],
            inputs: [inp('a', 'a', 'm/s²', a, '(m_B − μ m_A)g/(m_A + m_B)'), inp('T', 'T', 'N', T, 'm_B(g − a)')],
            setup: ['One cord, one pulley: both blocks have the same size of acceleration.', 'Write ΣF = ma for each block in its own direction of motion and add.'],
            steps: [`a = (${mB} − ${mu}·${mA})(9.81)/(${mA + mB}) = <b>${s3(a)} m/s²</b>`, `T = ${mB}(9.81 − ${s3(a)}) = <b>${s3(T)} N</b>`],
            draw: () => ground(80, 440, 170) + rc(440, 170, 20, 190, '#1e293b', CL.mute, 0) + block(200, 115, 90, 55, 'A') + rope(290, 142, 448, 142) + pulley(452, 154, 12) + rope(464, 154, 464, 250) + block(434, 250, 60, 50, 'B') + ar(200, 142, 140, 142, CL.vio, 2.5) + tx(150, 132, 'μₖN', CL.vio, 12) + ar(464, 305, 464, 350, CL.teal) + tx(476, 340, 'a', CL.teal, 13, 'start') };
    });
    P(['dynsl'], 'both', 'Elevator: apparent weight', () => {
        const m = pr([60, 70, 80, 90]), a = pr([1.5, 2, 2.5, -1.5, -2]), N = m * (g + a);
        return { tag: 'F = ma', statement: `A ${sp('sky', m + ' kg')} person stands on a scale in an elevator that is accelerating ${a > 0 ? 'upward' : 'downward'} at ${sp('amb', Math.abs(a) + ' m/s²')}. What does the scale read, in newtons and as a fraction of the person’s weight?`,
            givens: [`m = ${m} kg`, `a = ${a} m/s² (up positive)`], required: ['N', 'N/mg'], eqs: ['ΣF_y = ma_y: N − mg = ma'],
            inputs: [inp('N', 'N', 'N', N, 'm(g + a)'), inp('r', 'N/mg', '', N / (m * g), '(g + a)/g')],
            setup: ['The scale reads the normal force on the person. Up is positive.'],
            steps: [`N = ${m}(9.81 + ${a}) = <b>${s3(N)} N</b>`, `N/mg = <b>${s3(N / (m * g))}</b>`],
            draw: () => rc(260, 50, 220, 290, '#0b1220', CL.mute, 4) + ci(370, 120, 18, '#1e293b', CL.mute) + ln(370, 138, 370, 220, CL.mute, 4) + ln(370, 220, 350, 290, CL.mute, 4) + ln(370, 220, 390, 290, CL.mute, 4) + rc(330, 292, 80, 12, '#334155', CL.mute, 2) + ar(500, 200, 500, a > 0 ? 130 : 270, CL.teal) + tx(512, 200, `a = ${Math.abs(a)} m/s²`, CL.teal, 12, 'start') };
    });

    // ================= Ch 3A · F = ma, curvilinear =================
    P(['dycurv'], '2D', 'Maximum speed on a flat curve', () => {
        const r = pr([50, 80, 100, 150]), mu = pr([0.5, 0.6, 0.7, 0.8]), v = sq(mu * g * r);
        return { tag: 'n-t', statement: `What is the highest speed at which a car can take an unbanked curve of radius ${sp('amb', r + ' m')} without sliding, if the coefficient of static friction is ${sp('sky', 'μₛ = ' + mu)}? Give it in m/s and km/h.`,
            givens: [`ρ = ${r} m`, `μₛ = ${mu}`], required: ['v (m/s)', 'v (km/h)'], eqs: ['ΣFₙ = mv²/ρ', 'F ≤ μₛN', 'N = mg'],
            inputs: [inp('v', 'v', 'm/s', v, '√(μₛgρ)'), inp('vk', 'v', 'km/h', v * 3.6, '× 3.6')],
            setup: ['Static friction points toward the center and supplies all of mv²/ρ.', 'At the limit F = μₛN = μₛmg.'],
            steps: [`μₛmg = mv²/ρ → v = √(${mu}(9.81)(${r})) = <b>${s3(v)} m/s</b> = <b>${s3(v * 3.6)} km/h</b>`],
            draw: () => arc(370, 360, 270, 30, 150, CL.mute, 2) + rc(355, 80, 30, 18, '#0f2236', CL.sky, 4) + ar(370, 100, 370, 180, CL.vio) + tx(380, 150, 'F (toward center)', CL.vio, 12, 'start') + ar(385, 89, 465, 89, CL.sky) + tx(470, 93, 'v', CL.sky, 13, 'start') + ln(370, 100, 370, 360, CL.dim, 1, '4,4') + tx(380, 300, `ρ = ${r} m`, CL.mute, 12, 'start') };
    });
    P(['dycurv'], '2D', 'Banking angle for zero friction', () => {
        const vk = pr([60, 72, 90, 100]), v = vk / 3.6, r = pr([100, 150, 200, 300]), th = Math.atan(v * v / (g * r)) / D, N_mg = 1 / cos(th * D);
        return { tag: 'Banked curve', statement: `At what angle should a curve of radius ${sp('amb', r + ' m')} be banked so that a car at ${sp('sky', vk + ' km/h')} needs no friction? What is the normal force as a multiple of the car’s weight?`,
            givens: [`ρ = ${r} m`, `v = ${vk} km/h = ${s3(v)} m/s`], required: ['θ', 'N/mg'], eqs: ['ΣF_y = 0: N cos θ = mg', 'ΣFₙ: N sin θ = mv²/ρ', 'tan θ = v²/(gρ)'],
            inputs: [inp('th', 'θ', '°', th, 'atan(v²/gρ)'), inp('n', 'N/mg', '', N_mg, '1/cos θ')],
            setup: ['Only N and mg act. The horizontal part of N supplies mv²/ρ; the vertical part holds up the weight.'],
            steps: [`tan θ = ${s3(v)}²/(9.81·${r}) → θ = <b>${s3(th)}°</b>`, `N = mg/cos θ = <b>${s3(N_mg)}</b> mg`],
            draw: () => { const cx = 370, cy = 230, w_ = 260; return pg([[cx - w_ / 2, cy + w_ / 2 * tan(th * D) + 40], [cx + w_ / 2, cy - w_ / 2 * tan(th * D) + 40], [cx + w_ / 2, cy + 100], [cx - w_ / 2, cy + 100]], '#111827', CL.mute) + `<g transform="rotate(${-th} ${cx} ${cy + 22})">${rc(cx - 40, cy - 6, 80, 28, '#0f2236', CL.sky, 6)}</g>` + ar(cx, cy + 8, cx - 100 * sin(th * D), cy + 8 - 100 * cos(th * D), CL.vio) + tx(cx - 110 * sin(th * D) - 6, cy - 100 * cos(th * D), 'N', CL.vio, 13, 'end') + ar(cx, cy + 8, cx, cy + 90, CL.rose) + tx(cx + 8, cy + 90, 'mg', CL.rose, 12, 'start') + ar(cx + 160, cy + 8, cx + 260, cy + 8, CL.teal) + tx(cx + 200, cy, 'toward center', CL.teal, 11, 'middle') + angLab(cx - w_ / 2, cy + w_ / 2 * tan(th * D) + 40, 50, 0, th, 'θ'); } };
    });
    P(['dycurv'], '2D', 'Vertical loop: speed and normal force', () => {
        const r = pr([6, 8, 10, 12]), m = pr([300, 400, 500]), vt = sq(g * r) * pr([1.2, 1.4, 1.6]), vb = sq(vt * vt + 4 * g * r), Nt = m * (vt * vt / r - g), Nb = m * (vb * vb / r + g), vmin = sq(g * r);
        return { tag: 'Loop', statement: `A ${sp('sky', m + ' kg')} roller-coaster car passes the top of a vertical circular loop of radius ${sp('amb', r + ' m')} at ${sp('sky', s3(vt) + ' m/s')}. Find the track force on the car at the top, the minimum speed at the top for it to stay in contact (without restraints), and the track force at the bottom if friction is negligible.`,
            givens: [`m = ${m} kg`, `r = ${r} m`, `v_top = ${s3(vt)} m/s`], required: ['N_top', 'v_min', 'N_bottom'], eqs: ['top: N + mg = mv²/r', 'v_min = √(gr)', 'energy: v_b² = v_t² + 4gr', 'bottom: N − mg = mv²/r'],
            inputs: [inp('Nt', 'N_top', 'N', Nt, 'm(v²/r − g)'), inp('vm', 'v_min', 'm/s', vmin, '√(gr)'), inp('Nb', 'N_bottom', 'N', Nb, 'm(v_b²/r + g)')],
            setup: ['At the top both N and mg point down, toward the center.', 'Contact is lost when N = 0. The bottom speed follows from energy over a 2r drop.'],
            steps: [`N_top = ${m}(${s3(vt)}²/${r} − 9.81) = <b>${s3(Nt)} N</b>`, `v_min = √(9.81·${r}) = <b>${s3(vmin)} m/s</b>`, `v_b² = ${s3(vt * vt)} + 4(9.81)(${r}) → v_b = ${s3(vb)} m/s`, `N_bottom = ${m}(${s3(vb)}²/${r} + 9.81) = <b>${s3(Nb)} N</b>`],
            draw: () => ci(370, 190, 130, 'none', CL.mute, 3) + ground(150, 600, 320) + rc(355, 50, 30, 18, '#0f2236', CL.sky, 4) + ar(370, 70, 370, 140, CL.vio) + tx(380, 120, 'N', CL.vio, 12, 'start') + ar(345, 70, 345, 140, CL.rose) + tx(320, 120, 'mg', CL.rose, 12, 'end') + ar(388, 59, 450, 59, CL.sky) + tx(456, 63, 'v_top', CL.sky, 12, 'start') + ln(370, 190, 500, 190, CL.dim, 1, '4,4') + tx(435, 182, `r = ${r} m`, CL.mute, 12) };
    });
    P(['dycurv'], '2D', 'Conical pendulum', () => {
        const L_ = pr([0.8, 1.0, 1.2, 1.5]), th = pr([25, 30, 40, 50]), m = pr([0.5, 1, 2]);
        const r = L_ * sin(th * D), T = m * g / cos(th * D), v = sq(g * r * tan(th * D)), per = 2 * PI * r / v;
        return { tag: 'n-t', statement: `A ${sp('sky', m + ' kg')} ball on a ${sp('amb', L_ + ' m')} string swings in a horizontal circle with the string at ${sp('amb', th + '°')} from the vertical. Find the tension, the speed and the time for one revolution.`,
            givens: [`m = ${m} kg`, `L = ${L_} m`, `θ = ${th}°`], required: ['T', 'v', 'period'], eqs: ['T cos θ = mg', 'T sin θ = mv²/r', 'r = L sin θ'],
            inputs: [inp('T', 'T', 'N', T, 'mg/cos θ'), inp('v', 'v', 'm/s', v, '√(g r tan θ)'), inp('P', 'period', 's', per, '2πr/v')],
            setup: ['The circle is horizontal; its center is directly below the pivot.', 'Vertical: no acceleration. Horizontal: T sin θ toward the center = mv²/r.'],
            steps: [`r = ${L_} sin ${th}° = ${s3(r)} m`, `T = ${m}(9.81)/cos ${th}° = <b>${s3(T)} N</b>`, `v = √(9.81(${s3(r)}) tan ${th}°) = <b>${s3(v)} m/s</b>`, `period = 2π(${s3(r)})/${s3(v)} = <b>${s3(per)} s</b>`],
            draw: () => { const P0 = [370, 50], Lp = 230, bx = P0[0] + Lp * sin(th * D), by = P0[1] + Lp * cos(th * D); return ceil(300, 440, 50) + ln(P0[0], P0[1], bx, by, '#cbd5e1', 2) + ln(P0[0], P0[1], P0[0], by, CL.dim, 1.5, '4,4') + `<ellipse cx="${P0[0]}" cy="${by.toFixed(1)}" rx="${(Lp * sin(th * D)).toFixed(1)}" ry="22" fill="none" stroke="${CL.dim}" stroke-width="1.5" stroke-dasharray="5,4"/>` + ci(bx, by, 12, '#0f2236', CL.sky) + angLab(P0[0], P0[1], 50, -90, -90 + th, 'θ') + ar(bx, by, bx - 80, by, CL.teal) + tx(bx - 50, by - 10, 'aₙ', CL.teal, 12); } };
    });

    // ================= Ch 3B · Work and energy =================
    P(['dywork'], 'both', 'Work-energy on a rough incline', () => {
        const m = pr([2, 3, 5, 8]), th = pr([20, 25, 30]), mu = pr([0.1, 0.2, 0.25]), d = pr([2, 3, 4, 5]), v0 = pr([0, 1, 2]);
        const U = m * g * sin(th * D) * d - mu * m * g * cos(th * D) * d, v = sq(v0 * v0 + 2 * U / m);
        return { tag: 'Work-energy', statement: `A ${sp('sky', m + ' kg')} package slides ${sp('amb', d + ' m')} down a ${sp('amb', th + '°')} chute with ${sp('sky', 'μₖ = ' + mu)}, starting at ${sp('sky', v0 + ' m/s')}. Use work and energy to find the net work done on it and its final speed.`,
            givens: [`m = ${m} kg`, `θ = ${th}°`, `μₖ = ${mu}`, `d = ${d} m`, `v₁ = ${v0} m/s`], required: ['U₁₋₂', 'v₂'], eqs: ['U = mg sin θ·d − μₖmg cos θ·d', 'T₁ + U₁₋₂ = T₂'],
            inputs: [inp('U', 'U₁₋₂', 'J', U, 'gravity − friction'), inp('v', 'v₂', 'm/s', v, '√(v₁² + 2U/m)')],
            setup: ['Only the weight component along the chute and friction do work; N does none.'],
            steps: [`U = ${m}(9.81)[sin ${th}° − ${mu} cos ${th}°](${d}) = <b>${s3(U)} J</b>`, `½(${m})v₂² = ½(${m})(${v0})² + ${s3(U)} → v₂ = <b>${s3(v)} m/s</b>`],
            draw: () => { const x0 = 120, y0 = 320, L_ = 480; return pg([[x0, y0], [x0 + L_ * cos(th * D), y0], [x0 + L_ * cos(th * D), y0 - L_ * sin(th * D)]], '#111827', CL.mute) + angLab(x0, y0, 60, 0, th, th + '°') + (() => { const bx = x0 + 340 * cos(th * D), by = y0 - 340 * sin(th * D); return `<g transform="rotate(${-th} ${bx} ${by})">${rc(bx - 25, by - 34, 50, 34, '#0f2236', CL.sky, 4)}</g>` + arD(bx - 30, by - 70, bx - 30 - 180 * cos(th * D), by - 70 + 180 * sin(th * D), CL.amb) + tx(bx - 150, by - 40, `d = ${d} m`, CL.amb, 12); })(); } };
    });
    P(['dywork'], 'both', 'Spring stopping a sliding block', () => {
        const m = pr([2, 4, 5, 10]), v = pr([2, 3, 4]), k = pr([800, 1200, 2000, 3000]), mu = pr([0, 0.1, 0.2]);
        // ½mv² = ½kx² + μmg x
        const A_ = 0.5 * k, B_ = mu * m * g, C_ = -0.5 * m * v * v, x = (-B_ + sq(B_ * B_ - 4 * A_ * C_)) / (2 * A_);
        return { tag: 'Spring', statement: `A ${sp('sky', m + ' kg')} block slides at ${sp('sky', v + ' m/s')} into a spring bumper of stiffness ${sp('amb', 'k = ' + k + ' N/m')}. The floor under the spring has ${sp('sky', 'μₖ = ' + mu)}. Find the maximum compression of the spring and the spring force at that point.`,
            givens: [`m = ${m} kg`, `v₁ = ${v} m/s`, `k = ${k} N/m`, `μₖ = ${mu}`], required: ['x_max', 'F_spring'], eqs: ['T₁ + U₁₋₂ = T₂', 'U_spring = −½kx²', 'U_friction = −μₖmg x'],
            inputs: [inp('x', 'x_max', 'm', x, '½mv² = ½kx² + μmgx'), inp('F', 'F_spring', 'N', k * x, 'kx')],
            setup: ['From first contact to rest: T₂ = 0.', 'Both the spring and friction do negative work over the compression x: a quadratic in x.'],
            steps: [`½(${m})(${v})² = ½(${k})x² + ${mu}(${m})(9.81)x`, `x = <b>${s3(x)} m</b>`, `F = ${k}(${s3(x)}) = <b>${s3(k * x)} N</b>`],
            draw: () => ground(80, 660, 270) + wall(600, 150, 270, false) + spring(440, 230, 600, 230, 9, 10) + rc(432, 205, 10, 50, '#334155', CL.mute, 2) + block(250, 190, 90, 80, `${m} kg`) + ar(345, 230, 410, 230, CL.sky) + tx(378, 218, `${v} m/s`, CL.sky, 12) + tx(520, 205, `k = ${k} N/m`, CL.vio, 12) };
    });
    P(['dywork'], 'both', 'Power to drive a car up a grade', () => {
        const m = pr([1200, 1500, 1800]), vk = pr([54, 72, 90]), v = vk / 3.6, gr = pr([4, 6, 8]), Fr = pr([300, 400, 500]), e = pr([0.8, 0.85, 0.9]);
        const th = Math.atan(gr / 100), F = m * g * sin(th) + Fr, P_ = F * v, Pin = P_ / e;
        return { tag: 'Power', statement: `A ${sp('sky', m + ' kg')} car climbs a ${sp('amb', gr + '%')} grade at a steady ${sp('sky', vk + ' km/h')} against ${sp('amb', Fr + ' N')} of rolling and air resistance. Find the power delivered to the wheels and the engine power if the drivetrain efficiency is ${sp('sky', e)}.`,
            givens: [`m = ${m} kg`, `grade ${gr}% (tan θ = ${gr / 100})`, `v = ${s3(v)} m/s`, `F_r = ${Fr} N`, `e = ${e}`], required: ['P (wheels)', 'P (engine)'], eqs: ['F = mg sin θ + F_r (steady)', 'P = Fv', 'P_in = P_out/e'],
            inputs: [inp('P', 'P_wheels', 'kW', P_ / 1000, 'F v'), inp('Pi', 'P_engine', 'kW', Pin / 1000, 'P/e')],
            setup: ['Constant speed: the drive force balances gravity along the slope plus resistance.'],
            steps: [`θ = atan(${gr / 100}) = ${s3(th / D)}°`, `F = ${m}(9.81) sin θ + ${Fr} = ${s3(F)} N`, `P = ${s3(F)}(${s3(v)}) = <b>${s3(P_ / 1000)} kW</b>`, `P_engine = ${s3(P_ / 1000)}/${e} = <b>${s3(Pin / 1000)} kW</b>`],
            draw: () => { const a_ = Math.atan(gr / 100) * 3; return pg([[80, 320], [680, 320], [680, 320 - 600 * tan(a_)]], '#111827', CL.mute) + `<g transform="rotate(${-a_ / D} 400 ${320 - 320 * tan(a_)})">${rc(350, 275 - 320 * tan(a_), 110, 40, '#0f2236', CL.sky, 8)}</g>` + tx(380, 360, `${gr}% grade (drawn steeper)`, CL.mute, 12); } };
    });

    // ================= Ch 3B · Potential energy =================
    P(['dype'], 'both', 'Spring-launched ball: energy conservation', () => {
        const k = pr([400, 600, 800, 1000]), x = pr([0.08, 0.1, 0.12, 0.15]), m = pr([0.05, 0.1, 0.2]);
        const hm0 = k * x * x / (2 * m * g) - x, h = Math.max(0.1, Math.round(hm0 * pr([0.3, 0.4, 0.5]) * 10) / 10);
        const v = sq(k * x * x / m - 2 * g * (h + x)), hmax = k * x * x / (2 * m * g) - x;
        return { tag: 'Conservation', statement: `A ${sp('sky', m + ' kg')} ball sits on a vertical spring (${sp('amb', 'k = ' + k + ' N/m')}) compressed ${sp('amb', x + ' m')}. When released it is launched straight up. Find its speed when it is ${sp('sky', h + ' m')} above the spring’s unstretched top, and the greatest height above that point.`,
            givens: [`k = ${k} N/m`, `x = ${x} m`, `m = ${m} kg`, `h = ${h} m`], required: ['v at h', 'h_max'], eqs: ['T₁ + V₁ = T₂ + V₂', 'V_e = ½kx²', 'V_g = mgh'],
            inputs: [inp('v', 'v', 'm/s', v, 'energy'), inp('H', 'h_max', 'm', hmax, '½kx²/(mg) − x')],
            setup: ['Datum at the compressed position. Spring energy turns into kinetic and gravitational energy.', 'The ball rises (h + x) above its start to reach height h.'],
            steps: [`½(${k})(${x})² = ½(${m})v² + ${m}(9.81)(${h} + ${x})`, `v = <b>${s3(v)} m/s</b>`, `top: ½kx² = mg(h_max + x) → h_max = <b>${s3(hmax)} m</b>`],
            draw: () => ground(200, 540, 330) + spring(370, 330, 370, 250, 8, 14) + rc(340, 240, 60, 10, '#334155', CL.mute, 2) + ci(370, 225, 15, '#0f2236', CL.sky) + ln(420, 210, 520, 210, CL.dim, 1.2, '4,4') + tx(525, 214, 'unstretched top', CL.mute, 11, 'start') + ln(420, 210 - 150, 520, 210 - 150, CL.dim, 1.2, '4,4') + tx(525, 214 - 150, `h = ${h} m`, CL.mute, 11, 'start') + ar(370, 200, 370, 140, CL.teal) };
    });
    P(['dype'], 'both', 'Collar on a vertical rod with a spring', () => {
        let m, k, L0, d, y, tries = 0;
        do { m = pr([1, 1.5, 2, 3]); k = pr([40, 60, 80, 100]); L0 = pr([0.2, 0.25, 0.3]); d = pr([0.3, 0.4]); y = pr([0.3, 0.4, 0.5]); tries++; }
        while (tries < 50 && (m * g * y + 0.5 * k * ((d - L0) ** 2 - (Math.sqrt(d * d + y * y) - L0) ** 2)) * 2 / m < 1);
        // spring anchored at horizontal distance d from rod, collar starts level with anchor (spring length d) and slides down y; unstretched length L0
        const x1 = d - L0, Ls = sq(d * d + y * y), x2 = Ls - L0, v2 = (m * g * y + 0.5 * k * (x1 * x1 - x2 * x2)) * 2 / m, v = sq(Math.max(v2, 0));
        return { tag: 'Conservation', statement: `A ${sp('sky', m + ' kg')} collar slides on a smooth vertical rod. A spring (${sp('amb', 'k = ' + k + ' N/m')}, unstretched length ${sp('amb', L0 + ' m')}) is attached to it and to a point ${sp('sky', d + ' m')} from the rod. The collar is released from rest level with the anchor. Find its speed after it has dropped ${sp('sky', y + ' m')}.`,
            givens: [`m = ${m} kg`, `k = ${k} N/m, L₀ = ${L0} m`, `d = ${d} m`, `drop y = ${y} m`], required: ['v'], eqs: ['T₁ + V₁ = T₂ + V₂', 'stretch x = L − L₀', 'L₂ = √(d² + y²)'],
            inputs: [inp('v', 'v', 'm/s', v, 'energy')],
            setup: ['The rod is smooth: only gravity and the spring do work, both conservative.', 'Stretch at each position = spring length − unstretched length.'],
            steps: [`x₁ = ${d} − ${L0} = ${s3(x1)} m; L₂ = √(${d}² + ${y}²) = ${s3(Ls)} m, x₂ = ${s3(x2)} m`, `½k x₁² + mg y = ½mv² + ½k x₂²`, `v = <b>${s3(v)} m/s</b>`],
            draw: () => { const rx = 450, top = 80, k_ = 380; return ln(rx, 40, rx, 340, CL.mute, 5) + dot(rx - d * k_, top, 6, CL.mute) + wall(rx - d * k_ - 4, top - 30, top + 30, true) + spring(rx - d * k_, top, rx, top + y * k_, 9, 8) + rc(rx - 14, top + y * k_ - 14, 28, 28, '#0f2236', CL.sky, 4) + rc(rx - 14, top - 14, 28, 28, 'none', CL.dim, 4) + ln(rx + 30, top, rx + 30, top + y * k_, CL.dim, 1.5) + tx(rx + 38, top + y * k_ / 2, `y = ${y} m`, CL.mute, 12, 'start') + ln(rx - d * k_, top - 40, rx, top - 40, CL.dim, 1.5) + tx(rx - d * k_ / 2, top - 46, `d = ${d} m`, CL.mute, 12); } };
    });
    P(['dype'], 'both', 'Pendulum: speed and tension at the bottom', () => {
        const L_ = pr([0.8, 1, 1.5, 2]), th = pr([30, 45, 60, 90]), m = pr([0.5, 1, 2]);
        const v = sq(2 * g * L_ * (1 - cos(th * D))), T = m * g + m * v * v / L_;
        return { tag: 'Conservation', statement: `A ${sp('sky', m + ' kg')} pendulum bob on a ${sp('amb', L_ + ' m')} cord is released from rest with the cord at ${sp('amb', th + '°')} from vertical. Find its speed and the cord tension at the lowest point.`,
            givens: [`m = ${m} kg`, `L = ${L_} m`, `θ₀ = ${th}°`], required: ['v', 'T'], eqs: ['T₁ + V₁ = T₂ + V₂', 'drop = L(1 − cos θ₀)', 'T − mg = mv²/L'],
            inputs: [inp('v', 'v', 'm/s', v, '√(2gL(1 − cos θ))'), inp('T', 'T', 'N', T, 'mg + mv²/L')],
            setup: ['Energy gives the speed; ΣFₙ = mv²/L at the bottom gives the tension.'],
            steps: [`drop = ${L_}(1 − cos ${th}°) = ${s3(L_ * (1 - cos(th * D)))} m`, `v = <b>${s3(v)} m/s</b>`, `T = ${m}(9.81) + ${m}(${s3(v)})²/${L_} = <b>${s3(T)} N</b>`],
            draw: () => { const P0 = [370, 50], Lp = 220; return ceil(310, 430, 50) + ln(P0[0], P0[1], P0[0] + Lp * sin(th * D), P0[1] + Lp * cos(th * D), CL.dim, 1.5, '5,4') + ci(P0[0] + Lp * sin(th * D), P0[1] + Lp * cos(th * D), 12, 'none', CL.dim) + ln(P0[0], P0[1], P0[0], P0[1] + Lp, '#cbd5e1', 2) + ci(P0[0], P0[1] + Lp, 13, '#0f2236', CL.sky) + arc(P0[0], P0[1], Lp, -90, -90 + th, CL.dim, 1.2) + angLab(P0[0], P0[1], 50, -90, -90 + th, th + '°') + ar(P0[0] + 15, P0[1] + Lp, P0[0] + 85, P0[1] + Lp, CL.sky) + tx(P0[0] + 90, P0[1] + Lp + 4, 'v', CL.sky, 13, 'start'); } };
    });

    // ================= Ch 3C · Linear impulse =================
    P(['dyimp'], 'both', 'Average force during a hit', () => {
        const m = pr([0.145, 0.16, 0.43, 0.06]), v1 = pr([25, 30, 35, 40]), v2 = pr([30, 40, 45]), dt = pr([0.002, 0.004, 0.006, 0.01]);
        const I = m * (v2 + v1), F = I / dt;
        return { tag: 'Impulse', statement: `A ${sp('sky', m + ' kg')} ball arrives at ${sp('sky', v1 + ' m/s')} and leaves in the opposite direction at ${sp('sky', v2 + ' m/s')} after ${sp('amb', dt * 1000 + ' ms')} of contact. Find the impulse and the average contact force.`,
            givens: [`m = ${m} kg`, `v₁ = ${v1} m/s in`, `v₂ = ${v2} m/s out`, `Δt = ${dt} s`], required: ['impulse', 'F_avg'], eqs: ['mv₁ + ∫F dt = mv₂', 'F_avg = impulse/Δt'],
            inputs: [inp('I', 'impulse', 'N·s', I, 'm(v₂ − v₁)'), inp('F', 'F_avg', 'N', F, 'I/Δt')],
            setup: ['Take the outgoing direction as positive: v₁ = −' + v1 + ', v₂ = +' + v2 + '.', 'The weight’s impulse over a few milliseconds is negligible.'],
            steps: [`impulse = ${m}(${v2} − (−${v1})) = <b>${s3(I)} N·s</b>`, `F_avg = ${s3(I)}/${dt} = <b>${s3(F)} N</b>`],
            draw: () => wall(470, 90, 290, false) + ci(380, 190, 22, '#0f2236', CL.sky) + ar(220, 160, 340, 160, CL.sky) + tx(280, 150, `${v1} m/s in`, CL.sky, 12) + ar(340, 225, 200, 225, CL.teal) + tx(270, 250, `${v2} m/s out`, CL.teal, 12) + card([`contact ${dt * 1000} ms`, 'force from the wall'], 480, 300) };
    });
    P(['dyimp'], 'both', 'Velocity from a force-time history', () => {
        const m = pr([2, 4, 5, 10]), F0 = pr([20, 40, 60]), t1 = pr([2, 3, 4]), v0 = pr([0, 1, 2]), mu = 0;
        // triangular force: rises from 0 to F0 at t1/2 then back to 0 at t1 (area = F0 t1/2)
        const I = 0.5 * F0 * t1, v = v0 + I / m;
        return { tag: 'Impulse', statement: `A ${sp('sky', m + ' kg')} cart on a smooth level track moves at ${sp('sky', v0 + ' m/s')} when a horizontal push is applied in the direction of motion. The push rises linearly from 0 to ${sp('amb', F0 + ' N')} in ${t1 / 2} s and falls back to 0 at ${sp('amb', 't = ' + t1 + ' s')}. Find the impulse and the cart’s final speed.`,
            givens: [`m = ${m} kg`, `v₁ = ${v0} m/s`, `F_max = ${F0} N`, `t = 0 to ${t1} s, triangular`], required: ['impulse', 'v₂'], eqs: ['impulse = ∫F dt = area under F–t', 'mv₁ + ∫F dt = mv₂'],
            inputs: [inp('I', 'impulse', 'N·s', I, 'triangle area'), inp('v', 'v₂', 'm/s', v, 'v₁ + I/m')],
            setup: ['The area under the F–t graph is the impulse. Weight and normal force cancel (no vertical motion).'],
            steps: [`impulse = ½(${F0})(${t1}) = <b>${s3(I)} N·s</b>`, `${m}(${v0}) + ${s3(I)} = ${m}v₂ → v₂ = <b>${s3(v)} m/s</b>`],
            draw: () => plot([{ pts: [[0, 0], [t1 / 2, F0], [t1, 0]], col: CL.amb }, { area: [[0, 0], [t1 / 2, F0], [t1, 0]], col: 'rgba(245,158,11,.18)' }, { lab: [t1 / 2, F0 * 0.35, 'impulse = area', 'middle'], col: CL.mute }], { x0: 0, x1: t1 * 1.2, y0: 0, y1: F0 * 1.25, xl: 't (s)', yl: 'F (N)', xt: [t1 / 2, t1], yt: [F0] }) };
    });
    P(['dyimp'], 'both', 'Two skaters push apart', () => {
        const mA = pr([50, 60, 70]), mB = pr([40, 45, 80]), vA = pr([1, 1.5, 2]), vB = mA * vA / mB, E = 0.5 * mA * vA * vA + 0.5 * mB * vB * vB;
        return { tag: 'Conservation', statement: `Two skaters, A (${sp('sky', mA + ' kg')}) and B (${sp('sky', mB + ' kg')}), stand at rest on smooth ice and push off each other. A moves away at ${sp('amb', vA + ' m/s')}. Find B’s speed and the kinetic energy their muscles produced.`,
            givens: [`m_A = ${mA} kg`, `m_B = ${mB} kg`, `v_A = ${vA} m/s`], required: ['v_B', 'T₂'], eqs: ['Σmv₁ = Σmv₂', 'T = Σ½mv²'],
            inputs: [inp('v', 'v_B', 'm/s', vB, 'm_A v_A/m_B'), inp('E', 'T₂', 'J', E, '½m_A v_A² + ½m_B v_B²')],
            setup: ['No horizontal external force: the pair’s momentum stays zero.'],
            steps: [`0 = ${mA}(${vA}) − ${mB}v_B → v_B = <b>${s3(vB)} m/s</b>`, `T₂ = ½(${mA})(${vA})² + ½(${mB})(${s3(vB)})² = <b>${s3(E)} J</b>`],
            draw: () => ln(80, 280, 660, 280, CL.sky, 2) + ci(320, 170, 16, '#1e293b', CL.mute) + ln(320, 186, 320, 250, CL.mute, 5) + ci(420, 175, 14, '#1e293b', CL.mute) + ln(420, 189, 420, 250, CL.mute, 5) + tx(320, 305, 'A', CL.ink, 13) + tx(420, 305, 'B', CL.ink, 13) + ar(300, 220, 220, 220, CL.amb) + tx(240, 210, `${vA} m/s`, CL.amb, 12) + ar(440, 220, 520, 220, CL.teal) + tx(490, 210, 'v_B ?', CL.teal, 12) };
    });

    // ================= Ch 3C · Angular momentum =================
    P(['dyang'], '2D', 'Puck on a string pulled through a hole', () => {
        const r1 = pr([0.6, 0.8, 1.0]), v1 = pr([1.5, 2, 2.5]), r2 = r1 * pr([0.4, 0.5, 0.6]), m = pr([0.2, 0.3, 0.5]);
        const v2 = r1 * v1 / r2, U = 0.5 * m * (v2 * v2 - v1 * v1), T2 = m * v2 * v2 / r2;
        return { tag: 'Angular momentum', statement: `A ${sp('sky', m + ' kg')} puck slides on smooth ice in a circle of radius ${sp('amb', r1 + ' m')} at ${sp('sky', v1 + ' m/s')}, held by a string through a hole at the center. The string is slowly pulled until the radius is ${sp('amb', s3(r2) + ' m')}. Find the new speed, the work done by the pull and the final string tension.`,
            givens: [`m = ${m} kg`, `r₁ = ${r1} m, v₁ = ${v1} m/s`, `r₂ = ${s3(r2)} m`], required: ['v₂', 'U', 'T₂'], eqs: ['H_O = mrv constant', 'U = ΔT', 'T = mv²/r'],
            inputs: [inp('v', 'v₂', 'm/s', v2, 'r₁v₁/r₂'), inp('U', 'U', 'J', U, '½m(v₂² − v₁²)'), inp('T', 'T₂', 'N', T2, 'mv₂²/r₂')],
            setup: ['The string force always passes through the hole: no moment about O, so H_O is conserved.', 'Kinetic energy is not conserved: the pull does work.'],
            steps: [`v₂ = ${r1}(${v1})/${s3(r2)} = <b>${s3(v2)} m/s</b>`, `U = ½(${m})(${s3(v2)}² − ${v1}²) = <b>${s3(U)} J</b>`, `T₂ = ${m}(${s3(v2)})²/${s3(r2)} = <b>${s3(T2)} N</b>`],
            draw: () => { const c = [300, 190], k = 140 / r1; return ci(c[0], c[1], r1 * k, 'none', CL.dim, 1.5) + ci(c[0], c[1], r2 * k, 'none', CL.teal, 2) + dot(c[0], c[1], 5, CL.mute) + ln(c[0], c[1], c[0] + r1 * k, c[1], '#cbd5e1', 1.5) + ci(c[0] + r1 * k, c[1], 10, '#0f2236', CL.sky) + ar(c[0] + r1 * k, c[1], c[0] + r1 * k, c[1] - 70, CL.sky) + tx(c[0] + r1 * k + 10, c[1] - 60, 'v₁', CL.sky, 13, 'start') + tx(c[0] + 8, c[1] + 20, 'hole O', CL.mute, 11, 'start') + card(['H_O = m r v stays constant', 'r ↓  →  v ↑'], 470, 60); } };
    });
    P(['dyang'], '2D', 'Angular momentum of a particle about a point', () => {
        let m, vx, vy, x, y; do { m = pr([2, 3, 4]); vx = pr([3, 4, 5]); vy = pr([-2, 2, 3]); x = pr([1, 2, 3]); y = pr([1, 2, -1]); } while (x * vy === y * vx);
        const H = m * (x * vy - y * vx);
        return { tag: 'H_O', statement: `A ${sp('sky', m + ' kg')} particle is at ${sp('amb', `(${x}, ${y}) m`)} with velocity ${sp('sky', `v = ${vx}i + ${vy}j m/s`)}. Find its angular momentum about the origin O (positive counterclockwise) and the perpendicular distance from O to its line of motion.`,
            givens: [`m = ${m} kg`, `r = ${x}i + ${y}j m`, `v = ${vx}i + ${vy}j m/s`], required: ['H_O', 'd'], eqs: ['H_O = r × mv = m(x v_y − y vₓ)', 'H_O = m v d'],
            inputs: [inp('H', 'H_O', 'kg·m²/s', H, 'm(x v_y − y vₓ)'), inp('d', 'd', 'm', Math.abs(H) / (m * sq(vx * vx + vy * vy)), '|H_O|/(m v)')],
            setup: ['In the plane, r × mv has only a k component.'],
            steps: [`H_O = ${m}[${x}(${vy}) − (${y})(${vx})] = <b>${s3(H)} kg·m²/s</b>`, `d = |H_O|/(m|v|) = ${s3(Math.abs(H))}/(${m}·${s3(sq(vx * vx + vy * vy))}) = <b>${s3(Math.abs(H) / (m * sq(vx * vx + vy * vy)))} m</b>`],
            draw: () => { const O = [260, 230], k = 45; return ln(120, O[1], 640, O[1], CL.mute, 1.5) + ln(O[0], 350, O[0], 40, CL.mute, 1.5) + tx(O[0] - 12, O[1] + 18, 'O', CL.mute, 12) + ln(O[0], O[1], O[0] + x * k, O[1] - y * k, CL.dim, 1.5, '4,4') + dot(O[0] + x * k, O[1] - y * k, 7, CL.sky) + ar(O[0] + x * k, O[1] - y * k, O[0] + x * k + vx * 18, O[1] - y * k - vy * 18, CL.amb) + tx(O[0] + x * k + vx * 18 + 6, O[1] - y * k - vy * 18, 'v', CL.amb, 13, 'start') + tx(O[0] + x * k + 10, O[1] - y * k + 18, `(${x}, ${y})`, CL.mute, 12, 'start'); } };
    });

    // ================= Ch 3D · Impact =================
    P(['dyimpact'], 'both', 'Direct central impact', () => {
        let mA, mB, vA, vB, e; do { mA = pr([1, 2, 3, 4]); mB = pr([2, 3, 5]); vA = pr([4, 5, 6, 8]); vB = pr([0, -1, -2, 1]); e = pr([0.4, 0.5, 0.6, 0.8]); } while (Math.abs((mA * vA + mB * vB + mA * e * (vA - vB)) / (mA + mB) - e * (vA - vB)) < 0.05);
        const vB2 = (mA * vA + mB * vB + mA * e * (vA - vB)) / (mA + mB), vA2 = vB2 - e * (vA - vB), dT = 0.5 * mA * vA * vA + 0.5 * mB * vB * vB - 0.5 * mA * vA2 * vA2 - 0.5 * mB * vB2 * vB2;
        return { tag: 'Impact', statement: `Ball A (${sp('sky', mA + ' kg')}) moving right at ${sp('sky', vA + ' m/s')} strikes ball B (${sp('sky', mB + ' kg')}) moving ${vB < 0 ? 'left at ' + sp('sky', -vB + ' m/s') : vB > 0 ? 'right at ' + sp('sky', vB + ' m/s') : 'nowhere (at rest)'} head-on. The coefficient of restitution is ${sp('amb', 'e = ' + e)}. Find both velocities after impact (right positive) and the kinetic energy lost.`,
            givens: [`m_A = ${mA} kg, v_A = ${vA} m/s`, `m_B = ${mB} kg, v_B = ${vB} m/s`, `e = ${e}`], required: ['v′_A', 'v′_B', 'ΔT lost'], eqs: ['m_A v_A + m_B v_B = m_A v′_A + m_B v′_B', 'e = (v′_B − v′_A)/(v_A − v_B)'],
            inputs: [inp('a', 'v′_A', 'm/s', vA2, 'momentum + e'), inp('b', 'v′_B', 'm/s', vB2, 'momentum + e'), inp('dT', 'ΔT lost', 'J', dT, 'T₁ − T₂')],
            setup: ['Momentum of the pair is conserved along the line of centers.', 'Restitution gives the second equation.'],
            steps: [`${mA}(${vA}) + ${mB}(${vB}) = ${mA}v′_A + ${mB}v′_B`, `v′_B − v′_A = ${e}(${vA} − (${vB})) = ${s3(e * (vA - vB))}`, `v′_A = <b>${s3(vA2)} m/s</b>, v′_B = <b>${s3(vB2)} m/s</b>`, `ΔT = <b>${s3(dT)} J</b> lost`],
            draw: () => ln(80, 250, 660, 250, CL.dim, 1.5) + ci(280, 210, 30, '#0f2236', CL.sky) + tx(280, 215, 'A', CL.ink, 14, 'middle', 'bold') + ci(420, 210, 34, '#0f2236', CL.amb) + tx(420, 215, 'B', CL.ink, 14, 'middle', 'bold') + ar(230, 150, 310, 150, CL.sky) + tx(270, 140, `${vA} m/s`, CL.sky, 12) + (vB ? ar(420, 150, 420 + Math.sign(vB) * 70, 150, CL.amb) + tx(420 + Math.sign(vB) * 40, 140, `${Math.abs(vB)} m/s`, CL.amb, 12) : tx(420, 150, 'at rest', CL.amb, 12)) + tx(370, 300, `e = ${e}`, CL.mute, 13) };
    });
    P(['dyimpact'], 'both', 'Plastic impact: coupling railcars', () => {
        const mA = pr([20, 25, 30]), mB = pr([15, 20, 35]), vA = pr([1, 1.5, 2]), vB = pr([0, 0.5]);
        const v = (mA * vA + mB * vB) / (mA + mB), dT = 1000 * (0.5 * mA * vA * vA + 0.5 * mB * vB * vB - 0.5 * (mA + mB) * v * v), pct = dT / (1000 * (0.5 * mA * vA * vA + 0.5 * mB * vB * vB)) * 100;
        return { tag: 'Plastic impact', statement: `A ${sp('sky', mA + ' Mg')} railcar rolling at ${sp('sky', vA + ' m/s')} couples to a ${sp('sky', mB + ' Mg')} car moving the same way at ${sp('sky', vB + ' m/s')}. Find their common speed and the kinetic energy lost (in kJ and as a percent).`,
            givens: [`m_A = ${mA} Mg, v_A = ${vA} m/s`, `m_B = ${mB} Mg, v_B = ${vB} m/s`, 'coupled (e = 0)'], required: ['v′', 'ΔT', '% lost'], eqs: ['v′ = (m_A v_A + m_B v_B)/(m_A + m_B)', 'ΔT = T₁ − T₂'],
            inputs: [inp('v', 'v′', 'm/s', v, 'Σmv/Σm'), inp('dT', 'ΔT', 'kJ', dT, 'T₁ − T₂'), inp('p', 'lost', '%', pct, 'ΔT/T₁')],
            setup: ['Coupling is a perfectly plastic impact: one common velocity afterward.', '1 Mg = 1000 kg.'],
            steps: [`v′ = (${mA}(${vA}) + ${mB}(${vB}))/(${mA + mB}) = <b>${s3(v)} m/s</b>`, `ΔT = <b>${s3(dT)} kJ</b> = <b>${s3(pct)}%</b> of T₁`],
            draw: () => ln(60, 280, 680, 280, CL.mute, 3) + rc(150, 200, 170, 70, '#0f2236', CL.sky, 6) + ci(180, 278, 10, '#0b1220', CL.mute) + ci(290, 278, 10, '#0b1220', CL.mute) + tx(235, 240, 'A', CL.ink, 14, 'middle', 'bold') + rc(380, 200, 170, 70, '#0f2236', CL.amb, 6) + ci(410, 278, 10, '#0b1220', CL.mute) + ci(520, 278, 10, '#0b1220', CL.mute) + tx(465, 240, 'B', CL.ink, 14, 'middle', 'bold') + ar(200, 170, 290, 170, CL.sky) + tx(245, 160, `${vA} m/s`, CL.sky, 12) + (vB ? ar(430, 170, 500, 170, CL.amb) + tx(465, 160, `${vB} m/s`, CL.amb, 12) : '') };
    });
    P(['dyimpact'], '2D', 'Ball rebounding obliquely from a wall', () => {
        const v = pr([10, 12, 15, 20]), th = pr([30, 40, 45, 60]), e = pr([0.5, 0.6, 0.7, 0.8]);
        // th measured from the wall normal
        const vn = v * cos(th * D), vt = v * sin(th * D), vn2 = e * vn, v2 = sq(vn2 * vn2 + vt * vt), th2 = Math.atan2(vt, vn2) / D;
        return { tag: 'Oblique impact', statement: `A ball hits a smooth, fixed wall at ${sp('sky', v + ' m/s')}, its path making ${sp('amb', th + '°')} with the normal to the wall. If ${sp('amb', 'e = ' + e)}, find the rebound speed and the rebound angle from the normal.`,
            givens: [`v = ${v} m/s`, `θ = ${th}° from the normal`, `e = ${e}`], required: ['v′', 'θ′'], eqs: ['v′ₙ = e vₙ', 'v′ₜ = vₜ (smooth)'],
            inputs: [inp('v', 'v′', 'm/s', v2, '√(v′ₙ² + vₜ²)'), inp('th', 'θ′', '°', th2, 'atan(vₜ/v′ₙ)')],
            setup: ['Split v into normal and tangential parts. The smooth wall cannot change vₜ; restitution scales vₙ.'],
            steps: [`vₙ = ${v} cos ${th}° = ${s3(vn)}, vₜ = ${s3(vt)} m/s`, `v′ₙ = ${e}(${s3(vn)}) = ${s3(vn2)} m/s`, `v′ = <b>${s3(v2)} m/s</b>, θ′ = atan(${s3(vt)}/${s3(vn2)}) = <b>${s3(th2)}°</b>`],
            draw: () => { const P0 = [500, 190]; return wall(500, 60, 320, false) + ln(380, P0[1], 500, P0[1], CL.dim, 1.5, '4,4') + tx(380, P0[1] - 8, 'normal', CL.mute, 11) + ar(P0[0] - 180 * cos(th * D), P0[1] - 180 * sin(th * D), P0[0] - 8, P0[1] - 4, CL.sky) + tx(P0[0] - 190 * cos(th * D), P0[1] - 190 * sin(th * D) - 8, `${v} m/s`, CL.sky, 12) + ar(P0[0] - 8, P0[1] + 4, P0[0] - 150 * cos(th2 * D), P0[1] + 150 * sin(th2 * D), CL.teal) + tx(P0[0] - 160 * cos(th2 * D), P0[1] + 165 * sin(th2 * D), 'v′', CL.teal, 13) + angLab(P0[0], P0[1], 50, 180, 180 - th, 'θ') + ci(P0[0] - 12, P0[1], 10, '#0f2236', CL.sky); } };
    });
