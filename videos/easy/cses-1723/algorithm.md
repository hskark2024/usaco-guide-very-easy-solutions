# Algorithm derivation

1. Let `A[u][v]` count one-edge choices from `u` to `v`.
2. Ordinary matrix multiplication joins walk blocks at a middle node.
3. Thus `A^k[u][v]` counts all exact-`k`-edge walks.
4. Initialize the accumulated power with the identity matrix.
5. Read `k` in binary, multiplying on set bits.
6. Square the base and halve the exponent each round.
7. Reduce all counts modulo `1,000,000,007`.
8. Output row `1`, column `n`.
