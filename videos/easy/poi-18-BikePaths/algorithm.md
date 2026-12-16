# Algorithm derivation

1. Vertices in one SCC have identical reachability outside it and can reach all vertices inside it.
2. Contract SCCs and give each component its vertex count as weight.
3. The result is a DAG.
4. The fairness promise forbids two distinct directed paths between different components.
5. Therefore outgoing branches from one component have disjoint reachable sets.
6. In reverse topological order, compute `reachable[c] = size[c] + sum(reachable[next])`.
7. Every vertex in component `c` prints `reachable[c] - 1`.
