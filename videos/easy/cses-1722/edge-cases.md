# Edge-case checklist

- `n=0`, which must return zero.
- `n=1`, which must return one.
- `n=2`, the first recurrence step.
- An exponent with one set bit.
- An exponent with many set bits.
- Values large enough to require modular reduction.
- Maximum `n=10^18`.
