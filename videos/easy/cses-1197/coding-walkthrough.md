# C++ coding walkthrough

1. Store every directed edge with a `long long` weight.
2. Create zero-filled distances and `-1` parents.
3. Reset `last_updated` before each of exactly `n` passes.
4. On a strict relaxation, update distance, parent, and `last_updated`.
5. Print `NO` if the final pass changes nothing.
6. Otherwise move `n` parent steps from the last update.
7. Collect parents until the starting vertex repeats, reverse, and print.
8. Preserve the all-zero initialization; it is what finds disconnected cycles.
