# C++ coding walkthrough

1. Store original edges plus forward and reverse adjacency lists.
2. Run iterative Kosaraju and count vertices assigned to every SCC.
3. Build `dag` from each original edge whose component IDs differ.
4. Count indegrees and create a topological component order with Kahn's queue.
5. Initialize `reachable` with component sizes.
6. Traverse topological order backward and add every successor total.
7. Print `reachable[component[v]] - 1` for each original vertex.
