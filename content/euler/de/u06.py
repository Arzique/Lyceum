# Unit 6: Linear Systems of ODEs (Lebl 3.1 to 3.5)
import math
from de_helpers import *

# Fig 1: two connected tanks
s = '<rect class="bx" x="80" y="60" width="150" height="110" rx="6"/><rect class="bx" x="360" y="60" width="150" height="110" rx="6"/>'
s += tx(155, 110, 'tank 1', 'ti') + tx(155, 132, 'x₁ kg, V₁ L', 'sm') + tx(435, 110, 'tank 2', 'ti') + tx(435, 132, 'x₂ kg, V₂ L', 'sm')
s += arrow(232, 85, 358, 85) + tx(295, 76, 'r L/min', 'sm') + arrow(358, 150, 232, 150) + tx(295, 168, 's L/min', 'sm')
s += arrow(20, 100, 78, 100) + tx(20, 92, 'in', 'sm', 'start') + arrow(512, 130, 590, 130) + tx(590, 122, 'out', 'sm', 'end')
s += tx(295, 215, 'x₁′ = (in) − r x₁/V₁ + s x₂/V₂,   x₂′ = r x₁/V₁ − (s + out) x₂/V₂', 'tx')
F1 = fig(s, 610, 235, 'Two tanks exchanging brine through two pipes',
         '<b>Figure 1.</b> Two connected tanks. Each tank\u2019s salt changes by what flows in minus what flows out, and the pipes between them couple the two equations into a linear system x′ = Ax (+ inflow).')

def portrait(F, lab, sub, ox, oy, inits, T=4, both=True, cls='c1'):
    p = Plot(ox, oy, 150, 150, (-2, 2), (-2, 2), False)
    phase_field(p, F, rng(-1.75, 1.75, 0.5), rng(-1.75, 1.75, 0.5), 11)
    for (a, b) in inits:
        traj(p, F, a, b, T, 500, cls, both)
    return p.s + tx(ox + 75, oy + 170, lab, 'ti') + tx(ox + 75, oy + 186, sub, 'sm')
s = ''
s += portrait(lambda x, y: (x, -y), 'saddle', 'λ₁ > 0 > λ₂', 20, 15, [(0.05, 1.9), (-0.05, 1.9), (0.05, -1.9), (-0.05, -1.9), (0.5, 1.9), (-0.5, -1.9)], 4, False)
s += portrait(lambda x, y: (-x, -2 * y), 'stable node', 'λ₁, λ₂ < 0', 185, 15, [(1.9, 1.9), (-1.9, 1.9), (1.9, -1.9), (-1.9, -1.9), (1.9, 0.6), (-1.9, -0.6), (0.4, 1.9), (-0.4, -1.9)], 6, False)
s += portrait(lambda x, y: (-0.3 * x - y, x - 0.3 * y), 'stable spiral', 'α ± iβ, α < 0', 350, 15, [(1.9, 0), (-1.9, 0.3)], 12, False)
s += portrait(lambda x, y: (-y, x), 'center', '± iβ', 515, 15, [(0.6, 0), (1.2, 0), (1.8, 0)], 6.3, False)
F2 = fig(s, 685, 210, 'Four phase portraits: a saddle, a stable node, a stable spiral and a center',
         '<b>Figure 2.</b> The four basic phase portraits of x′ = Ax. Arrows show the direction field; curves are trajectories. Reversing every arrow turns the stable node and spiral into unstable ones.')
# Fig 3: trace-determinant plane
s = ''
p = Plot(60, 20, 540, 260, (-4, 4), (-2, 5), False)
p.s += ln(p.X(-4), p.Y(0), p.X(4), p.Y(0), 'ax') + ln(p.X(0), p.Y(-2), p.X(0), p.Y(5), 'ax')
p.curve(lambda t: t * t / 4, -4, 4, 200, 'c2')
p.txt(p.X(3.9), p.Y(0) - 6, 'trace T', 'sm', 'end').txt(p.X(0.1), p.Y(4.8), 'det D', 'sm', 'start')
p.txt(p.X(2.9), p.Y(4.3), 'D = T²/4', 'sm', 'start')
p.txt(p.X(0), p.Y(-1.1), 'saddles (D < 0)', 'tx').txt(p.X(-2.2), p.Y(2.6), 'stable spirals', 'tx').txt(p.X(2.2), p.Y(2.6), 'unstable spirals', 'tx')
p.txt(p.X(-3.3), p.Y(0.9), 'stable nodes', 'tx').txt(p.X(3.3), p.Y(0.9), 'unstable nodes', 'tx').txt(p.X(0.12), p.Y(3.6), 'centers (T = 0)', 'sm', 'start')
F3 = fig(p.s, 640, 300, 'The trace-determinant plane divided into regions for saddles, nodes, spirals and centers',
         '<b>Figure 3.</b> The trace-determinant plane. For a 2×2 matrix the eigenvalues solve λ² − Tλ + D = 0, so T and D alone classify the origin: D < 0 saddle; above the parabola D = T²/4 spirals; below it nodes; T = 0 with D > 0 centers. The sign of T gives stability.')

T = {}
T['introduction-to-systems'] = dict(body=f'''
## why | Why systems
Most real problems have several interacting quantities: two masses coupled by springs, two tanks exchanging brine, predators and prey, currents in two loops of a circuit. Each quantity's rate of change depends on the others, giving a **system** of differential equations. A first-order system for unknowns x_{{1}}, …, x_{{n}} has the form

x_{{1}}′ = f_{{1}}(t, x_{{1}}, …, x_{{n}}), …, x_{{n}}′ = f_{{n}}(t, x_{{1}}, …, x_{{n}}).

## reduce | Higher-order equations are systems
Any nth-order equation becomes a first-order system by naming derivatives. For y″ + 3y′ + 2y = cos t, set x_{{1}} = y and x_{{2}} = y′. Then

**x_{{1}}′ = x_{{2}}, x_{{2}}′ = −2x_{{1}} − 3x_{{2}} + cos t.**

This is how numerical software solves every ODE, and it is why first-order systems are the general setting for the subject. Conversely, a 2×2 system can sometimes be reduced to one second-order equation by eliminating a variable.

## tanks | Coupled tanks
Two 100 L tanks of water are connected (Figure 1). Pure water flows into tank 1 at 4 L/min, the mixture flows from tank 1 to tank 2 at 6 L/min, from tank 2 back to tank 1 at 2 L/min, and out of tank 2 at 4 L/min, so both volumes stay at 100 L. With x_{{1}}, x_{{2}} the salt amounts:

x_{{1}}′ = −(6/100)x_{{1}} + (2/100)x_{{2}}, x_{{2}}′ = (6/100)x_{{1}} − (6/100)x_{{2}}.

Each term is a flow rate times a concentration, exactly as in single-tank problems; the coupling terms are what make it a system.

{F1}

## vector | Vector form
A linear system is written compactly with matrices:

**x′ = A(t)x + f(t),**

where x = (x_{{1}}, …, x_{{n}}) is a column vector, A is the n×n coefficient matrix and f is the forcing. For the tanks, A = [[−0.06, 0.02], [0.06, −0.06]] and f = 0. For the reduced second-order equation, A = [[0, 1], [−2, −3]] and f = (0, cos t). Vector notation turns systems into a single equation that looks like the first-order linear equation from Unit 2, and much of the theory carries over: superposition for homogeneous systems, y_{{p}} + y_{{h}} structure, and existence of solutions on any interval where A and f are continuous.

## elimination | Solving small systems by elimination
For a 2×2 system with constant coefficients, one approach is to eliminate a variable. From x′ = y, y′ = −x we get x″ = y′ = −x, so x = c_{{1}} cos t + c_{{2}} sin t and y = x′ = −c_{{1}} sin t + c_{{2}} cos t. Elimination works but gets messy for larger systems; the eigenvalue method of this unit is cleaner and generalizes.

## phase-plane | The phase plane
For a 2×2 autonomous system, a solution (x(t), y(t)) traces a curve in the xy-plane called a **trajectory**, with time as the parameter. The plane is the **phase plane**, and a picture of many trajectories is a **phase portrait**. For x′ = y, y′ = −x, every trajectory is a circle x² + y² = const traveled clockwise: the same simple harmonic motion as y″ + y = 0, seen as position against velocity. Phase portraits are the main tool of the last topic in this unit.

## existence | Existence and uniqueness for systems
If A(t) and f(t) are continuous on an interval, the IVP x′ = Ax + f, x(t_{{0}}) = x_{{0}} has a unique solution on the whole interval. For autonomous systems this means trajectories in the phase plane never cross, the same rule as for slope fields.
''', ex=[
 ('Write y″ − 4y′ + y = e^{t} as a first-order system.', ['x₁ = y, x₂ = y′', '**x₁′ = x₂, x₂′ = −x₁ + 4x₂ + e^{t}**']),
 ('Write y‴ + y = 0 as a system.', ['x₁ = y, x₂ = y′, x₃ = y″', '**x₁′ = x₂, x₂′ = x₃, x₃′ = −x₁**']),
 ('Matrix form of x′ = 2x − y, y′ = x + 3y.', ['**x′ = [[2, −1], [1, 3]]x**']),
 ('Solve x′ = 2x, y′ = x + y with x(0) = 1, y(0) = 0.', ['x = e^{2t}, y′ − y = e^{2t}', '**y = e^{2t} − e^{t}**']),
 ('Reduce x′ = y, y′ = 4x to one equation and solve.', ['x″ = 4x', '**x = c₁e^{2t} + c₂e^{−2t}, y = 2c₁e^{2t} − 2c₂e^{−2t}**']),
 ('Tank 1 (50 L) drains into tank 2 (50 L) at 5 L/min; fresh water enters tank 1 at 5 L/min; tank 2 drains at 5 L/min. System?', ['**x₁′ = −x₁/10, x₂′ = x₁/10 − x₂/10**']),
], mistakes=[
 'Forgetting the forcing term when converting a nonhomogeneous equation to a system.',
 'Using the wrong concentration in a coupling term: flow from tank 1 carries x₁/V₁, not x₂/V₂.',
 'Writing the matrix with rows and columns swapped; row i holds the coefficients of xᵢ′.',
 'Treating a trajectory in the phase plane as a graph of y against t.',
], related=['classifying-differential-equations', 'the-eigenvalue-method', 'phase-portraits-of-linear-systems'], fc=(
 'How do you turn an nth-order equation into a first-order system?',
 'Name **x₁ = y, x₂ = y′, …, xₙ = y^{(n−1)}**. Then x₁′ = x₂, …, x_{n−1}′ = xₙ, and the original equation, solved for y^{(n)}, gives xₙ′.'))

T['matrices-and-eigenvalues'] = dict(body=f'''
## matrices | Matrix essentials
This topic collects the linear algebra the systems units need. A 2×2 matrix A = [[a, b], [c, d]] multiplies a vector by rows: A(x, y) = (ax + by, cx + dy). Matrices add entrywise, multiply by rows times columns, and AB ≠ BA in general. The identity I has 1s on the diagonal and leaves vectors unchanged.

The **determinant** of a 2×2 matrix is **det A = ad − bc**; for 3×3, expand along a row. A is invertible exactly when det A ≠ 0, and then A^{{−1}} = (1/det A)[[d, −b], [−c, a]]. A system Ax = 0 has a nonzero solution exactly when det A = 0.

## eigen | Eigenvalues and eigenvectors
A nonzero vector v is an **eigenvector** of A with **eigenvalue** λ if

**Av = λv.**

A stretches its eigenvectors without turning them. Rewriting as (A − λI)v = 0, a nonzero v exists only if

**det(A − λI) = 0,**

the **characteristic equation** of A. For a 2×2 matrix it is

**λ² − (tr A)λ + det A = 0,** with tr A = a + d.

So the eigenvalues satisfy λ_{{1}} + λ_{{2}} = tr A and λ_{{1}}λ_{{2}} = det A, which is a quick check.

## finding | Finding eigenvectors
For each eigenvalue, solve (A − λI)v = 0. Because the matrix is singular, its rows are multiples of each other, so one row is enough: for a row (p, q) the vector v = (q, −p) works (or (−q, p)). Any nonzero multiple is also an eigenvector.

Example: A = [[1, 2], [2, 1]]. tr = 2, det = −3, so λ² − 2λ − 3 = 0, λ = 3 and −1. For λ = 3, A − 3I = [[−2, 2], [2, −2]], first row (−2, 2), so v = (1, 1). For λ = −1, A + I = [[2, 2], [2, 2]], v = (1, −1). Check: A(1, 1) = (3, 3) = 3(1, 1).

## complex | Complex eigenvalues
Real matrices can have complex eigenvalues, which come in conjugate pairs α ± iβ with conjugate eigenvectors. Example: A = [[0, −1], [1, 0]] (a 90° rotation) has λ² + 1 = 0, λ = ±i. For λ = i, A − iI = [[−i, −1], [1, −i]], first row (−i, −1), so v = (−1, i), or equivalently (1, −i). No real vector is merely stretched by a rotation, which is why the eigenvalues are complex. In ODEs, complex eigenvalues mean rotation in the phase plane.

## repeated | Repeated eigenvalues
If the characteristic equation has a double root, there may be two independent eigenvectors (as for A = 2I, where every vector is an eigenvector) or only one (as for [[2, 1], [0, 2]]). The second case is called **defective**, and Unit 7 handles it.

## triangular | Shortcuts
For a triangular matrix the eigenvalues are the diagonal entries. For a symmetric matrix the eigenvalues are real and eigenvectors for different eigenvalues are perpendicular. For 3×3 matrices, expand det(A − λI) along a row with zeros if possible.
''', ex=[
 ('det of [[3, −2], [4, 1]].', ['3·1 − (−2)(4)', '**11**']),
 ('Eigenvalues of [[4, 1], [2, 3]].', ['λ² − 7λ + 10 = 0', '**λ = 5, 2**']),
 ('Eigenvectors of [[4, 1], [2, 3]].', ['λ = 5: row (−1, 1) ⟹ (1, 1)', 'λ = 2: row (2, 1) ⟹ (1, −2)', '**(1, 1) and (1, −2)**']),
 ('Eigenvalues of [[1, −2], [2, 1]].', ['λ² − 2λ + 5 = 0', '**λ = 1 ± 2i**']),
 ('Eigenvector of [[1, −2], [2, 1]] for λ = 1 + 2i.', ['A − λI = [[−2i, −2], [2, −2i]]', 'row (−2i, −2) ⟹ v = (−2, 2i) ∼ **(1, −i)**']),
 ('Eigenvalues of [[2, 5, 1], [0, −1, 3], [0, 0, 4]].', ['triangular', '**2, −1, 4**']),
 ('Inverse of [[2, 1], [5, 3]].', ['det = 1', '**[[3, −1], [−5, 2]]**']),
], mistakes=[
 'Computing det(A) − λ instead of det(A − λI).',
 'Forgetting that eigenvectors must be nonzero; v = 0 always solves (A − λI)v = 0.',
 'Getting the sign of the trace term wrong: λ² − (tr A)λ + det A.',
 'Rejecting a correct eigenvector because it differs from the answer key by a scalar multiple.',
], related=['the-eigenvalue-method', 'phase-portraits-of-linear-systems', 'repeated-eigenvalues'], fc=(
 'What is the characteristic equation of a 2×2 matrix, and what quick checks does it give?',
 '**λ² − (tr A)λ + det A = 0**. The eigenvalues satisfy **λ₁ + λ₂ = tr A** and **λ₁λ₂ = det A**.'))

T['the-eigenvalue-method'] = dict(body=f'''
## guess | The guess
For a constant-coefficient homogeneous system **x′ = Ax**, try a solution of the form x = ve^{{λt}}, with v a constant vector. Then x′ = λve^{{λt}} and Ax = Ave^{{λt}}, so the system holds exactly when **Av = λv**: λ must be an eigenvalue and v an eigenvector. The same idea as the characteristic equation for y″ + py′ + qy = 0, now with a matrix.

## real | Distinct real eigenvalues
If an n×n matrix A has n distinct real eigenvalues λ_{{1}}, …, λ_{{n}} with eigenvectors v_{{1}}, …, v_{{n}}, the general solution is

**x = c_{{1}}v_{{1}}e^{{λ_{{1}}t}} + … + c_{{n}}v_{{n}}e^{{λ_{{n}}t}}.**

Example: x′ = [[1, 2], [2, 1]]x. From the previous topic, λ = 3 with v = (1, 1) and λ = −1 with v = (1, −1). So

x = c_{{1}}(1, 1)e^{{3t}} + c_{{2}}(1, −1)e^{{−t}}.

With x(0) = (3, 1): c_{{1}} + c_{{2}} = 3, c_{{1}} − c_{{2}} = 1, so c_{{1}} = 2, c_{{2}} = 1, and x_{{1}} = 2e^{{3t}} + e^{{−t}}, x_{{2}} = 2e^{{3t}} − e^{{−t}}.

Each term has a simple meaning: along the eigenvector direction, the solution just scales by e^{{λt}}. These are the **straight-line solutions** of the phase portrait.

## complex | Complex eigenvalues
If λ = α + iβ with eigenvector v = a + ib (a, b real vectors), then ve^{{λt}} is a complex solution, and its real and imaginary parts are two real solutions:

**x_{{1}} = e^{{αt}}(a cos βt − b sin βt), x_{{2}} = e^{{αt}}(a sin βt + b cos βt).**

The conjugate eigenvalue gives nothing new. Example: x′ = [[1, −2], [2, 1]]x has λ = 1 ± 2i with v = (1, −i) = (1, 0) + i(0, −1), so a = (1, 0), b = (0, −1). Then

x = c_{{1}}e^{{t}}(cos 2t, sin 2t) + c_{{2}}e^{{t}}(sin 2t, −cos 2t).

Solutions spiral outward (α = 1 > 0) while rotating at angular frequency 2.

## fundamental | The fundamental matrix
Put n independent solutions as columns of a matrix X(t), the **fundamental matrix**. The general solution is x = X(t)c, and the IVP x(0) = x_{{0}} is solved by c = X(0)^{{−1}}x_{{0}}. Independence is tested by det X(t) ≠ 0, the system version of the Wronskian.

## tanks-solved | The two tanks, solved
For the tanks of [[introduction-to-systems|Introduction to Systems]], A = [[−0.06, 0.02], [0.06, −0.06]]. tr = −0.12, det = 0.0036 − 0.0012 = 0.0024, so λ² + 0.12λ + 0.0024 = 0 and λ = −0.06 ± √0.0012 ≈ −0.0254, −0.0946. Both negative: all salt eventually washes out, with the slower rate 0.0254 per minute dominating the long run. The eigenvector of the slow mode, (1, √3) ≈ (1, 1.73), says that late in the process tank 2 holds about 1.73 times as much salt as tank 1.

## stability | Stability from eigenvalues
The origin is a solution (equilibrium) of x′ = Ax. If every eigenvalue has negative real part, every solution tends to 0: the origin is **asymptotically stable**. If any eigenvalue has positive real part, some solutions grow. This is the same rule as for single equations, now for systems, and it is how engineers check stability of a control system or an electrical network.
''', ex=[
 ('Solve x′ = [[3, 0], [0, −2]]x.', ['diagonal: eigenvalues 3, −2', '**x = c₁(1, 0)e^{3t} + c₂(0, 1)e^{−2t}**']),
 ('Solve x′ = [[4, 1], [2, 3]]x.', ['λ = 5, v = (1, 1); λ = 2, v = (1, −2)', '**x = c₁(1, 1)e^{5t} + c₂(1, −2)e^{2t}**']),
 ('Solve x′ = [[1, 1], [4, 1]]x, x(0) = (2, 0).', ['λ = 3, (1, 2); λ = −1, (1, −2)', 'c₁ + c₂ = 2, 2c₁ − 2c₂ = 0', '**x = (1, 2)e^{3t} + (1, −2)e^{−t}**']),
 ('Solve x′ = [[0, 1], [−4, 0]]x.', ['λ = ±2i, v = (1, 2i), a = (1, 0), b = (0, 2)', '**x = c₁(cos 2t, −2sin 2t) + c₂(sin 2t, 2cos 2t)**']),
 ('Is the origin stable for x′ = [[−3, 1], [1, −3]]x?', ['λ = −2, −4', '**yes, asymptotically stable**']),
 ('Solve x′ = [[−1, −4], [1, −1]]x.', ['λ = −1 ± 2i; for −1 + 2i, v = (2, −i)', 'a = (2, 0), b = (0, −1)', '**x = c₁e^{−t}(2cos 2t, sin 2t) + c₂e^{−t}(2sin 2t, −cos 2t)**']),
], mistakes=[
 'Pairing an eigenvector with the wrong eigenvalue.',
 'Using both complex conjugate eigenvalues and getting four solutions for a 2×2 system.',
 'Forgetting the minus sign in e^{αt}(a cos βt − b sin βt).',
 'Solving for the constants with the eigenvalues instead of with x(0) = c₁v₁ + c₂v₂.',
], related=['matrices-and-eigenvalues', 'phase-portraits-of-linear-systems', 'repeated-eigenvalues'], fc=(
 'Why does x = v e^{λt} solve x′ = Ax exactly when v is an eigenvector with eigenvalue λ?',
 'Substituting gives **λve^{λt} = Ave^{λt}**; cancelling e^{λt} leaves **Av = λv**, the eigenvector equation.'))

T['phase-portraits-of-linear-systems'] = dict(body=f'''
## idea | Reading the eigenvalues as pictures
For a 2×2 system x′ = Ax with det A ≠ 0, the only equilibrium is the origin, and the eigenvalues decide what every trajectory looks like near it and far from it. There are only a handful of possibilities (Figure 2).

{F2}

## saddle | Saddle: real eigenvalues of opposite signs
λ_{{1}} > 0 > λ_{{2}}. Along v_{{2}} solutions come straight in; along v_{{1}} they go straight out. Every other trajectory comes in roughly along v_{{2}}, turns, and leaves along v_{{1}}: hyperbola-like curves. A saddle is **unstable**: almost every solution runs away.

## node | Node: real eigenvalues of the same sign
Both negative: a **stable node** (sink); every solution goes to the origin. Both positive: an **unstable node** (source). Trajectories are tangent at the origin to the eigenvector of the eigenvalue **closest to zero** (the slow direction) and become parallel to the other eigenvector far away. The figure shows λ = −1, −2: curves enter along the x-axis, the slow direction.

## spiral | Spiral: complex eigenvalues α ± iβ with α ≠ 0
Solutions rotate at angular frequency β while the distance changes like e^{{αt}}. α < 0 gives a **stable spiral** (spiral sink), α > 0 an **unstable spiral** (spiral source). To find the direction of rotation, compute the velocity at one point, say (1, 0): x′ = A(1, 0) is the first column of A. If its second entry is positive, the trajectory through (1, 0) moves upward, which means counterclockwise.

## center | Center: purely imaginary eigenvalues
α = 0: closed orbits (ellipses) around the origin. Solutions oscillate forever without growing or decaying. A center is **stable but not asymptotically stable**: nearby solutions stay nearby but do not approach. Undamped springs give centers; any friction turns them into stable spirals.

## degenerate | Borderline cases
Repeated eigenvalues give **proper nodes** (stars, if A = λI, with all straight-line trajectories) or **improper nodes** (one eigenvector, trajectories all tangent to it). If det A = 0 there is a line of equilibria. These are the boundaries between the main types and are studied in Unit 7.

## trace-det | The trace-determinant plane
Since the eigenvalues solve λ² − Tλ + D = 0 with T = tr A and D = det A, the two numbers T and D classify everything (Figure 3):

- **D < 0:** saddle.
- **D > 0 and T² − 4D < 0:** spiral (center if T = 0), stable if T < 0.
- **D > 0 and T² − 4D > 0:** node, stable if T < 0.
- **T² = 4D:** degenerate node.

{F3}

The plane is a map of all possible 2×2 linear systems. Changing a parameter (such as damping) moves the point in the plane, and crossing a curve changes the picture: crossing T = 0 with D > 0 turns a stable spiral into an unstable one, which is the linear version of the Hopf bifurcation in Unit 10.

## sketch | How to sketch a portrait
1) Compute T, D and the eigenvalues; classify.
2) For real eigenvalues, draw the eigenvector lines and mark arrows in or out by the sign of each eigenvalue.
3) Fill in trajectories: for nodes, tangent to the slow eigenvector at the origin; for saddles, hyperbolas between the lines.
4) For complex eigenvalues, find the rotation direction from one velocity vector and draw spirals or ellipses.
5) Check one or two arrows against A times a point.

## mass-spring | The damped spring as a portrait
x″ + cx′ + kx = 0 becomes the system with A = [[0, 1], [−k, −c]], T = −c and D = k. As damping c increases from 0, the point moves left along the horizontal line D = k: center (c = 0), stable spiral (underdamped), degenerate node (critical, c² = 4k), stable node (overdamped). The three damping regimes of Unit 5 are three regions of Figure 3.
''', ex=[
 ('Classify the origin for A = [[2, 1], [1, −2]].', ['D = −5 < 0', '**saddle (unstable)**']),
 ('Classify A = [[−2, 1], [0, −3]].', ['triangular, λ = −2, −3', '**stable node**']),
 ('Classify A = [[1, −5], [1, −1]].', ['T = 0, D = 4', '**center**']),
 ('Classify A = [[−1, 2], [−2, −1]] and give the rotation direction.', ['λ = −1 ± 2i: stable spiral', 'A(1, 0) = (−1, −2): moves down at (1, 0)', '**stable spiral, clockwise**']),
 ('For x″ + cx′ + 9x = 0, which c gives a degenerate node?', ['T² = 4D: c² = 36', '**c = 6**']),
 ('A node with λ = −1 along (1, 0) and λ = −5 along (1, 1): which direction do trajectories enter along?', ['slow eigenvalue −1', '**along (1, 0)**']),
 ('Classify A = [[3, 2], [−2, 3]].', ['T = 6, D = 13, T² − 4D < 0', '**unstable spiral**']),
], mistakes=[
 'Drawing node trajectories tangent to the fast eigenvector at the origin; they come in along the slow one.',
 'Calling a center asymptotically stable; solutions circle forever.',
 'Deciding the rotation direction from the eigenvalues alone; you need a velocity vector.',
 'Forgetting that a negative determinant always means a saddle, whatever the trace.',
], related=['the-eigenvalue-method', 'mechanical-vibrations', 'stability-of-critical-points'], fc=(
 'How do the trace T and determinant D of a 2×2 matrix classify the origin of x′ = Ax?',
 '**D < 0: saddle.** D > 0 with **T² < 4D: spiral** (center if T = 0); with **T² > 4D: node**. In each case **T < 0 is stable**, T > 0 unstable.'))

U = dict(
 overview='Lebl Chapter 3.1 to 3.5. Several unknowns that influence each other form a system. Any higher-order equation is a first-order system; linear systems are written x′ = Ax; the eigenvalues and eigenvectors of A solve them; and the phase portrait shows every solution as a curve in the plane.',
 through='''**Everything is a first-order system.** Naming derivatives turns any equation into x′ = Ax + f, the form numerical software uses and the form the theory is clearest in.

**Eigenvectors are the directions that do not turn.** Along an eigenvector a solution simply scales by e^{λt}; the general solution is a combination of these modes, with complex eigenvalues giving rotation.

**Two numbers classify a planar system.** The trace and determinant locate A in a map of saddles, nodes, spirals and centers, and the sign of the trace gives stability.''',
 formulas=[
  ('x′ = Ax + f(t)', 'linear system in vector form', 'introduction-to-systems'),
  ('det(A − λI) = 0', 'characteristic equation', 'matrices-and-eigenvalues'),
  ('λ² − (tr A)λ + det A = 0', '2×2 eigenvalues; λ₁ + λ₂ = T, λ₁λ₂ = D', 'matrices-and-eigenvalues'),
  ('x = c₁v₁e^{λ₁t} + c₂v₂e^{λ₂t}', 'distinct real eigenvalues', 'the-eigenvalue-method'),
  ('e^{αt}(a cos βt − b sin βt), e^{αt}(a sin βt + b cos βt)', 'complex λ = α + iβ, v = a + ib', 'the-eigenvalue-method'),
  ('D < 0 saddle; T² < 4D spiral; T² > 4D node', 'trace-determinant classification; T < 0 stable', 'phase-portraits-of-linear-systems'),
 ],
 glossary=[
  ('System of ODEs', 'Several differential equations for several unknown functions that appear in each other\u2019s equations.', 'introduction-to-systems'),
  ('Phase plane', 'The plane of (x, y) values in which solutions of a planar system are drawn as trajectories.', 'introduction-to-systems'),
  ('Trajectory', 'The curve traced in the phase plane by a solution (x(t), y(t)).', 'introduction-to-systems'),
  ('Eigenvalue', 'A number λ with Av = λv for some nonzero vector v.', 'matrices-and-eigenvalues'),
  ('Eigenvector', 'A nonzero vector v that A only stretches: Av = λv.', 'matrices-and-eigenvalues'),
  ('Determinant', 'For a 2×2 matrix, ad − bc; zero exactly when the matrix is not invertible.', 'matrices-and-eigenvalues'),
  ('Trace', 'The sum of the diagonal entries of a matrix, equal to the sum of its eigenvalues.', 'matrices-and-eigenvalues'),
  ('Fundamental matrix', 'A matrix whose columns are n independent solutions of x′ = Ax.', 'the-eigenvalue-method'),
  ('Saddle', 'An equilibrium with real eigenvalues of opposite signs; unstable, with one incoming and one outgoing direction.', 'phase-portraits-of-linear-systems'),
  ('Node', 'An equilibrium with real eigenvalues of one sign; all trajectories enter (stable) or leave (unstable).', 'phase-portraits-of-linear-systems'),
  ('Spiral point', 'An equilibrium with complex eigenvalues α ± iβ, α ≠ 0; trajectories spiral in or out.', 'phase-portraits-of-linear-systems'),
  ('Center', 'An equilibrium with purely imaginary eigenvalues; trajectories are closed orbits.', 'phase-portraits-of-linear-systems'),
  ('Phase portrait', 'A picture of representative trajectories of a planar system.', 'phase-portraits-of-linear-systems'),
 ],
 deck=[
  ('In a node, which eigenvector are trajectories tangent to at the origin?', 'The one belonging to the eigenvalue **closest to zero** (the slow direction): the fast component dies off first, leaving motion along the slow eigenvector.', 'phase-portraits-of-linear-systems'),
  ('How do you find the direction of rotation for a spiral or center?', 'Compute a velocity, e.g. **A(1, 0) = first column of A**. If its second entry is positive, the trajectory through (1, 0) moves up: **counterclockwise**.', 'phase-portraits-of-linear-systems'),
 ],
 bank=[
  ('introduction-to-systems', 'Systems', [
    ('Write y″ + ty′ − y = 0 as a system.', ['**x₁′ = x₂, x₂′ = x₁ − tx₂**']),
  ]),
  ('matrices-and-eigenvalues', 'Eigenvalues', [
    ('Eigenvalues and eigenvectors of [[2, 3], [3, 2]].', ['λ = 5: (1, 1); λ = −1: (1, −1)']),
    ('Eigenvalues of [[0, 1], [−2, −2]].', ['λ² + 2λ + 2', '**λ = −1 ± i**']),
  ]),
  ('the-eigenvalue-method', 'Eigenvalue method', [
    ('Solve x′ = [[2, 3], [3, 2]]x, x(0) = (0, 2).', ['c₁ + c₂ = 0, c₁ − c₂ = 2', '**x = (1, 1)e^{5t} − (1, −1)e^{−t}**']),
    ('Solve x′ = [[0, 1], [−2, −2]]x.', ['λ = −1 + i, v = (1, −1 + i): a = (1, −1), b = (0, 1)', '**x = c₁e^{−t}(cos t, −cos t − sin t) + c₂e^{−t}(sin t, cos t − sin t)**']),
  ]),
  ('phase-portraits-of-linear-systems', 'Phase portraits', [
    ('Classify [[1, 4], [1, 1]].', ['T = 2, D = −3', '**saddle**']),
    ('Classify [[−4, 1], [−1, −2]].', ['T = −6, D = 9, T² = 4D', '**degenerate stable node**']),
    ('Classify [[0, 2], [−3, −1]].', ['T = −1, D = 6, T² < 4D', '**stable spiral**']),
  ]),
 ],
 guide='''Unit 6 moves from one unknown to several. The matrix topic is a toolkit; skim it if your linear algebra is fresh.

1) **Introduction to Systems.** Systems from models and from higher-order equations, vector form, the phase plane.
2) **Matrices and Eigenvalues.** Determinants, inverses, eigenvalues and eigenvectors, complex eigenvalues.
3) **The Eigenvalue Method.** Solving x′ = Ax for real and complex eigenvalues, fundamental matrices, stability.
4) **Phase Portraits of Linear Systems.** Saddles, nodes, spirals, centers, and the trace-determinant plane.

**What to be able to do when you finish.** Convert equations to systems; solve 2×2 (and simple 3×3) systems with eigenvalues; classify and sketch phase portraits.''',
 fc=('What is the general solution of x′ = Ax for a 2×2 matrix with distinct real eigenvalues, and what does each term mean?', '**x = c₁v₁e^{λ₁t} + c₂v₂e^{λ₂t}**. Each term is a **straight-line solution** along an eigenvector that grows or decays at the rate of its eigenvalue.'),
)
