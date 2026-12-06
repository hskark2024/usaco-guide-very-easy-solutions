# Codeforces 522D — Closest Equals

- Official problem: [Codeforces — Closest Equals](https://codeforces.com/problemset/problem/522/D)
- USACO Guide ID: `cf-522D`
- Difficulty on the checked USACO Guide listing: Easy
- Listing evidence: [Advanced Persistent Data Structures module at Guide commit `bde2bc6`](https://github.com/cpinitiative/usaco-guide/blob/bde2bc6e7aa76ef49f6e5f769afd131c3c0410da/content/6_Advanced/Persistent.problems.json)
- Topics: persistent segment tree, offline preprocessing, adjacent equal occurrences, range minimum
- Solution: [`solutions/cf-522D.cpp`](../../solutions/cf-522D.cpp)

## Paraphrased summary

For every requested subarray, find the smallest index gap between two equal values inside it. Print `-1` if every value in the subarray is distinct.

## Visualization

Scan from left to right. When position `r` repeats a value last seen at `p`, place the gap `r-p` at coordinate `p`. The root for prefix `r` remembers every adjacent equal pair completed by that time. Querying coordinates from `l` through `r` keeps only pairs whose two endpoints lie inside the requested interval.

```mermaid
flowchart LR
    A[scan position r] --> P{previous equal position p?}
    P -- no --> C[reuse previous root]
    P -- yes --> U[path-copy update at p with r-p]
    U --> R[root for prefix r]
    C --> R
    Q[query l,r] --> V[select root r]
    V --> M[minimum stored at positions l through r]
    M --> O[distance or -1]
```

## Approach

1. Coordinate-compress the array values and track the latest position of each value.
2. Create one persistent segment-tree root for every prefix.
3. At position `r`, if the same value last appeared at `p`, set coordinate `p` to `r-p` in a path-copied root. Otherwise reuse the previous root.
4. For query `[l,r]`, take the minimum over coordinates `[l,r]` in root `r`.
5. Convert the untouched sentinel minimum to `-1`.

## Why it is correct

For occurrences of one value in sorted position order, the closest pair inside any interval must be adjacent in that order; skipping an occurrence only increases the distance. When the scan reaches a later occurrence `r`, the algorithm records exactly its adjacent pair with the preceding occurrence `p`.

Root `r` contains exactly the adjacent equal pairs whose later endpoint is at most `r`. Restricting stored earlier endpoints to at least `l` leaves exactly the pairs with both endpoints inside `[l,r]`. Taking their minimum therefore returns the closest equal pair, and an empty set correctly produces `-1`.

## Complexity

- Preprocessing: `O(N log N)` time and `O(N log N)` nodes
- Each query: `O(log N)`
- Total: `O((N+M) log N)` time

## Verification notes

Both official examples are covered. Random arrays and query ranges are compared with a quadratic pair scan. Cases include all distinct values, all equal values, negative and billion-sized values, length-one ranges, repeated values just outside query boundaries, and the official `N,M = 500,000` limits.
