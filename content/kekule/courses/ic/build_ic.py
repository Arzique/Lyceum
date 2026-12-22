"""Inorganic Chemistry course for Kekulé.

Topic coverage follows an upper-level inorganic course and the topic list of
the ACS inorganic final-exam study guide; every explanation, figure and
problem here is written from scratch in our own words.

usage (from this folder):  python3 build_ic.py
then (from the repo root):  python3 tools/set_kek_course.py content/kekule/courses/ic/ic.json
"""
import importlib, json, pathlib, re, sys
here = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent)); sys.path.insert(0, str(here))
from common import Bank, ex_reset

MODS = ['c%02d' % i for i in range(12)]
B = Bank('ic')
CH, LESSONS, CARDS, RANK, DRILLS = [], {}, [], [], {}
for name in MODS:
    if not (here / (name + '.py')).exists(): continue
    m = importlib.import_module(name)
    c = m.CH; n = c['n']
    CH.append(c)
    ex_reset()
    LESSONS[n] = m.lesson()
    for q, a in m.CARDS: CARDS.append([n, q, a])
    m.bank(B, n)
    RANK += getattr(m, 'RANK', [])
    for k, items in getattr(m, 'DRILLS', {}).items(): DRILLS.setdefault(k, []).extend(items)

import ref_ic
act = {'rank': RANK, 'drills': {k: dict(ref_ic.DECKS[k], items=v) for k, v in DRILLS.items() if k in ref_ic.DECKS}}
acts = [
    ['daily', 'Daily challenge', 'Ten mixed questions, the same set for everyone today. Compare scores with friends.', '#fbbf24'],
    ['hard', 'Challenge mode', 'Harder problems: Born–Haber cycles, Latimer and Frost diagrams, reducible representations, Tanabe–Sugano fits.', '#f43f5e'],
    ['rush', 'Problem Rush', 'Ninety seconds, three lives: point groups, d counts, bond orders and oxidation states at speed.', '#fb7185'],
] + [[k, ref_ic.DECKS[k]['title'], ref_ic.DECKS[k]['desc'], ref_ic.DECKS[k]['color']] for k in ref_ic.ORDER if k in DRILLS] + [
    ['rank', 'Rank it', 'Put four things in order: ionization energy, lattice enthalpy, acid strength, Δ_{o}, reduction potential and more.', '#a78bfa'],
    ['match', 'Match-up', 'Pair terms, techniques and symbols with what they mean, against the clock.', '#f97316'],
    ['review', 'Review my mistakes', 'Questions you missed in practice, exams and games come back until you get them right.', '#94a3b8']]
CH.sort(key=lambda c: c['n'])
hard_ch = sorted({t['ch'] for t in B.types if t.get('lv')})
rush_ids = [t['id'] for t in B.types if t.get('rush')]
for t in B.types: t.pop('rush', None)
meta = {'id': 'ic', 'name': 'Inorganic Chemistry',
        'hero': 'Inorganic Chemistry: atomic structure, molecular orbitals, solids, acids and bases, redox, symmetry, coordination chemistry, ligand field theory and the spectroscopic methods, with full chapter notes, thousands of problems, activities and flashcards.',
        'exam': 'Chapters 0 to %d' % (len(CH) - 1),
        'hard': 'Challenge questions cover chapters ' + ', '.join(str(c) for c in hard_ch) + '.',
        'search': 'point group, Latimer, Jahn–Teller',
        'acts': 'Daily challenge, Problem Rush, d-electron count, unpaired electrons, bond order sprint, rank it, match-up.',
        'rush': {'title': 'Problem Rush', 'label': 'Fast inorganic facts', 'ids': rush_ids},
        'tapKinds': [['all', 'Mixed']],
        'rankKinds': [['all', 'Mixed']] + [[k, l] for k, l in ref_ic.RANK_KINDS if any(r['k'] == k for r in RANK)]}
qn = sum(len(t['qs']) for t in B.types)
out = {'id': 'ic', 'meta': meta, 'CH': CH, 'LESSONS': {str(k): v for k, v in LESSONS.items()}, 'CARDS': CARDS,
       'REF': ref_ic.REF, 'types': B.types, 'mols': {}, 'act': act, 'acts': acts,
       'stats': ['%d chapters' % len(CH), '%d question types' % len(B.types), '{:,} questions'.format(qn), 'Practice exam']}
(here / 'ic.json').write_text(json.dumps(out, ensure_ascii=False))
bad = B.check()
print('chapters', len(CH), 'types', len(B.types), 'questions', qn, 'cards', len(CARDS), 'rank', len(RANK), 'drills', {k: len(v) for k, v in DRILLS.items()})
for c in CH:
    t = LESSONS[c['n']]
    w = len(re.sub(r'<[^>]+>', ' ', re.sub(r'<svg.*?</svg>', ' ', t, flags=re.S)).split())
    print('  %2d %-30s %5d words %d figs %d types %4d qs %d cards' % (c['n'], c['short'], w, t.count('<svg'),
          sum(1 for x in B.types if x['ch'] == c['n']), sum(len(x['qs']) for x in B.types if x['ch'] == c['n']), sum(1 for x in CARDS if x[0] == c['n'])))
if bad: print('BAD', len(bad)); [print(' ', b) for b in bad[:20]]
