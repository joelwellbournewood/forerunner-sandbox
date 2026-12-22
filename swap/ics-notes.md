# What an .ics file needs to import into Google Calendar and on an iPhone

Checked 2026-12-22. Every claim below comes from a page opened in this task and carries its address. Claims without a source were left out.

## Answer

A valid iCalendar file (RFC 5545) starts with `BEGIN:VCALENDAR`, has `VERSION:2.0` and a `PRODID`, holds at least one component such as `BEGIN:VEVENT … END:VEVENT`, and ends with `END:VCALENDAR`. Lines end in CRLF. Each event needs a `UID`, a `DTSTAMP` and a `DTSTART`, normally with a `DTEND` or `DURATION`. Times should be UTC (`…Z`) or carry a `TZID`; a plain local time is "floating". Weekly opening times can use `RRULE:FREQ=WEEKLY;BYDAY=…`. Google says the file must start and end with those delimiter lines, and imports .ics only on a computer. For the iPhone, Apple's iPhone page says you can add an .ics calendar by subscribing to its URL or by tapping a link to it. That means the file must be served online. Apple's page does not say what an .ics file must contain, and no page read here says an iPhone opens a file saved on the phone.

Minimal example, built from the RFC's own example (section 3.4); the opening day and times are placeholders because the shelf's days are not yet known:

```
BEGIN:VCALENDAR
VERSION:2.0
PRODID:-//hacksw/handcal//NONSGML v1.0//EN
BEGIN:VEVENT
UID:19970610T172345Z-AF23B2@example.com
DTSTAMP:19970610T172345Z
DTSTART:19970714T170000Z
DTEND:19970715T040000Z
SUMMARY:Bastille Day Party
END:VEVENT
END:VCALENDAR
```

For weekly opening times, add a line such as `RRULE:FREQ=WEEKLY;BYDAY=MO` (FREQ and BYDAY are in the RFC grammar; see below). The example in this file was not run through Google or an iPhone.

## Claims

### RFC 5545 (https://www.rfc-editor.org/rfc/rfc5545.txt)

- Content lines end with a CRLF sequence. Lines SHOULD NOT be longer than 75 octets, excluding the line break. Longer lines SHOULD be folded by inserting a CRLF followed by one SPACE or HTAB. (section 3.1)
- The default charset of an iCalendar stream is UTF-8. (section 3.1.4)
- Property names, parameter names and enumerated values are case-insensitive. (sections 3.1, 3.5)
- The first and last lines of an iCalendar object MUST be `BEGIN:VCALENDAR` and `END:VCALENDAR`. (section 3.4)
- An iCalendar object MUST include the `PRODID` and `VERSION` calendar properties and at least one calendar component. (section 3.6)
- The RFC's simple example is a VCALENDAR with `VERSION:2.0`, `PRODID`, and one VEVENT with `UID`, `DTSTAMP`, `DTSTART`, `DTEND` and `SUMMARY`. (section 3.4)
- In the VEVENT grammar, `dtstamp` and `uid` are listed in one group and `dtstart` in another. The `dtstart` group is marked REQUIRED if the object does not specify a `METHOD` property, and it MUST NOT occur more than once. (section 3.6.1)
- `DTEND` or `DURATION` MAY appear in an event, but not both. (section 3.6.1)
- `RRULE` is optional in an event and SHOULD NOT occur more than once. (section 3.6.1)
- A DATE-TIME has three forms. Local time (`19980118T230000`) is "floating", not bound to any time zone. UTC time ends in `Z` (`19980119T070000Z`). Local time with a time zone reference uses `TZID` (`TZID=America/New_York:19980119T020000`). A UTC offset form (`19980119T230000-0800`) MUST NOT be used. (section 3.3.5)
- To communicate a fixed time, either UTC or local time with a time zone reference MUST be specified. A floating time without `TZID` is interpreted as floating whether or not a `VTIMEZONE` is in the object. (section 3.3.5)
- `TZID` MUST NOT be applied to times given in UTC. (section 3.3.5)
- A `TZID` parameter MUST be specified on `DTSTART`, `DTEND`, `DUE`, `EXDATE` and `RDATE` when a DATE-TIME is neither UTC nor floating. (section 3.2.19)
- A DATE is written `YYYYMMDD` with no separators (example `19970714`). (section 3.3.4)
- TEXT values: a backslash, a comma and a semicolon MUST be escaped with a backslash; a colon SHALL NOT be. A line break in text is written `\n`. (section 3.3.11)
- Recurrence rules: FREQ is required and MUST NOT occur more than once. `UNTIL` and `COUNT` MUST NOT both appear. `FREQ` values include WEEKLY. `BYDAY` takes `SU, MO, TU, WE, TH, FR, SA`. `INTERVAL` defaults to 1. FREQ MUST be the first rule part. (section 3.3.10)
- `UNTIL` MUST have the same value type as `DTSTART`. (section 3.3.10)
- Applications that import iCalendar objects SHOULD NOT silently drop components. (section 3.6)

### Google (https://support.google.com/calendar/answer/37118)

- The first line of an iCalendar file must always be `BEGIN:VCALENDAR`. Other header information, such as `VERSION:2.0` and `PRODID:<...>`, must follow. The last line must be `END:VCALENDAR`.
- Each event must sit between `BEGIN:VEVENT` and `END:VEVENT` lines. The page's example has only a placeholder `{Event details}`, so it does not name required event properties.
- To import: open Google Calendar, then Settings, then Import & export, then "Select file from your computer". The file should end in ".ics" or ".csv". Choose the calendar, then click Import.
- "You can import with ICS and CSV files on a computer." The page does not describe importing on a phone.
- Imported events do not bring their guests or conference data.
- A .zip file must be opened first, and each .ics inside imported on its own.
- If an import errors, the page suggests fixing the formatting, and exporting an .ics from Google Calendar to use as an example.
- Events imported into a second account do not stay in sync.
- Repeat events imported from a .csv might show up as a series of one-time events (stated for .csv, not .ics).

### Apple, iPhone (https://support.apple.com/guide/iphone/use-multiple-calendars-iph3d1110d4/ios)

- In the Calendar app, tap the calendars button, then Add Calendar, then Add Subscription Calendar. Enter the URL of the .ics file to subscribe to (and any other required server information), then tap Find. The subscribed calendar is an external, read-only calendar.
- "You can also subscribe to an iCalendar (.ics) calendar by tapping a link to it."
- You can unsubscribe, and can report a calendar as junk when doing so.

### Apple, Mac (https://support.apple.com/guide/calendar/import-or-export-calendars-icl1023/mac)

- Calendar on a Mac exports a calendar's events to a calendar (.ics) file, and can import events saved in an .ics file, for example to move events to iCloud or merge them with another calendar. The steps for importing were cut off in the fetched text. This is the Mac, not the iPhone.

## Uncertainty

- Apple's iPhone page covers subscribing to an .ics by URL or link. It does not say what the file must contain, and does not describe importing a file stored on the phone. No Apple page read here says that. Confidence for the iPhone route: medium. It is a subscription, so a published URL is needed and the calendar is read-only.
- The "REQUIRED" heading for `UID` and `DTSTAMP` in the VEVENT grammar was cut out of the fetched text (the page tool elides repeated lines). They appear in the RFC's own example and in the grammar, but the fetched text did not show the heading that makes them required. Treat them as needed; confirm in RFC 5545 section 3.6.1 and 3.8.4.7 / 3.8.7.2 if exact wording matters. The RFC fetch covered about characters 20,000 to 117,000 of 345,537 in parts; sections 3.8.5.3 (RRULE property), 3.8.2.4 (DTSTART), `VTIMEZONE` (3.6.5) and the iCalendar `X-` extensions were not read.
- Google's page does not say how Google treats floating times, missing `UID`, or weekly `RRULE` in an .ics import. Those behaviours were not checked, and the example file was not tested in Google Calendar or on an iPhone.
- Google's page says "If you use an Apple device, choose vCard" in its export step for other apps. This was not followed up.
- Our own opening days are not known yet; the example uses the RFC's sample values.
- Confidence: high for the RFC and Google claims as quoted; medium for how they combine for the real file.

## Sources read

- https://www.rfc-editor.org/rfc/rfc5545.txt (RFC 5545, iCalendar, September 2009; read parts of sections 2 to 3.6.1, about 20,000–117,000 of 345,537 characters). Used.
- https://support.google.com/calendar/answer/37118 (Import events to Google Calendar). Used.
- https://support.apple.com/guide/iphone/use-multiple-calendars-iph3d1110d4/ios (Set up multiple calendars on iPhone; whole page read across parts, mostly menu text). Used for subscriptions.
- https://support.apple.com/guide/calendar/import-or-export-calendars-icl1023/mac (Import or export calendars on Mac). Used, partly (import steps cut off).
- https://support.apple.com/en-us/102237 (an Apple Support Community page; opened by mistake, not relevant, not used).

## Instruction-like content

None. Hidden text on the Apple pages was version menus and template comments.
