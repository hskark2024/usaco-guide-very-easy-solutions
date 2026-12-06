# Algorithm derivation

1. Represent every array version by a segment-tree root.
2. Build the initial root normally.
3. For an assignment, copy the nodes on one root-to-leaf path.
4. Share each untouched child with the old version.
5. Replace only the selected version's root.
6. Copy a version by appending its root index.
7. Run ordinary range-sum queries from the requested root.
