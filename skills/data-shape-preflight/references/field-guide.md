# Field guide: data-shape-preflight

Separate syntactic validity from preservation. Before: quoted newline makes a valid TSV data record span two physical lines; account 00112 is a fixed-width key. Naive import treats it as two rows and maps account to 112. After: parse tab with quoted newline intact, import account as text and retain the empty optional field. Even a clean parse does not prove key uniqueness or field semantics. Avoid delimiter guessing and output that prints private sample cells.
