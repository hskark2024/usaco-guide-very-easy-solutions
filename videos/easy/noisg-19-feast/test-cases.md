# Test-case walkthroughs

## Official sample 1

For `[1,-2,3,-1,5,-6]` and `K=1`, the best single segment is `[3,-1,5]`, totaling `7`.

## Official sample 2

For `[1,2,3,-10,5,6]` and `K=2`, choose `[1,2,3]` and `[5,6]`; the answer is `17`.

## Official sample 3

For `[-1,-2,-1,0,-5,-1]`, eating nothing gives `0`. Empty assigned segments make this legal for every `K`.

## More people than profitable blocks

For `[5,-100,4]` and `K=3`, two nonempty segments total `9`; the last person receives an empty segment.

## Tie-heavy zeros

For `[0,0,0]`, every number of selected zero-only segments has score `0`; tie-breaking keeps the penalty search monotone.
