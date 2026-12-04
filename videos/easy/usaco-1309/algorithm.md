# Algorithm derivation

1. Give each problem a mask of reviewers who rated it hard.
2. A valid next mask must be a supermask of the current mask.
3. Group problems with equal masks.
4. Precompute ordered selections with `order[c] = 1 + c * order[c-1]`.
5. Let `dp[b]` count sequences ending with a nonempty block from bucket `b`.
6. Its prefix is empty or ends at one proper submask of `b`.
7. Use an incremental SOS table to sum those proper-submask states in `O(M)`.
8. Multiply by `order[count[b]] - 1` and sum all ending masks.
