# Test-case walkthroughs

## First official sample

One reviewer gives masks `0, 1, 0`. The two easy problems may appear in either order before the hard problem. Counting every nonempty valid ordered subset gives `9`.

## One mask bucket

If all problems have the same ratings, any ordered subset is valid. The recurrence `order[n] - 1` is the answer.

## Incomparable masks

Masks `01` and `10` cannot follow one another in either direction. Each problem can appear alone, but a two-problem sequence using both is invalid.
