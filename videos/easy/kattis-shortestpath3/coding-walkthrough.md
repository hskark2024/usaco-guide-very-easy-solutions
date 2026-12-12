# C++ coding walkthrough

1. Define an `Edge {from, to, weight}` structure.
2. Store a flat edge list for relaxation and outgoing neighbors for BFS.
3. Initialize `long long` distances with a safe infinity sentinel.
4. Run up to `n-1` passes, skipping unreachable edge starts and stopping when stable.
5. Queue every destination that can still be relaxed.
6. Flood a `negative_infinity` boolean array through outgoing edges.
7. Answer queries in the required priority order and print the case separator.
8. Keep the source-reachability check; without it, disconnected negative cycles are falsely marked.
