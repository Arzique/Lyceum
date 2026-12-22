# Unit 10: Nonlinear Systems (Lebl 8.1 to 8.5)
import math
from de_helpers import *

# Fig 1: competing species with nullclines
p = Plot(60, 20, 300, 260, (0, 3.2), (0, 3.2), True, [0, 1, 2, 3], [0, 1, 2, 3])
F = lambda x, y: (x * (3 - x - 2 * y), y * (2 - x - y))
phase_field(p, F, rng(0.2, 3.0, 0.35), rng(0.2, 3.0, 0.35), 11)
p.line(0, 1.5, 3, 0, 'c2').line(0, 2, 2, 0, 'c3')
for a, b in [(0.1, 3.1), (3.1, 3.1), (3.1, 0.6), (0.3, 0.2), (2.5, 2.8), (0.6, 3.1), (3.1, 1.6)]:
    traj(p, F, a, b, 12, 800, 'c1', False, 0.15)
for (a, b, k) in [(0, 0, 'dt2'), (3, 0, 'dt'), (0, 2, 'dt'), (1, 1, 'dt2')]:
    p.pt(a, b, k, 5)
p.txt(p.X(3.1), p.Y(0.2), '(3, 0)', 'sm', 'end').txt(p.X(0.08), p.Y(2.15), '(0, 2)', 'sm', 'start').txt(p.X(1.08), p.Y(1.15), 'saddle (1, 1)', 'sm', 'start')
s = p.s + tx(470, 60, 'x′ = x(3 − x − 2y)', 'tx') + tx(470, 82, 'y′ = y(2 − x − y)', 'tx')
s += tx(470, 120, 'amber: x-nullcline  x + 2y = 3', 'sm') + tx(470, 140, 'pink: y-nullcline  x + y = 2', 'sm') + tx(470, 170, 'teal dots: stable nodes', 'sm') + tx(470, 190, 'amber dots: unstable', 'sm')
F1 = fig(s, 640, 310, 'Phase portrait of a competing species model with two stable equilibria',
         '<b>Figure 1.</b> Two species competing for the same resource. The nullclines cross at the saddle (1, 1). Depending on where it starts, the system ends at (3, 0) or (0, 2): one species always drives the other out. The saddle\u2019s incoming trajectories divide the two outcomes.')
# Fig 2: pendulum
p = Plot(50, 20, 560, 240, (-7, 7), (-3, 3), True, [-6, -3, 0, 3, 6], [-2, 0, 2])
G = lambda x, y: (y, -math.sin(x))
phase_field(p, G, rng(-6.5, 6.5, 0.8), rng(-2.6, 2.6, 0.65), 11)
for E in [0.3, 0.9, 1.6]:
    pts = [(x, math.sqrt(max(0, 2 * (E - (1 - math.cos(x)))))) for x in [i * 0.01 for i in range(-700, 701)]]
    for c in range(-1, 2):
        poly2(p, [(x + 2 * math.pi * c, y) for x, y in pts if y > 0 or abs(x) < 3], 'c1')
        poly2(p, [(x + 2 * math.pi * c, -y) for x, y in pts if y > 0 or abs(x) < 3], 'c1')
sep = [(x, 2 * math.cos(x / 2)) for x in [i * 0.01 for i in range(-700, 701)]]
poly2(p, [(x, y) for x, y in sep if abs(x) <= math.pi], 'c2'); poly2(p, [(x, -y) for x, y in sep if abs(x) <= math.pi], 'c2')
poly2(p, [(x + 2 * math.pi, y) for x, y in sep if abs(x) <= math.pi], 'c2'); poly2(p, [(x + 2 * math.pi, -y) for x, y in sep if abs(x) <= math.pi], 'c2')
poly2(p, [(x - 2 * math.pi, y) for x, y in sep if abs(x) <= math.pi], 'c2'); poly2(p, [(x - 2 * math.pi, -y) for x, y in sep if abs(x) <= math.pi], 'c2')
for E in [2.6]:
    poly2(p, [(x, math.sqrt(2 * (E - 1 + math.cos(x)))) for x in [i * 0.02 for i in range(-350, 351)]], 'c3')
    poly2(p, [(x, -math.sqrt(2 * (E - 1 + math.cos(x)))) for x in [i * 0.02 for i in range(-350, 351)]], 'c3')
p.txt(p.X(0), p.Y(-0.2) + 16, 'swinging', 'sm').txt(p.X(-6.8), p.Y(2.75), 'spinning over the top', 'sm', 'start').txt(p.X(3.3), p.Y(0.15), 'θ = π', 'sm', 'start')
F2 = fig(p.s, 640, 290, 'Phase portrait of the pendulum with closed orbits, separatrices and spinning trajectories',
         '<b>Figure 2.</b> The undamped pendulum θ″ = −sin θ in the (θ, ω) plane. Closed orbits around θ = 0, ±2π are swings (centers). The amber separatrices run into the saddles at θ = ±π (the pendulum balanced upside down). Outside them, the pendulum spins over the top forever (pink).')
# Fig 3: van der Pol
p = Plot(170, 15, 300, 260, (-3.5, 3.5), (-3.5, 3.5), True, [-3, 0, 3], [-3, 0, 3])
V = lambda x, y: (y, 1.0 * (1 - x * x) * y - x)
phase_field(p, V, rng(-3.2, 3.2, 0.8), rng(-3.2, 3.2, 0.8), 11)
traj(p, V, 0.1, 0, 30, 3000, 'c1', False, 0.05)
traj(p, V, 3.2, 3.2, 30, 3000, 'c3', False, 0.02)
F3 = fig(p.s, 640, 290, 'Van der Pol oscillator: trajectories from inside and outside spiraling onto one closed loop',
         '<b>Figure 3.</b> The van der Pol oscillator x″ − μ(1 − x²)x′ + x = 0 with μ = 1. A trajectory starting near the unstable origin (teal) spirals out, one starting far away (pink) spirals in, and both settle onto the same closed loop: a stable limit cycle.')

T = {}
T['critical-points-and-linearization'] = dict(body=f'''
## autonomous | Autonomous planar systems
A two-dimensional autonomous system

**x′ = f(x, y), y′ = g(x, y)**

describes two interacting quantities whose rules do not depend on time: populations, chemical concentrations, a pendulum's angle and angular velocity. Nonlinear systems rarely have formula solutions, so the goal is qualitative: find the equilibria, understand the behavior near each, and assemble a global picture.

## critical | Critical points
A **critical point** (equilibrium) is a point where both rates vanish: f(x_{{0}}, y_{{0}}) = 0 and g(x_{{0}}, y_{{0}}) = 0. To find them, solve the two equations simultaneously, being careful to catch every case when factoring. Example: x′ = x(3 − x − 2y), y′ = y(2 − x − y). The first equation is zero when x = 0 or x + 2y = 3; the second when y = 0 or x + y = 2. Taking every pair: (0, 0), (0, 2), (3, 0), and (1, 1) from x + 2y = 3 with x + y = 2.

## nullclines | Nullclines
The curves f = 0 (the **x-nullcline**, where motion is purely vertical) and g = 0 (the **y-nullcline**, where motion is purely horizontal) organize the phase plane. Critical points are where an x-nullcline meets a y-nullcline. Between nullclines, the signs of f and g are fixed, so the direction of motion (up-right, down-left and so on) is known in each region. Sketching nullclines with direction arrows is the first step of any phase-plane analysis (Figure 1).

{F1}

## jacobian | Linearization
Near a critical point (x_{{0}}, y_{{0}}), replace f and g by their tangent-plane approximations. With u = x − x_{{0}}, v = y − y_{{0}}, and f(x_{{0}}, y_{{0}}) = 0,

f ≈ f_{{x}}u + f_{{y}}v, g ≈ g_{{x}}u + g_{{y}}v.

So near the critical point the system behaves like the linear system (u, v)′ = J(u, v), where

**J = [[f_{{x}}, f_{{y}}], [g_{{x}}, g_{{y}}]]** evaluated at the critical point,

the **Jacobian matrix**. Each critical point gets its own J, and Unit 6's classification (saddle, node, spiral, center) applies to it.

## example | Linearizing the competition model
For f = 3x − x² − 2xy, g = 2y − xy − y²: J = [[3 − 2x − 2y, −2x], [−y, 2 − x − 2y]].

- At (0, 0): J = [[3, 0], [0, 2]], eigenvalues 3 and 2: unstable node.
- At (3, 0): J = [[−3, −6], [0, −1]], eigenvalues −3, −1: stable node.
- At (0, 2): J = [[−1, 0], [−2, −2]], eigenvalues −1, −2: stable node.
- At (1, 1): J = [[−1, −2], [−1, −1]], T = −2, D = 1 − 2 = −1 < 0: saddle.

Two stable nodes and a saddle between them: the species cannot coexist, and the winner depends on the starting numbers. The two trajectories that run into the saddle are **separatrices** dividing the plane into the two basins of attraction.

## systems-from | Second-order equations
A nonlinear second-order equation x″ = F(x, x′) becomes the system x′ = y, y′ = F(x, y). Its critical points lie on the x-axis (y = 0) where F(x, 0) = 0: the equilibrium positions. The pendulum θ″ = −(g/L)sin θ has critical points at θ = kπ, ω = 0.
''', ex=[
 ('Critical points of x′ = y, y′ = x − x³.', ['y = 0, x(1 − x²) = 0', '**(0, 0), (1, 0), (−1, 0)**']),
 ('Jacobian of x′ = y, y′ = x − x³.', ['**J = [[0, 1], [1 − 3x², 0]]**']),
 ('Classify each critical point of x′ = y, y′ = x − x³.', ['(0, 0): [[0, 1], [1, 0]], D = −1: saddle', '(±1, 0): [[0, 1], [−2, 0]], λ = ±i√2', '**saddle at 0; centers (linearly) at ±1**']),
 ('Critical points of x′ = x − xy, y′ = −y + xy.', ['x(1 − y) = 0, y(x − 1) = 0', '**(0, 0), (1, 1)**']),
 ('Jacobian of x′ = x − xy, y′ = −y + xy at (1, 1).', ['[[1 − y, −x], [y, −1 + x]]', '**[[0, −1], [1, 0]]**']),
 ('x-nullclines of x′ = x(2 − x − y).', ['**x = 0 and x + y = 2**']),
], mistakes=[
 'Missing critical points by solving f = 0 and g = 0 with only one factor of each.',
 'Evaluating the Jacobian at the origin for every critical point.',
 'Mixing up the order: the first row holds the partial derivatives of f.',
 'Calling the x-nullcline the curve where x = 0; it is where x′ = 0.',
], related=['stability-of-critical-points', 'phase-portraits-of-linear-systems', 'nonlinear-models'], fc=(
 'How do you linearize x′ = f(x, y), y′ = g(x, y) at a critical point?',
 'Evaluate the **Jacobian J = [[f_x, f_y], [g_x, g_y]]** at the point; near it the system behaves like **(u, v)′ = J(u, v)** with u, v the displacements from the point.'))

T['stability-of-critical-points'] = dict(body=f'''
## stability | Kinds of stability
A critical point is **stable** if solutions starting close to it stay close for all future time, **asymptotically stable** if in addition they approach it, and **unstable** otherwise. A center is stable but not asymptotically stable; a stable node or spiral is asymptotically stable; a saddle is unstable.

## theorem | When linearization tells the truth
Linearization is only an approximation, so when does the linear picture match the nonlinear one? The answer (the **Hartman-Grobman theorem**, in the form used in practice):

> If the Jacobian at a critical point has **no eigenvalue with zero real part**, then the nonlinear system near that point looks like its linearization: a saddle stays a saddle, a node a node, a spiral a spiral, with the same stability.

Such critical points are called **hyperbolic**, and the system is **almost linear** there. The borderline cases are not decided by linearization:

- **Linear center (purely imaginary eigenvalues):** the nonlinear system may have a center, a stable spiral or an unstable spiral. Small nonlinear terms decide.
- **Zero eigenvalue:** anything can happen.
- **Repeated real eigenvalues:** the stability carries over, but a node may become a spiral-like node.

## centers | Deciding a borderline center
Example: x′ = −y − x³, y′ = x. The linearization [[0, −1], [1, 0]] is a center. But with V = x² + y², V′ = 2x(−y − x³) + 2y(x) = −2x⁴ ≤ 0, so trajectories cut inward across circles: the origin is a **stable spiral** for the nonlinear system. A function like V that decreases along trajectories is a **Lyapunov function**, and finding one proves stability without solving anything.

Conversely, if the system has a **conserved quantity** E(x, y) (constant along trajectories) with a strict minimum at the critical point, then trajectories stay on the closed level curves of E around it, and the point is a genuine nonlinear **center**. This is how the pendulum's swings are proved to be closed orbits.

## classify | A classification procedure
1) Find all critical points.
2) Compute the Jacobian at each and its trace T, determinant D and eigenvalues.
3) Classify by the trace-determinant rules. If the point is hyperbolic, the nonlinear behavior is the same.
4) For linear centers or zero eigenvalues, look for a conserved quantity or a Lyapunov function, or use numerical trajectories.
5) Sketch: draw nullclines, the local pictures at each point (eigenvector directions for saddles and nodes), separatrices, and fill in.

## example | Example: damped pendulum
θ′ = ω, ω′ = −sin θ − cω with c > 0. The Jacobian is [[0, 1], [−cos θ, −c]]. At (0, 0): T = −c < 0, D = 1 > 0, so a stable spiral or node, hyperbolic, and therefore the hanging pendulum is asymptotically stable. At (π, 0): cos π = −1, so J = [[0, 1], [1, −c]] and D = −1 < 0: a saddle, unstable. The undamped case c = 0 gives T = 0 at the origin, a borderline center, and the conserved energy settles it (next topic).

## basin | Basins of attraction
Each asymptotically stable critical point attracts a region of initial conditions, its **basin of attraction**. Basins are separated by the stable trajectories of saddles (separatrices). In the competition model of the last topic the line of separatrices through (1, 1) decides which species wins.
''', ex=[
 ('Is (0, 0) hyperbolic for x′ = x + y², y′ = −2y + x²?', ['J = [[1, 0], [0, −2]]', '**yes: saddle, nonlinear saddle too**']),
 ('x′ = −x + y², y′ = −y. Stability of (0, 0)?', ['J = [[−1, 0], [0, −1]]', '**asymptotically stable**']),
 ('x′ = y, y′ = −x + y³: linearization and conclusion?', ['J = [[0, 1], [−1, 0]]: linear center', 'V = x² + y²: V′ = 2y⁴ ≥ 0', '**unstable spiral (nonlinear)**']),
 ('Classify (π, 0) for θ′ = ω, ω′ = −sin θ.', ['J = [[0, 1], [1, 0]], D = −1', '**saddle**']),
 ('Does x′ = y, y′ = −x³ have a center at 0?', ['J has a zero eigenvalue (degenerate)', 'E = y²/2 + x⁴/4 conserved, minimum at 0', '**yes, a nonlinear center**']),
 ('Classify (1, 1) for x′ = x − xy, y′ = −y + xy (linearly).', ['J = [[0, −1], [1, 0]]', '**linear center; needs a conserved quantity to decide**']),
], mistakes=[
 'Trusting a linear center to be a nonlinear center.',
 'Forgetting to recompute the Jacobian at each critical point.',
 'Calling a center asymptotically stable.',
 'Using linearization at a point where the Jacobian has a zero eigenvalue.',
], related=['critical-points-and-linearization', 'phase-portraits-of-linear-systems', 'nonlinear-models'], fc=(
 'When does the linearization at a critical point correctly predict the nonlinear behavior?',
 'When the point is **hyperbolic**: **no eigenvalue of the Jacobian has zero real part**. Then saddles, nodes and spirals and their stability carry over. Linear centers and zero eigenvalues are undecided.'))

T['nonlinear-models'] = dict(body=f'''
## pendulum | The pendulum
A rigid pendulum of length L obeys θ″ = −(g/L) sin θ. With ω = θ′ (and units where g/L = 1) the system is θ′ = ω, ω′ = −sin θ. The energy

**E = ω²/2 + (1 − cos θ)**

is conserved: E′ = ωω′ + sin θ·θ′ = ω(−sin θ) + ω sin θ = 0. So trajectories lie on level curves of E (Figure 2):

- small E: closed orbits around θ = 0, the pendulum swinging (genuine centers, since E has a minimum there);
- E = 2: the **separatrices**, running into the inverted position θ = ±π, a saddle;
- E > 2: the pendulum has enough energy to go over the top and spins forever.

{F2}

The small-angle approximation sin θ ≈ θ gives the harmonic oscillator of Unit 5 and is accurate only for the small closed orbits; the period of large swings is longer.

## lotka | Predator and prey
Let x be prey (rabbits) and y predators (foxes). Prey grow on their own and are eaten; predators die on their own and grow by eating:

**x′ = ax − bxy, y′ = −cy + dxy** (Lotka-Volterra).

Critical points: (0, 0), a saddle, and (c/d, a/b), where the Jacobian [[0, −bc/d], [ad/b, 0]] has purely imaginary eigenvalues. Linearization cannot decide, but separating dy/dx = y(−c + dx)/(x(a − by)) gives the conserved quantity

**H = dx − c ln x + by − a ln y,**

which has a minimum at the coexistence point. So orbits are closed: populations **cycle forever**, with the predator peak lagging behind the prey peak. The averages over one cycle equal the equilibrium values (c/d, a/b), which leads to Volterra's principle: harvesting both species moderately raises the average prey and lowers the average predators.

## competition | Competing species
Two species sharing a resource: x′ = x(a_{{1}} − b_{{1}}x − c_{{1}}y), y′ = y(a_{{2}} − b_{{2}}y − c_{{2}}x). Each grows logistically and is harmed by the other. The outcome depends on how the nullclines cross:

- If the coexistence point is a **saddle**, as in [[critical-points-and-linearization|the earlier example]], one species always wins: **competitive exclusion**.
- If it is a **stable node**, the species coexist. This happens when each species limits itself more than it limits the other (b_{{1}}b_{{2}} > c_{{1}}c_{{2}}).

## damped | Damped and other oscillators
Adding friction to the pendulum (−cω) makes E decrease: E′ = −cω² ≤ 0. The closed orbits become inward spirals and every swing eventually dies at θ = 0 (or 2π, …, depending on how many times it went over the top). A spring with a hardening term, x″ + x + x³ = 0 (Duffing), also conserves an energy y²/2 + x²/2 + x⁴/4 and has only closed orbits, but its frequency now depends on amplitude, a signature of nonlinearity.

## epidemics | Epidemics (SIR)
Susceptible S, infected I: S′ = −βSI, I′ = βSI − γI. Infections grow only while S > γ/β, the threshold; the ratio R_{{0}} = βS_{{0}}/γ decides whether an outbreak takes off. Dividing gives dI/dS = −1 + γ/(βS), so I + S − (γ/β)ln S is conserved, which predicts the final size of the epidemic without solving for time.
''', ex=[
 ('Energy of θ″ = −4 sin θ (g/L = 4).', ['**E = ω²/2 + 4(1 − cos θ)**']),
 ('Minimum energy needed to spin over the top for θ″ = −sin θ.', ['E at θ = π, ω = 0', '**E = 2**']),
 ('Coexistence point of x′ = 2x − xy, y′ = −3y + xy.', ['y = 2, x = 3', '**(3, 2)**']),
 ('Conserved quantity for x′ = 2x − xy, y′ = −3y + xy.', ['H = dx − c ln x + by − a ln y with a = 2, b = 1, c = 3, d = 1', '**H = x − 3 ln x + y − 2 ln y**']),
 ('Competition x′ = x(1 − x − y/2), y′ = y(1 − y − x/2): coexistence point and type.', ['x + y/2 = 1, y + x/2 = 1 ⟹ x = y = 2/3', 'J = [[−2/3, −1/3], [−1/3, −2/3]], T < 0, D = 1/3 > 0', '**(2/3, 2/3), stable node: coexistence**']),
 ('SIR with β = 0.002, γ = 0.5: threshold S?', ['γ/β', '**S = 250**']),
], mistakes=[
 'Concluding that Lotka-Volterra orbits spiral because linearization is undecided; the conserved quantity proves they close.',
 'Using the small-angle period for large pendulum swings.',
 'Missing the axis equilibria (one species alone) in competition models.',
 'Writing predator growth as +dy alone; predators grow only by eating, +dxy.',
], related=['critical-points-and-linearization', 'stability-of-critical-points', 'mechanical-vibrations'], fc=(
 'Why are the Lotka-Volterra cycles closed even though linearization only gives a linear center?',
 'The system has a **conserved quantity H = dx − c ln x + by − a ln y** with a **strict minimum** at the coexistence point, so trajectories lie on its closed level curves.'))

T['limit-cycles-and-chaos'] = dict(body=f'''
## limit-cycle | Limit cycles
A **limit cycle** is an isolated closed trajectory: a periodic solution with no other periodic solutions right next to it. Nearby trajectories spiral toward it (a **stable** limit cycle) or away from it (unstable). Unlike the closed orbits around a center, which come in continuous families whose amplitude depends on the starting point, a stable limit cycle has **one** amplitude that the system settles into from many starting points. Heartbeats, the hum of a vibrating string driven by a bow, and oscillating chemical reactions are limit cycles, not centers; only nonlinear systems can have them.

## vdp | The van der Pol oscillator
**x″ − μ(1 − x²)x′ + x = 0**, μ > 0, models an electrical circuit with a vacuum tube (or transistor). The damping coefficient −μ(1 − x²) is negative for small |x| (the circuit pumps energy in) and positive for large |x| (it dissipates energy). The origin is an unstable spiral, so small oscillations grow; large ones shrink. In between, the system settles onto a single stable limit cycle of amplitude about 2 (Figure 3).

{F3}

## pb | Proving a limit cycle exists: Poincaré-Bendixson
In the plane there is a powerful criterion:

> **Poincaré-Bendixson.** If a trajectory stays forever in a closed bounded region that contains no critical points, then it approaches a closed orbit (a limit cycle or periodic orbit).

The standard application is a **trapping region**: an annulus with the flow pointing inward on its outer boundary and outward from its inner boundary, containing no equilibria. Example: in polar coordinates r′ = r(1 − r²), θ′ = 1. Then r′ > 0 for r < 1 and r′ < 0 for r > 1, so the annulus 1/2 ≤ r ≤ 2 traps trajectories, and the circle r = 1 is a stable limit cycle.

## bendixson | Ruling limit cycles out
**Bendixson's criterion:** if f_{{x}} + g_{{y}} (the divergence) has one sign and is not identically zero in a simply connected region, there is no closed orbit in that region. For x′ = y, y′ = −x − y − x²y, the divergence is −1 − x² < 0 everywhere, so no periodic solutions exist. Also, any closed orbit must enclose at least one critical point.

## hopf | Hopf bifurcation
As a parameter crosses a critical value, a stable spiral can become unstable while a small limit cycle is born around it. This **Hopf bifurcation** is the standard way oscillations switch on in nature and engineering (aircraft wing flutter, the onset of oscillation in a feedback circuit). In the trace-determinant plane it is the crossing of T = 0 with D > 0.

## chaos | Beyond the plane: chaos
Poincaré-Bendixson says planar autonomous systems are tame: trajectories approach equilibria, closed orbits, or chains of separatrices. In three or more dimensions (or a forced planar system, which is three-dimensional once time is a variable) far more can happen. The **Lorenz system**

x′ = 10(y − x), y′ = x(28 − z) − y, z′ = xy − (8/3)z,

a simplified model of convection, has trajectories that never settle and never repeat, wandering on a butterfly-shaped **strange attractor**. Two trajectories starting a tiny distance apart separate exponentially fast: **sensitive dependence on initial conditions**, the hallmark of **chaos**. A forced, damped pendulum or Duffing oscillator can be chaotic too. Chaos is deterministic (no randomness in the equations) yet unpredictable in practice beyond a horizon set by how accurately the initial state is known, which is why weather forecasts degrade after about two weeks.
''', ex=[
 ('r′ = r(4 − r²), θ′ = 1: limit cycle and stability?', ['r′ = 0 at r = 2; r′ > 0 inside, < 0 outside', '**r = 2, stable**']),
 ('r′ = r(r − 1), θ′ = 1: limit cycle and stability?', ['r′ < 0 for r < 1, > 0 for r > 1', '**r = 1, unstable**']),
 ('Can x′ = x + y², y′ = y + x² have a closed orbit?', ['divergence 1 + 1 = 2 > 0', '**no (Bendixson)**']),
 ('For the van der Pol oscillator, is the origin stable?', ['J = [[0, 1], [−1, μ]], T = μ > 0, D = 1', '**no: unstable spiral (or node for large μ)**']),
 ('Why can a planar autonomous system not be chaotic?', ['**Poincaré-Bendixson: bounded trajectories approach equilibria or closed orbits**']),
 ('x′ = μx − y − x(x² + y²), y′ = x + μy − y(x² + y²): what happens as μ goes from −1 to 1?', ['in polar: r′ = r(μ − r²)', '**Hopf bifurcation at μ = 0: a stable limit cycle r = √μ appears**']),
], mistakes=[
 'Calling the closed orbits of a center limit cycles; limit cycles are isolated.',
 'Applying Poincaré-Bendixson to a region that contains a critical point.',
 'Concluding a limit cycle exists from Bendixson\u2019s criterion; it can only rule cycles out.',
 'Expecting chaos in a two-dimensional autonomous system.',
], related=['stability-of-critical-points', 'nonlinear-models', 'phase-portraits-of-linear-systems'], fc=(
 'What is the difference between a limit cycle and the closed orbits around a center?',
 'A **limit cycle is isolated**: nearby trajectories spiral toward (or away from) it, so the system settles into **one amplitude** from many starts. Orbits around a center form a **continuous family**, each amplitude set by the initial condition.'))

U = dict(
 overview='Lebl Chapter 8. Nonlinear autonomous systems in the plane: find the critical points, linearize with the Jacobian, decide when the linearization tells the truth, and assemble global pictures for pendulums, predators and prey, and competing species. Limit cycles and chaos show behavior no linear system can have.',
 through='''**Local pictures first.** Each critical point is classified by the eigenvalues of its Jacobian, exactly as in Unit 6, and the classification carries over whenever no eigenvalue has zero real part.

**Conserved quantities and Lyapunov functions settle the hard cases.** Energy proves pendulum swings and predator-prey cycles are closed; a decreasing function proves spiraling.

**Nonlinear systems can oscillate on their own.** Limit cycles have a preferred amplitude, Poincaré-Bendixson proves they exist in the plane, and in three dimensions trajectories can be chaotic.''',
 formulas=[
  ('J = [[f_x, f_y], [g_x, g_y]]', 'Jacobian at a critical point', 'critical-points-and-linearization'),
  ('f = 0 (x-nullcline), g = 0 (y-nullcline)', 'nullclines; critical points where they cross', 'critical-points-and-linearization'),
  ('no eigenvalue with Re λ = 0 ⟹ same type', 'hyperbolic critical points (Hartman-Grobman)', 'stability-of-critical-points'),
  ('E = ω²/2 + (g/L)(1 − cos θ)', 'pendulum energy', 'nonlinear-models'),
  ('x′ = ax − bxy, y′ = −cy + dxy', 'Lotka-Volterra; equilibrium (c/d, a/b)', 'nonlinear-models'),
  ('H = dx − c ln x + by − a ln y', 'Lotka-Volterra conserved quantity', 'nonlinear-models'),
  ('f_x + g_y one sign ⟹ no closed orbit', "Bendixson's criterion", 'limit-cycles-and-chaos'),
  ('x″ − μ(1 − x²)x′ + x = 0', 'van der Pol oscillator', 'limit-cycles-and-chaos'),
 ],
 glossary=[
  ('Nullcline', 'A curve where one component of the velocity is zero (x′ = 0 or y′ = 0).', 'critical-points-and-linearization'),
  ('Jacobian matrix', 'The matrix of first partial derivatives of (f, g); evaluated at a critical point it gives the linearization.', 'critical-points-and-linearization'),
  ('Separatrix', 'A trajectory running into a saddle that separates regions of different long-term behavior.', 'critical-points-and-linearization'),
  ('Asymptotically stable', 'Stable, and nearby solutions approach the equilibrium as t → ∞.', 'stability-of-critical-points'),
  ('Hyperbolic critical point', 'A critical point whose Jacobian has no eigenvalue with zero real part.', 'stability-of-critical-points'),
  ('Lyapunov function', 'A function that does not increase along trajectories, used to prove stability without solving.', 'stability-of-critical-points'),
  ('Basin of attraction', 'The set of initial conditions whose solutions approach a given stable equilibrium.', 'stability-of-critical-points'),
  ('Conserved quantity', 'A function constant along every trajectory; its level curves are the orbits.', 'nonlinear-models'),
  ('Competitive exclusion', 'The outcome of a competition model in which one species always drives the other to extinction.', 'nonlinear-models'),
  ('Limit cycle', 'An isolated closed trajectory that nearby trajectories approach or leave.', 'limit-cycles-and-chaos'),
  ('Hopf bifurcation', 'The birth of a limit cycle as a spiral equilibrium changes stability.', 'limit-cycles-and-chaos'),
  ('Strange attractor', 'A fractal set on which chaotic trajectories wander, such as the Lorenz butterfly.', 'limit-cycles-and-chaos'),
  ('Chaos', 'Bounded, non-periodic behavior with sensitive dependence on initial conditions.', 'limit-cycles-and-chaos'),
 ],
 deck=[
  ('Why does the hanging damped pendulum come to rest while the undamped one swings forever?', 'Undamped, the **energy is conserved**, so trajectories stay on closed level curves (a true center). Damping makes **E′ = −cω² ≤ 0**, turning the center into a **stable spiral**.', 'nonlinear-models'),
 ],
 bank=[
  ('critical-points-and-linearization', 'Linearization', [
    ('Critical points of x′ = x² − y, y′ = x − y.', ['y = x, x² − x = 0', '**(0, 0), (1, 1)**']),
    ('Classify them.', ['J = [[2x, −1], [1, −1]]', '(0, 0): T = −1, D = 1, T² < 4D: stable spiral', '(1, 1): D = −2 + 1 = −1: saddle']),
  ]),
  ('stability-of-critical-points', 'Stability', [
    ('x′ = −y − x(x² + y²), y′ = x − y(x² + y²): stability of 0?', ['linear center; V = x² + y², V′ = −2(x² + y²)²', '**asymptotically stable spiral**']),
  ]),
  ('nonlinear-models', 'Models', [
    ('Equilibria of x′ = x(1 − x) − xy, y′ = y(x − 1/2).', ['(0, 0), (1, 0), (1/2, 1/2)']),
  ]),
  ('limit-cycles-and-chaos', 'Limit cycles', [
    ('r′ = r(1 − r)(2 − r), θ′ = 1: cycles and stability.', ['r = 1: r′ > 0 inside, < 0 outside: stable', 'r = 2: r′ < 0 inside, > 0 outside: unstable']),
  ]),
 ],
 guide='''Unit 10 brings together everything about systems. The procedure is the same every time: critical points, Jacobians, classification, sketch.

1) **Critical Points and Linearization.** Equilibria, nullclines, the Jacobian, separatrices.
2) **Stability of Critical Points.** Hyperbolic points, borderline cases, Lyapunov functions, basins.
3) **Nonlinear Models.** Pendulum, predator-prey, competing species, SIR.
4) **Limit Cycles and Chaos.** Limit cycles, Poincaré-Bendixson, Bendixson, Hopf, Lorenz.

**What to be able to do when you finish.** Find and classify every critical point of a planar system; decide borderline cases with energy or Lyapunov functions; sketch global phase portraits; recognize limit cycles. Units 8 to 10 are the fourth test.''',
 fc=('What is the standard procedure for analyzing a nonlinear planar system?', '**Find the critical points, compute the Jacobian at each, classify** by trace and determinant (valid when hyperbolic), settle borderline cases with a **conserved quantity or Lyapunov function**, then sketch nullclines, separatrices and trajectories.'),
)
