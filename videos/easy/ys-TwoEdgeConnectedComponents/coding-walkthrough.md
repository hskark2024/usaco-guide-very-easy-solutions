# C++ coding walkthrough

1. Store adjacency entries as `(neighbor, edge_id)` pairs.
2. Initialize `entry` and `low` to `-1`; begin a DFS stack from every unvisited root.
3. Advance `next_edge[v]` one adjacency entry at a time.
4. On a new neighbor, record its parent vertex and exact parent edge.
5. On an already visited neighbor, lower `low[v]` with its entry time.
6. When popping a vertex, merge its low value into its parent and mark a bridge if the strict inequality holds.
7. Run a second stack traversal over only non-bridge edges and collect each group.

The strict `>` comparison distinguishes a real bridge from an edge whose child can return exactly to the parent.
