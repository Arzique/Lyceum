/* =====================================================================
 * LY_MATH: type answers as real math (fractions, roots, powers).
 * Uses MathLive (MIT, suite/vendor/mathlive), loaded only once an answer box is on the screen.
 * The subject's own <input> stays in the page and always holds the plain text (3/4, sqrt(2), x^(2)),
 * so every checker, hint and "send to answer" button keeps working. The math field sits on top of it.
 * ===================================================================== */
window.LY_MATH = (() => {
    const CFGID = (window.LY_CFG || {}).id;
    const SEL = { calcmaster: 'input.ans-in[data-uid],.hb-qin input,.hb-stp input', chemmaster: 'input.fin[data-num]' }[CFGID] || 'input.pp-in:not(#sci-calc-input)';
    const BASE = '../vendor/mathlive/';
    let state = 0; // 0 not loaded, 1 loading, 2 ready, -1 not available
    const on = () => { try { return window.LY && LY.ap ? LY.ap().math !== false : true; } catch (e) { return true; } };
    const ok = el => el && el.tagName === 'INPUT' && (!el.type || el.type === 'text') && el.matches(SEL) && !el.disabled && !el.readOnly;

    function load() {
        if (state) return; state = 1;
        const s = document.createElement('script'); s.src = BASE + 'mathlive.min.js';
        s.onload = () => {
            try {
                const M = window.MathfieldElement || MathLive.MathfieldElement;
                M.fontsDirectory = new URL(BASE + 'fonts', location.href).href; M.soundsDirectory = null; M.plonkSound = null; M.keypressSound = null;
                state = 2; const a = document.activeElement; if (ok(a) && on() && !a.value) mount(a, true);
            } catch (e) { state = -1; console.warn(e); }
        };
        s.onerror = () => { state = -1; }; document.head.appendChild(s);
    }

    /* ---------- LaTeX from the field -> the plain text the checkers read ---------- */
    const NAMES = { pi: 'π', theta: 'θ', phi: 'φ', varphi: 'φ', rho: 'ρ', infty: 'inf', cdot: '*', times: '*', div: '/', ast: '*', langle: '<', rangle: '>', lbrack: '[', rbrack: ']', lbrace: '{', rbrace: '}', lparen: '(', rparen: ')', le: '<=', leq: '<=', ge: '>=', geq: '>=', lt: '<', gt: '>', ne: '!=', neq: '!=', pm: '±', exponentialE: 'e', degree: '°', vert: '|', lvert: '|', rvert: '|', mid: '|', prime: "'", cup: ' U ', alpha: 'alpha', beta: 'beta', gamma: 'gamma', lambda: 'lambda', omega: 'omega', mu: 'mu', sigma: 'sigma', differentialD: 'd', imaginaryI: 'i', minus: '-', colon: ':' };
    const FNS = { sin: 'sin', cos: 'cos', tan: 'tan', sec: 'sec', csc: 'csc', cot: 'cot', arcsin: 'asin', arccos: 'acos', arctan: 'atan', arctg: 'atan', sinh: 'sinh', cosh: 'cosh', tanh: 'tanh', ln: 'ln', log: 'log', exp: 'exp', lg: 'log' };
    const INVF = { sin: 'asin', cos: 'acos', tan: 'atan' };
    function plain(tex) {
        const s = String(tex || ''); let i = 0;
        const ws = () => { while (s[i] === ' ') i++; };
        const cmd = () => { const m = /^\\([a-zA-Z]+|.)/.exec(s.slice(i)); i += m[0].length; return m[1]; };
        const arg = () => { ws(); if (s[i] === '{') { i++; const r = seq('}'); i++; return r; } if (s[i] === '\\') { const p = i, c = cmd(); i = p; return /^(frac|sqrt)/.test(c) ? atom() : (i = p, one()); } return s[i++] || ''; };
        const one = () => { const c = cmd(); return NAMES[c] !== undefined ? NAMES[c] : FNS[c] || c; };
        const raw = () => { ws(); if (s[i] !== '{') return s[i++] || ''; let d = 0, r = ''; for (; i < s.length; i++) { if (s[i] === '{') { if (d++) r += '{'; } else if (s[i] === '}') { if (!--d) { i++; break; } r += '}'; } else r += s[i]; } return r; };
        const simple = t => /^(\d+(\.\d+)?|[a-zA-Zπθφρ])$/.test(t);
        const par = t => { t = unwrap(t); return simple(t) ? t : `(${t})`; };
        function fn(c) {
            let pow = '', base = '', f = FNS[c]; ws();
            for (let k = 0; k < 2; k++) { if (s[i] === '^') { i++; pow = arg(); } else if (s[i] === '_') { i++; base = arg(); } ws(); }
            if (pow === '-1' && INVF[f]) { f = INVF[f]; pow = ''; }
            let a;
            if (/^(\\left|\\mleft|\\bigl)?\s*(\(|\\lparen)/.test(s.slice(i))) { a = atom(); a = a[0] === '(' ? a.slice(1, -1) : a; }
            else { a = ''; for (;;) { ws(); const ch = s[i]; if (ch === undefined || /[+\-,=)}\]|<>&]/.test(ch) || /^\\(right|mright|cdot|times|rparen|rangle|le|ge|lt|gt)/.test(s.slice(i)) || (a && /^\\[a-zA-Z]+/.test(s.slice(i)) && FNS[/^\\([a-zA-Z]+)/.exec(s.slice(i))[1]])) break; a += atom(); } }
            let r = base && f === 'log' ? `(ln(${a})/ln(${base}))` : `${f}(${a})`;
            return pow ? `(${r})^(${pow})` : r;
        }
        function atom() {
            ws(); const c = s[i]; if (c === undefined) return '';
            if (c === '{') { i++; const r = seq('}'); i++; return r; }
            if (c === '^') { i++; const e = arg(); return e === '°' || e === '∘' || e === 'circ' ? '°' : e === '' ? '' : `^(${unwrap(e)})`; }
            if (c === '_') { i++; const e = arg(); return '_' + e; }
            if (c === '(') { i++; const r = seq(')'), cl = s[i] === ']' ? ']' : ')'; if (/[)\]]/.test(s[i])) i++; return `(${r}${cl}`; }
            if (c === '[') { i++; const r = seq(')'), cl = s[i] === ')' ? ')' : ']'; if (/[)\]]/.test(s[i])) i++; return `[${r}${cl}`; }
            if (c !== '\\') { i++; return c === '~' ? ' ' : c; }
            const n = cmd();
            if (/^[dt]?frac$|^cfrac$/.test(n)) { const a = arg(), b = arg(); return a === '' && b === '' ? '' : `${par(a)}/${par(b)}`; }
            if (n === 'sqrt') { ws(); let k = ''; if (s[i] === '[') { const e = s.indexOf(']', i); k = s.slice(i + 1, e); i = e + 1; } let a = arg(); a = unwrap(a); return k === '' || k === '2' ? `sqrt(${a})` : k === '3' ? `cbrt(${a})` : `(${a})^(1/${k})`; }
            if (n === 'left' || n === 'mleft') {
                ws(); let o = s[i] === '\\' ? one() : s[i++]; const r = seq('\\R'); ws(); if (/^\\m?right/.test(s.slice(i))) { cmd(); ws(); const cl = s[i] === '\\' ? one() : s[i++]; if (o === '.') o = ''; return o + r + (cl === '.' ? '' : cl || ''); } return o + r;
            }
            if (FNS[n]) return fn(n);
            if (/^(text|mathrm|operatorname|mathit|mathbf|textrm|mbox|boldsymbol)$/.test(n)) { const t = raw(); return FNS[t] ? fn(t) : t; }
            if (n === 'placeholder') { ws(); if (s[i] === '[') i = s.indexOf(']', i) + 1; raw(); return ''; }
            if (/^(displaystyle|textstyle|limits|nolimits|,|;|:|!|quad|qquad| |bigl|bigr|big)$/.test(n)) return /^( |:|quad|qquad)$/.test(n) ? ' ' : '';
            if (n === 'circ') return '°';
            return NAMES[n] !== undefined ? NAMES[n] : n === '%' || n === '$' ? n : n;
        }
        function seq(end) {
            const ps = []; // [text, is a fraction]
            while (i < s.length) {
                ws(); if (i >= s.length) break;
                if (end === ')' ? /[)\]]/.test(s[i]) : end !== '\\R' && s[i] === end) break;
                if (end && /^\\m?right(?![a-z])/.test(s.slice(i))) break;
                if (s[i] === '}') { if (end) break; i++; continue; }
                const fr = /^\\[dt]?frac(?![a-z])/.test(s.slice(i)), a = atom(); if (a !== '') ps.push([a, fr]);
            }
            let r = '';
            ps.forEach(([a, fr], k) => {
                const p = r[r.length - 1], nx = ps[k + 1] && ps[k + 1][0];
                if (fr && /^\d+\/\d+$/.test(a) && /(^|[^\d.\w)])\d+ *$/.test(r)) { r = r.replace(/(\d+) *$/, (_, m) => `(${m}+${a})`); return; } // 2 1/3 on the page is a mixed number
                if (fr && ((p && /[^+\-=,<>(|\s]/.test(p)) || (nx && /^[^+\-=,<>)|\s]/.test(nx)))) a = `(${a})`;
                r += p && /[a-z]/i.test(p) && /^[a-z]{2,}\(/.test(a) ? '*' + a : a;
            });
            return r;
        }
        return seq().replace(/\s+/g, ' ').trim();
    }
    function unwrap(a) { if (a[0] !== '(' || a[a.length - 1] !== ')') return a; let d = 0; for (let k = 0; k < a.length; k++) { if (a[k] === '(') d++; if (a[k] === ')' && !--d && k < a.length - 1) return a; } return a.slice(1, -1); }

    /* ---------- the field ---------- */
    const SHORT = { pi: '\\pi', theta: '\\theta', phi: '\\varphi', rho: '\\rho', sqrt: '\\sqrt{#?}', cbrt: '\\sqrt[3]{#?}', sin: '\\sin', cos: '\\cos', tan: '\\tan', sec: '\\sec', csc: '\\csc', cot: '\\cot', asin: '\\arcsin', acos: '\\arccos', atan: '\\arctan', arcsin: '\\arcsin', arccos: '\\arccos', arctan: '\\arctan', sinh: '\\sinh', cosh: '\\cosh', tanh: '\\tanh', ln: '\\ln', log: '\\log', exp: '\\exp', infinity: '\\infty', inf: '\\infty', '*': '\\cdot', '<=': '\\le', '>=': '\\ge' };
    const KEYS = { '(|)/()': '\\frac{#@}{#?}', '√(|)': '\\sqrt{#0}', '^2': '#@^{2}', '^(|)': '#@^{#?}', 'e^(|)': 'e^{#?}', 'π': '\\pi', '(|)': '\\left(#0\\right)', '|‖|': '\\left|#0\\right|', 'asin(|)': '\\arcsin\\left(#0\\right)', 'acos(|)': '\\arccos\\left(#0\\right)', 'atan(|)': '\\arctan\\left(#0\\right)', '*10^(|)': '\\cdot10^{#?}', '*': '\\cdot', '/': '\\frac{#@}{#?}', ', ': ',', '<|>': '\\left\\langle#0\\right\\rangle', 'θ': '\\theta', 'φ': '\\varphi', 'ρ': '\\rho' };
    const VAL = Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value');

    function texOf(v) {
        v = String(v || '').trim(); if (!v) return '';
        if (/^-?[\d.]+([eE][-+]?\d+)?$/.test(v)) return v;
        try { if (typeof MathPad !== 'undefined' && MathPad.texOf) { const t = MathPad.texOf(v); if (t) return t; } } catch (e) { }
        try { return MathLive.convertAsciiMathToLatex(v); } catch (e) { return v; }
    }

    function mount(el, focus) {
        if (el._mf || state !== 2) return;
        if (/^password|number$/.test(el.type)) return;
        let w = el.parentNode; if (!w.matches('.mp-wrap,.pp-wrap,.lym-wrap')) { w = document.createElement('span'); w.className = 'lym-wrap'; el.parentNode.insertBefore(w, el); w.appendChild(el); }
        const mf = document.createElement('math-field'), cs = getComputedStyle(el); mf._in = el; el._mf = mf;
        mf.className = 'lym'; mf.style.paddingLeft = cs.paddingLeft; mf.style.right = Math.max(0, (parseFloat(cs.paddingRight) || 0) - 6) + 'px'; mf.style.setProperty('--lym-c', cs.color);
        mf.style.fontSize = Math.max(16, parseFloat(cs.fontSize) * 1.15) + 'px';
        mf.setAttribute('aria-label', el.getAttribute('aria-label') || (el.labels && el.labels[0] ? el.labels[0].textContent.trim() : '') || el.title || 'Answer');
        w.appendChild(mf); el.classList.add('lym-on'); el.tabIndex = -1;
        mf.mathVirtualKeyboardPolicy = 'manual'; mf.smartSuperscript = false; mf.smartMode = false; mf.mathModeSpace = '\\:'; mf.menuItems = []; mf.inlineShortcuts = SHORT; mf.popoverPolicy = 'off'; mf.environmentPopoverPolicy = 'off';
        if (VAL.get.call(el)) mf.setValue(texOf(VAL.get.call(el)), { silenceNotifications: true });
        let h0 = 0, typed = false, mine = false, closing = false;
        const size = () => { if (!h0) h0 = el.offsetHeight; if (!h0) return; const c = mf.shadowRoot && mf.shadowRoot.querySelector('.ML__base'); const h = c ? c.getBoundingClientRect().height + 10 : 0; el.style.height = h > h0 ? Math.min(120, Math.ceil(h)) + 'px' : ''; };
        // code that fills the box (calculator, hints, clearing) also fills the field
        Object.defineProperty(el, 'value', { configurable: true, get() { return VAL.get.call(el); }, set(v) { const old = VAL.get.call(el); VAL.set.call(el, v); if (!mine && String(v ?? '') !== old) { mf._edited = false; mf.setValue(texOf(v), { silenceNotifications: true }); requestAnimationFrame(size); } } });
        el.focus = () => mf.focus(); el.blur = () => mf.blur(); el.select = () => { mf.focus(); mf.executeCommand('selectAll'); };
        const push = () => { const v = plain(mf.getValue('latex')); mine = true; VAL.set.call(el, v); mine = false; el.dispatchEvent(new Event('input', { bubbles: true })); requestAnimationFrame(size); };
        mf.addEventListener('input', (e) => { e.stopPropagation(); mf._edited = true; if (closing) { closing = false; const q = where(); if (inside(q) && fenced(q)) mf.executeCommand('moveAfterParent'); } push(); });
        const fe = (t, b) => el.dispatchEvent(new FocusEvent(t, { bubbles: b }));
        mf.addEventListener('focus', () => { el.classList.add('lym-foc'); fe('focus', false); fe('focusin', true); });
        mf.addEventListener('blur', () => { if (plain(mf.getValue('latex')) !== VAL.get.call(el) && mf._edited) push(); el.classList.remove('lym-foc'); fe('blur', false); fe('focusout', true); el.dispatchEvent(new Event('change', { bubbles: true })); });
        // typing 1/2+3 or x^2+1 means the same as it does in plain text: an operator leaves the bottom of a fraction or a power
        const where = () => { try { const m = mf._mathfield.model, a = m.at(m.position); return { b: a.parentBranch, p: a.parent, a }; } catch (e) { return null; } };
        const fenced = (q) => { try { const k = q.p.branch(q.b).filter(x => x.type !== 'first'); return k.length === 1 && (k[0].type === 'leftright'); } catch (e) { return false; } };
        const plainOf = (q) => { try { return q.p.branch(q.b).filter(x => x.type !== 'first').map(x => x.value || '?').join('').replace('−', '-'); } catch (e) { return '?'; } };
        const filled = (q) => { try { return q.p.branch(q.b).some(x => x.type !== 'first' && x.type !== 'placeholder') && q.a.type !== 'first'; } catch (e) { return false; } };
        const inside = (q) => q && q.p && (q.b === 'superscript' || (q.b === 'below' && q.p.type === 'genfrac') || (q.b === 'body' && q.p.type === 'surd'));
        mf.addEventListener('keydown', (e) => {
            if (e.key === 'Enter') { e.preventDefault(); e.stopPropagation(); push(); el.dispatchEvent(new KeyboardEvent('keydown', { key: 'Enter', code: 'Enter', bubbles: true, cancelable: true })); return; }
            if (e.key === 'Escape') { e.preventDefault(); mf.blur(); return; }
            if (/^Arrow/.test(e.key)) typed = false;
            if (e.ctrlKey || e.metaKey || e.altKey) return;
            if (typed && e.key.length === 1 && e.key !== ')') { const q = where(); if (inside(q) && q.a.type === 'leftright' && fenced(q)) mf.executeCommand('moveAfterParent'); } // e^(x+1)y
            if (typed && /^[+\-*/=,^]$/.test(e.key)) { for (let n = 0; n < 4; n++) { const q = where(); if (!inside(q) || !filled(q) || (e.key === '^' && q.b !== 'body')) break; if (e.key === '-' && q.a.type === 'first') break; mf.executeCommand('moveAfterParent'); } }
            if (e.key === '\\') { e.preventDefault(); e.stopImmediatePropagation(); return; }
            if (e.key === '|') { // |x|: the second bar closes the first
                e.preventDefault(); e.stopImmediatePropagation(); const q = where();
                if (q && q.p && q.p.type === 'leftright' && q.p.leftDelim === '|' && q.a.type !== 'first') mf.executeCommand('moveAfterParent'); else mf.insert('\\left|#0\\right|', { focus: true, selectionMode: 'placeholder' });
                push(); return;
            }
            if (typed && e.key === '(') { const q = where(); if (q && q.b === 'superscript' && /^-?\d+$/.test(plainOf(q))) mf.executeCommand('moveAfterParent'); } // sin^2(x)
            if (/^[/^]$/.test(e.key) || e.key === '(') typed = true;
            if (e.key === ')' && typed) closing = true;
        }, true);
        mf.addEventListener('keydown', (e) => { if (!e.ctrlKey && !e.metaKey && !e.altKey) e.stopPropagation(); }); // typing 2 or n is not a page shortcut
        mf.addEventListener('pointerdown', () => { typed = false; });
        mf._key = (t) => {
            typed = false; if (document.activeElement !== mf) mf.focus();
            if (t === '@left') mf.executeCommand('moveToPreviousChar'); else if (t === '@right') mf.executeCommand('moveToNextChar');
            else if (t === '@clear') { mf.setValue(''); push(); } else if (t === '@back') { mf.executeCommand('deleteBackward'); push(); }
            else { const m = /^([a-z]+)\(\|\)$/.exec(t); mf.insert(KEYS[t] || (m ? `\\${m[1]}\\left(#0\\right)` : t), { focus: true, selectionMode: 'placeholder' }); push(); }
        };
        if (focus) mf.focus(); requestAnimationFrame(size);
    }
    function unmount(el) { const mf = el._mf; if (!mf) return; delete el.value; delete el.focus; delete el.blur; delete el.select; el._mf = null; mf.remove(); el.classList.remove('lym-on', 'lym-foc'); el.style.height = ''; el.removeAttribute('tabindex'); }

    function init() {
        document.addEventListener('focusin', (e) => {
            const el = e.target; if (!e.isTrusted || !ok(el) || el._mf || !on()) return;
            if (state === 2) { e.stopImmediatePropagation(); mount(el, true); } else load();
        }, true);
        // answers are locked after a check: keep the look, stop the typing
        let t = 0; const look = () => { t = 0; const l = document.querySelectorAll(SEL); if (l.length && on()) { if (!state) (window.requestIdleCallback || setTimeout)(load); } l.forEach(el => { if (el._mf) { const d = el.disabled || el.readOnly; if (el._mf.readOnly !== d) el._mf.readOnly = d; } }); };
        new MutationObserver(() => { if (!t) t = setTimeout(look, 120); }).observe(document.body, { childList: true, subtree: true, attributes: true, attributeFilter: ['disabled', 'readonly'] });
        look();
    }
    const apply = () => { if (!on()) document.querySelectorAll('input.lym-on').forEach(unmount); };
    return { init, plain, mount, apply, on };
})();
(function () { const go = () => setTimeout(LY_MATH.init, 300); if (document.readyState === 'complete') go(); else window.addEventListener('load', go); })();
