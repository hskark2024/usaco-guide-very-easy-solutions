# C++ coding walkthrough

1. Give each node a character, random priority, size, lazy flag, and two children.
2. Make `apply_reverse` swap children and toggle the flag.
3. Make `push` pass a pending reversal to both children.
4. Call `push` before `split` or `merge` inspects child order.
5. Isolate one-based `[a,b]` with split counts `b` and `a-1`.
6. Mark the middle, then merge all pieces in the same outside order.
7. Push flags during iterative in-order output.
