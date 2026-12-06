# Algorithm derivation

1. Only adjacent occurrences of the same value can form its closest pair.
2. Scan later endpoints from left to right.
3. When value at `r` last appeared at `p`, store distance `r-p` at coordinate `p`.
4. Path-copy this point insertion to create the root for prefix `r`.
5. Root `r` contains every adjacent equal pair completed by `r`.
6. Query minimum on coordinates `[l,r]` in root `r`.
7. Return `-1` if the minimum remains the infinity sentinel.
