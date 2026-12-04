# Edge-case checklist

- One problem and one reviewer.
- A mask bucket is empty, giving zero nonempty orders.
- All problems have the same mask.
- Two masks are incomparable.
- The zero mask can begin any compatible sequence.
- `M=20`, producing `2^20` masks.
- `N=100,000`, requiring modular arithmetic in the order recurrence.
- The flat SOS table stays within the 512 MB limit.
