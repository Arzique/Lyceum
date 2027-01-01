/* ======================= DIFFERENTIAL EQUATIONS (Lebl) ======================= */
const deX = (k, v = 't') => k === 0 ? '' : `e^{${k === 1 ? '' : k === -1 ? '-' : k}${v}}`; // TeX e^{kt}
const deXP = (k, v = 't') => `exp((${k})*${v})`; // parser form
const deC = (c, s) => { // coefficient c (number) times TeX s, as a leading term
    if (c === 0) return '0';
    if (s === '' || s === undefined) return String(c);
    return (c === 1 ? '' : c === -1 ? '-' : (Number.isInteger(c) ? c : sig(c, 4))) + s;
};
const deT = (c, k, v = 't') => k === 0 ? String(c) : deC(c, deX(k, v));
const deFr = (n, d = 1) => Number.isInteger(n) && Number.isInteger(d) ? fr(n, d) : sig(n / d, 5);
const deFac = (rs) => rs.map(r => r === 0 ? 'r' : `(r ${sgn(-r)})`).join('');
const dePoly = (co, v = 'r') => lin(co.map((c, i) => [c, i === co.length - 1 ? '' : i === co.length - 2 ? v : `${v}^${co.length - 1 - i}`]));
const deL = (co, v = 'y') => lin(co.map((c, i) => [c, v + "'".repeat(co.length - 1 - i)])); // c0 y'' + c1 y' + c2 y
const deTidy = (t) => typeof t !== 'string' ? t : t
    .replace(/\+\s*-\s*/g, '- ').replace(/-\s*-\s*(?=[\d\\])/g, '+ ')
    .replace(/(?<!_(?:\{[^{}]*\}|\\?\w+))\^\{1\}/g, '').replace(/\^\{1([a-zA-Z(])/g, '^{$1').replace(/\^\{-1([a-zA-Z(])/g, '^{-$1')
    .replace(/(^|[\s(=$+\-,])1(?=[a-zA-Z(]|\\(?:sin|cos|tan|sinh|cosh|ln|left|theta|omega|lambda|pi|sqrt|mathcal))/g, '$1');
const deTypes = ['Saddle', 'Nodal sink (stable node)', 'Nodal source (unstable node)', 'Spiral sink', 'Spiral source', 'Center'];
const deClassOf = (T, D) => { if (D < 0) return 0; const disc = T * T - 4 * D; if (T === 0) return 5; if (disc > 0) return T < 0 ? 1 : 2; return T < 0 ? 3 : 4; };
const deWhy = ['det < 0: real eigenvalues of opposite sign', 'det > 0, trace < 0, trace² > 4 det: two negative real eigenvalues', 'det > 0, trace > 0, trace² > 4 det: two positive real eigenvalues', 'trace² < 4 det with trace < 0: complex eigenvalues, negative real part', 'trace² < 4 det with trace > 0: complex eigenvalues, positive real part', 'trace = 0 and det > 0: purely imaginary eigenvalues'];
const deTeX = (s) => T(s);
const deM = (A) => R`\begin{bmatrix} ${A[0][0]} & ${A[0][1]} \\ ${A[1][0]} & ${A[1][1]} \end{bmatrix}`;

/* ---- Unit 1: introduction ---- */
Q('de', 1, 'deClassify', 'Classifying a differential equation', () => {
    const EQ = [[R`y'' + 3y' - 4y = \sin t`, 2, 1, 0], [R`y' = y^2 + t`, 1, 0, 0], [R`t^2 y''' - y' + e^t y = 0`, 3, 1, 0], [R`y'' + \sin y = 0`, 2, 0, 0],
        [R`(y')^2 + y = t`, 1, 0, 0], [R`u_t = k\,u_{xx}`, 2, 1, 1], [R`y^{(4)} + y = \cos 2t`, 4, 1, 0], [R`y\,y'' = 1`, 2, 0, 0], [R`\dfrac{dx}{dt} = x(1 - x)`, 1, 0, 0],
        [R`u_{tt} = 4u_{xx}`, 2, 1, 1], [R`t\,y' + 2y = t^3`, 1, 1, 0], [R`y''' + y\,y' = 0`, 3, 0, 0], [R`u_{xx} + u_{yy} = 0`, 2, 1, 1], [R`x' = e^{x} - t`, 1, 0, 0], [R`(1 - t^2)y'' - 2t y' + 6y = 0`, 2, 1, 0]];
    const [eq, ord, li, pde] = pickRand(EQ);
    return one(R`Classify $${eq}$: give its order, say whether it is linear, and whether it is an ODE or a PDE.`,
        [num('o', 'order', ord), choice('l', 'linear?', ['Linear', 'Nonlinear'], li ? 0 : 1), choice('p', 'type', ['ODE', 'PDE'], pde)],
        ['The order is the highest derivative that appears.', 'Linear: the unknown and its derivatives appear only to the first power, never multiplied together or inside another function.', 'Partial derivatives (subscripts like u_t, u_xx) make it a PDE.'],
        [`Highest derivative: order ${ord}.`, li ? 'The unknown and its derivatives appear to the first power only, with coefficients that depend on the independent variable alone: linear.' : 'The unknown appears squared, multiplied by a derivative, or inside a function: nonlinear.', pde ? 'There are two independent variables and partial derivatives: PDE.' : 'One independent variable: ODE.'],
        `Order ${ord}, ${li ? 'linear' : 'nonlinear'}, ${pde ? 'PDE' : 'ODE'}`);
});
Q('de', 1, 'deTryExp', 'Exponential trial solutions', () => {
    let r1 = ri(-5, 5), r2 = ri(-5, 5); while (r2 === r1) r2 = ri(-5, 5);
    const b = -(r1 + r2), c = r1 * r2;
    return one(R`For which values of $r$ is $y = e^{rt}$ a solution of $${deL([1, b, c])} = 0$?`,
        [num('r1', 'r (one value)', r1, { grp: 'r', gtype: 'set' }), num('r2', 'r (other value)', r2, { grp: 'r', gtype: 'set' })],
        [R`Substitute: $y' = re^{rt}$, $y'' = r^2e^{rt}$.`, R`Divide by $e^{rt}$, which is never zero, and solve the quadratic in $r$.`],
        [R`$(${dePoly([1, b, c])})e^{rt} = 0$`, R`$${dePoly([1, b, c])} = ${deFac([r1, r2])} = 0$`, R`$r = ${r1}$ or $r = ${r2}$`], R`$r = ${r1}, ${r2}$`);
});
Q('de', 1, 'deIntegrate', 'Solving y\' = f(x) by integration', () => {
    const a = riNZ(-4, 4), n = ri(1, 3), b = riNZ(-3, 3), k = pickRand([1, 2, 3, -1, -2]), y0 = ri(-5, 5);
    const ans = `${a}/${n + 1}*x^${n + 1}+(${b})/(${k})*(exp(${k}*x)-1)+(${y0})`;
    return one(R`Solve $y' = ${lin([[a, `x^${n}`]])} ${b < 0 ? '-' : '+'} ${Math.abs(b) === 1 ? '' : Math.abs(b)}${deX(k, 'x')}$ with $y(0) = ${y0}$.`.replace('x^1', 'x'),
        [exprIn('y', 'y(x)', ans, ['x']), num('y1', 'y(1)', a / (n + 1) + b / k * (Math.exp(k) - 1) + y0)],
        ['Integrate both sides, then use y(0) to fix the constant.', R`$\int e^{kx}\,dx = \frac{1}{k}e^{kx}$`],
        [R`$y = ${fr(a, n + 1)}x^{${n + 1}} + ${fr(b, k)}${deX(k, 'x')} + C$`, R`$y(0) = ${fr(b, k)} + C = ${y0} \Rightarrow C = ${y0} ${b * k > 0 ? '-' : '+'} ${fr(Math.abs(b), Math.abs(k))}$`, R`$y(1) \approx ${sig(a / (n + 1) + b / k * (Math.exp(k) - 1) + y0, 5)}$`],
        R`$y = ${fr(a, n + 1)}x^{${n + 1}} + ${fr(b, k)}\left(${deX(k, 'x')} - 1\right) ${sgn(y0)}$`, { y1: `${a}/${n + 1}+(${b})/(${k})*(exp(${k})-1)+(${y0})` });
});
Q('de', 1, 'dePicard', 'Existence and uniqueness (Picard)', () => {
    const c = ri(-3, 3), t = ri(0, 4);
    const cases = [
        [R`y' = ${c === 0 ? '' : `${c} + `}\sqrt[3]{y}`, R`(0, 0)`, 1, R`$\frac{\partial f}{\partial y} = \frac{1}{3}y^{-2/3}$ is not continuous at $y = 0$, so the theorem does not apply (and in fact uniqueness fails for $y' = \sqrt[3]{y}$).`],
        [R`y' = x y^2 ${sgn(c)}\sin x`, R`(1, ${ri(-3, 3)})`, 0, R`$f$ and $\frac{\partial f}{\partial y} = 2xy$ are continuous everywhere.`],
        [R`y' = \sqrt{y ${sgn(-c - 2)}}`, R`(0, ${c + 2})`, 1, R`$\frac{\partial f}{\partial y} = \frac{1}{2\sqrt{y ${sgn(-c - 2)}}}$ blows up at $y = ${c + 2}$.`],
        [R`y' = \dfrac{y}{x ${sgn(-c)}}`, R`(${c}, 1)`, 1, R`$f$ is not even defined at $x = ${c}$.`],
        [R`y' = \dfrac{y}{x ${sgn(-c)}}`, R`(${c + 2}, 1)`, 0, R`$f$ and $\frac{\partial f}{\partial y} = \frac{1}{x ${sgn(-c)}}$ are continuous near $x = ${c + 2}$.`]][t];
    return one(R`Does Picard's theorem guarantee a unique solution of $${cases[0]}$ through the point $${cases[1]}$?`.replace('$+ ', '$').replace('0 + ', ''),
        [choice('a', 'guaranteed?', ['Yes', 'No (the theorem does not apply)'], cases[2])],
        [R`Picard: if $f(x,y)$ and $\frac{\partial f}{\partial y}$ are continuous near $(x_0, y_0)$, a unique solution exists on some interval around $x_0$.`],
        [cases[3]], cases[2] ? 'No, the hypotheses fail at that point' : 'Yes');
});

/* ---- Unit 2: first-order methods ---- */
Q('de', 2, 'deSepExp', 'Separable: y\' = k xⁿ y', () => {
    const k = riNZ(-3, 3), n = ri(0, 2), y0 = riNZ(-5, 5);
    const xn = n === 0 ? '' : n === 1 ? 'x' : 'x^2';
    const co = deC(k, xn || ' ').trim();
    return one(R`Solve $y' = ${co}${co && co !== '-' ? '\\,' : ''}y$ with $y(0) = ${y0}$.`,
        [exprIn('y', 'y(x)', `${y0}*exp(${k}*x^${n + 1}/${n + 1})`, ['x'])],
        [R`Separate: $\frac{dy}{y} = ${deC(k, xn || ' ')}\,dx$.`, 'Integrate, exponentiate, then apply the initial condition.'],
        [R`$\ln|y| = ${fr(k, n + 1)}x^{${n + 1}} + C$`, R`$y = De^{${fr(k, n + 1)}x^{${n + 1}}}$`, R`$y(0) = D = ${y0}$`], R`$y = ${y0}e^{${fr(k, n + 1)}x^{${n + 1}}}$`);
});
Q('de', 2, 'deSepBlow', 'Separable: y\' = c y² and blow-up', () => {
    const c = pickRand([1, 2, 3]), y0 = pickRand([1, 2, 3, 4]), T = 1 / (c * y0);
    return one(R`Solve $y' = ${c === 1 ? '' : c}y^2$, $y(0) = ${y0}$. When does the solution blow up?`,
        [exprIn('y', 'y(t)', `${y0}/(1-${c * y0}*t)`, ['t']), num('T', 'blow-up time t =', T)],
        [R`Separate: $y^{-2}\,dy = ${c === 1 ? '' : c}\,dt$.`, 'The solution exists only until the denominator reaches zero.'],
        [R`$-\frac{1}{y} = ${c === 1 ? '' : c}t + C$, and $C = -${fr(1, y0)}$`, R`$y = \dfrac{1}{${fr(1, y0)} - ${c === 1 ? '' : c}t} = \dfrac{${y0}}{1 - ${c * y0}t}$`, R`Blows up at $t = ${fr(1, c * y0)}$`], R`$y = \frac{${y0}}{1 - ${c * y0}t}$, $t = ${fr(1, c * y0)}$`, { T: `1/${c * y0}` });
});
Q('de', 2, 'deLinConst', 'Linear: y\' + p y = q', () => {
    const p = ri(1, 4), q = riNZ(-8, 8), y0 = ri(-6, 6), E = q / p;
    return one(R`Solve $y' + ${p === 1 ? '' : p}y = ${q}$ with $y(0) = ${y0}$, and give $\lim_{t\to\infty} y(t)$.`,
        [exprIn('y', 'y(t)', `${q}/${p}+(${y0}-${q}/${p})*exp(-${p}*t)`, ['t']), num('L', 'limit', E)],
        [R`Integrating factor $e^{${p}t}$: $(e^{${p}t}y)' = ${q}e^{${p}t}$.`, 'The exponential term dies out as t grows.'],
        [R`$e^{${p}t}y = ${fr(q, p)}e^{${p}t} + C$`, R`$y = ${fr(q, p)} + Ce^{-${p}t}$, $C = ${y0} - ${fr(q, p)} = ${fr(y0 * p - q, p)}$`, R`$y \to ${fr(q, p)}$`],
        R`$y = ${fr(q, p)}${y0 * p === q ? '' : ` ${(y0 * p - q) < 0 ? '-' : '+'} ${fr(Math.abs(y0 * p - q), p)}e^{-${p}t}`}$; limit $${fr(q, p)}$`, { L: `${q}/${p}` });
});
Q('de', 2, 'deLinX', 'Linear with an integrating factor xᵃ', () => {
    const a = ri(1, 3), m = ri(0, 2), b = riNZ(-4, 4), y0 = ri(-4, 4), d = m + a + 1, C = y0 - b / d;
    const xm = m === 0 ? '' : m === 1 ? 'x' : `x^{${m}}`;
    return one(R`Solve $y' + \dfrac{${a}}{x}y = ${m === 0 ? b : deC(b, xm)}$ for $x > 0$, with $y(1) = ${y0}$.`,
        [exprIn('y', 'y(x)', `${b}/${d}*x^${m + 1}+(${y0}-(${b})/${d})*x^(-${a})`, ['x'])],
        [R`$\mu = e^{\int ${a}/x\,dx} = x^{${a}}$.`, R`Then $(x^{${a}}y)' = ${deC(b, `x^{${m + a}}`)}$.`],
        [R`$x^{${a}}y = ${fr(b, d)}x^{${d}} + C$`, R`$y = ${fr(b, d)}x^{${m + 1}} + Cx^{-${a}}$`, R`$y(1) = ${fr(b, d)} + C = ${y0} \Rightarrow C = ${fr(y0 * d - b, d)}$`],
        R`$y = ${fr(b, d)}x^{${m + 1}}${y0 * d === b ? '' : ` ${C < 0 ? '-' : '+'} ${fr(Math.abs(y0 * d - b), d)}x^{-${a}}`}$`);
});
Q('de', 2, 'deExact', 'Exact equations', () => {
    const a = riNZ(-3, 3), b = riNZ(-2, 2), c = ri(-5, 5), d = riNZ(-4, 4);
    const M = lin([[2 * a, 'xy'], [d, 'y'], [c, '']]), N = lin([[a, 'x^2'], [3 * b, 'y^2'], [d, 'x']]);
    return one(R`Check that $\left(${M}\right)dx + \left(${N}\right)dy = 0$ is exact, then find a potential $F(x,y)$, so the solutions are $F(x,y) = C$.`,
        [num('My', 'M_y at (1, 1)', 2 * a + d), exprIn('F', 'F(x, y)', `${a}*x^2*y+${b}*y^3+${c}*x+${d}*x*y`, ['x', 'y'], { upToC: true })],
        ['Exact means M_y = N_x.', R`Integrate $M$ in $x$, then choose the function of $y$ so that $F_y = N$.`],
        [R`$M_y = ${lin([[2 * a, 'x'], [d, '']])} = N_x$, so the equation is exact.`, R`$F = \int M\,dx = ${lin([[a, 'x^2y'], [d, 'xy'], [c, 'x']])} + g(y)$`, R`$F_y = ${lin([[a, 'x^2'], [d, 'x']])} + g'(y) = N \Rightarrow g'(y) = ${3 * b}y^2$, $g = ${deC(b, 'y^3')}$`],
        R`$F = ${lin([[a, 'x^2y'], [b, 'y^3'], [c, 'x'], [d, 'xy']])}$`, { My: String(2 * a + d) });
});
Q('de', 2, 'deBernoulli', 'Bernoulli equations', () => {
    const a = ri(2, 4), b = ri(1, a - 1);
    return one(R`Solve the Bernoulli equation $y' + ${a}y = ${b === 1 ? '' : b}y^2$ with $y(0) = 1$.`,
        [exprIn('y', 'y(t)', `1/(${b}/${a}+(1-${b}/${a})*exp(${a}*t))`, ['t'])],
        [R`Let $v = y^{1-2} = 1/y$, so $v' = -y'/y^2$.`, R`Divide the equation by $y^2$: you get a linear equation in $v$.`],
        [R`$v' - ${a}v = -${b}$, $v(0) = 1$`, R`$v = ${fr(b, a)} + \left(1 - ${fr(b, a)}\right)e^{${a}t} = ${fr(b, a)} + ${fr(a - b, a)}e^{${a}t}$`, R`$y = 1/v$`],
        R`$y = \dfrac{1}{${fr(b, a)} + ${fr(a - b, a)}e^{${a}t}} = \dfrac{${a}}{${b} + ${a - b === 1 ? '' : a - b}e^{${a}t}}$`);
});

/* ---- Unit 3: autonomous equations, numerics, models ---- */
Q('de', 3, 'dePhaseLine', 'Equilibria and the phase line', () => {
    const p = ri(-4, 2), q = p + ri(1, 4), k = pickRand([1, -1, 2, -2]), st = k > 0 ? 0 : 1, y0 = (p + q) / 2;
    return one(R`For $y' = ${k === 1 ? '' : k === -1 ? '-' : k}(y ${sgn(-p)})(y ${sgn(-q)})$, find the equilibria, say which is stable, and find $\lim_{t\to\infty}y(t)$ when $y(0) = ${y0}$.`.replace('(y + 0)', 'y').replace('(y - 0)', 'y'),
        [num('e1', 'equilibrium', p, { grp: 'e', gtype: 'set' }), num('e2', 'equilibrium', q, { grp: 'e', gtype: 'set' }), choice('s', 'stable one', [`y = ${p}`, `y = ${q}`], st), num('L', 'limit', st ? q : p)],
        ['Equilibria are the zeros of the right side.', R`Stable where $f'(y^*) < 0$: arrows on the phase line point toward it.`],
        [`f(y) = 0 at y = ${p} and y = ${q}.`, `Between them (y − ${p})(y − ${q}) < 0, so y′ ${k > 0 ? '< 0 and y decreases' : '> 0 and y increases'} there.`, `y = ${st ? q : p} is stable; a solution starting at ${y0} tends to ${st ? q : p}.`], `Equilibria ${p}, ${q}; stable y = ${st ? q : p}; limit ${st ? q : p}`);
});
Q('de', 3, 'deEuler', 'Euler\'s method', () => {
    const a = riNZ(-2, 2), b = riNZ(-2, 2), y0 = ri(-2, 3), h = pickRand([0.1, 0.2, 0.25, 0.5]), n = ri(2, 3);
    let t = 0, y = y0; const steps = [];
    for (let i = 0; i < n; i++) { const s = a * t + b * y; const yn = y + h * s; steps.push(R`$y_{${i + 1}} = ${sig(y, 6)} + ${h}(${sig(s, 6)}) = ${sig(yn, 6)}$`); y = yn; t = +(t + h).toFixed(10); }
    return one(R`Use Euler's method with $h = ${h}$ to approximate $y(${sig(n * h, 4)})$ for $y' = ${lin([[a, 't'], [b, 'y']])}$, $y(0) = ${y0}$.`,
        [num('y', `y(${sig(n * h, 4)}) ≈`, y)], [R`$y_{k+1} = y_k + h\,f(t_k, y_k)$`, `Take ${n} steps.`], steps, `≈ ${sig(y, 6)}`);
});
Q('de', 3, 'deMixing', 'Mixing problems', () => {
    const V = pickRand([50, 100, 200, 400]), r = pickRand([2, 4, 5, 10]), c = pickRand([0, 0.5, 1, 2, 3]), x0 = pickRand([0, 10, 20, 50]), T = pickRand([10, 15, 20, 30, 60]);
    if (c * V === x0) return CMG.deMixing.make();
    const xT = c * V + (x0 - c * V) * Math.exp(-r * T / V);
    return one(R`A tank holds ${V} L of brine containing ${x0} g of salt. Brine with ${c} g/L flows in at ${r} L/min and the well-mixed solution flows out at the same rate. How much salt is in the tank after ${T} min, and in the long run?`,
        [num('x', 'salt at t = ' + T + ' (g)', xT), num('L', 'long-run amount (g)', c * V)],
        [R`Rate in minus rate out: $x' = ${r}(${c}) - \frac{${r}}{${V}}x$.`, R`Linear equation; the equilibrium is $cV$.`],
        [R`$x' + ${fr(r, V)}x = ${sig(r * c, 6)}$`, R`$x = ${sig(c * V, 6)} + (${x0} - ${sig(c * V, 6)})e^{-${fr(r, V)}t}$`, R`$x(${T}) \approx ${sig(xT, 5)}$ g`, R`As $t\to\infty$, $x \to ${sig(c * V, 6)}$ g`], R`$\approx ${sig(xT, 5)}$ g; $${sig(c * V, 6)}$ g`, { L: String(c * V) });
});
Q('de', 3, 'deCooling', 'Newton\'s law of cooling', () => {
    const A = pickRand([20, 22, 25]), T0 = pickRand([90, 95, 100, 80]), t1 = pickRand([5, 10]), T1 = T0 - ri(10, 25), T2 = A + ri(10, Math.max(11, T1 - A - 10));
    const k = -Math.log((T1 - A) / (T0 - A)) / t1, t2 = -Math.log((T2 - A) / (T0 - A)) / k;
    return one(R`Coffee at ${T0}°C sits in a ${A}°C room. After ${t1} min it is ${T1}°C. Find the cooling constant $k$ in $T' = -k(T - ${A})$ and the time at which the coffee reaches ${T2}°C.`,
        [num('k', 'k (per min)', k, { tol: 2e-4 }), num('t', 'time (min)', t2, { tol: 0.05 })],
        [R`$T = ${A} + (${T0} - ${A})e^{-kt}$`, 'Use the second reading to find k, then solve for the time.'],
        [R`$${T1 - A} = ${T0 - A}e^{-${t1}k} \Rightarrow k = -\frac{1}{${t1}}\ln\frac{${T1 - A}}{${T0 - A}} \approx ${sig(k, 4)}$`, R`$${T2 - A} = ${T0 - A}e^{-kt} \Rightarrow t = -\frac{1}{k}\ln\frac{${T2 - A}}{${T0 - A}} \approx ${sig(t2, 4)}$ min`], R`$k \approx ${sig(k, 4)}$, $t \approx ${sig(t2, 4)}$ min`,
        { k: `-ln(${T1 - A}/${T0 - A})/${t1}` });
});
Q('de', 3, 'deLogistic', 'Logistic growth', () => {
    const K = pickRand([100, 500, 1000, 2000]), P0 = K / pickRand([4, 5, 10, 20]), k = pickRand([0.1, 0.2, 0.3, 0.5]), t = pickRand([5, 10, 15, 20]);
    const P = K / (1 + (K - P0) / P0 * Math.exp(-k * t));
    return one(R`A population follows $P' = ${k}P\left(1 - \frac{P}{${K}}\right)$ with $P(0) = ${P0}$. Find $P(${t})$ and the time when $P = ${K / 2}$.`,
        [num('P', `P(${t})`, P, { tol: 0.5 }), num('th', 'time to reach K/2', Math.log((K - P0) / P0) / k, { tol: 0.02 })],
        [R`$P(t) = \dfrac{K}{1 + Ae^{-kt}}$ with $A = \frac{K - P_0}{P_0}$.`, R`$P = K/2$ when $Ae^{-kt} = 1$.`],
        [R`$A = \frac{${K} - ${P0}}{${P0}} = ${sig((K - P0) / P0, 5)}$`, R`$P(${t}) = \frac{${K}}{1 + ${sig((K - P0) / P0, 5)}e^{-${sig(k * t, 4)}}} \approx ${sig(P, 5)}$`, R`$t = \frac{\ln A}{k} \approx ${sig(Math.log((K - P0) / P0) / k, 5)}$`], R`$\approx ${sig(P, 5)}$; $t \approx ${sig(Math.log((K - P0) / P0) / k, 5)}$`);
});

/* ---- Unit 4: second-order linear ---- */
Q('de', 4, 'deDistinct', 'Distinct real roots: an initial value problem', () => {
    let r1 = ri(-4, 3), r2 = ri(-4, 3); while (r2 === r1) r2 = ri(-4, 3);
    const C1 = riNZ(-3, 3), C2 = riNZ(-3, 3), a = C1 + C2, b = r1 * C1 + r2 * C2, B = -(r1 + r2), Cc = r1 * r2;
    const ex = (C, r) => r === 0 ? String(C) : deC(C, deX(r));
    return one(R`Solve $${deL([1, B, Cc])} = 0$, $y(0) = ${a}$, $y'(0) = ${b}$.`,
        [exprIn('y', 'y(t)', `${C1}*exp(${r1}*t)+(${C2})*exp(${r2}*t)`, ['t'])],
        ['Characteristic equation, then fit both constants.', R`$y = C_1e^{r_1t} + C_2e^{r_2t}$`],
        [R`$${dePoly([1, B, Cc])} = 0 \Rightarrow r = ${r1}, ${r2}$`, R`$C_1 + C_2 = ${a}$ and $${lin([[r1, 'C_1'], [r2, 'C_2']])} = ${b}$`, R`$C_1 = ${C1}$, $C_2 = ${C2}$`],
        R`$y = ${ex(C1, r1)} ${C2 < 0 ? '-' : '+'} ${ex(Math.abs(C2), r2)}$`);
});
Q('de', 4, 'deComplex', 'Complex roots: an initial value problem', () => {
    const al = ri(-2, 1), be = ri(1, 3), A = ri(-3, 3), Bc = riNZ(-3, 3), a = A, b = al * A + be * Bc, B = -2 * al, Cc = al * al + be * be;
    const ex = al === 0 ? '' : `e^{${al === -1 ? '-' : al === 1 ? '' : al}t}`, bt = be === 1 ? 't' : `${be}t`;
    return one(R`Solve $${deL([1, B, Cc])} = 0$, $y(0) = ${a}$, $y'(0) = ${b}$.`,
        [exprIn('y', 'y(t)', `exp(${al}*t)*(${A}*cos(${be}*t)+(${Bc})*sin(${be}*t))`, ['t'])],
        [R`Roots $\alpha \pm \beta i$ give $y = e^{\alpha t}(A\cos\beta t + B\sin\beta t)$.`, R`$y(0) = A$ and $y'(0) = \alpha A + \beta B$.`],
        [R`$${dePoly([1, B, Cc])} = 0 \Rightarrow r = ${al} \pm ${be === 1 ? '' : be}i$`, R`$A = ${A}$, $${al === 0 ? '' : `${al}(${A}) + `}${be}B = ${b} \Rightarrow B = ${Bc}$`],
        R`$y = ${ex}\left(${lin([[A, `\\cos ${bt}`], [Bc, `\\sin ${bt}`]])}\right)$`);
});
Q('de', 4, 'deRepeated', 'Repeated root: an initial value problem', () => {
    const r = riNZ(-3, 3), A = ri(-4, 4), Bc = riNZ(-4, 4), a = A, b = r * A + Bc;
    return one(R`Solve $${deL([1, -2 * r, r * r])} = 0$, $y(0) = ${a}$, $y'(0) = ${b}$.`,
        [exprIn('y', 'y(t)', `(${A}+(${Bc})*t)*exp(${r}*t)`, ['t'])],
        [R`A double root $r$ gives $y = (A + Bt)e^{rt}$.`, R`$y'(0) = rA + B$.`],
        [R`$(r ${sgn(-r)})^2 = 0 \Rightarrow r = ${r}$ (double)`, R`$A = ${A}$, $B = ${b} - (${r})(${A}) = ${Bc}$`], R`$y = (${lin([[A, ''], [Bc, 't']])})${deX(r)}$`);
});
Q('de', 4, 'deWronskian', 'The Wronskian', () => {
    const t = ri(0, 2);
    if (t === 0) { let r1 = ri(-3, 3), r2 = ri(-3, 3); while (r2 === r1) r2 = ri(-3, 3);
        return one(R`Compute the Wronskian $W(${deX(r1) || '1'}, ${deX(r2) || '1'})$. Are the functions linearly independent?`,
            [exprIn('W', 'W(t)', `${r2 - r1}*exp(${r1 + r2}*t)`, ['t']), choice('i', 'independent?', ['Yes', 'No'], 0)],
            [R`$W(y_1, y_2) = y_1y_2' - y_1'y_2$`], [R`$W = ${deX(r1) || '1'}\cdot ${r2}${deX(r2)} - ${r1}${deX(r1)}\cdot ${deX(r2) || '1'} = ${deC(r2 - r1, deX(r1 + r2))}$`, 'W is never zero, so they are independent.'], R`$W = ${deC(r2 - r1, deX(r1 + r2) || ' ')}$; independent`); }
    if (t === 1) { const m = ri(1, 3), n = m + ri(1, 3);
        return one(R`Compute the Wronskian $W(t^{${m}}, t^{${n}})$ for $t > 0$.`, [exprIn('W', 'W(t)', `${n - m}*t^${m + n - 1}`, ['t'])],
            [R`$W = y_1y_2' - y_1'y_2$`], [R`$t^{${m}}\cdot ${n}t^{${n - 1}} - ${m}t^{${m - 1}}\cdot t^{${n}} = ${n - m}t^{${m + n - 1}}$`], R`$W = ${n - m}t^{${m + n - 1}}$`); }
    const al = riNZ(-2, 2), be = ri(1, 4);
    return one(R`Compute the Wronskian $W(e^{${al}t}\cos ${be}t,\; e^{${al}t}\sin ${be}t)$.`, [exprIn('W', 'W(t)', `${be}*exp(${2 * al}*t)`, ['t'])],
        [R`Expand $y_1y_2' - y_1'y_2$; the $\alpha$ terms cancel and $\cos^2 + \sin^2 = 1$.`], [R`$W = ${be}e^{${2 * al}t}(\cos^2 ${be}t + \sin^2 ${be}t) = ${be}e^{${2 * al}t}$`], R`$W = ${be}e^{${2 * al}t}$`);
});
Q('de', 4, 'deCubic', 'Third-order constant-coefficient equations', () => {
    const rs = shuffle([-3, -2, -1, 1, 2, 3, 0]).slice(0, 3), [r1, r2, r3] = rs;
    const a = -(r1 + r2 + r3), b = r1 * r2 + r1 * r3 + r2 * r3, c = -r1 * r2 * r3;
    return one(R`Find the roots of the characteristic equation of $${deL([1, a, b, c])} = 0$ and write the general solution.`,
        [0, 1, 2].map(i => num('r' + i, 'root', rs[i], { grp: 'r', gtype: 'set' })),
        [R`$${dePoly([1, a, b, c])} = 0$`, 'Try integer divisors of the constant term, then factor.'],
        [R`$${dePoly([1, a, b, c])} = ${deFac(rs)}$`, R`$y = C_1${deX(r1)} + C_2${deX(r2)} + C_3${deX(r3)}$`], R`$r = ${rs.join(', ')}$`);
});

/* ---- Unit 5: vibrations, nonhomogeneous ---- */
Q('de', 5, 'deDamping', 'Damped vibrations', () => {
    const m = pickRand([1, 2, 4]), k = m * pickRand([1, 4, 9, 16, 25]), w0 = Math.sqrt(k / m), cc = 2 * Math.sqrt(m * k), t = ri(0, 2);
    const c = t === 0 ? Math.max(1, Math.round(cc * pickRand([0.2, 0.4, 0.6]))) : t === 1 ? cc : Math.round(cc * pickRand([1.5, 2, 3]));
    const ty = c * c < 4 * m * k ? 0 : c * c === 4 * m * k ? 1 : 2, w1 = ty === 0 ? Math.sqrt(4 * m * k - c * c) / (2 * m) : 0;
    const ins = [num('w0', 'ω₀ (natural angular frequency)', w0), choice('t', 'damping', ['Underdamped', 'Critically damped', 'Overdamped'], ty)];
    if (ty === 0) ins.push(num('w1', 'ω₁ (quasi-frequency)', w1));
    return one(R`A mass-spring system has $m = ${m}$, $c = ${c}$, $k = ${k}$: $${deL([m, c, k], 'x')} = 0$. Find $\omega_0$ and classify the damping${ty === 0 ? R`, then find the quasi-frequency $\omega_1$` : ''}.`, ins,
        [R`$\omega_0 = \sqrt{k/m}$`, R`Compare $c^2$ with $4mk$.`, R`$\omega_1 = \frac{\sqrt{4mk - c^2}}{2m}$`],
        [R`$\omega_0 = \sqrt{${k}/${m}} = ${sig(w0, 5)}$`, R`$c^2 = ${c * c}$, $4mk = ${4 * m * k}$: ${['underdamped', 'critically damped', 'overdamped'][ty]}`].concat(ty === 0 ? [R`$\omega_1 = \frac{\sqrt{${4 * m * k - c * c}}}{${2 * m}} \approx ${sig(w1, 5)}$`] : []),
        `${['Underdamped', 'Critically damped', 'Overdamped'][ty]}, ω₀ = ${sig(w0, 5)}`);
});
Q('de', 5, 'deUCExp', 'Undetermined coefficients: exponential forcing', () => {
    let r1 = ri(-3, 3), r2 = ri(-3, 3); while (r2 === r1) r2 = ri(-3, 3);
    const B = -(r1 + r2), Cc = r1 * r2, A = riNZ(-6, 6), res = Math.random() < 0.3;
    let k = res ? r1 : ri(-3, 3); while (!res && (k === r1 || k === r2 || k === 0)) k = ri(-3, 3);
    const P = k * k + B * k + Cc, D = 2 * k + B;
    const eq = R`$${deL([1, B, Cc])} = ${deT(A, k)}$`;
    if (!res) return one(R`Find a particular solution of ${eq}.`, [exprIn('y', 'y_p(t)', `${A}/(${P})*exp(${k}*t)`, ['t'])],
        [R`Try $y_p = A${deX(k)}$; check that $${k}$ is not a characteristic root.`], [R`Substituting gives $(${k * k} ${sgn(B * k)} ${sgn(Cc)})A = ${A}$, so $A = ${fr(A, P)}$`], R`$y_p = ${fr(A, P)}${deX(k)}$`);
    return one(R`Find a particular solution of ${eq}. (Watch out: the forcing matches a homogeneous solution.)`, [exprIn('y', 'y_p(t)', `${A}/(${D})*t*exp(${k}*t)`, ['t'])],
        [R`$${k}$ is a root of $${dePoly([1, B, Cc])}$, so multiply the guess by $t$: $y_p = At${deX(k)}$.`, R`For a simple root, $A(2k + b) = $ forcing coefficient.`],
        [R`The characteristic roots are $${r1}, ${r2}$`, R`$y_p = At${deX(k)}$: substituting leaves $A(2(${k}) ${sgn(B)}) = ${A}$`, R`$A = ${fr(A, D)}$`], R`$y_p = ${fr(A, D)}t${deX(k)}$`);
});
Q('de', 5, 'deUCPoly', 'Undetermined coefficients: polynomial forcing', () => {
    const B = ri(-4, 4), Cc = riNZ(-4, 4), p = riNZ(-6, 6), q = ri(-6, 6), An = p, Ad = Cc;
    const Bn = q * Cc - B * p, Bd = Cc * Cc;
    return one(R`Find a particular solution of $${deL([1, B, Cc])} = ${lin([[p, 't'], [q, '']])}$.`,
        [exprIn('y', 'y_p(t)', `${p}/(${Cc})*t+(${Bn})/(${Bd})`, ['t'])],
        [R`Try $y_p = At + B$, so $y_p' = A$ and $y_p'' = 0$.`, 'Match the t-coefficient and the constant.'],
        [R`$${B ? deC(B, 'A') + ' + ' : ''}${Cc}(At + B) = ${lin([[p, 't'], [q, '']])}$`, R`$${Cc}A = ${p} \Rightarrow A = ${fr(An, Ad)}$`, R`$${lin([[B, 'A'], [Cc, 'B']])} = ${q} \Rightarrow B = ${fr(Bn, Bd)}$`], R`$y_p = ${fr(An, Ad)}t${Bn === 0 ? '' : ` ${Bn < 0 ? '-' : '+'} ${fr(Math.abs(Bn), Bd)}`}$`);
});
Q('de', 5, 'deUCTrig', 'Undetermined coefficients: cosine forcing', () => {
    const B = ri(0, 4), Cc = ri(1, 9), w = ri(1, 3), F = riNZ(-10, 10);
    if (B === 0 && Cc === w * w) return CMG.deUCTrig.make();
    const a = Cc - w * w, D = a * a + B * B * w * w, An = F * a, Bn = F * B * w;
    return one(R`Find a particular solution of $${deL([1, B, Cc])} = ${deC(F, R`\cos ${w === 1 ? '' : w}t`)}$.`,
        [exprIn('y', 'y_p(t)', `(${An})/(${D})*cos(${w}*t)+(${Bn})/(${D})*sin(${w}*t)`, ['t'])],
        [R`Try $y_p = A\cos ${w}t + B\sin ${w}t$.`, 'Match the cosine and sine coefficients: two linear equations.'],
        [R`cos: $(${Cc} - ${w * w})A + ${B * w}B = ${F}$`, R`sin: $-${B * w}A + (${Cc} - ${w * w})B = 0$`, R`$A = ${fr(An, D)}$, $B = ${fr(Bn, D)}$`], R`$y_p = ${[An ? `${fr(An, D)}\\cos ${w}t` : '', Bn ? `${fr(Bn, D)}\\sin ${w}t` : ''].filter(Boolean).join(' + ')}$`);
});
Q('de', 5, 'deVarParam', 'Variation of parameters', () => {
    const r = ri(-2, 2), v = ri(0, 1), ex = deX(r) || '1', exP = `exp(${r}*t)`;
    const f = v === 0 ? R`\dfrac{${ex}}{t}` : R`\dfrac{${ex}}{t^2}`;
    const u1 = v === 0 ? '-t' : '-ln(t)', u2 = v === 0 ? 'ln(t)' : '-1/t';
    return one(R`For $t > 0$, solve $${deL([1, -2 * r, r * r])} = ${f}$ by variation of parameters with $y_1 = ${ex}$, $y_2 = t${ex === '1' ? '' : ex}$. Find $W$, $u_1$ and $u_2$ (any constants of integration are fine).`.replace(' + 0y\'', '').replace(' + 0y', ''),
        [exprIn('W', 'W(t)', `exp(${2 * r}*t)`, ['t']), exprIn('u1', 'u₁(t)', u1, ['t'], { upToC: true }), exprIn('u2', 'u₂(t)', u2, ['t'], { upToC: true })],
        [R`$W = y_1y_2' - y_1'y_2$`, R`$u_1' = -\frac{y_2 f}{W}$, $u_2' = \frac{y_1 f}{W}$`],
        [R`$W = ${deX(2 * r) || '1'}$`, v === 0 ? R`$u_1' = -1 \Rightarrow u_1 = -t$; $u_2' = \frac1t \Rightarrow u_2 = \ln t$` : R`$u_1' = -\frac1t \Rightarrow u_1 = -\ln t$; $u_2' = \frac{1}{t^2} \Rightarrow u_2 = -\frac1t$`,
            v === 0 ? R`$y_p = -t${ex === '1' ? '' : ex} + t\ln t\,${ex === '1' ? '' : ex}$; drop $-t${ex === '1' ? '' : ex}$ (homogeneous): $y_p = t\ln t\,${ex === '1' ? '' : ex}$` : R`$y_p = -\ln t\,${ex === '1' ? '' : ex} - ${ex}$; drop the homogeneous $-${ex}$: $y_p = -${ex === '1' ? '' : ex}\ln t$`],
        v === 0 ? R`$y_p = t\ln t\,${ex === '1' ? '' : ex}$` : R`$y_p = -${ex === '1' ? '' : ex}\ln t$`);
});
Q('de', 5, 'deResonance', 'Forced undamped oscillations', () => {
    const m = pickRand([1, 2]), w0 = ri(2, 6), k = m * w0 * w0, F0 = pickRand([2, 4, 6, 10, 12]); let w = ri(1, 7); while (w === w0) w = ri(1, 7);
    const C = F0 / (m * (w0 * w0 - w * w));
    return one(R`For $${m === 1 ? '' : m}x'' + ${k}x = ${F0}\cos ${w}t$: find the natural frequency $\omega_0$, the amplitude coefficient $C$ of the particular solution $x_p = C\cos ${w}t$, and the forcing frequency that would cause resonance.`,
        [num('w0', 'ω₀', w0), num('C', 'C', C), num('wr', 'resonant ω', w0)],
        [R`$\omega_0 = \sqrt{k/m}$`, R`$C = \dfrac{F_0}{m(\omega_0^2 - \omega^2)}$`],
        [R`$\omega_0 = \sqrt{${k}/${m}} = ${w0}$`, R`$C = \frac{${F0}}{${m}(${w0 * w0} - ${w * w})} = ${fr(F0, m * (w0 * w0 - w * w))}$`, R`Resonance when $\omega = \omega_0 = ${w0}$`], R`$\omega_0 = ${w0}$, $C = ${fr(F0, m * (w0 * w0 - w * w))}$, resonance at $${w0}$`, { C: `${F0}/(${m * (w0 * w0 - w * w)})` });
});

/* ---- Unit 6: linear systems ---- */
const deEig = () => { // integer A = P D P⁻¹ with det P = 1
    let p, q, l1, l2; do { p = ri(-2, 2); q = ri(-2, 2); l1 = ri(-4, 4); l2 = ri(-4, 4); } while (l1 === l2 || (p === 0 && q === 0));
    const P = [[1, p], [q, 1 + p * q]], Pi = [[1 + p * q, -p], [-q, 1]];
    const PD = [[P[0][0] * l1, P[0][1] * l2], [P[1][0] * l1, P[1][1] * l2]];
    const A = [[PD[0][0] * Pi[0][0] + PD[0][1] * Pi[1][0], PD[0][0] * Pi[0][1] + PD[0][1] * Pi[1][1]], [PD[1][0] * Pi[0][0] + PD[1][1] * Pi[1][0], PD[1][0] * Pi[0][1] + PD[1][1] * Pi[1][1]]];
    return { A, P, Pi, l1, l2, v1: [1, q], v2: [p, 1 + p * q] };
};
Q('de', 6, 'deEigen', 'Eigenvalues and eigenvectors of a 2×2 matrix', () => {
    const E = deEig(), T = E.A[0][0] + E.A[1][1], D = E.A[0][0] * E.A[1][1] - E.A[0][1] * E.A[1][0];
    return one(R`Find the eigenvalues of $A = ${deM(E.A)}$ and an eigenvector for $\lambda = ${E.l1}$.`,
        [num('l1', 'λ (one)', E.l1, { grp: 'l', gtype: 'set' }), num('l2', 'λ (other)', E.l2, { grp: 'l', gtype: 'set' }), num('v1', 'eigenvector x', E.v1[0], { grp: 'v', gtype: 'par' }), num('v2', 'eigenvector y', E.v1[1], { grp: 'v', gtype: 'par' })],
        [R`$\det(A - \lambda I) = \lambda^2 - (\text{tr}A)\lambda + \det A$`, R`Solve $(A - \lambda I)\vec v = \vec 0$; any nonzero multiple works.`],
        [R`$\lambda^2 ${sgn(-T)}\lambda ${sgn(D)} = 0 \Rightarrow \lambda = ${E.l1}, ${E.l2}$`, R`$A - ${E.l1}I = ${deM([[E.A[0][0] - E.l1, E.A[0][1]], [E.A[1][0], E.A[1][1] - E.l1]])}$`, R`$\vec v = \langle ${E.v1.join(', ')} \rangle$`], R`$\lambda = ${E.l1}, ${E.l2}$; $\vec v_1 = \langle ${E.v1.join(', ')}\rangle$`);
});
Q('de', 6, 'deSysIVP', 'Solving x\' = Ax with an initial condition', () => {
    const E = deEig(), c1 = riNZ(-3, 3), c2 = riNZ(-3, 3), x0 = [c1 * E.v1[0] + c2 * E.v2[0], c1 * E.v1[1] + c2 * E.v2[1]];
    const x1 = `${c1 * E.v1[0]}*exp(${E.l1}*t)+(${c2 * E.v2[0]})*exp(${E.l2}*t)`, x2 = `${c1 * E.v1[1]}*exp(${E.l1}*t)+(${c2 * E.v2[1]})*exp(${E.l2}*t)`;
    const tx = (a, b) => lin([[a, deX(E.l1) || ' '], [b, deX(E.l2) || ' ']]).replace(/ /g, '') || '0';
    return one(R`Solve $\vec x\,' = ${deM(E.A)}\vec x$ with $\vec x(0) = \langle ${x0.join(', ')} \rangle$. The eigenpairs are $${E.l1}, \langle ${E.v1.join(', ')}\rangle$ and $${E.l2}, \langle ${E.v2.join(', ')}\rangle$.`,
        [exprIn('x1', 'x₁(t)', x1, ['t']), exprIn('x2', 'x₂(t)', x2, ['t'])],
        [R`$\vec x = c_1\vec v_1e^{\lambda_1t} + c_2\vec v_2e^{\lambda_2t}$`, R`At $t = 0$: $c_1\vec v_1 + c_2\vec v_2 = \vec x(0)$.`],
        [R`$c_1\langle ${E.v1.join(', ')}\rangle + c_2\langle ${E.v2.join(', ')}\rangle = \langle ${x0.join(', ')}\rangle \Rightarrow c_1 = ${c1}, c_2 = ${c2}$`, R`$x_1 = ${tx(c1 * E.v1[0], c2 * E.v2[0])}$, $x_2 = ${tx(c1 * E.v1[1], c2 * E.v2[1])}$`], R`$x_1 = ${tx(c1 * E.v1[0], c2 * E.v2[0])}$, $x_2 = ${tx(c1 * E.v1[1], c2 * E.v2[1])}$`);
});
Q('de', 6, 'dePortrait', 'Classifying the origin of a linear system', () => {
    let A, T, D, disc; do { A = [[ri(-4, 4), ri(-4, 4)], [ri(-4, 4), ri(-4, 4)]]; if (Math.random() < 0.15) A[1][1] = -A[0][0]; T = A[0][0] + A[1][1]; D = A[0][0] * A[1][1] - A[0][1] * A[1][0]; disc = T * T - 4 * D; } while (D === 0 || disc === 0);
    const c = deClassOf(T, D);
    return one(R`Classify the critical point at the origin of $\vec x\,' = ${deM(A)}\vec x$.`,
        [num('T', 'trace', T), num('D', 'determinant', D), choice('c', 'type', deTypes, c)],
        [R`Use the trace $T$ and determinant $D$: the eigenvalues solve $\lambda^2 - T\lambda + D = 0$.`, R`$D < 0$ saddle; otherwise compare $T^2$ with $4D$ and look at the sign of $T$.`],
        [R`$T = ${T}$, $D = ${D}$, $T^2 - 4D = ${disc}$`, deWhy[c]], deTypes[c]);
});
Q('de', 6, 'deToSystem', 'Writing a second-order equation as a system', () => {
    const b = ri(-5, 5), c = riNZ(-6, 6), C = [[0, 1], [-c, -b]], c2 = deClassOf(-b, c);
    return one(R`Write $${deL([1, b, c])} = 0$ as $\vec x\,' = A\vec x$ with $x_1 = y$, $x_2 = y'$. Enter $A$ and classify the origin.`,
        [num('a11', 'a₁₁', 0), num('a12', 'a₁₂', 1), num('a21', 'a₂₁', -c), num('a22', 'a₂₂', -b), choice('t', 'type', deTypes, c2)],
        [R`$x_1' = x_2$ and $x_2' = y'' = ${lin([[-c, 'x_1'], [-b, 'x_2']])}$.`, 'Then use the trace and determinant.'],
        [R`$A = ${deM(C)}$`, R`trace $${-b}$, det $${c}$`, deWhy[c2]], R`$A = ${deM(C)}$; ${deTypes[c2]}`);
});

/* ---- Unit 7: more on linear systems ---- */
Q('de', 7, 'deModes', 'Normal mode frequencies', () => {
    const m = pickRand([1, 2]), k1 = ri(1, 4) * m, k2 = ri(1, 4) * m;
    return one(R`Two carts of mass $${m}$ are joined to the walls by springs of constant $${k1}$ and to each other by a spring of constant $${k2}$. Find the two natural (normal mode) angular frequencies.`,
        [num('w1', 'ω (one)', Math.sqrt(k1 / m), { grp: 'w', gtype: 'set' }), num('w2', 'ω (other)', Math.sqrt((k1 + 2 * k2) / m), { grp: 'w', gtype: 'set' })],
        [R`$m\vec x\,'' = ${deM([[`-(k_1+k_2)`, 'k_2'], ['k_2', `-(k_1+k_2)`]])}\vec x$`, R`The modes are $x_1 = x_2$ (middle spring idle) and $x_1 = -x_2$.`],
        [R`In phase: $\omega = \sqrt{k_1/m} = \sqrt{${k1 / m}}$`, R`Opposite phase: $\omega = \sqrt{(k_1 + 2k_2)/m} = \sqrt{${(k1 + 2 * k2) / m}}$`], R`$\sqrt{${k1 / m}}$ and $\sqrt{${(k1 + 2 * k2) / m}}$`, { w1: `sqrt(${k1 / m})`, w2: `sqrt(${(k1 + 2 * k2) / m})` });
});
Q('de', 7, 'deDefective', 'A defective (repeated) eigenvalue', () => {
    const a = riNZ(-3, 2), b = riNZ(-3, 3), p = ri(-3, 3), q = riNZ(-3, 3);
    return one(R`Solve $\vec x\,' = ${deM([[a, b], [0, a]])}\vec x$ with $\vec x(0) = \langle ${p}, ${q}\rangle$.`,
        [num('l', 'repeated eigenvalue', a), exprIn('x1', 'x₁(t)', `(${p}+(${b * q})*t)*exp(${a}*t)`, ['t']), exprIn('x2', 'x₂(t)', `${q}*exp(${a}*t)`, ['t'])],
        ['The matrix is triangular: solve the second equation first.', R`Then $x_1' - ${a}x_1 = ${b}x_2$ is a linear first-order equation.`],
        [R`$x_2' = ${a}x_2 \Rightarrow x_2 = ${q}${deX(a)}$`, R`$(e^{${-a}t}x_1)' = ${b * q} \Rightarrow x_1 = (${p} ${sgn(b * q)}t)${deX(a)}$`], R`$x_1 = (${lin([[p, ''], [b * q, 't']])})${deX(a)}$, $x_2 = ${q}${deX(a)}$`);
});
Q('de', 7, 'deMatExp', 'A matrix exponential', () => {
    let a = riNZ(-3, 3), d = riNZ(-3, 3); while (d === a) d = riNZ(-3, 3); const b = riNZ(-4, 4);
    return one(R`Find the entries of $e^{tA}$ for $A = ${deM([[a, b], [0, d]])}$: the top-left entry and the top-right entry.`,
        [exprIn('e11', '(1,1) entry', `exp(${a}*t)`, ['t']), exprIn('e12', '(1,2) entry', `${b}/(${d - a})*(exp(${d}*t)-exp(${a}*t))`, ['t'])],
        [R`Columns of $e^{tA}$ solve $\vec x\,' = A\vec x$ with $\vec x(0) = \vec e_1$ and $\vec e_2$.`, R`Second column: $x_2 = e^{${d}t}$, then solve $x_1' - ${a}x_1 = ${b}e^{${d}t}$ with $x_1(0) = 0$.`],
        [R`First column: $\langle e^{${a}t}, 0\rangle$`, R`$x_1 = \frac{${b}}{${d} - (${a})}\left(e^{${d}t} - e^{${a}t}\right)$`], R`$e^{${a}t}$ and $${fr(b, d - a)}\left(e^{${d}t} - e^{${a}t}\right)$`);
});
Q('de', 7, 'deNonhomSys', 'Constant forcing: the equilibrium solution', () => {
    let A, D; do { A = [[ri(-4, 4), ri(-4, 4)], [ri(-4, 4), ri(-4, 4)]]; D = A[0][0] * A[1][1] - A[0][1] * A[1][0]; } while (D === 0);
    const f = [ri(-6, 6), riNZ(-6, 6)], xp = [-(A[1][1] * f[0] - A[0][1] * f[1]) / D, -(-A[1][0] * f[0] + A[0][0] * f[1]) / D];
    const n1 = -(A[1][1] * f[0] - A[0][1] * f[1]), n2 = -(-A[1][0] * f[0] + A[0][0] * f[1]);
    return one(R`Find the constant particular solution of $\vec x\,' = ${deM(A)}\vec x + \langle ${f.join(', ')}\rangle$.`,
        [num('p1', 'x₁', xp[0]), num('p2', 'x₂', xp[1])],
        [R`A constant solution has $\vec x\,' = \vec 0$, so $A\vec x = -\vec f$.`, R`$\vec x_p = -A^{-1}\vec f$`],
        [R`$\det A = ${D}$, $A^{-1} = \frac{1}{${D}}${deM([[A[1][1], -A[0][1]], [-A[1][0], A[0][0]]])}$`, R`$\vec x_p = \langle ${fr(n1, D)}, ${fr(n2, D)}\rangle$`], R`$\langle ${fr(n1, D)}, ${fr(n2, D)}\rangle$`, { p1: `${n1}/${D}`, p2: `${n2}/${D}` });
});

/* ---- Unit 8: Laplace transform ---- */
Q('de', 8, 'deLapOf', 'Laplace transform of a combination', () => {
    const a = riNZ(-4, 4), n = ri(0, 3), b = riNZ(-4, 4), k = pickRand([-3, -2, -1, 2, 3]), c = riNZ(-4, 4), w = ri(1, 4), cs = ri(0, 1);
    const tn = n === 0 ? '' : n === 1 ? 't' : `t^{${n}}`, fn = cs ? `\\cos ${w === 1 ? '' : w}t` : `\\sin ${w === 1 ? '' : w}t`;
    const ans = `${a}*${fact(n)}/s^${n + 1}+(${b})/(s-(${k}))+(${c})*${cs ? 's' : w}/(s^2+${w * w})`;
    return one(R`Find $\mathcal L\{f\}(s)$ for $f(t) = ${n === 0 ? a : deC(a, tn)} ${b < 0 ? '-' : '+'} ${deC(Math.abs(b), deX(k))} ${c < 0 ? '-' : '+'} ${deC(Math.abs(c), fn)}$.`,
        [exprIn('F', 'F(s)', ans, ['s'])],
        [R`$\mathcal L\{t^n\} = \frac{n!}{s^{n+1}}$, $\mathcal L\{e^{kt}\} = \frac{1}{s-k}$, $\mathcal L\{\sin\omega t\} = \frac{\omega}{s^2+\omega^2}$, $\mathcal L\{\cos\omega t\} = \frac{s}{s^2+\omega^2}$`, 'The transform is linear.'],
        [R`$F(s) = \frac{${a * fact(n)}}{s^{${n + 1}}} + \frac{${b}}{s ${sgn(-k)}} + \frac{${c * (cs ? 1 : w)}${cs ? 's' : ''}}{s^2 + ${w * w}}$`.replace('{1s}', '{s}').replace('{-1s}', '{-s}')], R`$\frac{${a * fact(n)}}{s^{${n + 1}}} + \frac{${b}}{s ${sgn(-k)}} + \frac{${c * (cs ? 1 : w)}${cs ? 's' : ''}}{s^2 + ${w * w}}$`.replace('{1s}', '{s}').replace('{-1s}', '{-s}'));
});
Q('de', 8, 'deLapInv', 'Inverse transform by partial fractions', () => {
    let r1 = ri(-4, 3), r2 = ri(-4, 3); while (r2 === r1) r2 = ri(-4, 3);
    const C1 = riNZ(-4, 4), C2 = riNZ(-4, 4), A = C1 + C2, B = -(C1 * r2 + C2 * r1);
    const den = `(s ${sgn(-r1)})(s ${sgn(-r2)})`.replace('(s + 0)', 's').replace('(s - 0)', 's');
    return one(R`Find $\mathcal L^{-1}\left\{\dfrac{${lin([[A, 's'], [B, '']])}}{${den}}\right\}$.`,
        [exprIn('f', 'f(t)', `${C1}*exp(${r1}*t)+(${C2})*exp(${r2}*t)`, ['t'])],
        [R`Write $\frac{C_1}{s - ${r1}} + \frac{C_2}{s - ${r2}}$ and use cover-up.`.replace('- -', '+ '), R`$\mathcal L^{-1}\{\frac{1}{s-a}\} = e^{at}$`],
        [R`$C_1 = \frac{${A}(${r1}) ${sgn(B)}}{${r1} - (${r2})} = ${C1}$, $C_2 = \frac{${A}(${r2}) ${sgn(B)}}{${r2} - (${r1})} = ${C2}$`], R`$f = ${deT(C1, r1)} ${C2 < 0 ? '-' : '+'} ${deT(Math.abs(C2), r2)}$`);
});
Q('de', 8, 'deLapIVP', 'An initial value problem by Laplace', () => {
    const a = riNZ(-3, 3), A = riNZ(-6, 6), y0 = ri(-4, 4); let k = ri(-3, 3); while (k === -a) k = ri(-3, 3);
    return one(R`Use the Laplace transform to solve $y' ${sgn(a)}y = ${deT(A, k)}$, $y(0) = ${y0}$.`,
        [exprIn('y', 'y(t)', `${y0}*exp(${-a}*t)+(${A})/(${k + a})*(exp(${k}*t)-exp(${-a}*t))`, ['t'])],
        [R`$\mathcal L\{y'\} = sY - y(0)$`, 'Solve for Y, split by partial fractions, invert.'],
        [R`$(s ${sgn(a)})Y - ${y0} = \frac{${A}}{s ${sgn(-k)}}$`.replace('(s + 0)', 's').replace('s + 0}', 's}'), R`$Y = \frac{${y0}}{s ${sgn(a)}} + \frac{${A}}{(s ${sgn(-k)})(s ${sgn(a)})}$`, R`$\frac{${A}}{(s ${sgn(-k)})(s ${sgn(a)})} = ${fr(A, k + a)}\left(\frac{1}{s ${sgn(-k)}} - \frac{1}{s ${sgn(a)}}\right)$`],
        R`$y = ${y0}${deX(-a)} + ${fr(A, k + a)}\left(${deX(k) || '1'} - ${deX(-a)}\right)$`);
});
Q('de', 8, 'deStep', 'Shifted inverse transforms', () => {
    const c = ri(1, 3), t = ri(0, 2), t1 = c - 0.5, t2 = c + pickRand([0.5, 1, 1.5, 2]);
    const g = [[(u) => Math.exp(-u), R`\dfrac{1}{s+1}`, R`e^{-(t-${c})}`], [(u) => u, R`\dfrac{1}{s^2}`, R`(t - ${c})`], [(u) => Math.sin(2 * u), R`\dfrac{2}{s^2+4}`, R`\sin 2(t - ${c})`]][t];
    return one(R`Let $f(t) = \mathcal L^{-1}\left\{e^{-${c}s}${g[1]}\right\}$. Find $f(${t1})$ and $f(${t2})$.`,
        [num('a', `f(${t1})`, 0), num('b', `f(${t2})`, g[0](t2 - c))],
        [R`Second shifting theorem: $\mathcal L^{-1}\{e^{-cs}G(s)\} = u(t - c)\,g(t - c)$.`, 'The step function is 0 before t = c.'],
        [R`$f(t) = u(t - ${c})\,${g[2]}$`, R`$f(${t1}) = 0$ since $${t1} < ${c}$`, R`$f(${t2}) \approx ${sig(g[0](t2 - c), 5)}$`], R`$0$ and $\approx ${sig(g[0](t2 - c), 5)}$`);
});
Q('de', 8, 'deConvolution', 'Convolution', () => {
    const t = ri(0, 2);
    if (t === 0) { let a = riNZ(-3, 3), b = riNZ(-3, 3); while (b === a) b = riNZ(-3, 3);
        return one(R`Compute the convolution $(${deX(a) || '1'} * ${deX(b) || '1'})(t) = \int_0^t ${deX(a, 'τ') || '1'}\,${deX(b, '(t-τ)') || '1'}\,dτ$.`.replace(/τ/g, '\\tau'),
            [exprIn('c', '(f * g)(t)', `(exp(${a}*t)-exp(${b}*t))/(${a - b})`, ['t'])],
            [R`Factor out $${deX(b)}$ and integrate $${deX(a - b, '\\tau')}$.`, R`Check: $\mathcal L$ of the answer is $\frac{1}{(s-${a})(s-${b})}$.`],
            [R`$${deX(b)}\int_0^t ${deX(a - b, '\\tau')}\,d\tau = \frac{${deX(b)}(${deX(a - b)} - 1)}{${a - b}}$`], R`$\dfrac{${deX(a) || '1'} - ${deX(b) || '1'}}{${a - b}}$`); }
    if (t === 1) { const w = ri(1, 4);
        return one(R`Use convolution to find $\mathcal L^{-1}\left\{\dfrac{1}{s(s^2 + ${w * w})}\right\}$.`, [exprIn('c', 'f(t)', `(1-cos(${w}*t))/${w * w}`, ['t'])],
            [R`$\frac{1}{s}\cdot\frac{1}{s^2 + ${w * w}}$ is the transform of $1 * \frac{\sin ${w}t}{${w}}$.`], [R`$\int_0^t \frac{\sin ${w}\tau}{${w}}\,d\tau = \frac{1 - \cos ${w}t}{${w * w}}$`], R`$\frac{1 - \cos ${w}t}{${w * w}}$`); }
    const n = ri(1, 3);
    return one(R`Compute $(t^{${n}} * 1)(t) = \int_0^t \tau^{${n}}\,d\tau$ and confirm with transforms.`, [exprIn('c', '(f * g)(t)', `t^${n + 1}/${n + 1}`, ['t'])],
        [R`$\mathcal L\{t^n\}\cdot\mathcal L\{1\} = \frac{n!}{s^{n+2}}$`], [R`$\int_0^t \tau^{${n}}\,d\tau = \frac{t^{${n + 1}}}{${n + 1}}$`, R`$\frac{${fact(n)}}{s^{${n + 2}}}$ is the transform of $\frac{${deC(fact(n), `t^{${n + 1}}`)}}{${fact(n + 1)}}$, the same function`], R`$\frac{t^{${n + 1}}}{${n + 1}}$`);
});

/* ---- Unit 9: power series ---- */
Q('de', 9, 'deSeries', 'Series coefficients from a recurrence', () => {
    const b = ri(-2, 2), c = riNZ(-3, 3), y0 = riNZ(-3, 3), y1 = riNZ(-3, 3);
    const a2 = -c * y0 / 2, a3 = -(b + c) * y1 / 6, a4 = -(2 * b + c) * a2 / 12;
    return one(R`Find $a_2$, $a_3$, $a_4$ for the power series solution $y = \sum a_nx^n$ of $y'' ${b === 0 ? '' : `${sgn(b)}x\\,y'`.replace(/\+ 1x|\- 1x/, (m) => m[0] + ' x')} ${sgn(c)}y = 0$, $y(0) = ${y0}$, $y'(0) = ${y1}$.`,
        [num('a2', 'a₂', a2), num('a3', 'a₃', a3), num('a4', 'a₄', a4)],
        [R`Substitute and shift indices: $a_{n+2} = -\dfrac{${b === 0 ? '' : `${b}n + `}${c}}{(n+2)(n+1)}a_n$.`.replace('+ -', '- '), R`$a_0 = y(0)$, $a_1 = y'(0)$.`],
        [R`$a_2 = -\frac{${c}}{2}(${y0}) = ${fr(-c * y0, 2)}$`, R`$a_3 = -\frac{${b + c}}{6}(${y1}) = ${fr(-(b + c) * y1, 6)}$`, R`$a_4 = -\frac{${2 * b + c}}{12}a_2 = ${fr((2 * b + c) * c * y0, 24)}$`], R`$${fr(-c * y0, 2)}, ${fr(-(b + c) * y1, 6)}, ${fr((2 * b + c) * c * y0, 24)}$`,
        { a2: `${-c * y0}/2`, a3: `${-(b + c) * y1}/6`, a4: `${(2 * b + c) * c * y0}/24` });
});
Q('de', 9, 'deRadius', 'Guaranteed radius of a series solution', () => {
    const [p, q, h5] = pickRand([[3, 4, 5], [4, 3, 5], [6, 8, 10], [8, 6, 10], [5, 12, 13], [12, 5, 13]]), h = ri(-3, 3), x0 = h + p * pickRand([1, -1]), k = q;
    return one(R`Without solving, give a lower bound for the radius of convergence of a power series solution of $(${dePoly([1, -2 * h, h * h + k * k], 'x')})y'' + xy' + y = 0$ about $x_0 = ${x0}$.`.replace(' + 0x', ''),
        [num('R', 'radius ≥', h5)],
        ['The series converges at least up to the nearest singular point, real or complex.', 'Find the zeros of the leading coefficient.'],
        [R`$${dePoly([1, -2 * h, h * h + k * k], 'x')} = 0 \Rightarrow x = ${h} \pm ${k}i$`, R`Distance from $${x0}$: $\sqrt{(${x0 - h})^2 + ${k}^2} = ${h5}$`], R`$${h5}$`);
});
Q('de', 9, 'deIndicial', 'Frobenius: the indicial equation', () => {
    const R2 = pickRand([[0, 1], [0, 2], [1, 2], [-1, 1], [0.5, 1], [-0.5, 1], [0.5, -0.5], [1.5, 0], [0.5, 2], [1, 1], [-0.5, 1.5], [0.25, 1]]);
    const [r1, r2] = R2, p0 = 1 - (r1 + r2), q0 = r1 * r2, P = Math.round(16 * p0), Q0 = Math.round(16 * q0), g = gcd(gcd(P, Q0), 16), Pd = P / g, Qd = Q0 / g, Ld = 16 / g;
    const intDiff = Number.isInteger(r1 - r2);
    return one(R`Find the roots of the indicial equation of $${Ld === 1 ? '' : Ld}x^2y'' + ${Pd === 0 ? '' : `${Pd === 1 ? '' : Pd === -1 ? '-' : Pd}x\\,y' + `}(${lin([[Qd, ''], [Ld, 'x']])})y = 0$ at $x = 0$, and say whether they differ by an integer.`.replace('+ -', '- ').replace('(0 + ', '(').replace('$1x^2', '$x^2'),
        [num('r1', 'r (one)', r1, { grp: 'r', gtype: 'set' }), num('r2', 'r (other)', r2, { grp: 'r', gtype: 'set' }), choice('d', 'integer difference?', ['Yes', 'No'], intDiff ? 0 : 1)],
        [R`Divide by the $x^2y''$ coefficient: $x^2y'' + x\,p(x)\,y' + q(x)\,y = 0$ with $p_0 = p(0)$, $q_0 = q(0)$.`, R`$r(r - 1) + p_0r + q_0 = 0$`],
        [R`$p_0 = ${fr(Pd, Ld)}$, $q_0 = ${fr(Qd, Ld)}$`, R`$r^2 + (p_0 - 1)r + q_0 = 0 \Rightarrow r = ${r1}, ${r2}$`, intDiff ? 'The roots differ by an integer: the second solution may need a logarithm term.' : 'They do not differ by an integer: two Frobenius series always work.'], R`$r = ${r1}, ${r2}$; ${intDiff ? 'yes' : 'no'}`);
});

/* ---- Unit 10: nonlinear systems ---- */
Q('de', 10, 'dePredPrey', 'Predator-prey critical points', () => {
    const a = ri(1, 6), b = ri(1, 4), c = ri(1, 6), d = ri(1, 4);
    return one(R`For $x' = x(${a} - ${b === 1 ? '' : b}y)$, $y' = y(-${c} + ${d === 1 ? '' : d}x)$, find the coexistence critical point and the angular frequency $\omega$ of small oscillations about it.`,
        [num('x', 'x*', c / d), num('y', 'y*', a / b), num('w', 'ω', Math.sqrt(a * c))],
        ['Set both factors in parentheses to zero.', R`At $(c/d, a/b)$ the Jacobian is $\begin{bmatrix} 0 & -bc/d \\ ad/b & 0\end{bmatrix}$, with eigenvalues $\pm i\sqrt{ac}$.`],
        [R`$x^* = ${fr(c, d)}$, $y^* = ${fr(a, b)}$`, R`$\lambda^2 = -${a * c}$, so $\omega = \sqrt{${a * c}}$`], R`$(${fr(c, d)}, ${fr(a, b)})$, $\omega = \sqrt{${a * c}}$`, { x: `${c}/${d}`, y: `${a}/${b}`, w: `sqrt(${a * c})` });
});
Q('de', 10, 'deLinearize', 'Linearizing at a critical point', () => {
    let m, q; do { m = ri(1, 5); q = ri(1, 4); } while (m * m === 8 * q);
    const T = -m, D = 2 * q, c = deClassOf(T, D);
    return one(R`The system $x' = y - ${m === 1 ? '' : m}x$, $y' = x^2 - ${q * q}$ has critical points $(${q}, ${m * q})$ and $(-${q}, -${m * q})$. Classify each.`,
        [choice('a', `(${q}, ${m * q})`, deTypes, 0), num('D', `det J at (−${q}, −${m * q})`, D), choice('b', `(−${q}, −${m * q})`, deTypes, c)],
        [R`$J = \begin{bmatrix} -${m} & 1 \\ 2x & 0 \end{bmatrix}$`, 'Evaluate J at each point and use trace and determinant.'],
        [R`At $(${q}, ${m * q})$: $\det J = -${2 * q} < 0$, a saddle.`, R`At $(-${q}, -${m * q})$: trace $-${m}$, det $${D}$, $T^2 - 4D = ${m * m - 8 * q}$`, deWhy[c]], `Saddle; ${deTypes[c]}`);
});
Q('de', 10, 'dePendulum', 'The pendulum', () => {
    const L = pickRand([0.5, 1, 2, 2.5]), g = 9.8, cd = pickRand([0, 0.5, 1]), w2 = g / L;
    const c0 = cd === 0 ? 5 : cd * cd < 4 * w2 ? 3 : 1;
    return one(R`A pendulum of length ${L} m obeys $\theta'' ${cd ? `+ ${cd}\\theta' ` : ''}+ \frac{9.8}{${L}}\sin\theta = 0$. Classify the linearization at $\theta = 0$ and at $\theta = \pi$, and give the small-oscillation period of the undamped pendulum.`,
        [choice('a', 'θ = 0', deTypes, c0), choice('b', 'θ = π', deTypes, 0), num('P', 'period (s)', 2 * Math.PI * Math.sqrt(L / g), { tol: 0.01 })],
        [R`Write $x = \theta$, $y = \theta'$. Near $0$, $\sin\theta \approx \theta$; near $\pi$, $\sin\theta \approx -(\theta - \pi)$.`, R`Undamped: $\omega = \sqrt{g/L}$, period $2\pi/\omega$.`],
        [cd ? R`At $0$: trace $-${cd}$, det $${sig(w2, 4)}$; ${cd * cd < 4 * w2 ? 'complex eigenvalues, spiral sink' : 'real eigenvalues, node'}` : R`At $0$: trace $0$, det $${sig(w2, 4)} > 0$: a center for the linearization (and a true center, since energy is conserved)`, R`At $\pi$: det $-${sig(w2, 4)} < 0$: saddle`, R`Period $2\pi\sqrt{${L}/9.8} \approx ${sig(2 * Math.PI * Math.sqrt(L / g), 4)}$ s`], `${deTypes[c0]}; Saddle; ${sig(2 * Math.PI * Math.sqrt(L / g), 4)} s`);
});

/* ---- Unit 11: Fourier series and boundary value problems ---- */
Q('de', 11, 'deBVP', 'Eigenvalues of x\'\' + λx = 0', () => {
    const L = pickRand([1, 2, 3, 'π']), Lv = L === 'π' ? Math.PI : L, t = ri(0, 2), n = ri(1, 4);
    const bc = [R`x(0) = 0,\; x(${L === 'π' ? '\\pi' : L}) = 0`, R`x'(0) = 0,\; x'(${L === 'π' ? '\\pi' : L}) = 0`, R`x(0) = 0,\; x'(${L === 'π' ? '\\pi' : L}) = 0`][t];
    const lam = t === 2 ? ((2 * n - 1) * Math.PI / (2 * Lv)) ** 2 : (n * Math.PI / Lv) ** 2;
    const lt = L === 'π' ? (t === 2 ? R`\left(\frac{${2 * n - 1}}{2}\right)^2` : R`${n}^2`) : t === 2 ? R`\left(\frac{${2 * n - 1}\pi}{${2 * L}}\right)^2` : R`\left(\frac{${n}\pi}{${L}}\right)^2`;
    return one(R`For $x'' + \lambda x = 0$ with $${bc}$, find the eigenvalue $\lambda_{${n}}$ (counting the positive eigenvalues from $\lambda_1$, the smallest).`,
        [num('l', `λ_${n}`, lam)],
        [R`For $\lambda = k^2 > 0$: $x = A\cos kx + B\sin kx$; apply both conditions.`, ['sin(kL) = 0 gives kL = nπ.', 'sin(kL) = 0 for the derivative condition gives kL = nπ (λ = 0 is also an eigenvalue here, with constant eigenfunction).', 'cos(kL) = 0 gives kL = (2n − 1)π/2.'][t]],
        [R`$\lambda_${n} = ${lt} \approx ${sig(lam, 5)}$`], R`$${lt}$`);
});
Q('de', 11, 'deFourier', 'Fourier coefficients', () => {
    const L = pickRand([1, 2, 'π']), Lv = L === 'π' ? Math.PI : L, t = ri(0, 3), n = ri(1, 4), even = n % 2 === 0, sgnN = even ? 1 : -1;
    const P = L === 'π' ? R`\pi` : L;
    const F = [
        [R`f(t) = t`, 'b', 2 * Lv * (-sgnN) / (n * Math.PI), R`b_n = \frac{2L(-1)^{n+1}}{n\pi}`],
        [R`f(t) = |t|`, 'a', 2 * Lv * (sgnN - 1) / (n * n * Math.PI * Math.PI), R`a_n = \frac{2L((-1)^n - 1)}{n^2\pi^2}`],
        [R`f(t) = -1 \text{ for } -${P} < t < 0,\; f(t) = 1 \text{ for } 0 < t < ${P}`, 'b', 2 * (1 - sgnN) / (n * Math.PI), R`b_n = \frac{2(1 - (-1)^n)}{n\pi}`],
        [R`f(t) = t^2`, 'a', 4 * Lv * Lv * sgnN / (n * n * Math.PI * Math.PI), R`a_n = \frac{4L^2(-1)^n}{n^2\pi^2}`]][t];
    return one(R`Let $${F[0]}$ on $-${P} < t < ${P}$, extended with period $2L = ${L === 'π' ? R`2\pi` : 2 * L}$. With $f = \frac{a_0}{2} + \sum (a_n\cos\frac{n\pi t}{L} + b_n\sin\frac{n\pi t}{L})$, find $${F[1]}_{${n}}$.`,
        [num('c', `${F[1]}_${n}`, F[2])],
        [R`$a_n = \frac1L\int_{-L}^{L} f(t)\cos\frac{n\pi t}{L}dt$, $b_n = \frac1L\int_{-L}^{L} f(t)\sin\frac{n\pi t}{L}dt$`, t % 2 === 0 ? 'f is odd, so every a_n is 0 and only b_n remain.' : 'f is even, so every b_n is 0.'],
        [R`$${F[3]}$ (integrate by parts)`, R`With $L = ${P}$, $n = ${n}$: $${F[1]}_{${n}} \approx ${sig(F[2], 5)}$`], R`$\approx ${sig(F[2], 5)}$`);
});
Q('de', 11, 'deSineSeries', 'Sine series on a half interval', () => {
    const L = pickRand([1, 2, 'π']), Lv = L === 'π' ? Math.PI : L, t = ri(0, 1), n = ri(1, 5), c = ri(1, 5), sgnN = n % 2 ? -1 : 1;
    const bn = t === 0 ? 2 * c * (1 - sgnN) / (n * Math.PI) : 2 * Lv * (-sgnN) / (n * Math.PI);
    return one(R`Find the coefficient $b_{${n}}$ of the sine series of ${t === 0 ? R`$f(t) = ${c}$` : R`$f(t) = t$`} on $0 < t < ${L === 'π' ? R`\pi` : L}$.`,
        [num('b', `b_${n}`, bn)],
        [R`$b_n = \frac{2}{L}\int_0^L f(t)\sin\frac{n\pi t}{L}\,dt$ (the odd extension).`],
        [t === 0 ? R`$b_n = \frac{2(${c})}{n\pi}\left(1 - (-1)^n\right)$` : R`$b_n = \frac{2L(-1)^{n+1}}{n\pi}$`, R`$b_{${n}} \approx ${sig(bn, 5)}$`], R`$\approx ${sig(bn, 5)}$`);
});

/* ---- Unit 12: partial differential equations ---- */
Q('de', 12, 'deHeat', 'The heat equation on a rod', () => {
    const k = pickRand([1, 2, 0.5]), n = ri(1, 3), m = n + ri(1, 3), A = riNZ(-5, 5), B = riNZ(-5, 5);
    return one(R`Solve $u_t = ${k === 1 ? '' : k}u_{xx}$ on $0 < x < \pi$ with $u(0,t) = u(\pi,t) = 0$ and $u(x,0) = ${deC(A, R`\sin ${n === 1 ? '' : n}x`)} ${B < 0 ? '-' : '+'} ${deC(Math.abs(B), R`\sin ${m}x`)}$.`,
        [exprIn('u', 'u(x, t)', `${A}*sin(${n}*x)*exp(-${k * n * n}*t)+(${B})*sin(${m}*x)*exp(-${k * m * m}*t)`, ['x', 't'])],
        [R`Each mode $\sin nx$ decays like $e^{-n^2kt}$ (here $L = \pi$).`, 'The initial data is already a sine series: read off the coefficients.'],
        [R`$u = ${A}\sin ${n}x\,e^{-${k * n * n}t} + (${B})\sin ${m}x\,e^{-${k * m * m}t}$`], R`$u = ${deC(A, R`\sin ${n === 1 ? '' : n}x\,e^{-${k * n * n}t}`)} ${B < 0 ? '-' : '+'} ${deC(Math.abs(B), R`\sin ${m}x\,e^{-${k * m * m}t}`)}$`);
});
Q('de', 12, 'deWave', 'Frequencies of a vibrating string', () => {
    const L = pickRand([0.5, 0.65, 1, 2]), a = pickRand([100, 200, 300, 440]), n = ri(1, 4), f = n * a / (2 * L);
    return one(R`A string of length ${L} m with wave speed $a = ${a}$ m/s is fixed at both ends ($u_{tt} = a^2u_{xx}$). Find the angular frequency and the frequency in Hz of mode ${n}.`,
        [num('w', 'ω (rad/s)', n * Math.PI * a / L, { tol: 0.5 }), num('f', 'frequency (Hz)', f, { tol: 0.05 })],
        [R`Mode $n$: $\sin\frac{n\pi x}{L}\cos\frac{n\pi a t}{L}$.`, R`$f = \frac{\omega}{2\pi} = \frac{na}{2L}$`],
        [R`$\omega_${n} = \frac{${n}\pi(${a})}{${L}} \approx ${sig(n * Math.PI * a / L, 6)}$`, R`$f_${n} = \frac{${n}(${a})}{2(${L})} = ${sig(f, 6)}$ Hz`], R`$\omega \approx ${sig(n * Math.PI * a / L, 6)}$, $f = ${sig(f, 6)}$ Hz`);
});
Q('de', 12, 'deDAlembert', 'D\'Alembert\'s formula', () => {
    const a = ri(1, 3), x0 = ri(-2, 2), t0 = pickRand([0.5, 1, 1.5]), t = ri(0, 1);
    const F = t ? (x) => 1 / (1 + x * x) : (x) => Math.exp(-x * x), Ft = t ? R`\dfrac{1}{1 + x^2}` : R`e^{-x^2}`, v = (F(x0 - a * t0) + F(x0 + a * t0)) / 2;
    return one(R`An infinite string has $u_{tt} = ${a * a === 1 ? '' : a * a}u_{xx}$, $u(x, 0) = ${Ft}$ and $u_t(x, 0) = 0$. Find $u(${x0}, ${t0})$.`,
        [num('u', `u(${x0}, ${t0})`, v)],
        [R`$u(x,t) = \frac{F(x - at) + F(x + at)}{2}$ when the initial velocity is zero.`, `Here a = ${a}.`],
        [R`$u = \frac12\left[F(${sig(x0 - a * t0, 4)}) + F(${sig(x0 + a * t0, 4)})\right]$`, R`$= \frac12\left[${sig(F(x0 - a * t0), 5)} + ${sig(F(x0 + a * t0), 5)}\right] \approx ${sig(v, 5)}$`], R`$\approx ${sig(v, 5)}$`);
});
Q('de', 12, 'deLaplaceEq', 'Steady state: the Laplace equation', () => {
    const n = ri(1, 3), A = riNZ(-5, 5);
    return one(R`Solve $u_{xx} + u_{yy} = 0$ on the square $0 < x < \pi$, $0 < y < \pi$ with $u = 0$ on the sides $x = 0$, $x = \pi$, $y = 0$, and $u(x, \pi) = ${deC(A, R`\sin ${n === 1 ? '' : n}x`)}$.`,
        [exprIn('u', 'u(x, y)', `${A}*sin(${n}*x)*sinh(${n}*y)/sinh(${n}*pi)`, ['x', 'y'])],
        [R`Separate: $u = X(x)Y(y)$ with $X = \sin nx$ and $Y'' = n^2Y$, $Y(0) = 0$.`, R`So $Y = \sinh ny$; scale to match the top edge.`],
        [R`$u = C\sin ${n}x\,\sinh ${n}y$`, R`At $y = \pi$: $C\sinh ${n}\pi = ${A}$`], R`$u = ${A}\dfrac{\sin ${n}x\,\sinh ${n}y}{\sinh ${n}\pi}$`);
});

/* tidy the TeX of every DE problem: 1x -> x, + - -> -, x^{1} -> x */
Object.values(CMG).filter(g => g.course === 'de').forEach(g => { const mk = g.make; g.make = () => { const p = mk(); p.statement = deTidy(p.statement); p.parts.forEach(pt => { pt.answer = deTidy(pt.answer); pt.prompt = deTidy(pt.prompt); pt.hints = (pt.hints || []).map(deTidy); pt.solution = (pt.solution || []).map(deTidy); }); return p; }; });

/* ---- DE arcade games ---- */
GAMES.dePortrait = { subj: ['de'], title: 'Name that phase portrait', sub: 'Differential Equations · Units 6 and 10', desc: 'See a 2×2 matrix, pick what the origin looks like.', gen() {
    let A, T, D, disc; do { A = [[ri(-4, 4), ri(-4, 4)], [ri(-4, 4), ri(-4, 4)]]; if (Math.random() < 0.15) A[1][1] = -A[0][0]; T = A[0][0] + A[1][1]; D = A[0][0] * A[1][1] - A[0][1] * A[1][0]; disc = T * T - 4 * D; } while (D === 0 || disc === 0);
    const c = deClassOf(T, D);
    return { prompt: `x′ = Ax with A = ${deTeX(deM(A))}`, options: deTypes, ans: c, explain: `trace ${T}, det ${D}: ${deWhy[c]}.` };
} };
GAMES.deMethod = { subj: ['de'], title: 'Pick the method', sub: 'Differential Equations · Units 2 to 5', desc: 'See an equation, pick the method that solves it fastest.', gen() {
    const M = ['Separable', 'Linear (integrating factor)', 'Exact', 'Bernoulli substitution', 'Characteristic equation', 'Undetermined coefficients'];
    const pool = [[R`y' = x^2y^3`, 0], [R`y' = e^{x+y}`, 0], [R`\frac{dy}{dx} = \frac{\cos x}{y}`, 0], [R`y' + \frac{2}{x}y = x^3`, 1], [R`y' - 3y = e^{t}\sin t`, 1], [R`t y' + y = t^2`, 1],
        [R`(2xy + 1)\,dx + (x^2 + 3y^2)\,dy = 0`, 2], [R`(y\cos x + 2x)\,dx + \sin x\,dy = 0`, 2], [R`y' + y = y^3`, 3], [R`y' - \frac{y}{x} = x y^2`, 3], [R`y'' - 5y' + 6y = 0`, 4], [R`y'' + 4y = 0`, 4],
        [R`y'' + y' - 2y = 3e^{2t}`, 5], [R`y'' + 9y = \cos 2t`, 5], [R`y''' - y = 0`, 4], [R`y'' - y = t^2`, 5]];
    const [eq, a] = pickRand(pool);
    const why = ['the right side factors as f(x)·g(y)', 'it has the form y′ + p(x)y = f(x)', 'M_y = N_x', 'it has the form y′ + p y = q yⁿ: set v = y^(1−n)', 'constant coefficients and no forcing: try e^(rt)', 'constant coefficients with exponential, polynomial or sine/cosine forcing'];
    return { prompt: `Which method fits ${deTeX(eq)}?`, options: M, ans: a, explain: `${M[a]}: ${why[a]}.` };
} };
