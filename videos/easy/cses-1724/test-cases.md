# Test-case walkthroughs

## Official example

Repeated trips around the directed cycle produce an eight-edge walk from node `1` to node `3` with minimum total cost `27`.

## No exact-length walk

Even if the destination is reachable in two edges, asking for exactly three may be impossible. The target cell then remains infinity and prints `-1`.

## Parallel edges

When two edges share the same direction, only the lighter one can belong to an optimal walk, so the base matrix stores their minimum.
