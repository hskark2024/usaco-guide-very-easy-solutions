# Coin Collector

- **USACO Guide ID:** `cses-1686`
- **Source:** CSES
- **Difficulty:** Easy on the live USACO Guide
- **Official problem:** [CSES 1686](https://cses.fi/problemset/task/1686)
- **Solution:** [C++](../../solutions/cses-1686.cpp)

## Paraphrased problem

Every room in a directed network holds some coins. Choose any starting room and follow directed tunnels, collecting each room's coins at most once. Find the greatest total that one walk can collect.

## Visualization

Cycles make the original graph awkward, but an SCC behaves like one treasure chest: after entering it, every room inside can be visited. Contract those chests and the remaining arrows form a DAG, where an ordinary longest-path DP applies.

```mermaid
flowchart LR
    A[Find SCCs] --> B[Sum coins inside each SCC]
    B --> C[Contract cross-component edges]
    C --> D[Topologically process DAG]
    D --> E[Relax best[next] with best[cur] + coins[next]]
    E --> F[Take maximum DP value]
```

## Approach

1. Use iterative Kosaraju DFS to label every strongly connected component.
2. Sum all room values within each component.
3. Replace every original cross-component tunnel with an edge in the condensation DAG.
4. Start `best[c]` at the coin sum of component `c`.
5. In topological order, relax every outgoing edge with `best[next] = max(best[next], best[c] + sum[next])`.
6. Return the largest DP value.

### Complexity

- Time: `O(N + M)`
- Extra space: `O(N + M)`

## Why it is correct

After entering an SCC, mutual reachability lets the collector visit every room in that component, so replacing it by one node of equal total value loses no possible coins. The condensation graph is acyclic. Every possible walk therefore corresponds to a DAG path, and every DAG path can be expanded into a valid original walk. Topological DP considers every predecessor before its successors and records the greatest value of any path ending at each component, so its maximum is exactly the optimal collection.

## Verification notes

- Small random instances are compared with a literal `(room, visited-mask)` walk search.
- Covers competing paths, zero indegree components, cycles, parallel tunnels, and 64-bit totals.
- A maximum directed chain checks iterative DFS and linear-time DP.
