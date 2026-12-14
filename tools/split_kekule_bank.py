"""Kekulé: split the inline question bank into one JSON block per chapter, parsed only when a chapter is used.

The page used to carry one 6.5 MB `const BANK = {...}` literal that was parsed on every open. This script moves
each chapter's questions, and the molecule drawings only that chapter uses, into
<script type="application/json" id="kb-ch<n>"> blocks. Type titles, the activities and molecules shared by several
chapters stay in a small block parsed at start. Idempotent: run it again after regenerating BANK.
usage: python3 tools/split_kekule_bank.py
"""
import json, os, re, collections
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, 'apps', 'chemmaster', 'base.html')
h = open(P, encoding='utf-8').read()
m = re.search(r'<script>\nconst BANK = (\{.*?\});?\n', h)
if not m:
    print('BANK already split'); raise SystemExit
bank = json.loads(m.group(1))
mols, types, act = bank['mols'], bank['types'], bank['act']
ids = set(mols)
ID = re.compile(r'm[0-9a-f]{8}')
refs = lambda o: {x for x in ID.findall(json.dumps(o)) if x in ids}
rest = h[:m.start()] + h[m.end():]
# molecules named anywhere outside the questions (activities, lessons, code) load at start
shared = refs(act) | {x for x in ID.findall(rest) if x in ids}
by_ch = collections.defaultdict(set)
for t in types: by_ch[t['ch']] |= refs(t['qs'])
count = collections.Counter(x for s in by_ch.values() for x in s)
shared |= {x for x, n in count.items() if n > 1}
shared |= ids - set(count)  # unreferenced drawings: keep them reachable
esc = lambda s: s.replace('</', '<\\/')
blocks = []
for ch in sorted(by_ch):
    d = {'qs': {t['id']: t['qs'] for t in types if t['ch'] == ch}, 'mols': {k: mols[k] for k in sorted(by_ch[ch] - shared)}}
    blocks.append(f'<script type="application/json" id="kb-ch{ch}">{esc(json.dumps(d, ensure_ascii=False, separators=(",", ":")))}</script>')
meta = [{k: v for k, v in t.items() if k != 'qs'} | {'n': len(t['qs'])} for t in types]
core = {'types': meta, 'mols': {k: mols[k] for k in sorted(shared)}, 'act': act,
        'idx': {k: ch for ch in by_ch for k in by_ch[ch] - shared}}
blocks.append(f'<script type="application/json" id="kb-core">{esc(json.dumps(core, ensure_ascii=False, separators=(",", ":")))}</script>')
loader = r'''<script>
// question bank: chapter blocks are parsed the first time a chapter's questions or drawings are needed
const BANK = (() => {
  const rd = (id) => { const e = document.getElementById(id); return e ? JSON.parse(e.textContent) : null; };
  const core = rd('kb-core'), loaded = {}, store = Object.assign({}, core.mols);
  function load(ch) {
    if (loaded[ch]) return; loaded[ch] = true;
    const d = rd('kb-ch' + ch); if (!d) return;
    Object.assign(store, d.mols);
    core.types.forEach(t => { if (t.ch === ch && d.qs[t.id]) t._qs = d.qs[t.id]; });
  }
  core.types.forEach(t => Object.defineProperty(t, 'qs', { get() { load(this.ch); return this._qs || []; }, enumerable: false }));
  const mols = new Proxy(store, { get(o, k) { if (!(k in o) && typeof k === 'string' && k in core.idx) load(core.idx[k]); return o[k]; } });
  return { types: core.types, mols, act: core.act, load };
})();
'''
h = h[:m.start()] + '\n'.join(blocks) + '\n' + loader + h[m.end():]
open(P, 'w', encoding='utf-8').write(h)
print('chapters', sorted(by_ch), 'shared mols', len(shared), 'of', len(ids))
