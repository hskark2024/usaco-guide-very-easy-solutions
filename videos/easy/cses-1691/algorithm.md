# Algorithm derivation

1. Give each undirected street a unique edge ID and store it at both endpoints.
2. If any crossing has odd degree, print `IMPOSSIBLE`.
3. Start iterative Hierholzer at crossing `1`.
4. Take and mark unused edge IDs; when no edge remains, move the crossing from the stack to the reverse route.
5. If the route does not contain `m+1` crossings, some street is disconnected from the post office.
6. Reverse and print the route in `O(n+m)` time and space.
