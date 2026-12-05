# Algorithm derivation

1. Store each interval's sum for type-1 queries.
2. Also store each interval's maximum.
3. During modulo by `x`, skip a disjoint interval or one with maximum below `x`.
4. At a surviving leaf, assign `value % x`.
5. Pull sum and maximum after recursion.
6. Handle point assignment by changing one leaf and pulling upward.
7. A changed positive value falls below half its old value, so expensive leaf visits amortize logarithmically.
