# C++ coding walkthrough

1. Read and sort unique weights for coordinate compression.
2. Build parent, depth, and traversal order with an iterative DFS.
3. Fill the binary-lifting ancestor table.
4. Store persistent nodes in a vector with node zero as the empty tree.
5. Make `add_value` copy one node on every segment-tree level.
6. Build each vertex root after its parent root.
7. Implement LCA by depth equalization and simultaneous lifting.
8. Implement kth descent with four node indices and left-child counts.
9. Map the final compressed leaf back to the original weight.
