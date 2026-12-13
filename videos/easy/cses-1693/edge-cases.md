# Edge-case checklist

- Direct edge from `1` to `n`.
- Required start or finish degree difference is wrong.
- A middle vertex has unequal in-degree and out-degree.
- A balanced directed cycle is disconnected from level `1`.
- Cycles lie on the valid path and must be spliced during backtracking.
- Several valid Euler paths; validate edges rather than exact order.
- Maximum `n=100000`, `m=200000` with an iterative stack.
- Printed route has `m+1` levels, starts at `1`, and ends at `n`.
