# AtCoder AGC041 E — Balancing Network (T=1)

- Official problem: [AtCoder AGC041 E — Balancing Network](https://atcoder.jp/contests/agc041/tasks/agc041_e?lang=en)
- USACO Guide ID: `ac-BalancingNetwork`
- Difficulty on the checked USACO Guide listing: Easy for the `T=1` subtask
- Listing evidence: [Bitsets module at Guide commit `2c0b55f`](https://github.com/cpinitiative/usaco-guide/blob/2c0b55ffce28cf9be465370eca752426cdca59f7/content/5_Plat/Bitsets.problems.json)
- Topics: bitsets, reverse processing, constructive algorithms
- Solution: [`solutions/ac-BalancingNetwork.cpp`](../../solutions/ac-BalancingNetwork.cpp)

## Paraphrased summary

Horizontal wires are connected by one-way balancers encountered from left to right. For the `T=1` subtask, choose every balancer's direction so that a token finishes on the same wire no matter which wire it starts on, or report that this is impossible.

## Visualization

Look from right to left. If the remaining suffix can send either endpoint of a new balancer to destination `w`, point the balancer toward that working endpoint and both starts can now reach `w`.

```mermaid
flowchart RL
    E[empty suffix: wire i reaches i] --> B[add balancer x y]
    B --> U[possible x = possible x OR possible y]
    B --> V[possible y = same union]
    U --> I[intersect all starting-wire rows]
    V --> I
    I -->|nonempty| R[replay backward and choose directions]
    I -->|empty| N[print -1]
```

Each bitset row tracks all final wires achievable from one current wire. One OR handles every candidate destination together.

## Approach

1. Initialize row `i` with only destination `i`.
2. Scan balancers right to left. For a balancer joining `x` and `y`, replace both rows by their union.
3. Intersect every finished row. Any surviving bit is a destination possible from every start.
4. If none survives, print `-1`.
5. Otherwise fix one destination and scan right to left again with one Boolean per wire. Point a balancer toward the endpoint whose suffix can already reach the destination; update both Booleans with OR.

## Why it is correct

For a processed suffix, let a row contain exactly the destinations achievable from its starting wire. Adding a balancer on the left lets either endpoint stay or move to the other endpoint, depending on its direction. Consequently both new endpoint rows are exactly their old union, proving the bitset invariant by induction.

A destination in the intersection is individually achievable from every start. During reconstruction, if exactly one endpoint can reach it through the suffix, pointing toward that endpoint makes both starts succeed. If both endpoint states match, either direction preserves their shared state. Thus the reconstructed setting realizes the same OR recurrence simultaneously, and all starting wires finish at the selected destination.

## Complexity

- Time: `O(n*m/word_size)` for the bitset pass, plus `O(n+m)` reconstruction.
- Memory: `O(n^2)` bits, about `298 MiB` at `n=50,000`.

## Verification notes

The documented sample has a valid uniforming output, and the disconnected sample returns `-1`. Random small networks are compared with exhaustive enumeration of all settings; every constructed string is also simulated by reverse function composition. A maximum-size star network checks the official bounds.

This entry intentionally targets the Guide's named `T=1` Easy subtask. The separate `T=2` request is outside this solution's scope.
