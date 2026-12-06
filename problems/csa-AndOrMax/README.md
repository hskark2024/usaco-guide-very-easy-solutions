# CSAcademy — And or Max

- Official problem: [CSAcademy — And or Max](https://csacademy.com/contest/round-70/task/and-or-max)
- USACO Guide ID: `csa-AndOrMax`
- Difficulty on the checked USACO Guide listing: Easy
- Listing evidence: [Advanced Segment Tree Beats module at Guide commit `bde2bc6`](https://github.com/cpinitiative/usaco-guide/blob/bde2bc6e7aa76ef49f6e5f769afd131c3c0410da/content/6_Advanced/Segtree_Beats.problems.json)
- Topics: segment tree beats, lazy propagation, bitwise AND/OR, range maximum
- Solution: [`solutions/csa-AndOrMax.cpp`](../../solutions/csa-AndOrMax.cpp)

## Paraphrased summary

Maintain a non-negative integer array. A query either applies bitwise AND with a mask to a whole subarray, applies bitwise OR with a mask to a whole subarray, or asks for the maximum value in a subarray.

## Visualization

Imagine each segment-tree node as a stack of bit columns. `all_and` marks columns that are one in every value, while `all_or` marks columns that are one somewhere. A bit where these labels disagree is mixed. An update can stay at the node only when every bit it would change is uniform; otherwise that mixed column forces the update downward.

```mermaid
flowchart TD
    U[range AND or OR] --> F{fully covered?}
    F -- no --> D[push lazy tag and recurse]
    F -- yes --> M[find mixed bits: all_or XOR all_and]
    M --> S{every affected bit uniform?}
    S -- yes --> A[transform maximum, AND, OR and lazy tag]
    S -- no --> D
    D --> P[pull maximum, AND and OR]
    Q[range maximum query] --> R[ordinary segment-tree query]
```

## Approach

1. Store each interval's maximum, bitwise AND of all values, and bitwise OR of all values.
2. Represent every lazy operation as `f(v) = (v & and_mask) | or_mask` so AND and OR updates can be composed.
3. For range AND by `x`, inspect bits cleared by `x`. Apply at the current node if none of those bits are mixed.
4. For range OR by `x`, inspect bits set by `x`. Apply at the current node if none of those bits are mixed.
5. If the safety test fails, push the lazy function and recurse. Range maximum queries are standard.

## Why it is correct

`all_and` has a bit exactly when every value has it, and `all_or` has a bit exactly when at least one value has it. Their XOR therefore identifies precisely the bits that vary within the interval.

An AND update changes only bits that are zero in its mask. If every such bit is uniform, clearing it changes the same bit in every element, so the relative ordering contributed by all other bits is unchanged and transforming the old maximum gives the new maximum. The same reasoning applies to the one bits introduced by OR. The stored AND and OR summaries transform by the same function, and composing lazy functions preserves the exact update order. When a changed bit is mixed, recursion eventually reaches safe nodes or leaves, so every covered value receives exactly the requested operation. Pulling the three summaries restores every node invariant.

## Complexity

Let `B` be the number of value bits, at most 32 here.

- Range maximum: `O(log N)`
- Range AND/OR: amortized `O(B log N)`
- Memory: `O(N)`

The amortized bound follows the segment-tree-beats potential: expensive descents resolve affected mixed bits, while query boundaries create only logarithmically many partial nodes.

## Verification notes

Random AND, OR, and maximum sequences are compared with a literal array model after every maximum query. Tests include all-zero and all-one masks, single elements, whole-array operations, alternating bit patterns, values using high bits, and a maximum-size repeated-update stream.
