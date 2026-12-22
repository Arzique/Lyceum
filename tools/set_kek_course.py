"""Insert a Kekulé course (General Chemistry, Organic Chemistry II, Inorganic
Chemistry) into apps/chemmaster/base.html.

usage: python3 tools/set_kek_course.py content/kekule/courses/gc/gc.json

The JSON holds {id, meta, CH, LESSONS, CARDS, REF, types, mols, act, acts, stats}.
It is written as <script type="application/json" id="kc-<id>"> plus a small
id="kcs-<id>" block with the course-picker stats, just before the
<script id="kek-courses"> module, replacing any earlier copy."""
import json, pathlib, re, sys
root = pathlib.Path(__file__).resolve().parent.parent
base = root / 'apps/chemmaster/base.html'
d = json.loads(pathlib.Path(sys.argv[1]).read_text())
cid = d['id']
dump = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
s = base.read_text()
s = re.sub(r'<script type="application/json" id="kcs?-%s">.*?</script>\n' % cid, '', s, flags=re.S)
block = '<script type="application/json" id="kc-%s">%s</script>\n<script type="application/json" id="kcs-%s">%s</script>\n' % (cid, dump({k: v for k, v in d.items() if k != 'stats'}), cid, dump(d['stats']))
i = s.index('<script id="kek-courses">')
s = s[:i] + block + s[i:]
base.write_text(s)
print(cid, 'course:', len(d['CH']), 'chapters,', len(d['types']), 'types,', sum(len(t['qs']) for t in d['types']), 'questions,', len(d['CARDS']), 'cards,', len(d['mols']), 'drawings')
