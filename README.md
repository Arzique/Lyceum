<img src="assets/banner.png" alt="Lyceum: STEM Study Suite" width="100%">

# Lyceum: STEM Study Suite

One app for college math, science and engineering, with a subject for each field, named for one of its founders: **Euler** for mathematics, **Newton** for physics, **Varignon** for engineering mechanics and **Kekulé** for organic chemistry. It works offline, keeps your progress on your computer, and the notes follow the standard textbooks (Stewart for calculus, Shankar and Young & Freedman for physics, Meriam & Kraige for statics and dynamics) or, for organic chemistry, the topic outline of a standard first-semester course.

## Download

<a href="https://github.com/Arzique/lyceum/releases/latest/download/Lyceum-Windows-Setup.exe"><img src="assets/buttons/download-windows.svg" alt="Download Lyceum for Windows" height="56"></a>
<a href="https://github.com/Arzique/lyceum/releases/latest/download/Lyceum-Mac.dmg"><img src="assets/buttons/download-mac.svg" alt="Download Lyceum for macOS" height="56"></a>
<a href="https://github.com/Arzique/lyceum/releases/latest/download/Lyceum-Linux.AppImage"><img src="assets/buttons/download-linux.svg" alt="Download Lyceum for Linux" height="56"></a>

The buttons always get the newest version (now **v1.2.0**, 12/18/2026). Also available: [Windows .msi](https://github.com/Arzique/lyceum/releases/latest/download/Lyceum-Windows.msi) · [Linux .deb](https://github.com/Arzique/lyceum/releases/latest/download/Lyceum-Linux.deb) · [Linux .rpm](https://github.com/Arzique/lyceum/releases/latest/download/Lyceum-Linux.rpm) · [all releases](https://github.com/Arzique/lyceum/releases)

### Installing

- **Windows 10 or 11:** run `Lyceum-Windows-Setup.exe`. It installs for your account only, so it does not need an administrator. Windows may say "Windows protected your PC" because the installer is not code-signed; choose **More info**, then **Run anyway**. Lyceum uses Microsoft Edge WebView2, which Windows 11 already has; on Windows 10 the installer adds it if it is missing.
- **macOS 10.15 or later** (Intel and Apple silicon): open `Lyceum-Mac.dmg` and drag Lyceum to Applications, then open it. Lyceum is not signed with a paid Apple Developer ID, so the first time macOS says it could not verify Lyceum. Choose **Done**, open **System Settings > Privacy & Security**, scroll down and click **Open Anyway** next to Lyceum, then confirm. (On macOS 14 or earlier you can instead right-click Lyceum and choose **Open**.) You only do this once; updates open normally.
- **Linux** (64-bit Intel/AMD): make `Lyceum-Linux.AppImage` executable (right-click > Properties > *Allow executing as program*, or `chmod +x Lyceum-Linux.AppImage`) and run it. If it does not start, install FUSE 2 (`sudo apt install libfuse2`, or `libfuse2t64` on Ubuntu 24.04 and later). On Debian or Ubuntu you can install the `.deb` instead, and on Fedora or openSUSE the `.rpm`.

### Updates

Lyceum updates itself on all three systems. **Settings > About > Check for updates** looks for a new version (or turn on *Check for updates when Lyceum starts*), and **Update now** downloads it, checks its signature, installs it and restarts Lyceum, with your progress kept. The AppImage replaces itself; the .deb and .rpm ask for your password, as any system package does. Lyceum only installs updates signed with the project's key.

## What's inside

Everything is in one window. The tabs at the top switch between **Home** and the four subjects (Ctrl+1 to Ctrl+5, or Ctrl+Tab; ⌘1 to ⌘5 on a Mac); each subject keeps your place while you are in another one.

| | Subject | Field | Courses | Coming soon |
|---|---|---|---|---|
| <img src="assets/icons/calcmaster.png" width="40"> | **Euler** | Mathematics | Pre-Calculus, Calculus I, Calculus II, Calculus III, Differential Equations | College Algebra, Introductory Statistics, Fundamental Concepts of Math |
| <img src="assets/icons/physicsmaster.png" width="40"> | **Newton** | Physics | Physics 1, Physics 2 | – |
| <img src="assets/icons/staticsmaster.png" width="40"> | **Varignon** | Engineering Mechanics | Statics, Dynamics | – |
| <img src="assets/icons/chemmaster.png" width="40"> | **Kekulé** | Chemistry | Organic Chemistry I, General Chemistry, Organic Chemistry II, Inorganic Chemistry | – |

- **Home** has a search box that finds any chapter in any subject (Ctrl+F or /), and shows what to study next across every subject: where you left off, tests and assignments that are coming up with how ready you are, flashcards that are due and your weakest topics. Its buttons go straight to the review, practice or test prep.
- **Each subject** has the same sidebar: Home, Learn, Practice, Test and Tools, with lessons, worked examples, practice problems with diagrams and the equations they use, quizzes, flashcards, exam prep and games.
- **The side panel** on the right of each subject is a slim rail of tools (calculator, equations and more) that open one at a time; **Customize** picks which tools show, their order and when the panel opens.
- **Chapter notes** read like a short textbook, with labelled figures and worked examples, and end with a button to practice that chapter.
- **Settings** (the gear at the top right) has Appearance (six looks, dark or light or matching the system, a color for each subject, larger text, reduced motion, the classic layout), Your data (back up and restore everything in one file) and About (versions and what is new).

## It works like an app, not a web page

- On Windows and Linux it has its own title bar with minimize, maximize and close; on a Mac it uses the standard window buttons and menu. The window reopens at the size and place you left it.
- No browser right-click menu (text boxes keep cut, copy and paste), no zooming the page by accident, no selecting the whole screen when you drag, no rubber-band bounce, no reload or back keys.
- Saving a backup or an export opens the system's own Save dialog; restoring opens its Open dialog.
- Offline by default: nothing is sent anywhere. Lyceum only looks for updates when you press **Check for updates** in Settings > About, or after you turn on checking at start.
- A second launch brings the open window to the front instead of starting another copy.

## Your progress

Lyceum saves as you go, in a Lyceum folder in your user profile (`%LOCALAPPDATA%\Lyceum` on Windows, `~/Library/Application Support/Lyceum` on macOS, `~/.local/share/Lyceum` on Linux). **Settings > Your data** shows the folder, saves a backup of all four subjects in one file and restores it, for example on another computer. Updating or reinstalling Lyceum keeps your progress.

### Coming from the separate programs

Before the Lyceum app (v1.0.0), each subject was its own program (Euler.exe, Newton.exe, Varignon.exe, Kekule.exe) with a launcher. Their releases were numbered 1.0.x at the time and are now listed as 0.x.y. The first time the Lyceum app starts, it finds the progress those programs left on the computer (in the launcher's install folder, and in Downloads, Desktop and Documents) and copies it in; the programs themselves are not changed. If you kept them somewhere else, use **Settings > Your data > Choose a folder…** and pick the folder that has the old program in it. Backups made with **Back up progress** in an old program restore in Lyceum too. Once everything is there, you can delete the old programs and the launcher.

## Latest changes

### Lyceum v1.2.0 (12/18/2026)
- Four new courses: Differential Equations in Euler, and General Chemistry, Organic Chemistry II and Inorganic Chemistry in Kekulé
- Each one is a full course, not a preview: chapter notes with drawn figures, practice by chapter and topic, a timed practice exam scored by chapter, flashcards on the same review schedule as everything else, a reference sheet and side panel, and its own activities
- Kekulé now holds four courses side by side, with its own progress, flashcards and practice bank for each; switch from the header at any time
- Thirteen new typed drills, including balance it, name the compound, molar mass sprint, oxidation numbers, pH sprint, d-electron count and bond order sprint
- Two new arcade games in Euler: Name that phase portrait and Pick the method
- Typed answers now accept any sensibly rounded number, show the unit they want, and reveal a readable answer when you get one wrong

### Euler v1.2.0 (12/18/2026)
- New course: Differential Equations, with 12 units and 46 topic pages of notes and figures, 52 randomized problem types, sample and randomized tests plus a final, quizzes, flashcards and a formula sheet
- Two new arcade games: Name that phase portrait and Pick the method
- Problems can now show matrices and vector fields
- Course structure and topic coverage follow Jiří Lebl's open-licensed Notes on Diffy Qs, credited on the course page

### Newton v1.1.1 (12/17/2026)
- Subject color now changes Newton's icon and accents
- Due flashcards clear as you review; tests remember their course
- Sentence-case labels in Exam prep, Arcade and Learn; readable light mode values
- More chapter notes for Physics 1 and Physics 2

### Varignon v1.1.1 (12/17/2026)
- Subject color now changes Varignon's icon and accents
- Readable text on the blue buttons; correct breadcrumb in the Library and Exam prep
- Calmer Library and Exam prep labels
- More chapter notes for Statics and Dynamics

### Kekulé v1.2.0 (12/18/2026)
- Three new courses: General Chemistry (19 chapters, about 6,700 questions), Organic Chemistry II (9 chapters, about 2,600 questions) and Inorganic Chemistry (11 chapters, about 2,500 questions)
- Each course has its own chapter notes, practice bank, practice exam, flashcards, reference sheet and activities, and keeps its own progress; switch courses from the header
- New typed drills: balance it, name the compound, write the formula, molar mass sprint, electron configurations, oxidation numbers, counting electrons, pH sprint, counting π electrons, carbon count, d-electron count, counting unpaired electrons and a bond order sprint
- A full periodic-table molar mass calculator, data tables inside practice questions, and synthesis puzzles with drawn reaction schemes
- Fixes: typed numeric answers in Inorganic were compared as text, so a correctly rounded answer could be marked wrong; General Chemistry revealed unrounded answers such as -332.29999999999995; two question types produced nothing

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
| `shell/` | The shared frame inside every subject: sidebar, Today, tests and assignments, Ctrl+K (⌘K) search, Appearance, backups, What's new |
| `suite/` | The Lyceum window (`index.src.html`: title bar, Home, Settings), the bridge that runs each subject inside it (`bridge.js`) and the native-feel rules (`native.js`) |
| `src-tauri/` | The Tauri app: window, saving, files, dialogs, links, and copying progress from the separate programs |
| `tools/` | `build_suite.py` builds the pages; `make_manifest.py` and `make_readme.py` write `programs.json` and this README |
| `programs.src.json` | Versions and change notes for Lyceum and each subject (hand-edited) |
| `programs.json` | Generated from it: what Check for updates reads |
| `.github/workflows/lyceum-app.yml` | Builds the installers for Windows, macOS and Linux, opens each once for a screenshot, and publishes a release for each new version (`tools/make_release.py` names the files and writes the update file, `latest.json`) |
| `assets/` | Icons and artwork |
| `downloads/`, `launcher/` | The separate programs and launcher from before the Lyceum app, kept for computers that still have them; they are no longer updated |
