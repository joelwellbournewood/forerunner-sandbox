import test from 'node:test';
import assert from 'node:assert/strict';
import vm from 'node:vm';
import { readFileSync, writeFileSync, mkdtempSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { render, parseSeason } from './build-events.mjs';

const src = new URL('./season-2027.txt', import.meta.url);
const file = new URL('./events.js', import.meta.url);

// Builds into a temporary folder and compares with the committed events.js; never writes into the project.
test('events.js loads as a classic script with eight days', () => {
  const tmp = mkdtempSync(join(tmpdir(), 'kite-events-'));
  try {
    const out = join(tmp, 'events.js');
    writeFileSync(out, render(parseSeason(readFileSync(src, 'utf8'))));
    const first = readFileSync(out, 'utf8');
    writeFileSync(out, render(parseSeason(readFileSync(src, 'utf8'))));
    assert.equal(readFileSync(out, 'utf8'), first);
    assert.equal(readFileSync(file, 'utf8'), first, 'committed events.js is up to date');
    assert.match(first, /^\/\/ Generated/);
    assert.doesNotMatch(first, /\b(import|export|fetch|require)\b|https?:/);
    const ctx = { window: {} };
    vm.runInNewContext(first, ctx);
    const days = ctx.window.KITE_CLUB_DAYS;
    assert.equal(days.length, 8);
    assert.equal(days[0].slug, '2027-03-07-lake-day');
    assert.equal(days[5].slug, '2027-08-08-summer-picnic');
    assert.equal(days[5].note, 'moved from 1 Aug, the national holiday');
    assert.equal(days.filter((d) => d.note).length, 1);
  } finally {
    rmSync(tmp, { recursive: true, force: true });
  }
});
