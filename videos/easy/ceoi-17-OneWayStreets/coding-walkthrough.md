# C++ coding walkthrough

1. Preserve each road's original ordered endpoints and add two adjacency entries with its edge ID.
2. Run iterative Tarjan DFS and mark bridges.
3. Assign component IDs with an iterative traversal over non-bridge roads.
4. Add each bridge to a component forest and root all trees.
5. Build `jump[level][component]` for LCA.
6. Read each request, convert endpoints to components, and update `upward` and `downward` differences.
7. Traverse the stored root order backward, classify the parent bridge, then accumulate into the parent.
8. Start the answer string as all `B`; overwrite only forced bridge positions with `R` or `L`.
