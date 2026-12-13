# C++ coding walkthrough

1. Store `(neighbor, edge_id)` in both endpoint adjacency lists.
2. Count degrees and reject any odd value.
3. Create `used[m]`, one adjacency pointer per vertex, and a stack starting with `1`.
4. Skip already-used IDs before choosing the next street.
5. Mark the chosen ID and push its neighbor.
6. When no edge remains, pop into `reversed_route`.
7. Require `reversed_route.size() == m+1`, then reverse and print.
