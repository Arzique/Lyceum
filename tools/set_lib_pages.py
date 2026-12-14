"""Insert long-form "in depth" sections into Euler's Library pages.

usage: python tools/set_lib_pages.py <json file>

The json file maps a page id (such as "pc:the-twelve-basic-functions") to html. The html goes right after the
page's first (navigation) paragraph, or before the flashcard heading on unit pages (ids like "pc:01-..."),
between <!--deep--> and <!--/deep--> markers, so running it again replaces the old text.
"""
import json, re, sys, os
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
path = os.path.join(root, 'apps', 'calcmaster', 'base.html')
add = json.load(open(sys.argv[1], encoding='utf-8'))
lines = open(path, encoding='utf-8').read().split('\n')
i = next(k for k, l in enumerate(lines) if l.startswith('const LIB = '))
pre = 'const LIB = '
d = json.loads(lines[i][len(pre):].rstrip(';'))
for pid, html in add.items():
    h = d['pages'][pid]['h']
    h = re.sub(r'<!--deep-->.*?<!--/deep-->', '', h, flags=re.S)
    block = '<!--deep-->' + html.strip() + '<!--/deep-->'
    unit = re.match(r'^[a-z0-9]+:\d\d-', pid) is not None
    if unit:
        k = h.index('<h2 id="flashcard">')
        h = h[:k] + block + '\n' + h[k:]
    else:
        k = h.index('</p>') + 4
        h = h[:k] + '\n' + block + h[k:]
    d['pages'][pid]['h'] = h
lines[i] = pre + json.dumps(d, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + ';'
open(path, 'w', encoding='utf-8').write('\n'.join(lines))
print('ok', len(add), 'pages')
