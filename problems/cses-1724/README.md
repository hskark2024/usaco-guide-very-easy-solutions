# CSES — Graph Paths II

- Official problem: [CSES 1724 — Graph Paths II](https://cses.fi/problemset/task/1724/)
- USACO Guide ID: `cses-1724`
- Difficulty on the checked USACO Guide listing: Easy
- Listing evidence: [Matrix Exponentiation module at Guide commit `2c0b55f`](https://github.com/cpinitiative/usaco-guide/blob/2c0b55ffce28cf9be465370eca752426cdca59f7/content/5_Plat/Matrix_Expo.problems.json)
- Topics: weighted directed graphs, exact-length walks, min-plus matrix exponentiation
- Solution: [`solutions/cses-1724.cpp`](../../solutions/cses-1724.cpp)

## Paraphrased summary

In a weighted directed graph, find the cheapest walk from node `1` to node `n` that uses exactly `k` edges. Print `-1` if no such walk exists.

## Visualization

Each matrix cell stores a cheapest exact-length walk. Combining two matrices tries every meeting vertex, adds the two costs, and keeps the minimum instead of summing path counts.

```mermaid
flowchart LR
    E[weighted directed edges] --> A[one-edge cost matrix]
    A --> P[min-plus powers 1 2 4 8 edges]
    K[binary digits of k] --> C[combine selected blocks]
    P --> C
    C --> Q{finite cost from 1 to n?}
    Q -->|yes| V[print minimum]
    Q -->|no| X[print minus 1]
```

## Approach

1. Store each edge weight in a cost matrix; keep the lightest parallel edge.
2. Define matrix multiplication as `result[u][v] = min_x(left[u][x] + right[x][v])`.
3. Use zero on the diagonal and infinity elsewhere as the min-plus identity.
4. Raise the one-edge matrix to power `k` with binary exponentiation.
5. Report entry `(1,n)`, or `-1` when it remains infinite.

## Why it is correct

The base matrix gives the cheapest one-edge walk for every pair. Suppose two matrices give optimal walks of exactly `p` and `q` edges. Every `(p+q)`-edge walk has a unique vertex after its first `p` edges; adding the best two subwalks through each possible vertex and taking the minimum therefore gives exactly the cheapest combined walk. Induction shows that the `k`th min-plus power stores all optimal exactly-`k`-edge costs.

## Complexity

- Time: `O(n^3 log k)`.
- Memory: `O(n^2)`.

## Verification notes

The official example returns `27`. Random tests compare against direct Bellman-style exact-step dynamic programming and cover unreachable answers, cycles, parallel edges, billion-weight edges, and a maximum exponent.
