"""Write README.md from programs.json. usage: python tools/make_readme.py"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
M = json.load(open(os.path.join(ROOT, 'programs.json'), encoding='utf-8')); R = 'https://github.com/' + M['repo']; L = M['launcher']
mb = lambda n: f"{n/1048576:.1f} MB"
rows = '\n'.join(f"| <img src=\"{p['icon']}\" width=\"40\"> | **{p['name']}** | v{p.get('release', p['version'])} | {p['date']} | {p['tagline']} | [Windows (.exe)]({p['windows']['latest']}) {mb(p['windows']['size'])}" + ''.join(f"<br>[{o['label']}]({o['latest']})" for o in p['other']) + " |" for p in M['programs'])
news = '\n\n'.join(f"### {p['name']} v{p['history'][0]['v']} ({p['history'][0]['date']})\n" + '\n'.join('- ' + x for x in p['history'][0]['items']) for p in M['programs'])
readme = f'''<img src="assets/banner.png" alt="Lyceum: STEM Study Suite" width="100%">

# Lyceum: STEM Study Suite

Study programs for college math, science and engineering, each named for a founder of its field: **Euler** for mathematics (Pre-Calculus through Calculus III, with Differential Equations, College Algebra, Introductory Statistics and Fundamental Concepts of Math coming), **Newton** for physics, **Varignon** for engineering mechanics and **Kekulé** for organic chemistry. Each one works offline once it is downloaded, and the notes follow the standard textbooks (Stewart for calculus, Shankar for physics, Meriam & Kraige for mechanics) or, for organic chemistry, the topic outline of a standard first-semester course.

## The easy way: the Lyceum launcher

<img src="assets/icons/launcher.png" width="64" align="left">

**[Download the Lyceum launcher v{L.get('release', L['version'])}]({L['latest']})** ({mb(L['size'])}, Windows 10 or 11)

The launcher lists every program here and lets you choose which ones to install, open, update or remove. When a new version is published, it shows **Update** on that program, and it updates itself the same way. Every download is checked against the SHA-256 hash listed in [`programs.json`](programs.json) before anything on your computer is replaced.

<br clear="left">

## Programs

| | Program | Version | Updated | What it is | Download |
|---|---|---|---|---|---|
{rows}

Every version is also kept on the [Releases page]({R}/releases) and in the history of the [`downloads`](downloads) folder.

## Installing without the launcher

- **Windows:** download the .exe and double-click it. Windows may say "Windows protected your PC"; choose **More info**, then **Run anyway**. Programs installed through the launcher skip that warning.

Your progress is saved separately from the program file, so updating, moving or reinstalling a program keeps it.

## Latest changes

{news}

Full history for each program is in **What's new** in the launcher and inside each app (click the version number).

## How this repository works

| Path | What it is |
|---|---|
| `programs.json` | The list the launcher reads: each program's version, notes, download URL, size and SHA-256 |
| `programs.src.json` | The hand-edited source for `programs.json` |
| `downloads/` | The current file for each program |
| `launcher/` | The launcher's page (one HTML file, run by [Neutralinojs](https://neutralino.js.org)) |
| `assets/` | Icons and artwork |
| `tools/` | Scripts that build the manifest and README, assemble the launcher and set the Windows icons |
| `docs/PUBLISHING.md` | Steps for publishing a new version |
'''
open(os.path.join(ROOT, 'README.md'), 'w', encoding='utf-8').write(readme); print('wrote README.md')
