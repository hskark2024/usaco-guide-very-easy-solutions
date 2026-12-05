# Algorithm derivation

1. Model child `i` by its known exit station, or infinity if unknown.
2. A query needs the first index in suffix `[B,N]` whose value is at most `Y`.
3. Store the minimum value of each segment-tree interval.
4. Reject an interval if it lies before `B` or its minimum is greater than `Y`.
5. Search the left child before the right child.
6. A statement is one point update; a query follows only logarithmically many useful tree paths.
