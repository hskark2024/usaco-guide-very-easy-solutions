# C++ coding walkthrough

1. Store three `long long` prefix arrays.
2. Implement a line with `slope`, `intercept`, and `__int128` evaluation.
3. Remove redundant middle lines by exact cross multiplication.
4. Pop expired front lines because query coordinates only increase.
5. Keep `previous_peak`, `current_peak`, and one `valley` array.
6. Start every school layer with the empty-prefix line.
7. For each house, query the first hull, insert its valley line, query the second hull, then insert the prior-layer peak line.
8. Swap layers and finally print the state at house `N`.
