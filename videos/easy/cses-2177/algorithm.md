# Algorithm derivation

1. A disconnected graph can never become strongly connected.
2. A bridge can cross its cut in only one directed sense, so it also makes the task impossible.
3. Run DFS and direct every tree edge from parent to child.
4. Direct each non-tree edge from descendant to ancestor when first claimed.
5. Maintain `entry` and `low` during the same traversal.
6. Reject if there is more than one DFS root or any tree edge has `low[child] > entry[parent]`.
7. Otherwise output the stored direction for every edge.

Downward tree paths let the root reach all vertices; bridge-free upward alternatives let all vertices return to the root.
