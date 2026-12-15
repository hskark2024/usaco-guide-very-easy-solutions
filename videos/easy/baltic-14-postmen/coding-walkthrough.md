# C++ coding walkthrough

1. Read `(neighbor, edge_id)` into both endpoints' adjacency lists.
2. Keep `used[m]` and one adjacency pointer per junction.
3. Run Hierholzer with an explicit `traversal_stack`; move stuck vertices into `reversed_euler`.
4. Require `reversed_euler.size() == m+1`, then reverse it.
5. Start `simple_path` with the circuit's first vertex and set its `position`.
6. Append unseen circuit vertices to the active path.
7. On a repeated vertex, print from its saved position through the active path's end.
8. Reset positions of removed vertices and shrink the path to the repeated vertex.

The code is iterative throughout, which matters at the `500000`-edge limit.
