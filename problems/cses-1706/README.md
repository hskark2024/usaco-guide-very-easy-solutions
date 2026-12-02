# CSES — School Excursion

- Official problem: [CSES 1706 — School Excursion](https://cses.fi/problemset/task/1706/)
- USACO Guide ID: `cses-1706`
- Difficulty on the checked USACO Guide listing: Easy
- Listing evidence: [Bitsets module at Guide commit `2c0b55f`](https://github.com/cpinitiative/usaco-guide/blob/2c0b55ffce28cf9be465370eca752426cdca59f7/content/5_Plat/Bitsets.problems.json)
- Topics: DSU, connected components, bitset knapsack, subset sum
- Solution: [`solutions/cses-1706.cpp`](../../solutions/cses-1706.cpp)

## Paraphrased summary

Children connected by same-attraction wishes must travel together. Report every positive group size that can be sent to one attraction while whole wish-connected groups are kept intact.

## Visualization

First merge wishes into connected components. Each component becomes one indivisible block; choosing blocks for the zoo is then a subset-sum problem.

```mermaid
flowchart LR
    W[wish pairs] --> D[DSU components]
    D --> C[component sizes]
    C --> F[group equal sizes]
    F --> B[bitset subset sums]
    B --> O[bits 1 through n]
```

For component sizes `4` and `1`, the reachable sums evolve from `{0}` to `{0,4}` to `{0,1,4,5}`, producing `10011` for sizes `1..5`.

## Approach

1. Use a disjoint-set union structure to merge every wish pair.
2. Count the size of each connected component.
3. Count how often each component size occurs.
4. Split repeated equal sizes into binary groups and update a bitset with `possible |= possible << group_weight`.
5. Print reachability bits for sums `1` through `n`.

## Why it is correct

Wishes are transitive along paths, so every connected component must choose one attraction as a whole. Different components have no restriction tying them together, so any subset of component sizes is feasible and every feasible assignment corresponds to such a subset. The bitset invariant says bit `s` is set exactly when processed groups can total `s`; shifting represents choosing a group and OR preserves not choosing it. Binary grouping represents every number of equal-size components from zero through their frequency, so no subset sum is lost or added.

## Complexity

- DSU: `O((n+m) α(n))` time.
- Bitset phase: `O((n / word_size) · G)`, where `G` is the number of binary groups.
- Memory: `O(n)`.

## Verification notes

The official sample produces `10011`. Exhaustive subset enumeration checks random small graphs, and boundary tests cover no wishes, one giant component, repeated component sizes, and `n=100,000` isolated children.
