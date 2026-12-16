# Strongly Connected Edges

- **USACO Guide ID:** `cses-2177`
- **Source:** CSES
- **Difficulty:** Easy on the live USACO Guide
- **Official problem:** [CSES 2177](https://cses.fi/problemset/task/2177)
- **Solution:** [C++](../../solutions/cses-2177.cpp)

## Paraphrased problem

Give every edge of a simple undirected graph one direction so that every vertex can reach every other vertex. Print any valid orientation, or report that none exists.

## Visualization

Root a DFS tree. Point tree edges away from the root. Whenever DFS sees an edge back to an ancestor, point it upward. These upward edges close directed cycles around the tree edges. A bridge is the fatal case: whichever way it points, travel cannot cross it in both directions.

```mermaid
flowchart TD
    A[Start iterative DFS] --> B[Direct a new tree edge parent to child]
    B --> C[Direct an unused back edge descendant to ancestor]
    C --> D[Update low-link values]
    D --> E{Graph disconnected or bridge found?}
    E -- yes --> F[Print IMPOSSIBLE]
    E -- no --> G[Print every chosen direction]
```

## Approach

1. Run one iterative Tarjan DFS, recording discovery and low-link times.
2. Direct each DFS-tree edge from parent to child.
3. Direct each non-tree edge when first claimed; at its deeper endpoint it points toward an ancestor.
4. Reject if DFS needed more than one root or if any tree edge satisfies `low[child] > entry[parent]`.
5. Otherwise print directions in input-edge order.

### Complexity

- Time: `O(N + M)`
- Extra space: `O(N + M)`

## Why it is correct

If the graph is disconnected, no orientation can connect its components. If it has a bridge, the only directed copy of that bridge permits travel across the cut in at most one direction, so strong connectivity is impossible.

Now suppose the graph is connected and bridge-free. Every tree edge `parent -> child` has `low[child] <= entry[parent]`, so the child's subtree has a back edge leading to the parent or an ancestor. Tree edges provide routes downward, and those back edges provide routes upward from each subtree. Inductively every vertex can reach the DFS root and the root can reach every vertex. Hence every pair is mutually reachable and the printed orientation is strongly connected.

## Verification notes

- Valid outputs must use every undirected edge exactly once and pass forward and reverse reachability checks.
- Small random graphs are compared with the bridge/connectivity existence criterion.
- Covers a triangle, disconnected cycles, a path bridge, and dense graphs.
- Stresses `N = 100000`, `M` near `200000`, using no recursion.
