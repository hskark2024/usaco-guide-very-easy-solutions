# Algorithm derivation

1. Direct substring reversal may cost `O(N)` per operation.
2. Represent sequence order with an implicit treap's in-order traversal.
3. Store subtree sizes so split can work by character count.
4. Split at `b`, then at `a-1`, to isolate `[a,b]`.
5. Reverse the middle lazily by swapping children and toggling a flag.
6. Push that flag only when an operation descends through the node.
7. Merge `before + middle + after` and finally print in-order.
