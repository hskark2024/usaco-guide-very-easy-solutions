# Edge-case checklist

- Query range has length one.
- Every value is distinct.
- Every value is identical.
- A repeated value occurs just outside the query.
- Three or more occurrences of one value.
- Negative and billion-sized values before compression.
- Closest pair touches either range boundary.
- `N,M = 500,000` and persistent-node memory usage.
