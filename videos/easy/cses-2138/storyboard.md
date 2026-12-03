# Storyboard

1. Show a DAG and highlight the question from every start.
2. Cross out repeated DFS as too much duplicated work.
3. Build a topological order from left to right.
4. Reverse the order so successors are already solved.
5. Draw one reachability row as a strip of bits.
6. Animate `row[u] |= row[v]` along an edge.
7. Walk through the four-node example.
8. Finish with population counts, memory, and complexity.
