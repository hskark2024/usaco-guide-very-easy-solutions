# Algorithm derivation

1. Any bridge must separate its endpoints, because deleting it destroys their connection.
2. Tarjan DFS computes `entry` and `low`; tree edge `(v, child)` is a bridge iff `low[child] > entry[v]`.
3. Use edge IDs so only the exact parent edge is skipped in a multigraph.
4. Implement DFS with an explicit vertex stack and per-vertex adjacency cursor.
5. Delete or ignore all bridges.
6. Each remaining connected component is one maximal two-edge-connected component.
7. Print the partition in any order.

Both passes touch each adjacency entry a constant number of times, giving `O(N+M)` time.
