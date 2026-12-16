# Algorithm derivation

1. Find all bridges using edge-ID-aware low-link DFS.
2. Contract every connected region after bridges are removed.
3. Build the bridge forest between contracted components.
4. Root each tree and precompute binary-lifting ancestors.
5. For request `x -> y`, find `lca`; mark `x..lca` upward and `lca..y` downward with two difference arrays.
6. Accumulate both arrays bottom-up.
7. A positive child-side marker forces the corresponding bridge direction; zero markers leave it flexible.
8. Translate forced direction to `R` or `L`, leaving all other edges `B`.

The guarantee of a feasible answer rules out conflicting positive markers on the same bridge.
