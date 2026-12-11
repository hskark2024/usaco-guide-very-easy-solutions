# Edge-case checklist

- One element: no change is necessary.
- Already nondecreasing input: the answer stays zero.
- Strictly decreasing input: many breakpoints must move.
- All values equal.
- Duplicates surrounding a descent.
- A high value followed by a long low plateau.
- Values near `10^9`, requiring a 64-bit total.
- Maximum `n=200,000`.
