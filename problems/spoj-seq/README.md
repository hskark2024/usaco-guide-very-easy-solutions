# SPOJ — Recursive Sequence

- Official problem: [SPOJ SEQ — Recursive Sequence](https://www.spoj.com/problems/SEQ/)
- USACO Guide ID: `spoj-seq`
- Difficulty on the checked USACO Guide listing: Easy
- Listing evidence: [Matrix Exponentiation module at Guide commit `2c0b55f`](https://github.com/cpinitiative/usaco-guide/blob/2c0b55ffce28cf9be465370eca752426cdca59f7/content/5_Plat/Matrix_Expo.problems.json)
- Topics: linear recurrences, companion matrices, matrix exponentiation
- Solution: [`solutions/spoj-seq.cpp`](../../solutions/spoj-seq.cpp)

## Paraphrased summary

Each test supplies the first `k` terms of a sequence and `k` coefficients. Later terms are weighted sums of the preceding `k` terms. Find a requested term, whose index can reach `10^9`, modulo `10^9`.

## Visualization

Keep a window of the newest `k` terms. One companion-matrix multiplication computes the next term in the top slot and shifts every older term down one slot.

```mermaid
flowchart LR
    B[first k terms] --> S[state b k through b 1]
    C[recurrence coefficients] --> M[companion matrix]
    M --> P[raise to n minus k]
    S --> A[multiply top row by state]
    P --> A
    A --> N[a n modulo 10 to the 9]
```

## Approach

1. Return the supplied term immediately when `n <= k`.
2. Form a state vector `[a(t), a(t-1), ..., a(t-k+1)]`.
3. Put the recurrence coefficients in the first row of a `k × k` matrix.
4. Put ones directly below the main diagonal so older terms shift down.
5. Raise this matrix to `n-k` with binary exponentiation.
6. Dot the result's first row with `[b(k), ..., b(1)]`.

## Why it is correct

The companion matrix's first row evaluates exactly the given recurrence, and its remaining rows copy each current state value into the next older position. Thus one multiplication advances the sequence by one index. By induction, the matrix to power `n-k` advances the known state at index `k` to index `n`, whose first component is `a(n)`. Binary exponentiation changes only how that same power is grouped.

## Complexity

- Time: `O(k^3 log n)` per test case.
- Memory: `O(k^2)`.

## Verification notes

The official three-case example returns `8`, `714`, and `257599514`. Tests compare hundreds of small random recurrences with direct generation, cover `k=1`, requested initial terms, zero coefficients, and a maximum-index performance case.
