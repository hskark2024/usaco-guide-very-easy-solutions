# Codeforces 691E — Xor-sequences

- Official problem: [Codeforces 691E — Xor-sequences](https://codeforces.com/contest/691/problem/E)
- USACO Guide ID: `cf-691E`
- Difficulty on the checked USACO Guide listing: Easy
- Listing evidence: [Matrix Exponentiation module at Guide commit `2c0b55f`](https://github.com/cpinitiative/usaco-guide/blob/2c0b55ffce28cf9be465370eca752426cdca59f7/content/5_Plat/Matrix_Expo.problems.json)
- Topics: matrix exponentiation, graph walks, popcount, XOR
- Solution: [`solutions/cf-691E.cpp`](../../solutions/cf-691E.cpp)

## Paraphrased summary

Choose a sequence of `k` input positions. Two consecutive chosen values are compatible when the number of set bits in their XOR is divisible by three. Count every valid ordered sequence modulo `1,000,000,007`; duplicate input values remain distinct choices.

## Visualization

Treat each input position as a graph state. A compatibility edge means one value may follow another. The first choice selects a starting state, and the remaining `k-1` choices follow graph edges.

```mermaid
flowchart LR
    A[input positions] --> X[XOR every ordered pair]
    X --> P[popcount divisible by 3?]
    P --> M[compatibility matrix M]
    K[length k] --> E[raise M to k minus 1]
    M --> E
    E --> S[sum every start/end entry]
```

## Approach

1. Create an `n × n` matrix `M` with `M[i][j]=1` exactly when `popcount(a[i] XOR a[j])` is a multiple of three.
2. Observe that `M^t[i][j]` counts compatible walks of `t` transitions from position `i` to position `j`.
3. Compute `M^(k-1)` by binary exponentiation.
4. Sum every matrix entry because both the starting and ending positions may be arbitrary.

## Why it is correct

Every input position is a separate state, so duplicate values are counted separately. A valid length-`k` sequence chooses a start and then makes exactly `k-1` compatible transitions. Matrix multiplication joins compatible walk prefixes and suffixes at their unique middle state, so induction shows that `M^(k-1)[i][j]` counts exactly the valid sequences starting at `i` and ending at `j`. Summing all entries counts every valid sequence once.

## Complexity

- Time: `O(n^3 log k)`.
- Memory: `O(n^2)`.

## Verification notes

The official examples return `13` and `5`. Independent brute-force dynamic programming checks random small inputs, including duplicates, `k=1`, zero values, disconnected compatibility graphs, and the maximum exponent.
