# Algorithm derivation

1. Compress weights so a segment tree can index them.
2. Root the original tree at vertex 1.
3. Let persistent root `v` count weights from vertex 1 through `v`.
4. Make root `v` from root `parent[v]` with one path-copy insertion.
5. Find `w = LCA(u,v)` with binary lifting.
6. The path multiset is `root[u] + root[v] - root[w] - root[parent[w]]`.
7. At each value interval, compute its left-half count from those four roots.
8. Descend left if it contains the kth item; otherwise subtract its count and descend right.
