# Edge-case checklist

- `n=1`.
- `n=k`, the final supplied term.
- `k=1`.
- All coefficients equal zero.
- Initial values already equal the modulus.
- Coefficients requiring modular reduction.
- Correct reversed state-vector order.
- Maximum `k=10` and `n=10^9`.
- Modulus is `10^9`, not `10^9+7`.
