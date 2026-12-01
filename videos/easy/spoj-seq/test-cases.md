# Test-case walkthroughs

## Target inside the prefix

For `k=3`, initial values `5 8 2`, and `n=2`, the answer is the supplied second term, `8`.

## Small recurrence

For initial values `1 2 3`, coefficients `4 5 6`, and `n=6`, direct expansion and the matrix both produce `714` modulo `10^9`.

## Order one

With `k=1`, each step multiplies the previous term by the only coefficient. The matrix is one-by-one, so the general code still works.
