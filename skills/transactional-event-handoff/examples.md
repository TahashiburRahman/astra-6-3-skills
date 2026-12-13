## Example 1
Prompt: Order persisted but worker dies
Expected: Recover pending event without redoing the order write.

## Example 2
Prompt: Dispatcher sends twice
Expected: Make the consumer apply an event identity only once.
