// Prints the date of the next first Thursday after a given date.
// Run: node reading-club/next-date.mjs 2026-12-23   (prints 2027-01-07)
// "After" is strict: if the given date is itself a first Thursday, the next month's is printed.
import { resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const THURSDAY = 4;

function pad(n) {
  return String(n).padStart(2, '0');
}

function format(d) {
  return `${d.getUTCFullYear()}-${pad(d.getUTCMonth() + 1)}-${pad(d.getUTCDate())}`;
}

// Parses YYYY-MM-DD into a UTC date; throws on anything else, including dates that do not exist.
export function parseDate(text) {
  const m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(text).trim());
  if (!m) throw new Error(`not a date in YYYY-MM-DD form: ${text}`);
  const [y, mo, da] = [Number(m[1]), Number(m[2]), Number(m[3])];
  const d = new Date(Date.UTC(y, mo - 1, da));
  if (d.getUTCFullYear() !== y || d.getUTCMonth() !== mo - 1 || d.getUTCDate() !== da) {
    throw new Error(`not a real date: ${text}`);
  }
  return d;
}

function firstThursday(year, month) {
  const first = new Date(Date.UTC(year, month, 1));
  const offset = (THURSDAY - first.getUTCDay() + 7) % 7;
  return new Date(Date.UTC(year, month, 1 + offset));
}

// Returns the first Thursday strictly after the given date, as YYYY-MM-DD.
export function nextFirstThursday(text) {
  const from = parseDate(text);
  let year = from.getUTCFullYear();
  let month = from.getUTCMonth();
  for (let i = 0; i < 2; i++) {
    const candidate = firstThursday(year, month);
    if (candidate > from) return format(candidate);
    month += 1;
    if (month === 12) { month = 0; year += 1; }
  }
  throw new Error('no date found');
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const args = process.argv.slice(2);
  if (args.length !== 1) {
    console.error('Usage: node reading-club/next-date.mjs YYYY-MM-DD');
    process.exit(2);
  }
  try {
    console.log(nextFirstThursday(args[0]));
  } catch (e) {
    console.error(e.message);
    process.exit(1);
  }
}
