# Mail Delivery

- **USACO Guide ID:** `cses-1691`
- **Source:** CSES
- **Difficulty:** Easy on the live USACO Guide
- **Official problem:** [CSES — Mail Delivery](https://cses.fi/problemset/task/1691)
- **Solution:** [C++](../../solutions/cses-1691.cpp)

## Paraphrased problem

An undirected city graph has its post office at crossing `1`. Print a closed route that starts at `1`, traverses each street exactly once, and returns to `1`, or report that no such route exists.

## Visualization

Whenever a closed route enters a crossing, it must leave along another unused street. That pairs incident streets, forcing every degree to be even. Hierholzer follows unused streets until stuck, then records the finished suffix while backtracking. If all streets belong to the post office's component, those suffixes join into one Euler circuit.

```mermaid
flowchart TD
    A[Read undirected streets with edge IDs] --> B{Every degree even?}
    B -- no --> X[IMPOSSIBLE]
    B -- yes --> C[Start stack at crossing 1]
    C --> D{Unused incident street?}
    D -- yes --> E[Mark its edge ID used and walk]
    E --> D
    D -- no --> F[Move crossing to reverse route]
    F --> G{Stack empty?}
    G -- no --> D
    G -- yes --> H{Route has m+1 vertices?}
    H -- no --> X
    H -- yes --> I[Reverse and print]
```

## Approach

1. Store each street at both endpoints with a shared edge ID.
2. Reject immediately if any crossing has odd degree.
3. Run iterative Hierholzer from crossing `1`, marking each edge ID once.
4. When a crossing has no unused edge, append it to the reverse route.
5. Require exactly `m+1` route vertices; otherwise a street was disconnected from crossing `1`.
6. Reverse and print the route.

### Complexity

- Time: `O(n+m)`
- Extra space: `O(n+m)`

## Why it is correct

Odd degree makes a closed route impossible because arrivals and departures cannot be paired. With even degrees, Hierholzer never gets permanently stuck away from the start: every arrival leaves an unused departure until the local trail closes. Backtracking splices every discovered closed trail into one circuit. Shared edge IDs ensure no street is used twice. Finally, a route of `m+1` vertices contains exactly `m` traversals, so after Hierholzer it certifies that every street was reached from crossing `1` and used. The printed route is therefore valid exactly when one exists.

## Verification notes

- Validates route endpoints and compares the multiset of printed steps with all input streets.
- Exhaustively tests the existence condition on many small random simple graphs.
- Covers an odd-degree graph and a disconnected even-degree component.
- Exercises `n=100000`, `m=200000` with a connected 4-regular graph.
