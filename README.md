<img src="assets/banner.png" alt="Lyceum: STEM Study Suite" width="100%">

# Lyceum: STEM Study Suite

Study programs for college math, science and engineering, each named for a founder of its field: **Euler** for mathematics (Pre-Calculus through Calculus III, with Differential Equations, College Algebra, Introductory Statistics and Fundamental Concepts of Math coming), **Newton** for physics, **Varignon** for engineering mechanics and **Kekulé** for organic chemistry. Each one works offline once it is downloaded, and the notes follow the standard textbooks (Stewart for calculus, Shankar for physics, Meriam & Kraige for mechanics) or, for organic chemistry, the topic outline of a standard first-semester course.

## The easy way: the Lyceum launcher

<img src="assets/icons/launcher.png" width="64" align="left">

**[Download the Lyceum launcher v1.0.1](https://github.com/Arzique/Sams-Math-and-Engineering-Programs/raw/main/downloads/launcher/Lyceum.exe)** (3.2 MB, Windows 10 or 11)

The launcher lists every program here and lets you choose which ones to install, open, update or remove. When a new version is published, it shows **Update** on that program, and it updates itself the same way. Every download is checked against the SHA-256 hash listed in [`programs.json`](programs.json) before anything on your computer is replaced.

<br clear="left">

## Programs

| | Program | Version | Updated | What it is | Download |
|---|---|---|---|---|---|
| <img src="assets/icons/calcmaster.png" width="40"> | **Euler** | v1.0.4 | 12/8/2026 | Mathematics from Pre-Calculus through Calculus III, following Stewart. Differential Equations, College Algebra, Introductory Statistics and Fundamental Concepts of Math coming soon. | [Windows (.exe)](https://github.com/Arzique/Sams-Math-and-Engineering-Programs/raw/main/downloads/calcmaster/Euler.exe) 6.9 MB |
| <img src="assets/icons/physicsmaster.png" width="40"> | **Newton** | v1.0.4 | 12/8/2026 | Physics 1 with lessons, exam prep by standard and a companion to Shankar. Physics 2 coming soon. | [Windows (.exe)](https://github.com/Arzique/Sams-Math-and-Engineering-Programs/raw/main/downloads/physicsmaster/Newton.exe) 4.5 MB |
| <img src="assets/icons/staticsmaster.png" width="40"> | **Varignon** | v1.0.5 | 12/8/2026 | Engineering Mechanics: Statics now, Dynamics coming soon. | [Windows (.exe)](https://github.com/Arzique/Sams-Math-and-Engineering-Programs/raw/main/downloads/staticsmaster/Varignon.exe) 4.8 MB |
| <img src="assets/icons/chemmaster.png" width="40"> | **Kekulé** | v1.0.4 | 12/8/2026 | Organic Chemistry I: drawn-structure practice, a timed practice exam, games and drills, notes and flashcards. General Chemistry and Organic Chemistry II coming soon. | [Windows (.exe)](https://github.com/Arzique/Sams-Math-and-Engineering-Programs/raw/main/downloads/chemmaster/Kekule.exe) 9.7 MB |

Every version is also kept on the [Releases page](https://github.com/Arzique/Sams-Math-and-Engineering-Programs/releases) and in the history of the [`downloads`](downloads) folder.

## Installing without the launcher

- **Windows:** download the .exe and double-click it. Windows may say "Windows protected your PC"; choose **More info**, then **Run anyway**. Programs installed through the launcher skip that warning.

Your progress is saved separately from the program file, so updating, moving or reinstalling a program keeps it.

## Latest changes

### Euler v1.0.4 (12/8/2026)
- Your look and light or dark mode now reach every screen, including the subject picker, flashcards and the 3D lab panels; graphs keep a dark board in light mode so they stay readable
- The sidebar stays visible next to Study together, and narrow windows get a slim icon sidebar instead of hiding it
- Exit button in the top bar leaves the section you are in and goes back to Home

### Newton v1.0.4 (12/8/2026)
- Your look and light or dark mode now reach every screen, including the Book companion and Exam prep; diagrams keep a dark board in light mode so they stay readable
- The sidebar stays visible next to full-window screens like the book and Study together, and narrow windows get a slim icon sidebar instead of hiding it
- Exit button in the top bar leaves the section you are in and goes back to Home; Esc closes the book, library or exam prep

### Varignon v1.0.5 (12/8/2026)
- Your look and light or dark mode now reach every screen, including the Book companion, the Library and Exam prep; diagrams keep a dark board in light mode so they stay readable
- The sidebar stays visible next to full-window screens like the book and Study together, and narrow windows get a slim icon sidebar instead of hiding it
- Exit button in the top bar leaves the section you are in and goes back to Home; Esc closes the book, library or exam prep

### Kekulé v1.0.4 (12/8/2026)
- Your look and light or dark mode now reach every screen, including the course map and question figures; diagrams keep a dark board in light mode so they stay readable
- The sidebar stays visible next to Study together, and narrow windows get a slim icon sidebar instead of hiding it
- Exit button in the top bar leaves the section you are in and goes back to Home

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
