# CSES 2073 — Substring Reversals

- Official problem: [CSES — Substring Reversals](https://cses.fi/problemset/task/2073)
- USACO Guide ID: `cses-2073`
- Difficulty on the checked USACO Guide listing: Easy
- Listing evidence: [Treaps module at Guide commit `26a0170`](https://github.com/cpinitiative/usaco-guide/blob/26a0170eb0cffb555ff8ae84b91038d6805a1a62/content/6_Advanced/Treaps.problems.json)
- Topics: implicit treap, lazy propagation, substring reversal
- Solution: [`solutions/cses-2073.cpp`](../../solutions/cses-2073.cpp)

## Paraphrased summary

Start with an uppercase string. Each operation reverses one inclusive range in the current string. After every operation has been applied, print the final string.

## Visualization

An implicit treap stores the string in in-order traversal. Two splits isolate the requested substring, and one lazy reversal marker flips that entire piece.

```mermaid
flowchart LR
    S[current string treap] --> A[split after b]
    A --> AB[prefix through b]
    A --> C[after b]
    AB --> D[split after a minus one]
    D --> L[before a]
    D --> M[substring a through b]
    M --> R[swap children and toggle lazy reverse]
    L --> J[merge all three pieces]
    R --> J
    C --> J
```

For `AYBABTU`, reversing positions `3..4` changes `BA` into `AB`, producing `AYABBTU`. The treap performs this without shifting the unaffected characters.

## Approach

1. Store one character in each implicit-treap node.
2. Maintain subtree sizes so `split(root,k)` returns the first `k` characters and the remainder.
3. Split after `b`, then split the left piece after `a-1`; the second result is exactly `[a,b]`.
4. Reverse that whole middle treap lazily by swapping its children and toggling a flag.
5. Merge the three pieces in their original outer order.
6. Push remaining lazy flags during the final in-order traversal.

## Why it is correct

The in-order traversal of the treap is always the current string. The two splits partition it into the characters before `a`, the characters from `a` through `b`, and the characters after `b`. Applying the lazy reversal to the middle treap reverses exactly its in-order traversal while leaving the other pieces unchanged. Merging the three pieces restores their required outside order. Thus one operation produces exactly the specified string; induction over all operations proves the printed traversal is the final required string.

## Complexity

- Build: `O(N log N)` expected time
- Each reversal: `O(log N)` expected time
- Final traversal: `O(N)`
- Memory: `O(N)`

## Verification notes

The official example is included. Random operations are compared with direct string slicing. Tests include one-character and full-string ranges, repeated letters, even and odd interval lengths, nested reversals, and the official maximum `N=M=200,000`.
