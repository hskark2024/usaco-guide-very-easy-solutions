# Algorithm derivation

1. Build increasing prefix totals `P[i]`.
2. Write the partition DP over the final cut `j`.
3. Expand `A(P[i]-P[j])^2 + B(P[i]-P[j]) + C`.
4. Keep `A*P[i]^2+B*P[i]+C` outside the maximum.
5. Make state `j` a line with slope `-2*A*P[j]` and intercept `dp[j]+A*P[j]^2-B*P[j]`.
6. Query at `P[i]`, add the outside terms, and insert state `i`.
7. Positive sizes and negative `A` make slopes and queries increase, allowing a deque hull.
