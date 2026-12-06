# Test-case walkthroughs

## Mixed operations

Start with `1 2 3 4 5`. AND positions 2 through 4 with `2`, producing `1 2 2 0 5`. OR positions 1 through 3 with `4`, producing `5 6 6 0 5`. The maximum of positions 1 through 3 is 6.

## Uniform affected bit

If every value in a node already has bit 3, OR with `8` is a no-op that can remain at that node.

## Mixed affected bit

For values `0` and `8`, bit 3 is mixed. AND with `7` must descend because only the second value changes.
