"""Build programs.json from programs.src.json and the release files in a folder.

usage: python tools/make_manifest.py <commit>

The program files live in downloads/<id>/ in this repository. <commit> is the
commit that added the current files; download URLs are pinned to it, so a
URL always returns exactly the file whose SHA-256 is written here, and older
versions stay downloadable from their own commits. A GitHub Actions workflow
also copies each new version to a release tagged <id>-v<version>.
"""
import hashlib, json, os, sys, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = json.load(open(os.path.join(ROOT, 'programs.src.json'), encoding='utf-8'))
commit = sys.argv[1]
repo = src['repo']
def info(pid, name, tag):
    p = os.path.join(ROOT, 'downloads', pid, name)
    h = hashlib.sha256(open(p, 'rb').read()).hexdigest()
    return {'file': name, 'tag': tag, 'url': f'https://raw.githubusercontent.com/{repo}/{commit}/downloads/{pid}/{name}', 'latest': f'https://github.com/{repo}/raw/main/downloads/{pid}/{name}', 'sha256': h, 'size': os.path.getsize(p)}
def legacy(v):
    """Versions are 1.x.y. Launchers before 1.3.0 compare two-part versions (4.0, 3.8), so the manifest's
    `version` keeps that form (1.4.1 -> 4.1) and `label` carries the real number; newer launchers read `label`."""
    a = v.split('.'); assert len(a) == 3 and a[0] == '1', f'version {v} is not 1.x.y'
    return a[1] + '.' + a[2]
out = {'schema': 1, 'commit': commit, 'title': src['title'], 'repo': repo, 'updated': datetime.date.today().isoformat(), 'programs': []}
for p in src['programs']:
    tag = f"{p['id']}-v{p['version']}"
    q = {k: v for k, v in p.items() if k not in ('file', 'other')}
    q['version'], q['label'] = legacy(p['version']), p['version']
    q['windows'] = info(p['id'], p['file'], tag)
    q['other'] = [dict(label=o['label'], **info(p['id'], o['file'], tag)) for o in p.get('other', [])]
    out['programs'].append(q)
l = src['launcher']; tag = f"launcher-v{l['version']}"
out['launcher'] = dict(version=legacy(l['version']), label=l['version'], date=l['history'][0]['date'], notes=l['history'][0]['items'][:1], history=l['history'], **info('launcher', l['file'], tag))
json.dump(out, open(os.path.join(ROOT, 'programs.json'), 'w', encoding='utf-8'), indent=2, ensure_ascii=False)
print('wrote programs.json:', ', '.join(f"{p['name']} v{p['version']}" for p in out['programs']), f"| launcher v{l['version']}")
