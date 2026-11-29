# Algorithm derivation

1. Pig `j` eats the set of indices divisible by `a[j]`.
2. The eaten positions are the union of those sets.
3. Sort, deduplicate, and remove hunger values divisible by a smaller retained value.
4. For `N <= 10^6`, mark every multiple directly.
5. Otherwise `K <= 20`, so enumerate all nonempty subsets.
6. A subset intersection is the multiples of its LCM.
7. Its size in `[0,N-1]` is `1 + floor((N-1)/LCM)`.
8. Apply alternating inclusion-exclusion signs and subtract the union from `N`.
