# C++ coding walkthrough

1. Store each doll as `(outer, inner)` and sort by inner, then outer.
2. Build a parallel sorted-inner array for binary search.
3. Define a `Best` pair containing extra space and number of ways.
4. Merge by smaller extra space; add counts modulo `1e9+7` on ties.
5. Process indices from right to left.
6. Binary-search `lower_bound(inner, outer[i])`.
7. Query the suffix, apply the shell-thickness recurrence, and point-update.
8. Query the full range and print its count.
