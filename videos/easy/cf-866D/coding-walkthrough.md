# C++ coding walkthrough

1. Read `n` and create a min-heap with `greater<int>`.
2. Store the answer in `long long`.
3. For each price, push it before reading the heap minimum.
4. Pop the cheapest candidate and add `price-cheapest`.
5. Push the current price again to preserve the undo option.
6. Print the accumulated profit.
7. Keep the comments: the second insertion is the subtle heart of the solution.
