/* Physics 2 Arcade: quick recognition drills that replace the Physics 1 rounds while the Physics 2 course is picked.
   Rounds are generated fresh each time (items is a getter), so they do not repeat the way a fixed list would. */
const NP2_ARCADE = (() => {
    const pk = a => a[Math.floor(Math.random() * a.length)];
    const shuf = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
    const f3 = v => { const r = +v.toPrecision(3); return Math.abs(r) >= 1e4 || (Math.abs(r) < 1e-2 && r) ? r.toExponential(2) : String(r); };
    const opts = (right, wrong) => [right, ...shuf([...new Set(wrong.filter(w => w !== right))]).slice(0, 3)];

    /* 1. Right-hand rule: F = qv × B, and the field around a wire */
    const AX = { '+x': [1, 0, 0], '−x': [-1, 0, 0], '+y': [0, 1, 0], '−y': [0, -1, 0], '+z': [0, 0, 1], '−z': [0, 0, -1] };
    const name = v => Object.keys(AX).find(k => AX[k].every((c, i) => c === v[i]));
    const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
    function rhr() {
        const out = [];
        for (let n = 0; n < 6; n++) {
            const ks = Object.keys(AX); let v, B;
            do { v = pk(ks); B = pk(ks); } while (v[1] === B[1]);
            const q = pk(['proton', 'electron', 'positive ion', 'alpha particle', 'negative ion']), neg = /electron|negative/.test(q);
            const F = cross(AX[v], AX[B]).map(c => neg ? -c : c), ans = name(F);
            out.push([`A ${q} moves in the ${v} direction through a magnetic field that points ${B}. Which way is the magnetic force on it? (x right, y up, z out of the page)`,
                opts(ans, ks), `F = qv × B: ${v} × ${B} = ${name(cross(AX[v], AX[B]))}${neg ? `, and the negative charge flips it to ${ans}` : ''}.`]);
        }
        const wire = pk([['flows up the page (+y)', 'to the right of the wire', 'into the page (−z)'], ['flows up the page (+y)', 'to the left of the wire', 'out of the page (+z)'], ['flows down the page (−y)', 'to the right of the wire', 'out of the page (+z)'], ['flows down the page (−y)', 'to the left of the wire', 'into the page (−z)']]);
        out.push([`Current in a long straight wire ${wire[0]}. Which way does its magnetic field point at a spot ${wire[1]}?`, opts(wire[2], ['into the page (−z)', 'out of the page (+z)', 'up the page (+y)', 'away from the wire']), 'Thumb along the current, fingers curl the way B circles the wire.']);
        const par = pk([['the same direction', 'They attract'], ['opposite directions', 'They repel']]);
        out.push([`Two parallel wires carry currents in ${par[0]}. What do they do?`, opts(par[1], ['They attract', 'They repel', 'No force', 'They twist']), 'Parallel currents attract, antiparallel currents repel (each sits in the other’s field).']);
        return out;
    }

    /* 2. Lenz's law */
    const LENZ = [
        ['The north pole of a magnet is pushed toward a loop. Seen from the magnet’s side, which way does the induced current flow?', ['Counterclockwise', 'Clockwise', 'No current', 'It alternates'], 'Flux toward the viewer grows, so the loop makes its own north face toward the magnet: counterclockwise as seen from the magnet.'],
        ['The north pole of a magnet is pulled away from a loop. Seen from the magnet’s side, which way does the induced current flow?', ['Clockwise', 'Counterclockwise', 'No current', 'It alternates'], 'The loop tries to keep the flux it is losing, so it forms a south face toward the magnet (clockwise from that side).'],
        ['A magnet sits at rest inside a coil. What current flows?', ['None', 'A steady current', 'An alternating current', 'A current that grows'], 'EMF needs a changing flux; a magnet at rest gives none.'],
        ['A loop’s area shrinks in a steady field that points into the page. Which way is the induced current?', ['Clockwise', 'Counterclockwise', 'No current', 'Depends on resistance'], 'Into-page flux is dropping, so the loop adds into-page field: clockwise.'],
        ['A rectangular loop moves to the right at constant speed, entirely inside a uniform field. What current flows?', ['None', 'Clockwise', 'Counterclockwise', 'It grows steadily'], 'The flux through it is not changing, so there is no EMF around the loop.'],
        ['A copper plate swings into a strong magnetic field. What happens?', ['Eddy currents slow it down', 'It speeds up', 'Nothing', 'It gets magnetized and sticks'], 'Induced eddy currents oppose the motion that makes them: magnetic braking.'],
        ['The current in a solenoid is switched off. Which way does the induced EMF act?', ['It tries to keep the current going', 'It speeds up the drop', 'There is none', 'It reverses the current at once'], 'Self-induction opposes the change in current: L dI/dt pushes in the direction of the old current.'],
        ['A magnet is dropped through a vertical copper pipe. Compared with free fall it falls…', ['Slower', 'Faster', 'The same', 'Not at all'], 'Currents induced in the pipe oppose the change in flux, which drags on the magnet.'],
        ['A bar slides to the right along rails in a field into the page, closing a circuit. Which way is the magnetic force on the bar?', ['To the left', 'To the right', 'Into the page', 'No force'], 'Lenz: the force on the induced current opposes the motion.'],
        ['Long wire current increases upward; a loop sits to its right. Which way is the induced current in the loop?', ['Counterclockwise', 'Clockwise', 'No current', 'Up the near side'], 'The wire’s field is into the page to its right and growing, so the loop makes out-of-page field: counterclockwise.']
    ];

    /* 3. Circuit sense: equivalent R and C */
    function circ() {
        const out = [];
        for (let n = 0; n < 6; n++) {
            const a = pk([2, 3, 4, 6, 10, 12, 20]), b = pk([2, 3, 4, 6, 8, 12, 15]), cap = Math.random() < 0.4, ser = Math.random() < 0.5;
            const s = a + b, p = a * b / (a + b), ans = cap ? (ser ? p : s) : (ser ? s : p), u = cap ? 'μF' : 'Ω';
            out.push([`Two ${cap ? 'capacitors' : 'resistors'}, ${a} ${u} and ${b} ${u}, are connected in ${ser ? 'series' : 'parallel'}. Equivalent ${cap ? 'capacitance' : 'resistance'}?`,
                opts(`${f3(ans)} ${u}`, [`${f3(s)} ${u}`, `${f3(p)} ${u}`, `${f3((a + b) / 2)} ${u}`, `${f3(Math.abs(a - b) || a)} ${u}`, `${f3(a * b)} ${u}`, `${f3(2 * ans)} ${u}`, `${f3(ans / 2)} ${u}`, `${f3(3 * ans)} ${u}`]),
                cap ? 'Capacitors are the reverse of resistors: parallel adds, series adds reciprocals.' : 'Series resistors add; parallel resistors add reciprocals (product over sum for two).']);
        }
        const q = pk([
            ['Adding another bulb in parallel to a battery with ideal wires makes the other bulbs…', ['Stay the same brightness', 'Dimmer', 'Brighter', 'Go out'], 'Each parallel branch sees the full battery voltage.'],
            ['Adding another bulb in series makes the bulbs…', ['Dimmer', 'Brighter', 'The same', 'Go out'], 'Total resistance rises, so the current through every bulb falls.'],
            ['Long after a switch closes in a DC RC circuit, the current through the capacitor is…', ['Zero', 'ε/R', 'ε/2R', 'Growing'], 'A charged capacitor acts like an open switch in DC.'],
            ['Right after a switch closes, an uncharged capacitor acts like…', ['A wire', 'An open switch', 'A resistor R', 'A battery'], 'Its voltage cannot jump, so it starts at 0 V: like a short.'],
            ['Right after a switch closes, an inductor with no current acts like…', ['An open switch', 'A wire', 'A capacitor', 'A battery'], 'Its current cannot jump, so it starts at 0 A.']]);
        out.push(q);
        return out;
    }

    /* 4. Units dash */
    const UNITS = [
        ['1 tesla in base SI units?', ['kg/(A·s²)', 'kg·m/(A·s)', 'A·m', 'V·s'], 'F = qvB, so T = N/(A·m) = kg/(A·s²).'],
        ['1 farad equals…', ['C/V', 'V/C', 'J/C', 'A·s/m'], 'C = Q/V.'],
        ['1 henry equals…', ['V·s/A', 'A/V·s', 'Ω/s', 'Wb·A'], 'EMF = L dI/dt, so H = V·s/A (also Ω·s).'],
        ['Units of electric field?', ['N/C, same as V/m', 'N·C', 'V·m', 'J/C'], 'E = F/q = −dV/dx.'],
        ['1 weber equals…', ['T·m²', 'T/m²', 'V/s', 'A·m'], 'Φ = BA.'],
        ['1 eV in joules?', ['1.602 × 10⁻¹⁹ J', '1 J', '9.11 × 10⁻³¹ J', '6.63 × 10⁻³⁴ J'], 'Charge e times one volt.'],
        ['Units of the time constant RC?', ['seconds', 'ohms', 'farads per second', 'hertz'], 'Ω·F = (V/A)(C/V) = C/A = s.'],
        ['Units of √(L/C)?', ['ohms', 'seconds', 'hertz', 'henries'], 'That is the characteristic impedance: L/C has units Ω².'],
        ['1/√(LC) has units of…', ['rad/s', 's', 'Ω', 'H·F'], 'It is the LC angular frequency ω₀.'],
        ['Units of entropy?', ['J/K', 'J', 'K/J', 'W/K'], 'ΔS = Q/T.'],
        ['Units of Planck’s constant h?', ['J·s', 'J/s', 'J/Hz²', 'eV/m'], 'E = hf, so h = J/Hz = J·s.'],
        ['Lens power of 4 diopters means a focal length of…', ['25 cm', '4 m', '4 cm', '0.4 cm'], 'P = 1/f in m⁻¹.'],
        ['Units of intensity of a wave?', ['W/m²', 'W', 'J/m', 'N/m²·s'], 'Power per unit area.'],
        ['Activity of 1 Bq is…', ['1 decay per second', '3.7 × 10¹⁰ decays/s', '1 decay per minute', '1 J/kg'], 'The curie is 3.7 × 10¹⁰ Bq.']
    ];

    /* 5. Image finder: thin lenses and mirrors */
    function img() {
        const out = [];
        for (let n = 0; n < 7; n++) {
            const kind = pk(['converging lens', 'diverging lens', 'concave mirror', 'convex mirror']), conv = /converging|concave/.test(kind);
            const f = pk([10, 12, 15, 20]) * (conv ? 1 : -1), dO = conv ? pk([0.5, 0.8, 1.5, 2, 3]) * Math.abs(f) : pk([0.5, 1, 2, 3]) * Math.abs(f);
            if (Math.abs(dO - f) < 1e-9) continue;
            const di = 1 / (1 / f - 1 / dO), m = -di / dO;
            const real = di > 0, up = m > 0, big = Math.abs(m) > 1;
            const ans = `${real ? 'Real' : 'Virtual'}, ${up ? 'upright' : 'inverted'}, ${big ? 'enlarged' : 'reduced'}`;
            const all = []; ['Real', 'Virtual'].forEach(a => ['upright', 'inverted'].forEach(b => ['enlarged', 'reduced'].forEach(c => all.push(`${a}, ${b}, ${c}`))));
            out.push([`An object stands ${f3(dO)} cm from a ${kind} with |f| = ${Math.abs(f)} cm. Describe the image.`, opts(ans, all),
                `1/dᵢ = 1/f − 1/dₒ gives dᵢ = ${f3(di)} cm and m = −dᵢ/dₒ = ${f3(m)}. ${real ? 'Positive dᵢ: real.' : 'Negative dᵢ: virtual.'} ${up ? 'm > 0: upright.' : 'm < 0: inverted.'}`]);
        }
        return out;
    }

    const P2_ROUNDS = {
        signs: { title: 'Right-hand rule', ins: 'x right, y up, z out of the page. Pick the direction.', get items() { return rhr(); } },
        first: { title: 'Lenz’s law', ins: 'The induced current opposes the change in flux. Pick what happens.', items: LENZ },
        conserved: { title: 'Circuit sense', ins: 'Series, parallel, and what capacitors and inductors do at a switch.', get items() { return circ(); } },
        units: { title: 'Units dash: E&M and modern', ins: 'Pick the correct unit or conversion.', items: UNITS },
        formula: { title: 'Image finder', ins: 'Thin-lens and mirror equation: real or virtual, upright or inverted, bigger or smaller?', get items() { return img(); } }
    };
    const TABS = { signs: ['Right-hand rule', 'Force on charges, field around wires'], first: ['Lenz’s law', 'Which way the induced current flows'], conserved: ['Circuit sense', 'Series, parallel, switch moments'], units: ['Units dash', 'Tesla, farad, henry, eV and more'], formula: ['Image finder', 'Lenses and mirrors at a glance'] };
    let P1 = null, P1TABS = {};
    function set(cur) {
        if (typeof GAME_ROUNDS === 'undefined') return;
        if (!P1) { P1 = Object.assign({}, GAME_ROUNDS); Object.keys(TABS).forEach(k => { const b = $('game-tab-' + k); if (b) P1TABS[k] = b.innerHTML; }); }
        const p2 = cur === 'p2';
        Object.keys(P1).forEach(k => { GAME_ROUNDS[k] = p2 ? P2_ROUNDS[k] : P1[k]; });
        Object.keys(TABS).forEach(k => { const b = $('game-tab-' + k); if (!b) return; if (p2) { const d = b.querySelectorAll('div'); if (d[0]) d[0].textContent = TABS[k][0]; if (d[1]) d[1].textContent = TABS[k][1]; } else if (P1TABS[k]) b.innerHTML = P1TABS[k]; });
        const w = $('pga-wrap'); if (w) w.style.display = p2 ? 'none' : '';
        // redraw the round now, even when the Arcade is not on screen, so it never opens on the other course's game
        try { currentMGRound = null; switchMinigame(typeof currentMinigame === 'string' && currentMinigame ? currentMinigame : 'signs'); } catch (e) { }
    }
    return { set, rounds: P2_ROUNDS };
})();
