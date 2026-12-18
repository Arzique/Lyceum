"""General Chemistry course for Kekulé.

Written from the standard two-semester general chemistry curriculum (the
topics every university course and the ACS General Chemistry exam cover), in
our own words, with original figures and randomized problems.

usage (from this folder):  python3 build_gc.py
then (from the repo root):  python3 tools/set_kek_course.py content/kekule/courses/gc/gc.json
"""
import importlib, json, pathlib, sys
here = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent)); sys.path.insert(0, str(here))
from common import Bank, ex_reset

MODS = ['c%02d' % i for i in range(19)]
B = Bank('gc')
CH, LESSONS, CARDS, RANK, DRILLS = [], {}, [], [], {}
words = {}
for name in MODS:
    if not (here / (name + '.py')).exists(): continue
    m = importlib.import_module(name)
    c = m.CH; n = c['n']
    CH.append(c)
    ex_reset()
    html = m.lesson()
    LESSONS[n] = html
    for q, a in m.CARDS: CARDS.append([n, q, a])
    m.bank(B, n)
    RANK += getattr(m, 'RANK', [])
    for k, items in getattr(m, 'DRILLS', {}).items(): DRILLS.setdefault(k, []).extend(items)

import drills_gc, ref_gc
act = {'rank': RANK, 'drills': {k: dict(drills_gc.DECKS[k], items=v) for k, v in DRILLS.items() if k in drills_gc.DECKS}}
acts = [
    ['daily', 'Daily challenge', 'Ten mixed questions, the same set for everyone today. Compare scores with friends.', '#fbbf24'],
    ['hard', 'Challenge mode', 'Harder, multi-step problems: limiting reagents with yields, ICE tables, buffers after added base, Nernst cells and more.', '#f43f5e'],
    ['rush', 'Problem Rush', 'Ninety seconds, three lives: quick calculations and concept checks for a high score.', '#fb7185'],
] + [[k, drills_gc.DECKS[k]['title'], drills_gc.DECKS[k]['desc'], drills_gc.DECKS[k]['color']] for k in drills_gc.ORDER if k in DRILLS] + [
    ['rank', 'Rank it', 'Put four things in order: atomic radius, ionization energy, boiling point, acid strength, entropy and more.', '#a78bfa'],
    ['match', 'Match-up', 'Pair terms, laws and constants with what they mean, against the clock.', '#f97316'],
    ['review', 'Review my mistakes', 'Questions you missed in practice, exams and games come back until you get them right.', '#94a3b8']]
CH.sort(key=lambda c: c['n'])
hard_ch = sorted({t['ch'] for t in B.types if t.get('lv')})
rush_ids = [t['id'] for t in B.types if t.get('rush')]
for t in B.types: t.pop('rush', None)
meta = {'id': 'gc', 'name': 'General Chemistry',
        'hero': 'General Chemistry: full chapter notes with figures, thousands of worked problems with explanations, a practice exam, drills, games and flashcards.',
        'exam': 'Toolbox and Chapters 1 to %d' % (len(CH) - 1),
        'hard': 'Challenge questions cover chapters ' + ', '.join(str(c) for c in hard_ch if c) + '.',
        'search': 'molarity, Hess, Nernst',
        'acts': 'Daily challenge, Problem Rush, balance it, name it, electron configurations, oxidation numbers, rank it, match-up.',
        'rush': {'title': 'Problem Rush', 'label': 'Quick calculations', 'ids': rush_ids},
        'tapKinds': [['all', 'Mixed']],
        'rankKinds': [['all', 'Mixed']] + [[k, l] for k, l in ref_gc.RANK_KINDS if any(r['k'] == k for r in RANK)]}
qn = sum(len(t['qs']) for t in B.types)
out = {'id': 'gc', 'meta': meta, 'CH': CH, 'LESSONS': {str(k): v for k, v in LESSONS.items()}, 'CARDS': CARDS,
       'REF': ref_gc.REF, 'types': B.types, 'mols': {}, 'act': act, 'acts': acts,
       'stats': ['%d chapters + toolbox' % (len(CH) - 1), '%d question types' % len(B.types), '{:,} questions'.format(qn), 'Practice exam']}
(here / 'gc.json').write_text(json.dumps(out, ensure_ascii=False))
bad = B.check()
print('chapters', len(CH), 'types', len(B.types), 'questions', qn, 'cards', len(CARDS), 'rank', len(RANK), 'drills', {k: len(v) for k, v in DRILLS.items()})
for c in CH:
    import re
    t = LESSONS[c['n']]
    w = len(re.sub(r'<[^>]+>', ' ', re.sub(r'<svg.*?</svg>', ' ', t, flags=re.S)).split())
    print('  %2d %-28s %5d words %d figs %d types %d cards' % (c['n'], c['short'], w, t.count('<svg'), sum(1 for x in B.types if x['ch'] == c['n']), sum(1 for x in CARDS if x[0] == c['n'])))
if bad: print('BAD', len(bad)); [print(' ', b) for b in bad[:20]]
