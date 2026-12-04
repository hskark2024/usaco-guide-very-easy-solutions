# Test-case walkthroughs

## Official sample, `x=2`

The values are `3, 7, 2, 9, 2`. Two values are submasks of `2`, four contain bit `2`, and four share at least one bit with `2`, giving `2 4 4`.

## Duplicate values

If every value is `5`, all three answers are `n` for every row. Frequency tables must keep duplicates.

## Complement boundary

For `x = 2^20 - 1`, the complement is zero. Since inputs are positive, the disjoint count is zero and the third answer is `n`.
