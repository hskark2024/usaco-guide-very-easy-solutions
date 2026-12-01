# CSES — Graph Paths I

- Official problem: [CSES 1723 — Graph Paths I](https://cses.fi/problemset/task/1723/)
- USACO Guide ID: `cses-1723`
- Difficulty on the checked USACO Guide listing: Easy
- Listing evidence: [Matrix Exponentiation module at Guide commit `2c0b55f`](https://github.com/cpinitiative/usaco-guide/blob/2c0b55ffce28cf9be465370eca752426cdca59f7/content/5_Plat/Matrix_Expo.problems.json)
- Topics: directed graphs, exact-length walks, adjacency matrices, matrix exponentiation
- Solution: [`solutions/cses-1723.cpp`](../../solutions/cses-1723.cpp)

## Paraphrased summary

Count how many directed walks go from node `1` to node `n` using exactly `k` edges, and report the count modulo `1,000,000,007`. Vertices and edges may be revisited.

## Visualization

The adjacency matrix counts one-edge choices. When two matrices are multiplied, choosing a middle vertex joins a left walk to a right walk; summing over every middle vertex counts all joined walks.

```mermaid
flowchart LR
    E[directed edges] --> A[adjacency matrix A]
    A --> B[binary powers A A2 A4 A8]
    K[bits of k] --> S[select and multiply powers]
    B --> S
    S --> R[entry row 1 column n]
```

## Approach

1. Build `A`, where `A[u][v]` counts directed edges from `u` to `v`.
2. Use ordinary matrix multiplication modulo `1,000,000,007`.
3. Raise `A` to power `k` with binary exponentiation.
4. Output entry `(1,n)` of the powered matrix.

## Why it is correct

For one edge, the adjacency matrix has exactly the required counts. If `X[u][x]` counts `p`-edge walks and `Y[x][v]` counts `q`-edge walks, their product and the sum over `x` count every `(p+q)`-edge walk exactly once according to its middle vertex. Induction therefore shows that `A^k[u][v]` counts precisely the walks using `k` edges. The requested answer is `A^k[1][n]`.

## Complexity

- Time: `O(n^3 log k)`.
- Memory: `O(n^2)`.

## Verification notes

The official example returns `2`. Random tests compare the matrix solution with direct exact-step dynamic programming, including unreachable targets, cycles, parallel edges, and a maximum exponent.
