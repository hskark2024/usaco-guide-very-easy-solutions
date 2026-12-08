# Algorithm derivation

1. Use an implicit treap because the sequence changes length.
2. Store subtree size and modular subtree sum in every node.
3. Insert by splitting at `i` and merging `left + singleton + right`.
4. Delete by splitting before `i`, isolating one node, and joining the outside pieces.
5. Isolate `[l,r)` with splits at `r` and then `l`.
6. Reverse the middle by swapping children and toggling a lazy flag.
7. Apply `b*x+c` by updating `value`, `sum`, and composing the lazy function.
8. Read the middle sum for type 4, then merge all pieces back.
