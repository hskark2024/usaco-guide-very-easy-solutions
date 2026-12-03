# Algorithm derivation

1. For small targets, let layer `s` contain every legal position after `s` moves.
2. Generate the next layer by shifting both directions by `2s-1` and applying the valid-position mask.
3. Save layers so one predecessor can reconstruct each move.
4. For `M > 1000`, select the largest same-parity square `x^2 <= M`.
5. Use `x` right moves because the first `x` odd numbers sum to `x^2`.
6. Append `(M-x^2)/2` copies of `LR`, each contributing net `+2`.
