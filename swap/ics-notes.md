# What an .ics file needs to import into Google Calendar and on an iPhone

Status: PARTIAL. Google's help page is read. RFC 5545 and Apple's import instructions are not yet read (see Uncertainty). Nothing below comes from memory; claims without a source were left out.

## Answer

Google's help page says an .ics file must start with `BEGIN:VCALENDAR`, carry header lines such as `VERSION:2.0` and a `PRODID`, hold each event between `BEGIN:VEVENT` and `END:VEVENT`, and end with `END:VCALENDAR`. Google imports .ics files only through Calendar on a computer. What an iPhone needs, and what RFC 5545 requires for each event, are not yet checked.

## Claims

- The first line of an iCalendar file must always be `BEGIN:VCALENDAR`. Other header information, such as `VERSION:2.0` and `PRODID:<...>`, must follow it. The last line must be `END:VCALENDAR`. (https://support.google.com/calendar/answer/37118)
- Each event must sit between `BEGIN:VEVENT` and `END:VEVENT` lines. The page's example shows `VERSION:2.0`, `PRODID`, then one or more `BEGIN:VEVENT … END:VEVENT` blocks, then `END:VCALENDAR`. It says the file can hold more information, but these are the required parts. (https://support.google.com/calendar/answer/37118)
- The page does not say which properties an event needs (for example UID, DTSTAMP, DTSTART). It only has the placeholder `{Event details}`. (https://support.google.com/calendar/answer/37118)
- To import in Google Calendar: open Google Calendar, then Settings, then Import & export, then "Select file from your computer". The file should end in ".ics" or ".csv". Choose the calendar to add the events to (by default the primary calendar), then click Import. (https://support.google.com/calendar/answer/37118)
- The page says "You can import with ICS and CSV files on a computer." It does not describe importing from a phone. (https://support.google.com/calendar/answer/37118)
- Imported events do not bring their guests or conference data. (https://support.google.com/calendar/answer/37118)
- A .zip file must be opened first, and each .ics file inside imported individually. (https://support.google.com/calendar/answer/37118)
- If an import errors, the page says you might be able to fix the formatting. It suggests exporting an .ics from Google Calendar to use as an example. (https://support.google.com/calendar/answer/37118)
- Events imported into a second account do not stay in sync. (https://support.google.com/calendar/answer/37118)
- Repeat events imported from a .csv might show up as a series of one-time events. This is stated for .csv, not .ics. (https://support.google.com/calendar/answer/37118)

## Uncertainty

- RFC 5545 (https://www.rfc-editor.org/rfc/rfc5545.txt) was NOT read. So the required properties of VCALENDAR and VEVENT (UID, DTSTAMP, DTSTART, and so on), line folding, CRLF line endings, date and time and time zone rules, and RRULE for weekly opening times are unconfirmed here.
- Apple's guidance on adding an .ics file on an iPhone was NOT found. The only Apple page opened was "Set up multiple calendars on iPhone" (https://support.apple.com/guide/iphone/use-multiple-calendars-iph3d1110d4/ios). Only the first 6,000 of 35,607 characters were read, and that was navigation menu text. It says nothing about .ics. Nothing about the iPhone is confirmed.
- Google's page says "If you use an Apple device, choose vCard" in its export step for other apps. This is odd for calendar events and was not checked further.
- Confidence: high for the Google claims above (read 2026-12-22). None for RFC 5545 or Apple.

## Sources read

- https://support.google.com/calendar/answer/37118 (Import events to Google Calendar, read 2026-12-22). Used.
- https://support.apple.com/guide/iphone/use-multiple-calendars-iph3d1110d4/ios (Set up multiple calendars on iPhone, read 2026-12-22, first 6,000 characters only). Not relevant to .ics.
- Not opened: https://www.rfc-editor.org/rfc/rfc5545.txt

## Instruction-like content

None. The pages' hidden text was page menus and footers.
