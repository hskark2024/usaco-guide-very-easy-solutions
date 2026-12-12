# Algorithm derivation

1. Dijkstra is unsafe because edge weights can be negative.
2. Bellman-Ford finds every finite source distance after at most `n-1` edge-relaxation passes.
3. A reachable relaxation after those passes proves that some negative cycle can affect the relaxed destination.
4. Negative infinity is contagious only forward, so run a multi-source BFS from all such destinations.
5. For each query, print `-Infinity` if marked, `Impossible` if never reached, and the stored distance otherwise.
6. This costs `O(nm)` time and `O(n+m)` memory per case.
