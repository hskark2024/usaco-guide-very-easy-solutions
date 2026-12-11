# Algorithm derivation

1. Give one required cow to every floor, leaving `K-N` extras.
2. If a floor with work `a` has `j` cows, one more cow saves `a/(j(j+1))` time.
3. Each floor's saving sequence decreases, so the optimum takes the globally largest `K-N` savings.
4. Binary-search their boundary value `lambda`.
5. Count a floor's qualifying extras by solving `j(j+1) <= a/lambda`.
6. Compute time for the allocation implied at the boundary.
7. Correct from its extra-cow count to exactly `K-N` at value `lambda`, then round once.
