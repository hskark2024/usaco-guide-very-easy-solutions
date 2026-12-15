# Tanya and Password

- **USACO Guide ID:** `cf-508D`
- **Source:** Codeforces 508D
- **Difficulty:** Easy on the live USACO Guide
- **Official problem:** [Codeforces — Tanya and Password](https://codeforces.com/problemset/problem/508/D)
- **Solution:** [C++](../../solutions/cf-508D.cpp)

## Paraphrased problem

You receive a multiset of `n` three-character fragments made from digits and uppercase or lowercase English letters. Decide whether some length-`n+2` string has exactly those fragments as its consecutive length-three windows, including duplicate counts. If so, print any valid string.

## Visualization

Turn each three-character fragment `xyz` into a directed edge from the two-character state `xy` to the state `yz`. Placing all fragments in order means walking through every edge exactly once: the overlap character is already built into consecutive states.

```mermaid
flowchart TD
    A[Fragment xyz] --> B[Directed edge xy to yz]
    B --> C[Count in-degree and out-degree of every pair]
    C --> D{Valid Euler-trail degree pattern?}
    D -- no --> X[Print NO]
    D -- yes --> E[Run iterative Hierholzer]
    E --> F{Route contains n+1 states?}
    F -- no --> X
    F -- yes --> G[Write first pair, then each next pair's final character]
    G --> H[Print YES and reconstructed password]
```

Example: fragments `aba`, `bac`, and `aca` become `ab -> ba -> ac -> ca`, reconstructing `abaca`.

## Approach

1. Encode every possible two-character state as one of `62 * 62 = 3844` vertices.
2. Add one directed edge `s[0..1] -> s[1..2]` for every input fragment, preserving duplicates as parallel edges.
3. Require either all vertices balanced, or exactly one vertex with `out = in + 1` and one with `in = out + 1`.
4. Start at the positive-difference vertex, or any vertex with an outgoing edge for a circuit.
5. Run iterative Hierholzer and require a route of `n+1` states so disconnected edges are rejected.
6. Output the first state's two characters, then the second character of every later state.

### Complexity

- Time: `O(n + 62^2)`
- Extra space: `O(n + 62^2)`

## Why it is correct

Each input fragment corresponds bijectively to one graph edge, and two fragments can be consecutive exactly when the first edge's destination pair equals the second edge's source pair. Thus a password using every fragment with the correct multiplicity is equivalent to a directed Euler trail. The degree checks are necessary for such a trail; Hierholzer constructs one whenever the usable edges form one connected trail. Requiring `n+1` route vertices proves all `n` edges were consumed, catching disconnected balanced components. Finally, the reconstruction writes the first pair and one new character per traversed edge, so its length-three windows are precisely the traversed edges and therefore precisely the input multiset.

## Verification notes

- Brute-forces all fragment orderings through memoized overlap search on small cases.
- Validates successful outputs by comparing all reconstructed length-three windows as a multiset.
- Covers duplicate fragments, mixed digit/case characters, invalid degree patterns, and disconnected balanced components.
- Includes randomized valid passwords and randomized arbitrary fragment multisets.
- Exercises the maximum `n = 200000` using repeated `aaa` fragments without recursion.
