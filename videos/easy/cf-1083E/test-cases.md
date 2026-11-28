# Test-case walkthroughs

## Three rectangles

For `(1,3,1)`, `(3,2,1)`, `(4,1,1)`, the first state is `2`. The second can follow it and reaches `5`. The third does not improve the total, so the answer stays `5`.

## Start fresh

If every predecessor loses more overlap than it adds in saved profit, the zero line wins. This represents making the current rectangle the first chain member.

## Redundant middle line

Choose three states whose first and third lines intersect before the middle could become maximal. The insertion test removes the middle line, but all later query answers remain unchanged.
