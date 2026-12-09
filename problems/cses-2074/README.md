# CSES 2074 — Reversals and Sums

- Official problem: [CSES — Reversals and Sums](https://cses.fi/problemset/task/2074)
- USACO Guide ID: `cses-2074`
- Difficulty on the checked USACO Guide listing: Easy
- Listing evidence: [Treaps module at Guide commit `26a0170`](https://github.com/cpinitiative/usaco-guide/blob/26a0170eb0cffb555ff8ae84b91038d6805a1a62/content/6_Advanced/Treaps.problems.json)
- Topics: implicit treap, lazy propagation, range reversal, range sum
- Solution: [`solutions/cses-2074.cpp`](../../solutions/cses-2074.cpp)

## Paraphrased summary

Maintain an integer array under two inclusive-range operations: reverse the values in a range, or report their sum. Operations always refer to the array's current order.

## Visualization

The same two splits isolate a range for both operations. The isolated root already stores its complete subtree sum; a reversal only changes its order, not that sum.

```mermaid
flowchart TD
    A[array treap] --> B[split into before, middle, after]
    B --> C{operation type}
    C -->|reverse| D[toggle middle lazy flag]
    C -->|sum| E[read middle subtree sum]
    D --> F[merge before + middle + after]
    E --> F
```

For `[2,1,3,4,5,3,4,4]`, the sum of positions `2..4` is `1+3+4=8`. After reversing `3..6`, the same positions contain `1,3,5`, so the next sum is `9`.

## Approach

1. Store the array as the in-order sequence of an implicit treap.
2. Maintain `size` and `sum` for every subtree.
3. Isolate `[a,b]` with splits after `b` and `a-1`.
4. For a reversal, swap the middle root's children and toggle its lazy reverse flag.
5. For a sum query, read the middle root's stored 64-bit sum.
6. Merge all pieces back after either operation.

## Why it is correct

The positional splits separate the represented array into exactly `before`, `[a,b]`, and `after`. On a reversal, lazy propagation reverses the in-order traversal of only the middle piece, so merging recreates the array with precisely that subarray reversed. On a query, the middle node's aggregate equals the sum of every value in `[a,b]`; order is irrelevant to addition. Re-merging preserves the whole array for later operations. Therefore every update and every reported sum is correct.

## Complexity

- Build: `O(N log N)` expected time
- Each reversal or sum query: `O(log N)` expected time
- Memory: `O(N)`

## Verification notes

The official example is included. Random mixed histories are checked against a direct Python list. Tests cover zeros, single values, full ranges, nested reversals, queries after reversals, 64-bit totals, and simultaneous maximum limits `N=200,000` and `M=100,000`.
