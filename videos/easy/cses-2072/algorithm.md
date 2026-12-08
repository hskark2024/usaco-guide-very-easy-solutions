# Algorithm derivation

1. A normal string move can shift `O(N)` characters, which is too slow.
2. Store the characters in implicit-treap in-order sequence.
3. Subtree sizes let `split(root,k)` isolate the first `k` characters.
4. For inclusive `[a,b]`, split at `b` into `(through_b, after_b)`.
5. Split `through_b` at `a-1` into `(before_a, cut_block)`.
6. Merge as `before_a + after_b + cut_block`.
7. Print one final in-order traversal.
