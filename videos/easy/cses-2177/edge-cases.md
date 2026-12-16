# Edge-case checklist

- One simple cycle.
- A tree, where every edge is a bridge.
- A cycle with one bridge tail.
- Several disconnected bridgeless components.
- Dense connected graph with many back edges.
- Input-edge order unrelated to DFS order.
- Every output edge appears exactly once.
- Maximum `N = 100000`, `M = 200000` without recursion.
