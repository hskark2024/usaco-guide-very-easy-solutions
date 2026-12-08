# Edge-case checklist

- Insert at index zero or at the current sequence length.
- Delete the first, last, or only element.
- Reverse a one-element range.
- Apply an affine map with multiplier zero.
- Compose several affine maps before pushing.
- Reverse before and after a pending affine update.
- Values and sums wrap modulo `998244353`.
- `N=500,000` and `Q=500,000` boundary cases.
