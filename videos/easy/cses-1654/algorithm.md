# Algorithm derivation

1. Count the exact frequency of every 20-bit value.
2. Copy it to `sub` and add each mask into supersets.
3. Copy it to `super` and add each mask into subsets.
4. `sub[x]` counts values `y` with `x | y = x`.
5. `super[x]` counts values `y` with `x & y = x`.
6. Values disjoint from `x` are submasks of `ALL ^ x`.
7. The third answer is `n - sub[ALL ^ x]`.
