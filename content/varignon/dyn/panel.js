/* Varignon · Dynamics side panel: n-t and r-θ kinematics calculators and a unit converter, in place of the
   Statics 3D vector helper (hidden in Dynamics by CSS on html[data-course]). */
const DYN_PANEL = (() => {
    const $ = (id) => document.getElementById(id);
    const UNITS = {
        Length: [['m', 1], ['mm', 1e-3], ['cm', 1e-2], ['km', 1e3], ['in', 0.0254], ['ft', 0.3048], ['mi', 1609.344]],
        Speed: [['m/s', 1], ['km/h', 1 / 3.6], ['ft/s', 0.3048], ['mi/h', 0.44704], ['knot', 0.514444]],
        Acceleration: [['m/s²', 1], ['ft/s²', 0.3048], ['g', 9.80665]],
        Force: [['N', 1], ['kN', 1e3], ['lb', 4.448222], ['kip', 4448.222]],
        Mass: [['kg', 1], ['g', 1e-3], ['slug', 14.5939], ['lbm', 0.45359237], ['t (metric)', 1000]],
        Energy: [['J', 1], ['kJ', 1e3], ['ft·lb', 1.355818], ['kWh', 3.6e6]],
        Power: [['W', 1], ['kW', 1e3], ['hp', 745.6999], ['ft·lb/s', 1.355818]],
        'Angular speed': [['rad/s', 1], ['rev/min', 2 * Math.PI / 60], ['rev/s', 2 * Math.PI], ['deg/s', Math.PI / 180]],
        'Moment / torque': [['N·m', 1], ['kN·m', 1e3], ['lb·ft', 1.355818], ['lb·in', 0.1129848]]
    };
    const fmt = (x) => { if (!Number.isFinite(x)) return '—'; const a = Math.abs(x); if (x !== 0 && (a >= 1e6 || a < 1e-3)) { const [m, e] = x.toExponential(4).split('e'); return `${parseFloat(m)} × 10<sup>${+e}</sup>`; } return String(+x.toPrecision(5)); };
    const cls = 'bg-slate-900 border border-slate-700 rounded px-1 py-1 text-white text-center min-w-0';
    const inp = (id, label, val) => `<label class="flex flex-col gap-0.5 text-slate-400 text-center"><span>${label}</span><input id="${id}" type="number" step="any" value="${val}" class="${cls}"></label>`;
    function html() {
        return `<details class="dyp bg-slate-950/95 border border-slate-800 rounded-xl p-3" open>
            <summary class="cursor-pointer text-[11px] font-mono font-bold text-amber-400 select-none">Path coordinates (n-t)</summary>
            <div class="mt-2 space-y-1.5 text-[11px] font-mono">
                <div class="grid grid-cols-3 gap-1">${inp('dyp-v', 'v (m/s)', 20)}${inp('dyp-at', 'a<sub>t</sub> = v̇', 3)}${inp('dyp-rho', 'ρ (m)', 50)}</div>
                <div id="dyp-nt" class="bg-slate-900 p-2 rounded border border-slate-800 text-slate-200 leading-relaxed num"></div>
            </div></details>
        <details class="dyp bg-slate-950/95 border border-slate-800 rounded-xl p-3">
            <summary class="cursor-pointer text-[11px] font-mono font-bold text-amber-400 select-none">Polar coordinates (r-θ)</summary>
            <div class="mt-2 space-y-1.5 text-[11px] font-mono">
                <div class="grid grid-cols-5 gap-1">${inp('dyp-r', 'r', 2)}${inp('dyp-rd', 'ṙ', 0.5)}${inp('dyp-rdd', 'r̈', 0)}${inp('dyp-td', 'θ̇', 3)}${inp('dyp-tdd', 'θ̈', 0)}</div>
                <div id="dyp-pol" class="bg-slate-900 p-2 rounded border border-slate-800 text-slate-200 leading-relaxed num"></div>
            </div></details>
        <details class="dyp bg-slate-950/95 border border-slate-800 rounded-xl p-3" open>
            <summary class="cursor-pointer text-[11px] font-mono font-bold text-amber-400 select-none">Unit converter</summary>
            <div class="mt-2 space-y-1.5 text-[11px] font-mono">
                <select id="dyp-kind" class="${cls} w-full text-left" aria-label="Quantity">${Object.keys(UNITS).map(k => `<option>${k}</option>`).join('')}</select>
                <div class="grid grid-cols-3 gap-1"><input id="dyp-val" type="text" value="1" class="${cls}" aria-label="Value"><select id="dyp-from" class="${cls}" aria-label="From"></select><select id="dyp-to" class="${cls}" aria-label="To"></select></div>
                <div id="dyp-out" class="bg-slate-900 p-2 rounded border border-slate-800 text-slate-200 leading-relaxed num"></div>
            </div></details>`;
    }
    const n = (id) => Number($(id).value);
    function nt() {
        const v = n('dyp-v'), at = n('dyp-at'), rho = n('dyp-rho'), an = v * v / rho, a = Math.hypot(at, an);
        $('dyp-nt').innerHTML = `a<sub>n</sub> = v²/ρ = <b class="text-sky-300">${fmt(an)}</b><br>a = √(a<sub>t</sub>² + a<sub>n</sub>²) = <b class="text-sky-300">${fmt(a)}</b><br>angle of a from t: ${fmt(Math.atan2(an, at) * 180 / Math.PI)}°`;
    }
    function pol() {
        const r = n('dyp-r'), rd = n('dyp-rd'), rdd = n('dyp-rdd'), td = n('dyp-td'), tdd = n('dyp-tdd');
        const vr = rd, vt = r * td, ar = rdd - r * td * td, at = r * tdd + 2 * rd * td;
        $('dyp-pol').innerHTML = `v<sub>r</sub> = ṙ = ${fmt(vr)}, v<sub>θ</sub> = rθ̇ = ${fmt(vt)}<br>v = <b class="text-sky-300">${fmt(Math.hypot(vr, vt))}</b><br>a<sub>r</sub> = r̈ − rθ̇² = ${fmt(ar)}<br>a<sub>θ</sub> = rθ̈ + 2ṙθ̇ = ${fmt(at)}<br>a = <b class="text-sky-300">${fmt(Math.hypot(ar, at))}</b>`;
    }
    function fill() {
        const u = UNITS[$('dyp-kind').value];
        $('dyp-from').innerHTML = $('dyp-to').innerHTML = u.map(x => `<option>${x[0]}</option>`).join('');
        $('dyp-to').selectedIndex = Math.min(1, u.length - 1); conv();
    }
    function conv() {
        const u = UNITS[$('dyp-kind').value], v = Number(String($('dyp-val').value).replace(/−/g, '-')), a = $('dyp-from').value, b = $('dyp-to').value;
        const r = v * u.find(x => x[0] === a)[1] / u.find(x => x[0] === b)[1];
        $('dyp-out').innerHTML = Number.isFinite(v) ? `${fmt(v)} ${a} = <b class="text-sky-300">${fmt(r)}</b> ${b}` : 'Type a number, for example 2.5 or 3e-3.';
    }
    function mount() {
        if ($('dyp-kind')) return;
        const calc = $('pcalc'); if (!calc) return;
        calc.insertAdjacentHTML('afterend', html());
        ['dyp-v', 'dyp-at', 'dyp-rho'].forEach(id => $(id).addEventListener('input', nt));
        ['dyp-r', 'dyp-rd', 'dyp-rdd', 'dyp-td', 'dyp-tdd'].forEach(id => $(id).addEventListener('input', pol));
        $('dyp-kind').addEventListener('change', fill); $('dyp-val').addEventListener('input', conv); $('dyp-from').addEventListener('change', conv); $('dyp-to').addEventListener('change', conv);
        nt(); pol(); fill();
        const st = document.createElement('style');
        st.textContent = 'html[data-course=dy] #reference-sidebar details:not(.dyp){display:none}html:not([data-course=dy]) #reference-sidebar .dyp{display:none}';
        document.head.appendChild(st);
    }
    const TXT = {
        st: ['Calculator &amp; equation sheet', 'Degree-mode scratchpad, 3D vector helper, filterable formulas', 'Filter formulas: 3D, truss, belt, project…'],
        dy: ['Calculator, kinematics &amp; units', 'Scratchpad, n-t and r-θ kinematics, unit converter, filterable formulas', 'Filter formulas: polar, impulse, work…']
    };
    function show(course) {
        mount();
        const t = TXT[course] || TXT.st, side = $('reference-sidebar'); if (!side) return;
        const h = side.querySelector('h2'), p = h && h.nextElementSibling; if (h) h.innerHTML = t[0]; if (p) p.innerHTML = t[1];
        const rs = $('ref-search'); if (rs) rs.placeholder = t[2];
    }
    return { show, mount, UNITS };
})();
