# Edge-case checklist

- One vertex with a negative self-loop.
- One vertex with only a zero or positive self-loop.
- A negative cycle disconnected from vertex `1`.
- Negative edges but no directed cycle.
- Zero-weight and positive-total cycles.
- Several valid negative cycles.
- Parallel edges between the same ordered pair.
- Maximum `n=2500`, `m=5000`, and magnitude-`10^9` weights.
- Output cycle starts and ends at the same vertex and follows real edges.
