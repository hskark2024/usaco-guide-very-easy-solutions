# Algorithm derivation

1. Store cheapest one-edge costs in matrix `A`.
2. Represent a missing walk by infinity.
3. Multiply with `C[u][v] = min_x(A[u][x] + B[x][v])`.
4. This joins exact-length path blocks through every middle vertex.
5. Use zero diagonal and infinity elsewhere as the identity.
6. Raise `A` to power `k` with binary exponentiation.
7. Skip additions involving infinity.
8. Output cell `(1,n)`, or `-1` if infinite.
