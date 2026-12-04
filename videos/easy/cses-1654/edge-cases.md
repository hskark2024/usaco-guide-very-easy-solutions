# Edge-case checklist

- Duplicate input values.
- A number with one set bit.
- A number with many set bits.
- Complement masked to exactly 20 bits.
- Positive inputs mean zero has frequency zero, but the table still includes it.
- All `n=200,000` values equal.
- Counts use `int`; none can exceed `n`.
