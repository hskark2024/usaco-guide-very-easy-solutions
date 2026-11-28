# The Fair Nut and Rectangles

- Official problem: [Codeforces 1083E — The Fair Nut and Rectangles](https://codeforces.com/contest/1083/problem/E)
- USACO Guide ID: `cf-1083E`
- Difficulty on the checked USACO Guide listing: Easy
- Listing evidence: [Convex Hull Trick module at Guide commit `c8e1d83`](https://github.com/cpinitiative/usaco-guide/blob/c8e1d834d2aed8da882c87f5e60e6207c583e6a5/content/5_Plat/Convex_Hull_Trick.problems.json)
- Topics: dynamic programming, convex hull trick, monotone queries
- Solution: [`solutions/cf-1083E.cpp`](../../solutions/cf-1083E.cpp)

## Paraphrased summary

Each available rectangle has side lengths `x` and `y` and a purchase cost. A chosen sequence earns new area while overlapping area is counted only once. Find the greatest possible profit. The input guarantees that no offered rectangle contains another.

## Visualization

After sorting by increasing `x`, the non-containment promise makes `y` decrease. Ending a chain at rectangle `i` leaves only one choice from the past: which earlier rectangle `j` supplies the best value of `dp[j] - x[j] * y[i]`.

```mermaid
flowchart LR
    S[sort by increasing x] --> D[y values decrease]
    D --> Q[query best earlier line at -y]
    Q --> P[compute current profit]
    P --> A[add line slope x, intercept dp]
    A --> Q
```

## Approach

1. Sort the rectangles by `x`.
2. Use `dp[i] = x[i] * y[i] - cost[i] + max(0, dp[j] - x[j] * y[i])`.
3. Represent every earlier state `j` as the line `f_j(t) = x[j] * t + dp[j]`.
4. Query that line set at `t = -y[i]`.
5. Maintain the useful lines in a deque. Slopes `x[j]` and queries `-y[i]` both increase.
6. Compare intersection order with `__int128` cross products instead of floating point.

## Why it is correct

For a chain ending at `i`, either `i` is the first rectangle, contributing `x[i]y[i]-cost[i]`, or it follows some earlier `j`. In the second case, the new uncovered area changes the value by exactly `x[i]y[i]-x[j]y[i]-cost[i]`, giving the stated recurrence. Thus taking the maximum line value considers every legal predecessor and chooses the best one.

The deque removes a middle line only when its intersection with the previous line is at or after its intersection with the next line. Such a line can never be the unique maximum at any future query. Because query coordinates increase, once the second line is at least as good as the first, the first can never win again. Therefore every query returns the recurrence maximum, and induction over sorted rectangles proves every `dp[i]` and the final maximum are correct.

## Complexity

- Time: `O(N log N)` for sorting plus `O(N)` hull work.
- Memory: `O(N)`.

## Verification notes

The smoke test covers a three-rectangle chain. Independent randomized tests compare the optimized result with the literal `O(N^2)` recurrence on small non-containing rectangle sets. A maximum-size monotone case checks the intended linear hull behavior after sorting.
