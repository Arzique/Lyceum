/* Varignon · Dynamics practice problem types. Original problems; random numbers each time.
   Same shape as the Statics GENS: { topics, dim, make() } where make() returns
   { badge, dimLabel, title, statement, givens, required, eqs, inputs, setup, steps, draw }.
   Built by tools/set_dyn.py from gens0_head.js + gens1..8.js + gens9_tail.js (one closure). */
const DYN_GENS = (() => {
    const L = [], PI = Math.PI, sq = Math.sqrt, sin = Math.sin, cos = Math.cos, tan = Math.tan, atan2 = Math.atan2, D = PI / 180, g = 9.81;
    const pr = pickRand;
    const rnd = (a, b, step) => { const n = Math.round((b - a) / step); return +(a + step * Math.floor(Math.random() * (n + 1))).toFixed(6); };
    const s3 = (v) => { if (!isFinite(v)) return '—'; if (v === 0) return '0'; const a = Math.abs(v); let s; if (a >= 1e5 || a < 1e-3) { const ex = Math.floor(Math.log10(a)); s = (v / Math.pow(10, ex)).toFixed(2) + ' × 10' + String(ex).split('').map(ch => ({ '-': '⁻', '0': '⁰', '1': '¹', '2': '²', '3': '³', '4': '⁴', '5': '⁵', '6': '⁶', '7': '⁷', '8': '⁸', '9': '⁹' }[ch])).join(''); } else s = String(+v.toPrecision(a >= 1000 ? 4 : 3)); return s.replace(/^-/, '−'); };
    const sp = (cls, s) => `<span class="t-${cls}">${s}</span>`;
    const SHORT = {}; DYN_TOPICS.forEach(t => { SHORT[t.id] = t.short; });
    // P(topics, dim, title, fn): fn() returns the problem fields; badge and dimLabel are filled in here
    const P = (topics, dim, title, fn) => L.push({ topics, dim, title, make() { const o = fn(); return Object.assign({ badge: SHORT[topics[0]] + (o.tag ? ' · ' + o.tag : ''), dimLabel: o.dimLabel || (dim === 'both' ? '1D' : dim), title }, o); } });
    const inp = (id, label, unit, ans, hint) => ({ id, label, unit, ans, hint: hint || '' });
    // ---- drawing helpers (740 × 370 canvas, dark theme) ----
    const CL = { ink: '#e2e8f0', mute: '#94a3b8', dim: '#475569', teal: '#2dd4bf', amb: '#f59e0b', rose: '#fb7185', sky: '#38bdf8', vio: '#c084fc', grn: '#34d399', pink: '#f472b6' };
    const tx = (x, y, s, col = CL.ink, size = 13, an = 'middle', w = 'normal') => T(x, y, s, col, size, an, w);
    const ln = (x1, y1, x2, y2, col = CL.ink, w = 2, dash = '') => `<line x1="${(+x1).toFixed(1)}" y1="${(+y1).toFixed(1)}" x2="${(+x2).toFixed(1)}" y2="${(+y2).toFixed(1)}" stroke="${col}" stroke-width="${w}"${dash ? ` stroke-dasharray="${dash}"` : ''} stroke-linecap="round"/>`;
    const rc = (x, y, w, h, fill = '#1e293b', st = CL.mute, rx = 4) => `<rect x="${(+x).toFixed(1)}" y="${(+y).toFixed(1)}" width="${(+w).toFixed(1)}" height="${(+h).toFixed(1)}" rx="${rx}" fill="${fill}" stroke="${st}" stroke-width="2"/>`;
    const ci = (x, y, r, fill = 'none', st = CL.ink, w = 2) => `<circle cx="${(+x).toFixed(1)}" cy="${(+y).toFixed(1)}" r="${(+r).toFixed(1)}" fill="${fill}" stroke="${st}" stroke-width="${w}"/>`;
    const dot = (x, y, r = 4, col = CL.amb) => `<circle cx="${(+x).toFixed(1)}" cy="${(+y).toFixed(1)}" r="${r}" fill="${col}"/>`;
    const ar = (x1, y1, x2, y2, col = CL.amb, w = 3) => svgArrow(+x1.toFixed(1), +y1.toFixed(1), +x2.toFixed(1), +y2.toFixed(1), col, w);
    const arD = (x1, y1, x2, y2, col = CL.mute, w = 2) => svgArrow(+x1.toFixed(1), +y1.toFixed(1), +x2.toFixed(1), +y2.toFixed(1), col, w, true);
    const pl = (pts, col = CL.teal, w = 2.5, fill = 'none', dash = '') => `<polyline points="${pts.map(p => p.map(v => (+v).toFixed(1)).join(',')).join(' ')}" fill="${fill}" stroke="${col}" stroke-width="${w}" stroke-linejoin="round"${dash ? ` stroke-dasharray="${dash}"` : ''}/>`;
    const pg = (pts, fill = '#1e293b', st = CL.mute) => `<polygon points="${pts.map(p => p.map(v => (+v).toFixed(1)).join(',')).join(' ')}" fill="${fill}" stroke="${st}" stroke-width="2"/>`;
    const ground = (x1, x2, y) => { let s = ln(x1, y, x2, y, CL.mute, 2); for (let x = x1 + 6; x < x2; x += 14) s += ln(x, y, x - 8, y + 9, CL.dim, 1.5); return s; };
    const wall = (x, y1, y2, left = true) => { let s = ln(x, y1, x, y2, CL.mute, 2); for (let y = y1 + 6; y < y2; y += 14) s += ln(x, y, x + (left ? -9 : 9), y + 8, CL.dim, 1.5); return s; };
    const ceil = (x1, x2, y) => { let s = ln(x1, y, x2, y, CL.mute, 2); for (let x = x1 + 6; x < x2; x += 14) s += ln(x, y, x - 8, y - 9, CL.dim, 1.5); return s; };
    const block = (x, y, w, h, lab, col = CL.sky) => rc(x, y, w, h, '#0f2236', col, 4) + (lab ? tx(x + w / 2, y + h / 2 + 5, lab, CL.ink, 13, 'middle', 'bold') : '');
    const spring = (x1, y1, x2, y2, n = 8, amp = 8, col = CL.vio) => { const L_ = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / L_, uy = (y2 - y1) / L_, px = -uy, py = ux, pts = [[x1, y1], [x1 + ux * 10, y1 + uy * 10]]; for (let i = 0; i < n; i++) { const t = 10 + (L_ - 20) * (i + 0.5) / n, s_ = i % 2 ? -amp : amp; pts.push([x1 + ux * t + px * s_, y1 + uy * t + py * s_]); } pts.push([x2 - ux * 10, y2 - uy * 10], [x2, y2]); return pl(pts, col, 2); };
    const pulley = (x, y, r, col = CL.mute) => ci(x, y, r, '#0b1220', col, 2) + dot(x, y, 3, col);
    const rope = (x1, y1, x2, y2) => ln(x1, y1, x2, y2, '#cbd5e1', 1.8);
    const arc = (cx, cy, r, a0, a1, col = CL.mute, w = 1.5) => { const n = 24, pts = []; for (let i = 0; i <= n; i++) { const a = (a0 + (a1 - a0) * i / n) * D; pts.push([cx + r * cos(a), cy - r * sin(a)]); } return pl(pts, col, w); };
    const angLab = (cx, cy, r, a0, a1, lab, col = CL.mute) => arc(cx, cy, r, a0, a1, col) + tx(cx + (r + 14) * cos((a0 + a1) / 2 * D), cy - (r + 14) * sin((a0 + a1) / 2 * D) + 4, lab, col, 12);
    const rotArrow = (cx, cy, r, ccw = true, col = CL.vio, lab = '') => { const a0 = ccw ? -40 : 220, a1 = ccw ? 220 : -40; const pts = []; for (let i = 0; i <= 30; i++) { const a = (a0 + (a1 - a0) * i / 30) * D; pts.push([cx + r * cos(a), cy - r * sin(a)]); } const e = pts[pts.length - 1], p = pts[pts.length - 3]; return pl(pts.slice(0, -1), col, 2.2) + svgArrow(+p[0].toFixed(1), +p[1].toFixed(1), +e[0].toFixed(1), +e[1].toFixed(1), col, 2.2) + (lab ? tx(cx + r + 10, cy - r, lab, col, 12, 'start') : ''); };
    const wheel = (x, y, r, col = CL.sky) => ci(x, y, r, '#0f2236', col, 2.5) + dot(x, y, 3.5, col) + ln(x - r * 0.7, y, x + r * 0.7, y, CL.dim, 1) + ln(x, y - r * 0.7, x, y + r * 0.7, CL.dim, 1);
    // caption card: a shell note (pinned to the bottom-right corner of the cropped diagram, kept small, never stretching
    // the crop); sized from its text with room for the shell's 11 px minimum so the words stay inside the box
    const card = (lines, x = 470, y = 40) => { const w = Math.max(200, ...lines.map((l, i) => String(l).length * (i ? 12.5 : 13.5) * 0.66 + 30)), h = 24 + lines.length * 24; return '<g class="ly-note">' + rc(x, y, w, h, '#0b1220', CL.dim, 10) + lines.map((l, i) => tx(x + 14, y + 28 + i * 24, l, i ? CL.mute : CL.ink, i ? 12.5 : 13.5, 'start', i ? 'normal' : 'bold')).join('') + '</g>'; };
    // a graph box: plot(curves, {x0,x1,y0,y1,xl,yl, X0, Y0, W, H})
    function plot(curves, o) {
        const X0 = o.X0 || 80, Y0 = o.Y0 || 40, W = o.W || 560, H = o.H || 260;
        const X = (x) => X0 + W * (x - o.x0) / (o.x1 - o.x0), Y = (y) => Y0 + H - H * (y - o.y0) / (o.y1 - o.y0);
        const yz = o.y0 < 0 && o.y1 > 0 ? Y(0) : Y0 + H;
        let s = ln(X0, yz, X0 + W + 10, yz, CL.mute, 1.5) + ln(X0, Y0 + H, X0, Y0 - 10, CL.mute, 1.5) + tx(X0 + W + 14, yz + 4, o.xl, CL.mute, 12, 'start') + tx(X0, Y0 - 18, o.yl, CL.mute, 12);
        (o.xt || []).forEach(v => { s += ln(X(v), yz - 3, X(v), yz + 3, CL.mute, 1) + tx(X(v), yz + 17, s3(v), CL.mute, 11); });
        (o.yt || []).forEach(v => { s += ln(X0 - 3, Y(v), X0 + 3, Y(v), CL.mute, 1) + tx(X0 - 6, Y(v) + 4, s3(v), CL.mute, 11, 'end'); });
        curves.forEach(cv => { if (cv.pts) s += pl(cv.pts.map(([x, y]) => [X(x), Y(y)]), cv.col || CL.teal, cv.w || 2.5, cv.fill || 'none'); if (cv.lab) s += tx(X(cv.lab[0]), Y(cv.lab[1]), cv.lab[2], cv.col || CL.teal, 12, cv.lab[3] || 'start'); if (cv.dot) s += dot(X(cv.dot[0]), Y(cv.dot[1]), 5, cv.col || CL.amb) + (cv.dot[2] ? tx(X(cv.dot[0]) + 8, Y(cv.dot[1]) - 8, cv.dot[2], cv.col || CL.amb, 12, 'start') : ''); if (cv.vl) s += ln(X(cv.vl[0]), yz, X(cv.vl[0]), Y(cv.vl[1]), CL.dim, 1.5, '4,4'); if (cv.area) s += pl(cv.area.map(([x, y]) => [X(x), Y(y)]), 'none', 0, cv.col || 'rgba(45,212,191,.18)'); });
        return s;
    }
    const fpts = (fn, a, b, n = 60) => Array.from({ length: n + 1 }, (_, i) => { const x = a + (b - a) * i / n; return [x, fn(x)]; });
