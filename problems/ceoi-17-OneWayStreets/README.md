# 2017 - One-Way Streets

- **USACO Guide ID:** `ceoi-17-OneWayStreets`
- **Source:** CEOI 2017
- **Difficulty:** Easy on the live USACO Guide
- **Official problem:** [QOJ 789](https://qoj.ac/contest/193/problem/789)
- **Solution:** [C++](../../solutions/ceoi-17-OneWayStreets.cpp)

## Paraphrased problem

An undirected multigraph must become a directed road system while preserving several requested source-to-destination routes. For each input road, say whether every feasible system forces the input direction (`R`), forces the reverse (`L`), or allows both choices across different feasible systems (`B`). A feasible system is guaranteed. Self-loops and parallel roads are allowed.

## Visualization

Compress every region that contains no bridge. Roads inside such a region can participate in cycles and remain flexible. The bridges between regions form a forest, where every requested trip has one unique component path. Only those forest edges can be forced.

```mermaid
flowchart TD
    A[Find all bridges with low links] --> B[Contract every non-bridge region]
    B --> C[Bridge forest]
    C --> D[Split each request at its LCA]
    D --> E[Mark source half upward]
    D --> F[Mark destination half downward]
    E --> G[Accumulate path differences bottom-up]
    F --> G
    G --> H[Translate forced bridge direction to R or L]
    H --> I[All unforced and non-bridge roads are B]
```

## Approach

1. Use iterative Tarjan DFS to mark every bridge by edge ID.
2. Flood-fill without bridges to assign two-edge-connected component IDs.
3. Build the forest whose vertices are components and whose edges are original bridges.
4. Root each tree and build binary-lifting ancestors for LCA queries.
5. For request `x -> y`, split the component path at `lca(x,y)`. Add tree-difference markers requiring the source half upward and the destination half downward.
6. Accumulate markers from children to parents. A positive upward count forces `child -> parent`; a positive downward count forces `parent -> child`.
7. Convert that direction to `R` or `L` using the original endpoint order. Leave all other roads as `B`.

Feasibility guarantees no bridge receives conflicting positive requirements.

### Complexity

- Time: `O((N + M) + P log N)`
- Extra space: `O(N log N + M)`

## Why it is correct

Every non-bridge road lies inside a two-edge-connected component. Such a component admits strongly connected orientations, and its cycle freedom lets an individual internal road appear in either direction among feasible global solutions, so its answer is `B`.

After contraction, bridges form a forest. A request has exactly one forest path. Every bridge on the source-to-LCA half must point toward the LCA, and every bridge on the LCA-to-destination half must point away from it; otherwise that requested trip cannot cross the bridge. The difference markers place precisely these requirements, and bottom-up sums reveal exactly which request paths cross each child-parent cut in each direction. Thus every reported `R` or `L` is necessary. A bridge with no crossing request can be chosen either way, so `B` is correct. Together these cases classify every road.

## Verification notes

- Exhaustively enumerates all orientations of small random multigraphs and intersects those satisfying every request.
- Covers self-loops, parallel roads, disconnected components, overlapping requests, and both input endpoint orders.
- Checks the official sample result.
- Stresses `N = M = P = 100000` iteratively.
