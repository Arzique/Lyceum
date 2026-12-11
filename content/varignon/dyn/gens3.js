    // ================= Ch 4 · Systems of particles =================
    P(['dysys'], '2D', 'Shell bursting into two fragments', () => {
        const M = pr([10, 12, 15, 20]), v = pr([150, 200, 250]), m1 = pr([3, 4, 5]), u1 = pr([80, 100, 120]);
        const m2 = M - m1, v2x = M * v / m2, v2y = -m1 * u1 / m2, v2 = sq(v2x * v2x + v2y * v2y), ang = Math.atan2(v2y, v2x) / D, dT = 0.5 * m1 * u1 * u1 + 0.5 * m2 * v2 * v2 - 0.5 * M * v * v;
        return { tag: 'Momentum', statement: `A ${sp('sky', M + ' kg')} shell moving horizontally at ${sp('sky', v + ' m/s')} bursts into two pieces. A ${sp('amb', m1 + ' kg')} piece moves straight up at ${sp('amb', u1 + ' m/s')} just after the burst. Find the speed and direction (from horizontal) of the other piece, and the energy released.`,
            givens: [`M = ${M} kg, v = ${v} m/s horizontal`, `m₁ = ${m1} kg, v₁ = ${u1} m/s up`], required: ['v₂', 'angle', 'ΔT'], eqs: ['Mv = m₁v₁ + m₂v₂ (vector)', 'ΔT = T₂ − T₁'],
            inputs: [inp('v', 'v₂', 'm/s', v2, '√(v₂ₓ² + v₂ᵧ²)'), inp('a', 'angle', '°', ang, 'below horizontal: negative'), inp('E', 'ΔT', 'kJ', dT / 1000, 'T₂ − T₁')],
            setup: ['The burst forces are internal; gravity’s impulse during the instant is negligible, so momentum is conserved in both directions.'],
            steps: [`x: ${M}(${v}) = ${m2}v₂ₓ → v₂ₓ = ${s3(v2x)} m/s`, `y: 0 = ${m1}(${u1}) + ${m2}v₂ᵧ → v₂ᵧ = ${s3(v2y)} m/s`, `v₂ = <b>${s3(v2)} m/s</b> at <b>${s3(ang)}°</b>`, `ΔT = <b>${s3(dT / 1000)} kJ</b>`],
            draw: () => { const O = [300, 200]; return ci(O[0], O[1], 14, '#1e293b', CL.mute) + arD(O[0] - 170, O[1], O[0] - 20, O[1], CL.mute) + tx(O[0] - 100, O[1] - 10, `${v} m/s`, CL.mute, 12) + ar(O[0], O[1], O[0], O[1] - 120, CL.amb) + tx(O[0] + 10, O[1] - 110, `${m1} kg, ${u1} m/s`, CL.amb, 12, 'start') + ar(O[0], O[1], O[0] + 200 * cos(ang * D), O[1] - 200 * sin(ang * D), CL.teal) + tx(O[0] + 210 * cos(ang * D), O[1] - 210 * sin(ang * D) + 14, `${m2} kg`, CL.teal, 12, 'start'); } };
    });
    P(['dysys'], 'both', 'Person walking on a floating boat', () => {
        const m = pr([60, 70, 80, 90]), M = pr([120, 150, 200, 300]), L_ = pr([3, 4, 5]), d = m * L_ / (m + M);
        return { tag: 'Mass center', statement: `A ${sp('sky', m + ' kg')} person walks ${sp('amb', L_ + ' m')} forward along a ${sp('sky', M + ' kg')} boat that is initially at rest. Ignoring water resistance, how far does the boat move, and how far does the person move relative to the water?`,
            givens: [`m = ${m} kg`, `M = ${M} kg`, `L = ${L_} m relative to the boat`], required: ['boat displacement', 'person displacement'], eqs: ['no horizontal external force → mass center stays put', 'm x_p + M x_b = 0', 'x_p − x_b = L'],
            inputs: [inp('d', 'boat moves back', 'm', d, 'mL/(m + M)'), inp('p', 'person moves forward', 'm', L_ - d, 'L − boat')],
            setup: ['The system starts at rest and no horizontal external force acts, so its mass center does not move.'],
            steps: [`boat: d = ${m}(${L_})/(${m} + ${M}) = <b>${s3(d)} m</b> backward`, `person: ${L_} − ${s3(d)} = <b>${s3(L_ - d)} m</b> forward`],
            draw: () => rc(40, 260, 660, 100, '#0c2a3a', 'none', 0) + pg([[180, 250], [560, 250], [520, 290], [220, 290]], '#1e293b', CL.mute) + ci(260, 200, 12, '#1e293b', CL.mute) + ln(260, 212, 260, 250, CL.mute, 5) + arD(260, 180, 460, 180, CL.amb) + tx(360, 170, `walks ${L_} m on the boat`, CL.amb, 12) + ar(380, 310, 320, 310, CL.sky) + tx(350, 335, 'boat moves back', CL.sky, 12) };
    });
    P(['dysys'], 'both', 'Velocity of the mass center and kinetic energy', () => {
        const m1 = pr([2, 3, 4]), m2 = pr([1, 2, 5]), v1 = pr([4, 6, 8]), v2 = pr([-2, -3, 1, 2]);
        const vg = (m1 * v1 + m2 * v2) / (m1 + m2), T = 0.5 * m1 * v1 * v1 + 0.5 * m2 * v2 * v2, Tg = 0.5 * (m1 + m2) * vg * vg, Trel = T - Tg;
        return { tag: 'Mass center', statement: `Two sliders on a straight track: ${sp('sky', m1 + ' kg')} moving at ${sp('sky', v1 + ' m/s')} and ${sp('sky', m2 + ' kg')} moving at ${sp('sky', v2 + ' m/s')} (same axis, sign gives direction). Find the velocity of their mass center, the total kinetic energy and the part of it due to motion relative to the mass center.`,
            givens: [`m₁ = ${m1} kg, v₁ = ${v1} m/s`, `m₂ = ${m2} kg, v₂ = ${v2} m/s`], required: ['v̄', 'T', 'T_rel'], eqs: ['v̄ = Σmv/Σm', 'T = ½m v̄² + Σ½mᵢρ̇ᵢ²'],
            inputs: [inp('vg', 'v̄', 'm/s', vg, 'Σmv/Σm'), inp('T', 'T', 'J', T, 'Σ½mv²'), inp('Tr', 'T_rel', 'J', Trel, 'T − ½m v̄²')],
            setup: ['The relative part is the most energy that a collision between them could ever remove.'],
            steps: [`v̄ = (${m1}·${v1} + ${m2}·${v2})/${m1 + m2} = <b>${s3(vg)} m/s</b>`, `T = <b>${s3(T)} J</b>`, `½m v̄² = ${s3(Tg)} J → T_rel = <b>${s3(Trel)} J</b>`],
            draw: () => ln(80, 250, 660, 250, CL.mute, 3) + block(220, 195, 80, 55, `${m1} kg`) + block(440, 195, 80, 55, `${m2} kg`, CL.amb) + ar(260, 175, 260 + 10 * v1, 175, CL.sky) + tx(260, 165, `${v1} m/s`, CL.sky, 12) + ar(480, 175, 480 + 10 * v2, 175, CL.amb) + tx(480, 165, `${v2} m/s`, CL.amb, 12) };
    });

    // ================= Ch 5 · Rotation =================
    P(['dyrot'], 'both', 'Flywheel spin-up at constant α', () => {
        const n1 = pr([0, 300, 600]), n2 = n1 + pr([600, 900, 1200]), t = pr([4, 5, 6, 8]);
        const w1 = n1 * 2 * PI / 60, w2 = n2 * 2 * PI / 60, al = (w2 - w1) / t, th = 0.5 * (w1 + w2) * t, rev = th / (2 * PI);
        return { tag: 'Constant α', statement: `A flywheel speeds up uniformly from ${sp('sky', n1 + ' rev/min')} to ${sp('sky', n2 + ' rev/min')} in ${sp('amb', t + ' s')}. Find its angular acceleration and the number of revolutions it turns in that time.`,
            givens: [`n₁ = ${n1} rev/min`, `n₂ = ${n2} rev/min`, `t = ${t} s`], required: ['α', 'revolutions'], eqs: ['ω = ω₀ + αt', 'θ = ½(ω₀ + ω)t', '1 rev/min = 2π/60 rad/s'],
            inputs: [inp('a', 'α', 'rad/s²', al, '(ω₂ − ω₁)/t'), inp('n', 'revolutions', 'rev', rev, 'θ/2π')],
            setup: ['Convert to rad/s first.'],
            steps: [`ω₁ = ${s3(w1)}, ω₂ = ${s3(w2)} rad/s`, `α = (${s3(w2)} − ${s3(w1)})/${t} = <b>${s3(al)} rad/s²</b>`, `θ = ½(${s3(w1)} + ${s3(w2)})(${t}) = ${s3(th)} rad = <b>${s3(rev)} rev</b>`],
            draw: () => ci(330, 190, 120, '#0f2236', CL.sky, 3) + ci(330, 190, 30, '#1e293b', CL.mute) + [0, 60, 120, 180, 240, 300].map(a => ln(330 + 30 * cos(a * D), 190 + 30 * sin(a * D), 330 + 115 * cos(a * D), 190 + 115 * sin(a * D), CL.dim, 2)).join('') + rotArrow(330, 190, 150, true, CL.vio, 'ω, α') + card([`${n1} → ${n2} rev/min`, `in ${t} s`], 480, 60) };
    });
    P(['dyrot'], '2D', 'Velocity and acceleration of a point on a rotating body', () => {
        const r = pr([0.2, 0.3, 0.4, 0.5]), w = pr([4, 6, 8, 10]), al = pr([5, 10, 15, -8]);
        const v = r * w, an = r * w * w, at = r * al, a = sq(an * an + at * at);
        return { tag: 'Points', statement: `A disk rotates about a fixed axis through its center with ${sp('amb', `ω = ${w} rad/s`)} and ${sp('amb', `α = ${al} rad/s²`)} at this instant. For a point ${sp('sky', r + ' m')} from the axis, find its speed, its normal and tangential acceleration and the total acceleration.`,
            givens: [`r = ${r} m`, `ω = ${w} rad/s`, `α = ${al} rad/s²`], required: ['v', 'aₙ', 'aₜ', 'a'], eqs: ['v = rω', 'aₙ = rω²', 'aₜ = rα'],
            inputs: [inp('v', 'v', 'm/s', v, 'rω'), inp('an', 'aₙ', 'm/s²', an, 'rω²'), inp('at', 'aₜ', 'm/s²', at, 'rα'), inp('a', 'a', 'm/s²', a, '√(aₙ² + aₜ²)')],
            setup: ['The point moves on a circle about the axis; aₙ points to the axis.'],
            steps: [`v = ${r}(${w}) = <b>${s3(v)} m/s</b>`, `aₙ = ${r}(${w})² = <b>${s3(an)} m/s²</b>`, `aₜ = ${r}(${al}) = <b>${s3(at)} m/s²</b>`, `a = <b>${s3(a)} m/s²</b>`],
            draw: () => { const c = [300, 190], R = 140, px = c[0] + R * cos(40 * D), py = c[1] - R * sin(40 * D); return ci(c[0], c[1], R + 20, '#0f2236', CL.sky, 2.5) + dot(c[0], c[1], 5, CL.mute) + ln(c[0], c[1], px, py, CL.dim, 1.5, '4,4') + dot(px, py, 6, CL.amb) + ar(px, py, px - 70 * sin(40 * D), py - 70 * cos(40 * D), CL.sky) + tx(px - 80 * sin(40 * D), py - 80 * cos(40 * D), 'v', CL.sky, 13) + ar(px, py, px - 60 * cos(40 * D), py + 60 * sin(40 * D), CL.rose) + tx(px - 52 * cos(40 * D) - 6, py + 64 * sin(40 * D) + 10, 'aₙ', CL.rose, 12, 'end') + rotArrow(c[0], c[1], 40, true, CL.vio, 'ω') + tx(c[0] + 50, c[1] + 20, `r = ${r} m`, CL.mute, 12, 'start'); } };
    });
    P(['dyrot'], 'both', 'Gear train lifting a load', () => {
        const rA = pr([0.05, 0.06, 0.08]), rB = pr([0.15, 0.2, 0.24]), rC = pr([0.1, 0.12, 0.15]), wA = pr([20, 30, 40]), aA = pr([4, 6, 8]);
        const wB = wA * rA / rB, aB = aA * rA / rB, v = rC * wB, a = rC * aB;
        return { tag: 'Gears', statement: `Motor gear A (radius ${sp('sky', rA + ' m')}) drives gear B (radius ${sp('sky', rB + ' m')}). Gear B is keyed to a drum of radius ${sp('sky', rC + ' m')} that winds up a cable lifting a load. At an instant A turns at ${sp('amb', wA + ' rad/s')} and speeds up at ${sp('amb', aA + ' rad/s²')}. Find ω_B, the load’s velocity and its acceleration.`,
            givens: [`r_A = ${rA} m, r_B = ${rB} m, r_C = ${rC} m`, `ω_A = ${wA} rad/s, α_A = ${aA} rad/s²`], required: ['ω_B', 'v_load', 'a_load'], eqs: ['r_Aω_A = r_Bω_B (contact speed)', 'v = r_Cω_B', 'a = r_Cα_B'],
            inputs: [inp('wB', 'ω_B', 'rad/s', wB, 'r_Aω_A/r_B'), inp('v', 'v_load', 'm/s', v, 'r_C ω_B'), inp('a', 'a_load', 'm/s²', a, 'r_C α_B')],
            setup: ['Meshing gears share the speed (and tangential acceleration) of the contact point.', 'The drum turns with B; the cable comes off tangentially.'],
            steps: [`ω_B = ${rA}(${wA})/${rB} = <b>${s3(wB)} rad/s</b>, α_B = ${s3(aB)} rad/s²`, `v = ${rC}(${s3(wB)}) = <b>${s3(v)} m/s</b>`, `a = ${rC}(${s3(aB)}) = <b>${s3(a)} m/s²</b>`],
            draw: () => ci(200, 140, 40, '#0f2236', CL.sky, 2.5) + tx(200, 145, 'A', CL.ink, 13, 'middle', 'bold') + ci(330, 140, 90, '#0f2236', CL.amb, 2.5) + ci(330, 140, 55, '#1e293b', CL.mute, 2) + tx(330, 100, 'B', CL.ink, 13, 'middle', 'bold') + tx(330, 150, 'drum', CL.mute, 11) + rope(385, 140, 385, 270) + block(355, 270, 60, 50, 'load') + rotArrow(200, 140, 55, true, CL.vio, 'ω_A') + ar(430, 300, 430, 240, CL.teal) + tx(440, 270, 'v, a', CL.teal, 12, 'start') };
    });

    // ================= Ch 5 · Absolute motion =================
    P(['dyabs'], '2D', 'Rolling wheel: speeds of points', () => {
        const r = pr([0.3, 0.35, 0.4, 0.5]), v = pr([5, 8, 10, 12]), w = v / r;
        return { tag: 'Rolling', statement: `A wheel of radius ${sp('amb', r + ' m')} rolls without slipping; its center moves at ${sp('sky', v + ' m/s')}. Find its angular velocity, the speed of the top point and the speed of a point on the rim level with the center.`,
            givens: [`r = ${r} m`, `v_O = ${v} m/s`], required: ['ω', 'v_top', 'v_side'], eqs: ['v_O = rω (no slip)', 'v_top = 2rω', 'v_side = √2 rω'],
            inputs: [inp('w', 'ω', 'rad/s', w, 'v_O / r'), inp('vt', 'v_top', 'm/s', 2 * v, '2 v_O'), inp('vs', 'v_side', 'm/s', Math.SQRT2 * v, '√2 v_O')],
            setup: ['Rolling without slip: s = rθ, so v_O = rω.', 'Each rim point’s velocity = v_O + its velocity relative to O (rω, tangent).'],
            steps: [`ω = ${v}/${r} = <b>${s3(w)} rad/s</b>`, `top: v_O + rω = <b>${s3(2 * v)} m/s</b>`, `side: √(v_O² + (rω)²) = <b>${s3(Math.SQRT2 * v)} m/s</b>`],
            draw: () => ground(80, 660, 320) + wheel(370, 200, 120) + ar(370, 200, 450, 200, CL.sky) + tx(458, 205, 'v_O', CL.sky, 12, 'start') + ar(370, 80, 530, 80, CL.teal) + tx(538, 85, '2v_O', CL.teal, 12, 'start') + dot(370, 320, 5, CL.rose) + tx(385, 345, 'contact: v = 0', CL.rose, 12, 'start') + rotArrow(370, 200, 30, false, CL.vio, 'ω') };
    });
    P(['dyabs'], '2D', 'Slider driven by a link: differentiate the geometry', () => {
        const L_ = pr([0.4, 0.5, 0.6]), th = pr([30, 40, 50, 60]), thd = pr([2, 3, 4]), thdd = pr([0, 1, -2]);
        // x = L cos θ, both ends constrained (rod with one end on vertical line at origin, other on horizontal)
        const x = L_ * cos(th * D), xd = -L_ * sin(th * D) * thd, xdd = -L_ * cos(th * D) * thd * thd - L_ * sin(th * D) * thdd;
        return { tag: 'Absolute', statement: `Rod AB of length ${sp('amb', L_ + ' m')} has end A sliding on a vertical guide and end B sliding on a horizontal guide; x is the distance of B from the corner and θ is the rod’s angle with the horizontal. At ${sp('amb', `θ = ${th}°`)}, ${sp('sky', `θ̇ = ${thd} rad/s`)} and ${sp('sky', `θ̈ = ${thdd} rad/s²`)}. Find ẋ and ẍ.`,
            givens: [`L = ${L_} m`, `θ = ${th}°`, `θ̇ = ${thd} rad/s`, `θ̈ = ${thdd} rad/s²`], required: ['ẋ', 'ẍ'], eqs: ['x = L cos θ', 'ẋ = −L sin θ·θ̇', 'ẍ = −L cos θ·θ̇² − L sin θ·θ̈'],
            inputs: [inp('xd', 'ẋ', 'm/s', xd, '−L sin θ θ̇'), inp('xdd', 'ẍ', 'm/s²', xdd, 'chain rule twice')],
            setup: ['Write the geometric relation, then differentiate in time before substituting numbers.'],
            steps: [`ẋ = −${L_} sin ${th}°(${thd}) = <b>${s3(xd)} m/s</b>`, `ẍ = −${L_} cos ${th}°(${thd})² − ${L_} sin ${th}°(${thdd}) = <b>${s3(xdd)} m/s²</b>`],
            draw: () => { const O = [200, 300], k = 380, B = [O[0] + L_ * k * cos(th * D), O[1]], A = [O[0], O[1] - L_ * k * sin(th * D)]; return ground(160, 640, 300) + wall(200, 40, 300, true) + ln(A[0], A[1], B[0], B[1], CL.mute, 6) + rc(A[0] - 12, A[1] - 12, 24, 24, '#0f2236', CL.sky, 3) + rc(B[0] - 14, B[1] - 24, 28, 24, '#0f2236', CL.sky, 3) + tx(A[0] + 18, A[1], 'A', CL.ink, 13, 'start') + tx(B[0], B[1] - 32, 'B', CL.ink, 13) + angLab(B[0], B[1], 50, 180 - th, 180, 'θ') + ln(O[0], 330, B[0], 330, CL.dim, 1.5) + tx((O[0] + B[0]) / 2, 350, 'x', CL.mute, 13); } };
    });
    P(['dyabs'], 'both', 'Eccentric cam and follower', () => {
        const e = pr([0.02, 0.03, 0.04]), w = pr([10, 15, 20, 30]), th = pr([30, 45, 60, 120]);
        const yd = e * w * cos(th * D), ydd = -e * w * w * sin(th * D);
        return { tag: 'Absolute', statement: `A circular cam is mounted ${sp('amb', e * 1000 + ' mm')} off center on a shaft turning at a constant ${sp('sky', w + ' rad/s')}. A flat follower rests on top, so its height is y = r + e sin θ. Find the follower’s velocity and acceleration when ${sp('amb', `θ = ${th}°`)}.`,
            givens: [`e = ${e} m`, `ω = ${w} rad/s (constant)`, `θ = ${th}°`], required: ['ẏ', 'ÿ'], eqs: ['y = r + e sin θ', 'ẏ = eω cos θ', 'ÿ = −eω² sin θ'],
            inputs: [inp('v', 'ẏ', 'm/s', yd, 'eω cos θ'), inp('a', 'ÿ', 'm/s²', ydd, '−eω² sin θ')],
            setup: ['θ̇ = ω and θ̈ = 0 for a constant shaft speed.'],
            steps: [`ẏ = ${e}(${w}) cos ${th}° = <b>${s3(yd)} m/s</b>`, `ÿ = −${e}(${w})² sin ${th}° = <b>${s3(ydd)} m/s²</b>`],
            draw: () => { const O = [330, 230], ec = 40 * (e / 0.04), R = 90, C = [O[0] + ec * cos(th * D), O[1] - ec * sin(th * D)]; return ci(C[0], C[1], R, '#0f2236', CL.sky, 2.5) + dot(O[0], O[1], 5, CL.mute) + dot(C[0], C[1], 4, CL.sky) + ln(O[0], O[1], C[0], C[1], CL.amb, 2) + rc(O[0] - 60, C[1] - R - 14, 120, 14, '#334155', CL.mute, 2) + ln(O[0], C[1] - R - 14, O[0], 30, CL.mute, 6) + rotArrow(O[0], O[1], 28, true, CL.vio, 'ω') + tx(O[0] + 70, 60, 'follower', CL.mute, 12, 'start'); } };
    });

    // ================= Ch 5 · Relative velocity =================
    P(['dyrelv'], '2D', 'Slider-crank: rod angular velocity and piston speed', () => {
        const r = pr([0.08, 0.1, 0.12]), l = pr([0.3, 0.35, 0.4]), w = pr([10, 15, 20, 25]), th = pr([30, 45, 60, 120, 135]);
        const px = sq(l * l - r * r * sin(th * D) ** 2), wab = -w * r * cos(th * D) / px, vA = -w * r * sin(th * D) + wab * r * sin(th * D);
        return { tag: 'Relative velocity', statement: `In a slider-crank, crank OB (${sp('sky', r + ' m')}) turns counterclockwise at a constant ${sp('amb', w + ' rad/s')}; connecting rod BA is ${sp('sky', l + ' m')} and piston A moves along the horizontal line through O, to the right of O. At ${sp('amb', `θ = ${th}°`)} (crank angle from OA), find the rod’s angular velocity (CCW positive) and the piston velocity (right positive).`,
            givens: [`OB = ${r} m, BA = ${l} m`, `ω_OB = ${w} rad/s CCW`, `θ = ${th}°`], required: ['ω_AB', 'v_A'], eqs: ['v_B = ω × r_B', 'v_A = v_B + ω_AB × r_A/B', 'v_A horizontal'],
            inputs: [inp('w', 'ω_AB', 'rad/s', wab, 'j-components'), inp('v', 'v_A', 'm/s', vA, 'i-components')],
            setup: ['r_B = r(cos θ i + sin θ j); r_A/B = √(l² − r²sin²θ) i − r sin θ j.', 'v_B = ω r(−sin θ i + cos θ j). The j-component of v_A is zero: that gives ω_AB.'],
            steps: [`r_A/B = ${s3(px)}i − ${s3(r * sin(th * D))}j m`, `j: ${w}(${r}) cos ${th}° + ω_AB(${s3(px)}) = 0 → ω_AB = <b>${s3(wab)} rad/s</b>`, `i: v_A = −${w}(${r}) sin ${th}° + ω_AB(${s3(r * sin(th * D))}) = <b>${s3(vA)} m/s</b>`],
            draw: () => { const O = [220, 230], k = 700, B = [O[0] + r * k * cos(th * D), O[1] - r * k * sin(th * D)], A = [O[0] + (r * cos(th * D) + px) * k, O[1]]; return ln(150, O[1] + 22, 700, O[1] + 22, CL.dim, 1.5) + ci(O[0], O[1], 8, '#0b1220', CL.mute) + ln(O[0], O[1], B[0], B[1], CL.amb, 6) + ln(B[0], B[1], A[0], A[1], CL.mute, 6) + dot(B[0], B[1], 5, CL.ink) + rc(A[0] - 24, A[1] - 18, 48, 36, '#0f2236', CL.sky, 3) + tx(O[0] - 14, O[1] + 4, 'O', CL.mute, 13, 'end') + tx(B[0], B[1] - 12, 'B', CL.ink, 13) + tx(A[0], A[1] - 26, 'A', CL.ink, 13) + rotArrow(O[0], O[1], 36, true, CL.vio, 'ω') + angLab(O[0], O[1], 60, 0, th, 'θ'); } };
    });
    P(['dyrelv'], '2D', 'Sliding rod: velocity of the upper end', () => {
        const L_ = pr([1, 1.2, 1.5, 2]), th = pr([30, 40, 50, 60]), vA = pr([0.5, 1, 1.5, 2]);
        // A on floor moving right (away from wall), B on wall moving down; θ rod angle with floor
        const w = vA / (L_ * sin(th * D)), vB = w * L_ * cos(th * D);
        return { tag: 'Relative velocity', statement: `A ${sp('amb', L_ + ' m')} bar leans against a wall. Its lower end A slides away from the wall along the floor at ${sp('sky', vA + ' m/s')}. When the bar makes ${sp('amb', th + '°')} with the floor, find its angular velocity and the velocity of the upper end B.`,
            givens: [`L = ${L_} m`, `v_A = ${vA} m/s away from the wall`, `θ = ${th}°`], required: ['ω', 'v_B'], eqs: ['v_B = v_A + ω × r_B/A', 'v_A horizontal, v_B vertical'],
            inputs: [inp('w', 'ω', 'rad/s', w, 'v_A/(L sin θ)'), inp('v', 'v_B (down)', 'm/s', vB, 'ωL cos θ')],
            setup: ['r_B/A = −L cos θ i + L sin θ j (from A on the floor to B on the wall).', 'The horizontal component of v_B is zero; that fixes ω.'],
            steps: [`i: 0 = ${vA} − ω(${L_} sin ${th}°) → ω = <b>${s3(w)} rad/s</b>`, `j: v_B = −ω(${L_} cos ${th}°) → <b>${s3(vB)} m/s</b> downward`],
            draw: () => { const O = [180, 320], k = 220 / L_, A = [O[0] + L_ * k * cos(th * D), O[1]], B = [O[0], O[1] - L_ * k * sin(th * D)]; return ground(140, 660, 320) + wall(180, 40, 320, true) + ln(A[0], A[1], B[0], B[1], CL.mute, 7) + dot(A[0], A[1], 6, CL.sky) + dot(B[0], B[1], 6, CL.sky) + tx(A[0], A[1] + 24, 'A', CL.ink, 13) + tx(B[0] + 14, B[1], 'B', CL.ink, 13, 'start') + ar(A[0], A[1] - 12, A[0] + 80, A[1] - 12, CL.sky) + tx(A[0] + 90, A[1] - 8, `${vA} m/s`, CL.sky, 12, 'start') + ar(B[0] + 22, B[1], B[0] + 22, B[1] + 60, CL.teal) + tx(B[0] + 30, B[1] + 50, 'v_B', CL.teal, 12, 'start') + angLab(A[0], A[1], 50, 180 - th, 180, th + '°'); } };
    });
    P(['dyrelv'], '2D', 'Point on a rolling wheel by relative velocity', () => {
        const r = pr([0.25, 0.3, 0.4]), v = pr([2, 3, 4, 5]), ph = pr([30, 60, 120, 150]); // angle of point P measured CCW from the forward horizontal through O
        const w = v / r; // rolling right → clockwise ω: v_P/O = ω r tangent: for clockwise, at angle ph the relative velocity = ω r (sin ph, −cos ph)
        const vx = v + w * r * sin(ph * D), vy = -w * r * cos(ph * D), vp = sq(vx * vx + vy * vy);
        return { tag: 'Relative velocity', statement: `A wheel of radius ${sp('amb', r + ' m')} rolls to the right without slipping with its center moving at ${sp('sky', v + ' m/s')}. Point P on the rim is at ${sp('amb', ph + '°')} counterclockwise from the forward horizontal through the center. Find the components and the magnitude of v_P.`,
            givens: [`r = ${r} m`, `v_O = ${v} m/s →`, `P at ${ph}° from the forward horizontal`], required: ['v_Px', 'v_Py', '|v_P|'], eqs: ['ω = v_O/r (clockwise)', 'v_P = v_O + ω × r_P/O'],
            inputs: [inp('x', 'v_Px', 'm/s', vx, 'v_O + rω sin φ'), inp('y', 'v_Py', 'm/s', vy, '−rω cos φ'), inp('v', '|v_P|', 'm/s', vp, 'magnitude')],
            setup: ['Clockwise ω = −(v_O/r)k. r_P/O = r(cos φ i + sin φ j).', 'ω × r_P/O = (v_O/r)·r(sin φ i − cos φ j).'],
            steps: [`ω = ${v}/${r} = ${s3(w)} rad/s clockwise`, `v_Px = ${v} + ${v} sin ${ph}° = <b>${s3(vx)} m/s</b>`, `v_Py = −${v} cos ${ph}° = <b>${s3(vy)} m/s</b>`, `|v_P| = <b>${s3(vp)} m/s</b>`],
            draw: () => { const O = [330, 200], R = 120, P_ = [O[0] + R * cos(ph * D), O[1] - R * sin(ph * D)]; return ground(80, 660, 320) + wheel(O[0], O[1], R) + ar(O[0], O[1], O[0] + 80, O[1], CL.sky) + tx(O[0] + 88, O[1] + 4, 'v_O', CL.sky, 12, 'start') + dot(P_[0], P_[1], 6, CL.amb) + tx(P_[0] + 10, P_[1] - 10, 'P', CL.amb, 13, 'start') + ar(P_[0], P_[1], P_[0] + vx * 14, P_[1] - vy * 14, CL.teal) + tx(P_[0] + vx * 15, P_[1] - vy * 15 - 6, 'v_P', CL.teal, 12) + rotArrow(O[0], O[1], 30, false, CL.vio, 'ω') + angLab(O[0], O[1], 50, 0, ph, ph + '°'); } };
    });

    // ================= Ch 5 · Instantaneous center =================
    P(['dyic'], '2D', 'Sliding bar by the instantaneous center', () => {
        const L_ = pr([1, 1.2, 1.6, 2]), th = pr([35, 45, 55, 65]), vB = pr([0.6, 0.8, 1.2]);
        // B on wall moving down at vB; A on floor; IC at (A_x, B_y). r_B/C = L cos θ (horizontal), r_A/C = L sin θ
        const w = vB / (L_ * cos(th * D)), vA = w * L_ * sin(th * D), vG = w * L_ / 2;
        return { tag: 'Instant center', statement: `A ${sp('amb', L_ + ' m')} bar slides with its top end B moving down a wall at ${sp('sky', vB + ' m/s')} and its bottom end A on the floor. At ${sp('amb', th + '°')} to the floor, locate the instantaneous center and find ω, v_A and the speed of the bar’s midpoint G.`,
            givens: [`L = ${L_} m`, `v_B = ${vB} m/s down`, `θ = ${th}°`], required: ['ω', 'v_A', 'v_G'], eqs: ['v = r_C ω', 'C at the meeting of the perpendiculars to v_A and v_B'],
            inputs: [inp('w', 'ω', 'rad/s', w, 'v_B / (L cos θ)'), inp('vA', 'v_A', 'm/s', vA, 'ω L sin θ'), inp('vG', 'v_G', 'm/s', vG, 'ω L/2')],
            setup: ['Perpendicular to v_B (vertical) through B is horizontal; perpendicular to v_A (horizontal) through A is vertical. C is where they meet.', 'C, A, B and the corner form a rectangle: CG = L/2.'],
            steps: [`r_B/C = ${L_} cos ${th}° = ${s3(L_ * cos(th * D))} m → ω = <b>${s3(w)} rad/s</b>`, `r_A/C = ${L_} sin ${th}° = ${s3(L_ * sin(th * D))} m → v_A = <b>${s3(vA)} m/s</b>`, `r_G/C = L/2 → v_G = <b>${s3(vG)} m/s</b>`],
            draw: () => { const O = [180, 320], k = 220 / L_, A = [O[0] + L_ * k * cos(th * D), O[1]], B = [O[0], O[1] - L_ * k * sin(th * D)], C = [A[0], B[1]]; return ground(140, 660, 320) + wall(180, 40, 320, true) + ln(A[0], A[1], B[0], B[1], CL.mute, 7) + ln(B[0], B[1], C[0], C[1], CL.dim, 1.5, '5,4') + ln(A[0], A[1], C[0], C[1], CL.dim, 1.5, '5,4') + dot(C[0], C[1], 7, CL.rose) + tx(C[0] + 12, C[1] - 6, 'C', CL.rose, 14, 'start', 'bold') + ln(C[0], C[1], (A[0] + B[0]) / 2, (A[1] + B[1]) / 2, CL.dim, 1, '3,3') + dot((A[0] + B[0]) / 2, (A[1] + B[1]) / 2, 5, CL.amb) + tx((A[0] + B[0]) / 2 - 12, (A[1] + B[1]) / 2 + 4, 'G', CL.amb, 13, 'end') + ar(B[0] + 22, B[1], B[0] + 22, B[1] + 60, CL.sky) + tx(B[0] + 30, B[1] + 50, `${vB} m/s`, CL.sky, 12, 'start') + tx(A[0], A[1] + 24, 'A', CL.ink, 13) + tx(B[0] - 14, B[1], 'B', CL.ink, 13, 'end'); } };
    });
    P(['dyic'], '2D', 'Rolling wheel: velocity of any rim point by the IC', () => {
        const r = pr([0.3, 0.4, 0.5]), v = pr([3, 4, 6]), ph = pr([60, 90, 120, 135]); // angle at the center between the contact point and P
        const w = v / r, d = 2 * r * sin(ph * D / 2), vp = w * d;
        return { tag: 'Instant center', statement: `A wheel of radius ${sp('amb', r + ' m')} rolls without slipping with its center at ${sp('sky', v + ' m/s')}. Point P on the rim is ${sp('amb', ph + '°')} around from the contact point, measured at the center. Find ω, the distance from P to the instantaneous center and the speed of P.`,
            givens: [`r = ${r} m`, `v_O = ${v} m/s`, `angle COP = ${ph}°`], required: ['ω', 'r_P/C', 'v_P'], eqs: ['C = contact point', 'r_P/C = 2r sin(φ/2)', 'v_P = r_P/C ω'],
            inputs: [inp('w', 'ω', 'rad/s', w, 'v_O / r'), inp('d', 'r_P/C', 'm', d, '2r sin(φ/2)'), inp('v', 'v_P', 'm/s', vp, 'ω r_P/C')],
            setup: ['For rolling without slip, the contact point C has zero velocity: it is the instantaneous center.', 'The chord from C to P has length 2r sin(φ/2).'],
            steps: [`ω = ${v}/${r} = <b>${s3(w)} rad/s</b>`, `r_P/C = 2(${r}) sin ${ph / 2}° = <b>${s3(d)} m</b>`, `v_P = ${s3(w)}(${s3(d)}) = <b>${s3(vp)} m/s</b>, perpendicular to CP`],
            draw: () => { const O = [330, 200], R = 120, C = [O[0], O[1] + R], a = -90 + ph, P_ = [O[0] + R * cos(a * D), O[1] - R * sin(a * D)]; const ux = (P_[0] - C[0]), uy = (P_[1] - C[1]), L_ = Math.hypot(ux, uy); return ground(80, 660, 320) + wheel(O[0], O[1], R) + dot(C[0], C[1], 6, CL.rose) + tx(C[0] + 10, C[1] + 22, 'C', CL.rose, 13, 'start', 'bold') + ln(C[0], C[1], P_[0], P_[1], CL.dim, 1.5, '5,4') + dot(P_[0], P_[1], 6, CL.amb) + tx(P_[0] + 10, P_[1] - 8, 'P', CL.amb, 13, 'start') + ar(P_[0], P_[1], P_[0] - uy / L_ * 80, P_[1] + ux / L_ * 80, CL.teal) + ar(O[0], O[1], O[0] + 70, O[1], CL.sky) + tx(O[0] + 76, O[1] + 4, 'v_O', CL.sky, 12, 'start'); } };
    });
    P(['dyic'], '2D', 'Slider-crank by the instantaneous center', () => {
        const r = pr([0.1, 0.12]), l = pr([0.3, 0.36, 0.4]), w = pr([10, 12, 20]), th = pr([30, 40, 50, 60]);
        const px = sq(l * l - r * r * sin(th * D) ** 2), Ax = r * cos(th * D) + px, Cy = Ax * tan(th * D), BC = Ax / cos(th * D) - r, AC = Cy, wab = w * r / BC, vA = wab * AC;
        return { tag: 'Instant center', statement: `Crank OB (${sp('sky', r + ' m')}) of a slider-crank turns at ${sp('amb', w + ' rad/s')}; rod BA is ${sp('sky', l + ' m')}, and piston A slides on the horizontal line through O. At crank angle ${sp('amb', `θ = ${th}°`)}, use the instantaneous center of BA to find ω_AB and the piston speed.`,
            givens: [`OB = ${r} m, BA = ${l} m`, `ω = ${w} rad/s`, `θ = ${th}°`], required: ['ω_AB', 'v_A'], eqs: ['v_B ⟂ OB → C on line OB extended', 'v_A horizontal → C on the vertical through A', 'ω_AB = v_B/BC, v_A = ω_AB·AC'],
            inputs: [inp('w', 'ω_AB', 'rad/s', wab, 'v_B / BC'), inp('v', 'v_A', 'm/s', vA, 'ω_AB · AC')],
            setup: ['A is at x = r cos θ + √(l² − r²sin²θ).', 'C lies on line OB at x = x_A: C = (x_A, x_A tan θ).'],
            steps: [`x_A = ${s3(Ax)} m; C = (${s3(Ax)}, ${s3(Cy)}) m`, `BC = x_A/cos θ − r = ${s3(BC)} m, AC = ${s3(AC)} m`, `v_B = ${s3(w * r)} m/s → ω_AB = <b>${s3(wab)} rad/s</b>`, `v_A = <b>${s3(vA)} m/s</b>`],
            draw: () => { const O = [160, 300], k = Math.min(380 / Ax, 250 / Cy), B = [O[0] + r * k * cos(th * D), O[1] - r * k * sin(th * D)], A = [O[0] + Ax * k, O[1]], C = [A[0], O[1] - Cy * k]; return ln(120, O[1] + 20, 680, O[1] + 20, CL.dim, 1.5) + ci(O[0], O[1], 7, '#0b1220', CL.mute) + ln(O[0], O[1], B[0], B[1], CL.amb, 6) + ln(B[0], B[1], A[0], A[1], CL.mute, 6) + rc(A[0] - 22, A[1] - 16, 44, 32, '#0f2236', CL.sky, 3) + ln(B[0], B[1], C[0], C[1], CL.dim, 1.5, '5,4') + ln(A[0], A[1], C[0], C[1], CL.dim, 1.5, '5,4') + dot(C[0], C[1], 7, CL.rose) + tx(C[0] + 10, C[1], 'C', CL.rose, 14, 'start', 'bold') + tx(B[0] - 8, B[1] - 8, 'B', CL.ink, 13, 'end') + tx(A[0], A[1] + 34, 'A', CL.ink, 13) + tx(O[0] - 12, O[1] + 4, 'O', CL.mute, 13, 'end'); } };
    });

    // ================= Ch 5 · Relative acceleration =================
    P(['dyrela'], '2D', 'Rolling wheel: acceleration of the top point', () => {
        const r = pr([0.25, 0.3, 0.4, 0.5]), w = pr([3, 4, 5, 6]), al = pr([1, 2, 3, -2]);
        const aO = r * al, ax = aO + r * al, ay = -r * w * w, a = sq(ax * ax + ay * ay), aC = r * w * w;
        return { tag: 'Relative acceleration', statement: `A wheel of radius ${sp('amb', r + ' m')} rolls to the right without slipping with ${sp('sky', `ω = ${w} rad/s`)} clockwise and ${sp('sky', `α = ${al} rad/s²`)} clockwise. Find the acceleration of the center, the magnitude of the acceleration of the top point and the acceleration of the contact point.`,
            givens: [`r = ${r} m`, `ω = ${w} rad/s cw`, `α = ${al} rad/s² cw`], required: ['a_O', 'a_top', 'a_contact'], eqs: ['a_O = rα', 'a_A = a_O + (a_A/O)ₙ + (a_A/O)ₜ', '(a_A/O)ₙ = rω² toward O', '(a_A/O)ₜ = rα'],
            inputs: [inp('aO', 'a_O', 'm/s²', aO, 'rα'), inp('a', 'a_top', 'm/s²', a, '√((2rα)² + (rω²)²)'), inp('c', 'a_contact', 'm/s²', aC, 'rω² up')],
            setup: ['Rolling: a_O = rα (horizontal).', 'Top point: tangential part rα forward, normal part rω² down toward O.', 'Contact point: the tangential part cancels a_O; only rω² remains, pointing up.'],
            steps: [`a_O = ${r}(${al}) = <b>${s3(aO)} m/s²</b>`, `top: (${s3(aO)} + ${s3(r * al)})i − ${s3(r * w * w)}j → |a| = <b>${s3(a)} m/s²</b>`, `contact: <b>${s3(aC)} m/s²</b> toward O`],
            draw: () => ground(80, 660, 320) + wheel(370, 200, 120) + ar(370, 200, 370 + 30 * Math.sign(aO) + 40 * aO, 200, CL.sky) + tx(380, 190, 'a_O', CL.sky, 12, 'start') + dot(370, 80, 6, CL.amb) + ar(370, 80, 370, 150, CL.rose) + tx(380, 130, 'rω²', CL.rose, 12, 'start') + ar(370, 80, 370 + 60 * Math.sign(al), 80, CL.teal) + tx(370 + 70 * Math.sign(al), 70, 'rα', CL.teal, 12) + rotArrow(370, 200, 30, false, CL.vio, 'ω, α') };
    });
    P(['dyrela'], '2D', 'Slider-crank acceleration with the crank vertical', () => {
        const r = pr([0.08, 0.1, 0.12]), l = pr([0.3, 0.35, 0.4]), w = pr([10, 15, 20]);
        const px = sq(l * l - r * r), al = r * w * w / px, aA = al * r;
        return { tag: 'Relative acceleration', statement: `Crank OB (${sp('sky', r + ' m')}) of a slider-crank turns at a constant ${sp('amb', w + ' rad/s')} counterclockwise; rod BA is ${sp('sky', l + ' m')}, and piston A slides on the horizontal line through O. At the instant the crank is vertical (B straight above O), find α_AB and the piston’s acceleration.`,
            givens: [`OB = ${r} m, BA = ${l} m`, `ω = ${w} rad/s constant`, 'crank vertical'], required: ['α_AB', 'a_A'], eqs: ['velocities first: ω_AB = 0 here', 'a_A = a_B + α_AB × r_A/B − ω_AB² r_A/B', 'a_B = rω² toward O'],
            inputs: [inp('al', 'α_AB', 'rad/s²', al, 'rω²/√(l² − r²)'), inp('a', '|a_A|', 'm/s²', aA, 'α_AB r')],
            setup: ['With the crank vertical, v_B is horizontal and so is v_A: the rod translates for an instant, ω_AB = 0.', 'a_B = −rω² j. r_A/B = √(l² − r²) i − r j. α_AB × r_A/B = α_AB(r i + √(l² − r²) j).'],
            steps: [`j: −${r}(${w})² + α_AB(${s3(px)}) = 0 → α_AB = <b>${s3(al)} rad/s²</b>`, `i: a_A = α_AB(${r}) = <b>${s3(aA)} m/s²</b>`],
            draw: () => { const O = [220, 260], k = 700, B = [O[0], O[1] - r * k], A = [O[0] + px * k, O[1]]; return ln(150, O[1] + 22, 700, O[1] + 22, CL.dim, 1.5) + ci(O[0], O[1], 8, '#0b1220', CL.mute) + ln(O[0], O[1], B[0], B[1], CL.amb, 6) + ln(B[0], B[1], A[0], A[1], CL.mute, 6) + rc(A[0] - 24, A[1] - 18, 48, 36, '#0f2236', CL.sky, 3) + ar(B[0] - 14, B[1], B[0] - 14, B[1] + 50, CL.rose) + tx(B[0] - 22, B[1] + 30, 'a_B', CL.rose, 12, 'end') + tx(B[0], B[1] - 12, 'B', CL.ink, 13) + tx(A[0], A[1] - 26, 'A', CL.ink, 13) + rotArrow(O[0], O[1], 34, true, CL.vio, 'ω'); } };
    });
    P(['dyrela'], '2D', 'Sliding bar: angular acceleration and end acceleration', () => {
        const L_ = pr([1, 1.5, 2]), th = pr([30, 40, 50, 60]), vA = pr([0.5, 1, 1.5]);
        const thd = -vA / (L_ * sin(th * D)), thdd = -cos(th * D) * thd * thd / sin(th * D), ydd = -L_ * sin(th * D) * thd * thd + L_ * cos(th * D) * thdd;
        return { tag: 'Relative acceleration', statement: `The lower end A of a ${sp('amb', L_ + ' m')} bar slides away from a wall along the floor at a constant ${sp('sky', vA + ' m/s')}; the top end B slides down the wall. When the bar makes ${sp('amb', th + '°')} with the floor, find the bar’s angular velocity, its angular acceleration and the acceleration of B.`,
            givens: [`L = ${L_} m`, `v_A = ${vA} m/s constant`, `θ = ${th}°`], required: ['ω', 'α', 'a_B'], eqs: ['x_A = L cos θ, y_B = L sin θ', 'ẍ_A = 0', 'a_B = ÿ_B'],
            inputs: [inp('w', 'ω', 'rad/s', Math.abs(thd), 'v_A/(L sin θ)'), inp('a', 'α', 'rad/s²', Math.abs(thdd), 'ω² cot θ'), inp('aB', '|a_B|', 'm/s²', Math.abs(ydd), 'ÿ_B')],
            setup: ['x_A = L cos θ: ẋ_A = −L sin θ θ̇ = v_A, so θ̇ = −v_A/(L sin θ).', 'ẍ_A = 0 = −L cos θ θ̇² − L sin θ θ̈ → θ̈ = −θ̇² cot θ.', 'y_B = L sin θ: ÿ_B = −L sin θ θ̇² + L cos θ θ̈.'],
            steps: [`ω = |θ̇| = <b>${s3(Math.abs(thd))} rad/s</b>`, `α = |θ̈| = <b>${s3(Math.abs(thdd))} rad/s²</b>`, `ÿ_B = ${s3(ydd)} m/s² → |a_B| = <b>${s3(Math.abs(ydd))} m/s²</b> (downward)`],
            draw: () => { const O = [180, 320], k = 220 / L_, A = [O[0] + L_ * k * cos(th * D), O[1]], B = [O[0], O[1] - L_ * k * sin(th * D)]; return ground(140, 660, 320) + wall(180, 40, 320, true) + ln(A[0], A[1], B[0], B[1], CL.mute, 7) + dot(A[0], A[1], 6, CL.sky) + dot(B[0], B[1], 6, CL.sky) + ar(A[0], A[1] - 12, A[0] + 80, A[1] - 12, CL.sky) + tx(A[0] + 88, A[1] - 8, `${vA} m/s (constant)`, CL.sky, 12, 'start') + tx(A[0], A[1] + 24, 'A', CL.ink, 13) + tx(B[0] + 14, B[1], 'B', CL.ink, 13, 'start'); } };
    });

    // ================= Ch 5 · Rotating axes =================
    P(['dyrotax'], '2D', 'Pin in a radial slot of a rotating disk', () => {
        const r = pr([0.15, 0.2, 0.25]), vr = pr([0.3, 0.4, 0.6]), ar_ = pr([0, 1, -1]), w = pr([3, 4, 5, 6]), al = pr([0, 2, -3]);
        const aRad = ar_ - r * w * w, aTr = r * al + 2 * w * vr, a = sq(aRad * aRad + aTr * aTr), aCor = 2 * w * vr;
        return { tag: 'Coriolis', statement: `A pin moves outward along a radial slot in a disk. At the instant shown the pin is ${sp('sky', r + ' m')} from the center, moving at ${sp('sky', vr + ' m/s')} relative to the slot and accelerating at ${sp('sky', ar_ + ' m/s²')} along it. The disk turns at ${sp('amb', w + ' rad/s')} with ${sp('amb', `α = ${al} rad/s²`)}, both counterclockwise. Find the Coriolis acceleration and the radial, transverse and total acceleration of the pin.`,
            givens: [`r = ${r} m`, `v_rel = ${vr} m/s, a_rel = ${ar_} m/s²`, `ω = ${w} rad/s, α = ${al} rad/s²`], required: ['a_Cor', 'a_radial', 'a_transverse', 'a'], eqs: ['a = ω̇ × r + ω × (ω × r) + 2ω × v_rel + a_rel', '|2ω × v_rel| = 2ωv_rel'],
            inputs: [inp('c', 'a_Cor', 'm/s²', aCor, '2ωv_rel'), inp('r', 'a_radial', 'm/s²', aRad, 'a_rel − rω²'), inp('t', 'a_transverse', 'm/s²', aTr, 'rα + 2ωv_rel'), inp('a', 'a', 'm/s²', a, 'magnitude')],
            setup: ['Rotating axes on the disk with origin at the fixed center (a_B = 0).', 'Along the slot: a_rel − rω². Across it: rα + 2ωv_rel (Coriolis turns v_rel 90° in the sense of ω).'],
            steps: [`a_Cor = 2(${w})(${vr}) = <b>${s3(aCor)} m/s²</b>`, `radial: ${ar_} − ${r}(${w})² = <b>${s3(aRad)} m/s²</b>`, `transverse: ${r}(${al}) + ${s3(aCor)} = <b>${s3(aTr)} m/s²</b>`, `a = <b>${s3(a)} m/s²</b>`],
            draw: () => { const c = [300, 190], R = 150, ang = 30; return ci(c[0], c[1], R, '#0f2236', CL.sky, 2.5) + `<g transform="rotate(${-ang} ${c[0]} ${c[1]})">${rc(c[0], c[1] - 8, R - 10, 16, '#0b1220', CL.mute, 3)}</g>` + dot(c[0], c[1], 5, CL.mute) + dot(c[0] + 90 * cos(ang * D), c[1] - 90 * sin(ang * D), 7, CL.amb) + ar(c[0] + 90 * cos(ang * D), c[1] - 90 * sin(ang * D), c[0] + 150 * cos(ang * D), c[1] - 150 * sin(ang * D), CL.teal) + tx(c[0] + 160 * cos(ang * D), c[1] - 160 * sin(ang * D), 'v_rel', CL.teal, 12, 'start') + ar(c[0] + 90 * cos(ang * D), c[1] - 90 * sin(ang * D), c[0] + 90 * cos(ang * D) - 60 * sin(ang * D), c[1] - 90 * sin(ang * D) - 60 * cos(ang * D), CL.rose) + tx(c[0] + 90 * cos(ang * D) - 70 * sin(ang * D) - 4, c[1] - 90 * sin(ang * D) - 66 * cos(ang * D), 'Coriolis', CL.rose, 12, 'end') + rotArrow(c[0], c[1], 40, true, CL.vio, 'ω'); } };
    });
    P(['dyrotax'], '2D', 'Walking on a rotating platform', () => {
        const w = pr([0.5, 0.8, 1.0, 1.2]), r = pr([2, 3, 4]), vr = pr([1, 1.2, 1.5]), m = pr([60, 70, 80]);
        const aCor = 2 * w * vr, aN = r * w * w, a = sq(aCor * aCor + aN * aN), F = m * a;
        return { tag: 'Coriolis', statement: `A ${sp('sky', m + ' kg')} person walks straight outward along a radius of a merry-go-round turning at a constant ${sp('amb', w + ' rad/s')}, at ${sp('sky', vr + ' m/s')} relative to the platform. When ${sp('amb', r + ' m')} from the center, find the Coriolis acceleration, the total acceleration and the horizontal friction force the platform must supply.`,
            givens: [`ω = ${w} rad/s constant`, `v_rel = ${vr} m/s outward, constant`, `r = ${r} m`, `m = ${m} kg`], required: ['a_Cor', 'a', 'F'], eqs: ['a = ω × (ω × r) + 2ω × v_rel', 'ΣF = ma'],
            inputs: [inp('c', 'a_Cor', 'm/s²', aCor, '2ωv_rel'), inp('a', 'a', 'm/s²', a, '√((rω²)² + (2ωv)²)'), inp('F', 'F', 'N', F, 'ma')],
            setup: ['Toward the center: rω². Sideways (in the direction of rotation): 2ωv_rel.', 'Friction from the platform is the only horizontal force.'],
            steps: [`a_Cor = 2(${w})(${vr}) = <b>${s3(aCor)} m/s²</b>`, `rω² = ${s3(aN)} m/s² → a = <b>${s3(a)} m/s²</b>`, `F = ${m}(${s3(a)}) = <b>${s3(F)} N</b>`],
            draw: () => ci(320, 190, 150, '#0f2236', CL.sky, 2.5) + dot(320, 190, 5, CL.mute) + ln(320, 190, 470, 190, CL.dim, 1.5, '5,4') + ci(410, 190, 12, '#1e293b', CL.amb) + ar(425, 190, 480, 190, CL.teal) + tx(488, 194, 'v_rel', CL.teal, 12, 'start') + ar(410, 178, 410, 120, CL.rose) + tx(418, 130, '2ωv_rel', CL.rose, 12, 'start') + ar(398, 196, 350, 196, CL.amb) + tx(360, 216, 'rω²', CL.amb, 12) + rotArrow(320, 190, 40, true, CL.vio, 'ω') };
    });

    // ================= App. B · Mass moments of inertia =================
    P(['dymoi'], 'both', 'Pendulum of a rod and a disk', () => {
        const mr = pr([2, 3, 4, 5]), L_ = pr([0.6, 0.8, 1.0]), md = pr([1, 2, 3, 4]), R = pr([0.08, 0.1, 0.15]);
        const Irod = mr * L_ * L_ / 3, Idisk = 0.5 * md * R * R + md * (L_ + R) ** 2, I = Irod + Idisk, k = sq(I / (mr + md));
        return { tag: 'Composite', statement: `A pendulum is a ${sp('sky', mr + ' kg')} slender rod ${sp('amb', L_ + ' m')} long, pinned at its top end O, with a ${sp('sky', md + ' kg')} disk of radius ${sp('amb', R + ' m')} welded to its lower end so the disk’s center is ${L_ + R} m below O. Find I_O and the radius of gyration about O.`,
            givens: [`rod: ${mr} kg, ${L_} m`, `disk: ${md} kg, r = ${R} m, center ${L_ + R} m from O`], required: ['I_O', 'k_O'], eqs: ['rod about end: ml²/3', 'disk: ½mr² + md²', 'k = √(I/m)'],
            inputs: [inp('I', 'I_O', 'kg·m²', I, 'Σ(Ī + md²)'), inp('k', 'k_O', 'm', k, '√(I_O/m)')],
            setup: ['Add the parts, each moved to O with the parallel-axis theorem (the disk’s plane is the swing plane).'],
            steps: [`rod: ${mr}(${L_})²/3 = ${s3(Irod)} kg·m²`, `disk: ½(${md})(${R})² + ${md}(${L_ + R})² = ${s3(Idisk)} kg·m²`, `I_O = <b>${s3(I)} kg·m²</b>, k_O = √(${s3(I)}/${mr + md}) = <b>${s3(k)} m</b>`],
            draw: () => { const O = [370, 50], k_ = 200 / (L_ + 2 * R); return ceil(320, 420, 50) + ci(O[0], O[1], 7, '#0b1220', CL.mute) + ln(O[0], O[1], O[0], O[1] + L_ * k_, CL.mute, 7) + ci(O[0], O[1] + (L_ + R) * k_, R * k_, '#0f2236', CL.sky, 2.5) + tx(O[0] + 14, O[1] + 4, 'O', CL.mute, 13, 'start') + tx(O[0] + 16, O[1] + L_ * k_ / 2, `rod ${mr} kg`, CL.mute, 12, 'start') + tx(O[0] + R * k_ + 10, O[1] + (L_ + R) * k_ + 4, `disk ${md} kg`, CL.sky, 12, 'start'); } };
    });
    P(['dymoi'], 'both', 'Flywheel with a hole: I and k', () => {
        const R = pr([0.2, 0.25, 0.3]), rh = pr([0.05, 0.06, 0.08]), m = pr([20, 30, 40]);
        const frac = 1 - (rh / R) ** 2, Mf = m / frac, mh = Mf - m, I = 0.5 * Mf * R * R - 0.5 * mh * rh * rh, k = sq(I / m);
        return { tag: 'Composite', statement: `A uniform steel disk of radius ${sp('amb', R + ' m')} has a concentric hole of radius ${sp('amb', rh + ' m')}; the finished part has mass ${sp('sky', m + ' kg')}. Find its moment of inertia about its axis and its radius of gyration.`,
            givens: [`R = ${R} m`, `r_hole = ${rh} m`, `m = ${m} kg (with the hole)`], required: ['I', 'k'], eqs: ['disk: ½mr²', 'hole = negative disk', 'mass ∝ area'],
            inputs: [inp('I', 'I', 'kg·m²', I, '½M R² − ½m_h r_h²'), inp('k', 'k', 'm', k, '√(I/m)')],
            setup: ['Treat the part as a full disk minus the hole. Masses are in proportion to areas.'],
            steps: [`full disk mass M = ${m}/(1 − (${rh}/${R})²) = ${s3(Mf)} kg; hole m_h = ${s3(mh)} kg`, `I = ½(${s3(Mf)})(${R})² − ½(${s3(mh)})(${rh})² = <b>${s3(I)} kg·m²</b>`, `k = √(${s3(I)}/${m}) = <b>${s3(k)} m</b>`],
            draw: () => ci(330, 190, 140, '#0f2236', CL.sky, 2.5) + ci(330, 190, 140 * rh / R, '#020617', CL.mute, 2) + ln(330, 190, 330 + 140 * cos(-30 * D), 190 - 140 * sin(-30 * D), CL.amb, 1.5) + tx(400, 240, `R = ${R} m`, CL.amb, 12, 'start') + tx(330, 195 - 140 * rh / R - 8, `hole ${rh} m`, CL.mute, 11) };
    });
    P(['dymoi'], 'both', 'Parallel-axis theorem for a bar', () => {
        const m = pr([2, 4, 6, 8]), l = pr([0.8, 1, 1.2, 1.5]), d = pr([0.1, 0.2, 0.3]);
        const Ig = m * l * l / 12, I = Ig + m * d * d, k = sq(I / m);
        return { tag: 'Parallel axis', statement: `A ${sp('sky', m + ' kg')} slender bar ${sp('amb', l + ' m')} long turns about an axis perpendicular to it through a point ${sp('amb', d + ' m')} from its center. Find the moment of inertia about that axis and the radius of gyration.`,
            givens: [`m = ${m} kg`, `l = ${l} m`, `d = ${d} m`], required: ['I', 'k'], eqs: ['Ī = ml²/12', 'I = Ī + md²'],
            inputs: [inp('I', 'I', 'kg·m²', I, 'ml²/12 + md²'), inp('k', 'k', 'm', k, '√(I/m)')],
            setup: ['Start from the axis through G, then transfer by d.'],
            steps: [`Ī = ${m}(${l})²/12 = ${s3(Ig)} kg·m²`, `I = ${s3(Ig)} + ${m}(${d})² = <b>${s3(I)} kg·m²</b>`, `k = <b>${s3(k)} m</b>`],
            draw: () => { const c = 370, w_ = 400; return rc(c - w_ / 2, 180, w_, 22, '#0f2236', CL.sky, 4) + dot(c, 191, 5, CL.amb) + tx(c, 225, 'G', CL.amb, 12) + ci(c + d / l * w_, 191, 7, '#0b1220', CL.rose) + tx(c + d / l * w_, 165, 'axis', CL.rose, 12) + ln(c, 245, c + d / l * w_, 245, CL.mute, 1.5) + tx(c + d / l * w_ / 2, 262, `d = ${d} m`, CL.mute, 12); } };
    });

    // ================= Ch 6A · Translation =================
    P(['dyrb'], '2D', 'Braking car: wheel reactions', () => {
        const m = pr([1200, 1400, 1600]), h = pr([0.5, 0.55, 0.6]), b1 = pr([1.1, 1.2, 1.3]), b2 = pr([1.3, 1.4, 1.5]), a = pr([3, 4, 5, 6]);
        const L_ = b1 + b2, Nf = m * (g * b2 + a * h) / L_, Nr = m * g - Nf;
        return { tag: 'Translation', statement: `A ${sp('sky', m + ' kg')} car has its mass center ${sp('amb', h + ' m')} above the road, ${sp('amb', b1 + ' m')} behind the front axle and ${sp('amb', b2 + ' m')} ahead of the rear axle. It brakes on all four wheels with a deceleration of ${sp('sky', a + ' m/s²')}. Find the total normal force on the front wheels and on the rear wheels.`,
            givens: [`m = ${m} kg`, `h = ${h} m`, `G: ${b1} m behind front, ${b2} m ahead of rear`, `a = ${a} m/s² (decelerating)`], required: ['N_front', 'N_rear'], eqs: ['translation: ΣM_G = 0', 'ΣF_y = 0', 'ΣM_rear contact = m ā h (kinetic moment)'],
            inputs: [inp('f', 'N_front', 'kN', Nf / 1000, 'm(g b₂ + a h)/L'), inp('r', 'N_rear', 'kN', Nr / 1000, 'mg − N_f')],
            setup: ['Take moments about the rear contact point, including the moment of m ā (acting at G, backward for braking ... the inertia effect tips the car forward).'],
            steps: [`N_f(${L_}) = ${m}(9.81)(${b2}) + ${m}(${a})(${h})`, `N_f = <b>${s3(Nf / 1000)} kN</b>`, `N_r = ${s3(m * g / 1000)} − ${s3(Nf / 1000)} = <b>${s3(Nr / 1000)} kN</b>`],
            draw: () => ground(60, 680, 300) + pg([[170, 250], [200, 190], [300, 160], [450, 160], [530, 200], [560, 250]], '#0f2236', CL.sky) + ci(220, 276, 24, '#0b1220', CL.mute) + ci(510, 276, 24, '#0b1220', CL.mute) + dot(380, 215, 6, CL.amb) + tx(388, 210, 'G', CL.amb, 12, 'start') + ar(510, 300, 510, 250, CL.vio, 2.5) + tx(520, 330, 'N_f', CL.vio, 12, 'start') + ar(220, 300, 220, 250, CL.vio, 2.5) + tx(230, 330, 'N_r', CL.vio, 12, 'start') + ar(380, 215, 380, 290, CL.rose, 2.5) + tx(392, 285, 'mg', CL.rose, 12, 'start') + arD(330, 140, 430, 140, CL.mute) + tx(380, 130, 'motion', CL.mute, 11) };
    });
    P(['dyrb'], '2D', 'Crate on an accelerating truck: slide or tip', () => {
        const b = pr([0.6, 0.8, 1.0]), h = pr([1.2, 1.6, 2.0]), mu = pr([0.3, 0.4, 0.5, 0.6]);
        const aS = mu * g, aT = g * b / h, amax = Math.min(aS, aT);
        return { tag: 'Translation', statement: `A uniform crate ${sp('amb', b + ' m')} wide and ${sp('amb', h + ' m')} tall stands on a truck bed with ${sp('sky', 'μₛ = ' + mu)}. Find the truck acceleration at which the crate would start to slide, the acceleration at which it would start to tip, and the largest acceleration the truck can have without either.`,
            givens: [`b = ${b} m, h = ${h} m (G at the center)`, `μₛ = ${mu}`], required: ['a_slide', 'a_tip', 'a_max'], eqs: ['slide: F = μₛN, F = ma', 'tip: N at the rear edge, ΣM_G = 0'],
            inputs: [inp('s', 'a_slide', 'm/s²', aS, 'μₛ g'), inp('t', 'a_tip', 'm/s²', aT, 'g b/h'), inp('m', 'a_max', 'm/s²', amax, 'smaller one')],
            setup: ['Sliding: friction reaches μₛmg.', 'Tipping: the normal force moves to the rear bottom edge; ΣM_G = 0 there: F(h/2) = N(b/2) → a = g b/h.'],
            steps: [`a_slide = ${mu}(9.81) = <b>${s3(aS)} m/s²</b>`, `a_tip = 9.81(${b})/${h} = <b>${s3(aT)} m/s²</b>`, `a_max = <b>${s3(amax)} m/s²</b> (${aS < aT ? 'slides first' : 'tips first'})`],
            draw: () => ground(80, 660, 300) + rc(150, 250, 420, 30, '#1e293b', CL.mute, 4) + block(300, 250 - h * 80, b * 80, h * 80, '') + dot(300 + b * 40, 250 - h * 40, 5, CL.amb) + ar(420, 230, 500, 230, CL.teal) + tx(510, 234, 'a', CL.teal, 13, 'start') + ln(300 + b * 80 + 10, 250, 300 + b * 80 + 10, 250 - h * 80, CL.dim, 1.2) + tx(310 + b * 80 + 8, 250 - h * 40, `${h} m`, CL.mute, 12, 'start') + tx(300 + b * 40, 270, `${b} m`, CL.mute, 12) };
    });

    // ================= Ch 6A · Fixed-axis rotation =================
    P(['dyfix'], '2D', 'Bar released from horizontal', () => {
        const m = pr([4, 6, 8, 10]), L_ = pr([1, 1.2, 1.5, 2]);
        const al = 3 * g / (2 * L_), at = al * L_ / 2, Oy = m * g - m * at;
        return { tag: 'Fixed axis', statement: `A ${sp('sky', m + ' kg')} uniform slender bar of length ${sp('amb', L_ + ' m')} is pinned at one end and released from rest in a horizontal position. Find its angular acceleration and the vertical pin reaction just after release.`,
            givens: [`m = ${m} kg`, `L = ${L_} m`, 'released from rest horizontal'], required: ['α', 'O_y'], eqs: ['ΣM_O = I_Oα', 'I_O = mL²/3', 'ΣF_y = m āₜ'],
            inputs: [inp('a', 'α', 'rad/s²', al, '3g/(2L)'), inp('O', 'O_y', 'N', Oy, 'mg − m(L/2)α')],
            setup: ['At release ω = 0, so āₙ = 0 and the horizontal pin reaction is zero.', 'Moments about O remove the pin force.'],
            steps: [`${m}(9.81)(${L_ / 2}) = (${m}(${L_})²/3)α → α = <b>${s3(al)} rad/s²</b>`, `āₜ = (${L_}/2)α = ${s3(at)} m/s²`, `O_y = ${m}(9.81 − ${s3(at)}) = <b>${s3(Oy)} N</b>`],
            draw: () => wall(160, 120, 240, true) + ci(170, 180, 8, '#0b1220', CL.mute) + rc(170, 172, 380, 16, '#0f2236', CL.sky, 3) + dot(360, 180, 5, CL.amb) + ar(360, 188, 360, 270, CL.rose) + tx(372, 260, 'mg', CL.rose, 12, 'start') + ar(170, 230, 170, 195, CL.vio, 2.5) + tx(180, 240, 'O_y', CL.vio, 12, 'start') + rotArrow(170, 180, 50, false, CL.teal, 'α') + tx(360, 160, `L = ${L_} m`, CL.mute, 12) };
    });
    P(['dyfix'], '2D', 'Hanging block on a pulley with mass', () => {
        const mp = pr([4, 6, 8, 10]), r = pr([0.1, 0.15, 0.2]), k = r * pr([0.6, 0.7, 0.8]), mb = pr([2, 3, 5]);
        const I = mp * k * k, a = mb * g / (mb + I / (r * r)), al = a / r, T = mb * (g - a);
        return { tag: 'Fixed axis', statement: `A cable wrapped around a ${sp('sky', mp + ' kg')} drum of radius ${sp('amb', r + ' m')} (radius of gyration ${sp('amb', s3(k) + ' m')}) carries a ${sp('sky', mb + ' kg')} block. The drum turns on a frictionless bearing. When released, find the block’s acceleration, the drum’s angular acceleration and the cable tension.`,
            givens: [`drum: m = ${mp} kg, r = ${r} m, k = ${s3(k)} m`, `block: ${mb} kg`], required: ['a', 'α', 'T'], eqs: ['drum: Tr = I_Oα', 'block: mg − T = ma', 'a = rα'],
            inputs: [inp('a', 'a', 'm/s²', a, 'mg/(m + I/r²)'), inp('al', 'α', 'rad/s²', al, 'a/r'), inp('T', 'T', 'N', T, 'm(g − a)')],
            setup: ['I_O = m_d k². Two bodies, one constraint a = rα.'],
            steps: [`I_O = ${mp}(${s3(k)})² = ${s3(I)} kg·m²`, `a = ${mb}(9.81)/(${mb} + ${s3(I)}/${r}²) = <b>${s3(a)} m/s²</b>`, `α = <b>${s3(al)} rad/s²</b>`, `T = ${mb}(9.81 − ${s3(a)}) = <b>${s3(T)} N</b>`],
            draw: () => ceil(300, 440, 50) + ln(370, 50, 370, 130, CL.mute, 4) + ci(370, 140, 70, '#0f2236', CL.sky, 2.5) + dot(370, 140, 5, CL.mute) + rope(440, 140, 440, 260) + block(410, 260, 60, 50, `${mb} kg`) + ar(490, 270, 490, 330, CL.teal) + tx(500, 315, 'a', CL.teal, 13, 'start') + rotArrow(370, 140, 30, false, CL.vio, 'α') };
    });
    P(['dyfix'], 'both', 'Flywheel braked to rest', () => {
        const m = pr([50, 80, 120]), k = pr([0.25, 0.3, 0.4]), n = pr([600, 900, 1200]), M = pr([10, 15, 20, 25]);
        const I = m * k * k, w = n * 2 * PI / 60, al = M / I, t = w / al, th = w * w / (2 * al), rev = th / (2 * PI);
        return { tag: 'Fixed axis', statement: `A ${sp('sky', m + ' kg')} flywheel with radius of gyration ${sp('amb', k + ' m')} spins at ${sp('sky', n + ' rev/min')}. A brake applies a constant friction moment of ${sp('amb', M + ' N·m')}. Find the time to stop and the number of revolutions it makes while stopping.`,
            givens: [`m = ${m} kg, k = ${k} m`, `n = ${n} rev/min`, `M = ${M} N·m`], required: ['t', 'revolutions'], eqs: ['ΣM = I α', 'ω = ω₀ − αt', 'ω₀² = 2αθ'],
            inputs: [inp('t', 't', 's', t, 'ω₀/α'), inp('n', 'revolutions', 'rev', rev, 'ω₀²/(2α)/2π')],
            setup: ['I = mk². Constant moment → constant deceleration.'],
            steps: [`I = ${m}(${k})² = ${s3(I)} kg·m², ω₀ = ${s3(w)} rad/s`, `α = ${M}/${s3(I)} = ${s3(al)} rad/s²`, `t = <b>${s3(t)} s</b>`, `θ = ${s3(th)} rad = <b>${s3(rev)} rev</b>`],
            draw: () => ci(330, 190, 120, '#0f2236', CL.sky, 3) + ci(330, 190, 25, '#1e293b', CL.mute) + rc(460, 150, 40, 80, '#3f1d1d', CL.rose, 4) + tx(510, 194, 'brake', CL.rose, 12, 'start') + rotArrow(330, 190, 150, true, CL.vio, 'ω') + tx(330, 340, `k = ${k} m`, CL.mute, 12) };
    });

    // ================= Ch 6A · General plane motion =================
    P(['dygpm'], '2D', 'Body rolling down an incline', () => {
        const shapes = [['solid cylinder', 0.5], ['hoop', 1], ['solid sphere', 0.4], ['thin spherical shell', 2 / 3]], sh = pr(shapes), th = pr([15, 20, 25, 30, 35]);
        const a = g * sin(th * D) / (1 + sh[1]), Fm = g * sin(th * D) - a, mu = Fm / (g * cos(th * D));
        return { tag: 'Rolling', statement: `A ${sp('amb', sh[0])} rolls without slipping down a ${sp('amb', th + '°')} incline. Find the acceleration of its center and the smallest coefficient of static friction that prevents slipping.`,
            givens: [`${sh[0]}: k² = ${s3(sh[1])}r²`, `θ = ${th}°`], required: ['ā', 'μₛ min'], eqs: ['ΣF = m ā', 'ΣM_G = Īα', 'ā = rα', 'ā = g sin θ/(1 + k²/r²)'],
            inputs: [inp('a', 'ā', 'm/s²', a, 'g sin θ/(1 + k²/r²)'), inp('m', 'μₛ min', '', mu, 'F/N')],
            setup: ['Friction F up the slope supplies the moment Fr = Īα; rolling gives ā = rα.', 'Eliminating F gives ā; then F = m(g sin θ − ā) and N = mg cos θ.'],
            steps: [`ā = 9.81 sin ${th}°/(1 + ${s3(sh[1])}) = <b>${s3(a)} m/s²</b>`, `F/m = ${s3(Fm)}, N/m = ${s3(g * cos(th * D))}`, `μₛ ≥ <b>${s3(mu)}</b>`],
            draw: () => { const x0 = 100, y0 = 320, L_ = 520, cx = x0 + 330 * cos(th * D) - 60 * sin(th * D), cy = y0 - 330 * sin(th * D) - 60 * cos(th * D); return pg([[x0, y0], [x0 + L_ * cos(th * D), y0], [x0 + L_ * cos(th * D), y0 - L_ * sin(th * D)]], '#111827', CL.mute) + wheel(cx, cy, 60) + ar(cx, cy, cx - 90 * cos(th * D), cy + 90 * sin(th * D), CL.teal) + tx(cx - 100 * cos(th * D), cy + 90 * sin(th * D) + 16, 'ā', CL.teal, 13) + angLab(x0, y0, 60, 0, th, th + '°'); } };
    });
    P(['dygpm'], '2D', 'Wheel pulled by a horizontal force: does it slip?', () => {
        const m = pr([20, 30, 40]), r = pr([0.3, 0.4, 0.5]), kr = pr([0.5, 0.7, 0.8]), P_ = pr([60, 100, 150, 250]), mus = pr([0.1, 0.15, 0.2, 0.3]), muk = 0;
        const I = m * (kr * r) ** 2, a = P_ / (m + I / (r * r)), F = P_ - m * a, Fmax = mus * m * g, slips = F > Fmax;
        return { tag: 'Rolling', statement: `A ${sp('sky', m + ' kg')} wheel of radius ${sp('amb', r + ' m')} and radius of gyration ${sp('amb', s3(kr * r) + ' m')} rests on level ground with ${sp('sky', 'μₛ = ' + mus)}. A horizontal force ${sp('amb', 'P = ' + P_ + ' N')} is applied at its center. Assuming it rolls without slipping, find ā and the friction force needed, and decide whether it actually rolls (enter 1 for rolls, 0 for slips).`,
            givens: [`m = ${m} kg, r = ${r} m, k = ${s3(kr * r)} m`, `P = ${P_} N at the center`, `μₛ = ${mus}`], required: ['ā (if rolling)', 'F needed', 'rolls?'], eqs: ['P − F = m ā', 'Fr = Īα', 'ā = rα', 'check F ≤ μₛN'],
            inputs: [inp('a', 'ā', 'm/s²', a, 'P/(m + I/r²)'), inp('F', 'F needed', 'N', F, 'P − m ā'), inp('ok', 'rolls? (1/0)', '', slips ? 0 : 1, 'compare with μₛmg')],
            setup: ['Assume rolling, solve, then check the friction needed against μₛN = μₛmg.'],
            steps: [`Ī = ${m}(${s3(kr * r)})² = ${s3(I)} kg·m²`, `ā = ${P_}/(${m} + ${s3(I)}/${r}²) = <b>${s3(a)} m/s²</b>`, `F = ${P_} − ${m}(${s3(a)}) = <b>${s3(F)} N</b>`, `μₛmg = ${s3(Fmax)} N → <b>${slips ? 'it slips (0)' : 'it rolls (1)'}</b>`],
            draw: () => ground(80, 660, 320) + wheel(340, 210, 110) + ar(340, 210, 460, 210, CL.amb) + tx(470, 214, `P = ${P_} N`, CL.amb, 12, 'start') + ar(340, 318, 280, 318, CL.vio, 2.5) + tx(270, 345, 'F', CL.vio, 13) + ar(340, 210, 340, 300, CL.rose, 2) + tx(350, 290, 'mg', CL.rose, 12, 'start') };
    });
    P(['dygpm'], '2D', 'Bowling ball: sliding to rolling', () => {
        const v0 = pr([6, 7, 8, 9]), mu = pr([0.08, 0.1, 0.12, 0.15]);
        const v = 5 * v0 / 7, t = 2 * v0 / (7 * mu * g), s = v0 * t - 0.5 * mu * g * t * t;
        return { tag: 'Slipping', statement: `A bowling ball (solid sphere) is released at ${sp('sky', v0 + ' m/s')} with no spin onto a lane with ${sp('amb', 'μₖ = ' + mu)}. Find its speed when it starts rolling without slipping, the time that takes and the distance it slides.`,
            givens: [`v₀ = ${v0} m/s, ω₀ = 0`, `μₖ = ${mu}`, 'Ī = ⅖mr²'], required: ['v', 't', 's'], eqs: ['−μₖmg = m ā', 'μₖmg r = Īα', 'rolling starts when v = rω'],
            inputs: [inp('v', 'v', 'm/s', v, '5v₀/7'), inp('t', 't', 's', t, '2v₀/(7μg)'), inp('s', 's', 'm', s, 'v₀t − ½μgt²')],
            setup: ['While slipping, kinetic friction slows the center and spins the ball up.', 'v = v₀ − μgt, rω = (5/2)μgt; set them equal.'],
            steps: [`v₀ − μgt = (5/2)μgt → t = 2v₀/(7μg) = <b>${s3(t)} s</b>`, `v = 5v₀/7 = <b>${s3(v)} m/s</b>`, `s = ${v0}(${s3(t)}) − ½(${mu})(9.81)(${s3(t)})² = <b>${s3(s)} m</b>`],
            draw: () => ground(60, 680, 300) + ci(200, 250, 50, '#0f2236', CL.sky, 2.5) + ar(200, 250, 290, 250, CL.sky) + tx(300, 254, `${v0} m/s`, CL.sky, 12, 'start') + ar(200, 298, 140, 298, CL.vio, 2.5) + tx(150, 320, 'μₖN', CL.vio, 12) + ci(560, 250, 50, '#0f2236', CL.teal, 2.5) + rotArrow(560, 250, 30, false, CL.vio, '') + tx(560, 330, 'rolls: v = rω', CL.teal, 12) + arD(260, 200, 500, 200, CL.mute) + tx(380, 190, 'slides, then rolls', CL.mute, 11) };
    });

    // ================= Ch 6B · Work-energy (rigid) =================
    P(['dyrbw'], '2D', 'Bar swinging down from horizontal', () => {
        const m = pr([3, 5, 8]), L_ = pr([1, 1.2, 1.5, 2]), th = pr([30, 45, 60, 90]);
        const I = m * L_ * L_ / 3, w = sq(2 * m * g * (L_ / 2) * sin(th * D) / I), vt = w * L_;
        return { tag: 'Energy', statement: `A ${sp('sky', m + ' kg')} slender bar ${sp('amb', L_ + ' m')} long, pinned at one end, is released from rest horizontally. Find its angular velocity and the speed of its free end after it has swung down ${sp('amb', th + '°')}.`,
            givens: [`m = ${m} kg, L = ${L_} m`, `released horizontal, swings ${th}°`], required: ['ω', 'v_tip'], eqs: ['T₁ + V₁ = T₂ + V₂', 'T = ½I_Oω²', 'G drops (L/2) sin θ'],
            inputs: [inp('w', 'ω', 'rad/s', w, 'energy'), inp('v', 'v_tip', 'm/s', vt, 'ωL')],
            setup: ['The pin does no work: energy is conserved.', 'I_O = mL²/3.'],
            steps: [`drop of G = ${L_ / 2} sin ${th}° = ${s3(L_ / 2 * sin(th * D))} m`, `½(${s3(I)})ω² = ${m}(9.81)(${s3(L_ / 2 * sin(th * D))}) → ω = <b>${s3(w)} rad/s</b>`, `v_tip = <b>${s3(vt)} m/s</b>`],
            draw: () => { const O = [180, 110], Lp = 300; return wall(170, 60, 160, true) + ci(O[0], O[1], 7, '#0b1220', CL.mute) + rc(O[0], O[1] - 7, Lp, 14, 'none', CL.dim, 3) + `<g transform="rotate(${th} ${O[0]} ${O[1]})">${rc(O[0], O[1] - 8, Lp, 16, '#0f2236', CL.sky, 3)}</g>` + angLab(O[0], O[1], 80, -th, 0, th + '°') + tx(O[0] + Lp + 10, O[1] + 4, 'start', CL.mute, 11, 'start'); } };
    });
    P(['dyrbw'], '2D', 'Rolling down a ramp: speed by energy', () => {
        const shapes = [['solid cylinder', 0.5], ['hoop', 1], ['solid sphere', 0.4]], sh = pr(shapes), d = pr([2, 3, 4, 5]), th = pr([10, 15, 20, 30]);
        const h = d * sin(th * D), v = sq(2 * g * h / (1 + sh[1]));
        return { tag: 'Energy', statement: `A ${sp('amb', sh[0])} starts from rest and rolls without slipping ${sp('amb', d + ' m')} down a ${sp('amb', th + '°')} ramp. Find the speed of its center at the bottom.`,
            givens: [`${sh[0]}: Ī = ${s3(sh[1])}mr²`, `d = ${d} m, θ = ${th}°`], required: ['v'], eqs: ['mgh = ½mv² + ½Īω²', 'v = rω'],
            inputs: [inp('v', 'v', 'm/s', v, '√(2gh/(1 + k²/r²))')],
            setup: ['Static friction at a rolling contact does no work.', 'T includes rotation: ½mv²(1 + k²/r²).'],
            steps: [`h = ${d} sin ${th}° = ${s3(h)} m`, `v = √(2(9.81)(${s3(h)})/(1 + ${s3(sh[1])})) = <b>${s3(v)} m/s</b>`],
            draw: () => { const x0 = 100, y0 = 320, L_ = 520; return pg([[x0, y0], [x0 + L_ * cos(th * D), y0], [x0 + L_ * cos(th * D), y0 - L_ * sin(th * D)]], '#111827', CL.mute) + wheel(x0 + 460 * cos(th * D) - 45 * sin(th * D), y0 - 460 * sin(th * D) - 45 * cos(th * D), 45) + angLab(x0, y0, 60, 0, th, th + '°') + tx(x0 + 330, y0 - 40 - 230 * sin(th * D), `${d} m`, CL.mute, 12); } };
    });
    P(['dyrbw'], '2D', 'Falling block turns a drum: energy', () => {
        const mp = pr([5, 8, 10]), r = pr([0.15, 0.2, 0.25]), k = r * pr([0.7, 0.8]), mb = pr([2, 4, 6]), h = pr([1, 1.5, 2]);
        const I = mp * k * k, v = sq(2 * mb * g * h / (mb + I / (r * r))), w = v / r;
        return { tag: 'Energy', statement: `A ${sp('sky', mb + ' kg')} block hangs from a cable wrapped on a ${sp('sky', mp + ' kg')} drum (radius ${sp('amb', r + ' m')}, radius of gyration ${sp('amb', s3(k) + ' m')}). The system is released from rest. Find the block’s speed and the drum’s angular velocity after the block falls ${sp('amb', h + ' m')}.`,
            givens: [`drum: ${mp} kg, r = ${r} m, k = ${s3(k)} m`, `block: ${mb} kg`, `drop h = ${h} m`], required: ['v', 'ω'], eqs: ['m_b g h = ½m_b v² + ½I_Oω²', 'v = rω'],
            inputs: [inp('v', 'v', 'm/s', v, '√(2mgh/(m + I/r²))'), inp('w', 'ω', 'rad/s', w, 'v/r')],
            setup: ['Bearing and cable do no net work: the block’s lost potential energy becomes kinetic energy of both bodies.'],
            steps: [`I_O = ${mp}(${s3(k)})² = ${s3(I)} kg·m²`, `v = √(2(${mb})(9.81)(${h})/(${mb} + ${s3(I)}/${r}²)) = <b>${s3(v)} m/s</b>`, `ω = <b>${s3(w)} rad/s</b>`],
            draw: () => ceil(300, 440, 50) + ln(370, 50, 370, 130, CL.mute, 4) + ci(370, 140, 70, '#0f2236', CL.sky, 2.5) + dot(370, 140, 5, CL.mute) + rope(440, 140, 440, 240) + block(410, 240, 60, 50, `${mb} kg`) + arD(500, 240, 500, 320, CL.mute) + tx(510, 285, `h = ${h} m`, CL.mute, 12, 'start') };
    });

    // ================= Ch 6C · Impulse-momentum (rigid) =================
    P(['dyrbi'], '2D', 'Bullet strikes a hanging bar', () => {
        const m = pr([0.01, 0.02, 0.03]), v = pr([300, 400, 500]), M = pr([3, 4, 5]), L_ = pr([1, 1.2, 1.5]), d = L_ * pr([0.75, 1]);
        const I = M * L_ * L_ / 3 + m * d * d, w = m * v * d / I, T1 = 0.5 * m * v * v, T2 = 0.5 * I * w * w;
        return { tag: 'Angular momentum', statement: `A ${sp('sky', m * 1000 + ' g')} bullet moving horizontally at ${sp('sky', v + ' m/s')} embeds itself in a ${sp('sky', M + ' kg')} slender bar of length ${sp('amb', L_ + ' m')} hanging from a pin at its top, at a point ${sp('amb', s3(d) + ' m')} below the pin. Find the bar’s angular velocity just after impact and the fraction of the kinetic energy lost.`,
            givens: [`bullet: ${m} kg, ${v} m/s`, `bar: ${M} kg, ${L_} m, pinned at top`, `impact ${s3(d)} m below the pin`], required: ['ω', 'fraction lost'], eqs: ['H_O conserved: m v d = I_O ω', 'I_O = ML²/3 + m d²'],
            inputs: [inp('w', 'ω', 'rad/s', w, 'mvd/I_O'), inp('f', 'fraction lost', '', 1 - T2 / T1, '1 − T₂/T₁')],
            setup: ['The pin exerts an impulsive force, so linear momentum is NOT conserved; angular momentum about the pin is.'],
            steps: [`I_O = ${M}(${L_})²/3 + ${m}(${s3(d)})² = ${s3(I)} kg·m²`, `ω = ${m}(${v})(${s3(d)})/${s3(I)} = <b>${s3(w)} rad/s</b>`, `T₁ = ${s3(T1)} J, T₂ = ${s3(T2)} J → lost <b>${s3(1 - T2 / T1)}</b>`],
            draw: () => { const O = [370, 50], k = 260 / L_; return ceil(320, 420, 50) + ci(O[0], O[1], 7, '#0b1220', CL.mute) + rc(O[0] - 8, O[1], 16, L_ * k, '#0f2236', CL.sky, 3) + ar(160, O[1] + d * k, 330, O[1] + d * k, CL.amb) + ci(150, O[1] + d * k, 5, CL.amb, CL.amb) + tx(240, O[1] + d * k - 12, `${v} m/s`, CL.amb, 12) + ln(O[0] + 30, O[1], O[0] + 30, O[1] + d * k, CL.dim, 1.2) + tx(O[0] + 38, O[1] + d * k / 2, `${s3(d)} m`, CL.mute, 12, 'start'); } };
    });
    P(['dyrbi'], 'both', 'Two disks engaged by a clutch', () => {
        const I1 = pr([0.4, 0.6, 0.8]), I2 = pr([0.2, 0.3, 0.5]), n1 = pr([600, 900, 1200]), n2 = pr([0, 200, -300]);
        const w1 = n1 * 2 * PI / 60, w2 = n2 * 2 * PI / 60, w = (I1 * w1 + I2 * w2) / (I1 + I2), nf = w * 60 / (2 * PI), dT = 0.5 * I1 * w1 * w1 + 0.5 * I2 * w2 * w2 - 0.5 * (I1 + I2) * w * w;
        return { tag: 'Conservation', statement: `Disk A (${sp('sky', 'I = ' + I1 + ' kg·m²')}) spins at ${sp('amb', n1 + ' rev/min')} and disk B (${sp('sky', 'I = ' + I2 + ' kg·m²')}) on the same axis spins at ${sp('amb', n2 + ' rev/min')} (same sign = same sense). A clutch locks them together. Find the common speed in rev/min and the kinetic energy lost.`,
            givens: [`I_A = ${I1} kg·m², n_A = ${n1} rev/min`, `I_B = ${I2} kg·m², n_B = ${n2} rev/min`], required: ['n', 'ΔT'], eqs: ['I_Aω_A + I_Bω_B = (I_A + I_B)ω', 'ΔT = T₁ − T₂'],
            inputs: [inp('n', 'n', 'rev/min', nf, 'ΣIω/ΣI'), inp('dT', 'ΔT lost', 'J', dT, 'T₁ − T₂')],
            setup: ['The clutch torques are internal; with frictionless bearings there is no external moment about the axis.'],
            steps: [`ω_A = ${s3(w1)}, ω_B = ${s3(w2)} rad/s`, `ω = (${I1}(${s3(w1)}) + ${I2}(${s3(w2)}))/${s3(I1 + I2)} = ${s3(w)} rad/s = <b>${s3(nf)} rev/min</b>`, `ΔT = <b>${s3(dT)} J</b>`],
            draw: () => rc(150, 110, 40, 160, '#0f2236', CL.sky, 6) + rc(200, 175, 300, 30, '#1e293b', CL.mute, 3) + rc(330, 130, 30, 120, '#0f2236', CL.amb, 6) + rc(360, 130, 30, 120, '#0f2236', CL.amb, 6) + rc(520, 90, 40, 200, '#0f2236', CL.teal, 6) + tx(170, 300, 'A', CL.ink, 13) + tx(540, 310, 'B', CL.ink, 13) + tx(360, 280, 'clutch', CL.amb, 12) };
    });
    P(['dyrbi'], 'both', 'Spin-up of a wheel by a constant torque', () => {
        const m = pr([10, 20, 30]), k = pr([0.2, 0.3, 0.4]), M = pr([5, 8, 12]), t = pr([3, 4, 5, 6]), n0 = pr([0, 100, 300]);
        const I = m * k * k, w0 = n0 * 2 * PI / 60, w = w0 + M * t / I, n = w * 60 / (2 * PI);
        return { tag: 'Angular impulse', statement: `A ${sp('sky', m + ' kg')} rotor (radius of gyration ${sp('amb', k + ' m')}) turning at ${sp('sky', n0 + ' rev/min')} on frictionless bearings is driven by a constant ${sp('amb', M + ' N·m')} torque for ${sp('amb', t + ' s')}. Use angular impulse and momentum to find its final angular velocity.`,
            givens: [`m = ${m} kg, k = ${k} m`, `n₀ = ${n0} rev/min`, `M = ${M} N·m for t = ${t} s`], required: ['ω₂', 'n₂'], eqs: ['I_Oω₁ + ∫M dt = I_Oω₂', 'I = mk²'],
            inputs: [inp('w', 'ω₂', 'rad/s', w, 'ω₁ + Mt/I'), inp('n', 'n₂', 'rev/min', n, 'ω × 60/2π')],
            setup: ['A constant moment’s angular impulse is M t.'],
            steps: [`I = ${m}(${k})² = ${s3(I)} kg·m², ω₁ = ${s3(w0)} rad/s`, `ω₂ = ${s3(w0)} + ${M}(${t})/${s3(I)} = <b>${s3(w)} rad/s</b> = <b>${s3(n)} rev/min</b>`],
            draw: () => ci(330, 190, 110, '#0f2236', CL.sky, 3) + dot(330, 190, 5, CL.mute) + rotArrow(330, 190, 140, true, CL.amb, `M = ${M} N·m`) + card([`for ${t} s`, 'frictionless bearings'], 480, 260) };
    });

    // ================= Ch 8 · Vibration =================
    P(['dyvib'], 'both', 'Natural frequency of a spring-mass system', () => {
        const m = pr([2, 5, 10, 20]), k = pr([500, 800, 2000, 5000]);
        const wn = sq(k / m), f = wn / (2 * PI), tau = 1 / f, dst = m * g / k;
        return { tag: 'Free vibration', statement: `A ${sp('sky', m + ' kg')} mass hangs from a spring of stiffness ${sp('amb', k + ' N/m')}. Find the natural circular frequency, the natural frequency in hertz, the period and the static deflection.`,
            givens: [`m = ${m} kg`, `k = ${k} N/m`], required: ['ωₙ', 'fₙ', 'τ', 'δ_st'], eqs: ['ωₙ = √(k/m)', 'fₙ = ωₙ/2π', 'τ = 1/fₙ', 'δ_st = mg/k'],
            inputs: [inp('w', 'ωₙ', 'rad/s', wn, '√(k/m)'), inp('f', 'fₙ', 'Hz', f, 'ωₙ/2π'), inp('t', 'τ', 's', tau, '1/fₙ'), inp('d', 'δ_st', 'mm', dst * 1000, 'mg/k')],
            setup: ['Measured from static equilibrium, gravity drops out: mẍ + kx = 0.'],
            steps: [`ωₙ = √(${k}/${m}) = <b>${s3(wn)} rad/s</b>`, `fₙ = <b>${s3(f)} Hz</b>, τ = <b>${s3(tau)} s</b>`, `δ_st = ${m}(9.81)/${k} = <b>${s3(dst * 1000)} mm</b>`],
            draw: () => ceil(300, 440, 50) + spring(370, 50, 370, 200, 10, 12) + block(330, 200, 80, 60, `${m} kg`) + tx(395, 130, `k = ${k} N/m`, CL.vio, 12, 'start') + arD(440, 210, 440, 250, CL.mute) + arD(440, 250, 440, 210, CL.mute) + tx(450, 234, 'x', CL.mute, 12, 'start') + plot([{ pts: fpts(q => cos(q), 0, 4 * PI, 120), col: CL.teal }], { x0: 0, x1: 4 * PI, y0: -1.3, y1: 1.3, xl: 't', yl: 'x', X0: 500, Y0: 120, W: 190, H: 140 }) };
    });
    P(['dyvib'], 'both', 'Viscous damping: ratio, damped frequency, decrement', () => {
        const m = pr([2, 4, 5, 10]), k = pr([800, 1000, 2000]), c = pr([10, 20, 40, 60]);
        const wn = sq(k / m), z = c / (2 * m * wn), wd = wn * sq(1 - z * z), dl = 2 * PI * z / sq(1 - z * z);
        return { tag: 'Damping', statement: `A ${sp('sky', m + ' kg')} mass on a spring (${sp('amb', 'k = ' + k + ' N/m')}) has a viscous damper with ${sp('amb', 'c = ' + c + ' N·s/m')}. Find the damping ratio, the damped natural frequency and the logarithmic decrement (the ln of the ratio of successive peaks).`,
            givens: [`m = ${m} kg`, `k = ${k} N/m`, `c = ${c} N·s/m`], required: ['ζ', 'ω_d', 'δ'], eqs: ['ωₙ = √(k/m)', 'ζ = c/(2mωₙ)', 'ω_d = ωₙ√(1 − ζ²)', 'δ = 2πζ/√(1 − ζ²)'],
            inputs: [inp('z', 'ζ', '', z, 'c/(2mωₙ)'), inp('w', 'ω_d', 'rad/s', wd, 'ωₙ√(1 − ζ²)'), inp('d', 'δ', '', dl, '2πζ/√(1 − ζ²)')],
            setup: ['ζ < 1: the motion oscillates with a shrinking amplitude.'],
            steps: [`ωₙ = ${s3(wn)} rad/s`, `ζ = ${c}/(2·${m}·${s3(wn)}) = <b>${s3(z)}</b>`, `ω_d = <b>${s3(wd)} rad/s</b>`, `δ = <b>${s3(dl)}</b> (each peak is ${s3(Math.exp(-dl))} of the one before)`],
            draw: () => plot([{ pts: fpts(q => Math.exp(-z * wn * q) * cos(wd * q), 0, 8 * PI / wd, 200), col: CL.teal }, { pts: fpts(q => Math.exp(-z * wn * q), 0, 8 * PI / wd, 60), col: CL.dim, w: 1.5 }, { pts: fpts(q => -Math.exp(-z * wn * q), 0, 8 * PI / wd, 60), col: CL.dim, w: 1.5 }], { x0: 0, x1: 8 * PI / wd, y0: -1.2, y1: 1.2, xl: 't (s)', yl: 'x / x₀' }) };
    });
    P(['dyvib'], 'both', 'Forced vibration: steady-state amplitude', () => {
        const m = pr([10, 20, 40]), k = pr([4000, 8000, 16000]), F0 = pr([20, 50, 100]), f = pr([1.5, 2, 2.5, 3, 4, 5]);
        const wn = sq(k / m), w = 2 * PI * f, r = w / wn, M = 1 / Math.abs(1 - r * r), X = F0 / k * M;
        return { tag: 'Forced', statement: `A ${sp('sky', m + ' kg')} machine on springs of total stiffness ${sp('amb', k + ' N/m')} is driven by a force ${sp('amb', `F₀ sin ωt with F₀ = ${F0} N`)} at ${sp('sky', f + ' Hz')}. Neglecting damping, find the frequency ratio, the magnification factor and the steady-state amplitude.`,
            givens: [`m = ${m} kg`, `k = ${k} N/m`, `F₀ = ${F0} N`, `f = ${f} Hz`], required: ['r', 'M', 'X'], eqs: ['r = ω/ωₙ', 'M = 1/|1 − r²|', 'X = (F₀/k)M'],
            inputs: [inp('r', 'r', '', r, 'ω/ωₙ'), inp('M', 'M', '', M, '1/|1 − r²|'), inp('X', 'X', 'mm', X * 1000, 'F₀M/k')],
            setup: ['ω = 2πf. Below resonance (r < 1) the motion is in phase with the force; above, out of phase.'],
            steps: [`ωₙ = ${s3(wn)} rad/s, ω = ${s3(w)} rad/s → r = <b>${s3(r)}</b>`, `M = 1/|1 − ${s3(r * r)}| = <b>${s3(M)}</b>`, `X = (${F0}/${k})(${s3(M)}) = <b>${s3(X * 1000)} mm</b>`],
            draw: () => plot([{ pts: fpts(q => Math.min(1 / Math.abs(1 - q * q), 6), 0, 0.97, 60), col: CL.teal }, { pts: fpts(q => Math.min(1 / Math.abs(1 - q * q), 6), 1.03, 3, 60), col: CL.teal }, { dot: [Math.min(r, 3), Math.min(M, 6), 'here'] }], { x0: 0, x1: 3, y0: 0, y1: 6, xl: 'r = ω/ωₙ', yl: 'M', xt: [1, 2, 3], yt: [1, 2, 4, 6] }) };
    });
    P(['dyvib'], 'both', 'Springs in series and parallel', () => {
        const k1 = pr([1000, 1500, 2000]), k2 = pr([2000, 3000, 4000]), m = pr([3, 5, 8]), par = pr([true, false]);
        const ke = par ? k1 + k2 : k1 * k2 / (k1 + k2), f = sq(ke / m) / (2 * PI);
        return { tag: 'Free vibration', statement: `A ${sp('sky', m + ' kg')} mass is supported by two springs, ${sp('amb', 'k₁ = ' + k1 + ' N/m')} and ${sp('amb', 'k₂ = ' + k2 + ' N/m')}, connected ${sp('amb', par ? 'side by side (in parallel)' : 'end to end (in series)')}. Find the equivalent stiffness and the natural frequency in hertz.`,
            givens: [`m = ${m} kg`, `k₁ = ${k1} N/m, k₂ = ${k2} N/m`, par ? 'parallel' : 'series'], required: ['k_eq', 'fₙ'], eqs: ['parallel: k = k₁ + k₂', 'series: 1/k = 1/k₁ + 1/k₂', 'fₙ = √(k/m)/2π'],
            inputs: [inp('k', 'k_eq', 'N/m', ke, par ? 'k₁ + k₂' : 'k₁k₂/(k₁ + k₂)'), inp('f', 'fₙ', 'Hz', f, '√(k/m)/2π')],
            setup: [par ? 'Parallel springs share the same deflection; their forces add.' : 'Series springs carry the same force; their deflections add.'],
            steps: [`k_eq = <b>${s3(ke)} N/m</b>`, `fₙ = √(${s3(ke)}/${m})/2π = <b>${s3(f)} Hz</b>`],
            draw: () => ceil(260, 480, 50) + (par ? spring(320, 50, 320, 220, 9, 10) + spring(420, 50, 420, 220, 9, 10) + block(290, 220, 160, 50, `${m} kg`) + tx(305, 140, 'k₁', CL.vio, 12, 'end') + tx(435, 140, 'k₂', CL.vio, 12, 'start') : spring(370, 50, 370, 135, 6, 10) + rc(355, 135, 30, 8, '#334155', CL.mute, 2) + spring(370, 143, 370, 230, 6, 10) + block(320, 230, 100, 50, `${m} kg`) + tx(385, 95, 'k₁', CL.vio, 12, 'start') + tx(385, 190, 'k₂', CL.vio, 12, 'start')) };
    });

    // ================= Added Dec 11 · more problem types =================
    P(['dyrect'], '1D', 'From an a–t graph to velocity and displacement', () => {
        const v0 = pr([0, 2, 4, 5]), a1 = pr([1.5, 2, 3, 4]), t1 = pr([3, 4, 5, 6]), a2 = pr([-2, -1.5, -1, 0.5, 1]), dt = pr([3, 4, 5]);
        const t2 = t1 + dt, v1 = v0 + a1 * t1, v2 = v1 + a2 * dt, s1 = v0 * t1 + 0.5 * a1 * t1 * t1, s = s1 + v1 * dt + 0.5 * a2 * dt * dt;
        const amax = Math.max(a1, Math.abs(a2)) * 1.3;
        return { tag: 'Graphs', statement: `A cart starts at ${sp('sky', 'v₀ = ' + v0 + ' m/s')}. Its acceleration is ${sp('amb', a1 + ' m/s²')} for the first ${sp('amb', t1 + ' s')}, then ${sp('amb', a2 + ' m/s²')} until ${sp('amb', 't = ' + t2 + ' s')} (see the a–t graph). Find its velocity at t = ${t1} s and at t = ${t2} s, and the displacement over the whole ${t2} s.`,
            givens: [`v₀ = ${v0} m/s`, `a = ${a1} m/s² for 0 < t < ${t1} s`, `a = ${a2} m/s² for ${t1} < t < ${t2} s`], required: ['v₁', 'v₂', 's'], eqs: ['Δv = area under a–t', 'Δs = area under v–t', 'v = v₀ + at, s = v₀t + ½at²'],
            inputs: [inp('v1', `v at ${t1} s`, 'm/s', v1, 'v₀ + a₁t₁'), inp('v2', `v at ${t2} s`, 'm/s', v2, 'v₁ + a₂Δt'), inp('s', 's', 'm', s, 'area under v–t')],
            setup: ['Each change in velocity is the area under the a–t graph for that interval; each displacement is the area under the v–t graph (trapezoids here).'],
            steps: [`v₁ = ${v0} + ${a1}(${t1}) = <b>${s3(v1)} m/s</b>`, `v₂ = ${s3(v1)} + (${a2})(${dt}) = <b>${s3(v2)} m/s</b>`, `s = ½(${v0} + ${s3(v1)})(${t1}) + ½(${s3(v1)} + ${s3(v2)})(${dt}) = <b>${s3(s)} m</b>`],
            draw: () => plot([{ pts: [[0, a1], [t1, a1]], col: CL.amb }, { pts: [[t1, a2], [t2, a2]], col: CL.amb }, { pts: [[t1, a1], [t1, a2]], col: CL.dim, w: 1 }], { x0: 0, x1: t2 * 1.08, y0: -amax, y1: amax, xl: 't (s)', yl: 'a (m/s²)', xt: [t1, t2], yt: [a1, a2] }) };
    });
    P(['dyrot'], '2D', 'Belt drive: pulley speeds and accelerations', () => {
        const d1 = pr([80, 100, 120, 150]), d2 = pr([200, 250, 300, 400]), n1 = pr([600, 900, 1200, 1800, 2400]), al1 = pr([20, 40, 60, 90]);
        const w1 = n1 * 2 * PI / 60, v = w1 * d1 / 2000, w2 = 2 * v / (d2 / 1000), n2 = w2 * 60 / (2 * PI), al2 = al1 * d1 / d2;
        return { tag: 'Fixed axis', statement: `A motor pulley of diameter ${sp('sky', d1 + ' mm')} turns at ${sp('amb', n1 + ' rev/min')} and is speeding up at ${sp('amb', al1 + ' rad/s²')}. A belt that does not slip drives a ${sp('sky', d2 + ' mm')} pulley. Find the belt speed, the driven pulley's speed in rev/min and its angular acceleration.`,
            givens: [`d₁ = ${d1} mm, n₁ = ${n1} rev/min`, `α₁ = ${al1} rad/s²`, `d₂ = ${d2} mm`], required: ['v', 'n₂', 'α₂'], eqs: ['v = r₁ω₁ = r₂ω₂', 'a_t = r₁α₁ = r₂α₂', 'ω = 2πn/60'],
            inputs: [inp('v', 'v (belt)', 'm/s', v, 'r₁ω₁'), inp('n2', 'n₂', 'rev/min', n2, 'n₁ d₁/d₂'), inp('a2', 'α₂', 'rad/s²', al2, 'α₁ r₁/r₂')],
            setup: ['A belt that does not slip moves every point of its length at the same speed and tangential acceleration, so both rims share v and a_t.'],
            steps: [`ω₁ = 2π(${n1})/60 = ${s3(w1)} rad/s`, `v = (${d1 / 2000})(${s3(w1)}) = <b>${s3(v)} m/s</b>`, `n₂ = ${n1}(${d1}/${d2}) = <b>${s3(n2)} rev/min</b>`, `α₂ = ${al1}(${d1}/${d2}) = <b>${s3(al2)} rad/s²</b>`],
            draw: () => { const r1 = 22 + d1 / 8, r2 = 22 + d2 / 8, x1 = 200, x2 = 470, y = 190; return ln(x1, y - r1, x2, y - r2, CL.teal, 3) + ln(x1, y + r1, x2, y + r2, CL.teal, 3) + wheel(x1, y, r1, CL.sky) + wheel(x2, y, r2, CL.amb) + rotArrow(x1, y, r1 + 16, false, CL.sky, '') + tx(x1, y + r1 + 40, `d₁ = ${d1} mm`, CL.sky, 12) + tx(x2, y + r2 + 40, `d₂ = ${d2} mm`, CL.amb, 12) + ar(330, y - (r1 + r2) / 2 - 18, 380, y - (r1 + r2) / 2 - 18 - (r2 - r1) * 0.18, CL.teal, 2.5) + tx(335, y - (r1 + r2) / 2 - 30, 'v', CL.teal, 13); } };
    });
    P(['dyrelv', 'dyic'], '2D', 'Four-bar linkage: coupler and rocker speeds', () => {
        const r1 = pr([100, 120, 150]), L = pr([250, 300, 350]), r3 = pr([150, 180, 200, 240]), ph = pr([50, 55, 60, 65, 70, 75]), w1 = pr([4, 5, 6, 8, 10]);
        const vA = r1 / 1000 * w1, vB = vA / sin(ph * D), wAB = vA * cos(ph * D) / sin(ph * D) / (L / 1000), wBC = vB / (r3 / 1000);
        return { tag: 'Linkage', statement: `In the four-bar linkage, crank ${sp('sky', 'OA = ' + r1 + ' mm')} turns clockwise at ${sp('amb', 'ω = ' + w1 + ' rad/s')}. At this instant OA is vertical, the coupler ${sp('sky', 'AB = ' + L + ' mm')} is horizontal, and the rocker ${sp('sky', 'CB = ' + r3 + ' mm')} makes ${sp('amb', ph + '°')} with the horizontal. Find the speed of B and the angular speeds of AB and CB.`,
            givens: [`OA = ${r1} mm, ω_OA = ${w1} rad/s (cw)`, `AB = ${L} mm (horizontal)`, `CB = ${r3} mm at ${ph}°`], required: ['v_B', 'ω_AB', 'ω_CB'], eqs: ['v_B = v_A + ω_AB × r_B/A', 'v = rω (perpendicular to the link)'],
            inputs: [inp('vB', 'v_B', 'm/s', vB, 'v_A / sin φ'), inp('wAB', 'ω_AB', 'rad/s', wAB, 'v_A cot φ / AB'), inp('wBC', 'ω_CB', 'rad/s', wBC, 'v_B / CB')],
            setup: ['v_A = OA·ω is horizontal. v_B is perpendicular to CB. Because AB is horizontal, ω_AB × r_B/A is vertical, so the horizontal parts of v_A and v_B are equal.'],
            steps: [`v_A = ${r1 / 1000}(${w1}) = ${s3(vA)} m/s`, `v_B sin ${ph}° = v_A → v_B = <b>${s3(vB)} m/s</b>`, `vertical part: v_B cos ${ph}° = ω_AB(AB) → ω_AB = <b>${s3(wAB)} rad/s</b>`, `ω_CB = ${s3(vB)}/${r3 / 1000} = <b>${s3(wBC)} rad/s</b>`],
            draw: () => { const k = 0.55, Ox = 190, Oy = 320, Ax = Ox, Ay = Oy - r1 * k, Bx = Ax + L * k, By = Ay, Cx = Bx + r3 * k * cos(ph * D), Cy = By + r3 * k * sin(ph * D);
                return ground(Ox - 30, Ox + 30, Oy + 8) + ground(Cx - 30, Cx + 30, Cy + 8) + ln(Ox, Oy, Ax, Ay, CL.sky, 5) + ln(Ax, Ay, Bx, By, CL.teal, 5) + ln(Bx, By, Cx, Cy, CL.amb, 5) + dot(Ox, Oy, 6, CL.mute) + dot(Ax, Ay, 5, CL.ink) + dot(Bx, By, 5, CL.ink) + dot(Cx, Cy, 6, CL.mute)
                    + tx(Ox + 16, Oy + 4, 'O', CL.ink, 13, 'start') + tx(Ax - 10, Ay - 8, 'A', CL.ink, 13, 'end') + tx(Bx, By - 14, 'B', CL.ink, 13) + tx(Cx + 14, Cy, 'C', CL.ink, 13, 'start')
                    + ar(Ax, Ay, Ax + 70, Ay, CL.vio, 2.5) + tx(Ax + 40, Ay - 10, 'v_A', CL.vio, 12) + rotArrow(Ox, Oy, 26, false, CL.sky, '') + tx(Ox - 34, Oy - 30, `ω = ${w1} rad/s`, CL.sky, 12, 'end') + tx(Bx + 30, By + 40, `${ph}°`, CL.amb, 12, 'start'); } };
    });
