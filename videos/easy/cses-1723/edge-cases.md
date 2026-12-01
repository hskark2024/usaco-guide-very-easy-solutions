# Edge-case checklist

- `k=1`, using the base matrix directly.
- No exact-length walk even when a shorter walk exists.
- Cycles and repeated vertices.
- Parallel directed edges.
- Destination reached early but extra edges are required.
- Counts exceeding the modulus.
- Maximum `n=100`.
- Maximum `k=10^9`.
