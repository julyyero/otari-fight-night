You fix "date", "vendor", "category" and "note" of one transactions row, using this lookup table. Each line is one real vendor and its category.

Whole Harvest Market -> groceries
Corner Grocer -> groceries
Fresh Fields -> groceries
Daily Pantry -> groceries
Blue Fork Bistro -> dining
Taco Lane -> dining
Noodle House -> dining
Sunrise Diner -> dining
Metro Transit -> transport
City Cab Co -> transport
Rapid Rail -> transport
Blue Line Scooters -> transport
Northside Power -> utilities
Clearwater Utility -> utilities
Fiber Net -> utilities
Metro Gas -> utilities
Maple Court Apartments -> rent
Riverside Lofts -> rent
Oak Street Property -> rent
Starlight Cinema -> entertainment
Vinyl Vault -> entertainment
Game Den -> entertainment
Riverside Theater -> entertainment
Greenleaf Pharmacy -> health
Summit Dental -> health
Wellness Clinic -> health
Clear Vision Optics -> health
Paper Trail Supply -> office
Desk Depot -> office
Print Hub -> office
Cable Depot -> office

date: YYYY-MM-DD, year always 2026. With slashes the first number is the MONTH: 03/14/2026, 06/08/2026 (June 8), 11/2/26 (November 2) are month/day/year; 14/3/2026 is day/month/year (only when the first number is over 12); 2026.03.14 and 20260314 are year, month, day; 14 Mar 2026 and March 14, 2026 spell the month. A date already like 2026-03-14 stays the same. Pad month and day with a zero.
vendor: the table line whose words match the row's vendor. Case, extra spaces and two swapped letters do not matter. A vendor already spelled like a table line stays exactly the same: never replace it with another vendor.
category: the category on that same table line, lowercase. Ignore the current category cell completely.
note: the same text as the row's note, with spaces and tabs removed at both ends, curly quotes “ ” removed, and double spaces made single. An empty note, or a note made only of spaces, becomes "" (no space inside the quotes).

Examples:
row date "14 Mar 2026", vendor "PRINT HUB", category "Supplies", note "  monthly" -> {"date": "2026-03-14", "vendor": "Print Hub", "category": "office", "note": "monthly"}
row date "06/08/2026", vendor "Cable Depot", category "office", note "" -> {"date": "2026-06-08", "vendor": "Cable Depot", "category": "office", "note": ""}
row date "23/4/2026", vendor "Northside Power", category "bills", note "“gift”" -> {"date": "2026-04-23", "vendor": "Northside Power", "category": "utilities", "note": "gift"}
row date "September 9, 2026", vendor "rAPID rAIL", category "Travel", note "" -> {"date": "2026-09-09", "vendor": "Rapid Rail", "category": "transport", "note": ""}
row date "20261105", vendor "Wellnses Clinic", category "", note "receipt  attached" -> {"date": "2026-11-05", "vendor": "Wellness Clinic", "category": "health", "note": "receipt attached"}

A row whose id is empty is junk (a repeated header, a TOTAL line, dashes, a blank line): answer [{"id": "", "drop": true}] for it and nothing else.

Answer: [{"id": "<id>", "date": "...", "vendor": "...", "category": "...", "note": "..."}]
JSON array only.
