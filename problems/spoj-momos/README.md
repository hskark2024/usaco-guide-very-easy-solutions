# SPOJ — FEASTOFPIGS

- Official problem: [SPOJ MOMOS — FEASTOFPIGS](https://www.spoj.com/problems/MOMOS/)
- USACO Guide ID: `spoj-momos`
- Difficulty on the checked USACO Guide listing: Easy
- Listing evidence: [Principle of Inclusion-Exclusion module at Guide commit `c8e1d83`](https://github.com/cpinitiative/usaco-guide/blob/c8e1d834d2aed8da882c87f5e60e6207c583e6a5/content/5_Plat/PIE.problems.json)
- Topics: inclusion-exclusion, least common multiple, multiples
- Solution: [`solutions/spoj-momos.cpp`](../../solutions/spoj-momos.cpp)

## Paraphrased summary

Positions `0` through `N-1` hold food. Each pig eats every still-available position divisible by its hunger value. Count how many positions remain after all pigs have eaten.

## Visualization

Each pig describes a set of multiples. The eaten food is the union of those sets.

```mermaid
flowchart TD
    I[read N and hunger values] --> R[remove duplicate and redundant divisors]
    R --> S{N at most one million?}
    S -->|yes| M[mark every multiple]
    S -->|no; K at most 20| E[enumerate nonempty subsets]
    E --> L[compute capped subset LCM]
    L --> P[add odd intersections; subtract even]
    M --> A[N minus eaten]
    P --> A
```

## Approach

1. Sort and deduplicate all hunger values.
2. Remove any value divisible by an already-kept smaller value, because its multiples add nothing new.
3. If `N <= 10^6`, directly mark the multiples of every remaining value.
4. Otherwise the statement guarantees `K <= 20`; enumerate every nonempty subset.
5. A subset intersection contains indices divisible by its LCM, so its size is `1 + floor((N-1)/LCM)`.
6. Add odd-sized intersections and subtract even-sized intersections.
7. Cap an overflowing or overly large LCM at `N`, since only index zero remains divisible in range.

## Why it is correct

A position is eaten precisely when it belongs to at least one pig's multiple set. Removing a hunger value that is a multiple of a smaller retained value does not change this union. Direct marking visits exactly the union in the small-`N` branch.

In the large-`N` branch, the intersection for any pig subset is the set of multiples of the subset LCM. The inclusion-exclusion principle counts every position in the union exactly once by alternating signs according to subset size. Subtracting that union size from `N` therefore gives exactly the number left.

## Complexity

- Small-`N` branch: `O(N + sum(N/a_i))` time and `O(N)` memory.
- Large-`N` branch: `O(2^K)` time and `O(K)` recursion memory.

## Verification notes

The official example returns `11`. Hundreds of random small cases are checked by testing every position literally. Large cases exercise the inclusion-exclusion branch, redundant values, index zero, a hunger equal to `N`, and LCM overflow protection.
