"""Builds one of Euler's general courses from plain text: python3 build.py ca|is|fm
then: python3 ../../../tools/set_course.py <id>.json

Each unit is a text file <id>NN.txt:
  # Title | what it covers            unit head
  over: / thru: / guide:              unit page text (thru and guide may span paragraphs)
  fc: question || answer              flashcard of the unit (before the first topic) or of the topic
  f: formula | meaning | topic slug   formula sheet row
  g: term | definition | topic slug   glossary row
  c: question || answer | topic slug  extra flashcard
  @ Title | covers | alias, alias     starts a topic; its slug comes from the title
  ## Heading                          body text in the small markup of de_helpers.md
  [fig name]                          figure from <id>_figs.py
  ex: question                        worked example; '=' lines are its solution
  more: question                      the same, but for the unit's worked problems page
  bad: text                           common mistake
  ! expression                        a check: the build stops if it is false
  {{expression}} or {{expression|3}}  computed number, 3 = decimals
"""
import sys, os, re, json, math, importlib
here = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [here, os.path.join(here, '..', 'de')]
import de_helpers as H
CID = sys.argv[1]
META = dict(
    ca=dict(title='College Algebra', hub='college-algebra', al=['Algebra'], after='', before='pc:pre-calculus'),
    **{'is': dict(title='Introductory Statistics', hub='introductory-statistics', al=['Statistics', 'Stats'])},
    fm=dict(title='Fundamental Concepts of Math', hub='fundamental-concepts-of-math', al=['Fundamentals', 'Math for Liberal Arts']))[CID]
TITLE, HOME = META['title'], CID + ':' + META['hub']
H.pid = lambda x: x if ':' in x else CID + ':' + x
slug, inline, md, table, fc, examples = H.slug, H.inline, H.md, H.table, H.fc, H.examples
from numbers_ import ENV
try: FIG = importlib.import_module(CID + '_figs').FIG
except ModuleNotFoundError: FIG = {}
fails = []

def comp(s, where):
    def f(m):
        e, _, d = m.group(1).partition('|')
        try: v = eval(e, dict(ENV))
        except Exception as x: fails.append((where, e, str(x))); return '?'
        if isinstance(v, str): return v
        r = ('%.*f' % (int(d), v)) if d else ('%g' % v)
        if re.fullmatch(r'-0\.?0*', r): r = r[1:]
        return r.replace('-', '−')
    return re.sub(r'\{\{(.+?)\}\}', f, s)

def read(path):
    U = dict(f=[], g=[], c=[], fc=None, over='', thru='', guide=''); tops = []; cur = None; mode = None; ex = None
    for no, raw in enumerate(open(path, encoding='utf-8').read().split('\n'), 1):
        wh = '%s:%d' % (os.path.basename(path), no)
        l = comp(raw, wh)
        m = re.match(r'(over|thru|guide|fc|f|g|c|ex|more|bad|rel): ?(.*)$', l)
        if l.startswith('# '): U['t'], U['cov'] = [x.strip() for x in l[2:].split('|')]; continue
        if l.startswith('! '):
            try:
                if not eval(l[2:], dict(ENV)): fails.append((wh, l, 'false'))
            except Exception as x: fails.append((wh, l, str(x)))
            continue
        if l.startswith('@ '):
            p = [x.strip() for x in l[2:].split('|')]
            cur = dict(t=p[0], s=slug(p[0]), cov=p[1], al=[a.strip() for a in p[2].split(',')] if len(p) > 2 else [], body='', ex=[], more=[], bad=[], fc=None, rel=[])
            tops.append(cur); mode = 'body'; continue
        if m:
            k, v = m.groups()
            if k in ('over', 'thru', 'guide'): U[k] = v; mode = k
            elif k == 'fc':
                q = [x.strip() for x in v.split('||')]; assert len(q) == 2, wh
                if cur: cur['fc'] = q
                else: U['fc'] = q
                mode = None
            elif k == 'f': U['f'].append([x.strip() for x in v.split(' | ')]); assert len(U['f'][-1]) == 3, wh
            elif k == 'g': U['g'].append([x.strip() for x in v.split(' | ')]); assert len(U['g'][-1]) == 3, wh
            elif k == 'c': q, r = v.split('||'); a, s = r.rsplit(' | ', 1); U['c'].append((q.strip(), a.strip(), s.strip()))
            elif k in ('ex', 'more'): ex = (v, []); cur[k].append(ex); mode = 'ex'
            elif k == 'bad': cur['bad'].append(v); mode = None
            elif k == 'rel': cur['rel'] = [x.strip() for x in v.split(',')]
            continue
        if mode == 'ex' and l.startswith('='): ex[1].append(l[1:].strip()); continue
        fm = re.fullmatch(r'\[fig (\S+)\]', l.strip())
        if fm:
            if fm.group(1) not in FIG: fails.append((wh, 'no figure', fm.group(1))); continue
            l = '\n' + FIG[fm.group(1)] + '\n'
        if mode == 'body': cur['body'] += l + '\n'
        elif mode in ('over', 'thru', 'guide'): U[mode] += '\n' + l
        elif l.strip(): fails.append((wh, 'stray text', l[:60]))
    U['tops'] = tops; return U

units_ = []
for n in range(1, 30):
    p = os.path.join(here, '%s%02d.txt' % (CID, n))
    if os.path.exists(p): units_.append((n, read(p)))
words = lambda h: len(re.sub(r'<[^>]+>', ' ', h).split())
pages, units, deck, sheet, gloss, titles = {}, [], [], [], [], {HOME: TITLE}
uid = lambda n, t: '%s:%02d-%s' % (CID, n, slug(t))
bid = lambda t: CID + ':worked-examples-' + slug(t)
P = lambda s: s if ':' in s else CID + ':' + s
for n, U in units_:
    titles[uid(n, U['t'])] = '%02d - %s' % (n, U['t']); titles[bid(U['t'])] = 'Worked Examples - ' + U['t']
    for T in U['tops']: titles[P(T['s'])] = T['t']
def L(p, t=None):
    p = P(p)
    if p not in titles and p.startswith(CID + ':') and not p.startswith(HOME): fails.append(('link', p, 'missing'))
    return '<a class="cm-l" data-p="%s">%s</a>' % (p, t or titles.get(p, p))
def page(i, k, name, h, u=None, pos=None, al=None):
    assert i not in pages, i
    pages[i] = dict(id=i, c=CID, k=k, name=name, t=name, u=u, pos=pos, al=al or [], bk=None, h=h, w=words(h))
CODE = CID.upper()
btn = lambda n: '<div class="cm-meta"><button onclick="openPractice((secById(\'%s %d\') || {}).g, \'%s %d\')">Practice unit %d</button></div>' % (CODE, n, CODE, n, n)
home = L(HOME, TITLE)
for ui, (n, U) in enumerate(units_):
    t = U['t']; ids = [P(T['s']) for T in U['tops']]
    units.append(dict(n=n, id=uid(n, t), t='%02d - %s' % (n, t), topics=ids, bank=bid(t), opt=False))
    for k, T in enumerate(U['tops']):
        h = '<p class="cm-nav">%s topic %d of %d · unit %s%s%s · home %s</p>\n' % (t, k + 1, len(ids), L(uid(n, t)), (' · previous ' + L(ids[k - 1])) if k else '', (' · next ' + L(ids[k + 1])) if k + 1 < len(ids) else '', home)
        h += md(T['body']) + '\n<h2 id="worked-examples">Worked examples</h2>\n' + examples(T['ex'])
        h += '\n<h2 id="common-mistakes">Common mistakes</h2>\n<ul>' + ''.join('<li>%s</li>' % inline(x) for x in T['bad']) + '</ul>'
        h += '\n<h2 id="related">Related</h2>\n<p>' + ' · '.join(L(r) for r in dict.fromkeys(T['rel'] + ([ids[k - 1]] if k else []) + ([ids[k + 1]] if k + 1 < len(ids) else []) + [uid(n, t)])) + '</p>\n' + btn(n)
        if not T['fc'] or len(T['bad']) < 2 or len(T['ex']) < 3 or not T['more']: fails.append((CID, n, T['t'], 'thin: fc/bad/ex/more'))
        h += '\n<h2 id="flashcard">Flashcard</h2>\n' + fc(*T['fc'])
        page(ids[k], 'topic', T['t'], h, n, k + 1, T['al']); deck.append((n, *T['fc'], ids[k]))
    pv, nx = (units_[ui - 1] if ui else None), (units_[ui + 1] if ui + 1 < len(units_) else None)
    h = '<p class="cm-nav">Unit %d%s%s · home %s</p>\n<p>%s</p>' % (n, (' · previous ' + L(uid(pv[0], pv[1]['t']))) if pv else '', (' · next ' + L(uid(nx[0], nx[1]['t']))) if nx else '', home, inline(U['over'].strip()))
    h += '\n<h2 id="topics">Topics</h2>\n' + table(['#', 'Topic', 'Covers'], [(k + 1, L(ids[k]), T['cov']) for k, T in enumerate(U['tops'])])
    h += '\n<h2 id="the-through-line">The through-line</h2>\n' + md(U['thru'])
    h += '\n<h2 id="key-formulas">Key formulas</h2>\n' + '\n'.join('<p><b>%s</b></p>' % inline(f) for f, *_ in U['f'][:6])
    h += '\n<h2 id="worked-problems">Worked problems</h2>\n<p>%s holds the solved set for this unit.</p>' % L(bid(t))
    h += '\n<h2 id="deep-unit">How to use this unit</h2>\n' + md(U['guide']) + '\n' + btn(n) + '\n<h2 id="flashcard">Flashcard</h2>\n' + fc(*U['fc'])
    page(uid(n, t), 'unit', '%02d - %s' % (n, t), h, n, None, ['%s Unit %d' % (TITLE, n)])
    deck.append((n, *U['fc'], uid(n, t)))
    deck += [(n, q, a, P(s)) for q, a, s in U['c']]; sheet += [(n, t, *x) for x in U['f']]; gloss += U['g']
    h = '<p class="cm-nav">Unit %s%s%s · home %s</p>\n<p>Solved problems for this unit, written the way they should look on paper. The theory is in the topic pages.</p>' % (L(uid(n, t)), (' · previous ' + L(bid(pv[1]['t']))) if pv else '', (' · next ' + L(bid(nx[1]['t']))) if nx else '', home)
    k0 = 1
    for T in U['tops']:
        h += '\n<h2 id="%s">%s</h2>\n' % (T['s'], L(T['s'])) + examples(T['more'], k0); k0 += len(T['more'])
    page(bid(t), 'bank', 'Worked Examples - ' + t, h, n, None, [t + ' Practice'])
R = lambda s: '%s:%s-%s' % (CID, META['hub'], s); refs = []
def ref(s, name, h, al): titles[R(s)] = name; page(R(s), 'ref', name, h, al=al); refs.append(R(s))
h = '<p>Every flashcard in the course on one page, in course order. Click one to see its answer. Home: %s</p>' % home
for n, U in units_:
    h += '\n<h2 id="unit-%d-%s">Unit %d · %s</h2>' % (n, slug(U['t']), n, U['t'])
    for c in deck:
        if c[0] == n: h += '\n' + fc(c[1], c[2]) + '\n<p><i>From %s</i></p>' % L(c[3])
ref('flashcard-deck', TITLE + ' Flashcard Deck', h, [TITLE + ' Flashcards'])
h = '<p>Every formula in the course, in unit order. Each row links to the page that develops it. Home: %s</p>' % home
for n, U in units_:
    h += '\n<h2 id="unit-%d-%s">Unit %d · %s</h2>\n<div class="cm-tw"><table><thead><tr><th>Formula</th><th>Meaning</th></tr></thead><tbody>' % (n, slug(U['t']), n, U['t']) + ''.join('<tr><td><b>%s</b></td><td>%s · %s</td></tr>' % (inline(f), inline(m), L(tp)) for a, _, f, m, tp in sheet if a == n) + '</tbody></table></div>'
ref('formula-sheet', TITLE + ' Formula Sheet', h, [TITLE + ' Formulas'])
h = '<p>Every term defined in the course, in alphabetical order. Home: %s</p>' % home; cur = None
for term, d, tp in sorted(gloss, key=lambda g: re.sub(r'[^a-z]', '', g[0].lower())):
    c = re.sub(r'[^A-Za-z]', '', term)[0].upper()
    if c != cur: h += '\n<h2 id="%s">%s</h2>' % (c.lower(), c); cur = c
    h += '\n<p><b>%s</b> · %s · %s</p>' % (inline(term), inline(d), L(tp))
ref('glossary', TITLE + ' Glossary', h, [TITLE + ' Terms'])
hub = open(os.path.join(here, CID + '_hub.txt'), encoding='utf-8').read()
intro, rest = hub.split('\n---\n')
h = '<p class="cm-nav">Course home</p>\n' + md(intro) + '\n<h2 id="units">Units</h2>\n' + table(['Unit', 'Page', 'Covers'], [(n, L(uid(n, U['t'])), U['cov']) for n, U in units_]) + '\n' + md(rest)
h += '\n<h2 id="reference">Reference pages</h2>\n<p>' + ' · '.join(L(r) for r in refs) + '</p>'
page(HOME, 'hub', TITLE, h, al=META['al'])
# every internal link must lead somewhere
for p in pages.values():
    for q in re.findall(r'data-p="([^"]+)"', p['h']):
        if q.startswith(CID + ':') and q not in pages: fails.append((p['id'], 'dead link', q))
    if re.search(r'\{\{|\}\}|\*\*|\^\{|_\{', re.sub(r'<[^>]+>', '', p['h'])): fails.append((p['id'], 'markup left', re.search(r'.{20}(\{\{|\}\}|\*\*|\^\{|_\{).{20}', re.sub(r'<[^>]+>', '', p['h']))))
if fails: print('\n'.join(map(str, fails))); sys.exit('%d problems' % len(fails))
json.dump(dict(course=dict(id=CID, title=TITLE, code='Euler course notes', hub=HOME, units=units, refs=refs, notes=[], sym=[]), pages=pages), open(os.path.join(here, CID + '.json'), 'w', encoding='utf-8'), ensure_ascii=False)
print(TITLE, len(units), 'units', sum(len(u['topics']) for u in units), 'topics', len(pages), 'pages', sum(p['w'] for p in pages.values()), 'words', len(deck), 'cards', len(sheet), 'formulas', len(gloss), 'terms', sum(len(T['ex']) + len(T['more']) for _, U in units_ for T in U['tops']), 'examples')
