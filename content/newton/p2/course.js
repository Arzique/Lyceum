/* Newton · Physics 1 / Physics 2 switch.
   Both courses share one app. Picking a course swaps the contents of TOPICS, GENS, FLASHCARDS_DATA and
   PRAC_OUTCOMES in place (every screen reads those arrays live), then re-renders the Learn page and hides
   the Physics 1-only panels (Shankar book companion, exam prep by standard, mechanics visualizer). */
const NEWTON_COURSE = (() => {
    const $ = (id) => document.getElementById(id);
    const esc = (s) => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
    const C = {
        p1: { topics: TOPICS.slice(), gens: GENS.slice(), fc: FLASHCARDS_DATA.slice(), outs: PRAC_OUTCOMES.slice(), first: 'oned', solver: typeof SOLVER_LIB !== 'undefined' ? SOLVER_LIB.slice() : [] },
        p2: { topics: P2_TOPICS, gens: P2_GENS, fc: P2_FC_RAW.map((c, i) => ({ id: 2001 + i, topic: c[0], q: c[1], a: c[2], f: c[3] })), outs: [], first: P2_TOPICS[0].id, solver: P2_SOLVER }
    };
    // Physics 1 tools and games that have no Physics 2 version (yet): hidden while Physics 2 is open
    const P1_ONLY_MODES = ['lab', 'labs', 'mech'];
    let cur = 'p1';
    const swap = (arr, src) => { arr.length = 0; arr.push(...src); };
    const isP2 = () => cur === 'p2';
    const TEXT = {
        p1: { map: 'Course map, in Shankar chapter order', sub: 'Each module: key ideas, governing equations, a compact reference-sheet example, and common mistakes.' },
        p2: { map: 'Course map, in University Physics chapter order', sub: 'Thermodynamics, electricity and magnetism, optics and modern physics. Each module: key ideas, equations, an example and common mistakes; full chapter notes below when ready.' }
    };
    function chrome() {
        const p2 = isP2();
        document.documentElement.dataset.course = cur;
        ['bk-navbtn', 'px-navbtn'].forEach(id => { const b = $(id); if (b) b.hidden = p2; });
        P1_ONLY_MODES.forEach(m => { const b = $('mode-btn-' + m); if (b) { b.hidden = p2; b.style.display = p2 ? 'none' : ''; } });
        try { NP2_PANEL.show(cur); } catch (e) { }
        try { if (window.LY && LY.panelRefresh) LY.panelRefresh(); } catch (e) { }
        try { NP2_ARCADE.set(cur); } catch (e) { }
        const h = [...document.querySelectorAll('#view-curriculum h2')].find(x => /^Course map/.test(x.textContent)); if (h) { h.textContent = TEXT[cur].map; const p = h.nextElementSibling; if (p) p.textContent = TEXT[cur].sub; }
        const viz = $('curriculum-viz-svg'); if (viz) { const card = viz.closest('.xl\\:col-span-5'); if (card) card.style.display = p2 ? 'none' : ''; }
        const os = $('prac-out-select'); if (os) { const lab = os.previousElementSibling; [os, lab && /outcome/i.test(lab.textContent) ? lab : null, os.closest('label')].forEach(e => { if (e) e.style.display = p2 ? 'none' : ''; }); }
        const sel = $('prac-topic-select'); if (sel) { const o = sel.querySelector('option[value="BOOK"]'); if (o) o.hidden = o.disabled = p2; const g = sel.querySelector('optgroup[label="By course outcome"]'); if (g) g.hidden = p2; }
    }
    // "Read in the book" for Physics 2 modules: the University Physics sections each module covers
    function readBox(id) {
        if (!isP2()) return; const t = TOPICS.find(x => x.id === id); const host = $('curr-overview'); if (!t || !host) return;
        let box = $('bk-currbox'); if (!box) { box = document.createElement('div'); box.id = 'bk-currbox'; box.className = 'bk-currbox'; host.parentNode.insertBefore(box, host.nextSibling); }
        box.style.display = t.secs && t.secs.length ? '' : 'none';
        box.innerHTML = t.secs ? `<b>Read in the book (University Physics)</b><div>${t.secs.map(s => `<span class="np2-sec">§${esc(s)}</span>`).join('')}</div>` : '';
    }
    function wrapSelect() {
        if (typeof selectCurriculumTopic !== 'function' || selectCurriculumTopic.__np2) return;
        const orig = selectCurriculumTopic;
        window.selectCurriculumTopic = function (id) {
            const r = orig.apply(this, arguments);
            if (isP2()) { const t = TOPICS.find(x => x.id === id); const b = $('curr-badge'); if (b && t) b.textContent = `University Physics ${t.ch}`; readBox(id); if (window.LY_SUBSUP) LY_SUBSUP($('view-curriculum')); }
            return r;
        };
        window.selectCurriculumTopic.__np2 = true;
    }
    function set(id) {
        if (!C[id]) id = 'p1';
        const changed = id !== cur; cur = id; const c = C[id];
        swap(TOPICS, c.topics); swap(GENS, c.gens); swap(FLASHCARDS_DATA, c.fc); swap(PRAC_OUTCOMES, c.outs);
        if (typeof SOLVER_LIB !== 'undefined' && c.solver.length) { swap(SOLVER_LIB, c.solver); const root = $('solver-root'); if (changed && root && root.childElementCount && typeof SolverUI !== 'undefined') { try { SolverUI.mount(root, SOLVER_LIB, { accent: '#2dd4bf', app: 'physics', deg: true }); } catch (e) { } } }
        try { if (typeof renderFormulaSheet === 'function') renderFormulaSheet(); } catch (e) { }
        // leaving a page that Physics 2 doesn't have
        try { if (id === 'p2' && typeof appState !== 'undefined' && P1_ONLY_MODES.includes(appState.mode)) switchMode('curriculum'); } catch (e) { }
        try { if (typeof filteredCards !== 'undefined') { filteredCards = [...FLASHCARDS_DATA]; fcIndex = 0; } } catch (e) { }
        wrapSelect();
        try { initCurriculum(); } catch (e) { console.warn('[newton course] initCurriculum', e); }
        try { selectCurriculumTopic(c.first); } catch (e) { }
        try { if (typeof renderFlashcard === 'function') renderFlashcard(); } catch (e) { }
        try { updateHeaderStats(); } catch (e) { }
        chrome();
        try { if (changed && typeof currentPracProblem !== 'undefined' && currentPracProblem) generatePracticeProblem(); } catch (e) { }
        try { if (changed && window.LY && LY.refresh) LY.refresh(); } catch (e) { }
    }
    // panels added later by other modules (Book, Exam prep) must be hidden too
    window.addEventListener('load', () => { [400, 1200, 3000].forEach(t => setTimeout(() => { wrapSelect(); chrome(); if (isP2()) readBox(appState.activeTopicId); }, t)); });
    const st = document.createElement('style');
    st.textContent = '.np2-sec{display:inline-block;margin:3px 6px 3px 0;padding:3px 8px;border:1px solid var(--ly-line,#1e293b);border-radius:7px;font-size:12px;color:var(--ly-ink,#cbd5e1)}';
    document.head.appendChild(st);
    return { set, get cur() { return cur; }, courses: C };
})();
(function () {
    const S = window.SP_CONF; if (!S) return;
    S.onPick = (id) => NEWTON_COURSE.set(id);
    S.lead = 'Which course are you studying?';
    S.foot = 'Physics 1 follows Shankar, Fundamentals of Physics I. Physics 2 follows University Physics (Young & Freedman), Ch 17 to 43. Switch any time from the header.';
    const p2 = S.subjects.find(s => s.id === 'p2');
    if (p2) Object.assign(p2, {
        ready: true, code: 'Thermodynamics, E&M, optics, modern · University Physics',
        blurb: 'Temperature and heat engines, electric potential and capacitance, magnetism and induction, DC and AC circuits, light and optics, interference and diffraction, relativity, quantum and nuclear physics: lessons, chapter notes, six-step practice and flashcards.',
        stats: () => { const c = NEWTON_COURSE.courses.p2; return [c.topics.length + ' modules', c.gens.length + ' practice types', c.fc.length + ' flashcards', c.topics.filter(t => t.body).length + ' full chapter notes']; }
    });
    const p1 = S.subjects.find(s => s.id === 'p1');
    if (p1) p1.stats = () => { const c = NEWTON_COURSE.courses.p1; return [c.topics.length + ' modules', c.gens.length + ' practice types', (typeof PX !== 'undefined' ? PX.STD.length + ' exam standards' : ''), 'Book companion'].filter(Boolean); };
})();
