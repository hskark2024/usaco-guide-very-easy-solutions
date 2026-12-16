# Storyboard

1. **Orientation goal** — Turn gray undirected edges into arrows and show all-pairs reachability.
2. **Impossible cuts** — Separate disconnected pieces, then highlight a single bridge.
3. **DFS tree** — Direct discovery edges downward in one color.
4. **Back edges** — Direct non-tree edges upward and show the cycles they close.
5. **Low-link test** — Compare a protected subtree with a bridge subtree.
6. **Two reachability halves** — Root reaches all; all return to root.
7. **Iterative implementation** — Show shared edge IDs, adjacency cursor, and explicit stack.
8. **Validation** — Check edge multiset, forward/reverse searches, random graphs, and max cycle.
