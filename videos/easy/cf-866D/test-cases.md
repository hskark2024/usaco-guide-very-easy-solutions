# Test-case walkthroughs

## Official sample one

For `10 5 4 7 9 12 6 2 10`, buy at `5` and `4`, sell at `9` and `12`, then buy at `2` and sell at `10`. Profit is `20`.

## Official sample two

The longer twenty-day sample produces `41`, exercising several overlapping provisional transactions.

## Falling market

For `9 7 4 1`, every price pairs with itself, so every added difference is zero.

## Undo transition

For `2 5 9`, earning `3` at price `5` and then using the stored `5` at price `9` adds `4`. The total `7` equals selling the original buy at `9`.

## Multiple shares

For `5 4 7 9`, two low candidates can be matched with the two later high days while respecting one action per day.
