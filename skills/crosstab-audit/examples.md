## Case 1

Prompt: Run audit on a JSON array of two objects, {"stratum":"local","a":[9,10],"b":[80,100]} and {"stratum":"regional","a":[20,100],"b":[1,10]}.

Expected: A trails pooled at 29/110 vs 81/110, leads both strata, and equal weighting gives A a 10-point lead. No causal claim.

## Case 2

Prompt: A stratum has A [0,0] and B [2,5].

Expected: Reject complete comparison; A rate undefined, not 0%. Don't silently remove strata.
