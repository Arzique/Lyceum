"""Put Newton's Physics 2 course into apps/physicsmaster/base.html.

usage: python tools/set_p2.py

Reads content/newton/p2/: topics.js, gens.js, cards.js, course.js, and <topic id>.html for every
module that has full chapter notes. `body: BODY('id')` in topics.js becomes the html of id.html as a
template literal (or is dropped when that file does not exist yet). The result goes into one
<script id="newton-p2"> block right after the subject picker config (window.SP_CONF), replacing the
old block if there is one. Safe to run again after any edit.
"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'content', 'newton', 'p2')
APP = os.path.join(ROOT, 'apps', 'physicsmaster', 'base.html')
rd = lambda n: open(os.path.join(SRC, n), encoding='utf-8').read()

topics = rd('topics.js')
bodies = []
def body(m):
    tid = m.group(1); p = os.path.join(SRC, tid + '.html')
    if not os.path.exists(p):
        return 'body: null'
    h = open(p, encoding='utf-8').read().strip()
    assert '`' not in h and '${' not in h, tid + '.html has a backtick or ${'
    # Python e-notation (2.3e+17) in the notes -> 2.3 × 10<sup>17</sup>
    h = re.sub(r'(?<![\w.])(-?)(\d+\.\d+)e([+-])(\d+)\b',
               lambda m: ('−' if m.group(1) else '') + m.group(2) + ' × 10<sup>' + ('−' if m.group(3) == '-' else '') + str(int(m.group(4))) + '</sup>', h)
    # a hyphen in front of a number in the text (never inside a tag) -> a real minus sign
    h = re.sub(r'(<[^>]+>)|(?<![\w.–-])-(?=\.?\d)', lambda m: m.group(1) or '−', h)
    bodies.append(tid)
    return 'body: `' + h + '`'
topics = re.sub(r"body: BODY\('(\w+)'\)", body, topics)
js = '\n'.join([topics, rd('gens.js'), rd('cards.js'), rd('solver.js'), rd('panel.js'), rd('arcade.js'), rd('course.js')])
assert '</script' not in js.lower(), 'a </script> inside the Physics 2 code'
block = '<script id="newton-p2">\n' + js + '\n</script>\n'

s = open(APP, encoding='utf-8').read()
s = re.sub(r'<script id="newton-p2">.*?</script>\n', '', s, flags=re.S)
i = s.index('window.SP_CONF = {"key": "phys"')
j = s.index('</script>', i) + len('</script>\n')
s = s[:j] + block + s[j:]
open(APP, 'w', encoding='utf-8').write(s)
print('Physics 2: %d chars, chapter notes for: %s' % (len(block), ', '.join(bodies) or 'none yet'))
