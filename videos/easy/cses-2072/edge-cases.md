# Edge-case checklist

- The string has one character.
- Cut the complete string; the operation changes nothing.
- Cut a prefix and move it to the end.
- Cut a suffix; the operation changes nothing.
- Cut exactly one character.
- Every character is the same.
- Consecutive operations use positions in the updated string.
- `N=M=200,000`.
