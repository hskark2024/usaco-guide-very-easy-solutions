# Algorithm derivation

1. Store consecutive Fibonacci values as a two-number column vector.
2. Matrix `M=[[1,1],[1,0]]` advances that vector by one index.
3. Therefore `M^n` contains `F(n)` at row zero, column one.
4. Start the accumulated answer at the identity matrix.
5. Read the exponent's bits from right to left.
6. Multiply the answer by the current base when a bit is set.
7. Square the base and halve the exponent every iteration.
8. Perform every addition and multiplication modulo `1,000,000,007`.
