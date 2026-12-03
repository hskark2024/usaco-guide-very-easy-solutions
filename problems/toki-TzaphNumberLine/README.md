# TOKI TROC #15 — Tzaph and Number Line

- Official problem: [TOKI TROC #15 E — Tzaph and Number Line](https://tlx.toki.id/contests/troc-15-div-1/problems/E)
- USACO Guide ID: `toki-TzaphNumberLine`
- Difficulty on the checked USACO Guide listing: Easy
- Listing evidence: [Bitsets module at Guide commit `2c0b55f`](https://github.com/cpinitiative/usaco-guide/blob/2c0b55ffce28cf9be465370eca752426cdca59f7/content/5_Plat/Bitsets.problems.json)
- Topics: bitset reachability, reconstruction, constructive algorithms, square numbers
- Solution: [`solutions/toki-TzaphNumberLine.cpp`](../../solutions/toki-TzaphNumberLine.cpp)

## Paraphrased summary

Start at zero on a bounded number line. Move distance `1`, then `3`, then `5`, and so on, choosing left or right each time. End every move inside positions `1..N`, and print any move string that first reaches target `M`, or report that no such string exists.

## Visualization

Small targets use layers of reachable positions. Large targets first climb to a nearby same-parity square, then use `LR` pairs that each add exactly two.

```mermaid
flowchart TD
    Q{M at most 1000?}
    Q -->|yes| D[bitset DP by step]
    D --> S[shift left and right by 2s-1]
    S --> B[backtrack through saved layers]
    Q -->|no| X[largest x squared <= M with same parity]
    X --> R[x right moves reach x squared]
    R --> P[repeat LR; net movement +2]
```

For `N=14, M=11`, three right moves reach `1+3+5=9`. Then `L` by `7` and `R` by `9` move `9 -> 2 -> 11`, producing `RRRLR`.

## Approach

1. If `M <= 1000`, cap a larger `N` at `1001` using the official existence lemma.
2. Store the positions reachable after each step in a bitset. The next layer is `(current << distance) | (current >> distance)`, masked to `1..N`.
3. When `M` first appears, backtrack through saved layers to recover `L` and `R`.
4. If `M > 1000`, choose the largest `x` with `x^2 <= M` and matching parity.
5. Output `x` right moves to reach `x^2`, then `(M-x^2)/2` copies of `LR`.

## Why it is correct

In the small case, the bitset invariant says layer `s` contains exactly the legal positions after `s` moves. Shifting by the required odd distance generates exactly the two possible next positions, and masking removes precisely the illegal endpoints. Backtracking follows a set predecessor at every layer, so the recovered string is legal and reaches `M`; an empty search proves no legal sequence exists within the exact small state space.

In the large case, the first `x` odd distances sum to `x^2`. Every following `LR` pair changes position by `-(2s-1)+(2s+1)=2`, so the requested number of pairs ends exactly at `M`. The same-parity square makes the pair count integral, and the official bound proof guarantees every intermediate point remains inside `1..M`, hence inside `1..N`.

## Complexity

- Small case: `O(min(N,1001)^2/word_size)` time and bits.
- Large case: `O(sqrt(M))` output time and `O(1)` auxiliary space besides the answer.

## Verification notes

The samples return `YES` with a valid path for `(14,11)` and `NO` for `(14,5)`. Exhaustive small bounds are compared with a literal set DP, every emitted move string is simulated, and `N=M=1,000,000` checks the constructive boundary.
