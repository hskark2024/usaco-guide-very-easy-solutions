# C++ coding walkthrough

1. Read the values into `long long` and sum only positive values for a safe penalty bound.
2. Represent a DP state with `pair<long long,int>` so normal pair comparison handles tie-breaking.
3. Keep only `outside` and `inside`; copy both before each transition.
4. Update `outside` by skipping the plate and `inside` by starting or continuing a segment.
5. Put the scan in `solve_with_penalty(lambda)`.
6. Binary-search an integer penalty with the monotone segment-count predicate.
7. Print the penalized score plus `lambda*K` using 64-bit arithmetic.
