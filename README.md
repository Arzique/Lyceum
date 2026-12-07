<img src="assets/banner.png" alt="Lyceum: STEM Study Suite" width="100%">

# Lyceum: STEM Study Suite

Study programs for college math, science and engineering, each named for a founder of its field: **Euler** for mathematics (Pre-Calculus through Calculus III, with Differential Equations, College Algebra, Introductory Statistics and Fundamental Concepts of Math coming), **Newton** for physics, **Varignon** for engineering mechanics and **Kekulé** for organic chemistry. Each one works offline once it is downloaded, and the notes follow the standard textbooks (Stewart for calculus, Shankar for physics, Meriam & Kraige for mechanics) or, for organic chemistry, the topic outline of a standard first-semester course.

## The easy way: the Lyceum launcher

<img src="assets/icons/launcher.png" width="64" align="left">

**[Download the Lyceum launcher v2.0](https://github.com/Arzique/Sams-Math-and-Engineering-Programs/raw/main/downloads/launcher/Lyceum.exe)** (3.2 MB, Windows 10 or 11)

The launcher lists every program here and lets you choose which ones to install, open, update or remove. When a new version is published, it shows **Update** on that program, and it updates itself the same way. Every download is checked against the SHA-256 hash listed in [`programs.json`](programs.json) before anything on your computer is replaced.

<br clear="left">

## Programs

| | Program | Version | Updated | What it is | Download |
|---|---|---|---|---|---|
| <img src="assets/icons/calcmaster.png" width="40"> | **Euler** | v4.0 | 12/7/2026 | Mathematics from Pre-Calculus through Calculus III, following Stewart. Differential Equations, College Algebra, Introductory Statistics and Fundamental Concepts of Math coming soon. | [Windows (.exe)](https://github.com/Arzique/Sams-Math-and-Engineering-Programs/raw/main/downloads/calcmaster/Euler.exe) 6.8 MB |
| <img src="assets/icons/physicsmaster.png" width="40"> | **Newton** | v3.8 | 12/7/2026 | Physics 1 with lessons, exam prep by standard and a companion to Shankar. Physics 2 coming soon. | [Windows (.exe)](https://github.com/Arzique/Sams-Math-and-Engineering-Programs/raw/main/downloads/physicsmaster/Newton.exe) 4.4 MB |
| <img src="assets/icons/staticsmaster.png" width="40"> | **Varignon** | v3.1 | 12/7/2026 | Engineering Mechanics: Statics now, Dynamics coming soon. | [Windows (.exe)](https://github.com/Arzique/Sams-Math-and-Engineering-Programs/raw/main/downloads/staticsmaster/Varignon.exe) 4.3 MB |
| <img src="assets/icons/chemmaster.png" width="40"> | **Kekulé** | v1.4 | 12/7/2026 | Organic Chemistry I: drawn-structure practice, a timed practice exam, games and drills, notes and flashcards. General Chemistry and Organic Chemistry II coming soon. | [Windows (.exe)](https://github.com/Arzique/Sams-Math-and-Engineering-Programs/raw/main/downloads/chemmaster/Kekule.exe) 9.2 MB |

Every version is also kept on the [Releases page](https://github.com/Arzique/Sams-Math-and-Engineering-Programs/releases) and in the history of the [`downloads`](downloads) folder.

## Installing without the launcher

- **Windows:** download the .exe and double-click it. Windows may say "Windows protected your PC"; choose **More info**, then **Run anyway**. Programs installed through the launcher skip that warning.

Your progress is saved separately from the program file, so updating, moving or reinstalling a program keeps it.

## Latest changes

### Euler v4.0 (12/7/2026)
- CalcMaster is now Euler, a general math app. Pre-Calculus, Calculus I, II and III are here now; Differential Equations, College Algebra, Introductory Statistics and Fundamental Concepts of Math are on the start screen as coming soon
- Pre-Calculus, Calculus I and Calculus II now have every Calculus III feature: Home with progress by unit, a Course Map with key ideas, formulas, a worked example and common mistakes for every unit, Tests (four per course plus a final) in sample and randomized versions, guided Practice, timed Quizzes, Arcade games, Flashcards with spaced review, formula sheets by test, the Solver, the 3D Lab and Study together
- Fix: plain numbers typed into answer boxes (2.5, 10) no longer disappear when you click away

### Newton v3.8 (12/7/2026)
- PhysicsMaster Pro is now Newton, part of the Lyceum STEM Study Suite. Your progress carries over

### Varignon v3.1 (12/7/2026)
- MechanicsMaster is now Varignon, part of the Lyceum STEM Study Suite. Your progress carries over

### Kekulé v1.4 (12/7/2026)
- New question formats mixed into Practice and the practice exam: tap the atom, select all that apply, put in order, matching, fill in a reaction scheme, typed answers and spectrum reading (27 new question types, about 1,400 questions)
- Harder answer choices: wrong options now share the right formula or come from the realistic mistake (wrong regiochemistry, wrong face, stopping a step early, same-size molecules for boiling point and solubility)
- Systematic (IUPAC) names throughout, with the common name in parentheses only where it is widely used
- A Hint button on most questions, and explanations rewritten to say why this answer is right and the others are wrong, with drawn intermediates and highlighted atoms where it helps
- ChemMaster is now Kekulé, part of the Lyceum STEM Study Suite. Your progress carries over
- Fixes: Lindlar and Na/NH3 products now show cis and trans correctly; two mass-spectrum questions had two correct answers; cyclobutane-1,3-diols are no longer called meso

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
