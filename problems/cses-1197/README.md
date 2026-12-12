# Cycle Finding

- **USACO Guide ID:** `cses-1197`
- **Source:** CSES
- **Difficulty:** Easy on the live USACO Guide
- **Official problem:** [CSES — Cycle Finding](https://cses.fi/problemset/task/1197)
- **Solution:** [C++](../../solutions/cses-1197.cpp)

## Paraphrased problem

Given a directed weighted graph, decide whether any negative-total cycle exists, even inside a disconnected component. If one exists, print its vertices in directed order; otherwise print `NO`.

## Visualization

Imagine a zero-cost super-source with an edge to every real vertex. We do not need to build it: initializing every distance to zero has the same effect. A relaxation on pass `n` proves that an improving predecessor chain is longer than a simple path. Walk backward `n` times to discard any tail and land inside the repeated cycle.

```mermaid
flowchart TD
    A[All distances start at 0] --> B[Relax all edges n times]
    B --> C{Update on pass n?}
    C -- no --> D[Print NO]
    C -- yes --> E[Follow parent n steps]
    E --> F[Now inside a negative cycle]
    F --> G[Follow parents until start repeats]
    G --> H[Reverse and print]
```

## Approach

1. Initialize every distance to zero so every component acts reachable.
2. Run exactly `n` full Bellman-Ford passes while recording the parent of each relaxed vertex and the final updated vertex.
3. If pass `n` makes no update, print `NO`.
4. Otherwise follow the recorded vertex's parent pointer `n` times. The result is guaranteed to lie on a negative cycle.
5. Follow parents until that vertex repeats, include it at both ends, reverse the list, and print it.

### Complexity

- Time: `O(nm)`
- Extra space: `O(n + m)`

## Why it is correct

The zero initialization is equivalent to a super-source reaching all vertices, so no component is ignored. If the graph has no negative cycle, every shortest path from that conceptual source has a simple representative of at most `n-1` real edges. Therefore pass `n` cannot improve anything.

If pass `n` does improve a vertex, its chain of improving parents contains at least `n` edges among `n` vertices, so some vertex repeats. The repeated part must have negative total weight; otherwise removing it would not produce a strict improvement. Moving backward `n` parents passes any non-cyclic tail and enters that repeated part. Continuing until the start repeats collects exactly a closed negative cycle. Reversing is necessary because parents point against the direction in which graph edges travel.

## Verification notes

- Checks graphs with no cycle, a negative self-loop, and a disconnected negative component.
- Randomly compares existence against an independent all-pairs reachability/weight oracle.
- Validates every printed edge, closed endpoints, and negative total weight rather than expecting one fixed valid cycle.
- Exercises `n=2500`, `m=5000`, and weights near `10^9` to confirm 64-bit arithmetic.
