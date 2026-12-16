# Test-case walkthroughs

## Triangle

Edges `0-1`, `1-2`, `2-0` give every tree edge a back route. No bridge exists, so all three vertices are printed together.

## Chain

For `0-1-2`, each child has `low[child] > entry[parent]`. Both edges are bridges and the answer is three singleton groups.

## Parallel protection

Two copies of `0-1` protect each other. Skipping only the parent edge ID lets the other copy lower `low[1]`, keeping `{0,1}` together.

## Independent validation

The verifier removes each edge in small random multigraphs, computes which removals increase the connected-component count, and compares the resulting partition with the program's output.
