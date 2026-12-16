# Test-case walkthroughs

## Triangle

Direct `1 -> 2`, `2 -> 3`, and the back edge `3 -> 1`. Every vertex lies on one directed cycle, so the result is strongly connected.

## Bridge tail

A triangle plus edge `3-4` fails. The child at 4 has no back edge, so `low[4] > entry[3]`; the program prints `IMPOSSIBLE`.

## Disconnected cycles

Each cycle has no internal bridge, but DFS needs two roots. Direction choices cannot connect the cycles, so the answer is still impossible.

## Independent validation

For every successful output, the verifier checks the undirected input-edge multiset, reaches all vertices in the printed direction, and reaches all again after reversing every arrow.
