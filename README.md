<img src="assets/banner.png" alt="Sam's Math & Engineering Programs" width="100%">

# Sam's Math & Engineering Programs

Study programs I built for my college math, physics and engineering classes. Each one works offline once it is downloaded.

## The easy way: the launcher

<img src="assets/icons/launcher.png" width="64" align="left">

**[Download Sam's Programs Launcher v1.0](https://github.com/Arzique/Sams-Math-and-Engineering-Programs/releases/download/launcher-v1.0/SamsProgramsLauncher.exe)** (3.1 MB, Windows 10 or 11)

The launcher lists every program here and lets you choose which ones to install, open, update or remove. When a new version is published, it shows **Update** on that program, and it updates itself the same way. Every download is checked against the SHA-256 hash listed in [`programs.json`](programs.json) before anything on your computer is replaced.

<br clear="left">

## Programs

| | Program | Version | Updated | What it is | Download |
|---|---|---|---|---|---|
| <img src="assets/icons/calcmaster.png" width="40"> | **CalcMaster** | v3.0 | 12/2/2026 | Pre-Calculus, Calculus I, Calculus II and Calculus III in one program. | [Windows (.exe)](https://github.com/Arzique/Sams-Math-and-Engineering-Programs/releases/download/calcmaster-v3.0/CalcMaster.exe) 6.5 MB |
| <img src="assets/icons/physicsmaster.png" width="40"> | **PhysicsMaster Pro** | v3.3 | 12/2/2026 | Physics I practice, exam prep by standard and a companion to Shankar. | [Windows (.exe)](https://github.com/Arzique/Sams-Math-and-Engineering-Programs/releases/download/physicsmaster-v3.3/PhysicsMasterPro.exe) 4.1 MB<br>[Android app (.apk)](https://github.com/Arzique/Sams-Math-and-Engineering-Programs/releases/download/physicsmaster-v3.3/PhysicsMaster.apk)<br>[Browser version (.html)](https://github.com/Arzique/Sams-Math-and-Engineering-Programs/releases/download/physicsmaster-v3.3/PhysicsMaster_Pro.html) |
| <img src="assets/icons/staticsmaster.png" width="40"> | **StaticsMaster Studio** | v2.2 | 11/17/2026 | Engineering Mechanics I: Statics, from force vectors to trusses. | [Windows (.exe)](https://github.com/Arzique/Sams-Math-and-Engineering-Programs/releases/download/staticsmaster-v2.2/StaticsMasterStudio.exe) 4.2 MB |

Older versions are on the [Releases page](https://github.com/Arzique/Sams-Math-and-Engineering-Programs/releases).

## Installing without the launcher

- **Windows:** download the .exe and double-click it. Windows may say "Windows protected your PC"; choose **More info**, then **Run anyway**. Programs downloaded through the launcher skip that warning.
- **Android (PhysicsMaster):** open the .apk on the phone and allow installs from that app when asked. New versions install over old ones and keep your progress.
- **Any computer (PhysicsMaster):** open the .html file in a web browser.

Your progress is saved separately from the program file, so updating, moving or reinstalling a program keeps it.

## Latest changes

### CalcMaster v3.0 (12/2/2026)
- Now CalcMaster: one program for Pre-Calculus, Calculus I, Calculus II and Calculus III, with a start screen to pick the subject and a switch button in the header
- Library for every subject with the full Obsidian vault notes: hub, unit and topic pages, linked the same way as the vault, plus the Alpha to Omega symbol reference
- New Calculus III library written from the MAT224 lecture notes and formula sheets: 12 units, 55 topic pages, 428 worked problems and 7 reference pages
- Worked example banks with each solution hidden until you open it, search across the notes, and spaced-repetition flashcards built from every page
- 106 new randomized checked problem types for Pre-Calculus, Calculus I and Calculus II
- Formula sheet tab follows the subject you are studying; Calculus III sections link to their full notes and back

### PhysicsMaster Pro v3.3 (12/2/2026)
- Two new exam standards: p16 Bernoulli (narrowing pipes, Torricelli tank jets, Venturi meters) and p17 Heat (metal in water, melting ice, heating ice through its melting point)
- Both are in the standards list, mock exams, Study together sessions and status tracking, with solutions in the Given, Req'd, algebra and numbers layout

### StaticsMaster Studio v2.2 (11/17/2026)
- Drawings of the actual objects in 30 practice problems
- 13 book-level problems for resultants, equilibrium, centroids, method of joints and method of sections
- Test prep option that weights the emphasized outcomes

Full history for each program is in its **What's new** in the launcher and inside the app (click the version number).

## How this repository works

| Path | What it is |
|---|---|
| `programs.json` | The list the launcher reads: each program's version, notes, download URL, size and SHA-256 |
| `programs.src.json` | The hand-edited source for `programs.json` |
| `launcher/` | The launcher's page (one HTML file, run by [Neutralinojs](https://neutralino.js.org)) |
| `assets/` | Icons and artwork |
| `tools/` | Scripts that build the manifest, assemble the launcher and set the Windows icons |
| `docs/PUBLISHING.md` | Steps for publishing a new version |

The program files themselves live in GitHub Releases, one release per program version (for example `calcmaster-v3.0`).
