# C++ coding walkthrough

1. Read each reviewer's string and build problem-column masks.
2. Count the frequency of every hard mask.
3. Precompute `order_count` modulo `1e9+7`.
4. Allocate `ways` and a flat `mask_count * M` SOS table.
5. Process masks numerically so all proper submasks are ready.
6. Partition proper submasks by their highest differing bit.
7. Multiply the prefix sum by the nonempty bucket orders.
8. Build the current partial SOS row for future supermasks.
9. Add the state to the final answer.
