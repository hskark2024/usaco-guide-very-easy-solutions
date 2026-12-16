# C++ coding walkthrough

1. Read `long long` room values and store both graph directions.
2. Run iterative Kosaraju and fill `component[room]`.
3. Add each room's value into `component_coins[id]`.
4. Add every cross-component edge to `dag` and increment its destination indegree.
5. Initialize `best` from component weights and queue all zero-indegree nodes.
6. Pop topologically and maximize each successor's total.
7. Track and print the greatest `best` value.
