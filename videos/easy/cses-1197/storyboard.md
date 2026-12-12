# Storyboard

1. State the goal: detect and print any negative directed cycle.
2. Show a disconnected cycle and introduce the imaginary super-source.
3. Animate `n` Bellman-Ford passes and highlight an update on the last pass.
4. Draw a parent chain with a tail leading into a loop.
5. Walk backward `n` arrows to guarantee entry into the loop.
6. Collect until the start repeats, then reverse the order.
7. Validate a sample cycle's edges and negative weight.
8. Show the commented C++ and finish with complexity and edge cases.
