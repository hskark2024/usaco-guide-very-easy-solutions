# Algorithm derivation

1. Use one state for each input position, not each distinct value.
2. Set `M[i][j]=1` when `popcount(a[i] XOR a[j]) % 3 == 0`.
3. A length-`k` sequence is a walk of `k-1` transitions.
4. Ordinary matrix multiplication joins walks through every middle state.
5. Raise `M` to `k-1` by binary exponentiation modulo `1e9+7`.
6. Sum all entries because both endpoints are unrestricted.
