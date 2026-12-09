<img src="assets/banner.png" alt="Lyceum: STEM Study Suite" width="100%">

# Lyceum: STEM Study Suite

One app for college math, science and engineering, with a subject for each field, named for one of its founders: **Euler** for mathematics, **Newton** for physics, **Varignon** for engineering mechanics and **Kekulé** for organic chemistry. It works offline, keeps your progress on your computer, and the notes follow the standard textbooks (Stewart for calculus, Shankar for physics, Meriam & Kraige for mechanics) or, for organic chemistry, the topic outline of a standard first-semester course.

## Download Lyceum v1.0.1

<img src="assets/icons/launcher.png" width="64" align="left">

**[Windows installer](https://github.com/Arzique/lyceum/releases/download/lyceum-v1.0.1/Lyceum_1.0.1_x64-setup.exe)** (Windows 10 or 11) · [.msi](https://github.com/Arzique/lyceum/releases/download/lyceum-v1.0.1/Lyceum_1.0.1_x64_en-US.msi) · [macOS (.dmg)](https://github.com/Arzique/lyceum/releases/download/lyceum-v1.0.1/Lyceum_1.0.1_universal.dmg) · [Linux (.AppImage)](https://github.com/Arzique/lyceum/releases/download/lyceum-v1.0.1/Lyceum_1.0.1_amd64.AppImage) · [Linux (.deb)](https://github.com/Arzique/lyceum/releases/download/lyceum-v1.0.1/Lyceum_1.0.1_amd64.deb)

All files for this version are on its [release page](https://github.com/Arzique/lyceum/releases/tag/lyceum-v1.0.1).

<br clear="left">

- **Windows:** run the installer. It installs for your account only, so it does not need an administrator. Windows may say "Windows protected your PC" because the installer is not code-signed; choose **More info**, then **Run anyway**. Lyceum uses Microsoft Edge WebView2, which Windows 11 already has; on Windows 10 the installer adds it if it is missing.
- **macOS:** open the .dmg and drag Lyceum to Applications. The app is not signed with an Apple developer ID yet, so the first time, right-click Lyceum and choose **Open**.
- **Linux:** make the .AppImage executable and run it, or install the .deb.

The macOS and Linux versions are built from the same code but have not been tested as much as Windows.

## What's inside

Everything is in one window. The tabs at the top switch between **Home** and the four subjects (Ctrl+1 to Ctrl+5, or Ctrl+Tab); each subject keeps your place while you are in another one.

| | Subject | Field | Courses | Coming soon | Version |
|---|---|---|---|---|---|
| <img src="assets/icons/calcmaster.png" width="40"> | **Euler** | Mathematics | Pre-Calculus, Calculus I, Calculus II, Calculus III | Differential Equations, College Algebra, Introductory Statistics, Fundamental Concepts of Math | v1.0.1 |
| <img src="assets/icons/physicsmaster.png" width="40"> | **Newton** | Physics | Physics 1 | Physics 2 | v1.0.1 |
| <img src="assets/icons/staticsmaster.png" width="40"> | **Varignon** | Engineering Mechanics | Statics | Dynamics | v1.0.1 |
| <img src="assets/icons/chemmaster.png" width="40"> | **Kekulé** | Chemistry | Organic Chemistry I | General Chemistry, Organic Chemistry II | v1.0.1 |

- **Home** shows what to study next across every subject: where you left off, tests and assignments that are coming up with how ready you are, flashcards that are due and your weakest topics. Its buttons go straight to the review, practice or test prep.
- **Each subject** has the same sidebar: Home, Learn, Practice, Test and Tools, with lessons, worked examples, practice problems with diagrams and the equations they use, quizzes, flashcards, exam prep and games.
- **Settings** (the gear at the top right) has Appearance (six looks, dark or light or matching the system, a color for each subject, larger text, reduced motion, the classic layout), Your data (back up and restore everything in one file) and About (versions and what is new).

## It works like an app, not a web page

- Its own title bar with minimize, maximize and close, and the window reopens at the size and place you left it.
- No browser right-click menu (text boxes keep cut, copy and paste), no zooming the page by accident, no selecting the whole screen when you drag, no rubber-band bounce, no reload or back keys.
- Saving a backup or an export opens the system's own Save dialog; restoring opens its Open dialog.
- Offline by default: nothing is sent anywhere. Lyceum only looks for updates when you press **Check for updates** in Settings > About, or after you turn on checking at start.
- A second launch brings the open window to the front instead of starting another copy.

## Your progress

Lyceum saves as you go, in a Lyceum folder in your user profile (`%LOCALAPPDATA%\Lyceum` on Windows, `~/Library/Application Support/Lyceum` on macOS, `~/.local/share/Lyceum` on Linux). **Settings > Your data** shows the folder, saves a backup of all four subjects in one file and restores it, for example on another computer. Updating or reinstalling Lyceum keeps your progress.

### Coming from the separate programs

Before the Lyceum app (v1.0.0), each subject was its own program (Euler.exe, Newton.exe, Varignon.exe, Kekule.exe) with a launcher. Their releases were numbered 1.0.x at the time and are now listed as 0.x.y. The first time the Lyceum app starts, it finds the progress those programs left on the computer (in the launcher's install folder, and in Downloads, Desktop and Documents) and copies it in; the programs themselves are not changed. If you kept them somewhere else, use **Settings > Your data > Choose a folder…** and pick the folder that has the old program in it. Backups made with **Back up progress** in an old program restore in Lyceum too. Once everything is there, you can delete the old programs and the launcher.

## Latest changes

### Lyceum v1.0.1 (12/9/2026)
- New Home: a subject strip, a Coming up agenda and a What's new board
- Optional sync across computers through a OneDrive, Dropbox or iCloud folder, with profiles (Settings, Your data)
- Varignon: Beam diagrams. Newton: energy bar charts and concept checks. Kekulé: Mechanism arrows and Synthesis roadmap
- Fixes across the subjects: subscripts in Practice, all four Stuck? steps, readable diagram labels, Kekulé's Topic list, Euler's Pre-Calculus tile
- Newton: course outcomes in Practice and Add a test, Equations used in Exam prep
- Keyboard shortcuts match the new layout in every subject, and keys pressed while the title bar has focus reach the subject on screen
- Show components in Newton and Varignon Practice now draws x and y components
- Euler: new Grapher tool

### Euler v1.0.1 (12/9/2026)
- Tools: new Grapher (f, g, f′, tangent line, area between a and b, sliders)
- Pre-Calculus tile: the course line fits on one line
- Keyboard: 1 to 5 open the sidebar sections (Home, Learn, Practice, Test, Tools), / opens the same search as Ctrl K, ? lists the shortcuts, F toggles the new focus mode

### Newton v1.0.1 (12/9/2026)
- Energy bar charts and concept checks beside the simulations
- Practice and Add a test: pick a course outcome (p01 to p17)
- Exam prep: Equations used under each problem, plus formula sheets by standard
- Practice: subscripts show as subscripts (T_left reads T with a subscript left) in labels, Given & required and equations
- Practice: the Stuck? steps show all four (Setup & equations and Full solution were hidden)
- Practice: diagram labels are never smaller than 11 px
- Practice: answer boxes say "answer" instead of a cut-off hint
- Practice: Show components now splits each angled force into dashed x and y components, and is greyed out when a diagram has none
- Practice: subscripts in diagram labels too
- Keyboard: 1 to 5 open the sidebar sections (Home, Learn, Practice, Test, Tools), / opens the same search as Ctrl K, ? lists the shortcuts, F toggles the new focus mode

### Varignon v1.0.1 (12/9/2026)
- Beam diagrams: sketch the shear and moment diagrams for a random beam and get them checked
- Practice: subscripts show as subscripts (P_slip, μs, Ī_x) in labels, Given & required and equations
- Practice: the Stuck? steps show all four, numbered 1 to 4 (Setup & equations and Full solution were hidden)
- Practice: diagram labels and dimensions are never smaller than 11 px
- Practice: answer boxes say "answer" instead of a cut-off hint
- Practice: Show components now splits each angled force into dashed x and y components, and is greyed out when a diagram has none
- Practice: subscripts in diagram labels too (M_c)
- Keyboard: 1 to 5 open the sidebar sections (Home, Learn, Practice, Test, Tools), / opens the same search as Ctrl K, ? lists the shortcuts, F toggles the new focus mode

### Kekulé v1.0.1 (12/9/2026)
- Activities: Mechanism arrows (curved-arrow practice) and Synthesis roadmap (plan a route, fill the map)
- Practice: the Topic list is filled the first time you open Practice
- Keyboard: 1 to 5 open the sidebar sections (Home, Learn, Practice, Test, Tools), / opens the same search as Ctrl K, ? lists the shortcuts, F toggles the new focus mode

Each subject's full history is in **Settings > About** in Lyceum, and inside the subject (click the version number).

## Building Lyceum

Lyceum is a [Tauri 2](https://tauri.app) app. The subjects are HTML pages; a small Rust program gives them a window, saving, files and dialogs.

You need [Rust](https://rustup.rs), [Node.js](https://nodejs.org) 18 or later and [Python](https://www.python.org) 3, plus the [Tauri prerequisites](https://tauri.app/start/prerequisites/) for your system (WebView2 on Windows, Xcode command line tools on macOS, WebKitGTK on Linux). Then:

```
npm install
npm run dev      # run Lyceum from the source, rebuilding the pages first
npm run build    # make the installers in src-tauri/target/release/bundle/
```

Both run `tools/build_suite.py` first, which writes the pages to `build/suite/`. [`docs/PUBLISHING.md`](https://github.com/Arzique/lyceum/blob/main/docs/PUBLISHING.md) explains how a new version is published.

## How this repository works

| Path | What it is |
|---|---|
| `apps/<id>/base.html` | Each subject's page: Euler (`calcmaster`), Newton (`physicsmaster`), Varignon (`staticsmaster`), Kekulé (`chemmaster`) |
| `shell/` | The shared frame inside every subject: sidebar, Today, tests and assignments, Ctrl+K search, Appearance, backups, What's new |
| `suite/` | The Lyceum window (`index.src.html`: title bar, Home, Settings), the bridge that runs each subject inside it (`bridge.js`) and the native-feel rules (`native.js`) |
| `src-tauri/` | The Tauri app: window, saving, files, dialogs, links, and copying progress from the separate programs |
| `tools/` | `build_suite.py` builds the pages; `make_manifest.py` and `make_readme.py` write `programs.json` and this README |
| `programs.src.json` | Versions and change notes for Lyceum and each subject (hand-edited) |
| `programs.json` | Generated from it: what Check for updates reads |
| `.github/workflows/lyceum-app.yml` | Builds the installers for Windows, macOS and Linux, and publishes a release for each new version |
| `assets/` | Icons and artwork |
| `downloads/`, `launcher/` | The separate programs and launcher from before the Lyceum app, kept for computers that still have them; they are no longer updated |
