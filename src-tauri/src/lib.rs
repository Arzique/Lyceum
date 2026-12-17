//! Lyceum: the native side of the combined app.
//!
//! The four subjects (Euler, Newton, Varignon, Kekulé) are the same HTML pages
//! the separate programs used. They used to talk to Neutralinojs; the page
//! bridge (suite/bridge.js) now maps those calls onto the commands below, so
//! every subject keeps saving its progress the way it always has:
//!
//! * storage_*: one small file per key, per subject, under
//!   `<local data>/Lyceum/storage/<subject>/<key>.neustorage` (the same file
//!   format Neutralino used, so old progress can simply be copied in).
//! * fs_*: reading and writing files, limited to the Lyceum data folder and
//!   to files the person picked in a save or open dialog.
//! * dialog_*: the system's own save, open and folder dialogs.
//! * sync_*: optional sync across devices through a folder the person picks
//!   (OneDrive, Dropbox, iCloud Drive, Google Drive...). The page decides what
//!   to copy; these commands only read and write `<folder>/Lyceum Sync/<profile>/`.
//! * migrate_*: finds the progress the old separate programs left behind and
//!   copies it in (automatically on first start, and on request in Settings).
//!
//! `<local data>` is %LOCALAPPDATA% on Windows (so the Lyceum folder is the
//! same one the old programs and launcher shared), ~/Library/Application
//! Support on macOS and ~/.local/share on Linux.

use serde::Serialize;
use std::collections::{BTreeMap, HashSet};
use std::fs;
use std::path::{Component, Path, PathBuf};
use std::sync::Mutex;
use std::time::{Duration, SystemTime};
use tauri::{AppHandle, Manager, State};
use tauri_plugin_dialog::DialogExt;
use tauri_plugin_opener::OpenerExt;

/// Each subject: id, names its old program file could have had, old Neutralino app id, keys only it wrote.
const SUBJECTS: [(&str, &[&str], &str, &[&str]); 4] = [
    ("calcmaster", &["euler", "calcmaster"], "edu.fhu.sam.calcmasteriii", &["hub_calc", "cm3_all", "calcmasteriiiProgress"]),
    ("physicsmaster", &["newton", "physicsmaster"], "edu.fhu.sam.physicsmasterpro", &["hub_physics", "mechSaved", "mechCurrent", "physicsmasterproProgress"]),
    ("staticsmaster", &["varignon", "staticsmaster", "mechanicsmaster"], "edu.fhu.sam.staticsmasterstudio", &["hub_studio", "trussSaved", "trussCurrent", "staticsmasterstudioProgress"]),
    ("chemmaster", &["kekule", "chemmaster"], "io.github.arzique.chemmaster", &["ls_mirror"]),
];
const EXT: &str = ".neustorage";

/// Files the person chose in a dialog this session; the page may read or write exactly these.
struct Picked(Mutex<HashSet<PathBuf>>);

// "--open <subject>[:review[:<course>]|:prepare:<test id>|:test]": another program (Dayline) asking Lyceum to open at an item
struct OpenAt(Mutex<Option<String>>);
fn open_arg(args: &[String]) -> Option<String> {
    let i = args.iter().position(|a| a == "--open")?;
    let v = args.get(i + 1)?.trim().to_string();
    let ok = !v.is_empty() && v.len() <= 80 && v.chars().all(|c| c.is_ascii_alphanumeric() || c == ':' || c == '_' || c == '-');
    ok.then_some(v)
}

// the --open a launch came with, once
#[tauri::command]
fn launch_open(state: State<OpenAt>) -> Option<String> {
    state.0.lock().ok().and_then(|mut g| g.take())
}

type Res<T> = Result<T, String>;
fn err<E: std::fmt::Display>(e: E) -> String {
    e.to_string()
}

fn local_root(app: &AppHandle) -> Res<PathBuf> {
    app.path().local_data_dir().map_err(err)
}
fn lyceum_dir(app: &AppHandle) -> Res<PathBuf> {
    Ok(local_root(app)?.join("Lyceum"))
}
fn subject_ok(id: &str) -> Res<()> {
    if SUBJECTS.iter().any(|s| s.0 == id) { Ok(()) } else { Err(format!("unknown subject {id}")) }
}
fn key_ok(k: &str) -> Res<()> {
    let ok = !k.is_empty() && k.len() <= 50 && k.chars().all(|c| c.is_ascii_alphanumeric() || c == '-' || c == '_');
    if ok { Ok(()) } else { Err(format!("NE_ST_INVSTKY: invalid storage key {k}")) }
}
fn storage_dir(app: &AppHandle, subject: &str) -> Res<PathBuf> {
    subject_ok(subject)?;
    Ok(lyceum_dir(app)?.join("storage").join(subject))
}

/// The pages were written for Windows and join paths with backslashes; elsewhere those become slashes.
fn norm(p: &str) -> PathBuf {
    if cfg!(windows) { PathBuf::from(p) } else { PathBuf::from(p.replace('\\', "/")) }
}
/// A path the page may touch: inside the Lyceum folder, or a file picked in a dialog.
fn allowed(app: &AppHandle, picked: &State<Picked>, p: &str) -> Res<PathBuf> {
    let path = norm(p);
    if !path.is_absolute() || path.components().any(|c| matches!(c, Component::ParentDir)) {
        return Err(format!("not allowed: {p}"));
    }
    if path.starts_with(lyceum_dir(app)?) || picked.0.lock().map_err(err)?.contains(&path) {
        Ok(path)
    } else {
        Err(format!("not allowed: {p}"))
    }
}

/* ---------------- storage (Neutralino.storage) ---------------- */

#[tauri::command]
fn storage_get(app: AppHandle, subject: String, key: String) -> Res<Option<String>> {
    key_ok(&key)?;
    let f = storage_dir(&app, &subject)?.join(format!("{key}{EXT}"));
    Ok(fs::read_to_string(f).ok())
}

#[tauri::command]
fn storage_set(app: AppHandle, subject: String, key: String, value: Option<String>) -> Res<()> {
    key_ok(&key)?;
    let dir = storage_dir(&app, &subject)?;
    let f = dir.join(format!("{key}{EXT}"));
    match value {
        None => {
            let _ = fs::remove_file(f);
            Ok(())
        }
        Some(v) => {
            fs::create_dir_all(&dir).map_err(err)?;
            // write next to it, then swap, so a crash never leaves half a file
            let tmp = dir.join(format!("{key}{EXT}.tmp"));
            fs::write(&tmp, v).map_err(err)?;
            fs::rename(&tmp, &f).map_err(err)
        }
    }
}

fn keys_in(dir: &Path) -> Vec<String> {
    let mut out: Vec<String> = fs::read_dir(dir)
        .map(|rd| {
            rd.filter_map(|e| e.ok())
                .filter_map(|e| e.file_name().to_str().and_then(|n| n.strip_suffix(EXT)).map(String::from))
                .filter(|k| key_ok(k).is_ok())
                .collect()
        })
        .unwrap_or_default();
    out.sort();
    out
}

#[tauri::command]
fn storage_keys(app: AppHandle, subject: String) -> Res<Vec<String>> {
    Ok(keys_in(&storage_dir(&app, &subject)?))
}

#[tauri::command]
fn storage_dump(app: AppHandle, subject: String) -> Res<BTreeMap<String, String>> {
    let dir = storage_dir(&app, &subject)?;
    Ok(keys_in(&dir)
        .into_iter()
        .filter_map(|k| fs::read_to_string(dir.join(format!("{k}{EXT}"))).ok().map(|v| (k, v)))
        .collect())
}

/* ---------------- sync through a folder the person picks ---------------- */

#[derive(Serialize, serde::Deserialize, Default, Clone)]
struct SyncCfg {
    folder: Option<String>,
    profile: String,
    device: String,
}
fn sync_cfg_path(app: &AppHandle) -> Res<PathBuf> {
    Ok(lyceum_dir(app)?.join("sync.json"))
}
fn read_sync_cfg(app: &AppHandle) -> SyncCfg {
    let mut c: SyncCfg = sync_cfg_path(app).ok().and_then(|p| fs::read_to_string(p).ok()).and_then(|t| serde_json::from_str(&t).ok()).unwrap_or_default();
    if c.profile.trim().is_empty() {
        c.profile = "Me".into();
    }
    if c.device.trim().is_empty() {
        c.device = std::env::var("COMPUTERNAME").or_else(|_| std::env::var("HOSTNAME")).unwrap_or_else(|_| "This computer".into());
    }
    c
}
fn write_sync_cfg(app: &AppHandle, c: &SyncCfg) -> Res<()> {
    let p = sync_cfg_path(app)?;
    fs::create_dir_all(p.parent().unwrap()).map_err(err)?;
    fs::write(p, serde_json::to_string_pretty(c).map_err(err)?).map_err(err)
}
fn name_ok(n: &str, max: usize) -> bool {
    let t = n.trim();
    !t.is_empty() && t.len() <= max && t.chars().all(|c| c.is_alphanumeric() || c == ' ' || c == '-' || c == '_' || c == '.') && !t.starts_with('.') && !t.contains("..")
}
/// `<folder>/Lyceum Sync/<profile>`, only once a folder has been picked.
fn sync_dir(app: &AppHandle) -> Res<PathBuf> {
    let c = read_sync_cfg(app);
    let f = c.folder.ok_or("no sync folder chosen")?;
    if !name_ok(&c.profile, 40) {
        return Err("invalid profile name".into());
    }
    Ok(PathBuf::from(f).join("Lyceum Sync").join(c.profile.trim()))
}

#[tauri::command]
fn sync_config(app: AppHandle) -> Res<SyncCfg> {
    Ok(read_sync_cfg(&app))
}

#[tauri::command]
fn sync_set(app: AppHandle, profile: Option<String>, device: Option<String>, off: Option<bool>) -> Res<SyncCfg> {
    let mut c = read_sync_cfg(&app);
    if let Some(p) = profile {
        if !name_ok(&p, 40) {
            return Err("Use letters, numbers, spaces, - or _ for the profile name.".into());
        }
        c.profile = p.trim().into();
    }
    if let Some(d) = device {
        if !name_ok(&d, 60) {
            return Err("Use letters, numbers, spaces, - or _ for the device name.".into());
        }
        c.device = d.trim().into();
    }
    if off == Some(true) {
        c.folder = None;
    }
    write_sync_cfg(&app, &c)?;
    Ok(c)
}

#[tauri::command]
async fn sync_pick_folder(app: AppHandle) -> Res<Option<SyncCfg>> {
    match app.dialog().file().set_title("Choose a folder that syncs between your computers").blocking_pick_folder() {
        Some(fp) => {
            let p = fp.into_path().map_err(err)?;
            let mut c = read_sync_cfg(&app);
            c.folder = Some(p.to_string_lossy().into_owned());
            write_sync_cfg(&app, &c)?;
            Ok(Some(c))
        }
        None => Ok(None),
    }
}

/// Profiles already in the sync folder (other people or other setups sharing it).
#[tauri::command]
fn sync_profiles(app: AppHandle) -> Res<Vec<String>> {
    let c = read_sync_cfg(&app);
    let Some(f) = c.folder else { return Ok(vec![]) };
    let mut out: Vec<String> = fs::read_dir(PathBuf::from(f).join("Lyceum Sync"))
        .map(|rd| rd.filter_map(|e| e.ok()).filter(|e| e.path().is_dir()).filter_map(|e| e.file_name().to_str().map(String::from)).collect())
        .unwrap_or_default();
    out.sort();
    Ok(out)
}

#[tauri::command]
fn sync_read(app: AppHandle, name: String) -> Res<Option<String>> {
    if !name_ok(&name, 80) || !name.ends_with(".json") {
        return Err(format!("invalid sync file {name}"));
    }
    Ok(fs::read_to_string(sync_dir(&app)?.join(name)).ok())
}

#[tauri::command]
fn sync_write(app: AppHandle, name: String, data: String) -> Res<()> {
    if !name_ok(&name, 80) || !name.ends_with(".json") {
        return Err(format!("invalid sync file {name}"));
    }
    let dir = sync_dir(&app)?;
    fs::create_dir_all(&dir).map_err(err)?;
    // write beside it, then swap, so a sync client never uploads half a file
    let tmp = dir.join(format!(".{name}.tmp"));
    fs::write(&tmp, data).map_err(err)?;
    fs::rename(&tmp, dir.join(name)).map_err(err)
}

/* ---------------- files (Neutralino.filesystem) ---------------- */

#[tauri::command]
fn fs_read_text(app: AppHandle, picked: State<Picked>, path: String) -> Res<String> {
    fs::read_to_string(allowed(&app, &picked, &path)?).map_err(err)
}

#[tauri::command]
fn fs_write_text(app: AppHandle, picked: State<Picked>, path: String, data: String) -> Res<()> {
    let p = allowed(&app, &picked, &path)?;
    if let Some(d) = p.parent() {
        fs::create_dir_all(d).map_err(err)?;
    }
    fs::write(p, data).map_err(err)
}

#[tauri::command]
fn fs_write_bytes(app: AppHandle, picked: State<Picked>, path: String, data: Vec<u8>) -> Res<()> {
    fs::write(allowed(&app, &picked, &path)?, data).map_err(err)
}

#[tauri::command]
fn fs_mkdir(app: AppHandle, picked: State<Picked>, path: String) -> Res<()> {
    fs::create_dir_all(allowed(&app, &picked, &path)?).map_err(err)
}

#[derive(Serialize)]
struct Stats {
    size: u64,
    #[serde(rename = "isFile")]
    is_file: bool,
    #[serde(rename = "isDirectory")]
    is_directory: bool,
}

#[tauri::command]
fn fs_stats(app: AppHandle, picked: State<Picked>, path: String) -> Res<Stats> {
    let m = fs::metadata(allowed(&app, &picked, &path)?).map_err(err)?;
    Ok(Stats { size: m.len(), is_file: m.is_file(), is_directory: m.is_dir() })
}

/// Neutralino.os.getEnv: the pages only ask for LOCALAPPDATA, to find the shared Lyceum folder.
#[tauri::command]
fn env_get(app: AppHandle, key: String) -> Res<String> {
    match key.as_str() {
        "LOCALAPPDATA" => Ok(local_root(&app)?.to_string_lossy().into_owned()),
        _ => Ok(String::new()),
    }
}

/* ---------------- dialogs ---------------- */

#[derive(serde::Deserialize)]
struct Filter {
    name: String,
    extensions: Vec<String>,
}

fn remember(picked: &State<Picked>, p: PathBuf) -> Res<String> {
    let s = p.to_string_lossy().into_owned();
    picked.0.lock().map_err(err)?.insert(p);
    Ok(s)
}

#[tauri::command]
async fn dialog_save(app: AppHandle, picked: State<'_, Picked>, title: String, default_path: Option<String>, filters: Option<Vec<Filter>>) -> Res<Option<String>> {
    let mut d = app.dialog().file().set_title(title);
    if let Some(dp) = default_path.filter(|s| !s.is_empty()) {
        let dp = norm(&dp);
        if let Some(n) = dp.file_name() {
            d = d.set_file_name(n.to_string_lossy());
        }
        if let Some(parent) = dp.parent().filter(|p| p.is_absolute()) {
            d = d.set_directory(parent);
        }
    }
    for f in filters.unwrap_or_default() {
        let ex: Vec<&str> = f.extensions.iter().map(String::as_str).collect();
        d = d.add_filter(f.name, &ex);
    }
    match d.blocking_save_file() {
        Some(fp) => {
            let p = fp.into_path().map_err(err)?;
            Ok(Some(remember(&picked, p)?))
        }
        None => Ok(None),
    }
}

#[tauri::command]
async fn dialog_open(app: AppHandle, picked: State<'_, Picked>, title: String, filters: Option<Vec<Filter>>) -> Res<Option<String>> {
    let mut d = app.dialog().file().set_title(title);
    for f in filters.unwrap_or_default() {
        let ex: Vec<&str> = f.extensions.iter().map(String::as_str).collect();
        d = d.add_filter(f.name, &ex);
    }
    match d.blocking_pick_file() {
        Some(fp) => Ok(Some(remember(&picked, fp.into_path().map_err(err)?)?)),
        None => Ok(None),
    }
}

/* ---------------- links and folders ---------------- */

#[tauri::command]
fn open_url(app: AppHandle, url: String) -> Res<()> {
    let u = url.trim();
    if !(u.starts_with("https://") || u.starts_with("http://") || u.starts_with("mailto:")) {
        return Err("only web links open from Lyceum".into());
    }
    app.opener().open_url(u, None::<&str>).map_err(err)
}

#[tauri::command]
fn open_data_folder(app: AppHandle) -> Res<()> {
    let d = lyceum_dir(&app)?;
    fs::create_dir_all(&d).map_err(err)?;
    app.opener().open_path(d.to_string_lossy(), None::<&str>).map_err(err)
}

#[derive(Serialize)]
struct Info {
    version: String,
    platform: &'static str,
    #[serde(rename = "dataDir")]
    data_dir: String,
}

#[tauri::command]
fn app_info(app: AppHandle) -> Res<Info> {
    Ok(Info {
        version: app.package_info().version.to_string(),
        platform: std::env::consts::OS,
        data_dir: lyceum_dir(&app)?.to_string_lossy().into_owned(),
    })
}

/// The page has painted: show the window (it starts hidden so there is no white flash).
#[tauri::command]
fn ready(app: AppHandle) {
    if let Some(w) = app.get_webview_window("main") {
        let _ = w.show();
        let _ = w.set_focus();
    }
}

/* ---------------- progress from the old separate programs ---------------- */

#[derive(Serialize, Clone)]
struct Found {
    subject: String,
    dir: String,
    keys: usize,
    #[serde(rename = "modified")]
    modified_ms: u64,
}

fn subject_by_name(stem: &str) -> Option<&'static str> {
    let s = stem.to_lowercase();
    SUBJECTS.iter().find(|x| x.1.iter().any(|n| s.starts_with(n))).map(|x| x.0)
}

/// Which subject wrote the .storage folder in `dir`: the program file beside it, the folder's
/// name, or keys that only one subject writes.
fn identify(dir: &Path, storage: &Path) -> Option<&'static str> {
    let mut by_exe: Vec<&str> = fs::read_dir(dir)
        .map(|rd| {
            rd.filter_map(|e| e.ok())
                .filter_map(|e| {
                    let p = e.path();
                    let ext = p.extension()?.to_str()?.to_lowercase();
                    if ext == "exe" || ext == "app" || ext == "appimage" { subject_by_name(p.file_stem()?.to_str()?) } else { None }
                })
                .collect()
        })
        .unwrap_or_default();
    by_exe.sort();
    by_exe.dedup();
    if by_exe.len() == 1 {
        return Some(by_exe[0]);
    }
    if by_exe.is_empty() {
        if let Some(n) = dir.file_name().and_then(|n| n.to_str()) {
            if let Some(s) = SUBJECTS.iter().find(|x| x.0.eq_ignore_ascii_case(n)) {
                return Some(s.0);
            }
        }
    }
    let keys = keys_in(storage);
    let hits: Vec<&str> = SUBJECTS.iter().filter(|x| x.3.iter().any(|k| keys.iter().any(|h| h == k))).map(|x| x.0).collect();
    if hits.len() == 1 { Some(hits[0]) } else { None }
}

fn newest(storage: &Path) -> u64 {
    fs::read_dir(storage)
        .map(|rd| {
            rd.filter_map(|e| e.ok())
                .filter_map(|e| e.metadata().ok()?.modified().ok())
                .filter_map(|t| t.duration_since(SystemTime::UNIX_EPOCH).ok())
                .map(|d| d.as_millis() as u64)
                .max()
                .unwrap_or(0)
        })
        .unwrap_or(0)
}

/// Look for `.storage` folders in `root` and its subfolders, `depth` levels down.
fn scan_dir(root: &Path, depth: usize, out: &mut Vec<Found>) {
    let st = root.join(".storage");
    if st.is_dir() {
        let n = keys_in(&st).len();
        if n > 0 {
            if let Some(s) = identify(root, &st) {
                out.push(Found { subject: s.into(), dir: st.to_string_lossy().into_owned(), keys: n, modified_ms: newest(&st) });
            }
        }
    }
    if depth == 0 {
        return;
    }
    if let Ok(rd) = fs::read_dir(root) {
        for e in rd.filter_map(|e| e.ok()).take(400) {
            let p = e.path();
            let hidden = p.file_name().and_then(|n| n.to_str()).map(|n| n.starts_with('.')).unwrap_or(true);
            if p.is_dir() && !hidden {
                scan_dir(&p, depth - 1, out);
            }
        }
    }
}

/// Where the old programs could have kept their progress.
fn old_places(app: &AppHandle) -> Vec<(PathBuf, usize)> {
    let mut v = vec![];
    if let Ok(l) = local_root(app) {
        v.push((l.join("SamsPrograms"), 2)); // the launcher's default install folder: SamsPrograms\<id>\<Name>.exe
        for s in SUBJECTS.iter() {
            v.push((l.join(s.2), 0));
        }
    }
    if let Ok(d) = app.path().data_dir() {
        for s in SUBJECTS.iter() {
            v.push((d.join(s.2), 0));
        }
    }
    for d in [app.path().download_dir(), app.path().desktop_dir(), app.path().document_dir()].into_iter().flatten() {
        v.push((d, 1));
    }
    v
}

fn scan_all(app: &AppHandle) -> Vec<Found> {
    let mut out = vec![];
    for (p, depth) in old_places(app) {
        if p.is_dir() {
            scan_dir(&p, depth, &mut out);
        }
    }
    out.sort_by(|a, b| a.dir.cmp(&b.dir));
    out.dedup_by(|a, b| a.dir == b.dir);
    out
}

#[tauri::command]
async fn migrate_scan(app: AppHandle) -> Res<Vec<Found>> {
    Ok(scan_all(&app))
}

#[tauri::command]
async fn migrate_pick(app: AppHandle) -> Res<Option<Vec<Found>>> {
    match app.dialog().file().set_title("Choose the folder with your old Lyceum program").blocking_pick_folder() {
        Some(fp) => {
            let p = fp.into_path().map_err(err)?;
            let mut out = vec![];
            scan_dir(&p, 2, &mut out);
            Ok(Some(out))
        }
        None => Ok(None),
    }
}

/// Copy every key from an old `.storage` folder into a subject. `replace` overwrites keys that are already there.
fn import_dir(app: &AppHandle, from: &Path, subject: &str, replace: bool) -> Res<usize> {
    let to = storage_dir(app, subject)?;
    fs::create_dir_all(&to).map_err(err)?;
    let mut n = 0;
    for k in keys_in(from) {
        let dst = to.join(format!("{k}{EXT}"));
        if dst.exists() && !replace {
            continue;
        }
        fs::copy(from.join(format!("{k}{EXT}")), dst).map_err(err)?;
        n += 1;
    }
    Ok(n)
}

#[tauri::command]
async fn migrate_import(app: AppHandle, dir: String, subject: String, replace: bool) -> Res<usize> {
    let from = PathBuf::from(&dir);
    if from.file_name().and_then(|n| n.to_str()) != Some(".storage") || !from.is_dir() {
        return Err("that is not a progress folder from an old Lyceum program".into());
    }
    import_dir(&app, &from, &subject, replace)
}

/// First start: bring in progress from the old programs for every subject that has none yet.
/// For each subject the most recently used copy wins. Writes migration.json so it runs once.
fn first_run_import(app: &AppHandle) {
    let Ok(root) = lyceum_dir(app) else { return };
    let marker = root.join("migration.json");
    if marker.exists() {
        return;
    }
    let found = scan_all(app);
    let mut done = vec![];
    for s in SUBJECTS.iter() {
        let Ok(dir) = storage_dir(app, s.0) else { continue };
        if !keys_in(&dir).is_empty() {
            continue;
        }
        if let Some(best) = found.iter().filter(|f| f.subject == s.0).max_by_key(|f| f.modified_ms) {
            if let Ok(n) = import_dir(app, Path::new(&best.dir), s.0, false) {
                done.push(serde_json::json!({ "subject": s.0, "from": best.dir, "keys": n }));
            }
        }
    }
    let _ = fs::create_dir_all(&root);
    let _ = fs::write(
        marker,
        serde_json::to_string_pretty(&serde_json::json!({ "at": SystemTime::now().duration_since(SystemTime::UNIX_EPOCH).map(|d| d.as_millis() as u64).unwrap_or(0), "imported": done, "found": found })).unwrap_or_default(),
    );
}

/* ---------- in-app updates: signed latest.json on the newest GitHub release ---------- */
#[derive(Serialize)]
struct UpdateInfo {
    version: String,
    notes: Option<String>,
}

#[tauri::command]
async fn update_check(app: AppHandle) -> Res<Option<UpdateInfo>> {
    use tauri_plugin_updater::UpdaterExt;
    let found = app.updater().map_err(|e| e.to_string())?.check().await.map_err(|e| e.to_string())?;
    Ok(found.map(|u| UpdateInfo { version: u.version.clone(), notes: u.body.clone() }))
}

#[tauri::command]
async fn update_install(app: AppHandle) -> Res<bool> {
    use tauri::Emitter;
    use tauri_plugin_updater::UpdaterExt;
    let Some(u) = app.updater().map_err(|e| e.to_string())?.check().await.map_err(|e| e.to_string())? else { return Ok(false) };
    let (h, mut got) = (app.clone(), 0u64);
    u.download_and_install(
        move |chunk, total| {
            got += chunk as u64;
            let _ = h.emit("update-progress", (got, total));
        },
        || {},
    )
    .await
    .map_err(|e| e.to_string())?;
    // Windows: the installer has already closed Lyceum; macOS and Linux: start the new version
    app.restart();
}

// a desktop notification (flashcards due, a test coming up); Lyceum decides when, the system shows it
#[tauri::command]
fn notify(app: AppHandle, title: String, body: String) -> Res<()> {
    use tauri_plugin_notification::NotificationExt;
    app.notification().builder().title(title).body(body).show().map_err(|e| e.to_string())
}

#[tauri::command]
fn migration_report(app: AppHandle) -> Res<Option<String>> {
    Ok(fs::read_to_string(lyceum_dir(&app)?.join("migration.json")).ok())
}

pub fn run() {
    use tauri_plugin_window_state::StateFlags;
    tauri::Builder::default()
        // a second launch brings the open window forward instead of starting another copy
        .plugin(tauri_plugin_single_instance::init(|app, args, _cwd| {
            if let Some(at) = open_arg(&args) {
                use tauri::Emitter;
                let _ = app.emit("open-at", at);
            }
            if let Some(w) = app.get_webview_window("main") {
                let _ = w.unminimize();
                let _ = w.show();
                let _ = w.set_focus();
            }
        }))
        .plugin(tauri_plugin_window_state::Builder::default().with_state_flags(StateFlags::all() - StateFlags::VISIBLE).build())
        .plugin(tauri_plugin_dialog::init())
        .plugin(tauri_plugin_opener::init())
        .plugin(tauri_plugin_updater::Builder::new().build())
        .plugin(tauri_plugin_notification::init())
        .manage(Picked(Mutex::new(HashSet::new())))
        .manage(OpenAt(Mutex::new(open_arg(&std::env::args().collect::<Vec<_>>()))))
        .setup(|app| {
            first_run_import(app.handle());
            // the page shows the window once it has painted; this is the fallback
            let h = app.handle().clone();
            std::thread::spawn(move || {
                std::thread::sleep(Duration::from_secs(4));
                if let Some(w) = h.get_webview_window("main") {
                    if !w.is_visible().unwrap_or(true) {
                        let _ = w.show();
                    }
                }
            });
            Ok(())
        })
        .invoke_handler(tauri::generate_handler![
            storage_get, storage_set, storage_keys, storage_dump, fs_read_text, fs_write_text, fs_write_bytes, fs_mkdir, fs_stats, env_get,
            dialog_save, dialog_open, open_url, open_data_folder, app_info, ready, migrate_scan, migrate_pick, migrate_import, migration_report,
            sync_config, sync_set, sync_pick_folder, sync_profiles, sync_read, sync_write, update_check, update_install, notify, launch_open
        ])
        .run(tauri::generate_context!())
        .expect("error while running Lyceum");
}
