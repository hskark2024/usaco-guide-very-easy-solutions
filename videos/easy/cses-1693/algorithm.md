# Algorithm derivation

1. Count in-degree and out-degree while storing each directed destination.
2. Require one extra outgoing edge at level `1`, one extra incoming edge at level `n`, and balanced degrees elsewhere.
3. Run iterative Hierholzer from level `1`, consuming outgoing adjacency entries with per-level pointers.
4. Append a level only when it has no outgoing edge left, then reverse the result.
5. Require `m+1` vertices, first vertex `1`, and last vertex `n`.
6. The algorithm uses `O(n+m)` time and extra space.
