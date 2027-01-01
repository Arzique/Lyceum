/* =====================================================================
 * Lyceum shell v1: the shared frame for every Lyceum program.
 * Sidebar (Home, Learn, Practice, Test, Tools), a Today page, a test and
 * assignment planner, Ctrl+K search, Appearance settings (look, light or
 * dark, subject color), focus mode, backup and restore, a first-run
 * welcome, "What's new" after updates, and a progress summary that the
 * Lyceum Home reads. Each program supplies an adapter (window.LY_AD)
 * and its settings (window.LY_CFG); the build injects both.
 * ===================================================================== */
(function () {
    'use strict';
    const CFG = window.LY_CFG || {}, AD = window.LY_AD || {};
    const $ = (id) => document.getElementById(id);
    const esc = (s) => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
    const sleep = (ms) => new Promise(r => setTimeout(r, ms));
    const NL = () => !!(window.NL_PORT && window.Neutralino && Neutralino.storage);
    const todayStr = () => { const d = new Date(); return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`; };
    const daysTo = (date) => Math.round((new Date(date + 'T00:00') - new Date(todayStr() + 'T00:00')) / 864e5);
    const when = (date) => { const n = daysTo(date); return n < 0 ? `${-n} day${n === -1 ? '' : 's'} ago` : n === 0 ? 'Today' : n === 1 ? 'Tomorrow' : `In ${n} days`; };
    const fmtDate = (date) => new Date(date + 'T00:00').toLocaleDateString([], { weekday: 'short', month: 'short', day: 'numeric' });
    // macOS: the system names the modifier ⌘, and "Match the system" follows macOS, not Windows
    const IS_MAC = /Mac/i.test(navigator.platform || '') || /Mac OS X/.test(navigator.userAgent || '');
    const SYS_NAME = IS_MAC ? 'macOS' : /Win/i.test(navigator.platform || '') ? 'Windows' : 'the system';
    function macKeys(root) {
        if (!IS_MAC || !root) return;
        const fix = (t) => t.replace(/\bCtrl\s*\+\s*Shift\s*\+\s*/g, '⇧⌘').replace(/\bCtrl\s*\+\s*(?!Tab)/g, '⌘').replace(/\bCtrl (?=[A-Z0-9/])(?!Tab)/g, '⌘').replace(/\bAlt (?=\d)/g, '⌥ ');
        const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
        for (let n = w.nextNode(); n; n = w.nextNode()) {
            const v = n.nodeValue; if (!v || v.indexOf('Ctrl') < 0) continue;
            if (v.trim() === 'Ctrl') { const nx = n.parentElement && n.parentElement.nextElementSibling; if (!(nx && /^Tab$/.test(nx.textContent.trim()))) n.nodeValue = v.replace('Ctrl', '⌘'); continue; }
            n.nodeValue = fix(v);
        }
        if (root.querySelectorAll) root.querySelectorAll('[title*="Ctrl"],[placeholder*="Ctrl"]').forEach(el => { ['title', 'placeholder'].forEach(a => { const v = el.getAttribute(a); if (v && v.indexOf('Ctrl') >= 0) el.setAttribute(a, fix(v)); }); });
    }
    if (IS_MAC) {
        let q = new Set(), pend = false;
        const flush = () => { pend = false; const l = [...q]; q = new Set(); l.forEach(macKeys); };
        const start = () => { macKeys(document.body); new MutationObserver((ms) => { for (const m of ms) { if (m.type === 'attributes') q.add(m.target); else m.addedNodes.forEach(n => q.add(n.nodeType === 3 ? n.parentElement : n)); } q.delete(null); if (!pend && q.size) { pend = true; requestAnimationFrame(flush); } }).observe(document.body, { childList: true, subtree: true, attributes: true, attributeFilter: ['title', 'placeholder'] }); };
        if (document.body) start(); else document.addEventListener('DOMContentLoaded', start);
    }
    // inside the Lyceum app the footer names both versions (the subject's and Lyceum's); on its own, just the subject's
    const footText = () => { let lv = ''; try { lv = window.parent !== window && window.parent.VERSION_LY || ''; } catch (e) { } return lv ? `${CFG.name || ''} ${CFG.version} · Lyceum ${lv}`.trim() : `v${CFG.version} · part of Lyceum`; };
    const call = (fn, ...a) => { try { return typeof fn === 'function' ? fn(...a) : undefined; } catch (e) { console.warn('[lyceum]', e); } };

    /* ---------------- looks and themes ---------------- */
    const LOOKS = {
        lyceum: { name: 'Lyceum', dark: ['#0b0d14', '#12151f', '#e8ebf2', '#0f121b'], light: ['#f4f5f8', '#ffffff', '#16181d', '#f9fafb'] },
        blueprint: { name: 'Blueprint', dark: ['#0a2342', '#0f2f55', '#eef5ff', '#0b2848'], light: ['#eef4fb', '#ffffff', '#0c2a4d', '#e4eef9'], head: "'JetBrains Mono',Consolas,monospace", sq: 1 },
        academy: { name: 'Academy', dark: ['#17130f', '#201b16', '#f3ece0', '#1b1612'], light: ['#f5f0e6', '#fffdf8', '#2a2420', '#efe8da'], head: "Georgia,Cambria,'Times New Roman',serif" },
        windows: { name: 'Windows 11', dark: ['#202020', '#2b2b2b', '#f3f3f3', '#1c1c1c'], light: ['#f3f3f3', '#ffffff', '#1b1b1b', '#ebebeb'], body: "'Segoe UI Variable Text','Segoe UI',system-ui,sans-serif", head: "'Segoe UI Variable Display','Segoe UI',system-ui,sans-serif", r: [8, 4] },
        console: { name: 'Lab console', dark: ['#07090a', '#0c1011', '#d9f3e7', '#090c0d'], light: ['#f3f6f5', '#ffffff', '#0d1a17', '#e9efed'], body: "'JetBrains Mono',Consolas,monospace", head: "'JetBrains Mono',Consolas,monospace", sq: 1 },
        swiss: { name: 'Swiss', dark: ['#0e0e0e', '#171717', '#ffffff', '#0e0e0e'], light: ['#ffffff', '#ffffff', '#111111', '#ffffff'], head: "'Arial Black','Segoe UI Black','Segoe UI',sans-serif", sq: 1, thick: 1 }
    };
    const SWATCHES = ['#a78bfa', '#2dd4bf', '#38bdf8', '#fb7185', '#fbbf24', '#34d399', '#f472b6', '#818cf8'];
    const hex = (h) => { h = h.replace('#', ''); if (h.length === 3) h = h.split('').map(c => c + c).join(''); return [0, 2, 4].map(i => parseInt(h.slice(i, i + 2), 16)); };
    const toHex = (a) => '#' + a.map(v => Math.round(Math.max(0, Math.min(255, v))).toString(16).padStart(2, '0')).join('');
    const mix = (a, b, t) => { const x = hex(a), y = hex(b); return toHex(x.map((v, i) => v + (y[i] - v) * t)); };
    /* subject color: move one hue family (the subject's own accent, or an icon's main color) to the chosen color */
    const rgb2hsl = ([r, g, b]) => { r /= 255; g /= 255; b /= 255; const mx = Math.max(r, g, b), mn = Math.min(r, g, b), l = (mx + mn) / 2; if (mx === mn) return [0, 0, l]; const d = mx - mn, s = d / (1 - Math.abs(2 * l - 1)); let h = mx === r ? ((g - b) / d) % 6 : mx === g ? (b - r) / d + 2 : (r - g) / d + 4; return [(h * 60 + 360) % 360, s, l]; };
    const hsl2rgb = ([h, s, l]) => { const c = (1 - Math.abs(2 * l - 1)) * s, x = c * (1 - Math.abs((h / 60) % 2 - 1)), m = l - c / 2; const [r, g, b] = h < 60 ? [c, x, 0] : h < 120 ? [x, c, 0] : h < 180 ? [0, c, x] : h < 240 ? [0, x, c] : h < 300 ? [x, 0, c] : [c, 0, x]; return [r, g, b].map(v => (v + m) * 255); };
    const hueGap = (a, b) => { const d = Math.abs(a - b) % 360; return d > 180 ? 360 - d : d; };
    // a shift from one color to another: colors within `tol` degrees of the first one's hue (and saturated) take the second one's hue
    function hueShift(from, to, tol) {
        if (!from || !to || from.toLowerCase() === to.toLowerCase()) return null;
        const [fh, fs, fl] = rgb2hsl(hex(from)), [th, ts, tl] = rgb2hsl(hex(to));
        return (c) => { const [h, s, l] = rgb2hsl(c); if (s < .3 || l < .08 || l > .97 || hueGap(h, fh) > tol) return null; return hsl2rgb([(th + (h - fh) + 360) % 360, Math.min(1, s * Math.sqrt(ts / Math.max(fs, .01))), Math.max(0, Math.min(1, l + (tl - fl) * (1 - Math.abs(2 * l - 1)) * .6))]); };
    }
    // an icon's main color: the saturated color it uses most
    function iconHue(svg) { const n = {}; (svg.match(/#[0-9a-f]{6}\b/gi) || []).forEach(c => { const [, s, l] = rgb2hsl(hex(c)); if (s > .45 && l > .3 && l < .8) n[c.toLowerCase()] = (n[c.toLowerCase()] || 0) + 1; }); return Object.entries(n).sort((a, b) => b[1] - a[1])[0]?.[0] || null; }
    function tintIcon(svg, to) { const f = hueShift(iconHue(svg), to, 14); if (!f) return null; return 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(svg.replace(/#[0-9a-f]{6}\b/gi, (m) => { const o = f(hex(m)); return o ? toHex(o) : m; })); }
    const lum = (h) => { const [r, g, b] = hex(h).map(v => { v /= 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); }); return .2126 * r + .7152 * g + .0722 * b; };
    const contrast = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + .05) / (Math.min(x, y) + .05); };
    function readable(acc, bg) { let c = acc; for (let i = 0; i < 12 && contrast(c, bg) < 4.5; i++) c = mix(c, lum(bg) > .5 ? '#000000' : '#ffffff', .12); return c; }

    let ST = {}, AP = null, shared = null, saveT = null, cur = { group: 'home', mode: null, page: 'today' }, MODES = [];
    const DEF_AP = { look: 'lyceum', mode: 'dark', big: false, still: false, accents: {} };
    function appearance() { return Object.assign({}, DEF_AP, ST.own ? (ST.ap || {}) : (shared || ST.ap || {})); }
    function isDark(ap) { return ap.mode === 'system' ? matchMedia('(prefers-color-scheme: dark)').matches : ap.mode !== 'light'; }
    let curIcon = null;
    function applyTheme() {
        const ap = appearance(), L = LOOKS[ap.look] || LOOKS.lyceum, dark = isDark(ap), [bg, panel, ink, side] = dark ? L.dark : L.light;
        const root = document.documentElement, s = root.style, steps = { 950: bg, 900: panel };
        [[800, .12], [700, .2], [600, .32], [500, .46], [400, .6], [300, .74], [200, .86], [100, .94], [50, 1]].forEach(([k, t]) => steps[k] = mix(panel, ink, t));
        Object.entries(steps).forEach(([k, v]) => { s.setProperty('--s' + k, v); s.setProperty('--s' + k + 'r', hex(v).join(' ')); });
        let acc = (ap.accents || {})[CFG.id] || (dark ? CFG.accent : (CFG.accentLight || CFG.accent)) || '#818cf8';
        acc = readable(acc, panel);
        { const own = (ap.accents || {})[CFG.id], base = dark ? CFG.accent : (CFG.accentLight || CFG.accent), key = own ? base + '>' + acc : '';
          if (key !== shiftKey) { shiftKey = key; SHIFT = own ? hueShift(base, acc, 8) : null; if (deepOn) { styled.forEach(el => el.isConnected ? deepStyle(el, true) : styled.delete(el)); deepInline(document.body); } }
          curIcon = own && CFG.iconSvg ? tintIcon(CFG.iconSvg, acc) : null; document.querySelectorAll('.ly-glyph img,#ly-splash img').forEach(i => { i.src = curIcon || CFG.icon; }); }
        const vars = { bg, panel, ink, sidebg: side, line: L.thick && !dark ? ink : mix(panel, ink, dark ? .13 : .12), mut: dark ? steps[400] : readable(steps[400], panel), soft: mix(panel, ink, dark ? .07 : .05), acc, onacc: (contrast(acc, '#0b0d14') > contrast(acc, '#ffffff') ? '#0b0d14' : '#ffffff'), tint: mix(panel, acc, dark ? .15 : .09), warn: dark ? '#fcd34d' : '#8a5a00', warnbg: dark ? '#2d2410' : '#fff3d6', bad: dark ? '#fca5a5' : '#b91c1c' };
        vars.hi = dark ? '#ffffff' : ink; vars.tkc = dark ? '100%' : '45%';
        Object.entries(vars).forEach(([k, v]) => s.setProperty('--ly-' + k, v));
        // the look's dark palette, for diagram boards that stay dark in light mode
        const [dbg, dpanel, dink] = L.dark, dsteps = { 950: dbg, 900: dpanel };
        [[800, .12], [700, .2], [600, .32], [500, .46], [400, .6], [300, .74], [200, .86], [100, .94], [50, 1]].forEach(([k, t]) => dsteps[k] = mix(dpanel, dink, t));
        Object.entries(dsteps).forEach(([k, v]) => { s.setProperty('--d' + k, v); s.setProperty('--d' + k + 'r', hex(v).join(' ')); });
        s.setProperty('--ly-body', L.body || "'IBM Plex Sans',system-ui,'Segoe UI',sans-serif");
        s.setProperty('--ly-head', L.head || "'Space Grotesk','IBM Plex Sans',system-ui,sans-serif");
        s.setProperty('--ly-r', (L.r ? L.r[0] : 12) + 'px'); s.setProperty('--ly-r2', (L.r ? L.r[1] : 8) + 'px');
        root.classList.add('ly-on'); root.classList.toggle('ly-dark', dark); root.classList.toggle('ly-light', !dark);
        root.classList.toggle('ly-sq', !!L.sq); root.classList.toggle('ly-thick', !!L.thick);
        root.classList.toggle('ly-big', !!ap.big); root.classList.toggle('ly-still', !!ap.still);
        root.style.colorScheme = dark ? 'dark' : 'light';
        call(AD.onTheme, { dark, acc, look: ap.look });
    }
    matchMedia('(prefers-color-scheme: dark)').addEventListener('change', () => { if (appearance().mode === 'system') applyTheme(); });

    /* ---------------- deep theme ----------------
     * The build rewrites the slate colors in the page's own <style> blocks. Many screens (the book, exam prep,
     * the library, the course picker, dialogs) add their CSS and inline styles from scripts, often in other dark
     * navy shades, so they kept their original colors. This pass rewrites those as they appear: dark neutral
     * surfaces follow the look's palette, dark tinted ones (amber notes, red errors) become a tint of the panel,
     * and light text follows the ink color. Canvas and large SVG diagrams keep a dark board in light mode. */
    const SLD = { 950: '#020617', 900: '#0f172a', 800: '#1e293b', 700: '#334155', 600: '#475569', 500: '#64748b', 400: '#94a3b8', 300: '#cbd5e1', 200: '#e2e8f0', 100: '#f1f5f9', 50: '#f8fafc' };
    const SLL = Object.entries(SLD).map(([k, v]) => [+k, Math.log(lum(v) + .002)]);
    const nearStep = (L, dark) => { let b = 900, d = 1e9; const x = Math.log(L + .002); SLL.forEach(([k, v]) => { if (dark ? k < 600 : k > 400) return; const e = Math.abs(v - x); if (e < d) { d = e; b = k; } }); return b; };
    function hs([r, g, b]) { const mx = Math.max(r, g, b), mn = Math.min(r, g, b), l = (mx + mn) / 510; if (mx === mn) return [0, 0]; const dd = (mx - mn) / 255, sat = dd / (1 - Math.abs(2 * l - 1)); let h = mx === r ? ((g - b) / (mx - mn)) % 6 : mx === g ? (b - r) / (mx - mn) + 2 : (r - g) / (mx - mn) + 4; h *= 60; if (h < 0) h += 360; return [h, sat]; }
    function swapColor(c, text, alpha) {
        const L = lum(toHex(c)), [h, sat] = hs(c), neutral = sat < .25 || (h >= 200 && h <= 255 && sat < .6);
        if (!text) {
            if (L >= .03) return null;
            if (neutral) { const k = nearStep(L, true); return alpha == null ? `var(--s${k})` : `rgb(var(--s${k}r) / ${alpha})`; }
            if (alpha != null) return null;
            const m = Math.max(...c, 1); return `color-mix(in srgb, ${toHex(c.map(v => v * 255 / m))} ${Math.round(m / 2.55)}%, var(--s900))`;
        }
        if (alpha != null) return null;
        if (L > .9) return 'var(--ly-hi,#fff)';
        if (neutral && L > .3) return `var(--s${nearStep(L, false)})`;
        if (!neutral && sat > .3 && L > .12) return `color-mix(in srgb, ${toHex(c)} var(--ly-tkc,100%), var(--ly-ink))`;
        return null;
    }
    const COLRE = /#([0-9a-f]{6}|[0-9a-f]{3})(?![0-9a-f\w])|rgba?\(\s*(\d{1,3})\s*[, ]\s*(\d{1,3})\s*[, ]\s*(\d{1,3})\s*(?:[,/]\s*([\d.]+%?|var\(--tw-[\w-]+,\s*1\))\s*)?\)/gi;
    let SHIFT = null, shiftKey = '';
    const shiftVal = (val) => !SHIFT ? val : val.replace(COLRE, (m, hx, r, g, b, a) => {
        const o = SHIFT(hx ? hex(hx) : [+r, +g, +b]); if (!o) return m;
        if (hx) return toHex(o); const [R, G, B] = o.map(v => Math.round(v)); return a != null ? `rgb(${R} ${G} ${B} / ${a})` : `rgb(${R} ${G} ${B})`;
    });
    function themeValue(prop, val, hasBg) {
        const text = prop === 'color';
        if (SHIFT && /^(color|background|background-color|background-image|border|border-(top|right|bottom|left)|border-color|border-(top|right|bottom|left)-color|outline|outline-color|box-shadow|fill|stroke|text-decoration-color|caret-color|accent-color|--[\w-]+)$/i.test(prop)) val = shiftVal(val);
        if (text && hasBg) return val;
        if (!text && !/^(background|background-color|background-image|border|border-(top|right|bottom|left)|border-color|border-(top|right|bottom|left)-color|outline|outline-color|box-shadow|--[\w-]+)$/i.test(prop)) return val;
        return val.replace(COLRE, (m, hx, r, g, b, a) => {
            const c = hx ? hex(hx) : [+r, +g, +b];
            if (a && a[0] === 'v') { if (text) return m; a = null; }   // Tailwind utilities: text-white and friends sit on their own colored buttons
            if (a != null && /%$/.test(a)) a = parseFloat(a) / 100;
            const out = swapColor(c, text, a != null ? +a : null); return out || m;
        });
    }
    const DECL = /(^|[;{\s])([-a-zA-Z]+)(\s*:\s*)([^;{}]+)/g;
    function themeBlock(body) {
        // text on its own colored background keeps its color, unless that background now follows the look
        let bg = null, themed = false;
        const out = body.replace(DECL, (m, pre, prop, sep, val) => {
            const pl = prop.toLowerCase(), v = pl === 'color' ? val : themeValue(pl, val, false);
            if (/^background(-color)?$/.test(pl)) { bg = val; themed = v !== val || /var\(--s\d/.test(val); }
            return pre + prop + sep + v;
        });
        const hasBg = bg !== null && !themed && !/^\s*(none|transparent)\b/i.test(bg);
        return out.replace(DECL, (m, pre, prop, sep, val) => prop.toLowerCase() === 'color' ? pre + prop + sep + (hasBg ? val : themeValue('color', val.replace(/^\s*(#fff(fff)?|white)\b/i, '#ffffff'), false)) : m);
    }
    const themeCss = (css) => css.replace(/([^{}]*\{)([^{}]*)(\})/g, (m, a, b, c) => a + themeBlock(b) + c);
    const doneCss = new WeakMap(), seenBoard = new WeakSet();
    const origCss = new WeakMap(), origInline = new WeakMap(), styled = new Set();
    function deepStyle(el, again) {
        if (!el || el.tagName !== 'STYLE' || /^ly-/.test(el.id || '')) return;
        const t = el.textContent; if (!t) return;
        if (doneCss.get(el) === t) { if (!again) return; } else origCss.set(el, t);
        const src = origCss.get(el), out = themeCss(src); doneCss.set(el, out); styled.add(el); if (out !== t) el.textContent = out;
    }
    function deepInline(root) {
        const list = root.nodeType === 1 ? [root, ...root.querySelectorAll('[style]')] : [];
        list.forEach(el => {
            if (!el.getAttribute || el.closest('#ly-side,#ly-main>#ly-top,.ly-ov,#ly-splash')) return; const st = el.getAttribute('style'); if (!st) return;
            const o = origInline.get(el), src = o && o[1] === st ? o[0] : st; if (!/#|rgb/i.test(src)) return;
            const out = themeBlock(';' + src).slice(1); origInline.set(el, [src, out]); if (out !== st) el.setAttribute('style', out);
        });
    }
    function markBoards() {
        document.querySelectorAll('canvas, svg').forEach(el => {
            if (seenBoard.has(el)) return;
            const r = el.getBoundingClientRect(); if (r.width < 90 || r.height < 60) return;
            seenBoard.add(el);
            for (let a = el.parentElement, i = 0; a && a !== document.body && i < 4; a = a.parentElement, i++) {
                const bg = getComputedStyle(a).backgroundColor;
                if (bg && bg !== 'transparent' && !/rgba\(.*,\s*0\)$/.test(bg)) { const q = a.getBoundingClientRect(); if (q.width * q.height <= 3.2 * r.width * r.height && !a.closest('#ly-side,#ly-top,#labs')) a.classList.add('ly-board'); break; }
            }
        });
    }
    let deepT = null, deepQ = new Set();
    let deepOn = false;
    function deepTheme() {
        deepOn = true; document.querySelectorAll('style').forEach(el => deepStyle(el)); deepInline(document.body); markBoards();
        new MutationObserver((ms) => {
            ms.forEach(m => {
                if (m.target.tagName === 'STYLE') return deepStyle(m.target);
                if (m.target.parentNode && m.target.parentNode.tagName === 'STYLE') return deepStyle(m.target.parentNode);
                m.addedNodes.forEach(n => { if (n.tagName === 'STYLE') deepStyle(n); else if (n.nodeType === 1) deepQ.add(n); });
            });
            if (deepQ.size && !deepT) deepT = setTimeout(() => { deepT = null; const q = [...deepQ]; deepQ.clear(); q.forEach(n => { if (n.isConnected) deepInline(n); }); markBoards(); }, 60);
        }).observe(document.documentElement, { childList: true, subtree: true, characterData: true });
    }

    /* ---------------- storage ---------------- */
    const LKEY = 'ly_' + (CFG.id || 'app');
    async function load() {
        try { ST = JSON.parse(localStorage.getItem(LKEY) || '{}') || {}; } catch (e) { ST = {}; }
        if (NL()) { try { const d = await Neutralino.storage.getData('lyceum_ui'); if (d) ST = JSON.parse(d) || ST; } catch (e) { } }
        ST.assign = ST.assign || []; ST.last = ST.last || {};
        shared = await readShared();
    }
    function save() {
        clearTimeout(saveT);
        saveT = setTimeout(() => { const j = JSON.stringify(ST); try { localStorage.setItem(LKEY, j); } catch (e) { } if (NL()) Neutralino.storage.setData('lyceum_ui', j).catch(() => { }); summarySoon(); }, 200);
    }
    let LAD = null;
    async function lyDir() {
        if (LAD !== null) return LAD;
        try { const la = await Neutralino.os.getEnv('LOCALAPPDATA'); LAD = la ? la + '\\Lyceum' : ''; } catch (e) { LAD = ''; }
        if (LAD) for (const d of [LAD, LAD + '\\summary']) { try { await Neutralino.filesystem.createDirectory(d); } catch (e) { } }
        return LAD;
    }
    async function readShared() {
        if (!NL()) { try { return JSON.parse(localStorage.getItem('ly_shared_appearance') || 'null'); } catch (e) { return null; } }
        try { const d = await lyDir(); if (!d) return null; return JSON.parse(await Neutralino.filesystem.readFile(d + '\\appearance.json')); } catch (e) { return null; }
    }
    async function writeShared(ap) {
        shared = ap;
        if (!NL()) { try { localStorage.setItem('ly_shared_appearance', JSON.stringify(ap)); } catch (e) { } return; }
        try { const d = await lyDir(); if (d) await Neutralino.filesystem.writeFile(d + '\\appearance.json', JSON.stringify(ap, null, 1)); } catch (e) { }
    }
    function setAp(patch) {
        if ('math' in patch) setTimeout(() => window.LY_MATH && LY_MATH.apply(), 0);
        const ap = Object.assign(appearance(), patch);
        if (ST.own) { ST.ap = ap; save(); } else { ST.ap = ap; save(); writeShared(ap); }
        applyTheme();
    }
    /* keep a program's localStorage in Neutralino storage, so progress survives restarts */
    async function mirror(restore) {
        const pre = CFG.mirror; if (!pre || !NL()) return false;
        if (restore) {
            const has = Object.keys(localStorage).some(k => k.startsWith(pre));
            if (has) return false;
            try { const d = JSON.parse(await Neutralino.storage.getData('ls_mirror') || 'null'); if (!d) return false; Object.entries(d).forEach(([k, v]) => localStorage.setItem(k, v)); return Object.keys(d).length > 0; } catch (e) { return false; }
        }
        const o = {}; Object.keys(localStorage).filter(k => k.startsWith(pre)).forEach(k => o[k] = localStorage.getItem(k));
        try { await Neutralino.storage.setData('ls_mirror', JSON.stringify(o)); } catch (e) { }
        return true;
    }

    /* ---------------- data from the program ---------------- */
    const topics = () => (call(AD.topics) || []).map(t => Object.assign({ n: 0, ok: 0 }, t));
    const acc = (t) => t.n ? t.ok / t.n : null;
    function weak(list = topics()) { return list.filter(t => t.n >= 3 && t.ok / t.n < 0.7).sort((a, b) => a.ok / a.n - b.ok / b.n); }
    function plan() {
        const tests = (call(AD.tests) || []).map(t => ({ id: t.id, name: t.name, date: t.date, topics: t.topics || [], type: 'test', native: true, notes: t.notes || '', course: t.course || '' }));
        const as = (ST.assign || []).map(a => Object.assign({ type: 'assignment' }, a));
        return tests.concat(as).filter(x => x.date && daysTo(x.date) >= -1).sort((a, b) => a.date.localeCompare(b.date));
    }
    function readiness(item, list = topics()) {
        if (item.course && call(AD.courseId) && item.course !== call(AD.courseId)) return null;
        const ids = new Set(item.topics || []), sel = ids.size ? list.filter(t => ids.has(t.id)) : list;
        if (!sel.length) return null;
        return Math.round(100 * sel.reduce((s, t) => s + (t.n ? Math.min(1, t.ok / Math.max(3, t.n)) : 0), 0) / sel.length);
    }
    function nextStep() {
        const c = call(AD.next); if (c) return c;
        const list = topics(), w = weak(list), due = call(AD.due) || 0, last = call(AD.last);
        const p = plan().find(x => x.type === 'test' && daysTo(x.date) >= 0 && daysTo(x.date) <= 7);
        if (p) { const r = readiness(p, list), wt = w.find(t => !p.topics.length || p.topics.includes(t.id)); if (wt) return { eb: `Next step · ${p.name} ${when(p.date).toLowerCase()}`, title: `Practice ${wt.label}`, detail: `${Math.round(100 * acc(wt))}% correct so far · one of your weakest topics for this test`, run: () => call(AD.practice, wt.id) }; }
        if (w.length) return { eb: 'Next step', title: `Practice ${w[0].label}`, detail: `${Math.round(100 * acc(w[0]))}% correct over ${w[0].n} tries · your weakest topic right now`, run: () => call(AD.practice, w[0].id) };
        if (due > 0) return { eb: 'Next step', title: `Review ${due} flashcard${due > 1 ? 's' : ''}`, detail: 'They are due today, about ' + Math.max(1, Math.round(due / 3)) + ' min', run: () => call(AD.reviewDue) };
        if (last) return { eb: 'Continue', title: last.title, detail: last.detail || 'Pick up where you left off', run: last.run };
        const fresh = list.find(t => !t.n); if (fresh) return { eb: 'Next step', title: `Start ${fresh.label}`, detail: 'You have not practiced this topic yet', run: () => call(AD.practice, fresh.id) };
        return { eb: 'Next step', title: 'Mixed practice', detail: 'Problems from everything you have studied', run: () => call(AD.practice) };
    }

    /* ---------------- frame ---------------- */
    const ICONS = {
        home: '<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/>', learn: '<path d="M4 5h6a2 2 0 012 2v13a2 2 0 00-2-2H4z"/><path d="M20 5h-6a2 2 0 00-2 2v13a2 2 0 012-2h6z"/>',
        practice: '<path d="M4 20l4-1 11-11-3-3L5 16z"/><path d="M14 6l3 3"/>', test: '<rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 4h6v3H9z"/><path d="M9 13l2 2 4-4"/>',
        tools: '<path d="M14 7a4 4 0 01-5 5l-5 5 3 3 5-5a4 4 0 005-5l-2 2-3-3z"/>', set: '<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M4.9 19.1L7 17M17 7l2.1-2.1"/>',
        team: '<circle cx="9" cy="8" r="3"/><path d="M3 20c0-3 3-5 6-5s6 2 6 5"/><circle cx="17" cy="9" r="2.5"/><path d="M16 14c3 0 5 2 5 5"/>', focus: '<path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/>',
        search: '<circle cx="11" cy="11" r="6"/><path d="M20 20l-4-4"/>', menu: '<path d="M4 7h16M4 12h16M4 17h16"/>'
    };
    const svg = (k) => `<svg viewBox="0 0 24 24" aria-hidden="true">${ICONS[k]}</svg>`;
    const GROUPS = [['home', 'Home'], ['learn', 'Learn'], ['practice', 'Practice'], ['test', 'Test'], ['tools', 'Tools']];
    function groupOf(id) { const m = MODES.find(x => x.id === id); return m ? m.group : null; }
    function refreshModes() {
        MODES = (call(AD.modes) || []).map(m => Object.assign({}, m, { group: (CFG.testModes || []).includes(m.id) ? 'test' : (m.group || 'tools') })).filter(m => !(CFG.hideModes || []).includes(m.id));
        if (window.LABS && LABS.list().length) { const i = MODES.findIndex(m => m.group === 'tools'); MODES.splice(i < 0 ? MODES.length : i, 0, { id: '@labs', label: 'Labs', overlay: true, group: 'tools', desc: 'Simulations you can drag, change and measure.' }, { id: '@draw', label: 'Diagram maker', overlay: true, group: 'tools', desc: 'Draw free bodies, circuits, beams, graphs and lab setups, and save them as pictures.' }); }
        const cl = $('ly-coursel'); if (cl) cl.textContent = call(AD.course) || CFG.course || '';
        // a group with nothing in it for this course (Dynamics has no Tools pages) leaves the sidebar
        document.querySelectorAll('#ly-side .ly-nav[data-g]').forEach(b => { const g = b.dataset.g; b.classList.toggle('ly-hidden', g !== 'home' && g !== 'test' && !MODES.some(m => m.group === g)); });
        return MODES;
    }
    function build() {
        refreshModes();
        const old = call(AD.header); if (old) old.classList.add('ly-oldhead');
        const acts = (call(AD.headerActions) || []).filter(Boolean);
        const content = document.createElement('div'); content.id = 'ly-content';
        // full-window overlays (the course screen, Study together, the book, dialogs) stay in <body>: inside
        // #ly-content they would vanish whenever Home or the Test page hides the program's own view
        [...document.body.childNodes].forEach(n => { if (n.nodeType === 1 && (/^(SCRIPT|STYLE|LINK|TEMPLATE)$/.test(n.tagName) || getComputedStyle(n).position === 'fixed')) return; content.appendChild(n); });
        const side = document.createElement('aside'); side.id = 'ly-side'; side.setAttribute('aria-label', 'Sections');
        const glyph = CFG.icon ? `<img src="${curIcon || CFG.icon}" alt="">` : esc((CFG.name || '?')[0]);
        side.innerHTML = `<div class="ly-brand"><div class="ly-glyph">${glyph}</div><div><h1>${esc(CFG.name)}</h1><small>${esc(CFG.subject || '')}</small></div></div>
            <button class="ly-course" id="ly-course" title="Course"><span id="ly-coursel">${esc(call(AD.course) || CFG.course || '')}</span>${call(AD.hasCourses) ? '▾' : ''}</button>
            ${GROUPS.filter(([g]) => g === 'home' || g === 'test' || MODES.some(m => m.group === g)).map(([g, l]) => `<button class="ly-nav" data-g="${g}" title="${l}">${svg(g)}<span>${l}</span>${g === 'test' ? '<span class="ly-badge warn ly-hidden" id="ly-testbadge"></span>' : ''}</button>`).join('')}
            <span class="ly-sp"></span>
            ${AD.together ? `<button class="ly-nav" id="ly-together" title="Study together">${svg('team')}<span>Study together</span></button>` : ''}
            <button class="ly-nav" id="ly-setbtn" title="Settings">${svg('set')}<span>Settings</span></button>
            <div class="ly-foot">${esc(footText())}</div>`;
        const main = document.createElement('div'); main.id = 'ly-main';
        main.innerHTML = `<div id="ly-top"><button class="ly-btn sm ghost" id="ly-menu" aria-label="Menu">${svg('menu')}</button><button class="ly-btn sm ly-hidden" id="ly-exit" title="Leave this section and go back to Home (Alt+1)"><svg viewBox="0 0 24 24"><path d="M15 18l-6-6 6-6"/></svg>Exit</button><div id="ly-crumb"></div>
            <button class="ly-search" id="ly-searchbtn">${svg('search').replace('<svg', '<svg width="15" height="15" style="stroke:currentColor;fill:none;stroke-width:2"')}<span>Search ${esc(CFG.name)}</span><kbd>Ctrl K</kbd></button>
            <div class="ly-moreacts" id="ly-moreacts"></div>
            <button class="ly-btn sm ghost" id="ly-focusbtn" title="Focus mode (Ctrl+Shift+F)">${svg('focus').replace('<svg', '<svg width="16" height="16" style="stroke:currentColor;fill:none;stroke-width:2;vertical-align:-3px"')} Focus</button></div>
            <div id="ly-tabrow"><div id="ly-tabs" role="tablist"></div><div id="ly-tabtools"></div></div>
            <div id="ly-today" class="ly-page ly-hidden"></div><div id="ly-testpage" class="ly-page ly-hidden"></div>`;
        main.appendChild(content);
        document.body.insertBefore(main, document.body.firstChild); document.body.insertBefore(side, main);
        const ex = document.createElement('button'); ex.id = 'ly-exitfocus'; ex.className = 'ly-btn'; ex.textContent = 'Exit focus mode (Esc)'; ex.onclick = () => focusMode(false); document.body.appendChild(ex);
        // focus mode: the bar of tabs and filters at the top can fold away
        const bb = document.createElement('button'); bb.id = 'ly-barbtn'; bb.className = 'ly-btn';
        const barTxt = () => { bb.textContent = document.body.classList.contains('ly-barhide') ? 'Show top bar' : 'Hide top bar'; };
        try { if (localStorage.getItem('ly:barhide') === '1') document.body.classList.add('ly-barhide'); } catch (e) { }
        bb.onclick = () => { const on = document.body.classList.toggle('ly-barhide'); try { localStorage.setItem('ly:barhide', on ? '1' : '0'); } catch (e) { } barTxt(); };
        barTxt(); document.body.appendChild(bb);
        // panels open under the top bar: keep --ly-toph equal to its height (0 in focus mode)
        const topH = () => { const t = $('ly-top'); document.documentElement.style.setProperty('--ly-toph', (t && t.offsetParent !== null ? t.offsetHeight : 0) + 'px'); };
        topH(); if (window.ResizeObserver && $('ly-top')) new ResizeObserver(topH).observe($('ly-top')); window.addEventListener('resize', topH); new MutationObserver(topH).observe(document.body, { attributes: true, attributeFilter: ['class'] });
        acts.forEach(a => $('ly-moreacts').appendChild(a));
        side.querySelectorAll('.ly-nav[data-g]').forEach(b => b.onclick = () => { document.body.classList.remove('ly-sideopen'); closeOverlays(); openGroup(b.dataset.g); });
        $('ly-exit').onclick = () => exitSection();
        $('ly-setbtn').onclick = () => settings();
        if ($('ly-together')) $('ly-together').onclick = () => { if (openOverlays().some(o => o[0] === 'co')) closeOverlays(); else { closeOverlays(); call(AD.together); } };
        $('ly-course').onclick = (e) => { e.stopPropagation(); courseMenu(); };
        $('ly-searchbtn').onclick = () => palette();
        $('ly-focusbtn').onclick = () => focusMode(true);
        $('ly-menu').onclick = () => document.body.classList.toggle('ly-sideopen');
        document.body.classList.add('ly-shell');
        watchOverlays(); practiceLayout();
    }
    /* ---------------- practice layout ----------------
     * Newton and Varignon draw each practice diagram on a fixed 740x370 canvas and stretch it to the full column,
     * so a small figure filled a tall box and pushed the answers far down. Like Euler's practice page, the diagram
     * is cropped to what is drawn and sits beside Given & Required and Useful equations, with the answers below. */
    function practiceLayout() {
        const v = $('view-practice'), svg = $('prac-svg');
        if (!v || !svg || v.dataset.lyp) return;
        v.dataset.lyp = 1;
        const dia = [...v.children].find(k => k.contains(svg));
        // the practice options (module, outcome, new problem...) move up beside the Practice / Arcade tabs
        const sel = v.querySelector('select'), card = sel && [...v.children].find(k => k.contains(sel)), ctrl = card && [...card.children].find(k => k.contains(sel));
        if (ctrl && $('ly-tabtools')) {
            const tools = document.createElement('div'); tools.className = 'lyp-tools'; tools.appendChild(ctrl); $('ly-tabtools').appendChild(tools);
            card.classList.add('lyp-card');
            const vis = () => { tools.style.display = !v.classList.contains('hidden') && !$('ly-content').classList.contains('ly-hidden') ? '' : 'none'; };
            const mo = new MutationObserver(vis); mo.observe(v, { attributes: true, attributeFilter: ['class'] }); mo.observe($('ly-content'), { attributes: true, attributeFilter: ['class'] }); vis();
        }
        if (dia) {
            // the problem box: statement with Given & Required under it on the left, the diagram on the right
            const title = $('prac-title'), st = title && title.parentElement;
            const row = document.createElement('div'); row.className = 'lyp-row lyp-prob';
            const side = document.createElement('div'); side.className = 'lyp-side lyp-left';
            st.parentElement.insertBefore(row, st); row.appendChild(side); side.appendChild(st); row.appendChild(dia); dia.classList.add('lyp-dia');
            // the problem's buttons (Show components, Reference sheet, New problem) head the problem box, across from its tags,
            // so the options beside the tabs stay on one line
            const btns = ctrl && [...ctrl.children].find(k => k.querySelector('#btn-prac-overlay'));
            if (btns) {
                const head = document.createElement('div'); head.className = 'lyp-head';
                const tags = st.firstElementChild && st.firstElementChild.querySelector('#prac-badge') ? st.firstElementChild : document.createElement('div');
                row.parentElement.insertBefore(head, row); head.appendChild(tags); head.appendChild(btns); btns.classList.add('lyp-btns');
            }
            // Given & Required beside the diagram; Useful equations beside Your answers
            const inp = $('prac-inputs-grid'), ans = inp && [...v.children].find(k => k.contains(inp));
            let row2 = null, side2 = null;
            if (ans) {
                row2 = document.createElement('div'); row2.className = 'lyp-row lyp-row2';
                side2 = document.createElement('div'); side2.className = 'lyp-side';
                v.insertBefore(row2, ans); row2.appendChild(ans); row2.appendChild(side2); ans.classList.add('lyp-ans');
            }
            const pull = () => {
                const gr = $('hb2-gr'), us = $('hb2-useful'), uhome = side2 || side;
                if (us && us.parentNode !== uhome) uhome.appendChild(us);
                if (gr && gr.parentNode !== side) side.appendChild(gr);
                row.classList.add('lyp-two');
                if (row2) row2.classList.toggle('lyp-two', !!side2.querySelector(':scope>:not(:empty)'));
            };
            new MutationObserver(pull).observe(v, { childList: true, subtree: true }); pull();
        }
        const VW = 740, VH = 370;
        const crop = () => {
            const r = svg.getBoundingClientRect(), m = svg.getScreenCTM && svg.getScreenCTM();
            if (!r.width || !m) return;
            const inv = m.inverse(); let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
            const notes = [...svg.querySelectorAll(':scope > .ly-note')];
            notes.forEach(n => n.removeAttribute('transform'));
            svg.querySelectorAll(':scope > *').forEach(el => {
                if (el.classList.contains('ly-note')) return;     // caption boxes are placed afterwards, see place()
                const b = el.getBoundingClientRect(); if (!b.width && !b.height) return;
                const a = new DOMPoint(b.left, b.top).matrixTransform(inv), c = new DOMPoint(b.right, b.bottom).matrixTransform(inv);
                // Backgrounds count for nothing. Full-width ground lines, axes and lines of action drawn far past the canvas
                // only count across their short side, and everything counts only up to a little past the original canvas.
                const w = c.x - a.x, h = c.y - a.y, past = 8;
                if ((w >= VW * .95 && h >= VH * .95) || c.x < 0 || a.x > VW || c.y < 0 || a.y > VH) return;
                const spanX = w >= VW * .95 || (a.x < -past && c.x > VW + past), spanY = a.y < -past && c.y > VH + past;
                if (!spanX) { x0 = Math.min(x0, Math.max(-120, a.x)); x1 = Math.max(x1, Math.min(VW + 120, c.x)); }
                if (!spanY) { y0 = Math.min(y0, Math.max(-120, a.y)); y1 = Math.max(y1, Math.min(VH + 120, c.y)); }
            });
            if (x1 <= x0 || y1 <= y0) { svg.setAttribute('viewBox', `0 0 ${VW} ${VH}`); return; }
            // beside the problem (wide windows) the diagram fills its side of the box: the box is as tall as the problem
            // beside it, never shorter than the diagram at full width (up to 46% of the window), and the drawing is scaled
            // up into that space (at most as large as a 300-unit-wide crop) with room left for the axis note in the corner
            const d = svg.closest('.lyp-dia');
            if (d && getComputedStyle(svg).position === 'absolute') {
                const side = d.parentElement.querySelector('.lyp-left'), W = d.clientWidth, cw = x1 - x0, ch = y1 - y0;
                const PX = 22, TOP = 50, BOT = notes.length ? 54 : 20;
                const nat = (W - 2 * PX) * ch / cw + TOP + BOT;
                const H = Math.round(Math.max(240, side ? side.offsetHeight : 0, Math.min(nat, innerHeight * .46, 420)));
                d.style.minHeight = H + 'px';
                const s = Math.min((W - 2 * PX) / cw, (H - TOP - BOT) / ch, W / 300);
                const vw = W / s, vh = H / s, cx = (x0 + x1) / 2, cy = (y0 + y1) / 2 - (TOP - BOT) / 2 / s;
                svg.setAttribute('viewBox', [cx - vw / 2, cy - vh / 2, vw, vh].map(n => Math.round(n)).join(' '));
                place(notes, cx + vw / 2, cy + vh / 2, s);
                return;
            }
            x0 -= 22; x1 += 22; y0 -= 58; y1 += notes.length ? 56 : 22;   // room for the axis note in the corner
            const minW = 420, minH = 230;
            if (x1 - x0 < minW) { const k = (minW - (x1 - x0)) / 2; x0 -= k; x1 += k; }
            if (y1 - y0 < minH) { const k = (minH - (y1 - y0)) / 2; y0 -= k; y1 += k; }
            svg.setAttribute('viewBox', [x0, y0, x1 - x0, y1 - y0].map(n => Math.round(n)).join(' '));
            place(notes, x1, y1, svg.getBoundingClientRect().width / (x1 - x0));
        };
        // a caption box drawn in a fixed corner of the canvas (3D scenes) moves to the bottom-right corner of the crop,
        // at about its usual size, so it no longer stretches the crop
        const place = (notes, right, bottom, s) => notes.forEach(n => {
            const b = n.getBBox(); if (!b.width) return;
            const k = Math.min(1, .8 / s), m = 10 / s;
            n.setAttribute('transform', `translate(${right - m - b.width * k - b.x * k} ${bottom - m - b.height * k - b.y * k}) scale(${k})`);
        });
        let t = null; const soon = () => { cancelAnimationFrame(t); t = requestAnimationFrame(() => { if (svg.dataset.lyRot) { const v = svg.viewBox.baseVal; place([...svg.querySelectorAll(':scope > .ly-note')], v.x + v.width, v.y + v.height, svg.getBoundingClientRect().width / v.width); return; } svg.setAttribute('viewBox', `0 0 ${VW} ${VH}`); crop(); }); };   // the frame holds still while a 3D diagram is being turned
        new MutationObserver(soon).observe(svg, { childList: true, subtree: true, characterData: true });
        new ResizeObserver(() => { if (svg.getBoundingClientRect().width && !svg.dataset.lyc) { svg.dataset.lyc = 1; soon(); } }).observe(svg);
        { let lw = 0, lh = 0; const left = v.querySelector('.lyp-left');
          if (left) new ResizeObserver(() => { const w = svg.closest('.lyp-dia') ? svg.closest('.lyp-dia').clientWidth : 0, h = left.offsetHeight; if (w !== lw || h !== lh) { lw = w; lh = h; soon(); } }).observe(left); }
        addEventListener('resize', soon);
        soon();
    }
    /* full-window panels of the programs: id, how to close it, the sidebar section it belongs to */
    const OVERLAYS = [['bk', 'BK.hide', 'learn'], ['mbk', 'MBK.hide', 'learn'], ['slib', 'SLIB.hide', 'learn'], ['px', 'PX.close', 'test'], ['pg', 'PG.close', 'practice'], ['gr', 'GR.close', 'tools'], ['vm', 'VM.close', 'practice'], ['labs', 'LABS.close', 'tools'], ['co', 'CO.hide', null]];
    const OVNAME = { bk: 'Book', mbk: 'Book', slib: 'Library', px: 'Exam prep', pg: 'Arcade', gr: 'Grapher', vm: 'Beam diagrams', labs: 'Labs' }, GROUPNAME = { learn: 'Learn', practice: 'Practice', test: 'Test', tools: 'Tools' };
    const shown = (el) => !!el && getComputedStyle(el).display !== 'none' && getComputedStyle(el).visibility !== 'hidden';
    function openOverlays() { return OVERLAYS.filter(([id]) => shown($(id))); }
    function closeOverlays() {
        openOverlays().forEach(([id, fn]) => {
            const o = fn.split('.')[0];
            try { (0, eval)(`typeof ${o} !== 'undefined' && ${o} && typeof ${fn} === 'function' && ${fn}()`); } catch (e) { }
            const el = $(id); if (shown(el)) { const x = el.querySelector('[aria-label="Close"],[onclick$=".hide()"],[onclick$=".close()"]'); if (x) x.click(); }
            if (shown(el)) el.classList.remove('open');
        });
    }
    function overlaySync() {
        const open = openOverlays(), o = open.find(x => x[0] !== 'co'), co = open.some(x => x[0] === 'co');
        document.body.classList.toggle('ly-ovopen', !!open.length);
        if ($('ly-together')) $('ly-together').classList.toggle('on', co);
        markNav(co ? null : o ? o[2] : cur.group);
        if ($('ly-crumb')) drawCrumb(o && OVNAME[o[0]] ? [GROUPNAME[o[2]] || '', o[0] === 'labs' && (LABS.cur() || { def: {} }).def.id === 'diagram' ? 'Diagram maker' : OVNAME[o[0]]].filter(Boolean) : crumbParts);
        const x = $('ly-exit'); if (x && o) x.classList.remove('ly-hidden');
        spAuto();
    }
    function watchOverlays() {
        const mo = new MutationObserver(() => overlaySync());
        const hook = () => { let n = 0; OVERLAYS.forEach(([id]) => { const el = $(id); if (el && !el.dataset.lyw) { el.dataset.lyw = 1; n++; mo.observe(el, { attributes: true, attributeFilter: ['class', 'style', 'hidden'] }); } }); if (n) overlaySync(); };
        hook(); new MutationObserver(hook).observe(document.body, { childList: true }); setInterval(hook, 3000);
    }
    function openLab(id) { closeOverlays(); LABS.open(id); }
    /* Exit: close any full-window panel and go back to Home */
    function exitSection() { closeOverlays(); document.body.classList.remove('ly-sideopen'); openToday(); }
    function courseMenu() {
        let m = $('ly-cmenu'); if (m) { m.remove(); return; }
        const list = call(AD.courses) || [];
        if (!list.filter(c => c.ready).length) { call(AD.pickCourse); return; }
        const b = $('ly-course').getBoundingClientRect();
        m = document.createElement('div'); m.id = 'ly-cmenu'; m.setAttribute('role', 'menu');
        m.style.cssText = `left:${b.left}px;top:${b.bottom + 4}px;width:${Math.max(b.width, 220)}px`;
        m.innerHTML = list.map(c => `<button role="menuitem" ${c.ready ? `data-c="${esc(c.id)}"` : 'disabled'} class="${c.cur ? 'on' : ''}"><span>${esc(c.name)}</span>${c.cur ? '<b>✓</b>' : c.ready ? '' : '<small>Soon</small>'}</button>`).join('') +
            `<hr><button role="menuitem" data-all="1"><span>All subjects…</span></button>`;
        document.body.appendChild(m);
        m.querySelectorAll('button[data-c]').forEach(x => x.onclick = () => { m.remove(); const c = list.find(y => y.id === x.dataset.c); if (c && !c.cur) { call(AD.setCourse, c.id); toast(`Switched to ${c.name}`); } });
        m.querySelector('[data-all]').onclick = () => { m.remove(); call(AD.pickCourse); };
        const off = (e) => { if (!m.contains(e.target)) { m.remove(); document.removeEventListener('click', off, true); } };
        setTimeout(() => document.addEventListener('click', off, true), 0);
        const f = m.querySelector('button.on') || m.querySelector('button[data-c]'); if (f) f.focus();
    }
    let crumbParts = [];
    function drawCrumb(parts) { $('ly-crumb').innerHTML = [esc(call(AD.course) || CFG.course || CFG.name)].concat(parts.map((p, i) => i === parts.length - 1 ? `<b>${esc(p)}</b>` : esc(p))).join(' &rsaquo; '); }
    function crumb(parts) { crumbParts = parts; drawCrumb(parts); }
    function tabs(list, on) {
        const t = $('ly-tabs');
        t.innerHTML = list.length > 1 ? list.map(x => `<button role="tab" class="${x.id === on ? 'on' : ''}" data-id="${esc(x.id)}" title="${esc(x.desc || '')}">${esc(x.label)}</button>`).join('') : '';
        t.querySelectorAll('button').forEach(b => b.onclick = () => { const x = list.find(y => y.id === b.dataset.id); if (x) { closeOverlays(); x.run(); } });
    }
    function animate(el) { if (!el) return; el.classList.remove('ly-enter'); void el.offsetWidth; el.classList.add('ly-enter'); }
    function show(which) {
        ['ly-today', 'ly-testpage', 'ly-content'].forEach(id => $(id).classList.toggle('ly-hidden', id !== which));
        animate($(which)); window.scrollTo({ top: 0 }); spAuto();
    }
    function markNav(g) { document.querySelectorAll('#ly-side .ly-nav[data-g]').forEach(b => b.classList.toggle('on', b.dataset.g === g)); const x = $('ly-exit'); if (x) x.classList.toggle('ly-hidden', cur.page === 'today'); }
    function groupTabs(g) {
        refreshModes();
        const list = MODES.filter(m => m.group === g).map(m => ({ id: m.id, label: m.label, desc: m.desc, run: () => openMode(m.id) }));
        if (g === 'home') list.unshift({ id: '__today', label: 'Today', run: () => openToday() });
        if (g === 'test') list.unshift({ id: '__plan', label: 'Plan', run: () => openTestPage() });
        return list;
    }
    function openGroup(g) {
        refreshModes();
        if (g === 'home') return openToday();
        if (g === 'test' && !ST.last.test) return openTestPage();
        const last = ST.last[g], first = MODES.find(m => m.group === g);
        if (last === '__plan') return openTestPage();
        const id = MODES.some(m => m.id === last && m.group === g) ? last : first && first.id;
        if (id) openMode(id); else if (g === 'test') openTestPage();
    }
    /* side panel (calculator, solvers, equation sheet): open by default only where it helps (Practice, Test, Solver).
       Once the person shows or hides it themselves, their choice stands for the rest of the session. */
    let panelTouched = false, panelAuto = false;
    function hookPanel() {
        const f = window.toggleReferenceDrawer; if (typeof f !== 'function' || f.__ly) return;
        window.toggleReferenceDrawer = function () { if (!panelAuto) panelTouched = true; return f.apply(this, arguments); };
        window.toggleReferenceDrawer.__ly = true;
    }
    function autoPanel(g, id) {
        if (SPX) return spAuto();
        hookPanel(); if (panelTouched) return;
        const side = $('reference-sidebar'); if (!side || typeof window.toggleReferenceDrawer !== 'function') return;
        const want = g === 'practice' || g === 'test' || id === 'solver';
        if (side.classList.contains('hidden') === want) { panelAuto = true; try { window.toggleReferenceDrawer(); } catch (e) { } panelAuto = false; }
    }
    let navigating = false;
    function openMode(id) {
        const g = groupOf(id) || 'tools', m = MODES.find(x => x.id === id);
        if (id === '@labs') { closeOverlays(); ST.last[g] = id; save(); LABS.open(); return; }
        if (id === '@draw') { closeOverlays(); ST.last[g] = id; save(); LABS.open('diagram'); return; }
        if (m && m.overlay) { call(AD.go, id); return; }
        cur = { group: g, mode: id, page: 'mode' }; ST.last[g] = id; ST.lastMode = id; save();
        markNav(g); tabs(groupTabs(g), id); crumb([GROUPS.find(x => x[0] === g)[1], m ? m.label : id]);
        navigating = true; try { call(AD.go, id); } finally { navigating = false; }
        show('ly-content'); autoPanel(g, id);
    }
    /* called when the program changes its own view (a button inside it) */
    function sync(id) {
        if (navigating || !id) return;
        if (id === CFG.homeMode) { refreshModes(); openToday(true); return; }
        const g = groupOf(id); if (!g) return;
        cur = { group: g, mode: id, page: 'mode' }; ST.last[g] = id; save();
        markNav(g); tabs(groupTabs(g), id); const m = MODES.find(x => x.id === id); crumb([GROUPS.find(x => x[0] === g)[1], m ? m.label : id]);
        if ($('ly-content').classList.contains('ly-hidden')) show('ly-content'); else animate($('ly-content'));
        autoPanel(g, id);
    }

    /* ---------------- Today ---------------- */
    const bar = (p) => `<div class="ly-bar"><i data-w="${Math.max(0, Math.min(100, p || 0))}"></i></div>`;
    function fillBars(root) { requestAnimationFrame(() => requestAnimationFrame(() => root.querySelectorAll('.ly-bar>i[data-w]').forEach(i => i.style.width = i.dataset.w + '%'))); }
    let showAll = false;
    function openToday(quiet) {
        cur = { group: 'home', mode: '__today', page: 'today' }; markNav('home'); tabs(groupTabs('home'), '__today'); crumb(['Home']);
        const el = $('ly-today'), list = topics(), ns = nextStep(), due = call(AD.due) || 0, pl = plan(), w = weak(list);
        const nt = pl.find(x => daysTo(x.date) >= 0), r = nt && nt.type === 'test' ? readiness(nt, list) : null;
        const up = [];
        w.slice(0, 2).forEach(t => up.push({ t: `Practice ${t.label}`, d: `${Math.round(100 * acc(t))}% correct so far`, b: 'Practice', run: `LY.practice('${esc(t.id)}')` }));
        if (due) up.push({ t: `Review ${due} flashcard${due > 1 ? 's' : ''}`, d: 'Spaced review keeps them fresh', b: 'Review', run: 'LY.review()' });
        pl.slice(0, 2).forEach(x => up.push({ t: `${x.type === 'test' ? 'Prepare for' : 'Finish'} ${x.name}`, d: `${x.type === 'test' ? 'Test' : 'Assignment'} · ${fmtDate(x.date)} · ${when(x.date)}`, b: 'Open', run: x.type === 'test' ? 'LY.testPage()' : 'LY.testPage()' }));
        const fresh = list.find(t => !t.n); if (up.length < 4 && fresh) up.push({ t: `Start ${fresh.label}`, d: 'Not practiced yet', b: 'Start', run: `LY.practice('${esc(fresh.id)}')` });
        const shown = showAll ? list : list.slice(0, 12);
        const more = up.filter(u => u.t !== ns.title);
        el.innerHTML = `<div style="display:flex;align-items:baseline;gap:12px;flex-wrap:wrap"><h2 class="ly-h">${new Date().toLocaleDateString([], { weekday: 'long', month: 'long', day: 'numeric' })}</h2></div>
            <div class="ly-hero"><div><span class="ly-eb acc">${esc(ns.eb || 'Next step')}</span><h3 class="ly-h" style="font-size:22px">${esc(ns.title)}</h3><span class="ly-mut">${esc(ns.detail || '')}</span></div><button class="ly-btn pri" id="ly-nextgo">Start</button><button class="ly-btn" onclick="LY.palette()">Choose something else</button></div>
            <div class="${more.length ? 'ly-grid3' : 'ly-grid2'}">
              <div class="ly-card"><span class="ly-eb">Flashcards due</span><div class="ly-num">${due}</div><span class="ly-mut">${due ? 'About ' + Math.max(1, Math.round(due / 3)) + ' minutes' : 'Nothing due right now'}</span>${AD.reviewDue ? `<div><button class="ly-btn sm" onclick="LY.review()">${due ? 'Review now' : 'Open flashcards'}</button></div>` : ''}</div>
              <div class="ly-card"><span class="ly-eb">${nt ? (nt.type === 'test' ? 'Next test' : 'Next assignment') : 'Upcoming'}</span>${nt ? `<div class="ly-num" style="font-size:22px">${esc(nt.name)}</div><span class="ly-mut">${fmtDate(nt.date)} · ${when(nt.date)}</span>${r !== null ? `${bar(r)}<span class="ly-mut">${r}% ready, from your practice on its topics</span>` : ''}` : `<div class="ly-mut">No tests or assignments yet. Add one so ${esc(CFG.name)} and Lyceum Home can remind you.</div>`}<div><button class="ly-btn sm" onclick="LY.addItem()">Add a test or assignment</button></div></div>
              ${more.length ? `<div class="ly-card" style="grid-row:span 2"><span class="ly-eb">Up next</span><div>${more.length ? more.slice(0, 5).map(u => `<div class="ly-row"><div><b>${esc(u.t)}</b><span class="ly-mut">${esc(u.d)}</span></div><button class="ly-btn sm" onclick="${u.run}">${u.b}</button></div>`).join('') : '<div class="ly-empty">Practice a few problems and suggestions show up here.</div>'}</div></div>` : ''}
              <div class="ly-card" style="grid-column:${more.length ? 'span 2' : '1 / -1'}"><div style="display:flex;align-items:center;gap:8px"><span class="ly-eb">Topics</span><span class="ly-mut" style="margin-left:auto">Bar = share of your answers that were right</span></div>
                <div class="ly-units">${shown.map(t => { const a = acc(t); return `<button class="ly-unit" onclick="LY.practice('${esc(t.id)}')" title="Practice ${esc(t.label)}"><span class="ly-mut" style="font-size:11.5px">${a === null ? 'Not started' : Math.round(100 * a) + '% · ' + t.n + ' tries'}</span><b>${esc(t.label)}</b>${bar(a === null ? 0 : 100 * a)}</button>`; }).join('') || '<div class="ly-empty">No topics found.</div>'}</div>
                ${list.length > 12 ? `<div><button class="ly-btn sm ghost" onclick="LY.toggleAll()">${showAll ? 'Show fewer' : `Show all ${list.length} topics`}</button></div>` : ''}</div>
            </div>
            ${CFG.homeMode ? `<div class="ly-mut">The full dashboard with streaks, history and study plans is under <a href="#" onclick="LY.mode('${esc(CFG.homeMode)}');return false" style="color:var(--ly-acc)">Home › Overview</a>.</div>` : ''}`;
        $('ly-nextgo').onclick = () => call(ns.run);
        if (!quiet || $('ly-today').classList.contains('ly-hidden')) show('ly-today'); fillBars(el);
    }

    /* ---------------- Test page and planner ---------------- */
    function planHTML(pl) {
        return pl.length ? pl.map(x => { const r = x.type === 'test' ? readiness(x) : null, n = daysTo(x.date); return `<div class="ly-row"><span class="ly-dot" style="background:${x.type === 'test' ? 'var(--ly-acc)' : 'var(--ly-warn)'}"></span><div><b>${esc(x.name)}</b><span class="ly-mut">${x.type === 'test' ? 'Test' : 'Assignment'}${x.course && courseName(x.course) ? ' · ' + esc(courseName(x.course)) : ''} · ${fmtDate(x.date)} · <span style="${n <= 2 ? 'color:var(--ly-warn);font-weight:600' : ''}">${when(x.date)}</span>${r !== null ? ` · ${r}% ready` : ''}${x.notes ? ' · ' + esc(x.notes) : ''}</span></div>${x.type === 'test' && AD.practice ? `<button class="ly-btn sm" onclick="LY.prepare('${esc(x.id)}')">Prepare</button>` : ''}<button class="ly-btn sm ghost" title="Remove" aria-label="Remove ${esc(x.name)}" onclick="LY.delItem('${esc(x.id)}','${x.type}')">✕</button></div>`; }).join('') : '<div class="ly-empty">Nothing scheduled. Add your next test or assignment and it shows up here, on Today and in the Lyceum launcher.</div>';
    }
    const courseName = (id) => ((call(AD.courses) || []).find(c => c.id === id) || {}).name || '';
    function openTestPage() {
        cur = { group: 'test', mode: '__plan', page: 'test' }; ST.last.test = '__plan'; save(); markNav('test'); tabs(groupTabs('test'), '__plan'); crumb(['Test', 'Plan']);
        const el = $('ly-testpage'), list = topics(), w = weak(list).slice(0, 6), tm = MODES.filter(m => m.group === 'test');
        el.innerHTML = `<div style="display:flex;align-items:flex-end;gap:12px;flex-wrap:wrap"><div style="flex:1;min-width:260px"><h2 class="ly-h">Tests and assignments</h2><span class="ly-mut">Add your real dates. ${esc(CFG.name)} works out how ready you are and what to practice first, and Lyceum Home shows what is coming up.</span></div><button class="ly-btn pri" onclick="LY.addItem()">Add a test or assignment</button></div>
            <div class="ly-card">${planHTML(plan())}</div>
            <div class="ly-grid2">
              <div class="ly-card"><span class="ly-eb">Weakest topics</span>${w.length ? w.map(t => `<div class="ly-row"><div><b>${esc(t.label)}</b><span class="ly-mut">${Math.round(100 * acc(t))}% correct · ${t.n} tries</span>${bar(100 * acc(t))}</div><button class="ly-btn sm" onclick="LY.practice('${esc(t.id)}')">Practice</button></div>`).join('') : '<div class="ly-empty">Topics where you get under 70% right (after 3 tries) show up here.</div>'}</div>
              <div class="ly-card"><span class="ly-eb">Take a test</span>${tm.map(m => `<div class="ly-row"><div><b>${esc(m.label)}</b><span class="ly-mut">${esc(m.desc || '')}</span></div><button class="ly-btn sm" onclick="LY.mode('${esc(m.id)}')">Open</button></div>`).join('')}${AD.quiz && !tm.some(m => /quiz/i.test(m.id)) ? `<div class="ly-row"><div><b>Timed quiz</b><span class="ly-mut">A timed set with the solutions hidden until the end.</span></div><button class="ly-btn sm" onclick="LY.quiz()">Start</button></div>` : ''}${!tm.length && !AD.quiz ? '<div class="ly-empty">Practice problems are under Practice.</div>' : ''}</div>
            </div>`;
        show('ly-testpage'); fillBars(el);
    }
    function addItem() {
        const tl = topics(), canTopics = !!AD.addTest && tl.length, outs = (canTopics && call(AD.outcomes)) || [], cl = (call(AD.courses) || []).filter(c => c.id && c.ready);
        modal(`<h3>Add a test or assignment</h3><p class="ly-mut" style="margin:0 0 10px">It shows on Today, under Test, and on Lyceum Home.</p>
            <div class="ly-seg" id="ly-itype"><button class="on" data-t="test">Test</button><button data-t="assignment">Assignment</button></div>
            <div style="display:grid;grid-template-columns:2fr 1fr;gap:10px;margin-top:12px"><label class="ly-mut">Name<input class="ly-input" id="ly-iname" style="width:100%" placeholder="Test 2"></label><label class="ly-mut">Date<input class="ly-input" id="ly-idate" type="date" style="width:100%" min="${todayStr()}"></label></div>
            ${cl.length > 1 ? `<label class="ly-mut" style="display:block;margin-top:10px">Course<select class="ly-input" id="ly-icourse" style="width:100%">${cl.map(c => `<option value="${esc(c.id)}"${c.cur ? ' selected' : ''}>${esc(c.name)}</option>`).join('')}</select></label>` : ''}
            <label class="ly-mut" style="display:block;margin-top:10px">Notes (optional)<input class="ly-input" id="ly-inotes" style="width:100%" placeholder="Chapters, problem numbers, room…"></label>
            ${canTopics ? `<div id="ly-itopwrap">${outs.length ? `<details open style="margin-top:10px"><summary class="ly-mut" style="cursor:pointer">Outcomes it covers</summary><div id="ly-iouts" style="max-height:180px;overflow:auto;margin-top:6px;display:grid;grid-template-columns:1fr 1fr;gap:2px 12px">${outs.map(o => `<label style="font-size:13px;display:flex;gap:6px;align-items:center" title="${esc(o.title || '')}"><input type="checkbox" value="${esc(o.id)}">${esc(o.label)}</label>`).join('')}</div></details>` : ''}<details style="margin-top:10px"><summary class="ly-mut" style="cursor:pointer">${outs.length ? 'Topics it covers (picking an outcome ticks its topics; all if none are picked)' : 'Topics it covers (all if none are picked)'}</summary><div id="ly-itops" style="max-height:180px;overflow:auto;margin-top:6px;display:grid;grid-template-columns:1fr 1fr;gap:2px 12px">${tl.map(t => `<label style="font-size:13px;display:flex;gap:6px;align-items:center"><input type="checkbox" value="${esc(t.id)}">${esc(t.label)}</label>`).join('')}</div></details></div>` : ''}
            <div class="ly-acts"><button class="ly-btn" onclick="LY.close()">Cancel</button><button class="ly-btn pri" id="ly-isave">Add</button></div>`);
        let type = 'test';
        document.querySelectorAll('#ly-itype button').forEach(b => b.onclick = () => { type = b.dataset.t; document.querySelectorAll('#ly-itype button').forEach(x => x.classList.toggle('on', x === b)); const w = $('ly-itopwrap'); if (w) w.style.display = type === 'test' ? '' : 'none'; $('ly-iname').placeholder = type === 'test' ? 'Test 2' : 'Homework 5'; });
        $('ly-iname').focus();
        const outTopics = (ids) => new Set(outs.filter(o => ids.includes(o.id)).flatMap(o => o.topics || []));
        document.querySelectorAll('#ly-iouts input').forEach(cb => cb.onchange = () => {
            const o = outs.find(x => x.id === cb.value); if (!o) return;
            const keep = outTopics([...document.querySelectorAll('#ly-iouts input:checked')].map(i => i.value));
            document.querySelectorAll('#ly-itops input').forEach(i => { if ((o.topics || []).includes(i.value) && (cb.checked || !keep.has(i.value))) i.checked = cb.checked; });
        });
        $('ly-isave').onclick = () => {
            const name = $('ly-iname').value.trim() || (type === 'test' ? 'Test' : 'Assignment'), date = $('ly-idate').value, notes = $('ly-inotes').value.trim(), course = $('ly-icourse') ? $('ly-icourse').value : (call(AD.courseId) || '');
            if (!date) { $('ly-idate').focus(); return; }
            const tp = [...document.querySelectorAll('#ly-itops input:checked')].map(i => i.value), oc = [...document.querySelectorAll('#ly-iouts input:checked')].map(i => i.value);
            if (type === 'test' && AD.addTest) call(AD.addTest, { name, date, topics: tp, outcomes: oc, notes, course });
            else ST.assign.push({ id: 'a' + Date.now(), name, date, notes, type, topics: tp, course });
            save(); close(); toast(`${type === 'test' ? 'Test' : 'Assignment'} added`); refresh();
        };
    }
    function delItem(id, type) {
        if (type === 'test' && AD.delTest && !(ST.assign || []).some(a => a.id === id)) call(AD.delTest, id);
        else ST.assign = ST.assign.filter(a => a.id !== id);
        save(); refresh();
    }
    function prepare(id) { const x = plan().find(p => p.id === id); const w = weak().find(t => !x || !x.topics.length || x.topics.includes(t.id)); call(AD.practice, w ? w.id : (x && x.topics[0])); }
    function refresh() { if (cur.page === 'today') openToday(true); else if (cur.page === 'test') openTestPage(); summarySoon(); updateBadge(); }
    function updateBadge() { const b = $('ly-testbadge'); if (!b) return; const soon = plan().filter(x => daysTo(x.date) >= 0 && daysTo(x.date) <= 3).length; b.textContent = soon; b.classList.toggle('ly-hidden', !soon); }

    /* ---------------- overlays ---------------- */
    let ovEl = null;
    function modal(html, cls = '') { close(); ovEl = document.createElement('div'); ovEl.className = 'ly-ov'; ovEl.innerHTML = `<div class="ly-box ${cls}" role="dialog" aria-modal="true">${html}</div>`; ovEl.addEventListener('mousedown', (e) => { if (e.target === ovEl) close(); }); document.body.appendChild(ovEl); return ovEl.firstElementChild; }
    function close() { if (ovEl) { ovEl.remove(); ovEl = null; } }
    let toastT = null;
    function toast(t) { let e = $('ly-toast'); if (e) e.remove(); e = document.createElement('div'); e.id = 'ly-toast'; e.textContent = t; document.body.appendChild(e); clearTimeout(toastT); toastT = setTimeout(() => e.remove(), 2600); }

    /* ---------------- Ctrl+K ---------------- */
    function palItems() {
        refreshModes();
        const out = [{ l: 'Today', s: 'Home', run: openToday }, { l: 'Tests and assignments', s: 'Test', run: openTestPage }, { l: 'Add a test or assignment', s: 'Action', run: addItem }];
        MODES.forEach(m => out.push({ l: m.label, s: (GROUPS.find(g => g[0] === m.group) || [, ''])[1], run: () => openMode(m.id) }));
        if (window.LABS) LABS.here().forEach(d => out.push({ l: d.title, s: 'Lab', run: () => openLab(d.id) }));
        topics().forEach(t => out.push({ l: `Practice: ${t.label}`, s: 'Topic', run: () => call(AD.practice, t.id) }));
        if (AD.notes) topics().forEach(t => out.push({ l: `Notes: ${t.label}`, s: 'Topic', run: () => call(AD.notes, t.id) }));
        out.push({ l: 'Settings', s: 'Action', run: settings }, { l: 'Switch light and dark mode', s: 'Action', run: () => setAp({ mode: isDark(appearance()) ? 'light' : 'dark' }) }, { l: 'Focus mode', s: 'Action', run: () => focusMode(true) }, { l: 'Back up progress', s: 'Action', run: backup }, { l: 'Restore progress from a backup', s: 'Action', run: restore }, { l: "What's new", s: 'Action', run: () => whatsNew(true) });
        if (call(AD.hasCourses)) out.push({ l: 'Switch course', s: 'Action', run: () => call(AD.pickCourse) });
        return out;
    }
    /* full-text search of this subject's notes, for the palette: the same pages Lyceum Home indexes, but with the whole text */
    let noteIx = null, noteKey = '';
    function noteHits(q, max) {
        if (!AD.index) return [];
        const key = String(call(AD.courseId) || ''); if (!noteIx || noteKey !== key) { noteKey = key; LY_TXT.full = true; try { noteIx = (call(AD.index) || []).map(e => ({ e, t: e.t.toLowerCase(), h: [e.a].concat(e.h || []).join(' · ').toLowerCase(), x: (e.x || '').toLowerCase() })); } finally { LY_TXT.full = false; } }
        const words = q.toLowerCase().split(/\s+/).filter(Boolean), out = [];
        for (const n of noteIx) {
            let s = 0;
            for (const w of words) { const c = (n.t.includes(w) ? 30 : 0) + (n.h.includes(w) ? 12 : 0) + Math.min(n.x.split(w).length - 1, 12); if (!c) { s = 0; break; } s += c; }
            if (!s) continue; if (n.x.includes(q.toLowerCase())) s += 15; if (n.e.cid === key) s += 6; out.push([s, n]);
        }
        out.sort((a, b) => b[0] - a[0]);
        return out.slice(0, max).map(([, n]) => {
            const at = Math.max(0, n.x.indexOf(words.find(w => n.x.includes(w)) || words[0])), x = n.e.x || '', from = at > 50 ? x.indexOf(' ', at - 50) + 1 : 0;
            return { l: n.e.t, s: [n.e.c !== (call(AD.course) || '') && n.e.c, n.e.l].filter(Boolean).join(' · ') || 'Notes', d: (from ? '…' : '') + x.slice(from, from + 130) + '…', words, run: () => openHit(n.e, 'notes', q) };
        });
    }
    const markWords = (t, words) => { let h = esc(t); words.forEach(w => { if (w.length > 1) h = h.replace(new RegExp('(?![^<&]*[>;])' + esc(w).replace(/[.*+?^${}()|[\]\\]/g, '\\$&'), 'gi'), m => `<mark>${m}</mark>`); }); return h; };
    function palette(start) {
        const items = palItems(); let idx = 0, hits = items, allNotes = false;
        const box = modal(`<input id="ly-palin" placeholder="Search sections, topics and actions…" autocomplete="off" aria-label="Search"><ul id="ly-pallist" role="listbox"></ul><div class="ly-palhint">↑↓ choose · Enter open · Esc close${AD.search ? ' · searches every page of the notes' : ''}</div>`, 'ly-pal');
        const inp = $('ly-palin'), ul = $('ly-pallist');
        const render = () => {
            const q = inp.value.trim().toLowerCase();
            hits = q ? items.filter(i => i.l.toLowerCase().includes(q)).sort((a, b) => a.l.toLowerCase().indexOf(q) - b.l.toLowerCase().indexOf(q)).slice(0, 40) : items.slice(0, 14);
            if (q.length > 1) {
                const raw = inp.value.trim(), nh = noteHits(raw, allNotes ? 60 : 9), more = !allNotes && nh.length > 8;
                hits = (allNotes ? [] : hits.slice(0, nh.length ? 8 : 40)).concat(allNotes ? nh : nh.slice(0, 8));
                if (more) hits.push({ l: `All notes pages with “${raw}”`, s: 'Notes', stay: () => { allNotes = true; idx = 0; render(); } });
                if (AD.search) hits.push({ l: `Problem types, formulas and flashcards with “${raw}”`, s: 'Search', run: () => call(AD.search, raw) });
            }
            idx = Math.min(idx, Math.max(0, hits.length - 1));
            ul.innerHTML = hits.map((h, i) => `<li role="option" class="${i === idx ? 'on' : ''}" data-i="${i}"><span class="ly-pl">${h.words ? markWords(h.l, h.words) : esc(h.l)}${h.d ? `<em>${markWords(h.d, h.words)}</em>` : ''}</span><small>${esc(h.s)}</small></li>`).join('') || '<li>No matches</li>';
            ul.querySelectorAll('li[data-i]').forEach(li => li.onclick = () => go(+li.dataset.i));
            const on = ul.querySelector('li.on'); if (on) on.scrollIntoView({ block: 'nearest' });
        };
        const go = (i) => { const h = hits[i]; if (h && h.stay) { h.stay(); inp.focus(); return; } close(); if (h) setTimeout(() => call(h.run), 0); };
        inp.addEventListener('input', () => { idx = 0; allNotes = false; render(); });
        inp.addEventListener('keydown', (e) => { if (e.key === 'ArrowDown') { idx = (idx + 1) % Math.max(1, hits.length); render(); e.preventDefault(); } else if (e.key === 'ArrowUp') { idx = (idx - 1 + hits.length) % Math.max(1, hits.length); render(); e.preventDefault(); } else if (e.key === 'Enter') { go(idx); e.preventDefault(); } });
        if (typeof start === 'string') inp.value = start;
        render(); inp.focus(); return box;
    }

    /* ---------------- settings ---------------- */
    let setTab = 'appearance';
    function settings(tab) {
        if (tab) setTab = tab;
        const ap = appearance(), L = Object.entries(LOOKS), cacc = (ap.accents || {})[CFG.id] || '';
        const T = [['appearance', 'Appearance'], ['data', 'Progress'], ['keys', 'Shortcuts'], ['about', 'About']];
        const body = {
            appearance: `<h4>Layout</h4><div class="ly-seg" id="ly-layouts"><button data-classic="0" class="on">New layout</button><button data-classic="1">Classic layout</button></div><p class="ly-mut" style="margin:6px 0 0">Classic is the original ${esc(CFG.name)} screens and colors, without the sidebar. Switch back any time with the New layout button in the bottom corner.</p>
                <h4>Look</h4><div class="ly-looks">${L.map(([k, l]) => { const p = isDark(ap) ? l.dark : l.light; return `<button class="ly-look ${ap.look === k ? 'on' : ''}" data-look="${k}" style="font-family:${l.head || 'inherit'}"><i style="background:${p[0]};--a:${p[2]}"></i>${esc(l.name)}</button>`; }).join('')}</div>
                <h4>Mode</h4><div class="ly-seg" id="ly-modes">${[['dark', 'Dark'], ['light', 'Light'], ['system', 'Match ' + SYS_NAME]].map(([k, l]) => `<button data-mode="${k}" class="${ap.mode === k ? 'on' : ''}">${l}</button>`).join('')}</div>
                <h4>${esc(CFG.subject || CFG.name)} color</h4><div class="ly-swatches"><button class="ly-sw ${!cacc ? 'on' : ''}" data-acc="" title="Default" style="background:${CFG.accent}"></button>${SWATCHES.filter(c => c !== CFG.accent).map(c => `<button class="ly-sw ${cacc === c ? 'on' : ''}" data-acc="${c}" title="${c}" style="background:${c}"></button>`).join('')}</div>
                <h4>Comfort</h4><label class="ly-tog">Larger text<input type="checkbox" id="ly-big" ${ap.big ? 'checked' : ''}></label><label class="ly-tog">Reduce motion (no animations)<input type="checkbox" id="ly-still" ${ap.still ? 'checked' : ''}></label><label class="ly-tog">Type answers as real math (fractions, roots, powers)<input type="checkbox" id="ly-math" ${ap.math !== false ? 'checked' : ''}></label>
                <label class="ly-tog">Use these settings in every Lyceum program<input type="checkbox" id="ly-sync" ${!ST.own ? 'checked' : ''}></label>
                ${SPX ? `<h4>Side panel</h4><p class="ly-mut" style="margin:0 0 8px">Pick its tools, their order, the calculator size and where it shows. It always follows this look.</p><div class="ly-acts" style="justify-content:flex-start;margin-top:0"><button class="ly-btn sm" onclick="LY.panel()">Customize the side panel…</button></div>` : ''}
                ${AD.oldSettings ? `<div class="ly-acts" style="justify-content:flex-start"><button class="ly-btn sm" onclick="LY.close();LY.oldSettings()">More ${esc(CFG.name)} settings</button></div>` : ''}`,
            data: `<h4>Back up and restore</h4><p class="ly-mut">A backup is one file with all of your ${esc(CFG.name)} progress: answers, flashcards, tests and settings. Restore it on another computer, or after reinstalling.</p>
                <div class="ly-acts" style="justify-content:flex-start"><button class="ly-btn pri" onclick="LY.backup()">Back up progress…</button><button class="ly-btn" onclick="LY.restore()">Restore from a backup…</button></div>
                ${ST.lastBackup ? `<p class="ly-mut">Last backup: ${new Date(ST.lastBackup).toLocaleString()}</p>` : ''}
                <h4>Getting started</h4><div class="ly-acts" style="justify-content:flex-start"><button class="ly-btn sm" onclick="LY.tour()">Take the tour</button><button class="ly-btn sm" onclick="LY.close();LY.welcome()">Show the welcome again</button></div>`,
            keys: `<h4>Keyboard shortcuts</h4>${[['Ctrl K  or  /', 'Search sections, topics and actions'], ['1 to 5', 'Home, Learn, Practice, Test, Tools (Alt 1 to 5 also works while typing)'], ['N', 'New problem in Practice'], ['F  or  Ctrl Shift F', 'Focus mode on or off'], ['Ctrl ,', 'Settings'], ['?', 'This list'], ['Esc', 'Close a window or leave focus mode']].concat(inSuite() ? [['Ctrl 1 to 5', 'Lyceum Home, then each subject'], ['Ctrl Tab', 'Next subject (Ctrl Shift Tab: previous)']] : []).map(([k, d]) => `<div class="ly-row"><div><b>${d}</b></div><span class="ly-kbd">${k}</span></div>`).join('')}${CFG.moreKeys ? `<p class="ly-mut">${esc(CFG.moreKeys)}</p>` : ''}`,
            about: `<p><b>${esc(CFG.name)} v${esc(CFG.version)}</b> · ${esc(CFG.subject || '')}</p><p class="ly-mut">Part of Lyceum, the STEM study suite. Updates come with the Lyceum app.</p>${(CFG.history || []).slice(0, 3).map(h => `<h4>v${esc(h.v)} <span class="ly-mut" style="font-weight:400">${esc(h.date || '')}</span></h4><ul>${(h.items || []).map(i => `<li>${esc(i)}</li>`).join('')}</ul>`).join('')}`
        };
        const box = modal(`<div style="display:flex;align-items:center;gap:10px"><h3 style="flex:1">Settings</h3><button class="ly-btn sm ghost" onclick="LY.close()" aria-label="Close">✕</button></div>
            <div class="ly-seg" style="margin:8px 0 4px">${T.map(([k, l]) => `<button data-tab="${k}" class="${setTab === k ? 'on' : ''}">${l}</button>`).join('')}</div><div id="ly-setbody">${body[setTab]}</div>`);
        box.querySelectorAll('[data-tab]').forEach(b => b.onclick = () => settings(b.dataset.tab));
        box.querySelectorAll('[data-look]').forEach(b => b.onclick = () => { setAp({ look: b.dataset.look }); settings(); });
        box.querySelectorAll('[data-mode]').forEach(b => b.onclick = () => { setAp({ mode: b.dataset.mode }); settings(); });
        box.querySelectorAll('[data-acc]').forEach(b => b.onclick = () => { const a = Object.assign({}, appearance().accents); if (b.dataset.acc) a[CFG.id] = b.dataset.acc; else delete a[CFG.id]; setAp({ accents: a }); settings(); });
        const bind = (id, k) => { const e = $(id); if (e) e.onchange = () => setAp({ [k]: e.checked }); };
        bind('ly-big', 'big'); bind('ly-still', 'still'); bind('ly-math', 'math');
        box.querySelectorAll('[data-classic="1"]').forEach(b => b.onclick = () => setLayout(true));
        const sy = $('ly-sync'); if (sy) sy.onchange = () => { const ap2 = appearance(); ST.own = !sy.checked; ST.ap = ap2; save(); if (sy.checked) writeShared(ap2); applyTheme(); };
    }

    /* ---------------- classic layout: the program's original screens ---------------- */
    async function setLayout(classic) {
        const ap = Object.assign(appearance(), { classic }); ST.ap = ap; clearTimeout(saveT);
        const j = JSON.stringify(ST); try { localStorage.setItem(LKEY, j); } catch (e) { }
        if (NL()) { try { await Neutralino.storage.setData('lyceum_ui', j); } catch (e) { } }
        if (!ST.own) await writeShared(ap);
        if (CFG.mirror) await mirror(false);
        location.reload();
    }
    function classicBoot() {
        ready();
        const b = document.createElement('button'); b.id = 'ly-newlayout'; b.textContent = 'New layout';
        b.title = 'Switch back to the Lyceum layout'; b.onclick = () => setLayout(false);
        b.style.cssText = `position:fixed;right:14px;bottom:14px;z-index:9500;font:600 12px 'IBM Plex Sans',system-ui,sans-serif;padding:8px 14px;border-radius:999px;border:1px solid ${CFG.accent};background:#0b1222;color:#e2e8f0;cursor:pointer;box-shadow:0 6px 20px rgb(0 0 0 / .4)`;
        document.body.appendChild(b);
        writeSummary(); setInterval(writeSummary, 60000);
        if (CFG.mirror) { setInterval(() => mirror(false), 20000); window.addEventListener('beforeunload', () => mirror(false)); }
        document.addEventListener('visibilitychange', () => { if (document.hidden) { writeSummary(); if (CFG.mirror) mirror(false); } });
        if (AD.onRecord) call(AD.onRecord, () => { markDay(); summarySoon(); });
        window.addEventListener('focus', async () => { if (ST.own) return; const n = await readShared(); if (n && !n.classic) location.reload(); });
    }

    /* ---------------- backup and restore ---------------- */
    async function collect() {
        const o = { lyceumBackup: 1, app: CFG.id, name: CFG.name, version: CFG.version, at: new Date().toISOString(), storage: {}, local: {} };
        if (NL()) { try { const keys = await Neutralino.storage.getKeys(); for (const k of keys) { try { o.storage[k] = await Neutralino.storage.getData(k); } catch (e) { } } } catch (e) { } }
        try { Object.keys(localStorage).forEach(k => o.local[k] = localStorage.getItem(k)); } catch (e) { }
        return o;
    }
    async function backup() {
        const o = await collect(), json = JSON.stringify(o), fname = `${CFG.name}-backup-${todayStr()}.json`;
        try {
            if (NL() && Neutralino.os.showSaveDialog) {
                const p = await Neutralino.os.showSaveDialog(`Save your ${CFG.name} backup`, { defaultPath: fname, filters: [{ name: 'Lyceum backup', extensions: ['json'] }] });
                if (!p) return; await Neutralino.filesystem.writeFile(/\.json$/i.test(p) ? p : p + '.json', json);
            } else { const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([json], { type: 'application/json' })); a.download = fname; document.body.appendChild(a); a.click(); a.remove(); }
            ST.lastBackup = Date.now(); save(); toast('Backup saved');
        } catch (e) { toast('Could not save the backup: ' + (e.message || e)); }
    }
    async function restore() {
        let txt = null;
        try {
            if (NL() && Neutralino.os.showOpenDialog) { const p = await Neutralino.os.showOpenDialog(`Choose a ${CFG.name} backup`, { filters: [{ name: 'Lyceum backup', extensions: ['json'] }] }); if (!p || !p.length) return; txt = await Neutralino.filesystem.readFile(p[0]); }
            else txt = await new Promise((res) => { const i = document.createElement('input'); i.type = 'file'; i.accept = '.json,application/json'; i.onchange = () => { const f = i.files[0]; if (!f) return res(null); f.text().then(res); }; i.click(); });
        } catch (e) { toast('Could not open the file'); return; }
        if (!txt) return;
        let o = null; try { o = JSON.parse(txt); } catch (e) { }
        if (!o || !o.lyceumBackup) { modal(`<h3>That is not a Lyceum backup</h3><p class="ly-mut">Choose a file made with Back up progress.</p><div class="ly-acts"><button class="ly-btn" onclick="LY.close()">OK</button></div>`); return; }
        if (o.app !== CFG.id) { modal(`<h3>This backup is from ${esc(o.name || o.app)}</h3><p class="ly-mut">Open ${esc(o.name || 'that program')} to restore it.</p><div class="ly-acts"><button class="ly-btn" onclick="LY.close()">OK</button></div>`); return; }
        modal(`<h3>Restore this backup?</h3><p class="ly-mut">From ${new Date(o.at).toLocaleString()} (v${esc(o.version)}). It replaces the progress on this computer, then ${esc(CFG.name)} restarts.</p><div class="ly-acts"><button class="ly-btn" onclick="LY.close()">Cancel</button><button class="ly-btn pri" id="ly-rgo">Restore</button></div>`);
        $('ly-rgo').onclick = async () => {
            if (NL()) for (const [k, v] of Object.entries(o.storage || {})) { try { await Neutralino.storage.setData(k, v); } catch (e) { } }
            try { Object.entries(o.local || {}).forEach(([k, v]) => localStorage.setItem(k, v)); } catch (e) { }
            if (CFG.mirror) await mirror(false);
            location.reload();
        };
    }

    /* ---------------- welcome and what's new ---------------- */
    function welcome() {
        let step = 0, toured = false; try { toured = tourStore().getItem('lyceum:tour') === '1'; } catch (e) { }
        const steps = () => [
            `<h3>Welcome to ${esc(CFG.name)}</h3><p class="ly-mut">${esc(CFG.tagline || '')}</p><p style="font-size:14px;line-height:1.6">Everything is in five places on the left:</p><ul><li><b>Home</b>: your next step, flashcards due, upcoming tests and how each topic is going.</li><li><b>Learn</b>: notes, worked examples and formulas.</li><li><b>Practice</b>: problems, quizzes, flashcards and games.</li><li><b>Test</b>: your tests and assignments, readiness and practice tests.</li><li><b>Tools</b>: solvers, labs and references.</li></ul><p class="ly-mut">Press Ctrl K anywhere to search.</p>`,
            `<h3>${toured ? 'Pick a look' : `Welcome to ${esc(CFG.name)}`}</h3><p class="ly-mut">${toured ? '' : 'Pick a look first. '}You can change this any time in Settings. It applies to every Lyceum program.</p><div class="ly-looks">${Object.entries(LOOKS).map(([k, l]) => { const p = isDark(appearance()) ? l.dark : l.light; return `<button class="ly-look ${appearance().look === k ? 'on' : ''}" data-look="${k}" style="font-family:${l.head || 'inherit'}"><i style="background:${p[0]};--a:${p[2]}"></i>${esc(l.name)}</button>`; }).join('')}</div><h4>Mode</h4><div class="ly-seg">${[['dark', 'Dark'], ['light', 'Light'], ['system', 'Match ' + SYS_NAME]].map(([k, l]) => `<button data-mode="${k}" class="${appearance().mode === k ? 'on' : ''}">${l}</button>`).join('')}</div>`,
            `<h3>Your tests and assignments</h3><p class="ly-mut">Add the dates you know. ${esc(CFG.name)} shows a countdown and how ready you are, and Lyceum Home lists them across all of your subjects.</p><div class="ly-acts" style="justify-content:flex-start"><button class="ly-btn" onclick="LY.close();LY.addItem()">Add one now</button></div>${AD.pickCourse ? `<h4>Course</h4><p class="ly-mut">You are on ${esc(call(AD.course) || '')}. Switch any time from the box under the ${esc(CFG.name)} name.</p>` : ''}`
        ];
        const draw = () => {
            const s = toured ? steps() : steps().slice(1), box = modal(`<div class="ly-steps">${s.map((x, i) => `<i class="${i <= step ? 'on' : ''}"></i>`).join('')}</div>${s[step]}<div class="ly-acts"><button class="ly-btn ghost" id="ly-wskip">${step < s.length - 1 ? 'Skip' : 'Close'}</button>${toured && step === s.length - 1 ? '<button class="ly-btn" id="ly-wtour">Take the tour</button>' : ''}${step ? '<button class="ly-btn" id="ly-wback">Back</button>' : ''}<button class="ly-btn pri" id="ly-wnext">${step < s.length - 1 ? 'Next' : toured ? 'Start studying' : 'Show me around'}</button></div>`);
            box.querySelectorAll('[data-look]').forEach(b => b.onclick = () => { setAp({ look: b.dataset.look }); draw(); });
            box.querySelectorAll('[data-mode]').forEach(b => b.onclick = () => { setAp({ mode: b.dataset.mode }); draw(); });
            $('ly-wskip').onclick = () => { close(); };
            if ($('ly-wback')) $('ly-wback').onclick = () => { step--; draw(); };
            $('ly-wnext').onclick = () => { if (step < s.length - 1) { step++; draw(); } else { close(); if (!toured) tour(); } };
            if ($('ly-wtour')) $('ly-wtour').onclick = () => { close(); tour(); };
        };
        ST.welcomed = true; ST.seen = CFG.version; save(); draw();
    }
    // taking the tour in one subject counts for all four
    const tourStore = () => { try { return inSuite() ? window.parent.localStorage : localStorage; } catch (e) { return localStorage; } };
    /* the guided tour: the same walk in every subject, with this subject's own names */
    function tour() {
        if (!window.LyTour) return; close(); closeOverlays(); if (document.body.classList.contains('ly-focus')) focusMode(false);
        const has = g => MODES.filter(m => m.group === g).map(m => m.label), list = a => a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1], nav = g => `#ly-side .ly-nav[data-g="${g}"]`, narrow = innerWidth <= 640;
        const open = g => () => { if (narrow) document.body.classList.add('ly-sideopen'); closeOverlays(); openGroup(g); };
        LyTour([
            { title: `A short look around ${CFG.name}`, text: 'A few stops, under a minute. Use the arrow keys or the buttons, and leave any time with <b>Esc</b>.', go: open('home') },
            { at: nav('home'), go: open('home'), title: 'Home', text: 'Start here each day. It shows your <b>next step</b>, the flashcards that are due, and how each topic is going.' },
            { at: '#ly-course', go: open('home'), title: 'Course', text: `You are on <b>${esc(call(AD.course) || CFG.course || '')}</b>. ${call(AD.hasCourses) ? 'Click here to switch course. Each one keeps its own progress.' : ''}` },
            { at: nav('learn'), go: open('learn'), title: 'Learn', text: `Notes with figures and worked examples${has('learn').length > 1 ? `. The tabs at the top hold ${esc(list(has('learn')))}` : ''}.` },
            { at: nav('practice'), go: open('practice'), title: 'Practice', text: 'Problems with new numbers every time. Each one has hints and a full solution, and your results decide what Home suggests next.' },
            { at: nav('test'), go: open('test'), title: 'Test', text: 'Add your test dates to see a countdown and how ready you are, or take a practice test.' },
            { at: nav('tools'), go: open('tools'), title: 'Tools', text: '<b>Labs</b> you can play with, plus solvers and references.' },
            { at: '#lysp-rail', go: open('practice'), title: 'Side panel', text: 'A calculator and formula sheets that stay next to your work. Click an icon to open one. You can choose and reorder them in Settings.' },
            { at: '#ly-searchbtn', go: open('home'), title: 'Search', text: 'Press <b>Ctrl K</b> anywhere to jump to a topic, a lab or a setting. That’s everything.', done: 'Start studying' }
        ], () => { try { tourStore().setItem('lyceum:tour', '1'); } catch (e) { } document.body.classList.remove('ly-sideopen'); openGroup('home'); });
    }
    function whatsNew(force) {
        const h = (CFG.history || [])[0]; if (!h) return;
        if (!force && ST.seen === CFG.version) return;
        ST.seen = CFG.version; save();
        modal(`<span class="ly-eb acc">What’s new</span><h3>${esc(CFG.name)} v${esc(h.v)}</h3><ul>${(h.items || []).map(i => `<li>${esc(i)}</li>`).join('')}</ul><div class="ly-acts"><button class="ly-btn" onclick="LY.close();LY.settings('about')">Earlier versions</button><button class="ly-btn pri" onclick="LY.close()">Got it</button></div>`);
    }

    /* ---------------- focus mode ---------------- */
    function inSuite() { try { return window.parent !== window && !!window.parent.LYH; } catch (e) { return false; } }
    function focusMode(on) { document.body.classList.toggle('ly-focus', on); if (on) toast('Focus mode: press Esc to leave'); }

    /* ---------------- Lyceum Home search ---------------- */
    // plain text and headings out of chapter html, for the search index the adapters build
    const ENT = { nbsp: ' ', amp: '&', lt: '<', gt: '>', quot: '"', apos: "'", minus: '−', times: '×', middot: '·', deg: '°', rarr: '→', larr: '←', le: '≤', ge: '≥', ne: '≠', asymp: '≈', pi: 'π', theta: 'θ', mu: 'μ', Delta: 'Δ', Sigma: 'Σ', omega: 'ω', alpha: 'α', beta: 'β', gamma: 'γ', lambda: 'λ', sigma: 'σ', tau: 'τ', rho: 'ρ' };
    const flat = (v) => v == null ? '' : typeof v === 'string' ? v : Array.isArray(v) ? v.map(flat).join(' ') : typeof v === 'object' ? Object.values(v).map(flat).join(' ') : String(v);
    const untag = (h) => String(h).replace(/<(svg|script|style|math)\b[\s\S]*?<\/\1>/gi, ' ').replace(/<p class="cm-nav"[\s\S]*?<\/p>/gi, ' ')
        .replace(/<(br|\/p|\/li|\/h\d|\/div|\/tr)\b[^>]*>/gi, ' . ').replace(/<\/?(sub|sup|b|i|em|strong|span|a|code|small|u|var|mark)\b[^>]*>/gi, '').replace(/<[^>]+>/g, ' ')
        .replace(/&#(\d+);/g, (m, n) => String.fromCodePoint(+n)).replace(/&#x([0-9a-f]+);/gi, (m, n) => String.fromCodePoint(parseInt(n, 16))).replace(/&(\w+);/g, (m, n) => ENT[n] || ' ')
        .replace(/\\\(|\\\)|\\\[|\\\]/g, ' ').replace(/(\s*\.\s*){2,}/g, '. ').replace(/\s+/g, ' ').trim();
    window.LY_TXT = {
        plain: (v, max = 6000) => { const t = untag(flat(v)).replace(/^[.\s]+/, ''); return t.length > max && !LY_TXT.full ? t.slice(0, max) : t; },
        title: (h) => untag(h || ''),
        heads: (h) => [...String(h || '').matchAll(/<h[1-6][^>]*>([\s\S]*?)<\/h[1-6]>/gi)].map(m => untag(m[1]).replace(/[.\s]+$/, '')).filter(Boolean).slice(0, 30)
    };
    // after a search result opens, find the searched word on screen, scroll to it and light it up for a moment
    function markHit(q, tries = 12) {
        const words = String(q || '').toLowerCase().split(/\s+/).filter(w => w.length > 1); if (!words.length) return;
        // an open full-window panel (Book, Library, Exam prep) covers the page, so look only inside it
        const ov = openOverlays().map(([id]) => $(id)).filter(Boolean);
        const roots = ov.length ? ov : [...document.querySelectorAll('#ly-main, main, body')].filter(r => r.offsetParent !== null || r === document.body);
        const vis = (el) => { const r = el.getBoundingClientRect(); return r.width > 0 && r.height > 0 && getComputedStyle(el).visibility !== 'hidden'; };
        for (const root of roots) {
            const tw = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, { acceptNode: (n) => n.parentElement && !/^(SCRIPT|STYLE|TEXTAREA|INPUT|OPTION|TITLE|text|tspan)$/i.test(n.parentElement.tagName) && !n.parentElement.closest('nav,.ly-side,#ly-side,svg,.ly-hit') ? NodeFilter.FILTER_ACCEPT : NodeFilter.FILTER_REJECT });
            let n; while ((n = tw.nextNode())) {
                const low = n.nodeValue.toLowerCase(); let at = -1, w = '';
                for (const x of words) { const k = low.indexOf(x); if (k >= 0) { at = k; w = x; break; } }
                if (at < 0 || !vis(n.parentElement)) continue;
                const r = document.createRange(); r.setStart(n, at); r.setEnd(n, at + w.length);
                const m = document.createElement('mark'); m.className = 'ly-hit'; try { r.surroundContents(m); } catch (e) { continue; }
                m.scrollIntoView({ block: 'center', behavior: (appearance().still ? 'auto' : 'smooth') });
                setTimeout(() => m.classList.add('fade'), 2200); setTimeout(() => { const p = m.parentNode; if (p) { p.replaceChild(document.createTextNode(m.textContent), m); p.normalize(); } }, 3200);
                return;
            }
        }
        if (tries > 0) setTimeout(() => markHit(q, tries - 1), 250);
    }
    /* every lab, for the search on Lyceum Home */
    const labIndex = () => !window.LABS ? [] : LABS.list().filter(d => d.id !== 'diagram').map(d => ({ i: d.id, t: d.title, c: CFG.name + ' labs', cid: 'labs', l: d.cat, k: 'Lab', o: 'lab', a: (d.keys || '') + ' lab simulation', h: [], x: d.desc }));
    async function openHit(e, what, q) {
        if (e.o === 'lab') { const d = LABS.list().find(x => x.id === e.i); if (call(AD.startScreen) && AD.setCourse) { const c = (d && d.course || [])[0] || ((call(AD.courses) || []).find(x => x.ready) || {}).id; if (c) { call(AD.setCourse, c); await sleep(500); } } openLab(e.i); return 'lab'; }
        if (!AD.openHit) return;
        const r = await AD.openHit(e, what);
        if (what !== 'practice' && q) setTimeout(() => markHit(q), 350);
        return r;
    }
    // review the due cards of one course (Lyceum Home lists each course you take on its own line)
    async function reviewIn(cid) {
        if (cid && AD.setCourse && (call(AD.courses) || []).some(c => c.id === cid && !c.cur)) { call(AD.setCourse, cid); await sleep(500); }
        call(AD.reviewDue);
    }
    /* ---------------- summary for Lyceum Home ---------------- */
    let sumT = null, lastSum = '';
    function summarySoon() { clearTimeout(sumT); sumT = setTimeout(writeSummary, 1500); }
    // days with any answered question, for the study streak on Lyceum Home (last 120 days)
    function markDay() { const d = new Date(), k = `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`; ST.days = ST.days || []; if (!ST.days.includes(k)) { ST.days = ST.days.concat(k).slice(-120); save(); } }
    function summary() {
        const list = topics(), w = weak(list), ns = nextStep(), last = call(AD.last), started = list.filter(t => t.n);
        return {
            id: CFG.id, name: CFG.name, subject: CFG.subject, version: CFG.version, course: call(AD.course) || CFG.course || '', updatedAt: new Date().toISOString(),
            continue: last ? { title: last.title, detail: last.detail || '' } : null, next: { title: ns.title, detail: ns.detail || '' }, due: call(AD.due) || 0,
            courseId: call(AD.courseId) || '', courses: courseList(),
            weak: w.slice(0, 3).map(t => ({ id: t.id, label: t.label, pct: Math.round(100 * acc(t)) })),
            upcoming: plan().filter(x => daysTo(x.date) >= 0).slice(0, 12).map(x => ({ id: x.id, name: x.name, type: x.type, date: x.date, ready: x.type === 'test' ? readiness(x, list) : null, notes: x.notes || '', course: x.course || '', courseName: x.course ? courseName(x.course) : '' })),
            days: (ST.days || []).slice(-120), list: list.map(t => ({ id: t.id, label: t.label, pct: t.n ? Math.round(100 * acc(t)) : null })),
            topics: { total: list.length, started: started.length, avg: started.length ? Math.round(100 * started.reduce((s, t) => s + t.ok / t.n, 0) / started.length) : null }
        };
    }
    // every course of this subject with its flashcards due, whether or not it is the one open now
    function courseList() {
        const by = call(AD.dueBy) || {}, deck = call(AD.deckBy) || {}, cur = call(AD.courseId) || '', total = call(AD.total) || null;
        const list = (call(AD.courses) || []).filter(c => c.id);
        const one = (id, name, ready, isCur, due) => Object.assign({ id, name, ready, cur: isCur, due, total: isCur ? total : null }, deck[id] || { rated: 0, known: 0 });
        if (!list.length) return [one(cur, call(AD.course) || CFG.course || '', true, true, call(AD.due) || 0)];
        return list.map(c => one(c.id, c.name, !!c.ready, !!c.cur, c.cur ? (call(AD.due) || 0) : (by[c.id] || 0)));
    }
    async function writeSummary() {
        let s; try { s = summary(); } catch (e) { return; }
        const j = JSON.stringify(s), cmp = j.replace(/"updatedAt":"[^"]*"/, ''); if (cmp === lastSum) return; lastSum = cmp;
        if (!NL()) { try { localStorage.setItem('ly_summary_' + CFG.id, j); } catch (e) { } return; }
        try { const d = await lyDir(); if (d) await Neutralino.filesystem.writeFile(`${d}\\summary\\${CFG.id}.json`, j); } catch (e) { }
    }

    /* ---------------- keys ---------------- */
    function keys(e) {
        const k = e.key.toLowerCase(), typing = /^(input|textarea|select|math-field)$/i.test((e.target || {}).tagName || '') || (e.target && e.target.isContentEditable);
        if ((e.ctrlKey || e.metaKey) && k === 'k') { e.preventDefault(); e.stopImmediatePropagation(); palette(); return; }
        if ((e.ctrlKey || e.metaKey) && e.shiftKey && k === 'f') { e.preventDefault(); e.stopImmediatePropagation(); focusMode(!document.body.classList.contains('ly-focus')); return; }
        if ((e.ctrlKey || e.metaKey) && k === ',') { e.preventDefault(); settings(); return; }
        // plain keys (not while typing): the same sections as the sidebar, one search, one focus mode
        if (!typing && !e.ctrlKey && !e.metaKey && !e.altKey && !ovEl && !$('ly-cmenu') && !openOverlays().length) {
            const stop = () => { e.preventDefault(); e.stopImmediatePropagation(); };
            if (e.key === '/') { stop(); palette(); return; }
            if (e.key === '?') { stop(); settings('keys'); return; }
            if (/^[1-9]$/.test(e.key)) { stop(); const g = GROUPS[+e.key - 1]; if (g && document.querySelector(`.ly-nav[data-g="${g[0]}"]:not(.ly-hidden)`)) openGroup(g[0]); return; }
            if (k === 'f' && !e.shiftKey) { stop(); focusMode(!document.body.classList.contains('ly-focus')); return; }
        }
        if (e.altKey && /^[1-5]$/.test(e.key)) { const g = GROUPS[+e.key - 1]; if (g && document.querySelector(`.ly-nav[data-g="${g[0]}"]:not(.ly-hidden)`)) { e.preventDefault(); openGroup(g[0]); } return; }
        if (k === 'escape' && $('ly-cmenu')) { $('ly-cmenu').remove(); return; }
        if (k === 'escape') {
            if (ovEl) { close(); e.stopImmediatePropagation(); return; }
            if (document.body.classList.contains('ly-focus') && !typing) { focusMode(false); return; }
            // Esc leaves a full-window panel (book, exam prep, library) unless a dialog of the program is open on top of it
            const ov = openOverlays().filter(o => o[0] !== 'co' && o[0] !== 'pg');
            if (ov.length && !typing && !document.querySelector('#av-ov[style*="flex"],#co-share[style*="flex"]')) { e.preventDefault(); e.stopImmediatePropagation(); closeOverlays(); }
        }
    }

    /* ---------------- side panel: a rail of tools on the right with one drawer (Sam's option C) ----------------
     * The program's own tools (calculator, solvers, equation sheet, data tables) move out of its old side column
     * into one drawer beside a rail of tool buttons. Which tools show, their order, the calculator size, the tool
     * it opens on and where the panel shows are the person's choice (Customize), saved per subject in ST.panel.
     * Everything is drawn with the shell's variables, so the chosen look's fonts, colors, corners, light or dark
     * mode, larger text and reduce motion all apply. The tools keep their own elements and ids, so nothing in the
     * program that drives them changes. */
    const SPD = { order: null, off: [], calc: 'full', open: 'last', show: 'ask', problem: true, last: '' };
    let SPX = null, spOpen = false, spTouched = false, spForce = false, spTool = '';
    const spP = () => Object.assign({}, SPD, ST.panel || {}, { off: ((ST.panel || {}).off || []).slice() });
    function spSet(p) { ST.panel = Object.assign(spP(), p); save(); }
    const spCalc = () => SPX.tools.find(t => t.calc);
    const spSheet = () => SPX.tools.find(t => t.sheet);
    function spList() {
        const P = spP(), ids = SPX.tools.map(t => t.id), o = (P.order || []).filter(id => ids.includes(id));
        // a tool can belong to one course only (Physics 2's constants, Dynamics' n-t helper): `when` says if it applies now
        return o.concat(ids.filter(id => !o.includes(id))).map(id => SPX.tools.find(t => t.id === id)).filter(t => !t.when || call(t.when) !== false);
    }
    const spOn = (t, P) => !!t && !P.off.includes(t.id) && !(t.calc && P.calc === 'hidden');
    const spIcons = { left: '<path d="M15 18l-6-6 6-6"/>', right: '<path d="M9 18l6-6-6-6"/>' };
    const spSvg = (k) => `<svg viewBox="0 0 24 24" aria-hidden="true">${spIcons[k] || ICONS[k]}</svg>`;
    function panelInit() {
        const d = call(AD.panel); if (!d || !d.tools || !d.tools.length) return;
        SPX = d; SPX.tools = d.tools.filter(t => t.els && t.els.some(Boolean));
        const sp = document.createElement('aside'); sp.id = 'ly-sp'; sp.setAttribute('aria-label', 'Side panel');
        const cg = (spCalc() || {}).glyph || '=';
        sp.innerHTML = `<section class="lysp-drawer" id="lysp-drawer">
                <header class="lysp-head"><div><b id="lysp-title"></b><small id="lysp-sub"></small></div><button class="lysp-ib" id="lysp-cust" title="Customize the side panel" aria-label="Customize the side panel">${svg('set')}</button></header>
                <div class="lysp-body" id="lysp-body"><div class="lysp-card lysp-none" id="lysp-none" hidden><span class="ly-mut">Every tool is switched off.</span><button class="ly-btn sm" data-cust>Choose tools</button></div></div>
                ${d.dock ? `<label class="lysp-dock" id="lysp-dock" title="Quick calculator. Enter saves to the history, Ctrl+Enter sends the result to the answer box."><span class="lysp-dg">${esc(cg)}</span><input type="search" id="lysp-din" autocomplete="off" spellcheck="false" placeholder="${esc(d.dock.placeholder || 'Quick calculation')}" aria-label="Quick calculator"><output id="lysp-dout" class="mut"></output></label>` : ''}
            </section>
            <nav class="lysp-rail" id="lysp-rail" aria-label="Tools"></nav>`;
        document.body.appendChild(sp);
        const body = $('lysp-body');
        SPX.tools.forEach(t => {
            const p = document.createElement('div'); p.className = 'lysp-pane'; p.dataset.t = t.id; p.hidden = true;
            t.els.filter(Boolean).forEach(e => {
                if (t.flat !== false) e.classList.add('lysp-flat');
                if (e.tagName === 'DETAILS') { e.open = true; e.addEventListener('toggle', () => { if (!e.open) e.open = true; }); }
                e.classList.remove('hidden'); p.appendChild(e);
            });
            t.pane = p; body.appendChild(p);
        });
        (d.keypad || []).forEach(k => k && k.classList.add('lysp-keypad'));
        const prob = document.createElement('section'); prob.className = 'lysp-card lysp-prob'; prob.id = 'lysp-prob'; prob.hidden = true; body.appendChild(prob);
        sp.addEventListener('click', (e) => {
            const b = e.target.closest('[data-t],[data-cust],[data-sheet],#lysp-col,#lysp-cust'); if (!b) return;
            if (b.id === 'lysp-col') spShow(!spOpen, null, true);
            else if (b.id === 'lysp-cust' || b.hasAttribute('data-cust')) spCustomize();
            else if (b.hasAttribute('data-sheet')) { const s = spSheet(); if (s) spSelect(s.id); }
            else if (b.classList.contains('lysp-rb')) { if (spOpen && spTool === b.dataset.t) spShow(false, null, true); else spShow(true, b.dataset.t, true); }
        });
        if (d.dock) spDock();
        // a floating drawer (small windows) folds away when the page behind it is clicked
        document.addEventListener('pointerdown', (e) => { if (spOpen && spFloat() && !e.target.closest('#ly-sp,.ly-ov,#ly-toast')) spShow(false); }, true);
        // the program's own show/hide buttons (and its settings row) now open and close the drawer
        (d.toggles || []).forEach(n => { if (typeof window[n] === 'function') window[n] = function () { const vis = document.body.classList.contains('ly-spv'); spForce = true; spShow(!(spOpen && vis), null, true); }; });
        document.querySelectorAll('#ly-moreacts button').forEach(b => { if ((d.toggles || []).some(n => (b.getAttribute('onclick') || '').includes(n))) b.classList.add('lysp-dup'); });
        if (d.watch && window.MutationObserver) {
            let q = 0; const mo = new MutationObserver(() => { if (q) return; q = requestAnimationFrame(() => { q = 0; spProblem(); }); });
            d.watch().filter(Boolean).forEach(el => mo.observe(el, { childList: true, characterData: true, subtree: el.dataset.lyspDeep === '1' }));
        }
        document.documentElement.classList.add('ly-spm');
        spRail();
        const P = spP(), list = spList().filter(t => spOn(t, P));
        const first = P.open === 'calc' ? spCalc() : P.open === 'sheet' ? spSheet() : SPX.tools.find(t => t.id === P.last);
        spSelect((spOn(first, P) ? first : list[0] || {}).id, true);
        spAuto();
    }
    function spRail() {
        const P = spP(), rail = $('lysp-rail'); if (!rail) return;
        rail.innerHTML = spList().filter(t => spOn(t, P)).map(t => `<button class="lysp-rb" data-t="${esc(t.id)}" title="${esc(t.title || t.label)}" aria-label="${esc(t.title || t.label)}"><span class="lysp-g">${esc(t.glyph)}</span><span class="lysp-l">${esc(t.label)}</span></button>`).join('')
            + `<span class="ly-sp"></span><button class="lysp-ib" id="lysp-col"></button>`;
        spMark();
    }
    function spMark() {
        document.querySelectorAll('#lysp-rail .lysp-rb').forEach(b => { const on = spOpen && b.dataset.t === spTool; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on ? 'true' : 'false'); });
        const c = $('lysp-col'); if (c) { c.innerHTML = spSvg(spOpen ? 'right' : 'left'); c.title = spOpen ? 'Fold the panel into the rail' : 'Open the panel'; c.setAttribute('aria-label', c.title); }
    }
    function spSelect(id, quiet) {
        if (!SPX) return; const P = spP(), list = spList().filter(t => spOn(t, P));
        const t = list.find(x => x.id === id) || list.find(x => x.id === spTool) || list[0];
        $('lysp-none').hidden = !!t;
        SPX.tools.forEach(x => { x.pane.hidden = x !== t; });
        if (!t) { spTool = ''; $('lysp-title').textContent = 'Side panel'; $('lysp-sub').textContent = ''; spDockShow(); spProblem(); spMark(); return; }
        const changed = spTool !== t.id; spTool = t.id;
        $('lysp-title').textContent = t.title || t.label; $('lysp-sub').textContent = t.sub || '';
        call(t.onShow);
        if (changed && !quiet) animate(t.pane);
        if (P.last !== t.id) spSet({ last: t.id });
        spDockShow(); spProblem(); spMark();
    }
    function spShow(open, tool, user) {
        if (!SPX) return;
        if (user) spTouched = true;
        if (open && !document.body.classList.contains('ly-spv')) { spForce = true; spVis(); }
        if (tool) spSelect(tool);
        const was = spOpen; spOpen = !!open;
        document.body.classList.toggle('lysp-open', spOpen);
        call(SPX.legacy, spOpen);
        spMark(); spProblem();
        if (was !== spOpen) setTimeout(() => window.dispatchEvent(new Event('resize')), 260);
    }
    const spFloat = () => innerWidth <= 1180;
    function spVis() {
        const P = spP(), vis = P.show !== 'off' || spForce;
        document.body.classList.toggle('ly-spv', vis);
        document.querySelectorAll('.lysp-dup').forEach(b => b.classList.toggle('ly-hidden', P.show !== 'off'));
        return vis;
    }
    /* by default the panel stays folded into the rail until a tool is clicked; the person can have it open by itself in
       Practice and Test (or everywhere). Either way, opening or closing it themselves stands for the rest of the session. */
    function spAuto() {
        if (!SPX) return; const P = spP();
        if (!spVis()) { if (spOpen) spShow(false); return; }
        if (spTouched) { spProblem(); return; }
        // a full-window panel (Exam prep, the book, the arcade) counts as its section
        const o = openOverlays().find(x => x[0] !== 'co'), g = o ? o[2] : cur.group, page = o ? 'mode' : cur.page;
        const want = P.show !== 'ask' && page === 'mode' && (P.show === 'all' || g === 'practice' || g === 'test' || (!o && cur.mode === 'solver'));
        // on a small window the drawer floats over the page, so it opens only when asked
        if (want && !spOpen && spFloat()) { spProblem(); return; }
        if (want !== spOpen) spShow(want); else spProblem();
    }
    /* the quick calculator line at the bottom works the program's own calculator */
    function spDock() {
        const D = SPX.dock, din = $('lysp-din'), dout = $('lysp-dout');
        const read = () => { const r = call(D.read) || ''; dout.textContent = din.value.trim() ? r : ''; dout.classList.toggle('mut', !/\d/.test(r)); };
        const push = () => { const r = call(D.input); if (!r) return; r.value = din.value; r.dispatchEvent(new Event('input', { bubbles: true })); read(); };
        din.addEventListener('input', push);
        din.addEventListener('keydown', (e) => {
            if (e.key !== 'Enter') return; e.preventDefault(); push();
            if (e.ctrlKey || e.metaKey || e.shiftKey) { if (D.send) { call(D.send); toast('Sent to the answer box'); } } else if (D.save) { call(D.save); dout.classList.add('ok'); setTimeout(() => dout.classList.remove('ok'), 600); }
        });
        const r = call(D.input); if (r) r.addEventListener('input', () => { if (document.activeElement !== din) { din.value = r.value; read(); } });
        SPX.dockSync = () => { const r2 = call(D.input); if (r2 && document.activeElement !== din) { din.value = r2.value; read(); } };
    }
    function spDockShow() {
        const k = $('lysp-dock'); if (!k) return; const P = spP(), t = SPX.tools.find(x => x.id === spTool);
        k.hidden = P.calc === 'hidden' || !!(t && t.calc);
        document.documentElement.classList.toggle('lysp-line', P.calc === 'line');
        if (!k.hidden) call(SPX.dockSync);
    }
    /* "For this problem": the formulas for what is on screen, under the open tool (not under the sheet itself) */
    function spProblem() {
        const el = $('lysp-prob'); if (!el || !SPX) return;
        const P = spP(), t = SPX.tools.find(x => x.id === spTool);
        const d = P.problem && spOpen && SPX.problem && !(t && t.sheet) && cur.page === 'mode' ? call(SPX.problem, cur) : null;
        if (!d || !d.items || !d.items.length) { el.hidden = true; return; }
        const s = spSheet();
        const html = `<div class="lysp-ch"><span class="ly-eb acc">${esc(d.title)}</span>${s && spOn(s, P) ? `<button class="lysp-link" data-sheet>Full sheet</button>` : ''}</div>${d.sub ? `<span class="ly-mut lysp-ps">${esc(d.sub)}</span>` : ''}<div class="lysp-eqs">${d.items.slice(0, 8).map(x => `<div class="lysp-eq">${x}</div>`).join('')}</div>`;
        if (el._k !== html) { el.innerHTML = html; el._k = html; }
        el.hidden = false;
    }
    /* Customize: tools on or off and their order, calculator size, the tool it opens on, where it shows */
    function spCustomize() {
        if (!SPX) return;
        const P = spP(), c = spCalc(), s = spSheet(), nm = (t) => (t.title || t.label).length > 22 ? t.label : (t.title || t.label), cn = c ? nm(c) : 'Calculator';
        const seg = (k, opts) => `<div class="ly-seg" data-k="${k}">${opts.map(([v, l]) => `<button data-v="${v}" class="${P[k] === v ? 'on' : ''}">${esc(l)}</button>`).join('')}</div>`;
        const row = (t) => `<div class="lysp-crow${P.off.includes(t.id) ? ' off' : ''}" data-id="${esc(t.id)}"><button class="lysp-drag" title="Drag to reorder (or Alt + arrow keys)" aria-label="Move ${esc(t.label)}">⋮⋮</button><span class="lysp-g">${esc(t.glyph)}</span><span class="lysp-cn"><b>${esc(t.title || t.label)}</b>${t.sub ? `<small>${esc(t.sub)}</small>` : ''}</span><label class="lysp-sw" title="Show in the rail"><input type="checkbox" ${P.off.includes(t.id) ? '' : 'checked'} aria-label="Show ${esc(t.label)}"><i></i></label></div>`;
        const box = modal(`<div style="display:flex;align-items:center;gap:10px"><h3 style="flex:1">Customize the side panel</h3><button class="ly-btn sm ghost" onclick="LY.close()" aria-label="Close">✕</button></div>
            <p class="ly-mut" style="margin:2px 0 0">Saved for ${esc(CFG.name)} only. Its colors and fonts follow your look in Settings › Appearance.</p>
            <h4>Tools in the rail</h4><div class="lysp-clist" id="lysp-clist">${spList().map(row).join('')}</div>
            <p class="ly-mut" style="margin:6px 0 0;font-size:12px">Drag ⋮⋮ to change the order. Switch a tool off to take it out of the rail.</p>
            ${SPX.problem ? `<div class="lysp-crow" style="margin-top:12px"><span class="lysp-g">ƒ</span><span class="lysp-cn"><b>For this problem</b><small>The formulas for what is on screen, under each tool</small></span><label class="lysp-sw"><input type="checkbox" id="lysp-cprob" ${P.problem ? 'checked' : ''} aria-label="Show formulas for this problem"><i></i></label></div>` : ''}
            ${c ? `<h4>${esc(cn)}</h4>${seg('calc', SPX.keypad && SPX.keypad.some(Boolean) ? [['full', 'Full keypad'], ['line', 'One line'], ['hidden', 'Hidden']] : [['full', 'Shown'], ['hidden', 'Hidden']])}<p class="ly-mut" style="margin:6px 0 0;font-size:12px">${SPX.dock ? 'The quick line at the bottom of the panel uses the same calculator.' : ''}</p>` : ''}
            <h4>Open on</h4>${seg('open', [['last', 'Last tool used']].concat(c ? [['calc', cn]] : [], s ? [['sheet', nm(s)]] : []))}
            <h4>Show the panel</h4>${seg('show', [['ask', 'When I open it'], ['work', 'Practice and Test'], ['all', 'Everywhere'], ['off', 'Off']])}
            <p class="ly-mut" style="margin:6px 0 0;font-size:12px" id="lysp-showtxt"></p>
            <div class="ly-acts"><button class="ly-btn ghost" id="lysp-reset">Reset to default</button><button class="ly-btn pri" onclick="LY.close()">Done</button></div>`);
        const showTxt = () => { const v = spP().show; $('lysp-showtxt').textContent = v === 'ask' ? 'The rail is always there; the panel stays closed until you click a tool.' : v === 'work' ? 'The rail is always there; the panel opens by itself in Practice and Test.' : v === 'all' ? 'The panel opens on every screen.' : `Hidden. ${SPX.toggleName ? `The ${SPX.toggleName} button at the top` : 'The Side panel setting'} brings it back for a while.`; };
        showTxt();
        const apply = () => { spRail(); spSelect(spTool, true); spVis(); spProblem(); };
        box.querySelectorAll('.ly-seg[data-k]').forEach(g => g.addEventListener('click', (e) => {
            const b = e.target.closest('button[data-v]'); if (!b) return;
            g.querySelectorAll('button').forEach(x => x.classList.toggle('on', x === b));
            spSet({ [g.dataset.k]: b.dataset.v });
            if (g.dataset.k === 'show') { spForce = false; spTouched = false; showTxt(); spAuto(); }
            apply();
        }));
        const pr = $('lysp-cprob'); if (pr) pr.onchange = () => { spSet({ problem: pr.checked }); spProblem(); };
        const list = $('lysp-clist');
        const order = () => { spSet({ order: [...list.children].map(r => r.dataset.id) }); spRail(); };
        list.addEventListener('change', (e) => {
            const r = e.target.closest('.lysp-crow'); if (!r) return; const off = spP().off.filter(x => x !== r.dataset.id);
            if (!e.target.checked) off.push(r.dataset.id); r.classList.toggle('off', !e.target.checked); spSet({ off }); apply();
        });
        list.addEventListener('keydown', (e) => {
            const h = e.target.closest('.lysp-drag'); if (!h || !e.altKey || !/^Arrow(Up|Down)$/.test(e.key)) return; e.preventDefault();
            const r = h.parentElement, o = e.key === 'ArrowUp' ? r.previousElementSibling : r.nextElementSibling; if (!o) return;
            if (e.key === 'ArrowUp') list.insertBefore(r, o); else list.insertBefore(o, r); h.focus(); order();
        });
        // dragging with the pointer (HTML drag and drop is not reliable inside the app's window)
        list.addEventListener('pointerdown', (e) => {
            const h = e.target.closest('.lysp-drag'); if (!h || e.button) return; e.preventDefault();
            const r = h.parentElement; r.classList.add('drag');
            const mv = (ev) => {
                const rows = [...list.children].filter(x => x !== r), y = ev.clientY;
                const after = rows.find(x => { const b = x.getBoundingClientRect(); return y < b.top + b.height / 2; });
                if (after) { if (r.nextElementSibling !== after) list.insertBefore(r, after); } else if (list.lastElementChild !== r) list.appendChild(r);
            };
            // moving the row in the page drops pointer capture, so the window follows the pointer instead
            const up = () => { removeEventListener('pointermove', mv); removeEventListener('pointerup', up); removeEventListener('pointercancel', up); r.classList.remove('drag'); order(); };
            addEventListener('pointermove', mv); addEventListener('pointerup', up); addEventListener('pointercancel', up);
        });
        $('lysp-reset').onclick = () => { ST.panel = { last: spTool }; save(); spForce = false; spTouched = false; spAuto(); apply(); spCustomize(); };
    }

    /* ---------------- boot ---------------- */
    async function boot() {
        if (window.NL_PORT && window.Neutralino) { try { Neutralino.init(); } catch (e) { } }
        if (CFG.mirror && await mirror(true)) { location.reload(); return; }
        await load();
        if (appearance().classic) { for (let i = 0; i < 100 && AD.ready && !call(AD.ready); i++) await sleep(50); classicBoot(); return; }
        applyTheme(); deepTheme();
        for (let i = 0; i < 100 && AD.ready && !call(AD.ready); i++) await sleep(50);
        call(AD.init); [700, 1500, 3000].forEach(t => setTimeout(() => call(AD.init), t));
        if (call(AD.startScreen)) call(AD.autoPick);
        build(); try { panelInit(); } catch (e) { console.warn('[lyceum] side panel', e); }
        call(AD.watch, sync);
        window.addEventListener('keydown', keys, true);
        const start = ST.lastMode && MODES.some(m => m.id === ST.lastMode) && CFG.reopenLast ? ST.lastMode : null;
        if (start) openMode(start); else openToday();
        ready();
        updateBadge();
        for (let i = 0; call(AD.startScreen); i++) await sleep(300);
        if (!ST.welcomed) welcome(); else whatsNew(false);
        writeSummary(); setInterval(writeSummary, 60000);
        if (CFG.mirror) setInterval(() => mirror(false), 20000);
        document.addEventListener('visibilitychange', () => { if (document.hidden) { writeSummary(); if (CFG.mirror) mirror(false); } });
        window.addEventListener('beforeunload', () => { if (CFG.mirror) mirror(false); });
        if (AD.onRecord) call(AD.onRecord, () => { markDay(); summarySoon(); });
        // a rated flashcard (or any other saved progress) refreshes the counts Lyceum Home shows
        window.addEventListener('hub:saved', () => { summarySoon(); updateBadge(); });
        // Lyceum's settings (or the old launcher) can change the shared look while this subject is open
        window.addEventListener('focus', syncShared);
    }
    async function syncShared() { if (ST.own) return; const n = await readShared(); if (n && n.classic) { location.reload(); return; } if (JSON.stringify(n) !== JSON.stringify(shared)) { shared = n; applyTheme(); } }
    window.LY = {
        palette, settings, close, addItem, delItem, prepare, welcome, tour, backup, restore, toast, refresh,
        practice: (id) => call(AD.practice, id), review: reviewIn, quiz: () => call(AD.quiz), mode: openMode, testPage: openTestPage, today: openToday, exit: exitSection, overlays: () => openOverlays().map(o => o[0]),
        toggleAll: () => { showAll = !showAll; openToday(true); }, syncShared, oldSettings: () => call(AD.oldSettings), focus: focusMode, summary, applyTheme, ap: appearance, _st: () => ST,
        index: () => (call(AD.index) || []).concat(labIndex()), lab: openLab, openHit, markHit,
        panel: () => spCustomize(), panelRefresh: () => { refreshModes(); if (SPX) { spRail(); spSelect(spTool, true); } }, tools: (t) => spShow(t ? true : !spOpen, t || null, true)
    };
    // reveal the new layout (the build hides the page behind a loading screen until now)
    function ready() { const r = document.documentElement; if (r.classList.contains('ly-ready')) return; r.classList.add('ly-ready'); setTimeout(() => { const s = $('ly-splash'); if (s) s.remove(); }, 400); }
    const go = () => setTimeout(() => boot().catch(e => { console.error('[lyceum] boot failed', e); ready(); }), CFG.bootDelay || 120);
    if (document.readyState === 'complete') go(); else window.addEventListener('load', go);
})();
