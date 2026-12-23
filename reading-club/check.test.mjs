// Checks: reading-club check script passes on the real pages and fails on broken copies.
import test from 'node:test';
import assert from 'node:assert';
import { mkdtempSync, cpSync, readFileSync, writeFileSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { spawnSync } from 'node:child_process';
import { check } from './check.mjs';

const here = dirname(fileURLToPath(import.meta.url));
function copy() {
  const d = mkdtempSync(join(tmpdir(), 'rc-'));
  for (const f of ['index.html', 'books.html']) cpSync(join(here, f), join(d, f));
  return d;
}

test('real pages pass', () => {
  assert.deepStrictEqual(check(here).problems, []);
});

test('CLI exits 0 on real pages', () => {
  const r = spawnSync(process.execPath, [join(here, 'check.mjs')], { encoding: 'utf8' });
  assert.strictEqual(r.status, 0, r.stdout);
});

test('broken link fails', () => {
  const d = copy();
  const p = join(d, 'index.html');
  writeFileSync(p, readFileSync(p, 'utf8').replace('books.html', 'nope.html'));
  const r = check(d);
  assert.ok(r.problems.some((x) => x.includes('broken link: nope.html')));
  rmSync(d, { recursive: true });
});

test('missing file fails', () => {
  const d = copy();
  rmSync(join(d, 'books.html'));
  assert.ok(check(d).problems.some((x) => x.includes('missing file: books.html')));
  rmSync(d, { recursive: true });
});

test('missing text fails', () => {
  const d = copy();
  const p = join(d, 'books.html');
  writeFileSync(p, readFileSync(p, 'utf8').replace('Dracula', 'X'));
  assert.ok(check(d).problems.some((x) => x.includes('Dracula')));
  rmSync(d, { recursive: true });
});
