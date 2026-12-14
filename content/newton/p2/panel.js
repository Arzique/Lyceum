/* Newton · Physics 2 side panel: a constants table and a unit converter, in place of Physics 1's
   constant-acceleration solver, vector adder and torque helper (hidden in Physics 2 by CSS on html[data-course]). */
const NP2_PANEL = (() => {
    const $ = (id) => document.getElementById(id);
    const CONST = [
        ['k', 'Coulomb constant', '8.988*10^9', '8.988 × 10⁹ N·m²/C²'],
        ['ε₀', 'permittivity of free space', '8.854*10^(-12)', '8.854 × 10⁻¹² C²/(N·m²)'],
        ['μ₀', 'permeability of free space', '4π*10^(-7)', '4π × 10⁻⁷ T·m/A'],
        ['e', 'elementary charge', '1.602*10^(-19)', '1.602 × 10⁻¹⁹ C'],
        ['c', 'speed of light', '2.998*10^8', '2.998 × 10⁸ m/s'],
        ['h', 'Planck constant', '6.626*10^(-34)', '6.626 × 10⁻³⁴ J·s'],
        ['ħ', 'h/2π', '1.055*10^(-34)', '1.055 × 10⁻³⁴ J·s'],
        ['k_B', 'Boltzmann constant', '1.381*10^(-23)', '1.381 × 10⁻²³ J/K'],
        ['R', 'gas constant', '8.314', '8.314 J/(mol·K)'],
        ['N_A', 'Avogadro number', '6.022*10^23', '6.022 × 10²³ /mol'],
        ['σ', 'Stefan-Boltzmann constant', '5.670*10^(-8)', '5.670 × 10⁻⁸ W/(m²·K⁴)'],
        ['m_e', 'electron mass', '9.109*10^(-31)', '9.109 × 10⁻³¹ kg'],
        ['m_p', 'proton mass', '1.673*10^(-27)', '1.673 × 10⁻²⁷ kg'],
        ['u', 'atomic mass unit', '1.661*10^(-27)', '1.661 × 10⁻²⁷ kg = 931.5 MeV/c²'],
        ['hc', 'for photon energies', '1240', '1240 eV·nm']
    ];
    // each unit: [label, factor to the base unit] (temperature handled apart)
    const UNITS = {
        Energy: [['J', 1], ['eV', 1.602176634e-19], ['keV', 1.602176634e-16], ['MeV', 1.602176634e-13], ['cal', 4.186], ['kcal', 4186], ['kWh', 3.6e6]],
        Length: [['m', 1], ['cm', 1e-2], ['mm', 1e-3], ['μm', 1e-6], ['nm', 1e-9], ['Å', 1e-10], ['fm', 1e-15]],
        Pressure: [['Pa', 1], ['kPa', 1e3], ['atm', 101325], ['bar', 1e5], ['mm Hg', 133.322], ['psi', 6894.76]],
        Volume: [['m³', 1], ['L', 1e-3], ['cm³', 1e-6]],
        'Magnetic field': [['T', 1], ['mT', 1e-3], ['μT', 1e-6], ['G', 1e-4]],
        Charge: [['C', 1], ['mC', 1e-3], ['μC', 1e-6], ['nC', 1e-9], ['pC', 1e-12], ['e', 1.602176634e-19]],
        Capacitance: [['F', 1], ['mF', 1e-3], ['μF', 1e-6], ['nF', 1e-9], ['pF', 1e-12]],
        Mass: [['kg', 1], ['g', 1e-3], ['u', 1.66053907e-27], ['MeV/c²', 1.78266192e-30]],
        Time: [['s', 1], ['ms', 1e-3], ['μs', 1e-6], ['ns', 1e-9], ['min', 60], ['h', 3600], ['day', 86400], ['year', 3.156e7]],
        Temperature: [['K'], ['°C'], ['°F']]
    };
    const toK = (v, u) => u === 'K' ? v : u === '°C' ? v + 273.15 : (v - 32) * 5 / 9 + 273.15;
    const fromK = (k, u) => u === 'K' ? k : u === '°C' ? k - 273.15 : (k - 273.15) * 9 / 5 + 32;
    const fmt = (x) => { if (!Number.isFinite(x)) return '—'; const a = Math.abs(x); if (x !== 0 && (a >= 1e5 || a < 1e-3)) { const [m, e] = x.toExponential(4).split('e'); return `${parseFloat(m)} × 10<sup>${+e}</sup>`; } return String(+x.toPrecision(6)); };
    const sel = 'bg-slate-900 border border-slate-700 rounded px-1.5 py-1 text-white min-w-0';
    function html() {
        return `<details class="np2 bg-slate-950/95 border border-slate-800 rounded-xl p-3" open>
            <summary class="cursor-pointer text-[11px] font-mono font-bold text-amber-400 select-none">Constants (click one to put it in the calculator)</summary>
            <div class="mt-2 grid gap-1 text-[11px] font-mono" id="np2-consts">${CONST.map((c, i) => `<button type="button" class="np2-c" data-i="${i}" title="${c[1]}"><b>${c[0].replace(/_(\w+)/, '<sub>$1</sub>')}</b><span>${c[3]}</span></button>`).join('')}</div>
        </details>
        <details class="np2 bg-slate-950/95 border border-slate-800 rounded-xl p-3" open>
            <summary class="cursor-pointer text-[11px] font-mono font-bold text-amber-400 select-none">Unit converter</summary>
            <div class="mt-2 space-y-1.5 text-[11px] font-mono">
                <select id="np2-kind" class="${sel} w-full" aria-label="Quantity">${Object.keys(UNITS).map(k => `<option>${k}</option>`).join('')}</select>
                <div class="grid grid-cols-3 gap-1"><input id="np2-val" type="text" value="1" class="${sel} text-center" aria-label="Value"><select id="np2-from" class="${sel}" aria-label="From"></select><select id="np2-to" class="${sel}" aria-label="To"></select></div>
                <div id="np2-out" class="bg-slate-900 p-2 rounded border border-slate-800 text-slate-200 leading-relaxed num"></div>
            </div>
        </details>`;
    }
    function fill() {
        const k = $('np2-kind').value, u = UNITS[k];
        $('np2-from').innerHTML = u.map(x => `<option>${x[0]}</option>`).join('');
        $('np2-to').innerHTML = u.map(x => `<option>${x[0]}</option>`).join('');
        $('np2-to').selectedIndex = Math.min(1, u.length - 1);
        conv();
    }
    function num(s) { s = String(s).trim().replace(/×\s*10\^?/g, 'e').replace(/\*10\^\(?(-?\d+)\)?/g, 'e$1').replace(/−/g, '-'); return Number(s); }
    function conv() {
        const k = $('np2-kind').value, u = UNITS[k], v = num($('np2-val').value), a = $('np2-from').value, b = $('np2-to').value;
        let r;
        if (k === 'Temperature') r = fromK(toK(v, a), b);
        else { const fa = u.find(x => x[0] === a)[1], fb = u.find(x => x[0] === b)[1]; r = v * fa / fb; }
        $('np2-out').innerHTML = Number.isFinite(v) ? `${fmt(v)} ${a} = <b class="text-teal-300">${fmt(r)}</b> ${b}` : 'Type a number, for example 2.5 or 3e-9.';
    }
    function put(i) {
        const c = CONST[i], inp = $('sci-calc-input'); if (!inp) return;
        const s = inp.value, a = inp.selectionStart ?? s.length, b = inp.selectionEnd ?? s.length, ins = '(' + c[2] + ')';
        inp.value = s.slice(0, a) + ins + s.slice(b); inp.focus(); inp.setSelectionRange(a + ins.length, a + ins.length);
        inp.dispatchEvent(new Event('input', { bubbles: true }));
    }
    function mount() {
        if ($('np2-kind')) return;
        const calc = $('pcalc'); if (!calc) return;
        calc.insertAdjacentHTML('afterend', html());
        $('np2-consts').addEventListener('click', (e) => { const b = e.target.closest('.np2-c'); if (b) put(+b.dataset.i); });
        $('np2-kind').addEventListener('change', fill);
        ['np2-val', 'np2-from', 'np2-to'].forEach(id => $(id).addEventListener(id === 'np2-val' ? 'input' : 'change', conv));
        fill();
        const st = document.createElement('style');
        st.textContent = `html[data-course=p2] #reference-sidebar details:not(.np2){display:none}
html:not([data-course=p2]) #reference-sidebar .np2{display:none}
.np2-c{display:flex;justify-content:space-between;gap:8px;text-align:left;padding:4px 8px;border-radius:6px;background:rgb(15 23 42);border:1px solid rgb(30 41 59);color:#e2e8f0;cursor:pointer}
.np2-c:hover{border-color:#2dd4bf}.np2-c span{color:#94a3b8}`;
        document.head.appendChild(st);
    }
    const TXT = {
        p1: ['Solvers &amp; equation sheet', 'Scratchpad, constant-acceleration solver, vector tools', 'Filter equations: projectile, torque, energy…'],
        p2: ['Calculator, constants &amp; equations', 'Scratchpad, physical constants, unit converter', 'Filter equations: capacitor, lens, decay…']
    };
    function show(course) {
        mount();
        const t = TXT[course] || TXT.p1, side = $('reference-sidebar'); if (!side) return;
        const h = side.querySelector('h2'), p = h && h.nextElementSibling; if (h) h.innerHTML = t[0]; if (p) p.innerHTML = t[1];
        const rs = $('ref-search'); if (rs) rs.placeholder = t[2];
    }
    return { show, mount, CONST, UNITS };
})();
