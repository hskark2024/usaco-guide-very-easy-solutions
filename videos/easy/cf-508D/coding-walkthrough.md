# C++ coding walkthrough

1. Map digits to `0..9`, uppercase letters to `10..35`, and lowercase letters to `36..61`.
2. Encode pair `(a,b)` as `a*62+b`, giving only 3844 possible states.
3. For each fragment, push its suffix-pair state into the prefix-pair adjacency vector and update degrees.
4. Check all `out_degree - in_degree` values and choose the start.
5. Use one explicit stack for Hierholzer and pop adjacency entries as separate directed edges.
6. Reverse the finished route and require exactly `n+1` states.
7. Decode the first pair, then append `route[i] % 62` for each later state.

Parallel edges are intentional: duplicate paper fragments must remain duplicate graph edges.
