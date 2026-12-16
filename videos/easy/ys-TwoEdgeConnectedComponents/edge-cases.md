# Edge-case checklist

- One vertex with a self-loop.
- Isolated vertices in disconnected graphs.
- A graph consisting only of bridges.
- One large cycle with no bridges.
- Two cycles joined by one bridge.
- Multiple parallel edges between the same endpoints.
- Self-loops mixed with ordinary edges.
- Maximum `N = M = 200000` without recursion.
- Output groups cover every vertex exactly once.
