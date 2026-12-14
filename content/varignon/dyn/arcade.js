/* Dynamics Arcade: quick drills shown in place of the Statics games while Dynamics is picked. */
const DYN_ARCADE = (() => {
    const $ = (id) => document.getElementById(id);
    const pk = a => a[Math.floor(Math.random() * a.length)];
    const shuf = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
    const f3 = v => String(+(+v).toPrecision(3));
    const opts = (right, wrong) => [right, ...shuf([...new Set(wrong.filter(w => w !== right))]).slice(0, 3)];

    const PRIN = [
        ['A crate slides 6 m down a rough incline from rest. Find its speed at the bottom.', 'Work-energy', 'Speed after a distance, forces known along the path: T₁ + U₁₋₂ = T₂ skips the acceleration and the time.'],
        ['A 2 kg puck is hit by a stick for 0.02 s. Find its speed afterward.', 'Impulse-momentum', 'Force over a short time, asked for a velocity: mv₁ + ∫F dt = mv₂.'],
        ['A car rounds a curve of known radius at 20 m/s. Find the friction force needed.', 'Newton’s second law (F = ma)', 'A force at one instant: ΣF = ma with a_n = v²/ρ.'],
        ['A truck brakes to a stop. How long does it take, given the braking force?', 'Impulse-momentum', 'Time is the unknown and the force is constant: Ft = mΔv.'],
        ['Two railcars couple. Find their common speed.', 'Conservation of momentum', 'The coupling forces are internal: total momentum is unchanged.'],
        ['A ball hits a wall at an angle with e = 0.7. Find its rebound velocity.', 'Momentum + coefficient of restitution', 'Tangential velocity is unchanged; the normal part is scaled by e.'],
        ['A spring launches a block up a smooth ramp. How far up does it go?', 'Work-energy (or conservation of energy)', 'Spring and gravity are conservative: T + V_g + V_e is constant.'],
        ['A rotor is driven by a constant torque for 5 s. Find its final speed.', 'Angular impulse-momentum', 'I_Oω₁ + M t = I_Oω₂.'],
        ['A disk rolls without slipping down an incline. Find its angular acceleration.', 'F = ma and M = Iα together', 'Asked for an acceleration: write ΣF = ma_G and ΣM_G = I_Gα with a = rα.'],
        ['A skater pulls in her arms while spinning. Find her new spin rate.', 'Conservation of angular momentum', 'No external moment about the spin axis: Iω is constant.'],
        ['A pendulum is released from 30°. Find its speed at the bottom.', 'Work-energy (or conservation of energy)', 'The string tension does no work; only gravity does.'],
        ['Find the tension in a pendulum string at the bottom of the swing.', 'Newton’s second law (F = ma)', 'Get v from energy first, then ΣF_n = mv²/L at that instant.']
    ];
    const PRIN_ALL = ['Newton’s second law (F = ma)', 'Work-energy', 'Work-energy (or conservation of energy)', 'Impulse-momentum', 'Conservation of momentum', 'Momentum + coefficient of restitution', 'Angular impulse-momentum', 'Conservation of angular momentum', 'F = ma and M = Iα together'];
    const prin = () => { const it = pk(PRIN); return { q: it[0], o: opts(it[1], PRIN_ALL.filter(x => !(x.startsWith('Work-energy') && it[1].startsWith('Work-energy')))), exp: it[2] }; };

    function ic() {
        const kind = pk(['wheel', 'wheel', 'ladder', 'crank']);
        if (kind === 'wheel') {
            const v = pk([2, 3, 4, 5, 6]), r = pk([0.2, 0.3, 0.4, 0.5]), pt = pk([['the top of the rim', 2 * v, 'twice the center speed: it is 2r from the IC'], ['the contact point', 0, 'zero: the contact point is the IC'], ['the front of the rim, level with the center', Math.SQRT2 * v, '√2 v: it is r√2 from the IC'], ['the center', v, 'v itself']]);
            return { q: `A wheel of radius ${r} m rolls without slipping; its center moves at ${v} m/s. How fast is ${pt[0]} moving?`, o: opts(`${f3(pt[1])} m/s`, [`${f3(2 * v)} m/s`, `${f3(v)} m/s`, '0 m/s', `${f3(Math.SQRT2 * v)} m/s`, `${f3(v / 2)} m/s`, `${f3(v / r)} m/s`]), exp: `The IC is the contact point, ω = v/r = ${f3(v / r)} rad/s, so the speed is ${pt[2]}.` };
        }
        if (kind === 'ladder') {
            const L = pk([3, 4, 5]), th = pk([30, 40, 45, 50, 60]), vA = pk([0.5, 1, 1.5, 2]), vB = vA * Math.cos(th * Math.PI / 180) / Math.sin(th * Math.PI / 180), w = vA / (L * Math.sin(th * Math.PI / 180));
            return { q: `A ${L} m bar slides with end A on the floor and end B on a wall. At ${th}° to the floor, A moves away from the wall at ${vA} m/s. How fast does B slide down?`, o: opts(`${f3(vB)} m/s`, [`${f3(vA)} m/s`, `${f3(vA * Math.tan(th * Math.PI / 180))} m/s`, `${f3(vA * Math.sin(th * Math.PI / 180))} m/s`, `${f3(vA / Math.sin(th * Math.PI / 180))} m/s`, `${f3(vB * 2)} m/s`]), exp: `The IC is where the perpendiculars to v_A and v_B meet: ω = v_A/(L sin θ) = ${f3(w)} rad/s, v_B = ω L cos θ = v_A cot θ = ${f3(vB)} m/s.` };
        }
        const r = pk([0.1, 0.15, 0.2]), w = pk([5, 10, 20]);
        return { q: `Crank OA (${r} m) turns at ${w} rad/s and drives a slider through rod AB. At the instant OA is perpendicular to the slider’s line, what is the rod’s angular velocity?`, o: opts('0 rad/s', [`${w} rad/s`, `${f3(w * r)} rad/s`, `${f3(w / 2)} rad/s`, `${2 * w} rad/s`]), exp: 'v_A and v_B are then parallel, so the IC is at infinity: the rod translates for that instant (ω_AB = 0) and v_B = v_A.' };
    }

    function imp() {
        const m1 = pk([1, 2, 3, 4]), m2 = pk([1, 2, 3, 5]), v1 = pk([2, 3, 4, 5, 6]), e = pk([0, 0.4, 0.5, 0.6, 0.8, 1]);
        const a = (m1 - e * m2) * v1 / (m1 + m2), b = (1 + e) * m1 * v1 / (m1 + m2), ask = Math.random() < 0.5;
        const ans = ask ? b : a;
        return { q: `Ball A (${m1} kg) moving at ${v1} m/s hits ball B (${m2} kg) at rest head-on, with e = ${e}. What is the velocity of ball ${ask ? 'B' : 'A'} after impact (+ = A’s original direction)?`,
            o: opts(`${f3(ans)} m/s`, [`${f3(ask ? a : b)} m/s`, `${f3(m1 * v1 / (m1 + m2))} m/s`, `${f3(v1)} m/s`, `${f3(-ans || 1)} m/s`, `${f3(e * v1)} m/s`, `${f3(ans * 2)} m/s`, `${f3(ans + 1)} m/s`, `${f3(v1 / 2 + 0.5)} m/s`]),
            exp: `Momentum: ${m1}(${v1}) = ${m1}v_A′ + ${m2}v_B′. Restitution: v_B′ − v_A′ = ${e}(${v1}). So v_A′ = ${f3(a)} m/s, v_B′ = ${f3(b)} m/s.${e === 1 ? ' (Perfectly elastic.)' : e === 0 ? ' (Perfectly plastic: they move together.)' : ''}` };
    }

    function vib() {
        if (Math.random() < 0.55) {
            const m = pk([2, 5, 10]), k = pk([500, 2000, 8000]), cc = 2 * Math.sqrt(k * m), z = pk([0, 0.2, 0.5, 1, 1.5, 3]), c = +(z * cc).toPrecision(3);
            const cls = z === 0 ? 'Undamped' : z < 1 ? 'Underdamped' : z === 1 ? 'Critically damped' : 'Overdamped';
            return { q: `m = ${m} kg, k = ${k} N/m, c = ${c} N·s/m. How does it move after a nudge?`, o: opts(cls, ['Undamped', 'Underdamped', 'Critically damped', 'Overdamped']), exp: `c_c = 2√(km) = ${f3(cc)} N·s/m, so ζ = c/c_c = ${f3(c / cc)}: ${cls.toLowerCase()}.` };
        }
        const ch = pk([['the mass is doubled', 1 / Math.SQRT2], ['the stiffness is quadrupled', 2], ['the mass is quartered', 2], ['a second identical spring is added in parallel', Math.SQRT2], ['a second identical spring is added in series', 1 / Math.SQRT2]]);
        return { q: `A spring-mass system has natural frequency fₙ. What happens to fₙ if ${ch[0]}?`, o: opts(`×${f3(ch[1])}`, ['×2', '×0.5', '×1.41', '×0.707', '×4', '×1']), exp: `fₙ = √(k/m)/2π, so fₙ scales with √(k/m): ×${f3(ch[1])}.` };
    }

    const UNITS = [
        ['1 slug is…', ['the mass that 1 lb accelerates at 1 ft/s²', '32.2 lb', '1 lb of mass', '14.59 lb'], 'lb = slug·ft/s², and 1 slug = 14.59 kg.'],
        ['A 161 lb person has a mass of about…', ['5 slugs', '161 slugs', '73 slugs', '0.2 slugs'], 'm = W/g = 161/32.2 = 5 slugs.'],
        ['Convert 120 rev/min to rad/s.', ['12.6 rad/s', '2 rad/s', '754 rad/s', '1.26 rad/s'], 'Multiply by 2π/60.'],
        ['Units of mass moment of inertia?', ['kg·m²', 'kg/m²', 'm⁴', 'N·m'], 'I = ∫r² dm. Area moments (m⁴) belong to beams.'],
        ['Units of angular momentum?', ['kg·m²/s', 'kg·m/s', 'N·m', 'J·s²'], 'H = Iω.'],
        ['1 hp equals…', ['550 ft·lb/s ≈ 746 W', '1000 W', '33 000 ft·lb/s', '100 W'], 'Also 33 000 ft·lb per minute.'],
        ['g in U.S. customary units?', ['32.2 ft/s²', '9.81 ft/s²', '386 ft/s²', '3.22 ft/s²'], 'And 386 in./s².'],
        ['Units of the spring constant in a torsional spring?', ['N·m/rad', 'N/m', 'N·m', 'rad/N'], 'M = k_t θ.'],
        ['Units of a viscous damping coefficient?', ['N·s/m', 'N/m', 'N·s', 'kg/s²'], 'F = c v.'],
        ['Linear impulse has the same units as…', ['momentum', 'energy', 'power', 'force'], 'N·s = kg·m/s.']
    ];

    const TABS = [['dyprin', 'Which principle?', 'F = ma, work-energy, impulse', 'text-sky-400'], ['dyic', 'Find the IC', 'Instant centers and rolling', 'text-amber-400'], ['dyimp', 'Impact lab', 'Momentum plus restitution', 'text-emerald-400'], ['dyvib', 'Vibration sense', 'Damping and natural frequency', 'text-purple-400'], ['dyunits', 'Units dash', 'Slugs, rev/min, hp, kg·m²', 'text-rose-400']];
    const GEN = { dyprin: prin, dyic: ic, dyimp: imp, dyvib: vib, dyunits: () => { const it = pk(UNITS); return { q: it[0], o: it[1], exp: it[2] }; } };
    const TITLES = { dyprin: ['Which principle?', 'Pick the fastest route to the unknown (Ch 3 and 6).'], dyic: ['Find the instantaneous center', 'Locate the IC, then v = rω for any point (Art. 5/5).'], dyimp: ['Impact lab', 'Direct central impact: momentum plus e (Art. 3/12).'], dyvib: ['Vibration sense', 'ζ = c/2√(km), fₙ = √(k/m)/2π (Ch 8).'], dyunits: ['Units dash', 'SI and U.S. customary units for dynamics.'] };
    let last = '';
    function round(k) {
        $('mg-feedback').classList.add('hidden'); mgAnswered = false;
        $('mg-title').textContent = TITLES[k][0]; $('mg-instructions').textContent = TITLES[k][1];
        let r; for (let i = 0; i < 5; i++) { r = GEN[k](); if (r.q !== last) break; } last = r.q;
        currentMGRound = { exp: r.exp };
        $('mg-stage').innerHTML = `<div class="p-4 rounded-xl bg-slate-950 border border-slate-800 text-sm text-slate-200">${r.q}</div>` + renderOptions(r.o, 0, 'grid grid-cols-1 sm:grid-cols-2 gap-2');
    }
    function pick(k) {
        currentMinigame = k;
        TABS.forEach(t => { const b = $('game-tab-' + t[0]); if (b) b.className = t[0] === k ? 'p-3 rounded-xl border border-sky-400 bg-sky-600/20 text-left transition' : 'p-3 rounded-xl border border-slate-800 bg-slate-900/90 hover:bg-slate-800 text-left transition'; });
        round(k);
    }
    let wrapped = false, prevGame = null;
    function mount() {
        const v = $('view-minigames'); if (!v || $('dyn-arcade-tabs')) return;
        const grid = document.createElement('div'); grid.id = 'dyn-arcade-tabs'; grid.style.cssText = 'display:none;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px';
        grid.innerHTML = TABS.map(t => `<button onclick="DYN_ARCADE.pick('${t[0]}')" id="game-tab-${t[0]}" class="p-3 rounded-xl border border-slate-800 bg-slate-900/90 hover:bg-slate-800 text-left transition"><div class="text-xs font-bold ${t[3]} font-mono">${t[1]}</div><div class="text-[11px] text-slate-300 mt-0.5">${t[2]}</div></button>`).join('');
        v.insertBefore(grid, v.firstChild);
        if (!wrapped && typeof nextMinigameRound === 'function') {
            wrapped = true; const orig = nextMinigameRound;
            nextMinigameRound = function () { if (GEN[currentMinigame]) return round(currentMinigame); return orig.apply(this, arguments); };
        }
    }
    function set(cur) {
        mount(); const dy = cur === 'dy', grid = $('dyn-arcade-tabs'); if (!grid) return;
        grid.style.display = dy ? 'grid' : 'none';
        [...$('view-minigames').children].forEach(c => { if (c !== grid && c.querySelector && c.querySelector('[id^="game-tab-"]')) c.style.display = dy ? 'none' : ''; });
        if (dy && !GEN[currentMinigame]) { prevGame = currentMinigame; currentMinigame = 'dyprin'; }
        if (!dy && GEN[currentMinigame]) currentMinigame = prevGame || 'zfm';
        try { (dy ? pick : switchMinigame)(currentMinigame); } catch (e) { }
    }
    return { set, pick, gen: GEN };
})();
