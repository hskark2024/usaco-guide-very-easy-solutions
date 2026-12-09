# Test-case walkthroughs

## Official example

`AYBABTU`, reverse `[3,4]`, becomes `AYABBTU`. Reversing `[4,7]` then changes `BBTU` to `UTBB`, giving `AYAUTBB`.

## One character

Reversing `[3,3]` in `ABCDE` keeps `ABCDE`; the isolated treap has one node.

## Whole string

Reversing `[1,5]` in `ABCDE` produces `EDCBA`; both outside treap pieces are empty.

## Nested reversals

Reverse all of `ABCDEF` to get `FEDCBA`, then reverse positions `2..5` to get `FBCDEA`.
