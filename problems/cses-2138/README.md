# CSES — Reachable Nodes

- Official problem: [CSES 2138 — Reachable Nodes](https://cses.fi/problemset/task/2138)
- USACO Guide ID: `cses-2138`
- Difficulty on the checked USACO Guide listing: Easy
- Listing evidence: [Bitsets module at Guide commit `2c0b55f`](https://github.com/cpinitiative/usaco-guide/blob/2c0b55ffce28cf9be465370eca752426cdca59f7/content/5_Plat/Bitsets.problems.json)
- Topics: DAGs, topological sorting, transitive closure, bitsets
- Solution: [`solutions/cses-2138.cpp`](../../solutions/cses-2138.cpp)

## Paraphrased summary

For every vertex of a directed acyclic graph, count how many vertices can be visited by following zero or more directed edges. The starting vertex counts as reachable from itself.

## Visualization

Imagine every vertex carrying a row of lamps. Lamp `v` in row `u` is on when `u` can reach `v`. A sink begins with only its own lamp on. Once every child row is finished, a predecessor obtains its full row by OR-ing those child rows into its own.

```mermaid
flowchart LR
    G[DAG edges] --> T[topological order]
    T --> R[process order in reverse]
    S[set each node's own bit] --> R
    R --> O[OR successor bitsets]
    O --> C[count set bits per node]
```

For edges `1 -> 2`, `1 -> 3`, and `2 -> 4`, rows `2` and `3` are completed before row `1`. Row `1` becomes `{1} OR {2,4} OR {3} = {1,2,3,4}`.

## Approach

1. Build a topological order with Kahn's algorithm.
2. Give every vertex a `50,000`-bit row and set its own bit.
3. Visit vertices in reverse topological order.
4. For every edge `u -> v`, update `reachable[u] |= reachable[v]`.
5. Output the population count of each row.

## Why it is correct

Consider a vertex when it is processed. Reverse topological order guarantees that every outgoing neighbor already stores exactly its reachable set. Any route from the vertex either uses zero edges and ends at the vertex itself, or takes a first edge to some outgoing neighbor and then reaches a vertex in that neighbor's set. The algorithm includes exactly these possibilities by setting the self bit and unioning all successor sets. Induction over reverse topological order proves every row is exact, so each reported count is correct.

## Complexity

- Time: `O(n + m + m*n/word_size)` bit operations.
- Memory: `O(n^2)` bits, about `298 MiB` at `n=50,000`.

## Verification notes

The official example produces `5 3 2 2 1`. Random DAGs are checked against literal DFS reachability, while chain, empty-edge, branching, and maximum-size cases cover self-reachability, overlapping paths, memory, and performance.
