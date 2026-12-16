# Algorithm derivation

1. Mutual reachability is an equivalence relation, so it partitions the graph into SCCs.
2. DFS finishing time places a component before every component that can still lead into it in the reversed graph.
3. Run DFS on the original graph and save vertices at exit time.
4. Read that list backward.
5. Each new DFS in the reversed graph fills exactly one SCC.
6. Assign a new one-based label to every filled component and print all labels.

Both passes touch every vertex and edge once, giving `O(N + M)` time.
