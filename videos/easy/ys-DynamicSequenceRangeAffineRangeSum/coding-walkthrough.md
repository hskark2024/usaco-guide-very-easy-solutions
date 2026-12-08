# C++ coding walkthrough

1. Store child indices so vector growth cannot invalidate links.
2. Keep value, sum, size, priority, affine tag, and reversal tag per node.
3. Make `apply_affine` update the aggregate with `b*sum+c*size`.
4. Compose new `g(x)=b*x+c` after old `f(x)=m*x+a` as `g(f(x))`.
5. Make `apply_reverse` swap child indices and toggle the flag.
6. Push tags before following child order in split or merge.
7. Recalculate size and sum after structural changes.
8. Implement every query as a short sequence of splits, one middle action, and merges.
