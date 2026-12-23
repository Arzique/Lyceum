# small additions to pc_draw for the Calculus I unit builders
from pc_draw import *


def lim(a):
    return 'lim<sub>x→%s</sub> ' % a


def limh():
    return 'lim<sub>h→0</sub> '


def col(x, y, s, c, a='middle', size=12.5):
    return '<text x="%.1f" y="%.1f" text-anchor="%s" style="fill:%s;font-size:%spx;font-weight:600">%s</text>' % (x, y, a, c, size, s)


def seg(x1, y1, x2, y2, c, w=2.2, dash=''):
    return '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" style="stroke:%s;stroke-width:%s%s"/>' % (x1, y1, x2, y2, c, w, ';stroke-dasharray:' + dash if dash else '')


def table(rows):
    # first row is the header
    h = ''.join('<th>%s</th>' % c for c in rows[0])
    b = ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % c for c in r) for r in rows[1:])
    return '<div class="cm-tw"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>\n' % (h, b)


def write(name, pages):
    import json
    import re
    for v in pages.values():
        assert '`' not in v and '${' not in v
    json.dump(pages, open(name, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print({k: len(re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', v, flags=re.S).split()) for k, v in pages.items()})
