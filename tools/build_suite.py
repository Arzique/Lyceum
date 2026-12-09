"""Build the pages of the Lyceum app (one Tauri app for every subject).

usage: python tools/build_suite.py

Writes build/suite/, which src-tauri/tauri.conf.json uses as the app's front end:

  build/suite/index.html                the Lyceum window: title bar, Home, Settings
  build/suite/subjects/<id>.html        each subject, one per program in programs.src.json

Each subject page is made exactly as before (tools/build_app.py: the program's
apps/<id>/base.html wrapped in the shared shell), then the Neutralino client is
taken out and suite/bridge.js and suite/native.js go in first, so the subject
runs inside the Lyceum window with its saving, files and dialogs served by
the app. Run `npm run build` (or `npx tauri build`) to build the installers;
it runs this script first.
"""
import base64, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_app

ROOT = build_app.ROOT
R = build_app.R
read = build_app.read
OUT = R('build', 'suite')

# the old Neutralino app id of each subject: its progress-file names come from it, so they must not change
def app_id(pid):
    return json.load(open(R('apps', pid, 'neutralino.config.json'), encoding='utf-8'))['applicationId']

NEU_CLIENT = re.compile(r'<script>var Neutralino=function\(e\)\{"use strict";.*?\}\(\{\}\);\s*</script>', re.S)
NEU_GLOBALS = '<script src="/__neutralino_globals.js"></script>'


def subject_page(pid):
    h, p = build_app.page(pid)
    h, n = NEU_CLIENT.subn('', h)
    assert n <= 1, f'{pid}: {n} Neutralino clients'
    h = h.replace(NEU_GLOBALS, '')
    assert 'var Neutralino=function' not in h and '__neutralino_globals' not in h, f'{pid}: Neutralino client left in the page'
    first = (f'<script>window.LY_SUBJECT={json.dumps({"id": pid, "appId": app_id(pid)})};</script>'
             f'<script>{read(R("suite", "bridge.js"))}</script><script>{read(R("suite", "native.js"))}</script>')
    m = re.search(r'<head[^>]*>', h)
    assert m and h.find('<script') > m.end(), f'{pid}: a script comes before <head>'
    h = h[:m.end()] + first + h[m.end():]
    return h, p


def looks():
    shell = read(R('shell', 'lyceum-shell.js'))
    i = shell.index('const LOOKS = {'); j = shell.index('\n    };', i) + len('\n    };')
    return shell[i:j]


def host(src):
    h = read(R('suite', 'index.src.html'))
    icon = lambda n: 'data:image/png;base64,' + base64.b64encode(open(R('assets', 'icons', n + '.png'), 'rb').read()).decode()
    icons = {p['id']: icon(p['id']) for p in src['programs']}; icons['launcher'] = icon('launcher')
    keep = ('id', 'name', 'subject', 'version', 'color', 'tagline', 'courses', 'history', 'date')
    programs = [{k: p[k] for k in keep if k in p} for p in src['programs']]
    suite = src['suite']
    for a, b in [('/*FONTS*/', read(R('launcher', 'fonts.css'))), ('/*ICON_launcher*/', icons['launcher']), ("'/*VERSION*/'", json.dumps(suite['version'])),
                 ('/*PROGRAMS*/', json.dumps(programs, ensure_ascii=False)), ('/*SUITE*/', json.dumps({'version': suite['version'], 'history': suite['history']}, ensure_ascii=False)),
                 ('/*ICONS*/', json.dumps(icons)), ('/*LOOKS*/', looks())]:
        assert h.count(a) == 1, a; h = h.replace(a, b)
    m = re.search(r'<head[^>]*>', h)
    return h[:m.end()] + f'<script>{read(R("suite", "native.js"))}</script>' + h[m.end():]


def check_versions(src):
    """The app's version lives in programs.src.json (suite.version); Cargo.toml, tauri.conf.json and package.json must match it."""
    v = src['suite']['version']
    conf = json.load(open(R('src-tauri', 'tauri.conf.json'), encoding='utf-8'))['version']
    cargo = re.search(r'^version\s*=\s*"([^"]+)"', read(R('src-tauri', 'Cargo.toml')), re.M).group(1)
    pkg = json.load(open(R('package.json'), encoding='utf-8'))['version']
    bad = {k: x for k, x in {'src-tauri/tauri.conf.json': conf, 'src-tauri/Cargo.toml': cargo, 'package.json': pkg}.items() if x != v}
    if bad:
        sys.exit(f'Version mismatch: programs.src.json says {v}, but ' + ', '.join(f'{k} says {x}' for k, x in bad.items()))


def main():
    src = json.load(open(R('programs.src.json'), encoding='utf-8'))
    check_versions(src)
    os.makedirs(os.path.join(OUT, 'subjects'), exist_ok=True)
    for p in src['programs']:
        h, _ = subject_page(p['id'])
        open(os.path.join(OUT, 'subjects', p['id'] + '.html'), 'w', encoding='utf-8').write(h)
        print(f"{p['name']:10} v{p['version']:8} {len(h) / 1048576:5.1f} MB -> build/suite/subjects/{p['id']}.html")
    h = host(src)
    open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(h)
    print(f"Lyceum     v{src['suite']['version']:8} {len(h) / 1048576:5.1f} MB -> build/suite/index.html")


if __name__ == '__main__':
    main()
