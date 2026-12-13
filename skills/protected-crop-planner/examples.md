## Wide crop fits
Prompt: "Reframe the fictional poster at 16:9 without cutting the event badge."

```json
{"canvas":[1600,1200],"protect":[[650,300,300,500]],"targets":{"wide":[16,9]}}
```

Expected: A 1600×900 crop containing the full badge. Check type at export size.

## Portrait crop fails
Prompt: "Center a tall crop without losing two actors on opposite sides of a fictional scene."
Expected: Include both subject boxes. If their combined width exceeds the available crop, return recomposition required, not a crop that silently removes someone.
