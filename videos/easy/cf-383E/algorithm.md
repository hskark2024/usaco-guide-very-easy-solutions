# Algorithm derivation

1. Replace each word by a 24-bit mask of its distinct letters.
2. Count how many words have each exact mask.
3. Apply the subset zeta transform so a mask stores the total over all its submasks.
4. For vowel set `v`, its complement contains all consonants.
5. A word is wrong exactly when its mask is a submask of that complement.
6. Compute `good = n - subset_count[ALL ^ v]`.
7. XOR `good * good` over all `2^24` vowel masks.
