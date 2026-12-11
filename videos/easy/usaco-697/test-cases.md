# Test-case walkthroughs

## Official sample

For work `[10,4]` and `K=5`, allocate three cows to the first floor and two to the second. The time is `10/3 + 4/2 = 5.333...`, which rounds to `5`.

## No extra cows

For work `[7,3,10]` and `K=3`, every floor gets one cow, so total time is `20`.

## One floor

For `a_1=10^12` and `K=10^12`, the exact time is `1`, testing the largest worker count.

## Equal boundary savings

For work `[6,6]` and one extra cow, either floor may receive it. Both allocations have the same total, so the threshold correction must handle the tie.

## Uneven work

For work `[100,1]`, early extra cows belong to the first floor because its marginal savings are much larger.
