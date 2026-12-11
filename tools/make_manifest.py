"""Build programs.json from programs.src.json and the release files in a folder.

programs.json has the Lyceum app (`suite`: version, notes, release page and installer links) and,
for computers that still run the separate programs from before the Lyceum app, each program and the
old launcher.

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
    """Update key for older launchers. Versions restarted at 1.0.0 in December 2026, after programs had
    reached 4.1 and launchers compared two-part numbers. Launchers before 1.0.0 compare `version`
    (two-part) or `label` (1.x.y) against what they installed, so both must keep growing past the old
    numbers: a.b.c -> "<5+a>.<100*b+c>" (1.0.0 -> 6.0, 1.0.1 -> 6.1, 1.1.0 -> 6.100). The real
    number is in `release`, which launchers from 1.0.0 on read."""
    a = [int(x) for x in v.split('.')]; assert len(a) == 3 and a[2] < 100, f'version {v} is not x.y.z'
    return f'{5 + a[0]}.{100 * a[1] + a[2]}'
out = {'schema': 1, 'commit': commit, 'title': src['title'], 'repo': repo, 'updated': datetime.date.today().isoformat(), 'programs': []}
for p in src['programs']:
    tag = f"{p['id']}-v{p['version']}"
    q = {k: v for k, v in p.items() if k not in ('file', 'other')}
    q['version'], q['label'], q['release'] = legacy(p['version']), '1.' + legacy(p['version']), p['version']
    q['windows'] = info(p['id'], p['file'], tag)
    q['other'] = [dict(label=o['label'], **info(p['id'], o['file'], tag)) for o in p.get('other', [])]
    out['programs'].append(q)
l = src['launcher']; tag = f"launcher-v{l['version']}"
out['launcher'] = dict(version=legacy(l['version']), label='1.' + legacy(l['version']), release=l['version'], date=l['history'][0]['date'], notes=l['history'][0]['items'][:1], history=l['history'], **info('launcher', l['file'], tag))
# The Lyceum app. Its installers are built by .github/workflows/lyceum-app.yml and attached to the
# release tagged lyceum-v<version>; the app's Check for updates reads this entry.
s = src['suite']; v = s['version']; base = f"https://github.com/{s.get('repo', 'Arzique/lyceum')}/releases"
# The installers keep the same names every version, so these links always fetch the newest one.
latest = lambda f: f"{base}/latest/download/{f}"
out['suite'] = dict(name=s['name'], version=v, date=s['history'][0]['date'], notes=s['history'][0]['items'][:1], history=s['history'], page=f"{base}/tag/lyceum-v{v}",
                    files={'windows': latest('Lyceum-Windows-Setup.exe'), 'windowsMsi': latest('Lyceum-Windows.msi'), 'macos': latest('Lyceum-Mac.dmg'),
                           'linuxAppImage': latest('Lyceum-Linux.AppImage'), 'linuxDeb': latest('Lyceum-Linux.deb'), 'linuxRpm': latest('Lyceum-Linux.rpm')})
json.dump(out, open(os.path.join(ROOT, 'programs.json'), 'w', encoding='utf-8'), indent=2, ensure_ascii=False)
print(f"wrote programs.json: Lyceum v{v} |", ', '.join(f"{p['name']} v{p['release']}" for p in out['programs']), f"| old launcher v{l['version']}")
