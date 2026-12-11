# Edge-case checklist

- `K=N`, so every floor gets exactly one cow.
- `N=1` with up to `10^12` cows.
- Several marginal savings are exactly equal.
- One floor has far more work than all others.
- Every floor has the same amount of work.
- The optimal real time lies near, but not at, a rounding boundary.
- `N=100,000`, `K=10^12`, and `a_i=10^12`.
- Counts and products require 64-bit integers.
