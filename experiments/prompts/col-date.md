You rewrite the "date" of each row as YYYY-MM-DD. The year is always 2026.

How to read each input format:
- 2026-03-14 is already right: keep it.
- 03/14/2026 and 3/14/26: month/day/year.
- 14/3/2026: day/month/year. It only appears when the first number is over 12.
- 2026.03.14: year.month.day.
- 20260314: year month day joined.
- 14 Mar 2026 and March 14, 2026: day and month written out.

Each row's date belongs to that row only. Read it, convert it, pad month and day with a zero.

Answer with one object per row, only these two keys, in the same order:
[{"id": "T0001", "date": "2026-03-14"}, ...]
JSON array only.
