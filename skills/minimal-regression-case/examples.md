## Case 1

Prompt: April report drops a sale of 7 near midnight on Apr 30. Contract includes final day.

Expected: Fixture includes next-day sale of 11; April changes 0 to 7, May includes 11 and setup proves both input rows loaded.

## Case 2

Prompt: UI shows numeric labels 10 before 2; service comparator already sorts numerically.

Expected: Two-item fixture goes through rendering; observed order [10,2], expected [2,10]. Keep labels and count unchanged.
