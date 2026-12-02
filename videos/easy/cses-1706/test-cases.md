# Test-case walkthroughs

## Official example

Four linked children form a component of size four, and the remaining child has size one. Reachable positive totals are one, four, and five, so the string is `10011`.

## No wishes

Every child is a singleton. Every total from one through `n` is possible.

## One connected component

Only totals zero and `n` are possible, so the printed string contains a single one at the end.
