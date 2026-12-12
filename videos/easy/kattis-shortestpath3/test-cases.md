# Test-case walkthroughs

## Official first case

Source `0` reaches `1 -> 2 -> 1`, whose total is `-1`. Node `1` is therefore `-Infinity`. Node `3` keeps finite distance `2`, and node `4` is `Impossible`.

## Unreachable cycle

If source `0` reaches only node `1`, while nodes `2` and `3` form a negative cycle, queries for `2` and `3` remain `Impossible`. The extra scan ignores edges whose starts still have infinite distance.

## Downstream effect

With a reachable negative self-loop at `1` and edges `1 -> 2 -> 3`, all of `1`, `2`, and `3` are `-Infinity`, even though only `1` lies on the cycle.

## Finite negative edge

Edges `0 -> 1` of weight `5` and `1 -> 2` of weight `-7` give finite distance `-2`; a negative edge alone does not mean negative infinity.
