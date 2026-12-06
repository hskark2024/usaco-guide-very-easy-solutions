# C++ coding walkthrough

1. Define a node with `maximum`, `all_and`, `all_or`, `lazy_and`, and `lazy_or`.
2. Merge children with maximum, bitwise AND, and bitwise OR.
3. Write `apply_function` to transform all summaries and compose the lazy masks.
4. In AND update, test `mixed_bits & ~mask`.
5. In OR update, test `mixed_bits & mask`.
6. Push before descending and pull after changing children.
7. Convert the input's inclusive one-based ranges to zero-based ranges.
