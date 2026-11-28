# C++ coding walkthrough

1. Store each rectangle as three `long long` values and sort by `x`.
2. Define a `Line` with `slope`, `intercept`, and a `__int128` evaluator.
3. In `add`, handle equal slopes, then remove redundant back lines by cross multiplication.
4. In `query`, compare the first two line values and pop the first while it cannot win again.
5. Seed the hull with `{0,0}`.
6. Query at `-rectangle.y` and add `x*y-cost`.
7. Insert `{rectangle.x,current_dp}`.
8. Print the largest state value, not merely the last one.
