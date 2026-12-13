# Storyboard

1. Introduce the shortest superstring of all length-`n` binary patterns.
2. Count `2^n` required windows and derive the `2^n+n-1` lower bound.
3. Turn each `(n-1)`-bit suffix into a graph node.
4. Animate the two edges from node `01`: `010` and `011`.
5. Explain why every edge is one required pattern and degrees balance.
6. Animate iterative Hierholzer with a node stack and edge labels.
7. Reverse backtracking labels and prefix the initial zero suffix.
8. Walk through `n=1`, complexity, and the output validator.
