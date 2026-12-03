# Test-case walkthroughs

## Official uniforming example

With four wires and five balancers, pointing all balancers upward makes every start finish on wire `1`, so `^^^^^` is valid.

## Isolated wire

Three wires with only a balancer between `1` and `2` cannot merge wire `3` with the others. The row intersection is empty, so the answer is `-1`.

## Two common candidates

If more than one destination survives, choosing the smallest set bit is sufficient; reconstruction only needs one target.
