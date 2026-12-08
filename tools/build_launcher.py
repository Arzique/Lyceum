"""Assemble the launcher page and its Neutralino app folder.

usage: python tools/build_launcher.py <out_dir>
Then build the .exe with neu build --embed-resources inside <out_dir> and set
its icon with: node tools/seticon.js in.exe out.exe assets/icons/launcher.ico ...
"""
import base64, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = sys.argv[1]
src = json.load(open(os.path.join(ROOT, 'programs.src.json'), encoding='utf-8'))
ver = src['launcher']['version']
L = lambda p: open(os.path.join(ROOT, 'launcher', p), encoding='utf-8').read()
icon = lambda n: 'data:image/png;base64,' + base64.b64encode(open(os.path.join(ROOT, 'assets', 'icons', n + '.png'), 'rb').read()).decode()
icons = {n: icon(n) for n in ('calcmaster', 'physicsmaster', 'staticsmaster', 'chemmaster', 'launcher')}
h = L('launcher.src.html')
# the looks are defined once, in the programs' shell
shell = open(os.path.join(ROOT, 'shell', 'lyceum-shell.js'), encoding='utf-8').read()
i = shell.index('const LOOKS = {'); j = shell.index('\n    };', i) + len('\n    };')
looks = shell[i:j]
for a, b in [('/*FONTS*/', L('fonts.css')), ('<!--NEUTRALINO-->', L('neutralino_client.html')), ("'/*LVER*/'", json.dumps(ver)), ('/*ICONS*/', json.dumps(icons)), ('/*ICON_launcher*/', icons['launcher']), ('/*LOOKS*/', looks)]:
    assert h.count(a) == 1, a; h = h.replace(a, b)
os.makedirs(os.path.join(out, 'resources'), exist_ok=True)
open(os.path.join(out, 'resources', 'index.html'), 'w', encoding='utf-8').write(h)
open(os.path.join(out, 'resources', 'icon.png'), 'wb').write(open(os.path.join(ROOT, 'assets', 'icons', 'launcher.png'), 'rb').read())
cfg = {"applicationId": "edu.fhu.sam.programslauncher", "version": ver + ".0", "defaultMode": "window", "port": 0, "documentRoot": "/resources/", "url": "/",
       "enableServer": True, "enableNativeAPI": True, "tokenSecurity": "one-time", "dataLocation": "system", "logging": {"enabled": False, "writeToLogFile": False},
       "nativeAllowList": ["app.*", "os.*", "filesystem.*", "storage.*", "window.*", "events.*"],
       "modes": {"window": {"title": f"Lyceum v{ver}", "width": 1280, "height": 840, "minWidth": 560, "minHeight": 480, "center": True, "resizable": True,
                            "enableInspector": False, "icon": "/resources/icon.png", "maximize": False, "exitProcessOnClose": True}},
       "cli": {"binaryName": "Lyceum", "resourcesPath": "/resources/", "extensionsPath": "/extensions/", "binaryVersion": "6.4.0", "clientVersion": "6.4.0"}}
json.dump(cfg, open(os.path.join(out, 'neutralino.config.json'), 'w'), indent=2)
print('launcher', ver, '->', out, len(h))
