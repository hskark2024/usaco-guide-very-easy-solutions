# Test-case walkthroughs

## Official example

The nine-tree road has weights `1,2,3,1,3,1,2,1,1` and varying segment lengths. Prefix weights produce the base cost. Querying every possible second sawmill selects the best first one, and the minimum final cost is `26`.

## Two trees

Both new sawmills must be placed at the two tree positions. No tree travels at all, so the result is zero.

## Heavy top tree

When the first tree is much heavier than all others, a line with the earliest large prefix weight can dominate. The hull keeps it until a later line truly becomes better.
