from de_helpers import md, table

def PAGES(L, HOME, TITLE):
    out = []
    lt = table(['f(t)', 'F(s) = ℒ{f}(s)', 'valid for'], [
        ('1', '1/s', 's > 0'), ('t', '1/s²', 's > 0'), ('t^{n}', 'n!/s^{n+1}', 's > 0'), ('e^{at}', '1/(s − a)', 's > a'),
        ('t^{n}e^{at}', 'n!/(s − a)^{n+1}', 's > a'), ('sin ωt', 'ω/(s² + ω²)', 's > 0'), ('cos ωt', 's/(s² + ω²)', 's > 0'),
        ('e^{at}sin ωt', 'ω/((s − a)² + ω²)', 's > a'), ('e^{at}cos ωt', '(s − a)/((s − a)² + ω²)', 's > a'),
        ('sinh ωt', 'ω/(s² − ω²)', 's > |ω|'), ('cosh ωt', 's/(s² − ω²)', 's > |ω|'), ('t sin ωt', '2ωs/(s² + ω²)²', 's > 0'), ('t cos ωt', '(s² − ω²)/(s² + ω²)²', 's > 0'),
        ('u(t − a)', 'e^{−as}/s', 's > 0'), ('δ(t − a)', 'e^{−as}', ''), ('(sin ωt − ωt cos ωt)/(2ω³)', '1/(s² + ω²)²', 's > 0')])
    rules = table(['Rule', 'Statement'], [
        ('Linearity', 'ℒ{af + bg} = aF + bG'), ('First shift', 'ℒ{e^{at}f(t)} = F(s − a)'), ('Second shift', 'ℒ{f(t − a)u(t − a)} = e^{−as}F(s)'),
        ('Derivative', "ℒ{f′} = sF − f(0)"), ('Second derivative', "ℒ{f″} = s²F − sf(0) − f′(0)"), ('Multiply by t', 'ℒ{tf(t)} = −F′(s)'),
        ('Integral', 'ℒ{∫_{0}^{t} f(τ)dτ} = F(s)/s'), ('Convolution', 'ℒ{(f ∗ g)(t)} = F(s)G(s)'), ('Divide by t', 'ℒ{f(t)/t} = ∫_{s}^{∞} F(σ)dσ')])
    h = '<p>The transforms and rules used in Unit 8, in one place. Home: %s · unit %s</p>\n' % (L(HOME, TITLE), L('de:08-the-laplace-transform'))
    h += '<h2 id="transforms">Transforms</h2>\n' + lt + '\n<h2 id="rules">Rules</h2>\n' + rules
    h += '\n' + md('''## using | Using the table backwards
To invert, make F(s) look like a right-hand entry. Complete the square in a quadratic denominator to see a first shift; split a rational function by partial fractions; pull out e^{−as} and remember the step function it brings. See [[solving-ivps-with-the-laplace-transform|Solving IVPs with the Laplace Transform]] and [[step-functions-and-the-second-shifting-theorem|Step Functions and the Second Shifting Theorem]].''')
    out.append(('de:differential-equations-laplace-transform-table', 'Laplace Transform Table', ['Laplace Table', 'Table of Laplace Transforms'], h))
    m = table(['If the equation looks like', 'Try', 'Page'], [
        ('y′ = f(x)', 'integrate', '[[integrals-as-solutions|Integrals as Solutions]]'),
        ('y′ = g(x)h(y)', 'separate variables', '[[separable-equations|Separable Equations]]'),
        ('y′ + p(x)y = q(x)', 'integrating factor e^{∫p}', '[[linear-equations-and-the-integrating-factor|Integrating Factor]]'),
        ('y′ + p(x)y = q(x)y^{n}', 'Bernoulli: v = y^{1−n}', '[[substitution-methods|Substitution Methods]]'),
        ('y′ = F(y/x)', 'v = y/x', '[[substitution-methods|Substitution Methods]]'),
        ('M dx + N dy = 0 with M_{y} = N_{x}', 'potential function', '[[exact-equations|Exact Equations]]'),
        ('y′ = f(y)', 'phase line first; separate if a formula is needed', '[[autonomous-equations-and-phase-lines|Phase Lines]]'),
        ('anything first order, no formula', "Euler's method or Runge-Kutta", "[[eulers-method-and-numerical-error|Euler's Method]]"),
        ('ay″ + by′ + cy = 0', 'characteristic equation', '[[constant-coefficient-equations|Constant Coefficients]]'),
        ('ax²y″ + bxy′ + cy = 0', 'y = x^{r}', '[[higher-order-linear-equations|Euler-Cauchy]]'),
        ('ay″ + by′ + cy = polynomial, exponential, sine/cosine', 'undetermined coefficients', '[[undetermined-coefficients|Undetermined Coefficients]]'),
        ('any linear forcing, one solution known', 'variation of parameters', '[[variation-of-parameters|Variation of Parameters]]'),
        ('constant coefficients with steps, jumps or impulses', 'Laplace transform', '[[solving-ivps-with-the-laplace-transform|Laplace Method]]'),
        ('variable coefficients, analytic', 'power series', '[[series-solutions-at-ordinary-points|Series Solutions]]'),
        ('x′ = Ax', 'eigenvalues and eigenvectors', '[[the-eigenvalue-method|Eigenvalue Method]]'),
        ('x′ = f(x, y), y′ = g(x, y)', 'critical points, Jacobian, phase portrait', '[[critical-points-and-linearization|Linearization]]'),
    ])
    h = '<p>A decision table: what an equation looks like, and which method to try first. Home: %s</p>\n<h2 id="table">Decision table</h2>\n' % L(HOME, TITLE) + m
    h += '\n' + md('''## order | The order of questions
Ask, in order: Is it first order? Then is it separable, linear, Bernoulli, homogeneous in y/x, or exact? If it is second order or higher, is it linear with constant coefficients? Is there forcing, and is it a polynomial, exponential, sine or cosine (undetermined coefficients) or something else (variation of parameters, Laplace)? Are the coefficients variable (Euler-Cauchy, power series)? Is it a system (eigenvalues, or linearization if nonlinear)? When none of these fit, a numerical method always does.''')
    out.append(('de:differential-equations-choosing-a-method', 'Choosing a Solution Method', ['Method Chooser', 'Which Method'], h))
    return out
