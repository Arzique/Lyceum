/* Which labs go with which lesson. The chips sit under the lesson's title in Learn and open the lab.
   Keys are lesson ids (Euler: the page id after the course, in any course unless written course:page). */
(() => {
    const ALL = {
        physicsmaster: {
            oned: 'chase', twod: 'river monkey', proj: 'monkey river', circ: 'conical', newton: 'conical', friction: 'diagram', work: 'coaster', energy: 'coaster', collide: 'collide ballistic', com: 'rigid', angular: 'rigid kepler', torque: 'rigid', inertia: 'rigid', grav: 'kepler', shm: 'chaos', fluid: 'pipe tunnel', heat: 'molecules engine',
            temp: 'molecules', gas: 'molecules', law1: 'engine', law2: 'engine', epot: 'fieldlines conductors', cap: 'capacitor', bfield: 'helix massspec cyclotron', induct: 'induction fallmag', current: 'circuits', dc: 'circuits', rlc: 'springrlc circuits', ac: 'phasors', motor: 'motor', geo: 'bench', interf: 'slits films measure', diffr: 'slits measure', light: 'bench', photon: 'photo', matwave: 'hydrogen packet', qm: 'wells packet', atom: 'hydrogen stern', nuc: 'decay alpha'
        },
        staticsmaster: {
            force2d: 'diagram', fbd: 'fbd diagram', eq2d: 'fbd', friction: 'fbd', trusses: 'trussguide bridge', joints: 'trussguide bridge', sections: 'trussguide bridge', beams: 'beamlab', internal: 'beamlab', areaI: 'mohr',
            dyrect: 'ramp', dyxy: 'cannon curve guided', dynt: 'curve coaster', dypolar: 'curve', dyspace: 'curve', dynsl: 'guided ramp', dycurv: 'coaster', dywork: 'guided ramp', dype: 'coaster ramp', dyimpact: 'oblique guided', dyimp: 'oblique', dyrot: 'fourbar', dyabs: 'slider cam', dyrelv: 'fourbar slider', dyic: 'fourbar skid', dyrela: 'slider fourbar', dyrotax: 'fourbar', dyrb: 'wheelie', dyfix: 'rigid', dygpm: 'guided skid incylinder', dyrbw: 'incylinder', dyrbi: 'rigid skid', dyvib: 'shake chaos'
        },
        chemmaster: {
            'gc:ch5': 'particles manometer', 'gc:ch6': 'calorimeter', 'gc:ch7': 'orbitals', 'gc:ch8': 'sketch', 'gc:ch9': 'sketch mo', 'gc:ch10': 'cells vapor', 'gc:ch11': 'beer vapor', 'gc:ch12': 'kinetics', 'gc:ch13': 'equilibrium', 'gc:ch14': 'titration', 'gc:ch15': 'titration', 'gc:ch17': 'electro',
            'o1:ch1': 'sketch', 'o1:ch2': 'drawit sketch', 'o1:ch3': 'isomers sketch', 'o1:ch9': 'spectra splitting', 'o2:ch0': 'drawit', 'o2:ch7': 'drawit',
            'ic:ch0': 'orbitals', 'ic:ch1': 'sketch', 'ic:ch2': 'mo', 'ic:ch3': 'cells', 'ic:ch6': 'symmetry', 'ic:ch7': 'ligand', 'ic:ch8': 'ligand', 'ic:ch10': 'splitting spectra'
        },
        calcmaster: {
            'graphing-sine-and-cosine': 'graph', 'amplitude-period-and-midline': 'graph', 'phase-shift-and-vertical-shift': 'graph', 'the-twelve-basic-functions': 'graph', 'graphs-of-higher-degree-polynomials': 'graph', 'rational-functions-and-their-equations': 'graph', 'parametric-relations-and-inverses': 'graph',
            'the-derivative-as-a-function': 'sketch', 'curve-sketching': 'sketch', 'concavity-and-the-second-derivative-test': 'sketch', 'monotonicity-and-the-first-derivative-test': 'sketch', 'graphing-with-calculus-and-technology': 'graph sketch', 'the-product-rule': 'prodrect', 'the-chain-rule': 'gears', 'area-and-riemann-sums': 'riemann', 'the-definite-integral': 'riemann', 'area-between-curves': 'graph', 'volumes-by-slicing-and-disks': 'solids', 'volumes-by-cylindrical-shells': 'solids', 'c1:differential-equations-and-initial-value-problems': 'slopes',
            'volumes-of-revolution-by-disks-and-washers': 'solids', 'volumes-of-revolution-by-shells': 'solids', 'choosing-between-washers-and-shells': 'solids', 'the-trapezoidal-rule': 'riemann', 'simpsons-rule': 'riemann', 'infinite-series-and-partial-sums': 'series', 'geometric-series': 'series', 'alternating-series-and-the-alternating-series-test': 'series', 'p-series': 'series', 'sequences-and-their-limits': 'series', 'taylor-polynomials-and-the-remainder-estimate': 'taylor', 'taylor-and-maclaurin-series': 'taylor', 'power-series-and-radius-of-convergence': 'taylor series', 'direction-fields-and-eulers-method': 'slopes', 'parametric-equations-and-plane-curves': 'graph', 'polar-coordinates-and-polar-graphs': 'graph',
            'directional-derivatives-and-the-gradient': 'surface', 'partial-derivatives': 'surface', 'tangent-planes-and-linear-approximation': 'surface', 'level-curves-and-graphs-of-two-variable-functions': 'surface', 'local-extrema-and-the-second-derivative-test': 'surface', 'double-integrals-and-riemann-sums': 'double', 'iterated-integrals-and-fubinis-theorem': 'double', 'double-integrals-over-general-regions': 'double', 'line-integrals-of-scalar-functions': 'line', 'line-integrals-of-vector-fields-and-work': 'line', 'greens-theorem': 'line', 'quadric-surfaces': 'quadrics', 'cylinders-and-traces': 'quadrics', 'three-dimensional-coordinates-and-octants': 'quadrics', 'parametric-surfaces-and-surface-area': 'param', 'vector-fields-and-gradient-fields': 'line surface',
            'slope-fields-and-existence-and-uniqueness': 'slopes', 'eulers-method-and-numerical-error': 'slopes', 'autonomous-equations-and-phase-lines': 'phaseline', 'phase-portraits-of-linear-systems': 'phase', 'critical-points-and-linearization': 'phase', 'stability-of-critical-points': 'phase', 'nonlinear-models': 'phase', 'limit-cycles-and-chaos': 'phase', 'the-eigenvalue-method': 'phase', 'mechanical-vibrations': 'poles', 'forced-oscillations-and-resonance': 'poles', 'the-laplace-transform': 'poles', convolution: 'convolve', 'dirac-delta-and-impulse-response': 'convolve poles',
            'graphs-of-functions': 'graph', transformations: 'graph', 'quadratic-functions': 'graph', 'graphs-of-polynomials': 'graph', 'graphs-of-rational-functions': 'graph', 'exponential-functions': 'graph', 'logarithmic-functions': 'graph',
            'areas-under-the-normal-curve': 'distributions', 'density-curves-and-the-normal-model': 'distributions', 'the-binomial-distribution': 'distributions', 'geometric-and-poisson-distributions': 'distributions', 'the-sample-mean-and-the-central-limit-theorem': 'sampling', 'the-sample-proportion': 'sampling', 'confidence-intervals-for-a-proportion': 'sampling', 'confidence-intervals-for-a-mean': 'sampling', 'scatterplots-and-correlation': 'regression', 'the-least-squares-line': 'regression', 'residuals-and-cautions': 'regression', 'inference-for-a-regression-slope': 'regression', 'probability-rules': 'venn', 'test-for-a-mean': 'distributions', 'chi-square-tests': 'distributions',
            'set-operations-and-venn-diagrams': 'venn', 'counting-with-sets': 'venn', 'statements-and-truth-tables': 'truth', 'conditional-statements': 'truth', 'valid-arguments': 'truth', 'place-value-and-other-bases': 'bases', 'arithmetic-in-other-bases': 'bases'
        }
    };
    let MAP = {}; // this subject's part, once the page knows its name
    const $ = id => document.getElementById(id), vis = e => e && e.offsetParent !== null;
    /* the lesson on the screen: [course, lesson id, the element the chips go after] */
    function lesson() {
        const id = (window.LY_CFG || {}).id, c = (window.LY_AD && LY_AD.courseId && LY_AD.courseId()) || '';
        try {
            if (id === 'calcmaster') { const t = document.querySelector('#cm-main h1.cm-t'); if (!vis(t) || !CM.page) return null; const i = CM.page.indexOf(':'); return [CM.page.slice(0, i), CM.page.slice(i + 1), t.nextElementSibling && t.nextElementSibling.classList.contains('cm-meta') ? t.nextElementSibling : t]; }
            if (id === 'chemmaster') { const t = document.querySelector('#v-learn .lesson h2'); return vis(t) ? [c, 'ch' + store.get('lesson', 1), t] : null; }
            const t = $('curr-title'); return vis(t) ? [c, appState.activeTopicId, t.parentElement.parentElement] : null;
        } catch (e) { return null; }
    }
    const labsFor = (c, l) => String(MAP[c + ':' + l] || MAP[l] || '').split(' ').filter(Boolean).map(i => LABS.list().find(d => d.id === i)).filter(Boolean);
    function place() {
        const L = lesson(); if (!L) return; const key = L[0] + ':' + L[1], old = L[2].nextElementSibling; if (old && old.classList.contains('ly-labrow')) { if (old.dataset.k === key) return; old.remove(); }
        const list = labsFor(L[0], L[1]), row = document.createElement('div'); row.className = 'ly-labrow'; row.dataset.k = key; row.hidden = !list.length;
        row.innerHTML = list.map(d => `<button class="ly-lablink" data-lab="${d.id}" title="${LABS.u.esc(d.desc)}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 3h6M10 3v6.500L4.800 18.500A1.700 1.700 0 0 0 6.300 21h11.400a1.700 1.700 0 0 0 1.500-2.500L14 9.500V3M7.500 15h9"/></svg>${d.id === 'diagram' ? 'Draw it' : LABS.u.esc(d.title)}</button>`).join('');
        row.onclick = e => { const b = e.target.closest('[data-lab]'); if (b) LY.lab(b.dataset.lab); }; L[2].after(row);
    }
    let t = 0; const start = () => { new MutationObserver(() => { if (!t) t = setTimeout(() => { t = 0; place(); }, 60); }).observe($('ly-content') || document.body, { childList: true, subtree: true, attributes: true, attributeFilter: ['class'] }); place(); };
    const wait = () => { MAP = LABS.links.MAP = ALL[(window.LY_CFG || {}).id] || {}; document.documentElement.classList.contains('ly-ready') ? start() : setTimeout(wait, 300); };
    LABS.links = { MAP, labsFor, lesson }; setTimeout(wait, 0);
})();
