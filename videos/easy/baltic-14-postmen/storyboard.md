# Storyboard

1. **Goal** — Show a street map and the rules: closed tours, no repeated junction inside a tour, every street exactly once.
2. **Euler clue** — Pair arrivals and departures to explain why all degrees are even.
3. **Build one circuit** — Animate iterative Hierholzer consuming edge IDs.
4. **The remaining issue** — Highlight repeated junctions in a long Euler circuit.
5. **Cut on repetition** — Scan `1-2-3-1-4-5-1`, cutting `1 2 3` and `1 4 5`.
6. **Data structures** — Display the active distinct stack and `position[v]` array.
7. **Correctness and complexity** — Each cut is simple; all circuit edges are partitioned; `O(n+m)`.
8. **C++ and tests** — Point to iterative stacks, edge IDs, randomized validation, and the 500k cycle.
