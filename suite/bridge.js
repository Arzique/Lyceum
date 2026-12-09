/* =====================================================================
 * Lyceum bridge: runs first in every subject page inside the Lyceum app.
 *
 * The subjects were built as separate Neutralinojs programs. This file
 * gives them the same window.Neutralino calls they always used (storage,
 * files, dialogs, links), carried out by the Lyceum app through Tauri, so
 * the subject pages and their saved progress carry over unchanged.
 *
 * It also:
 *  - gives each subject its own localStorage (keys are stored as
 *    "<subject>:<key>"), because all four subjects now share one origin;
 *  - turns <a download> links into the system's Save dialog;
 *  - opens web links in the default browser;
 *  - switches off browser behaviors (see native.js, loaded with it).
 * The build puts window.LY_SUBJECT = { id, appId } in front of this file.
 * ===================================================================== */
(function () {
    'use strict';
    var SUB = window.LY_SUBJECT || {}, ID = SUB.id || 'app';
    var host = function () { try { return window.__TAURI__ || (window.parent !== window && window.parent.__TAURI__) || null; } catch (e) { return null; } };
    var invoke = function (cmd, args) { var t = host(); return t ? t.core.invoke(cmd, args || {}) : Promise.reject({ code: 'NE_RT_NATRTER', message: 'Lyceum app not available' }); };
    window.LY_INVOKE = invoke;
    window.LY_IN_SUITE = true;

    /* ---------- a separate localStorage for this subject ---------- */
    try {
        var real = window.localStorage, P = ID + ':';
        var own = function () { var out = []; for (var i = 0; i < real.length; i++) { var k = real.key(i); if (k && k.indexOf(P) === 0) out.push(k.slice(P.length)); } return out; };
        var api = {
            getItem: function (k) { return real.getItem(P + k); },
            setItem: function (k, v) { real.setItem(P + k, String(v)); },
            removeItem: function (k) { real.removeItem(P + k); },
            clear: function () { own().forEach(function (k) { real.removeItem(P + k); }); },
            key: function (i) { var a = own(); return i >= 0 && i < a.length ? a[i] : null; }
        };
        var store = new Proxy(api, {
            get: function (t, k) { if (k === 'length') return own().length; if (typeof k === 'symbol') return undefined; if (k in api) return api[k]; var v = real.getItem(P + k); return v === null ? undefined : v; },
            set: function (t, k, v) { if (typeof k === 'string' && !(k in api)) real.setItem(P + k, String(v)); return true; },
            has: function (t, k) { return typeof k === 'string' && (k in api || real.getItem(P + k) !== null); },
            deleteProperty: function (t, k) { if (typeof k === 'string') real.removeItem(P + k); return true; },
            ownKeys: function () { return own(); },
            getOwnPropertyDescriptor: function (t, k) { var v = typeof k === 'string' ? real.getItem(P + k) : null; return v === null ? undefined : { value: v, writable: true, enumerable: true, configurable: true }; }
        });
        Object.defineProperty(window, 'localStorage', { value: store, configurable: true, enumerable: true });
    } catch (e) { console.warn('[lyceum] localStorage', e); }

    /* ---------- the Neutralino API, served by the Lyceum app ---------- */
    var ok = function (v) { return Promise.resolve(v === undefined ? { success: true } : v); };
    var nerr = function (code, message) { return { code: code, message: message }; };
    var wrap = function (p) { return p.catch(function (e) { throw (e && e.code ? e : nerr('NE_FS_FILRDER', String(e && e.message || e))); }); };
    window.NL_PORT = 1; window.NL_APPID = SUB.appId || ('lyceum.' + ID); window.NL_OS = navigator.userAgent.indexOf('Windows') >= 0 ? 'Windows' : navigator.userAgent.indexOf('Mac') >= 0 ? 'Darwin' : 'Linux';
    window.NL_ARGS = []; window.NL_VERSION = 'lyceum'; window.NL_CVERSION = 'lyceum'; window.NL_TOKEN = '';
    window.Neutralino = {
        init: function () { setTimeout(function () { window.dispatchEvent(new CustomEvent('ready')); }, 0); },
        events: {
            on: function (ev, fn) { window.addEventListener(ev, fn); return ok(); },
            off: function (ev, fn) { window.removeEventListener(ev, fn); return ok(); },
            dispatch: function (ev, d) { window.dispatchEvent(new CustomEvent(ev, { detail: d })); return ok(); },
            broadcast: function () { return ok(); }
        },
        storage: {
            getData: function (key) { return invoke('storage_get', { subject: ID, key: key }).then(function (v) { if (v === null || v === undefined) throw nerr('NE_ST_NOSTKEX', 'Unable to find storage key: ' + key); return v; }); },
            setData: function (key, value) { try { parent.localStorage.setItem('lysync:edit:' + ID, String(Date.now())); } catch (e) { } return invoke('storage_set', { subject: ID, key: key, value: value === null || value === undefined ? null : String(value) }).then(function () { return { success: true }; }); },
            getKeys: function () { return invoke('storage_keys', { subject: ID }); },
            removeData: function (key) { try { parent.localStorage.setItem('lysync:edit:' + ID, String(Date.now())); } catch (e) { } return invoke('storage_set', { subject: ID, key: key, value: null }); }
        },
        filesystem: {
            readFile: function (p) { return wrap(invoke('fs_read_text', { path: p })); },
            writeFile: function (p, d) { return wrap(invoke('fs_write_text', { path: p, data: String(d) })).then(function () { return { success: true }; }); },
            writeBinaryFile: function (p, buf) { return wrap(invoke('fs_write_bytes', { path: p, data: Array.from(new Uint8Array(buf)) })); },
            createDirectory: function (p) { return wrap(invoke('fs_mkdir', { path: p })); },
            getStats: function (p) { return wrap(invoke('fs_stats', { path: p })); }
        },
        os: {
            getEnv: function (k) { return invoke('env_get', { key: k }); },
            showSaveDialog: function (title, o) { o = o || {}; return invoke('dialog_save', { title: title || 'Save', defaultPath: o.defaultPath || null, filters: o.filters || null }).then(function (p) { return p || ''; }); },
            showOpenDialog: function (title, o) { o = o || {}; return invoke('dialog_open', { title: title || 'Open', filters: o.filters || null }).then(function (p) { return p ? [p] : []; }); },
            open: function (url) { return invoke('open_url', { url: url }); }
        },
        app: { exit: function () { try { window.parent.LYH && window.parent.LYH.quit(); } catch (e) { } return ok(); }, getConfig: function () { return ok({ applicationId: window.NL_APPID }); } },
        window: { setTitle: function () { return ok(); }, focus: function () { return ok(); } },
        clipboard: { writeText: function (t) { return navigator.clipboard.writeText(t); }, readText: function () { return navigator.clipboard.readText(); } }
    };

    /* ---------- downloads become the system's Save dialog ---------- */
    var blobs = new Map(), mk = URL.createObjectURL.bind(URL), rv = URL.revokeObjectURL.bind(URL);
    URL.createObjectURL = function (o) { var u = mk(o); if (o instanceof Blob) blobs.set(u, o); return u; };
    // keep the file a little longer than the page does: pages revoke right after click()
    URL.revokeObjectURL = function (u) { setTimeout(function () { blobs.delete(u); rv(u); }, 60000); };
    var TEXT = /^(text\/|application\/(json|xml|javascript))|^$/i;
    function extOf(name) { var m = /\.([a-z0-9]{1,8})$/i.exec(name || ''); return m ? m[1].toLowerCase() : ''; }
    async function saveDownload(href, name) {
        var blob = blobs.get(href);
        if (!blob) { try { blob = await (await fetch(href)).blob(); } catch (e) { return; } }
        var ext = extOf(name), filters = ext ? [{ name: ext.toUpperCase() + ' file', extensions: [ext] }] : null;
        var path = await invoke('dialog_save', { title: 'Save ' + (name || 'file'), defaultPath: name || null, filters: filters });
        if (!path) return;
        try {
            if (TEXT.test(blob.type || '') && ext !== 'png' && ext !== 'pdf') await invoke('fs_write_text', { path: path, data: await blob.text() });
            else await invoke('fs_write_bytes', { path: path, data: Array.from(new Uint8Array(await blob.arrayBuffer())) });
            try { window.parent.LYH && window.parent.LYH.toast('Saved ' + path.split(/[\\/]/).pop()); } catch (e) { }
        } catch (e) { try { window.parent.LYH && window.parent.LYH.toast('Could not save the file: ' + (e.message || e)); } catch (x) { } }
    }
    var click = HTMLAnchorElement.prototype.click;
    HTMLAnchorElement.prototype.click = function () {
        if (this.hasAttribute('download') && /^(blob:|data:)/.test(this.href)) { saveDownload(this.href, this.getAttribute('download')); return; }
        if (/^https?:|^mailto:/i.test(this.getAttribute('href') || '')) { invoke('open_url', { url: this.href }); return; }
        return click.call(this);
    };
    document.addEventListener('click', function (e) {
        var a = e.target && e.target.closest ? e.target.closest('a[href]') : null; if (!a || e.defaultPrevented) return;
        var href = a.getAttribute('href') || '';
        if (a.hasAttribute('download') && /^(blob:|data:)/.test(a.href)) { e.preventDefault(); saveDownload(a.href, a.getAttribute('download')); }
        else if (/^https?:|^mailto:/i.test(href)) { e.preventDefault(); invoke('open_url', { url: a.href }); }
    }, true);
    window.open = function (url) { if (url && /^https?:|^mailto:/i.test(String(url))) invoke('open_url', { url: String(url) }); return null; };

    /* ---------- keys that belong to the Lyceum window ---------- */
    window.addEventListener('keydown', function (e) {
        try { if (window.parent.LYH && window.parent.LYH.key(e)) { e.preventDefault(); e.stopImmediatePropagation(); } } catch (x) { }
    }, true);
})();
