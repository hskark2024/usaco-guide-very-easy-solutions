# C++ coding walkthrough

1. Coordinate-compress values to index the last-position array.
2. Use a null persistent node whose minimum is infinity.
3. Make point update clone one node per level.
4. Save a root after processing each right endpoint.
5. On a repeat, insert the gap at the previous position.
6. Query root `right` over `[left,right]`.
7. Print `-1` when no stored pair is found.
