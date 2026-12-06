# Algorithm derivation

1. A node stores maximum, AND of all values, and OR of all values.
2. `all_or XOR all_and` marks bits that differ inside the interval.
3. Range AND affects the zero bits of its mask; stay at a node when none are mixed.
4. Range OR affects the one bits of its mask; use the same uniform-bit test.
5. Encode lazy work as `(value & and_mask) | or_mask` and compose functions in order.
6. If the test fails, push and recurse; pull all three summaries afterward.
7. Query maximum with a normal segment-tree traversal.
