/* Lyceum shell adapter for the programs built on the shared Study Hub (Euler, Newton, Varignon). */
(function () {
    const $ = (id) => document.getElementById(id);
    const G = (n) => { try { return eval('typeof ' + n + ' !== "undefined" ? ' + n + ' : null'); } catch (e) { return null; } };
    // the subject picker module; Euler has an unrelated SP (a table of special angles)
    const SPK = () => { const s = G('SP'); return s && typeof s.pick === 'function' && typeof s.start === 'function' ? s : null; };
    const H = () => G('Hub'), S = () => (H() && H().state && H().state()) || null, A = () => (H() && H().ad && H().ad()) || null;
    const visible = (id) => { const b = $('mode-btn-' + id); if (!b) return true; return !(b.classList.contains('hidden') || b.style.display === 'none' || b.hidden); };
    const PK = () => G('CM') || SPK();
    const course = () => {
        const cm = G('CM'); if (cm && cm.sub) { const c = document.querySelector(`.cm-card[onclick*="'${cm.sub}'"] h2`); if (c) return c.textContent; }
        const sp = SPK(); if (sp && sp.cur && window.SP_CONF) { const c = SP_CONF.subjects.find(x => x.id === sp.cur); if (c) return c.name; }
        return (window.LY_CFG || {}).course || '';
    };
    const startEl = () => { const e = $('cm-start') || $('sp-start'); return e && !e.classList.contains('hidden') ? e : null; };
    window.LY_AD = {
        ready: () => !!(A() && S() && typeof window.switchMode === 'function' && document.querySelector('nav[aria-label="Modes"]') && (!G('CM') || $('cm-start')) && (!SPK() || $('sp-start'))),
        modes: () => {
            const seen = new Set(), out = [{ id: 'hub', label: 'Overview', group: 'home', desc: 'The full dashboard: streak, history, study plans and every topic.' }];
            (A().modes || []).forEach(m => { if (!visible(m.id)) return; const k = m.group + '|' + m.label; if (seen.has(k)) return; seen.add(k); out.push({ id: m.id, label: m.label, group: m.group, desc: m.desc }); });
            document.querySelectorAll('.hb-nav button[id$="-navbtn"]').forEach(b => {
                if (b.id === 'co-navbtn') return; const l = b.textContent.trim();
                out.push({ id: '@' + b.id, label: l, overlay: true, group: /diagram/i.test(l) ? 'practice' : /exam/i.test(l) ? 'test' : /book|library|glossary/i.test(l) ? 'learn' : 'tools',
                    desc: /diagram/i.test(l) ? 'Sketch shear and moment diagrams for a random beam by dragging points, then check them point by point.' : /graph/i.test(l) ? 'Plot f(x) and g(x) with f′, a tangent line, the area between a and b, and sliders for any constant.' : /exam/i.test(l) ? 'Past exams by standard, new versions of each problem, a Complete / Fix / Retry tracker and timed mock exams.' : /book/i.test(l) ? 'A study page for every section of the textbook: key ideas, equations and common traps.' : 'Every note, lesson, worked example and reference page, cross-linked and searchable.' });
            });
            return out;
        },
        go: (id) => { if (id[0] === '@') { const b = $(id.slice(1)); if (b) b.click(); return; } window.switchMode(id); },
        watch: (cb) => { const o = window.switchMode; window.switchMode = function (m) { const r = o.apply(this, arguments); try { cb(m === 'cpr' ? 'practice' : m); } catch (e) { } return r; }; },
        header: () => document.querySelector('header.sticky-head') || $('app-head'),
        headerActions: () => {
            const h = document.querySelector('header.sticky-head') || $('app-head'); if (!h) return [];
            return [...h.querySelectorAll('button')].filter(b => !b.closest('nav') && b.id !== 'btn-download' && b.id !== 'cm-subj-btn' && b.id !== 'sp-subj-btn' && !b.classList.contains('av-chip') && !/download|CO\./i.test(b.getAttribute('onclick') || '') && !/study together|download/i.test(b.textContent)).map(b => { b.className = 'ly-btn sm'; return b; });
        },
        topics: () => { const st = S(), at = (st && st.attempts) || {}; return (A().topics() || []).map(t => ({ id: t.id, label: t.label, n: (at[t.id] || {}).n || 0, ok: (at[t.id] || {}).ok || 0 })); },
        due: () => { const st = S(), now = Date.now(); if (!st) return 0; return (A().cards() || []).filter(c => { const r = st.srs[c.id]; return r && r.due <= now; }).length; },
        reviewDue: () => H().reviewDue(),
        practice: (id) => { if (id) H().go('practice', id); else window.switchMode('practice'); },
        notes: (id) => H().go('curriculum', id),
        last: () => { const st = S(); if (!st || !st.lastTopic) return null; const id = st.lastTopic; return { title: 'Continue ' + H().topicLabel(id), detail: 'Practice where you left off', run: () => H().go('practice', id) }; },
        tests: () => (S() && S().tests) || [],
        addTest: (t) => { const st = S(); st.tests.push({ id: 't' + Date.now(), name: t.name, date: t.date, topics: t.topics && t.topics.length ? t.topics : A().topics().map(x => x.id), outcomes: t.outcomes || [] }); H().save(); },
        outcomes: () => { const o = G('PRAC_OUTCOMES'); return o ? o.map(x => ({ id: x.id, label: `${x.id} · ${x.short}${x.core ? ' (CORE)' : ''}`, title: x.title, topics: x.topics })) : []; },
        delTest: (id) => H().delTest(id),
        quiz: () => H().startQuiz ? H().startQuiz() : window.switchMode('quiz'),
        search: (q) => { H().palette(); setTimeout(() => { const i = $('hb-palin'); if (i) { i.value = q; i.dispatchEvent(new Event('input')); i.focus(); } }, 30); },
        oldSettings: () => { const h = G('Hub2'); if (h) h.settings(); },
        together: () => { const c = G('CO'); if (c) c.show(); },
        course,
        pickCourse: () => { const p = PK(); if (p) p.start(); },
        courses: () => {
            const cm = G('CM'), sp = SPK();
            if (cm) { const e = $('cm-start'); if (!e) return []; return [...e.querySelectorAll('.cm-card[onclick*="CM.pick"]')].map(c => { const id = (c.getAttribute('onclick').match(/'(\w+)'/) || [])[1]; return { id, name: (c.querySelector('h2') || c).textContent.trim(), ready: true, cur: id === cm.sub }; }).concat([...e.querySelectorAll('.cm-soon .cm-card h2, .cm-soon h2')].map(h => ({ id: '', name: h.textContent.trim(), ready: false }))); }
            if (sp && window.SP_CONF) return SP_CONF.subjects.map(c => ({ id: c.id, name: c.name, ready: !!c.ready, cur: c.id === sp.cur }));
            return [];
        },
        setCourse: (id) => { const cm = G('CM'), sp = SPK(); if (cm) cm.pick(id); else if (sp) sp.pick(id); },
        hasCourses: () => !!PK(),
        init: () => { const st = S(); if (st && !st.seenTour) { st.seenTour = true; H().save(); } const h = $('hb-help'); if (h) h.classList.add('hidden'); },
        startScreen: startEl,
        autoPick: () => {
            const e = startEl(); if (!e) return false;
            const cm = G('CM'), sp = SPK();
            if (cm && e.id === 'cm-start') { const b = e.querySelector('.cm-card[onclick*="CM.pick"] .cm-last'); const m = b && b.closest('.cm-card').getAttribute('onclick').match(/'(\w+)'/); if (m) { cm.pick(m[1]); return true; } return false; }
            if (sp && e.id === 'sp-start' && window.SP_CONF) { let last = null; try { last = localStorage.getItem('sp_last_' + SP_CONF.key); } catch (x) { } const ready = SP_CONF.subjects.filter(x => x.ready); const id = last && ready.some(x => x.id === last) ? last : ready.length === 1 ? ready[0].id : null; if (id) { sp.pick(id); return true; } }
            return false;
        },
        onRecord: (cb) => { const a = A(); const o = a.onRecord; a.onRecord = function () { if (o) o.apply(this, arguments); cb(); }; }
    };
    /* ---- Lyceum Home search: every chapter and Library page of this subject, and how to open one ---- */
    const T = () => window.LY_TXT;
    const curCourse = () => { const c = (window.LY_AD.courses() || []).find(x => x.cur); return c ? c.id : ''; };
    const wait = (ms) => new Promise(r => setTimeout(r, ms));
    async function toCourse(cid) { if (!cid || cid === curCourse()) return false; window.LY_AD.setCourse(cid); await wait(500); return true; }
    function index() {
        const t = T(), out = [], lib = G('LIB'), book = G('BOOK'), pids = new Set(((A() && A().topics()) || []).map(x => x.id)), course = course0();
        if (lib && lib.pages) {
            // Euler: the Library, every course at once
            const unitOf = {}; Object.values(lib.courses).forEach(c => (c.units || []).forEach(u => { unitOf[u.id] = u; (u.topics || []).forEach(id => { unitOf[id] = u; }); }));
            Object.values(lib.pages).forEach(p => {
                if (!/^(topic|unit|note|ref|hub|sym)$/.test(p.k) || !(p.h || p.name)) return;
                const c = lib.courses[p.c] || {}, u = unitOf[p.id];
                out.push({ i: p.id, t: t.title(p.name || p.t), c: c.title || '', cid: p.c, l: u && u.id !== p.id ? (lib.pages[u.id] || {}).name || '' : '', k: p.k === 'unit' ? 'Unit overview' : p.k === 'sym' ? 'Symbol' : p.k === 'ref' ? 'Reference' : 'Library page', o: 'lib', a: (p.al || []).join(' · '), h: t.heads(p.h), x: t.plain(p.h), pu: u ? u.n : null });
            });
            return out;
        }
        const tops = (book && book.T) || G('TOPICS') || G('STATICS_TOPICS') || [];
        tops.forEach(x => out.push({ i: x.id, t: t.title(x.title || x.short), c: course, cid: curCourse(), l: x.ch || '', k: 'Chapter', o: 'notes', a: [x.short, x.tag].filter(Boolean).join(' · '), h: t.heads(x.body || '').concat(x.boxA && x.boxA.t ? [x.boxA.t] : [], x.boxB && x.boxB.t ? [x.boxB.t] : []), x: t.plain([x.overview, x.boxA, x.boxB, x.formulas, x.example, x.pitfalls, x.deep, x.body]), p: pids.has(x.id) ? x.id : null }));
        if (book && book.ch) book.ch.forEach(ch => (ch.secs || []).forEach(s => out.push({ i: s.id, t: t.title(`${s.id} ${s.t}`), c: course, cid: curCourse(), l: `Book ch ${ch.n} · ${ch.t}`, k: 'Book section', o: 'book', a: '', h: [], x: t.plain([s.s, s.k, s.n, s.w]), p: pids.has(ch.go) ? ch.go : null })));
        return out;
    }
    const course0 = () => { try { return course(); } catch (e) { return ''; } };
    async function openHit(e, what) {
        const lib = G('LIB'), cm = G('CM');
        if (lib && cm) {
            if (e.cid && e.cid !== 'sy' && e.cid !== cm.sub) { cm.pick(e.cid); await wait(300); }
            if (what === 'practice') { const n = String(e.pu || ''), tp = ((A() && A().topics()) || []).find(x => n && String(x.id).split(' ').pop() === n); if (tp) H().go('practice', tp.id); else window.switchMode('practice'); return 'practice'; }
            cm.open(e.i); return 'lib';
        }
        await toCourse(e.cid);
        if (what === 'practice') { if (e.p) H().go('practice', e.p); else window.switchMode('practice'); return 'practice'; }
        if (e.o === 'book') { const bk = G('BK'); if (bk) { bk.open(e.i); return 'book'; } }
        H().go('curriculum', e.i); return 'notes';
    }
    Object.assign(window.LY_AD, { index, openHit, courseId: curCourse });
})();
