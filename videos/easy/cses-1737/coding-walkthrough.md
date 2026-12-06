# C++ coding walkthrough

1. Store child indices and a 64-bit sum in each node.
2. Keep all nodes in one vector so indices stay stable.
3. Make `assign` return the new root of its recursive interval.
4. At a leaf, allocate a node with the new value.
5. At an internal node, replace one child and share the other.
6. Keep one root index per array version.
7. Use the selected root for updates and queries.
