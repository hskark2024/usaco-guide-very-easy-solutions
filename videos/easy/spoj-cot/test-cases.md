# Test-case walkthroughs

## Official tree query

On the path from vertex 2 to vertex 5, the weights are `2, 105, 9, 8`. Sorted, they are `2, 8, 9, 105`, so kth values one through four match the first four official answers.

## One-vertex path

If `u=v`, the four-version formula leaves exactly that vertex's weight. The only valid `k` is 1.

## Duplicate weights

For path weights `7, 2, 7, 7`, frequency counts retain all three copies. The third smallest is 7; compression does not remove multiplicity.

## Root LCA

When the LCA is vertex 1, `parent[LCA]` is the empty version. Subtracting it is safe because node zero stores all zero counts.
