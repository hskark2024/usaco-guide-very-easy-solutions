# Edge-case checklist

- `k=1`.
- Reachable destination but wrong edge count.
- Completely unreachable destination.
- Cycles needed to reach the exact length.
- Parallel edges with different weights.
- Self-returning walks.
- Costs near `10^9`.
- Maximum `n=100` and `k=10^9`.
- Never add the infinity sentinel.
