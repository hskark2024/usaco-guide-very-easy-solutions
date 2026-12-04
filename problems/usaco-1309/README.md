# USACO 2023 February Platinum — Problem Setting

- Official problem: [USACO — Problem Setting](https://usaco.org/index.php?page=viewproblem2&cpid=1309)
- Official analysis: [Benjamin Qi's solution](https://usaco.org/current/data/sol_prob2_platinum_feb23.html)
- USACO Guide ID: `usaco-1309`
- Difficulty on the checked USACO Guide listing: Easy
- Listing evidence: [SOS DP module at Guide commit `2c0b55f`](https://github.com/cpinitiative/usaco-guide/blob/2c0b55ffce28cf9be465370eca752426cdca59f7/content/5_Plat/DP_SOS.problems.json)
- Topics: bitmask DP, SOS DP, combinatorics
- Solution: [`solutions/usaco-1309.cpp`](../../solutions/usaco-1309.cpp)

## Paraphrased summary

Each of at most 20 reviewers marks every problem easy or hard. Count the nonempty ordered selections in which no reviewer sees a later problem as easy after seeing an earlier problem as hard.

## Visualization

Represent a problem by the set of reviewers calling it hard. Along a valid sequence those sets can only grow. Equal masks form one bucket, and any ordered nonempty selection from a bucket can be appended after a sequence ending at a proper submask.

```mermaid
flowchart LR
    R[reviewer ratings] --> M[hard-reviewer mask]
    M --> G[group equal masks]
    P[ways ending at proper submasks] --> D[DP for current mask]
    G --> O[ordered nonempty selections]
    O --> D
    D --> S[incremental SOS table]
    S --> P
```

## Approach

1. Build the hard-reviewer mask of every problem and count problems in each mask bucket.
2. Precompute `order[c] = 1 + c * order[c-1]`, the number of ordered selections of a possibly empty subset of `c` distinct items.
3. Process masks in increasing order. Let `dp[b]` count valid sequences whose last mask is `b`.
4. Sum `1 + dp[s]` over all proper submasks `s` of `b`, then multiply by `order[count[b]] - 1` to choose a nonempty ordered block from bucket `b`.
5. Maintain the required proper-submask sum with the official incremental SOS table, taking `O(M)` per mask instead of enumerating all submasks.
6. Sum every `dp[b]` modulo `1,000,000,007`.

## Why it is correct

For consecutive problems with hard masks `a` then `b`, validity for every reviewer is exactly `a` being a subset of `b`. Thus masks in a valid sequence never decrease. Every sequence ending at mask `b` has a unique final nonempty block consisting of problems whose mask is `b`; before that block is either nothing or a valid sequence ending at one proper submask. The recurrence counts each possible prefix and each ordered selection of distinct problems from the final bucket once. The incremental SOS table partitions proper submasks by their highest cleared bit, so it computes exactly the same recurrence efficiently.

## Complexity

- Time: `O(NM + M * 2^M)`
- Memory: `O(M * 2^M + N)`

## Verification notes

Both official samples are covered. Random tiny instances are compared with exhaustive enumeration of every ordered subset of problem identities. A case with `N=100,000` and `M=20` checks the full input and state-space bounds against the independently computed ordered-selection recurrence.
