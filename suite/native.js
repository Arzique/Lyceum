/* =====================================================================
 * Lyceum native feel: loaded by the Lyceum window and by every subject.
 * Switches off what makes a page feel like a website: the browser's
 * right-click menu (text boxes keep Cut, Copy and Paste), zooming with
 * Ctrl and the mouse wheel or Ctrl +/-, reload, print-the-page, find,
 * view source, back and forward, dragging images and links out, text
 * selection outside text boxes, and the rubber-band bounce.
 * ===================================================================== */
(function () {
    'use strict';
    var css = 'html,body{overscroll-behavior:none}' +
        'html{-webkit-user-select:none;user-select:none;-webkit-touch-callout:none;cursor:default}' +
        'input,textarea,select,[contenteditable]:not([contenteditable="false"]),[contenteditable]:not([contenteditable="false"]) *,.ly-selectable,.ly-selectable *{-webkit-user-select:text;user-select:text}' +
        'a,button,[onclick],[role="button"],label,select,summary{cursor:pointer}' +
        'img,a,svg{-webkit-user-drag:none}' +
        'input,textarea,[contenteditable]:not([contenteditable="false"]){cursor:auto}';
    var add = function () { var s = document.createElement('style'); s.id = 'ly-native'; s.textContent = css; (document.head || document.documentElement).appendChild(s); };
    if (document.head) add(); else document.addEventListener('DOMContentLoaded', add);

    var editable = function (el) {
        if (!el || el.nodeType !== 1) return false;
        if (/^(INPUT|TEXTAREA|SELECT)$/.test(el.tagName)) return !/^(button|submit|reset|checkbox|radio|range|color|file|image)$/i.test(el.type || '');
        return !!el.isContentEditable;
    };
    // right-click: the page's own menus still work (they listen before us); the browser's menu only appears in text boxes
    document.addEventListener('contextmenu', function (e) { if (!editable(e.target)) e.preventDefault(); });
    // Ctrl + wheel / pinch zoom
    window.addEventListener('wheel', function (e) { if (e.ctrlKey) e.preventDefault(); }, { passive: false, capture: true });
    ['gesturestart', 'gesturechange'].forEach(function (t) { document.addEventListener(t, function (e) { e.preventDefault(); }, { passive: false }); });
    // browser keys; the page still receives the key, only the browser's action is stopped
    window.addEventListener('keydown', function (e) {
        var k = (e.key || '').toLowerCase(), mod = e.ctrlKey || e.metaKey;
        var block =
            k === 'f5' || k === 'f3' || k === 'f7' || k === 'f12' || k === 'browserback' || k === 'browserforward' || k === 'browserrefresh' ||
            (e.altKey && (k === 'arrowleft' || k === 'arrowright' || k === 'home')) ||
            (mod && /^(r|p|u|f|g|s|o|n|t|j|h|d|=|\+|-|_|0)$/.test(k)) ||
            (mod && e.shiftKey && /^(i|c|j|delete|r)$/.test(k)) ||
            (k === 'backspace' && !editable(e.target));
        if (block) e.preventDefault();
    }, true);
    // nothing dropped onto the window opens as a page
    window.addEventListener('dragover', function (e) { if (!editable(e.target)) e.preventDefault(); });
    window.addEventListener('drop', function (e) { if (!editable(e.target)) e.preventDefault(); });
})();
