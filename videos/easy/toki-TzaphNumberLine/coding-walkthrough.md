# C++ coding walkthrough

1. Create a bit mask for positions `1..min(N,1001)`.
2. Put position zero only in DP layer zero.
3. Shift the previous bitset left and right by `2*step-1`.
4. Stop when the target appears or a layer becomes empty.
5. Backtrack by testing the two possible previous positions.
6. For a large target, adjust `floor(sqrt(M))` until square parity matches.
7. Append `x` copies of `R` and then the needed `LR` pairs.
8. Print `YES` and the string, or `NO`.
