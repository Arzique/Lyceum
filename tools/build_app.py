"""Build one Lyceum program: its page plus the shared Lyceum shell, then its Windows .exe.

usage: python tools/build_app.py <id> [--no-exe]

apps/<id>/base.html is the program's own page (its source). The build adds
shell/lyceum-shell.css and .js and the program's adapter, rewrites the page's
slate colors to theme variables so light mode and the looks reach every
screen, adds light-mode versions of its accent colors, writes
build/<id>/ (a Neutralino app folder), runs `neu build --embed-resources`
there, sets the icon and version with tools/seticon.js and saves the result
as downloads/<id>/<file>.
"""
import json, os, re, shutil, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = lambda *p: os.path.join(ROOT, *p)
read = lambda p: open(p, encoding='utf-8').read()

APPS = {
    'calcmaster': dict(adapter='hub', subject='Mathematics', course='', accent='#a78bfa', accentLight='#6b4fd8', testModes=['tests', 'quiz'], homeMode='hub'),
    'physicsmaster': dict(adapter='hub', subject='Physics', course='Physics 1', accent='#2dd4bf', accentLight='#0f7a70', testModes=['quiz'], homeMode='hub'),
    'staticsmaster': dict(adapter='hub', subject='Engineering Mechanics', course='Statics', accent='#38bdf8', accentLight='#0a63a0', testModes=['quiz'], homeMode='hub'),
    'chemmaster': dict(adapter='kekule', subject='Chemistry', course='Organic Chemistry I', accent='#fb7185', accentLight='#b4234a', testModes=['exam'], homeMode='home', mirror='chm_', fonts=True, client=True),
}
LAB = {'calcmaster': 'euler', 'physicsmaster': 'newton', 'staticsmaster': 'varignon', 'chemmaster': 'kekule'}
SLATE = {'50': '#f8fafc', '100': '#f1f5f9', '200': '#e2e8f0', '300': '#cbd5e1', '400': '#94a3b8', '500': '#64748b', '600': '#475569', '700': '#334155', '800': '#1e293b', '900': '#0f172a', '950': '#020617'}
TRIP = {k: ' '.join(str(int(v[i:i + 2], 16)) for i in (1, 3, 5)) for k, v in SLATE.items()}
# Tailwind 700 / 100 / 300 shades, used to make light-mode versions of the dark-theme accent classes
PAL = {'teal': ('#0f766e', '#ccfbf1', '#5eead4'), 'emerald': ('#047857', '#d1fae5', '#6ee7b7'), 'amber': ('#b45309', '#fef3c7', '#fcd34d'), 'sky': ('#0369a1', '#e0f2fe', '#7dd3fc'),
       'rose': ('#be123c', '#ffe4e6', '#fda4af'), 'violet': ('#6d28d9', '#ede9fe', '#c4b5fd'), 'indigo': ('#4338ca', '#e0e7ff', '#a5b4fc'), 'cyan': ('#0e7490', '#cffafe', '#67e8f9'),
       'red': ('#b91c1c', '#fee2e2', '#fca5a5'), 'orange': ('#c2410c', '#ffedd5', '#fdba74'), 'yellow': ('#a16207', '#fef9c3', '#fde047'), 'lime': ('#4d7c0f', '#ecfccb', '#bef264'),
       'green': ('#15803d', '#dcfce7', '#86efac'), 'blue': ('#1d4ed8', '#dbeafe', '#93c5fd'), 'purple': ('#7e22ce', '#f3e8ff', '#d8b4fe'), 'fuchsia': ('#a21caf', '#fae8ff', '#f0abfc'), 'pink': ('#be185d', '#fce7f3', '#f9a8d4')}

def theme_rewrite(css):
    for k, v in SLATE.items():
        css = re.sub(re.escape(v) + r'(?![0-9a-fA-F])', f'var(--s{k})', css, flags=re.I)
        t = TRIP[k].split()
        css = re.sub(r'rgb\(\s*' + r'\s+'.join(t) + r'\s*(/|\))', lambda m: f'rgb(var(--s{k}r) {m.group(1)}' if m.group(1) == '/' else f'rgb(var(--s{k}r))', css)
        css = re.sub(r'rgba\(\s*' + r'\s*,\s*'.join(t) + r'\s*,\s*([0-9.]+)\s*\)', lambda m: f'rgb(var(--s{k}r) / {m.group(1)})', css)
    return css

WHITE = re.compile(r'(?<![-\w])color\s*:\s*(#fff(?:fff)?|white)\b', re.I)
def white_rewrite(css):
    """Headings and labels written as color:#fff stay white in dark looks and turn to the ink color in light looks.
    Rules that also set a background (buttons, badges) keep their white text."""
    def rule(m):
        sel, body = m.group(1), m.group(2)
        if re.search(r'background', body, re.I): return m.group(0)
        return sel + '{' + WHITE.sub(lambda w: 'color:var(--ly-hi,#fff)', body) + '}'
    return re.sub(r'([^{}]+)\{([^{}]*)\}', rule, css)

def light_overrides(html):
    out, seen = [], set()
    for m in re.finditer(r'\.((?:hover\\:)?)(text|bg|border|from|to)-([a-z]+)-(\d{2,3})((?:\\/\d{1,3})?)', html):
        hov, kind, col, shade, alpha = m.groups()
        if col not in PAL: continue
        key = m.group(0)
        if key in seen: continue
        seen.add(key); c700, c100, c300 = PAL[col]; sel = f'html.ly-light .{hov}{kind}-{col}-{shade}{alpha}' + (':hover' if hov else ''); s = int(shade)
        if kind == 'text' and s <= 400: out.append(f'{sel}{{color:{c700}}}')
        elif kind == 'bg' and s >= 800: out.append(f'{sel}{{background-color:{c100}}}')
        elif kind == 'border' and s >= 700: out.append(f'{sel}{{border-color:{c300}}}')
    return '\n'.join(out)

def page(pid):
    a, src = APPS[pid], json.load(open(R('programs.src.json'), encoding='utf-8'))
    p = next(x for x in src['programs'] if x['id'] == pid)
    h = read(R('apps', pid, 'base.html'))
    if 'const Hub = (() => {' in h:
        old = 'return { init, save, record, diagnose,'
        assert h.count(old) == 1, 'Hub return not found'
        h = h.replace(old, 'return { ad: () => A, init, save, record, diagnose,')
    # the Lyceum welcome replaces the Study Hub's first-run tour
    h = h.replace("if (!S.seenTour) { S.seenTour = true; save(); setTimeout(help, 600); }", "if (!S.seenTour) { S.seenTour = true; save(); }")
    # the app's own version chip and history follow programs.src.json; the shell shows What's new instead of the old pop-up
    def appver(m):
        v = json.loads(m.group(1)); v['version'] = p['version']; v['history'] = p['history']; v['showOnUpdate'] = False
        return 'window.APP_VER = ' + json.dumps(v, ensure_ascii=False) + ';</script>'
    h = re.sub(r'window\.APP_VER = (\{.*?\});</script>', appver, h, count=1, flags=re.S)
    h = re.sub(r'(window\.SP_CONF = \{"key": "[a-z]+", "brand": \[[^\]]*\], "ver": ")[0-9.]+"', lambda m: m.group(1) + p['version'] + '"', h, count=1)
    # theme variables in <style> blocks and style="" attributes
    h = re.sub(r'(<style[^>]*>)(.*?)(</style>)', lambda m: m.group(1) + white_rewrite(theme_rewrite(m.group(2))) + m.group(3), h, flags=re.S)
    h = re.sub(r'style="([^"]*)"', lambda m: 'style="' + (lambda c: c if re.search('background', c, re.I) else WHITE.sub('color:var(--ly-hi,#fff)', c))(theme_rewrite(m.group(1))) + '"', h)
    fallback = ':root{' + ''.join(f'--s{k}:{v};--s{k}r:{TRIP[k]};' for k, v in SLATE.items()) + '}'
    kvars = 'html.ly-on{--bg:var(--s950);--p1:var(--s900);--p2:var(--s900);--ln:var(--s800);--ln2:var(--s700);--tx:var(--s100);--mut:var(--s400);--acc:var(--ly-acc)}' if pid == 'chemmaster' else ''
    head = f'<style id="ly-vars">{fallback}{kvars}</style>' + (f'<style>{read(R("launcher", "fonts.css"))}</style>' if a.get('fonts') else '') + \
        f'<style id="ly-css">{read(R("shell", "lyceum-shell.css"))}</style><style id="ly-light">{light_overrides(h)}</style>'
    if a.get('client'): head += read(R('launcher', 'neutralino_client.html'))
    icon = 'data:image/png;base64,' + __import__('base64').b64encode(open(R('assets', 'icons', pid + '.png'), 'rb').read()).decode()
    cfg = dict(id=pid, name=p['name'], subject=a['subject'], course=a['course'], accent=a['accent'], accentLight=a['accentLight'], version=p['version'], tagline=p['tagline'],
               history=p['history'][:5], testModes=a['testModes'], homeMode=a['homeMode'], mirror=a.get('mirror'), icon=icon, iconSvg=read(R('assets', 'icons', pid + '.svg')), bootDelay=200)
    tail = f'<script>window.LY_CFG={json.dumps(cfg, ensure_ascii=False)};</script><script>{read(R("shell", "adapters", a["adapter"] + ".js"))}</script><script>{read(R("shell", "tour.js"))}</script><script>{read(R("shell", "mathin.js"))}</script><script>{read(R("shell", "lyceum-shell.js"))}</script>'
    # the labs: the shared lab screen plus this subject's labs (labs/lib/<subject>/*.js are bundled open-source libraries)
    labs = [R('labs', 'core.js')] + [R('labs', f) for f in sorted(os.listdir(R('labs'))) if re.fullmatch(LAB[pid] + r'(-\w+)?\.js', f)]
    if pid == 'staticsmaster': labs.append(R('labs', 'newton.js'))  # the coaster, rigid body and chaotic pendulum labs fit Dynamics too
    labs += [R('labs', f) for f in sorted(os.listdir(R('labs'))) if f.startswith('shared-')]  # in every subject
    for f in labs: assert '</script' not in read(f).lower(), f + ' has a </script> in it'
    head += f'<style id="labs-css">{read(R("labs", "core.css"))}</style>'
    # kept as plain text until a lab asks for it (LABS.u.lib), so it does not slow the start
    lib = R('labs', 'lib', LAB[pid])
    libs = [(f[:-3], read(os.path.join(lib, f))) for f in sorted(os.listdir(lib))] if os.path.isdir(lib) else []
    for n, x in libs: assert '</script' not in x.lower() and '<!--' not in x, n + ' cannot sit in a script tag'
    tail = ''.join(f'<script type="text/plain" id="lib-{n}">{x}</script>' for n, x in libs) + ''.join(f'<script>{read(f)}</script>' for f in labs) + ("<script>LABS.only(['st', 'dy'])</script>" if pid == 'staticsmaster' else '') + tail
    assert h.count('</head>') >= 1 and h.rfind('</body>') > 0
    # loading screen: the program's own layout stays hidden until the shell has built the new one
    head += ('<style id="ly-pre">html:not(.ly-ready) body>*:not(#ly-splash){visibility:hidden!important}'
             '#ly-splash{position:fixed;inset:0;z-index:99999;display:flex;flex-direction:column;gap:14px;align-items:center;justify-content:center;background:var(--ly-bg,#0b0d14);color:var(--ly-mut,#8b93a7);font:600 13px "IBM Plex Sans",system-ui,sans-serif;transition:opacity .3s ease}'
             '#ly-splash img{width:72px;height:72px;border-radius:18px;animation:lysp 1.4s ease-in-out infinite}'
             '@keyframes lysp{50%{transform:scale(.94);opacity:.75}}html.ly-ready #ly-splash{opacity:0;pointer-events:none}'
             '@media (prefers-reduced-motion:reduce){#ly-splash img{animation:none}}</style>'
             '<script>setTimeout(function(){document.documentElement.classList.add("ly-ready")},12000)</script>')
    splash = f'<div id="ly-splash" aria-hidden="true"><img src="{icon}" alt=""><span>{p["name"]}</span></div>'
    i = h.find('</head>'); h = h[:i] + head + h[i:]
    m = re.search(r'<body[^>]*>', h); h = h[:m.end()] + splash + h[m.end():]
    j = h.rfind('</body>'); h = h[:j] + tail + h[j:]
    return h, p

def build(pid, exe=True):
    h, p = page(pid)
    out = R('build', pid); shutil.rmtree(out, ignore_errors=True); os.makedirs(os.path.join(out, 'resources'))
    open(os.path.join(out, 'resources', 'index.html'), 'w', encoding='utf-8').write(h)
    shutil.copy(R('apps', pid, 'icon.png'), os.path.join(out, 'resources', 'icon.png'))
    cfg = json.load(open(R('apps', pid, 'neutralino.config.json'), encoding='utf-8'))
    cfg['version'] = p['version'] + '.0'
    cfg['nativeAllowList'] = ['storage.*', 'filesystem.readFile', 'filesystem.writeFile', 'filesystem.createDirectory', 'filesystem.getStats', 'os.getEnv', 'os.showSaveDialog', 'os.showOpenDialog', 'os.open', 'app.exit']
    cfg['modes']['window']['title'] = f"{p['name']} v{p['version']}"
    json.dump(cfg, open(os.path.join(out, 'neutralino.config.json'), 'w'), indent=2)
    print(pid, 'page', len(h), '->', out)
    if not exe: return
    neu_bin = os.environ.get('NEU_BIN')
    if neu_bin: shutil.copytree(neu_bin, os.path.join(out, 'bin'))
    subprocess.run([os.environ.get('NEU', 'neu'), 'build', '--embed-resources'], cwd=out, check=True)
    name = cfg['cli']['binaryName']; raw = os.path.join(out, 'dist', name, f'{name}-win_x64.exe')
    ico = os.path.join(out, 'icon.ico')
    from PIL import Image
    Image.open(R('assets', 'icons', pid + '.png')).convert('RGBA').save(ico, sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
    dest = R('downloads', pid, p['file'])
    subprocess.run(['node', R('tools', 'seticon.js'), raw, dest, ico, p['name'], p['version'], f"{p['name']}: {APPS[pid]['subject']}"], check=True)

if __name__ == '__main__':
    ids = [a for a in sys.argv[1:] if not a.startswith('--')] or list(APPS)
    for pid in ids: build(pid, exe='--no-exe' not in sys.argv)
