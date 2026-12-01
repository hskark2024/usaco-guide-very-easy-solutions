# Algorithm derivation

1. Use state `[a(t), a(t-1), ..., a(t-k+1)]`.
2. Put coefficients `c1...ck` in the transition's top row.
3. Put ones at cells `(i,i-1)` to shift older terms.
4. Start from `[b(k), b(k-1), ..., b(1)]`.
5. Compute the transition to power `n-k` by binary exponentiation.
6. Dot row zero with the starting state.
7. Reduce every operation modulo `1,000,000,000`.
8. Return `b(n)` directly when `n <= k`.
