# Storyboard

1. Contrast all-pairs queries with one fixed source.
2. Build the distance matrix: zero diagonal, infinity elsewhere, minimum parallel edge.
3. Animate the Floyd-Warshall split `i -> k -> j`.
4. State the processed-intermediate invariant.
5. Highlight a negative diagonal cell as a cycle gateway.
6. Paint every pair rectangle where `u -> k` and `k -> v` are reachable.
7. Walk through the official sample's finite and impossible answers.
8. Show overflow guards, complexity, and edge cases in C++.
