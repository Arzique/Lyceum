# builds pc3.json: long-form "in depth" sections for Euler, Pre-Calculus unit 3 (Exponential, Logarithmic and Logistic Functions). Run from this folder.
import json, math
from pc_helpers import *

T = {}
E = math.e

# ============ Topic 1: exponential and logistic functions ============
p = Plot(40, 16, 300, 210, (-3, 3), (-0.5, 8), xt=[-3, -2, -1, 0, 1, 2, 3], yt=[0, 2, 4, 6, 8])
p.curve(lambda x: 2 ** x, -3, 3, 120, 'c1').curve(lambda x: E ** x, -3, 2.08, 120, 'c2').curve(lambda x: 0.5 ** x, -3, 3, 120, 'c3')
p.tx(2.6, 6.6, '2ˣ', 'sm', 'middle').tx(1.6, 7.3, 'eˣ', 'sm', 'end').tx(-2.6, 7.0, '(½)ˣ', 'sm', 'middle').pt(0, 1, 'dt', 4).tx(-0.15, 1.8, '(0, 1)', 'sm', 'end')
s = p.s + '<text class="ti" x="370" y="40">f(x) = a·bˣ, here a = 1</text><text class="tx" x="370" y="66">b &gt; 1: growth (rises to the right)</text><text class="tx" x="370" y="86">0 &lt; b &lt; 1: decay (falls to the right)</text><text class="tx" x="370" y="112">Every graph passes through (0, a)</text><text class="tx" x="370" y="132">The x axis is a horizontal asymptote</text><text class="tx" x="370" y="152">Domain: all reals. Range: y &gt; 0</text><text class="tx" x="370" y="178">(½)ˣ = 2⁻ˣ is 2ˣ reflected in the y axis</text>'
f1 = fig(s, 640, 250, 'Graphs of 2 to the x, e to the x and one half to the x', '<b>Figure 1.</b> Exponential growth and decay. All three pass through (0, 1); the larger the base, the faster the rise. A base between 0 and 1 gives decay, the mirror image of the matching growth curve.')
lg = lambda t: 500 / (1 + 24 * E ** (-0.8 * t))
p = Plot(40, 16, 330, 210, (0, 10), (0, 560), xt=[0, 2, 4, 6, 8, 10], yt=[0, 100, 200, 300, 400, 500])
p.line(0, 500, 10, 500, 'gh').curve(lg, 0, 10, 160, 'c1').pt(0, 20, 'dt2', 4).pt(math.log(24) / 0.8, 250, 'dt', 5)
p.tx(9.8, 520, 'y = 500 (limit to growth)', 'sm', 'end').tx(math.log(24) / 0.8 + 0.25, 240, 'half way, fastest growth', 'sm', 'start').tx(1.6, 8, 'P(0) = 20', 'sm', 'start')
s = p.s + '<text class="ti" x="400" y="40">P(t) = 500 / (1 + 24e^(−0.8t))</text><text class="tx" x="400" y="66">Starts like exponential growth,</text><text class="tx" x="400" y="84">then levels off at the</text><text class="tx" x="400" y="102">carrying capacity c = 500.</text><text class="tx" x="400" y="130">Steepest at P = c/2 = 250,</text><text class="tx" x="400" y="148">reached at t = ln 24 / 0.8 ≈ 3.97.</text>'
f2 = fig(s, 660, 250, 'A logistic growth curve leveling off at 500', '<b>Figure 2.</b> A logistic model. Early on it grows almost exponentially; as it nears the carrying capacity the growth slows and the curve flattens toward the horizontal asymptote y = 500.')
T['pc:exponential-and-logistic-functions'] = f'''
<h2 id="deep-exp">Exponential functions</h2>
<p>An <b>exponential function</b> has the variable in the exponent: f(x) = a·b<sup>x</sup>, with a ≠ 0, b &gt; 0 and b ≠ 1. The number a is the <b>initial value</b> f(0), and b is the <b>growth factor</b>: every time x increases by 1, the output is multiplied by b. Compare a linear function, which <i>adds</i> the same amount for each step; an exponential <i>multiplies</i> by the same factor. That one difference explains why exponential growth starts slowly and then overwhelms any line or polynomial.</p>
<p>If b &gt; 1 the function shows <b>exponential growth</b>; if 0 &lt; b &lt; 1 it shows <b>exponential decay</b>. Writing b = 1 + r, the number r is the percentage rate per step: b = 1.06 means 6% growth, b = 0.85 means 15% decay. The graph of y = b<sup>x</sup> always passes through (0, 1), lies entirely above the x axis, and approaches the x axis as an asymptote on one side (Figure 1). Its domain is all real numbers and its range is y &gt; 0.</p>
{f1}
<p>All the transformations from Unit 1 apply. y = 3·2<sup>x−1</sup> + 4, for example, is 2<sup>x</sup> shifted 1 right, stretched by 3 and lifted 4, so its asymptote moves up to y = 4.</p>
<h2 id="deep-e">The natural base e</h2>
<p>One base is special. The number <b>e ≈ 2.71828</b> is the value that (1 + 1/n)<sup>n</sup> approaches as n grows without bound; it appears when growth is compounded continuously (Topic 5). The function y = e<sup>x</sup> is called <i>the</i> exponential function. Its importance shows up in calculus: it is the only exponential whose slope at every point equals its own value. Any exponential can be written with base e, since b<sup>x</sup> = e<sup>(ln b)x</sup>, so models are often written as A e<sup>kt</sup>, with k &gt; 0 for growth and k &lt; 0 for decay.</p>
<h2 id="deep-logistic">Logistic functions: growth with a limit</h2>
<p>Nothing grows exponentially forever. A population runs out of food or space; a rumor runs out of people who have not heard it. A <b>logistic function</b> models growth that starts exponentially and then levels off:</p>
<p style="text-align:center">f(x) = c / (1 + a·e<sup>−bx</sup>) &nbsp;&nbsp;&nbsp; (a, b, c &gt; 0)</p>
<p>The number c is the <b>limit to growth</b> or carrying capacity; the graph has horizontal asymptotes y = 0 on the left and y = c on the right. The initial value is f(0) = c/(1 + a). The curve is steepest, growing fastest, when it is exactly halfway to the limit, f = c/2, which happens when a·e<sup>−bx</sup> = 1, that is at x = (ln a)/b (Figure 2).</p>
{f2}
<h2 id="deep-examples3a">More worked examples</h2>
<p><b>A.</b> Find the exponential function f(x) = a·b<sup>x</sup> whose graph passes through (0, 3) and (2, 12).</p>
<p>f(0) = a = 3. Then f(2) = 3b² = 12, so b² = 4 and b = 2 (b must be positive). <b>f(x) = 3·2<sup>x</sup></b>.</p>
<p><b>B.</b> A town of 8,400 people shrinks by 2.5% per year. Write a model and estimate the population after 10 years.</p>
<p>The factor is b = 1 − 0.025 = 0.975, so P(t) = 8400(0.975)<sup>t</sup>. After 10 years P = 8400(0.975)<sup>10</sup> ≈ <b>6,521</b>.</p>
<p><b>C.</b> For P(t) = 500/(1 + 24e<sup>−0.8t</sup>), find the initial value, the limit and the time of fastest growth.</p>
<p>P(0) = 500/25 = <b>20</b>. The limit is <b>500</b>. Fastest growth is at P = 250, when 24e<sup>−0.8t</sup> = 1, so t = ln 24/0.8 ≈ <b>3.97</b>.</p>
<p><b>Common mistakes.</b> Confusing a·b<sup>x</sup> with (ab)<sup>x</sup>: the exponent applies to b only. Writing 6% growth as b = 0.06 instead of 1.06. Expecting an exponential graph to cross its asymptote.</p>
'''

# ============ Topic 2: logarithmic functions ============
p = Plot(40, 16, 260, 240, (-3, 6), (-3, 6), xt=[-2, 0, 2, 4, 6], yt=[-2, 0, 2, 4, 6])
p.line(-3, -3, 6, 6, 'gh').curve(lambda x: 2 ** x, -3, 2.58, 120, 'c1').curve(lambda x: math.log2(x), 0.13, 6, 120, 'c2')
p.pt(0, 1, 'dt', 4).pt(1, 0, 'dt2', 4).pt(1, 2, 'dt', 4).pt(2, 1, 'dt2', 4)
p.tx(1.6, 4.4, 'y = 2ˣ', 'sm', 'end').tx(5.6, 2.9, 'y = log₂ x', 'sm', 'end').tx(5.9, 4.6, 'y = x', 'sm', 'end')
s = p.s + '<text class="ti" x="330" y="40">Inverse functions</text><text class="tx" x="330" y="66">(1, 2) on y = 2ˣ ↔ (2, 1) on y = log₂ x</text><text class="tx" x="330" y="86">Swap x and y: reflect in y = x</text><text class="tx" x="330" y="112">log₂ x: domain x &gt; 0, range all reals</text><text class="tx" x="330" y="132">vertical asymptote x = 0</text><text class="tx" x="330" y="152">passes through (1, 0) and (b, 1)</text>'
f3 = fig(s, 640, 280, 'y equals 2 to the x and y equals log base 2 of x reflected across y equals x', '<b>Figure 3.</b> A logarithm undoes an exponential. Each point (a, b) on y = 2<sup>x</sup> becomes (b, a) on y = log₂ x, so the two graphs are mirror images in the line y = x. The horizontal asymptote of one becomes the vertical asymptote of the other.')
p = Plot(40, 16, 300, 200, (-0.5, 8), (-3, 3), xt=[0, 2, 4, 6, 8], yt=[-2, 0, 2])
p.curve(lambda x: math.log(x), 0.06, 8, 140, 'c1').curve(lambda x: math.log10(x), 0.0015, 8, 160, 'c2').curve(lambda x: math.log(x - 2) + 1, 2.03, 8, 140, 'c3')
p.line(2, -3, 2, 3, 'gh').tx(7.9, 2.35, 'ln x', 'sm', 'end').tx(7.9, 0.55, 'log x', 'sm', 'end').tx(5.4, 2.55, 'ln(x − 2) + 1', 'sm', 'end').tx(2.1, -2.6, 'x = 2', 'sm', 'start')
s = p.s + '<text class="ti" x="380" y="40">Comparing logarithms</text><text class="tx" x="380" y="66">ln x = log_e x (natural log)</text><text class="tx" x="380" y="86">log x = log₁₀ x (common log)</text><text class="tx" x="380" y="106">Both pass through (1, 0)</text><text class="tx" x="380" y="132">ln(x − 2) + 1: shifted right 2</text><text class="tx" x="380" y="152">and up 1; asymptote x = 2,</text><text class="tx" x="380" y="172">domain x &gt; 2</text>'
f4 = fig(s, 640, 240, 'Graphs of natural log, common log and a shifted natural log', '<b>Figure 4.</b> The natural and common logarithms rise without bound but very slowly. A horizontal shift moves the vertical asymptote and changes the domain: ln(x − 2) + 1 is defined only for x &gt; 2.')
T['pc:properties-of-logarithmic-functions'] = f'''
<h2 id="deep-logdef">A logarithm is an exponent</h2>
<p>Because y = b<sup>x</sup> is one-to-one, it has an inverse, and that inverse is the <b>logarithm</b> with base b. The definition is a translation between two ways of writing the same fact:</p>
<p style="text-align:center"><b>log<sub>b</sub> x = y &nbsp;exactly when&nbsp; b<sup>y</sup> = x</b> &nbsp;&nbsp; (b &gt; 0, b ≠ 1, x &gt; 0)</p>
<p>So log<sub>b</sub> x answers the question "what power of b gives x?" For example log₂ 32 = 5 because 2⁵ = 32, and log₁₀ 0.001 = −3 because 10<sup>−3</sup> = 0.001. Two bases have their own names: the <b>common logarithm</b> log x means log₁₀ x, and the <b>natural logarithm</b> ln x means log<sub>e</sub> x. Because the two functions undo each other, log<sub>b</sub>(b<sup>x</sup>) = x for every x, and b<sup>log<sub>b</sub> x</sup> = x for every x &gt; 0. Also log<sub>b</sub> 1 = 0 and log<sub>b</sub> b = 1.</p>
<h2 id="deep-loggraph">Graphs of logarithmic functions</h2>
<p>The graph of y = log<sub>b</sub> x is the reflection of y = b<sup>x</sup> in the line y = x (Figure 3). Everything about the exponential graph swaps roles: the domain of the log is x &gt; 0 (the range of the exponential), its range is all real numbers, the horizontal asymptote y = 0 becomes the vertical asymptote x = 0, and the point (0, 1) becomes (1, 0). For b &gt; 1 the log increases, but extremely slowly: ln x does not reach 10 until x passes 22,000.</p>
{f3}
<p>Transformations work as usual (Figure 4). The key thing to track is the <b>domain</b>: whatever is inside the log must be positive, so y = ln(x − 2) + 1 requires x &gt; 2 and has its asymptote at x = 2.</p>
{f4}
<h2 id="deep-logprops">Properties of logarithms</h2>
<p>Since logs are exponents, the laws of exponents become laws of logarithms. For positive M and N:</p>
<ul>
<li><b>Product:</b> log<sub>b</sub>(MN) = log<sub>b</sub> M + log<sub>b</sub> N (multiplying powers adds exponents).</li>
<li><b>Quotient:</b> log<sub>b</sub>(M/N) = log<sub>b</sub> M − log<sub>b</sub> N.</li>
<li><b>Power:</b> log<sub>b</sub>(M<sup>k</sup>) = k·log<sub>b</sub> M.</li>
<li><b>Change of base:</b> log<sub>b</sub> x = ln x / ln b = log x / log b. This is how a calculator finds logs in any base.</li>
</ul>
<p>Using them left to right is called <b>expanding</b>; right to left is <b>condensing</b>. There is no rule for the log of a sum: log(M + N) cannot be simplified, and it is <i>not</i> log M + log N.</p>
<h2 id="deep-examples3b">More worked examples</h2>
<p><b>A.</b> Evaluate log₂ 32, log 0.001, ln e⁴ and log₉ 3 without a calculator.</p>
<p>2⁵ = 32 gives <b>5</b>; 10<sup>−3</sup> = 0.001 gives <b>−3</b>; ln e⁴ = <b>4</b>; and 9<sup>1/2</sup> = 3 gives <b>1/2</b>.</p>
<p><b>B.</b> Expand ln(x³√y / z²).</p>
<p>Quotient, then product, then power: ln x³ + ln y<sup>1/2</sup> − ln z² = <b>3 ln x + ½ ln y − 2 ln z</b>.</p>
<p><b>C.</b> Condense 2 log x − log(x + 1) + log 5.</p>
<p>Power first: log x² − log(x + 1) + log 5, then combine: <b>log(5x²/(x + 1))</b>.</p>
<p><b>D.</b> Find log₃ 20 to four decimal places.</p>
<p>Change of base: log₃ 20 = ln 20 / ln 3 = 2.9957/1.0986 ≈ <b>2.7268</b>. Check: 3<sup>2.7268</sup> ≈ 20.</p>
<p><b>Common mistakes.</b> Writing log(M + N) = log M + log N. Dividing logs instead of subtracting them: log(M/N) is not log M / log N. Forgetting that the input of a log must be positive.</p>
'''

# ============ Topic 3: solving equations ============
p = Plot(40, 16, 300, 200, (-1, 5), (-1, 14), xt=[0, 1, 2, 3, 4, 5], yt=[0, 5, 10])
p.curve(lambda x: 2 ** x, -1, 3.8, 120, 'c1').line(-1, 10, 5, 10, 'gh').pt(math.log2(10), 10, 'dt2', 5).line(math.log2(10), 0, math.log2(10), 10, 'gh')
p.tx(math.log2(10) + 0.1, 0.6, 'x = log₂ 10 ≈ 3.32', 'sm', 'start').tx(3.5, 13.0, 'y = 2ˣ', 'sm', 'end').tx(-0.8, 10.6, 'y = 10', 'sm', 'start')
s = p.s + '<text class="ti" x="380" y="40">Solve 2ˣ = 10</text><text class="tx" x="380" y="66">Graphically: where the curve</text><text class="tx" x="380" y="84">meets the line y = 10</text><text class="tx" x="380" y="110">Algebraically: take ln of both</text><text class="tx" x="380" y="128">sides, x ln 2 = ln 10,</text><text class="tx" x="380" y="146">x = ln 10 / ln 2 ≈ 3.32</text>'
f5 = fig(s, 640, 240, 'Graph of 2 to the x meeting the line y equals 10', '<b>Figure 5.</b> An exponential equation has a solution wherever the curve meets the horizontal line. Logarithms find that x exactly; the graph is a good check that the answer is reasonable.')
T['pc:solving-exponential-and-logarithmic-equations'] = f'''
<h2 id="deep-solve-exp">Solving exponential equations</h2>
<p>An exponential equation has the unknown in an exponent. There are two standard methods.</p>
<ul>
<li><b>Same base.</b> If both sides can be written as powers of the same base, set the exponents equal, because b<sup>x</sup> is one-to-one. 8<sup>x</sup> = 32 becomes 2<sup>3x</sup> = 2<sup>5</sup>, so 3x = 5 and x = 5/3.</li>
<li><b>Take logarithms.</b> Otherwise, <i>isolate</i> the exponential term first, then take the log (usually ln) of both sides and use the power rule to bring the exponent down. 2<sup>x</sup> = 10 gives x ln 2 = ln 10, so x = ln 10/ln 2 ≈ 3.32 (Figure 5).</li>
</ul>
{f5}
<p>The word "isolate" matters. In 5·3<sup>x</sup> = 80, divide by 5 first (3<sup>x</sup> = 16) before taking logs. Taking the log of 5·3<sup>x</sup> directly works too, but it is an extra step and a common place to make a mistake.</p>
<p>Some equations are quadratics in disguise. In e<sup>2x</sup> − 5e<sup>x</sup> + 6 = 0, let u = e<sup>x</sup>, so e<sup>2x</sup> = u²: u² − 5u + 6 = 0, u = 2 or 3, and x = ln 2 or ln 3. If a value of u comes out negative or zero, discard it, because e<sup>x</sup> is always positive.</p>
<h2 id="deep-solve-log">Solving logarithmic equations</h2>
<p>A logarithmic equation has the unknown inside a log. The method is to <b>condense</b> into a single log on one side, then <b>rewrite in exponential form</b>: log<sub>b</sub>(stuff) = c becomes stuff = b<sup>c</sup>. Alternatively, if both sides are single logs with the same base, set their insides equal.</p>
<p>Because condensing can enlarge the domain, these equations can produce <b>extraneous solutions</b>. Always check each answer in the <i>original</i> equation and reject any that makes the input of a log zero or negative.</p>
<h2 id="deep-examples3c">More worked examples</h2>
<p><b>A.</b> Solve 5·3<sup>x</sup> = 80.</p>
<p>3<sup>x</sup> = 16, so x = ln 16/ln 3 ≈ <b>2.524</b>.</p>
<p><b>B.</b> Solve e<sup>2x</sup> − 5e<sup>x</sup> + 6 = 0.</p>
<p>With u = e<sup>x</sup>: (u − 2)(u − 3) = 0, so e<sup>x</sup> = 2 or 3 and <b>x = ln 2 ≈ 0.693 or x = ln 3 ≈ 1.099</b>.</p>
<p><b>C.</b> Solve log x + log(x − 3) = 1.</p>
<p>Condense: log(x(x − 3)) = 1, so x² − 3x = 10, x² − 3x − 10 = 0, (x − 5)(x + 2) = 0. Check: x = 5 gives log 5 + log 2 = log 10 = 1, valid. x = −2 makes log x undefined, so it is extraneous. <b>x = 5</b>.</p>
<p><b>D.</b> Solve ln(x + 1) = 2.</p>
<p>Exponential form: x + 1 = e², so <b>x = e² − 1 ≈ 6.389</b>.</p>
<p><b>Common mistakes.</b> Taking logs before isolating the exponential. "Cancelling" logs that are added (log x + log 3 = log 12 gives log 3x = log 12, so x = 4, not x + 3 = 12). Forgetting to check log equations for extraneous roots.</p>
'''

# ============ Topic 4: growth and decay models ============
p = Plot(40, 16, 320, 200, (0, 4), (0, 110), xt=[0, 1, 2, 3, 4], yt=[0, 25, 50, 75, 100])
p.curve(lambda h: 100 * 0.5 ** h, 0, 4, 120, 'c1')
for h_ in range(1, 4):
    p.line(h_, 0, h_, 100 * 0.5 ** h_, 'gh').line(0, 100 * 0.5 ** h_, h_, 100 * 0.5 ** h_, 'gh').pt(h_, 100 * 0.5 ** h_, 'dt2', 4)
p.tx(1.05, 56, '50%', 'sm', 'start').tx(2.05, 31, '25%', 'sm', 'start').tx(3.05, 18.5, '12.5%', 'sm', 'start')
s = p.s + '<text class="sm" x="200" y="244" text-anchor="middle">time, in half-lives</text><text class="ti" x="400" y="40">Half-life</text><text class="tx" x="400" y="66">Each half-life the amount</text><text class="tx" x="400" y="84">is multiplied by ½, however</text><text class="tx" x="400" y="102">much there is to begin with.</text><text class="tx" x="400" y="130">A(t) = A₀ (½)^(t / h)</text><text class="tx" x="400" y="150">= A₀ e^(−kt), k = ln 2 / h</text>'
f6 = fig(s, 660, 252, 'Exponential decay showing the amount halving every half-life', '<b>Figure 6.</b> Radioactive decay. After one half-life 50% remains, after two 25%, after three 12.5%. The same idea with doubling describes exponential growth.')
p = Plot(40, 16, 320, 200, (0, 40), (0, 100), xt=[0, 10, 20, 30, 40], yt=[0, 20, 40, 60, 80, 100])
k = math.log(70 / 50) / 5
p.line(0, 20, 40, 20, 'gh').curve(lambda t_: 20 + 70 * E ** (-k * t_), 0, 40, 120, 'c1').pt(0, 90, 'dt', 4).pt(5, 70, 'dt2', 4).pt(math.log(3.5) / k, 40, 'dt2', 4)
p.tx(1, 14, 'room: 20 °C', 'sm', 'start').tx(1, 94, '90 °C', 'sm', 'start').tx(6, 74, '70 °C at 5 min', 'sm', 'start').tx(math.log(3.5) / k + 1, 44, '40 °C at 18.6 min', 'sm', 'start')
s = p.s + '<text class="sm" x="200" y="244" text-anchor="middle">time (min)</text><text class="ti" x="400" y="40">Newton&#39;s law of cooling</text><text class="tx" x="400" y="66">T(t) = Tₛ + (T₀ − Tₛ) e^(−kt)</text><text class="tx" x="400" y="90">The difference from room</text><text class="tx" x="400" y="108">temperature decays</text><text class="tx" x="400" y="126">exponentially; T approaches</text><text class="tx" x="400" y="144">Tₛ but never reaches it.</text>'
f7 = fig(s, 660, 252, 'A cooling curve approaching room temperature', '<b>Figure 7.</b> Coffee cooling in a 20 °C room. One measurement (70 °C after 5 minutes) fixes the rate constant k; the model then predicts every later temperature.')
T['pc:exponential-growth-and-decay-models'] = f'''
<h2 id="deep-model">The exponential model</h2>
<p>A quantity grows or decays exponentially when its rate of change is proportional to its size: the more there is, the faster it changes. Money earning interest, bacteria dividing, a drug clearing from the blood and a radioactive sample decaying all behave this way. The model can be written in two equivalent forms:</p>
<p style="text-align:center">A(t) = A₀·b<sup>t</sup> &nbsp;&nbsp;&nbsp; or &nbsp;&nbsp;&nbsp; A(t) = A₀·e<sup>kt</sup>, with k = ln b</p>
<p>A₀ is the amount at t = 0. With base e, k is the <b>continuous rate</b>: k &gt; 0 for growth and k &lt; 0 for decay. Two data points determine the model: one gives A₀, the other gives b or k.</p>
<h2 id="deep-double">Doubling time and half-life</h2>
<p>For growth, the <b>doubling time</b> d is how long the quantity takes to double, and A(t) = A₀·2<sup>t/d</sup>. For decay, the <b>half-life</b> h is how long half of it takes to disappear, and A(t) = A₀·(½)<sup>t/h</sup> (Figure 6). Both are constant: it takes as long to go from 100 g to 50 g as from 2 g to 1 g. Linking the forms, k = ln 2/d for growth and k = −ln 2/h for decay. A quick estimate, the "rule of 70", says a quantity growing at p% per year doubles in about 70/p years.</p>
{f6}
<h2 id="deep-cooling">Newton's law of cooling</h2>
<p>A hot object in a cooler room does not cool to zero; it approaches the room's temperature T<sub>s</sub>. What decays exponentially is the <i>difference</i> T − T<sub>s</sub>:</p>
<p style="text-align:center">T(t) = T<sub>s</sub> + (T₀ − T<sub>s</sub>)·e<sup>−kt</sup></p>
<p>One measurement after the start is enough to find k (Figure 7). The same form describes a cold drink warming up, with T₀ below T<sub>s</sub>.</p>
{f7}
<h2 id="deep-examples3d">More worked examples</h2>
<p><b>A.</b> A culture of 200 bacteria doubles every 3 hours. How many are there after 10 hours?</p>
<p>N(t) = 200·2<sup>t/3</sup>, so N(10) = 200·2<sup>10/3</sup> ≈ <b>2,016</b>.</p>
<p><b>B.</b> Carbon-14 has a half-life of 5,730 years. A bone has 30% of its original carbon-14. How old is it?</p>
<p>0.30 = (½)<sup>t/5730</sup>. Take ln: ln 0.30 = (t/5730) ln 0.5, so t = 5730·ln 0.30/ln 0.5 ≈ <b>9,950 years</b>.</p>
<p><b>C.</b> Coffee at 90 °C is left in a 20 °C room and is 70 °C after 5 minutes. When will it reach 40 °C?</p>
<p>T = 20 + 70e<sup>−kt</sup>. At t = 5: 50 = 70e<sup>−5k</sup>, so k = ln(70/50)/5 ≈ 0.0673 per minute. For T = 40: 20 = 70e<sup>−kt</sup>, so t = ln(3.5)/0.0673 ≈ <b>18.6 minutes</b>.</p>
<p><b>Common mistakes.</b> Using the half-life as if it were the rate k. Applying the plain decay model to cooling, which would predict the coffee freezing. Rounding k too early, which spoils later answers.</p>
'''

# ============ Topic 5: mathematics of finance ============
p = Plot(50, 16, 320, 200, (0, 40), (0, 12000), xt=[0, 10, 20, 30, 40], yt=[0, 4000, 8000, 12000])
p.curve(lambda t_: 1000 * (1 + 0.06 * t_), 0, 40, 60, 'c3').curve(lambda t_: 1000 * 1.06 ** t_, 0, 40, 120, 'c1').curve(lambda t_: 1000 * E ** (0.06 * t_), 0, 40, 120, 'c2')
p.tx(39, 3900, 'simple: $3,400', 'sm', 'end').tx(30, 9800, 'continuous: $11,023', 'sm', 'end').tx(30, 8700, 'annual: $10,286', 'sm', 'end')
s = p.s + '<text class="sm" x="210" y="244" text-anchor="middle">years</text><text class="ti" x="410" y="40">$1,000 at 6% for 40 years</text><text class="tx" x="410" y="66">Simple interest grows in a line.</text><text class="tx" x="410" y="86">Compound interest grows</text><text class="tx" x="410" y="104">exponentially: interest earns</text><text class="tx" x="410" y="122">interest. Compounding more</text><text class="tx" x="410" y="140">often helps, but only a little.</text>'
f8 = fig(s, 670, 252, 'Simple, annually compounded and continuously compounded growth of 1000 dollars', '<b>Figure 8.</b> The same $1,000 at 6% under three rules. Over long periods compounding makes a huge difference; the step from annual to continuous compounding is much smaller.')
i_, n_, P_ = 0.005, 60, 25000
R_ = P_ * i_ / (1 - (1 + i_) ** -n_)
bal = lambda m: P_ * (1 + i_) ** m - R_ * ((1 + i_) ** m - 1) / i_
p = Plot(56, 16, 320, 200, (0, 60), (0, 26000), xt=[0, 12, 24, 36, 48, 60], yt=[0, 10000, 20000])
p.curve(bal, 0, 60, 120, 'c1').pt(30, bal(30), 'dt2', 4).tx(31, bal(30) + 1200, 'halfway: $%s left' % format(round(bal(30), -1), ',.0f'), 'sm', 'start')
s = p.s + '<text class="sm" x="216" y="244" text-anchor="middle">months</text><text class="ti" x="410" y="40">$25,000 loan, 6%, 60 months</text><text class="tx" x="410" y="66">Payment R = $483.32 a month</text><text class="tx" x="410" y="90">Early payments are mostly</text><text class="tx" x="410" y="108">interest, so the balance falls</text><text class="tx" x="410" y="126">slowly at first and faster</text><text class="tx" x="410" y="144">near the end.</text>'
f9 = fig(s, 670, 252, 'Loan balance over 60 months of payments', '<b>Figure 9.</b> Amortizing a car loan. The balance curve bends downward because each payment covers that month&#39;s interest first; as the balance shrinks, more of every payment goes to principal.')
T['pc:the-mathematics-of-finance'] = f'''
<h2 id="deep-compound">Compound interest</h2>
<p>With <b>simple interest</b>, only the original principal P earns interest, so the balance grows in a straight line: A = P(1 + rt). With <b>compound interest</b>, interest is added to the balance and then earns interest itself, which makes the growth exponential. If the annual rate r is compounded n times a year for t years,</p>
<p style="text-align:center">A = P(1 + r/n)<sup>nt</sup></p>
<p>Each compounding period multiplies the balance by (1 + r/n), and there are nt periods. Common choices are n = 1 (annually), 4 (quarterly), 12 (monthly) and 365 (daily).</p>
<h2 id="deep-continuous">Continuous compounding and APY</h2>
<p>As n grows without bound, (1 + r/n)<sup>nt</sup> approaches e<sup>rt</sup>, which gives <b>continuous compounding</b>: A = Pe<sup>rt</sup>. This is where the number e comes from. Figure 8 shows that the jump from simple to compound interest is enormous over long times, but the step from annual to continuous compounding is modest.</p>
{f8}
<p>To compare offers with different compounding, banks quote the <b>annual percentage yield</b>, the simple rate that would give the same result in one year: APY = (1 + r/n)<sup>n</sup> − 1, or e<sup>r</sup> − 1 for continuous compounding.</p>
<h2 id="deep-annuity">Annuities and loans</h2>
<p>An <b>annuity</b> is a sequence of equal payments R made at equal intervals. With periodic rate i = r/n and N payments, each payment grows for a different length of time, and adding them up (a geometric series) gives the future value of a savings plan:</p>
<p style="text-align:center">FV = R·[(1 + i)<sup>N</sup> − 1] / i</p>
<p>A loan runs the other way: you receive the present value PV now and repay it with N equal payments. The payment needed is</p>
<p style="text-align:center">R = PV·i / [1 − (1 + i)<sup>−N</sup>]</p>
<p>Each payment first covers the interest due on the remaining balance, and the rest reduces the balance, so the balance falls slowly at first and faster later (Figure 9). This schedule is called <b>amortization</b>.</p>
{f9}
<h2 id="deep-examples3e">More worked examples</h2>
<p><b>A.</b> $5,000 is invested at 4.5% compounded monthly for 10 years. Find the balance, the balance with continuous compounding, and the APY.</p>
<p>A = 5000(1 + 0.045/12)<sup>120</sup> ≈ <b>$7,834.96</b>. Continuously: 5000e<sup>0.45</sup> ≈ <b>$7,841.56</b>. APY = (1.00375)<sup>12</sup> − 1 ≈ <b>4.59%</b>.</p>
<p><b>B.</b> You save $200 a month at 6% compounded monthly for 30 years. How much will you have?</p>
<p>i = 0.005, N = 360: FV = 200[(1.005)<sup>360</sup> − 1]/0.005 ≈ <b>$200,903</b>, of which only $72,000 is your own deposits.</p>
<p><b>C.</b> Find the monthly payment on a $25,000 car loan at 6% for 5 years, and the total interest.</p>
<p>i = 0.005, N = 60: R = 25000(0.005)/[1 − (1.005)<sup>−60</sup>] ≈ <b>$483.32</b>. Total paid 60 × 483.32 = $28,999, so the interest is about <b>$3,999</b>.</p>
<p><b>Common mistakes.</b> Using the annual rate r where the periodic rate i = r/n belongs, or years where the number of periods belongs. Typing (1 + r/n)<sup>nt</sup> without brackets around the exponent. Comparing nominal rates instead of APYs.</p>
'''

# ============ Unit page ============
U = '''
<h2 id="deep-unit">How to use this unit</h2>
<p>Unit 3 is about functions whose variable sits in the exponent, and their inverses. Each topic below starts with a full explanation with figures, followed by the reference summary, worked examples, common mistakes and a flashcard deck. Work through the topics in order; each one uses the one before.</p>
<ol>
<li><b>Exponential and Logistic Functions.</b> a·b<sup>x</sup>, growth and decay, the number e, and logistic growth with a limit.</li>
<li><b>Properties of Logarithmic Functions.</b> Logs as exponents, their graphs, the product, quotient and power rules, change of base.</li>
<li><b>Solving Exponential and Logarithmic Equations.</b> Same-base and take-logs methods, quadratic-type equations, extraneous solutions.</li>
<li><b>Exponential Growth and Decay Models.</b> Doubling time, half-life, Newton&#39;s law of cooling.</li>
<li><b>The Mathematics of Finance.</b> Compound and continuous interest, APY, annuities and loan payments.</li>
</ol>
<p><b>What to be able to do when you finish.</b> Write an exponential model from two data points; read the asymptotes, intercepts and limit of exponential and logistic graphs; convert between exponential and logarithmic form; expand and condense logarithms; solve exponential and logarithmic equations and reject extraneous answers; build growth, decay and cooling models; and compute compound interest, APY, the future value of savings and a loan payment.</p>
<p>A word on how it connects: in Calculus, e<sup>x</sup> is the function equal to its own derivative and ln x is the antiderivative of 1/x. Exponential models are the first differential equations you will solve, and logarithmic differentiation uses the log rules from Topic 2.</p>
<div class="cm-meta"><button onclick="openPractice((secById('PC 3') || {}).g, 'PC 3')">Practice unit 3</button></div>
'''

pages = {k: v for k, v in T.items()}
pages['pc:03-exponential-logarithmic-and-logistic-functions'] = U
json.dump(pages, open('pc3.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print({k: len(v.split()) for k, v in pages.items()})
