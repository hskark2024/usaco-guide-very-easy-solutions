# Algorithm derivation

1. Let `W[i]` be the total tree weight through position `i`.
2. Let `D[i]` be the downhill distance from the first tree to tree `i`.
3. Compute the no-new-sawmill cost `T = sum(W[i]*d[i])`.
4. For sawmills `a<b`, write the savings as `W[a](D[b]-D[a]) + W[b](D[n+1]-D[b])`.
5. For fixed `b`, express the `a` term as a line evaluated at `D[b]`.
6. Negate minimum lines into maximum lines with slope `W[a]` and intercept `-(T+W[a]D[a])`.
7. Query each `b`, restore its remaining terms, and keep the smallest cost.
8. Insert `b` only after querying, enforcing `a<b`.
