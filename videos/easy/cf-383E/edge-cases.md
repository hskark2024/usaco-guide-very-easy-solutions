# Edge-case checklist

- A word repeats the same letter two or three times.
- Multiple words share the same distinct-letter mask.
- The vowel set is empty.
- Every letter is a vowel.
- All 24 letters appear somewhere, avoiding a trivially paired XOR.
- `n=10,000`, so squared answers still fit in a signed 32-bit integer.
- The 24-bit table is allocated on the heap, not the stack.
