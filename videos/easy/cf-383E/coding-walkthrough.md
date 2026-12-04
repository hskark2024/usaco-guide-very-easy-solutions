# C++ coding walkthrough

1. Declare `1 << 24` frequency cells.
2. OR each character's bit into the word mask.
3. Increment the exact-mask frequency.
4. Run 24 block-based SOS transform layers.
5. Define `ALL` as `(1 << 24) - 1`.
6. Use `ALL ^ vowel_mask` for the complement.
7. Subtract the incorrect count from `n`.
8. XOR the squared result and print it.
