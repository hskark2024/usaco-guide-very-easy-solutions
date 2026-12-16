# Planets and Kingdoms

- **USACO Guide ID:** `cses-1683`
- **Source:** CSES
- **Difficulty:** Easy on the live USACO Guide
- **Official problem:** [CSES 1683](https://cses.fi/problemset/task/1683)
- **Solution:** [C++](../../solutions/cses-1683.cpp)

## Paraphrased problem

Partition the planets of a directed travel network into kingdoms. Two planets belong to the same kingdom exactly when each can reach the other. Print the number of kingdoms and one valid kingdom label for every planet.

## Visualization

Think of every mutually reachable cluster as a solid island. Kosaraju's first pass decides which islands must be opened first; its second pass floods each island in the reversed graph without crossing into a new one.

```mermaid
flowchart LR
    A[DFS original graph] --> B[Record each finishing time]
    B --> C[Read order backward]
    C --> D[DFS reversed graph]
    D --> E[Assign one kingdom label]
    E --> F{Unassigned planet remains?}
    F -- yes --> D
    F -- no --> G[Print labels]
```

## Approach

1. Store the graph and its reverse.
2. Run iterative DFS on the original graph and append a vertex after all of its outgoing edges are processed.
3. Visit vertices in decreasing finish time.
4. From every unassigned vertex, flood the reversed graph and give all reached vertices one new kingdom ID.
5. Print the component count and IDs.

### Complexity

- Time: `O(N + M)`
- Extra space: `O(N + M)`

## Why it is correct

Inside one strongly connected component, every vertex reaches every other, so reversing all edges preserves that mutual reachability. In decreasing finish order, the first unassigned vertex belongs to a component from which the reverse search cannot enter any still-unassigned different component. Therefore one reverse flood fills exactly its SCC. Repeating assigns every planet once, and two planets receive the same label exactly when they are mutually reachable.

## Verification notes

- Labels are checked against an independent all-pairs reachability partition on random small graphs.
- Covers isolated planets, one large cycle, chains, self-loops, and disconnected directed pieces.
- A maximum-size cycle checks linear performance and iterative stack safety.
