# Test-case walkthroughs

## Official example

For child counts `2,7,1,4,6,4` and two schools, placing them at houses 2 and 5 gives total distance `11`. The DP's valley and peak transitions find the same arrangement without enumerating school pairs.

## One school per house

When `K=N`, every house is a school. Every distance is zero, so the answer is zero. This also exercises every DP layer.

## Heavy endpoints

For `100,1,1,1,100` with two schools, the optimal layout protects both endpoints. The weighted prefix sums make those large counts dominate the line queries correctly.
