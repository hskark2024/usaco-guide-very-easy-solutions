# CSES 2072 — Cut and Paste

- Official problem: [CSES — Cut and Paste](https://cses.fi/problemset/task/2072)
- USACO Guide ID: `cses-2072`
- Difficulty on the checked USACO Guide listing: Easy
- Listing evidence: [Treaps module at Guide commit `5719aa4`](https://github.com/cpinitiative/usaco-guide/blob/5719aa4fc9074c1a2694f66e51743d57fe4462df/content/6_Advanced/Treaps.problems.json)
- Topics: implicit treap, split, merge, sequence editing
- Solution: [`solutions/cses-2072.cpp`](../../solutions/cses-2072.cpp)

## Paraphrased summary

Maintain an uppercase string. Each operation removes one inclusive substring from its current position and appends that block to the end. Print the final string.

## Visualization

The in-order traversal of an implicit treap is the string. Subtree sizes replace ordinary search keys.

```mermaid
flowchart LR
    S[current sequence] --> A[split after b]
    A --> AB[prefix through b]
    A --> C[after b]
    AB --> D[split before a]
    D --> L[before a]
    D --> M[cut block a through b]
    L --> E[merge L with C]
    C --> E
    E --> F[append M]
    M --> F
```

For `AYBABTU` and cut `[3,5]`, the pieces are `AY`, `BAB`, and `TU`. Rejoining outside pieces and then the cut block gives `AYTUBAB`.

## Approach

1. Store one character per implicit-treap node.
2. Maintain each node's subtree size so `split(root,k)` can separate the first `k` characters.
3. For one-based inclusive `[a,b]`, split after `b` into `(through_b, suffix)`.
4. Split `through_b` after `a-1` into `(prefix, cut_block)`.
5. Rebuild as `prefix + suffix + cut_block` with treap merges.
6. Output an in-order traversal after all operations.

## Why it is correct

An implicit treap preserves sequence order through its in-order traversal. The first split places exactly positions `1..b` in `through_b`; the second places exactly `1..a-1` in `prefix`, so `cut_block` is exactly `a..b`. Merging `prefix` with `suffix` removes that block without changing the order of any remaining characters. Merging `cut_block` last appends it unchanged. Therefore each operation produces exactly the required string, and induction over all operations proves the final traversal is the requested answer.

## Complexity

- Build: `O(N log N)` expected time
- Each cut and paste: `O(log N)` expected time
- Final traversal: `O(N)`
- Memory: `O(N)`

## Verification notes

The official example is included. Random strings and random inclusive cuts are compared with direct list slicing. Tests cover one character, the full string, a prefix, a suffix, repeated letters, and single-character blocks. A case with `N=M=200,000` exercises both official limits.
