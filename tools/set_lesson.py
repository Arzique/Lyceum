"""Replace one chapter lesson (LESSONS[n]) of Kekule with a long html file.

usage: python tools/set_lesson.py <chapter number> <html file>
"""
import re, sys, os
n, src = sys.argv[1:3]
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
path = os.path.join(root, 'apps', 'chemmaster', 'base.html')
html = open(src, encoding='utf-8').read().strip()
assert '`' not in html and '${' not in html, 'html has a backtick or ${'
s = open(path, encoding='utf-8').read()
m = re.search(r"\n%s: `.*?`,?\n(?=(?:\d+: `|\};))" % re.escape(n), s, re.S)
assert m, 'lesson not found'
tail = ',' if m.group(0).rstrip('\n').endswith(',') else ''
s = s[:m.start()] + "\n%s: `%s`%s\n" % (n, html, tail) + s[m.end():]
open(path, 'w', encoding='utf-8').write(s)
print('ok', n, len(html), 'chars')
