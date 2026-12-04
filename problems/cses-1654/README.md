# CSES — SOS Bit Problem

- Official problem: [CSES — SOS Bit Problem](https://cses.fi/problemset/task/1654)
- USACO Guide ID: `cses-1654`
- Difficulty on the checked USACO Guide listing: Easy
- Listing evidence: [SOS DP module at Guide commit `2c0b55f`](https://github.com/cpinitiative/usaco-guide/blob/2c0b55ffce28cf9be465370eca752426cdca59f7/content/5_Plat/DP_SOS.problems.json)
- Topics: SOS DP, submasks, supermasks, bitwise complements
- Solution: [`solutions/cses-1654.cpp`](../../solutions/cses-1654.cpp)

## Paraphrased summary

For each number `x` in the input, report how many input numbers use only bits from `x`, how many contain every bit of `x`, and how many share at least one set bit with `x`.

## Visualization

Think of every 20-bit number as a set. One transform pushes counts upward to supersets, while the other pushes counts downward to subsets. The third question becomes the complement of a disjointness count.

```mermaid
flowchart TD
    F[exact frequencies] --> A[subset zeta transform]
    F --> B[superset zeta transform]
    X[query x] --> A
    X --> B
    X --> C[20-bit complement]
    C --> A
    A --> Q1[y subset of x]
    B --> Q2[y superset of x]
    A --> Q3[n minus y subset of complement]
```

## Approach

1. Count the exact frequency of each value below `2^20`.
2. Build `sub[mask]`, the sum of frequencies over all submasks.
3. Build `super[mask]`, the sum of frequencies over all supermasks.
4. For each `x`, output `sub[x]` and `super[x]` for the first two conditions.
5. Values disjoint from `x` are submasks of `ALL ^ x`, so output `n - sub[ALL ^ x]` for the third condition.

## Why it is correct

The subset transform includes a value `y` in `sub[x]` exactly when every bit of `y` is also in `x`, equivalent to `x | y = x`. The superset transform includes `y` in `super[x]` exactly when `y` contains every bit of `x`, equivalent to `x & y = x`. Finally, `x & y = 0` exactly when `y` is a submask of the 20-bit complement of `x`; subtracting those disjoint values from all `n` values counts the nonzero intersections.

## Complexity

- Time: `O(20 * 2^20 + n)`
- Memory: `O(2^20 + n)`

## Verification notes

The official sample is a smoke test. Hundreds of random small arrays are compared with a literal pairwise checker, and a maximum-length repeated-value case checks the official `n` bound and duplicate counting.
