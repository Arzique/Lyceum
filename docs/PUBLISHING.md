# Publishing a new version

The launcher reads `programs.json` from the `main` branch on every start and on **Check for updates**. A program shows **Update** when the version in `programs.json` is higher than the version installed on that computer.

1. **Build the program.** Bump its version and history in the program's own version list and build the `.exe` (and `.apk` / `.html` for PhysicsMaster). Set the Windows icon and version info:

   ```
   node tools/seticon.js raw.exe CalcMaster.exe assets/icons/calcmaster.ico CalcMaster 3.1 CalcMaster
   ```

2. **Update `programs.src.json`.** Change `version` and add the new entry at the top of `history` (`v`, `date`, `items`). The first history entry's date is shown as the program's date.

3. **Create the release.** Tag it `<id>-v<version>` (for example `calcmaster-v3.1`) and attach the files with exactly the names in `programs.src.json` (`file`, and each `other[].file`).

4. **Regenerate the manifest** from a folder holding the current release files for every program, and push:

   ```
   python tools/make_manifest.py <folder>
   git add programs.json programs.src.json README.md && git commit -m "CalcMaster v3.1" && git push
   ```

   `make_manifest.py` records each file's size and SHA-256. If the uploaded file and the manifest disagree, the launcher refuses the download and changes nothing, so always regenerate after the final build.

## Launcher updates

Bump `launcher.version` and its history in `programs.src.json`, run `python tools/build_launcher.py <dir>`, build with `neu build --embed-resources` in that folder, set the icon with `tools/seticon.js` and `assets/icons/launcher.ico`, release it as `launcher-v<version>` with the file `SamsProgramsLauncher.exe`, then regenerate `programs.json`. Running launchers offer the update in a banner, replace their own `.exe` and restart.

## Adding a new program

Add an entry to `programs.src.json` with a new `id`, `name`, `version`, `color`, `icon` (a 256 px PNG in `assets/icons`), `tagline`, `description`, `file`, `other` and `history`. Existing launchers pick it up automatically; an icon bundled into the launcher is only used for the first three programs, and others load their icon from the repository.
