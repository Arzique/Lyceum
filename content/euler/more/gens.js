/* ======================= COLLEGE ALGEBRA, STATISTICS, FUNDAMENTALS ======================= */
/* probability curves, shared with the Statistics labs */
const STATS = (() => {
    const lg = (x) => { const c = [76.18009172947146, -86.50532032941677, 24.01409824083091, -1.231739572450155, .1208650973866179e-2, -.5395239384953e-5]; let y = x, t = x + 5.5; t -= (x + .5) * Math.log(t); let s = 1.000000000190015; for (const k of c) s += k / ++y; return -t + Math.log(2.5066282746310005 * s / x); };
    const bcf = (a, b, x) => { let c = 1, d = 1 - (a + b) * x / (a + 1); d = 1 / (Math.abs(d) < 1e-30 ? 1e-30 : d); let h = d; for (let m = 1; m < 300; m++) { const m2 = 2 * m; let aa = m * (b - m) * x / ((a - 1 + m2) * (a + m2)); d = 1 / (1 + aa * d || 1e-30); c = 1 + aa / c || 1e-30; h *= d * c; aa = -(a + m) * (a + b + m) * x / ((a + m2) * (a + 1 + m2)); d = 1 / (1 + aa * d || 1e-30); c = 1 + aa / c || 1e-30; const e = d * c; h *= e; if (Math.abs(e - 1) < 1e-12) break; } return h; };
    const ibeta = (a, b, x) => { if (x <= 0) return 0; if (x >= 1) return 1; const bt = Math.exp(lg(a + b) - lg(a) - lg(b) + a * Math.log(x) + b * Math.log(1 - x)); return x < (a + 1) / (a + b + 2) ? bt * bcf(a, b, x) / a : 1 - bt * bcf(b, a, 1 - x) / b; };
    const igam = (a, x) => { if (x <= 0) return 0; if (x < a + 1) { let s = 1 / a, t = s, n = a; for (let i = 0; i < 1000; i++) { t *= x / ++n; s += t; if (t < s * 1e-14) break; } return s * Math.exp(-x + a * Math.log(x) - lg(a)); } let b = x + 1 - a, c = 1e300, d = 1 / b, h = d; for (let i = 1; i < 1000; i++) { const an = -i * (i - a); b += 2; d = 1 / (an * d + b || 1e-300); c = b + an / c || 1e-300; const e = d * c; h *= e; if (Math.abs(e - 1) < 1e-14) break; } return 1 - Math.exp(-x + a * Math.log(x) - lg(a)) * h; };
    const ncdf = (z) => z < 0 ? .5 * (1 - igam(.5, z * z / 2)) : .5 * (1 + igam(.5, z * z / 2));
    const tcdf = (t, v) => { const p = .5 * ibeta(v / 2, .5, v / (v + t * t)); return t > 0 ? 1 - p : p; };
    const ccdf = (x, k) => igam(k / 2, x / 2), fcdf = (f, a, b) => f <= 0 ? 0 : ibeta(a / 2, b / 2, a * f / (a * f + b));
    const inv = (F, p, lo, hi) => { for (let i = 0; i < 200; i++) { const m = (lo + hi) / 2; if (F(m) < p) lo = m; else hi = m; } return (lo + hi) / 2; };
    const choose = (n, k) => { if (k < 0 || k > n) return 0; let r = 1; for (let i = 1; i <= k; i++) r = r * (n - k + i) / i; return Math.round(r) < 1e15 ? Math.round(r) : r; };
    const binom = (k, n, p) => k < 0 || k > n ? 0 : p <= 0 ? +(k === 0) : p >= 1 ? +(k === n) : Math.exp(lg(n + 1) - lg(k + 1) - lg(n - k + 1) + k * Math.log(p) + (n - k) * Math.log(1 - p));
    const pois = (k, l) => k < 0 ? 0 : Math.exp(-l + k * Math.log(l) - lg(k + 1));
    const sum = (f, a, b) => { let s = 0; for (let k = a; k <= b; k++) s += f(k); return s; };
    return { lg, ncdf, tcdf, ccdf, fcdf, ninv: (p) => inv(ncdf, p, -10, 10), tinv: (p, v) => inv(t => tcdf(t, v), p, -700, 700), cinv: (p, k) => inv(x => ccdf(x, k), p, 0, 2000), finv: (p, a, b) => inv(x => fcdf(x, a, b), p, 0, 5000), choose, binom, binomc: (k, n, p) => sum(i => binom(i, n, p), 0, k), pois, poisc: (k, l) => sum(i => pois(i, l), 0, k) };
})();
window.STATS = STATS;
const xQ = (c) => (u, k, t, m) => Q(c, u, c + k, t, m), CA = xQ('ca'), IS = xQ('is'), FM = xQ('fm');
const igcd = (a, b) => b ? igcd(b, a % b) : Math.abs(a), ilcm = (a, b) => a / igcd(a, b) * b;
const mean1 = (d) => d.reduce((a, b) => a + b, 0) / d.length, sd1 = (d) => { const m = mean1(d); return Math.sqrt(d.reduce((a, b) => a + (b - m) ** 2, 0) / (d.length - 1)); };
const med1 = (d) => { d = [...d].sort((a, b) => a - b); const n = d.length; return n % 2 ? d[(n - 1) / 2] : (d[n / 2 - 1] + d[n / 2]) / 2; };
const quart1 = (d) => { d = [...d].sort((a, b) => a - b); const n = d.length; return [med1(d.slice(0, Math.floor(n / 2))), med1(d), med1(d.slice(Math.ceil(n / 2)))]; };
const r4 = (v, n = 4) => String(Number(v.toFixed(n))), money = (v) => '§D' + v.toFixed(2).replace(/\B(?=(\d{3})+(?!\d))/g, ','), commas = (v) => String(Math.round(v)).replace(/\B(?=(\d{3})+(?!\d))/g, ',');
const shuf1 = (a) => { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = ri(0, i); [a[i], a[j]] = [a[j], a[i]]; } return a; };
/* a choice built from the right answer and some wrong ones */
const mcOf = (id, label, right, wrong) => { const o = shuf1([right, ...new Set(wrong.filter(w => w !== right))]); return choice(id, label, o, o.indexOf(right)); };
const dollars = 'Round to the nearest cent.', p4 = 'Give at least three decimals.';
const cents = (id, l, v) => num(id, l, v, { tol: .02 }), prob = (id, l, v) => num(id, l, v, { tol: Math.max(.0012, Math.abs(v) * .01) });
const pairSet = (a, b, l = 'x') => [num('a', `${l} (one value)`, a, { grp: l, gtype: 'set' }), num('b', `${l} (other value)`, b, { grp: l, gtype: 'set' })];

/* ---- College Algebra 1: review ---- */
CA(1, 'Expo', 'Simplify powers', () => {
    const a = ri(2, 5), p = ri(2, 5), q = ri(1, 4), n = ri(2, 3), m = ri(1, 6), x = p * n - m, y = q * n;
    return one(R`Simplify $\dfrac{(${a}x^{${p}}y^{${q}})^{${n}}}{x^{${m}}}$. Give the coefficient and the two exponents.`, [num('c', 'coefficient', a ** n), num('x', 'power of x', x), num('y', 'power of y', y)],
        ['The power outside applies to every factor inside, the number too.', 'Dividing powers of the same base subtracts the exponents.'], [R`$${a}^{${n}}x^{${p * n}}y^{${y}} / x^{${m}}$`, R`$x^{${p * n} - ${m}} = x^{${x}}$`], R`$${a ** n}x^{${x}}y^{${y}}$`);
});
CA(1, 'FracExp', 'Fractional and negative exponents', () => {
    const [b, n] = pickRand([[2, 3], [3, 3], [2, 4], [3, 2], [4, 2], [5, 2], [2, 5], [5, 3], [3, 4]]), m = pickRand([1, 2, 3, 4, 5].filter(v => igcd(v, n) === 1 && b ** v < 300)), s = pickRand([1, -1]), B = b ** n, v = b ** m;
    return one(R`Evaluate $${B}^{${s < 0 ? '-' : ''}${m}/${n}}$.`, [num('v', 'value', s > 0 ? v : 1 / v, { tol: 1e-4 })], ['The bottom of the exponent is the root, the top is the power.', 'A minus sign means one over.'],
        [R`The root of order ${n} of $${B}$ is $${b}$.`, R`$${b}^{${m}} = ${v}$`, ...(s < 0 ? [R`Minus sign: $\frac{1}{${v}}$`] : [])], s > 0 ? `$${v}$` : R`$\frac{1}{${v}}$`, { v: s > 0 ? String(v) : `1/${v}` });
});
CA(1, 'Radical', 'Simplify a square root', () => {
    const a = ri(2, 9), b = pickRand([2, 3, 5, 6, 7, 10]), c = pickRand([2, 3, 4, 5, 6].filter(v => v !== a)), e = pickRand([1, -1]);
    return one(R`Write $\sqrt{${a * a * b}} ${e > 0 ? '+' : '-'} ${c}\sqrt{${b}}$ as one number times $\sqrt{${b}}$. What is the number?`, [num('k', 'number', a + e * c)], ['Pull the largest perfect square out of the first root.'], [R`$\sqrt{${a * a * b}} = \sqrt{${a * a}}\sqrt{${b}} = ${a}\sqrt{${b}}$`, R`$${a} ${e > 0 ? '+' : '-'} ${c} = ${a + e * c}$`], R`$${a + e * c}\sqrt{${b}}$`);
});
CA(1, 'Factor', 'Factor a trinomial', () => {
    let p = riNZ(-9, 9), q = riNZ(-9, 9), a = pickRand([1, 1, 1, 2, 3, 5]); if (a > 1) while (igcd(a, p) > 1) p = riNZ(-9, 9);
    return one(R`Factor $${pq(a, a * q + p, p * q)}$ as $(${a === 1 ? '' : a}x + p)(x + q)$.`, a === 1 ? pairSet(p, q, 'p and q') : [num('p', 'p', p), num('q', 'q', q)], a === 1 ? [`Find two numbers that multiply to ${p * q} and add to ${p + q}.`] : [`Two numbers with product ${a * p * q} and sum ${a * q + p} split the middle term.`],
        a === 1 ? [R`$(${p})(${q}) = ${p * q}$ and $${p} ${sgn(q)} = ${p + q}$`] : [R`Split the middle: $${a}x^2 ${sgn(a * q)}x ${sgn(p)}x ${sgn(p * q)}$`, R`Group: $${a}x(x ${sgn(q)}) ${sgn(p)}(x ${sgn(q)})$`], R`$(${a === 1 ? '' : a}x ${sgn(p)})(x ${sgn(q)})$`);
});
CA(1, 'RatAdd', 'Add rational expressions', () => {
    const a = riNZ(-6, 6), b = riNZ(-6, 6); let p = riNZ(-7, 7), q = riNZ(-7, 7); while (q === p) q = riNZ(-7, 7);
    return one(R`Write $\dfrac{${a}}{x ${sgn(p)}} ${b < 0 ? '-' : '+'} \dfrac{${Math.abs(b)}}{x ${sgn(q)}}$ as one fraction over $(x ${sgn(p)})(x ${sgn(q)})$. What is the top?`, [exprIn('n', 'top', `${a}*(x+(${q}))+(${b})*(x+(${p}))`, ['x'])], ['Multiply each top by the factor its bottom is missing.'],
        [R`$${a}(x ${sgn(q)}) ${sgn(b)}(x ${sgn(p)})$`, R`$= ${lin([[a + b, 'x'], [a * q + b * p, '']])}$`], R`$${lin([[a + b, 'x'], [a * q + b * p, '']])}$`);
});
/* ---- 2: equations ---- */
CA(2, 'Linear', 'Solve a linear equation', () => {
    const x = ri(-8, 8), a = ri(2, 6), b = riNZ(-7, 7); let c = riNZ(-6, 8); while (c === a) c = riNZ(-6, 8); const d = a * (x + b) - c * x;
    return one(R`Solve $${a}(x ${sgn(b)}) = ${lin([[c, 'x'], [d, '']])}$.`, [num('x', 'x', x)], ['Clear the bracket, then collect the x terms on one side.'], [R`$${a}x ${sgn(a * b)} = ${lin([[c, 'x'], [d, '']])}$`, R`$${lin([[a - c, 'x']])} = ${d - a * b}$`], `$x = ${x}$`);
});
CA(2, 'Mix', 'Mixture problem', () => {
    const lo = 5 * ri(1, 6), d = 5 * ri(3, 9), hi = lo + d, e = 5 * ri(1, d / 5 - 1), t = lo + e, g = igcd(d - e, e), k = ri(1, 3), w1 = (d - e) / g * k, w2 = e / g * k;
    return one(R`You have ${w1} L of a ${lo}% acid solution. How many liters of ${hi}% acid must you add to get a ${r4(t, 3)}% solution?`, [num('v', 'liters', w2, { tol: .05 })], ['Pure acid in = pure acid out.'], [R`$${lo}(${w1}) + ${hi}x = ${r4(t, 3)}(${w1} + x)$`, R`$${r4(hi - t, 3)}x = ${r4(t * w1 - lo * w1, 3)}$`], R`$x = ${w2}$ L`);
});
CA(2, 'Quad', 'Solve a quadratic equation', () => {
    const t = ri(0, 2);
    if (t === 0) { const a = pickRand([1, 2, 3]), r = riNZ(-7, 7), s = riNZ(-7, 7); return one(R`Solve $${pq(a, a * s - r, -r * s)} = 0$.`, pairSet(r / a, -s), ['Try to factor first.'], [R`$(${a === 1 ? '' : a}x ${sgn(-r)})(x ${sgn(s)}) = 0$`], R`$x = ${fr(r, a)}$ or $x = ${-s}$`); }
    const h = ri(-5, 5), k = pickRand([2, 3, 5, 6, 7, 10, 11, 13]), b = -2 * h, c = h * h - k;
    return one(R`Solve $${pq(1, b, c)} = 0$.`, pairSet(h + Math.sqrt(k), h - Math.sqrt(k)), ['It does not factor over the whole numbers. Use the quadratic formula or complete the square.'], [R`$(x ${sgn(-h)})^2 = ${k}$`, R`$x = ${h} \pm \sqrt{${k}}$`], R`$x = ${h} \pm \sqrt{${k}}$`);
});
CA(2, 'Complex', 'Quadratic with complex answers', () => {
    const h = ri(-5, 5), k = ri(1, 7);
    return one(R`Solve $${pq(1, -2 * h, h * h + k * k)} = 0$. Write the answers as $a \pm bi$ with $b > 0$.`, [num('a', 'a', h), num('b', 'b', k)], ['The discriminant is negative, so the answers are complex.'], [R`$D = ${4 * h * h} - ${4 * (h * h + k * k)} = ${-4 * k * k}$`, R`$x = \frac{${2 * h} \pm ${2 * k}i}{2}$`], R`$${h} \pm ${k === 1 ? '' : k}i$`);
});
CA(2, 'RadEq', 'Radical equation with a check', () => {
    const r = ri(3, 9), c = ri(1, r - 1), s = 2 * c + 1 - r, k = c * c - r; /* sqrt(x+k')=x-(r-c): value c at x=r */ const d = r - c, e = c * c - r, x2 = 2 * d + 1 - r;
    return one(R`Solve $\sqrt{x ${sgn(e)}} = x ${sgn(-d)}$.`, [num('x', 'x', r), num('f', 'the false answer', x2)], ['Square both sides, solve the quadratic, then check both answers.'],
        [R`$x ${sgn(e)} = ${pq(1, -2 * d, d * d)}$`, R`$${pq(1, -2 * d - 1, d * d - e)} = 0$, so $x = ${r}$ or $x = ${x2}$`, R`Check ${r}: $\sqrt{${c * c}} = ${c}$, good. Check ${x2}: $\sqrt{${(x2 - d) ** 2}} = ${Math.abs(x2 - d)}$ but $x ${sgn(-d)} = ${x2 - d}$${x2 - d < 0 ? ', false' : ''}.`], x2 === r ? `$x = ${r}$` : `$x = ${r}$`);
});
CA(2, 'Abs', 'Absolute value equation', () => {
    const a = ri(2, 5), b = riNZ(-9, 9), k = ri(1, 12), m = ri(2, 4), c = riNZ(-6, 6);
    return one(R`Solve $${m}|${lin([[a, 'x'], [b, '']])}| ${sgn(c)} = ${m * k + c}$.`, pairSet((k - b) / a, (-k - b) / a), ['Isolate the absolute value, then split into two cases.'], [R`$|${lin([[a, 'x'], [b, '']])}| = ${k}$`, R`$${lin([[a, 'x'], [b, '']])} = ${k}$ or $${lin([[a, 'x'], [b, '']])} = ${-k}$`], R`$x = ${fr(k - b, a)}$ or $x = ${fr(-k - b, a)}$`);
});
CA(2, 'QuadIneq', 'Quadratic inequality', () => {
    let p = ri(-7, 5), q = p + ri(2, 8); const op = pickRand(['<', '>', R`\le`, R`\ge`]), out = op === '>' || op === R`\ge`, cl = op.startsWith('\\');
    const sh = out ? `outside: x ${cl ? '≤' : '<'} p or x ${cl ? '≥' : '>'} q` : `between: p ${cl ? '≤' : '<'} x ${cl ? '≤' : '<'} q`;
    return one(R`Solve $${pq(1, -(p + q), p * q)} ${op} 0$. Give the two boundary points, smaller first, and where the solution lies.`, [num('p', 'p', p), num('q', 'q', q), choice('s', 'solution', ['Between p and q', 'Outside p and q'], out ? 1 : 0), choice('e', 'endpoints', ['Included', 'Not included'], cl ? 0 : 1)],
        ['Factor and mark the zeros on a number line.', 'The parabola opens up, so the expression is negative between the zeros.'], [R`$(x ${sgn(-p)})(x ${sgn(-q)}) ${op} 0$`, `The sign pattern is +, −, +.`], `p = ${p}, q = ${q}, ${sh}`);
});
CA(2, 'AbsIneq', 'Absolute value inequality', () => {
    const a = ri(1, 4), b = ri(-8, 8), k = ri(1, 10), lt = Math.random() < .5;
    return one(R`Solve $|${lin([[a, 'x'], [b, '']])}| ${lt ? '<' : '>'} ${k}$. Give the two endpoints, smaller first.`, [num('p', 'smaller endpoint', (-k - b) / a), num('q', 'larger endpoint', (k - b) / a), choice('s', 'solution', ['Between them', 'Outside them'], lt ? 0 : 1)], [lt ? 'Less than: within a distance, one interval.' : 'Greater than: farther than a distance, two intervals.'],
        [lt ? R`$${-k} < ${lin([[a, 'x'], [b, '']])} < ${k}$` : R`$${lin([[a, 'x'], [b, '']])} < ${-k}$ or $${lin([[a, 'x'], [b, '']])} > ${k}$`], R`Endpoints $${fr(-k - b, a)}$ and $${fr(k - b, a)}$, ${lt ? 'between' : 'outside'}`);
});
/* ---- 3: lines ---- */
CA(3, 'Dist', 'Distance and midpoint', () => {
    const [a, b, c] = pickRand(TRIP), k = c < 14 ? pickRand([1, 1, 2]) : 1, x = ri(-6, 6), y = ri(-6, 6), sx = pickRand([1, -1]), sy = pickRand([1, -1]), X = x + sx * a * k, Y = y + sy * b * k;
    return one(R`Find the distance between $(${x}, ${y})$ and $(${X}, ${Y})$, and the midpoint.`, [num('d', 'distance', c * k), num('mx', 'midpoint x', (x + X) / 2), num('my', 'midpoint y', (y + Y) / 2)], ['The changes in x and y are the legs of a right triangle.', 'The midpoint averages the coordinates.'], [R`$d = \sqrt{${a * k}^2 + ${b * k}^2} = ${c * k}$`, R`$M = \left(\frac{${x} ${sgn(X)}}{2}, \frac{${y} ${sgn(Y)}}{2}\right)$`], R`$d = ${c * k}$, $M = (${fr(x + X, 2)}, ${fr(y + Y, 2)})$`);
});
CA(3, 'Circle', 'Center and radius of a circle', () => {
    const h = riNZ(-7, 7), k = riNZ(-7, 7), r = ri(1, 9), c = h * h + k * k - r * r;
    return one(R`Find the center and radius of $${lin([[1, 'x^2'], [1, 'y^2'], [-2 * h, 'x'], [-2 * k, 'y'], [c, '']])} = 0$.`, [num('h', 'center x', h), num('k', 'center y', k), num('r', 'radius', r)], ['Complete the square in x and in y.', 'Add the same numbers to the right side.'], [R`$(x^2 ${sgn(-2 * h)}x + ${h * h}) + (y^2 ${sgn(-2 * k)}y + ${k * k}) = ${-c} + ${h * h} + ${k * k}$`, R`$(x ${sgn(-h)})^2 + (y ${sgn(-k)})^2 = ${r * r}$`], R`Center $(${h}, ${k})$, radius $${r}$`);
});
CA(3, 'Line', 'Line through two points', () => {
    const x = ri(-6, 6), y = ri(-8, 8), dx = riNZ(-6, 6), dy = ri(-9, 9);
    return one(R`Write the line through $(${x}, ${y})$ and $(${x + dx}, ${y + dy})$ as $y = mx + b$.`, [num('m', 'm', dy / dx), num('b', 'b', y - dy / dx * x)], ['Slope first, then put one point into y = mx + b.'], [R`$m = \frac{${dy}}{${dx}} = ${fr(dy, dx)}$`, R`$b = ${y} - (${fr(dy, dx)})(${x}) = ${fr(y * dx - dy * x, dx)}$`], R`$m = ${fr(dy, dx)}$, $b = ${fr(y * dx - dy * x, dx)}$`);
});
CA(3, 'Perp', 'Parallel and perpendicular lines', () => {
    const A = riNZ(-6, 6), B = riNZ(-6, 6), C = ri(-9, 9), x = ri(-5, 5), y = ri(-5, 5), pe = Math.random() < .6, n = pe ? B : -A, d = pe ? A : B;
    return one(R`A line goes through $(${x}, ${y})$ and is ${pe ? 'perpendicular' : 'parallel'} to $${lin([[A, 'x'], [B, 'y']])} = ${C}$. Find its slope and y-intercept.`, [num('m', 'slope', n / d), num('b', 'y-intercept', y - n / d * x)], ['Find the slope of the given line by solving for y.', pe ? 'Perpendicular: turn the slope over and change its sign.' : 'Parallel lines have equal slopes.'], [R`Given slope: $${fr(-A, B)}$`, R`New slope: $${fr(n, d)}$`, R`$b = ${y} - (${fr(n, d)})(${x}) = ${fr(y * d - n * x, d)}$`], R`$y = ${fr(n, d)}x ${y * d - n * x === 0 ? '' : ((y * d - n * x) / d < 0 ? '- ' : '+ ') + fr(Math.abs(y * d - n * x), Math.abs(d))}$`);
});
CA(3, 'Model', 'Linear cost model', () => {
    const m = ri(5, 45) / 100, f = 5 * ri(4, 20), a = 50 * ri(1, 4), b = a + 50 * ri(1, 5), q = 50 * ri(8, 16);
    return one(`Renting a van costs ${money(f + m * a)} for ${a} miles and ${money(f + m * b)} for ${b} miles. The cost is linear. Find the cost per mile, the fixed fee, and the cost of ${q} miles.`, [num('m', 'dollars per mile', m, { tol: .0006 }), num('f', 'fixed fee ($)', f), num('q', `cost of ${q} miles ($)`, f + m * q)], ['Turn the two facts into two points (miles, cost).'], [R`$m = \frac{${r4(f + m * b)} - ${r4(f + m * a)}}{${b} - ${a}} = ${r4(m)}$`, R`$b = ${r4(f + m * a)} - ${r4(m)}(${a}) = ${f}$`], `$C = ${r4(m)}x + ${f}$; ${q} miles cost ${money(f + m * q)}`);
});
CA(3, 'Break', 'Break-even point', () => {
    const v = ri(2, 15), g = ri(3, 20), n = 10 * ri(3, 30), F = g * n;
    return one(`A business has fixed costs of $${commas(F)} plus $${v} per item, and sells each item for $${v + g}. How many items must it sell to break even, and what is the revenue there?`.replace(/\$/g, '§D'), [num('n', 'items', n), num('r', 'revenue ($)', n * (v + g))], ['Break-even means revenue = cost.'], [R`$${v + g}x = ${F} + ${v}x$`, R`$${g}x = ${F}$`], R`$x = ${n}$ items, revenue $${n * (v + g)}$ dollars`);
});
/* ---- 4: functions ---- */
CA(4, 'Eval', 'Evaluate a function', () => {
    const a = riNZ(-4, 4), b = ri(-6, 6), c = ri(-7, 7), k = riNZ(-4, 4), h = ri(1, 4);
    return one(R`For $f(x) = ${pq(a, b, c)}$ find $f(${k})$ and a formula for $f(x + ${h})$.`, [num('v', `f(${k})`, a * k * k + b * k + c), exprIn('e', `f(x + ${h})`, `${a}*(x+${h})^2+(${b})*(x+${h})+(${c})`, ['x'])], ['Put brackets around whatever replaces x.'], [R`$${a}(${k})^2 ${sgn(b)}(${k}) ${sgn(c)} = ${a * k * k + b * k + c}$`, R`$${a}(x + ${h})^2 ${sgn(b)}(x + ${h}) ${sgn(c)}$`], R`$${a * k * k + b * k + c}$; $${pq(a, 2 * a * h + b, a * h * h + b * h + c)}$`);
});
CA(4, 'Domain', 'Domain of a function', () => {
    const a = ri(-8, 8), b = pickRand([1, 2, 3, -1, -2]), t = ri(0, 1);
    if (t) { let p = ri(-7, 6), q = p + ri(1, 8); return one(R`Which two values are not in the domain of $f(x) = \dfrac{x ${sgn(riNZ(-9, 9))}}{${pq(1, -(p + q), p * q)}}$?`, pairSet(p, q), ['The bottom may not be zero.'], [R`$(x ${sgn(-p)})(x ${sgn(-q)}) = 0$`], R`$x \ne ${p}$ and $x \ne ${q}$`); }
    return one(R`The domain of $f(x) = \sqrt{${lin([[b, 'x'], [-a * b, '']])}}$ is all x on one side of a number c, with c included. Find c and the side.`, [num('c', 'c', a), choice('s', 'domain', ['x ≥ c', 'x ≤ c'], b > 0 ? 0 : 1)], ['The inside of a square root may not be negative.'], [R`$${lin([[b, 'x'], [-a * b, '']])} \ge 0$`, b > 0 ? 'Dividing by a positive number keeps the sign.' : 'Dividing by a negative number flips the sign.'], R`$x ${b > 0 ? R`\ge` : R`\le`} ${a}$`);
});
CA(4, 'DiffQ', 'Difference quotient', () => {
    const a = riNZ(-4, 5), b = ri(-7, 7), c = ri(-9, 9);
    return one(R`Find and simplify $\dfrac{f(x+h) - f(x)}{h}$ for $f(x) = ${pq(a, b, c)}$.`, [exprIn('e', 'difference quotient', `${2 * a}*x+${a}*h+(${b})`, ['x', 'h'])], ['Write out f(x + h), subtract all of f(x), then cancel h.'], [R`$f(x+h) - f(x) = ${2 * a}xh ${sgn(a)}h^2 ${sgn(b)}h$`], R`$${lin([[2 * a, 'x'], [a, 'h'], [b, '']])}$`);
});
CA(4, 'Shift', 'Follow a point through a transformation', () => {
    const x = ri(-4, 6), y = riNZ(-6, 6), h = riNZ(-5, 5), k = riNZ(-7, 7), a = pickRand([2, 3, -1, -2, -3]);
    return one(R`The point $(${x}, ${y})$ is on the graph of $y = f(x)$. Which point is on the graph of $y = ${a === -1 ? '-' : a}f(x ${sgn(-h)}) ${sgn(k)}$?`, [num('x', 'x', x + h), num('y', 'y', a * y + k)], ['Inside the brackets acts on x and goes the other way.', 'Multiply the height first, then add.'], [R`x: $${x} ${sgn(h)} = ${x + h}$`, R`y: $${a}(${y}) ${sgn(k)} = ${a * y + k}$`], R`$(${x + h}, ${a * y + k})$`);
});
CA(4, 'Compose', 'Composition', () => {
    const a = riNZ(-4, 5), b = ri(-6, 6), c = ri(-5, 5), k = ri(-3, 3);
    return one(R`Let $f(x) = ${lin([[a, 'x'], [b, '']])}$ and $g(x) = ${lin([[1, 'x^2'], [c, '']])}$. Find $g(f(${k}))$ and a formula for $f(g(x))$.`, [num('v', `g(f(${k}))`, (a * k + b) ** 2 + c), exprIn('e', 'f(g(x))', `${a}*(x^2+(${c}))+(${b})`, ['x'])], ['Work from the inside out.'], [R`$f(${k}) = ${a * k + b}$, then $g(${a * k + b}) = ${(a * k + b) ** 2 + c}$`, R`$f(g(x)) = ${a}(x^2 ${sgn(c)}) ${sgn(b)}$`], R`$${(a * k + b) ** 2 + c}$; $${lin([[a, 'x^2'], [a * c + b, '']])}$`);
});
CA(4, 'Inverse', 'Find an inverse function', () => {
    if (Math.random() < .5) { const a = pickRand([2, 3, 4, 5, -2, -3]), b = riNZ(-9, 9); return one(R`Find $f^{-1}(x)$ for $f(x) = ${lin([[a, 'x'], [b, '']])}$.`, [exprIn('e', 'inverse', `(x-(${b}))/(${a})`, ['x'])], ['Write y = f(x), swap x and y, solve for y.'], [R`$x = ${a}y ${sgn(b)}$`], R`$f^{-1}(x) = \frac{x ${sgn(-b)}}{${a}}$`); }
    let a = riNZ(-5, 5), b = riNZ(-7, 7); while (b === -a) b = riNZ(-7, 7);
    return one(R`Find $f^{-1}(x)$ for $f(x) = \dfrac{x ${sgn(b)}}{x ${sgn(-a)}}$.`, [exprIn('e', 'inverse', `(${a}*x+(${b}))/(x-1)`, ['x'])], ['Swap x and y, multiply out, and collect the y terms.'], [R`$x(y ${sgn(-a)}) = y ${sgn(b)}$`, R`$y(x - 1) = ${lin([[a, 'x'], [b, '']])}$`], R`$f^{-1}(x) = \dfrac{${lin([[a, 'x'], [b, '']])}}{x - 1}$`);
});
/* ---- 5: polynomials ---- */
CA(5, 'Vertex', 'Vertex and zeros of a parabola', () => {
    const a = riNZ(-3, 3), h = ri(-5, 5), d = ri(1, 5), k = -a * d * d;
    return one(R`For $f(x) = ${pq(a, -2 * a * h, a * h * h + k)}$ find the vertex and the two zeros.`, [num('h', 'vertex x', h), num('k', 'vertex y', k), ...pairSet(h - d, h + d, 'zero')], [R`$h = -\frac{b}{2a}$, then find $f(h)$.`, 'The zeros are the same distance from h on both sides.'], [R`$h = ${h}$, $f(${h}) = ${k}$`, R`$${a}(x ${sgn(-h)})^2 ${sgn(k)} = 0 \Rightarrow x ${sgn(-h)} = \pm ${d}$`], R`Vertex $(${h}, ${k})$, zeros $${h - d}$ and $${h + d}$`);
});
CA(5, 'MaxMin', 'Maximum area or revenue', () => {
    if (Math.random() < .5) { const L = 20 * ri(3, 15); return one(`A farmer has ${L} feet of fence for a rectangular pen along a river. The river side needs no fence. Find the width (away from the river) and the area of the largest pen.`, [num('w', 'width (ft)', L / 4), num('A', 'area (ft²)', L * L / 8)], ['Write the area with one variable: the long side is L − 2x.', 'The best value is at the vertex.'], [R`$A = x(${L} - 2x) = -2x^2 + ${L}x$`, R`$x = \frac{${L}}{4} = ${L / 4}$`], R`$${L / 4}$ ft by $${L / 2}$ ft, area $${L * L / 8}$`); }
    const p = ri(8, 30), n = 10 * ri(20, 60), s = pickRand([5, 10, 20]), x = (n / s - p) / 2; return one(`At $${p} a ticket, ${n} tickets sell. Each one-dollar increase loses ${s} sales. Which price brings in the most money, and how much?`.replace(/\$/g, '§D'), [num('p', 'price ($)', p + x), num('r', 'revenue ($)', (p + x) * (n - s * x))], ['Let x be the number of one-dollar increases.'], [R`$R = (${p} + x)(${n} - ${s}x)$`, R`The zeros are $x = ${-p}$ and $x = ${n / s}$; the vertex is halfway, $x = ${x}$`], R`Price $${p + x}$ dollars, revenue $${(p + x) * (n - s * x)}$ dollars`);
});
CA(5, 'EndBeh', 'End behavior and multiplicity', () => {
    const a = pickRand([1, -1, 2, -2]), p = riNZ(-4, 4), m = pickRand([1, 2, 3]), q = pickRand([-5, 5, 6, -6]), n = pickRand([1, 2]), deg = m + n + 1, up = a > 0;
    return one(R`For $f(x) = ${a === 1 ? '' : a === -1 ? '-' : a}x(x ${sgn(-p)})${m > 1 ? `^${m}` : ''}(x ${sgn(-q)})${n > 1 ? `^${n}` : ''}$, answer three questions.`, [num('d', 'degree', deg), choice('r', 'far right the graph goes', ['up', 'down'], up ? 0 : 1), choice('l', 'far left the graph goes', ['up', 'down'], (deg % 2 ? !up : up) ? 0 : 1), choice('z', `at x = ${p} the graph`, ['crosses the axis', 'touches the axis and turns back'], m % 2 ? 0 : 1)], ['Add the powers of the factors to get the degree.', 'Even multiplicity touches, odd multiplicity crosses.'], [`Degree 1 + ${m} + ${n} = ${deg}, leading coefficient ${a}.`, `The factor at x = ${p} has multiplicity ${m}.`], `Degree ${deg}; right ${up ? 'up' : 'down'}; left ${(deg % 2 ? !up : up) ? 'up' : 'down'}; ${m % 2 ? 'crosses' : 'touches'}`);
});
CA(5, 'Synth', 'Synthetic division', () => {
    const c = riNZ(-4, 4), q = [riNZ(-3, 3), ri(-6, 6), ri(-7, 7)], r = ri(-9, 9), co = [q[0], q[1] - c * q[0], q[2] - c * q[1], r - c * q[2]];
    return one(R`Divide $${lin([[co[0], 'x^3'], [co[1], 'x^2'], [co[2], 'x'], [co[3], '']])}$ by $x ${sgn(-c)}$.`, [exprIn('q', 'quotient', `${q[0]}*x^2+(${q[1]})*x+(${q[2]})`, ['x']), num('r', 'remainder', r)], [`Use c = ${c}: bring down, multiply by c, add.`], [`Bottom row: ${[...q, r].join(', ')}`], R`$${pq(...q)}$, remainder $${r}$`);
});
CA(5, 'Zeros', 'Find all zeros of a cubic', () => {
    let z; do z = [ri(-4, 4), ri(-5, 5), ri(-5, 5)].sort((a, b) => a - b); while (new Set(z).size < 3); const [a, b, c] = z;
    return one(R`Find all zeros of $${lin([[1, 'x^3'], [-(a + b + c), 'x^2'], [a * b + a * c + b * c, 'x'], [-a * b * c, '']])}$.`, z.map((v, i) => num('z' + i, 'zero', v, { grp: 'z', gtype: 'set' })), ['Test the factors of the constant term until one works, then divide.'], [R`$x = ${b}$ works. Divide to get $${pq(1, -(a + c), a * c)}$`, R`$(x ${sgn(-a)})(x ${sgn(-c)}) = 0$`], z.join(', '));
});
/* ---- 6: rational ---- */
CA(6, 'Asym', 'Asymptotes and holes', () => {
    let z = shuf1([-6, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6]), [h, v, t] = z; const a = ri(1, 4), y = a * (h - t) / (h - v);
    return one(R`Let $f(x) = \dfrac{${pq(a, -a * (h + t), a * h * t)}}{${pq(1, -(h + v), h * v)}}$. Find the hole and the asymptotes.`, [num('hx', 'hole x', h), num('hy', 'hole y', y), num('v', 'vertical asymptote x =', v), num('y', 'horizontal asymptote y =', a)], ['Factor top and bottom. A factor that cancels makes a hole.', 'Find the height of the hole from the simplified form.'], [R`$f(x) = \dfrac{${a === 1 ? '' : a}(x ${sgn(-h)})(x ${sgn(-t)})}{(x ${sgn(-h)})(x ${sgn(-v)})}$`, R`Hole height: $\frac{${a}(${h} ${sgn(-t)})}{${h} ${sgn(-v)}} = ${fr(a * (h - t), h - v)}$`, `Equal degrees: y = ${a}/1.`], R`Hole $(${h}, ${fr(a * (h - t), h - v)})$, $x = ${v}$, $y = ${a}$`);
});
CA(6, 'Slant', 'Slant asymptote', () => {
    const a = riNZ(-3, 4), b = ri(-7, 7), c = riNZ(-5, 5), r = riNZ(-9, 9);
    return one(R`Find the slant asymptote $y = mx + b$ of $f(x) = \dfrac{${pq(a, b - a * c, r - b * c)}}{x ${sgn(-c)}}$.`, [num('m', 'm', a), num('b', 'b', b)], ['Divide and ignore the remainder.'], [`Synthetic division with c = ${c}: ${a}, ${b}, ${r}`], R`$y = ${lin([[a, 'x'], [b, '']])}$`);
});
CA(6, 'RatIneq', 'Rational inequality', () => {
    const t = ri(-6, 6); let v = ri(-6, 6); while (v === t) v = ri(-6, 6); const op = pickRand(['<', '>', R`\le`, R`\ge`]), out = op === '>' || op === R`\ge`, lo = Math.min(t, v), hi = Math.max(t, v), cl = op.startsWith('\\');
    return one(R`Solve $\dfrac{x ${sgn(-t)}}{x ${sgn(-v)}} ${op} 0$. Give the boundary points, smaller first.`, [num('p', 'p', lo), num('q', 'q', hi), choice('s', 'solution', ['Between p and q', 'Outside p and q'], out ? 1 : 0), choice('e', `is x = ${t} included?`, ['Yes', 'No'], cl ? 0 : 1)], ['The sign can change where the top or the bottom is zero.', 'A zero of the bottom is never included.'], ['The signs from the left are +, −, +.'], `Boundary points ${lo} and ${hi}, ${out ? 'outside' : 'between'}; x = ${v} is never included`);
});
CA(6, 'Vary', 'Variation', () => {
    const t = ri(0, 3), k = ri(2, 9), a = ri(2, 6), b = a + ri(1, 5);
    const [s, y1, y2, eq] = [[`y varies directly with the square of x`, k * a * a, k * b * b, `y = ${k}x^2`], [`y varies inversely with x`, k * b / a, k, `y = ${k * b}/x`], [`y varies directly with x`, k * a, k * b, `y = ${k}x`], [`y varies inversely with the square of x`, k * b * b / (a * a), k, `y = ${k * b * b}/x^2`]][t], K = [k, k * b, k, k * b * b][t];
    return one(R`${s}, and $y = ${r4(y1)}$ when $x = ${a}$. Find the constant of variation and the value of y when $x = ${b}$.`, [num('k', 'k', K, { tol: Math.max(.02, K * .003) }), num('y', 'y', y2, { tol: Math.max(.02, y2 * .003) })], ['Write the equation with k, then use the first pair to find k.'], [R`$k = ${K}$, so $${eq}$`], `k = ${K}, y = ${r4(y2)}`);
});
/* ---- 7: exponentials and logs ---- */
CA(7, 'ExpFn', 'Exponential function through two points', () => {
    const a = ri(2, 9), b = pickRand([2, 3, 4, 5, .5]), n = ri(1, 3);
    return one(R`Find the exponential function $f(x) = a\cdot b^x$ through $(0, ${a})$ and $(${n}, ${r4(a * b ** n)})$.`, [num('a', 'a', a), num('b', 'b', b)], ['f(0) = a.', 'Divide by a, then take a root.'], [R`$${a}b^{${n}} = ${r4(a * b ** n)} \Rightarrow b^{${n}} = ${r4(b ** n)}$`], R`$f(x) = ${a}(${b})^x$`);
});
CA(7, 'SameBase', 'Exponential equation, same base', () => {
    const b = pickRand([2, 3, 5]), p = ri(1, 3); let q = ri(1, 3); while (q === p) q = ri(1, 3); const x = ri(-4, 6), c = ri(-4, 4), d = p * (x + c) - q * x; if (d % q) return CMG.caSameBase.make(); const e = d / q;
    return one(R`Solve $${b ** p}^{x ${c === 0 ? '' : sgn(c)}} = ${b ** q}^{x ${e === 0 ? '' : sgn(e)}}$.`, [num('x', 'x', x)], [`Write both sides as powers of ${b}.`], [R`$${p === 1 ? '' : p}(x ${sgn(c)}) = ${q === 1 ? '' : q}(x ${sgn(e)})$`], `$x = ${x}$`);
});
CA(7, 'LogEval', 'Evaluate logarithms', () => {
    const b = pickRand([2, 3, 4, 5, 10]), n = ri(-3, b === 2 ? 6 : 3) || 2, c = pickRand([4, 9, 25, 16, 36]), k = riNZ(-5, 7), A = n < 0 ? R`\frac{1}{${b ** -n}}` : b ** n;
    return one(R`Evaluate $\log_{${b}} ${A}$, $\log_{${c}} ${Math.sqrt(c)}$ and $\ln e^{${k}}$.`, [num('a', 'first', n), num('b', 'second', .5), num('c', 'third', k)], ['Ask: the base to what power gives this number?'], [R`$${b}^{${n}} = ${A}$`, R`$${c}^{1/2} = ${Math.sqrt(c)}$`, 'ln and e undo each other.'], R`$${n}$, $\frac{1}{2}$, $${k}$`);
});
CA(7, 'LogRules', 'Expand with the log rules', () => {
    const a = ri(2, 6), b = pickRand([.5, 2, 3, 4]), c = ri(2, 5);
    return one(R`Write $\log\dfrac{x^{${a}}${b === .5 ? R`\sqrt{y}` : `y^{${b}}`}}{z^{${c}}}$ as $A\log x + B\log y + C\log z$.`, [num('A', 'A', a), num('B', 'B', b), num('C', 'C', -c)], ['Products become sums, quotients become differences.', 'Powers come out in front. A root is the power 1/2.'], [R`$\log x^{${a}} + \log ${b === .5 ? 'y^{1/2}' : `y^{${b}}`} - \log z^{${c}}$`], `A = ${a}, B = ${b}, C = ${-c}`);
});
CA(7, 'ExpEq', 'Exponential equation with logs', () => {
    const a = ri(2, 6), b = pickRand([2, 3, 5, 7]), c = ri(1, 9), m = ri(1, 3), v = ri(4, 30), x = Math.log(v) / Math.log(b) / m;
    return one(R`Solve $${a}\cdot ${b}^{${m === 1 ? '' : m}x} + ${c} = ${a * v + c}$. Give three decimals.`, [num('x', 'x', x, { tol: .0025 })], ['Isolate the exponential first.', 'Then take ln of both sides.'], [R`$${b}^{${m === 1 ? '' : m}x} = ${v}$`, R`$x = \frac{\ln ${v}}{${m === 1 ? '' : m}\ln ${b}}$`], R`$x \approx ${x.toFixed(3)}$`);
});
CA(7, 'LogEq', 'Logarithmic equation', () => {
    const b = pickRand([2, 3]), n = b === 2 ? ri(3, 5) : ri(2, 3), N = b ** n, f = pickRand([1, 2, 3, 4].filter(d => N % d === 0 && d * d !== N)), x = Math.max(f, N / f), k = x - N / x;
    return one(R`Solve $\log_{${b}} x + \log_{${b}}(x ${sgn(-k)}) = ${n}$.`, [num('x', 'x', x), num('f', 'the answer that must be thrown out', -N / x)], ['Combine the logs into one, then write it as a power.', 'The inside of every log must be positive.'], [R`$x(x ${sgn(-k)}) = ${b}^{${n}} = ${N}$`, R`$(x ${sgn(-x)})(x ${sgn(N / x)}) = 0$`, `x = ${-N / x} makes a log of a negative number.`], `$x = ${x}$`);
});
/* ---- 8: models ---- */
CA(8, 'Compound', 'Compound interest', () => {
    const P = 500 * ri(2, 20), r = ri(4, 18) / 2, [n, w] = pickRand([[1, 'yearly'], [4, 'quarterly'], [12, 'monthly'], [365, 'daily']]), t = ri(2, 15), A = P * (1 + r / 100 / n) ** (n * t), C = P * Math.exp(r / 100 * t);
    return one(`${money(P)} is invested at ${r}% for ${t} years. Find the amount with interest compounded ${w}, and with continuous compounding. ${dollars}`, [num('A', `${w} ($)`, A, { tol: Math.max(.02, A * 2e-5) }), num('C', 'continuous ($)', C, { tol: Math.max(.02, C * 2e-5) })], [R`$A = P(1 + \frac{r}{n})^{nt}$ and $A = Pe^{rt}$`, 'Write the rate as a decimal.'], [R`$${P}\left(1 + \frac{${r / 100}}{${n}}\right)^{${n * t}}$`, R`$${P}e^{${r4(r / 100 * t)}}$`], `${money(A)} and ${money(C)}`);
});
CA(8, 'Doubling', 'Time to reach an amount', () => {
    const r = ri(3, 14) / 2, m = pickRand([2, 3, 1.5]), n = pickRand([1, 4, 12]), t = Math.log(m) / (n * Math.log(1 + r / 100 / n));
    return one(`How many years does it take money to grow to ${m} times itself at ${r}% compounded ${n === 1 ? 'yearly' : n === 4 ? 'quarterly' : 'monthly'}? Round to one decimal.`, [num('t', 'years', t, { tol: .06 })], ['The starting amount cancels.', 'Take ln of both sides to bring the exponent down.'], [R`$\left(1 + \frac{${r / 100}}{${n}}\right)^{${n === 1 ? '' : n}t} = ${m}$`, R`$t = \dfrac{\ln ${m}}{${n === 1 ? '' : n}\ln ${r4(1 + r / 100 / n, 6)}}$`], `About ${t.toFixed(1)} years`);
});
CA(8, 'HalfLife', 'Half-life', () => {
    const T = ri(3, 40), N = 10 * ri(2, 30), t = ri(5, 90), u = pickRand(['hours', 'days', 'years']), A = N * .5 ** (t / T);
    return one(`A substance has a half-life of ${T} ${u}. How much of ${N} grams is left after ${t} ${u}, and what is the decay constant k in $N_0e^{kt}$?`, [num('A', 'grams left', A, { tol: Math.max(.02, A * .006) }), num('k', 'k (negative)', -Math.LN2 / T, { tol: Math.LN2 / T * .01 })], [R`$N = N_0(1/2)^{t/T}$`, R`$k = -\frac{\ln 2}{T}$`], [R`$${N}(1/2)^{${t}/${T}} = ${r4(A, 3)}$`, R`$k = -\frac{\ln 2}{${T}} = ${r4(-Math.LN2 / T, 5)}$`], `${r4(A, 2)} g, k ≈ ${r4(-Math.LN2 / T, 4)}`);
});
CA(8, 'Growth', 'Exponential growth from two facts', () => {
    const N0 = 100 * ri(1, 20), t1 = ri(2, 8), m = pickRand([1.2, 1.5, 1.8, 2, 2.5, 3, 4]), t2 = t1 + ri(2, 10), k = Math.log(m) / t1, N2 = N0 * m ** (t2 / t1);
    return one(R`A population grows from ${N0} to ${Math.round(N0 * m)} in ${t1} hours. Find k in $N = N_0e^{kt}$ and the population after ${t2} hours.`, [num('k', 'k', k, { tol: k * .006 }), num('N', `after ${t2} hours`, N2, { tol: Math.max(1, N2 * .006) })], ['Divide by the starting amount, then take ln.'], [R`$e^{${t1}k} = ${m}$, $k = \frac{\ln ${m}}{${t1}} \approx ${r4(k)}$`, R`$${N0}e^{${t2}k} \approx ${Math.round(N2)}$`], `k ≈ ${r4(k)}, about ${Math.round(N2)}`);
});
CA(8, 'Cooling', 'Newton\'s law of cooling', () => {
    const S = ri(60, 75), d0 = 10 * ri(7, 13), t1 = ri(4, 12), f = pickRand([.6, .7, .75, .8, .9]), t2 = t1 * ri(2, 4), T1 = S + d0 * f, T2 = S + d0 * f ** (t2 / t1);
    return one(`A drink at ${S + d0} °F is put in a ${S} °F room. After ${t1} minutes it is ${r4(T1, 1)} °F. Find its temperature after ${t2} minutes.`, [num('T', 'temperature (°F)', T2, { tol: .15 })], ['Work with the difference from the room temperature.', 'The difference is multiplied by the same factor in equal times.'], [`The difference goes from ${d0} to ${r4(d0 * f, 1)}: a factor of ${f} every ${t1} minutes.`, R`$${S} + ${d0}(${f})^{${t2 / t1}} = ${r4(T2, 2)}$`], `About ${T2.toFixed(1)} °F`);
});
/* ---- 9: systems ---- */
CA(9, 'Sys2', 'System of two equations', () => {
    const x = ri(-6, 6), y = ri(-6, 6); let a, b, c, d; do { a = riNZ(-5, 6); b = riNZ(-5, 6); c = riNZ(-5, 6); d = riNZ(-5, 6); } while (a * d - b * c === 0);
    return one(R`Solve the system $${lin([[a, 'x'], [b, 'y']])} = ${a * x + b * y}$ and $${lin([[c, 'x'], [d, 'y']])} = ${c * x + d * y}$.`, [num('x', 'x', x), num('y', 'y', y)], ['Multiply the equations so that one letter cancels when you add.'], [R`Eliminate y: $${d}\cdot(1) ${sgn(-b)}\cdot(2)$ gives $${a * d - b * c}x = ${(a * d - b * c) * x}$`, R`Put $x = ${x}$ back: $y = ${y}$`], `$(${x}, ${y})$`);
});
CA(9, 'SysWord', 'Two unknowns from a story', () => {
    const p = ri(6, 18), q = ri(2, p - 2), a = 10 * ri(4, 25), b = 10 * ri(4, 25);
    return one(`A show sells ${a + b} tickets, adults §D${p} and children §D${q}, for §D${commas(a * p + b * q)} in all. How many of each were sold?`, [num('a', 'adult tickets', a), num('c', 'child tickets', b)], ['One equation counts tickets, the other counts money.'], [R`$a + c = ${a + b}$ and $${p}a + ${q}c = ${a * p + b * q}$`, R`$${p}a + ${q}(${a + b} - a) = ${a * p + b * q}$, so $${p - q}a = ${a * (p - q)}$`], `${a} adult and ${b} child tickets`);
});
CA(9, 'Sys3', 'System of three equations', () => {
    const s = [ri(-4, 4), ri(-4, 4), ri(-4, 4)]; let M, D; const det = (m) => m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0]) + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]);
    do { M = [[1, riNZ(-2, 3), riNZ(-2, 3)], [riNZ(-3, 3), riNZ(-3, 3), riNZ(-3, 3)], [riNZ(-3, 3), riNZ(-3, 3), riNZ(-3, 3)]]; D = det(M); } while (!D);
    const e = M.map(r => `${lin(r.map((c, i) => [c, 'xyz'[i]]))} = ${r.reduce((t, c, i) => t + c * s[i], 0)}`);
    return one(R`Solve: $${e[0]}$, $\;${e[1]}$, $\;${e[2]}$.`, ['x', 'y', 'z'].map((v, i) => num(v, v, s[i])), ['Use the first equation to remove x from the other two.', 'Then solve the two equations in y and z.'], [`Subtract ${M[1][0]} and ${M[2][0]} times the first equation from the second and third.`, `Solve for y and z, then go back up.`], `$(${s.join(', ')})$`);
});
CA(9, 'MatMul', 'Multiply matrices', () => {
    const A = [0, 0, 0, 0].map(() => ri(-4, 5)), B = [0, 0, 0, 0].map(() => ri(-4, 5)), C = [A[0] * B[0] + A[1] * B[2], A[0] * B[1] + A[1] * B[3], A[2] * B[0] + A[3] * B[2], A[2] * B[1] + A[3] * B[3]], m = (a) => deM([[a[0], a[1]], [a[2], a[3]]]);
    return one(R`Find the product $${m(A)}${m(B)}$.`, ['row 1, column 1', 'row 1, column 2', 'row 2, column 1', 'row 2, column 2'].map((l, i) => num('e' + i, l, C[i])), ['Row of the first times column of the second.'], [R`Top left: $${A[0]}(${B[0]}) ${sgn(A[1])}(${B[2]}) = ${C[0]}$`], R`$${m(C)}$`);
});
CA(9, 'Det', 'Determinant and inverse', () => {
    let a, b, c, d, D; do { a = ri(-5, 6); b = ri(-5, 6); c = ri(-5, 6); d = ri(-5, 6); D = a * d - b * c; } while (!D || Math.abs(D) > 12);
    return one(R`Let $A = ${deM([[a, b], [c, d]])}$. Find its determinant and the top row of $A^{-1}$.`, [num('D', 'determinant', D), num('p', 'inverse: row 1, column 1', d / D), num('q', 'inverse: row 1, column 2', -b / D)], [R`$\det = ad - bc$`, 'Swap the diagonal, change the other signs, divide by the determinant.'], [R`$${a}(${d}) - (${b})(${c}) = ${D}$`, R`$A^{-1} = \frac{1}{${D}}${deM([[d, -b], [-c, a]])}$`], R`$${D}$; $${fr(d, D)}$, $${fr(-b, D)}$`);
});
CA(9, 'LP', 'Best value at a corner', () => {
    const x = ri(3, 12), y = ri(3, 12), a = ri(2, 4), b = 1, c = 1, d = ri(2, 4), m = a * x + b * y, n = c * x + d * y, p = ri(2, 9), q = ri(2, 9), cs = [[0, 0], [Math.min(m / a, n / c), 0], [x, y], [0, Math.min(m / b, n / d)]], v = cs.map(k => p * k[0] + q * k[1]), best = Math.max(...v);
    return one(R`Maximize $P = ${p}x + ${q}y$ with $${lin([[a, 'x'], [b, 'y']])} \le ${m}$, $${lin([[c, 'x'], [d, 'y']])} \le ${n}$, $x \ge 0$, $y \ge 0$. Find the corner where the two lines cross, and the largest P.`, [num('x', 'crossing x', x), num('y', 'crossing y', y), num('P', 'largest P', best)], ['The best value is always at a corner.', 'List all four corners and compute P at each.'], cs.map((k, i) => R`$(${fr(Math.round(k[0] * 12), 12)}, ${fr(Math.round(k[1] * 12), 12)})$: $P = ${r4(v[i], 2)}$`), `Crossing at (${x}, ${y}), largest P = ${r4(best, 2)}`);
});
/* ---- 10: sequences ---- */
CA(10, 'Arith', 'Arithmetic sequence and sum', () => {
    const a = ri(-10, 20), d = riNZ(-5, 8), n = ri(12, 50), t = a + (n - 1) * d;
    return one(R`For the arithmetic sequence $${a}, ${a + d}, ${a + 2 * d}, \ldots$ find term number ${n} and the sum of the first ${n} terms.`, [num('t', `term ${n}`, t), num('S', 'sum', n * (a + t) / 2)], [R`$a_n = a_1 + (n-1)d$`, R`$S_n = \frac{n(a_1 + a_n)}{2}$`], [R`$${a} + ${n - 1}(${d}) = ${t}$`, R`$\frac{${n}(${a} ${sgn(t)})}{2} = ${n * (a + t) / 2}$`], `${t} and ${n * (a + t) / 2}`);
});
CA(10, 'Geo', 'Geometric sequence and sum', () => {
    const a = ri(1, 6), r = pickRand([2, 3, -2, -3, 4]), n = ri(5, 8);
    return one(R`For the geometric sequence $${a}, ${a * r}, ${a * r * r}, \ldots$ find term number ${n} and the sum of the first ${n} terms.`, [num('t', `term ${n}`, a * r ** (n - 1)), num('S', 'sum', a * (1 - r ** n) / (1 - r))], [R`$a_n = a_1r^{n-1}$`, R`$S_n = \frac{a_1(1 - r^n)}{1 - r}$`], [R`$${a}(${r})^{${n - 1}} = ${a * r ** (n - 1)}$`, R`$\frac{${a}(1 - ${r ** n < 0 ? `(${r ** n})` : r ** n})}{1 - ${r < 0 ? `(${r})` : r}}$`], `${a * r ** (n - 1)} and ${a * (1 - r ** n) / (1 - r)}`);
});
CA(10, 'InfGeo', 'Endless geometric sum', () => {
    const a = ri(1, 20), q = ri(2, 6), p = ri(1, q - 1) * pickRand([1, 1, -1]);
    return one(R`Find the sum $${a} ${p < 0 ? '-' : '+'} ${fr(a * Math.abs(p), q)} + ${fr(a * p * p, q * q)} ${p < 0 ? '-' : '+'} \cdots$`, [num('S', 'sum', a / (1 - p / q))], ['Find the ratio. If it is between −1 and 1, the sum is a/(1 − r).'], [R`$r = ${fr(p, q)}$`, R`$S = \dfrac{${a}}{1 - (${fr(p, q)})} = ${fr(a * q, q - p)}$`], R`$${fr(a * q, q - p)}$`);
});
CA(10, 'Count', 'Permutations and combinations', () => {
    const n = ri(6, 14), k = ri(2, 4), o = Math.random() < .5, P = Array.from({ length: k }, (_, i) => n - i).reduce((a, b) => a * b, 1), C = STATS.choose(n, k);
    return one(o ? `In how many ways can ${k} different prizes be given to ${n} people, at most one each?` : `In how many ways can ${k} people be chosen from ${n} for a committee?`, [num('v', 'ways', o ? P : C), choice('t', 'does order matter?', ['Yes', 'No'], o ? 0 : 1)], ['Would swapping two of the chosen people give a different result?'], o ? [Array.from({ length: k }, (_, i) => n - i).join(' · ') + ` = ${P}`] : [`Count with order, then divide by ${k}! orders: ${P}/${fact(k)} = ${C}`], String(o ? P : C));
});
CA(10, 'Binom', 'One term of a binomial power', () => {
    const n = ri(4, 8), a = ri(1, 3), b = riNZ(-3, 3), k = ri(1, n - 1), c = STATS.choose(n, k) * a ** (n - k) * b ** k;
    return one(R`Find the coefficient of $x^{${n - k}}$ in $(${a === 1 ? '' : a}x ${sgn(b)})^{${n}}$.`, [num('c', 'coefficient', c)], [`The term with x to the power ${n - k} uses the second part ${k} times.`, 'Remember to raise the coefficient of x to its power too.'], [R`$C(${n}, ${k})\cdot ${a}^{${n - k}}\cdot(${b})^{${k}} = ${STATS.choose(n, k)}\cdot ${a ** (n - k)}\cdot ${b ** k < 0 ? `(${b ** k})` : b ** k}$`], `$${c}$`);
});

/* ======================= INTRODUCTORY STATISTICS ======================= */
const dataSet = (n, lo, hi) => Array.from({ length: n }, () => ri(lo, hi));
const normTxt = (z) => r4(z, 2);
IS(1, 'Sampling', 'Name the sampling method', () => {
    const [s, a] = pickRand([['A school picks 4 homerooms at random and surveys every student in them.', 'Cluster'], ['A shop lists its customers and surveys every 20th one after a random start.', 'Systematic'], ['A college picks 50 freshmen, 50 sophomores, 50 juniors and 50 seniors at random.', 'Stratified'], ['A reporter asks the first 30 people who walk past.', 'Convenience'], ['A computer picks 100 names so that every group of 100 is equally likely.', 'Simple random'],
    ['A county picks 6 city blocks at random and interviews every household on them.', 'Cluster'], ['An inspector tests every 50th bottle on the line after a random start.', 'Systematic'], ['A company draws 20 workers at random from each of its 5 departments.', 'Stratified'], ['A website asks visitors to click on a poll if they feel like it.', 'Convenience'], ['Forty raffle tickets are mixed in a drum and five are drawn.', 'Simple random'], ['A hospital picks 10 patients at random from each age group.', 'Stratified'], ['An airline picks 8 flights at random and surveys everyone on board.', 'Cluster']]);
    return one(s, [mcOf('m', 'method', a, ['Cluster', 'Systematic', 'Stratified', 'Convenience', 'Simple random'])], ['Stratified takes some from every group. Cluster takes everyone from some groups.'], [`This is ${a.toLowerCase()} sampling.`], a);
});
IS(1, 'VarType', 'Name the type of variable', () => {
    const [s, a] = pickRand([['number of siblings', 'Discrete'], ['time to run a mile', 'Continuous'], ['ZIP code', 'Categorical'], ['weight of a package', 'Continuous'], ['eye color', 'Categorical'], ['number of text messages sent today', 'Discrete'], ['jersey number', 'Categorical'], ['height of a tree', 'Continuous'], ['cars in a parking lot', 'Discrete'], ['blood type', 'Categorical'], ['water in a bottle', 'Continuous'], ['goals in a game', 'Discrete']]);
    return one(`What type of variable is this: ${s}?`, [mcOf('m', 'type', a, ['Discrete', 'Continuous', 'Categorical'])], ['Would it make sense to average it? If not, it is categorical.', 'Counted is discrete, measured is continuous.'], [`${s[0].toUpperCase() + s.slice(1)} is ${a === 'Discrete' ? 'a count' : a === 'Continuous' ? 'a measurement' : 'a label, even if it is written with digits'}.`], a);
});
IS(1, 'Study', 'Experiment or observational study', () => {
    const [s, a, w] = pickRand([['Doctors give half of 200 volunteers a new drug, chosen by coin flip, and the rest a sugar pill.', 0, 'random assignment'], ['Researchers ask 5,000 adults how much coffee they drink and check their blood pressure.', 1, 'a link only'], ['A farmer puts two fertilizers on plots chosen at random and weighs the crops.', 0, 'random assignment'], ['A study compares the grades of students who chose to sit in front with those who chose the back.', 1, 'a link only'], ['A teacher randomly splits a class in two and teaches each half with a different method.', 0, 'random assignment'], ['Hospital records are used to compare smokers and nonsmokers.', 1, 'a link only']]);
    return one(`${s} What kind of study is it, and can it show cause and effect?`, [choice('k', 'kind', ['Experiment', 'Observational study'], a), choice('c', 'can it show cause?', ['Yes', 'No'], a)], ['Did the researchers decide who gets which treatment?'], [a ? 'The people sorted themselves into groups, so a hidden variable could be behind the difference.' : 'The researchers assigned the treatments at random, which evens out the hidden variables.'], a ? 'Observational study, shows ' + w : 'Experiment, it can show cause');
});
IS(2, 'Center', 'Mean, median and range', () => {
    const d = dataSet(ri(6, 9), 2, 40), s = [...d].sort((a, b) => a - b);
    return one(`Find the mean, median and range of ${d.join(', ')}.`, [num('m', 'mean', mean1(d), { tol: .011 }), num('d', 'median', med1(d)), num('r', 'range', s.at(-1) - s[0])], ['Sort the list before finding the median.'], [`Sorted: ${s.join(', ')}`, R`Mean: $\frac{${d.reduce((a, b) => a + b)}}{${d.length}} = ${r4(mean1(d), 3)}$`], `mean ${r4(mean1(d), 2)}, median ${med1(d)}, range ${s.at(-1) - s[0]}`);
});
IS(2, 'Sd', 'Standard deviation by hand', () => {
    const d = dataSet(5, 1, 15); d[4] += (5 - d.reduce((a, b) => a + b) % 5) % 5; const m = mean1(d), ss = d.reduce((a, b) => a + (b - m) ** 2, 0); if (!ss) return CMG.isSd.make();
    return one(`Find the sample standard deviation of ${d.join(', ')}.`, [num('m', 'mean', m), num('v', 'sample variance', ss / 4), num('s', 'standard deviation', Math.sqrt(ss / 4), { tol: .011 })], ['Square the distances from the mean and add them.', 'Divide by n − 1 for a sample.'], [`Squared distances: ${d.map(x => (x - m) ** 2).join(' + ')} = ${ss}`, R`$s^2 = \frac{${ss}}{4} = ${ss / 4}$, $s = ${r4(Math.sqrt(ss / 4), 3)}$`], `s ≈ ${r4(Math.sqrt(ss / 4), 2)}`);
});
IS(2, 'Quart', 'Quartiles and outliers', () => {
    const d = dataSet(ri(9, 12), 10, 40); if (Math.random() < .6) d[0] = ri(62, 90); const s = [...d].sort((a, b) => a - b), [q1, m, q3] = quart1(s), iq = q3 - q1, hi = q3 + 1.5 * iq, lo = q1 - 1.5 * iq, out = s.filter(x => x > hi || x < lo).length;
    return one(`Find the quartiles of ${s.join(', ')}. Leave the median out of both halves when n is odd. How many values are outliers by the 1.5 · IQR rule?`, [num('a', 'Q1', q1), num('b', 'median', m), num('c', 'Q3', q3), num('o', 'number of outliers', out)], ['Q1 is the median of the lower half, Q3 of the upper half.', 'The fences are Q1 − 1.5 · IQR and Q3 + 1.5 · IQR.'], [`IQR = ${q3} − ${q1} = ${iq}`, `Fences: ${lo} and ${hi}`], `Q1 = ${q1}, median = ${m}, Q3 = ${q3}, ${out} outlier${out === 1 ? '' : 's'}`);
});
IS(2, 'ZScore', 'Compare with z-scores', () => {
    const m1 = ri(60, 80), s1 = ri(4, 10), m2 = 10 * ri(40, 60), s2 = 10 * ri(6, 12), x1 = m1 + ri(-8, 18), x2 = m2 + 10 * ri(-10, 20), a = (x1 - m1) / s1, b = (x2 - m2) / s2; if (Math.abs(a - b) < .05) return CMG.isZScore.make();
    return one(`Test A has mean ${m1} and standard deviation ${s1}. Test B has mean ${m2} and standard deviation ${s2}. You score ${x1} on A and ${x2} on B. Find both z-scores and say which score is better.`, [num('a', 'z for A', a, { tol: .011 }), num('b', 'z for B', b, { tol: .011 }), choice('w', 'better score', ['Test A', 'Test B'], a > b ? 0 : 1)], [R`$z = \frac{x - \mu}{\sigma}$`], [R`$z_A = \frac{${x1} - ${m1}}{${s1}} = ${normTxt(a)}$`, R`$z_B = \frac{${x2} - ${m2}}{${s2}} = ${normTxt(b)}$`], `A: ${normTxt(a)}, B: ${normTxt(b)}; Test ${a > b ? 'A' : 'B'} is better`);
});
IS(2, 'GroupMean', 'Mean from a frequency table', () => {
    const v = [0, 1, 2, 3, 4], f = v.map(() => ri(1, 12)), n = f.reduce((a, b) => a + b), s = v.reduce((t, x, i) => t + x * f[i], 0);
    return one(`${n} families were asked how many pets they have: ${v.map((x, i) => `${f[i]} said ${x}`).join(', ')}. Find the mean and the relative frequency of families with no pets.`, [num('m', 'mean', s / n, { tol: .011 }), num('r', 'relative frequency', f[0] / n, { tol: .0055 })], ['Multiply each value by how often it occurs.'], [R`$\frac{${v.map((x, i) => R`${x}\cdot ${f[i]}`).join(' + ')}}{${n}} = \frac{${s}}{${n}}$`], `mean ${r4(s / n, 3)}, relative frequency ${r4(f[0] / n, 3)}`);
});
const regData = () => { const n = 5, x = shuf1([1, 2, 3, 4, 5, 6, 7, 8]).slice(0, n).sort((a, b) => a - b), b = pickRand([-3, -2, 2, 3, 4]), a = ri(10, 30), y = x.map(v => a + b * v + ri(-3, 3)), mx = mean1(x), my = mean1(y), sxy = x.reduce((t, v, i) => t + (v - mx) * (y[i] - my), 0), sxx = x.reduce((t, v) => t + (v - mx) ** 2, 0), syy = y.reduce((t, v) => t + (v - my) ** 2, 0); return { x, y, mx, my, b: sxy / sxx, a: my - sxy / sxx * mx, r: sxy / Math.sqrt(sxx * syy), sxy, sxx, syy }; };
IS(3, 'Regress', 'Least-squares line and correlation', () => {
    const d = regData(), k = ri(2, 7);
    return one(`Find the least-squares line ŷ = a + bx and r for the points ${d.x.map((v, i) => `(${v}, ${d.y[i]})`).join(', ')}. Then predict y at x = ${k}.`, [num('b', 'slope b', d.b, { tol: .012 }), num('a', 'intercept a', d.a, { tol: .06 }), num('r', 'r', d.r, { tol: .006 }), num('p', `ŷ at x = ${k}`, d.a + d.b * k, { tol: .08 })], [R`$b = \frac{\sum(x - \bar x)(y - \bar y)}{\sum(x - \bar x)^2}$`, R`$a = \bar y - b\bar x$`], [R`$\bar x = ${r4(d.mx)}$, $\bar y = ${r4(d.my)}$`, R`$b = \frac{${r4(d.sxy)}}{${r4(d.sxx)}} = ${r4(d.b)}$, $a = ${r4(d.a)}$`, R`$r = \frac{${r4(d.sxy)}}{\sqrt{${r4(d.sxx)}\cdot ${r4(d.syy)}}} = ${r4(d.r)}$`], `ŷ = ${r4(d.a, 3)} ${d.b < 0 ? '−' : '+'} ${r4(Math.abs(d.b), 3)}x, r = ${r4(d.r, 3)}`);
});
IS(3, 'Residual', 'Prediction and residual', () => {
    const a = ri(5, 60), b = pickRand([-2.5, -1.2, .8, 1.5, 2.4, 3.1]), x = ri(4, 20), yh = a + b * x, y = Math.round(yh) + riNZ(-9, 9);
    return one(`A regression line is ŷ = ${a} ${b < 0 ? '−' : '+'} ${Math.abs(b)}x. One point of the data is (${x}, ${y}). Find the predicted value and the residual.`, [num('p', 'predicted ŷ', yh, { tol: .02 }), num('r', 'residual', y - yh, { tol: .02 }), choice('s', 'the point is', ['above the line', 'below the line'], y > yh ? 0 : 1)], ['Residual = actual − predicted.'], [R`$\hat y = ${a} ${sgn(b)}(${x}) = ${r4(yh, 2)}$`, `${y} − ${r4(yh, 2)} = ${r4(y - yh, 2)}`], `ŷ = ${r4(yh, 2)}, residual ${r4(y - yh, 2)}`);
});
IS(3, 'LineFromStats', 'Line from r and the standard deviations', () => {
    const mx = ri(10, 60), my = ri(20, 90), sx = ri(2, 9), sy = ri(3, 15), r = pickRand([-.9, -.7, -.5, .4, .6, .75, .8, .95]), b = r * sy / sx;
    return one(R`A data set has $\bar x = ${mx}$, $s_x = ${sx}$, $\bar y = ${my}$, $s_y = ${sy}$ and $r = ${r}$. Find the regression line and $r^2$.`, [num('b', 'slope', b, { tol: .011 }), num('a', 'intercept', my - b * mx, { tol: Math.max(.06, mx * .006) }), num('r', 'r²', r * r, { tol: .003 })], [R`$b = r\frac{s_y}{s_x}$`, 'The line goes through the point of averages.'], [R`$b = ${r}\cdot\frac{${sy}}{${sx}} = ${r4(b)}$`, R`$a = ${my} - (${r4(b)})(${mx}) = ${r4(my - b * mx, 3)}$`], `ŷ = ${r4(my - b * mx, 2)} ${b < 0 ? '−' : '+'} ${r4(Math.abs(b), 3)}x; the line explains ${r4(r * r * 100, 1)}% of the variation`);
});
IS(4, 'Union', 'Or, and, not', () => {
    const n = 100, b = ri(5, 20), a = b + ri(10, 35), c = b + ri(10, 35);
    return one(`Of ${n} students, ${a} take art, ${c} take music, and ${b} take both. One is picked at random. Find the probability that the student takes art or music, neither, and music given art.`, [prob('u', 'art or music', (a + c - b) / n), prob('n', 'neither', 1 - (a + c - b) / n), prob('g', 'music given art', b / a)], ['Subtract the overlap once.', 'Given art: only the art students count.'], [R`$P(A \cup M) = \frac{${a} + ${c} - ${b}}{${n}} = ${(a + c - b) / n}$`, R`$P(M \mid A) = \frac{${b}}{${a}}$`], `${r4((a + c - b) / n)}, ${r4(1 - (a + c - b) / n)}, ${r4(b / a)}`);
});
IS(4, 'TwoWay', 'Probabilities from a two-way table', () => {
    const a = ri(8, 40), b = ri(8, 40), c = ri(8, 40), d = ri(8, 40), n = a + b + c + d, ind = Math.abs(a / (a + b) - (a + c) / n) < 1e-9;
    return one(`In a survey, ${a} teens and ${c} adults prefer tea; ${b} teens and ${d} adults prefer coffee. Find P(tea), P(tea given teen) and P(teen given tea). Are age and drink independent?`, [prob('t', 'P(tea)', (a + c) / n), prob('g', 'P(tea | teen)', a / (a + b)), prob('h', 'P(teen | tea)', a / (a + c)), choice('i', 'independent?', ['Yes', 'No'], ind ? 0 : 1)], ['"Given" names the group you divide by.', 'Independent means P(tea | teen) = P(tea).'], [`There are ${n} people, ${a + c} choose tea, ${a + b} are teens.`, R`$P(\text{tea} \mid \text{teen}) = \frac{${a}}{${a + b}}$, $P(\text{teen} \mid \text{tea}) = \frac{${a}}{${a + c}}$`], `${r4((a + c) / n)}, ${r4(a / (a + b))}, ${r4(a / (a + c))}; ${ind ? '' : 'not '}independent`);
});
IS(4, 'NoReplace', 'Draws without replacement', () => {
    const r = ri(3, 8), b = ri(3, 8), n = r + b, both = r * (r - 1) / (n * (n - 1)), none = b * (b - 1) / (n * (n - 1));
    return one(`A bag holds ${r} red and ${b} blue marbles. Two are drawn without putting the first back. Find the probability that both are red, and that at least one is red.`, [prob('b', 'both red', both), prob('a', 'at least one red', 1 - none)], ['After the first draw there is one marble fewer.', 'At least one = 1 − none.'], [R`$\frac{${r}}{${n}}\cdot\frac{${r - 1}}{${n - 1}} = ${r4(both)}$`, R`$1 - \frac{${b}}{${n}}\cdot\frac{${b - 1}}{${n - 1}} = ${r4(1 - none)}$`], `${r4(both)} and ${r4(1 - none)}`);
});
IS(4, 'Bayes', 'Bayes\' rule', () => {
    const p = pickRand([.005, .01, .02, .05, .1]), se = ri(85, 99) / 100, fp = ri(1, 12) / 100, t = p * se + (1 - p) * fp;
    return one(`${r4(p * 100)}% of people have a condition. A test is positive for ${r4(se * 100)}% of those who have it and for ${r4(fp * 100)}% of those who do not. Find the probability of a positive test, and the probability of having the condition given a positive test.`, [prob('t', 'P(positive)', t), prob('b', 'P(condition | positive)', p * se / t)], ['Add the two ways to get a positive test.', 'Picture 100,000 people if the formula feels abstract.'], [R`$P(+) = ${p}(${se}) + ${r4(1 - p)}(${fp}) = ${r4(t, 5)}$`, R`$\frac{${r4(p * se, 5)}}{${r4(t, 5)}} = ${r4(p * se / t)}$`], `${r4(t)} and ${r4(p * se / t)}`);
});
IS(4, 'AtLeast', 'At least one', () => {
    const p = ri(2, 30) / 100, n = ri(3, 15), v = 1 - (1 - p) ** n;
    return one(`Each part from a machine is defective with probability ${p}, independently. Find the probability that a box of ${n} has at least one defective part.`, [prob('v', 'probability', v)], ['Find the probability that none are defective and subtract from 1.'], [R`$1 - (${r4(1 - p)})^{${n}} = 1 - ${r4(1 - v)}$`], r4(v));
});
IS(5, 'Expect', 'Expected value and spread', () => {
    const x = [0, 1, 2, 3], w = x.map(() => ri(1, 6)), n = 10, t = w.reduce((a, b) => a + b); let p = w.map(v => Math.max(1, Math.round(v / t * n))); p[0] += n - p.reduce((a, b) => a + b); if (p[0] < 1) return CMG.isExpect.make(); p = p.map(v => v / n);
    const m = x.reduce((s, v, i) => s + v * p[i], 0), va = x.reduce((s, v, i) => s + (v - m) ** 2 * p[i], 0);
    return one(`A random variable X takes the values 0, 1, 2, 3 with probabilities ${p.slice(0, 3).join(', ')} and a missing one. Find the missing probability, the mean and the standard deviation.`, [num('p', 'P(X = 3)', p[3], { tol: 1e-4 }), num('m', 'mean', m), num('s', 'standard deviation', Math.sqrt(va), { tol: .006 })], ['The probabilities add to 1.', R`$\sigma^2 = \sum (x - \mu)^2P(x)$`], [R`$\mu = ${x.map((v, i) => R`${v}\cdot ${p[i]}`).join(' + ')} = ${r4(m)}$`, R`$\sigma = \sqrt{${r4(va)}} = ${r4(Math.sqrt(va))}$`], `${p[3]}, ${r4(m, 2)}, ${r4(Math.sqrt(va), 3)}`);
});
IS(5, 'Binom', 'Binomial probabilities', () => {
    const n = ri(5, 15), p = ri(1, 9) / 10, k = Math.max(1, Math.min(n - 1, Math.round(n * p) + ri(-2, 2)));
    return one(`Each of ${n} independent tries succeeds with probability ${p}. Find the probability of exactly ${k} successes, at most ${k}, and at least ${k}.`, [prob('e', `P(X = ${k})`, STATS.binom(k, n, p)), prob('l', `P(X ≤ ${k})`, STATS.binomc(k, n, p)), prob('g', `P(X ≥ ${k})`, 1 - STATS.binomc(k - 1, n, p))], [R`$P(X = k) = C(n, k)p^k(1-p)^{n-k}$`, `"At least ${k}" is 1 − P(X ≤ ${k - 1}).`], [R`$C(${n}, ${k})(${p})^{${k}}(${r4(1 - p)})^{${n - k}} = ${STATS.choose(n, k)}(${p})^{${k}}(${r4(1 - p)})^{${n - k}} = ${r4(STATS.binom(k, n, p))}$`], `${r4(STATS.binom(k, n, p))}, ${r4(STATS.binomc(k, n, p))}, ${r4(1 - STATS.binomc(k - 1, n, p))}`);
});
IS(5, 'BinomMean', 'Mean and spread of a binomial', () => {
    const n = 10 * ri(3, 50), p = ri(1, 19) / 20, m = n * p, s = Math.sqrt(m * (1 - p));
    return one(`${r4(p * 100)}% of a large batch of seeds sprout. In a sample of ${n}, find the mean and standard deviation of the number that sprout.`, [num('m', 'mean', m), num('s', 'standard deviation', s, { tol: .011 })], [R`$\mu = np$, $\sigma = \sqrt{np(1-p)}$`], [R`$${n}(${p}) = ${r4(m)}$`, R`$\sqrt{${r4(m)}(${r4(1 - p)})} = ${r4(s)}$`], `${r4(m)} and ${r4(s, 2)}`);
});
IS(5, 'Poisson', 'Poisson probabilities', () => {
    const r = ri(2, 12) / 2, t = ri(1, 3), l = r * t, k = Math.max(0, Math.round(l) + ri(-2, 1));
    return one(`Calls arrive at an average of ${r} per hour, at random. Find the probability of exactly ${k} calls in ${t} hour${t > 1 ? 's' : ''}, and of at least one.`, [prob('e', `P(X = ${k})`, STATS.pois(k, l)), prob('a', 'P(X ≥ 1)', 1 - Math.exp(-l))], ['Scale the average to the length of time first.', R`$P(X = k) = \frac{\lambda^ke^{-\lambda}}{k!}$`], [R`$\lambda = ${r}(${t}) = ${l}$`, R`$\frac{${l}^{${k}}e^{-${l}}}{${k}!} = ${r4(STATS.pois(k, l))}$`], `${r4(STATS.pois(k, l))} and ${r4(1 - Math.exp(-l))}`);
});
IS(6, 'Empirical', 'The 68-95-99.7 rule', () => {
    const m = 5 * ri(8, 60), s = ri(2, 20), k = ri(1, 3), P = [0, 68, 95, 99.7][k], t = ri(0, 2), q = [P, (100 - P) / 2, 50 + P / 2][t];
    return one(`Heights of a plant are normal with mean ${m} mm and standard deviation ${s} mm. Use the 68-95-99.7 rule: what percent are ${[`between ${m - k * s} and ${m + k * s}`, `taller than ${m + k * s}`, `shorter than ${m + k * s}`][t]} mm?`, [num('p', 'percent', q, { tol: .06 })], ['How many standard deviations from the mean is each end?', 'The two tails are equal.'], [`${m + k * s} is ${k} standard deviation${k > 1 ? 's' : ''} above the mean.`, `${P}% lie within ${k}, and ${r4((100 - P) / 2)}% in each tail.`], `${r4(q)}%`);
});
IS(6, 'NormProb', 'Area under a normal curve', () => {
    const m = 10 * ri(5, 60), s = ri(4, 30), z1 = ri(-22, 5) / 10, z2 = z1 + ri(5, 25) / 10, a = Math.round(m + z1 * s), b = Math.round(m + z2 * s), A = (a - m) / s, B = (b - m) / s, t = ri(0, 2), F = STATS.ncdf, v = [F(B) - F(A), F(B), 1 - F(A)][t];
    return one(R`X is normal with mean ${m} and standard deviation ${s}. Find ${[`P(${a} < X < ${b})`, `P(X < ${b})`, `P(X > ${a})`][t]}.`, [num('p', 'probability', v, { tol: .004 })], ['Turn each end into a z-score.', 'The table gives the area to the left.'], [t !== 1 ? R`$z = \frac{${a} - ${m}}{${s}} = ${normTxt(A)}$` : '', t !== 2 ? R`$z = \frac{${b} - ${m}}{${s}} = ${normTxt(B)}$` : '', `Area: ${r4(v)}`].filter(Boolean), r4(v));
});
IS(6, 'NormInv', 'Find the cutoff', () => {
    const m = 10 * ri(5, 60), s = ri(4, 30), p = pickRand([.8, .85, .9, .95, .97, .99]), top = Math.random() < .6, z = STATS.ninv(top ? p : 1 - p), x = m + z * s;
    return one(`Scores are normal with mean ${m} and standard deviation ${s}. Which score cuts off the ${top ? 'top' : 'bottom'} ${r4((1 - p) * 100)}%?`, [num('z', 'z', z, { tol: .012 }), num('x', 'score', x, { tol: Math.max(.06, s * .012) })], ['Find the area to the left first.', R`$x = \mu + z\sigma$`], [`Area to the left: ${r4(top ? p : 1 - p)}, so z = ${z.toFixed(3)}`, R`$${m} + (${z.toFixed(3)})(${s}) = ${x.toFixed(1)}$`], x.toFixed(1));
});
IS(7, 'Clt', 'Sample mean with the central limit theorem', () => {
    const m = 10 * ri(4, 50), s = 2 * ri(4, 20), n = pickRand([36, 49, 64, 81, 100]), se = s / Math.sqrt(n), x = r4(m + pickRand([-1, 1]) * ri(4, 20) / 10 * se, 1), z = (x - m) / se, up = z > 0, v = up ? 1 - STATS.ncdf(z) : STATS.ncdf(z);
    return one(`A population has mean ${m} and standard deviation ${s}. For random samples of ${n}, find the standard error and the probability that the sample mean is ${up ? 'more' : 'less'} than ${x}.`, [num('e', 'standard error', se, { tol: .006 }), num('p', 'probability', v, { tol: .006 })], [R`$SE = \frac{\sigma}{\sqrt n}$`, 'Use the standard error, not σ, in the z-score.'], [R`$SE = \frac{${s}}{\sqrt{${n}}} = ${r4(se)}$`, R`$z = \frac{${x} - ${m}}{${r4(se)}} = ${normTxt(z)}$`], `${r4(se, 3)} and ${r4(v)}`);
});
IS(7, 'PropClt', 'Sample proportion', () => {
    const p = ri(20, 80) / 100, n = 50 * ri(2, 12), se = Math.sqrt(p * (1 - p) / n), ph = Math.round((p + pickRand([-1, 1]) * ri(5, 20) / 10 * se) * 100) / 100; if (ph === p) return CMG.isPropClt.make(); const z = (ph - p) / se, up = z > 0, v = up ? 1 - STATS.ncdf(z) : STATS.ncdf(z);
    return one(`${r4(p * 100)}% of voters support a plan. In random samples of ${n}, find the standard error of the sample proportion and the probability that it is ${up ? 'above' : 'below'} ${ph}.`, [num('e', 'standard error', se, { tol: .0006 }), num('p', 'probability', v, { tol: .008 })], [R`$SE = \sqrt{\frac{p(1-p)}{n}}$`], [R`$SE = \sqrt{\frac{${p}(${r4(1 - p)})}{${n}}} = ${r4(se)}$`, R`$z = \frac{${ph} - ${p}}{${r4(se)}} = ${normTxt(z)}$`], `${r4(se)} and ${r4(v)}`);
});
const CL = () => pickRand([[90, .95], [95, .975], [99, .995]]);
IS(8, 'CiProp', 'Confidence interval for a proportion', () => {
    const n = 100 * ri(2, 15), x = Math.round(n * ri(20, 80) / 100), p = x / n, [c, q] = CL(), z = STATS.ninv(q), E = z * Math.sqrt(p * (1 - p) / n);
    return one(`In a random sample of ${n} adults, ${x} own a bike. Build a ${c}% confidence interval for the share of all adults who do.`, [num('E', 'margin of error', E, { tol: .0006 }), num('a', 'lower end', p - E, { tol: .0011 }), num('b', 'upper end', p + E, { tol: .0011 })], [R`$\hat p \pm z^*\sqrt{\frac{\hat p(1-\hat p)}{n}}$`, `z* = ${z.toFixed(3)} for ${c}%.`], [R`$\hat p = ${r4(p)}$`, R`$E = ${z.toFixed(3)}\sqrt{\frac{${r4(p)}(${r4(1 - p)})}{${n}}} = ${r4(E)}$`], `${r4(p - E, 3)} to ${r4(p + E, 3)}`);
});
IS(8, 'CiMean', 'Confidence interval for a mean', () => {
    const n = ri(9, 30), m = ri(20, 200), s = ri(3, 25), [c, q] = CL(), t = STATS.tinv(q, n - 1), E = t * s / Math.sqrt(n);
    return one(R`A random sample of ${n} has mean ${m} and standard deviation ${s}. Build a ${c}% confidence interval for the population mean.`, [num('d', 'degrees of freedom', n - 1), num('E', 'margin of error', E, { tol: Math.max(.03, E * .006) }), num('a', 'lower end', m - E, { tol: Math.max(.06, E * .01) }), num('b', 'upper end', m + E, { tol: Math.max(.06, E * .01) })], ['σ is not known, so use t with n − 1 degrees of freedom.', `t* = ${t.toFixed(3)}`], [R`$E = ${t.toFixed(3)}\cdot\frac{${s}}{\sqrt{${n}}} = ${r4(E, 3)}$`], `${r4(m - E, 2)} to ${r4(m + E, 2)}`);
});
IS(8, 'SampleSize', 'Sample size you need', () => {
    const [c, q] = CL(), z = +STATS.ninv(q).toFixed(3), pr = Math.random() < .5;
    if (pr) { const E = pickRand([2, 3, 4, 5, 6]) / 100, v = Math.ceil(z * z * .25 / (E * E)); return one(`How many people must you ask to estimate a proportion to within ${E * 100} points with ${c}% confidence? You have no earlier estimate. Use z* = ${z}.`, [num('n', 'people', v, { tol: 1.01 })], ['With no estimate, use p = 0.5.', 'Always round up.'], [R`$n = \frac{${z}^2(0.25)}{${E}^2} = ${r4(z * z * .25 / (E * E), 2)}$`], String(v)); }
    const s = ri(5, 40), E = pickRand([1, 2, 3, 4]), v = Math.ceil((z * s / E) ** 2); return one(`How large a sample estimates a mean to within ${E} with ${c}% confidence, if σ is about ${s}? Use z* = ${z}.`, [num('n', 'sample size', v, { tol: 1.01 })], [R`$n = \left(\frac{z^*\sigma}{E}\right)^2$`, 'Always round up.'], [R`$\left(\frac{${z}(${s})}{${E}}\right)^2 = ${r4((z * s / E) ** 2, 2)}$`], String(v));
});
const TAIL = () => pickRand([['greater than', '>', 1], ['less than', '<', -1], ['different from', '≠', 0]]);
const pOf = (F, t, d) => d > 0 ? 1 - F(t) : d < 0 ? F(t) : 2 * (1 - F(Math.abs(t)));
IS(9, 'TestProp', 'Test a proportion', () => {
    const p0 = ri(3, 14) / 20, n = 50 * ri(3, 14), se = Math.sqrt(p0 * (1 - p0) / n), [w, sy, d] = TAIL(), x = Math.round(n * (p0 + (d || pickRand([-1, 1])) * ri(3, 30) / 10 * se)), ph = x / n, z = (ph - p0) / se, P = pOf(STATS.ncdf, z, d); if (Math.abs(P - .05) < .004) return CMG.isTestProp.make();
    return one(`A claim says ${r4(p0 * 100)}% of people do something. In a random sample of ${n}, ${x} do. Test whether the true share is ${w} ${r4(p0 * 100)}%, at the 0.05 level.`, [num('z', 'z', z, { tol: .02 }), num('p', 'P-value', P, { tol: Math.max(.003, P * .05) }), choice('c', 'decision', ['Reject H₀', 'Do not reject H₀'], P < .05 ? 0 : 1)], ['Use the claimed p in the standard error.', d ? 'One tail.' : '"Different" needs both tails.'], [`H₀: p = ${p0}, H₁: p ${sy} ${p0}`, R`$z = \frac{${r4(ph)} - ${p0}}{\sqrt{${p0}(${r4(1 - p0)})/${n}}} = ${normTxt(z)}$`, `P-value = ${r4(P)} ${P < .05 ? '< 0.05' : '≥ 0.05'}`], `z = ${normTxt(z)}, P = ${r4(P)}, ${P < .05 ? 'reject' : 'do not reject'} H₀`);
});
IS(9, 'TestMean', 'Test a mean', () => {
    const n = ri(10, 40), m0 = 5 * ri(4, 40), s = ri(3, 20), [w, sy, d] = TAIL(), x = +(m0 + (d || pickRand([-1, 1])) * ri(3, 32) / 10 * s / Math.sqrt(n)).toFixed(1), t = (x - m0) / (s / Math.sqrt(n)), P = pOf(u => STATS.tcdf(u, n - 1), t, d); if (Math.abs(P - .05) < .004) return CMG.isTestMean.make();
    return one(`A random sample of ${n} has mean ${x} and standard deviation ${s}. Test whether the population mean is ${w} ${m0}, at the 0.05 level.`, [num('t', 't', t, { tol: .02 }), num('f', 'degrees of freedom', n - 1), num('p', 'P-value', P, { tol: Math.max(.003, P * .05) }), choice('c', 'decision', ['Reject H₀', 'Do not reject H₀'], P < .05 ? 0 : 1)], [R`$t = \frac{\bar x - \mu_0}{s/\sqrt n}$`], [`H₀: μ = ${m0}, H₁: μ ${sy} ${m0}`, R`$t = \frac{${x} - ${m0}}{${s}/\sqrt{${n}}} = ${r4(t, 3)}$`, `P-value = ${r4(P)}`], `t = ${r4(t, 2)}, P = ${r4(P)}, ${P < .05 ? 'reject' : 'do not reject'} H₀`);
});
IS(9, 'Errors', 'Type I and Type II errors', () => {
    const [h, a, b] = pickRand([['a patient is healthy', 'a healthy patient is told they are sick', 'a sick patient is told they are healthy'], ['a defendant is innocent', 'an innocent person is convicted', 'a guilty person goes free'], ['a batch of bolts is good', 'a good batch is thrown out', 'a bad batch is shipped'], ['a new drug does nothing', 'a useless drug is approved', 'a working drug is turned down'], ['an email is not spam', 'a real email goes to the spam folder', 'a spam email reaches the inbox']]), one1 = Math.random() < .5, al = pickRand([.01, .05, .1]);
    return one(`H₀ says ${h}. The result: ${one1 ? a : b}. Which error is it? And if H₀ is true and α = ${al}, how likely is a Type I error?`, [choice('e', 'error', ['Type I', 'Type II'], one1 ? 0 : 1), num('p', 'probability', al, { tol: 1e-4 })], ['Type I: rejecting a true H₀. Type II: keeping a false one.'], [one1 ? 'H₀ was true and was rejected.' : 'H₀ was false and was kept.', 'α is the chance of a Type I error when H₀ is true.'], `${one1 ? 'Type I' : 'Type II'}, ${al}`);
});
IS(10, 'TwoProp', 'Compare two proportions', () => {
    const n1 = 50 * ri(3, 10), n2 = 50 * ri(3, 10), p = ri(25, 70) / 100, x1 = Math.round(n1 * (p + ri(-8, 8) / 100)), x2 = Math.round(n2 * p), a = x1 / n1, b = x2 / n2, q = (x1 + x2) / (n1 + n2), se = Math.sqrt(q * (1 - q) * (1 / n1 + 1 / n2)), z = (a - b) / se, P = 2 * (1 - STATS.ncdf(Math.abs(z))); if (Math.abs(P - .05) < .005) return CMG.isTwoProp.make();
    return one(`In group 1, ${x1} of ${n1} improved. In group 2, ${x2} of ${n2} improved. Test whether the two proportions differ, at the 0.05 level.`, [num('q', 'pooled proportion', q, { tol: .002 }), num('z', 'z (group 1 − group 2)', z, { tol: .03 }), num('p', 'P-value', P, { tol: Math.max(.006, P * .04) }), choice('c', 'decision', ['Reject H₀', 'Do not reject H₀'], P < .05 ? 0 : 1)], ['Pool the two samples for the standard error.'], [R`$\hat p = \frac{${x1} + ${x2}}{${n1 + n2}} = ${r4(q)}$`, R`$SE = ${r4(se, 5)}$, $z = \frac{${r4(a)} - ${r4(b)}}{${r4(se, 5)}} = ${normTxt(z)}$`], `z = ${normTxt(z)}, P = ${r4(P)}, ${P < .05 ? 'reject' : 'do not reject'} H₀`);
});
IS(10, 'TwoMean', 'Compare two means', () => {
    const n1 = ri(12, 50), n2 = ri(12, 50), s1 = ri(4, 15), s2 = ri(4, 15), m2 = ri(40, 90), se = Math.sqrt(s1 * s1 / n1 + s2 * s2 / n2), m1 = Math.round(m2 + ri(-30, 30) / 10 * se); if (m1 === m2) return CMG.isTwoMean.make(); const t = (m1 - m2) / se, df = Math.min(n1, n2) - 1;
    return one(R`Sample 1: $n = ${n1}$, $\bar x = ${m1}$, $s = ${s1}$. Sample 2: $n = ${n2}$, $\bar x = ${m2}$, $s = ${s2}$. Find the standard error of the difference, the t statistic, and the safe (smaller) degrees of freedom.`, [num('e', 'standard error', se, { tol: .011 }), num('t', 't (sample 1 − sample 2)', t, { tol: .02 }), num('d', 'degrees of freedom', df)], [R`$SE = \sqrt{\frac{s_1^2}{n_1} + \frac{s_2^2}{n_2}}$`, 'The safe choice is the smaller of n₁ − 1 and n₂ − 1.'], [R`$SE = \sqrt{\frac{${s1 * s1}}{${n1}} + \frac{${s2 * s2}}{${n2}}} = ${r4(se)}$`, R`$t = \frac{${m1 - m2}}{${r4(se)}} = ${r4(t, 3)}$`], `SE = ${r4(se, 3)}, t = ${r4(t, 2)}, df = ${df}`);
});
IS(10, 'Paired', 'Paired data', () => {
    const n = 6, d = dataSet(n, -2, 9), s = sd1(d); if (s < .5) return CMG.isPaired.make(); const b = d.map(() => ri(50, 90)), t = mean1(d) / (s / Math.sqrt(n));
    return one(`Six people are scored before and after a class. Before: ${b.join(', ')}. After: ${b.map((v, i) => v + d[i]).join(', ')}, in the same order. Find the mean and standard deviation of the gains, and the t statistic for no change.`, [num('m', 'mean gain', mean1(d), { tol: .011 }), num('s', 'standard deviation of the gains', s, { tol: .011 }), num('t', 't', t, { tol: .03 })], ['Subtract person by person, then work with the six gains only.'], [`Gains: ${d.join(', ')}`, R`$\bar d = ${r4(mean1(d), 3)}$, $s_d = ${r4(s, 3)}$, $t = \frac{${r4(mean1(d), 3)}}{${r4(s, 3)}/\sqrt{6}} = ${r4(t, 3)}$`], `${r4(mean1(d), 2)}, ${r4(s, 2)}, t = ${r4(t, 2)}`);
});
IS(11, 'Gof', 'Goodness of fit', () => {
    const k = ri(3, 6), e = ri(8, 25), n = k * e; let o = Array.from({ length: k - 1 }, () => e + ri(-7, 7)); o.push(n - o.reduce((a, b) => a + b)); if (o[k - 1] < 3) return CMG.isGof.make(); const x = o.reduce((s, v) => s + (v - e) ** 2 / e, 0), P = 1 - STATS.ccdf(x, k - 1); if (Math.abs(P - .05) < .004) return CMG.isGof.make();
    return one(`A spinner has ${k} equal sections. In ${n} spins they came up ${o.join(', ')} times. Test whether the spinner is fair, at the 0.05 level.`, [num('e', 'expected count in each section', e), num('x', 'χ²', x, { tol: .02 }), num('d', 'degrees of freedom', k - 1), choice('c', 'decision', ['Reject H₀ (not fair)', 'Do not reject H₀'], P < .05 ? 0 : 1)], [R`$\chi^2 = \sum\frac{(O - E)^2}{E}$`, `The 0.05 cutoff for ${k - 1} degrees of freedom is ${STATS.cinv(.95, k - 1).toFixed(3)}.`], [R`$\frac{${o.map(v => `${(v - e) ** 2}`).join(' + ')}}{${e}} = ${r4(x, 3)}$`, `P-value = ${r4(P)}`], `χ² = ${r4(x, 2)}, df = ${k - 1}, ${P < .05 ? 'reject' : 'do not reject'} H₀`);
});
IS(11, 'Indep', 'Test of independence', () => {
    const a = ri(15, 60), b = ri(15, 60), c = ri(15, 60), d = ri(15, 60), n = a + b + c + d, r1 = a + b, r2 = c + d, c1 = a + c, c2 = b + d, E = [r1 * c1 / n, r1 * c2 / n, r2 * c1 / n, r2 * c2 / n], x = [a, b, c, d].reduce((s, v, i) => s + (v - E[i]) ** 2 / E[i], 0); if (Math.abs(x - 3.841) < .15) return CMG.isIndep.make();
    return one(`Of the students who walk, ${a} passed and ${b} failed. Of those who ride, ${c} passed and ${d} failed. Find the expected count for walk and pass, the χ² statistic, and decide at the 0.05 level (cutoff 3.841).`, [num('e', 'expected count', E[0], { tol: .06 }), num('x', 'χ²', x, { tol: Math.max(.03, x * .01) }), choice('c', 'decision', ['Reject H₀ (related)', 'Do not reject H₀'], x > 3.841 ? 0 : 1)], ['Expected = row total · column total / grand total.', 'Do that for all four cells.'], [R`$E = \frac{${r1}\cdot ${c1}}{${n}} = ${r4(E[0], 2)}$; the others are ${E.slice(1).map(v => r4(v, 2)).join(', ')}`, R`$\chi^2 = ${r4(x, 3)}$, 1 degree of freedom`], `E = ${r4(E[0], 2)}, χ² = ${r4(x, 2)}, ${x > 3.841 ? 'reject' : 'do not reject'} H₀`);
});
IS(11, 'Anova', 'Fill in an ANOVA table', () => {
    const k = ri(3, 5), m = ri(5, 12), N = k * m, a = ri(8, 60) * (k - 1), w = ri(3, 20) * (N - k), F = (a / (k - 1)) / (w / (N - k)), P = 1 - STATS.fcdf(F, k - 1, N - k); if (Math.abs(P - .05) < .006) return CMG.isAnova.make();
    return one(`${k} groups of ${m} are compared. The sum of squares between groups is ${a} and within groups is ${w}. Find both mean squares and F.`, [num('a', 'mean square between', a / (k - 1)), num('b', 'mean square within', w / (N - k)), num('F', 'F', F, { tol: .02 }), choice('c', 'at the 0.05 level', ['At least one mean differs', 'No clear difference'], P < .05 ? 0 : 1)], [`Degrees of freedom: ${k - 1} between, ${N - k} within.`, `The 0.05 cutoff is F = ${STATS.finv(.95, k - 1, N - k).toFixed(2)}.`], [R`$\frac{${a}}{${k - 1}} = ${a / (k - 1)}$, $\frac{${w}}{${N - k}} = ${w / (N - k)}$`, R`$F = ${r4(F, 3)}$, P-value ${r4(P)}`], `F = ${r4(F, 2)}, ${P < .05 ? 'at least one mean differs' : 'no clear difference'}`);
});

/* ======================= FUNDAMENTAL CONCEPTS OF MATHEMATICS ======================= */
const ROM = [[1000, 'M'], [900, 'CM'], [500, 'D'], [400, 'CD'], [100, 'C'], [90, 'XC'], [50, 'L'], [40, 'XL'], [10, 'X'], [9, 'IX'], [5, 'V'], [4, 'IV'], [1, 'I']];
const roman = (n) => { let s = ''; for (const [v, t] of ROM) while (n >= v) { s += t; n -= v; } return s; };
const primesOf = (n) => { const o = []; for (let p = 2; p * p <= n; p++) while (n % p === 0) { o.push(p); n /= p; } if (n > 1) o.push(n); return o; };
const facT = (n) => { const m = {}; primesOf(n).forEach(p => m[p] = (m[p] || 0) + 1); return Object.entries(m).map(([p, e]) => e > 1 ? `${p}^{${e}}` : p).join(R` \cdot `); };
const isP = (n) => n > 1 && primesOf(n).length === 1;
const setT = (a) => R`\{${a.join(', ')}\}`;
FM(1, 'Seq', 'Find the rule of a pattern', () => {
    const ar = Math.random() < .5, a = ri(1, 12), d = ar ? ri(2, 11) : pickRand([2, 3]), n = ar ? ri(20, 100) : ri(7, 9), f = (k) => ar ? a + (k - 1) * d : a * d ** (k - 1);
    return one(R`The pattern $${f(1)}, ${f(2)}, ${f(3)}, ${f(4)}, \ldots$ keeps going the same way. Find the next number and the number in place ${n}.`, [num('x', 'next', f(5)), num('v', `place ${n}`, f(n))], ['Look at differences first, then at ratios.', 'How many steps is it from place 1?'], [ar ? `Add ${d} each time. Place ${n} is ${n - 1} steps from the start.` : `Multiply by ${d} each time.`, ar ? R`$${a} + ${n - 1}(${d}) = ${f(n)}$` : R`$${a}\cdot ${d}^{${n - 1}} = ${f(n)}$`], `${f(5)} and ${f(n)}`);
});
FM(1, 'Gauss', 'Add a long list quickly', () => {
    const d = pickRand([1, 2, 3, 5]), a = d * ri(1, 3), n = ri(15, 80), l = a + (n - 1) * d;
    return one(R`Add $${a} + ${a + d} + ${a + 2 * d} + \cdots + ${l}$ without adding them one by one.`, [num('n', 'how many numbers', n), num('s', 'sum', n * (a + l) / 2)], ['Pair the first with the last. Every pair has the same sum.', 'Count the steps, then add 1.'], [R`$\frac{${l} - ${a}}{${d}} + 1 = ${n}$ numbers`, R`$\frac{${n}}{2}(${a} + ${l}) = ${n * (a + l) / 2}$`], String(n * (a + l) / 2));
});
FM(1, 'Heads', 'Heads and legs', () => {
    const c = ri(4, 30), r = ri(4, 30), [a, b, la, lb] = pickRand([['chickens', 'rabbits', 2, 4], ['tricycles', 'wagons', 3, 4], ['ants', 'spiders', 6, 8], ['bikes', 'cars', 2, 4]]);
    return one(`There are ${c + r} ${a} and ${b}, with ${la * c + lb * r} ${la === 2 && lb === 4 && a === 'chickens' || a === 'ants' ? 'legs' : 'wheels'} altogether (${la} each for ${a}, ${lb} each for ${b}). How many of each are there?`, [num('a', a, c), num('b', b, r)], [`Pretend they are all ${a}. How many are missing?`], [`All ${a}: ${la} · ${c + r} = ${la * (c + r)}.`, `Missing: ${lb * r + la * c - la * (c + r)}. Each swap adds ${lb - la}, so there are ${r} ${b}.`], `${c} ${a}, ${r} ${b}`);
});
FM(1, 'Back', 'Work backward', () => {
    const e = ri(3, 20), a = ri(2, 10), g = ri(4, 30), s = (e + a) * 2 + g;
    return one(`Mia spends §D${g}, then spends half of what is left, then spends §D${a} more. She ends with §D${e}. How much did she start with?`, [num('s', 'start ($)', s)], ['Start at the end and undo each step.'], [`Before the last §D${a}: ${e + a}. Before spending half: ${2 * (e + a)}. Before the first §D${g}: ${s}.`], `${s} dollars`);
});
FM(2, 'SetOps', 'Union, intersection, complement', () => {
    const U = ri(9, 14), A = shuf1([...Array(U)].map((_, i) => i + 1)).slice(0, ri(3, 7)), B = shuf1([...Array(U)].map((_, i) => i + 1)).slice(0, ri(3, 7)), s = (a) => [...a].sort((x, y) => x - y), I = A.filter(x => B.includes(x)), Un = [...new Set([...A, ...B])];
    return one(R`The universal set is the whole numbers 1 to ${U}. $A = ${setT(s(A))}$ and $B = ${setT(s(B))}$. How many elements are in each set?`, [num('u', 'A ∪ B', Un.length), num('i', 'A ∩ B', I.length), num('c', 'complement of A', U - A.length), num('d', 'A − B', A.length - I.length)], ['Union: in either one. Intersection: in both.', 'The complement is everything in the universal set that A leaves out.'], [R`$A \cup B = ${setT(s(Un))}$`, I.length ? R`$A \cap B = ${setT(s(I))}$` : R`$A \cap B = \emptyset$`], `${Un.length}, ${I.length}, ${U - A.length}, ${A.length - I.length}`);
});
FM(2, 'Subsets', 'Count subsets and pairs', () => {
    const n = ri(3, 9), m = ri(2, 8);
    return one(`Set A has ${n} elements and set B has ${m}. How many subsets does A have, how many proper subsets, and how many ordered pairs are in A × B?`, [num('s', 'subsets', 2 ** n), num('p', 'proper subsets', 2 ** n - 1), num('c', 'pairs', n * m)], ['Each element is in or out: two choices each.', 'A proper subset is any subset except A itself.'], [R`$2^{${n}} = ${2 ** n}$`, R`$${n}\cdot ${m} = ${n * m}$`], `${2 ** n}, ${2 ** n - 1}, ${n * m}`);
});
FM(2, 'Venn2', 'Survey with two sets', () => {
    const b = ri(3, 15), a = ri(5, 25), c = ri(5, 25), o = ri(2, 15), n = a + b + c + o;
    return one(`Of ${n} people, ${a + b} like tea, ${c + b} like coffee, and ${o} like neither. How many like both? How many like only tea?`, [num('b', 'both', b), num('t', 'only tea', a)], ['People who like at least one = total − neither.', 'Adding the two groups counts "both" twice.'], [`At least one: ${n} − ${o} = ${n - o}`, `Both: ${a + b} + ${c + b} − ${n - o} = ${b}`], `${b} like both, ${a} only tea`);
});
FM(2, 'Venn3', 'Survey with three sets', () => {
    const r = Array.from({ length: 8 }, () => ri(2, 14)), [x, ab, ac, bc, a, b, c, o] = r, n = r.reduce((s, v) => s + v);
    return one(`${n} students were asked about sports. ${a + ab + ac + x} play soccer, ${b + ab + bc + x} tennis, ${c + ac + bc + x} golf; ${ab + x} play soccer and tennis, ${ac + x} soccer and golf, ${bc + x} tennis and golf; ${x} play all three. How many play only soccer, exactly two sports, and none?`, [num('a', 'only soccer', a), num('t', 'exactly two', ab + ac + bc), num('n', 'none', o)], ['Fill in a Venn diagram from the middle out.', 'Each "both" number includes those who play all three.'], [`Exactly two: ${ab} + ${ac} + ${bc} = ${ab + ac + bc}`, `Only soccer: ${a + ab + ac + x} − ${ab} − ${ac} − ${x} = ${a}`, `None: ${n} − ${n - o} = ${o}`], `${a}, ${ab + ac + bc}, ${o}`);
});
const LOGF = [['p ∧ q', (p, q) => p && q], ['p ∨ q', (p, q) => p || q], ['p → q', (p, q) => !p || q], ['p ↔ q', (p, q) => p === q], ['¬p ∨ q', (p, q) => !p || q], ['p ∧ ¬q', (p, q) => p && !q], ['¬(p ∧ q)', (p, q) => !(p && q)], ['¬p → q', (p, q) => p || q], ['¬p ∧ ¬q', (p, q) => !p && !q], ['q → p', (p, q) => !q || p], ['¬(p ∨ q)', (p, q) => !(p || q)], ['¬p ↔ q', (p, q) => p !== q]];
FM(3, 'Truth', 'Complete a truth table', () => {
    const [s, f] = pickRand(LOGF), rows = [[true, true], [true, false], [false, true], [false, false]], tf = (b) => b ? 'T' : 'F';
    return one(`Fill in the truth table of ${s}.`, rows.map(([p, q], i) => choice('r' + i, `p ${tf(p)}, q ${tf(q)}`, ['True', 'False'], f(p, q) ? 0 : 1)), ['"And" needs both. "Or" needs at least one.', 'An "if, then" is false only when a true statement leads to a false one.'], [`Row by row: ${rows.map(r => tf(f(...r))).join(', ')}`], rows.map(r => tf(f(...r))).join(', '));
});
FM(3, 'Neg', 'Negate a statement', () => {
    const [s, a, w] = pickRand([['All dogs bark.', 'Some dog does not bark.', ['No dogs bark.', 'Some dogs bark.']], ['Some birds cannot fly.', 'All birds can fly.', ['Some birds can fly.', 'No birds can fly.']], ['No students are late.', 'Some student is late.', ['All students are late.', 'Some student is not late.']], ['It is cold and it is raining.', 'It is not cold or it is not raining.', ['It is not cold and it is not raining.', 'It is cold or it is raining.']], ['I will call or I will write.', 'I will not call and I will not write.', ['I will not call or I will not write.', 'If I call, then I write.']], ['If it snows, then school closes.', 'It snows and school does not close.', ['If it snows, then school does not close.', 'If it does not snow, then school does not close.']], ['Some numbers are prime.', 'No numbers are prime.', ['All numbers are prime.', 'Some numbers are not prime.']], ['If I study, then I pass.', 'I study and I do not pass.', ['If I do not study, then I do not pass.', 'If I study, then I do not pass.']]]);
    return one(`Which statement is the negation of this one? "${s}"`, [mcOf('n', 'negation', a, w)], ['The negation is true exactly when the original is false.'], ['"All" becomes "some … not", and "some" becomes "no" or "all … not".', 'Negating swaps "and" with "or". The negation of "if p then q" is "p and not q".'], a);
});
FM(3, 'Cond', 'Converse, inverse, contrapositive', () => {
    const [p, q, np, nq] = pickRand([['it is a square', 'it has four sides', 'it is not a square', 'it does not have four sides'], ['a number ends in 0', 'it is even', 'a number does not end in 0', 'it is not even'], ['you live in Texas', 'you live in the United States', 'you do not live in Texas', 'you do not live in the United States'], ['it rains', 'the grass is wet', 'it does not rain', 'the grass is not wet'], ['the light is red', 'the cars stop', 'the light is not red', 'the cars do not stop']]), t = pickRand(['converse', 'inverse', 'contrapositive']), o = { converse: `If ${q}, then ${p}.`, inverse: `If ${np}, then ${nq}.`, contrapositive: `If ${nq}, then ${np}.` };
    return one(`Find the ${t} of "If ${p}, then ${q}." Does it always agree with the original?`, [mcOf('s', t, o[t], Object.values(o)), choice('e', 'always the same truth value?', ['Yes', 'No'], t === 'contrapositive' ? 0 : 1)], ['Converse swaps. Inverse negates. Contrapositive does both.'], [o[t], 'Only the contrapositive is equivalent to the original.'], o[t]);
});
FM(3, 'Valid', 'Valid or not valid', () => {
    const [p, q, P, nP, nQ, Q] = pickRand([['it is a cat', 'it is a mammal', 'It is a cat', 'It is not a cat', 'It is not a mammal', 'It is a mammal'], ['the switch is on', 'the lamp glows', 'The switch is on', 'The switch is off', 'The lamp does not glow', 'The lamp glows'], ['I miss the bus', 'I am late', 'I miss the bus', 'I do not miss the bus', 'I am not late', 'I am late']]), [a, b, v] = pickRand([[P, Q, 1], [nQ, nP, 1], [Q, P, 0], [nP, nQ, 0]]);
    return one(`If ${p}, then ${q}. ${a}. Therefore: ${b[0].toLowerCase() === 'i' && b[1] === ' ' ? b : b[0].toLowerCase() + b.slice(1)}. Is the argument valid?`, [choice('v', 'argument', ['Valid', 'Not valid'], v ? 0 : 1)], ['Could both premises be true while the conclusion is false?'], [v ? (a === P ? 'The first part is true, so the second part follows.' : 'The second part is false, so the first part must be false. This is the contrapositive.') : (a === Q ? 'The second part may be true for another reason.' : 'The second part may still be true for another reason.')], v ? 'Valid' : 'Not valid');
});
FM(4, 'Roman', 'Roman numerals', () => {
    const n = ri(40, 3500), wr = Math.random() < .35;
    if (wr) { const a = ri(40, 2400); let w = [a + 10, a - 1, a + 100].map(roman); return one(`Write ${a} as a Roman numeral.`, [mcOf('r', 'numeral', roman(a), w)], ['Work one digit at a time: thousands, hundreds, tens, ones.'], [`${a} = ${String(a).split('').map((d, i, s) => d + '0'.repeat(s.length - 1 - i)).filter(x => +x).join(' + ')}`, roman(a)], roman(a)); }
    return one(`What number is ${roman(n)}?`, [num('n', 'number', n)], ['A smaller letter in front of a larger one is subtracted.'], [String(n).split('').map((d, i, s) => +d * 10 ** (s.length - 1 - i)).filter(Boolean).map(v => `${roman(v)} = ${v}`).join(', ')], String(n));
});
FM(4, 'ToTen', 'Another base to base ten', () => {
    const b = pickRand([2, 3, 4, 5, 6, 7, 8, 12, 16]), n = b === 2 ? ri(9, 120) : ri(b * b, Math.min(b ** 3 - 1, 2000)), s = n.toString(b === 12 ? 12 : b).toUpperCase();
    return one(R`Write $${/[A-F]/.test(s) ? R`\text{${s}}` : s}_{\text{${{ 2: 'two', 3: 'three', 4: 'four', 5: 'five', 6: 'six', 7: 'seven', 8: 'eight', 12: 'twelve', 16: 'sixteen' }[b]}}}$ in base ten.`, [num('n', 'base ten', n)], [`The places are worth 1, ${b}, ${b * b}, ${b ** 3}, and so on.`, ...(b > 10 ? ['A = 10, B = 11, C = 12, D = 13, E = 14, F = 15.'] : [])], [s.split('').map((d, i) => `${parseInt(d, b)}·${b ** (s.length - 1 - i)}`).join(' + ') + ` = ${n}`], String(n));
});
FM(4, 'FromTen', 'Base ten to another base', () => {
    const b = pickRand([2, 3, 4, 5, 6, 7, 8]), n = b === 2 ? ri(9, 100) : ri(b * b, b ** 3 * 2), st = []; let m = n; while (m) { st.push(`${m} ÷ ${b} = ${Math.floor(m / b)} remainder ${m % b}`); m = Math.floor(m / b); }
    return one(`Write ${n} in base ${b}. Type only the digits.`, [num('n', `base ${b}`, +n.toString(b), { tol: .1 })], ['Divide by the base again and again and keep the remainders.', 'Read the remainders from the last to the first.'], st, R`$${n.toString(b)}_{\text{base } ${b}}$`);
});
FM(4, 'BaseArith', 'Add or subtract in another base', () => {
    const b = pickRand([2, 5, 6, 8]), x = ri(b * b, b ** 3 - 1), y = ri(b, x - 1), ad = Math.random() < .5, v = ad ? x + y : x - y;
    return one(R`Work in base ${b}: $${x.toString(b)} ${ad ? '+' : '-'} ${y.toString(b)}$. Type only the digits of the base ${b} answer.`, [num('n', `base ${b}`, +v.toString(b), { tol: .1 })], [ad ? `Carry whenever a column reaches ${b}.` : `Borrowing brings ${b}, not 10.`], [`Check in base ten: ${x} ${ad ? '+' : '−'} ${y} = ${v}`], R`$${v.toString(b)}_{\text{base } ${b}}$`);
});
FM(5, 'Prop', 'Name the property', () => {
    const a = ri(2, 20), b = ri(2, 20), c = ri(2, 20), [s, n] = pickRand([[`(${a} + ${b}) + ${c} = ${a} + (${b} + ${c})`, 'Associative'], [`${a} × ${b} = ${b} × ${a}`, 'Commutative'], [`${a}(${b} + ${c}) = ${a} × ${b} + ${a} × ${c}`, 'Distributive'], [`${a} + 0 = ${a}`, 'Identity'], [`${a} × 1 = ${a}`, 'Identity'], [`(${a} × ${b}) × ${c} = ${a} × (${b} × ${c})`, 'Associative'], [`${a} + ${b} = ${b} + ${a}`, 'Commutative'], [`(${a} + ${b}) + ${c} = ${c} + (${a} + ${b})`, 'Commutative'], [`${a} + (−${a}) = 0`, 'Inverse']]);
    return one(`Which property does ${s} show?`, [mcOf('p', 'property', n, ['Associative', 'Commutative', 'Distributive', 'Identity', 'Inverse'])], ['Did the order change, or only the brackets?'], [{ Associative: 'Only the grouping changed.', Commutative: 'The order changed.', Distributive: 'The multiplication was shared out over the sum.', Identity: 'The number did not change.', Inverse: 'The two numbers undo each other.' }[n]], n);
});
FM(5, 'Integers', 'Add, subtract and multiply integers', () => {
    const a = riNZ(-20, 20), b = riNZ(-20, 20), c = riNZ(-9, 9), d = riNZ(-9, 9), P = (x) => x < 0 ? `(${x})` : x;
    return one(R`Find each value: $${a} - ${P(b)}$, $\;${c} \times ${P(d)}$, $\;${a} + ${P(b)}$.`, [num('a', 'first', a - b), num('b', 'second', c * d), num('c', 'third', a + b)], ['Subtracting is the same as adding the opposite.', 'Equal signs multiply to a positive, unequal signs to a negative.'], [R`$${a} ${sgn(-b)} = ${a - b}$`, R`$${c * d}$`, R`$${a} ${sgn(b)} = ${a + b}$`], `${a - b}, ${c * d}, ${a + b}`);
});
FM(5, 'Order', 'Order of operations', () => {
    const a = ri(2, 12), b = ri(2, 6), c = ri(2, 5), d = ri(2, 4), e = ri(1, 9), q = ri(2, 6), v = a * b - q * c ** 2 / c + d * e, x = -(b ** 2);
    return one(R`Find $${a} \times ${b} - ${q * c} \times ${c} \div ${c} + ${d}(${e})$ and $-${b}^2$.`, [num('v', 'first', v), num('x', 'second', x)], ['Multiply and divide from left to right before adding and subtracting.', 'The exponent applies only to the number it touches.'], [R`$${a * b} - ${q * c} + ${d * e} = ${v}$`, R`$-${b}^2 = -(${b}\cdot ${b}) = ${x}$`], `${v} and ${x}`);
});
FM(5, 'DivRem', 'Division with a remainder', () => {
    const d = ri(6, 48), q = ri(12, 95), r = ri(1, d - 1), n = d * q + r, [s, v] = pickRand([[`How many buses are needed for ${n} people if each holds ${d}?`, q + 1], [`How many full boxes of ${d} can be packed from ${n} cans?`, q], [`After packing ${n} cans in boxes of ${d}, how many cans are left over?`, r]]);
    return one(`Divide ${n} by ${d}. Then answer: ${s}`, [num('q', 'quotient', q), num('r', 'remainder', r), num('a', 'answer to the question', v)], [`${n} = ${d} · quotient + remainder, and the remainder is less than ${d}.`, 'The story decides what to do with the remainder.'], [`${n} = ${d} · ${q} + ${r}`], `${q} remainder ${r}; ${v}`);
});
FM(6, 'DivTest', 'Divisibility tests', () => {
    const k = ri(2, 9), m = pickRand([4, 6, 8, 9, 11, 3]), good = Math.random() < .55; let n = m * ri(Math.ceil(1200 / m), Math.floor(9800 / m)); if (!good) n += ri(1, m - 1); const s = String(n), ds = s.split('').reduce((a, b) => a + +b, 0), yes = n % m === 0;
    const w = { 3: `The digits add to ${ds}.`, 9: `The digits add to ${ds}.`, 4: `The last two digits make ${n % 100}.`, 8: `The last three digits make ${n % 1000}.`, 6: `It is ${n % 2 ? 'odd' : 'even'} and its digits add to ${ds}.`, 11: `The alternating digit sum is ${s.split('').reverse().reduce((a, d, i) => a + (i % 2 ? -d : +d), 0)}.` }[m];
    return one(`Is ${n} divisible by ${m}? Use a test, not long division. Also give the sum of its digits.`, [choice('y', `divisible by ${m}?`, ['Yes', 'No'], yes ? 0 : 1), num('s', 'digit sum', ds)], [{ 3: 'Test the digit sum by 3.', 9: 'Test the digit sum by 9.', 4: 'Look at the last two digits.', 8: 'Look at the last three digits.', 6: 'It must pass the tests for 2 and 3.', 11: 'Add and subtract the digits in turn, starting from the right.' }[m]], [w], yes ? 'Yes' : 'No');
});
FM(6, 'PrimeFac', 'Prime factors and divisors', () => {
    let n; do n = ri(40, 700); while (isP(n) || primesOf(n).at(-1) > 23); const f = primesOf(n), e = {}; f.forEach(p => e[p] = (e[p] || 0) + 1); const nd = Object.values(e).reduce((a, b) => a * (b + 1), 1);
    return one(`Find the prime factorization of ${n}. Give its largest prime factor, how many prime factors it has counting repeats, and how many divisors it has.`, [num('p', 'largest prime factor', f.at(-1)), num('c', 'prime factors with repeats', f.length), num('d', 'number of divisors', nd)], ['Divide by 2 as long as you can, then 3, 5, 7, …', 'Add 1 to each exponent and multiply.'], [R`$${n} = ${facT(n)}$`, `Divisors: ${Object.values(e).map(x => `(${x} + 1)`).join('')} = ${nd}`], R`$${facT(n)}$`);
});
FM(6, 'GcfLcm', 'GCF and LCM', () => {
    const g = pickRand([2, 3, 4, 5, 6, 8, 9, 10, 12, 14, 15]); let a = ri(2, 12), b = ri(2, 12); while (a === b) b = ri(2, 12); const x = g * a, y = g * b, G = igcd(x, y);
    return one(`Find the greatest common factor and the least common multiple of ${x} and ${y}.`, [num('g', 'GCF', G), num('l', 'LCM', ilcm(x, y))], ['Compare the prime factorizations.', 'GCF · LCM equals the product of the two numbers.'], [R`$${x} = ${facT(x)}$ and $${y} = ${facT(y)}$`, `LCM = ${x} · ${y} / ${G} = ${ilcm(x, y)}`], `GCF ${G}, LCM ${ilcm(x, y)}`);
});
FM(6, 'GcfWord', 'GCF or LCM in a story', () => {
    const g = ri(2, 9) * 2; let a = ri(3, 9), b = ri(3, 9); while (igcd(a, b) > 1 || a === b) { a = ri(3, 9); b = ri(3, 9); } const gc = Math.random() < .5, x = gc ? g * a : 2 * a, y = gc ? g * b : 2 * b;
    return one(gc ? `You have ${x} pens and ${y} notebooks and want to make as many identical gift bags as you can with nothing left over. How many bags?` : `One bus leaves every ${x} minutes and another every ${y} minutes. Both leave now. In how many minutes will both leave together again?`, [choice('k', 'use the', ['GCF', 'LCM'], gc ? 0 : 1), num('v', gc ? 'bags' : 'minutes', gc ? g : 2 * a * b)], ['Splitting things into equal groups uses the GCF. Waiting for a match uses the LCM.'], [gc ? `GCF(${x}, ${y}) = ${g}` : `LCM(${x}, ${y}) = ${2 * a * b}`], String(gc ? g : 2 * a * b));
});
FM(6, 'Clock', 'Clock arithmetic', () => {
    const m = pickRand([5, 6, 7, 9, 11, 12]), a = ri(20, 400), b = ri(20, 400), t = pickRand([['hours', 12], ['days', 7]]), h = ri(30, 300);
    return one(R`Find the remainder of $${a}$ modulo ${m} and of $${a}\cdot ${b}$ modulo ${m}. If today is Sunday (day 0), which day number is it in ${h} days?`, [num('a', `${a} mod ${m}`, a % m), num('b', 'product', a * b % m), num('d', 'day number (0 to 6)', h % 7)], ['You may replace each number by its remainder before multiplying.'], [`${a} = ${m} · ${Math.floor(a / m)} + ${a % m}`, `${a % m} · ${b % m} = ${(a % m) * (b % m)}, which leaves ${a * b % m}`, `${h} = 7 · ${Math.floor(h / 7)} + ${h % 7}`], `${a % m}, ${a * b % m}, day ${h % 7}`);
});
FM(7, 'FracOps', 'Add, subtract, multiply, divide fractions', () => {
    const b = ri(2, 12), d = ri(2, 12), a = ri(1, b - 1), c = ri(1, d - 1), o = ri(0, 3), [n, e] = [[a * d + b * c, b * d], [a * d - b * c, b * d], [a * c, b * d], [a * d, b * c]][o];
    return one(R`Find $\dfrac{${a}}{${b}} ${['+', '-', R`\times`, R`\div`][o]} \dfrac{${c}}{${d}}$ as a fraction.`, [num('v', 'answer', n / e, { tol: 1e-4 })], [['You need a common denominator.', 'You need a common denominator.', 'Multiply tops and bottoms.', 'Multiply by the reciprocal of the second fraction.'][o], 'Type it as a fraction such as 3/8.'], [o < 2 ? R`$\frac{${a * d}}{${b * d}} ${o ? '-' : '+'} \frac{${b * c}}{${b * d}} = \frac{${n}}{${e}}$` : o === 2 ? R`$\frac{${a}\cdot ${c}}{${b}\cdot ${d}} = \frac{${n}}{${e}}$` : R`$\frac{${a}}{${b}}\cdot\frac{${d}}{${c}} = \frac{${n}}{${e}}$`], `$${fr(n, e)}$`, { v: `(${n})/(${e})` });
});
FM(7, 'FracWord', 'Fractions of an amount', () => {
    const d = ri(3, 8), n = ri(1, d - 1), k = ri(3, 15), t = d * k;
    return Math.random() < .5 ? one(`${n}/${d} of a class is ${n * k} students. How many are in the class?`, [num('t', 'students', t)], [`Find one ${d === 3 ? 'third' : d === 4 ? 'quarter' : `part out of ${d}`} first.`], [`One part: ${n * k} ÷ ${n} = ${k}. All ${d} parts: ${t}.`], String(t)) : one(`A tank holds ${t} liters and is ${n}/${d} full. How much is in it, and how much more would fill it?`, [num('a', 'liters in it', n * k), num('b', 'liters to fill it', t - n * k)], [`Split the tank into ${d} equal parts.`], [`One part: ${t} ÷ ${d} = ${k}. In it: ${n} · ${k} = ${n * k}.`], `${n * k} and ${t - n * k}`);
});
FM(7, 'Repeat', 'Repeating decimal to fraction', () => {
    const two = Math.random() < .5, r = two ? ri(10, 98) : ri(1, 8), w = ri(0, 4); if (two && r % 11 === 0) return CMG.fmRepeat.make(); const D = two ? 99 : 9, n = w * D + r, g = igcd(n, D);
    return one(`Write ${w}.${r}${r}${r}… (the digit${two ? 's' : ''} ${r} repeat${two ? '' : 's'}) as a fraction in lowest terms.`, [num('n', 'top', n / g), num('d', 'bottom', D / g)], [`Call it x. What is ${two ? 100 : 10}x − x?`], [R`$${D}x = ${n}$`, R`$x = \frac{${n}}{${D}}${g > 1 ? R` = ${fr(n, D)}` : ''}$`], `$${fr(n, D)}$`);
});
FM(7, 'Percent', 'Percent problems', () => {
    const p = 5 * ri(1, 18), w = 20 * ri(2, 40), v = p * w / 100, t = ri(0, 3);
    return [() => one(`What is ${p}% of ${w}?`, [num('v', 'answer', v)], ['Change the percent to a decimal.'], [`${p / 100} · ${w} = ${v}`], String(v)), () => one(`${v} is what percent of ${w}?`, [num('v', 'percent', p)], ['Divide the part by the whole.'], [`${v}/${w} = ${p / 100}`], p + '%'), () => one(`${v} is ${p}% of what number?`, [num('v', 'number', w)], ['Divide the part by the percent as a decimal.'], [`${v} ÷ ${p / 100} = ${w}`], String(w)), () => { const q = 5 * ri(1, 8), f = w * (1 - q / 100) * 1.08; return one(`A §D${w} coat is ${q}% off, and then 8% tax is added. What do you pay?`, [cents('v', 'price ($)', f)], ['Multiply by what is left after the discount, then by 1.08.'], [`${w} · ${r4(1 - q / 100)} · 1.08 = ${r4(f, 2)}`], `${f.toFixed(2)} dollars`); }][t]();
});
FM(7, 'Ratio', 'Ratio and proportion', () => {
    const a = ri(2, 9), b = ri(2, 9), k = ri(3, 20), u = ri(3, 9), c = ri(2, 15) * u / 2, m = ri(10, 30);
    return one(`Paint is mixed ${a} parts blue to ${b} parts white. How much blue goes into ${(a + b) * k} liters of the mix? Also: ${u} liters cost §D${r4(c)}. What do ${m} liters cost?`, [num('a', 'liters of blue', a * k), cents('c', 'cost ($)', c / u * m)], [`There are ${a + b} parts in all.`, 'Find the cost of one liter.'], [`One part: ${(a + b) * k} ÷ ${a + b} = ${k} L. Blue: ${a} · ${k} = ${a * k} L.`, `One liter: ${r4(c / u)}. Cost: ${r4(c / u * m, 2)}.`], `${a * k} L and ${(c / u * m).toFixed(2)} dollars`);
});
FM(8, 'Units', 'Convert units', () => {
    const T = [['feet', 'inches', 12, 'There are 12 inches in a foot.'], ['miles', 'feet', 5280, 'There are 5,280 feet in a mile.'], ['pounds', 'ounces', 16, 'There are 16 ounces in a pound.'], ['gallons', 'cups', 16, 'A gallon is 16 cups.'], ['kilometers', 'meters', 1000, 'Kilo means 1,000.'], ['meters', 'centimeters', 100, 'Centi means one hundredth.'], ['liters', 'milliliters', 1000, 'Milli means one thousandth.'], ['square yards', 'square feet', 9, 'A yard is 3 feet, so a square yard is 3 · 3 square feet.'], ['square feet', 'square inches', 144, 'A foot is 12 inches, so a square foot is 12 · 12 square inches.'], ['cubic yards', 'cubic feet', 27, 'A yard is 3 feet, so a cubic yard is 3 · 3 · 3 cubic feet.'], ['inches', 'centimeters', 2.54, 'An inch is 2.54 cm.'], ['hours', 'seconds', 3600, 'There are 60 minutes of 60 seconds.']], [a, b, k, hint] = pickRand(T), n = ri(2, 40), back = Math.random() < .4;
    return back ? one(`Convert ${r4(n * k, 2)} ${b} to ${a}.`, [num('v', a, n)], [hint, 'Going to a bigger unit gives a smaller number.'], [`${r4(n * k, 2)} ÷ ${k} = ${n}`], `${n} ${a}`) : one(`Convert ${n} ${a} to ${b}.`, [num('v', b, n * k)], [hint], [`${n} · ${k} = ${r4(n * k, 2)}`], `${r4(n * k, 2)} ${b}`);
});
FM(8, 'Rate', 'Convert a rate', () => {
    const t = ri(0, 2), n = 5 * ri(4, 16);
    return [() => one(`Convert ${n} miles per hour to feet per second.`, [num('v', 'feet per second', n * 5280 / 3600, { tol: .06 })], ['A mile is 5,280 feet and an hour is 3,600 seconds.'], [R`$${n}\cdot\frac{5280}{3600} = ${r4(n * 22 / 15, 2)}$`], r4(n * 22 / 15, 2)), () => one(`Convert ${n} kilometers per hour to meters per second.`, [num('v', 'meters per second', n / 3.6, { tol: .03 })], ['1,000 meters in a kilometer, 3,600 seconds in an hour.'], [R`$${n}\cdot\frac{1000}{3600} = ${r4(n / 3.6, 2)}$`], r4(n / 3.6, 2)), () => { const c = ri(-20, 45); return one(`Convert ${c} °C to degrees Fahrenheit, and ${n} °F to degrees Celsius.`, [num('f', '°F', c * 1.8 + 32), num('c', '°C', (n - 32) / 1.8, { tol: .06 })], ['F = 1.8C + 32. To go back, subtract first, then divide.'], [`1.8(${c}) + 32 = ${r4(c * 1.8 + 32, 1)}`, `(${n} − 32) ÷ 1.8 = ${r4((n - 32) / 1.8, 1)}`], `${r4(c * 1.8 + 32, 1)} °F and ${r4((n - 32) / 1.8, 1)} °C`); }][t]();
});
FM(8, 'Interest', 'Simple and compound interest', () => {
    const P = 100 * ri(5, 60), r = ri(2, 9), t = ri(2, 10), S = P * r / 100 * t, C = P * (1 + r / 100) ** t;
    return one(`${money(P)} is saved for ${t} years at ${r}% a year. Find the interest with simple interest, and with interest compounded once a year.`, [cents('s', 'simple ($)', S), cents('c', 'compound ($)', C - P)], ['Simple: I = Prt.', 'Compound: the amount is P(1 + r)ᵗ. Subtract P for the interest.'], [R`$${P}(${r / 100})(${t}) = ${S}$`, R`$${P}(${1 + r / 100})^{${t}} = ${C.toFixed(2)}$, minus $${P}$`], `${S.toFixed(2)} and ${(C - P).toFixed(2)} dollars`);
});
FM(8, 'Loan', 'Loan payment', () => {
    const P = 1000 * ri(4, 40), r = ri(6, 24) / 2, y = ri(2, 7), i = r / 1200, n = 12 * y, M = P * i / (1 - (1 + i) ** -n);
    return one(`You borrow ${money(P)} at ${r}% a year for ${y} years, with equal monthly payments. Find the payment and the total interest.`, [num('m', 'payment ($)', M, { tol: .06 }), num('I', 'total interest ($)', M * n - P, { tol: Math.max(2, n * .06) })], [R`$M = \frac{Pi}{1 - (1+i)^{-n}}$ with $i$ the monthly rate`, 'Keep all the decimals of i.'], [R`$i = \frac{${r / 100}}{12}$, $n = ${n}$`, R`$M = ${M.toFixed(2)}$, total paid $${(M * n).toFixed(2)}$`], `${M.toFixed(2)} a month, ${(M * n - P).toFixed(2)} in interest`);
});
FM(8, 'Vote', 'Who wins the vote?', () => {
    let v, pl, bo; const ord = [['A', 'B', 'C'], ['B', 'C', 'A'], ['C', 'B', 'A']], uniq = (o) => { const m = Math.max(...Object.values(o)), w = Object.keys(o).filter(k => o[k] === m); return w.length === 1 ? w[0] : null; };
    do { v = ord.map(() => ri(4, 20)); pl = { A: 0, B: 0, C: 0 }; bo = { A: 0, B: 0, C: 0 }; ord.forEach((o, i) => o.forEach((c, j) => { if (!j) pl[c] += v[i]; bo[c] += v[i] * (3 - j); })); } while (!uniq(pl) || !uniq(bo)); const o = ['A', 'B', 'C'];
    return one(`${v[0]} voters rank the candidates A, B, C. ${v[1]} rank them B, C, A. ${v[2]} rank them C, B, A. Who wins by plurality, and who wins by Borda count (3, 2, 1 points)?`, [choice('p', 'plurality', o, o.indexOf(uniq(pl))), choice('b', 'Borda count', o, o.indexOf(uniq(bo))), num('n', 'Borda points for B', bo.B)], ['Plurality counts only first places.'], [`First places: A ${pl.A}, B ${pl.B}, C ${pl.C}`, `Borda points: A ${bo.A}, B ${bo.B}, C ${bo.C}`], `Plurality ${uniq(pl)}, Borda ${uniq(bo)}`);
});

/* ---- quick rounds for the Arcade ---- */
const gOpt = (right, wrong) => { const o = shuf1([right, ...[...new Set(wrong)].filter(x => x !== right).slice(0, 3)]); return { options: o, ans: o.indexOf(right) }; };
Object.assign(GAMES, {
    caGraph: { subj: ['ca'], title: 'Shift it', sub: 'Functions', desc: 'Read a transformation and say what happened to the graph.', gen() { const h = riNZ(-6, 6), k = riNZ(-6, 6), t = (a, b) => `${a > 0 ? 'right' : 'left'} ${Math.abs(a)}, ${b > 0 ? 'up' : 'down'} ${Math.abs(b)}`; return { prompt: R`How does $y = f(x ${sgn(-h)}) ${sgn(k)}$ move the graph of f?`, ...gOpt(t(h, k), [t(-h, k), t(h, -k), t(-h, -k)]), explain: 'Inside the brackets the shift goes the opposite way to the sign.' }; } },
    caLog: { subj: ['ca'], title: 'Log sprint', sub: 'Logarithms', desc: 'Evaluate logarithms in your head.', gen() { const b = pickRand([2, 3, 4, 5, 10]), n = ri(-2, b === 2 ? 7 : b === 3 ? 4 : 3) || 1, A = n < 0 ? R`\frac{1}{${b ** -n}}` : b ** n; return { prompt: R`$\log_{${b}} ${A} = {?}$`, ...gOpt(String(n), [String(-n), String(n + 1), String(n - 1), String(n + 2)]), explain: R`$${b}^{${n}} = ${A}$` }; } },
    isTest: { subj: ['is'], title: 'Which test?', sub: 'Inference', desc: 'Match a study to the right method.', gen() { const [s, a] = pickRand([['Is the share of left-handed students different from 10%?', 'One-proportion z'], ['Is the average commute longer than 25 minutes?', 'One-sample t'], ['Do two towns have different average rents?', 'Two-sample t'], ['Did the same 20 people sleep longer after a class?', 'Paired t'], ['Is a die fair?', 'Chi-square goodness of fit'], ['Is favorite sport related to grade level?', 'Chi-square independence'], ['Do four diets give different average weight loss?', 'ANOVA'], ['Do men and women support a law at different rates?', 'Two-proportion z'], ['Are left and right hand grip strengths different in the same people?', 'Paired t'], ['Are the colors in a bag in the advertised shares?', 'Chi-square goodness of fit'], ['Do three brands of battery last equally long on average?', 'ANOVA'], ['Do more than half of voters approve?', 'One-proportion z']]); return { prompt: s, ...gOpt(a, shuf1(['One-proportion z', 'One-sample t', 'Two-sample t', 'Paired t', 'Chi-square goodness of fit', 'Chi-square independence', 'ANOVA', 'Two-proportion z'])), explain: `Use the ${a.replace(/^[A-Z](?![A-Z])/, c => c.toLowerCase())} test.` }; } },
    isShape: { subj: ['is'], title: 'Estimate r', sub: 'Correlation', desc: 'Judge a correlation from a scatterplot.', gen() { const r = pickRand([-.95, -.7, -.35, 0, .35, .7, .95]), n = 34, pts = Array.from({ length: n }, () => { const g = () => Math.sqrt(-2 * Math.log(1 - Math.random())) * Math.cos(6.2832 * Math.random()), x = g(), y = r * x + Math.sqrt(1 - r * r) * g(); return [110 + 38 * Math.max(-2.6, Math.min(2.6, x)), 75 - 25 * Math.max(-2.6, Math.min(2.6, y))]; }); return { prompt: `§H<div>Which value of r fits best?</div><svg viewBox="0 0 220 150" style="width:220px;max-width:100%;display:block;margin:8px auto 0"><rect x="1" y="1" width="218" height="148" rx="6" fill="none" stroke="currentColor" opacity=".3"/>${pts.map(p => `<circle cx="${p[0].toFixed(1)}" cy="${p[1].toFixed(1)}" r="3" fill="currentColor" opacity=".75"/>`).join('')}</svg>`, ...gOpt(String(r), shuf1([-.95, -.7, -.35, 0, .35, .7, .95].filter(v => Math.abs(v - r) > .5)).map(String)), explain: `The points were made with r = ${r}.` }; } },
    fmPrime: { subj: ['fm'], title: 'Prime or not?', sub: 'Number Theory', desc: 'Decide quickly whether a number is prime.', gen() { const n = pickRand([51, 53, 57, 59, 61, 67, 71, 73, 79, 83, 87, 89, 91, 93, 97, 101, 103, 107, 109, 111, 113, 117, 119, 121, 123, 127, 129, 131, 133, 137, 139, 141, 143, 147, 149, 151, 153, 157, 159, 161, 163, 167, 169, 173]), p = isP(n); return { prompt: `Is ${n} prime?`, options: ['Prime', 'Not prime'], ans: p ? 0 : 1, explain: p ? `No prime up to ${Math.floor(Math.sqrt(n))} divides ${n}.` : R`$${n} = ${facT(n)}$` }; } },
    fmBase: { subj: ['fm'], title: 'Binary sprint', sub: 'Numeration', desc: 'Read binary numbers at sight.', gen() { const n = ri(5, 63); return { prompt: R`$${n.toString(2)}_{\text{two}} = {?}$`, ...gOpt(String(n), [n + 1, n - 1, n ^ 2, n ^ 4, n ^ 8].filter(x => x > 0).map(String)), explain: n.toString(2).split('').map((d, i, a) => +d ? 2 ** (a.length - 1 - i) : 0).filter(Boolean).join(' + ') + ` = ${n}` }; } },
});
Object.values(CMG).filter(g => ['ca', 'is', 'fm'].includes(g.course)).forEach(g => { const fix = (t) => typeof t === 'string' ? cmTidy(t).replace(/§D/g, '&#36;') : t, mk = g.make; g.make = () => { const p = mk(); if (p.tidy) return p; p.tidy = true; p.statement = fix(p.statement); p.parts.forEach(t => { t.answer = fix(t.answer); t.prompt = fix(t.prompt); t.hints = (t.hints || []).map(fix); t.solution = (t.solution || []).map(fix); }); return p; }; });
