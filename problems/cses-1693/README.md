# Teleporters Path

- **USACO Guide ID:** `cses-1693`
- **Source:** CSES
- **Difficulty:** Easy on the live USACO Guide
- **Official problem:** [CSES — Teleporters Path](https://cses.fi/problemset/task/1693)
- **Solution:** [C++](../../solutions/cses-1693.cpp)

## Paraphrased problem

Given directed teleporters between levels, find a route from level `1` to level `n` that uses every teleporter exactly once. If no such route exists, print `IMPOSSIBLE`.

## Visualization

Every intermediate level must pair each arrival with a departure, so its in-degree equals its out-degree. The start has one extra outgoing edge, and the finish has one extra incoming edge. Hierholzer then builds the directed Euler path, while a final length check catches disconnected teleporters.

```mermaid
flowchart TD
    A[Count in-degree and out-degree] --> B{Start +1 out, finish +1 in, others equal?}
    B -- no --> X[IMPOSSIBLE]
    B -- yes --> C[Start Hierholzer stack at level 1]
    C --> D{Outgoing edge remains?}
    D -- yes --> E[Consume it and push destination]
    E --> D
    D -- no --> F[Append level while backtracking]
    F --> G{All m edges used and endpoints 1,n?}
    G -- no --> X
    G -- yes --> H[Reverse and print path]
```

## Approach

1. Store all outgoing destinations and count each vertex's in- and out-degrees.
2. Require `out(1)=in(1)+1`, `in(n)=out(n)+1`, and equal degrees everywhere else.
3. Run iterative directed Hierholzer from level `1`, using one adjacency pointer per vertex.
4. Reverse the backtracking order.
5. Accept only a path of `m+1` vertices that starts at `1` and ends at `n`.

### Complexity

- Time: `O(n+m)`
- Extra space: `O(n+m)`

## Why it is correct

The degree equations are necessary: intermediate arrivals and departures pair, while the required endpoints create exactly one unmatched departure and arrival. During Hierholzer, a middle vertex cannot run out of outgoing edges immediately after an unused incoming edge unless its balanced edges have already been incorporated into a finished suffix. Backtracking therefore joins directed cycles into an Euler trail from `1` to `n`. Each adjacency entry is consumed once, and the `m+1` length check proves no disconnected teleporter was missed. Thus the algorithm prints exactly a valid winning route, or correctly reports impossibility.

## Verification notes

- Uses brute-force edge-order search as the existence oracle on small random directed graphs.
- Validates start, finish, length, and the exact directed-edge multiset of every printed route.
- Covers balanced but disconnected teleporters and wrong endpoint degrees.
- Exercises maximum `n=100000`, `m=200000` with a long path plus balanced detours.
