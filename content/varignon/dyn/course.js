/* Varignon · Statics / Dynamics switch.
   Both courses share one app. Picking a course swaps the contents of STATICS_TOPICS, GENS, FLASHCARDS_DATA,
   PRAC_OUTCOMES, BK_CH and the Library's book, glossary, tables and procedures in place (every screen reads
   those arrays live), rebuilds the Library, re-renders the Learn page and hides the Statics-only parts
   (book companion, exam prep, beam diagrams, Arcade, FBD Lab, Truss Lab, Solver, concept visualizer). */
const VAR_COURSE = (() => {
    const $ = (id) => document.getElementById(id);
    const esc = (s) => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
    const swap = (arr, src) => { arr.length = 0; arr.push(...src); };
    const snap = () => ({ topics: STATICS_TOPICS.slice(), gens: GENS.slice(), fc: FLASHCARDS_DATA.slice(), outs: PRAC_OUTCOMES.slice(), ch: BK_CH.slice(), mb: MBOOK.ch.slice(), gl: SLIB_GLOSS.slice(), ref: SLIB_REF.slice(), proc: SLIB_PROC.slice(), first: 'intro' });
    const DY = { topics: DYN_TOPICS, gens: DYN_GENS, fc: DYN_FC_RAW.map((c, i) => ({ id: 5001 + i, topic: c[0], q: c[1], a: c[2], f: c[3] })), outs: [], ch: DYN_CH, mb: DYN_MB, gl: DYN_GLOSS, ref: DYN_REF, proc: DYN_PROC, first: DYN_TOPICS[0].id };
    const C = { st: null, dy: DY };
    let cur = 'st';
    const isDy = () => cur === 'dy';
    const HIDE_BTN = ['mb-navbtn', 'px-navbtn', 'vm-navbtn'];
    const HIDE_MODE = ['dragdrop', 'truss', 'solver'];
    const TEXT = {
        st: { map: 'Course map, in Meriam chapter order', sub: 'Pick a module for its key ideas, governing equations, a worked example and the exam pitfalls.' },
        dy: { map: 'Course map, in Meriam Dynamics chapter order', sub: 'Particles first (kinematics, F = ma, work-energy, impulse-momentum), then rigid bodies. Each module: key ideas, equations, an example and common mistakes; full chapter notes below when ready.' }
    };
    function chrome() {
        const dy = isDy();
        document.documentElement.dataset.course = cur;
        HIDE_BTN.forEach(id => { const b = $(id); if (b) { b.hidden = dy; b.style.display = dy ? 'none' : ''; } });
        HIDE_MODE.forEach(m => { const b = $('mode-btn-' + m); if (b) { b.hidden = dy; b.style.display = dy ? 'none' : ''; } });
        try { DYN_PANEL.show(cur); } catch (e) { }
        try { if (window.LY && LY.panelRefresh) LY.panelRefresh(); } catch (e) { }
        try { DYN_ARCADE.set(cur); } catch (e) { }
        if (dy && typeof appState !== 'undefined' && HIDE_MODE.includes(appState.mode)) { try { switchMode('curriculum'); } catch (e) { } }
        const h = [...document.querySelectorAll('#view-curriculum h2')].find(x => /^Course map/.test(x.textContent)); if (h) { h.textContent = TEXT[cur].map; const p = h.nextElementSibling; if (p) p.textContent = TEXT[cur].sub; }
        const viz = $('curriculum-viz-svg'); if (viz) { const card = viz.closest('[class*="col-span-5"]'); if (card) card.style.display = dy ? 'none' : ''; }
        const os = $('prac-out-select'); if (os) { const lab = os.previousElementSibling; [os, lab && /outcome/i.test(lab.textContent) ? lab : null].forEach(e => { if (e) e.style.display = dy ? 'none' : ''; }); }
        const sel = $('prac-topic-select');
        if (sel && dy) { const o = sel.querySelector('option[value="TEST"]'); if (o) o.remove(); const g = sel.querySelector('optgroup[label="By course outcome"]'); if (g) g.remove(); }
        const hc = $('sl-homecard'); if (hc && typeof SLIB !== 'undefined') { const n = SLIB.pages().length, d = hc.querySelector('.hb-h2'); if (d) d.textContent = `Library · ${n} pages`; }
    }
    // "Read in the book" for Dynamics modules: the Meriam articles each module covers
    function readBox(id) {
        const host = $('curr-overview'); if (!host) return;
        let box = $('dy-currbox');
        if (!isDy()) { if (box) box.style.display = 'none'; return; }
        const t = STATICS_TOPICS.find(x => x.id === id); if (!t) return;
        if (!box) { box = document.createElement('div'); box.id = 'dy-currbox'; box.className = 'dy-currbox'; host.parentNode.insertBefore(box, host.nextSibling); }
        box.style.display = t.secs && t.secs.length ? '' : 'none';
        box.innerHTML = t.secs ? `<b>Read in the book (Meriam &amp; Kraige, Dynamics)</b><div>${t.secs.map(s => `<span class="dy-sec">Art. ${esc(s)}</span>`).join('')}</div>` : '';
    }
    function wrapSelect() {
        if (typeof selectCurriculumTopic !== 'function' || selectCurriculumTopic.__dy) return;
        const orig = selectCurriculumTopic;
        window.selectCurriculumTopic = function (id) {
            const r = orig.apply(this, arguments);
            try { readBox(id); } catch (e) { }
            return r;
        };
        window.selectCurriculumTopic.__dy = true;
    }
    function set(id) {
        if (!C.st) C.st = snap();
        if (!C[id]) id = 'st';
        const changed = id !== cur; cur = id; const c = C[id];
        window.VAR_DY = id === 'dy';
        swap(STATICS_TOPICS, c.topics); swap(GENS, c.gens); swap(FLASHCARDS_DATA, c.fc); swap(PRAC_OUTCOMES, c.outs);
        swap(BK_CH, c.ch); swap(MBOOK.ch, c.mb); swap(SLIB_GLOSS, c.gl); swap(SLIB_REF, c.ref); swap(SLIB_PROC, c.proc);
        try { if (typeof SLIB !== 'undefined' && SLIB.reset) SLIB.reset(); } catch (e) { console.warn('[varignon course] library', e); }
        try { filteredCards = [...FLASHCARDS_DATA]; fcIndex = 0; fcFlipped = false; } catch (e) { }
        wrapSelect();
        try { initCurriculum(); } catch (e) { console.warn('[varignon course] initCurriculum', e); }
        chrome();
        try { selectCurriculumTopic(c.first); } catch (e) { console.warn('[varignon course] select', e); }
        try { if (typeof renderFlashcard === 'function') renderFlashcard(); } catch (e) { }
        try { updateHeaderStats(); } catch (e) { }
        try { if (changed && typeof currentPracProblem !== 'undefined' && currentPracProblem) generatePracticeProblem(); } catch (e) { }
        try { if (changed && window.LY && LY.refresh) LY.refresh(); } catch (e) { }
    }
    // panels added later by other modules (Book companion, Exam prep, Beam diagrams) must be hidden too
    window.addEventListener('load', () => { [500, 1300, 3000].forEach(t => setTimeout(() => { wrapSelect(); if (C.st) chrome(); if (isDy() && typeof appState !== 'undefined') readBox(appState.activeTopicId); }, t)); });
    const st = document.createElement('style');
    st.textContent = '.dy-currbox{margin-top:10px;padding:10px 12px;border:1px solid var(--ly-line,#1e293b);border-radius:10px;font-size:12px;color:var(--ly-mut,#94a3b8)}.dy-currbox b{display:block;margin-bottom:6px;color:var(--ly-ink,#e2e8f0)}' +
        '.dy-sec{display:inline-block;margin:3px 6px 3px 0;padding:3px 8px;border:1px solid var(--ly-line,#1e293b);border-radius:7px;font-size:12px;color:var(--ly-ink,#cbd5e1)}' +
        'html[data-course="dy"] #bk-deep>.bk-row:first-child{display:none}' +
        'html[data-course="dy"] .blueprint-grid>.absolute.top-2.left-2{display:none}' +
        'html[data-course="dy"] #view-curriculum [class*="xl:col-span-7"]{grid-column:1/-1}';
    document.head.appendChild(st);
    return { set, get cur() { return cur; }, courses: C };
})();
(function () {
    const S = window.SP_CONF; if (!S) return;
    S.onPick = (id) => VAR_COURSE.set(id);
    S.lead = 'Engineering Mechanics. Which course are you studying?';
    S.foot = 'Statics follows Meriam & Kraige, Engineering Mechanics: Statics. Dynamics follows Meriam & Kraige, Engineering Mechanics: Dynamics, Chapters 1 to 6 and 8. Switch any time from the header.';
    const dy = S.subjects.find(s => s.id === 'dy');
    if (dy) Object.assign(dy, {
        ready: true, code: 'Meriam & Kraige, Engineering Mechanics: Dynamics',
        blurb: 'Kinematics of particles (rectilinear, x-y, n-t, polar, relative and constrained motion), F = ma, work and energy, impulse and momentum, impact, systems of particles, rigid-body kinematics and kinetics, and vibration: lessons, a library, chapter notes, practice with diagrams and flashcards.',
        stats: () => { const c = VAR_COURSE.courses.dy; return [c.topics.length + ' modules', c.gens.length + ' practice types', c.fc.length + ' flashcards', c.topics.filter(t => t.body).length + ' full chapter notes']; }
    });
    const st = S.subjects.find(s => s.id === 'st');
    if (st && st.stats) { const orig = st.stats; st.stats = () => { const c = VAR_COURSE.courses.st; if (!c || VAR_COURSE.cur === 'st') return orig(); return [c.topics.length + ' modules', c.gens.length + ' practice types', 'Library', 'Exam prep by standard', 'Book companion', c.fc.length + ' flashcards']; }; }
})();
