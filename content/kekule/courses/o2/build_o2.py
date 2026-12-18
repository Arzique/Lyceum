"""Organic Chemistry II course for Kekulé.

Topic coverage follows the second half of a full-year organic course (the
ACS Organic Chemistry practice handout, chapters 11 to 15, was used only as a
checklist of topics). Notes, figures and every problem are original; molecule
drawings come from RDKit (mol.py) and products are computed by rx.py.

usage (from this folder):  python3 build_o2.py
then (from the repo root):  python3 tools/set_kek_course.py content/kekule/courses/o2/o2.json
"""
import importlib, json, pathlib, sys, re
here = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent)); sys.path.insert(0, str(here))
from common import Bank, ex_reset
from mol import MOLS

MODS = ['c%02d' % i for i in range(11)]
B = Bank('o2')
CH, LESSONS, CARDS, ACT = [], {}, [], {'rank': [], 'tap': [], 'names': [], 'synth': [], 'drills': {}}
DRILLS = {}
for name in MODS:
    if not (here / (name + '.py')).exists(): continue
    m = importlib.import_module(name)
    c = m.CH; n = c['n']
    CH.append(c)
    ex_reset()
    LESSONS[n] = m.lesson()
    for q, a in m.CARDS: CARDS.append([n, q, a])
    m.bank(B, n)
    for k in ('rank', 'tap', 'names', 'synth'): ACT[k] += getattr(m, 'NAMES_ACT' if k == 'names' else k.upper(), [])
    for k, items in getattr(m, 'DRILLS', {}).items(): DRILLS.setdefault(k, []).extend(items)

import ref_o2
ACT['drills'] = {k: dict(ref_o2.DECKS[k], items=v) for k, v in DRILLS.items() if k in ref_o2.DECKS}
acts = [
    ['daily', 'Daily challenge', 'Ten mixed questions, the same set for everyone today. Compare scores with friends.', '#fbbf24'],
    ['hard', 'Challenge mode', 'Harder, multi-step questions: synthesis sequences, crossed aldols and Claisens, directing effects with two groups, Diels–Alder stereochemistry.', '#f43f5e'],
    ['rush', 'Reaction Rush', 'Ninety seconds, three lives: predict products as fast as you can for a high score.', '#fb7185']]
if ACT['synth']: acts.append(['synth', 'Synthesis puzzles', 'Get from the starting material to the target in two to four steps by choosing each reagent.', '#2dd4bf'])
if ACT['tap']: acts.append(['tap', 'Tap the atoms', 'Tap where the electrophile goes, the most acidic α-H, the electrophilic carbon or the most basic nitrogen.', '#38bdf8'])
if ACT['names']: acts.append(['names', 'Name it', 'Type the IUPAC name of the structure shown: aromatics, aldehydes, ketones, acids, derivatives and amines.', '#34d399'])
acts += [[k, ref_o2.DECKS[k]['title'], ref_o2.DECKS[k]['desc'], ref_o2.DECKS[k]['color']] for k in ref_o2.ORDER if k in DRILLS]
acts += [['rank', 'Rank it', 'Put four structures in order: aromatic reactivity, acidity, basicity, acyl reactivity, λ<sub>max</sub> and more.', '#a78bfa'],
    ['match', 'Match-up', 'Pair reagents and named reactions with what they do, against the clock.', '#f97316'],
    ['review', 'Review my mistakes', 'Questions you missed in practice, exams and games come back until you get them right.', '#94a3b8']]
for k in ('rank', 'tap', 'names', 'synth'):
    if not ACT[k]: ACT.pop(k)
CH.sort(key=lambda c: c['n'])
hard_ch = sorted({t['ch'] for t in B.types if t.get('lv')})
rush_ids = [t['id'] for t in B.types if t.get('rush')]
for t in B.types: t.pop('rush', None)
meta = {'id': 'o2', 'name': 'Organic Chemistry II',
        'hero': 'Organic Chemistry II: conjugation, aromaticity, aromatic substitution, carbonyl chemistry, enolates, amines and synthesis, with drawn structures, chapter notes, a practice exam, activities and flashcards.',
        'exam': 'Review and Chapters 1 to %d' % (len(CH) - 1),
        'hard': 'Challenge questions cover chapters ' + ', '.join(str(c) for c in hard_ch if c) + '.',
        'search': 'Diels–Alder, aldol, Hückel',
        'acts': 'Daily challenge, Reaction Rush, synthesis puzzles, tap the atoms, name it, rank it, match-up.',
        'rush': {'title': 'Reaction Rush', 'label': 'Reactions (chapters 1 to 9)', 'ids': rush_ids},
        'tapKinds': [['all', 'Mixed']] + [[k, l] for k, l in ref_o2.TAP_KINDS if any(r['k'] == k for r in ACT.get('tap', []))],
        'rankKinds': [['all', 'Mixed']] + [[k, l] for k, l in ref_o2.RANK_KINDS if any(r['k'] == k for r in ACT.get('rank', []))]}
used = set()
def scan(o):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == 'm' and isinstance(v, str): used.add(v)
            elif k == 'm' and isinstance(v, list): used.update(v)
            elif k == 'path': used.update(v)
            elif k == 'got': used.update(v)
            else: scan(v)
    elif isinstance(o, list):
        for v in o: scan(v)
scan(B.types); scan(ACT)
mols = {k: v for k, v in MOLS.items() if k in used}
qn = sum(len(t['qs']) for t in B.types)
out = {'id': 'o2', 'meta': meta, 'CH': CH, 'LESSONS': {str(k): v for k, v in LESSONS.items()}, 'CARDS': CARDS,
       'REF': ref_o2.REF, 'types': B.types, 'mols': mols, 'act': ACT, 'acts': acts,
       'stats': ['%d chapters + review' % (len(CH) - 1), '%d question types' % len(B.types), '{:,} questions'.format(qn), 'Practice exam']}
(here / 'o2.json').write_text(json.dumps(out, ensure_ascii=False))
bad = B.check()
print('chapters', len(CH), 'types', len(B.types), 'questions', qn, 'cards', len(CARDS), 'mols', len(mols), {k: len(v) for k, v in ACT.items() if k != 'drills'}, {k: len(v) for k, v in DRILLS.items()})
for c in CH:
    t = LESSONS[c['n']]
    w = len(re.sub(r'<[^>]+>', ' ', re.sub(r'<svg.*?</svg>', ' ', t, flags=re.S)).split())
    print('  %2d %-28s %5d words %d figs %d types %d qs %d cards' % (c['n'], c['short'], w, len(re.findall(r'<figure', t)), sum(1 for x in B.types if x['ch'] == c['n']), sum(len(x['qs']) for x in B.types if x['ch'] == c['n']), sum(1 for x in CARDS if x[0] == c['n'])))
if bad: print('BAD', len(bad)); [print(' ', b) for b in bad[:20]]
