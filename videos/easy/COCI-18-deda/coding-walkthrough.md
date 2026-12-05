# C++ coding walkthrough

1. Round the leaf count up to a power of two.
2. Fill every node with integer infinity.
3. Implement `set_station` and pull minimums toward the root.
4. In `first_valid`, reject disjoint and too-large-minimum nodes.
5. Return the leaf index at the base case.
6. Recurse left first, returning immediately when it succeeds.
7. Convert a padded leaf beyond `N` to `-1` defensively.
