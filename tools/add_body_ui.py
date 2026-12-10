"""Add the "Full chapter notes" area to the Learn page of Newton or Varignon (run once per app)."""
import re, sys, os
app = sys.argv[1]
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
path = os.path.join(root, 'apps', app, 'base.html')
s = open(path, encoding='utf-8').read()
if 'id="curr-body"' in s:
    print('already there'); sys.exit()
CSS = r'''
<style id="lb-css">
#curr-body { grid-column: 1 / -1; order: 10; border: 1px solid var(--ly-line, #1e293b); border-radius: 12px; background: var(--ly-panel, #0b1220); padding: 18px 22px 16px; }
#curr-body .lb-head { font: 700 11px/1 var(--ly-mono, monospace); letter-spacing: .08em; text-transform: uppercase; color: var(--ly-acc, #2dd4bf); margin-bottom: 12px; }
.lb { font-size: 14px; line-height: 1.7; color: var(--ly-ink, #cbd5e1); max-width: 78ch; }
.lb h4 { font: 700 16px/1.3 var(--ly-head, inherit); color: var(--ly-ink, #f1f5f9); margin: 22px 0 6px; }
.lb h5 { font: 700 13px/1.3 var(--ly-head, inherit); color: var(--ly-acc, #2dd4bf); margin: 14px 0 4px; }
.lb p { margin: 8px 0; }
.lb ul, .lb ol { margin: 8px 0 8px 22px; } .lb ul { list-style: disc; } .lb ol { list-style: decimal; } .lb li { margin: 3px 0; }
.lb .lb-eq { margin: 10px 0; padding: 8px 14px; border-left: 3px solid var(--ly-acc, #2dd4bf); background: var(--ly-tint, rgba(45,212,191,.07)); font-family: var(--ly-mono, monospace); font-size: 13px; line-height: 1.8; border-radius: 0 8px 8px 0; overflow-x: auto; }
.lb .lb-ex { margin: 14px 0; padding: 10px 16px; border: 1px solid var(--ly-line, #1e293b); border-radius: 10px; }
.lb .lb-ex > b:first-child { display: block; color: var(--ly-acc, #2dd4bf); font-size: 12px; letter-spacing: .05em; text-transform: uppercase; margin-bottom: 4px; }
.lb .lb-note { margin: 12px 0; padding: 8px 14px; border-radius: 8px; background: var(--ly-warnbg, rgba(245,158,11,.1)); color: var(--ly-warn, #fbbf24); font-size: 13px; }
.lb .lb-note b { color: inherit; }
.lb table { border-collapse: collapse; margin: 10px 0; font-size: 13px; max-width: 100%; display: block; overflow-x: auto; }
.lb th, .lb td { border: 1px solid var(--ly-line, #1e293b); padding: 5px 10px; text-align: left; } .lb th { background: var(--ly-tint, rgba(45,212,191,.07)); }
.lb figure { margin: 16px 0; } .lb figure svg { display: block; width: 100%; max-width: 640px; height: auto; border: 1px solid var(--ly-line, #1e293b); border-radius: 10px; background: var(--ly-bg, #020617); }
.lb figcaption { font-size: 12px; color: var(--ly-mut, #94a3b8); margin-top: 6px; max-width: 640px; } .lb figcaption b { color: var(--ly-ink, #e2e8f0); }
.lb svg .ax { stroke: var(--ly-mut, #64748b); stroke-width: 1.2; fill: none; } .lb svg .gr { stroke: var(--ly-line, #1e293b); stroke-width: 1; fill: none; }
.lb svg .c1 { stroke: var(--ly-acc, #2dd4bf); stroke-width: 2.4; fill: none; } .lb svg .c2 { stroke: #f59e0b; stroke-width: 2.4; fill: none; } .lb svg .c3 { stroke: #f472b6; stroke-width: 2.4; fill: none; }
.lb svg .fl { fill: var(--ly-acc, #2dd4bf); fill-opacity: .22; stroke: none; } .lb svg .fl2 { fill: #f59e0b; fill-opacity: .22; stroke: none; }
.lb svg .dt { fill: var(--ly-acc, #2dd4bf); } .lb svg .dt2 { fill: #f59e0b; }
.lb svg text { fill: var(--ly-ink, #cbd5e1); font: 12px var(--ly-body, sans-serif); } .lb svg text.sm { font-size: 10.5px; fill: var(--ly-mut, #94a3b8); } .lb svg text.ti { font-weight: 700; font-size: 12.5px; }
.lb svg .arr { stroke: #f59e0b; stroke-width: 2.4; fill: none; } .lb svg .arrh { fill: #f59e0b; } .lb svg .body { fill: var(--ly-panel, #1e293b); stroke: var(--ly-mut, #94a3b8); stroke-width: 1.5; }
#curr-body .lb-actions { display: flex; flex-wrap: wrap; gap: 10px; margin-top: 18px; padding-top: 14px; border-top: 1px solid var(--ly-line, #1e293b); }
#curr-body .lb-actions button { padding: 8px 16px; border-radius: 8px; font-weight: 600; font-size: 13px; background: var(--ly-acc, #2dd4bf); color: var(--ly-onacc, #04201c); cursor: pointer; border: 0; }
#curr-body .lb-actions button.alt { background: transparent; color: var(--ly-acc, #2dd4bf); border: 1px solid var(--ly-acc, #2dd4bf); }
</style>
'''
JS = r'''
function lyBody(t) {
    const h = document.getElementById('curr-body'); if (!h) return;
    if (!t || !t.body) { h.innerHTML = ''; h.style.display = 'none'; return; }
    h.style.display = '';
    h.innerHTML = '<div class="lb-head">Full chapter notes</div><div class="lb">' + t.body + '</div><div class="lb-actions"><button onclick="openTopicPractice()">Practice this chapter</button><button class="alt" onclick="openTopicFlashcards()">Flashcards for this chapter</button></div>';
}
'''
# 1. container: a full-width row at the end of the topic grid (placed before the right column, pushed last by CSS order)
i0 = s.index('id="curr-pitfalls"')
m = re.compile(r'[ ]*<div class="xl:col-span-5').search(s, i0)
assert m, 'right column not found'
s = s[:m.start()] + '                    <div id="curr-body" style="display:none"></div>\n' + s[m.start():]
# 2. fill it when a topic is picked
m = re.search(r"(\$\('curr-pitfalls'\)\.innerHTML = [^\n]*;)", s)
assert m
s = s[:m.end()] + '\n    lyBody(t);' + s[m.end():]
# 3. css + function
i = s.index('</head>')
s = s[:i] + CSS + s[i:]
i = s.index('function openTopicPractice()')
s = s[:i] + JS.lstrip('\n') + s[i:]
open(path, 'w', encoding='utf-8').write(s)
print('ok')
