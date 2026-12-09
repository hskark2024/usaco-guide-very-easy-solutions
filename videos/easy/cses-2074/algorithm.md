# Algorithm derivation

1. Direct reversals can cost `O(N)`, so represent the array with an implicit treap.
2. Store subtree size for positional splits and subtree sum for queries.
3. Split at `b` and `a-1` to isolate the inclusive range.
4. Reverse by swapping children and toggling a lazy flag.
5. Answer a query from the isolated root's stored 64-bit sum.
6. Merge all three pieces after either kind of operation.
