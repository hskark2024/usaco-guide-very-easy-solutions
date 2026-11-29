# C++ coding walkthrough

1. Represent a matrix as a two-by-two `std::array`.
2. Zero-initialize the product matrix.
3. Use three tiny loops for matrix multiplication.
4. Reduce each updated cell modulo `1,000,000,007`.
5. Initialize binary exponentiation with the identity matrix.
6. Multiply on set bits, square the base, and shift the exponent.
7. Use `unsigned long long` for the index up to `10^18`.
8. Print cell `[0][1]`, which also handles index zero.
