# C++ coding walkthrough

1. Store `N` as `int`, but store `K` and every `a_i` as `long long`.
2. Use `long double` for thresholds and total time.
3. Write a capped `count_improvements(lambda)` helper using the quadratic formula.
4. Binary-search between zero and `max(a_i)+1` for 200 iterations.
5. Recompute each floor's extra-worker count on the just-too-high boundary.
6. Sum `a_i/(extras+1)` and apply the threshold correction.
7. Use `llroundl` only once, after the full optimum is assembled.
