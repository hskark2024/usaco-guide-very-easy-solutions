# Increasing Array II

- **USACO Guide ID:** `cses-2132`
- **Source:** CSES
- **Difficulty:** Easy on the live USACO Guide
- **Official problem:** [CSES — Increasing Array II](https://cses.fi/problemset/task/2132)
- **Solution:** [C++](../../solutions/cses-2132.cpp)

## Paraphrased problem

Replace every array value by any integer so that the resulting sequence is nondecreasing. Raising or lowering a value by one costs one move. Find the minimum total cost.

## Visualization

Picture the values as dots from left to right. A descent, such as `8` followed by `5`, cannot remain. The cheapest global repair may lower part of the earlier high block, raise part of the later low block, or do both. A max-heap records the important heights where the convex prefix cost changes slope. When the next value is below the largest recorded height, we slide that rightmost breakpoint down and pay exactly the distance moved.

```mermaid
flowchart LR
    A[Read next value x] --> B[Insert breakpoint x]
    B --> C{largest breakpoint > x?}
    C -- no --> D[Prefix already compatible]
    C -- yes --> E[Pay largest - x]
    E --> F[Replace largest by x]
    F --> D
```

For the sample `3, 8, 5, 6, 5`, the two descending pressures move heap breakpoints and add costs `3` and `1`, giving `4`.

## Approach

Process the array from left to right and maintain a max-heap of slope-change positions for the best prefix cost.

1. Insert the current value `x`.
2. If the largest heap value `p` is greater than `x`, add `p-x` to the answer, remove `p`, and insert another `x`.
3. Continue to the next value.

The two appearances of `x` during a repair have different jobs: one replaces the violating old breakpoint, while the other is the breakpoint contributed by the new absolute-value term.

### Complexity

- Time: `O(n log n)`
- Extra space: `O(n)`

## Why it is correct

Let the prefix DP be the minimum adjustment cost when the last chosen value is bounded by a variable `t`. It is a convex, piecewise-linear function. Its changes of slope can be represented by a multiset of breakpoints.

Adding the next cost `|t-x|` creates a breakpoint at `x`. Enforcing that the adjusted sequence is nondecreasing takes a prefix minimum of the previous DP; in the breakpoint representation, the only possible conflict is that the largest old breakpoint lies above `x`. If it does, moving that breakpoint from `p` to `x` increases the minimum by exactly `p-x`. All other breakpoints keep their order. Therefore each heap update represents the exact DP transition, and the accumulated increase is the minimum cost after the full array.

## Verification notes

- Checks the official sample (`4`).
- Compares hundreds of small random arrays with an independent dynamic program over all original-value candidates.
- Covers one element, already nondecreasing input, all-equal input, sharp descents, duplicates, and 64-bit costs.
- Runs a maximum-size `n=200,000` descending case.
