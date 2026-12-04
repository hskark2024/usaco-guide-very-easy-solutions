# C++ coding walkthrough

1. Store the input order and exact frequency array.
2. Copy frequencies into `submask_count`.
3. For each bit, add the bit-cleared mask into bit-set masks.
4. Copy frequencies into `supermask_count`.
5. For each bit, add the bit-set mask into bit-cleared masks.
6. Read the first two answers from the two tables.
7. Compute the 20-bit complement for disjoint values.
8. Print all three counts for every original input value.
