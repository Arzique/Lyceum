"""Add or replace a whole course in Euler's Library (LIB in apps/calcmaster/base.html).

usage: python tools/set_course.py <json file>

The json file holds {"course": {id, title, code, hub, units, refs, notes, sym}, "pages": {page id: page}}.
Every existing page of that course is removed first, so running it again replaces the course.
"""
import json, sys, os
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
path = os.path.join(root, 'apps', 'calcmaster', 'base.html')
add = json.load(open(sys.argv[1], encoding='utf-8'))
lines = open(path, encoding='utf-8').read().split('\n')
i = next(k for k, l in enumerate(lines) if l.startswith('const LIB = '))
pre = 'const LIB = '
d = json.loads(lines[i][len(pre):].rstrip(';'))
cid = add['course']['id']
d['pages'] = {k: v for k, v in d['pages'].items() if v.get('c') != cid}
d['pages'].update(add['pages'])
courses = dict(d['courses']); courses[cid] = add['course']
# keep Symbols & Notation last
d['courses'] = {k: courses[k] for k in [k for k in courses if k != 'sy'] + (['sy'] if 'sy' in courses else [])}
lines[i] = pre + json.dumps(d, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + ';'
open(path, 'w', encoding='utf-8').write('\n'.join(lines))
print('ok', cid, len(add['pages']), 'pages')
