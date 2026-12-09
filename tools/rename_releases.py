"""Rename the titles of the old GitHub releases to the renumbered versions (0.x.y).

usage: GH_TOKEN=... python tools/rename_releases.py [--dry-run]

The separate programs' releases were titled with update keys (e.g. "Varignon v6.16") or old
numbers. When the Lyceum app became v1.0.0, their history in programs.src.json was renumbered
0.x.y. This finds each release's version by matching its first note against that history and
sets the title to "<name> v<0.x.y>". Tags are not changed, so links keep working.
Run by .github/workflows/rename-old-releases.yml (started by hand).
"""
import json, os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = json.load(open(os.path.join(ROOT, 'programs.src.json'), encoding='utf-8'))
repo = os.environ.get('GITHUB_REPOSITORY', 'Arzique/lyceum')
P = {p['id']: p for p in src['programs']}; P['launcher'] = src['launcher']
norm = lambda s: re.sub(r'\W+', '', s.lower())[:60]
gh = lambda *a: subprocess.run(['gh', 'api', *a], check=True, capture_output=True, text=True).stdout
rels = []
for page in range(1, 10):
    batch = json.loads(gh(f'repos/{repo}/releases?per_page=100&page={page}'))
    rels += batch
    if len(batch) < 100: break
done = 0
for r in rels:
    pid, _, _ = r['tag_name'].rpartition('-v')
    if pid not in P: continue
    lines = (r.get('body') or '').strip().split('\n')
    first = norm(lines[0].lstrip('- ')) if lines and lines[0] else ''
    match = [h['v'] for h in P[pid]['history'] if any(norm(i) == first for i in h['items'])]
    if len(match) != 1:
        print(f"skip {r['tag_name']} ({r['name']}): no single match"); continue
    new = r['name'].rsplit(' v', 1)[0] + ' v' + match[0]
    if new == r['name']: continue
    print(f"{r['tag_name']}: {r['name']} -> {new}")
    if '--dry-run' not in sys.argv:
        gh('-X', 'PATCH', f"repos/{repo}/releases/{r['id']}", '-f', f'name={new}'); done += 1
print(f'renamed {done} releases')
