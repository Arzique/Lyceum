"""Gather the installers the build jobs made, give them names without a version, and write latest.json.

    python3 tools/make_release.py <artifacts dir> <out dir> <version> <tag> [notes.md]

The download buttons in the README point at releases/latest/download/<name>, so the names stay the same
from one version to the next. latest.json is what installed copies of Lyceum read to update themselves:
each platform key points at this release's file and carries its .sig (signed with the updater key in CI).
"""
import json
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

REPO = 'Arzique/Lyceum'

# (pattern the Tauri build gives the file, name on the release, updater keys that install it)
FILES = [
    ('*-setup.exe', 'Lyceum-Windows-Setup.exe', ['windows-x86_64-nsis']),
    ('*.msi', 'Lyceum-Windows.msi', ['windows-x86_64-msi', 'windows-x86_64']),
    ('*.dmg', 'Lyceum-Mac.dmg', []),
    ('*.app.tar.gz', 'Lyceum-Mac.app.tar.gz', ['darwin-aarch64-app', 'darwin-x86_64-app', 'darwin-aarch64', 'darwin-x86_64']),
    ('*.AppImage', 'Lyceum-Linux.AppImage', ['linux-x86_64-appimage', 'linux-x86_64']),
    ('*.deb', 'Lyceum-Linux.deb', ['linux-x86_64-deb']),
    ('*.rpm', 'Lyceum-Linux.rpm', ['linux-x86_64-rpm']),
]
# a release is not published without these: one download per system, and an update for each
REQUIRED = ['Lyceum-Windows-Setup.exe', 'Lyceum-Mac.dmg', 'Lyceum-Mac.app.tar.gz', 'Lyceum-Linux.AppImage']


def find(src: Path, pattern: str):
    hits = sorted(p for p in src.rglob(pattern) if p.is_file() and not p.name.endswith('.sig'))
    if len(hits) > 1:
        sys.exit(f'more than one file matches {pattern}: {[str(h) for h in hits]}')
    return hits[0] if hits else None


def main():
    if len(sys.argv) < 5:
        sys.exit(__doc__)
    src, out, version, tag = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], sys.argv[4]
    notes = Path(sys.argv[5]).read_text(encoding='utf-8').strip() if len(sys.argv) > 5 else ''
    out.mkdir(parents=True, exist_ok=True)
    platforms, made = {}, []
    for pattern, name, keys in FILES:
        f = find(src, pattern)
        if not f:
            print(f'missing: {pattern} ({name})')
            continue
        shutil.copyfile(f, out / name)
        made.append(name)
        if not keys:
            continue
        sig = f.with_name(f.name + '.sig')
        if not sig.exists():
            sys.exit(f'{f.name} has no .sig: the updater signing key was not set when it was built')
        shutil.copyfile(sig, out / (name + '.sig'))
        made.append(name + '.sig')
        entry = {'signature': sig.read_text(encoding='utf-8').strip(),
                 'url': f'https://github.com/{REPO}/releases/download/{tag}/{name}'}
        for k in keys:
            platforms[k] = entry
    missing = [n for n in REQUIRED if n not in made]
    if missing:
        sys.exit(f'not publishing: missing {missing}')
    latest = {'version': version, 'notes': notes,
              'pub_date': datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z'),
              'platforms': dict(sorted(platforms.items()))}
    (out / 'latest.json').write_text(json.dumps(latest, indent=2) + '\n', encoding='utf-8')
    print('\n'.join(sorted(made + ['latest.json'])))


if __name__ == '__main__':
    main()
