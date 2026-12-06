# Edge-case checklist

- One element and one-position ranges.
- AND with all one bits changes nothing.
- AND with zero clears every touched value.
- OR with zero changes nothing.
- OR with an all-one mask makes touched values equal.
- A mask changes only uniform bits at a high node.
- Alternating values force recursion on mixed bits.
- Lazy AND and OR operations arrive in different orders.
- Values use high non-negative 32-bit positions.
