# AtCoder ABC258 G — Triangle

- Official problem: [AtCoder ABC258 G — Triangle](https://atcoder.jp/contests/abc258/tasks/abc258_g)
- USACO Guide ID: `ac-triangle`
- Difficulty on the checked USACO Guide listing: Easy
- Listing evidence: [Bitsets module at Guide commit `2c0b55f`](https://github.com/cpinitiative/usaco-guide/blob/2c0b55ffce28cf9be465370eca752426cdca59f7/content/5_Plat/Bitsets.problems.json)
- Topics: bitsets, graph triangles, common neighbors
- Solution: [`solutions/ac-triangle.cpp`](../../solutions/ac-triangle.cpp)

## Paraphrased summary

Given the adjacency matrix of a simple undirected graph, count unordered triples of vertices whose three possible edges all exist.

## Visualization

For an existing edge `(u,v)`, intersect the two endpoint neighbor sets. Every common neighbor closes one triangle around that edge.

```mermaid
flowchart LR
    A[adjacency matrix] --> R[one bitset per row]
    E[each edge u v] --> I[neighbors u AND neighbors v]
    R --> I
    I --> C[count common neighbors]
    C --> D[sum then divide by 3]
```

## Approach

1. Store every adjacency row as a fixed-size bitset.
2. For each undirected edge `u < v`, compute `(neighbors[u] & neighbors[v]).count()`.
3. Add all common-neighbor counts.
4. Divide by three because each triangle is found from each of its three edges.

## Why it is correct

For an edge `(u,v)`, a vertex `w` appears in both neighbor bitsets exactly when edges `(u,w)` and `(v,w)` also exist. Thus each common set bit corresponds to exactly one triangle containing `(u,v)`. Every triangle has three edges, so the total counts each triangle exactly three times and nothing else. Dividing by three gives the requested number of unordered triples.

## Complexity

- Time: `O(n^3 / word_size)` bit operations.
- Memory: `O(n^2 / word_size)` machine words.

## Verification notes

The official examples return `2` and `0`. Random simple graphs are compared with literal triple enumeration; complete, empty, sparse, and maximum-size graphs check counting and performance limits.
