# CSES 1737 — Range Queries and Copies

- Official problem: [CSES — Range Queries and Copies](https://cses.fi/problemset/task/1737)
- USACO Guide ID: `cses-1737`
- Difficulty on the checked USACO Guide listing: Easy
- Listing evidence: [Advanced Persistent Data Structures module at Guide commit `bde2bc6`](https://github.com/cpinitiative/usaco-guide/blob/bde2bc6e7aa76ef49f6e5f769afd131c3c0410da/content/6_Advanced/Persistent.problems.json)
- Topics: persistent segment tree, path copying, range sums
- Solution: [`solutions/cses-1737.cpp`](../../solutions/cses-1737.cpp)

## Paraphrased summary

Start with one array and maintain a growing collection of versions. Operations may assign one position in a chosen version, ask for a range sum in a chosen version, or append a copy of a chosen version.

## Visualization

A version is represented by one root arrow. Copying an array duplicates only that arrow. Updating one position creates the nodes along one root-to-leaf path, while every untouched subtree is shared with the old version.

```mermaid
flowchart TD
    R1[version 1 root] --> L[shared left subtree]
    R1 --> O[old right path]
    C[copy version 1] --> R2[version 2 root]
    R2 --> L
    R2 --> O
    U[update version 2] --> R3[new version 2 root]
    R3 --> L
    R3 --> N[new nodes on one path]
    Q[range sum] --> V[choose version root]
    V --> S[ordinary segment-tree query]
```

## Approach

1. Build a segment tree for the initial array and store its root as version 1.
2. For an assignment, recursively copy the nodes on the route to the changed leaf and reuse the untouched child at every level.
3. Replace only the selected version's root with the new root.
4. For a copy operation, append the selected root index to the root list.
5. Answer a sum query by running an ordinary range query from the selected root.

## Why it is correct

Each node stores the sum of the leaves below it. Building establishes this invariant for version 1. An assignment creates a new leaf with the requested value and new ancestors whose sums combine the updated branch with the unchanged shared branch. Thus the new root represents exactly the changed array, while no node reachable from an older root is modified. Copying a root therefore represents an identical independent version, and a standard range-sum traversal from any root returns exactly the sum in that version.

## Complexity

- Initial build: `O(N)`
- Assignment: `O(log N)` time and `O(log N)` new nodes
- Range sum: `O(log N)`
- Copy: `O(1)`
- Total memory: `O(N + Q log N)`

## Verification notes

The official example structure and randomized branching version histories are tested against literal copied vectors. Coverage includes updating an original after copying, updating a copy without changing its parent, repeated copies of old versions, negative and large values, single-element ranges, and maximum-size copy/query workloads.
