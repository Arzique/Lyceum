"""Put Varignon's Dynamics course into apps/staticsmaster/base.html.

usage: python tools/set_dyn.py

Reads content/varignon/dyn/: topics.js, library.js, gens.js, cards.js, course.js, and <topic id>.html for
every module that has full chapter notes. `body: BODY('id')` in topics.js becomes the html of id.html as a
template literal (or null when that file does not exist yet). The result goes into one
<script id="varignon-dyn"> block right after the subject picker script (const SP = ...), replacing the old
block if there is one. It also applies a few small, idempotent patches so the Library and the study hub can
be rebuilt when the course changes. Safe to run again after any edit.
"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'content', 'varignon', 'dyn')
APP = os.path.join(ROOT, 'apps', 'staticsmaster', 'base.html')
rd = lambda n: open(os.path.join(SRC, n), encoding='utf-8').read()

topics = rd('topics.js')
bodies = []
def body(m):
    tid = m.group(1); p = os.path.join(SRC, tid + '.html')
    if not os.path.exists(p):
        return 'body: null'
    h = open(p, encoding='utf-8').read().strip()
    assert '`' not in h and '${' not in h, tid + '.html has a backtick or ${'
    # a hyphen in front of a number in the text (never inside a tag) -> a real minus sign
    h = re.sub(r'(<[^>]+>)|(?<![\w.–-])-(?=\.?\d)', lambda m: m.group(1) or '−', h)
    bodies.append(tid)
    return 'body: `' + h + '`'
topics = re.sub(r"body: BODY\('(\w+)'\)", body, topics)
gens = '\n'.join(rd(n) for n in sorted(os.listdir(SRC)) if re.match(r'gens\d.*\.js$', n))
js = '\n'.join([topics, rd('library.js'), gens, rd('cards.js'), rd('panel.js'), rd('arcade.js'), rd('course.js')])
assert '</script' not in js.lower(), 'a </script> inside the Dynamics code'
block = '<script id="varignon-dyn">\n' + js + '\n</script>\n'

s = open(APP, encoding='utf-8').read()

# ---- one-time patches (each checks whether it is already in) ----
def patch(old, new, once_marker=None):
    global s
    if (once_marker or new) in s:
        return
    assert s.count(old) == 1, 'patch target not unique/found: ' + old[:70]
    s = s.replace(old, new)

# study hub adapter: rebuild the problem list when GENS is swapped
patch("        if (genCache) return genCache;\n        genCache = GENS.map(",
      "        if (genCache && genCache.src0 === GENS[0] && genCache.length === GENS.length) return genCache;\n        genCache = GENS.map(")
patch("        return genCache;\n    }\n    const tol = (inp)",
      "        genCache.src0 = GENS[0];\n        return genCache;\n    }\n    const tol = (inp)")
# Library: course-aware and rebuildable
patch("let P = {}, ORDER = [], GROUPS = [], ov = null, cur = null, hist = [], IDX = null, built = false;",
      "let P = {}, ORDER = [], GROUPS = [], ov = null, cur = null, hist = [], IDX = null, built = false;\n    const DY = () => !!window.VAR_DY;")
patch("const chName = (c) => c.n === 'A' ? 'Appendix A' : `Chapter ${c.n}`;",
      "const chName = (c) => /^[A-Z]$/.test(String(c.n)) ? 'Appendix ' + c.n : `Chapter ${c.n}`;")
patch("add('home', 'hub', 'Statics library', 'Start', () => hubHTML());",
      "add('home', 'hub', (DY() ? 'Dynamics' : 'Statics') + ' library', 'Start', () => hubHTML());")
patch("        if (typeof PX !== 'undefined') {\n            PX.STD.forEach(s => add('std:'",
      "        if (typeof PX !== 'undefined' && !DY()) {\n            PX.STD.forEach(s => add('std:'")
patch("function stdsFor(go) { if (typeof PX === 'undefined') return [];",
      "function stdsFor(go) { if (typeof PX === 'undefined' || DY()) return [];")
patch("<h2>Statics, all in one place</h2>", "<h2>${DY() ? 'Dynamics' : 'Statics'}, all in one place</h2>")
patch("every lesson in full, worked examples for every module, the exam standards with the past exams solved, reference tables,",
      "every lesson in full, worked examples for every module, ${DY() ? '' : 'the exam standards with the past exams solved, '}reference tables,")
patch("${card('idx:std', 'Exam standards', count('std') + ' pages', 'Formula sheet and past problems per standard')}${card('idx:exams', 'Past exams', count('exam') + ' exams', 'Every exam page worked in full')}",
      "${DY() ? '' : card('idx:std', 'Exam standards', count('std') + ' pages', 'Formula sheet and past problems per standard') + card('idx:exams', 'Past exams', count('exam') + ' exams', 'Every exam page worked in full')}")
patch("'Supports, centroids, moments of inertia, units…')", "DY() ? 'Moments of inertia, coordinate systems, units…' : 'Supports, centroids, moments of inertia, units…')")
patch("'FBD, joints, sections, frames, friction…')", "DY() ? 'Kinematics, F = ma, energy, momentum, rigid bodies…' : 'FBD, joints, sections, frames, friction…')")
patch("<h2>Standards that use this chapter</h2><div class=\"sl-chips\">${stdsFor(c.go).map(s => L('std:' + s.id, `${s.id} ${esc(s.short)}`)).join('') || '<span class=\"sl-mini\">none</span>'}</div>",
      "${DY() ? '' : `<h2>Standards that use this chapter</h2><div class=\"sl-chips\">${stdsFor(c.go).map(s => L('std:' + s.id, `${s.id} ${esc(s.short)}`)).join('') || '<span class=\"sl-mini\">none</span>'}</div>`}")
patch("<button class=\"sl-btn\" onclick=\"SLIB.book('${s.id}')\">Book companion page</button>",
      "${DY() ? '' : `<button class=\"sl-btn\" onclick=\"SLIB.book('${s.id}')\">Book companion page</button>`}")
patch("    return { open, show, hide, back, isOpen, mark, search, pages: () => { build(); extraIdx(); return ORDER.slice(); },",
      "    return { open, show, hide, back, isOpen, mark, search, reset: () => { built = false; IDX = null; P = {}; ORDER = []; cur = null; hist = []; }, pages: () => { build(); extraIdx(); return ORDER.slice(); },")
# hub adapter labels: Dynamics chapters are 'Ch 2A' etc. like Statics; nothing to patch.

# ---- the Dynamics block ----
s = re.sub(r'<script id="varignon-dyn">.*?</script>\n', '', s, flags=re.S)
i = s.index('const SP = (() => {')
j = s.index('</script>', i) + len('</script>\n')
s = s[:j] + block + s[j:]
open(APP, 'w', encoding='utf-8').write(s)
print('Dynamics: %d chars, chapter notes for: %s' % (len(block), ', '.join(bodies) or 'none yet'))
