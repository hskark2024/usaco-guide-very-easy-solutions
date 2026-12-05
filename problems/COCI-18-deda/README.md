# COCI 2017/2018 Contest 1 — Deda

- Official problem: [QOJ — Deda](https://qoj.ac/problem/13670)
- Official analysis: [COCI solution archive](https://hsin.hr/coci/archive/2017_2018/contest1_solutions.zip)
- USACO Guide ID: `COCI-18-deda`
- Difficulty on the checked USACO Guide listing: Easy
- Listing evidence: [Advanced Springboards module at Guide commit `bb674100`](https://github.com/cpinitiative/usaco-guide/blob/bb67410063b7c6f7056f1f8715adfdbe2623f742/content/6_Advanced/Springboards.problems.json)
- Topics: segment tree, range minimum, first valid position
- Solution: [`solutions/COCI-18-deda.cpp`](../../solutions/COCI-18-deda.cpp)

## Paraphrased summary

Children are numbered from youngest to oldest. Statements reveal the station where one child left a train. A query gives a minimum child number and a maximum station, and asks for the youngest eligible child whose revealed station is no larger than that maximum. An unmentioned child is treated as riding forever.

## Visualization

Put the children in age order at the leaves of a segment tree. Each internal box displays the smallest exit station anywhere below it. A box whose minimum exceeds the query limit is painted gray because none of its children can work. Among the remaining boxes, always explore the left half first; the first leaf reached is the youngest valid child.

```mermaid
flowchart TD
    U[reveal child A at station X] --> P[update leaf A]
    P --> M[recompute minimums to root]
    Q[query suffix B..N with limit Y] --> R{interval before B or min > Y?}
    R -- yes --> S[skip subtree]
    R -- no --> L{leaf?}
    L -- yes --> A[return child]
    L -- no --> F[search left child, then right]
```

## Approach

1. Initialize every leaf to infinity because no child has a known station yet.
2. Store the minimum exit station for each segment-tree interval.
3. For `M X A`, assign station `X` at leaf `A` and recompute ancestor minimums.
4. For `D Y B`, recursively search only intervals intersecting suffix `[B,N]` whose stored minimum is at most `Y`.
5. Visit the left child before the right child to obtain the smallest valid child number.

## Why it is correct

The value at every tree node is the minimum exit station among exactly the children in that node's interval. Therefore, an interval can contain a valid child if and only if it intersects `[B,N]` and its minimum is at most `Y`. The search discards only intervals that fail one of those necessary conditions. It explores every remaining left interval before its right neighbor, so the first valid leaf returned has the smallest number and is therefore the youngest qualifying child. If no leaf is returned, no qualifying child exists.

## Complexity

- Time: `O(log N)` per statement or query
- Memory: `O(N)`

## Verification notes

Both official samples are covered. Random operation streams are compared with a literal array scan, including queries before any statements, suffixes beginning at `N`, equal station limits, and no-answer cases. A maximum-size synthetic stream checks the `N,Q = 200,000` boundary.
