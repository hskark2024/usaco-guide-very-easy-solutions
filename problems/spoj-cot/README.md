# SPOJ COT — Count on a tree

- Official problem: [SPOJ — Count on a tree](https://www.spoj.com/problems/COT/)
- USACO Guide ID: `spoj-cot`
- Difficulty on the checked USACO Guide listing: Easy
- Listing evidence: [Persistent Data Structures module at Guide commit `5719aa4`](https://github.com/cpinitiative/usaco-guide/blob/5719aa4fc9074c1a2694f66e51743d57fe4462df/content/6_Advanced/Persistent.problems.json)
- Topics: persistent segment tree, binary lifting, LCA, coordinate compression, kth order statistic
- Solution: [`solutions/spoj-cot.cpp`](../../solutions/spoj-cot.cpp)

## Paraphrased summary

Every tree vertex has an integer weight. For each query, take all vertices on one requested path and report its kth smallest weight.

## Visualization

Root the tree at vertex 1. Give each vertex a persistent frequency-tree version containing the weights from the root through that vertex. Four versions then isolate one arbitrary path.

```mermaid
flowchart TD
    R[root version: empty] --> A[root-to-u version]
    R --> B[root-to-v version]
    A --> Q[path multiset]
    B --> Q
    L[root-to-LCA version] -->|subtract| Q
    P[root-to-parent-of-LCA version] -->|subtract| Q
    Q --> K[descend by left-half counts]
    K --> O[kth smallest weight]
```

At every segment-tree level, count how many path weights fall in the left value half. If that count reaches `k`, descend left; otherwise subtract it from `k` and descend right.

## Approach

1. Compress all node weights into sorted distinct indices.
2. Root the input tree and build binary-lifting ancestors and depths.
3. For every vertex `v`, copy its parent's persistent root and add `weight[v]`.
4. For query `(u,v,k)`, find `w = LCA(u,v)`.
5. Represent the path frequency table as `root[u] + root[v] - root[w] - root[parent[w]]`.
6. Descend the four segment-tree versions together to locate the kth compressed index.
7. Translate that index back to its original weight.

## Why it is correct

`root[x]` counts exactly the weights on the root-to-`x` path. The root-to-`u` and root-to-`v` paths together count every vertex on the desired path, but they also count vertices above the LCA twice and the LCA twice. Subtracting `root[w]` and `root[parent[w]]` removes the two unwanted root prefixes while leaving the LCA once. Thus the four-version expression is exactly the weight multiset on `u`–`v`.

During kth descent, the four left-child counts give the exact number of remaining path weights in the lower value half. The kth item is in that half precisely when this count is at least `k`; otherwise it is the `(k-left_count)`th item in the upper half. Repeating until one compressed value remains returns exactly the kth smallest path weight.

## Complexity

- Preprocessing: `O(N log N)` time and `O(N log N)` persistent nodes
- Each query: `O(log N)` for LCA plus `O(log N)` for kth descent
- Auxiliary ancestor table: `O(N log N)`

## Verification notes

The official example is a smoke test. Independent randomized tests compare every answer with a literal path walk and sort, including duplicate and negative weights, one-vertex paths, ancestor endpoints, and LCAs at the root. A 100,000-node chain checks the official maximum size, iterative traversal, all binary-lifting levels, and 100,000 distinct weights.
