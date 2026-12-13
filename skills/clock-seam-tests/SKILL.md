---
name: clock-seam-tests
description: Use when time-sensitive software behavior currently depends on real clocks or sleeps.
---

# Clock Seam Tests

1. Differentiate wall time, calendar time and monotonic elapsed time.
2. Add the smallest injectable clock at the decision boundary.
3. Plan before, exactly-at and after cases without waiting for real time.
