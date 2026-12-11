# NOI.sg 2019 — Feast

- Official problem: [OJ.uz — Feast](https://oj.uz/problem/view/NOI19_feast)
- USACO Guide ID: `noisg-19-feast`
- Difficulty on the checked USACO Guide listing: Easy
- Listing evidence: [Lagrangian Relaxation module at Guide commit `fb45a391`](https://github.com/cpinitiative/usaco-guide/blob/fb45a391afa7f3fc94a4e760c4c92e342fa228ee/content/6_Advanced/Lagrange.problems.json)
- Topics: dynamic programming, Lagrangian relaxation, Aliens trick, binary search, concavity
- Solution: [`solutions/noisg-19-feast.cpp`](../../solutions/noisg-19-feast.cpp)

## Paraphrased summary

An array gives the satisfaction gained from consecutive food plates; values may be negative. Assign each of `K` people a disjoint consecutive segment, where empty segments are permitted, to maximize total satisfaction.

## Visualization

The slow DP would record how many segments have opened. Instead, charge a trial price `lambda` whenever a new nonempty segment starts. One two-state scan then reports both the best adjusted score and how many segments it chose.

```mermaid
flowchart LR
    A[choose penalty lambda] --> B[scan array with outside/inside DP]
    B --> C[best adjusted score v]
    B --> D[chosen segment count c]
    D --> E{c at least K?}
    E -->|yes| F[increase lambda]
    E -->|no| G[decrease lambda]
    F --> A
    G --> A
    C --> H[undo penalty: v + lambda times K]
```

For `[1,2,3,-10,5,6]` with `K=2`, a small penalty still favors two separated positive blocks. A large penalty encourages merging or dropping a block. Binary search finds the supporting slope where the preferred count crosses two.

## Approach

1. For a fixed integer penalty `lambda`, keep the best state ending outside a chosen segment and the best state ending inside one.
2. Store each state as `(adjusted score, number of segments)`, preferring more segments when adjusted scores tie.
3. Starting a segment adds the current value and subtracts `lambda`; continuing adds only the value.
4. The number of chosen segments never increases as `lambda` rises, so binary-search the largest penalty whose optimum still uses at least `K` segments.
5. Add back `lambda * K` to the final penalized value.
6. If penalty zero already chooses fewer than `K` segments, output that unconstrained maximum; unused people take empty segments.

## Why it is correct

For a fixed penalty, the two DP states cover every valid choice on each prefix: the current plate is either skipped, begins a new segment, or continues the open segment. Thus the scan finds the best value after subtracting `lambda` per nonempty segment.

Let `f(c)` be the best original satisfaction using at most `c` segments. Its marginal gains are nonincreasing, so `f` is concave. Subtracting `lambda*c` selects a supporting point of this concave function. The tie rule selects the rightmost optimal count, making the count monotone as the penalty grows. At the largest penalty with count at least `K`, `K` lies on that supporting line, so adding `lambda*K` to the penalized optimum recovers `f(K)`. Empty segments mean `f(K)` also covers solutions using fewer nonempty segments.

## Complexity

- One penalty evaluation: `O(N)` time and `O(1)` extra memory
- Total: `O(N log(sum of positive A_i + 1))` time
- Extra memory: `O(N)` for the input array

## Verification notes

All three official examples are included. Random small arrays are compared with exhaustive subset enumeration, including negative and zero values. Tests also cover `K=1`, `K=N`, fewer profitable blocks than people, tie-heavy zeros, large 64-bit totals, and `N=300,000`.
