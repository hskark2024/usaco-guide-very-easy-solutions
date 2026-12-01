# Test-case walkthroughs

## Official example

The directed cycles allow exactly two different eight-edge walks from node `1` to node `3`, so the answer is `2`.

## Unreachable length

If a path exists using two edges but `k=1`, the powered matrix's target cell remains zero.

## Cycle

A cycle can be revisited many times. Matrix powers count those walks naturally because vertices do not need to be distinct.
