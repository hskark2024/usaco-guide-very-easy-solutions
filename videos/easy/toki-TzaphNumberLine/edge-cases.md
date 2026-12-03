# Edge-case checklist

- `N=M=1`, reached by one right move.
- Small impossible targets.
- Target exactly `1000` uses bitset DP.
- Target exactly `1001` uses the construction.
- Target already equals the chosen square.
- Even and odd targets choose matching-parity squares.
- Every intermediate endpoint remains in `1..N`.
- Maximum `N=M=1,000,000`.
