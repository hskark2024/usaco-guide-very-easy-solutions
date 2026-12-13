# Test-case walkthroughs

## Simple path

Edges `1->2`, `2->3`, and `3->4` satisfy the endpoint degree differences. The only answer is `1 2 3 4`.

## Internal cycle

Edges `1->2`, `2->3`, `3->2`, and `2->4` let Hierholzer splice the cycle through levels `2` and `3` before finishing at `4`.

## Wrong degree

If level `1` has two more outgoing edges than incoming edges, one trail cannot use both unmatched departures. Print `IMPOSSIBLE`.

## Disconnected balanced cycle

A valid-looking path from `1` to `n` plus a separate directed cycle passes degree equations, but the constructed path is shorter than `m+1` and is rejected.
