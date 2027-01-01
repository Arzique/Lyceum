/* Lyceum Labs: the shared lab screen. Every subject adds its labs with LABS.add({...}) (labs/<subject>.js).
 *
 * A lab is { id, cat, title, desc, course:[ids] (left out = every course), keys, about (html),
 *   ui: [{k,label,min,max,step,v,u} | {k,label,opts:[[value,label]],v} | {k,label,check:true,v} | {k,label,text:true,v} | {act:'Label',run(L)} | {sec:'Heading'} | {note:'text'}],
 *   presets: [[name,{k:v}]], time: 'auto' | 'manual' (has play controls), orbit: true (drag turns the 3D view),
 *   init(L), change(L,k), step(L,dt), draw(L,g), read(L) -> [[label,value,unit]], tasks: [{t, ok(L)}], quiz(L) -> {q,a,u,tol,why} }
 * L.p = control values, L.s = the lab's own state, L.t = time, L.W/L.H = stage size in px, L.C = theme colors. */
window.LABS = (() => {
    const $ = id => document.getElementById(id), LIST = [], TAU = 2 * Math.PI;
    const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
    const clamp = (v, a, b) => Math.max(a, Math.min(b, v)), lerp = (a, b, t) => a + (b - a) * t;
    /* run a bundled library the first time it is needed (see tools/build_app.py) */
    const lib = n => { const e = document.getElementById('lib-' + n); if (e && !lib[n]) { lib[n] = 1; const x = document.createElement('script'); x.textContent = e.textContent; document.head.appendChild(x); e.textContent = ''; } };
    const pick = a => a[Math.floor(Math.random() * a.length)], rnd = (a, b, s = 1) => +(a + Math.round(Math.random() * (b - a) / s) * s).toFixed(6);
    function fmt(v, sig = 3) {
        if (typeof v !== 'number') return v; if (!isFinite(v)) return isNaN(v) ? '–' : v > 0 ? '∞' : '−∞';
        if (Math.abs(v) < 1e-12) return '0'; if (Number.isInteger(v) && Math.abs(v) < 1e5) return String(v).replace('-', '−'); const a = Math.abs(v); let s;
        if (a >= 1e5 || a < 1e-3) { const e = Math.floor(Math.log10(a)), m = v / 10 ** e; s = +m.toPrecision(sig) + ' × 10' + String(e).replace(/./g, c => ({ '-': '⁻', 0: '⁰', 1: '¹', 2: '²', 3: '³', 4: '⁴', 5: '⁵', 6: '⁶', 7: '⁷', 8: '⁸', 9: '⁹' }[c])); }
        else { const d = Math.max(0, sig - 1 - Math.floor(Math.log10(a))); s = v.toFixed(Math.min(d, 6)); if (a >= 1000 && d === 0) s = String(Math.round(v)); }
        return s.replace('-', '−');
    }
    /* ---------- typed math: compile('x^2 sin(3x)', ['x']) -> f(x). Names that are not known throw, unless `free` collects them. ---------- */
    const FN = { sin: Math.sin, cos: Math.cos, tan: Math.tan, sec: x => 1 / Math.cos(x), csc: x => 1 / Math.sin(x), cot: x => 1 / Math.tan(x), asin: Math.asin, acos: Math.acos, atan: Math.atan, arcsin: Math.asin, arccos: Math.acos, arctan: Math.atan, sinh: Math.sinh, cosh: Math.cosh, tanh: Math.tanh, exp: Math.exp, ln: Math.log, log: Math.log10, sqrt: Math.sqrt, cbrt: Math.cbrt, abs: Math.abs, floor: Math.floor, ceil: Math.ceil, sign: Math.sign, step: x => x >= 0 ? 1 : 0, u: x => x >= 0 ? 1 : 0, sinc: x => x ? Math.sin(x) / x : 1 };
    function compile(src, vars = ['x'], free) {
        let s = String(src).replace(/([a-zA-Zθ]+)\s+(?=[a-zA-Zθπ(])/g, (m, n) => n in FN && n !== 'u' ? n + ' ' : n + '*').replace(/\s+/g, '').replace(/[−–]/g, '-').replace(/[×·]/g, '*').replace(/÷/g, '/').replace(/π/g, 'pi').replace(/θ/g, 'theta').replace(/²/g, '^2').replace(/³/g, '^3').replace(/√/g, 'sqrt').replace(/\*\*/g, '^'), i = 0;
        if (!s) throw Error('Type a formula'); const names = Object.keys(FN).sort((a, b) => b.length - a.length), vs = vars.slice().sort((a, b) => b.length - a.length);
        const at = t => s.startsWith(t, i), eat = t => at(t) && (i += t.length, true);
        const wrap = f => { f.ok = 1; return f; };
        function sum() { let a = prod(); for (; ;) { if (eat('+')) { const x = a, y = prod(); a = e => x(e) + y(e); } else if (eat('-')) { const x = a, y = prod(); a = e => x(e) - y(e); } else return a; } }
        function prod() { let a = unary(); for (; ;) { if (eat('*')) { const x = a, y = unary(); a = e => x(e) * y(e); } else if (eat('/')) { const x = a, y = unary(); a = e => x(e) / y(e); } else if (i < s.length && /[a-zA-Z0-9.(|]/.test(s[i]) && !(s[i] === '|' && bar)) { const x = a, y = pow(); a = e => x(e) * y(e); } else return a; } }
        function unary() { if (eat('-')) { const x = unary(); return e => -x(e); } if (eat('+')) return unary(); return pow(); }
        function pow() { const a = atom(); if (eat('^')) { const b = unary(); return e => { const x = a(e), y = b(e); if (x < 0 && Math.abs(y - Math.round(y)) > 1e-9) { const q = 1 / y; if (Math.abs(q - Math.round(q)) < 1e-9 && Math.round(q) % 2) return -Math.pow(-x, y); } return Math.pow(x, y); }; } return a; }
        let bar = 0;
        function atom() {
            if (eat('(')) { const keep = bar; bar = 0; const a = sum(); bar = keep; if (!eat(')') && i < s.length) throw Error('Missing )'); return a; }
            if (at('|') && !bar) { i++; bar = 1; const a = sum(); bar = 0; if (!eat('|')) throw Error('Missing |'); return e => Math.abs(a(e)); }
            let m = /^(\d+\.?\d*|\.\d+)(e[+-]?\d+(?![a-zA-Z(]))?/.exec(s.slice(i)); if (m) { i += m[0].length; const v = +m[0]; return () => v; }
            for (const n of names) if (at(n) && (s[i + n.length] === '(' || (n.length > 2 && !vs.includes(n)) || (n === 'ln' && s[i + 2]))) { if (n === 'u' && s[i + 1] !== '(') continue; i += n.length; const f = FN[n]; let p = null; if (eat('^')) { p = atom(); } const a = at('(') ? atom() : pow(); return p ? e => { const k = p(e); return k === -1 && /^(sin|cos|tan)$/.test(n) ? FN['a' + n](a(e)) : Math.pow(f(a(e)), k); } : e => f(a(e)); }
            for (const v of vs) if (at(v)) { i += v.length; const k = vars.indexOf(v); return e => e[k]; }
            if (eat('pi')) return () => Math.PI; if (at('e')) { i++; return () => Math.E; }
            m = /^[a-zA-Z]/.exec(s.slice(i)); if (m && free) { i++; const n = m[0]; if (!(n in free)) free[n] = 1; return () => free[n]; }
            throw Error(i < s.length ? `Can’t read “${s.slice(i, i + 6)}”` : 'The formula is not finished');
        }
        const f = sum(); if (i < s.length) throw Error(`Can’t read “${s.slice(i, i + 6)}”`);
        return (...a) => f(a);
    }
    function rk4(f, y, t, h) { const n = y.length, k1 = f(t, y), k2 = f(t + h / 2, y.map((v, i) => v + h / 2 * k1[i])), k3 = f(t + h / 2, y.map((v, i) => v + h / 2 * k2[i])), k4 = f(t + h, y.map((v, i) => v + h * k3[i])); const o = new Array(n); for (let i = 0; i < n; i++) o[i] = y[i] + h / 6 * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]); return o; }
    function integral(f, a, b, n = 200) { n += n % 2; const h = (b - a) / n; let s = f(a) + f(b); for (let i = 1; i < n; i++) s += f(a + i * h) * (i % 2 ? 4 : 2); return s * h / 3; }
    function root(f, a, b) { let fa = f(a), fb = f(b); if (fa * fb > 0) return null; for (let i = 0; i < 80; i++) { const m = (a + b) / 2, fm = f(m); if (fa * fm <= 0) { b = m; fb = fm; } else { a = m; fa = fm; } } return (a + b) / 2; }
    /* solve A x = b (small dense systems); null if singular */
    function solve(A, b) { const n = b.length, M = A.map((r, i) => [...r, b[i]]); for (let c = 0; c < n; c++) { let p = c; for (let r = c + 1; r < n; r++) if (Math.abs(M[r][c]) > Math.abs(M[p][c])) p = r; if (Math.abs(M[p][c]) < 1e-11) return null; [M[c], M[p]] = [M[p], M[c]]; for (let r = 0; r < n; r++) if (r !== c) { const k = M[r][c] / M[c][c]; if (k) for (let j = c; j <= n; j++) M[r][j] -= k * M[c][j]; } } return M.map((r, i) => r[n] / r[i]); }
    /* level line of a grid Z[j][i]: list of [x1,y1,x2,y2] in grid units */
    function contour(Z, lv) { const o = [], ny = Z.length, nx = Z[0].length; for (let j = 0; j < ny - 1; j++) for (let i = 0; i < nx - 1; i++) { const a = Z[j][i] - lv, b = Z[j][i + 1] - lv, c = Z[j + 1][i + 1] - lv, d = Z[j + 1][i] - lv; if (!isFinite(a + b + c + d)) continue; const p = []; if (a * b < 0) p.push([i + a / (a - b), j]); if (b * c < 0) p.push([i + 1, j + b / (b - c)]); if (c * d < 0) p.push([i + d / (d - c), j + 1]); if (a * d < 0) p.push([i, j + a / (a - d)]); for (let k = 0; k + 1 < p.length; k += 2) o.push([...p[k], ...p[k + 1]]); } return o; }
    const nice = (span, n) => { const r = span / n, p = 10 ** Math.floor(Math.log10(r)), m = r / p; return (m < 1.5 ? 1 : m < 3.5 ? 2 : m < 7.5 ? 5 : 10) * p; };
    const ticks = (a, b, n = 5) => { const s = nice(b - a || 1, n), o = []; for (let v = Math.ceil(a / s - 1e-9) * s; v <= b + s * 1e-6; v += s) o.push(Math.abs(v) < s * 1e-6 ? 0 : v); return o; };
    const tl = (v, span) => { if (v === 0) return '0'; const a = Math.abs(v); if (a >= 1e5 || a < 1e-3) return fmt(v, 2); const d = span ? Math.max(0, Math.min(4, 1 - Math.floor(Math.log10(span)))) : 3; return String(+v.toFixed(d)).replace('-', '−'); };

    /* ---------- colors: taken from the look the person uses ---------- */
    let COL = null;
    function colors() {
        const st = getComputedStyle(document.documentElement), v = (n, d) => (st.getPropertyValue(n) || '').trim() || d, dark = !document.documentElement.classList.contains('ly-light');
        const P = dark ? ['#64b5f6', '#f5a95c', '#5fd0a5', '#f28b9b', '#b9a3ee', '#e8cf5a'] : ['#1a6fb8', '#b85a06', '#0f7a55', '#bf2f4b', '#6747b8', '#7d6608'];
        return COL = { dark, bg: v('--ly-bg', '#0b0d14'), panel: v('--ly-panel', '#12141d'), ink: v('--ly-ink', '#e8eaf1'), mut: v('--ly-mut', '#8b93a7'), line: v('--ly-line', '#2a2e3b'), soft: v('--ly-soft', '#1a1d29'), acc: v('--ly-acc', '#a78bfa'), onacc: v('--ly-onacc', '#111'),
            blue: P[0], orange: P[1], green: P[2], red: P[3], violet: P[4], yellow: P[5], list: P, grid: dark ? 'rgba(255,255,255,.07)' : 'rgba(10,20,40,.08)', font: v('--ly-body', 'system-ui,sans-serif') };
    }
    const alpha = (c, a) => { const m = /^#([0-9a-f]{6})$/i.exec(c); if (!m) return c.startsWith('rgba') ? c.replace(/[\d.]+\)$/, a + ')') : c; const n = parseInt(m[1], 16); return `rgba(${n >> 16},${n >> 8 & 255},${n & 255},${a})`; };
    const shade = (c, k) => { const m = /^#([0-9a-f]{6})$/i.exec(c); if (!m) return c; const n = parseInt(m[1], 16), f = v => Math.round(k > 0 ? v + (255 - v) * k : v * (1 + k)); return `rgb(${f(n >> 16)},${f(n >> 8 & 255)},${f(n & 255)})`; };

    /* ---------- drawing ---------- */
    function pen(g, C) {
        const G = {
            g, C,
            line(x1, y1, x2, y2, c = C.ink, w = 1.5, dash) { g.beginPath(); g.setLineDash(dash || []); g.moveTo(x1, y1); g.lineTo(x2, y2); g.strokeStyle = c; g.lineWidth = w; g.lineCap = 'round'; g.stroke(); g.setLineDash([]); },
            poly(pts, c = C.ink, w = 2, fill, dash, close) { if (pts.length < 2) return; g.beginPath(); g.setLineDash(dash || []); let on = false; for (const p of pts) { if (!p || !isFinite(p[0]) || !isFinite(p[1])) { on = false; continue; } const y = clamp(p[1], -4000, 6000); on ? g.lineTo(p[0], y) : g.moveTo(p[0], y); on = true; } if (close) g.closePath(); if (fill) { g.fillStyle = fill; g.fill(); } if (c && w) { g.strokeStyle = c; g.lineWidth = w; g.lineJoin = 'round'; g.lineCap = 'round'; g.stroke(); } g.setLineDash([]); },
            circ(x, y, r, fill, c, w = 1.5) { g.beginPath(); g.arc(x, y, Math.max(0, r), 0, TAU); if (fill) { g.fillStyle = fill; g.fill(); } if (c) { g.strokeStyle = c; g.lineWidth = w; g.stroke(); } },
            arc(x, y, r, a, b, c = C.mut, w = 1.5, ccw) { g.beginPath(); g.arc(x, y, Math.max(0, r), a, b, ccw); g.strokeStyle = c; g.lineWidth = w; g.stroke(); },
            rect(x, y, w, h, fill, c, lw = 1.5, r = 0) { g.beginPath(); if (r && g.roundRect) g.roundRect(x, y, w, h, r); else g.rect(x, y, w, h); if (fill) { g.fillStyle = fill; g.fill(); } if (c) { g.strokeStyle = c; g.lineWidth = lw; g.stroke(); } },
            text(s, x, y, o = {}) { if (G.mini && !o.keep) return; g.font = `${o.b ? 600 : 400} ${o.s || 13}px ${C.font}`; g.textAlign = o.a || 'left'; g.textBaseline = o.v || 'alphabetic'; if (o.halo !== false) { g.lineWidth = 4; g.strokeStyle = o.bg || C.panel; g.lineJoin = 'round'; g.globalAlpha = .85; g.strokeText(s, x, y); g.globalAlpha = 1; } g.fillStyle = o.c || C.ink; g.fillText(s, x, y); },
            arrow(x1, y1, x2, y2, c = C.ink, w = 2.5, label, side = 1) {
                const d = Math.hypot(x2 - x1, y2 - y1); if (d < 1.5) return; const a = Math.atan2(y2 - y1, x2 - x1), h = Math.min(4 + w * 2.6, d * .7); G.line(x1, y1, x2 - Math.cos(a) * h * .8, y2 - Math.sin(a) * h * .8, c, w);
                g.beginPath(); g.moveTo(x2, y2); g.lineTo(x2 - h * Math.cos(a - .42), y2 - h * Math.sin(a - .42)); g.lineTo(x2 - h * Math.cos(a + .42), y2 - h * Math.sin(a + .42)); g.closePath(); g.fillStyle = c; g.fill();
                if (label) G.text(label, x2 + Math.cos(a) * 12 + Math.sin(a) * 4 * side, y2 + Math.sin(a) * 12 - Math.cos(a) * 4 * side, { c, b: 1, a: Math.abs(Math.cos(a)) < .4 ? 'center' : Math.cos(a) > 0 ? 'left' : 'right', v: 'middle' });
            },
            spring(x1, y1, x2, y2, c = C.ink, w = 2, coils = 12, amp = 8) { const L = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / L, uy = (y2 - y1) / L, e = Math.min(12, L * .1), p = [[x1, y1]], n = coils * 2; for (let i = 0; i <= n; i++) { const d = e + (L - 2 * e) * i / n, s = i === 0 || i === n ? 0 : i % 2 ? amp : -amp; p.push([x1 + ux * d - uy * s, y1 + uy * d + ux * s]); } p.push([x2, y2]); G.poly(p, c, w); },
            ground(x1, x2, y, c = C.mut) { G.line(x1, y, x2, y, c, 2); g.beginPath(); for (let x = x1 + 6; x < x2; x += 12) { g.moveTo(x, y + 1); g.lineTo(x - 7, y + 8); } g.strokeStyle = alpha(c, .55); g.lineWidth = 1; g.stroke(); },
            pill(s, x, y, o = {}) { if (G.mini) return; g.font = `${o.b === false ? 400 : 600} ${o.s || 12.5}px ${C.font}`; const w = g.measureText(s).width + 16, h = 22, X = o.a === 'center' ? x - w / 2 : o.a === 'right' ? x - w : x; G.rect(X, y - h / 2, w, h, o.fill || C.soft, o.line || C.line, 1, 7); g.fillStyle = o.c || C.ink; g.textAlign = 'left'; g.textBaseline = 'middle'; g.fillText(s, X + 8, y + .5); },
            dim(x1, y1, x2, y2, s, off = 0, c = C.mut) { const a = Math.atan2(y2 - y1, x2 - x1), nx = -Math.sin(a) * off, ny = Math.cos(a) * off; const A = [x1 + nx, y1 + ny], B = [x2 + nx, y2 + ny]; if (off) { G.line(x1, y1, A[0], A[1], alpha(c, .5), 1); G.line(x2, y2, B[0], B[1], alpha(c, .5), 1); } G.line(...A, ...B, c, 1); [[A, a], [B, a + Math.PI]].forEach(([p, t]) => { G.line(p[0], p[1], p[0] + 7 * Math.cos(t + .4), p[1] + 7 * Math.sin(t + .4), c, 1); G.line(p[0], p[1], p[0] + 7 * Math.cos(t - .4), p[1] + 7 * Math.sin(t - .4), c, 1); }); G.text(s, (A[0] + B[0]) / 2, (A[1] + B[1]) / 2, { a: 'center', v: 'middle', s: 12, c }); },
            clip(x, y, w, h, f) { g.save(); g.beginPath(); g.rect(x, y, w, h); g.clip(); try { f(); } finally { g.restore(); } },
            /* plot({x,y,w,h, xr,yr, xl,yl, title, series:[{f|pts,c,name,dash,w,fill}], marks:[{x,y,c,t}], grid}) -> {X,Y,ix,iy} */
            plot(o) {
                const S = (o.series || []).filter(Boolean), ml = o.yl || o.ynum !== false ? 46 : 12, mb = o.xl ? 34 : 22, mt = o.title || S.some(s => s.name) ? 26 : 10, mr = 12;
                const x0 = o.x + ml, y0 = o.y + mt, w = o.w - ml - mr, h = o.h - mt - mb; let xr = o.xr, yr = o.yr; if (w < 20 || h < 20) return { X: v => v, Y: v => v, ix: v => v, iy: v => v };
                if (!xr) { let a = Infinity, b = -Infinity; S.forEach(s => (s.pts || []).forEach(p => { if (p && isFinite(p[0])) { a = Math.min(a, p[0]); b = Math.max(b, p[0]); } })); if (!(b > a)) { a = isFinite(a) ? a : 0; b = a + 1; } xr = [a, b]; }
                const data = S.map(s => { if (s.pts) return s.pts; const n = Math.max(60, Math.round(w / 2)), p = []; for (let i = 0; i <= n; i++) { const x = lerp(xr[0], xr[1], i / n); p.push([x, s.f(x)]); } return p; });
                if (!yr) { const v = []; data.forEach((d, i) => { if (S[i].noscale) return; d.forEach(p => { if (p && isFinite(p[1]) && p[0] >= xr[0] && p[0] <= xr[1]) v.push(p[1]); }); }); v.sort((a, b) => a - b); let a = v[0] ?? -1, b = v[v.length - 1] ?? 1; if (o.zero !== false) { a = Math.min(a, 0); b = Math.max(b, 0); } if (b - a < 1e-9) { a -= 1; b += 1; } const pd = (b - a) * .08; yr = [a === 0 ? 0 : a - pd, b === 0 ? 0 : b + pd]; }
                const X = v => x0 + (v - xr[0]) / (xr[1] - xr[0]) * w, Y = v => y0 + h - (v - yr[0]) / (yr[1] - yr[0]) * h, ix = p => xr[0] + (p - x0) / w * (xr[1] - xr[0]), iy = p => yr[0] + (y0 + h - p) / h * (yr[1] - yr[0]);
                G.rect(x0, y0, w, h, o.bg || null, C.line, 1);
                const xt = ticks(xr[0], xr[1], o.nx || Math.max(3, Math.round(w / 85))), yt = ticks(yr[0], yr[1], o.ny || Math.max(2, Math.round(h / 52)));
                if (o.grid !== false) { xt.forEach(v => G.line(X(v), y0, X(v), y0 + h, C.grid, 1)); yt.forEach(v => G.line(x0, Y(v), x0 + w, Y(v), C.grid, 1)); }
                if (yr[0] < 0 && yr[1] > 0) G.line(x0, Y(0), x0 + w, Y(0), alpha(C.mut, .6), 1); if (xr[0] < 0 && xr[1] > 0) G.line(X(0), y0, X(0), y0 + h, alpha(C.mut, .6), 1);
                if (o.xnum !== false) xt.forEach(v => G.text(o.xfmt ? o.xfmt(v) : tl(v, xr[1] - xr[0]), X(v), y0 + h + 14, { a: 'center', s: 11, c: C.mut, halo: false }));
                if (o.ynum !== false) yt.forEach(v => G.text(o.yfmt ? o.yfmt(v) : tl(v, yr[1] - yr[0]), x0 - 6, Y(v), { a: 'right', v: 'middle', s: 11, c: C.mut, halo: false }));
                if (o.xl) G.text(o.xl, x0 + w / 2, y0 + h + 29, { a: 'center', s: 12, c: C.mut, halo: false });
                let lx = x0; if (o.title) { G.text(o.title, x0, o.y + 16, { s: 12.5, b: 1, halo: false }); g.font = `600 12.5px ${C.font}`; lx += g.measureText(o.title).width + 16; } else if (o.yl) { G.text(o.yl, x0, o.y + 16, { s: 12, c: C.mut, halo: false }); g.font = `400 12px ${C.font}`; lx += g.measureText(o.yl).width + 16; }
                G.clip(x0, y0, w, h, () => { if (o.under) o.under({ X, Y, x0, y0, w, h }); S.forEach((s, i) => { const pts = data[i].map(p => p && [X(p[0]), Y(p[1])]); if (s.fill) { const z = Y(clamp(0, yr[0], yr[1])); const q = pts.filter(p => p && isFinite(p[1])); if (q.length) G.poly([[q[0][0], z], ...q, [q[q.length - 1][0], z]], null, 0, s.fill); } if (s.dots) pts.forEach(p => p && G.circ(p[0], p[1], s.dots, s.c || C.list[i % 6])); if (!s.dots || s.w) G.poly(pts, s.c || C.list[i % 6], s.w || 2, null, s.dash); }); });
                (o.marks || []).forEach(m => { const mx = X(m.x), my = Y(m.y ?? 0); if (mx < x0 - 1 || mx > x0 + w + 1) return; if (m.y === undefined || m.v) G.line(mx, y0, mx, y0 + h, m.c || C.acc, 1.2, [4, 4]); if (m.y !== undefined) G.circ(mx, clamp(my, y0, y0 + h), m.r || 4.5, m.c || C.acc, C.panel, 1.5); if (m.t) G.text(m.t, mx + (mx > x0 + w - 70 ? -8 : 8), m.y === undefined ? y0 + 14 : clamp(my, y0 + 24, y0 + h - 4) - 12, { s: 12, c: m.c || C.ink, b: 1, a: mx > x0 + w - 70 ? 'right' : 'left' }); });
                if (S.filter(s => s.name).length) S.forEach((s, i) => { if (!s.name || G.mini) return; const c = s.c || C.list[i % 6]; g.font = `500 12px ${C.font}`; const tw = g.measureText(s.name).width; if (lx + tw + 24 > x0 + w + 8) return; G.line(lx, o.y + 12, lx + 14, o.y + 12, c, 2.5, s.dash); G.text(s.name, lx + 19, o.y + 16, { s: 12, c: C.ink, halo: false }); lx += tw + 34; });
                return { X, Y, ix, iy, x0, y0, w, h, xr, yr };
            }
        };
        return G;
    }
    /* ---------- a small 3D scene, drawn back to front ---------- */
    function scene(L, o = {}) {
        const C = L.C, cam = L.cam, k = (o.scale || 1) * cam.zoom * Math.min(L.W, L.H) * .11, cx = o.cx ?? L.W / 2, cy = o.cy ?? L.H / 2, ca = Math.cos(cam.az), sa = Math.sin(cam.az), ce = Math.cos(cam.el), se = Math.sin(cam.el), at = o.at || [0, 0, 0], items = [], g = L.pen;
        const p3 = ([x, y, z]) => { x -= at[0]; y -= at[1]; z -= at[2]; const u = -x * sa + y * ca, d = x * ca + y * sa, v = z * ce - d * se, w = d * ce + z * se, f = o.flat ? 1 : 1 / (1 - w * .018 / Math.max(.2, o.scale || 1) * Math.min(1, (o.scale || 1))); return [cx + u * k * f, cy - v * k * f, w]; };
        const light = (() => { const v = [.35, -.45, .82]; return v; })();
        const S = {
            p3, k,
            quad(pts, c, o2 = {}) { const q = pts.map(p3); if (q.some(a => !isFinite(a[0]) || !isFinite(a[1]))) return; const a = pts[0], b = pts[1], d = pts[pts.length - 1], U = [b[0] - a[0], b[1] - a[1], b[2] - a[2]], V = [d[0] - a[0], d[1] - a[1], d[2] - a[2]], N = [U[1] * V[2] - U[2] * V[1], U[2] * V[0] - U[0] * V[2], U[0] * V[1] - U[1] * V[0]], M = o2.n, n = M ? 1 : Math.hypot(...N) || 1, l = M ? Math.max(0, (M[0] * light[0] + M[1] * light[1] + M[2] * light[2])) * .8 + .2 * Math.abs(M[2]) : Math.abs((N[0] * light[0] + N[1] * light[1] + N[2] * light[2]) / n); const col = o2.raw ? c : shade(c, lerp(-.5, .28, l)); items.push([q.reduce((s, a) => s + a[2], 0) / q.length + (o2.bias || 0), () => { const x = g.g; x.globalAlpha = o2.a ?? 1; g.poly(q, o2.edge === undefined ? col : o2.edge, o2.ew ?? .6, col, null, true); x.globalAlpha = 1; }]); },
            line(a, b, c = C.ink, w = 1.5, dash, bias = 0) { const p = p3(a), q = p3(b); if (!isFinite(p[0] + q[0] + p[1] + q[1])) return; items.push([(p[2] + q[2]) / 2 + bias, () => g.line(p[0], p[1], q[0], q[1], c, w, dash)]); },
            path(pts, c = C.ink, w = 2, bias = .02, dash) { for (let i = 1; i < pts.length; i++) if (pts[i] && pts[i - 1]) S.line(pts[i - 1], pts[i], c, w, dash, bias); },
            arrow(a, b, c = C.ink, w = 2.5, label, bias = .05) { const p = p3(a), q = p3(b); items.push([(p[2] + q[2]) / 2 + bias, () => g.arrow(p[0], p[1], q[0], q[1], c, w, label)]); },
            ball(a, r, c, o2 = {}) { const p = p3(a), f = o2.px ? r : r * k; items.push([p[2] + (o2.bias || 0), () => { const x = g.g; if (o2.flat || f < 5) { g.circ(p[0], p[1], f, c, o2.edge); return; } const gr = x.createRadialGradient(p[0] - f * .35, p[1] - f * .4, f * .1, p[0], p[1], f); gr.addColorStop(0, shade(c, .5)); gr.addColorStop(.55, c); gr.addColorStop(1, shade(c, -.45)); x.globalAlpha = o2.a ?? 1; g.circ(p[0], p[1], f, gr, o2.edge, 1); x.globalAlpha = 1; if (o2.t) g.text(o2.t, p[0], p[1] + 1, { a: 'center', v: 'middle', s: o2.ts || Math.max(10, f * .8), c: o2.tc || '#10131c', b: 1, halo: false }); }]); },
            text(s, a, o2 = {}) { const p = p3(a); items.push([o2.bias ?? 50, () => g.text(s, p[0] + (o2.dx || 0), p[1] + (o2.dy || 0), Object.assign({ a: 'center', v: 'middle' }, o2))]); },
            axes(r = 3, n = ['x', 'y', 'z'], neg) { [[1, 0, 0], [0, 1, 0], [0, 0, 1]].forEach((d, i) => { const e = d.map(v => v * r); if (neg) S.line(d.map(v => -v * r), [0, 0, 0], alpha(C.mut, .5), 1, [4, 4]); S.arrow([0, 0, 0], e, C.mut, 1.4); S.text(n[i], d.map(v => v * r * 1.08), { c: C.mut, b: 1, s: 13 }); }); },
            surf(f, [u0, u1], [v0, v1], nu, nv, c, o2 = {}) { const P = []; for (let i = 0; i <= nu; i++) { P.push([]); for (let j = 0; j <= nv; j++) P[i].push(f(lerp(u0, u1, i / nu), lerp(v0, v1, j / nv))); } for (let i = 0; i < nu; i++) for (let j = 0; j < nv; j++) { const q = [P[i][j], P[i + 1][j], P[i + 1][j + 1], P[i][j + 1]]; if (q.some(p => !p || p.some(v => !isFinite(v) || Math.abs(v) > 60))) continue; S.quad(q, typeof c === 'function' ? c(q) : c, Object.assign({ edge: o2.mesh === false ? undefined : alpha(C.dark ? '#000000' : '#ffffff', .25) }, o2)); } },
            draw() { items.sort((a, b) => a[0] - b[0]); items.forEach(i => i[1]()); }
        };
        return S;
    }

    /* ---------- one running lab ---------- */
    function make(def, mini) {
        const L = { def, p: {}, s: {}, t: 0, mini: !!mini, playing: false, speed: 1, C: COL || colors(), cam: { az: -.9, el: .45, zoom: 1 }, handles: [], done: {} };
        (def.ui || []).forEach(u => { if (u.k) L.p[u.k] = u.v; });
        if (def.cam) Object.assign(L.cam, def.cam);
        L.set = (k, v) => { L.p[k] = v; if (!mini) syncUI(k); if (def.change) def.change(L, k); L.redraw(); };
        L.redraw = () => { if (!mini && cur === L) queue(); };
        L.handle = (x, y, move, o = {}) => { if (mini) return; L.handles.push({ x, y, move, r: o.r || 16, cursor: o.cursor || 'grab', up: o.up, down: o.down }); if (!o.hide) { const on = L.hot === L.handles.length - 1; L.pen.circ(x, y, on ? 9 : 7, alpha(o.c || L.C.acc, on ? .45 : .25), o.c || L.C.acc, 2); } };
        /* world box -> stage, same scale both ways, y up. box = [x0,y0,w,h] in px (whole stage by default) */
        L.fit = (xr, yr, o = {}) => { const [bx, by, bw, bh] = o.box || [0, 0, L.W, L.H], pad = o.pad ?? 24, s = Math.min((bw - 2 * pad) / (xr[1] - xr[0]), (bh - 2 * pad) / (yr[1] - yr[0])), ox = bx + bw / 2 - s * (xr[0] + xr[1]) / 2, oy = by + bh / 2 + s * (yr[0] + yr[1]) / 2; return { s, X: x => ox + s * x, Y: y => oy - s * y, ix: p => (p - ox) / s, iy: p => (oy - p) / s, P: (x, y) => [ox + s * x, oy - s * y] }; };
        L.scene = o => scene(L, o); L.msg = (s, k) => { if (!mini) note(s, k); };
        if (def.init) def.init(L);
        return L;
    }
    function paint(L, cv, W, H, dpr) {
        if (cv.width !== Math.round(W * dpr) || cv.height !== Math.round(H * dpr)) { cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr); }
        const g = cv.getContext('2d'); g.setTransform(dpr, 0, 0, dpr, 0, 0); g.clearRect(0, 0, W, H); L.W = W; L.H = H; L.C = COL || colors(); L.pen = pen(g, L.C); L.pen.mini = L.mini; L.handles = []; L.def.draw(L, L.pen);
    }

    /* ---------- the screen ---------- */
    let box, cur = null, raf = 0, last = 0, filter = 'course', acc = 0, UIEL = {}, drag = null, noteT = 0, quizQ = null, onlyCat = '', find = '';
    const KEY = 'ly_labs', store = () => { try { return JSON.parse(localStorage.getItem(KEY) || '{}'); } catch (e) { return {}; } }, keep = o => { try { localStorage.setItem(KEY, JSON.stringify(Object.assign(store(), o))); } catch (e) { } };
    const course = () => { try { const c = (window.LY_AD.courses() || []).find(x => x.cur); return c ? c.id : ''; } catch (e) { return ''; } };
    const still = () => document.documentElement.classList.contains('ly-still');
    const fits = (d, c) => !d.course || !c || d.course.includes(c);
    const ICON = { back: '<path d="M15 5l-7 7 7 7"/>', play: '<path d="M8 5.5v13l10.5-6.5z" fill="currentColor"/>', pause: '<path d="M8 5.5v13M16 5.5v13"/>', step: '<path d="M6 5.5v13l8-6.5zM18 5.5v13"/>', reset: '<path d="M4.5 12a7.5 7.5 0 1 0 2.4-5.5M4.5 4.5v4h4"/>', info: '<circle cx="12" cy="12" r="8.5"/><path d="M12 11v5M12 7.8v.2"/>', check: '<path d="M5 12.5l4.5 4.5L19 7.5"/>' };
    const ic = n => `<svg viewBox="0 0 24 24" aria-hidden="true">${ICON[n]}</svg>`;
    function build() {
        if (box) return; box = document.createElement('div'); box.id = 'labs'; box.hidden = true; document.body.appendChild(box);
        new MutationObserver(() => { if (box.hidden) return; clearTimeout(build.t); build.t = setTimeout(() => { colors(); if (cur) queue(); else if (!box.hidden) thumbs(true); }, 60); }).observe(document.documentElement, { attributes: true, attributeFilter: ['style', 'class'] });
        window.addEventListener('resize', () => { if (cur) queue(); });
        document.addEventListener('keydown', e => { if (box.hidden || !cur || document.querySelector('.ly-modal,#ly-modal')) return; if (/INPUT|TEXTAREA|SELECT|MATH-FIELD/.test(e.target.tagName)) return; if (e.key === ' ' && cur.def.time) { e.preventDefault(); play(!cur.playing); } else if (e.key === 'Escape') { e.stopPropagation(); index(); } }, true);
    }
    function open(id) { build(); colors(); box.hidden = false; const d = id && LIST.find(x => x.id === id); if (d) run(d); else index(); }
    function close() { if (!box) return; stop(); box.hidden = true; }
    function stop() { if (cur && cur.def.leave) cur.def.leave(cur); cur = null; cancelAnimationFrame(raf); raf = 0; drag = null; }
    const visible = () => { const c = course(); return LIST.filter(d => filter === 'all' || fits(d, c)); };
    function index() {
        stop(); const c = course(), here = LIST.filter(d => fits(d, c)).length; if (!here) filter = 'all'; else if (here === LIST.length) filter = 'course';
        box.innerHTML = `<div class="lb-top"><div><h2>Labs</h2><p>Move things, change numbers and watch what happens.</p></div><div class="lb-tools">${here && here < LIST.length ? `<div class="lb-seg" role="tablist"><button data-f="course">This course</button><button data-f="all">All ${LIST.length}</button></div>` : ''}<input id="lb-find" type="search" placeholder="Find a lab" aria-label="Find a lab" value="${esc(find)}"></div></div><div class="lb-list" id="lb-list"></div>`;
        box.querySelectorAll('[data-f]').forEach(b => b.onclick = () => { filter = b.dataset.f; fill(); });
        $('lb-find').oninput = e => { find = e.target.value; fill(); }; fill();
    }
    function fill() {
        box.querySelectorAll('[data-f]').forEach(b => b.classList.toggle('on', b.dataset.f === filter));
        const q = find.trim().toLowerCase(), list = (q ? LIST : visible()).filter(d => !q || q.split(/\s+/).every(w => (d.title + ' ' + d.desc + ' ' + d.cat + ' ' + (d.keys || '')).toLowerCase().includes(w))), cats = [...new Set(list.map(d => d.cat))], done = store().done || {};
        $('lb-list').innerHTML = cats.length ? cats.map(k => `<section><h3>${esc(k)}</h3><div class="lb-grid">${list.filter(d => d.cat === k).map(d => { const n = (d.tasks || []).length, m = (done[d.id] || []).length; return `<button class="lb-card" data-id="${d.id}"><canvas data-th="${d.id}"></canvas><span><b>${esc(d.title)}</b><small>${esc(d.desc)}</small>${n && m ? `<em>${m === n ? 'All tasks done' : m + ' of ' + n + ' tasks done'}</em>` : ''}</span></button>`; }).join('')}</div></section>`).join('') : `<p class="lb-none">No lab matches “${esc(find)}”.</p>`;
        box.querySelectorAll('.lb-card').forEach(b => b.onclick = () => run(LIST.find(d => d.id === b.dataset.id))); thumbs();
    }
    /* thumbnails are the labs themselves, drawn once at a small size */
    function thumbs(again) {
        const todo = [...box.querySelectorAll('canvas[data-th]')]; if (again) todo.forEach(c => delete c.dataset.ok);
        const io = new IntersectionObserver(es => es.forEach(e => { if (!e.isIntersecting) return; io.unobserve(e.target); const cv = e.target; if (cv.dataset.ok) return; cv.dataset.ok = 1; setTimeout(() => thumb(cv), 0); }), { root: $('lb-list'), rootMargin: '150px' }); todo.forEach(c => io.observe(c));
    }
    function thumb(cv) {
        const d = LIST.find(x => x.id === cv.dataset.th), W = 560, H = 300; if (!d || !cv.isConnected) return;
        try { const L = make(d, true); L.W = W; L.H = H; L.pen = pen(cv.getContext('2d'), L.C); if (d.thumb) d.thumb(L); const n = d.thumbT ?? 1.5; if (d.step && d.time) for (let i = 0; i < n * 60; i++) { L.t += 1 / 60; d.step(L, 1 / 60); } if (d.dom && !d.draw) { paint({ ...L, def: { draw: d.mini || (() => { }) } }, cv, W, H, 1); } else paint(L, cv, W, H, 1); } catch (e) { cv.dataset.err = e.message; }
    }
    function run(d) {
        stop(); quizQ = null; cur = make(d); const L = cur; keep({ last: d.id }); L.done = new Set(((store().done || {})[d.id]) || []);
        box.innerHTML = `<div class="lb-top lab"><button class="lb-ib" id="lb-back" aria-label="All labs">${ic('back')}</button><div><h2>${esc(d.title)}</h2></div><div class="lb-tools">${d.time ? `<div class="lb-play"><button class="lb-ib" id="lb-go" aria-label="Play"></button><button class="lb-ib" id="lb-step" aria-label="One step">${ic('step')}</button><button class="lb-ib" id="lb-re" aria-label="Start over">${ic('reset')}</button><select id="lb-sp" aria-label="Speed"><option value=".1">0.1×</option><option value=".25">0.25×</option><option value=".5">0.5×</option><option value="1" selected>1×</option><option value="2">2×</option><option value="4">4×</option></select></div>` : `<button class="lb-ib" id="lb-re" aria-label="Start over">${ic('reset')}</button>`}</div></div>
            <div class="lb-body"><div class="lb-stage" id="lb-stage">${d.dom ? '<div id="lb-dom"></div>' : ''}${d.draw ? `<canvas id="lb-cv" tabindex="0" aria-label="${esc(d.title)}"></canvas>` : ''}<div class="lb-note" id="lb-note" role="status"></div></div><aside class="lb-side" id="lb-side"></aside></div>`;
        $('lb-back').onclick = index; $('lb-re').onclick = () => reset(); if (d.time) { $('lb-go').onclick = () => play(!cur.playing); $('lb-step').onclick = () => { play(false); tick(1 / 30); queue(); }; $('lb-sp').onchange = e => { cur.speed = +e.target.value; }; }
        side(); if (d.draw) wire($('lb-cv')); if (d.dom) d.dom(L, $('lb-dom')); if (d.time) play(d.time === 'auto' && !still()); queue(); if (!d.time) live();
    }
    function reset(hook) { const d = cur.def, keepP = Object.assign({}, cur.p), was = cur.playing, n = cur.done, cam = cur.cam; if (d.leave) d.leave(cur); cur = make(d); cur.done = n; cur.cam = cam; if (!d.freshReset || hook) { Object.assign(cur.p, keepP); cur.s = {}; if (hook) hook(cur); if (d.init) d.init(cur); } else side(); cur.speed = $('lb-sp') ? +$('lb-sp').value : 1; if (d.dom) { $('lb-dom').innerHTML = ''; d.dom(cur, $('lb-dom')); } if (d.time) play(was || d.time === 'auto' && !still()); queue(); }
    function play(on) { if (!cur) return; cur.playing = on; const b = $('lb-go'); if (b) { b.innerHTML = ic(on ? 'pause' : 'play'); b.setAttribute('aria-label', on ? 'Pause' : 'Play'); b.classList.toggle('on', on); } last = performance.now(); queue(); }
    function tick(dt) { const d = cur.def; cur.t += dt; if (d.step && d.step(cur, dt) === false) play(false); }
    function queue() { if (!raf) raf = requestAnimationFrame(frame); }
    function frame(now) {
        raf = 0; const L = cur; if (!L || box.hidden) return; const dt = Math.min(.05, (now - last) / 1000); last = now;
        if (L.playing) { tick(dt * L.speed); if (!cur) return; }
        const cv = $('lb-cv'); if (cv) { const st = $('lb-stage').getBoundingClientRect(); if (st.width > 10) { try { paint(L, cv, st.width, st.height, Math.min(2, window.devicePixelRatio || 1)); } catch (e) { if (!L.err) { L.err = 1; console.error('[labs] ' + L.def.id, e); } } } }
        if (!frame.r || now - frame.r > 90 || !L.playing) { frame.r = now; readout(); }
        if (L.playing || L.busy) queue();
    }
    function live() { clearInterval(live.t); live.t = setInterval(() => { if (!cur || box.hidden) return clearInterval(live.t); tasks(); }, 400); }
    const row = u => {
        if (u.sec) return `<h4>${esc(u.sec)}</h4>`; if (u.note) return `<p class="lb-hint">${u.note}</p>`; if (u.act) return `<button class="ly-btn sm" data-act="${esc(u.act)}">${esc(u.act)}</button>`;
        if (u.opts) return !u.list && u.opts.length < 5 && u.opts.every(o => o[1].length < 16) && u.opts.reduce((s, o) => s + o[1].length, 0) < 38 ? `<div class="lb-row" data-k="${u.k}"><label>${u.label}</label><div class="lb-seg">${u.opts.map(o => `<button data-v="${esc(o[0])}">${o[1]}</button>`).join('')}</div></div>` : `<div class="lb-row" data-k="${u.k}"><label>${u.label}</label><select>${u.opts.map(o => `<option value="${esc(o[0])}">${esc(o[1])}</option>`).join('')}</select></div>`;
        if (u.check) return `<label class="lb-check" data-k="${u.k}"><input type="checkbox"><span>${u.label}</span></label>`;
        if (u.text) return `<div class="lb-row" data-k="${u.k}"><label>${u.label}</label><input class="lb-text" type="text" spellcheck="false" autocomplete="off"><i class="lb-err"></i></div>`;
        return `<div class="lb-row" data-k="${u.k}"><label>${u.label}</label><span class="lb-num"><input type="text" inputmode="decimal" aria-label="${esc(String(u.label).replace(/<[^>]+>/g, ''))}"><i>${u.u || ''}</i></span><input type="range" min="0" max="1000" aria-hidden="true" tabindex="-1"></div>`;
    };
    const r2v = (u, r) => { r /= 1000; const v = u.log ? u.min * (u.max / u.min) ** r : u.min + (u.max - u.min) * r; return u.log ? +v.toPrecision(3) : +(Math.round((v - u.min) / (u.step || 1e-9)) * (u.step || 1e-9) + u.min).toFixed(8); };
    const v2r = (u, v) => 1000 * (u.log ? Math.log(v / u.min) / Math.log(u.max / u.min) : (v - u.min) / (u.max - u.min));
    function side() {
        const d = cur.def, L = cur, el = $('lb-side');
        el.innerHTML = `${d.presets ? `<div class="lb-row"><label>Set up</label><select id="lb-pre"><option value="">Choose…</option>${d.presets.map((p, i) => `<option value="${i}">${esc(p[0])}</option>`).join('')}</select></div>` : ''}<div class="lb-ui" id="lb-ui"></div><div class="lb-read" id="lb-read"></div>${(d.tasks || []).length ? `<div class="lb-card2"><h4>Try this</h4><ol class="lb-tasks" id="lb-tasks">${d.tasks.map((t, i) => `<li data-i="${i}"><span>${ic('check')}</span><div>${t.t}</div></li>`).join('')}</ol></div>` : ''}${d.quiz ? `<div class="lb-card2" id="lb-quiz"></div>` : ''}${d.about ? `<details class="lb-card2 lb-about" ${d.tasks ? '' : 'open'}><summary>${d.aboutTitle || 'What is going on'}</summary><div>${d.about}</div></details>` : ''}`;
        const pre = $('lb-pre'); if (pre) pre.onchange = () => { if (pre.value === '') return; const i = +pre.value, o = d.presets[i][1]; if (d.dom) { Object.assign(cur.p, typeof o === 'function' ? o(cur) : o); syncUI(); if (d.preset) d.preset(cur, i); if (typeof o !== 'function') reset(); controls(); queue(); return; } reset(L => { Object.assign(L.p, typeof o === 'function' ? o(L) : o); if (d.preset) d.preset(L, i); }); controls(); syncUI(); };
        controls(); if (d.quiz) quiz(); tasks(true);
    }
    /* draws the control rows; a lab can pass a new list with L.def.ui and call LABS.ui() */
    function controls() {
        const el = $('lb-ui'); if (!el || !cur) return; el.innerHTML = (cur.def.ui || []).filter(u => !u.when || u.when(cur.p)).map(row).join('').replace(/(?:<button class="ly-btn sm" data-act[^]*?<\/button>)+/g, m => `<div class="lb-acts">${m}</div>`); UIEL = {};
        const acts = (cur.def.ui || []).filter(u => u.act);
        el.querySelectorAll('[data-act]').forEach(b => b.onclick = () => { acts.find(u => u.act === b.dataset.act).run(cur); syncUI(); cur && cur.redraw(); });
        el.querySelectorAll('[data-k]').forEach(r => {
            const u = cur.def.ui.find(x => x.k === r.dataset.k); UIEL[u.k] = r; const num = r.querySelector('.lb-num input'), rg = r.querySelector('input[type=range]'), sel = r.querySelector('select'), tx = r.querySelector('.lb-text'), ck = r.querySelector('input[type=checkbox]');
            const put = v => { const re = cur.def.ui.some(x => x.when); cur.set(u.k, v); if (re) { const a = document.activeElement, kk = a && a.closest && a.closest('[data-k]'); if (!(kk && a.type === 'range')) controls(); } if (!cur.playing) queue(); };
            if (rg) { rg.oninput = () => put(r2v(u, +rg.value)); num.onchange = () => { let v = parseFloat(num.value.replace('−', '-')); if (!isFinite(v)) v = cur.p[u.k]; put(clamp(v, u.hmin ?? u.min, u.hmax ?? u.max)); }; num.onkeydown = e => { if (e.key === 'Enter') num.blur(); const s = (u.step || (u.max - u.min) / 100) * (e.shiftKey ? 10 : 1); if (e.key === 'ArrowUp' || e.key === 'ArrowDown') { e.preventDefault(); put(+clamp(cur.p[u.k] + (e.key === 'ArrowUp' ? s : -s), u.min, u.max).toFixed(8)); } }; }
            if (sel) sel.onchange = () => put(isNaN(+sel.value) || sel.value === '' ? sel.value : +sel.value); if (ck) ck.onchange = () => put(ck.checked);
            r.querySelectorAll('.lb-seg button').forEach(b => b.onclick = () => { const o = u.opts.find(o => String(o[0]) === b.dataset.v); put(o[0]); });
            if (tx) tx.oninput = () => { const e = r.querySelector('.lb-err'); try { if (u.parse) u.parse(tx.value); e.textContent = ''; r.classList.remove('bad'); cur.p[u.k] = tx.value; if (cur.def.change) cur.def.change(cur, u.k); queue(); } catch (x) { e.textContent = x.message; r.classList.add('bad'); } };
        });
        syncUI();
    }
    function syncUI(k) {
        if (!cur) return; Object.entries(UIEL).forEach(([n, r]) => {
            if (k && n !== k) return; const u = cur.def.ui.find(x => x.k === n), v = cur.p[n]; if (!u) return;
            const num = r.querySelector('.lb-num input'), rg = r.querySelector('input[type=range]'), sel = r.querySelector('select'), tx = r.querySelector('.lb-text'), ck = r.querySelector('input[type=checkbox]');
            if (rg) { if (document.activeElement !== num) num.value = u.fmt ? u.fmt(v) : String(+(+v).toPrecision(5)); if (document.activeElement !== rg) rg.value = clamp(v2r(u, v), 0, 1000); rg.style.setProperty('--f', clamp(v2r(u, v) / 10, 0, 100) + '%'); }
            if (sel) sel.value = String(v); if (ck) ck.checked = !!v; if (tx && document.activeElement !== tx) tx.value = v; r.querySelectorAll('.lb-seg button').forEach(b => b.classList.toggle('on', b.dataset.v === String(v)));
        });
    }
    function readout() {
        const el = $('lb-read'), d = cur.def; if (!el) return; if (d.read) { let r = []; try { r = d.read(cur).filter(Boolean); } catch (e) { if (!cur.err) { cur.err = 1; console.error('[labs] read ' + d.id, e); } }
            if (el.children.length !== r.length || r.some((x, i) => el.children[i].firstChild.innerHTML !== x[0] && el.children[i].dataset.l !== x[0])) el.innerHTML = r.map(x => `<div data-l="${esc(x[0])}"><span>${x[0]}</span><b></b></div>`).join('');
            r.forEach((x, i) => { const b = el.children[i].lastChild, t = (typeof x[1] === 'number' ? fmt(x[1]) : x[1]) + (x[2] ? ' ' + x[2] : ''); if (b.innerHTML !== t) b.innerHTML = t; }); }
        tasks();
    }
    function tasks(first) {
        const d = cur && cur.def; if (!d || !d.tasks || !$('lb-tasks')) return; let hit = false;
        d.tasks.forEach((t, i) => { const li = $('lb-tasks').children[i]; if (cur.done.has(i)) { li.classList.add('ok'); return; } if (first) return; let ok = false; try { ok = t.ok(cur); } catch (e) { } if (ok) { cur.done.add(i); li.classList.add('ok'); hit = true; } });
        if (hit) { const s = store().done || {}; s[d.id] = [...cur.done]; keep({ done: s }); }
    }
    function quiz() {
        const el = $('lb-quiz'); if (!el) return; quizQ = cur.def.quiz(cur); const q = quizQ;
        el.innerHTML = `<h4>Work it out</h4><p>${q.q}</p><div class="lb-ans"><input type="text" inputmode="decimal" aria-label="Your answer"><i>${q.u || ''}</i><button class="ly-btn sm pri">Check</button></div><div class="lb-fb" role="status"></div>${q.set ? '<button class="ly-btn sm ghost lb-set">Set this up in the lab</button>' : ''}`;
        const inp = el.querySelector('input'), fb = el.querySelector('.lb-fb'); let tries = 0;
        const go = () => { let v = NaN; try { v = window.PCalc && PCalc.num ? PCalc.num(inp.value) : compile(inp.value, [])(); } catch (e) { v = parseFloat(inp.value); } if (!isFinite(v)) { fb.textContent = 'Type a number.'; return; } const ok = Math.abs(v - q.a) <= Math.max(Math.abs(q.a) * (q.tol || .03), 1e-9); tries++; fb.className = 'lb-fb ' + (ok ? 'ok' : 'no'); fb.innerHTML = ok ? `Right. ${q.why || ''} <a href="#">Another one</a>` : tries < 2 ? 'Not yet. Check it against the lab, then try again.' : `The answer is ${fmt(q.a)} ${q.u || ''}. ${q.why || ''} <a href="#">Another one</a>`; const a = fb.querySelector('a'); if (a) a.onclick = e => { e.preventDefault(); quiz(); }; if (ok && cur.def.quizOk) cur.def.quizOk(cur, q); };
        el.querySelector('button').onclick = go; inp.onkeydown = e => { if (e.key === 'Enter') go(); }; const st = el.querySelector('.lb-set'); if (st) st.onclick = () => { Object.assign(cur.p, q.set); controls(); if (cur.def.change) cur.def.change(cur); queue(); };
    }
    function note(s, kind) { const n = $('lb-note'); if (!n) return; n.textContent = s || ''; n.className = 'lb-note' + (s ? ' on ' : '') + (kind || ''); clearTimeout(noteT); if (s) noteT = setTimeout(() => n.classList.remove('on'), 4200); }
    function wire(cv) {
        const at = e => { const r = cv.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; }, hit = ([x, y]) => { let b = -1, m = 1e9; cur.handles.forEach((h, i) => { const d = Math.hypot(h.x - x, h.y - y); if (d < h.r + 4 && d < m) { m = d; b = i; } }); return b; };
        cv.onpointerdown = e => { if (e.button > 0 && !cur.def.right) return; const p = at(e), i = hit(p), d = cur.def; cv.setPointerCapture(e.pointerId); cv.focus({ preventScroll: true }); if (i >= 0) { const h = cur.handles[i]; drag = { i, h }; if (h.down) h.down(); cv.style.cursor = 'grabbing'; } else if (d.down && d.down(cur, p[0], p[1], e) !== false) drag = { free: 1 }; else if (d.orbit) drag = { orb: p, az: cur.cam.az, el: cur.cam.el }; queue(); };
        cv.onpointermove = e => { const p = at(e), d = cur.def; cur.mouse = p; if (!drag) { const i = hit(p); if (i !== cur.hot) { cur.hot = i; queue(); } cv.style.cursor = i >= 0 ? cur.handles[i].cursor : d.cursor ? d.cursor(cur, p[0], p[1]) : d.orbit ? 'move' : 'default'; if (d.hover) { d.hover(cur, p[0], p[1]); queue(); } return; } if (drag.h) { const h = cur.handles[drag.i] || drag.h; h.move(clamp(p[0], 0, cur.W), clamp(p[1], 0, cur.H), e); } else if (drag.orb) { cur.cam.az = drag.az - (p[0] - drag.orb[0]) * .008; cur.cam.el = clamp(drag.el + (p[1] - drag.orb[1]) * .008, -1.5, 1.5); } else if (d.move) d.move(cur, p[0], p[1], e); queue(); };
        const up = e => { if (!drag) return; const p = at(e); if (drag.h && drag.h.up) drag.h.up(); else if (drag.free && cur.def.up) cur.def.up(cur, p[0], p[1], e); drag = null; cv.style.cursor = 'default'; syncUI(); queue(); };
        cv.onpointerup = up; cv.onpointercancel = up; cv.onpointerleave = () => { cur && (cur.mouse = null, cur.hot = -1, queue()); };
        cv.ondblclick = e => { const p = at(e); if (cur.def.dbl) { cur.def.dbl(cur, p[0], p[1]); queue(); } }; if (cur.def.right) cv.oncontextmenu = e => e.preventDefault();
        cv.addEventListener('wheel', e => { if (cur.def.wheel) { e.preventDefault(); cur.def.wheel(cur, ...at(e), e.deltaY); queue(); } else if (cur.def.orbit) { e.preventDefault(); cur.cam.zoom = clamp(cur.cam.zoom * Math.exp(-e.deltaY * .0012), .35, 4); queue(); } }, { passive: false });
        cv.onkeydown = e => { if (cur.def.key && cur.def.key(cur, e)) { e.preventDefault(); e.stopPropagation(); queue(); } };
    }
    return { pen, colors, only: cs => { for (let i = LIST.length; i--;) if (LIST[i].course && !LIST[i].course.some(c => cs.includes(c))) LIST.splice(i, 1); }, add: d => { LIST.push(d); return d; }, list: () => LIST, open, close, index, run, ui: controls, sync: () => syncUI(), play: v => play(v), cur: () => cur, redraw: queue, here: () => LIST.filter(d => fits(d, course())),
        u: { lib, compile, rk4, integral, root, solve, contour, fmt, clamp, lerp, pick, rnd, ticks, nice, alpha, shade, TAU, esc }, _test: { make, paint, colors } };
})();
