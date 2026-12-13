# C++ coding walkthrough

1. Compute `node_count = 1 << (n-1)` and `node_mask = node_count-1`.
2. Store `next_bit[node]`, whose values `0`, `1`, and `2` describe unused outgoing edges.
3. Keep a node stack and a parallel stack of incoming edge labels.
4. Compute the destination as `((node << 1) | bit) & node_mask`; masking last also handles `n=1`.
5. On backtracking, append the incoming label to the reversed answer.
6. Reverse all labels, prefix `n-1` zeroes, and print.
7. Reserve `2^n` characters to avoid repeated string reallocations.
