# Test-case walkthroughs

## Triangle

Streets `1-2`, `2-3`, and `3-1` give every crossing degree two. One route is `1 2 3 1`, which uses all three streets once.

## Odd degree

The path `1-2-3` has odd degree at `1` and `3`. A closed route cannot pair every arrival and departure, so the answer is `IMPOSSIBLE`.

## Disconnected even graph

Two separate triangles have only even degrees. Starting at `1` reaches just one triangle, so the route has fewer than `m+1` vertices and must be rejected.

## Large graph

A circulant graph connecting every vertex to offsets one and two has degree four. Hierholzer should print `m+1` vertices without recursion-depth risk.
