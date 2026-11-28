# CEOI 2004 — Two Sawmills

- Official problem: [Szkopuł — CEOI 2004 Two Sawmills](https://szkopul.edu.pl/problemset/problem/ovRIpLFK3IhyFPjnVXeZtGxH/site/?key=statement)
- USACO Guide ID: `ceoi-04-TwoSawmills`
- Difficulty on the checked USACO Guide listing: Easy
- Listing evidence: [Convex Hull Trick module at Guide commit `c8e1d83`](https://github.com/cpinitiative/usaco-guide/blob/c8e1d834d2aed8da882c87f5e60e6207c583e6a5/content/5_Plat/Convex_Hull_Trick.problems.json)
- Topics: prefix sums, convex hull trick, optimization
- Solution: [`solutions/ceoi-04-TwoSawmills.cpp`](../../solutions/ceoi-04-TwoSawmills.cpp)

## Paraphrased summary

Weighted trees lie in downhill order along one road. Wood may move only downhill, and an existing sawmill is at the road's bottom. Place two additional sawmills at tree positions so the total weight-times-distance transport cost is as small as possible.

## Visualization

Two chosen tree positions split the road into three downhill delivery zones. Prefix weights summarize how much wood crosses each road segment.

```mermaid
flowchart LR
    I[read weights and segment lengths] --> P[prefix weights and positions]
    P --> T[base cost to bottom sawmill]
    T --> B[try second sawmill b]
    B --> Q[query best first sawmill a]
    Q --> M[update minimum cost]
    M --> A[add b as a future first sawmill]
    A --> B
```

## Approach

1. Compute prefix weights `W[i]` and downhill positions `D[i]`.
2. Compute `T = sum(W[i] * distance[i])`, the cost with only the bottom sawmill.
3. For first and second new sawmills `a<b`, use
   `T - W[a](D[b]-D[a]) - W[b](D[n+1]-D[b])`.
4. For fixed `b`, the `a`-dependent part is the minimum of lines with slope `-W[a]`.
5. Negate those lines, query a maximum hull at `D[b]`, and add the remaining `b` terms.
6. Positive weights and distances make slopes and queries increase, so a deque hull gives linear time.

## Why it is correct

Without new sawmills, prefix weight `W[i]` crosses road segment `i`, which proves the formula for `T`. A sawmill at `a` saves `W[a]` kilograms the distance from `a` to `b`; a sawmill at `b` saves `W[b]` kilograms the distance from `b` to the bottom. These savings are disjoint, giving the two-sawmill cost formula.

For a fixed second sawmill `b`, every legal first sawmill `a<b` appears as one line and evaluates to exactly its part of that formula. The hull query therefore chooses the minimum-cost `a`. Testing every `b` covers every legal pair. The monotone hull's exact intersection comparisons remove only lines that can never win, so the minimum across all queries is the global optimum.

## Complexity

- Time: `O(N)`.
- Memory: `O(N)`.

## Verification notes

The official example returns `26`. Random small roads are checked by enumerating every pair of sawmill positions and evaluating the exact cost formula. Tests also include two trees, uniform distances, skewed weights, and a maximum-size case.
