# Algorithm derivation

1. Merge every wish pair with DSU.
2. Read the size of each final connected component.
3. Count frequencies of equal component sizes.
4. Initialize a bitset with only sum zero reachable.
5. Binary-split each size frequency into bounded-knapsack groups.
6. For every group weight `w`, apply `possible |= possible << w`.
7. Print reachability for totals `1..n`.
