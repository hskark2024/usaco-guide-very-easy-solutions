# Edge-case checklist

- A target equal to the source.
- No edges and many impossible queries.
- Negative edges but no negative cycle.
- A reachable negative self-loop.
- A negative cycle unreachable from the source.
- A target downstream from, but not on, a negative cycle.
- Parallel directed edges and repeated queries.
- Multiple test cases and the four-zero terminator.
- Maximum `n=1000`, `m=5000`, and 64-bit accumulated distances.
