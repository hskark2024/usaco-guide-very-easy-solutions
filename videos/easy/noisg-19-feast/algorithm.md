# Algorithm derivation

1. A direct DP over position and number of segments costs `O(NK)`.
2. Replace the hard segment limit with a penalty `lambda` per opened segment.
3. Scan with two states: current plate skipped or current plate inside a segment.
4. Track `(score, segment count)` and prefer more segments on score ties.
5. The chosen count decreases as `lambda` increases, so binary-search the last penalty with count at least `K`.
6. Undo the penalty with `adjusted_score + lambda*K`.
7. If zero penalty uses fewer than `K` segments, empty assignments make that unrestricted score valid.
