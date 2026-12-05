# Test-case walkthroughs

## First official sample

Child 3 leaves at station 10 and child 1 at station 5. Query `(Y=20,B=2)` skips child 1 and finds child 3. Query `(Y=5,B=1)` finds child 1 first.

## Unknown children

Before any statement, all leaves contain infinity. Every finite query prunes the root and returns `-1`.

## Left-first choice

If children 4 and 7 both meet the station limit in suffix `[3,N]`, the search enters the left interval first and returns 4.
