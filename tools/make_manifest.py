"""Build programs.json from programs.src.json and the release files in a folder.

usage: python tools/make_manifest.py <folder with the .exe/.apk/.html files>

Each program is published as a GitHub release tagged <id>-v<version>; the
launcher downloads from that tag and checks the SHA-256 written here.
"""
import hashlib, json, os, sys, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = json.load(open(os.path.join(ROOT, 'programs.src.json'), encoding='utf-8'))
files = sys.argv[1]
repo = src['repo']
def info(name, tag):
    p = os.path.join(files, name)
    h = hashlib.sha256(open(p, 'rb').read()).hexdigest()
    return {'file': name, 'tag': tag, 'url': f'https://github.com/{repo}/releases/download/{tag}/{name}', 'sha256': h, 'size': os.path.getsize(p)}
out = {'schema': 1, 'title': src['title'], 'repo': repo, 'updated': datetime.date.today().isoformat(), 'programs': []}
for p in src['programs']:
    tag = f"{p['id']}-v{p['version']}"
    q = {k: v for k, v in p.items() if k not in ('file', 'other')}
    q['windows'] = info(p['file'], tag)
    q['other'] = [dict(label=o['label'], **info(o['file'], tag)) for o in p.get('other', [])]
    out['programs'].append(q)
l = src['launcher']; tag = f"launcher-v{l['version']}"
out['launcher'] = dict(version=l['version'], date=l['history'][0]['date'], notes=l['history'][0]['items'][:1], history=l['history'], **info(l['file'], tag))
json.dump(out, open(os.path.join(ROOT, 'programs.json'), 'w', encoding='utf-8'), indent=2, ensure_ascii=False)
print('wrote programs.json:', ', '.join(f"{p['name']} v{p['version']}" for p in out['programs']), f"| launcher v{l['version']}")
