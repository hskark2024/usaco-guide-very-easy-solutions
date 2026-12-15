# Algorithm derivation

1. A set of closed tours gives every junction even degree.
2. Because the promised graph is connected and all degrees are even, all streets can be joined into one Euler circuit.
3. Run iterative Hierholzer with shared undirected edge IDs to build that circuit in `O(n+m)` time.
4. Scan the circuit while keeping a stack whose vertices are distinct and `position[v]` for active vertices.
5. If the next vertex is new, append it.
6. If it repeats at position `p`, the stack suffix from `p` plus the new edge is a simple cycle. Print the suffix without repeating its start.
7. Remove the suffix's inner vertices from the active lookup and continue from the closing vertex.
8. Every Euler-circuit edge is cut into exactly one cycle, so the output covers every street exactly once.
