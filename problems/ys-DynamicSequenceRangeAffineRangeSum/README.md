# Library Checker — Dynamic Sequence Range Affine Range Sum

- Official problem: [Library Checker — Dynamic Sequence Range Affine Range Sum](https://judge.yosupo.jp/problem/dynamic_sequence_range_affine_range_sum)
- USACO Guide ID: `ys-DynamicSequenceRangeAffineRangeSum`
- Difficulty on the checked USACO Guide listing: Easy
- Listing evidence: [Treaps module at Guide commit `5719aa4`](https://github.com/cpinitiative/usaco-guide/blob/5719aa4fc9074c1a2694f66e51743d57fe4462df/content/6_Advanced/Treaps.problems.json)
- Topics: implicit treap, lazy propagation, affine transformation, range sum, insertion, deletion, reversal
- Solution: [`solutions/ys-DynamicSequenceRangeAffineRangeSum.cpp`](../../solutions/ys-DynamicSequenceRangeAffineRangeSum.cpp)

## Paraphrased summary

Maintain a changing integer sequence modulo `998244353`. Queries insert or erase one value, reverse a half-open range, apply `x <- b*x+c` to a range, or ask for a range sum.

## Visualization

Every range operation uses two splits to isolate `[l,r)`, changes only the middle treap, and then merges all three pieces.

```mermaid
flowchart LR
    R[root] --> S1[split at r]
    S1 --> LR[first r values]
    S1 --> C[after r]
    LR --> S2[split at l]
    S2 --> A[before l]
    S2 --> B[target range]
    B --> X{operation}
    X -->|reverse| V[toggle reverse flag]
    X -->|affine| F[compose lazy b,c]
    X -->|sum| Q[read stored sum]
    V --> M[merge A+B+C]
    F --> M
    Q --> M
```

Each treap node stores its value, subtree size, subtree sum, reversal flag, and a pending affine function.

## Approach

1. Represent the sequence as an implicit treap indexed by subtree sizes.
2. Store the modular sum of each subtree.
3. Lazily apply `g(x)=b*x+c`: update the node value and sum immediately, then compose `g` with its pending child transformation.
4. Lazily reverse a subtree by swapping its children and toggling a flag.
5. Use split and merge for insertion and deletion.
6. Isolate `[l,r)` for reverse, affine, and sum operations, then reassemble the treap.

## Why it is correct

The in-order traversal always equals the represented sequence because split partitions by element count and merge preserves each input treap's internal order. Insertion adds one singleton between the correct prefix and suffix; deletion isolates exactly one element.

For every node, `sum` equals the modular sum of its represented subsequence. Applying `b*x+c` changes a subtree sum from `S` to `b*S+c*size`, which the algorithm stores immediately. Composing a new transform `g` after an existing pending transform `f` as `g(f(x))` guarantees descendants receive exactly the chronological operations when pushed. Reversal swaps sequence order but not its sum, so its lazy flag is also exact. Therefore every update maintains the sequence and aggregate invariants, and every isolated range-sum query returns the required value.

## Complexity

- Expected time per operation: `O(log (N+Q))`
- Memory: `O(N + number of insertions)`
- All arithmetic is modulo `998244353`

## Verification notes

The official example is a smoke test, extended with an affine update. Random mixed histories are checked against a literal Python list, including insertions at both ends, deleting to an empty sequence, nested reversals, zero multipliers, and affine composition. Separate tests cover the official maximum initial length `N=500,000` and maximum operation count `Q=500,000`.
