// Runs a Python script with whichever Python this computer has (python on Windows, python3 elsewhere).
import { spawnSync } from 'node:child_process';
const args = process.argv.slice(2);
for (const py of process.platform === 'win32' ? ['python', 'py', 'python3'] : ['python3', 'python']) {
  const r = spawnSync(py, args, { stdio: 'inherit' });
  if (!r.error) process.exit(r.status ?? 1);
}
console.error('Python 3 is needed to build the Lyceum pages (https://www.python.org).');
process.exit(1);
