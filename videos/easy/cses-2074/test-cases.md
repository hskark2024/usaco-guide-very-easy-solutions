# Test-case walkthroughs

## Official example

In `[2,1,3,4,5,3,4,4]`, positions `2..4` sum to `8`. Reverse `3..6` to obtain `[2,1,3,5,4,3,4,4]`; positions `2..4` now sum to `9`.

## One value

For `[7]`, both reversing `[1,1]` and querying `[1,1]` are valid; the answer is `7`.

## Full range

Reverse `[1,n]`, then query `[1,n]`. The order changes, but the total sum does not.

## 64-bit total

Two hundred thousand values of one billion sum to `200000000000000`, requiring `long long`.
