# Test-case walkthroughs

## Official first move

`AYBABTU`, cut `[3,5]`: before is `AY`, block is `BAB`, and after is `TU`. Reassemble as `AY + TU + BAB = AYTUBAB`.

## Whole string

Cut `[1,n]`. Both outside pieces are empty, so appending the cut block recreates the original string.

## Prefix

For `ABCDE`, cut `[1,2]`. The outside string is `CDE`; append `AB` to get `CDEAB`.

## Single character

For `ABCDE`, cut `[3,3]`. Remove `C` and append it, producing `ABDEC`.
