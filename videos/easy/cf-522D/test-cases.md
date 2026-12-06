# Test-case walkthroughs

## Official example

For `1 1 2 3 2`, query `[1,5]` sees gaps 1 and 2, so it answers 1. Query `[2,4]` has no equal pair and answers -1. Query `[3,5]` contains the two values 2 and answers 2.

## Three occurrences

For `7 7 7`, records are gap 1 at positions 1 and 2. Any range containing at least two adjacent positions answers 1.

## Pair outside the left boundary

If equal values occur at positions 1 and 4, query `[2,4]` must ignore them because the stored earlier endpoint 1 lies outside the queried coordinate range.
