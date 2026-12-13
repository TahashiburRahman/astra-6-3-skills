## Both strata reverse the pooled comparison

Prompt: "Write the rate comparison for two fictional dispatch teams." Input:

```json
[
  {"stratum":"local","a":[9,10],"b":[80,100]},
  {"stratum":"regional","a":[20,100],"b":[1,10]}
]
```

Expected: A has the higher rate in each stratum, but the lower pooled rate. Show the unequal mix; don't infer A causes an improvement.

## Zero observations

Prompt: "Compare A and B in all strata." One stratum has A `[0,0]`.
Expected: Report the missing rate, not 0%; do not silently remove this stratum and claim complete coverage.
