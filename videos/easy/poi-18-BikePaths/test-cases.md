# Test-case walkthroughs

## Official sample structure

Intersections `1, 2, 4, 6` are mutually reachable, so they share an answer. The separate chain `5 -> 3 -> 7` gives reachable counts two, one, and zero.

## Directed path

For `1 -> 2 -> 3 -> 4`, the answers are `3, 2, 1, 0`. Reverse topological DP produces these suffix sizes directly.

## One cycle

Every intersection reaches every other, so a cycle of size `k` gives answer `k - 1` at every vertex.

## Independent validation

Random tests use directed-cycle SCCs joined by an oriented component tree. DFS from every original vertex gives the literal expected count.
