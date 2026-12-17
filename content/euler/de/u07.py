# Unit 7: More on Linear Systems (Lebl 3.6 to 3.9)
import math
from de_helpers import *

def spring(x0, x1, y):
    pts = []
    n = 10
    for k in range(n + 1):
        x = x0 + (x1 - x0) * k / n; yy = y + (0 if k in (0, n) else (-9 if k % 2 else 9)); pts.append('%.1f,%.1f' % (x, yy))
    return '<polyline class="c1" points="%s"/>' % ' '.join(pts)
s = '<rect x="20" y="40" width="12" height="90" fill="#334155"/><rect x="588" y="40" width="12" height="90" fill="#334155"/>'
s += spring(32, 170, 85) + '<rect class="bx" x="170" y="60" width="70" height="50" rx="5"/>' + spring(240, 380, 85) + '<rect class="bx" x="380" y="60" width="70" height="50" rx="5"/>' + spring(450, 588, 85)
s += tx(205, 90, 'm₁', 'ti') + tx(415, 90, 'm₂', 'ti') + tx(100, 70, 'k₁', 'sm') + tx(310, 70, 'k₂', 'sm') + tx(520, 70, 'k₃', 'sm')
s += arrow(205, 125, 250, 125) + tx(205, 145, 'x₁', 'sm') + arrow(415, 125, 460, 125) + tx(415, 145, 'x₂', 'sm')
s += tx(310, 175, 'm₁x₁″ = −k₁x₁ + k₂(x₂ − x₁),   m₂x₂″ = −k₂(x₂ − x₁) − k₃x₂', 'tx')
F1 = fig(s, 620, 190, 'Two masses connected by three springs between two walls',
         '<b>Figure 1.</b> Two masses and three springs. The middle spring stretches by x₂ − x₁, so it pulls m₁ to the right and m₂ to the left. The result is a second-order system x″ = Ax.')
s = ''
for i, (lab, f) in enumerate([('mode 1: in phase, ω = 1', lambda t: (math.cos(t), math.cos(t))), ('mode 2: opposite, ω = √3', lambda t: (math.cos(math.sqrt(3) * t), -math.cos(math.sqrt(3) * t)))]):
    ox = 30 + i * 320
    p = Plot(ox, 25, 280, 150, (0, 12), (-1.3, 1.3), True, [0, 4, 8, 12], [-1, 0, 1])
    p.curve(lambda t: f(t)[0], 0, 12, 300, 'c1').curve(lambda t: f(t)[1] + (0.04 if i == 0 else 0), 0, 12, 300, 'c2')
    s += p.s + tx(ox + 140, 200, lab, 'ti')
s += tx(40, 222, 'teal: x₁(t)   amber: x₂(t)', 'sm', 'start')
F2 = fig(s, 650, 230, 'The two normal modes of the two-mass system',
         '<b>Figure 2.</b> Normal modes for m₁ = m₂ = 1, k₁ = k₂ = k₃ = 1. In the slow mode the masses move together and the middle spring never stretches; in the fast mode they move oppositely. Every motion of the system is a combination of the two.')
p = Plot(170, 15, 250, 250, (-2, 2), (-2, 2), False)
F = lambda x, y: (-x + y, -y)
phase_field(p, F, rng(-1.75, 1.75, 0.5), rng(-1.75, 1.75, 0.5), 12)
for a, b in [(1.9, 1.9), (-1.9, -1.9), (-1.9, 1.5), (1.9, -1.5), (0, 1.9), (0, -1.9), (-1.9, 0.6), (1.9, -0.6), (1.9, 0), (-1.9, 0)]:
    traj(p, F, a, b, 8, 600, 'c1', False)
p.s += ln(p.X(-2), p.Y(0), p.X(2), p.Y(0), 'c2')
p.txt(p.X(1.95), p.Y(0) - 6, 'only eigenvector (1, 0)', 'sm', 'end')
F3 = fig(p.s, 590, 290, 'An improper node in which all trajectories come in tangent to one line',
         '<b>Figure 3.</b> x′ = [[−1, 1], [0, −1]]x has the double eigenvalue −1 with only one eigenvector (1, 0). Every trajectory enters the origin tangent to that line, curving around to do so: an improper (degenerate) node.')

T = {}
T['second-order-systems-and-normal-modes'] = dict(body=f'''
## setup | Coupled oscillators
Two masses joined by springs (Figure 1) obey Newton's law for each mass separately. With x_{{1}}, x_{{2}} measured from equilibrium, the middle spring is stretched by x_{{2}} − x_{{1}}, so

m_{{1}}x_{{1}}″ = −k_{{1}}x_{{1}} + k_{{2}}(x_{{2}} − x_{{1}}), m_{{2}}x_{{2}}″ = −k_{{2}}(x_{{2}} − x_{{1}}) − k_{{3}}x_{{2}}.

Dividing by the masses gives a **second-order system x″ = Ax** with no first derivatives. Converting to a 4×4 first-order system would work, but there is a shortcut.

{F1}

## method | The shortcut
Try x = v cos ωt. Then x″ = −ω²v cos ωt, so the system holds when **Av = −ω²v**: v is an eigenvector of A with eigenvalue λ = −ω². For physical spring systems the eigenvalues of A are negative, so each gives a frequency **ω = √(−λ)**. Each eigenpair produces two solutions, v cos ωt and v sin ωt, and the general solution is

**x = Σ v_{{k}}(a_{{k}} cos ω_{{k}}t + b_{{k}} sin ω_{{k}}t).**

Each term is a **normal mode**: a motion in which every mass oscillates at the same frequency, with the fixed shape v_{{k}}. The ω_{{k}} are the **natural frequencies** of the structure.

## example | Two equal masses, three equal springs
With m_{{1}} = m_{{2}} = 1 and all k = 1, A = [[−2, 1], [1, −2]]. Its eigenvalues are −1 (v = (1, 1)) and −3 (v = (1, −1)). So the natural frequencies are 1 and √3:

x = (1, 1)(a_{{1}} cos t + b_{{1}} sin t) + (1, −1)(a_{{2}} cos √3t + b_{{2}} sin √3t).

In the slow mode the masses move together and the middle spring is never stretched, so only the outer springs act, giving ω = 1. In the fast mode they move oppositely and the middle spring is stretched twice as much, adding stiffness, so ω = √3 (Figure 2).

{F2}

## initial | Fitting initial conditions
With positions x(0) and velocities x′(0), the cosine coefficients come from positions and the sine coefficients from velocities divided by ω. Example: pull mass 1 right by 1 and release both from rest. Then a_{{1}} + a_{{2}} = 1, a_{{1}} − a_{{2}} = 0, so a_{{1}} = a_{{2}} = ½, and b's are 0:

x_{{1}} = ½(cos t + cos √3t), x_{{2}} = ½(cos t − cos √3t).

Because √3 is irrational the motion never exactly repeats; energy sloshes back and forth between the two masses.

## zero-mode | A zero eigenvalue
If the structure is not attached to a wall (two train cars joined by a spring), A has eigenvalue 0. That mode is not an oscillation: the solution is v(a + bt), the whole system drifting at constant velocity. The other mode still oscillates.

## forced | Forcing and resonance in structures
Add a periodic force F cos ωt and look for a steady response x = c cos ωt: substituting gives (A + ω²I)c = −F. This has a unique solution unless −ω² is an eigenvalue of A, that is, unless **ω equals a natural frequency**. A structure with many masses has many natural frequencies, and each one is a resonance to avoid: this is why buildings are designed around their modes, and why a washing machine shakes the floor at one particular spin speed.
''', ex=[
 ('x″ = [[−3, 1], [2, −2]]x: natural frequencies?', ['eigenvalues of A: λ² + 5λ + 4 = 0, λ = −1, −4', '**ω = 1 and ω = 2**']),
 ('Mode shapes for the previous system.', ['λ = −1: row (−2, 1) ⟹ (1, 2)', 'λ = −4: row (1, 1) ⟹ (1, −1)', '**(1, 2) at ω = 1, (1, −1) at ω = 2**']),
 ('General solution of x″ = [[−3, 1], [2, −2]]x.', ['**x = (1, 2)(a₁cos t + b₁sin t) + (1, −1)(a₂cos 2t + b₂sin 2t)**']),
 ('Two masses m = 1 joined by one spring k = 2, no walls. Frequencies?', ['A = [[−2, 2], [2, −2]], λ = 0, −4', '**0 (drift) and ω = 2**']),
 ('For A = [[−2, 1], [1, −2]], which forcing frequencies cause resonance?', ['**ω = 1 and ω = √3**']),
 ('x″ = [[−2, 1], [1, −2]]x, x(0) = (0, 0), x′(0) = (1, 1). Solve.', ['only mode 1 excited: b₁ = 1, ω = 1', '**x = (1, 1)sin t**']),
], mistakes=[
 'Using ω = λ instead of ω = √(−λ).',
 'Forgetting the sin ωt solutions, which halves the number of constants.',
 'Getting the middle spring force backwards; it pulls the masses toward each other when stretched.',
 'Not dividing each equation by its mass before forming A.',
], related=['mechanical-vibrations', 'the-eigenvalue-method', 'forced-oscillations-and-resonance'], fc=(
 'How do you find the natural frequencies of x″ = Ax?',
 'Try x = v cos ωt: then **Av = −ω²v**, so each eigenvalue λ of A gives **ω = √(−λ)** and the eigenvector v is the **mode shape**.'))

T['repeated-eigenvalues'] = dict(body=f'''
## problem | The problem
If an n×n matrix has an eigenvalue λ of multiplicity k (a k-fold root of the characteristic polynomial), the eigenvalue method needs k independent eigenvectors for it. Sometimes they exist; sometimes they do not.

## complete | Complete eigenvalues
If there are as many independent eigenvectors as the multiplicity, the eigenvalue is **complete**, and nothing new is needed: each eigenvector gives a solution ve^{{λt}}. Example: A = [[3, 0], [0, 3]] = 3I has λ = 3 twice and every vector as an eigenvector, so x = (c_{{1}}, c_{{2}})e^{{3t}}. Every trajectory is a straight ray: a **star** or proper node. Symmetric matrices always have complete eigenvalues.

## defective | Defective eigenvalues
If there are fewer eigenvectors than the multiplicity, the eigenvalue is **defective**. Example: A = [[3, 1], [0, 3]]. λ = 3 is double, but A − 3I = [[0, 1], [0, 0]] gives only v = (1, 0). One solution is x_{{1}} = (1, 0)e^{{3t}}. For the second, the scalar analogy (te^{{λt}} for a repeated root) suggests a t, but **(v t)e^{{λt}} alone does not work**. The correct form is

**x_{{2}} = (v_{{1}}t + v_{{2}})e^{{λt}},**

where v_{{1}} is an eigenvector and v_{{2}} solves

**(A − λI)v_{{2}} = v_{{1}}.**

Such a v_{{2}} is a **generalized eigenvector**. Substituting confirms it: x_{{2}}′ = v_{{1}}e^{{λt}} + λ(v_{{1}}t + v_{{2}})e^{{λt}}, and Ax_{{2}} = (λv_{{1}}t + Av_{{2}})e^{{λt}}; these agree because Av_{{2}} = λv_{{2}} + v_{{1}}.

For the example, (A − 3I)v_{{2}} = (1, 0) means (0·a + 1·b, 0) = (1, 0), so v_{{2}} = (0, 1) (any a works; take a = 0). Hence

**x = c_{{1}}(1, 0)e^{{3t}} + c_{{2}}((1, 0)t + (0, 1))e^{{3t}}**, i.e. x_{{1}} = (c_{{1}} + c_{{2}}t)e^{{3t}}, x_{{2}} = c_{{2}}e^{{3t}}.

## order | Order of work
1) Find λ and one eigenvector v_{{1}}.
2) Solve (A − λI)v_{{2}} = v_{{1}}; the system is singular but consistent, so pick any solution.
3) Write c_{{1}}v_{{1}}e^{{λt}} + c_{{2}}(v_{{1}}t + v_{{2}})e^{{λt}}.

A useful check for 2×2 matrices: if λ is a double defective eigenvalue then (A − λI)² = 0, so **every** vector is a generalized eigenvector. You can pick a simple v_{{2}} such as (1, 0) or (0, 1) (not an eigenvector) and set v_{{1}} = (A − λI)v_{{2}}, which is automatically an eigenvector.

## higher | Higher multiplicity
For a triple defective eigenvalue with one eigenvector, the chain continues: (A − λI)v_{{3}} = v_{{2}}, and x_{{3}} = (v_{{1}}t²/2 + v_{{2}}t + v_{{3}})e^{{λt}}. In general, chains of generalized eigenvectors (Jordan chains) always supply the missing solutions.

## portrait | The phase portrait
A defective double eigenvalue gives an **improper (degenerate) node** (Figure 3): every trajectory approaches (λ < 0) or leaves (λ > 0) the origin tangent to the single eigenvector, and they all curve the same way around. It is the borderline between a node and a spiral on the curve T² = 4D of the trace-determinant plane, just as critical damping sits between overdamped and underdamped.

{F3}
''', ex=[
 ('Solve x′ = [[2, 1], [0, 2]]x.', ['λ = 2, v₁ = (1, 0), v₂ = (0, 1)', '**x = c₁(1, 0)e^{2t} + c₂(t, 1)e^{2t}**']),
 ('Solve x′ = [[1, −1], [1, 3]]x.', ['λ² − 4λ + 4: λ = 2 double', 'A − 2I = [[−1, −1], [1, 1]], v₁ = (1, −1)', '(A − 2I)v₂ = v₁: v₂ = (−1, 0)', '**x = c₁(1, −1)e^{2t} + c₂((1, −1)t + (−1, 0))e^{2t}**']),
 ('Is λ = −1 complete for [[−1, 0], [0, −1]]?', ['every vector is an eigenvector', '**yes (proper node/star)**']),
 ('Is λ = 4 complete for [[4, 2], [0, 4]]?', ['A − 4I = [[0, 2], [0, 0]], one eigenvector', '**no, defective**']),
 ('Solve x′ = [[−3, 1], [−1, −1]]x, x(0) = (1, 0).', ['λ = −2 double, A + 2I = [[−1, 1], [−1, 1]], v₁ = (1, 1)', 'v₂: −a + b = 1 ⟹ v₂ = (0, 1)', 'x(0) = c₁(1, 1) + c₂(0, 1) = (1, 0) ⟹ c₁ = 1, c₂ = −1', '**x = ((1 − t), −t)e^{−2t}**']),
 ('Classify the origin for [[−3, 1], [−1, −1]].', ['double λ = −2, defective', '**stable improper node**']),
], mistakes=[
 'Trying x₂ = v t e^{λt} without the extra v₂ term.',
 'Solving (A − λI)v₂ = 0 instead of (A − λI)v₂ = v₁.',
 'Assuming a repeated eigenvalue is always defective (3I is not).',
 'Using a v₁ that is not the same eigenvector on the right of (A − λI)v₂ = v₁ and in the solution.',
], related=['the-eigenvalue-method', 'matrix-exponentials', 'constant-coefficient-equations'], fc=(
 'What is the second solution of x′ = Ax for a defective double eigenvalue λ?',
 '**x₂ = (v₁t + v₂)e^{λt}**, where v₁ is an eigenvector and v₂ is a **generalized eigenvector**: (A − λI)v₂ = v₁.'))

T['matrix-exponentials'] = dict(body=f'''
## definition | The definition
For a single equation x′ = ax the solution is x = e^{{at}}x_{{0}}. For a system x′ = Ax we would like to write x = e^{{tA}}x_{{0}}, and we can, once the exponential of a matrix is defined. Use the power series of e^{{a}}:

**e^{{tA}} = I + tA + t²A²/2! + t³A³/3! + …**

The series always converges. Differentiating term by term gives d/dt e^{{tA}} = Ae^{{tA}}, and e^{{0}} = I. Therefore **x = e^{{tA}}x_{{0}} solves x′ = Ax, x(0) = x_{{0}}**: the matrix exponential is the fundamental matrix that equals I at t = 0.

## properties | Properties
- e^{{0}} = I and (e^{{tA}})^{{−1}} = e^{{−tA}}.
- If AB = BA, then e^{{A + B}} = e^{{A}}e^{{B}}. Without commuting this fails.
- If X(t) is any fundamental matrix, **e^{{tA}} = X(t)X(0)^{{−1}}**. This is usually the easiest way to compute it.

## diagonal | Diagonal and diagonalizable matrices
For a diagonal matrix D = diag(λ_{{1}}, λ_{{2}}), every power is diagonal, so e^{{tD}} = diag(e^{{λ_{{1}}t}}, e^{{λ_{{2}}t}}). If A has n independent eigenvectors, put them as columns of P; then A = PDP^{{−1}} and

**e^{{tA}} = P e^{{tD}} P^{{−1}}.**

Example: A = [[1, 2], [2, 1]] has P = [[1, 1], [1, −1]] for λ = 3, −1. P^{{−1}} = ½[[1, 1], [1, −1]], so

e^{{tA}} = ½ [[e^{{3t}} + e^{{−t}}, e^{{3t}} − e^{{−t}}], [e^{{3t}} − e^{{−t}}, e^{{3t}} + e^{{−t}}]].

Check: at t = 0 this is I.

## nilpotent | Nilpotent shortcuts
A matrix N is **nilpotent** if some power is zero; then the series stops. For N = [[0, 1], [0, 0]], N² = 0, so e^{{tN}} = I + tN = [[1, t], [0, 1]]. Combined with the commuting rule this handles defective matrices quickly: [[λ, 1], [0, λ]] = λI + N with λI commuting with everything, so

**e^{{t[[λ, 1], [0, λ]]}} = e^{{λt}}[[1, t], [0, 1]].**

The t in the corner is the te^{{λt}} of the repeated-eigenvalue solutions. For any 2×2 matrix with a double eigenvalue λ, (A − λI)² = 0 and e^{{tA}} = e^{{λt}}(I + t(A − λI)).

## rotation | Rotation matrices
For A = [[0, −β], [β, 0]], A² = −β²I, and the series splits into even and odd terms:

e^{{tA}} = [[cos βt, −sin βt], [sin βt, cos βt]],

a rotation by βt. This is the matrix version of Euler's formula. Adding αI multiplies by e^{{αt}}: spirals.

## uses | Why bother
The matrix exponential gives a closed formula for every constant-coefficient linear system, makes the IVP solution one matrix-vector product, and is what the integrating-factor formula for nonhomogeneous systems (next topic) is built from. Numerical libraries compute it directly (expm in MATLAB and SciPy).
''', ex=[
 ('e^{tA} for A = [[2, 0], [0, −1]].', ['**[[e^{2t}, 0], [0, e^{−t}]]**']),
 ('e^{tA} for A = [[0, 1], [0, 0]].', ['A² = 0', '**[[1, t], [0, 1]]**']),
 ('e^{tA} for A = [[5, 1], [0, 5]].', ['5I + N', '**e^{5t}[[1, t], [0, 1]]**']),
 ('e^{tA} for A = [[0, −2], [2, 0]].', ['rotation, β = 2', '**[[cos 2t, −sin 2t], [sin 2t, cos 2t]]**']),
 ('Use e^{tA} for A = [[1, 2], [2, 1]] to solve x(0) = (1, 0).', ['first column of e^{tA}', '**x = ½(e^{3t} + e^{−t}, e^{3t} − e^{−t})**']),
 ('e^{tA} for A = [[3, 1], [−1, 1]].', ['λ = 2 double, A − 2I = [[1, 1], [−1, −1]]', '**e^{2t}[[1 + t, t], [−t, 1 − t]]**']),
], mistakes=[
 'Exponentiating entry by entry; e^{tA} is not [[e^{ta}, e^{tb}], …] unless A is diagonal.',
 'Using e^{A + B} = e^{A}e^{B} for matrices that do not commute.',
 'Forgetting to multiply by X(0)^{−1} when building e^{tA} from a fundamental matrix.',
 'Writing PDP^{−1} in the wrong order (P^{−1}DP) after putting eigenvectors in the columns of P.',
], related=['repeated-eigenvalues', 'the-eigenvalue-method', 'nonhomogeneous-systems'], fc=(
 'What is e^{tA}, and why does it solve x′ = Ax?',
 '**e^{tA} = I + tA + t²A²/2! + …**. Term-by-term differentiation gives (e^{tA})′ = Ae^{tA} with e^{0} = I, so **x = e^{tA}x₀** solves the IVP x′ = Ax, x(0) = x₀.'))

T['nonhomogeneous-systems'] = dict(body=f'''
## structure | Structure
A forced linear system **x′ = Ax + f(t)** has the same structure as every linear equation in the course: the general solution is a particular solution plus the general homogeneous solution, x = x_{{p}} + X(t)c. Three methods find x_{{p}}.

## undetermined | Undetermined coefficients
If f is made of polynomials, exponentials, sines and cosines, guess x_{{p}} of the same form with **unknown vector coefficients**. Example: x′ = [[1, 2], [2, 1]]x + (0, −3). Guess a constant x_{{p}} = (a, b): 0 = (a + 2b, 2a + b − 3), so a = −2b and −3b = 3, b = −1, a = 2. x_{{p}} = (2, −1).

With f = (e^{{2t}}, 0), guess x_{{p}} = ue^{{2t}}: 2u = Au + (1, 0), so (A − 2I)u = −(1, 0), which has a solution because 2 is not an eigenvalue. If the forcing exponent **is** an eigenvalue, the guess needs both t and constant vectors: ute^{{λt}} + we^{{λt}}. (Unlike the scalar case, multiplying by t alone is not enough.)

## integrating | The integrating factor
The first-order trick works with matrices. Multiply x′ − Ax = f by e^{{−tA}}: the left side becomes (e^{{−tA}}x)′. Integrate from 0 to t:

**x(t) = e^{{tA}}x(0) + ∫ from 0 to t of e^{{(t − s)A}} f(s) ds.**

This **variation of constants formula** is the system version of the integrating factor (and of the Green's function from Unit 5). It always works for constant A, and with a fundamental matrix X(t) in place of e^{{tA}} it works for variable A too.

## eigen | Eigenvector decomposition
If A has a full set of eigenvectors v_{{k}}, write both x and f in that basis: x = Σξ_{{k}}(t)v_{{k}}, f = Σg_{{k}}(t)v_{{k}}. Because Av_{{k}} = λ_{{k}}v_{{k}}, the system **decouples** into scalar equations

**ξ_{{k}}′ = λ_{{k}}ξ_{{k}} + g_{{k}}(t),**

each a first-order linear equation from Unit 2. Example: for A = [[1, 2], [2, 1]] with v = (1, 1), (1, −1) and f = (2t, 0) = t(1, 1) + t(1, −1), the equations are ξ_{{1}}′ = 3ξ_{{1}} + t and ξ_{{2}}′ = −ξ_{{2}} + t. They give ξ_{{1}} = −t/3 − 1/9 + c_{{1}}e^{{3t}}, ξ_{{2}} = t − 1 + c_{{2}}e^{{−t}}, and x = ξ_{{1}}(1, 1) + ξ_{{2}}(1, −1). This method shows clearly what forcing does to each mode and is the basis of modal analysis in vibration engineering.

## second-order | Forced second-order systems
For x″ = Ax + F cos ωt (the forced spring systems of this unit), try x_{{p}} = c cos ωt: (A + ω²I)c = −F. This is solvable unless ω is a natural frequency, giving the multi-mode resonance discussed in [[second-order-systems-and-normal-modes|Normal Modes]].

## choose | Choosing
Undetermined coefficients for simple constant or exponential forcing; eigenvector decomposition when you want to see each mode or the matrix diagonalizes nicely; the integrating-factor formula for general forcing or as a theoretical tool.
''', ex=[
 ('x′ = [[−1, 0], [0, −2]]x + (1, 2). Find a constant x_p.', ['0 = Ax_p + f', '**x_p = (1, 1)**']),
 ('x′ = [[0, 1], [−2, −3]]x + (0, 4). Constant x_p?', ['b = 0, −2a + 4 = 0', '**x_p = (2, 0)**']),
 ('x′ = [[1, 0], [0, 3]]x + (e^{2t}, 0). Find x_p.', ['ξ₁′ = ξ₁ + e^{2t} ⟹ ξ₁ = e^{2t}', '**x_p = (e^{2t}, 0)**']),
 ('Write the solution of x′ = Ax + f, x(0) = x₀ with the matrix exponential.', ['**x = e^{tA}x₀ + ∫₀ᵗ e^{(t−s)A}f(s) ds**']),
 ('Decouple x′ = [[1, 2], [2, 1]]x + (3, 3).', ['f = 3(1, 1)', '**ξ₁′ = 3ξ₁ + 3, ξ₂′ = −ξ₂**']),
 ('Solve the decoupled system above with x(0) = 0.', ['ξ₁ = e^{3t} − 1, ξ₂ = 0', '**x = (e^{3t} − 1)(1, 1)**']),
], mistakes=[
 'Using the scalar modification rule (multiply by t) when the forcing exponent is an eigenvalue; for systems the guess needs ute^{λt} + we^{λt}.',
 'Forgetting to expand the forcing in the eigenvector basis when decoupling.',
 'Writing e^{(s − t)A} instead of e^{(t − s)A} inside the integral.',
 'Applying initial conditions to x_p alone.',
], related=['matrix-exponentials', 'variation-of-parameters', 'second-order-systems-and-normal-modes'], fc=(
 'State the integrating-factor (variation of constants) formula for x′ = Ax + f(t).',
 '**x(t) = e^{tA}x(0) + ∫ from 0 to t of e^{(t−s)A} f(s) ds**: the homogeneous response to the initial state plus the accumulated response to the forcing.'))

U = dict(
 overview='Lebl Chapter 3.6 to 3.9. The rest of the linear systems theory: coupled oscillators and their normal modes, what to do when an eigenvalue repeats without enough eigenvectors, the matrix exponential that packages every solution into one formula, and forced systems.',
 through='''**Structures vibrate in modes.** For x″ = Ax each eigenvector is a shape that moves at its own natural frequency √(−λ), and every motion is a mix of modes.

**Missing eigenvectors bring a factor of t.** A defective eigenvalue needs a generalized eigenvector, giving (v₁t + v₂)e^{λt}, the system version of te^{rt}.

**e^{tA} is the whole solution.** It solves the homogeneous IVP in one product and, as an integrating factor, gives the forced solution too.''',
 formulas=[
  ('Av = −ω²v, ω = √(−λ)', 'normal modes of x″ = Ax', 'second-order-systems-and-normal-modes'),
  ('x₂ = (v₁t + v₂)e^{λt}, (A − λI)v₂ = v₁', 'defective eigenvalue', 'repeated-eigenvalues'),
  ('e^{tA} = I + tA + t²A²/2! + …', 'matrix exponential', 'matrix-exponentials'),
  ('e^{tA} = Pe^{tD}P^{−1} = X(t)X(0)^{−1}', 'computing e^{tA}', 'matrix-exponentials'),
  ('e^{tA} = e^{λt}(I + t(A − λI))', '2×2 with a double eigenvalue', 'matrix-exponentials'),
  ('x = e^{tA}x₀ + ∫₀ᵗ e^{(t−s)A}f(s) ds', 'variation of constants for x′ = Ax + f', 'nonhomogeneous-systems'),
  ('ξₖ′ = λₖξₖ + gₖ(t)', 'decoupling in the eigenvector basis', 'nonhomogeneous-systems'),
 ],
 glossary=[
  ('Normal mode', 'A motion of a coupled system in which every part oscillates at one common frequency with a fixed shape.', 'second-order-systems-and-normal-modes'),
  ('Natural frequencies', 'The frequencies √(−λ) of the normal modes of x″ = Ax.', 'second-order-systems-and-normal-modes'),
  ('Complete eigenvalue', 'An eigenvalue with as many independent eigenvectors as its multiplicity.', 'repeated-eigenvalues'),
  ('Defective eigenvalue', 'An eigenvalue with fewer independent eigenvectors than its multiplicity.', 'repeated-eigenvalues'),
  ('Generalized eigenvector', 'A vector v₂ with (A − λI)v₂ = v₁ for an eigenvector v₁.', 'repeated-eigenvalues'),
  ('Improper node', 'The phase portrait of a defective double eigenvalue; all trajectories are tangent to one eigenvector.', 'repeated-eigenvalues'),
  ('Matrix exponential', 'e^{tA} = Σ tᵏAᵏ/k!, the fundamental matrix equal to I at t = 0.', 'matrix-exponentials'),
  ('Nilpotent matrix', 'A matrix some power of which is zero; its exponential series stops.', 'matrix-exponentials'),
  ('Diagonalization', 'Writing A = PDP^{−1} with the eigenvectors in P and eigenvalues in D.', 'matrix-exponentials'),
  ('Variation of constants formula', 'x = e^{tA}x₀ + ∫ e^{(t−s)A}f(s) ds for x′ = Ax + f.', 'nonhomogeneous-systems'),
 ],
 deck=[
  ('Why does a repeated eigenvalue of 3I not need generalized eigenvectors?', 'Because every vector is an eigenvector of 3I: the eigenvalue is **complete**, with two independent eigenvectors for multiplicity two.', 'repeated-eigenvalues'),
 ],
 bank=[
  ('second-order-systems-and-normal-modes', 'Normal modes', [
    ('Natural frequencies of x″ = [[−5, 2], [2, −2]]x.', ['λ² + 7λ + 6 = 0, λ = −1, −6', '**ω = 1, √6**']),
  ]),
  ('repeated-eigenvalues', 'Repeated eigenvalues', [
    ('Solve x′ = [[1, 1], [−1, 3]]x.', ['λ = 2 double, v₁ = (1, 1), v₂ = (0, 1)', '**x = c₁(1, 1)e^{2t} + c₂((1, 1)t + (0, 1))e^{2t}**']),
  ]),
  ('matrix-exponentials', 'Matrix exponential', [
    ('e^{tA} for A = [[−1, 1], [0, −1]].', ['**e^{−t}[[1, t], [0, 1]]**']),
    ('e^{tA} for A = [[2, 0], [0, 2]].', ['**e^{2t}I**']),
  ]),
  ('nonhomogeneous-systems', 'Forced systems', [
    ('x′ = [[2, 1], [1, 2]]x + (−3, −3). Constant x_p?', ['2a + b = 3, a + 2b = 3', '**x_p = (1, 1)**']),
  ]),
 ],
 guide='''Unit 7 finishes linear systems. The normal-modes topic is the most applied; the matrix exponential is the most powerful.

1) **Second-Order Systems and Normal Modes.** Coupled masses, natural frequencies, mode shapes, structural resonance.
2) **Repeated Eigenvalues.** Complete and defective eigenvalues, generalized eigenvectors, improper nodes.
3) **Matrix Exponentials.** The series, diagonalization, nilpotent and rotation shortcuts.
4) **Nonhomogeneous Systems.** Undetermined coefficients, the variation of constants formula, decoupling into modes.

**What to be able to do when you finish.** Find natural frequencies and modes; solve systems with defective eigenvalues; compute e^{tA} for 2×2 matrices; find particular solutions of forced systems. Units 6 and 7 are the third test.''',
 fc=('What three tools complete the theory of constant-coefficient linear systems in this unit?', '**Generalized eigenvectors** for defective eigenvalues, the **matrix exponential** e^{tA} as the fundamental matrix, and the **variation of constants formula** x = e^{tA}x₀ + ∫e^{(t−s)A}f ds for forcing.'),
)
