# C++ coding walkthrough

1. Read `n` and create `priority_queue<long long>` as a max-heap.
2. Keep `minimum_moves` as `long long` because the answer can exceed 32 bits.
3. For each input value, push it once.
4. Compare `breakpoints.top()` with the current value.
5. On a violation, add their difference, pop the top, and push the current value again.
6. Print the accumulated cost; the actual adjusted array is not required.
