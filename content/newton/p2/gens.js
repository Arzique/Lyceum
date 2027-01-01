/* Newton · Physics 2 practice problem types. Original problems; random numbers each time.
   Same shape as Physics 1 GENS: P(topics, make) where make() returns
   { badge, title, statement, givens, required, eqs, work, verify, inputs, draw }. */
const P2_GENS = (() => {
    const pr = pickRand, fx = f, sq = Math.sqrt, PI = Math.PI;
    const R = 8.314, kB = 1.381e-23, NA = 6.022e23, ke = 8.988e9, e0 = 8.854e-12, mu0 = 4 * PI * 1e-7, qe = 1.602e-19, me = 9.109e-31, mp = 1.673e-27, c = 2.998e8, h = 6.626e-34, hb = h / (2 * PI), sig = 5.67e-8, HC = 1240;
    const s3 = (v) => { if (v === 0) return '0'; const a = Math.abs(v); if (a >= 1e5 || a < 1e-3) { const ex = Math.floor(Math.log10(a)), m = v / Math.pow(10, ex); return `${m.toFixed(2)} × 10${sup(ex)}`; } return String(+v.toPrecision(3)); };
    const sup = (n) => String(n).split('').map(ch => ({ '-': '⁻', '0': '⁰', '1': '¹', '2': '²', '3': '³', '4': '⁴', '5': '⁵', '6': '⁶', '7': '⁷', '8': '⁸', '9': '⁹' }[ch])).join('');
    const rnd = (a, b, step) => { const n = Math.round((b - a) / step); return +(a + step * Math.floor(Math.random() * (n + 1))).toFixed(6); };
    const sp = (cls, s) => `<span class="t-${cls}">${s}</span>`;
    // ---- drawing helpers (740 × 370 canvas) ----
    const CL = { ink: '#e2e8f0', mute: '#94a3b8', dim: '#475569', teal: '#2dd4bf', amb: '#f59e0b', rose: '#fb7185', sky: '#38bdf8', vio: '#c084fc', grn: '#34d399', ind: '#818cf8' };
    const tx = (x, y, s, col = CL.ink, size = 13, an = 'middle', w = 'normal') => T(x, y, s, col, size, an, w);
    const ln = (x1, y1, x2, y2, col = CL.ink, w = 2, dash = '') => `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${col}" stroke-width="${w}"${dash ? ` stroke-dasharray="${dash}"` : ''} stroke-linecap="round"/>`;
    const rc = (x, y, w, hh, fill = '#1e293b', st = CL.mute, rx = 6) => `<rect x="${x}" y="${y}" width="${w}" height="${hh}" rx="${rx}" fill="${fill}" stroke="${st}" stroke-width="2"/>`;
    const ci = (x, y, r, fill = 'none', st = CL.ink, w = 2) => `<circle cx="${x}" cy="${y}" r="${r}" fill="${fill}" stroke="${st}" stroke-width="${w}"/>`;
    const ar = (x1, y1, x2, y2, col = CL.amb, w = 3) => svgArrow(x1, y1, x2, y2, col, w);
    const pl = (pts, col = CL.teal, w = 2.5, fill = 'none') => `<polyline points="${pts.map(p => p.map(v => (+v).toFixed(1)).join(',')).join(' ')}" fill="${fill}" stroke="${col}" stroke-width="${w}" stroke-linejoin="round"/>`;
    // circuit parts: horizontal/vertical, from (x,y) with length L
    const resH = (x, y, L, lab, col = CL.amb) => { const z = 48, a = x + (L - z) / 2; let p = [[x, y], [a, y]]; for (let i = 0; i < 6; i++) p.push([a + (i + 0.5) * z / 6, y + (i % 2 ? 8 : -8)]); p.push([a + z, y], [x + L, y]); return pl(p, col, 2.2) + (lab ? tx(x + L / 2, y - 14, lab, col, 12) : ''); };
    const resV = (x, y, L, lab, col = CL.amb) => { const z = 48, a = y + (L - z) / 2; let p = [[x, y], [x, a]]; for (let i = 0; i < 6; i++) p.push([x + (i % 2 ? 8 : -8), a + (i + 0.5) * z / 6]); p.push([x, a + z], [x, y + L]); return pl(p, col, 2.2) + (lab ? tx(x + 14, y + L / 2 + 4, lab, col, 12, 'start') : ''); };
    const capH = (x, y, L, lab, col = CL.sky) => { const m = x + L / 2; return ln(x, y, m - 5, y, CL.ink) + ln(m + 5, y, x + L, y, CL.ink) + ln(m - 5, y - 14, m - 5, y + 14, col, 3) + ln(m + 5, y - 14, m + 5, y + 14, col, 3) + (lab ? tx(m, y - 20, lab, col, 12) : ''); };
    const capV = (x, y, L, lab, col = CL.sky) => { const m = y + L / 2; return ln(x, y, x, m - 5, CL.ink) + ln(x, m + 5, x, y + L, CL.ink) + ln(x - 14, m - 5, x + 14, m - 5, col, 3) + ln(x - 14, m + 5, x + 14, m + 5, col, 3) + (lab ? tx(x + 20, m + 4, lab, col, 12, 'start') : ''); };
    const batV = (x, y, L, lab, col = CL.teal) => { const m = y + L / 2; return ln(x, y, x, m - 6, CL.ink) + ln(x, m + 6, x, y + L, CL.ink) + ln(x - 16, m - 6, x + 16, m - 6, col, 3) + ln(x - 8, m + 6, x + 8, m + 6, col, 3) + tx(x + 22, m - 4, '+', col, 12, 'start') + (lab ? tx(x - 22, m + 4, lab, col, 12, 'end') : ''); };
    const indH = (x, y, L, lab, col = CL.vio) => { const a = x + (L - 50) / 2; let d = `M${x},${y} L${a},${y}`; for (let i = 0; i < 5; i++) d += ` a5,7 0 1,1 10,0`; d += ` L${x + L},${y}`; return `<path d="${d}" fill="none" stroke="${col}" stroke-width="2.2"/>` + (lab ? tx(x + L / 2, y - 16, lab, col, 12) : ''); };
    const swH = (x, y, L, lab) => ln(x, y, x + L * 0.3, y, CL.ink) + ln(x + L * 0.3, y, x + L * 0.65, y - 16, CL.ink) + ln(x + L * 0.7, y, x + L, y, CL.ink) + dot2(x + L * 0.3, y, 3, CL.ink) + dot2(x + L * 0.7, y, 3, CL.ink) + (lab ? tx(x + L / 2, y - 22, lab, CL.mute, 11) : '');
    const acV = (x, y, L, lab) => { const m = y + L / 2; return ln(x, y, x, m - 18, CL.ink) + ln(x, m + 18, x, y + L, CL.ink) + ci(x, m, 18, '#0b1220', CL.teal) + `<path d="M${x - 10},${m} q5,-10 10,0 t10,0" fill="none" stroke="${CL.teal}" stroke-width="2"/>` + (lab ? tx(x - 26, m + 4, lab, CL.teal, 12, 'end') : ''); };
    // a graph box: plot(fns, {x0,x1,y0,y1,xl,yl})
    function plot(curves, o) {
        const X0 = 90, Y0 = 50, W = o.w || 520, H = o.h || 250;
        const X = (x) => X0 + W * (x - o.x0) / (o.x1 - o.x0), Y = (y) => Y0 + H - H * (y - o.y0) / (o.y1 - o.y0);
        let s = ln(X0, Y0 + H, X0 + W + 10, Y0 + H, CL.mute, 1.5) + ln(X0, Y0 + H, X0, Y0 - 10, CL.mute, 1.5) + tx(X0 + W + 14, Y0 + H + 4, o.xl, CL.mute, 12, 'start') + tx(X0, Y0 - 18, o.yl, CL.mute, 12);
        curves.forEach(cv => { if (cv.pts) { s += pl(cv.pts.map(([x, y]) => [X(x), Y(y)]), cv.col || CL.teal, cv.w || 2.5, cv.fill || 'none'); } if (cv.lab) s += tx(X(cv.lab[0]), Y(cv.lab[1]), cv.lab[2], cv.col || CL.teal, 12, cv.lab[3] || 'start'); if (cv.dot) s += dot2(X(cv.dot[0]), Y(cv.dot[1]), 5, cv.col || CL.amb) + (cv.dot[2] ? tx(X(cv.dot[0]) + 8, Y(cv.dot[1]) - 8, cv.dot[2], cv.col || CL.amb, 12, 'start') : ''); if (cv.vl) s += ln(X(cv.vl[0]), Y0 + H, X(cv.vl[0]), Y(cv.vl[1]), CL.dim, 1.5, '4,4') + tx(X(cv.vl[0]), Y0 + H + 18, cv.vl[2] || '', CL.mute, 12); if (cv.hl) s += ln(X0, Y(cv.hl[0]), X0 + W, Y(cv.hl[0]), CL.dim, 1.5, '4,4') + tx(X0 - 6, Y(cv.hl[0]) + 4, cv.hl[1] || '', CL.mute, 12, 'end'); });
        return s;
    }
    const fpts = (fn, a, b, n = 60) => Array.from({ length: n + 1 }, (_, i) => { const x = a + (b - a) * i / n; return [x, fn(x)]; });
    // pV diagram from a list of segments [{pts:[[V,p],...], col, lab}]
    function pv(segs, Vmax, pmax, ul = 'V (L)', pl_ = 'p (kPa)', marks = []) {
        const cvs = segs.map(sg => ({ pts: sg.pts, col: sg.col || CL.teal }));
        marks.forEach(m => cvs.push({ dot: m, col: CL.amb }));
        let s = plot(cvs, { x0: 0, x1: Vmax, y0: 0, y1: pmax, xl: ul, yl: pl_ });
        segs.forEach(sg => { if (sg.arrow) { const [a, b] = sg.arrow; const X = (x) => 90 + 520 * x / Vmax, Y = (y) => 50 + 250 - 250 * y / pmax; s += ar(X(a[0]), Y(a[1]), X(b[0]), Y(b[1]), sg.col || CL.teal, 2.5); } });
        return s;
    }
    function levels(list, trans, unit = 'eV') { // list: [{E, lab}], trans: [[iFrom, iTo, label]]
        const Es = list.map(l => l.E), lo = Math.min(...Es), hi = Math.max(...Es), Y = (E) => 320 - 260 * (E - lo) / ((hi - lo) || 1);
        let s = '', last = 1e9; list.forEach(l => { const y = Y(l.E); s += ln(250, y, 520, y, CL.ink, 2.5); if (Math.abs(last - y) > 14) { s += tx(240, y + 4, l.lab, CL.mute, 12, 'end') + tx(530, y + 4, `${s3(l.E)} ${unit}`, CL.mute, 12, 'start'); last = y; } });
        (trans || []).forEach(([a, b, lab], i) => { const x = 330 + i * 60; s += ar(x, Y(list[a].E), x, Y(list[b].E), CL.amb, 2.5) + tx(x + 8, (Y(list[a].E) + Y(list[b].E)) / 2, lab, CL.amb, 12, 'start'); });
        return s;
    }
    const card = (lines) => rc(150, 70, 440, 40 + lines.length * 28, '#0b1220', CL.dim, 12) + lines.map((l, i) => tx(370, 100 + i * 28, l, i ? CL.mute : CL.ink, i ? 13 : 15, 'middle', i ? 'normal' : 'bold')).join('');
    const charge = (x, y, q, lab) => ci(x, y, 16, q > 0 ? '#7f1d1d' : '#1e3a8a', q > 0 ? CL.rose : CL.sky) + tx(x, y + 5, q > 0 ? '+' : '−', CL.ink, 16, 'middle', 'bold') + (lab ? tx(x, y + 36, lab, q > 0 ? CL.rose : CL.sky, 12) : '');
    const beaker = (x, y, w, hh, lab, liq = '#0c4a6e') => rc(x, y + 20, w, hh - 20, liq, CL.sky, 4) + ln(x, y, x, y + hh, CL.mute, 2.5) + ln(x + w, y, x + w, y + hh, CL.mute, 2.5) + ln(x, y + hh, x + w, y + hh, CL.mute, 2.5) + tx(x + w / 2, y + hh + 20, lab, CL.mute, 12);
    const bdot = (x, y) => ci(x, y, 7, 'none', CL.vio, 1.5) + dot2(x, y, 2, CL.vio);
    const bx = (x, y) => ln(x - 5, y - 5, x + 5, y + 5, CL.vio, 1.5) + ln(x - 5, y + 5, x + 5, y - 5, CL.vio, 1.5);
    const field = (x0, y0, w, hh, out) => { let s = ''; for (let x = x0 + 20; x < x0 + w; x += 45) for (let y = y0 + 20; y < y0 + hh; y += 45) s += out ? bdot(x, y) : bx(x, y); return s; };
    const lensV = (x, y, hh, conv = true) => conv ? `<path d="M${x},${y - hh} Q${x + 16},${y} ${x},${y + hh} Q${x - 16},${y} ${x},${y - hh}Z" fill="rgba(56,189,248,.18)" stroke="${CL.sky}" stroke-width="2"/>` : `<path d="M${x - 9},${y - hh} L${x + 9},${y - hh} Q${x},${y} ${x + 9},${y + hh} L${x - 9},${y + hh} Q${x},${y} ${x - 9},${y - hh}Z" fill="rgba(56,189,248,.18)" stroke="${CL.sky}" stroke-width="2"/>`;
    // thin lens ray diagram (s, f in cm, s' computed); mirror flag draws a concave/convex mirror instead
    function rays(s, fl, mirror) {
        const sp_ = 1 / (1 / fl - 1 / s), m = -sp_ / s, span = Math.max(s, Math.abs(sp_), Math.abs(fl)) * 1.15, sc = 300 / span, Lx = mirror ? 600 : 370, ax = 200, yo = 60;
        const X = (d) => mirror ? Lx - d * sc : Lx + d * sc; // object side negative for lens
        const ox = mirror ? X(s) : Lx - s * sc, ix = mirror ? Lx - sp_ * sc : Lx + sp_ * sc, iy = ax - m * yo;
        let g = ln(30, ax, 720, ax, CL.dim, 1.2, '6,4');
        g += mirror ? `<path d="M${Lx},${ax - 110} Q${Lx + (fl > 0 ? 30 : -30)},${ax} ${Lx},${ax + 110}" fill="none" stroke="${CL.sky}" stroke-width="3"/>` : lensV(Lx, ax, 110, fl > 0);
        g += ar(ox, ax, ox, ax - yo, CL.amb, 3) + tx(ox, ax + 18, 'object', CL.amb, 11);
        const F1 = mirror ? Lx - fl * sc : Lx - fl * sc, F2 = Lx + fl * sc;
        g += dot2(F1, ax, 4, CL.mute) + tx(F1, ax + 18, 'F', CL.mute, 11); if (!mirror) g += dot2(F2, ax, 4, CL.mute) + tx(F2, ax + 18, 'F′', CL.mute, 11);
        if (isFinite(ix) && Math.abs(ix - Lx) < 420) g += `<line x1="${ix}" y1="${ax}" x2="${ix}" y2="${iy}" stroke="${CL.rose}" stroke-width="3"${sp_ < 0 ? ' stroke-dasharray="5,4"' : ''}/>` + dot2(ix, iy, 4, CL.rose) + tx(ix, ax + (iy > ax ? -10 : 32), sp_ > 0 ? 'real image' : 'virtual image', CL.rose, 11);
        // ray 1: parallel then through focus; ray 2: through centre (lens) / via focal point (mirror)
        if (!mirror && isFinite(ix)) { g += ln(ox, ax - yo, Lx, ax - yo, CL.teal, 1.6) + ln(Lx, ax - yo, ix, iy, CL.teal, 1.6, sp_ < 0 ? '4,4' : '') + ln(ox, ax - yo, ix, iy, CL.grn, 1.6, sp_ < 0 ? '4,4' : ''); }
        if (mirror && isFinite(ix)) { g += ln(ox, ax - yo, Lx, ax - yo, CL.teal, 1.6) + ln(Lx, ax - yo, ix, iy, CL.teal, 1.6, sp_ < 0 ? '4,4' : ''); }
        return g;
    }
    const tidy = (v) => typeof v === 'string' ? v.replace(/\d+\.\d*?(?:0{5,}|9{5,})\d+/g, m => String(+(+m).toPrecision(10))) : Array.isArray(v) ? v.map(tidy) : v;
    const clean = (p) => { ['title', 'statement', 'givens', 'required', 'eqs', 'work', 'verify'].forEach(k => { p[k] = tidy(p[k]); }); return p; };
    const PG = (topics, make) => ({ topics, make: () => clean(make()), p2: true });
    const G2 = [];
    const add = (topics, make) => G2.push(PG(topics, make));

    /* ================= Ch 17 · temperature and heat ================= */
    const METALS = [['aluminum', 910], ['copper', 390], ['iron', 470], ['lead', 130], ['silver', 234]];
    add(['temp'], () => { const [mt, cm] = pr(METALS), mm = rnd(0.2, 0.8, 0.05), Tm = rnd(80, 200, 10), mw = rnd(0.3, 1.0, 0.05), Tw = rnd(10, 25, 1), cw = 4190;
        const Tf = (mm * cm * Tm + mw * cw * Tw) / (mm * cm + mw * cw), Qw = mw * cw * (Tf - Tw);
        return { badge: 'Ch 17 · calorimetry', title: `Hot ${mt} dropped into water`, statement: `A ${sp('amb', `${mm} kg ${mt}`)} block (c = ${cm} J/kg·K) at ${sp('rose', `${Tm}°C`)} is dropped into ${sp('teal', `${mw} kg of water`)} at ${Tw}°C in an insulated container of negligible heat capacity. Find the final temperature and the heat gained by the water.`,
            givens: [`m_m = ${mm} kg, c_m = ${cm} J/kg·K, T_m = ${Tm}°C`, `m_w = ${mw} kg, c_w = 4190 J/kg·K, T_w = ${Tw}°C`, 'insulated: ΣQ = 0'], required: ['T_f', 'Q_water'], eqs: ['Q = mcΔT', 'ΣQ = 0'],
            work: [`${mm}(${cm})(T − ${Tm}) + ${mw}(4190)(T − ${Tw}) = 0`, `T = [${fx(mm * cm, 1)}(${Tm}) + ${fx(mw * cw, 1)}(${Tw})] / (${fx(mm * cm, 1)} + ${fx(mw * cw, 1)}) = ${fx(Tf, 2)}°C`, `Q_w = ${mw}(4190)(${fx(Tf, 2)} − ${Tw}) = ${fx(Qw, 0)} J`],
            verify: `metal loses ${fx(mm * cm * (Tm - Tf), 0)} J = water gains ✓; T_f lies between ${Tw} and ${Tm}°C ✓`,
            inputs: [{ id: 'T', label: 'T_f', unit: '°C', ans: Tf }, { id: 'Q', label: 'Q_water', unit: 'J', ans: Qw }],
            draw: () => beaker(300, 120, 160, 160, `${mw} kg water, ${Tw}°C`) + rc(355, 170, 50, 40, '#78350f', CL.amb, 4) + tx(380, 195, mt.slice(0, 2), CL.ink, 12) + ar(380, 60, 380, 160, CL.rose, 3) + tx(395, 90, `${mm} kg at ${Tm}°C`, CL.rose, 12, 'start') };
    });
    add(['temp'], () => { const mi = rnd(0.05, 0.15, 0.01), Ti = -rnd(5, 20, 1), mw = rnd(0.4, 0.8, 0.05), Tw = rnd(40, 70, 5), ci_ = 2100, cw = 4190, Lf = 3.34e5;
        const Q1 = mi * ci_ * (0 - Ti) + mi * Lf, Tf = (mw * cw * Tw - Q1) / ((mw + mi) * cw);
        return { badge: 'Ch 17 · phase change', title: 'Ice cubes in warm water', statement: `${sp('sky', `${mi} kg of ice at ${Ti}°C`)} is added to ${sp('amb', `${mw} kg of water at ${Tw}°C`)} in an insulated cup. Find the heat the ice needs to warm to 0°C and melt completely, then the final temperature (all the ice melts). Use c_ice = 2100, c_water = 4190 J/kg·K, L_f = 3.34 × 10⁵ J/kg.`,
            givens: [`m_i = ${mi} kg at ${Ti}°C`, `m_w = ${mw} kg at ${Tw}°C`, 'c_ice = 2100, c_w = 4190 J/kg·K', 'L_f = 3.34 × 10⁵ J/kg'], required: ['Q to warm and melt the ice', 'T_f'], eqs: ['Q = mcΔT', 'Q = mL_f', 'ΣQ = 0'],
            work: [`warm ice: ${mi}(2100)(${-Ti}) = ${fx(mi * ci_ * -Ti, 0)} J; melt: ${mi}(3.34e5) = ${fx(mi * Lf, 0)} J`, `Q₁ = ${fx(Q1, 0)} J (water can give ${fx(mw * cw * Tw, 0)} J cooling to 0°C, so all melts)`, `${fx(Q1, 0)} + ${mi}(4190)(T − 0) + ${mw}(4190)(T − ${Tw}) = 0`, `T = (${fx(mw * cw * Tw, 0)} − ${fx(Q1, 0)}) / (${fx((mw + mi) * cw, 1)}) = ${fx(Tf, 2)}°C`],
            verify: `0 < T_f < ${Tw}°C ✓`,
            inputs: [{ id: 'Q', label: 'Q_ice (to 0°C, melted)', unit: 'J', ans: Q1 }, { id: 'T', label: 'T_f', unit: '°C', ans: Tf }],
            draw: () => { const pts = [[0, Ti], [mi * ci_ * -Ti, 0], [Q1, 0], [Q1 + mi * cw * Tf, Tf]]; return plot([{ pts, col: CL.sky }, { dot: [mi * ci_ * -Ti, 0, 'starts melting'] }, { dot: [Q1, 0, 'all melted'] }], { x0: 0, x1: Q1 * 1.35, y0: Ti * 1.3, y1: Math.max(Tf * 2, 10), xl: 'Q into ice (J)', yl: 'T (°C)' }); } };
    });
    const EXP = [['steel', 1.2e-5, 2.0e11], ['aluminum', 2.4e-5, 7.0e10], ['brass', 2.0e-5, 9.0e10], ['copper', 1.7e-5, 1.1e11]];
    add(['temp'], () => { const [mt, al, Y] = pr(EXP), L0 = rnd(5, 40, 1), dT = rnd(20, 60, 5), dL = al * L0 * dT, st = Y * al * dT;
        return { badge: 'Ch 17 · thermal expansion', title: `${mt[0].toUpperCase() + mt.slice(1)} rail in the sun`, statement: `A ${sp('teal', `${L0} m ${mt}`)} rail (α = ${s3(al)} K⁻¹, Y = ${s3(Y)} Pa) warms by ${sp('rose', `${dT} C°`)}. Find how much longer it gets if it is free, and the stress in it if its ends are clamped so it cannot expand.`,
            givens: [`L₀ = ${L0} m`, `ΔT = ${dT} K`, `α = ${s3(al)} K⁻¹`, `Y = ${s3(Y)} Pa`], required: ['ΔL (mm)', 'stress (MPa)'], eqs: ['ΔL = αL₀ΔT', 'F/A = YαΔT (compressive)'],
            work: [`ΔL = ${s3(al)}(${L0})(${dT}) = ${s3(dL)} m = ${fx(dL * 1000, 2)} mm`, `F/A = ${s3(Y)}(${s3(al)})(${dT}) = ${s3(st)} Pa = ${fx(st / 1e6, 1)} MPa`],
            verify: 'stress does not depend on the length ✓',
            inputs: [{ id: 'dL', label: 'ΔL', unit: 'mm', ans: dL * 1000 }, { id: 'st', label: 'stress', unit: 'MPa', ans: st / 1e6 }],
            draw: () => rc(120, 160, 460, 24, '#334155', CL.mute, 3) + rc(120, 220, 500, 24, '#7c2d12', CL.amb, 3) + tx(350, 150, `L₀ = ${L0} m at T₀`, CL.mute, 12) + tx(370, 270, `T₀ + ${dT} K`, CL.amb, 12) + ln(580, 200, 580, 260, CL.dim, 1.5, '4,3') + ln(620, 200, 620, 260, CL.dim, 1.5, '4,3') + tx(600, 196, 'ΔL', CL.rose, 13, 'middle', 'bold') };
    });
    const KS = [['brick', 0.6], ['concrete', 0.8], ['glass', 0.8], ['wood', 0.12]];
    add(['temp'], () => { const [m1, k1] = pr(KS.slice(0, 3)), k2 = 0.04, L1 = rnd(0.08, 0.2, 0.01), L2 = rnd(0.03, 0.1, 0.01), A = rnd(8, 20, 1), Th = 20, Tc = -rnd(5, 15, 1);
        const H = A * (Th - Tc) / (L1 / k1 + L2 / k2), Ti = Th - H * L1 / (k1 * A);
        return { badge: 'Ch 17 · conduction', title: 'Heat through an insulated wall', statement: `A wall of area ${sp('teal', `${A} m²`)} is ${L1 * 100} cm of ${m1} (k = ${k1} W/m·K) on the inside and ${L2 * 100} cm of foam insulation (k = 0.040 W/m·K) on the outside. Inside is ${Th}°C, outside ${Tc}°C. Find the steady heat current and the temperature at the ${m1}–foam interface.`,
            givens: [`A = ${A} m²`, `L₁ = ${L1} m, k₁ = ${k1}`, `L₂ = ${L2} m, k₂ = 0.040`, `T_H = ${Th}°C, T_C = ${Tc}°C`], required: ['H', 'T_interface'], eqs: ['H = A(T_H − T_C)/Σ(L/k)', 'H = k₁A(T_H − T)/L₁'],
            work: [`Σ L/k = ${L1}/${k1} + ${L2}/0.040 = ${fx(L1 / k1 + L2 / k2, 3)} m²·K/W`, `H = ${A}(${Th - Tc}) / ${fx(L1 / k1 + L2 / k2, 3)} = ${fx(H, 1)} W`, `T = ${Th} − H·L₁/(k₁A) = ${fx(Ti, 2)}°C`],
            verify: 'the same H flows through both layers; most of the drop is across the foam ✓',
            inputs: [{ id: 'H', label: 'H', unit: 'W', ans: H }, { id: 'Ti', label: 'T_interface', unit: '°C', ans: Ti }],
            draw: () => rc(220, 70, 150, 230, '#7c2d12', CL.amb, 2) + rc(370, 70, 110, 230, '#365314', CL.grn, 2) + tx(295, 190, m1, CL.ink, 13) + tx(425, 190, 'foam', CL.ink, 13) + tx(160, 190, `${Th}°C`, CL.rose, 14) + tx(540, 190, `${Tc}°C`, CL.sky, 14) + ar(240, 330, 470, 330, CL.amb, 3) + tx(355, 355, 'H', CL.amb, 13) + tx(370, 60, 'T = ?', CL.teal, 12) };
    });
    add(['temp'], () => { const r = rnd(0.05, 0.2, 0.01), T = rnd(400, 900, 50), Ts = 293, em = rnd(0.3, 0.9, 0.1), A = 4 * PI * r * r, Hn = A * em * sig * (T ** 4 - Ts ** 4);
        return { badge: 'Ch 17 · radiation', title: 'A hot sphere radiating', statement: `A sphere of radius ${sp('teal', `${r * 100} cm`)} with emissivity ${em} is held at ${sp('rose', `${T} K`)} in a room at ${Ts} K. Find its surface area and the net rate at which it loses energy by radiation.`,
            givens: [`r = ${r} m`, `e = ${em}`, `T = ${T} K, T_s = ${Ts} K`, 'σ = 5.67 × 10⁻⁸ W/m²·K⁴'], required: ['A', 'H_net'], eqs: ['A = 4πr²', 'H_net = Aeσ(T⁴ − T_s⁴)'],
            work: [`A = 4π(${r})² = ${fx(A, 4)} m²`, `H_net = ${fx(A, 4)}(${em})(5.67e-8)(${T}⁴ − ${Ts}⁴) = ${fx(Hn, 1)} W`],
            verify: 'temperatures in kelvin; T⁴ makes doubling T give ~16× the emission ✓',
            inputs: [{ id: 'A', label: 'A', unit: 'm²', ans: A, d: 4 }, { id: 'H', label: 'H_net', unit: 'W', ans: Hn }],
            draw: () => { let s = ci(370, 190, 70, '#7c2d12', CL.amb, 3); for (let i = 0; i < 8; i++) { const a = i * PI / 4; s += `<path d="M${370 + 85 * Math.cos(a)},${190 + 85 * Math.sin(a)} q6,-6 12,0 t12,0 t12,0" transform="rotate(${a * 180 / PI} ${370 + 85 * Math.cos(a)} ${190 + 85 * Math.sin(a)})" fill="none" stroke="${CL.rose}" stroke-width="2"/>`; } return s + tx(370, 195, `${T} K`, CL.ink, 14, 'middle', 'bold') + tx(370, 340, `room ${Ts} K`, CL.mute, 12); } };
    });

    /* ================= Ch 18 · ideal gases, kinetic theory ================= */
    const GASES = [['helium', 0.004, 'He'], ['nitrogen', 0.028, 'N₂'], ['oxygen', 0.032, 'O₂'], ['argon', 0.040, 'Ar'], ['carbon dioxide', 0.044, 'CO₂']];
    add(['gas'], () => { const [gn, M] = pr(GASES), V = rnd(5, 40, 1), T1 = rnd(270, 300, 1), p1 = rnd(1.5, 12, 0.5) * 1e5, T2 = rnd(320, 380, 5), n = p1 * V * 1e-3 / (R * T1), p2 = p1 * T2 / T1;
        return { badge: 'Ch 18 · ideal gas law', title: `A sealed tank of ${gn}`, statement: `A rigid ${sp('teal', `${V} L`)} tank holds ${gn} at ${sp('amb', `${s3(p1)} Pa`)} (absolute) and ${T1} K. Find the number of moles, the mass of gas, and the pressure after the tank warms to ${sp('rose', `${T2} K`)}.`,
            givens: [`V = ${V} L = ${s3(V * 1e-3)} m³`, `p₁ = ${s3(p1)} Pa, T₁ = ${T1} K`, `T₂ = ${T2} K`, `M = ${M * 1000} g/mol`], required: ['n', 'm', 'p₂'], eqs: ['pV = nRT', 'm = nM', 'p₁/T₁ = p₂/T₂ (V fixed)'],
            work: [`n = pV/RT = ${s3(p1)}(${s3(V * 1e-3)})/(8.314 × ${T1}) = ${fx(n, 3)} mol`, `m = ${fx(n, 3)}(${M}) = ${fx(n * M, 4)} kg`, `p₂ = ${s3(p1)}(${T2}/${T1}) = ${s3(p2)} Pa`],
            verify: 'p rises in proportion to T (kelvin) at fixed V and n ✓',
            inputs: [{ id: 'n', label: 'n', unit: 'mol', ans: n }, { id: 'm', label: 'm', unit: 'kg', ans: n * M, d: 4 }, { id: 'p2', label: 'p₂', unit: 'Pa', ans: p2 }],
            draw: () => rc(250, 90, 240, 180, '#0b1220', CL.mute, 30) + Array.from({ length: 22 }, () => dot2(270 + Math.random() * 200, 110 + Math.random() * 140, 3, CL.teal)).join('') + tx(370, 300, `${V} L of ${gn}`, CL.mute, 12) + tx(370, 75, `${T1} K → ${T2} K`, CL.rose, 13) };
    });
    add(['gas'], () => { const [gn, M, sym] = pr(GASES), T = rnd(200, 600, 10), K = 1.5 * kB * T, v = sq(3 * R * T / M);
        return { badge: 'Ch 18 · kinetic theory', title: `How fast are ${sym} molecules?`, statement: `For ${sp('teal', gn)} (M = ${M * 1000} g/mol) at ${sp('rose', `${T} K`)}, find the average translational kinetic energy per molecule and the rms speed.`,
            givens: [`T = ${T} K`, `M = ${M} kg/mol`, 'k = 1.381 × 10⁻²³ J/K, R = 8.314 J/mol·K'], required: ['K_avg', 'v_rms'], eqs: ['K_avg = (3/2)kT', 'v_rms = √(3RT/M)'],
            work: [`K_avg = 1.5(1.381e-23)(${T}) = ${s3(K)} J`, `v_rms = √(3 × 8.314 × ${T}/${M}) = ${fx(v, 0)} m/s`],
            verify: 'K_avg does not depend on the gas; lighter molecules move faster ✓',
            inputs: [{ id: 'K', label: 'K_avg', unit: 'J', ans: K }, { id: 'v', label: 'v_rms', unit: 'm/s', ans: v }],
            draw: () => { let s = rc(220, 80, 300, 200, '#0b1220', CL.mute, 10); for (let i = 0; i < 12; i++) { const x = 250 + Math.random() * 240, y = 100 + Math.random() * 160, a = Math.random() * 2 * PI; s += dot2(x, y, 5, CL.teal) + ar(x, y, x + 30 * Math.cos(a), y + 30 * Math.sin(a), CL.amb, 1.6); } return s + tx(370, 310, `${gn} at ${T} K`, CL.mute, 12); } };
    });
    add(['gas'], () => { const d = rnd(10, 40, 1), T1 = rnd(277, 285, 1), T2 = rnd(293, 300, 1), V1 = rnd(1, 4, 0.5), pa = 1.013e5, p1 = pa + 1000 * 9.8 * d, V2 = V1 * (p1 / pa) * (T2 / T1);
        return { badge: 'Ch 18 · combined gas law', title: 'A rising bubble', statement: `A diver releases a ${sp('teal', `${V1} cm³`)} air bubble at a depth of ${sp('amb', `${d} m`)} where the water is ${T1} K. It rises to the surface where the water is ${T2} K. Find the absolute pressure at depth and the bubble’s volume at the surface. Use ρ = 1000 kg/m³, p_atm = 1.013 × 10⁵ Pa.`,
            givens: [`V₁ = ${V1} cm³, depth ${d} m, T₁ = ${T1} K`, `T₂ = ${T2} K, p₂ = 1.013 × 10⁵ Pa`], required: ['p₁', 'V₂'], eqs: ['p = p_atm + ρgh', 'p₁V₁/T₁ = p₂V₂/T₂'],
            work: [`p₁ = 1.013e5 + 1000(9.8)(${d}) = ${s3(p1)} Pa`, `V₂ = V₁(p₁/p₂)(T₂/T₁) = ${V1}(${fx(p1 / pa, 3)})(${fx(T2 / T1, 4)}) = ${fx(V2, 2)} cm³`],
            verify: 'volume ratio can stay in cm³ because units cancel ✓',
            inputs: [{ id: 'p1', label: 'p₁', unit: 'Pa', ans: p1 }, { id: 'V2', label: 'V₂', unit: 'cm³', ans: V2 }],
            draw: () => rc(150, 60, 440, 280, '#082f49', '#0c4a6e', 4) + ln(150, 60, 590, 60, CL.sky, 3) + ci(370, 300, 8, 'rgba(255,255,255,.15)', CL.ink) + ci(370, 90, 18, 'rgba(255,255,255,.15)', CL.ink) + ar(400, 280, 400, 120, CL.teal, 2) + tx(420, 300, `depth ${d} m, ${T1} K`, CL.mute, 12, 'start') + tx(420, 95, `surface, ${T2} K`, CL.mute, 12, 'start') };
    });

    /* ================= Ch 19 · first law ================= */
    add(['law1'], () => { const mono = Math.random() < 0.5, Cv = mono ? 1.5 * R : 2.5 * R, n = rnd(1, 4, 0.5), T1 = rnd(250, 350, 10), dT = rnd(50, 200, 10), p = rnd(100, 300, 20) * 1e3;
        const W = n * R * dT, dU = n * Cv * dT, Q = dU + W, V1 = n * R * T1 / p, V2 = n * R * (T1 + dT) / p;
        return { badge: 'Ch 19 · isobaric', title: `Heating a ${mono ? 'monatomic' : 'diatomic'} gas at constant pressure`, statement: `${sp('teal', `${n} mol`)} of a ${mono ? 'monatomic' : 'diatomic'} ideal gas at ${sp('amb', `${p / 1000} kPa`)} is heated from ${T1} K to ${sp('rose', `${T1 + dT} K`)} at constant pressure. Find the work done by the gas, the change in internal energy and the heat added.`,
            givens: [`n = ${n} mol, ${mono ? 'C_V = 3R/2' : 'C_V = 5R/2'}`, `p = ${p / 1000} kPa`, `T₁ = ${T1} K → T₂ = ${T1 + dT} K`], required: ['W', 'ΔU', 'Q'], eqs: ['W = pΔV = nRΔT', 'ΔU = nC_VΔT', 'Q = ΔU + W'],
            work: [`W = nRΔT = ${n}(8.314)(${dT}) = ${fx(W, 0)} J`, `ΔU = ${n}(${fx(Cv, 2)})(${dT}) = ${fx(dU, 0)} J`, `Q = ${fx(dU, 0)} + ${fx(W, 0)} = ${fx(Q, 0)} J`],
            verify: `Q = nC_pΔT = ${n}(${fx(Cv + R, 2)})(${dT}) = ${fx(n * (Cv + R) * dT, 0)} J ✓`,
            inputs: [{ id: 'W', label: 'W', unit: 'J', ans: W }, { id: 'U', label: 'ΔU', unit: 'J', ans: dU }, { id: 'Q', label: 'Q', unit: 'J', ans: Q }],
            draw: () => pv([{ pts: [[V1 * 1e3, p / 1e3], [V2 * 1e3, p / 1e3]], arrow: [[V1 * 1e3, p / 1e3], [(V1 + V2) / 2 * 1e3, p / 1e3]] }, { pts: [[V1 * 1e3, 0], [V1 * 1e3, p / 1e3], [V2 * 1e3, p / 1e3], [V2 * 1e3, 0]], col: 'rgba(45,212,191,.35)' }], V2 * 1e3 * 1.3, p / 1e3 * 1.5, 'V (L)', 'p (kPa)', [[V1 * 1e3, p / 1e3, '1'], [V2 * 1e3, p / 1e3, '2']]) };
    });
    add(['law1'], () => { const n = rnd(0.5, 3, 0.5), T = rnd(280, 400, 10), r = pr([2, 3, 0.5, 4]), W = n * R * T * Math.log(r);
        return { badge: 'Ch 19 · isothermal', title: `Isothermal ${r > 1 ? 'expansion' : 'compression'}`, statement: `${sp('teal', `${n} mol`)} of ideal gas is ${r > 1 ? 'expanded' : 'compressed'} slowly at a constant ${sp('rose', `${T} K`)} until its volume is ${r > 1 ? r + ' times' : 'half'} the starting volume. Find ΔU, the work done by the gas and the heat added (negative if removed).`,
            givens: [`n = ${n} mol, T = ${T} K`, `V₂/V₁ = ${r}`], required: ['ΔU', 'W', 'Q'], eqs: ['ΔU = 0 (ideal gas, T fixed)', 'W = nRT ln(V₂/V₁)', 'Q = W'],
            work: ['ΔU = nC_VΔT = 0', `W = ${n}(8.314)(${T}) ln(${r}) = ${fx(W, 0)} J`, `Q = ΔU + W = ${fx(W, 0)} J`],
            verify: r > 1 ? 'expanding gas does positive work, so heat must flow in ✓' : 'compressed gas: W < 0, heat flows out ✓',
            inputs: [{ id: 'U', label: 'ΔU', unit: 'J', ans: 0, abs: 1 }, { id: 'W', label: 'W', unit: 'J', ans: W }, { id: 'Q', label: 'Q', unit: 'J', ans: W }],
            draw: () => { const V1 = 1, V2 = r; const hi = Math.max(V1, V2); return pv([{ pts: fpts(V => 1 / V * 100, Math.min(V1, V2), hi), arrow: [[V1, 100 / V1], [V1 + (V2 - V1) * 0.5, 100 / (V1 + (V2 - V1) * 0.5)]] }], hi * 1.25, 100 / Math.min(V1, V2) * 1.3, 'V (× V₁)', 'p (% of p₁)', [[V1, 100, '1'], [V2, 100 / V2, '2']]); } };
    });
    add(['law1'], () => { const mono = Math.random() < 0.5, g = mono ? 5 / 3 : 7 / 5, Cv = mono ? 1.5 * R : 2.5 * R, n = rnd(0.5, 2, 0.25), T1 = rnd(280, 320, 5), p1 = 1.0e5, r = pr([2, 3, 4, 5]);
        const T2 = T1 * Math.pow(r, g - 1), p2 = p1 * Math.pow(r, g), W = n * Cv * (T1 - T2);
        return { badge: 'Ch 19 · adiabatic', title: 'Fast compression with no heat flow', statement: `${sp('teal', `${n} mol`)} of a ${mono ? 'monatomic' : 'diatomic'} ideal gas at ${T1} K and 1.00 × 10⁵ Pa is compressed adiabatically to ${sp('amb', `1/${r}`)} of its volume. Find the final temperature, the final pressure and the work done by the gas.`,
            givens: [`n = ${n} mol, γ = ${mono ? '5/3' : '7/5'}`, `T₁ = ${T1} K, p₁ = 1.00 × 10⁵ Pa`, `V₁/V₂ = ${r}`], required: ['T₂', 'p₂', 'W'], eqs: ['TV^(γ−1) = const', 'pV^γ = const', 'W = nC_V(T₁ − T₂)'],
            work: [`T₂ = ${T1}(${r})^${fx(g - 1, 3)} = ${fx(T2, 1)} K`, `p₂ = 1.00e5(${r})^${fx(g, 3)} = ${s3(p2)} Pa`, `W = ${n}(${fx(Cv, 2)})(${T1} − ${fx(T2, 1)}) = ${fx(W, 0)} J`],
            verify: 'W < 0: work is done ON the gas, and with Q = 0 it all becomes internal energy ✓',
            inputs: [{ id: 'T', label: 'T₂', unit: 'K', ans: T2 }, { id: 'p', label: 'p₂', unit: 'Pa', ans: p2 }, { id: 'W', label: 'W', unit: 'J', ans: W }],
            draw: () => pv([{ pts: fpts(V => 100 * Math.pow(r / V, g), 1, r), col: CL.rose }, { pts: fpts(V => 100 * r / V, 1, r), col: CL.dim, w: 1.5 }], r * 1.2, 100 * Math.pow(r, g) * 1.15, 'V (× V₂)', 'p (kPa)', [[r, 100, '1'], [1, 100 * Math.pow(r, g), '2']]) + tx(600, 335, 'adiabat (red) is steeper than the isotherm (grey)', CL.mute, 12, 'end') };
    });
    add(['law1'], () => { const pa = rnd(100, 200, 20), pb = pa + rnd(100, 300, 50), Va = rnd(1, 3, 0.5), Vb = Va + rnd(2, 5, 1), W = (pb - pa) * (Vb - Va);
        return { badge: 'Ch 19 · cycle', title: 'A rectangular cycle on a pV diagram', statement: `A gas goes around the rectangle ${sp('teal', `(${Va} L, ${pa} kPa) → (${Va} L, ${pb} kPa) → (${Vb} L, ${pb} kPa) → (${Vb} L, ${pa} kPa)`)} and back. Find the net work done by the gas per cycle, the net heat added per cycle, and the work done during the high-pressure expansion alone.`,
            givens: [`p: ${pa} and ${pb} kPa`, `V: ${Va} and ${Vb} L`, '1 kPa·L = 1 J'], required: ['W_net', 'Q_net', 'W (top leg)'], eqs: ['W = area enclosed (clockwise > 0)', 'cycle: ΔU = 0 → Q = W', 'W_top = p_high ΔV'],
            work: [`W_net = (${pb} − ${pa})(${Vb} − ${Va}) kPa·L = ${W} J`, `Q_net = W_net = ${W} J`, `W_top = ${pb}(${Vb - Va}) = ${pb * (Vb - Va)} J`],
            verify: 'clockwise cycle → positive net work, an engine ✓',
            inputs: [{ id: 'W', label: 'W_net', unit: 'J', ans: W }, { id: 'Q', label: 'Q_net', unit: 'J', ans: W }, { id: 'Wt', label: 'W_top', unit: 'J', ans: pb * (Vb - Va) }],
            draw: () => pv([{ pts: [[Va, pa], [Va, pb], [Vb, pb], [Vb, pa], [Va, pa]], arrow: [[Va, pb], [(Va + Vb) / 2, pb]] }], Vb * 1.3, pb * 1.3, 'V (L)', 'p (kPa)', [[Va, pa, 'a'], [Va, pb, 'b'], [Vb, pb, 'c'], [Vb, pa, 'd']]) };
    });

    /* ================= Ch 20 · second law ================= */
    add(['law2'], () => { const TH = rnd(450, 900, 50), TC = rnd(280, 350, 10), QH = rnd(1000, 6000, 500), e = rnd(0.15, 0.6 * (1 - TC / TH), 0.01), W = e * QH, QC = QH - W, ec = 1 - TC / TH;
        return { badge: 'Ch 20 · heat engine', title: 'Real engine against the Carnot limit', statement: `An engine takes in ${sp('rose', `${QH} J`)} per cycle from a reservoir at ${TH} K and has efficiency ${sp('amb', `${fx(e * 100, 0)}%`)}. The cold reservoir is at ${TC} K. Find the work per cycle, the heat rejected per cycle and the Carnot efficiency for these temperatures (as a percent).`,
            givens: [`Q_H = ${QH} J`, `e = ${fx(e, 2)}`, `T_H = ${TH} K, T_C = ${TC} K`], required: ['W', '|Q_C|', 'e_Carnot (%)'], eqs: ['W = eQ_H', '|Q_C| = Q_H − W', 'e_C = 1 − T_C/T_H'],
            work: [`W = ${fx(e, 2)}(${QH}) = ${fx(W, 0)} J`, `|Q_C| = ${QH} − ${fx(W, 0)} = ${fx(QC, 0)} J`, `e_C = 1 − ${TC}/${TH} = ${fx(ec * 100, 1)}%`],
            verify: 'real e is below the Carnot limit ✓',
            inputs: [{ id: 'W', label: 'W', unit: 'J', ans: W }, { id: 'QC', label: '|Q_C|', unit: 'J', ans: QC }, { id: 'ec', label: 'e_Carnot', unit: '%', ans: ec * 100 }],
            draw: () => rc(260, 40, 220, 50, '#7f1d1d', CL.rose) + tx(370, 70, `hot reservoir ${TH} K`, CL.ink, 13) + ci(370, 185, 45, '#0b1220', CL.teal) + tx(370, 190, 'engine', CL.teal, 13) + rc(260, 280, 220, 50, '#1e3a8a', CL.sky) + tx(370, 310, `cold reservoir ${TC} K`, CL.ink, 13) + ar(370, 92, 370, 138, CL.rose, 4) + tx(380, 120, 'Q_H', CL.rose, 13, 'start') + ar(370, 232, 370, 276, CL.sky, 3) + tx(380, 260, '|Q_C|', CL.sky, 13, 'start') + ar(417, 185, 520, 185, CL.amb, 3) + tx(528, 190, 'W', CL.amb, 14, 'start', 'bold') };
    });
    add(['law2'], () => { const TC = rnd(250, 275, 1), TH = rnd(295, 310, 1), K = rnd(2.0, 5.0, 0.1), P = rnd(100, 400, 25), QC = K * P, QH = QC + P, Kc = TC / (TH - TC);
        return { badge: 'Ch 20 · refrigerator', title: 'Freezer performance', statement: `A freezer with coefficient of performance ${sp('teal', `K = ${K}`)} draws ${sp('amb', `${P} W`)} of electrical power. Its inside is at ${TC} K and the kitchen at ${TH} K. Find the rate heat is removed from the inside, the rate heat goes into the kitchen, and the Carnot (best possible) K.`,
            givens: [`K = ${K}`, `P = ${P} W`, `T_C = ${TC} K, T_H = ${TH} K`], required: ['|Q_C|/t', '|Q_H|/t', 'K_Carnot'], eqs: ['K = |Q_C|/|W|', '|Q_H| = |Q_C| + |W|', 'K_C = T_C/(T_H − T_C)'],
            work: [`|Q_C|/t = ${K}(${P}) = ${fx(QC, 0)} W`, `|Q_H|/t = ${fx(QC, 0)} + ${P} = ${fx(QH, 0)} W`, `K_C = ${TC}/(${TH} − ${TC}) = ${fx(Kc, 2)}`],
            verify: 'the kitchen gets more heat than the freezer loses ✓',
            inputs: [{ id: 'QC', label: '|Q_C|/t', unit: 'W', ans: QC }, { id: 'QH', label: '|Q_H|/t', unit: 'W', ans: QH }, { id: 'Kc', label: 'K_Carnot', unit: '', ans: Kc }],
            draw: () => rc(260, 40, 220, 50, '#7f1d1d', CL.rose) + tx(370, 70, `kitchen ${TH} K`, CL.ink, 13) + ci(370, 185, 45, '#0b1220', CL.teal) + tx(370, 190, 'fridge', CL.teal, 13) + rc(260, 280, 220, 50, '#1e3a8a', CL.sky) + tx(370, 310, `inside ${TC} K`, CL.ink, 13) + ar(370, 138, 370, 92, CL.rose, 4) + tx(380, 120, '|Q_H|', CL.rose, 13, 'start') + ar(370, 276, 370, 232, CL.sky, 3) + tx(380, 260, '|Q_C|', CL.sky, 13, 'start') + ar(520, 185, 417, 185, CL.amb, 3) + tx(528, 190, 'W', CL.amb, 14, 'start', 'bold') };
    });
    add(['law2'], () => { const m = rnd(0.1, 1.0, 0.05), Lf = 3.34e5, dS = m * Lf / 273.15, Tw = rnd(20, 40, 5) + 273.15, dSw = -m * Lf / Tw;
        return { badge: 'Ch 20 · entropy', title: 'Entropy of melting ice', statement: `${sp('sky', `${m} kg of ice`)} at 0°C melts into water at 0°C, the heat coming from a large lake at ${sp('rose', `${fx(Tw - 273.15, 0)}°C`)}. Find the entropy change of the ice, of the lake (its temperature barely changes) and of the two together.`,
            givens: [`m = ${m} kg`, 'L_f = 3.34 × 10⁵ J/kg', `T_ice = 273.15 K, T_lake = ${fx(Tw, 2)} K`], required: ['ΔS_ice', 'ΔS_lake', 'ΔS_total'], eqs: ['ΔS = Q/T (constant T)'],
            work: [`Q = mL_f = ${fx(m * Lf, 0)} J`, `ΔS_ice = ${fx(m * Lf, 0)}/273.15 = ${fx(dS, 1)} J/K`, `ΔS_lake = −${fx(m * Lf, 0)}/${fx(Tw, 2)} = ${fx(dSw, 1)} J/K`, `ΔS_total = ${fx(dS + dSw, 1)} J/K`],
            verify: 'total entropy increases: heat flowed from hot to cold irreversibly ✓',
            inputs: [{ id: 'i', label: 'ΔS_ice', unit: 'J/K', ans: dS }, { id: 'l', label: 'ΔS_lake', unit: 'J/K', ans: dSw }, { id: 't', label: 'ΔS_total', unit: 'J/K', ans: dS + dSw }],
            draw: () => rc(120, 200, 500, 110, '#082f49', '#0c4a6e', 8) + tx(370, 290, `lake ${fx(Tw - 273.15, 0)}°C`, CL.sky, 13) + rc(330, 140, 80, 60, 'rgba(186,230,253,.25)', CL.ink, 6) + tx(370, 175, 'ice', CL.ink, 13) + ar(470, 250, 415, 190, CL.rose, 3) + tx(480, 245, 'Q', CL.rose, 13, 'start') };
    });
    add(['law2'], () => { const r = rnd(6, 11, 0.5), g = 1.4, e = 1 - 1 / Math.pow(r, g - 1), QH = rnd(500, 2000, 100);
        return { badge: 'Ch 20 · Otto cycle', title: 'Gasoline engine efficiency', statement: `An idealized Otto-cycle engine has compression ratio ${sp('amb', `r = ${r}`)} and uses air (γ = 1.40). Find its efficiency as a percent and the work it does from ${sp('rose', `${QH} J`)} of heat input.`,
            givens: [`r = ${r}`, 'γ = 1.40', `Q_H = ${QH} J`], required: ['e (%)', 'W'], eqs: ['e = 1 − 1/r^(γ−1)', 'W = eQ_H'],
            work: [`e = 1 − 1/${r}^0.40 = ${fx(e * 100, 1)}%`, `W = ${fx(e, 3)}(${QH}) = ${fx(e * QH, 0)} J`],
            verify: 'higher compression ratio → higher efficiency ✓',
            inputs: [{ id: 'e', label: 'e', unit: '%', ans: e * 100 }, { id: 'W', label: 'W', unit: 'J', ans: e * QH }],
            draw: () => { const a = (V) => 100 * Math.pow(r / V, g); return pv([{ pts: fpts(V => a(V) * 0.25, 1, r), col: CL.sky }, { pts: [[1, a(1) * 0.25], [1, a(1) * 0.65]], col: CL.rose }, { pts: fpts(V => a(V) * 0.65, 1, r), col: CL.amb }, { pts: [[r, a(r) * 0.65], [r, a(r) * 0.25]], col: CL.teal }], r * 1.2, a(1) * 0.75, 'V (× V_min)', 'p', []) + tx(560, 90, 'compression, ignition,', CL.mute, 12, 'end') + tx(560, 108, 'power stroke, exhaust', CL.mute, 12, 'end'); } };
    });

    /* ================= Ch 23 · potential (with Ch 21 background) ================= */
    add(['epot'], () => { const q1 = pr([2, 3, 4, 5]) * 1e-9, q2 = -pr([1, 2, 3, 4]) * 1e-9, d = rnd(0.1, 0.4, 0.05), x = rnd(0.2, 0.8, 0.1) * d, y = rnd(0.05, 0.2, 0.05);
        const r1 = Math.hypot(x, y), r2 = Math.hypot(d - x, y), V = ke * (q1 / r1 + q2 / r2), q0 = 1e-9 * pr([1, 2, 5]), W = q0 * V;
        return { badge: 'Ch 23 · potential of point charges', title: 'Potential near two charges', statement: `Charge ${sp('rose', `q₁ = +${q1 * 1e9} nC`)} is at the origin and ${sp('sky', `q₂ = ${q2 * 1e9} nC`)} is at x = ${d} m. Point P is at (${fx(x, 3)} m, ${y} m). Find the potential at P (zero at infinity) and the work an external agent must do to bring a ${q0 * 1e9} nC charge slowly from infinity to P.`,
            givens: [`q₁ = ${q1 * 1e9} nC at (0, 0)`, `q₂ = ${q2 * 1e9} nC at (${d}, 0)`, `P = (${fx(x, 3)}, ${y}) m`, 'k = 8.99 × 10⁹ N·m²/C²'], required: ['V_P', 'W_ext'], eqs: ['V = Σ kqᵢ/rᵢ', 'W_ext = q₀V_P'],
            work: [`r₁ = ${fx(r1, 4)} m, r₂ = ${fx(r2, 4)} m`, `V = 8.99e9(${s3(q1)}/${fx(r1, 4)} + (${s3(q2)})/${fx(r2, 4)}) = ${fx(V, 1)} V`, `W_ext = ${s3(q0)}(${fx(V, 1)}) = ${s3(W)} J`],
            verify: 'scalars add with sign; no components needed ✓',
            inputs: [{ id: 'V', label: 'V_P', unit: 'V', ans: V }, { id: 'W', label: 'W_ext', unit: 'J', ans: W }],
            draw: () => { const sc = 420 / d, X = (u) => 160 + u * sc, Y = (v) => 260 - v * sc; return ln(100, 260, 660, 260, CL.dim, 1.2, '5,4') + charge(X(0), Y(0), 1, 'q₁') + charge(X(d), Y(0), -1, 'q₂') + dot2(X(x), Y(y), 5, CL.amb) + tx(X(x), Y(y) - 12, 'P', CL.amb, 13, 'middle', 'bold') + ln(X(0), Y(0), X(x), Y(y), CL.mute, 1.4, '4,3') + ln(X(d), Y(0), X(x), Y(y), CL.mute, 1.4, '4,3') + tx((X(0) + X(x)) / 2 - 10, (Y(0) + Y(y)) / 2 - 6, 'r₁', CL.mute, 12, 'end') + tx((X(d) + X(x)) / 2 + 10, (Y(0) + Y(y)) / 2 - 6, 'r₂', CL.mute, 12, 'start'); } };
    });
    add(['epot'], () => { const e_ = Math.random() < 0.6, m = e_ ? me : mp, dV = e_ ? rnd(50, 2000, 50) : rnd(500, 20000, 500), K = qe * dV, v = sq(2 * K / m);
        return { badge: 'Ch 23 · energy conservation', title: `${e_ ? 'Electron' : 'Proton'} accelerated from rest`, statement: `${e_ ? 'An electron' : 'A proton'} starts from rest and is accelerated through a potential difference of ${sp('amb', `${dV} V`)}${e_ ? ' (toward higher potential)' : ' (toward lower potential)'}. Find the kinetic energy gained in joules and in eV, and its final speed.`,
            givens: [`|ΔV| = ${dV} V`, `m = ${e_ ? '9.11 × 10⁻³¹' : '1.67 × 10⁻²⁷'} kg`, 'e = 1.602 × 10⁻¹⁹ C'], required: ['K (J)', 'K (eV)', 'v'], eqs: ['ΔK = −qΔV', 'K = ½mv²'],
            work: [`K = e|ΔV| = 1.602e-19(${dV}) = ${s3(K)} J = ${dV} eV`, `v = √(2K/m) = ${s3(v)} m/s`],
            verify: `v/c = ${fx(v / c, 3)} ${v / c < 0.1 ? '< 0.1, nonrelativistic is fine ✓' : '(nearing relativistic; classical estimate)'}`,
            inputs: [{ id: 'K', label: 'K', unit: 'J', ans: K }, { id: 'Ke', label: 'K', unit: 'eV', ans: dV }, { id: 'v', label: 'v', unit: 'm/s', ans: v }],
            draw: () => rc(200, 70, 14, 230, '#334155', e_ ? CL.sky : CL.rose, 2) + rc(526, 70, 14, 230, '#334155', e_ ? CL.rose : CL.sky, 2) + tx(207, 60, e_ ? '−' : '+', CL.ink, 18) + tx(533, 60, e_ ? '+' : '−', CL.ink, 18) + charge(250, 185, e_ ? -1 : 1) + ar(275, 185, 480, 185, CL.amb, 3) + tx(370, 330, `ΔV = ${dV} V across the gap`, CL.mute, 12) };
    });
    add(['epot'], () => { const V = rnd(100, 1000, 50), d = rnd(0.5, 5, 0.5) * 1e-2, E = V / d, q = 1.602e-19, F = q * E, frac = rnd(0.25, 0.75, 0.25);
        return { badge: 'Ch 23 · uniform field', title: 'Between two parallel plates', statement: `Two large parallel plates ${sp('teal', `${d * 100} cm`)} apart are held at a potential difference of ${sp('amb', `${V} V`)}. Find the field between them, the force on a proton there, and the work the field does on the proton as it moves ${frac * 100}% of the way from the positive plate toward the negative one.`,
            givens: [`V = ${V} V`, `d = ${d} m`, `e = 1.602 × 10⁻¹⁹ C`, `distance moved = ${frac}d`], required: ['E', 'F', 'W_field'], eqs: ['E = V/d', 'F = qE', 'W = qEΔx = qΔV drop'],
            work: [`E = ${V}/${d} = ${s3(E)} V/m`, `F = 1.602e-19(${s3(E)}) = ${s3(F)} N`, `W = F(${frac}d) = ${s3(F * frac * d)} J`],
            verify: `W = q(${frac}V) = 1.602e-19(${frac * V}) ✓`,
            inputs: [{ id: 'E', label: 'E', unit: 'V/m', ans: E }, { id: 'F', label: 'F', unit: 'N', ans: F }, { id: 'W', label: 'W_field', unit: 'J', ans: F * frac * d }],
            draw: () => { let s = rc(200, 70, 14, 230, '#334155', CL.rose, 2) + rc(526, 70, 14, 230, '#334155', CL.sky, 2) + tx(207, 60, '+', CL.ink, 18) + tx(533, 60, '−', CL.ink, 18); for (let y = 100; y <= 270; y += 42) s += ar(225, y, 515, y, 'rgba(245,158,11,.55)', 1.6); return s + charge(260, 185, 1) + tx(370, 330, `d = ${d * 100} cm, E points + → −`, CL.mute, 12); } };
    });
    add(['epot'], () => { const q1 = pr([2, 4, 5, 6]) * 1e-6, q2 = pr([-3, -2, 3, 8]) * 1e-6, r = rnd(0.1, 0.5, 0.05), F = ke * Math.abs(q1 * q2) / (r * r), U = ke * q1 * q2 / r;
        return { badge: 'Ch 21–23 · force and energy', title: 'Two point charges', statement: `Point charges ${sp('rose', `${q1 * 1e6} μC`)} and ${sp(q2 > 0 ? 'rose' : 'sky', `${q2 * 1e6} μC`)} are ${sp('teal', `${r * 100} cm`)} apart. Find the size of the force between them and the electric potential energy of the pair (zero at infinite separation).`,
            givens: [`q₁ = ${q1 * 1e6} μC, q₂ = ${q2 * 1e6} μC`, `r = ${r} m`, 'k = 8.99 × 10⁹'], required: ['|F|', 'U'], eqs: ['F = k|q₁q₂|/r²', 'U = kq₁q₂/r'],
            work: [`|F| = 8.99e9(${s3(Math.abs(q1 * q2))})/${r}² = ${fx(F, 3)} N (${q2 > 0 ? 'repulsive' : 'attractive'})`, `U = 8.99e9(${s3(q1 * q2)})/${r} = ${fx(U, 4)} J`],
            verify: q2 > 0 ? 'like charges: U > 0, they would fly apart ✓' : 'opposite charges: U < 0, bound ✓',
            inputs: [{ id: 'F', label: '|F|', unit: 'N', ans: F }, { id: 'U', label: 'U', unit: 'J', ans: U, d: 4 }],
            draw: () => charge(230, 185, 1, `${q1 * 1e6} μC`) + charge(510, 185, q2, `${q2 * 1e6} μC`) + ln(250, 230, 490, 230, CL.mute, 1.5) + tx(370, 250, `r = ${r * 100} cm`, CL.mute, 12) + (q2 > 0 ? ar(205, 185, 140, 185, CL.amb) + ar(535, 185, 600, 185, CL.amb) : ar(250, 185, 310, 185, CL.amb) + ar(490, 185, 430, 185, CL.amb)) };
    });

    /* ================= Ch 24 · capacitance ================= */
    add(['cap'], () => { const A = rnd(50, 400, 10) * 1e-4, d = rnd(0.5, 3, 0.5) * 1e-3, V = rnd(6, 120, 6), C = e0 * A / d, Q = C * V, U = 0.5 * C * V * V;
        return { badge: 'Ch 24 · parallel plates', title: 'An air-filled parallel-plate capacitor', statement: `Square plates of area ${sp('teal', `${fx(A * 1e4, 0)} cm²`)} are ${sp('amb', `${d * 1000} mm`)} apart in air and connected to a ${V} V battery. Find the capacitance, the charge on each plate, the stored energy and the field between the plates.`,
            givens: [`A = ${s3(A)} m²`, `d = ${d} m`, `V = ${V} V`, 'ε₀ = 8.854 × 10⁻¹² F/m'], required: ['C (pF)', 'Q (nC)', 'U (nJ)', 'E'], eqs: ['C = ε₀A/d', 'Q = CV', 'U = ½CV²', 'E = V/d'],
            work: [`C = 8.854e-12(${s3(A)})/${d} = ${s3(C)} F = ${fx(C * 1e12, 1)} pF`, `Q = CV = ${fx(Q * 1e9, 2)} nC`, `U = ½CV² = ${fx(U * 1e9, 1)} nJ`, `E = ${V}/${d} = ${s3(V / d)} V/m`],
            verify: 'U = ½QV gives the same value ✓',
            inputs: [{ id: 'C', label: 'C', unit: 'pF', ans: C * 1e12 }, { id: 'Q', label: 'Q', unit: 'nC', ans: Q * 1e9 }, { id: 'U', label: 'U', unit: 'nJ', ans: U * 1e9 }, { id: 'E', label: 'E', unit: 'V/m', ans: V / d }],
            draw: () => rc(250, 100, 240, 14, '#7f1d1d', CL.rose, 2) + rc(250, 230, 240, 14, '#1e3a8a', CL.sky, 2) + Array.from({ length: 6 }, (_, i) => ar(275 + i * 38, 120, 275 + i * 38, 224, 'rgba(245,158,11,.6)', 1.6)).join('') + tx(370, 90, '+Q', CL.rose, 13) + tx(370, 268, '−Q', CL.sky, 13) + tx(510, 176, `d = ${d * 1000} mm`, CL.mute, 12, 'start') };
    });
    add(['cap'], () => { const C1 = pr([2, 3, 4, 6]), C2 = pr([1, 2, 3, 4]), C3 = pr([2, 4, 5, 6]), V = pr([6, 9, 12, 24]), Cp = C2 + C3, Ce = C1 * Cp / (C1 + Cp), Q = Ce * V, V1 = Q / C1, Vp = Q / Cp;
        return { badge: 'Ch 24 · network', title: 'Series–parallel capacitors', statement: `${sp('sky', `C₁ = ${C1} μF`)} is in series with the parallel pair ${sp('sky', `C₂ = ${C2} μF`)} and ${sp('sky', `C₃ = ${C3} μF`)}, across a ${sp('teal', `${V} V`)} battery. Find the equivalent capacitance, the charge on C₁, the voltage across C₁ and the charge on C₃.`,
            givens: [`C₁ = ${C1} μF, C₂ = ${C2} μF, C₃ = ${C3} μF`, `V = ${V} V`], required: ['C_eq', 'Q₁', 'V₁', 'Q₃'], eqs: ['C_par = C₂ + C₃', '1/C_eq = 1/C₁ + 1/C_par', 'Q = CV'],
            work: [`C₂₃ = ${C2} + ${C3} = ${Cp} μF`, `C_eq = (${C1})(${Cp})/(${C1} + ${Cp}) = ${fx(Ce, 3)} μF`, `Q₁ = ${fx(Ce, 3)}(${V}) = ${fx(Q, 2)} μC; V₁ = Q₁/C₁ = ${fx(V1, 2)} V`, `V₂₃ = ${V} − ${fx(V1, 2)} = ${fx(Vp, 2)} V; Q₃ = ${C3}(${fx(Vp, 2)}) = ${fx(C3 * Vp, 2)} μC`],
            verify: `Q₂ + Q₃ = ${fx(C2 * Vp, 2)} + ${fx(C3 * Vp, 2)} = Q₁ ✓`,
            inputs: [{ id: 'Ce', label: 'C_eq', unit: 'μF', ans: Ce }, { id: 'Q1', label: 'Q₁', unit: 'μC', ans: Q }, { id: 'V1', label: 'V₁', unit: 'V', ans: V1 }, { id: 'Q3', label: 'Q₃', unit: 'μC', ans: C3 * Vp }],
            draw: () => batV(150, 100, 180, `${V} V`) + ln(150, 100, 260, 100) + capH(260, 100, 100, `C₁ ${C1} μF`) + ln(360, 100, 480, 100) + ln(480, 100, 480, 140) + ln(560, 100, 480, 100) + ln(480, 100, 600, 100) + ln(420, 140, 600, 140) + capV(420, 140, 100, `C₂ ${C2}`) + capV(600, 140, 100, `C₃ ${C3}`) + ln(420, 240, 600, 240) + ln(510, 240, 510, 280) + ln(150, 280, 510, 280) + ln(480, 100, 480, 140) };
    });
    add(['cap'], () => { const C0 = pr([2, 5, 10, 20]), K = pr([2.1, 3.0, 3.7, 4.5, 5.6]), V0 = pr([12, 24, 50, 100]), batt = Math.random() < 0.5, Q0 = C0 * V0, C = K * C0;
        const Q = batt ? C * V0 : Q0, V = batt ? V0 : Q0 / C, U0 = 0.5 * C0 * V0 * V0, U = 0.5 * C * V * V;
        return { badge: 'Ch 24 · dielectric', title: `Inserting a dielectric ${batt ? '(battery connected)' : '(battery removed)'}`, statement: `A ${sp('sky', `${C0} μF`)} capacitor is charged to ${sp('teal', `${V0} V`)}. ${batt ? 'With the battery still connected' : 'The battery is disconnected, and then'} a slab with ${sp('amb', `K = ${K}`)} is slid in to fill the gap. Find the new capacitance, charge, voltage and stored energy.`,
            givens: [`C₀ = ${C0} μF, V₀ = ${V0} V`, `K = ${K}`, batt ? 'V held fixed by the battery' : 'Q held fixed (isolated)'], required: ['C', 'Q', 'V', 'U'], eqs: ['C = KC₀', 'Q = CV', 'U = ½CV²'],
            work: [`C = ${K}(${C0}) = ${fx(C, 2)} μF`, batt ? `V = ${V0} V (battery), Q = ${fx(C, 2)}(${V0}) = ${fx(Q, 1)} μC` : `Q = Q₀ = ${C0}(${V0}) = ${Q0} μC, V = Q/C = ${fx(V, 2)} V`, `U = ½(${fx(C, 2)} μF)(${fx(V, 2)})² = ${fx(U, 1)} μJ (was ${fx(U0, 1)} μJ)`],
            verify: batt ? 'battery connected: U goes up by K ✓' : 'isolated: U drops by 1/K, the slab is pulled in ✓',
            inputs: [{ id: 'C', label: 'C', unit: 'μF', ans: C }, { id: 'Q', label: 'Q', unit: 'μC', ans: Q }, { id: 'V', label: 'V', unit: 'V', ans: V }, { id: 'U', label: 'U', unit: 'μJ', ans: U }],
            draw: () => rc(250, 100, 240, 14, '#7f1d1d', CL.rose, 2) + rc(250, 230, 240, 14, '#1e3a8a', CL.sky, 2) + rc(250, 124, 170, 96, 'rgba(192,132,252,.25)', CL.vio, 4) + ar(520, 172, 430, 172, CL.vio, 2.5) + tx(335, 176, `K = ${K}`, CL.vio, 13) + tx(370, 300, batt ? 'battery stays connected: V fixed' : 'isolated: Q fixed', CL.mute, 12) };
    });

    /* ================= Ch 27.1–5 · magnetic force on charges ================= */
    add(['bfield'], () => { const p_ = Math.random() < 0.5, m = p_ ? mp : me, v = p_ ? rnd(1, 9, 0.5) * 1e6 : rnd(1, 9, 0.5) * 1e6, B = p_ ? rnd(0.1, 1.0, 0.05) : rnd(1, 10, 0.5) * 1e-3, F = qe * v * B, r = m * v / (qe * B), T = 2 * PI * m / (qe * B);
        return { badge: 'Ch 27 · circular motion', title: `${p_ ? 'Proton' : 'Electron'} circling in a magnetic field`, statement: `${p_ ? 'A proton' : 'An electron'} moving at ${sp('teal', `${s3(v)} m/s`)} enters a uniform ${sp('vio', `${s3(B)} T`)} field at right angles to it. Find the magnetic force on it, the radius of its circle and its period.`,
            givens: [`v = ${s3(v)} m/s ⟂ B`, `B = ${s3(B)} T`, `m = ${p_ ? '1.67 × 10⁻²⁷' : '9.11 × 10⁻³¹'} kg, |q| = 1.602 × 10⁻¹⁹ C`], required: ['F', 'R', 'T'], eqs: ['F = |q|vB', 'R = mv/|q|B', 'T = 2πm/|q|B'],
            work: [`F = 1.602e-19(${s3(v)})(${s3(B)}) = ${s3(F)} N`, `R = mv/|q|B = ${s3(r)} m`, `T = 2πm/|q|B = ${s3(T)} s`],
            verify: 'T does not depend on v: faster particles go in bigger circles in the same time ✓',
            inputs: [{ id: 'F', label: 'F', unit: 'N', ans: F }, { id: 'R', label: 'R', unit: 'm', ans: r }, { id: 'T', label: 'T', unit: 's', ans: T }],
            draw: () => field(150, 40, 440, 300, false) + ci(370, 190, 110, 'none', CL.teal, 2) + charge(260, 190, p_ ? 1 : -1) + ar(260, 170, 260, 100, CL.amb, 3) + tx(250, 110, 'v', CL.amb, 13, 'end') + ar(280, 190, 340, 190, CL.rose, 3) + tx(330, 180, 'F', CL.rose, 13) + tx(600, 60, 'B into page', CL.vio, 12, 'end') };
    });
    add(['bfield'], () => { const E = rnd(1, 10, 0.5) * 1e4, B = rnd(0.05, 0.5, 0.05), v = E / B, B2 = rnd(0.2, 1.0, 0.1), A = pr([12, 14, 16, 20]), m = A * 1.661e-27, r = m * v / (qe * B2);
        return { badge: 'Ch 27 · selector + spectrometer', title: 'Sorting ions by mass', statement: `Singly charged ions pass straight through a velocity selector with ${sp('amb', `E = ${s3(E)} V/m`)} and ${sp('vio', `B = ${B} T`)}, then enter a region with only ${sp('vio', `B′ = ${B2} T`)}. Find the selected speed and the radius of the path of an ion of mass ${A} u (1 u = 1.661 × 10⁻²⁷ kg).`,
            givens: [`E = ${s3(E)} V/m, B = ${B} T`, `B′ = ${B2} T`, `m = ${A} u, q = +e`], required: ['v', 'R'], eqs: ['qE = qvB → v = E/B', 'R = mv/qB′'],
            work: [`v = ${s3(E)}/${B} = ${s3(v)} m/s`, `m = ${A}(1.661e-27) = ${s3(m)} kg`, `R = ${s3(m)}(${s3(v)})/(1.602e-19 × ${B2}) = ${s3(r)} m`],
            verify: 'R ∝ m, so heavier ions land farther out ✓',
            inputs: [{ id: 'v', label: 'v', unit: 'm/s', ans: v }, { id: 'R', label: 'R', unit: 'm', ans: r }],
            draw: () => rc(80, 150, 240, 80, 'rgba(129,140,248,.12)', CL.ind) + tx(200, 140, 'E and B crossed', CL.ind, 12) + ln(60, 190, 320, 190, CL.teal, 2.5) + field(330, 40, 330, 300, false) + `<path d="M320,190 A110,110 0 0,0 540,190" fill="none" stroke="${CL.teal}" stroke-width="2.5"/>` + tx(430, 330, 'B′ region', CL.vio, 12) + dot2(540, 190, 5, CL.amb) };
    });
    add(['bfield'], () => { const B = rnd(0.1, 1.5, 0.1), a = rnd(5, 30, 1) * 1e-2, b = rnd(5, 30, 1) * 1e-2, ph = pr([0, 30, 37, 45, 53, 60]), F = B * a * b * Math.cos(ph * DEG);
        return { badge: 'Ch 27 · magnetic flux', title: 'Flux through a tilted loop', statement: `A flat ${sp('teal', `${fx(a * 100, 0)} cm × ${fx(b * 100, 0)} cm`)} loop sits in a uniform ${sp('vio', `${B} T`)} field. The normal to the loop makes ${sp('amb', `${ph}°`)} with B. Find the loop area and the magnetic flux through it.`,
            givens: [`A = ${fx(a * 100, 0)} cm × ${fx(b * 100, 0)} cm`, `B = ${B} T`, `φ = ${ph}° (normal to B)`], required: ['A', 'Φ_B'], eqs: ['Φ_B = BA cos φ'],
            work: [`A = ${a}(${b}) = ${fx(a * b, 4)} m²`, `Φ_B = ${B}(${fx(a * b, 4)}) cos ${ph}° = ${s3(F)} Wb`],
            verify: 'largest when the loop faces the field (φ = 0) ✓',
            inputs: [{ id: 'A', label: 'A', unit: 'm²', ans: a * b, d: 4 }, { id: 'F', label: 'Φ_B', unit: 'Wb', ans: F, d: 4 }],
            draw: () => { let s = ''; for (let y = 70; y <= 310; y += 40) s += ar(120, y, 620, y, 'rgba(192,132,252,.45)', 1.5); const w = 80 * Math.cos(ph * DEG) + 10; return s + `<ellipse cx="370" cy="190" rx="${w}" ry="100" fill="rgba(45,212,191,.15)" stroke="${CL.teal}" stroke-width="2.5"/>` + ar(370, 190, 370 + 110 * Math.cos(ph * DEG), 190 - 110 * Math.sin(ph * DEG), CL.amb, 3) + tx(380 + 110 * Math.cos(ph * DEG), 180 - 110 * Math.sin(ph * DEG), 'n', CL.amb, 13, 'start') + tx(630, 60, 'B', CL.vio, 14, 'end', 'bold') + arcLabel(370, 190, 50, 0, ph, `${ph}°`); } };
    });

    /* ================= Ch 30.1–3 · inductance (Faraday background) ================= */
    add(['induct'], () => { const N = rnd(200, 1200, 50), l = rnd(10, 40, 1) * 1e-2, A = rnd(1, 10, 0.5) * 1e-4, I = rnd(0.5, 5, 0.5), dt = rnd(1, 20, 1) * 1e-3, L = mu0 * N * N * A / l, E = L * I / dt, U = 0.5 * L * I * I;
        return { badge: 'Ch 30 · self-inductance', title: 'A solenoid inductor', statement: `A solenoid has ${sp('teal', `${N} turns`)}, length ${l * 100} cm and cross-section ${fx(A * 1e4, 1)} cm². Find its inductance, the average emf when a current of ${sp('amb', `${I} A`)} is switched off in ${fx(dt * 1000, 0)} ms, and the energy stored at ${I} A.`,
            givens: [`N = ${N}, l = ${l} m, A = ${s3(A)} m²`, `I = ${I} A → 0 in ${fx(dt * 1000, 0)} ms`, 'μ₀ = 4π × 10⁻⁷ T·m/A'], required: ['L (mH)', '|ℰ|', 'U (mJ)'], eqs: ['L = μ₀N²A/l', '|ℰ| = L|Δi/Δt|', 'U = ½LI²'],
            work: [`L = 4πe-7(${N}²)(${s3(A)})/${l} = ${s3(L)} H = ${fx(L * 1000, 3)} mH`, `|ℰ| = ${s3(L)}(${I}/${dt}) = ${s3(E)} V`, `U = ½(${s3(L)})(${I})² = ${fx(U * 1000, 3)} mJ`],
            verify: 'L grows as N²: doubling the turns quadruples L ✓',
            inputs: [{ id: 'L', label: 'L', unit: 'mH', ans: L * 1000 }, { id: 'E', label: '|ℰ|', unit: 'V', ans: E }, { id: 'U', label: 'U', unit: 'mJ', ans: U * 1000 }],
            draw: () => { let s = ''; for (let i = 0; i < 14; i++) s += `<ellipse cx="${200 + i * 25}" cy="190" rx="10" ry="60" fill="none" stroke="${CL.vio}" stroke-width="2"/>`; return s + ar(180, 190, 560, 190, CL.teal, 2) + tx(370, 280, `N = ${N}, l = ${l * 100} cm`, CL.mute, 12) + tx(575, 194, 'B', CL.teal, 13, 'start') + ln(200, 250, 200, 300) + ln(525, 250, 525, 300) + tx(362, 316, `i = ${I} A`, CL.amb, 12); } };
    });
    add(['induct'], () => { const M = rnd(1, 50, 1) * 1e-3, di = rnd(10, 500, 10), Mmh = M * 1000, E = M * di, N2 = rnd(100, 500, 50), phi = M * 2 / N2;
        return { badge: 'Ch 30 · mutual inductance', title: 'Two coils sharing flux', statement: `Two coils have mutual inductance ${sp('vio', `M = ${Mmh} mH`)}. The current in coil 1 changes at ${sp('amb', `${di} A/s`)}. Find the emf induced in coil 2. If coil 2 has ${N2} turns, find the flux through each of its turns when coil 1 carries a steady 2.0 A.`,
            givens: [`M = ${Mmh} mH`, `di₁/dt = ${di} A/s`, `N₂ = ${N2}, i₁ = 2.0 A`], required: ['|ℰ₂|', 'Φ_B2 per turn'], eqs: ['|ℰ₂| = M|di₁/dt|', 'M = N₂Φ_B2/i₁'],
            work: [`|ℰ₂| = ${s3(M)}(${di}) = ${s3(E)} V`, `Φ_B2 = Mi₁/N₂ = ${s3(M)}(2.0)/${N2} = ${s3(phi)} Wb`],
            verify: 'a steady current induces nothing; only the change does ✓',
            inputs: [{ id: 'E', label: '|ℰ₂|', unit: 'V', ans: E }, { id: 'P', label: 'Φ_B2', unit: 'Wb', ans: phi }],
            draw: () => { let s = ''; for (let i = 0; i < 6; i++) s += `<ellipse cx="${190 + i * 22}" cy="190" rx="9" ry="55" fill="none" stroke="${CL.amb}" stroke-width="2"/>` + `<ellipse cx="${430 + i * 22}" cy="190" rx="9" ry="55" fill="none" stroke="${CL.vio}" stroke-width="2"/>`; return s + tx(245, 280, 'coil 1: i₁(t)', CL.amb, 12) + tx(485, 280, `coil 2: N₂ = ${N2}`, CL.vio, 12) + ar(180, 190, 560, 190, CL.teal, 1.6); } };
    });
    add(['induct'], () => { const N = rnd(10, 200, 10), r = rnd(2, 10, 1) * 1e-2, B1 = rnd(0, 0.5, 0.1), B2 = B1 + rnd(0.2, 1.0, 0.1), dt = rnd(0.05, 0.5, 0.05), Rr = rnd(2, 20, 1), A = PI * r * r, E = N * A * (B2 - B1) / dt;
        return { badge: 'Ch 29 background · Faraday', title: 'Coil in a growing field', statement: `A circular coil of ${sp('teal', `${N} turns`)} and radius ${r * 100} cm lies with its face perpendicular to a uniform field that grows from ${B1} T to ${sp('vio', `${fx(B2, 1)} T`)} in ${dt} s. The coil’s resistance is ${Rr} Ω. Find the average induced emf and current.`,
            givens: [`N = ${N}, r = ${r} m`, `B: ${B1} → ${fx(B2, 1)} T in ${dt} s`, `R = ${Rr} Ω`], required: ['|ℰ|', 'I'], eqs: ['|ℰ| = N|ΔΦ_B|/Δt', 'Φ_B = BA', 'I = ℰ/R'],
            work: [`A = π(${r})² = ${s3(A)} m²`, `|ℰ| = ${N}(${s3(A)})(${fx(B2 - B1, 1)})/${dt} = ${s3(E)} V`, `I = ${s3(E)}/${Rr} = ${s3(E / Rr)} A`],
            verify: 'Lenz: the induced current makes a field opposing the increase ✓',
            inputs: [{ id: 'E', label: '|ℰ|', unit: 'V', ans: E }, { id: 'I', label: 'I', unit: 'A', ans: E / Rr }],
            draw: () => field(150, 60, 440, 270, true) + ci(370, 190, 100, 'none', CL.teal, 3) + tx(370, 352, 'B out of page, increasing', CL.vio, 12) + `<path d="M440,120 A100,100 0 0,1 470,190" fill="none" stroke="${CL.amb}" stroke-width="3" marker-end=""/>` + ar(468, 180, 470, 196, CL.amb, 3) + tx(370, 46, 'induced I: clockwise', CL.amb, 12) };
    });

    /* ================= Ch 25 · current, resistance, emf ================= */
    const RHO = [['copper', 1.72e-8, 8.5e28], ['aluminum', 2.75e-8, 6.0e28], ['silver', 1.47e-8, 5.8e28]];
    add(['current'], () => { const [mt, rho, n] = pr(RHO), d = pr([0.5, 0.8, 1.0, 1.3, 1.6, 2.0]) * 1e-3, L = rnd(5, 100, 5), I = rnd(1, 15, 0.5), A = PI * d * d / 4, Rw = rho * L / A, vd = I / (n * qe * A);
        return { badge: 'Ch 25 · resistance + drift', title: `A ${mt} wire`, statement: `A ${sp('teal', `${L} m`)} ${mt} wire (ρ = ${s3(rho)} Ω·m, ${s3(n)} free electrons/m³) has diameter ${sp('amb', `${d * 1000} mm`)} and carries ${I} A. Find its resistance, the voltage across it and the electron drift speed.`,
            givens: [`L = ${L} m, d = ${d * 1000} mm`, `ρ = ${s3(rho)} Ω·m`, `n = ${s3(n)} m⁻³`, `I = ${I} A`], required: ['R', 'V', 'v_d'], eqs: ['R = ρL/A, A = πd²/4', 'V = IR', 'v_d = I/(n|q|A)'],
            work: [`A = π(${d})²/4 = ${s3(A)} m²`, `R = ${s3(rho)}(${L})/${s3(A)} = ${fx(Rw, 4)} Ω`, `V = ${I}(${fx(Rw, 4)}) = ${fx(I * Rw, 3)} V`, `v_d = ${I}/(${s3(n)} × 1.602e-19 × ${s3(A)}) = ${s3(vd)} m/s`],
            verify: 'drift speeds are tiny, around mm/s or less ✓',
            inputs: [{ id: 'R', label: 'R', unit: 'Ω', ans: Rw, d: 4 }, { id: 'V', label: 'V', unit: 'V', ans: I * Rw, d: 3 }, { id: 'v', label: 'v_d', unit: 'm/s', ans: vd }],
            draw: () => `<rect x="120" y="160" width="500" height="50" rx="25" fill="#78350f" stroke="${CL.amb}" stroke-width="2"/>` + Array.from({ length: 10 }, (_, i) => dot2(150 + i * 48, 185 + (i % 2 ? 8 : -8), 4, CL.sky) + ar(150 + i * 48, 185 + (i % 2 ? 8 : -8), 132 + i * 48, 185 + (i % 2 ? 8 : -8), CL.sky, 1.5)).join('') + ar(250, 130, 490, 130, CL.amb, 3) + tx(370, 120, `I = ${I} A`, CL.amb, 13) + tx(370, 245, `L = ${L} m, d = ${d * 1000} mm`, CL.mute, 12) };
    });
    add(['current'], () => { const E = pr([1.5, 6, 9, 12, 24]), r = rnd(0.1, 2, 0.1), Rl = rnd(1, 20, 0.5), I = E / (Rl + r), Vab = E - I * r;
        return { badge: 'Ch 25 · emf and internal resistance', title: 'Battery driving a load', statement: `A battery with ${sp('teal', `ℰ = ${E} V`)} and internal resistance ${sp('amb', `r = ${r} Ω`)} is connected to a ${sp('amb', `${Rl} Ω`)} resistor. Find the current, the terminal voltage, the power delivered to the resistor and the power wasted inside the battery.`,
            givens: [`ℰ = ${E} V, r = ${r} Ω`, `R = ${Rl} Ω`], required: ['I', 'V_ab', 'P_R', 'P_r'], eqs: ['I = ℰ/(R + r)', 'V_ab = ℰ − Ir', 'P = I²R'],
            work: [`I = ${E}/(${Rl} + ${r}) = ${fx(I, 3)} A`, `V_ab = ${E} − ${fx(I, 3)}(${r}) = ${fx(Vab, 3)} V`, `P_R = ${fx(I, 3)}²(${Rl}) = ${fx(I * I * Rl, 3)} W`, `P_r = ${fx(I, 3)}²(${r}) = ${fx(I * I * r, 3)} W`],
            verify: `ℰI = ${fx(E * I, 3)} W = P_R + P_r ✓`,
            inputs: [{ id: 'I', label: 'I', unit: 'A', ans: I }, { id: 'V', label: 'V_ab', unit: 'V', ans: Vab }, { id: 'PR', label: 'P_R', unit: 'W', ans: I * I * Rl }, { id: 'Pr', label: 'P_r', unit: 'W', ans: I * I * r }],
            draw: () => rc(110, 90, 140, 190, 'rgba(45,212,191,.06)', CL.dim, 8) + batV(180, 110, 70, `ℰ ${E} V`) + resV(180, 180, 80, `r ${r} Ω`, CL.mute) + ln(180, 110, 180, 70) + ln(180, 70, 560, 70) + ln(560, 70, 560, 110) + resV(560, 110, 160, `R ${Rl} Ω`) + ln(560, 270, 560, 300) + ln(180, 260, 180, 300) + ln(180, 300, 560, 300) + dot2(250, 70, 4) + dot2(250, 300, 4) + tx(262, 60, 'a', CL.ink, 12, 'start') + tx(262, 318, 'b', CL.ink, 12, 'start') + ar(360, 56, 430, 56, CL.amb, 2.5) + tx(395, 46, 'I', CL.amb, 12) };
    });
    add(['current'], () => { const R0 = rnd(10, 200, 5), al = pr([0.0039, 0.0045, 0.0050, 0.0068]), T = rnd(60, 400, 20), Rt = R0 * (1 + al * (T - 20)), V = pr([12, 24, 120]);
        return { badge: 'Ch 25 · temperature dependence', title: 'Resistance of a hot filament', statement: `A metal element has ${sp('teal', `R = ${R0} Ω at 20°C`)} and temperature coefficient ${sp('amb', `α = ${al} (C°)⁻¹`)}. Find its resistance at ${sp('rose', `${T}°C`)} and the power it draws from ${V} V at that temperature.`,
            givens: [`R₀ = ${R0} Ω at 20°C`, `α = ${al} K⁻¹`, `T = ${T}°C`, `V = ${V} V`], required: ['R(T)', 'P'], eqs: ['R = R₀[1 + α(T − T₀)]', 'P = V²/R'],
            work: [`R = ${R0}[1 + ${al}(${T} − 20)] = ${fx(Rt, 2)} Ω`, `P = ${V}²/${fx(Rt, 2)} = ${fx(V * V / Rt, 2)} W`],
            verify: 'hotter metal → larger R → less power at fixed V ✓',
            inputs: [{ id: 'R', label: 'R(T)', unit: 'Ω', ans: Rt }, { id: 'P', label: 'P', unit: 'W', ans: V * V / Rt }],
            draw: () => plot([{ pts: fpts(t => R0 * (1 + al * (t - 20)), 0, T * 1.15), col: CL.amb }, { dot: [T, Rt, `${fx(Rt, 1)} Ω`] }, { dot: [20, R0, `${R0} Ω`], col: CL.teal }], { x0: 0, x1: T * 1.25, y0: 0, y1: Rt * 1.3, xl: 'T (°C)', yl: 'R (Ω)' }) };
    });

    /* ================= Ch 26 · DC circuits ================= */
    add(['dc'], () => { const R1 = pr([2, 4, 5, 6, 8]), R2 = pr([3, 6, 12, 10]), R3 = pr([4, 6, 12, 15]), V = pr([9, 12, 18, 24]), Rp = R2 * R3 / (R2 + R3), Re = R1 + Rp, I = V / Re, Vp = I * Rp, I2 = Vp / R2;
        return { badge: 'Ch 26 · series and parallel', title: 'Reduce, then work back out', statement: `${sp('amb', `R₁ = ${R1} Ω`)} is in series with the parallel pair ${sp('amb', `R₂ = ${R2} Ω`)} and ${sp('amb', `R₃ = ${R3} Ω`)}, across an ideal ${sp('teal', `${V} V`)} battery. Find the equivalent resistance, the battery current, the current in R₂ and the power in R₁.`,
            givens: [`R₁ = ${R1} Ω, R₂ = ${R2} Ω, R₃ = ${R3} Ω`, `ℰ = ${V} V, r = 0`], required: ['R_eq', 'I', 'I₂', 'P₁'], eqs: ['1/R₂₃ = 1/R₂ + 1/R₃', 'R_eq = R₁ + R₂₃', 'V = IR'],
            work: [`R₂₃ = (${R2})(${R3})/(${R2} + ${R3}) = ${fx(Rp, 3)} Ω`, `R_eq = ${R1} + ${fx(Rp, 3)} = ${fx(Re, 3)} Ω, I = ${V}/${fx(Re, 3)} = ${fx(I, 3)} A`, `V₂₃ = ${fx(I, 3)}(${fx(Rp, 3)}) = ${fx(Vp, 3)} V → I₂ = ${fx(I2, 3)} A`, `P₁ = I²R₁ = ${fx(I * I * R1, 3)} W`],
            verify: `I₂ + I₃ = ${fx(I2, 3)} + ${fx(Vp / R3, 3)} = I ✓`,
            inputs: [{ id: 'Re', label: 'R_eq', unit: 'Ω', ans: Re }, { id: 'I', label: 'I', unit: 'A', ans: I }, { id: 'I2', label: 'I₂', unit: 'A', ans: I2 }, { id: 'P1', label: 'P₁', unit: 'W', ans: I * I * R1 }],
            draw: () => batV(150, 100, 180, `${V} V`) + ln(150, 100, 250, 100) + resH(250, 100, 120, `R₁ ${R1} Ω`) + ln(370, 100, 600, 100) + ln(450, 100, 450, 140) + ln(600, 100, 600, 140) + resV(450, 140, 100, `R₂ ${R2} Ω`) + resV(600, 140, 100, `R₃ ${R3} Ω`) + ln(450, 240, 600, 240) + ln(525, 240, 525, 280) + ln(150, 280, 525, 280) };
    });
    add(['dc'], () => { const E1 = pr([6, 9, 12]), E2 = pr([3, 4, 5, 6]), R1 = pr([2, 3, 4]), R2 = pr([4, 5, 6]), R3 = pr([2, 6, 8, 10]);
        // left loop: E1 − I1R1 − I3R3 = 0; right loop: E2 − I2R2 − I3R3 = 0; I3 = I1 + I2
        const a = R1 + R3, b = R3, cc = R3, d = R2 + R3, det = a * d - b * cc, I1 = (E1 * d - b * E2) / det, I2 = (a * E2 - cc * E1) / det, I3 = I1 + I2;
        return { badge: 'Ch 26 · Kirchhoff’s rules', title: 'Two batteries, three branches', statement: `In the circuit, the left branch has ${sp('teal', `ℰ₁ = ${E1} V`)} and ${sp('amb', `R₁ = ${R1} Ω`)}, the right branch ${sp('teal', `ℰ₂ = ${E2} V`)} and ${sp('amb', `R₂ = ${R2} Ω`)}, and the middle branch ${sp('amb', `R₃ = ${R3} Ω`)}. Both batteries have + at the top. Take I₁ and I₂ upward through the batteries and I₃ downward through R₃. Find I₁, I₂ and I₃.`,
            givens: [`ℰ₁ = ${E1} V, R₁ = ${R1} Ω`, `ℰ₂ = ${E2} V, R₂ = ${R2} Ω`, `R₃ = ${R3} Ω`], required: ['I₁', 'I₂', 'I₃'], eqs: ['junction: I₃ = I₁ + I₂', 'left loop: ℰ₁ − I₁R₁ − I₃R₃ = 0', 'right loop: ℰ₂ − I₂R₂ − I₃R₃ = 0'],
            work: [`left: ${E1} = ${R1 + R3}I₁ + ${R3}I₂`, `right: ${E2} = ${R3}I₁ + ${R2 + R3}I₂`, `solve: I₁ = ${fx(I1, 3)} A, I₂ = ${fx(I2, 3)} A`, `I₃ = ${fx(I3, 3)} A`],
            verify: `left loop: ${E1} − ${fx(I1 * R1, 3)} − ${fx(I3 * R3, 3)} = ${fx(E1 - I1 * R1 - I3 * R3, 3)} ✓${I2 < 0 ? ' (negative I₂: battery 2 is being charged)' : ''}`,
            inputs: [{ id: 'I1', label: 'I₁', unit: 'A', ans: I1 }, { id: 'I2', label: 'I₂', unit: 'A', ans: I2 }, { id: 'I3', label: 'I₃', unit: 'A', ans: I3 }],
            draw: () => ln(150, 70, 590, 70) + ln(150, 300, 590, 300) + batV(150, 70, 110, `ℰ₁ ${E1} V`) + resV(150, 180, 120, `R₁`) + resV(370, 70, 230, `R₃ ${R3} Ω`) + batV(590, 70, 110, '') + tx(620, 120, `ℰ₂ ${E2} V`, CL.teal, 12, 'start') + resV(590, 180, 120, `R₂`) + ar(130, 250, 130, 200, CL.amb, 2) + tx(122, 230, 'I₁', CL.amb, 12, 'end') + ar(345, 170, 345, 230, CL.amb, 2) + tx(338, 205, 'I₃', CL.amb, 12, 'end') + ar(612, 250, 612, 200, CL.amb, 2) + tx(620, 230, 'I₂', CL.amb, 12, 'start') };
    });
    add(['dc'], () => { const Rk = pr([10, 22, 47, 100, 220]), Cu = pr([10, 22, 47, 100]), E = pr([6, 9, 12]), tau = Rk * 1e3 * Cu * 1e-6, t = rnd(0.5, 2.5, 0.5) * tau, q = Cu * E * (1 - Math.exp(-t / tau)), i = E / (Rk * 1e3) * Math.exp(-t / tau);
        return { badge: 'Ch 26 · R-C charging', title: 'Charging a capacitor through a resistor', statement: `An uncharged ${sp('sky', `${Cu} μF`)} capacitor is connected through a ${sp('amb', `${Rk} kΩ`)} resistor to a ${sp('teal', `${E} V`)} battery at t = 0. Find the time constant, the capacitor charge at t = ${fx(t, 3)} s and the current then.`,
            givens: [`R = ${Rk} kΩ, C = ${Cu} μF`, `ℰ = ${E} V`, `t = ${fx(t, 3)} s`], required: ['τ', 'q (μC)', 'i (mA)'], eqs: ['τ = RC', 'q = Cℰ(1 − e^(−t/τ))', 'i = (ℰ/R)e^(−t/τ)'],
            work: [`τ = (${Rk}e3)(${Cu}e-6) = ${fx(tau, 3)} s`, `q = ${Cu}(${E})(1 − e^(−${fx(t / tau, 2)})) = ${fx(q, 2)} μC`, `i = (${E}/${Rk}e3)e^(−${fx(t / tau, 2)}) = ${fx(i * 1000, 4)} mA`],
            verify: `q/C + iR = ${fx(q / Cu, 3)} + ${fx(i * Rk * 1e3, 3)} = ${E} V ✓`,
            inputs: [{ id: 'tau', label: 'τ', unit: 's', ans: tau, d: 3 }, { id: 'q', label: 'q', unit: 'μC', ans: q }, { id: 'i', label: 'i', unit: 'mA', ans: i * 1000, d: 4 }],
            draw: () => plot([{ pts: fpts(x => Cu * E * (1 - Math.exp(-x / tau)), 0, 5 * tau), col: CL.sky }, { pts: fpts(x => Cu * E * Math.exp(-x / tau), 0, 5 * tau), col: CL.amb, w: 1.6 }, { dot: [t, q, 'q(t)'], col: CL.sky }, { vl: [tau, Cu * E * 0.632, 'τ'] }, { hl: [Cu * E, 'Cℰ'] }, { lab: [3.6 * tau, Cu * E * 0.18, 'i ∝ e^(−t/τ)'], col: CL.amb }], { x0: 0, x1: 5 * tau, y0: 0, y1: Cu * E * 1.15, xl: 't (s)', yl: 'q (μC)' }) };
    });
    add(['dc'], () => { const Rk = pr([1, 2.2, 4.7, 10]), Cu = pr([100, 220, 470, 1000]), fr = pr([0.5, 0.25, 0.1, 0.2]), tau = Rk * 1e3 * Cu * 1e-6, t = -tau * Math.log(fr), V0 = pr([5, 9, 12]);
        return { badge: 'Ch 26 · R-C discharging', title: 'How long until it is mostly empty?', statement: `A ${sp('sky', `${Cu} μF`)} capacitor charged to ${V0} V discharges through a ${sp('amb', `${Rk} kΩ`)} resistor. Find the time constant, the time for its charge to fall to ${fr * 100}% of the starting value, and the starting current.`,
            givens: [`C = ${Cu} μF, R = ${Rk} kΩ`, `V₀ = ${V0} V`, `q/Q₀ = ${fr}`], required: ['τ', 't', 'I₀ (mA)'], eqs: ['τ = RC', 'q = Q₀e^(−t/τ) → t = τ ln(Q₀/q)', 'I₀ = V₀/R'],
            work: [`τ = ${Rk}e3 × ${Cu}e-6 = ${fx(tau, 3)} s`, `t = ${fx(tau, 3)} ln(1/${fr}) = ${fx(t, 3)} s`, `I₀ = ${V0}/${Rk}e3 = ${fx(V0 / Rk, 3)} mA`],
            verify: `half-life = τ ln 2 = ${fx(tau * Math.LN2, 3)} s ✓`,
            inputs: [{ id: 'tau', label: 'τ', unit: 's', ans: tau }, { id: 't', label: 't', unit: 's', ans: t }, { id: 'I', label: 'I₀', unit: 'mA', ans: V0 / Rk }],
            draw: () => plot([{ pts: fpts(x => 100 * Math.exp(-x / tau), 0, 4 * tau), col: CL.sky }, { dot: [t, fr * 100, `${fr * 100}%`] }, { vl: [t, fr * 100, 't'] }], { x0: 0, x1: 4.2 * tau, y0: 0, y1: 110, xl: 't (s)', yl: 'q/Q₀ (%)' }) };
    });

    /* ================= Ch 30.4–6 · R-L, L-C, L-R-C ================= */
    add(['rlc'], () => { const L = pr([0.1, 0.2, 0.5, 1.0, 2.0]), Rr = pr([5, 10, 20, 50]), E = pr([6, 12, 24]), tau = L / Rr, t = rnd(0.5, 2, 0.5) * tau, i = E / Rr * (1 - Math.exp(-t / tau)), U = 0.5 * L * (E / Rr) ** 2;
        return { badge: 'Ch 30 · R-L growth', title: 'Current rising in an R-L circuit', statement: `A ${sp('vio', `${L} H`)} inductor and a ${sp('amb', `${Rr} Ω`)} resistor are connected in series to a ${sp('teal', `${E} V`)} battery at t = 0. Find the time constant, the current at t = ${fx(t * 1000, 1)} ms and the energy stored once the current is steady.`,
            givens: [`L = ${L} H, R = ${Rr} Ω`, `ℰ = ${E} V`, `t = ${fx(t * 1000, 1)} ms`], required: ['τ (ms)', 'i', 'U_final'], eqs: ['τ = L/R', 'i = (ℰ/R)(1 − e^(−t/τ))', 'U = ½LI²'],
            work: [`τ = ${L}/${Rr} = ${fx(tau * 1000, 2)} ms`, `i = (${E}/${Rr})(1 − e^(−${fx(t / tau, 2)})) = ${fx(i, 4)} A`, `I_final = ${fx(E / Rr, 3)} A → U = ½(${L})(${fx(E / Rr, 3)})² = ${fx(U, 4)} J`],
            verify: 'at t = 0 the inductor blocks the change, so i starts at 0 ✓',
            inputs: [{ id: 'tau', label: 'τ', unit: 'ms', ans: tau * 1000 }, { id: 'i', label: 'i', unit: 'A', ans: i, d: 4 }, { id: 'U', label: 'U', unit: 'J', ans: U, d: 4 }],
            draw: () => plot([{ pts: fpts(x => E / Rr * (1 - Math.exp(-x / tau)), 0, 5 * tau), col: CL.vio }, { dot: [t, i, 'i(t)'] }, { hl: [E / Rr, 'ℰ/R'] }, { vl: [tau, E / Rr * 0.632, 'τ'] }], { x0: 0, x1: 5 * tau, y0: 0, y1: E / Rr * 1.2, xl: 't (s)', yl: 'i (A)' }) };
    });
    add(['rlc'], () => { const L = pr([2, 5, 10, 20, 50]) * 1e-3, Cc = pr([1, 2, 5, 10, 20]) * 1e-6, V0 = pr([10, 20, 50, 100]), w = 1 / sq(L * Cc), Q = Cc * V0, Im = w * Q;
        return { badge: 'Ch 30 · L-C oscillation', title: 'Energy sloshing between L and C', statement: `A ${sp('sky', `${fx(Cc * 1e6, 0)} μF`)} capacitor charged to ${sp('teal', `${V0} V`)} is connected across a ${sp('vio', `${fx(L * 1000, 0)} mH`)} inductor. Find the angular frequency, the frequency and the largest current.`,
            givens: [`C = ${fx(Cc * 1e6, 0)} μF, L = ${fx(L * 1000, 0)} mH`, `V₀ = ${V0} V`], required: ['ω', 'f', 'I_max'], eqs: ['ω = 1/√(LC)', 'f = ω/2π', 'I_max = ωQ'],
            work: [`ω = 1/√(${s3(L)} × ${s3(Cc)}) = ${fx(w, 1)} rad/s`, `f = ${fx(w / (2 * PI), 2)} Hz`, `Q = CV₀ = ${s3(Q)} C → I_max = ${fx(Im, 4)} A`],
            verify: `½CV₀² = ${s3(0.5 * Cc * V0 * V0)} J = ½LI_max² ✓`,
            inputs: [{ id: 'w', label: 'ω', unit: 'rad/s', ans: w }, { id: 'f', label: 'f', unit: 'Hz', ans: w / (2 * PI) }, { id: 'I', label: 'I_max', unit: 'A', ans: Im, d: 4 }],
            draw: () => { const T = 2 * PI / w; return plot([{ pts: fpts(x => Q * 1e6 * Math.cos(w * x), 0, 2 * T, 120), col: CL.sky }, { pts: fpts(x => -Im * 1e3 * Math.sin(w * x) * (Q * 1e6) / (Im * 1e3), 0, 2 * T, 120), col: CL.vio, w: 1.6 }, { lab: [0.05 * T, Q * 1e6 * 1.05, 'q'], col: CL.sky }, { lab: [0.3 * T, -Q * 1e6 * 1.1, 'i (scaled)'], col: CL.vio }], { x0: 0, x1: 2 * T, y0: -Q * 1e6 * 1.3, y1: Q * 1e6 * 1.3, xl: 't (s)', yl: 'q (μC)' }); } };
    });
    add(['rlc'], () => { const L = pr([0.1, 0.2, 0.5]), Cc = pr([1, 2, 5, 10]) * 1e-6, Rcrit = 2 * sq(L / Cc), Rr = +(rnd(0.05, 0.4, 0.05) * Rcrit).toFixed(0), w0 = 1 / sq(L * Cc), wd = sq(1 / (L * Cc) - Rr * Rr / (4 * L * L));
        return { badge: 'Ch 30 · L-R-C damping', title: 'Underdamped L-R-C circuit', statement: `A series circuit has ${sp('vio', `L = ${L} H`)}, ${sp('sky', `C = ${fx(Cc * 1e6, 0)} μF`)} and ${sp('amb', `R = ${Rr} Ω`)}. Find the undamped angular frequency, the damped angular frequency, and the resistance that would make it critically damped.`,
            givens: [`L = ${L} H, C = ${fx(Cc * 1e6, 0)} μF, R = ${Rr} Ω`], required: ['ω₀', 'ω′', 'R_crit'], eqs: ['ω₀ = 1/√(LC)', 'ω′ = √(1/LC − R²/4L²)', 'R_crit = 2√(L/C)'],
            work: [`ω₀ = 1/√(${L} × ${s3(Cc)}) = ${fx(w0, 1)} rad/s`, `ω′ = √(${fx(1 / (L * Cc), 0)} − ${Rr}²/(4 × ${L}²)) = ${fx(wd, 1)} rad/s`, `R_crit = 2√(${L}/${s3(Cc)}) = ${fx(Rcrit, 1)} Ω`],
            verify: 'R < R_crit, so it oscillates, a bit slower than ω₀ ✓',
            inputs: [{ id: 'w0', label: 'ω₀', unit: 'rad/s', ans: w0 }, { id: 'wd', label: 'ω′', unit: 'rad/s', ans: wd }, { id: 'Rc', label: 'R_crit', unit: 'Ω', ans: Rcrit }],
            draw: () => { const T = 2 * PI / wd, a = Rr / (2 * L); return plot([{ pts: fpts(x => Math.exp(-a * x) * Math.cos(wd * x), 0, 4 * T, 200), col: CL.sky }, { pts: fpts(x => Math.exp(-a * x), 0, 4 * T), col: CL.dim, w: 1.2 }, { pts: fpts(x => -Math.exp(-a * x), 0, 4 * T), col: CL.dim, w: 1.2 }], { x0: 0, x1: 4 * T, y0: -1.2, y1: 1.2, xl: 't (s)', yl: 'q/Q₀' }); } };
    });

    /* ================= Ch 31 · AC ================= */
    add(['ac'], () => { const Rr = pr([100, 150, 200, 300, 400]), L = pr([0.2, 0.4, 0.5, 0.8]), Cu = pr([2, 4, 5, 10]), w = pr([500, 1000, 2000]), V = pr([20, 50, 100, 120]);
        const XL = w * L, XC = 1 / (w * Cu * 1e-6), Z = sq(Rr * Rr + (XL - XC) ** 2), I = V / Z, ph = Math.atan((XL - XC) / Rr) / DEG, P = 0.5 * V * I * Math.cos(ph * DEG);
        return { badge: 'Ch 31 · series L-R-C', title: 'Impedance, phase and power', statement: `A series circuit with ${sp('amb', `R = ${Rr} Ω`)}, ${sp('vio', `L = ${L} H`)} and ${sp('sky', `C = ${Cu} μF`)} is driven by a source of amplitude ${sp('teal', `${V} V`)} at ω = ${w} rad/s. Find X_L, X_C, Z, the current amplitude, the phase angle φ and the average power.`,
            givens: [`R = ${Rr} Ω, L = ${L} H, C = ${Cu} μF`, `V = ${V} V, ω = ${w} rad/s`], required: ['X_L', 'X_C', 'Z', 'I', 'φ', 'P_av'], eqs: ['X_L = ωL, X_C = 1/ωC', 'Z = √(R² + (X_L − X_C)²)', 'tan φ = (X_L − X_C)/R', 'P_av = ½VI cos φ'],
            work: [`X_L = ${w}(${L}) = ${fx(XL, 1)} Ω, X_C = 1/(${w} × ${Cu}e-6) = ${fx(XC, 1)} Ω`, `Z = √(${Rr}² + (${fx(XL - XC, 1)})²) = ${fx(Z, 1)} Ω`, `I = ${V}/${fx(Z, 1)} = ${fx(I, 4)} A`, `φ = tan⁻¹(${fx(XL - XC, 1)}/${Rr}) = ${fx(ph, 1)}°`, `P_av = ½(${V})(${fx(I, 4)})cos(${fx(ph, 1)}°) = ${fx(P, 3)} W`],
            verify: `½I²R = ${fx(0.5 * I * I * Rr, 3)} W ✓`,
            inputs: [{ id: 'XL', label: 'X_L', unit: 'Ω', ans: XL }, { id: 'XC', label: 'X_C', unit: 'Ω', ans: XC }, { id: 'Z', label: 'Z', unit: 'Ω', ans: Z }, { id: 'I', label: 'I', unit: 'A', ans: I, d: 4 }, { id: 'ph', label: 'φ', unit: '°', ans: ph, abs: 0.5 }, { id: 'P', label: 'P_av', unit: 'W', ans: P }],
            draw: () => { const s = 150 / Math.max(Rr, XL, XC, Z), o = [200, 200]; return ar(o[0], o[1], o[0] + Rr * s, o[1], CL.amb, 3) + tx(o[0] + Rr * s / 2, o[1] + 20, 'R', CL.amb, 12) + ar(o[0] + Rr * s, o[1], o[0] + Rr * s, o[1] - XL * s, CL.vio, 3) + tx(o[0] + Rr * s + 10, o[1] - XL * s / 2, 'X_L', CL.vio, 12, 'start') + ar(o[0] + Rr * s + 30, o[1], o[0] + Rr * s + 30, o[1] + XC * s, CL.sky, 3) + tx(o[0] + Rr * s + 40, o[1] + XC * s / 2, 'X_C', CL.sky, 12, 'start') + ar(o[0], o[1], o[0] + Rr * s, o[1] - (XL - XC) * s, CL.teal, 3) + tx(o[0] + Rr * s / 2 - 10, o[1] - (XL - XC) * s / 2 - 10, 'Z', CL.teal, 13, 'end', 'bold') + tx(560, 80, 'impedance triangle', CL.mute, 12); } };
    });
    add(['ac'], () => { const L = pr([10, 20, 50, 100]) * 1e-3, Cc = pr([0.1, 0.5, 1, 2, 5]) * 1e-6, Rr = pr([10, 20, 50]), V = pr([5, 10, 20]), w0 = 1 / sq(L * Cc);
        return { badge: 'Ch 31 · resonance', title: 'Tuning a circuit to resonance', statement: `A series circuit has ${sp('vio', `L = ${fx(L * 1000, 0)} mH`)}, ${sp('sky', `C = ${Cc * 1e6} μF`)} and ${sp('amb', `R = ${Rr} Ω`)}, driven at amplitude ${V} V. Find the resonance angular frequency and frequency, and the current amplitude at resonance.`,
            givens: [`L = ${fx(L * 1000, 0)} mH, C = ${Cc * 1e6} μF, R = ${Rr} Ω`, `V = ${V} V`], required: ['ω₀', 'f₀', 'I_max'], eqs: ['ω₀ = 1/√(LC)', 'at resonance Z = R', 'I = V/R'],
            work: [`ω₀ = 1/√(${s3(L)} × ${s3(Cc)}) = ${fx(w0, 0)} rad/s`, `f₀ = ω₀/2π = ${fx(w0 / (2 * PI), 1)} Hz`, `I = ${V}/${Rr} = ${fx(V / Rr, 3)} A`],
            verify: 'X_L = X_C at ω₀, so the source sees only R ✓',
            inputs: [{ id: 'w', label: 'ω₀', unit: 'rad/s', ans: w0 }, { id: 'f', label: 'f₀', unit: 'Hz', ans: w0 / (2 * PI) }, { id: 'I', label: 'I', unit: 'A', ans: V / Rr }],
            draw: () => plot([{ pts: fpts(x => V / sq(Rr * Rr + (x * L - 1 / (x * Cc)) ** 2), w0 * 0.3, w0 * 2.2, 150), col: CL.teal }, { vl: [w0, V / Rr, 'ω₀'] }], { x0: 0, x1: w0 * 2.3, y0: 0, y1: V / Rr * 1.2, xl: 'ω (rad/s)', yl: 'I (A)' }) };
    });
    add(['ac'], () => { const V1 = pr([120, 240]), N1 = pr([400, 500, 800, 1000, 1200]), N2 = pr([20, 50, 100, 2000, 4000]), V2 = V1 * N2 / N1, Rl = pr([5, 10, 50, 100, 1000]), I2 = V2 / Rl, I1 = I2 * V2 / V1;
        return { badge: 'Ch 31 · transformer', title: `${N2 > N1 ? 'Step-up' : 'Step-down'} transformer`, statement: `An ideal transformer has ${sp('teal', `${N1} primary turns`)} and ${sp('teal', `${N2} secondary turns`)}. The primary is connected to ${sp('amb', `${V1} V rms`)} and the secondary to a ${Rl} Ω resistor. Find the secondary voltage, the secondary current and the primary current (all rms).`,
            givens: [`N₁ = ${N1}, N₂ = ${N2}`, `V₁ = ${V1} V rms`, `R = ${Rl} Ω`], required: ['V₂', 'I₂', 'I₁'], eqs: ['V₂/V₁ = N₂/N₁', 'I₂ = V₂/R', 'V₁I₁ = V₂I₂'],
            work: [`V₂ = ${V1}(${N2}/${N1}) = ${fx(V2, 2)} V`, `I₂ = ${fx(V2, 2)}/${Rl} = ${fx(I2, 4)} A`, `I₁ = V₂I₂/V₁ = ${fx(I1, 4)} A`],
            verify: 'power in = power out for an ideal transformer ✓',
            inputs: [{ id: 'V2', label: 'V₂', unit: 'V', ans: V2 }, { id: 'I2', label: 'I₂', unit: 'A', ans: I2, d: 4 }, { id: 'I1', label: 'I₁', unit: 'A', ans: I1, d: 4 }],
            draw: () => { let s = rc(300, 90, 140, 200, 'none', CL.dim, 4) + rc(320, 110, 100, 160, 'none', CL.dim, 4); for (let i = 0; i < 6; i++) s += `<ellipse cx="300" cy="${120 + i * 26}" rx="18" ry="8" fill="none" stroke="${CL.amb}" stroke-width="2"/>` + `<ellipse cx="440" cy="${120 + i * 26}" rx="18" ry="8" fill="none" stroke="${CL.teal}" stroke-width="2"/>`; return s + acV(170, 110, 160, `${V1} V`) + ln(170, 110, 282, 110) + ln(170, 270, 282, 270) + ln(458, 110, 580, 110) + ln(458, 270, 580, 270) + resV(580, 110, 160, `${Rl} Ω`) + tx(300, 320, `N₁ = ${N1}`, CL.amb, 12) + tx(440, 320, `N₂ = ${N2}`, CL.teal, 12); } };
    });

    /* ================= Ch 27.6–9 · forces on currents, motors, Hall ================= */
    add(['motor'], () => { const I = rnd(1, 20, 0.5), L = rnd(0.1, 1.0, 0.05), B = rnd(0.05, 1.0, 0.05), ph = pr([30, 45, 60, 90]), F = I * L * B * Math.sin(ph * DEG);
        return { badge: 'Ch 27 · force on a wire', title: 'Current-carrying wire in a field', statement: `A straight wire carries ${sp('amb', `${I} A`)}. A ${sp('teal', `${L} m`)} length of it lies in a uniform ${sp('vio', `${B} T`)} field at ${ph}° to the field. Find the magnetic force on that length, and the largest force possible if the wire were turned.`,
            givens: [`I = ${I} A, L = ${L} m`, `B = ${B} T, φ = ${ph}°`], required: ['F', 'F_max'], eqs: ['F = ILB sin φ'],
            work: [`F = ${I}(${L})(${B}) sin ${ph}° = ${fx(F, 4)} N`, `F_max = ILB = ${fx(I * L * B, 4)} N (wire ⟂ B)`],
            verify: 'force is perpendicular to both the wire and B ✓',
            inputs: [{ id: 'F', label: 'F', unit: 'N', ans: F, d: 4 }, { id: 'Fm', label: 'F_max', unit: 'N', ans: I * L * B, d: 4 }],
            draw: () => { let s = ''; for (let y = 70; y <= 310; y += 40) s += ar(120, y, 620, y, 'rgba(192,132,252,.45)', 1.5); const a = ph * DEG; return s + ln(370 - 160 * Math.cos(a), 190 + 160 * Math.sin(a), 370 + 160 * Math.cos(a), 190 - 160 * Math.sin(a), '#e5e7eb', 5) + ar(370, 190, 370 + 70 * Math.cos(a), 190 - 70 * Math.sin(a), CL.amb, 3) + tx(380 + 80 * Math.cos(a), 190 - 80 * Math.sin(a), 'I', CL.amb, 13, 'start') + tx(630, 60, 'B', CL.vio, 14, 'end', 'bold') + arcLabel(370, 190, 50, 0, ph, `${ph}°`) + bdot(330, 230) + tx(318, 254, 'F out of page', CL.rose, 11, 'end'); } };
    });
    add(['motor'], () => { const N = pr([10, 25, 50, 100, 200]), a = rnd(2, 10, 1) * 1e-2, b = rnd(2, 10, 1) * 1e-2, I = rnd(0.5, 5, 0.5), B = rnd(0.1, 1.0, 0.1), ph = pr([30, 45, 60, 90]), mu = N * I * a * b, tq = mu * B * Math.sin(ph * DEG), U = -mu * B * Math.cos(ph * DEG);
        return { badge: 'Ch 27 · torque on a loop', title: 'Coil in a motor field', statement: `A rectangular coil of ${sp('teal', `${N} turns`)}, ${fx(a * 100, 0)} cm × ${fx(b * 100, 0)} cm, carries ${sp('amb', `${I} A`)} in a uniform ${sp('vio', `${B} T`)} field. The coil’s normal makes ${ph}° with B. Find its magnetic moment, the torque on it and its potential energy.`,
            givens: [`N = ${N}, A = ${fx(a * 100, 0)} × ${fx(b * 100, 0)} cm²`, `I = ${I} A, B = ${B} T`, `φ = ${ph}°`], required: ['μ', 'τ', 'U'], eqs: ['μ = NIA', 'τ = μB sin φ', 'U = −μB cos φ'],
            work: [`μ = ${N}(${I})(${fx(a * b, 4)}) = ${fx(mu, 4)} A·m²`, `τ = ${fx(mu, 4)}(${B}) sin ${ph}° = ${fx(tq, 4)} N·m`, `U = −${fx(mu, 4)}(${B}) cos ${ph}° = ${fx(U, 4)} J`],
            verify: 'torque turns μ toward B, where U is lowest ✓',
            inputs: [{ id: 'mu', label: 'μ', unit: 'A·m²', ans: mu, d: 4 }, { id: 't', label: 'τ', unit: 'N·m', ans: tq, d: 4 }, { id: 'U', label: 'U', unit: 'J', ans: U, d: 4, abs: 1e-5 }],
            draw: () => { let s = ''; for (let y = 70; y <= 310; y += 40) s += ar(120, y, 620, y, 'rgba(192,132,252,.45)', 1.5); const w = 90 * Math.cos(ph * DEG) + 8; const a = ph * DEG, ux = Math.cos(a), uy = -Math.sin(a); return s + ln(370 + 90 * uy, 190 - 90 * ux, 370 - 90 * uy, 190 + 90 * ux, CL.amb, 8) + bdot(370 + 90 * uy, 190 - 90 * ux) + bx(370 - 90 * uy, 190 + 90 * ux) + ar(370, 190, 370 + 120 * ux, 190 + 120 * uy, CL.teal, 3) + tx(380 + 130 * ux, 190 + 130 * uy, 'μ', CL.teal, 14, 'start', 'bold') + tx(630, 60, 'B', CL.vio, 14, 'end', 'bold') + arcLabel(370, 190, 50, 0, ph, `${ph}°`) + tx(370, 340, 'coil seen edge-on: current out (•) and in (×)', CL.mute, 12); } };
    });
    add(['motor'], () => { const t = rnd(0.1, 1.0, 0.05) * 1e-3, w_ = rnd(1, 5, 0.5) * 1e-2, I = rnd(1, 20, 1), B = rnd(0.5, 2.0, 0.25), n = pr([8.5e28, 5.9e28, 1.0e29]), VH = I * B / (n * qe * t);
        return { badge: 'Ch 27 · Hall effect', title: 'Hall voltage in a metal strip', statement: `A metal strip ${sp('teal', `${fx(t * 1000, 2)} mm thick`)} and ${fx(w_ * 100, 1)} cm wide carries ${sp('amb', `${I} A`)} along its length in a ${sp('vio', `${B} T`)} field perpendicular to its face. The free-electron density is ${s3(n)} m⁻³. Find the Hall voltage across its width and the drift speed of the electrons.`,
            givens: [`t = ${s3(t)} m, width = ${w_} m`, `I = ${I} A, B = ${B} T`, `n = ${s3(n)} m⁻³`], required: ['V_H (μV)', 'v_d'], eqs: ['V_H = IB/(n|q|t)', 'v_d = I/(n|q|A), A = t·width'],
            work: [`V_H = ${I}(${B})/(${s3(n)} × 1.602e-19 × ${s3(t)}) = ${s3(VH)} V = ${fx(VH * 1e6, 3)} μV`, `v_d = ${I}/(${s3(n)} × 1.602e-19 × ${s3(t * w_)}) = ${s3(I / (n * qe * t * w_))} m/s`],
            verify: `E_H = v_dB = V_H/width: ${s3(I / (n * qe * t * w_) * B)} ≈ ${s3(VH / w_)} V/m ✓`,
            inputs: [{ id: 'V', label: 'V_H', unit: 'μV', ans: VH * 1e6 }, { id: 'v', label: 'v_d', unit: 'm/s', ans: I / (n * qe * t * w_) }],
            draw: () => `<polygon points="160,230 520,230 600,170 240,170" fill="rgba(148,163,184,.18)" stroke="${CL.mute}" stroke-width="2"/>` + ar(250, 200, 470, 200, CL.amb, 3) + tx(360, 190, `I = ${I} A`, CL.amb, 12) + ar(380, 330, 380, 250, CL.vio, 3) + tx(390, 320, 'B', CL.vio, 13, 'start') + tx(170, 260, '−  −  −', CL.sky, 14, 'start') + tx(250, 160, '+  +  +', CL.rose, 14, 'start') + tx(620, 210, 'V_H across width', CL.teal, 12, 'start') };
    });
    add(['motor'], () => { const V = pr([12, 24, 48, 120]), r = rnd(0.5, 4, 0.5), Eb = +(V * rnd(0.6, 0.9, 0.05)).toFixed(1), I = (V - Eb) / r;
        return { badge: 'Ch 27 · DC motor', title: 'Back emf in a running motor', statement: `A DC motor with armature resistance ${sp('amb', `r = ${r} Ω`)} runs from a ${sp('teal', `${V} V`)} supply. At its operating speed the back emf is ${sp('vio', `${Eb} V`)}. Find the current, the power drawn from the supply, the power turned into mechanical work and the current at the moment it starts (back emf zero).`,
            givens: [`V = ${V} V`, `r = ${r} Ω`, `ℰ_b = ${Eb} V`], required: ['I', 'P_in', 'P_mech', 'I_start'], eqs: ['I = (V − ℰ_b)/r', 'P_in = VI', 'P_mech = ℰ_bI', 'I_start = V/r'],
            work: [`I = (${V} − ${Eb})/${r} = ${fx(I, 3)} A`, `P_in = ${V}(${fx(I, 3)}) = ${fx(V * I, 2)} W`, `P_mech = ${Eb}(${fx(I, 3)}) = ${fx(Eb * I, 2)} W`, `I_start = ${V}/${r} = ${fx(V / r, 2)} A`],
            verify: `P_in − P_mech = I²r = ${fx(I * I * r, 2)} W ✓`,
            inputs: [{ id: 'I', label: 'I', unit: 'A', ans: I }, { id: 'Pi', label: 'P_in', unit: 'W', ans: V * I }, { id: 'Pm', label: 'P_mech', unit: 'W', ans: Eb * I }, { id: 'Is', label: 'I_start', unit: 'A', ans: V / r }],
            draw: () => batV(180, 100, 180, `${V} V`) + ln(180, 100, 420, 100) + resH(260, 100, 120, `r ${r} Ω`) + ln(420, 100, 420, 150) + ci(420, 190, 40, '#0b1220', CL.vio) + tx(420, 196, 'M', CL.vio, 16, 'middle', 'bold') + ln(420, 230, 420, 280) + ln(180, 280, 420, 280) + tx(475, 195, `ℰ_b = ${Eb} V`, CL.vio, 12, 'start') };
    });

    /* ================= Ch 32 · EM waves ================= */
    add(['emw'], () => { const fM = pr([88.1, 94.5, 101.3, 2450, 5.0e8 / 1e6]), fr = fM * 1e6, E = rnd(0.005, 0.5, 0.005), lam = c / fr, B = E / c, k = 2 * PI / lam;
        return { badge: 'Ch 32 · sinusoidal wave', title: 'Fields of a radio wave', statement: `An electromagnetic wave in vacuum has frequency ${sp('teal', `${fM} MHz`)} and electric-field amplitude ${sp('amb', `${E} V/m`)}. Find its wavelength, the magnetic-field amplitude and the wave number k.`,
            givens: [`f = ${fM} MHz`, `E_max = ${E} V/m`, 'c = 3.00 × 10⁸ m/s'], required: ['λ', 'B_max', 'k'], eqs: ['λ = c/f', 'B = E/c', 'k = 2π/λ'],
            work: [`λ = 3.00e8/${s3(fr)} = ${fx(lam, 4)} m`, `B_max = ${E}/3.00e8 = ${s3(B)} T`, `k = 2π/${fx(lam, 4)} = ${fx(k, 3)} rad/m`],
            verify: 'E and B are in phase and perpendicular ✓',
            inputs: [{ id: 'l', label: 'λ', unit: 'm', ans: lam, d: 4 }, { id: 'B', label: 'B_max', unit: 'T', ans: B }, { id: 'k', label: 'k', unit: 'rad/m', ans: k }],
            draw: () => { const p1 = fpts(x => 190 - 80 * Math.sin(x), 0, 4 * PI, 120).map(([x, y]) => [120 + x * 38, y]), p2 = fpts(x => 50 * Math.sin(x), 0, 4 * PI, 120).map(([x, y]) => [120 + x * 38 + y * 0.6, 190 + y * 0.5]); return ln(100, 190, 620, 190, CL.dim, 1.5) + pl(p1, CL.amb) + pl(p2, CL.vio) + tx(150, 100, 'E', CL.amb, 14, 'start', 'bold') + tx(170, 240, 'B', CL.vio, 14, 'start', 'bold') + ar(560, 330, 640, 330, CL.teal, 3) + tx(600, 320, 'c', CL.teal, 13); } };
    });
    add(['emw'], () => { const n = pr([1.33, 1.50, 1.52, 1.65, 2.42]), l0 = rnd(400, 700, 10), v = c / n, ln_ = l0 / n, f0 = c / (l0 * 1e-9);
        return { badge: 'Ch 32–33 · light in a material', title: 'Light slowing down in glass', statement: `Light with vacuum wavelength ${sp('teal', `${l0} nm`)} enters a material with ${sp('amb', `n = ${n}`)}. Find its frequency, its speed in the material and its wavelength there.`,
            givens: [`λ₀ = ${l0} nm`, `n = ${n}`], required: ['f', 'v', 'λ'], eqs: ['f = c/λ₀', 'v = c/n', 'λ = λ₀/n'],
            work: [`f = 3.00e8/${l0}e-9 = ${s3(f0)} Hz`, `v = 3.00e8/${n} = ${s3(v)} m/s`, `λ = ${l0}/${n} = ${fx(ln_, 1)} nm`],
            verify: 'f is the same in both media ✓',
            inputs: [{ id: 'f', label: 'f', unit: 'Hz', ans: f0 }, { id: 'v', label: 'v', unit: 'm/s', ans: v }, { id: 'l', label: 'λ', unit: 'nm', ans: ln_ }],
            draw: () => rc(370, 70, 250, 240, 'rgba(56,189,248,.12)', CL.sky, 4) + pl(fpts(x => 190 - 50 * Math.sin(x * 2 * PI / 80), 100, 370, 120), CL.amb) + pl(fpts(x => 190 - 50 * Math.sin((370 * 2 * PI / 80) + (x - 370) * 2 * PI / (80 / n)), 370, 610, 160), CL.amb) + tx(235, 100, 'vacuum', CL.mute, 12) + tx(495, 100, `n = ${n}`, CL.sky, 12) };
    });

    /* ================= Ch 33 · nature of light ================= */
    add(['light'], () => { const n1 = pr([1.00, 1.33]), n2 = n1 === 1 ? pr([1.33, 1.50, 1.65]) : pr([1.50, 1.65, 2.42]), th = rnd(20, 70, 5), t2 = Math.asin(n1 * Math.sin(th * DEG) / n2) / DEG, tc = Math.asin(n1 / n2) / DEG;
        return { badge: 'Ch 33 · Snell’s law', title: 'Refraction and the critical angle', statement: `A ray in a medium with ${sp('teal', `n = ${n1}`)} hits a flat surface of a medium with ${sp('sky', `n = ${n2}`)} at ${sp('amb', `${th}°`)} from the normal. Find the angle of the reflected ray, the angle of the refracted ray, and the critical angle for light going the other way (from n = ${n2} back to n = ${n1}).`,
            givens: [`n_a = ${n1}, n_b = ${n2}`, `θ_a = ${th}°`], required: ['θ_r', 'θ_b', 'θ_crit'], eqs: ['θ_r = θ_a', 'n_a sin θ_a = n_b sin θ_b', 'sin θ_crit = n_a/n_b (from n_b side)'],
            work: [`θ_r = ${th}°`, `sin θ_b = ${n1} sin ${th}° / ${n2} = ${fx(n1 * Math.sin(th * DEG) / n2, 4)} → θ_b = ${fx(t2, 2)}°`, `θ_crit = sin⁻¹(${n1}/${n2}) = ${fx(tc, 2)}°`],
            verify: 'into the denser medium the ray bends toward the normal ✓',
            inputs: [{ id: 'r', label: 'θ_r', unit: '°', ans: th, abs: 0.3 }, { id: 'b', label: 'θ_b', unit: '°', ans: t2, abs: 0.3 }, { id: 'c', label: 'θ_crit', unit: '°', ans: tc, abs: 0.3 }],
            draw: () => { const O = [370, 190], L = 150; return rc(100, 190, 540, 150, 'rgba(56,189,248,.12)', 'none', 0) + ln(100, 190, 640, 190, CL.sky, 2) + ln(370, 50, 370, 330, CL.dim, 1.2, '5,4') + ln(O[0] - L * Math.sin(th * DEG), O[1] - L * Math.cos(th * DEG), O[0], O[1], CL.amb, 3) + ln(O[0], O[1], O[0] + L * Math.sin(th * DEG), O[1] - L * Math.cos(th * DEG), 'rgba(245,158,11,.5)', 2) + ln(O[0], O[1], O[0] + L * Math.sin(t2 * DEG), O[1] + L * Math.cos(t2 * DEG), CL.teal, 3) + tx(110, 180, `n = ${n1}`, CL.mute, 12, 'start') + tx(110, 215, `n = ${n2}`, CL.sky, 12, 'start') + arcLabel(370, 190, 50, 90, 90 + th, `${th}°`); } };
    });
    add(['light'], () => { const I0 = rnd(100, 800, 50), a = pr([20, 30, 40, 45, 60]), b = pr([20, 30, 45, 60]), I1 = I0 / 2, I2 = I1 * Math.cos(a * DEG) ** 2, I3 = I2 * Math.cos(b * DEG) ** 2;
        return { badge: 'Ch 33 · polarization', title: 'Three polarizers in a row', statement: `Unpolarized light of intensity ${sp('amb', `${I0} W/m²`)} passes through three ideal polarizers. The second is turned ${sp('teal', `${a}°`)} from the first, and the third ${sp('teal', `${b}°`)} from the second. Find the intensity after each polarizer.`,
            givens: [`I₀ = ${I0} W/m² (unpolarized)`, `angles ${a}°, then ${b}°`], required: ['I₁', 'I₂', 'I₃'], eqs: ['unpolarized → I₀/2', 'I = I_max cos²φ'],
            work: [`I₁ = ${I0}/2 = ${fx(I1, 1)} W/m²`, `I₂ = ${fx(I1, 1)} cos²${a}° = ${fx(I2, 2)} W/m²`, `I₃ = ${fx(I2, 2)} cos²${b}° = ${fx(I3, 2)} W/m²`],
            verify: 'each polarizer can only lower the intensity ✓',
            inputs: [{ id: 'I1', label: 'I₁', unit: 'W/m²', ans: I1 }, { id: 'I2', label: 'I₂', unit: 'W/m²', ans: I2 }, { id: 'I3', label: 'I₃', unit: 'W/m²', ans: I3 }],
            draw: () => { const P = (x, ang) => `<ellipse cx="${x}" cy="190" rx="28" ry="90" fill="rgba(129,140,248,.12)" stroke="${CL.ind}" stroke-width="2"/>` + ln(x - 70 * Math.sin(ang * DEG) * 0.3, 190 - 70 * Math.cos(ang * DEG), x + 70 * Math.sin(ang * DEG) * 0.3, 190 + 70 * Math.cos(ang * DEG), CL.amb, 3); return ar(90, 190, 640, 190, CL.dim, 2) + P(230, 0) + P(370, a) + P(510, a + b) + tx(230, 310, '0°', CL.mute, 12) + tx(370, 310, `${a}°`, CL.mute, 12) + tx(510, 310, `${a + b}°`, CL.mute, 12); } };
    });
    add(['light'], () => { const n1 = pr([1.00, 1.00, 1.33, 1.36]), n2 = rnd(1.40, 1.95, 0.01), tp = Math.atan(n2 / n1) / DEG, tb = 90 - tp;
        return { badge: 'Ch 33 · Brewster angle', title: 'Glare-free angle', statement: `Light in a medium with ${sp('teal', `n = ${n1}`)} reflects off glass with ${sp('sky', `n = ${n2}`)}. Find the polarizing (Brewster) angle and the angle of the refracted ray at that incidence.`,
            givens: [`n_a = ${n1}, n_b = ${n2}`], required: ['θ_p', 'θ_b'], eqs: ['tan θ_p = n_b/n_a', 'θ_p + θ_b = 90°'],
            work: [`θ_p = tan⁻¹(${n2}/${n1}) = ${fx(tp, 2)}°`, `θ_b = 90° − ${fx(tp, 2)}° = ${fx(tb, 2)}°`],
            verify: `Snell: ${n1} sin ${fx(tp, 1)}° = ${fx(n1 * Math.sin(tp * DEG), 3)} = ${n2} sin ${fx(tb, 1)}° ✓`,
            inputs: [{ id: 'p', label: 'θ_p', unit: '°', ans: tp, abs: 0.3 }, { id: 'b', label: 'θ_b', unit: '°', ans: tb, abs: 0.3 }],
            draw: () => { const O = [370, 190], L = 150; return rc(100, 190, 540, 150, 'rgba(56,189,248,.12)', 'none', 0) + ln(100, 190, 640, 190, CL.sky, 2) + ln(370, 50, 370, 330, CL.dim, 1.2, '5,4') + ln(O[0] - L * Math.sin(tp * DEG), O[1] - L * Math.cos(tp * DEG), O[0], O[1], CL.amb, 3) + ln(O[0], O[1], O[0] + L * Math.sin(tp * DEG), O[1] - L * Math.cos(tp * DEG), CL.rose, 2.5) + ln(O[0], O[1], O[0] + L * Math.sin(tb * DEG), O[1] + L * Math.cos(tb * DEG), CL.teal, 3) + tx(560, 80, 'reflected: fully polarized', CL.rose, 12, 'end') + tx(560, 100, '90° to the refracted ray', CL.mute, 12, 'end'); } };
    });

    /* ================= Ch 34 · geometric optics ================= */
    add(['geo'], () => { const fl = pr([10, 15, 20, 25, -15, -20]), s = rnd(8, 60, 2), y = rnd(1, 5, 0.5); if (Math.abs(s - fl) < 2) return P2G.geoLens(); const sp_ = 1 / (1 / fl - 1 / s), m = -sp_ / s;
        return { badge: 'Ch 34 · thin lens', title: `${fl > 0 ? 'Converging' : 'Diverging'} lens image`, statement: `An object ${sp('amb', `${y} cm`)} tall stands ${sp('teal', `${s} cm`)} in front of a ${fl > 0 ? 'converging' : 'diverging'} lens with ${sp('sky', `f = ${fl} cm`)}. Find the image distance s′, the magnification and the image height (negative if inverted).`,
            givens: [`s = ${s} cm, y = ${y} cm`, `f = ${fl} cm`], required: ['s′', 'm', 'y′'], eqs: ['1/s + 1/s′ = 1/f', 'm = −s′/s', 'y′ = my'],
            work: [`1/s′ = 1/${fl} − 1/${s} → s′ = ${fx(sp_, 2)} cm (${sp_ > 0 ? 'real' : 'virtual'})`, `m = −(${fx(sp_, 2)})/${s} = ${fx(m, 3)}`, `y′ = ${fx(m, 3)}(${y}) = ${fx(m * y, 2)} cm (${m < 0 ? 'inverted' : 'upright'})`],
            verify: fl < 0 ? 'diverging lens: always virtual, upright, smaller ✓' : s > fl ? 'object outside F: real and inverted ✓' : 'object inside F: virtual, upright, enlarged ✓',
            inputs: [{ id: 's', label: 's′', unit: 'cm', ans: sp_ }, { id: 'm', label: 'm', unit: '', ans: m, d: 3 }, { id: 'y', label: 'y′', unit: 'cm', ans: m * y }],
            draw: () => rays(s, fl, false) };
    });
    add(['geo'], () => { const Rm = pr([20, 30, 40, 60, -30, -40]), fl = Rm / 2, s = rnd(6, 60, 2); if (Math.abs(s - fl) < 2) return P2G.geoMirror(); const sp_ = 1 / (1 / fl - 1 / s), m = -sp_ / s;
        return { badge: 'Ch 34 · spherical mirror', title: `${Rm > 0 ? 'Concave' : 'Convex'} mirror`, statement: `An object is ${sp('teal', `${s} cm`)} in front of a ${Rm > 0 ? 'concave' : 'convex'} mirror with radius of curvature ${sp('sky', `${Math.abs(Rm)} cm`)}. Find the focal length (with sign), the image distance and the magnification.`,
            givens: [`s = ${s} cm`, `R = ${Rm} cm (${Rm > 0 ? 'concave +' : 'convex −'})`], required: ['f', 's′', 'm'], eqs: ['f = R/2', '1/s + 1/s′ = 1/f', 'm = −s′/s'],
            work: [`f = ${Rm}/2 = ${fl} cm`, `1/s′ = 1/${fl} − 1/${s} → s′ = ${fx(sp_, 2)} cm`, `m = −(${fx(sp_, 2)})/${s} = ${fx(m, 3)}`],
            verify: sp_ > 0 ? 'positive s′: real image in front of the mirror ✓' : 'negative s′: virtual image behind the mirror ✓',
            inputs: [{ id: 'f', label: 'f', unit: 'cm', ans: fl }, { id: 's', label: 's′', unit: 'cm', ans: sp_ }, { id: 'm', label: 'm', unit: '', ans: m, d: 3 }],
            draw: () => rays(s, fl, true) };
    });
    add(['geo'], () => { const f1 = pr([10, 15, 20]), f2 = pr([10, 15, 20, -10]), d = rnd(30, 60, 5), s1 = rnd(20, 40, 5); if (Math.abs(s1 - f1) < 2) return P2G.geoTwo(); const s1p = 1 / (1 / f1 - 1 / s1), s2 = d - s1p; if (Math.abs(s2 - f2) < 1 || Math.abs(s2) < 1) return P2G.geoTwo(); const s2p = 1 / (1 / f2 - 1 / s2), M = (-s1p / s1) * (-s2p / s2);
        return { badge: 'Ch 34 · two lenses', title: 'A two-lens system', statement: `Lens 1 (${sp('sky', `f₁ = ${f1} cm`)}) and lens 2 (${sp('sky', `f₂ = ${f2} cm`)}) are ${sp('amb', `${d} cm`)} apart. An object is ${sp('teal', `${s1} cm`)} in front of lens 1. Find the image distance from lens 1, the final image distance from lens 2, and the overall magnification.`,
            givens: [`f₁ = ${f1} cm, f₂ = ${f2} cm`, `separation ${d} cm`, `s₁ = ${s1} cm`], required: ['s₁′', 's₂′', 'M'], eqs: ['1/s + 1/s′ = 1/f', 's₂ = d − s₁′', 'M = m₁m₂'],
            work: [`s₁′ = 1/(1/${f1} − 1/${s1}) = ${fx(s1p, 2)} cm`, `s₂ = ${d} − ${fx(s1p, 2)} = ${fx(s2, 2)} cm${s2 < 0 ? ' (virtual object)' : ''}`, `s₂′ = 1/(1/${f2} − 1/${fx(s2, 2)}) = ${fx(s2p, 2)} cm`, `M = (${fx(-s1p / s1, 3)})(${fx(-s2p / s2, 3)}) = ${fx(M, 3)}`],
            verify: 'the image of lens 1 is the object of lens 2 ✓',
            inputs: [{ id: 's1', label: 's₁′', unit: 'cm', ans: s1p }, { id: 's2', label: 's₂′', unit: 'cm', ans: s2p }, { id: 'M', label: 'M', unit: '', ans: M, d: 3 }],
            draw: () => { const sc = 5, x1 = 250, x2 = x1 + d * sc; return ln(40, 200, 720, 200, CL.dim, 1.2, '6,4') + lensV(x1, 200, 90, true) + lensV(x2, 200, 90, f2 > 0) + ar(x1 - s1 * sc, 200, x1 - s1 * sc, 150, CL.amb, 3) + tx(x1, 310, `f₁ = ${f1}`, CL.sky, 12) + tx(x2, 310, `f₂ = ${f2}`, CL.sky, 12) + tx((x1 + x2) / 2, 330, `${d} cm`, CL.mute, 12) + (Math.abs(s1p) < 120 ? dot2(x1 + s1p * sc, 200, 5, CL.rose) + tx(x1 + s1p * sc, 190, 'I₁', CL.rose, 12) : ''); } };
    });
    add(['geo'], () => { const n = pr([1.50, 1.52, 1.60]), R1 = pr([10, 15, 20, 30]), R2 = -pr([10, 15, 20, 30, 40]), fl = 1 / ((n - 1) * (1 / R1 - 1 / R2)), P = 100 / fl;
        return { badge: 'Ch 34 · lensmaker', title: 'Grinding a biconvex lens', statement: `A glass lens (${sp('amb', `n = ${n}`)}) has a front surface with ${sp('teal', `R₁ = +${R1} cm`)} and a back surface with ${sp('teal', `R₂ = ${R2} cm`)} (both convex, light entering from the left). Find its focal length and power in diopters.`,
            givens: [`n = ${n}`, `R₁ = +${R1} cm, R₂ = ${R2} cm`], required: ['f', 'P'], eqs: ['1/f = (n − 1)(1/R₁ − 1/R₂)', 'P = 1/f (f in m)'],
            work: [`1/f = ${fx(n - 1, 2)}(1/${R1} − 1/(${R2})) = ${fx(1 / fl, 5)} cm⁻¹`, `f = ${fx(fl, 2)} cm`, `P = 1/${fx(fl / 100, 4)} m = ${fx(P, 2)} D`],
            verify: 'converging lens: positive f and P ✓',
            inputs: [{ id: 'f', label: 'f', unit: 'cm', ans: fl }, { id: 'P', label: 'P', unit: 'D', ans: P }],
            draw: () => ln(80, 190, 660, 190, CL.dim, 1.2, '6,4') + lensV(370, 190, 120, true) + tx(330, 340, `R₁ = +${R1} cm`, CL.teal, 12, 'end') + tx(410, 340, `R₂ = ${R2} cm`, CL.teal, 12, 'start') + Array.from({ length: 5 }, (_, i) => { const y = 120 + i * 35; return ln(90, y, 370, y, CL.amb, 1.5) + ln(370, y, 370 + 200, 190 + (190 - y) * 0.0, CL.amb, 1.5); }).join('') + dot2(570, 190, 5, CL.rose) + tx(570, 214, 'F′', CL.rose, 12) };
    });

    /* ================= Ch 35 · interference ================= */
    add(['interf'], () => { const d = rnd(0.1, 0.5, 0.05) * 1e-3, L = rnd(1, 3, 0.25), lam = rnd(450, 680, 10) * 1e-9, m = pr([1, 2, 3, 4]), dy = lam * L / d, th = Math.asin(m * lam / d) / DEG;
        return { badge: 'Ch 35 · double slit', title: 'Young’s fringes on a screen', statement: `Light of wavelength ${sp('teal', `${fx(lam * 1e9, 0)} nm`)} falls on two slits ${sp('amb', `${fx(d * 1000, 2)} mm`)} apart. A screen is ${L} m away. Find the fringe spacing, the distance from the center to the m = ${m} bright fringe, and the angle of that fringe.`,
            givens: [`λ = ${fx(lam * 1e9, 0)} nm, d = ${fx(d * 1000, 2)} mm`, `R = ${L} m`, `m = ${m}`], required: ['Δy (mm)', 'y_m (mm)', 'θ_m (°)'], eqs: ['d sin θ = mλ', 'y_m = mλR/d (small θ)'],
            work: [`Δy = λR/d = ${s3(lam)}(${L})/${s3(d)} = ${fx(dy * 1000, 3)} mm`, `y_${m} = ${m}Δy = ${fx(m * dy * 1000, 3)} mm`, `θ = sin⁻¹(${m} × ${s3(lam)}/${s3(d)}) = ${fx(th, 4)}°`],
            verify: 'θ is tiny, so the small-angle form is fine ✓',
            inputs: [{ id: 'dy', label: 'Δy', unit: 'mm', ans: dy * 1000 }, { id: 'y', label: 'y_m', unit: 'mm', ans: m * dy * 1000 }, { id: 'th', label: 'θ_m', unit: '°', ans: th, d: 4 }],
            draw: () => { let s = rc(170, 60, 10, 260, '#334155', CL.mute, 2) + `<rect x="168" y="170" width="14" height="10" fill="#020617"/><rect x="168" y="200" width="14" height="10" fill="#020617"/>` + rc(560, 60, 8, 260, '#334155', CL.mute, 2); for (let k = -4; k <= 4; k++) s += `<rect x="570" y="${190 + k * 28 - 6}" width="40" height="12" rx="4" fill="rgba(45,212,191,${1 - Math.abs(k) * 0.18})"/>`; return s + ar(60, 190, 160, 190, CL.teal, 3) + ln(182, 190, 570, 190 - m * 28, CL.amb, 1.5, '4,3') + tx(370, 340, `screen ${L} m away`, CL.mute, 12) + tx(620, 194 - m * 28, `m = ${m}`, CL.amb, 12, 'start'); } };
    });
    add(['interf'], () => { const n = pr([1.33, 1.38, 1.45]), sub = pr([['air', 1.0], ['glass', 1.52]]), lam = rnd(450, 650, 10), oneShift = sub[1] < n || (sub[1] > n && false), refl = Math.random() < 0.5;
        // film on substrate: shifts at top (air→film, n>1: shift). bottom: film→sub shift if sub n > film n
        const shifts = 1 + (sub[1] > n ? 1 : 0), want = refl ? 'bright' : 'dark', half = (shifts === 1) === (want === 'bright'), t = (half ? 0.25 : 0.5) * lam / n;
        return { badge: 'Ch 35 · thin film', title: `Thinnest film for ${want} reflection`, statement: `A film with ${sp('amb', `n = ${n}`)} sits on ${sub[0]} (n = ${sub[1]}) with air above. Light of ${sp('teal', `${lam} nm`)} (in air) shines straight down. Find the wavelength in the film, count the half-wave shifts on reflection, and find the thinnest nonzero film thickness that gives ${sp('rose', want)} reflection.`,
            givens: [`n_film = ${n}, below: ${sub[0]} n = ${sub[1]}`, `λ₀ = ${lam} nm, normal incidence`], required: ['λ_film', 'number of half-wave shifts', 't_min'], eqs: ['λ_film = λ₀/n', 'shift when reflecting off higher n', 'extra path 2t'],
            work: [`λ_film = ${lam}/${n} = ${fx(lam / n, 1)} nm`, `top surface: air → film (higher n): shift. bottom: film → ${sub[0]} ${sub[1] > n ? '(higher n): shift' : '(lower n): no shift'} → ${shifts} shift${shifts > 1 ? 's' : ''}`, `${want} with ${shifts === 1 ? 'one shift' : 'two shifts'}: 2t = ${half ? '½' : '1'}λ_film → t = ${fx(t, 1)} nm`],
            verify: shifts === 1 ? 'one shift: the condition flips relative to the path rule ✓' : 'two shifts cancel: use the path rule as is ✓',
            inputs: [{ id: 'l', label: 'λ_film', unit: 'nm', ans: lam / n }, { id: 'k', label: 'shifts', unit: '', ans: shifts, abs: 0.1 }, { id: 't', label: 't_min', unit: 'nm', ans: t }],
            draw: () => rc(120, 170, 500, 40, 'rgba(245,158,11,.18)', CL.amb, 0) + rc(120, 210, 500, 90, sub[1] > 1 ? 'rgba(56,189,248,.15)' : 'rgba(255,255,255,.03)', CL.sky, 0) + tx(130, 195, `film n = ${n}`, CL.amb, 12, 'start') + tx(130, 260, `${sub[0]} n = ${sub[1]}`, CL.sky, 12, 'start') + ln(300, 60, 330, 170, CL.teal, 2.5) + ln(330, 170, 360, 60, CL.teal, 2) + ln(330, 170, 345, 210, CL.teal, 1.6) + ln(345, 210, 360, 170, CL.teal, 1.6) + ln(360, 170, 390, 60, CL.teal, 2) + tx(410, 80, 'rays 1 and 2 interfere', CL.mute, 12, 'start') };
    });
    add(['interf'], () => { const d = rnd(0.1, 0.4, 0.05) * 1e-3, lam = rnd(450, 650, 10) * 1e-9, y = rnd(0.5, 4, 0.25) * 1e-3, L = rnd(1, 2, 0.25), I0 = rnd(2, 10, 1), th = Math.atan(y / L), ph = 2 * PI / lam * d * Math.sin(th), I = I0 * Math.cos(ph / 2) ** 2;
        return { badge: 'Ch 35 · intensity', title: 'Brightness between the fringes', statement: `Two slits ${sp('amb', `${fx(d * 1000, 2)} mm`)} apart are lit by ${sp('teal', `${fx(lam * 1e9, 0)} nm`)} light; the center of the pattern on a screen ${L} m away has intensity ${I0} W/m². Find the phase difference (in radians) at a point ${fx(y * 1000, 2)} mm from the center and the intensity there.`,
            givens: [`d = ${fx(d * 1000, 2)} mm, λ = ${fx(lam * 1e9, 0)} nm`, `R = ${L} m, y = ${fx(y * 1000, 2)} mm`, `I₀ = ${I0} W/m²`], required: ['φ', 'I'], eqs: ['sin θ ≈ y/R', 'φ = (2π/λ)d sin θ', 'I = I₀cos²(φ/2)'],
            work: [`sin θ ≈ ${s3(y)}/${L} = ${s3(Math.sin(th))}`, `φ = 2π(${s3(d)})(${s3(Math.sin(th))})/${s3(lam)} = ${fx(ph, 3)} rad`, `I = ${I0} cos²(${fx(ph / 2, 3)}) = ${fx(I, 3)} W/m²`],
            verify: 'φ = 2π, 4π, … would give I₀ (bright fringes) ✓',
            inputs: [{ id: 'p', label: 'φ', unit: 'rad', ans: ph }, { id: 'I', label: 'I', unit: 'W/m²', ans: I, abs: 0.05 }],
            draw: () => { const dy = lam * L / d * 1000; return plot([{ pts: fpts(x => I0 * Math.cos(PI * x / dy) ** 2, -3 * dy, 3 * dy, 240), col: CL.teal }, { dot: [y * 1000, I, 'here'] }], { x0: -3 * dy, x1: 3 * dy, y0: 0, y1: I0 * 1.2, xl: 'y (mm)', yl: 'I (W/m²)' }); } };
    });

    /* ================= Ch 36 · diffraction ================= */
    add(['diffr'], () => { const a = rnd(0.02, 0.2, 0.01) * 1e-3, lam = rnd(450, 680, 10) * 1e-9, L = rnd(1, 3, 0.5), th1 = Math.asin(lam / a) / DEG, w = 2 * lam * L / a;
        return { badge: 'Ch 36 · single slit', title: 'Width of the central maximum', statement: `Light of ${sp('teal', `${fx(lam * 1e9, 0)} nm`)} passes through a single slit ${sp('amb', `${fx(a * 1e6, 0)} μm`)} wide onto a screen ${L} m away. Find the angle of the first dark fringe and the width of the central bright band on the screen.`,
            givens: [`λ = ${fx(lam * 1e9, 0)} nm, a = ${fx(a * 1e6, 0)} μm`, `R = ${L} m`], required: ['θ₁', 'width'], eqs: ['a sin θ = mλ (dark)', 'width ≈ 2λR/a'],
            work: [`θ₁ = sin⁻¹(${s3(lam)}/${s3(a)}) = ${fx(th1, 3)}°`, `width ≈ 2(${s3(lam)})(${L})/${s3(a)} = ${fx(w * 1000, 2)} mm`],
            verify: 'a narrower slit gives a wider band ✓',
            inputs: [{ id: 't', label: 'θ₁', unit: '°', ans: th1 }, { id: 'w', label: 'width', unit: 'mm', ans: w * 1000 }],
            draw: () => { const y1 = lam * L / a * 1000; return plot([{ pts: fpts(x => { const b = PI * x / y1; return Math.abs(b) < 1e-6 ? 1 : (Math.sin(b) / b) ** 2; }, -3.2 * y1, 3.2 * y1, 300), col: CL.teal }, { vl: [y1, 0.05, 'first dark'] }, { vl: [-y1, 0.05, ''] }], { x0: -3.4 * y1, x1: 3.4 * y1, y0: 0, y1: 1.15, xl: 'y (mm)', yl: 'I/I₀' }); } };
    });
    add(['diffr'], () => { const N = pr([300, 400, 500, 600, 800, 1200]), lam = rnd(400, 700, 10), d = 1e-3 / N, s1 = lam * 1e-9 / d, mm = Math.floor(d / (lam * 1e-9));
        return { badge: 'Ch 36 · grating', title: 'Orders from a diffraction grating', statement: `A grating has ${sp('amb', `${N} lines per mm`)}. Light of ${sp('teal', `${lam} nm`)} hits it head-on. Find the slit spacing, the first-order angle and the highest order that appears.`,
            givens: [`${N} lines/mm`, `λ = ${lam} nm`], required: ['d (μm)', 'θ₁', 'm_max'], eqs: ['d = 1/N', 'd sin θ = mλ', 'm_max < d/λ'],
            work: [`d = 1/${N} mm = ${fx(d * 1e6, 4)} μm`, `θ₁ = sin⁻¹(${lam}e-9/${s3(d)}) = ${fx(Math.asin(s1) / DEG, 2)}°`, `d/λ = ${fx(d / (lam * 1e-9), 3)} → m_max = ${mm}`],
            verify: 'sin θ must stay ≤ 1 for each order ✓',
            inputs: [{ id: 'd', label: 'd', unit: 'μm', ans: d * 1e6 }, { id: 't', label: 'θ₁', unit: '°', ans: Math.asin(s1) / DEG, abs: 0.2 }, { id: 'm', label: 'm_max', unit: '', ans: mm, abs: 0.1 }],
            draw: () => { let s = rc(200, 60, 10, 260, '#334155', CL.mute, 2) + ar(70, 190, 190, 190, CL.teal, 3); for (let m = -mm; m <= mm; m++) { const t = Math.asin(m * s1); s += ln(210, 190, 210 + 380 * Math.cos(t), 190 - 380 * Math.sin(t) * 0.6, m ? CL.amb : CL.ink, m ? 1.6 : 2) + tx(210 + 400 * Math.cos(t), 194 - 400 * Math.sin(t) * 0.6, `m = ${m}`, CL.mute, 11, 'start'); } return s; } };
    });
    add(['diffr'], () => { const D = pr([2, 5, 7, 10, 15, 25]) * 1e-3, lam = rnd(450, 650, 10) * 1e-9, L = pr([10, 50, 100, 500, 1000]), th = Math.asin(1.22 * lam / D), x = th * L;
        return { badge: 'Ch 36 · resolution', title: 'Telling two lights apart', statement: `A lens of aperture diameter ${sp('amb', `${D * 1000} mm`)} views two point sources of ${sp('teal', `${fx(lam * 1e9, 0)} nm`)} light, ${L} m away. Find the smallest angle it can resolve (Rayleigh criterion) and the smallest separation of the two sources it can resolve.`,
            givens: [`D = ${D * 1000} mm`, `λ = ${fx(lam * 1e9, 0)} nm`, `distance ${L} m`], required: ['θ_min (rad)', 'separation (mm)'], eqs: ['sin θ = 1.22λ/D', 'separation ≈ θ × distance'],
            work: [`θ = 1.22(${s3(lam)})/${s3(D)} = ${s3(th)} rad`, `separation = ${s3(th)}(${L}) = ${fx(x * 1000, 3)} mm`],
            verify: 'larger apertures resolve finer detail ✓',
            inputs: [{ id: 't', label: 'θ_min', unit: 'rad', ans: th }, { id: 'x', label: 'separation', unit: 'mm', ans: x * 1000 }],
            draw: () => plot([{ pts: fpts(u => { const v = 3.8317 * u + 1e-9; const j = Math.sin(v) / v; return j * j; }, -2.5, 2.5, 200), col: CL.teal }, { pts: fpts(u => { const v = 3.8317 * (u - 1) + 1e-9; const j = Math.sin(v) / v; return j * j; }, -1.5, 3.5, 200), col: CL.amb }, { lab: [1.2, 1.02, 'just resolved'], col: CL.mute }], { x0: -2.6, x1: 3.6, y0: 0, y1: 1.15, xl: 'angle (× θ_min)', yl: 'I' }) };
    });
    add(['diffr'], () => { const d = rnd(0.2, 0.4, 0.01), lam = pr([0.0711, 0.154, 0.0559]), m = pr([1, 2]); const s = m * lam / (2 * d); if (s >= 1) return P2G.bragg(); const th = Math.asin(s) / DEG;
        return { badge: 'Ch 36 · X-ray diffraction', title: 'Bragg reflection from a crystal', statement: `X-rays of wavelength ${sp('teal', `${lam} nm`)} reflect from crystal planes ${sp('amb', `${d} nm`)} apart. Find the angle (measured from the planes) of the order m = ${m} reflection, and the extra path length for that reflection.`,
            givens: [`λ = ${lam} nm`, `d = ${d} nm`, `m = ${m}`], required: ['θ', 'extra path'], eqs: ['2d sin θ = mλ', 'extra path = 2d sin θ = mλ'],
            work: [`sin θ = ${m}(${lam})/(2 × ${d}) = ${fx(s, 4)}`, `θ = ${fx(th, 2)}°`, `extra path = ${m}λ = ${fx(m * lam, 4)} nm`],
            verify: 'θ is from the planes, not from the normal ✓',
            inputs: [{ id: 't', label: 'θ', unit: '°', ans: th, abs: 0.2 }, { id: 'p', label: 'extra path', unit: 'nm', ans: m * lam, d: 4 }],
            draw: () => { let s = ''; for (let r = 0; r < 4; r++) for (let k = 0; k < 9; k++) s += dot2(160 + k * 52, 200 + r * 36, 5, CL.mute); const a = th * DEG; return s + ln(160 - 150 * Math.cos(a) + 200, 200 - 150 * Math.sin(a), 360, 200, CL.teal, 2.5) + ln(360, 200, 360 + 150 * Math.cos(a), 200 - 150 * Math.sin(a), CL.teal, 2.5) + ln(160, 200, 600, 200, CL.dim, 1.2, '4,3') + arcLabel(360, 200, 50, 180 - th, 180, `${fx(th, 1)}°`) + tx(620, 240, `d = ${d} nm`, CL.amb, 12, 'start'); } };
    });

    /* ================= Ch 37 · relativity ================= */
    add(['rel'], () => { const b = pr([0.6, 0.8, 0.866, 0.9, 0.95, 0.99, 0.995]), t0 = pr([1, 2.2, 5, 10, 26]), g = 1 / sq(1 - b * b), t = g * t0;
        return { badge: 'Ch 37 · time dilation', title: 'Clocks on a fast ship', statement: `A spacecraft moves past Earth at ${sp('amb', `${b}c`)}. A process takes ${sp('teal', `${t0} μs`)} by a clock on the ship. Find γ, how long the process takes measured from Earth, and how far the ship travels in Earth’s frame during it.`,
            givens: [`u = ${b}c`, `Δt₀ = ${t0} μs (proper time)`], required: ['γ', 'Δt (μs)', 'distance (m)'], eqs: ['γ = 1/√(1 − u²/c²)', 'Δt = γΔt₀', 'd = uΔt'],
            work: [`γ = 1/√(1 − ${b}²) = ${fx(g, 4)}`, `Δt = ${fx(g, 4)}(${t0}) = ${fx(t, 3)} μs`, `d = ${b}(3.00e8)(${fx(t, 3)}e-6) = ${fx(b * c * t * 1e-6, 1)} m`],
            verify: 'the moving clock runs slow as seen from Earth: Δt > Δt₀ ✓',
            inputs: [{ id: 'g', label: 'γ', unit: '', ans: g, d: 4 }, { id: 't', label: 'Δt', unit: 'μs', ans: t }, { id: 'd', label: 'distance', unit: 'm', ans: b * c * t * 1e-6 }],
            draw: () => (() => { const y1 = Math.max(g * 1.2, 4); return plot([{ pts: fpts(x => 1 / sq(1 - x * x), 0, sq(1 - 1 / (y1 * y1)), 160), col: CL.amb }, { dot: [b, g, `γ = ${fx(g, 2)}`] }], { x0: 0, x1: 1.05, y0: 0, y1, xl: 'u/c', yl: 'γ' }); })() };
    });
    add(['rel'], () => { const b = pr([0.5, 0.6, 0.8, 0.9, 0.95]), L0 = pr([10, 50, 100, 200, 500]), g = 1 / sq(1 - b * b), L = L0 / g, t = L0 / (b * c);
        return { badge: 'Ch 37 · length contraction', title: 'How long is the moving rocket?', statement: `A rocket has a length of ${sp('teal', `${L0} m`)} when at rest. It passes an observer at ${sp('amb', `${b}c`)}. Find the rocket’s length as measured by the observer, and the time (in the observer’s frame) for the rocket to pass a fixed point.`,
            givens: [`L₀ = ${L0} m (proper length)`, `u = ${b}c`], required: ['L', 't (ns)'], eqs: ['L = L₀/γ', 't = L/u'],
            work: [`γ = ${fx(g, 4)}`, `L = ${L0}/${fx(g, 4)} = ${fx(L, 3)} m`, `t = ${fx(L, 3)}/(${b} × 3.00e8) = ${fx(L / (b * c) * 1e9, 2)} ns`],
            verify: 'contraction is only along the motion ✓',
            inputs: [{ id: 'L', label: 'L', unit: 'm', ans: L }, { id: 't', label: 't', unit: 'ns', ans: L / (b * c) * 1e9 }],
            draw: () => `<path d="M150,160 L450,160 L520,190 L450,220 L150,220 Z" fill="#1e293b" stroke="${CL.mute}" stroke-width="2"/>` + tx(320, 150, `at rest: ${L0} m`, CL.mute, 12) + `<path d="M150,270 L${150 + 300 / g},270 L${150 + 370 / g},300 L${150 + 300 / g},330 L150,330 Z" fill="#1e293b" stroke="${CL.amb}" stroke-width="2"/>` + ar(160 + 370 / g, 300, 240 + 370 / g, 300, CL.amb, 3) + tx(260 + 370 / g, 304, `${b}c`, CL.amb, 12, 'start') };
    });
    add(['rel'], () => { const u = pr([0.5, 0.6, 0.7, 0.8]), v1 = pr([0.5, 0.6, 0.7, 0.9]), v = (v1 + u) / (1 + u * v1);
        return { badge: 'Ch 37 · velocity addition', title: 'A probe fired from a moving ship', statement: `A ship moving at ${sp('amb', `${u}c`)} relative to a station fires a probe forward at ${sp('teal', `${v1}c`)} relative to the ship. Find the probe’s speed relative to the station (as a fraction of c), and what Galilean addition would have (wrongly) given.`,
            givens: [`u = ${u}c`, `v′ = ${v1}c`], required: ['v/c', 'Galilean v/c'], eqs: ['v = (v′ + u)/(1 + uv′/c²)'],
            work: [`v = (${v1} + ${u})/(1 + ${u} × ${v1}) c = ${fx(v, 4)}c`, `Galilean: ${v1} + ${u} = ${fx(v1 + u, 2)}c (faster than light, impossible)`],
            verify: 'relativistic result stays below c ✓',
            inputs: [{ id: 'v', label: 'v/c', unit: '', ans: v, d: 4 }, { id: 'g', label: 'Galilean', unit: '', ans: v1 + u }],
            draw: () => rc(100, 280, 120, 30, '#334155', CL.mute, 4) + tx(160, 330, 'station', CL.mute, 12) + `<path d="M260,170 L400,170 L440,190 L400,210 L260,210 Z" fill="#1e293b" stroke="${CL.amb}" stroke-width="2"/>` + ar(450, 190, 540, 190, CL.amb, 3) + tx(500, 180, `${u}c`, CL.amb, 12) + dot2(560, 140, 6, CL.teal) + ar(570, 140, 660, 140, CL.teal, 3) + tx(620, 130, `${v1}c rel. ship`, CL.teal, 12) };
    });
    add(['rel'], () => { const e_ = Math.random() < 0.5, m0 = e_ ? 0.511 : 938.3, b = rnd(0.50, 0.99, 0.01), g = 1 / sq(1 - b * b), E = g * m0, K = (g - 1) * m0, pc = g * m0 * b;
        return { badge: 'Ch 37 · energy and momentum', title: `A fast ${e_ ? 'electron' : 'proton'}`, statement: `${e_ ? 'An electron' : 'A proton'} (rest energy ${sp('teal', `${m0} MeV`)}) moves at ${sp('amb', `${b}c`)}. Find its total energy, kinetic energy and momentum (as pc, in MeV).`,
            givens: [`mc² = ${m0} MeV`, `v = ${b}c`], required: ['E', 'K', 'pc'], eqs: ['E = γmc²', 'K = (γ − 1)mc²', 'pc = γmc²(v/c)', 'E² = (pc)² + (mc²)²'],
            work: [`γ = ${fx(g, 4)}`, `E = ${fx(g, 4)}(${m0}) = ${fx(E, 3)} MeV`, `K = ${fx(K, 3)} MeV`, `pc = ${fx(g, 4)}(${m0})(${b}) = ${fx(pc, 3)} MeV`],
            verify: `√(pc² + (mc²)²) = ${fx(Math.hypot(pc, m0), 3)} MeV = E ✓`,
            inputs: [{ id: 'E', label: 'E', unit: 'MeV', ans: E }, { id: 'K', label: 'K', unit: 'MeV', ans: K }, { id: 'p', label: 'pc', unit: 'MeV', ans: pc }],
            draw: () => { const s = 240 / E, O = [240, 290]; return ar(O[0], O[1], O[0] + pc * s, O[1], CL.amb, 3) + tx(O[0] + pc * s / 2, O[1] + 20, 'pc', CL.amb, 13) + ar(O[0] + pc * s, O[1], O[0] + pc * s, O[1] - m0 * s, CL.teal, 3) + tx(O[0] + pc * s + 8, O[1] - m0 * s / 2, 'mc²', CL.teal, 13, 'start') + ln(O[0], O[1], O[0] + pc * s, O[1] - m0 * s, CL.rose, 3) + tx(O[0] + pc * s / 2 - 10, O[1] - m0 * s / 2 - 10, 'E', CL.rose, 14, 'end', 'bold') + tx(560, 70, 'E² = (pc)² + (mc²)²', CL.mute, 12, 'end'); } };
    });

    /* ================= Ch 38 · photons ================= */
    const METW = [['sodium', 2.36], ['potassium', 2.29], ['zinc', 4.3], ['copper', 4.7], ['cesium', 2.1], ['aluminum', 4.1]];
    add(['photon'], () => { const [mt, W] = pr(METW), lam = rnd(150, Math.floor(HC / W / 10) * 10 - 20, 10), E = HC / lam, K = E - W, l0 = HC / W, v = sq(2 * K * qe / me);
        return { badge: 'Ch 38 · photoelectric effect', title: `Light on ${mt}`, statement: `Light of wavelength ${sp('teal', `${lam} nm`)} shines on ${mt} (work function ${sp('amb', `${W} eV`)}). Find the photon energy, the maximum kinetic energy of the ejected electrons, the stopping potential and the threshold wavelength.`,
            givens: [`λ = ${lam} nm`, `φ = ${W} eV`, 'hc = 1240 eV·nm'], required: ['E_photon', 'K_max', 'V₀', 'λ₀'], eqs: ['E = hc/λ', 'K_max = E − φ', 'eV₀ = K_max', 'λ₀ = hc/φ'],
            work: [`E = 1240/${lam} = ${fx(E, 3)} eV`, `K_max = ${fx(E, 3)} − ${W} = ${fx(K, 3)} eV`, `V₀ = ${fx(K, 3)} V`, `λ₀ = 1240/${W} = ${fx(l0, 1)} nm`],
            verify: `λ < λ₀ so electrons are ejected ✓ (fastest ${s3(v)} m/s)`,
            inputs: [{ id: 'E', label: 'E', unit: 'eV', ans: E }, { id: 'K', label: 'K_max', unit: 'eV', ans: K }, { id: 'V', label: 'V₀', unit: 'V', ans: K }, { id: 'l', label: 'λ₀', unit: 'nm', ans: l0 }],
            draw: () => plot([{ pts: [[W / 4.136e-15 / 1e15, 0], [(W + 8) / 4.136e-15 / 1e15, 8]], col: CL.teal }, { dot: [E / 4.136e-15 / 1e15, K, 'this light'] }, { vl: [W / 4.136e-15 / 1e15, 0.01, 'f₀'] }], { x0: 0, x1: 3.0, y0: 0, y1: 8, xl: 'f (10¹⁵ Hz)', yl: 'K_max (eV)' }) + tx(560, 100, 'slope = h for every metal', CL.mute, 12, 'end') };
    });
    add(['photon'], () => { const lam = pr([0.0711, 0.1, 0.0559, 0.02, 0.0124]) * 1000, ph = pr([30, 45, 60, 90, 120, 180]), dl = 2.426 * (1 - Math.cos(ph * DEG)), l2 = lam + dl, E1 = HC / (lam / 1000) / 1000, E2 = HC / (l2 / 1000) / 1000;
        return { badge: 'Ch 38 · Compton scattering', title: 'An X-ray bouncing off an electron', statement: `X-rays of wavelength ${sp('teal', `${fx(lam, 1)} pm`)} scatter off free electrons. Find the wavelength of the X-rays scattered at ${sp('amb', `${ph}°`)} and the energy (in keV) given to the electron.`,
            givens: [`λ = ${fx(lam, 1)} pm`, `φ = ${ph}°`, 'h/mc = 2.426 pm', 'hc = 1240 eV·nm'], required: ['λ′ (pm)', 'K_e (keV)'], eqs: ['λ′ − λ = (h/mc)(1 − cos φ)', 'E = hc/λ', 'K_e = E − E′'],
            work: [`Δλ = 2.426(1 − cos ${ph}°) = ${fx(dl, 3)} pm → λ′ = ${fx(l2, 3)} pm`, `E = ${fx(E1, 3)} keV, E′ = ${fx(E2, 3)} keV`, `K_e = ${fx(E1 - E2, 3)} keV`],
            verify: 'largest shift at 180° (2 × 2.426 pm) ✓',
            inputs: [{ id: 'l', label: 'λ′', unit: 'pm', ans: l2 }, { id: 'K', label: 'K_e', unit: 'keV', ans: E1 - E2, d: 3 }],
            draw: () => pl(fpts(x => 190 - 12 * Math.sin(x / 8), 80, 340, 100), CL.teal) + dot2(350, 190, 8, CL.sky) + tx(350, 220, 'e⁻', CL.sky, 12) + (() => { const a = ph * DEG; return ar(360, 190, 360 + 220 * Math.cos(a), 190 - 220 * Math.sin(a), CL.amb, 2.5) + tx(370 + 230 * Math.cos(a), 190 - 230 * Math.sin(a), 'λ′', CL.amb, 13, 'start') + arcLabel(350, 190, 50, 0, ph, `${ph}°`) + ar(360, 196, 470, 260, CL.sky, 2); })() };
    });
    add(['photon'], () => { const P = pr([1, 2, 5, 10, 100]) * 1e-3, lam = rnd(400, 700, 10), E = h * c / (lam * 1e-9), N = P / E, p = h / (lam * 1e-9);
        return { badge: 'Ch 38 · photon flux', title: 'Counting photons from a laser', statement: `A laser emits ${sp('amb', `${P * 1000} mW`)} of light at ${sp('teal', `${lam} nm`)}. Find the energy of one photon in joules, the number of photons emitted per second, and the momentum of one photon.`,
            givens: [`P = ${P * 1000} mW`, `λ = ${lam} nm`, 'h = 6.626 × 10⁻³⁴ J·s'], required: ['E', 'N/t', 'p'], eqs: ['E = hc/λ', 'N/t = P/E', 'p = h/λ'],
            work: [`E = 6.626e-34(3.00e8)/${lam}e-9 = ${s3(E)} J`, `N/t = ${s3(P)}/${s3(E)} = ${s3(N)} photons/s`, `p = 6.626e-34/${lam}e-9 = ${s3(p)} kg·m/s`],
            verify: 'enormous photon counts explain why light looks continuous ✓',
            inputs: [{ id: 'E', label: 'E', unit: 'J', ans: E }, { id: 'N', label: 'N/t', unit: '1/s', ans: N }, { id: 'p', label: 'p', unit: 'kg·m/s', ans: p }],
            draw: () => rc(100, 165, 140, 50, '#1e293b', CL.mute, 6) + tx(170, 195, 'laser', CL.mute, 12) + Array.from({ length: 9 }, (_, i) => `<path d="M${260 + i * 45},190 q6,-10 12,0 t12,0" fill="none" stroke="${CL.rose}" stroke-width="2"/>`).join('') + tx(470, 240, `${lam} nm photons`, CL.rose, 12) };
    });

    /* ================= Ch 39 · matter waves, Bohr ================= */
    add(['matwave'], () => { const V = pr([10, 15, 20, 25, 30, 40, 50, 54, 60, 75, 80, 100, 120, 150, 200, 250, 300, 400, 500, 600, 750, 800, 1000, 1500, 2000, 2500, 3000, 5000, 10000]), lam = h / sq(2 * me * qe * V), v = sq(2 * qe * V / me);
        return { badge: 'Ch 39 · de Broglie', title: 'Wavelength of an electron', statement: `An electron is accelerated from rest through ${sp('amb', `${V} V`)}. Find its speed, its momentum and its de Broglie wavelength.`,
            givens: [`V = ${V} V`, 'm = 9.11 × 10⁻³¹ kg', 'h = 6.626 × 10⁻³⁴ J·s'], required: ['v', 'p', 'λ (nm)'], eqs: ['eV = ½mv²', 'p = mv', 'λ = h/p'],
            work: [`v = √(2eV/m) = ${s3(v)} m/s`, `p = ${s3(me * v)} kg·m/s`, `λ = h/p = ${s3(lam)} m = ${fx(lam * 1e9, 4)} nm`],
            verify: 'λ comparable to atomic spacings (~0.1 nm), so crystals diffract electrons ✓',
            inputs: [{ id: 'v', label: 'v', unit: 'm/s', ans: v }, { id: 'p', label: 'p', unit: 'kg·m/s', ans: me * v }, { id: 'l', label: 'λ', unit: 'nm', ans: lam * 1e9, d: 4 }],
            draw: () => pl(fpts(x => 190 - 40 * Math.sin(x / 18), 120, 620, 200), CL.sky) + dot2(370, 190, 8, CL.sky) + ar(400, 260, 520, 260, CL.amb, 3) + tx(460, 285, 'p = mv', CL.amb, 12) + tx(370, 110, 'λ = h/p', CL.sky, 14) };
    });
    add(['matwave'], () => { const nu = pr([2, 3, 4, 5, 6, 7, 8]), nl = pr([1, 2, 3, 4].filter(x => x < nu)), Eu = -13.6 / (nu * nu), El = -13.6 / (nl * nl), dE = Eu - El, lam = HC / dE;
        return { badge: 'Ch 39 · hydrogen spectrum', title: `Hydrogen n = ${nu} → ${nl}`, statement: `An electron in a hydrogen atom drops from ${sp('teal', `n = ${nu}`)} to ${sp('teal', `n = ${nl}`)}. Find the energies of the two levels, the energy of the emitted photon and its wavelength.`,
            givens: [`n_U = ${nu}, n_L = ${nl}`, 'E_n = −13.6 eV/n²', 'hc = 1240 eV·nm'], required: ['E_U', 'E_L', 'E_photon', 'λ'], eqs: ['E_n = −13.6/n²', 'E_photon = E_U − E_L', 'λ = hc/E'],
            work: [`E_${nu} = −13.6/${nu * nu} = ${fx(Eu, 3)} eV`, `E_${nl} = −13.6/${nl * nl} = ${fx(El, 3)} eV`, `E_photon = ${fx(dE, 3)} eV`, `λ = 1240/${fx(dE, 3)} = ${fx(lam, 1)} nm (${lam < 400 ? 'ultraviolet' : lam <= 700 ? 'visible' : 'infrared'})`],
            verify: nl === 1 ? 'Lyman series, all ultraviolet ✓' : 'Balmer series ✓',
            inputs: [{ id: 'Eu', label: 'E_U', unit: 'eV', ans: Eu }, { id: 'El', label: 'E_L', unit: 'eV', ans: El }, { id: 'E', label: 'E_photon', unit: 'eV', ans: dE }, { id: 'l', label: 'λ', unit: 'nm', ans: lam }],
            draw: () => levels(Array.from({ length: Math.max(nu, 3) }, (_, i) => ({ E: -13.6 / ((i + 1) * (i + 1)), lab: `n = ${i + 1}` })), [[nu - 1, nl - 1, `${fx(dE, 2)} eV`]]) };
    });
    add(['matwave'], () => { const T = pr([2.7, 77, 300, 310, 373, 500, 800, 1000, 1200, 1500, 1800, 2000, 2500, 2800, 3000, 3500, 4000, 4500, 5000, 5800, 6500, 7500, 9000, 10000, 12000, 20000, 30000]), lm = 2.898e-3 / T, I = sig * T ** 4;
        return { badge: 'Ch 39 · blackbody', title: 'Peak wavelength of a hot object', statement: `An object behaves like a blackbody at ${sp('rose', `${T} K`)}. Find the wavelength at which its spectrum peaks and the total power it radiates per square meter of surface.`,
            givens: [`T = ${T} K`, 'Wien constant 2.90 × 10⁻³ m·K', 'σ = 5.67 × 10⁻⁸ W/m²·K⁴'], required: ['λ_m', 'I'], eqs: ['λ_m T = 2.90 × 10⁻³ m·K', 'I = σT⁴'],
            work: [`λ_m = 2.898e-3/${T} = ${s3(lm)} m`, `I = 5.67e-8(${T})⁴ = ${s3(I)} W/m²`],
            verify: 'hotter objects peak at shorter wavelengths ✓',
            inputs: [{ id: 'l', label: 'λ_m', unit: 'm', ans: lm }, { id: 'I', label: 'I', unit: 'W/m²', ans: I }],
            draw: () => { const pk = (x) => { const y = 1 / (x ** 5 * (Math.exp(4.965 / x) - 1)); return y; }, mx = pk(1); return plot([{ pts: fpts(x => pk(x) / mx, 0.2, 5, 150), col: CL.rose }, { vl: [1, 1, 'λ_m'] }], { x0: 0, x1: 5.2, y0: 0, y1: 1.15, xl: 'λ / λ_m', yl: 'intensity' }); } };
    });

    /* ================= Ch 40 · wave functions ================= */
    add(['qm'], () => { const L = pr([0.1, 0.2, 0.3, 0.5, 1.0]) * 1e-9, n = pr([2, 3, 4]), E1 = h * h / (8 * me * L * L) / qe, En = n * n * E1, dE = En - E1, lam = HC / dE;
        return { badge: 'Ch 40 · particle in a box', title: 'Electron trapped in a box', statement: `An electron is confined to a one-dimensional box of width ${sp('amb', `${L * 1e9} nm`)} with infinitely high walls. Find the ground-state energy, the energy of level n = ${n}, and the wavelength of the photon emitted in the n = ${n} → 1 transition.`,
            givens: [`L = ${L * 1e9} nm`, 'm = 9.11 × 10⁻³¹ kg', `n = ${n} → 1`], required: ['E₁ (eV)', `E_${n} (eV)`, 'λ (nm)'], eqs: ['E_n = n²h²/8mL²', 'λ = hc/ΔE'],
            work: [`E₁ = (6.626e-34)²/(8 × 9.11e-31 × (${s3(L)})²) = ${fx(E1, 3)} eV`, `E_${n} = ${n * n}E₁ = ${fx(En, 3)} eV`, `ΔE = ${fx(dE, 3)} eV → λ = 1240/${fx(dE, 3)} = ${fx(lam, 2)} nm`],
            verify: 'smaller box → larger energies ✓',
            inputs: [{ id: 'E1', label: 'E₁', unit: 'eV', ans: E1 }, { id: 'En', label: `E_${n}`, unit: 'eV', ans: En }, { id: 'l', label: 'λ', unit: 'nm', ans: lam }],
            draw: () => { let s = ln(230, 50, 230, 320, CL.ink, 4) + ln(510, 50, 510, 320, CL.ink, 4) + ln(230, 320, 510, 320, CL.ink, 2); for (let k = 1; k <= n; k++) { const y = 320 - 250 * (k * k) / (n * n); s += ln(230, y, 510, y, CL.dim, 1.2, '4,3') + pl(fpts(x => y - 18 * Math.sin(k * PI * (x - 230) / 280), 230, 510, 80), CL.teal, 2) + tx(520, y + 4, `n = ${k}`, CL.mute, 12, 'start'); } return s; } };
    });
    add(['qm'], () => { const U0 = pr([5, 8, 10, 12]), E = pr([1, 2, 3, 4]), Lb = pr([0.1, 0.2, 0.3, 0.5]) * 1e-9, kap = sq(2 * me * (U0 - E) * qe) / hb, G = 16 * (E / U0) * (1 - E / U0), Tt = G * Math.exp(-2 * kap * Lb);
        return { badge: 'Ch 40 · tunneling', title: 'Electron tunneling through a barrier', statement: `An electron with energy ${sp('teal', `${E} eV`)} meets a barrier ${sp('amb', `${U0} eV`)} high and ${sp('amb', `${Lb * 1e9} nm`)} wide. Find κ, the factor G and the approximate transmission probability.`,
            givens: [`E = ${E} eV, U₀ = ${U0} eV`, `L = ${Lb * 1e9} nm`, 'ħ = 1.055 × 10⁻³⁴ J·s'], required: ['κ (nm⁻¹)', 'G', 'T'], eqs: ['κ = √(2m(U₀ − E))/ħ', 'G = 16(E/U₀)(1 − E/U₀)', 'T ≈ Ge^(−2κL)'],
            work: [`κ = √(2 × 9.11e-31 × ${U0 - E} × 1.602e-19)/1.055e-34 = ${s3(kap)} m⁻¹ = ${fx(kap * 1e-9, 3)} nm⁻¹`, `G = 16(${fx(E / U0, 3)})(${fx(1 - E / U0, 3)}) = ${fx(G, 3)}`, `T = ${fx(G, 3)} e^(−2 × ${fx(kap * Lb, 3)}) = ${s3(Tt)}`],
            verify: 'doubling the width squares the exponential factor ✓',
            inputs: [{ id: 'k', label: 'κ', unit: 'nm⁻¹', ans: kap * 1e-9 }, { id: 'G', label: 'G', unit: '', ans: G }, { id: 'T', label: 'T', unit: '', ans: Tt }],
            draw: () => rc(330, 90, 90, 200, 'rgba(245,158,11,.18)', CL.amb, 0) + ln(100, 290, 640, 290, CL.mute, 1.5) + ln(100, 290 - E / U0 * 200, 640, 290 - E / U0 * 200, CL.dim, 1.2, '4,3') + pl(fpts(x => 290 - E / U0 * 200 - 30 * Math.sin(x / 14), 100, 330, 100), CL.teal) + pl(fpts(x => 290 - E / U0 * 200 - 30 * Math.exp(-(x - 330) / 30) * Math.sin(330 / 14), 330, 420, 40), CL.teal) + pl(fpts(x => 290 - E / U0 * 200 - 30 * Math.exp(-3) * Math.sin(x / 14), 420, 640, 100), CL.teal) + tx(375, 80, `U₀ = ${U0} eV`, CL.amb, 12) + tx(110, 280 - E / U0 * 200, `E = ${E} eV`, CL.mute, 12, 'start') };
    });
    add(['qm'], () => { const k = pr([100, 200, 500, 1000]), m = pr([1e-26, 2e-26, 5e-26]), w = sq(k / m), n = pr([0, 1, 2, 3]), En = (n + 0.5) * hb * w / qe, dE = hb * w / qe;
        return { badge: 'Ch 40 · harmonic oscillator', title: 'Quantum oscillator levels', statement: `A particle of mass ${sp('teal', `${s3(m)} kg`)} is bound by a spring-like force with ${sp('amb', `k′ = ${k} N/m`)}. Find ω, the energy of level n = ${n} (in eV) and the spacing between neighboring levels.`,
            givens: [`m = ${s3(m)} kg`, `k′ = ${k} N/m`, `n = ${n}`], required: ['ω', `E_${n} (eV)`, 'ΔE (eV)'], eqs: ['ω = √(k′/m)', 'E_n = (n + ½)ħω', 'ΔE = ħω'],
            work: [`ω = √(${k}/${s3(m)}) = ${s3(w)} rad/s`, `E_${n} = (${n} + ½)(1.055e-34)(${s3(w)})/1.602e-19 = ${fx(En, 4)} eV`, `ΔE = ħω = ${fx(dE, 4)} eV`],
            verify: 'even n = 0 has energy ½ħω (zero-point energy) ✓',
            inputs: [{ id: 'w', label: 'ω', unit: 'rad/s', ans: w }, { id: 'E', label: `E_${n}`, unit: 'eV', ans: En, d: 4 }, { id: 'd', label: 'ΔE', unit: 'eV', ans: dE, d: 4 }],
            draw: () => { let s = pl(fpts(x => 320 - 250 * ((x - 370) / 200) ** 2, 170, 570, 100), CL.mute, 2); for (let j = 0; j < 5; j++) { const y = 320 - 250 * (j + 0.5) / 5.5, half = 200 * sq((j + 0.5) / 5.5); s += ln(370 - half, y, 370 + half, y, j === n ? CL.amb : CL.teal, j === n ? 3 : 2) + tx(370 + half + 10, y + 4, `n = ${j}`, CL.mute, 11, 'start'); } return s; } };
    });

    /* ================= Ch 41 · atomic structure ================= */
    add(['atom'], () => { const n = pr([2, 3, 4, 5, 6, 7]), l = Math.floor(Math.random() * n), rh = Math.min(60, 300 / n), Lm = sq(l * (l + 1)) * hb, nml = 2 * l + 1, tot = 2 * n * n;
        return { badge: 'Ch 41 · quantum numbers', title: `States of the n = ${n} shell`, statement: `For a hydrogen electron with ${sp('teal', `n = ${n}`)} and ${sp('amb', `l = ${l}`)}, find the size of the orbital angular momentum, the number of possible m_l values, and the total number of electron states (including spin) in the whole n = ${n} shell.`,
            givens: [`n = ${n}, l = ${l}`, 'ħ = 1.055 × 10⁻³⁴ J·s'], required: ['L', 'number of m_l', 'states in shell'], eqs: ['L = √(l(l + 1)) ħ', 'm_l = −l … +l', 'states = 2n²'],
            work: [`L = √(${l}·${l + 1}) ħ = ${s3(Lm)} J·s`, `m_l = ${-l} … ${l}: ${nml} values`, `shell: 2(${n})² = ${tot} states`],
            verify: 'l runs from 0 to n − 1 ✓',
            inputs: [{ id: 'L', label: 'L', unit: 'J·s', ans: Lm, abs: 1e-37 }, { id: 'm', label: 'm_l count', unit: '', ans: nml, abs: 0.1 }, { id: 't', label: 'states', unit: '', ans: tot, abs: 0.1 }],
            draw: () => { let s = ''; for (let j = 0; j < n; j++) { const y = 310 - j * rh, bh = Math.min(30, rh - 8); s += tx(180, y + 4, ['s', 'p', 'd', 'f', 'g', 'h', 'i'][j] + ` (l = ${j})`, j === l ? CL.amb : CL.mute, 12, 'end'); for (let q = 0; q < 2 * j + 1; q++) s += rc(200 + q * 38, y - bh / 2, 32, bh, j === l ? 'rgba(245,158,11,.18)' : '#0b1220', j === l ? CL.amb : CL.dim, 4) + tx(216 + q * 38, y + 4, '↑↓', CL.mute, 12); } return s + tx(440, 346, `n = ${n} shell`, CL.ink, 14, 'middle', 'bold'); } };
    });
    add(['atom'], () => { const B = rnd(0.2, 6.0, 0.1), l = pr([1, 2, 3, 4]), mB = 5.788e-5, dU = mB * B, span = 2 * l * dU, lam0 = pr([656.3, 486.1, 434.0, 410.2, 500.0, 589.0, 546.1, 632.8]), dl = lam0 * lam0 * dU / HC;
        return { badge: 'Ch 41 · Zeeman effect', title: 'Splitting levels in a magnetic field', statement: `An atomic level with ${sp('teal', `l = ${l}`)} is placed in a ${sp('vio', `${B} T`)} field. Find the energy difference between adjacent m_l sublevels, the number of sublevels and the total spread from lowest to highest.`,
            givens: [`l = ${l}`, `B = ${B} T`, 'μ_B = 5.788 × 10⁻⁵ eV/T'], required: ['ΔU (eV)', 'sublevels', 'spread (eV)'], eqs: ['U = m_lμ_BB', 'm_l = −l … +l'],
            work: [`ΔU = μ_BB = 5.788e-5(${B}) = ${s3(dU)} eV`, `sublevels: 2l + 1 = ${2 * l + 1}`, `spread = 2l(μ_BB) = ${s3(span)} eV`],
            verify: 'splitting is tiny compared with the eV-scale level energies ✓',
            inputs: [{ id: 'd', label: 'ΔU', unit: 'eV', ans: dU }, { id: 'n', label: 'sublevels', unit: '', ans: 2 * l + 1, abs: 0.1 }, { id: 's', label: 'spread', unit: 'eV', ans: span }],
            draw: () => { let s = ln(150, 190, 280, 190, CL.ink, 3) + tx(215, 175, 'B = 0', CL.mute, 12); for (let m = -l; m <= l; m++) { const y = 190 - m * 30; s += ln(280, 190, 330, y, CL.dim, 1.2) + ln(330, y, 480, y, CL.vio, 2.5) + tx(490, y + 4, `m_l = ${m}`, CL.mute, 12, 'start'); } return s + tx(405, 320, `B = ${B} T`, CL.vio, 12); } };
    });
    add(['atom'], () => { const els = [['calcium', 20], ['titanium', 22], ['chromium', 24], ['manganese', 25], ['iron', 26], ['cobalt', 27], ['nickel', 28], ['copper', 29], ['zinc', 30], ['gallium', 31], ['germanium', 32], ['selenium', 34], ['zirconium', 40], ['molybdenum', 42], ['rhodium', 45], ['palladium', 46], ['silver', 47], ['tin', 50], ['tungsten', 74], ['gold', 79]], [nm, Z] = pr(els), f_ = 2.48e15 * (Z - 1) ** 2, E = h * f_ / qe, lam = c / f_;
        return { badge: 'Ch 41 · X-ray spectra', title: `Kα X-rays from ${nm}`, statement: `Use Moseley’s law to estimate the Kα X-ray frequency for ${sp('teal', `${nm} (Z = ${Z})`)}, then its photon energy in keV and its wavelength.`,
            givens: [`Z = ${Z}`, 'f = (2.48 × 10¹⁵ Hz)(Z − 1)²'], required: ['f', 'E (keV)', 'λ (nm)'], eqs: ['f = (2.48e15 Hz)(Z − 1)²', 'E = hf', 'λ = c/f'],
            work: [`f = 2.48e15(${Z - 1})² = ${s3(f_)} Hz`, `E = hf = ${fx(E / 1000, 3)} keV`, `λ = c/f = ${fx(lam * 1e9, 4)} nm`],
            verify: 'Z − 1 because the remaining 1s electron screens one unit of nuclear charge ✓',
            inputs: [{ id: 'f', label: 'f', unit: 'Hz', ans: f_ }, { id: 'E', label: 'E', unit: 'keV', ans: E / 1000 }, { id: 'l', label: 'λ', unit: 'nm', ans: lam * 1e9, d: 4 }],
            draw: () => plot([{ pts: fpts(z => sq(2.48e15) * (z - 1) / 1e9, 10, 50), col: CL.teal }, { dot: [Z, sq(f_) / 1e9, nm] }], { x0: 0, x1: 55, y0: 0, y1: 2.8, xl: 'Z', yl: '√f (10⁹ Hz^½)' }) };
    });

    /* ================= Ch 43 · nuclear physics ================= */
    const NUC = [['helium-4', 2, 4, 4.002603], ['carbon-12', 6, 12, 12.000000], ['oxygen-16', 8, 16, 15.994915], ['iron-56', 26, 56, 55.934937], ['lithium-7', 3, 7, 7.016003], ['nitrogen-14', 7, 14, 14.003074], ['deuterium (hydrogen-2)', 1, 2, 2.014102], ['helium-3', 2, 3, 3.016029], ['beryllium-9', 4, 9, 9.012183], ['boron-11', 5, 11, 11.009305], ['carbon-13', 6, 13, 13.003355], ['carbon-14', 6, 14, 14.003242], ['nitrogen-15', 7, 15, 15.000109], ['fluorine-19', 9, 19, 18.998403], ['neon-20', 10, 20, 19.992440], ['sodium-23', 11, 23, 22.989770], ['magnesium-24', 12, 24, 23.985042], ['aluminum-27', 13, 27, 26.981538], ['silicon-28', 14, 28, 27.976927], ['sulfur-32', 16, 32, 31.972071], ['calcium-40', 20, 40, 39.962591], ['nickel-62', 28, 62, 61.928345], ['copper-63', 29, 63, 62.929598], ['silver-107', 47, 107, 106.905092], ['gold-197', 79, 197, 196.966569], ['lead-208', 82, 208, 207.976652], ['uranium-235', 92, 235, 235.043930], ['uranium-238', 92, 238, 238.050788]];
    add(['nuc'], () => { const [nm, Z, A, M] = pr(NUC), N = A - Z, dm = Z * 1.007825 + N * 1.008665 - M, EB = dm * 931.5, Rn = 1.2 * Math.cbrt(A);
        return { badge: 'Ch 43 · binding energy', title: `Binding energy of ${nm}`, statement: `The neutral atomic mass of ${sp('teal', nm)} (Z = ${Z}, A = ${A}) is ${sp('amb', `${M} u`)}. Using m_H = 1.007825 u and m_n = 1.008665 u, find its mass defect, total binding energy, binding energy per nucleon and nuclear radius.`,
            givens: [`Z = ${Z}, N = ${N}, A = ${A}`, `M = ${M} u`, '1 u = 931.5 MeV/c²', 'R₀ = 1.2 fm'], required: ['Δm (u)', 'E_B (MeV)', 'E_B/A (MeV)', 'R (fm)'], eqs: ['Δm = Zm_H + Nm_n − M', 'E_B = Δm(931.5 MeV/u)', 'R = R₀A^(1/3)'],
            work: [`Δm = ${Z}(1.007825) + ${N}(1.008665) − ${M} = ${fx(dm, 6)} u`, `E_B = ${fx(dm, 6)}(931.5) = ${fx(EB, 2)} MeV`, `E_B/A = ${fx(EB / A, 3)} MeV`, `R = 1.2(${A})^(1/3) = ${fx(Rn, 3)} fm`],
            verify: 'about 7–9 MeV per nucleon for all but the lightest nuclei ✓',
            inputs: [{ id: 'm', label: 'Δm', unit: 'u', ans: dm, d: 5 }, { id: 'E', label: 'E_B', unit: 'MeV', ans: EB }, { id: 'a', label: 'E_B/A', unit: 'MeV', ans: EB / A }, { id: 'R', label: 'R', unit: 'fm', ans: Rn }],
            draw: () => { let s = ''; for (let i = 0; i < Math.min(A, 40); i++) { const a = i * 2.4, r = 9 * sq(i); s += ci(370 + r * Math.cos(a), 190 + r * Math.sin(a), 10, i < Z * Math.min(A, 40) / A ? '#7f1d1d' : '#334155', i < Z * Math.min(A, 40) / A ? CL.rose : CL.mute, 1.5); } return s + tx(370, 340, `${Z} protons, ${N} neutrons`, CL.mute, 12); } };
    });
    add(['nuc'], () => { const iso = pr([['iodine-131', 8.02, 'days'], ['cobalt-60', 5.27, 'years'], ['carbon-14', 5730, 'years'], ['radon-222', 3.82, 'days'], ['phosphorus-32', 14.3, 'days']]), [nm, Th, un] = iso, t = +(Th * rnd(0.5, 4, 0.5)).toPrecision(3), lam = Math.LN2 / Th, fr = Math.exp(-lam * t), A0 = pr([1, 5, 10, 50]);
        return { badge: 'Ch 43 · half-life', title: `Decay of ${nm}`, statement: `A sample of ${sp('teal', nm)} (half-life ${sp('amb', `${Th} ${un}`)}) has an activity of ${A0} mCi now. Find the decay constant (per ${un.slice(0, -1)}), the fraction of nuclei left after ${t} ${un}, and the activity then.`,
            givens: [`T½ = ${Th} ${un}`, `A₀ = ${A0} mCi`, `t = ${t} ${un}`], required: ['λ', 'N/N₀', 'A (mCi)'], eqs: ['λ = ln 2/T½', 'N/N₀ = e^(−λt)', 'A = A₀e^(−λt)'],
            work: [`λ = 0.693/${Th} = ${s3(lam)} per ${un.slice(0, -1)}`, `N/N₀ = e^(−${fx(lam * t, 3)}) = ${fx(fr, 4)}`, `A = ${A0}(${fx(fr, 4)}) = ${fx(A0 * fr, 3)} mCi`],
            verify: `${fx(t / Th, 2)} half-lives → (½)^${fx(t / Th, 2)} = ${fx(Math.pow(0.5, t / Th), 4)} ✓`,
            inputs: [{ id: 'l', label: 'λ', unit: `1/${un.slice(0, -1)}`, ans: lam }, { id: 'f', label: 'N/N₀', unit: '', ans: fr, d: 4 }, { id: 'A', label: 'A', unit: 'mCi', ans: A0 * fr }],
            draw: () => plot([{ pts: fpts(x => 100 * Math.exp(-lam * x), 0, 4.5 * Th), col: CL.teal }, { dot: [t, 100 * fr, 'now + t'] }, { vl: [Th, 50, 'T½'] }, { hl: [50, '50%'] }], { x0: 0, x1: 4.6 * Th, y0: 0, y1: 110, xl: `t (${un})`, yl: 'N/N₀ (%)' }) };
    });
    add(['nuc'], () => { const R_ = pr([['uranium-238', 'thorium-234', 238.050788, 234.043601, 92], ['radium-226', 'radon-222', 226.025410, 222.017578, 88], ['polonium-210', 'lead-206', 209.982874, 205.974465, 84], ['uranium-234', 'thorium-230', 234.040952, 230.033134, 92], ['thorium-232', 'radium-228', 232.038055, 228.031070, 90], ['plutonium-239', 'uranium-235', 239.052163, 235.043930, 94], ['americium-241', 'neptunium-237', 241.056829, 237.048173, 95], ['radon-222', 'polonium-218', 222.017578, 218.008973, 86], ['polonium-214', 'lead-210', 213.995201, 209.984188, 84]]), [p, d, Mp, Md, Z] = R_, MHe = 4.002603, Q = (Mp - Md - MHe) * 931.5, A = Math.round(Mp), Ka = Q * (A - 4) / A;
        return { badge: 'Ch 43 · alpha decay', title: `Energy released when ${p} decays`, statement: `${sp('teal', p[0].toUpperCase() + p.slice(1))} (Z = ${Z}) alpha-decays to ${sp('amb', d)}. Atomic masses: ${p} ${Mp} u, ${d} ${Md} u, helium-4 4.002603 u. Find the atomic and mass numbers of the daughter, the Q value, and the kinetic energy carried by the alpha particle (the daughter takes the rest by momentum conservation).`,
            givens: [`M(${p}) = ${Mp} u`, `M(${d}) = ${Md} u`, 'M(⁴He) = 4.002603 u', '1 u = 931.5 MeV'], required: ['Z_daughter', 'A_daughter', 'Q (MeV)', 'K_α (MeV)'], eqs: ['α: Z − 2, A − 4', 'Q = (M_parent − M_daughter − M_He)c²', 'K_α ≈ Q(A − 4)/A'],
            work: [`daughter: Z = ${Z - 2}, A = ${A - 4}`, `Q = (${Mp} − ${Md} − 4.002603)(931.5) = ${fx(Q, 3)} MeV`, `K_α = ${fx(Q, 3)}(${A - 4}/${A}) = ${fx(Ka, 3)} MeV`],
            verify: 'Q > 0, so the decay happens on its own ✓',
            inputs: [{ id: 'Z', label: 'Z', unit: '', ans: Z - 2, abs: 0.1 }, { id: 'A', label: 'A', unit: '', ans: A - 4, abs: 0.1 }, { id: 'Q', label: 'Q', unit: 'MeV', ans: Q }, { id: 'K', label: 'K_α', unit: 'MeV', ans: Ka }],
            draw: () => ci(280, 190, 60, '#334155', CL.mute) + tx(280, 195, d, CL.ink, 11) + ar(220, 190, 160, 190, CL.mute, 2) + ci(470, 190, 18, '#7f1d1d', CL.rose) + tx(470, 195, 'α', CL.ink, 13, 'middle', 'bold') + ar(495, 190, 620, 190, CL.rose, 3) + tx(560, 175, 'most of Q', CL.rose, 12) };
    });

    /* ---- added Dec 11 (roadmap): relativistic Doppler, total internal reflection, AC power, EM wave intensity, three-loop network check, activity ---- */
    add(['rel'], () => { const b = rnd(0.10, 0.90, 0.05), away = Math.random() < 0.5, f0 = pr([4.57e14, 5.09e14, 5.45e14, 6.17e14, 1.0e9, 2.4e9, 10.5e9]), k = away ? sq((1 - b) / (1 + b)) : sq((1 + b) / (1 - b)), f1 = f0 * k, l0 = c / f0, l1 = c / f1;
        return { badge: 'Ch 37 · relativistic Doppler', title: `A source moving ${away ? 'away' : 'toward you'} at ${b}c`, statement: `A source emits waves of frequency ${sp('teal', `${s3(f0)} Hz`)} in its own frame. It moves ${sp('amb', away ? 'directly away from' : 'directly toward')} you at ${sp('amb', `${b}c`)}. Find the frequency you measure, the wavelength you measure, and the ratio f/f₀.`,
            givens: [`f₀ = ${s3(f0)} Hz`, `u = ${b}c, ${away ? 'receding' : 'approaching'}`], required: ['f', 'λ', 'f/f₀'], eqs: [away ? 'f = f₀√((1 − u/c)/(1 + u/c))' : 'f = f₀√((1 + u/c)/(1 − u/c))', 'λ = c/f'],
            work: [`f/f₀ = √(${away ? `(1 − ${b})/(1 + ${b})` : `(1 + ${b})/(1 − ${b})`}) = ${fx(k, 4)}`, `f = ${s3(f1)} Hz`, `λ = c/f = ${s3(l1)} m (it was ${s3(l0)} m)`],
            verify: away ? 'receding source: lower frequency, longer wavelength (red shift) ✓' : 'approaching source: higher frequency (blue shift) ✓',
            inputs: [{ id: 'f', label: 'f', unit: 'Hz', ans: f1 }, { id: 'l', label: 'λ', unit: 'm', ans: l1 }, { id: 'k', label: 'f/f₀', unit: '', ans: k }],
            draw: () => ci(200, 185, 22, 'rgba(45,212,191,.2)', CL.teal) + ar(away ? 180 : 220, 185, away ? 110 : 290, 185, CL.amb, 3) + tx(200, 240, 'source', CL.mute, 12) + [1, 2, 3, 4].map(i => `<path d="M${200 + 40 * i * (away ? 1.25 : 0.8)},${150 - 6 * i} q14,35 0,${70 + 12 * i}" fill="none" stroke="${CL.sky}" stroke-width="2" opacity="${1 - i * 0.18}"/>`).join('') + rc(560, 150, 70, 70, '#0b1220', CL.mute, 10) + tx(595, 192, 'you', CL.ink, 13) + tx(200, 120, `u = ${b}c`, CL.amb, 13) };
    });
    add(['light'], () => { const n1 = pr([1.33, 1.46, 1.50, 1.52, 1.58, 1.65, 2.42]), n2 = pr([1.00, 1.00, 1.33].filter(x => x < n1)), tc = Math.asin(n2 / n1) / DEG, th = rnd(Math.ceil(tc) - 15, Math.ceil(tc) + 15, 1), tir = th > tc, t2 = tir ? 0 : Math.asin(n1 * Math.sin(th * DEG) / n2) / DEG;
        return { badge: 'Ch 33 · total internal reflection', title: 'Does the light get out?', statement: `Light inside a material with ${sp('teal', `n = ${n1}`)} reaches a flat boundary with ${n2 === 1 ? 'air' : 'water'} (${sp('sky', `n = ${n2}`)}) at ${sp('amb', `${th}°`)} from the normal. Find the critical angle, then decide whether the ray escapes; enter its refraction angle, or 0 if it is totally reflected.`,
            givens: [`n_a = ${n1}, n_b = ${n2}`, `θ_a = ${th}°`], required: ['θ_crit', 'θ_b (0 if TIR)'], eqs: ['sin θ_crit = n_b/n_a', 'θ_a > θ_crit → total internal reflection', 'n_a sin θ_a = n_b sin θ_b'],
            work: [`θ_crit = sin⁻¹(${n2}/${n1}) = ${fx(tc, 2)}°`, tir ? `${th}° > ${fx(tc, 2)}°, so the ray is totally reflected: θ_b = 0 (no refracted ray)` : `${th}° < ${fx(tc, 2)}°, so it escapes: sin θ_b = ${n1} sin ${th}°/${n2} → θ_b = ${fx(t2, 2)}°`],
            verify: 'TIR only happens going from the larger index to the smaller one ✓',
            inputs: [{ id: 'c', label: 'θ_crit', unit: '°', ans: tc, abs: 0.3 }, { id: 'b', label: 'θ_b', unit: '°', ans: t2, abs: 0.3 }],
            draw: () => { const O = [370, 190], L = 150; return rc(100, 190, 540, 150, 'rgba(45,212,191,.12)', 'none', 0) + ln(100, 190, 640, 190, CL.teal, 2) + ln(370, 50, 370, 330, CL.dim, 1.2, '5,4') + ln(O[0] - L * Math.sin(th * DEG), O[1] + L * Math.cos(th * DEG), O[0], O[1], CL.amb, 3) + ln(O[0], O[1], O[0] + L * Math.sin(th * DEG), O[1] + L * Math.cos(th * DEG), tir ? CL.amb : 'rgba(245,158,11,.4)', tir ? 3 : 2) + (tir ? '' : ln(O[0], O[1], O[0] + L * Math.sin(t2 * DEG), O[1] - L * Math.cos(t2 * DEG), CL.sky, 3)) + tx(110, 180, `n = ${n2}`, CL.sky, 12, 'start') + tx(110, 215, `n = ${n1}`, CL.teal, 12, 'start') + tx(390, 320, `${th}°`, CL.amb, 12, 'start'); } };
    });
    add(['ac'], () => { const Vr = pr([120, 120, 230, 240]), R_ = rnd(20, 200, 10), L = rnd(0.05, 0.60, 0.05), C = rnd(5, 80, 5) * 1e-6, fq = pr([50, 60]), w = 2 * PI * fq, XL = w * L, XC = 1 / (w * C), Z = sq(R_ * R_ + (XL - XC) ** 2), I = Vr / Z, pf = R_ / Z, P = Vr * I * pf, ph = Math.atan2(XL - XC, R_) / DEG;
        return { badge: 'Ch 31 · power factor', title: 'Average power in an L-R-C circuit', statement: `A series circuit with ${sp('amb', `R = ${R_} Ω`)}, ${sp('vio', `L = ${L} H`)} and ${sp('sky', `C = ${fx(C * 1e6, 0)} μF`)} runs on ${sp('teal', `${Vr} V rms, ${fq} Hz`)}. Find the impedance, the rms current, the power factor and the average power delivered.`,
            givens: [`R = ${R_} Ω, L = ${L} H, C = ${fx(C * 1e6, 0)} μF`, `V_rms = ${Vr} V, f = ${fq} Hz`], required: ['Z', 'I_rms', 'cos φ', 'P_av'], eqs: ['X_L = ωL, X_C = 1/(ωC)', 'Z = √(R² + (X_L − X_C)²)', 'I_rms = V_rms/Z', 'cos φ = R/Z', 'P_av = V_rms I_rms cos φ'],
            work: [`ω = 2π(${fq}) = ${fx(w, 1)} rad/s; X_L = ${fx(XL, 1)} Ω, X_C = ${fx(XC, 1)} Ω`, `Z = √(${R_}² + (${fx(XL - XC, 1)})²) = ${fx(Z, 1)} Ω`, `I_rms = ${Vr}/${fx(Z, 1)} = ${fx(I, 3)} A`, `cos φ = ${R_}/${fx(Z, 1)} = ${fx(pf, 3)} (φ = ${fx(ph, 1)}°)`, `P_av = ${Vr}(${fx(I, 3)})(${fx(pf, 3)}) = ${fx(P, 1)} W`],
            verify: `P_av also equals I_rms²R = ${fx(I * I * R_, 1)} W ✓`,
            inputs: [{ id: 'Z', label: 'Z', unit: 'Ω', ans: Z }, { id: 'I', label: 'I_rms', unit: 'A', ans: I }, { id: 'pf', label: 'cos φ', unit: '', ans: pf }, { id: 'P', label: 'P_av', unit: 'W', ans: P }],
            draw: () => acV(150, 90, 200) + ln(150, 90, 220, 90) + resH(220, 90, 110, `R = ${R_} Ω`) + ln(330, 90, 360, 90) + indH(360, 90, 110, `L = ${L} H`) + ln(470, 90, 620, 90) + ln(620, 90, 620, 140) + capV(620, 140, 100, `${fx(C * 1e6, 0)} μF`) + ln(620, 240, 620, 290) + ln(150, 290, 620, 290) + tx(110, 195, `${Vr} V`, CL.teal, 12, 'end') };
    });
    add(['emw'], () => { const P = pr([1, 5, 10, 60, 100, 500, 1000, 3.8e26]), sun = P > 1e20, r = sun ? pr([5.8e10, 1.08e11, 1.5e11, 2.28e11, 7.78e11]) : rnd(0.5, 10, 0.5), I = P / (4 * PI * r * r), Em = sq(2 * I / (c * e0)), Bm = Em / c, prA = I / c, prR = 2 * I / c;
        return { badge: 'Ch 32 · intensity and radiation pressure', title: sun ? 'Sunlight at a planet' : 'Light from a small source', statement: `A source radiates ${sp('amb', `${s3(P)} W`)} equally in all directions. At ${sp('teal', `${s3(r)} m`)} from it, find the intensity, the amplitudes of E and B, and the radiation pressure on a surface that absorbs it all.`,
            givens: [`P = ${s3(P)} W`, `r = ${s3(r)} m`], required: ['I', 'E_max', 'B_max', 'p_rad'], eqs: ['I = P/(4πr²)', 'I = ½ε₀cE_max²', 'B_max = E_max/c', 'p_rad = I/c (absorbed), 2I/c (reflected)'],
            work: [`I = ${s3(P)}/(4π(${s3(r)})²) = ${s3(I)} W/m²`, `E_max = √(2I/(ε₀c)) = ${s3(Em)} V/m`, `B_max = ${s3(Em)}/c = ${s3(Bm)} T`, `p_rad = I/c = ${s3(prA)} Pa (a mirror would feel ${s3(prR)} Pa)`],
            verify: 'radiation pressure is tiny compared with air pressure (10⁵ Pa) ✓',
            inputs: [{ id: 'I', label: 'I', unit: 'W/m²', ans: I }, { id: 'E', label: 'E_max', unit: 'V/m', ans: Em }, { id: 'B', label: 'B_max', unit: 'T', ans: Bm }, { id: 'p', label: 'p_rad', unit: 'Pa', ans: prA }],
            draw: () => ci(200, 185, 24, 'rgba(245,158,11,.3)', CL.amb) + [60, 110, 160].map(R2 => `<circle cx="200" cy="185" r="${R2}" fill="none" stroke="${CL.amb}" stroke-width="1.5" stroke-dasharray="4,5" opacity=".5"/>`).join('') + ln(200, 185, 520, 185, CL.dim, 1.2, '5,4') + rc(520, 130, 18, 110, 'rgba(56,189,248,.25)', CL.sky, 3) + tx(360, 175, `r = ${s3(r)} m`, CL.teal, 12) + tx(200, 235, `${s3(P)} W`, CL.amb, 12) };
    });
    add(['nuc'], () => { const iso = pr([['iodine-131', 131, 8.02 * 86400, '8.02 days'], ['cobalt-60', 60, 5.27 * 3.156e7, '5.27 years'], ['strontium-90', 90, 28.8 * 3.156e7, '28.8 years'], ['cesium-137', 137, 30.1 * 3.156e7, '30.1 years'], ['radon-222', 222, 3.82 * 86400, '3.82 days'], ['technetium-99m', 99, 6.01 * 3600, '6.01 hours'], ['phosphorus-32', 32, 14.3 * 86400, '14.3 days'], ['carbon-14', 14, 5730 * 3.156e7, '5730 years']]), [nm, A, T, Ts] = iso, mg = pr([0.001, 0.01, 0.05, 0.1, 1, 2, 5, 10]), N = mg * 1e-6 / (A * 1e-3) * NA, lam = Math.log(2) / T, act = lam * N, Ci = act / 3.7e10;
        return { badge: 'Ch 43 · activity', title: `How active is ${mg} mg of ${nm}?`, statement: `A sample holds ${sp('amb', `${mg} mg`)} of ${sp('teal', nm)} (molar mass about ${A} g/mol, half-life ${sp('vio', Ts)}). Find the number of nuclei, the decay constant in s⁻¹ and the activity in Bq and in curies.`,
            givens: [`m = ${mg} mg, M ≈ ${A} g/mol`, `T½ = ${Ts} = ${s3(T)} s`], required: ['N', 'λ', 'A (Bq)', 'A (Ci)'], eqs: ['N = (m/M)N_A', 'λ = ln 2/T½', 'A = λN', '1 Ci = 3.7 × 10¹⁰ Bq'],
            work: [`N = (${mg} × 10⁻³ g / ${A} g/mol)(6.022 × 10²³) = ${s3(N)}`, `λ = 0.693/${s3(T)} s = ${s3(lam)} s⁻¹`, `A = λN = ${s3(act)} Bq`, `A = ${s3(act)}/3.7 × 10¹⁰ = ${s3(Ci)} Ci`],
            verify: 'shorter half-life → more decays per second for the same number of nuclei ✓',
            inputs: [{ id: 'N', label: 'N', unit: '', ans: N }, { id: 'l', label: 'λ', unit: 's⁻¹', ans: lam }, { id: 'A', label: 'A', unit: 'Bq', ans: act }, { id: 'C', label: 'A', unit: 'Ci', ans: Ci }],
            draw: () => plot([{ pts: fpts(t => Math.pow(0.5, t), 0, 4), col: CL.teal, lab: [2.2, 0.32, 'N/N₀ = (½)^(t/T½)'] }], { x0: 0, x1: 4.2, y0: 0, y1: 1.1, xl: 't / T½', yl: 'N/N₀' }) };
    });
    return G2;
})();
/* fallbacks used when a random draw lands on a degenerate case (re-roll) */
const P2G = { geoLens: () => P2_GENS.find(g => g.topics[0] === 'geo').make(), geoMirror: () => P2_GENS.filter(g => g.topics[0] === 'geo')[1].make(), geoTwo: () => P2_GENS.filter(g => g.topics[0] === 'geo')[2].make(), bragg: () => P2_GENS.filter(g => g.topics[0] === 'diffr')[3].make() };
