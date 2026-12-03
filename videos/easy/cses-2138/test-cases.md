# Test-case walkthroughs

## Official example

Node `1` reaches all five vertices. Nodes `3` and `4` each reach themselves and `5`, while `5` reaches only itself. The rows count to `5 3 2 2 1`.

## No edges

Every row keeps only its self bit, so every answer is one.

## Diamond

If `1 -> 2`, `1 -> 3`, `2 -> 4`, and `3 -> 4`, the repeated route to `4` still creates only one set bit. This checks that reachability is a set, not a path count.
