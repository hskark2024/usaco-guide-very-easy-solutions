# Algorithm derivation

1. Sort rectangles by increasing `x`; non-containment makes `y` decrease.
2. Define `dp[i]` as the best chain profit ending at rectangle `i`.
3. Derive `dp[i] = x[i]y[i]-a[i] + max(0, dp[j]-x[j]y[i])`.
4. Turn state `j` into `line_j(t)=x[j]t+dp[j]` and query at `t=-y[i]`.
5. Insert the initial zero line for starting a new chain.
6. Maintain increasing slopes in a deque, removing a middle line if its winning interval is empty.
7. Because `-y[i]` increases, pop a front line once the next line is at least as good.
8. Track the maximum `dp[i]`.
