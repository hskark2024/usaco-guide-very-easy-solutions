# Storyboard

1. Introduce changing an array into nondecreasing order with unit cost.
2. Draw the sample as vertical dots and highlight its descents.
3. Show why fixing each neighboring descent greedily is not enough.
4. Turn the prefix cost into a bowl-shaped, piecewise-linear graph.
5. Replace the graph by labeled breakpoint cards in a max-heap.
6. Animate a largest breakpoint sliding down to the new value.
7. Walk through `3, 8, 5, 6, 5` and total the cost to `4`.
8. Reveal the short C++ loop, proof invariant, and complexity.
