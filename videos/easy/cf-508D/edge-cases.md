# Edge-case checklist

- One fragment produces a three-character password.
- All fragments identical, such as many copies of `aaa`.
- Euler circuit where every state is balanced.
- Euler trail with one forced start and one forced end.
- More than one positive or negative degree difference.
- Difference magnitude greater than one.
- Balanced but disconnected groups of fragments.
- Digits, uppercase, and lowercase letters remain distinct.
- Duplicate fragments are preserved as parallel edges.
- Maximum `n = 200000` uses iterative traversal and a `200002`-character result.
