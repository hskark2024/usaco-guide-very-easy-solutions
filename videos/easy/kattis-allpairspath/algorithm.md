# Algorithm derivation

1. The small `n` and many arbitrary-pair queries favor an `n x n` dynamic program.
2. Initialize direct distances, keeping the lightest parallel edge and zero-length self paths.
3. Floyd-Warshall tries each vertex as the last newly allowed intermediate.
4. A negative diagonal `dist[k][k] < 0` identifies a repeatable negative closed walk.
5. Mark `(u,v)` as negative infinity precisely when `u` reaches such a `k` and `k` reaches `v`.
6. Otherwise the final table distinguishes finite answers from impossible ones.
7. Complexity is `O(n^3 + q)` time and `O(n^2)` memory.
