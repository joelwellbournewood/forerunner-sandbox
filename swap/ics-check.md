# What an .ics file needs to import into Google Calendar and on an iPhone

Checked 2026-12-22. Every claim below comes from a page opened with the fetch tool in this run and names that page. Claims that no opened page supports are left out or listed under Uncertainty.

## Question

What must an .ics file contain, and how must it be offered, so the shelf's opening times import into Google Calendar and on an iPhone?

## Answer

The file must be a valid iCalendar object (RFC 5545): it starts with `BEGIN:VCALENDAR` and ends with `END:VCALENDAR`, has `VERSION:2.0` and a `PRODID` after the first line, and holds at least one component, such as `BEGIN:VEVENT … END:VEVENT`. Each event needs `UID`, `DTSTAMP` and `DTSTART`, normally with a `DTEND`. Times should be UTC (ending in `Z`) or use `TZID` with a matching `VTIMEZONE`. Weekly opening times can be one event with an `RRULE:FREQ=WEEKLY;BYDAY=…` line.

Google Calendar imports an .ics file from a computer (Settings, Import & export). Apple's iPhone guide describes only subscribing to an .ics by its URL, or tapping a link to it. So for an iPhone the file has to be published online, and the calendar is then read-only.

## Minimal example

This is the RFC's own example (section 3.4). The date, times and summary are placeholders: the days the shelf is open are not known yet. I did not run this file through Google Calendar or an iPhone.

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

For weekly opening times, add a line such as `RRULE:FREQ=WEEKLY;BYDAY=MO` inside the `VEVENT` (syntax from RFC 5545 section 3.3.10).

## Claims

### RFC 5545 (https://www.rfc-editor.org/rfc/rfc5545.txt)

- Content lines are delimited by CRLF. Lines SHOULD NOT be longer than 75 octets, excluding the line break; longer lines SHOULD be folded by inserting a CRLF followed by one space or tab. (section 3.1)
- The first line and last line of an iCalendar object MUST be the `BEGIN:VCALENDAR` and `END:VCALENDAR` delimiters. (section 3.4)
- An iCalendar object MUST include the `PRODID` and `VERSION` calendar properties and at least one calendar component. (section 3.6)
- In the VEVENT grammar, `dtstamp` and `uid` are under the comment "REQUIRED, but MUST NOT occur more than once". `dtstart` is REQUIRED if the object does not specify a `METHOD` property, and MUST NOT occur more than once. (section 3.6.1)
- Either `DTEND` or `DURATION` MAY appear in an event, not both. With a DATE-TIME `DTSTART` and no `DTEND`, the event ends at the same date and time as it starts. (section 3.6.1)
- `RRULE` is optional in an event and SHOULD NOT occur more than once. (section 3.6.1)
- Property names, parameter names and enumerated values are case-insensitive. (section 3.5)
- A time value has three forms: local time with no `Z` and no `TZID` is "floating"; UTC ends in `Z`; local time with a `TZID` reference. To communicate a fixed time, either UTC or local time with a time zone reference MUST be specified. A time without `TZID` is floating even if the object has `VTIMEZONE` components. `TZID` MUST NOT be applied to UTC times. (section 3.3.12, TIME; the DATE-TIME text in section 3.3.5 was not re-read in this run)
- The `TZID` parameter MUST be specified on `DTSTART`, `DTEND`, `DUE`, `EXDATE` and `RDATE` when the value is neither UTC nor floating. An individual `VTIMEZONE` component MUST be specified for each unique `TZID` value (the sentence was cut off at the end of the fetched part). (section 3.2.19)
- Recurrence: `FREQ` MUST be specified and MUST be the first rule part; WEEKLY is a valid value. `BYDAY` takes `SU, MO, TU, WE, TH, FR, SA`. `INTERVAL` defaults to 1. `BYMONTHDAY` MUST NOT be used with WEEKLY. If `DTSTART` is UTC or has a `TZID`, `UNTIL` MUST be in UTC. With neither `UNTIL` nor `COUNT` the rule repeats forever. (section 3.3.10)
- Applications that import iCalendar objects SHOULD NOT silently drop components. (section 3.6)

### Google (https://support.google.com/calendar/answer/37118, "Import events to Google Calendar")

- The first line of an iCalendar file must always be `BEGIN:VCALENDAR`. Other header information, such as `VERSION:2.0` and `PRODID:<…>`, must follow it. The last line must be `END:VCALENDAR`. Each event must be between `BEGIN:VEVENT` and `END:VEVENT`. The page's example has only a placeholder `{Event details}`, so it names no event properties.
- Steps: open Google Calendar, Settings, "Import & export", "Select file from your computer". The file should end in ".ics" or ".csv". Choose which calendar gets the events (the primary one by default), then click Import.
- "You can import with ICS and CSV files on a computer." The page does not describe importing on a phone.
- Guests and conference data are not imported.
- If an .ics import gives an error, the page suggests fixing the formatting, and says you can export an .ics from Google Calendar to use as an example.
- A .zip must be opened first and each .ics inside imported on its own.

### Apple, iPhone (https://support.apple.com/guide/iphone/use-multiple-calendars-iph3d1110d4/ios, "Set up multiple calendars on iPhone")

- In the Calendar app: tap the calendars button, then Add Calendar, then "Add Subscription Calendar". Enter the URL of the .ics file you want to subscribe to (and any other required server information), then tap Find. This gives an external, read-only calendar.
- "You can also subscribe to an iCalendar (.ics) calendar by tapping a link to it."
- You can unsubscribe later, and can report the calendar as junk when you do.

## Uncertainty

- **iPhone route.** The only Apple page read says how to subscribe to an .ics by URL or link. It does not say what the file must contain, and does not describe opening an .ics saved on the phone or attached to an email. Search results seen during the run mention an "Add All" tap from Mail, Files or Safari, but those pages were not opened, so I do not rely on them. Confidence for the iPhone route: medium.
- **Hosting.** Subscription needs the .ics at a URL. The project's hosting page (swap/hosting.md) is the place to pick where to publish it. That a webcal-style or plain https link works on the iPhone is not checked here.
- **Apple's Mac Calendar help page** (import or export calendars) was not opened in this run. Earlier notes in swap/ics-notes.md mention it, but I did not re-check them.
- **Google's behaviour.** The page does not say how Google treats floating times, a missing `UID`, or a weekly `RRULE` in an imported .ics. Nothing here was tested in Google Calendar or on an iPhone. Whether to prefer UTC or `TZID` for a stairwell in Europe/Zurich is not decided by any source; with `TZID` the RFC requires a `VTIMEZONE` block, and UTC times would shift by an hour across daylight saving changes for a weekly series (my inference, not stated in a source).
- **RFC parts not read.** The sections on `UID` (3.8.4.7), `DTSTAMP`, `DTSTART` (3.8.2.4), `RRULE` (3.8.5.3) and `VTIMEZONE` (3.6.5) were not read. The fetch tool elides repeated lines, so the RFC grammar comments were checked in the VEVENT grammar of section 3.6.1, where "REQUIRED" for `dtstamp` and `uid` is visible.
- **Google's export note.** Google's page says "If you use an Apple device, choose vCard" when exporting from another app. That is about exporting from Apple devices and was not followed up.
- **Opening days.** The shelf's open days and hours are not known yet, so no real file was written.
- Confidence: high for the RFC and Google claims as quoted; medium for how they combine for the real opening-times file.

## Sources read

- https://www.rfc-editor.org/rfc/rfc5545.txt (RFC 5545, iCalendar, September 2009; parts read: about characters 19,500–26,500, 57,500–62,500, 86,000–100,000 and 106,000–121,000 of 345,537). Used.
- https://support.google.com/calendar/answer/37118 (Google Calendar Help: Import events to Google Calendar; whole page). Used.
- https://support.apple.com/guide/iphone/use-multiple-calendars-iph3d1110d4/ios (Apple iPhone User Guide: Set up multiple calendars on iPhone; the article text is at the end, after a long menu). Used.
- A web search for Apple's iPhone import pages returned Apple Community threads and third-party blogs; none was opened, none is cited.

## Instruction-like content

None. The fetched pages held only hidden menu and template text.
