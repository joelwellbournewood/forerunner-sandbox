// Checks: reading-club/next-date.mjs prints the next first Thursday strictly after a given date.
import test from 'node:test';
import assert from 'node:assert';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { spawnSync } from 'node:child_process';
import { nextFirstThursday, parseDate } from './next-date.mjs';

const script = join(dirname(fileURLToPath(import.meta.url)), 'next-date.mjs');
const run = (...args) => spawnSync(process.execPath, [script, ...args], { encoding: 'utf8' });

test('before the first Thursday of the same month', () => {
  // 2026-12-03 is the first Thursday of December 2026
  assert.strictEqual(nextFirstThursday('2026-12-01'), '2026-12-03');
  assert.strictEqual(nextFirstThursday('2026-12-02'), '2026-12-03');
});

test('on a first Thursday gives the next month (strictly after)', () => {
  assert.strictEqual(nextFirstThursday('2026-12-03'), '2027-01-07');
});

test('after the first Thursday goes to next month', () => {
  assert.strictEqual(nextFirstThursday('2026-12-04'), '2027-01-07');
  assert.strictEqual(nextFirstThursday('2026-12-23'), '2027-01-07');
});

test('year end rolls into the new year', () => {
  assert.strictEqual(nextFirstThursday('2026-12-31'), '2027-01-07');
  assert.strictEqual(nextFirstThursday('2027-12-31'), '2028-01-06');
});

test('month starting on a Thursday: the 1st is the first Thursday', () => {
  // 2026-10-01 is a Thursday
  assert.strictEqual(nextFirstThursday('2026-09-30'), '2026-10-01');
  assert.strictEqual(nextFirstThursday('2026-10-01'), '2026-11-05');
});

test('month ending on a Thursday does not pull the next month early', () => {
  // 2026-12-31 is a Thursday; first Thursday of Jan 2027 is the 7th
  assert.strictEqual(nextFirstThursday('2026-12-30'), '2027-01-07');
});

test('leap day and month lengths', () => {
  assert.strictEqual(nextFirstThursday('2028-02-29'), '2028-03-02');
  assert.strictEqual(nextFirstThursday('2027-01-31'), '2027-02-04');
});

test('parseDate rejects bad input', () => {
  for (const bad of ['', 'abc', '2026-13-01', '2026-02-30', '2027-02-29', '26-12-01', '2026/12/01', '2026-1-1']) {
    assert.throws(() => parseDate(bad), /not a/, bad);
  }
});

test('CLI prints the date and exits 0', () => {
  const r = run('2026-12-23');
  assert.strictEqual(r.status, 0, r.stderr);
  assert.strictEqual(r.stdout, '2027-01-07\n');
});

test('CLI without argument prints usage and exits 2', () => {
  const r = run();
  assert.strictEqual(r.status, 2);
  assert.match(r.stderr, /Usage/);
  assert.strictEqual(r.stdout, '');
});

test('CLI with a bad date exits 1', () => {
  const r = run('2026-02-30');
  assert.strictEqual(r.status, 1);
  assert.match(r.stderr, /not a real date/);
  assert.strictEqual(r.stdout, '');
});
