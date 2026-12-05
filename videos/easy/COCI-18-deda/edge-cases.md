# Edge-case checklist

- No child has a revealed station yet.
- The suffix begins at child `N`.
- The qualifying station equals `Y` exactly.
- A younger valid child lies outside the requested suffix.
- Several children qualify; return the smallest number.
- No child in the suffix qualifies.
- Stations reach `1,000,000,000`, so the unknown sentinel must be larger.
- `N,Q = 200,000`.
