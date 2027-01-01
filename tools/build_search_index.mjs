// Builds suite/search-index.json, the index behind the search bar on Lyceum Home.
//
// Each subject's adapter knows where its chapters live (LY_AD.index()), so this opens every built
// subject page in headless Chromium, asks it for its chapters in every ready course, and writes
// one small JSON file. tools/build_suite.py ships that file next to Home. Home also refreshes a
// subject's part from the subject itself whenever that subject is open, so a stale file only
// matters for subjects nobody has opened yet.
//
//   python3 tools/build_suite.py --no-search && node tools/build_search_index.mjs
//   (Playwright installed globally? prefix with NODE_PATH=$(npm root -g))
//
// Run it again after any change to chapter text. build_suite.py warns when the file is out of date.
import { createRequire } from 'module';
import { createServer } from 'http';
import { readFileSync, writeFileSync, existsSync } from 'fs';
import { createHash } from 'crypto';
import { join, dirname, extname } from 'path';
import { fileURLToPath } from 'url';

const require = createRequire(import.meta.url);
const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..');
const OUT = join(ROOT, 'build', 'suite');
const SRC = JSON.parse(readFileSync(join(ROOT, 'programs.src.json'), 'utf8'));
const IDS = ['calcmaster', 'physicsmaster', 'staticsmaster', 'chemmaster'];
export const srcHash = (id) => createHash('sha256').update(readFileSync(join(ROOT, 'apps', id, 'base.html'))).update(readFileSync(join(ROOT, 'shell', 'adapters', id === 'chemmaster' ? 'kekule.js' : 'hub.js'))).digest('hex').slice(0, 16);

if (!existsSync(join(OUT, 'subjects', 'calcmaster.html'))) { console.error('Build the pages first: python3 tools/build_suite.py --no-search'); process.exit(1); }
let chromium; try { ({ chromium } = require('playwright')); } catch (e) { console.error('Needs Playwright (npm i -D playwright, then npx playwright install chromium).'); process.exit(1); }

const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.png': 'image/png', '.svg': 'image/svg+xml', '.woff2': 'font/woff2' };
const server = createServer((req, res) => {
    const p = join(OUT, decodeURIComponent(req.url.split('?')[0]));
    if (!p.startsWith(OUT) || !existsSync(p)) { res.writeHead(404); res.end(); return; }
    res.writeHead(200, { 'content-type': TYPES[extname(p)] || 'application/octet-stream' }); res.end(readFileSync(p));
}).listen(0);
const base = `http://127.0.0.1:${server.address().port}`;

const browser = await chromium.launch();
const out = { v: 1, made: new Date().toISOString(), suite: SRC.suite && SRC.suite.version, src: {}, s: {} };
let bad = false;
for (const id of IDS) {
    const page = await browser.newPage({ viewport: { width: 1400, height: 900 } });
    await page.goto(`${base}/subjects/${id}.html`);
    await page.waitForFunction(() => document.documentElement.classList.contains('ly-ready') && window.LY && window.LY_AD && window.LY_AD.index, null, { timeout: 60000 });
    await page.waitForTimeout(800);
    const all = new Map();
    const take = async () => { for (const e of await page.evaluate(() => window.LY.index())) all.set((e.cid || '') + '|' + e.o + '|' + e.i, e); };
    await take();
    const courses = await page.evaluate(() => (window.LY_AD.courses ? window.LY_AD.courses() : []).filter(c => c.ready && c.id).map(c => c.id));
    const seen = new Set([...all.values()].map(e => e.cid));
    for (const c of courses) {
        if (seen.has(c)) continue;
        await page.evaluate((c) => window.LY_AD.setCourse(c), c);
        await page.waitForFunction((c) => window.LY_AD.courseId() === c, c, { timeout: 15000 }).catch(() => { });
        await page.waitForTimeout(800);
        await take(); seen.add(c);
    }
    await page.close();
    const list = [...all.values()].filter(e => e.cid); // without a course picked yet, chapters come up once more with no course
    out.s[id] = list; out.src[id] = srcHash(id);
    const by = {}; list.forEach(e => { by[e.k] = (by[e.k] || 0) + 1; });
    console.log(`${id.padEnd(14)} ${String(list.length).padStart(4)} entries  ${Object.entries(by).map(([k, n]) => `${n} ${k}`).join(', ')}`);
    if (!list.length) { console.error(`  ${id}: no chapters found. The adapter's index() needs fixing.`); bad = true; }
}
await browser.close(); server.close();
if (bad) process.exit(1);
const j = JSON.stringify(out);
writeFileSync(join(ROOT, 'suite', 'search-index.json'), j);
console.log(`suite/search-index.json  ${(j.length / 1048576).toFixed(2)} MB`);
