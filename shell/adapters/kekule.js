/* Lyceum shell adapter for Kekulé. */
(function () {
    const $ = (id) => document.getElementById(id);
    const G = (n) => { try { return eval('typeof ' + n + ' !== "undefined" ? ' + n + ' : null'); } catch (e) { return null; } };
    // the subject picker module; Euler has an unrelated SP (a table of special angles)
    const SPK = () => { const s = G('SP'); return s && typeof s.pick === 'function' && typeof s.start === 'function' ? s : null; };
    const has = (n) => { try { return typeof eval(n) !== 'undefined'; } catch (e) { return false; } };
    const ST = () => (typeof store !== 'undefined' ? store : null);
    const chs = () => (typeof CH !== 'undefined' ? CH : []);

    /* side panel tools (the shell's rail + drawer): the data boxes of the old side column, moved as they are */
    function panel() {
        const side = $('side'); if (!side) return null;
        if (!side.children.length && typeof window.renderSide === 'function') window.renderSide();
        const boxes = [...side.querySelectorAll(':scope > .sbox')];
        const KNOWN = [[/pK/i, 'pka', 'pKₐ', 'pKa', 'Approximate pKa values', 'Acid strength by functional group'],
            [/IR/, 'ir', 'IR', 'IR', 'IR absorptions', 'Wavenumbers in cm⁻¹'],
            [/NMR/i, 'nmr', 'δ', 'NMR', '¹H NMR shifts', 'Chemical shifts in ppm'],
            [/lectroneg/i, 'en', 'χ', 'Elements', 'Electronegativity and atomic mass', 'Pauling values and g/mol']];
        const tools = [];
        boxes.forEach((b, i) => {
            if ($('cs') && b.contains($('cs'))) { const h = b.querySelector(':scope > div'); if (h && !h.querySelector('input')) h.remove(); const m = b.querySelector(':scope > .muted'); if (m && !m.id) m.remove(); const kk = b.querySelector(':scope > .k'); if (kk) kk.remove(); tools.push({ id: 'mm', glyph: 'M', label: 'Molar mass', title: 'Molar mass and formula', sub: 'Formula weight, Hill formula and degrees of unsaturation', els: [b], calc: true }); return; }
            const t = (b.querySelector('summary') || {}).textContent || '', k = KNOWN.find(x => x[0].test(t));
            if (k) { const d = b.querySelector('details'); if (d) d.open = true; tools.push({ id: k[1], glyph: k[2], label: k[3], title: k[4], sub: k[5], els: [b] }); }
            else tools.push({ id: 'box' + i, glyph: '•', label: t.trim().split(/\s+/)[0] || 'Data', title: t.trim(), els: [b] });
        });
        return {
            tools,
            dock: { input: () => $('cs'), read: () => { const o = $('cs-o'); if (!o) return ''; const m = [...o.querySelectorAll('b')].find(x => /g\/mol/.test(x.textContent)); return m ? m.textContent : o.textContent; }, placeholder: 'Molar mass: C6H12O6' },
            toggles: ['toggleSide'], toggleName: 'Side panel',
            legacy: (open) => { const s2 = ST(); if (s2) s2.set('side', open); }
        };
    }
    window.LY_AD = {
        panel,
        ready: () => typeof window.go === 'function' && has('CH') && has('chStats') && (!SPK() || !!$('sp-start')),
        modes: () => {
            const out = [{ id: 'home', label: 'Overview', group: 'home', desc: 'Progress by chapter, test dates and exam history.' }];
            document.querySelectorAll('.hb-nav .hb-btn[data-v]').forEach(b => {
                const v = b.dataset.v; if (v === 'home') return;
                const g = ((b.closest('.grp') || {}).firstElementChild || {}).textContent || 'Tools';
                out.push({ id: v, label: b.textContent.trim(), group: g.trim().toLowerCase() });
            });
            return out;
        },
        go: (id) => window.go(id),
        watch: (cb) => { const o = window.go; window.go = function (v) { const r = o.apply(this, arguments); try { cb(v); } catch (e) { } return r; }; },
        header: () => $('app-head'),
        headerActions: () => [...document.querySelectorAll('#app-head .hd-row2 button')].map(b => { b.className = 'ly-btn sm'; return b; }).concat((() => { const b = document.createElement('button'); b.className = 'ly-btn sm'; b.textContent = 'Molar mass'; b.onclick = () => window.openCalc && openCalc(); return [b]; })()),
        topics: () => chs().map(c => { const s = chStats(c.n); return { id: 'ch' + c.n, label: (c.n ? c.n + '. ' : '') + c.short, n: s[1], ok: s[0] }; }),
        due: () => typeof window.kekDue === 'function' ? window.kekDue() : 0,
        dueBy: () => { const n = typeof window.kekDue === 'function' ? window.kekDue() : 0; return n ? { [(window.LY_AD.courseId && window.LY_AD.courseId()) || 'o1']: n } : {}; },
        newCards: () => typeof window.kekNew === 'function' ? window.kekNew() : 0,
        deckBy: () => { if (typeof window.kekDeck !== 'function') return {}; const d = window.kekDeck(); return { [(window.LY_AD.courseId && window.LY_AD.courseId()) || 'o1']: { rated: d.rated, known: d.known } }; }, total: () => typeof window.kekDeck === 'function' ? window.kekDeck().total : 0,
        reviewDue: () => typeof window.kekReview === 'function' ? window.kekReview() : window.go('cards'),
        practice: (id) => { const n = id ? +String(id).replace('ch', '') : 'all'; if (typeof startPractice === 'function') startPractice(n); else window.go('practice'); },
        notes: (id) => window.go('learn', +String(id).replace('ch', '')),
        last: () => { const s = ST(); if (!s) return null; const l = s.get('lastch', {}); const best = Object.entries(l).sort((a, b) => b[1] - a[1])[0]; if (!best) return null; const c = chs().find(x => String(x.n) === String(best[0])); if (!c) return null; return { title: 'Continue ' + c.short, detail: c.title, run: () => window.go('learn', c.n) }; },
        tests: () => { const s = ST(); return s ? s.get('tests', []).map((t, i) => ({ id: 'k' + i + '_' + t.date, name: t.name, date: t.date, topics: (t.chs || []).map(n => 'ch' + n), notes: t.notes || '', course: t.course || '' })) : []; },
        addTest: (t) => { const s = ST(); const all = chs().map(c => c.n); const list = s.get('tests', []); list.push({ name: t.name, date: t.date, notes: t.notes || '', course: t.course || '', chs: t.topics && t.topics.length ? t.topics.map(x => +x.replace('ch', '')) : all }); s.set('tests', list); if (typeof renderTests === 'function') try { renderTests(); } catch (e) { } },
        delTest: (id) => { const s = ST(); const i = +String(id).split('_')[0].slice(1); const list = s.get('tests', []); list.splice(i, 1); s.set('tests', list); },
        quiz: () => window.go('exam'),
        search: (q) => { if (typeof openSearch !== 'function') return; openSearch(); setTimeout(() => { const i = $('sq'); if (i) { i.value = q; if (typeof runSearch === 'function') runSearch(); } }, 30); },
        oldSettings: () => window.openSettings && openSettings(),
        course: () => { const sp = SPK(); if (sp && sp.cur && window.SP_CONF) { const c = SP_CONF.subjects.find(x => x.id === sp.cur); if (c) return c.name; } return 'Organic Chemistry I'; },
        together: () => { const c = G('CO'); if (c) c.show(); },
        pickCourse: () => { const sp = SPK(); if (sp) sp.start(); },
        courses: () => {
            const cm = G('CM'), sp = SPK();
            if (cm) { const e = $('cm-start'); if (!e) return []; return [...e.querySelectorAll('.cm-card[onclick*="CM.pick"]')].map(c => { const id = (c.getAttribute('onclick').match(/'(\w+)'/) || [])[1]; return { id, name: (c.querySelector('h2') || c).textContent.trim(), ready: true, cur: id === cm.sub }; }).concat([...e.querySelectorAll('.cm-soon .cm-card h2, .cm-soon h2')].map(h => ({ id: '', name: h.textContent.trim(), ready: false }))); }
            if (sp && window.SP_CONF) return SP_CONF.subjects.map(c => ({ id: c.id, name: c.name, ready: !!c.ready, cur: c.id === sp.cur }));
            return [];
        },
        setCourse: (id) => { const cm = G('CM'), sp = SPK(); if (cm) cm.pick(id); else if (sp) sp.pick(id); },
        hasCourses: () => !!SPK(),
        startScreen: () => { const e = $('sp-start'); return e && !e.classList.contains('hidden') ? e : null; },
        autoPick: () => {
            const sp = SPK(), e = $('sp-start'); if (!sp || !e || e.classList.contains('hidden') || !window.SP_CONF) return false;
            let last = null; try { last = localStorage.getItem('sp_last_' + SP_CONF.key); } catch (x) { }
            const ready = SP_CONF.subjects.filter(x => x.ready), id = last && ready.some(x => x.id === last) ? last : ready.length === 1 ? ready[0].id : null;
            if (id) { sp.pick(id); return true; } return false;
        },
        onRecord: (cb) => { if (typeof window.record === 'function') { const o = window.record; window.record = function () { const r = o.apply(this, arguments); try { cb(); } catch (e) { } return r; }; } }
    };
    /* ---- Lyceum Home search: one entry per chapter lesson ---- */
    const curCourse = () => { const c = (window.LY_AD.courses() || []).find(x => x.cur); return c ? c.id : ''; };
    function index() {
        const t = window.LY_TXT, L = typeof LESSONS !== 'undefined' ? LESSONS : {}, course = window.LY_AD.course();
        return chs().map(c => ({ i: 'ch' + c.n, t: t.title((c.n ? c.n + '. ' : '') + (c.title || c.short)), c: course, cid: curCourse(), l: c.n ? 'Ch ' + c.n : 'Toolbox', k: 'Chapter', o: 'learn', a: c.short || '', h: t.heads(L[c.n] || ''), x: t.plain(L[c.n] || ''), p: 'ch' + c.n }));
    }
    async function openHit(e, what) {
        if (e.cid && e.cid !== curCourse()) { window.LY_AD.setCourse(e.cid); await new Promise(r => setTimeout(r, 500)); }
        if (what === 'practice') { window.LY_AD.practice(e.p || e.i); return 'practice'; }
        window.LY_AD.notes(e.i); return 'learn';
    }
    Object.assign(window.LY_AD, { index, openHit, courseId: curCourse });
})();
