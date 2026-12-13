# Edge-case checklist

- `n=1`, where the printed prefix has length zero.
- `n=2`, with self-loops and cross-node edges.
- Maximum `n=15` and output length `32782`.
- Output contains only `0` and `1`.
- Exactly `2^n+n-1` output characters.
- Every length-`n` window is unique and all `2^n` windows appear.
- Backtracking edge labels are reversed before printing.
