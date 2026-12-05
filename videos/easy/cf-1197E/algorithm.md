# Algorithm derivation

1. Sort dolls by `(inner, outer)`.
2. Let a state describe the best maximal chain whose innermost doll is `i`.
3. A possible containing doll has `inner[j] >= outer[i]`, forming one sorted suffix.
4. Query that suffix for minimum extra space and the number of ways.
5. Subtract the current shell thickness `outer[i]-inner[i]`.
6. If the suffix is empty, end with `inner[i]` extra space and one way.
7. Store `(minimum,count)` at index `i`; add counts when minima tie.
8. Query the whole tree for the answer.
