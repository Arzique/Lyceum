# Publishing a new version

The launcher reads `programs.json` from the `main` branch when it starts and on **Check for updates**. A program shows **Update** when the version in `programs.json` is higher than the version installed on that computer.

Versions use `major.minor.patch` and restarted at `1.0.0` in December 2026 (earlier releases are listed as `0.x.y`). A normal update raises the patch number. Because older launchers compared the old numbers (up to 4.1), `tools/make_manifest.py` writes three fields for each program: `release` (the real version, read by launchers from 1.0.0 on) and two update keys that keep growing past the old numbers, `version` (`1.0.0` -> `6.0`) and `label` (`1.6.0`). Keep patch numbers under 100.

1. **Update `programs.src.json`:** change `version` and add the new entry at the top of `history` (`v`, `date`, `items`). The first entry's date is shown as the program's date. The build reads the version and history from here.

2. **Build the program.** Each program's page is `apps/<id>/base.html`; the build wraps it in the shared Lyceum shell (`shell/`: the sidebar, Home, tests and assignments, Ctrl+K, Appearance, backup, focus mode, welcome and What's new), then builds the `.exe`, sets its icon and version info and saves it to `downloads/<id>/`:

   ```
   NEU=<path to neu> NEU_BIN=<folder with the Neutralino binaries> python tools/build_app.py <id>
   ```

   `python tools/build_app.py <id> --no-exe` only writes `build/<id>/resources/index.html`, which opens in a browser for testing. `tools/seticon.js` needs the `resedit` package.

3. **Commit the files.** Commit `downloads/<id>/` (same names as `file` and `other[].file`) with the source changes, then push. Note the commit hash.

4. **Regenerate and push the manifest and README:**

   ```
   python tools/make_manifest.py <commit hash from step 3>
   python tools/make_readme.py
   git add programs.json programs.src.json README.md && git commit -m "CalcMaster v3.1" && git push
   ```

   Download URLs are pinned to the commit from step 3, so each URL always returns exactly the file whose size and SHA-256 are recorded. If they disagree, the launcher refuses the download and changes nothing.

5. The **Copy new versions to Releases** workflow then creates a release tagged `<id>-v<version>` with the same files.

## Launcher updates

Bump `launcher.version` and its history in `programs.src.json`, run `python tools/build_launcher.py <dir>`, build with `neu build --embed-resources` in that folder, make `launcher.ico` from `assets/icons/launcher.png`, set it with `tools/seticon.js`, save it as `downloads/launcher/Lyceum.exe`, and follow steps 3 and 4. Running launchers offer the update in a banner, replace their own `.exe` and restart.

## Adding a new program

Add an entry to `programs.src.json` with a new `id`, `name`, `subject`, `courses` (`name`, `ready`), `version`, `color`, `icon` (a 256 px PNG in `assets/icons`), `tagline`, `description`, `file`, `other` and `history`, and put its files in `downloads/<id>/`. Existing launchers pick it up automatically and load its icon from the repository.

## Shared files on each computer

Programs and the launcher share two kinds of files in `%LOCALAPPDATA%\Lyceum`:

- `appearance.json`: the look, light or dark mode, subject colors, larger text and reduce motion. The launcher's Settings > Appearance and each program's Settings write it; a program can opt out and keep its own look.
- `summary\<id>.json`: written by each program while it runs (course, next step, flashcards due, weak topics, upcoming tests and assignments). The launcher's Home reads these for Continue, Coming up and Up next.
