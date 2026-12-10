# What an .ics file needs for Google Calendar and the iPhone Calendar app

Written 2026-12-10 for the kite club season files in `kite/calendar/`.

**How to read this.** Each requirement carries a source link and a status:

- **Confirmed**: the page was opened with a fetch on 2026-12-10 and says it.
- **Unverified**: not confirmed from a page opened in this run. It comes from the RFC as read in an earlier run of this task, or from general knowledge. Test it on real devices.

Per the person's note for this run, the RFC text was not read again. Only its first lines were fetched, to confirm the document and the read date.

## Sources (full URL, date read)

| Short name | URL | Date read | What was actually read |
|---|---|---|---|
| RFC 5545 (primary) | https://www.rfc-editor.org/rfc/rfc5545.txt | 2026-12-10 (header only: title, September 2009, obsoletes RFC 2445). The body was read in an earlier run; its date was not recorded. | Header in this run. Requirement statements below are from the earlier reading, so they are **unverified in this run**. |
| Google Calendar Help: Import events (primary) | https://support.google.com/calendar/answer/37118?hl=en | 2026-12-10 | Whole page, including the section "Format iCalendar files". |
| Apple iPhone User Guide, Set up multiple calendars (primary) | https://support.apple.com/guide/iphone/use-multiple-calendars-iph3d1110d4/ios | 2026-12-10 | Fetched, but it is a table of contents plus a page about calendars. It says nothing about .ics files. Apple's own page on opening an .ics file on an iPhone was **not found** in this run. |

Search results from third-party blogs (vadosware.io, text-2-ics.com, justschedule.me and others) were seen but not opened. They are not used as sources here.

## What Google Calendar says (confirmed, https://support.google.com/calendar/answer/37118?hl=en)

- The first line must be `BEGIN:VCALENDAR`. Other header lines such as `VERSION:2.0` and `PRODID:` must follow it. The last line must be `END:VCALENDAR`. Each event sits between `BEGIN:VEVENT` and `END:VEVENT`.
- The page's own example of "the required parts" lists only VCALENDAR with VERSION and PRODID, then VEVENT blocks. It names no VEVENT property as required.
- The file must end in ".ics" (or ".csv") to be selected for import.
- Import is done in Google Calendar on a computer: Settings, Import & export, Select file from your computer, choose the calendar, Import. The page says "You can import with ICS and CSV files on a computer." It does not describe importing on a phone.
- On import, guests and conference data are not imported.
- Google suggests exporting an .ics from Google Calendar to use as an example.
- Troubleshooting link: https://support.google.com/calendar/answer/45654 (listed on the page, not opened, so **unverified**).

## What Apple says

- Nothing confirmed. The Apple page opened has no .ics content (see Sources).
- How the iPhone opens an .ics (Safari link, Mail attachment, Files) is **unverified**. Third-party pages in the search results say a tap on an .ics in Safari or Mail shows a preview with an "Add All" or "Add to Calendar" button. Those pages were not opened, and one said the Files app may show raw text. Test on a real iPhone.

## Properties

### VCALENDAR

| Property | Status | Source |
|---|---|---|
| `BEGIN:VCALENDAR` first line, `END:VCALENDAR` last line | Required. Confirmed for Google. | Google page |
| `VERSION:2.0` | Required. Confirmed for Google. The RFC also requires it (unverified in this run). | Google page; RFC 5545 §3.6 |
| `PRODID:` | Required. Confirmed for Google. The RFC also requires it. Any text works, for example `-//Kite club//Season 2027//EN`. The value is my suggestion, not from a source. | Google page; RFC 5545 §3.7.3 |
| `CALSCALE:GREGORIAN` | Optional. The default is Gregorian (unverified). | RFC 5545 §3.7.1 |
| `METHOD` | Optional. Recommendation: leave it out. If a file has `METHOD`, apps may treat it as an invitation or a reply, not a plain event to add. The reason is unverified. | RFC 5545 §3.7.2 |

### VEVENT

| Property | Status | Source |
|---|---|---|
| `UID` | Required by the RFC. Must be globally unique and the same every time the file is rebuilt, so a re-import updates the event and does not duplicate it. Suggestion: `kite-2027-03-07-lake-day@kite-club.example`. The Google page does not mention UID. | RFC 5545 §3.8.4.7 (unverified in this run) |
| `DTSTAMP` | Required by the RFC. It is a UTC date-time ending in `Z`, such as `20261210T060000Z`. Use a fixed value, not the build time, so the files do not change on each build. The Google page does not mention it. | RFC 5545 §3.8.7.2 (unverified in this run) |
| `DTSTART` | Required in a file without `METHOD`. See the time zone section below. | RFC 5545 §3.6.1 (unverified in this run) |
| `DTEND` | Optional. Use it for these events, since each has an end time. It is exclusive and must come after DTSTART. `DTEND` and `DURATION` must not both appear. | RFC 5545 §3.6.1 (unverified in this run) |
| `SUMMARY` | Optional in the RFC, but recommended: it is the event title, so without it the event shows as untitled. The "recommended" label is my judgement. | RFC 5545 §3.8.1.12 (unverified in this run) |
| `LOCATION` | Optional, recommended. Plain text. | RFC 5545 §3.8.1.7 (unverified in this run) |
| `DESCRIPTION` | Optional, recommended. Plain text. A line break is written `\n`. | RFC 5545 §3.8.1.5 (unverified in this run) |

Not tested here: `GEO`, `URL`, `STATUS`, `TRANSP`, `VALARM`, `SEQUENCE`. They are not needed, so leave them out until a test shows a reason.

## Europe/Zurich times

Both approaches are valid iCalendar. The RFC allows UTC times, floating times, and local times with a `TZID` (unverified in this run, RFC 5545 §3.3.5).

1. **UTC (simplest, recommended as the fallback).** Write `DTSTART:20270307T090000Z`. It needs no VTIMEZONE. The cost: the file contains no Swiss time, so the converter must apply the right offset for each date. Wrong offsets are easy to make, so the test must check them.
2. **`TZID=Europe/Zurich` with a VTIMEZONE in the same file.** Write `DTSTART;TZID=Europe/Zurich:20270307T100000`. Do not add a `Z`. The RFC says a `TZID` must be defined by a VTIMEZONE in the same file, unless it is a globally defined ID (unverified in this run). Do not omit the VTIMEZONE: apps that do not know the name could treat the time as floating (unverified).

Neither Google nor Apple has confirmed in a fetched page that it accepts either form. The Google page does not mention time zones at all. Both forms are common and expected to work, but this is **unverified**. Test both on devices.

### The DST rules to put in the VTIMEZONE (unverified: from general knowledge, no source page opened)

Switzerland follows the EU rule. Clocks go forward on the last Sunday in March and back on the last Sunday in October. Both changes happen at 01:00 UTC.

```
BEGIN:VTIMEZONE
TZID:Europe/Zurich
BEGIN:DAYLIGHT
TZOFFSETFROM:+0100
TZOFFSETTO:+0200
TZNAME:CEST
DTSTART:19700329T020000
RRULE:FREQ=YEARLY;BYMONTH=3;BYDAY=-1SU
END:DAYLIGHT
BEGIN:STANDARD
TZOFFSETFROM:+0200
TZOFFSETTO:+0100
TZNAME:CET
DTSTART:19701025T030000
RRULE:FREQ=YEARLY;BYMONTH=10;BYDAY=-1SU
END:STANDARD
END:VTIMEZONE
```

(The 1970 start dates are the common convention. The exact historical rules before 1981 are not needed for 2027.)

For 2027 the changes are on Sunday 28 March 2027 (CET to CEST) and Sunday 31 October 2027 (CEST to CET). I worked these out from the calendar: the club's 7 Mar 2027 is a Sunday, so 28 Mar is a Sunday, and 3 Oct 2027 is a Sunday, so 31 Oct is one too.

What that means for the eight club days:

- 7 Mar 2027 is before the change, so it is CET (UTC+01:00). 10:00 local is 09:00Z.
- 4 Apr, 2 May, 6 Jun, 4 Jul, 8 Aug, 5 Sep and 3 Oct 2027 are all CEST (UTC+02:00). 10:00 local is 08:00Z.
- No club day falls on a change day.

## File format (from the RFC, unverified in this run: RFC 5545 §3.1, §3.3.11, §8.1)

- **Line endings:** every content line ends with CRLF (`\r\n`), including the last one. LF-only files are tolerated by some apps, but the RFC says CRLF. In Node, build the text with `\r\n`.
- **Line folding:** a content line should be no longer than 75 octets, not counting the CRLF. A longer line is folded by inserting CRLF plus one space (or tab). Count octets, not characters: ä, ö, ü and é take 2 octets in UTF-8. Do not split a multi-byte character across a fold.
- **Text escaping** in TEXT values (SUMMARY, LOCATION, DESCRIPTION): write `\\` for a backslash, `\;` for a semicolon, `\,` for a comma and `\n` for a line break. Do not escape the colon. Do not escape the structural `;` in `DTSTART;TZID=...`.
- **Encoding:** UTF-8. The RFC makes it the default charset for text/calendar.
- **File type:** extension `.ics`, media type `text/calendar` (RFC 5545 §8.1). Google also requires the extension `.ics` (Google page, confirmed).
- **Opening from a double-clicked page** (`file://`, no server, no internet): use a relative link with the `download` attribute, `<a href="calendar/2027-03-07-lake-day.ics" download="2027-03-07-lake-day.ics">Add to calendar</a>`. Source for the attribute: the HTML Standard and MDN, https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/a#download. **Not opened in this run, so unverified.** Open points, all unverified:
  - Without a server there is no `Content-Type` header, so the browser decides by the extension.
  - Whether Safari on iPhone, or desktop browsers, honour `download` for a `file://` link is not confirmed. On an iPhone the page would normally be reached through Files, Mail or a web server, not by double-click.
  - A fallback is to keep the same relative link without `download` and let the browser handle `.ics`. Test both on Chrome, Firefox, Safari on a Mac and an iPhone.
  - Do not load anything from the internet: no external script, font or `webcal://` address.

## Numbered checklist a Node test can check

Each item is checkable with `node --test` by reading the files in `kite/calendar/` as bytes and parsing the lines. Items marked (U) rest on an unverified source; the test still checks them, but a real-device check is still needed.

1. The `kite/calendar/` folder holds one `.ics` file for each of the eight club days, and each file name ends in `.ics`.
2. The first content line is exactly `BEGIN:VCALENDAR` and the last is exactly `END:VCALENDAR` (Google page, confirmed).
3. The file contains `VERSION:2.0` and a non-empty `PRODID:` inside the VCALENDAR header, before the first `BEGIN:VEVENT` (Google page, confirmed).
4. Each `BEGIN:VEVENT` is matched by an `END:VEVENT`, and the file has exactly one VEVENT (Google page, confirmed for the structure).
5. (U) Every line ends in CRLF, with no bare LF. The file ends with CRLF.
6. (U) No line is longer than 75 octets (`Buffer.byteLength(line, "utf8")`, excluding CRLF). Folded lines start with a space or tab, and unfolding gives back the original text.
7. (U) The VEVENT has a non-empty `UID` that differs in every file and stays the same after a rebuild.
8. (U) The VEVENT has `DTSTAMP` in the form `YYYYMMDDTHHMMSSZ`.
9. (U) The VEVENT has a `DTSTART` and a `DTEND`, with no `DURATION`. DTEND is later than DTSTART. Each date and time matches the club day in `kite/season-2027.txt` (for example, Lake day 7 Mar 2027 starts 10:00 Swiss time and ends 15:00).
10. (U) Time form A (UTC): the value ends in `Z`, and the offset is +01:00 for 7 Mar 2027 and +02:00 for every other club day, so for example `20270307T090000Z` and `20270404T090000Z` for an 11:00 start on 4 Apr. Time form B (`TZID`): the value has no `Z`, the file contains a VTIMEZONE with the same `TZID:Europe/Zurich`, and that VTIMEZONE has both the DAYLIGHT rule (`BYMONTH=3;BYDAY=-1SU`, +0100 to +0200) and the STANDARD rule (`BYMONTH=10;BYDAY=-1SU`, +0200 to +0100). Use one form in all files.
11. (U) `SUMMARY` is non-empty and holds the club day title. `LOCATION` holds the place from the list. `DESCRIPTION`, if present, is the note (for example "moved from 1 Aug, the national holiday" on 8 Aug).
12. (U) Text escaping: after unfolding, no TEXT value has an unescaped `,` or `;` or a raw line break, and a backslash is written `\\`.
13. (U) The file has no `METHOD` line (a recommendation, not a requirement).
14. (U) The file is UTF-8 with no byte order mark, and it contains no external address that the page would have to load (the `kite/season.html` check is separate).
15. (U) Each "Add to calendar" link in `kite/season.html` is relative (no `http:`, `https:` or `webcal:`), points to a file that exists in `kite/calendar/`, and has the `download` attribute.

## Not covered, left for a real-device test

- Opening each file on an iPhone (Safari, Mail, Files) and in Google Calendar on a computer: no source confirmed the result.
- Whether Google Calendar and iPhone Calendar both read the `TZID=Europe/Zurich` form, or only UTC.
- Whether the `download` attribute works from a double-clicked `file://` page in Safari and Chrome.
- The Swiss DST rule: no Swiss government or IANA page was opened.
