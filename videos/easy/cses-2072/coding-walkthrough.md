# C++ coding walkthrough

1. Give each node a character, random priority, subtree size, and two children.
2. Make `recalculate` restore size after structural changes.
3. In `split`, compare the desired prefix length with the left-subtree size.
4. In `merge`, keep the larger-priority root and recursively attach the other tree.
5. Build the starting treap by appending singleton nodes.
6. Translate CSES one-based inclusive positions into split counts `b` and `a-1`.
7. Rejoin outside pieces first, then append the isolated middle.
8. Use iterative in-order traversal to produce the answer safely.
