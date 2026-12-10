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
m = re.search(r"(\{\s*id: '%s',)(\s*body: `.*?`,)?" % re.escape(tid), s, re.S)
assert m, 'topic not found'
new = m.group(1) + "\n      body: `" + html + "`,"
s = s[:m.start()] + new + s[m.end():]
open(path, 'w', encoding='utf-8').write(s)
print('ok', tid, len(html), 'chars')
