// Checks the reading-club pages. Run: node reading-club/check.mjs
import { existsSync, readFileSync } from 'node:fs';
import { join, dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const expected = {
  'index.html': ['first Thursday', '19:00', 'back room'],
  'books.html': ['Emma', 'Dracula', 'Middlemarch', 'January', 'February', 'March'],
};

export function check(dir) {
  const problems = [];
  const ok = [];
  for (const [file, words] of Object.entries(expected)) {
    const path = join(dir, file);
    if (!existsSync(path)) { problems.push(`missing file: ${file}`); continue; }
    ok.push(`exists: ${file}`);
    const text = readFileSync(path, 'utf8');
    for (const w of words) {
      if (text.includes(w)) ok.push(`${file} contains "${w}"`);
      else problems.push(`${file} lacks "${w}"`);
    }
    const hrefs = [...text.matchAll(/href\s*=\s*["']([^"']*)["']/gi)].map((m) => m[1]);
    for (const h of hrefs) {
      if (/^[a-z][a-z0-9+.-]*:/i.test(h) || h.startsWith('#')) continue;
      const target = resolve(dir, h.split('#')[0].split('?')[0]);
      if (existsSync(target)) ok.push(`${file} link ${h} resolves`);
      else problems.push(`${file} has broken link: ${h}`);
    }
    const other = file === 'index.html' ? 'books.html' : 'index.html';
    if (!hrefs.some((h) => h.split('#')[0] === other)) problems.push(`${file} does not link to ${other}`);
  }
  return { ok, problems };
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const { ok, problems } = check(dirname(fileURLToPath(import.meta.url)));
  ok.forEach((l) => console.log('PASS ' + l));
  problems.forEach((l) => console.log('FAIL ' + l));
  console.log(problems.length ? `${problems.length} problem(s)` : 'All checks passed');
  process.exit(problems.length ? 1 : 0);
}
