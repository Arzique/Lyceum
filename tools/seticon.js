// usage: node seticon.js in.exe out.exe icon.ico "Product Name" version "Description"
const fs = require('fs'), RE = require('resedit');
const [, , inp, out, ico, prod, ver, desc] = process.argv;
const buf = fs.readFileSync(inp);
const exe = RE.NtExecutable.from(buf, { ignoreCert: true });
const res = RE.NtExecutableResource.from(exe);
const icon = RE.Data.IconFile.from(fs.readFileSync(ico));
const groups = RE.Resource.IconGroupEntry.fromEntries(res.entries);
const gid = groups.length ? groups[0].id : 1, lang = groups.length ? groups[0].lang : 1033;
RE.Resource.IconGroupEntry.replaceIconsForResource(res.entries, gid, lang, icon.icons.map(i => i.data));
const vi = RE.Resource.VersionInfo.fromEntries(res.entries)[0] || RE.Resource.VersionInfo.createEmpty();
const v = (ver + '.0.0.0').split('.').slice(0, 4).map(Number);
vi.setFileVersion(...v, 1033); vi.setProductVersion(...v, 1033);
vi.setStringValues({ lang: 1033, codepage: 1200 }, { ProductName: prod, FileDescription: desc, CompanyName: 'Sam Fuller', LegalCopyright: '© 2026 Sam Fuller', ProductVersion: ver, FileVersion: ver, OriginalFilename: require('path').basename(out), InternalName: prod });
vi.outputToResourceEntries(res.entries);
res.outputResource(exe);
fs.writeFileSync(out, Buffer.from(exe.generate()));
console.log('wrote', out, fs.statSync(out).size, 'from', buf.length);
