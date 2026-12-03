# C++ coding walkthrough

1. Store adjacency lists and indegrees.
2. Run Kahn's queue to build `order`.
3. Declare the large bitset table in global storage.
4. Set `reachable[node][node]` for every node.
5. Traverse `order` backward.
6. OR every successor row into the current row.
7. Print `.count()` for each row with spaces.
