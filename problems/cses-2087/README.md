# CSES — Houses and Schools

- Official problem: [CSES 2087 — Houses and Schools](https://cses.fi/problemset/task/2087/)
- USACO Guide ID: `cses-2087`
- Difficulty on the checked USACO Guide listing: Easy
- Listing evidence: [Convex Hull Trick module at Guide commit `c8e1d83`](https://github.com/cpinitiative/usaco-guide/blob/c8e1d834d2aed8da882c87f5e60e6207c583e6a5/content/5_Plat/Convex_Hull_Trick.problems.json)
- Topics: dynamic programming, prefix sums, convex hull trick
- Solution: [`solutions/cses-2087.cpp`](../../solutions/cses-2087.cpp)

## Paraphrased summary

Houses lie at consecutive positions on one street, and each house has a known number of children. Choose exactly `K` house positions for schools so the sum of every child's distance to a nearest school is minimized.

## Visualization

The distance to the nearest school forms valleys at school positions and peaks near the boundaries between neighboring schools.

```mermaid
flowchart LR
    I[children per house] --> P[prefix weights and moments]
    P --> L[previous layer with m minus 1 schools]
    L --> V[CHT transition to a valley]
    V --> H[CHT transition to a peak]
    H --> N[next school layer]
    N --> A[answer after K layers]
```

## Approach

1. View the nearest-school distance profile as alternating increasing and decreasing runs.
2. Let one DP state end at a school valley and the other end at a boundary peak.
3. Precompute prefix child counts and two weighted position sums.
4. Expand each transition so its choice of the previous endpoint becomes a line.
5. Negate the minimum transitions and query two maximum hulls.
6. Child prefix counts, house indices, and query positions are monotone, so both hulls are deques.
7. Keep only the preceding school layer, giving `O(N)` memory.

## Why it is correct

For any fixed school placement, moving left to right makes the nearest-school distance decrease to each school and then increase toward the next boundary. Splitting that profile at every valley and peak therefore represents every possible placement.

The two DP transitions add exactly the weighted distance of the next decreasing or increasing run. Prefix sums turn each possible previous endpoint into a linear function, so a hull query takes the minimum over every legal endpoint without changing the recurrence. The deque removes only lines that can never be optimal at the current or any later monotone query. By induction over the number of schools and the processed prefix, every DP state is optimal; the final state for all houses and `K` schools is the requested minimum.

## Complexity

- Time: `O(NK)`.
- Memory: `O(N)`.

## Verification notes

The official example returns `11`. Random small instances are compared with an independent partition DP that explicitly tries every weighted-median school for every segment. Tests cover one house, one school, one school per house, symmetric heavy endpoints, and the maximum `N=K=3000` case.
