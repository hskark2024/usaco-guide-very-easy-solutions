# Edge-case checklist

- Query from a vertex to itself with no negative cycle.
- A negative self-loop.
- Parallel edges with different weights.
- No path between the query endpoints.
- A negative cycle unreachable from the query start.
- A cycle reachable from the start but unable to reach the query end.
- Multiple negative-cycle gateways.
- Multiple input cases and the three-zero terminator.
- Maximum `n=150`, dense reachability, and guarded arithmetic.
