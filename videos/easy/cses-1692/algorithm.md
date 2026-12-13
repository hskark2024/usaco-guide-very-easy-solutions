# Algorithm derivation

1. A length-`n` binary string is an edge from its `(n-1)`-bit prefix to its `(n-1)`-bit suffix.
2. Encode suffix nodes from `0` through `2^(n-1)-1`; each has edges labeled `0` and `1`.
3. Run iterative Hierholzer from node `0`, using a two-state adjacency counter per node.
4. Store an edge label when its destination is popped from the traversal stack.
5. Reverse the stored labels and prepend `n-1` zeroes.
6. The graph has `2^n` edges, so time and extra space are `O(2^n)`.
