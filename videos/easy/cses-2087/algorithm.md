# Algorithm derivation

1. The nearest-school distance profile alternates between school valleys and boundary peaks.
2. Define one DP state for a processed prefix ending at a valley and one ending at a peak.
3. Build prefix child counts plus left- and right-weighted position sums.
4. Expand the peak-to-valley transition into a minimum of lines queried at `i-1-N`.
5. Expand the valley-to-peak transition into a minimum of lines queried at the prefix child count.
6. Negate both families so a maximum hull answers them.
7. Slopes and queries increase, so each family is a deque hull.
8. Repeat for `K` school layers and return the state covering all `N` houses.
