# Publishing a new version

Since v1.0.0 (December 2026), Lyceum is one app built with [Tauri 2](https://tauri.app). Euler, Newton, Varignon and Kekulé are sections of it, so there is one version to publish: Lyceum's. Each subject still keeps its own version number and change notes, which show inside the subject and in Settings > About.

## Version numbers

- **Lyceum** uses `major.minor.patch`, starting at `1.0.0` with the app. The separate programs' and launcher's earlier `1.0.x` releases were renumbered `0.x.y` (Euler 0.5.x, Newton 0.4.x, Varignon 0.5.x, Kekulé 0.2.x, launcher 0.3.x). A normal update raises the patch number: `1.0.1`, `1.0.2`, ...
- The version is written in four places, which must match: `programs.src.json` (`suite.version`), `src-tauri/tauri.conf.json`, `src-tauri/Cargo.toml` and `package.json`. `tools/build_suite.py` stops with a message if they do not.
- **A subject** started again at `1.0.0` with the app; one that changed also gets a patch bump in `programs.src.json` (its `version` and a new entry at the top of its `history`), as before.

## Steps

1. **Change the code.** Subject pages are `apps/<id>/base.html`; the frame inside each subject is `shell/`; the Lyceum window (title bar, Home, Settings) is `suite/index.src.html`; the native side is `src-tauri/src/lib.rs`.

2. **Update `programs.src.json`:** raise `suite.version` and add an entry at the top of `suite.history` (`v`, `date`, `items`). Do the same for each subject that changed. Then set the same Lyceum version in `src-tauri/tauri.conf.json`, `src-tauri/Cargo.toml` and `package.json`.

3. **Try it:** `npm run dev` runs Lyceum from the source. To check a page in a browser instead, run `python tools/build_suite.py` and open `build/suite/index.html` through a local web server (for example `python -m http.server` in `build/suite`); outside the app it runs against a simulated system.

3b. **Remake the Home search index** if any chapter text changed: `python tools/build_suite.py --no-search`, then `node tools/build_search_index.mjs` (needs Playwright; with a global install prefix `NODE_PATH=$(npm root -g)`). It opens each built subject, asks its adapter (`LY_AD.index()`) for every chapter in every ready course and writes `suite/search-index.json`, which ships next to Home. `build_suite.py` prints a WARNING when the index is older than a subject's chapters, and stops if a subject has none. Home also refreshes a subject's part of the index from the subject itself whenever it is open.

4. **Regenerate `programs.json` and the README:**

   ```
   python tools/make_manifest.py <commit of the files in downloads/>
   python tools/make_readme.py
   ```

   The commit argument only pins the download links of the old separate programs (see below); keep the one already in `programs.json` unless `downloads/` changed.

5. **Commit on a branch and open a pull request.** The **Build the Lyceum app** workflow (`.github/workflows/lyceum-app.yml`) builds the installers for Windows, macOS and Linux and attaches them to the workflow run, so they can be tried before merging.

6. **Merge.** On `main`, the same workflow sees that there is no release tagged `lyceum-v<version>` yet, builds again, and its release job (`tools/make_release.py`) publishes the release. The files have the same names in every version, so the README's download buttons (`releases/latest/download/<name>`) always get the newest one:

   | File | For |
   |---|---|
   | `Lyceum-Windows-Setup.exe` | Windows installer (per user, no administrator needed) |
   | `Lyceum-Windows.msi` | Windows, for managed installs |
   | `Lyceum-Mac.dmg` | macOS (Apple silicon and Intel) |
   | `Lyceum-Linux.AppImage`, `Lyceum-Linux.deb`, `Lyceum-Linux.rpm` | Linux |
   | `Lyceum-Mac.app.tar.gz` and the `.sig` files | Update bundles and their signatures, used by the in-app updater |
   | `latest.json` | What installed copies read to update themselves (see `docs/UPDATES.md`) |

   The release is created as a draft, filled, then published as GitHub's "Latest" release, so `latest.json` and the installers appear together.

## Signing on macOS

By default the Mac app is ad-hoc signed (`signingIdentity: "-"` in `src-tauri/tauri.macos.conf.json`), which needs no Apple account: people click **Open Anyway** in System Settings > Privacy & Security once. To sign with an Apple Developer ID and notarize instead, add these repository secrets and the workflow switches by itself: `APPLE_CERTIFICATE` (the Developer ID Application certificate exported as .p12, base64), `APPLE_CERTIFICATE_PASSWORD`, `APPLE_SIGNING_IDENTITY` (for example `Developer ID Application: Your Name (TEAMID)`), and for notarizing `APPLE_ID`, `APPLE_PASSWORD` (an app-specific password) and `APPLE_TEAM_ID`.

## Where things are kept on each computer

Everything is in a Lyceum folder: `%LOCALAPPDATA%\Lyceum` on Windows (the same folder the old programs shared), `~/Library/Application Support/Lyceum` on macOS, `~/.local/share/Lyceum` on Linux.

- `storage/<id>/<key>.neustorage`: each subject's saved progress, one file per key (the same format Neutralino used).
- `appearance.json`: the look, light or dark mode, subject colors, larger text, reduced motion and the classic layout.
- `summary/<id>.json`: what each subject reports to Home (next step, flashcards due, weak topics, tests and assignments).
- `migration.json`: what was copied from the separate programs on first start.

The window's size and position are kept by Tauri's window-state plugin in its own app-data folder.

## How the subjects run inside the app

`tools/build_suite.py` builds each subject the way the separate programs were built (`tools/build_app.py`'s `page()`: the subject's `base.html` wrapped in the shell), removes the Neutralino client and puts `suite/bridge.js` and `suite/native.js` at the top. The bridge gives the page the same `Neutralino.storage`, `filesystem` and `os` calls it always used, carried out by the commands in `src-tauri/src/lib.rs`, and gives each subject its own `localStorage` (all four now share one origin). The page code itself does not change, so a feature added to a subject works in the app as is.

File access is limited to the Lyceum folder and to files picked in a Save or Open dialog. Web links open in the default browser.

## The separate programs from before the Lyceum app

`downloads/`, `launcher/`, `apps/<id>/neutralino.config.json`, `tools/build_app.py`'s `.exe` build, `tools/build_launcher.py`, `tools/seticon.js` and `.github/workflows/releases.yml` belong to the separate programs and the old launcher. They are kept so computers that still have them keep working (the old launcher reads the `programs` and `launcher` entries of `programs.json`), but they are no longer updated. `releases.yml` now only runs when started by hand, so renumbering their history does not make new releases.
