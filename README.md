<img src="assets/banner.png" alt="Sam's Math & Engineering Programs" width="100%">

# Sam's Math & Engineering Programs

Study programs for college math, science and engineering courses: calculus from precalculus through Calculus III, physics, organic chemistry, and engineering mechanics. Each one works offline once it is downloaded, and the notes follow the standard textbooks (Stewart for calculus, Shankar for physics, Meriam & Kraige for mechanics) or, for organic chemistry, the topic outline of a standard first-semester course.

## The easy way: the launcher

<img src="assets/icons/launcher.png" width="64" align="left">

**[Download Sam's Programs Launcher v1.0](https://github.com/Arzique/Sams-Math-and-Engineering-Programs/raw/main/downloads/launcher/SamsProgramsLauncher.exe)** (3.1 MB, Windows 10 or 11)

The launcher lists every program here and lets you choose which ones to install, open, update or remove. When a new version is published, it shows **Update** on that program, and it updates itself the same way. Every download is checked against the SHA-256 hash listed in [`programs.json`](programs.json) before anything on your computer is replaced.

<br clear="left">

## Programs

| | Program | Version | Updated | What it is | Download |
|---|---|---|---|---|---|
| <img src="assets/icons/calcmaster.png" width="40"> | **CalcMaster** | v3.2 | 12/6/2026 | Pre-Calculus, Calculus I, Calculus II and Calculus III in one program, following Stewart. | [Windows (.exe)](https://github.com/Arzique/Sams-Math-and-Engineering-Programs/raw/main/downloads/calcmaster/CalcMaster.exe) 6.7 MB |
| <img src="assets/icons/physicsmaster.png" width="40"> | **PhysicsMaster Pro** | v3.7 | 12/5/2026 | Physics 1 with lessons, exam prep by standard and a companion to Shankar. Physics 2 coming soon. | [Windows (.exe)](https://github.com/Arzique/Sams-Math-and-Engineering-Programs/raw/main/downloads/physicsmaster/PhysicsMasterPro.exe) 4.4 MB |
| <img src="assets/icons/staticsmaster.png" width="40"> | **MechanicsMaster** | v3.0 | 12/2/2026 | Engineering Mechanics: Statics now, Dynamics coming soon. | [Windows (.exe)](https://github.com/Arzique/Sams-Math-and-Engineering-Programs/raw/main/downloads/staticsmaster/MechanicsMaster.exe) 4.3 MB |
| <img src="assets/icons/chemmaster.png" width="40"> | **ChemMaster** | v1.3 | 12/6/2026 | Organic Chemistry I: drawn-structure practice, a timed practice exam, games and drills, notes and flashcards. General Chemistry and Organic Chemistry II coming soon. | [Windows (.exe)](https://github.com/Arzique/Sams-Math-and-Engineering-Programs/raw/main/downloads/chemmaster/ChemMaster.exe) 8.0 MB |

Every version is also kept on the [Releases page](https://github.com/Arzique/Sams-Math-and-Engineering-Programs/releases) and in the history of the [`downloads`](downloads) folder.

## Installing without the launcher

- **Windows:** download the .exe and double-click it. Windows may say "Windows protected your PC"; choose **More info**, then **Run anyway**. Programs installed through the launcher skip that warning.

Your progress is saved separately from the program file, so updating, moving or reinstalling a program keeps it.

## Latest changes

### CalcMaster v3.2 (12/6/2026)
- Calculus III final exam: the Final exam tab now gives a 26-problem, 200-point review set with one problem for each learning outcome on a typical final exam review (Chapters 12 to 16), with new numbers every time
- New library pages: Calculus III Final Exam Review (every outcome linked to its notes with a Practice button) and Calculus III Final Exam Formula Sheet (the full sheet plus what it leaves out)
- Three new practice types: a sphere’s center and radius by completing the square; derivatives and integrals of vector functions; normal vector, parallel plane and perpendicular line

### PhysicsMaster Pro v3.7 (12/5/2026)
- Study together can now host Exam 6 with its real numbers (the past-exam list stopped at Exam 5)

### MechanicsMaster v3.0 (12/2/2026)
- StaticsMaster Studio is now MechanicsMaster: Engineering Mechanics, with Statics on the start screen and Dynamics coming soon
- Study together: share codes and hosted sessions, the same as CalcMaster and PhysicsMaster Pro
- Removed the design-project module and Project Studio
- Class-specific references removed so any student can use it

### ChemMaster v1.3 (12/6/2026)
- Challenge level: about 420 harder questions in 10 new types, marked with a red Challenge tag
- New challenge types: three chirality centers, stereoisomer counts with meso, E/Z and pseudoasymmetric centers, full stereochemical names, substituent effects on acidity, SN1 and E1 with carbocation rearrangements, stereospecific E2 (E or Z from one diastereomer), multistep sequences forward and backward, structure from IR plus 1H and 13C NMR for larger aromatic compounds, and counting halogenation products with stereoisomers
- Level filter in Practice (All, Standard, Challenge), a Difficulty option in the practice exam, a Challenge only mode in Reaction Rush and a Challenge mode card in Activities
- Course Map chapters with challenge questions get a Challenge questions button, and the home page suggests the challenge set once you pass 75%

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
