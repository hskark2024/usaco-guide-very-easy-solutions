# C++ coding walkthrough

1. Read each adjacency row as a string.
2. Set matching bits in `bitset<3000>`.
3. Loop over unordered pairs `u < v`.
4. Check the original row to skip non-edges.
5. AND the two bitsets and call `.count()`.
6. Accumulate in `long long`.
7. Print the total divided by three.
