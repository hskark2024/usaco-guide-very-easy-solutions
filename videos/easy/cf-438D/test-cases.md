# Test-case walkthroughs

## Mixed sample-style sequence

Start with `1 2 3 4 5`. The full sum is 15. Modulo the first three values by 2 to get `1 0 1 4 5`, whose sum is 11. Set position 3 to 10, and the sum becomes 20.

## No-op update

If an interval maximum is 7 and the operation uses modulus 10, every value stays unchanged and the whole node is skipped.

## Modulus one

Every touched value becomes zero. All later modulus-one updates are pruned at the root because its maximum is zero.
