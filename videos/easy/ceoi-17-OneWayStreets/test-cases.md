# Test-case walkthroughs

## Official sample shape

Parallel roads and the cycle around cities 1, 2, and 3 are flexible. The request from 4 to 5 forces bridge `4 -> 3` and bridge `1 -> 5`, producing the sample classification `BBRBBL`.

## No crossing request

If a bridge separates two regions but every request stays entirely on one side, either orientation can appear in a valid global solution. Its counters remain zero and its answer is `B`.

## Overlapping paths

Many requests may cross the same bridge in the same direction. Difference counters add those requests, but only positivity matters when classifying the edge.

## Independent validation

For small multigraphs, the verifier enumerates all `2^M` orientations, filters them by literal reachability for every request, and intersects the surviving direction choices edge by edge.
