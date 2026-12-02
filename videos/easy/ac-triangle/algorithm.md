# Algorithm derivation

1. Convert each adjacency-matrix row into a bitset.
2. Visit every unordered vertex pair `u < v`.
3. Skip the pair when `(u,v)` is not an edge.
4. Count common neighbors with `(row[u] & row[v]).count()`.
5. Sum those counts in a 64-bit integer.
6. Divide by three because every triangle has three edges.
