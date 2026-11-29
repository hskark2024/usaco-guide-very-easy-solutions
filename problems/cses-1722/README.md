# CSES — Fibonacci Numbers

- Official problem: [CSES 1722 — Fibonacci Numbers](https://cses.fi/problemset/task/1722/)
- USACO Guide ID: `cses-1722`
- Difficulty on the checked USACO Guide listing: Easy
- Listing evidence: [Matrix Exponentiation module at Guide commit `c8e1d83`](https://github.com/cpinitiative/usaco-guide/blob/c8e1d834d2aed8da882c87f5e60e6207c583e6a5/content/5_Plat/Matrix_Expo.problems.json)
- Topics: Fibonacci numbers, matrix exponentiation, binary exponentiation
- Solution: [`solutions/cses-1722.cpp`](../../solutions/cses-1722.cpp)

## Paraphrased summary

Given an index as large as `10^18`, compute the Fibonacci number at that index modulo `1,000,000,007`.

## Visualization

One matrix advances the pair of consecutive Fibonacci numbers by one step, while binary exponentiation groups enormous numbers of steps into powers of two.

```mermaid
flowchart LR
    N[read n] --> I[result equals identity]
    I --> B{bits remain?}
    B -->|set bit| M[multiply result by base]
    B -->|every bit| S[square base]
    M --> S
    S --> H[halve exponent]
    H --> B
    B -->|done| F[output matrix entry F n]
```

## Approach

1. Use the transition matrix `[[1,1],[1,0]]`.
2. Its multiplication maps `[F(i), F(i-1)]` to `[F(i+1), F(i)]`.
3. Raise the matrix to power `n` with binary exponentiation.
4. Multiply all matrix entries modulo `1,000,000,007`.
5. Read `F(n)` from row zero, column one of the resulting matrix.

## Why it is correct

The transition matrix performs exactly one Fibonacci recurrence step. Repeated multiplication therefore makes its `n`th power represent `n` steps; by induction, entry `(0,1)` equals `F(n)`. Binary exponentiation preserves the same total power while expressing `n` as a sum of powers of two. The identity initialization also makes `n=0` return zero correctly.

## Complexity

- Time: `O(log n)`.
- Memory: `O(1)`.

## Verification notes

The official example `n=10` returns `55`. Tests compare boundary and random 64-bit indices with an independent fast-doubling implementation, including `n=0`, `n=1`, and `n=10^18`.
