# Two-Edge-Connected Components

- **USACO Guide ID:** `ys-TwoEdgeConnectedComponents`
- **Source:** Library Checker
- **Difficulty:** Easy on the live USACO Guide
- **Official problem:** [Library Checker](https://judge.yosupo.jp/problem/two_edge_connected_components)
- **Solution:** [C++](../../solutions/ys-TwoEdgeConnectedComponents.cpp)

## Paraphrased problem

Split an undirected multigraph into maximal vertex groups that remain internally connected after any one edge is removed. Print every vertex exactly once among the groups. Parallel edges and self-loops are allowed.

## Visualization

Picture each bridge as a fragile hallway. Removing one separates its two sides, so its endpoints cannot share a two-edge-connected component. After painting every bridge red and deleting the red edges, each remaining connected island is exactly one answer group.

```mermaid
flowchart LR
    A[Run DFS and assign entry times] --> B[Compute lowest reachable entry time]
    B --> C{For tree edge v-child: low child > entry v?}
    C -- yes --> D[Mark edge as a bridge]
    C -- no --> E[Edge lies on an alternate route]
    D --> F[Ignore every bridge]
    E --> F
    F --> G[Flood-fill remaining graph]
    G --> H[Print one component per flood fill]
```

In a chain `0-1-2`, both edges are bridges and all vertices become singletons. Add edge `2-0`, and no edge is a bridge, so `{0,1,2}` becomes one component. Two parallel edges between the same endpoints also protect each other.

## Approach

1. Store every undirected edge twice with one shared edge ID.
2. Run iterative Tarjan DFS over every connected component.
3. For a DFS-tree edge `v -> child`, mark it as a bridge exactly when `low[child] > entry[v]`.
4. Traverse the graph again while refusing to cross bridges.
5. Each traversal produces one maximal two-edge-connected component.

The shared ID matters: with parallel edges, the child skips only the exact tree edge; the second copy correctly lowers its `low` value.

### Complexity

- Time: `O(N + M)`
- Extra space: `O(N + M)`

## Why it is correct

For a DFS-tree edge from `v` to `child`, `low[child]` is the earliest vertex reachable from the child's subtree without using that tree edge. If it is greater than `entry[v]`, no alternate route reaches `v` or an ancestor, so deleting the edge disconnects the graph; it is a bridge. Otherwise an alternate route exists, so it is not a bridge. Thus the first pass marks exactly all bridges.

Two vertices separated by a bridge cannot belong to the same valid component. Conversely, inside a connected component left after all bridges are removed, no remaining edge is a bridge, so deleting any single edge preserves connectivity. Therefore the second-pass flood fills are exactly the required maximal groups.

## Verification notes

- Compares the output partition with an independent brute-force oracle that deletes each edge in small random multigraphs.
- Covers disconnected graphs, self-loops, parallel edges, cycles joined by bridges, and isolated vertices.
- Verifies every vertex appears exactly once.
- Stresses `N = M = 200000` without recursive DFS.
