# Test-case walkthroughs

## Official sample

The chain `0 -> 1 -> 2` gives distance `4` from `0` to `2` and `2` from `1` to `2`. Vertex `3` cannot reach `0`. Staying at `3` costs `0`, which beats its positive self-loop.

## Parallel edges

If `0 -> 1` has weights `8` and `3`, initialization must keep `3`; later Floyd phases should not be forced to repair a wrong direct choice.

## Negative gateway

If `0` reaches a `1 <-> 2` cycle of total `-1` and `2` reaches `3`, query `0 3` is `-Infinity`. Query `3 0` can still be impossible.

## Cycle not on the route

A negative cycle in a separate component does not affect a finite query between two vertices in another component because one of the required reachability halves is missing.
