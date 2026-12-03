# Publishing a new version

The launcher reads `programs.json` from the `main` branch when it starts and on **Check for updates**. A program shows **Update** when the version in `programs.json` is higher than the version installed on that computer.

1. **Build the program** and set its Windows icon and version info:

   ```
   node tools/seticon.js raw.exe CalcMaster.exe assets/icons/calcmaster.ico CalcMaster 3.1 CalcMaster
   ```

2. **Update `programs.src.json`:** change `version` and add the new entry at the top of `history` (`v`, `date`, `items`). The first entry's date is shown as the program's date.

3. **Commit the files.** Replace the file(s) in `downloads/<id>/` (same names as `file` and `other[].file`), then commit and push. Note the commit hash.

4. **Regenerate and push the manifest and README:**

   ```
   python tools/make_manifest.py <commit hash from step 3>
   python tools/make_readme.py
   git add programs.json programs.src.json README.md && git commit -m "CalcMaster v3.1" && git push
   ```

   Download URLs are pinned to the commit from step 3, so each URL always returns exactly the file whose size and SHA-256 are recorded. If they disagree, the launcher refuses the download and changes nothing.

5. The **Copy new versions to Releases** workflow then creates a release tagged `<id>-v<version>` with the same files.

## Launcher updates

Bump `launcher.version` and its history in `programs.src.json`, run `python tools/build_launcher.py <dir>`, build with `neu build --embed-resources` in that folder, set the icon with `tools/seticon.js` and `assets/icons/launcher.ico`, save it as `downloads/launcher/SamsProgramsLauncher.exe`, and follow steps 3 and 4. Running launchers offer the update in a banner, replace their own `.exe` and restart.

## Adding a new program

Add an entry to `programs.src.json` with a new `id`, `name`, `version`, `color`, `icon` (a 256 px PNG in `assets/icons`), `tagline`, `description`, `file`, `other` and `history`, and put its files in `downloads/<id>/`. Existing launchers pick it up automatically and load its icon from the repository.
