# C++ coding walkthrough

1. Build `graph` and `reverse_graph` together.
2. Keep `visited` and `finish_order` for the first pass.
3. Simulate recursive exit time with stack frames `(vertex, next_edge_index)`.
4. Iterate `finish_order` backward.
5. Use a simple vertex stack on the reverse graph and fill `kingdom` IDs.
6. Increment `kingdom_count` after each completed flood.
7. Print one-based IDs, which need not match any fixed sample numbering.
