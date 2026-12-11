# Edge-case checklist

- Every satisfaction value is negative.
- Values are zero, creating many score ties.
- `K=1` and `K=N`.
- The best answer uses fewer than `K` nonempty segments.
- Positive blocks are separated by very negative plates.
- Adjacent positive values are better merged.
- Satisfaction totals exceed 32-bit range.
- `N=300,000` and `|A_i|=10^9`.
