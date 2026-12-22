"""Put a long-form chapter body into a Newton or Varignon topic.

usage: python tools/set_body.py <app folder: physicsmaster|staticsmaster> <topic id> <html file>

The html file is the chapter text (content/<subject>/<topic>.html). It goes into
the topic's `body:` field (a template literal), replacing the old one if there is one.
"""
import re, sys, os
app, tid, src = sys.argv[1:4]
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
path = os.path.join(root, 'apps', app, 'base.html')
html = open(src, encoding='utf-8').read().strip()
assert '`' not in html and '${' not in html, 'html has a backtick or ${'
s = open(path, encoding='utf-8').read()
pat = re.compile(r"(\{\s*id: '%s',)(\s*body: `.*?`,)?" % re.escape(tid), re.S)
ms = [m for m in pat.finditer(s) if re.match(r"\s*(kind: '[a-z]+',\s*)?ch:", s[m.end():])]  # topics only (solver entries share some ids)
assert ms, 'topic not found'
# a topic can be defined twice (the later definition is the one the app uses): the body goes on the last one only
for k in range(len(ms) - 1, -1, -1):
    m = ms[k]
    new = m.group(1) + ("\n      body: `" + html + "`," if k == len(ms) - 1 else "")
    s = s[:m.start()] + new + s[m.end():]
open(path, 'w', encoding='utf-8').write(s)
print('ok', tid, len(html), 'chars')
