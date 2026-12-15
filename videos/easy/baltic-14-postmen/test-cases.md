# Test-case walkthroughs

## One triangle

Input streets: `1-2`, `2-3`, `3-1`.

Hierholzer gives `1-2-3-1`. The final `1` repeats position zero, so print `1 2 3`. Its implicit closing edge is `3-1`.

## Two triangles sharing junction 1

Streets form `1-2-3-1` and `1-4-5-1`. A possible Euler circuit is `1-2-3-1-4-5-1`. The repeated `1` closes and removes the first triangle; the second repetition closes the other. The shared junction is allowed across different tours.

## Why output comparison uses edge multisets

Many decompositions and orientations are valid. Tests close every printed line back to its first vertex, demand no duplicate vertex inside the line, and compare the resulting undirected edge multiset with the input rather than expecting one exact text output.

## Maximum case

The verifier builds a cycle through 500,000 junctions. The algorithm prints one 500,000-vertex tour and never risks recursive stack overflow.
