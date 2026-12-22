from de_helpers import md, table, inline

def html(L, units, UNITS, refs, titles):
    rows = []
    for u, (n, t, sec, cov, tops, *opt) in zip(units, UNITS):
        rows.append((n, L(u['id']) + (' <i>(optional)</i>' if u['opt'] else ''), sec, cov))
    h = '<p>Course home · following Jiří Lebl, <i>Notes on Diffy Qs: Differential Equations for Engineers</i> (version 6.0) · before it <a class="cm-l" data-p="c2:calculus-ii">Calculus II</a> · alongside <a class="cm-l" data-p="c3:calculus-iii">Calculus III</a></p>\n'
    h += '<blockquote><p><b>What this course covers.</b> First-order equations and their models, second-order linear equations and vibrations, linear systems and phase portraits, the Laplace transform, power series solutions and nonlinear systems. Two optional units at the end cover Fourier series and the classic partial differential equations.</p></blockquote>\n'
    h += md('''Ten core units and two optional ones. The course has one idea that keeps returning: **a differential equation is a rule for how something changes, and solving it means recovering the thing from the rule**. Units 1 to 3 do this for first-order equations, where one integration is the heart of every method. Units 4 and 5 move to second-order linear equations, where the solution is built from exponentials, sines and cosines, and the physics is vibration and resonance. Units 6, 7 and 10 handle several unknowns at once with matrices, eigenvalues and pictures of the phase plane. Units 8 and 9 are two powerful general methods, the Laplace transform and power series.''')
    h += '\n<h2 id="units">Units</h2>\n' + table(['Unit', 'Page', 'Lebl', 'Covers'], rows)
    h += '\n' + md('''## following-the-book | Following the book
The units follow Lebl's chapters in order, grouped the way a typical one-semester engineering course runs. Every topic page shows the section it follows, and the table above lists the sections behind each unit. The explanations, figures, worked examples and practice problems in this course are written for Euler and are a derivative work based on Lebl's notes. Lebl's book is free at jirka.org/diffyqs and is worth having open beside the course: its exercises pair well with the worked examples here.

## the-shape-of-the-course | The shape of the course
**Units 1 to 3: first order.** One unknown, one derivative. Separable, linear, Bernoulli and exact equations each reduce to an integral. Autonomous equations are read from a phase line without solving at all, and Euler's method approximates anything that cannot be solved.

**Units 4 and 5: second-order linear.** The characteristic equation turns y″ + py′ + qy = 0 into algebra. Mass-spring systems give the language of damping and resonance, and two methods (undetermined coefficients and variation of parameters) handle forcing.

**Units 6 and 7: linear systems.** x′ = Ax is solved with eigenvalues and eigenvectors, and its phase portrait is a node, saddle, spiral or center. Repeated eigenvalues, matrix exponentials and forcing complete the theory.

**Units 8 and 9: two general methods.** The Laplace transform turns a linear IVP into algebra and handles switched and impulsive forcing. Power series solve linear equations with variable coefficients.

**Unit 10: nonlinear systems.** Linearize at each critical point, classify it, and assemble the global picture; limit cycles and chaos show what linear theory cannot.

## how-to-study | How to study with this course
Each unit page has a topic table, the through-line that connects its topics, key formulas, a full worked-problem page and a practice button. The Practice, Tests, Quiz, Flashcards, Formula sheet and Arcade tabs all follow the course you pick, with randomized problems that check your answer and show every step.

## license | Credits and license
Course structure and topic coverage follow Jiří Lebl, *Notes on Diffy Qs: Differential Equations for Engineers*, version 6.0 (2019), which is licensed under Creative Commons Attribution-ShareAlike 4.0. This course is a derivative work based on that book: the text has been rewritten and expanded for Euler, with new figures, examples and practice. The course pages are shared under the same CC BY-SA 4.0 license.''')
    h += '\n<h2 id="reference">Reference pages</h2>\n<p>' + ' · '.join(L(r) for r in refs) + '</p>'
    return h
