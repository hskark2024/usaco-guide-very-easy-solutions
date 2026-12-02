# Test-case walkthroughs

## Official first example

The graph contains triangles `(1,3,4)` and `(2,3,4)`. Their edge incidences total six, and six divided by three is two.

## Empty graph

Every pair is skipped because there are no edges, so the answer is zero.

## Complete graph

Every triple is a triangle, so the answer must equal `n choose 3`. This also checks the divide-by-three step.
