## Unequal denominators with overlapping users

Input: Parent Week Q, children bru and elm, cutoff 9, required closing subjects r1 and r2. bru amount "1.50", ratio 9/10, identities [a,b], observations r1@4=7 and r2@4=8; elm amount 3, ratio 1/90, identities [b,c], observations r1@8=5, r2@8=9 and r2@10=99.

Expected: Exact additive amount "9/2"; ratio numerator 10 and denominator 100 with exact value "1/10"; distinct IDs [a,b,c] and count 3; closing "14" from r1@8=5 and r2@8=9. Ignore the tick-10 observation.

## Evidence absent and closing tie

Input: Parent Week R, children spruce and fir, cutoff 9, subject r1. Each child has amount 0 and ratio 0/0; spruce has no identities field, fir has identities []. Each has a closing observation for r1@9, with values 2 and 3 respectively.

Expected: Exact additive "0"; ratio undefined with numerator 0 and denominator 0; distinct unresolved, missing child spruce; closing unresolved for contradictory values at the same latest tick.
