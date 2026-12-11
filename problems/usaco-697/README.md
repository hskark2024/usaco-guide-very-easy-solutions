# USACO 2017 January Platinum — Building a Tall Barn

- Official problem: [USACO — Building a Tall Barn](https://usaco.org/index.php?page=viewproblem2&cpid=697)
- USACO Guide ID: `usaco-697`
- Difficulty on the checked USACO Guide listing: Easy
- Listing evidence: [Lagrangian Relaxation module at Guide commit `fb45a391`](https://github.com/cpinitiative/usaco-guide/blob/fb45a391afa7f3fc94a4e760c4c92e342fa228ee/content/6_Advanced/Lagrange.problems.json)
- Topics: greedy marginal gains, Lagrangian relaxation, binary search, convex optimization
- Solution: [`solutions/usaco-697.cpp`](../../solutions/usaco-697.cpp)

## Paraphrased summary

Distribute `K` workers among `N` sequential floor-building jobs, giving every floor at least one worker. A floor with work amount `a_i` and `c_i` workers takes `a_i/c_i` time. Minimize the sum of all floor times and round the result to the nearest integer.

## Visualization

Giving a floor one more worker has a diminishing benefit. If it currently has `j` workers, that extra worker saves `a_i/(j(j+1))` time. The optimum takes the `K-N` largest savings across all floors.

```mermaid
flowchart TD
    A[give every floor one cow] --> B[K minus N extra cows]
    B --> C[guess saving threshold lambda]
    C --> D[for each floor count savings at least lambda]
    D --> E{enough extra positions?}
    E -->|yes| F[raise threshold]
    E -->|no| G[lower threshold]
    F --> C
    G --> C
    C --> H[compute time and threshold correction]
    H --> I[round nearest integer]
```

With work amounts `10` and `4`, the first few savings are `5, 5/3, ...` and `2, 2/3, ...`. Choosing three extra-worker savings gives a `3+2` allocation and time `10/3 + 4/2`, which rounds to `5`.

## Approach

1. Give one required worker to every floor; `K-N` workers remain.
2. Observe that the `j`th extra worker on floor `i` saves `a_i/(j(j+1))`, and these savings decrease with `j`.
3. Binary-search a real threshold `lambda` for the `K-N`th largest saving.
4. For each floor, solve `j(j+1) <= a_i/lambda` with the quadratic formula to count its qualifying extras in `O(1)`.
5. At the converged threshold, compute the time for its implied allocation.
6. Apply the Lagrangian correction from that implied cow count to exactly `K`, then round once at the end.

## Why it is correct

The time reduction from each successive worker on one floor decreases, so a valid allocation corresponds to taking a prefix of that floor's saving sequence. If an allocation omitted a larger available saving but took a smaller one, swapping them would reduce total time. Therefore an optimal allocation takes the globally largest `K-N` savings.

For a fixed threshold, the quadratic count includes a prefix of savings down to that threshold on every floor. Binary search locates the boundary between selected and unselected savings. The explicit floor times represent the allocation implied by that boundary, and the threshold correction moves from its cow count to exactly `K`; equal boundary savings make either tie direction equivalent. Hence the computed real value is the optimal time, and the required final rounding produces the requested integer.

## Complexity

- Time: `O(N * I)`, where `I=200` fixed binary-search iterations
- Extra memory: `O(N)`

## Verification notes

The official sample is included. Small random instances are checked against exhaustive worker allocations using exact rational arithmetic. Tests cover `K=N`, one floor, tied marginal savings, very uneven work, `N=100,000`, `K=10^12`, and values up to `10^12`.
