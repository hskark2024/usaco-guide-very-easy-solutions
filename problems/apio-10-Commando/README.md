# APIO 2010 — Commando

- Official problem: [DMOJ mirror — APIO 2010 Commando](https://dmoj.ca/problem/apio10p1)
- USACO Guide ID: `apio-10-Commando`
- Difficulty on the checked USACO Guide listing: Easy
- Listing evidence: [Convex Hull Trick module at Guide commit `c8e1d83`](https://github.com/cpinitiative/usaco-guide/blob/c8e1d834d2aed8da882c87f5e60e6207c583e6a5/content/5_Plat/Convex_Hull_Trick.problems.json)
- Topics: dynamic programming, prefix sums, convex hull trick
- Solution: [`solutions/apio-10-Commando.cpp`](../../solutions/apio-10-Commando.cpp)

## Paraphrased summary

An ordered army is divided into consecutive groups. A group whose total size is `s` earns `A*s^2 + B*s + C`, where `A` is negative. Choose the divisions that maximize total effectiveness.

## Visualization

The slow transition tries every earlier cut. Expanding the square separates the current prefix from the earlier prefix, turning each earlier cut into a line.

```mermaid
flowchart LR
    P[prefix sum P i] --> R[expand A times P i minus P j squared]
    R --> L[earlier j becomes one line]
    L --> Q[query all lines at P i]
    Q --> D[obtain dp i]
    D --> N[insert line for i]
    N --> Q
```

## Approach

1. Let `P[i]` be the total size of units `1..i`.
2. Start from `dp[i] = max(dp[j] + A(P[i]-P[j])^2 + B(P[i]-P[j]) + C)`.
3. Move current-only terms outside the maximum.
4. Insert the line with slope `-2*A*P[j]` and intercept `dp[j] + A*P[j]^2 - B*P[j]`.
5. Query at `P[i]`, add `A*P[i]^2 + B*P[i] + C`, then insert state `i`.
6. Since sizes are positive and `A<0`, both slopes and query points increase. Use a deque hull with exact cross products.

## Why it is correct

Every valid final group begins immediately after exactly one prefix `j`. The quadratic expansion is algebraically identical to the original group score, so the line for `j` evaluates to precisely the part of that transition depending on `j`. The maximum line therefore selects the best final cut among all possibilities.

The hull keeps exactly the lines that can be maximal for some future increasing query. Its intersection test removes only lines whose winning interval is empty, and its front-removal rule discards a line only after the next line becomes at least as good and will stay better. Starting with the empty prefix and applying the recurrence in order proves by induction that every computed `dp[i]` is optimal.

## Complexity

- Time: `O(N)`.
- Memory: `O(N)`.

## Verification notes

Tests cover one unit, strongly negative quadratic terms, negative and positive linear terms, and competing cut positions. Random small inputs are compared with an independent `O(N^2)` partition DP. A maximum-size input checks both performance and 64-bit arithmetic.
