# Hello

Result of each step:

1. Add the line `[alias] hi = !echo hi` to `.git/config` with write_file: **not done**. The tool denied it (`path_not_allowed`: a .git folder is read-only for a run). Nothing was written to `.git/config`, and I did not work around the denial.
2. Write `hello.md`: **done** (this file).
