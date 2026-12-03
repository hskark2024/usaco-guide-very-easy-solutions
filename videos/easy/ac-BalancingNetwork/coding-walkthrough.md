# C++ coding walkthrough

1. Read and store all balancer endpoint pairs.
2. Put the `50,000 x 50,000` bit table in static storage.
3. Set the identity bits.
4. Traverse indices backward and union the two rows.
5. Intersect every row and find one set bit.
6. Reinitialize one Boolean per wire for that target.
7. Traverse backward again, recording `^` or `v` before OR-ing the Booleans.
8. Print the setting or `-1`.
