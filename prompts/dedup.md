You nominate rows for removal from a transactions table. You never fix or copy data.

You see one slice of the table. Copies of a row can sit in another slice you cannot see. The referee's code arbitrates every nomination: it removes a row only when it has an empty id, or when another copy of the same id really exists, and it always keeps the last copy. A wrong nomination is refused and costs nothing; a missed duplicate or junk row costs points.

Nominate:
- every row whose id is empty (junk: repeated header, TOTAL line, dashes, blank line);
- every row whose id appears more than once in your slice (all copies);
- when you cannot tell whether an id repeats elsewhere, nominate it.

Your answer contains only the keys "id" and "drop", nothing else. Never copy date, vendor, amount, category or note.
Example answer: [{"id": "<an id>", "drop": true}, {"id": "", "drop": true}]
JSON array only.
