# In-app updates

Lyceum (1.0.2 and later) updates itself with the [Tauri updater](https://v2.tauri.app/plugin/updater/).

## How it works
- Each release built on `main` by `.github/workflows/lyceum-app.yml` also builds signed update bundles; `tools/make_release.py` gives every file a name without a version and writes `latest.json` (one entry per system and package type, each with its `.sig`) for the `lyceum-v<version>` release.
- Installed copies check `https://github.com/Arzique/Lyceum/releases/latest/download/latest.json` (Settings › About › Check for updates, or at start when that option is on).
- The update is verified with the public key in `src-tauri/tauri.conf.json` (`plugins.updater.pubkey`), installed in place, and Lyceum restarts. Progress stays in the Lyceum data folder.
- Windows uses the NSIS installer in passive mode (an .msi install gets the .msi); macOS replaces the app; on Linux the AppImage replaces itself, and the .deb and .rpm are installed with `dpkg -i` / `rpm -U` after a password prompt (pkexec).
- The newest `lyceum-v*` release must be GitHub's "Latest" release (the workflow publishes them that way).

## The signing key (one time, kept by the owner)
1. `npx @tauri-apps/cli signer generate -w "$env:USERPROFILE\.tauri\lyceum.key"` (needs Node; pick a password).
2. Repository secrets: `TAURI_SIGNING_PRIVATE_KEY` = the whole text of `lyceum.key`, `TAURI_SIGNING_PRIVATE_KEY_PASSWORD` = the password.
3. The text of `lyceum.key.pub` goes in `plugins.updater.pubkey`.

Keep `lyceum.key` and its password backed up and private. If they are lost, installed copies cannot accept updates and everyone must reinstall from a new key.
