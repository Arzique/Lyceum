# Builds de.json: the whole Differential Equations course for Euler's Library (course id 'de').
# Run from this folder:  python3 build_de.py   then   python3 ../../../tools/set_course.py de.json
import json, re, importlib, os, sys
from de_helpers import md, inline, table, examples, fc, slug
from course import UNITS, PLAN

HOME = 'de:differential-equations'
TITLE = 'Differential Equations'
def uid(n, t): return 'de:%02d-%s' % (n, slug(t))
def bid(t): return 'de:worked-examples-' + slug(t)
def link(p, t=None, PG=None): return '<a class="cm-l" data-p="%s">%s</a>' % (p, t or PG[p]['t'])
words = lambda h: len(re.sub(r'<[^>]+>', ' ', h).split())

pages, units, deck, sheet, gloss = {}, [], [], [], []
mods = {}
for n, t, *_ in UNITS:
    f = 'u%02d.py' % n
    if os.path.exists(f):
        mods[n] = importlib.import_module('u%02d' % n)

def page(i, k, name, h, u=None, pos=None, al=None, bk=None):
    pages[i] = dict(id=i, c='de', k=k, name=name, t=name, u=u, pos=pos, al=al or [], bk=bk, h=h, w=words(h))

titles = {}
for n, t, sec, cov, tops, *opt in UNITS:
    titles[uid(n, t)] = '%02d - %s' % (n, t)
    for s, tt, *_ in tops: titles['de:' + s] = tt
    titles[bid(t)] = 'Worked Examples - ' + t
L = lambda p, t=None: '<a class="cm-l" data-p="%s">%s</a>' % (p, t or titles.get(p, p))

allu = [u for u in UNITS]
for ui, (n, t, sec, cov, tops, *opt) in enumerate(UNITS):
    opt = bool(opt and opt[0])
    M = mods.get(n)
    if not M: continue
    U, T = M.U, M.T
    ids = ['de:' + s for s, *_ in tops]
    units.append(dict(n=n, id=uid(n, t), t='%02d - %s' % (n, t), topics=ids, bank=bid(t), opt=opt))
    # ---- topic pages ----
    for k, (s, tt, ts, tc, al) in enumerate(tops):
        D = T[s]
        nav = '<p class="cm-nav">%s topic %d of %d · unit %s%s%s · home %s</p>' % (t, k + 1, len(tops), L(uid(n, t)),
              (' · previous ' + L(ids[k - 1])) if k else '', (' · next ' + L(ids[k + 1])) if k + 1 < len(ids) else '', L(HOME, TITLE))
        h = nav + '\n' + md(D['body'])
        h += '\n<h2 id="worked-examples">Worked examples</h2>\n' + examples(D['ex'])
        h += '\n<h2 id="common-mistakes">Common mistakes</h2>\n<ul>' + ''.join('<li>%s</li>' % inline(x) for x in D['mistakes']) + '</ul>'
        rel = D.get('related', []) + [uid(n, t)]
        h += '\n<h2 id="related">Related</h2>\n<p>' + ' · '.join(L(r if ':' in r else 'de:' + r) for r in rel) + '</p>'
        h += '\n<div class="cm-meta"><button onclick="openPractice((secById(\'DE %d\') || {}).g, \'DE %d\')">Practice unit %d</button></div>' % (n, n, n)
        h += '\n<h2 id="flashcard">Flashcard</h2>\n' + fc(*D['fc'])
        page('de:' + s, 'topic', tt, h, n, k + 1, al, 'Lebl §' + ts)
        deck.append((n, D['fc'][0], D['fc'][1], 'de:' + s))
    # ---- unit page ----
    prev = uid(*UNITS[ui - 1][:2]) if ui else None
    nxt = uid(*UNITS[ui + 1][:2]) if ui + 1 < len(UNITS) else None
    nav = '<p class="cm-nav">%s %d%s%s · home %s</p>' % ('Optional unit' if opt else 'Unit', n, (' · previous ' + L(prev)) if prev else '', (' · next ' + L(nxt)) if nxt else '', L(HOME, TITLE))
    h = nav + '\n<p>%s</p>' % inline(U['overview'])
    h += '\n<h2 id="topics">Topics</h2>\n' + table(['#', 'Topic', 'Lebl', 'Covers'], [(k + 1, L('de:' + s), ts, tc) for k, (s, tt, ts, tc, al) in enumerate(tops)])
    h += '\n<h2 id="the-through-line">The through-line</h2>\n' + md(U['through'])
    h += '\n<h2 id="key-formulas">Key formulas</h2>\n' + '\n'.join('<p><b>%s</b></p>' % inline(f) for f, m, tp in U['formulas'][:6])
    h += '\n<h2 id="worked-problems">Worked problems</h2>\n<p>%s holds the solved set for this unit.</p>' % L(bid(t))
    h += '\n<h2 id="deep-unit">How to use this unit</h2>\n' + md(U['guide'])
    h += '\n<div class="cm-meta"><button onclick="openPractice((secById(\'DE %d\') || {}).g, \'DE %d\')">Practice unit %d</button></div>' % (n, n, n)
    h += '\n<h2 id="flashcard">Flashcard</h2>\n' + fc(*U['fc'])
    page(uid(n, t), 'unit', '%02d - %s' % (n, t), h, n, None, ['Differential Equations Unit %d' % n], 'Lebl §' + sec.replace(' to ', ' to §'))
    deck.append((n, U['fc'][0], U['fc'][1], uid(n, t)))
    for q, a, tp in U.get('deck', []): deck.append((n, q, a, tp if ':' in tp else 'de:' + tp))
    for f, m, tp in U['formulas']: sheet.append((n, t, f, m, tp))
    for term, d, tp in U['glossary']: gloss.append((term, d, tp if ':' in tp else 'de:' + tp))
    # ---- bank page ----
    bprev = bid(UNITS[ui - 1][1]) if ui else None
    bnext = bid(UNITS[ui + 1][1]) if ui + 1 < len(UNITS) else None
    h = '<p class="cm-nav">Unit %s%s%s · home %s</p>' % (L(uid(n, t)), (' · previous ' + L(bprev)) if bprev and (n - 1) in mods else '', (' · next ' + L(bnext)) if bnext and (n + 1) in mods else '', L(HOME, TITLE))
    h += '\n<p>Solved problems for this unit, written the way they should appear on paper. Work only, short fragment notes. Theory is in the topic pages.</p>'
    k0 = 1
    for tp, head, items in U['bank']:
        tid = 'de:' + tp
        h += '\n<h2 id="%s">%s · %s</h2>\n' % (slug(head + ' ' + tp), inline(head), L(tid)) + examples(items, k0)
        k0 += len(items)
    page(bid(t), 'bank', 'Worked Examples - ' + t, h, n, None, [t + ' Practice'], 'Lebl §' + sec.replace(' to ', ' to §'))

# ---- reference pages ----
refs = []
R = lambda s: 'de:differential-equations-' + s
# flashcard deck
h = '<p>Every flashcard in the course collected on one page. Click a callout to reveal. Home: %s</p>\n<p>Cards are grouped by unit and appear in course order. Each names the page it came from, so a miss goes straight to the explanation.</p>' % L(HOME, TITLE)
for n, t, *_ in UNITS:
    cs = [c for c in deck if c[0] == n]
    if not cs: continue
    h += '\n<h2 id="unit-%d-%s">Unit %d · %s</h2>' % (n, slug(t), n, t)
    for _, q, a, tp in cs:
        h += '\n' + fc(q, a) + '\n<p><i>From %s</i></p>' % L(tp)
page(R('flashcard-deck'), 'ref', 'Differential Equations Flashcard Deck', h, al=['Differential Equations Flashcards', 'Diff Eq Review Deck']); refs.append(R('flashcard-deck'))
# formula sheet
h = '<p>Every formula in the course, in unit order, each row linking to where it is developed. The transform table is separate, at %s, and the method chooser at %s. Home: %s</p>' % (L(R('laplace-transform-table'), 'Laplace Transform Table'), L(R('choosing-a-method'), 'Choosing a Solution Method'), L(HOME, TITLE))
for n, t, *_ in UNITS:
    rows = [r for r in sheet if r[0] == n]
    if not rows: continue
    h += '\n<h2 id="unit-%d-%s">Unit %d · %s</h2>\n' % (n, slug(t), n, t[0] + t[1:].lower())
    h += '<div class="cm-tw"><table><thead><tr><th>Formula</th><th>Meaning</th></tr></thead><tbody>' + ''.join('<tr><td><b>%s</b></td><td>%s · %s</td></tr>' % (inline(f), inline(m), L(tp if ':' in tp else 'de:' + tp)) for _, _, f, m, tp in rows) + '</tbody></table></div>'
page(R('formula-sheet'), 'ref', 'Differential Equations Formula Sheet', h, al=['Differential Equations Formulas', 'Diff Eq Formulas']); refs.append(R('formula-sheet'))
# glossary
h = '<p>Every term defined in the course, alphabetical, with a link to where it is developed. Home: %s</p>' % L(HOME, TITLE)
cur = None
for term, d, tp in sorted(gloss, key=lambda g: re.sub(r'[^a-z]', '', g[0].lower())):
    c = re.sub(r'[^A-Za-z]', '', term)[0].upper()
    if c != cur:
        h += '\n<h2 id="%s">%s</h2>' % (c.lower(), c); cur = c
    h += '\n<p><b>%s</b> · %s · %s</p>' % (inline(term), inline(d), L(tp))
page(R('glossary'), 'ref', 'Differential Equations Glossary', h, al=['Differential Equations Terms']); refs.append(R('glossary'))
import extra
for pid_, name, al, body in extra.PAGES(L, HOME, TITLE):
    page(pid_, 'ref', name, body, al=al); refs.append(pid_)
# ---- hub ----
import hub
page(HOME, 'hub', TITLE, hub.html(L, units, UNITS, refs, titles), al=['Diff Eq', 'ODEs', 'Diffy Qs'])
course = dict(id='de', title=TITLE, code='Lebl, Notes on Diffy Qs', hub=HOME, units=units, refs=refs, notes=[], sym=[])
json.dump(dict(course=course, pages=pages), open('de.json', 'w', encoding='utf-8'), ensure_ascii=False)
print(len(pages), 'pages,', sum(p['w'] for p in pages.values()), 'words;', len(deck), 'cards,', len(sheet), 'formulas,', len(gloss), 'terms')
