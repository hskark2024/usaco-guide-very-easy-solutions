# All Pairs Shortest Path with Negative Weights

- **USACO Guide ID:** `kattis-allpairspath`
- **Source:** Kattis
- **Difficulty:** Easy on the live USACO Guide
- **Official problem:** [Kattis — All Pairs Shortest Path](https://open.kattis.com/problems/allpairspath)
- **Solution:** [C++](../../solutions/kattis-allpairspath.cpp)

## Paraphrased problem

For each directed weighted graph, answer many shortest-path queries between arbitrary vertex pairs. Report a finite distance, `Impossible` if no route exists, or `-Infinity` if a negative cycle lies on some route from the query start to the query end. Multiple cases end with three zeros.

## Visualization

Floyd-Warshall fills a distance table by allowing intermediate vertices one at a time. After the table is complete, a negative diagonal cell `dist[k][k] < 0` is a cycle gateway. Every rectangle pair `(u,v)` with a path `u -> k` and a path `k -> v` must be painted `-Infinity`.

```mermaid
flowchart LR
    U[Query start u] -->|reachable| K[k with dist k,k < 0]
    K -->|repeat negative loop| K
    K -->|reachable| V[Query end v]
    V --> R[Answer -Infinity]
```

## Approach

1. Initialize an `n x n` table with zero on the diagonal and infinity elsewhere.
2. For parallel directed edges, keep the smallest weight.
3. Run Floyd-Warshall: for every middle vertex `k`, try `dist[i][k] + dist[k][j]` when both halves are reachable.
4. For each vertex `k` whose diagonal is negative, mark every pair `(i,j)` where `i` reaches `k` and `k` reaches `j` as negative infinity.
5. Answer queries in priority order: negative infinity, impossible, or the finite table value.

### Complexity

- Time: `O(n^3 + q)` per case
- Extra space: `O(n^2)`

## Why it is correct

The Floyd-Warshall invariant says that after phase `k`, each table entry is the cheapest walk whose intermediate vertices belong to the processed set. Induction on the last allowed intermediate vertex proves the final table contains every finite shortest-path value and correctly records reachability.

A negative diagonal means there is a negative closed walk through that gateway. If `i` reaches it and it reaches `j`, the walk from `i` to `j` can repeat the negative portion arbitrarily many times, so no finite minimum exists. Conversely, any arbitrarily cheap `i`-to-`j` walks must repeat some negative cycle reachable from `i` and able to reach `j`; one of its vertices has a negative diagonal and causes the pair to be marked. Therefore each query classification is exact.

## Verification notes

- Checks the official multi-case sample and required blank line after each case.
- Compares randomized results with an independent Bellman-Ford-plus-BFS oracle from every source.
- Covers parallel edges, zero-length self paths, unreachable components, negative self-loops, and paths entering and leaving a negative cycle.
- Runs a maximum `n=150` dense reachability case and checks overflow protection.
