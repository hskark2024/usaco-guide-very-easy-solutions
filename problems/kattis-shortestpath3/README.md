# Single Source Shortest Path, Negative Weights

- **USACO Guide ID:** `kattis-shortestpath3`
- **Source:** Kattis
- **Difficulty:** Easy on the live USACO Guide
- **Official problem:** [Kattis — Single source shortest path, negative weights](https://open.kattis.com/problems/shortestpath3)
- **Solution:** [C++](../../solutions/kattis-shortestpath3.cpp)

## Paraphrased problem

For each directed weighted graph, answer distances from one fixed source. A query has three possible results: the finite shortest distance, `Impossible` when the target is unreachable, or `-Infinity` when a reachable negative cycle can be used before reaching the target. Process several cases ending with four zeros.

## Visualization

Think of Bellman-Ford as waves of cheaper labels. The first `n-1` waves settle every finite simple path. If another edge can still lower a label, that edge has been reached through a negative cycle. Color its destination red, then flood the red color forward: any later target can inherit an arbitrarily cheap walk.

```mermaid
flowchart LR
    S[Source] -->|finite path| A[Ordinary vertex]
    S -->|reachable| C[Negative cycle]
    C -->|loop any number of times| C
    C -->|forward reachability| T[Red: -Infinity]
    U[Unreachable component] -. no source path .-> S
```

For a cycle of total weight `-1`, taking it `k` extra times subtracts `k`. There is no minimum, so every reachable downstream query is `-Infinity`, not merely the vertices physically on the cycle.

## Approach

1. Store every edge for Bellman-Ford and an adjacency list for forward propagation.
2. Set the source distance to zero and all others to infinity.
3. Relax every edge up to `n-1` times, stopping early if a full pass changes nothing.
4. Scan the edges once more. Put each destination of a still-relaxable edge into a queue, but only if its start is source-reachable.
5. Run BFS/DFS from that queue and mark every reached vertex as negative infinity.
6. Answer each query by checking the negative mark, then reachability, then the finite distance.

### Complexity

- Time: `O(nm + n + m + q)` per case
- Extra space: `O(n + m)`

## Why it is correct

After `k` Bellman-Ford passes, every shortest source walk using at most `k` edges has been considered. If a target has a finite minimum, one minimum walk can remove all repeated nonnegative cycles and use at most `n-1` edges, so the stored value after those passes is exact.

If a reachable edge can still relax afterward, the improving walk contains a repeated vertex and therefore a reachable negative cycle. Its destination can be made arbitrarily cheap. Conversely, a vertex is marked only when it is that destination or is forward-reachable from one, so a source walk can enter the same negative cycle, loop, and continue to the marked vertex. Thus the red set is exactly the set whose answer is `-Infinity`. Unmarked reachable vertices retain their exact finite distances, and vertices left at infinity are exactly the impossible queries.

## Verification notes

- Checks the official two-case sample, including blank lines.
- Compares randomized graphs with an independent per-source oracle.
- Covers unreachable negative cycles, cycles reachable from the source, downstream propagation, parallel edges, self-loops, and isolated vertices.
- Includes a maximum-size sparse case with `n=1000` and `m=5000`.
