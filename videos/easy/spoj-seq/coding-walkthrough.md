# C++ coding walkthrough

1. Store matrices as `vector<vector<long long>>`.
2. Implement modular cubic matrix multiplication.
3. Skip zero left entries as a safe speed improvement.
4. Build an identity matrix inside `power`.
5. Add coefficients to the top transition row.
6. Add the subdiagonal shift ones.
7. Handle `n <= k` before computing an exponent.
8. Multiply row zero by the reversed initial values.
