# C++ coding walkthrough

1. Use `long long` for prefixes, DP values, slopes, and intercepts.
2. Evaluate lines and intersection cross products with `__int128`.
3. Add `{0,0}` for the empty prefix.
4. Read each unit and extend the prefix sum.
5. Query the hull before inserting the current state.
6. Calculate the current-only quadratic terms in `__int128`.
7. Derive and insert the new slope and intercept.
8. Print the DP value for the full prefix.
