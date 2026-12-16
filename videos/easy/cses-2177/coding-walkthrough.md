# C++ coding walkthrough

1. Store `(neighbor, edge_id)` in both endpoint adjacency lists.
2. Keep `entry`, `low`, `parent`, `parent_edge`, and `next_edge` arrays.
3. Start an explicit DFS stack at every unvisited vertex and count roots.
4. When discovering a neighbor, save `direction[id] = {vertex, neighbor}`.
5. For an already visited non-parent edge, assign it only if unclaimed and lower the current low-link value.
6. When a vertex finishes, merge its low value into its parent and test the bridge inequality.
7. Reject on multiple roots or any bridge; otherwise print the direction array.
