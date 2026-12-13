# De Bruijn Sequence

- **USACO Guide ID:** `cses-1692`
- **Source:** CSES
- **Difficulty:** Easy on the live USACO Guide
- **Official problem:** [CSES — De Bruijn Sequence](https://cses.fi/problemset/task/1692)
- **Solution:** [C++](../../solutions/cses-1692.cpp)

## Paraphrased problem

For a given `n`, construct the shortest binary string in which every possible binary string of length `n` occurs as one consecutive window. Any valid minimum-length construction is accepted.

## Visualization

Treat each `(n-1)`-bit suffix as a graph node. From suffix `x`, appending bit `b` uses the edge labeled `b` and moves to the new suffix formed by shifting `x` left and adding `b`. Each possible `n`-bit string is now exactly one edge. Walking every edge once is an Euler circuit.

```mermaid
flowchart LR
    A[Current n-1 bit suffix] -->|append 0| B[Shifted suffix ending in 0]
    A -->|append 1| C[Shifted suffix ending in 1]
    B --> D[Each edge is one n-bit window]
    C --> D
    D --> E[Hierholzer visits every edge once]
    E --> F[Prefix n-1 zeroes plus edge labels]
```

For `n=3`, node `01` has edges `010` and `011`, leading to suffixes `10` and `11`. Reading the starting suffix and then every chosen edge label turns the Euler circuit back into one bit string.

## Approach

1. Create `2^(n-1)` implicit nodes, encoded as integers.
2. Give each node two implicit outgoing edges, labeled `0` and `1`.
3. Run iterative Hierholzer from the all-zero suffix. An adjacency counter records which of a node's two edges is next.
4. Save an edge label when backtracking, reverse all saved labels, and place `n-1` zeroes in front.

### Complexity

- Time: `O(2^n)`
- Extra space: `O(2^n)`

## Why it is correct

Every binary string of length `n` has one `(n-1)`-bit prefix, one last bit, and one `(n-1)`-bit suffix, so it corresponds to exactly one graph edge. Every node has two incoming and two outgoing edges, and all nodes are reachable from the all-zero node, so an Euler circuit exists. Hierholzer uses every edge exactly once; therefore the output contains every length-`n` binary string exactly once as a window. It has `2^n+n-1` characters. Any string covering `2^n` distinct length-`n` windows needs at least that many characters, so the construction is minimum length.

## Verification notes

- Checks every `n` from `1` through `15`.
- Verifies the exact minimum length, binary alphabet, and all `2^n` distinct windows.
- Includes `n=1`, where there is no nonempty prefix node text.
- Exercises the maximum output size of `32782` characters at `n=15`.
