import { test } from 'node:test';
import assert from 'node:assert/strict';
import { createRequire } from 'node:module';
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';

const require = createRequire(import.meta.url);
const s = require('./season.js');
const src = readFileSync(fileURLToPath(new URL('./events.js', import.meta.url)), 'utf8');
const win = {};
new Function('window', src)(win);
const days = win.KITE_CLUB_DAYS;

test('formats', () => {
  assert.equal(s.formatDate('2027-03-07'), 'Sun 7 Mar 2027');
  assert.equal(s.formatTime('9:30'), '09:30');
});

test('next club day uses Zurich time', () => {
  // 2027-03-07 14:59 Zurich (CET, UTC+1) = 13:59Z: still running
  assert.equal(s.nextClubDay(days, new Date('2027-03-07T13:59:00Z')).date, '2027-03-07');
  assert.equal(s.nextClubDay(days, new Date('2027-03-07T14:00:00Z')).date, '2027-04-04');
  // summer time: 2027-10-03 17:00 CEST = 15:00Z
  assert.equal(s.nextClubDay(days, new Date('2027-10-03T14:59:00Z')).date, '2027-10-03');
  assert.equal(s.nextClubDayText(days, new Date('2027-10-03T15:00:00Z')), 'The 2027 season is over.');
  assert.match(s.nextClubDayText(days, new Date('2026-12-10T10:00:00Z')), /^Next club day: Lake day, Sun 7 Mar 2027, 10:00-15:00/);
});

test('month filter', () => {
  assert.equal(s.filterByMonth(days, 'all').length, 8);
  assert.deepEqual(s.filterByMonth(days, '8').map((d) => d.date), ['2027-08-08']);
});

test('page has no forbidden things', () => {
  const html = readFileSync(fileURLToPath(new URL('./season.html', import.meta.url)), 'utf8');
  assert.ok(!/style=|type="module"|https?:\/\//.test(html));
  assert.ok(html.includes('<footer>Kite club, since 2026 · <a href="index.html">Club home</a></footer>'));
});
