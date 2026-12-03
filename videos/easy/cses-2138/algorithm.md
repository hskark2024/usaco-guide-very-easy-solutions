# Algorithm derivation

1. In a DAG, a vertex's reachable set is itself plus the union of its successors' reachable sets.
2. A reverse topological order makes all successor sets available first.
3. Represent each set with one `n`-bit bitset.
4. Initialize `reachable[u][u] = 1`.
5. Apply `reachable[u] |= reachable[v]` for each edge `u -> v`.
6. Count the bits in each completed row.
