# Algorithm derivation

1. For every starting wire, maintain all suffix destinations achievable by some setting.
2. Begin with identity rows for the empty suffix.
3. Add balancers from right to left; both endpoint rows become their union.
4. Intersect all final rows to find a destination possible from every start.
5. Fix one surviving destination.
6. Replay right to left with Booleans and direct each balancer toward the endpoint whose suffix works.
7. Set both new Booleans to OR, matching the bitset recurrence.
