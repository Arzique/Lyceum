# one-time wording corrections in the older Calculus II unit 2 text (safe to run again)
import json
p = '../../apps/calcmaster/base.html'
L = open(p, encoding='utf-8').read().split('\n')
i = next(k for k, l in enumerate(L) if l.startswith('const LIB = '))
d = json.loads(L[i][12:].rstrip(';'))
F = [
    ('surface-area-of-a-solid-of-revolution', 'the integral becomes a volume, not a surface area', 'the slant factor is counted twice, so every band comes out too wide; square it only to simplify, then take the root again'),
    ('fluid-force-and-hydrostatic-pressure', 'For a vertical plate you may use the average pressure, which is the pressure at the <b>centroid</b>, but only because the width is being integrated correctly in the first place.', 'For a vertical plate, the pressure at the <b>centroid</b> times the area does give the right total, because the integral of depth times width equals the centroid depth times the area.'),
    ('fluid-force-and-hydrostatic-pressure', 'Doubling the depth of the plate in #1 while keeping its size. What happens to the force?', 'Lower the plate in #1 without changing its size. What happens to the force?'),
    ('centroids-and-the-center-of-mass', 'dx·... =', 'dx ='),
]
for k, a, b in F:
    q = d['pages']['c2:' + k]
    if b not in q['h'] or a in q['h']:
        assert q['h'].count(a) == 1, (k, a)
        q['h'] = q['h'].replace(a, b)
L[i] = 'const LIB = ' + json.dumps(d, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + ';'
open(p, 'w', encoding='utf-8').write('\n'.join(L))
