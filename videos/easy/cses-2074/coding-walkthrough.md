# C++ coding walkthrough

1. Store value, 64-bit sum, size, priority, lazy flag, and child pointers.
2. Recalculate size and sum after every structural change.
3. Swap children and toggle the flag in `apply_reverse`.
4. Push the flag before `split` or `merge` examines children.
5. Isolate `[a,b]` using split counts `b` and `a-1`.
6. Either mark the middle reversed or print its stored sum.
7. Always merge all pieces back for the next operation.
