# Rollup evidence and failure modes

Work in a compact receipt with one row per parent and measure. Pin currency
or unit, included populations, null semantics, bucket shape and as-of time
before running an arithmetic check. If two source cuts overlap in time,
reconcile raw event IDs or explicit child assignment first; summing values
will double count even if arithmetic is exact.

| Symptom | Bad shortcut | Decision |
| --- | --- | --- |
| Source shows 9/10 and 1/90 | Average the displayed 90% and 1.11% | Sum numerator 10 and denominator 100; the rate is 10%. |
| Child distinct counts 2 and 2 | Report 4 | If sets are {elm,ash} and {ash,oak}, return 3. If identities are unavailable, mark unresolved. |
| Count is zero after filtering | Treat every blank as zero | Empty observed set is zero; missing source evidence is unresolved. |
| Two snapshot rows at close | Sum 12 and 10 | For the same subject choose the later one; sum latest values only across distinct subjects. |
| Snapshot and later correction | Use latest report export timestamp | Select by observation tick and cutoff, before choosing latest by subject. |
| Equal latest ticks, different values | Last input file wins | Mark the closing measure unresolved; no stable policy was supplied. |

## Supported helper schema

Input JSON keys: `parent` (label), `cutoff` (integer tick), `children`
(array of expected disjoint child bucket IDs), `subjects` (array of required
closing subject IDs), `rows` (array of leaf rows). Every row names `child`
and may contain `amount` (integer or exact decimal string), `ratio` (object
with integer `n`, `d`, where 0 ≤ n ≤ d), `identities` (array of canonical
IDs), `closing` (array of objects with `subject`, `tick`, and `value`,
as integer or exact decimal string). An explicit empty identities list is
evidence, an absent field is not. For a nonclosing receipt use an empty
`subjects` list and explicit empty `closing` per child.

Output carries exact additive and closing values as rational strings
(`"12"`, `"3/2"`) and ratio as exact rational string plus unreduced
numerator and denominator. Closing selection exposes subject, tick and
source child IDs; equal-value observations at the same winning tick are
retained as co-sources. The helper does not read timestamps or choose a
carry-forward rule. In production, refuse to compare unaligned calendars,
units, or meaningless denominators; do not try to repair them automatically.
