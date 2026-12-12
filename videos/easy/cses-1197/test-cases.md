# Test-case walkthroughs

## No negative cycle

For edges `1 -> 2` with weight `-3` and `2 -> 3` with weight `4`, distances stabilize. Pass `n` makes no update, so the answer is `NO`.

## Negative self-loop

An edge `2 -> 2` of weight `-1` improves on every pass. The reconstructed output can be `2 2`, a valid closed negative cycle.

## Disconnected cycle

Vertex `1` can be isolated while `3 -> 4 -> 3` totals `-2`. Zero-initializing all distances still detects it; a single-source run from `1` would fail.

## Parent direction

If real edges form `1 -> 2 -> 4 -> 1`, parents are followed as `1, 4, 2, 1`. Reversing produces the required directed order.
