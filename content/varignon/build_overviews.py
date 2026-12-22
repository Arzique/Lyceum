# builds ch2..ch6.html: road-map notes for the Statics chapter overviews. Run from this folder.
import sys
from nb import *

def flow(n, title, rows, caption, label):
    """rows of boxes: (x, w, head, sub, color); arrows: ('a', x1, y1, x2, y2)"""
    b = t(20, 26, title, 'ti'); H = 0
    for it in rows:
        if it[0] == 'a': b += carrow(*it[1:], GREY, 1.8)
        else:
            x, y, w, hd, sb, c = it
            b += rect(x, y, w, 46, 'body', 8) + col(x + 1, y + 9, x + 1, y + 37, c, 3) + t(x + w / 2, y + 20, hd, 'ti', 'middle') + t(x + w / 2, y + 36, sb, 'sm', 'middle'); H = max(H, y + 46)
    return fig(n, svg(700, H + 16, label, b), caption)

def page(tid, what, figure, order, head, rows, ideas, slips, ready, summary):
    if len(sys.argv) > 1 and tid not in sys.argv[1:]: return
    finish(tid, f'''<h4>What this chapter is for</h4>
<p>{what}</p>
<h4>1. How the topics fit together</h4>
{figure}
<h4>2. Topic by topic</h4>
<ol>{''.join('<li>%s</li>' % o for o in order)}</ol>
<h4>3. Which tool for which question?</h4>
{table(head, *rows)}
<h4>4. Ideas to carry with you</h4>
{ul(*ideas)}
<h4>5. Where people lose points</h4>
{ul(*slips)}
<h4>6. Are you ready to move on?</h4>
<p>Try each one without looking anything up. If one fails, go back to that topic and do five practice problems.</p>
{ul(*ready)}
<h4>Summary</h4>
<p>{summary}</p>
''')

page('ch2', 'Everything in statics is written in the language of this chapter: forces, moments and couples. The chapter answers one question in steps. <b>Many forces act on a body. What do they do together?</b>',
     flow(1, 'From one force to the resultant', [
         (30, 50, 190, 'Force', 'components, unit vectors', SKY), ('a', 224, 73, 252, 73), (256, 50, 190, 'Moment', 'M = Fd, Varignon', AMB), ('a', 450, 73, 478, 73), (482, 50, 190, 'Couple', 'pure turning effect', VIO),
         ('a', 125, 100, 280, 136), ('a', 351, 100, 351, 136), ('a', 577, 100, 420, 136), (226, 140, 250, 'Resultant', 'one force, one couple, or both', TEAL),
         ('a', 351, 190, 351, 218), (156, 222, 390, 'The same steps in three dimensions', 'dot product, cross product, wrench', PINK)], 'Section A does all of it in a plane. Section B repeats it in space with vectors.', 'Flow chart from force, moment and couple to the resultant and on to three dimensions'),
     ['<b>Force and components.</b> Split a force along x and y, and put it back together.', '<b>Moment.</b> The turning effect about a point, M = Fd. Varignon’s theorem lets you use components.', '<b>Couple.</b> Two equal and opposite forces. The moment is the same about every point. It lets you move a force to a new point.', '<b>Resultant.</b> ΣF gives size and direction, ΣM gives the place.', '<b>Three dimensions.</b> Unit vectors, the angle between lines (dot product), moments (cross product), and the wrench.'],
     ['You need', 'Use'], [['the effect of a force along a line', 'component F cos θ, or F·n'], ['the turning effect about a point (plane)', 'Fd, or x F_y − y F_x'], ['the turning effect about a point (space)', 'r × F'], ['the turning effect about an axis', 'n·(r × F)'], ['a force moved to another point', 'the same force plus a couple'], ['one force that replaces many', 'ΣF, then the line from ΣM']],
     ['Components along x and y add. Magnitudes do not.', 'A force may slide along its line of action, but not sideways.', 'If ΣF = 0, what is left is a couple.', 'Choose counterclockwise as positive, and stay with it.'],
     ['Swapping sine and cosine because the angle is measured from the y-axis.', 'Taking the distance to the point where the force acts instead of the perpendicular distance.', 'Forgetting that a couple appears in ΣM but not in ΣF.', 'Writing F × r instead of r × F.'],
     ['Resolve 500 N at 30° above the negative x-axis. (−433, +250 N)', 'What is the moment about the origin of (3, 4) N acting at (2, 0) m? (+8 N·m)', 'Two 40 N forces, opposite and 0.5 m apart: moment? (20 N·m about any point)', 'What single force replaces 10 N down at x = 0 and 30 N down at x = 4 m? (40 N down at x = 3 m)'],
     'Forces add by components, moments add with signs, and couples are free to move. Any system comes down to one force and one couple. The next chapter sets both to zero.')

page('ch3', 'A bridge, a ladder and a crane have one thing in common: they stay where they are. This chapter is the center of the course. It turns “nothing moves” into equations that give the unknown forces.',
     flow(1, 'The same road for every problem', [
         (30, 50, 190, '1. Isolate', 'choose the body', SKY), ('a', 224, 73, 252, 73), (256, 50, 190, '2. Draw', 'all external forces', AMB), ('a', 450, 73, 478, 73), (482, 50, 190, '3. Count', 'unknowns and equations', VIO),
         ('a', 577, 100, 577, 130), (482, 134, 190, '4. Write', 'ΣF = 0, ΣM = 0', TEAL), ('a', 478, 157, 450, 157), (256, 134, 190, '5. Solve', 'one unknown at a time', SKY), ('a', 252, 157, 224, 157), (30, 134, 190, '6. Check', 'an unused moment point', PINK)], 'Steps 1 and 2 decide whether the answer will be right. The rest is algebra.', 'Six boxes in a loop: isolate, draw, count, write, solve, check'),
     ['<b>Free-body diagram.</b> Cut the body loose, and replace each support by the forces it can give.', '<b>Two dimensions.</b> Three equations. Two-force and three-force members are shortcuts.', '<b>Three dimensions.</b> Six equations, with ball joints, thrust bearings and cables.'],
     ['Situation', 'Good move'], [['all forces through one point', 'ΣF_x and ΣF_y only'], ['pin and roller', 'moments about the pin first'], ['two unknown forces cross at a point', 'moments about that point'], ['only two forces on the body', 'they are equal, opposite, on one line'], ['three forces, not parallel', 'they meet in one point'], ['a shaft in space', 'moments about the shaft axis']],
     ['A support gives a force in each direction in which it <b>prevents</b> motion, and a couple if it prevents turning.', 'You may choose any moment center, also one off the body.', 'Three independent equations in a plane, six in space. More equations from other points are not new.', 'More unknowns than equations means statically indeterminate.'],
     ['Leaving out the weight, or drawing internal forces.', 'Giving a roller two components.', 'Forgetting the couple at a fixed support.', 'Drawing a cable that pushes.', 'Writing equations before the diagram is finished.'],
     ['How many unknowns come from a pin, a roller and a fixed end in a plane? (2, 1, 3)', 'A 6 m beam, pin at 0 and roller at 6 m, 12 kN at 2 m: reactions? (8 and 4 kN)', 'A cable holds a 200 N lamp, and a second cable is horizontal. The first is at 45°: its tension? (283 N)', 'Which reactions does a ball-and-socket joint give? (Three forces, no couple.)'],
     'Isolate, draw, and set ΣF and ΣM to zero. A complete free-body diagram is most of the solution. The next chapter applies it to bodies made of many parts.')

page('ch4', 'Up to now you found the forces from the ground on a body. Now you go inside. How hard is each bar of a bridge pulled, and which force does the pin of a pair of pliers carry?',
     flow(1, 'Look at the members first', [
         (226, 50, 250, 'Is every member two-force?', 'loads only at the joints', SKY), ('a', 290, 100, 170, 132), ('a', 412, 100, 532, 132), (60, 136, 220, 'Yes: truss', 'forces along the bars', TEAL), (420, 136, 220, 'No: frame or machine', 'take it apart', PINK),
         ('a', 120, 186, 90, 214), ('a', 220, 186, 250, 214), (20, 218, 150, 'Joints', 'you want many bars', AMB), (184, 218, 150, 'Sections', 'you want a few', AMB), ('a', 530, 186, 530, 214), (420, 218, 220, 'Each member alone', 'pin forces in pairs', VIO)], 'Decide which kind of structure you have before you write any equation.', 'Decision chart: trusses lead to joints or sections, frames and machines lead to separate free bodies'),
     ['<b>Plane trusses.</b> The model, the triangle, and the count m + 3 = 2j.', '<b>Method of joints.</b> Two equations at each pin; good for all forces.', '<b>Method of sections.</b> Three equations on a cut piece; good for a few forces.', '<b>Space trusses.</b> Three equations at each joint, m + 6 = 3j.', '<b>Frames and machines.</b> Multiforce members and Newton’s third law.'],
     ['You want', 'Use'], [['all bar forces', 'joints, starting where two are unknown'], ['one bar in the middle', 'one section and one moment equation'], ['bars with no force', 'the zero-force rules'], ['pin forces of a frame', 'members apart, moments about pins'], ['output of a tool', 'one lever at a time']],
     ['Tension pulls away from the pin, compression pushes toward it.', 'A cut goes through at most three unknown bars.', 'A two-force member has its force on the line through its pins, even if it is bent.', 'Forces between two members are equal and opposite, with one name.'],
     ['Assuming that a force on a multiforce member runs along the member.', 'Starting before the reactions are known.', 'Using a zero-force rule at a loaded joint.', 'Writing internal pin forces on the diagram of the whole.', 'Leaving out T or C.'],
     ['A plane truss has 7 joints. How many bars does it need? (11)', 'Two bars meet at an unloaded corner. Their forces? (Both zero.)', 'Which point do you choose to find a chord force? (Where the other two cut bars cross.)', 'Pliers with 120 mm and 20 mm arms: gain? (6)'],
     'Two-force members only: a truss, solved by joints or sections. Any multiforce member: a frame or machine, taken apart. Everything rests on the free-body diagrams of Chapter 3.')

page('ch5', 'No real force acts at a point. Weight fills a volume, wind and water press on areas, and snow loads the length of a roof beam. This chapter replaces each of them by one force in the right place, and then looks inside beams.',
     flow(1, 'One idea with many uses', [
         (206, 50, 290, 'Σ or ∫: size = total, place = centroid', 'x̄ = ∫x dA / A', AMB), ('a', 260, 100, 120, 132), ('a', 351, 100, 351, 132), ('a', 440, 100, 580, 132),
         (20, 136, 200, 'Bodies and shapes', 'integration, composites', SKY), (251, 136, 200, 'Beams and cables', 'load w per length', TEAL), (482, 136, 200, 'Fluids', 'pressure p = ρgh', VIO),
         ('a', 120, 186, 120, 214), ('a', 351, 186, 351, 214), ('a', 582, 186, 582, 214), (20, 218, 200, 'Pappus', 'surfaces and volumes', SKY), (251, 218, 200, 'Shear and moment', 'inside the beam', TEAL), (482, 218, 200, 'Area moment of inertia', '∫y² dA', VIO)], 'Learn the centroid well. The other topics use it again and again.', 'Flow chart from the centroid idea to bodies, beams, cables, fluids, Pappus, shear and moment, and area moments'),
     ['<b>Centroids by integration.</b> Choose a strip, and use its own centroid.', '<b>Composite bodies.</b> A table of parts; holes are negative.', '<b>Pappus.</b> Surfaces and volumes made by turning.', '<b>Beams, external.</b> Resultants of distributed loads, then reactions.', '<b>Beams, internal.</b> Shear force and bending moment.', '<b>Cables.</b> Parabola or catenary.', '<b>Fluids.</b> Pressure, center of pressure, buoyancy.', '<b>Area moments of inertia.</b> The second moment, for bending.'],
     ['Load or shape', 'Resultant and place'], [['uniform load w over L', 'wL at the middle'], ['triangular load', '½w₀L at L/3 from the tall end'], ['simple parts', 'ΣAx̄ / ΣA'], ['curve y(x)', '∫x_c dA / A'], ['plate under water', 'ρgh̄A, below the centroid'], ['greatest bending moment', 'where V = 0, or at a support']],
     ['An axis of symmetry contains the centroid.', 'The first moment ∫y dA finds the place. The second moment ∫y² dA measures stiffness.', 'Slope of V = −w, and slope of M = V.', 'The resultant of a distributed load is for reactions only. After a cut, start again with the real load.'],
     ['Treating kN/m as kN.', 'Measuring centroids of parts from different axes.', 'Using the end of a strip instead of its middle.', 'Taking h along a sloping plate instead of straight down.', 'Using I = Ī + Ad² from an axis that is not at the centroid.'],
     ['Where is the centroid of a triangle? (One third of the height from the base.)', 'A 6 m simple beam carries 2 kN/m: greatest M? (wL²/8 = 9 kN·m)', 'Force of 2 m deep water on a wall 1 m wide? (19.6 kN, at 2/3 of the depth)', 'I of a 50 × 100 mm rectangle about its centroid, 100 mm upright? (4.17 × 10⁶ mm⁴)'],
     'Replace a distributed force by its total at its centroid. The same integral, in different clothes, handles weight, beams, cables, water and, with y², bending stiffness.')

page('ch6', 'Friction holds nails, belts and climbers, and it wastes energy in every machine. This chapter adds one law to the equilibrium equations, and with it a new kind of question: <b>does it move?</b>',
     flow(1, 'First decide which case you have', [
         (30, 50, 190, 'Slip impends', 'F = μ_s N', AMB), (256, 50, 190, 'Not known', 'assume rest, then check', SKY), (482, 50, 190, 'Sliding', 'F = μ_k N', PINK),
         ('a', 125, 100, 280, 132), ('a', 351, 100, 351, 132), ('a', 577, 100, 420, 132), (206, 136, 290, 'Dry friction', 'reaction R within the angle φ', TEAL),
         ('a', 240, 186, 100, 214), ('a', 310, 186, 265, 214), ('a', 392, 186, 437, 214), ('a', 460, 186, 600, 214), (20, 218, 154, 'Wedges', 'α against 2φ', VIO), (188, 218, 154, 'Screws', 'tan(α ± φ)', VIO), (356, 218, 154, 'Bearings, disks', 'M = μLr, ⅔μPR', VIO), (524, 218, 154, 'Belts', 'T₂ = T₁ × e to the μβ', VIO)], 'The machines in the bottom row are dry friction applied to different shapes.', 'Flow chart from the three friction cases to dry friction and on to wedges, screws, bearings, disks and belts'),
     ['<b>Dry friction.</b> The model, the friction angle, three types of problem, slip or tip.', '<b>Wedges.</b> Reactions leaning by φ, and self-locking.', '<b>Screws.</b> A wedge around a cylinder.', '<b>Bearings and disks.</b> The friction circle, clutches and brakes.', '<b>Belts and rolling.</b> The exponential law, and rolling resistance.'],
     ['Question', 'Start with'], [['does the block slide?', 'needed F from equilibrium, compare with μ_s N'], ['smallest or largest force', 'F = μ_s N and equilibrium'], ['tall object', 'compare slip and tip'], ['wedge or screw', 'R at angle φ from the normal'], ['rope around a drum', 'which side is T₂?'], ['clutch or brake disk', 'new or worn in?']],
     ['F = μ_s N is the <b>limit</b>, not the rule.', 'Friction points against the slip of <b>this</b> body relative to the other.', 'Contact area hardly matters. The pair of materials does.', 'A wedge or screw holds itself if friction is large compared with its angle.'],
     ['Using μ_s N for a body at rest.', 'Taking N = mg on a slope or with a slanted pull.', 'Leaving belt angles in degrees.', 'Leaning a wedge reaction to the wrong side.', 'Forgetting that a second surface may slip first.'],
     ['A 100 N block, μ_s = 0.4, is pushed with 25 N. Friction? (25 N)', 'On which slope does it start to slide? (21.8°)', 'Rope with half a turn, μ = 0.3: ratio? (2.57)', 'A jack has α = 4° and φ = 8°. Does it hold? (Yes.)'],
     'Friction is as large as it must be, up to μ_s N. Find the case, draw the reaction within φ, and use equilibrium. Wedges, screws, bearings, disks and belts are the same law on other shapes.')
