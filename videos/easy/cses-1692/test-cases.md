# Test-case walkthroughs

## `n=1`

The two possible patterns are `0` and `1`. The graph has one suffix state with two loop edges, and a valid answer is `01`.

## `n=2`

There are four edges representing `00`, `01`, `10`, and `11`. One Euler order produces `00110`, whose four length-two windows are all distinct.

## `n=3`

The answer length must be `8+2=10`. Slide a three-character window across the output and verify that all eight patterns from `000` through `111` appear.

## `n=15`

The answer has `32768+14=32782` characters. A set of all windows must have size `32768`.
