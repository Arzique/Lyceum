from ca_figs import *
FIG = {}
def pic(name, s, w, h, alt, cap): FIG[name] = fig(s, w, h, alt, cap)
def dot(x, y, c='#64748b', r=5, f=1): return '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s" fill-opacity="%g"/>' % (x, y, r, c, f)
def circ(x, y, r, c, f=.15): return '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s" fill-opacity="%g" stroke="%s" stroke-width="1.6"/>' % (x, y, r, c, f, c)
# unit 1
s = ''
for k, n in enumerate((2, 3, 4, 5, 6)):
    cx = 70 + k * 125; P_ = [(cx + 42 * math.sin(2 * math.pi * i / n), 62 - 42 * math.cos(2 * math.pi * i / n)) for i in range(n)]
    s += ''.join('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="1.4"/>' % (*P_[i], *P_[j], B) for i in range(n) for j in range(i)) + ''.join(dot(*q, c=O) for q in P_)
    s += tx(cx, 134, '%d people: %d' % (n, n * (n - 1) // 2), 'sm')
pic('handshake', s, 640, 146, 'Two to six points with every pair joined', '<b>Figure 1.</b> Handshakes as lines between people. Each new person adds one line to everyone already there.')
s = ''
for i in range(6):
    for j in range(6): s += block(200 + i * 26, 150 - j * 26, 24, 24, [B, O][max(i, j) % 2])
for k in range(6): s += tx(380, 167 - k * 26, '+ %d = %d' % (2 * k + 1, (k + 1) ** 2), 'sm', 'start')
pic('squares', s, 640, 184, 'A 6 by 6 square built from L shapes', '<b>Figure 1.</b> Each odd number is an L that makes the next square: 1, then 1 + 3 = 4, then 1 + 3 + 5 = 9.')
# unit 2
def three(ox, labels=True):
    s = circ(ox - 42, 80, 62, B) + circ(ox + 42, 80, 62, O) + circ(ox, 150, 62, G)
    return s
s = rect(140, 6, 360, 214) + three(320)
for x, y, t in ((258, 62, 'A only'), (382, 62, 'B only'), (320, 184, 'C only'), (320, 52, 'A, B'), (276, 122, 'A, C'), (364, 122, 'B, C'), (320, 106, 'all'), (480, 210, 'none')): s += tx(x, y, t, 'sm', 'middle' if t != 'none' else 'end')
s += tx(222, 24, 'A') + tx(418, 24, 'B') + tx(320, 232 - 6, '') + tx(392, 200, 'C')
pic('venn3', s, 640, 226, 'Three overlapping circles with their eight regions named', '<b>Figure 1.</b> Three sets cut the box into 8 regions, one for each way of being in or out.')
s = rect(140, 6, 360, 214) + three(320)
for x, y, t in ((258, 66, '25'), (382, 66, '22'), (320, 186, '13'), (320, 56, '13'), (276, 126, '7'), (364, 126, '5'), (320, 108, '5'), (478, 208, '10')): s += tx(x, y, t)
s += tx(222, 24, 'TV', 'sm') + tx(420, 24, 'web', 'sm') + tx(400, 200, 'papers', 'sm')
pic('survey', s, 640, 226, 'Venn diagram for the news survey', '<b>Figure 1.</b> The finished survey diagram. All eight numbers add to 100.')
# unit 3
s = ''
for k, name in enumerate(('All A are B', 'No A are B', 'Some A are B', 'Some A are not B')):
    cx = 84 + k * 158
    if k == 0: s += circ(cx, 60, 48, O) + circ(cx - 8, 68, 24, B) + tx(cx - 8, 73, 'A', 'sm') + tx(cx + 24, 40, 'B', 'sm')
    elif k == 1: s += circ(cx - 34, 60, 30, B) + circ(cx + 34, 60, 30, O) + tx(cx - 34, 65, 'A', 'sm') + tx(cx + 34, 65, 'B', 'sm')
    else:
        s += circ(cx - 24, 60, 40, B) + circ(cx + 24, 60, 40, O) + tx(cx - 46, 36, 'A', 'sm') + tx(cx + 46, 36, 'B', 'sm') + tx(cx if k == 2 else cx - 38, 68, '×')
    s += tx(cx, 130, name, 'sm')
pic('euler', s, 640, 142, 'Circle diagrams for all, no, some and some are not', '<b>Figure 1.</b> The four basic claims. The × marks a region that is known to have someone in it.')
# unit 4
s = ''
for k in range(3): # three 25s
    for i in range(5):
        for j in range(5): s += '<rect x="%d" y="%d" width="13" height="13" fill="%s" fill-opacity=".25" stroke="%s"/>' % (40 + k * 84 + i * 14, 30 + j * 14, B, B)
for k in range(4):
    for j in range(5): s += '<rect x="%d" y="%d" width="13" height="13" fill="%s" fill-opacity=".25" stroke="%s"/>' % (322 + k * 26, 30 + j * 14, O, O)
for k in range(2): s += '<rect x="%d" y="86" width="13" height="13" fill="%s" fill-opacity=".25" stroke="%s"/>' % (470 + k * 26, G, G)
s += tx(158, 124, '3 twenty-fives') + tx(368, 124, '4 fives') + tx(490, 124, '2 ones') + tx(570, 72, '= 97')
pic('blocks', s, 640, 136, 'Blocks showing 342 in base five', '<b>Figure 1.</b> 342 in base five: three flats of 25, four rods of 5 and two ones, 97 in all.')
# unit 5
s = block(150, 20, 150, 90, B) + block(300, 20, 120, 90, O) + tx(225, 70, '3 · 5') + tx(360, 70, '3 · 4') + tx(225, 14, '5') + tx(360, 14, '4') + tx(136, 70, '3')
pic('distrib', s, 640, 124, 'A 3 by 9 rectangle cut into 3 by 5 and 3 by 4', '<b>Figure 1.</b> The distributive property: 3(5 + 4) = 3·5 + 3·4. Cutting a rectangle does not change its area.')
s = block(150, 20, 200, 110, B) + block(350, 20, 60, 110, O) + block(150, 130, 200, 30, O) + block(350, 130, 60, 30, G)
s += tx(250, 80, '20 × 30 = 600') + tx(380, 80, '120') + tx(250, 150, '20 × 6 = 120') + tx(380, 150, '24') + tx(250, 14, '20') + tx(380, 14, '4') + tx(132, 80, '30') + tx(132, 150, '6')
pic('area24', s, 640, 174, 'Area model for 24 times 36', '<b>Figure 1.</b> 24 × 36 as four rectangles: 600 + 120 + 120 + 24 = 864.')
# unit 6
s = ''
for n in range(1, 51):
    x, y = 110 + ((n - 1) % 10) * 44, 24 + ((n - 1) // 10) * 32; pr = n > 1 and all(n % d for d in range(2, n))
    if pr: s += '<circle cx="%d" cy="%d" r="14" fill="%s" fill-opacity=".2" stroke="%s"/>' % (x, y - 4, B, B)
    s += tx(x, y + 1, str(n), 'tx' if pr else 'sm')
    if not pr and n > 1: s += '<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1.4"/>' % (x - 10, y + 5, x + 10, y - 13, '#64748b')
pic('sieve', s, 640, 176, 'Numbers 1 to 50 with primes circled', '<b>Figure 1.</b> The sieve for the numbers to 50. After crossing out multiples of 2, 3, 5 and 7, only primes are left (1 is neither prime nor composite).')
s = '<circle cx="320" cy="96" r="78" fill="none" stroke="#64748b" stroke-width="1.6"/>'
for h in range(1, 13): s += tx(320 + 64 * math.sin(h * math.pi / 6), 101 - 64 * math.cos(h * math.pi / 6), str(h))
pts = ['%.1f,%.1f' % (320 + 44 * math.sin(a * math.pi / 60), 96 - 44 * math.cos(a * math.pi / 60)) for a in range(90, 141)]
s += '<polyline class="c2" points="%s"/>' % ' '.join(pts) + arrowhead(320 + 44 * math.sin(138 * math.pi / 60), 96 - 44 * math.cos(138 * math.pi / 60), 320 + 44 * math.sin(140.6 * math.pi / 60), 96 - 44 * math.cos(140.6 * math.pi / 60)) + tx(320, 92, '+ 5', 'sm') + tx(430, 100, '9 + 5 ≡ 2 (mod 12)', 'tx', 'start')
pic('clock', s, 640, 188, 'A clock with an arrow from 9 to 2', '<b>Figure 1.</b> Five hours after 9 o’clock is 2 o’clock. Passing 12 starts again from 0.')
# unit 7
s = ''
for r, (parts, n, c, lab) in enumerate(((2, 1, B, '1/2 = 3/6'), (3, 1, O, '1/3 = 2/6'), (6, 5, G, '5/6'))):
    y = 12 + r * 46
    for i in range(6): s += '<rect x="%d" y="%d" width="60" height="30" fill="%s" fill-opacity="%s" stroke="#64748b"/>' % (120 + i * 60, y, c, '.3' if i < (3, 2, 5)[r] else '0')
    s += tx(500, y + 20, lab, 'tx', 'start')
pic('addfrac', s, 640, 146, 'Bars cut into sixths showing one half plus one third', '<b>Figure 1.</b> 1/2 + 1/3. Cut into sixths, the pieces match: 3 + 2 = 5 sixths.')
s = ln(40, 60, 610, 60, 'ax'); X = lambda v: 60 + v * 160
for v, t in ((0, '0'), (1, '1'), (2, '2'), (3, '3')): s += ln(X(v), 54, X(v), 66, 'ax') + tx(X(v), 84, t, 'sm')
for v, t, c in ((.75, '3/4', B), (1.5, '1.5', B), (8 / 3, '2.666…', B), (2 ** .5, '√2', O), (3 ** .5, '√3', O), (math.pi, 'π', O), (5 ** .5, '√5', O)): s += dot(X(v), 60, c, 5) + tx(X(v) + (10 if t == '1.5' else -6 if t == '√2' else 0), 42, t, 'sm')
pic('reals', s, 640, 96, 'Number line with rational and irrational points', '<b>Figure 1.</b> Fractions (blue) and irrational numbers (orange) on the same line. Between any two points there are infinitely many of both kinds.')
# unit 8
def cube(x, y, a, c): d = a * .35; return '<polygon points="%s" fill="%s" fill-opacity=".18" stroke="%s"/>' % (' '.join('%.1f,%.1f' % q for q in ((x, y), (x + a, y), (x + a, y + a), (x, y + a))), c, c) + '<polygon points="%s" fill="%s" fill-opacity=".3" stroke="%s"/>' % (' '.join('%.1f,%.1f' % q for q in ((x, y), (x + d, y - d), (x + a + d, y - d), (x + a, y))), c, c) + '<polygon points="%s" fill="%s" fill-opacity=".08" stroke="%s"/>' % (' '.join('%.1f,%.1f' % q for q in ((x + a, y), (x + a + d, y - d), (x + a + d, y + a - d), (x + a, y + a))), c, c)
s = cube(120, 96, 34, B)
for z in (1, 0):
    for i in range(2):
        for j in (1, 0): s += cube(300 + i * 34 + z * 12, 62 + j * 34 - z * 12, 34, O)
s += tx(143, 152, '1 cube', 'sm') + tx(345, 152, '8 cubes', 'sm') + tx(450, 70, 'length × 2', 'tx', 'start') + tx(450, 94, 'area × 4', 'tx', 'start') + tx(450, 118, 'volume × 8', 'tx', 'start')
pic('scale', s, 640, 162, 'A cube and a cube twice as long in each direction', '<b>Figure 1.</b> Doubling every length needs 4 times the paint and 8 times the filling.')
p = Plot(60, 15, 530, 190, (0, 30), (0, 1000), True, [0, 5, 10, 15, 20, 25, 30], [0, 250, 500, 750, 1000], 'years', '$')
R = 150000 * .005 / (1 - 1.005 ** -360)
bal = lambda t: 150000 * 1.005 ** (12 * t) - R * (1.005 ** (12 * t) - 1) / .005
pt = [(p.X(30 * i / 100), p.Y(bal(30 * i / 100) * .005)) for i in range(101)]
p.s += '<polygon points="%.1f,%.1f %s %.1f,%.1f" fill="%s" fill-opacity=".3"/>' % (p.X(0), p.Y(0), ' '.join('%.1f,%.1f' % q for q in pt), p.X(30), p.Y(0), R_)
p.s += '<polygon points="%s %.1f,%.1f %.1f,%.1f" fill="%s" fill-opacity=".25"/>' % (' '.join('%.1f,%.1f' % q for q in pt), p.X(30), p.Y(R), p.X(0), p.Y(R), B)
p.txt(p.X(6), p.Y(300), 'interest').txt(p.X(24), p.Y(620), 'pays off the loan')
pic('loan', p.s, 640, 240, 'Monthly payment split into interest and principal over 30 years', '<b>Figure 1.</b> A $150,000 loan at 6% for 30 years. Every payment is the same, but at first most of it is interest.')
s = ''
for k, (n, a) in enumerate((('24 people', 'ABC'), ('18 people', 'BCA'), ('13 people', 'CBA'))):
    x = 130 + k * 140; s += rect(x, 24, 100, 112) + tx(x + 50, 16, n, 'sm')
    for i, c in enumerate(a): s += block(x + 12, 32 + i * 34, 76, 28, {'A': B, 'B': O, 'C': G}[c]) + tx(x + 50, 51 + i * 34, c)
pic('votes', s, 640, 146, 'Three kinds of ballots', '<b>Figure 1.</b> The ballots, first choice on top. A has the most first places, and also the most last places.')
