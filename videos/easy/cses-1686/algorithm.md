# Algorithm derivation

1. In an SCC, the collector can route through every room and take all its coins.
2. Replace each SCC by one node weighted by the sum of its coins.
3. The SCC condensation graph is always a DAG.
4. Initialize `best[c] = component_coins[c]`, allowing a start anywhere.
5. Process components in topological order.
6. For every edge `c -> next`, relax `best[next]` with `best[c] + component_coins[next]`.
7. The answer is the largest `best` value.
