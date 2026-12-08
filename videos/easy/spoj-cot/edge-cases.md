# Edge-case checklist

- `u` and `v` are the same vertex.
- One endpoint is an ancestor of the other.
- The LCA is the global root.
- `k=1` or `k` equals the path length.
- Several path vertices have equal weights.
- Weights are negative or very large before compression.
- The tree is a 100,000-node chain.
- The answer occurs at either end of the compressed range.
