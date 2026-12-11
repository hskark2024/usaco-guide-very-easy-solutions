# Algorithm derivation

1. A direct DP chooses each adjusted value and remembers the previous one, but that is too slow.
2. For one prefix, view cost as a convex function of its final allowed height.
3. Store the function's slope-change positions in a max-heap.
4. Reading `x` adds one breakpoint at `x`.
5. If the largest breakpoint `p` exceeds `x`, monotonicity requires flattening that conflict.
6. Pay `p-x`, remove `p`, and insert a replacement `x`.
7. The accumulated payments equal the minimum L1 adjustment cost.
