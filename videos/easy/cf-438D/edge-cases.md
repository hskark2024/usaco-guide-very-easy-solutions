# Edge-case checklist

- `N=1` and single-element ranges.
- Modulus `1` turns values into zero.
- Modulus larger than every value is a no-op.
- A value equal to the modulus becomes zero.
- Repeated whole-array modulo operations.
- Point assignment raises a previously small value.
- Range sums require 64-bit integers.
- `N,M = 100,000` and values up to `1,000,000,000`.
