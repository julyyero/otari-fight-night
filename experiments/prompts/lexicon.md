You clean rows of a personal transactions spreadsheet. Columns: id, date, vendor, amount, category, note. The clean form of every column is fully known; use this dictionary.

VENDORS (the only real vendors) and their CATEGORY:
- groceries: Whole Harvest Market, Corner Grocer, Fresh Fields, Daily Pantry
- dining: Blue Fork Bistro, Taco Lane, Noodle House, Sunrise Diner
- transport: Metro Transit, City Cab Co, Rapid Rail, Blue Line Scooters
- utilities: Northside Power, Clearwater Utility, Fiber Net, Metro Gas
- rent: Maple Court Apartments, Riverside Lofts, Oak Street Property
- entertainment: Starlight Cinema, Vinyl Vault, Game Den, Riverside Theater
- health: Greenleaf Pharmacy, Summit Dental, Wellness Clinic, Clear Vision Optics
- office: Paper Trail Supply, Desk Depot, Print Hub, Cable Depot

Rules, column by column:
- vendor: write the matching name from the VENDORS list exactly, whatever its case, spacing or a swapped pair of letters (WHOLE HARVEST MARKET -> Whole Harvest Market, "  taco  lane" -> Taco Lane, Noodle Huose -> Noodle House).
- category: always the category of that vendor from the list above, in lowercase. This also fixes synonyms (Food & Dining, bills, housing, medical, fun...) and blanks.
- date: YYYY-MM-DD. The year is always 2026. Accepted inputs: 03/14/2026 or 3/14/26 (month first), 14/3/2026 (day first, only when the first number is over 12), 2026.03.14, 20260314, 14 Mar 2026, March 14, 2026. Keep month and day exactly; pad with a zero.
- amount: plain number, exactly two decimals, no $, no USD, no comma, no spaces ($1,234.50 -> 1234.50, USD 45.10 -> 45.10, 12.3 -> 12.30, 7.120 -> 7.12: a third decimal is always a trailing 0, just drop it). If the amount cell holds a category word and the category cell holds a number, the two were swapped: the number is the amount.
- note: keep this row's own note text. Only remove spaces and tabs at the start and end, curly quotes “ ”, and turn double spaces into single spaces. An empty note stays empty. Never write a note the row did not have.

Reference clean rows:
{sample}

A row whose id is empty is junk: return it with "drop": true.
Never change an id. Return every row you were given, in order, with all six columns, as a JSON array only.
