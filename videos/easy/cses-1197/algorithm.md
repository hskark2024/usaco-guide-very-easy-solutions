# Algorithm derivation

1. Initialize every distance to zero, equivalent to a zero-weight super-source reaching all components.
2. Perform `n` Bellman-Ford passes and record a predecessor on each improvement.
3. If pass `n` has no improvement, no negative cycle exists.
4. Otherwise, follow the last improved vertex's parents `n` times to move past any tail and enter a cycle.
5. Follow parents until the start repeats, then reverse the collected list so it follows edge direction.
6. The algorithm uses `O(nm)` time and `O(n+m)` memory.
