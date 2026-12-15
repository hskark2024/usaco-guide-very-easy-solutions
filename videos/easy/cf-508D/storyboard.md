# Storyboard

1. **Password fragments** — Show overlapping three-character windows from a hidden string.
2. **Choose the graph correctly** — Two-character strings are vertices; fragments are directed edges.
3. **Overlap becomes movement** — Animate `aba` as `ab -> ba` and a compatible next edge.
4. **Euler degree rules** — Compare balanced circuit states with one start and one end.
5. **Hierholzer** — Follow and backtrack edges using an explicit stack.
6. **Connectivity certificate** — A valid result must contain exactly `n+1` pair states.
7. **Rebuild the string** — First pair plus one final character per later pair.
8. **C++ and tests** — Show 3844-state encoding, duplicate edges, brute-force checking, and 200k stress.
