# Test-case walkthroughs

## Official opening sum

For `1, 10, 100, 1000, 10000`, query `[1,4)` sums `10+100+1000=1110`.

## Insert then delete

Insert `100000` at index 2. Deleting index 3 then removes the old value `100`, showing that positions refer to the current sequence.

## Affine update

On values `10, 10000, 1000`, apply `2*x+3`. They become `23, 20003, 2003`, and the subtree sum changes with the same formula in one lazy step.

## Composed maps

Apply `2*x+3`, then `5*x+7`. The combined map is `10*x+22`, because the newer map must wrap around the older one.
