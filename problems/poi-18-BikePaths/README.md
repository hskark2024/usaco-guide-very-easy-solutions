# 2018 — Bike Paths

- **USACO Guide ID:** `poi-18-BikePaths`
- **Source:** Polish Olympiad in Informatics / Szkopuł
- **Difficulty:** Easy on the live USACO Guide
- **Official problem:** [Szkopuł Bike Paths](https://szkopul.edu.pl/problemset/problem/aKKSmtjWTtDOEHDqnmQ3-eAA/site/?key=statement)
- **Solution:** [C++](../../solutions/poi-18-BikePaths.cpp)

## Paraphrased problem

A directed intersection network satisfies a special fairness promise: whenever the reverse trip is impossible, there is at most one simple route in the forward direction. For every intersection, count how many other intersections it can reach.

## Visualization

Collapse each mutually reachable region into one weighted node. The fairness promise prevents two different condensation routes from starting at one component and later meeting, so the reachable subtrees of its outgoing neighbors do not overlap. We can safely add their sizes.

```mermaid
flowchart TD
    A[Find SCCs] --> B[Weight each component by its size]
    B --> C[Build condensation DAG]
    C --> D[Topologically order components]
    D --> E[Process sinks toward sources]
    E --> F[reachable[c] = size[c] + sum reachable[next]]
    F --> G[Answer vertex = reachable[component] - 1]
```

## Approach

1. Find SCCs with iterative Kosaraju and record every component size.
2. Build the DAG of edges between different components.
3. Compute a topological order with Kahn's algorithm.
4. Traverse that order backward. Initialize each DP value with its component size, then add every outgoing neighbor's DP value.
5. For each original intersection, print its component's reachable total minus one.

### Complexity

- Time: `O(N + M)`
- Extra space: `O(N + M)`

## Why it is correct

All vertices inside one SCC can reach one another and have the same reachable components, so contraction preserves every answer while contributing the SCC's size. Between distinct components the graph is a DAG. If two outgoing branches from one component could reach the same later component, they would create two different directed paths, contradicting the fairness promise. Their reachable vertex sets are therefore disjoint. Backward topological DP adds each reachable component exactly once, and subtracting one removes only the starting intersection.

## Verification notes

- Random fair networks are built from directed cycles connected by an oriented component tree, then compared with literal DFS from every vertex.
- Covers isolated SCCs, mixed arrow directions, branching, one large cycle, and the official sample.
- A 50,000-intersection path checks maximum depth without recursion.
