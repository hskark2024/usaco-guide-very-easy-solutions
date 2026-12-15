# 2014 - Postmen

- **USACO Guide ID:** `baltic-14-postmen`
- **Source:** Baltic Olympiad in Informatics 2014
- **Difficulty:** Easy on the live USACO Guide
- **Official problem:** [OJ.uz — Senior Postmen](https://oj.uz/problem/view/BOI14_postmen)
- **Solution:** [C++](../../solutions/baltic-14-postmen.cpp)

## Paraphrased problem

A connected, simple, undirected street network is guaranteed to admit a division into closed tours. Every street must belong to exactly one tour, and no tour may visit the same junction twice. Print any such collection of tours, listing a tour's starting junction only once.

## Visualization

First imagine sewing all streets into one long Euler circuit. That circuit may revisit junctions. While scanning it, keep only the current suffix whose junctions are distinct. The instant a junction repeats, the suffix between its two appearances is a simple cycle. Cut out that cycle, print it, and keep scanning from the shared junction.

```mermaid
flowchart TD
    A[Store every street with one shared edge ID] --> B[Build one Euler circuit with iterative Hierholzer]
    B --> C[Scan circuit while maintaining a distinct-vertex suffix]
    C --> D{Next junction already in suffix?}
    D -- no --> E[Append junction and remember its position]
    E --> C
    D -- yes --> F[Suffix from old position closes a simple cycle]
    F --> G[Print cycle without repeating its start]
    G --> H[Remove inner cycle vertices from active suffix]
    H --> C
```

For example, an Euler circuit shaped like `1-2-3-1-4-5-1` is cut when `1` repeats: first `1 2 3`, then `1 4 5`. Every original street remains in exactly one printed cycle.

## Approach

1. Store both directions of every street with a shared edge ID.
2. Defensively verify that all junction degrees are even.
3. Use iterative Hierholzer to obtain an Euler circuit containing all `m` streets.
4. Scan the circuit with a stack of currently distinct junctions and an array giving each junction's stack position.
5. When a junction repeats, print the stack suffix beginning at its earlier position; the new closing edge completes that cycle.
6. Clear the removed vertices' positions and shrink the stack back to the repeated junction.

### Complexity

- Time: `O(n + m)`
- Extra space: `O(n + m)`

## Why it is correct

The promised decomposition makes every junction degree even, and the graph is connected, so Hierholzer produces a circuit using every street exactly once. During the scan, the active stack contains no repeated junction. Therefore, when the next circuit junction equals one already at stack position `p`, the vertices from `p` through the stack end are all distinct, and the newly scanned edge returns the last one to the first. The printed line is consequently a simple closed tour. Removing that suffix assigns each of its circuit edges once and leaves the repeated junction available to join later edges. Repeating this cut partitions every Euler-circuit edge, hence every input street, into exactly one valid tour.

## Verification notes

- Parses every output line as one implicitly closed cycle.
- Checks that vertices inside each printed tour are distinct.
- Compares the multiset of printed undirected edges with the input streets.
- Covers two cycles sharing a junction, several nested circuit cuts, and randomized connected even-degree simple graphs.
- Exercises the maximum `n = m = 500000` with one large cycle and no recursive DFS.
