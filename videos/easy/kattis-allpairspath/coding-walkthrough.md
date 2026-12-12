# C++ coding walkthrough

1. Allocate a `long long` distance matrix and set its diagonal to zero.
2. Read edges with `min` so parallel edges are handled.
3. Nest loops in `middle`, `from`, `to` order for Floyd-Warshall.
4. Skip any sum with an unreachable half.
5. Compute the sum in `__int128` and clamp the extreme negative side.
6. Allocate a boolean matrix for negative-infinity classifications.
7. For each negative diagonal gateway, mark every reachable incoming/outgoing pair.
8. Answer in priority order and print the required blank line.
