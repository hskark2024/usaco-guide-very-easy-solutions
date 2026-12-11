# Test-case walkthroughs

## Official sample

For `3 8 5 6 5`, reading the first `5` moves breakpoint `8` down and costs `3`. Reading the last `5` moves breakpoint `6` down and costs `1`. Total: `4`.

## Already sorted

For `1 2 2 9`, no heap maximum ever exceeds the current value, so the answer is `0`.

## Small descent

For `4 1`, the algorithm pays `3`. Either `[1,1]`, `[2,2]`, `[3,3]`, or `[4,4]` has that same optimal cost.

## Duplicates

For `5 5 2 2`, repeated breakpoints are valid and the heap handles them independently.

## Large cost

A long descending array near `10^9` verifies that the answer uses `long long`.
