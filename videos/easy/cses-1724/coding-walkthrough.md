# C++ coding walkthrough

1. Choose an `INF` safely above every valid answer.
2. Initialize normal matrices entirely to `INF`.
3. Build the identity with diagonal zeros.
4. In multiplication, skip either infinite subpath.
5. Add finite costs and minimize the destination cell.
6. Keep the cheapest parallel edge while reading.
7. Run binary exponentiation with min-plus multiplication.
8. Convert a final infinite answer to `-1`.
