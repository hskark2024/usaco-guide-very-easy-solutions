# C++ coding walkthrough

1. Store each `to` level in `graph[from]`; count both degree arrays.
2. Check the exact start, finish, and middle degree equations.
3. Create a forward-only adjacency pointer for every level.
4. Start a stack at `1`; push destinations while outgoing edges remain.
5. Pop exhausted levels into `reversed_path`.
6. Reverse and require length `m+1`, front `1`, and back `n`.
7. Print the path or `IMPOSSIBLE`; no recursion or separate edge IDs are needed.
