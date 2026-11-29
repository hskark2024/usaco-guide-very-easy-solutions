# Test-case walkthroughs

## Official example

For `n=10`, binary `1010` selects matrix powers two and eight. Their product is `M^10`, whose row-zero, column-one entry is `55`.

## Index zero

The exponent has no set bits. The result remains the identity matrix, and cell `[0][1]` is zero.

## Maximum index

For `n=10^18`, the algorithm still needs only about sixty loop iterations. An independent fast-doubling recurrence checks the modular result.
