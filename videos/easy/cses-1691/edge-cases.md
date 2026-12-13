# Edge-case checklist

- Odd degree at the post office.
- Odd degree away from the post office.
- All degrees even but some streets are disconnected from crossing `1`.
- Crossing `1` belongs to the only nonempty street component.
- Several valid Euler circuits; validate edges rather than exact output order.
- Shared undirected edge ID is marked once from either endpoint.
- Maximum `n=100000` and `m=200000` without recursive DFS.
- Printed route has exactly `m+1` vertices and begins and ends at `1`.
